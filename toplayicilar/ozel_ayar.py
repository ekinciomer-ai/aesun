"""Gizli tesis ayarı (tesisat numaraları, santral kimlikleri, müşteri adları).
Açık depoda (aesun) tutulmaz: gizli depodan (epias-ptf/ozel/tesis.json) Pi'nin kendi belirteciyle indirilir,
~/.aesun/tesis.json olarak saklanır (yalnız Pi kullanıcısı okur). İnternet yoksa son kopya kullanılır.
Yalnız standart kütüphane."""
import json, os, time, urllib.request
from pathlib import Path

YOL = Path.home() / ".aesun" / "tesis.json"
URL = "https://api.github.com/repos/ekinciomer-ai/epias-ptf/contents/ozel/tesis.json"


def _belirtec():
    for f in (Path.home() / ".aesun/osos.env",):
        if f.exists():
            for s in f.read_text().splitlines():
                if s.startswith("GITHUB_TOKEN="):
                    return s.split("=", 1)[1].strip().strip('"')
    return os.environ.get("GITHUB_TOKEN", "")


def guncelle(belirtec=None, en_eski_sn=6 * 3600):
    """Kopya yoksa ya da eskiyse indirir. Hata olursa eski kopya kalır; asla istisna fırlatmaz."""
    try:
        if YOL.exists() and time.time() - YOL.stat().st_mtime < en_eski_sn:
            return True
        b = belirtec or _belirtec()
        if not b:
            return YOL.exists()
        r = urllib.request.Request(URL, headers={"Authorization": "Bearer " + b, "Accept": "application/vnd.github.raw+json",
                                                 "User-Agent": "aesun-pi"})
        with urllib.request.urlopen(r, timeout=20) as y:
            v = json.loads(y.read().decode("utf-8"))
        if not isinstance(v, dict) or not v.get("tesisat"):
            return YOL.exists()
        YOL.parent.mkdir(parents=True, exist_ok=True)
        t = YOL.with_suffix(".tmp")
        t.write_text(json.dumps(v, ensure_ascii=False, indent=1), encoding="utf-8")
        os.chmod(t, 0o600)
        os.replace(t, YOL)
        return True
    except Exception:
        return YOL.exists()


def oku():
    try:
        return json.loads(YOL.read_text(encoding="utf-8"))
    except Exception:
        return {}


def durum():
    """Nabız için: kopya var mı, kaç saatlik, kaç tesis (değerlerin kendisi yazılmaz)."""
    if not YOL.exists():
        return {"var": False}
    v = oku()
    return {"var": bool(v.get("tesisat")), "yas_sa": round((time.time() - YOL.stat().st_mtime) / 3600, 1),
            "tesis": len(v.get("tesisat") or {})}
