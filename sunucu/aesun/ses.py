"""Ses Üretim Atölyesi (Özel Alan): VoxCPM2 ile Türkçe seslendirme, ses tasarımı ve klon.
Bu kapsayıcı yalnız iş dosyası yazar ve sonucu sunar; üretim GitHub'ın ayrı makinesinde yapılır
(.github/workflows/ses_atolyesi.yml). Sunucudaki tetik zamanlayıcısı (ses_tetik.sh) kuyruğu görünce işi başlatır.
Klasör: /veri/ses → kuyruk/ (bekleyen), isleniyor/, durum/<kod>.json, cikti/<kod>.mp3, referans/ (kütüphane sesleri),
kutuphane.json. Metinler ve klon sesler GitHub'a yazılmaz, yalnız bu sunucuda durur."""
import base64, json, os, re, secrets, time
from pathlib import Path
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse, FileResponse

KOK = Path(os.environ.get("AESUN_SES", "/veri/ses"))
OKU = {"yonetici", "oz_ses", "oz_ses_y"}
YAZ = {"yonetici", "oz_ses_y"}
BAS = {"Cache-Control": "private, no-store", "X-Robots-Tag": "noindex, nofollow"}
KOD = re.compile(r"^[a-z0-9_]{3,60}$")
UZANTI = {"wav", "mp3", "m4a", "ogg", "webm", "flac", "aac", "mp4"}
router = APIRouter()
_roller = None


def bagla(fn):
    global _roller
    _roller = fn


def _yetki(req: Request, yaz: bool):
    r = _roller(req) if _roller else set()
    if not r & (YAZ if yaz else OKU):
        raise HTTPException(401 if not r else 403, "Ses Atölyesi yetkisi gerekli")


def _jyaz(p: Path, v):
    p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_suffix(p.suffix + ".tmp")
    t.write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(t, p)


def _joku(p: Path, vars_=None):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return vars_


def _kutuphane():
    return _joku(KOK / "kutuphane.json", {"sesler": []}) or {"sesler": []}


def _slug(s: str) -> str:
    tr = str.maketrans("çğıöşüÇĞİÖŞÜ ", "cgiosuCGIOSU_")
    s = re.sub(r"[^a-z0-9_]", "", (s or "").translate(tr).lower())[:40]
    return s or "ses"


async def _govde(req: Request, sinir: int):
    b = await req.body()
    if len(b) > sinir:
        raise HTTPException(413, "çok büyük")
    try:
        v = json.loads(b or b"{}")
        assert isinstance(v, dict)
        return v
    except Exception:
        raise HTTPException(400, "geçersiz JSON")


@router.get("/v1/ses/durum")
def durum(request: Request):
    _yetki(request, False)
    isler = []
    for p in sorted((KOK / "durum").glob("*.json"), key=lambda x: x.stat().st_mtime, reverse=True)[:60]:
        d = _joku(p, {})
        if d:
            d.pop("metin", None)
            d["mp3"] = (KOK / "cikti" / f"{p.stem}.mp3").is_file()
            isler.append(d)
    tetik = _joku(KOK / "tetik.json", {}) or {}
    varsayilan = _joku(KOK / "varsayilan.json", {}) or {}
    gizli = {"voice_id", "ayar", "ref_metin"}
    kut = [{k: v for k, v in x.items() if k not in gizli} for x in _kutuphane().get("sesler", [])]
    return JSONResponse({"tamam": True, "kutuphane": kut, "isler": isler,
                         "sirada": len(list((KOK / "kuyruk").glob("*.json"))), "calisiyor": bool(tetik.get("calisiyor")),
                         "tetik": tetik, "varsayilan": varsayilan}, headers=BAS)


@router.get("/v1/ses/is/{kod}")
def is_detay(kod: str, request: Request):
    _yetki(request, False)
    if not KOD.match(kod):
        raise HTTPException(400, "geçersiz kod")
    d = _joku(KOK / "durum" / f"{kod}.json")
    if not d:
        raise HTTPException(404, "yok")
    return JSONResponse({"tamam": True, "is": d}, headers=BAS)


@router.post("/v1/ses/is")
async def is_ekle(request: Request):
    """Yeni seslendirme işi: {ad, metin, ses, hiz, stil, cfg, adim, oto_ton}"""
    _yetki(request, True)
    g = await _govde(request, 64 * 1024)
    metin = str(g.get("metin") or "").strip()
    if not metin or len(metin) > 8000:
        raise HTTPException(400, "metin 1–8000 karakter olmalı")
    ses = str(g.get("ses") or "")
    kanal = re.sub(r"[^A-Za-z0-9_]", "", str(g.get("kanal") or ""))[:20]
    if not ses:   # ses seçilmediyse: kanalın içerik sesi, yoksa genel içerik sesi
        vs = _joku(KOK / "varsayilan.json", {}) or {}
        ses = (vs.get("kanallar") or {}).get(kanal, "") or vs.get("genel") or ""
    if ses not in {s.get("id") for s in _kutuphane().get("sesler", [])}:
        raise HTTPException(400, "ses kütüphanede yok")
    def sayi(k, v, a, b):
        try:
            x = float(g.get(k, v))
        except Exception:
            x = v
        return max(a, min(b, x))
    kod = time.strftime("%Y%m%d_%H%M%S") + "_" + _slug(str(g.get("ad") or ses))[:24] + "_" + secrets.token_hex(2)
    is_ = {"kod": kod, "ad": str(g.get("ad") or "")[:80] or kod, "ses": ses, "metin": metin,
           "hiz": sayi("hiz", 1.0, 0.6, 1.6), "cfg": sayi("cfg", 2.0, 1.0, 3.5), "adim": int(sayi("adim", 10, 4, 30)),
           "stil": str(g.get("stil") or "")[:200], "oto_ton": bool(g.get("oto_ton", True)),
           "ara": sayi("ara", 0.25, 0.0, 1.5), "kanal": kanal, "zaman": int(time.time())}
    _jyaz(KOK / "kuyruk" / f"{kod}.json", is_)
    _jyaz(KOK / "durum" / f"{kod}.json", {**{k: v for k, v in is_.items()}, "durum": "sırada"})
    return JSONResponse({"tamam": True, "kod": kod}, headers=BAS)


@router.post("/v1/ses/kutuphane")
async def kutuphane_ekle(request: Request):
    """Kütüphaneye ses ekler. tur=klon: {ad, aciklama, onay:true, dosya_b64, uzanti, ref_metin?}
    tur=tasarim: {ad, tarif} — ilk işte örnek üretilir, sonra hep o örnekten klonlanır (ses tutarlı kalır)."""
    _yetki(request, True)
    g = await _govde(request, 12 * 1024 * 1024)
    tur, ad = str(g.get("tur") or ""), str(g.get("ad") or "").strip()[:60]
    if not ad:
        raise HTTPException(400, "ad gerekli")
    k = _kutuphane()
    sid = _slug(ad)
    var = {s.get("id") for s in k.get("sesler", [])}
    while sid in var:
        sid = sid[:36] + "_" + secrets.token_hex(2)
    kayit = {"id": sid, "ad": ad, "tur": tur, "aciklama": str(g.get("aciklama") or "")[:200], "eklendi": int(time.time()),
             "hiz": float(g.get("hiz") or 1.0)}
    if tur == "klon":
        if g.get("onay") is not True:
            raise HTTPException(400, "İzin onayı gerekli: yalnız kendi sesin ya da açık izin aldığın ses klonlanabilir")
        uz = str(g.get("uzanti") or "wav").lower().strip(".")
        if uz not in UZANTI:
            raise HTTPException(400, "desteklenmeyen dosya türü")
        try:
            veri = base64.b64decode(str(g.get("dosya_b64") or ""), validate=True)
        except Exception:
            raise HTTPException(400, "dosya okunamadı")
        if not 2_000 < len(veri) < 9 * 1024 * 1024:
            raise HTTPException(400, "dosya 9 MB'tan küçük olmalı")
        (KOK / "referans").mkdir(parents=True, exist_ok=True)
        (KOK / "referans" / f"{sid}.{uz}").write_bytes(veri)
        kayit.update(ref=f"{sid}.{uz}", ref_metin=str(g.get("ref_metin") or "")[:600], onay=True)
    elif tur == "tasarim":
        tarif = str(g.get("tarif") or "").strip()[:300]
        if not tarif:
            raise HTTPException(400, "tarif gerekli")
        kayit.update(tarif=tarif, ref=None)
    else:
        raise HTTPException(400, "tur klon ya da tasarim olmalı")
    k.setdefault("sesler", []).append(kayit)
    _jyaz(KOK / "kutuphane.json", k)
    return JSONResponse({"tamam": True, "id": sid}, headers=BAS)


@router.post("/v1/ses/kutuphane/sil")
async def kutuphane_sil(request: Request):
    """Sesi kütüphaneden kaldırır; dosyası silinmez, referans/arsiv/ altına taşınır (geri alınabilir)."""
    _yetki(request, True)
    g = await _govde(request, 4096)
    sid = str(g.get("id") or "")
    k = _kutuphane()
    kalan = [s for s in k.get("sesler", []) if s.get("id") != sid]
    giden = next((s for s in k.get("sesler", []) if s.get("id") == sid), None)
    if not giden:
        raise HTTPException(404, "yok")
    if giden.get("ref"):
        a = KOK / "referans" / "arsiv"
        a.mkdir(parents=True, exist_ok=True)
        try:
            os.replace(KOK / "referans" / giden["ref"], a / f"{int(time.time())}_{giden['ref']}")
        except Exception:
            pass
    arsiv = _joku(KOK / "kutuphane_arsiv.json", []) or []
    arsiv.append({**giden, "silindi": int(time.time())})
    _jyaz(KOK / "kutuphane_arsiv.json", arsiv)
    k["sesler"] = kalan
    _jyaz(KOK / "kutuphane.json", k)
    return JSONResponse({"tamam": True}, headers=BAS)


@router.get("/v1/ses/dosya/{kod}.mp3")
def dosya(kod: str, request: Request):
    _yetki(request, False)
    if not KOD.match(kod):
        raise HTTPException(400, "geçersiz kod")
    p = KOK / "cikti" / f"{kod}.mp3"
    if not p.is_file():
        raise HTTPException(404, "henüz hazır değil")
    return FileResponse(p, media_type="audio/mpeg", headers=BAS, filename=f"{kod}.mp3")


@router.get("/v1/ses/ornek/{sid}")
def ornek(sid: str, request: Request):
    """Kütüphanedeki sesin örnek/referans kaydı (dinlemek için)."""
    _yetki(request, False)
    s = next((x for x in _kutuphane().get("sesler", []) if x.get("id") == sid), None)
    dosya = s.get("ornek") or s.get("ref") if s else None
    if not dosya:
        raise HTTPException(404, "örnek yok")
    p = KOK / "referans" / dosya
    if not p.is_file():
        raise HTTPException(404, "örnek yok")
    tur = {"mp3": "audio/mpeg", "wav": "audio/wav", "webm": "audio/webm", "ogg": "audio/ogg", "m4a": "audio/mp4"}.get(p.suffix[1:], "application/octet-stream")
    return FileResponse(p, media_type=tur, headers=BAS)


# ---- Video analiz kuyruğu: portal link gönderir; Claude (ya da Anti/GPT) analiz edip icerik/analiz/sonuc/<kod>.md yazar ----
URL = re.compile(r"^https?://[^\s<>\"']{6,500}$")


@router.post("/v1/ses/analiz")
async def analiz_ekle(request: Request):
    _yetki(request, True)
    g = await _govde(request, 8192)
    url = str(g.get("url") or "").strip()
    if not URL.match(url):
        raise HTTPException(400, "geçerli bir video adresi gir (https://…)")
    kod = time.strftime("%Y%m%d_%H%M%S") + "_" + secrets.token_hex(2)
    _jyaz(KOK / "analiz" / f"{kod}.json", {"kod": kod, "url": url, "not": str(g.get("not") or "")[:600],
                                           "skill_yap": bool(g.get("skill_yap", True)), "durum": "sırada", "zaman": int(time.time())})
    return JSONResponse({"tamam": True, "kod": kod}, headers=BAS)


@router.get("/v1/ses/analiz")
def analiz_liste(request: Request):
    _yetki(request, False)
    out = [d for d in (_joku(p, {}) for p in sorted((KOK / "analiz").glob("*.json"), reverse=True)[:60]) if d]
    return JSONResponse({"tamam": True, "analizler": out}, headers=BAS)


@router.post("/v1/ses/varsayilan")
async def varsayilan_yap(request: Request):
    """İçerik sesi: {id, kanal?}. kanal boşsa genel içerik sesi; id boşsa kanal ayarı kaldırılır.
    Sunucudaki tetik bunu depodaki sunucu/vox_kuyruk/VARSAYILAN.json'a yansıtır (Claude/Anti/GPT oradan okur)."""
    _yetki(request, True)
    g = await _govde(request, 2048)
    sid = str(g.get("id") or "")
    kanal = re.sub(r"[^A-Za-z0-9_]", "", str(g.get("kanal") or ""))[:20]
    if sid and sid not in {x.get("id") for x in _kutuphane().get("sesler", [])}:
        raise HTTPException(400, "ses kütüphanede yok")
    v = _joku(KOK / "varsayilan.json", {}) or {}
    if kanal:
        k = v.setdefault("kanallar", {})
        if sid: k[kanal] = sid
        else: k.pop(kanal, None)
    else:
        if not sid:
            raise HTTPException(400, "genel içerik sesi boş olamaz")
        v["genel"] = sid
    v["guncelleme"] = int(time.time())
    _jyaz(KOK / "varsayilan.json", v)
    (KOK / "varsayilan.degisti").write_text("1")
    return JSONResponse({"tamam": True, "varsayilan": v}, headers=BAS)
