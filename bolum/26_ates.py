import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
MK='#ff6a4a';AN='#ffb02a';IL='#ffb020';PG='#ff5ac8';HP='#a06aff'   # mikrop, diken, interlökin, prostaglandin, hepsidin
def akyuvar(r,renk='#cfe3ff',c0='#4f63c8',tohum=1,alfa=.55):
    v,f=kure(1,5);g=gur(v+tohum*5,1.3,.22)+gur(v+tohum*9,3.4,.07);w=v*(1+g)[:,None]*r;o=ob(mesh('aky',w,f,mat('aky',renk,'#ffffff',.85,.25,ic=.08,camsi=True,alfa=alfa,tane=.35,tolc=2./r)));cm=mesh('akc',*kure(r*.30,3),mat('akc',c0,'#d6e0ff',.6,.3,ic=.14));C_=[ob(cm) for _ in range(3)]
    gr=mesh('grn',*kure(r*.045,1),mat('grn','#ffd7f0','#ffffff',.6,.3,ic=.3));g=np.random.default_rng(tohum);return o,w,C_,[(ob(gr),g.normal(size=3)*r*.36) for _ in range(2)]
def aky_kare(A_,p,t,r,uz=(0,0,0),k=0.):
    o,w,C_,G_=A_;d=np.array(uz,float);s=w@d/r;upd(o,w*(1+.05*np.sin(w[:,[1,2,0]]*3/r+t*2.2))+d*(np.maximum(s,0)**2.2*r*k)[:,None]);o.location=p
    for i,c_ in enumerate(C_):a=i*1.1+2.2+.3*math.sin(t*.7);c_.location=Vector(np.array(p)+[r*.30*math.cos(a),r*.12,r*.30*math.sin(a)])
def birlestir(p):
    """[(v,f)] -> tek (v,f), üçgen/dörtgen karışık"""
    V_=[];F_=[];b=0
    for v,f in p:V_.append(v);F_+=[tuple(int(i) for i in x) for x in np.asarray(f)+b];b+=len(v)
    return np.concatenate(V_),F_
def fib(n):i=np.arange(n)+.5;a=np.arccos(1-2*i/n);b=math.pi*(1+5**.5)*i;return np.stack([np.cos(b)*np.sin(a),np.sin(b)*np.sin(a),np.cos(a)],-1)
def mikrop(R=1.,n=44,renk=MK,uc=AN):
    """dikenli mikrop: gövde + uçları topuzlu dikenler; döner (nesne, diken yönleri)"""
    E=bpy.data.objects.new('mkr',None);S.collection.objects.link(E);v,f=kure(1,5);o=ob(mesh('gvd',v*(1+gur(v,2.6,.10)+gur(v+4,7,.03))[:,None]*R,f,et('gvd',renk,'#b8302a','#ffd8c0',.7,.28,ic=.10,lek=1.2/R,tb=.3,to=2.4/R)));o.parent=E;D=fib(n);P=np.stack([D*R*.95,D*R*1.12,D*R*1.30],1);p=ob(mesh('dkn',*tupler(P,.050*R,8),mat('dkn','#ffc89a','#ffffff',.7,.3,ic=.12)));p.parent=E;kv,kf=kure(1,2);t=ob(mesh('uc',*birlestir([(kv*(.13*R)+d*R*1.33,kf) for d in D]),mat('uc',uc,'#fff4d0',.8,.22,ic=.28)));t.parent=E;return E,D
def yon_q(d):return Vector(np.asarray(d,float).tolist()).to_track_quat('Z','Y')
def kutu_(ad,b_,m,r=.35,yer=(0,0,0)):
    import bmesh;bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);[setattr(v,'co',Vector((v.co.x*b_[0],v.co.y*b_[1],v.co.z*b_[2]))) for v in bm.verts];bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(r,min(b_)*.48),segments=4,affect='EDGES',profile=.6);me=bpy.data.meshes.new(ad);bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(m);return ob(me,yer)
def damar_(nx=170,na=96,x0=-21.,x1=21.,R=5.2,m=None):
    x=np.linspace(x0,x1,nx);a=np.linspace(0,2*math.pi,na,endpoint=False);X,A_=np.meshgrid(x,a,indexing='ij');nz=gur(np.c_[X.ravel(),(R*np.cos(A_)).ravel(),(R*np.sin(A_)).ravel()],.45,.28).reshape(X.shape);m=m or mat('duv','#ee4a50','#ffc4b4',.9,.22,ic=.10,camsi=True,alfa=.17,tane=.35,tolc=1.1);o=ob(mesh('duv',np.c_[X.ravel(),(R*np.cos(A_)).ravel(),(R*np.sin(A_)).ravel()],izgara(nx,na,True),m));o.visible_shadow=False;return o,X,A_,nz
def alylar(n,g,r=1.2,R=3.4):al=al_mesh(r);return [(ob(al),g.random(),g.random()**.5*R,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(n)]
class Kume:
    """arada yaratılan nesneleri toplar; gor(k) hepsini açar/kapatır (iki dünyalı sahneler)"""
    def __init__(o):o.once=set(x.name for x in S.objects);o.L=[]
    def bitti(o):o.L=[x for x in S.objects if x.name not in o.once and x.type in('MESH','FONT','CURVE')];return o
    def gor(o,k):
        for x in o.L:x.hide_render=not k
def isima(ad,renk,g=1.):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;n.clear();e=n.new('ShaderNodeEmission');e.name='E';e.inputs[0].default_value=(*linlin(renk),1);e.inputs[1].default_value=g;u=n.new('ShaderNodeOutputMaterial');m.node_tree.links.new(e.outputs[0],u.inputs[0]);return m
def yazi3(s,boy,m,kal=.03):
    """3B rakam (Blender'ın kendi yazı tipi), ön yüzü -y"""
    c=bpy.data.curves.new('yz','FONT');c.body=s;c.size=boy;c.extrude=kal*boy;c.align_x='CENTER';c.align_y='CENTER';c.offset=.022*boy;c.materials.append(m);o=bpy.data.objects.new('yz',c);S.collection.objects.link(o);o.rotation_euler=(math.pi/2,0,0);o.visible_shadow=False;return o
class Termostat:
    """ayar kadranı (yarıçap 1 x r, ön yüz -y). kare(hedef,simdi): turuncu iğne hedef, mavi üçgen şimdiki ısı; 35..41 °C"""
    A0,A1=math.radians(220),math.radians(-40)
    def __init__(o,r=3.4,simdi=True):
        o.E=bos();o.r=r;a=np.linspace(0,2*math.pi,120,endpoint=False);pr=np.array([(0,-.30),(.80,-.30),(.95,-.24),(1.03,-.10),(1.05,.06),(1.0,.22),(.6,.30),(0,.30)]);v=np.array([(q*math.cos(b),y,q*math.sin(b)) for q,y in pr for b in a])*r;f=izgara(8,120,True)[:,::-1].copy();x=ob(mesh('kdr',v,f,et('kdr','#f4f1ea','#d8dce4','#ffffff',.5,.22,ic=.10,lek=.2,tb=.03,to=.5,coat=1.)));x.parent=o.E;v=np.array([(q*math.cos(b),-.32,q*math.sin(b)) for q in(0.,.70) for b in a])*r;x=ob(mesh('cam',v,izgara(2,120,True)[:,::-1].copy(),mat('cam','#101a30','#7ac0ff',.35,.12,ic=.06)));x.parent=o.E
        n=60;t=np.linspace(0,1,n);b=lerp(o.A0,o.A1,t);col=[(0,'#3a8aff'),(.33,'#38d0a0'),(.5,'#ffd23a'),(.75,'#ff7a20'),(1,'#ff2a1a')];cc=np.stack([np.interp(t,[c[0] for c in col],[linlin(c[1])[i] for c in col]) for i in range(3)],1);P=np.c_[.84*np.cos(b),0*b-.33,.84*np.sin(b)]*r;x=tek(P,.050*r,'yay',vet('#ffffff',.5,.25,.35,.0,1.,1.),12,col=np.repeat(cc,12,0));x.parent=o.E
        gm=mat('cz','#2a3448','#8aa0c0',.3,.4,ic=.02)
        for i in range(7):q=o.aci(35+i);x=tek(np.array([(k*math.cos(q),-.31,k*math.sin(q)) for k in(.93,.97,1.0)])*r,.020*r,'cz',gm,8);x.parent=o.E
        o.im=isima('ign','#ff8a2a',1.3);o.ig=bos();o.ig.parent=o.E;x=tek(np.array([(k,-.40,0) for k in np.linspace(.44,.80,12)])*r,np.linspace(.055,.018,12)*r,'ign',o.im,12);x.parent=o.ig;kv,kf=kure(1,3);o.uc=ob(mesh('uc',kv*.075*r,kf,o.im),(.84*r,-.40*r,0));o.uc.parent=o.ig
        o.sm=isima('smd','#5ac0ff',1.4);o.sg=bos();o.sg.parent=o.E;x=ob(mesh('uc2',np.array([(1.10,-.2,0),(1.30,-.2,.10),(1.30,-.2,-.10),(1.10,0,0),(1.30,0,.10),(1.30,0,-.10)])*r,[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],o.sm,smooth=False));x.parent=o.sg;o.sgo=x;o.sgk=simdi;o.ym=isima('rkm','#ffffff',1.15);o.y=yazi3('37°',.62*r,o.ym);o.y.parent=o.E;o.y.location=(.03*r,-.36*r,0)
        for x in o.E.children_recursive:x.visible_shadow=False
    def aci(o,v):return lerp(o.A0,o.A1,(v-35)/6)
    def kare(o,h,s=None):
        o.ig.rotation_euler=(0,-o.aci(h),0);k=np.clip((h-37)/2,0,1);c=np.array(linlin('#38e0a8'))*(1-k)+np.array(linlin('#ff6a1a'))*k;o.im.node_tree.nodes['E'].inputs[0].default_value=(*c,1);o.y.data.body='%d°'%int(round(h))
        o.sgo.hide_render=s is None
        if s is not None:o.sg.rotation_euler=(0,-o.aci(s),0)
class Bey:
    """saydam beyin + sap + parlayan hipotalamus; hip konumu o.h"""
    def __init__(o,yer=(0,0,4.6),r=.62):
        o.E=bos();o.E.location=yer;b,o.m=beyin_(r,camsi=True);b.parent=o.E;o.m.node_tree.nodes['CAM'].inputs[3].default_value=.16;o.m.node_tree.nodes['CAM'].inputs[4].default_value=.75;hm=et('hip','#ffc23a','#ff9a2a','#fff6c8',.8,.25,ic=.45,lek=.8,tb=.1);v,f=kure(1,4);o.hip=ob(mesh('hip',v*[1.15,1.2,.80],f,hm),(0,-.6,-2.5));o.hip.parent=o.E;x=tek(_yolk([(0,1.,-1.6),(0,1.5,-3.8),(0,2.4,-6.4)],30),np.linspace(1.15,.75,30),'sap',et('sap','#f0b8a4','#d98a7a','#ffe4d8',.5,.3,ic=.08,lek=.5,tb=.15),20);x.parent=o.E;o.par=isikli(1.,'#ffd24a',.9);o.par.parent=o.E;o.h=np.array(yer)+[0,-.6,-2.5];o.hm=hm
    def kare(o,t,k=0.):o.par.location=(0,-.7,-2.5);o.par.scale=(2.6*k*(1+.08*math.sin(t*7))+1e-3,)*3;o.hm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.35+.9*k
class Bagla:
    """hipotalamus ile kadran arasında ışık akan ince kordon"""
    def __init__(o,a,b,renk='#ffd24a'):o.p=_yolk([a,(np.array(a)*.6+np.array(b)*.4)+[.9,-1.2,0],b],80);o.o=tek(o.p,.09,'krd',mat('krd','#ffe08a','#ffffff',.7,.3,ic=.3),8);o.A=Akis([o.p],renk,16,.20,.0,1.8,3)
    def kare(o,t,k=1.):o.A.kare(t,k,.6);o.o.hide_render=bool(k<.5)
KD=np.array([0,-1.5,-5.6])
def molk(renk,r=.3,ad='pg'):
    """prostaglandin: halka + iki kuyruk, yumru zincir"""
    v,f=kure(1,2);P=[(.62*math.cos(a),0,.62*math.sin(a),.36) for a in np.arange(5)*2*math.pi/5]+[(.95+.42*i,.12*math.sin(i*2),.42+.18*math.sin(i*1.7),.27) for i in range(4)]+[(.95+.42*i,-.12*math.sin(i*2),-.42-.18*math.sin(i*1.5),.27) for i in range(4)];return mesh(ad,np.concatenate([v*q[3]+np.array(q[:3])-[.7,0,0] for q in P])*r,np.concatenate([f+i*len(v) for i in range(len(P))]),mat(ad,renk,'#ffffff',.85,.2,ic=.34))
def v1():
    """mikroplar bedene girer; ısıyı yükselten beyindir"""
    def ek(G):
        MM=[mikrop(r,34) for r in(5.2,3.4,2.8)];B0=[np.array(p,float) for p in((-6.,-24,52),(13.,-20,66),(12.,-22,33))]
        def fn(u,t,_):
            for i,(E,_d) in enumerate(MM):q=ss(-.12+.04*i,.12+.04*i,u);k=ss(.40,.54,u);koy(E,B0[i]*[1,1,1]+np.array([-22*(-1)**i,-8,8])*(1-q)+np.array([(-1)**(i+1)*30.,0,-4])*k+[.7*math.sin(t*1.4+i),0,.7*math.cos(t+i)],1.*(k<.99),(t*.5+i,t*.3,t*.4))
        return fn
    h=(34,-.40,.06,(0,-1,82.5));return govde_sahne([(0,(118,-.22,.04,(0,0,54))),(.36,(104,.06,.04,(0,0,56))),(.62,h),(1,(40,-.10,.06,(0,-1,82)))],parla={'hipotalamus':[(.42,0),(.60,1.5),(1,1.2)],'beyin':[(.42,0),(.60,.6),(1,.4)]},ten=[(0,1.,'#ffb59a'),(.30,1.2,'#ff9a6a'),(.60,1.7,'#ff5a2c'),(1,1.9,'#ff4a20')],nabiz=(1.3,),capa={'hip':(0,-2.6,81.4)},ek=ek)
def v2():
    """beynin altında hipotalamus; vücudun termostatı 37 dereceyi gösterir"""
    lens(34);fon(renk='#123a5c');isik(1.8,1.05);B=Bey();T=Termostat(3.5);T.E.location=KD;K=Bagla(B.h+[0,-.3,-.7],KD+[0,-.4,3.4])
    def kare(u,t):
        B.kare(t,ss(.12,.26,u));k=ss(.42,.56,u);T.kare(37+.9*(1-ss(.5,.72,u))*math.sin(u*40)*k*(1-ss(.55,.75,u)),37);T.E.scale=(k*(1+.0)+1e-3,)*3;K.kare(t,k);c=ss(.36,.60,u);kamera(lerp(lerp(27,18,ss(.05,.34,u)),36,c),lerp(-.55,.16,u),lerp(.02,.05,u),(0,0,lerp(lerp(4.6,2.4,ss(.05,.34,u)),-.6,c)));anc('hip',B.h+[0,-1.,0]);anc('trm',KD+[2.6,-1.2,-2.6])
    return kare
def v8():
    """makrofaj mikrobu yakalar, kana interlökin salar"""
    lens(34);fon();isik(1.7,1.05);dip(200,9.);g=np.random.default_rng(5);A_=akyuvar(4.0,'#cfe3ff','#4f63c8',2,.20);[setattr(x,'hide_render',True) for x,_ in A_[3]];M,_d2=mikrop(1.7,34);M2,_d2=mikrop(1.3,30);pa=np.array([-.6,.4,3.2]);o,X,Y_,nz=damar_(R=2.9);o.rotation_euler=(0,.10,0);o.location=(0,1.2,-8.6);AL=alylar(40,g,.95,1.8);[setattr(q[0],'parent',o) for q in AL];PM=[protein('il',IL,.42,i+1,.40) for i in range(3)];n=64;IP=[(ob(PM[i%3]),.42+.36*g.random(),g.normal(size=3),g.uniform(-1.,1.),g.uniform(0,6.28,3)) for i in range(n)];hl=isikli(1.,'#9fe0ff',.35)
    def kare(u,t):
        y=ss(.02,.22,u);c=ss(.22,.40,u);m=np.array([4.6,-1.4,10.2])*(1-y)+(pa+[3.3,-1.6,3.0])*y;m=m*(1-c)+(pa+[1.0,-1.2,.6])*c;d=m-pa;aky_kare(A_,pa,t,4.0,d/np.linalg.norm(d),.75*math.sin(min(1,ss(.06,.40,u))*math.pi)+.05);koy(M,m,1-.34*c-.3*ss(.5,.8,u),(t*.5*(1-c),t*.4*(1-c),1+t*.2));koy(M2,(-7+.3*math.sin(t),4,8.5),1.,(t*.3,t*.2,0));koy(hl,pa,5.4*ss(.36,.44,u)*(1-.5*ss(.5,.7,u))+1e-3)
        for q,f_,r_,b_,e in AL:q.location=(lerp(-20,20,(f_+t*.11)%1),r_*math.cos(b_),r_*math.sin(b_));q.rotation_euler=e+t*1.2
        for q,z,e,s_,r in IP:w=np.clip((u-z)*3.4,0,1);a1=min(1,w/.55);a2=max(0,(w-.55)/.45);e_=e/np.linalg.norm(e);p=pa+e_*[2.6,-1.4,1.2]+[0,-1.2,-2.6];h=np.array([e[0]*2.4,-.6,-8.6+1.5*s_]);p=p*(1-a1)+h*a1+[8*a2**1.4,0,-.8*a2];koy(q,p,(1.15 if w>0 else 0)*min(1,w*9)+1e-3,r+t*1.3)
        kamera(lerp(29,36,ss(.3,.62,u)),lerp(-.34,.24,u),lerp(.08,.04,u),(0,0,lerp(3.0,-1.6,ss(.3,.62,u))));anc('mik',m+[0,-1.8,0]);anc('hcr',pa+[-3.,-2.4,-.8]);anc('il',IP[5][0].location)
    return kare
def v3():
    """beyin damarının duvarı prostaglandin üretir; prostaglandin ayarı yükseltir"""
    lens(34);fon(renk='#4a1236');isik(1.7,1.05);g=np.random.default_rng(6);K1=Kume();dip(150,12.,('#c98a7a','#8a5a5a'),'#3a1428');R=4.6;nx,na=190,110;x=np.linspace(-20,20,nx);a=np.linspace(0,math.pi,na);X,A_=np.meshgrid(x,a,indexing='ij');c0=np.array(sec(70,((-18,18),(0,math.pi*R),(0,.1)),2.7))[:,:2];d,i=cKDTree(c0).query(np.c_[X.ravel(),A_.ravel()*R],k=2);sn=np.clip((d[:,1]-d[:,0])/.5,0,1);kab=(.42*np.exp(-(d[:,0]/1.05)**2)+.10*np.sqrt(sn)).reshape(X.shape);t0=np.random.default_rng(3).random(len(c0))[i[:,0]];ck=np.exp(-(d[:,0]/.62)**4)[:,None];cs=C('#e0606a')*(.75+.25*sn[:,None]);cl=cs*(1-ck)+C('#8a3a7a')*ck;E=bos();E.rotation_euler=(0,.62,0);wm=vet('#ffd0c8',.6,.22,.10,.10,2.,1.);dv=ob(mesh('edt',np.zeros((nx*na,3)),izgara(nx,na),wm,col=cl));dv.parent=E
    q=np.linspace(0,1,8)[None];ym=et('ksd','#f0a090','#c04a56','#ffe0d4',.5,.25,ic=.07,lek=.6,tb=.2)
    for s_ in(1,-1):z=s_*(R+1.1*q);x_=np.repeat(x[:,None],8,1);w=ob(mesh('ksd',np.stack([x_,0*x_,np.repeat(z,nx,0)],-1).reshape(-1,3),izgara(nx,8) if s_<0 else izgara(nx,8)[:,::-1].copy(),ym));w.parent=E
    al=al_mesh(.95);AL=[(ob(al),g.random(),g.random()**.5*2.7,g.uniform(-.4,math.pi+.4),g.uniform(0,6.28,3)) for _ in range(34)];PM=[protein('il',IL,.55,i+1,.40) for i in range(3)];n=22;IP=[(ob(PM[i%3]),.03+.24*g.random(),g.uniform(-5.5,6.),g.uniform(.5,2.6),g.uniform(0,6.28,3)) for i in range(n)];MP=molk(PG,.46);m=60;PP=[(ob(MP),.22+.26*g.random(),g.uniform(-6,7),g.uniform(.0,1.),g.normal(size=3),g.uniform(0,6.28,3)) for _ in range(m)]
    for w in [q_[0] for q_ in AL+IP+PP]:w.parent=E
    JI=min(range(n),key=lambda i:abs(IP[i][2]*.81+2.1*math.cos(IP[i][3]))+12*max(0,IP[i][1]-.08));JP=min(range(m),key=lambda i:abs(PP[i][2]-5)+6*PP[i][3]+12*max(0,PP[i][1]-.3))
    K1.bitti();K2=Kume();B=Bey((0,0,4.6));T=Termostat(3.5);T.E.location=KD;KB=Bagla(B.h+[0,-.3,-.7],KD+[0,-.4,3.4]);MQ=molk(PG,.36,'pg2');P2=[(ob(MQ),.54+.16*g.random(),g.normal(size=3),g.uniform(0,6.28,3)) for _ in range(26)];K2.bitti()
    def kare(u,t):
        b=u<.52;K1.gor(b);K2.gor(not b)
        if b:
            y=ss(.14,.34,u);ka=kab*(1+.25*np.sin(t*5+t0.reshape(X.shape)*9)*y);r=R-ka;upd(dv,np.stack([X,r*np.sin(A_),r*np.cos(A_)],-1).reshape(-1,3));k=(ck*np.clip(y*1.6-t0*.6,0,1)[:,None]);renk_yaz(dv,np.clip(cl*(1-.8*k)+C('#ffb0e8')*.8*k,0,1))
            for q_,f_,r_,b_,e in AL:q_.location=(lerp(-20,20,(f_+t*.10)%1),r_*math.sin(b_),r_*math.cos(b_));q_.rotation_euler=e+t*1.1
            for o,z,xh,ah,e in IP:w=ss(z,z+.14,u);h=np.array([xh,(R-.95)*math.sin(ah),(R-.95)*math.cos(ah)]);o.location=Vector((np.array([-17.,.4,0])*(1-w)+h*w).tolist());o.rotation_euler=e+t*1.5*(1-w)
            for o,z,xh,f_,e,r_ in PP:w=np.clip((u-z)*3.6,0,1);s_=-1;h0=np.array([xh,.1,s_*(R-.4)]);h1=np.array([xh+1.4*e[0],-1.5-.6*abs(e[1]),s_*(R+2.+7*f_)]);p=h0*(1-w)+h1*w;koy(o,p,min(1,w*6)+1e-3,r_+t)
            kamera(lerp(27,31,ss(0,.5,u)),lerp(-.34,.20,ss(0,.52,u)),lerp(.10,.04,u),np.array([-.6*0,0,lerp(0,-1.6,ss(.2,.5,u))]));anc('il',np.array((E.matrix_basis@IP[JI][0].location)[:]));anc('pg',np.array((E.matrix_basis@PP[JP][0].location)[:]));anc('trm',(0,0,0))
        else:
            hd=lerp(37,39,ss(.68,.90,u));B.kare(t,.4+.6*ss(.62,.76,u));T.kare(hd,37);KB.kare(t,1.)
            for i,(o,z,e,r_) in enumerate(P2):w=ss(z,z+.12,u);e_=e/np.linalg.norm(e)*[1,-1 if e[1]>0 else 1,1];h=B.h+e_*[1.35,1.4,1.0];koy(o,h*w+(h+e_*[7,3,6]+[0,-2,0])*(1-w),1.,r_+t*(1-w))
            kamera(lerp(24,35,ss(.52,.72,u)),lerp(-.34,.18,ss(.52,1,u)),.05,(0,0,lerp(2.6,-.6,ss(.52,.72,u))));anc('trm',KD+[2.4,-1.2,2.6]);anc('pg',B.h+[1.2,-1.4,0]);anc('il',(0,0,0))
    return kare
def titre(t,k):
    """kamerayı titreterek üşüme"""
    cam.location.x+=k*.28*math.sin(t*61);cam.location.z+=k*.14*math.sin(t*73+1)
def v4():
    """hedef 39, vücut 37: beden üşür ve titrer"""
    def ek(G):
        T=Termostat(9.5);T.E.location=(0,-26,30);BZ=Toplu(130,mat('kr','#bfe4ff','#ffffff',1.,.1,ic=.5),1);g=np.random.default_rng(3);P=g.uniform([-30,-20,10],[30,4,104],(130,3));f=g.random(130)
        def fn(u,t,_):
            T.kare(lerp(37,39,ss(.06,.22,u)),37);k=ss(-.05,.06,u);T.E.scale=(k+1e-3,)*3;w=(f+t*.10)%1;s=ss(.40,.56,u);BZ.kare(np.c_[P[:,0]+2*np.sin(t+f*20),P[:,1],P[:,2]-22*w+8],.45*np.sin(w*math.pi)*s+1e-4);titre(t,ss(.52,.64,u)*(.55+.45*max(0,math.sin(t*3.))))
        return fn
    return govde_sahne([(0,(96,-.22,.03,(0,0,34))),(.24,(92,-.05,.03,(0,0,34))),(.52,(150,.06,.04,(0,0,46))),(1,(136,-.10,.04,(0,0,48)))],ten=[(0,1.2,'#ffb59a'),(.34,1.2,'#ffb59a'),(.54,1.9,'#58b0ff'),(1,1.9,'#58b0ff')],parla={'hipotalamus':[(0,.8),(1,1.2)]},nabiz=(1.4,),damar={'ten_damar':[(.3,1.),(.6,.45)]},capa={'hed':(6.,-29,37.5),'sim':(-7.6,-29,38.5),'usu':(-13,-8,58)},ek=ek)
def kaslar(G):
    """titreyen kol ve bacak kasları + beyinden kaslara giden emir"""
    g=np.random.default_rng(7);m=akim_kat(vet('#ff9a88',.5,.26,.10,.16,2.,.9),1.1,('#5a1000','#ff5a18','#ffd890'));KP=[];L=[((18.6,-.6,56),(23.2,-1.,40),2.5),((8.6,-2.6,2),(9.6,-3.4,-33),4.0)];K=40;q=np.linspace(0,1,K);P=[];R_=[]
    for a,b,r in L:
        for s_ in(1,-1):
            for j in range(9):
                an=j*2.4;rr=r*.62*math.sqrt(j/9);p=_yolk([(s_*a[0],a[1],a[2]),(s_*b[0],b[1],b[2])],K);z=np.sin(q*math.pi)**.7;P.append(p+np.c_[rr*math.cos(an)*z,rr*math.sin(an)*z-.8,0*z]);R_.append(r*.34*(.22+.78*z))
    P=np.array(P);R_=np.array(R_);v,f=boru(P,R_,9);w=np.tile(np.arange(K).repeat(9),len(P));st=1-.2*(np.sin(w*2.2)>.2)[:,None];o=ob(mesh('kas',v,f,m,col=C('#c4353a')*st));akim_ac(o);fz=np.repeat(g.uniform(0,6,len(P)),K*9);om=_yolk(G.OM,120);YL=[]
    for p,z in((G.kol,67),(G.bac,31)):
        i=int(np.argmin(np.abs(om[:,2]-z)))
        for q_ in(p,_ayna(p)):y=_yolk(q_,120)[:62];YL.append(_eskit(np.concatenate([[[0,0,86.],[0,2,82]],om[:i],y])))
    A_=Akis(YL,'#fff08a',160,.62,.55,2.4,5)
    EL_=[isikli(1.,'#4ab0ff',.14) for _ in range(2)]
    def fn(u,t,_):
        for o_,s_ in zip(EL_,(1,-1)):koy(o_,(s_*30.6,-3.2,3.5),5.5*ss(.16,.32,u)*(1-ss(.60,.70,u))+1e-3)
        k=ss(.62,.72,u);d=k*np.c_[.30*np.sin(t*62+fz),0*fz,.22*np.sin(t*55+fz*2)]*np.sin(w/(K-1)*math.pi)[:,None];upd(o,v+d);akim_yaz(o,k*(.24+.14*np.sin(t*20+fz)));o.hide_render=bool(u<.40);A_.kare(t,float(u>.50),.55,bas=np.clip((u-.50)/.16,0,1));titre(t,.8*ss(.62,.72,u))
    return fn
def _eskit(P,n=160):l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,l[-1],n);return np.stack([np.interp(q,l,P[:,i]) for i in range(3)],1)
def v11():return govde_sahne([(0,(128,.10,.04,(6,0,44))),(.22,(116,.30,.03,(12,0,34))),(.38,(50,.46,.05,(28,-3,10))),(.56,(150,.06,.04,(0,0,40))),(1,(142,-.14,.03,(0,0,22)))],damar={'ten_damar':[(.04,1.6),(.30,.30),(1,.30)],'atar':[(.04,1.),(.30,.8)]},ten=[(0,1.4,'#ff9a6a'),(.10,1.4,'#ff9a6a'),(.34,1.8,'#58b0ff'),(.62,1.6,'#58b0ff'),(1,1.7,'#ff8a4a')],parla={'beyin':[(.42,0),(.52,.9),(1,.4)],'omurilik':[(.46,0),(.58,.6)]},nabiz=(1.4,),capa={'elk':(30.6,-5.5,3.),'kask':(20.8,-4.2,48.)},ek=kaslar)
def v12():return govde_sahne([(0,(150,-.20,.04,(0,0,44))),(.30,(118,.06,.04,(0,0,50))),(.46,(48,-.10,.03,(1.4,-1,49))),(.68,(44,.10,.03,(1.4,-1,49))),(.84,(70,-.10,.04,(0,0,54))),(1,(76,.06,.04,(0,0,54)))],ten=[(0,1.3,'#ffa07a'),(.28,2.,'#ff4a20'),(1,1.8,'#ff5a2c')],parla={'kalp':[(.38,0),(.50,.8),(.75,.3)],'akciger':[(.72,0),(.82,.55),(1,.4)],'karaciger':[(0,0),(.2,.6),(.4,.1)]},nabiz=(1.2,2.3,.40,.58),nefes=(.3,1.0,.66,.82),gizle=('bagirsak',),capa={'klp':(1.6,-7.4,47.5)})
def demir(G):
    """kandaki demir tanecikleri azalır; mesanede idrar koyulaşır"""
    g=np.random.default_rng(6);p=np.concatenate([_yolk([(x,y-1.5,z) for x,y,z in G.at['aort']],120)]);n=130;i=g.integers(0,120,n);FE=Toplu(n,mat('fe','#ff7a4a','#ffe0c0',.8,.18,ic=.35),3);d=g.normal(0,.55,(n,3))*[1.3,.5,1];f=g.random(n);s=g.uniform(.24,.42,n);v,q=kure(1,5);mm=mat('mes','#ffc8b8','#ffffff',.8,.2,ic=.05,camsi=True,alfa=.14);ob(mesh('mes',v*[5.2,4.2,4.8],q,mm),(0,-3.2,9.)).visible_shadow=False;um=mat('idr','#ffe88a','#fff8d0',.6,.10,ic=.18);I_=ob(mesh('idr',np.zeros_like(v),q,um),(0,-3.2,9.));UR=[_yolk([(s_*4.6,2.6,29),(s_*3.4,2.4,22),(s_*2.6,1.4,15),(s_*1.6,-1.,11)],160) for s_ in(1,-1)]
    for y in UR:tek(y,.38,'urt',mat('urt','#ffe0a0','#ffffff',.7,.25,ic=.12),10)
    A_=Akis(UR,'#ffd24a',50,.5,.3,1.6,4);c0,c1=np.array(linlin('#ffec9a')),np.array(linlin('#c86a08'))
    def fn(u,t,_):
        k=ss(.26,.48,u);w=(i/120+t*.10)%1;P=p[(w*119).astype(int)]+d;FE.kare(P,s*np.clip((1-.88*k-f)*8,0,1)*(1-ss(.5,.56,u))+1e-4);h=lerp(-.35,.30,ss(.5,.95,u));y=v*[4.9,3.9,4.5];y[:,2]=np.minimum(y[:,2],h*4.5);upd(I_,y);c=c0*(1-ss(.66,.92,u))+c1*ss(.66,.92,u);um.node_tree.nodes['RENK'].outputs[0].default_value=(*c,1);A_.kare(t,.6*(u>.5)*(1-.6*ss(.7,.9,u)),.3)
    return fn
def v13():return govde_sahne([(0,(60,-.40,.03,(-3,0,41))),(.16,(54,-.44,.02,(-3,0,41))),(.36,(58,-.10,.03,(0,0,42))),(.50,(56,.0,.03,(0,0,40))),(.66,(58,.10,.0,(0,0,28))),(.84,(48,-.10,.0,(0,0,14))),(1,(46,.06,.0,(0,0,13)))],akis=[('karaciger','kalp',HP,.08,.30,60)],parla={'karaciger':[(.0,0),(.10,1.),(.5,.3)],'bobrek':[(.50,0),(.62,.8),(1,.2)]},ten=[(0,1.6,'#ff6a3c'),(1,1.6,'#ff6a3c')],nabiz=(1.6,),gizle=('bagirsak','mide'),capa={'hep':(-6,-7.4,42),'dem':(1.4,-1.2,38.5),'idr':(1.5,-7.5,8.)},ek=demir)
def v9():
    """sıcakta savunma hücreleri hızlanır; virüs çoğalamaz"""
    lens(34);fon();isik(1.7,1.05);g=np.random.default_rng(8);K1=Kume();dip(180,10.,('#e0604a','#a03a2a'),'#6a1c14');n=7;AK=[akyuvar(r,'#e4ecff','#4f63c8',i+1,.62) for i,r in enumerate((2.1,1.9,2.2,1.8,2.,1.9,2.1))];[setattr(x,'hide_render',True) for a in AK for x,_ in a[3]];MM=[mikrop(.85,26) for _ in range(7)];Y0=np.array([(-4.4,.4,8.4),(4.2,.8,6.2),(-3.2,1.6,1.2),(3.6,.2,-1.6),(-4.2,.6,-5.6),(2.6,1.2,-8.2),(.4,3.,3.8)]);Y1=np.array([(-.6,-.4,9.6),(1.2,-.4,3.4),(-4.8,-.2,4.2),(-.2,-.6,-2.6),(-.8,-.4,-8.6),(5.2,.2,-5.4),(4.6,1.6,9.6)]);IS=Toplu(130,parla_mat('#ff9a3a',1.5),2);ip=g.uniform([-9,-4,0],[9,3,1],(130,3));ff=g.random(130);K1.bitti();K2=Kume()
    def hucre2(p,renk,ck):
        v,f=kure(1,5);o=ob(mesh('h2',v*(1+gur(v+p[2],1.6,.06))[:,None]*4.3,f,mat('h2'+renk,renk,'#ffffff',.95,.2,ic=.10,camsi=True,alfa=.22,tane=.2,tolc=.6)),p);o.visible_shadow=False;kv,kf=kure(1,4);ob(mesh('ck2',kv*(1+gur(kv,1.5,.10))[:,None]*1.35,kf,et('ck2'+ck,ck,ck,'#ffffff',.5,.3,ic=.12,lek=.8,tb=.3)),np.array(p)+[.6,.8,.3])
    PA,PB=np.array([-.3,0,5.4]),np.array([.3,0,-5.4]);hucre2(PA,'#7fc0ff','#3a62c8');hucre2(PB,'#ff9a6a','#c8482a');v,f=kure(1,3);D=fib(12);vv,vf=birlestir([(v,f)]+[(kure(1,1)[0]*.24+d*1.08,kure(1,1)[1]) for d in D]);vf=np.array(vf);m1=mat('vr','#b8f04a','#f8ffe0',.85,.22,ic=.24);nv=96;e=np.array(sec(nv,((-3.6,3.6),(-3.5,.6),(-3.6,3.6)),1.02,kabul=lambda p:np.linalg.norm(p)<3.5 and np.linalg.norm(np.array(p)-[.6,.8,.3])>1.8));nv=len(e);sr=np.argsort(np.argsort(np.linalg.norm(e-[-1.5,-2,0],axis=1)))/nv;VA=Cok(nv,vv,vf,m1);VB=Cok(nv,vv,vf,m1);IS2=Toplu(60,parla_mat('#ff9a3a',1.4),2);i2=g.uniform([-5,-5,0],[5,-4,1],(60,3));f2=g.random(60);K2.bitti()
    def kare(u,t):
        b=u<.50;K1.gor(b);K2.gor(not b)
        if b:
            isi_=ss(.16,.26,u);h=ss(.02,.18,u)*.22+ss(.20,.42,u)*.78
            for i,(a,E) in enumerate(zip(AK,MM)):p=Y0[i]*(1-h)+Y1[i]*h+[.3*math.sin(t*(1+2*isi_)+i),0,.3*math.cos(t*1.3+i)];d=Y1[i]-p;L_=np.linalg.norm(d);d=d/(L_+1e-3);ye=ss(.34+.012*i,.44+.012*i,u);aky_kare(a,p,t*(1+isi_)+i,AK_R[i],d,.55*ss(.2,.26,u)*(1-ye)+.12);koy(E[0],Y1[i]+[.1*math.sin(t*2+i),-.9,0],1-.55*ye,(t*.4+i,t*.3,0))
            w=(ff+t*.22)%1;IS.kare(np.c_[ip[:,0]+.4*np.sin(t*2+ff*20),ip[:,1],-13+26*w],.36*np.sin(w*math.pi)*isi_+1e-4);kamera(lerp(37,33,u*2),lerp(-.30,.20,u*2),lerp(.08,.03,u*2),(0,0,.4));anc('hcr',np.array(AK[1][0].location)+[0,-1.8,0]);anc('nor',(0,0,0));anc('sic',(0,0,0))
        else:
            q=ss(.54,.90,u);k=np.clip((q*1.05-sr)*10,0,1);kb=np.clip((q*.045-sr)*60,0,1);j=.10*np.sin(t*2+e*9);VA.kare(PA+e+j,.42*k+1e-4);VB.kare(PB+e+j,.42*kb+1e-4);w=(f2+t*.3)%1;IS2.kare(np.c_[i2[:,0],i2[:,1],-10.5+10*w],.30*np.sin(w*math.pi)+1e-4);kamera(lerp(33,38,ss(.5,.8,u)),lerp(-.30,.18,ss(.5,1,u)),.03,(0,0,0));anc('nor',PA+[-2.6,-3.4,-1.6]);anc('sic',PB+[-2.4,-3.4,1.4]);anc('hcr',(0,0,0))
    return kare
AK_R=(2.1,1.9,2.2,1.8,2.,1.9,2.1)
def v5():
    """ayar 37'ye iner; damarlar genişler, ter ve ısı dışarı çıkar"""
    lens(34);fon();g=np.random.default_rng(9);K1=Kume();B=Bey();T=Termostat(3.5);T.E.location=KD;KB=Bagla(B.h+[0,-.3,-.7],KD+[0,-.4,3.4]);K1.bitti();K2=Kume();isik(1.9,1.05);b=Blok(kil=False);DD=DamarDar(b);UST=[(x,y) for x,y in np.array(sec(34,((-8,8),(.2,9),(0,.1)),1.25))[:,:2]];n=len(UST);dm=mat('ter','#9fd8f4','#ffffff',.6,.05,ic=.06,camsi=True,alfa=.35);dm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;TR=Toplu(n,dm,4);tr=g.uniform(.34,.78,n);tf=g.random(n);JU=min(range(n),key=lambda i:abs(UST[i][0]-2.2)+.4*abs(UST[i][1]-3));YV=[];tb=mat('knl','#8ad8ff','#ffffff',.8,.2,ic=.18,camsi=True,alfa=.5)
    for x in(-7.2,-2.2,2.9,7.6):
        z=np.linspace(0,1,160);p=np.c_[x+.28*np.sin(z*26),0*z-.42,-6.2+z*6.2];y=tek(p,.16,'knl',tb,10);a=np.linspace(0,1,150);yk=np.c_[x+.95*np.sin(a*19)*np.sin(a*math.pi)**.5,-.55+.25*np.cos(a*23),-6.9+.95*np.cos(a*31)*np.sin(a*math.pi)**.5];tek(yk,.20,'bez',mat('bzt','#6ab8f0','#ffffff',.7,.25,ic=.16),10);YV.append(p)
    SU=Akis(YV,'#bff0ff',60,.24,.25,1.8,4);IS=Toplu(170,parla_mat('#ff8a2a',1.5),2);ip=g.uniform([-9,-1.5,0],[9,5,1],(170,3));fi=g.random(170);al=al_mesh(.30);AL=[(ob(al),j%2*0,g.random(),g.normal(0,.10,2),g.uniform(0,6.28,3)) for j in range(60)];K2.bitti();Y0=b.dam[0][0]
    def kare(u,t):
        a=u<.36;K1.gor(a);K2.gor(not a)
        if a:h=lerp(39,37,ss(.06,.28,u));B.kare(t,.5);T.kare(h,39);KB.kare(t,1.);kamera(lerp(37,31,ss(0,.36,u)),lerp(-.24,.14,ss(0,.36,u)),.05,(0,0,lerp(-.6,-1.8,ss(0,.36,u))));anc('trm',KD+[2.6,-1.2,2.4]);anc('dam',(0,0,0));anc('ter',(0,0,0))
        else:
            k=ss(.42,.60,u);DD.kur(lerp(.62,1.55,k),lerp(.5,2.3,k));b.ust.renk(np.clip(b.ust.col*(1-.38*k)+C('#ff5a40')*.38*k,0,1));w=np.clip(ss(.54,.84,u)*1.7-tf*.7,0,1);TR.kare(np.c_[[p[0] for p in UST],[p[1] for p in UST],tr*w*.42],tr*w+1e-4);SU.kare(t,ss(.50,.58,u),.5);q=(fi+t*.34)%1;s=ss(.56,.70,u);IS.kare(np.c_[ip[:,0]+.5*np.sin(t*2+fi*20),ip[:,1],-3.+13*q],.34*np.sin(q*math.pi)*s+1e-4)
            for o,_,f_,e,r in AL:x=lerp(-17,17,(f_+t*.09)%1);i=np.argmin(np.abs(Y0[:,0]-x));koy(o,Y0[i]+[0,-.42*lerp(.62,1.55,k)-.2+e[0]*.3,e[1]*2],.5+.7*k,r+t)
            kamera(lerp(23,28,ss(.36,.7,u)),lerp(-.30,.24,ss(.36,1,u)),lerp(.10,.24,ss(.5,.9,u)),(0,0,lerp(-4.2,-.6,ss(.42,.72,u))));anc('dam',(-3.4,-1.2,-5.5));anc('ter',(UST[JU][0],UST[JU][1],.8));anc('trm',(0,0,0))
    return kare
def v6():
    """ilaç, prostaglandin yapan enzimin yuvasını kapatır; ayar iner"""
    lens(34);fon(renk='#4a1236');isik(1.7,1.05);g=np.random.default_rng(10);K1=Kume();dip(140,11.,('#8a5a7a','#5a3a5a'),'#2c1028');EN=[];kv,kf=kure(1,6);YE=[np.array(p,float) for p in((-3.1,0,5.4),(3.3,.4,1.2),(-2.6,.2,-4.6))]
    for i,p in enumerate(YE):
        c=np.array([.35,-1.,.15]);c/=np.linalg.norm(c);a=np.arccos(np.clip(kv@c,-1,1));w=kv*(1+gur(kv+i*3,1.4,.26)+gur(kv+i,3.4,.08))[:,None]*2.35;w=w-c*(1.9*np.exp(-(a/.36)**2.6))[:,None];k=np.exp(-(a/.40)**4)[:,None];EN.append((ob(mesh('enz',w,kf,vet('#fff0c8',.6,.26,.12,.25,2.,.9),col=C('#4aa8d8')*(1-k)+C('#1a4a78')*k),p),p+c*1.55))
    MP=molk(PG,.44);n=66;PR=[(ob(MP),i%3,g.random(),g.normal(size=3),g.uniform(0,6.28,3)) for i in range(n)];hm=mat('hpA','#ff4a3a','#ffd8c8',.8,.14,ic=.12);hb=mat('hpB','#f8f4ec','#ffffff',.8,.14,ic=.12);H1=bos();z=np.linspace(0,1,40);r=1.25*np.sqrt(np.clip(1-((z-.0)*1.0)**8,0,1));HA=tek(np.c_[z*2.6,0*z,0*z],r,'hA',hm,32);HB=tek(np.c_[-z*2.6,0*z,0*z],r*.97,'hB',hb,32);HA.parent=H1;HB.parent=H1;tv,tf=kure(1,3);IM=mesh('ilc',np.concatenate([tv*(1+gur(tv,1.6,.2))[:,None]*.62,tv*.42+[.72,0,.25],tv*.38+[-.62,0,.38]]),np.concatenate([tf,tf+len(tv),tf+2*len(tv)]),mat('ilc','#fff4e0','#ffffff',.9,.18,ic=.35));m=40;IL_=[(ob(IM),i if i<3 else -1,g.random(),g.normal(size=3),g.uniform(0,6.28,3)) for i in range(m)];K1.bitti();K2=Kume();B=Bey();T=Termostat(3.5);T.E.location=KD;KB=Bagla(B.h+[0,-.3,-.7],KD+[0,-.4,3.4]);MQ=molk(PG,.36,'pg2');P2=[(ob(MQ),.52+.12*g.random(),g.normal(size=3),g.uniform(0,6.28,3)) for _ in range(20)];K2.bitti()
    def kare(u,t):
        b=u<.46;K1.gor(b);K2.gor(not b)
        if b:
            hp=np.array([4.6,-3.,12.])*(1-ss(-.04,.10,u))+np.array([1.6,-3.2,8.2])*ss(-.04,.10,u);ac=ss(.12,.18,u);koy(H1,hp+[0,0,.2*math.sin(t*2)],1-ss(.20,.27,u)+1e-3,(.2,.5+.2*math.sin(t),.2));HA.location=(1.7*ac,0,0);HB.location=(-1.7*ac,0,0)
            for i,(o,p) in enumerate(EN):o.rotation_euler=(0,0,0);o.scale=(1+.03*math.sin(t*6+i)*(1-ss(.26,.32,u)),)*3
            dur=[.27,.30,.33]
            for o,j,f_,e,r in PR:
                y=(f_+t*.30)%1;dg=u*0+ (u-y/.30/(N/30));ok=dg<dur[j];e_=np.array([.5*e[0],-1-.3*abs(e[1]),.5*e[2]]);e_/=np.linalg.norm(e_);p=EN[j][1]+e_*(.4+6.*y)*[1.6,.6,1.6]+[0,-.4,0];koy(o,p,(min(1,y*6)*(1-ss(.85,1,y)) if ok else 0)+1e-3,r+t)
            for o,j,f_,e,r in IL_:
                w=ss(.17,.21+.02*f_,u)
                if j>=0:q=ss(.19+.03*j,.27+.03*j,u);p=hp*(1-q)+(EN[j][1]+[-.02,-.10,0])*q;koy(o,p,1.35*w+1e-3,(r+t)*(1-q)+np.array([0,.3,.3])*q)
                else:koy(o,hp+e*[2.6,.8,2.8]*(ss(.17,.40,u))*1.5+[0,-1,-4*ss(.2,.46,u)],.62*w+1e-3,r+t)
            kamera(lerp(33,29,ss(0,.46,u)),lerp(-.28,.18,ss(0,.46,u)),.04,(0,0,lerp(2.4,.6,ss(0,.3,u))));anc('ilc',IL_[1][0].location if u>.2 else hp);anc('enz',YE[0]+[0,-2.4,-.6]);anc('trm',(0,0,0))
        else:
            hd=lerp(39,37,ss(.52,.70,u));T.kare(hd,lerp(39,37.6,ss(.60,.95,u)));B.kare(t,.9-.6*ss(.5,.7,u));KB.kare(t,1.)
            for o,z,e,r_ in P2:w=ss(z-.04,z+.08,u);e_=e/np.linalg.norm(e)*[1,-1 if e[1]>0 else 1,1];h=B.h+e_*[1.35,1.4,1.0];koy(o,h+e_*[7,2,6]*w,1-w+1e-3,r_+t*w)
            kamera(lerp(31,36,ss(.46,.62,u)),lerp(-.24,.20,ss(.46,1,u)),.05,(0,0,-.6));anc('trm',KD+[2.6,-1.2,2.4]);anc('ilc',(0,0,0));anc('enz',(0,0,0))
    return kare
def olcer(G):
    """dijital derece 38.0 gösterir; sonra ense ve beyin uyarısı"""
    E=bos();bz=et('drc','#f6f8fc','#eef2f8','#ffffff',.5,.2,ic=.12,lek=.05,tb=.0,to=.5,coat=1.);L=[kutu_('gv',(15.,5.,30.),bz,2.4),kutu_('ek',(11.5,1.,10.),mat('ek','#0e1c30','#6ab8ff',.4,.12,ic=.05),.9,(0,-2.4,6.)),kutu_('dg',(5.,1.4,3.2),mat('dg','#2a8af0','#d0ecff',.6,.2,ic=.16),1.,(0,-2.5,-6.5)),kutu_('bg',(6.5,3.6,14.),bz,1.6,(0,0,21))];z=np.linspace(0,1,40);L.append(tek(np.c_[0*z,0*z,27+z*9],1.5*np.sqrt(np.clip(1-z**8,0,1)),'uc',mat('uc','#dfe6ee','#ffffff',.7,.12,ic=.12),24));ym=isima('rk','#ff7a2a',1.3);y=yazi3('38.0',5.6,ym);y.location=(0,-3.2,6.);L.append(y)
    for o in L:o.parent=E;o.visible_shadow=False
    HL=[(isikli(1.,'#ff3a20',.35),np.array(p,float),r) for p,r in(((0,4.4,73),5.),((0,-1.,86),8.5))]
    def fn(u,t,_):
        v=lerp(36.6,38.0,ss(.06,.30,u));y.data.body='%.1f'%v;k=ss(-.10,.06,u);c=ss(.46,.60,u);koy(E,(0+34*c,-24,54-16*(1-k)),1.*(c<.99)+1e-3,(.05*math.sin(t),.0,lerp(-.35,.10,ss(0,.5,u))));
        for i,(o,p,r) in enumerate(HL):koy(o,p,r*ss(.58+.10*i,.68+.10*i,u)*(1+.12*math.sin(t*7+i))+1e-3)
    return fn
def v7():return govde_sahne([(0,(118,-.10,.03,(0,0,58))),(.40,(104,.08,.03,(0,0,58))),(.62,(58,.85,.04,(0,0,78))),(1,(54,.60,.05,(0,0,79)))],ten=[(0,1.2,'#ff9a6a'),(.4,1.7,'#ff5a2c'),(1,1.7,'#ff5a2c')],parla={'beyin':[(.62,0),(.76,.6),(1,.3)],'omurilik':[(.54,0),(.64,.8)]},nabiz=(1.7,),capa={'drc':(5.5,-27,46),'ens':(3.4,4.5,73.)},ek=olcer)
exec(RUN)
