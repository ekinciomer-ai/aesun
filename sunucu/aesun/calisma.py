"""Ders Çalışma (Özel Alan): öğrenci çalışma kayıtları.
Her öğrencinin kaydı (çözdüğü sorular, mini denemeler, kendi girdiği çalışmalar) tarayıcıda uygulama anahtarıyla
(oz_calisma) şifrelenir; sunucu içeriği göremez, yalnız saklar. GitHub'a yazılmaz: /veri/calisma/<kul>.json.
Her yazımda önceki hali gecmis/ altına alınır (son 40 sürüm) — yanlış bir yazım geri alınabilir.
Okuma: koçun analizi (calisma2) portal verisinden taze okunur; yönetici tüm öğrencilerin kayıtlarını alır."""
import json, os, re, time
from pathlib import Path
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse

KOK = Path(os.environ.get("AESUN_CALISMA", "/veri/calisma"))
ROL = {"yonetici", "oz_calisma"}
KUL = re.compile(r"^[a-z0-9._-]{1,40}$")
BAS = {"Cache-Control": "private, no-store", "X-Robots-Tag": "noindex, nofollow"}
router = APIRouter()
_roller = None
_esitle = None
_durum = None
_veri = None
_son = {"t": 0.0}


def bagla(roller, esitle=None, durum=None, veri=None):
    global _roller, _esitle, _durum, _veri
    _roller, _esitle, _durum, _veri = roller, esitle, durum, veri


def _yetki(req: Request):
    r = _roller(req) if _roller else set()
    if not r & ROL:
        raise HTTPException(401 if not r else 403, "Ders Çalışma yetkisi gerekli")
    return r


def _joku(p: Path):
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return None


def _taze():
    """Sunucudaki portal kopyası eskiyse GitHub'dan yenile (en sık 20 sn'de bir)."""
    if not _esitle or time.time() - _son["t"] < 20:
        return
    _son["t"] = time.time()
    try:
        if not _durum or time.time() - float(_durum.get("son") or 0) > 20:
            _esitle()
    except Exception:
        pass


@router.get("/v1/calisma/veri")
def calisma_veri(request: Request, kul: str = ""):
    r = _yetki(request)
    _taze()
    v = _joku(_veri / "portal/veri.json") if _veri else None
    analiz = (v or {}).get("calisma2")
    il = {}
    if kul:
        if not KUL.match(kul):
            raise HTTPException(400, "geçersiz kullanıcı")
        k = _joku(KOK / (kul + ".json"))
        if k:
            il[kul] = k
    elif "yonetici" in r:
        for p in sorted(KOK.glob("*.json")):
            k = _joku(p)
            if k:
                il[p.stem] = k
    ey = {}
    for p in sorted((KOK / "eyotek").glob("*.json")):
        k = _joku(p)
        if k:
            ey[p.stem] = k
    return JSONResponse({"calisma2": analiz, "ilerleme": il, "eyotek": ey}, headers=BAS)


@router.post("/v1/calisma/eyotek")
async def eyotek_yaz(request: Request, ogr: str):
    """Okul sisteminden (Eyotek) tarayıcıda toplanan veriler; portal sayfası uygulama anahtarıyla şifreler."""
    _yetki(request)
    if not KUL.match(ogr or ""):
        raise HTTPException(400, "geçersiz öğrenci")
    g = await request.body()
    if len(g) > 4 * 1024 * 1024:
        raise HTTPException(413, "çok büyük")
    try:
        b = json.loads(g)
        assert isinstance(b.get("iv"), str) and isinstance(b.get("ct"), str) and len(b["iv"]) < 64
        yeni = {"iv": b["iv"], "ct": b["ct"], "z": float(b.get("z") or time.time() * 1000)}
    except Exception:
        raise HTTPException(400, "geçersiz kayıt")
    d = KOK / "eyotek"
    d.mkdir(parents=True, exist_ok=True)
    hedef = d / (ogr + ".json")
    eski = _joku(hedef)
    if eski:
        gd = KOK / "gecmis" / ("eyotek_" + ogr)
        gd.mkdir(parents=True, exist_ok=True)
        (gd / f"{int(time.time() * 1000)}.json").write_text(json.dumps(eski), encoding="utf-8")
        for p in sorted(gd.glob("*.json"))[:-40]:
            p.unlink(missing_ok=True)
    t = hedef.with_suffix(".tmp")
    t.write_text(json.dumps(yeni), encoding="utf-8")
    os.replace(t, hedef)
    return JSONResponse({"tamam": True, "z": yeni["z"]}, headers=BAS)


@router.post("/v1/calisma/ilerleme")
async def calisma_yaz(request: Request, kul: str):
    _yetki(request)
    if not KUL.match(kul or ""):
        raise HTTPException(400, "geçersiz kullanıcı")
    g = await request.body()
    if len(g) > 3 * 1024 * 1024:
        raise HTTPException(413, "çok büyük")
    try:
        b = json.loads(g)
        assert isinstance(b.get("iv"), str) and isinstance(b.get("ct"), str) and len(b["iv"]) < 64
        yeni = {"iv": b["iv"], "ct": b["ct"], "z": float(b.get("z") or 0)}
    except Exception:
        raise HTTPException(400, "geçersiz kayıt")
    hedef = KOK / (kul + ".json")
    eski = _joku(hedef)
    if eski and float(eski.get("z") or 0) > yeni["z"]:
        return JSONResponse({"tamam": False, "daha_yeni": True, "kayit": eski}, status_code=409, headers=BAS)
    KOK.mkdir(parents=True, exist_ok=True)
    if eski:
        gd = KOK / "gecmis" / kul
        gd.mkdir(parents=True, exist_ok=True)
        (gd / f"{int(time.time() * 1000)}.json").write_text(json.dumps(eski), encoding="utf-8")
        for p in sorted(gd.glob("*.json"))[:-40]:
            p.unlink(missing_ok=True)
    t = hedef.with_suffix(".tmp")
    t.write_text(json.dumps(yeni), encoding="utf-8")
    os.replace(t, hedef)
    return JSONResponse({"tamam": True, "z": yeni["z"]}, headers=BAS)
