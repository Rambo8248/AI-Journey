#!/usr/bin/env python3
"""单篇访谈优先获取字幕，缺失时下载音频并本地转录。"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "12-访谈整理" / "收集"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("url", help="单个 B 站视频链接")
    p.add_argument("--model", default="base", help="whisper.cpp 多语言模型名")
    args = p.parse_args()
    import re
    match = re.fullmatch(r"https://(?:www\.)?bilibili\.com/video/(BV[0-9A-Za-z]+)/?(?:\?.*)?", args.url)
    if not match:
        p.error("请使用单个 B 站 BV 视频链接")
    bv = match.group(1)
    work = BASE / bv
    work.mkdir(parents=True, exist_ok=True)
    url = "https://www.bilibili.com/video/" + bv
    common = [sys.executable, "-m", "yt_dlp", "--no-playlist", "-o", str(work / "%(id)s.%(ext)s")]
    subprocess.run(common + ["--skip-download", "--write-subs", "--write-auto-subs",
                             "--sub-langs", "zh.*,en.*", "--sub-format", "best", url], check=False)
    subs = sorted(p for p in work.iterdir() if p.suffix in (".srt", ".vtt", ".json"))
    for sub in subs:
        content = sub.read_text(encoding="utf-8")
        if sub.suffix == ".json":
            try:
                data = json.loads(content)
                content = "\n".join(f"[{x['from']:.1f}–{x['to']:.1f}] {x['content']}" for x in data["body"])
            except (KeyError, ValueError, TypeError):
                continue
        if len(content.strip()) > 30:
            (work / (bv + ".md")).write_text(f"# {bv} 转录\n\n来源 {url}\n\n依据 B 站字幕 {sub.name}\n\n{content}", encoding="utf-8")
            print("已使用字幕", sub.name)
            return
    subprocess.run(common + ["-f", "bestaudio/best", url], check=True)
    media = [x for x in work.iterdir() if x.suffix.lower() in (".m4a", ".mp3", ".mp4", ".webm", ".opus", ".flv", ".wav")]
    if not media:
        raise RuntimeError("未取得音频文件")
    transcribe_media(media[0], args.model, work / (bv + ".md"), url, bv)
    print("转录完成", bv)


def transcribe_media(media, model_name, output, url, title):
    import imageio_ffmpeg
    from pywhispercpp.model import Model
    wav = media.with_suffix(".16k.wav")
    if not wav.exists():
        subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-nostdin", "-loglevel", "error",
                        "-i", str(media), "-ac", "1", "-ar", "16000",
                        "-c:a", "pcm_s16le", str(wav)], check=True)
    model_dir = ROOT / ".tools" / "models"
    if model_name == "base" and not (model_dir / "ggml-base.bin").is_file():
        raise RuntimeError("请先运行 工具/下载转录模型.py 下载完整模型")
    model = Model(model_name, models_dir=str(model_dir), context_params={"use_gpu": False}, print_progress=True)
    segments = model.transcribe(str(wav), language="zh", translate=False)
    lines = [f"[{s.t0 / 100:.1f}–{s.t1 / 100:.1f}] {s.text.strip()}" for s in segments]
    output.write_text(f"# {title} 转录\n\n来源 {url}\n\n依据本地 whisper.cpp 语音识别，时间单位为秒。\n\n" + "\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
