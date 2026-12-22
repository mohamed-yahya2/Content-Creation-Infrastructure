#!/usr/bin/env python3
"""نطق نص بصوت محلي مجاني — Piper (piper-tts).

التثبيت:   pip install piper-tts
الصوت:     نزّل ملف .onnx + .onnx.json من huggingface.co/rhasspy/piper-voices
           (مثال عربي: ar/ar_JO/kareem/medium)
الاستخدام: python Audio/tts_piper.py "أهلاً يا نونو" --voice ar_JO-kareem-medium.onnx --out line.wav
"""
import argparse
import subprocess
import sys
from pathlib import Path


def main() -> None:
    p = argparse.ArgumentParser(description="نطق نص عبر Piper")
    p.add_argument("text")
    p.add_argument("--voice", required=True, help="مسار ملف .onnx")
    p.add_argument("--out", default="out.wav")
    p.add_argument("--speed", default="1.0", help="سرعة الكلام (0.8 بطيء، 1.2 سريع)")
    args = p.parse_args()

    if not Path(args.voice).exists():
        sys.exit(f"مش لاقي ملف الصوت: {args.voice}")

    cmd = ["piper", "-m", args.voice, "-f", args.out, "--length-scale", args.speed]
    try:
        subprocess.run(cmd, input=args.text.encode("utf-8"), check=True)
    except FileNotFoundError:
        sys.exit("piper مش متثبت. شغّل: pip install piper-tts")
    print(f"تم: {args.out}")


if __name__ == "__main__":
    main()
