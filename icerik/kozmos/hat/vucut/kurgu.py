"""kurgu.py BOLUM DIL KAYNAK(dizin: v1.mp4.. + etiket.json) CIKTI GENISLIK [t1,t2,... deneme kareleri]
SES dizini: $SES/<BOLUM>/{v1_en_0.wav ...}; kare sayıları: $SES/<BOLUM>/kareler_{tr,en}.json (tr_ses.py yazar)."""
import sys,json,subprocess,os,re,numpy as np,cv2,soundfile as sf
from PIL import Image,ImageDraw,ImageFont
from scipy.signal import resample_poly,butter,sosfilt
BOL,D,SRC,OUT,GW=sys.argv[1:5]+[int(sys.argv[5])];TEST=[float(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else None
H=os.path.dirname(os.path.abspath(__file__));SD=os.environ.get('SES','/home/user/v/ses')+'/'+BOL;B=json.load(open(f'{H}/bolum/{BOL}.json'));SH=B['sahneler'];K=json.load(open(f'{SD}/kareler_{D}.json'));S=list(K);E=json.load(open(SRC+'/etiket.json'))
GH=GW*16//9;U=GW/1080;FPS=30;F=.22;TR=D=='tr'   # F: sahne geçişi
T={};t=0
for s in S:T[s]=t;t+=K[s]/30-F
DUR=t+F;NF=int(round(DUR*FPS));KIS={'B on iki':'B12','B twelve':'B12','kırk üç derecede':"43 °C'de",'forty-three degrees Celsius':'43 °C',' te hücre':' T hücre','Be hücre':'B hücre','yüzde on beş ile otuz':'%15 ile 30','yüzde kırktan':"%40'tan",'fifteen to thirty percent':'15 to 30%','forty percent':'40%','U V B':'UVB','U V A':'UVA','D N A':'DNA','yüzde doksan yedisini':"%97'sini",'em tor':'mTOR','em-tor':'mTOR','yüz on ikiyi':"112'yi",'iki bin dörtte':"2004'te",'iki bin dört yılında':'2004 yılında','two thousand four':'2004','two thousand and four':'2004','yüz elli dört parmağın yüz yirmi dördü':"154 parmağın 124'ü",'one hundred fifty-four':'154','one hundred twenty-four':'124','One hundred twenty-four':'124','Otuz ile doksan dakikada':'30 ile 90 dakikada'}
def ekranla(q):
    for a,b in KIS.items():q=q.replace(a,b)
    return q
SES=[];YB={}   # YB: son cümle grubunun başladığı kare (yakın plan kesmesi)
for s in S:
    c=SH[s][D];d=[sf.info(f'{SD}/{s}_{D}_{i}.wav').duration for i in range(len(c))];L=K[s]/30;b0=.12 if s==S[0] else .20;son=.9 if s==S[-1] else 0;bos=L-F-b0-sum(d)-son;g=max(.08,min(.5,bos/max(1,len(c)))) if len(c)>1 else 0;x=T[s]+b0
    for i,q in enumerate(c):SES.append((s,i,ekranla(q),x,d[i]));YB[s]=int(round((x-T[s]-.06)*30));x+=d[i]+g
    if x-g>T[s]+L-.05:print('TASMA',s,round(x-g-T[s]-L,2))
def bol(q,mx=26):
    R=[]
    for cum in re.findall(r'[^.?!]+[.?!]?',q):
        sat=[];cur=''
        for a in cum.split():
            if cur and len(cur)+1+len(a)>mx:sat.append(cur);cur=a
            else:cur=(cur+' '+a).strip()
            if cur[-1] in ',:' and len(cur)>13:sat.append(cur);cur=''
        if cur:
            if sat and len(cur)<8 and len(sat[-1])+len(cur)<mx+6:sat[-1]+=' '+cur
            else:sat.append(cur)
        R+=sat
    return R
ALT=[]
for s,i,q,x,d in SES:
    p=bol(q);w=[len(a)+(7 if a[-1] in '.?!' else 4 if a[-1] in ',:' else 1) for a in p];w[-1]-=5;cs=np.r_[0,np.cumsum(w)]/sum(w)
    for j,a in enumerate(p):ALT.append((x+d*cs[j]-(.05 if j==0 else 0),x+d*cs[j+1]+(.2 if j==len(p)-1 else 0),a))
FN='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf';fo=lambda k,b:ImageFont.truetype(FN%k,int(round(b*U)));ALTIN=(255,206,104);BEY=(245,248,252)
ss=lambda a,b,x:(lambda y:y*y*(3-2*y))(min(1,max(0,(x-a)/(b-a))));KS={s:sorted(int(k) for k in E[s]) for s in E};NK={s:int(cv2.VideoCapture(f'{SRC}/{s}.mp4').get(7)) for s in S}
def ank(s,ad,f):
    d=E[s];ks=[k for k in KS[s] if ad in d[str(k)]];f=f*(NK[s]-1)/(K[s]-1);i=min(int(np.searchsorted(ks,f)),len(ks)-1);j=max(0,i-1);a,b=d[str(ks[i])][ad],d[str(ks[j])][ad];w=0 if i==j else min(1,max(0,(f-ks[j])/(ks[i]-ks[j])));return (b[0]*(1-w)+a[0]*w)*GW,(1-(b[1]*(1-w)+a[1]*w))*GH
def yakin(s,f):
    """yakın plan kesmesi: (büyütme, sol, üst). JSON "yakin": false | [çapa, büyütme, u]; yoksa son cümle grubunda x1,22, o an görünen etikete doğru"""
    y=SH[s].get('yakin',True)
    if y is False or (y is True and (len(SH[s][D])<2 or K[s]<100)):return 1,0,0
    y=[None,1.22,None] if y is True else y+[None]*(3-len(y));f0=YB[s] if y[2] is None else int(y[2]*(K[s]-1))
    if f<f0:return 1,0,0
    z=y[1]+.05*(f-f0)/max(1,K[s]-f0);ad=y[0] or next((e[0] for e in SH[s].get('etiket',[]) if e[4]*(K[s]-1)>f0+20),None);cx,cy=GW/2,GH*.44
    if ad:a,b=ank(s,ad,min(K[s]-1,f0+12));cx+=(min(GW,max(0,a))-cx)*.6;cy+=(min(GH*.75,max(GH*.2,b))-cy)*.6
    w,h=GW/z,GH/z;return z,min(GW-w,max(0,cx-w/2)),min(GH-h,max(0,cy-h*.44))
def yaklas(im,s,f):
    z,x,y=yakin(s,f)
    return im if z==1 else cv2.warpAffine(im,np.float32([[z,0,-x*z],[0,z,-y*z]]),(GW,GH),flags=cv2.INTER_CUBIC)
def ankz(s,ad,f):z,x,y=yakin(s,f);a,b=ank(s,ad,f);return (a-x)*z,(b-y)*z
GK={}
def karart(im,cx,cy,w,h,g):
    w=int(w+150*U);h=int(h+130*U)
    if (w,h) not in GK:
        a=np.zeros((h//4,w//4),np.float32);m=int(13*U);a[m:-m,m:-m]=1;GK[w,h]=cv2.resize(cv2.GaussianBlur(a,(0,0),m*.42),(w,h))
    m=GK[w,h];x0=int(cx-w/2);y0=int(cy-h/2);a=max(0,x0);b=min(GW,x0+w);c=max(0,y0);d=min(GH,y0+h)
    if b<=a or d<=c:return
    k=(1-g*m[c-y0:d-y0,a-x0:b-x0])[...,None];im[c:d,a:b]=(im[c:d,a:b]*k+np.array([18,12,8],np.float32)*(1-k)).astype(np.uint8)
def yazi(d,xy,q,f,r,a):d.text(xy,q,font=f,fill=(*r,int(255*a)),anchor='mm')
def bindir(im,kat):
    bb=kat.getbbox()
    if not bb:return im
    x0,y0,x1,y1=bb;k=np.asarray(kat.crop(bb)).astype(np.float32);a=k[...,3:]/255;im[y0:y1,x0:x1]=(im[y0:y1,x0:x1]*(1-a)+k[...,2::-1]*a+.5).astype(np.uint8);return im
def ciz(im,s,f):
    u=f/(K[s]-1);kat=Image.new('RGBA',(GW,GH),(0,0,0,0));d=ImageDraw.Draw(kat);ust=False
    for q in SH[s].get('sayac',[]):
        a=ss(q[0],q[0]+.05,u)*(1-ss(q[1]-.04,q[1],u))
        if a<.01:continue
        ust=True;x,y=q[2] if TR else q[3];r=tuple(int(q[4][i:i+2],16) for i in(1,3,5)) if len(q)>4 else ALTIN;f1=fo('Bold',96 if len(x)<12 else 78);f2=fo('SemiBold',40);w=max(d.textlength(x,font=f1),d.textlength(y,font=f2));karart(im,GW/2,348*U,w,150*U,.72*a);yazi(d,(GW/2,330*U),x,f1,r,a);yazi(d,(GW/2,410*U),y,f2,BEY,a)
    for ad,tr,en,u0,u1,dx,dy in SH[s].get('etiket',[]):
        a=ss(u0,u0+.05,u)*(1-ss(u1-.05,u1,u))
        if a<.01:continue
        px,py=ankz(s,ad,f);px=min(GW*.93,max(GW*.07,px));tx,ty=px+dx*U,py+dy*U;ty=min(1290*U,max(ty,(540 if ust else 260)*U));f2=fo('SemiBold',48);q=tr if TR else en;w=d.textlength(q,font=f2);tx=min(GW-w/2-50*U,max(w/2+50*U,tx))
        if abs(ty-py)<90*U:ty=py-150*U if ty<=py else min(1290*U,py+150*U)
        karart(im,tx,ty,w,46*U,.62*a);p=ss(u0,u0+.07,u);yy=ty+(36*U if ty<py else -36*U);ex,ey=px+(tx-px)*p,py+(yy-py)*p
        d.line([(px,py),(ex,ey)],fill=(*BEY,int(215*a)),width=max(2,int(3*U)));r=9*U;d.ellipse([px-r,py-r,px+r,py+r],outline=(*ALTIN,int(255*a)),width=max(2,int(4*U)));yazi(d,(tx,ty),q,f2,BEY,a)
    return bindir(im,kat)
CC={}
def altyazi(im,t):
    for a,b,q in ALT:
        if a<=t<b:
            if q not in CC:
                f=fo('Bold',60);w=f.getlength(q);X=Image.new('RGBA',(int(w+64*U),int(102*U)),(0,0,0,0));d=ImageDraw.Draw(X);d.rounded_rectangle([0,0,X.width-1,X.height-1],20*U,fill=(9,14,24,205));d.text((X.width/2,X.height/2-U),q,font=f,fill=(255,255,255,255),anchor='mm');CC[q]=X
            X=CC[q];k=np.asarray(X).astype(np.float32);al=k[...,3:]/255*min(1,(t-a)/.07+.25)*min(1,(b-t)/.06+.2);x0=(GW-X.width)//2;y0=int(1385*U);r=im[y0:y0+X.height,x0:x0+X.width];im[y0:y0+X.height,x0:x0+X.width]=(r*(1-al)+k[...,2::-1]*al+.5).astype(np.uint8);break
    return im
yy,xx=np.mgrid[0:GH//4,0:GW//4].astype(np.float32);VG=1-.28*np.clip((((xx/(GW/4)-.5)*1.25)**2+((yy/(GH/4)-.5)*1.05)**2-.12)/.45,0,1);VG=(cv2.merge([cv2.resize(VG,(GW,GH))]*3)*255).astype(np.uint8)
def isil(im):
    k=cv2.subtract(cv2.resize(im,(GW//4,GH//4),interpolation=cv2.INTER_AREA),(135,135,135,0));b=cv2.addWeighted(cv2.GaussianBlur(k,(0,0),5*U),.26,cv2.GaussianBlur(k,(0,0),18*U),.26,0);return cv2.multiply(cv2.add(im,cv2.resize(b,(GW,GH))),VG,scale=1/255)
class Oku:
    """sahne videosunu K[s] kareye yayar; ara kareler iki komşunun karışımıdır"""
    def __init__(o):o.c={};o.p={};o.son={}
    def ham(o,s,g):
        d=o.son.setdefault(s,{})
        if g in d:return d[g]
        if s not in o.c:o.c[s]=cv2.VideoCapture(f'{SRC}/{s}.mp4');o.p[s]=0
        if g<o.p[s] or g>o.p[s]+12:o.c[s].set(cv2.CAP_PROP_POS_FRAMES,g);o.p[s]=g
        while o.p[s]<=g:
            ok,im=o.c[s].read();o.p[s]+=1
            if not ok:raise SystemExit(f'okunamadi {s} {g}')
        if im.shape[1]!=GW:im=cv2.resize(im,(GW,GH),interpolation=cv2.INTER_AREA if im.shape[1]>GW else cv2.INTER_CUBIC)
        for k in [k for k in d if k<g-1]:del d[k]
        d[g]=im;return im
    def al(o,s,f):
        x=min(f,K[s]-1)*(NK[s]-1)/(K[s]-1);g=int(x);w=x-g
        if w<.06 or g+1>=NK[s]:return o.ham(s,g).copy()
        if w>.94:return o.ham(s,g+1).copy()
        a=o.ham(s,g);return cv2.addWeighted(a,1-w,o.ham(s,g+1),w,0)
def kare(o,i):
    t=i/FPS;im=None
    for s in S:
        f=int(round((t-T[s])*30))
        if 0<=f<K[s]:
            x=ciz(isil(yaklas(o.al(s,f),s,f)),s,f)
            if im is None:im=x
            else:a=ss(0,F,t-T[s]);im=cv2.addWeighted(im,1-a,x,a,0)
    if t>DUR-1.3:
        a=ss(DUR-1.3,DUR-.95,t);X=Image.new('RGBA',(GW,GH),(0,0,0,0));karart(im,GW/2,GH*.80,420*U,70*U,.8*a);yazi(ImageDraw.Draw(X),(GW/2,GH*.80),'KOZMOS LAB',fo('ExtraBold',62),BEY,a);im=bindir(im,X)
    return altyazi(im,t)
def bolum(a):
    j,i0,i1=a;o=Oku();cv2.setNumThreads(1);p=f'{OUT}.{j}.mp4';e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{GW}x{GH}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','medium','-crf','17','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',p],stdin=subprocess.PIPE)
    for i in range(i0,i1):e.stdin.write(kare(o,i).tobytes())
    e.stdin.close();e.wait();return p
SR=48000
def muzik():
    """kodla sentez: ped + arpej + sahne geçişi + efektler"""
    n=int(DUR*SR);g=np.random.default_rng(23+int(BOL[:2]));L=np.zeros(n);R=np.zeros(n);to=B.get('ton',0)
    def ekle(x,t0,k=1,p=0):
        i=int(t0*SR)
        if i<0:x=x[-i:];i=0
        x=x[:max(0,n-i)];L[i:i+len(x)]+=x*k*(1-max(0,p));R[i:i+len(x)]+=x*k*(1+min(0,p))
    hz=lambda m:440*2**((m+to-69)/12);bant=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);AK=[[43,50,55,58,62],[39,46,51,55,58],[34,46,50,53,58],[41,48,53,57,60]];nb=max(8,int(round(DUR/5)));bar=DUR/nb
    for b in range(nb):
        ch=AK[b%4];d=bar+1.6;tt=np.arange(int(d*SR))/SR;env=np.minimum(1,tt/1.4)*np.minimum(1,(d-tt)/1.6)
        for q,no in enumerate(ch):
            for det,pan in((-.06,-.5),(.06,.5)):
                f=hz(no+det);x=sum(np.sin(2*np.pi*f*h*tt+g.uniform(0,6))/h**1.9 for h in range(1,6))*(1+.15*np.sin(2*np.pi*.2*tt+q));ekle(x*env,b*bar-.2,.035,pan)
        for k in range(12):
            no=ch[[0,2,3,4,3,2,4,3,2,3,4,2][k]]+12+(12 if k%4==3 else 0);tt=np.arange(int(1.2*SR))/SR;f=hz(no);x=(np.sin(2*np.pi*f*tt)+.35*np.sin(4*np.pi*f*tt)*np.exp(-tt*6)+.12*np.sin(2*np.pi*5.4*f*tt)*np.exp(-tt*18))*np.exp(-tt*4.2)*np.minimum(1,tt/.004);ekle(x,b*bar+k*bar/12,.045*(.6+.4*min(1,b/3)),.6*np.sin(k*1.9))
        for k in(0,6):tt=np.arange(int(.9*SR))/SR;ekle(np.sin(2*np.pi*(hz(ch[0]-12)*tt+.5*(1-np.exp(-tt*30))))*np.exp(-tt*4),b*bar+k*bar/12,.16)
    for s in S[1:]:tt=np.linspace(0,1,int(1.5*SR));x=g.normal(0,1,len(tt));ekle(bant(x,180,900)*np.sin(np.pi*tt)**3+.5*bant(x,900,3500)*np.sin(np.pi*tt)**6,T[s]-.55,.15)
    for s in S:
        for u,tur in SH[s].get('efekt',[]):
            t0=T[s]+u*K[s]/30;tt=np.arange(int(.9*SR))/SR;r=g.normal(0,1,len(tt))
            if tur=='vurus':ekle(np.sin(2*np.pi*(52*tt+2.2*(1-np.exp(-tt*28))))*np.exp(-tt*8)+.5*bant(r,300,2500)*np.exp(-tt*38),t0,.75)
            elif tur=='tik':
                for k,m in enumerate((79,86)):ekle((np.sin(2*np.pi*hz(m)*tt)+.4*np.sin(5.52*np.pi*hz(m)*tt))*np.exp(-tt*8),t0+k*.09,.07,.3-.6*k)
            elif tur=='isik':ekle(np.sin(2*np.pi*(900*tt+700*(1-np.exp(-tt*6))/6))*np.exp(-tt*5)*.4+bant(r,2500,7000)*np.exp(-tt*9)*.5,t0,.18)
            elif tur=='yirt':ekle(bant(r,500,3800)*np.exp(-tt*9)*(np.sin(tt*260)>-.2),t0,.30);ekle(np.sin(2*np.pi*48*tt)*np.exp(-tt*9),t0,.35)
            elif tur=='patla':ekle(np.sin(2*np.pi*(38*tt+3*(1-np.exp(-tt*22))))*np.exp(-tt*5)+.8*bant(r,120,1800)*np.exp(-tt*12),t0,.8)
            elif tur=='kir':
                for k in(0,.03,.05,.11):ekle(bant(r,700,5000)*np.exp(-tt*70),t0+k,.8)
                ekle(np.sin(2*np.pi*60*tt)*np.exp(-tt*14),t0,.5)
            elif tur=='islak':t3=np.linspace(0,1,int(1.6*SR));x=bant(g.normal(0,1,len(t3)),130,800);ekle(x*np.sin(np.pi*t3)**2*(.6+.4*np.sin(t3*46)),t0,.20)
    X=np.stack([L,R],1);f=np.minimum(1,np.arange(n)/SR/.6)*np.minimum(1,(n-np.arange(n))/SR/1.2);return X*f[:,None]/max(1e-6,np.abs(X).max())*.8
def ses():
    mu=muzik();v=np.zeros(len(mu))
    for s,i,q,x,d in SES:
        a,r=sf.read(f'{SD}/{s}_{D}_{i}.wav');a=a if a.ndim==1 else a.mean(1);a=resample_poly(a,SR,r);a=sosfilt(butter(2,75,'high',fs=SR,output='sos'),a);a=a/np.sqrt(np.mean(a[np.abs(a)>.01]**2))*.13;n=int(x*SR);a=a[:len(v)-n];v[n:n+len(a)]+=a
    v=np.tanh(v*1.3)/1.3;env=np.convolve(np.abs(v)[::480],np.hanning(50)/25,'same').repeat(480)[:len(v)];env=np.pad(env,(0,len(v)-len(env)));du=1-.5*np.clip(env/.05,0,1);sf.write(f'{OUT}.wav',np.clip(mu*(.42*du)[:,None]+v[:,None],-1,1),SR)
if __name__=='__main__':
    if TEST:
        o=Oku()
        for t in TEST:cv2.imwrite(f'{OUT}_{t:05.1f}.jpg',kare(o,int(t*FPS)))
        sys.exit()
    ses();n=4;c=[round(NF*j/n) for j in range(n+1)]
    with __import__('multiprocessing').get_context('spawn').Pool(n) as p:ps=p.map(bolum,[(j,c[j],c[j+1]) for j in range(n)])
    open(OUT+'.txt','w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in ps))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',OUT+'.txt','-i',OUT+'.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.2:LRA=7','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT+'.mp4'],check=True)
    for p in ps+[OUT+'.txt',OUT+'.wav']:os.remove(p)
    print('bitti',OUT,round(DUR,1))
