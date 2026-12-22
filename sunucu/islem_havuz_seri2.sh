#!/bin/bash
# Yükleme Yöneticisi: her seri günde 2 video; kanal ve toplam sınırlar buna yetecek kadar açılır.
# Ömer 22.12.2026 14:35: her kanalda en fazla 4 seri, her kanalın serileri ayrı → kanal başına günde en fazla 8.
# Dayanak: Ömer 22.12.2026 14:22 "günlük tüm limitleri artır, her seri için 2 video/gün yapalım".
# 30 günden yeni kanalların açılış kilidi korunur (toplu yükleme yeni kanalı kapattırabilir). Hiçbir videoyu onaylamaz, yayınlamaz. Önce yedek alır.
set -e
F=/opt/aesun/havuz/sinirlar.json; Y=$(date +%Y%m%d_%H%M%S)
for f in sinirlar.json plan.json havuz.json yonetici.py; do [ -f /opt/aesun/havuz/$f ] && cp -a /opt/aesun/havuz/$f /opt/aesun/havuz/$f.yedek_$Y; done; echo "NOT: yedek alındı"
install -m 755 sunucu/havuz/yonetici.py /opt/aesun/havuz/yonetici.py
python3 - <<'PY'
import sys, json, os
from datetime import datetime, timedelta
sys.path.insert(0, "/opt/aesun/havuz")
import yonetici as Y
S = Y.SINIR_DOSYA; d = json.load(open(S, encoding="utf-8")) if os.path.exists(S) else {}
if d.get("NY") == {"gunluk": 2, "ara_saat": 5, "saatler": ["13:00", "19:00"]}: del d["NY"]
TR = ["19:30", "13:00", "21:00", "16:00", "10:30", "18:15", "08:30"]; EN = ["02:00", "22:00", "20:00", "00:00", "18:00", "04:00", "16:30", "05:30"]; ES = ["03:00", "23:00", "21:00", "01:00", "19:00", "05:00", "17:30", "16:00"]
def dk(s): h, m = map(int, s.split(":")); return h * 60 + m
def izgara(st, b0, b1):
    """öncelikli saatler, sonra aralarına en az 75 dk boşlukla ek saatler (b0–b1 penceresi, dakika; gece taşabilir)"""
    n = lambda x: x if x >= b0 else x + 1440
    al = []
    for s in st:
        if all(abs(n(dk(s)) - n(dk(q))) >= 75 for q in al): al.append(s)
    while True:
        t = sorted(n(dk(s)) for s in al); t = ([b0 - 75] if t[0] - b0 >= 75 else []) + t + ([b1 + 75] if b1 - t[-1] >= 75 else [])
        g, i = max((t[j + 1] - t[j], j) for j in range(len(t) - 1))
        if g < 150: break
        x = (t[i] + t[i + 1]) // 2 // 5 * 5
        al.append(f"{x // 60 % 24:02d}:{x % 60:02d}")
    return al
for kanal in Y.KANALLAR:
    k = d.get(kanal, {}); ac = Y.zaman_oku(k.get("acilis")) if k.get("acilis") else None
    g0, a0, tur = Y.sinir_al(kanal)
    if ac and datetime.now(Y.IST) - ac < timedelta(days=Y.YENI_HESAP_GUN): print(f"NOT: {kanal}: yeni kanal (açılış {ac:%d.%m}), kilit korundu ({g0}/gün)"); continue
    en = kanal.endswith("EN"); es = kanal.endswith("ES"); on = [s for s in Y.PLAN_SAAT.get(kanal, [])] + (EN if en else ES if es else TR)
    k.setdefault("diger_gunluk", g0); k.setdefault("diger_ara_saat", a0)
    k.update({"gunluk": 8, "ust": 8, "ara_saat": 1.2, "saatler": izgara(on, 930, 1770) if en or es else izgara(on, 450, 1395), "oncelikli": True, "not": "Ömer 22.12.2026: her seri günde 2; kanalda en fazla 4 seri = günde 8"}); d[kanal] = k
    print(f"NOT: {kanal}: {g0}/gün -> seri başına 2, kanal üst 8, {len(k['saatler'])} saat")
# Ömer 22.12.2026 14:48: Nasıl Yapıldı'da devam eden 4 seri (diğerleri durdu, videoları havuzda kalır). "Nasıl Yapıldı" = Barajlar; "Sistem Nasıl Çalışır?" eski adı.
d.setdefault("NY", {})["seriler"] = ["Makinenin İçinde", "Aslında Nasıl Çalışır?", "Sistem Nasıl Çalışır?", "Düğüm Nasıl Atılır?", "Nasıl Yapıldı"]
v = d.setdefault("varsayilan", {}); v["seri_gunluk"] = 2; v["toplam_gunluk"] = 200
json.dump(d, open(S + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(S + ".tmp", S)
PY
if ! python3 /opt/aesun/havuz/yonetici.py planla >/tmp/plan_$Y.txt 2>&1; then echo "NOT: HATA plan çalışmadı, geri alınıyor"; tail -3 /tmp/plan_$Y.txt | sed 's/^/NOT: /'; for f in sinirlar.json plan.json havuz.json yonetici.py; do [ -f /opt/aesun/havuz/$f.yedek_$Y ] && cp -a /opt/aesun/havuz/$f.yedek_$Y /opt/aesun/havuz/$f; done; exit 1; fi
python3 - <<'PY'
import json, collections
P = json.load(open("/opt/aesun/havuz/plan.json", encoding="utf-8"))["plan"]; I = json.load(open("/opt/aesun/havuz/havuz.json", encoding="utf-8")); I = I.get("isler", I) if isinstance(I, dict) else I
c = collections.Counter(); s = collections.Counter()
for p in P:
    if not p["zaman"]: continue
    g = p["zaman"][:10]; c[(p["kanal"], g)] += 1; s[(p["kanal"], (I.get(p["kod"], {}).get("kart") or {}).get("seri"), g)] += 1
print("NOT: seri başına en yüksek/gün:", max(s.values(), default=0))
for kn in sorted({k for k, _ in c}): q = [(g, n) for (k, g), n in sorted(c.items()) if k == kn]; print(f"NOT: {kn}: plan {q[0][0]}–{q[-1][0]}, günde en çok {max(n for _, n in q)}, toplam {sum(n for _, n in q)} video")
print("NOT: onay bekleyen:", sum(p["durum"].startswith("onay_bekliyor") for p in P))
PY
