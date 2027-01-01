"""ortak.py: bölümler arası paylaşılan parçalar (07, 08 ve 05'ten alındı). kit.py ve govde.py'den SONRA:
exec(open(os.path.join(_d,'ortak.py')).read())
boru = keskin dönüşte boğulmayan tupler; tek = tek boru nesnesi; Toplu = n küre tek mesh; Simsek; El (kemikli saydam el); Kabarcik; protein; kristal/BUZ = buz; DamarDar = Blok damarlarını daraltıp genişletir."""
MV='#58b8ff'
def akim_kat(m,g=.95,renk=('#08226e','#1f78ff','#8fd2ff')):
    """malzemeye 'Akim' (0..1) köşe değerini mavi ışık olarak ekler"""
    n=m.node_tree.nodes;L=m.node_tree.links;a=n.new('ShaderNodeAttribute');a.attribute_name='Akim';r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=0;e[0].color=(0,0,0,1);e[1].position=1;e[1].color=(*linlin(renk[2]),1)
    for p,c_ in((.3,renk[0]),(.65,renk[1])):q=e.new(p);q.color=(*linlin(c_),1)
    L.new(a.outputs['Fac'],r.inputs[0]);em=n.new('ShaderNodeEmission');em.inputs[1].default_value=g;L.new(r.outputs[0],em.inputs[0]);o=[x for x in n if x.type=='OUTPUT_MATERIAL'][0];s=o.inputs[0].links[0].from_socket;ad=n.new('ShaderNodeAddShader');L.new(s,ad.inputs[0]);L.new(em.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],o.inputs[0]);return m
def akim_ac(o):o.data.attributes.new('Akim','FLOAT','POINT')
def akim_yaz(o,k):o.data.attributes['Akim'].data.foreach_set('value',np.clip(k,0,1).astype(np.float32));o.data.update()
class Toplu:
    """n küre, tek mesh; kare(P (n,3), s (n,))"""
    def __init__(o,n,m,sub=2,golge=False):o.b,f=kure(1,sub);o.n=n;o.o=ob(mesh('toplu',np.zeros((n*len(o.b),3)),(f[None]+np.arange(n)[:,None,None]*len(o.b)).reshape(-1,3),m));o.o.visible_shadow=golge
    def kare(o,P,s):upd(o.o,(np.asarray(P)[:,None]+o.b[None]*np.broadcast_to(np.asarray(s,float),(o.n,))[:,None,None]).reshape(-1,3))
def boru(P,R,ns=7):
    """tupler gibi, ama çerçeve yol boyunca taşınır: keskin dönüşte boğulma olmaz"""
    P=np.asarray(P,float);N,K=P.shape[:2];R=np.asarray(R,float);R=np.broadcast_to(R if R.ndim==0 else R.reshape(N,-1),(N,K));T=np.gradient(P,axis=1);T/=np.linalg.norm(T,axis=2)[...,None]+1e-9;X=np.zeros_like(P);e=np.eye(3)[np.argmin(np.abs(T[:,0]),1)];x=e
    for k in range(K):x=x-(x*T[:,k]).sum(1)[:,None]*T[:,k];x=x/(np.linalg.norm(x,axis=1)[:,None]+1e-9);X[:,k]=x
    Y=np.cross(T,X);a=np.linspace(0,2*math.pi,ns,endpoint=False);V_=P[:,:,None]+R[...,None,None]*(np.cos(a)[None,None,:,None]*X[:,:,None]+np.sin(a)[None,None,:,None]*Y[:,:,None]);return V_.reshape(-1,3),(izgara(K,ns,True)[None]+np.arange(N)[:,None,None]*K*ns).reshape(-1,4)
def tek(P,R,ad,m,ns=10,col=None):v,f=boru([P],np.broadcast_to(R,(1,len(P))),ns);return ob(mesh(ad,v,f,m,col=col))
class Simsek:
    """yol boyunca titreyen ince akım telleri"""
    def __init__(o,yol_,n=3,gen=.5,r=.05,renk='#bfe8ff',guc=3.2,K=60,hiz=9):
        o.p=_yolk(yol_,K);o.n,o.gen,o.r,o.h=n,gen,r,hiz;m=bpy.data.materials.new('sim');m.use_nodes=True;P=m.node_tree.nodes;P.clear();e=P.new('ShaderNodeEmission');e.inputs[0].default_value=(*linlin(renk),1);e.inputs[1].default_value=guc;u=P.new('ShaderNodeOutputMaterial');m.node_tree.links.new(e.outputs[0],u.inputs[0]);v,f=tupler(np.repeat(o.p[None],n,0),r,5);o.o=ob(mesh('sim',v,f,m));o.o.visible_shadow=False
    def _y(o,s):
        g=np.random.default_rng(s);K=len(o.p);Z=np.zeros((o.n,K,3))
        for a,d in((1.,5),(.6,11),(.35,24)):
            x=g.normal(0,a,(o.n,d+2,3))
            for i in range(o.n):
                for j in range(3):Z[i,:,j]+=np.interp(np.linspace(0,d+1,K),np.arange(d+2),x[i,:,j])
        return Z*np.minimum(1,np.minimum(np.linspace(0,1,K),np.linspace(1,0,K))*8)[None,:,None]
    def kare(o,t,k=1.,bas=1.,p=None):
        o.o.hide_render=bool(k<.02)
        if k<.02:return
        a=int(t*o.h);w=t*o.h-a;Z=o._y(a)*(1-w)+o._y(a+1)*w;q=np.linspace(0,1,len(o.p));P=(o.p if p is None else p)[None]+Z*o.gen;R=o.r*k*(1-ss_(q,bas-.03,bas+.001) if bas<1 else np.ones(len(q)))*(1-.6*np.abs(2*q-1)**6);upd(o.o,tupler(P,np.repeat(R[None],o.n,0)+1e-4,5)[0])
# ---------- tel tutan el (cm). Avuç kameraya (-y), ön kol aşağı, tel x boyunca ----------
TEL=np.array([0,-2.35,4.9]);PX=(-3.1,-1.05,1.05,3.0);PB=(.90,1.03,1.,.80)
def parmak_yol(i,a):
    x=PX[i];p=np.array([x,.1,6.1-.12*(x-.5)**2]);A_=np.cumsum([lerp(.10,1.42,a),lerp(.12,1.72,a),lerp(.06,1.0,a)]);R=[p]
    for L_,q in zip((3.7,2.5,2.0),A_):p=p+PB[i]*L_*np.array([.10*x/3*(1-a)*1.6,-math.sin(q),math.cos(q)]);R.append(p)
    return R
def bas_yol(a):return [np.array([2.2,-.4,-2.2])*(1-a)+np.array([2.2,-.6,-2.])*a,np.array([5.2,-1.6,1.6])*(1-a)+np.array([4.5,-3.0,1.5])*a,np.array([7.2,-2.2,4.6])*(1-a)+np.array([2.7,-5.2,3.0])*a,np.array([8.1,-2.4,6.9])*(1-a)+np.array([.5,-5.7,3.3])*a]
class El:
    def __init__(o,h=.27,tel=True,ten=.62):
        g=[np.arange(a,b,h,dtype=np.float32) for a,b in((-6.6,10),(-8.2,5),(-37,17.5))];o.g,o.h=g,h;P=np.stack(np.meshgrid(*g,indexing='ij'),-1);o.kz=int(np.searchsorted(g[2],-4.));o.P=P[:,:,o.kz:]
        Q=P*np.array([1,1.22,1],np.float32);D=_kap(Q,(0,.2,-3.2),(0,.4,-17),2.55,4.1);D=_sm(D,_kap(Q,(0,.4,-17),(0,.4,-44),4.1,4.5),2.5)
        for x in PX:D=_sm(D,_kap(P,(x*.55,.1,-2.6),(x,.1,5.7-.12*(x-.5)**2),1.35,1.12),1.0)
        D=_sm(D,_el(P,(2.5,-.8,-.4),(1.75,1.5,3.)),1.2);o.D=_sm(D,_el(P,(-2.7,-.6,.4),(1.3,1.3,3.4)),1.1)
        o.m=mat('ten','#c9745c','#ffc4a8',ten,.35,ic=.10,camsi=True,alfa=.17);o.m.node_tree.nodes['CAM'].inputs[4].default_value=.62;o.m.node_tree.nodes['P'].inputs['Base Color'].links and None;o.ten=ob(bpy.data.meshes.new('el'));o.ten.visible_shadow=False
        # kemik
        km=et('kem','#efe2c8','#d8c29a','#fffaf0',.5,.35,ic=.10,lek=.7,tb=.15);B=[];up=lambda n:1+.45*np.exp(-(np.linspace(0,1,n)/.13)**2)+.45*np.exp(-((1-np.linspace(0,1,n))/.13)**2);o.up=up
        for a,b_,r in(((-1.5,.6,-4.4),(-1.9,.8,-40),.62),((1.5,.6,-4.2),(1.9,.8,-40),.72)):B.append((_yolk([a,b_],30),r*up(30)))
        for x in PX:B.append((_yolk([(x*.5,.3,-2.4),(x,.2,5.5-.12*(x-.5)**2)],20),.44*up(20)))
        g_=np.random.default_rng(3)
        for i in range(8):p=np.array([(i%4-1.5)*1.02+.15*(i//4),.3+.15*(i%2),-2.75-.95*(i//4)]);B.append((_yolk([p-[.42,0,.1],p+[.42,0,-.1]],8),np.array([.2,.48,.58,.62,.62,.58,.48,.2])))
        o.kem=Damarli('kem',B,km,9);v,f=tupler(np.zeros((15,14,3))+np.linspace(0,1,14)[None,:,None],.3,8);o.pk=ob(mesh('pk',v,f,km))
        # kaslar: 0-3 kapatan (önde), 4-6 açan (arkada)
        o.KS=[];K=70;q=np.linspace(0,1,K);o.q=q
        for i,x in enumerate(PX):o.KS.append((_yolk([(x*.72,-1.75,-35),(x*.80,-2.35,-20),(x*.42,-1.35,-5.2),(x*.5,-1.15,-1),(x*.96,-.95,5.4)],K),1.18,.34,.19,.125))
        for i,x in enumerate((-2.1,.2,2.3)):o.KS.append((_yolk([(x*.8,2.2,-35),(x*.9,2.9,-20),(x*.5,1.9,-5.2),(x*.8,1.55,0),(x*1.25,1.25,5.6)],K),.86,.32,.17,.115))
        cc=[];vv=[];ff=[];b=0
        for k,(p,r,m0,s0,te) in enumerate(o.KS):
            v,f=tupler([p],o.yar(k,0.)[None],14);w=np.repeat(q,14);et_=1-ss_(w,m0+.20,m0+.32);st=1-.20*(np.sin(np.tile(np.arange(14),K)*2*math.pi/14*5+w*3)>.3);c=(C('#c4353a')*et_[:,None]+C('#f4e2d2')*(1-et_)[:,None])*st[:,None];vv.append(v);ff.append(f+b);b+=len(v);cc.append(c)
        o.km=akim_kat(vet('#ff9a88',.45,.26,.10,.16,2.,.9));o.kas=ob(mesh('kas',np.concatenate(vv),np.concatenate(ff),o.km,col=np.concatenate(cc)));akim_ac(o.kas);o.W=np.concatenate([np.repeat(q,14)]*7);o.ki=np.repeat(np.arange(7),K*14)
        o.tm=mat('tnd','#f4e2d2','#ffffff',.4,.3,ic=.10);v,f=tupler(np.zeros((4,24,3))+np.linspace(0,1,24)[None,:,None],.12,7);o.tnd=ob(mesh('tnd',v,f,o.tm))
        if tel:
            x=np.linspace(-26,26,160);cu=et('cu','#e08a4a','#b8602a','#ffe0b0',.6,.22,ic=.08,lek=1.,tb=.1);v=[]
            for i in range(7):a=x*.55+i*2*math.pi/6;r=0 if i==6 else .40;v.append(np.c_[x,TEL[1]+r*np.cos(a),TEL[2]+r*np.sin(a)])
            v,f=tupler(np.array(v),.24,8);o.tel=ob(mesh('tel',v,f,cu));kl=et('kilf','#2b3038','#15181d','#b8c8d8',.4,.35,ic=.03,lek=1.,tb=.1)
            for s in(-1,1):tup(np.c_[s*np.linspace(8.4,30,12),np.full(12,TEL[1]),np.full(12,TEL[2])],1.0,kl,16)
        o.kare(0.,0.,0.)
    def yar(o,k,c):
        p,r,m0,s0,te=o.KS[k];q=o.q;m1=m0-.05*c;return te+(r*(1+.34*c)-te)*np.exp(-np.abs((q-m1)/(s0*(1-.18*c)))**2.4)*np.clip(q/.05+.35,0,1)
    def kare(o,a,kap,ac,akim=None):
        """a: 0 açık 1 kapalı; kap/ac: kasılma 0..1; akim(w,z,ki)->0..1"""
        D=o.D.copy();P=o.P;F=None;o.J=[parmak_yol(i,a) for i in range(4)]+[bas_yol(a)]
        for i,J in enumerate(o.J):
            R=np.array([1.12,.95,.85,.72])*(1.08 if i==4 else [.98,1.,1.,.86][i]);d=None
            for j in range(3):e=_kap(P,J[j],J[j+1],R[j],R[j+1]);d=e if d is None else _sm(d,e,.35)
            F=d if F is None else np.minimum(F,d)
        s=D[:,:,o.kz:];D[:,:,o.kz:]=_sm(s,F,.7);v,f,_,_=_mc(np.pad(D,1,constant_values=9.),0,spacing=(o.h,)*3);v=v-o.h+np.array([x[0] for x in o.g]);old=o.ten.data;o.ten.data=mesh('el',v,f[:,::-1].copy(),o.m);bpy.data.meshes.remove(old)
        PK=[];RK=[];T_=[]
        for i,J in enumerate(o.J):
            for j in range(3):PK.append(_yolk([J[j],J[j+1]],14));RK.append((.40-.05*j)*o.up(14))
            if i<4:
                n=[np.array([0,-.55,-.15*0])]+[None]*3;pp=[]
                for j in range(4):
                    d=J[min(j+1,3)]-J[max(j-1,0)];d=d/np.linalg.norm(d);n=np.array([0,-d[2],d[1]]);pp.append(J[j]+n*(.62-.08*j)*(1 if j else 1.))
                T_.append(_yolk([(PX[i]*.9,-.95,4.4)]+pp[1:],24))
        upd(o.pk,tupler(np.array(PK),np.array(RK),8)[0]);upd(o.tnd,tupler(np.array(T_),.12,7)[0])
        V_=[tupler([o.KS[k][0]],o.yar(k,kap if k<4 else ac)[None],14)[0] for k in range(7)];V_=np.concatenate(V_);upd(o.kas,V_);akim_yaz(o.kas,akim(o.W,V_[:,2],o.ki) if akim else 0*o.W)
def uclu(ad,renk,r,ic=.35):
    """histamin: halka + kuyruk gibi üçlü top"""
    v,f=kure(1,2);p=[(-.55,0,0,.62),(.35,.35,0,.5),(.45,-.45,.1,.5),(1.15,.1,0,.36)];return mesh(ad,np.concatenate([v*q[3]*r+np.array(q[:3])*r for q in p]),np.concatenate([f+i*len(v) for i in range(4)]),mat(ad,renk,'#fff4d8',.8,.25,ic=ic))
def protein(ad,renk,r,tohum=1,ic=.28):v,f=kure(1,4);return mesh(ad,v*(1+gur(v+tohum*7,1.5,.42)+gur(v+tohum*3,3.6,.14))[:,None]*r,f,mat(ad,renk,'#f6ffe0',.8,.25,ic=ic,tane=.3,tolc=3./r))
class Kabarcik:
    """üst deriyi alt deriden ayırır, araya sıvı koyar"""
    def __init__(o,b,R=6.6,y0=2.2,sev=1.,renk='#ffd98a'):
        # sev: ayrılma düzeyi; 1 kök katın altı, .5 üst derinin ortası
        o.b,o.R,o.y0,o.zs=b,R,y0,lambda x:zpap(x)*sev
        yuz_sil(b.on,lambda q:(np.abs(q[...,0]).max(1)<R)&((q[...,2]-o.zs(q[...,0])).max(1)>-.03)&((q[...,2]-o.zs(q[...,0])).min(1)<.03));x=np.linspace(-R,R,120)
        o.x=x;m=mat('sivi',renk,'#fff8e0',1.,.06,ic=.16,camsi=True,alfa=.42);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.s=ob(mesh('sivi',np.zeros((120*24,3)),izgara(120,24),m));y=np.linspace(0,16,40);X,Y=np.meshgrid(np.linspace(-W,W,150),y,indexing='ij');v=np.c_[X.ravel(),Y.ravel(),o.zs(X.ravel())-.04+.10*sev*np.sin(Y.ravel()*2.1)];o.t=ob(mesh('tab',v,izgara(150,40),et('tab','#f08a80','#d9605e','#ffd8cc',.5,.28,ic=.10,lek=.8,tb=.3)))
        g=np.random.default_rng(3);me=damla('pz','#ffe08a',.10,.5);o.P=[(ob(me),g.uniform(-.85,.85),g.random(),g.uniform(.5,1.6),g.uniform(0,6)) for _ in range(90)]
    def yuk(o,x,y):return np.clip(1-(x/o.R)**2-((y-o.y0)/(o.R*1.05))**2,0,1)**.62
    def kur(o,H,t,ek=lambda v:v.copy()):
        def fn(v):
            w=ek(v);u_=ss_(v[:,2],o.zs(v[:,0])-.02,o.zs(v[:,0])+.03);h=o.yuk(v[:,0],np.maximum(v[:,1],0));w[:,2]+=H*h*u_*(1+.02*math.sin(t*3));w[:,0]+=.10*H*h*u_*v[:,0]/o.R;return w
        o.b.kur(fn);p=o.b.ep;nv=42;c_=p.v.reshape(-1,nv,3).mean(1);h=H*o.yuk(c_[:,0],0*c_[:,0])*(c_[:,2]>o.zs(c_[:,0]));w=ek(p.v).reshape(-1,nv,3)+np.stack([.10*h*c_[:,0]/o.R,0*h,h+.02],-1)[:,None];p.def_(lambda v:w.reshape(-1,3));z0=o.zs(o.x)-.03;h=H*o.yuk(o.x,0*o.x);s=np.linspace(0,1,24)[None];Z=z0[:,None]+(h[:,None]+.05)*s;upd(o.s,np.stack([np.repeat(o.x[:,None],24,1),-.05-.42*np.sin(s*math.pi)*np.minimum(1,h[:,None]),Z],-1).reshape(-1,3))
        for q,x,f,s_,a in o.P:X=x*o.R;hh=H*float(o.yuk(np.array([X]),np.array([0.]))[0]);q.location=(X+.2*math.sin(t+a),-.25-.2*math.sin(f*9),float(o.zs(np.array([X]))[0])+hh*(.12+.76*((f+.04*t)%1)));q.scale=(s_*min(1,hh)+1e-3,)*3
def renk_yaz(o,c):o.data.color_attributes['Col'].data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel());o.data.update()
def norm_(o):o.data.update();n=np.zeros(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('normal',n);return n.reshape(-1,3)
def kristal(n=9,tohum=1,yari=False,boy=1.):
    """altıgen sivri buz çubukları kümesi; yari=True: yalnız +z yarısı (yüzeye oturan)"""
    g=np.random.default_rng(tohum);V=[];F=[];b=0
    for i in range(n):
        d=g.normal(size=3);d[2]=abs(d[2])+.5 if yari else d[2];d/=np.linalg.norm(d);L=boy*g.uniform(.55,1.15);r=L*g.uniform(.10,.17);x=np.cross(d,[.3,.9,.2]);x/=np.linalg.norm(x);y=np.cross(d,x);a=np.arange(6)*math.pi/3+g.uniform(0,1)
        for z,k in((-.12*L,.7),(.62*L,1.),(L,.06)):V.append(d*z+r*k*(np.cos(a)[:,None]*x+np.sin(a)[:,None]*y))
        for j in range(2):
            for k in range(6):q=(k+1)%6;F.append((b+j*6+k,b+j*6+q,b+j*6+6+q,b+j*6+6+k))
        b+=18
    return np.concatenate(V),np.array(F)
def buz_mat(alfa=.42,ic=.20):m=mat('buz','#bfe4ff','#ffffff',1.1,.07,ic=ic,camsi=True,alfa=alfa);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;return m
def buz_mesh(k=5,n=9,yari=False,m=None):m=m or buz_mat();return [mesh('buz',*kristal(n,i+1,yari),m,smooth=False) for i in range(k)]
def yon(d):return Vector(np.asarray(d,float).tolist()).to_track_quat('Z','Y').to_euler()
class DamarDar:
    """Blok damarları: kur(k_buyuk,k_ilmek,fn) yarıçap çarpanı; fn blok dönüşümü"""
    def __init__(o,b):
        v=b.dmr.v;n1=4*140*14;n3=12*40*8;R=[];
        for q,ns in((v[:n1],14),(v[n1:len(v)-n3],10),(v[len(v)-n3:],8)):R.append(np.repeat(q.reshape(-1,ns,3).mean(1),ns,0))
        o.b=b;o.c=np.concatenate(R);o.ilmek=np.zeros(len(v));o.ilmek[len(v)-n3:]=1;o.ilmek[n1:len(v)-n3]=.5;assert len(o.c)==len(v)
    def kur(o,k,ki=None,fn=lambda v:v):
        ki=k if ki is None else ki;q=(k*(1-o.ilmek)+ki*o.ilmek)[:,None];o.b.dmr.def_(lambda v:fn(o.c+(v-o.c)*q))
# ---------- ayak bileği (cm). Dış yan kameraya (-y), parmaklar +x, z yukarı, eklem (0,0,0) ----------
class Bag:
    """lifli bağ şeridi, tek mesh. kare(A,B,en,kop,dalga,isi_): kop lif başına 0..1 (kopup geri çekilme), dalga kolajen kıvrımı"""
    def __init__(o,n=60,gen=.75,kal=.22,r=.075,tohum=1,renk=('#f6e8d6','#e8c4b0'),K=22,m=None,orta=.5,sac=.10,ns=6):
        g=np.random.default_rng(tohum);o.n,o.K,o.r,o.ns=n,K,r*g.uniform(.8,1.25,n),ns;o.w=g.uniform(-1,1,n)*gen;o.t=g.uniform(-1,1,n)*kal*np.sqrt(np.clip(1.05-(o.w/gen)**2,.05,1));o.sc=np.clip(orta+g.normal(0,sac,n),.2,.8);o.ph=g.uniform(0,6.28,(n,3));o.d=g.normal(0,1,(n,2,3));o.q=np.linspace(0,1,K);o.bi=g.random(n)
        o.m=m or akim_kat(vet('#ffffff',.5,.3,.08,.1,2.,.8),1.,('#5a1000','#ff6a20','#ffe0a0'));v,f=boru(np.zeros((2*n,K,3))+o.q[None,:,None],.1,ns);k=np.repeat(np.tile(g.random(n),2),K*ns)[:,None];o.o=ob(mesh('bag',v,f,o.m,col=C(renk[0])*(1-k)+C(renk[1])*k));akim_ac(o.o)
    def kare(o,A,B,en,kop=0.,dalga=0.,isi_=0.,cek=.55,frek=26.):
        A,B,en=(np.asarray(x,float) for x in(A,B,en));L=B-A;Lb=np.linalg.norm(L);e=L/Lb;en=en-e*(en@e);en/=np.linalg.norm(en);no=np.cross(e,en);kop=np.broadcast_to(np.asarray(kop,float),(o.n,));P=np.zeros((2*o.n,o.K,3));R=np.zeros((2*o.n,o.K))
        for h in(0,1):
            s=o.sc[:,None]*o.q[None] if h==0 else 1-(1-o.sc[:,None])*o.q[None];u=o.q[None];ce=1-cek*kop[:,None]*(.6+.4*o.bi[:,None]);s=s*ce if h==0 else 1-(1-s)*ce;ya=1+.35*np.abs(2*s-1)**3;dl=dalga*np.minimum(1,np.minimum(s,1-s)*8);p=A+L*s[...,None]+en*((o.w[:,None]*ya+dl*.35*np.sin(s*frek+.35*o.ph[:,:1]))[...,None])+no*((o.t[:,None]*ya+dl*.5*np.cos(s*frek+.35*o.ph[:,:1]))[...,None]);p=p+(o.d[:,h][:,None]*.26*Lb*.35*(kop[:,None]*u**2.2)[...,None]);P[h*o.n:(h+1)*o.n]=p;R[h*o.n:(h+1)*o.n]=o.r[:,None]*(1-.85*kop[:,None]*u**5)
        upd(o.o,boru(P,R,o.ns)[0]);akim_yaz(o.o,np.repeat(np.tile(np.broadcast_to(np.asarray(isi_,float),(o.n,)),2),o.K*o.ns));o.P=P
class Ayak:
    """kemikli saydam ayak + alt bacak. kare(ic, uc, sis): ic içe dönme, uc parmak ucuna bükülme (radyan), sis şişlik 0..1"""
    PIV=np.array([0,0,-.6]);UC=dict(atfl=((-.2,-3.05,-1.2),(2.9,-.75,-2.1)),cfl=((-1.,-3.35,-2.3),(-2.9,-1.5,-5.0)),ptfl=((-1.8,-3.,-1.5),(-2.7,-1.0,-2.1)))
    def __init__(o,h=.42,kas=True,ten=.62,alfa=.13,bag=True,etli=False):
        km=et('kem','#f2e4ca','#d8bc94','#fffaf0',.5,.36,ic=.10,lek=.45,tb=.2,to=1.6);o.km=km
        tib=lambda P:_sm(_sm(_kap(P,(.2,1.,36),(.2,.7,3.4),1.35,1.75),_el(P,(.2,.5,1.9),(2.5,2.2,1.5)),1.),_el(P,(.2,2.7,.2),(1.4,.75,1.7)),.7)
        fib=lambda P:_sm(_kap(P,(-1.6,-2.2,36),(-1.1,-2.8,2.4),.62,.72),_el(P,(-.9,-3.05,-.4),(1.15,.75,2.2)),.8)
        o.bac=[ob(mesh('tib',*_ag(tib,((-4,5),(-3.4,4.4),(-2.4,37)),.26),km)),ob(mesh('fib',*_ag(fib,((-4,2),(-5,0),(-3.6,37)),.24),km))]
        def fk(P):
            D=_sm(_sm(_el(P,(.2,0,-1.2),(2.5,1.85,1.75)),_kap(P,(1.6,.2,-1.7),(3.7,.5,-2.3),1.35,1.35),.7),_el(P,(-2.,.1,-2.),(1.1,1.1,.8)),.5);k=_sm(_sm(_el(P,(-2.4,-.1,-4.7),(3.6,1.6,1.7)),_el(P,(-5.1,0,-5.2),(1.9,1.8,2.2)),1.),_kap(P,(-.5,-.5,-4.4),(3.4,-1.1,-4.6),1.3,1.25),.8);D=np.minimum(D,k);D=np.minimum(D,_el(P,(5.35,.9,-2.9),(.72,1.65,1.4)));D=np.minimum(D,_el(P,(5.3,-1.6,-4.7),(1.5,1.25,1.15)))
            for y,z in((1.7,-3.5),(.4,-3.2),(-.7,-3.5)):D=np.minimum(D,_el(P,(7.0,y,z),(.95,.62,1.1)))
            for i in range(5):
                a=np.array([8.1-.35*i,1.75-.95*i,-3.8-.36*i]);b=np.array([13.2-.42*i,2.6-1.28*i,-6.3]);r=.62 if i==0 else .42;D=np.minimum(D,_sm(_sm(_kap(P,a,b,r*.95,r*.85),_el(P,a,(r*1.35,)*3),.3),_el(P,b,(r*1.45,)*3),.3));c_=b+[.65,0,-.05]
                for L_ in((1.9,1.4) if i==0 else (1.45,.75,.6)):e=c_+[L_,.03*(2-i),-.12];D=np.minimum(D,_kap(P,c_+[.25,0,0],e-[.1,0,0],r*.72,r*.62));c_=e+[.22,0,0]
            return D
        o.F=bpy.data.objects.new('ayk',None);S.collection.objects.link(o.F);o.F.rotation_mode='QUATERNION';q=ob(mesh('aykk',*_ag(fk,((-7.6,18.4),(-5,4.4),(-8.2,.8)),.21),km));q.parent=o.F
        o.tm=mat('ten','#c9745c','#ffc4a8',ten,.35,ic=.10,camsi=True,alfa=alfa,attr=True);n=o.tm.node_tree.nodes;L=o.tm.node_tree.links;n['CAM'].inputs[4].default_value=.60;a=n.new('ShaderNodeAttribute');a.attribute_name='Op';mx=n.new('ShaderNodeMath');mx.operation='MAXIMUM';s_=n['ALFA'].inputs[0].links[0].from_socket;L.new(s_,mx.inputs[0]);L.new(a.outputs['Fac'],mx.inputs[1]);L.new(mx.outputs[0],n['ALFA'].inputs[0])
        o.g=[np.arange(a,b,h,dtype=np.float32) for a,b in((-9.5,19.5),(-9,8.5),(-15.5,31))];o.h=h;o.P=np.stack(np.meshgrid(*o.g,indexing='ij'),-1);P=o.P;D=_kap(P,(-.6,.3,36),(-.5,.1,5),5.2,3.2);D=_sm(D,_el(P,(-1.6,.2,24),(5.4,5.2,11)),3);D=_sm(D,_el(P,(-.4,-.2,.6),(3.3,3.5,3.6)),2.);D=_sm(D,_el(P,(-.9,-3.2,-.3),(1.3,.95,1.9)),.8);o.D0=D;o.ten=ob(bpy.data.meshes.new('ten'));o.ten.visible_shadow=False;o.bg={}
        if bag:
            for k,(nn,ge,ka) in dict(atfl=(70,.62,.20),cfl=(56,.45,.22),ptfl=(46,.42,.2)).items():o.bg[k]=Bag(nn,ge,ka,.085,len(k)+nn)
        o.kas=None
        if kas:
            o.q=np.linspace(0,1,80);v,f=boru(np.zeros((2,80,3))+o.q[None,:,None],.5,20);w=np.tile(np.repeat(o.q,20),2);a=np.tile(np.arange(20),160);te=ss_(w,.44,.56)[:,None];st=1-.22*(np.sin(a*2*math.pi/20*7+w*4)>.35)[:,None];o.ks=akim_kat(vet('#ff9a88',.5,.26,.10,.16,2.,.95));o.kas=ob(mesh('kas',v,f,o.ks,col=(C('#c4353a')*(1-te)+C('#f4e2d2')*te)*st));o.w=w;akim_ac(o.kas)
        o.etli=etli;o.kare()
    def R(o,ic,uc):return np.array(Matrix.Rotation(ic,3,'X')@Matrix.Rotation(uc,3,'Y'))
    def don(o,p):return o.PIV+(np.asarray(p,float)-o.PIV)@o.M.T
    def ayak_sdf(o,Q):
        D=_sm(_el(Q,(-3.9,0,-4.7),(3.7,2.9,3.1)),_kap(Q,(-.6,0,-2.4),(8.2,.3,-4.5),3.2,2.3),2.);D=_sm(D,_el(Q,(10.8,.1,-5.7),(4.4,4.1,1.95)),2.)
        for i in range(5):b=np.array([13.4-.42*i,2.75-1.36*i,-6.4]);r=1.12 if i==0 else .84-.03*i;D=_sm(D,_kap(Q,b-[1,0,-.1],b+[3.7 if i==0 else 3.1-.12*i,.02*(2-i),-.2],r,r*.86),.45)
        return -_sm(-D,Q[...,2]+7.6,.5)
    def kare(o,ic=0.,uc=0.,sis=0.,mor=0.,kop=0.,cfl=0.,dalga=0.,kasil=0.,isi_=0.,ten=True,op=0.,boya=None):
        """isi_: sayı (ön bağ) ya da {'atfl':k,'cfl':k,'ptfl':k}; boya(v,c,op)->(c,op) deri rengi ve örtücülüğü"""
        o.M=o.R(ic,uc);o.F.rotation_quaternion=Matrix(o.M.tolist()).to_quaternion();o.F.location=Vector(o.PIV-o.M@o.PIV);e=np.array([0,0,1.])
        for k,b in o.bg.items():A,B=o.UC[k];B=o.don(B);b.kare(A,B,e if k!='cfl' else [1,0,0],kop if k=='atfl' else cfl if k=='cfl' else 0.,dalga,isi_.get(k,0.) if isinstance(isi_,dict) else isi_ if k=='atfl' else 0.);setattr(o,k,(np.array(A)+B)/2+[0,-.35,0])
        if o.kas:
            q=o.q;Y=[_yolk([(-2.2,-2.6,31),(-2.6-.2*kasil,-3.4,21),(-2.5,-3.0,10),(-2.5,-3.3,1.),(-1.9,-3.5,-2.2),tuple(o.don((1.6,-3.0,-4.2))),tuple(o.don((5.,-3.0,-5.)))],80),_yolk([(-3.4,-1.8,31),(-3.7,-2.4,20),(-3.1,-2.4,10),(-2.9,-2.7,1.),(-2.3,-3.1,-2.6),tuple(o.don((1.4,-2.4,-5.2))),tuple(o.don((4.4,-1.6,-6.)))],80)];r=.30+(1.55+.35*kasil)*np.exp(-np.abs((q-.20)/(.20-.02*kasil))**2.6);upd(o.kas,boru(np.array(Y),np.array([r,r*.9]),20)[0]);akim_yaz(o.kas,kasil*.6*(1-ss_(o.w,.4,.6)));o.kp=Y[0][16]+[0,-1.7,0]
        if not ten:o.ten.hide_render=True;return
        Q=(o.P-o.PIV)@o.M.astype(np.float32)+o.PIV;D=_sm(o.D0,o.ayak_sdf(Q),1.6)
        if sis>.01:D=_sm(D,_el(o.P,(.6,-3.0,-1.3),(2.2+2.4*sis,.4+2.3*sis,2.+2.2*sis)),1.4)
        v,f,_,_=_mc(np.pad(D,1,constant_values=9.),0,spacing=(o.h,)*3);v=v-o.h+np.array([x[0] for x in o.g]);k=np.exp(-np.linalg.norm((v-[1.2,-4.2,-2.4])/[4.4,3.2,3.2],axis=1)**2.2)*mor*(1+.5*np.sin(v[:,0]*1.3+v[:,2]*1.1)*.5);c=C('#c9745c')*(1-k[:,None])+C('#5a1a5e')*k[:,None];old=o.ten.data;z=np.maximum(k*.62,op*(v[:,2]<30));c,z=boya(v,c,z) if boya else (c,z);me=mesh('ten',v,f[:,::-1].copy(),o.tm,col=np.clip(c,0,1));me.attributes.new('Op','FLOAT','POINT').data.foreach_set('value',np.clip(z,0,1).astype(np.float32));o.ten.data=me;bpy.data.meshes.remove(old);o.v=v
# ---------- 19 ve 22'den ortaklaştırılan parçalar (23 ve sonrası buradan alır) ----------
def koy(o,p,s=1.,r=None):
    o.location=Vector(np.asarray(p,float).tolist());o.scale=(max(s,1e-3),)*3 if np.ndim(s)==0 else s
    if r is not None:o.rotation_euler=r
def bos(ad='bos',ana=None):e=bpy.data.objects.new(ad,None);S.collection.objects.link(e);e.parent=ana;return e
class Cok:
    """n kopya tek mesh; kare(P,s,R) R (n,3,3) isteğe bağlı"""
    def __init__(o,n,v,f,m):o.b=np.asarray(v,float);o.n=n;o.o=ob(mesh('cok',np.zeros((n*len(v),3)),(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,f.shape[1]),m));o.o.visible_shadow=False
    def kare(o,P,s,R=None):b=o.b[None].repeat(o.n,0) if R is None else np.einsum('nij,kj->nki',R,o.b);upd(o.o,(np.asarray(P)[:,None]+b*np.broadcast_to(np.asarray(s,float),(o.n,))[:,None,None]).reshape(-1,3))
def don(e):
    """(n,3) euler -> (n,3,3)"""
    c,s=np.cos(e),np.sin(e);o,z=np.ones(len(e)),np.zeros(len(e));X=np.stack([o,z,z,z,c[:,0],-s[:,0],z,s[:,0],c[:,0]],1).reshape(-1,3,3);Z=np.stack([c[:,2],-s[:,2],z,s[:,2],c[:,2],z,z,z,o],1).reshape(-1,3,3);return Z@X
class Halka:
    """bir noktadan yayılan ses halkaları. kare(p,q,R,yonu,k): q geçen süre 0..~1.6; yonu verilmezse kameraya döner"""
    def __init__(o,n=5,renk='#9fe8ff',r=.009,ic=2.2):
        a=np.linspace(0,2*math.pi,80);m=mat('hlk',renk,'#ffffff',.8,.2,ic=ic);o.h=[tek(np.c_[np.cos(a),0*a,np.sin(a)],r,'hlk',m,7) for _ in range(n)];[setattr(h,'visible_shadow',False) for h in o.h]
    def kare(o,p,q,R=9.,yonu=None,k=1.):
        for i,h in enumerate(o.h):
            w=q-.13*i;s=k*R*max(0,w)**.75 if 0<w<1 else 0;koy(h,p,max(s,1e-3)*(1 if w<.9 else (1-w)*10),(0,0,math.atan2(cam.location.x-p[0],-(cam.location.y-p[1]))) if yonu is None else yonu)
class LZar:
    """hücre zarı kesiti: çift sıra lipit. kare(t,gerilme,delikler [(x,yarıçap)])"""
    def __init__(o,nx=58,ny=8,ad=.92,y0=-1.4,renk=('#ff8f86','#ffb6a6')):
        g=np.random.default_rng(1);x=(np.arange(nx)-(nx-1)/2)*ad;y=y0+np.arange(ny)*ad*1.02;X,Y=np.meshgrid(x,y,indexing='ij');X=X+(np.arange(ny)%2)[None]*ad*.5;o.X=X.ravel()+g.normal(0,.05,nx*ny);o.Y=Y.ravel()+g.normal(0,.05,nx*ny);o.n=nx*ny;o.f=g.uniform(0,6.28,o.n);o.m=mat('lip',renk[0],'#ffe4da',.7,.25,ic=.12,tane=.15,tolc=2.);o.B=Toplu(2*o.n,o.m,2,True);o.q=np.linspace(0,1,7);tm=mat('kuy','#ffd9a0','#fff6e0',.5,.4,ic=.10);i=np.flatnonzero(o.Y<y0+3.2*ad);o.ku=i;o.T=ob(mesh('kuy',*boru(np.zeros((4*len(i),7,3))+o.q[None,:,None],.09,5),tm))
    def kare(o,t,ger=0.,delik=()):
        x=o.X*(1+.10*ger);y=o.Y.copy();it=np.zeros(o.n)
        for dx,r in delik:d=np.hypot(x-dx,(y+.6)*.8)+1e-6;k=r*np.exp(-(d/(1.6+1.5*r))**2);x=x+(x-dx)/d*k*1.15;y=y+(y+.6)/d*k*.55;it+=np.exp(-((d+k-r*1.05)/.85)**2)*min(1,r)
        z=.45*np.sin(x*.22+t*.9)+.18*np.sin(x*.5-t*.6);h=1.75*(1-.14*ger);bk=.12*np.sin(t*2.2+o.f);it=np.clip(it,0,1);us=np.c_[x,y,z+h*(1-.2*it)+bk];al=np.c_[x,y,z-h*(1-.2*it)-bk];o.B.kare(np.r_[us,al],.47);i=o.ku;w=o.q[None,:,None];L=[]
        for A,s in((us,-1),(al,1)):
            for e in(-.17,.17):p=A[i];b=p+np.c_[np.full(len(i),e*1.3)+.12*np.sin(t*2+o.f[i]),0*i,s*(h-.15)*np.ones(len(i))];L.append(p[:,None]*(1-w)+b[:,None]*w+np.stack([e*np.sin(w[...,0]*math.pi)+.10*np.sin(w[...,0]*7+o.f[i][:,None]),0*w[...,0]+0*o.f[i][:,None],0*w[...,0]+0*o.f[i][:,None]],-1))
        upd(o.T,boru(np.concatenate(L),.09,5)[0])
def beyin_(r=.62,yer=(0,0,0),camsi=False):
    """tek parça beyin; döner (nesne, malzeme). camsi=True: malzemenin CAM inputs[3] değeri 1 dolu, .1 saydam"""
    b,fb=kure(1,6);x=b[:,0];g_=b*[6.3,8.0,5.7];g_[:,2]+=np.where(g_[:,2]<-1.6,(-1.6-g_[:,2])*.42,0);q1,q2=_kivrim(g_);ya=np.exp(-(x/.045)**2)*(b[:,2]>-.25);g_=g_*(1-.15*q1-.07*q2-.24*ya)[:,None];k=np.clip(.9*q1+.5*q2+ya,0,1)[:,None]
    m=vet('#ffd8d0',.45,.28,.10,.12,1.2,1.,**(dict(camsi=True,alfa=1.) if camsi else {}));o=ob(mesh('beyin',g_*r,fb,m,col=C('#f0a8a0')*(1-.88*k)+C('#7a1626')*.8*k),yer);o.visible_shadow=False;return o,m
class Tel:
    """parlayan sinir ağı: yollar (kök→uç); kare(fn(w,i)) ateş düzeyi 0..1"""
    def __init__(o,yollar,R,K=50,ns=8,renk='#ffd86a',ates=('#5a1000','#ff5a18','#ffe0a0'),g=1.5,ince=.45):
        P=np.array([_yolk(p,K) for p in yollar]);n=len(P);R=np.broadcast_to(np.asarray(R,float).reshape(-1,1)*np.linspace(1,ince,K),(n,K));o.m=akim_kat(vet('#fff6c8',.6,.28,.16,.1,2.,.8),g,ates);v,f=boru(P,R,ns);o.o=ob(mesh('tel',v,f,o.m,col=np.tile(C(renk),(len(v),1))));akim_ac(o.o);o.w=np.tile(np.repeat(np.linspace(0,1,K),ns),n);o.i=np.repeat(np.arange(n),K*ns);o.P=P
    def kare(o,fn):akim_yaz(o.o,fn(o.w,o.i))
def isikli(r,renk,g=1.):o=ob(mesh('isk',*kure(r,3),parla_mat(renk,g)));o.visible_shadow=False;return o
class Noron:
    def __init__(o,p,r,tohum,m,cm,hed=(),kol=6):
        g=np.random.default_rng(tohum);o.p=np.array(p,float);v,f=kure(1,5);D=[];P=[];R=[];K=46;q=np.linspace(0,1,K)
        for h in hed:D.append((np.array(h,float)-o.p,True))
        for i in range(kol):a=i*2*math.pi/kol+g.uniform(-.4,.4)+tohum;D.append((np.array([math.cos(a),g.uniform(-.35,.35),math.sin(a)])*r*g.uniform(3.,4.6),False))
        s=np.zeros(len(v))
        for d,ak in D:
            n=d/np.linalg.norm(d);s=np.maximum(s,np.exp((v@n-1)*9));y=np.cross(n,[0,1,0]);w=d[None]*q[:,None]+y[None]*(np.sin(q*math.pi*1.6+g.uniform(0,6))*np.sin(q*math.pi)*r*.5)[:,None];P.append(o.p+w);R.append(r*(.30*np.exp(-q*7)+(.13 if ak else .10*(1-.55*q)))*(1+.08*np.sin(q*40)));
            if ak:o.uc=o.p+d
            else:
                for _ in range(2):
                    j=g.integers(16,34);b=w[j];e=n+g.normal(0,.55,3);e/=np.linalg.norm(e);L=np.linalg.norm(d)*g.uniform(.35,.6);P.append(o.p+b+e[None]*q[:,None]*L+y[None]*(np.sin(q*4)*.12*r)[:,None]);R.append(r*.075*(1-.6*q))
        w=v*(1+.55*s+gur(v+tohum*4,1.4,.12))[:,None]*r;vb,fb=boru(np.array(P),np.array(R),12);o.m=m;o.o=ob(mesh('nor',w+o.p,f,m));o.o2=ob(mesh('nob',vb,fb,m));akim_ac(o.o);akim_ac(o.o2);o.w=w;o.vb=vb;o.d1=np.linalg.norm(w,axis=1)/r;o.d2=np.linalg.norm(vb-o.p,axis=1)/r;o.ck=ob(mesh('nck',*kure(r*.42,4),cm),o.p+[0,-r*.72,0]);o.P=P
    def isik(o,k,on):
        """k parlaklık; on: dalganın ulaştığı uzaklık (r birimi)"""
        akim_yaz(o.o,0*o.d1+k*min(1,on*2));akim_yaz(o.o2,k*np.clip((on*9-o.d2)*1.2,0,1)*(.75+.25*np.sin(o.d2*5-on*20)))
