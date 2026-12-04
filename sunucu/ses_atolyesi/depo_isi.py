"""Sohbetten gelen işleri (sunucu/vox_kuyruk/<ad>.json) sunucu kuyruğu biçimine çevirir.
Girdi: {"ad": "...", "ses": "<kütüphane id; boşsa içerik sesi>", "kanal": "OD", "metin": "...", "hiz": 1.15, "stil": "", "oto_ton": true}
Çıktı: <kod>.json (kaynak: depo). mp3, iş bitince sunucu/vox_kuyruk/cikti/<kod>.mp3 olarak depoya da yazılır."""
import json, os, re, sys, time

src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
for f in sorted(os.listdir(src)):
    if not f.endswith(".json"):
        continue
    g = json.load(open(os.path.join(src, f), encoding="utf-8"))
    if not isinstance(g, dict) or not g.get("metin"):
        continue  # ayar dosyası (ör. VARSAYILAN.json) iş değildir
    ad = re.sub(r"[^a-z0-9_]", "", os.path.splitext(f)[0].lower())[:40] or "is"
    kod = (g.get("kod") and re.sub(r"[^a-z0-9_]", "", str(g["kod"]).lower())[:60]) or f"{time.strftime('%Y%m%d_%H%M%S')}_{ad}"
    clamp = lambda v, a, b, d: max(a, min(b, float(g.get(v, d))))
    json.dump({"kod": kod, "ad": g.get("ad") or ad, "ses": g.get("ses") or "", "kanal": str(g.get("kanal") or "")[:20], "metin": str(g["metin"])[:8000],
               "hiz": clamp("hiz", 0.6, 1.6, 1.0), "cfg": clamp("cfg", 1.0, 3.5, 2.0), "adim": int(clamp("adim", 4, 30, 10)),
               "stil": str(g.get("stil") or "")[:200], "tarif": str(g.get("tarif") or "")[:300], "oto_ton": bool(g.get("oto_ton", True)), "ara": clamp("ara", 0, 1.5, 0.25),
               "dil": (re.sub(r"[^a-z]", "", str(g.get("dil") or "tr").lower())[:5] or "tr"), "zaman": int(time.time()), "kaynak": "depo"},
              open(os.path.join(dst, kod + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"NOT: depo işi alındı: {kod}")
