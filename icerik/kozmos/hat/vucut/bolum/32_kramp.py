import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
KZ='#ff3a2a';YSL='#5cf2a0';ATP_='#ffb02a'
class Baldir(Ayak):
    """yandan baldır: iki başlı baldır kası + soleus + topuk kirişi. kur(uc,c,gev): uc ayak ucu aşağı (radyan), c kasılma 0..1, gev kiriş gevşekliği"""
    def __init__(o,h=.5,alfa=.12):
        o.km2=akim_kat(vet('#ffb0a0',.5,.26,.10,.16,2.,.95),1.1,('#5a0800','#ff4a20','#ffd0a0'));o.q2=np.linspace(0,1,90);v,f=boru(np.zeros((3,90,3))+o.q2[None,:,None],.5,26);w=np.tile(np.repeat(o.q2,26),3);a=np.tile(np.arange(26),270);o.w2=w;te=ss_(w,.50,.60)[:,None];st=1-.24*(np.sin(a*2*math.pi/26*8+w*5)>.3)[:,None];o.k2=ob(mesh('bld',v,f,o.km2,col=(C('#c4353a')*(1-te)+C('#f6e6d8')*te)*st));akim_ac(o.k2);o.sg=0.
        super().__init__(h=h,kas=False,bag=False,alfa=alfa);o.D0=_sm(o.D0-.45,_kap(o.P,(-3.3,0,13),(-4.5,0,-1.5),1.05,1.05),1.);o.kare()
    def ayak_sdf(o,Q):return super().ayak_sdf(Q)-.75
    def kare(o,*a,**k):super().kare(*a,**k)
    def kur(o,uc=0.,c=0.,gev=0.,isi_=0.,t=0.,ic=0.,**k):
        o.kare(ic,uc,**k);q=o.q2;H=o.don((-5.7,0,-4.0));T_=o.don((-5.0,0,-1.4));Y=[];R=[];tit=.10*c*math.sin(t*38);dg=gev*.75*np.sin(q*34+t*2)*ss_(q,.60,.70)*ss_(q,1.,.90)
        for y,x0,zb,r in((-1.75,-3.9,22.5,2.05),(1.75,-3.9,22.5,2.05),(0.,-2.5,16.,1.75)):
            zz=zb+1.6*c;P=_yolk([(-1.2,y*.9,31.5),(x0-.5*c+tit,y,zz),(-3.5+.2*c,y*.55,12.5+2.*c),(-3.6,y*.14,6.),tuple(T_),tuple(H)],90);P[:,0]-=dg;Y.append(P);m=.25-.03*c if zb>20 else .40;s=.20-.035*c if zb>20 else .17;R.append(.42+((r*(1+.24*c))-.42)*np.exp(-np.abs((q-m)/s)**2.5))
        o.Y=np.array(Y);o.R_=np.array(R);upd(o.k2,boru(o.Y,o.R_,26)[0]);e=isi_ if not callable(isi_) else isi_(o.w2);akim_yaz(o.k2,e*(1-ss_(o.w2,.48,.60)));o.igc=o.Y[0][22]+[-.1,-2.1*(1+.2*c),0];o.glg=o.Y[0][54]+[-.1,-1.1,0]
def igcik():
    """kas iğciği: kapsül + sarmal duyu siniri"""
    E=bos();q=np.linspace(0,1,40);z=(q-.5)*6.4;r=.16+.62*np.sin(q*math.pi)**1.6;m=mat('kps','#dfffe8','#ffffff',1.,.1,ic=.10,camsi=True,alfa=.22);a=tek(np.c_[0*z,0*z,z],r,'kps',m,20);a.visible_shadow=False;a.parent=E;lm=mat('ilf','#ff8a7a','#ffe0d8',.6,.3,ic=.2)
    for x,y in((-.2,0),(.2,.1),(0,-.22)):tek(np.c_[x+0*z,y+0*z,z*1.05],.10,'ilf',lm,8).parent=E
    s=np.linspace(0,1,160);sm=mat('srm',YSL,'#ffffff',.8,.2,ic=.8);tek(np.c_[.40*np.cos(s*44),.40*np.sin(s*44),(s-.5)*2.6],.085,'srm',sm,8).parent=E;return E,sm
def golgi():
    """Golgi organı: kiriş lifleri arasında dallanan sinir"""
    E=bos();g=np.random.default_rng(3);q=np.linspace(0,1,30);m=mat('glk','#fff0d0','#ffffff',1.,.1,ic=.08,camsi=True,alfa=.20);a=tek(np.c_[0*q,0*q,(q-.5)*4.6],.15+.66*np.sin(q*math.pi)**1.2,'glk',m,20);a.visible_shadow=False;a.parent=E;lm=mat('kol','#fff4e6','#ffffff',.5,.3,ic=.12)
    for i in range(7):x,y=g.normal(0,.2,2);tek(np.c_[x*(1+np.sin(q*9+i)*.3),y+.06*np.sin(q*12+i),(q-.5)*4.8],.07,'kl',lm,7).parent=E
    sm=mat('gsn','#ffb040','#fff0c0',.8,.2,ic=.9);s=np.linspace(0,1,60)
    for i in range(5):tek(np.c_[.36*np.cos(s*7+i*1.3),.36*np.sin(s*7+i*1.3)-.1,(s-.5)*2.4+(i-2)*.25],.055,'gs',sm,7).parent=E
    return E,sm
def ic_(m,k):m.node_tree.nodes['P'].inputs['Emission Strength'].default_value=k
def sinir_yolu(B,n=5):
    """baldıra gelen sinir: gövde + dallar"""
    g=np.random.default_rng(5);kk=[(1.6,-3.2,33),(.9,-4.0,28.5),(.2,-4.2,26)];return Tel([kk]+[[kk[-1],(-1.6,-4.6,25.-1.5*i),(-3.6+.2*i,-4.1,24.5-2.6*i)] for i in range(n)],[.26]+[.13]*n,50,9)
def v1():
    """gece: baldır bir anda taş kesilir; sinirler kendiliğinden ateşler"""
    lens(34);fon(renk='#101c48',g=.75);isik(3.0,.95);B=Baldir();SN=sinir_yolu(B);yor=et('yor','#3a5aa8','#22386e','#a8c4ff',.5,.6,ic=.06,lek=.5,tb=.3);X,Z=np.meshgrid(np.linspace(-40,50,80),np.linspace(-14,60,60),indexing='ij');ob(mesh('yor',np.c_[X.ravel(),13+.9*np.sin(X.ravel()*.28+Z.ravel()*.12)+.6*np.sin(Z.ravel()*.4),Z.ravel()],izgara(80,60),yor));ha=Halka(4,'#ff6a4a',.016,1.6)
    def kare(u,t):
        k=ss(.20,.27,u);c=k*(.86+.14*math.sin(t*9));B.kur(.10+.55*k,c,0,lambda w:k*(.50+.35*np.sin(w*22-t*9)),t,op=lerp(.93,.0,ss(.30,.50,u)));a=ss(.42,.54,u);f=(t*3.2)%1;SN.o.hide_render=bool(u<.30);SN.kare(lambda w,i:.06+a*np.exp(-((w-(f if 1 else 0)*1.3)/.16)**2)*1.1+a*.2);ha.kare(tuple(B.Y[0][24]+[0,-3.4,0]),(u-.21)*4.2,9.)
        kamera(lerp(lerp(66,60,ss(0,.2,u)),40,ss(.34,.62,u)),lerp(-.30,.18,u),lerp(.06,.04,u),(lerp(3.0,-1.8,ss(.25,.6,u)),0,lerp(10.5,20.,ss(.3,.62,u))));anc('kas',B.Y[0][26]+[-.6,-2.2,0]);anc('sin',(.6,-4.1,27.3))
    return kare
class Lif:
    """kas lifinin içi (ekseni z): kalın/ince iplikler, kalsiyum deposu, sinir ucu. kare(t,at,ca,ks,kiz)"""
    def __init__(o,nc=110):
        g=np.random.default_rng(4);o.X=np.array([(x+(.8 if j%2 else 0),y) for j,y in enumerate((-1.2,.4,2.0)) for x in(-4.0,-2.4,-.8,.8,2.4)]);o.ns=5;m1=et('kln','#d8323e','#a81c30','#ffc0b0',.5,.25,ic=.12,lek=1.,tb=.1);o.km=m1;m2=mat('inc','#ffd28a','#fff4dc',.6,.25,ic=.16);n=len(o.X)*o.ns;o.A=ob(mesh('kln',*boru(np.zeros((n,12,3))+np.linspace(0,1,12)[None,:,None],.27,10),m1));nz=len(o.X)*(o.ns+1)*2;o.I=ob(mesh('inc',*boru(np.zeros((nz,8,3))+np.linspace(0,1,8)[None,:,None],.11,7),m2))
        zm=et('zds','#8a6ad8','#5a3ca8','#e0d0ff',.6,.3,ic=.14,lek=1.,tb=.1);v,f=kure(1,4);v=np.sign(v)*np.abs(v)**.6;o.Z=[ob(mesh('zd',v*[5.9,2.5,.20],f,zm),(0,.4,0)) for _ in range(o.ns+1)];o.nb=n*18;o.B=Toplu(o.nb,mat('bas','#ff8a6a','#ffe8dc',.7,.25,ic=.16),1);i=np.arange(18);o.ba=i*2.4;o.bz=np.linspace(-1,1,18)
        sm=mat('sr','#58a8ff','#e0f0ff',1.,.15,ic=.12,camsi=True,alfa=.22);P=[];q=np.linspace(0,1,120)
        for x0,y0 in((-6.5,-1.2),(6.5,-1.2)):
            P+=[np.c_[x0+s*.75*np.abs(np.sin(q*15*math.pi))+0*q,y0+.4*np.sin(q*20),lerp(-18,18,q)] for s in(-1,1)]
        a=ob(mesh('sr',*boru(np.array(P),.42,12),sm));a.visible_shadow=False;o.C=Toplu(nc*2,mat('ca','#5ad8ff','#ffffff',.8,.2,ic=.75),2);o.c0=np.c_[np.where(np.arange(nc*2)%2,-6.5,6.5)+g.normal(0,.45,nc*2),-1.3+g.normal(0,.2,nc*2),g.uniform(-15,15,nc*2)];o.c1=np.c_[g.uniform(-5,5,nc*2),g.uniform(-2.9,-1.7,nc*2),o.c0[:,2]+g.normal(0,1.2,nc*2)];o.cf=g.random(nc*2)
        # sinir ucu
        U=[(-4.2,-4.6,8.5),(-1.3,-5.0,10.2),(1.9,-5.0,9.4),(4.4,-4.5,11.)];kk=[(1.,-6.,27),(.4,-5.6,20),(0,-5.4,15.5)];o.S=Tel([kk]+[[kk[-1],(u[0]*.6,-5.6,(u[2]+15.5)/2+.6),u] for u in U],[.62]+[.34]*4,60,12);o.U=[ob(mesh('uc',*kure(1,4),mat('uc','#ffe08a','#fffbe0',.8,.2,ic=.3)),u,(0,0,0),(.85,.6,.75)) for u in U];o.hl=[isikli(1.,'#ffb040',1.2) for _ in U];o.Up=np.array(U);o.g=Toplu(70,mat('ach','#8cff9a','#ffffff',.9,.2,ic=.9),2);o.gi=g.integers(0,4,70);o.gd=g.normal(0,.8,(70,3))*[1,.3,1];o.gf=g.random(70)
    def kare(o,t,at,ca,ks,kiz=0.,ach=0.):
        """at(w,i) sinir ışığı; ca 0..1 kalsiyum dışarıda; ks kısalma 0..1"""
        L=7.2*(1-.27*ks);ns=o.ns;zz=(np.arange(ns+1)-ns/2)*L;c=(zz[:-1]+zz[1:])/2;tit=.05*kiz*np.sin(t*40);ku=np.linspace(-1,1,12);P=np.array([np.c_[np.full(12,x)+tit,np.full(12,y),b+ku*2.15] for x,y in o.X for b in c]);R=np.full((len(P),12),.27);R[:,[0,-1]]=.05;upd(o.A,boru(P,R,10)[0])
        I=np.array([np.c_[np.full(8,x+.8*(1 if (i%2)==0 else 1)-.8*.5),np.full(8,y-.35*(1 if s>0 else -1)*0+.05),z+s*np.linspace(0,2.35,8)] for i,(x,y) in enumerate(o.X) for z in zz for s in(1,-1)]);upd(o.I,boru(I,.11,7)[0])
        for d,z in zip(o.Z,zz):d.location=(0,.4,z)
        P0=np.repeat(np.array([(x,y,b) for x,y in o.X for b in c]),18,0);a=np.tile(o.ba,len(o.X)*ns)+.5*np.sin(t*7+P0[:,0])*ca;z=np.tile(o.bz*2.0,len(o.X)*ns);r=.36+.14*ca;o.B.kare(P0+np.c_[r*np.cos(a),r*np.sin(a),z-np.sign(z)*.25*ca*np.sin(t*9+a)],.12)
        q=np.clip(ca*1.5-o.cf*.5,0,1)[:,None];o.C.kare(o.c0*(1-q)+o.c1*q+.16*np.sin(t*2.6+o.cf[:,None]*[30,40,50]),.19);o.S.kare(at);k=float(np.clip(np.max(at(np.array([1.]),np.array([1]))),0,1))
        for h,p in zip(o.hl,o.Up):koy(h,p,1.5*k+1e-3)
        w=(o.gf+t*1.3)%1;o.g.kare(o.Up[o.gi]+o.gd*w[:,None]+np.array([0,1.9,0])*w[:,None],.14*np.sin(w*math.pi)*ach+1e-4);ic_(o.km,.12+.45*kiz)
def v2():
    """sinir emri → kalsiyum yayılır → iplikler kayar"""
    lens(34);fon(renk='#3a0c2c',g=.9);isik(1.9,1.05);L=Lif()
    def kare(u,t):
        b=ss(.03,.24,u);at=lambda w,i:np.clip(np.where(i==0,np.exp(-((w-b*1.5)/.16)**2),np.exp(-((w+1-b*2.3)/.25)**2)),0,1)*(1-ss(.34,.44,u))+.06;ca=ss(.40,.58,u);ks=ss(.56,.86,u);L.kare(t,at,ca,ks,0.,ss(.22,.28,u)*(1-ss(.38,.46,u)));y=ss(.24,.46,u);kamera(lerp(38,31,y)-5*ss(.6,.9,u),lerp(-.36,.20,u),lerp(.20,.03,y),(0,-2*(1-y),lerp(13.,0.,y)));anc('sin',(.4,-6.,19));anc('ca',(2.4,-2.9,lerp(2.4,2.4,u)));anc('kln',(-.8+.0,-1.5,0))
    return kare
def v3():
    """kramp: sinir hiç susmaz, kalsiyum içeride kalır, lif kilitli"""
    lens(34);fon(renk='#480a14',g=.9);isik(1.9,1.05);L=Lif()
    def kare(u,t):
        k=ss(-.05,.12,u);at=lambda w,i:np.clip(k*(.35+.75*np.clip(np.sin((w+np.where(i==0,0,1))*13-t*26),0,1)**2),0,1);L.kare(t,at,.95+.05*math.sin(t*6),.92+.06*math.sin(t*11),.45+.45*ss(.5,.8,u)*(.7+.3*math.sin(t*12)),1.);y=ss(.42,.66,u);kamera(lerp(37,29,y),lerp(.34,-.24,u),lerp(.18,.02,y),(0,-2*(1-y),lerp(13.,1.,y)));anc('sin',(.4,-6.,19));anc('ca',(.8,-2.9,2.4))
    return kare
def v8():
    """kalsiyum pompası: iki kalsiyum yukarı, bir ATP harcanır"""
    lens(34);fon(renk='#102048',g=.9);isik(1.9,1.1);dip(120,11.,('#4a5a8a','#2a3a6a'),'#101c3c');Z=LZar(renk=('#6aa8ff','#b0d4ff'));g=np.random.default_rng(5);v5,f5=kure(1,5);v4,f4=kure(1,3);PX=(-5.4,1.2,7.8);PM=[];pm=[mat('pmp','#4ae0b0','#ffffff',.9,.22,ic=.16,tane=.2,tolc=2.) for _ in PX]
    for m in pm:
        E=bos();q=[]
        for s in(-1,1):
            P=[_yolk([(s*.55,b,-2.9),(s*.75,b,0),(s*.55,b,2.9)],24) for b in(-.5,.45)]+[_yolk([(s*1.25,0,-2.7),(s*1.35,0,0),(s*1.15,0,2.7)],24)];a=ob(mesh('pt',*boru(np.array(P),.52,12),m));a.parent=E;q.append(a)
        h=[]
        for p,r in(((-1.35,-.2,-4.5),1.25),((1.35,-.2,-4.5),1.25),((0,.5,-5.3),1.3)):a=ob(mesh('ph',v5*(1+gur(v5+r*3+p[0],1.5,.35))[:,None]*r,f5,m),p);a.parent=E;h.append(a)
        PM.append((E,q,h))
    cm=mat('ca','#5ad8ff','#ffffff',.9,.2,ic=.75);CA=[[ob(mesh('ca',*kure(.52,3),cm)) for _ in range(2)] for _ in PX];bg=Toplu(90,cm,2);b0=np.c_[g.uniform(-11,11,90),g.uniform(-4,1,90),g.uniform(-15,-7,90)];up_=Toplu(150,cm,2);u0=np.c_[g.uniform(-11,11,150),g.uniform(-4,1,150),g.uniform(4.5,15,150)];uf=g.random(150)
    am=mat('ade','#ffd84a','#ffffff',.9,.2,ic=.45);fm=mat('fsf','#ff6a2a','#ffe0c0',.9,.2,ic=.6);AT=[]
    for _ in PX:E=bos();ob(mesh('ad',v4*.72,f4,am)).parent=E;ob(mesh('ad',v4*.5,f4,am),(.95,0,0)).parent=E;[setattr(ob(mesh('fs',v4*.42,f4,fm),(1.75+.78*i,0,0)),'parent',E) for i in range(2)];s=ob(mesh('fs',v4*.42,f4,fm));AT.append((E,s))
    hl=isikli(1.,'#ffb040',1.3);T=.50
    def kare(u,t):
        Z.kare(t,0.,[(x,2.5) for x in PX]);mx=0
        for k,(x,(E,q,h),ca,(A_,s),m) in enumerate(zip(PX,PM,CA,AT,pm)):
            f=((u+.02)/T-.17*k+1)%1;E.location=(x,-.4,0);o_=ss(.40,.50,f)*(1-ss(.74,.84,f));kp=ss(.28,.36,f)*(1-ss(.84,.94,f))
            for a,sg in zip(q,(-1,1)):a.rotation_euler=(0,sg*(-.10+.22*o_),0);a.location=(sg*.15,0,0)
            for a,sg in zip(h[:2],(-1,1)):a.location=(sg*(1.45-.45*kp),-.2,-4.5+.2*kp)
            for j,c in enumerate(ca):a=ss(.02+.04*j,.24+.04*j,f);b=ss(.50,.72,f);p0=np.array([x+(-3+6*j),-4,-11.]);p1=np.array([x+(-.42+.84*j),-1.6,-1.2]);p2=np.array([x+(-1.2+2.6*j),-3.,9.]);koy(c,(p0*(1-a)+p1*a)*(1-b)+p2*b,1. if .01<f<.97 else 1e-3)
            a=ss(.02,.20,f);y=ss(.40,.62,f);p=np.array([x+4.,-5,-12.5])*(1-a)+np.array([x-.6,-2.6,-6.2])*a+np.array([-1.5,-1,-7])*y;koy(A_,p,1-ss(.55,.7,f)*.999,(0,.25*math.sin(t*2),0));koy(s,p+np.array([3.31,0,0])+np.array([3.,-2,-3.5])*y,1-ss(.55,.7,f)*.999);ic_(m,.16+.5*ss(.36,.42,f)*(1-ss(.6,.75,f)))
            if k==1:koy(hl,p+np.array([3.,0,0]),1.9*max(0,math.sin(min(1,max(0,(f-.35)/.12))*math.pi))+1e-3);anc('atp',p+[0,-.8,.9]);anc('ca2',np.array(ca[0].location)*.5+np.array(ca[1].location)*.5)
        dl=ss(.1,.95,u);bg.kare(b0+.5*np.sin(t*1.2+b0),.34*np.clip((1-dl)*1.6-np.arange(90)/90*.6,0.,1)+1e-4);up_.kare(u0+.4*np.sin(t+u0),.34*np.clip((.35+.75*dl-uf)*6,0,1)+1e-4);kamera(lerp(31,36,u),lerp(-.28,.20,u),lerp(.02,.10,u),(1.,0,lerp(-1.6,-.4,u)))
    return kare
def v4():
    """iğcik: kasıl; Golgi: gevşe"""
    lens(34);fon(renk='#2a0c24',g=.9);isik(2.6,1.05);B=Baldir();I,im=igcik();G_,gm=golgi();B.kur(.15,.25);hi=isikli(1.,YSL,.6);hg=isikli(1.,'#ffb040',.7);a=B.igc;b=B.glg;S1=Akis([_yolk([tuple(a+[.5,-.4,1.]),(-1.2,-5.,26),(.8,-4.6,30),(1.6,-3.6,35)],160)],YSL,90,.34,.3,2.6,4);S2=Akis([_yolk([tuple(b+[.6,-.3,0]),(.4,-5.,14),(1.6,-5.4,22),(2.4,-4.6,28),(2.8,-3.6,35)],160)],'#ffb040',110,.34,.3,2.6,7)
    def kare(u,t):
        k=ss(.52,.64,u);c=.25+.35*ss(.16,.34,u)*(1-k)+.06*math.sin(t*8)*(1-k);B.kur(.15,c,0,(.35*ss(.12,.3,u)*(1-k)),t);koy(I,B.igc,.80,(0,-.03,0));koy(G_,B.glg,.72,(0,-.02,0));e=ss(.06,.16,u)*(1-.75*k);ic_(im,.3+1.1*e*(.7+.3*math.sin(t*13)));ic_(gm,.3+1.3*k*(.7+.3*math.sin(t*9)));koy(hi,B.igc+[0,.6,0],2.2*e+1e-3);koy(hg,B.glg+[0,.6,0],2.3*k*(1+.1*math.sin(t*9))+1e-3);S1.kare(t,e,.8,bas=ss(.12,.34,u),olc=.8);S2.kare(t,k,.8,bas=ss(.60,.84,u),olc=.8)
        y=ss(.44,.60,u);kamera(lerp(lerp(40,31,ss(0,.3,u)),30,y)+5*ss(.75,1,u),lerp(-.34,.06,u),lerp(.05,.03,u),(lerp(-1.8,-1.6,y),0,lerp(21.5,13.,y)+3.*ss(.75,1,u)));anc('igc',B.igc+[0,-.6,0]);anc('glg',B.glg+[0,-.6,0])
    return kare
def v9():
    """ayak ucu aşağı: kas kısalır, kiriş gevşer, fren söner"""
    lens(34);fon(renk='#101c48',g=.8);isik(3.0,1.0);B=Baldir();G_,gm=golgi();hg=isikli(1.,'#ffb040',.7);I,im=igcik();T0=B
    def kare(u,t):
        p=ss(.40,.62,u);y=ss(.06,.30,u);B.kur(.0+.78*p,.15+.30*p+.05*math.sin(t*7)*y,.95*ss(.52,.70,u),.18*y+.35*ss(.74,.92,u)*(.7+.3*math.sin(t*10)),t);f=1-ss(.60,.84,u)*.97;koy(G_,B.glg,.85,(0,-.02,0));koy(I,B.igc,.8,(0,-.03,0));ic_(gm,.08+1.2*f*(.75+.25*math.sin(t*(7+9*y))));ic_(im,.5+1.*ss(.2,.8,u)*(.7+.3*math.sin(t*14)));koy(hg,B.glg+[0,.6,0],2.4*f+1e-3)
        z=ss(.34,.56,u);kamera(lerp(44,60,z)-8*ss(.7,1,u),lerp(-.24,.14,u),lerp(.05,.03,u),(lerp(-1.6,2.6,z)-1.6*ss(.7,1,u),0,lerp(17.,10.5,z)));anc('glg',B.glg+[0,-.6,0]);anc('krs',B.Y[0][70]+[0,-.5,0]);anc('ayk',B.don((12.,-2,-5.5)))
    return kare
def v5():
    """on üç sporcu kaybettiği kadar içer; dokuzuna yine kramp girer"""
    lens(34);fon(renk='#0e2a4a',g=.95);isik(2.4,1.1)
    def fn(P):
        D=_el(P,(0,-.1,2.55),(.52,.55,.62));D=_sm(D,_kap(P,(0,0,1.9),(0,0,1.5),.26,.30),.2);D=_sm(D,_kap(P,(-.1,0,1.2),(0,0,-.2),.62,.50),.3)
        for a,b,c,r in(((.62,0,1.25),(1.25,-.3,.55),(.95,-.9,1.1),.22),((-.62,0,1.25),(-1.2,.3,.5),(-1.5,.2,-.3),.22),((.28,0,-.3),(.75,-.55,-1.35),(.55,.2,-2.5),.33),((-.28,0,-.3),(-.5,.2,-1.5),(-1.05,.7,-2.5),.33)):D=_sm(D,np.minimum(_kap(P,a,b,r*1.1,r*.95),_kap(P,b,c,r*.95,r*.75)),.18)
        D=_sm(D,_kap(P,(.5,.2,-2.6),(.85,-.25,-2.68),.2,.17),.1);return _sm(D,_kap(P,(-1.1,.7,-2.6),(-.75,.3,-2.72),.2,.17),.1)
    v,f=_ag(fn,((-2,2),(-1.5,1.5),(-3.2,3.5)),.09);XY=[(x,z) for r,z in enumerate((12.,6.3,.6,-5.1,-10.8)) for x in((-5.4,0,5.4) if r%2==0 else (-2.7,2.7))];krm=[0,2,3,4,5,7,8,10,12];g=np.random.default_rng(3);S_=[];mv=C('#3aa8ff');kr=C('#ff3020');gr=C('#8a9ab8');h=(v[:,2]+2.8)/6.
    for i,(x,z) in enumerate(XY):m=mat('spr','#ffffff','#e8f4ff',.8,.25,ic=.16,attr=True);o=ob(mesh('spr',v.copy(),f,m,col=np.tile(gr,(len(v),1))),(x,0,z),(0,0,.35 if i%2 else -.2),.98);S_.append((o,x,z,i/13,krm.index(i) if i in krm else -1))
    bl=np.exp(-np.linalg.norm((v-[.65,-.2,-1.9])/[.6,.7,.75],axis=1)**2);hl=[isikli(1.,'#ff3a1a',1.5) for _ in krm];nd=130;DM=Toplu(nd,su_(),2);di=g.integers(0,13,nd);df=g.random(nd);dx=g.normal(0,.35,nd)
    def kare(u,t):
        for o,x,z,f_,k in S_:
            d=ss(.05+.10*f_,.34+.10*f_,u);y=ss_(h,d*1.12+.01,d*1.12-.05)[:,None];c=gr*(1-y)+mv*y;a=ss(.50+.035*k,.56+.035*k,u) if k>=0 else 0;e=np.clip(a*(.55+1.2*bl),0,1)[:,None];c=c*(1-e)+kr*e;renk_yaz(o,c);o.location=(x+(.07*a*math.sin(t*34+k)),0,z+.12*abs(math.sin(t*5+f_*9))*(1-a));o.rotation_euler=(.22*a,0,(.35 if f_*13%2>=1 else -.2))
            if k>=0:koy(hl[k],(x+.6,-.5,z-1.8),1.35*a*(1+.2*math.sin(t*12+k))+1e-3)
        w=(df+t*.9)%1;P=np.array([(XY[i][0],-1.,XY[i][1]) for i in di]);DM.kare(P+np.c_[dx,0*dx,5.2-2.6*w],.15*np.sin(w*math.pi)*ss(.03,.1,u)*(1-ss(.38,.46,u))+1e-4);kamera(lerp(54,58,u),lerp(-.22,.16,u),lerp(.05,.02,u),(0,0,lerp(-.6,-.6,u)))
    return kare
def su_():m=mat('su','#7fd4ff','#ffffff',1.1,.05,ic=.4,camsi=True,alfa=.5);return m
def kayis(B):
    """ayak ucunu çeken havlu"""
    m=et('hvl','#f2f6ff','#b8c8e8','#ffffff',.5,.7,ic=.10,lek=.8,tb=.5,to=3.);o=ob(mesh('hvl',*boru(np.zeros((6,70,3))+np.linspace(0,1,70)[None,:,None],.45,10),m))
    def kare(k,cek):
        a=B.don((12.6,-4.4,-5.2));b=B.don((12.2,0,-8.6));c=B.don((12.6,4.4,-5.2));e=np.array([19-3*cek,-2.5,34.]);P=_yolk([tuple(e),tuple(a*.45+e*.55),tuple(a),tuple(b),tuple(c),tuple(c*.45+(e+[0,4,0])*.55),tuple(e+[0,4,0])],70);P=P+np.array([10,0,14.])*(1-k);upd(o,boru(np.array([P+[.72*(i-2.5),0,.12*(i-2.5)] for i in range(6)]),np.full((6,70),.45),10)[0]);o.hide_render=bool(k<.02)
    return kare
def v6():
    """germe: ayak ucu çekilir, kiriş gerilir, Golgi fren yapar, kas bırakır"""
    lens(34);fon(renk='#0e2c48',g=.9);isik(3.0,1.05);B=Baldir();G_,gm=golgi();hg=isikli(1.,YSL,.7);K_=kayis(B);S2=Akis([_yolk([(-3.4,-2.,12),(.2,-4.8,15),(1.6,-5.4,22),(2.4,-4.6,28),(2.8,-3.6,35)],160)],YSL,110,.34,.3,2.6,7)
    def kare(u,t):
        p=ss(.16,.50,u);r=ss(.60,.84,u);B.kur(lerp(.66,-.26,p),lerp(1.,.0,r)*(.9+.1*math.sin(t*9)*(1-r)),.5*(1-p),lambda w:(1-r)*(.50+.32*np.sin(w*22-t*9)),t);K_(ss(.02,.16,u),p);e=ss(.46,.60,u);koy(G_,B.glg,.85,(0,-.02,0));ic_(gm,.1+1.4*e*(.75+.25*math.sin(t*9)));koy(hg,B.glg+[0,.6,0],2.5*e+1e-3);S2.kare(t,e*(1-.5*r),.8,bas=ss(.50,.66,u),olc=.8);z=ss(.42,.64,u);kamera(lerp(68,48,z),lerp(.16,-.20,u),lerp(.03,.05,u),(lerp(2.6,-.2,z),0,lerp(9.5,14.5,z)));anc('glg',B.glg+[0,-.6,0]);anc('ayk',B.don((13.5,-2,-5.)));anc('kas',B.Y[0][24]+[-.5,-2.2,0])
    return kare
def v7():
    """ayağa kalkıp üstüne bas; uzun sürerse ya da şiş ve uyuşuksa doktor"""
    lens(34);fon(renk='#0e2c48',g=.95);isik(3.0,1.05);B=Baldir(alfa=.16);zm=et('zem','#3c6a8c','#244a68','#bfe4ff',.4,.5,ic=.06,lek=.4,tb=.2);X,Y=np.meshgrid(np.linspace(-60,60,50),np.linspace(-30,60,40),indexing='ij');ob(mesh('zem',np.c_[X.ravel(),Y.ravel(),0*X.ravel()-8.55],izgara(50,40),zm));m=mat('ok',YSL,'#ffffff',.6,.2,ic=1.);ha=Halka(4,'#5cf2a0',.014,1.4);n=260;g=np.random.default_rng(4);NK=Toplu(n,mat('krn','#ffe08a','#ffffff',.9,.2,ic=.9),2);f=g.random(n);hl=isikli(1.,'#ff3a2a',.5);ix=None
    def kare(u,t):
        nonlocal ix
        b=ss(.04,.20,u);r=ss(.20,.42,u);k=ss(.58,.74,u);B.kur(lerp(.42,0.,b),(1-r)*.9,0,(1-r)*.55*(.8+.2*math.sin(t*9)),t,sis=1.1*k,op=.55*k,boya=lambda v,c,z:(c*(1-.75*k*np.clip(np.exp(-((v[:,2]-4)/13.)**2),0,1)[:,None])+C('#e0402e')*(.75*k*np.clip(np.exp(-((v[:,2]-4)/13.)**2),0,1)[:,None]),z))
        ha.kare((2.5,0,-7.5),(t*.55)%1.25 if b>.6 and k<.3 else 0,16.,(math.pi/2,0,0))
        if ix is None:ix=g.random(n)
        v=B.v;j=np.flatnonzero((v[:,2]<16)&(v[:,1]<-.5));P=v[j[(ix*len(j)).astype(int)]]+[0,-.12,0];NK.kare(P,.20*k*np.clip(np.sin(t*11+f*40),0,1)+1e-4);koy(hl,(-1.5,1.5,14),1e-3);kamera(lerp(64,60,u),lerp(-.30,.16,u),lerp(.14,.08,u),(2.6,0,lerp(10.,9.,u)))
    return kare
# ---------- beden ----------
BL=(9.6,3.6,-50.);YER['baldir']=BL;_sy=Govde.sinyal_yolu
def _esit(P,n=160):P=np.asarray(P,float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,l[-1],n);return np.stack([np.interp(q,l,P[:,i]) for i in range(3)],1)
def _sy2(o,ad,hedef='beyin'):
    if ad!='baldir':return _sy(o,ad,hedef)
    om=_yolk(o.OM,200);j=int(np.argmin(om[:,2]));om=om if om[0,2]<om[-1,2] else om[::-1];return _esit(np.concatenate([_yolk([BL,(9.6,2.6,-34),(8.8,2.4,-8),(6.,3.,8),(2.,3.6,16),tuple(om[0])],120),om]))
Govde.sinyal_yolu=_sy2
def v11():
    """kilitli kasta artıklar birikir → ağrı omurilikten beyne"""
    def ek(G):
        g=np.random.default_rng(3);n=170;m=et('bk','#c4303a','#8e1c28','#ffb0a0',.5,.28,ic=.20,lek=.8,tb=.15)
        for s in(1,-1):
            for y in(-1.3,1.3):q=np.linspace(0,1,50);tek(_yolk([(s*9.4+y*.7,2.2,-37),(s*9.7+y,4.0,-47),(s*9.9+y*.5,3.0,-58),(s*10.3,2.6,-72)],50),.35+1.5*np.exp(-np.abs((q-.30)/.20)**2.4),'bk',m,16)
        P=np.c_[9.7+g.normal(0,1.5,n),.6+g.normal(0,1.,n)-1.2,-48+g.normal(0,4.2,n)];f=g.random(n);A=Toplu(n,mat('ast','#ffb02a','#fff4c8',.9,.2,ic=.9),2)
        def fn(u,t,_):A.kare(P+.3*np.sin(t*2+f[:,None]*[30,40,50]),.34*np.clip(ss(.02,.34,u)*1.6-f*.6,0,1)*(1-.0*u)+1e-4)
        return fn
    return govde_sahne([(0,(44,-.20,.03,(9.,0,-47))),(.34,(36,.16,.02,(9.,0,-48))),(.50,(110,.10,.03,(5,0,-20))),(.74,(120,.0,.04,(1,0,52))),(1,(56,-.34,.08,(0,0,80)))],yara='baldir',yarak=[(0,.1),(.3,1.1),(1,.8)],sinyal=[('baldir',.38,.80)],parla={'beyin':[(.74,0),(.84,1.1),(1,.9)],'omurilik':[(.5,0),(.66,.5)]},nabiz=(1.1,1.7,.75,.95),capa={'art':(9.7,-1.5,-47)},ek=ek)
def v12():
    """kasın sinyali kalbi hızlandırır; böbrek damarları daralır"""
    return govde_sahne([(0,'gogus'),(.20,'kalp'),(.50,'kalp'),(.70,'bobrek_on'),(1,(44,.40,.0,(3.5,0,33)))],sinyal=[('beyin>kalp',.0,.16)],parla={'kalp':[(.08,0),(.22,.9),(.5,.5)],'bobrek':[(.6,0),(.74,.5),(.92,-.5)]},damar={'atar':[(0,1.),(.25,1.15),(.68,1.1),(.90,.55)]},nabiz=(1.1,2.3,.08,.28),nefes=(.3,.55,.1,.4),gizle=('mide','bagirsak','karaciger','safra'))
def v13():
    """karaciğer hastalığı; susuzluk ve ilaçlar"""
    def ek(G):
        g=np.random.default_rng(6);v=G.vb;i=np.flatnonzero((v[:,1]<-3)&(v[:,2]>-60)&(v[:,2]<86));n=230;P=v[g.choice(i,n)]+[0,-.3,0];f=g.random(n);D=Toplu(n,su_(),3);a,b=mat('hp1','#ff5a6a','#ffffff',.7,.15,ic=.25),mat('hp2','#f8f8ff','#ffffff',.7,.15,ic=.25);H_=[];q=np.linspace(0,1,24)
        for k in range(7):E=bos();[setattr(tek(np.c_[0*q,0*q,s*q*3.1],1.55*np.sqrt(np.clip(1-np.clip((q-.55)/.45,0,1)**2,.002,1)),'hap',m,18),'parent',E) for s,m in((1,a),(-1,b))];H_.append((E,g.uniform(-20,20),g.random(),g.uniform(0,6,3)))
        def fn(u,t,_):
            w=(f+t*.45)%1;e=ss(.46,.56,u);D.kare(P-np.c_[0*w,1.5*w,26*w**2],1.05*np.sin(w*math.pi)**.6*e*(1-.6*ss(.78,.9,u))+1e-4)
            for E,x,k,r in H_:y=ss(.70+.06*k,.98+.02*k,u);koy(E,(x,-22-6*k,112-95*y-20*k*y),1.25 if y>0 else 1e-3,tuple(r+t*1.5))
        return fn
    return govde_sahne([(0,(64,-.44,.03,(-3,0,40))),(.14,'karaciger'),(.36,'karaciger'),(.60,(250,-.10,.03,(0,0,20))),(1,(225,.14,.03,(0,0,24)))],parla={'karaciger':[(0,.1),(.12,1.1),(.38,.9),(.5,.2)],'bobrek':[(.5,0)]},ten=[(0,1.,'#ffb59a'),(.5,1.,'#ffb59a'),(.75,1.4,'#ffb070')],nabiz=(1.2,),ek=ek)
exec(RUN)
