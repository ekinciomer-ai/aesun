#!/usr/bin/env python3
"""Kitap Arşivi: ekitapligim'den günlük hakkı kullanıp kitapları Google Drive'a aktarır.

- Giriş: kasadaki ekitapligim_eposta / ekitapligim_sifre (ekrana ve günlüğe basılmaz).
- Her çalışmada "Kalan Limit" BIRAK değerine inene kadar indirir (varsayılan 1 hak Ömer'e kalır).
- Sıra: önce kuyruk.json, bitince kategorilerin popüler listelerinden kanala göre sırayla seçer.
- Dosya önce /opt/aesun/kitap/arsiv/<kanal>/ altına, sonra Drive'da "Kitap Arşivi/<kanal klasörü>/" altına gider.
- Aynı kitap ikinci kez indirilmez (durum.json).
Çıktıda hesap bilgisi yoktur; yalnız kitap adları ve sayılar yazılır.
"""
import http.cookiejar, json, os, re, subprocess, sys, time, urllib.parse, urllib.request, datetime

SITE = "https://ekitapligim.com"
KOK = "/opt/aesun/kitap"
DURUM = f"{KOK}/durum.json"
KUYRUK = f"{KOK}/kuyruk.json"
ARSIV = f"{KOK}/arsiv"
RCLONE = ["rclone", "--config", "/opt/aesun/drive/rclone.conf"]
DRIVE_KOK = "gdrive:Kitap Arşivi"
BIRAK = int(os.environ.get("BIRAK", "1"))

KANALLAR = {
    "kozmos": "Kozmos Lab - Bilim",
    "omur": "Ömür Dediğin - Roman Öykü Macera",
    "antik": "Antik Stüdyo - Tarih Savaş İmparatorluk",
    "lvlmax": "LVL MAX - Matematik Sıralama",
}
# Kategori numaraları sitenin katalog filtresinden (node_id)
OTO = {
    "kozmos": {"kat": [9, 30], "dahil": None},
    "lvlmax": {"kat": [9, 35, 8], "dahil": r"matemati|say[ıi]|istatist|geometri|rekor|s[ıi]ralama|olas[ıi]l|bulmaca|mant[ıi]k"},
    "antik": {"kat": [10, 16], "dahil": None},
    "omur": {"kat": [29, 23, 6, 18, 28, 22], "dahil": None},
}
HARIC = r"soru bankas|antrenman|deneme s[ıi]nav|yks|kpss|ales|tyt|ayt|lgs|ders kitab|y[öo]ntemleri|dergi|test kitab"
SIRA = ["omur", "antik", "kozmos", "lvlmax"]

cj = http.cookiejar.CookieJar()
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
op.addheaders = [("User-Agent", "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/131 Safari/537.36"),
                 ("Accept-Language", "tr-TR,tr;q=0.9")]


def not_(m):
    print("NOT: " + m, flush=True)


def al(yol, veri=None):
    d = urllib.parse.urlencode(veri).encode() if veri is not None else None
    r = op.open(urllib.request.Request(SITE + yol if yol.startswith("/") else yol, data=d), timeout=120)
    return r, r.read()


def kasa(ad):
    return subprocess.run(["/opt/aesun/kasa_coz.sh", ad], capture_output=True, text=True, check=True).stdout.strip()


def token(html):
    m = re.search(r'name="_xfToken"\s+value="([^"]+)"', html) or re.search(r'data-csrf="([^"]+)"', html)
    return m.group(1) if m else ""


def giris():
    _, b = al("/login/")
    h = b.decode("utf-8", "ignore")
    _, b = al("/login/login", {"login": kasa("ekitapligim_eposta"), "password": kasa("ekitapligim_sifre"),
                               "remember": "1", "_xfToken": token(h), "_xfRedirect": SITE + "/"})
    h = b.decode("utf-8", "ignore")
    if not any(c.name == "xf_user" for c in cj) and "/logout/" not in h:
        raise SystemExit("NOT: HATA siteye giriş yapılamadı (kasadaki e-posta/şifreyi kontrol edin)")
    # Site Aralık 2026'da değişti: Premium yoksa indirme düğmesi /premium-required'a gider.
    _, b = al("/konular/dunyalar-savasi-h-g-wells.37453/")
    if "/premium-required" in b.decode("utf-8", "ignore") and "download-ebook" not in b.decode("utf-8", "ignore"):
        raise SystemExit("NOT: HATA giriş tamam ama site indirme için Premium üyelik istiyor (hesapta Premium görünmüyor)")


def limit():
    _, b = al("/books/")
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", b.decode("utf-8", "ignore")))
    m = re.search(r"Kalan Limit: (\d+)", t)
    return int(m.group(1)) if m else -1


def oku(yol, v):
    try:
        return json.load(open(yol))
    except Exception:
        return v


def yaz(yol, v):
    t = yol + ".tmp"
    json.dump(v, open(t, "w"), ensure_ascii=False, indent=1)
    os.replace(t, yol)


def populer(kat):
    _, b = al(f"/books/?node_id={kat}&order=popular")
    h = b.decode("utf-8", "ignore")
    out = []
    for m in re.finditer(r'href="/konular/([^"/]+\.\d+)/"', h):
        if m.group(1) not in out:
            out.append(m.group(1))
    return out


def baslik(slug):
    return re.sub(r"\.\d+$", "", slug).replace("-", " ").strip().title()


def aday(kanal, durum, bugun):
    o = OTO[kanal]
    for kat in o["kat"]:
        try:
            for s in populer(kat):
                ad = baslik(s)
                if s in durum["indirilen"] or s in bugun or re.search(HARIC, ad, re.I):
                    continue
                if o["dahil"] and not re.search(o["dahil"], ad, re.I):
                    continue
                return {"slug": s, "kanal": kanal, "neden": f"kategori {kat} popüler"}
        except Exception as e:
            not_(f"kategori {kat} okunamadı: {type(e).__name__}")
    return None


def indir(it):
    slug, kanal = it["slug"], it["kanal"]
    _, b = al(f"/konular/{slug}/")
    h = b.decode("utf-8", "ignore")
    m = re.search(r'<form[^>]+action="([^"]*download-ebook)"', h)
    if not m:
        return None, "indirme düğmesi yok"
    r, veri = al(m.group(1), {"_xfToken": token(h)})
    ct = r.headers.get("Content-Type", "")
    if not re.search(r"pdf|epub|octet", ct) or len(veri) < 10000:
        return None, f"dosya gelmedi ({ct.split(';')[0]})"
    uz = "epub" if "epub" in ct else "pdf"
    ad = re.sub(r"[^\w\- ]", "", baslik(slug), flags=re.U)[:90].strip() + "." + uz
    klas = f"{ARSIV}/{kanal}"
    os.makedirs(klas, exist_ok=True)
    yol = f"{klas}/{ad}"
    open(yol, "wb").write(veri)
    return yol, f"{len(veri)//1024} KB"


def drive(yol, kanal):
    hedef = f"{DRIVE_KOK}/{KANALLAR[kanal]}/{os.path.basename(yol)}"
    r = subprocess.run(RCLONE + ["copyto", yol, hedef], capture_output=True, text=True, timeout=900)
    return r.returncode == 0


def main():
    os.makedirs(ARSIV, exist_ok=True)
    durum = oku(DURUM, {"indirilen": {}, "gunluk": []})
    kuyruk = oku(KUYRUK, [])
    giris()
    kalan = limit()
    not_(f"giriş tamam · kalan hak {kalan} · {BIRAK} hak bırakılacak")
    bugun, sayac, hata = [], 0, 0
    oto_i = len(durum["indirilen"])
    while kalan > BIRAK and hata < 4:
        it = None
        while kuyruk and not it:
            k = kuyruk.pop(0)
            if k["slug"] not in durum["indirilen"] and k["slug"] not in bugun:
                it = k
        if not it:
            for _ in range(len(SIRA)):
                kanal = SIRA[oto_i % len(SIRA)]; oto_i += 1
                it = aday(kanal, durum, bugun)
                if it:
                    break
        if not it:
            not_("indirilecek yeni kitap bulunamadı"); break
        bugun.append(it["slug"])
        try:
            yol, bilgi = indir(it)
        except Exception as e:
            yol, bilgi = None, type(e).__name__
        if not yol:
            hata += 1; not_(f"atlandı: {baslik(it['slug'])} → {bilgi}"); continue
        d_ok = drive(yol, it["kanal"])
        durum["indirilen"][it["slug"]] = {"kanal": it["kanal"], "tarih": datetime.date.today().isoformat(),
                                         "dosya": yol, "drive": d_ok}
        sayac += 1
        not_(f"{KANALLAR[it['kanal']].split(' - ')[0]}: {baslik(it['slug'])} ({bilgi}) · Drive {'tamam' if d_ok else 'HATA'}")
        yaz(DURUM, durum); yaz(KUYRUK, kuyruk)
        time.sleep(8)
        kalan = limit()
    # Drive'a gidemeyenleri yeniden dene
    for s, v in durum["indirilen"].items():
        if not v.get("drive") and os.path.exists(v["dosya"]):
            v["drive"] = drive(v["dosya"], v["kanal"])
    durum["gunluk"] = (durum["gunluk"] + [{"tarih": datetime.datetime.now().isoformat(timespec="minutes"),
                                         "indirilen": sayac, "kalan_hak": kalan}])[-60:]
    yaz(DURUM, durum); yaz(KUYRUK, kuyruk)
    not_(f"bitti · bugün {sayac} kitap · kalan hak {kalan} · arşivde toplam {len(durum['indirilen'])} kitap")


if __name__ == "__main__":
    main()
