#!/usr/bin/env python3
"""تجميع مشاهد من صور + صوت واحد → فيديو — MoviePy 2.x (MIT).

التثبيت: pip install "moviepy>=2.0"
الاستخدام: python Video_Automation/assemble.py plan.json

ملف plan.json:
{
  "audio": "nono/ep01/ep01_voice.wav",
  "out": "nono/ep01/ep01.mp4",
  "size": [1280, 720],
  "scenes": [
    {"image": "nono/ep01/scene01.png", "seconds": 4.2},
    {"image": "nono/ep01/scene02.png", "seconds": 3.5}
  ]
}
"""
import json
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("الاستخدام: python assemble.py plan.json")
    plan = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))

    try:
        from moviepy import AudioFileClip, ImageClip, concatenate_videoclips
    except ImportError:
        sys.exit('MoviePy مش متثبت. شغّل: pip install "moviepy>=2.0"')

    size = tuple(plan.get("size", [1280, 720]))
    clips = []
    for sc in plan["scenes"]:
        img = Path(sc["image"])
        if not img.exists():
            sys.exit(f"مش لاقي الصورة: {img}")
        clips.append(
            ImageClip(str(img)).with_duration(float(sc["seconds"])).resized(size)
        )

    video = concatenate_videoclips(clips, method="chain")

    audio_path = plan.get("audio")
    if audio_path:
        if not Path(audio_path).exists():
            sys.exit(f"مش لاقي الصوت: {audio_path}")
        audio = AudioFileClip(audio_path)
        # لو الصوت أطول من الصور، نطوّل آخر صورة بدل ما يتقطع
        if audio.duration > video.duration:
            video = video.with_duration(audio.duration)
        video = video.with_audio(audio)

    out = plan.get("out", "out.mp4")
    video.write_videofile(out, fps=24, codec="libx264", audio_codec="aac",
                          preset="veryfast", threads=2)
    print(f"تم: {out}")


if __name__ == "__main__":
    main()
