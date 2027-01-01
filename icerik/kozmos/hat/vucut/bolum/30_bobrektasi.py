import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
from skimage.measure import points_in_poly
from scipy.ndimage import gaussian_filter
class Kume:
    """arada yaratılan nesneleri toplar; gor(k) hepsini açar/kapatır (iki dünyalı sahneler)"""
    def __init__(o):o.once=set(x.name for x in S.objects);o.L=[]
    def bitti(o):o.L=[x for x in S.objects if x.name not in o.once and x.type in('MESH','CURVE','LIGHT') and not x.hide_render];return o
    def gor(o,k):
        for x in o.L:x.hide_render=not k
def duz(L_,u):return float(np.interp(u,[a for a,_ in L_],[b for _,b in L_]))
def yuvar(ps,rs,Q):
    """Q (n,2) noktalarının, yarıçapı değişen kırık çizgiye işaretli uzaklığı (içeride eksi) ve o yerdeki yarıçap"""
    D=np.full(len(Q),99.);R=np.zeros(len(Q))
    for a,b,ra,rb in zip(ps[:-1],ps[1:],rs[:-1],rs[1:]):
        a=np.array(a,float);d=np.array(b,float)-a;t=np.clip((Q-a)@d/float(d@d),0,1);r=ra+(rb-ra)*t;e=np.linalg.norm(Q-a-t[:,None]*d,axis=1)-r;k=e<D;D=np.where(k,e,D);R=np.where(k,r,R)
    return D,R
def yum(p,r,n=9):q=_yolk([(x,0,z) for x,z in p],n*(len(p)-1)+1);return [(a[0],a[2]) for a in q],list(np.interp(np.linspace(0,1,len(q)),np.linspace(0,1,len(r)),r))
def isik_b():alan((-14,-26,16),(0,0,0),6200,9,(1,.95,.9));alan((18,-16,-14),(0,0,-4),2100,9,(1,.62,.56));alan((-16,-12,-16),(0,0,-4),1500,8,(.6,.66,1));alan((4,16,26),(0,0,4),5200,9,(1,.75,.65))
def vurus_(us,u,g=.030,d=.075):return max([0.]+[ss(a-g,a,u)*(1-ss(a,a+d,u)) for a in us])
URE=[(3.6,-.9),(4.9,-2.2),(5.5,-4.6),(5.65,-8),(5.5,-13),(5.3,-21)]
TIP=[((.95,5.2),(1.1,7.5)),((-.75,3.5),(-2.5,5.2)),((-1.6,.95),(-4.1,1.6)),((-1.6,-1.2),(-4.1,-1.8)),((-.75,-3.7),(-2.5,-5.4)),((.95,-5.4),(1.1,-7.7))]
class BobK:
    """kesilmiş böbrek (kesit yüzü y=0, kamera -y; göbek sağda) + idrar kanalı. kare(k,zs,sis,dol): k havuzun gerilmesi 0..1,
    zs taşın kanaldaki z'si (üstü genişler), sis taş şişkinliği, dol idrar doluluğu 0..1"""
    def __init__(o,h=.075):
        xs=np.arange(-7.4,8.4,h);zs=np.arange(-20.5,10.4,h);X,Z=np.meshgrid(xs,zs,indexing='ij');Q=np.c_[X.ravel(),Z.ravel()];x,z=Q.T
        P=np.array([(0,9),(3.1,8.5),(5.0,6.4),(4.9,3.9),(3.5,1.9),(3.0,0),(3.5,-1.9),(4.9,-3.9),(5.0,-6.4),(3.1,-8.5),(0,-9),(-3.4,-7.7),(-5.6,-4.3),(-6.2,0),(-5.6,4.3),(-3.4,7.7),(0,9)],float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];CS=CubicSpline(l,P,bc_type='periodic')(np.linspace(0,l[-1],3000));sb,j=cKDTree(CS).query(Q);sb=np.where(points_in_poly(Q,CS),-sb,sb)
        p,r=yum([(4.5,-1.7),(3.3,-.6),(1.9,0),(1.1,.1)],[.55,.95,1.2,1.0]);dp,rp=yuvar(p,r,Q);dc=np.full(len(Q),99.);rc=np.ones(len(Q))
        for a,b in TIP:
            s=1 if a[1]>0 else -1;m=(1.2 if abs(a[1])>3 else .6,a[1]*.45+.1);pc,r_=yum([(1.6,.25*s),m,a],[.62,.42,.62]);d,R=yuvar(pc,r_,Q);rc=np.where(d<dc,R,rc);dc=np.minimum(dc,d)
        pu,ru=yum(URE,[.62,.42,.31,.28,.28,.28]);du,rU=yuvar(pu,ru,Q);o.yu=_yolk([(a,-.05,b) for a,b in [(-.4,-3.4),(1.0,-2.0),(2.2,-.4)]+URE],400);o.yz=o.yu[:,2]
        hv=-_sm(-np.minimum(dp,dc),-du,-.0001) if False else _sm(_sm(dp,dc,.35),du,.25);R=np.where(du<np.minimum(dp,dc),rU,np.where(dp<dc,rp,rc));derin=np.where(hv<0,2.5*(1-np.exp(hv/(.32*R+.04)))*np.minimum(1,R/.55),0)
        # renk
        c=np.tile(C('#c65a4e'),(len(Q),1));bo=lambda m,r:c.__setitem__(slice(None),c*(1-np.asarray(m,float)[:,None])+C(r)*np.asarray(m,float)[:,None]);yr=lambda d,w=.07:1-ss_(d,-w,w);g=gur(np.c_[Q,0*x],.9);bo(.35*ss_(g,.05,.3),'#9c3838');gl=gur(np.c_[Q*1.,0*x],3.2);bo(.30*(gl>.22),'#8a2430')
        bo(yr(_sm(dp,dc,.8)-.62,.10)*(sb<-.3),'#f2c060');pk=np.zeros(len(Q))
        for a,b in TIP:
            d,_=yuvar([a,b],[.42,1.45],Q);e=np.array(b)-a;ta=np.arctan2(e[1],e[0]);w=np.arctan2(z-a[1]+e[1]*.35,x-a[0]+e[0]*.35)-ta;w=(w+math.pi)%(2*math.pi)-math.pi;m=yr(d,.10);bo(m,'#96303c');bo(m*.55*(np.sin(w*46)>.1),'#d8807a');pk=np.maximum(pk,m);ar=np.exp(-((d-.16)/.07)**2)*(((Q-a)@e)/(e@e)>.85);bo(ar*.9,'#e03038')
        bo(ss_(sb,-.34,-.20),'#f0b0a0');ic=yr(np.minimum(hv-.20,9),.07);bo(ic,'#f6b6a6');kd=yr(hv-.42,.06)*(sb>-.2)*(1-ic);bo(kd,'#d8606a');dr=np.clip(derin/2.3,0,1);c0=c*(1-dr[:,None])+C('#8c2636')*dr[:,None];id_=yr(hv,.05)[:,None];o.c0=np.clip(c0,0,1);o.c1=np.clip(c0*(1-.86*id_)+(C('#f2a41e')*(1-dr[:,None]*.45))*.86*id_,0,1);o.z=z
        kn=np.minimum(sb,hv-.46);y=derin-.20*pk*(hv>0)+gur(np.c_[Q,0*x],1.6,.06)-.10*yr(hv-.2,.08)*(hv>0);ds=kn>0;y=np.where(ds,np.minimum(5,kn*16),y);y=np.where(~ds,y+.9*np.exp(kn/.22)*(1+.0*x),y+.9);y[derin>.05]=derin[derin>.05]
        F=izgara(len(xs),len(zs))[:,::-1].copy();F=F[(kn[F].max(1)<.42)];o.v0=np.c_[x,y,z];o.o=ob(mesh('bbk',o.v0,F,vet('#ffd8cc',.30,.26,.10,.12,1.4,1.),col=o.c0))
        # gerilme alanı: boşluktan dışa
        sh=X.shape;H=gaussian_filter(hv.reshape(sh),.30/h);gx,gz=np.gradient(H,h);gx,gz=[gaussian_filter(q,.25/h).ravel() for q in(gx,gz)];w=np.where(hv<0,np.clip((hv+R)/R,0,1),np.exp(-(hv/2.3)**2));ur=ss_(x+.0*z,4.2,5.2)*ss_(-z,1.6,3.2);o.g=np.c_[gx,0*gx,gz];o.w=w;o.ur=ur;o.wu=np.where(hv<0,w,np.exp(-(hv/.9)**2));o.hv=hv;o._d=-1;o.kare()
    def kare(o,k=0.,zs=-99.,sis=0.,dol=0.,dz=99.):
        z=o.z;us=ss_(z,zs+.1,zs+1.2) if zs>-90 else 0;a=.95*k*o.w*(1-o.ur)+o.ur*o.wu*(.42*k*us+sis*.34*np.exp(-((z-zs)/.62)**2));v=o.v0+o.g*a[:,None];v[:,1]=np.where(o.v0[:,1]>.4,o.v0[:,1]*(1+.35*k),o.v0[:,1]);n=1+.05*k*(1-o.ur);v[:,0]*=n;upd(o.o,v)
        if dol>0 or o._d>0:o._d=dol;q=dol*ss_(z,zs-.05,zs+.25)*(1-ss_(z,dz-.3,dz+.3));renk_yaz(o.o,o.c0*(1-q[:,None])+o.c1*q[:,None])
    def yol(o,z):return o.yu[int(np.argmin(np.abs(o.yz-z)))]
def tas(r=1.,tohum=1,diken=.34,renk=('#c98a2c','#7a4514'),k=5):
    """böbrek taşı: dikenli kristal top"""
    g=np.random.default_rng(tohum);v,f=kure(1,k);d=g.normal(size=(70,3));d/=np.linalg.norm(d,axis=1)[:,None];c=v@d.T;b=np.clip((c-.90)/.10,0,1)*g.uniform(.4,1.,70);b=b.max(1);v=v*(.82+diken*b+gur(v+tohum,2.2,.16))[:,None];return ob(mesh('tas',v*r,f,et('tas',renk[0],renk[1],'#fff0b8',.7,.22,ic=.14,lek=1.2/r,tb=.5,to=3./r,coat=1.)))
class Idrar:
    """yol boyunca sarı damlalar; kare(faz,guc,a,b)"""
    def __init__(o,yol_,n=90,r=.10,sac=.16,renk='#ffe070',g=1.5,y=-.1):
        gg=np.random.default_rng(3);o.p=np.asarray(yol_);o.f=gg.random(n);e=gg.normal(0,1,(n,3));o.e=e/np.linalg.norm(e,axis=1)[:,None]*gg.random((n,1))**.5*sac+[0,y,0];o.r=r*gg.uniform(.6,1.25,n);o.T=Toplu(n,parla_mat(renk,g),2)
    def kare(o,q,guc=1.,a=0.,b=1.):
        q=(o.f+q)%1;K=len(o.p)-1;o.T.kare(o.p[(q*K).astype(int)]+o.e,o.r*guc*np.clip((q-a)*20,0,1)*np.clip((b-q)*20,0,1)+1e-4)
def damarlar():
    """böbrek göbeğine giren atardamar ve toplardamar"""
    tek(_yolk([(13,1.6,3.4),(8,1.,2.9),(5.2,1.0,2.0),(3.2,1.4,1.2)],60),np.linspace(.78,.55,60),'atb',AT(),18);tek(_yolk([(13,2.6,1.3),(8,2.,1.2),(5.4,1.8,.9),(3.4,2.,.6)],60),np.linspace(1.0,.75,60),'tob',TO(),18)
def v1():
    """kanalda sıkışmış taş; geri çekilince arkasında biriken idrar böbreği şişirir"""
    lens(34);fon();isik_b();B=BobK();damarlar();zs=-8.;p=B.yol(zs)*[1,0,1]+[0,-.1,0];T=tas(.52,1);X=Halka(3,'#ff4a2a',.024,2.);I=Idrar(B.yu,110,.10)
    def kare(u,t):
        kamera(20,lerp(-.30,.14,u),0,(5,0,-6))
        k=ss(.42,.95,u);B.kare(k,zs,1.,ss(.02,.10,u)*.9,lerp(-7.5,10,ss(.34,.86,u)));koy(T,p+[.03*math.sin(t*23),0,.05*math.sin(t*2.2)],1.,(.3,0,.2*math.sin(t*.8)));X.kare(p+[0,-.9,0],(t*1.1)%1.35,2.2,k=1.);I.kare(t*.13,ss(.3,.4,u),0.,.66)
        w=ss(.34,.74,u);kamera(lerp(lerp(13,16,ss(0,.3,u)),42,w),lerp(-.30,.14,u),.03,(lerp(5.4,.8,w),0,lerp(-7.4,-1.6,w)));anc('tas',p+[0,-.5,0]);anc('idr',(2.4+.4*k,0,.2))
    return kare
def oksalat(r=.42):
    """C2O4: iki karbon, dört oksijen"""
    p=[((-.75,0,0),.95,'#5a5f70'),((.75,0,0),.95,'#5a5f70'),((-1.45,0,1.15),.9,'#ff4a3a'),((-1.45,0,-1.15),.9,'#ff4a3a'),((1.45,0,1.15),.9,'#ff4a3a'),((1.45,0,-1.15),.9,'#ff4a3a')];b,f=kure(1,3);V=np.concatenate([b*s*r+np.array(q)*r for q,s,_ in p]);F=np.concatenate([f+i*len(b) for i in range(6)]);c=np.concatenate([np.tile(C(h),(len(b),1)) for _,_,h in p]);return V,F,c
def v2():
    """idrar borucuğunda kalsiyum ve oksalat; su azalınca birleşip kristal olur"""
    lens(36);fon();isik(1.5,1.);g=np.random.default_rng(6);a,zz=np.meshgrid(np.linspace(-1.5,1.5,13),np.arange(-26,27,3.1),indexing='ij');a=a+.11*(np.arange(18)%2)[None];P=np.c_[(12*np.sin(a)).ravel(),(-3+13*np.cos(a)).ravel(),zz.ravel()]+g.normal(0,.2,(a.size,3));D=Toplu(len(P),et('hdv','#e88a5c','#b04a3c','#ffe0b0',.6,.3,ic=.10,lek=.35,tb=.2),4,True);cz=Toplu(len(P),mat('cek','#8a3a6a','#ffb0d0',.8,.3,ic=.15),3)
    n=36;L_=np.array([(i,j,k) for k in range(-2,3) for j in range(-1,2) for i in range(-2,3)],float);L_=L_[np.argsort(np.linalg.norm(L_*[1,1.2,1],axis=1)+.01*np.arange(len(L_)))][:2*n];cift=(L_.sum(1)%2)==0;A_=L_[cift];B_=L_[~cift];na,nb=len(A_),len(B_);sec_=lambda n,s:np.c_[np.random.default_rng(s).uniform(-8,8,n),np.random.default_rng(s+1).uniform(-4,4,n),np.random.default_rng(s+2).uniform(-15,15,n)]
    Pa,Pb=sec_(na,1),sec_(nb,7);Ca=Toplu(na,mat('ca','#5ad0ff','#ffffff',.9,.15,ic=.35),4);vo,fo,co=oksalat(.42);Ox=Cok(nb,vo,fo,vet('#ffffff',.5,.25,.22,.05,1.,1.));Ox.o.data.color_attributes.new('Col','FLOAT_COLOR','POINT');renk_yaz(Ox.o,np.tile(co,(nb,1)));nw=150;W_=sec_(nw,21)*[1.15,1,1.25];Su=Toplu(nw,mat('suu','#9fd8ff','#ffffff',1.,.08,ic=.30,camsi=True,alfa=.35),2);fw=g.random(nw);ea=g.uniform(0,6.28,(nb,3));HL=isikli(1.,'#ffd070',.16);ga=np.linspace(0,.22,na);gb=np.linspace(0,.22,nb);m_=3.0
    def kare(u,t):
        D.kare(P,1.95+.06*np.sin(t*1.4+P[:,2]));cz.kare(P+[0,-1.35,0]*1,.62);R=(np.array([[math.cos(t*.5),-math.sin(t*.5),0],[math.sin(t*.5),math.cos(t*.5),0],[0,0,1]]))@np.array([[1,0,0],[0,math.cos(.5),-math.sin(.5)],[0,math.sin(.5),math.cos(.5)]])
        sk=1-.38*ss(.42,.62,u);fl=lambda Q,s:Q*[sk,sk,sk]+np.c_[.7*np.sin(t*.9+Q[:,2]+s),.5*np.cos(t*.8+Q[:,0]),.9*np.sin(t*.7+Q[:,0]*.7+s)];wa=ss_(u,0,1)*0+np.array([ss(.60+q,.74+q,u) for q in ga])[:,None];wb=np.array([ss(.61+q,.75+q,u) for q in gb])[:,None];Ca.kare(fl(Pa,0)*(1-wa)+(A_*m_*.62@R.T)*wa,.80);Ro=don(ea+t*.7*(1-wb));Ox.kare(fl(Pb,2)*(1-wb)+(B_*m_*.62@R.T)*wb,1.,Ro)
        k=1-np.clip((ss(.38,.58,u)*1.15-fw)*8,0,1)*.999;Su.kare(W_+np.c_[.5*np.sin(t+fw*20),0*fw,(t*2.2+fw*3)%3-1.5],.48*k*(1-.0*u)+1e-4);koy(HL,(0,2,0),7.5*ss(.80,.95,u)+1e-3)
        kamera(lerp(lerp(40,33,ss(0,.4,u)),25,ss(.60,.95,u)),lerp(-.20,.20,u),.04,(0,0,0));i=int(np.argmin(np.abs(Pa[:,0]+3)+np.abs(Pa[:,2]-4)+Pa[:,1]*.5));j=int(np.argmin(np.abs(Pb[:,0]-2)+np.abs(Pb[:,2]+3)+Pb[:,1]*.5));anc('ca',fl(Pa,0)[i]);anc('ox',fl(Pb,2)[j]);anc('kr',(0,-3,2.5))
    return kare
def v8():
    """böbrek memeciğindeki kireç lekesi; taş kat kat büyür (kesilmiş taşta halkalar)"""
    lens(36);fon();isik(1.5,1.);isik_b();g=np.random.default_rng(2);nt,na=150,200;th=np.linspace(0,1,nt)**.9;a=np.linspace(0,2*math.pi,na,endpoint=False);T_,A_=np.meshgrid(th,a,indexing='ij');r=11*T_**.75;z=-13*T_**1.9;v=np.stack([r*np.cos(A_),r*np.sin(A_)*.9,z],-1).reshape(-1,3);v=v*(1+gur(v,.35,.05)[:,None])+np.c_[0*v[:,0],0*v[:,0],gur(v,1.3,.10)];x,y,zz=v.T;c=np.tile(C('#e88078'),(len(v),1));ln=np.sin(np.arctan2(y,x)*34+gur(v,.6,1.5))>.35;c[ln]=C('#c04a50');lk=np.hypot(x-.2,y+2.2)+gur(v,1.1,1.1);m=(1-ss_(lk,1.7,2.3))[:,None];c=c*(1-m)+C('#fff8ea')*m;tane=gur(v,3.5)>.25;c[tane&(m[:,0]>.6)]=C('#e8d4a8');ob(mesh('mem',v,izgara(nt,na,True)[:,::-1].copy(),vet('#ffe0d4',.35,.20,.08,.14,1.6,1.),col=c),(0,2.4,-5.5))
    nr,nk=90,160;q=np.linspace(0,1,nr);b=np.linspace(0,2*math.pi,nk,endpoint=False);Q,B_=np.meshgrid(q,b,indexing='ij');gr=lambda s,f:sum(s*np.sin(k*b+f+k*k)/k for k in(3,5,8,13));Rb=5.6*(1+.07*gr(1,1)+.05*np.abs(((b*11/math.pi+.8*np.sin(b*2))%2)-1)**2+.03*gr(2,5));KT=[0,.16,.33,.50,.67,.84,1.];yz=np.zeros((nr,nk));o1=ob(mesh('kes',np.zeros((nr*nk,3)),izgara(nr,nk,True),vet('#fff0c8',.30,.22,.16,.10,2.2,1.),col=np.tile(C('#d89a40'),(nr*nk,1))));va,fa=kure(1,5);va=va.copy();k_=tas(1.,3,.20,k=5);vv=np.array([p.co[:] for p in k_.data.vertices]);k_.data.materials
    n=70;KR=Cok(n,*kristal(3,4,False,.55),mat('krs','#ffd070','#fffbe0',1.,.10,ic=.35));kd=g.uniform(-.25,math.pi+.25,n);kf=g.random(n);ke=g.uniform(0,6.28,(n,3));C0=np.array([.1,-2.6,-4.3])
    def kare(u,t):
        bu=ss(.30,.36,u)*.16+sum((KT[i+1]-KT[i])*ss(.40+.095*(i-1),.455+.095*(i-1),u) for i in range(1,6));s=max(.05,bu);ra=Q*Rb*s;c=C0+[0,0,Rb.mean()*s*.80];o1.location=c.tolist();gx=ra*np.cos(B_);gz=ra*np.sin(B_);f_=Q*s*6.;h=np.abs((f_%1)-.5)*2;yy=-.02-.16*np.clip(h*1.4-.3,0,1)+.06*np.sin(B_*60+np.floor(f_)*2)*(Q>.05);upd(o1,np.stack([gx,yy,gz],-1).reshape(-1,3));kk=(np.floor(f_)%2)[...,None];tn=.5+.5*np.sin(B_*40+np.floor(f_)*9)[...,None];cc=C('#e0a040')*(1-kk)+C('#a8641e')*kk;cc=cc*(.86+.22*tn);ck=(h<.14)[...,None];cc=cc*(1-.55*ck);ye=ss_(Q*s,s-.10,s-.01)[...,None]*(.5+.5*math.sin(t*9))*.5*float(u>.30);cc=cc*(1-ye)+C('#fff2b0')*ye;renk_yaz(o1,np.clip(cc,0,1).reshape(-1,3))
        w=vv*5.35*s;w[:,1]=np.maximum(w[:,1],.10);upd(k_,w);k_.location=c.tolist();q_=(kf+t*.55)%1;R_=(Rb.mean()*s+.3)+7.5*(1-q_)**1.3;KR.kare(np.c_[c[0]+R_*np.cos(kd),c[1]-.3-1.2*(1-q_)*np.sin(kf*40),c[2]+R_*np.sin(kd)],np.minimum(1,np.minimum(q_*6,(1-q_)*10))*ss(.30,.40,u)*.9+1e-4,don(ke+t*1.3))
        k=ss(.34,.95,u);kamera(lerp(lerp(25,19,ss(0,.28,u)),39,k),lerp(-.34,.16,u),lerp(.30,.06,ss(.2,.6,u)),(0,-1,lerp(-4.2,-.6,k)));anc('lek',(.3,-3.6,-4.6));anc('kat',(c[0]+Rb.mean()*s*.55,c[1],c[2]+Rb.mean()*s*.45))
    return kare
def mesane(G,ak=True):
    g=np.random.default_rng(5);Y=[_yolk([(s*5.4,2.2,30),(s*3.6,1.4,24),(s*3.2,.6,16),(s*2.2,-1.,10.4),(s*.9,-2.4,8.4)],160) for s in(1,-1)];sm=mat('ur','#ffc86a','#fff0c0',.8,.25,ic=.14,camsi=True,alfa=.42)
    for y in Y:tek(y,.55,'ure',sm,12)
    v,f=kure(1,4);ob(mesh('ms',v*[3.8,3.2,3.4],f,mat('ms','#ffb0a0','#fff0e0',1.,.2,ic=.08,camsi=True,alfa=.18)),(0,-3.,7.6)).visible_shadow=False;I=ob(mesh('id',v,f,mat('id','#ffd23a','#fff8c0',.8,.15,ic=.35)),(0,-3.,7.6));A1=Akis([Y[0]],'#ffe26a',60,.38,.25,2.,7);A2=Akis([Y[1]],'#ffe26a',60,.38,.25,2.,8)
    def kare(t,a=1.,b=1.,k=.55,ust=None):
        A1.kare(t,a,.4,bas=ust);A2.kare(t,b,.4);I.scale=(3.5*k,2.9*k,3.1*k);I.location=(0,-3.,7.6-3.1*(1-k)*.6)
    kare.Y=Y;return kare
def v3():
    """taş kopar, havuzdan kanala iner; gövdede üç dar yer: çıkış, damar üstü, mesane kapısı"""
    K1=Kume();lens(34);fon();isik_b();B=BobK();damarlar();T=tas(.50,1);I=Idrar(B.yu,90,.09);K1.bitti();K2=Kume()
    def ek(G):
        M=mesane(G);Y=M.Y[0];T2=tas(.95,1);HK=[Halka(3,r,.02,2.2) for r in('#ffd24a',)*3];j=[4,92,146]
        for s in(1,-1):tek(_yolk([(s*.4,1.6,20),(s*1.8,1.,17.5),(s*4.2,-.6,14),(s*6.5,-2.6,8)],50),.62,'ilk',AT(),14)
        def fn(u,t,_):
            M(t,1,1,.6);w=duz([(.40,.03),(.52,.03),(.60,.58),(.72,.58),(.80,.91),(1,.91)],u);p=Y[int(w*159)]+[0,-.5,0];koy(T2,p+[.12*math.sin(t*26),0,0],1.,(0,w*9,0))
            for h,i,a in zip(HK,j,(.46,.62,.80)):h.kare(Y[i]+[0,-2.,0],(t*.9)%1.35,4.6,k=float(u>a))
            for n,i in zip(('d1','d2','d3'),j):anc(n,Y[i]+[0,-1,0])
        return fn
    F=govde_sahne([(0,(64,.30,.03,(3.4,0,27))),(.50,(60,.24,.03,(3.2,0,26))),(.70,(56,.04,.03,(2.6,0,20))),(1,(60,-.14,.05,(1.8,0,17)))],gizle=('mide','bagirsak','karaciger'),nabiz=(1.6,),nefes=(.3,),ek=ek);K2.bitti()
    def kare(u,t):
        a=u<.40;K1.gor(a);K2.gor(not a)
        if a:
            q=u/.40;w=duz([(0,0),(.24,.012),(.34,.05),(.62,.30),(.80,.42),(1,.56)],q);p=B.yu[int(w*399)]*[1,1,1]+[0,-.15,0];B.kare(.08,p[2] if p[2]<-2.4 and p[0]>4.6 else -99,ss(.55,.7,q),.8);koy(T,p+np.array([0,0,.35*math.sin(ss(.22,.40,q)*math.pi)])+[.05*math.sin(t*38)*(q<.28),0,0],1.,(w*6,w*9,0));I.kare(t*.16,.9,0,1.);kamera(lerp(24,26,q),lerp(-.22,.10,q),.03,(lerp(.9,4.6,ss(.3,.9,q)),0,lerp(-2.4,-4.8,ss(.3,1,q))));anc('tas',p)
        else:F(u,t)
    return kare
def v4():
    """idrar geri birikir, böbreğin içi balon gibi gerilir, duvardaki sinirler ateşlenir"""
    lens(34);fon();isik_b();B=BobK();damarlar();zs=-8.;p=B.yol(zs)*[1,0,1]+[0,-.1,0];T=tas(.52,1);I=Idrar(B.yu,110,.10)
    KO=[(2.3,1.6),(.6,2.9),(-.2,4.4),(1.9,5.6),(-1.2,1.9),(-2.0,-.1),(-1.2,-2.2),(-.2,-4.6),(.6,-3.0),(2.4,-1.8),(2.0,-5.6)];SN=Tel([[(a,-.32,b),(a*.7+1.5,-.6,b*.62+.9),(3.9,-.75,1.9+.05*i),(6.4,-.5,3.6+.1*i),(9.5,-.2,6.5+.1*i)] for i,(a,b) in enumerate(KO)],.085,60,8,'#ffe08a',g=2.2,ince=1.25);HK=Halka(4,'#ffd24a',.014,2.)
    def kare(u,t):
        k=ss(.06,.50,u)*(1+.05*math.sin(t*3.2));B.kare(k,zs,1.,.92,lerp(-7.5,10,ss(.0,.34,u)));koy(T,p,1.,(.3,0,.1*math.sin(t)));I.kare(-t*.05*(u<.5),1-ss(.45,.6,u),0,.66);at=ss(.54,.62,u);SN.kare(lambda w,i:.05+at*np.clip(np.exp(-((w-((t*1.5+i*.137)%1.35))/.13)**2)*1.15,0,1));HK.kare((1.6,-1.6,0),(t*.9)%1.4,9.,k=float(u>.56))
        w=ss(.52,.95,u);kamera(lerp(lerp(44,36,ss(0,.5,u)),29,w),lerp(-.22,.16,u),.03,(lerp(.6,2.0,w),0,lerp(-2.,.6,ss(.1,.6,u))));anc('hvz',(2.4,0,.2));anc('sn',(5.6,-.7,3.1));anc('tas',p)
    return kare
class Kanal:
    """boydan kesik idrar kanalı (z boyunca), kas halkaları. kare(R(z) iç yarıçap, kas(z) 0..1 kasılma)"""
    def __init__(o,nz=340,D=1.55):
        o.z=np.linspace(-19,19,nz);o.D=D;s=np.linspace(-1,1,121);o.s=s;o.nz=nz;Z,S_=np.meshgrid(o.z,s,indexing='ij');o.Z,o.S_=Z,S_;ic=np.abs(S_)<.56;o.ic=ic;g=gur(np.c_[S_.ravel()*5,Z.ravel(),0*Z.ravel()],.8).reshape(Z.shape);c=np.tile(C('#d0525c'),Z.shape+(1,));kv=np.sin(Z*4.6+.5*g)>.0;c[~ic&kv]=C('#a82c3e');ku=(np.abs(S_)>.56)&(np.abs(S_)<.63);c[ku]=C('#ffd0b8');yl=np.sin(S_*30+g*2)>.2;c[ic]=C('#f4a890');c[ic&yl]=C('#e07c70');dis=np.abs(S_)>.92;c[dis]=C('#f0c070');o.c=c.reshape(-1,3);o.kv=kv;o.o=ob(mesh('knl',np.zeros((Z.size,3)),izgara(nz,121)[:,::-1].copy(),vet('#ffd8cc',.32,.20,.10,.12,1.3,1.),col=o.c));o.kare(lambda z:1.5+0*z)
    def kare(o,R,kas=None):
        r=R(o.z)[:,None];a=np.abs(o.S_);sg=np.sign(o.S_);th=np.clip(a/.56,0,1)*math.pi/2;k=(kas(o.z) if kas else 0*o.z)[:,None];D=o.D*(1+.25*k);l=np.clip((a-.56)/.36,0,1);e=np.clip((a-.92)/.08,0,1);x=np.where(o.ic,r*np.sin(th),r+D*l+.5*e);y=np.where(o.ic,r*np.cos(th)*1.25,-.55*np.sin(l*math.pi)**.6*(1+.6*k)+3.2*e)-np.where(~o.ic,.13*(1+k)*np.sin(o.Z*4.6),0)*np.sin(l*math.pi);upd(o.o,np.stack([sg*x,y,o.Z],-1).reshape(-1,3))
        if kas:q=(.55*k*(~o.ic)).reshape(-1)[:,None];renk_yaz(o.o,o.c*(1-q)+C('#ff2a2a')*q)
def v9():
    """kanal taşı itmek için dalga dalga kasılır; taş takılınca kas kilitlenir"""
    lens(34);fon();isik_b();B=Kanal();T=tas(1.75,1,.30);g=np.random.default_rng(4);n=170;f=g.random(n);e=g.normal(0,1,(n,3));e/=np.linalg.norm(e,axis=1)[:,None];ID=Toplu(n,parla_mat('#ffe070',1.6),2);X=Halka(4,'#ff4a2a',.018,2.)
    def kare(u,t):
        kl=ss(.36,.46,u);zs=lerp(5.5,-.5,ss(.0,.36,u))+.10*math.sin(t*30)*kl;w=(19-((t*9.5)%34)) if u<.42 else 99;dal=.5+.5*math.sin(t*2*math.pi*.42)
        R=lambda z:1.35-.62*np.exp(-((z-w)/2.2)**2)+(1.55-1.35+.28)*np.exp(-((z-zs)/1.35)**4)+kl*.55*ss_(z,zs+1.2,zs+4)-kl*(.50+.18*dal)*np.exp(-((z-zs+3.1)/1.5)**2);B.kare(R,lambda z:np.clip(np.exp(-((z-w)/2.4)**2)*(u<.42)+kl*(.35+.65*dal)*np.exp(-((z-zs)/4.2)**2),0,1));koy(T,(0,.1,zs),1.,(.2+zs*.25,0,zs*.12))
        q=(f+t*.22*(1-.8*kl))%1;alt=zs+1.5;zz=19-q*(19-alt);r=R(zz)*.72;ID.kare(np.c_[e[:,0]*r,.2+e[:,1]*.5*r,zz+e[:,2]*.4],.26*np.minimum(1,np.minimum(q*9,(1-q)*14+.35*kl))+1e-4);X.kare((0,-2.4,zs),(t*.84)%1.4,8.5,k=float(u>.44));kamera(lerp(lerp(37,31,ss(0,.35,u)),25,ss(.36,.55,u))+7*ss(.60,1,u),lerp(-.24,.20,u),.03,(0,0,lerp(2.,zs+.3,ss(.1,.5,u))));anc('kas',(2.9,-.5,zs-1.5));anc('tas',(0,-1.6,zs));anc('dlg',(2.9,-.5,min(w,8) if w<90 else 4))
    return kare
def yumak(R_=8.,n=11,seed=4):
    """damar yumagi: ust kutuptan girip donen ilmekler"""
    g=np.random.default_rng(seed);K_=[];i=np.arange(n)
    for j in i:
        th=math.acos(1-1.72*(j+.5)/n-.0);ph=j*2.399963;c=-np.array([math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),math.cos(th)-.12]);X,Y=cerceve(c[None]);X,Y=X[0],Y[0];p=[np.array([-1.0,0,R_*.98])]
        w=R_*.36
        for k,(ra,f_,yk) in enumerate(((.30,0,.3),(.62,1.2,.9),(.86,2.5,1.),(.93,3.9,.95),(.80,5.3,1.),(.64,6.6,.75),(.86,7.9,.62),(.60,9.2,.7),(.30,10.2,.4))):
            q=c*R_*ra+w*yk*(X*math.cos(f_)+Y*math.sin(f_))+g.normal(0,.35,3);m=np.linalg.norm(q);p.append(q*min(1,R_*.93/m))
        p.append(np.array([1.0,0,R_*.98]));K_.append(egri(p,220))
    return K_
def v5():
    """prostaglandin süzgece giren damarı genişletir; yumağa daha çok kan, aşağıya daha çok idrar"""
    lens(36);fon();isik(1.3,1.);isik_b();K_=np.array(yumak());R0=.98*(1+.07*np.sin(np.linspace(0,30,220)[None]+np.arange(len(K_))[:,None]));v,f=boru(K_,R0,14);Yu=ob(mesh('yum',v,f,et('yum','#f0454a','#b81a30','#ffb8a6',.6,.24,ic=.10,lek=.35,dam='#7c0c20',dol=.5,dkal=.03,tb=.2,to=1.6,coat=1)))
    g1=egri([(-10.5,1,23),(-6,.5,17),(-2.6,0,11.8),(-1.1,0,7.2)],90);g2=egri([(1.1,0,7.2),(2.8,0,11.5),(6.2,.5,16),(10.5,1,20)],90);v,f=boru([g1],1.,24);A1=ob(mesh('gir',v,f,mat('gir','#ee3036','#ffc0b0',.9,.2,ic=.10,camsi=True,alfa=.34)));tek(g2,np.linspace(1.15,1.3,90),'cik',et('cik','#d63c50','#8c1c3c','#ffb0ac',.6,.26,ic=.1,lek=.4,tb=.1),18)
    kv,kf=kure(1,6);kv=kv*[10.2,9.5,10.4];kv[:,2]-=.8;tt=(kv[:,1]>-.5)&~((kv[:,2]>7.2)&(np.abs(kv[:,0])<5));F=kf[tt[kf].all(1)];ob(mesh('kap',kv,F,et('kaps','#e8a088','#b85a58','#ffe0cc',.5,.35,ic=.06,lek=.4,tb=.2)));tek(egri([(0,2.5,-9.5),(0,2.5,-13),(1.5,2.5,-17),(1,2.5,-26)],60),np.linspace(3.1,2.4,60),'tbl',mat('tbl','#f0a890','#ffe8d8',.9,.25,ic=.08,camsi=True,alfa=.30),24)
    g=np.random.default_rng(5);n=46;PG=Toplu(n,mat('pgl','#5aff9a','#f0fff0',.9,.2,ic=.6),3);pi=g.integers(12,74,n);pa=g.uniform(0,6.28,n);pf=g.random(n);m=260;ID=Toplu(m,parla_mat('#ffe070',1.9),2);P_=K_.reshape(-1,3);dd=np.linalg.norm(P_,axis=1);ds=P_[(dd>5.4)&(P_[:,1]<2.)];ix=ds[g.integers(0,len(ds),m)];idf=g.random(m);esk=g.random(m);al=al_mesh(.72);KA=[(ob(al),g.random(),g.normal(0,.42,3)) for _ in range(26)];EA=Akis([g2],'#ffb0a0',30,.3,.4,1.2,3)
    def kare(u,t):
        k=ss(.34,.54,u);nb=.5+.5*math.sin(t*7.5);R=(np.linspace(1.35,1.15,90)+k*1.05*np.linspace(1,.55,90))*(1+.04*nb*k);upd(A1,boru([g1],R[None],24)[0]);upd(Yu,boru(K_,R0*(1+.14*k+.03*nb*k),14)[0])
        for i in range(0,1):pass
        w=np.array([ss(.06+.22*q,.22+.22*q,u) for q in pf]);yz=g1[pi]+np.c_[np.cos(pa)*(R[pi]+.25),-np.abs(np.sin(pa))*(R[pi]+.25),.3*np.cos(pa)];uz=yz+np.c_[-6+4*np.cos(pa),-6-3*pf,-5+9*np.sin(pa*3)];PG.kare(uz*(1-w)[:,None]+yz*w[:,None]+.12*np.sin(t*3+pf*20)[:,None],.36*np.clip(w*6+.0,0,1)*np.where(w<.02,0,1)+1e-4)
        q=(idf+t*.34)%1;oran=np.clip((.25+.95*ss(.52,.72,u)-esk)*9,0,1);yn=ix/np.linalg.norm(ix,axis=1)[:,None];a=np.clip(q/.35,0,1);b=np.clip((q-.35)/.65,0,1);P=ix+yn*(1.1+1.1*a)[:,None];P=P*(1-b)[:,None]**np.array([1.2,1.2,1])+np.c_[1.6*np.sin(idf*40)*b,(2.2-1.2*np.abs(np.sin(idf*70)))*b,-25*b];ID.kare(P,.34*oran*np.minimum(1,np.minimum(q*9,(1-q)*7))+1e-4)
        for i,(o,f_,j) in enumerate(KA):q_=(f_+t*(.32+.0*k))%1;o.location=Vector((yol(g1,q_*.97)+j*(.9+.6*k)*(1-.5*q_)).tolist());o.rotation_euler=(t*2+i,i,t);o.scale=((1. if i<9 or k>.5 else 1e-3)*min(1,q_*8,(1-q_)*9)+1e-3,)*3
        EA.kare(t,.6);d=duz([(0,32),(.3,27),(.55,36),(.75,47),(1,44)],u);kamera(d,lerp(-.34,.18,u),.05,(duz([(0,-4),(.3,-4),(.6,0),(1,0)],u),0,duz([(0,13),(.3,13),(.6,3.5),(.8,-1),(1,-1.5)],u)));anc('pg',g1[46]+[-1.2,-2.0,0]);anc('dmr',g1[52]+[0,-1.5,0]);anc('yum',(-4,-6,0));anc('idr',(1.5,-1,-8.2))
    return kare
def v11():
    """böbrekten omuriliğe, oradan beyne; taş indikçe ağrı kasığa kayar"""
    def ek(G):
        M=mesane(G);Y=M.Y[0];T=tas(.9,1);AG=isikli(1.,'#ff4a2a',.75);HK=Halka(4,'#ff6a4a',.014,1.9);OM=np.array([.3,4.6,33.]);KS=Tel([[(4.6,-6.4,3.5),(5.6,-5.2,9),(6.8,-1.6,17),(5.2,3.2,27),tuple(OM)],[(3.4,-6.8,2.5),(5.0,-5.6,8.5),(6.5,-2.,16.5),(5.,3.,26.5),tuple(OM)]],.26,60,8,'#ffdc80',g=2.,ince=1.)
        def fn(u,t,_):
            M(t,.6,1,.55);w=duz([(.0,.10),(.48,.10),(.92,.86),(1,.88)],u);p=Y[int(w*159)];koy(T,p+[0,-.5,0],1.,(0,w*8,0));q=ss(.56,.92,u);a=np.array([6.2,-3.,30.])*(1-q)+np.array([4.0,-7.5,3.5])*q+[2.2*math.sin(q*math.pi),0,0];koy(AG,a,(4.0+.5*math.sin(t*8))*(1 if u>.03 else .3));HK.kare(a+[0,-3,0],(t*1.1)%1.4,8.,k=1.);z=ss(.46,.54,u);KS.o.hide_render=bool(z<.02);KS.kare(lambda w,i:np.clip(.12+1.1*np.exp(-((w-((t*.9+i*.3)%1.3))/.14)**2),0,1)*z);anc('agr',a);anc('kas',(4.2,-6.5,4.))
        return fn
    return govde_sahne([(0,(56,.44,.03,(4,0,32))),(.16,(66,.34,.03,(2.5,0,37))),(.40,(112,-.14,.05,(0,0,68))),(.60,(78,.26,.02,(2,0,26))),(1,(68,.10,.02,(2,0,10)))],sinyal=[('bobrek',.06,.38)],parla={'beyin':[(.34,0),(.42,1.),(1,.4)],'bobrek':[(0,.6),(1,.2)],'omurilik':[(.08,0),(.2,.5),(1,.3)]},gizle=('mide','bagirsak','karaciger'),nabiz=(1.6,),nefes=(.3,),ek=ek)
def v12():
    """bulantı: böbrekten mideye ortak sinir; sonra beyin>böbrek üstü, adrenalin>kalp, ter"""
    def ek(G):
        D=G.beden.data;V_=np.zeros(len(D.vertices)*3,np.float32);D.vertices.foreach_get('co',V_);V_=V_.reshape(-1,3);g=np.random.default_rng(6);s=V_[(V_[:,1]<-5.5)&(V_[:,2]>46)&(V_[:,2]<93)&(np.abs(V_[:,0])<14)];n=90;P=s[g.integers(0,len(s),n)];f=g.random(n);TR=Toplu(n,mat('ter','#bfe8ff','#ffffff',1.3,.05,ic=.35,camsi=True,alfa=.55),3);SN=Tel([[(6.4,-.8,31),(4.6,-2.4,34+i),(3.0+i,-3.6,35+i),(4.6+1.2*i,-4.6,38+1.5*i)] for i in(-1,0,1)],.24,50,8,'#ffdc80',g=2.,ince=.8);HK=Halka(4,'#9aff6a',.014,1.6);sh=G.O['mide'][0];sh=sh[0] if isinstance(sh,tuple) else sh
        def fn(u,t,_):
            z=1-ss(.44,.50,u);SN.o.hide_render=bool(z<.02);SN.kare(lambda w,i:np.clip(.10+1.1*np.exp(-((w-((t*1.1+i*.2)%1.3))/.15)**2),0,1)*z);HK.kare((5.6,-11,38),(t*.8)%1.4,9.,k=float(.16<u<.46));sh.rotation_euler=(0,.05*math.sin(t*5)*z*ss(.10,.2,u),0);k=ss(.80,.92,u);q=(f+t*.25)%1;TR.kare(P+np.c_[0*q,-.25-.3*q,-2.2*q],.42*k*np.minimum(1,np.minimum(q*6,(1-q)*6))*(f<k*1.1)+1e-4);anc('ter',(5,-8,60));anc('mid',(5.6,-8,38))
        return fn
    return govde_sahne([(0,(60,.34,.03,(4,0,33))),(.20,(54,.12,.03,(4,0,36))),(.42,(58,-.10,.03,(3,0,37))),(.54,(64,.16,.03,(2,0,41))),(.72,(60,-.08,.03,(1,0,48))),(1,(112,-.16,.04,(0,0,62)))],sinyal=[('beyin>adrenal',.42,.54)],akis=[('adrenal','kalp','#ffb020',.56,.70,90)],parla={'mide':[(.06,0),(.20,.8),(.42,.5),(.5,0)],'bobrek':[(0,.7),(.4,.3)],'adrenal':[(.50,0),(.58,1.4),(1,.6)],'kalp':[(.66,0),(.74,1.1),(1,.6)]},gizle=('bagirsak',),nabiz=(1.3,2.5,.62,.74),nefes=(.3,),ek=ek)
def v13():
    """tıkalı böbreğe giden kan azalır, söner; sağlam böbrek tek başına çalışır; tıkanıklık uzarsa hasar lekesi"""
    def ek(G):
        M=mesane(G);Y=M.Y[0];T=tas(1.0,1);p=Y[60]+[0,-.5,0];o=G.O['bobrek'][0];o.data=o.data.copy();m=G.mal('bobt',et('bob2','#c8493f','#8e2430','#ff9f86',.6,.26,ic=.06,lek=.30,dam='#5e0f1e',dol=.38,dkal=.03,tb=.22,to=1.5,coat=1));o.data.materials.clear();o.data.materials.append(m);gri=mat('gri','#5c3a4a','#9a8aa0',.6,.4,ic=.02,camsi=True,alfa=.85);o2=o.copy();o2.data=o.data.copy();o2.data.materials.clear();o2.data.materials.append(gri);S.collection.objects.link(o2);A1=Akis([G.kan('kalp','bobrek')],'#ff4a3a',90,.6,.9,1.8,3);A2=Akis([G.kan('kalp','bobrek2')],'#ff4a3a',90,.6,.9,1.8,4);HL=isikli(1.,'#ff7a5a',.45);LK=Toplu(14,mat('lke','#e8d8d0','#ffffff',.5,.5,ic=.12),3);g=np.random.default_rng(3);e=g.normal(0,1,(14,3));e[:,1]=-abs(e[:,1])-.3;e/=np.linalg.norm(e,axis=1)[:,None];kb=np.array([o.location.x,o.location.y,o.location.z]);s0=np.array(o.scale)
        def fn(u,t,_):
            a=ss(.10,.34,u);M(t,.0,1.,lerp(.4,.6,u));A1.kare(t,1-.88*a,.34*(1-.5*a));A2.kare(t,1.,.34+.16*ss(.40,.55,u));k=1+.10*(1-.3*a);o.scale=tuple(s0*k);G.parla('bobt',-.9*a);o2.scale=tuple(s0*k*(.92+.086*ss(.1,.8,a)));o2.hide_render=bool(a<.02);koy(T,p,1.);z=ss(.40,.52,u)*(1-.5*ss(.7,.8,u));koy(HL,(-6.6,-1.5,30),6.2*z*(1+.05*math.sin(t*9))+1e-3);l=ss(.78,.95,u);LK.kare(kb+e*[2.35,1.75,4.5],.62*l*np.linspace(.6,1.2,14)+1e-4);anc('tkl',(6.6,-1,32.));anc('sgl',(-6.6,-1,31.));anc('tas',p)
        return fn
    return govde_sahne([(0,(64,.26,.03,(2,0,31))),(.34,(56,.30,.03,(4,0,31))),(.52,(60,-.20,.03,(-2.4,0,31))),(.70,(66,-.06,.03,(0,0,31))),(1,(46,.28,.03,(5.,0,30)))],gizle=('mide','bagirsak','karaciger'),parla={'bobrek':[(.38,0),(.50,.8),(.72,.4),(1,.2)]},nabiz=(1.6,),nefes=(.3,),ek=ek)
def v6():
    """küçük taş kanaldan kayıp geçer; büyüğü şok dalgasıyla, sonra lazerle kırılır"""
    K1=Kume();lens(34);fon();isik_b();B=Kanal();T=tas(.80,1,.30);g=np.random.default_rng(4);n=150;f=g.random(n);e=g.normal(0,1,(n,3));e/=np.linalg.norm(e,axis=1)[:,None];ID=Toplu(n,parla_mat('#ffe070',1.6),2)
    cm=mat('ctv','#ffffff','#ffffff',.5,.3,ic=.5);ct=[tek(np.array([(a,-1.6,0),(b,-1.6,0)],float)[[0,0,1,1]]*[1,1,1]+np.linspace(0,.01,4)[:,None],.05,'ct',cm,8) for a,b in((-.9,.9),)];ct+=[tek(np.array([(x,-1.6,-.3),(x,-1.6,-.1),(x,-1.6,.1),(x,-1.6,.3)]),.05,'ct',cm,8) for x in(-.9,.9)];K1.bitti()
    K2=Kume();isik_b();isik(1.2,.8);zem=dip(200,11.,('#d87868','#b04a4a'),'#6a1c2c');BT=tas(4.2,3,.24);m=64;par=[tas(1.,10+i,.25,k=3) for i in range(6)];PR=[];d=g.normal(size=(m,3));d/=np.linalg.norm(d,axis=1)[:,None];pr=g.random(m)**.45*3.5
    for i in range(m):o=par[i%6].copy();S.collection.objects.link(o);PR.append((o,d[i]*pr[i],d[i]*g.uniform(1.6,4.6)+[0,-.5*g.random(),-1.2*g.random()],g.uniform(.55,1.15),g.uniform(-3,3,3)))
    for o in par:o.location=(0,0,900)
    DL=[tek(np.c_[np.sin(np.linspace(-.62,.62,50)),0*np.linspace(0,1,50),np.cos(np.linspace(-.62,.62,50))],.012,'dlg',mat('dlg','#8fe0ff','#ffffff',.8,.2,ic=1.8),8) for _ in range(5)];LF=tek(_yolk([(4.5,-7,-17),(3.4,-6.4,-11.5),(2.0,-5.6,-7.4),(1.3,-5.0,-5.4)],60),.42,'lif',mat('lif','#dfe8f4','#ffffff',.9,.15,ic=.25),14);LI=tek(_yolk([(1.3,-5.,-5.4),(1.0,-4.6,-4.4),(.7,-4.2,-3.4),(.4,-3.8,-2.4)],20),.16,'lzr',mat('lzr','#5aff8a','#ffffff',.5,.2,ic=3.),10);PL=isikli(1.,'#aaffc8',1.6);K2.bitti()
    SK=(.56,.62,.68)
    def kare(u,t):
        a=u<.47;K1.gor(a);K2.gor(not a)
        if a:
            q=u/.47;zs=duz([(0,8.5),(.30,3.5),(.46,2.9),(.70,-5),(1,-21)],q);w=zs+2.6;R=lambda z:1.35-.58*np.exp(-((z-w)/1.7)**2)+.06*np.exp(-((z-zs)/1.)**2);B.kare(R,lambda z:np.exp(-((z-w)/2.)**2));koy(T,(0,.1,zs),1.,(zs*.5,zs*.2,0));r_=(f+t*.30)%1;zz=19-38*r_;r=R(zz)*.72;ID.kare(np.c_[e[:,0]*r,.2+e[:,1]*.5*r,zz],.24*(np.abs(zz-zs)>1)*np.minimum(1,np.minimum(r_,1-r_)*9)+1e-4)
            for c in ct:c.location=(0,0,zs+1.35)
            kamera(lerp(29,33,q),lerp(-.20,.10,q),.03,(0,0,lerp(3.5,-3.5,q)));anc('kck',(.4,-1.2,zs))
        else:
            k=vurus_(SK,u,.012,.05);n=sum(u>=x for x in SK);ay=.16*n/3+ss(.79,.95,u)*.95;bt=u<.62
            koy(BT,(.14*k*math.sin(t*70),0,0),1. if bt else 1e-3,(0,.3,0));BT.hide_render=not bt
            for i,(o,p,y,s,r) in enumerate(PR):o.hide_render=bt;koy(o,p*(1+.0*ay)+y*ay*1.25+[.12*k*math.sin(t*60+i),0,-1.8*ay*ay],s*1.25,(r*ay).tolist())
            for i,o in enumerate(DL):
                x=[(u-(z-.055))/.055 for z in SK];x=max([y for y in x if 0<=y<=1.25] or [-1]);w=x-.09*i;s=lerp(17,4.4,w);o.hide_render=bool(w<0 or w>1 or u>.72);koy(o,(0,-1.5,0),s*(1 if w>0 else 1e-3),(0,-.75,0))
            lz=ss(.72,.78,u);LF.location=((1-lz)*4,0,-(1-lz)*12);at=float(u>.79 and math.sin(t*46)>-.3);LI.hide_render=at<.5;koy(PL,(.4,-4.4,-2.3),2.4*at+1e-3)
            kamera(lerp(38,33,ss(.47,.75,u))+5*ss(.82,1,u),lerp(.16,-.16,(u-.47)/.53),.04,(0,0,.3));anc('sok',(-2.6,-2,5.6));anc('lzr',(1.3,-5.,-5.4));anc('tas',(0,-4,0))
    return kare
class Bardak:
    """su bardağı; dol(k,t)"""
    def __init__(o,s=1.):
        o.E=bos();pr=np.array([(0,-4.6),(2.2,-4.6),(2.45,-4.4),(2.75,0),(3.05,4.6),(2.9,4.65),(2.6,0),(2.28,-4.),(0,-4.05)]);q=np.linspace(0,1,140);t=np.linspace(0,1,len(pr));p=np.c_[np.interp(q,t,pr[:,0]),np.interp(q,t,pr[:,1])];m=mat('cam','#dff4ff','#ffffff',1.5,.03,ic=.10,camsi=True,alfa=.10);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;a=ob(mesh('cam',*donel(p,90),m));a.parent=o.E;a.visible_shadow=False;pr=np.array([(0,-3.95),(2.18,-3.9),(2.5,0),(2.78,4.0),(2.7,4.02),(0,4.02)]);t=np.linspace(0,1,len(pr));p=np.c_[np.interp(q,t,pr[:,0]),np.interp(q,t,pr[:,1])];v,f=donel(p,70);o.v=v;o.i=ob(mesh('sub',v,f,mat('sub','#3ab4ff','#e8fbff',1.2,.05,ic=.28,camsi=True,alfa=.62)));o.i.parent=o.E
    def dol(o,k,t=0.,c=.06):z=lerp(-3.8,3.7,k);w=o.v.copy();w[:,2]=np.minimum(w[:,2],z+c*np.sin(w[:,0]*2+t*7)+c*np.cos(w[:,1]*2.4+t*6));upd(o.i,w)
def donel(pr,n=72):
    """(r,z) profilini döndürür"""
    pr=np.asarray(pr,float);a=np.linspace(0,2*math.pi,n,endpoint=False);v=np.stack([pr[:,:1]*np.cos(a),pr[:,:1]*np.sin(a),np.repeat(pr[:,1:],n,1)],-1).reshape(-1,3);return v,izgara(len(pr),n,True)
def v7():
    """bardağa su dolar, böbreklerden bol idrar akar; sonra ateşli, titreyen beden: acil"""
    K1=Kume();lens(36);fon();isik(1.6,1.1);B=Bardak();g=np.random.default_rng(3);ak=tek(_yolk([(0,0,16),(0,0,8),(0,0,0),(0,0,-4)],60),.55,'akn',mat('akn','#7fd0ff','#ffffff',1.2,.05,ic=.30,camsi=True,alfa=.6),16);n=70;KB=Toplu(n,mat('kbs','#e8fbff','#ffffff',1.2,.05,ic=.4,camsi=True,alfa=.4),2);kx=g.uniform(-1.7,1.7,(n,2));kf=g.random(n);K1.bitti();K2=Kume()
    def ek(G):
        M=mesane(G);HK=Halka(5,'#ff5a3a',.012,2.);AT_=isikli(1.,'#ff5a2a',.5)
        def fn(u,t,_):
            b=ss(.58,.68,u);M(t*1.6,1.6*(1-b)+.3,1.6*(1-b)+.3,lerp(.45,1.,ss(.30,.56,u)));HK.kare((3,-12,34),(t*.9)%1.6,26.,k=float(u>.62));koy(AT_,(6.4,-2,31),5.*b*(1+.12*math.sin(t*9))+1e-3)
            if u>.60:q=b*(.6+.4*math.sin(t*3));cam.location.x+=q*.30*math.sin(t*61);cam.location.z+=q*.16*math.sin(t*73+1)
        return fn
    F=govde_sahne([(0,(84,-.24,.03,(0,0,24))),(.30,(84,-.24,.03,(0,0,24))),(.54,(70,.04,.03,(0,0,22))),(.70,(150,.14,.03,(0,0,46))),(1,(128,-.08,.04,(0,0,54)))],parla={'bobrek':[(.30,.2),(.40,.8),(.56,.5),(.66,1.)],'beyin':[(.64,0),(.74,.8)]},gizle=('mide','bagirsak','karaciger'),nabiz=(1.2,2.2,.55,.68),nefes=(.3,),ten=[(0,1.,'#ffb59a'),(.58,1.,'#ffb59a'),(.70,1.7,'#ff4a2a'),(1,1.7,'#ff4a2a')],ek=ek);K2.bitti()
    def kare(u,t):
        a=u<.31;K1.gor(a);K2.gor(not a)
        if a:
            q=u/.31;k=lerp(.06,.94,ss(.02,.85,q));B.dol(k,t,.10*(1-ss(.8,1,q)));z=lerp(-3.8,3.7,k);s=1-ss(.84,.92,q);ak.scale=(s+1e-3,s+1e-3,max(.02,(16-z)/20));ak.location=(0,0,16-16*ak.scale[2]);w=(kf+t*.9)%1;KB.kare(np.c_[kx*(1-.3*w)[:,None],-3.8+(z+3.8)*(1-np.abs(2*w-1)*.9)],.16*s*np.minimum(1,np.minimum(w,1-w)*8)*(.4+kf)+1e-4);kamera(lerp(30,24,q),lerp(-.3,.1,q),.12,(0,0,lerp(1.5,.3,q)));anc('su',(1.5,-2,z-1))
        else:F(u,t)
    return kare
exec(RUN)
