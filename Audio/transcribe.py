#!/usr/bin/env python3
"""تحويل صوت/فيديو إلى نص + ملف SRT — faster-whisper (MIT).

التثبيت مرة واحدة:  pip install faster-whisper
الاستخدام:          python Audio/transcribe.py clip.mp3 --lang ar --model small
"""
import argparse
import sys
from pathlib import Path


def ts(seconds: float) -> str:
    h, rem = divmod(max(seconds, 0.0), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s - int(s)) * 1000):03d}"


def main() -> None:
    p = argparse.ArgumentParser(description="تفريغ صوت/فيديو إلى SRT")
    p.add_argument("media", help="ملف الصوت أو الفيديو")
    p.add_argument("--model", default="small", help="tiny/base/small/medium/large-v3")
    p.add_argument("--lang", default="ar", help="لغة الكلام (ar للإنجليزي: en)")
    p.add_argument("--out", default=None, help="مسار ملف SRT (افتراضي: جانب الملف الأصلي)")
    args = p.parse_args()

    src = Path(args.media)
    if not src.exists():
        sys.exit(f"مش لاقي الملف: {src}")

    from faster_whisper import WhisperModel  # استيراد متأخر علشان رسالة الخطأ تكون واضحة

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(src), language=args.lang, vad_filter=True)

    out = Path(args.out) if args.out else src.with_suffix(".srt")
    lines = []
    for i, seg in enumerate(segments, start=1):
        lines.append(f"{i}\n{ts(seg.start)} --> {ts(seg.end)}\n{seg.text.strip()}\n")

    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"تم: {out}  ({len(lines)} سطر)  لغة: {info.language}")


if __name__ == "__main__":
    main()
