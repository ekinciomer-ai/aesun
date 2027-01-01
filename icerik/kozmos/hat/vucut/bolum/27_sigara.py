import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
MK,AN='#e8603a','#ffd24a'
class Kume:
    """arada yaratılan nesneleri toplar; gor(k) hepsini açar/kapatır (iki dünyalı sahneler)"""
    def __init__(o):o.once=set(x.name for x in S.objects);o.L=[]
    def bitti(o):o.L=[x for x in S.objects if x.name not in o.once and x.type in('MESH','CURVE','LIGHT') and not x.hide_render];return o
    def gor(o,k):
        for x in o.L:x.hide_render=not k
def akyuvar(r,renk='#cfe3ff',c0='#4f63c8',tohum=1,alfa=.55):
    v,f=kure(1,5);g=gur(v+tohum*5,1.3,.22)+gur(v+tohum*9,3.4,.07);w=v*(1+g)[:,None]*r;o=ob(mesh('aky',w,f,mat('aky',renk,'#ffffff',.85,.25,ic=.08,camsi=True,alfa=alfa,tane=.35,tolc=2./r)));cm=mesh('akc',*kure(r*.30,3),mat('akc',c0,'#d6e0ff',.6,.3,ic=.14));C_=[ob(cm) for _ in range(3)]
    gr=mesh('grn',*kure(r*.045,1),mat('grn','#ffd7f0','#ffffff',.6,.3,ic=.3));g=np.random.default_rng(tohum);return o,w,C_,[(ob(gr),g.normal(size=3)*r*.36) for _ in range(2)]
def aky_kare(A_,p,t,r,uz=(0,0,0),k=0.):
    o,w,C_,G_=A_;d=np.array(uz,float);s=w@d/r;upd(o,w*(1+.05*np.sin(w[:,[1,2,0]]*3/r+t*2.2))+d*(np.maximum(s,0)**2.2*r*k)[:,None]);o.location=p
    for i,c_ in enumerate(C_):a=i*1.1+2.2+.3*math.sin(t*.7);c_.location=Vector(np.array(p)+[r*.30*math.cos(a),r*.12,r*.30*math.sin(a)])
def birlestir(p):
    """[(v,f)] -> tek (v,f), üçgen/dörtgen karışık"""
    V_=[];F_=[];b=0
    for v,f in p:V_.append(v);F_+=[tuple(int(i) for i in x) for x in np.asarray(f)+b];b+=len(v)
    return np.concatenate(V_),F_
def fib(n):i=np.arange(n)+.5;a=np.arccos(1-2*i/n);b=math.pi*(1+5**.5)*i;return np.stack([np.cos(b)*np.sin(a),np.sin(b)*np.sin(a),np.cos(a)],-1)
def mikrop(R=1.,n=44,renk=MK,uc=AN):
    """dikenli mikrop: gövde + uçları topuzlu dikenler; döner (nesne, diken yönleri)"""
    E=bpy.data.objects.new('mkr',None);S.collection.objects.link(E);v,f=kure(1,5);o=ob(mesh('gvd',v*(1+gur(v,2.6,.10)+gur(v+4,7,.03))[:,None]*R,f,et('gvd',renk,'#b8302a','#ffd8c0',.7,.28,ic=.10,lek=1.2/R,tb=.3,to=2.4/R)));o.parent=E;D=fib(n);P=np.stack([D*R*.95,D*R*1.12,D*R*1.30],1);p=ob(mesh('dkn',*tupler(P,.050*R,8),mat('dkn','#ffc89a','#ffffff',.7,.3,ic=.12)));p.parent=E;kv,kf=kure(1,2);t=ob(mesh('uc',*birlestir([(kv*(.13*R)+d*R*1.33,kf) for d in D]),mat('uc',uc,'#fff4d0',.8,.22,ic=.28)));t.parent=E;return E,D
def duman_mat(renk='#a89c92',op=.34,g=.62):
    """yumuşak duman topu: kenarı saydam, ortası yarı örtücü"""
    m=parla_mat(renk,g);n=m.node_tree.nodes;L=m.node_tree.links;mx=[x for x in n if x.type=='MIX_SHADER'][0];s=mx.inputs[0].links[0].from_socket;k=n.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=op;k.name='OP';L.new(s,k.inputs[0]);L.new(k.outputs[0],mx.inputs[0]);return m
class Duman:
    """n duman topu, içinde koyu zerreler. kare(P (n,3), s (n,))"""
    def __init__(o,n,op=.34,renk='#b0a498',tane=5,tohum=3):
        S.cycles.transparent_max_bounces=32;g=np.random.default_rng(tohum);o.n=n;o.A=Toplu(n,duman_mat(renk,op),3);o.t=tane;o.e=g.normal(0,.42,(n*tane,3));o.r=g.uniform(.03,.085,n*tane);o.B=Toplu(n*tane,mat('zer','#2c2622','#c8b8a0',.5,.6,ic=.03),1)
    def kare(o,P,s):
        P=np.asarray(P);s=np.broadcast_to(np.asarray(s,float),(o.n,));o.A.kare(P,s);o.B.kare(np.repeat(P,o.t,0)+o.e*np.repeat(s,o.t)[:,None],o.r*np.minimum(1.6,np.repeat(s,o.t)))
class Tuy:
    """titrek tüy tarlası: x itme yönü, y derinlik/çevre, z yukarı. kare(t,guc,boyk,fn): fn noktaları sahneye taşır (boru içi vb.)"""
    def __init__(o,xr,yr,ad=.9,boy=3.2,r=.13,tohum=1,hz=6.5,per=0,renk=('#ffb8a4','#f2807c')):
        g=np.random.default_rng(tohum);P=np.array([((i+(j%2)*.5)*ad+xr[0],j*ad*.866+yr[0]) for i in range(int((xr[1]-xr[0])/ad)) for j in range(int((yr[1]-yr[0])/ad/.866))]);P=P+g.normal(0,ad*.13,P.shape);o.P=P[g.random(len(P))>.05];n=len(o.P);o.n=n;o.b=boy*g.uniform(.9,1.08,n);o.nr,o.ns=9,6;o.s=np.linspace(0,1,9);o.an=np.linspace(0,2*math.pi,6,endpoint=False);o.rt=r*(1-.45*o.s);F=(izgara(9,6,True)[None]+np.arange(n)[:,None,None]*54).reshape(-1,4);o.o=ob(mesh('tuy',np.zeros((n*54,3)),F,et('tuy',renk[0],renk[1],'#fff0e6',.8,.32,ic=.13,lek=.35,tb=0,to=2)));o.hz=hz;o.f=g.uniform(-1,1,n);print('tuy',n)
    def kare(o,t,guc=1.,boyk=1.,fn=None):
        """guc 0: tüyler yana yığılır, kıpırdamaz. guc ve boyk tüy başına dizi olabilir"""
        P,s=o.P,o.s;n=o.n;guc=np.broadcast_to(np.asarray(guc,float),(n,));w=t*o.hz-P[:,0]*.42+P[:,1]*.10;f=(w/(2*math.pi))%1;y=lambda x:x*x*(3-2*x);ac=np.where(f<.34,-.42+.98*y(np.clip(f/.34,0,1)),.56-.98*y(np.clip((f-.34)/.66,0,1)));kv=np.where(f<.34,.05,-.75*np.sin((f-.34)/.66*math.pi));ac=ac*guc+(1-guc)*(.62+.25*o.f);kv=kv*guc+(1-guc)*(.75+.3*o.f);th=ac[:,None]*s*.9+kv[:,None]*s**2*.9;dl=1/8;X=np.cumsum(np.sin(th),1)*dl;Z=np.cumsum(np.cos(th),1)*dl;X-=X[:,:1];Z-=Z[:,:1];L_=(o.b*boyk)[:,None];cx=P[:,:1]+X*L_;cz=Z*L_-.05;rt=o.rt[None,:,None]
        V_=np.stack([cx[...,None]+rt*np.cos(o.an)*np.cos(th)[...,None],np.broadcast_to(P[:,1,None,None],(n,9,6))+rt*np.sin(o.an),cz[...,None]-rt*np.cos(o.an)*np.sin(th)[...,None]],-1).reshape(-1,3);upd(o.o,fn(V_) if fn else V_)
def v1():
    """soluk borusunun içi: süpüren tüyler; duman gelir, tüyler yatar kalır"""
    lens(52);fon(300);R=12.5;g=np.random.default_rng(2);al=alan
    for y,e in((-6,1500),(12,2300),(34,3600)):al((0,y,7),(0,y+8,-8),e,6,(1,.93,.88))
    def boru_ic(v):a=v[:,1]/R;r=R-v[:,2];return np.c_[r*np.sin(a),-v[:,0]+26,-r*np.cos(a)]
    T=Tuy((-36,36),(-math.pi*R,math.pi*R),1.02,3.1,.135,1);nx,na=190,240;x=np.linspace(-44,44,nx);y=np.linspace(-math.pi*R,math.pi*R,na);X,Y=np.meshgrid(x,y,indexing='ij');p=np.c_[X.ravel(),Y.ravel()];c=g.uniform([-44,-math.pi*R],[44,math.pi*R],(900,2));d,_=cKDTree(c).query(p,k=2);e=d[:,1]-d[:,0];z=.7*np.sqrt(np.clip(e/1.4,0,1))-.6+.9*np.exp(-((X.ravel()%9-4.5)/2.2)**2)*0;ob(mesh('duv',boru_ic(np.c_[p,z]),izgara(nx,na),et('duv','#e2747a','#bc4456','#ffc8b8',.4,.38,ic=.07,lek=.3,dam='#8a1830',dol=.14,dkal=.02,tb=.3,to=1.2)))
    n=70;D=Duman(n,.30,'#9c9086',6);a=g.uniform(0,6.28,n);rr=7.6*g.random(n)**.5;f=g.random(n);sz=g.uniform(2.,4.2,n);TZ=Toplu(60,mat('toz','#ffe2a0','#ffffff',.7,.3,ic=.25),2);ta=g.uniform(0,6.28,60);tf=g.random(60)
    def kare(u,t):
        on=lerp(-14,66,ss(.40,.86,u));T.kare(t,1-ss_(on-(26-T.P[:,0]),-2,9),1.,boru_ic);yy=on-46*f-2;D.kare(np.c_[rr*np.cos(a+t*.5),yy,rr*np.sin(a+t*.5)+.6*np.sin(t+f*9)],sz*ss_(yy,-16,-3)*(u>.36)*.95+1e-4);q=(tf-t*.16)%1;rt=R-3.0;TZ.kare(np.c_[rt*np.cos(ta),q*56-8,rt*np.sin(ta)],.17*(1-ss(.5,.8,u))+1e-4)
        bak((2.2*math.sin(u*2.2),-11+5*u,.8),(0.,24,-1.2*u),roll=.25*(u-.5));anc('tuy',(5.,27,-6.6))
    return kare
class Kesit:
    """solunum yolu örtüsünün yandan kesiti: hücreler, tüyler, mukus. Ön yüz y=0"""
    def __init__(o,W_=17,ad=.62,boy=3.3):
        g=np.random.default_rng(5);o.W=W_;o.T=Tuy((-W_,W_),(.1,9),ad,boy,.115,2);V_=[];F_=[];CK=[];x=-W_-1;b=0;GV=[];v0,f0=kure(1,3);k=0
        while x<W_+1:
            w=g.uniform(1.9,2.5);gob=k%5==3
            for j in range(4):
                v=v0/np.power((np.abs(v0)**4).sum(1),1/4)[:,None];hb=1+(.22*v[:,2] if gob else -.05*v[:,2]);q=v*np.c_[w*.50*hb,np.full(len(v),.5*2.4),np.full(len(v),3.6)]+[x+w/2+(j%2)*.9,1.1+j*2.35,-3.75];(GV if gob else V_).append(q+.07*g.normal(size=(1,3)));CK.append([x+w/2+(j%2)*.9,-.12+2.35*j,-5.1+g.uniform(-.5,.6)])
            x+=w;k+=1
        m1=et('hc','#f0949a','#d2606e','#ffd8d0',.5,.34,ic=.09,lek=.4,tb=.3,to=1.4);m2=et('gob','#ffdca0','#eeb070','#fff4d8',.7,.25,ic=.14,lek=.5,tb=.2,to=2)
        for L_,m in((V_,m1),(GV,m2)):ob(mesh('hc',np.concatenate(L_),np.concatenate([f0+i*len(v0) for i in range(len(L_))]),m))
        ob(mesh('ck',*toplar(np.array(CK),.62,3,.05,np.tile([1,.8,1.25],(len(CK),1))),mat('ck','#7a3cc0','#e2c8ff',.7,.3,ic=.18)));n=160;q=g.uniform([-W_-2,0,-14],[W_+2,5,-7.9],(n,3));P=q[:,None]+np.linspace(0,1,12)[None,:,None]*np.array([5,0,.3])+np.stack([0*np.zeros((n,12)),.1*np.zeros((n,12)),.3*np.sin(np.linspace(0,6,12)[None]+q[:,:1]*3)],-1);ob(mesh('lif',*tupler(P,g.uniform(.08,.22,n),6),et('lif','#e8a89a','#c9686a','#ffe8dc',.5,.4,ic=.06,lek=.4,tb=.2)));ob(mesh('tbn',[(-W_-4,4,-16),(W_+4,4,-16),(W_+4,4,-7.6),(-W_-4,4,-7.6)],[(0,1,2,3)],et('tbn','#8e2a3c','#6a1626','#ff9a88',.2,.5,ic=.05,lek=.4,tb=.4)))
        o.nx,o.ny=200,26;o.mx=np.linspace(-W_,W_,o.nx);mm=mat('mukus','#ffe08a','#fffbe0',.75,.06,ic=.10,camsi=True,alfa=.20);mm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;s=np.linspace(0,2*math.pi,o.ny,endpoint=False);o.sc=np.sign(np.cos(s))*np.abs(np.cos(s))**.45;o.ss=np.sign(np.sin(s))*np.abs(np.sin(s))**.45;o.mu=ob(mesh('mu',np.zeros((o.nx*o.ny,3)),izgara(o.nx,o.ny,True),mm));o.mu.visible_shadow=False
    def mukus(o,z0,h,t,dal=1.):
        """z0 alt, h kalınlık (x dizisi olabilir)"""
        x=o.mx;h=np.broadcast_to(h,x.shape);a=z0+.16*dal*np.sin(x*.42-t*6.5+2.6);b=a+h+.13*np.sin(x*.9+t*.8)+.10*np.sin(x*2.1-t*.5);c=(a+b)/2;k=(b-a)/2;o.ust=b;upd(o.mu,np.stack([np.repeat(x[:,None],o.ny,1),4.2-4.5*o.sc[None].repeat(len(x),0),c[:,None]+k[:,None]*o.ss[None]],-1).reshape(-1,3))
def tozlar(g,n,rr=(.28,.62)):
    v,f=kure(1,4);tz=[mesh('tz',v*(1+gur(v+i*4,1.7,.45)+gur(v+i,4,.16))[:,None],f,et('toz%d'%i,a,b,'#d8c8b8',.45,.7,ic=.05,lek=1.2,tb=.8,to=3,coat=.1)) for i,(a,b) in enumerate((('#8b7868','#4a3e36'),('#a08a70','#6a5844'),('#5c6470','#343c48')))];return [(ob(tz[i%3]),g.uniform(*rr),g.uniform(0,6.28,3)) for i in range(n)]
def v2():
    """yandan kesit: toz ve mikrop mukusa takılır, tüyler yukarı, boğaza iter"""
    lens(34);fon();isik(1.6,1.05);K=Kesit();g=np.random.default_rng(4);TZ=tozlar(g,26);MM=[mikrop(.52,26)[0] for _ in range(5)];N_=len(TZ)+5;x0=g.uniform(-16,16,N_);x0[26:]=[-11,-5.5,.5,6.5,12.5];yy=g.uniform(-.35,2.5,N_);yy[26:]=-.35;zz=g.uniform(.25,1.05,N_);du=g.uniform(0,.20,N_);JM=min(range(26,31),key=lambda j:abs((x0[j]+8.5*ss(.30,1.,.84)+.5*8.85+16)%32-16))
    def kare(u,t):
        K.T.kare(t);K.mukus(3.15,1.5,t);git=8.5*ss(.30,1.,u)+.5*t*ss(.2,.4,u)
        for i in range(N_):
            k=ss(-.06+du[i],.12+du[i],u);x=(x0[i]+git*(1+0*i)+16)%32-16;z=3.35+zz[i]+.16*math.sin(x*.42-t*6.5+2.6);p=np.array([x-3*(1-k),yy[i],lerp(13+5*zz[i],z,k)]);o=TZ[i][0] if i<26 else MM[i-26];koy(o,p,(TZ[i][1] if i<26 else 1.)*min(1,(16-abs(x))*1.2)+1e-3,(i+t*.4*(1-.7*k),i*2+t*.5*(1-.7*k),i))
        r=lerp(0,.98,ss(.42,.66,u));d=lerp(lerp(33,22,ss(0,.3,u)),40,ss(.42,.66,u));a=lerp(-.30,.10,u);h=np.array([lerp(-2,0,u),0,lerp(4.5,1.,ss(.42,.66,u))]);bak(h+[d*math.sin(a),-d*math.cos(a),d*.13],h,roll=r);j=JM;x=(x0[j]+git+16)%32-16;anc('muk',(-1.,-.4,4.1));anc('tuy',(-1.5,-.2,1.9));anc('mik',(x,-.6,4.4))
    return kare
def v8():
    """laboratuvar: duman özütü damlar, tüyler kısalır; süpürme durur, mukus yığılır"""
    lens(34);fon(renk='#3a2c1c');isik(1.6,1.05);K=Kesit();g=np.random.default_rng(6);TZ=tozlar(g,24,(.3,.75));x0=g.uniform(-15,15,24);z0=g.random(24);n=70;D=Duman(n,.40,'#b09c84',6,5);a=g.uniform(-14,14,n);f=g.random(n);sz=g.uniform(1.2,2.6,n);cz=mat('czg','#8ff0ff','#ffffff',.6,.3,ic=1.4);CZ=[tek(np.c_[np.linspace(0,1.5,8)+x,0*np.linspace(0,1,8)-.9,0*np.linspace(0,1,8)+3.45],.07,'czg',cz,6) for x in np.arange(-15,15,2.4)];KR=tek(np.c_[np.zeros(8),np.zeros(8)-1.0,np.linspace(0,1,8)],.09,'kr',mat('kr','#ff6a3a','#ffffff',.6,.3,ic=1.6),8);MM=[mikrop(.5,26)[0] for _ in range(5)]
    def kare(u,t):
        k=ss(.20,.46,u);yi=ss(.52,.92,u);K.T.kare(t*1.,1-ss(.16,.50,u),1-.27*k);x=K.mx;h=.0+yi*(2.6+2.1*np.exp(-((x-1.)/5.)**2)+.5*np.sin(x*.8));K.mu.hide_render=bool(yi<.01);K.mukus(lerp(2.5,2.0,yi),h+1e-3,t,1-k)
        w=(f*.7+.9*ss(.0,.46,u));zz=lerp(15,1.5,np.clip(w-.25,0,1));D.kare(np.c_[a+np.sin(t*.7+f*9),.5+2*np.sin(f*40)-1,zz],sz*np.clip((w-.25)*5,0,1)*(1-ss(.48,.66,u))*np.clip((zz-1)*.5,0,1)+1e-4)
        gk=ss(.24,.30,u)*(1-ss(.50,.56,u))
        for o in CZ:o.scale=(1,1,1);o.hide_render=bool(gk<.5)
        KR.hide_render=bool(gk<.5);KR.location=(1.2,0,3.45-.95*k);KR.scale=(1,1,max(.02,.95*k))
        for i in range(24):y=ss(.50+.25*z0[i],.66+.25*z0[i],u);H_=float(np.interp(x0[i],x,h));koy(TZ[i][0],(x0[i],-.2+2*(i%3),lerp(14,2.5+(.15+.7*z0[i])*H_,y)),TZ[i][1]*(y>0)+1e-3,(i,i*2+t*.1,i))
        for i,o in enumerate(MM):xx=-9+4.4*i;y=ss(.60+.05*i,.78+.04*i,u);koy(o,(xx,-.5,lerp(15,2.2+.55*float(np.interp(xx,x,h)),y)),1.*(y>0)+1e-3,(t*.3+i,i,0))
        z=ss(.10,.32,u)*(1-ss(.50,.66,u));kamera(lerp(38,20,z),lerp(.26,-.16,u),.10,(1.2*z,0,lerp(4.2,2.6,z)));anc('olc',(1.2,-1.,2.9));anc('muk',(1.5,-.4,6.))
    return kare
_a3=open(os.path.join(_d,'sahne3.py')).read();exec('def salkim'+_a3.split('def salkim')[1].split('def a6():')[0])
def v3():
    """duman hava keseciklerine iner; yüzlerce salkım; oksijen kılcal damara geçer"""
    K1=Kume();F1=a4();g=np.random.default_rng(3);n=64;D=Duman(n,.30,'#a89c90',5);P=np.array([(0,1.5,24),(.9,1.0,15),(0,-.6,8.5),(-1.,-5.5,2),(1,-7,-5)],float);yl=_yolk([tuple(p) for p in P],200);f=g.random(n);e=g.normal(0,1,(n,3));sz=g.uniform(1.,2.3,n);K1.bitti();K2=Kume();F2=a5();K2.bitti()
    L1=[x for x in S.objects if x.type=='LIGHT']
    def kare(u,t):
        b=u<.56;K1.gor(b);K2.gor(not b)
        if b:
            q=u/.56;F1(lerp(.40,1.,ss(.30,1,q)),t);w=np.clip(f*.6-.45+1.5*q/.62,0,1);D.kare(yl[(w*199).astype(int)]+e*(.5+3.6*w[:,None]**1.5)*[1,.5,1],sz*(.6+.9*w)*np.clip(w*9,0,1)*(1-ss_(w,.80,1))+1e-4);anc('o2',(0,0,0))
        else:F2(lerp(.50,1.,(u-.56)/.44),t);anc('al',(0,0,0))
    return kare
def v4():
    """savunma hücresi uyarılır, saldığı enzimler keseciğin esnek liflerini keser"""
    lens(34);fon();isik(1.7,1.05);g=np.random.default_rng(7);A_=akyuvar(3.3,'#cfe3ff','#4f63c8',2,.22);pa=np.array([-1.6,-.6,8.6]);R=15.;c0=np.array([0,4.,-13.]);nx,ny=200,120;a=np.linspace(-1.1,1.1,nx);y=np.linspace(-1.,1.,ny);AA,YY=np.meshgrid(a*1.5,y*1.7,indexing='ij');r=R*np.cos(YY*.75);v=np.stack([r*np.sin(AA),R*np.sin(YY*.75)*.8,r*np.cos(AA)],-1).reshape(-1,3);v=v*(1+gur(v,.35,.03)+gur(v,1.1,.012))[:,None]+c0;ob(mesh('kes',v,izgara(nx,ny)[:,::-1].copy(),et('kes','#f6a09a','#dc646e','#ffe0d4',.6,.26,ic=.08,lek=.3,dam='#b02a40',dol=.2,dkal=.03,tb=.2,to=1.2)))
    LF=[];lm=akim_kat(vet('#ffffff',.6,.25,.16,.1,2.,.9),1.,('#5a1000','#ff6a20','#ffe0a0'))
    for i,(b0,b1,yy) in enumerate(((-1.0,.9,-.60),(-.9,1.0,-.40),(-1.0,1.0,-.20))):
        rr=R*math.cos(yy*.75)+.35;A=c0+[rr*math.sin(-.62),R*math.sin(yy*.75)*.8-.5,rr*math.cos(-.62)];B=c0+[rr*math.sin(.62),R*math.sin(yy*.75)*.8-.5,rr*math.cos(.62)];LF.append((Bag(54,.50,.34,.10,i+3,('#ffe9a0','#ffc860'),30,lm,.42+.12*i,.10),A,B,rr))
    PM=[protein('enz','#ff5a8a',.30,i+1,.35) for i in range(3)];n=39;EZ=[(ob(PM[i%3]),.24+.30*g.random(),int(g.integers(0,3)),g.uniform(-.42,.42),g.uniform(0,6.28,3)) for i in range(n)];JE=min(range(n),key=lambda j:abs(EZ[j][3])+9*(EZ[j][1]>.38)+(EZ[j][2]!=1));hl=isikli(1.,'#ff9a4a',.22);m=30;D=Duman(m,.30,'#a09488',5);f=g.random(m);e=g.normal(0,1,(m,3))
    def kare(u,t):
        k=ss(.10,.26,u);aky_kare(A_,pa+[0,0,.3*math.sin(t*2)],t,3.6,(0,0,-1),.25*k);koy(hl,pa,4.6*k*(1+.06*math.sin(t*12))+1e-3);w=np.clip(f*.5+u*2.4-.2,0,1);D.kare(np.c_[lerp(-13,0,w)+e[:,0]*2.6,-1+e[:,1],12-4*w+e[:,2]*2.2],2.*np.clip(w*6,0,1)*(1-ss_(w,.7,1))+1e-4)
        for i,(b,A,B,rr) in enumerate(LF):
            kp=ss_(ss(.44+.06*i,.90+.03*i,u)*1.25-b.bi,0,.22);M=(A+B)/2;U=c0+(M-c0)*1.0;b.kare(A,B,[0,1,0],kp,.22*(1-kp.mean()),.55*np.exp(-((kp-.3)/.25)**2)*(u>.4));yy=(M-c0)/np.linalg.norm(M-c0);P=b.P
            c=np.array(c0);h=P-c;L_=np.linalg.norm(h[...,[0,2]],axis=-1);ek=(rr-L_)*(1-np.repeat(np.tile(kp,2)[:,None],b.K,1)*.0);q=h[...,[0,2]]/L_[...,None];P2=P.copy();P2[...,0]+=q[...,0]*np.maximum(ek,0);P2[...,2]+=q[...,1]*np.maximum(ek,0);R_=np.tile(b.r,2)[:,None]*(1-.85*np.tile(kp,2)[:,None]*b.q[None]**5);upd(b.o,boru(P2,R_,b.ns)[0])
        for j,(o,z,i,an,r) in enumerate(EZ):
            w=ss(z,z+.20,u);b,A,B,rr=LF[i];h=c0+[rr*math.sin(an),A[1]-c0[1]-.55,rr*math.cos(an)];s=pa+[2.2*math.sin(j),-2.2,-1.6];p=s*(1-w)+h*w+[0,-1.5*math.sin(w*math.pi),0];koy(o,p,min(1,w*7)*(1+.15*math.sin(t*9+j)*(w>.95))*(1-ss(.80,.95,u))+1e-3,r+t*1.6*(1-.7*w))
        kamera(lerp(lerp(38,33,ss(0,.3,u)),22,ss(.36,.62,u)),lerp(-.36,.24,u),lerp(.16,.24,u),(0,0,lerp(4.4,2.0,ss(.36,.62,u))));anc('hcr',pa+[-2.6,-2.2,1.6]);anc('enz',EZ[JE][0].location);anc('lif',(LF[1][1]+LF[1][2])/2+[2.5,-.6,2.6])
    return kare
def v5():
    """petek gibi kesecikler: duvarlar yıkılır, birkaç büyük boşluk kalır"""
    lens(34);fon();isik(1.9,1.05);g=np.random.default_rng(9);W_,H_=15.5,23.;nx,nz=300,440;X,Z=np.meshgrid(np.linspace(-W_,W_,nx),np.linspace(-H_,H_,nz),indexing='ij');s=3.5;C0=np.array([((i+(j%2)*.5)*s,j*s*.88) for i in range(-6,7) for j in range(-9,10)])+g.normal(0,.42,(13*19,2));p=np.c_[X.ravel(),Z.ravel()]+np.c_[gur(np.c_[X.ravel(),Z.ravel(),0*X.ravel()],.5,.35),gur(np.c_[X.ravel()+30,Z.ravel(),0*X.ravel()],.5,.35)];BY=np.array([(-5.4,11.),(6.2,7.),(-4.2,-1.6),(6.0,-6.8),(-5.6,-13.),(7.,18.5),(-7.,20.),(5.5,-18.5)]);gr=cKDTree(BY).query(C0)[1];ic=np.hypot(C0[:,0]/15,C0[:,1]/23)<3
    d,i=cKDTree(C0).query(p,k=12);e1=(d[:,1]-d[:,0]);gi=gr[i];fark=gi!=gi[:,:1];d2=np.where(fark,d,99).min(1);e2=np.minimum(d2-d[:,0],9);zm=np.clip(.10+.62*(np.hypot(p[:,0]-C0[i[:,1],0]*0,p[:,1])/24)+.22*g.random(len(C0))[i[:,0]]*0+.20*np.sin(C0[i[:,0],0]*1.7+C0[i[:,0],1]*2.3+C0[i[:,1],0]*1.7+C0[i[:,1],1]*2.3),0,1)
    pr=lambda e,k:5.2*(1-np.exp(-(np.maximum(e-.22,0)/k)**1.1));y1=pr(e1,.9);y2=pr(e2,1.5)*1.25;n1=gur(np.c_[p,0*p[:,0]],1.1,.10);Q=izgara(nx,nz)[:,::-1].copy();ci,cr=C('#f7a49c'),C('#a8283e');m=vet('#ffe0d4',.55,.24,.09,.15,1.6,1.);o=ob(mesh('ptk',np.c_[X.ravel(),y1,Z.ravel()],Q,m,col=np.zeros((len(p),3))+ci));yr=g.random(len(p));HO=o2mesh(.20);OX=[(ob(HO),int(g.integers(0,len(C0))),g.uniform(0,6.28,3),g.normal(0,.5,3)) for _ in range(70)];n=150;TO=Cok(n,*kure(.30,2),mat('kp','#f7a49c','#ffe8dc',.6,.3,ic=.12));ti=g.choice(np.flatnonzero((e1<.25)&(e2>.9)),n);tf=g.normal(size=(n,3))
    def kare(u,t):
        k=ss_(ss(.06,.66,u)*1.35-zm*.95,0,.22);y=y1*(1-k)+np.maximum(y1,y2)*k;ka=np.exp(-((k-.45)/.25)**2);y=y+n1*(1+ka*1.5);x=X.ravel()*(1+.0*u);upd(o,np.c_[x,y,Z.ravel()]);c=ci*(1-np.clip(y/6,0,1))[:,None]+cr*np.clip(y/6,0,1)[:,None];q=ss(.60,.9,u)*.22;c=c*(1-q)+np.array([c.mean(1)]*3).T*.9*q;renk_yaz(o,np.clip(c*(1+.9*ka[:,None]*[1.,.45,.2]),0,1))
        kt=k[ti];P=np.c_[X.ravel()[ti],0*ti+.4,Z.ravel()[ti]]+tf*[1.3,.7,1.3]*kt[:,None]+np.c_[0*kt,1.5*kt,-2.*kt**2];TO.kare(P,np.sin(np.clip(kt,0,1)*math.pi)*1.1+1e-4)
        for w,j,r,h in OX:koy(w,np.r_[C0[j][0],1.2,C0[j][1]]+h+.3*np.sin(t*1.2+r),float(1-ss(.3,.8,u)*(j%3>0)),r+t)
        kamera(lerp(22,46,ss(.0,.52,u)),lerp(-.24,.20,u),lerp(.06,.02,u),(lerp(1.5,0,u),0,lerp(3.,0,u)));anc('kuc',(2.,0,3.4));anc('bos',(-4.2,2.,-1.6))
    return kare
def duman_gov(G):
    n=70;g=np.random.default_rng(3);D=Duman(n,.55,'#e0d8d0',3);f=g.random(n);e=g.normal(0,1,(n,3));Y=[_yolk([(0,-15,77),(0,-8,76.6),(0,-2.5,75.4),(0,-.6,70),(0,-.4,62),(s*3.5,-4,58),(s*6.5,-8.5,53),(s*7,-9,46)],160) for s in(-1,1)]
    def fn(u,t,_):w=np.clip(f*.5-.3+u*3.1,0,1);P=np.where((np.arange(n)%2)[:,None]>0,Y[0][(w*159).astype(int)],Y[1][(w*159).astype(int)]);D.kare(P+e*(.25+1.7*ss_(w,.55,1))[:,None]*[1,.6,1],(1.3+1.5*ss_(w,.5,1)+1.3*(1-ss_(w,0,.2)))*np.clip(w*8,0,1)*(1-ss(.34,.5,u))+1e-4)
    return fn
def v11():
    """duman akciğere, nikotin kalpten beyne; ödül merkezi yanar"""
    NK='#c8ff4a'
    def ek(G):
        D=duman_gov(G);O=[isikli(1.,'#ffb84a',.75) for _ in range(3)];p=np.array([(0,-2.2,80.2),(0,.6,79.2),(0,-4.6,83.6)]);H=Halka(4,'#ffd88a',.014,1.4);Y=Tel([[(0,.8,79),(0,-2.,80.),(0,-4.,82),(0,-5.,85)],[(0,.8,79),(.6,-1.6,80.4),(1.6,-3.4,82.4),(2.4,-4.6,85)],[(0,.8,79),(-.6,-1.6,80.4),(-1.6,-3.4,82.4),(-2.4,-4.6,85)]],.20,40,8,'#ffe08a')
        def fn(u,t,_):
            D(u,t,_);k=ss(.44,.54,u);at=.75+.35*max(0,math.sin(t*5))
            for o,q,r in zip(O,p,(2.3,1.7,2.)):koy(o,q,r*k*at+1e-3)
            Y.o.hide_render=bool(k<.02);Y.kare(lambda w,i:k*np.exp(-(((w-t*.9)%1)-.5)**2*22));H.kare(p[0],(t*.8)%1.5,7.,k=float(u>.5)*.9)
        return fn
    return govde_sahne([(0,(92,-.40,.04,(0,-2,66))),(.22,(70,-.20,.04,(0,0,56))),(.44,(44,-.42,.06,(0,-1,79))),(1,(36,.10,.08,(0,-1,81)))],akis=[('akciger','kalp',NK,.14,.26,60),('kalp','beyin',NK,.24,.42,90)],parla={'akciger':[(.06,0),(.20,.9),(.5,.2)],'kalp':[(.18,0),(.28,.7),(.5,.2)],'beyin':[(.40,0),(.50,.5),(1,.35)]},nabiz=(1.25,1.7,.3,.7),nefes=(.3,),capa={'odul':(0,-2.6,80.2)},ek=ek)
class Hb:
    """yakın plan alyuvar: ön yüzde koltuklar; O2 oturur, CO gelir yerini kapar. kare(t,k) k=0 hep O2, 1 çoğunda CO"""
    def __init__(o,r=8.,yer=(0,0,0)):
        g=np.random.default_rng(4);o.E=bos();v,f,_=rbc(40,90);m=et('alb','#e8303a','#b41424','#ffb0a4',.7,.28,ic=.10,lek=.25,tb=.25,to=1.2);v=v/R0*r;a=ob(mesh('alb',v,f,m));a.parent=o.E;a.rotation_euler=(math.pi/2-.0,0,0);w=np.array(Euler((math.pi/2,0,0)).to_matrix())@v.T;w=w.T;q=[(0,0)]+[(.40*r*math.cos(i*math.pi/3),.40*r*math.sin(i*math.pi/3)) for i in range(6)]+[(.74*r*math.cos(i*math.pi/5+.2),.74*r*math.sin(i*math.pi/5+.2)) for i in range(10)];on=w[:,1]<0;T_=cKDTree(w[on][:,[0,2]]);o.S=np.array([[x,w[on][T_.query((x,z))[1],1]-.95,z] for x,z in q]);n=len(q);o.n=n;at=np.linspace(0,2*math.pi,40);hm=mat('klt','#ffd8a0','#ffffff',.7,.25,ic=.30)
        for p in o.S:h=tek(np.c_[1.08*np.cos(at),0*at,1.08*np.sin(at)],.17,'klt',hm,8);h.parent=o.E;h.location=Vector((p+[0,.12,0]).tolist())
        o2=o2mesh(.46);kv,kf=kure(1,3);co=bpy.data.meshes.new('co');co=mesh('co',np.r_[kv*.50+[-.34,0,0],kv*.44+[.38,0,0]],np.r_[kf,kf+len(kv)],vet('#ffffff',.5,.3,.12,0,2.,.8),col=np.r_[np.tile(C('#2a2a30'),(len(kv),1)),np.tile(C('#ff6a2a'),(len(kv),1))]);o.O=[ob(o2) for _ in range(n)];o.K=[ob(co) for _ in range(n)];[setattr(x,'parent',o.E) for x in o.O+o.K];o.z=np.array([0.,.42,.10,.55,.25,.70,.35,.15,.5,.05,.62,.3,9.,.2,.46,.58,9.]);o.e=g.normal(size=(n,3));o.e[:,1]=-np.abs(o.e[:,1])-.8;o.e/=np.linalg.norm(o.e,axis=1)[:,None]
    def kare(o,t,k):
        for i in range(o.n):
            q=np.clip((k*1.12-o.z[i]*1.15)/.22,0,1);a=ss(0,.75,q);b=ss(.25,1,q);p=o.S[i];j=.05*np.sin(t*5+i*2);yn=np.array([p[0],0,p[2]]);yn=yn/(np.linalg.norm(yn)+1e-6)*9+np.array([2.,-9,5]);koy(o.O[i],p+j+(yn*a**1.5),1-ss(.85,1,a)+1e-3,(t*.3+i,.4*math.sin(t+i),i+t*.3));koy(o.K[i],p+j+(o.e[i]*12)*(1-b)**1.3,min(1,b*5)+1e-3,(.3*math.sin(t+i),t*.5*(1-b)+i,i))
def v12():
    """böbreküstünden adrenalin, kalp hızlanır, deri damarı daralır; sonra alyuvarda CO yer kapar"""
    K1=Kume();F=govde_sahne([(0,(64,-.10,.03,(0,0,40))),(.20,(70,.06,.03,(0,0,46))),(.34,(112,-.14,.04,(3,0,50))),(.5,(100,-.20,.04,(3,0,50)))],sinyal=[('beyin>adrenal',-.02,.07)],akis=[('adrenal','kalp','#ffb020',.08,.20,70)],parla={'adrenal':[(.04,0),(.10,1.2),(.5,.6)],'kalp':[(.16,0),(.24,1.1),(.5,.9)]},nabiz=(1.2,2.5,.15,.26),nefes=(.35,),ten=[(0,1.,'#ffb59a'),(.26,1.,'#ffb59a'),(.42,1.,'#a8c0ec'),(1,1.,'#a8c0ec')],damar={'ten_damar':[(0,1.3),(.28,1.3),(.42,.40)]},gizle=('mide','bagirsak'),capa={'adr':(5.,-1.5,45)});K1.bitti();L1=[x for x in S.objects if x.type=='LIGHT'];c1=cam.data.angle;K2=Kume();lens(34);fon();isik(1.7,1.05);H=Hb();AL=al_mesh(3.);g=np.random.default_rng(5);AR=[(ob(AL),g.uniform([-17,10,-22],[17,26,22]),g.uniform(0,6.28,3)) for _ in range(20)];K2.bitti();L2=[x for x in S.objects if x.type=='LIGHT' and x not in L1]
    def kare(u,t):
        b=u<.50;K1.gor(b);K2.gor(not b);[setattr(x,'hide_render',not b) for x in L1];[setattr(x,'hide_render',b) for x in L2]
        if b:F(u,t);[anc(k,(0,0,0)) for k in('co','o2')]
        else:
            H.kare(t,ss(.56,.93,u));H.E.rotation_euler=(.10*math.sin(t),.06*math.sin(t*.8),.22*math.sin(t*.5))
            for i,(o,p,e) in enumerate(AR):koy(o,p+[0,0,1.2*math.sin(t*.5+i)],1.,e+t*.25)
            kamera(lerp(34,27,ss(.5,.9,u)),lerp(-.34,.20,(u-.5)*2),.06,(0,0,0));M=H.E.rotation_euler.to_matrix();anc('co',np.array(M@H.K[2].location));anc('o2',np.array(M@H.O[5].location));anc('adr',(0,0,0))
            for a in YER:anc(a,YER[a])
    return kare
def mesane(G):
    g=np.random.default_rng(5);Y=[_yolk([(s*5.4,2.2,30),(s*3.6,1.4,24),(s*3.2,.6,16),(s*2.2,-1.,10.4),(s*.9,-2.4,8.4)],160) for s in(1,-1)];sm=et('ur','#ffd86a','#e8a830','#fff6d0',.6,.25,ic=.14,lek=.5,tb=.05)
    for y in Y:tek(y,.42,'ure',sm,10)
    A_=Akis(Y,'#ffe26a',110,.5,.35,2.2,7);v,f=kure(1,4);ob(mesh('ms',v*[3.8,3.2,3.4],f,mat('ms','#ffb0a0','#fff0e0',1.,.2,ic=.08,camsi=True,alfa=.18)),(0,-3.,7.6)).visible_shadow=False;I=ob(mesh('id',v,f,mat('id','#ffd23a','#fff8c0',.8,.15,ic=.35)),(0,-3.,7.6))
    def kare(u,t,G):A_.kare(t,1. if u>.60 else 0.,.55,bas=ss(.60,.72,u));k=lerp(.35,.92,ss(.66,1,u));I.scale=(3.5*k,2.9*k,3.1*k);I.location=(0,-3.,7.6-3.1*(1-k)*.6)
    return kare
def v13():
    """zararlı maddeler böbrekte süzülür, idrarla mesaneye iner; mesane duvarı zarar görür"""
    def ek(G):
        M=mesane(G);g=np.random.default_rng(8);n=46;ZR=Toplu(n,mat('zrr','#4a3a30','#ffb060',.9,.3,ic=.10),2);e=g.normal(size=(n,3));e/=np.linalg.norm(e,axis=1)[:,None];f=g.random(n);m=26;d=g.normal(size=(m,3));d[:,1]=-np.abs(d[:,1])-.3;d/=np.linalg.norm(d,axis=1)[:,None];HS=Toplu(m,parla_mat('#ff3a1a',2.2),3);hf=g.random(m)
        def fn(u,t,G):
            M(u,t,G);k=ss(.62,.84,u);h=lerp(.35,.92,ss(.66,1,u));c=np.array([0,-3.,7.6-3.1*(1-h)*.6]);w=np.clip(k*1.5-f*.5,0,1);ZR.kare(c+e*[2.9*h,2.3*h,2.5*h]*(.45+.5*((f*7+t*.25)%1)**.5)[:,None]+.15*np.sin(t*2+f[:,None]*20),.20*w+1e-4);HS.kare(np.array([0,-3.,7.6])+d*[3.8,3.2,3.4],.42*np.clip(ss(.78,.98,u)*1.7-hf*.7,0,1)*(1+.2*np.sin(t*7+hf*20))+1e-4)
        return fn
    ZH='#b08a50';return govde_sahne([(0,(74,-.30,.04,(0,0,50))),(.24,(56,.06,.03,(0,0,40))),(.46,(44,.16,.02,(0,0,33))),(.66,(50,.06,.0,(0,0,18))),(1,(30,-.16,.02,(0,-2,8.5)))],akis=[('akciger','kalp',ZH,.0,.10,60),('kalp','bobrek',ZH,.10,.28,70),('kalp','bobrek2',ZH,.10,.28,70)],parla={'akciger':[(0,.6),(.2,0)],'bobrek':[(.24,0),(.38,1.),(.7,.3)]},nabiz=(1.5,),gizle=('mide','bagirsak'),capa={'bob':(5.,-1.,33),'mes':(2.6,-6.,9.4)},ek=ek)
def v9():
    """dumandaki madde DNA'ya yapışır, bazlar bozulur; yıllık 150 değişiklik"""
    lens(36);fon(renk='#4a1a5c');isik(1.4,1.05);n=64;ad=.68;BZ=dna(n,2.1,ad);g=np.random.default_rng(6);HS=mat('hata','#ff3a2a','#ffd0a0',.9,.3,ic=.55);SR=mat('kir2','#3a2c26','#ffb060',1.,.35,ic=.10);v,f=kure(1,2);zn=[(1.0*math.cos(a),0,1.0*math.sin(a)) for a in np.arange(6)*math.pi/3];zn+=[(1.73+x,0,1.0+z) for x,_,z in zn[:3]+zn[5:]];zn+=[(.0+x*1.,0,2.0+z) for x,_,z in zn[:3]];zm=mesh('pah',*birlestir([(v*.50+np.array(p),f) for p in zn]),SR);hi=[32,26,39,21,45,15,50,35,29,11,42,18,55,24,48,8,58];PH=[(ob(zm),g.normal(size=3)) for _ in hi];ilk=[(BZ[i][0].data,BZ[i][1].data) for i in hi];boz=[]
    for i in hi:
        r=[]
        for o in BZ[i][:2]:m=o.data.copy();m.materials.clear();m.materials.append(HS);r.append(m)
        boz.append(r)
    zs=[.16,.34,.42]+list(np.linspace(.50,.90,len(hi)-3));PR=[ob(mesh('pr',*kure(1.,3),duman_mat('#ff6a2a',.45,1.3))) for _ in hi];[setattr(x,'visible_shadow',False) for x in PR];nd=36;D=Duman(nd,.24,'#a89c90',4);q=g.uniform([-13,2,-20],[13,9,20],(nd,3));E=[x for x in S.collection.objects if x.parent is None and x.type=='MESH' and x.name.startswith(('tup','baz'))]
    def kare(u,t):
        for j,i in enumerate(hi):
            a=ss(zs[j]-.16,zs[j],u);zz=BZ[i][2];e=PH[j][1]/np.linalg.norm(PH[j][1])*[1,.6,.4]-[0,.6,0];an=BZ[i][3]+math.pi*.40;h=np.array([2.0*math.cos(an),2.0*math.sin(an),zz]);koy(PH[j][0],h+e*13*(1-a),.52*min(1,a*5)+1e-3,(t*1.2*(1-a)+j,j+t*(1-a),j));k=u>=zs[j]-.01
            for o,m0,m1 in zip(BZ[i][:2],ilk[j],boz[j]):o.data=m1 if k else m0
            w=(u-zs[j])*9;koy(PR[j],(0,0,zz),(3.2*math.sin(min(1,max(0,w))*math.pi)+.9*(w>.5))*k+1e-3)
        D.kare(q+np.c_[np.sin(t*.4+q[:,2]),0*q[:,0],((t*1.5+q[:,0]*3)%8)-4],2.2*(1-.5*ss(.4,.7,u)));z=ss(.34,.62,u);d=lerp(17,44,z);a=lerp(-.5,1.0,u);kamera(d,a,lerp(.05,.10,u),(0,0,lerp(0,0,z)));cam.rotation_quaternion=cam.rotation_quaternion@Euler((0,0,.42)).to_quaternion();anc('mad',np.array(PH[0][0].location[:])+[0,-.4,0])
    return kare
def v6():
    """iki günde CO gider, O2 geri döner; aylar içinde tüyler uzar"""
    lens(34);fon(renk='#0f4a5c');isik(1.65,1.05);g=np.random.default_rng(5);K1=Kume();H=Hb();AL=al_mesh(3.);AR=[(ob(AL),g.uniform([-17,10,-22],[17,26,22]),g.uniform(0,6.28,3)) for _ in range(18)];K1.bitti();K2=Kume();K=Kesit();TZ=tozlar(g,20,(.25,.5));x0=g.uniform(-16,16,20);zz=g.uniform(.2,1.,20);K2.bitti()
    def kare(u,t):
        b=u<.54;K1.gor(b);K2.gor(not b)
        if b:
            H.kare(t,.98*(1-ss(.08,.46,u)));H.E.rotation_euler=(.10*math.sin(t),.06*math.sin(t*.8),.22*math.sin(t*.5)+.1)
            for i,(o,p,e) in enumerate(AR):koy(o,p+[0,0,1.2*math.sin(t*.5+i)],1.,e+t*.25)
            kamera(lerp(26,33,ss(0,.5,u)),lerp(.24,-.20,u*2),.05,(0,0,0));M=H.E.rotation_euler.to_matrix();anc('o2',np.array(M@H.O[5].location));anc('tuy',(0,0,0))
        else:
            k=ss(.58,.88,u);K.T.kare(t,ss(.60,.86,u),.70+.30*k);K.mukus(lerp(2.2,3.15,k),lerp(2.4,1.3,k),t,k);git=7*ss(.68,1,u)+.5*t*k
            for i in range(20):x=(x0[i]+git+16)%32-16;koy(TZ[i][0],(x,-.2+(i%3),lerp(2.5,3.35,k)+zz[i]),TZ[i][1]*min(1,(16-abs(x))*1.2)+1e-3,(i,i*2,i))
            kamera(lerp(25,33,(u-.54)/.46),lerp(-.22,.16,(u-.54)/.46),.12,(0,0,2.4));anc('tuy',(1.5,-.2,2.2));anc('o2',(0,0,0))
    return kare
def v7():
    """sigara kırılır; akciğerler soluk alır, koyuluk açılır"""
    lens(34);fon(renk='#0f4a5c');isik(1.6,1.0);g=np.random.default_rng(4);AK=[]
    for y in(-1,1):
        v,f=akc(y);n1=gur(v,.9,1.)+.6*gur(v+5,2.1,1.);kb=vet('#ffd6cc',.55,.32,.07,.25,1.3,.6);o=ob(mesh('ak',v,f,kb,col=np.zeros((len(v),3))+.5));AK.append((y,v,o,np.clip(.55+.75*n1,0,1)[:,None]))
    mt=et('tr','#f6c8b4','#e09a8a','#fff0e4',.5,.35,ic=.08,lek=.5,tb=.2,to=2);trakea(mt)
    for y in(-1,1):q=np.linspace(0,1,40);tup(np.c_[y*3.6*q,1-.2*q,CAR[2]-3.8*q**1.2],.72*(1+.07*np.sin(q*36)),mt,14)
    SI=[]
    for s in(-1,1):
        E=bos();a=np.linspace(0,2*math.pi,48,endpoint=False);L_=5.6 if s<0 else 4.8;zz=np.linspace(0,L_,60)
        def boya(p):return None
        V_=np.stack([np.broadcast_to(s*(zz[:,None]+(.35*np.sin(a*5)+.25*np.sin(a*9))*(zz[:,None]<.05)),(60,48)),1.05*np.cos(a)[None].repeat(60,0),1.05*np.sin(a)[None].repeat(60,0)],-1).reshape(-1,3);x=np.repeat(zz,48);fl=(s<0)&(x>2.6);cc=np.where(fl[:,None],C('#e8963c'),C('#f6f2ea'));cc=np.where((s>0)&(x>4.1)[:,None],C('#4a423c'),cc) if 0 else cc;cc=np.where(((s>0)&(x>3.9))[:,None],C('#5a524c'),cc);o=ob(mesh('sig',V_,izgara(60,48,True) if s>0 else izgara(60,48,True)[:,::-1].copy(),vet('#ffffff',.3,.5,.08,.25,3.,.1),col=cc));o.parent=E
        for xx,c_ in((.12,'#a8703a'),(L_-.02,'#ff5a1a' if s>0 else '#f0d8b0')):d=ob(mesh('ucu',*kure(1,3),mat('ucu'+c_,c_,'#ffe0b0',.5,.6,ic=.9 if c_=='#ff5a1a' else .08,tane=.8,tolc=5)),(s*xx,0,0));d.scale=(.18,1.0,1.0);d.parent=E
        SI.append(E)
    TT=Toplu(40,mat('ttn','#a8703a','#ffd8a0',.4,.6,ic=.06),1);te=g.normal(0,1,(40,3));ho=o2mesh(.20);O2_=[(ob(ho),g.random(),g.uniform(0,6.28),g.uniform(.1,.6)) for _ in range(40)];c0,c1,c2=C('#f29a94'),C('#d25f6c'),C('#3a2a2a')
    def kare(u,t):
        b=.5-.5*math.cos(t*1.9);k=ss(.16,.72,u)
        for y,v,o,n_ in AK:h=np.array([y*3.4,.8,12.]);w=v-h;upd(o,h+w*[1+.08*b,1+.08*b,1+.03*b]);kr=np.clip(n_*1.5-.45,0,1)*(1-.55*k);renk_yaz(o,(c0*(1-n_*.5)+c1*n_*.5)*(1-kr*.9)+c2*kr*.9)
        kk=ss(.05,.10,u);ds=ss(.10,.26,u)
        for s,E in zip((-1,1),SI):koy(E,np.array([s*(.1+1.0*kk+5*ds),-15.5,8.5+.5*kk-22*ds**2]),1.,(0,s*(.55*kk+1.6*ds)+.0,.0))
        w=ss(.06,.3,u);TT.kare(np.array([0,-15.6,8.5])+te*[2.6,1.2,1.6]*w+[0,0,-14*w*w],.16*(u>.055)*(1-ss(.24,.3,u))+1e-4);gx=ss(.3,.42,u)
        for i,(o,f_,a,r) in enumerate(O2_):q=(f_+t*.42)%1;koy(o,(r*math.cos(a),-1.2,lerp(37,16,q)),gx*min(1,q*6,(1-q)*8)+1e-3,(t+i,i,t))
        kamera(lerp(58,66,u),lerp(-.30,.24,u),.05,(0,0,11.5));anc('ak',(7,-6,9))
    return kare
exec(RUN)
