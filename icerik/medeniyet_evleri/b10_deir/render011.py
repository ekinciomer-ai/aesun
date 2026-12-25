"""Bölüm 10 · Deir el-Medine. VD bugün geniş, UD MÖ 1200 geniş, RD bugün yakın, DD ev tamam, KD üstü kalkmış kesit, SD sokak, SL salon, MK mutfak,
CD su, PD maaş, GD grev, TD mezar içi. Ev sokağa y=0'da açılır, arkaya +y uzanır. Yerleşim, eşya dağılımı ve duvar resimleri temsilîdir."""
from ortak import *
import bugun as bb
for a,c in dict(badana=(.93,.89,.78),kerpic=(.62,.46,.30),dam=(.74,.60,.42),hasir=(.78,.62,.34),kapi=(.66,.12,.07),keten=(.95,.92,.84),keten2=(.86,.78,.60),kup=(.68,.36,.20),kup2=(.78,.52,.32),su=(.20,.46,.58),bugday=(.88,.66,.22),arpa=(.78,.66,.38),cuval=(.72,.58,.38),bakir=(.72,.36,.16),mavi=(.12,.30,.55),sari=(.90,.66,.18),kirmizi=(.66,.14,.08),yesil=(.18,.46,.36),siyahs=(.08,.06,.05),ekmek=(.70,.42,.16),temel=(.74,.66,.52),siva1=(.88,.80,.62),palmiye=(.26,.42,.14)).items():M[a]=mat(a,c,.9,o=.8)
karis('col',(.80,.66,.44),(.70,.56,.36),.05);karis('col2',(.80,.66,.45),(.72,.58,.38),.35);karis('kaya1',(.78,.62,.40),(.64,.48,.30),.04)
W=5.4;KES=1.45
class G(dict):   # malzeme/kimlik -> yerel ağ
    def __missing__(s,k):s[k]=L();return s[k]
    def koy(s,x,y,z,a):
        for (m,p),t in s.items():
            if t.v:t.tasi(x,y,z,a).ob(m,p)
def dv(g,m,pa,pu,a0,a1,h,dl,d0,d1,eks='x',kes=None):   # duvar; kes verilirse alt/üst iki parça
    for z0,z1,p in(((0,h,pa),) if kes is None else ((0,min(kes,h),pa),(kes,h,pu))):
        if z1<=z0 or p is None:continue
        q=[(a,b,max(z0,u),min(z1,w)) for a,b,u,w in dl if u<z1 and w>z0];g[m,p].duvar(a0,a1,z0,z1,q,d0,d1,eks)
def ev_(x,y,z,a,pid,r,yakin=False,kesik=False,ust=True):
    """kesik: duvarın üstü ayrı kimlikte (30-33); ust=False: üst hiç çizilmez"""
    g=G();k=KES if kesik else None;pu=30 if ust else None;D=[('x',.0,W,3.25,[(2.2,3.3,0,2.1),(.7,1.25,2.25,2.65)],0,.45),('x',.3,W-.3,4.1,[(.9,1.8,0,2.0),(2.2,2.7,3.4,3.75),(3.3,3.8,3.4,3.75)],3.8,4.2),('x',.3,W-.3,4.1,[(.6,1.5,0,2.0)],9.,9.4),('x',.3,W-.3,3.25,[(.6,1.5,0,2.0)],11.8,12.2),('x',0,W,2.2,[],15.1,15.5),('y',9.4,11.8,3.0,[(10.1,10.9,0,1.9)],1.9,2.15)]
    for e,a0,a1,h,dl,d0,d1 in D:dv(g,'badana',pid,pu,a0,a1,h,dl,d0,d1,e,k)
    for xa,xb in((0,.3),(W-.3,W)):
        for ya,yb,h in((.45,3.8,3.25),(3.8,9.4,4.1),(9.4,12.2,3.25),(12.2,15.1,2.2)):dv(g,'badana',pid,pu,ya,yb,h,[],xa,xb,'y',k)
    if not kesik or ust:
        p=31 if kesik else pid+1
        for ya,yb,h in((.45,3.8,2.85),(4.2,9.,3.7),(9.4,11.8,2.85)):g['dam',p].kutu(.3,W-.3,ya,yb,h,h+.2)
        for i in range(6):g['ahsap',p].kutu(.5+i*.85,.66+i*.85,-.16,0,2.72,2.88)
        g['ahsap',p].kutu(2.1,3.4,-.05,.05,2.1,2.28)
        if yakin or r.random()<.6:
            g['hasir',p].kutu(1.,2.6,5.,7.,3.9,3.93)
            if r.random()<.6:[g['ahsap',p].kutu(X,X+.08,Y,Y+.08,3.9,5.3) for X in(.7,3.5) for Y in(4.7,7.4)];g['hasir',p].kutu(.5,3.8,4.5,7.7,5.3,5.38)
            [g['kup',p].torna([(.05,3.05),(.18,3.15),(.22,3.35),(.10,3.55),(.12,3.6)],.9+i*.5,10.3+.3*(i%2),10) for i in range(3)]
    g['kapi',32 if kesik else pid+1].kutu(2.24,3.26,.14,.22,0,KES if kesik else 2.08)
    if kesik and ust:g['kapi',33].kutu(2.24,3.26,.14,.22,KES,2.08)
    [g['kapi',32 if kesik else pid+1].kutu(*q,-.03,.03,0,KES if kesik else 2.1) for q in((2.08,2.2),(3.3,3.42))]
    n=11   # dama çıkan merdiven
    for i in range(n):g['badana',64 if kesik else pid].kutu(4.15,W-.32,14.9-(i+1)*.245,14.9-i*.245,0,(i+1)*3.05/n)
    g['kerpic',65 if kesik else pid+1].torna([(.62,0),(.66,.35),(.58,.75),(.36,1.02),(.16,1.12),(.15,1.05)],2.7,14.2,18)
    if yakin:
        g['siyahs',66].kutu(2.45,2.95,13.50,13.58,.12,.48)
        [kup_(g['kup',67],.75+.5*(i%2)*.0,14.5-i*.62,0,1.25) for i in range(2)]
        g['temel',68].kutu(2.6,3.9,12.35,12.95,0,.42);g['temel',68].kutu(2.85,3.65,12.45,12.85,.42,.5)   # öğütme taşı
        [g['ekmek',69].torna([(.12,.50),(.15,.55),(.09,.62),(.01,.63)],2.95+i*.28,12.65,10) for i in range(3)]
        g['zemink',37].kutu(.3,W-.3,.45,15.1,-.2,.02)
        # giriş: kapalı sunak-sedir
        g['badana',70].kutu(3.5,5.1,2.3,3.8,0,.72).kutu(3.5,3.62,2.3,3.8,.72,1.4).kutu(3.62,4.0,2.3,2.42,.72,1.4).kutu(4.7,5.1,2.3,2.42,.72,1.4);[g['badana',70].kutu(4.05,4.65,2.3-.22*(q+1),2.3-.22*q,0,.72-.22*(q+1)) for q in range(2)];g['kirmizi',71].kutu(3.62,3.98,2.27,2.31,.85,1.3).kutu(4.72,5.05,2.27,2.31,.85,1.3)
        g['hasir',72].kutu(.6,2.1,1.2,3.3,.02,.05);kup_(g['kup2',67],.7,3.2,.02,.9)
        # salon: sütun, sedir, kiler ağzı, niş
        t=g['temel',73];t.torna([(.36,.02),(.38,.10),(.34,.16)],2.75,6.7,20);h=3.7;g['kirmizi',74].torna([(.17,.16),(.15,h-.7)],2.75,6.7,20);g['yesil',74].torna([(.15,h-.7),(.18,h-.5),(.27,h-.2),(.30,h-.04)],2.75,6.7,20)
        g['badana',75].kutu(4.05,5.1,5.,8.7,0,.46);g['hasir',76].kutu(4.12,5.05,5.1,8.6,.46,.50);g['mavi',76].kutu(4.2,5.0,5.3,6.1,.5,.62).kutu(4.2,5.0,7.5,8.3,.5,.62)
        g['siyahs',77].kutu(.55,1.5,6.9,8.4,.021,.03);[g['temel',78].kutu(.6,1.45,6.95+q*.3,7.2+q*.3,.03,.10-.012*q) for q in range(3)];g['ahsap',79].kutu(.42,.55,6.85,8.45,.02,.14).kutu(1.5,1.63,6.85,8.45,.02,.14).kutu(.42,1.63,8.4,8.5,.02,.14).kutu(1.66,1.74,6.9,8.4,.02,1.02)
        g['hasir',72].kutu(1.95,3.9,4.7,6.1,.02,.05);g['ahsap',80].kutu(2.4,3.2,5.1,5.6,.36,.42);[g['ahsap',80].kutu(X,X+.06,Y,Y+.06,.02,.36) for X in(2.42,3.12) for Y in(5.12,5.52)];[g['ekmek',69].torna([(.10,.42),(.13,.47),(.01,.53)],2.6+i*.3,5.35,10) for i in range(2)]
        g['kirmizi',71].kutu(2.2,3.3,8.94,9.,.3,1.4);g['sari',71].kutu(2.35,3.15,8.92,8.95,.45,1.4)
        # arka oda: sandık, hasır, sepet
        g['ahsap',80].kutu(3.9,5.0,10.6,11.5,.02,.6);g['sari',81].kutu(3.86,5.04,10.56,11.54,.6,.7);g['hasir',72].kutu(2.4,3.6,9.6,11.6,.02,.09);kup_(g['kup',67],.6,11.4,.02,1.)
    g.koy(x,y,z,a)
M['zemink']=mat('zemink',(.72,.58,.40),.95,o=.8)
def kup_(t,x,y,z,s=1.):t.torna([(.04*s,z),(.16*s,.10*s+z),(.25*s,.34*s+z),(.26*s,.56*s+z),(.17*s,.80*s+z),(.14*s,.86*s+z),(.18*s,.92*s+z)],x,y,14)
def yuz(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.034)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98);t=L();kapsul(t,(0,-b*.052,b*.925),(0,-b*.063,b*.904),.007,.013,7);t.tasi(x,y,z,g).ob('ten',98,False)
KOL=(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.55,-.15),(.55,-.15)),((.1,.75),(.1,-.5)),((.35,.35),(.35,.35)),((.30,-.12),(.30,-.12)),((.7,.35),(.1,-.5)))
def erk(x,y,z,g,i=0,k=0,b=1.64):   # keten etekli usta
    yuz(x,y,z,g,b);insan(x,y,z,g,'ten',90+i%6,KOL[k],b,0,.08,.10);t=L();t.torna([(b*.150,b*.27),(b*.142,b*.36),(b*.128,b*.46),(b*.108,b*.56),(b*.100,b*.585)],0,0,22,lambda a,q:(1-.26*abs(sin(a)))*(1+.03*sin(13*a)));t.tasi(x,y,z,g).ob('keten' if i%3 else 'keten2',90+i%6)
def kad(x,y,z,g,i=0,k=0,b=1.55):
    yuz(x,y,z,g,b);insan(x,y,z,g,'keten',90+i%6,KOL[k],b,0,.05,.98);t=L();t.torna([(b*.075,b*.76),(b*.082,b*.84),(b*.070,b*.93)],0,b*.030,14,lambda a,q:1 if sin(a)>-.35 else .55);t.tasi(x,y,z,g).ob('sac',90+i%6);t=L();t.torna([(b*.075,b*.775),(b*.098,b*.79),(b*.06,b*.815)],0,0,16);t.tasi(x,y,z,g).ob('mavi',90+i%6)
def omuzluk(x,y,z,g,i,b=1.64):   # omuz sırığında iki su küpü
    erk(x,y,z,g,i,4,b);t=L();kapsul(t,(-.95,.03,b*.84),(.95,.03,b*.84),.025,.025,7);[kapsul(t,(s*.85,.03,b*.84),(s*.85+q,.03,.98),.008,.008,5) for s in(-1,1) for q in(-.10,.10)];t.tasi(x,y,z,g).ob('ahsap',97);t=L();[kup_(t,s*.85,.03,.30,.78) for s in(-1,1)];t.tasi(x,y,z,g).ob('kup',97,False)
def palm(P,pid=7):
    t=T();g=T()
    for x,y,z,h in P:
        ph=x*3;kapsul(g,(x,y,z-.3),(x+.06*h*sin(ph),y,z+h*.82),h*.03,h*.022,8)
        for k in range(13):
            a=ph+k*2*pi/13;X,Y,Z=x+.06*h*sin(ph),y,z+h*.82;R=h*.36;d=.5 if k%2 else .1;pr=[(0,0),(.35*R,.22*R*(1-d)),(.72*R,.05*R-d*.2*R),(R,-.45*R-d*.3*R)]
            for (u,w),(u2,w2) in zip(pr,pr[1:]):
                j=len(t.v);s1,s2=.07*h*(1-.4*u/R),.07*h*(1-.9*u2/R)
                t.v+=[(X+u*cos(a)-s1*sin(a),Y+u*sin(a)+s1*cos(a),Z+w),(X+u*cos(a)+s1*sin(a),Y+u*sin(a)-s1*cos(a),Z+w),(X+u2*cos(a)+s2*sin(a),Y+u2*sin(a)-s2*cos(a),Z+w2),(X+u2*cos(a)-s2*sin(a),Y+u2*sin(a)+s2*cos(a),Z+w2)];t.f.append((j,j+1,j+2,j+3))
    t.ob('palmiye',pid);g.ob('ahsap',pid,False)
def sapel(x,y,z,s=1.,a=0,pid=80,kir=False):   # yamaçta küçük piramitli mezar şapeli
    g=G();g['badana' if not kir else 'temel',pid].duvar(-2.6*s,2.6*s,0,2.6*s,[(-.6*s,.6*s,0,1.8*s)],-2*s,-1.6*s).kutu(-2.6*s,2.6*s,-1.55*s,2*s,-3,2.6*s)
    if not kir:t=g['badana',pid+1];n=len(t.v);q=2.1*s;t.v+=[(-q,-q,2.6*s),(q,-q,2.6*s),(q,q,2.6*s),(-q,q,2.6*s),(0,0,7.*s)];t.f+=[tuple(n+i for i in f) for f in((0,1,4),(1,2,4),(2,3,4),(3,0,4))]
    g.koy(x,y,z,a)
def zemin_(m,X,Y,n,f_,mm=6):
    v=[(X[0]+(X[1]-X[0])*i/(n-1),Y[0]+(Y[1]-Y[0])*j/(n-1)) for j in range(n) for i in range(n)];ob('z',[(x,y,f_(x,y)) for x,y in v],[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],m,mm,False)
def taslar(P,r,m='temel',pid=13):
    t=T()
    for x,y,z,s in P:tirtik(t,x,x+s*1.3,y,y+s,z-.1,z+s*.6,r,s*.12)
    t.ob(m,pid)
def temel_ev(t,x,y,z,a,r,h0=.75):   # bugünkü kalıntı: aynı planın taş temelleri
    g=L()
    for x0,x1,y0,y1 in((0,2.15,0,.5),(3.35,W,0,.5),(.35,.9,3.8,4.25),(1.8,W-.4,3.8,4.25),(.35,.6,9,9.4),(1.5,W-.4,9,9.4),(.35,.6,11.8,12.2),(1.5,W-.4,11.8,12.2),(.03,W-.03,15.05,15.5),(1.85,2.2,9.42,10.1),(1.85,2.2,10.9,11.78),(0,.33,.52,15.03),(W-.33,W,.52,15.03)):
        lx=x1-x0>y1-y0;u,s=(x0,x1) if lx else (y0,y1)
        while u<s-.05:
            q=min(s-u,r.uniform(.4,.8));hh=max(.22,h0*(1+.75*noise.noise(Vector(((x+x0+u)*.35,(y+y0+u)*.35,3))))+r.uniform(-.1,.1));(tirtik(g,u,u+q-.02,y0,y1,-.4,hh,r,.035) if lx else tirtik(g,x0,x1,u,u+q-.02,-.4,hh,r,.035));u+=q
    [tirtik(g,4.15,W-.35,14.9-(i+1)*.3,14.9-i*.3,-.3,(i+1)*.22,r,.02) for i in range(5)];g.torna([(.36,-.1),(.38,.10),(.34,.14)],2.75,6.7,14);tirtik(g,4.05,5.0,5.,8.6,-.2,.34,r,.03)
    g.tasi(x,y,z,a);n=len(t.v);t.v+=g.v;t.f+=[tuple(n+i for i in f) for f in g.f]
YAK=('RD','DD','KD','SD','SL','MK')
if ad in YAK:
    r=random.Random(10);bugun=ad=='RD';kes=ad in('DD','KD','SL','MK')
    {'SD':lambda:kam((-15.5,-2.0,2.15),(4,-1.15,1.75),33),'SL':lambda:kam((1.2,-1.6,7.4),(2.6,6.9,.7),34),'MK':lambda:kam((1.7,7.2,6.),(2.65,13.6,.45),46)}.get(ad,lambda:kam((-2.6,-20.5,25.),(2.5,5.6,.6),84))()
    h_=lambda x,y:-.06+.06*noise.noise(Vector((x*.3,y*.3,1)))+(max(0,y-17.6)*.62+1.6*noise.noise(Vector((x*.12,y*.12,4)))*min(1,max(0,y-17.6)/6))
    zemin_('col2',(-60,66),(-40,90),130,h_)
    if bugun:
        t=T();[temel_ev(t,i*W,0,0,0,r,.8) for i in range(-5,7)];t.ob('temel',30);t=T()
        for i in range(-5,7):
            if i in(-1,0,1):continue
            temel_ev(t,(i+1)*W,-3.2,0,pi,r,.7)
        t.ob('temel',34);t=T();u=-30.
        while u<36:q=r.uniform(.6,1.2);tirtik(t,u,u+q-.03,16.1,17.,-.4,1.3+.7*noise.noise(Vector((u*.2,1,1))),r,.05);u+=q
        t.ob('temel',36);[sapel(x,y,h_(x,y)-.6,1.,.1,80,True) for x,y in((-11,30),(5,33),(18,31))]
        taslar([(x,y,h_(x,y),r.uniform(.12,.5)) for x,y in((r.uniform(-20,26),r.choice((r.uniform(-14,-.6),r.uniform(18,46)))) for _ in range(330))],r)
        for i,(x,y,g) in enumerate(((-6.5,-1.7,1.5),(-5.4,-1.5,1.6),(1.6,-1.8,pi),(2.9,-2.2,pi+.3),(8.6,-1.6,-1.6),(3.4,-6.6,pi-.3),(4.7,-7.,pi),(9.6,-1.9,-1.5))):bb.turist(x,y,0,i,g)
        T().kutu(-1.6,-1.5,-4.4,-4.3,0,1.1).kutu(-2.2,-.9,-4.55,-4.25,1.,1.75).ob('ahsap',38)
    else:
        for i in range(-5,7):
            if i==0 and kes:ev_(0,0,0,0,36,r,True,True,ad=='DD')
            else:ev_(i*W,0,0,0,40+(i+5)*2 if kes else 40+(i+5)*2,r,abs(i)<2 and not kes)
        for i in range(-5,7):
            if ad!='SD' and i in(-1,0,1):continue
            ev_((i+1)*W,-3.2,0,pi,100+(i+5)*2,r)
        T().kutu(-40,46,16.1,17.0,-.3,3.0).ob('kerpic',34);T().kutu(-40,46,-3.2,0,-.3,.0).ob('zemink',35)
        [sapel(x,y,h_(x,y)-.6,1.05,.0,130+i*2) for i,(x,y) in enumerate(((-13,27),(-3,31),(7.5,28),(17,32),(-9,39),(3,42),(13,43)))]
        taslar([(x,y,h_(x,y),r.uniform(.12,.4)) for x,y in((r.uniform(-20,26),r.uniform(18,46)) for _ in range(120))],r)
        if ad!='SD':   # açık avlu: küpler, tezgâh, insanlar
            T().kutu(-5.6,11,-19,-3.2,-.3,.0).ob('zemink',35);t=T();[kup_(t,-3.6+i*.62,-3.9-.35*(i%2),0,1.1) for i in range(5)];t.ob('kup',14,False)
            t=T();[t.kutu(X,X+.1,Y,Y+.1,0,2.2) for X in(6.1,9.4) for Y in(-6.6,-4.2)];t.ob('ahsap',15);T().kutu(5.8,9.8,-6.9,-3.9,2.2,2.3).ob('hasir',16);T().kutu(6.4,9.2,-5.6,-4.9,.0,.7).ob('ahsap',17);t=T();[t.torna([(.12,.7),(.2,.8),(.22,.95),(.02,.96)],6.7+i*.5,-5.25,12) for i in range(5)];t.ob('kup2',17,False)
            for f,x,y,g,i,k in((erk,.6,-1.6,1.5,0,0),(kad,4.2,-1.8,-1.5,1,2),(kad,-3.0,-2.9,.3,3,1),(erk,6.9,-6.2,pi,2,1),(erk,-6.4,-1.5,1.6,4,0),(kad,9.4,-1.6,-1.4,5,0),(erk,2.0,-6.8,2.4,1,0),(erk,1.1,-7.6,-.6,3,6),(kad,8.3,-6.3,pi-.3,4,2),(erk,-1.6,-8.4,pi,5,0),(erk,4.6,-9.6,pi+.4,2,0)):f(x,y,0,g,i,k)
            omuzluk(-1.4,-1.5,0,1.5,1);omuzluk(2.0,-4.4,0,pi-.2,3)
            if ad!='DD':   # ev halkı
                kad(1.6,1.3,.02,.5,0,2);erk(3.4,4.75,.02,pi/2+.3,2,0);kad(2.1,5.0,.02,.7,1,1);kad(1.7,13.6,.02,pi/2+.3,4,2);erk(4.5,6.9,.02,-pi/2,3,5) if ad=='KD' else None;kad(3.3,10.3,.02,.3,5,0);erk(4.6,13.3,1.6,pi,1,0,1.6) if 0 else None
                if ad=='SL':isik((2.6,5.2,3.4),60,.4)
                if ad=='MK':isik((2.7,13.3,.5),16,.1,(1,.5,.18))
        else:
            for f,x,y,g,i,k in((erk,-10.2,-1.0,-1.5,0,0),(kad,-8.8,-2.5,1.5,1,2),(erk,-3.4,-1.0,pi/2+pi,2,1),(kad,-2.6,-2.2,1.2,3,0),(erk,3.,-1.3,-1.6,4,0),(kad,6.,-2.3,1.6,5,0),(erk,10,-1.6,-1.5,1,0),(kad,-6.2,-.75,pi/2,4,0)):f(x,y,0,g,i,k)
            omuzluk(-6.6,-1.75,0,-1.55,3) ;t=T();[kup_(t,-11.2+i*5.4+(i%2)*.6,-.42,0,1.15) for i in range(5)];[kup_(t,-9.3+i*5.4,-2.85,0,1.) for i in range(4)];t.ob('kup',14,False)
    bitir(dict(mer=(2.7,0,0),ev=(2.7,6,4),giris=(1.4,2.3,.1),salon=(2.75,6.7,2.6),mut=(2.7,14.2,1.1),mer1=(4.6,13.2,2.2),kiler=(1.05,7.6,.1),sedir=(4.6,6.9,.6),kapi=(2.75,0,1.6),kapi2=(W*-1+2.75,0,1.4),firin=(2.7,14.1,1.),ocak=(2.7,13.5,.3),ogut=(3.2,12.6,.5),dam=(2.7,10.6,3.1),kupler=(-2.4,-4.1,.8),sap=(7.5,28,14),sutun=(2.75,6.7,3.),duv=(-2.65,0,2.4)),gunes=(-.50,-.55,.68) if ad!='SD' else (-.55,-.35,.75),guc=4.0,gg=.85)
elif ad in('CD','PD','GD'):   # köy kapısı önü
    r=random.Random({'CD':1,'PD':2,'GD':3}[ad]);kam((-4.2,-15.5,5.9) if ad!='GD' else (-3.,-16,7.6),(-.4,1.2,2.9) if ad!='GD' else (0,-.8,2.2),56)
    h_=lambda x,y:-.05+.06*noise.noise(Vector((x*.3,y*.3,1)))+max(0,y-40)*.6+max(0,abs(x)-26)*.5*(y>4)
    zemin_('col2',(-70,70),(-24,130),130,h_);T().duvar(-26,26,0,3.4,[(-1.4,1.4,0,3.4)],4,4.9).ob('kerpic',30);T().kutu(-1.9,-1.3,3.8,5.1,0,3.84).kutu(1.3,1.9,3.8,5.1,0,3.84).kutu(-2.1,2.1,3.7,5.2,3.3,3.9).ob('badana',31)
    for i in range(6):   # sokak iki yanında evler
        ev_(1.9,5.6+i*W,0,-pi/2,40+i*4,r) if 0 else None
        ev_(-1.7,5.6+i*W,0,pi/2,40+i*4,r);ev_(1.7,5.6+(i+1)*W,0,-pi/2,42+i*4,r)
    [sapel(x,y,h_(x,y)-.8,1.6,.0,130+i*2) for i,(x,y) in enumerate(((-24,58),(-9,63),(7,60),(23,64),(-2,76),(15,80),(-17,79)))]
    taslar([(r.uniform(-9,9),r.uniform(-12,3.4),0,r.uniform(.03,.09)) for _ in range(60)],r);palm([(-6.9,3.1,0,7.5),(-8.2,2.2,0,6)] if ad=='CD' else [])
    if ad=='CD':
        t=T();[kup_(t,-6.4+i*.78,2.9+.25*(i%2),0,1.75) for i in range(6)];[kup_(t,2.5+i*.8,3.0,0,1.7) for i in range(4)];t.ob('kup',14,False);t=T();[t.torna([(.27,1.50),(.27,1.52)],-6.4+i*.78,2.9+.25*(i%2),14) for i in range(6)];t.ob('su',15)
        omuzluk(-1.9,-1.6,0,pi-.5,1);omuzluk(1.6,-4.4,0,pi+.25,3);omuzluk(3.6,-7.4,0,pi+.35,0);omuzluk(.3,1.6,0,pi,4)
        for x,y,g,i,k in((-4.4,1.5,pi+.1,1,2),(-2.6,1.4,pi+.4,3,1),(4.,1.6,pi-.2,5,2)):kad(x,y,0,g,i,k);t=L();kup_(t,0,-.62,1.12,.62);t.tasi(x,y,0,g).ob('kup2',16,False)
        for x,y,g,i in((-.7,-.2,.2,2),(4.6,-2.2,pi-.4,0)):kad(x,y,0,g,i,3);t=L();kup_(t,0,0,1.55,.62);t.tasi(x,y,0,g).ob('kup2',17,False)
        erk(-6.6,-1.2,0,-1.3,5,0)
    if ad=='PD':
        t=T();[t.torna([(1.35,0),(1.05,.35),(.6,.75),(.15,1.02),(.01,1.05)],-4.6,.6,26,lambda a,q:1+.05*sin(5*a))];t.ob('bugday',14,False);t=T();[t.torna([(1.15,0),(.9,.3),(.5,.65),(.12,.88),(.01,.9)],-2.1,1.7,26,lambda a,q:1+.05*sin(4*a+1))];t.ob('arpa',15,False)
        t=T()
        for i in range(11):x,y,z=((-6.6+(i%4)*.72,2.9,0) if i<4 else (-6.2+(i%3)*.75,2.95,.62) if i<7 else (2.2+(i%4)*.75,2.8,0));t.torna([(.22,z),(.34,z+.12),(.35,z+.45),(.24,z+.62),(.09,z+.70),(.15,z+.82)],x,y,14,lambda a,q:1+.05*sin(4*a+i))
        t.ob('cuval',16,False);t=T();[kup_(t,1.6+(i%6)*.55,.6+.5*(i//6),0,1.0) for i in range(18)];t.ob('kup',17,False)
        T().kutu(-1.0,.9,-2.6,-1.2,.0,.04).ob('hasir',18);T().kutu(-.55,.55,-2.35,-1.75,.04,.62).ob('ahsap',19);T().kutu(-.45,.4,-2.3,-1.85,.62,.65).ob('keten',20);erk(0,-1.35,.04,0,0,2);erk(-3.3,-.9,0,-.6,3,2);t=L();t.torna([(.05,1.0),(.2,1.05),(.26,1.2),(.02,1.22)],0,-.6,14);t.tasi(-3.3,-.9,0,-.6).ob('hasir',21)
        for i,(x,y,g,k) in enumerate(((.2,-4.,pi,2),(.9,-5.2,pi+.1,0),(1.5,-6.4,pi+.2,0),(2.3,-7.5,pi+.25,5),(3.2,-8.6,pi+.3,0))):erk(x,y,0,g,i,k)
        erk(3.0,-1.0,0,pi-.3,1,2);t=L();kup_(t,0,-.55,1.0,.62);t.tasi(3.0,-1.,0,pi-.3).ob('kup',22,False);erk(-5.4,-3.6,0,pi/2+.6,4,4);t=L();t.torna([(.2,1.42),(.32,1.52),(.30,1.8),(.1,1.95)],.05,.05,14);t.tasi(-5.4,-3.6,0,pi/2+.6).ob('cuval',23,False)
    if ad=='GD':
        t=T();a_=T();s_=T()   # yere bırakılmış aletler: tokmak, keski, sepet
        for i in range(17):
            x,y,g=r.uniform(-2.6,2.6),r.uniform(-7.4,-4.6),r.random()*6;kapsul(a_,(x,y,.05),(x+.6*cos(g),y+.6*sin(g),.05),.022,.022,6)
            if i%2:kapsul(a_,(x+.55*cos(g),y+.55*sin(g),.09),(x+.85*cos(g),y+.85*sin(g),.09),.10,.12,10)
            else:kapsul(t,(x+.6*cos(g),y+.6*sin(g),.05),(x+.88*cos(g),y+.88*sin(g),.05),.03,.012,6)
        [s_.torna([(.20,0),(.28,.12),(.30,.30),(.26,.31),(.1,.12)],x,y,16) for x,y in((-2.9,-5.2),(3.,-6.4),(1.2,-4.3))];t.ob('bakir',14);a_.ob('ahsap',15);s_.ob('hasir',16)
        for i,(x,y,g,k) in enumerate(((-2.2,-2.9,.2,5),(-1.2,-2.5,.1,3),(-.1,-2.9,0,5),(1.,-2.5,-.1,6),(2.1,-2.9,-.25,5),(3.2,-2.4,-.3,0),(-3.3,-2.2,.3,0),(-2.7,-1.2,.2,3),(-1.7,-1.,.1,5),(-.6,-1.3,0,0),(.5,-1.,0,3),(1.6,-1.2,-.1,5),(2.7,-.9,-.2,6),(-1.2,.6,0,0),(0,.5,0,5),(1.2,.7,0,3),(-4.4,-1.2,.5,5),(4.3,-1.2,-.5,5))):erk(x,y,0,g,i,k,1.6+.09*((i*7)%3))
        erk(-4.6,-6.0,0,-2.0,2,6);t=T();t.kutu(-5.2,-3.9,-5.9,-5.,0,.0);kad(4.9,1.5,0,-.3,4,0);kad(-5.4,1.7,0,.3,1,0)
    bitir(dict(mer=(0,3.8,1.5),kupl=(-4.4,2.9,1.4),tas=(1.6,-4.4,1.4),bugday=(-4.6,.6,.9),arpa=(-2.1,1.7,.8),bira=(3.0,.8,.8),yazici=(0,-1.4,1.4),alet=(.0,-6.,.1),top=(0,-2,1.6)),gunes=(-.50,-.62,.60),guc=4.0,gg=.85)
elif ad=='TD':   # kaya mezarında çalışma: resimler özgün, temsilî
    r=random.Random(4);kam((-1.2,-7.4,2.6),(.05,2,1.75),42);T().kutu(-4,4,-14,5,-.3,0).ob('kaya1',10);T().kutu(-4,4,5,5.4,0,4).ob('siva1',11);T().kutu(-4.4,-4,-14,5.4,0,4).kutu(4,4.4,-14,5.4,0,4).ob('siva1',12);T().kutu(-4,4,-14,5,4,4.3).ob('mavi',13)
    t=T();[t.torna([(.01,3.985),(.055 if q%2 else .055,3.98)],-3.7+i*.42,-3.5+j*.5,5) for q,(i,j) in enumerate((i,j) for i in range(18) for j in range(17))];t.ob('sari',14)
    for y0,s in((4.96,0),):   # arka duvar kuşakları
        for z,m in((.0,'kirmizi'),(.35,'sari'),(.5,'mavi'),(3.45,'sari'),(3.6,'kirmizi'),(3.75,'yesil')):T().kutu(-4,4,y0-.01,5,z,z+.14).ob(m,15)
        t=T();[t.kutu(-3.9+i*.26,-3.78+i*.26,4.94,5,3.2,3.42) for i in range(31)];t.ob('mavi',16)
    for s in(-1,1):
        for z,m in((.35,'sari'),(.5,'mavi'),(3.45,'sari'),(3.6,'kirmizi')):T().kutu(*sorted((s*4,s*3.98)),-14,5,z,z+.14).ob(m,15)
    def res(x,z,g,m,b,k,pid,yarim=False):   # duvara yassı, profilden boyanmış figür
        n=len(OB);insan(x,0,z,g,'ten' if m is None else m,pid,KOL[k],b,0,.12,.10 if m is None else .97)
        if m is None:t=L();t.torna([(b*.15,b*.27),(b*.13,b*.46),(b*.10,b*.585)],0,0,16);t.tasi(x,0,z,g).ob('keten',pid)
        for o in OB[n:]:o.scale=(1,.05,1);o.location=(0,4.95,0)
    [res(x,.78,pi/2 if x<1 else -pi/2,m,1.95,k,20+i) for i,(x,m,k) in enumerate(((-3.2,None,6),(-2.2,'keten',1),(-1.2,None,1),(1.9,'yesil',6),(2.9,'kirmizi',1)))]
    t=T();u=T();rk=random.Random(9)   # özgün işaret sütunları
    for i in range(5):
        x=-.55+i*.42
        for j in range(9):
            z=3.0-j*.24;q=rk.randrange(5);g=(t,u)[(i+j)%2]
            if q==0:g.kutu(x,x+.24,4.95,5,z,z+.05).kutu(x+.1,x+.15,4.95,5,z,z+.17)
            elif q==1:n=len(g.v);g.torna([(.004,0),(.08,0),(.08,.02)],0,0,12);g.v[n:]=[(x+.12+a,4.97-c,z+.09+b) for a,b,c in g.v[n:]]
            elif q==2:[g.kutu(x+.02+k*.08,x+.06+k*.08,4.95,5,z,z+.16) for k in range(3)]
            elif q==3:g.kutu(x,x+.24,4.95,5,z+.12,z+.16).kutu(x,x+.04,4.95,5,z,z+.16)
            else:g.kutu(x+.02,x+.22,4.95,5,z+.05,z+.10)
        t.kutu(x-.10,x-.08,4.95,5,.75,3.2)
    t.ob('siyahs',18);u.ob('kirmizi',19);T().kutu(-1.7,1.7,1.3,3.1,0,.35).kutu(-1.5,1.5,1.45,2.95,.35,1.15).ob('temel',30);T().kutu(-1.62,1.62,1.35,3.05,1.15,1.3).ob('siva1',31);t=T();[t.kutu(-1.42+i*.36,-1.18+i*.36,1.42,1.46,.5,1.0) for i in range(8)];t.ob('mavi',32)
    a=T();[a.kutu(x,x+.09,y,y+.09,0,1.0) for x in(-3.6,-1.9) for y in(3.3,4.4)];a.kutu(-3.8,-1.7,3.2,4.6,1.0,1.08);[kapsul(a,(x,1.6,0),(x,3.3,1.05),.03,.03,6) for x in(-3.,-2.55)];[kapsul(a,(-3.,1.6+k*.34,.2*k+.02),(-2.55,1.6+k*.34,.2*k+.02),.02,.02,5) for k in range(1,5)];a.kutu(2.2,3.6,.2,.9,0,.45);a.ob('ahsap',33)
    erk(-2.7,4.0,1.08,pi+.1,1,6);erk(2.4,3.9,0,pi-.2,3,6);erk(.2,.3,0,pi+.1,0,2);erk(-3.0,-.8,0,pi/2+.8,4,0);erk(3.1,-.9,0,pi+.5,5,5);erk(-.9,3.8,0,pi,2,3)
    t=T();[t.torna([(.07,z),(.10,z+.08),(.09,z+.12)],x,y,12) for x,y,z in((2.5,.5,.45),(2.8,.6,.45),(3.1,.45,.45),(-2.1,3.6,1.08),(-2.0,3.9,1.08))];t.ob('kup2',34,False);t=T();[t.torna([(.03,z+.11),(.075,z+.13),(.01,z+.14)],x,y,10) for x,y,z in((2.5,.5,.45),(-2.1,3.6,1.08))];t.ob('kirmizi',35);t=T();[t.torna([(.03,z+.11),(.075,z+.13),(.01,z+.14)],x,y,10) for x,y,z in((2.8,.6,.45),(-2.,3.9,1.08))];t.ob('mavi',35)
    M['alev']=mat('alev',(1.,.6,.15),.6);t=T();f=T()
    for x,y,z in((-1.1,1.7,1.3),(1.2,1.7,1.3),(3.4,.6,.45),(-3.5,1.0,.0),(3.5,3.6,.0)):t.torna([(.06,z),(.13,z+.05),(.14,z+.08)],x,y,14);f.torna([(.02,z+.07),(.04,z+.12),(.02,z+.19),(.003,z+.25)],x,y,8);isik((x,y-.15,z+.55),38,.12,(1,.66,.32))
    t.ob('kup',36);f.ob('alev',37);isik((0,-3.5,3.4),170,1.2,(1,.84,.62));isik((-1,2.6,3.5),60,.4,(1,.80,.55));taslar([(r.uniform(-3.6,3.6),r.uniform(-3.5,1.),0,r.uniform(.06,.2)) for _ in range(34)],r)
    bitir(dict(ressam=(-2.7,4.,2.6),mer=(0,5,2.),lahit=(0,1.4,.9),duv=(2.4,4.9,2.2)),gunes=(0,-1,.2),guc=0.1,gg=.35)
else:   # VD / UD geniş
    yeni=ad=='UD';kam((-52,-150,96),(5,20,0),50);S.camera.data.clip_end=20000;r=random.Random(100)
    zam=lambda q:max(0,min(1,q))
    def hz(x,y):   # batı (sağ) yamaç dik, doğu (sol) alçak tepe, kuzeyde dağ duvarı
        n=noise.noise(Vector((x*.02,y*.02,3)));n2=noise.noise(Vector((x*.07,y*.07,5)));a=max(0,x-44)*.62;a=min(a,58+max(0,x-140)*.1);b=min(max(0,-x-52)*.34,26);c=max(0,y-105);c=min(c*.55,30)+(74*zam((y-172-14*n)/16)+34*zam((y-222+18*n2)/12)+30*zam((y-290)/50))
        s=max(a,b,c);k=zam(s/6);return s+k*(5*n+2.2*n2)+.05*n2
    XX=[-900+i*25 for i in range(28)]+[-200+i*3.4 for i in range(124)]+[222+i*25 for i in range(30)];YY=[-260+i*8 for i in range(18)]+[-116+i*3.2 for i in range(150)]+[366+i*30 for i in range(30)];nx=len(XX)
    ob('arazi',[(x,y,hz(x,y)-.15) for y in YY for x in XX],[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(YY)-1) for i in range(nx-1)],'col',6,False);daglar(-60)
    HV=[(-1.6,-64+i*W,pi/2) for i in range(24)]+[(1.6,-64+(i+1)*W,-pi/2) for i in range(24)]+[(20.4,-64+(i+3)*W,-pi/2) for i in range(20)]   # 68 ev
    assert len(HV)==68
    if yeni:
        for i,(x,y,a) in enumerate(HV):ev_(x,y,0,a,20+(i*3)%180,r)
        t=T();t.kutu(-18.2,-17.3,-66,67.5,-1,3.4).kutu(-18.2,-1.6,-66.9,-66,-1,3.4).kutu(1.6,18.2,-66.9,-66,-1,3.4).kutu(17.4,18.2,-66,-50,-1,3.4).kutu(18.2,37.2,-51.4,-50.5,-1,3.4).kutu(36.3,37.2,-50.5,67.5,-1,3.4).kutu(-18.2,37.2,66.6,67.5,-1,3.4).ob('kerpic',210);T().kutu(-1.6,1.6,-70,66,-.3,.06).kutu(17.5,20.4,-50,66,-.3,.06).ob('zemink',14)
        T().kutu(-2.6,-1.6,-67.4,-65.6,0,4.2).kutu(1.6,2.6,-67.4,-65.6,0,4.2).kutu(-2.8,2.8,-67.5,-65.5,3.5,4.3).ob('badana',211)
        j=0
        for sx,sy in((r.uniform(56,112),r.uniform(-60,92)) for _ in range(190)):
            if any((sx-p)**2+(sy-q)**2<95 for p,q in BB_) if (BB_:=globals().setdefault('BB_',[])) else False:continue
            BB_.append((sx,sy));sapel(sx,sy,hz(sx-2,sy)-.2,r.uniform(.8,1.15),-pi/2+pi*0,212+(j%16)*2);j+=1
        for i in range(70):x,y=r.uniform(-1.1,1.1),r.uniform(-64,64);(erk if i%2 else kad)(x,y,.07,r.choice((0,pi)),i,i%3)
        for i in range(12):omuzluk(-6+i*.9+r.uniform(-1,1)-i*2.6,-72-i*3.3,hz(-6-i*1.7,-72-i*3.3),pi-.4,i)
        for i in range(26):x,y=r.uniform(-22,24),r.uniform(-86,-70);(erk if i%3 else kad)(x,y,.05,r.random()*6,i,i%3)
        t=T();[kup_(t,-12+i*.9,-68.6,0,1.7) for i in range(10)];t.ob('kup',245,False)
        for x,y,w,d in((-30,-58,8,6),(-32,-40,7,6),(-29,-20,8,7),(-33,4,7,6),(-30,26,8,6)):   # sur dışı ağıl ve kulübeler
            g=G();g['kerpic',246].duvar(-w/2,w/2,0,2.4,[(-.5,.5,0,1.8)],-d/2,-d/2+.3).kutu(-w/2,-w/2+.3,-d/2,d/2,0,2.4).kutu(w/2-.3,w/2,-d/2,d/2,0,2.4).kutu(-w/2,w/2,d/2-.3,d/2,0,2.4);g['hasir',247].kutu(-w/2-.3,w/2+.3,-d/2+1.4,d/2+.3,2.4,2.6);g.koy(x,y,hz(x,y),.1)
    else:
        for b in range(4):
            t=T();[temel_ev(t,x,y,0,a,r,1.0) for i,(x,y,a) in enumerate(HV) if i%4==b];t.ob('temel',30+b)
        t=T()
        for x0,x1,y0,y1 in((-18.2,-17.2,-66,67.5),(-18.2,-1.6,-67,-66),(1.6,18.2,-67,-66),(18.2,37.2,-51.4,-50.4),(36.2,37.2,-50.5,67.5),(-18.2,37.2,66.5,67.5)):
            lx=x1-x0>y1-y0;u,s=(x0,x1) if lx else (y0,y1)
            while u<s-.1:q=min(s-u,r.uniform(.7,1.4));hh=1.5+.8*noise.noise(Vector((u*.12,x0,1)));(tirtik(t,u,u+q-.03,y0,y1,-1,hh,r,.06) if lx else tirtik(t,x0,x1,u,u+q-.03,-1,hh,r,.06));u+=q
        t.ob('temel',36)
        for i in range(44):x,y=(r.uniform(-1,1),r.uniform(-64,60)) if i%3 else (r.uniform(-24,26),r.uniform(-88,-70));bb.turist(x,y,.03,i,r.random()*6)
        [sapel(r.uniform(56,108),-56+i*11,hz(80,-56+i*11)*0+hz(60+(i*37)%46,-56+i*11)-.4,.9,-pi/2,80,True) if 0 else sapel(60+(i*37)%46,-56+i*11,hz(58+(i*37)%46,-56+i*11)-.4,.9,-pi/2,80,True) for i in range(14)]
        t=T();[t.kutu(-34+i*4.6,-30+i*4.6,-104,-99.6,-.2,.06) for i in range(0)];[t.kutu(-60+i*6,-54.1+i*6,-97,-92.5,hz(-57+i*6,-95)-.4,hz(-57+i*6,-95)+.08) for i in range(17)];t.ob('zemin',15)
        for x,y,m in((-26,-94,'beyaz'),(-19,-95,'beyaz'),(-11,-94,'k3')):T().kutu(x-2.8,x+2.8,y-1.1,y+1.1,.5,2.5).ob(m,40);T().kutu(x-2.82,x+2.82,y-1.12,y+1.12,1.5,2.1).ob('cam',41);t=T();[t.kutu(x+q-.4,x+q+.4,y-1.15,y+1.15,0,.75) for q in(-1.8,1.8)];t.ob('canta',42)
    taslar([(x,y,hz(x,y),r.uniform(.2,.8)) for x,y in((r.choice((r.uniform(-120,-40),r.uniform(48,150))),r.uniform(-120,160)) for _ in range(700))],r,'kaya1',13)
    bitir(dict(mer=(0,-20,0),sokak=(0,-30,0),kapi=(0,-66,3),sur=(-17.8,-34,3.4),sap=(80,20,hz(80,20)+4),yan=(28,0,3),dag=(0,190,70)),gunes=(-.55,-.50,.62),guc=4.2,gg=.8,YOL=(lambda u:((-52+40*u,-150+68*u,96-46*u),(5,20-24*u,0),50)) if len(sys.argv)>4 else None)
