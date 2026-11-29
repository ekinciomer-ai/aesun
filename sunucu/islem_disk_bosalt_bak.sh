#!/bin/bash
# Ömer onayı (29.11.2026): disk %100 dolu. Ön yedek atlanır (disk dolu, yedek zaten Drive'da).
# 1) Docker: yalnız hiçbir kapsayıcının kullanmadığı VE internetten tekrar indirilebilen (RepoDigest'li) imajlar silinir.
#    Burada derlenmiş (yerel) imajlara, kapsayıcılara, birimlere dokunulmaz.
# 2) Drive'a taşıma: /opt/tampon/video15, /opt/tampon/ses, /root/tts içindeki 3 günden eski SES/VIDEO dosyaları.
#    rclone move --checksum: önce yükler, Drive kopyasının md5'i eşleşirse yereli siler. Model/kod dosyalarına dokunmaz.
set -u
bos(){ df -h / | tail -1 | awk '{print $4" (dolu "$5")"}'; }
once=$(df -B1 / | tail -1 | awk '{print $4}')
echo "NOT: önce boş: $(bos)"
docker builder prune -f >/dev/null 2>&1; docker image prune -f >/dev/null 2>&1
KUL=$(docker ps -a --format '{{.Image}}' | xargs -r docker image inspect --format '{{.Id}}' 2>/dev/null | sort -u)
sil=0; kal=0
for id in $(docker images -q --no-trunc | sort -u); do
  echo "$KUL" | grep -q "$id" && continue
  dg=$(docker image inspect --format '{{len .RepoDigests}}' "$id" 2>/dev/null || echo 0)
  if [ "$dg" -gt 0 ]; then docker rmi "$id" >/dev/null 2>&1 && sil=$((sil+1)); else kal=$((kal+1)); fi
done
echo "NOT: docker: indirilebilir kullanılmayan $sil imaj silindi · yerel derlenmiş $kal imaj korundu · şimdi boş: $(bos)"
C=/opt/aesun/drive/rclone.conf
if [ -f $C ]; then
  for d in /opt/tampon/video15 /opt/tampon/ses /root/tts; do
    [ -d "$d" ] || continue
    hedef="gdrive:aesun-arsiv$(echo $d)"
    out=$(timeout 5000 rclone --config $C move "$d" "$hedef" --checksum --min-age 72h --transfers 4 \
      --include "*.{mp4,mov,mkv,webm,wav,mp3,ogg,m4a,flac,aac,opus}" --stats-one-line --stats 0 -v 2>&1 | grep -cE "Moved|Copied \(new\)")
    hata=$(timeout 60 rclone --config $C size "$hedef" 2>&1 | tr '\n' ' ' | head -c 120)
    echo "NOT: taşındı $d → Drive aesun-arsiv: $out dosya · Drive'da: $hata · kalan yerel: $(du -sh $d | cut -f1)"
  done
else echo "NOT: Drive bağlantısı yok, taşıma atlandı"; fi
sonra=$(df -B1 / | tail -1 | awk '{print $4}')
echo "NOT: sonra boş: $(bos) · kazanılan $(( (sonra-once)/1073741824 )) GB"
exit 0
