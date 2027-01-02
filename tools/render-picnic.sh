set -eu
export GARDEN_OUT=$(mktemp -d)
trap 'rm -rf "$GARDEN_OUT"' EXIT
blender -b -t 6 --python-exit-code 1 -P tools/studio_scene.py -- look
for side in left right; do
  montage "$GARDEN_OUT"/"$side"??.png -background none -tile 5x4 -geometry +0+0 -quality 85 "assets/studio/$side.webp"
done
blender -b -t 6 --python-exit-code 1 -P tools/picnic_scene.py -- picnic
for shape in tall wide; do
  convert "$GARDEN_OUT"/"$shape".png -quality 88 "assets/studio/picnic-$shape.webp"
done
