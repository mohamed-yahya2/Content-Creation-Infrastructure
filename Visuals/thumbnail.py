#!/usr/bin/env python3
"""ثامبنيل ١٢٨٠×٧٢٠ بنص عربي واضح — Pillow.

التثبيت: pip install pillow arabic-reshaper python-bidi
الاستخدام: python Visuals/thumbnail.py bg.jpg "سر النونو" out.jpg --font /path/Cairo-Bold.ttf
"""
import argparse
import sys
from pathlib import Path

W, H = 1280, 720


def shape(text: str) -> str:
    """توصيل الحروف العربية صح. لو المكتبات مش موجودة، بيرجع النص زي ما هو."""
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display

        return get_display(arabic_reshaper.reshape(text))
    except ImportError:
        print("تنبيه: arabic-reshaper/python-bidi مش متثبتين — النص العربي ممكن يطلع مقلوب.")
        return text


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("bg")
    p.add_argument("text")
    p.add_argument("out")
    p.add_argument("--font", default=None, help="مسار خط عربي .ttf")
    p.add_argument("--size", type=int, default=96)
    args = p.parse_args()

    from PIL import Image, ImageDraw, ImageFont

    img = Image.open(args.bg).convert("RGB").resize((W, H))
    draw = ImageDraw.Draw(img, "RGBA")

    font = None
    if args.font and Path(args.font).exists():
        font = ImageFont.truetype(args.font, args.size)
    else:
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", args.size)
        except OSError:
            print("تنبيه: مفيش خط عربي — النص هيطلع صغير. مرّر --font.")
            font = ImageFont.load_default()

    txt = shape(args.text)
    box = draw.textbbox((0, 0), txt, font=font)
    tw, th = box[2] - box[0], box[3] - box[1]
    x, y = (W - tw) // 2, H - th - 70

    # شريط داكن تحت النص علشان يبان
    draw.rectangle([0, y - 30, W, H], fill=(0, 0, 0, 140))
    draw.text((x, y), txt, font=font, fill=(255, 255, 255, 255),
              stroke_width=6, stroke_fill=(0, 0, 0, 255))

    img.save(args.out, quality=92)
    print(f"تم: {args.out}")


if __name__ == "__main__":
    main()
