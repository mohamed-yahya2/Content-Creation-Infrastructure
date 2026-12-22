#!/usr/bin/env python3
"""إزالة خلفية صورة أو فولدر كامل — rembg (MIT).

التثبيت: pip install rembg pillow
الاستخدام: python Visuals/remove_bg.py input.png output.png
           python Visuals/remove_bg.py images_in/ images_out/
"""
import sys
from pathlib import Path

EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def main() -> None:
    if len(sys.argv) != 3:
        sys.exit("الاستخدام: python remove_bg.py <input> <output>")
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    try:
        from rembg import remove
    except ImportError:
        sys.exit("rembg مش متثبت. شغّل: pip install rembg")

    if src.is_dir():
        dst.mkdir(parents=True, exist_ok=True)
        files = [f for f in sorted(src.iterdir()) if f.suffix.lower() in EXTS]
        for f in files:
            out = dst / (f.stem + ".png")
            out.write_bytes(remove(f.read_bytes()))
            print(f"تم: {out}")
        print(f"خلصنا {len(files)} صورة")
    else:
        dst.write_bytes(remove(src.read_bytes()))
        print(f"تم: {dst}")


if __name__ == "__main__":
    main()
