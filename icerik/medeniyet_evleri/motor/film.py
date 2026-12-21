"""Medeniyet Evleri film motoru: 2K çizim + kamera + çatı kaldırma + etiket + kelime izleyen altyazı.
Kullanım: python film.py kare 3.5 12.0 ...  |  python film.py film cikti.mp4"""
import cv2,numpy as np,sys,json,math,subprocess,os,re
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
cv2.setNumThreads(1)
W,H,F=1080,1920,30
D=os.path.dirname(os.path.abspath(__file__))
B=json.load(open(f'{D}/bolum.json',encoding='utf-8')); T=json.load(open(f'{D}/zaman.json',encoding='utf-8'))
FN='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
_im={};_f={}
def im(n):
    if n not in _im: _im[n]=cv2.imread(f'{D}/{n}.png' if os.path.exists(f'{D}/{n}.png') else f'{D}/{n}.jpg')
    return _im[n]
def font(s,w=800):
    if (s,w) not in _f:
        f=ImageFont.truetype(FN,s); f.set_variation_by_axes([w]); _f[s,w]=f
    return _f[s,w]
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def pop(x):
    if x<=0:return 0
    if x>=1:return 1
    c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def blit(d,s,x,y,o=1.):
    h,w=s.shape[:2];x=int(round(x));y=int(round(y));x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or o<=0:return
    p=s[y0-y:y1-y,x0-x:x1-x]; a=(p[...,3:].astype(np.float32)/255*o); r=d[y0:y1,x0:x1]
    r[:]=(r*(1-a)+p[...,:3]*a).astype(np.uint8)
_sp={}
def yazi(t,s,renk,k=0,w=800,kr=(28,20,14)):
    key=(t,s,renk,k,w)
    if key not in _sp:
        f=font(s,w);l,tp,r,b=f.getbbox(t,stroke_width=k);asc=int(s*1.35)
        i=Image.new('RGBA',(int(f.getlength(t))+2*k+4,asc+2*k),(0,0,0,0))
        ImageDraw.Draw(i).text((k+2,k),t,font=f,fill=renk+(255,),stroke_width=k,stroke_fill=kr+(255,))
        a=np.array(i);_sp[key]=(cv2.cvtColor(a,cv2.COLOR_RGBA2BGRA),f.getlength(t))
    return _sp[key]
def kutu(t,tip):
    key=('k',t,tip)
    if key not in _sp:
        z={'n':((24,27,38),(255,205,64)),'x':((168,38,30),(255,255,255)),'t':((22,44,84),(255,255,255))}[tip]
        s=30 if tip=='t' else 42; f=font(s,800);w=int(f.getlength(t))+(44 if tip=='t' else 52);h=int(s*1.8);S=3
        i=Image.new('RGBA',(w*S,h*S),(0,0,0,0));ImageDraw.Draw(i).rounded_rectangle((0,0,w*S-1,h*S-1),18*S,fill=z[0]+(238,))
        i=i.resize((w,h),Image.LANCZOS);ImageDraw.Draw(i).text((w/2,h/2-1),t,font=f,fill=z[1]+(255,),anchor='mm')
        _sp[key]=cv2.cvtColor(np.array(i),cv2.COLOR_RGBA2BGRA)
    return _sp[key]
def kam(c,u):
    u=ease(u)*.65+u*.35; a,b=c; z=math.exp(math.log(a[2])*(1-u)+math.log(b[2])*u)
    # hedef noktalar yakınlıkla birlikte kayar
    k=(z-a[2])/(b[2]-a[2]) if abs(b[2]-a[2])>1e-3 else u
    x=a[0]+(b[0]-a[0])*k;y=a[1]+(b[1]-a[1])*k; mn=W/1530*1.004; z=max(z,mn)
    x=min(1530-W/2/z,max(W/2/z,x));y=min(2720-H/2/z,max(H/2/z,y))
    return np.float32([[z,0,W/2-x*z],[0,z,H/2-y*z]])
def cek(i,M): return cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_AREA if M[0,0]<.8 else cv2.INTER_LINEAR)
CATI=np.int32([(95,405),(300,322),(530,235),(515,188),(532,175),(548,225),(573,160),(592,153),(607,190),(735,127),(890,175),(1060,235),(1200,300),(1340,360),(1346,382),(1290,442),(1100,560),(900,672),(727,776),(700,768),(520,655),(330,538),(300,520),(245,492),(100,420)])+np.int32([50,1150])
_r=None
def cati():
    global _r
    if _r is None:
        a=im('0');h,w=a.shape[:2];m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[CATI],255,cv2.LINE_AA)
        kal=np.zeros_like(m)
        for d in range(0,52,2): cv2.fillPoly(kal,[CATI+[0,d]],255,cv2.LINE_AA)
        p=np.zeros((h,w,4),np.uint8);p[...,:3]=(62,92,124);
        rng=np.random.default_rng(2)
        for _ in range(500):
            x,y=int(rng.integers(100,1430)),int(rng.integers(1500,2000));cv2.line(p,(x,y),(x+int(rng.integers(8,34)),y+3),(48,72,100,0),2)
        ic=cv2.erode(kal,np.ones((9,9)));p[...,:3][ic==0]=(20,30,42);al=m[...,None]/255.
        p[...,:3]=(p[...,:3]*(1-al)+a*al).astype(np.uint8);p[...,3]=np.maximum(kal,m);_r=p
    return _r
def duman(f,M,noktalar,t):
    z=M[0,0]
    for j,(x,y) in enumerate(noktalar):
        for i in range(7):
            u=((t*.16+i/7+j*.37)%1);px=x+math.sin(u*5+j+i)*26*u+u*46;py=y-u*210;r=(10+u*38)*z
            X,Y=px*z+M[0,2],py*z+M[1,2]
            R=int(r*2);
            if R<2 or X<-R or X>W+R or Y<-R or Y>H+R: continue
            key=('d',R)
            if key not in _sp:
                g=np.mgrid[-R:R+1,-R:R+1].astype(np.float32);q=np.exp(-(g[0]**2+g[1]**2)/(2*(R/2.4)**2))*150
                s=np.full((2*R+1,2*R+1,4),240,np.uint8);s[...,3]=q.astype(np.uint8);_sp[key]=s
            blit(f,_sp[key],X-R,Y-R,.42*math.sin(math.pi*u))
def ates(f,M,noktalar,t):
    z=M[0,0]
    for j,(x,y,r) in enumerate(noktalar):
        R=int(r*z);X,Y=int(x*z+M[0,2]),int(y*z+M[1,2]);g=.30+.10*math.sin(t*11+j)+.07*math.sin(t*23.7+j*2)
        x0,y0,x1,y1=max(0,X-R),max(0,Y-R),min(W,X+R),min(H,Y+R)
        if x1<=x0 or y1<=y0: continue
        key=('a',R)
        if key not in _sp:
            q=np.mgrid[-R:R,-R:R].astype(np.float32);_sp[key]=np.clip(1-np.sqrt(q[0]**2+q[1]**2)/R,0,1)[...,None]**2*np.float32([70,150,255])
        s=_sp[key][y0-(Y-R):y1-(Y-R),x0-(X-R):x1-(X-R)]*g;p=f[y0:y1,x0:x1];p[:]=cv2.add(p,s.astype(np.uint8))
TOZ=np.random.default_rng(5).random((42,4))
def toz(f,t):
    for a,b,c,d in TOZ:
        x=(a+math.sin(t*.4+c*9)*.03)*W;y=((b-t*(.012+.02*c))%1)*H;o=.35+.35*math.sin(t*1.7+d*9)
        cv2.circle(f,(int(x*8),int(y*8)),int((1.5+2.6*c)*8),tuple(int(v) for v in np.array([190,232,255])*o+f[min(H-1,int(y)),min(W-1,int(x))]*(1-o)),-1,cv2.LINE_AA,3)
def etiket(f,M,e,t):
    # e: [yazı, x, y, dx, dy, başlangıç, bitiş, tip]
    y,ax,ay,dx,dy,b,s,*tp=e;tip=tp[0] if tp else 'n'
    if t<b or t>s:return
    u=min(1,(t-b)/.32);o=min(1,(s-t)/.18);z=M[0,0];X,Y=ax*z+M[0,2],ay*z+M[1,2]
    k=kutu(y,tip);h,w=k.shape[:2];cx=min(1000-w/2,max(44+w/2,X+dx));cy=min(1500,max(520,Y+dy))
    if o>.5:
        q=ease(u*1.6);r=(40,205,255) if tip!='x' else (60,70,235);
        E=(X+(cx-X)*q,Y+(cy-Y)*q);I=lambda p:(int(p[0]*8),int(p[1]*8))
        cv2.line(f,I((X,Y)),I(E),(20,22,30),7,cv2.LINE_AA,3);cv2.line(f,I((X,Y)),I(E),r,3,cv2.LINE_AA,3)
        cv2.circle(f,I((X,Y)),int(11*8),(20,22,30),-1,cv2.LINE_AA,3);cv2.circle(f,I((X,Y)),int(8*8),r,-1,cv2.LINE_AA,3)
    p=pop((t-b-.1)/.28)
    if p>0:
        if p!=1:k=cv2.resize(k,(max(2,int(w*p)),max(2,int(h*p))),interpolation=cv2.INTER_AREA)
        blit(f,k,cx-k.shape[1]/2,cy-k.shape[0]/2,o)
def altyazi(f,t):
    for g in T['altyazi']:
        if g['b']<=t<g['s']:
            ws=g['k'];S=76;G=20
            satir=[[]];w=0
            for q in ws:
                l=yazi(q['k'],S,(255,255,255),9)[1]
                if w and w+l>900: satir.append([]);w=0
                satir[-1].append((q,l));w+=l+G
            u=pop((t-g['b'])/.16+.55);y0=322-(len(satir)-1)*46
            for i,L in enumerate(satir):
                x=W/2-(sum(l for _,l in L)+G*(len(L)-1))/2
                for q,l in L:
                    ak=q['b']<=t<q['s'];sp=yazi(q['k'],S,(255,212,59) if ak else (255,255,255),9)[0]
                    blit(f,sp,x-11,y0+i*94-9-(sp.shape[0]-18)/2+(1-u)*22,min(1,u+.2));x+=l+G
_v=None
def kare(n):
    global _v
    t=n/F;L=T['cekim'];i=max(k for k,c in enumerate(L) if c['b']<=t+1e-6)
    def ciz(c,t):
        u=(t-c['b'])/(c['s']-c['b']);M=kam(c['kam'],u);tt=t-c['b'];a=im(c['g'])
        if c.get('ozel')=='cati':
            f=cek(im('1'),M);q=ease((tt-.25)/1.5)
            if q<1:
                N=M.copy();N[0,2]+=0;N[1,2]-=q**1.25*1750;p=cati();o=1.
                s=cv2.warpAffine(p,N,(W,H),flags=cv2.INTER_AREA);
                if 0<q:
                    g=cv2.GaussianBlur(cv2.resize(cv2.warpAffine(p[...,3],M,(W,H)),(W//8,H//8)),(0,0),5);g=cv2.resize(g,(W,H))[...,None]/255.*.45*(1-q);f=(f*(1-g)).astype(np.uint8)
                else: f=cek(im('0'),M)
                blit(f,s,0,0)
        elif c.get('ozel')=='gece':
            q=ease((tt-.5)/1.9);f=cek(a,M)
            if q>0:f=cv2.addWeighted(cek(im('9'),M),q,f,1-q,0)
        else: f=cek(a,M)
        if c.get('duman'):duman(f,M,c['duman'],t)
        if c.get('ates') and (c.get('ozel')!='cati' or tt>1.4):ates(f,M,c['ates'],t)
        if c.get('toz'):toz(f,t)
        return f,M
    c=L[i];f,M=ciz(c,t)
    if i and t-c['b']<.3 and not c.get('sert'):
        q=ease((t-c['b'])/.3);f=cv2.addWeighted(f,q,ciz(L[i-1],t)[0],1-q,0)
    if _v is None:
        y=np.linspace(0,1,H,dtype=np.float32)[:,None,None];_v=(np.clip(1-np.clip(.30-y,0,1)*1.15,0,1)*255*np.ones((H,W,3),np.float32)).astype(np.uint8)
    f=cv2.multiply(f,_v,scale=1/255)
    for e in c.get('etiket',[]):etiket(f,M,e,t-c['b'])
    if t>=T['yer']:
        k=kutu(c.get('yer',B['yer']),'t');blit(f,k,W/2-k.shape[1]/2,168,min(1,(t-T['yer'])/.3))
    altyazi(f,t);cv2.rectangle(f,(0,0),(int(W*t/T['sure']),9),(59,212,255),-1)
    return f
def parca(a):
    i,b,s=a;o=f'{D}/p{i}.mp4'
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -g 60 -threads 1 {o}'.split(),stdin=subprocess.PIPE)
    for n in range(b,s):p.stdin.write(kare(n).tobytes())
    p.stdin.close();assert p.wait()==0;return o
if __name__=='__main__':
    if sys.argv[1]=='kare':
        for x in sys.argv[2:]:cv2.imwrite(f'{D}/k_{float(x):05.1f}.jpg',kare(int(float(x)*F)),[1,90])
    else:
        N=int(T['sure']*F);K=6;L=[(i,N*i//K,N*(i+1)//K) for i in range(K)]
        with Pool(2) as p:R=p.map(parca,L,1)
        open(f'{D}/l.txt','w').write(''.join(f"file '{r}'\n" for r in R));subprocess.check_call(f'ffmpeg -y -loglevel error -f concat -safe 0 -i {D}/l.txt -c copy {D}/{sys.argv[2]}'.split())
