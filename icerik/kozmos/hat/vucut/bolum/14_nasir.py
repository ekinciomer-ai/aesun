import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
SEV=.52   # yarık düzeyi: üst derinin ortası (dikensi kat)
NEM=C('#e8a898')
class Taban:
    """ayakkabının içi: beyaz astar + deri dış yüz, yuvarlak köşeli takoz. yer(x,z,rot)"""
    def __init__(o,gx=11.,gy=12.,renk=('#2f7f9c','#1c566e'),yc=11.5):
        v,f=kure(1,6);v=v/np.power((np.abs(v)**6).sum(1),1/6)[:,None];o.e=bpy.data.objects.new('ta',None);S.collection.objects.link(o.e)
        def par(ad,boy,z,m):w=v*[gx,gy,boy]+[0,yc,z];w[:,2]+=.006*w[:,0]**2+gur(w,.6,.10);a=ob(mesh(ad,w,f,m));a.parent=o.e;return a
        o.p=[par('astar',1.05,.62,et('ast','#f3efe6','#d6cfc2','#ffffff',.45,.7,ic=.05,lek=2.4,tb=.9,to=5.,coat=.0)),par('dis',2.1,3.7,et('dis',renk[0],renk[1],'#bfeaff',.5,.38,ic=.05,lek=.8,tb=.35,to=2.4,coat=.5))]
        mi=et('dikis','#fff6e0','#e8d6b0','#ffffff',.5,.5,ic=.08,lek=1.,tb=.2)
        for x in np.arange(-gx+2.,gx-1.4,1.5):a=ob(mesh('dk',*tupler([np.array([[x+q*.95,yc-gy-.10-.12*math.sin(q*math.pi),2.9+.006*x*x] for q in np.linspace(0,1,10)])],.13,8),mi));a.parent=o.e
    def yer(o,x,z,r=0.):o.e.location=(x,0,z);o.e.rotation_euler=(0,r,0)
def makas(s,ust=1.,alt=0.,der=5.):
    """katmanları yana kaydırır: yüzey ust*s, der derinlikte alt*s"""
    return lambda v:v+np.c_[s*(alt+(ust-alt)*ss_(v[:,2],-der,0.))*np.exp(-(v[:,0]/13)**6),0*v[:,0],0*v[:,0]]
def topla(*F):
    def f(v):
        w=v.copy()
        for g in F:w=w+g(v)-v
        return w
    return f
def v1():
    """ayakkabı bastırıp sürtünür; kalkınca üst derinin içinde yarık açılır"""
    lens(34);fon();isik(2.1,1.);b=Blok(kil=False);K_=Kabarcik(b,R=5.6,sev=SEV,renk='#ffe2b0');T=Taban()
    def kare(u,t):
        ba=ss(.03,.12,u)*(1-ss(.42,.52,u));s=2.1*math.sin(t*4.2)*ba;k=ss(.44,.62,u);T.yer(s*1.02,lerp(4.5,.05,ss(.0,.10,u))-.42*ba+19*k*k,.0);bz=ezme(.30*ba,R=7.5,der=1.6,lam=7,yan=.2);ac=ss(.50,.74,u);K_.kur(.0+1.15*ac+.05*math.sin(t*4)*ac,t,topla(makas(s),bz))
        z=ss(.44,.80,u);kamera(lerp(52,17,z),lerp(-.30,.14,u),lerp(.14,.10,u),(0,1,lerp(-.4,-.35,z)));anc('yar',(.3,-.5,-.1+.4*ac))
    return kare
def ayakkabi(Y,h=.30):
    """boyuna kesilmiş ayakkabı kabuğu + taban, ayağın deri yüzeyinden türetilir"""
    g=[np.arange(a,c,h,dtype=np.float32) for a,c in((-11,20.5),(-2.2,8),(-11.5,5.5))];P=np.stack(np.meshgrid(*g,indexing='ij'),-1);D=_sm(np.minimum(_kap(P,(-.6,.3,36),(-.5,.1,5),5.2,3.2),_el(P,(-.4,-.2,.6),(3.3,3.5,3.6))),Y.ayak_sdf(P),1.6);x,y,z=P[...,0],P[...,1],P[...,2];ust=1.6-.16*np.clip(x+2,0,99)+1.6*np.exp(-((x+7)/2.2)**2);kes=-.6-y;Q=P.copy();Q[...,2]=-5.6;iz=np.minimum(Y.ayak_sdf(Q),_kap(Q,(-4.6,.2,-5.6),(11,.2,-5.6),2.7,3.4))
    def yap(ad,E,m):v,f,_,_=_mc(np.pad(E,1,constant_values=9.),0,spacing=(h,)*3);v=v-h+np.array([q[0] for q in g]);return ob(mesh(ad,v,f[:,::-1].copy(),m))
    m1=et('sy','#2f7f9c','#1c566e','#bfeaff',.5,.4,ic=.05,lek=.7,tb=.3,to=2.4,coat=.5);m2=et('as','#f6f1e6','#ddd4c4','#ffffff',.45,.7,ic=.06,lek=1.8,tb=.6,to=5.,coat=0.);m3=et('tb','#fbfbf6','#dfe3e4','#ffffff',.45,.45,ic=.07,lek=.5,tb=.2,coat=.3)
    return [yap('sy',np.maximum.reduce([D-.95,.52-D,z-ust,kes,-7.7-z]),m1),yap('as',np.maximum.reduce([D-.56,.06-D,z-ust-.12,kes-.05,-7.7-z]),m2),yap('tb',-_sm(_sm(-(iz-.55),-(np.abs(z+8.55-.012*np.maximum(x-9,0)**2)-.80),.35),-(kes-.05),.15),m3)]
def v2():
    """topuk kemiği kayar, deri astara tutunup kalır"""
    lens(34);fon();isik(2.6,1.05);Y=Ayak(kas=False,bag=False,ten=.7,alfa=.16);Y.kare(0,0);ayakkabi(Y);K0=[(o,o.location.copy()) for o in(Y.F,*Y.bac)];v=Y.v;kt=np.exp(-np.maximum(0,np.linalg.norm((v-[-7.3,0,-3.9])/[1.5,3.4,2.7],axis=1)-.35)**2*3.2);c0=C('#c9745c')*np.ones((len(v),1));at=Y.ten.data.attributes['Op'].data
    def kare(u,t):
        s=.95*math.sin(t*4.2)*ss(.0,.08,u)
        for o,l in K0:o.location=l+Vector((s,0,.10*abs(s)))
        k=ss(.50,.60,u);p=(kt*k*(.86+.14*math.sin(t*7)))[:,None];renk_yaz(Y.ten,c0*(1-p)+C('#ff7a3c')*p);at.foreach_set('value',(.80*p[:,0]).astype(np.float32));kamera(lerp(44,29,ss(.05,.62,u)),lerp(-.10,-.34,u),lerp(.06,.10,u),(lerp(-.5,-3.6,ss(.05,.62,u)),0,lerp(-2.4,-3.6,u)));anc('kemik',(-4.6+s,-2.4,-4.6));anc('deri',(-7.3,-1.2,-2.6))
    return kare
def v8():
    """katmanlar sağa sola esner: dikey ışıklı ipler eğilir"""
    lens(34);fon();isik(1.6,1.);b=Blok(kil=False);K_=Kabarcik(b,R=5.,sev=SEV,renk='#ffe2b0');T=Taban();n=11;q=np.linspace(0,1,40);X=np.linspace(-8.5,8.5,n);P0=np.stack([np.repeat(X[:,None],40,1),0*q[None]+np.zeros((n,1))-.55,-.05-9.6*q[None]+np.zeros((n,1))],-1);ip=ob(mesh('ip',*boru(P0,.10,8),mat('ip','#ffe26a','#ffffff',.5,.3,ic=1.3)))
    def kare(u,t):
        g=ss(.02,.12,u);s=2.7*math.sin(t*3.6)*g;f=makas(s,1.,-.35,6.5);bz=ezme(.22,R=8,der=1.4,lam=7,yan=.1);F=topla(f,bz);ac=.55*ss(.72,.95,u);K_.kur(ac,t,F);T.yer(s,-.22+ac*.85,0);w=F(P0.reshape(-1,3)).reshape(P0.shape);w[...,2]+=ac*.9*(P0[...,2]>zpap(X)[:,None]*SEV);upd(ip,boru(w,.10,8)[0])
        kamera(lerp(37,30,u),lerp(-.22,.18,u),lerp(.09,.05,u),(0,1,lerp(-2.6,-2.,u)));anc('mak',(float(w[7,14,0]),-.7,float(w[7,14,2])))
    return kare
def hucre_mat(ad,renk,kenar='#fff0ea',alfa=.34):return mat(ad,renk,kenar,1.,.18,ic=.13,camsi=True,alfa=alfa,tane=.12,tolc=1.4)
def kutu_kure(n=4,p=3.2,sub=4,tohum=1):
    v,f=kure(1,sub);v=v/np.power((np.abs(v)**p).sum(1),1/p)[:,None];return [(v*(1+gur(v+i*3+tohum,1.2,.10))[:,None],f) for i in range(n)]
def v3():
    """dikensi hücreler arası köprüler kopar, kök kat sağlam kalır"""
    lens(34);fon(renk='#5a1024');isik(1.8,1.08);dip(180,8.,s=1.);g=np.random.default_rng(7);H=[];kk=kutu_kure();mb=hucre_mat('hb','#c8486a','#ffd0dc',.5);mo=hucre_mat('ho','#f0927c');mu=hucre_mat('hu','#f4b896','#fff6e8',.42);cm=mat('ck','#7a3cc0','#e2c8ff',.7,.3,ic=.18);ck=mesh('ck',*kure(.62,3),cm)
    ME={k:[mesh('h'+k,v*sh,f,m) for v,f in kk] for k,sh,m in(('b',[1.28,1.2,1.75],mb),('o',[1.72,1.3,1.42],mo),('u',[2.1,1.3,.72],mu))}
    for z,k,ad,kay in((-8.9,'b',2.75,0.),(-5.35,'o',3.75,1.),(-1.95,'o',3.75,0),(1.75,'o',3.75,1.),(5.0,'o',3.75,0.),(7.6,'u',4.5,1.),(9.4,'u',4.5,0.),(11.1,'u',4.5,1.)):
        for x in np.arange(-12.5,12.6,ad):p=np.array([x+kay*ad/2+g.normal(0,.12),g.normal(0,.25),z+g.normal(0,.10)]);i=int(g.integers(0,4));H.append((ob(ME[k][i],p,(0,g.uniform(-.1,.1),0)),ob(ck,p+[.1,-.1,0],sc=.85 if k!='u' else .6),p,z>0,k))
    x=np.linspace(-15,15,120);zar=tup(np.c_[x,0*x-.2,-11.1+.25*np.sin(x*.8)],.34,mat('zar','#ffcf5a','#fff6d0',.8,.25,ic=.45),12)
    C_=np.array([h[2] for h in H]);us=np.array([h[3] for h in H]);pr=[(i,j) for i,j in cKDTree(C_).query_pairs(4.5) if H[i][4]!='u' and H[j][4]!='u'];A,B,ce,no=[],[],[],[]
    for i,j in pr:
        d=C_[j]-C_[i];d/=np.linalg.norm(d);y=np.cross(d,[0,1,0]);rr=[1.28 if H[q][4]=='b' else 1.52 for q in(i,j)]
        for w in np.linspace(-.72,.72,5):A.append(C_[i]+d*rr[0]*.86+y*w+[0,-.75,0]);B.append(C_[j]-d*rr[1]*.86+y*w+[0,-.75,0]);ce.append((us[i],us[j]))
    A,B,ce=np.array(A),np.array(B),np.array(ce);n=len(A);ge=ce[:,0]!=ce[:,1];e=g.random(n);q=np.linspace(0,1,10)[None,:,None];ks=akim_kat(mat('kp','#ffe0a8','#ffffff',.8,.25,ic=.35),1.2,('#5a1000','#ff7a20','#fff0c0'));ko=ob(mesh('kp',*boru(np.zeros((2*n,10,3))+q,.1,6),ks));akim_ac(ko);jb=int(np.argmin(np.where(ge,np.abs(A[:,0]+1.5)+np.abs(A[:,2]),99)));sk=ob(mesh('sk',*sivi_kutu(),mat('sivi','#ffe2a8','#fff8e0',1.,.06,ic=.14,camsi=True,alfa=.24)));SV=Toplu(140,mat('sv','#ffe8b8','#ffffff',1.,.1,ic=.45),2);sp=np.c_[g.uniform(-12,12,140),g.uniform(-1.4,.6,140),g.uniform(-.5,.5,140)];sf=g.random(140)
    def kare(u,t):
        gr=ss(.10,.44,u);ac=ss(.46,.80,u);tt=np.array([1.5*math.sin(t*3.4)*(1-ac)*gr+1.2*ac,0,.55*gr+3.5*ac]);al=-tt*[.35,0,0]*(1-ac)
        for h,c_,p,ü,k in H:d=tt if ü else al*max(0,(p[2]+11)/9);h.location=Vector(p+d);c_.location=Vector(p+d+[.1,-.15,0])
        da=np.where(ce[:,:1],tt,al*np.clip((A[:,2:]+11)/9,0,1));db=np.where(ce[:,1:],tt,al*np.clip((B[:,2:]+11)/9,0,1));a,b=A+da,B+db;kp=np.clip((ss(.40,.62,u)*1.2-e)/.14,0,1)*ge;bo=1-.72*kp[:,None,None];w1=a[:,None]+(b-a)[:,None]*.5*q*bo;w2=b[:,None]+(a-b)[:,None]*.5*q*bo;sa=np.sin(q*5+e[:,None,None]*9)*kp[:,None,None]*.25*q;P=np.r_[w1+sa,w2-sa];R=np.r_[kp,kp][:,None]*-.10*q[...,0]+.125*(1-.35*gr*np.r_[ge,ge][:,None]);upd(ko,boru(P,np.maximum(R,.02),6)[0]);akim_yaz(ko,np.repeat(np.r_[ge,ge]*gr*(1-np.r_[kp,kp])*.62,60))
        zz=(tt[2])*.5;SV.kare(sp*[1,1,0]+np.c_[0*sf,0*sf,zz-.1+sp[:,2]*max(0,tt[2]-1.6)+.12*np.sin(t*2+sf*9)],.12*ac*(.5+sf)+1e-4);sk.location=(0,2.6,-2.2);sk.scale=(1,.8,3.6+tt[2]);sk.hide_render=bool(u<.5)
        kamera(lerp(26,35,ss(.35,.85,u)),lerp(-.22,.20,u),lerp(.06,.0,u),(0,0,lerp(-.2,-.6,ss(.35,.85,u))+zz*.4));anc('kop',(A[jb]+B[jb])/2+tt*.5+[0,-.4,0]);anc('baz',(1.4,-1.4,-8.9))
    return kare
def v4():
    """yarığa alttan berrak sıvı dolar"""
    lens(34);fon();isik(1.8,1.);b=Blok(kil=False);K_=Kabarcik(b,sev=SEV,renk='#ffe9bc');g=np.random.default_rng(9);dm=mesh('dk',*kure(.15,2),mat('dk','#ffe6a0','#ffffff',1.,.12,ic=.5));DM=[(ob(dm),g.uniform(-5.6,5.6),g.random(),g.uniform(.6,1.4)) for _ in range(120)]
    def kare(u,t):
        h=ss(.02,.66,u);K_.kur(.35+3.9*h+.10*math.sin(t*5)*math.exp(-abs(u-.68)*14),t)
        for o,x,f,s in DM:q=(f+t*.42)%1;o.location=(x*(1.15-.15*q),-.7,lerp(-5.6,float(K_.zs(np.array([x]))[0])+.3,q));o.scale=(s*math.sin(q*math.pi)*(1-ss(.70,.9,u))+1e-4,)*3
        kamera(lerp(31,34,ss(0,.6,u)),lerp(.24,-.22,u),lerp(.08,.24,u),(0,1,lerp(-1.6,.4,h)));anc('kab',(1.2,-.4,1.0+2.0*h))
    return kare
def v5():
    """ter kanaldan çıkar, ince ıslak film yapar; ayakkabı deriye yapışıp çeker"""
    lens(34);fon();isik(1.9,1.);b=Blok(kil=False,damar=False);T=Taban();g=np.random.default_rng(4);KX=(-6.,-.2,5.8);F=Film('#a8dcff',.26,nx=220,ny=60);F.o.data.materials[0].node_tree.nodes['P'].inputs['Roughness'].default_value=.04;YL=[]
    for x0 in KX:
        z=np.linspace(.02,-7.2,70);y1=np.c_[x0+.36*np.sin(z*2.6),-.85+.2*np.cos(z*2.6),z];a=np.linspace(0,5.2*math.pi,130);yu=np.c_[x0+1.1*np.sin(a)*(.7+.3*np.sin(a*.37)),-1.-.42*np.cos(a*1.3),-8.2-.75*np.cos(a)-.12*a+.6];w=np.linspace(0,1,14)[1:-1,None];YL.append(np.r_[y1,y1[-1]*(1-w)+yu[0]*w,yu])
    md=mat('kan','#7fc4e8','#f0fbff',.9,.16,ic=.14,camsi=True,alfa=.24);KO=[tek(e,.40,'kan',md,16) for e in YL];K0=[np.array([v.co[:] for v in o.data.vertices]) for o in KO];sm=mat('ter','#cfeeff','#ffffff',1.1,.03,ic=.16,camsi=True,alfa=.34);sm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;AK=Toplu(150,mat('ta','#bfe8ff','#ffffff',.9,.1,ic=.7),2);ai=np.arange(150)%3;af=g.random(150)
    yer=np.r_[[(x,.0) for x in KX],g.uniform([-11,2.5],[11,20],(26,2))];gz=np.r_[[.0,.05,.10],g.uniform(.02,.26,26)];kv,kf=kure(1,4);dv=kv*[1,1,.72];dv[:,2]=np.maximum(dv[:,2],-.12);dm=mesh('td',dv,kf,sm);DR=[ob(dm) for _ in yer]
    def kare(u,t):
        g1=ss(.46,.58,u);s=-3.0*math.sin((t-.46*N/30)*3.4)*g1*(u>.46);M=topla(makas(s*.95,1.,0,7.5),ezme(.26*g1,R=8,der=1.5,lam=7,yan=.1));b.kur(M);T.yer(s*1.0,lerp(17,-.2,g1),0);[upd(o,M(k)) for o,k in zip(KO,K0)]
        kf_=ss(.26,.46,u);F.kur(lambda x,y:kf_*(.16+.05*np.sin(x*1.3+t*2)));F.o.hide_render=bool(kf_<.02 or g1>.35)
        for o,(x,y),d in zip(DR,yer,gz):k=ss(d,d+.24,u)*(1-ss(.34,.48,u)*.75);o.location=(x,y,.02);o.scale=(1.15*k*(1.25-.25*k)+1e-3,)*3;o.hide_render=bool(k<.01 or g1>.6)
        q=(af+t*.45)%1;P=np.array([YL[i][int((1-w)*(len(YL[i])-1))] for i,w in zip(ai,q)])+[0,-.35,0];AK.kare(M(P),.15*np.minimum(1,q*8)*(1-ss(.6,.8,u))+1e-4)
        z=ss(.40,.60,u);kamera(lerp(36,42,z),lerp(.24,-.20,u),lerp(.34,.10,z),(0,1,lerp(-3.2,-1.6,z)));anc('ter',(KX[1],-.6,.8))
    return kare
def v9():
    """kabarcık tabanında kök hücreler bölünür, yeni katlar dizilir"""
    lens(34);fon(renk='#5a1024');isik(1.8,1.08);dip(180,8.,s=1.);g=np.random.default_rng(5);kk=kutu_kure(tohum=4);mb=hucre_mat('hb','#c8486a','#ffd0dc',.5);mo=hucre_mat('ho','#f0927c');mu=hucre_mat('hu','#f6c8a4','#fff8ec',.6);ck=mesh('ck',*kure(.60,3),mat('ck','#7a3cc0','#e2c8ff',.7,.3,ic=.2));ME={k:[mesh('h'+k,v*sh,f,m) for v,f in kk] for k,sh,m in(('b',[1.3,1.2,1.7],mb),('o',[1.75,1.3,1.35],mo),('u',[2.15,1.3,.55],mu))}
    x=np.linspace(-15,15,120);tup(np.c_[x,0*x-.2,-9.4+.25*np.sin(x*.8)],.34,mat('zar','#ffcf5a','#fff6d0',.8,.25,ic=.45),12);BZ=[]
    for x0 in np.arange(-12.4,12.5,2.75):p=np.array([x0,g.normal(0,.2),-7.2]);BZ.append((ob(ME['b'][int(g.integers(0,4))],p),ob(ck,p),p,g.random()))
    YN=[]   # yeni hücreler: (nesne, çekirdek, çıkış, varış, zaman, tür)
    for z,k,ad,kay,t0,t1 in((-3.9,'o',3.75,1.,.04,.30),(-.9,'o',3.75,0.,.26,.50),(1.5,'u',4.4,1.,.52,.70),(2.75,'u',4.4,0.,.62,.80),(4.0,'u',4.4,1.,.72,.90)):
        for x0 in np.arange(-12.5,12.6,ad):p=np.array([x0+kay*ad/2,g.normal(0,.2),z+g.normal(0,.08)]);i=int(np.argmin([abs(b[2][0]-p[0]) for b in BZ]));YN.append((ob(ME[k][int(g.integers(0,4))]),ob(ck),BZ[i][2],p,g.uniform(t0,t1),k))
    cv,cf=izgara_yuzey(-16,16,-1.5,1.8);cat=ob(mesh('cat',cv,cf,et('cat','#e8c49a','#c99a6c','#fff2d8',.5,.5,ic=.07,lek=.9,tb=.5,to=2.6,coat=.3)));sv=ob(mesh('sv',*sivi_kutu(),mat('sivi','#ffe2a8','#fff8e0',1.,.06,ic=.12,camsi=True,alfa=.22)))
    def kare(u,t):
        for o,c_,p,f in BZ:q=(f+t*.55)%1;k=math.sin(q*math.pi)**2;o.scale=(1-.06*k,1,1+.16*k);c_.location=Vector(p+[0,-.2,.35*k]);c_.scale=(1+.25*k,)*3
        for o,c_,a,b,t0,k in YN:
            q=ss(t0,t0+.16,u);p=a*(1-q)+b*q+[0,-.35*math.sin(q*math.pi),0];o.location=Vector(p);bu=min(1,q*3);o.scale=(max(1e-3,bu*(.62+.38*q)),)*3;c_.location=Vector(p+[.05,-.2,0]);c_.scale=(max(1e-3,bu*(.55 if k=='u' else .9)),)*3;o.hide_render=c_.hide_render=bool(q<.004)
        h=lerp(9.2,6.3,ss(.2,.9,u));w=cv.copy();w[:,2]+=h+.25*np.sin(cv[:,0]*.5+t);upd(cat,w);sz=lerp(-5.2,4.4,ss(.05,.9,u));sv.location=(0,0,sz);sv.scale=(1,1,max(.01,h-sz))
        kamera(lerp(29,37,ss(.2,.8,u)),lerp(.22,-.20,u),lerp(.04,.10,u),(0,0,lerp(-3.4,-1.2,ss(.2,.8,u))));anc('bol',(-1.4,-1.4,-7.2));anc('kat',(1.5,-1.5,2.9))
    return kare
def izgara_yuzey(x0,x1,y0,y1,nx=120,ns=26):
    """kalın çatı şeridi: x boyunca uzanan yassı kapalı kesit"""
    a=np.linspace(0,2*math.pi,ns,endpoint=False);x=np.linspace(x0,x1,nx);v=np.array([(q,(y0+y1)/2+(y1-y0)/2*np.sign(math.cos(b))*abs(math.cos(b))**.5,.62*math.sin(b)) for q in x for b in a]);v[:,2]+=gur(v,.7,.22);return v,izgara(nx,ns,True)
def sivi_kutu():
    v=np.array([(x,y,z) for x in(-16,16) for y in(-1.2,1.6) for z in(0,1)],float);return v,np.array([(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
def mikrop(n,renk='#7ed64a',tohum=5):
    g=np.random.default_rng(tohum);v,f=kure(1,3);m=mat('mk',renk,'#f0ffd8',.9,.25,ic=.2,tane=.3,tolc=2.);R=[]
    for k in range(3):
        w=v*[.34,.34,.34]
        if k:w=v*[.27,.27,.27];w[:,0]+=np.sign(v[:,0])*.42*k*np.minimum(1,np.abs(v[:,0])*4)
        R.append(mesh('mk',w*(1+gur(v+k*5,2.2,.12))[:,None],f,m))
    return [(ob(R[int(g.integers(0,3))]),g) for _ in range(n)]
def v6():
    """mikroplar örtüde kalır; yumuşak pansuman iner"""
    lens(34);fon(renk='#3a1020');isik(2.1,1.05);b=Blok(kil=False);K_=Kabarcik(b,sev=SEV,renk='#ffe9bc');H=3.3;g=np.random.default_rng(6);M=mikrop(46);MP=[(g.uniform(-9,9),g.uniform(-.2,9),g.uniform(.02,.34),g.uniform(-2.5,2.5,3)) for _ in M]
    cat=lambda x,y:H*K_.yuk(x,np.maximum(y,0))
    n=130;a=np.linspace(0,2*math.pi,40,endpoint=False)
    X,Y=np.meshgrid(np.linspace(-1,1,n),np.linspace(-1,1,90),indexing='ij');r=np.power(np.abs(X)**5+np.abs(Y)**5,1/5);kn=np.clip(1-r**7,0,1)**.5;PX,PY=X*11.2,8.2+Y*9.4;v0=np.zeros((n*90,3));f1=izgara(n,90);dk=.16*np.sin(PX*5.)*np.sin(PY*5.)+.05*gur(np.c_[PX.ravel(),PY.ravel(),0*PX.ravel()],1.2).reshape(PX.shape)
    PD=ob(mesh('pan',np.r_[v0,v0],np.r_[f1,f1[:,::-1]+n*90],et('pan','#fbf8f0','#e6e0d2','#ffffff',.5,.75,ic=.08,lek=1.2,tb=.5,to=4.,coat=0.)))
    def kare(u,t):
        K_.kur(H+.06*math.sin(t*3),t);k=ss(.48,.66,u);inz=lerp(17,.12,k)
        for (o,_),(x,y,d,s) in zip(M,MP):
            q=(u-d)/.10;zc=float(cat(np.array([x]),np.array([y]))[0])+.35;z=zc+11*max(0,1-q)**1.6+(1.1*abs(math.sin((q-1)*2.4))*math.exp(-(q-1)*.9) if q>1 else 0);x2=x+(.5*math.sin(t*1.5+s[0]) if q>1 else 0);ka=ss(.46,.56,u);o.location=(x2*(1+.9*ka),y-3*ka,z+7*ka);o.rotation_euler=(s[0]+t*.6,s[1]+t*.5,s[2]);o.scale=(1.15*(1-ka)+1e-3,)*3;o.hide_render=bool(q<0 or ka>.98)
        zt=cat(PX,PY);z=zt*(.35+.65*k)+inz;ust=np.stack([PX,PY,z+1.35*kn+dk*kn*.5],-1);alt=np.stack([PX,PY,z],-1);upd(PD,np.r_[ust.reshape(-1,3),alt.reshape(-1,3)]);PD.hide_render=bool(k<.01)
        kamera(lerp(33,41,ss(.3,.7,u)),lerp(-.24,.22,u),lerp(.20,.30,u),(0,2,lerp(1.4,1.8,u)));anc('mik',(1.6,0,H+.9));anc('pan',(1.5,1.,H+1.6))
    return kare
def v7():
    """irin ve kızarıklık; sonra topuktaki sessiz yara (şeker hastalığı)"""
    lens(34);fon();isik(2.0,1.);n0=set(bpy.data.objects);b=Blok(kil=False);K_=Kabarcik(b,sev=SEV,renk='#c9c23a');K_.s.data.materials[0].node_tree.nodes['CAM'].inputs[4].default_value=.72 if 'CAM' in K_.s.data.materials[0].node_tree.nodes else .5;K_.kur(3.2,0);g=np.random.default_rng(8);IR=Toplu(420,mat('ir','#e6e07a','#fffde0',.8,.3,ic=.25),2);ix=g.uniform(-.88,.88,420)*K_.R;ih=K_.yuk(ix,0*ix)*3.2;iz_=g.random(420);ir=g.uniform(.12,.26,420);kz=C('#b51214')
    for p in(b.ust,b.ep,b.kol):p.r0=(np.exp(-((np.hypot(p.v[:,0],np.maximum(p.v[:,1]-3,0)*.9)-7.6)/4.6)**2)*np.exp(p.v[:,2]/5.))[:,None];p.i0=(np.hypot(p.v[:,0],np.maximum(p.v[:,1]-2.2,0))<6.4)[:,None]*np.exp(p.v[:,2]/.6)[:,None]*.45
    SA=[x for x in bpy.data.objects if x not in n0 and x.type=='MESH'];n1=set(bpy.data.objects);Y=Ayak(kas=False,bag=False,ten=.6,alfa=.2);[bpy.data.objects.remove(x) for x in(*Y.bac,*Y.F.children)];Y.kare(0,0);yr=np.array([-6.2,-2.,-5.6]);v=Y.v;j=int(np.argmin(np.linalg.norm(v-yr,axis=1)));yr=v[j].copy();HL=[ob(mesh('hl',*boru([np.array([[math.cos(q),0,math.sin(q)] for q in np.linspace(0,2*math.pi,60)])],.05,8),parla_mat('#ff7a4a',2.4))) for _ in range(3)];SB=[x for x in bpy.data.objects if x not in n1 and x.type=='MESH']
    def boya(v,c,op):
        d=np.linalg.norm(v-yr,axis=1)+.25*np.sin(v[:,0]*4)*np.sin(v[:,2]*3.4);k=np.exp(-(d/1.9)**4)[:,None];k2=np.exp(-(d/.95)**6)[:,None];c=C('#d99a80')*(1-k)+C('#c8302a')*k;return c*(1-k2)+C('#6a0f18')*k2,np.maximum(op,.93)
    Y.kare(0,0,op=.93,boya=boya)
    def kare(u,t):
        ik=u>=.52
        for o in SA:o.hide_render=ik
        for o in SB:o.hide_render=not ik
        if not ik:
            w=u/.52;K_.kur(3.2+.10*math.sin(t*6),t);k=ss(.02,.8,w)*(.92+.08*math.sin(t*6))
            for p in(b.ust,b.ep,b.kol):q=np.clip(p.r0*k*1.7,0,.96);i=p.i0*ss(0,.4,w)*(0 if p is b.kol else 1);p.renk((p.col*(1-q)+kz*q)*(1-i)+C('#b8b040')*i)
            IR.kare(np.c_[ix+.12*np.sin(t+iz_*9),-.45-.25*np.sin(iz_*30),K_.zs(ix)+.2+ih*(.06+.80*iz_)],ir*np.minimum(1,ih)*ss(0,.12,w-.0+.12)+1e-4);kamera(lerp(42,36,w),lerp(-.22,.16,w),lerp(.36,.30,w),(0,1.5,lerp(-.6,-.2,w)));anc('irin',(1.3,-.8,1.5))
        else:
            w=(u-.52)/.48
            for i,o in enumerate(HL):q=(t*.45+i/3)%1;o.location=Vector(yr+[0,-.5,0]);o.scale=(1.6+3.4*q,)*3;o.rotation_euler=(0,0,-.25);o.hide_render=bool(q>.9 or q<.03)
            kamera(lerp(58,38,ss(0,.8,w)),lerp(.30,-.35,w),lerp(.02,-.06,w),(lerp(2.5,-2.6,ss(0,.8,w)),-1,lerp(-1.5,-3.6,w)))
    return kare
TAB=(46,.42,-.04,(10.5,-3,-77))
def ter_ayak(G):
    """beyinden ayağa emir + ayak tabanında ter damlaları"""
    p=np.asarray(G.sinyal_yolu('ayak'))[::-1];p=p[np.linspace(0,len(p)-1,160).astype(int)];A_=Akis([p],'#7fe8ff',70,.62,.55,2.6,5);bl=ob(mesh('sb',*kure(1.9,3),parla_mat('#5ad8ff',4.)));v=G.vb;i=np.where((v[:,2]<-79)&(v[:,0]>5)&(v[:,1]<2))[0];g=np.random.default_rng(3);i=g.choice(i,130);P=v[i];D=Toplu(130,mat('ter','#cfeeff','#ffffff',1.1,.05,ic=.5),3);f=g.random(130)
    def kare(u,t,G):
        q=np.clip((u-.18)/.44,0,1);A_.kare(t,1. if u>.18 else 0.,.75,bas=q,olc=lerp(1.,.6,ss(.5,.75,u)));bl.location=Vector(p[int(q*159)]);bl.scale=(1. if 0<q<1 else 1e-3,)*3;w=(f+t*.22)%1;D.kare(P+np.c_[0*w,-.2+0*w,-1.6*np.maximum(0,w-.6)],.25*np.sin(w*math.pi)**.6*(.6+.6*f)*ss(.60,.76,u)+1e-4)
    return kare
def v11():
    """hipotalamus -> ter bezleri (ayak tabanı)"""
    h=(30,-.42,.06,(0,-1,82));return govde_sahne([(0,(50,-.5,.08,(0,0,83))),(.14,h),(.26,h),(.44,(176,-.10,.03,(3,0,20))),(.66,TAB),(1,(38,.30,-.04,(11,-3,-79)))],parla={'hipotalamus':[(0,.2),(.12,1.2),(.4,.6)],'beyin':[(0,.2),(.2,.0)]},ek=ter_ayak)
def v12():
    """kalp hızlanır, deri damarları açılır; acı sinyali ayaktan beyne"""
    return govde_sahne([(0,'gogus'),(.12,'kalp'),(.28,'kalp'),(.46,(205,-.16,.03,(0,0,12))),(.58,(150,.12,.03,(8,0,-50))),(.84,'beyin'),(1,(44,-.42,.10,(0,0,83)))],yara='ayak',yarak=[(0,0),(.44,0),(.52,1),(1,1)],sinyal=[('ayak',.54,.80)],parla={'kalp':[(.04,0),(.14,.8),(.4,.3)],'beyin':[(.76,0),(.84,1),(1,.7)],'omurilik':[(.6,0),(.72,.8),(1,.3)]},nabiz=(1.1,2.3,.04,.22),nefes=(.25,.42,.05,.3),damar={'ten_damar':[(.24,1.),(.42,1.75)],'atar':[(.1,1.),(.34,1.18)]},ten=[(.24,0,'#ff6a4a'),(.42,.35,'#ff6a4a'),(1,.2,'#ff6a4a')])
def v13():
    """su kaybı -> hipofiz (su tutma hormonu) -> böbrek"""
    return govde_sahne([(0,(150,-.16,.04,(0,0,50))),(.20,(32,-.40,.04,(0,-1,81))),(.40,(32,-.34,.04,(0,-1,81))),(.62,'bobrek'),(1,(50,.32,.05,(0,3,33)))],akis=[('hipofiz','bobrek','#7fe0ff',.26,.58,90),('hipofiz','bobrek2','#7fe0ff',.26,.58,90)],parla={'hipotalamus':[(.10,0),(.22,1.2),(.5,.4)],'bobrek':[(.54,0),(.64,.9),(1,.6)]},damar={'atar':[(0,1.),(.2,.9)]})
exec(RUN)
