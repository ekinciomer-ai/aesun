"""Wikimedia Commons'tan serbest lisanslı (kamu malı, CC0, CC BY) gerçek SES, VİDEO ve FOTOĞRAF indirir. GitHub Actions'ta çalışır.
python3 commons_ses_video.py <istek.json> <çıktı klasörü>
istek.json: {"dosyalar": [{"ad":"x","tur":"ses|video|foto","ara":"arama","adet":3} | {"ad":"x","url":"https://...","lisans":"CC0","sayfa":"..."}]}
CC BY-SA, GFDL ve ticari olmayan lisanslar alınmaz. Künye manifest.json'a yazılır."""
import json, os, re, subprocess, sys, time, urllib.parse, urllib.request
IST, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
J = json.load(open(IST, encoding="utf-8")); kayit = []
UA = {"User-Agent": "AesunIcerik/1.0 (https://github.com/ekinciomer-ai/aesun; free media fetch)"}
API = "https://commons.wikimedia.org/w/api.php"
IZIN = re.compile(r"^(public domain|pd\b|pd-|cc0|cc[- ]by[- ][\d.]+)", re.I)
FT = {"ses": "audio", "video": "video", "foto": "bitmap"}
def api(**p):
    p.update(format="json", formatversion=2)
    with urllib.request.urlopen(urllib.request.Request(API + "?" + urllib.parse.urlencode(p), headers=UA), timeout=60) as r: return json.load(r)
def indir(u, h):
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=240) as r, open(h, "wb") as f: f.write(r.read())
            return True
        except Exception as e: print("  hata", type(e).__name__, str(e)[:80]); time.sleep(4 * (k + 1))
    return False
def cevir(src, ad, tur):
    if tur == "ses": c = [os.path.join(OUT, ad + ".wav"), "-vn", "-t", "60", "-ac", "1", "-ar", "44100"]
    elif tur == "video": c = [os.path.join(OUT, ad + ".mp4"), "-t", "40", "-vf", "scale='min(1280,iw)':-2", "-c:v", "libx264", "-crf", "21", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac"]
    else: c = [os.path.join(OUT, ad + ".jpg"), "-frames:v", "1", "-q:v", "2"]
    ok = subprocess.call(["ffmpeg", "-v", "error", "-y", "-i", src] + c[1:] + [c[0]]) == 0
    return os.path.basename(c[0]) if ok and os.path.exists(c[0]) else None
for d in J["dosyalar"]:
    n = 0
    if "url" in d:
        t = "/tmp/ham_" + d["ad"]
        if indir(d["url"], t):
            a = cevir(t, d["ad"], d.get("tur", "ses"))
            if a: kayit.append({**d, "dosya": a}); print("OK", a)
        continue
    try: s = api(action="query", list="search", srsearch=f"{d['ara']} filetype:{FT[d['tur']]}", srnamespace=6, srlimit=30)["query"]["search"]
    except Exception as e: print("arama hatası", d["ara"], e); continue
    for x in s:
        if n >= d.get("adet", 2): break
        try: pg = api(action="query", titles=x["title"], prop="videoinfo", viprop="url|extmetadata|size|mime|derivatives", viurlwidth=1600)["query"]["pages"][0]; ii = pg["videoinfo"][0]
        except Exception as e: print("bilgi hatası", x["title"], e); continue
        m = ii.get("extmetadata", {}); g = lambda k: re.sub(r"<[^>]+>", "", m.get(k, {}).get("value", "")).strip()
        if not IZIN.search(g("LicenseShortName")): continue
        u = ii["url"]
        if d["tur"] == "foto": u = ii.get("thumburl") or u
        if d["tur"] == "video":
            q = [v for v in ii.get("derivatives", []) if 400 <= (v.get("height") or 0) <= 1080]
            if q: u = max(q, key=lambda v: v["height"])["src"]
            elif (ii.get("size") or 0) > 300e6: continue
        ad = f"{d['ad']}_{n+1}"; t = "/tmp/ham_" + ad
        if indir(u, t):
            a = cevir(t, ad, d["tur"])
            if a: n += 1; kayit.append({"dosya": a, "baslik": pg["title"], "lisans": g("LicenseShortName"), "yazar": g("Artist")[:120], "sayfa": ii.get("descriptionurl"), "aciklama": g("ImageDescription")[:200]}); print("OK", a, g("LicenseShortName"), pg["title"])
            os.path.exists(t) and os.remove(t)
        time.sleep(.7)
    if not n: print("YOK", d["ad"])
json.dump(kayit, open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
