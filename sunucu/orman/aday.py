# Pixabay aday panosu: her sahne için sorgu başına en çok 8 aday, küçük resim panosu (4x4). Anahtar günlüğe basılmaz.
import json, os, urllib.request, urllib.parse, subprocess, sys
KOK=os.environ["KOK"]; key=os.environ["PIX"]
S=json.load(open(sys.argv[1],encoding="utf-8"))["sahneler"]
YASAK=("ai","ai generated","ai-generated","generated","generative","artificial intelligence","midjourney","render","3d","cgi","animation","animated","digital art","illustration")
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64)"}
def al(url,yol):
    with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60) as r, open(yol,"wb") as f: f.write(r.read())
os.makedirs(f"{KOK}/pano",exist_ok=True); tum={}
for s in S:
    gor=set(); ad=[]
    for q in s["q"]:
        u="https://pixabay.com/api/videos/?"+urllib.parse.urlencode({"key":key,"q":q,"per_page":30,"safesearch":"true","order":"popular"})
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60) as r: hits=json.load(r).get("hits",[])
        except Exception as e:
            print("NOT: arama hatası",s["id"],q,type(e).__name__); continue
        n=0
        for h in hits:
            tags=[t.strip().lower() for t in h.get("tags","").split(",")]
            if h["id"] in gor or any(t in YASAK for t in tags) or h.get("duration",0)<5: continue
            v=h["videos"].get("large") or {}
            if not v.get("url") or v.get("width",0)<1920: v=h["videos"].get("medium") or {}
            if not v.get("url") or v.get("width",0)<1280: continue
            gor.add(h["id"]); ad.append({"id":h["id"],"q":q,"tags":h.get("tags"),"sure":h["duration"],"w":v["width"],"h":v["height"],"url":v["url"],"sayfa":h.get("pageURL"),"yazar":h.get("user"),"thumb":v.get("thumbnail")}); n+=1
            if n>=8: break
    ad=ad[:16]; tum[s["id"]]=ad
    kl=f"{KOK}/k_{s['id']}"; os.makedirs(kl,exist_ok=True); ok=[]
    for i,a in enumerate(ad):
        p=f"{kl}/{i:02d}.jpg"
        try: al(a["thumb"],p); ok.append(p)
        except Exception: pass
    if ok:
        # her küçük resme sıra numarası yaz
        lst=[]
        for i,p in enumerate(ok):
            o=p.replace(".jpg","n.jpg")
            subprocess.call(["ffmpeg","-v","error","-y","-i",p,"-vf",f"scale=400:225:force_original_aspect_ratio=increase,crop=400:225,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='{i}':x=8:y=6:fontsize=40:fontcolor=yellow:box=1:boxcolor=black@0.6",o]); lst.append(o)
        while len(lst)%4: lst.append(lst[-1])
        args=[]
        for p in lst: args+=["-i",p]
        subprocess.call(["ffmpeg","-v","error","-y"]+args+["-filter_complex","".join(f"[{i}:v]" for i in range(len(lst)))+f"xstack=inputs={len(lst)}:layout="+"|".join(f"{(i%4)*400}_{(i//4)*225}" for i in range(len(lst)))+"[v]","-map","[v]","-q:v","4",f"{KOK}/pano/{s['id']}.jpg"])
    print("NOT:",s["id"],len(ad),"aday")
json.dump(tum,open(f"{KOK}/pano/aday.json","w"),ensure_ascii=False,indent=0)
