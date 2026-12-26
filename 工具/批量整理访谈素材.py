#!/usr/bin/env python3
"""下载收藏目录中已确认链接的音频，可中断后继续。原始资料仅保存在本地。"""
import argparse
import concurrent.futures
import json
import re
from pathlib import Path
from yt_dlp import YoutubeDL

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "12-访谈整理" / "收集"
MEDIA = {".m4a", ".mp3", ".webm", ".opus", ".flv", ".wav"}

def collect(bv):
    folder = BASE / bv
    folder.mkdir(parents=True, exist_ok=True)
    url = "https://www.bilibili.com/video/" + bv
    options = {"quiet": True, "noprogress": True, "no_warnings": True, "noplaylist": True,
               "socket_timeout": 30, "retries": 2, "format": "bestaudio/best"}
    with YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=False)
    # Bilibili 的多 P 使用独立链接，避免覆盖同名音频。
    import urllib.request
    req = urllib.request.Request("https://api.bilibili.com/x/web-interface/view?bvid=" + bv,
                                 headers={"User-Agent": "Mozilla/5.0", "Referer": "https://www.bilibili.com/"})
    with urllib.request.urlopen(req, timeout=30) as response:
        data = json.load(response)["data"]
    pages = data.get("pages") or [{"page": 1}]
    (folder / "metadata.json").write_text(json.dumps({
        "bvid": bv, "title": data.get("title"), "url": url, "pages": pages
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    for page in pages:
        n = page["page"]
        stem = bv if len(pages) == 1 else f"{bv}-P{n:02d}"
        if any((folder / (stem + ext)).exists() for ext in MEDIA):
            continue
        opts = dict(options, outtmpl=str(folder / (stem + ".%(ext)s")))
        with YoutubeDL(opts) as ydl:
            ydl.download([url if len(pages) == 1 else f"{url}?p={n}"])
    return bv

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    catalog = (ROOT / "12-访谈整理/技术访谈目录.md").read_text(encoding="utf-8")
    ids = list(dict.fromkeys(re.findall(r"bilibili.com/video/(BV[0-9A-Za-z]+)", catalog)))
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(collect, bv): bv for bv in ids}
        for future in concurrent.futures.as_completed(futures):
            try:
                print("完成", future.result(), flush=True)
            except Exception as exc:
                print("失败", futures[future], type(exc).__name__, str(exc)[:180], flush=True)

if __name__ == "__main__":
    main()
