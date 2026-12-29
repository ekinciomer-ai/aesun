import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
PRO='#ffd23c';YES='#5cf2a0'
def cubuk(XY,z0,z1,r,ns=22,K=60,dalga=0.,tohum=1):
    """z ekseninde, iki ucu kubbeli çubuklar. döner v,f,merkez(v boyunca),i(çubuk no)"""
    XY=np.asarray(XY,float);n=len(XY);z0=np.broadcast_to(np.asarray(z0,float),(n,));z1=np.broadcast_to(np.asarray(z1,float),(n,));r=np.broadcast_to(np.asarray(r,float),(n,));g=np.random.default_rng(tohum);ph=g.uniform(0,6.28,(n,2));P=[];R=[];u=np.array([0,.02,.12,.32,.6,.85,1.])
    for i in range(n):
        h=r[i]*.35;z=np.r_[z0[i]+h*(1-np.cos(np.linspace(0,1,7)*math.pi/2))*1.,np.linspace(z0[i]+h*1.05,z1[i]-h*1.05,K-14),z1[i]-h*(1-np.cos(np.linspace(1,0,7)*math.pi/2))];q=np.r_[np.sin(np.linspace(0.02,1,7)*math.pi/2),np.ones(K-14),np.sin(np.linspace(1,.02,7)*math.pi/2)]
        P.append(np.c_[XY[i,0]+dalga*np.sin(z*.35+ph[i,0]),XY[i,1]+dalga*np.sin(z*.31+ph[i,1]),z]);R.append(r[i]*q)
    P=np.array(P);v,f=boru(P,np.array(R),ns);return v,f,np.repeat(P.reshape(-1,3),ns,0),np.repeat(np.arange(n),K*ns)
def serit(z,ad=1.1,koyu='#a82a34',acik='#f08a80'):
    """çizgili kas rengi"""
    q=(z/ad)%1;k=np.clip(np.exp(-((q-.5)/.27)**6),0,1)[:,None];zz=np.exp(-(np.minimum(q,1-q)/.05)**2)[:,None];return (C(acik)*(1-k)+C(koyu)*k)*(1-.65*zz)
def spiral(n,c):i=np.arange(n)+.5;a=i*2.399963;return np.c_[c*np.sqrt(i)*np.cos(a),c*np.sqrt(i)*np.sin(a)]
def kasmat(**k):return vet('#ffc0a8',.5,.26,.08,.12,1.6,1.,**k)
class Kol:
    """üst kol dik, dirsek (0,0,0), ön kol açısı a (0 aşağı, pi/2 öne). Pazı kasılır ve kalınlaşır"""
    def __init__(o,agirlik=True,h=.42):
        g=[np.arange(a,b,h,dtype=np.float32) for a,b in((-13,37),(-8.5,8.5),(-40,46))];o.g,o.h=g,h;o.P=np.stack(np.meshgrid(*g,indexing='ij'),-1);P=o.P;D=_kap(P,(-.3,0,27),(0,0,1.),5.6,3.9);D=_sm(D,_el(P,(-1.2,0,30),(7.2,6.6,8.)),3);o.D0=_sm(D,_kap(P,(-2,0,33),(-6,0,52),6.6,8.),3)
        o.m=mat('ten','#c9745c','#ffc4a8',.62,.35,ic=.10,camsi=True,alfa=.15);o.m.node_tree.nodes['CAM'].inputs[4].default_value=.60;o.ten=ob(bpy.data.meshes.new('kol'));o.ten.visible_shadow=False
        km=et('kem','#efe2c8','#d8c29a','#fffaf0',.5,.35,ic=.10,lek=.7,tb=.15);up=lambda n:1+.5*np.exp(-(np.linspace(0,1,n)/.10)**2)+.5*np.exp(-((1-np.linspace(0,1,n))/.10)**2);o.up=up;tek(_yolk([(-.4,0,30.5),(0,.2,1.)],40),1.25*up(40),'hum',km,14);v,f=kure(1,4);ob(mesh('bas',v*2.7,f,km),(-.6,0,31));ob(mesh('kon',v*[1.75,2.55,1.7],f,km),(0,.1,.75));o.ole=ob(mesh('ole',v*[1.35,1.25,1.7],f,km));v_,f_=boru(np.zeros((2,30,3))+np.linspace(0,1,30)[None,:,None],.5,12);o.kem=ob(mesh('on',v_,f_,km))
        o.km=akim_kat(vet('#ff9a88',.5,.26,.10,.16,2.,.95),1.,('#5a3a00','#ffb020','#fff0b0'));o.q=np.linspace(0,1,90);v,f=boru(np.zeros((4,90,3))+o.q[None,:,None],.5,28);w=np.tile(np.repeat(o.q,28),4);a=np.tile(np.arange(28),360);te=np.clip(ss_(w,.17,.09)+ss_(w,.80,.90),0,1)[:,None];st=1-.22*(np.sin(a*2*math.pi/28*9+w*4)>.35)[:,None];o.kas=ob(mesh('kas',v,f,o.km,col=(C('#c4353a')*(1-te)+C('#f4e2d2')*te)*st));o.w=w;o.no=np.repeat(np.arange(4),90*28);akim_ac(o.kas);o.W=None
        if agirlik:
            cm=et('dmr','#3a404a','#22262e','#cfe0f0',.45,.28,ic=.04,lek=.8,tb=.15);mm=et('mtl','#c8d0da','#9aa4b2','#ffffff',.5,.2,ic=.05,lek=1.,tb=.05);o.W=bpy.data.objects.new('agr',None);S.collection.objects.link(o.W);a=np.linspace(0,2*math.pi,60,endpoint=False)
            b=ob(mesh('bar',*boru([np.c_[0*np.linspace(-9,9,20),np.linspace(-9,9,20),0*np.linspace(-9,9,20)]],.75,14),mm));b.parent=o.W
            for s in(-1,1):
                pr=[(.7,3.7),(4.6,3.8),(5.1,4.2),(5.1,6.6),(4.6,7.),(3.,7.05),(2.8,6.7),(.7,6.6)];v=np.array([(r*math.cos(q),s*y,r*math.sin(q)) for r,y in pr for q in a]);p=ob(mesh('plk',v,izgara(len(pr),60,True),cm));p.parent=o.W
        o.kare(.3,0.,0.)
    def pazi(o,c,b,d,n):
        """yol ve yarıçap"""
        P=_yolk([(1.6,-.5,29.5),(2.6,-.8,22),(3.5+.8*c+.5*b,-.7,13.5+1.2*c),(2.6+.5*c,-.4,5.5),tuple(d*4.6+n*1.3)],90);R=.42+((2.55+.30*b*2.4)*(1+.30*c)-.42)*np.exp(-np.abs((o.q-(.50-.03*c))/(.26-.045*c))**2.6)*np.clip(o.q/.05+.3,0,1);return P,R
    def kare(o,a,c,b,isik_=None,ten=True):
        """a açı, c kasılma, b büyüme 0..1; isik_(w)->0..1 pazı ışığı"""
        d=np.array([math.sin(a),0,-math.cos(a)]);n=np.array([math.cos(a),0,math.sin(a)]);P=o.P;bl=d*24.5;el=d*29.5+n*.3;o.d,o.n_,o.el=d,n,el
        B=[o.pazi(c,b,d,n),(_yolk([(-2.2,0,30),(-3.6,.2,20),(-3.6,.2,11),(-2.,0,3),(-1.3,0,-.6)],90),.45+(2.35-.45)*np.exp(-np.abs((o.q-.42)/.30)**2.6)),(_yolk([(1.4,-1.6,5),tuple(d*4+n*1.9+[0,-1.4,0]),tuple(d*11+n*1.3+[0,-1.2,0]),tuple(d*24+n*.7+[0,-.6,0])],90),.30+1.55*np.exp(-np.abs((o.q-.40)/.22)**2.2)),(_yolk([(-.6,1.2,1),tuple(d*5-n*1.2+[0,1.2,0]),tuple(d*12-n*1.2+[0,.9,0]),tuple(d*24-n*.7+[0,.5,0])],90),.30+1.45*np.exp(-np.abs((o.q-.40)/.22)**2.2))]
        V_=boru(np.array([x[0] for x in B]),np.array([x[1] for x in B]),28)[0];upd(o.kas,V_);akim_yaz(o.kas,isik_(o.w)*(o.no==0) if isik_ else 0*o.w);o.pz=B[0]
        upd(o.kem,boru(np.array([_yolk([d*.6-n*.3+[0,-1.,0],d*24+n*.2+[0,-1.1,0]],30),_yolk([-d*1.2-n*.9+[0,.9,0],d*24-n*.2+[0,1.,0]],30)]),np.array([.62*o.up(30),.60*o.up(30)]),12)[0])
        o.ole.location=Vector(-n*1.0+d*.5+np.array([0,.7,0]));o.ole.rotation_euler=(0,-a,0)
        if o.W:o.W.location=Vector(el);o.W.rotation_euler=(0,-a,0)
        if not ten:return
        D=_sm(o.D0,_kap(P,d*0,d*9,3.9,3.9),1.5);D=_sm(D,_kap(P,d*9,bl,3.9,2.45),1.5);pm=B[0][0][44];D=_sm(D,_el(P,pm+[.1,0,0],(3.5+.75*c+.75*b,3.9+.5*c+.6*b,8.6-1.4*c)),2.2);H=_sm(_kap(P,bl,d*28,2.3,2.6),_el(P,el-n*1.2,(2.9,3.6,2.9)),1.2)
        for j in range(4):
            y=-2.55+1.7*j;F=_kap(P,el-n*1.6+d*1.7+[0,y,0],el+n*1.5+d*1.3+[0,y,0],.95,.9);F=np.minimum(F,_kap(P,el+n*1.5+d*1.3+[0,y,0],el+n*1.5-d*1.2+[0,y,0],.9,.75));H=_sm(H,F,.35)
        D=_sm(D,H,1.);v,f,_,_=_mc(np.pad(D,1,constant_values=9.),0,spacing=(o.h,)*3);v=v-o.h+np.array([x[0] for x in o.g]);k=v[:,2]<45.;old=o.ten.data;o.ten.data=mesh('kol',v,f[:,::-1].copy(),o.m);bpy.data.meshes.remove(old)
def safrasiz(G):
    """karaciğer yakın çekiminde boşta duran safra kesesini gizler"""
    [setattr(x,'hide_render',True) for x in bpy.data.objects if x.name.startswith('saf')];return lambda u,t,_:None
def v1():
    """ağırlık kalkar; sonra dinlenen pazı içeriden büyür"""
    lens(34);fon();isik(2.6,1.02);K_=Kol();n=260;g=np.random.default_rng(4);T_=Toplu(n,parla_mat(PRO,2.2),2);q0=g.uniform(.24,.78,n);an=g.uniform(0,6.28,n);rr=g.random(n)**.5;f=g.random(n);r=g.uniform(.22,.42,n)
    def kare(u,t):
        y=u/.42;a=.40+1.75*(math.sin(min(1,y)*2*math.pi-math.pi/2)*.5+.5) if u<.42 else .40;c=(a-.40)/1.75;b=ss(.52,.95,u);K_.kare(a,.15+.85*c if u<.42 else .15*(1-ss(.42,.5,u)),b,lambda w:b*(.45+.30*np.sin(w*26-t*6))*np.exp(-((w-.5)/.26)**4)*ss(.46,.6,u))
        P,R=K_.pz;i=np.clip((q0*89).astype(int),0,88);z=(f+t*.5)%1;ic=1.9-1.25*z;p=P[i]+np.c_[np.cos(an)*ic*R[i]*rr,-np.abs(np.sin(an))*ic*R[i]-.3,0*an];T_.kare(p,r*np.sin(z*math.pi)*ss(.46,.58,u)*1.3+1e-4)
        k=ss(.40,.72,u);kamera(lerp(108,62,k),lerp(-.42,-.10,u),lerp(.06,.05,u),(lerp(8,2.5,k),0,lerp(2.,14.,k)));anc('paz',P[45]+[.6,-R[45],0])
    return kare
def v2():
    """kas → demet → lif → miyofibril"""
    lens(34);fon();isik(2.2,1.05);g=np.random.default_rng(3);XY=spiral(19,1.95);i0=int(np.argmin(np.hypot(XY[:,0]-.6,XY[:,1]+2.2)));p0=XY[i0]
    # kas gövdesi: demetler
    v,f,_,i=cubuk(XY,-44,np.where(np.arange(19)==i0,-9.,-9+g.uniform(-.25,.25,19)),1.68,26,60,.10);cc=np.array([C('#c23a40')*x for x in g.uniform(.82,1.12,19)])[i];a=np.arctan2(v[:,1]-XY[i,1],v[:,0]-XY[i,0]);cc=cc*(1-.20*(np.sin(a*11)>.4))[:,None];ob(mesh('dem',v,f,kasmat(),col=cc));q=np.linspace(0,1,60);z=np.linspace(-44,-10.2,60);tek(np.c_[0*z,0*z,z],np.r_[np.full(58,9.0),8.95,8.8],'epi',mat('epi','#f2c8bc','#fff0e8',.8,.25,ic=.05,camsi=True,alfa=.16),60).visible_shadow=False
    # bir demet uzar: lifler
    L=p0+spiral(37,.255);j0=int(np.argmin(np.hypot(L[:,0]-p0[0]-.25,L[:,1]-p0[1]+1.05)));l0=L[j0];zl=-1.5+g.uniform(-.12,.12,37);v,f,_,i=cubuk(L,-11,zl,.232,16,120,.012);c=serit(v[:,2],.30,'#b8323a','#f29a8c')*np.array(g.uniform(.86,1.1,37))[i][:,None];ob(mesh('lif',v,f,kasmat(),col=c));z=np.linspace(-11,-2.6,40);tek(np.c_[p0[0]+0*z,p0[1]+0*z,z],np.r_[np.full(38,1.72),1.71,1.66],'per',mat('per','#f6d2c4','#fff4ec',.8,.25,ic=.05,camsi=True,alfa=.14),48).visible_shadow=False
    # bir lif uzar: miyofibriller
    M=l0+spiral(37,.0345);v,f,_,i=cubuk(M,-3.4,1.7+g.uniform(-.03,.03,37),.0315,12,220,.002);c=serit(v[:,2],.095,'#a8222e','#ffb09c')*np.array(g.uniform(.88,1.1,37))[i][:,None];ob(mesh('mfb',v,f,kasmat(),col=c));z=np.linspace(-3.,.62,40);tek(np.c_[l0[0]+0*z,l0[1]+0*z,z],np.r_[np.full(38,.238),.236,.228],'sar',mat('sar','#ffd8c0','#ffffff',.8,.2,ic=.06,camsi=True,alfa=.15),40).visible_shadow=False
    v,f=kure(1,3);cm=et('cek','#8a4fd0','#5a2a9c','#e2c8ff',.7,.3,ic=.16,lek=6.,tb=.2)
    for z,an in((-2.2,-1.9),(-1.2,-1.1),(-.3,-1.75)):ob(mesh('ck',v*[.055,.03,.12],f,cm),(l0[0]+.243*math.cos(an),l0[1]+.243*math.sin(an),z),(0,0,an+math.pi/2))
    def kare(u,t):
        k1=ss(.12,.42,u);k2=ss(.50,.80,u);d=math.exp(lerp(lerp(math.log(60),math.log(17),k1),math.log(3.6),k2));h=np.array([0,0,-17.])*(1-k1)+np.array([p0[0]*.8,0,-3.4])*k1;h=h*(1-k2)+np.array([l0[0],l0[1],.95])*k2;kamera(d,lerp(-.40,.22,u),lerp(.30,.34,u),h);anc('lif',(l0[0]-.02,l0[1]-.24,lerp(-1.9,-.8,k2)));anc('mf',(l0[0]+.03,l0[1]-.18,1.25))
    return kare
def v3():
    """ağırlık lifi gerer, zardaki algılayıcılar uyarılır"""
    lens(34);fon(renk='#5a1024');isik(1.9,1.05);dip(150,10.);g=np.random.default_rng(5);R=3.7;XY=spiral(14,.93);v,f,c0,i=cubuk(XY,-15,15,.86,22,150,.03);o=ob(mesh('mfb',v,f,kasmat(),col=serit(v[:,2],1.5)*np.array(g.uniform(.86,1.1,14))[i][:,None]));z=np.linspace(-15.6,15.6,140);na=64;zr=R*np.clip(np.sin(np.clip((1-np.abs(z)/15.8)*7,0,1)*math.pi/2),.25,1);zv,zf=boru([np.c_[0*z,0*z,z]],zr[None],na);zv=zv*[1,1,1]+np.c_[gur(zv,.6,.10),gur(zv+9,.6,.10),0*zv[:,0]];zm=mat('zar','#ffb8a0','#fff0e4',1.,.2,ic=.07,camsi=True,alfa=.13,tane=.2,tolc=1.2);ZO=ob(mesh('zar',zv,zf,zm));ZO.visible_shadow=False
    # kirişler
    tm=vet('#ffffff',.6,.3,.09,.1,2.,.8);TP=[];q=np.linspace(0,1,40)
    for s in(1,-1):
        for k in range(26):a=g.uniform(0,6.28);r0=2.9*g.random()**.5;TP.append(np.c_[r0*np.cos(a)*(1+.15*np.sin(q*4+k))*(1-.25*q),r0*np.sin(a)*(1-.25*q),s*(13.6+16*q)])
    TP=np.array(TP);tv,tf=boru(TP,.36,8);to=ob(mesh('kir',tv,tf,tm,col=np.tile(C('#f2e2d2'),(len(tv),1))))
    # çekirdekler
    cv,cf=kure(1,4);cm=mesh('ck',cv*[1.15,.42,.62],cf,et('cek','#8a4fd0','#5a2a9c','#e2c8ff',.7,.3,ic=.16,lek=1.,tb=.3));CK=[(ob(cm,(0,0,0),(0,math.pi/2,a+math.pi/2)),a,z_) for a,z_ in((-1.05,4.4),(-2.15,-5.2),(-1.5,-.2))]
    # algılayıcılar: zarı delen ikili protein
    am=[mat('al0','#4a86ff','#ffffff',.85,.2,ic=.22),mat('al1','#7fe8ff','#ffffff',.85,.2,ic=.22)];ab=mesh('alg',*kure(1,3),am[0]);ab2=mesh('alg2',*kure(1,3),am[1]);AL=[]
    for k in range(34):a=-math.pi/2+(g.uniform(-1.35,1.35));zz=-11+22*(k+.5)/34+g.normal(0,.2);n_=np.array([math.cos(a),math.sin(a),0]);AL.append((ob(ab,(0,0,0),yon(n_),(.26,.26,.78)),ob(ab2,(0,0,0),yon(n_),(.26,.26,.78)),n_,zz,k/34))
    HL=[ob(mesh('hl',*kure(1,3),parla_mat('#8ae8ff',.7))) for _ in AL];n=230;SG=Toplu(n,parla_mat('#ffe04a',2.4),2);si=g.integers(0,34,n);sf=g.random(n);hc=np.array([[1.15*3.2*math.cos(a),3.2*math.sin(a),z_] for _,a,z_ in CK]);hk=np.array([int(np.argmin(np.abs(hc[:,2]-AL[j][3]))) for j in si]);gd=g.normal(0,.3,(n,3))
    def kare(u,t):
        c=ss(.06,.34,u);st=1+.20*c+.012*math.sin(t*9)*c;k=1/math.sqrt(st)
        for x,y in((o,v),(ZO,zv)):upd(x,y*[k,k,st])
        w=tv.copy();w[:,2]+=np.sign(w[:,2])*(14*(st-1));upd(to,w*[k,k,1]);ak=ss(.36,.56,u)
        for x,a,z_ in CK:x.location=(3.25*k*math.cos(a),3.25*k*math.sin(a),z_*st);x.scale=(1+.25*c,1,1)
        for (p,q_,n_,zz,f_),h in zip(AL,HL):
            y=n_*R*k+np.array([0,0,zz*st]);d=.20+.12*c;e=np.array([-n_[1],n_[0],0])*d;p.location=Vector(y+e);q_.location=Vector(y-e);x=ss(f_*.12+.34,f_*.12+.46,u);h.location=Vector(y+n_*.3);h.scale=((.40+.10*math.sin(t*9+f_*20))*x*(1-.7*ss(f_*.12+.46,f_*.12+.60,u))+1e-3,)*3
        for m_ in am:m_.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.22+.75*ak
        q=(sf+t*.62)%1;b=np.array([AL[j][2]*R*k*.95+[0,0,AL[j][3]*st] for j in si]);hd=hc[hk]*[k,k,st]+gd;y=b*(1-q)[:,None]+hd*q[:,None];y[:,1]-=1.1*np.sin(q*math.pi);SG.kare(y,.20*np.minimum(1,q*8)*np.minimum(1,(1-q)*5)*ak*(sf<ak*1.02)*1.1+1e-4)
        kamera(lerp(47,30,ss(.28,.72,u)),lerp(-.36,.24,u),lerp(.10,.04,u),(0,0,lerp(0,1.2,u)));j=min(range(34),key=lambda i:abs(AL[i][3]-3.0)+abs(AL[i][2][0]-.35)*3);anc('alg',AL[j][0].location)
    return kare
def v8():
    """mTOR açılır; ribozomlar amino asitleri dizer"""
    lens(34);fon(renk='#3a1040');isik(1.8,1.05);g=np.random.default_rng(6);ZM=9.;MP=[]
    # mTOR karmaşığı: iki eş parça
    v0,f0=kure(1,5)
    def yum(t_,s,k=.42):return v0*(1+gur(v0+t_*7,1.5,k)+gur(v0+t_*3,3.6,.13))[:,None]*s
    kap_=mat('mt','#8a90a8','#ffffff',.7,.28,ic=.10,tane=.3,tolc=1.2);kp2=mat('mt2','#6a6f8c','#ffffff',.7,.28,ic=.10,tane=.3,tolc=1.2)
    for s in(1,-1):
        for (d,r,t_),m in zip((((1.7,0,.3),2.0,1),((3.5,.2,1.6),1.35,2),((2.9,-.2,-1.7),1.25,3),((1.0,.3,2.2),1.0,4)),(kap_,kp2,kp2,kap_)):MP.append(ob(mesh('mt',yum(t_,r),f0,m),(s*d[0],d[1],ZM+s*d[2]),(0,0 if s>0 else math.pi,0)))
    hal=ob(mesh('hal',*kure(1,4),parla_mat(YES,.28)),(0,2.5,ZM));n=150;SG=Toplu(n,parla_mat('#ffe04a',2.4),2);sp=np.c_[g.normal(0,5,n),g.uniform(-4,0,n),g.uniform(17,24,n)];sf=g.random(n);S2=Toplu(120,parla_mat(YES,2.2),2);s2=np.c_[g.uniform(-7,7,120),g.uniform(-3,0,120),g.uniform(-3.5,-1.5,120)];f2=g.random(120)
    # mRNA + ribozomlar
    ZR=-6.;x=np.linspace(-24,24,260);my=lambda x:np.stack([x,0*x-.2,ZR+.45*np.sin(x*.55)],-1);mp=my(x);tek(mp,.24,'mr',mat('mrna','#4aa8ff','#e4f4ff',.8,.25,ic=.24),10);bz=np.concatenate([[p,p+[0,-.05,-.75]] for p in mp[::3]]).reshape(-1,2,3);bp=np.array([a*(1-w)+b*w for a,b in bz for w in(0,.33,.66,1)]).reshape(-1,4,3);v,f=boru(bp,.11,6);ob(mesh('mb',v,f,mat('mrb','#7fd0ff','#ffffff',.7,.3,ic=.2)))
    bm=et('rb','#c890ff','#8a56d8','#f4e4ff',.7,.28,ic=.13,lek=.9,tb=.35,to=1.6);km=et('rk','#ff9ac0','#d85a8c','#ffe8f2',.7,.28,ic=.13,lek=.9,tb=.35,to=1.6);bu=mesh('rb',yum(5,1.,.26)*[2.15,1.7,1.65],f0,bm);ku=mesh('rk',yum(6,1.,.26)*[1.85,1.45,.95],f0,km);NR=5;RB=[(ob(bu),ob(ku),i/NR) for i in range(NR)];NB=46;CP=[]
    for i in range(NR):
        d=np.array([g.normal(0,.4),-.4,1.]);p=np.zeros(3);L=[]
        for j in range(NB):d=.72*d/np.linalg.norm(d)+g.normal(0,.62,3)+np.array([0,-.03,.12]) - .05*p*[1,1,.3];p=p+d/np.linalg.norm(d)*.52;L.append(p.copy())
        CP.append(np.array(L))
    REN=['#ffd23c','#ff7a4a','#5cf2a0','#ff9ad8'];TB=[Toplu(NR*NB,mat('aa%d'%i,c,'#ffffff',.8,.22,ic=.30),2) for i,c in enumerate(REN)];rn=g.integers(0,4,NR*NB);na=110;AM=[Toplu(na//2,mat('am%d'%i,c,'#ffffff',.8,.22,ic=.30),2) for i,c in enumerate(REN[:2])];ah=g.integers(0,NR,na);af=g.random(na);ad_=g.normal(0,1,(na,3))*[4,1.2,3]+[0,-3.5,2]
    def kare(u,t):
        ac=ss(.14,.32,u);rk=C('#8a90a8')*(1-ac)+C('#34e08a')*ac
        for m,k in((kap_,1.),(kp2,.72)):m.node_tree.nodes['RENK'].outputs[0].default_value=(*(rk*k),1);m.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.10+.42*ac
        for i,o in enumerate(MP):o.scale=(1+.07*ac*math.sin(t*5+i),)*3
        hal.scale=((6.8+.4*math.sin(t*5))*ac+1e-3,)*3;q=(sf+t*.75)%1;h=np.array([0,-1.6,ZM+1]);P=sp*(1-q)[:,None]+h*q[:,None];SG.kare(P,.30*np.minimum(1,q*6)*np.minimum(1,(1-q)*5)*(1-ss(.40,.52,u))+1e-4);q=(f2+t*.6)%1;P=np.array([0,-1.5,ZM-2.5])*(1-q)[:,None]+s2*q[:,None];S2.kare(P,.26*np.sin(q*math.pi)*ss(.24,.34,u)+1e-4)
        ca=ss(.34,.48,u);PB=np.zeros((NR*NB,3));sb=np.zeros(NR*NB);RX=[]
        for i,(b,k,f_) in enumerate(RB):
            y=(f_+.10+.085*t*ca)%1;xx=-15+30*y;p=my(np.array([xx]))[0];RX.append(p);tit=.06*math.sin(t*13+i*2)*ca;b.location=Vector(p+[0,.1,1.55+tit]);k.location=Vector(p+[0,0,-.75-tit*.6]);gz=min(1,y*12)*min(1,(1-y)*12);b.scale=k.scale=(gz+1e-3,)*3;m=y*NB*1.0;j=np.arange(NB);cp=CP[i][np.clip((m-j).astype(int),0,NB-1)]+.10*np.sin(t*3+j[:,None]*[1.1,.7,.9]);PB[i*NB:(i+1)*NB]=p+[0,-.5,2.7]+cp;sb[i*NB:(i+1)*NB]=.34*np.clip(m-j,0,1)*gz
        for i,T_ in enumerate(TB):T_.kare(PB,sb*(rn==i)+1e-4)
        q=(af+t*.8)%1;h=np.array(RX)[ah]+[0,-1.5,.6];P=(h+ad_)*(1-q)[:,None]+h*q[:,None];s=.32*np.minimum(1,q*6)*np.minimum(1,(1-q)*5)*ca+1e-4
        for i,T_ in enumerate(AM):T_.kare(P[i::2],s[i::2])
        w=ss(.30,.54,u);kamera(lerp(29,31,w),lerp(-.28,.22,u),lerp(.10,.06,u),(0,0,lerp(ZM-.5,ZR+2.6,w)));anc('mtor',(-1.5,-2,ZM+1.2));j=int(np.argmin([abs(p[0]-1.5) for p in RX]));anc('rib',RB[j][0].location+Vector((0,-1.6,0)))
    return kare
def v4():
    """protein yapımı artar, zirve yapar, durulur"""
    lens(34);fon(renk='#4a1030');isik(1.8,1.05);g=np.random.default_rng(7);YR=[(0,-1.4),(-6.1,1.6),(6.1,1.8),(-3.1,6.),(3.2,6.2)];v,f,c0,i=cubuk(YR,-24,24,2.2,34,260,.05);m=akim_kat(kasmat(),1.,('#5a3000','#ffa020','#fff0b0'));o=ob(mesh('mfb',v,f,m,col=serit(v[:,2],4.6)*np.array(g.uniform(.9,1.08,5))[i][:,None]));akim_ac(o)
    v0,f0=kure(1,3);bm=et('rb','#c890ff','#8a56d8','#f4e4ff',.7,.28,ic=.16,lek=1.4,tb=.3);bl=mesh('rb',np.r_[v0*[.62,.5,.46]+[0,0,.30],v0*[.52,.42,.28]-[0,0,.34]],np.r_[f0,f0+len(v0)],bm);nr=96;RP=np.c_[np.where(g.random(nr)<.5,-1,1)*g.normal(3.05,.42,nr),g.uniform(-3.6,-.6,nr),g.uniform(-15,15,nr)];RB=[(ob(bl,p,g.uniform(0,6.28,3)),g.random(),g.uniform(.7,1.1)) for p in RP]
    n=520;PT=Toplu(n,mat('pt',PRO,'#fffbe0',.9,.2,ic=.6),2);ri=g.integers(0,nr,n);YA=np.array(YR[:3]);fz=g.random(n);sr=g.uniform(.11,.20,n);ky=np.array([int(np.argmin(np.hypot(YA[:,0]-RP[j,0]-g.normal(0,2.5),YA[:,1]-RP[j,1]))) for j in ri]);an=g.uniform(-2.7,-.45,n);hd=np.c_[YA[ky]+2.22*np.c_[np.cos(an),np.sin(an)],RP[ri,2]+g.normal(0,2.2,n)];sir=g.random(n)
    sev=lambda u:.50+.45*ss(.05,.16,u)+1.05*ss(.36,.46,u)-1.42*ss(.66,.80,u)
    def kare(u,t):
        s=sev(u);d=s/2.0;q=(fz+t*.42)%1;w=q*q*(3-2*q);P=RP[ri]*(1-w)[:,None]+hd*w[:,None];P[:,1]-=1.2*np.sin(q*math.pi);PT.kare(P,sr*np.minimum(1,q*8)*np.minimum(1,(1-q)*6)*np.clip((d-sir)*7,0,1)*1.25+1e-4)
        for x,f_,s0 in RB:a=np.clip((d*1.05-f_)*5,0,1);x.scale=(s0*(.45+.55*a)*(1+.10*a*math.sin(t*12+f_*30)),)*3
        akim_yaz(o,max(0,d-.22)*.55*(.55+.45*np.sin(v[:,2]*.7-t*5+i)));kamera(lerp(37,30,ss(0,.45,u))+5*ss(.66,.9,u),lerp(-.30,.26,u),lerp(.12,.03,u),(0,0,lerp(1.4,-.6,u)));j=int(np.argmin(np.linalg.norm(RP-[3,-2.6,2.4],axis=1)));anc('pro',RP[j]+[0,-.8,0])
    return kare
def v5():
    """kesit: 37 miyofibrile 4 yenisi eklenir, lif kalınlaşır"""
    lens(34);fon();isik(2.1,1.08);g=np.random.default_rng(8);N0,N1=37,41;XY=spiral(N1,1.03);v,f,c0,i=cubuk(XY,-30,g.uniform(-.18,.18,N1),.90,28,120,.0);w=(i>=N0);rad=np.hypot(v[:,0]-c0[:,0],v[:,1]-c0[:,1])/.90;ucz=(v[:,2]>-.42)[:,None];ny=np.zeros(len(v));base=serit(v[:,2],1.55,'#a8262f','#f08a7c')*np.array(g.uniform(.86,1.1,N1))[i][:,None]
    # kesit yüzünde ince iplik deseni
    nx=np.clip(.5+.5*np.sin(v[:,0]*21)*np.sin(v[:,1]*21),0,1)[:,None];base=np.where(ucz,C('#e2606a')*(.72+.45*nx),base);sari=C('#ffc83a')*(.85+.2*nx);m=akim_kat(kasmat(),1.,('#5a3800','#ffb428','#fff2c0'));o=ob(mesh('mfb',v,f,m,col=base));akim_ac(o);z=np.linspace(-30,-1.0,60);na=90;a=np.linspace(0,2*math.pi,na,endpoint=False);zm=mat('zar','#ffc0a8','#fff4ea',1.,.2,ic=.07,camsi=True,alfa=.16,tane=.2,tolc=1.2);ZO=ob(mesh('zar',np.zeros((60*na,3)),izgara(60,na,True),zm));ZO.visible_shadow=False;br=1+.02*np.sin(a*5)+.014*np.sin(a*9+1);cv,cf=kure(1,4);cm=mesh('ck',cv*[1.3,.42,.75],cf,et('cek','#8a4fd0','#5a2a9c','#e2c8ff',.7,.3,ic=.16,lek=1.,tb=.3));CK=[(ob(cm,(0,0,0),(0,math.pi/2,q+math.pi/2)),q,zz) for q,zz in((-1.2,-5.2),(-2.2,-9.5),(-.5,-11))]
    n=260;PT=Toplu(n,mat('pt',PRO,'#fffbe0',.9,.2,ic=.7),2);h=g.integers(N0,N1,n);fz=g.random(n);an=g.uniform(0,6.28,n);sr=g.uniform(.12,.22,n)
    def kare(u,t):
        yn=np.array([ss(.06+.07*k,.26+.07*k,u) for k in range(4)]);bu=ss(.46,.92,u);r=np.where(w,np.r_[np.zeros(N0),yn][i],1.)*(1+.055*bu);ac=1+.055*bu;kk=lerp(.985,1.,yn.mean());V_=np.c_[c0[:,0]*ac*kk+(v[:,0]-c0[:,0])*r,c0[:,1]*ac*kk+(v[:,1]-c0[:,1])*r,v[:,2]-np.where(w,(1-np.r_[np.zeros(N0),yn][i])*3,0)];upd(o,V_);s=np.where(w,1-ss(.55,.92,u)*.75,0)[:,None];renk_yaz(o,base*(1-s)+sari*s);akim_yaz(o,np.where(w,.22*(1-ss(.5,.85,u))*np.r_[np.zeros(N0),yn][i],0)+.20*bu*(.5+.5*np.sin(v[:,2]*.8+t*5)))
        R=1.03*math.sqrt(N0)*(1+.053*yn.mean())*ac+.72;upd(ZO,np.stack([R*np.cos(a)[None]*br[None]*np.ones((60,1)),R*np.sin(a)[None]*br[None]*np.ones((60,1)),np.repeat(z[:,None],na,1)],-1).reshape(-1,3))
        for x,q,zz in CK:x.location=((R-.25)*math.cos(q),(R-.25)*math.sin(q),zz)
        q=(fz+t*.55)%1;H=np.c_[XY[h]*ac,0*q+.25];b=H+np.c_[np.cos(an)*3.4,np.sin(an)*3.4,2.5+2.5*fz];P=b*(1-q)[:,None]+H*q[:,None];PT.kare(P,sr*np.sin(q*math.pi)*ss(.02,.10,u)*(1-ss(.44,.58,u))*1.4+1e-4);kamera(lerp(37,34,ss(0,.4,u))+6*ss(.5,.9,u),lerp(-.34,.30,u),lerp(1.02,.70,u),(0,-.6,lerp(-.8,-3.,u)));j=N0+int(np.argmin(XY[N0:,1]-XY[N0:,0]*.4));anc('yeni',(XY[j,0]*ac,XY[j,1]*ac,.2))
    return kare
def v9():
    """uydu hücreler uyanır, bölünür, life katılır"""
    lens(34);fon(renk='#4a1028');isik(1.9,1.05);dip(150,11.);g=np.random.default_rng(9);R=5.2;ZF=-4.6;XY=spiral(24,.98);v,f,_,i=cubuk(XY,-30,30,.92,22,240,.04);q=np.c_[v[:,2],v[:,0],v[:,1]+ZF];ob(mesh('mfb',q,f,kasmat(),col=serit(v[:,2],1.6)*np.array(g.uniform(.86,1.1,24))[i][:,None]));x=np.linspace(-30,30,200);na=80;zv,zf=boru([np.c_[x,0*x,0*x+ZF]],R+.25,na);zv=zv+np.c_[0*zv[:,0],gur(zv,.35,.25),gur(zv+9,.35,.25)];mk=lambda ad,r,a,k:mat(ad,r,'#fff4ea',k,.2,ic=.07,camsi=True,alfa=a,tane=.2,tolc=1.2);ob(mesh('zar',zv,zf,mk('zar','#ffb8a0',.13,1.))).visible_shadow=False
    cv,cf=kure(1,4);cm=et('cek','#8a4fd0','#5a2a9c','#e2c8ff',.7,.3,ic=.16,lek=1.,tb=.3);yc=et('ycek','#ffb03a','#e07a1a','#fff0c0',.8,.26,ic=.28,lek=1.,tb=.3);ce=mesh('ck',cv*[1.35,.72,.46],cf,cm)
    for xx,a in((-11.5,-1.9),(-6.6,-2.45),(9.8,-2.2),(12.5,-1.4),(1.0,-2.75),(-1.8,-1.55)):ob(ce,(xx,(R-.1)*math.cos(a+math.pi/2+math.pi/2*0)*0-(R-.15)*math.sin(-a-0.)*1. if 0 else -(R-.15)*abs(math.sin(a)),ZF+(R-.15)*math.cos(a)),(a+math.pi,0,0))
    # uydu hücreler: (başlangıç x, açı); bölününce sağa/sola ayrılır, sonra life iner
    um=mat('uyd','#58d8c8','#eafffa',1.,.18,ic=.16,camsi=True,alfa=.30,tane=.2,tolc=1.4);um2=mat('uyd2','#58d8c8','#eafffa',1.,.18,ic=.16,camsi=True,alfa=.30,tane=.2,tolc=1.4);bic=cv*(1+gur(cv,1.3,.12))[:,None];US=[(-2.7,-.62,.46),(2.5,-.80,.40)];HC=[]
    for k,(x0,a,z0) in enumerate(US):
        for s in(-1,1):HC.append((ob(mesh('uy',bic,cf,um if s<0 else um2)),ob(mesh('uc',cv,cf,yc)),x0,a,s,z0))
    par=[ob(mesh('pr',*kure(1,3),parla_mat('#7dffe8',.4))) for _ in HC];ck=Toplu(130,parla_mat('#ffe04a',2.2),2);sp=np.c_[g.uniform(-9,9,130),g.uniform(-6,-2,130),g.uniform(6,14,130)];sf=g.random(130)
    def kare(u,t):
        uy=ss(.10,.30,u)
        for (o,c,x0,a,s,z0),h in zip(HC,par):
            b=ss(z0,z0+.18,u);k=ss(.68,.88,u) if s*(1 if x0<0 else -1)>0 else ss(.74,.94,u);a_=a-.10*s*b;r=R+.55+.25*uy-k*1.05;xx=x0+s*(1.95*b)+.0*k;p=np.array([xx,r*math.sin(a_),ZF+r*math.cos(a_)]);n_=np.array([0,math.sin(a_),math.cos(a_)]);sx=lerp(2.5,2.0,uy)*(1-.22*b)*(1+.5*k);o.location=Vector(p);o.rotation_euler=(-a_*-1. if 0 else -math.atan2(-n_[1],n_[2])*-1.,0,0);o.scale=(sx,1.25+.15*uy,(.62+.42*uy)*(1-.75*k));o.hide_render=bool(k>.97);c.location=Vector(p-n_*(.05+.35*k));c.rotation_euler=o.rotation_euler;cs=1.+.25*uy;c.scale=(cs*.95*(1-.15*b)+.35*k,.62*cs,.44*cs);h.location=Vector(p);h.scale=((2.5+.2*math.sin(t*6))*uy*(1-ss(.45,.7,u))*.9+1e-3,)*3
        for m,q_ in((um,ss(.70,.9,u)),(um2,ss(.76,.95,u))):m.node_tree.nodes['GEN'].inputs[1].default_value=1-q_
        q=(sf+t*.6)%1;P=sp.copy();P[:,2]=sp[:,2]-q*8;ck.kare(P,.20*np.sin(q*math.pi)*ss(.02,.12,u)*(1-ss(.5,.65,u))+1e-4);kamera(lerp(40,33,ss(.1,.7,u)),lerp(-.30,.22,u),lerp(.30,.20,u),(lerp(-1.2,.4,u),-1.5,lerp(-1.6,-1.4,u)));anc('uy',HC[0][0].location+Vector((0,-.6,.5)));anc('cek',HC[2][1].location+Vector((0,-.4,0)))
    return kare
def v11():
    """emir omurilikten kola; ağırlık artınca daha çok sinir hücresi"""
    def ek(G):
        om=_yolk(G.OM,160);j=int(np.argmin(np.abs(om[:,2]-67)));kol=_yolk(G.kol,160);A=[];g=np.random.default_rng(3)
        for i,(a,d) in enumerate(((.24,0.),(.40,.8),(.50,-.8),(.58,1.5))):
            P=np.r_[om[:j],kol]+np.array([0,-.5,d]);A+=[(Akis([P*[s,1,1]],['#ffe04a','#ffb03a','#ff8a3a','#ff6a4a'][i],70,.62,.5,2.4,9+i*2+(s>0)),a) for s in(1,-1)]
        n=22;NP=np.c_[g.normal(0,1.05,n),2.6+g.normal(0,.3,n),np.linspace(60.5,72.5,n)[g.permutation(n)]];yk=np.sort(np.r_[g.uniform(.26,.34,4),g.uniform(.38,.66,n-4)]);T_=Toplu(n,mat('mn','#ffcf3a','#fffbe0',.9,.2,ic=.9),3);HL=Toplu(n,parla_mat('#ffd84a',1.6),2);bz=[];
        dn=[];
        for p in NP:
            for q in range(5):a=q*1.257+g.uniform(0,1);dn.append(_yolk([p,p+np.array([math.cos(a)*.7,-.25,math.sin(a)*.7]),p+np.array([math.cos(a+.3)*1.25,-.3,math.sin(a+.3)*1.25])],8))
        v,f=boru(np.array(dn),np.linspace(.16,.04,8)[None].repeat(len(dn),0),6);ob(mesh('den',v,f,mat('dn','#ffcf3a','#fffbe0',.8,.25,ic=.35)))
        def f_(u,t,_):
            for a,z in A:a.kare(t+z*3,1. if u>z else 0.,.75,bas=min(1,max(0,(u-z)/.20)),olc=.85)
            k=np.array([ss(y,y+.05,u) for y in yk]);T_.kare(NP,.34+.30*k);HL.kare(NP,.8*k*(1+.2*np.sin(t*9+yk*40))+1e-4)
        return f_
    return govde_sahne([(0,'beyin'),(.12,'beyin'),(.36,(40,-.28,.05,(0,0,67))),(.60,(44,-.10,.05,(0,0,66.5))),(.84,'ust'),(1,(140,-.10,.04,(0,0,48)))],parla={'beyin':[(0,.4),(.08,1.),(.3,.3)],'omurilik':[(.14,0),(.26,.7),(1,.5)]},capa={'omurilik':(-.6,2.,69)},ek=ek)
def v12():
    """kalp ve soluk hızlanır, kan kasa; hipofiz büyüme hormonu salar"""
    k='#ff4a3c';h=YES;y=('kol','kol2','bacak','bacak2');return govde_sahne([(0,'gogus'),(.12,'kalp'),(.26,'kalp'),(.44,(150,-.16,.04,(0,0,40))),(.52,(140,-.2,.04,(0,0,46))),(.68,(34,-.40,.06,(0,0,80.5))),(.80,(36,-.3,.06,(0,0,79.5))),(1,(150,-.10,.04,(0,0,44)))],akis=[('kalp',a,k,.16,.42,80) for a in y]+[('hipofiz',a,h,.62,.90,60) for a in y],damar={'atar':[(0,1.),(.3,1.3)]},parla={'kalp':[(0,.3),(.12,.8),(.4,.3)],'akciger':[(0,.2),(.2,.5),(.5,.1)],'hipotalamus':[(.52,0),(.68,2.2),(.9,1.)]},ten=[(0,1.,'#ffb59a'),(.35,1.5,'#ff7a58'),(1,1.2,'#ff9a78')],nabiz=(1.2,2.6,.02,.22),nefes=(.35,.85,.02,.25),ek=safrasiz)
def v13():
    """laktat: kalp yakar, karaciğer şekere çevirir"""
    l='#ff9a2e';s='#f4f8ff';y=('kol','kol2','bacak','bacak2');return govde_sahne([(0,(165,-.18,.04,(0,0,34))),(.08,(165,-.18,.04,(0,0,34))),(.34,'kalp'),(.48,'kalp'),(.66,'karaciger'),(.80,'karaciger'),(1,(150,-.08,.04,(0,0,38)))],akis=[(a,'kalp',l,0,.26,80) for a in y]+[('kalp','karaciger',l,.46,.64,90)]+[('karaciger',a,s,.72,.96,60) for a in y],parla={'kalp':[(.20,0),(.34,1.),(.55,.2)],'karaciger':[(.54,0),(.68,1.),(1,.5)]},nabiz=(2.0,),nefes=(.6,),ek=safrasiz)
def v6():
    """lif sayısı aynı, lifler kalınlaşır; amino asitler damardan gelir"""
    lens(34);fon();isik(2.3,1.06);g=np.random.default_rng(10);XY=np.r_[[[0,0]],[[4.35*math.cos(a),4.35*math.sin(a)] for a in np.arange(6)*math.pi/3+.25],[[8.1*math.cos(a),8.1*math.sin(a)] for a in np.arange(12)*math.pi/6+.5]];n=len(XY);v,f,c0,i=cubuk(XY,-34,g.uniform(-.3,.3,n),1.62,40,90,.0);uz=(v[:,2]>-.75);nx=np.clip(.5+.8*gur(v*[1,1,0],3.4,1.),0,1)[:,None];base=np.where(uz[:,None],C('#e8606a')*(.70+.55*nx),serit(v[:,2],1.5,'#a8262f','#ef8476'));m=akim_kat(kasmat(),1.,('#5a3000','#ff9a20','#fff0b0'))
    don=lambda P:np.stack([P[...,0],-P[...,2],P[...,1]],-1);o=ob(mesh('lif',don(v),f[:,::1],m,col=base*np.array(g.uniform(.9,1.08,n))[i][:,None]));akim_ac(o);dw=1+.05*np.sin(np.arctan2(v[:,1]-c0[:,1],v[:,0]-c0[:,0])*5+i*2)
    # kılcal damarlar: lifler arasında, uçları öne çıkar
    KP=[(np.array([math.cos(a),math.sin(a)])*r) for a,r in((-.28,6.2),(-1.33,6.3),(-2.37,6.2),(2.85,6.2),(1.80,6.3),(.77,6.2))];vm=mat('kil','#ff3a3c','#ffd0c4',.9,.2,ic=.16,camsi=True,alfa=.30);VP=[don(_yolk([(p[0],p[1],-34),(p[0],p[1],-3),(p[0]*1.02,p[1]*1.02,1.2),(p[0]*1.45,p[1]*1.45,3.2),(p[0]*2.6,p[1]*2.6,3.4)],120)) for p in KP];[tek(p,.62,'kil',vm,16) for p in VP];al=al_mesh(.44);AL=[(ob(al),j,k/11+g.uniform(0,.03),g.uniform(0,6.28,3)) for j in range(6) for k in range(11)]
    REN=['#ffd23c','#ff8a4a','#5cf2a0'];na=420;AM=[Toplu(na//3,mat('aa%d'%k,c,'#ffffff',.85,.22,ic=.45),2) for k,c in enumerate(REN)];aj=g.integers(0,6,na);hi=np.array([int(np.argsort(np.linalg.norm(XY-KP[j],axis=1))[g.integers(0,3)]) for j in aj]);rr=1.3*g.random(na)**.5;an=g.uniform(0,6.28,na);hd=don(np.c_[XY[hi]+np.c_[rr*np.cos(an),rr*np.sin(an)],0*rr+.5]);bs=np.array([VP[j][64+g.integers(-4,10)] for j in aj]);fz=g.random(na);sr=g.uniform(.17,.27,na)
    def kare(u,t):
        b=.55*ss(.06,.46,u)+.45*ss(.56,.95,u);k=(1+.27*b)*(1+(dw-1)*(1-b*.5));V_=np.c_[c0[:,:2]*(1+.02*b)+(v[:,:2]-c0[:,:2])*k[:,None],v[:,2]];upd(o,don(V_));akim_yaz(o,.30*b*(.55+.45*np.sin(t*5+i*1.7))*np.where(uz,1,.6))
        for x,j,f_,r in AL:p=yol(VP[j],1-(f_+t*.10)%1);x.location=Vector(p);x.rotation_euler=r+t
        q=(fz+t*.55)%1;w=q*q*(3-2*q);P=bs*(1-w)[:,None]+hd*w[:,None];P[:,1]-=1.8*np.sin(q*math.pi);s=sr*np.minimum(1,q*7)*np.minimum(1,(1-q)*5)*ss(.48,.60,u)+1e-4
        for z,T_ in enumerate(AM):T_.kare(P[z::3],s[z::3])
        kamera(lerp(36,42,u),lerp(-.52,.34,u),lerp(.34,.14,u),(0,3.,0));anc('lif',don(np.array([XY[0,0],XY[0,1],.6])));e=int(np.argmin(np.abs(q-.5)+(np.abs(P[:,0]-2.5)+np.abs(P[:,2]-1))*.05));anc('am',(3.4,-1.8,1.4))
    return kare
def v7():
    """protein pazıya gelir; sonra ağırlık bırakılmış, kas dinlenir"""
    lens(34);fon(renk='#3a1230');isik(2.6,1.);K_=Kol(False);W2=Kol.__new__(Kol) if 0 else None;yol1=_yolk([(-5,-3.4,46),(-1.4,-4.6,31),(1.4,-4.9,24),(3.2,-5.2,18),(3.6,-4.6,12)],160);A=Akis([yol1,yol1+[.8,-.2,-2.5],yol1+[-.6,-.3,2.]],PRO,190,.42,.85,2.3,4);B=Akis([yol1],'#ff9a4a',60,.36,1.1,2.3,6);tek(yol1+[0,1.2,0],np.linspace(.62,.34,160),'atr',mat('atr','#f0383c','#ffb09c',.6,.26,ic=.14,camsi=True,alfa=.5),12);gz=Toplu(150,parla_mat('#8fe8ff',1.4),2);g=np.random.default_rng(3);q0=g.uniform(.25,.76,150);an=g.uniform(-2.8,-.3,150);f=g.random(150)
    def kare(u,t):
        nf=.5+.5*math.sin(t*1.6);a=lerp(1.35,.30,ss(.44,.60,u))+.015*nf;c=.45*(1-ss(.44,.6,u));b=.35+.65*ss(.10,.9,u);K_.kare(a,c,b,lambda w:(.30+.20*np.sin(w*18-t*4))*np.exp(-((w-.5)/.26)**4)*ss(.06,.2,u)*(1-.4*ss(.6,.8,u)));k=1-ss(.50,.62,u);A.kare(t,k,.45,bas=ss(0,.12,u));B.kare(t,k,.45,bas=ss(0,.12,u));P,R=K_.pz;i=np.clip((q0*89).astype(int),0,88);q=(f+t*.28)%1;p=P[i]+np.c_[np.cos(an)*(R[i]+.4+2.8*q),np.sin(an)*(R[i]+.4+2.8*q),1.5*q];gz.kare(p,.34*np.sin(q*math.pi)*ss(.60,.72,u)+1e-4)
        kamera(lerp(66,92,ss(.42,.75,u)),lerp(-.34,.16,u),lerp(.08,.05,u),(lerp(5.,4.5,u),0,lerp(13,4.,ss(.42,.75,u))));anc('paz',P[45]+[.8,-R[45],0])
    return kare
exec(RUN)
