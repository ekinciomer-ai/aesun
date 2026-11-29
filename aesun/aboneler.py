"""Abone kayitlari - v3 panelin tek dogruluk kaynagi.

mahsup=True olanlar EPDK 14531 mahsuplasma havuzuna girer (T1, T2, A3).
mahsup=False olanlar sadece izlenir; hesaplara katilmaz.
5. abone (Anka) ayarlari v3_ayarlar.json'dan okunur, panelden duzenlenir.
"""

import sys as _sys
from pathlib import Path as _Path
_sys.path.insert(0, str(_Path(__file__).resolve().parent.parent / "toplayicilar"))
try:   # tesisat numaraları, müşteri adları ve santral kimlikleri açık depoda tutulmaz (gizli ayar)
    import ozel_ayar as _oz
    _oz.guncelle(); _OZ = _oz.oku()
except Exception:
    _OZ = {}
_T, _K, _A, _I = (_OZ.get(x) or {} for x in ("tesisat", "key", "ad", "inv"))
_ID = lambda k: (_I.get(k, "").split(":", 1) + [""])[1]

ABONELER = [
    {"key": "tekyildiz_1", "kod": "T1", "ad": "Tekyıldız 1", "tesisat": _T.get("T1"),
     "carpan": 1890.0, "uretim": True, "tuketim": True, "mahsup": True, "kurulu_kwp": 1007.13,
     "renk": 1},
    {"key": "tekyildiz_2", "kod": "T2", "ad": "Tekyıldız 2", "tesisat": _T.get("T2"),
     "carpan": 1890.0, "uretim": True, "tuketim": True, "mahsup": True, "kurulu_kwp": 1035.0,
     "renk": 2},
    {"key": "aksaray_3", "kod": "A3", "ad": "Aksaray 3", "tesisat": _T.get("A3"),
     "carpan": 3150.0, "uretim": False, "tuketim": True, "mahsup": True, "kurulu_kwp": None,
     "renk": 3},
    {"key": _K.get("YD", "abone_yd"), "kod": "YD", "ad": _A.get("YD", "YD Santrali"), "tesisat": _T.get("YD"),
     "carpan": 1260.0, "uretim": True, "tuketim": True, "mahsup": False, "kurulu_kwp": 1300.0,
     "inverter": {"kaynak": "sungrow", "ps_id": _ID("YD"), "ad": _A.get("YD_sungrow", "YD")},
     "renk": 4},
    {"key": _K.get("Anka", "abone_anka"), "kod": "Anka", "ad": _A.get("Anka", "Anka Santrali"), "tesisat": _T.get("Anka"),
     "carpan": 6300.0, "sayac_seri": _OZ.get("anka_sayac_seri"), "uretim": True, "tuketim": True,
     "mahsup": False, "kurulu_kwp": 3300.0,
     "inverter": {"kaynak": "sungrow", "ps_id": _ID("Anka"), "ad": _A.get("Anka_sungrow", "Anka")},
     "renk": 5},
    {"key": "aksaray_enerji", "kod": "AE", "ad": "Aksaray Enerji", "tesisat": _T.get("AE"),
     "carpan": 1575.0, "uretim": True, "tuketim": True, "mahsup": False, "kurulu_kwp": None,
     "inverter": {"kaynak": "inavitas", "plant_id": int(_ID("AE") or 0) or None, "ad": "Aksaray_GES"},
     "renk": 6},
]

DUZENLENEBILIR = ("ad", "kod", "carpan", "uretim", "tuketim", "kurulu_kwp")


def abone_listesi(ayarlar=None):
    """Varsayilan kayitlarin uzerine v3_ayarlar.json'daki abone duzenlemelerini uygular."""
    ek = ((ayarlar or {}).get("aboneler") or {})
    sonuc = []
    for a in ABONELER:
        b = dict(a)
        for k, v in (ek.get(a["key"]) or {}).items():
            if k in DUZENLENEBILIR:
                b[k] = v
        sonuc.append(b)
    return sonuc


def abone_bul(key, ayarlar=None):
    for a in abone_listesi(ayarlar):
        if a["key"] == key:
            return a
    return None
