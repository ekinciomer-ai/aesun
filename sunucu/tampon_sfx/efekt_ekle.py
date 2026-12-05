"""Tampon bölge: videoya otomatik ses efekti (SFX) ekleme denemesi.
- Earshot (Leonxlnx/earshot, MIT): efektler kodla üretilir, kayıt yok → telif riski yok.
- Openverse API (anahtarsız): yalnız source=freesound + license=cc0 (kaynak göstermeden serbest kullanım); lisans kaydı tutulur.
Kullanım: python efekt_ekle.py <video.mp4> <cikis_klasoru> [kurgu.json]
Kurgu verilirse: geçişler gerçek sahne sınırlarından alınır + ortam_sesi.py ile konuya uygun CC0 ortam/vurgu sesi eklenir.
Sahne geçişleri ffmpeg ile bulunur; her geçişe whoosh (zirvesi tam kesme anında), açılışa CC0 vuruş eklenir.
Ses seviyeleri anlatımın altında kalır (efekt ~-12 dB, sonda limiter). Görüntüye dokunulmaz (kopyalanır).
"""
import json, os, re, subprocess, sys, urllib.request, urllib.parse

VID, OUT = sys.argv[1], sys.argv[2]
KURGU = sys.argv[3] if len(sys.argv) > 3 and os.path.isfile(sys.argv[3]) else None
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.makedirs(OUT, exist_ok=True); TMP = os.path.join(OUT, "_sfx"); os.makedirs(TMP, exist_ok=True)
ad = os.path.splitext(os.path.basename(VID))[0]
def run(*a, **k): return subprocess.run(list(a), capture_output=True, text=True, **k)
def sure(p): return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p).stdout.strip() or 0)

D = sure(VID)
# 1) sahne geçişleri: her karenin değişim puanı alınır, en belirgin anlar seçilir (yumuşak geçişlerde de çalışır)
r = run("ffmpeg", "-hide_banner", "-i", VID, "-vf", "scale=180:-2,select='gte(scene,0)',metadata=print:file=-", "-an", "-f", "null", "-")
zaman, puanlar = None, []
for satir in r.stdout.splitlines():
    m = re.search(r"pts_time:([\d.]+)", satir)
    if m: zaman = float(m.group(1)); continue
    m = re.search(r"lavfi\.scene_score=([\d.]+)", satir)
    if m and zaman is not None: puanlar.append((zaman, float(m.group(1))))
# yerel tepe: ±0.5 sn içinde en yüksek olanlar
tepe = [(t, p) for t, p in puanlar if p >= 0.03 and p == max(q for u, q in puanlar if abs(u - t) <= 0.5)]
sinir = max(3, int(D / 4))
secilen = []
for t, p in sorted(tepe, key=lambda x: -x[1]):
    if 0.8 < t < D - 0.5 and all(abs(t - u) >= 2.2 for u in secilen):
        secilen.append(round(t, 3))
    if len(secilen) >= sinir: break
secilen.sort()
ortam_olay = []
if KURGU:
    try:
        import ortam_sesi
        ortam_olay, sahne_bas = ortam_sesi.olaylar(KURGU, TMP)
        gercek = []
        for t in sahne_bas:
            if 0.8 < t < D - 0.5 and all(abs(t - u) >= 2.2 for u in gercek): gercek.append(t)
        if len(gercek) >= 2: secilen = gercek[:sinir]   # kurgudaki gerçek sahne sınırları
    except Exception as e:
        print(f"NOT: ortam sesi atlandı ({type(e).__name__}: {str(e)[:80]})")
print(f"NOT: video {D:.1f} sn · {len(secilen)} geçişe efekt · {len(ortam_olay)} konuya uygun ortam/vurgu sesi")

# 2) Earshot efektleri (geçiş başına sırayla farklı whoosh; zirve kesme anında)
# telefon hoparlöründe duyulsun diye parlak (1.5 kHz üstü güçlü) geçiş sesleri; kalın whoosh_* telefonda kayboluyordu
WHOOSH = ["swish/bright", "swish/flick"]
KAZANC = {"swish/bright": 1.0, "swish/flick": 1.7}
olaylar = []
for i, t in enumerate(secilen):
    sid = WHOOSH[i % len(WHOOSH)]; apex = 0.28
    f = os.path.join(TMP, f"w{i}.wav")
    rr = run("earshot", "sfx", "render", sid, "-o", f, "--dur", "0.7", "--apex", str(apex), "--seed", str(1000 + i))
    if rr.returncode == 0 and os.path.isfile(f):
        olaylar.append({"t": round(max(0, t - apex), 3), "dosya": f, "seviye": KAZANC.get(sid, 1.0), "ses": sid, "kaynak": "earshot (kodla üretildi, MIT)", "lisans": "kendi üretimimiz"})

olaylar += ortam_olay

# 3) Openverse: açılış vuruşu — yalnız Freesound + CC0
lisans_kaydi = None
acilis_dolu = any(o['t'] < 1.0 for o in ortam_olay)   # açılışta konuya uygun ses varsa genel vuruş yok
try:
    if acilis_dolu: raise StopIteration
    q = urllib.parse.urlencode({"q": "cinematic impact hit", "source": "freesound", "license": "cc0", "page_size": 20})
    req = urllib.request.Request("https://api.openverse.org/v1/audio/?" + q, headers={"User-Agent": "aesun-tampon/1.0"})
    js = json.load(urllib.request.urlopen(req, timeout=30))
    aday = [x for x in js.get("results", []) if (x.get("license") == "cc0" and x.get("provider") == "freesound"
            and (x.get("duration") or 99999) <= 6000 and x.get("url"))]
    print(f"NOT: Openverse: {js.get('result_count')} sonuç, {len(aday)} uygun (Freesound + CC0 + ≤6 sn)")
    for x in aday[:5]:
        try:
            ham = os.path.join(TMP, "ov_ham" + os.path.splitext(urllib.parse.urlparse(x["url"]).path)[1])
            urllib.request.urlretrieve(x["url"], ham)
            f = os.path.join(TMP, "ov.wav")
            if run("ffmpeg", "-y", "-loglevel", "error", "-i", ham, "-t", "1.6", "-af", "afade=t=out:st=1.2:d=0.4", "-ar", "48000", "-ac", "2", f).returncode == 0:
                olaylar.append({"t": 0.0, "dosya": f, "seviye": 1.0, "ses": x.get("title"), "kaynak": x.get("foreign_landing_url"),
                                "lisans": "CC0 1.0 (Freesound, kaynak göstermek gerekmez)"})
                lisans_kaydi = {"baslik": x.get("title"), "yapan": x.get("creator"), "lisans": x.get("license"),
                                "lisans_url": x.get("license_url"), "sayfa": x.get("foreign_landing_url"), "openverse_id": x.get("id")}
                print(f"NOT: açılış sesi: {x.get('title')} (CC0, Freesound)"); break
        except Exception as e:
            print(f"NOT: Openverse indirme atlandı: {type(e).__name__}")
except StopIteration:
    lisans_kaydi = 'konu sesi'
except Exception as e:
    print(f"NOT: Openverse erişilemedi: {type(e).__name__}")
if not lisans_kaydi:   # yedek: earshot vuruşu
    f = os.path.join(TMP, "hit.wav")
    if run("earshot", "sfx", "render", "cut_hit/air", "-o", f).returncode == 0:
        olaylar.append({"t": 0.0, "dosya": f, "seviye": 1.0, "ses": "cut_hit/air", "kaynak": "earshot", "lisans": "kendi üretimimiz"})

# 4) karıştır: anlatım 1.0, efektler altında; sonunda limiter
girdi, filtre, etiket = ["-i", VID], [], []
for i, o in enumerate(olaylar):
    girdi += ["-i", o["dosya"]]; ms = int(o["t"] * 1000)
    filtre.append(f"[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,volume={o['seviye']},adelay={ms}|{ms}[s{i}]"); etiket.append(f"[s{i}]")
filtre.append(f"[0:a]aresample=48000,aformat=channel_layouts=stereo[a0]")
filtre.append("[a0]" + "".join(etiket) + f"amix=inputs={len(etiket)+1}:normalize=0:duration=first,alimiter=limit=0.95[aout]")
cikis = os.path.join(OUT, f"{ad}_efektli.mp4")
rr = run("ffmpeg", "-y", "-loglevel", "error", *girdi, "-filter_complex", ";".join(filtre), "-map", "0:v", "-map", "[aout]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-metadata", "comment=aesun-sfx", "-movflags", "+faststart", cikis)
if rr.returncode != 0:
    print("NOT: HATA karıştırma: " + rr.stderr[-300:]); sys.exit(1)
json.dump({"video": ad, "sure": D, "kurgu": KURGU, "efektler": [{k: v for k, v in o.items() if k != "dosya"} for o in olaylar],
           "openverse_lisans": lisans_kaydi}, open(os.path.join(OUT, f"{ad}_efekt_listesi.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"NOT: hazır: {os.path.basename(cikis)} · {len(olaylar)} efekt")
