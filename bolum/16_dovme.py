import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
MUR='#1b3fae';MKOY=C('#101a4e')
def mur_mat(ad='mur',ic=.16):return mat(ad,MUR,'#8fb4ff',.75,.18,ic=ic,tane=.2,tolc=2.)
def _desen():
    """birim yarıçaplı dövme deseni: halka, sekiz yaprak, noktalar"""
    a=np.linspace(0,2*math.pi,700);L=[np.c_[np.cos(a),np.sin(a)],.90*np.c_[np.cos(a),np.sin(a)],.24*np.c_[np.cos(a),np.sin(a)]];q=np.linspace(0,1,160)
    for k in range(8):
        b=k*math.pi/4;u=np.array([math.cos(b),math.sin(b)]);n=np.array([-u[1],u[0]])
        for g in(.17,-.17,.075,-.075):L.append(u*(.26+(.58 if abs(g)>.1 else .40)*q)[:,None]+n*(g*np.sin(q*math.pi)**.8)[:,None])
        c=b+math.pi/8;p=.70*np.array([math.cos(c),math.sin(c)])
        for r in(.02,.045):L.append(p+r*np.c_[np.cos(a[::12]),np.sin(a[::12])])
    for r in(.03,.07,.11):L.append(r*np.c_[np.cos(a[::6]),np.sin(a[::6])])
    return np.concatenate(L)
DES=_desen();DTR=cKDTree(DES)
def desen(x,y,cx=0.,cy=9.,R=8.,w=.030):d=DTR.query(np.c_[(np.ravel(x)-cx)/R,(np.ravel(y)-cy)/R])[0];return 1-ss_(d,w*.55,w*1.35)
def dov(b,k=1.,**a):
    """bloğun üst yüzünü dövmeler; b.dm maske, b.uc temiz renk"""
    if not hasattr(b,'dm'):b.dm=desen(b.ust.v[:,0],b.ust.v[:,1],**a);b.uc=b.ust.col.copy()
    q=(b.dm*k)[:,None] if np.ndim(k)==0 else (b.dm*k)[:,None];c=b.uc*(1-q)+MKOY*q;b.ust.renk(c);return c
def murek(n,g,x=(-9,9),y=(-.75,-.35),z=(-4.2,-1.7)):return np.c_[g.uniform(*x,n),g.uniform(*y,n),g.uniform(*z,n)]
class Mak:
    """makrofaj: saydam gövde, çekirdek, içinde mürekkep taneleri. kare(yer,t,uz,k,dol): dol 0..1 içteki mürekkep"""
    def __init__(o,r,tohum=1,n=40,renk='#d9ccff',c0='#7a52d0',alfa=.20,tane=(.07,.15)):
        o.A=akyuvar(r,renk,c0,tohum,alfa);o.r=r;g=np.random.default_rng(tohum+20);d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];o.d=d*(g.random(n)**.45*.66*r)[:,None];o.d[:,1]=-np.abs(o.d[:,1])*.75-.12*r;o.s=g.uniform(*tane,n)*r;o.n=n;o.T=Toplu(n,mur_mat(),2);o.f=g.random(n)
        [setattr(x,'hide_render',True) for x,_ in o.A[3]]
    def ic(o,p,t):return np.array(p)+o.d+.04*o.r*np.sin(t*1.3+o.d*9/o.r)
    def kare(o,p,t,uz=(0,0,0),k=0.,dol=1.,olc=1.):
        aky_kare(o.A,p,t,o.r,uz,k);o.A[0].scale=(olc,)*3
        for c in o.A[2]:c.scale=(olc,)*3
        w=np.clip((np.asarray(dol)*1.0001-o.f*(np.ndim(dol)==0))*12,0,1) if np.ndim(dol)==0 else dol;o.T.kare(np.array(p)+(o.ic(p,t)-p)*olc,o.s*w*olc+1e-4)
    def gizle(o,k):
        for x in(o.A[0],*o.A[2],o.T.o):x.hide_render=bool(k)
def akyuvar(r,renk='#cfe3ff',c0='#4f63c8',tohum=1,alfa=.55):
    v,f=kure(1,5);g=gur(v+tohum*5,1.3,.22)+gur(v+tohum*9,3.4,.07);w=v*(1+g)[:,None]*r;o=ob(mesh('aky',w,f,mat('aky',renk,'#ffffff',.85,.25,ic=.08,camsi=True,alfa=alfa,tane=.35,tolc=2./r)));cm=mesh('akc',*kure(r*.30,3),mat('akc',c0,'#d6e0ff',.6,.3,ic=.14));C_=[ob(cm) for _ in range(3)]
    gr=mesh('grn',*kure(r*.045,1),mat('grn','#ffd7f0','#ffffff',.6,.3,ic=.3));g=np.random.default_rng(tohum);return o,w,C_,[(ob(gr),g.normal(size=3)*r*.36) for _ in range(2)]
def aky_kare(A_,p,t,r,uz=(0,0,0),k=0.):
    o,w,C_,G_=A_;d=np.array(uz,float);s=w@d/r;upd(o,w*(1+.05*np.sin(w[:,[1,2,0]]*3/r+t*2.2))+d*(np.maximum(s,0)**2.2*r*k)[:,None]);o.location=p
    for i,c_ in enumerate(C_):a=i*1.1+2.2+.3*math.sin(t*.7);c_.location=Vector(np.array(p)+[r*.30*math.cos(a),r*.12,r*.30*math.sin(a)])
def v1():
    """dövmeli deriden alt derideki mürekkep dolu hücrelere"""
    lens(34);fon();isik(2.1,1.05);b=Blok(kil=False);b.kur(lambda v:v);dov(b);g=np.random.default_rng(2);P=[(-6.2,-2.7),(-3.4,-4.0),(-.6,-2.6),(2.1,-3.9),(4.6,-2.5),(7.2,-3.7),(-8.8,-4.0),(-1.6,-5.4),(5.2,-5.3),(9.8,-2.6)];M=[Mak(g.uniform(.95,1.15),i+1,26) for i in range(len(P))]
    def kare(u,t):
        for i,(m,(x,z)) in enumerate(zip(M,P)):m.kare((x+.12*math.sin(t*.8+i),-1.15,z+.10*math.sin(t+i*2)),t+i)
        z=ss(.20,.62,u);kamera(lerp(56,21,z),lerp(-.34,.16,u),lerp(.78,.04,ss(.16,.56,u)),(lerp(0,.6,z),lerp(8.,-.6,ss(.16,.56,u)),lerp(-.5,-3.1,z)));anc('huc',(2.1,-2.0,-3.6))
    return kare
def makine():
    """dövme makinesinin ucu: beş ince iğne + metal kavrama. döner (iğne kökü, kavrama kökü)"""
    I=bpy.data.objects.new('ig',None);H=bpy.data.objects.new('kav',None);[S.collection.objects.link(e) for e in(I,H)];m=mat('cel','#cfd8e6','#ffffff',.8,.12,ic=.10);m.node_tree.nodes['P'].inputs['Metallic'].default_value=.7;q=np.linspace(0,1,40)
    for x,y in((-.42,0),(-.21,-.12),(0,0),(.21,-.12),(.42,0)):o=tek(np.c_[0*q+x*(1-.25*np.exp(-q*5)),0*q+y,q*14],.095*np.minimum(1,q*7+.05),'ign',m,12);o.parent=I
    k=et('kvr','#39424f','#1c222b','#b8d4ff',.7,.25,ic=.05,lek=.5,tb=.1,coat=1.);z=np.linspace(0,1,120);R=np.interp(z,[0,.02,.10,.16,.20,.9,1],[.72,.86,1.10,1.55,1.75,1.85,1.8])*(1+.05*(np.sin(z*110)>0)*(z>.22)*(z<.8));o=tek(np.c_[0*z,0*z,3.4+z*18],R,'kvr',k,48);o.parent=H;h=tek(np.c_[0*z,0*z,8.6+z*.7],1.95+0*z,'hlk',mat('hlk','#ff9a3c','#fff0c0',.8,.2,ic=.4),40);h.parent=H;return I,H
def v2():
    """iğne demeti hızla delip mürekkebi alt deriye bırakır"""
    lens(34);fon();isik(2.1,1.05);b=Blok(kil=False);I,H=makine();g=np.random.default_rng(5);n=520;T_=Toplu(n,mur_mat(),2);K0=murek(n,g,(-9.5,6.4),(-1.0,-.45),(-3.9,-1.9));K0[:,2]+=.35*np.sin(K0[:,0]*3);s=g.uniform(.07,.16,n);DM=Toplu(26,mur_mat('dm',.2),2);df=np.arange(26)/26;dm0=ss_(np.abs(b.ust.v[:,1]-.6),.55,.30);yy=b.ust.v[:,0]
    def kare(u,t):
        x=lerp(-9.5,6.2,ss(.02,.92,u)*.4+u*.6);ph=t*5.2;v=.5-.5*math.cos(2*math.pi*ph);der=-3.5*v+1.5*(1-v);ba=.22*ss_(np.array(der),0,-1.5);f=ezme(float(ba),R=.7,der=1.6,lam=2.5,yan=.5)
        b.kur(lambda w:f(w-[x,0,0])+[x,0,0]);I.location=(x,-.55,der);H.location=(x,-.55,.8+.25*v);q=(dm0*(1-ss_(yy,x-.3,x+.2)))[:,None];b.ust.renk(b.ust.col*(1-q)+MKOY*q)
        ya=np.clip((x-.1-K0[:,0])*1.4,0,1);P=K0.copy();P[:,2]=-2.6*(1-ya)+K0[:,2]*ya;P[:,0]=x*(1-ya)+K0[:,0]*ya;T_.kare(P+.05*np.sin(t*1.5+K0*7),s*ya**.5*(K0[:,0]<x)+1e-4);w=(df+t*1.1)%1;DM.kare(np.c_[x+.45*np.sin(df*40),-.8+.1*np.cos(df*31),der+3.4*(1-w)],.13*np.sin(w*math.pi)**.5+1e-4)
        z=ss(.34,.66,u);kamera(lerp(38,23,z),lerp(-.34,.12,u),lerp(.26,.07,z),(lerp(x*.75,x-2.6,z),0,lerp(1.6,-1.7,z)));anc('alt',(x-3.2,-1.1,-3.))
    return kare
def v8():
    """üst derideki mürekkep pullarla dökülür, alttaki kalır"""
    lens(34);fon();isik(2.1,1.05);b=Blok(kil=False);b.kur(lambda v:v);g=np.random.default_rng(4);n1,n2=300,420;K1=murek(n1,g,(-8.5,8.5),(-.62,-.35),(-.95,-.12));K2=murek(n2,g,(-8.5,8.5),(-1.0,-.45),(-4.2,-1.9));A1=Toplu(n1,mur_mat('m1',.22),2);A2=Toplu(n2,mur_mat('m2',.12),2);s1,s2=g.uniform(.07,.13,n1),g.uniform(.07,.16,n2)
    c0=dov(b,1.,cy=8.,R=7.5);bol=(ss_(gur(b.ust.v*[1,1,0],.5,1.6)+.1,-.25,.5)*.55)
    F=[];k=13;nn=34;a=np.linspace(-1,1,nn);X,Y=np.meshgrid(a,a,indexing='ij');r=np.power(np.abs(X)**2.6+np.abs(Y)**2.6,1/2.6);sq=np.maximum(np.abs(X),np.abs(Y))/np.maximum(r,1e-6);m=vet('#fff0dc',.5,.5,.10,.10,3.,.2)
    for i in range(k):
        cx=-8.4+16.8*(i+.5)/k+g.uniform(-.3,.3);cy=.6+(i%3)*2.6+g.uniform(0,.8);w=g.uniform(1.1,1.6);x=(X*sq*w*(1+.10*np.sin(4*Y+i))).ravel();y=(Y*sq*w*(1+.10*np.sin(5*X+i))).ravel();de=desen(x+cx,y+cy,cy=8.,R=7.5);c=C('#f0cfae')*(1-de[:,None]*.85)+MKOY*de[:,None]*.85;F.append((ob(mesh('pul',np.c_[x,y,0*x],izgara(nn,nn),m,col=c)),np.array([cx,cy,.10]),x,y,w,g.uniform(.34,.70),g.uniform(-1,1,3)))
    fi=np.argmin(np.abs(K1[:,0][:,None]-np.array([f[1][0] for f in F])[None]),1)
    def kare(u,t):
        T_=[];P=K1.copy();S1=s1.copy()
        for i,(o,p,x,y,w,u0,d) in enumerate(F):
            c=ss(u0-.12,u0+.06,u);q=max(0,(u-u0))*N/30;kv=.16*ss(.0,.2,u)+1.0*c;R2=(x*x+y*y)/w**2;z=kv*.75*R2*w*.6+.05*np.sin(x*4+i);upd(o,np.c_[x*(1-.25*kv*R2*.6),y*(1-.20*kv*R2*.6),z]);h=1.3*c+1.0*q**1.2;yer=p+np.array([d[0]*1.4*q+.5*math.sin(t*1.7+i)*min(1,q),-1.2*c-.7*q,h]);o.location=yer;o.rotation_euler=(d[1]*.7*q,d[2]*.8*q+.12*c,d[0]*.5*q)
            j=fi==i;yk=np.clip((q*1.8+c-.35-g_[j]*.6),0,1);P[j]=K1[j]*(1-yk)[:,None]+(yer+np.c_[(K1[j,0]-p[0])*.8,-.4+0*K1[j,0],.15+.3*g_[j]])*yk[:,None]
        A1.kare(P,S1);A2.kare(K2+.04*np.sin(t*1.2+K2*7),s2);q=((1-ss(.34,.85,u))*bol)[:,None];b.ust.renk(c0*(1-.45*q)+C('#c98a5c')*.45*q)
        z=ss(.30,.60,u);kamera(lerp(19,31,z),lerp(-.28,.24,u),lerp(.12,.24,z),(0,0,lerp(-1.6,1.7,z)));anc('ust',(1.6,-.7,-.5));o=F[7][0].location;anc('pul',(o.x,o.y,o.z+.3))
    g_=np.random.default_rng(8).random(n1);return kare
def v3():
    """makrofajlar gelir, mürekkep tanelerini yutar"""
    lens(34);fon();isik(1.7,1.05);dip(230,6.);g=np.random.default_rng(3);R=[3.7,3.2];M=[Mak(R[0],2,1,alfa=.24),Mak(R[1],5,1,'#cfe0ff','#4f6ac8',alfa=.24)];[m.T.o.__setattr__('hide_render',True) for m in M];n=54;K0=np.array(sec(n,((-6.8,6.8),(-1.6,1.4),(-11,11)),1.55));n=len(K0);s=g.uniform(.30,.58,n);T_=Toplu(n,mur_mat(ic=.22),3);BA=[np.array([-13.,0,13.]),np.array([13.,.6,-13.])];SO=[np.array([-1.6,0,3.6]),np.array([1.9,.4,-4.2])];hu=np.argmin([np.linalg.norm(K0-q,axis=1) for q in SO],0);uz_=np.array([np.linalg.norm(K0[i]-BA[hu[i]]) for i in range(n)]);sr=np.zeros(n)
    for h in(0,1):j=np.flatnonzero(hu==h);sr[j[np.argsort(uz_[j])]]=np.linspace(0,1,len(j))
    d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];d[:,1]=-np.abs(d[:,1])*.7-.1;d*=(g.random(n)**.5*.60)[:,None];Z0=.30+.60*sr
    def kare(u,t):
        P=K0+.18*np.sin(t*1.1+K0*3);yer=[]
        for h,m in enumerate(M):
            q=ss(.14,.62,u);p=BA[h]*(1-q)+SO[h]*q+np.array([.8*math.sin(t*1.3+h*2)*(1-.4*q),0,.8*math.cos(t*1.1+h)]);yer.append(p);j=np.flatnonzero((hu==h)&(Z0>u-.02));hd=K0[j[np.argmin(Z0[j])]] if len(j) else p+[1,0,0];e=hd-p;e=e/(np.linalg.norm(e)+1e-6);m.kare(p,t+h*3,e,(.45+.35*math.sin(t*3.2+h)) if len(j) and u>.12 else .1,0.)
        q=ss_(np.full(n,u),Z0-.05,Z0+.05)[:,None];Y=np.array(yer)[hu]+d*np.array(R)[hu][:,None];T_.kare(P*(1-q)+Y*q,s*(1-.22*q[:,0]))
        kamera(lerp(26,30,u),lerp(-.30,.22,u),lerp(.10,.03,u),(0,0,0));anc('mur',K0[int(np.argmin(np.linalg.norm(K0-[2.5,-1,1.],axis=1)))]);anc('mak',yer[0]+[0,-R[0],0])
    return kare
def v4():
    """enzimler mürekkebi parçalayamaz; hücreler deseni oluşturur"""
    lens(34);fon();isik(1.9,1.05);dip(420,18.,s=7.);[setattr(x,'location',(0,0,-80)) for x in S.collection.objects if x.name.startswith(('ko','ard'))];R=6.;g=np.random.default_rng(7);M=Mak(R,3,52,alfa=.18,tane=(.075,.15));EN=[(ob(protein('enz','#ffb84a',.62,i%3+1,.4)),g.integers(0,52),g.random(),g.normal(size=3)) for i in range(20)]
    # desen: büyük hücre dış halkanın üst noktasında
    OL=95.;ilk=DES[np.argmin(np.abs(DES[:,0])+np.abs(DES[:,1]-1.))]*OL;a_=np.linspace(0,2*math.pi,900);q_=np.linspace(0,1,260);DD=[np.c_[np.cos(a_),np.sin(a_)],.20*np.c_[np.cos(a_),np.sin(a_)]]+[np.array([math.cos(k*math.pi/4),math.sin(k*math.pi/4)])*(.22+.66*q_)[:,None]+np.array([-math.sin(k*math.pi/4),math.cos(k*math.pi/4)])*(h_*np.sin(q_*math.pi)**.8)[:,None] for k in range(8) for h_ in(.19,-.19)];DD=np.concatenate(DD);p=DD[g.permutation(len(DD))]*OL;S_=[ilk]
    for x in p:
        if min(np.hypot(*(x-y)) for y in S_)>4.2:S_.append(x)
    S_=np.array(S_)[1:]-ilk;S_=S_[np.hypot(S_[:,0],S_[:,1])>9.];v,f=kure(1,4);hm=mat('hc','#cdbcff','#ffffff',.9,.25,ic=.10,camsi=True,alfa=.38);HM=[mesh('hc',v*(1+gur(v+i*4,1.3,.22))[:,None]*2.45,f,hm) for i in range(4)];HC=[ob(HM[i%4],(x,1.5*math.sin(i*3),z),(i,i*2,i*3)) for i,(x,z) in enumerate(S_)];nk=7;kk=g.normal(size=(len(S_),nk,3))*[.85,.6,.85];ks=g.uniform(.65,1.15,(len(S_),nk)).ravel();TK=Toplu(len(S_)*nk,mur_mat('mk',.20),2);yer=np.repeat(np.array([o.location for o in HC]),nk,0)+kk.reshape(-1,3)-[0,1.2,0]
    def kare(u,t):
        M.kare((0,0,0),t);I=M.ic((0,0,0),t)
        for i,(o,h,f_,e) in enumerate(EN):
            c=(f_+t*.45)%1;e=e/np.linalg.norm(e)*[1,.4,1];h2=(h+int(f_+t*.45)*7)%52;b=abs(math.cos(c*math.pi));w=I[h2]+e*(M.s[h2]+.55+1.9*(1-b))+[0,-.5,0];o.location=Vector(w);o.rotation_euler=(t*1.3+i,t+i,0);o.scale=(min(1,8*c*(1-c))+1e-3,)*3
        TK.kare(yer+.15*np.sin(t+yer),ks);z=ss(.42,.92,u);kamera(math.exp(lerp(math.log(23),math.log(385),z)),lerp(-.26,.10,u),lerp(.08,.0,u),(0,0,lerp(0,-OL,z)));anc('hap',(2.4,-4,1.4))
    return kare
def v5():
    """dolu hücre ölür, mürekkep saçılır, yandaki hücre yutar"""
    lens(34);fon();isik(1.7,1.05);dip(230,7.);g=np.random.default_rng(6);A,B=Mak(3.6,3,44,alfa=.20),Mak(3.5,5,1,'#c8f0e4','#2c9a84',alfa=.22);C2=Mak(3.0,8,1,'#cfe0ff','#4f6ac8',alfa=.22);[setattr(x.T.o,'hide_render',True) for x in(A,B,C2)];pa=np.array([-1.0,0,4.4]);n=44;T_=Toplu(n,mur_mat(ic=.22),3);d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];sac=pa+d*g.uniform(3.,6.4,(n,1))*[1,.5,1];sr=np.argsort(np.argsort(np.linalg.norm(sac-[4.4,0,-5.6],axis=1)))/n;Z0=.50+.36*sr;nb=60;zd=g.normal(size=(nb,3));zd/=np.linalg.norm(zd,axis=1)[:,None];ZR=Toplu(nb,mat('zr','#d9ccff','#ffffff',.9,.25,ic=.12,camsi=True,alfa=.22),2);zs=g.uniform(.25,.65,nb);e=g.normal(size=(n,3));e/=np.linalg.norm(e,axis=1)[:,None];e[:,1]=-np.abs(e[:,1])*.7-.1;e*=(g.random(n)**.5*.60*3.5)[:,None]
    def kare(u,t):
        o=ss(.14,.26,u);tit=.10*math.sin(t*22)*ss(.08,.2,u)*(1-o);A.kare(pa+[tit,0,0],t,(0,0,0),0,0.,(1-.28*ss(.04,.20,u))*(1-o)+1e-3);A.gizle(o>.97);w=ss(.18,.42,u);ZR.kare(pa+zd*(2.4+4.6*w*(.5+zs))[:,None],zs*1.3*ss(.16,.22,u)*(1-ss(.34,.62,u))+1e-4)
        q=ss(.30,.72,u);pb=np.array([10.5,0,-13.])*(1-q)+np.array([1.4,0,-.6])*q+[.3*math.sin(t*1.2),0,.3*math.cos(t)];j=np.flatnonzero(Z0>u);hd=sac[j[np.argmin(Z0[j])]] if len(j) else pb+[1,0,0];y=(hd-pb)/(np.linalg.norm(hd-pb)+1e-6);B.kare(pb,t,y,(.5+.3*math.sin(t*3)) if len(j) and u>.3 else .08,0.);C2.kare((-9.+.3*math.sin(t),2.,-8.5),t+4)
        P0=A.ic(pa+[tit,0,0],t);k=ss_(np.full(n,u),.18+.05*A.f,.40+.05*A.f)[:,None];P=P0*(1-k)+(sac+.2*np.sin(t+sac*3))*k;y2=ss_(np.full(n,u),Z0-.05,Z0+.05)[:,None];T_.kare(P*(1-y2)+(pb+e)*y2,A.s*.95)
        kamera(lerp(29,30,u),lerp(-.28,.22,u),lerp(.08,.04,u),(0,0,lerp(1.6,-.2,u)));anc('olu',pa+[0,-3,0]);anc('yen',pb+[0,-3.4,-1.])
    return kare
def v9():
    """lazer vuruşları mürekkebi ufalar, lenf damarı kırıntıları taşır"""
    lens(34);fon();isik(1.9,.95);b=Blok(kil=False,damar=False);b.kur(lambda v:v);dov(b,1.);g=np.random.default_rng(9);nk=13;KX=np.linspace(-7.6,7.6,nk)+g.uniform(-.2,.2,nk);KZ=-2.8+.7*np.sin(np.arange(nk)*2.1);SR=[.20,.30,.40,.50];kv=np.arange(nk)%4;m_=34;n=nk*m_;kb=np.repeat(np.arange(nk),m_);d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];ic=d*(g.random(n)**.4*.42)[:,None];s=g.uniform(.13,.21,n);f=g.random(n);T_=Toplu(n,mur_mat(ic=.24),2);K0=np.c_[KX,0*KX-1.0,KZ]
    x=np.linspace(-19,19,120);LY=lambda x:np.c_[x,0*x-1.15,-6.0+.35*np.sin(x*.4)];LD=tek(LY(x),.95*(1-.22*np.abs(np.sin(x*.55))**6),'lnf',mat('lnf','#8fe0a0','#f0fff0',.9,.2,ic=.12,camsi=True,alfa=.30),24);LD.visible_shadow=False
    IS=[ob(mesh('is',*boru([np.array([[0,0,0],[0,0,12.],[0,0,24.]])],r_,24),mt)) for r_,mt in((.34,mat('is1','#7dff9a','#ffffff',.9,.3,ic=3.2)),(1.0,parla_mat('#3dff7a',1.6)))];PA=ob(mesh('pa',*kure(1.8,3),parla_mat('#c8ffd0',4.)));TA=np.array(SR)
    def kare(u,t):
        ts=(u-TA[kv][kb])*N/30;q=np.clip(ts*1.7-f*.1,0,1);q=1-(1-q)**3;sac=ic*(1+3.0*q)[:,None]+np.c_[0*q,-.2*q,0*q];P=K0[kb]+sac;g2=np.clip((ts-.5-1.8*f)/1.5,0,1);g2=g2*g2*(3-2*g2);L0=LY(P[:,0])+np.c_[0*f,-.0*f,.5*(f-.5)];P=P*(1-g2)[:,None]+L0*g2[:,None];ak=np.maximum(0,ts-2.-1.8*f)*3.4;P[:,0]+=ak;j=g2>=1;P[j]=np.c_[P[j,0],LY(P[j,0])[:,1:]+np.c_[.25*np.sin(f[j]*40),.45*np.sin(f[j]*23)]];T_.kare(P,s*(1-.50*q)*(P[:,0]<17)+1e-4)
        k=-1
        for i,a in enumerate(SR):
            if a-.012<=u<a+.085:k=i
        fl=0.
        if k>=0:
            w=(u-SR[k]+.012)*N/30;j=np.flatnonzero(kv==k);c=j[min(len(j)-1,int(w/.18))];fz=(w%.18)/.18;fl=math.exp(-fz*2.2) if w/.18<len(j) else 0
            for o in IS:o.location=(KX[c],-1.0,KZ[c]);o.scale=(fl+1e-3,fl+1e-3,1)
            PA.location=(KX[c],-1.4,KZ[c]);PA.scale=(1.2*fl+1e-3,)*3
        for o in(*IS,PA):o.hide_render=bool(fl<.05)
        dov(b,1-.80*ss(.18,.9,u));z=ss(.44,.72,u);kamera(lerp(29,36,z),lerp(-.30,.20,u),lerp(.12,.34,z),(0,lerp(0,2.,z),lerp(-1.6,-1.8,z)));anc('lazer',(KX[4],-1.,3.6))
    return kare
def v6():
    """köpük ve ılık su; pullar yerinde kalır"""
    lens(34);fon(renk='#123a5c');isik(2.1,.95);b=Blok(kil=False);b.kur(lambda v:v);b.uc=b.ust.col.copy();c0=dov(b).copy();g=np.random.default_rng(2);kb=(ss_(gur(b.ust.v*[1,1,0],.9,1.7),.28,.55)*ss_(np.hypot(b.ust.v[:,0],b.ust.v[:,1]-9),9.5,7.5))[:,None];c1=c0*(1-.55*kb)+C('#b8764a')*.55*kb;b.ust.renk(c1);n=1500;a=g.uniform(0,2*math.pi,n);r=9.2*g.random(n)**.5;s=g.uniform(.16,.62,n)*(1.15-.05*r);K_=np.c_[r*np.cos(a),np.maximum(9+r*np.sin(a),.35),s*.55+g.random(n)*1.5*np.exp(-(r/6.5)**4)];T_=Toplu(n,mat('kp','#d2e4f0','#ffffff',.6,.12,ic=.0,camsi=True,alfa=.30),3);f=g.random(n)
    F=Film('#8fd4ff',.26);D=Toplu(90,mat('sd','#cfeeff','#ffffff',1.1,.04,ic=.35),3);dx,dy,df=g.uniform(-9,9,90),g.uniform(.5,17,90),g.random(90)
    def kare(u,t):
        k=np.clip(ss(.0,.20,u)*1.6-f*.6,0,1);su=ss(.42,.52,u);yk=np.clip((u-.42)*N/30*1.1-f*.7,0,3.);P=K_.copy();P[:,0]+=.7*np.sin(t*2.6+f*2)*(1-su)+5.5*yk**1.6;P[:,1]+=.5*np.cos(t*2.6+f*2)*(1-su);P[:,2]*=(1-.5*np.minimum(1,yk));T_.kare(P,s*k*(1-ss_(yk,.6,2.))*(1+.06*np.sin(t*3+f*9))+1e-4)
        h=.30*ss(.30,.48,u)*(1-ss(.68,.90,u));F.kur(lambda X,Y:h*(1+.45*np.sin(X*.8-t*5+.5*np.sin(Y*.6)))-.02*(h<.01));F.o.hide_render=bool(h<.012);w=np.clip((u-.40)*N/30-df*2.6,0,9);z=13-26*w;D.kare(np.c_[dx+2*w,dy,np.maximum(z,.3)],.22*(z>.3)*(w>0)+.20*(u>.72)*(df<.45)*ss(.72,.84,u)+1e-4)
        kamera(lerp(39,33,u),lerp(-.34,.26,u),lerp(.52,.66,u),(0,7.4,.2));anc('kop',(2.2,6.,1.8))
    return kare
def v7():
    """kızarıklık dövmeden taşıp yayılır, zonklar"""
    lens(34);fon();isik(2.0,1.);b=Blok(kil=False);b.uc=b.ust.col.copy();c0=dov(b).copy();kz=C('#d0202a');P3=(b.ust,b.ep,b.kol,b.on);RR=[np.hypot(p.v[:,0],(p.v[:,1]-9)*(p is b.ust)) for p in P3];nz=[gur(p.v*[1,1,0] if p is b.ust else p.v,.35,2.6) for p in P3];g=np.random.default_rng(3);n=130;v,f=kure(1,2);T_=Toplu(n,mat('mk','#9be04a','#f4ffd8',.9,.25,ic=.32),3);q0=np.c_[g.uniform(-8,8,n),g.uniform(-1.05,-.5,n),g.uniform(-5.2,-.7,n)];mf=np.abs(q0[:,0])/9*.6+.3*g.random(n);H_=[ob(mesh('hl',*boru([np.array([[math.cos(a),math.sin(a),0] for a in np.linspace(0,2*math.pi,90)])],.022,8),parla_mat('#ff5a3c',2.2))) for _ in range(3)]
    def kare(u,t):
        yk=ss(.04,.80,u);z=.90+.10*math.sin(t*6.5);G_=lerp(4.5,15.,yk);h=.9*yk*z
        def fn(w):
            o=w.copy();x,y=w[:,0],w[:,1];k=np.exp(-(np.abs(x)/9.5)**3)*np.exp(-((y-7)/9.5)**4*(y>7));o[:,2]+=h*k*(1-ss_(-w[:,2],2.,10.));return o
        b.kur(fn)
        for p,r,n_ in zip(P3,RR,nz):q=(.80*z*(1-ss_(r+n_,G_-3.2,G_+1.2))*(1-ss_(-p.v[:,2],5,9)))[:,None]*ss(0,.12,u);c=c0 if p is b.ust else p.col;p.renk(c*(1-q)+(c*.25+kz*.75)*q if p is not b.ust else c*(1-q*(1-.75*b.dm[:,None]))+kz*q*(1-.75*b.dm[:,None]))
        T_.kare(fn(q0)+.12*np.sin(t*2+q0*5),(.12+.10*np.sin(q0[:,0]*31)**2)*np.clip((u*1.5-mf)*6,0,1)+1e-4)
        for i,o in enumerate(H_):q=(t*.55+i/3)%1;o.location=(0,9,h+.35);o.scale=(6+9*q,6+9*q,1);o.hide_render=bool(q>.88 or u<.12 or 9-(6+9*q)<-.0 and False)
        kamera(lerp(47,41,u),lerp(-.30,.24,u),lerp(.56,.44,u),(0,5.5,lerp(-.8,-.4,u)));anc('kiz',(4.6,6.,h+.4))
    return kare
def v11():
    """iğne acısı koldan beyne; sempatik sinir kalbe"""
    return govde_sahne([(0,(66,.30,.03,(25,0,28))),(.10,(74,.22,.03,(23,0,32))),(.32,'beyin'),(.46,'beyin'),(.66,'kalp'),(1,(46,-.06,.03,(1,-1,49)))],yara='kol',yarak=[(0,1),(.4,1),(.6,.3)],sinyal=[('kol',.04,.30),('beyin>kalp',.46,.64)],parla={'beyin':[(.24,0),(.34,1),(.6,.5)],'omurilik':[(.10,0),(.24,.7),(.8,.3)],'kalp':[(.60,0),(.70,.9)]},nabiz=(1.1,2.3,.58,.72),damar={'atar':[(.62,1.),(.82,1.22)]})
DUG=np.array([14.6,-2.6,55.])
def lenf(G):
    """koldan koltukaltına lenf damarı + düğümler; karaciğerde mürekkepli temizlik hücreleri"""
    g=np.random.default_rng(4);p=_yolk([(27.6,-4.6,22),(26.6,-4.4,28),(24.6,-3.6,36),(22.2,-3.4,44),(18.6,-3.4,51),tuple(DUG)],200);p2=_yolk([(28.6,-3.6,20),(27.8,-2.8,29),(25.2,-2.2,38),(21.6,-2.4,48),tuple(DUG+[.8,.6,.6])],200);p3=_yolk([tuple(DUG),(11,-1.,60),(6.5,-1.5,62.5),(2.4,-1.6,60)],200);m=mat('lnf','#58d07a','#eaffea',.9,.2,ic=.22,camsi=True,alfa=.42);z=np.linspace(0,1,200)
    for q in(p,p2,p3):o=tek(q,.50*(1-.30*np.abs(np.sin(z*46))**8),'lnf',m,14);o.visible_shadow=False
    dm=et('dug','#8fe08a','#3f9a4a','#f0ffe0',.7,.26,ic=.16,lek=.8,tb=.25,to=2.);v,f=kure(1,5);w=v*[1.5,1.2,2.2];w[:,0]+=.42*np.exp(-(v[:,2]/.5)**2);DU=[ob(mesh('dug',w*s,f,dm),DUG+np.array(e)) for s,e in((1.,(0,0,0)),(.6,(2.4,.4,3.)),(.55,(-1.8,.8,3.6)),(.5,(2.,.4,-3.2)))]
    n=170;T_=Toplu(n,mur_mat('ml',.45),2);F=g.random(n);YL=[p,p2];yi=np.arange(n)%2;ku=g.normal(size=(n,3));ku/=np.linalg.norm(ku,axis=1)[:,None];ku=ku*[1.4,1.1,2.]*(g.random(n)**.4)[:,None];ku[:,1]=-np.abs(ku[:,1])-.55;s=g.uniform(.17,.32,n)
    kv=np.array([x.co[:] for x in G.O['karaciger'][0].data.vertices]);on=np.flatnonzero((kv[:,1]<-3.2)&(kv[:,2]>35));i=g.choice(on,34,False);KP=kv[i]+[0,-.15,0];KH=Toplu(34,mat('kup','#ffd9a8','#ffffff',.9,.25,ic=.30,camsi=True,alfa=.5),3);KM=Toplu(34*4,mur_mat('mk2',.5),2);ko=g.normal(size=(34,4,3))*.26;ko[...,1]-=.30;kf=g.random(34)
    def kare(u,t,G):
        c=np.clip((u-.02-.34*F)/.20,0,1);P=np.array([YL[a][int(x*199)] for a,x in zip(yi,c)])+np.c_[.22*np.sin(F*40),-.30+0*F,.22*np.cos(F*55)];q=ss_(c,.93,1.)[:,None];P=P*(1-q)+(DUG+ku)*q;T_.kare(P,s*(c>0)+1e-4);k=1+.14*ss(.24,.50,u)
        for o in DU:o.scale=(k,)*3
        a=np.clip((ss(.62,.90,u)*1.6-kf*.6),0,1);KH.kare(KP,.62*a+1e-4);KM.kare((KP[:,None]+ko).reshape(-1,3),.17*np.repeat(a,4)+1e-4)
    return kare
def v12():
    """mürekkep lenfle koltukaltı düğümüne; karaciğer (fare)"""
    return govde_sahne([(0,(56,.34,.03,(26,-1,28))),(.24,(50,.10,.03,(19,-1,48))),(.34,(40,.0,.02,(15,-1,55))),(.50,(40,-.04,.02,(15,-1,55))),(.70,(50,-.36,.03,(-3,0,41))),(1,(40,-.24,.03,(-4,0,41)))],parla={'karaciger':[(.56,0),(.72,.35),(1,.2)]},capa={'lenf':tuple(DUG+[0,-1.6,0])},ek=lenf)
DVM=np.array([-7.4,0,53.])
def ter_dov(G):
    """terleyen gövde; dövmeli yama az terler"""
    from scipy.interpolate import LinearNDInterpolator
    j=np.flatnonzero((G.vb[:,1]<-1.2)&(G.vb[:,2]>34)&(G.vb[:,2]<70)&(np.abs(G.vb[:,0])<17));Y=LinearNDInterpolator(G.vb[j][:,[0,2]],G.vb[j,1]);R=5.2;q=DES*R+DVM[[0,2]];g=np.random.default_rng(6);y=Y(q);k=np.isfinite(y);q,y=q[k],y[k];T_=Toplu(len(q),mat('dv','#3a6cff','#cfe0ff',.8,.3,ic=.75),1);T_.kare(np.c_[q[:,0],y-.12,q[:,1]],.115)
    n=620;P=np.c_[g.uniform(-15.5,15.5,n),g.uniform(38,66,n)];y=Y(P);k=np.isfinite(y);P,y=P[k],y[k];ic=np.hypot(P[:,0]-DVM[0],P[:,1]-DVM[2])<R*1.08;tut=~ic|(g.random(len(P))<.30);P,y,ic=P[tut],y[tut],ic[tut];n=len(P);f=g.random(n);r=g.uniform(.22,.46,n)*np.where(ic,.65,1);D=Toplu(n,mat('ter','#cfeeff','#ffffff',1.1,.05,ic=.5,camsi=True,alfa=.45),3)
    p=_yolk([(0,.5,80),(0,-1.,70),(-1.5,-5.,64),(-4,-8.4,58)],160);p2=p*[-1,1,1];A_=Akis([p,p2],'#7fe8ff',90,.62,.55,2.6,5)
    def kare(u,t,G):
        A_.kare(t,1. if .16<u<.62 else 0.,.8,bas=np.clip((u-.18)/.2,0,1),olc=.8);w=(f+t*.16)%1;z=P[:,1]-2.4*np.maximum(0,w-.55);D.kare(np.c_[P[:,0],y-.22,z],r*np.sin(w*math.pi)**.6*np.clip(ss(.38,.62,u)*1.7-f*.7,0,1)+1e-4)
    return kare
def v13():
    """terleme emri; dövmeli deri daha az terler"""
    h=(32,-.42,.06,(0,-1,82));return govde_sahne([(0,(46,-.5,.08,(0,0,83))),(.12,h),(.28,h),(.52,(66,-.16,.03,(-1,0,54))),(1,(46,-.30,.04,(-4.5,-2,53)))],parla={'hipotalamus':[(0,.2),(.12,1.3),(.4,.5)],'beyin':[(0,.2),(.2,0)]},ten=[(0,1.,'#ffb59a'),(.34,1.5,'#ff7a3c'),(1,1.7,'#ff7a3c')],capa={'dovme':(DVM[0],-10,DVM[2]+1)},nabiz=(1.2,),ek=ter_dov)
exec(RUN)
