"""Örnek görüntülerle motoru dener: python deneme.py <örnek_klasör> <çıktı_klasör>
Her örnek için sayım/süre yazdırır, işaretli sonuçların küçük kopyasını çıktı klasörüne koyar."""
import json
import os
import subprocess
import sys
import time

import cv2

import motor
import sozluk

PLAN = [
    ("bus.jpg", "foto", "insan, otobüs", {}),
    ("domates.jpg", "foto", "domates", {"detayli": True}),
    ("domates.jpg", "foto", "domates", {}),
    ("tavuk.jpg", "foto", "tavuk", {"detayli": True}),
    ("erik.jpg", "foto", "erik", {"detayli": True}),
    ("bulut.jpg", "foto", "bulut", {}),
    ("bitki.jpg", "bitki", "domates", {}),
    ("yaya.avi", "video", "insan", {"cizgi": [0.5, 0.0, 0.5, 1.0]}),
]

kaynak, hedef = sys.argv[1], sys.argv[2]
os.makedirs(hedef, exist_ok=True)
ozet = []
for dosya, tur, metin, ek in PLAN:
    yol = os.path.join(kaynak, dosya)
    if not os.path.exists(yol):
        print(f"NOT: deneme {dosya}: örnek yok, atlandı", flush=True)
        continue
    k = os.path.join(hedef, os.path.splitext(dosya)[0])
    os.makedirs(k, exist_ok=True)
    hedefler = sozluk.coz(metin)
    t0 = time.time()
    try:
        if tur == "foto":
            s = motor.foto_analiz(yol, hedefler, "orta", ek.get("detayli", False), k)
        elif tur == "bitki":
            s = motor.bitki_analiz(yol, hedefler, "orta", k)
        else:
            s = motor.video_analiz(yol, hedefler, "orta", ek.get("cizgi"), k)
            # videodan 3 kare
            for i, sn in enumerate((2, 8)):
                subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(sn), "-i", os.path.join(k, "cikti.mp4"),
                                "-frames:v", "1", "-vf", "scale=720:-2", os.path.join(k, f"kare{i}.jpg")])
        im = cv2.imread(os.path.join(k, "cikti.jpg")) if tur != "video" else None
        if im is not None:
            o = 900 / max(im.shape[:2])
            cv2.imwrite(os.path.join(k, "kucuk_cikti.jpg"), cv2.resize(im, None, fx=min(1, o), fy=min(1, o)), [cv2.IMWRITE_JPEG_QUALITY, 80])
        for f in ("cikti.jpg", "girdi"):
            p = os.path.join(k, f)
            if os.path.exists(p) and tur != "video":
                os.remove(p)
        kisa = {x: s.get(x) for x in ("sayim", "alanlar", "gecis", "toplam", "yesil_alan_yuzde", "yukseklik_oran",
                                      "sararma_yuzde", "motor", "islenen_kare", "video_sn", "uyarilar")}
        sure = round(time.time() - t0, 1)
        print(f"NOT: deneme {dosya} [{metin}] {sure} sn -> {json.dumps({a: b for a, b in kisa.items() if b}, ensure_ascii=False)}", flush=True)
        ozet.append({"dosya": dosya, "sure": sure, **kisa})
    except Exception as e:
        print(f"NOT: HATA deneme {dosya}: {e}", flush=True)
        ozet.append({"dosya": dosya, "hata": str(e)})
json.dump(ozet, open(os.path.join(hedef, "ozet.json"), "w"), ensure_ascii=False, indent=1, default=float)
