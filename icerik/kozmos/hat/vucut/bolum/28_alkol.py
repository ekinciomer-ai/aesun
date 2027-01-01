import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
ALK,ZEH,ASE='#ffb83a','#7fe02a','#6ad0ff'
class Kume:
    """arada yaratılan nesneleri toplar; gor(k) hepsini açar/kapatır (iki dünyalı sahneler)"""
    def __init__(o):o.once=set(x.name for x in S.objects);o.L=[]
    def bitti(o):o.L=[x for x in S.objects if x.name not in o.once and x.type in('MESH','CURVE','LIGHT') and not x.hide_render];return o
    def gor(o,k):
        for x in o.L:x.hide_render=not k
def birlestir(p):
    """[(v,f)] -> tek (v,f), üçgen/dörtgen karışık"""
    V_=[];F_=[];b=0
    for v,f in p:V_.append(v);F_+=[tuple(int(i) for i in x) for x in np.asarray(f)+b];b+=len(v)
    return np.concatenate(V_),F_
def mesane(G):
    g=np.random.default_rng(5);Y=[_yolk([(s*5.4,2.2,30),(s*3.6,1.4,24),(s*3.2,.6,16),(s*2.2,-1.,10.4),(s*.9,-2.4,8.4)],160) for s in(1,-1)];sm=et('ur','#ffd86a','#e8a830','#fff6d0',.6,.25,ic=.14,lek=.5,tb=.05)
    for y in Y:tek(y,.42,'ure',sm,10)
    A_=Akis(Y,'#ffe26a',110,.5,.35,2.2,7);v,f=kure(1,4);ob(mesh('ms',v*[3.8,3.2,3.4],f,mat('ms','#ffb0a0','#fff0e0',1.,.2,ic=.08,camsi=True,alfa=.18)),(0,-3.,7.6)).visible_shadow=False;I=ob(mesh('id',v,f,mat('id','#ffd23a','#fff8c0',.8,.15,ic=.35)),(0,-3.,7.6))
    def kare(u,t,G):A_.kare(t,1. if u>.60 else 0.,.55,bas=ss(.60,.72,u));k=lerp(.35,.92,ss(.66,1,u));I.scale=(3.5*k,2.9*k,3.1*k);I.location=(0,-3.,7.6-3.1*(1-k)*.6)
    return kare
def donel(pr,n=72):
    """(r,z) profilini döndürür"""
    pr=np.asarray(pr,float);a=np.linspace(0,2*math.pi,n,endpoint=False);v=np.stack([pr[:,:1]*np.cos(a),pr[:,:1]*np.sin(a),np.repeat(pr[:,1:],n,1)],-1).reshape(-1,3);return v,izgara(len(pr),n,True)
class Kupa:
    """kahve fincanı; dol(k) kahve düzeyi, buhar(t,k)"""
    def __init__(o,yer=(0,0,0),s=1.,renk='#f4f7ff',kol=1):
        o.E=bos();E=o.E;E.location=yer;E.scale=(s,)*3;o.s=s;m=et('kup',renk,'#c8d4ea','#ffffff',.6,.16,ic=.22,lek=.2,tb=.02);pr=[(0,-2.),(1.5,-2.),(1.75,-1.85),(2.05,-1.2),(2.3,0),(2.42,1.4),(2.46,1.9),(2.40,2.02),(2.28,1.98),(2.2,1.4),(2.06,0),(1.8,-1.2),(1.4,-1.7),(0,-1.75)];pr=np.array(pr);q=np.linspace(0,1,120);t=np.linspace(0,1,len(pr));p=np.c_[np.interp(q,t,pr[:,0]),np.interp(q,t,pr[:,1])];ob(mesh('kup',*donel(p),m)).parent=E
        a=np.linspace(-1.25,1.25,40);h=tek(np.c_[kol*(2.15+1.35*np.cos(a)),0*a,.1+1.25*np.sin(a)],.26*(1+.2*np.abs(a)/1.25),'kup',m,14);h.parent=E
        o.km=mat('khv','#4a2008','#ffce90',.6,.10,ic=.10);v,f=donel(np.c_[np.linspace(0,1,24),0*np.linspace(0,1,24)]);v[:,2]+=.02*np.sin(v[:,0]*7)*np.cos(v[:,1]*6);o.k=ob(mesh('khv',v,f,o.km));o.k.parent=E;o.cr=tek(np.c_[np.cos(np.linspace(0,2*math.pi,70)),np.sin(np.linspace(0,2*math.pi,70)),0*np.linspace(0,1,70)],.05,'crm',mat('crm','#c8803a','#ffe0b0',.6,.3,ic=.2),8);o.cr.parent=E;o.dol(1)
    def dol(o,k):z=lerp(-1.6,1.45,k);r=np.interp(z,[-1.6,-1.2,0,1.4,2],[1.45,1.78,2.04,2.18,2.2]);r=r if k>.01 else 1e-3;o.k.location=o.cr.location=(0,0,z);o.k.scale=(r,r,1);o.cr.scale=(r*.97,r*.97,1)
class Buhar:
    def __init__(o,n=5,R=1.3,boy=7.):o.n=n;o.R=R;o.b=boy;o.q=np.linspace(0,1,60);m=mat('bhr','#dfe9ff','#ffffff',.6,.6,ic=.5,camsi=True,alfa=.10);o.o=ob(mesh('bhr',*boru(np.zeros((n,60,3))+o.q[None,:,None],.1,10),m));o.o.visible_shadow=False
    def kare(o,p,t,k=1.):
        P=[];R=[]
        for i in range(o.n):f=i*2.4;a=i*2*math.pi/o.n;P.append(np.c_[o.R*math.cos(a)*.7+.55*np.sin(o.q*6-t*2.2+f)*(.3+o.q),.4*np.sin(a)+.3*np.cos(o.q*5-t*2+f),o.q*o.b*(.7+.3*math.sin(f))]+np.asarray(p));R.append(k*(.05+.42*np.sin(o.q*math.pi)**.8*(1-.4*o.q)))
        upd(o.o,boru(np.array(P),np.array(R)+1e-4,10)[0])
def duman_mat(renk='#a89c92',op=.34,g=.62):
    """yumuşak duman topu: kenarı saydam, ortası yarı örtücü"""
    m=parla_mat(renk,g);n=m.node_tree.nodes;L=m.node_tree.links;mx=[x for x in n if x.type=='MIX_SHADER'][0];s=mx.inputs[0].links[0].from_socket;k=n.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=op;k.name='OP';L.new(s,k.inputs[0]);L.new(k.outputs[0],mx.inputs[0]);return m
def yumusak(renk,op=.4,g=1.2):o=ob(mesh('ysk',*kure(1.,3),duman_mat(renk,op,g)));o.visible_shadow=False;return o
def mol_(tur,r=.5):
    """renkli küçük molekül: 'alk' alkol, 'zeh' asetaldehit (dikenli yeşil), 'ase' asetat, 'co2'"""
    v,f=kure(1,3);B={'alk':[((-.85,0,-.2),.62,ALK),((.15,0,.35),.62,ALK),((1.05,0,-.15),.55,'#ff5a2a'),((-1.35,0,.45),.3,'#fff6e0'),((-1.3,-.1,-.75),.3,'#fff6e0'),((1.6,0,.3),.3,'#fff6e0')],'zeh':[((-.75,0,-.15),.68,ZEH),((.3,0,.3),.66,ZEH),((1.15,0,-.2),.55,'#c040ff')],'ase':[((-.8,0,0),.62,ASE),((.25,0,0),.62,ASE),((.9,0,.75),.5,'#2a7aff'),((.9,0,-.75),.5,'#2a7aff')],'co2':[((-.95,0,0),.5,'#c8d4e4'),((0,0,0),.6,'#56606e'),((.95,0,0),.5,'#c8d4e4')]}[tur];V_=[];F_=[];K_=[];b=0
    for p,q,c in B:V_.append(v*q+np.array(p));F_.append(f+b);b+=len(v);K_.append(np.tile(C(c),(len(v),1)))
    if tur=='zeh':
        g=np.random.default_rng(2);d=g.normal(size=(22,3));d/=np.linalg.norm(d,axis=1)[:,None]
        for i,x in enumerate(d):o=np.array(B[i%2][0]);a,q=boru([np.array([o+x*.5,o+x*.9,o+x*1.15])],np.array([[.16,.10,.02]]),6);V_.append(a);F_.append(np.array(q)[:,[0,1,2]]+b);F_.append(np.array(q)[:,[0,2,3]]+b);b+=len(a);K_.append(np.tile(C('#e8ff7a'),(len(a),1)))
    m=mat('ml'+tur,'#ffffff','#ffffff',.7,.2,ic=.30,attr=True);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;return mesh('ml',np.concatenate(V_)*r,np.concatenate(F_),m,col=np.concatenate(K_))
class Enzim:
    """ısıran iki loblu enzim; yuva önde sağda. kare(ac 0..1, t, parlaklık)"""
    def __init__(o,yer,renk='#4a7aff',r=2.5,s=1.):
        o.E=bos();koy(o.E,yer,s);o.p=np.array(yer,float);o.s=s;o.m=[];o.L=[]
        for i,z in enumerate((1,-1)):
            v,f=kure(1,5);w=v*(1+gur(v+i*7+2,1.5,.30)+gur(v+i*3,3.8,.10))[:,None]*r*[1.15,.95,.78];w[:,2]=np.where(w[:,2]*z<0,w[:,2]*.62,w[:,2]);m=mat('enz',renk,'#f0f6ff',.9,.25,ic=.14,tane=.35,tolc=1.3);P=bos(ana=o.E);P.location=(-1.9,0,0);q=ob(mesh('enz',w+[1.9,0,z*1.62],f,m));q.parent=P;o.L.append((P,z));o.m.append(m)
        o.h=isikli(1.,'#fff0a0',.8);o.yuva=o.p+np.array([1.35,-.9,0])*s;o.r0=np.array(linlin(renk))
    def kare(o,ac,t,k=0.,sol=0.):
        for P,z in o.L:P.rotation_euler=(0,-z*(.02+.34*ac)+.03*math.sin(t*2),0)
        for m in o.m:n=m.node_tree.nodes;c=o.r0*(1-sol)+np.array(linlin('#8a8f9a'))*sol;n['RENK'].outputs[0].default_value=(*c,1);n['P'].inputs['Emission Strength'].default_value=.14*(1-.6*sol)+.5*k
        koy(o.h,o.yuva,2.4*o.s*k+1e-3)
class Hat:
    """moleküller enzime gelir, çevrilir, çıkar. z: yuvaya varış anları; gir/cik: yönler"""
    def __init__(o,en,a,b,z,gir=(-3,-3,13),cik=(7,-3,-11),r=.5,yay=3.,du=.14,tohum=1):
        g=np.random.default_rng(tohum);ma,mb=mol_(a,r),mol_(b,r);o.en=en;o.L=[(ob(ma),ob(mb),x,np.array(gir)+g.normal(0,yay,3)*[1,.4,.5],np.array(cik)+g.normal(0,yay,3)*[1,.4,.5],g.uniform(0,6.28,3)) for x in z];o.du=du
    def kare(o,u,t,sol=0.,tut=.022):
        ac=.25;k=0.
        for a,b,z,g0,c0,e in o.L:
            w=(u-z)/o.du;y=o.en.yuva
            if w<0:q=max(0,1+w);p=y*ss(0,1,q)+(y+g0)*(1-ss(0,1,q));koy(a,p+.12*np.sin(t*2+e),min(1,q*6)+1e-3,e*(1-q)+t*(1-q));koy(b,y,1e-3);ac=max(ac,ss(.55,.85,q)*(1-ss(.93,1,q)))
            else:
                q=np.clip((u-z-tut)/(o.du*1.2),0,1);koy(a,y,1e-3);koy(b,y+c0*q**1.3+.12*np.sin(t*2+e)*q,(1-ss(.9,1,q)*o.sil)+1e-3,e*q+t*q);k=max(k,1-abs((u-z)/tut-.5)*1.4 if u-z<tut else 0);ac=max(ac,ss(0,.15,q)*(1-ss(.3,.6,q)) if q>0 else 0)
        o.en.kare(ac,t,max(0,k)*(1-sol),sol)
    sil=1.
def mito_kapsul(n,g,b0=(-16,4,-20),b1=(16,15,20),s=1.):
    """arka planda enerji santralleri"""
    v,f=kure(1,4);w=v.copy();w[:,0]=np.sign(w[:,0])*np.abs(w[:,0])*2.1;w=w*(1+.05*np.sin(w[:,:1]*9));m=et('mit','#ff9a5a','#d8603a','#ffe4c8',.6,.3,ic=.10,lek=.6,tb=.3,to=1.6);me=mesh('mit',w*1.5*s,f,m);return [(ob(me,g.uniform(b0,b1),tuple(g.uniform(0,6.28,3))),g.uniform(0,6.28)) for _ in range(n)]
def hucre_ici(n=9,tohum=3):
    g=np.random.default_rng(tohum);dip(150,11.,('#c07a5a','#8a4a3a'),'#4a1a18');return mito_kapsul(n,g,(-14,7,-20),(14,12,20))
def kc_boya(G,nod=0.):
    """gövdedeki karaciğeri köşe boyalı yapar: kur(k yağ, n yumru/yara, z zehir)"""
    o=G.O['karaciger'][0];v=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);nn=norm_(o);o.data.color_attributes.new('Col','FLOAT_COLOR','POINT') if 'Col' not in o.data.color_attributes else 0;o.data.materials.clear();o.data.materials.append(vet('#ffb49a',.55,.22,.08,.16,1.4,1.));c0=C('#8e2f28')*(1+.35*gur(v,.5,1.))[:,None];g=np.random.default_rng(4);y=np.clip(.55+gur(v,.55,.8)+gur(v+9,1.4,.4),0,1);c_=np.array(sec(150,((-16,12),(-10,9),(30,49)),2.4));d,_=cKDTree(c_).query(v,k=2);e=d[:,1]-d[:,0];yum=np.sqrt(np.clip(e/1.6,0,1));bag=np.exp(-(e/.45)**2)
    def kur(k=0.,n=0.,z=0.):
        ky=np.clip(k*1.6-(1-y)*.9,0,1)[:,None]*.85;c=c0*(1-ky)+C('#ffc45a')*ky;nb=(n*(.35+.65*bag))[:,None];c=c*(1-nb)+(C('#d8b49a')*bag[:,None]+C('#9a6a4a')*(1-bag[:,None]))*nb;zz=z*np.exp(-(np.linalg.norm((v-[-5,-5,40])/[7,8,4.5],axis=1))**2)[:,None];c=c*(1-.75*zz)+C('#8ae02a')*.75*zz;renk_yaz(o,np.clip(c,0,1));upd(o,v+nn*(n*(.75*yum-.45)+.25*ky[:,0])[:,None])
    kur();o_=o;return kur
class Kadeh:
    """içki kadehi; dol(k). boş nesnesi E eğilir"""
    def __init__(o,s=1.):
        o.E=bos();pr=np.array([(0,-5.2),(2.1,-5.15),(2.2,-5.),(.35,-4.7),(.24,-3.),(.28,-1.6),(1.2,-1.),(2.3,.4),(2.6,2.),(2.35,4.),(2.25,4.05),(2.42,2.),(2.1,.5),(1.1,-.75),(0,-1.1)]);q=np.linspace(0,1,150);t=np.linspace(0,1,len(pr));p=np.c_[np.interp(q,t,pr[:,0]),np.interp(q,t,pr[:,1])];m=mat('cam','#dff4ff','#ffffff',1.5,.03,ic=.10,camsi=True,alfa=.10);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;a=ob(mesh('cam',*donel(p,90),m));a.parent=o.E;a.visible_shadow=False;pr=np.array([(0,-.95),(1.0,-.7),(2.0,.55),(2.32,1.9),(2.3,2.4),(0,2.4)]);t=np.linspace(0,1,len(pr));p=np.c_[np.interp(q,t,pr[:,0]),np.interp(q,t,pr[:,1])];v,f=donel(p,70);o.v=v;o.i=ob(mesh('icki',v,f,mat('icki','#c81a4a','#ffb0c0',.9,.08,ic=.30)));o.i.parent=o.E
    def dol(o,k,t=0.):z=lerp(-.9,2.4,k);w=o.v.copy();w[:,2]=np.minimum(w[:,2],z+.05*np.sin(w[:,0]*2+t*6));upd(o.i,w)
def v1():
    """kadeh; alkol karaciğere akar, ortasında zehirli yeşile döner"""
    def ek(G):
        K=Kadeh();kb=kc_boya(G);g=np.random.default_rng(3);n=30;A_=[(ob(mol_('alk',.62)) if i==0 else None) for i in range(1)];ma,mz=mol_('alk',.62),mol_('zeh',.70);A_[0].hide_render=True;f=g.random(n);O=[(ob(ma),ob(mz)) for _ in range(n)];e=g.normal(0,1,(n,3));Y=_yolk([(-1,-22,58),(-2.5,-18,52),(-4,-14,45),(-5,-12,40.5),(-6.5,-14,36),(-8,-17,30),(-9,-20,24)],160);HL=yumusak('#a8ff3a',.38,1.)
        def fn(u,t,_):
            d=ss(.04,.20,u);koy(K.E,(1.6+16*ss(.24,.42,u),-30,lerp(51.5,53,d)),1.0*(u<.43)+1e-3,(0,-1.05*d,0));K.dol(1-.75*ss(.08,.26,u),t);z=ss(.46,.66,u);kb(0,0,z*(1+.15*math.sin(t*8)));koy(HL,(-5,-11.5,40.5),6.5*z*(1+.05*math.sin(t*8))+1e-3)
            for i,(a,b) in enumerate(O):w=u*2.1-.22-f[i]*.95;p=Y[int(np.clip(w,0,1)*159)]+e[i]*[1.3,.8,.9];s=np.clip(w*8,0,1)*np.clip((1-w)*6,0,1);r=(t+i,i+t*.7,i);koy(a,p,s*(w<.55)+1e-3,r);koy(b,p,s*(w>=.55)*(1+.5*np.exp(-((w-.57)/.03)**2))+1e-3,r)
        return fn
    return govde_sahne([(0,(52,-.22,.03,(.5,-14,50))),(.24,(52,-.16,.03,(0,-12,49))),(.50,(46,-.30,.03,(-4,-6,41))),(1,(38,.06,.03,(-5,-8,38.5)))],nabiz=(1.3,),gizle=('mide','bagirsak'),capa={'zeh':(-7.,-15,35.)},kemik=False,ek=ek)
def yollar_(G):
    """mide ve ince bağırsaktan iner; sonra azı nefes, ter, idrarla çıkar"""
    A_=Akis([_yolk([(0,-6,75),(0,-1.4,70),(0,.6,60),(.6,1.,50),(3.4,-.6,44.5),(7.4,-3.6,40.),(5,-6.,35.6),(0,-5.4,33),(-4,-7.5,29),(3,-7.8,26),(-3,-7.8,22),(4,-7.6,18)],160)],ALK,130,.6,.9,2.2,4);g=np.random.default_rng(5);n=60;NF=Toplu(n,parla_mat('#ffd88a',1.2),2);f=g.random(n);e=g.normal(0,1,(n,3));v=G.vb;i=np.flatnonzero((v[:,1]<-5.5)&(v[:,2]>48)&(v[:,2]<64));P=v[g.choice(i,70)];TR=Toplu(70,mat('ter','#ffe0a0','#ffffff',1.1,.05,ic=.55,camsi=True,alfa=.6),2);tf=g.random(70);M=mesane(G)
    def fn(u,t,_):
        A_.kare(t,1-.9*ss(.34,.5,u),.45,bas=np.clip(u/.24+.1,0,1),olc=.9);k=ss(.66,.76,u);w=(f+t*.55)%1;NF.kare(np.c_[e[:,0]*(.5+2.6*w),-9.5-13*w,77.2-1.2*w+e[:,2]*(.3+1.6*w)],k*(.35+1.0*w)*np.sin(w*math.pi)+1e-4);q=(tf+t*.2)%1;TR.kare(np.c_[P[:,0],P[:,1]-.12,P[:,2]-2*np.maximum(0,q-.5)],.42*k*np.sin(q*math.pi)**.6+1e-4);M(lerp(.3,.85,ss(.55,1,u)),t,G)
    return fn
def v2():return govde_sahne([(0,(74,-.30,.05,(0,-2,62))),(.22,(62,-.10,.03,(0,0,30))),(.38,(60,.06,.03,(0,0,28))),(.60,(58,-.24,.03,(-3,0,40))),(.82,(146,-.10,.03,(0,0,48))),(1,(140,.06,.03,(0,0,48)))],akis=[('bagirsak','karaciger',ALK,.26,.46,110)],parla={'bagirsak':[(.10,0),(.24,.9),(.5,.1)],'karaciger':[(.42,0),(.54,1.1),(1,.5)]},nabiz=(1.25,),capa={'inb':(3.,-8.,24),'nef':(2.5,-15,76.5),'ter':(-6,-9.5,57),'idr':(2.,-6.5,8.5)},ek=yollar_)
def v3():
    """karaciğer hücresi: birinci enzim alkolü zehre çevirir; zehir doku ipliklerine yapışır"""
    lens(34);fon(renk='#4a1c18');isik(1.7,1.05);M=hucre_ici();E=Enzim((-.6,0,3.4),'#4a7aff',2.7);zs=[.16,.30,.40,.49,.57,.64,.71,.78];H=Hat(E,'alk','zeh',zs,(-3,-3,13),(1,-2.5,-12.5),.62,2.6,.15,2);H.sil=0.;B=[Bag(40,.40,.30,.085,i+3,('#f6e0d0','#e8b0a0'),30) for i in range(3)];HL=Toplu(8,parla_mat('#ff3a1a',1.6),3)
    for i,l in enumerate(H.L):l[4][:]=[-5.5+1.6*i-1.4,-1.6-.5*(i%2),-10.9+(i%3)*1.5]
    def kare(u,t):
        for o,f_ in M:o.rotation_euler.y+=0;o.location.x+=0
        H.kare(u,t);h=np.clip([(u-z-.16)*8 for z in zs],0,1);HL.kare(np.array([E.yuva+l[4] for l in H.L])+[0,.5,0],1.7*h*(1+.12*np.sin(t*8+np.arange(8)))+1e-4)
        for i,b in enumerate(B):b.kare((-13,.2+.3*i,-7.8+i*1.5-.0),(13,.4+.3*i,-7.2+i*1.4),[0,1,0],np.clip((h.mean()*1.3-b.bi)*.9,0,.55)*(u>.5),.5,.7*np.exp(-((b.w*0+b.sc-.5)/.3)**2)*h.mean())
        k=ss(.44,.66,u);kamera(lerp(lerp(25,20,ss(0,.3,u)),34,k),lerp(-.36,.22,u),.05,(0,0,lerp(3.2,-3.2,k)));anc('enz',E.p+[-2.,-2.,2.4]);anc('alk',H.L[2][0].location);anc('zeh',E.yuva+H.L[3][4]+[0,-.6,0])
    return kare
def v8():
    """ikinci enzim enerji santralinde; zehir asetata döner; kalp ve kas onu yakar"""
    K1=Kume();lens(34);fon(renk='#4a1c18');isik(1.7,1.05);g=np.random.default_rng(6);dip(150,13.,('#c07a5a','#8a4a3a'),'#4a1a18');nx,na=150,80;x=np.linspace(-1,1,nx);a=np.linspace(-math.pi*.06,math.pi*1.06,na);X,A_=np.meshgrid(x,a,indexing='ij');R=6.6*np.clip(1-np.abs(X)**5,0,1)**.5
    for k,(s,c0,c1) in enumerate(((1.,'#ff9a5a','#d8603a'),(.90,'#ffc08a','#e8804a'))):v=np.stack([X*12.5*s,1.5+R*s*np.sin(A_)*.9,R*s*np.cos(A_)],-1).reshape(-1,3);v=v*(1+gur(v+k,.5,.03))[:,None];ob(mesh('mit',v,izgara(nx,na),et('mit%d'%k,c0,c1,'#ffe4c8',.6,.3,ic=.10,lek=.5,tb=.25,to=1.4)))
    for i in range(7):
        xx=-9+3.*i+(.6 if i>2 else -.6)*0;u_=1 if i%2 else -1;q=np.linspace(0,1,40);zz=u_*(6.0-(6.6 if i not in(2,3,4) else 3.6)*q);y=np.linspace(0,1,14);Q,Y=np.meshgrid(q,y,indexing='ij')
        L_=3.3 if i not in(2,3,4) else 1.5;sv,sf=kure(1,5);w=sv/np.power((np.abs(sv)**3).sum(1),1/3)[:,None]*[.42,2.4,L_];w[:,0]+=.35*np.sin(w[:,2]*1.5+i);ob(mesh('kr',w+[xx,3.6,u_*(6.3-L_)],sf,et('kr','#ffc08a','#ea7a42','#fff0d8',.6,.3,ic=.12,lek=.5,tb=.2,to=1.4)))
    E=Enzim((-.8,-.6,0),'#22c8a8',2.0);zs=[.13,.21,.28,.35,.42,.48];H=Hat(E,'zeh','ase',zs,(-6,-4,13),(8,-4,-12),.56,1.8,.13,3);K1.bitti();c0=[x for x in S.objects if x.type=='LIGHT'];K2=Kume()
    def ek(G):
        g=np.random.default_rng(3);n=54;mc=mol_('co2',.55);O=[(ob(mc),g.random(),g.choice([-1,1]),g.normal(0,1,3)) for _ in range(n)];KA=[]
        def fn(u,t,_):
            k=ss(.76,.84,u)
            for i,(o,f,s,e) in enumerate(O):w=(f+t*.42)%1;p=_yo[int(w*99)]*[s,1,1]+e*(.3+1.8*ss(.7,1,w));koy(o,p,k*min(1,w*6,(1-w)*6)*1.2+1e-3,(t+i,i,t))
        return fn
    _yo=_yolk([(7,-6.5,48),(6,-5.5,54),(2.5,-4,60),(0,-3,66),(0,-4,73),(0,-9,77),(0,-15,78),(0,-22,80)],100)
    F=govde_sahne([(0,(74,-.28,.03,(-1,0,45))),(.52,(74,-.28,.03,(-1,0,45))),(.72,(62,-.05,.03,(0,0,50))),(1,(92,.12,.04,(2,0,58)))],akis=[('karaciger','kalp',ASE,.50,.64,90),('kalp','kol',ASE,.64,.84,90)],parla={'karaciger':[(.5,.6),(.7,0)],'kalp':[(.60,0),(.70,1.1),(1,.7)]},nabiz=(1.4,),gizle=('mide','bagirsak'),capa={'kyak':(1.5,-7.5,47)},ek=ek);K2.bitti()
    def kare(u,t):
        b=u<.53;K1.gor(b);K2.gor(not b)
        if b:
            H.kare(u,t);k=ss(.02,.18,u);kamera(lerp(36,23,k),lerp(-.30,.18,u*2),.06,(0,0,0));anc('enz',E.p+[-1.6,-1.8,1.9]);anc('ase',H.L[3][1].location if u>.30 else (0,0,0));[anc(a,p) for a,p in YER.items()];anc('kyak',(0,0,0))
        else:
            F(u,t);anc('enz',(0,0,0));anc('ase',(0,0,0))
            for x in S.objects:
                if x.name.startswith(('mide','bgr')) and 0:x.hide_render=True
    return kare
def damar_(nx=170,na=96,x0=-21.,x1=21.,R=5.2,m=None):
    x=np.linspace(x0,x1,nx);a=np.linspace(0,2*math.pi,na,endpoint=False);X,A_=np.meshgrid(x,a,indexing='ij');nz=gur(np.c_[X.ravel(),(R*np.cos(A_)).ravel(),(R*np.sin(A_)).ravel()],.45,.28).reshape(X.shape);m=m or mat('duv','#ee4a50','#ffc4b4',.9,.22,ic=.10,camsi=True,alfa=.17,tane=.35,tolc=1.1);o=ob(mesh('duv',np.c_[X.ravel(),(R*np.cos(A_)).ravel(),(R*np.sin(A_)).ravel()],izgara(nx,na,True),m));o.visible_shadow=False;return o
def v4():
    """zayıf ikinci enzim: zehir kanda birikir; yüz kızarır"""
    K1=Kume();lens(34);fon();isik(1.7,1.05);g=np.random.default_rng(7);dip(150,10.,('#c07a5a','#8a4a3a'),'#4a1a18');E=Enzim((-.8,0,7.0),'#22c8a8',2.2);H=Hat(E,'zeh','ase',[.14,.40],(-5,-3,9),(9,-3,3),.56,1.5,.13,3);D=damar_(R=4.4);D.location=(0,1.,-5.);al=al_mesh(1.35);AL=[(ob(al),g.random(),g.random()**.5*2.9,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(34)];mz=mol_('zeh',.46);n=70;Z=[(ob(mz),.04+.40*g.random(),g.random(),g.random()**.5*3.5,g.uniform(0,6.28),g.uniform(0,6.28,3),np.array([g.uniform(-9,9),g.uniform(-4,-1),g.uniform(8,14)])) for _ in range(n)];K1.bitti();K2=Kume()
    def ek(G):
        g=np.random.default_rng(6);cm=G.ten.node_tree.nodes['CAM'];rn=G.ten.node_tree.nodes['RENK'].outputs[0];v=G.vb;i=np.flatnonzero((v[:,1]<-4.)&(v[:,2]>76)&(v[:,2]<88)&(np.abs(v[:,0])<7.5)&(np.abs(v[:,0])>1.5));Q=v[g.choice(i,60)];L=Toplu(60,duman_mat('#ff3a2a',.15,.8),3);f=g.random(60);c0,c1=np.array(linlin('#d89878')),np.array(linlin('#d8301f'))
        def fn(u,t,_):k=ss(.58,.86,u);cm.inputs[3].default_value=.45+.25*k;rn.default_value=(*(c0*(1-k)+c1*k),1);L.kare(Q,1.25*np.clip(k*1.5-f*.5,0,1)*(1+.08*np.sin(t*7+f*9))+1e-4)
        return fn
    F=govde_sahne([(0,(44,-.44,.03,(0,-1,79))),(.5,(44,-.44,.03,(0,-1,79))),(1,(36,.14,.02,(0,-1,80)))],akis=[('kalp','beyin',ZEH,.40,.52,70)],ten=[(0,1.,'#ffb59a'),(.55,1.,'#ffb59a'),(.85,1.5,'#ff3a1c')],damar={'ten_damar':[(0,1.),(.56,1.),(.85,1.9)]},nabiz=(1.5,2.,.5,.8),capa={'yz':(4.6,-7.,79.5)},ek=ek);K2.bitti()
    def kare(u,t):
        b=u<.53;K1.gor(b);K2.gor(not b)
        if b:
            H.kare(u,t,.75)
            for q,f_,r_,b_,e in AL:q.location=(lerp(-20,20,(f_+t*.10)%1),1+r_*math.cos(b_),-5+r_*math.sin(b_));q.rotation_euler=e+t*1.1
            for o,z,f_,r_,b_,e,p0 in Z:w=ss(z,z+.10,u);h=np.array([lerp(-14,14,(f_+t*.10)%1),1+r_*math.cos(b_)-.6,-5+r_*math.sin(b_)]);koy(o,p0*(1-w)+h*w,1.*min(1,(u-z+.06)*14 if u>z-.06 else 0)+1e-3,e+t)
            kamera(lerp(29,36,ss(0,.4,u)),lerp(-.32,.10,u*2),.05,(0,0,lerp(3.,-1.2,ss(.1,.4,u))));anc('enz',E.p+[-1.8,-1.8,2.]);anc('zeh',(2,-3.2,-5));[anc(a,p) for a,p in YER.items()];anc('yz',(0,0,0))
        else:F(u,t);anc('enz',(0,0,0));anc('zeh',(0,0,0))
    return kare
def v5():
    """saat döner, kandaki alkol saatte bir kademe azalır; kahve ve duş değiştirmez"""
    lens(34);fon(renk='#1c2c5a');isik(1.7,1.1);g=np.random.default_rng(8);R=3.5;h=7.2;gm=mat('cam','#dff4ff','#ffffff',1.5,.03,ic=.08,camsi=True,alfa=.06);gm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;q=np.linspace(0,1,120);pr=np.array([(0,-h-R*.9),(R*.5,-h-R*.78),(R*.87,-h-R*.45),(R,-h),(R,h),(R*1.14,h+.15),(R*1.14,h+.5),(R*.92,h+.5)]);T_=np.linspace(0,1,len(pr));p=np.c_[np.interp(q,T_,pr[:,0]),np.interp(q,T_,pr[:,1])];tp=np.array([-2.2,0,-3.2]);o=ob(mesh('tup',*donel(p,80),gm),tp);o.visible_shadow=False
    pr=np.array([(0,-h-R*.8),(R*.45,-h-R*.69),(R*.80,-h-R*.40),(R*.92,-h),(R*.92,h*.72),(0,h*.72)]);T_=np.linspace(0,1,len(pr));p=np.c_[np.interp(q,T_,pr[:,0]),np.interp(q,T_,pr[:,1])];kn=ob(mesh('kan',*donel(p,70),mat('kan','#d8202c','#ff9a90',.9,.12,ic=.16,camsi=True,alfa=.30)),tp);kn.visible_shadow=False
    al=al_mesh(.8);AL=[(ob(al),np.array([g.uniform(-1,1)*2.,g.uniform(-1,1)*2.,g.uniform(-h-1.5,h*.66)]),g.uniform(0,6.28,3)) for _ in range(26)];ma=mol_('alk',.46);n=72;MO=[]
    for i in range(n):a=g.uniform(0,6.28);r=2.7*g.random()**.5;MO.append((ob(ma),np.array([r*math.cos(a),r*math.sin(a),lerp(-h-1.6,h*.64,(i+.5)/n)]),g.uniform(0,6.28,3),i/n))
    SE=bos();koy(SE,(4.6,-.5,8.6),1.);v,f=donel(np.array([(0,-.3),(2.7,-.3),(2.9,-.1),(2.9,.35),(2.65,.35),(2.6,.12),(0,.12)]),80);R_=np.array(Euler((math.pi/2,0,0)).to_matrix());b=ob(mesh('sat',v@R_.T,f,et('sat','#fff8e8','#e8e0d0','#ffffff',.4,.3,ic=.25,lek=.1,tb=.02)));b.parent=SE;km=mat('kol','#1a2440','#8aa0d0',.5,.3,ic=.05)
    for i in range(12):a=i*math.pi/6;t_=tek(np.array([[2.1*math.sin(a),-.2,2.1*math.cos(a)],[2.25*math.sin(a),-.2,2.25*math.cos(a)],[2.42*math.sin(a),-.2,2.42*math.cos(a)]]),.09,'cz',km,6);t_.parent=SE
    AK=[tek(np.array([[0,-.3,-.3],[0,-.3,L*.5],[0,-.3,L]]),r,'kol',mm,8) for L,r,mm in((1.45,.16,km),(2.1,.11,mat('kol2','#ff5a3a','#ffd0a0',.6,.3,ic=.4)))];[setattr(x,'parent',SE) for x in AK]
    KP=Kupa((0,0,0),1.25);BH=Buhar(5,1.3,5.);SU=Toplu(160,mat('su','#7fd0ff','#ffffff',1.,.1,ic=.5),2);sf=g.random(160);sx=g.uniform(-1,1,(160,2));DB=ob(mesh('dus',*donel(np.array([(0,1.2),(.5,1.2),(.6,.5),(1.9,.1),(2.0,-.2),(1.9,-.3),(0,-.3)]),60),et('dus','#d8e4f0','#9ab0c8','#ffffff',.6,.15,ic=.12,lek=.2,tb=.02)))
    PO=Toplu(n,parla_mat('#ffd060',1.5),2);HT=4
    def kare(u,t):
        sa=np.clip((u-.10)/.44,0,1)*3.;say=sa+.0*t;AK[1].rotation_euler=(0,say*2*math.pi,0);AK[0].rotation_euler=(0,say*2*math.pi/12,0);P=[];s_=[]
        sil=int(sa+1e-6) if sa<3 else 3
        for i,(o,p,e,k) in enumerate(MO):
            esik=(1-k)*HT*1.9;y=np.clip((sa-esik)*6,0,1);q=tp+p+.2*np.sin(t*1.1+e);koy(o,q,(1-y)+1e-3,e+t*.5);P.append(q);s_.append(.9*math.sin(y*math.pi))
        PO.kare(np.array(P),np.array(s_)+1e-4)
        for o,p,e in AL:koy(o,tp+p+.25*np.sin(t*.8+e),1.,e+t*.3)
        k=ss(.60,.70,u);c=np.array([4.4,-3.2,-3.8])+np.array([13,0,0])*(1-k);koy(KP.E,c,1.15*(k>.01)+1e-3);BH.kare(c+[0,0,1.6],t,k);d=ss(.74,.84,u);dp=np.array([4.9,-1.5,5.2+9*(1-d)]);koy(DB,dp,1.1*(d>.01)+1e-3,(0,0,0));w=(sf+t*.9)%1;SU.kare(np.c_[dp[0]+sx[:,0]*1.9*(1+.2*w),dp[1]+sx[:,1]*1.6,dp[2]-.5-9.*w],.11*(d>.8)*(1-ss_(w,.88,1))+1e-4);SE.location.z=8.6+10*ss(.60,.72,u)
        kamera(lerp(37,39,u),lerp(-.18,.14,u),.06,(.8,0,0));anc('alk',tp+[0,-3.4,1.5]);anc('sat',(4.6,-1,8.6));anc('khv',c+[0,-2,0]);anc('dus',dp)
    return kare
def v11():
    """alkol beyinciğe ulaşır, hücreleri susturur; beden sallanır"""
    def ek(G):
        Z=np.array([0,5.9,81.2]);HL=isikli(1.,'#ffb83a',.45);g=np.random.default_rng(4);n=46;KV=Toplu(n,parla_mat('#8fe0ff',2.2),2);d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];d[:,1]=np.abs(d[:,1]);d[:,0]*=1;f=g.random(n);ma=mol_('alk',.42);M=[(ob(ma),g.normal(0,1,3),g.random()) for _ in range(34)]
        def fn(u,t,_):
            k=ss(.24,.40,u);s=ss(.42,.60,u);koy(HL,Z+[0,1.,0],(5.2,3.6,3.2) if 0 else 4.9*k*(1+.04*math.sin(t*5))+1e-3);KV.kare(Z+d*[4.7,3.1,2.7],.55*(.5+.5*np.sin(t*9+f*40))**2*(1-s)*ss(.10,.2,u)*(u<.64)+1e-4)
            for i,(o,e,z) in enumerate(M):w=ss(.22+.2*z,.36+.2*z,u);h=Z+e/np.linalg.norm(e)*[4.9,3.4,2.9]*[1,1,1];h[1]=Z[1]+abs(h[1]-Z[1])+.3;koy(o,h+(np.array([1.5,7,-12])+e*2)*(1-w),min(1,w*8)*(1-ss(.60,.68,u))+1e-3,(t+i,i,t*.5))
        return fn
    F=govde_sahne([(0,(44,2.25,.08,(0,2,82))),(.20,(40,2.55,.02,(0,3,81.5))),(.54,(34,2.95,.0,(0,4,81.)),),(.72,(190,5.95,.03,(0,0,40))),(1,(196,6.28,.03,(0,0,40)))],akis=[('kalp','beyin',ALK,.0,.20,80)],nabiz=(1.4,),capa={'byc':(2.6,8.6,81.2)},ek=ek)
    def kare(u,t):F(u,t);k=ss(.66,.78,u);cam.rotation_quaternion=cam.rotation_quaternion@Euler((0,0,.20*k*math.sin(t*2.1))).to_quaternion()
    return kare
def v12():
    """vazopressin azalır, böbrekler suyu bırakır, mesane dolar"""
    def ek(G):
        M=mesane(G);g=np.random.default_rng(5);n=120;P=G.kan('hipofiz','bobrek');P2=G.kan('hipofiz','bobrek2');T_=Toplu(n,mat('vzp','#ff8ae0','#ffffff',.9,.2,ic=.55),2);f=g.random(n);e=g.normal(0,.45,(n,3));y=(np.arange(n)%2)[:,None]>0;SU=Toplu(140,mat('sud','#4ab8ff','#ffffff',1.,.1,ic=.6),2);sf=g.random(140);se=g.normal(0,.42,(140,3));b=np.array(YER['bobrek'],float);Y=_yolk([(b[0]*.72,b[1]-2.6,b[2]),(4.2,-2.4,b[2]-7),(3.6,-3.,b[2]-14),(2.2,-3.4,b[2]-20),(.9,-3.6,b[2]-22.5)],160);sg=np.where(np.arange(140)%2,1,-1);K=len(P)
        def fn(u,t,G):
            az=ss(.14,.40,u);w=(f+t*.16)%1;i=(w*(K-1)).astype(int);T_.kare(np.where(y,P[i],P2[np.minimum(i,len(P2)-1)])+e,.52*np.clip((1-.92*az-np.random.default_rng(1).random(n))*8,0,1)*(1-ss(.5,.56,u))+1e-4);M(lerp(.3,1,ss(.46,1,u)),t,G);q=(sf+t*.5)%1;k=ss(.48,.60,u);SU.kare(Y[(q*159).astype(int)]*np.c_[sg,1+0*sf,1+0*sf]+se,.42*k*np.sin(q*math.pi)**.5+1e-4)
        return fn
    return govde_sahne([(0,(40,-.52,.06,(0,-1,80))),(.14,(44,-.40,.05,(0,-1,76))),(.40,(66,-.10,.03,(0,0,46))),(.56,(56,.08,.02,(0,0,28))),(.80,(50,-.06,.0,(0,0,12.5))),(1,(46,-.12,.0,(0,0,12)))],parla={'hipotalamus':[(0,1.2),(.16,1.),(.3,-.5)],'bobrek':[(.44,0),(.56,1.),(1,.5)]},nabiz=(1.3,),gizle=('mide','bagirsak'),capa={'vzp':(0,-2.6,79.9),'idr':(2.2,-6.5,9.)},ek=ek)
def v13():
    """kalp hızlanır, atar damar gerilir; karaciğerden çıkan şeker azalır"""
    def ek(G):
        g=np.random.default_rng(5);n=110;P=G.kan('karaciger','kalp');v=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)],float);fk=np.array([(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);T_=Cok(n,v*.36,fk,mat('skr','#ffffff','#e8f4ff',.8,.2,ic=.7));f=g.random(n);e=g.normal(0,.55,(n,3));r=g.uniform(0,6.28,(n,3));h=g.random(n);HL=Halka(4,'#ff8a7a',.012,1.6);K=len(P)
        def fn(u,t,_):w=(f+t*.22)%1;k=ss(.46,.54,u);T_.kare(P[(w*(K-1)).astype(int)]+e+[0,-1.5,0],k*np.clip((1-.88*ss(.60,.88,u)-h)*8,0,1)+1e-4,don(r+t));HL.kare((1.5,-9,48),(t*1.3)%1.5,15.,k=float(.10<u<.44))
        return fn
    return govde_sahne([(0,(60,-.20,.03,(1,0,49))),(.36,(50,.10,.03,(1,0,49))),(.56,(58,-.26,.03,(-3,0,43))),(1,(50,-.06,.03,(-3,0,43)))],parla={'kalp':[(0,.3),(.12,1.1),(.44,.9),(.6,.2)],'karaciger':[(.44,0),(.54,.7),(.86,-.6)]},nabiz=(1.3,2.4,.02,.25),damar={'atar':[(0,1.),(.14,1.),(.34,1.3)]},gizle=('mide','bagirsak'),capa={'kp':(2.,-8,48),'skr':(-3.5,-7,44)},ek=ek)
class Yagli:
    """karaciğer hücreleri kümesi + yağ damlaları. kare(k yağ 0..1, t)"""
    def __init__(o,n=14):
        g=np.random.default_rng(6);v0,f0=kure(1,5);o.P=[];CK=[];s=6.6
        hx=[(i*s+(j%2)*s/2,j*s*.88) for j in range(-3,4) for i in range(-2,3)];v=v0/np.power((np.abs(v0)**3.4).sum(1),1/3.4)[:,None];m=mat('hep','#d8705a','#ffd8c4',1.,.2,ic=.12,camsi=True,alfa=.24,tane=.2,tolc=.8)
        for i,(x,z) in enumerate(hx):
            p=np.array([x,g.normal(0,.4),z]);q=ob(mesh('hep',v*(1+gur(v+i*3,1.2,.07))[:,None]*[3.25,2.6,2.95],f0,m),p);q.visible_shadow=False;c=p+[g.uniform(-.7,.7),.7,g.uniform(-.6,.6)];ob(mesh('ck',*kure(.95,4),et('ck','#8a4ac8','#5a2a98','#ecd8ff',.5,.3,ic=.14,lek=.9,tb=.3)) if i==0 else S.objects['ck0'].data,c).name='ck%d'%i
            for a in range(n):
                for _ in range(40):
                    d=g.uniform([-2.5,-1.7,-2.2],[2.5,1.2,2.2]);
                    if np.sum((d/[2.7,2.,2.4])**2)<1 and np.linalg.norm(d-(c-p))>1.45:break
                o.P.append(p+d)
        o.P=np.array(o.P);N_=len(o.P);o.r=g.uniform(.35,1.,N_)**1.3*1.05;o.f=g.random(N_);o.T=Toplu(N_,mat('yag','#ffd23a','#fffbe0',1.,.08,ic=.34),3)
    def kare(o,k,t):o.T.kare(o.P+.05*np.sin(t*1.3+o.P[:,[1,2,0]]*3),o.r*np.clip(k*1.5-o.f*.5,0,1)**.7+1e-4)
def kc_sahne(kam,fn):
    def ek(G):
        kb=kc_boya(G)
        def f(u,t,_):fn(kb,u,t)
        return f
    return govde_sahne(kam,gizle=('mide','bagirsak'),nabiz=(1.2,),nefes=(.25,),capa={'kc':(-6,-8,42)},kemik=False,ek=ek)
def v9():
    """hücrede yağ birikir; karaciğer sararır"""
    K1=Kume();lens(34);fon(renk='#4a1c18');isik(1.8,1.05);Y=Yagli();ma=mol_('alk',.5);g=np.random.default_rng(3);A_=[(ob(ma),g.uniform([-9,-5,-14],[9,-3,14]),g.uniform(0,6.28,3)) for _ in range(26)];K1.bitti();K2=Kume();F=kc_sahne([(0,(52,-.34,.03,(-3,0,40))),(.5,(52,-.34,.03,(-3,0,40))),(1,(43,.04,.03,(-3,0,40)))],lambda kb,u,t:kb(ss(.50,.86,u)));K2.bitti()
    def kare(u,t):
        b=u<.54;K1.gor(b);K2.gor(not b)
        if b:
            Y.kare(ss(.12,.50,u),t)
            for i,(o,p,e) in enumerate(A_):koy(o,p+[.8*math.sin(t+i),0,((t*2.2+i*3)%6)-3],1.*(1-.5*ss(.3,.5,u)),e+t)
            kamera(lerp(21,35,ss(.05,.5,u)),lerp(-.30,.16,u*2),.05,(0,0,lerp(1.5,0,u*2)));anc('yag',Y.P[14*17+3]+[0,-1,0]);[anc(a,p) for a,p in YER.items()];anc('kc',(0,0,0))
        else:F(u,t);anc('yag',(0,0,0))
    return kare
def v6():
    """içki bırakılınca yağ silinir; sürerse yara dokusu, siroz"""
    K1=Kume();lens(34);fon(renk='#0f4a5c');isik(1.8,1.05);Y=Yagli();K1.bitti();K2=Kume();F=kc_sahne([(0,(44,-.30,.03,(-3,0,40))),(.48,(44,-.30,.03,(-3,0,40))),(1,(38,.10,.03,(-3,0,40)))],lambda kb,u,t:kb(.45*(1-ss(.58,.8,u)),ss(.54,.88,u)));K2.bitti()
    def kare(u,t):
        b=u<.48;K1.gor(b);K2.gor(not b)
        if b:Y.kare(1-ss(.10,.40,u),t);kamera(lerp(33,25,ss(0,.48,u)),lerp(.20,-.20,u*2),.05,(0,0,0));anc('yag',Y.P[14*17+3]+[0,-1,0]);[anc(a,p) for a,p in YER.items()];anc('kc',(0,0,0))
        else:F(u,t);anc('yag',(0,0,0))
    return kare
def v7():
    """kandaki alkol yükselir; kişi yana çevrilir"""
    n0=set(x.name for x in S.objects);OK=[]
    def ek(G):
        a=np.linspace(-.5,1.9,60);r=21.;m=mat('ok','#5affb0','#ffffff',.7,.25,ic=1.2);p=np.c_[r*np.sin(a),-r*np.cos(a),0*a];b=tek(p,.75,'ok',m,10);v,f=donel(np.array([(0,0),(2.2,0),(0,4.2)]),30);u_=ob(mesh('oku',v,f,m));d=p[-1]-p[-2];u_.rotation_euler=yon(d);u_.location=p[-1].tolist();E=bos('okb');b.parent=E;u_.parent=E;OK.append(E);return lambda u,t,_:None
    F=govde_sahne([(0,(150,-.12,.03,(0,0,50))),(.40,(118,.10,.03,(0,0,52))),(.60,(160,.0,.05,(0,0,48))),(1,(150,.06,.04,(0,0,50)))],akis=[('bagirsak','karaciger',ALK,.0,.12,70),('karaciger','kalp',ALK,.06,.22,90),('kalp','beyin',ALK,.16,.36,110),('kalp','bacak',ALK,.20,.44,90)],parla={'beyin':[(.24,0),(.42,-1.),(1,-.8)]},ten=[(0,1.,'#ffb59a'),(.4,1.3,'#9ab0e8'),(1,1.3,'#9ab0e8')],nabiz=(.9,),nefes=(.16,),capa={'bey':(2.,-8,87)},ek=ek)
    D=bos('don');disi=set(OK)|{D,cam}
    for x in S.objects:
        if x.name not in n0 and x.parent is None and x.type in('MESH','CURVE','EMPTY') and x not in disi:x.parent=D
    def kare(u,t):
        F(u,t);k=ss(.62,.84,u);D.rotation_euler=(0,0,-1.25*k);q=ss(.56,.62,u)*(1-ss(.90,.96,u));koy(OK[0],(0,0,58),(-q-1e-3,q+1e-3,q+1e-3),(.42,0,.5-1.1*k));anc('yan',(12,-14,58));anc('bey',(2,-8,87))
    return kare
exec(RUN)
