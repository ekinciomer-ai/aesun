"""Saydam beden: bütün bölümlerde organ tepkileri. Bölümde kit.py'den SONRA exec edilir; sahne: def v11(): return govde_sahne(...)
Birim cm. x: görüntüde sağ (kişinin solu), y: arkaya, z: yukarı (kasık 0, tepe 93). Kullanım ve adlar: URETIM.md "Organ sahneleri"."""
from scipy.interpolate import CubicSpline
from skimage.measure import marching_cubes as _mc
# ---------- biçim yardımcıları ----------
def _sm(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def _el(P,c,r):p=P-np.array(c,np.float32);r=np.array(r,np.float32);k0=np.linalg.norm(p/r,axis=-1);return k0*(k0-1)/np.maximum(np.linalg.norm(p/(r*r),axis=-1),1e-4)
def _kap(P,a,b,ra,rb):
    a=np.array(a,np.float32);d=np.array(b,np.float32)-a;t=np.clip(((P-a)@d)/float(d@d),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def _ag(fn,kutu,h):
    g=[np.arange(a,b,h,dtype=np.float32) for a,b in kutu];D=fn(np.stack(np.meshgrid(*g,indexing='ij'),-1));v,f,_,_=_mc(np.pad(D,1,constant_values=9.),0,spacing=(h,)*3);return v-h+np.array([a[0] for a in g]),f[:,::-1].copy()
def _yolk(p,n=60):
    p=np.array(p,float)
    if len(p)<3:return p[0]*(1-np.linspace(0,1,n)[:,None])+p[-1]*np.linspace(0,1,n)[:,None]
    l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];from scipy.interpolate import PchipInterpolator;return PchipInterpolator(l/l[-1],p)(np.linspace(0,1,n))
def _ayna(p):return [(-x,y,z) for x,y,z in p]
# ---------- iskelet noktaları (sag = kişinin sağı = görüntüde SOL) ----------
KOL=[(17,.5,61),(23.5,1,38),(28.5,-2,15),(30.5,-3,7),(31.,-3.4,-1)];BACAK=[(8.5,0,7),(9.5,-.5,-36),(10.5,1.5,-76),(11.5,-9,-80)]
KALP=np.array([1.3,-3.4,49.]);BOB={1:np.array([6.3,4.2,31.5]),-1:np.array([-6.3,4.2,30.3])}
YER={'beyin':(0,-6.5,86.5),'hipotalamus':(0,-1,81.6),'hipofiz':(0,-1.8,79.9),'omurilik':(0,4,55),'kalp':(1.6,-7,47.5),'akciger':(-7.,-5.5,54),'karaciger':(-6,-7,40),'mide':(6.2,-5,38),'bagirsak':(0,-7,20),'bobrek':(6.6,2.,31),'bobrek2':(-6.6,2.,30),'adrenal':(5.2,2.2,37.6),'adrenal2':(-5.2,2.2,36.4),'paratiroid':(1.6,-4.,68.6),'ilik':(9,-.5,-10),
 'el':(31,-4.5,-.5),'parmak':(31,-3.4,-1),'kol':(26,-2.5,26),'omuz':(17,-4,61),'bacak':(9.2,-6,-8),'diz':(9.6,-6,-36),'kaval':(10,-3.5,-55),'ayak':(11.5,-9,-80),'karotis':(3.4,-1.4,72),'gogus':(-6,-9.5,56),'karin':(-3,-10,24),'sirt':(-6,10,48),'yuz':(0,-9.5,80),'omuz2':(-17,-4,61),'kol2':(-26,-2.5,26),'bacak2':(-9.2,-6,-8),'kaval2':(-10,-3.5,-55)}
def _beden(P):
    Q=P.copy();Q[...,0]=np.abs(Q[...,0]);D=_el(P,(0,.4,51),(15.5,10.4,16));D=_sm(D,_el(P,(0,.2,34),(13.2,9.4,14)),5);D=_sm(D,_el(P,(0,.8,13),(16.2,10.6,12.5)),5);D=_sm(D,_kap(Q,(0,1,61.5),(15.5,.7,60.5),6.4,5.6),4);D=_sm(D,_kap(P,(0,1.8,62),(0,.8,74),6.2,5.5),3.5)
    H=_sm(_el(P,(0,.6,84),(7.6,9.5,9.6)),_el(P,(0,-2.6,76.5),(5.4,6.4,6.)),3.5);H=_sm(H,_kap(P,(0,-8.4,82),(0,-10.4,78.8),.7,1.2),1.4);H=_sm(H,_el(Q,(7.6,.8,80.5),(.9,1.9,3.2)),.8);D=_sm(D,H,2.2)
    K=_kap(Q,KOL[0],KOL[1],5.3,3.9);K=_sm(K,_kap(Q,KOL[1],KOL[2],4.0,2.5),1.6);K=_sm(K,_el(Q,(29.6,-2.6,10),(1.9,3.6,5.2)),1.6)
    for i,(y,l) in enumerate(((-5.2,-1.2),(-3.6,-2.2),(-2.,-1.6),(-.5,.2))):K=_sm(K,_kap(Q,(30.2,y*.86,7),(31.1,y,l),.95,.72),.55)
    K=_sm(K,_kap(Q,(29.4,-5.,11.5),(30,-7.6,6.4),1.1,.8),.8);D=_sm(D,K,2.6)
    B=_kap(Q,BACAK[0],BACAK[1],8.6,5.3);B=_sm(B,_kap(Q,BACAK[1],BACAK[2],5.2,3.1),2.5);B=_sm(B,_el(Q,(10,2.6,-50),(5.2,5.3,12)),3);B=_sm(B,_kap(Q,(10.6,2,-79),(12,-13,-81),3.4,2.6),2.5);return _sm(D,B,2.2)
def _kivrim(v,s=1.):
    """beyin kıvrımları: alan bükmeli sırt gürültüsü"""
    w=v*s;b=np.stack([gur(w+i*31.7,.30,1.) for i in range(3)],1);q=w+2.2*b;n=gur(q,.62,1.);r=np.exp(-np.abs(n/.12)**1.3);n2=gur(q+50,.95,1.);r2=np.exp(-(n2/.07)**2);return r,r2
class Damarli:
    """tek mesh boru ağı; daral(k): yarıçap çarpanı (nokta başına da olabilir)"""
    def __init__(o,ad,ps,m,ns=9):
        v=[];f=[];o.m0=[];b=0;o.no=[]
        for i,(p,r) in enumerate(ps):p=np.asarray(p,float);a,q=tupler([p],np.broadcast_to(r,(1,len(p))) if np.ndim(r)<2 else r,ns);v.append(a);f.append(q+b);b+=len(a);o.m0.append(np.repeat(p,ns,0));o.no.append(np.full(len(a),i))
        o.v=np.concatenate(v);o.m0=np.concatenate(o.m0);o.no=np.concatenate(o.no);o.o=ob(mesh(ad,o.v,np.concatenate(f),m));o.k=None
    def daral(o,k):
        k=np.asarray(k,float);
        if o.k is None or np.any(o.k!=k):upd(o.o,o.m0+(o.v-o.m0)*(k if k.ndim==0 else k[:,None]));o.k=k
class Akis:
    """yol boyunca akan ışıklı tanecikler (tek mesh)"""
    def __init__(o,yollar,renk,n=60,r=.45,yay=.8,guc=2.6,tohum=2,kuyruk=1.):
        g=np.random.default_rng(tohum);o.Y=[_yolk(p,160) if len(p)<100 else np.asarray(p) for p in yollar];o.n=n;o.f=g.random(n);o.i=np.arange(n)%len(yollar);o.d=g.normal(0,1,(n,3));o.d[:,1]=-np.abs(o.d[:,1])-.5;o.d/=np.linalg.norm(o.d,axis=1)[:,None];o.r=r*g.uniform(.7,1.25,n);o.y=yay;o.b,f=kure(1,2)
        o.o=ob(mesh('akis',np.zeros((n*len(o.b),3)),(f[None]+np.arange(n)[:,None,None]*len(o.b)).reshape(-1,3),parla_mat(renk,guc)));o.o.visible_shadow=False
    def kare(o,t,k=1.,hiz=.35,bas=None,olc=1.):
        """k: görünme 0..1; bas: 0..1 ise akışın ön ucu o orana dek ilerler"""
        q=(o.f+t*hiz)%1;s=olc*o.r*np.minimum(1,np.minimum(q,1-q)*14)*np.clip(k*1.6-o.f*.6,0,1)
        if bas is not None:s=s*np.clip((bas*1.05-q)*25,0,1)
        P=np.array([o.Y[i][min(int(x*159),159)] for i,x in zip(o.i,q)])+o.d*o.y;upd(o.o,(P[:,None]+o.b[None]*s[:,None,None]).reshape(-1,3))
def vur(ph):ph=ph%1;return ss(.18,.34,ph)*(1-ss(.46,.74,ph)),ss(.0,.10,ph)*(1-ss(.16,.30,ph))
def atis(v,s,a):
    """karıncıklar burularak kısalır, kulakçıklar büzülür (kalp.npz koordinatında)"""
    z=v[:,2];w=1-ss_(z,1.6,4.2);wa=ss_(z,2.2,3.4)*(1-ss_(z,5.2,6.4));tp=np.clip((3-z)/9,0,1);ex=.35+tp*2.0;ey=-.1-tp*.6;k=1-.115*s*w-.10*a*wa*np.clip((np.abs(v[:,0])-1.6)/1.2,0,1)+.03*s*ss_(z,3.5,6);x=v[:,0]-ex;y=v[:,1]-ey;o=.16*s*w*tp;c_,s_=np.cos(o),np.sin(o)
    return np.c_[ex+k*(x*c_-y*s_),ey+k*(x*s_+y*c_),z+s*w*(.10+.75*tp)-.22*s*ss_(z,1,3)*(1-ss_(z,4,7))]
def faz(f0,f1=None,a=0.,b=1.,T=6.):
    """değişen hızın faz eğrisi: fn(u)->birikmiş devir. f: saniyedeki devir; a..b arasında f0'dan f1'e çıkar"""
    f1=f0 if f1 is None else f1;u=np.linspace(0,1,400);h=np.array([f0+(f1-f0)*ss(a,b,x) for x in u]);F=np.r_[0,np.cumsum((h[1:]+h[:-1])/2)]*T/399;return lambda x:float(np.interp(x,u,F))
class Govde:
    ORG=('beyin','omurilik','kalp','akciger','karaciger','mide','bagirsak','bobrek','adrenal','paratiroid','ilik')
    def __init__(o,kemik=True,ten='#ffb59a',tenk=.62):
        o.M={};o.ic={};o.O={};o.kn={}
        v,f=_ag(_beden,((-36,36),(-17,14),(-86,96)),.8);o.ten=mat('ten','#7a2a26',ten,tenk,.35,ic=.02,camsi=True,alfa=.0);o.ten.node_tree.nodes['CAM'].inputs[4].default_value=.34;o.tk=tenk;o.beden=ob(mesh('beden',v,f,o.ten));o.beden.visible_shadow=False;o.vb=v
        # beyin
        b,fb=kure(1,6);x=b[:,0];g_=b*[6.3,8.0,5.7];g_[:,2]+=np.where(g_[:,2]<-1.6,(-1.6-g_[:,2])*.42,0);r,r2=_kivrim(g_);ya=np.exp(-(x/.045)**2)*(b[:,2]>-.25);ic=1-.15*r-.07*r2-.24*ya;g_=g_*ic[:,None];c=C('#f0a8a0')*(1-.0)*np.ones((len(b),1));c=c*(1-.88*np.clip(.9*r+.5*r2+ya,0,1))[:,None]+C('#7a1626')*(.8*np.clip(.9*r+.5*r2+ya,0,1))[:,None]
        mb=o.mal('beyin',vet('#ffd8d0',.45,.28,.10,.12,1.2,1.));o.O['beyin']=[ob(mesh('beyin',g_,fb,mb,col=c),(0,.6,86.6))]
        q,fq=kure(1,5);q=q*[4.6,2.9,2.5];q=q*(1+.035*np.sin(q[:,2]*13+.6*np.abs(q[:,0])))[:,None];v_,f_=tupler([_yolk([(0,1.6,84),(0,2.4,80.5),(0,3.6,77.4)],20)],np.linspace(1.9,1.2,20)[None],16);o.O['beyin'].append(ob(mesh('sap',v_,f_,mb,col=np.tile(C('#e8b8a0'),(len(v_),1)))));o.O['beyin'].append(ob(mesh('bycik',q,fq,mb,col=np.tile(C('#d98a86'),(len(q),1))*(.8+.25*np.sin(q[:,2:3]*13+.6*np.abs(q[:,:1])))),(0,5.6,81.2)))
        hm=o.mal('hipotalamus',et('hip','#ffd24a','#ff9a2a','#fff6c8',.7,.25,ic=.12,lek=.8,tb=.1));kv,kf=kure(1,4);o.O['hipotalamus']=[ob(mesh('hip',kv*[1.5,1.7,1.1],kf,hm),(0,-.6,81.6)),ob(mesh('hpf',kv*[.75,.75,.7],kf,hm),(0,-1.6,79.9))]
        # sinirler: omurilik + kollar + bacaklar
        sm_=o.mal('omurilik',et('oml','#ffd86a','#e8a030','#fff6d0',.7,.28,ic=.16,lek=.7,tb=.1));OM=[(0,3.4,78.5),(0,4.4,75),(0,4.2,66),(0,6.4,52),(0,5.2,34),(0,4.6,26)];o.sin=[(_yolk(OM,90),np.linspace(1.15,.55,90))]
        kol=[(0,4.4,67),(6,2.5,64.5),(13,1.4,62),(19,1.2,52),(23.3,1.,38),(26.,-1.,26),(28.5,-2.4,14),(30.4,-3.2,6),(31.,-3.5,-1)];bac=[(0,4.8,31),(4,5,22),(7.4,4.,11),(8.8,2.4,-6),(9.6,2.,-34),(10.2,1.8,-56),(10.7,1.,-76),(11.4,-6,-80)]
        for p,rr in((kol,.34),(bac,.44)):
            for q in(p,_ayna(p)):o.sin.append((_yolk(q,90),np.linspace(rr,rr*.4,90)))
        for z in np.linspace(60,36,9):
            for s in(1,-1):o.sin.append((_yolk([(0,5.8,z),(s*6,7.5,z-.5),(s*12,4.5,z-2.5),(s*13.4,-1.5,z-4.5)],30),np.linspace(.20,.07,30)))
        for y in(-5.1,-2.,-.5):
            for s in(1,-1):o.sin.append((_yolk([(s*28.7,-2.4,13),(s*30.2,y*.8,6),(s*31,y,-.6)],20),np.linspace(.2,.08,20)))
        o.sinir=Damarli('sinir',o.sin,sm_,7);o.kol,o.bac,o.OM=kol,bac,OM
        # akciğerler
        am=o.mal('akciger',et('akc','#e88a8a','#b84a58','#ffd8d0',.55,.34,ic=.06,lek=.5,dam='#8a2436',dol=.5,dkal=.03,tb=.2,to=1.6,camsi=False,alfa=1) if 0 else et('akc','#e58d8b','#b9505c','#ffd8d0',.55,.34,ic=.06,lek=.5,dam='#8a2436',dol=.5,dkal=.03,tb=.2,to=1.6));o.O['akciger']=[]
        for y in(-1,1):
            v,f=akc(y,16,80,90);v=v*[1.02,.92,.98]+[y*.4,.6,42.2];o.O['akciger'].append((ob(mesh('akc',v,f,am)),v,y))
        mh=et('sol','#e9c9b8','#c99a86','#ffffff',.5,.3,ic=.10,lek=.5,tb=.1);z=np.linspace(0,1,120);o.O['soluk']=[]
        p=_yolk([(0,-2.,74),(0,-1.2,66),(0,.6,57.5)],120);v,f=tupler([p],(.85*(1+.10*np.sin(z*110)))[None],14);ob(mesh('trk',v,f,mh))
        # kalp + koronerler
        q=np.load(os.path.join(_d,'kalp.npz'));o.hv=q['v'].astype(float);m=et('kalp','#ffffff','#ffffff','#ffb8a0',.55,.24,ic=.07,tb=.22,to=2.2,coat=1);n=m.node_tree;at=n.nodes.new('ShaderNodeVertexColor');at.layer_name='Col';P=n.nodes['P'];n.links.new(at.outputs[0],P.inputs['Base Color']);n.links.new(at.outputs[0],P.inputs['Emission Color']);o.mal('kalp',m);o.ks=.70;o.O['kalp']=[ob(mesh('kalp',o.hv,q['f'],m,col=q['c']),KALP,(0,0,0),o.ks)]
        # karaciğer, mide, bağırsak
        def kc(P):
            D=_sm(_el(P,(-5.6,-.4,40.2),(8.6,7.,6.4)),_el(P,(2.6,-3.4,42.2),(7.2,4.4,3.2)),3.5);kes=(P@np.array([-.34,.30,-.89],np.float32))+33.4;D=-_sm(-D,-(kes),1.4);return D+.12*np.sin(P[...,0]*.8+P[...,2]*.5)
        v,f=_ag(kc,((-16,12),(-10,9),(30,49)),.42);yr=np.exp(-((v[:,0]-.4)/.45)**2)*(v[:,1]<0);v[:,1]+=.55*yr;o.O['karaciger']=[ob(mesh('kc',v,f,o.mal('karaciger',et('kc','#8e2f28','#5c1a1c','#ff9c80',.55,.22,ic=.07,lek=.4,tb=.16,to=1.4,coat=1))))]
        v,f=kure(1,4);sf=et('saf','#7fae4a','#4f7a2c','#e6ffc0',.6,.2,ic=.10,lek=.6,tb=.1);ob(mesh('saf',v*[1.2,1.5,2.6],f,sf),(-5.,-5.,34.2),(.2,.25,0));o.O['safra']=[]
        p=_yolk([(1.2,1.,45.5),(3.4,-.6,44.5),(6.6,-1.6,42.5),(8.,-2.6,39.),(6.4,-3.6,35.6),(2.8,-3.6,34.4),(-.6,-2.4,34.6),(-2.2,-1.4,33.6)],110);z=np.linspace(0,1,110);rr=np.interp(z,[0,.12,.3,.5,.68,.85,1],[.9,1.6,3.,3.2,2.5,1.3,.95]);v,f=tupler([p],rr[None],26);o.O['mide']=[ob(mesh('mide',v,f,o.mal('mide',et('mide','#d98476','#a84a48','#ffd2c0',.5,.28,ic=.06,lek=.45,dam='#8c2a34',dol=.45,dkal=.03,tb=.2,to=1.3))))]
        g=np.random.default_rng(5);p=[]
        for k,z in enumerate(np.linspace(28.6,11.6,8)):
            w=7.4*math.sqrt(max(.2,1-((z-20.5)/12)**2))
            for x in(np.linspace(-w,w,6) if k%2 else np.linspace(w,-w,6)):p.append((x,-2.6+g.uniform(-2.4,1.6),z+g.uniform(-1.1,1.1)))
        p=CubicSpline(np.arange(len(p)),np.array(p))(np.linspace(0,len(p)-1,620));z=np.linspace(0,1,620);v,f=tupler([p],(1.18*(1+.09*np.sin(z*330)))[None],14);bm=o.mal('bagirsak',et('ince','#e79a86','#c46a60','#ffe0d0',.5,.3,ic=.06,lek=.5,tb=.15,to=1.2));o.O['bagirsak']=[ob(mesh('ince',v,f,bm))]
        p=_yolk([(-9.2,-.6,11.5),(-10.6,-.4,18),(-10.4,-.6,27),(-9.,-2.4,30.6),(-3,-5,29.6),(3.6,-4.8,30),(9.2,-1.4,32.),(10.6,-.2,26),(10.4,-.2,17),(8,-1,11),(3.6,.4,9.6),(.6,2.2,7.6)],320);z=np.linspace(0,1,320);v,f=tupler([p],(1.75*(1+.16*np.abs(np.sin(z*62))-.05))[None],18);o.O['bagirsak'].append(ob(mesh('kal',v,f,bm)))
        # böbrek + böbrek üstü bezi
        bb=o.mal('bobrek',bob_mat());ad=o.mal('adrenal',et('adr','#ffc24a','#e08a22','#fff2b8',.7,.26,ic=.14,lek=.8,tb=.2,to=2.));o.O['bobrek']=[];o.O['adrenal']=[]
        def ada(P):D=_sm(_kap(P,(-2.6,0,-.7),(0,0,1.5),.45,.62),_kap(P,(2.4,0,-.9),(0,0,1.5),.42,.62),.7);return D+.10*np.sin(P[...,0]*3.1+P[...,1]*2)
        va,fa=_ag(ada,((-4,4),(-1.6,1.6),(-2,3)),.16)
        for y in(1,-1):v,f=bobrek(y,90,90);o.O['bobrek'].append(ob(mesh('bob',v,f,bb),BOB[y],(0,-y*.16,0),.92));o.O['adrenal'].append(ob(mesh('adr',va*[1,1.3,1],fa,ad),BOB[y]+[-y*1.,-.6,5.7],(0,-y*.25,0),1.05))
        # tiroid + paratiroid
        tm=et('tir','#c8504c','#8c2a30','#ffb8a0',.5,.28,ic=.06,lek=.5,tb=.2);v,f=kure(1,3)
        for s in(1,-1):ob(mesh('tir',v*[1.,1.,2.2],f,tm),(s*1.7,-2.6,68.6),(0,s*.15,0))
        ob(mesh('tir',v*[1.1,.5,.7],f,tm),(0,-3.,67.6));pm=o.mal('paratiroid',et('prt','#ffd34d','#ff9a2a','#fff6c8',.7,.25,ic=.2,lek=1.,tb=.1));o.O['paratiroid']=[ob(mesh('prt',v*[.42,.36,.55],f,pm),(s*1.75,-3.55,68.6+z)) for s in(1,-1) for z in(-1.1,1.1)]
        # damarlar
        A=[];T=[];kk=[]
        def ek(L_,p,r0,r1,n=70):L_.append((_yolk(p,n),np.linspace(r0,r1,n)))
        o.at={'aort':[(1.,-1.6,54.5),(1.6,1.2,57),(1.6,4.,54.),(1.1,4.4,44),(.9,3.6,34),(.8,3.,22)],'boyun':[(1.,-1.,56),(3.2,-.6,63),(3.6,-1.2,72),(3.4,-.8,79),(3.4,.4,83.5)],'kol':[(1.6,0,57),(8,.2,61.6),(15.5,.2,60),(20.5,-.4,50),(24.2,-.6,37),(27,-2.8,24),(29.2,-4,11),(30.6,-4.6,3)],'bacak':[(.8,3.,22),(4.2,1.6,15),(8.6,-2.6,6),(9.4,-2.8,-14),(9.8,1.4,-37),(10.2,.4,-58),(10.7,-1.6,-76),(11.4,-8,-79.4)],'bob':[(.9,3.7,33.5),(2.6,3.2,32.4),(4.6,3.6,31.6)],'karaciger':[(1.,4,40.5),(-1.,1.,40.2),(-3.4,-.6,38.6)],'bagirsak':[(.9,3.4,31),(.6,.8,27),(0,-1.6,20)]}
        ek(A,o.at['aort'],1.15,.8,120);ek(A,_yolk([(.8,3,22),(-3.6,1.6,15)],20),.55,.5,20)
        for k,r0,r1 in(('boyun',.42,.26),('kol',.42,.14),('bacak',.52,.16),('bob',.36,.26)):
            p=o.at[k]
            for q in(p,_ayna(p)):ek(A,q,r0,r1)
        ek(A,o.at['karaciger'],.34,.2);ek(A,o.at['bagirsak'],.36,.22)
        kay=lambda p,dx,dy:[(x+(dx if x>=0 else -dx),y+dy,z) for x,y,z in p]
        ek(T,[(-1.7,2.6,20),(-1.8,3.,34),(-1.9,2.6,44),(-1.8,.4,50),(-1.7,-.6,55),(-1.9,-.4,58.5)],1.2,.62,120)
        for k,r0,r1 in(('boyun',.46,.28),('kol',.42,.16),('bacak',.52,.2)):
            p=kay(o.at[k],1.15,.7)
            for q in(p,_ayna(p)):ek(T,q[1:] if k!='boyun' else q,r0,r1)
        for s in(1,-1):ek(T,[(-1.7,2.4,32.4),(s*2.2,2.2,31.2),(s*4.6,2.8,30.6)],.42,.3)
        o.atar=Damarli('atar',A,o.mal('atar',et('ata','#f0383c','#b01020','#ffb09c',.6,.26,ic=.14,lek=.5,tb=.1)),9);o.topl=Damarli('topl',T,o.mal('topl',et('top','#4a5ed6','#2b3a9c','#c2ccff',.6,.26,ic=.12,lek=.5,tb=.1)),9)
        # ten altı ince damarlar (ısınma/soğuma, damar daralması bunlarda görünür)
        g=np.random.default_rng(8);N_=np.zeros((len(o.vb),3));me=o.beden.data;me.calc_normals_split() if hasattr(me,'calc_normals_split') else None;nn=np.zeros(len(o.vb)*3,np.float32);me.vertices.foreach_get('normal',nn);N_=nn.reshape(-1,3);tr=cKDTree(o.vb);PP=[];i=0
        while len(PP)<230 and i<900:
            i+=1;j=g.integers(len(o.vb))
            if o.vb[j,2]>64:continue
            p=o.vb[j].copy();d=g.normal(size=3);yo=[p-N_[j]*.35]
            for _ in range(22):
                n_=N_[j];d=d-n_*(d@n_)+g.normal(0,.28,3)+np.array([0,0,-.10]);d/=np.linalg.norm(d);p=p+d*.75;j=tr.query(p)[1];p=o.vb[j]*.5+p*.5;yo.append(p-N_[j]*.35)
            PP.append((CubicSpline(np.arange(8),np.array(yo)[::3][:8])(np.linspace(0,7,34)),np.linspace(.15,.04,34)))
        o.ince=Damarli('inceD',PP,o.mal('ten_damar',mat('td','#ff4a40','#ffb09c',.5,.4,ic=.25,camsi=True,alfa=.18)),5)
        if kemik:
            km=mat('kemik','#e9dcc4','#fff6e4',.55,.4,ic=.05,camsi=True,alfa=.16);im=o.mal('ilik',et('ilk','#e0453a','#a01c24','#ffc09c',.6,.3,ic=.10,lek=1.,tb=.2))
            uz=lambda p,r,u=1.7:(_yolk(p,60),r*(1+u*np.exp(-(np.linspace(0,1,60)/.055)**2)+u*np.exp(-((1-np.linspace(0,1,60))/.055)**2)));B=[];I=[]
            for s in(1,-1):
                for a,b_,r in(((16,1,60),(23,1.6,38.6),1.05),((23.4,2.2,37),(28.2,-.6,16),.7),((24.4,.4,37),(29,-2.6,16),.62),((9.2,.4,6),(9.6,.2,-35),1.5),((9.8,.2,-38),(10.6,.6,-75),1.3)):
                    q=[(s*a[0],a[1],a[2]),(s*b_[0],b_[1],b_[2])];B.append(uz(q,r,.75));I.append((_yolk(q,60)[4:-4],np.full(52,r*.5)))
            for z in np.linspace(70,18,22):y=np.interp(z,[18,34,52,70],[5.4,6.,7.4,5.2]);B.append((_yolk([(-1.6,y,z),(1.6,y,z)],8),np.array([.8,1.05,1.1,1.1,1.1,1.1,1.05,.8])))
            for k in range(10):
                z0=62.5-k*2.55;w=[9.5,11.4,12.6,13.3,13.7,13.9,13.8,13.4,12.8,12.][k];
                for s in(1,-1):B.append((_yolk([(s*1.6,7.2,z0),(s*w*.75,7.4,z0-1.5),(s*w,.6,z0-4.4),(s*w*.72,-7.2,z0-7),(s*(1.8+k*.35),-8.6,z0-6.4+min(k,6)*.55)] if k<8 else [(s*1.6,7.2,z0),(s*w*.75,7.2,z0-1.5),(s*w,1.,z0-4.6)],40),.36*np.clip((1.03-np.linspace(0,1,40))/.08,.25,1)**.5))
            for s in(1,-1):B.append((_yolk([(s*2,5,18),(s*9,4.5,19),(s*12.4,.5,17),(s*10.6,-3,10),(s*5,-4,4.5),(s*1.,-5,6.)],40),np.linspace(1.5,.9,40)))
            o.kemik=Damarli('kemik',B,km,8);o.kemik.o.visible_shadow=False;o.ilik=Damarli('ilik',I,im,8)
        g=np.random.default_rng(12);i=g.choice(np.flatnonzero((b[:,1]<.45)&(b[:,2]>-.45)),90,False);o.kp=g_[i]*1.02+[0,.6,86.6];o.kf=g.random(90);o.kb,F=kure(1,2);o.kiv=ob(mesh('kiv',np.zeros((90*len(o.kb),3)),(F[None]+np.arange(90)[:,None,None]*len(o.kb)).reshape(-1,3),parla_mat('#ffe27a',2.4)));o.kiv.visible_shadow=False;o.kiv.hide_render=True
    def mal(o,ad,m):o.M[ad]=m;P=m.node_tree.nodes.get('P');o.ic[ad]=P.inputs['Emission Strength'].default_value;k=m.node_tree.nodes.get('KENAR');o.kn[ad]=(m,[l.from_node for l in m.node_tree.links if k and l.to_node==k and l.to_socket==k.inputs[1]]);return m
    def parla(o,ad,k):
        """0 normal, 1 parlak, eksi: söner"""
        P=o.M[ad].node_tree.nodes['P'];P.inputs['Emission Strength'].default_value=o.ic[ad]*(1+min(k,0)*.9)+(.95 if ad=='beyin' else .55)*max(k,0)
        for x in o.kn[ad][1]:
            if 'KG' not in x:x['KG']=x.inputs[1].default_value
            x.inputs[1].default_value=x['KG']*(1+1.6*max(k,0)+.6*min(k,0))
    def kivilcim(o,t,k):
        o.kiv.hide_render=bool(k<.02)
        if k>=.02:s=.6*k*np.clip(np.sin((t*1.7+o.kf*9)*2*math.pi*.5)-.45,0,1)*1.8;upd(o.kiv,(o.kp[:,None]+o.kb[None]*s[:,None,None]).reshape(-1,3))
    def tenren(o,k,renk=None):
        """beden kenar ışığı: k çarpan, renk '#..'"""
        n=o.ten.node_tree.nodes;n['KENAR'].inputs[1].links[0].from_node.inputs[1].default_value=o.tk*k
        if renk is not None:n['KENAR'].inputs[0].default_value=(*(linlin(renk) if isinstance(renk,str) else renk),1)
    def saydam(o,k):o.beden.hide_render=bool(k<.02);o.ten.node_tree.nodes['GEN'].inputs[1].default_value=k
    def kalp_at(o,ph):
        s,a=vur(ph);upd(o.O['kalp'][0],atis(o.hv,s,a));return s
    def nefes(o,q,ac=1.):
        """q 0..1 dolgunluk"""
        for m,v,y in o.O['akciger']:c=np.array([y*3.,.6,60.]);k=np.array([1+.055*q*ac,1+.07*q*ac,1+.085*q*ac]);upd(m,(v-c)*k+c)
    # ---- yollar ----
    def kan(o,a,b):
        """kanla gidiş yolu: a -> kalp -> b (organ adları)"""
        def kol_(ad):
            s=-1 if ad.endswith('2') or ad in('karin','akciger') else 1;ay=(lambda p:p if s>0 else _ayna(p));K=[(.9,-1.8,51)]
            if ad in('beyin','hipotalamus','hipofiz','yuz'):return K+o.at['boyun']+[YER['hipotalamus' if ad!='beyin' else 'beyin']]
            if ad=='paratiroid':return K+o.at['boyun'][:2]+[YER[ad]]
            if ad.startswith(('bobrek','adrenal')):s=-1 if ad.endswith('2') else 1;return K+o.at['aort'][:5]+[(s*3.,3.6,33.5 if ad[0]=='b' else 36.),tuple(np.array(YER[ad]))]
            if ad=='karaciger':return K+o.at['aort'][:4]+o.at['karaciger'][1:]+[(-6,-3,40)]
            if ad in('bagirsak','mide','karin'):return K+o.at['aort'][:5]+o.at['bagirsak'][1:]+([YER['karin']] if ad=='karin' else [])
            if ad=='akciger':return K+[(-1.5,-1.4,53.5),(-5,-1,54),(-8,-3,53)]
            if ad=='akciger2':return K+[(2.,-1.2,54),(5,-1,54.5),(8,-3,54)]
            if ad in('el','parmak','kol','omuz','el2','kol2','omuz2'):p=ay(o.at['kol']);n={'o':3,'k':6}.get(ad[0],8);return K+p[:n]
            if ad in('gogus','sirt'):return K+[(-2,-3,54),YER[ad]]
            p=ay(o.at['bacak']);n={'b':4,'i':4,'d':5,'k':6}.get(ad[0],8);return K+o.at['aort'][:5]+p[:n]
        if a=='kalp':return _yolk(kol_(b),160)
        if b=='kalp':return _yolk(kol_(a)[::-1],160)
        A_=_yolk(kol_(a)[::-1],160);B_=_yolk(kol_(b),160)
        if a.startswith(('adrenal','bobrek','karaciger','bagirsak')) and b.startswith(('bobrek','karaciger','bagirsak','bacak','adrenal','diz','kaval','ayak','ilik')) and a!=b:   # ortak gövdeden kısa yol
            i=np.argmin(np.abs(A_[:,2]-40)+(np.abs(A_[:,0])>3)*50);j=np.argmin(np.abs(B_[:,2]-40)+(np.abs(B_[:,0])>3)*50);A_,B_=A_[:max(i,8)],B_[min(j,150):]
        P=np.concatenate([A_,B_]);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,l[-1],160);return np.stack([np.interp(q,l,P[:,i]) for i in range(3)],1)
    def sinyal_yolu(o,ad,hedef='beyin'):
        """ad: yara yeri -> omurilik -> beyin"""
        s=-1 if ad.endswith('2') or ad in('gogus','karin','sirt') else 1;U=np.array(YER[ad],float);ay=(lambda p:p if s>0 else _ayna(p))
        if ad[:2] in('el','pa','ko','om'):P=_yolk(ay(o.kol),200)
        elif ad[:2] in('ba','di','ka','ay') and ad!='karin':P=_yolk(ay(o.bac),200)
        elif ad=='karotis':P=_yolk([(0,4.4,76),(1.4,3.4,75),(2.8,1.2,73.6),tuple(U)],200)
        else:P=_yolk([(0,5.8,U[2]+5),(s*7,7.4,U[2]+4),(s*12.6,3.4,U[2]+2),(s*12.4,-3.,U[2]+1),tuple(U*[1,.92,1])],200)
        i=int(np.argmin(np.linalg.norm(P-U,axis=1)));i=max(i,12);P=P[:i+1][::-1];om=_yolk(o.OM,200);j=int(np.argmin(np.abs(om[:,2]-P[-1,2])));B_=np.concatenate([U[None]*.35+P[:1]*.65,P,om[:j][::-1]] if 1 else 0);B_=np.concatenate([B_,[[0,2.,84],[0,0,86]]]);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(B_,axis=0),axis=1))];q=np.linspace(0,l[-1],160);return np.stack([np.interp(q,l,B_[:,k]) for k in range(3)],1)
class Yara:
    """yara yeri: nabız gibi atan halka ve ışık"""
    def __init__(o,yer,renk='#ff5a3c',r=1.7):
        o.p=np.array(YER[yer] if isinstance(yer,str) else yer,float);o.a=ob(mesh('yr',*kure(1,3),parla_mat(renk,3.4)),o.p);a=np.linspace(0,2*math.pi,60,endpoint=False);o.hm=parla_mat(renk,2.2);p=np.stack([np.cos(np.r_[a,0]),0*np.r_[a,0]-.2,np.sin(np.r_[a,0])],-1);v,f=tupler([p],[.06],8);o.h=[ob(mesh('hl',v,f,mat('hl',renk,'#ffffff',.5,.3,ic=1.6)),o.p) for _ in range(3)];o.r=r
        for x in o.h+[o.a]:x.visible_shadow=False
    def kare(o,t,k=1.):
        o.a.scale=(o.r*k*(1+.18*math.sin(t*9))+1e-3,)*3
        for i,x in enumerate(o.h):q=(t*.8+i/3)%1;x.scale=(o.r*(.9+3.*q)*k*(1-ss(.75,1,q))+1e-3,)*3;x.rotation_euler=(0,0,math.atan2(cam.location.x-o.p[0],-(cam.location.y-o.p[1])))
KAM={'tam':(338,-.18,.02,(0,0,2)),'govde':(172,-.20,.04,(0,0,45)),'ust':(112,-.22,.05,(0,0,60)),'beyin':(48,-.55,.10,(0,0,82)),'boyun':(44,-.3,.05,(0,-1,69)),'gogus':(74,-.24,.05,(0,0,51)),'kalp':(52,.10,.03,(1,-1,49)),'karin':(76,-.22,.06,(0,0,33)),'karaciger':(56,-.50,.02,(-3,0,40)),'bobrek':(58,math.pi+.42-2*math.pi,.05,(0,3,33)),'bobrek_on':(50,.55,.0,(4,0,33)),'bacak':(84,.35,.03,(9,0,-8)),'kol':(74,.40,.03,(25,0,26)),'el':(46,.5,.06,(29,-3,8))}
def govde_sahne(kam,T=None,yara=None,sinyal=None,akis=(),parla={},nabiz=(1.15,),nefes=(.25,),damar=None,ten=None,ince=None,capa={},gizle=(),yarak=None,ek=None,kemik=True,isikg=1.):
    """bütün organ sahneleri. Hepsi isteğe bağlı:
    kam     [(u, 'KAM adı' ya da (d,a,e,(x,y,z))), ...]  aralar yumuşak geçer
    yara    yer adı (YER) ;  yarak [(u,k),...] yara ışığının gücü
    sinyal  [(yer, u0, u1), ...]  yaradan beyne koşan ışık; u1'de beyne varır, sonra sürer.  yer 'beyin>adrenal' : beyinden organa
    akis    [(a, b, renk, u0, u1, n), ...]  kanla giden tanecikler (hormon, şeker, D vitamini...). a/b organ adı
    parla   {'kalp':[(u,k),...]}  k 1 parlak, 0 normal, -1 sönük
    nabiz   (f0,[f1,u0,u1]) saniyedeki atım ;  nefes aynı biçimde
    damar   {'ten_damar':[(u,k)],'atar':[(u,k)]} yarıçap çarpanı (.4 daralmış, 1.6 gevşemiş)
    ten     [(u,k,renk),...] beden kenar ışığı ;  capa {'ad':(x,y,z)} ek etiket çapası (YER'deki her ad zaten çapa)"""
    T=T or N/30;lens(34);fon(g=.75);isik(4.2,.62*isikg);G=Govde(kemik);Y=Yara(yara) if yara else None;SG=[]
    for y,a,b in(sinyal or ()):
        if '>' in y:
            h=y.split('>')[1];om=_yolk(G.OM,200);z=YER[h][2]+4;j=int(np.argmin(np.abs(om[:,2]-z)));p=np.concatenate([[[0,0,84.]],om[:max(j,3)],_yolk([om[j],(om[j]+np.array(YER[h]))/2+[0,1.2,1.],YER[h]],40)]);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];q=np.linspace(0,l[-1],160);p=np.stack([np.interp(q,l,p[:,k]) for k in range(3)],1)
        else:p=G.sinyal_yolu(y)
        SG.append((Akis([p],'#fff08a',60,.62,.55,2.6,5),p,a,b,ob(mesh('sb',*kure(1.9,3),parla_mat('#ffe04a',4.5)))))
    AK=[(Akis([G.kan(a,b)],r,n*2,.62,1.35,1.7,11+i),u0,u1) for i,(a,b,r,u0,u1,n) in enumerate(akis)]
    F1,F2=faz(*nabiz,T=T),faz(*nefes,T=T);kk=[(u,KAM[k] if isinstance(k,str) else k) for u,k in kam];ek_=ek(G) if ek else None
    for ad in gizle:
        for x in G.O.get(ad,()):(x[0] if isinstance(x,tuple) else x).hide_render=True
    def iz(L_,u,v0=0.):
        if not L_:return v0
        if u<=L_[0][0]:return L_[0][1]
        for (a,x,*_),(b,y,*_) in zip(L_[:-1],L_[1:]):
            if u<=b:return lerp(x,y,ss(a,b,u))
        return L_[-1][1]
    def kare(u,t):
        i=max([j for j,(a,_) in enumerate(kk) if a<=u] or [0]);
        if i+1<len(kk):(a,p),(b,q)=kk[i],kk[i+1];w=ss(a,b,u);d,e1,e2=[lerp(p[j],q[j],w) for j in range(3)];h=np.array(p[3],float)*(1-w)+np.array(q[3],float)*w
        else:d,e1,e2,h=kk[i][1]
        olc=min(1.25,max(.42,d/135));yk=ss(78,125,d)
        s=G.kalp_at(F1(u));G.nefes(.5-.5*math.cos(2*math.pi*F2(u)))
        for ad in G.M:
            if ad in parla:k=iz(parla[ad],u);G.parla(ad,k*(1+.25*math.sin(t*7)) if k>0 else k)
        G.ince.o.hide_render=bool(yk<.02);G.ince.daral(yk)
        G.kivilcim(t,min(1,max(0,iz(parla.get('beyin'),u))))
        for ad,L_ in(damar or {}).items():{'ten_damar':G.ince,'atar':G.atar,'topl':G.topl}[ad].daral(iz(L_,u,1.)*(yk if ad=='ten_damar' else 1))
        if ten:
            k=iz([(a,b) for a,b,_ in ten],u);c=np.array([iz([(a,linlin(r)[i]) for a,_,r in ten],u) for i in range(3)]);G.tenren(k,c)
        if Y:Y.kare(t,iz(yarak,u,1.) if yarak else ss(0,.06,u))
        for A_,p,a,b,b_ in SG:
            q=np.clip((u-a)/(b-a),0,1);A_.kare(t,1. if u>a else 0.,.75,bas=q,olc=olc);b_.location=Vector(p[int(q*159)]);b_.scale=((1+.15*math.sin(t*20))*olc if 0<q<1 else 1e-3,)*3
        for A_,a,b in AK:A_.kare(t,1. if u>=a else 0.,.42,bas=np.clip((u-a)/max(.02,b-a),0,1),olc=olc)
        kamera(d,e1+.10*math.sin(t*.35),e2,h)
        for ad,p in YER.items():anc(ad,p)
        for ad,p in capa.items():anc(ad,p)
        if ek_:ek_(u,t,G)
    return kare
