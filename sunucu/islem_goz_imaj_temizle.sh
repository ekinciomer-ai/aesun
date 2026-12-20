#!/bin/bash
# AE Göz: yalnız çalışan kapsayıcının kullanmadığı goz-servis imajlarını siler (başarısız güncellemeden kalan).
# Başka hiçbir uygulamanın imajına dokunmaz.
set -u
KULLANILAN=$(docker inspect goz-servis --format '{{.Image}}' 2>/dev/null)
for i in $(docker images goz-servis --format '{{.ID}}' | sort -u); do
  if [ -n "$KULLANILAN" ] && [ "sha256:$(docker inspect $i --format '{{.Id}}' | sed 's/sha256://')" != "$KULLANILAN" ]; then
    docker rmi -f "$i" >/dev/null 2>&1 && echo "NOT: silindi goz-servis imajı $i"
  fi
done
echo "NOT: disk boş: $(df -h --output=avail / | tail -1 | tr -d ' ')"
