"""Bölüm 4 · Efes Yamaç Evler. Sahneler: V4 bugün geniş, U4 geçmiş geniş, R4 bugün ev, E4 tam ev, E3 çatısız/üst katsız ev, S4 avlu, H4 yerden ısıtma kesiti, M4 mermer salon, Y4 yangın"""
import genel as _g
_src=open('/home/claude/c/genel.py',encoding='utf-8').read()
from sahne import *
R4=random.Random(404)
M['kirmizi']=mat('kirmizi',(.52,.10,.07),o=.6);M['sari']=mat('sari',(.80,.52,.16),o=.6);M['mavi']=mat('mavi',(.13,.32,.46),o=.6);M['yesil']=mat('yesil',(.30,.42,.28),.4,'damar',o=.8);M['krem']=mat('krem',(.90,.82,.66),o=.5);M['siyah']=mat('siyah',(.13,.12,.13),o=1);M['tugla']=mat('tugla',(.68,.30,.17),o=1.5);M['mor']=mat('mor',(.72,.58,.62),.4,'damar');M['altin']=mat('altin',(.85,.58,.16),.35)
M['su']=mat('su',(.20,.52,.62),.1,o=.8);M['celik']=mat('celik',(.45,.48,.50),.4,o=.05);M['beyaz']=mat('beyaz',(.93,.94,.93),.5,o=.05);M['kor']=mat('kor',(.98,.42,.08),.6)
X0,X1,Y0,Y1=-11.,11.,-9.,9.;AX,AY=4.5,3.5;PX,PY=6.7,5.7;HG=3.4;HU2=3.0;K=.42
# ---- duvarlar: (yön, sabit, a0, a1, delikler)
DUV=[('x',Y0,X0,X1,[(-1.1,1.1,0,2.7)]),('x',Y1,X0,X1,[]),('y',X0,Y0,Y1,[]),('y',X1,Y0,Y1,[]),
 ('x',-PY,-PX,PX,[(-1.2,1.2,0,2.7),(-5.2,-4.2,0,2.3),(4.2,5.2,0,2.3)]),('x',PY,-PX,PX,[(-2.3,2.3,0,3.0),(-5.6,-4.7,0,2.3),(4.7,5.6,0,2.3)]),
 ('y',-PX,Y0,Y1,[(-4.6,-3.6,0,2.3),(-.6,.6,0,2.4),(3.7,4.7,0,2.3)]),('y',PX,Y0,Y1,[(-4.6,-3.6,0,2.3),(-.6,.6,0,2.4),(3.7,4.7,0,2.3)]),
 ('x',-2.6,X0,-PX,[]),('x',2.7,X0,-PX,[]),('x',-2.6,PX,X1,[]),('x',2.7,PX,X1,[]),('y',-2.4,Y0,-PY,[]),('y',2.4,Y0,-PY,[]),('y',-3.7,PY,Y1,[]),('y',3.7,PY,Y1,[])]
def duvarlar(z,h,pid,m='siva',ic=True,t=None):
    t=t or L()
    for e,s,a,b,d in DUV:o=.008 if e=='x' else -.008;t.duvar(a-K/2-o,b+K/2+o,z,z+h+o,[(p,q,z+u,z+w) for p,q,u,w in d],s-K/2,s+K/2,e)
    return t.ob(m,pid)
def resim(e,s,yon,a,b,z,h,pid,i,delik=()):
    """duvar yüzüne çerçeveli panolar: e ekseni boyunca a..b, yüz s konumunda, yon=dışa bakış işareti"""
    P={k:T() for k in('kirmizi','sari','mavi','krem','siyah')}
    def q(k,p0,p1,z0,z1,d):
        u,w=sorted((s,s+yon*d));(P[k].kutu(p0,p1,u,w,z0,z1) if e=='x' else P[k].kutu(u,w,p0,p1,z0,z1))
    ds=sorted(delik);seg=[];x=a
    for d0,d1 in ds:
        if d0-.15>x:seg.append((x,d0-.12))
        x=d1+.12
    if b>x:seg.append((x,b))
    zem=('krem','kirmizi','sari','krem')[i%4];pan=('kirmizi','sari','krem','mavi')[i%4]
    for x0,x1 in seg:
        q('siyah' if i%2 else 'kirmizi',x0,x1,z,z+h*.20,.012);q(zem,x0,x1,z+h*.2,z+h*.95,.010)
        n=max(1,round((x1-x0)/1.25));w=(x1-x0)/n
        for j in range(n):
            c0,c1=x0+j*w+.12,x0+(j+1)*w-.12
            if c1-c0<.2:continue
            q(pan,c0,c1,z+h*.27,z+h*.80,.018);q('krem' if pan!='krem' else 'kirmizi',c0+.07,c1-.07,z+h*.27+.07,z+h*.80-.07,.022);q(pan,c0+.10,c1-.10,z+h*.27+.10,z+h*.80-.10,.026)
            m=(c0+c1)/2;fg='krem' if pan!='krem' else 'mavi'   # ortada küçük figür
            q(fg,m-.05,m+.05,z+h*.46,z+h*.60,.032);q(fg,m-.12,m+.12,z+h*.49,z+h*.52,.032);q('sari' if pan!='sari' else 'kirmizi',m-.035,m+.035,z+h*.605,z+h*.65,.032)
        q('mavi' if i%3 else 'sari',x0,x1,z+h*.84,z+h*.88,.02)
    for k,t in P.items():
        if t.v:t.ob(k,pid)
def boyalar(z,h,pid,kat=0):
    i=0;f=K/2+.001
    # kameraya bakan yüzler: arka duvarların önü (-y) ve her duvarın içi
    for s,a,b,dl in((Y1,-3.4,3.4,()),(Y1,X0+.3,-3.95,()),(Y1,3.95,X1-.3,()),(-2.6,X0+.3,-PX-.3,()),(2.7,X0+.3,-PX-.3,()),(-2.6,PX+.3,X1-.3,()),(2.7,PX+.3,X1-.3,()),(PY,-PX+.3,PX-.3,((-2.3,2.3),(-5.6,-4.7),(4.7,5.6))),(-PY,-2.1,2.1,((-1.2,1.2),)),(-PY,X0+.3,-2.7,((-5.2,-4.2),)),(-PY,2.7,X1-.3,((4.2,5.2),))):
        resim('x',s-f,-1,a,b,z,h,pid,i,dl);i+=1
    for s,yo in((X0,1),(X1,-1)):
        for a,b in((-8.7,-2.9),(-2.3,2.4),(3.,8.7)):resim('y',s+yo*f,yo,a,b,z,h,pid,i);i+=1
    for s,yo in((-PX,1),(PX,-1)):resim('y',s+yo*f,yo,-PY+.3,PY-.3,z,h,pid,i,((-4.6,-3.6),(-.6,.6),(3.7,4.7)));i+=1
def mozaik(x0,x1,y0,y1,z,pid,tip,r=.42):
    A=T();B=T();C=T();D=T()
    A.kutu(x0,x1,y0,y1,z-.05,z);b=.32
    for q in((x0+.1,x1-.1,y0+.1,y0+.1+b*.4),(x0+.1,x1-.1,y1-.1-b*.4,y1-.1),(x0+.1,x0+.1+b*.4,y0+.1,y1-.1),(x1-.1-b*.4,x1-.1,y0+.1,y1-.1)):B.kutu(*q,z,z+.006)
    nx=max(1,int((x1-x0-.9)/r));ny=max(1,int((y1-y0-.9)/r));gx=(x1-x0-.9)/nx;gy=(y1-y0-.9)/ny
    for i in range(nx):
        for j in range(ny):
            cx,cy=x0+.45+(i+.5)*gx,y0+.45+(j+.5)*gy
            def el(t,s):k=len(t.v);t.v+=[(cx-gx*s,cy,z+.008),(cx,cy-gy*s,z+.008),(cx+gx*s,cy,z+.008),(cx,cy+gy*s,z+.008)];t.f.append((k,k+1,k+2,k+3))
            if tip==0:
                if (i+j)%2:B.kutu(cx-gx/2,cx+gx/2,cy-gy/2,cy+gy/2,z,z+.006)
            elif tip==1:el(B if (i+j)%2 else C,.46);el(A,.0)
            else:
                (C if (i+j)%2 else D).kutu(cx-gx*.44,cx+gx*.44,cy-gy*.44,cy+gy*.44,z,z+.006);el(B,.25)
    A.ob('krem',pid);B.ob('siyah',pid);C.ob('kirmizi',pid) if C.v else 0;D.ob('sari',pid) if D.v else 0
def zeminler(bugun=False):
    T().kutu(X0,X1,Y0,Y1,-.4,-.06).ob('zemin',60)
    r=[(-PX+.2,-AX+.0,-PY+.2,PY-.2,1),(AX,PX-.2,-PY+.2,PY-.2,1),(-AX,AX,-PY+.2,-AY,1),(-AX,AX,AY,PY-.2,1),(X0+.2,-PX-.2,-8.8,-2.8,0),(X0+.2,-PX-.2,-2.4,2.5,2),(X0+.2,-PX-.2,2.9,8.8,0),(PX+.2,X1-.2,-8.8,-2.8,2),(PX+.2,X1-.2,-2.4,2.5,0),(PX+.2,X1-.2,2.9,8.8,2),(-3.5,3.5,PY+.2,8.8,2),(-2.2,2.2,-8.8,-PY-.2,0)]
    for x0,x1,y0,y1,k in r:mozaik(x0,x1,y0,y1,0,60,k)
    t=T()   # avlu mermeri
    for i in range(9):
        for j in range(7):t.kutu(-AX+i*1.+.03,-AX+i+.97,-AY+j*1.+.03,-AY+j+.97,-.12,-.02)
    t.ob('mermer',61)
SUT=[(-AX+i*AX*2/3,s*AY) for i in range(4) for s in(-1,1)]+[(s*AX,q) for s in(-1,1) for q in(-1.17,1.17)]
def sutunlar(z,h,r,pid):
    t=L()
    for x,y in SUT:t.torna([(r*1.5,z),(r*1.5,z+.12),(r*1.3,z+.16),(r*1.35,z+.22),(r,z+.28),(r*.87,z+h-.42),(r*1.0,z+h-.38),(r*1.5,z+h-.12),(r*1.5,z+h)],x,y,18)
    t.ob('mermer',pid,False);t=T()
    for a in((-AX-.3,AX+.3,-AY-.25,-AY+.25),(-AX-.3,AX+.3,AY-.25,AY+.25),(-AX-.25,-AX+.25,-AY,AY),(AX-.25,AX+.25,-AY,AY)):t.kutu(*a,z+h,z+h+.35)
    t.ob('mermer',pid)
def cesme(pid,su=True):
    t=T().kutu(-1.5,1.5,1.35,1.55,0,.62).kutu(-1.5,1.5,-.35,-.15,0,.62).kutu(-1.5,-1.3,-.15,1.35,0,.619).kutu(1.3,1.5,-.15,1.35,0,.619).kutu(-1.62,1.62,-.45,-.1,.62,.72).kutu(-1.62,1.62,1.3,1.65,.62,.72).kutu(-1.62,-1.25,-.1,1.3,.62,.72).kutu(1.25,1.62,-.1,1.3,.62,.72)
    t.torna([(.30,0),(.30,.5),(.16,.6),(.13,1.2),(.2,1.3),(.62,1.42),(.66,1.52),(.6,1.5),(.1,1.46)],0,.6,24);t.torna([(.09,1.45),(.07,1.75),(.2,1.85),(.22,1.9),(.05,1.92)],0,.6,16);t.ob('mermer',pid,False)
    if su:
        T().kutu(-1.3,1.3,-.15,1.35,.3,.5).ob('su',pid);T().torna([(.6,1.49),(.3,1.5),(.01,1.5)],0,.6,20).ob('su',pid)
        t=T()
        for i in range(9):
            a=i*2*pi/9;p=[(.62*cos(a)*q,.6+.62*sin(a)*q,z) for q,z in((1.02,1.5),(1.12,1.42),(1.2,1.2),(1.25,.9),(1.28,.5))]
            for u,w in zip(p,p[1:]):kapsul(t,u,w,.022,.022,6)
        kapsul(t,(0,.6,1.9),(0,.6,2.35),.03,.02,6);t.ob('beyaz',pid)
def saksilar():
    for x,y in((-3.6,-2.6),(3.6,-2.6),(-3.6,2.6),(3.6,2.6)):
        T().torna([(.2,0),(.34,.35),(.36,.6),(.30,.62),(.05,.6)],x,y,14).ob('tugla',62,False);t=T()
        t.torna([(.1,.6),(.42,.8),(.5,1.1),(.36,1.45),(.03,1.7)],x,y,12,lambda a,q:1+.16*sin(5*a+q*6));t.ob('selvi',62,False)
def esya():
    t=T();c=T();r=T()
    for x,y,a in((-9.9,6.5,0),(9.9,6.5,0),(-9.9,-5.5,0),(9.9,.2,0),(-2.6,8.0,1),(2.6,8.0,1),(-9.9,-.3,0)):   # yatak/sedir
        w,d=(.55,1.0) if not a else (1.0,.5)
        t.kutu(x-w,x+w,y-d,y+d,.18,.42);c.kutu(x-w+.05,x+w-.05,y-d+.05,y+d-.05,.42,.58);r.kutu(x-w+.08,x+w-.08,y+d-.45,y+d-.08,.58,.76)
        for i in(-1,1):
            for j in(-1,1):t.kutu(x+i*w*.9-.04,x+i*w*.9+.04,y+j*d*.9-.04,y+j*d*.9+.04,0,.2)
    for x,y in((0,7.2),(-8.6,6.0),(8.6,-.4)):t.kutu(x-.45,x+.45,y-.3,y+.3,.55,.62).kutu(x-.05,x+.05,y-.05,y+.05,0,.55)
    t.ob('ahsap',63);c.ob('k2',63);r.ob('k4',63)
    t=T()   # mutfak: ocak ve küpler (sağ ön oda)
    t.kutu(9.5,10.7,-8.6,-4.4,0,.8);t.ob('tugla',64);t=T()
    for i in range(5):t.torna([(.05,.0),(.2,.25),(.26,.55),(.12,.85),(.15,.95)],7.5+i*.55,-8.3,12)
    for i in range(4):t.torna([(.05,.8),(.16,.95),(.17,1.1),(.12,1.15)],10.1,-8.1+i*1.,12)
    t.ob('tugla',64,False)
def ust_kat():
    z=HG+.35;t=L()
    for a in((X0,X1,Y0,-AY),(X0,X1,AY,Y1),(X0,-AX,-AY,AY),(AX,X1,-AY,AY)):t.kutu(*a,HG,HG+.35)
    t.ob('ahsap',40);t=L()
    for e,s,a,b,d in DUV:
        if abs(s) in(9.,11.):d=[(q,q+.7,1.3,2.2) for q in (i*3.1+a+1.6 for i in range(int((b-a-1)/3.1)))] if e=='x' and s<0 else []
        o=.008 if e=='x' else -.008;t.duvar(a-K/2-o,b+K/2+o,z,z+HU2+o,[(p,q,z+u,z+w) for p,q,u,w in d],s-K/2,s+K/2,e)
    t.ob('siva',41);sutunlar(z,HU2-.35,.15,42);t=T()
    for a in((-AX,AX,-AY-.04,-AY+.04),(-AX,AX,AY-.04,AY+.04),(-AX-.04,-AX+.04,-AY,AY),(AX-.04,AX+.04,-AY,AY)):t.kutu(*a,z+.85,z+.95)
    for i in range(30):q=-AX+i*AX*2/29;t.kutu(q-.03,q+.03,-AY-.03,-AY+.03,z,z+.85).kutu(q-.03,q+.03,AY-.03,AY+.03,z,z+.85)
    for i in range(22):q=-AY+i*AY*2/21;t.kutu(-AX-.03,-AX+.03,q-.03,q+.03,z,z+.85).kutu(AX-.03,AX+.03,q-.03,q+.03,z,z+.85)
    t.ob('ahsap',42)
def dam():
    t=L();o=.55;h=HG+.35+HU2;A=[(X0-o,Y0-o,X1+o,Y0-o,-AX+.3,-AY+.3,AX-.3,-AY+.3),(X1+o,Y0-o,X1+o,Y1+o,AX-.3,-AY+.3,AX-.3,AY-.3),(X1+o,Y1+o,X0-o,Y1+o,AX-.3,AY-.3,-AX+.3,AY-.3),(X0-o,Y1+o,X0-o,Y0-o,-AX+.3,AY-.3,-AX+.3,-AY+.3)]
    for q in A:
        mx=[q[i]*.5+q[i+4]*.5 for i in range(4)];l0=math.hypot(q[2]-q[0],q[3]-q[1]);egim(t,q[:4],mx,h+.05,h+1.6,int(l0/.45));egim(t,mx,q[4:],h+1.6,h+.15,int(l0*.6/.45))
    t.ob('kiremit',71)
def avlulu2(x,y,z,w,d,h,a,pid,sv):   # penceresiz dış duvar, iki katlı avlulu ev
    iw,id_=w*.20,d*.20;t=L();t.duvar(-w/2,w/2,0,h,[(-.9,.9,0,2.8)],-d/2,-d/2+.35).kutu(-w/2,w/2,-d/2,d/2,-1,0).kutu(-w/2-.1,w/2+.1,-d/2-.1,d/2+.1,h*.5,h*.5+.2)
    for s2 in(-1,1):t.kutu(min(s2*w/2,s2*(w/2-.35)),max(s2*w/2,s2*(w/2-.35)),-d/2+.352,d/2-.352,0,h-.01)
    t.kutu(-w/2,w/2,d/2-.35,d/2,0,h);t.tasi(x,y,z,a).ob(sv,pid);t=L();o=.5
    A=[(-w/2-o,-d/2-o,w/2+o,-d/2-o,-iw,-id_,iw,-id_),(w/2+o,-d/2-o,w/2+o,d/2+o,iw,-id_,iw,id_),(w/2+o,d/2+o,-w/2-o,d/2+o,iw,id_,-iw,id_),(-w/2-o,d/2+o,-w/2-o,-d/2-o,-iw,id_,-iw,-id_)]
    for q in A:
        mx=[(q[i]*.45+q[i+4]*.55) for i in range(4)];L0=math.hypot(q[2]-q[0],q[3]-q[1]);egim(t,q[:4],mx,h,h+1.8,int(L0/.7));egim(t,mx,q[4:],h+1.8,h-.2,int(L0*.6/.7))
    t.tasi(x,y,z,a).ob('kiremit',pid+1);t=L()
    for i in range(4):
        for j in range(4):
            if i in(0,3) or j in(0,3):ince(t,-iw+i*2*iw/3,-id_+j*2*id_/3,0,h-.3,.22)
    t.kutu(-iw,iw,-id_-.1,-id_+.1,h*.5,h*.5+.3).kutu(-iw,iw,id_-.1,id_+.1,h*.5,h*.5+.3).kutu(-iw-.1,-iw+.1,-id_,id_,h*.5,h*.5+.3).kutu(iw-.1,iw+.1,-id_,id_,h*.5,h*.5+.3)
    t.tasi(x,y,z,a).ob('mermer',pid);L.ob(L().kutu(-iw*.4,iw*.4,-id_*.4,id_*.4,0,.5).tasi(x,y,z,a),'su',pid+2)
def komsular(bugun=False):
    """çevre: alttaki sokak ve teras, üst teras evleri"""
    T().kutu(-70,70,-13.6,40,-9,-.42).ob('duvar',2);t=T();r=random.Random(3)
    for i in range(60):   # teras duvarı taşları
        for j in range(9):t.kutu(-60+i*2+(j%2)*1.+.05,-60+i*2+(j%2)*1.+1.95,-13.72,-13.6,-8.6+j*.92,-8.6+j*.92+.86)
    t.ob('duvar',2);T().kutu(-70,70,-60,-13.6,-9.4,-9).ob('zemin',1);t=T()
    for i in range(44):
        for j in range(4):t.kutu(-55+i*2.5+.05,-55+i*2.5+2.45,-13.4+j*.95,-13.4+j*.95+.9,-.42,-.30+.03*r.random())
    t.ob('yer',1);T().kutu(-70,70,13.,60,-.4,7.6).ob('duvar',3);t=T()
    for i in range(60):
        for j in range(8):t.kutu(-60+i*2+(j%2)+.05,-60+i*2+(j%2)+1.95,12.88,13.,.0+j*.94,.0+j*.94+.88)
    t.ob('duvar',3)
    T().kutu(-70,70,9.6,13,-.42,-.3).ob('yer',1)
if ad in('R4','E4','E3','Y4','E2'):
    kam((14.5,-31,33),(.3,-.6,1.2),54);komsular()
    if ad!='R4':
        zeminler();duvarlar(0,HG,30);boyalar(0,HG,30);sutunlar(0,HG-.35,.21,32);cesme(33);saksilar();esya()
        if ad!='E3':ust_kat();dam()
        q=0
        for x,z,s in((-24.5,0,'siva2'),(24.5,0,'duvar')):avlulu2(x,-1,z,22.5,19,6.4,0,110+q,s);q+=3
        for x in(-26,0,26):avlulu2(x,24.5,8.,23,20,6.2,0,120+q,('siva','siva2','duvar')[q//3%3]);q+=3
        for x in(-24,0,24):avlulu2(x,-29,-9,22,21,5.4,0,140+q,('siva2','duvar','siva')[q//3%3]);q+=3
        H=[(-2.6,-11.6,'k2',.4),(-1.8,-11.9,'k1',-1.),(5.,-11.2,'k4',2.),(8.8,-12.,'k3',.8),(-8.,-11.3,'k1',1.2)]
        for i,(x,y,m,a) in enumerate(H):figur(x,y,-.3,1.68,m,90+i%6,a)
        if ad=='E3':
            for i,(x,y,m,a) in enumerate(((-1.9,-1.6,'k2',.3),(-1.1,-1.9,'k1',-.8),(5.5,-.4,'k3',1.2),(-5.4,2.4,'k4',-.6),(.6,7.6,'k2',.2),(8.6,-6.2,'k1',1.6),(-8.6,.4,'k3',.9),(2.6,4.6,'k4',2.6))):figur(x,y,0,1.68,m,90+i%6,a)
    else:
        r=R4;zeminler();zz=lambda x,y:0.
        # kırık duvarlar: aynı plan
        t=L();tb=[]
        for e,s,a,b,d in DUV:
            n=int((b-a)/.62);q=r.uniform(.6,2.6);tav=2.9 if (e=='x' and s in(PY,Y1)) or (e=='y' and s in(X0,)) else 1.7
            for i in range(n):
                p0,p1=a+(b-a)*i/n,a+(b-a)*(i+1)/n
                if any(p1>w[0]+.1 and p0<w[1]-.1 for w in d):continue
                q=min(tav,max(.25,q+r.uniform(-.55,.5)));(t.kutu(p0,p1,s-K/2,s+K/2,-.1,q) if e=='x' else t.kutu(s-K/2,s+K/2,p0,p1,-.1,q));tb.append((e,s,p0,p1,q))
        t.ob('siva',30);P={k:T() for k in('kirmizi','krem','sari')}
        for e,s,p0,p1,q in tb:   # solmuş boya kalıntıları
            if q<1. or r.random()<.35:continue
            h=q-r.uniform(.1,.5);k=r.choice(('krem','krem','kirmizi','sari'));yo=-1 if e=='x' else (1 if s<0 else -1);u,w=sorted((s+yo*K/2,s+yo*(K/2+.015)))
            (P[k].kutu(p0,p1,u,w,.25,h) if e=='x' else P[k].kutu(u,w,p0,p1,.25,h))
        for k,t in P.items():t.ob(k,30)
        t=T()
        for i,(x,y) in enumerate(SUT):
            h=(3.05,.7,2.2,.5,3.05,1.3,.4,3.05,1.8,.6,2.6,.9)[i%12];t.torna([(.31,0),(.31,.12),(.27,.2),(.21,.28),(.20,h-.05),(.12,h)],x,y,16)
            if h>3:t.torna([(.2,h),(.31,h+.26),(.31,h+.36)],x,y,16)
        t.ob('mermer',32,False);cesme(33,False);t=T()
        for _ in range(150):
            x,y=r.uniform(-10.6,10.6),r.uniform(-8.6,8.6);s2=r.uniform(.08,.34);t.kutu(x,x+s2*1.5,y,y+s2,0,s2*r.uniform(.4,.9))
        t.ob('mermer',34);t=T()
        for qq in range(34):
            x,y=r.uniform(-10.3,10.3),r.uniform(-8.3,8.3);n=len(t.v);m=11;R0=r.uniform(.3,1.0);t.v+=[(x+R0*r.uniform(.6,1.2)*cos(2*pi*i/m),y+R0*r.uniform(.6,1.2)*sin(2*pi*i/m),.013+.0012*qq) for i in range(m)];t.f.append(tuple(n+i for i in range(m)))
        t.ob('zemin',34)
        # komşu evlerin kalıntıları
        G=L();kir=random.Random(9)
        for cx,cy,z in((-24.5,-1,-.4),(24.5,-1,-.4),(-26,24.5,7.6),(0,24.5,7.6),(26,24.5,7.6),(-24,-29,-9),(0,-29,-9),(24,-29,-9)):
            for a,b,c,d in((-10,-8,10,-8),(-10,8,10,8),(-10,-8,-10,8),(10,-8,10,8),(-10,-4,10,-4),(-10,4,10,4),(-5,-8,-5,8),(5,-8,5,8),(-10,0,-5,0),(5,0,10,0)):
                n=int(max(abs(c-a),abs(d-b))/.7);q=kir.uniform(.4,2.6)
                for i in range(n):
                    u=(i+.5)/n;x,y=cx+a+(c-a)*u,cy+b+(d-b)*u;q=min(3.2,max(.15,q+kir.uniform(-.6,.6)))
                    if kir.random()<.08:continue
                    G.kutu(x-(.36 if a!=c else .24),x+(.36 if a!=c else .24),y-(.36 if b!=d else .24),y+(.36 if b!=d else .24),z-.2,z+q)
        G.ob('siva',110);t=T()
        for _ in range(500):
            cx,cy,z=kir.choice(((-24.5,-1,-.4),(24.5,-1,-.4),(-10,24.5,7.6),(12,24.5,7.6),(-14,-29,-9),(14,-29,-9)));x,y=cx+kir.uniform(-12,12),cy+kir.uniform(-9,9);s2=kir.uniform(.12,.5)
            if abs(x)<11.5 and abs(y)<9.4 and z>-1 and z<1:continue
            t.kutu(x,x+s2*1.5,y,y+s2,z-.1,z+s2*.7)
        t.ob('mermer',113)
        # modern koruma yapısı: çelik ayaklar, makaslar, ziyaretçi yolu
        t=T()
        for x in(-12.2,0.,12.2):
            for y,z in((11.2,-.4),(34,7)):t.torna([(.16,z),(.16,17)],x,y,12)
        for y in(11.2,34.):
            for z in(14.2,16.6):t.kutu(-60,60,y-.12,y+.12,z,z+.24)
            for i in range(40):kapsul(t,(-60+i*3,y,14.3),(-58.5+i*3,y,16.7),.07,.07,6);kapsul(t,(-58.5+i*3,y,16.7),(-57+i*3,y,14.3),.07,.07,6)
        w=T()   # yol: evin arkasından ve sağından geçen yükseltilmiş platform
        w.kutu(-40,13.6,10.2,12.4,3.7,3.86).kutu(11.7,13.6,-12.6,10.2,3.7,3.86)
        for i in range(27):t.kutu(-40+i*2,-39.95+i*2,10.2,10.25,3.86,4.9)
        for i in range(12):t.kutu(11.7,11.75,-12.6+i*2,-12.55+i*2,3.86,4.9)
        t.kutu(-40,11.7,10.19,10.25,4.86,4.93).kutu(11.69,11.75,-12.6,10.2,4.86,4.93)
        for x,y in((-30,11.3),(-20,11.3),(-10,11.3),(12.6,11.),(12.6,3),(12.6,-5),(12.6,-12)):t.torna([(.1,-.4),(.1,3.7)],x,y,10)
        t.ob('celik',20);w.ob('zemin',20)
        import bugun as bb
        for i,(x,y) in enumerate(((-9.,11.),(-7.9,11.2),(-3.2,11.1),(-2.2,10.9),(4.,11.2),(5.1,11.),(12.4,7.),(12.7,5.6),(12.5,-1.2),(12.6,-2.6),(12.4,-8.2))):bb.turist(x,y,3.86,i,(0 if y>10.5 else pi/2*3)+r.uniform(-.4,.4))
    NK=dict(avlu=(0,-1.6,.1),cesme=(0,.6,1.7),oda=(-8.8,-5.5,.4),mozaik=(-5.6,-1,.05),mutfak=(9.8,-6,.9),duv=(-2,PY,2.),yol=(12.6,-4,3.9),sut=(-4.5,-3.5,2.8),salon=(0,7.4,.3))
    if ad=='R4':bitir(NK,guc=1.5,gok=(.92,.95,1.),gg=1.15)
    elif ad=='Y4':bitir(NK,gunes=(.5,-.6,.75),guc=.5,gok=(.16,.16,.34),gg=.5) if not [isik(p,e,.6,(1,.34,.07)) for p,e in(((-8,-6.5,11),2600),((7,5.5,11.5),2400),((0,0,4),1600),((9.5,-8.5,10.5),1200),((-9,5,11),1500))] else bitir(NK,gunes=(.5,-.6,.75),guc=.5,gok=(.16,.16,.34),gg=.5)
    else:bitir(NK)
elif ad=='S4':
    kam((-.75,-3.35,1.7),(.35,3.,2.6),16.5);komsular();zeminler();duvarlar(0,HG,30);boyalar(0,HG,30);sutunlar(0,HG-.35,.21,32);cesme(33);saksilar();esya();ust_kat();dam()
    for i,(x,y,m,a) in enumerate(((2.5,-.9,'k2',.9),(3.2,-1.3,'k1',-1.2),(-2.7,2.3,'k3',.4),(5.4,2.6,'k4',1.4),(.9,7.4,'k2',.1),(-5.5,.6,'k1',-1.3))):figur(x,y,0,1.68,m,90+i,a)
    isik((0,7.4,2.6),120,.4);YS=lambda u:((-1.9+1.5*u,-3.35+.75*u,1.45+.75*u),(1.6-1.5*u,3.,2.4-.1*u),16.5+1.5*u);bitir(dict(cesme=(0,.2,1.9),mozaik=(1.4,-4.4,.02),duv=(4.0,PY,1.9),su=(0,-.1,.55)),guc=6.2,gg=2.3,gunes=(-.30,-.42,.95),YOL=YS if len(sys.argv)>4 else None)
elif ad=='H4':
    kam((-.9,-17.5,3.4),(-1.3,2,2.4),50)
    # toprak kesiti
    t=T().kutu(-40,40,0,9,-14,-1.5).kutu(5.11,40,0.004,9,-1.51,-.02).kutu(-40,-9.41,0.004,9,-1.51,-.02);t.ob('toprak',80);t=T();r=random.Random(5)
    for i in range(170):
        x,z=r.uniform(-9,9),r.uniform(-7.5,-1.7);s2=r.uniform(.07,.25);m0=len(t.v);t.torna([(.01,-s2*.6),(s2*.8,-s2*.3),(s2,0),(s2*.7,s2*.45),(.01,s2*.6)],x,-.0,8,lambda a,q:1+.2*sin(3*a+x))
        for e in range(m0,len(t.v)):t.v[e]=(t.v[e][0],t.v[e][1],t.v[e][2]+z)
    t.ob('zemin',80)
    # boşluk: alt zemin, tuğla ayaklar, üst döşeme
    T().kutu(-4.6,5.1,0,6,-1.5,-1.2).ob('tugla',81);t=T()
    for i in range(12):
        for j in range(8):
            x,y=-4.05+i*.735,.12+j*.72
            t.kutu(x-.18,x+.18,y,y+.36,-1.2,-1.1).kutu(x-.18,x+.18,y,y+.36,-.42,-.32)
            for q in range(8):t.kutu(x-.115,x+.115,y+.06,y+.30,-1.1+q*.085,-1.1+q*.085+.07)
    t.ob('tugla',82);T().kutu(-4.6,4.6,0,6,-.32,-.2).ob('tugla',83);T().kutu(-4.6,4.6,0,6,-.2,-.07).ob('krem',83);mozaik(-4.6,4.6,.0,6,0,84,2,.5);T().kutu(-4.6,4.6,5.9,6.2,-1.35,-.3).ob('koyu',81)
    # yan duvarlar: içinde sıcak hava kanalları
    for s2 in(-1,1):
        a,b=sorted((s2*4.6,s2*5.1));T().kutu(a,b,0,6,(-1.2 if s2>0 else -.2),3.4).ob('siva',85);t=T();c=T();u=s2*4.72
        for q in range(9):t.kutu(u-.1,u+.1,-.03,.0,-.1+q*.38,-.1+q*.38+.34);c.kutu(u-.055,u+.055,-.045,-.03,-.06+q*.38,-.06+q*.38+.26)
        t.ob('tugla',86);c.ob('koyu',86)
    # ocak odası (solda, alt kot)
    T().kutu(-9.2,-5.1,0,5,-1.5,-1.35).ob('tugla',87);T().kutu(-9.4,-9.2,0,5,-1.5,2.2).ob('duvar',87);T().kutu(-9.2,-5.1,4.8,5.,-1.35,2.2).ob('siva2',87);T().duvar(0.,5.,-1.2,-.2,[(.35,1.75,-1.2,-.45)],-5.1,-4.6,'y').ob('tugla',88)
    T().kutu(-5.1,-4.6,0,5,-1.5,-1.2).ob('tugla',88)
    t=T();r=random.Random(8)
    for i in range(9):kapsul(t,(-6.1+r.uniform(-.2,.2),.5+i*.14,-1.28+.05*(i%3)),(-4.75,.5+i*.13,-1.2+.05*(i%2)),.055,.05,8)
    for i in range(26):kapsul(t,(-8.9+(i%6)*.16,2.6,-1.25+(i//6)*.15),(-8.9+(i%6)*.16,4.2,-1.25+(i//6)*.15),.07,.07,8)
    t.ob('ahsap',88);t=T()
    for i in range(12):x,y=-5.3+r.random()*.75,.45+r.random()*1.2;t.torna([(.10,-1.2),(.12,-1.0),(.06,-.8),(.004,-.62+r.random()*.12)],x,y,8)
    t.ob('kor',89,False);insan(-7.0,.8,-1.35,pi/2+.1,'k4',90,((.9,-.25),(.95,-.35)),1.66,.35)
    t=L();egim(t,(-9.7,-.2,-9.7,5.2),(-5.1,-.2,-5.1,5.2),2.2,3.1,12);t.ob('kiremit',71)
    # oda
    T().kutu(-4.6,4.6,5.7,6.1,-.1,3.4).ob('siva',85);resim('x',5.699,-1,-4.6,4.6,0,3.4,85,0);resim('y',-4.599,1,.1,5.7,0,3.4,85,1);resim('y',4.599,-1,.1,5.7,0,3.4,85,1)
    t=T();c=T()
    for x,y in((-2.9,4.4),(2.6,4.6)):t.kutu(x-1.1,x+1.1,y-.5,y+.5,.25,.46);c.kutu(x-1.05,x+1.05,y-.45,y+.45,.46,.62);[t.kutu(x+i*.95-.05,x+i*.95+.05,y+j*.42-.05,y+j*.42+.05,0,.25) for i in(-1,1) for j in(-1,1)]
    t.kutu(-.5,.5,2.6,3.2,.6,.67).kutu(-.05,.05,2.85,2.95,0,.6);t.ob('ahsap',63);c.ob('k2',63);T().torna([(.05,.67),(.16,.75),(.2,.86)],0,2.9,14).ob('tugla',63,False)
    figur(-1.5,2.6,0,1.68,'k1',91,.7,False,(.8,-.1));figur(1.7,2.4,0,1.68,'k3',92,-.8,False,(.7,.2));figur(3.4,3.3,0,1.15,'k4',93,-.6)
    # üst kat ve çatı
    T().kutu(-5.1,5.1,0,6.2,3.4,3.7).ob('ahsap',40);T().kutu(-5.1,-4.7,0,6,3.7,6.5).kutu(4.7,5.1,0,6,3.7,6.5).kutu(-5.1,5.1,5.7,6.1,3.7,6.5).kutu(-.2,.2,0,6,3.7,6.5).ob('siva',41);resim('x',5.699,-1,-4.7,-.2,3.7,2.8,41,2);resim('x',5.699,-1,.2,4.7,3.7,2.8,41,3)
    t=T();c=T();t.kutu(-3.9,-1.9,3.6,4.6,3.95,4.15);c.kutu(-3.85,-1.95,3.65,4.55,4.15,4.32);t.kutu(1.6,2.6,3.4,4.2,4.3,4.4).kutu(2.0,2.2,3.7,3.9,3.7,4.3);t.ob('ahsap',63);c.ob('mavi',63);t=T()
    for i in range(4):t.torna([(.05,3.7),(.2,3.95),(.26,4.25),(.12,4.55),(.15,4.65)],3.2+i*.42,5.2,12)
    t.ob('tugla',63,False);figur(1.2,2.8,3.7,1.66,'k2',94,-.5,False,(.7,.0))
    c=T();cati2(c,-5.4,5.4,-.3,6.4,6.5,1.7,.42);c.ob('kiremit',71);v=[(-5.4,-.01,6.5),(5.4,-.01,6.5),(5.4,3.05,8.1),(-5.4,3.05,8.1)]
    for p,e in(((-5.2,.9,-.9),160),((-4.0,1.,-.8),70),((0,2,2.9),190),((-2.5,2,6.),130),((2.5,2,6.),130),((-7,1.,1.4),60)):isik(p,e,.18,(1,.42,.12) if p[2]<0 else (1,.86,.62))
    for i in range(6):isik((-3.2+i*1.4,1.,-.75),26-2.5*i,.1,(1,.40,.12))
    bitir(dict(ayak=(1.2,.1,-.75),ates=(-5.3,.8,-.9),zemin=(2.6,.2,0),kanal=(4.72,0,1.5),b0=(-4.7,-.05,-.72),b1=(4.3,-.05,-.72)),guc=2.4,gunes=(-.35,-.9,.55),gg=.9)
elif ad=='M4':
    kam((-1.,-8.6,1.8),(.45,7,3.5),19);a=5.5;b=8.2;h=7.4;K2=.5
    T().kutu(-a,a,-10,b,-.3,-.01).ob('mermer',60);t=T();u=T();c=T()
    for i in range(10):
        for j in range(17):
            x,y=-a+i*1.1,-10+j*1.07;ic=2<=i<=7 and j<14
            if ic:(t if (i+j)%2 else u).kutu(x+.02,x+1.08,y+.02,y+1.05,-.01,.0);c.kutu(x+.36,x+.74,y+.36,y+.72,0,.006)
    t.ob('yesil',60);u.ob('mor',60);c.ob('sari',60);mozaik(-a,-a+2.2,-10,b,0.,60,0,.36);mozaik(a-2.2,a,-10,b,0.,60,0,.36);mozaik(-a+2.2,a-2.2,b-3.2,b,0.,60,0,.36)
    T().duvar(-a,a,0,h,[(-1.3,1.3,1.0,4.4)],b,b+.5).kutu(-a-.5,-a,-10,b,0,h).kutu(a,a+.5,-10,b,0,h).ob('krem',30)
    def yuzey(e,s,yo,p0,p1,del_=()):
        G=T();W=T();E1=T();E2=T();A=T();Pm=T()
        def q(t,x0,x1,z0,z1,d):
            v,w=sorted((s,s+yo*d));(t.kutu(x0,x1,v,w,z0,z1) if e=='x' else t.kutu(v,w,x0,x1,z0,z1))
        n=max(1,round((p1-p0)/1.9));g=(p1-p0)/n
        for i in range(n):
            x0,x1=p0+i*g,p0+(i+1)*g
            if any(x1>d0+.05 and x0<d1-.05 for d0,d1 in del_):q(W,x0,x1,4.9,6.2,.03);q(G,x0,x1,0,.9,.05);continue
            q(G,x0,x1,0,1.05,.05);q(A,x0,x1,1.05,1.13,.08);q(W,x0+.24,x1-.02,1.2,4.3,.03);q(A,x0,x1,4.36,4.44,.08)
            q(E1,x0+.24,x1-.02,4.52,6.1,.03);q(E2,x0+.42,x1-.2,4.68,5.94,.045);q(W,x0+.58,x1-.36,4.84,5.78,.055);m=(x0+x1)/2+.1;q(G,m-.18,m+.18,5.13,5.49,.07)
            q(Pm,x0,x0+.22,1.13,6.1,.12);q(A,x0-.05,x0+.27,6.1,6.35,.16)
        q(A,p0,p1,6.35,6.6,.2);q(W,p0,p1,6.6,7.0,.05);q(A,p0,p1,7.0,7.2,.25)
        G.ob('yesil',31);W.ob('mor',32);E1.ob('kirmizi',33);E2.ob('sari',33);A.ob('mermer',34);Pm.ob('mermer',34)
    yuzey('x',b,-1,-a,a,((-1.3,1.3),));yuzey('y',-a,1,-10,b);yuzey('y',a,-1,-10,b)
    # arka çeşme nişi
    t=T();n=16
    for i in range(n):
        a0,a1=pi*i/n,pi*(i+1)/n;k=len(t.v);t.v+=[(1.3*cos(a0),b+1.2*sin(a0),1.),(1.3*cos(a1),b+1.2*sin(a1),1.),(1.3*cos(a1),b+1.2*sin(a1),4.4),(1.3*cos(a0),b+1.2*sin(a0),4.4)];t.f.append((k,k+1,k+2,k+3))
    t.ob('mavi',35,False);T().kutu(-1.7,-1.3,b-.3,b,1.,4.4).kutu(1.3,1.7,b-.3,b,1.,4.4).kutu(-1.9,1.9,b-.4,b,4.4,4.75).kutu(-1.8,1.8,b-1.3,b,0,.15).kutu(-1.8,1.8,b-1.3,b-1.1,.15,.8).kutu(-1.8,-1.6,b-1.1,b,.15,.8).kutu(1.6,1.8,b-1.1,b,.15,.8).kutu(-1.3,1.3,b-.1,b+1.2,.8,1.02).ob('mermer',35);T().kutu(-1.6,1.6,b-1.1,b,.4,.62).ob('su',35);figur(0,b+.45,1.02,2.3,'heykel',36,0,True,(.8,-.1))
    t=T()
    for x in(-.5,0,.5):
        for u,w in(((x,b-.1,1.05),(x,b-.4,.95)),((x,b-.4,.95),(x,b-.5,.6))):kapsul(t,u,w,.035,.03,6)
    t.ob('beyaz',35)
    # ahşap, altın yaldızlı kasetli tavan
    T().kutu(-a,a,-10,b,h+.3,h+.4).ob('kirmizi',37);t=T();c=T()
    for i in range(8):x=-a+i*2*a/7;t.kutu(x-.12,x+.12,-10,b,h-.05,h+.3)
    for j in range(13):y=-10+j*1.52;t.kutu(-a,a,y-.12,y+.12,h-.03,h+.29)
    for i in range(7):
        for j in range(12):x,y=-a+(i+.5)*2*a/7,-10+(j+.5)*1.52;c.torna([(.34,h+.2),(.34,h+.3)],x,y,14);c.torna([(.12,h+.1),(.16,h+.2)],x,y,10)
    t.ob('ahsap',37);c.ob('altin',37)
    # yemek sedirleri + masalar
    t=T();c=T();k=T();ma=T()
    for x,y,yat in((-4.2,-3.4,0),(-4.2,-.4,0),(-4.2,2.6,0),(4.2,-1.8,0),(4.2,1.2,0),(4.2,4.0,0),(-2.4,5.6,1),(2.4,5.6,1)):
        w,d=(.6,1.15) if not yat else (1.15,.6);t.kutu(x-w,x+w,y-d,y+d,.38,.52);c.kutu(x-w+.04,x+w-.04,y-d+.04,y+d-.04,.52,.68);k.kutu(x-w+.08,x+w-.08,y+d-.42,y+d-.08,.68,.88)
        for i in(-1,1):
            for j in(-1,1):t.torna([(.06,0),(.035,.12),(.06,.2),(.05,.38)],x+i*w*.88,y+j*d*.92,8)
        sx=1.25*(1 if x<0 else -1) if not yat else 0;sy=0 if not yat else -1.2;ma.torna([(.22,0),(.06,.1),(.05,.5),(.42,.56),(.42,.61)],x+sx,y+sy,16)
        for q in range(3):k.torna([(.03,.61),(.08,.66),(.09,.7)],x+sx+.2*cos(q*2.1),y+sy+.2*sin(q*2.1),8)
    t.ob('ahsap',63);c.ob('k2',63);k.ob('sari',63);ma.ob('mermer',63)
    for i,(x,y,m,r) in enumerate(((-1.6,.2,'k1',.7),(-.7,.7,'k4',-.9),(1.5,2.6,'k3',-.3),(.4,3.4,'k2',.5),(2.3,-1.2,'k1',1.9),(-2.6,3.9,'k3',.8))):figur(x,y,0,1.7,m,90+i,r,False,(.6,.1))
    for p,e in(((0,-6,5.6),900),((0,2,5.8),800),((-3.6,5,3),120),((3.6,5,3),120),((0,-9.5,3.5),500)):isik(p,e,.8,(1,.84,.62))
    bitir(dict(duv=(a-.05,3.2,3.),tavan=(0,3,h),cesme=(0,b,3.),zemin=(0,-.6,0)),guc=.5,gg=.8)
elif ad in('U4','V4'):
    # geniş görünüm: genel.py / bugun.py şehri, yamaç evler parselinde üç teras × iki ev
    YER=[(r,i) for r in range(3) for i in range(2)]
    def yer(r,i):y=-32.-i*27+r*1.5;x=xs(y)-24-r*25.5;return x,y
    ZT=[7.,16.5,26.5]
    def parsel():
        t=T()
        for r,i in YER:x,y=yer(r,i);t.kutu(x-12.8,x+12.9,y-13.6-.01*r,y+13.5+.01*r,-4,ZT[r]-.05)
        t.ob('duvar',22)
    zs=_src.split("def sehir():")[1].split("def halk_genel():")[0]
    a0=zs.index("    # Yamaç evler:");a1=zs.index("    # kentin geri kalanı")
    kod="def sehir4():"+zs[:a0]+"    yamac()\n"+zs[a1:]
    def yamac():
        parsel();q=0
        for r,i in YER:
            x,y=yer(r,i);avlulu2(x,y,ZT[r],24.5,24.,6.8,pi/2,142+q,('siva','siva2','duvar')[(i+r)%3]);q+=4
    kam((66,-104,72),(-30,-34,13.5),46);S.camera.data.clip_end=12000
    if ad=='U4':
        exec(_src.split('def avlulu(')[1].join(['def avlulu(','']).split('def stoa(')[0].replace('-d/2,d/2,0,h)','-d/2+.352,d/2-.352,0,h-.01)'),globals());exec(kod,globals());sehir4();basamak();cephe();heykeller();ust();dis_duvar();cati();halk_genel()
    else:
        import bugun as bb
        bs=open('/home/claude/c/bugun.py',encoding='utf-8').read();bz=bs.split("def sehir_bugun(turistler=True):")[1];c0=bz.index("    # Yamaç Evler'in modern");c1=bz.index("    # ağaçlar, makilik")
        def ort():   # koruma yapısı: basamaklı, yarı saydam beyaz çatı
            c=T();k=T();parsel()
            for r in range(3):
                xa=min(yer(r,i)[0] for i in(0,1))-13.4;xb=max(yer(r,i)[0] for i in(0,1))+13.2;z=ZT[r]+9.4
                n=6
                for q in range(n):
                    p0,p1=xa+(xb-xa)*q/n,xa+(xb-xa)*(q+1)/n;c.kutu(p0+.12,p1-.12,-75,-16.5,z+.18*(q%2),z+.32+.18*(q%2))
                for j in range(13):y=-75+j*58.5/12;k.kutu(xa,xb,y-.14,y+.14,z+.5,z+.8);k.torna([(.2,ZT[r]-1),(.2,z)],xb-.3,y,8)
                for q in range(11):
                    zz=z-.8-q*.8
                    if zz>ZT[r]+.6:c.kutu(xb-.1,xb,-75,-16.5,zz,zz+.55);c.kutu(xa,xb,-75.1,-75,zz,zz+.55)
            c.ob('beyaz',20);k.ob('celik',21)
        G=dict(bb.__dict__);G['ort']=ort;exec("def sb(turistler=True):"+bz[:c0]+"    ort()\n"+bz[c1:],G);G['sb'](True);basamak();cephe(True,True);heykeller();ust(True,True)
    n={}
    for r in range(3):x,y=yer(r,1);n[f't{r+1}']=(x+8,y,ZT[r]+8.6)
    n['mer']=(yer(1,0)[0],-45,ZT[1]);n['kut']=(0,-2,17)
    bitir(n,gunes=(.35,-.62,.66),YOL=(lambda u:((66-34*u,-104+44*u,72-36*u),(-30-4*u,-34-10*u,13.5+5*u),46)) if len(sys.argv)>4 else None)
