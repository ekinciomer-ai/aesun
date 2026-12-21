"""Bolum 2: ince bagirsak kur. Motor sahne.py'nin bas kismi. ayni arguman duzeni"""
import os,sys
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sahne.py')).read();_b,_r=_s.split('# =================== SAHNELER');_t='t0=time.time();kare='+_r.split('t0=time.time();kare=')[1]
exec(_b.replace('BG=(.0032,.0058,.0135)','BG=(.0120,.0022,.0042)'))
def et(ad,a,b,kenar='#ffb3a0',kg=.4,puruz=.42,ic=.04,lek=.35,dam=None,dol=.5,dkal=.05,tb=.35,to=2.2,sis=0,sis0=0,alfa=1,coat=.8):
    """islak doku: iki ton leke + damar agi + iki olcek bump + vernik"""
    m=mat(ad,a,kenar,kg,puruz,ic=ic,sis=sis,sis0=sis0,alfa=alfa,leke=(b,lek));n=m.node_tree.nodes;L=m.node_tree.links;P=n['P'];P.inputs['Coat Weight'].default_value=coat;P.inputs['Coat Roughness'].default_value=.13
    tx=n.new('ShaderNodeTexCoord');cs=P.inputs['Base Color'].links[0].from_socket
    if dam:
        nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=dol*1.6;nz.inputs['Detail'].default_value=3;L.new(tx.outputs['Object'],nz.inputs['Vector'])
        vm=n.new('ShaderNodeVectorMath');vm.operation='MULTIPLY_ADD';vm.inputs[1].default_value=(1.1/dol,)*3;L.new(nz.outputs[1],vm.inputs[0]);L.new(tx.outputs['Object'],vm.inputs[2])
        vo=n.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=dol;L.new(vm.outputs[0],vo.inputs['Vector'])
        mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=0;mr.inputs[2].default_value=dkal;mr.inputs[3].default_value=.85;mr.inputs[4].default_value=0;L.new(vo.outputs[0],mr.inputs[0])
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';L.new(mr.outputs[0],mx.inputs[0]);L.new(cs,mx.inputs[6]);mx.inputs[7].default_value=(*linlin(dam),1);cs=mx.outputs[2];L.new(cs,P.inputs['Base Color'])
    L.new(cs,P.inputs['Emission Color'])
    prev=None
    for k,(o,g) in enumerate(((to,tb),(to*5,tb*.16))):
        nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=o;nz.inputs['Detail'].default_value=3;L.new(tx.outputs['Object'],nz.inputs['Vector'])
        bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=g;bu.inputs['Distance'].default_value=.6/o*2;L.new(nz.outputs[0],bu.inputs['Height'])
        if prev:L.new(prev.outputs[0],bu.inputs['Normal'])
        prev=bu
    L.new(prev.outputs[0],P.inputs['Normal']);L.new(prev.outputs[0],P.inputs['Coat Normal']);return m
_f=None
def fon(d=900,g=1.0,renk='#7a0f22'):
    """kameraya bagli koyu kirmizi hale"""
    global _f
    m=bpy.data.materials.new('fon');m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links;n.clear();tx=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.25,.95,1);gr=n.new('ShaderNodeTexGradient');gr.gradient_type='QUADRATIC_SPHERE'
    L.new(tx.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],gr.inputs[0]);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';L.new(gr.outputs[1],mx.inputs[0]);mx.inputs[6].default_value=(*BG,1);mx.inputs[7].default_value=(*[x*g for x in linlin(renk)],1);e=n.new('ShaderNodeEmission');L.new(mx.outputs[2],e.inputs[0]);o=n.new('ShaderNodeOutputMaterial');L.new(e.outputs[0],o.inputs[0])
    k=d*1.0;w=ob(mesh('fon',[(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[(0,1,2,3)],m));w.parent=cam;w.location=(0,0,-d);w.scale=(k,k,1);w.visible_diffuse=w.visible_glossy=w.visible_shadow=False;_f=w
def isik(o=1,b=1):
    """o: sahne yaricapi olcegi"""
    k=o*o;alan((-16*o,-26*o,20*o),(0,0,0),7600*k*b,11*o,(1,.95,.9));alan((24*o,-8*o,-12*o),(0,0,0),3000*k*b,10*o,(1,.55,.5));alan((6*o,18*o,20*o),(0,0,0),6000*k*b,10*o,(1,.72,.62));alan((-20*o,6*o,-10*o),(0,0,0),1800*k*b,8*o,(.55,.6,1))
def izgara(nz,na,kapali=False):
    i,j=np.meshgrid(np.arange(nz-1),np.arange(na if kapali else na-1),indexing='ij');return np.stack([i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j],-1).reshape(-1,4)
def upd(o,v):
    o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());o.data.update()
def gur(v,s,k=1.):return np.array([noise.noise(Vector(p)*s) for p in v])*k
# yarim acik bagirsak (birim mm) --------------------------------
A0,A1=math.pi*-.06,math.pi*1.06
class Boru:
    R=12.5
    def __init__(o,nz=420,na=150,z0=-62,z1=62):
        o.nz,o.na=nz,na;o.z=np.linspace(z0,z1,nz)[:,None]*np.ones((1,na));o.a=np.linspace(A0,A1,na)[None]*np.ones((nz,1))
        p=np.c_[(np.cos(o.a)*o.R).ravel(),(np.sin(o.a)*o.R).ravel(),o.z.ravel()];o.g1=gur(p,.10).reshape(nz,na);o.g2=gur(p,.33).reshape(nz,na);o.g3=gur(p+50,.045).reshape(nz,na)
        o.mi=et('ic','#f07a72','#d23f4c','#ffcdbc',.42,.32,ic=.10,lek=.16,dam='#9c1a2c',dol=.16,dkal=.035,tb=.3,to=1.0);o.md=et('dis','#dc4f5a','#b42c42','#ffb0a0',.5,.36,ic=.06,lek=.2,dam='#7a0f24',dol=.12,dkal=.05,tb=.35,to=.8);o.mk=et('kes','#ffb48c','#e8746c','#ffd9c0',.3,.4,ic=.05,lek=.6,tb=.4,to=3)
        q=izgara(nz,na);o.i=ob(mesh('ic',np.zeros((nz*na,3)),q,o.mi));o.d=ob(mesh('dis',np.zeros((nz*na,3)),q[:,::-1].copy(),o.md))
        kq=[]
        for s in(0,1):
            for k in range(nz-1):
                for c in range(4):x=s*5*nz+k*5+c;kq.append((x,x+1,x+6,x+5))
        o.k=ob(mesh('kes',np.zeros((nz*10,3)),kq,o.mk))
    def kat(o,z,a,g):  # halka kivrimlar
        ph=z/11.+.35*np.sin(a*1.3+.6)+.5*o.g3f(z,a);return g*(5.0*np.exp(-((ph-np.round(ph))/.155)**2)*(.75+.35*np.sin(a*2+np.round(ph)*2.4)))
    def g3f(o,z,a):return np.sin(z*.037+a)*.4
    def kur(o,g=0,dar=None,duz=0):
        s=1 if dar is None else dar(o.z);r=o.R*s-o.kat(o.z,o.a,g)*s-(.5*o.g1+.35*o.g2)*(1-duz);ro=(o.R*s+3.0+.9*o.g1+.5*o.g2*(1-duz))
        vi=np.stack([r*np.cos(o.a),r*np.sin(o.a),o.z],-1);vo=np.stack([ro*np.cos(o.a),ro*np.sin(o.a),o.z],-1);upd(o.i,vi.reshape(-1,3));upd(o.d,vo.reshape(-1,3))
        K_=[]
        for j in(0,-1):
            for w in np.linspace(0,1,5):K_.append(vi[:,j]*(1-w)+vo[:,j]*w+np.array([0,-.5*math.sin(w*math.pi),0]))
        K_=np.stack(K_,1);upd(o.k,np.concatenate([K_[:,:5].reshape(-1,3),K_[:,5:].reshape(-1,3)]));return vi
def lokma(r=8.5):
    v,f=kure(1,6);g=gur(v,1.8,.20)+gur(v+9,4.5,.10)+gur(v+3,11,.045);return ob(mesh('lokma',v*(1+g)[:,None]*r,f,et('lokma','#e9b764','#b9772f','#ffe2a0',.3,.55,ic=.05,lek=.35,tb=.6,to=1.0,coat=.5)))
def b1():
    """boru uzayarak kurulur"""
    lens(34);fon();isik(5.2,.8);n=620;P=[]
    for i in range(7):
        x0,x1=(-1,1) if i%2==0 else(1,-1);z=78-i*26
        for t in np.linspace(0,1,60):P.append((lerp(x0,x1,t)*34,7*math.sin(t*3.1+i)+4*math.sin(i*2.1),z+4*math.sin(t*3.14+i*.8)))
        if i<6:
            for t in np.linspace(0,1,24)[1:-1]:a=math.pi*t;P.append((x1*(34+13*math.sin(a)),4*math.sin(i*2.1)+4*(t),z-13+13*math.cos(a)))
    from scipy.interpolate import splprep,splev
    tck,_=splprep(np.array(P).T,s=900);e=np.array(splev(np.linspace(0,1,n),tck)).T
    T_=np.gradient(e,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None];N_=np.zeros_like(T_);v=np.array([0,1.,0]);
    for i in range(n):v=v-T_[i]*(v@T_[i]);v/=np.linalg.norm(v);N_[i]=v
    B_=np.cross(T_,N_);na=72;an=np.linspace(0,2*math.pi,na,endpoint=False)
    g=gur(e+20,.05)[:,None];hal=10.2;m=et('dis','#ee6a6c','#c43848','#ffc6b4',.55,.32,ic=.09,lek=.07,dam='#8c1228',dol=.06,dkal=.05,tb=.35,to=.35)
    V0=e[:,None]+hal*(1+.10*np.sin(np.arange(n)*.55)[:,None]+.12*g)[...,None]*(np.cos(an)[None,:,None]*N_[:,None]+np.sin(an)[None,:,None]*B_[:,None]);V0=V0+gur(V0.reshape(-1,3),.12,1.2).reshape(n,na)[...,None]*(V0-e[:,None])/hal
    ic=ob(mesh('b',V0.reshape(-1,3),izgara(n,na,True)[:,::-1].copy(),m));mi=et('agiz','#f0a090','#d8706a','#ffd9c0',.6,.35,ic=.12,lek=.3)
    th=np.linspace(0,2*math.pi,40,endpoint=False);ph=np.linspace(0,2*math.pi,16,endpoint=False);tv=np.array([((hal-1.0+1.5*math.cos(p))*math.cos(a),(hal-1.0+1.5*math.cos(p))*math.sin(a),1.5*math.sin(p)) for a in th for p in ph]);tq=[(i*16+j,((i+1)%40)*16+j,((i+1)%40)*16+(j+1)%16,i*16+(j+1)%16) for i in range(40) for j in range(16)];tor=ob(mesh('tor',tv,tq,mi));dl=ob(mesh('delik',[(0,0,0)]+[(9.6*math.cos(a),9.6*math.sin(a),-.6) for a in th],[(0,i+1,(i+1)%40+1) for i in range(40)],mat('koyu','#2a0409',None)))
    def kare(u,t):
        k=int(lerp(26,n-1,ss(.0,.80,u)**.9));V1=V0.copy();V1[k:]=V0[k];V1[k+1:]=e[k];upd(ic,V1.reshape(-1,3))
        M_=Matrix(np.c_[N_[k],B_[k],T_[k]].tolist()).to_4x4();M_.translation=Vector(e[k]);tor.matrix_world=M_;dl.matrix_world=M_
        z=ss(0,.75,u);c=lerp(e[k]*[.6,0,1],np.array([0,0,0]),z);d=lerp(150,335,z);a=lerp(-.35,.12,u);bak(c+[d*math.sin(a),-d*math.cos(a),12],c);anc('uc',e[k])
    return kare
def kamera_boru(d,z,a=0,h=6):bak((d*math.sin(a),-d*math.cos(a),z+h),(0,0,z))
def b2():
    """duz boru: lokma kayip gider"""
    lens(38);fon();isik(1.7);b=Boru();b.kur(0,duz=.5);l=lokma(8.7);p=mat('besin','#ffd86a','#fff4c8',.8,.3,ic=.7);pm=mesh('b',*kure(.55,2),p);ps=[(ob(pm),rng.uniform(0,6.28),rng.uniform(1,11),rng.uniform(-9,9),rng.uniform(.6,1.4)) for _ in range(70)]
    def kare(u,t):
        k=max(0,(u-.12)/.80);z=52-112*(k**1.5);l.location=(0,1.5,z);l.rotation_euler=(t*2.6,.4,.3*t)
        for i,(o,a,r,dz,s) in enumerate(ps):
            o.location=(r*math.cos(a),r*math.sin(a)*.8,z+dz+6+10*k*s);o.scale=(s,)*3
        kamera_boru(lerp(92,84,u),lerp(2,-3,u),.16*math.sin(t*.3)-.1);anc('duvar',(8.5,8,12))
    return kare
def b3():
    """kivrimlar buyur"""
    lens(38);fon();isik(1.7);b=Boru();l=lokma(6.2)
    def kare(u,t):
        g=ss(.10,.50,u);b.kur(g,duz=.5*(1-g));k=max(0,(u-.42)/.6);l.location=(0,-1.5,46-62*k+1.5*math.sin(k*30)*g);l.rotation_euler=(t*.8,.4,.2*t);l.scale=(1,1,1-.08*math.sin(k*30))
        kamera_boru(lerp(84,64,ss(.05,.9,u)),lerp(-2,4,u),lerp(-.15,.22,u),lerp(6,14,u));anc('kiv',(7,8,1))
    return kare
def parmak(nr=11,na=12):
    """birim villus: yukseklik 1, taban yaricapi ~.16; (v, f, h)"""
    s=np.linspace(0,1,nr);h=np.where(s<.75,s/.75*.86,.86+.14*np.sin((s-.75)/.25*math.pi/2));r=np.where(s<.75,.165-.03*s,.1425*np.cos((s-.75)/.25*math.pi/2));an=np.linspace(0,2*math.pi,na,endpoint=False)
    v=np.stack([np.outer(r,np.cos(an)),np.outer(r,np.sin(an))*.72,np.repeat(h[:,None],na,1)],-1).reshape(-1,3);return v,izgara(nr,na,True),v[:,2]
def cerceve(N_):
    a=np.where(np.abs(N_[:,2:3])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]]));X=np.cross(a,N_);X/=np.linalg.norm(X,axis=1)[:,None];return X,np.cross(N_,X)
def tarla(P_,N_,boy,m,nr=9,na=10,bas=0):
    """cok sayida villus tek meshte"""
    v,f,h=parmak(nr,na);n=len(P_);X,Y=cerceve(N_);c=np.cos(rng.uniform(0,6.28,n))[:,None];s=np.sqrt(1-c*c);X,Y=X*c+Y*s,Y*c-X*s
    F=(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,4);o=ob(mesh('vil',np.zeros((n*len(v),3)),F,m));bo=boy*rng.uniform(.8,1.2,n);ph=rng.uniform(0,6.28,(n,2));eg=rng.normal(0,.09,(n,2))
    def ayar(g,t,sal=.10):
        g=np.broadcast_to(g,(n,));w=h**1.8
        dx=(eg[:,0]+sal*np.sin(t*1.5+ph[:,0]))[:,None]*w[None];dy=(eg[:,1]+sal*np.sin(t*1.2+ph[:,1]))[:,None]*w[None];k=(bo*g)[:,None];kk=(bo*np.clip(g*1.6,0,1))[:,None]
        L_=(v[None,:,0]*kk+dx*k)[...,None]*X[:,None]+(v[None,:,1]*kk+dy*k)[...,None]*Y[:,None]+(v[None,:,2]*k)[...,None]*N_[:,None];upd(o,(P_[:,None]+L_).reshape(-1,3))
    return o,ayar
def b4():
    """kivrimlarin ustunde villuslar"""
    lens(42);fon();isik(1.35,1.1);b=Boru(520,190,-44,44);V_=b.kur(1);nz,na=b.nz,b.na;dz=np.gradient(V_,axis=0);da=np.gradient(V_,axis=1);N_=np.cross(dz,da);N_/=np.linalg.norm(N_,axis=-1)[...,None];mer=np.stack([0*b.z,0*b.z,b.z],-1);N_*=np.sign((N_*(mer-V_)).sum(-1))[...,None];AR=np.linalg.norm(np.cross(dz,da),axis=-1)
    zz=np.abs(V_[...,2]+0)<34;w=(AR*zz).ravel();w/=w.sum();s=rng.choice(nz*na,26000,p=w,replace=True);P_=V_.reshape(-1,3)[s]+rng.normal(0,.12,(len(s),3));Nn=N_.reshape(-1,3)[s]
    # seyrelt
    from scipy.spatial import cKDTree
    tr=cKDTree(P_);al=np.ones(len(P_),bool)
    for i in range(len(P_)):
        if al[i]:
            for j in tr.query_ball_point(P_[i],.50):
                if j>i:al[j]=False
    P_=P_[al];Nn=Nn[al];print('villus',len(P_));m=et('vil','#f08a80','#d4545c','#ffd8c8',.55,.36,ic=.07,lek=.5,tb=.25,to=2.5);o,ay=tarla(P_-Nn*.08,Nn,1.75,m)
    def kare(u,t):
        g=np.clip((u*1.75-.10-(P_[:,2]+34)/68*.55)/.28,0,1);g=g*g*(3-2*g);ay(np.maximum(g,.001),t)
        z=ss(.30,1,u);c=lerp(np.array([0,2.,2]),np.array([1.5,9.,3.2]),z);d=lerp(56,17,z);a=lerp(.2,-.10,u);kk=lerp(np.array([11.,-54,16]),np.array([2.2,-1.0,-13.]),z);hd=lerp(np.array([0,2.,2]),np.array([.3,11.2,5.5]),z);bak(kk,hd,dof=float(np.linalg.norm(kk-hd)),f=1.1 if z>.3 else 4);anc('vil',(2.2,8.6,3.0))
    return kare
def buyukvillus(ac=True,m=None,H=20,nr=150,na=140):
    """tek villus kabugu, on tarafi acik (birim ~50 mikron)"""
    s=np.linspace(0,1,nr);h=np.where(s<.7,s/.7*(H-4.2),H-4.2+4.2*np.sin((s-.7)/.3*math.pi/2));r=np.where(s<.7,4.6-.5*s/.7+2.6*np.exp(-s*16),4.1*np.cos((s-.7)/.3*math.pi/2));an=np.linspace(math.pi*-.10,math.pi*1.10,na) if ac else np.linspace(0,2*math.pi,na,endpoint=False)
    return s,h,r,an
def hucreli(v,n_,sd,yk):
    """hucre kabarciklari: en yakin tohuma gore bombe"""
    from scipy.spatial import cKDTree
    d,_=cKDTree(sd).query(v,k=2);e=np.clip((d[:,1]-d[:,0])/.42,0,1);return v+n_*(yk*(np.sqrt(e)-.5))[:,None]
def b5():
    """villusun ici: atardamar, toplardamar, kilcal ag, lenf"""
    lens(36);fon();isik(1.15,.9);s,h,r,an=buyukvillus();nr,na=len(s),len(an);H=20
    def kab(dr):R_=np.maximum(r+dr,0);return np.stack([np.outer(R_,np.cos(an)),np.outer(R_,np.sin(an)),np.repeat((h+np.where(s>.7,dr*np.sin((s-.7)/.3*math.pi/2),0))[:,None],na,1)],-1)
    ds=kab(0);nn=np.stack([np.outer(np.ones(nr),np.cos(an)),np.outer(np.ones(nr),np.sin(an)),np.repeat(np.where(s>.7,(s-.7)/.3*1.4,0)[:,None],na,1)],-1);nn/=np.linalg.norm(nn,axis=-1)[...,None]
    sd=ds.reshape(-1,3)[rng.permutation(nr*na)];sec_=[];from scipy.spatial import cKDTree
    al=np.ones(len(sd),bool);tr=cKDTree(sd)
    for i in range(len(sd)):
        if al[i]:
            for j in tr.query_ball_point(sd[i],.72):
                if j>i:al[j]=False
    sd=sd[al];me_=et('epi','#f0867c','#d45a60','#ffd8c8',.6,.34,ic=.06,lek=.35,tb=.25,to=2.2);ob(mesh('epi',hucreli(ds.reshape(-1,3),nn.reshape(-1,3),sd,.34),izgara(nr,na),me_));ic=kab(-1.25);ob(mesh('epi2',ic.reshape(-1,3),izgara(nr,na)[:,::-1].copy(),et('lam','#b8404c','#8c2438','#ff9a90',.3,.5,ic=.04,lek=.3,tb=.4,to=1.6)))
    # kesit kenari: tek tek hucreler + cekirdek
    mh=et('hc','#f7a898','#ee8078','#ffe2d6',.45,.36,ic=.08,lek=.6,tb=.2,to=2);mc=mat('ck','#6a2f8e','#d9b0ff',.5,.4,ic=.12);hv,hf=kure(1,4);hc=mesh('hc',np.sign(hv)*np.abs(hv)**.72,hf,mh);cm_=mesh('ck',*kure(1,3),mc)
    pz=[];zc=.5
    for sg in(0,1):
        a=an[0] if sg==0 else an[-1]
        for zc in np.arange(.4,h[int(.7*nr)],.74):rr=np.interp(zc,h,r)-.62;pz.append((np.array([rr*math.cos(a),rr*math.sin(a),zc]),(math.cos(a),0)))
    for q in np.linspace(.08,math.pi-.08,17):pz.append((np.array([3.45*math.cos(q),-.9,H-4.2+3.45*math.sin(q)+.1]),(math.cos(q),math.sin(q))))
    for p,(cx,cz) in pz:
        th=math.atan2(cz,cx);o=ob(hc,p,(0,-th,0),(.70,.50,.365));o2=ob(cm_,p+np.array([-.2*math.cos(th),-.40,-.2*math.sin(th)]),(0,-th,0),(.24,.16,.19))
    mA=et('art','#e8262c','#b8101c','#ffb0a0',.6,.28,ic=.14,lek=.4,tb=.1);mV=et('ven','#4a52d8','#2c2f9c','#c0c4ff',.6,.28,ic=.12,lek=.4,tb=.1);mL=et('lenf','#f4ecc4','#e0cf8c','#ffffff',.6,.3,ic=.14,lek=.4,tb=.2);mK=et('kil','#f0484a','#8a3aa8','#ffc0c0',.6,.3,ic=.12,lek=.22,tb=.1)
    zz=np.linspace(-2,14.2,90);ld=np.c_[.15*np.sin(zz*.5),-.7+0*zz,zz];lr=.78+.10*np.sin(zz*1.9);lr[-14:]*=np.sqrt(np.linspace(1,0.02,14));LT=tup(ld,lr,mL,16)
    AT=tup(np.c_[1.75+.18*np.sin(zz*.6),-.55+.12*np.cos(zz),zz*1.03],np.linspace(.42,.22,90),mA,12);VT=tup(np.c_[-1.75+.18*np.sin(zz*.5+1),-.55+.12*np.cos(zz),zz*1.03],np.linspace(.26,.50,90)[::-1],mV,12)
    ka=[]
    for z0 in np.arange(1.2,15.6,1.15):
        for sg in(0,1):
            q=np.linspace(0,1,40);w=z0+1.0*q*(1 if sg else .4)+.25*np.sin(q*9+z0);R_=min(2.75,np.interp(z0+.8,h,r)-1.45);th=math.pi*q;y=(-.45 if sg else .9)*np.sin(th)*(1.0 if sg else 1.4)-.45
            ka.append(tup(np.c_[(1.75+(R_-1.75)*np.sin(th)**.5*(q<.5)+0)*np.cos(th) if False else np.interp(q,[0,.18,.5,.82,1],[1.75,R_,0,-R_,-1.75]) if sg==0 else 1.75*np.cos(th)*(1+.25*np.sin(th)),y+.12*np.sin(q*14+z0),w],.135,mK,8))
    for z0 in np.arange(.8,15,.95):
        for x in(-1,1):
            q=np.linspace(0,1,24);R_=min(2.75,np.interp(z0+.6,h,r)-1.45);ka.append(tup(np.c_[x*(1.75+(R_-1.75)*np.sin(q*math.pi)),-.6-.35*np.sin(q*math.pi),z0+q*1.5],.12,mK,8))
    # komsu villuslar
    pt=[(x,y) for x in np.arange(-30,31,10.5) for y in(13,24,36)]+[(-14,3),(14.5,4)];kom=[]
    s2,h2,r2,a2=buyukvillus(False,nr=70,na=48);kv=np.stack([np.outer(r2,np.cos(a2)),np.outer(r2,np.sin(a2)),np.repeat(h2[:,None],48,1)],-1).reshape(-1,3);km=mesh('kom',kv+gur(kv,.5,.4)[:,None]*np.sign(kv)*[1,1,0],izgara(70,48,True),et('kom','#c8505a','#a03444','#ffb0a0',.5,.4,ic=.04,lek=.3,tb=.5,to=1.6,sis=.028,sis0=34))
    for x,y in pt:kom.append(ob(km,(x+rng.uniform(-1.5,1.5),y,-1+rng.uniform(-1,1.5)),(0,0,rng.uniform(0,6)),rng.uniform(.85,1.05)))
    ms=mat('seker','#ffd24a','#fff6c8',.9,.3,ic=.8);mp=mat('prot','#6fe08a','#e6ffe8',.9,.3,ic=.55);my=mat('yag','#ffffff','#ffffff',.6,.3,ic=.6);sm=mesh('s',*kure(.17,2),ms);pm=mesh('p',*kure(.17,2),mp);ym=mesh('y',*kure(.22,2),my)
    ps=[]
    for i in range(120):
        k=i%3;sg=rng.choice([-1,1]);ps.append((ob([sm,pm,ym][k]),k,sg,rng.uniform(1.5,14.5),rng.random(),rng.uniform(-.5,.3)))
    def kare(u,t):
        b_=ss(.10,.40,u);y_=ss(.55,.72,u)
        for T_,g in((AT,b_),(VT,b_),(LT,y_)):T_.data.bevel_factor_end=max(.002,g);T_.hide_render=g<=0
        for i,o in enumerate(ka):
            g=ss(.18+.25*i/len(ka),.30+.25*i/len(ka),u);o.hide_render=g<=0;o.data.bevel_factor_end=max(.002,g)
        for i,(o,k,sg,z0,f_,yy_) in enumerate(ps):
            q=(f_+t*.20)%1;gg=ss(.40,.50,u) if k<2 else ss(.62,.72,u);R_=np.interp(z0,h,r);x=np.interp(q,[0,.45,.62,1],[R_+6,R_+.2,R_-1.35,1.75 if k<2 else .3]);z=z0+(q>.62)*(-(q-.62)*7 if k==2 else -(q-.62)*4)+.3*math.sin(t*2+i);o.location=(sg*x,-1.25+yy_*.5-(q<.5)*.5,z);o.scale=(max(1e-3,gg*min(1,q*8,(1-q)*8)),)*3
        z=lerp(8.0,9.8,u);d=lerp(47,38,ss(0,.6,u));a=lerp(.16,-.12,u);bak((d*math.sin(a),-d*math.cos(a),z+3),(0,0,z),dof=d-1,f=1.4)
        anc('kan',(1.75,-.9,11.5));anc('lenf',(.1,-1.4,7));anc('b',(0,0,0))
    return kare
def b6():
    """mikrovillus halisi"""
    lens(40);fon(300);isik(1.0,.9);mh=et('hc','#d8606a','#b03a4c','#ffc0b0',.4,.4,ic=.04,lek=.3,dam='#8a1830',dol=.14,dkal=.02,tb=.3,to=1.2,sis=.018,sis0=26)
    sd=sec(70,[(-34,34),(-14,60)],8.0,dene=9000) if False else None
    hx=[];d=9.2
    for i in range(-6,7):
        for j in range(-3,10):hx.append(((i+(j%2)*.5)*d+rng.normal(0,.35),j*d*.866+rng.normal(0,.35)))
    hx=np.array(hx);from scipy.spatial import cKDTree
    kd=cKDTree(hx);n1,n2=360,330;xs,ys=np.meshgrid(np.linspace(-40,40,n1),np.linspace(-24,66,n2),indexing='ij');xy=np.c_[xs.ravel(),ys.ravel()]
    def yuk(p):
        q,_=kd.query(p,k=2);e=q[:,1]-q[:,0];return 1.5*np.sqrt(np.clip(e/3.2,0,1))-1.9*np.exp(-(e/.45)**2)*0+(-2.2)*np.exp(-(e/.30)**2)
    ob(mesh('tab',np.c_[xy,yuk(xy)],izgara(n1,n2)[:,::-1].copy(),mh))
    g=.47;P_=np.array([((i+(j%2)*.5)*g,j*g*.866) for i in range(-75,76) for j in range(-42,125)]);P_+=rng.normal(0,.05,P_.shape);q,_=kd.query(P_,k=2);k=(q[:,1]-q[:,0]>.75)&(np.abs(P_[:,0])<8+.62*(P_[:,1]+22));P_=P_[k];z=yuk(P_);P3=np.c_[P_,z-.05];print('mikro',len(P3))
    m=et('mik','#ff9d8c','#ee6a70','#ffe6da',.75,.34,ic=.10,lek=.35,tb=0,to=2,sis=.018,sis0=26)
    v,f,hh=parmak(6,7);v=v*np.array([1,1.38,1]);n=len(P3);F=(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,4);o=ob(mesh('mv',np.zeros((n*len(v),3)),F,m));bo=rng.uniform(2.1,2.5,n);ph=rng.uniform(0,6.28,n);gg=np.hypot(P_[:,0],P_[:,1]-8);gg/=gg.max()
    ms=mat('seker','#ffd24a','#fff6c8',.9,.3,ic=.7);mp=mat('prot','#6fe08a','#e6ffe8',.9,.3,ic=.5);dm=[mesh('s',*kure(.34,3),ms),mesh('p',*kure(.34,3),mp)];da=[(ob(dm[i%2]),rng.uniform(-13,13),rng.uniform(-10,30),rng.random(),rng.uniform(.8,1.4)) for i in range(110)]
    def kare(u,t):
        k=np.clip((u-.10-gg*.42)/.13,0,1);k=np.maximum(k*k*(3-2*k),.002)[:,None];w=hh**2
        L_=np.stack([v[None,:,0]*1.05*np.minimum(1,k*2)+.16*np.sin(t*1.6+P_[:,:1]*.35+ph[:,None]*.25)*w*k,v[None,:,1]*1.05*np.minimum(1,k*2)+.10*np.sin(t*1.3+P_[:,1:]*.3)*w*k,v[None,:,2]*bo[:,None]*k],-1);upd(o,(P3[:,None]+L_).reshape(-1,3))
        for i,(x,a,b,f_,s) in enumerate(da):q=(f_+t*.14)%1;x.location=(a+.8*math.sin(t+i),b+.8*math.cos(t*.8+i),lerp(17,2.2,q));x.scale=(s*min(1,(1-q)*6,q*6)*ss(.25,.4,u)+1e-3,)*3
        z=ss(0,.95,u);kk=lerp(np.array([-3,-22,17.]),np.array([2.5,-12.5,8.2]),z);hd=lerp(np.array([0,8,0.]),np.array([0,4,1.2]),z);bak(kk,hd,dof=float(np.linalg.norm(kk-hd)),f=.9);anc('mik',(1.0,2.0,3.6))
    return kare
def b7():
    """kas katmanlari + peristaltizm"""
    lens(38);fon();isik(1.9,.85);na=120;nz=360;zz=np.linspace(-70,70,nz);an=np.linspace(0,2*math.pi,na,endpoint=False);mi=et('dis','#d8626a','#b04052','#ffb8a8',.45,.4,ic=.04,lek=.2,dam='#7a0f24',dol=.12,dkal=.05,tb=.3,to=.9);bo=ob(mesh('b',np.zeros((nz*na,3)),izgara(nz,na,True)[:,::-1].copy(),mi))
    mk1=et('kas1','#c4283a','#8e1428','#ff9a90',.5,.36,ic=.05,lek=.35,tb=.5,to=2.4);mk2=et('kas2','#e04a4c','#a82434','#ffb4a4',.5,.34,ic=.05,lek=.3,tb=.5,to=2.4);mz=et('zar','#f0a090','#e07a78','#ffd8c8',.7,.25,ic=.04,lek=.2,dam='#a01830',dol=.10,dkal=.045,tb=.2,to=.8)
    # halka lifler
    nh=62;ah=84;pr=8;hz_=np.linspace(-68,68,nh);v0=np.zeros((nh*ah*pr,3));HF=[]
    for k in range(nh):
        for i in range(ah):
            for j in range(pr):b=k*ah*pr;HF.append((b+i*pr+j,b+((i+1)%ah)*pr+j,b+((i+1)%ah)*pr+(j+1)%pr,b+i*pr+(j+1)%pr))
    hal=ob(mesh('hal',v0,np.array(HF),mk1));ha=np.linspace(0,2*math.pi,ah,endpoint=False);pa=np.linspace(0,2*math.pi,pr,endpoint=False);jz=rng.normal(0,.12,(nh,1))
    nu=44;nl=150;lz=np.linspace(-70,70,nl);LF=np.concatenate([izgara(nl,pr,True)+k*nl*pr for k in range(nu)]);uz=ob(mesh('uz',np.zeros((nu*nl*pr,3)),LF,mk2));la=np.linspace(0,2*math.pi,nu,endpoint=False)
    def kare(u,t):
        wz=lerp(74,-66,max(0,(u-.42)/.58));D_=lambda z:1-.46*np.exp(-((z-wz-13)/7.5)**2)+.20*np.exp(-((z-wz+4)/9.)**2) if u>.40 else np.ones_like(z)
        r=12.6*D_(zz)[:,None]+.4*np.sin(zz[:,None]*.5+an*2);upd(bo,np.stack([r*np.cos(an),r*np.sin(an),zz[:,None]*np.ones(na)],-1).reshape(-1,3))
        # katmanlar yukaridan asagi kaplanir; sag ustte soyulmus kalir
        g1=lerp(-72,80,ss(.04,.24,u));g2=lerp(-72,34,ss(.22,.42,u));k1=np.clip((g1-hz_)/6,0,1)[:,None,None]
        R1=(13.4*D_(hz_))[:,None]+.12*np.sin(ha*7+hz_[:,None]);rr=(R1[...,None]+1.05*k1*np.cos(pa));upd(hal,np.stack([rr*np.cos(ha)[None,:,None],rr*np.sin(ha)[None,:,None],hz_[:,None,None]+jz[...,None]+.25*np.sin(ha*3+hz_[:,None])[...,None]+1.12*k1*np.sin(pa)],-1).reshape(-1,3))
        z_=np.minimum(lz,g2);R2=15.1*D_(z_);uc=np.clip((g2-lz)/3,0.02,1);q=1.02*uc*np.minimum(1,.55+.5*D_(z_));A_=la[:,None]+.03*np.sin(z_*.12+la[:,None]*3);c_,s_=np.cos(A_),np.sin(A_);rr=R2[None]+q[None]*0
        x=np.stack([(R2[None,:,None]+q[None,:,None]*np.cos(pa))*c_[...,None]-q[None,:,None]*np.sin(pa)*s_[...,None],(R2[None,:,None]+q[None,:,None]*np.cos(pa))*s_[...,None]+q[None,:,None]*np.sin(pa)*c_[...,None],np.broadcast_to(z_[None,:,None],(nu,nl,pr))],-1);upd(uz,x.reshape(-1,3))
        kamera_boru(lerp(98,90,u),lerp(6,-4,u),lerp(.35,-.15,u),12);anc('hal',(8,-12,46));anc('uz',(-7,-14,6))
    return kare
def b8():
    """hucreler tabandan uca kayar, uctan dokulur"""
    lens(36);fon();isik(1.15,.95);H=20;s2,h,r,a2=buyukvillus(False,nr=200,na=60);L_=np.r_[0,np.cumsum(np.hypot(np.diff(h),np.diff(r)))];top=L_[-1]
    ta=np.stack([np.outer(np.maximum(r-.2,0),np.cos(a2)),np.outer(np.maximum(r-.2,0),np.sin(a2)),np.repeat(h[:,None],60,1)-.2],-1).reshape(-1,3);ob(mesh('ic',ta,izgara(200,60,True),et('lam','#e4666c','#c44a56','#ffb0a0',.4,.45,ic=.07,lek=.3)))
    hv,hf=kure(1,4);sh=np.sign(hv)*np.abs(hv)**.70;mg=[et('h%d'%i,a,b,'#ffe0d4',.55,.33,ic=.07,lek=.5,tb=.22,to=2) for i,(a,b) in enumerate((('#f78c84','#e06068'),('#f99a90','#e76c6c'),('#f28480','#d85a64')))];hm=[mesh('h',sh,hf,m) for m in mg];cm_=mesh('c',*kure(1,3),mat('ck','#7a3aa0','#e0bcff',.5,.4,ic=.10))
    hc=[];sp=.98
    for k in range(int(top/sp)+2):
        for j in range(30):hc.append((k*sp+rng.normal(0,.13),(j+(k%2)*.5+rng.normal(0,.13))/30*2*math.pi,rng.integers(0,3),rng.uniform(.88,1.16),rng.normal(0,.16)))
    obs=[ob(hm[c]) for _,_,c,_,_ in hc];TP=(int(top/sp)+2)*sp;mo=et('olu','#c89088','#8e5a58','#ffd8c8',.4,.55,ic=.05,lek=.8,tb=.5,to=2);om=mesh('olu',sh*(1+gur(sh,2,.25))[:,None],hf,mo);ol=[(ob(om),rng.random(),rng.uniform(0,6.28),rng.uniform(.5,1)) for _ in range(26)]
    kv=np.stack([np.outer(r[::3],np.cos(a2)),np.outer(r[::3],np.sin(a2)),np.repeat(h[::3][:,None],60,1)],-1).reshape(-1,3);km=mesh('kom',kv+gur(kv,.5,.4)[:,None]*np.sign(kv)*[1,1,0],izgara(len(r[::3]),60,True),et('kom','#c8505a','#a03444','#ffb0a0',.5,.4,ic=.04,lek=.3,tb=.5,to=1.6,sis=.028,sis0=34))
    for x in np.arange(-30,31,10.5):
        for y in(13,24,36):ob(km,(x+rng.uniform(-1.5,1.5),y,-1+rng.uniform(-1,1.5)),(0,0,rng.uniform(0,6)),rng.uniform(.85,1.05))
    for x,y in((-13.5,2),(13.8,3)):ob(km,(x,y,-.6),(0,0,x))
    from mathutils import Quaternion
    def kare(u,t):
        kay=t*1.15
        for o,(l0,a,c_,kb,do) in zip(obs,hc):
            l=(l0+kay)%TP
            if l>top:o.hide_render=True;continue
            o.hide_render=False;R_=np.interp(l,L_,r);z=np.interp(l,L_,h);e=.05;tz=np.interp(min(top,l+e),L_,h)-np.interp(max(0,l-e),L_,h);tr=np.interp(min(top,l+e),L_,r)-np.interp(max(0,l-e),L_,r);th=math.atan2(-tr,tz);w=max(.12,R_*2*math.pi/30*.62*kb)
            aa=a;o.location=(R_*math.cos(aa),R_*math.sin(aa),z);o.rotation_euler=(0,-th,aa) if False else Euler((0,0,0));q=Matrix.Rotation(aa,3,'Z')@Matrix.Rotation(-th,3,'Y')@Matrix.Rotation(do,3,'X');o.rotation_euler=q.to_euler();o.scale=(.62,w,.57*kb)
        for i,(o,f_,a,s) in enumerate(ol):
            q=(f_+t*.16)%1;o.location=(math.cos(a)*(1.2+7*q*s)+.4*math.sin(t+i),math.sin(a)*(1.0+4*q)-3*q,H+.6+7*q+.6*math.sin(q*5+i));o.rotation_euler=(t+i,t*.7,i);o.scale=(.52*min(1,q*9)*(1-.35*q)*min(1,(1-q)*5)+1e-3,)*3
        d=lerp(45,40,u);a=lerp(-.15,.18,u);z=lerp(8,12.8,ss(.1,.9,u));bak((d*math.sin(a),-d*math.cos(a),z+5),(0,0,z),dof=d-3,f=1.4);anc('kok',(3.2,-4.2,1.4));anc('uc',(2.0,-3,H+3.5))
    return kare
def b9():
    """yarim badminton kortu + insan; metre"""
    lens(36);fon(120);alan((-6,-8,9),(0,0,0),1900,5,(1,.95,.9));alan((8,3,6),(0,0,0),1300,5,(1,.6,.52));alan((0,9,5),(0,0,0),1500,6,(1,.72,.62))
    X,Y=6.1,6.7;nx,ny=190,205;xs,ys=np.meshgrid(np.linspace(-X/2,X/2,nx),np.linspace(-Y/2,Y/2,ny),indexing='ij');p=np.c_[xs.ravel(),ys.ravel(),0*xs.ravel()];dal=(.05*np.sin(ys*9+.8*np.sin(xs*2.1))).ravel()
    m=et('hali','#ee837a','#c84a54','#ffd0c0',.5,.35,ic=.06,lek=1.6,dam='#a01c30',dol=1.4,dkal=.03,tb=.4,to=5);zem=ob(mesh('zem',p+0,izgara(nx,ny)[:,::-1].copy(),m));g=.082;Q=np.array([((i+(j%2)*.5)*g,j*g*.866) for i in range(-37,38) for j in range(-47,48)]);Q=Q[(abs(Q[:,0])<X/2-.03)&(abs(Q[:,1])<Y/2-.03)];Q=Q+rng.normal(0,.008,Q.shape)
    kz=lambda q:.05*np.sin(q[:,1]*9+.8*np.sin(q[:,0]*2.1));P3=np.c_[Q,kz(Q)];o,ay=tarla(P3,np.tile([[0,0,1.]],(len(Q),1)),.15,et('vil','#f59488','#dc6268','#ffe0d2',.6,.35,ic=.08,lek=1.5,tb=.2,to=6),8,8)
    mc=mat('cizgi','#ffffff','#ffffff',.3,.4,ic=.9);kt=[]
    def ser(x0,y0,x1,y1,w=.05):kt.append(ob(mesh('c',[(x0-w/2 if x0==x1 else x0,y0-w/2 if y0==y1 else y0,.21),(x1+w/2 if x0==x1 else x1,y0-w/2 if y0==y1 else y0,.21),(x1+w/2 if x0==x1 else x1,y1+w/2 if y0==y1 else y1,.21),(x0-w/2 if x0==x1 else x0,y1+w/2 if y0==y1 else y1,.21)],[(0,1,2,3)],mc)))
    for a in((-X/2,-Y/2,-X/2,Y/2),(X/2,-Y/2,X/2,Y/2),(-X/2,-Y/2,X/2,-Y/2),(-X/2,Y/2,X/2,Y/2),(-2.59,-Y/2,-2.59,Y/2),(2.59,-Y/2,2.59,Y/2),(-X/2,Y/2-1.98,X/2,Y/2-1.98),(0,-Y/2,0,Y/2-1.98)):ser(*a)
    # file
    FL=[]
    ma=mat('ag','#ffffff','#ffffff',.2,.5,ic=.35);
    for z in np.linspace(.8,1.55,11):FL.append(tup(np.array([(-X/2,Y/2,z),(0,Y/2,z-.03),(X/2,Y/2,z)]),.006 if z<1.54 else .022,ma,6))
    for x in np.linspace(-X/2,X/2,74):FL.append(tup(np.array([(x,Y/2,.8),(x,Y/2,1.55)]),.005,ma,4))
    for x in(-X/2,X/2):FL.append(tup(np.array([(x,Y/2,0),(x,Y/2,1.57)]),.03,ma,10))
    ins=ob(mesh('insan',V['iv'],V['if'],mat('insan','#1b3a63','#9fd0ff',1.0,.4,ic=.03,camsi=True,alfa=.30)),(-.2,-.6,.16),(0,0,-.25))
    # karindaki bagirsak
    mb=et('bag','#ff8a80','#d8505a','#ffe0d0',.6,.3,ic=.45,lek=9,tb=.2,to=20);c=[]
    for i in range(7):
        for q in np.linspace(0,1,24):
            x=lerp(-1,1,q if i%2==0 else 1-q);c.append((x*(.072+.008*math.sin(i)),.0+.018*math.sin(q*9+i),1.115-i*.026+.010*math.sin(q*6+i*2)))
    from scipy.interpolate import splprep,splev
    tck,_=splprep(np.array(c).T,s=.004);bt=tup(np.array(splev(np.linspace(0,1,500),tck)).T,.0125,mb,10);bt.parent=ins
    def kare(u,t):
        k=ss(.08,.50,u);d=np.hypot(Q[:,0]+.2,Q[:,1]+.6);R_=k*6.6;g=np.clip((R_-d)/.6,0,1);ay(np.maximum(g*g*(3-2*g),.002),t,.12);dd=np.hypot(p[:,0]+.2,p[:,1]+.6);v=p.copy();e=np.clip((R_+.25-dd),0,None);sc=np.minimum(1,(R_+.25)/np.maximum(dd,1e-6));v[:,0]=-.2+(p[:,0]+.2)*sc;v[:,1]=-.6+(p[:,1]+.6)*sc;v[:,2]=dal*np.minimum(1,sc);upd(zem,v)
        ck=ss(.46,.56,u)
        for o in FL:o.hide_render=ck<=0;o.location.z=-1.2*(1-ck)
        for o in kt:o.hide_render=ck<=0;o.location.z=-.25*(1-ck)
        z=ss(.02,.52,u);kk=lerp(np.array([-.25,-3.1,1.45]),np.array([2.6,-15.2,10.2]),z);hd=lerp(np.array([-.2,-.6,1.12]),np.array([0,.1,.15]),z);kk=kk+np.array([-1.4*(u-.6)*(u>.6),0,0]);bak(kk,hd);anc('kar',(-.2,-.6,1.2))
    return kare
exec(_t)
