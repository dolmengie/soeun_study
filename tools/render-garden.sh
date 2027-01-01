#!/bin/sh
# Run from repository root with Blender 4.3 and ffmpeg (libwebp_anim).
set -eu
export GARDEN_OUT="${GARDEN_OUT:-$(mktemp -d)}"
if [ "${1:-}" != --encode ]; then
  blender -b --python-exit-code 1 -P tools/garden_scene.py -- hero
  blender -b --python-exit-code 1 -P tools/garden_scene.py -- toys
  blender -b --python-exit-code 1 -P tools/garden_scene.py -- road
fi
for car in driver traffic taxi; do
  ffmpeg -loglevel error -y -i "$GARDEN_OUT/$car.png" -c:v libwebp -quality 88 "assets/garden/$car.webp"
done
for toy in friends writing drawing rabbit spot number cooking memory poop brush tree animals car; do
  prefix=$toy
  fps=9
  if [ "$toy" = friends ]; then prefix=""; fps=13; fi
  ffmpeg -loglevel error -y -i "$GARDEN_OUT/${prefix}000.png" -c:v libwebp -quality 88 "assets/garden/$toy.webp"
  ffmpeg -loglevel error -y -framerate "$fps" -i "$GARDEN_OUT/${prefix}%03d.png" -c:v libwebp_anim -quality 78 -loop 0 -pix_fmt yuva420p "assets/garden/$toy-motion.webp"
done
