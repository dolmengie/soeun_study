set -eu
export GARDEN_OUT=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1
trap 'rm -rf "$GARDEN_OUT"' EXIT
blender -b -t 6 --python-exit-code 1 -P tools/clinic_scene.py -- clinic
mkdir -p assets/clinic
for f in "$GARDEN_OUT"/*.png; do
  convert "$f" -quality 89 "assets/clinic/$(basename "$f" .png).webp"
done
