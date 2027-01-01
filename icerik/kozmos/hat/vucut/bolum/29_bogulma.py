import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
class Kume:
    """arada yaratılan nesneleri toplar; gor(k) hepsini açar/kapatır (iki dünyalı sahneler)"""
    def __init__(o):o.once=set(x.name for x in S.objects);o.L=[]
    def bitti(o):o.L=[x for x in S.objects if x.name not in o.once and x.type in('MESH','CURVE','LIGHT') and not x.hide_render];return o
    def gor(o,k):
        for x in o.L:x.hide_render=not k
def yuvar(ps,rs,Q):
    """Q (n,2) noktalarının, yarıçapı değişen kırık çizgiye işaretli uzaklığı (içeride eksi) ve o yerdeki yarıçap"""
    D=np.full(len(Q),99.);R=np.zeros(len(Q))
    for a,b,ra,rb in zip(ps[:-1],ps[1:],rs[:-1],rs[1:]):
        a=np.array(a,float);d=np.array(b,float)-a;t=np.clip((Q-a)@d/float(d@d),0,1);r=ra+(rb-ra)*t;e=np.linalg.norm(Q-a-t[:,None]*d,axis=1)-r;k=e<D;D=np.where(k,e,D);R=np.where(k,r,R)
    return D,R
def yum(p,r,n=9):q=_yolk([(x,0,z) for x,z in p],n*(len(p)-1)+1);return [(a[0],a[2]) for a in q],list(np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(r)),r))
YUZ=[(-4.9,17.5),(-6.4,15),(-7.3,12.6),(-7.5,11.2),(-8.6,9.4),(-10.1,7.9),(-9.7,7.1),(-8.5,6.8),(-8.7,6.2),(-9.2,5.5),(-8.75,4.95),(-8.95,4.3),(-8.4,3.5),(-8.0,2.9),(-8.5,1.9),(-8.2,.7),(-7.0,-.2),(-5.2,-.8),(-3.6,-1.7),(-3.2,-3.0),(-3.65,-4.4),(-3.3,-5.8),(-3.0,-8),(-3.1,-11),(-3.8,-15),(-5.2,-20.5),(7.6,-20.5),(6.9,-14),(6.5,-8),(6.6,-3),(7.3,1),(8.9,4.6),(10.1,9),(10.1,13),(8.8,17.5)]
LARYNX=lambda x,z:np.exp(-((x+1.2)/2.5)**4)*np.exp(-((z+4.3)/3.9)**4)
from skimage.measure import points_in_poly
class Bogaz:
    """baş-boyun yandan kesiti (cm): yüz -x, kamera -y. Kesit yüzü y=0, boşluklar içe oyuk.
    kare(t,kl,kap,yem): kl gırtlak yükselmesi 0..1, kap kapakçık eğilmesi 0..1, yem yemek borusunda açılan yerin z'si ya da None"""
    def __init__(o,h=.066):
        xs=np.arange(-11.2,11.2,h);zs=np.arange(-20.4,17.4,h);X,Z=np.meshgrid(xs,zs,indexing='ij');Q=np.c_[X.ravel(),Z.ravel()];x,z=Q.T;P=np.array(YUZ+[YUZ[0]],float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];CS=CubicSpline(l,P,bc_type='periodic')(np.linspace(0,l[-1],3000));sd,j=cKDTree(CS).query(Q);sd=np.where(points_in_poly(Q,CS),-sd,sd)
        oy=lambda d,r,D:np.where(d<0,D*(1-np.exp(-(-d)/(.30*np.maximum(r,.1)+.04)))*np.minimum(1,r/.35),0)
        N=[];ag=[('bur',[(-9.2,7.7),(-7.6,8.0),(-5,8.9),(-1.4,9.1),(1.2,8.0),(1.9,6.6)],[.3,.5,1.05,.95,.8,.75],2.2),('yut',[(1.9,6.6),(2.0,4.6),(1.9,2.),(1.6,-.3),(1.3,-2.2),(1.5,-3.1)],[.75,.62,.66,.75,.62,.35],2.6),('agz',[(-8.9,4.95),(-7.4,5.15),(-5,6.15),(-2.,6.0),(.2,4.9),(1.8,3.2)],[.12,.22,.30,.32,.42,.6],2.3),('val',[(1.1,1.0),(.45,-.1),(.15,-.95)],[.45,.36,.20],2.2),('hava',[(1.0,-1.0),(.1,-2.5),(-.55,-4.0),(-.8,-5.1),(-.85,-6.3),(-.8,-20)],[.55,.78,.72,.52,.78,.80],2.5)]
        d0=np.full(len(Q),99.);y0=np.zeros(len(Q));o.C={}
        for ad,p,r,D in ag:p,r=yum(p,r);d,R=yuvar(p,r,Q);y0=np.maximum(y0,oy(d,R,D));d0=np.minimum(d0,d);o.C[ad]=d
        ep,er=yum([(1.5,-2.6),(1.75,-5),(1.75,-20)],[.18,.15,.15]);d,R=yuvar(ep,er,Q);o.C['yem']=d;ye=oy(d,R+.18,1.2);y0=np.maximum(y0,ye);d0=np.minimum(d0,d);d2,_=yuvar(ep,[.80]*len(ep),Q);o.ya=np.maximum(0,oy(d2,np.full(len(Q),.8),2.4)*(x>.95)-0);o.yk=ss_(z,-2.2,-3.6)
        # renkler
        c=np.tile(C('#b84650'),(len(Q),1));bo=lambda m,r:c.__setitem__(slice(None),c*(1-np.asarray(m,float)[:,None])+C(r)*np.asarray(m,float)[:,None]);yr=lambda d,w=.07:1-ss_(d,-w,w)
        lif=np.sin(x*3.4+z*1.1+1.2*np.sin(z*.8));bo(.28*(lif>.3),'#8c2836')
        dil=-_sm(-np.hypot((x+4.2)/3.9,(z-3.2)/2.75)+1,-(0*x-9),.1);dl=np.hypot((x+4.0)/4.1,(z-3.1)/2.85)-1;bo(yr(dl,.05),'#cc4a50');fan=np.sin(np.arctan2(z-.2,x+6.2)*34);bo(yr(dl,.05)*.38*(fan>.15),'#96283a')
        bey=np.minimum(np.hypot((x-1.6)/8.0,(z-15.2)/5.2)-1,9);gy=gur(np.c_[Q*1.,0*x],.55);r_=np.exp(-np.abs(gy/.10)**1.3);kaf=np.hypot((x-1.6)/8.7,(z-15.2)/5.95)-1;bo(yr(kaf,.03),'#ecdcc0');bo(yr(bey,.02),'#f2b2a8');bo(yr(bey,.02)*.85*r_,'#8a2434')
        byc=np.hypot((x-5.6)/2.9,(z-8.0)/2.2)-1;bo(yr(byc,.05),'#e6a096');bo(yr(byc,.05)*.6*(np.sin(np.hypot(x-3.4,(z-8)*1.1)*9)>.2),'#a03848')
        bp,br=yum([(3.2,11.),(3.5,7.5),(4.6,3.5),(5.0,-3),(4.9,-20)],[1.35,1.2,.62,.50,.48]);d,_=yuvar(bp,br,Q);bo(yr(d),'#f6d79a');o.om=bp
        om=np.zeros(len(Q))
        for i in range(12):zc=3.0-2.05*i;xc=3.55-.05*abs(i-4)+(.25 if i<2 else 0);d=(np.abs((x-xc)/.92)**4+np.abs((z-zc)/.80)**4)**.25-1;bo(yr(d,.05),'#ead8b8');om=np.maximum(om,yr(d,.12));dk=np.hypot((x-5.95+.1*i*.3)/.7,(z-zc+.35)/.5)-1;bo(yr(dk,.07),'#ead8b8');om=np.maximum(om,yr(dk,.12))
        for p,r,rn in(([(-7.6,6.75),(-5.,7.35),(-2.4,7.45)],[.30,.30,.16],'#ead8b8'),([(-7.3,2.9),(-7.2,1.0)],[.62,.78],'#ead8b8'),([(-8.0,6.5),(-7.95,5.35)],[.30,.22],'#fffaf0'),([(-7.75,3.5),(-7.85,4.75)],[.28,.20],'#fffaf0'),([(-2.5,-.35),(-1.9,-.15)],[.36,.30],'#ead8b8'),([(-2.45,-2.5),(-2.75,-4.2),(-2.35,-5.7)],[.20,.27,.20],'#cfe0e6'),([(-2.15,-6.5),(-2.1,-7.0)],[.24,.24],'#cfe0e6'),([(.45,-5.5),(.5,-7.0)],[.30,.34],'#cfe0e6')):
            p,r=yum(p,r);d,_=yuvar(p,r,Q);bo(yr(d),rn);om=np.maximum(om,yr(d,.12))
        for zc in np.arange(-8.1,-20,-1.05):d=np.hypot((x+1.98)/.24,(z-zc)/.36)-1;bo(yr(d,.1),'#cfe0e6');om=np.maximum(om,yr(d,.15))
        bo(ss_(sd,-1.0,-.7)*(1-.0),'#eeb860');bo(ss_(sd,-.42,-.30),'#e8a888');o.dudak=np.exp(-((x+8.9)/.9)**2-((z-4.95)/1.15)**2)*ss_(sd,-.6,-.35);bo(o.dudak,'#d85a5e')
        ic=1-ss_(d0,.02,.30);bo(ic,'#f0a09a');dr=np.clip(y0/2.4,0,1);c=c*(1-dr[:,None])+C('#7c1830')*dr[:,None]
        hz=(o.C['hava']<0)&(z<-6.6);c[hz]*=(1+.28*np.sin((z[hz])*2*math.pi/1.05))[:,None]
        y=y0-.10*om-.18*yr(dl,.10)+gur(np.c_[Q,0*x],1.5,.06);k=(sd>0)&(d0>-.02);c=np.where(k[:,None],C('#e8a888'),c);P2=Q.copy();P2[k]=CS[j[k]];y=np.where(k,np.minimum(7,sd*16),y);kk=(sd>0)&~k;y[kk]=np.maximum(y[kk],sd[kk]*6)
        F=izgara(len(xs),len(zs))[:,::-1].copy();F=F[(sd[F].max(1)<.55)];o.v0=np.c_[P2[:,0],y,P2[:,1]];o.c0=np.clip(c,0,1);o.sd=sd;o.m=vet('#ffd8cc',.30,.27,.10,.12,1.4,1.);o.o=ob(mesh('kst',o.v0,F,o.m,col=o.c0));o.wl=LARYNX(x,z)*ss_(sd,-.55,-1.9)
        # kapakçık: yaprak biçimli, bükülür
        o.ns,o.na=34,22;o.kp=ob(mesh('kap',np.zeros((o.ns*o.na,3)),izgara(o.ns,o.na,True),et('kap','#ffb0a0','#ee8078','#fff0e6',.7,.24,ic=.14,lek=.7,tb=.1,to=2.)));o.kare(0,0,0)
    def kaldir(o,p,kl):p=np.array(p,float);p[2]+=1.55*kl*float(LARYNX(p[0],p[2]));return p
    def kare(o,t,kl=0.,kap=None,yem=None,morar=0.,sars=0.):
        kap=kl if kap is None else kap;v=o.v0.copy()
        if yem is not None:v[:,1]=np.maximum(v[:,1],o.ya*np.exp(-((v[:,2]-yem)/1.25)**4)*o.yk*(o.sd<-.5))
        v[:,2]+=1.55*kl*o.wl;v[:,0]+=sars*o.wl;upd(o.o,v)
        if morar>0 or getattr(o,'_mr',0)>0:
            o._mr=morar;d=ss_(o.sd,-.5,-.3);q=morar*np.clip(d*.55+o.dudak*.8,0,1)[:,None];renk_yaz(o.o,o.c0*(1-q)+C('#5a62b0')*q)
        s=np.linspace(0,1,o.ns);th=.30+.25*s-(-2.35*kap*ss_(s,.05,.55));th=.18+.35*s+2.0*kap*np.clip(s*1.5,0,1);L_=2.75;ds=L_/(o.ns-1);px=-.12+np.cumsum(np.sin(th))*ds;pz=-1.45+1.45*kl+np.cumsum(np.cos(th))*ds;w=1.25*np.sin(np.clip(s*.86+.10,0,1)*math.pi)**.6*(1-s**9)+.02;k=.20*(1-.35*s)*(1-s**12)+.01;a=np.linspace(0,2*math.pi,o.na,endpoint=False);ca,sa=np.cos(a),np.sin(a);nx,nz=np.cos(th),-np.sin(th);V_=np.stack([px[:,None]+nx[:,None]*k[:,None]*sa,.95+w[:,None]*ca,pz[:,None]+nz[:,None]*k[:,None]*sa],-1);upd(o.kp,V_.reshape(-1,3));o.uc=np.array([px[-6],.1,pz[-6]])
def lokma_(r=.8,tohum=1):
    """çiğnenmiş et lokması"""
    v,f=kure(1,5);v=v*(1+gur(v+tohum*5,1.2,.34)+gur(v+tohum,3.2,.12)+gur(v,8,.03))[:,None]*[1.08,.9,.92]*r;return ob(mesh('lok',v,f,et('lok','#a8602e','#5e2c12','#ffd8a0',.55,.35,ic=.10,lek=1.6/r,tb=.5,to=3./r)))
YOL_Y=[(-5.6,.2,6.5),(-3.4,.2,6.9),(-.8,.2,6.3),(1.5,.5,4.3),(1.9,.6,1.8),(1.6,.6,-.6),(1.7,.6,-3.),(1.75,.6,-6),(1.75,.6,-20)]
YOL_H=[(-5.6,.2,6.5),(-3.4,.2,6.9),(-.8,.2,6.3),(1.5,.5,4.3),(1.8,.6,1.8),(1.3,.6,-.3),(.35,.6,-2.1),(-.45,.55,-3.75)]
NEF=[(-11.5,.6,7.2),(-9.2,.6,7.7),(-7.4,.7,8.1),(-4.6,.8,9.0),(-1.3,.8,9.0),(1.3,.8,7.8),(1.9,.8,5.2),(1.85,.8,2.),(1.35,.8,-.6),(.2,.8,-2.4),(-.55,.8,-4.1),(-.82,.8,-6),(-.8,.8,-19.5)]
class Hava:
    """soluk tanecikleri: kare(faz,guc,z0,z1): faz yol üstündeki ilerleme, guc görünürlük"""
    def __init__(o,n=150,yol_=NEF,renk='#8fdcff',r=.15,g=1.9,sac=.38):
        gg=np.random.default_rng(3);o.n=n;o.p=_yolk(yol_,300);o.f=gg.random(n);e=gg.normal(0,1,(n,3));o.e=e/np.linalg.norm(e,axis=1)[:,None]*gg.random((n,1))**.5*[sac,.5,sac];o.r=r*gg.uniform(.6,1.25,n);o.T=Toplu(n,parla_mat(renk,g),2)
    def kare(o,faz_,guc=1.,a=0.,b=1.,tit=0.):
        q=(o.f+faz_)%1;P=o.p[(q*299).astype(int)]+o.e;k=np.clip((q-a)*18,0,1)*np.clip((b-q)*18,0,1)*np.minimum(1,np.minimum(q,1-q)*14);o.T.kare(P+tit,o.r*k*guc+1e-4);return q
def duz(L_,u):return float(np.interp(u,[a for a,_ in L_],[b for _,b in L_]))
def isik_b():alan((-14,-26,16),(0,0,0),6200,9,(1,.95,.9));alan((18,-16,-14),(0,0,-4),2100,9,(1,.62,.56));alan((-16,-12,-16),(0,0,-4),1500,8,(.6,.66,1));alan((4,16,26),(0,0,4),5200,9,(1,.75,.65))
def v1():
    """yandan kesit: nefes akar, yutkununca durur; ikinci lokma yanlış boruya kayar"""
    lens(34);fon();isik_b();B=Bogaz();H=Hava();L1,L2=lokma_(.72,1),lokma_(.78,2);Y1,Y2=_yolk(YOL_Y,300),_yolk(YOL_H,300);X=Halka(3,'#ff4a2a',.022,2.)
    def kare(u,t):
        q=duz([(0,.0),(.10,.06),(.20,.26),(.30,.52),(.46,1)],u);p=Y1[int(q*299)];kl=ss(.15,.23,u)*(1-ss(.33,.42,u));f=duz([(0,0),(.16,.20),(.20,.215),(.36,.215),(.62,.52),(.74,.60),(1,.60)],u);w=duz([(.48,0),(.60,.08),(.72,.46),(.84,1)],u);p2=Y2[int(w*299)]
        B.kare(t,kl,None,p[2] if p[2]<-1.5 else None,sars=.10*math.sin(t*30)*(u>.84));H.kare(f,1.-.0*u);koy(L1,p,1.*(u<.47)*min(1,.6+u*8)+1e-3,(0,q*9,0));koy(L2,p2,ss(.44,.50,u)+1e-3,(0,w*6,0));X.kare(p2+[0,-1.2,0],(t*1.1)%1.35,2.6,k=float(u>.83))
        d=lerp(lerp(54,46,ss(0,.4,u)),27,ss(.52,.86,u));k=ss(.50,.84,u);kamera(d,lerp(.16,-.10,u),.03,(lerp(-.6,-.3,k),0,lerp(-.6,-2.6,k)));anc('hav',(-.8,0,-7.8));anc('lok',p2+[0,-.5,0]);anc('nef',(-4.5,0,8.9))
    return kare
def v2():
    """iki yol; gırtlak yükselir, kapakçık hava yolunu örter, lokma arkadan geçer"""
    lens(34);fon();isik_b();B=Bogaz();H=Hava(170);L1=lokma_(.72,1);Y1=_yolk(YOL_Y,300);YI=Tel([[tuple(a) for a in Y1[190:290:20]]],.10,50,8,'#ffb060',g=1.2)
    YI.o.hide_render=True
    def kare(u,t):
        q=duz([(0,.16),(.50,.20),(.62,.44),(.72,.56),(.90,.95),(1,1)],u);p=Y1[int(q*299)];kl=ss(.52,.62,u)*(1-ss(.86,.96,u));f=duz([(0,0),(.50,.62),(.56,.64),(.90,.64),(1,.72)],u);B.kare(t,kl,None,p[2] if p[2]<-1.5 else None);H.kare(f);koy(L1,p,1.,(0,q*9,0))
        kamera(lerp(lerp(38,33,ss(0,.3,u)),25,ss(.44,.62,u)),lerp(-.18,.14,u),.02,(lerp(-.2,.1,u),0,lerp(-4.2,-1.3,ss(.40,.62,u))));anc('hav',(-.8,0,-9.5));anc('yem',(1.75,0,-7.0));anc('kap',B.uc)
    return kare
class GirtUst:
    """gırtlağa yukarıdan bakış: iki ses teli. kare(a): a açıklık 0 kapalı..1 açık. Kamera -y'de, ön taraf yukarıda"""
    def __init__(o):
        o.nq,o.nz=170,300;q=np.linspace(0,1,o.nq)**1.15;z=np.linspace(-13,13,o.nz);o.Q,o.Z=np.meshgrid(q,z,indexing='ij');Q,Z=o.Q,o.Z;r=Q*12.;g=gur(np.c_[(Q*12).ravel(),Z.ravel(),0*Z.ravel()],.7).reshape(Q.shape);tel_=(1-ss_(r,1.15,1.5))*ss_(r,0,.1);yal=np.exp(-((r-2.9)/.8)**2);gr=np.exp(-((r-1.75)/.30)**2);R=np.hypot(r,Z*.86);duv=ss_(np.hypot(r,Z*.78+.3),3.6,6.4)
        o.y=3.0-.55*np.exp(-((r-.7)/.5)**2)+1.0*gr-1.3*yal*(1-duv)-5.5*duv+.12*g+4.6*(1-ss_(r,0,.34))**1.5;k=lambda m:np.clip(m,0,1)[...,None];c=np.tile(C('#e0686a'),Q.shape+(1,));c=c*(1-k(yal*.8))+C('#f2908a')*k(yal*.8);c=c*(1-k(gr))+C('#7a1c30')*k(gr);c=c*(1-k(tel_))+C('#fff2e4')*k(tel_);c=c*(1-k(duv))+(C('#f0948c')*(1-k(.5+g*2)*.35))*k(duv);c=c*(1-k(1-ss_(r,0,.14))*.55);o.O=[]
        for s in(-1,1):f=izgara(o.nq,o.nz);o.O.append((s,ob(mesh('gu',np.zeros((Q.size,3)),f if s<0 else f[:,::-1].copy(),vet('#ffd8cc',.35,.16,.10,.10,1.3,1.),col=c.reshape(-1,3)))))
        v=[];rr=3.6;yy=np.linspace(5.2,40,150);a=np.linspace(0,2*math.pi,80,endpoint=False);R_=rr*(1+.06*np.sin(yy*2.6));v=np.stack([np.outer(R_,np.cos(a)),np.repeat(yy[:,None],80,1),np.outer(R_,np.sin(a))-.3],-1);o.tr=ob(mesh('trk',v.reshape(-1,3),izgara(150,80,True),et('trk','#d8747a','#8c2c40','#ffd8d0',.5,.3,ic=.10,lek=.5,tb=.2)));s=np.linspace(-1,1,40);w=_yolk([(-4.6,-2.6,5.4),(-3.,-4.2,8.1),(0,-5.0,9.0),(3.,-4.2,8.1),(4.6,-2.6,5.4)],60);tek(w,.95+.35*np.sin(np.linspace(0,math.pi,60)),'kpk',et('kap','#ffb0a0','#ee8078','#fff0e6',.6,.2,ic=.12,lek=.6,tb=.1),20);o.kare(1.)
    def kare(o,a,t=0.,itme=0.):
        V=a*2.5*np.clip((4.9-o.Z)/9.4,0,1)**.85*(1-ss_(-o.Z,4.6,6.2))+itme*np.exp(-((o.Z+.6)/2.2)**2)
        for s,x in o.O:upd(x,np.stack([s*(V+o.Q*(12.-V)+.008),o.y,o.Z],-1).reshape(-1,3))
def v8():
    """yukarıdan: ses telleri kapanır; gecikince lokma araya sıkışır"""
    lens(34);fon();alan((-9,-26,14),(0,2,0),4300,8,(1,.95,.9));alan((14,-18,-10),(0,2,0),1800,8,(1,.65,.6));alan((0,-20,-18),(0,3,0),1300,6,(.7,.75,1));alan((0,26,0),(0,0,0),900,5,(1,.5,.4));G=GirtUst();L_=lokma_(1.75,3);H=Hava(90,[(0,30,-.5),(0,12,-.5),(0,4,-.6),(.3,-4,-.4),(.5,-14,1.5)],r=.34,sac=1.2);X=Halka(3,'#ff4a2a',.018,2.)
    def kare(u,t):
        k1=ss(.16,.27,u)*(1-ss(.48,.58,u));g=ss(.64,.72,u);a=lerp(1-k1,.34,g);a=a+.03*math.sin(t*3)*(k1<.5)+.05*math.sin(t*34)*g;G.kare(a,t,.55*g);H.kare(t*.55,(1-ss(.14,.22,u))+ss(.50,.56,u)*(1-ss(.60,.66,u)),.0,.95);w=ss(.53,.69,u);koy(L_,(lerp(3.5,0,w),lerp(-22,1.5,w**1.3),lerp(8,-.7,w)),(u>.52)+1e-3,(u*9*(1-g)+3,1,u*5*(1-g)));X.kare((0,-1.6,-.7),(t*1.1)%1.35,5.,k=float(u>.72))
        kamera(lerp(lerp(44,36,ss(0,.30,u)),40,ss(.45,.60,u))-6*ss(.72,1,u),lerp(-.14,.16,u),lerp(.10,-.06,u),(0,1,lerp(1.2,.2,u)));anc('tel',(-1.1-a*1.2,1.5,-1.6));anc('lok',(.9,0,-.7))
    return kare
# ---------- bedende: lokma soluk borusunda, diyafram, hava ----------
SOL=[(0,-2.2,66.5),(0,-2.4,70),(0,-2.0,74),(0,-3.4,76.2),(0,-8.6,77.2),(0,-13,77.6),(0,-34,74)]
class Diy:
    """iki kubbeli diyafram; kare(k): k yükselme 0..1, eksi iner"""
    def __init__(o):
        n,a=46,110;r=np.linspace(0,1,n);b=np.linspace(0,2*math.pi,a,endpoint=False);R,A=np.meshgrid(r,b,indexing='ij');o.R=R.ravel();o.A=A.ravel();x=o.R*np.cos(o.A);y=o.R*np.sin(o.A);o.x,o.y=x*12.6,y*8.6+.3;o.k=np.clip(1-o.R**2.6,0,1)*(1-.28*np.exp(-(x/.20)**2));st=np.sin(o.A*46)>.1;c=np.tile(C('#d84a4a'),(len(o.R),1));c[st]=C('#a82832');m_=ss_(o.R,.50,.36)[:,None];c=c*(1-m_)+C('#f6d8c8')*m_;o.o=ob(mesh('diy',np.zeros((n*a,3)),izgara(n,a,True),vet('#ffb0a0',.6,.26,.16,.1,1.4,1.,camsi=True,alfa=.62),col=c));o.o.visible_shadow=False;o.kare(0)
    def kare(o,k):upd(o.o,np.c_[o.x,o.y,37.6+(7.6+4.6*k)*o.k])
class SoluKol:
    """akciğerden ağza üflenen hava; kare(bas 0..1, guc)"""
    def __init__(o,n=170,renk='#9fe4ff'):
        g=np.random.default_rng(5);o.Y=[_yolk([(s*7,-4,47),(s*6,-4,53),(s*3,-2,57),(0,-2.6,60),(0,-2.6,66),(0,-2.2,73),(0,-3.6,76.2),(0,-9,77.3),(0,-22,78),(0,-40,80)],240) for s in(-1,1)];o.n=n;o.i=np.arange(n)%2;o.f=g.random(n);e=g.normal(0,1,(n,3));o.e=e/np.linalg.norm(e,axis=1)[:,None];o.r=g.uniform(.28,.55,n);o.T=Toplu(n,parla_mat(renk,1.9),2)
    def kare(o,q,guc=1.,ust=1.):
        """q (n,) ya da sayı: ilerleme eklenir, 1'i geçen başa döner; ust: gidebildiği en uzak oran"""
        w=(o.f*.9+q)%1;P=np.where((o.i==0)[:,None],o.Y[0][(w*239).astype(int)],o.Y[1][(w*239).astype(int)]);gen=(.5+2.6*(1-ss_(w,.10,.34))+3.*ss_(w,.78,1.))[:,None];o.T.kare(P+o.e*gen,o.r*guc*np.clip((ust-w)*14,0,1)*np.minimum(1,np.minimum(w,1-w)*12)+1e-4)
def eller(a=1.,n=2):
    """kapalı (1) ya da açık (0) saydam eller; boş nesneye bağlı"""
    R=[]
    for i in range(n):
        once=set(x.name for x in S.objects);e=El(h=.34,tel=False,ten=.75);e.kare(a,.5*a,0.);e.m.node_tree.nodes['CAM'].inputs[3].default_value=.34;E=bos('el')
        for x in S.objects:
            if x.name not in once and x is not E and x.parent is None:x.parent=E
        R.append(E)
    return R
def mat3(x,y,z):return Matrix(np.array([x,y,z],float).T.tolist()).to_euler()
def vurus_(us,u,g=.030,d=.075):
    """verilen anlarda 1'e sıçrayıp sönen zarf"""
    return max([0.]+[ss(a-g,a,u)*(1-ss(a,a+d,u)) for a in us])
def sert(G,k):G.nefes(-1.3*k)
def v3():
    """gırtlak sinirleri alarm verir; sonra karın ve göğüs sıkışır, öksürük lokmayı zıplatır"""
    K1=Kume();lens(34);fon();isik_b();B=Bogaz();L1=lokma_(.78,2);H=Hava(90);p0=np.array(YOL_H[-1]);SN=Tel([[(-1.5,-.25,-3.1+.9*i),(-.3,-.5,-2.6+.9*i*.6),(1.6,-.55,-1.6),(3.4,-.5,.6),(4.5,-.5,3.6),(3.7,-.45,7.4)] for i in range(-2,3)]+[[(.1,-.25,-4.2+.5*i),(1.2,-.5,-3.2),(2.2,-.55,-1.1),(3.5,-.5,.9),(4.5,-.5,3.8),(3.6,-.45,7.6)] for i in range(2)],.11,60,8,'#ffdf80',g=2.);HK=Halka(3,'#ffd24a',.02,2.);K1.bitti();L1_=[x for x in K1.L if x.type=='LIGHT'];K2=Kume();ZM=(.42,.60,.78)
    def ek(G):
        D=Diy();HV=SoluKol();Lk=lokma_(1.25,2)
        def fn(u,t,_):
            k=vurus_(ZM,u,.035,.10);sert(G,1.1*k);D.kare(-.35*ss(.30,.38,u)*(1-ss(.38,.42,u))+1.*k);q=sum(ss(a-.02,a+.14,u) for a in ZM);HV.kare(q*.42,1.,.60);z=sum(ss(a-.01,a+.03,u)*(1-ss(a+.04,a+.15,u)) for a in ZM);koy(Lk,(.15*math.sin(t*40)*k,-2.6,66.6+2.6*z),1.,(t*.5*z,0,z));anc('dy',(-7.5,-6.5,43.5));anc('lk',(0,-3,67))
        return fn
    F=govde_sahne([(0,(104,-.34,.02,(0,0,56))),(.34,(104,-.34,.02,(0,0,56))),(1,(78,.20,.03,(0,0,58)))],gizle=('mide','bagirsak'),nabiz=(1.8,),nefes=(.01,),ek=ek);K2.bitti()
    def kare(u,t):
        b=u<.315;K1.gor(b);K2.gor(not b)
        if b:
            q=u/.315;B.kare(t,.12*max(0,math.sin(t*9)),sars=.07*math.sin(t*33));koy(L1,p0+[.06*math.sin(t*33),0,0],1.);H.kare(.02*math.sin(t*3),.8,.0,.58);SN.kare(lambda w,i:np.clip(np.exp(-((w-((q*2.6+i*.07)%1.3))/.16)**2)*1.1+.18,0,1));HK.kare(p0+[0,-1.3,0],(t*1.2)%1.35,2.4,k=1.)
            kamera(lerp(24,38,ss(.25,1,q)),lerp(-.16,.06,q),.02,(lerp(.1,1.4,q),0,lerp(-2.8,.6,ss(.2,1,q))));anc('sn',(1.9,-.5,-1.4))
        else:F(u,t);anc('sn',(0,0,0))
    return kare
def v4():
    """dar aralıktan hava sızar: öksürür; yol tamamen kapanınca ses ve hava durur"""
    lens(34);fon();isik_b();B=Bogaz();L1=lokma_(.66,2);H=Hava(170);p0=np.array(YOL_H[-1]);HL=Halka(5,'#aee6ff',.012,2.);X=Halka(3,'#ff4a2a',.022,2.)
    def kare(u,t):
        k=ss(.46,.54,u);ok=vurus_((.10,.20,.30,.40),u,.03,.07);B.kare(t,.10*ok,sars=.10*math.sin(t*34)*(ok+.5*k*(u<.9)),morar=.85*ss(.60,.98,u));koy(L1,p0+[lerp(-.20,-.05,k),0,lerp(.25,0,k)+.35*ok],lerp(1.,1.24,k),(.2*ok,.3*math.sin(t*9)*(1-k),0));f=-duz([(0,0),(.46,1.05),(.56,1.10),(1,1.12)],u);H.kare(f,1-.75*ss(.56,.80,u));HL.kare((-10.2,-.2,5.0),(t*1.6)%1.5,6.5,k=1-ss(.44,.50,u));X.kare(p0+[0,-1.3,0],(t*1.1)%1.35,2.8,k=k)
        w=ss(.52,.92,u);d=lerp(lerp(40,31,ss(0,.40,u)),48,w);kamera(d,lerp(.14,-.14,u),.03,(lerp(-3.4,-1.6,ss(.3,.5,u))-1.0*w,0,lerp(lerp(.6,-1.6,ss(.25,.5,u)),1.2,w)));anc('har',(.15,0,-4.0));anc('tik',p0+[0,-.4,0]);anc('oks',(-9.,0,5.))
    return kare
def tikac(G):
    L_=lokma_(1.15,2);p=np.array([0,-2.6,67.]);return lambda u,t,_:koy(L_,p,1.)
def v11():
    """oksijen düşer, boyundaki algılayıcı beyne haber verir; beyin göğse emir yollar, hava girmez"""
    def ek(G):
        T_=tikac(G);g=np.random.default_rng(4);AL=al_mesh(.95);yl=_yolk([(1.,-1.4,54),(3.2,-1.2,63),(3.7,-2.2,72),(3.5,-1.6,80)],200);f=g.random(26);e=g.normal(0,.35,(26,3));K_=mat('mor','#6a2a78','#c8a0ff',.8,.3,ic=.14);A_=[ob(AL) for _ in range(26)];al2=AL.copy();al2.materials.clear();al2.materials.append(K_);HK=Halka(4,'#ffe27a',.016,2.);AG=[isikli(1.,'#ffd24a',1.2) for _ in(0,1)]
        def fn(u,t,_):
            T_(u,t,_);mr=ss(.10,.30,u)
            for i,o in enumerate(A_):q=(f[i]+t*.22)%1;koy(o,yl[int(q*199)]+e[i]+[0,-1.1,0],.75*min(1,min(q,1-q)*9)*(1-ss(.50,.60,u))+1e-3,(t+i,i,t*1.3));o.data=al2 if f[i]<mr*1.1 else AL
            k=ss(.20,.28,u)*(1-ss(.50,.58,u))
            for s,o in zip((1,-1),AG):koy(o,(s*3.5,-2.2,72.4),1.3*k*(1+.25*math.sin(t*12))+1e-3)
            HK.kare((3.5,-3.4,72.4),(t*1.1)%1.4,4.2,k=float(.22<u<.52));G.nefes(.25*abs(math.sin(t*7))*ss(.70,.76,u))
        return fn
    return govde_sahne([(0,(52,-.30,.04,(1.5,0,68))),(.24,(38,.24,.03,(1.8,0,73))),(.48,(50,.10,.06,(0,0,80))),(.66,(88,-.16,.04,(0,0,68))),(1,(82,-.02,.04,(0,0,60)))],sinyal=[('karotis',.30,.48),('beyin>akciger',.60,.76)],parla={'beyin':[(.44,0),(.52,.7),(1,.5)],'akciger':[(0,-.25),(.72,-.3),(.80,.5),(1,.3)]},nabiz=(1.6,2.0,.3,.8),nefes=(.01,),ten=[(0,1.,'#ffb59a'),(1,1.,'#a8b8e8')],capa={'alg':(3.5,-3.2,72.4)},ek=ek)
def v12():
    """böbrek üstünden adrenalin, kalp hızlanır; kan böbrek ve bağırsaktan beyne kayar"""
    return govde_sahne([(0,(60,-.12,.03,(0,0,40))),(.24,(66,.10,.03,(0,0,46))),(.46,(58,-.10,.03,(1,0,49))),(.60,(96,-.20,.04,(0,0,34))),(1,(150,.06,.04,(0,0,56)))],sinyal=[('beyin>adrenal',-.02,.08)],akis=[('adrenal','kalp','#ffb020',.10,.26,80),('bobrek','kalp','#ff4a3a',.50,.66,60),('bagirsak','kalp','#ff4a3a',.50,.66,60),('kalp','beyin','#ff4a3a',.62,.80,130)],parla={'adrenal':[(.03,0),(.10,1.3),(.5,.6)],'kalp':[(.20,0),(.28,1.1),(1,.7)],'bobrek':[(.50,0),(.66,-.75)],'bagirsak':[(.50,0),(.66,-.75)],'mide':[(.50,0),(.66,-.6)],'beyin':[(.70,0),(.86,.6)]},nabiz=(1.3,2.6,.18,.30),nefes=(.01,),ten=[(0,1.,'#ffb59a'),(.5,1.,'#b8b8e8'),(1,1.,'#a8b8e8')],capa={'adr':(5.,-1.5,45),'bgs':(-5.5,-6,20),'bob':(7.,-1.,31)},ek=tikac)
def v13():
    """dakikalar geçer: beyin söner, kalp yavaşlar"""
    return govde_sahne([(0,(46,-.34,.06,(0,0,81))),(.44,(38,.16,.08,(0,0,84))),(.62,(58,.10,.03,(1,-1,52))),(1,(46,-.10,.03,(1,-1,49)))],parla={'beyin':[(0,.45),(.16,.10),(.46,-.85),(1,-.9)],'kalp':[(.5,.15),(1,-.75)],'akciger':[(0,-.35),(1,-.5)]},nabiz=(2.2,.45,.35,.92),nefes=(.01,),ten=[(0,1.,'#a8b8e8'),(1,.8,'#7f8cd0')],ek=tikac)
def v5():
    """öne eğil: sırta beş sert vuruş, göğüste basınç dalgası"""
    VU=(.34,.45,.56,.67,.78)
    def ek(G):
        L_=lokma_(1.15,2);A_,=eller(0.,1);HK=Halka(4,'#ffe0a0',.014,1.9);HV=SoluKol();th=.92;R=mat3((1,0,0),(0,math.cos(th),math.sin(th)),(0,-math.sin(th),math.cos(th)))
        def fn(u,t,_):
            k=vurus_(VU,u,.035,.08);ge=max([ss(a-.085,a-.045,u)*(1-ss(a-.045,a,u)) for a in VU]);y=lerp(30,15.2,ss(.10,.26,u))+9*ge+1.5*(1-k);koy(A_,(0,y,49.5+.45*(y-15)),1.,R);sert(G,.75*k);n=sum(ss(a,a+.05,u) for a in VU);koy(L_,(.12*math.sin(t*44)*k,-2.6,66.6+.42*n+1.0*k),1.,(n*.5,0,0));a0=max([a for a in VU if a<=u] or [-9]);q=(u-a0)*9;HK.kare((0,9.5,51),min(q,1.6),22.,(0,0,0),k=float(u>VU[0]));HV.kare(.03*n+.05*k,.55+.45*k,.52)
            r=.72*ss(.02,.24,u);cam.rotation_quaternion=cam.rotation_quaternion@Euler((0,0,-r)).to_quaternion();anc('krk',(0,10.5,51.5));anc('lk',(0,-3,67.5))
        return fn
    return govde_sahne([(0,(150,1.25,.02,(0,2,54))),(.26,(122,1.42,.02,(0,4,56))),(.60,(112,1.58,.02,(0,3,57))),(1,(92,1.72,.02,(0,2,58)))],parla={'akciger':[(.3,0),(.36,.5),(.8,.5)]},gizle=('bagirsak',),nabiz=(1.9,),nefes=(.01,),ten=[(0,1.1,'#a8b8e8'),(1,1.1,'#a8b8e8')],ek=ek)
def v9():
    """yumruk göbeğin üstünde; beş bası, diyafram yükselir, hava lokmayı fırlatır"""
    BA=(.22,.31,.40,.49,.74)
    def ek(G):
        L_=lokma_(1.5,2);E1,E2=eller(1.,2);D=Diy();HV=SoluKol();c,s=math.cos(.50),math.sin(.50);R1=mat3((0,0,1),(-s,c,0),(-c,-s,0));R2=mat3((0,0,-1),(s,c,0),(c,-s,0));Y=_yolk(SOL,300);HK=Halka(4,'#9fe4ff',.012,1.9)
        def fn(u,t,_):
            k=vurus_(BA,u,.030,.065) if u<.6 else ss(.70,.74,u)*(1-.55*ss(.80,.92,u));g=ss(-.02,.12,u);y=lerp(-34,-14.6,g)+3.8*k;z=27.5+3.2*k
            koy(E1,(5.0*c-3.2,y-1.2,z),1.,R1);koy(E2,(-5.0*c-3.2,y-4.6,z+.8),1.,R2);sert(G,1.25*k);D.kare(1.05*k);n=sum(ss(a,a+.04,u) for a in BA[:4]);f=ss(.745,.90,u);q=f**1.25;koy(L_,Y[int(q*299)]+[.12*math.sin(t*44)*k*(f<.01),-.3,(.35*n+1.1*k)*(1-ss(.74,.78,u))],1.,(t*6*(f>0),0,t*4*(f>0)));HV.kare(.02*n+.05*k+1.5*ss(.73,1.,u),.6+.4*k,.52 if u<.745 else min(1.,.52+.48*ss(.745,.84,u)));HK.kare((0,-14,77.4),(u-.80)*6,16.,k=float(u>.80))
            anc('ym',(0,y-3,z));anc('dy',(-7.5,-6.5,43.8+3.5*k));anc('lk',Y[int(q*299)])
        return fn
    return govde_sahne([(0,(150,-.55,.03,(0,0,42))),(.18,(108,-.44,.03,(0,0,38))),(.52,(112,-.62,.03,(0,0,45))),(.70,(116,-.98,.02,(0,-4,54))),(.86,(112,-1.12,.02,(0,-9,64))),(1,(120,-1.02,.02,(0,-9,62)))],gizle=('mide','bagirsak'),parla={'akciger':[(.1,0),(.22,.3),(.70,.5),(.8,.9),(1,.3)],'beyin':[(.84,0),(.95,.6)]},nabiz=(2.0,),nefes=(.01,),ten=[(0,1.1,'#a8b8e8'),(.78,1.1,'#a8b8e8'),(.92,1.2,'#ffb59a')],ek=ek)
def bebek():
    """yüzü -z'ye bakan, x boyunca yatan bebek (cm); baş -x ucunda"""
    def f(P):
        Q=P.copy();Q[...,1]=np.abs(Q[...,1]);D=_sm(_el(P,(-1.5,0,0),(8.,5.2,4.6)),_el(P,(6.5,0,.2),(6.,5.4,4.9)),2.);D=_sm(D,_kap(P,(-8,0,0),(-12,0,0),2.7,2.9),1.6);H=_el(P,(-15.5,0,.8),(6.4,5.7,6.1));H=_sm(H,_el(P,(-13.6,0,-3.2),(4.1,4.5,3.)),1.6);H=_sm(H,_el(P,(-14.4,0,-6.3),(.75,.75,.9)),.6);H=_sm(H,_el(Q,(-14.2,5.7,.2),(1.3,.6,1.8)),.5);H=-_sm(-H,_el(Q,(-15.6,2.1,-6.),(1.1,1.3,1.2)),.6);D=_sm(D,H,1.1)
        D=_sm(D,_kap(Q,(-5.5,5.2,-.6),(-6.5,9.4,-3.2),1.9,1.6),1.2);D=_sm(D,_kap(Q,(-6.5,9.4,-3.2),(-10,9.,-6.4),1.6,1.25),.7);D=_sm(D,_el(Q,(-11.2,8.8,-7.2),(1.5,1.2,1.3)),.6);D=_sm(D,_el(P,(9.5,0,1.),(4.6,6.2,5.2)),1.5)
        D=_sm(D,_kap(Q,(10.5,3.4,-.6),(14.2,6.2,-4.2),2.9,2.3),1.4);D=_sm(D,_kap(Q,(14.2,6.2,-4.2),(18.6,4.8,-5.8),2.2,1.6),.8);return _sm(D,_kap(Q,(19.2,4.8,-6.),(20.2,5.2,-3.4),1.3,1.0),.7)
    v,t=_ag(f,((-24,24),(-13,13),(-11,9)),.30);b=(1-ss_(_el(v,(9.6,0,.8),(5.4,6.9,5.9)),.1,.6))[:,None];c=C('#f0b090')*(1-b)+C('#fff6ec')*b;o=ob(mesh('bbk',v,t,vet('#ffe0cc',.5,.40,.09,.06,1.6,.3),col=c));return o
def v6():
    """bebek: beş sırt vuruşu, çevir, beş göğüs basısı; sonra görmeden parmak sokmanın zararı"""
    K1=Kume();lens(34);fon();isik(2.3,1.0);E=bos('bb');b=bebek();b.parent=E;A_,B_=eller(0.,2);HK=Halka(3,'#ffe0a0',.02,1.9);K1.bitti();L1=[x for x in K1.L if x.type=='LIGHT'];K2=Kume();isik_b();BG_=Bogaz();L_=lokma_(.72,2);H=Hava(60);pm=mat('prm','#f0b090','#ffe4d4',.5,.4,ic=.10);PR=ob(mesh('prm',np.zeros((70*24,3)),izgara(70,24,True),pm));TR=ob(mesh('trn',*kure(1,4),mat('trn','#ffe2d8','#ffffff',.5,.2,ic=.12)));X=Halka(3,'#ff4a2a',.022,2.);K2.bitti();Y=_yolk(YOL_H,300);PY=_yolk([(-17,-.9,2.5),(-11,-.9,4.8),(-7.2,-.7,5.3),(-3.4,-.6,6.3),(-.6,-.4,6.0),(1.3,-.2,4.0),(1.5,0,1.6),(1.0,.1,-.9)],300);U1=(.10,.145,.19,.235,.28);U2=(.415,.45,.485,.52,.555)
    R1=mat3((0,-1,0),(0,0,1),(-1,0,0));Ra=mat3((0,1,0),(.57,0,-.82),(-.82,0,-.57))
    def kare(u,t):
        a=u<.59;K1.gor(a);K2.gor(not a)
        if a:
            f=ss(.30,.38,u);E.rotation_euler=(math.pi*f,-.22,0);E.location=(0,0,2.);k=vurus_(U1+U2,u,.016,.030);ge=max([ss(x-.038,x-.018,u)*(1-ss(x-.018,x,u)) for x in U1+U2]);up=ss(.285,.31,u)*(1-ss(.375,.40,u));koy(A_,(7.,0,-5.6-1.2*f*0),1.,R1);koy(B_,(lerp(1.2,.6,f),0,8.4+5.5*ge+1.1*(1-k)+13*up),.86,Ra);E.location=(0,0,2.-.5*k);b.scale=(1,1,1-.05*k);x0=max([x for x in U1+U2 if x<=u] or [-9]);HK.kare((-1.5,-2,6.4),min(1.6,(u-x0)*20),9.,(math.pi/2,0,0),k=float(u>.10));kamera(lerp(104,94,u/.59),lerp(-.42,.36,u/.59),.24,(-3.5,0,2.2));anc('srt',(-2.,-1,7.));anc('ggs',(-2.,-1,7.))
        else:
            q=(u-.59)/.41;w=duz([(0,.30),(.16,.58),(.42,.80),(.62,.93),(1,.93)],q);h=duz([(0,.62),(.42,.70),(.66,1),(1,1)],q);BG_.kare(t,sars=.06*math.sin(t*30)*(q>.6));H.kare(.1,.5*(q<.5),0,.42);koy(L_,Y[int(h*299)],1.,(0,h*8,0));X.kare(Y[int(h*299)]+[0,-1.3,0],(t*1.1)%1.35,2.8,k=float(q>.60));n=70;i=np.clip(np.linspace(w-.62,w,n),0,1);P=PY[(i*299).astype(int)]+np.linspace(1,0,n)[:,None]*0;i2=np.linspace(w-.62,w,n);P=P+np.clip(-i2,0,1)[:,None]*np.array([-26,-.5,-9.]);s=np.linspace(0,1,n);r=(.86-.20*s)*np.sqrt(np.clip((1-s)/.045,0,1)).clip(0,1)*(1+.06*np.exp(-((s-.62)/.05)**2))+.01;upd(PR,boru([P],r[None],24)[0]);d=P[-5]-P[-10];d/=np.linalg.norm(d);TR.hide_render=True
            kamera(lerp(40,32,ss(0,.6,q)),lerp(-.14,.12,q),.02,(lerp(-3.0,-.8,ss(0,.6,q)),0,lerp(2.4,-.4,ss(.1,.7,q))));anc('der',Y[int(h*299)]+[0,-.4,0]);anc('prm',P[-16])
    return kare
def telefon(s=1.):
    """çalan kırmızı ahize; boş nesneye bağlı"""
    E=bos();m=et('ahz','#ff3a2a','#d01c14','#ffd0c0',.8,.16,ic=.14,lek=.2,tb=.03,to=.6,coat=1.);p=_yolk([(-5.,0,-2.6),(-4.4,0,-.4),(-2.4,0,1.2),(0,0,1.6),(2.4,0,1.2),(4.4,0,-.4),(5.,0,-2.6)],70);q=np.linspace(0,1,70);tek(p*s,s*np.interp(q,[0,.12,.26,.5,.74,.88,1],[1.5,1.5,1.05,.95,1.05,1.5,1.5]),'ahz',m,26).parent=E;v,f=kure(1,4)
    for x in(-5.,5.):o=ob(mesh('ahk',v*[1.75,1.75,.75]*s,f,m),(x*s,0,-3.0*s));o.parent=E;o=ob(mesh('dlk',v*[1.2,1.2,.2]*s,f,mat('dlk','#5a0a08','#ff8a70',.4,.3,ic=.04)),(x*s,0,-3.72*s));o.parent=E
    return E
def v7():
    """112; sonra yatan kişide kalp masajı: eller göğüs ortasında, kalp sıkışır"""
    def ek(G):
        A_=telefon(1.7);HL=Halka(4,'#ffb0a0',.012,1.6);E1,E2=eller(0.,2);th=.80;R1=mat3((1,0,0),(0,-math.cos(th),math.sin(th)),(0,-math.sin(th),-math.cos(th)));R2=mat3((.86,.35,.37),(0,-math.cos(th),math.sin(th)),(0,-math.sin(th),-math.cos(th)));HK=Halka(3,'#ffd0a0',.014,1.8);D=tikac(G);hk=G.hv.copy()
        c,s=math.cos(th),math.sin(th);R1=mat3((1,0,0),(0,-c,-s),(0,s,-c));R1=mat3((-1,0,0),(0,-c,s),(0,s,c))
        def fn(u,t,_):
            D(u,t,_);k=ss(.02,.14,u)*(1-ss(.58,.66,u));sl=.16*math.sin(t*34)*max(0,math.sin(t*3.2))**.5;koy(A_,(0,-26,38.),k+1e-3,(0,.35+sl,.1*math.sin(t)));HL.kare(np.array([0,-24,39.]),(t*.9)%1.5,24.,k=float(.10<u<.60))
            g=ss(.64,.74,u);b=(.5-.5*math.cos(t*2*math.pi*1.9))*ss(.72,.76,u);y=lerp(-44,-14.5,g)+3.4*b;koy(E1,(0,y,45.),1.,R1);koy(E2,(0,y-3.0,45.8),1.,R1);o=G.O['kalp'][0];upd(o,hk*[1,1-.28*b,1]);r=1.571*ss(.58,.70,u);cam.rotation_quaternion=cam.rotation_quaternion@Euler((0,0,r)).to_quaternion();HK.kare((0,-10,49),(t*1.9)%1.,15.,(0,0,0),k=float(u>.76));E1.location.y=E1.location.y if u>.62 else 900;E2.location.y=E2.location.y if u>.62 else 900;anc('tel',(0,-27,40));anc('msj',(0,y,49))
        return fn
    return govde_sahne([(0,(132,-.18,.03,(0,0,46))),(.54,(122,.06,.03,(0,0,46))),(.72,(178,1.45,.03,(0,-8,52))),(1,(150,1.62,.05,(0,-9,52)))],parla={'kalp':[(.66,0),(.76,1.)],'beyin':[(.78,0),(.95,.5)]},gizle=('bagirsak',),nabiz=(.6,),nefes=(.01,),ten=[(0,1.1,'#a8b8e8'),(1,1.1,'#c8b0c8')],ek=ek)
exec(RUN)
