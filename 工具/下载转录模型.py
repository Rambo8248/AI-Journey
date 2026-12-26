"""分段续传 Whisper base 模型。"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import re
import time
import requests

root = Path(__file__).resolve().parent.parent / ".tools" / "models"
root.mkdir(parents=True, exist_ok=True)
dest = root / "ggml-base.bin"
part = root / "ggml-base.bin.part"
url = "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin"


def fetch(start, end, path):
    for attempt in range(8):
        offset = start + (path.stat().st_size if path.exists() else 0)
        if offset > end:
            return
        try:
            with requests.get(url, headers={"Range": f"bytes={offset}-{end}"},
                              stream=True, timeout=(25, 40)) as r:
                r.raise_for_status()
                cr = r.headers.get("Content-Range", "")
                if r.status_code != 206 or not cr.startswith(f"bytes {offset}-"):
                    raise RuntimeError("服务器不支持所需的分段下载")
                with path.open("ab") as f:
                    for chunk in r.iter_content(256 * 1024):
                        if chunk:
                            f.write(chunk)
            if path.stat().st_size != end - start + 1:
                raise OSError("分段长度不匹配")
            return
        except (requests.RequestException, OSError) as exc:
            print("续传分段", start, attempt + 1, type(exc).__name__, flush=True)
            time.sleep(2)
    raise RuntimeError(f"分段 {start} 下载失败")


def main():
    if dest.exists():
        print("模型已存在", dest)
        return
    for attempt in range(5):
        try:
            with requests.get(url, headers={"Range": "bytes=0-0"}, stream=True,
                              timeout=(25, 40)) as r:
                r.raise_for_status()
                match = re.fullmatch(r"bytes 0-0/(\d+)", r.headers.get("Content-Range", ""))
                if not match:
                    raise RuntimeError("无法获取模型长度")
                total = int(match.group(1))
            break
        except requests.RequestException:
            if attempt == 4:
                raise
    start = part.stat().st_size if part.exists() else 0
    if start > total:
        raise RuntimeError("已有文件长度异常")
    step = 16 * 1024 * 1024
    ranges = [(i, min(i + step - 1, total - 1), root / f"base-{i}.part")
              for i in range(start, total, step)]
    with ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(lambda t: fetch(*t), ranges))
    with part.open("ab") as output:
        for _, _, path in ranges:
            with path.open("rb") as source:
                import shutil
                shutil.copyfileobj(source, output)
    if part.stat().st_size != total:
        raise RuntimeError("模型长度不匹配")
    part.replace(dest)
    for _, _, path in ranges:
        path.unlink()
    print("模型已保存", dest, flush=True)


if __name__ == "__main__":
    main()
