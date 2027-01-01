set -eu
export GARDEN_OUT=$(mktemp -d)
trap 'rm -rf "$GARDEN_OUT"' EXIT
blender -b -t 5 --python-exit-code 1 -P tools/story_scene.py -- post
cd "$GARDEN_OUT"
convert p4.png -quality 90 "$OLDPWD/assets/garden/story.webp"
montage p?.png -tile 9x1 -geometry +0+0 -background none -quality 84 "$OLDPWD/assets/garden/story-poses.webp"
ffmpeg -loglevel error -framerate 6 -i p%d.png -filter_complex '[0:v]split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0,scale=360:240' -c:v libwebp_anim -quality 78 -loop 0 -y "$OLDPWD/assets/garden/story-motion.webp"
