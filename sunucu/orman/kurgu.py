# Kozmos Lab · Türkiye ormanları kurgu motoru (yalnız stdlib + ffmpeg). Kullanım: kurgu.py plan.json
# Çekimler tek tek basılır (bellek ~2,5 GB), en son yeniden kodlamadan birleştirilir; ses ayrı karıştırılıp eklenir.
import json, os, sys, subprocess, urllib.request, urllib.parse, hashlib
P=json.load(open(sys.argv[1],encoding="utf-8")); KOK=os.environ["KOK"]; SRC=os.environ["SRC"]  # SRC: depo içi sunucu/orman
W,H,FPS=P["W"],P["H"],30; AD=P["ad"]
os.makedirs(f"{KOK}/klip",exist_ok=True); os.makedirs(f"{KOK}/harita",exist_ok=True); IS=f"{KOK}/is_{AD}"; os.makedirs(IS,exist_ok=True)
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64)"}
def ff(*a): subprocess.check_call(["ffmpeg","-v","error","-y",*a])
def sure(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]).decode())
def indir(url,yol):
    if os.path.exists(yol) and os.path.getsize(yol)>1000: return
    with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=300) as r, open(yol+".tmp","wb") as f: f.write(r.read())
    os.replace(yol+".tmp",yol)
# 1) klipler
for kid,url in P["klipler"].items(): indir(url,f"{KOK}/klip/{kid}.mp4")
print("NOT: klipler hazır",len(P["klipler"]))
# 2) harita zeminleri (NASA GIBS kabartma + Copernicus HRL orman tipi 2018)
def wms(base,params,yol):
    if os.path.exists(yol) and os.path.getsize(yol)>5000: return
    indir(base+"?"+urllib.parse.urlencode(params),yol)
for hk,h in P.get("haritalar",{}).items():
    bb=",".join(str(x) for x in h["bbox"]); w,hh=h["px"]
    zem=f"{KOK}/harita/{hk}_zemin.jpg"; orm=f"{KOK}/harita/{hk}_orman.png"
    wms("https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi",{"SERVICE":"WMS","REQUEST":"GetMap","VERSION":"1.1.1","LAYERS":"BlueMarble_ShadedRelief_Bathymetry","STYLES":"","SRS":"EPSG:4326","BBOX":bb,"WIDTH":w,"HEIGHT":hh,"FORMAT":"image/jpeg"},zem)
    if h.get("orman") and not (os.path.exists(orm) and os.path.getsize(orm)>5000):
        # Copernicus ImageServer büyük isteklerde 503 verebiliyor: 4x4 parça + yeniden deneme, sonra birleştir
        import time
        x0,y0,x1,y1=h["bbox"]; n=4; pw,ph=w//n,hh//n; par=[]
        for j in range(n):
            for i in range(n):
                b=(x0+(x1-x0)*i/n, y1-(y1-y0)*(j+1)/n, x0+(x1-x0)*(i+1)/n, y1-(y1-y0)*j/n); yol=f"{KOK}/harita/{hk}_o_{j}{i}.png"
                for dene in range(6):
                    try:
                        wms("https://image.discomap.eea.europa.eu/arcgis/services/GioLandPublic/HRL_ForestType_2018/ImageServer/WMSServer",{"SERVICE":"WMS","REQUEST":"GetMap","VERSION":"1.1.1","LAYERS":"HRL_ForestType_2018:FTY_MosaicSymbology","STYLES":"","SRS":"EPSG:4326","BBOX":",".join(str(v) for v in b),"WIDTH":pw,"HEIGHT":ph,"FORMAT":"image/png","TRANSPARENT":"TRUE"},yol); break
                    except Exception as e:
                        print("orman parçası yeniden",j,i,type(e).__name__,flush=True); time.sleep(5+dene*5)
                else: raise SystemExit("NOT: HATA Copernicus orman katmanı alınamadı")
                par.append(yol)
        g=[]; [g.extend(["-i",p]) for p in par]
        lay="|".join(f"{(k%n)*pw}_{(k//n)*ph}" for k in range(n*n))
        ff(*g,"-filter_complex","".join(f"[{k}:v]format=rgba[p{k}];" for k in range(n*n))+"".join(f"[p{k}]" for k in range(n*n))+f"xstack=inputs={n*n}:layout={lay}:fill=0x00000000,format=rgba[v]","-map","[v]","-frames:v","1",orm)
print("NOT: haritalar hazır")
RENK="eq=contrast=1.06:saturation=1.12:brightness=0.0,vignette=PI/6"
def zoomvf(z0,z1,n):
    ze=f"({z0}+({z1}-{z0})*n/{max(n-1,1)})"
    return (f"scale=w='trunc({W}*{ze}/2)*2':h='trunc({H}*{ze}/2)*2':eval=frame:flags=bicubic,crop={W}:{H}:'(iw-{W})/2':'(ih-{H})/2'")
# 3) çekimler
ASS=f"{SRC}/{P['altyazi']}" if P.get("altyazi") else None; FONT=f"{SRC}/font"
liste=[]
for i,c in enumerate(P["cekimler"]):
    n=round(c["sure"]*FPS); out=f"{IS}/c{i:03d}.mp4"
    imza=hashlib.md5((json.dumps(c,sort_keys=True)+json.dumps([k for k in P.get("kaplama",[]) if k["bas"]<c["bas"]+c["sure"] and k["bas"]+k["sure"]>c["bas"]],sort_keys=True)+str(os.path.getmtime(ASS) if ASS else "")+json.dumps([W,H])).encode()).hexdigest()[:10]
    if os.path.exists(out) and open(out+".imza").read()==imza if os.path.exists(out+".imza") else False:
        liste.append(out); continue
    z0,z1=c.get("zoom",[1.0,1.06])
    if c["tur"]=="klip":
        src=f"{KOK}/klip/{c['klip']}.mp4"; L=sure(src); k0=min(c.get("k0",0),max(0,L-1)); hiz=1.0
        if L-k0<c["sure"]: hiz=max((L-k0)/c["sure"],1/1.6); k0=max(0,L-c["sure"]*hiz)
        cx=c.get("cx",0.5)
        g=["-ss",str(k0),"-i",src]; v0=(f"[0:v]setpts=(PTS-STARTPTS)/{hiz},fps={FPS},tpad=stop_mode=clone:stop_duration=30,scale={W}:{H}:force_original_aspect_ratio=increase,"
            f"crop={W}:{H}:'max(0,min(iw-{W},iw*{cx}-{W}/2))':'(ih-{H})/2',{zoomvf(z0,z1,n)},{RENK},setsar=1[b]")
        if c.get("bulanik"): v0=v0[:-3]+f",boxblur=18:2,eq=brightness=-0.22[b]"
    elif c["tur"]=="harita":
        hk=c["harita"]; zem=f"{KOK}/harita/{hk}_zemin.jpg"; orm=f"{KOK}/harita/{hk}_orman.png"
        g=["-loop","1","-framerate",str(FPS),"-i",zem]; fc="[0:v]eq=saturation=0.75:brightness=-0.06[z]"; last="z"; k=1
        if c.get("orman"):
            g+=["-loop","1","-framerate",str(FPS),"-i",orm]; a0=c.get("orman_gir",0.8)
            fc+=f";[{k}:v]format=rgba,fade=t=in:st={a0}:d=1.5:alpha=1[o];[{last}][o]overlay=0:0[zo]"; last="zo"; k+=1
        if c.get("etiket"):
            g+=["-loop","1","-framerate",str(FPS),"-i",f"{SRC}/{c['etiket']}"]; a1=c.get("etiket_gir",1.5)
            fc+=f";[{k}:v]format=rgba,fade=t=in:st={a1}:d=0.8:alpha=1[e];[{last}][e]overlay=0:0[ze]"; last="ze"; k+=1
        pan=c.get("pan",[0.5,0.5])  # hedef merkez (oran)
        fc+=(f";[{last}]scale=w='max({2*W},{2*H}*iw/ih)':h=-2,fps={FPS},zoompan=z='{z0}+({z1}-{z0})*on/{max(n-1,1)}':x='max(0,min(iw-iw/zoom,iw*{pan[0]}-iw/zoom/2))':y='max(0,min(ih-ih/zoom,ih*{pan[1]}-ih/zoom/2))':d=1:s={W}x{H}:fps={FPS},setsar=1[b]")
        v0=fc
    elif c["tur"]=="duz":
        g=["-f","lavfi","-i",f"color=c={c.get('renk','0x0b1a12')}:s={W}x{H}:r={FPS}"]; v0="[0:v]setsar=1[b]"
    # kaplamalar (bu çekimin zamanına düşenler)
    kap=[k for k in P.get("kaplama",[]) if k["bas"]<c["bas"]+c["sure"]-0.01 and k["bas"]+k["sure"]>c["bas"]+0.01]
    fc=v0; last="b"; base_in=g.count("-i")
    for j,k in enumerate(kap):
        g+=["-loop","1","-framerate",str(FPS),"-i",f"{SRC}/{k['png']}"]
        s=max(0,k["bas"]-c["bas"]); e=min(c["sure"],k["bas"]+k["sure"]-c["bas"]); fi=min(0.5,(e-s)/3)
        x,y=k.get("xy",[0,0])
        fc+=(f";[{base_in+j}:v]format=rgba,fade=t=in:st={s}:d={fi}:alpha=1,fade=t=out:st={e-fi}:d={fi}:alpha=1[k{j}];"
             f"[{last}][k{j}]overlay={x}:{y}:enable='between(t,{s},{e})'[v{j}]"); last=f"v{j}"
    if P.get("filigran"):
        g+=["-loop","1","-framerate",str(FPS),"-i",f"{SRC}/{P['filigran']}"]
        fc+=f";[{last}][{g.count('-i')-1}:v]overlay=0:0[fg]"; last="fg"
    if ASS:
        fc+=f";[{last}]setpts=PTS+{c['bas']}/TB,ass='{ASS}':fontsdir='{FONT}',setpts=PTS-STARTPTS[as]"; last="as"
    ff(*g,"-filter_complex",fc,"-map",f"[{last}]","-frames:v",str(n),"-an","-r",str(FPS),"-c:v","libx264","-preset","medium","-crf","19","-pix_fmt","yuv420p",out)
    open(out+".imza","w").write(imza); liste.append(out); print("çekim",i,c["tur"],c.get("klip",""),f"{c['sure']:.2f}s",flush=True)
open(f"{IS}/liste.txt","w").write("".join(f"file '{p}'\n" for p in liste))
ff("-f","concat","-safe","0","-i",f"{IS}/liste.txt","-c","copy",f"{IS}/goruntu.mp4")
# 4) ses: anlatım parçaları + müzik (anlatım altında kısılır)
T=P["sure"]; ins=[]; fl=[]
for j,s in enumerate(P["ses"]):
    ins+=["-i",f"{SRC}/{s['dosya']}"]; d=int(s["bas"]*1000); fl.append(f"[{j}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={d}|{d}[a{j}]")
nj=len(P["ses"]); ins+=["-i",f"{SRC}/{P['muzik']}"]
fc=";".join(fl)+f";{''.join(f'[a{j}]' for j in range(nj))}amix=inputs={nj}:normalize=0,apad=whole_dur={T}[nar];[nar]asplit[n1][n2];"
fc+=f"[{nj}:a]aresample=48000,aloop=loop=-1:size=2e9,atrim=0:{T},volume={P.get('muzik_db',-6)}dB,afade=t=out:st={T-3}:d=3[m];"
fc+="[m][n1]sidechaincompress=threshold=0.03:ratio=8:attack=80:release=900[md];[n2][md]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[out]"
ff(*ins,"-filter_complex",fc,"-map","[out]","-t",str(T),"-c:a","aac","-b:a","192k",f"{IS}/ses.m4a")
os.makedirs(f"{KOK}/cikti",exist_ok=True); son=f"{KOK}/cikti/{P['dosya']}.mp4"
ff("-i",f"{IS}/goruntu.mp4","-i",f"{IS}/ses.m4a","-map","0:v","-map","1:a","-c","copy","-shortest","-movflags","+faststart",son)
ow=480 if W>H else 360
ff("-i",son,"-vf",f"scale={ow}:-2","-c:v","libx264","-crf","28","-preset","veryfast","-c:a","aac","-b:a","96k","-movflags","+faststart",f"{KOK}/cikti/{P['dosya']}_onizleme.mp4")
# kontrol panosu: 12 kare
ts=[T*(k+0.5)/12 for k in range(12)]
for k,t in enumerate(ts): ff("-ss",str(t),"-i",son,"-frames:v","1","-vf",f"scale={480 if W>H else 270}:-2",f"{IS}/kk{k:02d}.jpg")
ff("-pattern_type","glob","-i",f"{IS}/kk*.jpg","-vf","tile=4x3",f"{KOK}/cikti/{P['dosya']}_pano.jpg")
print("NOT:",P["dosya"],f"{sure(son):.1f} sn",f"{os.path.getsize(son)/1e6:.0f} MB")
