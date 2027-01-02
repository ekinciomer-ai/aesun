#!/usr/bin/env python3
"""Çizim Seti kurgu: pafta PNG + anchor JSON -> yakınlaşmalı dikey video (ekran yazısı, kodla müzik).
kullanım: python3 kurgu.py bolum.json [--onizleme] [--ses seslendirme.mp3]"""
import json, sys, subprocess, math, os, numpy as np, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B = json.load(open(sys.argv[1])); ONIZ = '--onizleme' in sys.argv
D = '/mnt/project-files/testit3d'; KR = B.get('kareler_dir', f'{D}/kareler'); OUT = B.get('cikti_dir', f'{D}/video')  # EN: video/en/<konu>.json kareler_en + video/en
W, H, FPS = 1080, 1920, 30
FB = '/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
FM = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
INK=(15,27,45); ACC=(240,138,28); ACCD=(180,90,6)
src, anc = {}, {}
for b in B['bloklar']:
    k=b['kare']
    if k not in src:
        src[k]=Image.open(f"{KR}/{B['onek']}_{k}.png").convert('RGB')
        anc[k]={a['n']:a for a in json.load(open(f"{KR}/{B['onek']}_{k}.json"))}
SW,SH = src[B['bloklar'][0]['kare']].size; S = SW/W   # 2.0

def ikili(b):
    ps=[anc[b['kare']][n] for n in b.get('isaret',[])]
    return len(ps)>1 and all('b0' in p for p in ps) and W/(max(p['b1'] for p in ps)-min(p['b0'] for p in ps)+28)<min(1.3,b.get('z',1.0))
def hedef(b,sira=-1):
    """kamera durumu: (merkez x,y kaynak px, zoom). Etiketler iki yandaysa kamera işaretleri sırayla gezer (sira=0,1..)"""
    if ikili(b): b=dict(b,isaret=[b['isaret'][sira]])
    z=b.get('z',1.0)
    if 'isaret' in b:
        ps=[anc[b['kare']][n] for n in b['isaret']]
        cx=sum(p['x'] for p in ps)/len(ps)*S; cy=sum(p['y'] for p in ps)/len(ps)*S+ SH*0.06/z
        if all('b0' in p for p in ps):  # işaretli etiketlerin yazısı kadraja tam sığsın (gerekirse zoom azalır)
            x0=max(0,min(min(p['b0'],p['x']-30) for p in ps)-14)*S; x1=min(W,max(max(p['b1'],p['x']+30) for p in ps)+14)*S
            z=max(1.0,min(z,SW/(x1-x0)/1.015)); g=SW/2/z/1.015
            yan={p['cx'] for p in ps}; ko=[q for q in anc[b['kare']].values() if q['cx'] in yan]  # aynı yandaki komşu etiketler de kırpılmasın
            y0=max(0,min(q['b0'] for q in ko)-10)*S; y1=min(W,max(q['b1'] for q in ko)+10)*S
            if max(x1,y1)-min(x0,y0)<=2*g: x0,x1=min(x0,y0),max(x1,y1)
            cx=min(max(cx,x1-g),x0+g) if x1-x0<=2*g else (x0+x1)/2
    else: cx,cy=SW/2,SH/2
    hw,hh=SW/2/z,SH/2/z
    return (min(max(cx,hw),SW-hw), min(max(cy,hh),SH-hh), z)

def ease(t): return t*t*(3-2*t)
fb=ImageFont.truetype(FB,50); fm=ImageFont.truetype(FM,24)
def kart(metin):
    """alt yazı kartı: <vurgu> turuncu"""
    parca=re.split(r'(<[^>]+>)',metin); kel=[]
    for p in parca:
        if not p: continue
        v=p.startswith('<'); p=p.strip('<>')
        for w in p.split(' '):
            if not w: continue
            if kel and all(ch in '.,;:!?' for ch in w): kel[-1]=(kel[-1][0]+w,kel[-1][1])
            else: kel.append((w,v))
    satir=[[]]; maxw=880
    for w,v in kel:
        test=' '.join(x for x,_ in satir[-1]+[(w,v)])
        if fb.getlength(test)>maxw and satir[-1]: satir.append([])
        satir[-1].append((w,v))
    lh=62; h=len(satir)*lh+56
    im=Image.new('RGBA',(W,h+20),(0,0,0,0)); d=ImageDraw.Draw(im)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([48,14,W-48,h+6],22,fill=(15,27,45,60))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d.rounded_rectangle([44,4,W-44,h],22,fill=(255,255,255,246),outline=(15,27,45,40),width=2)
    d.rectangle([44+22,4,44+150,10],fill=ACC)
    for i,s in enumerate(satir):
        x=(W-fb.getlength(' '.join(w for w,_ in s)))/2; y=30+i*lh
        for w,v in s:
            d.text((x,y),w,font=fb,fill=ACCD if v else INK); x+=fb.getlength(w+' ')
    return im
def sonkart(satirlar, dark=False):
    im=Image.new('RGB',(W,H),(244,247,251)); d=ImageDraw.Draw(im)
    for x in range(0,W,48): d.line([(x,0),(x,H)],fill=(228,234,243) if x%192 else (214,223,236))
    for y in range(0,H,48): d.line([(0,y),(W,y)],fill=(228,234,243) if y%192 else (214,223,236))
    def sar(f):   # uzun satırı küçültmek yerine alt satıra böl (telefonda okunsun)
        L=[]
        for i,s in enumerate(satirlar):
            q=''
            for w in s.split():
                if q and f.getlength(q+' '+w)>W-130: L.append((q,i)); q=w
                else: q=(q+' '+w).strip()
            L.append((q,i))
        return L
    f1=ImageFont.truetype(FB,76); L=sar(f1); y=900-len(L)*52
    for k,(s,i) in enumerate(L):
        y+=(36 if k and i!=L[k-1][1] else 0); d.text(((W-f1.getlength(s))/2,y),s,font=f1,fill=ACCD if i==len(satirlar)-1 else INK); y+=100
    f2=ImageFont.truetype(FM,34); t=B.get('marka','Kozmos Lab · Çizim Seti')
    d.text(((W-f2.getlength(t))/2,y+70),t,font=f2,fill=(95,110,133))
    return im

# seslendirme (isteğe bağlı): bloklara bölünür, blok süreleri sese göre uzar
SES=None; SON=2.6; SR=44100
def _oku(mp):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',mp,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    v=np.frombuffer(raw,np.float32).astype(float)
    hop=int(0.01*SR); r=np.array([np.sqrt(np.mean(v[i:i+hop]**2)) for i in range(0,max(1,len(v)-hop),hop)])
    on=np.where(r>r.max()*0.01)[0]
    a=max(0,on[0]*hop-int(0.08*SR)); b=min(len(v),(on[-1]+1)*hop+int(0.15*SR))  # uçları kırpmadan, pay bırak
    kj=mp[:-4]+'.json'
    if os.path.exists(kj):  # konuşma tanıma: son kelimeden sonraki anlamsız sesi at (ilk duraklamada kes)
        W=json.load(open(kj)); e=W[-1]['s']; j=int((e+0.25)/0.01); lim=int((e+0.65)/0.01); sus=0
        while j<min(lim,len(r)):
            sus=sus+1 if r[j]<r.max()*0.03 else 0
            if sus>=12: break
            j+=1
        b=min(b,(j+1)*hop+int(0.05*SR)); on=on[on*hop<b]
    # 0,45 sn'den uzun iç sessizlikleri 0,35 sn'ye indir (kesmeden, sessiz kısımdan çıkarır)
    sil=r<=r.max()*0.03; keep=np.ones(len(v),bool); j=on[0]
    while j<on[-1]:
        if sil[j]:
            e=j
            while e<on[-1] and sil[e]: e+=1
            if (e-j)*0.01>0.45: keep[(j+12)*hop:(e-23)*hop]=False
            j=e
        else: j+=1
    keep[:a]=True; keep[b:]=True; v=v[keep]; b-= (~keep).sum()
    x=v[a:b].copy(); f=int(0.01*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); return x
if '--parcalar' in sys.argv:  # cümle başına ayrı ses: <dizin>/b00.mp3 ... b99.mp3
    pd=sys.argv[sys.argv.index('--parcalar')+1]
    SES=[_oku(f"{pd}/b{k:02d}.mp3") for k in range(len(B['bloklar']))]+[_oku(f"{pd}/b99.mp3")]
    for b,x in zip(B['bloklar'],SES): b['sure']=round(max(b['sure'],len(x)/SR+0.95),2)
    SON=max(2.6,len(SES[-1])/SR+1.2)
    print('ses parçaları:',[round(len(x)/SR,1) for x in SES])
elif '--ses' in sys.argv:
    mp=sys.argv[sys.argv.index('--ses')+1]
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',mp,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    v=np.frombuffer(raw,np.float32).astype(float)
    hop=int(0.02*SR); rms=np.array([np.sqrt(np.mean(v[i:i+hop]**2)) for i in range(0,len(v)-hop,hop)])
    konus=rms>max(rms.max()*0.04,1e-4)
    seg=[]; i=0
    while i<len(konus):
        if konus[i]:
            j=i
            while j<len(konus) and konus[j]: j+=1
            seg.append([i,j]); i=j
        else: i+=1
    seg=[x for x in seg if x[1]-x[0]>=6]  # 0,12 sn altı tıkırtıları at
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'ses')); from metin_uret import temiz
    L=[len(temiz(b['yazi'])) for b in B['bloklar']]+[len(' '.join(B['son']))]
    P=len(L); m=len(seg)
    if m<P: raise SystemExit(f'ses parçası az: {m} < {P}')
    # DP: m konuşma parçasını P bloğa ardışık böl; süre metin uzunluğuna orantılı olsun, uzun boşluklar sınır olsun
    konus_top=sum(x[1]-x[0] for x in seg)*hop/SR; kk=konus_top/sum(L)
    gap=[(seg[i+1][0]-seg[i][1])*hop/SR for i in range(m-1)]
    INF=1e18; dp=[[INF]*(m+1) for _ in range(P+1)]; geri=[[0]*(m+1) for _ in range(P+1)]; dp[0][0]=0
    for p in range(1,P+1):
        for e in range(p,m+1):
            for s0 in range(p-1,e):
                if dp[p-1][s0]>=INF: continue
                sure=sum(seg[q][1]-seg[q][0] for q in range(s0,e))*hop/SR
                c=dp[p-1][s0]+(sure-kk*L[p-1])**2-(4*gap[s0-1] if s0>0 else 0)
                if c<dp[p][e]: dp[p][e]=c; geri[p][e]=s0
    sin=[]; e=m
    for p in range(P,0,-1): s0=geri[p][e]; sin.append((s0,e)); e=s0
    parca=[(seg[a][0]*hop,seg[b-1][1]*hop) for a,b in reversed(sin)]
    SES=[v[a:b] for a,b in parca]
    for b,x in zip(B['bloklar'],SES): b['sure']=round(max(b['sure'],len(x)/SR+0.75),2)
    SON=max(2.6,len(SES[-1])/SR+1.0)
    print('ses parçaları:',[round(len(x)/SR,1) for x in SES])
# zaman çizelgesi
bl=B['bloklar']; T=[0]
for b in bl: T.append(T[-1]+b['sure'])
TOT=T[-1]+SON; N=int(TOT*FPS)
kartlar=[kart(b['yazi']) for b in bl]; son=sonkart(B['son'])
olaylar=[]  # ses için
def durum(i_b, u):
    """blok içinde u(0..1): önceki hedeften bu hedefe geçiş ilk 0.9 sn"""
    b=bl[i_b]; h1=hedef(b,0)
    gecis=min(0.9,b['sure']*0.3)/b['sure']
    yeni = i_b==0 or bl[i_b-1]['kare']!=b['kare']
    if yeni: h0=h1
    else: h0=hedef(bl[i_b-1])
    e=ease(min(u/gecis,1)); lz=math.log(h0[2])+(math.log(h1[2])-math.log(h0[2]))*e
    x,y=h0[0]+(h1[0]-h0[0])*e, h0[1]+(h1[1]-h0[1])*e
    if ikili(b):  # sıradaki işarete kay
        m=len(b['isaret'])
        for j in range(1,m):
            h=hedef(b,j); q=ease(min(max((u-j/m+0.04)/(0.8/b['sure']),0),1)); x+=(h[0]-x)*q; y+=(h[1]-y)*q; lz+=(math.log(h[2])-lz)*q
    z=math.exp(lz)*(1+0.015*u)  # hafif sürüklenme
    return (x,y,z), e
def kare_ciz(i_b,u):
    b=bl[i_b]; (cx,cy,z),e=durum(i_b,u); im=src[b['kare']]; z=max(z,1.0)
    hw,hh=SW/2/z,SH/2/z; cx=min(max(cx,hw),SW-hw); cy=min(max(cy,hh),SH-hh)
    fr=im.resize((W,H),Image.BILINEAR,box=(cx-hw,cy-hh,cx+hw,cy+hh)).convert('RGBA')
    d=ImageDraw.Draw(fr)
    if 'isaret' in b and e>0.6:
        a=min((e-0.6)/0.4,1)
        for n in b['isaret']:
            p=anc[b['kare']][n]; px=(p['x']*S-(cx-hw))*W/(2*hw); py=(p['y']*S-(cy-hh))*H/(2*hh)
            ph=(u*b['sure']*1.6)%1; r=18+ph*34
            d.ellipse([px-r,py-r,px+r,py+r],outline=ACC+(int(255*a*(1-ph)),),width=5)
            d.ellipse([px-12,py-12,px+12,py+12],outline=ACC+(int(255*a),),width=5)
    # kart: yukarı kayarak gelir
    k=kartlar[i_b]; t=u*b['sure']; ka=min(t/0.35,1); kc=ease(ka)
    y=int(H-k.size[1]-150+(1-kc)*40)
    if ka>0:
        kk=k.copy(); kk.putalpha(Image.eval(k.getchannel('A'),lambda v:int(v*kc))); fr.alpha_composite(kk,(0,y))
    return fr.convert('RGB')

oran=(480,854) if ONIZ else (W,H)
ad=B['cikti']+('_onizleme_480p' if ONIZ else '')
vid=f'/tmp/{ad}_v.mp4'
ff=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{oran[0]}x{oran[1]}','-r',str(FPS),'-i','-',
    '-c:v','libx264','-pix_fmt','yuv420p','-crf','20' if not ONIZ else '26','-preset','medium',vid],stdin=subprocess.PIPE)
onceki=None
for f in range(N):
    t=f/FPS
    if t>=T[-1]:
        u=(t-T[-1])/0.5; fr=son if u>=1 else Image.blend(onceki,son,ease(u))
    else:
        i=max(j for j in range(len(bl)) if T[j]<=t); u=(t-T[i])/bl[i]['sure']
        fr=kare_ciz(i,u)
        # kare değişiminde 0.4 sn çapraz geçiş
        if i>0 and bl[i-1]['kare']!=bl[i]['kare'] and t-T[i]<0.4:
            fr=Image.blend(kare_ciz(i-1,1.0),fr,ease((t-T[i])/0.4))
        onceki=fr
    if oran!=(W,H): fr=fr.resize(oran,Image.LANCZOS)
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait()

# ---- ses: kodla müzik (ambient pad + nabız) + geçiş vuruşları
sr=44100; n=int(TOT*sr); tt=np.arange(n)/sr; a=np.zeros(n)
akor=[[110,164.8,220,277.2],[98,146.8,196,246.9],[87.3,130.8,174.6,220],[98,146.8,196,293.7]]
for i,ch in enumerate(akor*8):
    s0=i*4.0
    if s0>TOT: break
    m=(tt>=s0)&(tt<s0+4.6); x=tt[m]-s0; env=np.minimum(x/1.2,1)*np.minimum((4.6-x)/1.2,1)
    for fq in ch: a[m]+=0.05*env*(np.sin(2*np.pi*fq*x)+0.3*np.sin(2*np.pi*fq*2.003*x))
for k in np.arange(0,T[-1],0.5):  # yumuşak saat tıkı
    i0=int(k*sr); L=int(0.05*sr); e=np.exp(-np.arange(L)/(0.008*sr)); a[i0:i0+L]+=0.035*e*np.sin(2*np.pi*1800*np.arange(L)/sr)
for i,b in enumerate(bl):  # her blok başında yumuşak "tık-ding"
    i0=int(T[i]*sr); L=int(0.6*sr); x=np.arange(L)/sr
    fq=880 if 'isaret' in b else 660
    a[i0:i0+L]+=0.08*np.exp(-x*7)*np.sin(2*np.pi*fq*x)
    if i>0 and bl[i-1]['kare']!=b['kare']:  # whoosh
        L=int(0.5*sr); nz=np.random.default_rng(i).standard_normal(L); e=np.sin(np.pi*np.arange(L)/L)**2
        j0=max(0,i0-L//2); a[j0:j0+L]+=0.06*e*np.convolve(nz,np.ones(30)/30,'same')
i0=int(T[-1]*sr); x=np.arange(int(2*sr))/sr
for fq in (523.3,659.3,784): a[i0:i0+len(x)]+=0.06*np.exp(-x*2)*np.sin(2*np.pi*fq*x)
a[-int(1.5*sr):]*=np.linspace(1,0,int(1.5*sr))
a=a/np.max(np.abs(a))*0.8
if SES:
    a*=0.32; vo=np.zeros(n)
    for i,x in enumerate(SES):
        i0=int(((T[i] if i<len(bl) else T[-1])+(0.3 if i<len(bl) else 0.35))*sr); x=x[:max(0,n-i0)]; vo[i0:i0+len(x)]+=x
    vo=vo/np.max(np.abs(vo))*0.92; a=a+vo; a=a/max(1,np.max(np.abs(a))/0.97)
st=np.stack([a,a*0.97],1)
import wave
with wave.open(f'/tmp/{ad}.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st*32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',vid,'-i',f'/tmp/{ad}.wav','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',f'{OUT}/{ad}.mp4'],check=True)
json.dump({'T':T,'yazi':[b['yazi'] for b in bl],'son':B['son'],'ses_bas':0.3},open(f'{OUT}/zaman/{ad}.json','w'),ensure_ascii=False)
print('ok', f'{OUT}/{ad}.mp4', round(TOT,1),'sn')
