#!/bin/bash
set -eu
export GARDEN_OUT="$(mktemp -d)"
trap 'rm -rf "$GARDEN_OUT"' EXIT
dest=assets/studio
mkdir -p "$dest"
[ "$#" -gt 0 ] || set -- rooms kitchen guests pantry bath
for mode in "$@"; do
  blender -b --python-exit-code 1 -P tools/studio_scene.py -- "$mode"
  if [ "$mode" = pantry ]; then montage "$GARDEN_OUT"/pan??.png -background none -tile 7x5 -geometry +0+0 "$GARDEN_OUT"/pantry.png; fi
  if [ "$mode" = guests ];then
    montage "$GARDEN_OUT"/guest*.png -background none -tile 5x4 -geometry +0+0 "$GARDEN_OUT"/pals.png
    montage "$GARDEN_OUT"/bite*.png -background none -tile 5x4 -geometry +0+0 "$GARDEN_OUT"/eating.png
    for name in hop cook;do
      ffmpeg -v error -y -framerate 15 -i "$GARDEN_OUT/$name%02d.png" -loop 0 -c:v libwebp_anim -quality 78 "$dest/$name.webp"
    done
  fi
  for file in "$GARDEN_OUT"/*.png;do
    case $(basename "$file") in pan??.png|bite*|guest*|cook[0-9]*|hop[0-9]*) continue;;esac
    ffmpeg -v error -y -i "$file" -c:v libwebp -quality 88 "$dest/$(basename "$file" .png).webp"
  done
done
