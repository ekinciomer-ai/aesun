#!/usr/bin/env python3
"""YouTube kanalını sunucuya bağlar (Kanal Yönetim izni).
  bagla.py <kod dosyası>   boşlukla ayrılmış aday kodlar (yt_kur, şifreli dosyadan)
  bagla.py --kasa          portal Kasa'daki 'youtube_izin' kaydı (izin sonrası adres çubuğundaki adres); systemd kendiliğinden çalıştırır
Kanal adı, kimliği, adresi depoya ve günlüğe yazılmaz; eşleme yalnız sunucuda: /opt/aesun/youtube/kanal_kod.json"""
import hashlib, json, os, re, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
D = "/opt/aesun/youtube"; KASA = "/var/lib/docker/volumes/aesun_aesun_veri/_data/kasa"; SINIR = "/opt/aesun/havuz/sinirlar.json"
# beklenen kanallar: @adresin sha256 özeti -> kuyruk anahtarı, yayın saatleri (Türkiye saati), açılış
TR, EN, ES = ["19:00", "12:30"], ["02:00", "21:00"], ["03:00", "22:00"]
BEKLENEN = {"2463e01d93340d72": ("TL_TR", TR), "36249e73191c6b3e": ("TL_EN", EN), "55a008e39328b3dc": ("TL_ES", ES), "1d68272d6ae14c51": ("ML_TR", TR), "b2d6835f8099f910": ("ML_EN", EN), "3a60713e80866cf4": ("ML_ES", ES)}
ACILIS = "2026-12-22"


def yaz(yol, veri):
    st = os.stat(yol) if os.path.exists(yol) else None
    with open(yol + ".tmp", "w", encoding="utf-8") as f: json.dump(veri, f, ensure_ascii=False, indent=1)
    os.chmod(yol + ".tmp", st.st_mode & 0o777 if st else 0o600)
    if st: os.chown(yol + ".tmp", st.st_uid, st.st_gid)
    os.replace(yol + ".tmp", yol)


def oku(yol):
    return json.load(open(yol, encoding="utf-8")) if os.path.exists(yol) else {}


def paket_ac(metin):
    """Paket: JSON listesi ([{"kod":[..]}] ya da ["kod",..]) veya boşlukla ayrılmış kodlar. Döner: iş listesi (her iş = aday kodlar)."""
    metin = metin.strip()
    if metin[:1] in "[{":
        v = json.loads(metin)
        if isinstance(v, dict): v = [{"kod": x} for x in v.values()] if "kod" not in v else [v]
        cik = []
        for x in v:
            k = (x.get("kod") or x.get("code") or x.get("kodlar")) if isinstance(x, dict) else x
            if isinstance(k, dict): k = k.get("kod") or k.get("code")
            cik.append([k] if isinstance(k, str) else list(k or []))
        return cik
    return [[k] for k in metin.split()]


def depo_paketi():
    """Depoya gelen şifreli izin paketini GitHub iş sırasını beklemeden alır (dakikalık zamanlayıcı)."""
    U = "https://github.com/ekinciomer-ai/aesun"
    sha = subprocess.run(["git", "ls-remote", U + ".git", "refs/heads/main"], capture_output=True, text=True, timeout=30).stdout.split()
    if not sha: return 0
    son = D + "/izin_son.json"; g = oku(son)
    if g.get("commit") == sha[0]: return 0
    try:
        ham = urllib.request.urlopen(f"https://raw.githubusercontent.com/ekinciomer-ai/aesun/{sha[0]}/sunucu/yt/kod.sifreli", timeout=30).read()
    except urllib.error.HTTPError as e:
        if e.code == 404: yaz(son, {**g, "commit": sha[0]})
        return 0
    ozet = hashlib.sha256(ham).hexdigest()
    yaz(son, {"commit": sha[0], "paket": ozet})
    if g.get("paket") == ozet: return 0
    import base64, tempfile
    d = json.loads(ham)
    with tempfile.TemporaryDirectory() as t:
        open(t + "/ak", "wb").write(base64.b64decode(d["ak"])); open(t + "/ct", "wb").write(base64.b64decode(d["ct"]))
        subprocess.run(["openssl", "pkeyutl", "-decrypt", "-inkey", "/opt/aesun/sir/ozel.pem", "-pkeyopt", "rsa_padding_mode:oaep", "-pkeyopt", "rsa_oaep_md:sha256", "-in", t + "/ak", "-out", t + "/k"], check=True, capture_output=True)
        m = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-K", open(t + "/k", "rb").read().hex(), "-iv", d["iv"], "-in", t + "/ct"], check=True, capture_output=True).stdout.decode()
    return coklu(m)


def coklu(metin):
    sonuc = []
    for n, k in enumerate(paket_ac(metin), 1):
        try: ok, m = bagla([urllib.parse.unquote(x) for x in k])
        except Exception as e: ok, m = False, type(e).__name__
        sonuc.append(ok); print(f"NOT: izin {n}:", "bağlandı ·" if ok else "HATA", m)
    durum_yaz(f"{sum(sonuc)}/{len(sonuc)} izin bağlandı"); return 0 if any(sonuc) else 1


def bagla(kodlar):
    c = json.load(open(D + "/istemci.json")); r = None; neden = "kod bulunamadı"
    for kod in kodlar:
        b = urllib.parse.urlencode({"code": kod, "client_id": c["client_id"], "client_secret": c["client_secret"],
                                    "redirect_uri": "http://127.0.0.1:8765", "grant_type": "authorization_code"}).encode()
        try:
            r = json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", b, timeout=30)); break
        except urllib.error.HTTPError as e:
            neden = "kod geçersiz ya da süresi dolmuş"; print("NOT: aday kod reddedildi:", e.code)
    if not r: return False, neden
    if "refresh_token" not in r: return False, "kalıcı izin gelmedi"
    if not any(s.endswith("/auth/youtube.upload") for s in r.get("scope", "").split()): return False, "yükleme izni işaretlenmemiş"
    q = urllib.request.Request("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true", headers={"Authorization": "Bearer " + r["access_token"]})
    kn = (json.load(urllib.request.urlopen(q, timeout=30)).get("items") or [None])[0]
    if not kn: return False, "seçilen hesapta kanal yok"
    tut = (kn["snippet"].get("customUrl") or "").lower().lstrip("@")
    bek = BEKLENEN.get(hashlib.sha256(tut.encode()).hexdigest()[:16])
    os.makedirs(D + "/kanallar", exist_ok=True)
    yol = f"{D}/kanallar/{kn['id']}.json"
    if os.path.exists(yol):
        os.makedirs(D + "/yedek", exist_ok=True); yaz(f"{D}/yedek/kanal_{kn['id']}_{int(time.time())}.json", oku(yol))
    yaz(yol, {"refresh_token": r["refresh_token"], "scope": r.get("scope", "")})
    if not bek: return True, "listede olmayan bir kanal yenilendi"
    kk = oku(D + "/kanal_kod.json"); kk[bek[0]] = {"id": kn["id"], "ad": kn["snippet"]["title"]}; yaz(D + "/kanal_kod.json", kk)
    sn = oku(SINIR)
    if bek[0] not in sn:  # yeni hesap kilidi (30 gün günde 1) + yayın saatleri
        if sn: yaz(SINIR + ".yedek_kanal_ekle", sn)
        sn[bek[0]] = {"acilis": ACILIS, "saatler": bek[1]}; yaz(SINIR, sn)
    return True, bek[0]


def durum_yaz(son=""):
    """Kasa sayfasında görünen açıklama: kaç kanal bağlandı, sıradaki ne."""
    kk = oku(D + "/kanal_kod.json"); sira = [v[0] for v in BEKLENEN.values()]
    var = [kk[k]["ad"] for k in sira if k in kk]
    m = f"YouTube kanal bağlama · bağlanan {len(var)}/{len(sira)}" + (": " + ", ".join(var) if var else "") + ". "
    if len(var) < len(sira): m += "İzin verdikten sonra adres çubuğundaki 127.0.0.1 ile başlayan adresin tamamını yapıştırın. "
    if son: m += f"Son deneme ({time.strftime('%H:%M')}): {son}."
    ist = oku(KASA + "/istenen.json"); ist["youtube_izin"] = m; yaz(KASA + "/istenen.json", ist)
    os.chown(KASA + "/istenen.json", 1001, 1001)


def main():
    if sys.argv[1:] == ["--durum"]: durum_yaz(); return 0
    if sys.argv[1:] == ["--depo"]: return depo_paketi()
    if sys.argv[1:] != ["--kasa"]: return coklu(open(sys.argv[1], encoding="utf-8").read())
    f = KASA + "/youtube_izin.sifreli"
    try:
        d = subprocess.run(["/opt/aesun/kasa_coz.sh", "youtube_izin"], capture_output=True, text=True, timeout=30, check=True).stdout.strip()
        m = re.search(r"[?&]code=([^&\s]+)", d); kod = urllib.parse.unquote(m.group(1)) if m else urllib.parse.unquote(d)
        ok, m = bagla([kod])
        son = "bağlandı" if ok else "bağlanamadı, " + m
    except Exception as e:
        ok, son = False, f"bağlanamadı ({type(e).__name__})"
    finally:
        if os.path.exists(f):  # tek kullanımlık kod: kayıt boşaltılır
            os.remove(f)
    durum_yaz(son); print("NOT:", son); return 0


if __name__ == "__main__":
    sys.exit(main())
