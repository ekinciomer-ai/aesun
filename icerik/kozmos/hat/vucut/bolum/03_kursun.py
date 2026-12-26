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
def v8():
    """mermi kemiğe çarpar; parçalar ikinci mermi gibi saçılır"""
    lens(34);fon();isik(1.9,1.);g=np.random.default_rng(31);RD,RI,HB=4.6,2.7,32.;q=np.linspace(-1,1,22);n=230;x=g.uniform(-24,24,n);P=np.stack([x[:,None]+1.*np.sin(q*2.4+x[:,None]*.2),g.uniform(6.5,15,n)[:,None]+0*q,q*42+g.uniform(-4,4,n)[:,None]],-1);v,f=tupler(P,g.uniform(.7,1.4,n),9);ob(mesh('ks',v,f,et('ks','#b8343c','#7a1a26','#ff9a88',.4,.32,ic=.045,lek=.5,tb=.25,to=1.2)))
    mk=et('kemik','#f6e6c8','#e2ba90','#fff8e8',.45,.36,ic=.09,lek=.35,dol=.5,dkal=.018,tb=.28,to=1.5,coat=.5);NA,NZ=9,11;zk=np.linspace(-9.5,9.5,NZ+1);ja=g.normal(0,.15,(NA,NZ+1));jz=g.normal(0,.42,(NA,NZ+1));jz[:,[0,-1]]*=1.6;PC=[]
    def kose(i,j):i%=NA;return 2*math.pi*i/NA+ja[i,j]
    m=7
    for i in range(NA):
        for j in range(NZ):
            a=np.array([[kose(i,j),kose(i,j+1)],[kose(i+1,j),kose(i+1,j+1)]]);a[1]+=2*math.pi*(i+1==NA);z=np.array([[zk[j]+jz[i,j],zk[j+1]+jz[i,j+1]],[zk[j]+jz[(i+1)%NA,j],zk[j+1]+jz[(i+1)%NA,j+1]]]);U_,V0=np.meshgrid(np.linspace(0,1,m),np.linspace(0,1,m),indexing='ij');bl=lambda M:M[0,0]*(1-U_)*(1-V0)+M[1,0]*U_*(1-V0)+M[0,1]*(1-U_)*V0+M[1,1]*U_*V0
            A_,Z=bl(a),bl(z);d=np.stack([RD*np.cos(A_),RD*np.sin(A_),Z],-1).reshape(-1,3);e=np.stack([RI*np.cos(A_),RI*np.sin(A_),Z],-1).reshape(-1,3);c_=(d.mean(0)+e.mean(0))/2;V_=np.r_[d,e]-c_;F=[tuple(r) for r in izgara(m,m)]+[tuple(r[::-1]+m*m) for r in izgara(m,m)];ke=[k*m for k in range(m)]+[(m-1)*m+k for k in range(1,m)]+[k*m+m-1 for k in range(m-2,-1,-1)]+[k for k in range(m-2,0,-1)]
            for p,r in zip(ke,ke[1:]+ke[:1]):F.append((p,r,r+m*m,p+m*m))
            o=ob(mesh('prc',V_,F,mk,smooth=False),c_);yon=c_-np.array([-6,-1.5,0]);yon=yon/np.linalg.norm(yon);uz=math.exp(-(c_[2]/4.6)**2);PC.append((o,c_,yon+g.normal(0,.28,3)*[1,.5,1],uz*g.uniform(.6,1.4),g.normal(0,1,3)*uz))
    a=np.linspace(0,2*math.pi,70,endpoint=False);zz=np.linspace(0,HB,30)
    for s in(1,-1):
        kn=np.interp(a,[2*math.pi*i/NA+ja[i,-1 if s>0 else 0] for i in range(NA)],[9.5+s*jz[i,-1 if s>0 else 0] for i in range(NA)],period=2*math.pi)
        for r_,t_ in((RD,False),(RI,True)):V_=np.stack([np.tile(r_*np.cos(a),(30,1)),np.tile(r_*np.sin(a),(30,1)),s*(kn[None]+zz[:,None])],-1).reshape(-1,3);F=izgara(30,70,True);ob(mesh('kem',V_,F if (s>0)^t_ else F[:,::-1].copy(),mk))
    zz=np.linspace(-14,14,90);tum=ob(mesh('kem',np.stack([np.tile(RD*1.004*np.cos(a),(90,1)),np.tile(RD*1.004*np.sin(a),(90,1)),np.repeat(zz[:,None],70,1)],-1).reshape(-1,3),izgara(90,70,True),mk))
    mr=mermi(1.0,3.6);mr.rotation_euler=(0,-math.pi/2,0);kr=[mesh('kiy%d'%i,*kure(.20,1),mat('kiy%d'%i,c_,'#ffffff',.5,.4,ic=.14),smooth=False) for i,c_ in enumerate(('#fff0d0','#e8404a','#ffd8b0'))];KR=[(ob(kr[i%3]),g.uniform(-1,1,3),g.uniform(.5,1.6),g.random()) for i in range(260)];pl=ob(mesh('parla',*kure(3.2,3),parla_mat('#ffd9a0')),(-RD,-1.,0))
    def kare(u,t):
        T0=.27;tum.hide_render=bool(u>=T0);x=lerp(-34,-RD-1.4,(u/T0)) if u<T0 else lerp(-RD-1.4,9,1-math.exp(-(u-T0)*7));mr.location=(x,-1.5*ss(T0,1,u)-.6,0);mr.rotation_euler=(t*6 if u<T0 else 0,-math.pi/2+1.3*(1-math.exp(-max(0,u-T0)*4)),.5*(1-math.exp(-max(0,u-T0)*4)));k=(1-math.exp(-max(0,u-T0)*4.2));s0=.10*math.sin(t*70)*math.exp(-max(0,u-T0)*30)*(u>T0)
        for o,c_,y,h,r in PC:o.location=Vector(c_+y*h*k*15+[s0,0,0]);o.rotation_euler=r*k*3.2
        for o,d,s,f_ in KR:q=(1-math.exp(-max(0,u-T0)*5))*(.4+.9*f_);o.location=Vector(np.array([-3.5,-1.5,0])+np.array([d[0]*9+7,d[1]*5-2.5,d[2]*13])*q);o.scale=(s*(u>T0)*(1-.5*k)+1e-4,)*3;o.rotation_euler=d*q*20
        pl.scale=(.9*math.exp(-((u-T0-.01)/.016)**2)+1e-4,)*3;kamera(lerp(56,47,ss(0,.3,u))+6*ss(.3,1,u),lerp(-.34,.12,u),lerp(.10,.16,u),(lerp(-2,2.5,ss(.2,.9,u)),0,0));anc('kem',(2.5,-4.2,11));anc('par',PC[IP][0].location)
    IP=max(range(len(PC)),key=lambda i:PC[i][3]*(PC[i][2][0]>.5)*(PC[i][1][1]<0)*(1.4 if PC[i][2][2]>.05 else .6))
    return kare
def v9():
    """küçük delikte tıkaç tutar; büyük damarda akış tıkacı söker"""
    lens(34);fon();isik(1.7,1.05);g=np.random.default_rng(23);q=np.linspace(-1,1,20);n=200;P=np.stack([q[None]*26+g.uniform(-3,3,(n,1)),g.uniform(12,20,n)[:,None]+0*q,g.uniform(-34,34,n)[:,None]+.8*np.sin(q[None]*3+g.uniform(0,6,(n,1)))],-1);v,f=tupler(P,g.uniform(.6,1.2,n),8);ob(mesh('ks',v,f,et('ks','#a8323a','#6e1622','#ff9a88',.4,.32,ic=.04,lek=.5,tb=.25,to=1.2)))
    nx,na=260,130;x=np.linspace(-26,26,nx);a=np.linspace(0,2*math.pi,na,endpoint=False);X,A_=np.meshgrid(x,a,indexing='ij');m1=et('dvr','#ee4a50','#c0242e','#ffc4b4',.6,.24,ic=.09,lek=.30,dam='#7a0c1a',dol=.35,dkal=.03,tb=.2,to=1.1,coat=1);m2=et('icv','#8e1420','#5a0a14','#ff8a80',.5,.3,ic=.07,lek=.4,tb=.2)
    def boru(z0,R0,rd,kal):
        """önü (−y) delikli damar; döner kare(kas): delik yarıçapı döner"""
        pr=np.stack([X.ravel(),A_.ravel()],1);da=(pr[:,1]-1.5*math.pi+math.pi)%(2*math.pi)-math.pi;xs=pr[:,0];ys=da*R0;d=np.hypot(xs,ys);b_=np.arctan2(ys,xs);rd_=rd*(1+.16*np.sin(b_*3+1)+.10*np.sin(b_*7));e=np.exp(-np.maximum(d,0)/(2.2*rd));F=izgara(nx,na,True);ic_=d[F].max(1)<rd*.5;F=F[~ic_];o1=ob(mesh('dvr',np.zeros((nx*na,3)),F[:,::-1].copy(),m1));o2=ob(mesh('icv',np.zeros((nx*na,3)),F,m2))
        def kur(kas,t):
            k=1-.16*kas*np.exp(-(xs/5)**2);rn=rd_*(1-.35*kas);dd=np.where(d<rd_,rn,d+(rn-rd_)*np.exp(-(d-rd_)/2));xx,yy=dd*np.cos(b_),dd*np.sin(b_);xx=np.where(d<1e-6,0,xx);an=1.5*math.pi+yy/R0;R=R0*k*(1+.025*math.sin(t*6));kv=kal*np.where(d<rd_,0,1)
            for o,s in((o1,.5),(o2,-.5)):r=R+s*kv+.25*np.exp(-((d-rd_)/.5)**2)*(s>0);upd(o,np.stack([xx,r*np.cos(an),z0+r*np.sin(an)],1))
        return kur
    KU=boru(9.5,2.1,1.0,.7);BU=boru(-5.2,6.2,3.0,1.4);al=al_mesh(1.05);TM=trombosit(.50)
    A1=[(ob(al),g.random(),g.random()**.5,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(70)];A2=[(ob(al),g.random(),g.random()**.5,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(230)];F1=[(ob(al),g.random(),g.normal(0,1,3)) for _ in range(26)];F2=[(ob(al),g.random(),g.normal(0,1,3),g.uniform(.8,1.15)) for _ in range(190)]
    T1=[(ob(TM[i%4]),g.random()**.5,g.uniform(0,6.28),i/80,g.uniform(0,6.28,3)) for i in range(80)];T2=[(ob(TM[i%4]),g.random(),g.uniform(0,6.28),g.uniform(.72,1.15),g.uniform(0,6.28,3),g.normal(0,1,3)) for i in range(170)]
    def kare(u,t):
        ks=ss(.03,.24,u);KU(ks,t);BU(ks*.7,t);kp=ss(.14,.44,u)
        for L,z0,R,h,w in((A1,9.5,1.2,.45,1),(A2,-5.2,4.6,.62,1)):
            for o,f_,r,b_,e in L:q=(f_+t*h)%1;o.location=(lerp(-26,26,q),r*R*math.cos(b_),z0+r*R*math.sin(b_));o.rotation_euler=e+t*2
        for o,f_,d in F1:q=(f_+t*.8)%1;o.location=(d[0]*.35+d[0]*1.2*q,-2.2-9*q,9.5+d[2]*.3+d[2]*1.3*q-3*q*q);o.rotation_euler=d+t*3;o.scale=((1-kp)*min(1,q*6)*(1-q)**.5*.9+1e-4,)*3
        for o,f_,d,s in F2:q=(f_+t*.95)%1;o.location=(d[0]*.75+d[0]*2.6*q+1.5*q,-5.6-19*q,-5.2+d[2]*.75+d[2]*2.6*q-7*q*q);o.rotation_euler=d+t*3;o.scale=(s*min(1,q*6)*(1-q)**.4+1e-4,)*3
        for o,r,b_,f_,e in T1:k=ss(.10+f_*.28,.20+f_*.28,u);p=np.array([r*.85*math.cos(b_),-2.35-.35*(1-r),9.5+r*.85*math.sin(b_)]);o.location=Vector(p+(1-k)*np.array([-6*math.cos(b_),2.0,0]));o.rotation_euler=e;o.scale=(k*.95+1e-4,)*3
        for o,f_,b_,r,e,d in T2:
            q=(f_+t*.38)%1;ye=np.array([3.0*r*.74*math.cos(b_),-6.7,-5.2+3.0*r*.74*math.sin(b_)])
            if q<.55:k=ss(0,.16,q);p=ye+(1-k)*np.array([-5.,2.5,0])+.12*np.sin(t*18+e)*ss(.35,.55,q);s=k
            else:w=(q-.55)/.45;p=ye+np.array([d[0]*2+1,-16*w-2,d[2]*2-6*w])*w;s=1-w
            o.location=Vector(p);o.rotation_euler=e+(q>.55)*q*9;o.scale=(1.25*s*ss(.08,.25,u)+1e-4,)*3
        kamera(lerp(58,50,ss(.4,.95,u)),lerp(-.34,-.10,u),lerp(.16,.08,u),(0,0,lerp(5.5,-3.2,ss(.36,.62,u))));anc('tr',(.6,-2.7,9.6));anc('dmr',(8,-5.6,-7.4))
    return kare
# ---------- organ sahneleri (govde.py) ----------
exec(open(os.path.join(_d,'govde.py')).read())
def v10():
    """basınç algılayıcıları -> beyin -> kalp hızlanır"""
    return govde_sahne([(0,'tam'),(.26,(96,-.25,.04,(0,0,68))),(.55,'beyin'),(1,'kalp')],yara='bacak',damar={'atar':[(0,1.),(.4,.72)]},yarak=[(0,1),(.3,1),(.4,0)],sinyal=[('karotis',.26,.46),('beyin>kalp',.56,.72)],akis=[('kalp','bacak','#e01c24',0.,.12,70)],parla={'atar':[(.10,0),(.24,.6),(.5,0)],'beyin':[(.42,0),(.54,.9)],'kalp':[(.68,0),(.78,.5)]},nabiz=(1.15,2.6,.66,.86))
def v11():
    """damarlar daralır, kalan kan beyne ve kalbe"""
    k='#ff3a3c';return govde_sahne([(0,'karin'),(.40,'govde'),(.62,'ust'),(1,'ust')],damar={'ten_damar':[(0,1.4),(.35,.35)],'atar':[(0,.85),(.35,.55)]},ten=[(0,1.,'#ffb59a'),(.4,1.3,'#9fb4d8')],akis=[('kalp','beyin',k,.50,.72,90),('adrenal','kalp','#ff9a1c',.0,.20,40)],parla={'bagirsak':[(.06,0),(.34,-1)],'mide':[(.06,0),(.34,-1)],'bobrek':[(.06,0),(.34,-.8)],'beyin':[(.60,0),(.76,1)],'kalp':[(.50,0),(.66,.6)]},nabiz=(2.4,))
def v12():
    """böbrek renin salar, su ve tuzu tutar; sınır"""
    b='#7fd4ff';return govde_sahne([(0,'bobrek_on'),(.44,'bobrek_on'),(.70,'govde'),(1,'tam')],gizle=('mide','bagirsak','karaciger','safra'),yara='bacak',yarak=[(0,0),(.6,0),(.8,1)],akis=[('bobrek','kalp','#d08cff',.04,.24,40),('bobrek2','kalp','#d08cff',.04,.24,40),('bobrek','kalp',b,.26,.46,50),('bobrek2','kalp',b,.26,.46,50)],parla={'bobrek':[(.0,0),(.12,1.),(.5,.5)],'kalp':[(.62,0),(.80,-.6)],'beyin':[(.62,0),(.9,-.8)],'akciger':[(.7,0),(.95,-.6)]},ten=[(0,1.2,'#9fb4d8'),(.65,1.2,'#9fb4d8'),(1,1.5,'#7088b8')],nabiz=(2.4,),nefes=(.55,))
exec(RUN)
