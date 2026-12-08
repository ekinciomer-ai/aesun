"""istek.json'daki görselleri indirir. Yalnız https://api.topview.ai/s/<kod> ve Canva dışa aktarma (export-download.canva.com) kabul edilir."""
import json, os, re, sys, time, urllib.request
IST, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
for d in json.load(open(IST, encoding="utf-8"))["dosyalar"]:
    if not (re.fullmatch(r"https://api\.topview\.ai/s/[A-Za-z0-9]+", d["url"]) or re.fullmatch(r"https://export-download\.canva\.com/[A-Za-z0-9_\-/\.]+\?[A-Za-z0-9%=&_\-\.]+", d["url"])) or not re.fullmatch(r"[a-z0-9_]+", d["ad"]):
        print("NOT: atlandı", d["ad"]); continue
    for dene in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(d["url"], headers={"User-Agent": "aesun-tampon/1.0"}), timeout=120) as r: v = r.read()
            uz = ".jpg" if v[:3] == b"\xff\xd8\xff" else ".png"
            open(os.path.join(OUT, d["ad"] + uz), "wb").write(v); print("NOT: indi", d["ad"], len(v)); break
        except Exception as e:
            print("hata", d["ad"], e); time.sleep(4 * (dene + 1))

# --- Telifsiz (CC0) ses: BigSoundBank (ortam/efekt) ve FreePD (müzik). Yalnız bu iki alan adı kabul edilir. ---
import html as _h
def _al(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 aesun-tampon/1.0"}), timeout=90) as r: return r.read()
ist = json.load(open(IST, encoding="utf-8"))
SOUT = os.path.join(os.path.dirname(OUT.rstrip("/")), "ses"); os.makedirs(SOUT, exist_ok=True)
kat = {}
for s in ist.get("ses_ara", []):  # BigSoundBank arama -> katalog (indirme yok)
    q = re.sub(r"[^a-z0-9 ]", "", s.lower())[:40]
    sonuc = []
    for sayfa in (1, 2):
        try: t = _al("https://bigsoundbank.com/search?q=" + q.replace(" ", "+") + ("&page=%d" % sayfa if sayfa > 1 else "")).decode("utf-8", "ignore")
        except Exception as e: print("hata ara", q, e); break
        if q == "rain" and sayfa == 1: open(os.path.join(SOUT, "ham_bsb.html"), "w").write(t)
        adlar = {}
        for m in re.finditer(r'([a-z0-9\-]+)-s(\d{4})\.html', t): adlar.setdefault(m.group(2), m.group(1).replace("-", " "))
        for sid in re.findall(r'UPLOAD/mp3/(\d{4})\.mp3', t) + list(adlar):
            if not any(x["id"] == sid for x in sonuc): sonuc.append({"id": sid, "ad": adlar.get(sid, "")[:80]})
        time.sleep(1)
    kat[q] = sonuc; print("NOT: ara", q, len(sonuc))
for sid in ist.get("ses_indir", []):  # BigSoundBank mp3 (CC0)
    if not re.fullmatch(r"\d{4}", str(sid)): continue
    try: v = _al("https://bigsoundbank.com/UPLOAD/mp3/%s.mp3" % sid); open(os.path.join(SOUT, "bsb_%s.mp3" % sid), "wb").write(v); print("NOT: ses", sid, len(v))
    except Exception as e: print("hata ses", sid, e)
    time.sleep(1)
for kat_ad in ist.get("muzik_ara", []):  # FreePD kategori sayfası -> mp3 listesi
    k = re.sub(r"[^a-z]", "", kat_ad.lower())
    try:
        t = _al("https://freepd.com/" if k == "ana" else "https://freepd.com/%s.php" % k).decode("utf-8", "ignore")
        if k == "ana": open(os.path.join(SOUT, "ham_fpd.html"), "w").write(t)
        kat["muzik_" + k] = sorted(set(re.findall(r'(music/[A-Za-z0-9%_\-\.]+\.mp3)', t))) + sorted(set(re.findall(r'href="([a-z]+\.php)"', t)))
        print("NOT: muzik", k, len(kat["muzik_" + k]))
    except Exception as e: print("hata muzik", k, e)
for yol in ist.get("muzik_indir", []):
    if not re.fullmatch(r"music/[A-Za-z0-9%_\-\.]+\.mp3", yol): continue
    try: v = _al("https://freepd.com/" + yol); open(os.path.join(SOUT, "fpd_" + re.sub(r"[^A-Za-z0-9_\.]", "_", yol[6:])), "wb").write(v); print("NOT: muzik indi", yol, len(v))
    except Exception as e: print("hata muzik", yol, e)
if kat: json.dump(kat, open(os.path.join(SOUT, "katalog.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for yol in ist.get("incompetech", []):  # Kevin MacLeod (CC BY 4.0, açıklamada atıf)
    if not re.fullmatch(r"[A-Za-z0-9%\-]+\.mp3", yol): continue
    try: v = _al("https://incompetech.com/music/royalty-free/mp3-royaltyfree/" + yol); open(os.path.join(SOUT, "km_" + yol.replace("%20", "_")), "wb").write(v); print("NOT: km", yol, len(v))
    except Exception as e: print("hata km", yol, e)
