#!/bin/sh
set -eu
export GARDEN_OUT="${GARDEN_OUT:-$(mktemp -d)}"
for mode in "$@";do
 blender -b --python-exit-code 1 -P tools/world_scene.py -- "$mode"
 case $mode in
 hello) ffmpeg -y -loglevel error -framerate 15 -i "$GARDEN_OUT/hello%02d.png" -loop 0 -c:v libwebp_anim -quality 82 assets/world/hello.webp;;
 pattern)
  ffmpeg -y -loglevel error -i "$GARDEN_OUT/pattern02.png" -c:v libwebp -quality 90 assets/garden/pattern.webp
  ffmpeg -y -loglevel error -framerate 10 -i "$GARDEN_OUT/pattern%02d.png" -loop 0 -c:v libwebp_anim -quality 84 assets/garden/pattern-motion.webp;;
 faces|food)
  pre=${mode%s}
  ffmpeg -y -loglevel error -i "$GARDEN_OUT/$pre%02d.png" -vf "tile=5x4" -frames:v 1 -c:v libwebp -quality 88 "assets/world/$mode.webp";;
 *) for img in "$GARDEN_OUT"/"$mode"*.png;do
    ffmpeg -y -loglevel error -i "$img" -c:v libwebp -quality 87 "assets/world/$(basename "$img" .png).webp"
   done;;
 esac
done
