#!/bin/zsh
# Build one zip per class, plus one with everything, into dist/.
#   scripts/class-zips.sh            build only
#   scripts/class-zips.sh --publish  build, then publish them as the latest GitHub release
# Stable download links (the same after every publish):
#   https://github.com/antmgarcia/skill-academy-files/releases/latest/download/<class-folder>.zip
#   https://github.com/antmgarcia/skill-academy-files/releases/latest/download/skill-academy-files.zip
set -euo pipefail
cd "${0:A:h}/.."
REPO=antmgarcia/skill-academy-files
export COPYFILE_DISABLE=1   # no ._ AppleDouble files inside the zips

rm -rf dist && mkdir dist
for d in class-*/; do
  d=${d%/}
  zip -rqX "dist/$d.zip" "$d" LICENSE -x '*.DS_Store'
done
zip -rqX dist/skill-academy-files.zip class-* gallery README.md LICENSE -x '*.DS_Store'
ls -1 dist | wc -l | xargs echo "zips built:"

if [[ ${1:-} == --publish ]]; then
  tag="files-$(date +%Y%m%d-%H%M)"
  gh release create "$tag" dist/*.zip --repo "$REPO" --title "Class files $(date +%Y-%m-%d)" --notes "One zip per class, and skill-academy-files.zip with everything." --latest
  echo "published $tag"
fi
