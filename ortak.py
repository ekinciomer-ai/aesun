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
    def __init__(o,b,R=6.6,y0=2.2):
        o.b,o.R,o.y0=b,R,y0
        yuz_sil(b.on,lambda q:(np.abs(q[...,0]).max(1)<R)&((q[...,2]-zpap(q[...,0])).max(1)>-.03)&((q[...,2]-zpap(q[...,0])).min(1)<.03));x=np.linspace(-R,R,120)
        o.x=x;m=mat('sivi','#ffd98a','#fff8e0',1.,.06,ic=.16,camsi=True,alfa=.42);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.s=ob(mesh('sivi',np.zeros((120*24,3)),izgara(120,24),m));y=np.linspace(0,16,40);X,Y=np.meshgrid(np.linspace(-W,W,150),y,indexing='ij');v=np.c_[X.ravel(),Y.ravel(),zpap(X.ravel())-.04+.10*np.sin(Y.ravel()*2.1)];o.t=ob(mesh('tab',v,izgara(150,40),et('tab','#f08a80','#d9605e','#ffd8cc',.5,.28,ic=.10,lek=.8,tb=.3)))
        g=np.random.default_rng(3);me=damla('pz','#ffe08a',.10,.5);o.P=[(ob(me),g.uniform(-.85,.85),g.random(),g.uniform(.5,1.6),g.uniform(0,6)) for _ in range(90)]
    def yuk(o,x,y):return np.clip(1-(x/o.R)**2-((y-o.y0)/(o.R*1.05))**2,0,1)**.62
    def kur(o,H,t,ek=lambda v:v.copy()):
        def fn(v):
            w=ek(v);u_=ss_(v[:,2],zpap(v[:,0])-.02,zpap(v[:,0])+.03);h=o.yuk(v[:,0],np.maximum(v[:,1],0));w[:,2]+=H*h*u_*(1+.02*math.sin(t*3));w[:,0]+=.10*H*h*u_*v[:,0]/o.R;return w
        o.b.kur(fn);p=o.b.ep;nv=42;c_=p.v.reshape(-1,nv,3).mean(1);h=H*o.yuk(c_[:,0],0*c_[:,0]);w=ek(p.v).reshape(-1,nv,3)+np.stack([.10*h*c_[:,0]/o.R,0*h,h+.02],-1)[:,None];p.def_(lambda v:w.reshape(-1,3));z0=zpap(o.x)-.03;h=H*o.yuk(o.x,0*o.x);s=np.linspace(0,1,24)[None];Z=z0[:,None]+(h[:,None]+.05)*s;upd(o.s,np.stack([np.repeat(o.x[:,None],24,1),-.05-.42*np.sin(s*math.pi)*np.minimum(1,h[:,None]),Z],-1).reshape(-1,3))
        for q,x,f,s_,a in o.P:X=x*o.R;hh=H*float(o.yuk(np.array([X]),np.array([0.]))[0]);q.location=(X+.2*math.sin(t+a),-.25-.2*math.sin(f*9),float(zpap(np.array([X]))[0])+hh*(.12+.76*((f+.04*t)%1)));q.scale=(s_*min(1,hh)+1e-3,)*3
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
