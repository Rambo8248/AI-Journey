#!/usr/bin/env python3
"""将本地访谈音频转录为带时间戳的 Markdown，跳过已完成文件。"""
import argparse
import subprocess
import time
from pathlib import Path
import imageio_ffmpeg
from pywhispercpp.model import Model

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "12-访谈整理" / "收集"
EXTS = {".m4a", ".mp3", ".webm", ".opus", ".flv"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--watch", action="store_true", help="等待后续下载，直到停止文件出现")
    p.add_argument("--stop-file", default="/tmp/ai-journey-downloads-done")
    p.add_argument("--threads", type=int, default=8)
    p.add_argument("--partition", default="0/1", help="并行分组编号，例如 0/3")
    p.add_argument("--video", help="仅处理指定 BV 号")
    p.add_argument("--only-musk", action="store_true")
    p.add_argument("--exclude-musk", action="store_true")
    p.add_argument("--redo-musk-p6", action="store_true")
    p.add_argument("--redo-musk-p7", action="store_true")
    args = p.parse_args()
    part, total = map(int, args.partition.split("/"))
    if not 0 <= part < total:
        p.error("分组编号无效")
    model = Model("base", models_dir=str(ROOT / ".tools/models"),
                  context_params={"use_gpu": False}, n_threads=args.threads,
                  print_progress=False)
    failed = set()
    while True:
        audio = sorted((f for f in BASE.glob("*/*") if f.suffix.lower() in EXTS),
                       key=lambda f: (f.parent.name == "BV1rR4y157LC", f.stat().st_size))
        for media in audio:
            if sum(media.stem.encode("utf-8")) % total != part:
                continue
            if args.video and media.parent.name != args.video:
                continue
            is_musk = media.parent.name == "BV1rR4y157LC"
            if (args.only_musk and not is_musk) or (args.exclude_musk and is_musk):
                continue
            output = media.with_suffix(".md")
            redo = (args.redo_musk_p6 and media.stem.endswith("-P06")) or (args.redo_musk_p7 and media.stem.endswith("-P07"))
            if (output.exists() and not redo) or media in failed:
                continue
            try:
                wav = media.with_suffix(".16k.wav")
                if not wav.exists():
                    temp = media.with_suffix(".tmp.wav")
                    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-nostdin", "-loglevel", "error",
                                    "-y", "-i", str(media), "-ac", "1", "-ar", "16000",
                                    "-c:a", "pcm_s16le", str(temp)], check=True)
                    temp.replace(wav)
                bv = media.parent.name
                part_match = __import__("re").search(r"-P(\d+)$", media.stem)
                part_no = int(part_match[1]) if part_match else 1
                chinese_musk = {6, 22, 23, 24, 27, 28}
                language = "en" if bv == "BV1rR4y157LC" and part_no not in chinese_musk else "zh"
                segments = model.transcribe(str(wav), language=language, translate=False)
                lines = [f"[{s.t0 / 100:.1f}–{s.t1 / 100:.1f}] {s.text.strip()}" for s in segments]
                if not lines:
                    raise RuntimeError("识别结果为空")
                url = "https://www.bilibili.com/video/" + bv
                page = media.stem.split("-P")[-1] if "-P" in media.stem else "1"
                tmp = output.with_suffix(".tmp")
                tmp.write_text(f"# {media.stem} 转录\n\n来源 {url}?p={int(page)}\n\n本地 whisper.cpp 自动识别，时间单位为秒。\n\n" + "\n".join(lines), encoding="utf-8")
                tmp.replace(output)
                print("完成", media.name, "段数", len(lines), flush=True)
            except Exception as exc:
                failed.add(media)
                print("失败", media.name, type(exc).__name__, str(exc)[:160], flush=True)
        if not args.watch or Path(args.stop_file).exists():
            break
        time.sleep(10)

if __name__ == "__main__":
    main()
