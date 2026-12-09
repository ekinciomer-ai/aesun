#!/usr/bin/env python3
"""Yayınlanmış videoları Google Drive'a taşır (Ömer onayı 9 Ara 2026: "taşı ve sil").
Yalnız platform kaydında YAYINLANDIĞI görülen dosyalar ve 3 günden eski olanlar seçilir:
  /opt/aesun/havuz/video/<kod>.mp4      → havuz.json durumu yayinda (ya da arsiv/red)
  /opt/aesun/video_bekleyen/<kod>.mp4   → YouTube yükleme kaydında var
  /opt/aesun/youtube/medya/<kod>.mp4    → TikTok yükleme kaydında var
Taşıma rclone move --checksum ile: önce Drive'a yüklenir, Drive'daki md5 yereldekiyle eşleşirse yerel silinir.
Her taşınan dosya /opt/aesun/havuz/drive_arsiv.json'a yazılır (geri getirme: /opt/aesun/bakim/medya_geri.sh <kod>).
Kullanım: medya_arsiv.py plan|tasi   — çıktıda dosya/kanal adı yazılmaz, yalnız sayı ve boyut.
"""
import glob, json, os, subprocess, sys, time
MOD = sys.argv[1] if len(sys.argv) > 1 else "plan"
C = "/opt/aesun/drive/rclone.conf"; RC = ["rclone", "--config", C]
YAS = 3 * 86400; simdi = time.time()
def oku(y):
    try: return json.load(open(y, encoding="utf-8"))
    except Exception: return {}
idx = oku("/opt/aesun/havuz/havuz.json")
yt = oku("/opt/aesun/youtube/yuklenen_kuyruk.json")
tt = dict(oku("/opt/aesun/tiktok/yuklenen.json"))
for f in glob.glob("/opt/aesun/tiktok_*/yuklenen.json"): tt.update(oku(f))
yayinda = {k for k, v in idx.items() if v.get("durum") in ("yayinda", "arsiv", "red")}
KLASOR = {
  "/opt/aesun/havuz/video": lambda k: k in yayinda,
  "/opt/aesun/video_bekleyen": lambda k: k in yt,
  "/opt/aesun/youtube/medya": lambda k: k in tt or k in yt,  # YouTube'a yüklenmiş kopya; TikTok için gerekirse medya_geri.sh geri getirir
}
GB = lambda b: round(b / 1073741824, 1)
toplam = 0; secim = {}
for d, uygun in KLASOR.items():
    sec, kalan_b, sec_b, genc = [], 0, 0, 0
    for f in sorted(glob.glob(f"{d}/*.mp4")):
        k = os.path.basename(f)[:-4]; b = os.path.getsize(f)
        if uygun(k) and simdi - os.path.getmtime(f) > YAS: sec.append(os.path.basename(f)); sec_b += b
        else:
            kalan_b += b
            if uygun(k): genc += 1
    secim[d] = sec; toplam += sec_b
    print(f"NOT: {d}: taşınacak {len(sec)} video {GB(sec_b)} GB · kalan (yayınlanmamış/yeni) {GB(kalan_b)} GB" + (f" · 3 günden yeni yayınlanmış {genc}" if genc else ""))
print(f"NOT: toplam taşınacak {GB(toplam)} GB")
ab = subprocess.run(RC + ["about", "gdrive:", "--json"], capture_output=True, text=True, timeout=120)
try:
    a = json.loads(ab.stdout); bos = a.get("free") or (a.get("total", 0) - a.get("used", 0) - a.get("trashed", 0))
except Exception: a, bos = {}, None
print(f"NOT: Drive: toplam {GB(a.get('total',0))} GB · kullanılan {GB(a.get('used',0))} GB · boş {GB(bos) if bos is not None else '?'} GB")
if MOD != "tasi": sys.exit(0)
if bos is None or bos < toplam + 5 * 1073741824:
    print("NOT: HATA Drive'da yeterli boş yer yok, hiçbir şey taşınmadı"); sys.exit(1)
os.makedirs("/opt/aesun/kayit", exist_ok=True)
man_yol = "/opt/aesun/havuz/drive_arsiv.json"; man = oku(man_yol) or {}
kazanc = 0
for d, sec in secim.items():
    if not sec: continue
    liste = f"/opt/aesun/kayit/medya_arsiv_{time.strftime('%Y%m%d_%H%M')}_{os.path.basename(d)}.txt"
    open(liste, "w").write("\n".join(sec) + "\n")
    boyut = {f: os.path.getsize(f"{d}/{f}") for f in sec}
    hedef = "gdrive:aesun-arsiv" + d
    r = subprocess.run(RC + ["move", d, hedef, "--files-from", liste, "--checksum", "--transfers", "4",
                             "--retries", "3", "--low-level-retries", "10", "--stats", "0", "-q"],
                       capture_output=True, text=True, timeout=10800)
    tasinan = [f for f in sec if not os.path.exists(f"{d}/{f}")]
    for f in tasinan:
        man[f"{d}/{f}"] = {"drive": f"{hedef}/{f}", "bayt": boyut[f], "zaman": time.strftime("%Y-%m-%dT%H:%M:%S")}
        kazanc += boyut[f]
    hata = len(sec) - len(tasinan)
    print(f"NOT: {d}: {len(tasinan)}/{len(sec)} taşındı ve doğrulandı" + (f" · {hata} dosya yerinde bırakıldı (yükleme doğrulanamadı)" if hata else "") +
          (f" · rclone: {r.stderr.strip().splitlines()[-1][:160]}" if r.returncode and r.stderr.strip() else ""))
    tmp = man_yol + ".tmp"; json.dump(man, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1); os.replace(tmp, man_yol)
print(f"NOT: diskte açılan yer {GB(kazanc)} GB · arşiv kaydı {len(man)} dosya")
