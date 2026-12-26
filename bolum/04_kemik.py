import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
from skimage.measure import marching_cubes
RD,RI,HB=5.,3.0,30.     # dış, iç yarıçap, yarı boy (mm)
def kirik(x,y):return .55*x+1.1*np.sin(x*1.9+.4)+.6*np.sin(x*4.3+y*1.7)+.5*np.sin(y*2.3)
KEM=lambda ic=.09,**k:et('kemik','#f6e6c8','#e2ba90','#fff8e8',.45,.36,ic=ic,lek=.35,dol=.5,dkal=.018,tb=.28,to=1.5,coat=.5,**k)
class Kemik:
    """önden kesilmiş uzun kemik; iki parça; ayar(aralık,kayma)"""
    def __init__(o,na=90,nz=120,tek=False):
        a=np.linspace(-.02*math.pi,1.02*math.pi,na);o.p=[];mk=KEM();mi=et('ici','#eab98c','#c98a62','#ffe0c4',.35,.45,ic=.06,lek=.5,tb=.35,to=2.);w=np.linspace(0,1,nz)**1.5
        ii=et('ilik','#b8343c','#8e1c28','#ffb0a0',.5,.3,ic=.09,lek=.4,tb=.5,to=1.2,coat=1)
        for s in(1,-1):
            def yuz(X,Y,m,ters=False,W_=w):
                z0=kirik(X,Y);Z=z0[None]*(1-W_[:,None])+s*HB*W_[:,None];v=np.stack([np.repeat(X[None],len(W_),0),np.repeat(Y[None],len(W_),0),Z],-1).reshape(-1,3);f=izgara(len(W_),len(X));q=ob(mesh('kem',v,f if (s>0)^ters else f[:,::-1].copy(),m));o.p.append((q,v,s))
            yuz(RD*np.cos(a)*(1+.02*np.sin(a*5)),RD*np.sin(a),mk);yuz(RI*np.cos(a),RI*np.sin(a),mi,True)
            for k in(1,-1):x=k*np.linspace(RI,RD,16);yuz(x,0*x-.12,mk)
            r=np.linspace(-RI,RI,40);yuz(r,.55+.25*np.sin(r*3),ii)
            # kırık yüzeyi
            R_,A_=np.meshgrid(np.linspace(RI,RD,10),a,indexing='ij');v=np.c_[(R_*np.cos(A_)).ravel(),(R_*np.sin(A_)).ravel(),0*R_.ravel()];v[:,2]=kirik(v[:,0],v[:,1]);o.p.append((ob(mesh('kem',v,izgara(10,na),mk)),v,s))
        # ilikteki damar
        z=np.linspace(-HB,HB,160);o.dm=[]
        for s in(1,-1):
            zz=np.linspace(-.1 if tek else .6,HB,80)*s;p=np.c_[.7*np.sin(zz*.35),0*zz+.05,zz+kirik(np.zeros(1),np.zeros(1))[0]];o.dm.append((tup(p,.38,AT(),12),s));p2=p*[1,1,1]+[1.1,.1,0];o.dm.append((tup(p2,.42,TO(),12),s))
    def ayar(o,ara=0,kay=0,egim=0):
        for q,v,s in o.p:q.location=(s*kay,0,s*ara);q.rotation_euler=(0,s*egim,0)
        for q,s in o.dm:q.location=(s*kay,0,s*ara);q.rotation_euler=(0,s*egim,0)
def zem(n=210,mx=24):
    """çevre kas lifleri (arkada)"""
    g=np.random.default_rng(12);q=np.linspace(-1,1,20);x=g.uniform(7.5,mx,n)*g.choice([-1,1],n);P=np.stack([x[:,None]+1.2*np.sin(q*2.2+x[:,None]*.2),g.uniform(.5 if mx<20 else 3,3 if mx<20 else 14,n)[:,None]+0*q,q*40+g.uniform(-4,4,n)[:,None]],-1);v,f=tupler(P,g.uniform(.7,1.4,n),9);ob(mesh('ks',v,f,et('ks','#a8323a','#7a1a26','#ff9a88',.4,.32,ic=.045,lek=.5,tb=.25,to=1.2)))
def kur0(mx=24,tek=False):lens(34);fon();isik(1.7,1.);zem(210 if mx>20 else 90,mx);return Kemik(tek=tek)
def prf(z):return (.5+.5*math.cos(min(1,abs(z)*1.02)*math.pi))**.8
class Kallus:
    """kırık çevresinde şişkinlik: tek mesh, renk + kalınlık ayarlı (önden kesik)"""
    def __init__(o,alfa=1.):
        o.nz,o.na=90,110;o.z=np.linspace(-1,1,o.nz);o.a=np.linspace(-.02*math.pi,1.02*math.pi,o.na);g=np.random.default_rng(2);o.g=gur(np.c_[np.outer(np.ones(o.nz),np.cos(o.a)).ravel()*3,np.outer(np.ones(o.nz),np.sin(o.a)).ravel()*3,np.repeat(o.z*7,o.na)],.55).reshape(o.nz,o.na);m=vet('#ffffff',.5,.28,.08,.22,1.1,.9);o.d=ob(mesh('kal',np.zeros((o.nz*o.na,3)),izgara(o.nz,o.na)[:,::-1].copy(),m,col=np.ones((o.nz*o.na,3))))
        o.nx=90;o.k=ob(mesh('kalk',np.zeros((o.nz*o.nx,3)),izgara(o.nz,o.nx),m,col=np.ones((o.nz*o.nx,3))));o.gk=gur(np.c_[np.tile(np.linspace(-6,6,o.nx),o.nz),0*np.zeros(o.nz*o.nx),np.repeat(o.z*8,o.nx)],.9)
    def ayar(o,sis,boy,renk,koyu=None,ic=1.,es=.62):
        """sis: kemik dışına taşma, boy: yarı yükseklik, ic: iç dolgu"""
        pr=.5+.5*np.cos(np.clip(np.abs(o.z)*1.02,0,1)*math.pi);pr=pr**.8;r=RD-.25+(sis+.25)*pr[:,None]*(1+.35*o.g);v=np.stack([r*np.cos(o.a),r*np.sin(o.a),np.repeat((o.z*boy)[:,None],o.na,1)],-1);upd(o.d,v.reshape(-1,3))
        x=np.linspace(-1,1,o.nx);v=np.stack([r[:,-1][:,None]*-0+x[None]*(RD-.25+(sis+.25)*pr)[:,None],np.repeat((-.22-.35*pr)[:,None],o.nx,1)+(.25*o.gk).reshape(o.nz,o.nx)*pr[:,None],np.repeat((o.z*boy)[:,None],o.nx,1)],-1).reshape(-1,3)
        gec=np.clip((np.abs(np.repeat(o.z,o.nx)+.05*np.sin(v[:,0]*2.2))-es)/.10,0,1);ick=np.abs(v[:,0])<RI;v[:,1]+=np.where(ick,(1-ic)*1.6+gec*1.6,np.where(np.abs(v[:,0])<RD,gec*.8,0));upd(o.k,v);koyu=renk*.62 if koyu is None else koyu
        c=renk*(1-np.clip(.5+o.gk*1.3,0,1)[:,None]*.5)+koyu*np.clip(.5+o.gk*1.3,0,1)[:,None]*.5;updc_(o.k,c);w=np.clip(.5+o.g.ravel()*1.3,0,1)[:,None]*.5;updc_(o.d,renk*(1-w)+koyu*w)
def updc_(o,c):o.data.color_attributes['Col'].data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel());o.data.update()
PIH,KIK,SERT=C('#a3182a'),C('#a9c4dc'),C('#f2dcb4')
def v1():
    """kırılır, sonra hızlandırılmış iyileşme"""
    b=kur0();k=Kallus()
    def kare(u,t):
        q=ss(.10,.125,u);kap=ss(.40,.56,u);b.ayar(1.5*q*(1-kap)+.12*math.sin(u*400)*math.exp(-max(0,u-.11)*40)*(u>.11),.9*q*(1-kap),.10*q*(1-kap));s=ss(.50,.70,u)*(1-ss(.78,.98,u));r=KIK*(1-ss(.58,.74,u))+SERT*ss(.58,.74,u);k.ayar(-.5+2.6*s,7.5,r);k.d.hide_render=k.k.hide_render=bool(s<.02)
        kamera(lerp(62,54,u),lerp(-.40,.30,u),.12,(0,0,0));anc('kir',(4.8,-.3,0))
    return kare
def v2():
    """damarlar kopar, kan dolar, pıhtı"""
    b=kur0();g=np.random.default_rng(5);me=ALY(.55);R_=[]
    for i in range(520):
        a=g.uniform(-math.pi,0) if i%3 else g.uniform(0,math.pi);r=g.random()**.5*6.6;R_.append((ob(me),np.array([g.normal(.4,.5),-.3,g.choice([-1,1])*3.2]),np.array([r*math.cos(a),-.35-1.6*g.random()*abs(math.sin(a)),kirik(np.array([r*math.cos(a)]),0)[0]+g.uniform(-1.9,1.9)*(1.25-r/9)]),g.random(),g.uniform(0,6.28,3)))
    n=170;p=np.stack([np.stack([g.uniform(-6.5,6.5,n),-.6-g.random(n)*1.4,g.uniform(-3.4,3.4,n)],1),np.stack([g.uniform(-6.5,6.5,n),-.6-g.random(n)*1.4,g.uniform(-3.4,3.4,n)],1)],1);w=np.linspace(0,1,12)[None,:,None];P=p[:,:1]*(1-w)+p[:,1:]*w+.4*np.sin(w*7+g.uniform(0,6,(n,1,3)));v,f=tupler(P,.075,5);nv=len(v)//n;fb=ob(mesh('fib',v,f,mat('fib','#ffe9b0','#ffffff',.7,.3,ic=.22)));mer=P.mean(1).repeat(nv,0);ge=np.repeat(g.random(n),nv)
    def kare(u,t):
        q=ss(.04,.08,u);b.ayar(1.5*q,.7*q,.06*q)
        for o,a,c_,f_,r in R_:
            k=ss(.08+f_*.42,.24+f_*.42,u);o.location=Vector(a*(1-k)+c_*k+[0,-1.6*math.sin(k*math.pi),0]);o.rotation_euler=r+(1-k)*4+t*.1*(1-ss(.6,.8,u));o.scale=(min(1,k*6)+1e-3,)*3
        s=np.clip((ss(.52,.86,u)*1.4-ge)/.4,0,1)[:,None];upd(fb,mer+(v-mer)*s);kamera(lerp(46,36,ss(0,.7,u)),lerp(.26,-.20,u),.12,(0,0,0));anc('dmr',(.5,-.2,8));anc('pih',(3.2,-2.0,-.6))
    return kare
def v3():
    """makrofaj temizler, yeni damarlar uzanır"""
    b=kur0();b.ayar(1.5,.35,.03);k=Kallus();k.ayar(.7,4.6,PIH,C('#6e0c1c'));g=np.random.default_rng(9)
    sg=[]
    def uz(p,yon,g0,r,der):
        for i in range(7):
            yon=yon+g.normal(0,.32,3);yon[1]*=.4;yon/=np.linalg.norm(yon);q=p+yon*.95;q[1]=min(q[1],-.75);q[1]=max(q[1],-2.2);sg.append((p,q,g0,r));p=q;g0+=.95;r*=.94
            if der and g.random()<.45:uz(p,yon+g.normal(0,.9,3),g0,r*.75,der-1)
    for s in(1,-1):
        for x in(-6.2,-3.6,.8,3.4,6.2):uz(np.array([x,-1.0,s*(8.5 if abs(x)>5 else 6.2)]),np.array([-x*.05,0,-s*1.]),0.,.27,2)
    _,ay,G_,_=dallar(sg,et('yd','#f03a40','#c81a2c','#ffc0b0',.7,.24,ic=.18,lek=.4,tb=.1),8,.05);kv,kf=kure(1,4);mm=mat('mk','#b79ae6','#f2e8ff',.8,.3,ic=.10,camsi=True,alfa=.60,tane=.3,tolc=1.6);MK=[(ob(mesh('mk',kv*(1+gur(kv+i*5,1.5,.22))[:,None],kf,mm)),p,g.uniform(0,6.28,3)) for i,p in enumerate(((-3.6,-2.1,2.4),(2.4,-2.2,-2.2),(4.4,-1.9,2.7),(-1.2,-2.4,-3.1)))];cn=mesh('cn',*kure(.5,3),mat('cn','#5a38b0','#c8b0ff',.6,.35,ic=.15));CN=[ob(cn) for _ in MK]
    kr=mesh('kr',*kure(.28,1),mat('kr','#fff0d0','#ffffff',.5,.4,ic=.15),smooth=False);KR=[(ob(kr),np.array([g.uniform(-5.5,5.5),-1.3-g.random(),g.uniform(-4,4)]),g.random()) for _ in range(80)]
    def kare(u,t):
        ay(np.clip((lerp(-.5,15,ss(.30,.98,u))-G_)/1.,0,1))
        for i,((o,p,r),c_) in enumerate(zip(MK,CN)):q=np.array(p)+[1.7*math.sin(t*.7+i*2),0,1.2*math.cos(t*.6+i)];o.location=c_.location=Vector(q);o.rotation_euler=r+t*.3;s=1.25*(1+.06*math.sin(t*3+i));o.scale=(s*1.1,s*.9,s);
        for o,p,f_ in KR:s=1-ss(f_*.6,f_*.6+.12,u);o.location=Vector(p);o.scale=(s+1e-3,)*3
        kamera(lerp(32,40,u),lerp(-.24,.20,u),.10,(0,0,0));anc('mk',MK[2][0].location);anc('dam',(1.0,-1.4,4.4))
    return kare
def kalk(renk,mx=24,tek=False):
    b=kur0(mx,tek);return b,Kallus()
def v4():
    """kıkırdak köprü"""
    b,k=kalk(KIK);g=np.random.default_rng(3);kv,kf=kure(1,3);mh=mat('kon','#dcecff','#ffffff',.9,.25,ic=.14,camsi=True,alfa=.35);mn=mat('kc','#4c6fb0','#c8dcff',.6,.35,ic=.16);me,mc=mesh('kon',kv,kf,mh),mesh('kc',kv,kf,mn);HC=[]
    for p in sec(120,((-7.3,7.3),(-1.35,-.75),(-6,6)),1.05,lambda p:abs(p[0])<4.3+2.6*prf(p[2]/8)):HC.append((ob(me),ob(mc),p,g.random(),g.uniform(.42,.62)))
    def kare(u,t):
        s=ss(.02,.50,u);b.ayar(1.5*(1-.25*s),.35*(1-s),.03*(1-s));r=PIH*(1-ss(.0,.40,u))+KIK*ss(.0,.40,u);k.ayar(lerp(.7,2.5,s),lerp(4.6,8.,s),r,r*.72)
        for a,c_,p,f_,q in HC:z=ss(.15+f_*.4,.27+f_*.4,u);a.location=c_.location=(p[0],p[1]-.05,p[2]);a.scale=(q*z+1e-3,)*3;c_.scale=(q*.42*z+1e-3,)*3
        kamera(lerp(38,44,u),lerp(.24,-.22,u),.12,(0,0,0));anc('kop',(6.2,-.8,1.2))
    return kare
def v5():
    """mineral yağar, sertleşir"""
    b,k=kalk(KIK);b.ayar(1.1,0,0);g=np.random.default_rng(7);a=np.arange(6)*math.pi/3;v=np.r_[np.c_[.17*np.cos(a),.17*np.sin(a),0*a-.12],np.c_[.17*np.cos(a),.17*np.sin(a),0*a+.12]];km=mesh('kri',v,[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)],mat('kri','#fff4d6','#ffffff',.9,.12,ic=.30),smooth=False);KR=[]
    for i in range(420):x=g.uniform(-7,7);z=g.uniform(-7,7);KR.append((ob(km),np.array([x,-.85-.3*g.random(),z]),g.random(),g.uniform(0,6.28,3)))
    kv,kf=kure(1,4);om=mat('ost','#e98aa8','#ffe0ea',.8,.3,ic=.10,tane=.3,tolc=1.6);OS=[]
    for i,(x,z) in enumerate(((-7.6,3.6),(-7.9,-1.5),(7.9,1.6),(7.3,-4.2),(-3.4,6.4),(3.6,5.6),(-4.2,-6.2),(2.6,-6.3),(0,1.2))):OS.append((ob(mesh('ost',kv*(1+gur(kv+i*3,1.4,.18))[:,None]*[.95,.75,.8],kf,om)),x,z,i))
    def kare(u,t):
        s=ss(.12,.88,u);r=KIK*(1-s)+SERT*s;k.ayar(2.5+.05*math.sin(t*2),8.,r,r*lerp(.72,.80,s))
        for o,p,f_,rr in KR:
            q=ss(f_*.72,f_*.72+.10,u);o.location=Vector(p+np.array([0,-5*(1-q),4*(1-q)]));o.rotation_euler=rr+(1-q)*5;o.scale=(min(1,q*4)*(1-.75*ss(.75,1,u))+1e-3,)*3
        for o,x,z,i in OS:o.location=(x+.5*math.sin(t*.6+i),-1.7,z+.6*math.cos(t*.5+i*2));o.rotation_euler=(.2*math.sin(t+i),0,t*.2)
        kamera(lerp(44,37,u),lerp(-.22,.22,u),.12,(0,0,0));anc('ost',OS[2][0].location);anc('min',(1.5,-1.2,-2.0))
    return kare
def v6():
    """kemik yiyen hücre fazlayı kazır"""
    b,k=kalk(SERT,24,True);b.ayar(0,0,0);kv,kf=kure(1,5);g=np.random.default_rng(4);om=mat('okl','#8f6fd8','#e4d6ff',.75,.28,ic=.09,camsi=True,alfa=.72,tane=.4,tolc=1.4);cn=mesh('cn',*kure(.38,3),mat('cn','#3d2390','#b8a0ff',.6,.35,ic=.12));OK=[]
    for s,z0 in((1,6.5),(-1,-6.5)):
        o=ob(mesh('okl',kv*(1+gur(kv+s*4,1.6,.16))[:,None]*[1.5,1.5,2.3],kf,om));C_=[ob(cn) for _ in range(6)];OK.append((o,C_,s,z0,[g.uniform([-.6,-.8,-1.3],[.6,-.3,1.3]) for _ in range(6)]))
    osm=mat('ost','#e98aa8','#ffe0ea',.8,.3,ic=.10,tane=.3,tolc=1.6);osv=mesh('ost',*[(kv*(1+gur(kv,1.4,.15))[:,None]*.62),kf],osm);OS=[(ob(osv),s,j) for s in(1,-1) for j in range(5)];kz=mesh('kz',*kure(.13,1),mat('kz','#fff0cc','#ffffff',.5,.4,ic=.2),smooth=False);KZ=[(ob(kz),i%2,g.random(),g.normal(0,1,3)) for i in range(120)]
    def kare(u,t):
        s=ss(.08,.92,u);k.ayar(lerp(2.5,.18,s),lerp(8,7,s),SERT,SERT*.80,1.,lerp(.62,-.16,ss(.05,.85,s)));dis=RD+lerp(2.5,.2,s)*.9
        for o,C_,sg_,z0,pp in OK:
            z=z0*math.cos(u*math.pi*1.6);yz=prf(z/lerp(8,7,s));x=sg_*(RD+(dis-RD)*yz+.75);o.location=(x,-.7,z);o.rotation_euler=(0,.15*math.sin(t*2)*sg_,0)
            for c_,p in zip(C_,pp):c_.location=(x+p[0],-1.2+p[1],z+p[2])
            for q,s2,j in OS:
                if s2==sg_:zz=z+(3.2+1.15*j)*(1 if math.sin(u*math.pi*1.6)*sg_>0 else -1);zz=max(-8,min(8,zz));y2=prf(zz/lerp(8,7,s));q.location=(sg_*(RD+(dis-RD)*y2+.42),-.8,zz)
        for o,i,f_,d in KZ:q=(f_+t*.6)%1;p=OK[i][0].location;o.location=(p[0]+OK[i][2]*(-.6+2.6*q)+d[0]*.5,-1.2-1.5*q,p[2]+d[2]*1.2*q+.5);o.scale=((1-q)*1.2+1e-3,)*3
        kamera(lerp(38,46,u),lerp(.20,-.20,u),.10,(0,0,0));anc('okl',OK[0][0].location);anc('ost',OS[2][0].location)
    return kare
def v7():
    """düzgün kemik; alçı sarılır"""
    b,k=kalk(SERT,11.,True);b.ayar(.0,0,0);na=120;a=np.linspace(-.02*math.pi,1.02*math.pi,na);AL=[];ma=et('alc','#f4f2ec','#d8d5cc','#ffffff',.35,.75,ic=.06,lek=1.2,tb=.6,to=3.5,coat=0)
    # deri/kas silindiri kesik + alçı bandı
    zz=np.linspace(-26,26,170);R1=13.5;K_=[]
    pr=np.linspace(0,1,8)
    def kab(r0,r1,m,ad):
        v=np.concatenate([np.stack([np.outer(np.ones(170)*r1,np.cos(a)),np.outer(np.ones(170)*r1,np.sin(a)),np.repeat(zz[:,None],na,1)],-1).reshape(-1,3)]+[np.stack([np.repeat((s*(r0+(r1-r0)*pr))[None],170,0),0*np.repeat(pr[None],170,0)-.2-.25*np.sin(pr*math.pi)[None],np.repeat(zz[:,None],8,1)],-1).reshape(-1,3) for s in(1,-1)]);n0=170*na;f=np.concatenate([izgara(170,na)[:,::-1],izgara(170,8)+n0,izgara(170,8)[:,::-1]+n0+170*8]);return ob(mesh(ad,v,f.copy(),m)),v
    kab(12.6,13.5,et('ten','#e2a888','#cf8c6c','#ffe6d2',.3,.42,ic=.05,lek=1.,tb=.15,to=3.),'ten');kab(11.6,12.62,et('yg','#efb245','#d8922c','#fff0b8',.5,.28,ic=.08,lek=1.2,tb=.6,to=2.2),'yg');al,av=kab(13.55,15.2,ma,'alc');bant=.12*np.abs(np.sin(av[:,2]*.85+np.arctan2(av[:,1],av[:,0])*.6));rr=np.hypot(av[:,0],np.maximum(av[:,1],0));av[:,0]*=1+bant/15*(rr>14.9);av[:,1]*=1+bant/15*(rr>14.9)
    def kare(u,t):
        s=ss(.0,.40,u);k.ayar(lerp(.18,-.05,s),7.,SERT,SERT*.85,1.,-.16);k.d.hide_render=k.k.hide_render=bool(s>.98);g_=ss(.46,.86,u);w=av.copy();w[:,2]=np.minimum(av[:,2],lerp(-26.1,26,g_));upd(al,w);al.hide_render=bool(g_<=.001);kamera(lerp(56,96,ss(.05,.8,u)),lerp(-.26,.24,u),lerp(.12,.20,u),(0,0,0));anc('alc',(12.5,-.4,8*g_-4));anc('kem',(4,-.3,2))
    return kare
exec(RUN)
