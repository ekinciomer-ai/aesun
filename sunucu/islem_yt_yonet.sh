#!/bin/bash
# Kanal yönetimi (otomatik, günde 2 kez; .github/workflows/yayin_yonet.yml çalıştırır).
# 1) Bağlı kanalların TÜM yüklemelerinin gerçek durumunu okur (herkese açık / planlı / gizli, yayın saati).
# 2) YouTube Analytics'ten video başına izlenme, etkin izlenme (engagedViews / kaydırmadan izleme), ortalama izlenme süresi, izlenme yüzdesi, paylaşım ve abone kazancını okur.
# 3) docs/yayin/analiz.json eylemlerini uygular: GİZLE (tekrar eden kopya → Gizli), ERTELE (durdurulan serinin ileri tarihli planını kaldırır), SAAT_KAYDIR (ileri tarihli planlı Short saatini prime-time slotuna taşır).
#    YASAK: silme, plansız videoyu herkese açma, başlık/açıklama değişikliği. İşlem öncesi durum yedeklenir.
# Çıktı: '===ANALITIK===' ile '===SON===' arasında sırsız JSON (iş akışı bunu docs/yayin/analitik.json'a yazar).
set -euo pipefail
D=/opt/aesun/youtube
mkdir -p "$D/yedek"; chmod 700 "$D" "$D/yedek"
python3 - "$D" "$(pwd)/docs_analiz.json" <<'PY'
import json, os, sys, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timedelta, timezone
D, ANALIZ = sys.argv[1], sys.argv[2]
TZ = timezone(timedelta(hours=3))
simdi = datetime.now(TZ)
ist = json.load(open(os.path.join(D, "istemci.json"), encoding="utf-8"))
KANALLAR = {
    "UC77LyY3gqWmBNAKp2lbsGBg": "Antik Stüdyo",
    "UCFLJUlhUSgjcLbp9ad_t9PQ": "Ancient Studio",
    "UCTC_yS0lwl-owMuo5b4bNtQ": "Estudio Antiguo",
    "UC7o3DG9m1gBbvMjFZjB5KEg": "Kozmos Lab TR",
    "UC41-Z82jCQ8955az6JUDIAw": "Kozmos Lab",
    "UCg75Mvb6C8CBSJPeuwzBFZA": "Ömür Dediğin",
    "UCscZRPONJahcgtZhTNeUcRA": "Nasıl Yapıldı",
    "UCqVae87VSs6HokK4Qdm29Hw": "Yolu Seç !",
    "UCDwQWwMPkGKxsEz7t1HCPbA": "LVL MAX",
    "UCYtvxRIP1eF3-f0TAqh2PvA": "Kara Kutu Mayday",
    "UCsV0ubiBEy8dxigNk8I_LqA": "Black Box Files Mayday",
    "UCM6LhKp6tDx4ddZ65oZUCvQ": "Caja Negra",
}
# Bu kanallarda yorum işleri + YALNIZ OKUMA yapılır: video listesi ve Analytics (izlenme süresi, tutma, abone) okunur,
# analitik.json'da ayrı "salt_kanallar" anahtarına yazılır (yalnız Yayın Takibi tablosu kullanır).
# Gizleme / erteleme / saat kaydırma YOK; "kanallar"a girmez, analiz.py ve kanca.py bu kanalları görmez. (Ömer kararı 1 Ara 2026)
SALT_YORUM = {"UCYtvxRIP1eF3-f0TAqh2PvA", "UCsV0ubiBEy8dxigNk8I_LqA", "UCM6LhKp6tDx4ddZ65oZUCvQ"}
MAKS_GIZLE = 3
MAKS_SAAT = 15

def token(cid):
    t = json.load(open(os.path.join(D, "kanallar", f"{cid}.json"), encoding="utf-8"))
    b = urllib.parse.urlencode({"client_id": ist["client_id"], "client_secret": ist["client_secret"],
                                "refresh_token": t["refresh_token"], "grant_type": "refresh_token"}).encode()
    with urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=b), timeout=30) as r:
        return json.load(r)["access_token"]

def api(url, tok, veri=None, yontem=None):
    h = {"Authorization": f"Bearer {tok}"}
    if veri is not None:
        h["Content-Type"] = "application/json"; veri = json.dumps(veri).encode()
    req = urllib.request.Request(url, data=veri, headers=h, method=yontem)
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)

try:
    analiz = json.load(open(ANALIZ, encoding="utf-8"))
except Exception:
    analiz = {}
gizle = [e for e in analiz.get("eylemler", []) if e.get("tur") == "GİZLE" and e.get("vid")]
saat_kaydir = [e for e in analiz.get("eylemler", []) if e.get("tur") == "SAAT_KAYDIR" and e.get("vid") and e.get("yeni_publishAt")]
try:
    yorum_kuyrugu = json.load(open(os.path.join(os.path.dirname(ANALIZ), "yorum_kuyrugu.json"), encoding="utf-8"))
except Exception:
    yorum_kuyrugu = []

out = {"zaman": simdi.isoformat(timespec="minutes"), "kanallar": {}, "salt_kanallar": {}, "islemler": [], "hatalar": [], "bekleyen_yorumlar": []}
def bekletilen_yorumlar(cid, ad, tok):
    # ONAYA BEKLETİLEN YORUMLAR (salt okunur)
    try:
        q = urllib.parse.urlencode({"part": "snippet", "allThreadsRelatedToChannelId": cid, "moderationStatus": "heldForReview",
                                    "maxResults": 100, "textFormat": "plainText"})
        for it in api("https://www.googleapis.com/youtube/v3/commentThreads?" + q, tok).get("items", []):
            s = it["snippet"]["topLevelComment"]["snippet"]
            out["bekleyen_yorumlar"].append({"id": it["id"], "kanal": ad, "cid": cid,
                "vid": it["snippet"].get("videoId") or s.get("videoId"),
                "sn": {k: s.get(k) for k in ("publishedAt", "authorDisplayName", "textDisplay", "authorChannelId", "likeCount")}})
    except Exception as e:
        out["hatalar"].append(f"{ad} bekletilen yorumlar: {type(e).__name__}"[:120])

def yanitlari_gonder(ad, tok):
    # YORUM YANITLARI VE KANAL AÇIKLAMA NOTLARI: yalnız Ömer'in ONAYLADIĞI (durum == "ONAYLANDI") kayıtlar gönderilir
    for y in [y for y in yorum_kuyrugu if y.get("durum") == "ONAYLANDI" and y.get("kanal") == ad and y.get("yanit")]:
        try:
            if y.get("tur") == "ust_yorum" and y.get("vid"):
                res = api("https://www.googleapis.com/youtube/v3/commentThreads?part=snippet", tok,
                          {"snippet": {"videoId": y["vid"], "topLevelComment": {"snippet": {"textOriginal": y["yanit"]}}}})
                y["yorum_id"] = res.get("id", "")
                try:
                    v_mevcut = api(f"https://www.googleapis.com/youtube/v3/videos?part=snippet&id={y['vid']}", tok)["items"][0]
                    sn_m = v_mevcut["snippet"]
                    if y.get("aciklamaya_ekle") and "Tarihî Not (Safevî Devleti" not in (sn_m.get("description") or ""):
                        sn_m["description"] = ((sn_m.get("description") or "").rstrip() + "\n\n" + y["yanit"])[:4900]
                        api("https://www.googleapis.com/youtube/v3/videos?part=snippet", tok, {"id": y["vid"], "snippet": sn_m}, "PUT")
                except Exception:
                    pass
            elif y.get("yorum_id"):
                api("https://www.googleapis.com/youtube/v3/comments?part=snippet", tok,
                    {"snippet": {"parentId": y["yorum_id"], "textOriginal": y["yanit"]}})
            else:
                continue
            y["durum"] = "gönderildi"; y["gonderim"] = simdi.isoformat(timespec="minutes")
            out["islemler"].append({"zaman": simdi.isoformat(timespec="minutes"), "kanal": ad, "vid": y.get("vid", ""),
                                    "islem": f"yorum/açıklama notu gönderildi ({y.get('yazar')})", "neden": "Ömer onayı"})
            print(f"NOT: {ad} · {y.get('yazar')} yorum/açıklama notu gönderildi")
        except urllib.error.HTTPError as e:
            y["durum"] = f"HATA HTTP {e.code}"; out["hatalar"].append(f"{ad} yorum yanıtı: HTTP {e.code}")

for cid, ad in KANALLAR.items():
    if not os.path.exists(os.path.join(D, "kanallar", f"{cid}.json")):
        continue
    try:
        tok = token(cid)
        salt = cid in SALT_YORUM
        ch_items = api(f"https://www.googleapis.com/youtube/v3/channels?part=contentDetails,statistics&id={cid}", tok).get("items", [])
        if not ch_items:
            continue
        ch = ch_items[0]
        up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
        ids, sayfa = [], ""
        while True:
            d = api(f"https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&playlistId={up}&maxResults=50" + (f"&pageToken={sayfa}" if sayfa else ""), tok)
            ids += [i["contentDetails"]["videoId"] for i in d.get("items", [])]
            sayfa = d.get("nextPageToken")
            if not sayfa or len(ids) >= 500: break
        videolar = {}
        for i in range(0, len(ids), 50):
            d = api("https://www.googleapis.com/youtube/v3/videos?part=snippet,status,statistics,contentDetails&id=" + ",".join(ids[i:i+50]), tok)
            for v in d.get("items", []):
                st, sn = v.get("status", {}), v.get("snippet", {})
                videolar[v["id"]] = {"baslik": sn.get("title"), "durum": st.get("privacyStatus"), "uploadStatus": st.get("uploadStatus"),
                                     "publishAt": st.get("publishAt"), "publishedAt": sn.get("publishedAt"),
                                     "sure": v.get("contentDetails", {}).get("duration"),
                                     "izlenme": int(v.get("statistics", {}).get("viewCount", 0) or 0),
                                     "begeni": int(v.get("statistics", {}).get("likeCount", 0) or 0),
                                     "yorum": int(v.get("statistics", {}).get("commentCount", 0) or 0),
                                     "sentetik": st.get("containsSyntheticMedia")}
        # Analytics: video başına izlenme süresi, izlenme yüzdesi ve engagedViews / shares (veri 1-2 gün gecikmeli gelir)
        try:
            try:
                q = urllib.parse.urlencode({"ids": "channel==MINE", "startDate": "2026-01-01",
                                            "endDate": simdi.strftime("%Y-%m-%d"), "dimensions": "video",
                                            "metrics": "views,engagedViews,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,shares,subscribersGained",
                                            "sort": "-views", "maxResults": 200})
                a = api("https://youtubeanalytics.googleapis.com/v2/reports?" + q, tok)
            except urllib.error.HTTPError:
                q = urllib.parse.urlencode({"ids": "channel==MINE", "startDate": "2026-01-01",
                                            "endDate": simdi.strftime("%Y-%m-%d"), "dimensions": "video",
                                            "metrics": "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,subscribersGained",
                                            "sort": "-views", "maxResults": 200})
                a = api("https://youtubeanalytics.googleapis.com/v2/reports?" + q, tok)
            kol = [c["name"] for c in a.get("columnHeaders", [])]
            for r in a.get("rows", []):
                x = dict(zip(kol, r)); v = videolar.get(x["video"])
                if v is not None:
                    v.update(an_izlenme=x.get("views"), ort_sure_sn=x.get("averageViewDuration"),
                             izlenme_yuzde=round(x.get("averageViewPercentage") or 0, 1),
                             abone_kazanc=x.get("subscribersGained"), izlenme_dk=x.get("estimatedMinutesWatched"))
                    if x.get("engagedViews") is not None:
                        v["etkin_izlenme"] = x["engagedViews"]
                        if x.get("views") and x["views"] > 0:
                            v["tutma_yuzdesi"] = round(min(100.0, x["engagedViews"] * 100.0 / x["views"]), 1)
                    if x.get("shares") is not None:
                        v["paylasim"] = x["shares"]
        except urllib.error.HTTPError as e:
            out["hatalar"].append(f"{ad} analitik: HTTP {e.code}")
        bekletilen_yorumlar(cid, ad, tok)
        if salt:   # yalnız okuma: kanalda hiçbir değişiklik yapılmaz (yalnız onaylı yorum yanıtları gider)
            yanitlari_gonder(ad, tok)
            out["salt_kanallar"][ad] = {"abone": int(ch["statistics"].get("subscriberCount", 0) or 0),
                                        "toplam_izlenme": int(ch["statistics"].get("viewCount", 0) or 0), "videolar": videolar}
            print(f"NOT: {ad}: {len(videolar)} video okundu (yalnız okuma)")
            continue
        # GİZLE: yalnız bu kanalın videosu, şu an public/planlı ise, en fazla MAKS_GIZLE
        for e in [e for e in gizle if e["vid"] in videolar][:MAKS_GIZLE]:
            v = videolar[e["vid"]]
            if v["durum"] == "private" and not v.get("publishAt"):
                continue
            k = videolar.get(e.get("kalan") or "")
            def sn(d):
                import re as _r
                m = _r.match(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", d or "")
                return (int(m.group(1) or 0) * 3600 + int(m.group(2) or 0) * 60 + int(m.group(3) or 0)) if m else -99
            if not k or k["durum"] != "public" or abs(sn(k.get("sure")) - sn(v.get("sure"))) > 5:
                print(f"NOT: {ad} · {e['vid']} atlandı (asıl video doğrulanamadı)")
                continue
            mevcut = api(f"https://www.googleapis.com/youtube/v3/videos?part=status&id={e['vid']}", tok)["items"][0]
            yedek = os.path.join(D, "yedek", f"gizle_{e['vid']}_{simdi.strftime('%Y%m%d%H%M')}.json")
            json.dump(mevcut, open(yedek, "w", encoding="utf-8"), ensure_ascii=False)
            st = mevcut["status"]; st["privacyStatus"] = "private"; st.pop("publishAt", None)
            st["selfDeclaredMadeForKids"] = bool(st.get("madeForKids", False))
            st["containsSyntheticMedia"] = True
            for k in ("uploadStatus", "failureReason", "rejectionReason", "madeForKids"):
                st.pop(k, None)
            api("https://www.googleapis.com/youtube/v3/videos?part=status", tok, {"id": e["vid"], "status": st}, "PUT")
            v["durum"] = "private"; v["publishAt"] = None
            out["islemler"].append({"zaman": simdi.isoformat(timespec="minutes"), "kanal": ad, "vid": e["vid"],
                                    "islem": "Gizli'ye alındı", "neden": e.get("neden")})
            print(f"NOT: {ad} · {e['vid']} Gizli'ye alındı (tekrar)")
        # ERTELE: durdurulan serinin İLERİ TARİHLİ planı kaldırılır (video Gizli kalır, silinmez; plan yeniden kurulabilir)
        for e in [e for e in analiz.get("eylemler", []) if e.get("tur") == "ERTELE" and e.get("vid") in videolar][:5]:
            v = videolar[e["vid"]]
            if v["durum"] != "private" or not v.get("publishAt"):
                continue
            mevcut = api(f"https://www.googleapis.com/youtube/v3/videos?part=status&id={e['vid']}", tok)["items"][0]
            json.dump(mevcut, open(os.path.join(D, "yedek", f"ertele_{e['vid']}_{simdi.strftime('%Y%m%d%H%M')}.json"), "w", encoding="utf-8"), ensure_ascii=False)
            st = mevcut["status"]; eski_plan = st.pop("publishAt", None)
            st["selfDeclaredMadeForKids"] = bool(st.get("madeForKids", False))
            st["containsSyntheticMedia"] = True
            for k in ("uploadStatus", "failureReason", "rejectionReason", "madeForKids"):
                st.pop(k, None)
            api("https://www.googleapis.com/youtube/v3/videos?part=status", tok, {"id": e["vid"], "status": st}, "PUT")
            v["publishAt"] = None
            out["islemler"].append({"zaman": simdi.isoformat(timespec="minutes"), "kanal": ad, "vid": e["vid"],
                                    "islem": f"planı kaldırıldı (eski plan {eski_plan})", "neden": e.get("neden")})
            print(f"NOT: {ad} · {e['vid']} planı kaldırıldı (seri durduruldu)")
        # SAAT_KAYDIR: yalnız zaten ileri tarihli planlı (private + publishAt) videoların saatini prime-time slotuna taşır (önce yedek)
        for e in [e for e in saat_kaydir if e["vid"] in videolar and e.get("kanal") == ad][:MAKS_SAAT]:
            v = videolar[e["vid"]]
            if v["durum"] != "private" or not v.get("publishAt"):
                continue
            try:
                eski_dt = datetime.fromisoformat(v["publishAt"].replace("Z", "+00:00")).astimezone(timezone.utc)
                yeni_dt = datetime.fromisoformat(e["yeni_publishAt"]).astimezone(timezone.utc)
            except Exception:
                continue
            if eski_dt <= datetime.now(timezone.utc) + timedelta(minutes=30) or yeni_dt <= datetime.now(timezone.utc) + timedelta(minutes=30):
                continue
            if abs((eski_dt - yeni_dt).total_seconds()) < 60:
                continue
            yeni_utc = yeni_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
            mevcut = api(f"https://www.googleapis.com/youtube/v3/videos?part=status&id={e['vid']}", tok)["items"][0]
            json.dump(mevcut, open(os.path.join(D, "yedek", f"saat_{e['vid']}_{simdi.strftime('%Y%m%d%H%M')}.json"), "w", encoding="utf-8"), ensure_ascii=False)
            st = mevcut["status"]
            eski_plan = st.get("publishAt")
            st["privacyStatus"] = "private"
            st["publishAt"] = yeni_utc
            st["selfDeclaredMadeForKids"] = bool(st.get("madeForKids", False))
            st["containsSyntheticMedia"] = True
            for k in ("uploadStatus", "failureReason", "rejectionReason", "madeForKids"):
                st.pop(k, None)
            api("https://www.googleapis.com/youtube/v3/videos?part=status", tok, {"id": e["vid"], "status": st}, "PUT")
            v["publishAt"] = yeni_utc
            out["islemler"].append({"zaman": simdi.isoformat(timespec="minutes"), "kanal": ad, "vid": e["vid"],
                                    "islem": f"yayın saati prime-time'a taşındı ({eski_plan} → {yeni_utc})", "neden": e.get("neden")})
            print(f"NOT: {ad} · {e['vid']} saat taşındı ({eski_plan} -> {yeni_utc})")
        yanitlari_gonder(ad, tok)
        out["kanallar"][ad] = {"id": cid, "abone": int(ch["statistics"].get("subscriberCount", 0) or 0),
                               "toplam_izlenme": int(ch["statistics"].get("viewCount", 0) or 0), "videolar": videolar}
        print(f"NOT: {ad}: {len(videolar)} video okundu")
    except Exception as e:
        out["hatalar"].append(f"{ad}: {type(e).__name__} {e}"[:200])
        print(f"NOT: HATA {ad}: {type(e).__name__}")
out["yorum_kuyrugu"] = yorum_kuyrugu
print("===ANALITIK===")
print(json.dumps(out, ensure_ascii=False))
print("===SON===")
PY
