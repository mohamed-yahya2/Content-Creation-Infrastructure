#!/usr/bin/env bash
# فيديو أفقي → شورت عمودي 9:16 مع ظبط مستوى الصوت
# الاستخدام: bash Video_Automation/make_short.sh in.mp4 [out.mp4]
set -euo pipefail

in="${1:?الاستخدام: bash make_short.sh in.mp4 [out.mp4]}"
out="${2:-${in%.*}_short.mp4}"

ffmpeg -y -hide_banner -loglevel error -i "$in" \
  -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1" \
  -af "loudnorm=I=-16:TP=-1.5:LRA=11" \
  -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p \
  -c:a aac -b:a 128k -movflags +faststart \
  "$out"

echo "تم: $out"
