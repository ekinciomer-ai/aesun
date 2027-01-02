import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
YAG='#ffc23e'
class Kume:
    """arada yaratılan nesneleri toplar; gor(k) hepsini açar/kapatır (iki dünyalı sahneler)"""
    def __init__(o):o.once=set(x.name for x in S.objects);o.L=[]
    def bitti(o):o.L=[x for x in S.objects if x.name not in o.once and x.type=='MESH'];return o
    def gor(o,k):
        for x in o.L:x.hide_render=not k
class Kalp:
    """atan kalp + koronerler (kalp.npz, ~15 birim, ön -y). kare(s,a,isi): isi(g,p)->0..1 koroner ışığı (g kökten uzaklık 0..13.5); boya(v)->0..1 solgunluk"""
    def __init__(o,akim=('#5a1000','#ff3a20','#ffc0a0'),guc=1.):
        q=np.load(os.path.join(_d,'kalp.npz'));o.hv=q['v'].astype(float);o.c=q['c'].astype(float);m=et('kalp','#ffffff','#ffffff','#ffb8a0',.6,.24,ic=.07,tb=.22,to=2.2,coat=1);n=m.node_tree;at=n.nodes.new('ShaderNodeVertexColor');at.layer_name='Col';P=n.nodes['P'];n.links.new(at.outputs[0],P.inputs['Base Color']);n.links.new(at.outputs[0],P.inputs['Emission Color'])
        o.E=bos();o.o=ob(mesh('kalp',o.hv,q['f'],m,col=o.c));o.o.parent=o.E;seg=[(a,b,0,r*1.25) for a,b,r in zip(q['a'],q['b'],q['r'])];o.km=akim_kat(et('kor','#f0383c','#c01828','#ffc0a8',.7,.24,ic=.16,lek=.8,tb=.1),guc,akim);o.k,ay,G_,_=dallar(seg,o.km,8,.05);ay(np.ones(len(seg)));o.k.parent=o.E;akim_ac(o.k);v=np.zeros(len(o.k.data.vertices)*3,np.float32);o.k.data.vertices.foreach_get('co',v);o.kv=v.reshape(-1,3).astype(float);w=len(o.kv)//len(seg);o.kg=np.repeat(q['g'].astype(float),w);o.on=q['t']==1;o.a=q['a'].astype(float);o.g=q['g'].astype(float)
    def lad(o,g):
        """ön inen damarda kökten g uzaklıktaki nokta"""
        i=np.flatnonzero(o.on);return o.a[i[np.argmin(np.abs(o.g[i]-g))]]
    def kare(o,ph,isi=None,boya=None,renk='#6a5a72',k=1.):
        s,a=vur(ph);s*=k;a*=k;upd(o.o,atis(o.hv,s,a));upd(o.k,atis(o.kv,s,a)+0);akim_yaz(o.k,isi(o.kg,o.kv) if isi else 0*o.kg)
        if boya is not None:b=np.clip(boya(o.hv),0,1)[:,None];renk_yaz(o.o,o.c*(1-b)+C(renk)*b)
        return s
class Koroner:
    """boydan kesik koroner damar: duvar katları, eksantrik plak (altta), kapak lifleri, kan. Yerel x akış yönü; E aci kadar döner (ekranda çapraz iner).
    sekil(H,g): H plak yüksekliği, g yırtık 0..1; kan(t,F,tik): F birikmiş akış, tik tıkanma 0..1"""
    def __init__(o,L=7.5,aci=.95,Ri=4.2,kal=1.6,X=19.,n_al=74,x0=-1.6,kapak=.42,tohum=3,Rt=1.05,lif=26):
        o.E=bos();o.E.rotation_euler=(0,aci,0);o.L,o.Ri,o.Ro,o.X,o.x0,o.ct=L,Ri,Ri+kal,X,x0,kapak;g=np.random.default_rng(tohum);nk,na,nz=260,60,64;o.x=np.linspace(-X,X,nk);o.a=np.linspace(-.02,math.pi+.02,na);o.q=np.linspace(0,1,nz)**1.15
        o.Xl,_=np.meshgrid(o.x,o.a,indexing='ij');o.nl=gur(np.c_[o.Xl.ravel(),np.tile(o.a*4,nk),0*o.Xl.ravel()],.5,1.).reshape(nk,na);lm=vet('#ffd0c0',.5,.2,.07,.12,2.,1.);o.lu=ob(mesh('lum',np.zeros((nk*na,3)),izgara(nk,na),lm,col=np.tile(C('#d84a50'),(nk*na,1))))
        X_,Q=np.meshgrid(o.x,o.q,indexing='ij');o.nk=gur(np.c_[X_.ravel(),(Q*7).ravel(),0*X_.ravel()],1.1,1.).reshape(nk,nz);o.nk2=gur(np.c_[X_.ravel()*.35,(Q*16).ravel(),0*X_.ravel()],1.2,1.).reshape(nk,nz);km=vet('#ffe4d8',.35,.3,.07,.22,2.6,.9);o.alt=ob(mesh('kalt',np.zeros((nk*nz,3)),izgara(nk,nz)[:,::-1].copy(),km,col=np.zeros((nk*nz,3))));Z=o.Ri*(1-Q)+o.Ro*Q
        o.ust=ob(mesh('kust',np.c_[X_.ravel(),0*X_.ravel(),Z.ravel()],izgara(nk,nz),km,col=o.duvar(-Z).reshape(-1,3)));o.nz,o.nkx=nz,nk
        # kapak lifleri
        o.nf=lif;o.K=44;o.fa=math.pi-np.linspace(-.06,.95,lif);o.fw=np.linspace(0,1,o.K);o.fr=g.uniform(.10,.17,lif);o.fc=g.normal(0,1,(lif,3));o.kap=ob(mesh('kap',*boru(np.zeros((2*lif,o.K,3))+o.fw[None,:,None],.1,7),vet('#ffffff',.6,.25,.12,.05,3.,1.),col=np.repeat(np.tile(C('#ffe0d0')[None]*g.uniform(.8,1.1,(lif,1)),(2,1)),o.K*7,0)))
        # çekirdek: yağ damlaları + köpük hücreleri
        o.n1=230;o.p1=np.c_[g.uniform(-1,1,o.n1),g.uniform(.06,.94,o.n1),g.uniform(-.35,.10,o.n1)];o.s1=g.uniform(.16,.42,o.n1);o.T1=Toplu(o.n1,mat('yag',YAG,'#fff6c8',.8,.14,ic=.16),3);o.n2=20;o.p2=np.c_[np.linspace(-.8,.8,o.n2)+g.normal(0,.03,o.n2),g.uniform(.2,.8,o.n2),g.uniform(-.5,-.2,o.n2)];o.s2=g.uniform(.55,.8,o.n2);o.T2=Toplu(o.n2,mat('kpk','#ffe9b8','#ffffff',.8,.25,ic=.10,tane=.7,tolc=3.5),4);o.T3=Toplu(o.n2,mat('kck','#7a4fc0','#e0d0ff',.6,.3,ic=.14),3);o.e1=g.normal(0,1,(o.n1,3));o.f1=g.random(o.n1)
        al=al_mesh(.86);o.AL=[(ob(al),(i+g.random()*.8)/n_al,g.random()**.5*.80,g.uniform(-.55,math.pi+.55),g.uniform(0,6.28,3)) for i in range(n_al)]
        for y in [o.lu,o.alt,o.ust,o.kap,o.T1.o,o.T2.o,o.T3.o]+[q[0] for q in o.AL]:y.parent=o.E
        o.TM=None;o.R=np.array(Euler((0,aci,0)).to_matrix());o.sekil(0.)
    def d(o,p):return o.R@np.asarray(p,float)
    def duvar(o,z):
        """z: negatif iç yarıçaptan dışa"""
        k=-z-o.Ri;a=ss_(k,.18,.34)[...,None];b=ss_(k,1.02,1.2)[...,None];n=(1+.22*np.sin(k*26))[...,None];return (C('#f0a898')*(1-a)+C('#b03440')*n*a)*(1-b)+C('#f0d0b8')*b
    def h_(o,x):return o.H*np.exp(-np.abs((np.asarray(x,float))/o.L)**3.2)*(1+.045*np.sin(np.asarray(x)*1.25+.6))
    def ust_z(o,x):return -o.Ri+o.h_(x)
    def sekil(o,H,g=0.,t=0.,kap=1.):
        o.H,o.g=H,g;h=o.h_(o.x);cr=g*1.5*np.exp(-np.abs((o.x-o.x0)/1.15)**3)*np.clip(h/3,0,1);zc=h/2;rl=o.Ri-h/2;rr=rl[:,None]+.05*o.nl+cr[:,None]*np.exp(-((o.a[None]-math.pi)/.42)**2);zc=zc+.0
        upd(o.lu,np.stack([o.Xl,rr*np.sin(o.a)[None],zc[:,None]+rr*np.cos(o.a)[None]],-1).reshape(-1,3));pl=(ss_(h,.5,2.)[:,None]*ss_(o.a,1.5,2.5)[None])[...,None];c=C('#d84a50')*(1-pl*.75)+C('#f4b080')*pl*.75;y=(cr[:,None]*np.exp(-((o.a[None]-math.pi)/.42)**2)/1.5).clip(0,1)[...,None];c=c*(1-y)+C('#ffc040')*y;renk_yaz(o.lu,c.reshape(-1,3))
        zu=-o.Ri+h-cr;Q=o.q[None];Z=zu[:,None]*(1-Q)-o.Ro*Q;de=(-o.Ri+h)[:,None]-Z;ct=o.ct*(1+.25*o.nk);w=ss_(Z+.10*o.nk,-o.Ri+.12,-o.Ri-.12)[...,None];cap=ss_(de,ct+.10,ct-.06)[...,None];kn=ss_(h,.9,1.9)[:,None,None];ck=C('#f2b43a')*(1+.35*np.clip(o.nk,-.8,.8))[...,None]+C('#5a1c10')*(.25*np.clip(o.nk2,0,1))[...,None];lf=C('#f6d6c6')*(1+.25*o.nk2)[...,None];ic=(ck*(1-cap)+lf*cap)*kn+lf*(1-kn);c=ic*(1-w)+o.duvar(Z)*w;y=.0+.10*o.nk*(1-w[...,0])
        upd(o.alt,np.stack([np.repeat(o.x[:,None],o.nz,1),y,Z],-1).reshape(-1,3));renk_yaz(o.alt,np.clip(c,0,1).reshape(-1,3))
        # lifler: iki yarı, x0'da kopar ve lümene doğru kıvrılır
        xa,xb=-o.L*1.0,o.L*1.0;P=[];w=o.fw[None];sg=(np.clip(np.sin(o.fa-math.pi/2)*0+1,0,1));ge=np.exp(-((o.fa-math.pi)/.75)**2)[:,None]
        for yn in(0,1):
            e=o.x0+(-1 if yn==0 else 1)*g*1.05*ge;x=(xa+(e-xa)*w) if yn==0 else (xb+(e-xb)*w);hh=o.h_(x);r=o.Ri-hh/2-.07;u=np.clip((w-.72)/.28,0,1)*g*ge;A_=o.fa[:,None]+.02*np.sin(w*30+o.fc[:,:1]*6);p=np.stack([x-(-1 if yn==0 else 1)*0+(-1 if yn==0 else 1)*(-.0+.9*u**2),r*np.sin(A_)-.04+.25*u**2*o.fc[:,1:2],hh/2+r*np.cos(A_)+u**1.6*(2.1+.35*o.fc[:,2:3]+.12*math.sin(t*4))],-1);P.append(p)
        o.kap.hide_render=bool(H*kap<.8);upd(o.kap,boru(np.concatenate(P),(np.tile(o.fr,2)*min(1,H/3)*kap)[:,None]*np.ones((1,o.K)),7)[0])
        # çekirdek
        def ic_(p,s,mn):x=p[:,0]*o.L*.86;h=o.h_(x)-o.ct-.12;z=-o.Ri+.1+p[:,1]*h;return np.c_[x,p[:,2]*1.,z],s*np.clip((h-mn)/1.2,0,1)
        P1,S1=ic_(o.p1,o.s1,.6);P2,S2=ic_(o.p2,o.s2,1.4);cr1=np.interp(P1[:,0],o.x,zu);k=ss_(P1[:,2],cr1-.05,cr1+.35)*(g>.02);S1=S1*(1-k);o.P1,o.S1=P1,S1;o.T1.kare(P1,S1+1e-4);k=ss_(P2[:,2],np.interp(P2[:,0],o.x,zu)-.5,np.interp(P2[:,0],o.x,zu)-.1)*(g>.02);S2=S2*(1-k);o.T2.kare(P2+[0,-.05,0],S2+1e-4);o.T3.kare(P2+[.1,-.42,.05],S2*.45+1e-4)
    def kan(o,t,F,tik=0.,xc=0.,k=1.,hiz=1.):
        for q,f,r_,b,e in o.AL:
            x=-o.X+2*o.X*((f+F)%1)
            if tik>0:x=(xc-1.-(xc-1.-x)*(1-.30*tik)) if x<xc else x+30*tik**1.6
            h=float(o.h_(x));R=o.Ri-h/2-.62;q.location=(x,r_*R*math.sin(b),h/2+r_*R*math.cos(b));q.rotation_euler=e+t*1.1*hiz;q.scale=((k if abs(x)<o.X else 0)*(1-.0*tik)+1e-3,)*3
    def trom_kur(o,n=26,tohum=5):
        """trombositler: kandan gelip yırtığa yapışır; trom(t,z(i)->0..1)"""
        g=np.random.default_rng(tohum);TM=trombosit(.46);o.TP=[]
        for i in range(n):x=o.x0+g.normal(0,1.15);o.TP.append((ob(TM[i%4]),x,g.uniform(-.25,1.5),g.uniform(0,1.),g.uniform(0,6.28,3),g.uniform(-1.4,1.8)));o.TP[-1][0].parent=o.E
    def trom(o,t,q,sis=0.):
        for i,(m,x,y,z,e,b) in enumerate(o.TP):
            k=q(i/len(o.TP));zu=float(np.interp(x,o.x,-o.Ri+o.h_(o.x)-o.g*1.5*np.exp(-np.abs((o.x-o.x0)/1.15)**3)));h=np.array([x,-.35-.25*z+.6*y*0,zu+.35+z*1.3]);p0=np.array([-o.X*.9+3*z,.3,1.6+b]);w=ss(0,1,k);m.location=Vector(p0*(1-w)+h*w+np.array([0,0,1.6*math.sin(w*math.pi)]));m.rotation_euler=e+t*1.4*(1-w);m.scale=((1. if k>0 else 0)*(1+.35*sis)+1e-3,)*3
    def pihti_kur(o,n=260,tohum=8,sag=4.6,sol=3.2):
        """lümeni dolduran pıhtı; pihti(k) 0..1"""
        g=np.random.default_rng(tohum);o.H=o.H or 4.3;P=[]
        while len(P)<n:
            x=g.uniform(-sol,sag);h=float(o.h_(x+o.x0));R=o.Ri-h/2-.25;a=g.uniform(-.35,math.pi+.35);r=g.random()**.5*R;P.append((x+o.x0,r*math.sin(a),h/2+r*math.cos(a)))
        o.PP=np.array(P);c=np.array([o.x0,-.2,float(o.ust_z(o.x0))-.4]);dd=np.linalg.norm((o.PP-c)*[.62,.5,1],axis=1);o.ps=np.argsort(np.argsort(dd))/n;o.pr=g.uniform(.42,.82,n);o.PT=Toplu(n,mat('pht','#7a0a1a','#ff6a60',.6,.22,ic=.08,tane=.5,tolc=2.4),3);o.PT.o.parent=o.E;al=al_mesh(.80);o.PA=[(ob(al),j,g.uniform(0,6.28,3)) for j in g.choice(n,54,False)]
        for q in o.PA:q[0].parent=o.E
        m=90;K=16;i=g.integers(0,n,m);w=np.linspace(0,1,K)[None,:,None];A=o.PP[i];D=g.normal(size=(m,3))*[2.6,.9,1.5];o.fy=A[:,None]+D[:,None]*(w-.5)+.35*np.sin(w*7+g.uniform(0,6,(m,1,3)));o.fy[...,1]-=.35;zu=-o.Ri+o.h_(o.fy[...,0]);o.fy[...,2]=np.clip(o.fy[...,2],zu,o.Ri-.1);o.fs=np.repeat(o.ps[i][:,None],K,1);o.FB=ob(mesh('fbr',*boru(o.fy,.06,6),mat('fbr','#ffe9b0','#ffffff',.9,.3,ic=.35)));o.FB.parent=o.E
    def pihti(o,k,t=0.):
        q=np.clip((k*1.12-o.ps)*9,0,1);q=q*q*(3-2*q);o.PT.kare(o.PP,o.pr*q+1e-4);upd(o.FB,boru(o.fy,.062*np.clip((k*1.12-o.fs-.04)*9,0,1)+1e-4,6)[0])
        for m,j,e in o.PA:m.location=Vector(o.PP[j]+[0,-.45,0]);m.rotation_euler=e;m.scale=(q[j]+1e-3,)*3
def arka():dip(190,9.,('#b8383e','#8a1f2a'),'#5a0f1c')
def v1():
    """atan kalpten koronere dalış; damarın iç duvarı yırtılır"""
    lens(34);fon();isik(1.55,1.);K1=Kume();H=Kalp(guc=1.2);p=H.lad(3.2);K1.bitti();K2=Kume();arka();D=Koroner(n_al=80);K2.bitti();fl=isikli(9.,'#ff8a5a',1.2);f=faz(1.25);F=faz(.10)
    def kare(u,t):
        a=u<.42;K1.gor(a);K2.gor(not a);fl.hide_render=True
        if a:
            H.kare(f(u),lambda g,v:.35+.65*np.clip(np.sin(g*1.4-t*7),0,1));w=ss(.12,.42,u)**1.6;h=np.array([0,0,1.5])*(1-w)+p*w;kamera(lerp(31,1.9,w),lerp(-.36,.18,ss(0,.42,u)),lerp(.05,.0,u),h);anc('kor',H.lad(2.2));anc('yir',(0,0,0))
        else:
            g=ss(.62,.80,u);D.sekil(4.1,g,t);D.kan(t,F(u));z=ss(.40,.62,u);kamera(lerp(lerp(13,31,z),25,ss(.66,1,u)),lerp(-.34,.20,ss(.42,1,u)),lerp(.02,.10,u),D.d((lerp(0,-1.4,ss(.6,.9,u)),0,-.6)));anc('yir',D.d((D.x0,-.5,D.ust_z(D.x0)+.6)));anc('kor',(0,0,0))
    return kare
def v2():
    """koronerler ışık ışık dolar; damarın duvarında plak büyür"""
    lens(34);fon();isik(1.55,1.);K1=Kume();H=Kalp(guc=1.5);p=H.lad(3.6);K1.bitti();K2=Kume();arka();D=Koroner(n_al=80);K2.bitti();f=faz(1.15);F=faz(.11)
    def kare(u,t):
        a=u<.50;K1.gor(a);K2.gor(not a)
        if a:
            on=lerp(-.5,15,ss(.02,.34,u));H.kare(f(u),lambda g,v:np.clip((on-g)*1.2,0,1)*(.55+.45*np.clip(np.sin(g*1.6-t*8),0,1)));w=ss(.36,.50,u)**1.7;h=np.array([0,0,1.5])*(1-w)+p*w;kamera(lerp(lerp(26,32,ss(0,.3,u)),2.,w),lerp(-.46,.24,ss(0,.5,u)),.05,h);anc('kor',H.lad(4.2));anc('kas',(-1.6,-3.6,-1.5))
        else:
            H_=lerp(.0,4.3,ss(.56,.94,u));D.sekil(H_,0,t);D.kan(t,F(u));kamera(lerp(24,33,ss(.48,.66,u)),lerp(-.30,.22,ss(.5,1,u)),.08,(0,0,0));anc('plk',D.d((1.6,-.4,-4.2+.6*H_)));anc('kor',(0,0,0));anc('kas',(0,0,0))
    return kare
def v8():
    """plağın içi: yağ ve köpük hücreleri; üstte incecik kapak"""
    lens(34);fon();isik(1.5,1.05);arka();D=Koroner(n_al=70,kapak=.34);F=faz(.07);par=isikli(1.,'#fff0c0',.8);par.parent=D.E
    def kare(u,t):
        D.sekil(4.5,0,t);D.kan(t,F(u));y=ss(.46,.62,u);x=lerp(-6.,6.,ss(.56,.92,u));koy(par,(x,-.5,D.ust_z(x)),.9*y*(1-ss(.93,1,u))+1e-3);c=lerp(1,0,ss(.40,.62,u));p=D.d((.8,0,-2.4));q=D.d((.4,0,D.ust_z(.4)-.3));kamera(lerp(lerp(23,17,ss(0,.4,u)),19,y),lerp(-.40,.26,u),lerp(.10,.02,u),p*c+q*(1-c));anc('ici',D.d((D.P1[40][0]*0+1.8,-.6,-2.4)));anc('kpk',D.d((-1.5,-.3,D.ust_z(-1.5))))
    return kare
def v3():
    """kapak yırtılır, yağ kana dökülür, trombositler yapışır"""
    lens(34);fon();isik(1.5,1.05);arka();D=Koroner(n_al=66);D.trom_kur(30);F=faz(.11,.07,.3,.8);g=np.random.default_rng(4);n=90;SP=Toplu(n,mat('dk',YAG,'#fff6c8',.9,.14,ic=.22),3);SP.o.parent=D.E;sf=g.random(n);se=g.normal(0,1,(n,3));sr=g.uniform(.14,.34,n)
    def kare(u,t):
        k=ss(.10,.26,u);D.sekil(4.4,k*(1-.35*ss(.6,.95,u)),t);D.kan(t,F(u));w=np.clip((u-.14-.30*sf)/.42,0,1);x=D.x0+.7*se[:,0]*np.minimum(1,w*5)*.8+15*w**1.5;z=np.interp(x,D.x,-D.Ri+D.h_(D.x))-.9+np.minimum(1,w*7)*1.6+(1.1+.6*se[:,2])*np.sin(np.minimum(1,w*1.6)*math.pi/2);SP.kare(np.c_[x,-.2+.6*se[:,1]*w,np.minimum(z,3.4)],sr*(w>0)*np.minimum(1,w*12)*(1-ss_(w,.8,1.))+1e-4)
        D.trom(t,lambda i:np.clip((u-.34-.42*i)/.16,0,1),ss(.8,.95,u));c=D.d((D.x0+.3,0,D.ust_z(D.x0)+.6));kamera(lerp(27,17.5,ss(.0,.5,u)),lerp(-.38,.28,u),lerp(.12,.02,u),D.d((0,0,0))*(1-ss(0,.4,u))+c*ss(0,.4,u));anc('kap',D.d((D.x0-2.,-.3,D.ust_z(D.x0-2.)+.2)));anc('trm',np.array(D.d(D.TP[4][0].location[:])));anc('yag',D.d((D.x0+2.6,-.4,D.ust_z(D.x0+2.6)+1.)))
    return kare
def v4():
    """pıhtı lümeni doldurur; alyuvarlar yığılır, ötesi boşalır ve solar"""
    lens(34);fon();isik(1.5,1.05);arka();D=Koroner(n_al=96);D.sekil(4.4,.9);D.pihti_kur();D.trom_kur(26);F=faz(.10,.0,.12,.46);sol=ob(mesh('gol',*kure(7.,4),mat('gl','#2a2a58','#6a70b0',.3,.6,ic=.02,camsi=True,alfa=.0)));sol.hide_render=True
    def kare(u,t):
        k=ss(.02,.50,u);D.sekil(4.4,.9,t);D.pihti(k,t);D.trom(t,lambda i:1.,.2);D.kan(t,F(u),ss(.36,.80,u),D.x0-2.2,1.,1-ss(.3,.5,u));w=ss(.52,.80,u);kamera(lerp(lerp(24,30,ss(0,.45,u)),36,w),lerp(-.34,.26,u),lerp(.10,.04,u),D.d((lerp(-.8,2.6,w),0,0)));anc('pht',D.d((D.x0+.4,-1.4,1.4)));anc('bos',D.d((8.6,-.5,.6)))
    return kare
def hucre_kas(L_=8.6,r=1.55,tohum=1,nz=54,na=26):
    """çizgili kalp kası hücresi (ekseni z): v,f,renk,şerit"""
    z=np.linspace(-1,1,nz);R=r*np.clip(1-np.abs(z)**9,0,1)**.5;a=np.linspace(0,2*math.pi,na,endpoint=False);Z,A_=np.meshgrid(z*L_/2,a,indexing='ij');RR=R[:,None]*(1+.10*np.sin(A_*3+tohum)+.05*np.sin(Z*1.3+tohum));w=(.5+.5*np.sin(Z*6.6+.3*np.sin(A_*2)))[...,None];RR=RR*(1+.03*(w[...,0]-.5));c=C('#ff8a78')*w+C('#a81c30')*(1-w);return np.stack([RR*np.cos(A_),RR*np.sin(A_),Z],-1).reshape(-1,3),izgara(nz,na,True),c.reshape(-1,3)
def halka_kesit(Rin=2.7,Rd=6.1,nr=70,na=200,boy=9.):
    """kalbin enine kesiti: sol karıncık halkası (kesit y=0'da), arkaya uzanan duvar"""
    r=np.linspace(0,1,nr);a=np.linspace(0,2*math.pi,na,endpoint=False);Q,A_=np.meshgrid(r,a,indexing='ij');return Q,A_
def v5():
    """hücreler solar ve kasılmayı bırakır; sonra kalp kesitinde zarar içten dışa ilerler"""
    lens(34);fon();isik(1.7,1.05);g=np.random.default_rng(5);K1=Kume();dip(120,7.,('#a8404a','#7a2430'),'#4a0f1c');m=vet('#ffd0bc',.6,.26,.08,.12,2.4,.9);HU=[];ME=[]
    for i in range(-3,4):
        for j in range(-2,3):
            v,f,c=hucre_kas(8.6,1.6,i*3+j);o=ob(mesh('hk',v,f,m,col=c));p=np.array([i*3.1+.2*math.sin(j*3),.9*(i%2),(j+(.5 if i%2 else 0))*8.75]);HU.append((o,v,c,p,.16+.26*g.random()+.012*abs(i)))
    nm=150;MP=np.c_[g.uniform(-7,7,nm),0*np.arange(nm)-1.9,g.uniform(-13,13,nm)];MT=Toplu(nm,parla_mat('#ffd24a',1.5),2);mf=g.random(nm);K1.bitti();K2=Kume()
    Q,A_=halka_kesit();nr,na=Q.shape;nn=gur(np.c_[(np.cos(A_)*(1+Q)*4).ravel(),(np.sin(A_)*(1+Q)*4).ravel(),0*Q.ravel()],.9,1.).reshape(nr,na);lf=np.sin(A_*46+Q*7+nn*3)*.5+.5;hm=vet('#ffd8c8',.4,.26,.07,.22,2.,1.);on=ob(mesh('kst',np.zeros((nr*na,3)),izgara(nr,na,True)[:,::-1].copy(),hm,col=np.zeros((nr*na,3))));
    def boru_(ad,mt):return ob(mesh(ad,np.zeros((24*na,3)),izgara(24,na,True),mt))
    dis_=boru_('ds',et('ds','#c8404a','#8a1f2c','#ffc8b8',.5,.26,ic=.06,lek=.4,tb=.25));icb=boru_('ib',et('ib','#d85a5c','#a02c38','#ffd0c0',.5,.24,ic=.06,lek=.5,tb=.3));yb=np.linspace(0,9,24)
    kn=ob(mesh('kn',np.zeros((nr*na,3)),izgara(nr,na,True)[:,::-1].copy(),mat('kn','#8a0c1a','#ff6a5a',.4,.12,ic=.10)));rv=_yolk([(-5.4,0,4.4),(-8.6,0,3.0),(-9.8,0,-.4),(-8.4,0,-3.6),(-5.0,0,-4.8)],90);rvm=et('rv','#d0525a','#98303c','#ffc8b8',.5,.26,ic=.06,lek=.5,tb=.25)
    X=np.array([rv+[0,y,0] for y in np.linspace(0,8,14)]);tek(rv,.62,'rv',rvm,14);ob(mesh('rva',X.reshape(-1,3),izgara(14,90),rvm))
    yr=np.clip(1-np.abs(np.angle(np.exp(1j*(A_-.9))))/1.25,0,1)**.55;kr=[tek(_yolk([(math.cos(a)*r,y,math.sin(a)*r) for a,r,y in ((x,6.45,-.1),(x+.03,6.6,4),(x-.04,6.5,8.5))],30),.42,'kr',et('kr%d'%i,c,'#701020','#ffb0a0',.6,.2,ic=.12,lek=.5),12) for i,(x,c) in enumerate(((.9,'#5a4a68'),(2.7,'#e8303a'),(-1.,'#e8303a')))];K2.bitti();f=faz(1.2,.8,.3,.8);ol=C('#4a2a4e');so=C('#a09098')
    def kare(u,t):
        a=u<.50;K1.gor(a);K2.gor(not a)
        if a:
            ph=(t*1.15)%1;s0=ss(0,.16,ph)*(1-ss(.26,.62,ph))
            for i,(o,v,c,p,b) in enumerate(HU):
                k=ss(b,b+.12,u);s=s0*(1-k);upd(o,v*[1+.10*s,1+.10*s,1-.13*s]);o.location=Vector(p*[1,1,1-.13*s0*(1-ss(.2,.42,u))]);renk_yaz(o,c*(1-.75*k)+so*.62*k)
            MT.kare(MP+.15*np.sin(t*2+mf[:,None]*30),.34*np.clip(1.25-ss(.04,.42,u)*1.5-mf*.25,0,1)*(1+.3*np.sin(t*9+mf*20))+1e-4);kamera(lerp(24,29,u*2),lerp(-.34,.12,u*2),lerp(.12,.02,u*2),(0,0,0));anc('huc',(HU[17][3]+[0,-1.6,1.]));anc('ici',(0,0,0))
        else:
            s=vur(f(u))[0];w=ss(.60,.96,u);on_=np.clip((w*1.05*yr-Q+.06*nn)*7,0,1)*(yr>.02);ls=1-ss_(yr,.0,.35)*.85*ss(.5,.6,u);kk=s*ls;ri=2.7*(1-.24*kk);ro=6.1*(1-.06*kk);Rr=ri*(1-Q)+ro*Q;Rr=Rr+.22*np.exp(-(Q/.12)**2)*np.sin(A_*9)
            upd(on,np.stack([Rr*np.cos(A_),-.05+.12*nn,Rr*np.sin(A_)],-1).reshape(-1,3));c=(C('#d8505a')*(.72+.38*lf)[...,None]);sl=(ss_(yr,.05,.4)*.55*ss(.5,.62,u))[...,None];c=c*(1-sl)+so*.7*sl;c=c*(1-on_[...,None])+ol*(.7+.4*lf)[...,None]*on_[...,None];renk_yaz(on,np.clip(c,0,1).reshape(-1,3))
            for o,R in((dis_,ro[None] if np.ndim(ro)==1 else ro[-1:]),(icb,(ri+.22*np.sin(A_[0]*9))[None] if np.ndim(ri)==1 else ri[:1]+.22*np.sin(A_[:1]*9))):upd(o,np.stack([np.repeat(R*np.cos(A_[:1]),24,0),np.repeat(yb[:,None],na,1),np.repeat(R*np.sin(A_[:1]),24,0)],-1).reshape(-1,3))
            q=Q*(ri[:1]);upd(kn,np.stack([q*np.cos(A_),3.2+0*Q,q*np.sin(A_)],-1).reshape(-1,3));kamera(lerp(26,40,ss(.5,.7,u)),lerp(-.52,.16,ss(.5,1,u)),lerp(.16,.04,u),(lerp(0,-1.6,ss(.5,.7,u)),0,0));anc('ici',(3.1*math.cos(.9),-.4,3.1*math.sin(.9)));anc('huc',(0,0,0))
    return kare
KS_=[(1.6,-6.2,47.),(3.4,-2.,51.5),(3.6,2.4,55.5),(1.8,5.0,60.5),(0,4.8,65.5)];_sy=Govde.sinyal_yolu
def _sy2(o,ad,hedef='beyin'):
    if ad!='kalp':return _sy(o,ad,hedef)
    om=_yolk(o.OM,200);j=int(np.argmin(np.abs(om[:,2]-65.5)));P=np.concatenate([_yolk(KS_,90),om[:j][::-1],[[0,2.,84],[0,0,86]]]);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,l[-1],160);return np.stack([np.interp(q,l,P[:,i]) for i in range(3)],1)
Govde.sinyal_yolu=_sy2
def tikali(G,p=(2.6,-6.6,47.6),r=1.5):
    """kalpte tıkalı damarın beslediği solgun bölge + kırmızı nokta"""
    q=np.load(os.path.join(_d,'kalp.npz'));c=q['c'].astype(float);h=q['v'].astype(float);M=ob(mesh('tk',*kure(1.,3),parla_mat('#ff3a20',2.2)));M.visible_shadow=False;b=np.exp(-(((h-[2.0,-2.4,-2.6])/[2.6,2.6,3.2])**2).sum(1))[:,None];renk_yaz(G.O['kalp'][0],c*(1-.85*b)+C('#5a4a66')*.85*b)
    def kare(u,t,k=1.):koy(M,p,r*k*(1+.16*math.sin(t*8))+1e-3)
    return kare
def v11():
    """kalp ve kol sinirleri omurilikte buluşur; beyin yeri karıştırır, kol ve çene ağrır"""
    def ek(G):
        T_=tikali(G,r=1.7);s=G.M['omurilik'];tek(_yolk(KS_,60),np.linspace(.20,.42,60),'ks',s,9);BL=isikli(1.,'#ffe27a',1.1);AG=[(isikli(1.,'#ff4a20',.8),np.array(p,float),r) for p,r in(((23.6,-3.,38),5.2),((26.,-4.,24),4.2),((3.2,-7.4,74.5),3.6))]
        def fn(u,t,_):
            T_(u,t);koy(BL,(0,3.4,66),2.7*ss(.20,.30,u)*(1-.55*ss(.5,.7,u))*(1+.12*math.sin(t*9))+1e-3)
            for i,(o,p,r) in enumerate(AG):koy(o,p,r*ss(.60+.05*i,.70+.05*i,u)*(1+.12*math.sin(t*7+i))+1e-3)
        return fn
    return govde_sahne([(0,(56,.10,.02,(4,-1,50))),(.16,(66,.30,.03,(8,0,54))),(.34,(44,.62,.06,(2,0,65))),(.50,(52,.10,.08,(0,0,80))),(.70,(112,-.06,.04,(10.5,0,55))),(1,(106,.08,.04,(10.5,0,56)))],sinyal=[('kalp',.05,.40),('kol',.05,.40)],parla={'beyin':[(.36,0),(.46,1.),(1,.4)],'omurilik':[(.04,0),(.2,.7),(1,.4)],'kalp':[(0,.6),(.4,.2)]},capa={'bul':(0,1.5,66),'kolu':(21.6,-5.,47),'cene':(3.0,-9.,74.5)},nabiz=(1.4,),gizle=('mide','bagirsak'),ek=ek)
def v12():
    """beyin böbrek üstü bezlerini uyarır; adrenalin kalbe gider, kalp hızlanır ama damar kapalı"""
    def ek(G):
        T_=tikali(G,r=1.9)
        return lambda u,t,_:T_(u,t,.35+.65*ss(.62,.8,u))
    return govde_sahne([(0,(60,-.40,.08,(0,0,80))),(.14,(110,-.10,.05,(1,0,60))),(.30,(48,.46,.0,(4,0,37))),(.44,(46,.36,.0,(3,0,38))),(.66,(42,-.06,.03,(1.4,-1,49))),(1,(34,.16,.02,(1.8,-1,48)))],sinyal=[('beyin>adrenal',.06,.26),('beyin>adrenal2',.06,.26)],akis=[('adrenal','kalp','#ffb020',.28,.56,60),('adrenal2','kalp','#ffb020',.28,.56,60)],parla={'beyin':[(0,.9),(.2,.4)],'adrenal':[(.20,0),(.30,1.3),(.7,.6)],'kalp':[(.52,0),(.64,.8),(1,.6)]},nabiz=(1.2,2.7,.50,.72),gizle=('mide','bagirsak','karaciger'),capa={'tik':(2.6,-7.2,47.6)},ek=ek)
def birik(G):
    """zayıf kalp; akciğerde biriken sıvı, böbrekte tutulan su"""
    T_=tikali(G,r=1.2);g=np.random.default_rng(4);P=[];F_=[]
    for o,v,y in G.O['akciger']:
        i=g.choice(np.flatnonzero(v[:,1]<np.percentile(v[:,1],55)),210,False);P.append(v[i]*[1,1.0,1]+[0,-.15,0]);z=v[i][:,2];F_.append((z-v[:,2].min())/(np.ptp(v[:,2])))
    P=np.concatenate(P);f=np.concatenate(F_);S_=Toplu(len(P),mat('siv','#5ab8ff','#e8f8ff',1.,.08,ic=.30,camsi=True,alfa=.6),3);s=g.uniform(.35,.85,len(P));BP=[]
    for y in(1,-1):d=g.normal(size=(60,3));d/=np.linalg.norm(d,axis=1)[:,None];d[:,1]=-np.abs(d[:,1]);BP.append(BOB[y]+d*[2.7,2.2,4.7]*1.08)
    BP=np.concatenate(BP);bs=g.uniform(.25,.6,120);bf=g.random(120);B_=Toplu(120,mat('su','#4ac8ff','#ffffff',1.,.08,ic=.4,camsi=True,alfa=.65),3)
    def fn(u,t,_):
        T_(u,t,.8);k=ss(.12,.46,u)*.72;S_.kare(P+[0,0,.15]*np.sin(t*2+s*40)[:,None],s*np.clip((k-f)*6,0,1)+1e-4);w=np.clip(ss(.56,.86,u)*1.5-bf*.5,0,1);B_.kare(BP+(BOB[1]*0+np.array([0,-.3,0])),bs*w*(1+.1*np.sin(t*4+bf*20))+1e-4)
    return fn
def v13():return govde_sahne([(0,(44,-.10,.03,(1.4,-1,49))),(.14,(62,-.26,.04,(0,0,52))),(.42,(66,.16,.04,(0,0,53))),(.58,(52,.30,.0,(1,0,33))),(.80,(56,-.10,.0,(0,0,32))),(1,(84,.06,.03,(0,0,42)))],parla={'kalp':[(0,-.2),(1,-.3)],'akciger':[(.10,0),(.3,.35),(.6,0)],'bobrek':[(.50,0),(.62,.7),(1,.4)]},akis=[('bobrek','kalp','#4ac8ff',.78,.96,40),('bobrek2','kalp','#4ac8ff',.78,.96,40)],nabiz=(1.7,),nefes=(.55,),gizle=('mide','bagirsak','karaciger'),capa={'aks':(-7,-6.5,45),'bobs':(-6.4,-1.,30.)},ek=birik)
def ymesh(r=1.,renk='#7fd0ff',ic=.22):
    """Y biçimli antikor: kollar +z'ye açılır, sap -z'de, orta nokta 0"""
    m=mat('ab'+renk,renk,'#ffffff',.85,.22,ic=ic);kv,kf=kure(1,2);T3=[(0,0,-1.25,.31),(.85,0,1.,.33),(-.85,0,1.,.33),(0,0,0,.33)];V_=[];F_=[];b=0
    for a,c,q in(((0,0,-1.25),(0,0,0),.22),((0,0,-.05),(.85,0,1.),.20),((0,0,-.05),(-.85,0,1.),.20)):v,f=tupler([_yolk([a,c],12)],1.28*q*(1+.05*np.sin(np.linspace(0,1,12)*12))[None],10);V_.append(v);F_+=[tuple(x) for x in f+b];b+=len(v)
    for q in T3:V_.append(kv*q[3]+np.array(q[:3]));F_+=[tuple(x) for x in kf+b];b+=len(kv)
    return mesh('ab',np.concatenate(V_)*r,F_,m)
def troponin(r=.5):
    """üç parçalı troponin: turkuaz üçlü"""
    v,f=kure(1,3);P=[];
    for i,(p,q) in enumerate((((-.7,0,0),.62),((.25,.1,.35),.72),((.95,-.05,-.35),.5))):P.append(v*(1+gur(v+i*5,1.6,.20))[:,None]*q+p)
    return mesh('trp',np.concatenate(P)*r,np.concatenate([f+i*len(v) for i in range(3)]),mat('trp','#2ce0d0','#eafffc',.9,.2,ic=.35))
def v9():
    """ölen hücrelerden troponin sızar, kana karışır; testte antikorlar yakalar"""
    lens(34);fon(renk='#4a1236');isik(1.7,1.05);g=np.random.default_rng(6);K1=Kume();dip(150,8.,('#8a4a5a','#5a2a3a'),'#2c1020');m=vet('#ffe0d8',.6,.26,.08,.2,2.4,.9);YR=[(-3.6,0,6.),(.1,.6,7.4),(3.8,0,5.6)];HU=[]
    for i,p in enumerate(YR):
        v,f,c=hucre_kas(9.6,1.75,i*4+1);d=np.exp(-((v[:,2]+2.4-1.2*(i==1))/1.3)**2)*np.clip(-v[:,1]/1.75,0,1);n=gur(v,1.6,1.);v=v-np.c_[0*d,-v[:,1]*0,0*d]+np.c_[0*d,.9*d*(1+.8*n),0*d];k=np.clip(d*1.3+.3*n*d,0,1)[:,None];c=(c*.35+C('#a09098')*.6)*(1-k)+C('#2a0c1c')*k;HU.append(ob(mesh('hk',v,f,m,col=c),p))
    R=2.7;x=np.linspace(-18,18,150);a=np.linspace(0,2*math.pi,80,endpoint=False);X,A_=np.meshgrid(x,a,indexing='ij');zd=-7.2;dv=ob(mesh('duv',np.c_[X.ravel(),(R*np.cos(A_)).ravel(),(R*np.sin(A_)).ravel()+zd],izgara(150,80,True),mat('duv','#ee4a50','#ffc4b4',.9,.22,ic=.10,camsi=True,alfa=.16,tane=.35,tolc=1.1)));dv.visible_shadow=False;al=al_mesh(.95);AL=[(ob(al),g.random(),g.random()**.5*1.7,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(34)];TM=troponin(.42);n=80;TR=[]
    for i in range(n):p=np.array(YR[i%3])+[g.normal(0,.6),-1.7,-2.4+1.2*(i%3==1)+g.normal(0,.6)];TR.append((ob(TM),p,g.random(),g.normal(size=3),g.uniform(-1.,1.)))
    JT=min(range(n),key=lambda i:abs(TR[i][2]-.85)+.2*abs(TR[i][1][0]+.5)+.1*abs(TR[i][3][0]+.5));K1.bitti();K2=Kume();pl=et('pl','#2a3a6a','#1a2448','#9ab8ff',.5,.3,ic=.06,lek=.5,tb=.1,to=.8,coat=1.);xx=np.linspace(-14,14,60);yy=np.linspace(-9,14,50);PX_,PY_=np.meshgrid(xx,yy,indexing='ij');ob(mesh('pl',np.c_[PX_.ravel(),PY_.ravel(),-6.2+.10*np.sin(PX_.ravel()*1.3)*np.cos(PY_.ravel())],izgara(60,50),pl));YM=ymesh(1.35,'#ffc24a',.26);YS=[(i*3.5+(j%2)*1.75,j*3.2-3.,-4.45) for i in range(-3,4) for j in range(0,5)];YY=[ob(YM,p,(0,0,g.uniform(-.5,.5))) for p in YS];TB=troponin(.62);TT=[(ob(TB),np.array(p)+[0,-.1,2.05],g.random(),g.normal(size=3)) for p in YS];HL=[isikli(1.5,'#58fff0',.22) for _ in YS];al2=al_mesh(1.5);A2=[(ob(al2),g.uniform([-9,-3,-1],[9,10,13]),g.uniform(0,6.28,3)) for _ in range(22)];K2.bitti()
    def kare(u,t):
        b=u<.54;K1.gor(b);K2.gor(not b)
        if b:
            for q,f_,r_,b_,e in AL:q.location=(lerp(-17,17,(f_+t*.11)%1),r_*math.cos(b_),zd+r_*math.sin(b_));q.rotation_euler=e+t*1.2
            for o,p,f_,e,y in TR:
                w=np.clip((u-.06-.28*f_)*3.2,0,1);a1=min(1,w/.6);a2=max(0,(w-.6)/.4);h=np.array([p[0]*.8+e[0]*.6,-.9,zd+1.2*y]);q=p*(1-a1)+h*a1+np.array([.9*math.sin(a1*5+e[1]),-1.6*math.sin(a1*math.pi),0]);q[0]+=9*a2**1.4;koy(o,q,min(1,w*8)*(1.25-.25*a1),e*3+t*1.1)
            y=ss(.10,.40,u);kamera(lerp(26,35,y),lerp(-.34,.16,ss(0,.54,u)),lerp(.04,.06,u),(0,0,lerp(4.4,-.6,y)));anc('hcr',(-3.6,-1.8,8.6));anc('trp',TR[JT][0].location);anc('knd',(-3.2,-2.4,zd-1.))
        else:
            for i,(o,h,f_,e) in enumerate(TT):q=ss(.56+.24*f_,.68+.24*f_,u);p0=h+np.array([3*e[0],-1+2*e[1],13+3*e[2]]);koy(o,p0*(1-q)+h*q+.10*np.sin(t*2+e*5),1.,e*2*(1-q)+t*(1-q));koy(HL[i],h,ss(.67+.24*f_,.71+.24*f_,u)*(1+.12*math.sin(t*8+i))+1e-3)
            for o,p,e in A2:koy(o,p+[.4*math.sin(t+p[0]),0,.5*math.sin(t*.8+p[1])],1.,e+t*.4)
            kamera(lerp(24,29,ss(.54,1,u)),lerp(-.34,.22,ss(.54,1,u)),lerp(.30,.20,u),(0,0,lerp(-1.6,-.4,ss(.54,1,u))));j=17;anc('trp',TT[j][0].location);anc('hcr',(0,0,0));anc('knd',(0,0,0))
    return kare
def v6():
    """balon plağı ezer, stent açık tutar, kan döner; ölen kasta soluk yara dokusu"""
    lens(34);fon();isik(1.5,1.05);K1=Kume();arka();D=Koroner(n_al=84);D.sekil(4.4,.9);D.pihti_kur();F=faz(.0,.13,.40,.52);n=46;yl=lambda x0,x1:np.c_[np.linspace(x0,x1,n),0*np.linspace(0,1,n)+.15,0*np.linspace(0,1,n)]
    tl=tek(yl(-22,10),.16,'tel',mat('tl','#dfe8f4','#ffffff',.8,.12,ic=.14),10);kt=tek(yl(-26,-4.5),.58,'kat',mat('kat','#3a7ae0','#d0e6ff',.8,.18,ic=.14),18);q=np.linspace(0,1,60);BL=ob(mesh('bln',*boru([np.c_[q*11-5.5,0*q,0*q]],np.ones((1,60)),40),mat('bln','#7ad0ff','#ffffff',1.,.06,ic=.10,camsi=True,alfa=.26)));BL.visible_shadow=False
    nx,na=9,9;xs=np.linspace(-5.4,5.4,nx*2+1);E_=[]
    for i in range(len(xs)-1):
        for j in range(na):a=(j+(i%2)*.5)*2*math.pi/na;E_+=[(xs[i],a,xs[i+1],a+math.pi/na),(xs[i],a,xs[i+1],a-math.pi/na)]
    E_=np.array(E_);w=np.linspace(0,1,7)[None];sx=E_[:,:1]+(E_[:,2:3]-E_[:,:1])*w;sa=E_[:,1:2]+(E_[:,3:4]-E_[:,1:2])*w;sm=mat('stn','#e8eef8','#ffffff',.9,.14,ic=.16);sm.node_tree.nodes['P'].inputs['Metallic'].default_value=.6;ST_=ob(mesh('stn',*tupler(np.zeros((len(E_),7,3))+w[...,None],.12,6),sm))
    for o in(tl,kt,BL,ST_):o.parent=D.E
    K1.bitti();K2=Kume();H=Kalp(guc=1.1);K2.bitti();f=faz(1.15);yb=lambda v:np.clip(1.5*np.exp(-(((v-[1.5,-2.2,-4.2])/[1.9,2.4,1.9])**2).sum(1))-.25,0,1)
    def kare(u,t):
        b=u<.62;K1.gor(b);K2.gor(not b)
        if b:
            gi=ss(.0,.14,u);s=ss(.16,.30,u);ge=ss(.36,.46,u);H_=lerp(4.4,1.25,s);D.sekil(H_,.9*(1-s),t,1-s*.0);D.pihti(1-ss(.12,.26,u),t);D.kan(t,F(u),0.,k=ss(.34,.42,u) if u>.34 else 0.);zc=H_/2;R0=.75;rt=D.Ri-H_/2-.22;r=lerp(R0,rt,s);z0=lerp(4.4/2+.4,zc,s);dx=-15*(1-gi);c=-20*ge
            for o in(tl,kt):o.location=(dx+c,0,z0)
            rb=(.62+(r-.62)*np.clip(np.sin(np.clip(q,0,1)*math.pi)*3.2,0,1)**.8)*(1-.72*ss(.32,.38,u));v=boru([np.c_[q*11.6-5.8,0*q,0*q]],rb[None],40)[0];upd(BL,v+[dx+c-.2,0,z0]);BL.hide_render=bool(c<-18);rs=r+.08;upd(ST_,tupler(np.stack([sx*(1-.0*s)+dx,rs*np.cos(sa),z0+rs*np.sin(sa)],-1),.13,6)[0]);kamera(lerp(31,27,ss(0,.5,u)),lerp(-.34,.24,ss(0,.6,u)),lerp(.10,.04,u),(0,0,0));anc('bln',D.d((1.2+dx+c,-r,z0)));anc('stn',D.d((3.0,-rs,zc)));anc('yar',(0,0,0))
        else:
            H.kare(f(u),lambda g,v:.35+.55*np.clip(np.sin(g*1.4-t*7),0,1),lambda v:yb(v)*ss(.68,.84,u),'#e6d8cc');z=ss(.62,.90,u);kamera(lerp(29,21,z),lerp(-.30,.16,ss(.62,1,u)),.04,(lerp(0,.8,z),0,lerp(1.2,-2.4,z)));anc('yar',(1.9,-3.4,-4.2));anc('bln',(0,0,0));anc('stn',(0,0,0))
    return kare
def telefon(s=1.):
    """çalan kırmızı ahize; boş nesneye bağlı"""
    E=bos();m=et('ahz','#ff3a2a','#d01c14','#ffd0c0',.8,.16,ic=.14,lek=.2,tb=.03,to=.6,coat=1.);p=_yolk([(-5.,0,-2.6),(-4.4,0,-.4),(-2.4,0,1.2),(0,0,1.6),(2.4,0,1.2),(4.4,0,-.4),(5.,0,-2.6)],70);q=np.linspace(0,1,70);tek(p*s,s*np.interp(q,[0,.12,.26,.5,.74,.88,1],[1.5,1.5,1.05,.95,1.05,1.5,1.5]),'ahz',m,26).parent=E;v,f=kure(1,4)
    for x in(-5.,5.):o=ob(mesh('ahk',v*[1.75,1.75,.75]*s,f,m),(x*s,0,-3.0*s));o.parent=E;o=ob(mesh('dlk',v*[1.2,1.2,.2]*s,f,mat('dlk','#5a0a08','#ff8a70',.4,.3,ic=.04)),(x*s,0,-3.72*s));o.parent=E
    return E
def acil(G):
    """göğüste baskı halkaları, alın teri; sonra çalan ahize"""
    T_=tikali(G,r=2.);g=np.random.default_rng(3);v=G.vb;i=np.flatnonzero((v[:,1]<-5.5)&(v[:,2]>79)&(v[:,2]<91)&(np.abs(v[:,0])<6.5));i=g.choice(i,90);P=v[i];D=Toplu(90,mat('ter','#cfeeff','#ffffff',1.1,.05,ic=.6,camsi=True,alfa=.6),3);f=g.random(90);r=g.uniform(.2,.42,90);BS=[isikli(1.,'#ff3a20',.30) for _ in range(2)];A_=telefon(1.7);HL=Halka(4,'#ffb0a0',.012,1.6)
    def fn(u,t,_):
        T_(u,t);w=(f+t*.16)%1;D.kare(np.c_[P[:,0],P[:,1]-.12,P[:,2]-1.6*np.maximum(0,w-.55)],r*np.sin(w*math.pi)**.6*np.clip(ss(.20,.36,u)*1.6-f*.6,0,1)+1e-4)
        for i,o in enumerate(BS):koy(o,(1.,-6.5,50),(7.+4*i)*(1+.10*math.sin(t*4+i))*(1-.6*ss(.55,.65,u))*ss(-.05,.05,u)+1e-3)
        k=ss(.54,.64,u);p=np.array([0,-24,30.])*k+np.array([26,-24,8.])*(1-k);sl=.16*math.sin(t*34)*max(0,math.sin(t*3.2))**.5*(u>.62);koy(A_,p,k+1e-3,(0,.35+sl,.1*math.sin(t)));HL.kare(p+[0,1.5,1.],(t*.9)%1.5,22.,k=float(u>.63))
    return fn
def v7():return govde_sahne([(0,(74,-.26,.04,(0,0,52))),(.20,(60,-.10,.04,(0,0,62))),(.40,(66,.18,.04,(0,0,62))),(.62,(140,.06,.03,(0,0,44))),(1,(132,-.10,.03,(0,0,44)))],parla={'kalp':[(0,.9),(1,.5)],'akciger':[(.30,0),(.40,.6),(.6,.2)]},nabiz=(1.7,),nefes=(.7,),ten=[(0,1.1,'#ffb59a'),(.3,1.1,'#a8c4e8'),(1,1.1,'#a8c4e8')],capa={'bas':(1.,-9.8,51.),'tel':(0,-25,32.)},ek=acil)
exec(RUN)
