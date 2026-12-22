# وصفات FFmpeg جاهزة

```bash
# ١) مدة ملف
ffprobe -v error -show_entries format=duration -of csv=p=0 in.mp4

# ٢) صور + صوت واحد → فيديو
ffmpeg -y -f concat -safe 0 -i list.txt -i voice.wav -shortest \
  -c:v libx264 -pix_fmt yuv420p -c:a aac out.mp4

# ٣) دمج كليبات مختلفة الأحجام (نفس الكودك)
ffmpeg -y -f concat -safe 0 -i clips.txt -c copy out.mp4

# ٤) ٩:١٦ مع قص ذكي
ffmpeg -y -i in.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" -c:a copy out.mp4

# ٥) حرق ترجمة
ffmpeg -y -i in.mp4 -vf "subtitles=in.srt" -c:a copy out.mp4

# ٦) ظبط الصوت لـ -16 LUFS
ffmpeg -y -i in.mp4 -af loudnorm=I=-16:TP=-1.5:LRA=11 -c:v copy out.mp4

# ٧) أول ٣ ثواني (هوك) من فيديو
ffmpeg -y -ss 0 -t 3 -i in.mp4 -c copy hook.mp4

# ٨) صورة من الفيديو (ثامبنيل خام)
ffmpeg -y -ss 2 -i in.mp4 -frames:v 1 shot.png
```
