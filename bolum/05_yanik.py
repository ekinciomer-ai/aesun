import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
def tava():
    """dökme demir tava: alt yüzü kor gibi"""
    a=np.linspace(0,2*math.pi,120,endpoint=False);R=15.;pr=[(0,0),(4,0),(8,0),(12,0),(13.4,.05),(14.3,.4),(15,1.2),(16.2,4.2),(16.9,4.4),(16.9,4.0),(15.9,1.4),(14.8,1.0),(0,1.0)];v=np.array([(r*math.cos(q),r*math.sin(q),z) for r,z in pr for q in a]);m=et('tava','#23262c','#14161a','#ffb27a',.35,.38,ic=.02,lek=1.2,tb=.35,to=2.5,coat=.35);isi_kat(m,1.1);me=mesh('tava',v,izgara(len(pr),120,True),m);t=me.attributes.new('Isi','FLOAT','POINT');rr=np.hypot(v[:,0],v[:,1]);t.data.foreach_set('value',np.where(v[:,2]<1.05,.95*np.exp(-(v[:,2]/.7)**2)*(1-.35*(rr/15)**4),0).astype(np.float32));o=ob(me,(0,7,20));q=np.linspace(0,1,40);h=tup(np.c_[(16.9+17*q)*math.cos(.62),(16.9+17*q)*math.sin(.62),3.6+3.2*q],1.15+.35*np.sin(q*2.6),et('sap','#2a2d33','#16181c','#c8d0dc',.4,.4,ic=.03,lek=1.,tb=.2),16);h.parent=o;return o
def alan_isi(b,g=.95):isi_ekle(b.p,g);return b.p
def isi_f(der,guc,gen=8.,yum=1.6):
    """der: ısı cephesinin derinliği"""
    def f(v):
        x,y,z=v[:,0],v[:,1],v[:,2];d=-z+.45*np.sin(x*.8)+.25*np.sin(x*2.1+y);k=np.exp(-(np.abs(x)/gen)**4)*np.exp(-(np.maximum(y-15,0)/4)**2);return guc*k*(1-ss_(d,der-yum*1.6,der+yum*.6))*(.55+.45*np.exp(-np.maximum(d,0)/max(1.,der*.6)))
    return f
def pis_renk(b):
    """pişmiş üst deri rengi"""
    return {id(p):p.col*.35+C('#f6d6a8')*.65 for p in(b.ust,b.ep)}
def pisir(b,k,P,gen=7.,nem=C('#e8b89a')):
    for p in(b.ust,b.ep):
        q=(k*np.exp(-(np.abs(p.v[:,0])/gen)**6)*np.exp(-(np.maximum(p.v[:,1]-14,0)/3)**2))[:,None];p.renk(p.col*(1-q)+P[id(p)]*q)
def v1():
    """tava değer, kalkar; ısı derine inmeye devam eder"""
    lens(34);fon();isik(2.1,.95);b=Blok(kil=False);b.kur(lambda v:v);P=alan_isi(b);T=tava();PR=pis_renk(b)
    def kare(u,t):
        k=ss(.02,.13,u);y=ss(.27,.44,u);T.location=(0,7,lerp(13,.05,k**1.4)+22*y);T.rotation_euler=(-.16*y,.20*y,0);w=ss(.12,.24,u);der=.4+2.2*ss(.12,.35,u)+7.6*ss(.34,1.,u);isi_yaz(P,isi_f(der,.96*w*(1-.16*ss(.5,1,u)),8.6,1.2+der*.18));pisir(b,ss(.14,.4,u),PR);bz=ezme(w*(1-y)*.28,R=6.,der=1.8,lam=6,yan=.3);b.kur(bz)
        kamera(lerp(66,47,ss(.25,1,u)),lerp(-.24,.16,u),lerp(.16,.22,ss(.2,.8,u)),(0,2,lerp(1.5,-4.2,ss(.2,.8,u))));anc('isi',(4.6,-.6,-max(.8,der-1.2)))
    return kare
def sinir(b,uclar,z0=-27,r=.17):
    g=np.random.default_rng(6);seg=[];YOL=[]
    for x0,dx in uclar:
        kol=[np.array([x0+.5*math.sin(z*.6+x0),-1.75 if z<-7 else -1.2,z]) for z in np.linspace(z0,-4.6,17)];n=0.
        for a,c_ in zip(kol[:-1],kol[1:]):seg.append((a,c_,n,r*(1.25-.02*n)));n+=1
        for d in dx:
            uc=np.array([x0+d,-.75,zpap(np.array([x0+d]))[0]+.42]);ort=[kol[-1]*(1-w)+uc*w+np.array([.35*math.sin(w*6+d)-d*.25*math.sin(w*math.pi),-.15*math.sin(w*math.pi),0]) for w in np.linspace(0,1,9)];m=n
            for a,c_ in zip(ort[:-1],ort[1:]):seg.append((a,c_,m,r*(.72-.055*(m-n))));m+=1
            YOL.append(np.array(ort[::-1]+kol[::-1][1:]))
    o,ay,G_,_=dallar(seg,et('sinir','#ffd24a','#f0a028','#fff6c8',.7,.25,ic=.22,lek=.6,tb=.1),9,.05);ay(np.ones(len(G_)));return o,YOL
def v2():
    """sinir uçları: ısı gelince sinyal aşağı akar"""
    lens(34);fon();isik(1.5,.95);b=Blok(kil=False,damar=False);b.kur(lambda v:v);P=alan_isi(b);_,YOL=sinir(b,[(-7.,(-2.,-.6,1.2)),(-1.2,(-1.9,-.3,1.5,2.7)),(5.2,(-1.6,.2,1.9))]);PR=pis_renk(b);pm=mesh('sin',*kure(.40,3),parla_mat('#fff2a0',1.6));g=np.random.default_rng(2);SN=[(ob(pm),i%len(YOL),g.random(),g.uniform(.7,1.2)) for i in range(54)];uc=mesh('uc',*kure(.17,2),mat('uc','#fff0a0','#ffffff',.9,.25,ic=.9));UC=[(ob(uc,y[0]),i) for i,y in enumerate(YOL)]
    def kare(u,t):
        w=ss(.0,.22,u);isi_yaz(P,isi_f(lerp(.3,2.3,ss(0,.5,u)),.92*w,14,.9));pisir(b,.5*w,PR,12);ak=ss(.16,.30,u)
        for o,i,f,s in SN:q=(f+t*.62)%1;gor=f<ak*1.01;o.location=Vector(yol(YOL[i],q));o.scale=(s*(1.15-.4*q)*min(1,q*8)*min(1,(1-q)*8)*gor+1e-4,)*3
        for o,i in UC:o.scale=(1+.9*ak*(.5+.5*math.sin(t*16+i*2)),)*3
        kamera(lerp(27,33,u),lerp(.20,-.18,u),lerp(.10,.16,u),(0,0,lerp(-2.8,-4.8,u)));anc('sin',YOL[4][2])
    return kare
def v3():
    """hücreler pişer: saydamdan mata döner"""
    lens(34);fon();isik(1.35,1.05);g=np.random.default_rng(8);c_=[];
    for k,z in enumerate(np.arange(-9.5,10.5,2.55)):
        for x in np.arange(-8.4,8.6,2.8):c_.append((x+(k%2)*1.4+g.normal(0,.12),g.normal(0,.35),z+g.normal(0,.15)))
    c_=np.array(c_);n=len(c_);v0,f0=kure(1,3);nv=len(v0);sh=np.array([1.46,1.2,1.30]);bic=np.stack([v0/np.maximum(np.max(np.abs(v0)**1.0,1,keepdims=True)**.45,1e-3)*(1+gur(v0+i*3,1.1,.10))[:,None] for i in range(8)]);V_=np.stack([c_[i]+bic[i%8]*sh*.90 for i in range(n)]);F_=(f0[None]+np.arange(n)[:,None,None]*nv).reshape(-1,3);can,ol=C('#f2a08c'),C('#f6ecd8')
    m=mat('huc','#ffffff','#ffe2d2',.8,.24,ic=.08,camsi=True,alfa=.16,attr=True,tane=.15,tolc=1.4);nn=m.node_tree.nodes;L=m.node_tree.links;a=nn.new('ShaderNodeAttribute');a.attribute_name='Pis';mx=nn.new('ShaderNodeMath');mx.operation='MAXIMUM';s=nn['ALFA'].inputs[0].links[0].from_socket;L.new(s,mx.inputs[0]);L.new(a.outputs['Fac'],mx.inputs[1]);L.new(mx.outputs[0],nn['ALFA'].inputs[0])
    me=mesh('huc',V_.reshape(-1,3),F_,m,col=np.tile(can,(n*nv,1)));me.attributes.new('Pis','FLOAT','POINT');o=ob(me);cn=mesh('cek',*kure(.42,3),mat('cek','#8a4fd0','#e2c8ff',.7,.3,ic=.14));CK=[ob(cn,c_[i]+[.1,.15,0]) for i in range(n)]
    # protein iplikleri (kıvrımlı), pişince düğümlenir
    K=16;np_=9;q=np.linspace(0,1,K);yer=[];A_=[]
    for i in range(n):
        for j in range(np_):h=g.uniform(-1,1,3)*[.95,.55,.85];h[1]=-.35-abs(h[1]);yer.append(c_[i]+h*.85);A_.append(i)
    yer=np.array(yer);A_=np.array(A_);ph=g.uniform(0,6.28,(len(yer),3));dog=np.stack([.34*np.sin(q*9+ph[:,:1]),.16*np.sin(q*7+ph[:,1:2]),.34*np.cos(q*8+ph[:,2:])],-1);duz=np.stack([.5*(q-.5)*np.cos(ph[:,:1])+.12*np.sin(q*13+ph[:,1:2]),.2*np.sin(q*9+ph[:,2:]),.5*(q-.5)*np.sin(ph[:,:1])+.12*np.cos(q*12+ph[:,2:])],-1)
    pv,pf=tupler(yer[:,None]+dog,.055,6);po=ob(mesh('pro',pv,pf,mat('pro','#58d0c0','#e0fff8',.8,.3,ic=.25)));bz=ob(mesh('pbz',pv,pf,mat('pbz','#fff6e2','#ffffff',.6,.35,ic=.18)))
    isi=mesh('isi',*kure(.5,2),parla_mat('#ff8a2e',2.2));IS=[(ob(isi),g.uniform(-9,9),g.random(),g.uniform(.6,1.5)) for _ in range(70)]
    def kare(u,t):
        cep=lerp(13,-7.5,ss(.05,.80,u));p=np.clip((c_[:,2]-cep+g_*1.2)/2.6,0,1);p=p*p*(3-2*p);pp=np.repeat(p,nv)[:,None];o.data.color_attributes['Col'].data.foreach_set('color',np.c_[can*(1-pp)+ol*pp,np.ones(len(pp))].astype(np.float32).ravel());o.data.attributes['Pis'].data.foreach_set('value',(pp[:,0]*.86).astype(np.float32))
        bzl=1-.13*pp.reshape(n,nv,1)*(1+.35*np.sin(v0[None,:,2:]*5+v0[None,:,:1]*4+np.arange(n)[:,None,None]));upd(o,(c_[:,None]+(V_-c_[:,None])*bzl*(1+.012*np.sin(t*2+np.arange(n)))[:,None,None]).reshape(-1,3))
        w=p[A_][:,None,None];hr=dog*(1-w)+duz*w*1.25+.05*np.sin(t*3+ph[:,:1,None])*(1-w);P_=yer[:,None]+hr+np.array([0,-.55,0])*w;a_=tupler(P_,.055+.03*w[:,:,0],6)[0].reshape(len(yer),K*6,3);giz=np.array([0,0,900.]);upd(po,np.where(w<.5,a_,a_+giz).reshape(-1,3));upd(bz,np.where(w>=.5,a_,a_+giz).reshape(-1,3))
        for i,ck in enumerate(CK):ck.scale=(1-.45*p[i],)*3
        for k_,x,f,s_ in IS:q_=(f+t*.45)%1;k_.location=(x+.4*math.sin(q_*9+f*9),-1.9,lerp(14,cep-1.5,q_));k_.scale=(s_*math.sin(q_*math.pi)*(1-ss(.82,.97,u))+1e-4,)*3
        kamera(lerp(27,34,u),lerp(-.22,.18,u),lerp(.10,.04,u),(0,0,lerp(3.0,.4,u)));anc('ol',c_[np.argmin(np.abs(c_-[2.5,0,4.6]).sum(1))]+[0,-1.2,0])
    g_=np.random.default_rng(1).uniform(-1,1,n);return kare
def v4():
    """kılcal damar sızdırır"""
    lens(34);fon();isik(1.5,1.);g=np.random.default_rng(4);x=np.linspace(-20,20,220);ek=np.c_[x,0*x,1.7*np.sin(x*.22+.5)+.4*np.sin(x*.55)];R=2.7
    a=np.linspace(0,2*math.pi,60,endpoint=False);T_=np.gradient(ek,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None];X_,Y_=cerceve(T_);yz=ek[:,None]+R*(np.cos(a)[None,:,None]*X_[:,None]+np.sin(a)[None,:,None]*Y_[:,None]);v=yz.reshape(-1,3);v=v+(v-np.repeat(ek,60,0))/R*gur(v,.8,.22)[:,None]
    m=mat('duv','#f0555a','#ffc4b4',.9,.22,ic=.10,camsi=True,alfa=.10,tane=.35,tolc=1.1);dv=ob(mesh('duv',v,izgara(220,60,True),m))
    # damar duvarı hücrelerinin çekirdekleri + aralıkları
    ck=mesh('dck',*kure(.62,3),mat('dck','#b23a6a','#ffb8d0',.6,.3,ic=.1));CK=[]
    for i in range(12,215,17):
        for j in range(5):k_=int((j*12+(i%3)*4)%60);p=yz[i,k_];n_=(p-ek[i])/R;o=ob(ck,p,Vector(n_.tolist()).to_track_quat('Z','Y').to_euler(),(1.35,.8,.28))
    # arka doku: kolajen
    n=260;q=np.linspace(0,1,16);p0=g.uniform([-22,3.5,-19],[14,9,19],(n,3));an=g.normal(0,.5,n);L_=g.uniform(8,16,n);P=np.stack([p0[:,:1]+q*L_[:,None]*np.cos(an)[:,None],p0[:,1:2]+.5*np.sin(q*6+an[:,None]*9),p0[:,2:]+q*L_[:,None]*np.sin(an)[:,None]+.5*np.sin(q*8+an[:,None]*20)],-1);vv,ff=tupler(P,g.uniform(.12,.38,(n,1)),7);ob(mesh('kol',vv,ff,et('kol','#e39a8c','#c96a64','#ffe8dc',.5,.35,ic=.05,lek=.4,tb=.2)));ob(mesh('ard',[(-40,10,-40),(40,10,-40),(40,10,40),(-40,10,40)],[(0,1,2,3)],et('ard','#8c2430','#5e1420','#ff9a88',.2,.5,ic=.05,lek=.3,tb=.5,to=.6)))
    al=al_mesh(1.35);AL=[(ob(al),g.random(),g.random()**.5*1.35,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(64)]
    dm=damla('plz','#ffcf4a',.30,.45,3);DM=[]
    for i in range(620):
        s=int(g.choice([42,84,128,168])+g.normal(0,3));k_=int(g.integers(60));p=yz[s,k_];n_=(p-ek[s])/R;n_=n_+g.normal(0,.35,3);n_[1]-=.25;DM.append((ob(dm),s/220,ek[s],p,n_/np.linalg.norm(n_),g.random(),g.uniform(.5,1.35),g.uniform(3.,9.)))
    def kare(u,t):
        ak=ss(.12,.62,u);sz=v+((v-np.repeat(ek,60,0))/R)*(.30*ss(.05,.4,u)+.10*np.sin(t*4+np.repeat(x,60)*.3))[:,None];upd(dv,sz)
        for o,f,r,b_,rr in AL:q=(f+t*.16)%1;p=yol(ek,q);o.location=(p[0],r*math.cos(b_),p[2]+r*math.sin(b_));o.rotation_euler=rr+t*1.2
        for o,_,e,p,n_,f,s,L in DM:
            q=(f+t*.22)%1;gor=(f*7.13)%1<ak;w=min(1,q/.25);p_=e*(1-w)+p*w if q<.25 else p+n_*L*(1-(1-(q-.25)/.75)**1.7);o.location=Vector(p_+[0,-.2,0]);o.scale=(s*gor*min(1,q*6)*min(1,(1-q)*5)+1e-4,)*3
        kamera(lerp(30,38,u),lerp(-.26,.20,u),lerp(.12,.05,u),(0,0,.2));anc('pl',yz[128,0]+[.5,-2.5,3.4])
    return kare
class Kabarcik:
    """üst deriyi alt deriden ayırır, araya sıvı koyar"""
    def __init__(o,b,R=6.6,y0=2.2):
        o.b,o.R,o.y0=b,R,y0
        yuz_sil(b.on,lambda q:(np.abs(q[...,0]).max(1)<R)&((q[...,2]-zpap(q[...,0])).max(1)>-.03)&((q[...,2]-zpap(q[...,0])).min(1)<.03));x=np.linspace(-R,R,120)
        o.x=x;m=mat('sivi','#ffd98a','#fff8e0',1.,.06,ic=.16,camsi=True,alfa=.42);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.s=ob(mesh('sivi',np.zeros((120*24,3)),izgara(120,24),m));y=np.linspace(0,16,40);X,Y=np.meshgrid(np.linspace(-W,W,150),y,indexing='ij');v=np.c_[X.ravel(),Y.ravel(),zpap(X.ravel())-.04+.10*np.sin(Y.ravel()*2.1)];o.t=ob(mesh('tab',v,izgara(150,40),et('tab','#f08a80','#d9605e','#ffd8cc',.5,.28,ic=.10,lek=.8,tb=.3)))
        g=np.random.default_rng(3);me=damla('pz','#ffe08a',.10,.5);o.P=[(ob(me),g.uniform(-.85,.85),g.random(),g.uniform(.5,1.6),g.uniform(0,6)) for _ in range(90)]
    def yuk(o,x,y):return np.clip(1-(x/o.R)**2-((y-o.y0)/(o.R*1.05))**2,0,1)**.62
    def kur(o,H,t,ek=lambda v:v.copy()):
        def fn(v):
            w=ek(v);u_=ss_(v[:,2],zpap(v[:,0])-.02,zpap(v[:,0])+.03);h=o.yuk(v[:,0],np.maximum(v[:,1],0));w[:,2]+=H*h*u_*(1+.02*math.sin(t*3));w[:,0]+=.10*H*h*u_*v[:,0]/o.R;return w
        o.b.kur(fn);p=o.b.ep;nv=42;c_=p.v.reshape(-1,nv,3).mean(1);h=H*o.yuk(c_[:,0],0*c_[:,0]);w=ek(p.v).reshape(-1,nv,3)+np.stack([.10*h*c_[:,0]/o.R,0*h,h+.02],-1)[:,None];p.def_(lambda v:w.reshape(-1,3));z0=zpap(o.x)-.03;h=H*o.yuk(o.x,0*o.x);s=np.linspace(0,1,24)[None];Z=z0[:,None]+(h[:,None]+.05)*s;upd(o.s,np.stack([np.repeat(o.x[:,None],24,1),-.05-.42*np.sin(s*math.pi)*np.minimum(1,h[:,None]),Z],-1).reshape(-1,3))
        for q,x,f,s_,a in o.P:X=x*o.R;hh=H*float(o.yuk(np.array([X]),np.array([0.]))[0]);q.location=(X+.2*math.sin(t+a),-.25-.2*math.sin(f*9),float(zpap(np.array([X]))[0])+hh*(.12+.76*((f+.04*t)%1)));q.scale=(s_*min(1,hh)+1e-3,)*3
def v5():
    """su kabarcığı yükselir"""
    lens(34);fon();isik(1.8,1.);b=Blok(kil=False);K_=Kabarcik(b);PR=pis_renk(b);g=np.random.default_rng(9);dm=damla('dk','#ffcf4a',.13,.5);DM=[(ob(dm),g.uniform(-5.6,5.6),g.random(),g.uniform(.6,1.4)) for _ in range(110)]
    def kare(u,t):
        h=ss(.03,.58,u);K_.kur(.05+4.3*h+.10*math.sin(t*5)*math.exp(-abs(u-.6)*14),t);pisir(b,.75,PR,6.6)
        for o,x,f,s in DM:q=(f+t*.4)%1;o.location=(x*(1.15-.15*q),-.7,lerp(-5.6,float(zpap(np.array([x]))[0])+.2,q));o.scale=(s*math.sin(q*math.pi)*(1-ss(.62,.8,u))+1e-4,)*3
        kamera(lerp(38,33,ss(0,.6,u))+3*ss(.7,1,u),lerp(-.24,.22,u),lerp(.10,.26,u),(0,1,lerp(-1.4,.5,h)));anc('kab',(1.2,-.4,1.2+2.2*h))
    return kare
def v6():
    """serin akan su ısıyı çeker"""
    lens(34);fon(renk='#4a1420');isik(2.1,1.);b=Blok(kil=False);b.kur(lambda v:v);P=alan_isi(b);PR=pis_renk(b);pisir(b,.5,PR);F=Film('#a8dcff',.30,nx=240,ny=70,kenar='#ffffff');F.o.data.materials[0].node_tree.nodes['P'].inputs['Roughness'].default_value=.03
    z=np.linspace(0,26,150);a=np.linspace(0,2*math.pi,48,endpoint=False);ms=mat('su','#b8e4ff','#ffffff',1.1,.03,ic=.10,camsi=True,alfa=.26);ms.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;SU_=ob(mesh('su',np.zeros((150*48,3)),izgara(150,48,True),ms));g=np.random.default_rng(3);dm=mesh('sd',*kure(.22,3),mat('sd','#cfeeff','#ffffff',1.,.05,ic=.25,camsi=True,alfa=.5));DM=[(ob(dm),g.uniform(0,6.28),g.random(),g.uniform(.5,1.5),g.uniform(3,8)) for _ in range(120)]
    IS=[(ob(mesh('ik',*kure(.45,2),parla_mat('#ff8a30',2.))),g.uniform(-6.5,6.5),g.random(),g.uniform(.6,1.3)) for _ in range(46)]
    def kare(u,t):
        k=ss(-.03,.06,u);kf=ss(.05,.13,u);F.o.hide_render=bool(kf<.02);sg=ss(.12,.92,u);der=lerp(8.6,1.2,sg);isi_yaz(P,isi_f(der,.88*(1-.92*sg),8.4,2.))
        F.kur(lambda x,y:kf*(.42+.16*np.sin(np.hypot(x,y-4)*2.2-t*11)*np.exp(-np.hypot(x,y-4)/9)+.9*np.exp(-(np.hypot(x,y-4)/2.6)**2)))
        r=(1.45+.9*np.exp(-z/1.1)+.10*np.sin(z*1.3-t*14)+.06*np.sin(z*2.9-t*19))*k;zz=z+(1-k)*20;upd(SU_,np.stack([np.outer(r,np.cos(a))+(.18*np.sin(z*.5-t*5))[:,None],4+np.outer(r,np.sin(a)),np.repeat(zz[:,None],48,1)+.3],-1).reshape(-1,3))
        for o,b_,f,s,L in DM:q=(f+t*1.3)%1;o.location=(math.cos(b_)*(1.5+L*q),4+math.sin(b_)*(1.5+L*q),.6+5*s*q*(1-q)*2);o.scale=(s*kf*(1-q)+1e-4,)*3
        for o,x,f,s in IS:q=(f+t*.55)%1;o.location=(x,-.9,lerp(-der*.8,.6,q));o.scale=(s*math.sin(q*math.pi)*(1-ss(.7,.95,u))*k+1e-4,)*3
        kamera(lerp(56,44,ss(0,.8,u)),lerp(.24,-.18,u),lerp(.30,.18,u),(0,2,lerp(1.5,-2.2,u)));anc('isi',(3.8,-.8,-max(1.,der*.55)))
    return kare
def v7():
    """eski tabaka dökülür, altından yeni deri çıkar"""
    lens(34);fon();isik(2.0,1.);b=Blok(kil=False);b.kur(lambda v:v);g=np.random.default_rng(12);yeni=C('#f4a596')
    s=g.uniform([-7.4,-.1],[7.4,13],(64,2));PL=[];n=26;xx=np.linspace(-7.6,7.6,190);yy=np.linspace(-.25,12.6,150);X,Y=np.meshgrid(xx,yy,indexing='ij');_,ii=cKDTree(s).query(np.c_[X.ravel()+.35*np.sin(Y.ravel()*3),Y.ravel()+.3*np.sin(X.ravel()*2.6)]);ii=ii.reshape(X.shape);ic=(np.abs(X)/7.5)**4+(np.maximum(Y-3,0)/9.4)**4<1;zk=(.16+.10*gur(np.c_[X.ravel(),Y.ravel(),0*X.ravel()],1.1)).reshape(X.shape);mk=et('kabuk','#e6c79c','#b98552','#fff2d8',.5,.55,ic=.05,lek=1.1,tb=.6,to=3.,coat=.2)
    Q=izgara(190,150);fi=ii.ravel()[Q];tam=(fi==fi[:,:1]).all(1)|True;fs=ii.ravel()[Q[:,0]]
    for k in range(len(s)):
        q=Q[(fs==k)&ic.ravel()[Q].all(1)]
        if len(q)<6:continue
        u_,inv=np.unique(q,return_inverse=True);v=np.c_[X.ravel()[u_],Y.ravel()[u_],zk.ravel()[u_]];c_=v.mean(0);r=np.linalg.norm(v[:,:2]-c_[:2],axis=1);v=v-c_;alt=v-[0,0,.13];m_=len(v);f=inv.reshape(-1,4);PL.append((ob(mesh('kb',np.r_[v,alt],np.r_[f,f[:,::-1]+m_],mk)),c_,g.random(),g.uniform(-1,1,3)))
    for p in(b.ust,b.ep):
        k=(np.exp(-(np.abs(p.v[:,0])/7.2)**6)*np.exp(-(np.maximum(p.v[:,1]-10,0)/2.5)**2))[:,None]*.55;p.y0=p.col*(1-k)+yeni*k
    hc=mesh('yh',*kure(.12,2),mat('yh','#ffb4a4','#fff0e8',.8,.3,ic=.25));HC=[(ob(hc),x,g.random()) for x in g.uniform(-7,7,120)]
    def kare(u,t):
        for o,c_,f,r in PL:
            q=ss(.10+f*.34+.012*abs(c_[0]),.34+f*.34+.012*abs(c_[0]),u);o.location=(c_[0]+q*q*(3*r[0]+c_[0]*.5),c_[1]-4*q*q,c_[2]+.25*math.sin(min(1,q*3)*math.pi/2)*(q>0)+13*q*q);o.rotation_euler=(r[0]*2.6*q,r[1]*2.6*q,r[2]*2*q);o.scale=(1-.65*ss(.6,1,q)+1e-3,)*3;o.hide_render=bool(q>.995)
        w=ss(.45,.95,u)
        for p in(b.ust,b.ep):p.renk(p.y0*(1-w)+p.col*w)
        for o,x,f in HC:q=(f+t*.5)%1;zp=float(zpap(np.array([x]))[0]);o.location=(x,-.32,lerp(zp+.1,-.15,q));o.scale=(math.sin(q*math.pi)*(1-ss(.5,.7,u))+1e-3,)*3
        kamera(lerp(32,56,ss(.05,.95,u)),lerp(-.22,.20,u),lerp(.34,.42,u),(0,2.5,lerp(-.4,-2.,u)));anc('yeni',(1.5,1.5,.1))
    return kare
def v8():
    """yanığın iç içe bölgeleri: ölü çekirdek, yavaşlayan halka, kızaran dış"""
    lens(34);fon();isik(2.0,1.);b=Blok(kil=False);b.kur(lambda v:v);PR=pis_renk(b);R1,R2,R3=4.6,8.2,11.5
    def uz(v):return np.sqrt(v[:,0]**2+(1.45*v[:,2])**2+(.75*np.maximum(v[:,1]-1,0))**2)+.35*np.sin(v[:,0]*1.3+v[:,2]*.9)
    for p in b.p:p.d=uz(p.v);p.g=p.col.mean(1,keepdims=True)
    a=np.linspace(math.pi*1.0,math.pi*2.0,90);HL=[]
    for R,c_ in((R1,'#fff0d0'),(R2,'#ffb04a')):
        P=np.c_[R*np.cos(a),0*a-1.15,R*np.sin(a)/1.45];HL.append((tup(P,.085,mat('hl'+c_,c_,'#ffffff',.6,.3,ic=1.1),8),P))
    al=ALY(.34);g=np.random.default_rng(7);AL=[]
    for j,(ek,r,_) in enumerate(b.dam):
        for i in range(44 if r>.4 else 26):AL.append((ob(al),j,g.random(),g.normal(0,.12,2),g.uniform(0,6.28,3)))
    # akış hızı halkada düşer, çekirdekte durur: konum tablosu
    TB=[]
    for ek,r,_ in b.dam:
        d=uz(np.c_[ek[:,0],0*ek[:,0],ek[:,2]]);h=.10+.90*ss_(d,R1+.6,R2+1.6);zm=np.r_[0,np.cumsum(1/h)];TB.append(zm[:-1]/zm[-2])
    def kare(u,t):
        k1,k2,k3=ss(.0,.22,u),ss(.06,.34,u),ss(.16,.50,u);n2=.5+.5*math.sin(t*3.2);vur=ss(.52,.60,u)
        for p in b.p:
            q1=(k1*(1-ss_(p.d,R1-.5,R1+.4)))[:,None];q2=(k2*ss_(p.d,R1-.3,R1+.5)*(1-ss_(p.d,R2-.6,R2+.6)))[:,None];q3=(k3*ss_(p.d,R2-.4,R2+.8)*(1-ss_(p.d,R3-1,R3+2)))[:,None]
            c=p.col*(1-q1)+(p.g*.55+C('#efe2c8')*.55)*q1;c=c*(1-.62*q2)+(p.col*.30+C('#8a3f78')*.62)*.62*q2*(1+.45*vur*n2);c=c*(1-.38*q3)+C('#ff5a55')*.38*q3;p.renk(np.clip(c,0,1))
        for (o,P),k in zip(HL,(k1,k2)):o.scale=(k+1e-3,)*3;o.hide_render=bool(k<.02)
        for o,j,f,e,r in AL:
            ek=b.dam[j][0];q=(f+t*.05)%1;x=float(np.interp(q,TB[j],np.arange(len(ek))));i=int(min(x,len(ek)-2));p=ek[i]*(1-x+i)+ek[i+1]*(x-i);o.location=(p[0],p[1]-b.dam[j][1]-.12,p[2]+e[0]);o.rotation_euler=r+t*.8;o.scale=(.75 if b.dam[j][1]<.4 else 1.,)*3
        kamera(lerp(52,42,ss(.0,.9,u)),lerp(.22,-.18,u),lerp(.20,.13,u),(0,1,-2.6));anc('olu',(.4,-1.2,-1.4));anc('halka',(5.4,-1.1,-3.2))
    return kare
def v9():
    """ter bezi kanalından yeni hücreler çıkar, yarayı örter"""
    lens(34);fon();isik(1.7,1.);b=Blok(kil=False,damar=False);R=9.2;K0=lambda x:1-ss_(np.abs(x),R-1.1,R)
    def asin(v):
        w=v.copy();k=K0(v[:,0])*(1-ss_(v[:,1],13,16));zt=zpap(v[:,0])*.55-.72;w[:,2]=np.where(v[:,2]>zt,v[:,2]*(1-k)+(zt+.10*np.sin(v[:,1]*2.3+v[:,0]*1.7)*.5)*k,v[:,2]);return w
    b.kur(asin);nv=42;c_=b.ep.v.reshape(-1,nv,3).mean(1);giz=np.repeat((np.abs(c_[:,0])<R-.35)*900.,nv);b.ep.def_(lambda v:v+np.c_[0*giz,giz,0*giz]);q=(K0(b.ust.v[:,0])*(1-ss_(b.ust.v[:,1],13,16)))[:,None];b.ust.renk(b.ust.col*(1-q)+C('#d9574f')*q)
    ek=[];KX=(-5.6,.3,6.0)
    for x0 in KX:
        z=np.linspace(-1.0,-7.6,60);y1=np.c_[x0+.38*np.sin(z*2.6),-1.05+.22*np.cos(z*2.6),z];a=np.linspace(0,5.2*math.pi,130);yu=np.c_[x0+1.15*np.sin(a)*(.7+.3*np.sin(a*.37)),-1.2-.45*np.cos(a*1.3),-8.7-1.0*np.cos(a)*.75-.12*a+.6];w=np.linspace(0,1,14)[1:-1,None];ek.append(np.r_[y1,y1[-1]*(1-w)+yu[0]*w,yu])
    md=mat('kan','#7fc4e8','#f0fbff',.9,.18,ic=.10,camsi=True,alfa=.20)
    for e in ek:tup(e,.46,md,16)
    ic=mesh('kh',*kure(.19,2),mat('kh','#ff9f94','#fff0ea',.7,.28,ic=.13));g=np.random.default_rng(4);KH=[]
    for j,e in enumerate(ek):
        for i in range(120):KH.append((ob(ic),j,i/120,i*2.4,g.uniform(.85,1.15)))
    # yüzeye yayılan hücreler
    v0,f0=kure(1,3);nn=len(v0);H_=[]
    for s in range(3):
        for x in np.arange(-R+.2,R-.1,.50):
            for yy in range(5):H_.append((x+(s%2)*.25+g.normal(0,.03),s,yy,min(abs(x-k) for k in KX)+.35*yy+1.5*s+g.uniform(0,.3)))
    H_=np.array(H_);n=len(H_);ye=g.random(n);col=np.repeat(np.clip(C('#ffab9c')*g.uniform(.86,1.12,(n,1)),0,1),nn,0);yo=ob(mesh('yd',np.zeros((n*nn,3)),(f0[None]+np.arange(n)[:,None,None]*nn).reshape(-1,3),vet('#fff0ea',.6,.28,.12,.08,3.,.9),col=col));cm=mesh('yc',*kure(.11,2),mat('yc','#7a3fb8','#e0c8ff',.6,.3,ic=.16));CK=[ob(cm) if h[2]==0 else None for h in H_];ya=H_[:,0][:,None]-np.array(KX)[None];yk=np.array(KX)[np.argmin(np.abs(ya),1)]
    def kare(u,t):
        yay=lerp(-1.,7.0,ss(.34,.97,u));k=np.clip((yay-H_[:,3])/.8,0,1);k=k*k*(3-2*k);x=yk+(H_[:,0]-yk)*(.55+.45*k);zt=zpap(x)*.55-.62;ce=np.stack([x,-.45+.72*H_[:,2],zt+.24+.33*H_[:,1]-.5*(1-k)],-1);sc=np.stack([.33*k,.38*k,(.225-.035*H_[:,1])*k],-1)+1e-4;upd(yo,(ce[:,None]+v0[None]*sc[:,None]).reshape(-1,3))
        for c_,p,q in zip(CK,ce,k):
            if c_:c_.location=Vector(p+[0,-.33,.02]);c_.scale=(q+1e-3,)*3
        hz=ss(.10,.5,u)
        for o,j,f,a,s in KH:q=(f-.055*t*hz)%1;e=ek[j];i=q*(len(e)-2);p=yol(e,q);o.location=(p[0]+.27*math.cos(a+t*.5),p[1]-.10+.20*math.sin(a+t*.5),p[2]);o.scale=(s*min(1,q*14+.2)*min(1,(1-q)*14),)*3
        kamera(lerp(34,30,u),lerp(-.22,.20,u),lerp(.08,.20,u),(0,0,lerp(-5.2,-2.6,ss(.15,.75,u))));anc('ter',ek[1][34]);anc('hu',(2.2,-.8,-.7))
    return kare
exec(open(os.path.join(_d,'govde.py')).read())
def v11():
    """refleks: omurilik eli çeker, acı sonra beyne varır"""
    def ref(G):
        p=G.sinyal_yolu('parmak');p=p[:int(np.argmax(np.abs(p[:,0])<.4))][::-1];p=np.stack([np.interp(np.linspace(0,1,160),np.linspace(0,1,len(p)),p[:,j]) for j in range(3)],1);A=Akis([p],'#7fe9ff',70,.62,.55,2.6,9);b=ob(mesh('rb',*kure(1.7,3),parla_mat('#7fe9ff',4.)))
        def f(u,t,g):q=min(1,max(0,(u-.43)/.10));A.kare(t,(1. if u>.43 else 0.)*(1-ss(.62,.74,u)),.9,bas=q,olc=.7);b.location=Vector(p[int(q*159)]);b.scale=(.8 if 0<q<1 else 1e-3,)*3
        return f
    return govde_sahne([(0,(96,.12,.03,(20,0,20))),(.10,(96,.12,.03,(20,0,20))),(.32,(112,-.05,.04,(10,0,48))),(.50,(112,-.05,.04,(10,0,48))),(.80,'beyin'),(1,'beyin')],yara='parmak',sinyal=[('parmak',.02,.54)],parla={'omurilik':[(.36,0),(.44,1.1),(.62,.5)],'beyin':[(.54,0),(.66,1)]},capa={'omurilik':(0,3,69)},ek=ref)
def v12():
    """alarm: böbrek üstü bezi -> adrenalin -> kalp, akciğer"""
    h='#ff9a1c';return govde_sahne([(0,'beyin'),(.10,'beyin'),(.27,'bobrek_on'),(.40,'bobrek_on'),(.60,'kalp'),(.70,'kalp'),(1,'gogus')],gizle=('mide','bagirsak','karaciger','safra'),sinyal=[('beyin>adrenal',.05,.26)],akis=[('adrenal','kalp',h,.27,.50,60),('adrenal2','kalp',h,.27,.50,60),('kalp','akciger',h,.62,.84,46),('kalp','akciger2',h,.62,.84,46)],parla={'beyin':[(0,.7),(.2,.3)],'hipotalamus':[(0,.4),(.08,1.4)],'adrenal':[(.20,0),(.28,1.2),(.6,.8)],'kalp':[(.46,0),(.56,.5),(.8,.2)],'akciger':[(.66,0),(.84,.5)]},nabiz=(1.15,2.3,.46,.62),nefes=(.25,.55,.55,.8))
def v13():
    """geniş yanık: sıvı kaybı, kalp, vazopressin, böbrek, karaciğer"""
    s='#ffe08a';b='#7fd4ff'
    def siz(G):
        g=np.random.default_rng(6);i=g.choice(np.flatnonzero((G.vb[:,2]>14)&(G.vb[:,2]<62)&(G.vb[:,1]<0)),90,False);p=G.vb[i];o=ob(mesh('sz',np.zeros((90*42,3)),(kure(1,2)[1][None]+np.arange(90)[:,None,None]*42).reshape(-1,3),mat('sz',s,'#ffffff',.8,.2,ic=.7)));k0=kure(1,2)[0];f=g.random(90);d=np.c_[p[:,0]*.10,np.full(90,-5.),g.normal(0,.4,90)]
        def kr(u,t,g_):q=(f+t*.45)%1;r=.8*np.sin(q*math.pi)*ss(.04,.14,u)*(1-ss(.36,.48,u));upd(o,((p+d*q[:,None])[:,None]+k0[None]*r[:,None,None]).reshape(-1,3))
        return kr
    return govde_sahne([(0,'govde'),(.20,'govde'),(.36,'kalp'),(.46,'kalp'),(.58,'beyin'),(.62,'beyin'),(.76,'bobrek'),(.84,'bobrek'),(1,'karaciger')],damar={'ten_damar':[(0,1.),(.16,1.7)]},ten=[(0,1.,'#ffb59a'),(.10,1.7,'#ff5a38'),(1,1.4,'#ff6a48')],akis=[('hipofiz','bobrek',b,.54,.74,60),('hipofiz','bobrek2',b,.54,.74,60),('karaciger','kalp','#fff0b8',.88,.99,60)],parla={'kalp':[(.28,0),(.38,.5),(.52,0)],'hipotalamus':[(.48,0),(.57,1.5)],'bobrek':[(.68,0),(.78,1)],'karaciger':[(.84,0),(.94,.7)]},nabiz=(1.15,2.4,.14,.36),ek=siz)
exec(RUN)
