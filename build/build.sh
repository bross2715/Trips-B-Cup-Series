#!/bin/sh
# Rebuild the site: sh build/build.sh   (needs python3 with Pillow, and the DejaVu fonts)
set -e
export PYTHONHASHSEED=0
cd "$(dirname "$0")"
mkdir -p out
python3 -c "exec(open('scripts/build.py').read())"
cp out/trips-b-preview.html out/index.html
python3 scripts/split_assets.py
cp out/index.html ../index.html
rm -rf ../assets && cp -r out/assets ../assets
