#!/bin/bash
# Yolu Seç tutan Shorts → EN/ES sürüm hazırlığı, aşama 1: sunucudaki kaynak videoları bul, bant ölçülerini çıkar.
D=/opt/aesun/youtube
python3 - "$D" <<'PY'
import json,os,sys,subprocess,glob
D=sys.argv[1]
vids="aQopHoTKWmY MgVVmlOIbqg drGxUp2q_Z4 yQpxOfPAmak 83S1mTZv-4Y xCyg5SRVhAI 7XKKSTTFVyU dRFfcFH4R10 4FmdQp0enTo zdVnvcYQ28U g_e4eqzsgwk tafduQgN3Xc k8hr2B55jSk".split()
k=json.load(open(os.path.join(D,"yuklenen_kuyruk.json"),encoding="utf-8"))
ters={v.get("vid"):kod for kod,v in k.items() if isinstance(v,dict)}
for vid in vids:
    kod=ters.get(vid)
    adaylar=[p for p in ([os.path.join(D,"medya",f"{kod}.mp4")] if kod else [])+glob.glob(f"/opt/aesun/video_bekleyen/*{vid}*.mp4")+glob.glob(f"/opt/aesun/**/*{kod or vid}*.mp4",recursive=True) if os.path.exists(p)]
    if not adaylar:
        print(f"NOT: {vid} kod={kod} KAYNAK YOK"); continue
    p=adaylar[0]
    try:
        o=subprocess.run(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height:format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout.split()
        c=subprocess.run(["ffmpeg","-v","info","-ss","3","-t","6","-i",p,"-vf","cropdetect=24:2:0","-f","null","-"],capture_output=True,text=True).stderr
        crop=[l.split("crop=")[-1] for l in c.splitlines() if "crop=" in l][-1:] 
        print(f"NOT: {vid} kod={kod} yol={p} boyut={' '.join(o)} crop={crop}")
    except Exception as e:
        print(f"NOT: {vid} kod={kod} yol={p} hata {e}")
PY
