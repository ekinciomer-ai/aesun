"""Vücut serisi ortak seti: 3B doku bloğu (deri kesiti), alyuvar, makrofaj, ışın, DNA.
Bölüm dosyası: from kit import * yerine  exec(open('kit.py').read())  (sahne*.py yardımcıları ortak ad alanı ister).
Argümanlar sahne.py ile aynı: BOLUM.py SAHNE KARE_BAS KARE_SON ADIM TOPLAM OLCEK CIKTI [ORNEK]
Birim ~mm. Blok: x[-W,W], y[0,DY] (y=0 kesit yüzü, kamera -y'de), z=0 deri yüzeyi, aşağı eksi."""
import os
_d=os.path.dirname(os.path.abspath(__file__));exec(open(os.path.join(_d,'sahne4.py')).read().split('def k1():')[0])
W,DY=17.,26.;ZE,ZD,ZY,ZK=-1.1,-7.,-16.5,-37.   # epidermis, dermis, yağ, kas alt sınırları
C=lambda h:np.array(linlin(h))
def rest(m):
    """doku koordinatını deforme edilmemiş konuma bağla (doku kaymasın)"""
    n=m.node_tree.nodes;L=m.node_tree.links;a=n.new('ShaderNodeAttribute');a.attribute_name='rest'
    for x in list(L):
        if x.from_node.type=='TEX_COORD':L.new(a.outputs['Vector'],x.to_socket)
    return m
class Par:
    """deforme edilebilir parça"""
    def __init__(o,ad,v,f,m,col=None):
        o.v=np.asarray(v,np.float32);o.col=col;me=mesh(ad,o.v,f,rest(m),col=col);a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',o.v.ravel());o.o=ob(me)
    def def_(o,fn):upd(o.o,fn(o.v))
    def renk(o,c):o.o.data.color_attributes['Col'].data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel());o.o.data.update()
def vet(kenar='#ffd8c4',kg=.35,puruz=.4,ic=.05,tb=.25,to=2.,coat=.5,**k):
    """köşe renkli ıslak doku"""
    m=mat('v','#ffffff',kenar,kg,puruz,ic=ic,attr=True,tane=tb,tolc=to,**k);P=m.node_tree.nodes['P'];P.inputs['Coat Weight'].default_value=coat;P.inputs['Coat Roughness'].default_value=.15;return m
def tupler(P,R,ns=7):
    """P (N,K,3) yollar, R (N,) ya da (N,K) → tek mesh"""
    P=np.asarray(P,float);N,K=P.shape[:2];R=np.asarray(R,float);R=np.broadcast_to(R if R.ndim==0 else R.reshape(N,-1),(N,K));T=np.gradient(P,axis=1);T/=np.linalg.norm(T,axis=2)[...,None]+1e-9
    X,Y=cerceve(T.reshape(-1,3));X=X.reshape(P.shape);Y=Y.reshape(P.shape);a=np.linspace(0,2*math.pi,ns,endpoint=False)
    V_=P[:,:,None]+R[...,None,None]*(np.cos(a)[None,None,:,None]*X[:,:,None]+np.sin(a)[None,None,:,None]*Y[:,:,None]);F=(izgara(K,ns,True)[None]+np.arange(N)[:,None,None]*K*ns).reshape(-1,4);return V_.reshape(-1,3),F
def toplar(c,r,sub=2,puruz=.0,yass=None):
    v,f=kure(1,sub);n=len(c);v=v if not puruz else v*(1+gur(v,1.7,puruz))[:,None];r=np.broadcast_to(np.asarray(r,float),(n,));e=np.ones((n,3)) if yass is None else np.asarray(yass)
    return (np.asarray(c)[:,None]+v[None]*r[:,None,None]*e[:,None]).reshape(-1,3),(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,3)
def zpap(x):return ZE-.42*np.sin(x*2.3+.6*np.sin(x*.7))-.12*np.sin(x*5.1)
TEN=[C('#e2a888'),C('#d18d6e')]
class Blok:
    """deri kesiti. kur(fn): bütün parçalara fn(v)->v uygula"""
    def __init__(o,damar=True,kas=True,kil=True,yogun=1.):
        o.p=[];g=np.random.default_rng(3)
        # üst yüz
        nx,ny=230,150;x=np.linspace(-W,W,nx);y=np.linspace(0,DY,ny);X,Y=np.meshgrid(x,y,indexing='ij');v=np.c_[X.ravel(),Y.ravel(),0*X.ravel()]
        s=g.uniform([-W,0],[W,DY],(1500,2));d,_=cKDTree(s).query(v[:,:2],k=2);e=np.clip((d[:,1]-d[:,0])/.28,0,1);v[:,2]=.10*np.sqrt(e)-.10+gur(v,.35,.10);k=np.clip(.5+gur(v,.45,.8),0,1)[:,None]
        c=TEN[0]*k+TEN[1]*(1-k);c=c*(.80+.20*e[:,None]);o.ust=o.ekle('ust',v,izgara(nx,ny),vet('#ffe6d2',.30,.42,.05,.12,3.,.35),c)
        # kesit yüzü zemini
        nx,nz=260,240;x=np.linspace(-W,W,nx);w=np.linspace(0,1,nz)**1.25;X,Q=np.meshgrid(x,w,indexing='ij');Z=ZK*Q;v=np.c_[X.ravel(),0*X.ravel(),Z.ravel()];zp=zpap(v[:,0]);z=v[:,2]
        ce,cd,cy,ck=C('#c9805f'),C('#e79a8c'),C('#d9963c'),C('#8c1f26');gy=gur(v*[1,1,1],.3,1.)
        q1=ss_(z,zp+.06,zp-.06)[:,None];q2=ss_(z,ZD+.5+gy,ZD-.5+gy)[:,None];q3=ss_(z,ZY+.4,ZY-.4)[:,None];c=ce*(1-q1)+cd*q1;c=c*(1-q2)+cy*q2;c=c*(1-q3)+ck*q3;v[:,1]=.12*gur(v,1.3)+.5*q2[:,0];v[nz-1::nz]
        ust=z>-1e-6;v[ust,1]=0;c=c*(1-.22*np.clip(gur(v,1.0,1.4),0,1))[:,None];o.on=o.ekle('on',v,izgara(nx,nz)[:,::-1].copy(),vet('#ffc8b4',.25,.45,.05,.35,2.2),c)
        # epidermis hücreleri: bazalde yuvarlak, yukarıda yassı
        P=[];E=[];cc=[]
        for k,(h,ex,ez) in enumerate(((.10,.20,.15),(.34,.23,.135),(.56,.26,.11),(.76,.30,.075),(.92,.34,.045))):
            xx=np.arange(-W,W,ex*1.75)+g.uniform(0,.2);zz=zpap(xx)*(1-h);P.append(np.c_[xx+g.normal(0,.03,len(xx)),0*xx-.02,zz+g.normal(0,.015,len(xx))]);E.append(np.tile([ex,.14,ez*1.25],(len(xx),1)));t=C('#a34a4e')*(1-h)+C('#eec2a0')*h;cc+=[t*g.uniform(.85,1.12) for _ in xx]
        P=np.concatenate(P);v,f=toplar(P,1,2,yass=np.concatenate(E));o.ep=o.ekle('ep',v,f,vet('#ffe0cc',.35,.36,.06,.05,4.),np.repeat(cc,len(v)//len(P),0))
        # dermis kolajen lifleri
        n=int(620*yogun);K=14;x0=g.uniform(-W-2,W+1,n);z0=g.uniform(ZD+.2,ZE-.8,n);a=g.normal(0,.30,n);L_=g.uniform(3,7,n);q=np.linspace(0,1,K);ph=g.uniform(0,6.28,(n,2));P=np.stack([x0[:,None]+q*L_[:,None]*np.cos(a)[:,None],-.08+.12*np.sin(q*5+ph[:,:1]),np.minimum(z0[:,None]+q*L_[:,None]*np.sin(a)[:,None]+.20*np.sin(q*9+ph[:,1:]),ZE-.55)],-1)
        rr=g.uniform(.045,.13,n);v,f=tupler(P,rr[:,None]*(1-(2*q-1)**6*.9)[None],6);cc=C('#f6beae')*.55+C('#e58a80')*.45;o.kol=o.ekle('kol',v,f,vet('#fff0e6',.45,.34,.07,.05),np.repeat(np.clip(cc*g.uniform(.75,1.35,(n,1)),0,1),K*6,0))
        # yağ lobcukları
        c_=sec(int(420*yogun),((-W-.5,W+.5),(-.1,.9),(ZY+.8,ZD-.75)),1.18);r=g.uniform(.72,1.18,len(c_));v,f=toplar(c_,r,3,.10);o.yag=o.ekle('yag',v,f,vet('#fff0b8',.55,.22,.09,.10,1.5,1.),np.repeat(C('#efb245')*g.uniform(.82,1.15,(len(c_),1)),len(v)//len(c_),0))
        # kas demetleri (x boyunca)
        if kas:
            zz=np.arange(ZY-.9,ZK-1,-1.55);P=[];cc=[]
            for i,z in enumerate(zz):
                for j in range(3):
                    x=np.linspace(-W-1,W+1,90);P.append(np.c_[x,.25+.35*(j%2)+.12*np.sin(x*.5+i*2+j),z-(j-1)*.52+.16*np.sin(x*.33+i*1.7)+.05*np.sin(x*1.3+j)]);cc.append(C('#b32f34')*g.uniform(.8,1.2))
            v,f=tupler(P,g.uniform(.40,.58,len(P)),12);st=1-.22*(np.sin(v[:,0]*9.)>.2)[:,None];o.kas=o.ekle('kas',v,f,vet('#ff9a88',.45,.28,.05,.15,2.,.9),np.repeat(cc,90*12,0)*st)
            x=np.linspace(-W-1,W+1,90);z=ZY-.05+.12*np.sin(x*.6);v,f=tupler([np.c_[x,0*x+.05,z]],[.26],8);o.fas=o.ekle('fas',v,f,vet('#ffffff',.5,.25,.10),np.tile(C('#f2ddd6'),(len(v),1)))
        # damarlar: yatay iki ağ + papilla ilmekleri
        o.DY_=[]
        if damar:
            x=np.linspace(-W-1,W+1,140);AT_,TO_=C('#e8282f'),C('#4a5bd0');Y_=[]
            for z,r,ce,ph in((-5.5,.46,AT_,0.),(-6.75,.56,TO_,1.4),(-2.75,.24,AT_,2.6),(-3.45,.29,TO_,.7)):Y_.append((np.c_[x,0*x-(.35 if r<.5 else .62),z+(.35 if r<.5 else .22)*np.sin(x*.42+ph)+.12*np.sin(x*1.1+ph)],r,ce))
            o.dam=Y_;v=[];f=[];cc=[];b=0
            for p,r,ce in Y_:a,q=tupler([p],[r],14);v.append(a);f.append(q+b);b+=len(a);cc.append(np.tile(ce,(len(a),1)))
            for a_,b_,r in((0,2,.17),(1,3,.20)):
                for x0 in np.arange(-15+a_*2,16,6.3):
                    p,q=[Y_[k][0][np.argmin(np.abs(Y_[k][0][:,0]-x0-d))] for k,d in((a_,0),(b_,.9))];w=np.linspace(0,1,140)[:,None];pp=p*(1-w)+q*w+np.sin(w*math.pi)*[.3,-.05,0];a,q=tupler([pp],[r],10);v.append(a);f.append(q+b);b+=len(a);cc.append(np.tile(Y_[a_][2],(len(a),1)))
            for x0 in np.arange(-16.2,16.5,2.73):   # ilmek
                q=np.linspace(0,1,40);zt=zpap(np.array([x0]))[0]-.25;px=x0-.30*np.cos(q*math.pi);h=np.sin(q*math.pi)**.55;pp=np.c_[px,0*q-.30,-2.75-.7*q+(zt+2.75+.35)*h];a,qf=tupler([pp],[.095],8);w=q.repeat(8)[:,None];v.append(a);f.append(qf+b);b+=len(a);cc.append(AT_*(1-w)+TO_*w)
            o.dmr=o.ekle('dmr',np.concatenate(v),np.concatenate(f),vet('#ffc0b8',.55,.2,.14,.04,3.,1.),np.concatenate(cc))
        if kil:
            n=26;p=g.uniform([-W,.8],[W,DY-1],(n,2));q=np.linspace(0,1,16);yon=g.normal([.55,-.1],.18,(n,2));L_=g.uniform(1.8,3.4,n);P=np.stack([p[:,:1]+yon[:,:1]*L_[:,None]*q**1.4,p[:,1:]+yon[:,1:]*L_[:,None]*q**1.4,L_[:,None]*q-.05],-1);v,f=tupler(P,.055*(1-q*.8)[None].repeat(n,0),6);o.kil=o.ekle('kil',v,f,mat('kil','#3a1d14','#b07050',.3,.35))
    def ekle(o,ad,v,f,m,col=None):p=Par(ad,v,f,m,col);o.p.append(p);return p
    def kur(o,fn):
        for p in o.p:p.def_(fn)
def ss_(x,a,b):q=np.clip((x-a)/(b-a),0,1);return q*q*(3-2*q)
def ezme(g,R=2.4,der=3.2,lam=7.,yan=1.):
    """yuvarlak cisim (ekseni y) x=0'a basar: g=0..1"""
    def fn(v):
        x,z=v[:,0],v[:,2];k=np.exp(np.minimum(z,0)/lam);gen=R*(1.25+.10*np.maximum(-z,0));a=der*g*np.exp(-(np.abs(x)/gen)**2.4)*k;kab=.55*g*yan*np.exp(-((np.abs(x)-R*2.0)/1.5)**2)*k
        yx=.55*g*yan*np.sign(x)*(1-np.exp(-(x/1.2)**2))*np.exp(-(np.abs(x)/6)**2)*np.exp(-((z+4.5)/4.5)**2);w=v.copy();w[:,0]=x+yx;w[:,2]=z-a+kab;return w
    return fn
def sopa(R=2.4,L_=30):
    """ahşap sopa, ekseni y, ön ucu y=0"""
    a=np.linspace(0,2*math.pi,60,endpoint=False);pr=[(0,0),(.55*R,0),(.93*R,0),(R,.12*R)]+[(R,y) for y in np.linspace(.5,L_,40)];v=np.array([(r*math.cos(q),y,r*math.sin(q)) for r,y in pr for q in a]);v=v*[1,1,1]+np.c_[gur(v,.5,.05),0*v[:,0],gur(v+9,.5,.05)]
    m=et('sopa','#b9793f','#6e3d1b','#ffd9a0',.35,.42,ic=.04,lek=.9,tb=.4,to=1.4,coat=.4);n=m.node_tree.nodes
    for x in n:
        if x.type=='TEX_NOISE':
            mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,.10,1.6);l=[k for k in m.node_tree.links if k.to_node==x and k.to_socket.name=='Vector'][0];s=l.from_socket;m.node_tree.links.new(s,mp.inputs[0]);m.node_tree.links.new(mp.outputs[0],x.inputs['Vector'])
    return ob(mesh('sopa',v,izgara(len(pr),60,True),m))
def ALY(r=.3):return al_mesh(r)
def kamera(d,a,e,h):
    """a yatay, e yükseliş (radyan), h bakış noktası (x,y,z)"""
    h=np.array(h,float);bak(h+[d*math.sin(a)*math.cos(e),-d*math.cos(a)*math.cos(e),d*math.sin(e)],h)
RUN=_t
MORU,MAVU='#a63dff','#1f86ff'
def parla_mat(renk,g=3.):
    """yumuşak ışık topu: ortası parlak, kenarı saydam"""
    m=bpy.data.materials.new('parla');m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links;n.clear();lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;iv=n.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L.new(lw.outputs['Facing'],iv.inputs[1]);pw=n.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.6;L.new(iv.outputs[0],pw.inputs[0])
    e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*linlin(renk),1);e.inputs[1].default_value=g;t=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');L.new(pw.outputs[0],mx.inputs[0]);L.new(t.outputs[0],mx.inputs[1]);L.new(e.outputs[0],mx.inputs[2]);o=n.new('ShaderNodeOutputMaterial');L.new(mx.outputs[0],o.inputs[0]);return m
class Isin:
    """yukarıdan gelen ışın parçacıkları; dur: her birinin sönme noktası (n,3). Sönünce parlama."""
    def __init__(o,dur,renk,yon=(.32,.0,-1),boy=1.5,kal=.10,hiz=.55,yol=24,par='#ffb347',ic=.95,tohum=1,pb=.55):
        g=np.random.default_rng(tohum);o.d=np.array(yon,float);o.d/=np.linalg.norm(o.d);v,f=kure(1,3);me=mesh('foton',v*[kal,kal,boy*.5],f,mat('fo'+renk,renk,'#ffffff',.25,.4,ic=ic));pm=mesh('parla',*kure(1.5,3),parla_mat(par))
        q=Vector(o.d.tolist()).to_track_quat('Z','Y').to_euler();o.q=[(ob(me,(0,0,-999),q),ob(pm,(0,0,-999)),np.array(p,float),g.random()) for p in dur];o.h,o.y,o.pb=hiz,yol,pb
    def kare(o,t,k=1.,sek=None):
        """k: görünme oranı 0..1; sek(i)->True ise yansır"""
        for i,(m,p,s,f_) in enumerate(o.q):
            c=(f_+t*o.h)%1;a=.78;gor=f_*.999<k
            if not gor:m.scale=p.scale=(1e-4,)*3;continue
            if c<a:m.location=Vector(s-o.d*o.y*(1-c/a));m.scale=(1,1,1);p.scale=(1e-4,)*3
            else:
                w=(c-a)/(1-a)
                if sek and sek(i):e=o.d*[1,1,-1];m.location=Vector(s+e*o.y*.28*w);m.rotation_euler=Vector(e.tolist()).to_track_quat('Z','Y').to_euler();m.scale=(1-w,)*3;p.scale=(1e-4,)*3
                else:m.scale=(1e-4,)*3;p.location=Vector(s);p.scale=(o.pb*math.sin(min(1,w*1.6)*math.pi)**.7+1e-4 if w<.62 else 1e-4,)*3
            if sek and sek(i) and c<a:m.rotation_euler=Vector(o.d.tolist()).to_track_quat('Z','Y').to_euler()
class Film:
    """deri üstünde krem tabakası; kur(kalınlık(x,y))"""
    def __init__(o,renk='#fff3dc',alfa=.42,nx=220,ny=90,w=W,kenar='#ffffff'):
        x=np.linspace(-w,w,nx);y=np.r_[np.zeros(9),np.linspace(0,DY,ny)[1:]];o.w=np.r_[np.linspace(0,1,9),np.ones(ny-1)];o.X,o.Y=np.meshgrid(x,y,indexing='ij');o.n=gur(np.c_[o.X.ravel(),o.Y.ravel(),0*o.X.ravel()],.55).reshape(o.X.shape)
        m=mat('film',renk,kenar,.9,.12,ic=.10,camsi=True,alfa=alfa);P=m.node_tree.nodes['P'];P.inputs['Coat Weight'].default_value=1;o.o=ob(mesh('film',np.zeros((o.X.size,3)),izgara(nx,len(y)),m))
    def kur(o,th):
        h=np.maximum(th(o.X,o.Y)*(1+.30*o.n),-.05);z=o.w[None]*h+.03;y=np.where(o.Y<=0,-.22-.10*np.sin(o.w[None]*math.pi),o.Y);upd(o.o,np.stack([o.X,y,z],-1).reshape(-1,3))
def dna(n=26,R=2.0,adim=.68,m=None):
    """çift sarmal (ekseni z). döner: baz nesneleri [(sol,sağ,z,açı)]"""
    z=(np.arange(-20,n*8+20)/8-n/2)*adim;om=2*math.pi/(10.5*adim);A1=mat('om1','#ff9a5c','#ffe2c4',.7,.25,ic=.10);A2=mat('om2','#7fb2ff','#e2efff',.7,.25,ic=.10)
    for k,(f_,mm) in enumerate(((0,A1),(math.pi*.80,A2))):tup(np.c_[R*np.cos(om*z+f_),R*np.sin(om*z+f_),z],.30,mm,14)
    MB={k:mat('b'+k,c_,'#ffffff',.5,.3,ic=.16) for k,c_ in (('T','#ffd34d'),('A','#58c98a'),('G','#e86a8a'),('C','#8f7bea'))};g=np.random.default_rng(1);es={'T':'A','A':'T','G':'C','C':'G'};dz='GATCATTACGTTGCATCGAATGCATTAC';v,f=kure(1,3);BZ=[]
    for i in range(n):
        zz=(i-n/2+.5)*adim;a=om*zz;p1=np.array([R*math.cos(a),R*math.sin(a),zz]);b=a+math.pi*.80;p2=np.array([R*math.cos(b),R*math.sin(b),zz]);k=dz[i%len(dz)];if_=[]
        for (p,q,kk) in((p1,p2,k),(p2,p1,es[k])):
            c_=p*.72+q*.28;d=(q-p);L_=np.linalg.norm(d);o=ob(mesh('baz',v*[.24,.17,L_*.225],f,MB[kk]),c_,Vector((d/L_).tolist()).to_track_quat('Z','Y').to_euler());if_.append(o)
        BZ.append((if_[0],if_[1],zz,a,k))
    return BZ
def isi_kat(m,g=1.,saydam=False):
    """malzemeye 'Isi' (0..1) köşe değerini kor rengi olarak ekler; saydam=True: ısınan yer matlaşır"""
    n=m.node_tree.nodes;L=m.node_tree.links;a=n.new('ShaderNodeAttribute');a.attribute_name='Isi';r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    e[0].position=0;e[0].color=(0,0,0,1);e[1].position=1;e[1].color=(1.,.78,.30,1)
    for p,c_ in((.25,(.16,.008,.0,1)),(.55,(.62,.075,.0,1)),(.8,(1.,.30,.03,1))):q=e.new(p);q.color=c_
    L.new(a.outputs['Fac'],r.inputs[0]);em=n.new('ShaderNodeEmission');em.inputs[1].default_value=g;L.new(r.outputs[0],em.inputs[0]);o=[x for x in n if x.type=='OUTPUT_MATERIAL'][0];s=o.inputs[0].links[0].from_socket;ad=n.new('ShaderNodeAddShader');L.new(s,ad.inputs[0]);L.new(em.outputs[0],ad.inputs[1]);L.new(ad.outputs[0],o.inputs[0])
def isi_ekle(ps,g=1.):
    for p in ps:isi_kat(p.o.data.materials[0],g);p.o.data.attributes.new('Isi','FLOAT','POINT')
def isi_yaz(ps,fn):
    """fn(dinlenme konumu)->0..1"""
    for p in ps:p.o.data.attributes['Isi'].data.foreach_set('value',np.clip(fn(p.v),0,1).astype(np.float32));p.o.data.update()
def yuz_sil(p,fn):
    """fn(köşe (F,k,3))->silinecek yüz maskesi; köşe sırası korunur"""
    import bmesh;b=bmesh.new();b.from_mesh(p.o.data);F=[[q.index for q in f.verts] for f in b.faces];k=len(F[0]);s=fn(p.v[np.array(F)]) if all(len(f)==k for f in F) else np.array([bool(fn(p.v[np.array(f)][None])[0]) for f in F]);bmesh.ops.delete(b,geom=[f for f,x in zip(list(b.faces),s) if x],context='FACES_ONLY');b.to_mesh(p.o.data);b.free()
class Yarik:
    """Blok'u x=0'da V biçimli kesikle açar. fn(gen) -> kur() için dönüşüm; gen: üstteki yarı genişlik"""
    def __init__(o,b,D=6.2,x0=1.5,y1=15.):
        o.b,o.D,o.x0,o.y1=b,D,x0,y1
        for p in b.p:
            if p is not b.ust:yuz_sil(p,lambda q:(q[...,0].min(1)<0)&(q[...,0].max(1)>0)&(q[...,2].max(1)>-D))
        c=b.ust.col.copy();a=np.abs(b.ust.v[:,0]);z=-D*(1-np.clip(a/x0,0,1));k=ss_(z,-1.0,-1.3)[:,None];y=(a<x0)[:,None]&(b.ust.v[:,1:2]<y1);duv=C('#c98a68')*(1-k)+C('#d8605e')*k;o.c=np.where(y,duv,c);b.ust.renk(o.c)
    def w(o,z,gen):return gen*np.clip(1+z/o.D,0,1)**.7
    def fn(o,gen):
        def f(v):
            w=v.copy();a=np.abs(v[:,0]);s=np.where(v[:,0]<0,-1.,1.);g=gen*(1-ss_(v[:,1],o.y1-6,o.y1));ku=g*np.clip(1+v[:,2]/o.D,0,1)**.7;w[:,0]=s*(a+ku*np.exp(-a/5));w[:,2]+=.22*g*np.exp(-a/1.6)*np.exp(np.minimum(v[:,2],0)/3);return w
        def u(v):
            w=v.copy();a=np.abs(v[:,0]);s=np.where(v[:,0]<0,-1.,1.);g=gen*(1-ss_(v[:,1],o.y1-6,o.y1));ic=a<o.x0;q=np.clip(a/o.x0,0,1);zz=-o.D*(1-q);dd=np.clip(g*3,0,1);E=np.exp(-np.maximum(a-o.x0,0)/3);w[:,0]=np.where(ic,s*np.maximum(g*q**.7,q*.004),s*(a-o.x0*E+g*E));w[:,2]=np.where(ic,zz*dd,0)+v[:,2]+.22*g*np.where(ic,q**3,np.exp(-(a-o.x0)/1.6));return w
        return f,u
    def kur(o,gen):
        f,u=o.fn(gen)
        for p in o.b.p:p.def_(u if p is o.b.ust else f)
class Dolgu:
    """kesiği dolduran pıhtı/doku; kur(gen, ust): ust = üst yüzey yüksekliği"""
    def __init__(o,Y,c0='#7c0f1c',c1='#c02a34',nx=70,ns=40,ny=36):
        o.Y=Y;q=np.linspace(-1,1,nx);o.q=np.repeat(q[:,None],ns+ny,1);o.s=np.r_[np.linspace(0,1,ns),np.ones(ny)][None];o.y=np.r_[np.zeros(ns)-.12,np.linspace(0,Y.y1-1,ny)][None]*np.ones((nx,1));o.g=gur(np.c_[(o.q*3).ravel(),o.y.ravel(),(np.r_[np.linspace(-6,0,ns),np.zeros(ny)][None]*np.ones((nx,1))).ravel()],.9).reshape(nx,-1);k=np.clip(.5+o.g*1.6,0,1).ravel()[:,None];o.m=vet('#ff9a88',.4,.25,.05,.5,2.4,1.);o.o=ob(mesh('dolgu',np.zeros((nx*(ns+ny),3)),izgara(nx,ns+ny),o.m,col=C(c0)*k+C(c1)*(1-k)))
    def kur(o,gen,ust=0.,dip=1.):
        g=gen*(1-ss_(o.y,o.Y.y1-6,o.Y.y1));a=np.abs(o.q);zb=-o.Y.D*dip*(1-a**(1/.7));z=zb*(1-o.s)+(ust*(1-a**4)+.10*o.g+.05)*o.s;x=np.sign(o.q)*np.minimum(a*g+.02,g*np.clip(1+np.minimum(z,0)/o.Y.D,0,1)**.7+.03)
        upd(o.o,np.stack([x,o.y-.10*o.g*(o.y<0),z],-1).reshape(-1,3))
def trombosit(r=.3,n=4):
    """dikensi uzantılı trombosit ağları"""
    m=mat('trb','#e9c6ff','#ffffff',.8,.28,ic=.16,tane=.2,tolc=2.);O=[];g=np.random.default_rng(3);v,f=kure(1,3)
    for i in range(n):
        d=g.normal(size=(9,3));d/=np.linalg.norm(d,axis=1)[:,None];h=np.max(np.exp(((v@d.T)-1)*26),1);w=v*[1,1,.62]*(1+gur(v+i*4,1.6,.18))[:,None]+v*(h*.95)[:,None];O.append(mesh('trb',w*r,f,m))
    return O
def dip(n=260,y=4.,renk=('#c9584e','#a83a40'),ard='#7a1c28',s=1.,seed=4):
    """yara içi arka doku"""
    g=np.random.default_rng(seed);q=np.linspace(0,1,16);p0=g.uniform([-24*s,y,-20*s],[14*s,y+6*s,20*s],(n,3));an=g.normal(0,.55,n);L_=g.uniform(8,17,n)*s;P=np.stack([p0[:,:1]+q*L_[:,None]*np.cos(an)[:,None],p0[:,1:2]+.5*s*np.sin(q*6+an[:,None]*9),p0[:,2:]+q*L_[:,None]*np.sin(an)[:,None]+.5*s*np.sin(q*8+an[:,None]*20)],-1);v,f=tupler(P,g.uniform(.12,.40,(n,1))*s,7);ob(mesh('ko',v,f,et('ko','#e39a8c',renk[0],'#ffe8dc',.5,.35,ic=.05,lek=.4/s,tb=.2,to=2.2/s)));k=44*s;ob(mesh('ard',[(-k,y+7*s,-k),(k,y+7*s,-k),(k,y+7*s,k),(-k,y+7*s,k)],[(0,1,2,3)],et('ard',ard,'#4e101c','#ff9a88',.2,.5,ic=.05,lek=.3/s,tb=.5,to=.6/s)))
def sinir(b,uclar,z0=-27,r=.17,ust=.42):
    g=np.random.default_rng(6);seg=[];YOL=[]
    for x0,dx in uclar:
        kol=[np.array([x0+.5*math.sin(z*.6+x0),-1.75 if z<-7 else -1.2,z]) for z in np.linspace(z0,-4.6,17)];n=0.
        for a,c_ in zip(kol[:-1],kol[1:]):seg.append((a,c_,n,r*(1.25-.02*n)));n+=1
        for d in dx:
            uc=np.array([x0+d,-.75,zpap(np.array([x0+d]))[0]+ust]);ort=[kol[-1]*(1-w)+uc*w+np.array([.35*math.sin(w*6+d)-d*.25*math.sin(w*math.pi),-.15*math.sin(w*math.pi),0]) for w in np.linspace(0,1,9)];m=n
            for a,c_ in zip(ort[:-1],ort[1:]):seg.append((a,c_,m,r*(.72-.055*(m-n))));m+=1
            YOL.append(np.array(ort[::-1]+kol[::-1][1:]))
    o,ay,G_,_=dallar(seg,et('sinir','#ffd24a','#f0a028','#fff6c8',.7,.25,ic=.22,lek=.6,tb=.1),9,.05);ay(np.ones(len(G_)));return o,YOL
RUN=_t
