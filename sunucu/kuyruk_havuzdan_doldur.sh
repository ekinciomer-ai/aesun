#!/usr/bin/env bash
# Kuyruk is kartlarinin (kuyruk/<kod>.json) medya dosyalarini sunucudaki havuzdan tamamlar.
# Video artik depoya (git) commit edilmez; video_aktar.yml onu /opt/aesun/video_bekleyen/ altina koyar.
# Depoda eski usul bir medya varsa ona dokunulmaz (geriye donuk uyumluluk).
set -u
HAVUZ="${HAVUZ:-/opt/aesun/video_bekleyen}"
eksik=0
for j in kuyruk/*.json; do
  [ -e "$j" ] || continue
  kod="$(basename "$j" .json)"
  if [ ! -f "kuyruk/$kod.mp4" ]; then
    if [ -f "$HAVUZ/$kod.mp4" ]; then
      cp "$HAVUZ/$kod.mp4" "kuyruk/$kod.mp4" && echo "NOT: $kod.mp4 havuzdan alindi"
    else
      echo "NOT: $kod icin video bulunamadi (ne depoda ne havuzda: $HAVUZ/$kod.mp4)"
      eksik=$((eksik+1))
    fi
  fi
  for e in jpg png; do
    if [ ! -f "kuyruk/$kod.$e" ] && [ -f "$HAVUZ/$kod.$e" ]; then
      cp "$HAVUZ/$kod.$e" "kuyruk/$kod.$e" && echo "NOT: $kod.$e havuzdan alindi"
    fi
  done
done
[ "$eksik" -gt 0 ] && echo "NOT: $eksik is kartinin videosu eksik; o isler atlanacak"
exit 0
