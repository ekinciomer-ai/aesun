import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
from scipy.ndimage import map_coordinates
ASI,BAK,FLO,TUK='#b8f03a','#8a5ad0','#4ff0ff','#6fc4ff'
def bos(ad='bos',ana=None):e=bpy.data.objects.new(ad,None);S.collection.objects.link(e);e.parent=ana;return e
# ---------- diş biçimi (SDF). Birim ~mm. y=0 kesit yüzü, z=0 mine-kök sınırı, tepe ~9 ----------
def d_dis(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]);D=_el(P,(0,2.2,2.7),(6.3,5.4,3.9))
    for y,h in((.1,6.3),(4.5,6.1)):D=_sm(D,_el(Q,(3.25,y,h),(2.75,2.5,2.9)),1.1)
    D=_sm(D,_el(P,(0,2.1,-1.6),(4.7,4.0,3.6)),1.6);D=_sm(D,_kap(Q,(2.7,1.2,-2.5),(3.7,.7,-9),2.0,1.35),1.2);return _sm(D,_kap(Q,(3.7,.7,-9),(3.2,.5,-13.6),1.35,.55),.5)
def d_den(P):
    """dentin dış yüzü (mine-dentin sınırı): gövde + her tepeciğin altında boynuz; z<0'da dişin yüzeyi"""
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]);D=_el(P,(0,2.2,1.9),(5.1,4.3,3.3))
    for y in(.3,4.2):D=_sm(D,_kap(Q,(2.7,y,2.6),(3.15,y,6.9),1.75,.55),1.3)
    T=d_dis(P)+.02;return np.maximum(T,_sm(D,np.maximum(T,P[...,2]-.1),.7))
def d_oz(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]);D=_el(P,(0,.5,.9),(2.6,2.2,1.5));D=_sm(D,_kap(Q,(1.7,.4,1.2),(2.2,.3,3.6),.8,.22),.7);D=_sm(D,_kap(Q,(1.7,.4,0),(3.5,.3,-8),.75,.38),.8);return _sm(D,_kap(Q,(3.5,.3,-8),(3.2,.2,-13.4),.38,.20),.2)
def d_cuk(P,k):
    """çürük çukuru: minede dar ağız, dentinde geniş oda"""
    n=.16*np.sin(P[...,0]*3.1+1)*np.sin(P[...,2]*3.7)+.12*np.sin(P[...,0]*6.3+P[...,1]*5);a=_el(P,(0,.2,7.2),(.25+1.15*k,.3+1.5*k,.4+2.4*k));q=max(1e-3,min(1,k*1.6-.6));b=_el(P,(.1,.3,4.95),(.2+2.5*q,.2+2.2*q,.1+1.05*q));return (_sm(a,b,.5) if q>.02 else a)+n*min(1,k*2)
def _kutu(kt,h):g=[np.arange(a,b,h,dtype=np.float32) for a,b in kt];return g,np.stack(np.meshgrid(*g,indexing='ij'),-1)
def _yuz(D,g,h):v,f,_,_=_mc(np.pad(D,1,constant_values=9.),0,spacing=(h,)*3);return v-h+np.array([a[0] for a in g]),f[:,::-1].copy()
def degis(o,v,f,m,col):e=o.data;o.data=mesh('dg',v,f,m,col=col);bpy.data.meshes.remove(e)
SM=lambda D,n=.35:np.clip(.5-D/n,0,1)[:,None]
class Dis:
    """kesik=True: y=0'da ortadan kesik azı dişi (mine, dentin, öz ayrı nesneler); False: bütün diş, önden"""
    def __init__(o,kesik=True,h=.15,et_=True,komsu=True,oz=True):
        o.kesik,o.h=kesik,h;y0=0. if kesik else -4.;o.mm=vet('#ffffff',.55,.16,.07,.05,1.2,1.);o.dm=vet('#ffe6b0',.40,.34,.05,.12,2.6,.5)
        o.g,P=_kutu(((-6.6,6.6),(y0-(.0 if kesik else 0),8.2),(-1.,9.8)),h);o.Pm=P;D=d_dis(P);o.Dd=d_den(P);o.Dm=np.maximum(D,-o.Dd-0.0);o.Dm=np.maximum(o.Dm,-(P[...,2]+.12))
        v,f=_yuz(o.Dm,o.g,h);o.vm=v;o.mine=ob(mesh('mine',v,f,o.mm,col=o.crenk(v)))
        o.gd,Q=_kutu(((-6.6,6.6),(y0,8.2),(-14.6,8.6)),h*1.2);o.Pd=Q;o.Ddt=d_den(Q);o.Ddt=np.maximum(o.Ddt,-d_oz(Q)) if kesik else o.Ddt;v,f=_yuz(o.Ddt,o.gd,h*1.2);o.vd=v;o.dentin=ob(mesh('dentin',v,f,o.dm,col=o.drenk(v)))
        if oz and kesik:
            g,Q=_kutu(((-4.6,4.6),(-1.2,3.2),(-14.4,4.6)),.13);F=d_oz(Q)+.03;F=np.maximum(F,-(Q[...,1]+.22+.0*Q[...,0]));v,f=_yuz(F,g,.13);o.vo=v;o.om=vet('#ff9aa0',.6,.22,.10,.22,2.6,1.);n=gur(v,1.1,.7);o.co=C('#e0606a')*(1+.45*n[:,None]);o.oz=ob(mesh('oz',v,f,o.om,col=o.co));o.damar_kur()
        else:o.oz=None
        if et_:o.cevre(komsu)
    def crenk(o,v,leke=0.,kir=0.,n=None):
        """mine: fildişi beyazı, dentine doğru sıcak"""
        if n is None:n=gur(v,.7,1.)
        k=np.clip(d_den(v.astype(np.float32))/1.3,0,1)[:,None]*(1. if o.kesik else 1.);c=C('#e9dcc0')*(1-k)+C('#f7f6f2')*k;return c*(1+.05*n)[:,None]
    def drenk(o,v,n=None):
        if n is None:n=gur(v,.6,1.)
        z=v[:,2];a=np.arctan2(v[:,0],z-.5);r=np.hypot(v[:,0],z-.5);s=.5+.5*np.sin(a*70+.6*np.sin(r*1.4));c=C('#f2d79c')*(1-.13*s)[:,None];q=ss_(z,-1.,-4.)[:,None];c=c*(1-q)+C('#e8c79c')*(1+.05*np.sin(r*3))[:,None]*q;return c*(1+.10*n)[:,None]
    def damar_kur(o):
        Y=[];o.dv=[]
        for s in(-1,1):
            for j,(dx,r,ad) in enumerate(((-.13,.085,'k'),(.02,.095,'m'),(.15,.075,'s'))):
                for uc in((2.05*s,3.1),(.9*s+.2*j,1.75),(.15*s+.1*j,1.2)):
                    p=_yolk([(3.2*s+dx,-.14,-16.),(3.2*s+dx,-.15,-13.4),(3.5*s+dx,-.20,-8),(2.6*s+dx*1.6,-.24,-3.4),(1.75*s+dx*2,-.27,-.4),(uc[0]+dx,-.30,uc[1]*.7+.1),(uc[0]+dx*.6,-.27,uc[1])],120);o.dv.append((p+np.c_[.07*np.sin(np.linspace(0,22,120)+j*2),0*p[:,0],0*p[:,0]],np.linspace(r,r*.38,120),ad))
        for x0 in np.linspace(-1.9,1.9,13):   # ince uç dalları
            j=int((x0+2)*7)%3;o.dv.append((_yolk([(x0*.6,-.29,.7),(x0*.85,-.31,1.2),(x0*1.02,-.27,1.85-.12*x0*x0)],30),np.linspace(.045,.016,30),'kms'[j]))
        o.dm_={};R={'k':('#ff3a3e','#ffb09c'),'m':('#4a5ed6','#c2ccff'),'s':('#ffd24a','#fff6c8')}
        for a in 'kms':
            P=[(p,r) for p,r,b in o.dv if b==a];x=Damarli('od'+a,P,vet(R[a][1],.55,.22,.16,.05,3.,1.) if 0 else et('od'+a,R[a][0],R[a][0],R[a][1],.6,.24,ic=.18,lek=1.,tb=.1),8);o.dm_[a]=x
    def cevre(o,komsu):
        """diş eti, kemik, komşu dişler"""
        K=(0.,-13.3,13.3) if komsu else(0.,);h=.21;y0=0. if o.kesik else -7.;g,P=_kutu(((-19,19),(y0,9.5),(-18,3.2)),h);B=np.min([d_dis(P-np.array([k,0,0],np.float32)) for k in K],0);ust=.15+.9*np.exp(-np.maximum(B,0)/.9)+.5*np.exp(-((np.abs(np.abs(P[...,0])-6.65))/1.2)**2);D=P[...,2]-ust
        if not o.kesik:D=_sm(-_sm(-D,(P[...,1]+4.7+.10*(P[...,2])+.25*np.cos(P[...,0]*.47)*(P[...,2]<9))*1.,1.2),D*0+9,.1);D=np.maximum(D,-(P[...,1]+4.4-.06*P[...,2]+.35*np.cos(P[...,0]*2*math.pi/13.3)))
        D=np.maximum(D,-(B-.02));v,f=_yuz(D,g,h);b=np.min([d_dis((v-np.array([k,0,0])).astype(np.float32)) for k in K],0);z=v[:,2];n=gur(v,.8,1.);n2=gur(v+30,1.6,1.);et1,bag,km=C('#e0707a'),C('#f2a8a0'),C('#ecd2a4');ks=ss_(z+.5*n,-2.4,-3.0)*ss_(b,.35,.6)*o.kesik
        dl=np.clip((n2-.02)/.22,0,1)*ss_(b,.9,1.4)*ss_(z,-3.6,-4.4);kc=km*(1-.10*n)[:,None]*(1-dl[:,None])+C('#a8443c')*dl[:,None];c=(et1*(1+.16*n)[:,None])*(1-ks[:,None])+kc*ks[:,None];l=(1-ss_(b,.25,.5))*ss_(z,.2,-1.);c=c*(1-l[:,None])+bag*(1+.2*np.sin(z*9))[:,None]*l[:,None];o.et=ob(mesh('et',v,f,vet('#ffc0b8',.45,.26,.06,.25,2.,.9),col=c));o.vet_,o.cet=v,c
        for k in K[1:]:
            for q in(o.mine,o.dentin):x=ob(q.data.copy(),(k,0,0))
            if o.oz:ob(o.oz.data.copy(),(k,0,0))
        if o.kesik:
            x=np.linspace(-20,20,120)
            for z,r,c_,k_ in((-16.6,.34,'#ff3a3e','#ffb09c'),(-17.3,.38,'#4a5ed6','#c2ccff'),(-16.0,.26,'#ffd24a','#fff6c8')):tek(np.c_[x,0*x-.15,z+.18*np.sin(x*.4)],r,'alt',et('alt',c_,c_,k_,.6,.24,ic=.16,lek=1.,tb=.1),12)
    def oy(o,k):
        """çürük: k 0..1"""
        c=d_cuk(o.Pm,k);v,f=_yuz(np.maximum(o.Dm,-c),o.g,o.h);q=np.exp(-np.maximum(d_cuk(v.astype(np.float32),k),0)/.30)[:,None]*min(1,k*4);a=o.crenk(v,n=0*v[:,0]);degis(o.mine,v,f,o.mm,a*(1-q)+C('#5a3414')*q)
        c=d_cuk(o.Pd,k);v,f=_yuz(np.maximum(o.Ddt,-c),o.gd,o.h*1.2);d=np.maximum(d_cuk(v.astype(np.float32),k),0);q=np.exp(-d/.42)[:,None]*min(1,k*3);a=o.drenk(v,0*v[:,0]);degis(o.dentin,v,f,o.dm,a*(1-q)+C('#4a2810')*q)
def yuzey(n,x,y,g,ust=True):
    """dişin üst yüzeyinde rastgele noktalar (z yukarıdan taranır)"""
    X=g.uniform(*x,n);Y=g.uniform(*y,n);Z=np.linspace(9.8,2,160);P=np.stack([np.repeat(X[:,None],160,1),np.repeat(Y[:,None],160,1),np.repeat(Z[None],n,0)],-1).astype(np.float32);D=d_dis(P)<0;i=np.argmax(D,1);return np.c_[X,Y,Z[i]]
def kup(s=1.,tohum=1):
    """küp şeker: tanecikli"""
    a=np.linspace(-1,1,26);V=[];F=[];b=0
    for e in range(3):
        for sg in(-1,1):
            X,Y=np.meshgrid(a,a,indexing='ij');p=np.zeros((26,26,3));p[...,e]=sg;p[...,(e+1)%3]=X;p[...,(e+2)%3]=Y;V.append(p.reshape(-1,3));q=izgara(26,26);F.append((q if sg>0 else q[:,::-1])+b);b+=676
    v=np.concatenate(V);r=np.abs(v);w=v*(1-.05*(np.sort(r,1)[:,1:2]**8));w=w*(1+.045*gur(w*1.0+tohum*9,7.,1.))[:,None];return w*s,np.concatenate(F)
def seker_mat():m=et('seker','#ffffff','#e6ecf6','#ffffff',.7,.22,ic=.16,lek=5.,tb=.5,to=9.,coat=.6);return m
def zincir(g,p0,n,r,yn=None):
    """kok zinciri: n küre merkezi"""
    d=g.normal(size=3) if yn is None else np.array(yn,float);d/=np.linalg.norm(d);P=[np.array(p0,float)]
    for _ in range(n-1):d=d+g.normal(0,.38,3);d/=np.linalg.norm(d);P.append(P[-1]+d*r*1.72)
    return P
def v1():
    """küp şekerler dişe düşer, kamera oluğa iner: bakteri ve asit"""
    lens(34);fon(renk='#5a1424');isik(1.9,.86);D=Dis();g=np.random.default_rng(2);sm=seker_mat();KP=[(ob(mesh('kup',*kup(1.9,i),sm)),np.array(p,float),f_,np.array(v_,float),r) for i,(p,f_,v_,r) in enumerate((((-.6,-.4,9.9),.02,(-7,-9,3),1.),((4.6,.2,11.2),.10,(8,-8,4),-1.3),((-6.4,-.2,10.6),.16,(-9,-6,2),.8)))]
    n=170;b=yuzey(n,(-2.0,2.0),(-.0,2.6),g);b[:,1]-=.12;b[:,2]+=g.uniform(-.02,.32,n);BK=Toplu(n,et('bak',BAK,'#5a35a8','#f0dcff',.8,.25,ic=.16,lek=2.,tb=.2),2,True);br=g.uniform(.13,.21,n);m=150;SG=Toplu(m,mat('sg','#ffffff','#ffffff',.8,.2,ic=.4),2);sf=g.random(m);s0=g.uniform([-3.5,-1.6,9.5],[3.5,.6,13],(m,3));s1=b[g.integers(0,n,m)];q_=420;AS=Toplu(q_,parla_mat(ASI,1.7),2);af=g.random(q_);a0=b[g.integers(0,n,q_)];ad_=g.normal(0,1,(q_,3))
    def kare(u,t):
        for o,p,f_,v_,r in KP:
            k=np.clip((u-f_)/.16,0,1);z=1-k*k;s=max(0,u-f_-.16);ez=.35*math.sin(min(1,s/.10)*math.pi)*math.exp(-s*14);er=ss(.05,.40,s);o.location=Vector(p+[0,0,24*z+ez]+v_*np.array([s*1.4,s*1.4,s*1.4-9*s*s]));o.rotation_euler=(r*(.5*z+1.6*s),.3+r*(.9*z+2.*s),.4+r*s*2);o.scale=(max(1e-3,1-.99*er),)*3
        k=ss(.34,.62,u);BK.kare(b+.03*np.sin(t*3+b*9),br*(1+.12*np.sin(t*5+b[:,0]*8)));w=np.clip((u-.22-sf*.4)/.22,0,1);SG.kare(s0*(1-w)[:,None]+s1*w[:,None],.13*np.sin(w*math.pi)**.5+1e-4)
        q=(af+t*.5)%1;ac=ss(.40,.62,u);AS.kare(a0+ad_*(.10+.75*q)[:,None]*[1,.35,.8]+[0,-.3,-.25*1],(.07+.16*q)*np.sin(q*math.pi)*ac+1e-4)
        kamera(lerp(47,11.5,k),lerp(-.36,.16,u),lerp(.22,.20,u),(lerp(0,.1,k),0,lerp(3.8,6.7,k)));anc('asit',(.5,-.6,7.4))
    return kare
def v2():
    """plak: zincir bakteriler yapışkan tabakada; şeker gelir, asit çıkar"""
    lens(34);fon(renk='#3a1a5a');isik(1.8,1.);g=np.random.default_rng(7);x=np.linspace(-24,24,120);y=np.linspace(-10,24,80);X,Y=np.meshgrid(x,y,indexing='ij');v=np.c_[X.ravel(),Y.ravel(),0*X.ravel()];n_=gur(v,.22,1.);v[:,2]=-7.6+1.1*n_;ob(mesh('mz',v,izgara(120,80),vet('#ffffff',.5,.2,.06,.15,1.6,1.),col=C('#f2ead8')*(1+.10*gur(v,.9,1.))[:,None]))
    P=[];R=[];Z=[]
    for i in range(74):
        r=g.uniform(.62,.92);p0=g.uniform([-13,-3,-6.4],[13,11,3.4]);q=zincir(g,p0,int(g.integers(4,11)),r,g.normal(size=3)*[1,.8,.55])
        for p in q:P.append(p);R.append(r);Z.append(i)
    P=np.array(P);P[:,2]=np.clip(P[:,2],-6.6,5.4);R=np.array(R);Z=np.array(Z);n=len(P);kr=Z%4==0;bm=lambda a,b_:et('kok',a,b_,'#f6e6ff',.85,.22,ic=.16,lek=.8,tb=.25,to=2.,coat=1.);B1=Toplu(int((~kr).sum()),bm(BAK,'#5a35a8'),3,True);B2=Toplu(int(kr.sum()),bm('#d060a8','#8a2a78'),3,True)
    cb=[]
    for i in range(16):p=g.uniform([-12,-2.5,-6],[12,9,3]);d=g.normal(size=3)*[1,.6,.5];d/=np.linalg.norm(d);cb.append(np.array([p+d*w for w in np.linspace(-2.1,2.1,14)]))
    cv,cf=boru(np.array(cb),(.62*np.sqrt(np.clip(1-np.linspace(-1,1,14)**6,.02,1)))[None].repeat(16,0),14);ob(mesh('cubuk',cv,cf,bm('#4a9ad8','#2a5aa8')))
    v=np.c_[X.ravel(),Y.ravel(),0*X.ravel()];v[:,2]=5.2+1.6*gur(v,.16,1.)+.5*gur(v,.5,1.);kp=mat('kaplama','#e8d8b8','#fff6dc',.9,.12,ic=.03,camsi=True,alfa=.10,tane=.2,tolc=1.);kp.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;KP=ob(mesh('mat',v,izgara(120,80),kp));KP.visible_shadow=False
    ip=np.array([_yolk([g.uniform([-15,-2,-6],[15,9,4]) for _ in range(4)],24) for _ in range(46)]);iv,if_=boru(ip,.055,5);ob(mesh('ip',iv,if_,mat('ip','#f0e0c0','#ffffff',.6,.3,ic=.15)))
    m=130;sf=g.random(m);s0=np.c_[g.uniform(-13,13,m),g.uniform(-3.,6,m),g.uniform(11,20,m)];sh=P[g.integers(0,n,m)]+g.normal(0,.4,(m,3))-[0,.9,0];sv,sf_=kristal(6,3,False,.55) if 0 else kup(.42,2);me=mesh('sk',sv,sf_,seker_mat());SK=[ob(me) for _ in range(m)];rr=g.uniform(0,6.28,(m,3));k_=900;AS=Toplu(k_,mat('asit',ASI,'#fbffe0',.8,.14,ic=.6),2);af=g.random(k_);ai=g.integers(0,n,k_);ad=g.normal(0,1,(k_,3));ad/=np.linalg.norm(ad,axis=1)[:,None]
    def kare(u,t):
        A=ss(.56,.80,u);p=P+.10*np.sin(t*1.6+Z[:,None]*[1.,2.,3.]);r=R*(1+.05*np.sin(t*4+Z)*(1+A));B1.kare(p[~kr],r[~kr]);B2.kare(p[kr],r[kr])
        for i,o in enumerate(SK):w=min(1,max(0,(u-.40-.22*sf[i])/.20));o.location=Vector(s0[i]*(1-w)+sh[i]*w+[0,0,-1.*w*(1-w)]);o.rotation_euler=rr[i]+t*1.5;s=min(1,max(0,(1-w)*6))*(1 if w>0 else 1e-3);o.scale=(max(s,1e-3),)*3
        q=(af+t*.42)%1;h=P[ai]+ad*(R[ai]*(.7+1.1*q))[:,None]+np.array([0,-.5,-1.])*(3.6*q**1.5)[:,None];h[:,2]=np.maximum(h[:,2],-6.9);AS.kare(h,(.12+.16*(af*7%1))*np.sin(q*math.pi)**.5*A+1e-4)
        k=ss(.40,.62,u);kamera(lerp(20,33,k),lerp(-.30,.22,u),lerp(.10,.16,u),(lerp(-1,0,k),2,lerp(-1.2,-.4,k)));anc('bak',P[np.argmin(np.linalg.norm(P-[-1,-1,.5],axis=1))]);anc('asit',(1.5,-1.5,-5.4))
    return kare
def v8():
    """mine kabuğu: sert mineral; kalkınca altından dentin çıkar"""
    lens(34);fon(renk='#1c2a5a');isik(1.9,.86);D=Dis();g=np.random.default_rng(3);n=60;i=g.choice(np.flatnonzero((D.vm[:,1]<.3)|(D.vm[:,2]>6)),n);IS=Toplu(n,parla_mat('#ffffff',3.),2);p=D.vm[i]-[0,.15,0];f=g.random(n)
    def kare(u,t):
        k=ss(.50,.72,u);D.mine.location=(0,-1.2*k,6.2*k);D.mine.rotation_euler=(-.10*k,.10*math.sin(t*1.2)*k,0);q=(f+t*.55)%1;IS.kare(p+[0,-1.2*k,6.2*k],.20*np.clip(np.sin(q*math.pi*2)-.55,0,1)*2*(1-k)+1e-4)
        w=ss(.05,.40,u);kamera(lerp(lerp(33,17,w),39,ss(.44,.70,u)),lerp(-.42,.34,u),lerp(.30,.16,u),(lerp(lerp(0,1.8,w),0,k),0,lerp(lerp(3.6,6.8,w),5.6,k)));anc('mine',(3.6,-.3-1.2*k,8.2+6.2*k));anc('dentin',(-3.4,-.2,3.8))
    return kare
class Prizma:
    """mine prizmaları: altıgen dizili çubuklar, üstleri aşınabilir. kur(k): k(x,y)->0..1 aşınma"""
    def __init__(o,ar=2.1,x=17,y=(-3.2,19)):
        g=np.random.default_rng(4);X=[(i*ar+(ar/2)*(j%2),y[0]+j*ar*.866) for i in range(-int(x/ar)-1,int(x/ar)+2) for j in range(int((y[1]-y[0])/(ar*.866)))];o.X=np.array(X);n=o.n=len(X);o.ns=ns=26;o.r=ar*.485;a=np.linspace(0,2*math.pi,ns,endpoint=False);o.zy=np.r_[np.linspace(-15,-1.2,24),np.linspace(-.9,0,5)];o.rt=np.array([.97,.90,.80,.66,.50,.34,.18,.04]);o.nh=nh=len(o.zy)+len(o.rt);o.a=a;o.h=g.normal(0,.10,n);o.d=g.uniform(1.5,3.6,n);o.c=g.uniform(.9,1.9,n);o.f=g.uniform(0,6.28,n)
        F=(izgara(nh,ns,True)[None]+np.arange(n)[:,None,None]*nh*ns).reshape(-1,4);v=o._v(np.zeros(n));t=C('#f3ecdc');w=np.repeat(g.uniform(.86,1.10,n),nh*ns);o.w=w;cz=1-.10*(np.sin(v[:,2]*4.6)>.35);cz*=1-.10*np.abs(np.sin(np.tile(np.repeat(np.arange(nh)*0,ns)+np.tile(np.arange(ns),nh),n)*2.9));o.c0=t[None]*(w*cz)[:,None];o.o=ob(mesh('prizma',v,F,vet('#ffffff',.55,.24,.07,.30,3.2,.8),col=o.c0));o.rn=gur(v,1.6,1.)
        k=np.array([[-40,-2.6,-7],[40,-2.6,-7],[40,30,-7],[-40,30,-7]],float);ob(mesh('ara',k,[(0,1,2,3)],mat('ara','#6a5030','#c0a070',.2,.5)))
    def _v(o,k):
        n,ns=o.n,o.ns;tz=o.h-k*o.d;Z=o.zy[None]+0*tz[:,None];Z=np.where(Z>-9,-9+(Z+9)*(tz[:,None]+9)/9,Z);R=o.r*np.where(o.zy>-.5,.995,1.)[None]*(1-.10*k[:,None]*ss_(Z,-5,0));ct=o.c[:,None]*k[:,None]*(1-o.rt[None]**2)-.10*(1-o.rt[None]**2)*(1-k[:,None]);Zt=tz[:,None]-ct;Rt=o.r*o.rt[None]*(1-.10*k[:,None]);ZZ=np.concatenate([Z,Zt],1);RR=np.concatenate([R,Rt],1)
        return np.stack([o.X[:,0][:,None,None]+RR[...,None]*np.cos(o.a),o.X[:,1][:,None,None]+RR[...,None]*np.sin(o.a),np.repeat(ZZ[...,None],ns,2)],-1).reshape(-1,3)
    def kur(o,k,renk=0.):
        """k (n,) aşınma; renk: asit yeşili payı"""
        k=np.asarray(k,float);v=o._v(k);kk=np.repeat(k,o.nh*o.ns);pr=ss_(v[:,2],-7,-.5)*kk;v[:,2]+=.45*pr*o.rn;v[:,0]+=.10*pr*o.rn;upd(o.o,v);q=(pr*.55)[:,None];c=o.c0*(1-q)+C('#cdb98a')*q;y=(renk*ss_(v[:,2],-6,0)*(.25+.35*kk))[:,None];c=c*(1-y)+C('#b8e05a')*y;o.o.data.color_attributes['Col'].data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel());return v
    def tepe(o,k):return np.c_[o.X,o.h-k*o.d]
def v3():
    """asit mine prizmalarını çözer; kalsiyum ve fosfat ayrılır"""
    lens(34);fon(renk='#2a4a14');isik(1.8,.95);M=Prizma();g=np.random.default_rng(6);f0=g.uniform(0,.22,M.n)+.012*np.abs(M.X[:,0]);n=460;AS=Toplu(n,mat('asit',ASI,'#fbffe0',.8,.14,ic=.6),2);af=g.random(n);ax=np.c_[g.uniform(-15,15,n),g.uniform(-3.4,14,n)];ar=g.uniform(.13,.30,n);on=np.flatnonzero((np.abs(M.X[:,0])<12)&(M.X[:,1]<11));m=300;ci=g.choice(on,m);cf=g.random(m);cd=g.normal(0,1,(m,3));KA=Toplu(m,mat('ka','#ffffff','#bfe0ff',.9,.18,ic=.45),3);FO=Toplu(m,mat('fo','#ff9a3c','#ffe6b0',.9,.2,ic=.45),2)
    def kare(u,t):
        k=ss_(np.full(M.n,u),.10+f0,.72+f0);k=np.clip(k,0,1);M.kur(k,ss(.04,.3,u));T=M.tepe(k);q=(af+t*.33)%1;AS.kare(np.c_[ax+.5*np.sin(t*1.3+af[:,None]*[20,31]),12.5-13.2*q**.9],ar*np.minimum(1,(1-q)*6)*ss(-.05,.12,u)+1e-4)
        ac=ss(.30,.52,u);q=(cf+t*.30)%1;b=T[ci];P=b+np.c_[cd[:,0]*(.4+1.6*q),-.5-1.8*q+cd[:,1]*.4*q,.2+10*q**1.15];s=np.sin(np.clip(q*1.05,0,1)*math.pi)**.4*ac;KA.kare(P,.25*s+1e-4);FO.kare(P+np.c_[.42*np.cos(t*2+cf*40),0*cf-.1,.42*np.sin(t*2+cf*40)],.18*s+1e-4)
        w=ss(.05,.55,u);kamera(lerp(26,19,w),lerp(-.36,.26,u),lerp(.42,.34,u),(0,.6,lerp(.6,.4,w)));anc('min',(-.6,-2.4,3.6))
    return kare
def v4():
    """tükürük dalgası asidi siler, mineral geri oturur; sonra şeker yeniden gelir"""
    lens(34);fon(renk='#143a6a');isik(1.8,.95);M=Prizma();g=np.random.default_rng(9);n=360;AS=Toplu(n,mat('asit',ASI,'#fbffe0',.8,.14,ic=.6),2);af=g.random(n);ax=np.c_[g.uniform(-15,15,n),g.uniform(-3.4,13,n)];ar=g.uniform(.13,.30,n);X,Y=np.meshgrid(np.linspace(-26,26,170),np.r_[np.full(6,-3.9),np.linspace(-3.9,24,70)],indexing='ij');yw=np.r_[np.linspace(0,1,6),np.ones(70)];sm=mat('tuk',TUK,'#f0fbff',1.,.06,ic=.03,camsi=True,alfa=.07,tane=.12,tolc=.8);sm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;SU=ob(mesh('tuk',np.c_[X.ravel(),Y.ravel(),0*X.ravel()],izgara(170,76),sm));SU.visible_shadow=False
    m=320;on=np.flatnonzero((np.abs(M.X[:,0])<13)&(M.X[:,1]<11));ci=g.choice(on,m);cf=g.random(m);cd=g.normal(0,1,(m,3));KA=Toplu(m,mat('ka','#ffffff','#bfe0ff',.9,.18,ic=.5),3);FO=Toplu(m,mat('fo','#ff9a3c','#ffe6b0',.9,.2,ic=.45),2);kb=Toplu(60,mat('kab','#dff4ff','#ffffff',1.,.05,ic=.05,camsi=True,alfa=.12),2);kp=g.uniform([-14,-3.5,.3],[14,10,3.6],(60,3));kr=g.uniform(.10,.34,60);me=mesh('kp',*kup(1.15,4),seker_mat());SK=[(ob(me),g.uniform([-9,-2.4,0],[9,6,0]),.60+.05*i,g.uniform(0,6.28,3)) for i in range(7)]
    def kare(u,t):
        on_=-22+46*ss(.0,.24,u);ek=ss(.62,.78,u);sev=(3.9+.35*np.sin(X*.5-t*3)+.22*np.sin(X*1.1+Y*.6+t*2.2))*(1-.55*ek);H=np.clip((on_-X)/4.5,0,1);H=H*H*(3-2*H)*sev+1.1*np.exp(-((X-on_+3.6)/2.)**2)*(on_<20)-.6*(1-np.clip((on_-X)/2,0,1));z=np.where(yw[None]<1,-3.+(H+3.)*yw[None],H);upd(SU,np.c_[X.ravel(),(Y-.35*np.sin(yw[None]*math.pi)).ravel(),z.ravel()])
        o_=ss_(on_-M.X[:,0],2,14);k=.92-.80*ss_(np.full(M.n,u),.16,.56)*o_+.45*ss(.70,1.,u)*(.7+.3*np.sin(M.f));M.kur(np.clip(k,0,1),(1-ss(.08,.3,u))+ss(.68,.85,u));T=M.tepe(np.clip(k,0,1))
        q=(af+t*.33)%1;sil=np.where(ax[:,0]<on_-3,1-ss(.10,.30,u),1.);geri=ss(.66,.82,u);AS.kare(np.c_[ax+.5*np.sin(t*1.3+af[:,None]*[20,31]),lerp(5.,10.,geri)*(1-q**.9)+.1-.5*q],ar*np.minimum(1,(1-q)*6)*np.maximum(sil,geri)+1e-4)
        ac=ss(.16,.32,u)*(1-ss(.58,.70,u));q=(cf+t*.34)%1;b=T[ci];w=1-q;P=b+np.c_[cd[:,0]*2.*w,-.4-1.1*w+cd[:,1]*.4*w,.1+4.2*w**1.2-.3*(1-w)];s=np.sin(np.clip(q,0,1)*math.pi)**.4*ac;KA.kare(P,.24*s+1e-4);FO.kare(P+np.c_[.42*np.cos(t*2+cf*40),0*cf-.1,.42*np.sin(t*2+cf*40)],.17*s+1e-4)
        q=kp.copy();q[:,2]=.3+(kp[:,2]+t*.5)%3.2;kb.kare(q+.1*np.sin(t*2+kp),kr*(kp[:,0]<on_-6)*(1-ek)+1e-4)
        for o,p,f_,r in SK:w=min(1,max(0,(u-f_)/.10));s=max(0,u-f_-.10);o.location=Vector(p+[0,0,1.2+17*(1-w*w)]);o.rotation_euler=r*(.3+.5*(1-w));o.scale=(max(1e-3,(w>0)*(1-ss(.05,.32,s))),)*3
        k=ss(.45,.68,u);kamera(lerp(23,29,k),lerp(-.34,.24,u),lerp(.36,.30,u),(0,.6,lerp(1.,2.,k)));anc('tuk',(1.2,-3.6,3.0))
    return kare
def v9():
    """bütün diş önden: beyaz leke belirir; florürle küçülür"""
    lens(34);fon(renk='#5a1c2c');isik(1.9,.80);D=Dis(False,.12);v=D.vm;c0=np.tile(C('#f6ead2'),(len(v),1))*(1+.05*gur(v,.7,1.))[:,None];h=np.array([.9,-3.2,2.9]);ng=.30*gur(v,.9,1.)+.10*gur(v+9,2.2,1.);d=np.linalg.norm((v-h)*[1,.6,1.35],axis=1)+ng;D.leke=D.mine;g=np.random.default_rng(5);n=170;f=g.random(n);a=g.uniform(0,6.28,n);FL=Toplu(n,parla_mat(FLO,2.6),2);b=h+np.c_[np.cos(a)*g.uniform(5,12,n),g.uniform(-9,-3,n),np.sin(a)*g.uniform(4,10,n)];e=h+np.c_[g.normal(0,.75,n),0*a-.10,g.normal(0,.6,n)];HL=ob(mesh('hale',*kure(1,4),parla_mat(FLO,.10)),h);HL.visible_shadow=False;HL.hide_render=True;cz=np.ones(len(c0))[:,None]
    def kare(u,t):
        r=lerp(.0,1.75,ss(.03,.34,u))*(1-.62*ss(.62,.98,u));q=(1-ss_(d,r-.55,r+.35))*(r>.05);w=q[:,None]*(.96-.25*ss(.7,1,u));c=c0*(1-w)+np.array([1.,1.,1.])*1.02*w;ka=(np.exp(-((d-r-.25)/.30)**2)*.16*(r>.1))[:,None];renk_yaz(D.mine,np.clip(c*(1-ka),0,1.1))
        k=ss(.52,.64,u);x=(f+t*.42)%1;w=1-(1-x)**1.6;FL.kare(b*(1-w)[:,None]+e*w[:,None]+.25*np.sin(t*2+a[:,None]*[1,2,3])*(1-w)[:,None],(.13+.08*(f*9%1))*np.sin(x*math.pi)**.5*k+1e-4);HL.scale=((2.1+.15*math.sin(t*5))*k*(.8)+1e-3,)*3
        w=ss(.02,.34,u);kamera(lerp(37,21,w),lerp(-.34,.20,u),lerp(.12,.05,u),(lerp(0,.9,w),0,lerp(2.6,3.1,w)));anc('leke',h+[.5,-.3,.3]);anc('flo',h+[-2.2,-1.,1.4])
    return kare
def _tubul():
    """dentin kanalları: özden mineye. Öz=0, mine=1 sınırlı Laplace alanının akım çizgileri (çakışmaz)"""
    from skimage.measure import find_contours
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import spsolve
    h=.1;x=np.arange(-6.6,6.6,h);z=np.arange(-12,8.4,h);X,Z=np.meshgrid(x,z,indexing='ij');P=np.stack([X,0*X,Z],-1).astype(np.float32);O=d_oz(P);E=d_den(P);ic=(O>0)&(E<0);ic[[0,-1]]=False;ic[:,[0,-1]]=False;sn=np.where(O<=0,0.,1.);no=-np.ones(X.shape,int);no[ic]=np.arange(ic.sum());i,j=np.nonzero(ic);m=len(i);R_,K_,D_=[np.arange(m)],[np.arange(m)],[np.full(m,4.)];b=np.zeros(m)
    for a_,c_ in((1,0),(-1,0),(0,1),(0,-1)):q=no[i+a_,j+c_];w=q>=0;R_.append(np.flatnonzero(w));K_.append(q[w]);D_.append(-np.ones(w.sum()));b[~w]+=sn[i+a_,j+c_][~w]
    F=sn.copy();F[ic]=spsolve(coo_matrix((np.concatenate(D_),(np.concatenate(R_),np.concatenate(K_))),shape=(m,m)).tocsr(),b);G=np.stack(np.gradient(F,h),-1);al=lambda A,q:map_coordinates(A,[[(q[0]-x[0])/h],[(q[1]-z[0])/h]],order=1,mode='nearest')[0];Y=[]
    for c in find_contours(O,.06):
        p=np.c_[x[0]+c[:,0]*h,z[0]+c[:,1]*h];l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];s=0.
        while s<l[-1]:
            q=np.array([np.interp(s,l,p[:,0]),np.interp(s,l,p[:,1])]);s+=.10 if q[1]>.8 else .28;y=[q.copy()]
            for _ in range(200):
                d=np.array([al(G[...,0],q),al(G[...,1],q)]);d/=np.linalg.norm(d)+1e-9;q=q+d*.06;y.append(q.copy())
                if al(E,q)>-.05:break
            if len(y)>8:y=np.array(y);w=np.linspace(0,1,40);j_=w*(len(y)-1);k=np.arange(len(y));Y.append(np.c_[np.interp(j_,k,y[:,0])+.03*np.sin(w*9)*np.sin(w*math.pi),0*w-.015,np.interp(j_,k,y[:,1])])
    return Y
def v5():
    """mine çöker, çukur dentine iner; bakteriler kanallardan öze yürür"""
    lens(34);fon(renk='#4a1420');isik(1.8,.88);D=Dis(h=.17);g=np.random.default_rng(8);Y=_tubul();TB=np.array(Y);n=len(Y);tm=et('tub','#8a5420','#6a3a12','#ffd890',.5,.35,ic=.05,lek=2.,tb=.1);T_=ob(mesh('tub',*boru(TB,.032,6),tm));kb=np.array([np.argmax(d_cuk(y[None].astype(np.float32),1.)[0]<.02) if (d_cuk(y[None].astype(np.float32),1.)[0]<.02).any() else -1 for y in Y]);iy=[i for i in range(n) if kb[i]>4];m=100;bi=g.choice(iy,m) if iy else np.zeros(m,int);bf=g.random(m);bm=et('bak',BAK,'#5a35a8','#f0dcff',.8,.25,ic=.30,lek=2.,tb=.2);BT=Toplu(m*3,bm,2,True);k_=420;A=[]
    while len(A)<k_:
        p=np.c_[g.uniform(-2.9,2.9,4000),g.uniform(-.05,1.6,4000),g.uniform(3.7,8.2,4000)].astype(np.float32);d=d_cuk(p,1.);A+=list(p[(d<-.04)&(d>-.34)&(p[:,2]<7.6)])
    A=np.array(A[:k_],float);BC=Toplu(k_,bm,2,True);br=g.uniform(.09,.16,k_);q_=200;AS=Toplu(q_,parla_mat(ASI,1.3),2);af=g.random(q_);ai=g.integers(0,k_,q_);ad=g.normal(0,1,(q_,3))
    def kare(u,t):
        k=ss(.03,.44,u);D.oy(max(.02,k));w=TB.copy();ic=d_cuk(TB.astype(np.float32),max(.02,k));R=np.where(ic<.03,1e-4,.032);upd(T_,boru(TB,R,6)[0]);d=d_cuk(A.astype(np.float32),max(.02,k));BC.kare(A+.025*np.sin(t*4+A*9),br*np.clip(-d*9,0,1)+1e-4);q=(af+t*.6)%1;AS.kare(A[ai]+ad*(.4*q)[:,None]-[0,.12,0],.22*np.sin(q*math.pi)*(d[ai]<-.02)*(1-.6*ss(.5,.7,u))+1e-4)
        gr=ss(.46,.60,u);P=[];S_=[]
        for i,f in zip(bi,bf):
            j0=kb[i]
            for z in range(3):x=(f*1.3+(u-.5)*1.7-.045*z);x=x-math.floor(x) if x>0 else 0;j=j0*(1-x);a=int(j);P.append(Y[i][min(a,39)]+[0,-.05,0]);S_.append(.045*gr*(x>.01)*min(1,(1-x)*8+.6))
        BT.kare(np.array(P),np.array(S_)+1e-4);c=ss(.44,.66,u);kamera(lerp(lerp(26,16,ss(0,.35,u)),7.4,c),lerp(-.30,.16,u),lerp(.24,.05,u),(0,0,lerp(6.2,3.5,c)));anc('cuk',(-.3,-.4,6.4));anc('kanal',(.7,-.2,3.2))
    return kare
def v6():
    """öz şişer ama duvar sert: damarlar sıkışır, öz kararır"""
    lens(34);fon(renk='#4a1018');isik(1.7,.88);D=Dis();v=D.vo;c=np.array([0,.3,.6]);n=v-c*[1,1,0];n[:,2]=(v[:,2]-.6)*(v[:,2]>-2);n/=np.linalg.norm(n,axis=1)[:,None]+1e-6;kt=ss_(v[:,2],-9,-1);g=np.random.default_rng(3);TB=np.array(_tubul());ob(mesh('tub',*boru(TB,.022,6),et('tub','#8a5420','#6a3a12','#ffd890',.5,.35,ic=.05,lek=2.,tb=.1)))
    YL=[p for p,r,a in D.dv if a=='k' and len(p)==120];m=150;AL=Toplu(m,mat('aly','#ff5a4a','#ffd8c8',.8,.25,ic=.5),2);f=g.random(m);yi=g.integers(0,len(YL),m);k_=130;IL=Toplu(k_,mat('il','#fff0d0','#ffffff',.8,.25,ic=.3),2,True);j=g.choice(np.flatnonzero((v[:,1]<-.1)&(v[:,2]>-1.5)),k_);fi=g.random(k_);F=faz(1.2,.25,.55,.95,N/30)
    HL=ob(mesh('hale',*kure(1,4),parla_mat('#ff3020',.8)),(0,-.2,1.2));HL.visible_shadow=False;DV=[]
    for s in(-1,1):   # duvarın bastırma okları
        for p,dd in(((3.9*s,.4),(-s,0)),((3.6*s,3.5),(-s*.8,-.6)),((1.0*s,3.6),(0,-1))):
            e=np.array(dd)/np.linalg.norm(dd);w=np.array([-e[1],e[0]]);p=np.array(p);pt=[p-e*.9-w*.16,p+e*.1-w*.16,p+e*.1-w*.40,p+e*.75,p+e*.1+w*.40,p+e*.1+w*.16,p-e*.9+w*.16];V_=np.array([(x,y_,z) for y_ in(-.35,-.15) for x,z in pt]);F_=[tuple(range(7)),tuple(range(13,6,-1))]+[(i,(i+1)%7,(i+1)%7+7,i+7) for i in range(7)];DV.append((ob(mesh('ok',V_,F_,mat('ok','#fff2c8','#ffffff',.6,.25,ic=.75),smooth=False)),e))
    def kare(u,t):
        s,a=vur(F(u));isl=ss(.05,.40,u);ol=ss(.66,.98,u);k=.16*isl*(1-.4*ol)+.10*s*(1-ol);upd(D.oz,v+n*(k*kt)[:,None]*[1,1.6,1]);co=D.co*(1-.35*isl)+C('#e01c28')*(.45*isl);renk_yaz(D.oz,np.clip(co*(1-ol)+(D.co*.10+C('#3a1a24')*.8)*ol,0,1));D.om.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.10+(.06*isl+.16*s)*(1-ol);D.om.node_tree.nodes['P'].inputs['Emission Color'].default_value=(.9*(1-ol)+.02,.10*(1-ol),.10*(1-ol),1) if not D.om.node_tree.nodes['P'].inputs['Emission Color'].links else (1,1,1,1)
        dr=1+.35*isl*(1-ss(.46,.62,u))-.62*ss(.50,.80,u)
        for x in D.dm_.values():x.daral(max(.2,dr)*(1+.12*s*(1-ol)));x.o.location.y=-1.45*k
        q=(f+F(u)*.16)%1;P=np.array([yol(YL[i],b) for i,b in zip(yi,q)]);AL.kare(P-[0,.12+1.45*k,0],.075*(1-ol)*np.sin(q*math.pi)**.3*max(.3,dr)+1e-4);w=np.clip((u-.10-.35*fi)/.15,0,1);IL.kare(v[j]+n[j]*(k*kt[j])[:,None]*[1,1.6,1]-[0,.10,0]+.05*np.sin(t*2+fi[:,None]*[20,30,40]),.09*w*(1-.5*ol)+1e-4);HL.scale=(3.6*(.5*isl+.5*s)*(1-ol)+1e-3,)*3;HL.hide_render=True
        ok=ss(.50,.60,u)*(1-ss(.84,.92,u))
        for o,e in DV:h=.22*math.sin(t*5);o.location=(e[0]*h,0,e[1]*h);o.scale=(1,1,1);o.hide_render=bool(ok<.5)
        c_=ss(.02,.30,u);kamera(lerp(lerp(27,13.5,c_),17,ss(.45,.8,u)),lerp(-.28,.22,u),lerp(.10,.04,u),(0,0,lerp(lerp(2.,1.0,c_),.6,ss(.5,.8,u))));anc('oz',(.6,-.5,1.0));anc('duv',(-3.7,-.2,1.6))
    return kare
# ---------- beden sahneleri ----------
AGZ=(-2.5,-7.3,75.4);YER['agiz']=AGZ
_sy,_kn=Govde.sinyal_yolu,Govde.kan
def _esit(P,n=160):P=np.asarray(P,float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,l[-1],n);return np.stack([np.interp(q,l,P[:,i]) for i in range(3)],1)
def _sy2(o,ad,hedef='beyin'):return _sy(o,ad,hedef) if ad!='agiz' else _esit(_yolk([AGZ,(-4.6,-4.6,75.6),(-5.6,-1.2,77.6),(-4.2,.4,80.2),(-1.2,1.2,81.2),(0,.4,83.6),(0,-1.,87)],160))
def _kn2(o,a,b):
    if 'agiz' not in(a,b):return _kn(o,a,b)
    p=_yolk([AGZ,(-3.6,-3.6,74.2)]+[(-x,y,z) for x,y,z in o.at['boyun'][:3][::-1]]+[(.9,-1.8,51)],160);p=p if a=='agiz' else p[::-1]
    if b in('kalp','agiz'):return _esit(p)
    return _esit(np.concatenate([p,_kn(o,'kalp',b)]))
Govde.sinyal_yolu,Govde.kan=_sy2,_kn2
def disler(kok=False):
    """çenede minik diş dizisi + tükürük bezleri"""
    m=et('dd','#fbf4e4','#e6d8b8','#ffffff',.8,.2,ic=.22,lek=2.,tb=.1);v,f=kure(1,3);v=np.sign(v)*np.abs(v)**.72;V=[];F=[];b=0
    for z,s in((76.35,1),(75.05,-1)):
        for i in range(14):a=(i-6.5)/6.5*1.28;q=v*[.36+.08*abs(i-6.5)/6.5,.34,.56];c_,s_=math.cos(a),math.sin(a);q=np.c_[q[:,0]*c_-q[:,1]*s_,q[:,0]*s_+q[:,1]*c_,q[:,2]];V.append(q+[3.0*math.sin(a),-4.1-3.6*math.cos(a)*1.0,z]);F.append(f+b);b+=len(v)
    return ob(mesh('disler',np.concatenate(V),np.concatenate(F),m))
def v11():
    """diş ağrısı trigeminal sinirle beyne; uykuda tükürük azalır"""
    def ek(G):
        disler();bm=et('bez','#ffb48a','#e07a5a','#ffe8d8',.7,.25,ic=.14,lek=1.4,tb=.3,to=3.);v,f=kure(1,4);q=v*(1+gur(v,2.6,.22))[:,None];sn=_yolk([(-5.6,-1.2,77.6),(-4.6,-4.6,75.6),AGZ],40);tek(sn,np.linspace(.32,.14,40),'tri',G.M['omurilik'],8);tek(_yolk([(-5.6,-1.2,77.6),(-4.2,.4,80.2),(-1.2,1.2,81.2)],40),.32,'tri',G.M['omurilik'],8)
        for i,p in enumerate(((-3.8,-6.2,79.4),(-3.4,-6.8,83.))):tek(_yolk([(-5.6,-1.2,77.6),(p[0]-1.4,-3.4,(p[2]+77.6)/2),p],40),np.linspace(.26,.07,40),'tri',G.M['omurilik'],8)
        B=[ob(mesh('bez',q*[1.2,1.5,1.9],f,bm),(s*5.6,-1.6,76.4)) for s in(1,-1)]+[ob(mesh('bez',q*[1.1,1.3,.8],f,bm),(s*2.6,-3.8,72.9)) for s in(1,-1)];A=Akis([[(s*5.4,-2.4,76.6),(s*4.9,-5.2,76.8),(s*2.6,-7.2,76.),(s*1.2,-7.9,75.2)] for s in(1,-1)]+[[(s*2.4,-4.2,73.3),(s*1.4,-6.2,74.2),(s*.5,-7.6,75.)] for s in(1,-1)],TUK,150,.26,.30,2.4,4)
        def fn(u,t,_):
            k=ss(.44,.54,u)*(1-.93*ss(.66,.84,u));A.kare(t,k,.45);
            for x in B:x.scale=(1+.07*math.sin(t*6)*k,)*3
        return fn
    return govde_sahne([(0,(30,-.42,.0,(-1.4,-3,76.6))),(.10,(30,-.42,.0,(-1.4,-3,76.6))),(.28,(46,-.52,.10,(0,0,82))),(.42,(46,-.46,.10,(0,0,82))),(.60,(27,-.24,.02,(0,-3,75.6))),(1,(29,.20,.0,(0,-3,75.8)))],yara='agiz',yarak=[(0,.45),(.40,.45),(.54,.0)],sinyal=[('agiz',.0,.20)],parla={'beyin':[(.14,0),(.24,1.),(.44,.7),(.70,-.35)]},nabiz=(1.15,.8,.5,.8),ten=[(0,1.,'#ffb59a'),(.52,1.,'#ffb59a'),(.78,.9,'#6a86ff')],ek=ek)
def v12():
    """apse yayılır: ateş, hızlı kalp; bakteri kapakçığa yerleşir"""
    def ek(G):
        disler();ap=ob(mesh('apse',*kure(1,4),et('ap','#ffe07a','#e88a3a','#fff6c0',.8,.2,ic=.3,lek=1.6,tb=.2)),np.array(AGZ)-[.5,-.6,1.5]);g=np.random.default_rng(4);h=np.array([1.5,-6.6,51.6]);km=mat('kapak','#ffd8c8','#ffffff',1.,.12,ic=.12,camsi=True,alfa=.45);a=np.linspace(0,2*math.pi,61);tek(np.c_[h[0]+1.45*np.cos(a),0*a+h[1]-.1,h[2]+1.45*np.sin(a)],.17,'hlk',et('hlk','#ffe0d0','#ffb8a0','#ffffff',.7,.2,ic=.2,lek=1.,tb=.1),10);Y=[]
        for i in range(3):   # üç yaprakçık
            b=i*2.094+.5;q=np.linspace(0,1,14);w=np.linspace(-1,1,16);V_=np.array([(r*math.cos(b+y*1.02*(1-.0*r)),-.35*math.sin(r*math.pi)*(1-y*y),r*math.sin(b+y*1.02)) for r in q*1.4 for y in w]);Y.append((ob(mesh('yp',V_,izgara(14,16),km),h),b))
        n=90;d=g.normal(size=(n,3));P=h+np.c_[.95+.42*d[:,0],-.35-.35*np.abs(d[:,1]),.45+.42*d[:,2]];BK=Toplu(n,et('bk',BAK,'#5a35a8','#f0dcff',.9,.22,ic=.35,lek=2.,tb=.2),2);f=g.random(n);F=faz(1.2,2.3,.25,.5,N/30);ob(mesh('kh',*kure(2.2,4),parla_mat('#b070ff',.5)),h+[.6,.3,.3]).hide_render=True
        def fn(u,t,_):
            ap.scale=(1.05*ss(-.05,.12,u)*(1+.08*math.sin(t*8)),)*3;s,_a=vur(F(u));k=np.clip((u-.60-.28*f)/.10,0,1);BK.kare(P+[0,0,.12*s],.24*k+1e-4)
            for o,b in Y:o.rotation_euler=(0,0,0);o.scale=(1-.35*s,1+2.2*s,1-.35*s);o.location=Vector(h+[.35*s*math.cos(b),0,.35*s*math.sin(b)])
        return fn
    return govde_sahne([(0,(28,-.40,.0,(-1.2,-3,75.6))),(.16,(28,-.40,.0,(-1.2,-3,75.6))),(.36,(150,-.2,.04,(0,0,52))),(.48,(150,-.1,.04,(0,0,52))),(.66,(40,.04,.05,(1,-2,50))),(1,(25,.16,.08,(1.3,-3,50.8)))],yara='agiz',yarak=[(0,.6),(.3,1.),(1,1.)],akis=[('agiz','kalp',BAK,.10,.34,110),('kalp','bacak',BAK,.30,.5,40),('kalp','kol',BAK,.30,.5,40)],parla={'kalp':[(.30,0),(.44,.6),(.62,.15)],'hipotalamus':[(.24,0),(.36,1.2)]},nabiz=(1.2,2.3,.25,.5),nefes=(.28,.5,.25,.5),ten=[(0,1.,'#ffb59a'),(.20,1.,'#ffb59a'),(.40,2.1,'#ff4a2a'),(1,1.6,'#ff5a3a')],damar={'ten_damar':[(.2,1.),(.42,1.8)]},ek=ek)
def v13():
    """karaciğer CRP salar; sepsiste karaciğer ve böbrek söner"""
    return govde_sahne([(0,(120,-.24,.04,(0,0,54))),(.22,(58,-.44,.03,(-2,0,41))),(.44,(60,-.34,.03,(-1,0,41))),(.66,(66,-.06,.03,(0,0,36))),(1,(60,.14,.03,(1,0,35)))],yara='agiz',akis=[('agiz','karaciger',BAK,.0,.20,80),('karaciger','kalp','#5ad8ff',.18,.42,150),('kalp','bobrek',BAK,.48,.66,90),('kalp','bobrek2',BAK,.48,.66,90)],parla={'karaciger':[(.12,0),(.24,1.2),(.50,.7),(.74,-.8)],'bobrek':[(.50,0),(.62,.9),(.84,-.95)]},nabiz=(1.5,2.2,.5,.8),nefes=(.35,.7,.5,.8),ten=[(0,1.4,'#ff6a48'),(.5,1.4,'#ff6a48'),(.8,1.2,'#8a6ad0')],gizle=('bagirsak','mide'))
def v7():
    """florürlü macunla fırça plağı temizler"""
    lens(34);fon(renk='#5a1c2c');isik(2.0,.82);D=Dis(False,.16);g=np.random.default_rng(6);v=D.vm;s=[]
    for k in(0,-13.3,13.3):j=g.choice(np.flatnonzero((v[:,1]<.6)&(v[:,2]<6.4)),420);s.append(v[j]+[k,-.06,0])
    PL=np.concatenate(s);PL=PL[(np.abs(PL[:,0])<17)];n=len(PL);PK=Toplu(n,et('plak','#e8cf62','#b89a3a','#fff6c0',.7,.3,ic=.14,lek=1.5,tb=.3,to=3.),2,True);pr=g.uniform(.20,.42,n)
    e=bos('firca');bx,by,bz=9.6,1.0,2.5;q,f=kure(1,5);w=np.sign(q)*np.abs(q)**.45*[bx/2,by/2,bz/2];fm=et('fg','#2fb8c8','#1a8aa8','#e0ffff',.7,.14,ic=.10,lek=.2,tb=.02,to=1.,coat=1.);x=ob(mesh('kafa',w,f,fm),(0,-.4,0));x.parent=e;sp=_yolk([(4.2,-.5,0),(7.5,-.6,0),(11,-1.0,.0),(18,-2.2,.2),(34,-6,.6)],50);x=tek(sp,np.interp(np.linspace(0,1,50),[0,.12,.3,1],[.8,.55,.65,1.15]),'sap',fm,18);x.parent=e
    kl=[];kc=[]
    for i in range(11):
        for j in range(4):
            c0=np.array([-4.1+i*.82,.05,-.84+j*.56])
            for _ in range(20):r=.24*math.sqrt(g.random());a=g.uniform(0,6.28);b=c0+[r*math.cos(a),0,r*math.sin(a)];kl.append([b,b+[g.normal(0,.03),1.3,g.normal(0,.03)],b+[g.normal(0,.10),2.7+.15*g.random(),g.normal(0,.10)]]);kc.append(C('#ffffff') if (i+j)%2 else C('#7fe0f0'))
    kl=np.array(kl);KV=boru(kl,np.array([.045,.04,.03])[None].repeat(len(kl),0),5);x=ob(mesh('kil',*KV,vet('#ffffff',.7,.3,.14,0,1.,.4),col=np.repeat(np.array(kc),15,0)));x.parent=e;x.visible_shadow=False;KK=x;y0=KV[0][:,1]
    m=170;mp=np.c_[g.uniform(-4.4,4.4,m),g.uniform(1.5,3.1,m),g.normal(0,.8,m)];MC=Toplu(m,et('macun','#ffffff','#8ff0f4','#ffffff',.8,.12,ic=.20,lek=1.2,tb=.1,to=1.,coat=1.),2,True);mr=g.uniform(.22,.52,m);MC.o.parent=e;k_=260;KB=Toplu(k_,mat('kopuk','#eafcff','#ffffff',1.,.05,ic=.12,camsi=True,alfa=.35),2);kf=g.random(k_);kp=np.c_[g.uniform(-14,14,k_),g.uniform(-4.4,-3.2,k_),g.uniform(-.5,7,k_)];IS=Toplu(40,parla_mat('#ffffff',3.2),2);ip=PL[g.integers(0,n,40)]-[0,.3,0];iff=g.random(40);FL=Toplu(120,parla_mat(FLO,2.4),2);fp=PL[g.integers(0,n,120)];fr=g.random(120);tem=np.full(n,9.)
    xs=lambda u:lerp(13.5,-14.5,ss(.05,.52,u))+1.5*math.sin(u*62)
    U_=np.linspace(0,1,320);X_=np.array([xs(a) for a in U_]);tem=np.array([next((a for a,b in zip(U_,X_) if b<p+3.6),1.) for p in PL[:,0]])+g.uniform(0,.05,n)
    def kare(u,t):
        x=xs(u);ck=ss(.52,.66,u);e.location=(x+16*ck,-6.6-9*ck,3.2+1.5*math.cos(u*62)*(1-ck)-3*ck);e.rotation_euler=(.10,-.06,.04);q=KV[0].copy();q[:,0]+=-.55*math.cos(u*62)*np.clip(y0/2.7,0,1)**2*(1-ck);upd(KK,q)
        k=1-np.clip((u-tem)/.05,0,1);PK.kare(PL,pr*k+1e-4);MC.kare(mp+.06*np.sin(t*9+mp*5),mr*(1-.75*ss(.15,.55,u))*(1-ck)+1e-4)
        q=(kf+t*.35)%1;ac=np.clip((u-np.interp(-kp[:,0],[-13.5,14.5],[.05,.50]))/.05,0,1)*(1-ss(.50,.68,u));KB.kare(kp+np.c_[0*kf,-.3*q,-2.5*q],(.18+.42*(kf*7%1))*np.sin(q*math.pi)**.5*ac+1e-4)
        s_=ss(.54,.66,u);q=(iff+t*.5)%1;IS.kare(ip,.30*np.clip(np.sin(q*2*math.pi)-.5,0,1)*2*s_+1e-4);q=(fr+t*.4)%1;FL.kare(fp-np.c_[0*fr,2.2*(1-q),0*fr],.13*np.sin(q*math.pi)*ss(.10,.3,u)*(1-ss(.8,.95,u))+1e-4)
        kamera(lerp(48,41,u),lerp(-.52,.26,u),lerp(.20,.10,u),(0,0,lerp(2.6,2.9,u)));anc('fir',(x-1.,-5.,4.6))
    return kare
exec(RUN)
