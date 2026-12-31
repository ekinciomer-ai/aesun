#!/usr/bin/env python3
"""AEMonitoring · Madenci cihaz yönetimi (Pi, crontab: 5 dakikada bir tam hesap, dakikada bir --tetik).

Kural (hiyerarşi, 11 Eki):
  Üretim ≥ filo yükü → tüm filo çalışır. Üretim < filo yükü → eksik şebekeden gelir, fiyat önemli:
    enerji maliyeti > başabaş × 1,25 → yalnız üretimin karşıladığı kadar cihaz (güneş takibi); küçükse tüm filo.
  1) Güneş takibi (fiyat katmanı "uyut" dediğinde): madencilik yükü Sera-2 anlık üretimine eşitlenir.
     Üretimin karşıladığı kadar cihaz çalışır; üretim düşünce fazlası kademeli uyutulur, artınca kademeli
     uyandırılır. Cihaz gücü bilinir (≈ 5,6–5,8 kW); 50 kW sabit eşiği kalktı.
  2) Fiyat katmanı (tüm filo): şebekeden çekilen 1 saatlik enerji maliyeti, başabaşın
     tolerans fazlasından düşükse TÜM cihazlar çalışır (ön ısıtmalı takvim aşağıda), değilse uyur.
       açık kalabilecek = taban((üretim + kapatma toleransı) / cihaz kW)   → fazlası uyutulur
       uyandırılabilecek = taban((son iki okumanın küçüğü − pay) / cihaz kW) → tur başına en çok N cihaz
     Uyutma sırası: hashrate'i en düşük önce. Uyandırma sırası: hashrate'i en yüksek önce (cihazların çoğu
     güç bildirmiyor; verim yerine hashrate ölçü alınır, verim yalnız bilgi olarak durum dosyasına yazılır). Bir cihaz en az X dk çalışmadan
     uyutulmaz, en az Y dk uyumadan uyandırılmaz (zorunlu açık hariç); uyanan cihaz ısınırken "çalışıyor" sayılır.

Zamanlama (gerçek ısınma verisinden öğrenilir — cihaz_ogrenme.py):
  - Hydro cihazlar uyanınca önce suyu ~45 °C'ye ısıtır, sonra hash'e başlar. Su soğuksa ısınma uzar.
  - UYANDIRMA, kârlı saat başlamadan ÖNCE verilir: öncü süre, saat başlarken filo %95'te olacak şekilde
    dakika dakika maliyet/gelir hesabıyla seçilir (ısınma eğrisi + sıralı komut yayılımı) + emniyet payı.
    Emniyet payı, her uyandırmanın gerçekleşen sonucuna göre kendini ayarlar.
  - UYUTMA, zararlı saat başlarken verilir (sıralı yayılımın yarısı kadar önce).
  - KISA DURUŞ kontrolü: zararlı pencere kısa ise ve uyutup yeniden ısıtmanın kaybı (soğuyan su, ön ısıtma
    enerjisi, eksik hash) kazancı aşıyorsa cihazlar uyutulmaz.

Maliyet (cihaz başı, TL/saat) = [(PTF + YEKDEM) × komisyon × (1 + BTV) + dağıtım] / 1000 × cihaz_guc_kw   (KDV hariç; fatura birimleri)
Gelir   (cihaz başı, TL/saat) = hashprice (BTC / TH / gün, F2Pool son N gün) × cihaz_th / 24 × BTC/TL

Ayarlar ve mod: GitHub epias-ptf/cihaz_yonetimi.json
  mod: "izleme" (yalnız hesaplar, komut göndermez) | "otomatik" (antminer_commands.json'a yazar) | "kapali"
Durum, plan ve takvim: epias-ptf/n8n/cihaz_yonetimi_durum.json (panel buradan okur).

Elle:  python3 cihaz_yonetimi.py            (tam hesap)
       python3 cihaz_yonetimi.py --tetik    (yalnız zamanı gelen komutu gönderir; dakikada bir)
       python3 cihaz_yonetimi.py --mod otomatik|izleme|kapali
"""
import argparse, json, math, sys, time, urllib.request, uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ortak import AESUN, TOK, TR, bildirim_tetikle, gh, log, panel_oku, zaman  # noqa: E402
from ortak import _onbellek_oku as onbellek_oku  # noqa: E402
import cihaz_ogrenme as OG  # noqa: E402

YEREL = AESUN / "cihaz_yonetimi_yerel.json"
TAKVIM = AESUN / "cihaz_takvim.json"
ENLEM, BOYLAM = 38.37, 34.03          # Aksaray (güneş doğuş/batış tahmini)
VARSAYILAN = {
    "mod": "izleme",
    "cihaz_sayisi": 29,
    "cihaz_guc_kw": "oto",        # cihaz başı güç (kW); "oto": son antminer arşivindeki tahmini güç ortalaması
    "cihaz_th": "oto",            # cihaz başı hashrate (TH/s); "oto": cihazların son 7 gün çalışırkenki ortalaması
    "komisyon": 1.025,            # tedarikçi PTF + YEKDEM komisyonu (%2,5, Erkim)
    "btv": 0.01,                  # belediye tüketim vergisi (enerji bedeli üzerinden)
    "dagitim_tl_mwh": 1182.457,   # dağıtım bedeli (OG tek terim sanayi); KDV hesaba katılmaz (indirilir)
    "basabas_tolerans": 0.25,     # PTF, başabaş PTF'nin bu oran fazlasına kadar ise yine çalış (8 Eki kararı: %25)
    "uretim_esik_kw": 50,         # (artık karar için kullanılmaz; yalnız gösterim)
    "gunes_takip": True,          # ekonomik katman "uyut" derken üretim kadar cihaz çalıştır (kademeli)
    "gunes_firsat": "fatura",     # güneşle çalışma şartı: gelir > güneşin satış fırsat bedeli (₺/MWh, KDV'siz).
                                  # "fatura": n8n/tarife_birim.json (fatura sistemi: üretim bedeli − sistem kullanım bedeli); sayı: elle
    "gunes_kaynak": "Sera-2",     # madencilik Sera-2 (T2) sayacının arkasında; "toplam" = Sera-1 + Sera-2
    "gunes_pay_kw": 3.0,          # uyandırırken üretimin bu kadar altında kal
    "kapatma_tolerans_kw": 3.0,   # yük üretimi bu kadar aşınca cihaz uyut
    "acma_adim": 3,
    "model_guc_w": {"S21e Hyd": 5300, "S19 XP+ Hyd": 5300, "S19e XP Hyd": 5830},   # cihaz watt bildirmiyorsa sıralama için               # bir turda (5 dk) en çok kaç cihaz uyandırılır
    "en_az_calisma_dk": 20,       # uyanan cihaz en az bu kadar çalışmadan uyutulmaz (açık 2 cihazı aşmadıkça)
    "en_az_uyku_dk": 10,          # uyutulan cihaz en az bu kadar uyumadan uyandırılmaz
    "uyanma_bekleme_dk": 25,      # uyandırılan Hydro cihaz ısınırken bu süre "çalışıyor" sayılır
    "hashprice_gun": 7,           # hashprice için son kaç günün F2Pool geliri
    "komut_arasi_dk": 15,         # aynı komut en erken bu kadar dakika sonra tekrarlanır
    "sirali_gecikme_sn": 10,      # cihazlar arasına konan gecikme (ani yük binmesin)
    "on_isitma": True,            # kârlı saatten önce öğrenilmiş süre kadar erken uyandır
    "kisa_durus_kontrol": True,   # uyutup ısıtmak zararlıysa kısa pencerede uyutma
    "en_fazla_oncu_dk": 60,
    "oncu_politika": "hazir",     # "hazir": saat başında filo %95'te olsun | "ekonomik": dakika bazlı kâr en yüksek
}


def ayar_oku():
    """Ayarları okur. Okuma başarısızsa (ns1 yolunda kopya yok, ağ hatası) yerel önbellekteki son ayarlar
    kullanılır: varsayılanlara düşmek mod'u sessizce "izleme"ye çevirip komutları durduruyordu
    (25.11 07:50: 6 saatlik sunucu penceresinde mod izleme göründü) ve ayar dosyasının üzerine yazma riski vardı.
    Varsayılan yazımı yalnız hiç ayar bulunamadığında (ilk kurulum) yapılır."""
    a, _ = gh("cihaz_yonetimi.json")
    if a is None:
        a = onbellek_oku("cihaz_yonetimi.json")
        if isinstance(a, dict) and a:
            log("cihaz_yonetimi.json okunamadı; yerel önbellekteki ayarlar kullanıldı (mod:", a.get("mod"), ")")
            return {**VARSAYILAN, **a}
        a = dict(VARSAYILAN)
        gh("cihaz_yonetimi.json", a, None, "cihaz yönetimi: varsayılan ayarlar (izleme modu)")
        return a
    return {**VARSAYILAN, **a}


def hashprice(gelir, n):
    gunler = sorted(g for g in gelir if g[:1].isdigit() and gelir[g].get("hash_rate"))[-n:]
    v = [gelir[g]["btc"] / gelir[g]["hash_rate"] for g in gunler if gelir[g]["hash_rate"] > 0]
    return (sum(v) / len(v) if v else None), (gunler[0] if gunler else None), (gunler[-1] if gunler else None)


def cihaz_th_hesapla(a, mad, simdi):
    """Cihaz başı hashrate: ayarda sayı varsa o; "oto" ise F2Pool saatlik arşivinden (son 7 gün, çalıştığı saatler)
    cihaz ortalamalarının medyanı; arşiv yoksa sahadaki çalışan cihazların anlık ortalaması; o da yoksa 300."""
    if isinstance(a.get("cihaz_th"), (int, float)):
        return float(a["cihaz_th"]), "ayar"
    sinir = (simdi - timedelta(days=7)).astimezone(timezone.utc).strftime("%Y-%m-%dT%H")
    toplam = {}
    for ay in sorted({simdi.strftime("%Y-%m"), (simdi - timedelta(days=7)).strftime("%Y-%m")}):
        d, _ = gh(f"arsiv_cihaz_{ay}.json")
        for k, v in (d or {}).items():
            if k.replace(" ", "T")[:13] < sinir:
                continue
            for c, x in (v or {}).items():
                h = float((x or {}).get("h") or 0)
                if h > 0:
                    t = toplam.setdefault(c, [0.0, 0])
                    t[0] += h
                    t[1] += 1
    ort = sorted(t[0] / t[1] for t in toplam.values() if t[1] >= 6)
    if ort:
        return round(ort[len(ort) // 2], 1), f"F2Pool son 7 gün, {len(ort)} cihaz medyanı"
    canli = [float(d.get("hashrate_TH") or 0) for d in (mad or {}).get("devices") or [] if d.get("online") and not d.get("sleeping") and d.get("hashrate_TH")]
    if canli:
        canli.sort()
        return round(canli[len(canli) // 2], 1), f"sahadaki {len(canli)} çalışan cihaz"
    return 300.0, "varsayılan"


def cihaz_guc_hesapla(a, simdi):
    if isinstance(a.get("cihaz_guc_kw"), (int, float)):
        return float(a["cihaz_guc_kw"]), "ayar"
    y, a_ = simdi.year, simdi.month
    for i in range(0, 6):
        ay = f"{y}-{a_:02d}"
        y, a_ = (y, a_ - 1) if a_ > 1 else (y - 1, 12)
        d, _ = gh(f"arsiv_antminer_{ay}.json")
        if d:
            k = sorted(d)[-1]
            c = (d[k] or {}).get("cihazlar") or {}
            v = [float(x.get("guc_tahmini")) for x in c.values() if x.get("guc_tahmini")]
            if v:
                return round(sum(v) / len(v), 2), f"antminer arşivi {k}, {len(v)} cihaz ortalaması"
    return 6.0, "varsayılan"


def birim_maliyet(ptf, yekdem, a):
    """Şebekeden 1 MWh'in KDV hariç bedeli (TL/MWh): fatura formülü."""
    return (ptf + yekdem) * a["komisyon"] * (1 + a["btv"]) + a["dagitim_tl_mwh"]


def basabas_ptf(gelir, yekdem, a):
    """Cihazın saatlik gelirine denk gelen PTF (TL/MWh)."""
    return (gelir / a["cihaz_guc_kw"] * 1000 - a["dagitim_tl_mwh"]) / (a["komisyon"] * (1 + a["btv"])) - yekdem


def gunes_firsat_hesapla(a, simdi):
    """Güneşin karşıladığı 1 MWh'in fırsat bedeli (₺/MWh, KDV'siz): satılsaydı alınacak = üretim bedeli − sistem kullanım bedeli.
    Dağıtım bedeli yok (üretim ve tüketim aynı noktada). Kaynak fatura sistemi (ns1 bekçisi → n8n/tarife_birim.json)."""
    v = a.get("gunes_firsat", "fatura")
    if isinstance(v, (int, float)):
        return float(v), "ayar"
    try:
        t, _ = gh("n8n/tarife_birim.json")
        u = k = None
        for ay in sorted((t or {}).get("aylar") or {}):
            if ay > simdi.strftime("%Y-%m"):
                break
            x = t["aylar"][ay]; u = x.get("uretim_bedeli") or u; k = x.get("skb") or k
        if u and k:
            return round((u - k) * 1000, 3), "fatura sistemi"
    except Exception as e:
        log("tarife okunamadı:", e)
    return 2253.679, "varsayılan"


def karar_ver(uretim, ptf, yekdem, a, hp, btc_try):
    maliyet = birim_maliyet(ptf, yekdem, a) / 1000 * a["cihaz_guc_kw"] if ptf is not None else None
    gelir = hp * a["cihaz_th"] / 24 * btc_try if hp and btc_try else None
    if maliyet is None or gelir is None:
        return None, "PTF ya da gelir verisi yok", maliyet, gelir
    bb = basabas_ptf(gelir, yekdem, a)
    tol = a.get("basabas_tolerans") or 0
    esik = bb * (1 + tol) if bb > 0 else bb
    if ptf > esik:
        return "uyut", f"PTF {ptf:.0f} > eşik {esik:.0f} (başabaş {bb:.0f} +%{tol * 100:.0f}) · maliyet {maliyet:.0f} ₺ / gelir {gelir:.0f} ₺", maliyet, gelir
    return "calis", (f"PTF {ptf:.0f} ≤ eşik {esik:.0f} (başabaş {bb:.0f} +%{tol * 100:.0f})" + (" · zararına ama tolerans içinde" if maliyet > gelir else "")
                     + f" · maliyet {maliyet:.0f} ₺ / gelir {gelir:.0f} ₺"), maliyet, gelir


def gunes_saatleri(gun):
    """Aksaray için doğuş/batış (TR saati, ondalık). Basit NOAA yaklaşımı."""
    n = gun.timetuple().tm_yday
    g = 2 * math.pi / 365 * (n - 1)
    dek = 0.006918 - 0.399912 * math.cos(g) + 0.070257 * math.sin(g) - 0.006758 * math.cos(2 * g) + 0.000907 * math.sin(2 * g)
    eq = 229.18 * (0.000075 + 0.001868 * math.cos(g) - 0.032077 * math.sin(g) - 0.014615 * math.cos(2 * g) - 0.040849 * math.sin(2 * g))
    la = math.radians(ENLEM)
    ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(la) * math.cos(dek)) - math.tan(la) * math.tan(dek)))
    oglen = (720 - 4 * BOYLAM - eq) / 60 + 3
    return oglen - ha / 15, oglen + ha / 15


# ---------------------------------------------------------------- zamanlama
def dakika_fiyat(plan):
    """{saat başı datetime: (maliyet, gelir)} cihaz başı TL/saat."""
    return {p["_t"]: (p["maliyet"], p["gelir"]) for p in plan}


def _deger(fiyat, bas, bit, w, m, su0, yay):
    """[bas, bit) aralığında, w anında uyandırılan cihazın kârı (TL). Uyandırmadan önce 0; sonra tam güç maliyeti,
    gelir ısınma oranıyla. Sıralı komut yayılımı yay dk: ortalama cihaz yay/2 dk geç başlar."""
    top = 0.0
    t = bas
    while t < bit:
        s = t.replace(minute=0, second=0, microsecond=0)
        mal, gel = fiyat.get(s, (None, None))
        if mal is None or gel is None:
            return None
        if t >= w:
            top += (gel * OG.oran(m, su0, (t - w).total_seconds() / 60 - yay / 2) - mal) / 60
        t += timedelta(minutes=1)
    return top


def oncu_sec(fiyat, B, m, su0, yay, en_fazla):
    """B anında başlayan kârlı pencere için en iyi uyandırma öncü süresi (dk) ve beklenen kâr."""
    en, en_L = None, None
    for L in range(0, int(en_fazla) + 1):
        v = _deger(fiyat, B - timedelta(minutes=en_fazla), B + timedelta(minutes=60), B - timedelta(minutes=L), m, su0, yay)
        if v is None:
            break
        if en is None or v > en + 1e-6:
            en, en_L = v, L
    if en_L is None:                       # fiyat yoksa: model süresi kadar
        s = OG.isinma(m, su0, filo=True)
        return int(round(s["t95"] + yay / 2)), None
    return en_L, en


def takvim_kur(plan, m, a, simdi, filo, canli_su):
    """Saatlik kararlardan dakika hassasiyetinde komut takvimi üretir. plan[0] = içinde bulunulan saat."""
    fiyat = dakika_fiyat(plan)
    n = filo["calisan"] + filo["uyuyan"] or a.get("cihaz_sayisi", 29)
    yay = n * (a["sirali_gecikme_sn"] + 2) / 60 if a["sirali_gecikme_sn"] else n * m.get("sn_cihaz", 12) / 60
    yay = max(yay, n * m.get("sn_cihaz", 12) / 60)
    k = [p["karar"] for p in plan]
    notlar = {}
    # 1) kısa duruş: [i, j) uyut penceresi, j'de calis
    if a.get("kisa_durus_kontrol"):
        i = 0
        while i < len(k):
            if k[i] != "uyut":
                i += 1
                continue
            j = i
            while j < len(k) and k[j] == "uyut":
                j += 1
            if j >= len(k) or k[j] != "calis":
                break
            if any(plan[x].get("gunes_cihaz") for x in range(i, j)):
                i = j                                # güneş saatleri: cihazlar üretimle çalışır, kısa duruş hesabı gereksiz
                continue
            B1, B2 = plan[i]["_t"], plan[j]["_t"]
            simdi_uyuyor = i == 0 and filo["uyuyan"] > filo["calisan"]       # filonun çoğu uyuyorsa "uyuyor" say
            if not simdi_uyuyor:
                bas = max(B1, simdi)
                kapali_saat = (B2 - bas).total_seconds() / 3600
                su0, _ = OG.su_tahmin(m, kapali_saat)
                if a.get("oncu_politika") == "ekonomik":
                    L, _ = oncu_sec(fiyat, B2, m, su0, yay, a["en_fazla_oncu_dk"])
                else:
                    L = math.ceil(OG.isinma(m, su0, filo=True)["t95"] + yay)
                w = B2 - timedelta(minutes=min(L + m.get("emniyet_dk", 0), a["en_fazla_oncu_dk"]))
                bit = B2 + timedelta(minutes=60)
                uyut_v = _deger(fiyat, bas, bit, max(w, bas), m, su0, yay)
                calis_v = _deger(fiyat, bas, bit, bas - timedelta(hours=2), m, 99.0, 0)   # zaten sıcak, tam hash
                # plan "uyut" diyor; ancak uyutmak açıkça (cihaz başı 0,5 ₺'den fazla) daha kötüyse çalıştır (eşitlikte uyut)
                if uyut_v is not None and calis_v is not None and uyut_v < calis_v - 0.5:
                    for x in range(i, j):
                        k[x] = "calis"
                        notlar[x] = (f"kısa duruş kârsız: uyutmak {uyut_v:.0f} ₺, çalışmak {calis_v:.0f} ₺ "
                                     f"(cihaz başı; su ~{su0:.0f} °C'ye düşer, {L} dk önce uyandırma gerekir)")
            i = j
    # 2) geçişler
    anahtar = []
    for x in range(1, len(k)):
        if k[x] is None or k[x - 1] is None or k[x] == k[x - 1]:
            continue
        B = plan[x]["_t"]
        # güneş tüm filoyu karşılıyor: geçişte filo durumu değişmez (hepsi zaten çalışıyor/çalışacak) → komut yok
        if (k[x] == "uyut" and (plan[x].get("gunes_cihaz") or 0) >= n) or (k[x] == "calis" and (plan[x - 1].get("gunes_cihaz") or 0) >= n):
            continue
        if k[x] == "uyut" and plan[x].get("gunes_cihaz"):
            # kârlı saatten güneş saatine: toplu uyutma yok, saat başında güneş takibi devralır (fazlası kademeli uyur)
            anahtar.append({"t_komut": B, "eylem": "sleep", "hedef": B, "gunes": True, "oncu_dk": 0,
                            "neden": f"{B:%H}:00 güneş takibine geçiş (~{plan[x]['gunes_cihaz']} cihaz üretimle çalışır)"})
            continue
        if k[x] == "calis" and plan[x - 1].get("gunes_cihaz"):
            # güneş saatinden kârlı saate: cihazlar güneşle zaten çalışıyor/sıcak → ön ısıtma yok, saat başında kalanlar uyanır
            anahtar.append({"t_komut": B, "eylem": "wake", "hedef": B, "gunes": True, "oncu_dk": 0,
                            "neden": f"{B:%H}:00 kârlı saat; önceki saatte ~{plan[x - 1]['gunes_cihaz']} cihaz güneşle çalışıyor, ön ısıtma gerekmez"})
            continue
        if k[x] == "uyut":
            t = B - timedelta(minutes=yay / 2)
            anahtar.append({"t_komut": t, "eylem": "sleep", "hedef": B, "neden": f"{B:%H}:00 zararlı saat", "oncu_dk": round(yay / 2, 1)})
        else:
            # pencere ne kadar uyuyacak? (geriye doğru uyut saatleri)
            y = x - 1
            while y > 0 and k[y - 1] == "uyut":
                y -= 1
            bas_uyku = max(plan[y]["_t"], simdi) if not (y == 0 and filo["uyuyan"] > filo["calisan"]) else None
            canli = canli_su if (y == 0 and canli_su) else None
            kapali_saat = (B - bas_uyku).total_seconds() / 3600 if bas_uyku else None
            su0, su_kaynak = OG.su_tahmin(m, kapali_saat, canli)
            s = OG.isinma(m, su0, filo=True)
            L_eko, _ = oncu_sec(fiyat, B, m, su0, yay, a["en_fazla_oncu_dk"])
            L_hazir = math.ceil(s["t95"] + yay)            # son cihaz da saat başında %95'te
            if not a.get("on_isitma"):
                L = 0
            elif a.get("oncu_politika") == "ekonomik":
                L = L_eko + m.get("emniyet_dk", 0)
            else:
                L = L_hazir + m.get("emniyet_dk", 0)
            L = min(L, a["en_fazla_oncu_dk"])
            # iki politikanın kâr farkı (filo, TL): ön ısıtmanın bedeli
            pen = (B - timedelta(minutes=a["en_fazla_oncu_dk"]), B + timedelta(minutes=60))
            v_sec = _deger(fiyat, *pen, B - timedelta(minutes=L), m, su0, yay)
            v_eko = _deger(fiyat, *pen, B - timedelta(minutes=L_eko), m, su0, yay)
            fark = round((v_eko - v_sec) * n, 1) if v_sec is not None and v_eko is not None else None
            anahtar.append({"t_komut": B - timedelta(minutes=L), "eylem": "wake", "hedef": B, "oncu_dk": round(L, 1),
                            "oncu_hazir_dk": L_hazir, "oncu_ekonomik_dk": L_eko, "politika": a.get("oncu_politika"),
                            "on_isitma_bedeli_tl": fark,
                            "su_tahmin": su0, "su_kaynak": su_kaynak, "t95_tahmin": s["t95"],
                            "neden": f"{B:%H}:00 kârlı saat; su ~{su0:.0f} °C → %95 hash {s['t95']:.0f} dk + yayılım {yay:.0f} dk"
                                     f" + emniyet {m.get('emniyet_dk', 0):.0f} dk"})
    # geçişler sıralı kalsın (bir önceki geçişten önce olamaz)
    for x in range(1, len(anahtar)):
        if anahtar[x]["t_komut"] < anahtar[x - 1]["t_komut"]:
            anahtar[x]["t_komut"] = anahtar[x - 1]["t_komut"]
    # 3) şu an olması gereken durum
    istenen = k[0]
    gecerli = None
    for s_ in anahtar:
        if s_["t_komut"] <= simdi:
            istenen = "uyut" if s_["eylem"] == "sleep" else "calis"
            gecerli = s_
    return k, notlar, anahtar, istenen, gecerli, yay


def gunes_plan_tahmin(plan, fs, a, simdi, uretim_kw, kw_c, filo_n):
    """Üretim filoya yetmeyen saatte eksik kısım şebekeden gelir, o zaman fiyat önemlidir: fiyat katmanı "çalış"
    diyorsa tüm filo çalışır; "uyut" diyorsa yalnız üretimin karşıladığı kadar cihaz çalışır (güneş takibi).
    Beklenen kaynak (Sera-2) üretimi ve karşıladığı cihaz sayısı:
    p["gunes_cihaz"], p["gunes_kw"], p["gunes_kaynak"]. Kaynak: şu anki saat anlık; bugünün geçmiş saatleri gerçekleşen;
    yarının saatleri bugünün aynı saati; yoksa doğuş/batış arası açık gök eğrisi (bugünün öğle tepesine ölçekli)."""
    kay_s = {}
    for s_, kk in (((fs or {}).get("saatlik_bugun") or {}).get(a.get("gunes_kaynak")) or {}).items():
        try:
            kay_s[int(str(s_)[:2])] = float(kk or 0)
        except Exception:
            pass
    tam = {h: v for h, v in kay_s.items() if h < simdi.hour}
    tepe = max([v for h, v in tam.items() if 10 <= h <= 14] or [0]) or a.get("gunes_tepe_kw", 640)
    for i, p in enumerate(plan):
        p["karar_ham"] = p["karar"]
        if p["karar"] != "uyut":
            continue
        t = p["_t"]
        if t.hour in tam:
            P, kay = tam[t.hour], ("gerçekleşen" if t.date() == simdi.date() else "bugünün aynı saati")
        else:
            dog, bat = gunes_saatleri(t)
            x = (t.hour + 0.5 - dog) / max(bat - dog, 1)
            P, kay = (tepe * math.sin(math.pi * x) if 0 < x < 1 else 0.0), "açık gök tahmini"
        if i == 0 and uretim_kw is not None and uretim_kw >= P:
            P, kay = uretim_kw, "anlık"     # saat başında üretim henüz düşük olabilir: tahmin de güneş saati sayılır
        n = min(max(0, math.floor((P - a["gunes_pay_kw"]) / kw_c)), filo_n)
        if n >= 1:
            p.update(gunes_cihaz=n, gunes_kw=round(P), gunes_kaynak=kay, karar="uyut")


def gunes_firsat_plan(plan, fs, a, simdi, uretim_kw, filo_n, firsat):
    """Her saat için beklenen Sera-2 üretimi (p["gunes_beklenen_kw"]) ve fırsat bedeli kuralı (18 Eki):
    güneşin karşıladığı enerji satılabilir (fırsat ₺/MWh), aşan kısım şebekeden (birim_maliyet). Gelir fırsat bedelinin
    altındaysa "çalış" saatinde de tam filonun toplam kârı hesaplanır: kâr = gelir·L − fırsat·min(L, P) − şebeke·max(0, L − P);
    ≤ 0 ise o saat uyutulur (enerji satılır). Gelir fırsatın üstündeyse karar değişmez."""
    kay_s = {}
    for s_, kk in (((fs or {}).get("saatlik_bugun") or {}).get(a.get("gunes_kaynak")) or {}).items():
        try:
            kay_s[int(str(s_)[:2])] = float(kk or 0)
        except Exception:
            pass
    tam = {h: v for h, v in kay_s.items() if h < simdi.hour}
    tepe = max([v for h, v in tam.items() if 10 <= h <= 14] or [0]) or a.get("gunes_tepe_kw", 640)
    kw = a["cihaz_guc_kw"]; L = filo_n * kw
    for i, p in enumerate(plan):
        t = p["_t"]
        if i == 0 and uretim_kw is not None:
            P = uretim_kw
        elif t.hour in tam:
            P = tam[t.hour]
        else:
            dog, bat = gunes_saatleri(t)
            x = (t.hour + 0.5 - dog) / max(bat - dog, 1)
            P = tepe * math.sin(math.pi * x) if 0 < x < 1 else 0.0
        p["gunes_beklenen_kw"] = round(P, 1)
        if p.get("karar") != "calis" or P <= 0.5 or not p.get("gelir") or p.get("ptf") is None:
            continue
        g_mwh = p["gelir"] / kw * 1000
        if g_mwh > firsat:
            continue
        seb = birim_maliyet(p["ptf"], p.get("yekdem") or 0, a)
        kar = g_mwh * L - firsat * min(L, P) - seb * max(0.0, L - P)
        if kar <= 0:
            p["karar"] = "uyut"
            p["not"] = (p.get("not", "") + " · " if p.get("not") else "") + (
                f"güneş satışı daha kârlı: gelir {g_mwh:.0f} ≤ fırsat {firsat:.0f} ₺/MWh (üretim ~{P:.0f} kW)")


def yerel_oku():
    try:
        return json.loads(YEREL.read_text()) if YEREL.exists() else {}
    except Exception:
        return {}


def _guvenli_yaz(yol, metin):
    """Yerel durum dosyasını atomik yazar (geçici dosya + replace). Disk dolu (ENOSPC) vb. hatada
    işi çökertmez: 22.11'de yazım hatası calistir()'ı GitHub durumunu yazmadan düşürüyordu."""
    try:
        yol.parent.mkdir(parents=True, exist_ok=True)
        gec = yol.with_name(yol.name + ".tmp")
        gec.write_text(metin)
        gec.replace(yol)
        return True
    except OSError as e:
        log(f"UYARI: {yol.name} yazılamadı ({e}) — devam ediliyor")
        return False


def _json_oku(yol):
    try:
        return json.loads(yol.read_text()) if yol.exists() else {}
    except Exception:
        return {}


def yerel_yaz(y):
    _guvenli_yaz(YEREL, json.dumps(y, ensure_ascii=False))


def gunes_takip(cihazlar, uretim_kw, fs_ts, kw_c, a, simdi, yerel, detay=None):
    """Ekonomik katman "uyut" derken: madencilik yükünü anlık üretime eşitler.
    Dönüş: {"eylem": "sleep"|"wake"|None, "hedefler": [suffix], "neden", "hedef_kapat", "hedef_ac", "calisan", ...}.
    yerel["cihaz_kom"] (cihaz başı son komut) ve yerel["gunes_okuma"] (son okumalar) güncellenir; kaydetmek çağırana kalır."""
    t = simdi.timestamp()
    kom = yerel.setdefault("cihaz_kom", {})
    # okuma geçmişi: 45 dk'dan eski okumaları temizle, aynı FusionSolar zaman damgası bir kez sayılır
    ok = yerel.setdefault("gunes_okuma", [])
    try:
        ok[:] = [x for x in ok if isinstance(x, list) and len(x) >= 2 and abs((simdi - zaman(x[0])).total_seconds()) <= 2700]
    except Exception:
        pass
    if fs_ts is not None and uretim_kw is not None and (not ok or ok[-1][0] != fs_ts.isoformat()):
        ok.append([fs_ts.isoformat(), round(uretim_kw, 1)])
    del ok[:-4]
    son2 = [x[1] for x in ok[-2:]]
    # TH sıralaması için cihaz başı en yüksek gözlenen hash (çalışırken)
    thm = yerel.setdefault("cihaz_th", {})
    # IP–MAC eşlemesi: modem/DHCP cihazlara topluca yeni IP verince toplayıcının ilk taramaları cihazları "SLEEP"/model "?"
    # gösterir (4 Ara 13:08 elektrik kesintisi: Pi + modem yeniden başladı) ve suffix anahtarlı komut/TH kayıtları başka cihaza düşer → çalışan sayısı yanlış okunur (4 Ara 13:10: 17 cihaz
    # çalışırken 1 okundu, 10+5 cihaz uyandırıldı, 13:20'de 23 × 6,3 = 146 kW / üretim 121 kW; 10:05'te de aynı kayma).
    # Toplu değişimde kayıtlar MAC'e göre taşınır ve 10 dk uyandırma yapılmaz (uyutma serbest: düşük okunan sayı fazla uyutmaz).
    try:
        ip_mac = yerel.setdefault("ip_mac", {})
        yeni_mac = {str(d.get("suffix")): str(d.get("mac")).upper() for d in cihazlar
                    if d.get("suffix") is not None and d.get("mac") and (d.get("online") or d.get("sleeping"))}
        degisen = [s for s, m in yeni_mac.items() if ip_mac.get(s) and ip_mac[s] != m]
        if len(degisen) >= 3:
            for kay in (kom, thm, yerel.setdefault("cihaz_w", {}), yerel.setdefault("cihaz_model", {})):
                m2v = {ip_mac[s]: v for s, v in kay.items() if ip_mac.get(s)}
                kay.clear()
                kay.update({s: m2v[m] for s, m in yeni_mac.items() if m in m2v})
            yerel["ip_mac_degisim"] = {"t": t, "adet": len(degisen)}
        ip_mac.update(yeni_mac)
    except Exception:
        pass
    for d in cihazlar:
        h = d.get("hashrate_TH") or 0
        if d.get("online") and not d.get("sleeping") and h > 0:
            k = str(d.get("suffix"))
            thm[k] = round(max(h, 0.98 * thm.get(k, 0)), 1)

    def son_kom(d):
        return kom.get(str(d.get("suffix"))) or {}

    def dk_once(d):
        return (t - (son_kom(d).get("t") or 0)) / 60

    calisan, uyuyan = [], []
    for d in cihazlar:
        if d.get("suffix") is None or not (d.get("online") or d.get("sleeping")):
            continue
        sk = son_kom(d)
        hash_var = d.get("online") and not d.get("sleeping") and ((d.get("hashrate_TH") or 0) > 0 or d.get("actual_worker"))
        if sk.get("eylem") == "wake" and dk_once(d) < a["uyanma_bekleme_dk"]:
            calisan.append(d)                     # ısınıyor: uyku görünse de yük çekiyor
        elif sk.get("eylem") == "sleep" and dk_once(d) < 8:
            uyuyan.append(d)                      # uyku komutu yolda
        elif hash_var:
            calisan.append(d)
        elif d.get("sleeping"):
            uyuyan.append(d)
    C = len(calisan)
    sonuc = {"uretim_kw": uretim_kw, "kw_cihaz": kw_c, "calisan": C, "uyuyan": len(uyuyan), "okumalar": ok[-3:],
             "eylem": None, "hedefler": [], "neden": ""}
    if uretim_kw is None or not kw_c:
        sonuc["neden"] = "üretim verisi yok/eski: değişiklik yapılmaz"
        return sonuc
    dusen = len(ok) >= 2 and ok[-1][1] < ok[-2][1] - 1.0          # üretim düşüyor (akşam / bulut girişi)
    # akşam düşüşünde FusionSolar ~10 dk geriden gelir: bir sonraki okumanın yarısı kadar ileriye bak.
    # Yalnız öğleden sonra ve düşüş en az iki okumadır sürüyorsa; tahmin anlık üretimin %80'inin altına inmez.
    # (12 Eki 09:30: 207 → 490 (anlık sıçrama) → 200 kW okumalarında ileri tahmin 55 kW çıktı, 28 cihazın 19'u gereksiz uyutuldu.)
    surekli_dusus = len(ok) >= 3 and ok[-2][1] < ok[-3][1] - 1.0
    if dusen and surekli_dusus and simdi.hour >= 13:
        p_kapat = max(0.8 * uretim_kw, uretim_kw + 0.5 * (ok[-1][1] - ok[-2][1]))
    else:
        p_kapat = uretim_kw + a["kapatma_tolerans_kw"]
    hk = max(0, math.floor(p_kapat / kw_c))
    ha = max(0, math.floor((min(son2) - a["gunes_pay_kw"]) / kw_c)) if len(son2) >= 2 else min(hk, C)
    # Açma hedefi kapatma hedefini aşamaz: düşüşte kapatma ileri tahminle (hk), açma son iki okumayla (ha) hesaplanıyor;
    # ha > hk iken aynı okumalarla 5 dk'da bir uyandır/uyut döngüsü oluşuyordu (13 Eki 16:05–17:00: hk 8, ha 10 → 2 cihaz aç/kapa ×4).
    ha = min(ha, hk)
    sonuc.update({"hedef_kapat": hk, "hedef_ac": ha})
    # Verim = TH / kW. Güç: cihazın bildirdiği watt (son ölçüm saklanır), yoksa model gücü, yoksa ortalama cihaz gücü.
    wm = yerel.setdefault("cihaz_w", {})
    md = yerel.setdefault("cihaz_model", {})
    for c in ((detay or {}).get("cihaz") or {}).values():
        try:
            if c.get("ip") and c.get("model"):
                md[str(int(str(c["ip"]).rsplit(".", 1)[-1]))] = c["model"]
        except Exception:
            pass
        w = (c.get("diger") or {}).get("watt") or c.get("watt")
        try:
            if w and 1000 < float(w) < 10000 and c.get("ip"):
                wm[str(int(str(c["ip"]).rsplit(".", 1)[-1]))] = round(float(w))
        except Exception:
            pass
    mg = a.get("model_guc_w") or {}
    th = lambda d: thm.get(str(d.get("suffix")), d.get("hashrate_TH") or 0)
    kw_d = lambda d: (wm.get(str(d.get("suffix"))) or mg.get(md.get(str(d.get("suffix"))) or d.get("model")) or kw_c * 1000) / 1000
    verim = lambda d: (round(th(d) / kw_d(d), 2), th(d))       # eşitlikte düşük hash'li önce uyur
    sonuc["verim"] = {str(d.get("suffix")): round(th(d) / kw_d(d), 1) for d in calisan + uyuyan if kw_d(d)}
    if C > hk:
        fazla = C - hk
        # kısa bulut: 1–2 cihazlık açık ilk okumada beklenir, ikinci okumada da sürüyorsa uyutulur
        onceki_acik = len(ok) >= 2 and math.floor((ok[-2][1] + a["kapatma_tolerans_kw"]) / kw_c) < C
        if fazla <= 1 and not onceki_acik and not dusen:
            sonuc["neden"] = "yük üretimi 1 cihaz kadar aşıyor (üretim düşmüyor); bir sonraki okumada sürerse uyutulacak"
            return sonuc
        uygun = sorted([d for d in calisan if dk_once(d) >= a["en_az_calisma_dk"] or son_kom(d).get("eylem") != "wake"], key=th)
        yeni = sorted([d for d in calisan if d not in uygun], key=th)
        sec = (uygun + (yeni if fazla > 2 else []))[:fazla]
        if sec:
            sonuc.update({"eylem": "sleep", "hedefler": sorted(d["suffix"] for d in sec),
                          "neden": f"güneş takibi: {a['gunes_kaynak']} {uretim_kw:.0f} kW"
                                    + (f" (düşüşte ileri tahmin {p_kapat:.0f} kW)" if p_kapat < uretim_kw else "")
                                    + f", {C} cihaz × {kw_c:.2f} kW = {C * kw_c:.0f} kW → {len(sec)} cihaz uyut"})
        else:
            sonuc["neden"] = "fazla cihazlar en az çalışma süresini doldurmadı, bekleniyor"
        return sonuc
    imd = yerel.get("ip_mac_degisim") or {}
    if C < ha and uyuyan and t - (imd.get("t") or 0) < 600:
        sonuc["neden"] = f"toplayıcıda IP–MAC eşlemesi değişti ({imd.get('adet')} cihaz): sayım oturana dek 10 dk uyandırma yapılmaz"
        return sonuc
    if C < ha and uyuyan:
        n = min(ha - C, a["acma_adim"] if ha - C < 10 else 2 * a["acma_adim"])   # büyük açıkta (≥10 cihaz) iki kat hızlı aç
        uygun = sorted([d for d in uyuyan if not (son_kom(d).get("eylem") == "sleep" and dk_once(d) < a["en_az_uyku_dk"])], key=th, reverse=True)
        sec = uygun[:n]
        if sec:
            sonuc.update({"eylem": "wake", "hedefler": sorted(d["suffix"] for d in sec),
                          "neden": f"güneş takibi: {a['gunes_kaynak']} {min(son2):.0f} kW (son iki okuma), {C} cihaz çalışıyor, {ha} cihaza yetiyor → {len(sec)} cihaz uyandır"})
        else:
            sonuc["neden"] = "uyandırılacak cihazlar en az uyku süresini doldurmadı"
        return sonuc
    sonuc["neden"] = f"yük üretimle dengede ({C} cihaz, {C * kw_c:.0f} kW / üretim {uretim_kw:.0f} kW)"
    return sonuc


def _yerel_panel_oku():
    """İnternet yokken ya da uzak veri bayatken yerel antminer_panel (127.0.0.1:5000) durumunu okur."""
    try:
        with urllib.request.urlopen("http://127.0.0.1:5000/api/status", timeout=5) as r:
            d = json.loads(r.read().decode())
        if isinstance(d, dict) and d.get("devices") is not None:
            return {"timestamp": d.get("last_scan") or datetime.now(TR).isoformat(timespec="seconds"),
                    "summary": d.get("summary") or {}, "devices": d.get("devices") or []}
    except Exception:
        pass
    return None


def _yerel_komut_uygula(eylem, hedefler, gecikme_sn=0):
    """İnternet kesikken komutu doğrudan yerel antminer_panel API'sine (127.0.0.1:5000) uygular."""
    if eylem not in ("sleep", "wake"):
        return
    if hedefler == "all":
        p = _yerel_panel_oku()
        hedefler = sorted(int(d["suffix"]) for d in (p or {}).get("devices") or []
                          if d.get("suffix") is not None and (d.get("online") or d.get("sleeping")))
    hedef_liste = [int(x) for x in (hedefler or []) if str(x).isdigit()]
    basarili = 0
    for i, sfx in enumerate(hedef_liste):
        if i > 0 and gecikme_sn > 0:
            time.sleep(min(gecikme_sn, 5))
        try:
            req = urllib.request.Request(f"http://127.0.0.1:5000/api/device/{sfx}/{eylem}", data=b"{}",
                                         headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req, timeout=12):
                basarili += 1
        except Exception as e:
            log(f"yerel komut hatası (.{sfx} {eylem}):", str(e)[:80])
    log(f"YEREL KOMUT ({eylem}): {basarili}/{len(hedef_liste)} cihaza doğrudan LAN üzerinden uygulandı")


def komut_gonder(eylem, a, neden, hedefler="all"):
    if (AESUN / "cevrimdisi").exists():          # internet yok: çevrimdışı bekçi yerel ağdan yönetiyor; GitHub kuyruğuna
        # yazılan komut internet gelince geç uygulanmasın. İşaret bayatsa (bekçi durumu "çevrimiçi" diyor) kaldırılır ve
        # komut gönderilir (10 Ara 15:42–20:00: bayat işaret yüzünden "uyut" komutları sessizce atlandı).
        try:
            cd = json.loads((AESUN / "cevrimdisi_durum.json").read_text())
            bayat = cd.get("cevrimdisi") is False and (datetime.now(TR) - zaman(cd.get("t"))) < timedelta(minutes=5)
        except Exception:
            bayat = False
        if bayat:
            (AESUN / "cevrimdisi").unlink(missing_ok=True)
            log("bayat çevrimdışı işareti kaldırıldı; komut gönderiliyor", eylem)
        else:
            log("KOMUT ATLANDI (çevrimdışı)", eylem, "-", neden)
            return None
    kom, sha = gh("antminer_commands.json")
    kom = kom or {"commands": []}
    cmd = {"id": str(uuid.uuid4())[:8], "action": eylem, "targets": hedefler, "delay_sec": a["sirali_gecikme_sn"],
           "sort_by": None, "issued_at": datetime.now().isoformat(), "issued_by": "otomatik (cihaz yönetimi)"}
    kom["commands"] = (kom.get("commands") or [])[-49:] + [cmd]
    kom["updated_at"] = cmd["issued_at"]
    sonuc = gh("antminer_commands.json", kom, sha, f"otomatik {eylem}: {neden}")
    if ((sonuc or {}).get("content") or {}).get("sha") == "onbellek":
        _yerel_komut_uygula(eylem, hedefler, a.get("sirali_gecikme_sn", 0))
    return cmd["id"]


def tk_oku():
    return _json_oku(TAKVIM)


def tk_yaz(tk):
    _guvenli_yaz(TAKVIM, json.dumps(tk, ensure_ascii=False, default=str))


def tekrar_mi(eylem, a):
    yerel = _json_oku(YEREL)
    son = yerel.get("son_komut") or {}
    return son.get("action") == eylem and (time.time() - son.get("t", 0)) < a["komut_arasi_dk"] * 60


def son_komut_kaydet(eylem, cid):
    yerel = _json_oku(YEREL)
    yerel["son_komut"] = {"action": eylem, "t": time.time(), "id": cid}
    _guvenli_yaz(YEREL, json.dumps(yerel))


def tetik():
    """Dakikada bir: takvimde zamanı gelmiş ve henüz gönderilmemiş geçiş varsa gönderir (yalnız otomatik modda)."""
    simdi = datetime.now(TR)
    if simdi.minute % 5 == 0:
        return                                   # tam çalıştırmanın dakikası: kilidi ona bırak (cron yarışı)
    tk = tk_oku()
    if tk.get("mod") != "otomatik" or not tk.get("filo_taze"):
        return
    if simdi - zaman(tk.get("olusturuldu", "2000-01-01T00:00:00+03:00")) > timedelta(minutes=20):
        return                                   # takvim eski: tam hesap çalışmıyor demek, kör komut verme
    gonderilen = {g["anahtar"] for g in tk.get("gonderilen") or []}
    for s in tk.get("anahtarlar") or []:
        t = zaman(s["t_komut"])
        anahtar = f"{s['eylem']}|{s['hedef']}"
        if anahtar in gonderilen or not (t <= simdi < t + timedelta(minutes=10)):
            continue
        if s["eylem"] == "sleep" and (tk.get("gunes_hedef") or 0) > 0:
            continue                             # güneş birkaç cihazı karşılıyor: toplu uyutma yok, tam hesap kademeli uyutur
        if tekrar_mi(s["eylem"], {"komut_arasi_dk": tk.get("komut_arasi_dk", 15)}):
            continue
        cid = komut_gonder(s["eylem"], tk["ayar_ozet"], s["neden"])
        son_komut_kaydet(s["eylem"], cid)
        tk.setdefault("gonderilen", []).append({"anahtar": anahtar, "eylem": s["eylem"], "hedef": s["hedef"],
                                               "t_komut": simdi.isoformat(timespec="seconds"), "id": cid, "kim": "tetik"})
        tk["gonderilen"] = tk["gonderilen"][-100:]
        tk_yaz(tk)
        log("TETİK", s["eylem"], "→", s["hedef"], "-", s["neden"])


def calistir():
    if not TOK:
        sys.exit("GITHUB_TOKEN yok (~/.aesun/osos.env)")
    a = ayar_oku()
    simdi = datetime.now(TR)
    if a["mod"] == "kapali":
        tk = tk_oku()
        tk["mod"] = "kapali"
        tk_yaz(tk)
        log("mod kapalı, çıkılıyor")
        return
    ep, _ = gh("n8n/epias_gecmis.json")
    fs, _ = gh("n8n/fusionsolar_son.json")
    try:   # Pi üzerindeki FusionSolar toplayıcısının yerel latest.json dosyası uzak kopyadan yeniyse onu kullan
        fs_yerel_yol = Path.home() / "aesun/toplayicilar/fusionsolar/data/latest.json"
        if fs_yerel_yol.exists():
            fs_y = json.loads(fs_yerel_yol.read_text())
            if fs_y.get("guncelleme") and (not fs or str(fs_y["guncelleme"]) > str(fs.get("guncelleme") or "")):
                fs = {**(fs or {}), **fs_y}
    except Exception:
        pass
    gelir, _ = gh("arsiv_f2pool_gelir.json")
    fiyat, _ = gh("arsiv_btc_fiyat.json")
    mad, _ = panel_oku()   # önce Pi'deki toplayıcı (internet harcamaz), olmazsa GitHub
    try:   # Uzak antminer_panel.json 2 dk'dan eskiyse ya da internet kesikse doğrudan yerel 127.0.0.1:5000'den oku
        if not mad or (simdi - zaman((mad or {}).get("timestamp", "2000-01-01T00:00:00+03:00"))) > timedelta(minutes=2):
            yerel_mad = _yerel_panel_oku()
            if yerel_mad and yerel_mad.get("devices"):
                mad = {**(mad or {}), **yerel_mad}
    except Exception:
        pass
    fw_haric = None
    try:                                                 # firmware yükseltmesindeki cihaz yönetim dışı (firmware.py durumu)
        fp = json.loads((AESUN / "firmware_pilot.json").read_text()) if (AESUN / "firmware_pilot.json").exists() else {}
        c_ = fp.get("cihaz") or {}
        hr = None if fp.get("durdu") or c_.get("asama") in (None, "bekliyor", "bitti") else c_.get("suffix")
        fw_haric = hr
        if hr and mad:
            mad = {**mad, "devices": [d for d in mad.get("devices") or [] if d.get("suffix") != hr]}
    except Exception as e:
        log("firmware hariç okunamadı:", e)
    og, _ = gh(OG.DOSYA)
    m = {**OG.VARSAYILAN_MODEL, **((og or {}).get("model") or {})}
    th, th_kaynak = cihaz_th_hesapla(a, mad, simdi)
    kw, kw_kaynak = cihaz_guc_hesapla(a, simdi)
    a = {**a, "cihaz_th": th, "cihaz_th_kaynak": th_kaynak, "cihaz_guc_kw": kw, "cihaz_guc_kaynak": kw_kaynak}

    def ptf_al(t):
        ptf_harita = (ep or {}).get("ptf") or {}
        g = ptf_harita.get(t.strftime("%Y-%m-%d")) or []
        if not g and t.date() <= simdi.date() and ptf_harita:
            tam = [k for k, v in ptf_harita.items() if isinstance(v, list) and len(v) >= 24]
            if tam:
                g = ptf_harita.get(max(tam)) or []
        return g[t.hour] if len(g) > t.hour and g[t.hour] is not None else None

    def yekdem_al(t):
        # Ay başında yeni ayın YEKDEM öngörüsü henüz yayımlanmamışsa (31.12: 2027-01 yok) değer None → 0 sayılıyor,
        # maliyet ≈400 ₺/MWh eksik, eşik o kadar yüksek çıkıyordu. Bu durumda bilinen en son ayın değeri kullanılır.
        yk = (ep or {}).get("yekdem") or {}
        ay = t.strftime("%Y-%m")
        for k in [ay] + sorted((k for k in yk if k < ay), reverse=True):
            y = yk.get(k) or {}
            v = y.get("gercek") if y.get("gercek") is not None else y.get("ongoru")
            if v is not None:
                return v
        return None

    fg = (fiyat or {}).get("gun", {})
    son_fg = max((g for g in fg if fg[g].get("try")), default=None)
    btc_try = fg[son_fg]["try"] if son_fg else None
    hp, hp_bas, hp_son = hashprice(gelir or {}, a["hashprice_gun"])
    # Güneş üretimi: FusionSolar anlık güç (en çok 30 dk eski)
    uretim_kw, fs_taze, fs_ts, toplam_kw = None, False, None, None
    if fs:
        try:
            ts = fs_ts = zaman(fs.get("guncelleme"))
            fs_taze = (simdi - ts) < timedelta(minutes=30)
            tes = (fs.get("tesisler") or {}).values()
            toplam_kw = sum(float(t.get("anlik_guc_kw") or 0) for t in tes)
            kay = [t for t in tes if t.get("kisa") == a.get("gunes_kaynak")]
            uretim_kw = toplam_kw if a.get("gunes_kaynak") == "toplam" or not kay else float(kay[0].get("anlik_guc_kw") or 0)
            # Kaynak santral "disconnected" iken FusionSolar anlık gücü 0 yazar; bu gerçek üretim değildir (10 Ara 11:11 ve
            # 14:20: Sera-2 bağlantısı koptu, 0 kW okunup gün ortasında 28 cihaz uyutuldu). Okuma eski sayılır (değişiklik yok).
            kopuk = [t for t in (tes if a.get("gunes_kaynak") == "toplam" or not kay else kay) if t.get("durum") == "disconnected"]
            if kopuk:
                log("FusionSolar: " + ", ".join(str(t.get("kisa")) for t in kopuk) + " bağlantısız — anlık güç kullanılmıyor")
                fs_taze = False
        except Exception:
            pass
    uretim = (uretim_kw or 0) > 0.5 if fs_taze else None
    ptf, yekdem = ptf_al(simdi), yekdem_al(simdi)
    karar, neden, maliyet, gel = karar_ver(False, ptf, yekdem or 0, a, hp, btc_try)
    # Güneşle çalışma şartı (18 Eki kararı): güneşin karşıladığı enerji satılabilir; madencilik geliri bu fırsat bedelini
    # geçmiyorsa güneş takibi devre dışı (cihazlar uyur, enerji satılır).
    firsat, firsat_kay = gunes_firsat_hesapla(a, simdi)
    gelir_mwh = gel / a["cihaz_guc_kw"] * 1000 if gel and a.get("cihaz_guc_kw") else None
    gunes_kosul = gelir_mwh is None or gelir_mwh > firsat      # gelir bilinmiyorsa eski davranış (güneşle çalış)
    gunes_aktif = bool(a.get("gunes_takip")) and gunes_kosul
    if a.get("gunes_takip") and not gunes_kosul:
        log(f"güneş takibi kapalı: gelir {gelir_mwh or 0:.0f} ₺/MWh ≤ satış fırsat bedeli {firsat:.0f} ₺/MWh ({firsat_kay})")
    # Mevcut cihaz durumu
    cihazlar = (mad or {}).get("devices") or []
    ulasilan = [d for d in cihazlar if d.get("online") or d.get("sleeping")]
    # çalışan: açık, uykuda değil ve hash veriyor ya da havuza bağlı (ısınan). Açılışta takılı kalan, worker'ı ve hash'i
    # olmayan cihazlar (7 Eki .101/.105/.115) sayılmaz; yoksa filo uyurken "çalışıyor" sanılıp herkes uyandırılıyordu.
    calisan = sum(1 for d in cihazlar if d.get("online") and not d.get("sleeping") and ((d.get("hashrate_TH") or 0) > 0 or d.get("actual_worker")))
    uyuyan = sum(1 for d in cihazlar if d.get("sleeping"))
    canli_su = [d.get("temp_water") for d in cihazlar if d.get("sleeping") and d.get("temp_water")]
    canli_su = round(sum(canli_su) / len(canli_su), 1) if canli_su else None
    try:
        mad_taze = (simdi - zaman((mad or {}).get("timestamp", ""))) < timedelta(minutes=15)
    except Exception:
        mad_taze = False
    filo = {"calisan": calisan, "uyuyan": uyuyan}
    # Saatlik plan: bu saattan yarının sonuna kadar (en az 30 saat; güneş: bugünün gerçekleşen profili, ileri saatler için doğuş/batış)
    saatlik = {}
    for v in ((fs or {}).get("saatlik_bugun") or {}).values():
        for s_, kk in (v or {}).items():
            try:
                saatlik[int(str(s_)[:2])] = saatlik.get(int(str(s_)[:2]), 0) + float(kk or 0)
            except Exception:
                pass
    plan = []
    for i in range(max(30, 48 - simdi.hour)):
        t = (simdi + timedelta(hours=i)).replace(minute=0, second=0, microsecond=0)
        p, y = ptf_al(t), yekdem_al(t)
        if i == 0 and uretim is not None:
            gunes, gk = uretim, "anlık"
        elif t.date() == simdi.date() and t.hour < simdi.hour and t.hour in saatlik:
            gunes, gk = saatlik[t.hour] > a["uretim_esik_kw"], "gerçekleşen"
        else:
            dog, bat = gunes_saatleri(t)
            gunes, gk = (dog + 1.0) <= t.hour and (t.hour + 1) <= (bat - 1.0), "doğuş/batış"
        kk, n, mm, g = karar_ver(gunes, p, y or 0, a, hp, btc_try)
        plan.append({"_t": t, "t": t.strftime("%Y-%m-%d %H:00"), "ptf": p, "yekdem": y, "gunes_tahmini": gunes,
                     "gunes_kaynak": gk, "maliyet": mm, "gelir": g, "karar": kk})
    # Karar kilidi (histerezis): yaklaşan saatin kararı bir kez verilince, maliyet ile gelir birbirine çok yakınken
    # BTC fiyatı / hashprice oynaması yüzünden ileri geri dönmez. (13 Eki 00:30: 01:00 için ön ısıtma başladı, PTF 2.695 ile
    # eşik 2.698 neredeyse eşitti; eşik oynayınca karar döndü ve 00:40'ta 29 cihaz geri uyutuldu.)
    #  - kilit, saat başlangıcına 3 saatten az kala o anki kararla kurulur;
    #  - kilitli karar ancak maliyet/gelir farkı bant dışına çıkarsa değişir (%5; o saat için uyandırma komutu gittiyse %10);
    #  - her gerçek değişiklik gerekçesiyle "karar_degisim" olarak kayda geçer.
    tk0 = tk_oku()
    kilit = {k_: v for k_, v in (tk0.get("kilit") or {}).items() if k_ >= simdi.replace(minute=0, second=0, microsecond=0).isoformat(timespec="seconds")}
    uyanan = {g["hedef"] for g in (tk0.get("gonderilen") or []) if g.get("eylem") == "wake" and g.get("kim") != "güneş"}
    karar_degisim = []
    BANT, BANT_UYANIK = a.get("karar_bandi", 0.05), a.get("karar_bandi_uyandirildi", 0.10)
    for p_ in plan:
        if p_["_t"] - simdi > timedelta(hours=3) or p_.get("maliyet") is None or not p_.get("gelir"):
            continue
        an = p_["_t"].isoformat(timespec="seconds")
        # Fark, karar sınırına (PTF = eşik = başabaş × (1 + tolerans)) göre ölçülür: >0 uyut tarafı, <0 çalış tarafı.
        # (Önce maliyet/gelir − 1 idi; tolerans %25 iken sınır ≈ +%14'e düşüyor, bant 0 etrafında kaldığı için
        #  çalış → uyut dönüşü hiç tutulmuyor, uyut → çalış dönüşü ise PTF başabaşın %5 altına inmedikçe engelleniyordu.)
        bb_ = basabas_ptf(p_["gelir"], p_.get("yekdem") or 0, a)
        es_ = bb_ * (1 + (a.get("basabas_tolerans") or 0)) if bb_ > 0 else bb_
        m_es = birim_maliyet(es_, p_.get("yekdem") or 0, a) / 1000 * a["cihaz_guc_kw"]
        oran = p_["maliyet"] / (m_es if m_es > 0 else p_["gelir"]) - 1
        k_ = kilit.get(an)
        if not k_:
            kilit[an] = {"karar": p_["karar"], "t": simdi.isoformat(timespec="seconds"), "oran": round(oran, 4), "ptf": p_["ptf"]}
            continue
        if k_["karar"] == p_["karar"]:
            continue
        bant = BANT_UYANIK if an in uyanan else BANT
        guclu = (p_["karar"] == "uyut" and oran > bant) or (p_["karar"] == "calis" and oran < -bant)
        if guclu:
            karar_degisim.append({"t": simdi.strftime("%Y-%m-%d %H:%M"), "saat": p_["t"][11:16], "eski": k_["karar"], "yeni": p_["karar"],
                                  "neden": f"{p_['t'][11:16]} kararı {k_['karar']} → {p_['karar']}: maliyet {p_['maliyet']:.1f} ₺, gelir {p_['gelir']:.1f} ₺ "
                                           f"(eşiğe göre fark %{oran * 100:+.1f}, bant ±%{bant * 100:.0f}); PTF {p_['ptf']:.0f}, BTC " + f"{btc_try or 0:,.0f}".replace(",", ".") + " ₺"})
            kilit[an] = {"karar": p_["karar"], "t": simdi.isoformat(timespec="seconds"), "oran": round(oran, 4), "ptf": p_["ptf"]}
        else:
            p_["not"] = (f"karar kilitli ({k_['karar']}): eşiğe göre fark %{oran * 100:+.1f}, ±%{bant * 100:.0f} bandı içinde; "
                         f"BTC/hashprice oynaması kararı değiştirmez")
            p_["karar"] = k_["karar"]
            p_["kilitli"] = True
    if plan and plan[0].get("kilitli") and plan[0]["karar"] != karar:
        karar = plan[0]["karar"]
        neden = plan[0]["not"]
    # Cihaz başı güç: Pi'nin ölçtüğü madencilik yükü / çalışan cihaz
    kw_c = a["cihaz_guc_kw"]
    sh, _ = gh("n8n/saha_saatlik.json")
    try:
        son_s = (sh or {}).get("saat", {})[sorted((sh or {}).get("saat", {}))[-1]]
        if son_s.get("kw") and (son_s.get("calisan") or 0) >= 5:
            kw_c = round(max(kw_c, son_s["kw"] / son_s["calisan"]), 2)
    except Exception:
        pass
    # Güneş tahmini (ekonomik "uyut" saatleri): beklenen kaynak üretimi kaç cihaza yeter. Takvim bunu bilir:
    # güneşle çalışan saatten kârlı saate geçişte ön ısıtma/toplu uyandırma gerekmez; kârlı saatten güneş saatine
    # geçişte toplu uyutma yerine güneş takibi devralır.
    gunes_firsat_plan(plan, fs, a, simdi, uretim_kw if fs_taze else None, len(ulasilan) or a.get("cihaz_sayisi", 29), firsat)
    if gunes_aktif:
        gunes_plan_tahmin(plan, fs, a, simdi, uretim_kw if fs_taze else None, kw_c, len(ulasilan) or a.get("cihaz_sayisi", 29))
    # Takvim (öğrenilmiş ısınma ile)
    k2, notlar, anahtar, istenen, gecerli, yay = takvim_kur(plan, m, a, simdi, filo, canli_su)
    # Güneş takibi: ekonomik katman "uyut" derken üretimin karşıladığı kadar cihaz çalışır (kademeli).
    yerel = yerel_oku()
    gt = None
    if gunes_aktif and istenen == "uyut" and mad_taze and ulasilan:
        detay, _ = gh("n8n/cihaz_detay.json")           # cihaz başı watt (bildiren cihazlar)
        gt_kw = uretim_kw if fs_taze else None
        gt_ts = fs_ts if fs_taze else None
        if not fs_taze:
            # İnternet/FusionSolar kesintisinde yedek güneş takibi:
            # 1) Gün batımı / gece (batışa ≤45 dk veya doğuştan <1 sa): üretim 0 kabul edilir ki pahalı saatte cihazlar şebekeden çalışmasın
            # 2) Gündüz ana üretim penceresi (doğuş+1.25 .. batış-1.25, kesinti >40 dk): planlanan saatlik güneş tahmininin %75'i kullanılır
            dog_b, bat_b = gunes_saatleri(simdi.date())
            saat_ond = simdi.hour + simdi.minute / 60.0
            damga_5dk = simdi.replace(minute=(simdi.minute // 5) * 5, second=0, microsecond=0)
            if saat_ond >= bat_b - 0.75 or saat_ond < dog_b + 1.0:
                gt_kw, gt_ts = 0.0, damga_5dk
            elif dog_b + 1.25 <= saat_ond <= bat_b - 1.25 and (fs_ts is None or (simdi - fs_ts) > timedelta(minutes=40)):
                # Tahmin yalnız bugünün ölçülmüş üretimine dayanıyorsa kullanılır. Ölçülmemiş açık gök eğrisi (varsayılan
                # tepe 640 kW) ya da planda güneş tahmini yoksa tam filo varsayımı bulutlu günde filoyu şebekeden çalıştırır
                # (3 Ara 10:15–10:30: Pi yeniden başladı, FusionSolar 93 dk eski → 502×0,75 = 376 kW kabul edildi,
                # 23 cihaz uyandırıldı; gerçek üretim 5 kW). Güvenli yön: tahmin yoksa değişiklik yapılmaz.
                p0 = plan[0] if plan else {}
                kay_s = (((fs or {}).get("saatlik_bugun") or {}).get(a.get("gunes_kaynak")) or {})
                olculen_tepe = False
                for s_, kk in kay_s.items():
                    try:
                        if 10 <= int(str(s_)[:2]) <= 14 and int(str(s_)[:2]) < simdi.hour and float(kk or 0) > 0:
                            olculen_tepe = True
                    except Exception:
                        pass
                tahmin_kw = p0.get("gunes_kw")
                if tahmin_kw and (p0.get("gunes_kaynak") != "açık gök tahmini" or olculen_tepe):
                    gt_kw, gt_ts = round(float(tahmin_kw) * 0.75, 1), damga_5dk
        gt = gunes_takip(cihazlar, gt_kw, gt_ts, kw_c, a, simdi, yerel, detay)
        if gt and gt.get("eylem") == "sleep" and not (uretim_kw or 0) >= 1:
            # Üretim yokken uyutmanın asıl nedeni ekonomik karardır; kayıtta "güneş takibi" diye görünmesin
            # Saat sonuna doğru takvim bir sonraki saatin "uyut" kararını önden uygular (16 Eki 05:55: kayıt
            # "saat 05:00 zararlı, PTF 2440" diyordu, oysa 05:00 tolerans içinde "çalış"tı; karar 06:00 içindi).
            p0 = plan[0] if plan else {}
            if p0.get("karar") != "uyut" and len(plan) > 1 and plan[1].get("karar") == "uyut":
                p0 = plan[1]
            gt["neden"] = (f"Üretim yok, saat {p0.get('t', '')[11:16]} zararlı: maliyet {p0.get('maliyet') or 0:.1f} ₺ > gelir {p0.get('gelir') or 0:.1f} ₺ "
                           f"(PTF {p0.get('ptf') or 0:.0f}) → {len(gt.get('hedefler') or [])} cihaz uyut"
                           + (f" · {p0['not']}" if p0.get("not") else ""))
    for i, p in enumerate(plan):
        p.setdefault("karar_ham", p["karar"])
        p["karar"] = k2[i]
        if i in notlar:
            p["not"] = notlar[i]
    # Plan gösterimi: ekonomik "uyut" saatinde güneş takibi üretimin karşıladığı kadar cihaz çalıştırır
    for i, p in enumerate(plan):
        if p["karar"] == "uyut" and p.get("gunes_cihaz"):
            p["karar"] = "calis"
            p["gunes_tahmini"] = True
            p["not"] = (p.get("not", "") + " · " if p.get("not") else "") + f"güneş takibi: ~{p['gunes_kw']} kW → ~{p['gunes_cihaz']} cihaz"
    # tetik için: üretim şu an kaç cihazı karşılıyor (>0 ise toplu uyutma gönderilmez)
    gunes_hedef = 0
    if gunes_aktif and fs_taze and uretim_kw:
        gunes_hedef = max(0, math.floor((uretim_kw + a["kapatma_tolerans_kw"]) / ((gt or {}).get("kw_cihaz") or a["cihaz_guc_kw"])))
    # Eylem: şu an olması gereken durum ile filo durumu farklıysa
    tk = tk_oku()
    gonderilen = tk.get("gonderilen") or []
    eylem, eylem_not = None, ""
    if gt is not None:
        istenen_eski = istenen
        istenen = None                       # toplu eylem yok; aşağıda kademeli
    if istenen and mad_taze and ulasilan:
        if istenen == "uyut" and calisan > 0:
            eylem = "sleep"
        elif istenen == "calis" and uyuyan > 0:
            eylem = "wake"
    elif istenen and not (mad_taze and ulasilan):
        eylem_not = "cihaz durumu okunamıyor (toplayıcı saha ağında değil ya da veri eski)"
    takip = None
    if eylem and gecerli and f"{eylem}|{gecerli['hedef'].isoformat(timespec='seconds')}" in {g["anahtar"] for g in gonderilen}:
        # Bu geçiş için komut gitti. Uymayan cihaz kaldıysa yalnız onlara yeniden gönder (en çok 3 kez):
        #   uyut: komuttan 8 dk sonra hâlâ hash veren; çalış: hedef saatten 15 dk sonra hâlâ uykuda olan
        #   (uyanan Hydro cihaz ön ısıtmada "uyku" görünür, bu yüzden uyandırmada bekleme uzun)
        an = f"{eylem}|{gecerli['hedef'].isoformat(timespec='seconds')}"
        gk = [g for g in gonderilen if g["anahtar"] == an]
        son_t = max(zaman(g["t_komut"]) for g in gk)
        if eylem == "sleep":
            uymayan = [d["suffix"] for d in cihazlar if d.get("online") and not d.get("sleeping") and (d.get("hashrate_TH") or 0) > 0]
            vakit = simdi - son_t >= timedelta(minutes=8)
        else:
            uymayan = [d["suffix"] for d in cihazlar if d.get("sleeping")]
            vakit = simdi >= gecerli["hedef"] + timedelta(minutes=15) and simdi - son_t >= timedelta(minutes=10)
        if uymayan and vakit and len(gk) <= 3:
            takip = sorted(uymayan)
            eylem_not = f"{len(takip)} cihaz komuta uymadı, yalnız onlara yeniden gönderiliyor ({len(gk)}. tekrar)"
        else:
            eylem_not = ("komut gönderildi, cihazlar ısınıyor/geçişte" if not uymayan or not vakit else
                         f"{len(uymayan)} cihaz 3 tekrara rağmen uymadı: " + ", ".join(map(str, sorted(uymayan))))
            eylem = None
    # Zıt komut kilidi: son 30 dk içinde bir geçiş komutu gittiyse, tersini ancak o komuttan SONRA gelmiş güneş verisi
    # gerektiriyorsa gönder. (7 Eki 18:03 uyut → 18:05 17:51 tarihli 103 kW verisiyle çalıştır gidip gelmesini önler.)
    if eylem and gonderilen:
        sk = max(gonderilen, key=lambda g: g["t_komut"])
        skt = zaman(sk["t_komut"])
        if sk["eylem"] != eylem and simdi - skt < timedelta(minutes=30) and not (fs_ts and fs_ts > skt):
            eylem_not = (f"{sk['t_komut'][11:16]}'de {('uyut' if sk['eylem'] == 'sleep' else 'çalıştır')} gönderildi; "
                         "tersi için daha yeni güneş verisi bekleniyor")
            eylem = None
    if eylem and not takip and tekrar_mi(eylem, a):
        eylem_not = f"aynı komut {a['komut_arasi_dk']} dk içinde gönderilmişti, bekleniyor"
        eylem = None
    gonderildi = False
    neden_eylem = (gecerli or {}).get("neden") or neden
    if eylem and a["mod"] == "otomatik":
        hedefler = takip or "all"
        if hedefler == "all" and gecerli is None:
            # Planlı geçiş dışı durum düzeltmesi (ör. saat içinde 1 cihaz uyanmadı): yalnız durumu farklı cihazlara gönder.
            # 20 Eki 03–05: .112 uyanmadığı için 20 dk'da bir "tümü" uyandırması gitti; her biri altminer kuyruğunu
            # ~13 dk meşgul etti, 04:55 uyutma 05:04'te başlayıp 05:15'te bitti (05:00 saatinde ~25 kW şebeke).
            farkli = sorted(d["suffix"] for d in cihazlar if d.get("suffix") is not None and (
                d.get("sleeping") if eylem == "wake" else (d.get("online") and not d.get("sleeping"))))
            if farkli:
                hedefler = farkli
        if hedefler == "all" and fw_haric:         # firmware'i yükseltilen cihaz "tümü" komutuna girmez (uyandırılmışken uyutulmasın)
            hedefler = sorted({d.get("suffix") for d in (mad or {}).get("devices") or [] if d.get("suffix") and d.get("suffix") != fw_haric})
        cid = komut_gonder(eylem, a, neden_eylem + (" (tekrar: " + ",".join(map(str, takip)) + ")" if takip else ""), hedefler)
        son_komut_kaydet(eylem, cid)
        hedef = (gecerli or {}).get("hedef") or simdi.replace(minute=0, second=0, microsecond=0)
        gonderilen.append({"anahtar": f"{eylem}|{hedef.isoformat(timespec='seconds')}", "eylem": eylem,
                           "hedef": hedef.isoformat(timespec="seconds"), "t_komut": simdi.isoformat(timespec="seconds"),
                           "id": cid, "kim": "tekrar" if takip else "tam", "hedefler": hedefler})
        gonderildi = True
        log("KOMUT", eylem, "-", neden_eylem)
    elif eylem:
        eylem_not = "izleme modu: komut gönderilmedi"
    if gt is not None:
        istenen = istenen_eski
        eylem, eylem_not = gt["eylem"], gt["neden"]
        if eylem and a["mod"] == "otomatik":
            cid = komut_gonder(eylem, a, gt["neden"], gt["hedefler"])   # toplu komut kilidini (son_komut) etkilemez
            for sfx in gt["hedefler"]:
                yerel.setdefault("cihaz_kom", {})[str(sfx)] = {"eylem": eylem, "t": simdi.timestamp(), "id": cid}
            gonderilen.append({"anahtar": f"gunes|{eylem}|{simdi.isoformat(timespec='minutes')}", "eylem": eylem,
                               "hedef": simdi.isoformat(timespec="seconds"), "t_komut": simdi.isoformat(timespec="seconds"),
                               "id": cid, "kim": "güneş", "hedefler": gt["hedefler"]})
            gonderildi = True
            log("GÜNEŞ", eylem, gt["hedefler"], "-", gt["neden"])
        elif eylem:
            eylem_not = "izleme modu: " + gt["neden"]
        yerel_yaz(yerel)
        neden_eylem = gt["neden"]
    # takvimi yerel dosyaya yaz (tetik buradan okur)
    anahtar_j = [{**s_, "t_komut": s_["t_komut"].isoformat(timespec="seconds"), "hedef": s_["hedef"].isoformat(timespec="seconds")} for s_ in anahtar]
    tk = {"olusturuldu": simdi.isoformat(timespec="seconds"), "mod": a["mod"], "filo_taze": bool(mad_taze and ulasilan),
          "uretim": bool(uretim), "gunes_hedef": gunes_hedef,
          "komut_arasi_dk": a["komut_arasi_dk"], "ayar_ozet": {"sirali_gecikme_sn": a["sirali_gecikme_sn"]},
          "anahtarlar": anahtar_j, "gonderilen": gonderilen[-100:], "kilit": kilit}
    tk_yaz(tk)
    for p in plan:
        p.pop("_t", None)
    basabas = None
    if hp and btc_try:
        g1 = hp * a["cihaz_th"] / 24 * btc_try
        basabas = basabas_ptf(g1, yekdem or 0, a)
    sonraki_uyan = next((s_ for s_ in anahtar_j if s_["eylem"] == "wake"), None)
    # Görünen karar: üretim varken (güneş takibi devrede) cihazlar PTF'den bağımsız çalışır → "çalış (güneş)".
    # Ekonomik (PTF) karar ayrıca saklanır; yalnız üretimin karşılamadığı cihazlar için geçerlidir.
    karar_eko, neden_eko, istenen_eko = karar, neden, istenen
    ha_ = (gt or {}).get("hedef_ac") or 0
    if gt is not None and uretim_kw and ha_ >= 1:
        filo_n_ = len(ulasilan) or a.get("cihaz_sayisi", 29)
        karar = istenen = "calis"
        neden = (f"☀ Üretim var: cihazlar PTF'den bağımsız çalışır — {a.get('gunes_kaynak') or 'Sera-2'} {uretim_kw:.0f} kW, "
                 + (f"tüm filoya yetiyor ({ha_} cihazlık)" if ha_ >= filo_n_ else f"{ha_} cihaza yetiyor; kalanlar PTF kuralına göre ({neden_eko})"))
    durum, sha = gh("n8n/cihaz_yonetimi_durum.json")
    durum = durum or {}
    gec = durum.get("gecmis") or []
    for kd in karar_degisim:
        gec.append({"t": kd["t"], "karar": karar, "istenen": istenen, "eylem": "-", "neden": kd["neden"],
                    "not": "plan kararı değişti", "gonderildi": False, "mod": a["mod"], "tur": "karar_degisim"})
    if gonderildi or durum.get("karar") != karar or durum.get("istenen") != istenen:
        gec.append({"t": simdi.strftime("%Y-%m-%d %H:%M"), "karar": karar, "istenen": istenen, "eylem": eylem or "-",
                    "neden": neden_eylem, "not": eylem_not, "gonderildi": gonderildi, "mod": a["mod"]})
    yeni = {
        "guncellendi": simdi.isoformat(timespec="seconds"), "mod": a["mod"], "ayarlar": a,
        "uretim_kw": uretim_kw, "uretim": uretim, "fs_taze": fs_taze, "ptf": ptf, "yekdem": yekdem,
        "btc_try": btc_try, "btc_tarih": son_fg, "hashprice_btc_th_gun": hp, "hashprice_aralik": [hp_bas, hp_son],
        "maliyet_tl_saat": maliyet, "gelir_tl_saat": gel, "basabas_ptf": basabas,
        "esik_ptf": (basabas * (1 + (a.get("basabas_tolerans") or 0)) if basabas and basabas > 0 else basabas),
        "karar": karar, "neden": neden, "istenen": istenen, "karar_ekonomik": karar_eko, "neden_ekonomik": neden_eko, "eylem": eylem, "eylem_not": eylem_not, "gonderildi": gonderildi,
        "gunes_takip": gt, "gunes_kosul": {"aktif": gunes_aktif, "gelir_tl_mwh": round(gelir_mwh, 1) if gelir_mwh else None,
                                             "firsat_tl_mwh": firsat, "kaynak": firsat_kay,
                                             "kural": "güneşle çalış ⇔ gelir > üretim bedeli − sistem kullanım bedeli"},
        "toplam_uretim_kw": toplam_kw if fs else None, "karar_degisim": karar_degisim,
        "cihaz": {"toplam": len(cihazlar), "ulasilan": len(ulasilan), "calisan": calisan, "uyuyan": uyuyan, "taze": mad_taze,
                  "su_uyuyan": canli_su},
        "zamanlama": {"model": {k_: m.get(k_) for k_ in ("a", "b", "a_ilk", "b_ilk", "d99", "p80_ek", "emniyet_dk", "sn_cihaz", "n")},
                      "yayilim_dk": round(yay, 1), "sonraki_uyandirma": sonraki_uyan, "takvim": anahtar_j[:12]},
        "plan": plan, "gecmis": gec[-200:],
    }
    kiyas = {k_: v for k_, v in yeni.items() if k_ != "guncellendi"}
    eski = {k_: v for k_, v in durum.items() if k_ != "guncellendi"}
    if kiyas != eski or (simdi - zaman(durum.get("guncellendi", "2000-01-01T00:00:00+03:00"))) > timedelta(minutes=30):
        gh("n8n/cihaz_yonetimi_durum.json", yeni, sha, f"cihaz yönetimi: {istenen or '-'} ({a['mod']})")
    demo_yaz(yeni, cihazlar, simdi)
    su = f" sonraki uyandırma {sonraki_uyan['t_komut'][11:16]}→{sonraki_uyan['hedef'][11:16]} ({sonraki_uyan['oncu_dk']} dk önce)" if sonraki_uyan else ""
    log(f"mod={a['mod']} üretim={uretim_kw} kW ptf={ptf} karar={karar} istenen={istenen} cihaz {calisan}/{uyuyan} "
        f"eylem={eylem or '-'} {eylem_not}{su}")


def demo_yaz(yeni, cihazlar, simdi):
    """Demo sayfası için anonim özet (IP, seri no, worker, fiyat, üretim yok): n8n/demo_durum.json.
    Yalnız durum değişince (ya da 30 dk'da bir) yazılır."""
    try:
        def drm(d):
            if d.get("sleeping"):
                return "u"
            if d.get("online") and ((d.get("hashrate_TH") or 0) > 0):
                return "c"
            if d.get("online"):
                return "i"           # açık, hash'e başlıyor (ısınıyor)
            return "x"
        sirali = sorted([d for d in cihazlar if d.get("online") or d.get("sleeping") or d.get("model") not in (None, "", "?")],
                        key=lambda d: d.get("suffix") or 0)
        dur = "".join(drm(d) for d in sirali)
        th = sum((d.get("hashrate_TH") or 0) for d in sirali if drm(d) == "c")
        def kat(g):
            m = " ".join([str(g.get("neden") or ""), str(g.get("not") or "")])
            return "denge" if "güneş" in m else "fiyat" if ("PTF" in m or "eşik" in m) else "plan"
        def adet(g):
            import re as _re
            m = _re.search(r"→\s*(\d+)\s*cihaz", str(g.get("neden") or "") + " " + str(g.get("not") or ""))
            return int(m.group(1)) if m else None
        olay = [{"t": g["t"], "e": g.get("eylem"), "n": adet(g), "k": kat(g)}
                for g in (yeni.get("gecmis") or []) if g.get("gonderildi") and g.get("eylem") in ("wake", "sleep")][-20:]
        plan = [{"t": p_["t"], "k": p_.get("karar"), "n": p_.get("gunes_cihaz")} for p_ in (yeni.get("plan") or [])[:30]]
        su = (yeni.get("zamanlama") or {}).get("sonraki_uyandirma") or None
        demo = {"mod": yeni.get("mod"), "karar": yeni.get("karar"), "durum": dur,
                "ozet": {"toplam": len(sirali), "calisan": dur.count("c"), "isinan": dur.count("i"), "uyuyan": dur.count("u"),
                         "ulasilamayan": dur.count("x"), "th": int(round(th / 100.0) * 100)},
                "plan": plan, "olaylar": olay,
                "sonraki": ({"t_komut": su.get("t_komut"), "hedef": su.get("hedef"), "eylem": su.get("eylem"), "oncu_dk": su.get("oncu_dk")} if su else None),
                "ogrenme": {"uyanma_dk": ((yeni.get("zamanlama") or {}).get("model") or {}).get("a"), "yayilim_dk": (yeni.get("zamanlama") or {}).get("yayilim_dk")}}
        eski, sha = gh("n8n/demo_durum.json")
        eski = eski or {}
        if {k: v for k, v in eski.items() if k != "guncellendi"} != demo or \
           (simdi - zaman(eski.get("guncellendi", "2000-01-01T00:00:00+03:00"))) > timedelta(minutes=30):
            gh("n8n/demo_durum.json", {"guncellendi": simdi.isoformat(timespec="seconds"), **demo}, sha, "demo durum")
    except Exception as e:
        log("demo yazılamadı:", e)


def mod_degistir(mod):
    a, sha = gh("cihaz_yonetimi.json")
    a = {**VARSAYILAN, **(a or {})}
    a["mod"] = mod
    gh("cihaz_yonetimi.json", a, sha, f"cihaz yönetimi: mod {mod}")
    print("mod:", mod)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--mod", choices=["izleme", "otomatik", "kapali"])
    ap.add_argument("--tetik", action="store_true")
    x = ap.parse_args()
    import signal, socket
    socket.setdefaulttimeout(60)            # ağ kesilirse (DNS dahil) sonsuza dek bekleme
    signal.alarm(50 if x.tetik else 240)    # takılan çalıştırma kilidi tutup sonrakileri engellemesin
    if x.mod:
        mod_degistir(x.mod)
    elif x.tetik:
        tetik()
    else:
        try:
            import altminer_ip_ekle
            altminer_ip_ekle.uygula(log)
        except Exception as e:
            log("altminer IP ekleme hatası:", e)
        try:
            import surec_yenile
            surec_yenile.uygula(log)
        except Exception as e:
            log("süreç yenileme hatası:", e)
        try:
            import cevrimdisi_bekci
            cevrimdisi_bekci.kur(log)
        except Exception as e:
            log("çevrimdışı bekçi kurulum hatası:", e)
        try:
            import canli_kur
            canli_kur.uygula(log)
        except Exception as e:
            log("canlı izleme kurulum hatası:", e)
        try:
            import kod_erisim
            kod_erisim.uygula(log)
        except Exception as e:
            log("kod erişimi hatası:", e)
        try:   # ağ keşfi (yalnız okuma) sürüm başına bir kez, ayrı süreçte
            import ag_kesif, subprocess as _sp
            isaret = Path.home() / ".aesun" / f"ag_kesif_v{ag_kesif.SURUM}"
            if not isaret.exists():
                isaret.write_text("1")
                _sp.Popen([sys.executable, str(Path(__file__).resolve().parent / "ag_kesif.py")], start_new_session=True,
                          stdout=open(Path.home() / "aesun" / "ag_kesif.log", "a"), stderr=_sp.STDOUT)
                log("ağ keşfi başlatıldı")
        except Exception as e:
            log("ağ keşfi başlatılamadı:", e)
        try:   # kompanzasyon (reaktif oran takibi/hedef Q) 15 dk'da bir, ayrı süreçte — cihaz yönetimini bekletmez
            import kompanzasyon, subprocess as _sp
            if kompanzasyon.zamani_geldi():
                kompanzasyon.DAMGA.parent.mkdir(parents=True, exist_ok=True)
                kompanzasyon.DAMGA.touch()
                _sp.Popen(["flock", "-n", "/tmp/aesun_komp.lock", "timeout", "300", sys.executable,
                           str(Path(__file__).resolve().parent / "kompanzasyon.py")], start_new_session=True,
                          stdout=open(Path.home() / "aesun" / "kompanzasyon.log", "a"), stderr=_sp.STDOUT)
        except Exception as e:
            log("kompanzasyon başlatılamadı:", e)
        try:
            calistir()
        finally:
            try:
                if bildirim_tetikle():
                    log("bildirimler tetiklendi")
            except Exception as e:
                log("bildirim tetikleme hatası:", e)
