#!/usr/bin/env python3
"""按论文清单下载公开原文，已有且有效的文件会跳过。"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen
import argparse
import json
import time

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "09-论文精读"
DEST = LIB / "论文原文"

def valid(data, kind):
    return (data.startswith(b"%PDF-") and b"%%EOF" in data[-2048:]) if kind == "pdf" else (
        b"<html" in data[:5000].lower() or b"<!doctype html" in data[:5000].lower())

def download(row):
    ident = row["id"]
    kind = row.get("format", "pdf")
    url = row.get("download_url", f"https://arxiv.org/pdf/{ident}")
    path = DEST / f"{ident}.{kind}"
    if path.exists() and valid(path.read_bytes(), kind):
        return ident, "已有"
    for attempt in range(4):
        try:
            req = Request(url, headers={"User-Agent": "AI-Journey research library/1.0"})
            with urlopen(req, timeout=120) as response:
                data = response.read()
            if not valid(data, kind):
                raise ValueError("原文格式校验失败")
            temp = path.with_suffix(path.suffix + ".tmp")
            temp.write_bytes(data)
            temp.replace(path)
            return ident, "完成"
        except Exception as exc:
            error = str(exc)
            time.sleep(2 ** attempt)
    return ident, "失败 " + error

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="可选，只下载指定清单编号")
    args = parser.parse_args()
    rows = json.loads((LIB / "论文清单.json").read_text())
    if args.ids:
        unknown = set(args.ids) - {r["id"] for r in rows}
        if unknown:
            parser.error("清单中没有 " + ", ".join(sorted(unknown)))
        rows = [r for r in rows if r["id"] in args.ids]
    DEST.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(download, rows))
    for ident, status in results:
        print(ident, status)
    if any(status.startswith("失败") for _, status in results):
        raise SystemExit(1)

if __name__ == "__main__":
    main()
