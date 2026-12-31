#!/usr/bin/env bash
# Usage: render_all.sh <video> [crop|blur]   -> writes <repo>/clips/clip_XX_<slug>.mp4
set -euo pipefail
src="$1"; mode="${2:-crop}"; dir="$(cd "$(dirname "$0")" && pwd)"
tail -n +2 "$dir/clips.csv" | while IFS=, read -r rank s e score slug; do
  s2=$(python3 -c "print(max(0,$s-0.15))"); e2=$(python3 -c "print($e+0.25)")
  out="$dir/../clips/clip_${rank}_${slug}.mp4"
  echo "-> $out ($s2 - $e2)"; "$dir/cut_vertical.sh" "$src" "$s2" "$e2" "$out" "$mode" </dev/null
done
