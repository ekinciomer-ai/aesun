#!/bin/bash
# Salt okunur: Düğüm serisi 7 günlük rapor verisi (Data API + Analytics API). Kanal kimliği / hesap bilgisi yazdırılmaz.
set -euo pipefail
D=/opt/aesun/youtube
python3 - "$D" <<'PY'
import json, os, sys, glob, urllib.request, urllib.parse, datetime
D = sys.argv[1]
IDS = {"TTUcPCFWCSw": "01_IZBARCO", "8AG4U8Axw14": "02_SEKIZ", "1qqzWjbCS84": "03_KAZIK", "cKG1LDw-Rdw": "04_CAMADAN"}
ist = json.load(open(os.path.join(D, "istemci.json"), encoding="utf-8"))
def get(url, tok):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"Authorization": f"Bearer {tok}"}), timeout=40))
tok = None
for f in sorted(glob.glob(os.path.join(D, "kanallar", "*.json"))):
    try:
        t = json.load(open(f, encoding="utf-8"))
        b = urllib.parse.urlencode({"client_id": ist["client_id"], "client_secret": ist["client_secret"], "refresh_token": t["refresh_token"], "grant_type": "refresh_token"}).encode()
        tk = json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=b), timeout=30))["access_token"]
        ch = get("https://www.googleapis.com/youtube/v3/channels?part=snippet,contentDetails,statistics&mine=true", tk)["items"][0]
        if "Nasıl Yapıldı" in ch["snippet"]["title"] or "Nasil Yapildi" in ch["snippet"]["title"]:
            tok = tk; kanal = ch; break
    except Exception as e:
        pass
if not tok:
    print("NOT: HATA kanal anahtari bulunamadi"); sys.exit(0)
s = kanal["statistics"]
print(f"NOT: KANAL abone={s.get('subscriberCount')} video={s.get('videoCount')} toplam_izlenme={s.get('viewCount')}")
r = get("https://www.googleapis.com/youtube/v3/videos?part=status,statistics,snippet,contentDetails&id=" + ",".join(IDS), tok)
for v in r.get("items", []):
    st = v["statistics"]
    print(f"NOT: VIDEO {IDS[v['id']]} durum={v['status'].get('privacyStatus')} yay={v['snippet'].get('publishedAt','')[:16]} sure={v['contentDetails'].get('duration')} izlenme={st.get('viewCount')} begeni={st.get('likeCount')} yorum={st.get('commentCount')}")
# karşılaştırma: kanalın son yüklemeleri
up = kanal["contentDetails"]["relatedPlaylists"]["uploads"]
pl = get(f"https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults=40&playlistId={up}", tok)
vids = [i["contentDetails"]["videoId"] for i in pl.get("items", [])]
if vids:
    vv = get("https://www.googleapis.com/youtube/v3/videos?part=statistics,snippet,status&id=" + ",".join(vids), tok)
    for v in vv.get("items", []):
        if v["status"].get("privacyStatus") != "public": continue
        t = v["snippet"]["title"][:48].replace("\n", " ")
        print(f"NOT: KIYAS yay={v['snippet']['publishedAt'][:10]} izlenme={v['statistics'].get('viewCount')} begeni={v['statistics'].get('likeCount')} | {t}")
# yorumlar
for vid, kod in IDS.items():
    try:
        c = get(f"https://www.googleapis.com/youtube/v3/commentThreads?part=snippet&maxResults=50&videoId={vid}&textFormat=plainText", tok)
        for it in c.get("items", []):
            tx = it["snippet"]["topLevelComment"]["snippet"]["textDisplay"].replace("\n", " ")[:160]
            print(f"NOT: YORUM {kod} | {tx}")
    except Exception as e:
        print(f"NOT: YORUM {kod} alinamadi {type(e).__name__}")
# Analytics
bugun = datetime.date.today().isoformat()
def an(params):
    q = urllib.parse.urlencode(dict({"ids": "channel==MINE", "startDate": "2026-12-15", "endDate": bugun}, **params))
    return get("https://youtubeanalytics.googleapis.com/v2/reports?" + q, tok)
for vid, kod in IDS.items():
    try:
        a = an({"metrics": "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,likes,comments,shares,subscribersGained", "filters": f"video=={vid}"})
        hd = [h["name"] for h in a["columnHeaders"]]; rows = a.get("rows") or [[0]*len(hd)]
        print(f"NOT: ANALIZ {kod} " + " ".join(f"{h}={x}" for h, x in zip(hd, rows[0])))
        tr = an({"metrics": "views", "dimensions": "insightTrafficSourceType", "filters": f"video=={vid}", "sort": "-views"})
        print(f"NOT: TRAFIK {kod} " + " ".join(f"{r[0]}={r[1]}" for r in (tr.get("rows") or [])))
    except urllib.error.HTTPError as e:
        print(f"NOT: ANALIZ {kod} HTTP {e.code} {e.read().decode()[:160]}")
try:
    a = an({"metrics": "views,averageViewPercentage,subscribersGained", "dimensions": "video", "sort": "-views", "maxResults": "25"})
    for r in a.get("rows") or []:
        print(f"NOT: KANAL_ANALIZ video={'DUGUM_'+IDS[r[0]] if r[0] in IDS else 'diger'} izlenme={r[1]} ort_yuzde={r[2]} abone={r[3]}")
except urllib.error.HTTPError as e:
    print(f"NOT: KANAL_ANALIZ HTTP {e.code}")
PY
