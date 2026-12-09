#!/bin/bash
# Yalnız okur: Drive'a taşınmayan videoların durumu (ad yazılmaz, yalnız sayı/boyut/yaş).
python3 -I - <<'P'
import glob,json,os,time
def oku(y):
    try: return json.load(open(y,encoding="utf-8"))
    except Exception: return {}
idx=oku("/opt/aesun/havuz/havuz.json"); yt=oku("/opt/aesun/youtube/yuklenen_kuyruk.json")
tt=dict(oku("/opt/aesun/tiktok/yuklenen.json"))
for f in glob.glob("/opt/aesun/tiktok_*/yuklenen.json"): tt.update(oku(f))
ykl={k.lower() for k in yt}; tkl={k.lower() for k in tt}
print(f"NOT: kayıtlar: YouTube {len(yt)} · TikTok {len(tt)} · havuz {len(idx)}")
for d in ["/opt/aesun/havuz/video","/opt/aesun/video_bekleyen","/opt/aesun/youtube/medya"]:
    s={}
    for f in glob.glob(d+"/*"):
        if not os.path.isfile(f): continue
        k=os.path.basename(f).rsplit(".",1)[0]; b=os.path.getsize(f); yas=(time.time()-os.path.getmtime(f))/86400
        dur=idx.get(k,{}).get("durum","havuzda_yok")
        etk=("yt" if k in yt else "yt_harf" if k.lower() in ykl else "")+("+tt" if k in tt or k.lower() in tkl else "")
        key=f"{dur}|{etk or 'kayitsiz'}|{'>30g' if yas>30 else '7-30g' if yas>7 else '<7g'}|{os.path.basename(f).rsplit('.',1)[-1]}"
        a=s.setdefault(key,[0,0]); a[0]+=1; a[1]+=b
    for key,(n,b) in sorted(s.items(),key=lambda x:-x[1][1])[:12]:
        print(f"NOT: {d.split('/opt/aesun/')[1]}: {key}: {n} dosya {b/1073741824:.1f} GB")
P
