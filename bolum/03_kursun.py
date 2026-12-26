import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
def kovuk(Rf,x0=.9,lam=3.2):
    """z eksenli boşluk: Rf(z) yarıçap; kesit yüzünde yarım boru açar"""
    def fn(v):
        w=v.copy();rho=np.hypot(v[:,0],np.maximum(v[:,1],0));R_=Rf(v[:,2]);k=np.clip(R_/x0,0,1);ic=rho<x0;a=np.arctan2(v[:,0],np.maximum(v[:,1],0)+1e-4);ust=v[:,2]>-.35
        rd=rho+(R_-x0*k)*np.exp(-np.maximum(rho-x0,0)/lam);q=rho/x0*math.pi/2;s=np.sign(v[:,0]);on=np.abs(v[:,1])<1.6
        xi=s*(R_*np.sin(q)*k+np.abs(v[:,0])*(1-k));yi=v[:,1]+R_*np.cos(q)*k
        w[:,0]=np.where(ic,xi,rd*np.sin(a));yo=np.where(v[:,1]>1.6,rd*np.cos(a),v[:,1]);w[:,1]=np.where(ic,yi,yo);w[:,2]=np.where(ic&ust,v[:,2]-.8*k*(1-rho/x0),v[:,2]+.25*k*np.exp(-((rho-R_)/1.2)**2)*ust);return w
    return fn
def mermi(r=.85,L_=3.1):
    a=np.linspace(0,2*math.pi,56,endpoint=False);q=np.linspace(0,1,22);pr=[(0,L_)]+[(r*.93,L_),(r,L_-.08)]+[(r,L_*.55),(r*.9,L_*.53),(r*.9,L_*.50),(r,L_*.48)]+[(r*math.cos(w*math.pi/2)**.72,L_*.45*(1-math.sin(w*math.pi/2))) for w in q];v=np.array([(x*math.cos(b),x*math.sin(b),z-L_*.5) for x,z in pr for b in a])
    m=mat('mermi','#c9743a','#ffe0b8',1.,.24,ic=.16);P=m.node_tree.nodes['P'];P.inputs['Metallic'].default_value=.45;P.inputs['Coat Weight'].default_value=.6;return ob(mesh('mermi',v,izgara(len(pr),56,True),m))
def bn(g=1.):
    lens(34);fon();isik(2.1,1.);return Blok(yogun=g),mermi()
class Kiy:
    """ezilen dokudan saçılan parçacıklar"""
    def __init__(o,n=130,r=.13):
        g=np.random.default_rng(4);m=[mesh('ky%d'%i,*kure(r,2),mat('ky%d'%i,c_,'#ffd0c0',.5,.3,ic=.08)) for i,c_ in enumerate(('#d8303a','#e88a80','#efb245'))];o.q=[(ob(m[int(g.integers(3))]),g.random(),g.uniform(0,6.28),g.uniform(.4,1.),g.uniform(.5,1.4)) for _ in range(n)]
    def kare(o,zf,Rf,omur=5.):
        """zf: mermi z'si (aşağı iner)"""
        for m,f,a,r,s in o.q:
            z=-29*f;d=z-zf
            if 0<d<omur and z<-.2:k=d/omur;R_=float(Rf(np.array([z]))[0]);m.location=(R_*r*math.cos(a)*(.4+.6*k),-.25+abs(R_*r*math.sin(a))*.5-.5*(1-k),z+1.5*k);m.scale=(s*min(1,d*2)*(1-k)**.5+1e-3,)*3
            else:m.scale=(1e-4,)*3
def v1():
    """ağır çekim giriş + geniş boşluk"""
    b,m=bn();K_=Kiy()
    def kare(u,t):
        zf=lerp(20,2.4,u/.30) if u<.30 else lerp(2.4,-36,ss(.28,.95,u)**1.05);Rf=lambda z:np.where(z>zf,.8+3.1*np.clip((z-zf)/6,0,1)*np.exp(-((z-zf-7)/9)**2)*(z<1),.0);b.kur(kovuk(Rf));m.location=(0,-.25,zf);m.rotation_euler=(0,0,t*9);K_.kare(zf,Rf)
        kamera(lerp(64,72,ss(.2,1,u)),lerp(-.18,.14,u),lerp(.34,.24,u),(0,1,lerp(2,-9,ss(.15,.8,u))))
    return kare
def v2():
    """yakın: ezilen dar yol"""
    b,m=bn();K_=Kiy(260,.10)
    def kare(u,t):
        zf=lerp(-3.5,-24,u);Rf=lambda z:np.where(z>zf,1.0+.14*np.sin(z*2.1),np.where(z>zf-1.3,.85*np.clip((z-zf+1.3)/1.3,0,1)**.5,0.));b.kur(kovuk(Rf));m.location=(0,-.25,zf);m.rotation_euler=(0,0,t*7);K_.kare(zf,Rf,7.)
        kamera(lerp(34,40,u),lerp(-.20,.18,u),.14,(0,0,lerp(-4.5,-18.5,ss(0,1,u))));anc('yol',(0,.2,min(-1.,zf+6)));anc('mer',(.3,-.9,zf))
    return kare
def v3():
    """geçici boşluk açılır, kapanır, titreşir"""
    b,m=bn()
    def kare(u,t):
        zf=lerp(-6,-60,ss(.0,.20,u));g=ss(.06,.40,u)*(1-ss(.52,.74,u));son=.60+.55*math.sin((u-.74)*46)*math.exp(-max(0,u-.74)*15)*(u>.74)
        Rf=lambda z:np.where(z>zf,np.maximum(.6,son)+6.0*g*np.exp(-((z+15.5)/8.5)**2),0.)*(z<.5);b.kur(kovuk(Rf,lam=4.2));m.location=(0,-.25,zf);m.hide_render=bool(zf<-34)
        kamera(lerp(58,70,ss(0,.45,u)),lerp(.18,-.12,u),lerp(.20,.26,u),(0,0,-12));anc('bos',(5.0,.5,-15.5));anc('kal',(0,.3,-15))
    return kare
def v4():
    """kas lifleri gerilir ve geri döner"""
    b,m=bn();m.hide_render=True
    def kare(u,t):
        a=0
        for u0 in(.12,.52):a+=ss(u0,u0+.13,u)*(1-ss(u0+.17,u0+.33,u))+.10*math.sin((u-u0-.33)*60)*math.exp(-max(0,u-u0-.33)*22)*(u>u0+.33)
        Rf=lambda z:np.maximum(.42+4.6*a*np.exp(-((z+23)/5.5)**2),.0);b.kur(kovuk(Rf,lam=3.8));kamera(lerp(44,38,u),lerp(-.22,.16,u),.10,(0,0,-22.5));anc('lif',(4.8,-.2,-24.2))
    return kare
def v5():
    """karaciğer: aynı gerilmede çatlar (kalıcı yarıklar)"""
    lens(34);fon();isik(1.9,1.);g=np.random.default_rng(6);nx,nz=300,420;x=np.linspace(-19,19,nx);z=np.linspace(-26,26,nz);X,Z=np.meshgrid(x,z,indexing='ij');A_=np.arctan2(Z,X);R_=np.hypot(X,Z);v=np.c_[X.ravel(),0*X.ravel(),Z.ravel()]
    KL=[(q+g.normal(0,.13),g.uniform(9,19)) for q in np.arange(-math.pi,math.pi,2*math.pi/9)];D=np.full(X.shape,9.);GEN=np.zeros(X.shape)
    for q,L_ in KL:
        s=X*math.cos(q)+Z*math.sin(q);e=-X*math.sin(q)+Z*math.cos(q)+.9*np.sin(s*.55+q*3)*np.clip(s/6,0,1)+.35*np.sin(s*1.7+q);w=np.where((s>0)&(s<L_),1.25*(1-s/L_)**.7,0);D=np.minimum(D,np.where(w>0,np.abs(e)/np.maximum(w,.05),9));GEN=np.maximum(GEN,w*np.exp(-(e/3)**2))
    dx=gur(v,.10,1.6)+gur(v,.45,.22)+gur(v,1.4,.05);c0,c1,c2=C('#a33c32'),C('#7a2424'),C('#d02a3a');kk=np.clip(.5+gur(v,.28,.9),0,1)[:,None];ana=c0*kk+c1*(1-kk);lob=np.abs(gur(v,.8,1.));ana=ana*(.8+.5*np.clip(lob,0,.4)[:,None]);d_=D.ravel();o=Par('kc',v,izgara(nx,nz)[:,::-1].copy(),vet('#ff9a88',.12,.26,.06,.20,1.6,1.),ana);m=mermi(1.0,3.6);m.rotation_euler=(math.pi/2,0,0);dm=mesh('dm',*kure(.20,2),mat('dm','#d8202c','#ff9a90',.7,.2,ic=.12));DR=[(ob(dm),KL[int(g.integers(len(KL)))],g.random(),g.random()) for _ in range(90)]
    def kare(u,t):
        g_=ss(.20,.30,u);ger=g_*(1-ss(.34,.52,u));ac=ss(.24,.42,u);yy_=lerp(-42,26,ss(.02,.36,u));m.location=(0,yy_,0);delik=np.exp(-(R_.ravel()/1.5)**4)*ss(.17,.22,u);w=v.copy();it=3.6*ger*np.exp(-R_.ravel()/9)*np.clip(R_.ravel()/2,0,1)+.55*ac*GEN.ravel();w[:,0]+=it*np.cos(A_.ravel());w[:,2]+=it*np.sin(A_.ravel())
        yar=np.clip((1-d_)*2.6,0,1)*ac;w[:,1]=dx-2.6*yar*-1+5*delik-1.4*ger*np.exp(-(R_.ravel()/8)**2);upd(o.o,w);q=np.clip(yar*3.2+delik*1.5,0,1)[:,None];o.renk(ana*(1-q)+c2*.42*q)
        for b_,(q_,L_),f,h in DR:s=L_*f*.8+1;k=(h+t*.35)%1;b_.location=(s*math.cos(q_)+.3*math.sin(h*30),.6-1.6*k,s*math.sin(q_)-2.5*k*k);b_.scale=(ac*(1-k)*min(1,k*5)*(.6+h)+1e-3,)*3
        kamera(lerp(66,56,u),lerp(-.34,.24,u),lerp(.16,.08,u),(0,0,0));anc('yar',(6.5*math.cos(KL[5][0]),0,6.5*math.sin(KL[5][0])))
    return kare
def v6():
    """mermi yan döner, yol genişler"""
    b,m=bn();K_=Kiy(300,.14)
    def kare(u,t):
        zf=lerp(-1,-27,ss(0,.92,u));don=lambda z:ss_(-z,9.,17.);Rf=lambda z:np.where(z>zf,.9+2.6*don(z)*np.clip((z-zf)/2.5+.35,0,1),0.);b.kur(kovuk(Rf));m.location=(0,-.35,zf);m.rotation_euler=(0,1.45*float(don(np.array([zf]))[0]),0);K_.kare(zf,Rf,7.)
        kamera(lerp(42,54,u),lerp(.16,-.18,u),.12,(0,0,lerp(-7,-15,ss(0,.8,u))));anc('mer',(0,-1,zf));anc('gen',(2.6,0,-16))
    return kare
def v7():
    """gazlı bezle baskı: sızıntı durur"""
    b,m=bn();m.hide_render=True;g=np.random.default_rng(3);me=ALY(.26);R_=[(ob(me),g.random(),g.uniform(-1,1),g.uniform(0,6.28,3),g.uniform(.6,1.5)) for _ in range(170)]
    n=46;x=np.linspace(-6.5,6.5,n);y=np.linspace(-1.2,10,n);X,Y=np.meshgrid(x,y,indexing='ij');V_=[];
    for k,s in((0,1),(1,-1)):V_.append(np.c_[X.ravel(),Y.ravel(),(1.5 if k==0 else 0)+.10*np.sin(X.ravel()*5)*np.sin(Y.ravel()*5)*s])
    f=izgara(n,n);nn=n*n;ke=[i*n for i in range(n)]+[(n-1)*n+j for j in range(n)]+[i*n+n-1 for i in range(n)][::-1]+[j for j in range(n)][::-1];yf=[(a,b_,b_+nn,a+nn) for a,b_ in zip(ke[:-1],ke[1:])];bz=ob(mesh('bez',np.concatenate(V_),np.r_[f,f[:,::-1]+nn,np.array(yf)],et('bez','#f6f1e8','#d9d2c6','#ffffff',.4,.7,ic=.06,lek=2.,tb=.5,to=5.,coat=0)))
    def kare(u,t):
        p=ss(.12,.38,u);ez=ezme(p*.72,R=4.2,der=2.0,lam=9.,yan=.6);kv=kovuk(lambda z:np.where(z>-20,.62*(1-.93*p),0.)*np.ones(len(z)));b.kur(lambda v:ez(kv(v)));bz.location=(0,0,lerp(15,.02,p)-1.42*p);ak=1-ss(.24,.50,u)
        for o,f_,dx,r,s in R_:
            k=(f_+t*.5)%1;z=lerp(-15,.4,min(1,k*1.25));x=.35*dx if k<.8 else dx*(k-.8)*16;o.location=(x,-.5,z+.1*(k>.8));o.rotation_euler=r+t;o.scale=(s*min(1,k*6)*(ak if f_>.0 else 0)+1e-3,)*3
        kamera(lerp(50,62,u),lerp(-.18,.14,u),lerp(.34,.28,u),(0,2,-3));anc('bez',(3,-1.2,-.2))
    return kare
exec(RUN)
