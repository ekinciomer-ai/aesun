"""Medeniyet Evleri film motoru (hibrit sürüm: 3B + mürekkep + suluboya, parça montajı, gerçek 3B kamera): 2K çizim + kamera + çatı kaldırma + etiket + kelime izleyen altyazı.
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
_pa={}
def parcalar(g,gruplar):
    """g karesinden kimlik gruplarını kesip saydam parçalar yapar"""
    key=(g,json.dumps(gruplar))
    if key not in _pa:
        I=np.load(f'{D}/{g}_id.npy');a=im(g);L=[]
        for ids in gruplar:
            m=np.isin(I,ids).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)) if any(q in(32,33) for q in ids) else cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((4,4),np.uint8));m=cv2.dilate(m,np.ones((5,5),np.uint8))
            if not m.any():L.append(None);continue
            x,y,w,h=cv2.boundingRect(m);x=max(0,x-2);y=max(0,y-2);w=min(1530-x,w+4);h=min(2720-y,h+4)
            L.append((np.dstack([a[y:y+h,x:x+w],cv2.GaussianBlur(m[y:y+h,x:x+w],(0,0),.8)]),x,y))
        _pa[key]=L
    return _pa[key]
def parca_ciz(f,M,p,dx=0,dy=0,aci=0,o=1.):
    if p is None:return
    s,x,y=p;h,w=s.shape[:2];z=float(M[0,0]);c,q=math.cos(aci),math.sin(aci);cx,cy=w/2,h/2
    X,Y=(x+dx)*z+M[0,2],(y+dy)*z+M[1,2]
    if Y+h*z<-5 or Y>H+5 or X+w*z<-5 or X>W+5:return
    if aci==0:
        x0,y0=math.floor(X),math.floor(Y);S=cv2.warpAffine(s,np.float32([[z,0,X-x0],[0,z,Y-y0]]),(int(w*z)+3,int(h*z)+3),flags=cv2.INTER_LINEAR);blit(f,S,x0,y0,o)
    else:
        d=int(math.hypot(w,h)*z)+4;A=np.float32([[z*c,-z*q,d/2-z*(c*cx-q*cy)],[z*q,z*c,d/2-z*(q*cx+c*cy)]]);S=cv2.warpAffine(s,A,(d,d),flags=cv2.INTER_LINEAR);blit(f,S,X+w*z/2-d/2,Y+h*z/2-d/2,o)
def dus(u):   # düşüp hafif sekerek oturma
    if u<=0:return 1.
    if u>=1:return 0.
    if u<.62:return 1-(u/.62)**2
    v=(u-.62)/.38;return .045*4*v*(1-v)
_bh={}
def buyume(g,mx,my):
    """her yapı kendi tabanından yukarı yükselir; dalga kütüphaneden dışarı yayılır -> piksel başına açılış anı (0-1)"""
    if g not in _bh:
        I=np.load(f'{D}/{g}_id.npy');h,w=I.shape;y,x=np.mgrid[0:h,0:w].astype(np.float32);T0=np.hypot((x-mx)/1300,(y-my)/1900)*.62+.02
        o=T0.copy()
        for v in np.unique(I):
            if v<20 or v in range(90,97):continue
            n,lb,st,ce=cv2.connectedComponentsWithStats((I==v).astype(np.uint8),connectivity=4)
            for i in range(1,n):
                x0,y0,ww,hh,al=st[i]
                if al<60:continue
                cx,cy=ce[i];d=math.hypot((cx-mx)/1300,(y0+hh-my)/1900)*.62+.02;s0=np.s_[y0:y0+hh,x0:x0+ww];m=lb[s0]==i;q=o[s0];q[m]=(d+.03+.16*(y0+hh-y[s0])/max(hh,60))[m]
        _bh[g]=cv2.GaussianBlur(o,(0,0),1.2)/max(1e-3,o.max())
    return _bh[g]
_leke=None
def leke():
    global _leke
    if _leke is None:
        g=np.random.default_rng(8);o=np.zeros((H,W),np.float32);a=1
        for s2 in(520,220,90,38,14):o+=a*cv2.resize(g.standard_normal((H//s2+2,W//s2+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);a*=.55
        y,x=np.mgrid[0:H,0:W].astype(np.float32);r=np.hypot((x-W/2)/W,(y-H*.55)/H)
        o=o*.12+r;o-=o.min();_leke=o/o.max()
    return _leke
def boya_ac(c,r,u):
    """çizgi resminden suluboyaya: boya lekeli yayılır, ıslak kenar koyu"""
    if u<=0:return c
    if u>=1:return r
    e=np.clip((u*1.12-leke())/.05,0,1);k=np.clip(1-np.abs(e-.5)*2,0,1)*.16
    e=e[...,None];return np.clip(c*(1-e)+r*e-255*k[...,None]*np.float32([.55,.75,.5]),0,255).astype(np.uint8)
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
def ates(f,M,noktalar,t,gu=1.):
    z=M[0,0]
    for j,(x,y,r) in enumerate(noktalar):
        R=int(r*z);X,Y=int(x*z+M[0,2]),int(y*z+M[1,2]);g=.30+.10*math.sin(t*11+j)+.07*math.sin(t*23.7+j*2);g*=gu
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
    y,ax,ay,dx,dy,b,s,*tp=e;tip=tp[0] if tp and tp[0] else 'n'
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
def yil(f,c,t):
    a,b,b0,sur=c['yil'];u=ease((t-c['b']-b0)/sur) if sur else 1;y=int(round(a+(b-a)*u));don=0<u<1
    p=yazi(f'MÖ {-y}' if y<0 else str(y) if y>=1000 or don else f'MS {y}',104,(255,212,59),12,900);h,w=p[0].shape[:2];X=W/2-w/2;blit(f,p[0],X,1330)
    if don:
        ge=b<a
        for k in range(2):
            x=(X-26-k*40+6*math.sin(t*18)) if ge else (X+w+14+k*40+6*math.sin(t*18));s2=-1 if ge else 1
            for g,rn in((8,(20,22,30)),(0,(59,212,255))):cv2.fillPoly(f,[np.int32([[x-s2*g*.6,1408-24-g],[x-s2*g*.6,1408+24+g],[x+s2*(28+g),1408]])],rn,cv2.LINE_AA)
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
        oz=c.get('ozel')
        if c.get('geri'):tt=max(0,min(c['geri'],(c['s']-c['b'])-tt-c.get('bek',0)))
        if c.get('anim'):
            n,nf=c['anim'];q=min(nf-1,int(min(1,tt/(c['s']-c['b']-c.get('dur',0)))*nf));q=nf-1-q if c.get('ters') else q;f=cv2.imread(f'{D}/anim/{n}_{q:03d}.jpg');M=np.float32([[W/1530,0,0],[0,H/2720,0]])
        elif oz=='kur':   # adımlar: [kare, sonraki, gruplar, başlangıç, aralık]
            f=None
            for on,so,gr,b0,ar in c['adim']:
                bit=b0+ar*(len(gr)-1)+.62
                if tt<b0:
                    if f is None:f=cek(im(on),M)
                    break
                if tt>=bit+.25:f=cek(im(so),M);continue
                f=cek(im(on),M)
                for k2,p in enumerate(parcalar(so,gr)):
                    v=(tt-b0-ar*k2)/.62
                    if v>0:parca_ciz(f,M,p,0,-1500*dus(v))
                if tt>bit:e=ease((tt-bit)/.25);f=cv2.addWeighted(cek(im(so),M),e,f,1-e,0)
                break
        elif oz=='kaldir':
            q=ease((tt-.2)/1.7);f=cek(im(c['alt']),M) if q>0 else cek(a,M)
            if 0<q<1:parca_ciz(f,M,parcalar(c['g'],[c['ids']])[0],0,-2300*q**1.3)
        elif oz=='genis':   # göz yanılması: cephenin hayali iki yana açılır
            p=parcalar(c['g'],[c['ids']])[0];f=cek(a,M);q=ease((tt-c.get('b0',.4))/1.3)
            if q>0 and p is not None:
                sp,x,y=p;h,w=sp.shape[:2];z=float(M[0,0]);w2=int(w*z*(1+c['oran']*q));S=cv2.resize(sp,(w2,int(h*z)),interpolation=cv2.INTER_AREA);cx,X0=(x+w/2)*z+M[0,2],y*z+M[1,2];f=cv2.convertScaleAbs(f,alpha=1-.25*q)
                kn=cv2.morphologyEx((S[...,3]>127).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23)));blit(f,S,cx-w2/2,X0,.55*q);kk=np.zeros((*S.shape[:2],4),np.uint8);cv2.drawContours(kk,cv2.findContours(kn,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0],-1,(40,205,255,255),5,cv2.LINE_AA);G2=[(sp,x,y)];parca_ciz(f,M,G2[0]);blit(f,kk,cx-w2/2,X0,q)
        elif oz=='yikil':
            f=cek(im(c['alt']),M) if tt>.35 else cek(a,M)
            if tt>.35:
                g=np.random.default_rng(4)
                for k2,p in enumerate(parcalar(c['g'],c['gr'])):
                    r1,r2=g.random(2);v=max(0,tt-.35-r1*.45);parca_ciz(f,M,p,(r2-.5)*420*v,1500*v*v,(r2-.5)*1.5*v,1-ease((v-.75)/.3))
            f=np.roll(f,int(7*math.sin(tt*70)*max(0,1-abs(tt-.5)/.9)),1)
        elif oz=='yuksel':
            q=ease((tt-c.get('b0',.3))/c.get('sur',3.))
            if q<=0:f=cek(a,M)
            elif q>=1:f=cek(im(c['alt']),M)
            else:
                bh=cv2.warpAffine(buyume(c['alt'],*c['mer']),M,(W,H),flags=cv2.INTER_LINEAR);e=np.clip((q*1.04-bh)/.012,0,1);k=np.clip(1-np.abs(q*1.04-bh-.006)/.012,0,1)
                e8=(e*255).astype(np.uint8);e3=cv2.merge([e8]*3);f=cv2.add(cv2.multiply(cek(im(c['alt']),M),e3,scale=1/255),cv2.multiply(cek(a,M),255-e3,scale=1/255))
                f=cv2.add(f,cv2.merge([(k*z).astype(np.uint8) for z in(40,120,170)]))
        elif oz=='gece':
            q=ease((tt-.5)/1.9);f=cek(a,M)
            if q>0:f=cv2.addWeighted(cek(im(c['alt']),M),q,f,1-q,0)
        else:f=cek(a,M)
        if c.get('boya') and tt<c['boya']:f=boya_ac(cek(im(c['g']+'_c'),M),f,(tt-.10)/(c['boya']-.10))
        for x0,y0,x1,y1,b0,yan in c.get('olcu',[]):
            q=ease((tt-b0)/.45)
            if q>0:
                p0=(x0*M[0,0]+M[0,2]+yan,y0*M[0,0]+M[1,2]);p1=(x1*M[0,0]+M[0,2]+yan,y1*M[0,0]+M[1,2]);m0=((p0[0]+p1[0])/2,(p0[1]+p1[1])/2)
                A=[(m0[0]+(p[0]-m0[0])*q,m0[1]+(p[1]-m0[1])*q) for p in(p0,p1)]
                for kl,rn in((13,(20,22,30)),(6,(40,205,255))):
                    cv2.line(f,*[tuple(int(v*8) for v in p) for p in A],rn,kl,cv2.LINE_AA,3)
                    for p in A:cv2.line(f,(int((p[0]-20)*8),int(p[1]*8)),(int((p[0]+20)*8),int(p[1]*8)),rn,kl,cv2.LINE_AA,3)
        if c.get('cizgi'):
            pts,b0,buk=c['cizgi'];q=ease((tt-b0)/.9)
            if q>0:
                n=len(pts);L2=[(x*M[0,0]+M[0,2],(y-buk*(1-((i-(n-1)/2)/((n-1)/2))**2))*M[0,0]+M[1,2]) for i,(x,y) in enumerate(pts)];L2=L2[:max(2,int(q*n+.99))]
                for kl,rn in((15,(20,22,30)),(7,(40,205,255))):cv2.polylines(f,[np.int32([[x*8,y*8] for x,y in L2])],False,rn,kl,cv2.LINE_AA,3)
        if c.get('duman'):duman(f,M,c['duman'],t)
        if c.get('ates'):ates(f,M,c['ates'],t,1-ease(tt/c['sonme']) if c.get('sonme') else 1.)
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
    if c.get('not'):
        y0,b0=c['not'][:2];q=min(1,max(0,(t-c['b']-b0)/.3))
        if q>0:k=kutu(y0,c['not'][2] if len(c['not'])>2 else 't');blit(f,k,W/2-k.shape[1]/2,1575,q)
    if c.get('yil'):yil(f,c,t)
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
