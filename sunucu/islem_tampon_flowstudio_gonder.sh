#!/bin/bash
# Flow Studio: Kapadokya_Deneme klasöründeki son üretilen dosyaları (görsel/video) iş çıktısı olarak geri gönderir. Salt okuma + paketleme.
set -uo pipefail
D=/opt/tampon/flowstudio/data/output/Kapadokya_Deneme
ls -la $D 2>/dev/null | tail -6 | sed 's/^/NOT: /'
Y=$(ls -t $D/*.jpeg $D/*.jpg $D/*.png $D/*.webp $D/*.mp4 2>/dev/null | head -4)
for f in $Y; do echo "NOT: $(basename $f) $(du -h $f | cut -f1) $(docker exec flowstudio-tampon ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 /data/output/Kapadokya_Deneme/$(basename $f) 2>/dev/null)"; done
mkdir -p /opt/tampon/disari; [ -n "$Y" ] && tar czf /opt/tampon/disari/flow_gonder.tgz --transform 's#.*/#flow_#' $Y && echo "NOT: geri gönderildi"
