import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
SES_R='#7fe0ff'
# ---------- kulak kesiti: dış yan solda (-x), iç kulak sağda, kesit yüzü y=0 ----------
def kanal_z(x):return .55*np.sin((np.asarray(x,float)+8)*.33)
ZX,ZEG=-.2,.38      # kulak zarı x'i ve eğimi
SAL=np.array([8.6,-.9,-1.6])   # salyangoz merkezi
def salyangoz_yol(R=2.9,tur=2.55,n=170,c=SAL):
    """çok dönüşlü sarmal, kameraya dönük; 0 = taban (tiz), 1 = tepe (pes)"""
    q=np.linspace(0,1,n);a=math.pi*.93-q*2*math.pi*tur;r=R*(1-.80*q);P=np.c_[r*np.cos(a),-1.5*q**1.2,r*np.sin(a)]+c;return P
class Salyangoz:
    def __init__(o,R=2.9,c=SAL,alfa=.30,kal=.80,ns=22,hucre=0):
        o.P=salyangoz_yol(R,c=np.asarray(c,float));n=len(o.P);o.q=np.linspace(0,1,n);o.r=kal*R/2.9*(1-.62*o.q);m=mat('koh','#f0b89a','#fff0e4',1.,.16,ic=.16,camsi=True,alfa=alfa);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.o=tek(o.P,o.r,'koh',m,ns);o.o.visible_shadow=False
        k=R/2.9;o.S=tek(o.P+[0,.0,0],o.r*.62,'sivi',akim_kat(mat('ksv','#2f9fe8','#dff6ff',.9,.1,ic=.30),1.4),14);akim_ac(o.S);o.w=np.repeat(o.q,14)
        if hucre:
            o.hi=np.linspace(3,n-6,hucre).astype(int);o.hq=o.q[o.hi];T=np.gradient(o.P,axis=0)[o.hi];T/=np.linalg.norm(T,axis=1)[:,None];o.hy=np.cross(T,[0,1,0]);o.hm=mat('hc','#ffffff','#ffffff',.6,.25,ic=.55,attr=True);v,f=kure(1,2);o.hb=v*[1,1,1];o.H=ob(mesh('hcr',np.zeros((2*hucre*len(v),3)),(f[None]+np.arange(2*hucre)[:,None,None]*len(v)).reshape(-1,3),o.hm,col=np.ones((2*hucre*len(v),3))));o.nv=len(v);o.H.visible_shadow=False
    def dalga(o,fn):akim_yaz(o.S,fn(o.w))
class KulakK:
    """kesitli kulak: kepçe, kanal, zar, üç kemikçik, yarım daire kanalları, salyangoz, sinir. kare(t,tit): zar titreşimi"""
    def __init__(o):
        nx,nz=330,420;x=np.linspace(-9.2,15,nx);z=np.linspace(-20,20,nz);X,Z=np.meshgrid(x,z,indexing='ij');v=np.c_[X.ravel(),0*X.ravel(),Z.ravel()];x,z=v[:,0],v[:,2]
        # oyuklar: kanal, orta kulak
        rk=np.where(x<ZX,1.35+.45*ss_(x,-6.5,-9.2),0);dk=np.abs(z-kanal_z(x));zk=ZX+(z-0)*ZEG*-1;ka=(x<zk+.05);h1=np.sqrt(np.clip(rk**2-dk**2,0,None))*ka
        o1=np.hypot((x-3.0)/3.1,(z-.6)/3.6);h2=2.6*np.sqrt(np.clip(1-o1**2,0,None))*(x>zk);o2=np.hypot((x-3.6)/1.1,(z+6.)/5.);h3=1.2*np.sqrt(np.clip(1-o2**2,0,None))
        h=np.maximum(np.maximum(h1,h2),h3);n1=gur(v,.42,1.);n2=gur(v*[1,1,1]+7,1.35,1.);n3=np.abs(gur(v+21,.95,1.))
        v[:,1]=h+.10*n1*(h<.05)
        yz=-9.2+.0*z;der=x-yz   # dıştan içe uzaklık
        c=C('#f0c860')*np.ones((len(v),3));kem=ss_(der,3.6,4.6)*ss_(np.maximum(dk-1.3,0),.55,.9)+ss_(x,-3.6,-2.6);kem=np.clip(kem,0,1)[:,None];kik=(ss_(dk,2.5,1.9)*ss_(dk,1.35,1.75)*(x<-3.4))[:,None];go=np.clip((n3-.14)/.10,0,1)*ss_(np.maximum(h,0),.3,0.)*ss_(np.hypot(x-8.6,z+.4),5.6,7.)
        yag=C('#e9b04c')*(1-.25*np.clip(n2,0,1))[:,None]+C('#c8763a')*(.35*np.clip(n1,0,1))[:,None];kr=(C('#efe0c4')*(1-go)[:,None]+C('#a8564a')*go[:,None])*(.92+.2*n1)[:,None];c=yag*(1-kem)+kr*kem;c=c*(1-kik)+C('#bfe0ea')*kik;de=ss_(der,.75,.45)[:,None];c=c*(1-de)+C('#e2a184')*de;ic=ss_(h,.02,.12)[:,None];c=c*(1-ic)+(C('#d98a78')*(x<zk)[:,None]+C('#b8424a')*(x>=zk)[:,None])*(1-.10*h)[:,None]*ic
        o.yuz=ob(mesh('kes',v,izgara(nx,nz)[:,::-1].copy(),vet('#ffe0cc',.28,.32,.09,.15,1.8,.9),col=np.clip(c,0,1)))
        # kepçe
        def kp(P):
            D=_sm(_el(P,(-10.9,2.4,3.2),(1.5,4.2,5.6)),_el(P,(-10.4,1.8,-3.6),(1.2,2.6,3.6)),1.6);D=_sm(D,_kap(P,(-11.6,1.0,7.0),(-12.2,3.4,3.4),.85,.85),.8);D=_sm(D,_kap(P,(-11.4,.6,-1.0),(-11.0,.6,2.0),.7,.5),.6);D=-_sm(-D,_el(P,(-11.9,.2,1.2),(1.7,2.6,3.0)),.7);return -_sm(-D,_kap(P,(-14,-.2,kanal_z(-9.2)),(-8,-.2,kanal_z(-8.5)),1.7,1.7),.5)
        va,f=_ag(kp,((-15,-8.6),(-3,8),(-8.6,10.4)),.22);ob(mesh('kep',va,f,et('kep','#e2a184','#c97c62','#ffe0cc',.5,.38,ic=.07,lek=.4,tb=.15,to=1.4)))
        # zar + kemikçikler
        o.nr,o.na=16,48;q=np.linspace(0,1,o.nr);a=np.linspace(0,2*math.pi,o.na,endpoint=False);o.qr=np.repeat(q,o.na);o.za=np.c_[0*o.qr,(q[:,None]*np.cos(a)[None]).ravel(),(q[:,None]*np.sin(a)[None]).ravel()];zm=mat('zar','#ffe0cc','#ffffff',.9,.18,ic=.22,camsi=True,alfa=.55);o.zar=ob(mesh('zar',o.za,izgara(o.nr,o.na,True),zm));o.zar.visible_shadow=False
        km=et('kmk','#fff3dc','#e8cfa8','#ffffff',.6,.3,ic=.14,lek=.5,tb=.12);o.K=[bos() for _ in range(3)];Y=-.35
        def ek(E,p,r,n=24):tek(_yolk(p,n),r if np.ndim(r)==0 else np.interp(np.linspace(0,1,n),np.linspace(0,1,len(r)),r),'kmk',km,14).parent=E
        ek(o.K[0],[(.35,Y,-1.0),(.45,Y,.4),(.75,Y,1.7),(1.35,Y,2.7),(1.6,Y,3.1)],[.13,.20,.26,.62,.40]);ek(o.K[1],[(1.75,Y,3.1),(2.6,Y,2.9),(3.0,Y,1.8),(3.15,Y,.4),(3.6,Y,-.15)],[.50,.66,.38,.22,.16]);ek(o.K[1],[(2.4,Y,2.95),(3.3,Y,3.3),(4.1,Y,3.5)],[.45,.3,.12])
        ek(o.K[2],[(3.75,Y,-.2),(4.3,Y,.45),(5.1,Y,.55)],.13);ek(o.K[2],[(3.75,Y,-.2),(4.3,Y,-.75),(5.1,Y,-.75)],.13);ek(o.K[2],[(3.6,Y,-.2),(3.9,Y,-.2)],.24,8);ek(o.K[2],[(5.12,Y,.75),(5.12,Y,-.95)],.19,10)
        # denge kanalları + salyangoz + sinir
        lm=mat('lab','#f0b89a','#fff0e4',.9,.18,ic=.18,camsi=True,alfa=.42);lm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;a=np.linspace(-.2,1.2*math.pi,60)
        for (cx,cz,rx,rz,yy) in((7.2,3.4,1.5,1.9,-.5),(8.9,3.2,1.7,1.5,-.2),(6.6,2.6,1.2,1.1,-.9)):tek(np.c_[cx+rx*np.cos(a),0*a+yy,cz+rz*np.sin(a)],.36,'lab',lm,14).visible_shadow=False
        tek(_yolk([(5.3,-.5,-.1),(6.2,-.6,.6),(7.0,-.6,1.4),(8.6,-.5,2.)],30),np.linspace(.55,.9,30),'lab',lm,16).visible_shadow=False
        o.S=Salyangoz();P=o.S.P;tek(_yolk([(5.3,-.5,-.15),tuple(P[0]*.5+np.array([5.6,-.8,-.7])*.5),tuple(P[0])],20),np.linspace(.6,.8,20),'lab',lm,16).visible_shadow=False
        m=SAL+[.2,.25,0];o.N=Tel([[tuple(m+np.array([.5*math.cos(b),.2,.5*math.sin(b)])),(10.6,.15,-1.0+.25*math.sin(b)),(12.6,.0,.3+.3*math.sin(b)),(15.4,.1,1.7+.35*math.sin(b))] for b in np.arange(7)*.9],.20,60,8,ince=.9);o.kare(0,0)
    def kare(o,t,tit=0.,f=26.):
        d=tit*math.sin(t*f);r=1.75;w=o.za.copy();kon=.55*(1-o.qr)+d*.32*(1-o.qr**2);y=w[:,1]*1.35;z=w[:,2]*r;x=ZX-ZEG*z+kon;upd(o.zar,np.c_[x,np.where(y<0,y*.15,y),z+kanal_z(ZX)*.3]);e=d*.055;o.K[0].rotation_euler=(0,e,0);o.K[1].rotation_euler=(0,e*.9,0);o.K[1].location=(d*.05,0,0);o.K[2].location=(d*.14,0,0)
class SesHat:
    """kanala giren ses halkaları (x ekseni boyunca)"""
    def __init__(o,n=9,renk=SES_R,ic=2.):
        a=np.linspace(0,2*math.pi,60);m=mat('sh',renk,'#ffffff',.8,.2,ic=ic);o.h=[tek(np.c_[0*a,np.cos(a),np.sin(a)],.055,'sh',m,7) for _ in range(n)];[setattr(h,'visible_shadow',False) for h in o.h]
    def kare(o,t,x0=-21.,x1=-.9,hiz=.55,k=1.,buyuk=1.,on=1.):
        for i,h in enumerate(o.h):w=(i/len(o.h)+t*hiz)%1;x=lerp(x0,x1,w);r=1.12 if x>-9 else 1.12+(-9-x)*.42*buyuk;koy(h,(x,-.15,kanal_z(max(x,-9.2))),r*k*min(1,w*6)*(w<on)+1e-3)
# ---------- tüylü hücre ----------
class Tuylu:
    """yan yana tüylü hücreler. x: hücre merkezleri. kare(t,eg,kop,isi,ol,isik): dizi ya da sayı (hücre başına 0..1)"""
    BOY=(2.1,3.2,4.5);SX=(-1.05,-.15,.75)
    def __init__(o,xs=(-6.6,0,6.6),kol=7,sinir_=True,y0=0.):
        o.xs=np.asarray(xs,float);o.n=n=len(o.xs);o.kol=kol;K=60;o.q=np.linspace(0,1,K);o.y0=y0
        o.rr=np.interp(o.q,[0,.04,.10,.25,.5,.72,.88,.97,1],[.1,1.05,1.55,1.9,1.75,1.75,1.95,1.75,.1]);o.rr=np.convolve(np.pad(o.rr,2,'edge'),np.ones(5)/5,'valid');o.zz=-13.5*(1-o.q)
        o.bm=[];o.B=[];o.N=[];o.top=[];nm=et('ckr','#7a52c8','#4a2a92','#e0ccff',.8,.25,ic=.20,lek=.6,tb=.2)
        for i in range(n):
            m=mat('hc','#f0967c','#ffe6d8',1.,.25,ic=.16,camsi=True,alfa=.40);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.bm.append(m);b=tek(np.c_[0*o.q,0*o.q,o.zz],o.rr,'hc',m,30);b.visible_shadow=False;o.B.append(b);o.N.append(ob(mesh('ckr',*kure(1.05,4),nm)));o.top.append(ob(mesh('tpl',kure(1,4)[0]*[2.05,1.75,.34],kure(1,4)[1],et('tpl','#ffd2a8','#f0a070','#ffffff',.6,.25,ic=.16,lek=.6,tb=.1))))
        g=np.random.default_rng(4);nm=36;o.mp=g.uniform(-1,1,(n*nm,3))*[1.25,1.0,5.];o.mi=np.repeat(np.arange(n),nm);o.M=Cok(n*nm,kure(1,2)[0]*[.36,.22,.22],kure(1,2)[1],mat('mit','#ffb84a','#fff0c0',.7,.3,ic=.25));o.me=g.uniform(0,6.28,(n*nm,3))
        o.sm=et('tuy','#ffeec2','#f4c878','#ffffff',.7,.25,ic=.24,lek=.6,tb=.05);j=np.arange(kol)-(kol-1)/2;o.sy=j*.40;S_=[];
        for r in range(3):
            for y in j:S_.append((o.SX[r]+.10*abs(y),.44*y-.1,o.BOY[r]*(1-.02*abs(y))))
        o.S=np.array(S_);o.ns=len(S_);o.sf=g.random(n*o.ns);o.Ks=9;o.T=ob(mesh('tuy',*boru(np.zeros((n*o.ns,o.Ks,3))+np.linspace(0,1,o.Ks)[None,:,None],.17,9),o.sm))
        o.lm=mat('bag','#6ff0ff','#ffffff',.8,.2,ic=1.7);o.nl=n*kol*2;o.L=ob(mesh('bag',*boru(np.zeros((2*o.nl,8,3))+np.linspace(0,1,8)[None,:,None],.05,6),o.lm));o.L.visible_shadow=False;o.lf=g.random(o.nl)
        o.kp=Toplu(o.nl,parla_mat('#fff07a',2.6),2);o.sn=None
        if sinir_:
            Y=[];
            for x in o.xs:
                for d in(-.8,.8):Y.append([(x+d,-.2,-14.6),(x+d*1.6,-.1,-17),(x*.8+d*2,.2,-20),(x*.6+d*2,.4,-25)])
            o.sn=Tel(Y,.42,46,10,ince=.7);v,f=kure(1,3);[ob(mesh('uc',v*[.75,.7,.42],f,o.sn.o.data.materials[0],col=np.tile(C('#ffd86a'),(len(v),1))),(y[0][0],-.2,-14.2)) for y in Y]
        # destek dokusu
        ds=et('dst','#b8586a','#7c2a48','#ffc8cc',.5,.35,ic=.05,lek=.5,tb=.25);P=[(x+3.3*s+.5*k,1.5+1.2*(k%2),-7-.7*(k%3)) for x in np.r_[o.xs,o.xs[-1]+6.6,o.xs[0]-6.6] for s in(1,) for k in range(-1,2)];v,f=kure(1,4);[ob(mesh('dst',v*[1.25,1.3,6.6],f,ds),p) for p in P];vv,ff=kure(1,3);P=np.array([(x,y,-15.5-1.7*k) for k in range(6) for x in np.arange(-15,15.1,2.3)+(k%2)*1.1 for y in(1.8,3.8)]);a,b=toplar(P,1.45,3,.08);ob(mesh('tab',a,b,ds))
        x=np.linspace(-16,16,90);y=np.linspace(.9,9,24);X,Y_=np.meshgrid(x,y,indexing='ij');w=np.c_[X.ravel(),Y_.ravel(),-.35+0*X.ravel()];w[:,2]+=gur(w,.5,.25);ob(mesh('yzy',w,izgara(90,24),et('yzy','#d87a7c','#a84458','#ffdcd4',.5,.25,ic=.08,lek=.5,tb=.2)))
    def _d(o,a):return np.broadcast_to(np.asarray(a,float),(o.n,))
    def kare(o,t,eg=0.,kop=0.,isi=0.,ol=0.,isik=0.,sis=0.,acik=0.):
        eg,kop,isi,ol,isik,sis,acik=map(o._d,(eg,kop,isi,ol,isik,sis,acik));P=[];R=[];LA=[];LB=[];LK=[]
        kk=np.linspace(0,1,o.Ks);kon=[]
        for i,x in enumerate(o.xs):
            c=(1-ss_(ol[i],.25,.95));gn=(1+.16*sis[i]+.03*sis[i]*math.sin(t*9))*max(.02,c)**.5;by=max(.02,1-.55*ol[i]);dz=-3.*ol[i];o.B[i].location=o.top[i].location=(x,o.y0,dz);o.B[i].scale=(gn,gn,by);o.B[i].hide_render=o.top[i].hide_render=o.N[i].hide_render=bool(c<.03);o.top[i].scale=(gn,gn,1);o.N[i].location=(x,o.y0,-9.4*by+dz);o.N[i].scale=(gn*(1-.5*ol[i]),)*3
            n_=o.bm[i].node_tree.nodes;b0=np.array(linlin('#f0967c'))*(1-isi[i])+np.array(linlin('#ff3a18'))*isi[i];b0=b0*(1-ol[i])+np.array(linlin('#5a5560'))*ol[i];n_['RENK'].outputs[0].default_value=(*b0,1);n_['P'].inputs['Emission Strength'].default_value=.16+.55*isi[i]+.7*isik[i];n_['CAM'].inputs[3].default_value=.40*(1-ss_(ol[i],.5,1.))
            uc=[]
            for k,(sx,sy,h) in enumerate(o.S):
                f=o.sf[i*o.ns+k];dv=ol[i]*(.6+1.1*f)+kop[i]*.55*(f-.25);e=eg[i]*(.10+.07*h/3)+dv*(1 if f>.35 else -1)+.012*math.sin(t*2+f*9);hh=h*(1-.75*ss_(ol[i],.35+.4*f,.7+.3*f));a=e*(.35+.65*kk);xx=np.cumsum(np.r_[0,np.sin(a[1:])])*hh/(o.Ks-1);zz=np.cumsum(np.r_[0,np.cos(a[1:])])*hh/(o.Ks-1);p=np.c_[x+sx+xx,o.y0+sy+0*xx+dv*.5*kk*(f-.5),.22+dz+zz];P.append(p);R.append(np.interp(kk,[0,.15,.9,1],[.10,.18,.18,.09])*max(.02,1-ss_(ol[i],.7,1.)));uc.append(p)
            for r in range(2):
                for j in range(o.kol):A=uc[r*o.kol+j][-1];q=uc[(r+1)*o.kol+j];z=A[2]+.75;m=int(np.argmin(np.abs(q[:,2]-z)));LA.append(A);LB.append(q[m]);LK.append(max(kop[i],ol[i]))
        upd(o.T,boru(np.array(P),np.array(R),9)[0]);A,B,k=np.array(LA),np.array(LB),np.array(LK);kp=np.clip((k*1.5-o.lf)*5,0,1)[:,None];s=np.linspace(0,1,8)[None,:,None];D=(B-A)[:,None];sar=np.stack([0*s[...,0],0*s[...,0],-(s[...,0]**1.4)],-1)*.55
        a1=A[:,None]+D*.5*s*(1-kp[:,None])+(sar*[1,1,.7]+np.array([.25,0,0])*s)*kp[:,None];b1=B[:,None]-D*.5*s*(1-kp[:,None])+(sar+np.array([-.18,0,0])*s)*kp[:,None];upd(o.L,boru(np.concatenate([a1,b1]),np.repeat((.052*(1-.35*kp)*(1-np.clip((np.repeat(ol,2*o.kol)-.3)*3,0,1))[:,None]+1e-4),8,1).repeat(2,0).reshape(2*o.nl,8) if 0 else np.concatenate([np.repeat(.055*(1-.35*kp)*(1-np.clip((np.repeat(ol,2*o.kol)-.3)*3,0,1))[:,None]+1e-4,8,1)]*2),6)[0]);o.kp.kare(A+[0,-.12,.05],.30*np.repeat(acik,2*o.kol)*(1-kp[:,0])+1e-4)
        q=o.mp;gn=np.array([1-.9*ss_(o_,.2,.8) for o_ in ol])[o.mi];o.M.kare(np.c_[o.xs[o.mi]+q[:,0],o.y0+q[:,1]-.2,-6.2+q[:,2]-3*ol[o.mi]]+.08*np.sin(t*1.5+o.me),gn+1e-4,don(o.me));o.uc=np.array(LA)
        return A
def su(g,n,r=.12,renk='#7fd4ff'):return Toplu(n,mat('su',renk,'#ffffff',.9,.15,ic=.55),2),g.uniform([-9,-3.5,1],[9,4,13],(n,3)),g.random(n)
class Cayir:
    """tepeden görünen tüylü hücre tarlası: V biçimli demetler. kare(dev (n,), t): devrilme 0..1"""
    def __init__(o,nx=9,ny=13,dx=2.3,dy=2.5):
        g=np.random.default_rng(5);X,Y=np.meshgrid((np.arange(nx)-(nx-1)/2)*dx,np.arange(ny)*dy-4,indexing='ij');X=X+(np.arange(ny)%2)[None]*dx*.5;o.c=np.c_[X.ravel(),Y.ravel()];o.n=len(o.c);j=np.arange(-6,7);S_=[(.135*a*1.0,.10*abs(a)-.32*r,[1.9,1.35,.85][r]) for r in range(3) for a in j];o.S=np.array(S_);o.ns=len(S_);o.K=6;o.f=g.random((o.n,o.ns));o.fy=g.normal(0,1,(o.n,o.ns));o.b=np.c_[np.repeat(o.c[:,0],o.ns)+np.tile(o.S[:,0],o.n),np.repeat(o.c[:,1],o.ns)+np.tile(o.S[:,1],o.n)];o.h=np.tile(o.S[:,2],o.n)
        o.m=vet('#fff6dc',.6,.28,.16,.05,2.,.8);v,f=boru(np.zeros((o.n*o.ns,o.K,3))+np.linspace(0,1,o.K)[None,:,None],.062,6);o.o=ob(mesh('cyr',v,f,o.m,col=np.ones((len(v),3))))
        nx,ny=200,240;x=np.linspace(-15,15,nx);y=np.linspace(-9,34,ny);X,Y=np.meshgrid(x,y,indexing='ij');v=np.c_[X.ravel(),Y.ravel(),0*X.ravel()];d,_=cKDTree(o.c).query(v[:,:2],k=2);e=np.clip((d[:,1]-d[:,0])/.5,0,1);v[:,2]=-.40*(1-e**.5)+.12*np.cos(np.clip(d[:,0]/1.2,0,1)*math.pi)*.8;c=C('#7a3050')*(1-e[:,None])+(C('#e08a80')*(.9+.2*gur(v,.8,1.))[:,None])*e[:,None];ob(mesh('zmn',v,izgara(nx,ny),vet('#ffd8d0',.45,.28,.07,.12,2.,1.),col=np.clip(c,0,1)))
    def kare(o,t,dev,sal=0.,it=0.):
        """dev (n,) kalıcı devrilme, sal (n,) salınım açısı, it (n,) itilme"""
        D=np.repeat(np.broadcast_to(dev,(o.n,)),o.ns);s=np.repeat(np.broadcast_to(sal,(o.n,)),o.ns);f=o.f.ravel();k=np.linspace(0,1,o.K)[None];a=(s+D*(1.0+.75*f))[:,None]*(.3+.7*k);ya=(o.fy.ravel()*D*.9)[:,None];h=(o.h*(1-.45*D*f))[:,None]/(o.K-1);dx=np.cumsum(np.sin(a)*np.cos(ya)*(k>0),1)*h;dy=np.cumsum(np.sin(a)*np.sin(ya)*(k>0),1)*h;dz=np.cumsum(np.cos(a)*(k>0),1)*h;P=np.stack([o.b[:,:1]+dx,o.b[:,1:]+dy,.05+np.maximum(dz,.06*k)],-1);upd(o.o,boru(P,.062,6)[0]);c=C('#ffe9b4')*(1-D[:,None])+C('#8a6a78')*D[:,None];renk_yaz(o.o,np.repeat(c,o.K*6,0))
def v1():
    """tüylü hücre tarlası; ses dalgası gelir, demetler devrilir"""
    lens(34);fon(renk='#5a1430');isik(2.0,1.15);T_=Cayir();g=np.random.default_rng(2);dr=g.random(T_.n);b=np.linspace(-.25,math.pi+.25,70);m=mat('dlg','#58d0ff','#ffffff',.9,.15,ic=1.5,camsi=True,alfa=.75);HL=[tek(np.c_[0*b,6.5*np.cos(b),4.6*np.sin(b)],.10*(1-.13*k),'dlg',m,8) for k in range(6)];[setattr(h,'visible_shadow',False) for h in HL]
    def kare(u,t):
        c=T_.c[:,0]+.12*T_.c[:,1];fr=lerp(-22,24,ss(.20,.66,u));q=fr-c;dv=ss_(q,.5,3.5)*(dr<.72);sl=.16*np.sin(t*2.2+c*.5)*(q<0)+1.0*np.exp(-((q-.6)/1.6)**2)+.10*np.sin(t*9-q)*np.exp(-np.maximum(q,0)/7)*(q>0);T_.kare(t,dv,sl*(1-dv))
        [koy(h,(fr-.6-1.5*k,2.5,-.2),(1,1,1.+.10*math.sin(t*8-k)),(0,0,.12)) for k,h in enumerate(HL)];kamera(lerp(23,30,ss(.05,.8,u)),lerp(-.42,.16,u),lerp(.34,.60,ss(.2,.9,u)),(0,lerp(1.5,5.5,ss(.1,.8,u)),lerp(1.2,.2,u)));i=int(np.argmin(np.hypot(T_.c[:,0]+1,T_.c[:,1]-2)+9*(dr>.72)));anc('huc',(*T_.c[i],.8))
    return kare
def v2():
    """ses kanaldan girer: zar, üç kemikçik, salyangoz"""
    lens(34);fon(renk='#12305a');isik(2.6,1.0);K_=KulakK();H=SesHat(11)
    def kare(u,t):
        g_=ss(.08,.18,u);K_.kare(t,g_,24);H.kare(t,k=1.,on=min(1,ss(-.12,.14,u)*1.02+.02));b=ss(.56,.70,u);K_.S.dalga(lambda w:b*(.18+.82*np.clip(np.sin(w*30-t*9),0,1)**2)*(w<ss(.56,.92,u)*1.05));K_.N.kare(lambda w,i:0*w)
        q=ss(.10,.40,u);y=ss(.52,.74,u);kamera(lerp(lerp(62,29,q),32,y),lerp(-.30,.10,u),lerp(.08,.03,u),(lerp(lerp(-4.,1.6,q),8.0,y),0,lerp(lerp(0,.9,q),.4,y)));anc('zar',(ZX-.1,-.3,-.9));anc('kem',(2.4,-.9,3.3));anc('sal',SAL+[0,-1.8,-1.4])
    return kare
def v8():
    """tüylü hücre: dalga tüyleri eğer, bağlar gerilir, kapılar açılır, sinyal iner"""
    lens(34);fon(renk='#0c3a5a');isik(1.9,1.05);H=Tuylu();g=np.random.default_rng(3);SU,sp,sf=su(g,150);IY=Toplu(110,mat('iy','#c86aff','#ffffff',.8,.2,ic=.7),2);f=g.random(110);hi=g.integers(0,3,110)
    def kare(u,t):
        w=ss(.10,.20,u);e=.55*w*np.sin(t*5.2-np.arange(3)*.7)+.28*w;ac=np.clip(e*1.5,0,1)*ss(.46,.56,u);H.kare(t,e*2.2,isik=ac*.7,acik=ac);SU.kare(sp+np.c_[1.6*w*np.sin(t*5.2-sp[:,0]*.11),.2*np.sin(t+sf*9),.3*np.sin(t*2+sf*20)],.05+.12*sf)
        q=(f+t*.7)%1;U=H.uc.reshape(3,-1,3)[hi,(f*97).astype(int)%14];a=np.clip(q/.4,0,1)[:,None];b=np.clip((q-.4)/.6,0,1)[:,None];bas=U+np.c_[(f*31%1-.5)*5,-1-2*(f*17%1),3+3*(f*7%1)];son=np.c_[H.xs[hi]+(f*53%1-.5)*2,-.5+0*f,-4-6*(f*23%1)];IY.kare(bas*(1-a)+U*a*(1-b)+son*b,.17*ss(.50,.58,u)*np.sin(q*math.pi)**.5+1e-4);k=ss(.66,.74,u);H.sn.kare(lambda w_,i:k*np.clip(np.sin(w_*9-t*11+(i//2)*1.1),0,1)**2)
        z=ss(.36,.54,u);y=ss(.66,.86,u);kamera(lerp(lerp(46,13.5,z),44,y),lerp(-.30,.22,u),lerp(.12,.04,u),(0,0,lerp(lerp(-3.2,3.0,z),-7,y)));anc('huc',(0,-1.8,-5.5));anc('tuy',H.uc[14+3]+[.4,-.2,.6]);anc('bag',(H.uc[24]+[.25,-.1,.3]));anc('sin',(-1.6,-.4,-17.5))
    return kare
KU=np.array([5.4,.6,80.6])
def kulak_g(G):
    """bedende iç kulak, işitme siniri; saydamlaşan beyinde amigdala"""
    q=np.linspace(0,1,130);an=q*2*math.pi*2.6;R=2.1*(1-.82*q);SP=np.c_[KU[0]+.95*q,KU[1]+R*np.cos(an),KU[2]+R*np.sin(an)];m=mat('kok','#ffb8a0','#fff0e4',1.,.15,ic=.3,camsi=True,alfa=.35)
    for s in(1,-1):tek(SP*[s,1,1],.50*(1-.55*q),'kok',m,18).visible_shadow=False
    S_=[Akis([_yolk([KU*[s,1,1],(s*3.4,2.4,80.8),(s*1.2,2.6,82.5),(s*2.5,1.,85),(s*5.2,-1,86.)],160)],'#fff08a',60,.34,.4,2.6,5) for s in(1,-1)];H=Halka(4,SES_R,.05);b=G.O['beyin'][0];bm=vet('#ffd8d0',.45,.28,.10,.12,1.2,1.,camsi=True,alfa=1.);b.data.materials[0]=bm;b.visible_shadow=False;kv,kf=kure(1,4);am=mat('amg','#ff4a2a','#fff0c0',.9,.2,ic=.9);A_=[ob(mesh('amg',kv*[.95,1.35,.85],kf,am),(s*2.5,-1.6,84.4)) for s in(1,-1)];L_=[isikli(2.6,'#ff5a2a',1.6) for _ in A_];G.kiv.data.materials[0]=parla_mat('#ffe27a',1.6)
    def kare(u,t,G):
        for x in S_:x.kare(t,1. if u>.04 else 0.,.6,bas=ss(.04,.34,u),olc=.7)
        k=ss(.50,.62,u);bm.node_tree.nodes['CAM'].inputs[3].default_value=lerp(1,.10,k);bm.node_tree.nodes['CAM'].inputs[4].default_value=lerp(1,.62,k);bm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.10+.45*ss(.30,.42,u)*(1-k);y=k*(.75+.25*math.sin(t*9))
        for a,l in zip(A_,L_):a.scale=(.6+.5*y,)*3 if k>.02 else (1e-3,)*3;koy(l,a.location+Vector((0,.6,0)),y)
        H.kare(np.array([10.5,-1,80.5]),(t*.5)%1.5,5.,(0,0,math.pi/2),1.-ss(.3,.4,u))
    return kare
def v11():return govde_sahne([(0,(27,.75,.03,(4.4,0,81.4))),(.12,(27,.70,.03,(4.4,0,81.4))),(.40,(40,.30,.08,(0,0,83.5))),(.62,(31,.06,.05,(0,0,84.4))),(1,(27,-.28,.05,(0,0,84.4)))],parla={'beyin':[(.26,0),(.38,1.),(.5,.3),(1,.0)]},nabiz=(1.2,),capa={'kulak':(5.6,-1.8,80.6),'amg':(2.5,-2.6,84.6)},ek=kulak_g)
def v3():
    """sert dalga bağları koparır; sonra yeniden kurulur"""
    lens(34);fon(renk='#4a1040');isik(1.9,1.05);H=Tuylu();g=np.random.default_rng(3);SU,sp,sf=su(g,170,renk='#ffb07a');PR=isikli(1.,'#ff7a3a',1.2);DH=Halka(5,'#ff9a5a',.012)
    def kare(u,t):
        v=ss(.04,.14,u)*(1-ss(.40,.50,u));e=v*1.0*np.sin(t*13-np.arange(3)*.6)+.35*v;kp=np.clip(ss(.20,.34,u)*1.25-.12*np.array([.8,0,.4]),0,1)*(1-ss(.60,.90,u));H.kare(t,e*2.3+.5*kp,kop=kp,isi=.25*v,acik=.6*ss(.86,.94,u)*(.6+.4*math.sin(t*5)));SU.kare(sp+np.c_[3.2*v*np.sin(t*13-sp[:,0]*.11),.2*np.sin(t+sf*9),.4*np.sin(t*2+sf*20)],.05+.13*sf);koy(PR,H.uc[17]+[.3,-.6,.2],1.8*ss(.22,.26,u)*(1-ss(.28,.38,u))+1e-3);DH.kare(np.array([0,2.5,9.]),(t*1.3)%1.5 if v>.1 else -1,14,None,v)
        z=ss(.10,.26,u);kamera(lerp(lerp(34,14,z),11.5,ss(.55,.75,u)),lerp(-.34,.26,u),lerp(.14,.05,u),(0,0,lerp(1.,3.0,z)));anc('bag',H.uc[17]+[.3,-.2,.0]);anc('yeni',H.uc[17]+[.3,-.2,.3])
    return kare
def v4():
    """ortadaki hücre zorlanır, oksijen molekülleri birikir, hücre ölür; yeri boş kalır"""
    lens(34);fon(renk='#3a0c1c');isik(1.9,1.05);H=Tuylu();g=np.random.default_rng(7);v,f=kure(1,3);d=g.normal(size=(8,3));d/=np.linalg.norm(d,axis=1)[:,None];v=v*(1+.65*np.max(np.exp((v@d.T-1)*22),1))[:,None];n=95;RO=Cok(n,v,f,mat('ros','#ff4a1a','#ffe08a',.9,.2,ic=1.1));rf=g.random(n);a=g.uniform(0,6.28,n);rp=np.c_[1.25*np.sqrt(g.random(n))*np.cos(a),-.6-.9*g.random(n),g.uniform(-12.,-1.2,n)];e_=g.uniform(0,6.28,(n,3));HL=isikli(1.,'#ff4a1a',.9);T_=Toplu(60,mat('kir','#8a7a88','#e8dce4',.6,.4,ic=.12),2);tf=g.random(60)
    def kare(u,t):
        k=ss(.06,.44,u);ol=ss(.56,.84,u);H.kare(t,[.5*math.sin(t*5),1.1*math.sin(t*12)*(1-ol)*(u<.6),.5*math.sin(t*5-1)],isi=[0,.7*k,0],sis=[0,ss(.25,.55,u)*(1-ol),0],ol=[0,ol,0],kop=[0,ss(.3,.5,u),0]);s=np.clip((k*1.5-rf)*4,0,1)*(1-ss(.60,.74,u));RO.kare(rp*[1,1,1]+.22*np.sin(t*3+e_),.27*s*(.8+.5*rf)+1e-4,don(e_+t));koy(HL,(0,1.6,-6.5),(6.*k*(1-ss(.6,.75,u)))*(1+.06*math.sin(t*11))+1e-3)
        w=np.clip((u-.62-.12*tf)/.3,0,1);T_.kare(np.c_[(tf*37%1-.5)*3*(1+2*w),-1.5-(tf*11%1)*1.5,-1-10*(tf*17%1)-4*w*w],.26*np.sin(w*math.pi)**.5*(.5+tf)+1e-4);kamera(lerp(lerp(40,31,ss(0,.4,u)),43,ss(.6,.9,u)),lerp(.30,-.20,u),lerp(.03,.08,u),(0,0,-5.2));anc('ros',(.6,-1.9,-4.5));anc('bos',(0,-1.,-4.5))
    return kare
def v9():
    """açılmış renk: salyangozun tabanı tiz, tepesi pes; önce taban söner"""
    lens(34);fon(renk='#10244a');isik(1.9,1.1);n=112;c=np.array([0,0,0.]);S_=Salyangoz(6.6,c,.16,.86,26,n);q=S_.hq;rk=np.array([C('#5ad0ff'),C('#5affb0'),C('#ffe05a'),C('#ff9a4a'),C('#ff5a8a')]);kol=np.stack([np.interp(q,np.linspace(0,1,5),rk[:,j]) for j in range(3)],1);g=np.random.default_rng(4);sr=np.clip(q/.42+g.normal(0,.10,n),0,3);PL=Toplu(n,parla_mat('#ffffff',.55),2)
    def kare(u,t):
        S_.dalga(lambda w:.35*np.clip(np.sin(w*26-t*7),0,1)**3);o=np.clip((ss(.14,.62,u)*1.25-sr*1.0)*5,0,1)*(q<.46);P=S_.P[S_.hi];r=S_.r[S_.hi];sal=.10*np.sin(t*7-q*30)*(1-o);dus=o*o*.9
        V=[];K_=[]
        for s in(-1,1):Y=P+S_.hy*(r*(.36*s))[:,None]*1.+[0,0,0]+np.c_[0*r,-r*.75,sal-dus*.5*r];b=S_.hb[None]*(r*.36*(1-.45*o))[:,None,None];V.append(Y[:,None]+b);K_.append(kol*(1-o)[:,None]+C('#3a3a48')*o[:,None])
        upd(S_.H,np.concatenate(V).reshape(-1,3));renk_yaz(S_.H,np.repeat(np.concatenate(K_),S_.nv,0));w=np.exp(-((q-(t*.6)%1.2)/.05)**2);PL.kare(P+np.c_[0*r,-r*.9,0*r],r*.6*w*(1-o)+1e-4)
        y=ss(.40,.70,u);kamera(lerp(lerp(46,38,ss(0,.3,u)),42,y),lerp(-.24,.20,u),lerp(.10,.0,u),(lerp(-1.0,0,y),0,lerp(0,-.4,y)));i,j=int(n*.10),int(n*.80);anc('tiz',P[i]+[0,-.8,0]);anc('pes',P[j]+[0,-.8,0])
    return kare
def v5():
    """kulaklardan gelen sinyal azalır; beyin kendi sesini üretir"""
    lens(34);fon(renk='#2a1250');isik(2.3,1.05);B,bm=beyin_(.80,(0,0,3.4));B.rotation_euler=(0,0,.12);c=[np.array([s*5.6,-1.,-7.6]) for s in(-1,1)];KS=[]
    for s,p in zip((-1,1),c):
        P=salyangoz_yol(1.9,c=np.zeros(3))*[s,1,1]+p;m=mat('koh','#f0b89a','#fff0e4',1.,.16,ic=.16,camsi=True,alfa=.45);x=tek(P,.62*(1-.6*np.linspace(0,1,len(P))),'koh',m,18);x.visible_shadow=False;KS.append(m)
    NY=[[tuple(p+np.array([-s*.2+.2*k,.4,.4])),(s*4.4+.18*k,.4,-4.6),(s*2.4+.15*k,.6,-2.4),(s*1.4+.12*k,.4,1.2)] for s,p in zip((-1,1),c) for k in range(-2,3)];N_=Tel(NY,.15,60,8,ince=.9);H=Halka(6,'#ff6ae0',.010,1.6);HL=isikli(1.,'#ff5ad0',.55);TK=Toplu(80,parla_mat('#ff9af0',2.6),2);g=np.random.default_rng(3);d=g.normal(size=(80,3));d[:,1]=-np.abs(d[:,1]);d/=np.linalg.norm(d,axis=1)[:,None];tp=d*[4.9,6.3,4.4]+[0,0,3.8];tf=g.random(80)
    def kare(u,t):
        a=1-.86*ss(.12,.42,u);N_.kare(lambda w,i:a*np.clip(np.sin(w*12-t*9+i),0,1)**2*(((i*7+int(t*3))%5)<5*a+.5));[setattr(m.node_tree.nodes['P'].inputs['Emission Strength'],'default_value',.05+.25*a) for m in KS];k=ss(.34,.56,u);pl=.75+.25*math.sin(t*12);bm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.10+.55*k*pl;koy(HL,(0,8,3.6),10.5*k*(1+.05*math.sin(t*12))+1e-3);TK.kare(tp,.42*k*np.clip(np.sin(t*8+tf*30)*.7+.4,0,1)+1e-4);H.kare(np.array([0,6.,3.4]),(t*.62)%1.75 if u>.5 else -1,15.)
        kamera(lerp(lerp(52,47,ss(0,.4,u)),56,ss(.5,.8,u)),lerp(.22,-.20,u),.05,(0,0,lerp(-2.2,.6,ss(.3,.7,u))));anc('sin',(3.6,-.2,-3.6));anc('cin',(0,-5.,6.))
    return kare
def v12():return govde_sahne([(0,(58,-.45,.06,(1.5,0,80))),(.10,(58,-.40,.06,(1.5,0,78))),(.34,(50,.30,.02,(2.5,0,35))),(.50,(50,.36,.02,(3.,0,37))),(.72,(56,.12,.03,(1,-1,49))),(1,(74,-.16,.04,(0,0,53)))],sinyal=[('beyin>adrenal',.06,.32),('beyin>adrenal2',.06,.32)],akis=[('adrenal','kalp','#ffc23a',.34,.60,120),('kalp','kol','#ffc23a',.62,.9,70)],parla={'beyin':[(0,.9),(.2,.2)],'adrenal':[(.26,0),(.38,1.4),(.6,.6)],'kalp':[(.56,0),(.70,1.),(1,.7)]},nabiz=(1.1,2.3,.5,.75),nefes=(.25,.45,.5,.8),damar={'atar':[(.6,1.),(.8,.72)]},gizle=('mide','bagirsak'),capa={'adr':(5.0,.6,38.4)})
def seker(G):
    """karaciğerden kana şeker küpleri; gece: ay ve bölünen uyku dalgası"""
    g=np.random.default_rng(3);n=54;v=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)],float);f=np.array([(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);SK=Cok(n,v*.42,f,mat('skr','#ffffff','#fff0d0',.7,.25,ic=.75));Y=_yolk([(-6,-6.5,40),(-3,-4,42),(-1.7,-1.6,46),(-.4,-3,50),(1.4,-4.6,55),(3.4,-3.6,63),(3.6,-3.6,72)],160);fr=g.random(n);e=g.uniform(0,6.28,(n,3));d=g.normal(0,.55,(n,3))
    H=Halka(5,'#7fe0ff',.030,1.6)
    def kare(u,t,G):
        q=(fr+t*.30)%1;SK.kare(Y[(q*159).astype(int)]+d,np.clip((ss(.02,.28,u)*1.3-q)*6,0,1)*np.minimum(1,(1-q)*8)*(1-ss(.52,.60,u))+1e-4,don(e+t));H.kare(np.array([13.5,-1.,81.]),(t*.6)%1.6 if u>.60 else -1,7.,(0,0,math.pi/2))
    return kare
def v13():return govde_sahne([(0,(56,-.46,.02,(-3,0,41))),(.18,(56,-.38,.02,(-3,0,42))),(.42,(66,-.14,.05,(0,0,54))),(.54,(66,-.10,.05,(0,0,55))),(.72,(56,-.42,.08,(2,0,80))),(1,(50,-.22,.08,(1.4,0,81)))],parla={'karaciger':[(0,.2),(.12,1.),(.4,.2)],'akciger':[(.28,0),(.42,.7),(.6,0)],'beyin':[(.56,0),(.62,-.7),(.72,-.6),(.78,1.),(.84,.0),(.90,1.),(1,.7)],'hipotalamus':[(.7,0),(.8,1.4)]},nabiz=(1.8,),nefes=(.4,),ten=[(0,1.,'#ffb59a'),(.55,1.,'#ffb59a'),(.64,1.1,'#6a8aff'),(1,1.2,'#7a90ff')],capa={'kc':(-6,-7.6,40),'sol':(-7,-6,55),'by':(0,-7.6,87)},ek=seker)
class Hoparlor:
    """kabin + koni. kare(k): koni itmesi"""
    def __init__(o,yer=(0,0,0),s=1.):
        E=bos();o.E=E;k,fk=kure(1,5);k=k/np.power((np.abs(k)**10).sum(1),.1)[:,None];ob(mesh('kab',k*[4.6,2.6,6.8],fk,et('kab','#3a4250','#1c222c','#b8d8f0',.6,.4,ic=.05,lek=.5,tb=.2,coat=.6))).parent=E;o.C=[]
        a=np.linspace(0,2*math.pi,64)
        for z,r in((-2.1,3.5),(4.1,1.75)):
            tek(np.c_[r*np.cos(a),0*a-2.62,z+r*np.sin(a)],.24,'cer',mat('cer','#ff9a3a','#fff0c8',.7,.25,ic=.45),12).parent=E;q=np.linspace(0,1,26);R=np.interp(q,[0,.12,.28,.34,.9,1],[0,.16,.30,.36,.92,1.])*r;Y=np.interp(q,[0,.12,.28,.34,.9,1],[-.36,-.33,-.05,.22,-.62,-.55]);b=np.linspace(0,2*math.pi,64,endpoint=False);v=np.stack([R[:,None]*np.cos(b),Y[:,None]*r/3.5*1.6+0*b,R[:,None]*np.sin(b)],-1).reshape(-1,3);c=ob(mesh('kon',v,izgara(26,64,True)[:,::-1].copy(),et('kon','#566274','#2c3442','#d8f0ff',.6,.3,ic=.07,lek=.6,tb=.1)));c.parent=E;c.location=(0,-1.9,z);o.C.append((c,z))
        E.location=yer;E.scale=(s,)*3
    def kare(o,k):
        for c,z in o.C:c.location=(0,-1.9-.75*k,z)
def v6():
    """hoparlör ve süre halkası: 85 dB 8 saat, 100 dB 15 dakika"""
    lens(34);fon(renk='#142a52');isik(2.3,1.05);HP=Hoparlor((0,2.5,-1.5),.92);H=Halka(6,'#ffb45a',.008,1.5);v,f=kure(1,2);b=v*[.12,.12,.62];n=64;S0=Cok(n,b,f,mat('t0','#3a5a80','#a8d0f0',.5,.3,ic=.10));S1=Cok(n,b*1.45,f,mat('t1','#5affa0','#ffffff',.7,.2,ic=1.2));a=np.arange(n)*2*math.pi/n;M_=np.array([0,-3.4,-1.5]);P=M_+np.c_[7.9*np.sin(a),0*a,7.9*np.cos(a)];Rm=np.zeros((n,3,3));Rm[:,0,0]=np.cos(a);Rm[:,0,2]=np.sin(a);Rm[:,2,0]=-np.sin(a);Rm[:,2,2]=np.cos(a);Rm[:,1,1]=1;sm=S1.o.data.materials[0].node_tree.nodes
    # süre: tam halka 8 saat; 15 dk = 2/64
    def oran(u):
        if u<.40:return ss(.04,.16,u)
        if u<.70:return 2**(-5*ss(.40,.54,u))
        x=(u-.72)/.26;k=min(3,max(0,x*4));i=int(k);return 2**(-(i+ss(.1,.6,k-i)))
    def kare(u,t):
        o=oran(u);db=85+15*ss(.40,.54,u) if u<.70 else 85+3*min(3,max(0,(u-.72)/.26*4));k=(db-85)/15;HP.kare((.30+.70*k)*math.sin(t*(22+10*k)));H.kare(np.array([0,-1.,-3.4]),(t*(.7+.7*k))%1.7,9+5*k,None);y=(np.arange(n)<o*n-1e-6)*1.;s=1+.35*(np.arange(n)%8==0);S0.kare(P,s,Rm);S1.kare(P+[0,-.15,0],s*y+1e-4,Rm);c=np.array(linlin('#5affa0'))*(1-k)+np.array(linlin('#ff4a2a'))*k;sm['RENK'].outputs[0].default_value=(*c,1);kamera(lerp(58,54,u),lerp(-.20,.18,u),.03,(0,0,-1.2+.12*k*math.sin(t*31)))
        anc('hal',M_+[0,0,7.9])
    return kare
def v7():
    """tıkaç kanala girer, ses zayıflar; sonra sessiz kalan kulak"""
    lens(34);fon(renk='#12406a');isik(2.6,1.0);K_=KulakK();H=SesHat(11,'#ff9a4a',1.8);z=np.linspace(0,1,40);TK=bos();r=1.62*np.interp(z,[0,.06,.2,.8,.95,1],[.05,.75,.95,1.12,1.05,.05]);p=np.c_[-6.4*z,0*z,0*z];x=tek(p,r,'tkc',et('tkc','#ffa53a','#f0781e','#fff0c0',.6,.55,ic=.16,lek=.8,tb=.6,to=2.2),32);x.parent=TK;KR=isikli(1.,'#ff3a24',.9);DH=Halka(4,'#ff6a4a',.010)
    def kare(u,t):
        k=ss(.06,.24,u);koy(TK,np.array([-3.2,-.15,kanal_z(-6.)])+np.array([-13.,-1.5,1.5])*(1-k),(1.,1.,1.),(0,.06,0));b=ss(.46,.56,u);H.kare(t,x1=lerp(-.9,-9.8,k),k=1.-b,hiz=.7);K_.kare(t,(1-k)*1.+.05,26);K_.S.dalga(lambda w:(1-k)*.8*np.clip(np.sin(w*30-t*9),0,1)**2);TK.scale=(max(1e-3,1-b),)*3
        s=ss(.52,.64,u);koy(KR,SAL+[0,1.6,0],5.6*s*(.85+.15*math.sin(t*7))+1e-3);DH.kare(SAL+[0,-2.4,0],(t*.6)%1.5 if s>.5 else -1,6);y=ss(.40,.62,u);kamera(lerp(lerp(56,44,ss(0,.25,u)),36,y),lerp(-.30,.12,u),lerp(.08,.03,u),(lerp(-6.0,7.0,y),0,lerp(.2,.4,y)));anc('tik',np.array(TK.location)+[-3.5,-1.4,.4]);anc('ic',SAL+[0,-1.8,1.6])
    return kare
exec(RUN)
