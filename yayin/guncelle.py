#!/usr/bin/env python3
"""Yayın Takibi otomatik güncelleyici (bilgisayar gerekmez; GitHub Actions'ta çalışır).

Kaynaklar:
  1) YouTube kanal RSS'i (anahtarsız, herkese açık): yayındaki son videolar, yayın saati, izlenme.
  2) YT_API_KEY sırrı varsa YouTube Data API: tablodaki TÜM herkese açık videoların güncel izlenmesi.
  2b) YT_API_KEY varsa yorumlar (yanıt bekleyenler Portal → Yayın Takibi → Yorumlar kutusunda).
  3) TikTok: planlı içeriklerde plan saati geçtiyse "Yayında" yapılır (TikTok planlananı kendisi yayınlar).
Planlı/gizli YouTube içerikleri herkese açık kaynaklarda görünmez; onları Claude/Antigravity yazar,
bu betik yalnız yayına çıktıklarında durumlarını ve izlenmelerini günceller.
"""
import json, os, re, sys, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

YOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "yayin", "yayin.json")
TZ = timezone(timedelta(hours=3))
KANALLAR = {
    "UC77LyY3gqWmBNAKp2lbsGBg": ("Antik Stüdyo", "TR"),
    "UCFLJUlhUSgjcLbp9ad_t9PQ": ("Ancient Studio", "EN"),
    "UCTC_yS0lwl-owMuo5b4bNtQ": ("Estudio Antiguo", "ES"),
    "UC7o3DG9m1gBbvMjFZjB5KEg": ("Kozmos Lab TR", "TR"),
    "UC41-Z82jCQ8955az6JUDIAw": ("Kozmos Lab", "EN"),
    "UCg75Mvb6C8CBSJPeuwzBFZA": ("Ömür Dediğin", "TR"),
    "UCscZRPONJahcgtZhTNeUcRA": ("Nasıl Yapıldı", "TR"),
    "UCqVae87VSs6HokK4Qdm29Hw": ("Yolu Seç !", "TR"),
    "UCDwQWwMPkGKxsEz7t1HCPbA": ("LVL MAX", "EN"),
}
# Ek kanallar: yorumları taranır; videoları Yayın Takibi TABLOSUNA ve "Toplam izlenme"ye girer,
# ama kayıtları "salt_tablo": True ile işaretlenir → analize / otomatik eylemlere (analiz.py, kanca.py) GİRMEZ.
YORUM_EK_KANALLAR = {
    "UCYtvxRIP1eF3-f0TAqh2PvA": ("Kara Kutu Mayday", "TR"),
    "UCsV0ubiBEy8dxigNk8I_LqA": ("Black Box Files Mayday", "EN"),
    "UCM6LhKp6tDx4ddZ65oZUCvQ": ("Caja Negra", "ES"),
}
SALT_TABLO_KANALLAR = {ad for ad, _ in YORUM_EK_KANALLAR.values()}
KANAL_DIL = {ad: dil for _, (ad, dil) in {**KANALLAR, **YORUM_EK_KANALLAR}.items()}
KANAL_NORMAL = {
    "Kozmos Lab TR (@kozmoslabtr)": "Kozmos Lab TR",
    "Kozmos Lab (@kozmoslab)": "Kozmos Lab",
}
DIL_NORMAL = {"KZ_TR": "TR", "KZ_EN": "EN", "OD": "TR", "NY": "TR", "YR": "TR", "LM": "EN"}
SERI_NORMAL = {"Did You Know?": "Did you know?"}
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "media": "http://search.yahoo.com/mrss/"}
UA = {"User-Agent": "Mozilla/5.0 (AksarayEnerji-YayinTakibi/1.0)"}


def getir(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def yeni_kayit(**alan):
    """Yeni tablo kaydı; ek (Kara Kutu) kanallarınki salt_tablo ile işaretlenir."""
    if alan.get("kanal") in SALT_TABLO_KANALLAR:
        alan["salt_tablo"] = True
    return alan


def yok_404(e):
    """Yükleme listesi 404: kanalda henüz herkese açık video yok (YouTube listeyi ilk yüklemede açar)."""
    return getattr(e, "code", None) == 404


def seri_tahmin(t, kanal=""):
    tl = (t or "").lower()
    if "kozmos" in (kanal or "").lower():
        if any(k in tl for k in ["kum", "sand", "nasıl üretilir", "how a solar", "become a solar"]):
            return "Nasıl Yapılır" if "TR" in kanal else "How It's Made"
        if any(k in tl for k in ["türbin", "turbine", "baraj", "dam", "nükleer", "nuclear"]) and "26 mw" not in tl:
            return "Enerji Üretim Kaynakları" if "TR" in kanal else "Energy Sources"
        if "drone" in tl:
            return "Drone Nerede Çalışır?" if "TR" in kanal else "Did you know?"
        return "Biliyor muydun?" if "TR" in kanal else "Did you know?"
    if kanal == "Ömür Dediğin":
        return "Hatıra Dayı"
    if kanal in SALT_TABLO_KANALLAR:
        return "Kara Kutu"
    if any(k in tl for k in ["10 kasım", "10kasım", "09.05", "paseo de la reforma", "memorial to a turkish commander"]):
        return "10 Kasım"
    if any(k in tl for k in ["emu", "kedi", "cat died", "güvercin", "pigeon", "patileri", "paws", "çavuş olan ayı", "caligula"]):
        return "Tarihin Patileri"
    if any(k in tl for k in ["tablo", "painting", "cuadro", "prado", "mona lisa", "van gogh", "venüs", "venus", "çığlık", "scream",
                             "gece devriyesi", "night watch", "dalga", "wave", "akşam yemeği", "supper",
                             "kaplumbağa", "tortoise", "inci küpeli", "pearl earring", "rembrandt", "american gothic",
                             "amerikan gotiği", "klimt", "öpücük", "bosch", "goya", "meninas", "vermeer", "bellini"]):
        return "Tablo Serisi"
    if any(k in tl for k in ["fare", "live mice", "gladyatör teri", "gladiator sweat", "fondöten", "royal makeup",
                             "canlı kurt", "live worms", "zehir damlat", "poison in their eyes", "veneno en los ojos",
                             "belladonna", "belladona", "radyum", "parfüm konisi"]):
        return "Tarihi Magazin" if kanal != "Estudio Antiguo" else "İnanç & Kültür Tarihi"
    if any(k in tl for k in ["beşiktaş", "celtic", "maraton", "marathon", "maratón", "olimpiyat", "olympic"]):
        return "Spor + Tarih" if kanal in ("Antik Stüdyo", "Ancient Studio") else "İnanç & Kültür Tarihi"
    if any(k in tl for k in ["lao tzu", "bin millik", "thousand miles", "mil millas"]):
        return "Frase del Día" if kanal == "Estudio Antiguo" else ("Quote of the Day" if kanal == "Ancient Studio" else "Günün Sözü")
    if any(k in tl for k in ["nazar", "evil eye", "ojo turco", "mavi göz", "çok yaşa", "bless you", "estornudar", "brujas", "zugarramurdi"]):
        return "İnanç & Kültür Tarihi" if kanal in ("Estudio Antiguo", "Antik Stüdyo") else "Gündem + Tarih"
    return "İnanç & Kültür Tarihi" if kanal == "Estudio Antiguo" else "Gündem + Tarih"


def main():
    j = json.load(open(YOL, encoding="utf-8"))
    K = j.get("kayitlar", [])
    simdi = datetime.now(TZ)
    degisti, notlar = 0, []

    # Mevcut kayıtlarda bölünmüş kanal adı / dil kodu / seri yazımı normalizasyonu
    for x in K:
        if x.get("platform") == "YouTube":
            kn = KANAL_NORMAL.get(x.get("kanal"))
            if kn and x.get("kanal") != kn:
                x["kanal"] = kn; degisti += 1
            dn = DIL_NORMAL.get(x.get("dil")) or KANAL_DIL.get(x.get("kanal"))
            if dn and x.get("dil") != dn:
                x["dil"] = dn; degisti += 1
            sn = SERI_NORMAL.get(x.get("seri"))
            if sn and x.get("seri") != sn:
                x["seri"] = sn; degisti += 1
            if x.get("kanal") in SALT_TABLO_KANALLAR and not x.get("salt_tablo"):
                x["salt_tablo"] = True; degisti += 1

    vid_ix = {x.get("vid"): x for x in K if x.get("vid")}

    # 0) CutkodA sunucusu canlı ucu (YouTube API bağlıysa planlı/gizli dahil tam liste)
    canli_ok = False
    canli_kanallar = set()
    try:
        c = json.loads(getir("https://panel.cutkoda.com/api/yayin-takip"))
        if c.get("kayitlar"):
            canli_ok = True
            for v in c["kayitlar"]:
                kn = KANAL_NORMAL.get(v.get("kanal"), v.get("kanal"))
                if kn:
                    canli_kanallar.add(kn)
                x = vid_ix.get(v["vid"])
                if x is None:
                    x = {k: v.get(k) for k in ("platform", "kanal", "dil", "tur", "baslik", "durum", "tarih", "saat", "izlenme", "link", "vid")}
                    x["kanal"] = kn
                    x["dil"] = DIL_NORMAL.get(x.get("dil")) or KANAL_DIL.get(kn) or x.get("dil")
                    x.update(seri=seri_tahmin(v.get("baslik", ""), kn), ureten="?")
                    x = yeni_kayit(**x)
                    K.append(x); vid_ix[v["vid"]] = x; degisti += 1
                    notlar.append(f"Yeni içerik eklendi: {kn} · {v.get('baslik')}")
                for k in ("durum", "tarih", "saat", "izlenme"):
                    if v.get(k) not in (None, "") and x.get(k) != v[k]:
                        x[k] = v[k]; degisti += 1
            notlar += c.get("notlar", [])
    except Exception as e:
        notlar.append(f"CutkodA canlı ucu okunamadı: {e}")

    # 1) RSS (canlı uçta dönmeyen tüm kanallar için de taranır)
    rss_hedef = {cid: (kanal, dil) for cid, (kanal, dil) in {**KANALLAR, **YORUM_EK_KANALLAR}.items() if kanal not in canli_kanallar}
    for cid, (kanal, dil) in rss_hedef.items():
        try:
            kok = ET.fromstring(getir(f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"))
        except Exception as e:
            if kanal != "Ömür Dediğin" and not (kanal in SALT_TABLO_KANALLAR and yok_404(e)):
                notlar.append(f"RSS okunamadı ({kanal}): {e}")
            continue
        for en in kok.findall("a:entry", NS):
            vid = en.findtext("yt:videoId", namespaces=NS)
            baslik = (en.findtext("a:title", namespaces=NS) or "").strip()
            yay = datetime.fromisoformat(en.findtext("a:published", namespaces=NS).replace("Z", "+00:00")).astimezone(TZ)
            st = en.find("media:group/media:community/media:statistics", NS)
            izl = int(st.get("views")) if st is not None and st.get("views", "").isdigit() else None
            link_el = en.find("a:link", NS)
            href = link_el.get("href") if link_el is not None else ""
            short = "/shorts/" in href or "#shorts" in baslik.lower()
            x = vid_ix.get(vid)
            if x is None:
                x = yeni_kayit(platform="YouTube", kanal=kanal, dil=dil, tur="Short" if short else "Video",
                         seri=seri_tahmin(baslik, kanal), baslik=baslik, durum="Yayında", tarih="", saat="",
                         izlenme=None, link=(f"https://youtube.com/shorts/{vid}" if short else f"https://youtu.be/{vid}"),
                         vid=vid, ureten="?")
                K.append(x); vid_ix[vid] = x; degisti += 1
                notlar.append(f"Yeni içerik eklendi: {kanal} · {baslik}")
            yeni = {"durum": "Yayında", "tarih": yay.strftime("%Y-%m-%d"), "saat": yay.strftime("%H:%M")}
            if izl is not None:
                yeni["izlenme"] = izl
            for k, v in yeni.items():
                if x.get(k) != v:
                    x[k] = v; degisti += 1

    # 2) YouTube Data API (isteğe bağlı): kanalların herkese açık yüklemelerini bul + tüm izlenmeleri güncelle.
    #    İzlenme/beğeni için SON SÖZ API'dedir (Format Raporu ile aynı kaynak); 2c'deki Analytics anlık görüntüsü
    #    API'nin okuduğu videolarda izlenme/beğeniyi geri yazmaz.
    anahtar = os.environ.get("YT_API_KEY", "").strip()
    api_okunan = set()
    if anahtar:
        for cid, (kanal, dil) in {**KANALLAR, **YORUM_EK_KANALLAR}.items():
            try:
                q = urllib.parse.urlencode({"part": "contentDetails", "playlistId": "UU" + cid[2:], "maxResults": 50, "key": anahtar})
                ids = [i["contentDetails"]["videoId"] for i in json.loads(getir("https://www.googleapis.com/youtube/v3/playlistItems?" + q)).get("items", [])]
                yeni = [v for v in ids if v not in vid_ix]
                if yeni:
                    q = urllib.parse.urlencode({"part": "snippet,contentDetails", "id": ",".join(yeni), "key": anahtar})
                    for v in json.loads(getir("https://www.googleapis.com/youtube/v3/videos?" + q)).get("items", []):
                        sn = v["snippet"]; baslik = sn.get("title", "")
                        yay = datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00")).astimezone(TZ)
                        dk = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", v["contentDetails"].get("duration", ""))
                        sure = sum(int(a or 0) * b for a, b in zip(dk.groups(), (3600, 60, 1))) if dk else 999
                        short = sure <= 180
                        x = yeni_kayit(platform="YouTube", kanal=kanal, dil=dil, tur="Short" if short else "Video",
                                 seri=seri_tahmin(baslik, kanal), baslik=baslik, durum="Yayında", tarih=yay.strftime("%Y-%m-%d"),
                                 saat=yay.strftime("%H:%M"), izlenme=None,
                                 link=(f"https://youtube.com/shorts/{v['id']}" if short else f"https://youtu.be/{v['id']}"),
                                 vid=v["id"], ureten="?")
                        K.append(x); vid_ix[v["id"]] = x; degisti += 1
                        notlar.append(f"Yeni içerik eklendi: {kanal} · {baslik}")
            except Exception as e:
                if yok_404(e):
                    continue  # kanalda henüz herkese açık video yok
                if kanal != "Ömür Dediğin":
                    notlar.append(f"YouTube API kanal listesi okunamadı ({kanal}): {e}")
        vids = [v for v in vid_ix if v]
        for i in range(0, len(vids), 50):
            q = urllib.parse.urlencode({"part": "statistics,status", "id": ",".join(vids[i:i + 50]), "key": anahtar})
            try:
                d = json.loads(getir("https://www.googleapis.com/youtube/v3/videos?" + q))
            except Exception as e:
                notlar.append(f"YouTube API okunamadı: {e}"); break
            for it in d.get("items", []):
                x = vid_ix.get(it["id"])
                v = it.get("statistics", {}).get("viewCount")
                if x is not None and v is not None:
                    api_okunan.add(it["id"])
                if x is not None and v is not None and x.get("izlenme") != int(v):
                    x["izlenme"] = int(v); degisti += 1
                lk = it.get("statistics", {}).get("likeCount")
                if x is not None and lk is not None and x.get("begeni") != int(lk):
                    x["begeni"] = int(lk); degisti += 1
                if x is not None and it.get("status", {}).get("privacyStatus") == "public" and x.get("durum") == "Planlı":
                    x["durum"] = "Yayında"; degisti += 1

    # 2b) Yorumlar (YT_API_KEY ile; bilgisayar gerekmez). Herkese açık videolardaki yorumlar okunur,
    #     kanalın kendisinin yanıt verip vermediği işaretlenir. Yanıt GÖNDERİLMEZ.
    if anahtar:
        yorumlar, eski = [], {y["id"]: y for y in j.get("yorumlar", [])}
        kanal_id = {v[0]: k for k, v in KANALLAR.items()}
        gorulen = set()

        def ekle_yorum(sn, yid, vid, kanal, cid, kanal_yaniti, ust_id=None):
            if yid in gorulen:
                return
            yazar_cid = (sn.get("authorChannelId") or {}).get("value")
            if cid and yazar_cid == cid:
                return  # kanalın kendi yorumu
            gorulen.add(yid)
            x = vid_ix.get(vid) or {}
            t = datetime.fromisoformat(sn["publishedAt"].replace("Z", "+00:00")).astimezone(TZ)
            kayit = {
                "id": yid, "kanal": kanal, "dil": x.get("dil") or {**KANALLAR, **YORUM_EK_KANALLAR}.get(cid, ("", ""))[1], "vid": vid,
                "video": x.get("baslik") or vid, "yazar": sn.get("authorDisplayName"),
                "metin": sn.get("textDisplay", "")[:1000], "zaman": t.isoformat(timespec="minutes"),
                "begeni": sn.get("likeCount", 0), "yanitlandi": kanal_yaniti is not None,
                "yanit": kanal_yaniti,
                "link": f"https://www.youtube.com/watch?v={vid}&lc={yid}",
            }
            if ust_id:
                kayit["ust_id"] = ust_id  # bir yoruma yazılmış cevap
            yorumlar.append(kayit)

        def isle_thread(it, kanal, cid):
            ust = it["snippet"]["topLevelComment"]["snippet"]
            vid = it["snippet"].get("videoId") or ust.get("videoId")
            if not vid:
                return
            yanitlar = (it.get("replies") or {}).get("comments", [])
            kanal_yaniti = next((r["snippet"]["textDisplay"] for r in yanitlar
                                 if (r["snippet"].get("authorChannelId") or {}).get("value") == cid), None)
            if kanal_yaniti is None and it["snippet"].get("totalReplyCount", 0) > len(yanitlar):
                kanal_yaniti = (eski.get(it["id"]) or {}).get("yanit")
            ekle_yorum(ust, it["id"], vid, kanal, cid, kanal_yaniti)
            # Başkalarının cevapları: kanal sonrasında yanıt vermediyse "yanıt bekliyor" sayılır
            for i, r in enumerate(yanitlar):
                rs = r["snippet"]
                if (rs.get("authorChannelId") or {}).get("value") == cid:
                    continue
                sonra = next((q["snippet"]["textDisplay"] for q in yanitlar[i + 1:]
                              if (q["snippet"].get("authorChannelId") or {}).get("value") == cid), None)
                if sonra is None:
                    sonra = (eski.get(r["id"]) or {}).get("yanit")
                ekle_yorum(rs, r["id"], vid, kanal, cid, sonra, ust_id=it["id"])

        # a) Kanal bazında: tablodaki durumdan bağımsız, kanalın BÜTÜN videolarındaki yorumlar
        tarandi = set()
        for cid, (ad, _dil) in {**KANALLAR, **YORUM_EK_KANALLAR}.items():
            sayfa = ""
            for _ in range(5):
                prm = {"part": "snippet,replies", "allThreadsRelatedToChannelId": cid, "maxResults": 100,
                       "order": "time", "textFormat": "plainText", "key": anahtar}
                if sayfa:
                    prm["pageToken"] = sayfa
                try:
                    d = json.loads(getir("https://www.googleapis.com/youtube/v3/commentThreads?" + urllib.parse.urlencode(prm)))
                except Exception as e:
                    if ad != "Ömür Dediğin":
                        notlar.append(f"yorumlar okunamadı ({ad}): {e}")
                    break
                for it in d.get("items", []):
                    isle_thread(it, ad, cid)
                tarandi.add(ad)
                sayfa = d.get("nextPageToken")
                if not sayfa:
                    break
        # b) Listede olmayan kanallar (ör. yeni açılan kanal): tablodaki yayındaki videolar tek tek
        for x in K:
            if x.get("platform") != "YouTube" or not x.get("vid") or x.get("kanal") in tarandi:
                continue
            if x.get("durum") not in ("Yayında", "Planlı"):
                continue
            cid = kanal_id.get(x.get("kanal"))
            q = urllib.parse.urlencode({"part": "snippet,replies", "videoId": x["vid"], "maxResults": 100,
                                        "order": "time", "textFormat": "plainText", "key": anahtar})
            try:
                d = json.loads(getir("https://www.googleapis.com/youtube/v3/commentThreads?" + q))
            except Exception:
                continue  # yorumları kapalı / henüz yayında değil
            for it in d.get("items", []):
                isle_thread(it, x.get("kanal"), cid)
        # c) YouTube'un onaya beklettiği yorumlar: API anahtarıyla görünmez; sunucudaki resmi bağlantı okur (analitik.json)
        try:
            an_y = json.load(open(os.path.join(os.path.dirname(YOL), "analitik.json"), encoding="utf-8")).get("bekleyen_yorumlar", [])
        except Exception:
            an_y = []
        for b in an_y:
            if not b.get("id") or not b.get("vid") or b["id"] in gorulen or not (b.get("sn") or {}).get("publishedAt"):
                continue
            ekle_yorum(b["sn"], b["id"], b["vid"], b.get("kanal"), b.get("cid"), None)
            if yorumlar and yorumlar[-1]["id"] == b["id"]:
                yorumlar[-1]["onay_bekliyor"] = True  # Studio → Yorumlar → "İnceleme için tutulanlar"
        # Kalıcı: okuma hata verse de (ör. 2. sayfada) ya da yorum eski sayfalarda kalsa da eski yorumlar silinmez
        for y in j.get("yorumlar", []):
            if y["id"] not in gorulen:
                yorumlar.append(y); gorulen.add(y["id"])
        # Tabloda olmayan videoların (ör. yalnız yorumu taranan kanallar) başlığını getir
        bilinmeyen = sorted({y["vid"] for y in yorumlar if y.get("video") == y.get("vid")})
        for i in range(0, len(bilinmeyen), 50):
            try:
                q = urllib.parse.urlencode({"part": "snippet", "id": ",".join(bilinmeyen[i:i + 50]), "key": anahtar})
                bas = {v["id"]: v["snippet"]["title"] for v in json.loads(getir("https://www.googleapis.com/youtube/v3/videos?" + q)).get("items", [])}
                for y in yorumlar:
                    if y.get("video") == y.get("vid") and y["vid"] in bas:
                        y["video"] = bas[y["vid"]]
            except Exception:
                pass
        yorumlar.sort(key=lambda y: y["zaman"], reverse=True)
        yeni_say = sum(1 for y in yorumlar if y["id"] not in eski)
        # Yanıtsız yorumlar → yorum kuyruğu (taslak yanıtı Claude/Antigravity yazar, Ömer onaylar, sunucu gönderir)
        try:
            kyol = os.path.join(os.path.dirname(YOL), "yorum_kuyrugu.json")
            kq = json.load(open(kyol, encoding="utf-8")) if os.path.exists(kyol) else []
            var = {k.get("yorum_id") for k in kq}; ekle = 0
            for y in yorumlar:
                if not y["yanitlandi"] and y["id"] not in var:
                    kq.append({"kanal": y["kanal"], "video": y["video"], "vid": y["vid"], "yorum_id": y["id"], "yazar": y["yazar"],
                               "metin": y["metin"][:300], "zaman": y["zaman"], "durum": "TASLAK BEKLİYOR", "yanit": ""}); ekle += 1
                    if y.get("onay_bekliyor"):
                        kq[-1]["not"] = "YouTube bu yorumu incelemeye aldı; yanıttan önce Studio'da onaylanmalı"
            for k in kq:   # kanal yanıtlamışsa (Studio'dan elle) kuyruktan düş
                if k.get("durum") in ("ONAY BEKLİYOR", "TASLAK BEKLİYOR") and any(y["id"] == k.get("yorum_id") and y["yanitlandi"] for y in yorumlar):
                    k["durum"] = "elle yanıtlandı"
            if ekle:
                notlar.append(f"{ekle} yorum yanıt kuyruğuna eklendi")
            json.dump(kq, open(kyol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        except Exception as e:
            notlar.append(f"yorum kuyruğu yazılamadı: {e}")
        if yorumlar != j.get("yorumlar"):
            j["yorumlar"] = yorumlar; degisti += 1
            if yeni_say:
                notlar.append(f"{yeni_say} yeni yorum")

    # 2c) Sunucudaki resmi YouTube bağlantısının okuduğu GERÇEK durum (docs/yayin/analitik.json, yayin_yonet.yml yazar)
    try:
        an = json.load(open(os.path.join(os.path.dirname(YOL), "analitik.json"), encoding="utf-8"))
        taze = (simdi - datetime.fromisoformat(an["zaman"])).total_seconds() < 36 * 3600
    except Exception:
        an, taze = {}, False
    if taze:
        # "salt_kanallar": yalnız okunan Kara Kutu kanalları (yeni_kayit bunları salt_tablo ile işaretler, analize girmez)
        for kanal, kd in list(an.get("kanallar", {}).items()) + list(an.get("salt_kanallar", {}).items()):
            kanal = KANAL_NORMAL.get(kanal, kanal)
            dil = KANAL_DIL.get(kanal, "EN")
            for vid, v in kd.get("videolar", {}).items():
                if v.get("uploadStatus") not in (None, "processed", "uploaded"):
                    continue
                if v["durum"] == "public":
                    d, t = "Yayında", datetime.fromisoformat(v["publishedAt"].replace("Z", "+00:00")).astimezone(TZ)
                elif v.get("publishAt"):
                    d, t = "Planlı", datetime.fromisoformat(v["publishAt"].replace("Z", "+00:00")).astimezone(TZ)
                else:
                    d, t = "Gizli", None
                x = vid_ix.get(vid)
                if x is None:
                    if d == "Gizli":
                        continue
                    sure = v.get("sure") or ""
                    m = re.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", sure)
                    sn = (int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)) if m else 999
                    short = sn <= 180
                    x = yeni_kayit(platform="YouTube", kanal=kanal, dil=dil, tur="Short" if short else "Video",
                             seri=seri_tahmin(v.get("baslik") or "", kanal), baslik=v.get("baslik") or "", durum=d, tarih="", saat="",
                             izlenme=None, link=(f"https://youtube.com/shorts/{vid}" if short else f"https://youtu.be/{vid}"), vid=vid, ureten="?")
                    K.append(x); vid_ix[vid] = x; degisti += 1
                    notlar.append(f"Yeni içerik (YouTube'dan): {kanal} · {x['baslik']}")
                if d == "Planlı" and t is not None and t <= simdi and x.get("durum") == "Yayında":
                    # Anlık görüntü plan saatinden önce alınmış; canlı kaynak (API/RSS) yayında diyor → geri "Planlı"ya çekme
                    continue
                yeni = {"durum": d, "izlenme": v.get("izlenme"), "kanal": kanal, "dil": dil}
                if t is not None:
                    yeni.update(tarih=t.strftime("%Y-%m-%d"), saat=t.strftime("%H:%M"))
                for ek_alan in ("izlenme_yuzde", "begeni", "izlenme_dk", "etkin_izlenme", "tutma_yuzdesi", "paylasim", "abone_kazanc", "ort_sure_sn"):
                    if v.get(ek_alan) is not None:
                        yeni[ek_alan] = v[ek_alan]
                if vid in api_okunan:   # izlenme/beğeni: API daha taze, Analytics anlık görüntüsü ezmesin
                    yeni.pop("izlenme", None); yeni.pop("begeni", None)
                for k2, val in yeni.items():
                    if x.get(k2) != val:
                        x[k2] = val; degisti += 1

    # 2d) Kanal kartları (hesaplar.json): logo, @adres, abone/izlenme/video sayısı YouTube'dan her turda tazelenir.
    #     Ayrı dosya; okunamazsa tablo etkilenmez. Elle girilen alanlara (konu, durum, trend) dokunulmaz.
    if anahtar:
        try:
            hyol = os.path.join(os.path.dirname(YOL), "hesaplar.json")
            H = json.load(open(hyol, encoding="utf-8"))
            kartlar = [c for h in H.get("hesaplar", []) for c in h.get("kanallar", [])
                       if c.get("platform") == "YouTube" and str(c.get("id", "")).startswith("UC")]
            hd = 0
            for i in range(0, len(kartlar), 50):
                grup = {c["id"]: c for c in kartlar[i:i + 50]}
                q = urllib.parse.urlencode({"part": "snippet,statistics", "id": ",".join(grup), "key": anahtar})
                for it in json.loads(getir("https://www.googleapis.com/youtube/v3/channels?" + q)).get("items", []):
                    c = grup.get(it["id"])
                    if c is None:
                        continue
                    th = it.get("snippet", {}).get("thumbnails", {})
                    logo = (th.get("high") or th.get("medium") or th.get("default") or {}).get("url")
                    st = it.get("statistics", {})
                    yeni = {"logo": logo, "handle": it.get("snippet", {}).get("customUrl")}
                    for k2, v2 in yeni.items():
                        if v2 and c.get(k2) != v2:
                            c[k2] = v2; hd += 1
                    cn = c.setdefault("canli", {})   # YouTube'un anlık kanal sayıları (vidIQ ölçümünden ayrı)
                    for k2, a2 in (("abone", "subscriberCount"), ("izlenme", "viewCount"), ("video", "videoCount")):
                        if k2 == "abone" and st.get("hiddenSubscriberCount"):
                            continue
                        if str(st.get(a2, "")).isdigit() and cn.get(k2) != int(st[a2]):
                            cn[k2] = int(st[a2]); hd += 1
            # Kimliği dosyada tutulmayan kanallar (yalnız @adresi var): forHandle ile okunur, kimlik dosyaya yazılmaz.
            for c in [c for h in H.get("hesaplar", []) for c in h.get("kanallar", [])
                      if c.get("platform") == "YouTube" and not str(c.get("id", "")).startswith("UC")
                      and str(c.get("handle", "")).startswith("@")]:
                try:
                    q = urllib.parse.urlencode({"part": "snippet,statistics", "forHandle": c["handle"], "key": anahtar})
                    for it in json.loads(getir("https://www.googleapis.com/youtube/v3/channels?" + q)).get("items", [])[:1]:
                        th = it.get("snippet", {}).get("thumbnails", {})
                        logo = (th.get("high") or th.get("medium") or th.get("default") or {}).get("url")
                        if logo and c.get("logo") != logo:
                            c["logo"] = logo; hd += 1
                        st = it.get("statistics", {}); cn = c.setdefault("canli", {})
                        for k2, a2 in (("abone", "subscriberCount"), ("izlenme", "viewCount"), ("video", "videoCount")):
                            if str(st.get(a2, "")).isdigit() and cn.get(k2) != int(st[a2]):
                                cn[k2] = int(st[a2]); hd += 1
                except Exception as e:
                    notlar.append(f"{c.get('ad')} kanal kartı okunamadı: {e}")
            if hd:
                H["kanal_guncelleme"] = simdi.isoformat(timespec="seconds")
                json.dump(H, open(hyol, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
                degisti += 1
        except Exception as e:
            notlar.append(f"Kanal kartları (logo/sayılar) güncellenemedi: {e}")

    # 3) TikTok: plan saati geçen planlı içerik
    for x in K:
        # Yalnız TikTok Studio'da gerçekten planlanmış olanlar (not'u "HAZIR" ile başlayan = henüz yüklenmemiş dosya; dokunma)
        if x.get("platform") == "TikTok" and x.get("durum") == "Planlı" and x.get("tarih") and "HAZIR" not in (x.get("not") or ""):
            try:
                t = datetime.strptime(f"{x['tarih']} {x.get('saat') or '23:59'}", "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
            except ValueError:
                continue
            if simdi >= t + timedelta(minutes=15):
                x["durum"] = "Yayında"
                x["not"] = (x.get("not", "") + " · " if x.get("not") else "") + "Plan saatinde otomatik yayınlandı (TikTok)"
                degisti += 1

    # 4) Günlük izlenme geçmişi (grafik için): her günün son ölçümü, video başına toplam izlenme
    try:
        gyol = os.path.join(os.path.dirname(YOL), "gecmis.json")
        g = json.load(open(gyol, encoding="utf-8")) if os.path.exists(gyol) else {"gunler": {}}
        snap = {}
        for x in K:
            if x.get("durum") == "Yayında" and isinstance(x.get("izlenme"), int):
                k = x.get("vid") or f"{x.get('platform','')}|{x.get('tarih') or ''}|{x.get('baslik','')}"
                snap[k] = x["izlenme"]
        bugun = simdi.strftime("%Y-%m-%d")
        if snap and g["gunler"].get(bugun) != snap:
            g["gunler"][bugun] = snap
            g["gunler"] = dict(sorted(g["gunler"].items())[-400:])
            json.dump(g, open(gyol, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    except Exception as e:
        notlar.append(f"İzlenme geçmişi yazılamadı: {e}")

    for n in notlar:
        print(n)
    if not degisti:
        print("Değişiklik yok."); return 0
    j["guncelleme"] = simdi.isoformat(timespec="seconds")
    j["otomatik"] = {"son_calisma": j["guncelleme"], "kaynak": ("CutkodA sunucusu" if canli_ok else "YouTube RSS") + (" + YouTube API" if anahtar else "") + " + TikTok plan saati",
                     "notlar": notlar[-10:]}
    json.dump(j, open(YOL, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{degisti} alan güncellendi.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
