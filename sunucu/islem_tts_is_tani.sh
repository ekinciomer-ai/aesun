#!/bin/bash
# Salt okur teşhis: seslendirme kapsayıcısında uret.py'yi kısa bir deneme işiyle çalıştırır, hatayı gösterir (kalıcı yazma yok, /tmp).
set -u
D=$(mktemp -d); chmod 755 $D; mkdir -p $D/kuyruk $D/cikti $D/kutuphane; chmod 777 $D/cikti; chmod 755 $D/kuyruk $D/kutuphane
cp sunucu/tts/uret.py $D/ 2>/dev/null || cp /tmp/aesun_paket/sunucu/tts/uret.py $D/
cp /tmp/aesun_paket/sunucu/tts/kutuphane/SES_KUTUPHANESI.json $D/kutuphane/ 2>/dev/null
printf '%s' '{"kod":"TANI","motor":"gemini","ses":"charon","model_tercih":"gemini-3.1-flash-tts-preview","model_kilit":true,"parcalar":[{"ad":"A","ses":"charon","tek_istek":true,"ton":"anlatici","metin":"Deneme bir iki."}]}' > $D/kuyruk/TANI.json; chmod 644 $D/kuyruk/TANI.json $D/uret.py
EF=$(mktemp); for KA in gemini_api_key_716744873763 gemini_api_anahtar_nasilyapildi gemini_api_key; do KV=$(/opt/aesun/kasa_coz.sh "$KA" 2>/dev/null) || KV=""; [ -n "$KV" ] && printf 'KASA_%s=%s\n' "$KA" "$KV" >> "$EF"; unset KV; done
echo "NOT: anahtar sayısı $(wc -l < $EF)"
cd $D && timeout 300 docker run --rm --env-file "$EF" --memory 1g --cpus 2 -v "$PWD:/work" aesun-tts:1 python /work/uret.py > $D/log.txt 2>&1; echo "NOT: çıkış kodu $?"
grep -v -i "key\|anahtar=" $D/log.txt | tail -15 | sed 's/^/NOT: | /'
ls -la $D/cikti | sed 's/^/NOT: cikti /'
rm -rf $D "$EF"; exit 0
