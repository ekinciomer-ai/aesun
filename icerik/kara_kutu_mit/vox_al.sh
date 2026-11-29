#!/bin/bash
# Vox çıktısını Kara Kutu hattına bağlar: KK_SD_0N__Vi.mp3 + tamam/KK_SD_0N.json
cd /home/claude/aesun
for f in sunucu/vox_kuyruk/cikti/*_kk_sd_0*_v[1-7].mp3; do
  [ -f "$f" ] || continue; b=$(basename $f .mp3); k=$(echo $b | grep -o "kk_sd_0[0-9]_v[1-7]"); e=${k%_v*}; v=${k##*_v}
  cp -f "$f" sunucu/tts_kuyruk/cikti/${e^^}__V$v.mp3
done
for n in 1 2 3 4; do cp -f icerik/kara_kutu_mit/bekleyen_tts/KK_SD_0$n.json sunucu/tts_kuyruk/tamam/KK_SD_0$n.json; done
for n in 1 2 3 4; do echo "SD$n: $(ls sunucu/tts_kuyruk/cikti/KK_SD_0${n}__V*.mp3 2>/dev/null | wc -l)/7"; done
# yeniden üretilen parçalar (_r) eskisinin üstüne yazılır
for f in sunucu/vox_kuyruk/cikti/*_kk_sd_0*_v[1-7]_r.mp3; do
  [ -f "$f" ] || continue; k=$(basename $f .mp3 | grep -o "kk_sd_0[0-9]_v[1-7]"); e=${k%_v*}; v=${k##*_v}
  cp -f "$f" sunucu/tts_kuyruk/cikti/${e^^}__V$v.mp3; echo "yeniden: ${e^^} V$v"
done
# yalın Türkçe yeniden üretim (_g, eb2_genc_dinamik) en son ve geçerli sürümdür
for f in ../../sunucu/vox_kuyruk/cikti/*_kk_sd_0*_v[1-7]_g.mp3 sunucu/vox_kuyruk/cikti/*_kk_sd_0*_v[1-7]_g.mp3; do
  [ -f "$f" ] || continue; k=$(basename $f .mp3 | grep -o "kk_sd_0[0-9]_v[1-7]"); e=${k%_v*}; v=${k##*_v}
  cp -f "$f" /home/claude/aesun/sunucu/tts_kuyruk/cikti/${e^^}__V$v.mp3; echo "T: ${e^^} V$v"
done
