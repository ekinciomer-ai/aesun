import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
class Kume:
    """arada yaratılan nesneleri toplar; gor(k) hepsini açar/kapatır (iki dünyalı sahneler)"""
    def __init__(o):o.once=set(x.name for x in S.objects);o.L=[]
    def bitti(o):o.L=[x for x in S.objects if x.name not in o.once and x.type in('MESH','CURVE','LIGHT') and not x.hide_render];return o
    def gor(o,k):
        for x in o.L:x.hide_render=not k
def duz(L_,u):return float(np.interp(u,[a for a,_ in L_],[b for _,b in L_]))
JEL,KIZ,YSL='#7fe4ff','#ff3a2a','#5cf2a0'
# ---------- omur ve disk. x sağ-sol, arka (omurilik) -y = kameraya, z yukarı; omur arası 8 ----------
def _cev(x,y):return (np.hypot(x/5.3,(y-.1)/3.9)-1)*4.1
def omur_sdf(P,arka=True,h=3.05):
    x,y,z=P[...,0],P[...,1],P[...,2];w=1+.10*(1-np.clip(z/h,-1,1)**2);D=-_sm(-_cev(x*w,y*w),np.hypot(x,y+6.2)-2.75,.5);D=-_sm(-D,-(np.abs(z)-h+.12*np.hypot(x,y)/4*0),.7)
    if arka:
        Q=P.copy();Q[...,0]=np.abs(x);K=_kap(Q,(2.9,-3.0,.9),(3.1,-6.2,.7),.95,.85)
        for a,b,r1,r2 in(((3.1,-6.3,.5),(0,-8.5,-.6),.95,.95),((3.1,-6.2,.6),(7.6,-7.0,1.1),.85,.6),((3.2,-6.6,.4),(3.4,-7.0,2.9),.95,.8),((2.3,-7.6,-.6),(2.5,-7.7,-3.6),.9,.8),((0,-8.5,-.5),(0,-12.6,-1.8),.85,.7),((0,-8.9,-1.6),(0,-12.4,-2.6),.75,.7)):K=_sm(K,_kap(Q,a,b,r1,r2),.55)
        D=_sm(D,K,.5)
    return D
def kmk(ad='kmk',camsi=False,alfa=.22):return mat(ad,'#efe0c4','#fffaf0',.7,.3,ic=.08,camsi=True,alfa=alfa) if camsi else et(ad,'#f2e4ca','#d6b88e','#fffaf0',.5,.36,ic=.09,lek=.55,tb=.28,to=1.8)
def omur(m,arka=True,h=.2):return mesh('omr',*_ag(lambda P:omur_sdf(P,arka),((-9,9),(-14,4.6),(-4.6,4.4)),h),m)
T0=-.92;D0=np.array([math.cos(T0),math.sin(T0),0.])   # fıtığın yönü: arka yan
def cev_r(th):
    """disk çevresinin yarıçapı"""
    r=np.linspace(1.5,6.5,260)[:,None];c,s=np.cos(th)[None],np.sin(th)[None];D=np.maximum(_cev(r*c,r*s),-(np.hypot(r*c,r*s+6.2)-2.75));return np.take_along_axis(np.broadcast_to(r,D.shape),np.argmax(D>0,0)[None],0)[0]
RD=float(cev_r(np.array([T0]))[0])
class Disk:
    """kat kat halkalı disk + jöle. kare(t,cat çatlak 0..1, tas taşma 0..1, ez basılma 0..1, yan katların parlaması)"""
    def __init__(o,nk=9,jel=True,h=1.0,tek_=False):
        nr=nk*7+1;nt=360;o.h=h;s=np.linspace(.42,1,nr);zz=np.linspace(1,-1,14)[1:];o.nr,o.nt=nr,nt;th=np.linspace(0,2*math.pi,nt,endpoint=False)+T0;R=cev_r(th);R=(R+np.roll(R,1)+np.roll(R,-1)+np.roll(R,2)+np.roll(R,-2))/5
        S_=np.r_[s,np.ones(13)];Z=np.r_[np.ones(nr),zz]*h;k=(s-.42)/.58*nk;oy=np.r_[-.11*(np.abs((k%1)-.5)*2)**4,np.zeros(13)];o.K=np.r_[np.minimum(np.floor(k),nk-1),np.full(13,nk-1)];o.S,o.T=np.meshgrid(S_,th,indexing='ij');o.R=R[None];o.Z=(Z+oy)[:,None]+0*o.T;o.dt=(o.T-T0+math.pi)%(2*math.pi)-math.pi
        kk=o.K[:,None]+0*o.T;l=np.sin(o.T*o.R*6.2+o.S*26*np.where(kk%2>0,1,-1)+np.where(o.S>.999,o.Z*7*np.where(kk%2>0,1,-1),0));a,b=C('#f4d6bc'),C('#d8947c');c=np.where((kk%2>0)[...,None],a,b)*(1-.20*(l>.35))[...,None];yv=np.r_[(np.abs((k%1)-.5)*2)**6,np.zeros(13)][:,None,None];o.c0=c*(1-.55*yv);o.kk=kk
        o.m=vet('#fff0e4',.4,.26,.10,.12,2.2,.9);o.o=ob(mesh('dsk',np.zeros((o.S.size,3)),izgara(nr+13,nt,True)[:,::-1].copy(),o.m,col=o.c0.reshape(-1,3)));o.taban=ob(mesh('tbn',np.array([(0,0,-.8*h)]+[(R[i]*.5*math.cos(t),R[i]*.5*math.sin(t),-.8*h) for i,t in enumerate(th)]),[(0,1+(i+1)%nt,1+i)[::-1] for i in range(nt)],et('tbn','#b85a4c','#8a3438','#ffc8b0',.3,.4,ic=.06)))
        o.J=None
        if jel:
            o.jm=mat('jel',JEL,'#ffffff',1.0,.08,ic=.30,camsi=True,alfa=.62);o.jm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.J=ob(bpy.data.meshes.new('jel'));o.J.visible_shadow=False;g=[np.arange(a,b,.16,dtype=np.float32) for a,b in((-4,7.6),(-8.6,3.2),(-2.4,2.6))];o.jg=g;o.P=np.stack(np.meshgrid(*g,indexing='ij'),-1)
        o.kare(0.)
    def kare(o,t=0.,cat=0.,tas=0.,ez=0.,parla=None,yum=None,sal=0.,isir=()):
        """yum: taşan yumrunun yarıçapı (verilmezse tas'tan); isir: [(merkez,yarıçap)] yumrudan yenen yerler"""
        q=np.clip(o.S,0,1);g=np.exp(-(o.dt/.34)**2);ac=cat*(.05+.20*q)*(1-.3*q)*.9;th=o.T+np.sign(o.dt)*ac*np.exp(-np.abs(o.dt)/.35)*np.minimum(1,np.abs(o.dt)/.012);r=o.R*q*(1+.035*ez*q)+1.0*tas*(1-.35*cat)*g*q**3;z=o.Z*(1-.16*ez);dr=cat*np.exp(-(o.dt/(.012+.03*cat))**2);z=np.where(o.S<.9999,z-1.7*o.h*dr,z);upd(o.o,np.stack([r*np.cos(th),r*np.sin(th),z],-1).reshape(-1,3))
        if parla is not None:
            e=np.clip(parla(o.kk),0,1)[...,None];renk_yaz(o.o,(o.c0*(1-.55*e)+C('#ffe27a')*.9*e).reshape(-1,3))
        if o.J is None:return
        P=o.P;f=max(cat*.9,tas);D=_el(P,(.1+.25*f,.35-.25*f,.06+.03*math.sin(t*2.3)),np.array([2.35-.25*tas,1.75-.16*tas,(1.0-.10*tas)*o.h*(1-.14*ez)])*(1+.02*math.sin(t*3.1+1)))
        if f>.02:L_=lerp(1.6,RD+.3,min(1,f*1.15));D=_sm(D,_kap(P,(.5,-.3,0),tuple(D0*L_),.62,.34+.25*tas),.5)
        y=1.55*ss(.35,1.,tas) if yum is None else yum
        if y>.05:
            B=_el(P,tuple(D0*(RD+.35+.62*y)+[0,0,-.15*y]),(1.02*y,1.02*y,1.25*y));B=_sm(B,_el(P,tuple(D0*(RD+.5+.5*y)+[.25*y,-.2*y,-1.0*y]),(.7*y,.7*y,.8*y)),.5)
            D=_sm(D,B,.45)
        for c,r_ in isir:D=-_sm(-D,np.linalg.norm(P-np.array(c,np.float32),axis=-1)-r_,.25)
        D=D+.05*np.sin(P[...,0]*2.6+t*1.7)*np.sin(P[...,1]*2.4-t*1.3);v,fc,_,_=_mc(np.pad(D,1,constant_values=9.),0,spacing=(.16,)*3);v=v-.16+np.array([a[0] for a in o.jg]);old=o.J.data;o.J.data=mesh('jel',v,fc[:,::-1].copy(),o.jm);bpy.data.meshes.remove(old)
YUM=D0*(RD+1.1)
class Sinir:
    """omurga kanalındaki sinir demeti + sağdaki kök. kare(ba baskı 0..1, at(w) ışık)"""
    def __init__(o,z0=26,z1=-26,iki=True,diger=()):
        g=np.random.default_rng(3);o.q=np.linspace(0,1,120);kk=C('#ffdc86');o.m=akim_kat(vet('#fff8d8',.6,.26,.16,.08,2.,.9),1.5,('#5a0800','#ff3a18','#ffd0a0'));z=np.linspace(z0,z1,90);P=[np.c_[.62*np.cos(a)+.10*np.sin(z*.5+i),-5.75+.55*np.sin(a)+.08*np.cos(z*.4+i),z] for i,a in enumerate(np.linspace(0,2*math.pi,9,endpoint=False))]
        v,f=boru(np.array(P),.30,9);o.d=ob(mesh('kda',v,f,o.m,col=np.tile(kk,(len(v),1))*.95));akim_ac(o.d);o.dz=v[:,2];v,f=boru(np.zeros((1,120,3))+o.q[None,:,None],.5,16);o.k=ob(mesh('kok',v,f,o.m,col=np.tile(kk,(len(v),1))));akim_ac(o.k);o.w=np.repeat(o.q,16)
        L_=[]
        for zz in(0,)+tuple(diger):
            for s in(1,-1):
                if zz==0 and s==1:continue
                L_.append(_yolk([(s*.5,-5.7,zz+7),(s*1.3,-5.6,zz+4),(s*2.7,-5.2,zz+1.),(s*3.9,-4.9,zz-2.),(s*5.8,-4.5,zz-5.5),(s*8.6,-3.9,zz-12)],60))
        if L_:v,f=boru(np.array(L_),np.tile(np.linspace(.46,.36,60),(len(L_),1)),12);a=ob(mesh('kk2',v,f,o.m,col=np.tile(kk,(len(v),1))));akim_ac(a)
        o.kare()
    def kare(o,ba=0.,at=None,dem=None):
        P=_yolk([(.5,-5.7,7),(1.3,-5.6,4),(2.75+.45*ba,-5.2-.75*ba,1.1),(3.25+.75*ba,-5.05-1.05*ba,-.2),(3.9+.35*ba,-4.9-.5*ba,-2.2),(5.8,-4.5,-5.5),(8.6,-3.9,-12),(11,-3.6,-20)],120);o.P=P;R=.50*(1-.42*ba*np.exp(-((P[:,2]+.1)/1.1)**2)+.30*ba*(np.exp(-((P[:,2]-2.4)/.9)**2)+np.exp(-((P[:,2]+2.9)/1.)**2)));upd(o.k,boru([P],R[None],16)[0]);o.i0=int(np.argmin(np.abs(P[:,2]+.1)));o.w0=o.i0/119
        akim_yaz(o.k,at(o.w) if at else 0*o.w);akim_yaz(o.d,dem(o.dz) if dem else 0*o.dz)
def isik_o(k=1.):alan((26,-26,20),(0,0,0),13000*k,14,(1,.95,.9));alan((-20,-22,-10),(0,0,0),5200*k,13,(1,.60,.55));alan((4,24,24),(0,0,2),7600*k,12,(1,.75,.68));alan((30,2,-14),(0,0,0),3600*k,11,(.55,.66,1))
# ---------- beden ekleri ----------
YER['bel']=(0,4.6,26);_sy=Govde.sinyal_yolu
def _esit(P,n=160):P=np.asarray(P,float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,l[-1],n);return np.stack([np.interp(q,l,P[:,i]) for i in range(3)],1)
def _sy2(o,ad,hedef='beyin'):
    if ad!='bel':return _sy(o,ad,hedef)
    om=_yolk(o.OM,200);om=om if om[0,2]<om[-1,2] else om[::-1];return _esit(np.concatenate([om,[[0,2.,84],[0,0,86]]]))
Govde.sinyal_yolu=_sy2
ARKA=lambda a:math.pi+a-2*math.pi
def bacak_agri(G):
    """belden ayağa inen ağrı yolu (kişinin sağ... görüntüde arkadan): Tel + akan ışık"""
    P=_yolk([(0,5.6,27)]+[(x,y+.6,z) for x,y,z in G.bac[1:]],160);T=Tel([P[::2]],.62,80,10,'#ffb080',g=2.2,ince=.8);A=Akis([P],'#ff6a3a',90,.75,.7,2.8,5);H=isikli(1.,KIZ,1.1);HK=Halka(4,'#ff5a3a',.014,2.)
    def kare(t,bas,k=1.):
        T.o.hide_render=bool(k*bas<.02);T.kare(lambda w,i:k*np.clip((bas-w)*14,0,1)*(.55+.45*np.sin(w*30-t*10)));A.kare(t,k,.55,bas=bas);koy(H,P[0],3.1*k*(1+.15*math.sin(t*9))+1e-3);HK.kare(P[0]+[0,2.,0],(t*1.)%1.35,9.,k=k)
    kare.P=P;return kare
def v1():
    """diskin içi dışarı taşar, sinire değer; sonra arkadan beden: ağrı ayağa iner"""
    K1=Kume();lens(34);fon(renk='#16284e',g=.95);isik_o();m=kmk();A1=ob(omur(m),(0,0,4.05));A2=ob(omur(m),(0,0,-4.05));ob(omur(m),(0,0,12.1));ob(omur(m),(0,0,-12.1));[ob(mesh('d2',*_ag(lambda P:np.maximum(np.maximum(_cev(P[...,0],P[...,1]),-(np.hypot(P[...,0],P[...,1]+6.2)-2.75)),np.abs(P[...,2])-1.),((-6,6),(-5,5),(-1.4,1.4)),.2),et('d2','#e8b49c','#c07a68','#fff0e4',.4,.3,ic=.08,lek=.8)),(0,0,z)) for z in(8.05,-8.05)];D=Disk();Y=Sinir(diger=(8.05,-8.05));h=isikli(1.,KIZ,1.);K1.bitti();K2=Kume()
    F=govde_sahne([(0,(74,ARKA(.50),.05,(2,2,30))),(.52,(74,ARKA(.50),.05,(2,2,30))),(.64,(120,ARKA(.34),.04,(3,0,8))),(.86,(225,ARKA(.18),.03,(3,0,-40))),(1,(232,ARKA(.10),.03,(3,0,-42)))],gizle=('mide','karaciger','bagirsak','safra'),nabiz=(1.4,),nefes=(.3,),ek=lambda G:(lambda B:(lambda u,t,_:(B(t,ss(.56,.92,u)),anc('ayk',(11.4,-2,-79)))))(bacak_agri(G)));K2.bitti()
    def kare(u,t):
        a=u<.52;K1.gor(a);K2.gor(not a)
        if a:
            q=u/.52;ta=ss(.22,.72,q);ca=ss(.12,.45,q);D.kare(t,ca,ta,.6*ta);ba=ss(.56,.84,q);Y.kare(ba,lambda w:ba*np.clip(np.exp(-((w-Y.w0)/.07)**2)+.9*np.clip((w-Y.w0)*8,0,1)*(.45+.55*np.sin(w*26-t*16)),0,1));A1.location=(0,0,4.05-.14*ta);koy(h,YUM+[.5,-1.2,0],2.6*ba*(1+.12*math.sin(t*13))+1e-3)
            kamera(lerp(38,21,ss(.02,.6,q)),lerp(1.05,.74,q),lerp(.16,.24,q),(lerp(0,2.2,q),lerp(-3.,-3.6,q),lerp(.4,-.2,q)));anc('jl',YUM+[.6,-.9,.5]);anc('kok',Y.P[70])
        else:F(u,t)
    return kare
def v2():
    """beş bel omuru ve diskler; eğilir, yaylanır, yükü diskler alır"""
    lens(34);fon(renk='#15305a',g=.95);isik_o(1.5);isik(3.2,.5);m=kmk();om=omur(m,True,.22);dm=et('d2','#58c8e8','#2a86b8','#f0fcff',.7,.22,ic=.22,lek=.8,tb=.15);v,f=_ag(lambda P:np.maximum(np.maximum(_cev(P[...,0],P[...,1]),-(np.hypot(P[...,0],P[...,1]+6.2)-2.75)),np.abs(P[...,2])-1.),((-6,6),(-5,5),(-1.4,1.4)),.16);n=5;E=[bos() for _ in range(n)];O=[ob(om) for _ in range(n)];DK=[]
    for a,e in zip(O,E):a.parent=e
    for i in range(n-1):DK.append(ob(mesh('dd',v.copy(),f,dm)))
    sk=ob(mesh('skr',*_ag(lambda P:_sm(_sm(_kap(P,(0,0,-3),(0,-3.5,-11),5.4,2.6),_kap(P,(4,-2,-3),(8.5,-3,-7),3.,2.2),1.5),_kap(P,(-4,-2,-3),(-8.5,-3,-7),3.,2.2),1.5),((-12,12),(-10,7),(-15,3)),.4),m));hk=[Halka(2,'#7fe4ff',.012,1.6) for _ in range(n-1)]
    def kare(u,t):
        b=.055*math.sin(t*2.1)*ss(.0,.2,u)+.16*ss(.50,.66,u)*(1-ss(.84,.98,u));y=abs(math.sin(t*4.2))*(1-ss(.48,.56,u))*.55+.75*ss(.54,.68,u);p=np.array([0,0,-16.5]);a=0.;L_=[]
        sk.location=(0,0,-20.6)
        for i in range(n):
            E[i].location=p;E[i].rotation_euler=(a,0,0);L_.append((p.copy(),a))
            if i<n-1:
                r=a;up=np.array([0,-math.sin(a),math.cos(a)]);h=2.0-.42*y;q=p+up*(3.05+h/2);DK[i].location=q;a+=b;DK[i].rotation_euler=(a-b/2,0,0);DK[i].scale=(1+.06*y,1+.06*y,h/2);up2=np.array([0,-math.sin(a),math.cos(a)]);p=q+up2*(3.05+h/2)
                k=float(np.clip(y*1.6-.35,0,1));hk[i].kare(q,(t*.9+i*.2)%1.3,9.5,(0,0,0) if 0 else (math.pi/2+a,0,0),k=k)
        ic=.20+.55*y;dm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=ic;kamera(lerp(78,66,u),lerp(1.30,.62,u),lerp(.06,.10,u),(0,-3,lerp(-1,-1.5,u)));anc('dsk',np.array(DK[2].location)+[2.,-2.6,0]);anc('omr',L_[3][0]+[2.5,-3.2,0])
    return kare
def v8():
    """üst omur kalkar: halka katları sırayla parlar, ortada jöle"""
    lens(34);fon(renk='#3a1030',g=.95);isik_o();m=kmk();U=ob(omur(m),(0,0,4.05));ob(omur(m),(0,0,-4.05));D=Disk();Y=Sinir(z0=3,z1=-26,iki=True);g=np.random.default_rng(3);n=70;S_=Toplu(n,mat('suu','#bfefff','#ffffff',1.2,.05,ic=.55,camsi=True,alfa=.6),2);d=g.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];f=g.random(n);hl=isikli(1.,JEL,.55)
    def kare(u,t):
        k=ss(.02,.26,u);U.location=(0,1.5*k,4.05+24*k);b=ss(.50,.64,u);D.kare(t,0,0,-.15*k,lambda kk:np.exp(-((kk-(9.5-ss(.20,.52,u)*12))/1.1)**2)*(1-b));w=(f+t*.28)%1;S_.kare(np.c_[d[:,0]*2.1,d[:,1]*1.5+.3,.9+w*5.2],.17*np.sin(w*math.pi)*b+1e-4);koy(hl,(0,.3,.9),3.6*b*(1+.06*math.sin(t*5))+1e-3)
        D.jm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.30+.35*b;kamera(lerp(lerp(40,30,k),22,ss(.45,.8,u)),lerp(.72,.18,u),lerp(.18,.92,ss(.04,.5,u)),(0,lerp(-2,-.6,k),lerp(1.5,.2,k)));anc('hlk',(3.1,-2.2,1.05));anc('jl',(0,.3,1.2))
    return kare
def v3():
    """halka içten dışa çatlar, jöle çatlaktan taşar"""
    lens(34);fon(renk='#401018',g=.95);isik_o();m=kmk();mk=kmk('kmc',True,.10);ob(omur(m),(0,0,-4.05));U=ob(omur(mk,False),(0,0,4.05));U.visible_shadow=False;D=Disk();Y=Sinir(z0=14);ok=[Halka(3,'#ffb070',.012,1.5)]
    def kare(u,t):
        y=abs(math.sin(t*3.0))*(1-ss(.5,.62,u));c=ss(.16,.58,u)*(.94+.06*math.sin(t*9));ta=ss(.56,.94,u);D.kare(t,c,ta,y*.9+.5*ta);U.location=(0,0,4.35-.30*y-.2*ta);U.hide_render=bool(u>.40);ok[0].kare((0,0,2.),(t*.95)%1.2,7.,(math.pi/2,0,0),k=float(u<.38));Y.kare(.35*ss(.86,1,u))
        q=ss(.10,.60,u);kamera(lerp(31,17.5,q)+1.5*ss(.7,1,u),lerp(.95,.52,u),lerp(.42,.88,q),(lerp(.4,1.9,q),lerp(-1.2,-2.5,q),lerp(.6,0,q)));anc('cat',D0*3.5+[0,0,1.]);anc('jl',YUM+[0,0,1.1*ss(.6,.9,u)])
    return kare
def v4():
    """taşan parça köke basar; arkadan beden: bacak boyunca ağrı"""
    K1=Kume();lens(34);fon(renk='#420c14',g=.95);isik_o();m=kmk();ob(omur(m),(0,0,-4.05));mk=kmk('kmc',True,.12);ob(omur(m,False),(0,0,4.05));D=Disk();Y=Sinir();h=isikli(1.,KIZ,1.1);HK=Halka(4,'#ff6a3a',.013,2.2);Z=Simsek([tuple(x) for x in Sinir.kare.__get__(Y)() or Y.P[62:110:6]],3,.30,.045,'#ffd0a0',3.);K1.bitti();K2=Kume()
    F=govde_sahne([(0,(96,ARKA(.42),.04,(4,1,10))),(.55,(96,ARKA(.42),.04,(4,1,10))),(1,(170,ARKA(.20),.03,(6,0,-34)))],gizle=('mide','karaciger','bagirsak','safra'),nabiz=(1.5,),nefes=(.35,),parla={'omurilik':[(.5,.2),(1,.2)]},ek=lambda G:(lambda B:(lambda u,t,_:(B(t,.35+.65*ss(.55,.80,u)),anc('bck',(9.4,2.8,-26)),anc('blg',(0,6,27)))))(bacak_agri(G)));K2.bitti()
    def kare(u,t):
        a=u<.55;K1.gor(a);K2.gor(not a)
        if a:
            q=u/.55;ta=lerp(.45,1,ss(.02,.45,q));ba=ss(.20,.55,q)*(1+.05*math.sin(t*12));D.kare(t,1,ta,.5);Y.kare(ba,lambda w:ba*np.clip(1.1*np.exp(-((w-Y.w0)/.06)**2)+np.clip((w-Y.w0)*9,0,1)*(.4+.6*np.sin(w*28-t*18)),0,1));koy(h,YUM+[.6,-1.1,0],3.*ba*(1+.14*math.sin(t*14))+1e-3);HK.kare(YUM+[.8,-2.2,0],(t*1.1)%1.35,5.5,k=float(q>.42));Z.kare(t,ss(.45,.55,q),p=_yolk(Y.P[Y.i0:118:8]+[0,-.3,0],60));kamera(lerp(25,18,q),lerp(.92,.40,q),lerp(.34,.16,q),(2.8,-4,lerp(-.2,-1.4,q)));anc('kok',Y.P[min(119,Y.i0+14)]+[0,-.4,0]);anc('jl',YUM+[.3,-.5,.8])
        else:F(u,t)
    return kare
def v9():
    """jöleden sızan iltihap maddeleri sinire yapışır; küçük dokunuş bile ateşler"""
    lens(34);fon(renk='#3c0a1c',g=.95);isik(2.0,1.15);dip(150,10.,('#8a3a48','#5a1e34'),'#300c1c');g=np.random.default_rng(5);q=np.linspace(0,1,120);ax=[];n=14
    for i in range(n):r=2.1*math.sqrt((i+.5)/n);a=i*2.4;z=(q-.5)*46;ax.append(np.c_[3.4+r*np.cos(a+.25*q*6)+.9*np.sin(q*5),r*np.sin(a+.25*q*6)*.85+.2,z])
    T=Tel(ax,.40,120,12,'#ffe08a',('#5a1000','#ff5a18','#ffe8b0'),1.7,1.);z=(q-.5)*46;kf=mat('klf','#ffd8a8','#ffffff',1.1,.12,ic=.06,camsi=True,alfa=.12);a=tek(np.c_[3.4+.9*np.sin(q*5),0*q+.2,z],3.25,'klf',kf,40);a.visible_shadow=False
    b,fb=kure(1,6);jm=mat('jel',JEL,'#ffffff',1.,.08,ic=.26,camsi=True,alfa=.66);J=ob(mesh('jl',b.copy(),fb,jm),(-7.2,0,0));J.visible_shadow=False;nz=gur(b*1.,1.2,.28)
    N_=240;im=mat('tnf','#ff8a2a','#fff0c8',.9,.2,ic=.75);v,f=protein('tn','#ff8a2a',1.,3,.7),0;vv=np.array([p.co[:] for p in v.vertices]);ff=np.array([p.vertices[:] for p in v.polygons]);k_=kure(1,2);IM=Cok(N_,k_[0]*(1+gur(k_[0]*2,1.3,.5))[:,None],k_[1],im);s0=np.c_[-4.2+g.normal(0,.5,N_),-1.2+g.normal(0,1.2,N_),g.uniform(-5,5,N_)];th=g.uniform(-2.6,-.5,N_);h=g.uniform(-13,13,N_);s1=np.c_[3.4+.9*np.sin((h/46+.5)*5)+3.3*np.cos(th),.2+3.3*np.sin(th),h];f0=g.random(N_);e=g.uniform(0,6.28,(N_,3));pr=ob(mesh('uc',*kure(.5,3),mat('uc','#dfe8ff','#ffffff',.9,.2,ic=.4)));HK=Halka(3,'#dfe8ff',.02,1.6);hl=isikli(1.,'#ff7a2a',.6)
    def kare(u,t):
        w=np.array([ss(.06+.36*x,.34+.36*x,u) for x in f0]);P=s0*(1-w)[:,None]+s1*w[:,None];P[:,2]+=.5*np.sin(t*1.6+f0*30)*(1-w);P[:,1]-=3.2*np.sin(w*math.pi);IM.kare(P,.34*np.clip(w*9,0,1)*(1+.1*np.sin(t*4+f0*40))+1e-4,don(e+t*(1-w)[:,None]*2));upd(J,b*[4.3,3.4,6.2]*(1+nz+.03*np.sin(t*2+b[:,2]*3))[:,None])
        d=(t*(1.25 if u>.56 else .7))%1;yb=ss(.0,.35,d)*(1-ss(.42,.75,d));hs=ss(.52,.66,u);pr.location=(9.6-2.6*yb,-1.6,3.5);pr.hide_render=False;vu=ss(.33,.38,d)*(1-ss(.60,.98,d));HK.kare((7.2,-2.,3.5),max(0,(d-.35)*1.7),3.2);yk=np.clip((d-.35)*2.2,0,2)
        T.kare(lambda w_,i:np.clip(.06+.14*hs*(.5+.5*np.sin(w_*20-t*6))+vu*(.16*np.exp(-((w_-.575)/.03)**2)+hs*1.1*np.exp(-((np.abs(w_-.575)-yk*.55)/.09)**2)+.5*hs),0,1));koy(hl,(3.4,1.5,3.5),6.*hs*vu+1e-3)
        kamera(lerp(38,33,u),lerp(-.34,.26,u),lerp(.08,.03,u),(lerp(-1.2,3.2,ss(.2,.8,u)),0,lerp(0,1.5,u)));anc('jl',(-6.2,-3,2.5));j=int(np.argmin(np.abs(f0-.1)));anc('ilt',P[j]);anc('snr',(3.6,-3.,-1.5))
    return kare
def v11():
    """belden beyne ağrı; amigdala yanar, hipotalamus zinciri başlatır"""
    def ek(G):
        AM=[isikli(1.,'#ff4a2a',1.3) for _ in(0,1)];am=mat('amg','#ff5a3a','#ffe0d0',.9,.25,ic=.5);AB=[ob(mesh('am',*kure(.95,4),am),(s*2.7,-1.6,82.6),(0,0,0),(.8,1.2,.8)) for s in(-1,1)];HI=isikli(1.,'#ffd24a',1.3);SP=Akis([_yolk([(s*2.7,-1.6,82.6),(s*1.6,-1.9,82.4),(0,-.8,81.6)],160) for s in(-1,1)],'#ffb040',50,.28,.18,2.6,5);HK=Halka(4,'#ff6a4a',.016,1.8);bm=G.M['beyin'];SA=ob(mesh('sb2',*kure(1,2)),(0,0,-500))
        def fn(u,t,_):
            a=ss(.50,.60,u);h=ss(.74,.84,u)
            for l,b,s in zip(AM,AB,(-1,1)):koy(l,(s*2.7,-1.6,82.6),2.3*a*(1+.18*math.sin(t*12))+1e-3);b.scale=(.8*a+1e-3,1.2*a+1e-3,.8*a+1e-3)
            koy(HI,(0,-.8,81.5),2.1*h*(1+.12*math.sin(t*8))+1e-3);SP.kare(t,a*ss(.64,.72,u),.8);HK.kare((0,-9.,82.5),(t*.9)%1.35,8.,k=float(.52<u<.8)*.8)
            x=ss(.44,.58,u)
            for o,*_ in [(q,) for q in G.O['beyin'][:1]]:o.scale=(1,1,1);o.hide_render=bool(x>.5)
            anc('amg',(2.7,-2.4,82.6));anc('hip',(0,-1.8,81.5))
        g=np.random.default_rng(2);return fn
    def sar():
        F=govde_sahne([(0,(84,ARKA(.55),.05,(0,2,34))),(.20,(120,ARKA(.9),.05,(0,0,50))),(.44,(66,-.42,.07,(0,0,80))),(.62,(34,-.30,.03,(0,0,83))),(1,(27,.26,.02,(0,0,82.6)))],yara='bel',yarak=[(0,1.2),(.3,.8),(.5,.2)],sinyal=[('bel',.04,.42)],parla={'beyin':[(.38,0),(.46,1.1),(1,.5)],'omurilik':[(0,.2),(.3,.5)],'hipotalamus':[(.7,0),(.84,1.2)]},nabiz=(1.5,),nefes=(.35,),gizle=('mide','bagirsak','karaciger','safra'),ek=ek);return F
    F=sar();b,fb=kure(1,5);gm=mat('byc','#f0a8a0','#ffe4dc',1.1,.2,ic=.05,camsi=True,alfa=.13);g_=b*[6.3,8.0,5.7];g_[:,2]+=np.where(g_[:,2]<-1.6,(-1.6-g_[:,2])*.42,0);r,r2=_kivrim(g_);X=ob(mesh('byc',g_*(1-.15*r-.07*r2)[:,None],fb,gm),(0,.6,86.6));X.visible_shadow=False
    def kare(u,t):F(u,t);X.hide_render=bool(ss(.44,.58,u)<=.5)
    return kare
def v12():
    """böbrek üstü bezleri → adrenalin ve kortizol → kalp, akciğer, damar"""
    return govde_sahne([(0,(54,.50,.02,(4,0,36))),(.24,(48,.34,.02,(4,0,37))),(.44,(64,.10,.03,(2,0,43))),(.62,'kalp'),(1,(104,-.20,.05,(0,0,54)))],sinyal=[('beyin>adrenal',.0,.10)],akis=[('adrenal','kalp','#ffb020',.14,.42,110),('kalp','kol','#ffb020',.52,.84,90),('kalp','kol2','#ffb020',.52,.84,90),('kalp','beyin','#ffd070',.52,.82,60)],parla={'adrenal':[(.04,0),(.14,1.5),(.5,.6)],'kalp':[(.38,0),(.50,1.1),(1,.7)],'akciger':[(.66,0),(.80,.6),(1,.5)]},damar={'atar':[(0,1.),(.5,1.),(.8,1.25)]},nabiz=(1.2,2.6,.40,.58),nefes=(.28,.75,.55,.75),gizle=('mide','bagirsak','karaciger','safra'))
def insan_sdf(P,kl=0.,bc=0.,nz=0.):
    """ayakta insan (boy ~6.2), kol/bacak salınımı kl/bc radyan (yan yüz x yönünde yürür)"""
    D=_el(P,(0,0,2.55+nz),(.44,.50,.56));D=_sm(D,_kap(P,(0,0,2.0+nz),(0,0,1.6+nz),.22,.26),.18);D=_sm(D,_el(P,(0,0,.95+nz),(.50,.80,.95)),.25);D=_sm(D,_el(P,(0,0,.0+nz),(.46,.66,.60)),.35)
    for s in(1,-1):
        a=kl*s;e=np.array([.95*math.sin(a),s*1.0,.35+.95*(1-math.cos(a))+nz]);b=a*.9+.35*abs(kl)+.05;h=e+[.95*math.sin(b),0,-.95*math.cos(b)];o=(0,s*.78,1.38+nz);D=_sm(D,np.minimum(_kap(P,o,tuple(e),.25,.20),_kap(P,tuple(e),tuple(h),.20,.16)),.15)
        a=-bc*s;k=np.array([1.35*math.sin(a),s*.34,-.25-1.30*math.cos(a)+nz]);d=a-max(0,-a*s*0)-.75*max(0.,-a)-.12*abs(bc);f=k+[1.35*math.sin(d),0,-1.35*math.cos(d)];D=_sm(D,np.minimum(_kap(P,(0,s*.34,-.25+nz),tuple(k),.37,.28),_kap(P,tuple(k),tuple(f),.27,.19)),.18);D=_sm(D,_kap(P,tuple(f+[-.05,0,-.05]),tuple(f+[.48,0,-.10]),.19,.16),.10)
    return D
def v5():
    """ağrısı olmayan on kişi; altısının diski taşmış"""
    lens(34);fon(renk='#0e2c4e',g=1.);isik(2.4,1.15);bm=mat('ins','#4a9ad8','#dff2ff',1.25,.25,ic=.08,camsi=True,alfa=.22);v,f=_ag(lambda P:insan_sdf(P,.05,.0),((-1.2,1.3),(-1.9,1.9),(-3.6,3.5)),.10);v=v[:,[1,0,2]]*[-1,-1,1];f=f.copy();XZ=[(x,z) for z,n in((7.3,3),(-.2,4),(-7.7,3)) for x in(np.arange(n)-(n-1)/2)*3.5];tas=[0,2,3,5,6,8];g=np.random.default_rng(2);z=np.linspace(1.55,-.15,9);km=mat('omk','#f4ead4','#ffffff',.6,.3,ic=.30);OM=[];sg=1.0
    for i,(x,zz) in enumerate(XZ):
        E=bos();E.location=(x,0,zz);E.scale=(sg,)*3;a=ob(mesh('ins',v.copy(),f,bm));a.parent=E;a.visible_shadow=False;q=ob(mesh('omg',*toplar(np.c_[0*z,-.25-.10*np.sin(np.linspace(0,6,9)),z],.13,2,yass=np.tile([1.5,1.1,.62],(9,1))),km));q.parent=E;dk=ob(mesh('dk',*kure(.15,3),mat('dk%d'%i,'#7fe4ff','#ffffff',.9,.2,ic=.7)));dk.parent=E;h=isikli(1.,'#ff5a2a',.9);OM.append((E,dk,h,x,zz,tas.index(i) if i in tas else -1))
    gl=isikli(1.,YSL,.16)
    def kare(u,t):
        for i,(E,dk,h,x,zz,k) in enumerate(OM):
            a=ss(.0+.02*i,.10+.02*i,u);E.scale=(sg*a+1e-3,)*3;E.rotation_euler=(0,0,.16*math.sin(t*1.2+i*1.7));b=ss(.46+.045*k,.53+.045*k,u) if k>=0 else 0;r=.16*math.sin(t*1.2+i*1.7);dk.location=(.05+.14*b,-.30-.08*b,.12);dk.scale=(1+.9*b,)*3;P=dk.active_material.node_tree.nodes['P'];c=C('#7fe4ff')*(1-b)+C('#ff4a1a')*b;dk.active_material.node_tree.nodes['RENK'].outputs[0].default_value=(*c,1);P.inputs['Emission Strength'].default_value=.7+.5*b;koy(h,(x+.12*sg,-.5,zz+.12*sg),1.0*b*(1+.12*math.sin(t*7+i))+1e-3)
        koy(gl,(0,3,0),1e-3);kamera(lerp(39,42.5,ss(0,.5,u)),lerp(-.20,.14,u),.02,(0,0,lerp(.4,-.4,u)));anc('tsk',(OM[5][3]+.1,-.6,OM[5][4]+.1))
    return kare
def akyuvar(r,renk='#cfe3ff',c0='#4f63c8',tohum=1,alfa=.55):
    v,f=kure(1,5);g=gur(v+tohum*5,1.3,.22)+gur(v+tohum*9,3.4,.07);w=v*(1+g)[:,None]*r;o=ob(mesh('aky',w,f,mat('aky',renk,'#ffffff',.85,.25,ic=.08,camsi=True,alfa=alfa,tane=.35,tolc=2./r)));o.visible_shadow=False;cm=et('akc',c0,'#3a2a90','#e0dcff',.6,.3,ic=.14,lek=1.2/r);c=ob(mesh('akc',kure(1,4)[0]*[r*.42,r*.36,r*.34],kure(1,4)[1],cm));return o,w,c
def aky_kare(A_,p,t,r,uz=(0,0,0),k=0.):
    o,w,c=A_;d=np.array(uz,float);s=w@d/r;upd(o,w*(1+.05*np.sin(w[:,[1,2,0]]*3/r+t*2.2))+d*(np.maximum(s,0)**2.2*r*k)[:,None]);o.location=p;c.location=Vector(np.array(p)-d*r*.25+[.1*r*math.sin(t),r*.1,.1*r*math.cos(t*.8)])
def v6():
    """makrofajlar taşan parçayı ısıra ısıra küçültür; kök rahatlar"""
    lens(34);fon(renk='#0e3a40',g=.95);isik_o();m=kmk();ob(omur(m),(0,0,-4.05));D=Disk();Y=Sinir(z0=14);M=[(1.30,(9.5,-9.,5.),(4.9,-4.1,.9),'#d9ccff','#7a52d0'),(1.15,(10.,-3.,-5.5),(5.1,-3.0,-.7),'#cfe3ff','#4f63c8'),(1.2,(1.,-12.,6.5),(2.6,-6.0,1.7),'#c8f0e4','#2c9a84')];A_=[akyuvar(r,c,n,i+1,.40) for i,(r,_,_,c,n) in enumerate(M)];n=46;g=np.random.default_rng(4);KR=Toplu(n,mat('krn',JEL,'#ffffff',1.,.1,ic=.5),2);kd=g.normal(0,1,(n,3));kd/=np.linalg.norm(kd,axis=1)[:,None];kf=g.random(n);ki=g.integers(0,3,n);hl=isikli(1.,YSL,.55)
    def kare(u,t):
        k=ss(.30,.92,u);yu=1.55*(1-.86*k);isi=[];cen=D0*(RD+.35+.62*yu)
        for i,(a,(r,b0,b1,_,_)) in enumerate(zip(A_,M)):
            w=ss(-.02+.05*i,.24+.06*i,u);yn=np.array(b1)-YUM;yn/=np.linalg.norm(yn);hd=cen+yn*(yu*.85+r*.72);p=np.array(b0)*(1-w)+hd*w+.10*np.sin(t*np.array([1.3,1.7,1.1])+i);bi=.5+.5*math.sin(t*4.6+i*2.1);p=p-yn*.28*bi*w*float(k<1);aky_kare(a,p,t+i,r,-yn,w*(.25+.35*bi));a[0].location=p
            if w>.9 and yu>.3:isi.append((p-yn*r*.55,r*.72))
        D.kare(t,1-.35*k,1-.55*k,.5*(1-k),yum=yu,isir=isi);w=(kf+t*.7)%1;P=cen+np.array([np.array(A_[i][0].location)-cen for i in ki])*w[:,None]+kd*.35;KR.kare(P,.13*np.sin(w*math.pi)*ss(.24,.34,u)*(1-ss(.90,.98,u))+1e-4);ba=(1-k)*.95;Y.kare(ba,lambda w_:.8*ba*np.clip(np.exp(-((w_-Y.w0)/.06)**2)+np.clip((w_-Y.w0)*9,0,1)*(.4+.5*np.sin(w_*28-t*14)),0,1));koy(hl,Y.P[Y.i0]+[0,1.,0],1.7*ss(.84,.96,u)+1e-3)
        kamera(lerp(21,17,ss(0,.4,u))+1.5*ss(.7,1,u),lerp(.86,.40,u),lerp(.50,.62,u),(3.0,-4.0,.3));anc('mak',np.array(A_[0][0].location)+[.3,-.6,.5]);anc('jl',cen+[0,-.3,.6]);anc('kok',Y.P[min(119,Y.i0+12)])
    return kare
def v13():
    """belin altındaki demet mesaneye gider; büyük fıtık ezince sinyal kesilir, mesane dolar"""
    def ek(G):
        v,f=kure(1,4);MS=ob(mesh('ms',v,f,mat('ms','#ffb0a0','#fff0e0',1.1,.2,ic=.08,camsi=True,alfa=.20)),(0,-3.,7.6));MS.visible_shadow=False;I=ob(mesh('id',v,f,mat('id','#ffd23a','#fff8c0',.8,.15,ic=.38)));YL=[_yolk([(s*.25,4.6,27),(s*.6,4.9,20),(s*1.6+d,4.2,14),(s*2.6+d,1.2,11),(s*1.5+d*.4,-2.5,9.7)],160) for s in(-1,1) for d in(0,.7)];T=Tel([y[::3] for y in YL],.24,50,8,'#ffdc80',g=2.,ince=.8);OK=[_yolk([(x*.28,4.6,30),(x*.3,4.7,24),(x*.5,4.6,17)],40) for x in(-3,-1,1,3)];T2=Tel(OK,.26,40,8,'#ffdc80',g=2.,ince=.7);km=kmk('kmc',True,.25);m0=omur(km,False,.3);[ob(m0,(0,1.2+4.0,z),(0,0,0),.36) for z in(31.6,28.6,25.6,22.6)];jm=mat('jel',JEL,'#ffffff',1.,.08,ic=.5,camsi=True,alfa=.75);J=ob(mesh('jl',*kure(1,4),jm));HX=isikli(1.,KIZ,1.);HK=Halka(4,'#ff5a3a',.016,2.)
        def fn(u,t,_):
            e=ss(.46,.58,u);d=lerp(.62,1.18,ss(.56,.95,u))*(1+.02*math.sin(t*6)*e);MS.scale=(3.7*max(d,.8),3.2*max(d,.8),3.5*max(d,.8));I.scale=(3.45*d,2.95*d,3.25*d);I.location=(0,-3.,7.6-1.0*(1-min(1,d)));y=ss(.40,.54,u);koy(J,(0,6.6-.4*y,24.1),1.,None);J.scale=(1.9*y+1e-3,1.25*y+1e-3,1.0*y+1e-3);koy(HX,(0,7.2,24.1),3.4*e*(1+.14*math.sin(t*11))+1e-3);HK.kare((0,9.,24.1),(t*1.)%1.35,6.,k=e)
            pu=lambda w:np.exp(-((w-(t*1.1)%1.3)/.13)**2);T2.kare(lambda w,i:np.clip(.15+(1-e)*pu(w)+e*pu(w)*(w<.5)+.5*e*np.exp(-((w-.5)/.12)**2),0,1));T.kare(lambda w,i:np.clip((.15+pu(w-.15))*(1-.95*e),0,1));anc('ms',(0,2,8.));anc('dmt',(.6,6.,20));anc('ft',(0,7.5,24.1))
        return fn
    return govde_sahne([(0,(62,ARKA(.50),.05,(0,2,17))),(.14,(56,ARKA(.56),.06,(0,0,12))),(.34,(50,ARKA(.62),.06,(0,0,12))),(.50,(40,ARKA(.50),.05,(0,2,20))),(.66,(40,ARKA(.66),.04,(0,1,18))),(1,(50,ARKA(.90),.04,(0,0,13)))],gizle=('mide','bagirsak','karaciger','safra','bobrek','adrenal'),nabiz=(1.4,),nefes=(.3,),ek=ek)
def v7():
    """yürüyen insan; sonra kırmızı bölgeler: kasık, bacak → acil"""
    K1=Kume();lens(34);fon(renk='#0e3446',g=1.);isik(1.3,1.1);bm=mat('ins','#5ab4e8','#e8f8ff',1.2,.25,ic=.10,camsi=True,alfa=.30);I=ob(bpy.data.meshes.new('ins'));g=[np.arange(a,b,.085,dtype=np.float32) for a,b in((-2.2,2.4),(-1.6,1.6),(-3.7,3.6))];P=np.stack(np.meshgrid(*g,indexing='ij'),-1);km=mat('omk','#f4ead4','#ffffff',.6,.3,ic=.3);z=np.linspace(1.55,-.15,9);OM=ob(mesh('omg',*toplar(np.c_[-.30-.10*np.sin(np.linspace(0,6,9)),0*z,z],.14,2,yass=np.tile([1.1,1.5,.62],(9,1))),km));zm=et('zem','#2f6a84','#1c4860','#bfe8ff',.4,.5,ic=.06,lek=.4,tb=.2);X,Y=np.meshgrid(np.linspace(-24,24,120),np.linspace(-10,20,40),indexing='ij');ob(mesh('zem',np.c_[X.ravel(),Y.ravel(),0*X.ravel()-3.35],izgara(120,40),zm));cz=mat('cz','#8fe0ff','#ffffff',.5,.4,ic=.35);CZ=[ob(mesh('cz',np.array([(-.07,-3,0),(.07,-3,0),(.07,4,0),(-.07,4,0)],float),[(0,1,2,3)],cz)) for _ in range(12)];hl=isikli(1.,YSL,1.1);HK=Halka(3,YSL,.02,1.6);K1.bitti();K2=Kume()
    def ek(G):
        HX=[isikli(1.,KIZ,.9) for _ in range(5)];PP=[(0,-7.5,2.5),(9,-6.5,-6),(9.5,-5.5,-24),(9.8,-4.5,-44),(10.4,-4,-62)];HK=[Halka(4,'#ff5a3a',.014,2.) for _ in range(2)]
        def fn(u,t,_):
            for i,(h,p) in enumerate(zip(HX,PP)):a=ss(.50+.07*i,.57+.07*i,u);koy(h,p,(5.2 if i==0 else 5.8)*a*(1+.10*math.sin(t*8-i))+1e-3)
            HK[0].kare((0,-9,3),(t*.95)%1.35,13,k=ss(.50,.56,u));HK[1].kare((9.6,-8,-30),(t*.95+.5)%1.35,15,k=ss(.66,.74,u));anc('ksk',(0,-9,3.5));anc('bck',(9.6,-6,-34))
        return fn
    F=govde_sahne([(0,(150,-.34,.04,(3,0,2))),(.46,(150,-.34,.04,(3,0,2))),(1,(205,.16,.03,(3,0,-14)))],gizle=('mide','karaciger','bagirsak','safra'),nabiz=(1.3,),nefes=(.3,),ten=[(0,1.,'#ffb59a')],ek=ek);K2.bitti()
    def kare(u,t):
        a=u<.46;K1.gor(a);K2.gor(not a)
        if not a:return F(u,t)
        q=u/.46;ph=t*5.0;nz=.07*abs(math.cos(ph))-.05;D=insan_sdf(P,.55*math.sin(ph),.50*math.sin(ph),nz);v,f,_,_=_mc(np.pad(D,1,constant_values=9.),0,spacing=(.085,)*3);v=v-.085+np.array([x[0] for x in g]);old=I.data;I.data=mesh('ins',v,f[:,::-1].copy(),bm);bpy.data.meshes.remove(old);I.visible_shadow=True;OM.location=(0,0,nz)
        for i,c in enumerate(CZ):c.location=(((i*3.2-t*2.9)+19)%38.4-19,0,-3.33)
        koy(hl,(-.42,0,.15+nz),0.62*(1+.15*math.sin(t*5))+1e-3);HK.kare((-.3,-1.2,.15),(t*.7)%1.3,1.5);kamera(lerp(15,12.5,q),lerp(.10,.62,q),lerp(.05,.08,q),(0,0,lerp(-.35,-.3,q)))
    return kare
exec(RUN)
