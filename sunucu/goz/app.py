"""AE Göz · Görüntü İşleme servisi (FastAPI). Portal Tek Giriş (SSO) korumalı.

Uçlar:
  GET  /            arayüz (oturum yoksa portal girişine yönlendirir)
  GET  /saglik      sağlık
  GET  /sso, POST /sso/giris, GET /sso/cikis
  POST /api/is      fotoğraf / video / bitki işi (sıraya alınır, tek tek işlenir)
  GET  /api/is/{id} durum + sonuç;  GET /api/is/{id}/{dosya}
  GET  /api/isler   geçmiş;  GET /api/takip, /api/takip/{slug};  GET /api/sozluk
Veriler /veri altında: isler/<id>/ (girdi, sonuç), takip/<slug>.json
"""
import hashlib
import mimetypes
import hmac
import json
import os
import queue
import re
import secrets
import shutil
import ssl
import threading
import time
import traceback
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, RedirectResponse

import motor
import sozluk

VERI = Path(os.environ.get("GOZ_VERI", "/veri"))
ISLER = VERI / "isler"
TAKIP = VERI / "takip"
for k in (ISLER, TAKIP):
    k.mkdir(parents=True, exist_ok=True)

PORTAL_URL = os.environ.get("GOZ_PORTAL_URL", "https://portal.aksarayenerji.net")
BASLATICI = os.environ.get("GOZ_BASLATICI", "https://ekinciomer-ai.github.io/aesun/goz/")
VERI_URL = os.environ.get("GOZ_VERI_URL", "https://api.aksarayenerji.net/v1/acik/portal/veri.json")
SSO_KAPALI = os.environ.get("GOZ_SSO_KAPALI") == "1"   # yalnız yerel deneme için
CEREZ_AD = "ae_goz_sso"
CEREZ_OMUR = 14 * 24 * 3600
IZINLI_ROLLER = ("yonetici", "goz", "oz_goz", "oz_goz_y")
EN_BUYUK_DOSYA = 700 * 1024 * 1024
EN_AZ_BOS_DISK = 15 * 1024 ** 3
TR = timezone(timedelta(hours=3))
TLS_CTX = ssl.create_default_context()

mimetypes.add_type("application/wasm", ".wasm")
mimetypes.add_type("text/javascript", ".mjs")
CANLI_LIB = Path(os.environ.get("GOZ_CANLI_LIB", "/app/canli_lib"))
CANLI_DOSYA = {"vision_bundle.mjs", "vision_wasm_internal.js", "vision_wasm_internal.wasm",
               "vision_wasm_module_internal.js", "vision_wasm_module_internal.wasm"}

RESIM_UZ = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}
VIDEO_UZ = {".mp4", ".mov", ".m4v", ".avi", ".mkv", ".webm", ".3gp"}


# ---------------------------------------------------------------- SSO (AVY ile aynı yöntem)
def _sir():
    hedef = VERI / ".goz_sso_sir"
    try:
        if hedef.is_file():
            v = bytes.fromhex(hedef.read_text().strip())
            if len(v) >= 32:
                return v
        v = secrets.token_bytes(32)
        fd = os.open(str(hedef), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, "w") as f:
            f.write(v.hex())
        return v
    except OSError:
        return secrets.token_bytes(32)


SSO_SIR = _sir()
_ozet = {"zaman": 0.0, "veri": {}}
_ozet_kilit = threading.Lock()


def _api_ozet():
    simdi = time.time()
    with _ozet_kilit:
        if simdi - _ozet["zaman"] < 60 and _ozet["veri"]:
            return _ozet["veri"]
    try:
        r = urllib.request.Request(f"{VERI_URL}?_t={int(simdi)}", headers={"User-Agent": "aesun-goz-sso/1.0"})
        with urllib.request.urlopen(r, context=TLS_CTX, timeout=8) as y:
            v = json.loads(y.read(500_000).decode("utf-8"))
        o = v.get("api_ozet") if isinstance(v, dict) else None
        if isinstance(o, dict) and o:
            with _ozet_kilit:
                _ozet.update(zaman=simdi, veri=o)
            return o
    except Exception as e:
        print(f"goz sso: veri.json okunamadı: {e}", flush=True)
    with _ozet_kilit:
        return _ozet["veri"]


def _belirtec_dogrula(t):
    t = (t or "").strip().lower()
    if len(t) != 64 or any(c not in "0123456789abcdef" for c in t):
        return None
    aday = hashlib.sha256(t.encode()).hexdigest()
    o = _api_ozet()
    for rol in IZINLI_ROLLER:
        b = str(o.get(rol) or "").strip().lower()
        if len(b) == 64 and hmac.compare_digest(aday, b):
            return rol
    return None


def _cerez_uret(rol):
    son = int(time.time()) + CEREZ_OMUR
    imza = hmac.new(SSO_SIR, f"{rol}.{son}".encode(), hashlib.sha256).hexdigest()
    return f"{rol}.{son}.{imza}"


def _cerez_dogrula(deger):
    try:
        rol, son, imza = (deger or "").split(".")
        if rol not in IZINLI_ROLLER or time.time() >= int(son):
            return None
        b = hmac.new(SSO_SIR, f"{rol}.{son}".encode(), hashlib.sha256).hexdigest()
        return rol if hmac.compare_digest(imza, b) else None
    except Exception:
        return None


def oturum(req: Request):
    if SSO_KAPALI:
        return "yonetici"
    return _cerez_dogrula(req.cookies.get(CEREZ_AD))


def oturum_sart(req: Request):
    rol = oturum(req)
    if not rol:
        raise HTTPException(401, "Oturum yok. Portal üzerinden açın.")
    return rol


# ---------------------------------------------------------------- iş sırası
SIRA = queue.Queue()
_durum_kilit = threading.Lock()


def _is_klasor(is_id):
    if not re.fullmatch(r"[0-9a-z_-]{6,40}", is_id or ""):
        raise HTTPException(404, "İş bulunamadı")
    k = ISLER / is_id
    if not k.is_dir():
        raise HTTPException(404, "İş bulunamadı")
    return k


def _yaz_json(yol: Path, veri):
    gecici = yol.with_suffix(".tmp")
    gecici.write_text(json.dumps(veri, ensure_ascii=False), encoding="utf-8")
    os.replace(gecici, yol)


def _oku_json(yol: Path, varsayilan=None):
    try:
        return json.loads(yol.read_text(encoding="utf-8"))
    except Exception:
        return varsayilan


def _durum_guncelle(k: Path, **alan):
    with _durum_kilit:
        d = _oku_json(k / "is.json", {})
        d.update(alan)
        _yaz_json(k / "is.json", d)
        return d


def _slug(ad):
    t = sozluk.ascii_tr(ad).lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t[:48] or "takip"


def _takip_ekle(is_bilgi, sonuc):
    ad = is_bilgi.get("takip_ad") or "Genel"
    yol = TAKIP / f"{_slug(ad)}.json"
    with _durum_kilit:
        t = _oku_json(yol, {"ad": ad, "kayitlar": []})
        t["ad"] = ad
        t["kayitlar"] = [x for x in t["kayitlar"] if x.get("is_id") != is_bilgi["id"]]
        t["kayitlar"].append({
            "is_id": is_bilgi["id"], "tarih": is_bilgi.get("tarih"),
            **{k: sonuc.get(k) for k in ("yesil_alan_yuzde", "yukseklik_oran", "genislik_oran", "yesillik", "sararma_yuzde")},
            "sayim": sonuc.get("sayim", {}),
        })
        t["kayitlar"].sort(key=lambda x: (x.get("tarih") or "", x["is_id"]))
        _yaz_json(yol, t)


def _isci():
    while True:
        is_id = SIRA.get()
        k = ISLER / is_id
        b = _oku_json(k / "is.json", {})
        if b.get("durum") != "sirada":
            continue
        _durum_guncelle(k, durum="calisiyor", ilerleme=1, mesaj="Başladı", basla=time.time())

        def ilerleme(p, m, k=k):
            _durum_guncelle(k, ilerleme=round(float(p), 1), mesaj=m)

        try:
            hedefler = b.get("hedefler", [])
            girdi = str(k / b["girdi"])
            if b["tur"] == "foto":
                s = motor.foto_analiz(girdi, hedefler, b["hassasiyet"], b.get("detayli", False), str(k), ilerleme)
            elif b["tur"] == "video":
                s = motor.video_analiz(girdi, hedefler, b["hassasiyet"], b.get("cizgi"), str(k), ilerleme)
            elif b["tur"] == "bitki":
                s = motor.bitki_analiz(girdi, hedefler, b["hassasiyet"], str(k), ilerleme)
                _takip_ekle(b, s)
            else:
                raise ValueError("Bilinmeyen iş türü")
            _yaz_json(k / "sonuc.json", s)
            _durum_guncelle(k, durum="bitti", ilerleme=100, mesaj="Tamam", bitis=time.time(),
                            ozet=_ozet_metni(b["tur"], s))
        except Exception as e:
            traceback.print_exc()
            _durum_guncelle(k, durum="hata", mesaj=f"Hata: {e}"[:300], bitis=time.time())


def _ozet_metni(tur, s):
    parca = [f"{a}: {n}" for a, n in (s.get("sayim") or {}).items()]
    for a, v in (s.get("alanlar") or {}).items():
        parca.append(f"{a}: %{v.get('yuzde', v.get('ortalama'))}")
    if s.get("gecis"):
        parca.append(f"çizgi {s['gecis']['giren']}↓ {s['gecis']['cikan']}↑")
    if tur == "bitki":
        parca.insert(0, f"yeşil %{s.get('yesil_alan_yuzde')} · boy %{s.get('yukseklik_oran')}")
    return " · ".join(parca)[:200]


def _baslangic_temizlik():
    bekleyen = []
    for k in ISLER.iterdir():
        b = _oku_json(k / "is.json")
        if not b:
            continue
        if b.get("durum") == "calisiyor":
            _durum_guncelle(k, durum="hata", mesaj="Servis yeniden başladı, iş yarıda kaldı. Tekrar gönderin.")
        elif b.get("durum") == "sirada":
            bekleyen.append((b.get("olusma", 0), k.name))
    for _, i in sorted(bekleyen):
        SIRA.put(i)


# ---------------------------------------------------------------- uygulama
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
ARAYUZ = Path(__file__).with_name("arayuz.html")


@app.on_event("startup")
def _basla():
    _baslangic_temizlik()
    threading.Thread(target=_isci, daemon=True).start()
    if os.environ.get("GOZ_ISIT", "1") == "1":
        threading.Thread(target=motor.isit, daemon=True).start()


@app.middleware("http")
async def _baslik(req: Request, devam):
    y = await devam(req)
    y.headers["X-Robots-Tag"] = "noindex, nofollow"
    y.headers["Referrer-Policy"] = "same-origin"
    y.headers["X-Content-Type-Options"] = "nosniff"
    if req.url.path.startswith("/api/") and "cache-control" not in y.headers:
        y.headers["Cache-Control"] = "no-store"
    return y


@app.get("/saglik")
def saglik():
    return {"tamam": True, "sira": SIRA.qsize(), "modeller": sorted(motor._M.keys()), "sahte": motor.SAHTE}


SSO_HTML = """<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer"><title>AE Göz · Giriş</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#F4F5F7;color:#2B2F35;font:15px/1.5 system-ui,sans-serif}
.k{background:#fff;border:1px solid #DDE1E6;border-radius:16px;padding:28px;width:min(420px,92vw);text-align:center}
.h{background:#FDECEC;color:#8E1117;border-radius:10px;padding:10px;margin-top:12px;display:none}
a{display:inline-block;margin-top:14px;background:#D32027;color:#fff;text-decoration:none;padding:9px 16px;border-radius:9px}</style></head>
<body><div class="k"><b>AE Göz · Görüntü İşleme</b><div id="d">Portal oturumu doğrulanıyor…</div><div id="h" class="h"></div>
<a id="g" href="__PORTAL__/" style="display:none">Portal'a Dön</a></div><script>
(async()=>{const p=new URLSearchParams((location.hash||'').replace(/^#/,''));const t=(p.get('t')||'').trim(),r=(p.get('r')||'yonetici').trim();
if(location.hash)history.replaceState(null,'','/sso');if(!t){location.replace('__BASLATICI__');return}
try{const y=await fetch('/sso/giris',{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',body:JSON.stringify({t,r})});
const v=await y.json().catch(()=>({}));if(!y.ok||!v.tamam)throw new Error(v.hata||('HTTP '+y.status));location.replace('/')}
catch(e){document.getElementById('d').textContent='Giriş tamamlanamadı';const h=document.getElementById('h');h.style.display='block';h.textContent=e.message;document.getElementById('g').style.display='inline-block'}})();
</script></body></html>"""


@app.get("/sso", response_class=HTMLResponse)
def sso_sayfa():
    return SSO_HTML.replace("__PORTAL__", PORTAL_URL).replace("__BASLATICI__", BASLATICI)


@app.post("/sso/giris")
async def sso_giris(req: Request):
    try:
        g = await req.json()
    except Exception:
        g = {}
    rol = _belirtec_dogrula(str(g.get("t", "")))
    if not rol:
        return JSONResponse({"tamam": False, "hata": "Portal yetkisi doğrulanamadı. Portal üzerinden tekrar açın."}, 403)
    y = JSONResponse({"tamam": True, "rol": rol})
    y.set_cookie(CEREZ_AD, _cerez_uret(rol), max_age=CEREZ_OMUR, httponly=True, secure=True, samesite="lax", path="/")
    return y


@app.get("/sso/cikis")
def sso_cikis():
    y = RedirectResponse(PORTAL_URL + "/", 302)
    y.delete_cookie(CEREZ_AD, path="/")
    return y


@app.get("/")
def ana(req: Request):
    if not oturum(req):
        return RedirectResponse(BASLATICI, 302)
    return HTMLResponse(ARAYUZ.read_text(encoding="utf-8"), headers={"Cache-Control": "no-cache"})


@app.get("/canli")
def canli(req: Request):
    if not oturum(req):
        return RedirectResponse(BASLATICI, 302)
    return HTMLResponse(Path(__file__).with_name("canli.html").read_text(encoding="utf-8"), headers={"Cache-Control": "no-cache"})


@app.get("/canli/lib/{ad}")
def canli_lib(req: Request, ad: str):
    oturum_sart(req)
    if ad not in CANLI_DOSYA or not (CANLI_LIB / ad).is_file():
        raise HTTPException(404, "Dosya yok")
    return FileResponse(CANLI_LIB / ad, headers={"Cache-Control": "private, max-age=604800"})


@app.get("/canli/model/{ad}")
def canli_model(req: Request, ad: str):
    oturum_sart(req)
    if ad not in ("lite0.tflite", "lite2.tflite") or not (CANLI_LIB / ad).is_file():
        raise HTTPException(404, "Model yok")
    return FileResponse(CANLI_LIB / ad, media_type="application/octet-stream",
                        headers={"Cache-Control": "private, max-age=604800"})


@app.get("/api/sozluk")
def api_sozluk(req: Request):
    oturum_sart(req)
    return {"hazir": sozluk.HAZIR, "tum": sorted(sozluk.S.keys()),
            "alan": sorted(k for k, v in sozluk.S.items() if v[1] == "alan")}


@app.post("/api/is")
async def is_olustur(req: Request, dosya: UploadFile = File(...), tur: str = Form(...), hedef: str = Form(""),
                     hassasiyet: str = Form("orta"), detayli: str = Form("0"), cizgi: str = Form(""),
                     takip_ad: str = Form(""), tarih: str = Form("")):
    oturum_sart(req)
    if tur not in ("foto", "video", "bitki"):
        raise HTTPException(400, "Geçersiz tür")
    if hassasiyet not in ("dusuk", "orta", "yuksek"):
        hassasiyet = "orta"
    hedefler = sozluk.coz(hedef)
    if tur in ("foto", "video") and not hedefler:
        raise HTTPException(400, "Ne aranacağını yazın (ör. araç, domates, bulut).")
    uz = Path(dosya.filename or "").suffix.lower()
    izinli = VIDEO_UZ if tur == "video" else RESIM_UZ
    if uz not in izinli:
        raise HTTPException(400, f"Bu dosya türü desteklenmiyor ({uz or 'uzantısız'}).")
    if shutil.disk_usage(VERI).free < EN_AZ_BOS_DISK:
        raise HTTPException(507, "Sunucuda yer az; yükleme şimdilik kapalı.")
    cz = None
    if tur == "video" and cizgi.strip():
        try:
            cz = [min(1.0, max(0.0, float(v))) for v in cizgi.split(",")][:4]
            if len(cz) != 4 or (abs(cz[0] - cz[2]) + abs(cz[1] - cz[3])) < 0.02:
                cz = None
        except ValueError:
            cz = None
    simdi = datetime.now(TR)
    is_id = simdi.strftime("%Y%m%d-%H%M%S-") + secrets.token_hex(3)
    k = ISLER / is_id
    k.mkdir(parents=True)
    girdi = f"girdi{uz}"
    boyut = 0
    with open(k / girdi, "wb") as f:
        while True:
            parca = await dosya.read(1024 * 1024)
            if not parca:
                break
            boyut += len(parca)
            if boyut > EN_BUYUK_DOSYA:
                f.close()
                shutil.rmtree(k, ignore_errors=True)
                raise HTTPException(413, "Dosya çok büyük (en çok 700 MB).")
            f.write(parca)
    if tarih and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", tarih):
        tarih = ""
    bilgi = {"id": is_id, "tur": tur, "hedef_metni": hedef.strip()[:200], "hedefler": hedefler,
             "hassasiyet": hassasiyet, "detayli": detayli == "1", "cizgi": cz, "girdi": girdi,
             "dosya_adi": (dosya.filename or "")[:120], "boyut": boyut,
             "takip_ad": takip_ad.strip()[:60] if tur == "bitki" else "",
             "takip_slug": _slug(takip_ad.strip()[:60]) if tur == "bitki" else "",
             "tarih": tarih or simdi.strftime("%Y-%m-%d"),
             "olusma": time.time(), "durum": "sirada", "ilerleme": 0, "mesaj": "Sırada"}
    _yaz_json(k / "is.json", bilgi)
    SIRA.put(is_id)
    return {"id": is_id, "sira": SIRA.qsize()}


@app.get("/api/is/{is_id}")
def is_durum(req: Request, is_id: str):
    oturum_sart(req)
    k = _is_klasor(is_id)
    b = _oku_json(k / "is.json", {})
    if b.get("durum") == "bitti":
        b["sonuc"] = _oku_json(k / "sonuc.json", {})
    return b


@app.get("/api/is/{is_id}/{ad}")
def is_dosya(req: Request, is_id: str, ad: str):
    oturum_sart(req)
    k = _is_klasor(is_id)
    if ad not in ("cikti.jpg", "cikti.mp4", "ilk_kare.jpg", "kucuk.jpg", "sonuc.json", "sonuc.csv") and not ad.startswith("girdi."):
        raise HTTPException(404, "Dosya yok")
    if ad == "sonuc.csv":
        s = _oku_json(k / "sonuc.json", {})
        satir = ["ad;guven;x0;y0;x1;y1"] + [f"{n['ad']};{n['guven']};" + ";".join(map(str, n["kutu"])) for n in s.get("nesneler", [])]
        if s.get("zaman"):
            anahtar = sorted({a for z in s["zaman"] for a in z if a != "sn"})
            satir = ["sn;" + ";".join(anahtar)] + [f"{z['sn']};" + ";".join(str(z.get(a, 0)) for a in anahtar) for z in s["zaman"]]
        yol = k / "sonuc.csv"
        yol.write_text("\ufeff" + "\n".join(satir), encoding="utf-8")
    yol = k / ad
    if not yol.is_file():
        raise HTTPException(404, "Dosya yok")
    return FileResponse(yol, headers={"Cache-Control": "private, max-age=86400"})


@app.get("/api/isler")
def isler(req: Request, adet: int = 40):
    oturum_sart(req)
    liste = []
    for k in sorted(ISLER.iterdir(), reverse=True)[: max(1, min(adet, 200))]:
        b = _oku_json(k / "is.json")
        if b:
            liste.append({x: b.get(x) for x in ("id", "tur", "hedef_metni", "durum", "ilerleme", "mesaj", "ozet",
                                                 "dosya_adi", "takip_ad", "tarih")})
    return {"isler": liste, "sira": SIRA.qsize()}


@app.get("/api/takip")
def takip_liste(req: Request):
    oturum_sart(req)
    out = []
    for y in sorted(TAKIP.glob("*.json")):
        t = _oku_json(y, {})
        if t:
            out.append({"slug": y.stem, "ad": t.get("ad"), "kayit": len(t.get("kayitlar", [])),
                        "son": (t.get("kayitlar") or [{}])[-1].get("tarih")})
    return {"takipler": out}


@app.get("/api/takip/{slug}")
def takip_detay(req: Request, slug: str):
    oturum_sart(req)
    if not re.fullmatch(r"[a-z0-9-]{1,48}", slug):
        raise HTTPException(404, "Takip yok")
    t = _oku_json(TAKIP / f"{slug}.json")
    if not t:
        raise HTTPException(404, "Takip yok")
    return t
