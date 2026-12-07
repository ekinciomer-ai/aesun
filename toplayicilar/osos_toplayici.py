#!/usr/bin/env python3
"""AEMonitoring · OSOS toplayıcı (Pi / Türkiye IP'si gerekir)

Her saat xx:10'da çalışır (cron). MEDAŞ GridBox OSOS yük profilinden 5 tesisatın
dün+bugün 15 dk verisini çeker, saatlik veriş/çekiş kWh'a toplar (× çarpan) ve
GitHub'daki epias-ptf/2026_osos_endeks.json dosyasına birleştirir (panel ve n8n buradan okur).
n8n "OSOS veri alıcı" webhook'una gönderim varsayılan olarak kapalı (AESUN_WEBHOOK yazılırsa açılır).

Ayar dosyası: ~/.aesun/osos.env  (chmod 600)
    OSOS_KULLANICI=...
    OSOS_SIFRE=...
    AESUN_ANAHTAR=...            # n8n "aesun Pi anahtarı" (X-Aesun-Anahtar)
    AESUN_WEBHOOK=               # boş = n8n'e gönderme (varsayılan)
    GITHUB_TOKEN=...             # yalnız epias-ptf, Contents: Read and write (n8n'dekiyle aynı olabilir)

Zamanlayıcı: pi/aesun-osos.timer (her saat xx:10)
Elle:  python3 osos_toplayici.py --gun 3     (son 3 günü yeniden gönderir)
Otomatik tamamlama: ayın ilk çalışmasında önceki ay + bu ay, her gün 04:00 sonrası son 10 gün yeniden çekilir.
"""
import argparse
import base64
import json
import os
import platform
import re
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "pi"))
import sunucu  # noqa: E402  Aksaray Enerji sunucusu

BASE = "https://osos.meramedas.com.tr"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0 Safari/537.36"
# tesisat, kısa ad, OSOS wiringId (None = sayfadan bulunur), çarpan, 2026_osos_endeks.json anahtarı.
# Tesisat numaraları, sayaç kimlikleri ve müşteri anahtarları açık depoda tutulmaz: gizli ayardan (ozel_ayar) okunur.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ozel_ayar  # noqa: E402
ozel_ayar.guncelle()
_OZ = ozel_ayar.oku()
if not _OZ.get("osos_wiring"):            # yeni alan henüz önbellekte yoksa hemen tazele
    ozel_ayar.guncelle(en_eski_sn=0); _OZ = ozel_ayar.oku()
_T, _W, _K = _OZ.get("tesisat") or {}, _OZ.get("osos_wiring") or {}, _OZ.get("key") or {}
ABONE = [(_T[k], k, _W.get(k), c, a) for k, c, a in (
    ("AE", 1575, "aksaray_enerji"), ("T1", 1890, "tekyildiz_1"), ("T2", 1890, "tekyildiz_2"),
    ("Anka", 6300, _K.get("Anka")), ("YD", 1260, _K.get("YD")), ("A3", 3150, "aksaray_3")) if _T.get(k) and a]
if not ABONE:
    sys.exit("gizli tesis ayarı yok (~/.aesun/tesis.json): toplama yapılmadı")
GH_DOSYA = "https://api.github.com/repos/ekinciomer-ai/epias-ptf/contents/2026_osos_endeks.json"
KOLON = ["ProfileDateTime", "ActiveEndex", "ActiveEndexDiff", "ActiveEndexOut", "ActiveEndexOutDiff", "ActiveEnergy",
         "InstantActiveDemand", "InstantActiveDemandOut", "InstantReactiveDemand", "InstantReactiveDemandOut",
         "CosL1", "CosL2", "CosL3", "FrequenceL1", "FrequenceL2", "FrequenceL3", "Voltage", "VoltageL1", "VoltageL2",
         "VoltageL3", "ReactiveCapacitiveEndex", "ReactiveCapacitiveEndexOut", "ReactiveInductiveEndex",
         "ReactiveInductiveEndexOut", "TotalReactiveEndex", "TotalReactiveEndexOut", "ActiveT0IndexDifference",
         "ActiveT0IndexExportDifference", "ReactiveIndexQ2Difference", "ReactiveIndexQ3Difference", "Id", "Meter_Id",
         "Wiring_Id"]

KLASOR = Path.home() / ".aesun"
CEREZ = KLASOR / "osos_cerez.json"
KUYRUK = KLASOR / "osos_kuyruk.json"


class OturumHatasi(Exception):
    pass


def log(*a):
    print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"), *a, flush=True)


def ayar_oku():
    env = {}
    f = KLASOR / "osos.env"
    if f.exists():
        for satir in f.read_text(encoding="utf-8").splitlines():
            satir = satir.strip()
            if satir and not satir.startswith("#") and "=" in satir:
                k, v = satir.split("=", 1)
                env[k.strip()] = v.strip()
    for k in ("OSOS_KULLANICI", "OSOS_SIFRE", "AESUN_ANAHTAR", "AESUN_WEBHOOK", "GITHUB_TOKEN"):
        env[k] = os.environ.get(k, env.get(k, ""))
    try:   # Kasa üzerinden gelen yeni GitHub anahtarı (~/.aesun/gh_anahtar.json) varsa o kullanılır
        _t = (json.loads((KLASOR / "gh_anahtar.json").read_text()).get("t") or "").strip()
        if _t:
            env["GITHUB_TOKEN"] = _t
    except Exception:
        pass
    # n8n webhook'u isteğe bağlı (kredi harcar). Yalnız osos.env'de AESUN_WEBHOOK yazılıysa gönderilir.
    eksik = [k for k in ("OSOS_KULLANICI", "OSOS_SIFRE") if not env[k]]
    if not env["GITHUB_TOKEN"] and not env["AESUN_ANAHTAR"]:
        eksik.append("GITHUB_TOKEN veya AESUN_ANAHTAR")
    if eksik:
        sys.exit("Eksik ayar: " + ", ".join(eksik) + f" ({f})")
    return env


def oturum_ac():
    s = requests.Session()
    s.headers.update({"User-Agent": UA})
    if CEREZ.exists():
        try:
            s.cookies.update(json.loads(CEREZ.read_text()))
        except Exception:
            pass
    return s


def cerez_kaydet(s):
    KLASOR.mkdir(parents=True, exist_ok=True)
    CEREZ.write_text(json.dumps(requests.utils.dict_from_cookiejar(s.cookies)))
    try:
        os.chmod(CEREZ, 0o600)
    except OSError:
        pass


def _formu_bul(html):
    """Şifre alanı içeren formu bulur: (action, gizli alanlar, kullanıcı alanı adı, şifre alanı adı)."""
    for fm in re.finditer(r"<form\b([^>]*)>(.*?)</form>", html, re.S | re.I):
        govde_ = fm.group(2)
        if not re.search(r'type=["\']?password', govde_, re.I):
            continue
        act = (re.search(r'action=["\']([^"\']*)', fm.group(1), re.I) or [None, ""])[1]
        gizli, kullanici, sifre = [], None, None
        for inp in re.finditer(r"<input\b[^>]*>", govde_, re.I):
            t = inp.group(0)
            ad = (re.search(r'name=["\']([^"\']+)', t, re.I) or [None, None])[1]
            tip = ((re.search(r'type=["\']?([a-z]+)', t, re.I) or [None, "text"])[1]).lower()
            if not ad:
                continue
            if tip == "password":
                sifre = ad
            elif tip in ("text", "email") and not kullanici:
                kullanici = ad
            elif tip in ("hidden", "checkbox"):
                val = (re.search(r'value=["\']([^"\']*)', t, re.I) or [None, ""])[1]
                if tip == "checkbox":
                    val = "true"
                gizli.append((ad, val))
        return act, gizli, kullanici, sifre
    return None


def giris(s, env, tani=False):
    s.cookies.clear()
    r = s.get(BASE + "/", timeout=90)
    f = _formu_bul(r.text)
    if not f:
        raise OturumHatasi(f"giriş formu bulunamadı (HTTP {r.status_code}, adres {r.url})")
    act, gizli, k_alan, s_alan = f
    if tani:
        log("Giriş sayfası:", r.url, "| form:", act or "(aynı adres)", "| kullanıcı alanı:", k_alan, "| şifre alanı:", s_alan,
            "| diğer alanlar:", ", ".join(a for a, _ in gizli))
    if not k_alan or not s_alan:
        raise OturumHatasi(f"formda kullanıcı/şifre alanı yok ({k_alan}, {s_alan})")
    hedef = requests.compat.urljoin(r.url, act) if act else r.url
    veri = gizli + [(k_alan, env["OSOS_KULLANICI"]), (s_alan, env["OSOS_SIFRE"])]
    r2 = s.post(hedef, data=veri, timeout=90, headers={"Referer": r.url, "Origin": BASE})
    k = s.get(BASE + "/WiringDashboard/Index", timeout=90, allow_redirects=False)
    basarili = k.status_code == 200 and not _formu_bul(k.text)
    if tani:
        mesaj = re.sub(r"<[^>]+>", " ", " ".join(re.findall(r'(?:validation-summary|alert|error)[^>]*>(.*?)</', r2.text, re.S | re.I)))
        log("Giriş yanıtı: HTTP", r2.status_code, "adres", r2.url, "| kontrol HTTP", k.status_code, "| başarılı:", basarili,
            "| site mesajı:", re.sub(r"\s+", " ", mesaj).strip()[:200] or "-")
    if not basarili:
        raise OturumHatasi(f"giriş başarısız (login HTTP {r2.status_code}, kontrol HTTP {k.status_code})")
    cerez_kaydet(s)
    log("OSOS girişi yapıldı")


def wiring_bul(s, tesisat):
    """Tesisat listesinden wiringId bulur (yük profili ve pano sayfalarındaki seçim kutuları)."""
    gorulen = 0
    for yol in ("/LoadProfile/Index", "/WiringDashboard/Index"):
        r = s.get(BASE + yol, timeout=90, allow_redirects=False)
        if r.status_code in (301, 302) or (r.status_code == 200 and _formu_bul(r.text)):
            raise OturumHatasi(f"{yol} giriş sayfasına yönlendi")
        for m in re.finditer(r'<option[^>]*value="(\d+)"[^>]*>([^<]*)</option>', r.text):
            gorulen += 1
            if tesisat in m.group(2):
                return m.group(1)
        m = re.search(r'"(?:id|Id|wiringId|WiringId)"\s*:\s*(\d+)[^{}]{0,200}?' + tesisat, r.text)
        if m:
            return m.group(1)
    raise RuntimeError(f"{tesisat} wiringId bulunamadı ({gorulen} seçenek tarandı); osos.env'e WID_{tesisat}=... eklenebilir")


def govde(wid, aralik):
    p = [("draw", "1")]
    for i, ad in enumerate(KOLON):
        c = f"columns[{i}]"
        ara = ad in ("ProfileDateTime", "Meter_Id", "Wiring_Id")
        deger = aralik if ad == "ProfileDateTime" else (wid if ad == "Wiring_Id" else "")
        p += [(c + "[data]", ad[0].lower() + ad[1:]), (c + "[name]", ad), (c + "[searchable]", "true" if ara else "false"),
              (c + "[orderable]", "true"), (c + "[search][value]", deger), (c + "[search][regex]", "false")]
    p += [("order[0][column]", "0"), ("order[0][dir]", "asc"), ("start", "0"), ("length", "2000"),
          ("search[value]", ""), ("search[regex]", "false"), ("myKey", "myValue")]
    return p


def sayi(v):
    if v is None or v == "":
        return None
    try:
        return float(str(v).replace(".", "").replace(",", "."))
    except ValueError:
        return None


def yuk_profili(s, wid, aralik):
    r = s.post(BASE + "/LoadProfile/ModelDatas", data=govde(wid, aralik), timeout=180, allow_redirects=False,
               headers={"X-Requested-With": "XMLHttpRequest", "Referer": BASE + "/LoadProfile/Index", "Origin": BASE,
                        "Accept": "application/json, text/javascript, */*; q=0.01"})
    if 300 <= r.status_code < 400:
        raise OturumHatasi(f"yönlendirme {r.status_code}")
    try:
        j = r.json()
    except ValueError:
        if r.status_code == 200 or r.status_code >= 500:
            raise OturumHatasi(f"JSON yerine sayfa döndü (HTTP {r.status_code})")
        raise RuntimeError(f"HTTP {r.status_code}")
    if not isinstance(j.get("data"), list):
        raise RuntimeError("beklenmeyen yanıt")
    return j["data"]


def topla(tesisat, kod, carpan, data, simdi, wid=None):
    saat = {}
    for x in data:
        if str(x.get("wiring_Id")) not in (tesisat, str(wid)):
            raise RuntimeError(f"tesisat eşleşmedi: beklenen {tesisat}, gelen {x.get('wiring_Id')}")
        dt = str(x.get("profileDateTime") or "")
        if len(dt) < 13:
            continue
        k = (dt[:10], int(dt[11:13]))
        ce = sayi(x.get("activeT0IndexDifference"))
        if ce is None:
            ce = sayi(x.get("activeEndexDiff")) or 0
        ve = sayi(x.get("activeT0IndexExportDifference"))
        if ve is None:
            ve = sayi(x.get("activeEndexOutDiff")) or 0
        a = saat.setdefault(k, [0.0, 0.0, 0])
        a[0] += ce
        a[1] += ve
        a[2] += 1
    return [{"tesisat": tesisat, "kod": kod, "tarih": t, "saat": h,
             "veris_kwh": round(v * carpan, 2), "cekis_kwh": round(c * carpan, 2), "aralik": n, "guncellendi": simdi}
            for (t, h), (c, v, n) in sorted(saat.items())]


def github_yaz(env, satirlar):
    """Tamamlanmış saatleri 2026_osos_endeks.json'a birleştirir. Diğer günlere/abonelere dokunmaz."""
    if not satirlar or not (env["GITHUB_TOKEN"] or sunucu.yalniz_sunucu()):
        return
    if sunucu.yalniz_sunucu():
        return sunucu_birlestir(satirlar)
    h = {"Authorization": "Bearer " + env["GITHUB_TOKEN"], "Accept": "application/vnd.github+json"}
    anahtar = {a[0]: a for a in ABONE}
    for deneme in range(3):
        r = requests.get(GH_DOSYA, headers=h, timeout=60)
        r.raise_for_status()
        meta = r.json()
        icerik = meta.get("content")
        if not icerik:  # 1 MB üstü dosyalarda içerik ayrı gelir
            icerik = requests.get(GH_DOSYA, headers={**h, "Accept": "application/vnd.github.raw+json"}, timeout=120).text
            data = json.loads(icerik)
        else:
            data = json.loads(base64.b64decode(icerik).decode("utf-8"))
        degisen = 0
        for x in satirlar:
            if x["aralik"] < 4 and not x.get("kesinti"):  # saat tamamlanmadı
                continue
            tes, kod, _, carpan, key = anahtar[x["tesisat"]]
            ab = data.setdefault(key, {"tesisat_no": tes, "carpan": float(carpan), "veri": {}})
            gun = ab.setdefault("veri", {}).setdefault(x["tarih"], {})
            yeni = {"cekis": x["cekis_kwh"], "veris": x["veris_kwh"]}
            s_ = f'{x["saat"]:02d}'
            if x.get("kesinti"):
                if gun.get(s_) and not gun[s_].get("kesinti"):
                    continue   # kesinti tahmini gerçek (tam) saati asla ezmez
                yeni["kesinti"] = True
            if gun.get(s_) != yeni:
                gun[s_] = yeni
                degisen += 1
            ab["gun_sayisi"] = len(ab["veri"])
            ab["son_guncelleme"] = x["guncellendi"]
        if not degisen:
            log("GitHub: yeni saat yok")
            return
        govde_ = {"message": f"OSOS Pi {datetime.now():%Y-%m-%d %H:%M} ({degisen} saat)",
                  "content": base64.b64encode(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()).decode(),
                  "sha": meta["sha"]}
        w = requests.put(GH_DOSYA, headers=h, json=govde_, timeout=120)
        if w.status_code in (409, 422) and deneme < 2:  # arada başka yazım olduysa yeniden oku
            time.sleep(3)
            continue
        w.raise_for_status()
        log(f"GitHub: {degisen} saat yazıldı")
        if sunucu.yaz("2026_osos_endeks.json", data):
            log("sunucu: kopya yazıldı")
        return


def _birlestir(data, satirlar):
    anahtar = {a[0]: a for a in ABONE}
    degisen = 0
    for x in satirlar:
        if x["aralik"] < 4 and not x.get("kesinti"):
            continue
        tes, kod, _, carpan, key = anahtar[x["tesisat"]]
        ab = data.setdefault(key, {"tesisat_no": tes, "carpan": float(carpan), "veri": {}})
        gun = ab.setdefault("veri", {}).setdefault(x["tarih"], {})
        yeni = {"cekis": x["cekis_kwh"], "veris": x["veris_kwh"]}
        s_ = f'{x["saat"]:02d}'
        if x.get("kesinti"):
            if gun.get(s_) and not gun[s_].get("kesinti"):
                continue
            yeni["kesinti"] = True
        if gun.get(s_) != yeni:
            gun[s_] = yeni
            degisen += 1
        ab["gun_sayisi"] = len(ab["veri"])
        ab["son_guncelleme"] = x["guncellendi"]
    return degisen


def sunucu_birlestir(satirlar):
    """AE_KAYNAK=sunucu: 2026_osos_endeks.json sunucuda okunur, birleştirilir, yazılır."""
    data = sunucu.oku("2026_osos_endeks.json") or {}
    degisen = _birlestir(data, satirlar)
    if not degisen:
        log("sunucu: yeni saat yok")
        return
    sunucu.yaz("2026_osos_endeks.json", data, zorunlu=True)
    log(f"sunucu: {degisen} saat yazıldı")


def gonder(env, yuk):
    if not env["AESUN_ANAHTAR"] or not env["AESUN_WEBHOOK"]:
        return
    kuyruk = []
    if KUYRUK.exists():
        try:
            kuyruk = json.loads(KUYRUK.read_text())
        except Exception:
            kuyruk = []
    kuyruk.append(yuk)
    kalan = []
    for p in kuyruk[-48:]:
        try:
            r = requests.post(env["AESUN_WEBHOOK"], json=p, timeout=60,
                              headers={"X-Aesun-Anahtar": env["AESUN_ANAHTAR"]})
            r.raise_for_status()
            log("n8n'e gönderildi:", r.text[:200])
        except Exception as e:
            log("n8n'e gönderilemedi, kuyrukta:", e)
            kalan.append(p)
    KLASOR.mkdir(parents=True, exist_ok=True)
    KUYRUK.write_text(json.dumps(kalan))


# ---------------------------------------------------------------- reaktif (endüktif / kapasitif)
# Yük profilindeki reaktif endekslerden saatlik kVArh çıkarılır (× çarpan) ve 2026_osos_reaktif.json'a yazılır.
#   ri / rc   : çekiş yönü endüktif (Q1) / kapasitif (Q4) — ReactiveInductiveEndex / ReactiveCapacitiveEndex
#   rio / rco : veriş yönü endüktif / kapasitif          — ...EndexOut
#   q2 / q3   : sayacın Q2 / Q3 fark alanları (varsa)
GH_REAKTIF = "https://api.github.com/repos/ekinciomer-ai/epias-ptf/contents/2026_osos_reaktif.json"
R_ALAN = {"ri": "reactiveInductiveEndex", "rc": "reactiveCapacitiveEndex",
          "rio": "reactiveInductiveEndexOut", "rco": "reactiveCapacitiveEndexOut"}
R_FARK = {"q2": "reactiveIndexQ2Difference", "q3": "reactiveIndexQ3Difference"}
REAKTIF_ISARET = KLASOR / "osos_reaktif_v1"
ORNEK = {}


def sayi_r(v):
    if v is None or v == "":
        return None
    if isinstance(v, (int, float)):
        return float(v)
    t = str(v).strip()
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    try:
        return float(t)
    except ValueError:
        return None


def reaktif_topla(kod, carpan, data):
    """{(tarih, saat): {alan: kVArh, 'n': aralık sayısı}}"""
    kay = sorted((str(x.get("profileDateTime") or ""), x) for x in data if len(str(x.get("profileDateTime") or "")) >= 16)
    if kay and kod not in ORNEK:
        ORNEK[kod] = {k: v for k, v in kay[-1][1].items() if not isinstance(v, (dict, list))}
    out, onceki = {}, None
    for dt, x in kay:
        try:
            t = datetime.strptime(dt[:16].replace("T", " "), "%Y-%m-%d %H:%M")
        except ValueError:
            onceki = None
            continue
        k = (dt[:10], int(dt[11:13]))
        a = out.setdefault(k, {"n": 0})
        if onceki and (t - onceki[0]) == timedelta(minutes=15):
            gecerli = True
            for ad, alan in R_ALAN.items():
                v0, v1 = sayi_r(onceki[1].get(alan)), sayi_r(x.get(alan))
                if v0 is None or v1 is None or v1 < v0:
                    if ad in ("ri", "rc"):
                        gecerli = False
                    continue
                a[ad] = a.get(ad, 0.0) + (v1 - v0) * carpan
            if gecerli:
                a["n"] += 1
        for ad, alan in R_FARK.items():
            v = sayi_r(x.get(alan))
            if v is not None:
                a[ad] = a.get(ad, 0.0) + v * carpan
        onceki = (t, x)
    return out


def reaktif_yaz(env, toplam):
    """toplam: {anahtar: {(tarih, saat): {...}}} → 2026_osos_reaktif.json (yalnız 4 aralığı tam saatler)."""
    if not toplam or not env.get("GITHUB_TOKEN"):
        return
    h = {"Authorization": "Bearer " + env["GITHUB_TOKEN"], "Accept": "application/vnd.github+json"}
    for deneme in range(3):
        r = requests.get(GH_REAKTIF, headers=h, timeout=60)
        if r.status_code == 404:
            data, sha = {"aciklama": "OSOS reaktif (kVArh, × çarpan). ri/rc: çekiş endüktif/kapasitif (Q1/Q4), "
                                     "rio/rco: veriş yönü endüktif/kapasitif, q2/q3: sayaç fark alanları. "
                                     "Aktif çekiş/veriş: 2026_osos_endeks.json", "aboneler": {}}, None
        else:
            r.raise_for_status()
            meta = r.json(); sha = meta["sha"]
            icerik = meta.get("content")
            data = json.loads(base64.b64decode(icerik).decode()) if icerik else requests.get(
                GH_REAKTIF, headers={**h, "Accept": "application/vnd.github.raw+json"}, timeout=120).json()
        degisen = 0
        anahtar = {a[4]: a for a in ABONE}
        for key, saatler in toplam.items():
            tes, kod, _, carpan, _ = anahtar[key]
            ab = data["aboneler"].setdefault(key, {"tesisat_no": tes, "kod": kod, "carpan": float(carpan), "veri": {}})
            for (t, s_), v in saatler.items():
                if v.get("n", 0) < 4:
                    continue
                yeni = {k: round(x, 2) for k, x in v.items() if k != "n"}
                g = ab["veri"].setdefault(t, {})
                if g.get(f"{s_:02d}") != yeni:
                    g[f"{s_:02d}"] = yeni
                    degisen += 1
            ab["veri"] = dict(sorted(ab["veri"].items()))
        if ORNEK:
            data["ornek_kayit"] = ORNEK
        if not degisen:
            log("reaktif: yeni saat yok"); return
        data["guncelleme"] = datetime.now().astimezone().isoformat(timespec="seconds")
        govde_ = {"message": f"OSOS reaktif {datetime.now():%Y-%m-%d %H:%M} ({degisen} saat)",
                  "content": base64.b64encode(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()).decode()}
        if sha:
            govde_["sha"] = sha
        w = requests.put(GH_REAKTIF, headers=h, json=govde_, timeout=120)
        if w.status_code in (409, 422) and deneme < 2:
            time.sleep(3); continue
        w.raise_for_status()
        log(f"reaktif: {degisen} saat yazıldı"); return


GH_GERILIM = "https://api.github.com/repos/ekinciomer-ai/epias-ptf/contents/2026_osos_gerilim.json"
GERILIM = {}


def gerilim_topla(key, data):
    """19 Eki: yük profilindeki faz gerilimleri (sayaç sekonder değeri, V) ve kayıt boşlukları → kesinti/gerilim olayı izi."""
    for x in data:
        dt = str(x.get("profileDateTime") or "")
        if len(dt) < 16:
            continue
        v = [sayi_r(x.get(f"voltageL{i}")) for i in (1, 2, 3)]
        GERILIM.setdefault(key, {}).setdefault(dt[:10], {})[dt[11:16]] = v if any(z is not None for z in v) else None


def gerilim_yaz(env):
    if not GERILIM or not env.get("GITHUB_TOKEN"):
        return
    h = {"Authorization": "Bearer " + env["GITHUB_TOKEN"], "Accept": "application/vnd.github+json"}
    for deneme in range(3):
        r = requests.get(GH_GERILIM, headers=h, timeout=60)
        if r.status_code == 404:
            data, sha = {"aciklama": "OSOS yük profili faz gerilimleri (L1, L2, L3; sayaç sekonder V; null = sayaç gerilim göndermiyor). "
                                     "15 dk kayıtları; eksik dakika = sayaç o aralığı kaydetmemiş (kesinti izi).", "aboneler": {}}, None
        else:
            r.raise_for_status()
            meta = r.json(); sha = meta["sha"]
            icerik = meta.get("content")
            data = json.loads(base64.b64decode(icerik).decode()) if icerik else requests.get(
                GH_GERILIM, headers={**h, "Accept": "application/vnd.github.raw+json"}, timeout=120).json()
        degisen = 0
        for key, gunler in GERILIM.items():
            ab = data["aboneler"].setdefault(key, {})
            for t, kay in gunler.items():
                g = ab.setdefault(t, {})
                for dk, v in kay.items():
                    if g.get(dk) != v:
                        g[dk] = v; degisen += 1
                ab[t] = dict(sorted(g.items()))
            for eski in [t for t in ab if t < (datetime.now() - timedelta(days=120)).strftime("%Y-%m-%d")]:
                del ab[eski]
            data["aboneler"][key] = dict(sorted(ab.items()))
        if not degisen:
            return
        data["guncelleme"] = datetime.now().astimezone().isoformat(timespec="seconds")
        govde_ = {"message": f"OSOS gerilim {datetime.now():%Y-%m-%d %H:%M} ({degisen})",
                  "content": base64.b64encode(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode()).decode()}
        if sha:
            govde_["sha"] = sha
        w = requests.put(GH_GERILIM, headers=h, json=govde_, timeout=120)
        if w.status_code in (409, 422) and deneme < 2:
            time.sleep(3); continue
        w.raise_for_status()
        log(f"gerilim: {degisen} kayıt yazıldı"); return


def reaktif_gecmis(s, env, gun=120, pencere=18):
    """İlk kurulumda geçmişi pencere pencere çeker (her pencere ≤ 2000 kayıt); sürüm işaretiyle bir kez."""
    bugun = datetime.now()
    toplam = {}
    for tesisat, kod, wid, carpan, key in ABONE:
        bas = bugun - timedelta(days=gun)
        while bas < bugun:
            son = min(bugun, bas + timedelta(days=pencere))
            aralik = (bas - timedelta(days=1)).strftime("%d.%m.%Y") + " - " + son.strftime("%d.%m.%Y")
            try:
                for k, v in reaktif_topla(kod, carpan, yuk_profili(s, wid, aralik)).items():
                    if v.get("n", 0) >= toplam.setdefault(key, {}).get(k, {}).get("n", 0):
                        toplam[key][k] = v
            except Exception as e:
                log("reaktif geçmiş", kod, aralik, e)
            bas = son
            time.sleep(2)
    reaktif_yaz(env, toplam)


# ---------------------------------------------------------------- otomatik tamamlama (1 Ara 2026, Ömer'in isteği)
# Saatlik çalışmaya ek olarak geçmiş yeniden çekilir; eksik saatler dolar, sayaçta sonradan düzelen değerler güncellenir.
#   aylık : ayın ilk çalışmasında önceki ayın 1'inden düne kadar (işaret ~/.aesun/osos_aylik_YYYY-MM)
#   günlük: her gün 04:00'ten sonraki ilk çalışmada son TAMAMLAMA_GUN gün (işaret ~/.aesun/osos_gunluk)
# Yalnız 4 aralığı (15 dk × 4) tam saatler yazılır; eksik gelen saat var olan doğru veriyi asla ezmez.
TAMAMLAMA_GUN = 10
PENCERE_GUN = 10          # bir istekte ≤ 2000 kayıt: 10 gün × 96 = 960
TAMAMLAMA_SURE_SN = 1200  # sef_pi 2400 sn'de keser; aşılırsa işaret konmaz, sonraki saat yeniden dener
GUNLUK_ISARET = KLASOR / "osos_gunluk2"   # 7 Ara: kesinti doldurma eklendi, bugün bir kez daha çalışsın


def tamamlama_plani(bugun):
    """(ad, başlangıç, bitiş, işaretler) ya da None."""
    ay_isaret = KLASOR / f"osos_aylik_{bugun:%Y-%m}"
    dun = (bugun - timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
    if not ay_isaret.exists():
        onceki_ay_basi = (bugun.replace(day=1) - timedelta(days=1)).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        return "aylık", onceki_ay_basi, dun, [ay_isaret, GUNLUK_ISARET]
    son = GUNLUK_ISARET.read_text().strip() if GUNLUK_ISARET.exists() else ""
    if son != f"{bugun:%Y-%m-%d}" and bugun.hour >= 4:
        return "günlük", dun - timedelta(days=TAMAMLAMA_GUN - 1), dun, [GUNLUK_ISARET]
    return None


def gecmis_cek(s, env, wid_coz, bas, son, simdi):
    """bas..son günlerini 1 gün örtüşen pencerelerle çeker → (satirlar, reaktif, hatalar, tamam_mi)."""
    t0 = time.time()
    satirlar, reaktif, hatalar = [], {}, []
    for tesisat, kod, _, carpan, key in ABONE:
        wid = wid_coz.get(tesisat)
        if not wid:
            hatalar.append(f"{kod}: wiringId yok")
            continue
        p = bas
        while p <= son:
            if time.time() - t0 > TAMAMLAMA_SURE_SN:
                hatalar.append("süre sınırı")
                return satirlar, reaktif, hatalar, False
            q = min(son, p + timedelta(days=PENCERE_GUN - 1))
            aralik = (p - timedelta(days=1)).strftime("%d.%m.%Y") + " - " + q.strftime("%d.%m.%Y")
            for deneme in range(2):
                try:
                    veri = yuk_profili(s, wid, aralik)
                    satirlar += topla(tesisat, kod, carpan, veri, simdi, wid)
                    for k, v in reaktif_topla(kod, carpan, veri).items():
                        if v.get("n", 0) >= reaktif.setdefault(key, {}).get(k, {}).get("n", 0):
                            reaktif[key][k] = v
                    break
                except OturumHatasi as e:
                    if deneme:
                        hatalar.append(f"GIRIS: {kod} {aralik}: {e}")
                        return satirlar, reaktif, hatalar, False
                    giris(s, env)
                except Exception as e:
                    hatalar.append(f"{kod} {aralik}: {e}")
                    break
            p = q + timedelta(days=1)
            time.sleep(1)
    return satirlar, reaktif, hatalar, not hatalar


def kesinti_doldur(satirlar, bas, son):
    """Kapanmış günlerde (bas..son) sayacın 4 kaydını tutmadığı saatler: sayaç enerjisiz / kayıt yok = elektrik kesintisi.
    Gelen kısmi kayıtların toplamı (hiç kayıt yoksa 0) 'kesinti' işaretiyle yazılır; endeks farkı sonraki kayıtta
    olduğundan ay toplamı korunur. Yalnız o gün o abonenin MEDAŞ'tan verisi geldiyse (çekim hatası sıfır yazdırmaz).
    Sonradan tam (4 kayıt) gelen saat kesinti tahmininin yerine geçer."""
    var = {(x["tesisat"], x["tarih"], x["saat"]): x for x in satirlar}
    gunler = {(x["tesisat"], x["tarih"]) for x in satirlar if x["aralik"] > 0}
    ornek = {x["tesisat"]: x for x in satirlar}
    eklenen = 0
    for tes, tarih in sorted(gunler):
        if not (f"{bas:%Y-%m-%d}" <= tarih <= f"{son:%Y-%m-%d}"):
            continue
        for h in range(24):
            x = var.get((tes, tarih, h))
            if x and x["aralik"] >= 4:
                continue
            if x:
                x["kesinti"] = True
            else:
                o = ornek[tes]
                var[(tes, tarih, h)] = {"tesisat": tes, "kod": o["kod"], "tarih": tarih, "saat": h, "veris_kwh": 0.0,
                                        "cekis_kwh": 0.0, "aralik": 0, "guncellendi": o["guncellendi"], "kesinti": True}
            eklenen += 1
    if eklenen:
        log(f"kesinti: {eklenen} saat sayaç kaydı eksik → kesinti olarak yazılacak")
    return [var[k] for k in sorted(var)]


def satir_birlestir(*listeler):
    """Aynı (tesisat, gün, saat) için en çok aralığı olanı tutar; eşitse sonraki listedeki (en yeni) kalır."""
    d = {}
    for L in listeler:
        for x in L:
            k = (x["tesisat"], x["tarih"], x["saat"])
            if k not in d or x["aralik"] >= d[k]["aralik"]:
                d[k] = x
    return [d[k] for k in sorted(d)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gun", type=int, default=1, help="kaç gün geriye (varsayılan 1 = dün+bugün)")
    ap.add_argument("--tani", action="store_true", help="yalnız girişi dener ve form alanlarını yazar (şifre yazılmaz)")
    args = ap.parse_args()
    env = ayar_oku()
    bugun = datetime.now()
    aralik = (bugun - timedelta(days=args.gun)).strftime("%d.%m.%Y") + " - " + bugun.strftime("%d.%m.%Y")
    simdi = datetime.now().astimezone().isoformat(timespec="seconds")
    s = oturum_ac()
    satirlar, hatalar, girildi = [], [], False
    if args.tani or not CEREZ.exists():
        try:
            giris(s, env, tani=args.tani)
            girildi = True
        except Exception as e:
            log("GIRIS:", e)
            if args.tani:
                return
            gonder(env, {"kaynak": "osos", "cihaz": platform.node(), "ts": simdi, "durum": "hata", "hata_mesaji": f"GIRIS: {e}"[:300], "satirlar": []})
            return
    REAKTIF, wid_coz = {}, {}
    for tesisat, kod, wid, carpan, _key in ABONE:
        for deneme in range(2):
            try:
                if not wid:
                    wid = env.get("WID_" + tesisat) or os.environ.get("WID_" + tesisat) or wiring_bul(s, tesisat)
                    log(f"{kod} wiringId: {wid}")
                wid_coz[tesisat] = wid
                veri = yuk_profili(s, wid, aralik)
                if not veri and not girildi and not deneme:
                    raise OturumHatasi("boş yanıt (oturum süresi dolmuş olabilir)")
                satirlar += topla(tesisat, kod, carpan, veri, simdi, wid)
                try:
                    gerilim_topla(_key, veri)
                except Exception as e:
                    log('gerilim', kod, e)
                try:
                    REAKTIF.setdefault(_key, {}).update(reaktif_topla(kod, carpan, veri))
                except Exception as e:
                    log('reaktif', kod, e)
                break
            except OturumHatasi as e:
                if girildi or deneme:
                    hatalar.append(f"GIRIS: {kod}: {e}")
                    break
                log("Oturum düşmüş:", e)
                try:
                    giris(s, env)
                    girildi = True
                except Exception as g:
                    hatalar.append(f"GIRIS: {g}")
                    break
            except Exception as e:
                hatalar.append(f"{kod}: {e}")
                break
        if hatalar and hatalar[-1].startswith("GIRIS"):
            break
        time.sleep(1)
    if not hatalar:
        try:
            if not REAKTIF_ISARET.exists():
                REAKTIF_ISARET.write_text("1")
                reaktif_gecmis(s, env)
            reaktif_yaz(env, REAKTIF)
        except Exception as e:
            log("reaktif yazılamadı:", e)
        try:
            gerilim_yaz(env)
        except Exception as e:
            log("gerilim yazılamadı:", e)
    plan, isaretler = None, []
    if not hatalar and not args.tani:
        plan = tamamlama_plani(bugun)
    if plan:
        ad, t_bas, t_son, isaretler = plan
        log(f"tamamlama ({ad}): {t_bas:%d.%m.%Y} – {t_son:%d.%m.%Y} yeniden çekiliyor")
        try:
            g_sat, g_rk, g_hata, tamam = gecmis_cek(s, env, wid_coz, t_bas, t_son, simdi)
        except Exception as e:
            g_sat, g_rk, g_hata, tamam = [], {}, [str(e)], False
        satirlar = satir_birlestir(g_sat, satirlar)
        if g_sat:   # dünü kapanmamış saydırma: yalnız dünden önceki günler
            satirlar = kesinti_doldur(satirlar, t_bas, t_son - timedelta(days=1))
        for key, saatler in g_rk.items():
            for k, v in saatler.items():
                if v.get("n", 0) >= REAKTIF.setdefault(key, {}).get(k, {}).get("n", 0):
                    REAKTIF[key][k] = v
        log(f"tamamlama ({ad}): {len(g_sat)} saat okundu, {'tamam' if tamam else 'yarım: ' + '; '.join(g_hata)[:300]}")
        if not tamam:
            isaretler = []
        try:
            reaktif_yaz(env, REAKTIF)
        except Exception as e:
            log("reaktif yazılamadı:", e)
    cerez_kaydet(s)
    log(f"{len(satirlar)} saatlik satır, {len(hatalar)} hata", "; ".join(hatalar))
    try:
        github_yaz(env, satirlar)
        KLASOR.mkdir(parents=True, exist_ok=True)
        for f in isaretler:   # yalnız yazım başarılıysa: başarısızsa sonraki saat yeniden dener
            f.write_text(f"{bugun:%Y-%m-%d}")
    except Exception as e:
        log("GitHub'a yazılamadı:", e)
        hatalar.append(f"GITHUB: {e}")
    gonder(env, {"kaynak": "osos", "cihaz": platform.node(), "ts": simdi, "aralik": aralik,
                 "durum": "hata" if hatalar else "ok", "hata_mesaji": "; ".join(hatalar)[:300],
                 "giris_yapildi": girildi, "satirlar": satirlar})


if __name__ == "__main__":
    main()
