#!/bin/bash
# Tampon bölge: Vids MCP (GTAI-1/vids-mcp, ISC — MIT eşdeğeri izinli lisans, sabit sürüm) — Google Vids'i Claude'a kullandırır.
# Ayrı kapsayıcı (vids-tampon): kendi kodu, kendi bellek/işlemci sınırı. Flow Studio'nun Chrome'una (aynı Google oturumu)
# CDP ile bağlanır; ağ ad alanını paylaşır, Chrome'u kendisi açmaz. Flow Studio'ya hiçbir şekilde yazmaz/yeniden başlatmaz.
# Dosyalar yalnız /data/vids altına (Chrome'un da gördüğü yol, yükleme için gerekli).
# Geri dönüş: docker rm -f vids-tampon && rm -rf /opt/tampon/vids /opt/tampon/flowstudio/data/vids
set -uo pipefail
SURUM=a90da5c3578afc652c256b67a3bf98b5622d55c9
D=/opt/tampon/vids; FS=/opt/tampon/flowstudio; IMAJ=vids-tampon:${SURUM:0:7}
BOS_GB=$(df -BG / | tail -1 | awk '{gsub("G","",$4); print $4}')
[ "${BOS_GB:-0}" -lt 5 ] && { echo "NOT: HATA disk boş alanı 5 GB altında"; exit 1; }
docker ps --filter name=flowstudio-tampon --format '{{.Status}}' | grep -q Up || { echo "NOT: HATA flowstudio-tampon çalışmıyor (Vids onun Chrome'unu kullanır)"; exit 1; }
mkdir -p $D

# 1) Kod + tarama
rm -rf $D/kod.yeni && git clone -q https://github.com/GTAI-1/vids-mcp $D/kod.yeni && git -C $D/kod.yeni checkout -q $SURUM \
  || { echo "NOT: HATA kod indirilemedi"; rm -rf $D/kod.yeni; exit 1; }
rm -rf $D/kod && mv $D/kod.yeni $D/kod
echo "NOT: sürüm $(git -C $D/kod log -1 --format='%h %cs') · lisans $(grep -m1 '"license"' $D/kod/package.json | tr -d ' ,')"
say() { grep -rIl --exclude-dir=.git -E "$1" $D/kod/src $D/kod/scripts 2>/dev/null | wc -l; }
echo "NOT: tarama: curl|sh=$(say 'curl[^|]*\|[[:space:]]*(ba)?sh') eval=$(say '[^a-zA-Z_.]eval\(') ssh=$(say '\.ssh/') postinstall=$(grep -c postinstall $D/kod/package.json) dış-adres=$(grep -rIohE 'https?://[a-z0-9.-]+' $D/kod/src | sort -u | grep -v 127.0.0.1 | tr '\n' ' ')"

# 2) İmaj: node 22 + ffmpeg, kod derlenir; root değil
cat > $D/Dockerfile <<'DF'
FROM node:22-bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg ca-certificates && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY kod/package.json kod/package-lock.json ./
RUN npm ci --ignore-scripts --no-audit --no-fund
COPY kod/ ./
RUN npx tsc && npm prune --omit=dev --ignore-scripts && chown -R node:node /app
USER node
CMD ["sleep","infinity"]
DF
docker build -q -t $IMAJ -f $D/Dockerfile $D >/tmp/vb.txt 2>&1 || { tail -8 /tmp/vb.txt | sed 's/^/NOT: /'; echo "NOT: HATA imaj kurulamadı"; exit 1; }
echo "NOT: imaj hazır $(docker image inspect $IMAJ --format '{{.Size}}' | awk '{printf "%.2f GB", $1/1e9}')"

# 3) Klasörler (Flow Studio verisinin içinde ayrı alt klasör; sahibi aynı kullanıcı)
UIDN=$(stat -c %u $FS/data); GIDN=$(stat -c %g $FS/data)
mkdir -p $FS/data/vids/home $FS/data/vids/cikti $FS/data/vids/girdi && chown -R $UIDN:$GIDN $FS/data/vids
PORT=$(python3 -c "import json;print(json.load(open('$FS/data/config/chrome.json')).get('port',9333))" 2>/dev/null || echo 9333)

# 4) Kapsayıcı
docker rm -f vids-tampon >/dev/null 2>&1
docker run -d --name vids-tampon --restart unless-stopped --network container:flowstudio-tampon --user $UIDN:$GIDN \
  -m 1g --cpus 1 --pids-limit 512 --security-opt no-new-privileges --cap-drop ALL \
  -v $FS/data/vids:/data/vids \
  -e VIDS_MCP_CDP_PORT=$PORT -e VIDS_MCP_HOME=/data/vids/home -e VIDS_MCP_OUTPUT=/data/vids/cikti \
  -e VIDS_MCP_CHROME=/yok/chrome -e HOME=/data/vids/home \
  --log-opt max-size=5m --log-opt max-file=2 $IMAJ >/dev/null || { echo "NOT: HATA kapsayıcı başlamadı"; exit 1; }
sleep 5
echo "NOT: kapsayıcı $(docker ps --filter name=vids-tampon --format '{{.Status}}') · CDP portu $PORT"

# 5) Ücretsiz durum denemesi (hiçbir şey üretmez): oturum, hesap, açık video
timeout 300 docker exec vids-tampon node scripts/vcall.mjs vids_status '{}' >/tmp/vs.txt 2>&1; k=$?
python3 - <<'PY'
import re,json
t=open('/tmp/vs.txt',encoding='utf-8',errors='replace').read()
t=re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+','<e-posta>',t)
try:
    j=json.loads(t[t.index('{'):])
    j.pop('playbook',None)
    print('NOT: vids_status '+json.dumps(j,ensure_ascii=False)[:900])
except Exception:
    print('NOT: vids_status ham: '+' '.join(t.split())[:700])
PY
[ $k -ne 0 ] && echo "NOT: durum çağrısı kodu $k"
rm -f /tmp/vs.txt
echo "NOT: flowstudio etkilenmedi mi: $(docker ps --filter name=flowstudio-tampon --format '{{.Status}}') · portal $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://portal.aksarayenerji.net/) · cutkoda $(curl -s -o /dev/null -w '%{http_code}' --max-time 10 https://cutkoda.com/)"
echo "NOT: vids kurulumu tamam"
