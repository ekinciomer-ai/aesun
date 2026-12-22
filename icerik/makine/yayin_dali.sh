#!/bin/bash
# yayin_dali.sh <video.mp4>... : bitmiş videoları makine-yayin dalına koyar (havuz oradan indirir). Dal tek commit'tir; geçmiş birikmez.
set -e; U=$(git -C "$(dirname "$0")" remote get-url origin); T=$(mktemp -d); cd "$T"; git init -q; git config user.name aesun-yayin; git config user.email yayin@users.noreply.github.com; git checkout -q --orphan x
for f in "$@"; do cp "$f" .; done; git add -A; git commit -qm "Makinenin İçinde yayın dosyaları"; git push -q -f "$U" HEAD:refs/heads/makine-yayin; ls -la *.mp4; rm -rf "$T"
