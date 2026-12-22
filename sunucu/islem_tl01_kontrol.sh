#!/bin/bash
# Tarım Lab uzun 01: TL_TR kanalı sunucuya bağlı mı? (kimlik yazılmaz)
python3 - <<'PY'
import json, os
D = "/opt/aesun/youtube"
kk = json.load(open(D + "/kanal_kod.json")) if os.path.exists(D + "/kanal_kod.json") else {}
for k in ("TL_TR", "TL_EN", "TL_ES"):
    v = kk.get(k)
    print(k, "bagli:", "evet" if v and os.path.exists(f"{D}/kanallar/{v['id']}.json") else "hayir", "| ad:", (v or {}).get("ad", "-"))
print("bekleyen video klasoru:", "var" if os.path.isdir("/opt/aesun/video_bekleyen") else "yok")
PY
