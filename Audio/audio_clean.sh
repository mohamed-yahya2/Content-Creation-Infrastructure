#!/usr/bin/env bash
# تنضيف الصوت + ظبط المستوى (يوتيوب: -16 LUFS)
# الاستخدام: bash Audio/audio_clean.sh in.wav [out.wav]
set -euo pipefail

in="${1:?الاستخدام: bash audio_clean.sh in.wav [out.wav]}"
out="${2:-${in%.*}_clean.wav}"

ffmpeg -y -hide_banner -loglevel error -i "$in" \
  -af "highpass=f=80,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" \
  -ar 48000 -ac 1 "$out"

echo "تم: $out"
