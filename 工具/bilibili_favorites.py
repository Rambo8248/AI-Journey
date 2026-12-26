#!/usr/bin/env python3
"""Import Bilibili favorite folder metadata and available subtitles."""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "12-访谈整理" / "收集"
HEADERS = {"User-Agent": "Mozilla/5.0", "Referer": "https://www.bilibili.com/"}


def get_json(url, params=None, authenticated=False):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = dict(HEADERS)
    if authenticated and os.environ.get("BILI_COOKIE"):
        headers["Cookie"] = os.environ["BILI_COOKIE"]
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)


def api(path, params):
    result = get_json("https://api.bilibili.com" + path, params, True)
    if result.get("code") != 0:
        raise RuntimeError("B 站接口返回错误码 " + str(result.get("code")))
    return result.get("data") or {}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", help="收藏夹链接中的 fid 或 media_id")
    parser.add_argument("--subtitles", action="store_true", help="尝试下载每个视频首页的字幕")
    args = parser.parse_args()
    match = re.fullmatch(r"\d+", args.folder)
    if not match:
        parser.error("请传入纯数字收藏夹 ID")
    ROOT.mkdir(parents=True, exist_ok=True)
    seen = set()
    page = 1
    while True:
        data = api("/x/v3/fav/resource/list", {
            "media_id": args.folder, "pn": page, "ps": 20, "platform": "web"
        })
        items = data.get("medias") or []
        for item in items:
            bv = item.get("bvid") or item.get("bv_id")
            if not bv and isinstance(item.get("id"), int):
                continue
            if not bv or not re.fullmatch(r"BV[0-9A-Za-z]+", bv) or bv in seen:
                continue
            seen.add(bv)
            record = {"bvid": bv, "title": item.get("title", ""),
                      "url": "https://www.bilibili.com/video/" + bv,
                      "description": item.get("intro", ""),
                      "folder_id": args.folder, "subtitles": []}
            if args.subtitles:
                try:
                    view = api("/x/web-interface/view", {"bvid": bv})
                    for part in view.get("pages") or []:
                        cid = part["cid"]
                        player = api("/x/player/v2", {"bvid": bv, "cid": cid})
                        tracks = (player.get("subtitle") or {}).get("subtitles") or []
                        if not tracks:
                            continue
                        track = tracks[0]
                        url = track.get("subtitle_url", "")
                        if url.startswith("//"):
                            url = "https:" + url
                        parsed = urllib.parse.urlparse(url)
                        if parsed.scheme != "https" or not (parsed.hostname or "").endswith(".hdslb.com"):
                            continue
                        subtitle = get_json(url)
                        record["subtitles"].append({"part": part.get("part"), "cid": cid,
                            "lines": [{"from": x.get("from"), "to": x.get("to"), "content": x.get("content")}
                                      for x in subtitle.get("body", [])]})
                except (OSError, ValueError, RuntimeError, KeyError) as exc:
                    print(bv, "字幕读取失败", type(exc).__name__, file=sys.stderr)
            work = ROOT / bv
            work.mkdir(parents=True, exist_ok=True)
            dest = work / (bv + ".json")
            if dest.exists():
                old = json.loads(dest.read_text(encoding="utf-8"))
                if not record["subtitles"]:
                    record["subtitles"] = old.get("subtitles", [])
            dest.write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
            print("已收集", bv, record["title"])
        if not items or not data.get("has_more"):
            break
        page += 1
    print("收集完成，视频数", len(seen))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError) as exc:
        print("读取失败，请检查收藏夹权限、网络或登录状态。错误类型", type(exc).__name__, file=sys.stderr)
        sys.exit(1)
