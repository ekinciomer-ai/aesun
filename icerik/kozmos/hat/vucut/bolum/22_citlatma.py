import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
AZ,OK2,DZ='#4a9cff','#ff4a3c','#0e5a8c'
def koy(o,p,s=1.,r=None):
    o.location=Vector(np.asarray(p,float).tolist());o.scale=(max(s,1e-3),)*3 if np.ndim(s)==0 else s
    if r is not None:o.rotation_euler=r
def bos():E=bpy.data.objects.new('bos',None);S.collection.objects.link(E);return E
def kab_mat(alfa=.12,ic=.16):m=mat('kbc','#cfeeff','#ffffff',1.5,.04,ic=ic,camsi=True,alfa=alfa);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;return m
class Cok:
    """n kopya tek mesh; kare(P,s,R) R (n,3,3) isteğe bağlı"""
    def __init__(o,n,v,f,m):o.b=np.asarray(v,float);o.n=n;o.o=ob(mesh('cok',np.zeros((n*len(v),3)),(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,f.shape[1]),m));o.o.visible_shadow=False
    def kare(o,P,s,R=None):b=o.b[None].repeat(o.n,0) if R is None else np.einsum('nij,kj->nki',R,o.b);upd(o.o,(np.asarray(P)[:,None]+b*np.broadcast_to(np.asarray(s,float),(o.n,))[:,None,None]).reshape(-1,3))
def molekul(n,renk,ic=.35):
    """iki atomlu gaz molekülü"""
    v,f=kure(1,2);return Cok(n,np.concatenate([v*.78+[.62,0,0],v*.78-[.62,0,0]]),np.concatenate([f,f+len(v)]),mat('mo'+renk,renk,'#ffffff',.8,.2,ic=ic))
def don(e):
    """(n,3) euler -> (n,3,3)"""
    c,s=np.cos(e),np.sin(e);o,z=np.ones(len(e)),np.zeros(len(e));X=np.stack([o,z,z,z,c[:,0],-s[:,0],z,s[:,0],c[:,0]],1).reshape(-1,3,3);Z=np.stack([c[:,2],-s[:,2],z,s[:,2],c[:,2],z,z,z,o],1).reshape(-1,3,3);return Z@X

GZ='#ffb02a'
_py=parmak_yol;CEK=[0.]*4;BUK=[0.]*4
def parmak_yol(i,a):return [p+np.array([0,0,CEK[i]]) for p in _py(i,a+BUK[i])]
MCP=np.array([1.05,.1,6.06])
class Halka:
    """bir noktadan yayılan ses halkaları (kameraya dönük)"""
    def __init__(o,n=5,renk='#9fe8ff',r=.009):
        a=np.linspace(0,2*math.pi,80);m=mat('hlk',renk,'#ffffff',.8,.2,ic=2.2);o.h=[tek(np.c_[np.cos(a),0*a,np.sin(a)],r,'hlk',m,7) for _ in range(n)];[setattr(h,'visible_shadow',False) for h in o.h]
    def kare(o,p,q,R=9.,yonu=None):
        """q: patlamadan beri geçen (0..~1.6)"""
        for i,h in enumerate(o.h):
            w=q-.13*i;s=R*max(0,w)**.75 if 0<w<1 else 0;koy(h,p,max(s,1e-3)*(1 if w<.9 else (1-w)*10),(0,0,math.atan2(cam.location.x-p[0],-(cam.location.y-p[1]))) if yonu is None else yonu)
def okcuk(renk='#58d0ff',L=5.,r=.42):
    """yukarı ok"""
    z=np.array([0,.02,.62,.621,.66,1.])*L;R=np.array([.02,1,1,2.3,2.2,.05])*r;o=tek(np.c_[0*z,0*z,z],R,'ok',mat('ok',renk,'#ffffff',.9,.2,ic=.9),20);o.visible_shadow=False;return o
RH,RP=5.6,6.6
class Eklem:
    """kesilmiş parmak eklemi: altta tarak kemiği başı, üstte parmak kemiği; aralık g"""
    def __init__(o,h=.17):
        def yuz_(fn,x0,x1,z0,z1,m,ek=None,hh=.075):
            """kesit yüzü: gözenekleri çukur süngerimsi kemik"""
            x=np.arange(x0,x1,hh);z=np.arange(z0,z1,hh);X,Z=np.meshgrid(x,z,indexing='ij');q=np.c_[X.ravel(),0*X.ravel(),Z.ravel()];D=fn(q[:,None,:].astype(np.float32))[:,0];ok=D<.0;w=q+.35*np.c_[gur(q+31,.9,1.),0*D,gur(q+57,.9,1.)];n=np.abs(gur(w*[1,1,.72],1.55,1.))+.55*np.abs(gur(w*[1,1,.8]+9,2.7,1.));ic=np.clip((-D-.50)/.35,0,1);k=np.clip((n-.15)/.11,0,1);k=k*k*(3-2*k)*ic
            ton=(.94+.25*gur(q,.5,1.))[:,None];c=(C('#f0e2c6')*(1-k)[:,None]+C('#a8483c')*k[:,None])*ton;v=q.copy();v[:,1]=.42*k-.02;F=izgara(len(x),len(z));F=F[ok[F].all(1)];return ob(mesh('yuz',v,F[:,::-1],m,col=c))
        def renkli(v,D0,kik):return np.tile(C('#efe2c8'),(len(v),1))
        def yari(fn,kutu,m,ad):
            v,f=_ag(lambda P:np.maximum(fn(P),(0. if ad=='kik' else .45)-P[...,1]),kutu,h);D0=fn(v[:,None,:].astype(np.float32))[:,0];return ob(mesh(ad,v,f,m,col=renkli(v,D0,0) if ad!='kik' else None))
        km=vet('#fffaf0',.35,.35,.10,.15,1.6,.8);kk=mat('kik','#bfe6f2','#ffffff',.9,.12,ic=.26);kk.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1
        rr=lambda P,z:np.linalg.norm(P-np.array([0,0,z],np.float32),axis=-1);rho=lambda P:np.hypot(P[...,0],P[...,1])
        A=lambda P:_sm(rr(P,-RH)-5.,_kap(P,(0,0,-11.5),(0,0,-46),3.1,3.2),2.2)
        def Ak(P):r=rr(P,-RH);a=np.arccos(np.clip((P[...,2]+RH)/np.maximum(r,1e-3),-1,1));return np.maximum(r-(4.95+.65*(1-ss_(a,1.15,1.62))),4.9-r)
        B0=lambda P:_sm(_kap(P,(0,0,7.),(0,0,46),3.5,3.0),_el(P,(0,0,2.9),(5.1,5.1,4.3)),1.6)
        B=lambda P:np.maximum(B0(P),RP+.6-rr(P,-RP));Bk=lambda P:np.maximum(np.maximum(RP-rr(P,-RP),rr(P,-RP)-RP-.65),B0(P)+.05)
        o.a=yari(A,((-6.5,6.5),(-.6,6.5),(-30,1)),km,'kem');o.ak=yari(Ak,((-6.5,6.5),(-.6,6.5),(-8,1)),kk,'kik');o.b=yari(B,((-6.5,6.5),(-.6,6.5),(-4,30)),km,'kem');o.bk=yari(Bk,((-6.5,6.5),(-.6,6.5),(-4,3)),kk,'kik')
        o.ya=yuz_(A,-5.4,5.4,-28,.2,km);o.yb=yuz_(B,-5.6,5.6,-3,28,km);o.nz=120;o.na=40;o.z=np.linspace(-32,34,o.nz);o.al=np.linspace(0,math.pi,o.na);km_=mat('kps','#ff9a86','#ffe0d0',.9,.3,ic=.12,camsi=True,alfa=.35);o.kp=ob(mesh('kps',np.zeros((o.nz*o.na,3)),izgara(o.nz,o.na),km_));o.kp.visible_shadow=False
        o.kn=tek(np.zeros((o.nz,3))+np.linspace(0,1,o.nz)[:,None],.30,'kn',mat('kn','#ff8a78','#ffe8dc',.8,.3,ic=.22),9);o.kn2=tek(np.zeros((o.nz,3))+np.linspace(0,1,o.nz)[:,None],.30,'kn',o.kn.data.materials[0],9)
        o.nw=26;o.et=[];w=np.linspace(0,1,o.nw);o.em=vet('#ffc8b4',.4,.4,.08,.3,1.4,.6)
        for s in(1,-1):
            Z,W_=np.meshgrid(o.z,w,indexing='ij');q=np.c_[s*(6+3*W_).ravel(),0*Z.ravel(),Z.ravel()];n=np.clip((gur(q,.55,1.)+.5*gur(q,1.4,1.))*2.2+.3,0,1);dis=np.clip((W_.ravel()-.80)*6,0,1);c=(C('#b8464a')*(1-n)[:,None]+C('#f0b468')*n[:,None])*(1-dis)[:,None]+C('#e8a088')*dis[:,None];o.et.append((s,W_,c,ob(mesh('et',q,izgara(o.nz,o.nw),o.em,col=c))))
        a=o.al;Z,A_=np.meshgrid(o.z,a,indexing='ij');o.dr=ob(mesh('dr',np.c_[(9.3*np.cos(A_)).ravel(),(9.3*np.sin(A_)).ravel(),Z.ravel()],izgara(o.nz,o.na),et('der','#c97a60','#a85a48','#ffd0b8',.5,.4,ic=.05)))
        o.nx,o.nv=110,16;o.sm=mat('siv','#38a8ff','#dff6ff',1.2,.05,ic=.42,camsi=True,alfa=.42);o.sm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.s=ob(mesh('siv',np.zeros((o.nx*o.nv,3)),izgara(o.nx,o.nv),o.sm));o.s.visible_shadow=False
        o.bv,bf=kure(1,5);o.bn=1+gur(o.bv,1.6,.16);o.bs=ob(mesh('bos',o.bv,bf,kab_mat(.30,.42)));o.bs.visible_shadow=False;o.g=0;o.r=np.ones(o.nz)
    def alt(o,x):x=np.abs(x);return np.sqrt(np.maximum(RH**2-np.minimum(x,RH)**2,0))-RH
    def ust(o,x):x=np.abs(x);return o.g+np.sqrt(RP**2-np.minimum(x,4.7)**2)-RP+4.4*ss_(x,4.6,5.5)
    def rnd(o,g,rng,yan=.5):
        """sıvının içinde rastgele nokta (x oranı, yükseklik oranı, derinlik)"""
        return np.c_[rng.uniform(-1,1,g)*.98,rng.uniform(.12,.88,g),rng.uniform(-.35,.05,g)]
    def yer(o,Q,X=5.6):x=Q[:,0]*X;a,b=o.alt(x),o.ust(x);return np.c_[x,Q[:,2],a+(b-a)*Q[:,1]]
    def kare(o,g,t=0.,bos_=(0.,0.),sis=0.,kir=0.):
        o.g=g;o.b.location=o.bk.location=o.yb.location=(0,0,g);zk=np.array([-60,-15,-10.5,-6.5,-2,2+g,5.5+g,9+g,14,60]);rk=np.array([3.45,3.5,4.4,6.05,6.45,6.2,5.5,4.5,3.9,3.6]);r=np.interp(o.z,zk,rk);K_=np.exp(-np.linspace(-2,2,9)**2);r=np.convolve(np.pad(r,4,mode='edge'),K_/K_.sum(),'valid');s_=sis*np.exp(-((o.z+1)/6.5)**2);r=r+1.3*s_;o.r=r
        Z,A_=np.meshgrid(o.z,o.al,indexing='ij');R_=r[:,None];upd(o.kp,np.c_[(R_*np.cos(A_)).ravel(),(R_*np.sin(A_)).ravel(),Z.ravel()]);
        for s,k in((1,o.kn),(-1,o.kn2)):upd(k,boru([np.c_[s*r,0*r-.02,o.z]],np.full((1,o.nz),.28+.12*sis),9)[0])
        D_=9.3+2.2*s_
        for s,W_,c,e in o.et:
            X=r[:,None]+(D_-r)[:,None]*W_;upd(e,np.c_[s*X.ravel(),(.06-.25*np.sin(W_*math.pi)).ravel(),np.repeat(o.z,o.nw)])
            if kir:k=np.clip(kir*np.repeat(np.exp(-((o.z+1)/9)**2),o.nw),0,1)[:,None]*.75;renk_yaz(e,c*(1-k)+C('#ff2a1c')*k)
        upd(o.dr,np.c_[(D_[:,None]*np.cos(A_)).ravel(),(D_[:,None]*np.sin(A_)).ravel(),Z.ravel()])
        x=np.linspace(-1,1,o.nx)*(6.15+1.1*sis);v=np.linspace(0,1,o.nv);X,V=np.meshgrid(x,v,indexing='ij');a,b=o.alt(x)[:,None],o.ust(x)[:,None]+.8*sis*ss_(np.abs(x),5,6)[:,None];upd(o.s,np.c_[X.ravel(),(-.06-.42*np.sin(V*math.pi)**.7*(1+.12*np.sin(X*2.1+t*2.5))).ravel(),(a+(b-a)*V).ravel()])
        w,h=bos_;o.bs.hide_render=bool(w<.03)
        if w>=.03:
            q=o.bv*(o.bn*(1+.04*np.sin(t*7+o.bv[:,0]*5)))[:,None];x=q[:,0]*w;y=np.where(q[:,1]<0,q[:,1]*.75,q[:,1]*min(w,3.));ro=np.minimum(np.hypot(x,y),5.4);a,b=o.alt(ro),o.ust(ro);upd(o.bs,np.c_[x,y-.15,(a+b)/2+(b-a)/2*h*np.clip(q[:,2],-1,1)])
def karbon(n,ic=.7):
    """CO2: üç atomlu molekül"""
    v,f=kure(1,2);return Cok(n,np.concatenate([v*.62,v*.5+[.92,0,0],v*.5-[.92,0,0]]),np.concatenate([f+i*len(v) for i in range(3)]),mat('co2',GZ,'#ffffff',.8,.2,ic=ic))
def v1():
    """parmak çekilir, eklemde boşluk açılır, ses halkaları yayılır"""
    lens(34);fon(renk='#3a2060');isik(2.1,1.05);E=El(tel=False,ten=.5);B=ob(mesh('bs',*kure(1,4),kab_mat(.35,.7)));PR=ob(mesh('pr',*kure(1,3),parla_mat('#bfeaff',3.)));H=Halka(5);O=[okcuk() for _ in range(2)];[setattr(x,'visible_shadow',False) for x in(B,PR)]
    def kare(u,t):
        k=.18*ss(.05,.38,u)+.42*ss(.40,.43,u);CEK[2]=k;E.kare(.10,.35*ss(.1,.4,u),0.);p=MCP+[0,-.35,k*.5];a=ss(.40,.45,u);koy(B,p,(.95*a+1e-3,.8*a+1e-3,(.42+.05*math.sin(t*6))*a+1e-3));koy(PR,p+np.array([0,-1.3,0]),1.7*ss(.39,.42,u)*(1-ss(.43,.52,u))+1e-3);H.kare(p+np.array([0,-1.6,0]),(u-.41)*2.1,11)
        for i,o in enumerate(O):koy(o,(1.5+(i*2-1)*1.75,-1.6,11.+1.2*k+.5*math.sin(t*5)),.72*ss(.04,.12,u)*(1-ss(.5,.6,u)))
        kamera(lerp(62,34,ss(0,.55,u)),lerp(-.42,.12,u),lerp(.10,.03,u),(0,0,lerp(3.5,6.6,ss(0,.5,u))));anc('ek',p);anc('p',p)
    return kare
def v2():
    """eklemin içi: kıkırdak, sıvı, çözünmüş gaz"""
    lens(34);fon(renk='#123a6a');isik(1.7,1.05);E=Eklem();g=np.random.default_rng(3);n=120;Q=E.rnd(n,g);M=karbon(n,.9);f=g.random(n);e=g.uniform(0,6.28,(n,3))
    def kare(u,t):
        E.kare(.95+.05*math.sin(t*1.6),t);q=Q.copy();q[:,0]=np.clip(q[:,0]+.03*np.sin(t*1.3+f*30),-1,1);q[:,1]=np.clip(q[:,1]+.10*np.sin(t*1.7+f*50),.1,.9);M.kare(E.yer(q),.155*np.clip((ss(.52,.86,u)*1.5-f)*4,0,1)+1e-4,don(e+t*.9))
        kamera(lerp(66,37,ss(0,.62,u)),lerp(-.40,.10,u),lerp(.12,.03,u),(0,0,lerp(1.,-1.,u)));anc('kik',(2.6,-.3,E.alt(np.array([2.6]))[0]-.35));anc('siv',(-5.4,-.5,-1.2));anc('gaz',(1.2,-.4,.35))
    return kare
def v8():
    """yüzeyler direnir, sonra aniden ayrılır"""
    lens(34);fon(renk='#3a2060');isik(1.7,1.05);E=Eklem();O=[okcuk(L=6,r=.5) for _ in range(2)];PR=ob(mesh('pr',*kure(1,3),parla_mat('#dff4ff',2.6)));PR.visible_shadow=False;H=Halka(4,r=.008)
    def kare(u,t):
        ger=ss(.06,.46,u);k=ss(.49,.525,u);tit=.05*math.sin(t*46)*ger*(1-k);E.kare(.62+.16*ger+tit+.92*k-.08*math.sin((u-.52)*60)*math.exp(-(u-.52)*22)*(u>.52),t,(3.4*ss(.51,.58,u),.72*k))
        for i,o in enumerate(O):koy(o,((i*2-1)*7.6,-2.2,3.2+1.6*ger+1.4*k+.25*math.sin(t*6)),(.55+.35*ger)*ss(0,.08,u))
        koy(PR,(0,-2.2,.3),2.9*k*(1-ss(.53,.60,u))+1e-3);H.kare(np.array([0,-2.6,.2]),(u-.505)*2.3,12)
        kamera(lerp(46,37,ss(0,.45,u))-1.5*k,lerp(.30,-.16,u),lerp(.05,.02,u),(0,0,lerp(.5,0,u)));anc('ara',(3.2,-.4,E.alt(np.array([3.2]))[0]+.6));anc('ust',(-4.2,-.4,1.8))
    return kare
def v3():
    """basınç düşer, çözünmüş gaz ayrılıp boşluğu doldurur"""
    lens(34);fon(renk='#0a4470');isik(1.6,1.05);E=Eklem();g=np.random.default_rng(6);n=170;Q=E.rnd(n,g);M=karbon(n,1.);f=g.random(n);e=g.uniform(0,6.28,(n,3));ic=np.c_[g.normal(0,.27,n).clip(-.55,.55),g.uniform(.25,.75,n),g.uniform(-.7,-.1,n)];kb=Toplu(40,kab_mat(.30,.6),3);kq=np.c_[g.normal(0,.35,40).clip(-.7,.7),g.uniform(.3,.7,40),g.uniform(-.5,-.2,40)];kf=g.random(40)
    def kare(u,t):
        k=ss(.02,.36,u);E.kare(.70+.85*k,t,(3.7*ss(.40,.80,u),.84*ss(.38,.62,u)));w=np.clip((ss(.36,.84,u)*1.5-f)*2.2,0,1);w=(w*w*(3-2*w))[:,None];q=Q*(1-w)+ic*w;q[:,1]=np.clip(q[:,1]+.07*np.sin(t*2.6+f*50),.1,.9);M.kare(E.yer(q),.15+.03*w[:,0],don(e+t*(1+2*w)));a=np.clip((ss(.26,.44,u)*1.4-kf)*4,0,1)*(1-ss(.50,.62,u));kb.kare(E.yer(kq),(.12+.30*kf)*a+1e-4)
        kamera(lerp(40,31,ss(0,.7,u)),lerp(-.22,.20,u),lerp(.03,.08,u),(0,0,lerp(-.4,.1,u)));anc('bos',(0.,-.8,.75));anc('gaz',(-2.8,-.5,.1))
    return kare
def v4():
    """MR cihazında canlı izleme"""
    lens(34);fon(renk='#12465a');isik(2.4,1.05);E=El(tel=False,ten=.5);a=np.linspace(-.12,math.pi+.12,90);q=np.linspace(0,2*math.pi,40,endpoint=False);c,s=np.cos(q),np.sin(q);ku=lambda x:np.sign(x)*np.abs(x)**.45;rk=15.5+4.*ku(c);zk=4.5+8.*ku(s);A_,I=np.meshgrid(a,np.arange(40),indexing='ij');ob(mesh('mr',np.c_[(rk[I]*np.cos(A_)).ravel(),(rk[I]*np.sin(A_)).ravel(),zk[I].ravel()],izgara(90,40,True)[:,::-1],et('mr','#e6eef4','#cfdbe4','#ffffff',.5,.25,ic=.10,lek=.2,tb=.02)))
    sm=mat('ser','#38d8ff','#ffffff',.8,.2,ic=2.4)
    for z in(-1.6,10.6):tek(np.c_[11.35*np.cos(a),11.35*np.sin(a),0*a+z],.16,'ser',sm,8)
    T_=tek(np.c_[0*a,0*a,np.linspace(-1,1,90)],1.,'tar',mat('tar','#6ae8ff','#ffffff',1.,.1,ic=1.2,camsi=True,alfa=.10),60);T_.visible_shadow=False
    tm=mat('tup','#e8f4ff','#ffffff',1.4,.08,ic=.18,camsi=True,alfa=.22);TU=bos();z=np.linspace(0,1,30);J=_py(2,.10);tp=tek(np.array(J[1])+(np.array(J[3])-np.array(J[1]))*z[:,None]*1.12+[0,0,0],1.18,'tup',tm,26);kb=tek(_yolk([J[3]+np.array([0,0,.4]),J[3]+np.array([.2,-.4,5]),J[3]+np.array([.4,0,30])],40),.16,'kbl',et('kbl','#ffb020','#d88010','#fff0c0',.6,.35,ic=.12),10);tp.parent=kb.parent=TU;tp.visible_shadow=False
    B=ob(mesh('bs',*kure(1,4),kab_mat(.35,.7)));PR=ob(mesh('pr',*kure(1,3),parla_mat('#bfeaff',3.)));H=Halka(4);[setattr(x,'visible_shadow',False) for x in(B,PR)]
    def kare(u,t):
        k=.15*ss(.2,.52,u)+.42*ss(.55,.58,u);CEK[2]=k;TU.location=(0,0,k);E.kare(.10,.2,0.);p=MCP+[0,-.35,k*.5];a_=ss(.55,.59,u);koy(B,p,(.95*a_+1e-3,.8*a_+1e-3,.45*a_+1e-3));koy(PR,p+np.array([0,-1.3,0]),1.7*ss(.54,.57,u)*(1-ss(.585,.66,u))+1e-3);H.kare(p+np.array([0,-1.8,0]),(u-.56)*2.4,10);zz=4.5+7*math.sin(t*2.2);T_.location=(0,0,zz);T_.scale=(9.8,9.8,.10)
        kamera(lerp(88,34,ss(.08,.58,u)),lerp(.42,.06,u),lerp(.30,.08,u),(0,0,lerp(3.,6.6,ss(.1,.55,u))));anc('mr',(-13,-1.,9));anc('ek',p)
    return kare
def v5():
    """boşluk çökmeye başlar, ses çıkar, küçük kabarcık kalır"""
    lens(34);fon(renk='#3a2060');isik(1.6,1.05);E=Eklem();H=Halka(6,'#ffd86a',.007);PR=ob(mesh('pr',*kure(1,3),parla_mat('#ffe08a',2.6)));PR.visible_shadow=False;g=np.random.default_rng(6);n=60;ic=np.c_[g.normal(0,.27,n).clip(-.5,.5),g.uniform(.3,.7,n),g.uniform(-.6,-.1,n)];M=karbon(n,1.);f=g.random(n);e=g.uniform(0,6.28,(n,3))
    def kare(u,t):
        c=ss(.42,.52,u);y=math.exp(-max(0,u-.52)*14)*math.sin(max(0,u-.52)*70)*.10;w=3.8*(1-.56*c+y);E.kare(1.52-.10*c,t,(w,.86*(1-.30*c+y)));q=ic.copy();q[:,0]*=w/3.8;q[:,1]=np.clip(q[:,1]+.07*np.sin(t*2.6+f*50),.2,.8);M.kare(E.yer(q),.15,don(e+t*2));koy(PR,(0,-2.,.4),2.7*ss(.43,.46,u)*(1-ss(.47,.56,u))+1e-3);H.kare(np.array([0,-2.4,.3]),(u-.44)*2.0,12)
        kamera(lerp(31,39,ss(.30,.60,u))-4*ss(.7,1,u),lerp(.28,-.12,u),lerp(.08,.02,u),(0,0,.2));anc('bos',(0.,-.8,.75));anc('kab',(1.2,-.8,.6))
    return kare
def v9():
    """yirmi dakika: gaz yeniden çözünür, aralık kapanır"""
    lens(34);fon(renk='#0a4470');isik(1.7,1.05);E=Eklem();g=np.random.default_rng(8);n=110;Q=E.rnd(n,g);ic=np.c_[g.normal(0,.16,n).clip(-.3,.3),g.uniform(.3,.7,n),g.uniform(-.6,-.1,n)];M=karbon(n,1.);f=g.random(n);e=g.uniform(0,6.28,(n,3));v,fc=kure(1,2);b=v*[.10,.10,.42];S0=Cok(60,b,fc,mat('t0','#4a7ea0','#bfe0f0',.5,.3,ic=.12));S1=Cok(60,b*1.5,fc,mat('t1','#ffd23a','#ffffff',.7,.2,ic=1.8));a=np.arange(60)*2*math.pi/60;MR=np.array([0,-3.6,-.4]);P=MR+np.c_[7.6*np.sin(a),0*a,7.6*np.cos(a)];Rm=np.zeros((60,3,3));Rm[:,0,0]=np.cos(a);Rm[:,0,2]=np.sin(a);Rm[:,2,0]=-np.sin(a);Rm[:,2,2]=np.cos(a);Rm[:,1,1]=1;IB=ob(mesh('ib',*kure(1,3),parla_mat('#ffd84a',3.)));IB.visible_shadow=False
    def kare(u,t):
        k=ss(.08,.90,u);w=np.clip((k*1.5-f)*2,0,1)[:,None];E.kare(1.35-.62*k,t,(1.75*(1-k)**.7,.6*(1-k)**.4));q=ic*(1-w)+Q*w;q[:,1]=np.clip(q[:,1]+.08*np.sin(t*2+f*50),.12,.88);M.kare(E.yer(q),.15,don(e+t));y=(np.arange(60)<20*k+1e-6)*1.;s=1+.35*(np.arange(60)%5==0);S0.kare(P,s);S1.kare(P+[0,-.1,0],s*y+1e-4,Rm);S0.kare(P,s,Rm);an=2*math.pi*k/3;koy(IB,MR+np.array([7.6*math.sin(an),-.5,7.6*math.cos(an)]),.95)
        kamera(lerp(46,42,u),lerp(-.14,.12,u),.02,(0,0,-.4));anc('saat',MR+np.array([0,0,7.6]));anc('kab',(0,-.8,.5))
    return kare
def onkol(G):
    """sinyal ön kola iner; kaslar kasılır, kirişler parmakları çeker"""
    om=_yolk(G.OM,160);j=int(np.argmin(np.abs(om[:,2]-67)));kl=_yolk(G.kol,160);z=int(np.argmin(np.abs(kl[:,2]-31)));SY=np.concatenate([[[0,0,84.]],om[:j],kl[:z]]);l_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(SY,axis=0),axis=1))];A_=Akis([np.stack([np.interp(np.linspace(0,l_[-1],160),l_,SY[:,c]) for c in range(3)],1)],'#fff08a',150,.62,.6,2.6,5);K=60;q=np.linspace(0,1,K);PP=[];CC=[]
    for i,(y,l,ox,oy) in enumerate(((-5.2,-1.2,-.9,-1.5),(-3.6,-2.2,.8,-1.7),(-2.,-1.6,1.7,-.2),(-.5,.2,.9,1.3),(-3.,-2.,-1.3,.6))):PP.append(_yolk([(23.6+ox*.5,1+oy*.6,38),(25.+ox,-.2+oy,31),(26.9+ox*.7,-1.2+oy*.7,23),(28.8+ox*.2,-2.3+.22*(y+3),15),(30.2,y*.86,7),(31.1,y,l+1.5)],K))
    yr=lambda c:np.stack([.17+(1.02+.36*c)*np.exp(-np.abs((q-.20)/(.135-.02*c))**2.6)*np.clip(q/.04+.2,0,1) for _ in PP]);v,f=boru(np.array(PP),yr(0.),14);w=np.tile(np.repeat(q,14),5);s=1-.22*(np.sin(np.tile(np.arange(14),K*5)*2*math.pi/14*5)>.3);b=(1-ss_(w,.32,.42))[:,None];c=(C('#d0343a')*b+C('#fff0dc')*(1-b))*s[:,None];m=vet('#ffb09a',.5,.26,.16,.15,1.2,.9);o=ob(mesh('kas',v,f,m,col=c));HL=ob(mesh('hl',*kure(1,3),parla_mat('#ffb02a',1.2)));HL.visible_shadow=False
    def kare(u,t,G):
        A_.kare(t,1. if u>.06 else 0.,.6,bas=ss(.06,.46,u),olc=.9);k=ss(.46,.56,u)*(.6+.4*math.sin(t*4));P=np.array(PP);P[:,:,2]+=.7*k*np.clip((q-.3)*3,0,1);upd(o,boru(P,yr(k),14)[0]);koy(HL,(25.4,-1.6,30),4.2*k*.8+1e-3)
    return kare
def v11():return govde_sahne([(0,'beyin'),(.10,'beyin'),(.30,(80,-.05,.04,(8,0,64))),(.52,(62,.42,.03,(25,0,28))),(.74,(50,.62,.03,(27,-1,22))),(1,(44,.80,.03,(28.5,-2,12)))],parla={'beyin':[(0,.4),(.06,1.),(.25,.2)],'omurilik':[(.08,0),(.2,.7),(.5,.2)]},capa={'kas':(25.4,-3.4,30),'kir':(29.4,-3.6,12)},ek=onkol)
def karb(G):
    """atık CO2 akciğerden çıkar"""
    n=60;g=np.random.default_rng(4);M=karbon(n,1.);f=g.random(n);e=g.uniform(0,6.28,(n,3));Y=[_yolk([(s*7,-3,54),(s*3,-1.5,59),(0,-2,64),(0,-3,74),(0,-10,77.5),(0,-17,79)],100) for s in(1,-1)];d=g.normal(0,.5,(n,3))
    def kare(u,t,G):q=(f+t*.32)%1;P=np.array([Y[i%2][int(a*99)] for i,a in enumerate(q)])+d*(1+2*ss_(q,.8,1.))[:,None];M.kare(P,.62*(u>.7)*np.clip((ss(.70,.86,u)*1.3-q)*5,0,1)*np.minimum(1,(1-q)*8)+1e-4,don(e+t*2))
    return kare
def v12():return govde_sahne([(0,'kalp'),(.10,'kalp'),(.30,(56,.45,.04,(26,-1,20))),(.46,(40,.62,.05,(29.5,-3,6))),(.62,(42,.55,.05,(29,-3,8))),(.80,(78,-.05,.04,(2,0,56))),(1,(70,-.30,.04,(0,-3,62)))],akis=[('kalp','el','#ff4a4a',.02,.34,110),('el','akciger',GZ,.52,.76,110)],parla={'kalp':[(0,.7),(.3,.2)],'akciger':[(.6,0),(.8,.9)]},nabiz=(1.3,),nefes=(.35,),capa={'parmak':(31,-4.6,1.)},ek=karb)
KU=np.array([5.4,.6,80.6])
def kulak(G):
    """ses halkaları kulağa, salyangozda tüylü hücreler, sinyal beyne"""
    H=[];a=np.linspace(0,2*math.pi,60);hm=mat('hk','#9fe8ff','#ffffff',.8,.2,ic=1.8)
    for _ in range(9):h=tek(np.c_[np.cos(a),np.sin(a),0*a],.10,'hk',hm,7);h.visible_shadow=False;H.append(h)
    Y=_yolk([(31,-6,2),(27,-12,34),(19,-9,66),(12,-2,79),(8.4,.4,80.6)],160);q=np.linspace(0,1,130);an=q*2*math.pi*2.6;R=2.15*(1-.82*q);SP=np.c_[KU[0]+.95*q,KU[1]+R*np.cos(an),KU[2]+R*np.sin(an)];tek(SP,.50*(1-.55*q),'kok',mat('kok','#ffb8a0','#fff0e4',1.,.15,ic=.16,camsi=True,alfa=.20),18).visible_shadow=False
    n=70;i=np.linspace(4,122,n).astype(int);rd=SP[i]-np.c_[SP[i][:,:1],np.full((n,1),KU[1]),np.full((n,1),KU[2])];rd/=np.linalg.norm(rd,axis=1)[:,None];TL=Toplu(n,mat('th','#ffd23a','#fff8d0',.8,.2,ic=.5),2);PL=Toplu(n,parla_mat('#ffe04a',2.4),2);dl=[];
    for k,d in zip(i,rd):
        r=.50*(1-.55*q[k])
        for w in(-.05,.05):dl.append(np.array([SP[k]+d*(-r*.35)+[r*.2,0,w],SP[k]+d*(r*.05)+[r*.45,0,w*1.6],SP[k]+d*(r*.35)+[r*.6,0,w*2.]]))
    v,f=boru(np.array(dl),np.array([.030,.024,.012])[None].repeat(len(dl),0),6);ob(mesh('tuy',v,f,mat('ty','#fff0b0','#ffffff',.6,.2,ic=.9)));S_=Akis([_yolk([KU,(3.4,2.4,80.8),(1.2,2.6,82.5),(2.5,1.,85),(5.2,0,85.6)],160)],'#fff08a',60,.34,.5,2.6,5)
    def kare(u,t,G):
        for k,h in enumerate(H):
            w=(k/9+t*.55)%1;d=Y[min(159,int(w*159)+1)]-Y[int(w*158)];koy(h,Y[int(w*159)],(1.4+3.2*math.sin(w*math.pi))*(1-.5*w)*(u<.46)*(1 if w<ss(-.1,.22,u) else 0)+1e-3,yon(d))
        w=np.exp(-((np.linspace(0,1,n)-((t*.9)%1.3))/.10)**2)*ss(.28,.36,u);TL.kare(SP[i]-rd*.12,.085*(1+.4*w));PL.kare(SP[i]-rd*.08,.34*w+1e-4);S_.kare(t,1. if u>.46 else 0.,.6,bas=ss(.46,.62,u),olc=.6)
    return kare
def v13():return govde_sahne([(0,(150,.10,.03,(14,0,38))),(.16,(74,.45,.03,(9,0,74))),(.32,(15,1.20,.04,(5.6,.6,80.8))),(.50,(14,1.05,.03,(5.4,.6,81))),(.70,(44,.55,.08,(0,0,84))),(1,(52,-.15,.08,(0,0,83)))],parla={'beyin':[(.52,0),(.68,1.),(1,.6)],'hipotalamus':[(.70,0),(.85,1.6)]},capa={'kulak':(8.6,-.6,80.5),'tuy':tuple(KU+[1.,-1.2,1.3])},ek=kulak)
def v6():
    """215 kişi; sonra parmağın bükülmesi"""
    lens(34);fon(renk='#12465a');isik(2.2,1.05);v,f=kure(1,3);bd=v*[.36,.26,.46];bd[:,2]=np.where(bd[:,2]<-.2,-.2+(bd[:,2]+.2)*2.2,bd[:,2]);g=np.random.default_rng(2);kv=np.concatenate([v*.25+[0,0,.78],bd]);kf=np.concatenate([f,f+len(v)]);i=np.arange(215);P=np.c_[(i%11-5)*1.12+.14*np.sin(i*7),0*i,13.2-(i//11)*1.52];P[209:,0]+=2.8;sec=np.zeros(215,bool);sec[g.permutation(215)[:43]]=True;K1=Cok(int((~sec).sum()),kv,kf,mat('k1','#4ab8e8','#e8faff',.8,.3,ic=.25));K2=Cok(43,kv,kf,mat('k2','#ffb02a','#fff4d8',.8,.3,ic=.55));f_=g.random(215)
    n0=set(S.collection.objects);E=El(tel=False,ten=.5);EO=[o for o in S.collection.objects if o not in n0];PR=ob(mesh('pr',*kure(1,3),parla_mat('#ffd84a',2.2)));PR.visible_shadow=False
    def kare(u,t):
        b=u<.56
        for o in EO+[PR]:o.hide_render=b
        K1.o.hide_render=K2.o.hide_render=not b
        if b:
            k=np.clip((ss(.02,.30,u)*1.4-f_)*4,0,1)*.74;Q=P+np.c_[0*i,0*i,.07*np.sin(t*4+i)];K1.kare(Q[~sec],k[~sec]+1e-4);K2.kare(Q[sec],k[sec]*(1+.14*ss(.32,.40,u))+1e-4);kamera(lerp(58,48,u/.56),lerp(-.30,.16,u/.56),.05,(0,0,-1.));anc('kisi',(0,0,14.5))
        else:
            w=(u-.56)/.44;k=.30*ss(.05,.35,w)+.12*ss(.55,.72,w);BUK[:]=[k,k*.10,0,0];BUK[0]=k;CEK[0]=0;E.kare(.14,.3*k,0.);J=parmak_yol(0,.14);koy(PR,J[0]+np.array([-.3,-1.1,0]),1.1*ss(.40,.46,w)*(1-ss(.50,.62,w))+1e-3)
            kamera(lerp(48,40,w),lerp(-1.18,-.90,w),.05,(-1,-1.5,lerp(7,8,w)));anc('ek',J[0])
    return kare
def v7():
    """ağrısız eklem sakin; ağrılı eklem şişer, kızarır"""
    lens(34);fon(renk='#3a1230');isik(1.8,1.05);E=Eklem();PR=ob(mesh('pr',*kure(1,3),parla_mat('#ff3a24',.8)));PR.visible_shadow=False;H=Halka(4,'#ff6a4a',.007);g=np.random.default_rng(3);n=46;Q=E.rnd(n,g);AK=[(ob(al_mesh(.55)),i) for i in range(1)] if 0 else [];MK=Toplu(n,mat('bk','#f4f0ff','#ffffff',.9,.3,ic=.45),3);f=g.random(n)
    def kare(u,t):
        k=ss(.44,.72,u);E.kare(.95+.35*k,t,sis=k*(1+.06*math.sin(t*6)),kir=k);w=np.clip((ss(.50,.86,u)*1.5-f)*3,0,1);q=Q.copy();q[:,0]=np.sign(q[:,0])*(.55+.55*np.abs(q[:,0]))*1.02;q[:,1]=np.clip(q[:,1]+.12*np.sin(t*1.6+f*40),.12,.88);MK.kare(E.yer(q),.27*w+1e-4);koy(PR,(0,-2.6,-.6),(4.6+.5*math.sin(t*6))*k+1e-3);H.kare(np.array([0,-3.2,-.6]),((t*.55)%1.5) if u>.55 else -1,12)
        kamera(lerp(38,50,ss(.2,.8,u)),lerp(-.20,.18,u),.04,(0,0,-.5));anc('ek',(0,-.5,.4));anc('sis',(7.2,-.4,-1.))
    return kare
exec(RUN)
