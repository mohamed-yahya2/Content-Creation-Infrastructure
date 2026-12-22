#!/usr/bin/env bash
# حرق الترجمة على الفيديو (خط عربي من النظام)
# الاستخدام: bash Video_Automation/burn_subs.sh in.mp4 in.srt [out.mp4]
set -euo pipefail

in="${1:?الاستخدام: bash burn_subs.sh in.mp4 in.srt [out.mp4]}"
srt="${2:?محتاج ملف SRT}"
out="${3:-${in%.*}_subs.mp4}"

ffmpeg -y -hide_banner -loglevel error -i "$in" \
  -vf "subtitles='${srt}':force_style='FontSize=22,Outline=2,Alignment=2,MarginV=60'" \
  -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p \
  -c:a copy -movflags +faststart \
  "$out"

echo "تم: $out"
