#!/usr/bin/env bash
# Usage: cut_vertical.sh <video> <start_sec> <end_sec> <out.mp4> [crop|blur]
# crop = center crop to 9:16 ; blur = full frame on blurred 9:16 background
set -euo pipefail
src="$1"; s="$2"; e="$3"; out="$4"; mode="${5:-crop}"
if [ "$mode" = crop ]; then
  vf="crop='min(iw,ih*9/16)':ih,scale=1080:1920:flags=lanczos,setsar=1"
  ffmpeg -y -loglevel error -ss "$s" -to "$e" -i "$src" -vf "$vf" \
    -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 160k -movflags +faststart "$out"
else
  ffmpeg -y -loglevel error -ss "$s" -to "$e" -i "$src" -filter_complex \
    "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=25:2[bg];[0:v]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1" \
    -c:v libx264 -preset medium -crf 20 -c:a aac -b:a 160k -movflags +faststart "$out"
fi
