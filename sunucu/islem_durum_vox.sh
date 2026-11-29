#!/bin/bash
# Salt okunur: Vox (Ses Atölyesi) sohbet işlerinin ilerlemesi — yalnız sayı ve kod, metin yok
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}' 2>/dev/null)/ses
echo "NOT: hazir_mp3=$(ls $V/cikti 2>/dev/null | grep -c 'kk_sd_') kuyruk=$(ls $V/kuyruk 2>/dev/null | grep -c 'kk_sd_')"
echo "NOT: son=$(ls -t $V/cikti 2>/dev/null | grep 'kk_sd_' | head -3 | tr '\n' ' ')"
