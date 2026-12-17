#!/bin/bash
# Salt okunur: Düğüm serisi videolarının herkese açık istatistikleri (izlenme, beğeni, yorum, durum).
set -euo pipefail
D=/opt/aesun/youtube
python3 - "$D" <<'PY'
import json, os, sys, glob, urllib.request, urllib.parse
D = sys.argv[1]
IDS = {"TTUcPCFWCSw": "IZBARCO", "8AG4U8Axw14": "SEKIZ", "1qqzWjbCS84": "KAZIK", "cKG1LDw-Rdw": "CAMADAN"}
ist = json.load(open(os.path.join(D, "istemci.json"), encoding="utf-8"))
for f in sorted(glob.glob(os.path.join(D, "kanallar", "*.json"))):
    try:
        t = json.load(open(f, encoding="utf-8"))
        b = urllib.parse.urlencode({"client_id": ist["client_id"], "client_secret": ist["client_secret"], "refresh_token": t["refresh_token"], "grant_type": "refresh_token"}).encode()
        tok = json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=b), timeout=30))["access_token"]
        r = json.load(urllib.request.urlopen(urllib.request.Request(
            "https://www.googleapis.com/youtube/v3/videos?part=status,statistics,snippet&id=" + ",".join(IDS), headers={"Authorization": f"Bearer {tok}"}), timeout=40))
        for v in r.get("items", []):
            s = v.get("statistics", {}); st = v["status"]
            print(f"NOT: DUGUM {IDS[v['id']]} {st.get('privacyStatus')} yay={v['snippet'].get('publishedAt','')[:16]} plan={st.get('publishAt','-')} "
                  f"izlenme={s.get('viewCount')} begeni={s.get('likeCount')} yorum={s.get('commentCount')}")
        break
    except Exception as e:
        print(f"NOT: deneme {type(e).__name__}")
PY
