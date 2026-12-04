"""Sunucudan alınan işleri motora göre ayırır: chatterbox işleri <cb_klasoru>/kuyruk'a taşınır (kütüphane+referans paylaşılır).
Kullanım: python3 ayir.py <giris_klasoru> <cb_klasoru> · stdout: chatterbox iş sayısı"""
import json, os, sys
G, C = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(C, "kuyruk"), exist_ok=True)
try: k = {s["id"]: s for s in json.load(open(os.path.join(G, "kutuphane.json"), encoding="utf-8"))["sesler"]}
except Exception: k = {}
n = 0
for f in os.listdir(os.path.join(G, "kuyruk")):
    if not f.endswith(".json"): continue
    try: j = json.load(open(os.path.join(G, "kuyruk", f), encoding="utf-8"))
    except Exception: continue
    if (k.get(j.get("ses")) or {}).get("motor") == "chatterbox":
        os.replace(os.path.join(G, "kuyruk", f), os.path.join(C, "kuyruk", f)); n += 1
for ad in ("kutuphane.json", "referans"):
    hedef = os.path.join(C, ad)
    if not os.path.exists(hedef) and os.path.exists(os.path.join(G, ad)):
        os.symlink(os.path.abspath(os.path.join(G, ad)), hedef)
print(n)
