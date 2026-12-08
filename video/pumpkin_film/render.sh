#!/bin/bash
# kullanım: render.sh <işçi_no>  — iş listesini sırayla çizer
cd /root/tampon/yumurta-stili/engine
if [ "$1" = 1 ]; then J="pumpkin-pasaport:3.967:19.2:a1 pumpkin-ninja:4.567:17.8:b1 pumpkin-cati:0:14.8:c1"; else J="pumpkin-pasaport:19.2:34.3:a2 pumpkin-ninja:17.8:31.1:b2 pumpkin-cati:14.8:29.6:c2"; fi
for j in $J; do IFS=: read s f t n <<< "$j"; [ -f ../stories/$s/out/${n}.mp4 ] && [ -f /home/claude/film/ok_$n ] && continue
  node render.mjs $s --scale=0.75 --from=$f --to=$t --name=$n > /home/claude/film/log_$n.txt 2>&1 && touch /home/claude/film/ok_$n; echo "$n bitti $(date +%T)"; done
