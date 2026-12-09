#!/bin/bash
# Kuyunun Ağzı v2: tek parça büyük anlatıcı işi (ka5_anlatici) Vox süresini aşıyor; kuyruktan çekilir,
# yerine küçük parçalı işler (ka5n_*) gelir. Yalnız bu işe dokunur.
V=$(docker volume inspect aesun_aesun_veri -f '{{.Mountpoint}}' 2>/dev/null)/ses
mkdir -p $V/arsiv_ka5
for d in isleniyor kuyruk; do for f in $V/$d/*_ka5_anlatici.json; do [ -f "$f" ] && mv "$f" $V/arsiv_ka5/ && echo "NOT: cekildi $d/$(basename $f)"; done; done
for f in $V/durum/*_ka5_anlatici.json; do [ -f "$f" ] && python3 - "$f" <<'PY'
import json,sys; p=sys.argv[1]; d=json.load(open(p)); d["durum"]="iptal"; d["hata"]="parçalara bölündü (ka5n_*)"; json.dump(d,open(p,"w"),ensure_ascii=False,indent=1)
PY
done
chown -R 1001:1001 $V/arsiv_ka5 $V/durum 2>/dev/null; exit 0
