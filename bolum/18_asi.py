import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
def ymesh(r=1.,renk='#7fd0ff',ic=.22):
    """Y biçimli antikor: kollar +z'ye açılır, sap -z'de, orta nokta 0"""
    m=mat('ab'+renk,renk,'#ffffff',.85,.22,ic=ic)
    kv,kf=kure(1,2);T3=[(0,0,-1.25,.31),(.85,0,1.,.33),(-.85,0,1.,.33),(0,0,0,.33)];tv=np.concatenate([kv*q[3]+np.array(q[:3]) for q in T3]);tf=np.concatenate([kf+i*len(kv) for i in range(4)])
    # borular r ile ölçekli merkez hattı kullanır
    V_=[];F_=[];b=0
    for a,c,q in(((0,0,-1.25),(0,0,0),.22),((0,0,-.05),(.85,0,1.),.20),((0,0,-.05),(-.85,0,1.),.20)):v,f=tupler([_yolk([a,c],12)],1.28*q*(1+.05*np.sin(np.linspace(0,1,12)*12))[None],10);V_.append(v);F_+=[tuple(x) for x in f+b];b+=len(v)
    V_.append(tv);F_+=[tuple(x) for x in tf+b];return mesh('ab',np.concatenate(V_)*r,F_,m)
def akyuvar(r,renk='#cfe3ff',c0='#4f63c8',tohum=1,alfa=.55):
    v,f=kure(1,5);g=gur(v+tohum*5,1.3,.22)+gur(v+tohum*9,3.4,.07);w=v*(1+g)[:,None]*r;o=ob(mesh('aky',w,f,mat('aky',renk,'#ffffff',.85,.25,ic=.08,camsi=True,alfa=alfa,tane=.35,tolc=2./r)));cm=mesh('akc',*kure(r*.30,3),mat('akc',c0,'#d6e0ff',.6,.3,ic=.14));C_=[ob(cm) for _ in range(3)]
    gr=mesh('grn',*kure(r*.045,1),mat('grn','#ffd7f0','#ffffff',.6,.3,ic=.3));g=np.random.default_rng(tohum);return o,w,C_,[(ob(gr),g.normal(size=3)*r*.36) for _ in range(2)]
def aky_kare(A_,p,t,r,uz=(0,0,0),k=0.):
    o,w,C_,G_=A_;d=np.array(uz,float);s=w@d/r;upd(o,w*(1+.05*np.sin(w[:,[1,2,0]]*3/r+t*2.2))+d*(np.maximum(s,0)**2.2*r*k)[:,None]);o.location=p
    for i,c_ in enumerate(C_):a=i*1.1+2.2+.3*math.sin(t*.7);c_.location=Vector(np.array(p)+[r*.30*math.cos(a),r*.12,r*.30*math.sin(a)])
MK='#ff6a4a';AN='#ffb02a'   # mikrop ve antijen rengi
def birlestir(p):
    """[(v,f)] -> tek (v,f), üçgen/dörtgen karışık"""
    V_=[];F_=[];b=0
    for v,f in p:V_.append(v);F_+=[tuple(int(i) for i in x) for x in np.asarray(f)+b];b+=len(v)
    return np.concatenate(V_),F_
def fib(n):i=np.arange(n)+.5;a=np.arccos(1-2*i/n);b=math.pi*(1+5**.5)*i;return np.stack([np.cos(b)*np.sin(a),np.sin(b)*np.sin(a),np.cos(a)],-1)
def mikrop(R=1.,n=44,renk=MK,uc=AN):
    """dikenli mikrop: gövde + uçları topuzlu dikenler; döner (nesne, diken yönleri)"""
    E=bpy.data.objects.new('mkr',None);S.collection.objects.link(E);v,f=kure(1,5);o=ob(mesh('gvd',v*(1+gur(v,2.6,.10)+gur(v+4,7,.03))[:,None]*R,f,et('gvd',renk,'#b8302a','#ffd8c0',.7,.28,ic=.10,lek=1.2/R,tb=.3,to=2.4/R)));o.parent=E;D=fib(n);P=np.stack([D*R*.95,D*R*1.12,D*R*1.30],1);p=ob(mesh('dkn',*tupler(P,.050*R,8),mat('dkn','#ffc89a','#ffffff',.7,.3,ic=.12)));p.parent=E;kv,kf=kure(1,2);t=ob(mesh('uc',*birlestir([(kv*(.13*R)+d*R*1.33,kf) for d in D]),mat('uc',uc,'#fff4d0',.8,.22,ic=.28)));t.parent=E;return E,D
def parca(r=.4,tohum=1,ic=.36):
    """antijen parçası: diken + topuz"""
    kv,kf=kure(1,3);return mesh('ant',*birlestir([(kv*(1+gur(kv+tohum*3,1.8,.22))[:,None]*r,kf),tupler([_yolk([(0,0,-r*1.7),(0,0,0)],8)],r*.34,8)]),mat('ant',AN,'#fff4d0',.8,.22,ic=ic))
class Nob:
    """nöbetçi (dendritik) hücre: gövde + dallı kollar; uçlar o.U"""
    def __init__(o,r=3.,n=13,renk='#b69cff',tohum=1,alfa=.42):
        g=np.random.default_rng(tohum);D=fib(n);D=D+g.normal(0,.16,D.shape);D/=np.linalg.norm(D,axis=1)[:,None];o.E=bpy.data.objects.new('nob',None);S.collection.objects.link(o.E);v,f=kure(1,6);h=np.max(np.exp(((v@D.T)-1)*22),1);w=v*(1+gur(v+tohum,1.5,.14)+.55*h)[:,None]*r;m=mat('nob',renk,'#ffffff',.9,.25,ic=.10,camsi=True,alfa=alfa,tane=.3,tolc=2./r);a=ob(mesh('nob',w,f,m));a.parent=o.E;a.visible_shadow=False;P=[];R_=[];o.U=[];K=16;q=np.linspace(0,1,K)
        for d in D:
            y=np.cross(d,g.normal(size=3));y/=np.linalg.norm(y);L_=g.uniform(1.0,1.5)*r
            for s in(-1,1):e=d*(1.2*r+L_*.9)+y*s*g.uniform(.25,.6)*r;p=_yolk([d*r*1.05,d*(1.2*r+L_*.35)+y*s*.08*r,e],K);P.append(p);R_.append(.17*r*(1-.72*q));o.U.append((e,(p[-1]-p[-3])/np.linalg.norm(p[-1]-p[-3])))
        b=ob(mesh('kolu',*boru(np.array(P),np.array(R_),10),m));b.parent=o.E;b.visible_shadow=False;kv,kf=kure(1,4);c=ob(mesh('cek',kv*(1+gur(kv,1.5,.14))[:,None]*r*.42,kf,et('cek','#6a4fd0','#4a30a0','#d8ccff',.6,.3,ic=.14,lek=.8,tb=.3)));c.parent=o.E;c.location=(0,r*.15,0);o.r=r
def hucre(r,renk,cek,tohum=1,rec=None,nr=26,alfa=.5):
    """T ya da B hücresi: saydam küre + çekirdek + alıcılar ('T' çatal, 'Y'); döner boş nesne"""
    E=bpy.data.objects.new('hcr',None);S.collection.objects.link(E);v,f=kure(1,5);m=mat('h'+renk,renk,'#ffffff',.9,.25,ic=.12,camsi=True,alfa=alfa,tane=.25,tolc=2./r);o=ob(mesh('hcr',v*(1+gur(v+tohum*3,1.7,.07)+gur(v+tohum,5,.02))[:,None]*r,f,m));o.parent=E;o.visible_shadow=False;kv,kf=kure(1,4);c=ob(mesh('cek',kv*(1+gur(kv+tohum,1.5,.10))[:,None]*r*.56,kf,et('c'+cek,cek,cek,'#ffffff',.5,.3,ic=.12,lek=.8,tb=.3)));c.parent=E;E['m']=m.name
    if rec:
        L_=[];
        for d in fib(nr):
            X,Y=cerceve(d[None]);x=X[0];b=d*r*.98;t=d*r*1.14;s=.15*r
            L_+=[tupler([_yolk([b,t],6)],.040*r,7),tupler([_yolk([t,t+d*s*.8+x*s*.55],6)],.036*r,7),tupler([_yolk([t,t+d*s*.8-x*s*.55],6)],.036*r,7)]
        a=ob(mesh('alc',*birlestir(L_),mat('alc'+rec,rec,'#ffffff',.8,.25,ic=.25)));a.parent=E
    return E
def koy(o,p,s=1.,r=None):
    o.location=Vector(np.asarray(p,float).tolist());o.scale=(max(s,1e-3),)*3
    if r is not None:o.rotation_euler=r
def yon_q(d):return Vector(np.asarray(d,float).tolist()).to_track_quat('Z','Y')
def kutu_(ad,b_,m,r=.35,yer=(0,0,0)):
    import bmesh;bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);[setattr(v,'co',Vector((v.co.x*b_[0],v.co.y*b_[1],v.co.z*b_[2]))) for v in bm.verts];bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(r,min(b_)*.48),segments=4,affect='EDGES',profile=.6);me=bpy.data.meshes.new(ad);bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(m);return ob(me,yer)
def v1():
    """mikrobun kimlik kartı döner; sonra gerçek mikrop gelir, hücreler tanır"""
    lens(34);fon(renk='#123a5c');isik(2.2,1.05);K=bpy.data.objects.new('krt',None);S.collection.objects.link(K);bz=et('krt','#f2f5fa','#d6e0ec','#ffffff',.5,.25,ic=.10,lek=.2,tb=.04,to=.6,coat=1.);mv=mat('sr','#1f6fe0','#bfe0ff',.6,.25,ic=.20);gr=mat('cz','#8a9ab0','#ffffff',.4,.4,ic=.05);L_=[kutu_('krt',(9.4,.55,13.4),bz,.27),kutu_('srt',(8.6,.3,2.0),mv,.14,(0,-.25,5.2)),kutu_('fto',(6.4,.3,6.4),mat('ft','#bcd8f4','#ffffff',.4,.3,ic=.12),.14,(0,-.24,.7))]
    for i,w in enumerate((6.2,4.4,5.3)):L_.append(kutu_('cz',(w,.25,.48),gr,.12,(-(6.2-w)/2,-.26,-3.6-i*.95)))
    M,_=mikrop(1.95);M.parent=K;M.location=(0,-1.5,.7)
    for o in L_:o.parent=K
    G2,_=mikrop(2.5);AK=[akyuvar(r,c,n,i+1,.45) for i,(r,c,n) in enumerate(((2.9,'#cfe3ff','#4f63c8'),(2.6,'#d8d2ff','#6a4fc8'),(2.7,'#c8f0e4','#2c9a84')))];[setattr(x,'hide_render',True) for A_ in AK for x,_ in A_[3]];B0=[(-10.5,1,-10.),(10.5,1,-9.),(0,5,-17.)];B1=[(-4.6,.4,-7.4),(4.7,.4,-7.0),(.2,3.4,-11.4)];B2=[(-3.6,.6,-3.2),(3.7,.4,-2.2),(.3,1.,-6.)];hal=ob(mesh('hl',*kure(4.6,3),parla_mat('#9fe0ff',.3)))
    def kare(u,t):
        q=ss(-.16,.12,u);g_=ss(.52,.68,u);koy(K,(0,-6*g_*0,lerp(16,3.4,q)+13.5*g_),1-.25*g_,(.10*math.sin(t*1.1),0,lerp(2.6,-.22,q)+.34*math.sin(t*1.0)*q));M.rotation_euler=(t*.4,0,t*.7);r=ss(.56,.80,u);koy(G2,lerp(np.array([9.,-2,17.]),np.array([0,-1.2,2.8]),r)+[.25*math.sin(t*2),0,.2*math.cos(t*1.7)],1.,(t*.5,t*.35,0))
        for i,(a,r_) in enumerate(zip(AK,(2.9,2.6,2.7))):p=lerp(lerp(np.array(B0[i]),np.array(B1[i]),ss(-.14+.05*i,.24+.05*i,u)),np.array(B2[i]),ss(.72,.95,u))+[.25*math.sin(t*1.3+i),0,.25*math.cos(t+i*2)];hd=np.array([0,-1,3.])-p;aky_kare(a,p,t+i,r_,hd/np.linalg.norm(hd),.25+.4*ss(.74,.95,u))
        koy(hal,G2.location,.95*ss(.80,.92,u)*(1+.06*math.sin(t*9))+1e-3);kamera(lerp(37,41,u),lerp(-.30,.24,u),lerp(.06,.02,u),(0,0,lerp(.6,-.8,u)));anc('kim',(2.,-1.,K.location.z-3.6*(1-.25*g_)));anc('mik',G2.location)
    return kare
def v2():
    """iğne deriden kasa iner, antijenleri bırakır"""
    lens(34);fon();isik(2.1,1.05);b=Blok(kil=False);E=bpy.data.objects.new('ig',None);S.collection.objects.link(E);cl=mat('cel','#cfd8e6','#ffffff',.8,.12,ic=.10);cl.node_tree.nodes['P'].inputs['Metallic'].default_value=.7;a=np.linspace(0,2*math.pi,28,endpoint=False);kt=[];rr=.52
    for z0 in(0,1):kt.append(np.c_[rr*np.cos(a),rr*np.sin(a),(1.05*np.cos(a)+1.05) if z0==0 else 0*a+30])
    kt.insert(1,np.c_[rr*np.cos(a),rr*np.sin(a),0*a+3.]);ic=[k*[.62,.62,1]+[0,0,(.0 if i<2 else 0)] for i,k in enumerate(kt)];v=np.concatenate([ic[2],ic[1],ic[0],kt[0],kt[1],kt[2]]);o=ob(mesh('ign',v,izgara(6,28,True),cl));o.parent=E;z=np.linspace(0,1,60);h=tek(np.c_[0*z,0*z,27+z*6],np.interp(z,[0,.1,.3,.5,1],[.6,1.1,1.5,2.4,2.4]),'gbk',mat('gbk','#4ab0ff','#e0f4ff',.8,.2,ic=.15),30);h.parent=E;s_=tek(np.c_[0*z,0*z,33+z*16],2.9+0*z,'srg',mat('srg','#dff0ff','#ffffff',1.,.08,ic=.08,camsi=True,alfa=.25),36);s_.parent=E;sv=tek(np.c_[0*z,0*z,33.2+z*9],2.5+0*z,'svi',mat('svi','#ffd890','#ffffff',.8,.1,ic=.14,camsi=True,alfa=.6),36);sv.parent=E
    g=np.random.default_rng(4);n=74;PA=[parca(.42,i+1) for i in range(4)];uc=np.array([0,-1.15,-24.2]);d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];r=g.random(n)**.5;son=uc+np.c_[d[:,0]*r*7.6,-.3-1.3*np.abs(d[:,1])*r,d[:,2]*r*5.6-1.4];OB=[(ob(PA[i%4]),son[i],.24+.34*g.random(),g.uniform(0,6.28,3),g.uniform(.75,1.25)) for i in range(n)];SV=Toplu(120,mat('sv','#fff0c8','#ffffff',.9,.1,ic=.2,camsi=True,alfa=.4),2);sd=g.normal(size=(120,3))*[2.6,.3,2.2];sf=g.random(120)
    def kare(u,t):
        q=ss(.02,.24,u);c=ss(.72,.92,u);z=lerp(8,uc[2],q)+34*c;E.location=(0,-1.0,z);ba=.55*q*(1-c)*(1+0*u)+.35*math.exp(-((u-.05)/.03)**2);f=ezme(float(ba),R=.8,der=1.5,lam=3.,yan=.4);b.kur(f)
        for o,p,t0,e,s in OB:k=1-(1-np.clip((u-t0)*2.6,0,1))**2.2;koy(o,uc*(1-k)+p*k+.10*np.sin(t*1.5+e),s*min(1,max(0,(u-t0)*18)),e+t*.5)
        k=np.clip((u-.24-.3*sf)*3,0,1);SV.kare(uc+sd*k[:,None],.5*np.sin(k*math.pi)+1e-4);w=ss(.05,.26,u);y=ss(.30,.62,u);kamera(lerp(lerp(52,48,w),25,y),lerp(-.34,.18,u),lerp(.16,.03,w),(0,0,lerp(lerp(1.5,-14.5,w),-24.4,y)));j=int(np.argmin(np.linalg.norm(son-(uc+[3.,-1,1.5]),axis=1)));anc('ant',OB[j][0].location);anc('kas',(-4.5,-.5,-20.5))
    return kare
def v8():
    """nöbetçi hücre parçaları yutar, sonra dal uçlarında sergiler"""
    lens(34);fon();isik(1.7,1.05);dip(230,9.);g=np.random.default_rng(5);N_=Nob(3.0,13,tohum=2);n2=Nob(1.9,11,'#8fb8ff',5);U=[(p,d) for p,d in N_.U];on=[i for i,(p,d) in enumerate(U) if p[1]<1.5];g.shuffle(on);PA=[parca(.44,i+1) for i in range(4)];n=len(on);yr=np.array(sec(n,((-7,7),(-4,1.5),(-11,11)),1.7,kabul=lambda p:np.linalg.norm(p)>5.2));m=min(n,len(yr));ps=g.normal(size=(m,3));ps/=np.linalg.norm(ps,axis=1)[:,None];ps*=1.9;ps[:,1]=-np.abs(ps[:,1])-.3;sr=np.argsort(np.argsort(np.linalg.norm(yr[:m],axis=1)))/m;OB=[ob(PA[i%4]) for i in range(m)];e=g.uniform(0,6.28,(m,3))
    def kare(u,t):
        q=ss(0,.30,u);p=np.array([-9.,1,7.])*(1-q)+[.25*math.sin(t),0,.25*math.cos(t*.8)];koy(N_.E,p,1+.03*math.sin(t*2.4),(.12*math.sin(t*.7),.10*math.sin(t*.6),.25*math.sin(t*.5)));M_=np.array(N_.E.rotation_euler.to_matrix());koy(n2.E,(6.6+.3*math.sin(t),5.5,-9.6),1.,(t*.1,.2,t*.15))
        for i,o in enumerate(OB):
            a=.12+.34*sr[i];k=ss(a,a+.10,u);b=.54+.26*((i*7)%m)/m;y=ss(b,b+.12,u);ic=p+M_@ps[i];uc,d=U[on[i]];h=p+M_@(uc+d*.42);w=(yr[i]+.25*np.sin(t*1.4+e[i]))*(1-k)+ic*k;o.location=Vector(w*(1-y)+h*y);o.rotation_mode='QUATERNION';o.rotation_quaternion=Euler(e[i]+t*.6*(1-y)).to_quaternion().slerp(yon_q(M_@d),y);o.scale=(1-.25*k*(1-y)+.25*y,)*3
        kamera(lerp(33,29,u),lerp(-.32,.28,u),lerp(.10,.02,u),(0,0,0));j=min(range(m),key=lambda i:np.linalg.norm(U[on[i]][0]-np.array([3.2,-3.2,3.6])));anc('nob',p+[-1.6,-2.8,-1.2]);anc('ant',OB[j].location)
    return kare
DUG=np.array([14.6,-2.6,55.])
def lenf(G):
    """koldan koltukaltına lenf damarı + düğümler; nöbetçiler içinden gider, düğümde T hücreleri dolanır"""
    g=np.random.default_rng(4);p=_yolk([(27.6,-4.6,22),(26.6,-4.4,28),(24.6,-3.6,36),(22.2,-3.4,44),(18.6,-3.4,51),tuple(DUG)],200);p2=_yolk([(28.6,-3.6,20),(27.8,-2.8,29),(25.2,-2.2,38),(21.6,-2.4,48),tuple(DUG+[.8,.6,.6])],200);p3=_yolk([tuple(DUG),(11,-1.,60),(6.5,-1.5,62.5),(2.4,-1.6,60)],200);m=mat('lnf','#58d07a','#eaffea',.9,.2,ic=.22,camsi=True,alfa=.36);z=np.linspace(0,1,200)
    for q in(p,p2,p3):o=tek(q,.72*(1-.28*np.abs(np.sin(z*46))**8),'lnf',m,16);o.visible_shadow=False
    dm=mat('dug','#7fdc86','#f4fff0',.95,.25,ic=.10,camsi=True,alfa=.24,tane=.2,tolc=1.);v,f=kure(1,5);w=v*[2.7,1.9,3.7];w[:,0]+=.7*np.exp(-(v[:,2]/.5)**2);DU=[ob(mesh('dug',w*s,f,dm),DUG+np.array(e)) for s,e in((1.,(0,0,0)),(.45,(3.8,.6,4.6)),(.42,(-2.6,1.,5.4)))]
    for o in DU:o.visible_shadow=False
    n=9;NB=[Nob(.36,9,'#b69cff',i+1,.9) for i in range(n)];F=.22*np.arange(n)/n;pa=ob;PM=parca(.17,1,.8);PR=[[ob(PM) for _ in range(5)] for _ in range(n)];ev=np.array([(-.9,-1.2,1.7),(.9,-1.3,.4),(-.6,-1.3,-1.5),(.7,-1.2,2.4),(1.0,-1.1,-1.9),(-1.4,-1.0,.1),(.1,-1.4,-.5),(-.2,-1.1,3.),(.2,-1.,-2.9)]);nt=46;TH=[hucre(.36,'#7fb4ff','#2f5fd0',i+1,None) for i in range(4)];TT=Toplu(nt,mat('th','#6fa8ff','#ffffff',.9,.25,ic=.30),3);TI=g.random(nt);td=g.normal(size=(nt,3));td/=np.linalg.norm(td,axis=1)[:,None];td*=(g.random(nt)**.4*.92)[:,None]
    for h in TH:h.location=(0,0,-300)
    def kare(u,t,G):
        for i,(N_,L_) in enumerate(zip(NB,PR)):
            c=np.clip((u-.01-F[i])/.42,0,1);q=ss(.92,1.,c);h=([p,p2][i%2])[int(c*199)]+[0,-.35,0];w=h*(1-q)+(DUG+ev[i]*[1,1,1])*q+.12*np.sin(t*1.3+i*np.array([1,2,3]));koy(N_.E,w,1.35*(c>0)+1e-3,(t*.5+i,i,t*.4))
            M_=np.array(N_.E.rotation_euler.to_matrix())
            for k,o in enumerate(L_):koy(o,w+M_@(N_.U[k*3][0]*1.45),1.3*(c>0)+1e-3)
        a=t*.35+TI*6.28;P=np.c_[td[:,0]*np.cos(a*.4)*2.1+.5*np.sin(a*2),-.5-np.abs(td[:,1])*1.1+.2*np.cos(a),td[:,2]*3.1+.4*np.cos(a*1.6)];TT.kare(DUG+P,.36*np.clip(ss(.40,.62,u)*1.5-TI*.5,0,1)+1e-4)
        for o in DU:o.scale=(1+.10*ss(.40,.7,u),)*3
    return kare
def v3():return govde_sahne([(0,(52,.34,.03,(26.5,-1,27))),(.26,(46,.12,.03,(20.5,-1,45))),(.44,(30,.0,.02,(14.8,-1,55))),(1,(19.5,-.22,.03,(14.6,-1,55)))],yara='kol',yarak=[(0,.7),(.3,0)],capa={'lenf':(23.4,-4.5,40),'dug':tuple(DUG+[1.2,-2,2.2]),'th':tuple(DUG+[-.9,-2.,-1.7])},nabiz=(1.2,),ek=lenf)
def v4():
    """geçen T hücrelerinden biri bayrağa uyar, parlar ve çoğalır"""
    lens(34);fon(renk='#4a1236');isik(1.7,1.05);dip(150,13.,('#7a5a8a','#4a3a6a'),'#2a1838');g=np.random.default_rng(6);N_=Nob(2.7,12,tohum=3);nz=np.array([-3.4,1.2,5.6]);U=N_.U;on=[i for i,(p,d) in enumerate(U) if p[1]<1.6];hed=max(on,key=lambda i:U[i][0]@np.array([.75,-.25,-.65]));PM=[parca(.42,i+1) for i in range(3)];PR=[(ob(PM[i%3]),i) for i in on];TT=[hucre(1.35,'#8aa6c8','#3a5a90',i+1,'#a8c4e8',24) for i in range(3)]
    def kopya(E):
        F=bpy.data.objects.new('k',None);S.collection.objects.link(F)
        for c in list(E.children):o=ob(c.data);o.parent=F;o.visible_shadow=False
        return F
    GC=[(kopya(TT[i%3]),g.uniform(-1,1),g.random(),g.uniform(-3,5),g.uniform(0,6.28,3)) for i in range(15)]
    for x in TT:x.location=(0,0,-300)
    A_=hucre(1.35,'#ffd24a','#e08a1a',4,'#fff0a0',24);CO=[A_]+[kopya(A_) for _ in range(15)];uc=nz+U[hed][0]+U[hed][1]*.5;d0=U[hed][1];tm=uc+d0*2.0;PF=ob(mesh('pf',*kure(2.9,3),parla_mat('#ffe27a',.55)));Y=[np.zeros(3)];
    son=np.array(sec(16,((-5.4,5.4),(-3.2,.8),(-10.6,.2)),2.75));son=son[np.argsort(np.linalg.norm(son-tm,axis=1))];ns=len(son)
    def kare(u,t):
        koy(N_.E,nz,1.,(0,0,0))
        for o,i in PR:p,d=U[i];o.location=Vector(nz+p+d*.42);o.rotation_mode='QUATERNION';o.rotation_quaternion=yon_q(d)
        for i,(o,a,f,y,r) in enumerate(GC):q=(f+t*.10)%1;koy(o,(lerp(-11,11,q),3.2+.35*y+1.0*math.sin(q*6+i),a*11.5+1.6*math.sin(q*5+i)),1.,r+t*.5)
        k=ss(.06,.30,u);p0=np.array([9.,-3,-6.])*(1-k)+tm*k;y=[ss(.46,.56,u),ss(.58,.68,u),ss(.70,.80,u),ss(.82,.92,u)];P=np.array([p0]*16);P0=np.array([p0]*16);D=[son[i%ns] for i in range(16)]
        for i in range(16):
            j=0 if i<1 else int(math.log2(i))+1;c=ss(.44,.60,u)
            if i==0:koy(A_,p0+(son[0]-p0)*0,1+.08*math.sin(t*8)*ss(.3,.4,u)*(1-ss(.5,.6,u)),(t*.3,t*.2,0));continue
            a=y[j-1];an=i-(1<<(j-1));bs=p0 if an==0 else np.array(CO[an].location);koy(CO[i],bs*(1-a)+(son[i%ns]+.12*np.sin(t*1.5+i*np.array([1,2,3])))*a,ss(0,.35,a)*.98,(t*.3+i,i,t*.2))
            CO[i].hide_render=False
        koy(PF,p0,(ss(.28,.36,u)*(1-.75*ss(.5,.7,u)))*(1+.08*math.sin(t*10))+1e-3);kamera(lerp(31,39,ss(.3,.95,u)),lerp(-.30,.24,u),lerp(.06,.0,u),(lerp(1.0,.2,u),0,lerp(2.2,-.8,ss(.35,.9,u))));anc('th',p0);anc('bay',uc)
    return kare
def v9():
    """dört B hücresi: antikoru en sıkı tutan kalır, ötekiler elenir"""
    lens(34);fon(renk='#4a1236');isik(1.7,1.05);dip(150,13.,('#8a4a6a','#5a2a4a'),'#321028');M,D=mikrop(2.5,40);R=2.15;YR=[np.array(p,float) for p in((-4.3,0,6.4),(4.3,.2,6.0),(-4.2,.1,-6.6),(4.3,0,-6.2))];rk=[('#7f9ac0','#3a5480'),('#58e0c0','#128a74'),('#7f9ac0','#3a5480'),('#7f9ac0','#3a5480')];H_=[hucre(R,a,b,i+2,'#cfe0f4' if i!=1 else '#eafff8',34) for i,(a,b) in enumerate(rk)];YM=[ymesh(.95,c,.30) for c in('#9fb4d4','#58f0cc','#9fb4d4','#9fb4d4')];AB=[[ob(YM[i]) for _ in range(5)] for i in range(4)];HL=ob(mesh('hl',*kure(3.5,3),parla_mat('#58ffd8',.5)));el=[.52,9.,.60,.68]
    def kare(u,t):
        M.location=(.1*math.sin(t*1.3),0,.1*math.cos(t));M.rotation_euler=(.10*math.sin(t*.7),.10*math.sin(t*.9),.12*math.sin(t*.6));c0=np.array(M.location)
        for i,(E,p0) in enumerate(zip(H_,YR)):
            n=p0/np.linalg.norm(p0);g=ss(.0,.16+.03*i,u);p=p0+n*7*(1-g);k=ss(el[i],el[i]+.16,u) if el[i]<2 else 0.;tit=0 if i==1 else .28*math.sin(t*13+i)*ss(el[i]-.22,el[i],u)*(1-k);s=ss(.60,.86,u) if i==1 else 0;p=p-n*1.0*s;p=p+n*6.5*k+np.array([tit,2.*k,tit*.5]);koy(E,p,(1-.45*k)*(1-ss(.86,1.,k)*.98)+.16*s,(.1*math.sin(t+i),i,.1*math.cos(t*.8)))
            x=np.cross(n,[0,1,0]);x/=np.linalg.norm(x)
            for j,o in enumerate(AB[i]):
                a=(j-2)*.30;d=-(n*math.cos(a)+x*math.sin(a));bag=ss(.14+.05*j,.24+.05*j,u)*(1-(k if i!=1 else 0));ye=p+d*(R*(1.+.16*s)+1.3);hd=c0-d*(2.5*1.36+.85);q=bag*(.55 if i!=1 else 1.);o.location=Vector(ye*(1-q)+hd*q);o.rotation_mode='QUATERNION';o.rotation_quaternion=yon_q(d);o.scale=((1-k)*g+1e-3,)*3
            if i==1:koy(HL,p,s*(1+.05*math.sin(t*8))+1e-3)
        kamera(lerp(36,32,u),lerp(-.28,.24,u),lerp(.06,.0,u),(lerp(0,1.9,ss(.6,1,u)),0,lerp(0,2.0,ss(.6,1,u))));anc('ant',(-1.2,-3.2,-.6));anc('kaz',np.array(H_[1].location)+[0,-R,0])
    return kare
def v5():
    """antikor fabrikası Y saçar; antikorlar mikrobu kaplar"""
    lens(34);fon();isik(1.7,1.05);dip(220,11.);g=np.random.default_rng(7);H_=hucre(3.1,'#58e0c0','#128a74',3,'#eafff8',30);ph=np.array([-3.6,1.,8.2]);M,D=mikrop(2.7,52);pm=np.array([1.3,0,-4.2]);YM=ymesh(.95,'#58f0cc',.26);n=len(D);sr=np.argsort(np.argsort(-(D@np.array([-.4,-.45,.8])+g.normal(0,.25,n))))/n;Y=[(ob(YM),i,g.normal(size=3),g.uniform(0,6.28,3)) for i in range(n)];SE=[(ob(YM),g.random(),g.normal(size=3)*[1,.6,1],g.uniform(0,6.28,3)) for _ in range(34)]
    def kare(u,t):
        koy(H_,ph,1+.05*math.sin(t*7)*ss(.05,.2,u),(.1*math.sin(t),.2,t*.12));r_=Euler((t*.22,.2*math.sin(t*.5),t*.16));koy(M,pm+[.2*math.sin(t*1.1),0,.2*math.cos(t)],1.,r_);M_=np.array(r_.to_matrix());c0=np.array(M.location)
        for o,i,e,r in Y:
            a=.16+.58*sr[i];q=ss(a,a+.17,u);d=M_@D[i];h=c0+d*(2.7*1.37+.92);b=ph+e/np.linalg.norm(e)*3.2;ar=np.array([-4*math.sin(i),-3.6,0])*math.sin(q*math.pi);o.location=Vector(b*(1-q)+h*q+ar*.6);o.rotation_mode='QUATERNION';o.rotation_quaternion=Euler(r+t*2).to_quaternion().slerp(yon_q(-d),ss(.5,1,q));o.scale=(ss(0,.12,q)+1e-3,)*3
        for o,f,e,r in SE:q=(f+t*.26)%1;e_=e/np.linalg.norm(e);koy(o,ph+e_*(3.+9*q)+[0,-1.5*q,-3*q],math.sin(min(1,q*5)*math.pi/2)*(1-ss(.8,1,q))*ss(.04,.14,u),r+t*1.2)
        kamera(lerp(40,31,ss(.15,.85,u)),lerp(-.32,.26,u),lerp(.08,.0,u),(lerp(-.8,.9,ss(.2,.8,u)),0,lerp(2.6,-3.2,ss(.2,.8,u))));anc('fab',ph+[0,-3,0]);anc('ab',c0+M_@D[int(np.argmin(sr))]*5.)
    return kare
def topla(yer,renk,n,u0,u1,yr=(3.2,1.6,4.6),r=(.35,.62),tohum=3,uz=9.):
    """savunma hücreleri bir noktada toplanır (govde ek'i)"""
    def ek(G):
        g=np.random.default_rng(tohum);d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];s=g.uniform(*r,n);f=g.random(n);T_=Toplu(n,mat('sv',renk,'#ffffff',.9,.25,ic=.35),3);p=np.array(yer,float)
        def kare(u,t,G):q=np.clip((u-u0-(u1-u0)*.6*f)/((u1-u0)*.4),0,1);q=q*q*(3-2*q);y=p+d*np.array(yr)*(g_[:,None]);T_.kare(y+d*[1,.2,1.6]*uz*(1-q)[:,None]+.12*np.sin(t*2+d*9),s*np.minimum(1,q*4)+1e-4)
        g_=g.random(n)**.4;return kare
    return ek
def v11():
    """alarm molekülleri koldan beyne; ateş; kolda hücreler toplanır"""
    h=(32,-.42,.06,(0,-1,82));return govde_sahne([(0,(56,.30,.03,(22,0,52))),(.10,(66,.18,.03,(16,0,58))),(.28,(46,-.45,.07,(0,0,82))),(.36,h),(.50,h),(.66,(62,.24,.03,(20,0,54))),(1,(44,.36,.03,(19.5,-1,54)))],yara=(20.,-4.2,54),yarak=[(0,.8),(.3,.4),(.6,1.),(1,1.)],akis=[('omuz','hipotalamus','#ffb020',.02,.26,46)],parla={'hipotalamus':[(.24,0),(.34,1.5),(1,.9)],'beyin':[(.26,0),(.34,.35),(.5,.1)]},ten=[(0,1.,'#ffb59a'),(.30,1.,'#ffb59a'),(.52,1.7,'#ff5a2c'),(1,1.7,'#ff5a2c')],damar={'ten_damar':[(.3,1.),(.6,1.5)]},nabiz=(1.2,1.6,.3,.6),capa={'agri':(20.,-6.5,54)},ek=topla((20.,-3.4,54),'#cfe0ff',90,.48,.92,(3.4,1.8,5.),(.30,.55)))
def v12():
    """karaciğer alarm proteini salar, kalp hızlanır"""
    return govde_sahne([(0,(74,-.36,.03,(-1,0,42))),(.18,'karaciger'),(.40,(54,-.36,.02,(-3,0,42))),(.62,(48,-.02,.03,(1,-1,49))),(.80,(46,.12,.03,(1,-1,49))),(1,(112,.06,.05,(0,0,56)))],akis=[('karaciger','kalp','#ffc23e',.12,.34,60),('karaciger','beyin','#ffc23e',.34,.8,40)],parla={'karaciger':[(.04,0),(.18,1.),(.55,.4)],'kalp':[(.48,0),(.60,.9),(.85,.5)]},ten=[(0,1.6,'#ff5a2c'),(.78,1.6,'#ff5a2c'),(1,1.1,'#ffb59a')],gizle=('bagirsak',),nabiz=(1.4,2.2,.42,.6))
def ilik_(G):
    """kemik iliğine yerleşen antikor hücreleri, çevrelerinde Y'ler"""
    g=np.random.default_rng(5);YM=ymesh(.42,'#58f0cc',.6);n=9;v,f=kure(1,4);hm=mat('ph','#58e0c0','#ffffff',.9,.25,ic=.30);cm=mat('pc','#128a74','#a0fff0',.6,.3,ic=.2);q=np.linspace(0,1,n);P=np.array([9.2,.3,5.])*(1-q[:,None])+np.array([9.6,.2,-31.])*q[:,None]+np.c_[-.75+.35*np.sin(q*31),-1.5+0*q,.6*np.cos(q*17)];H_=[ob(mesh('ph',v*.95,f,hm),p) for p in P];C_=[ob(mesh('pc',v*.45,f,cm)) for p in P];Y=[(ob(YM),i%n,g.random(),g.normal(size=3)*[1,.5,.8],g.uniform(0,6.28,3)) for i in range(54)]
    def kare(u,t,G):
        for i,(o,c,p) in enumerate(zip(H_,C_,P)):k=ss(.05+.025*i,.17+.025*i,u);w=p+np.array([0,-1,9.])*(1-k);koy(o,w,k*(1+.05*math.sin(t*6+i)));koy(c,w+[.1,-.62,0],k)
        for o,i,f_,d,r in Y:q=(f_+t*.30)%1;d=d/np.linalg.norm(d);koy(o,P[i]+d*(1.+4.6*q)+[0,-.8,0],math.sin(q*math.pi)**.6*ss(.26,.36,u),r+t)
    return kare
def v13():return govde_sahne([(0,(74,.34,.03,(8,0,2))),(.16,(40,-.50,.02,(9.0,0,-9))),(.44,(33,-.78,.02,(9.0,0,-11))),(.62,(92,-.06,.04,(2,0,30))),(.80,(70,-.20,.05,(0,0,53))),(1,(150,-.12,.04,(0,0,42)))],akis=[('ilik','kalp','#58f0cc',.42,.60,60),('kalp','akciger','#58f0cc',.58,.70,50),('kalp','akciger2','#58f0cc',.58,.70,50),('kalp','beyin','#58f0cc',.72,.9,40),('kalp','kol','#58f0cc',.72,.94,40),('kalp','kol2','#58f0cc',.72,.94,40),('kalp','ayak','#58f0cc',.72,.96,50)],parla={'ilik':[(0,0),(.12,1.1),(.5,.4)],'akciger':[(.62,0),(.74,.9),(1,.4)]},capa={'plz':(9.4,-2.8,-13.)},nabiz=(1.15,),ek=ilik_)
def v6():
    """mikrop girer, hafıza hücreleri hemen tanır, antikor yağar"""
    lens(34);fon();isik(1.7,1.05);dip(220,11.);g=np.random.default_rng(9);MM=[mikrop(1.75,34) for _ in range(3)];MB=[np.array(p,float) for p in((2.,-.4,13.),(-7,.5,16.),(8.,1.,17.))];MS=[np.array(p,float) for p in((.4,-.8,3.4),(-3.6,.8,6.8),(3.9,1.,7.4))];H_=[hucre(2.0,'#ffcf5a','#d8801a',i+2,'#fff4c0',28) for i in range(3)];HB=[np.array(p,float) for p in((-3.5,.4,-4.4),(3.4,.2,-5.2),(-.2,2.,-9.4))];PF=[ob(mesh('pf',*kure(3.0,3),parla_mat('#ffe27a',.7))) for _ in range(3)];YM=ymesh(.80,'#58f0cc',.28);Y=[]
    for m,(E,D) in enumerate(MM):
        for i,d in enumerate(D):Y.append((ob(YM),m,d,.42+.34*g.random()+.03*m,int(g.integers(0,3)),g.normal(size=3),g.uniform(0,6.28,3)))
    def kare(u,t):
        PS=[];RT=[]
        for i,(E,D) in enumerate(MM):q=ss(.0+.03*i,.26+.03*i,u);p=MB[i]*(1-q)+MS[i]*q+[.25*math.sin(t*1.7+i),0,.25*math.cos(t*1.3+i)];r=Euler((t*.35+i,.3*math.sin(t*.6),t*.25));koy(E,p,1.,r);PS.append(p);RT.append(np.array(r.to_matrix()))
        for i,(E,p) in enumerate(zip(H_,HB)):k=ss(.24+.03*i,.36+.03*i,u);w=p+(np.array([.3,-.4,3.])-p)*.10*k+[.12*math.sin(t+i),0,.12*math.cos(t*1.2+i)];koy(E,w,1+.10*k+.04*math.sin(t*9)*k,(.1*math.sin(t),i,t*.1));koy(PF[i],w,k*(1-.55*ss(.5,.9,u))*(1+.08*math.sin(t*10))+1e-3)
        for o,m,d,z,h,e,r in Y:q=ss(z,z+.12,u);d2=RT[m]@d;c=PS[m]+d2*(1.75*1.37+.78);b=HB[h]+e/np.linalg.norm(e)*2.2;o.location=Vector(b*(1-q)+c*q+np.array([1.5*math.sin(r[0]),-2.4,0])*math.sin(q*math.pi));o.rotation_mode='QUATERNION';o.rotation_quaternion=Euler(r+t*2.4).to_quaternion().slerp(yon_q(-d2),ss(.45,1,q));o.scale=(ss(0,.10,q)+1e-3,)*3
        kamera(lerp(42,36,u),lerp(-.30,.26,u),lerp(.08,.02,u),(0,0,lerp(-.4,1.2,u)));anc('mik',PS[0]+[0,-2.2,0]);anc('haf',np.array(H_[0].location)+[0,-2.,0])
    return kare
def kalkan(G):
    """bedenin çevresinde çoğalan antikorlar: önce az, hatırlatmada çok; sonda soluk borusu daralır"""
    g=np.random.default_rng(8);n=190;YM=ymesh(2.1,'#58f0cc',.45);k=g.choice(np.flatnonzero((np.abs(G.vb[:,2]-25)<72)),n,False);P=G.vb[k];c=np.array([0,0,1.])*P[:,2:3];d=P-c;d[:,2]=0;d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;P=P+d*g.uniform(3.5,8.5,(n,1));Y=[ob(YM) for _ in range(n)];f=g.random(n);r=g.uniform(0,6.28,(n,3))
    def kare(u,t,G):
        a=.34*ss(.03,.24,u)+.66*ss(.34,.52,u)
        for i,o in enumerate(Y):koy(o,P[i]+.8*np.sin(t*.9+r[i]),np.clip((a-f[i])*9,0,1)*(1-ss(.56,.66,u)),r[i]+t*.4)
    return kare
def v7():return govde_sahne([(0,(262,-.26,.03,(0,0,22))),(.50,(236,.14,.03,(0,0,26))),(.70,(60,-.30,.04,(0,-1,66))),(1,(46,.10,.03,(0,-1,68)))],yara=(17.5,-4.6,57),yarak=[(0,1.3),(.10,0),(.30,0),(.34,1.5),(.44,0)],ten=[(0,.9,'#ffb59a'),(.24,1.1,'#7fe0d0'),(.50,1.9,'#58f0cc'),(.60,1.2,'#ff9a7a'),(.78,1.6,'#ff4a2c'),(1,1.6,'#ff4a2c')],parla={'akciger':[(.60,0),(.76,.7)]},capa={'nef':(0,-3.4,71),'doz':(17.5,-6,57)},nabiz=(1.15,1.9,.6,.75),nefes=(.25,.7,.6,.75),ek=kalkan)
exec(RUN)
