import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
MAVI_F='#123a5e';SOL=C('#dbe6ee')
def kar(n=160,kutu=((-16,16),(-6,16),(0,26)),r=(.05,.16)):
    """yağan ince kar"""
    g=np.random.default_rng(8);p=np.array([g.uniform(*k,n) for k in kutu]).T;s=g.uniform(*r,n);f=g.uniform(0,6.28,n);T_=Toplu(n,parla_mat('#d8f0ff',1.8),2);z0,z1=kutu[2]
    def kare(t,k=1.):q=p.copy();q[:,2]=z0+(p[:,2]-z0-t*4.2)%(z1-z0);q[:,0]+=.6*np.sin(t*1.3+f);T_.kare(q,s*k*np.minimum(1,(q[:,2]-z0)*2)+1e-4)
    return kare
def solgun(b,k):
    for p in(b.ust,b.ep):q=k*(.80+.0*p.v[:,:1]);p.renk(p.col*(1-q)+(p.col.mean(1,keepdims=True)*.45+SOL*.55)*q)
class DonanEl:
    """kemikli el; kare(cephe, k): cephenin üstünde kalan (z>cephe) yer buz tutar"""
    def __init__(o,ust=None,kn=300):
        o.E=El(tel=False);o.E.kare(.05,0.,0.);t=o.E.ten;me=t.data;n=len(me.vertices);v=np.zeros(n*3,np.float32);me.vertices.foreach_get('co',v);o.v=v.reshape(-1,3).copy();o.n=norm_(t);a=me.color_attributes.new('Col','FLOAT_COLOR','POINT')
        m=mat('dten','#ffffff','#ffd8c4',.6,.34,ic=.08,camsi=True,alfa=.22,attr=True,tane=.25,tolc=1.6);m.node_tree.nodes['CAM'].inputs[4].default_value=.66;me.materials.clear();me.materials.append(m);o.t=t;o.gz=gur(o.v,.55,2.2);o.ince=gur(o.v,2.6,1.)
        g=np.random.default_rng(4);B=buz_mesh(6,8,True);i=g.choice(np.flatnonzero((o.v[:,2]>1.)),kn*3,False);s=[];p=o.v[i];tr=[]
        for j,q in zip(i,p):
            if all(np.linalg.norm(q-r)>.62 for r in tr):tr.append(q);s.append(j)
            if len(s)>=kn:break
        o.K=[(ob(B[k%6],o.v[j],yon(o.n[j]+g.normal(0,.25,3))),j,g.uniform(.55,1.25)) for k,j in enumerate(s)];o.can=C('#d98a72');o.don=C('#c9def0');o.kiz=C('#e2523f')
    def kare(o,cep,kr=1.,kiz=0.,kz=None):
        k=ss_(o.v[:,2]+o.gz*.5,cep-1.6,cep+1.6);q=(k*(.86+.14*np.clip(o.ince*2,-1,1)))[:,None];taban=o.can*(1-kiz)+(o.kiz*.7+o.can*.3)*kiz*(np.ones((len(o.v),1)));renk_yaz(o.t,np.clip(taban*(1-q)+o.don*q,0,1))
        for a,j,s in o.K:a.scale=(s*kr*float(ss(cep+.3,cep+3.2,o.v[j,2]+o.gz[j]*.5))+1e-3,)*3
def v1():
    """parmaklar uçtan başlayarak buz tutar"""
    lens(34);fon(renk=MAVI_F);isik(2.3,1.05);D=DonanEl();K_=kar(170,((-15,15),(-14,10),(-20,26)),(.07,.2))
    tm=mesh('uy',*kure(.5,3),parla_mat('#ffd84a',2.6));Y=[_yolk(D.E.J[i][::-1]+[np.array([PX[i]*.6,-.2,-2.]),np.array([0,.2,-9]),np.array([0,.3,-26])],90) for i in range(4)];SN=[(ob(tm),i%4,i/28) for i in range(28)]
    def kare(u,t):
        D.kare(lerp(15.5,.5,ss(.05,.90,u)**.9));K_(t);so=1-ss(.18,.52,u)
        for o,i,f in SN:q=(f+t*.55)%1;o.location=Vector(yol(Y[i],q)+[0,-1.2,0]);o.scale=(min(1,q*8)*min(1,(1-q)*8)*so*(f<so*1.05)+1e-3,)*3
        kamera(lerp(54,34,ss(.12,.86,u)),lerp(.34,-.20,u),lerp(.10,.16,u),(lerp(.6,-.6,u),0,lerp(3.5,9.4,ss(.1,.8,u))));j=max((x for x in D.K if x[0].scale[0]>.02 or x is D.K[0]),key=lambda x:x[0].scale[0]-abs(D.v[x[1],2]-10)*.08-abs(D.v[x[1],0]-1)*.05-(D.n[x[1],1]+1)*.4);anc('buz',D.v[j[1]]+D.n[j[1]]*.5)
    return kare
def akan(b,r=.30,n=26):
    al=ALY(r);g=np.random.default_rng(4);return [(ob(al),j,(i+g.random())/n,g.uniform(0,6.28,3)) for j in(0,1,2,3) for i in range(n)]
def akan_kare(b,A,t,k,faz_,gor=1.):
    for i,(o,j,f,r) in enumerate(A):ek,rr,_=b.dam[j];x=(f+faz_*(.11 if j%2==0 else -.09))%1;q=yol(ek,x);o.location=(q[0],q[1]-rr*k-.03,q[2]);o.rotation_euler=r+t;s=min(1.,k*1.15)*(.62 if rr>.3 else .45);o.scale=(s*(((i*37)%100)/100<gor)+1e-3,)*3
def v2():
    """damarlar büzülür, kan azalır, deri soluklaşır"""
    lens(34);fon(renk=MAVI_F);isik(1.9,1.02);b=Blok();b.kur(lambda v:v);DD=DamarDar(b);A=akan(b);K_=kar();SC=Toplu(110,parla_mat('#ff8a4a',2.),2);g=np.random.default_rng(3);sx=np.c_[g.uniform(-13,13,110),-1.2-g.random(110)*.4];sf=g.random(110);F2=faz(2.2,.35,.1,.6)
    def kare(u,t):
        w=ss(.08,.62,u);k=1-.66*w+.02*math.sin(t*7)*(1-w);DD.kur(k,1-.86*w);akan_kare(b,A,t,k,F2(u),1-.68*w);solgun(b,.85*ss(.12,.8,u));K_(t);q=(sf+t*.28)%1;SC.kare(np.c_[sx,-2.4-20*q],.42*np.sin(q*math.pi)*ss(.02,.12,u)*(1-ss(.62,.92,u))+1e-4)
        kamera(lerp(30,41,ss(.4,.95,u)),lerp(-.28,.18,u),lerp(.08,.20,u),(0,0,lerp(-3.6,-5.2,u)));anc('dam',b.dam[0][0][int(140*.60)]+np.array([0,-.5,0]))
    return kare
def v8():
    """soğukta dalgalı açılma: damar kısa süre genişler, sıcak kan gelir"""
    lens(34);fon(renk=MAVI_F);isik(1.7,1.02);b=Blok();b.kur(lambda v:v);DD=DamarDar(b);A=akan(b,.32,30);K_=kar();isi_ekle(b.p,.55);BU=Toplu(90,parla_mat('#7fd0ff',1.7),2);g=np.random.default_rng(6);sx=np.c_[g.uniform(-12,12,90),-1.-g.random(90)*.4];sf=g.random(90)
    dal=lambda u:max(ss(.10,.22,u)*(1-ss(.34,.44,u)),.80*ss(.48,.56,u)*(1-ss(.64,.72,u)));us=np.linspace(0,1,300);dl=np.array([dal(x) for x in us]);FZ=np.r_[0,np.cumsum(.35+3.2*dl[1:])]*(N/30)/299
    def kare(u,t):
        w=dal(u);k=.34+.86*w;so=ss(.72,.95,u);k*=1-.25*so;DD.kur(k,.16+1.15*w);akan_kare(b,A,t,min(1.1,k),float(np.interp(u,us,FZ)),.35+.65*w-.2*so)
        isi_yaz(b.p,lambda v:.52*w*np.exp(-((v[:,2]+4)/4.6)**2)*(.75+.25*np.sin(v[:,0]*.45-t*7))*np.exp(-(np.maximum(v[:,1]-8,0)/6)**2));solgun(b,.85*(1-.7*w));K_(t);q=(sf+t*.3)%1;BU.kare(np.c_[sx,.2-9*q],.42*np.sin(q*math.pi)*(1-w)*(.4+.6*so)+1e-4)
        kamera(lerp(37,31,ss(0,.3,u))+6*ss(.7,1,u),lerp(.24,-.22,u),lerp(.18,.10,u),(0,0,lerp(-4.4,-3.4,u)));anc('dam',b.dam[0][0][int(140*.42)]+np.array([0,-.6,0]))
    return kare
class Hucreler:
    """aralıklı saydam doku hücreleri"""
    def __init__(o,ara=3.75,nx=5,nz=6,r=1.62,tohum=8):
        g=np.random.default_rng(tohum);c=[]
        for k in range(-nz//2,nz//2+1):
            for i in range(-nx//2,nx//2+2):c.append((ara*(i+.5*(k%2))+g.normal(0,.12),g.normal(0,.3),ara*.88*k+g.normal(0,.12)))
        o.c=np.array(c);n=len(c);v,f=kure(1,4);o.nv=len(v);o.V=np.stack([o.c[i]+v/np.maximum(np.max(np.abs(v),1,keepdims=True)**.4,1e-3)*(1+gur(v+(i%9)*3,1.1,.13))[:,None]*r*g.uniform(.92,1.05) for i in range(n)])
        o.o=ob(mesh('huc',o.V.reshape(-1,3),(f[None]+np.arange(n)[:,None,None]*o.nv).reshape(-1,3),mat('huc','#ff9a86','#ffe2d2',.9,.22,ic=.12,camsi=True,alfa=.24,tane=.25,tolc=1.3)));cm=mesh('cek',*kure(.60,3),et('cek','#8a4fd0','#5a2a9c','#e2c8ff',.7,.3,ic=.16,lek=1.4,tb=.3));o.C=[ob(cm,q+[.12,.1,0]) for q in o.c]
        om=et('org','#ffb050','#e07a30','#fff0c8',.6,.3,ic=.14,lek=1.5,tb=.2);v,f=kure(1,2);o.O=ob(mesh('org',(np.repeat(o.c,5,0)+g.normal(0,1,(n*5,3))*[.62,.35,.62]+[0,-.35,0])[:,None].repeat(len(v),1).reshape(-1,3)+np.tile(v*[.26,.15,.15],(n*5,1)),(f[None]+np.arange(n*5)[:,None,None]*len(v)).reshape(-1,3),om))
def v3():
    """buz kristalleri hücrelerin arasında büyür"""
    lens(34);fon(renk='#0f2f55');isik(1.8,1.08);H=Hucreler();g=np.random.default_rng(5);B=buz_mesh(6,11);c=H.c;KR=[]
    for i in range(len(c)):
        for d in((1.875,1.10),(1.875,-1.10)):p=c[i]+[d[0],-.35,d[1]*1.0];KR.append((ob(B[g.integers(6)],p,g.uniform(0,6.28,3)),p,g.uniform(1.15,1.65),g.uniform(-.07,.07)))
    n=460;T_=Toplu(n,mat('su','#58b8ff','#e8f8ff',.9,.12,ic=.35),2);k0=np.array([k[1] for k in KR]);a=g.integers(0,len(KR),n);hed=k0[a]+g.normal(0,.35,(n,3));bas=hed+g.normal(0,1.5,(n,3))*[1,.4,1];bas[:,1]=-.9-g.random(n)*1.2;e=g.uniform(0,6.28,(n,3));r=g.uniform(.07,.14,n)
    zam=lambda z,s:.16+.42*(11-z)/22+s
    za=np.array([zam(k[1][2],k[3]) for k in KR])
    def kare(u,t):
        for (o,p,s,_),z in zip(KR,za):q=ss(z,z+.34,u);o.scale=(s*q+1e-3,)*3
        w=np.clip((u-za[a]+.05)/.28,0,1);w=w*w*(3-2*w);T_.kare(bas*(1-w)[:,None]+hed*w[:,None]+(1-w)[:,None]*.22*np.sin(t*2.4+e),r*(1-.85*ss_(w,.75,1))+1e-4)
        kamera(lerp(33,24,ss(.05,.8,u)),lerp(-.30,.22,u),lerp(.14,.03,u),(lerp(0,.6,u),0,lerp(2.6,.3,u)));i=int(np.argmin(np.linalg.norm(c-[-1.9,0,3.3],axis=1)));anc('huc',c[i]+[0,-1.5,.3]);j=int(np.argmin(np.linalg.norm(k0-[2.2,-.35,1.2],axis=1)));anc('buz',k0[j]+[0,-.4,0])
    return kare
def v4():
    """buz suyu alır, tuz kalır, hücre büzüşür"""
    lens(34);fon(renk='#0f2f55');isik(1.9,1.06);g=np.random.default_rng(7);R=4.7;v,f=kure(1,6);r1,_=_kivrim(v*6,.8);hv=v*(1+gur(v,1.1,.10))[:,None]*R;m=mat('huc','#ff8f7c','#ffe2d2',.95,.2,ic=.12,camsi=True,alfa=.22,tane=.2,tolc=.8);H=ob(mesh('huc',hv,f,m));ck=kure(1,4);CK=ob(mesh('cek',ck[0]*(1+gur(ck[0],1.8,.08))[:,None]*1.65,ck[1],et('cek','#8a4fd0','#5a2a9c','#e2c8ff',.7,.3,ic=.14,lek=.7,tb=.3)),(.3,.4,.2))
    MI=[];q=np.linspace(0,1,24)
    for i in range(16):d=g.normal(size=3);d/=np.linalg.norm(d);p=d*g.uniform(2.3,3.3);e=g.normal(size=3);e/=np.linalg.norm(e);w=np.array([p+e*(x-.5)*1.7+.18*np.cross(d,e)*math.sin(x*6) for x in q]);v_,f_=boru([w],(.30*np.clip(np.sin(q*math.pi),0,1)**.4+.02)[None],10);MI.append(ob(mesh('mit',v_,f_,et('mit','#ffb050','#e07a30','#fff0c8',.6,.3,ic=.12,lek=1.6,tb=.3) if not i else MI[0].data.materials[0])))
    B=buz_mesh(6,13);KR=[]
    for i in range(46):
        a=i/46*2*math.pi*5.0+g.normal(0,.2);rr=g.uniform(8.0,12.5);p=np.array([rr*math.cos(a)*.86,g.uniform(-2.5,4.5),rr*math.sin(a)*1.18]);KR.append((ob(B[i%6],p,g.uniform(0,6.28,3)),p,g.uniform(2.2,3.9),g.random()))
    kp=np.array([k[1] for k in KR]);n=520;SU=Toplu(n,mat('su','#4fb4ff','#e8f8ff',.95,.1,ic=.42),2);d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];d[:,1]=-np.abs(d[:,1])*.7;ic=d*(R*.86*g.random(n)**.4)[:,None];hd=kp[np.argmin(np.linalg.norm(ic[:,None]*2.2-kp[None],axis=2),1)]*.9+g.normal(0,.6,(n,3));fz=g.random(n);sr=g.uniform(.10,.19,n)
    nt=190;TZ=Toplu(nt,mat('tuz','#ffd838','#fffbe0',.9,.2,ic=.7),2);dt=g.normal(size=(nt,3));dt[:,1]=-np.abs(dt[:,1]);dt/=np.linalg.norm(dt,axis=1)[:,None];rt=g.uniform(6.1,12.,nt);et_=g.uniform(0,6.28,(nt,3))
    def kare(u,t):
        k=ss(.42,.94,u);s=1-.36*k;w=np.clip((v@np.array([.2,-.6,.3]))*0+1,0,1);V_=hv*(s*(1-.20*k*r1)*(1+.10*k*np.sin(v[:,2]*7+3*v[:,0])*np.sin(v[:,0]*6)))[:,None];upd(H,V_);CK.scale=(1-.22*k,)*3
        for x in MI:x.scale=(s*.96,)*3
        b=ss(-.1,.42,u)
        for o,p,q_,f_ in KR:o.scale=(q_*(.30+.70*ss(f_*.25,.45+f_*.25,u)+.16*k)+1e-3,)*3
        q=(fz+t*.30)%1;ak=ss(.40,.52,u);y=q*q*(3-2*q);P=ic*s*(1-y)[:,None]+hd*y[:,None];dur=ic*s+.15*np.sin(t*2+fz[:,None]*[20,31,17]);P=np.where((fz<ak*1.02)[:,None],P,dur);kal=np.where(fz<ak*1.02,np.minimum(1,(1-q)*6)*np.minimum(1,q*8),1.);SU.kare(P,sr*kal*(1-.45*k)+1e-4)
        rs=lerp(1.,.72,ss(.05,.55,u))*(1-.0*k);yk=np.c_[dt[:,0]*rt*rs*.86,dt[:,1]*4-1.,dt[:,2]*rt*rs*1.15];yk+=.25*np.sin(t*1.7+et_);TZ.kare(yk,.13+.07*ss(.05,.5,u))
        kamera(lerp(41,31,ss(.2,.85,u)),lerp(.26,-.22,u),lerp(.10,.02,u),(0,0,0));j=int(np.argmin(np.linalg.norm(yk-[3.6,-3,5.4],axis=1)));anc('tuz',yk[j]);anc('huc',(-R*s*.55,-R*s*.8,-.8))
    return kare
def v5():
    """kristaller dokuyu deler, deri sert ve soluk"""
    lens(34);fon(renk=MAVI_F);isik(2.,1.05);b=Blok(kil=True);b.kur(lambda v:v);DD=DamarDar(b);DD.kur(.34,.14);g=np.random.default_rng(9);B=buz_mesh(6,10);BY=buz_mesh(5,8,True,buz_mat(.5,.24));KR=[]
    p=sec(150,((-13,13),(-.7,-.4),(-8.6,-.6)),1.25)
    for i,q in enumerate(p):KR.append((ob(B[i%6],q,g.uniform(0,6.28,3)),g.uniform(.75,1.35),.03+.055*(-q[2])+g.uniform(0,.08)))
    ks=sec(230,((-15,15),(.4,17),(0,.05)),1.05)
    for i,q in enumerate(ks):KR.append((ob(BY[i%5],(q[0],q[1],.0),(g.normal(0,.2),g.normal(0,.2),g.uniform(0,6))),g.uniform(.45,.95),g.uniform(0,.45)))
    def kare(u,t):
        solgun(b,.85+.15*ss(.3,.8,u));k=.7*ss(.2,.8,u);q=b.kol.v[:,2:3]*0+k*.75;b.kol.renk(b.kol.col*(1-q)+C('#b8d4e8')*q)
        for o,s,z in KR:o.scale=(s*ss(z,z+.32,u)+1e-3,)*3
        kamera(lerp(15,40,ss(.30,.82,u)),lerp(.24,-.24,u),lerp(.05,.36,ss(.3,.9,u)),(lerp(1.2,0,u),lerp(0,2.5,ss(.3,.8,u)),lerp(-2.6,-2.0,u)));i=int(np.argmin(np.linalg.norm(p-[2.2,-.5,-2.8],axis=1)));anc('buz',p[i]+[0,-.4,0]);anc('der',(-3.5,3.5,.5))
    return kare
def v9():
    """çözülme: kan döner, duvar iltihaplanır, pıhtı tıkar"""
    lens(34);fon(renk='#5a1020');isik(1.7,1.05);dip(200,7.);g=np.random.default_rng(7);NX,NA=200,72;x=np.linspace(-22,22,NX);ek=np.c_[x,0*x,1.3*np.sin(x*.17)];R=4.1;a=np.linspace(0,2*math.pi,NA,endpoint=False);A_,X_=np.meshgrid(a,x);Y=np.c_[X_.ravel(),(R*np.cos(A_)).ravel(),(ek[:,2][:,None]+R*np.sin(A_)).ravel()];M0=np.repeat(ek,NA,0);n_=(Y-M0)/R;Y=Y+n_*gur(Y,.55,.35)[:,None]
    dm=mat('duv','#ee5a58','#ffc4b4',.9,.22,ic=.10,camsi=True,alfa=.14,tane=.35,tolc=1.1);dv=ob(mesh('duv',Y,izgara(NX,NA,True),dm));dv.visible_shadow=False;P=dm.node_tree.nodes['P'];RN=dm.node_tree.nodes['RENK'];ck=mesh('dck',*kure(.62,3),et('dck','#c23a5a','#8a1c3a','#ffb8c8',.6,.3,ic=.1,lek=1.,tb=.2));CK=[]
    for i in range(10,195,15):
        for j in range(6):k=int((j*12+(i%2)*6)%NA);p=Y[i*NA+k];q=n_[i*NA+k];CK.append((ob(ck,p,yon(q),(1.4,.85,.30)),p,q))
    al=al_mesh(1.2);nA=74;AL=[(ob(al),(i+g.random())/nA,g.random()**.5*2.7,g.uniform(0,6.28),g.uniform(0,6.28,3)) for i in range(nA)];us=np.linspace(0,1,300);hz=np.array([.05+1.15*ss(.02,.16,y)*(1-ss(.60,.80,y)) for y in us]);FZ=np.r_[0,np.cumsum(hz[1:])]*(N/30)/299
    # pıhtı: x≈4 çevresinde trombosit + alyuvar + fibrin
    XP=4.2;TM=trombosit(.80,4);TP=[]
    for i in range(58):q=np.array([XP+g.normal(0,1.5),0,0]);rr=3.5*g.random()**.5;an=g.uniform(0,6.28);zc=float(np.interp(q[0],x,ek[:,2]));h=np.array([q[0],rr*math.cos(an),zc+rr*math.sin(an)]);TP.append((ob(TM[i%4],h,g.uniform(0,6.28,3)),h,.52+.26*(1-rr/3.5)+g.uniform(0,.06),g.uniform(.75,1.15)))
    TA=[]
    for i in range(24):rr=3.0*g.random()**.5;an=g.uniform(0,6.28);xx=XP+g.normal(-.4,1.5);h=np.array([xx,rr*math.cos(an),float(np.interp(xx,x,ek[:,2]))+rr*math.sin(an)]);TA.append((ob(al,h,g.uniform(0,6.28,3)),h,.60+g.uniform(0,.2)))
    FP=[]
    for i in range(70):an=g.uniform(0,6.28,2);x2=XP+g.normal(0,2.1,2);e=[np.array([xx,3.9*math.cos(q),float(np.interp(xx,x,ek[:,2]))+3.9*math.sin(q)]) for xx,q in zip(x2,an)];FP.append(_yolk([e[0],(e[0]+e[1])/2+g.normal(0,.8,3),e[1]],18))
    fv,ff=boru(np.array(FP),.085,6);FB=ob(mesh('fib',fv,ff,mat('fib','#ffe9c0','#ffffff',.9,.25,ic=.32)));fm=np.repeat(np.array([q[0] for q in FP]),18*6,0)
    B=buz_mesh(5,9);BZ=[(ob(B[i%5],(g.uniform(-13,13),g.uniform(-6.5,-4.4),s*g.uniform(5.2,9.5)+0.),g.uniform(0,6.28,3)),g.uniform(1.,2.1),g.uniform(0,.15)) for i in range(26) for s in((1,-1)[i%2],)];SZ=Toplu(240,mat('sv','#ffd66a','#fffbe6',.9,.12,ic=.3,camsi=True,alfa=.6),2);si=g.integers(0,len(Y),240);si=np.where(n_[si,1]>.2,(si+NA//2)%len(Y),si);sf=g.random(240)
    def kare(u,t):
        il=ss(.16,.48,u);w=ss(.50,.86,u);RN.outputs[0].default_value=(*(C('#e8a0a0')*(1-il)+C('#ff2a1c')*il),1);P.inputs['Emission Strength'].default_value=.10+.34*il*(1+.2*math.sin(t*6));upd(dv,Y+n_*(.42*il+.10*il*np.sin(t*5+Y[:,0]*.6))[:,None])
        for o,p,q in CK:o.location=Vector(p+q*.42*il);o.scale=(1.4*(1+.25*il),.85*(1+.25*il),.30*(1+.9*il))
        fz=float(np.interp(u,us,FZ))*.24
        for o,f,r,b_,rr in AL:
            q=(f+fz)%1;xx=-22+44*q;
            if xx>XP-2.2:s=1-w*.97
            else:s=1.
            zc=float(np.interp(xx,x,ek[:,2]));o.location=(xx,r*math.cos(b_),zc+r*math.sin(b_));o.rotation_euler=rr+fz*26;o.scale=(s,)*3
        for o,h,z,s in TP:k=ss(z,z+.10,u);o.location=Vector(h+np.array([-9*(1-k),0,0]));o.scale=(s*k+1e-3,)*3
        for o,h,z in TA:k=ss(z,z+.10,u);o.location=Vector(h+np.array([-8*(1-k),0,0]));o.scale=(k*.95+1e-3,)*3
        k=np.clip((ss(.56,.86,u)*1.3-(np.arange(len(fv))//108)/70*.3),0,1)[:,None];upd(FB,fm+(fv-fm)*k)
        for o,s,z in BZ:o.scale=(s*(1-ss(z,z+.22,u))+1e-3,)*3
        q=(sf+t*.3)%1;SZ.kare(Y[si]+n_[si]*(.4+4.2*q)[:,None],.22*np.sin(q*math.pi)*il+1e-4)
        kamera(lerp(38,31,ss(.45,.85,u)),lerp(-.34,.20,u),lerp(.14,.05,u),(lerp(-1.5,3.0,ss(.45,.8,u)),0,lerp(-.2,.6,u)));anc('duv',(-3.2,-3.0,float(np.interp(-3.2,x,ek[:,2]))+2.9));anc('pih',(XP,-3.2,float(np.interp(XP,x,ek[:,2]))))
    return kare
def v11():
    """soğuk haberi beyne; hipotalamus titretir"""
    def ek(G):
        kol=_yolk(G.kol,160);bac=_yolk(G.bac,160);om=_yolk(G.OM,160);j=int(np.argmin(np.abs(om[:,2]-67)));k=int(np.argmin(np.abs(om[:,2]-31)));y=[]
        for p,q in((kol,j),(bac,k)):P=np.r_[[[0,0,83.]],om[:q],p];y+=[P,P*[-1,1,1]]
        A=[Akis([p],'#ffb03a',70,.62,.7,2.7,9+i) for i,p in enumerate(y)];mv=np.r_[kol[20:130],bac[40:140]];mv=np.r_[mv,mv*[-1,1,1]];g=np.random.default_rng(3);n=260;i_=g.integers(0,len(mv),n);T_=Toplu(n,parla_mat('#ff7a2c',1.9),2);d=g.normal(0,1,(n,3))*[1.9,1.5,2.4];f_=g.random(n)
        def f(u,t,_):
            q=min(1,max(0,(u-.46)/.16));[a.kare(t,1. if u>.46 else 0.,.6,bas=q) for a in A];k=ss(.60,.70,u);z=(f_+t*1.1)%1;T_.kare(mv[i_]+d+np.array([0,-1.5,0])+.35*np.sin(t*70+f_[:,None]*50),1.0*np.sin(z*math.pi)*k+1e-4)
            G.beden.location=(.38*k*math.sin(t*83),0,.22*k*math.sin(t*71));cam.location=cam.location+Vector((.45*k*math.sin(t*77),0,.35*k*math.sin(t*91)))
        return f
    return govde_sahne([(0,'el'),(.06,'el'),(.30,'beyin'),(.46,'beyin'),(.68,(285,-.18,.02,(0,0,14))),(1,(255,-.08,.02,(0,0,20)))],yara='parmak',yarak=[(0,1),(.5,1),(.7,.3)],sinyal=[('parmak',.02,.28)],parla={'hipotalamus':[(.22,0),(.34,2.2),(.6,1.2)],'beyin':[(.22,0),(.34,.5),(.6,.2)],'omurilik':[(.44,0),(.54,.9),(.8,.5)]},damar={'ten_damar':[(0,.4),(.6,.4)]},ten=[(0,1.,'#8fc4ff'),(.56,1.,'#8fc4ff'),(.74,1.7,'#ff9a5a'),(1,1.7,'#ff8a4a')],ek=ek)
def v12():
    """noradrenalin daraltır; ağır soğumada kalp ve soluk yavaşlar"""
    h='#8dd8ff'
    def ek(G):
        om=_yolk(G.OM,160);y=[]
        for p,z in((G.kol,67),(G.bac,31)):P=np.r_[om[:int(np.argmin(np.abs(om[:,2]-z)))],_yolk(p,160)];y+=[P,P*[-1,1,1]]
        A=[Akis([p],h,90,.75,.6,2.4,9+i) for i,p in enumerate(y)]
        return lambda u,t,_:[a.kare(t,(1. if u>.02 else 0.)*(1-ss(.42,.52,u)),.5,bas=ss(.02,.28,u)) for a in A]
    return govde_sahne([(0,(150,-.20,.04,(0,0,52))),(.30,(140,-.12,.04,(0,0,50))),(.56,'kalp'),(.76,'kalp'),(.95,'ust')],damar={'ten_damar':[(0,1.5),(.26,.30)],'atar':[(0,1.15),(.30,.72)]},ten=[(0,1.1,'#ffc0a0'),(.3,1.3,'#a8c8f0'),(1,1.6,'#5a9cff')],ek=ek,parla={'omurilik':[(.02,0),(.12,1.3),(.4,.3)],'kalp':[(.30,0),(.42,.55),(.70,0),(.95,-.35)],'beyin':[(.70,.2),(.94,-.9)],'akciger':[(.6,0),(.9,-.4)]},nabiz=(1.7,.50,.44,.62),nefes=(.42,.12,.44,.66))
def v13():
    """kan gövdede; böbrekler süzer, mesane dolar"""
    s='#ffd23a';MS=(0,-4.2,9.6)
    def ek(G):
        [setattr(x,'hide_render',True) for x in bpy.data.objects if x.name.startswith('saf')];v,f=kure(1,4);m=ob(mesh('mes',v*(1+gur(v,1.4,.05))[:,None]*[1.12,1.,.96],f,mat('mes','#ffb03a','#fff0c0',.9,.2,ic=.20,camsi=True,alfa=.45,tane=.2,tolc=2.)),MS);U=[_yolk([(y*5.2,2.6,30),(y*3.8,1.2,23),(y*3.2,-1.,16),(y*1.2,-3.4,11.5),MS],160) for y in(1,-1)];tm=mat('ure','#ffd890','#ffffff',.6,.3,ic=.1,camsi=True,alfa=.35);[tek(p,.42,'ure',tm,10) for p in U];A=Akis(U,s,130,.62,.25,2.6,9)
        def f_(u,t,_):A.kare(t,1. if u>.44 else 0.,.45,bas=min(1,max(0,(u-.44)/.2)),olc=.9);m.scale=(lerp(1.7,3.9,ss(.60,.98,u)),)*3
        return f_
    k='#ff4a3c';return govde_sahne([(0,(170,-.16,.04,(0,0,34))),(.10,(170,-.16,.04,(0,0,34))),(.40,'karin'),(.56,'bobrek_on'),(.70,(64,.22,.03,(1,0,24))),(1,(66,-.10,.05,(0,0,18)))],akis=[('el','kalp',k,0,.18,70),('el2','kalp',k,0,.18,70),('ayak','kalp',k,0,.22,80),('kalp','bobrek',k,.22,.46,80),('kalp','bobrek2',k,.22,.46,80)],damar={'ten_damar':[(0,1.),(.2,.3)],'atar':[(0,1.),(.3,1.3)]},ten=[(0,1.1,'#a8c8f0'),(1,1.1,'#7fb0ff')],parla={'bobrek':[(.34,0),(.50,1.),(.8,.4)],'kalp':[(.05,0),(.2,.5),(.4,0)]},gizle=('mide','bagirsak','karaciger','safra'),capa={'mesane':(1.2,-7.5,10)},ek=ek)
def v6():
    """el ılık suya girer, buz çözülür; yeniden donma daha kötü"""
    lens(34);fon(renk='#3a1c3a');isik(2.6,1.02);D=DonanEl(kn=260);e=bpy.data.objects.new('ters',None);S.collection.objects.link(e)
    for o in [D.t,D.E.kem.o,D.E.pk,D.E.kas,D.E.tnd]+[k[0] for k in D.K]:o.parent=e
    e.rotation_euler=(0,math.pi,0);R=12.5;ZS=1.5;ZT=-19.;a=np.linspace(0,2*math.pi,90,endpoint=False);cm=mat('cam','#6fb4d8','#e8f8ff',.35,.05,ic=.02,camsi=True,alfa=.02);cm.node_tree.nodes['CAM'].inputs[4].default_value=.30;cm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;pr=[(0,ZT-.8),(R*.9,ZT-.8),(R+.3,ZT+.6),(R+.5,ZS+3.6),(R+.9,ZS+4.),(R+.2,ZS+3.8),(R,ZT+.9),(0,ZT)];cv=np.array([(r*math.cos(q),r*math.sin(q),z) for r,z in pr for q in a]);ob(mesh('kase',cv,izgara(len(pr),90,True),cm)).visible_shadow=False
    sm=mat('suh','#1f9ad8','#a8e4ff',.30,.06,ic=.14,camsi=True,alfa=.13);sm.node_tree.nodes['CAM'].inputs[4].default_value=.34;sv=np.array([(r*math.cos(q),r*math.sin(q),z) for r,z in((R-.1,ZT+.9),(R-.1,ZS-.1)) for q in a]);ob(mesh('suy',sv,izgara(2,90,True),sm)).visible_shadow=False;rr=np.linspace(0,R-.1,46);SX=np.array([(r*math.cos(q),r*math.sin(q)) for r in rr for q in a]);yz=ob(mesh('yuz',np.c_[SX,0*SX[:,0]+ZS],izgara(46,90,True),sm));yz.visible_shadow=False;sr=np.hypot(SX[:,0],SX[:,1])
    g=np.random.default_rng(6);KB=Toplu(120,mat('hb','#dff4ff','#ffffff',1.,.05,ic=.2,camsi=True,alfa=.3),2);kp=np.c_[g.uniform(-8,8,120),g.uniform(-7,2,120)];kf=g.random(120);IS=Toplu(130,parla_mat('#ff9a4a',1.9),2);ip=g.normal(0,1,(130,3))*[4.5,2.5,4.];if_=g.random(130);K_=kar(150,((-15,15),(-14,10),(-20,30)),(.08,.2))
    def kare(u,t):
        g1=ss(.10,.28,u);c=ss(.62,.74,u);yk=lerp(17,.5,g1)+13.5*c;e.location=(0,0,yk);co=ss(.24,.56,u);cep=lerp(.5,17.,co)-19.*ss(.70,.96,u);D.kare(cep,1.+.75*ss(.66,.9,u),kiz=co*(1-.2*c));dalg=(.30*math.exp(-((u-.2)/.08)**2)+.30*math.exp(-((u-.68)/.06)**2)+.04)*np.sin(sr*1.5-t*9);upd(yz,np.c_[SX,ZS+dalg]);b=1-ss(.60,.72,u);q=(kf+t*.5)%1;KB.kare(np.c_[kp+.3*np.sin(t*3+kf[:,None]*30),ZT+1+(ZS-ZT-1.2)*q],.20*np.minimum(1,(1-q)*9)*g1*b*(.4+kf)+1e-4)
        q=(if_+t*.5)%1;IS.kare(np.array([0,0,yk-8])+ip*(1.7-1.1*q)[:,None],.36*np.sin(q*math.pi)*co*(1-ss(.5,.62,u))+1e-4);K_(t,ss(.62,.74,u));kamera(lerp(76,66,ss(0,.4,u)),lerp(-.30,.24,u),lerp(.14,.20,u),(0,0,lerp(1.,-4.5,ss(.05,.35,u))+7.5*c));anc('su',(8.5,-8.8,-6))
    return kare
def v7():
    """kabarcık yükselir, hasarın sınırı koyulaşır"""
    lens(34);fon(renk=MAVI_F);isik(1.9,1.);b=Blok(kil=False);K_=Kabarcik(b);DD=DamarDar(b);g=np.random.default_rng(9);dm=damla('dk','#ffcf4a',.13,.5);DM=[(ob(dm),g.uniform(-5.6,5.6),g.random(),g.uniform(.6,1.4)) for _ in range(110)];SN={id(p):gur(p.v,.5,1.) for p in(b.ust,b.ep,b.kol,b.on)};mor=C('#3a2036')
    def kare(u,t):
        h=ss(.05,.48,u);K_.kur(.05+4.0*h+.08*math.sin(t*5)*math.exp(-abs(u-.5)*14),t);DD.kur(.75,.4);s=ss(.36,.92,u)
        for p in(b.ust,b.ep,b.kol,b.on):
            x,y,z=p.v.T;d=np.hypot(x/1.,np.maximum(y-2.2,0)*.95)+1.4*SN[id(p)];sol=.62*np.exp(-(d/12)**4)*(1 if p in(b.ust,b.ep) else .45);kr=np.exp(-((d-10.6)/1.5)**2)*s*np.exp(z/6);k=(1-ss_(d,8.4,10.2))*s*.80*np.exp(z/5.);c=p.col*(1-sol[:,None])+(p.col.mean(1,keepdims=True)*.45+SOL*.5)*sol[:,None];c=c*(1-kr[:,None]*.6)+C('#ff3a2c')*kr[:,None]*.6;p.renk(c*(1-k[:,None])+mor*k[:,None])
        for o,x,f,s_ in DM:q=(f+t*.4)%1;o.location=(x*(1.15-.15*q),-.7,lerp(-5.6,float(zpap(np.array([x]))[0])+.2,q));o.scale=(s_*math.sin(q*math.pi)*(1-ss(.5,.7,u))+1e-4,)*3
        kamera(lerp(34,45,ss(.4,.95,u)),lerp(-.24,.24,u),lerp(.12,.40,ss(.3,.95,u)),(0,1.5*ss(.4,.9,u),lerp(-1.2,-.6,u)));anc('kab',(1.2,-.4,1.2+2.*h))
    return kare
exec(RUN)
