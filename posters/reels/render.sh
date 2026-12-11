#!/usr/bin/env bash
# Render every reel project in build/ to renders/<name>.mp4 (-15 LUFS). Usage: posters/reels/render.sh [names...]
export HYPERFRAMES_BROWSER_PATH=${HYPERFRAMES_BROWSER_PATH:-/opt/pw-browsers/chromium-1243/chrome-linux64/chrome}
cd "$(dirname "$0")"
names=("$@"); [ ${#names[@]} -eq 0 ] && names=($(ls build))
r() { (cd "build/$1" && npx --yes hyperframes@0.9.72 render -q delivery -o raw.mp4 > render.log 2>&1 &&
  ffmpeg -nostdin -v error -y -i raw.mp4 -c:v libx264 -crf 20 -preset slow -pix_fmt yuv420p -af "alimiter=limit=0.79:level=false,loudnorm=I=-15:TP=-2:LRA=11,alimiter=limit=0.8:level=false" -ar 48000 -c:a aac -b:a 192k -movflags +faststart "../../renders/$1.mp4" &&
  rm -f raw.mp4 && echo "OK $1" || echo "FAIL $1"); }
i=0; for n in "${names[@]}"; do r "$n" & i=$((i+1)); [ $((i % 2)) -eq 0 ] && wait; done; wait
