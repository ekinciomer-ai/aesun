"""AEMonitoring · Sistem bekçisi (dış gözlemci, saha Pi'sinde; cihaz_detay.py içinden 10 dk'da bir).

Merkez sunucu (eski adı ns1; 28.10.2026'dan beri 159.198.76.80) kendi bekçisiyle (sunucu/aesun/bekci.sh) kapsayıcıları onarır; bu modül sunucudan BAĞIMSIZ olarak dışarıdan bakar:
  - merkez API ve ns1 bekçisi yanıt veriyor mu, ns1 bekçisi sorun bildiriyor mu, son 24 saatte kaç onarım yaptı
  - işler zamanında çalışıyor mu (epias-ptf n8n/is_hatalari.json — ns1 tamamen çökse de GitHub'dan okunur)
      Bildirimler 15 dk (sınır 45 dk) · Veri arşivi 1 sa (150 dk) · Durum analizi 1 sa (150 dk)
  - bir iş sınırın iki katını aşarsa YEDEK YOL: aynı iş GitHub'da çalıştırılır (repository_dispatch, iş başına saatte en çok bir)
    → ns1 çökse de bildirimler (bu sorunun uyarısı dahil) ve arşiv aksamaz.
Çıktı: n8n/sistem_bekci.json (bildirim_isler "🖥️ Sistem" uyarısı ve panel bunu okur).
"""
import json, urllib.request
from datetime import datetime

from ortak import AESUN, REPO, TOK, TR, gh, log, zaman

DOSYA = "n8n/sistem_bekci.json"
YEREL = AESUN / "sistem_bekci.json"
API = "https://api.aksarayenerji.net/v1/"
ISLER = {  # iş adı: (sınır dk, yedek olay türü)
    "Bildirimler": (45, "yedek_bildirim"),
    "Veri arşivi": (150, "yedek_arsiv"),
    "Durum analizi": (150, "yedek_analiz"),
    "İzleme özeti": (80, "yedek_izleme"),
    "Portal denetimi": (100, "portal_bekci"),   # 24 Eki: ns1 + GitHub (portal_bekci.yml) — 30 dk'da bir
}
# Listede olmayan işler kendiliğinden izlenir: is_hatalari'nda görülen her iş için gözlenen çalışma aralıkları öğrenilir
# (son 12 aralığın medyanı); sınır = en az 45 dk, en çok 3 × medyan. 7 gündür çalışmayan iş emekli sayılır (uyarı yok).
EMEKLI_GUN = 7
ARALIK_DK = 10
OLAGAN = {"Bildirimler": "15 dk", "İzleme özeti": "30 dk"}



def _onarim_taze(b, dk=120):
    """ns1'in son onarımı son 2 saatte mi? Onarım sayacı 24 saat geriye bakar; sorun çözüldükten sonra
    sayaç sıfırlanana kadar boşuna "sorun" denmesin (25.10: Portal denetimi düzeltildi, sayaç 18'de kaldı)."""
    from datetime import datetime, timezone
    try:
        t = datetime.fromisoformat(str(b.get("son_onarim") or "").split("|")[0].replace("Z", "+00:00"))
        if t.tzinfo is None:
            t = t.replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - t).total_seconds() < dk * 60
    except Exception:
        return True

# Yalnız olay olunca yazılan dosyalar: sessiz dönemde "gecikti" sayılmaz. bildirim_kayit yalnız mesaj gidince yazılır;
# 08.11.2026 09:07–14:07 sakin günde 257 dk "gecikti" → uyarının kendi mesajı dosyayı yazıp "düzeldi" (yanlış uyarı döngüsü).
# Bildirimler işinin sağlığı ayrıca is_hatalari (2. bölüm) ile izleniyor.
OLAY_DOSYALARI = {"n8n/bildirim_kayit.json"}


def _kapandi(dosya, simdi):
    """arsiv_f2pool_2026-10.json gibi dönemi bitmiş dosya artık yazılmaz; gecikti sayılmaz (1.11.2026 ay dönümü yanlış uyarısı)."""
    if str(dosya) in OLAY_DOSYALARI:
        return True
    import re
    m = re.search(r"(?<!\d)(20\d\d)-(\d\d)(?:-(\d\d))?(?!\d)", str(dosya).rsplit("/", 1)[-1])
    if not m:
        return False
    if m.group(3):
        return (m.group(1), m.group(2), m.group(3)) < (f"{simdi.year}", f"{simdi.month:02d}", f"{simdi.day:02d}")
    return (m.group(1), m.group(2)) < (f"{simdi.year}", f"{simdi.month:02d}")


def _get(yol, sure=20):
    with urllib.request.urlopen(urllib.request.Request(API + yol, headers={"User-Agent": "aesun-pi-bekci"}), timeout=sure) as r:
        return json.loads(r.read())


def _yedek(tur):
    r = urllib.request.Request(REPO.replace("/contents/", "/dispatches"), data=json.dumps({"event_type": tur}).encode(),
                               headers={"Authorization": "Bearer " + TOK, "Accept": "application/vnd.github+json",
                                        "User-Agent": "aesun-pi", "Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(r, timeout=30):
        pass


def calis(simdi=None):
    simdi = simdi or datetime.now(TR)
    try:
        st = json.loads(YEREL.read_text()) if YEREL.exists() else {}
    except Exception:
        st = {}
    if st.get("t") and (simdi - zaman(st["t"])).total_seconds() < ARALIK_DK * 60 - 30:
        return None
    sorun, bilgi = {}, {}

    # 0) çevrimdışı bekçi (pi/cevrimdisi_bekci.py) dakikada bir çalışıyor mu? (kurulduysa)
    try:
        cd = json.loads((AESUN / "cevrimdisi_durum.json").read_text())
        bilgi["cevrimdisi_bekci"] = {"t": cd.get("t"), "cevrimdisi": cd.get("cevrimdisi", False), "havuz": cd.get("havuz_var")}
        if cd.get("t") and (simdi - zaman(cd["t"])).total_seconds() > 600:
            sorun["cevrimdisi_bekci"] = "Çevrimdışı bekçi 10 dk'dır çalışmıyor (internet kesilirse yerel yönetim olmaz)"
    except FileNotFoundError:
        pass
    except Exception as e:
        bilgi["cevrimdisi_bekci"] = f"okunamadı: {str(e)[:60]}"

    # 1) ns1: API + ns1 bekçisi
    try:
        s = _get("saglik")
        bilgi["api"] = s.get("durum")
        if s.get("durum") != "ok":
            sorun["api"] = f"Merkez API sorunlu: eşitleme {s.get('esitleme_sn_once')} sn önce ({str(s.get('hata') or '')[:60]})"
    except Exception as e:
        sorun["api"] = f"Merkez sunucuya ulaşılamıyor: {str(e)[:60]}"
    try:
        b = _get("bekci")
        bilgi["ns1_bekci"] = {k: b.get(k) for k in ("t", "durum", "onarim_24s", "son_onarim")}
        if (b.get("yas_sn") or 0) > 900:
            sorun["ns1_bekci"] = f"Merkez sunucu bekçisi {round(b['yas_sn'] / 60)} dk'dır çalışmıyor"
        elif b.get("durum") == "sorun":
            m = "; ".join(x for x in ((b.get("api") or {}).get("sorun"), (b.get("isler") or {}).get("sorun")) if x)
            if m:
                sorun["ns1_sorun"] = f"Merkez sunucu bekçisi sorun görüyor: {m[:120]}"
            if (b.get("veri") or {}).get("sorun"):
                sorun["veri"] = f"Eksik veri: {b['veri']['sorun'][:160]}"
            for g in [g for g in ((b.get("tarama") or {}).get("geciken") or []) if not _kapandi(g.get("dosya", ""), simdi)][:5]:
                # öğrenen tarama: olağan düzenine göre geciken dosya (dönemi bitmiş aylık/günlük arşivler hariç)
                sorun["gec:" + g["dosya"]] = f"{g['dosya']} {g['yas_dk']} dk'dır güncellenmedi (olağanı ~{g['olagan_dk']:.0f} dk)"
            for u in ((b.get("uclar") or {}).get("kalan") or [])[:5]:          # duman testi: yanıt vermeyen uç
                sorun["uc:" + u["ad"]] = f"{u['ad']} çalışmıyor — {u['neden']}"
        if (b.get("onarim_24s") or 0) >= 3 and _onarim_taze(b):   # eski (2 sa'ten önce bitmiş) onarımlar sorun sayılmaz
            sorun["ns1_onarim"] = f"Merkez sunucu son 24 saatte {b['onarim_24s']} kez kendini onardı — kalıcı bir arıza olabilir"
    except Exception as e:
        if "api" not in sorun:
            sorun["ns1_bekci"] = f"Merkez sunucu bekçi durumu okunamadı: {str(e)[:60]}"

    # 2) işler (GitHub'daki kayıttan — ns1'den bağımsız)
    yedek_son = st.get("yedek", {})
    ogren = st.get("ogren") or {}
    try:
        ih, _ = gh("n8n/is_hatalari.json")
        isler = (ih or {}).get("isler", {})
        for ad, b in isler.items():                      # çalışma aralığını öğren
            son = (b or {}).get("son")
            o = ogren.setdefault(ad, {"aralik": []})
            if son and son != o.get("son"):
                if o.get("son"):
                    d = (zaman(son) - zaman(o["son"])).total_seconds() / 60
                    if 1 <= d <= 1440:
                        o["aralik"] = (o["aralik"] + [round(d)])[-12:]
                o["son"] = son
        for ad, b in isler.items():                      # listede olmayan, düzenli çalışan işler
            if ad in ISLER or not (b or {}).get("son"):
                continue
            ar = sorted(ogren.get(ad, {}).get("aralik") or [])
            dk = round((simdi - zaman(b["son"])).total_seconds() / 60)
            if len(ar) < 4 or dk > EMEKLI_GUN * 1440:
                continue
            sinir = max(45, min(3 * ar[len(ar) // 2], 1440))
            bilgi.setdefault("isler", {})[ad] = dk
            if dk > sinir:
                sorun["is:" + ad] = f"{ad} {dk} dk'dır çalışmadı (öğrenilen olağan aralık ~{ar[len(ar) // 2]} dk)"
        for ad, (sinir, tur) in ISLER.items():
            son = (isler.get(ad) or {}).get("son")
            dk = round((simdi - zaman(son)).total_seconds() / 60) if son else None
            bilgi.setdefault("isler", {})[ad] = dk
            if dk is None or dk > sinir:
                sorun["is:" + ad] = f"{ad} {('hiç' if dk is None else str(dk) + ' dk')}'dır çalışmadı (olağan: {OLAGAN.get(ad, '1 saat')})"
            if dk is not None and dk > 2 * sinir:
                ys = yedek_son.get(tur)
                if not ys or (simdi - zaman(ys)).total_seconds() > 3600:
                    try:
                        _yedek(tur); yedek_son[tur] = simdi.isoformat(timespec="seconds")
                        log("SİSTEM BEKÇİSİ: yedek yol", ad, "→ GitHub")
                    except Exception as e:
                        sorun["yedek:" + ad] = f"{ad} için yedek yol (GitHub) başlatılamadı: {str(e)[:60]}"
    except Exception as e:
        sorun["is_kaydi"] = f"İş kaydı okunamadı: {str(e)[:60]}"

    # 3) PTF tazeliği (24.11.2026): epias_fiyat.yml yalnız GitHub zamanlamasıyla çalışıyor ve bu depoda zamanlama
    # günde 2–4 kez tetikleniyor (23.11'deki 14:20–17:20 turlarının hiçbiri çalışmadı). Yarının PTF'si 14:40'tan sonra,
    # bugününki hiç yoksa aynı işi repository_dispatch (epias_fiyat) ile tetikle — saatte en çok bir kez.
    try:
        ep, _ = gh("n8n/epias_gecmis.json")
        if not isinstance(ep, dict) or not isinstance(ep.get("ptf"), dict):
            # okuma başarısız (ör. 25.11 01:49–07:48 GitHub 401 → ns1 penceresi): PTF'yi "eksik" sayıp saatte bir
            # boşuna EPİAŞ turu tetikleme — o pencerede 6 gereksiz tur, hepsi iş hatası olarak düştü
            raise ValueError("epias_gecmis.json okunamadı")
        ptf = ep["ptf"]
        tam = lambda g: len([x for x in (ptf.get(g) or []) if x is not None]) >= 24
        from datetime import timedelta
        bugun, yarin = simdi.strftime("%Y-%m-%d"), (simdi + timedelta(days=1)).strftime("%Y-%m-%d")
        eksik = bugun if not tam(bugun) else (yarin if (simdi.hour, simdi.minute) >= (14, 40) and not tam(yarin) else None)
        bilgi["ptf_son_gun"] = max(ptf) if ptf else None
        if eksik:
            sorun["ptf"] = f"{eksik} PTF'si henüz epias_gecmis.json'da yok (cihaz yönetimi vekil fiyatla çalışır)"
            ys = yedek_son.get("epias_fiyat")
            if not ys or (simdi - zaman(ys)).total_seconds() > 3600:
                try:
                    _yedek("epias_fiyat"); yedek_son["epias_fiyat"] = simdi.isoformat(timespec="seconds")
                    log("SİSTEM BEKÇİSİ: PTF eksik", eksik, "→ EPİAŞ fiyatları GitHub'da tetiklendi")
                except Exception as e:
                    sorun["yedek:ptf"] = f"EPİAŞ fiyatları tetiklenemedi: {str(e)[:60]}"
    except Exception as e:
        bilgi["ptf_kontrol"] = f"okunamadı: {str(e)[:60]}"

    durum = "sorun" if sorun else "iyi"
    v = {"t": simdi.isoformat(timespec="seconds"), "durum": durum, "sorunlar": sorun, "bilgi": bilgi, "yedek": yedek_son,
         "ogren": {k: o for k, o in ogren.items() if o.get("son") and (simdi - zaman(o["son"])).days <= 30}}
    degisti = (st.get("durum"), sorted(st.get("sorunlar", {}))) != (durum, sorted(sorun))
    if degisti or not st.get("yazildi") or (simdi - zaman(st["yazildi"])).total_seconds() > 1740:   # 10 dk turlarında 30 dk'da bir yaz (1800 sınırı saniye kaymasıyla 40 dk'ya çıkıp şefin 40 dk "sessiz" eşiğini aşıyordu)
        try:
            _, sha = gh(DOSYA)
            gh(DOSYA, v, sha, f"Sistem bekçisi: {durum}" + (f" ({len(sorun)})" if sorun else ""))
            v["yazildi"] = v["t"]
        except Exception as e:
            log("sistem bekçisi yazılamadı:", e)
    else:
        v["yazildi"] = st.get("yazildi")
    YEREL.write_text(json.dumps(v, ensure_ascii=False))
    if sorun:
        log("SİSTEM BEKÇİSİ:", " | ".join(sorun.values()))
    return v
