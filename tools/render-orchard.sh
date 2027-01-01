#!/bin/sh
set -eu
export GARDEN_OUT="$(mktemp -d)"
trap 'rm -rf "$GARDEN_OUT"' EXIT
dest=assets/orchard
mkdir -p "$dest"
for mode in stall bunny bear;do
 blender -b --python-exit-code 1 -P tools/orchard_scene.py -- "$mode"
 if [ "$mode" = stall ];then
   for name in crate orchard awning;do
    ffmpeg -v error -y -i "$GARDEN_OUT/$name.png" -c:v libwebp -quality 88 "$dest/$name.webp"
   done
 else
   ffmpeg -v error -y -i "$GARDEN_OUT/${mode}00.png" -c:v libwebp -quality 90 "$dest/$mode.webp"
   ffmpeg -v error -y -framerate 16 -i "$GARDEN_OUT/$mode%02d.png" -loop 0 -c:v libwebp_anim -quality 78 "$dest/$mode-cheer.webp"
 fi
done
