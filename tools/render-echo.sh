set -eu
export GARDEN_OUT=$(mktemp -d)
trap 'rm -rf "$GARDEN_OUT"' EXIT
blender -b -t 5 -P tools/echo_scene.py -- echo
cd "$GARDEN_OUT"
for name in still a b z;do
 if [ "$name" = still ];then
  convert still.png -quality 90 "$OLDPWD/assets/garden/echo.webp"
 else
  montage "$name"?.png -tile 5x1 -geometry +0+0 -background none -quality 88 "$OLDPWD/assets/echo/$name.webp"
 fi
done
ffmpeg -loglevel error -framerate 8 -i a%d.png -framerate 8 -i b%d.png -filter_complex '[0:v]split[a][b];[b]reverse[r];[1:v]split[c][d];[d]reverse[s];[a][r][c][s]concat=n=4:v=1:a=0,scale=360:240' -c:v libwebp_anim -quality 78 -loop 0 -y "$OLDPWD/assets/garden/echo-motion.webp"
