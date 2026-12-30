import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
AZ,OK2,DZ='#4a9cff','#ff4a3c','#0e5a8c'
def koy(o,p,s=1.,r=None):
    o.location=Vector(np.asarray(p,float).tolist());o.scale=(max(s,1e-3),)*3 if np.ndim(s)==0 else s
    if r is not None:o.rotation_euler=r
def bos():E=bpy.data.objects.new('bos',None);S.collection.objects.link(E);return E
def kab_mat(alfa=.12,ic=.16):m=mat('kbc','#cfeeff','#ffffff',1.5,.04,ic=ic,camsi=True,alfa=alfa);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;return m
class Cok:
    """n kopya tek mesh; kare(P,s,R) R (n,3,3) isteğe bağlı"""
    def __init__(o,n,v,f,m):o.b=np.asarray(v,float);o.n=n;o.o=ob(mesh('cok',np.zeros((n*len(v),3)),(f[None]+np.arange(n)[:,None,None]*len(v)).reshape(-1,f.shape[1]),m));o.o.visible_shadow=False
    def kare(o,P,s,R=None):b=o.b[None].repeat(o.n,0) if R is None else np.einsum('nij,kj->nki',R,o.b);upd(o.o,(np.asarray(P)[:,None]+b*np.broadcast_to(np.asarray(s,float),(o.n,))[:,None,None]).reshape(-1,3))
def molekul(n,renk,ic=.35):
    """iki atomlu gaz molekülü"""
    v,f=kure(1,2);return Cok(n,np.concatenate([v*.78+[.62,0,0],v*.78-[.62,0,0]]),np.concatenate([f,f+len(v)]),mat('mo'+renk,renk,'#ffffff',.8,.2,ic=ic))
def don(e):
    """(n,3) euler -> (n,3,3)"""
    c,s=np.cos(e),np.sin(e);o,z=np.ones(len(e)),np.zeros(len(e));X=np.stack([o,z,z,z,c[:,0],-s[:,0],z,s[:,0],c[:,0]],1).reshape(-1,3,3);Z=np.stack([c[:,2],-s[:,2],z,s[:,2],c[:,2],z,z,z,o],1).reshape(-1,3,3);return Z@X
def damar_(nx=170,na=96,x0=-21.,x1=21.,R=5.2,m=None):
    x=np.linspace(x0,x1,nx);a=np.linspace(0,2*math.pi,na,endpoint=False);X,A_=np.meshgrid(x,a,indexing='ij');m=m or mat('duv','#ee4a50','#ffc4b4',.9,.22,ic=.10,camsi=True,alfa=.17,tane=.35,tolc=1.1);o=ob(mesh('duv',np.c_[X.ravel(),(R*np.cos(A_)).ravel(),(R*np.sin(A_)).ravel()],izgara(nx,na,True),m));o.visible_shadow=False;return o,X,A_
def alylar(n,g,r=1.2,R=3.4):al=al_mesh(r);return [(ob(al),g.random(),g.random()**.5*R,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(n)]
# ---------- dalgıç (baş +z, yüz -x, sırt +x) ----------
class Dalgic:
    def __init__(o,saydam=False,tup_=True,elbise=True):
        n0=set(S.collection.objects);Y=lambda P:P*np.array([1,1,1],np.float32)
        def fn(P):
            Q=P.copy();Q[...,1]=np.abs(Q[...,1]);D=_kap(P,(0,0,.2),(0,0,4.),1.35,1.55);D=_sm(D,_kap(Q,(0,0,4.6),(0,1.5,4.5),1.1,.85),.9);D=_sm(D,_el(P,(.1,0,-.6),(1.35,1.65,1.4)),.8);D=_sm(D,_kap(P,(0,0,5.4),(-.1,0,6.6),.62,.6),.6);D=_sm(D,_el(P,(-.15,0,7.7),(1.12,1.,1.32)),.4)
            K=_kap(Q,(0,1.95,4.4),(-1.,2.7,1.6),.62,.48);K=_sm(K,_kap(Q,(-1.,2.7,1.6),(-3.3,2.2,.4),.46,.34),.3);K=_sm(K,_el(Q,(-3.8,2.1,.2),(.62,.26,.36)),.25);D=_sm(D,K,.5)
            B=_kap(Q,(.1,.75,-1.2),(-.3,.95,-5.4),.95,.62);B=_sm(B,_kap(Q,(-.3,.95,-5.4),(.9,1.,-9.6),.64,.40),.4);return _sm(D,B,.6)
        v,f=_ag(fn,((-5,3),(-4,4),(-11,10)),.17);z=v[:,2];yz=(np.linalg.norm((v-[-1.1,0,7.5])*[1,1,.85],axis=1)<1.05)|(v[:,0]<-3.15);c=np.tile(C('#1c2c48'),(len(v),1));se=(np.abs(z-2.6)<.28)&(np.abs(v[:,1])<2.);c[se]=C('#ffb020');yan=(np.abs(np.abs(v[:,1])-1.62)<.35)&(z<0)&(z>-9);c[yan]=C('#ff7a2a');c[yz]=C('#e0a07c')
        if not elbise:c[:]=C('#e0a07c')
        if saydam:
            o.m=mat('dlg','#3a6ea8' if elbise else '#d88a6a','#c8ecff' if elbise else '#ffd8c0',1.1,.25,ic=.08,camsi=True,alfa=.10);o.m.node_tree.nodes['CAM'].inputs[4].default_value=.60
        else:o.m=vet('#a8dcff',.65,.35,.10,.10,2.,.5)
        o.b=ob(mesh('dlg',v,f,o.m,col=c));o.b.visible_shadow=not saydam
        cm=mat('cm','#9fe8ff','#ffffff',.9,.05,ic=.25);kr=mat('kr','#16181f','#7a90b0',.5,.35,ic=.03);kv,kf=kure(1,4);o.F=[]
        if elbise:
            ob(mesh('mk',kv*[.42,.86,.55],kf,kr),(-.98,0,7.95));ob(mesh('mc',kv*[.30,.72,.42],kf,cm),(-1.22,0,7.95));ob(mesh('rg',kv*[.42,.42,.34],kf,kr),(-1.35,0,7.05))
            for s in(1,-1):
                F=bos();x=np.linspace(0,1,26);w=np.linspace(-1,1,13);X,U_=np.meshgrid(x,w,indexing='ij');pv=np.stack([.35*X+.10*np.abs(U_)**2,U_*(.42+.75*X),-3.9*X],-1).reshape(-1,3);pf=izgara(26,13);pv=np.concatenate([pv,pv+[.16,0,0]]);pf=np.concatenate([pf,pf[:,::-1]+26*13]);p=ob(mesh('plt',pv,pf,et('plt','#ffb020','#e07a10','#fff0c0',.6,.35,ic=.10,lek=.4,tb=.05)));p.parent=F;F.location=(.9,s*1.,-9.7);o.F.append(F)
        if tup_:
            tm=mat('tp','#ffcf2a','#fff6c0',.8,.2,ic=.10);z=np.linspace(0,1,40);r=1.02*np.clip(np.minimum(z,1-z)/.10,0,1)**.5+.02;tek(np.c_[0*z+2.5,0*z,-.6+5.4*z],r,'tup',tm,30);tek(np.c_[0*z+2.5,0*z,4.7+.9*z],.26,'vn',kr,12);tek(_yolk([(2.5,.1,5.5),(1.6,1.5,6.4),(0,1.5,7.2),(-1.2,.5,7.0)],40),.13,'hrt',kr,9)
        o.E=bos();[setattr(q,'parent',o.E) for q in set(S.collection.objects)-n0 if q!=o.E and q.parent is None]
    def yuz(o,t,k=1.):
        for i,F in enumerate(o.F):F.rotation_euler=(0,.42*k*math.sin(t*3.4+i*math.pi),0)
DM_=[[(0,0,-.8),(.1,.1,2),(.1,.3,3.6),(-.1,.1,5.),(-.1,.2,6.6),(-.1,.2,8.2)]]+[[(.0,.0,-.8),(0,s*.75,-1.8),(-.3,s*.95,-5.4),(.9,s*1.,-9.3)] for s in(1,-1)]+[[(0,s*.3,3.8),(0,s*1.9,4.3),(-1.,s*2.7,1.6),(-3.6,s*2.1,.3)] for s in(1,-1)]
def ic_damar(D,r=.17):
    """dalgıcın içindeki ana damarlar; döner (nesne, örnek noktalar)"""
    P=[_yolk(p,70) for p in DM_];v,f=boru(np.array(P),np.linspace(r,r*.55,70)[None].repeat(5,0),9);o=ob(mesh('dd',v,f,et('dd','#ff3a40','#c01424','#ffb8a8',.7,.26,ic=.30,lek=.5,tb=.05)));o.parent=D.E;return o,np.concatenate(P)
class Deniz:
    """su: yüzey (z0), yüzen tozlar, ışık huzmeleri"""
    def __init__(o,z0=26.,n=150,kutu=((-22,22),(-6,34),(-40,24)),huzme=True,tohum=4):
        x=np.linspace(-90,90,110);X,Y=np.meshgrid(x,x+40,indexing='ij');v=np.c_[X.ravel(),Y.ravel(),0*X.ravel()+z0];v[:,2]+=gur(v,.13,1.5)+gur(v+5,.4,.4);m=mat('yz','#58c8f0','#f0ffff',1.2,.08,ic=.55,camsi=True,alfa=.45);o.y=ob(mesh('yz',v,izgara(110,110),m));o.y.visible_shadow=False;g=np.random.default_rng(tohum);o.k=kutu;o.p=np.stack([g.uniform(a,b,n) for a,b in kutu],1);o.t=Toplu(n,mat('toz','#bfeaff','#ffffff',.6,.4,ic=.5),1);o.s=g.uniform(.03,.09,n)
        if huzme:
            hm=bpy.data.materials.new('hz');hm.use_nodes=True;q=hm.node_tree.nodes;L=hm.node_tree.links;q.clear();e=q.new('ShaderNodeEmission');e.inputs[0].default_value=(*linlin('#8fdcff'),1);e.inputs[1].default_value=1.;tr=q.new('ShaderNodeBsdfTransparent');mx=q.new('ShaderNodeMixShader');lw=q.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;iv=q.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L.new(lw.outputs['Facing'],iv.inputs[1]);mu=q.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=.11;L.new(iv.outputs[0],mu.inputs[0]);L.new(mu.outputs[0],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(e.outputs[0],mx.inputs[2]);ou=q.new('ShaderNodeOutputMaterial');L.new(mx.outputs[0],ou.inputs[0])
            for i in range(7):a=-24+8*i;w=np.linspace(0,1,12);h=tek(np.c_[a+9*w,0*w+18+3*(i%3),z0-150*w],1.2+8*w,'hz',hm,18);h.visible_shadow=False
    def kare(o,t,akis=0.):
        """akis: tozların aşağı akış yolu (dalgıcın çıkış hissi)"""
        a,b=o.k[2];P=o.p.copy();P[:,2]=a+(P[:,2]-a-akis+.3*np.sin(t+P[:,0]))%(b-a);o.t.kare(P,o.s)
def soluk(n=26,tohum=2):
    """dalgıcın nefes kabarcıkları"""
    T_=Toplu(n,kab_mat(.10),2);g=np.random.default_rng(tohum);f=g.random(n);d=g.normal(0,1,(n,2));s=g.uniform(.14,.42,n)
    def kare(t,yer,k=1.,hiz=.5,boy=20):q=(f+t*hiz)%1;T_.kare(np.c_[yer[0]-.4+d[:,0]*(.3+1.1*q),yer[1]-.2+d[:,1]*(.3+q),yer[2]+boy*q],k*s*(.5+q)*np.sin(np.clip(q*1.05,0,1)*math.pi)**.4+1e-4)
    return kare
def v1():
    """dalgıç hızla yükselir; damarlarının içi köpürür"""
    lens(34);fon(renk=DZ);isik(2.0,1.1);De=Deniz(24);D=Dalgic(saydam=True);_,p=ic_damar(D,.20);g=np.random.default_rng(3);n=260;i=g.integers(0,len(p),n);e=g.normal(0,.10,(n,3));B=Toplu(n,kab_mat(.22,.5),2);B.o.parent=D.E;f=g.random(n);s=g.uniform(.10,.26,n);sl=soluk(34)
    def kare(u,t):
        z=lerp(-16,5.5,ss(-.3,.72,u));D.E.location=(0,0,z);D.E.rotation_euler=(.04*math.sin(t*2),-.06,.10*math.sin(t*.7));D.yuz(t*1.5);De.kare(t,16*t);k=np.clip((ss(.20,.86,u)*1.5-f)*4,0,1);P=p[i]+e*(1+.8*np.sin(t*5+f*40))[:,None];P[:,2]+=.25*((f*7+t*.8)%1);B.kare(P,s*k*(.7+.5*((f*5+t*.9)%1))+1e-4);sl(t,(-1.3,0,z+7.2),1,.8,16)
        q=ss(.30,.82,u);kamera(lerp(66,25,q),lerp(-.75,-.35,u),lerp(-.16,-.02,q),(0,0,lerp(z*.55,z+3.4,q)));anc('kab',np.array([0,-.2,z+2.2]))
    return kare
def v2():
    """derine indikçe basınç halkaları sıkar, azot dokuya dolar"""
    lens(34);fon(renk='#0a4470');isik(1.8,1.05);De=Deniz(30);D=Dalgic(saydam=True);ic_damar(D);g=np.random.default_rng(5);v=np.array([q.co[:] for q in D.b.data.vertices]);tr=v[g.choice(len(v),520,False)];ek=np.array([0,0,0.]);n=300;j=g.integers(0,520,n);a=g.uniform(.0,.8,n)[:,None];mrk=np.c_[0*tr[j][:,0],tr[j][:,1]*.55,tr[j][:,2]];H=tr[j]*(1-a)+mrk*a;M=molekul(n,AZ,.55);M.o.parent=D.E;f=g.random(n);R=g.uniform(0,6.28,(n,3));tp=np.array([(-1.3,0,7.),(0,.2,6.),(0,.2,3.6)])
    hm=mat('hl','#8fe0ff','#ffffff',.9,.2,ic=.7,camsi=True,alfa=.25);a_=np.linspace(0,2*math.pi,90);HL=[tek(np.c_[np.cos(a_),np.sin(a_),0*a_],.028,'hlk',hm,8) for _ in range(7)];[setattr(h,'visible_shadow',False) for h in HL]
    def kare(u,t):
        q=ss(-.05,.52,u);z=lerp(20,-26,q);D.E.location=(0,0,z);D.E.rotation_euler=(0,-.35*math.sin(q*math.pi),.12*math.sin(t*.6));D.yuz(t);De.kare(t,-14*t*(1-q))
        for i,h in enumerate(HL):w=(t*.45+i/7)%1;b=ss(.08,.5,u);h.location=(0,0,z-9+18*i/6);h.scale=(lerp(9,4.4,w)*(1-.1*b),)*2+(1,);h.hide_render=bool(w*b<.03 or w>.97);
        k=np.clip((ss(.42,.98,u)*1.5-f)*3,0,1);w=k[:,None];P=tp[1]*(1-w)+H*w+.05*np.sin(t*4+R);M.kare(P,.20*np.minimum(1,k*5)+1e-4,don(R+t));y=ss(.48,.86,u);kamera(lerp(78,34,y),lerp(-.8,-.45,u),lerp(.10,.03,u),(0,0,lerp(lerp(z*.75,z,q),z+1.5,y)));anc('azot',np.array([-.4,-1.4,z+1.4]));anc('d10',(3.4,14,2));anc('d',(0,-1,z+8.6))
    return kare
def v8():
    """hücre oksijeni yakar, azot yağ dolu dokuda birikir"""
    lens(34);fon(renk='#5a1c34');isik(1.9,1.1);dip(200,7,('#b84a5a','#8a3044'),'#5a1428');g=np.random.default_rng(6);hv,hf=kure(1,4);HU=[]
    for i,(x,z,r) in enumerate(((-4.6,7.2,3.7),(-4.9,-.6,3.6),(-3.9,-8.2,3.7))):
        m=mat('hu%d'%i,'#ff9aa0','#ffe4e0',1.1,.2,ic=.12,camsi=True,alfa=.16);h=ob(mesh('hu',hv*(1+gur(hv+i*4,1.3,.10))[:,None]*r,hf,m),(x,0,z));h.visible_shadow=False;ob(mesh('ck',hv*r*.34,hf,et('ck','#b04a9a','#7a2a70','#ffd0f4',.6,.3,ic=.15,lek=1.,tb=.2)),(x+.5,1.1,z+.6));P=[]
        for _ in range(9):d=g.normal(size=3);d=d/np.linalg.norm(d)*r*g.uniform(.45,.72);d[1]=-abs(d[1])*.8;ob(mesh('mt',hv*[.62,.32,.32],hf,et('mt','#ff9a3a','#d8601a','#ffe8b0',.7,.3,ic=.35,lek=1.4,tb=.3)),np.array([x,0,z])+d,g.uniform(0,6.28,3));P.append(np.array([x,0,z])+d)
        HU.append(P)
    MT=np.array(sum(HU,[]));ym=mat('yg','#ffd35a','#fff8d0',1.,.16,ic=.16,camsi=True,alfa=.20);YC=[(4.6,8.4,3.1),(4.9,2.1,3.3),(4.4,-4.4,3.2),(5.,-10.6,3.2)]
    for i,(x,z,r) in enumerate(YC):h=ob(mesh('yg',hv*(1+gur(hv+i*7,1.2,.06))[:,None]*r,hf,ym),(x,0,z));h.visible_shadow=False
    no=54;O_=molekul(no,OK2,.45);f=g.random(no);j=g.integers(0,len(MT),no);s0=np.c_[g.uniform(-1.4,1.4,no),g.uniform(-3,-1,no),np.full(no,17.)];FL=Toplu(no,parla_mat('#ffb04a',2.2),2);na=210;A_=molekul(na,AZ,.45);fa=g.random(na);y=g.integers(0,4,na);d=g.normal(size=(na,3));d=d/np.linalg.norm(d,axis=1)[:,None]*(g.random(na)**.4)[:,None]*.86;Y=np.array(YC);H=np.c_[Y[y,0],0*fa,Y[y,1]]+d*Y[y,2][:,None];a0=np.c_[g.uniform(-1.2,1.6,na),g.uniform(-3.4,-1.,na),np.full(na,18.)];R=g.uniform(0,6.28,(na,3))
    def kare(u,t):
        q=(f+t*.34)%1;w=ss_(q,0,.82)[:,None];m_=np.c_[0*q,-1.2+0*q,MT[j,2]];P=s0*(1-w)**2+2*w*(1-w)*m_+MT[j]*w**2;k=1-.85*ss(.45,.62,u);O_.kare(P,.36*k*(1-ss_(q,.78,.86))*np.minimum(1,q*12)+1e-4,don(R[:no]+t));FL.kare(MT[j]+[0,-.5,0],1.1*k*np.sin(np.clip((q-.80)/.20,0,1)*math.pi)+1e-4)
        k=np.clip((ss(.10,.96,u)*1.45-fa)*2.6,0,1);w=k[:,None];w=w*w*(3-2*w);m_=np.c_[0*fa+.4,-2.6+0*fa,H[:,2]+1];P=a0*(1-w)**2+2*w*(1-w)*m_+H*w**2+.08*np.sin(t*2.4+R);A_.kare(P,.37*np.minimum(1,k*8)+1e-4,don(R+t*.7));z=ss(.36,.62,u);kamera(lerp(38,37,z),lerp(-.20,.18,u),lerp(.05,.02,u),(lerp(-1.6,1.8,z),0,lerp(1.4,-1.,z)));anc('ok',MT[4]+[0,-.6,0]);anc('yag',(5.2,-2.9,-4.))
    return kare
def v3():
    """üstte yavaş çıkış: azot akciğere geçer. altta hızlı çıkış: kanda kabarcık"""
    lens(34);fon(renk='#4a2040');isik(1.9,1.1);dip(200,10,('#8a4468','#5e2c4c'),'#341428');g=np.random.default_rng(7);R_=4.;SG=[]
    for z in(8.6,-8.6):o,X,A_=damar_(150,72,-20,20,R_);o.location=(0,0,z);SG.append((alylar(16,g,1.15,2.5),z))
    x=np.linspace(-20,20,170);y=np.linspace(-4.5,9,60);X,Y=np.meshgrid(x,y,indexing='ij');v=np.c_[X.ravel(),Y.ravel(),13.6+.9*np.abs(np.sin(X.ravel()*.33))**.7+.25*np.sin(Y.ravel()*.8)];ob(mesh('alv',v,izgara(170,60),mat('alv','#ffb0a8','#fff0e8',1.,.3,ic=.12,camsi=True,alfa=.28,tane=.3)));n=120;M=molekul(n,AZ,.5);f=g.random(n);x0=g.uniform(-11,11,n);yz=g.normal(0,1.3,(n,2));R=g.uniform(0,6.28,(n,3));M2=molekul(90,AZ,.5);f2=g.random(90);y2=g.normal(0,1.5,(90,2));B0=np.array(sec(30,((-8.5,8.5),(-2.1,-.2),(-2.6,2.4)),1.35));nb=len(B0);B=Toplu(nb,kab_mat(.16,.24),3);fb=g.random(nb);rb=g.uniform(.5,1.05,nb)
    def kare(u,t):
        for L_,z in SG:
            for o,f_,r,a,e in L_:q=(f_+t*(.10 if z>0 else .10*(1-.7*ss(.55,.9,u))))%1;koy(o,(-20+40*q,r*math.sin(a)*.8+.6,z+r*math.cos(a)),1,e+t*.6)
        q=(f+t*.22)%1;w=ss_(q,.18,1.);P=np.c_[x0+4*q,-1.6+yz[:,0]*(1-.3*w),8.4+yz[:,1]*(1-w)+13*w];M.kare(P,.40*np.minimum(1,np.minimum(q*10,(1-q)*5))+1e-4,don(R+t));k2=1-ss(.55,.9,u)*.8;q=(f2+t*.10)%1;M2.kare(np.c_[-20+40*q,-1.6+y2[:,0]*.6,-8.6+y2[:,1]],.40*k2,don(R[:90]+t))
        k=np.clip((ss(.50,.98,u)*1.4-fb*.9)*2.2,0,1);B.kare(B0+[0,-.6,-8.6]+np.c_[.15*np.sin(t*2+fb*30),0*fb,.2*np.sin(t*2.6+fb*20)],rb*k*1.25*(1+.05*np.sin(t*6+fb*20))+1e-4);y_=ss(.40,.56,u);kamera(lerp(40,37,ss(.5,1,u)),lerp(-.22,.20,u),lerp(.10,-.02,y_),(0,0,lerp(10.6,-8.4,y_)));anc('hava',(1.,-1.6,17.4));anc('kab',B0[int(np.argmin(np.abs(B0[:,0])+np.abs(B0[:,2]-1)))]+[0,-1.4,-8.6])
    return kare
def v4():
    """kabarcık büyüyüp damarı tıkar; trombositler yapışır, ağ örülür"""
    lens(34);fon(renk='#3a1020');isik(1.9,1.1);dip(160,9,('#a8404a','#802c38'),'#4a1020');g=np.random.default_rng(8);o,X,A_=damar_(150,80,-20,20,4.6);L_=alylar(30,g,1.35,3.0);kv,kf=kure(1,5);B=ob(mesh('kb',kv,kf,kab_mat(.14,.22)));TB=trombosit(.62);nt=26;T_=[];
    for i in range(nt):a=g.uniform(2.0,5.6);x=g.uniform(-4.6,4.6);T_.append((ob(TB[i%4]),np.array([x,-3.3*abs(math.sin(a))-.55,4.0*math.cos(a)]),g.random(),g.uniform(0,6.28,3)))
    P=[];
    for i in range(70):a=g.uniform(0,6.28);b=a+g.uniform(.6,2.);x=g.uniform(-4.4,4.4);x2=x+g.uniform(-3,3);w=np.linspace(0,1,24);an=a+(b-a)*w;P.append(np.c_[x+(x2-x)*w,-np.abs(3.9*np.sin(an))-.45,4.15*np.cos(an)])
    P=np.array(P);v,f=boru(P,.075,6);FB=ob(mesh('fb',v,f,mat('fbr','#ffe9b0','#ffffff',.8,.3,ic=.35)));fv=v.copy();c_=P[:,:,None].repeat(6,2).reshape(-1,3);fo_=np.repeat(g.random(70),24*6)
    def kare(u,t):
        k=ss(.02,.40,u);r=lerp(.5,4.25,k);ln=r*(1+.45*ss(.30,.46,u));bx=lerp(-6,0,ss(0,.30,u));koy(B,(bx,0,0),(ln,r*(1+.01*math.sin(t*7)),r))
        dur=ss(.26,.44,u)
        for i,(o_,f_,r_,a,e) in enumerate(L_):
            if i%5<4:
                x0=-19+f_*17+t*3.0;h=-5.6-2.2*(i%6)*.95-r_*.3;x=min(x0,h) if u>.18 else -20+((f_*40+t*5)%40);x=x if u>.3 else lerp(-20+((f_*40+min(t,.3*N/30)*5)%40),min(x0,h),ss(.18,.3,u));koy(o_,(x,r_*math.sin(a)*.8,r_*math.cos(a)),1,e+t*.5*(1-dur))
            else:koy(o_,(5+f_*15+t*2.5*(1-dur),r_*math.sin(a),r_*math.cos(a)),1 if 5+f_*15+t*2.5<21 else 0,e+t*.4)
        for i,(o_,p,f_,e) in enumerate(T_):a=.42+.34*f_;q=ss(a,a+.14,u);koy(o_,np.array([p[0]-14*(1-q),p[1]*q-1*(1-q),p[2]]),1.*(q>.01)*(1+.08*math.sin(t*5+i)),e+t*(1-q)*2)
        b=np.clip((ss(.62,1.,u)*1.4-fo_)*4,0,1)[:,None];upd(FB,c_+(fv-c_)*b);kamera(lerp(34,30,ss(.4,.9,u)),lerp(-.30,.24,u),lerp(.08,.03,u),(lerp(-1.5,-.4,ss(.3,.6,u)),0,0));anc('kab',(bx+.4,-r*.8,r*.5));anc('trom',T_[int(np.argmin([q[2]+abs(q[1][0]-2)*.3 for q in T_]))][0].location)
    return kare
def v5():
    """omuz: kiriş ve kapsül çevresinde kabarcık, iltihap"""
    lens(34);fon(renk='#5a2028');isik(2.0,1.1);dip(200,11,('#c0545a','#963842'),'#5c1824');km=et('kem','#f2e6cc','#d8c29a','#fffaf0',.5,.35,ic=.08,lek=.5,tb=.25,to=1.6);kk=mat('kk','#bfe0f4','#ffffff',.9,.12,ic=.12)
    hum=lambda P:_sm(_sm(_el(P,(0,0,0),(4.4,4.3,4.4)),_el(P,(-3.4,-.6,-1.),(2.3,2.4,2.8)),1.),_kap(P,(-1.4,0,-3),(-2.8,0,-26),2.6,1.75),1.8);v,f=_ag(hum,((-8,6),(-6,6),(-22,6)),.24);ob(mesh('hum',v,f,km));v,f=_ag(lambda P:np.maximum(_el(P,(.25,0,.2),(4.62,4.5,4.62)),-(P[...,0]+P[...,2]*.7-1.)),((-6,6),(-6,6),(-6,6)),.2);ob(mesh('kk',v,f,kk))
    sk=lambda P:np.maximum(_sm(_el(P,(7.2,0,.4),(3.,3.4,5.)),_sm(_kap(P,(8,.6,2),(13,1.5,7),2.,1.6),_kap(P,(8,1.5,-1),(12,2.5,-12),1.9,1.2),1.5),1.5),-_el(P,(0,0,0),(5.3,5.4,5.5)));v,f=_ag(sk,((3,15),(-5,5),(-14,10)),.24);ob(mesh('sk',v,f,km));v,f=_ag(lambda P:_sm(_kap(P,(-5.4,-.6,8.),(5.,.6,9.2),1.,1.3),_kap(P,(5,.6,9.2),(14,2,8.6),1.2,1.1),1.),((-7,15),(-3,4),(6,11)),.22);ob(mesh('ak',v,f,km))
    kp=mat('kps','#ff9a94','#ffe8e0',1.,.2,ic=.10,camsi=True,alfa=.14);v,f=_ag(lambda P:np.maximum(_sm(_el(P,(1.6,0,0),(6.4,5.6,5.9)),_kap(P,(-2,0,-3),(-2.4,0,-7),3.6,2.7),2.),-(P[...,2]+7.6)),((-9,9),(-7,7),(-9,7)),.24);KP=ob(mesh('kps',v,f,kp));KP.visible_shadow=False
    q=np.linspace(-1,1,9);TN=np.array([_yolk([(13,.6+a*.8,6.4+.2*a),(6,-.6+a*1.5,6.6),(0,-1.2+a*1.9,6.1),(-4.4,-1.2+a*1.6,2.6),(-5.6,-1.4+a*1.3,-.8)],50) for a in q]);v,f=boru(TN,np.interp(np.linspace(0,1,50),[0,.4,1],[.62,.40,.36])[None].repeat(9,0),8);w=np.tile(np.repeat(np.linspace(0,1,50),8),9);c=C('#c4353a')*(1-ss_(w,.12,.36))[:,None]+C('#fff0e2')*ss_(w,.12,.36)[:,None];TM=vet('#ffd0c0',.5,.28,.10,.2,2.);TO_=ob(mesh('tn',v,f,TM,col=c));w_=ss_(w,.3,.5)
    g=np.random.default_rng(9);n=74;j=g.integers(0,9,n);i=g.integers(16,48,n);P=TN[j,i]+g.normal(0,.35,(n,3))+[0,-.5,.1];v0=np.array([q_.co[:] for q_ in KP.data.vertices]);v0=v0[(v0[:,1]<-1.5)];P=np.concatenate([P,v0[g.choice(len(v0),60,False)]]);n=len(P);B=Toplu(n,kab_mat(.20,.34),3);fb=g.random(n);rb=g.uniform(.25,.62,n);HL=[ob(mesh('hl',*kure(1,3),parla_mat('#ff3a20',.55)),p) for p in((-1.5,2.4,5.4),(-4.6,2.4,1.6),(3.,3,1.))]
    def kare(u,t):
        ab=.5+.5*math.sin(t*5);k=np.clip((ss(.06,.72,u)*1.4-fb)*2.6,0,1);B.kare(P+.06*np.sin(t*3+fb[:,None]*30),rb*k*(1+.06*np.sin(t*7+fb*30))+1e-4);z=ss(.42,.80,u);renk_yaz(TO_,np.clip(c*(1-(.55*z*w_)[:,None])+C('#ff2a1c')*(.62*z*w_*(.8+.3*ab))[:,None],0,1))
        for h in HL:h.scale=(4.2*z*(.9+.14*ab)+1e-3,)*3
        KP.scale=(1+.05*z,)*3;kamera(lerp(52,36,ss(.05,.55,u)),lerp(-.40,.20,u),lerp(.14,.08,u),(lerp(1.,-1.4,ss(.05,.55,u)),0,lerp(-1.,2.6,ss(.05,.55,u))));anc('omuz',(1.6,-4.6,-1.5));anc('kir',TN[2,24]+[0,-.7,.3])
    return kare
# ---------- beden sahneleri ----------
def omur_(G):
    """bacaktan gelen sinyal omurilikteki kabarcıklarda kesilir"""
    om=_yolk(G.OM,200);j=int(np.argmin(np.abs(om[:,2]-31)));AY=[]
    for s in(1,-1):b=_yolk(G.bac,160)[::-1]*[s,1,1];AY.append(np.concatenate([b,om[:j][::-1]]))
    esit=lambda P:(lambda l:np.stack([np.interp(np.linspace(0,l[-1],160),l,P[:,k]) for k in range(3)],1))(np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]);AY=[esit(p) for p in AY];A_=Akis(AY,'#fff08a',150,.62,.6,2.6,5);ks=float(np.mean([np.argmin(np.abs(p[:,2]-38))/159 for p in AY]));g=np.random.default_rng(4);n=46;z=g.uniform(33,45,n);x=np.array([om[np.argmin(np.abs(om[:,2]-q))] for q in z]);P=x+g.normal(0,1,(n,3))*[.7,.5,.3]+[0,.7,0];B=Toplu(n,kab_mat(.30,.6),3);f=g.random(n);r=g.uniform(.34,.85,n);HL=ob(mesh('hl',*kure(1,3),parla_mat('#ff4a2a',1.3)),(0,4.2,39));HL.visible_shadow=False
    def kare(u,t,G):
        k=ss(.34,.62,u);A_.kare(t,1.,.42,bas=min(1,u/.20) if u<.40 else lerp(1.,ks-.01,ss(.40,.50,u)),olc=.9);B.kare(P,r*np.clip((k*1.5-f)*3,0,1)*(1+.06*np.sin(t*6+f*30))+1e-4);HL.scale=(3.6*k*(1+.12*math.sin(t*7))+1e-3,)*3
    return kare
AR=math.pi+.36-2*math.pi
def v11():return govde_sahne([(0,(190,AR,.03,(0,0,8))),(.26,(120,AR+.1,.04,(0,3,30))),(.46,(44,AR+.25,.04,(0,4,39))),(.66,(40,AR+.40,.03,(0,4,39))),(1,(200,AR+.50,.03,(0,0,2)))],parla={'omurilik':[(0,.3),(.40,.5),(.55,-.2)]},ten=[(0,1.,'#ffb59a'),(.6,1.,'#ffb59a'),(.85,1.25,'#8fa8ff')],capa={'om':(0,6.2,39),'bac':(9.6,3.6,-36)},nabiz=(1.3,),ek=omur_)
def gecit(G):
    """kabarcıklar: toplardamar → kalp → akciğer; küçük geçitten beyne"""
    g=np.random.default_rng(6);m=kab_mat(.35,.75);Y1=[np.concatenate([G.kan(b,'kalp')]) for b in('bacak','bacak2')];Y2=[G.kan('kalp',a) for a in('akciger','akciger2')];Y3=[G.kan('kalp','beyin')];T1,T2,T3=Toplu(70,m,3),Toplu(60,m,3),Toplu(34,m,3);bk=G.kp[(G.kp[:,1]<2)&(G.kp[:,2]>83)][:34];bk=np.concatenate([bk]*3)[:34];f=g.random(70);d=g.normal(0,.45,(70,3))+[0,-1.,0];LP=[]
    for s in(-1,1):LP.append(np.c_[s*g.uniform(4.5,10.5,45),g.uniform(-7,-4,45),g.uniform(44,59,45)])
    LP=np.concatenate(LP);T4=Toplu(90,m,3);lf=g.random(90);HL=ob(mesh('hl',*kure(1,3),parla_mat('#ffd84a',1.6)),(1.2,-7.4,50.6));HL.visible_shadow=False;al=lambda Y,i,q:np.array([Y[a%len(Y)][int(b*159)] for a,b in zip(i,q)])
    def kare(u,t,G):
        i=np.arange(70);q=(f+t*.30)%1;T1.kare(al(Y1,i,q)+d,.62*(q<ss(-.02,.18,u)*1.02)*np.minimum(1,(1-q)*12)*(1-ss(.5,.6,u))+1e-4);q=(f[:60]+t*.42)%1;T2.kare(al(Y2,i[:60],q)+d[:60],.52*(u>.16)*(1-ss(.5,.6,u))*np.minimum(1,(1-q)*10)+1e-4);T4.kare(LP,.50*np.clip((ss(.18,.52,u)*1.4-lf)*3,0,1)*(1-.5*ss(.6,.9,u))+1e-4);q=np.clip((u-.62-.14*f[:34])/.22,0,1);e=ss_(q,.72,1.)[:,None];T3.kare((al(Y3,i[:34],q)+d[:34]*.8)*(1-e)+(bk+[0,-.5,0])*e,.55*(q>0)*(1+.1*np.sin(t*6+i[:34]))+1e-4);HL.scale=(1.25*ss(.52,.60,u)*(1-ss(.72,.8,u))*(1+.15*math.sin(t*8))+1e-3,)*3
    return kare
def v12():return govde_sahne([(0,(150,-.20,.04,(3,0,22))),(.18,(74,-.12,.04,(0,0,50))),(.40,(66,.05,.04,(-1,0,51))),(.56,(36,.12,.03,(1.2,-2,50))),(.70,(38,.06,.04,(1.4,-2,53))),(.88,(60,-.24,.06,(0,0,80))),(1,(50,-.30,.08,(0,0,83)))],parla={'akciger':[(.14,0),(.36,.7),(.55,0)],'kalp':[(.08,.2),(.2,.7),(.5,.4)],'beyin':[(.80,0),(.90,.9)]},gizle=('mide','bagirsak'),capa={'gecit':(1.2,-7.4,50.6)},nabiz=(1.4,1.8,.3,.6),nefes=(.35,),ek=gecit)
def mesane(G):
    g=np.random.default_rng(5);Y=[_yolk([(s*5.4,2.2,30),(s*3.6,1.4,24),(s*3.2,.6,16),(s*2.2,-1.,10.4),(s*.9,-2.4,8.4)],160) for s in(1,-1)];sm=et('ur','#ffd86a','#e8a830','#fff6d0',.6,.25,ic=.14,lek=.5,tb=.05)
    for y in Y:tek(y,.42,'ure',sm,10)
    A_=Akis(Y,'#ffe26a',110,.5,.35,2.2,7);v,f=kure(1,4);ob(mesh('ms',v*[3.8,3.2,3.4],f,mat('ms','#ffb0a0','#fff0e0',1.,.2,ic=.08,camsi=True,alfa=.18)),(0,-3.,7.6)).visible_shadow=False;I=ob(mesh('id',v,f,mat('id','#ffd23a','#fff8c0',.8,.15,ic=.35)),(0,-3.,7.6))
    def kare(u,t,G):A_.kare(t,1. if u>.60 else 0.,.55,bas=ss(.60,.72,u));k=lerp(.35,.92,ss(.66,1,u));I.scale=(3.5*k,2.9*k,3.1*k);I.location=(0,-3.,7.6-3.1*(1-k)*.6)
    return kare
def v13():
    k='#ff3a34';return govde_sahne([(0,(262,-.20,.03,(0,0,8))),(.16,(180,-.16,.03,(0,0,24))),(.34,(50,.06,.03,(1,-1,49))),(.46,(50,.10,.03,(1,-1,48))),(.64,(62,.34,.02,(2.4,0,32))),(.84,(74,.14,.03,(0,0,22))),(1,(76,-.04,.03,(0,0,20)))],akis=[(a,'kalp',k,0.,.18,80) for a in('bacak','bacak2','kaval','kaval2')]+[('kalp',b,'#ffd84a',.42,.60,60) for b in('bobrek','bobrek2')],parla={'kalp':[(.12,0),(.30,1.1),(.5,.5)],'bobrek':[(.52,0),(.66,1.2),(1,.6)]},gizle=('bagirsak','mide','karaciger','safra'),ten=[(0,1.2,'#6ac8ff'),(1,1.2,'#6ac8ff')],nabiz=(1.1,),ek=mesane,capa={'mes':(1.2,-6.,8.6)})
def v9():
    """basınç odası: kabarcıklar küçülür, saf oksijen girer, azot çıkar"""
    lens(34);fon(renk='#23405e');isik(2.2,1.1);n0=set(S.collection.objects);D=Dalgic(saydam=True,tup_=False,elbise=False);_,p=ic_damar(D,.20);g=np.random.default_rng(3);n=120;i=g.integers(0,len(p),n);B=Toplu(n,kab_mat(.25,.55),3);B.o.parent=D.E;fk=g.random(n);s=g.uniform(.25,.50,n);e=g.normal(0,.12,(n,3));D.E.rotation_euler=(0,math.pi/2,0);D.E.location=(0,0,-1.4)
    cm=mat('cam','#a8dcff','#ffffff',1.1,.05,ic=.05,camsi=True,alfa=.05);cm.node_tree.nodes['CAM'].inputs[4].default_value=.55;R_=5.4;a=np.linspace(0,2*math.pi,80);x=np.linspace(-14,14,30);c_=tek(np.c_[x,0*x,0*x],R_,'cyl',cm,64);c_.visible_shadow=False;mt=mat('mtl','#dfe6f0','#ffffff',.7,.2,ic=.06);mt.node_tree.nodes['P'].inputs['Metallic'].default_value=.6;kr=mat('krm','#ff9a2a','#ffe0b0',.7,.25,ic=.10)
    for q in(-14,-7,7,14):tek(np.c_[0*a+q,R_*np.cos(a),R_*np.sin(a)],.62 if abs(q)>10 else .34,'hlk',mt if abs(q)>10 else kr,12)
    v,f=kure(1,4)
    for q in(-1,1):w=v.copy();w[:,0]=np.where(w[:,0]*q>0,w[:,0],0);ob(mesh('kpk',w*[2.6,R_*.98,R_*.98],f,mt if q<0 else cm),(q*14,0,0))
    yv=np.array([(sx*13,sy*3.,z) for z in(-3.4,-2.9) for sy in(-1,1) for sx in(-1,1)],float);ob(mesh('yt',yv,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat('yt','#f4f6fa','#ffffff',.4,.5,ic=.05),smooth=False));gv=np.c_[g.uniform(-13,13,90),g.uniform(-4.4,-2.8,90)*0+g.uniform(-3.6,3.6,90),g.uniform(-2.5,3.6,90)];OO=molekul(90,OK2,.6);AA=molekul(70,AZ,.6);R=g.uniform(0,6.28,(90,3));fo_=g.random(90);BP=[]
    for i_ in range(3):k=tek(np.c_[0*a,np.cos(a),np.sin(a)],.05,'dl',mat('dl','#8fe0ff','#ffffff',.9,.2,ic=.9,camsi=True,alfa=.3),8);k.visible_shadow=False;BP.append(k)
    yz=np.array([7.4,0,-.2])
    def kare(u,t):
        k=lerp(1.,.16,ss(.42,.90,u));P=p[i]+e;B.kare(P,s*k*(1+.05*np.sin(t*5+fk*30))+1e-4);q=(fo_+t*.35)%1;w=ss_(q,.0,1.)[:,None];P=gv*(1-w)+yz*w;OO.kare(P+.1*np.sin(t*2+R),.26*ss(.50,.62,u)*np.minimum(1,np.minimum(q*8,(1-q)*8))+1e-4,don(R+t));q=(fo_[:70]+t*.40)%1;P=yz+np.c_[.8*q+.6*np.sin(R[:70,0])*q,np.cos(R[:70,1])*2*q-1*q,4.4*q];AA.kare(P,.28*ss(.62,.74,u)*np.minimum(1,np.minimum(q*8,(1-q)*5))+1e-4,don(R[:70]+t))
        for j,h in enumerate(BP):w=(t*.5+j/3)%1;h.location=(3.,0,-.6);r=lerp(5.1,2.2,w);h.scale=(1,r,r);h.hide_render=bool(not(.10<u<.72) or w>.96)
        y=ss(.28,.60,u);kamera(lerp(66,31,y),lerp(-1.02,-.34,y),lerp(.24,.10,y),(lerp(0,4.6,y),0,lerp(0,-.4,y)));anc('oda',(-1,-3.6,4.));anc('kab',(2.,-.6,-1.));anc('oks',(9.6,-1,1.6))
    return kare
def v6():
    """halat boyunca yavaş çıkış, yüzey altında bekleme"""
    lens(34);fon(renk='#0f6496');isik(2.2,1.15);De=Deniz(20,130);D=Dalgic();z=np.linspace(-60,21,80);tek(np.c_[-4.6+.12*np.sin(z*.3),0*z,z],.16,'hlt',et('hlt','#f0d8a0','#b89a60','#fff6e0',.5,.5,ic=.12,lek=3,tb=.2),9);kv,kf=kure(1,4);ob(mesh('smd',kv*[2.6,2.6,2.],kf,et('smd','#ff5a2a','#d83a14','#ffe0c8',.7,.25,ic=.15,lek=.3,tb=.03)),(-4.6,0,21.4));im=mat('isr','#ffffff','#ffffff',.4,.4,ic=.7);kr=mat('ksr','#ff4a2a','#ffffff',.4,.4,ic=.6)
    for i,q in enumerate(np.arange(-50,19,6)):tek(np.array([(-4.6,0,q-.45),(-4.6,0,q+.45)]).repeat(4,0)*1.0+np.linspace(0,.001,8)[:,None],.42,'isr',kr if i%2 else im,12)
    v=np.array([(math.cos(a)*(1-.55*abs(math.sin(a))**8)*0+math.cos(a)*2.6,math.sin(a)*5.4) for a in np.linspace(0,2*math.pi,40,endpoint=False)]);h=np.linspace(0,1,10);X=np.concatenate([np.c_[8+v[:,0]*(.55+.45*q**.5),9+v[:,1]*(.72+.28*q**.5),np.full(40,18.8+2.6*q)] for q in h]);ob(mesh('kyk',X,izgara(10,40,True),et('kyk','#f4f0e8','#d8d0c0','#ffffff',.5,.35,ic=.10,lek=.3,tb=.05)));ob(mesh('kyd',X[:40],[tuple(range(40))],bpy.data.materials['kyk']))
    a=np.linspace(0,1,120);hm=mat('zmn','#ffd84a','#fff8d0',.9,.2,ic=.8);ZM=ob(mesh('zmn',np.zeros((120*8,3)),izgara(120,8),hm));ZM.visible_shadow=False;sl=soluk(30)
    def kare(u,t):
        q=min(1,max(0,(u+.06)/.56));y=ss(0,1,q)*.35+q*.65;z=lerp(-24,7.4,y);dur=ss(.44,.54,u);D.E.location=(0,0,z+.25*math.sin(t*1.4)*dur);D.E.rotation_euler=(.03*math.sin(t),-.04,.16*math.sin(t*.5)-.1);D.yuz(t,.8*(1-.6*dur));De.kare(t,3*t*(1-dur));sl(t,(-1.3,0,z+7.2),1,.35,12);k=ss(.54,.97,u);w=-a*2*math.pi*max(k,.004)+math.pi/2;c=np.array([.0,1.5,z-1.]);P=np.c_[c[0]+8.2*np.cos(w),0*w+c[1],c[2]+10.6*np.sin(w)];upd(ZM,boru([P],.26*ss(.52,.58,u)+1e-4,8)[0]);g_=ss(.40,.62,u);kamera(lerp(62,72,g_),lerp(-.62,-.44,u),lerp(-.05,.0,u),(lerp(-1.4,.0,g_),0,z+lerp(-1.,-.6,g_)));anc('hlt',(-4.6,-.3,z+2.));anc('dur',(3.,-1,z+4.4))
    return kare
def ucak():
    """basit yolcu uçağı: burun -x"""
    n0=set(S.collection.objects);bm=et('bm','#f6f8fc','#dfe6f0','#ffffff',.5,.25,ic=.14,lek=.3,tb=.02);z=np.linspace(0,1,80);r=1.7*np.clip(np.interp(z,[0,.03,.10,.62,1],[0.02,.45,1,1,.16]),0,1);tek(np.c_[-12+26*z,0*z,1.3*ss_(z,.62,1)],r,'gv',bm,36);mv=et('mv','#2a7ae0','#1a4ea8','#c8e4ff',.6,.25,ic=.14,lek=.3,tb=.02)
    def kanat(k,u,w0,w1,ku,m,kal=.16):x=np.linspace(0,1,14);P=np.array(k)[None]+x[:,None]*(np.array(u)-np.array(k));a=np.linspace(0,2*math.pi,24,endpoint=False);w=(w0+(w1-w0)*x)[:,None];V_=np.stack([P[:,:1]+w*np.cos(a)*.5,P[:,1:2]+ku[1]*kal*w*np.sin(a),P[:,2:]+ku[2]*kal*w*np.sin(a)],-1).reshape(-1,3);ob(mesh('kn',V_,izgara(14,24,True),m))
    for s in(1,-1):kanat((0,s*1.,-.5),(5.6,s*14,.9),5.6,1.6,(0,0,.6),bm);kanat((11.6,s*.3,1.4),(13.6,s*4.8,1.8),2.8,1.2,(0,0,.6),bm);tek(np.c_[np.linspace(-.8,2.6,14)+.9,np.full(14,s*5.),np.full(14,-1.35)],np.r_[.62,np.full(12,.80),.4],'mt',mv,20)
    kanat((11.,0,1.6),(14.2,0,6.6),3.6,1.9,(0,.6,0),mv);cm=mat('pc','#20344e','#a8d8ff',.6,.1,ic=.05);kv,kf=kure(1,3)
    for x in np.arange(-8.4,6.4,.9):
        for s in(1,-1):ob(mesh('pc',kv*[.22,.14,.30],kf,cm),(x,s*1.63,.42))
    E=bos();[setattr(q,'parent',E) for q in set(S.collection.objects)-n0 if q!=E and q.parent is None];return E
def v7():
    """uçak yükselirken dalgıcın içindeki kabarcıklar büyür; acil belirtiler"""
    lens(34);fon(renk='#3a86c8');isik(2.4,1.15);E=ucak();g=np.random.default_rng(4);bl=et('blt','#ffffff','#e4eefa','#ffffff',.5,.6,ic=.35,lek=.2,tb=.1);BL=[]
    for i in range(9):
        c_=g.normal(0,1,(9,3))*[2.5,1.3,.55];c_[:,2]=np.abs(c_[:,2]);v,f_=toplar(c_,g.uniform(1.6,2.8,9)*(1-.05*np.abs(c_[:,0])),3);BL.append((ob(mesh('blt',v,f_,bl)),np.array([g.uniform(-26,26),g.uniform(8,30),[16,-15,13,-17,4,-12,19,-6,-20][i]*1.]),g.uniform(.6,1.4)))
    D=Dalgic(saydam=True,tup_=False,elbise=False);_,p=ic_damar(D,.20);n=110;i=g.integers(0,len(p),n);B=Toplu(n,kab_mat(.25,.55),3);B.o.parent=D.E;f=g.random(n);s=g.uniform(.10,.36,n);e=g.normal(0,.12,(n,3));AG=[ob(mesh('ag',*kure(1,3),parla_mat('#ff3a24',2.0))) for _ in range(4)];AY=[(-.3,-2.1,4.2),(-.5,-.4,8.),(-.5,-1.,-5.4),(-.5,1.,-5.4)]
    for q in AG:q.parent=D.E;q.visible_shadow=False
    def kare(u,t):
        k=ss(.40,.52,u);E.location=(lerp(12,-7,ss(-.1,.5,u))-60*k,2,lerp(-6,5,ss(-.1,.5,u))+26*k);E.rotation_euler=(.10*math.sin(t*.9),.22,0)
        for o,p0,h in BL:o.location=Vector((p0+[((t*3*h+p0[0]+30)%60)-30-p0[0],0,-3*t*.4]).tolist())
        D.E.location=(0,0,-34+34*k);D.E.rotation_euler=(0,0,.45+.10*math.sin(t*.6));D.E.scale=(1,)*3;B.kare(p[i]+e,s*k*(1+.08*np.sin(t*5+f*30))+1e-4)
        for j,(q,y) in enumerate(zip(AG,AY)):w=ss(.54+.06*j,.60+.06*j,u);koy(q,y,1.0*w*(1+.2*math.sin(t*8+j))+1e-3)
        kamera(lerp(66,lerp(46,40,u),k),lerp(-.50,-.30,u),lerp(.12,.02,k),(0,0,lerp(1.,-.6,k)));a=E.location;anc('uc',(a[0]-2,a[1]-1.6,a[2]+1.4));anc('om',np.array([-1.2,-2.,4.2]))
    return kare
exec(RUN)
