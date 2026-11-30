"""istek.json'daki Topview görsellerini indirir. Yalnız https://api.topview.ai/s/<kod> kabul edilir."""
import json, os, re, sys, time, urllib.request
IST, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
for d in json.load(open(IST, encoding="utf-8"))["dosyalar"]:
    if not re.fullmatch(r"https://api\.topview\.ai/s/[A-Za-z0-9]+", d["url"]) or not re.fullmatch(r"[a-z0-9_]+", d["ad"]):
        print("NOT: atlandı", d["ad"]); continue
    for dene in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(d["url"], headers={"User-Agent": "aesun-tampon/1.0"}), timeout=120) as r: v = r.read()
            uz = ".jpg" if v[:3] == b"\xff\xd8\xff" else ".png"
            open(os.path.join(OUT, d["ad"] + uz), "wb").write(v); print("NOT: indi", d["ad"], len(v)); break
        except Exception as e:
            print("hata", d["ad"], e); time.sleep(4 * (dene + 1))
