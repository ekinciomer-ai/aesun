import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read())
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
    def __init__(o,n,m,sub=1):o.b,f=kure(1,sub);o.n=n;o.o=ob(mesh('toplu',np.zeros((n*len(o.b),3)),(f[None]+np.arange(n)[:,None,None]*len(o.b)).reshape(-1,3),m));o.o.visible_shadow=False
    def kare(o,P,s):upd(o.o,(np.asarray(P)[:,None]+o.b[None]*np.broadcast_to(np.asarray(s,float),(o.n,))[:,None,None]).reshape(-1,3))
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
def akim_dalga(t,k,z1=6.):
    """elden yukarı koşan dalgalar (kolda z azalır)"""
    return lambda w,z,ki:k*np.clip(.16+.80*np.sin((z+t*34)*.42+ki*.35)**6,0,1)*(1-ss_(w,.72,.95)*.5)
def v1():
    """el teli tutar, akım kasları kilitler"""
    lens(34);fon();isik(2.2,1.05);E=El();S1=Simsek([(-9,TEL[1]-.9,TEL[2]),(0,TEL[1]-1.6,TEL[2]),(9,TEL[1]-.9,TEL[2])],3,.55,.055);KL=[Simsek([(0,-3.4,3.5),(x,-3.6,-6),(x*1.5,-4.4,-18),(x*1.5,-4.4,-34)],2,.55,.05) for x in(-1.6,1.5)]
    pr=parla_mat('#8fd0ff',2.6);IS=ob(mesh('isk',*kure(1,3),pr),TEL)
    def kare(u,t):
        a=ss(.05,.17,u);k=ss(.17,.24,u);tit=.012*math.sin(t*47)*k;ac=.10*k*max(0,math.sin((u-.5)*22))**3*(u>.5);E.kare(.02+.96*a+tit-ac*.35,k*(.92+.08*math.sin(t*40)),.75*k,akim_dalga(t,k))
        S1.kare(t,1.);[x.kare(t+i*3.1,k,ss(.17,.40,u)) for i,x in enumerate(KL)];f=math.exp(-((u-.19)/.035)**2);IS.location=(0,-4.5,4.6);IS.scale=(4.5*f+1e-3,)*3
        kamera(lerp(56,66,ss(.2,.9,u)),lerp(.34,-.22,u),lerp(.10,.04,u),(.4,-1,lerp(3.2,-6.5,ss(.18,.75,u))));anc('kas',(-1.6,-3.4,-17))
    return kare
def v2():
    """kuru deri zorlar, ıslak deri geçirir"""
    lens(34);fon();isik(1.9,1.);b=Blok(kil=False);b.kur(lambda v:v);x=np.linspace(-.6,30,120);V_=[]
    for i in range(7):a=x*.55+i*2*math.pi/6;r=0 if i==6 else .62;V_.append(np.c_[r*np.cos(a),x,1.12+r*np.sin(a)])
    v,f=tupler(np.array(V_),.37,9);ob(mesh('tel',v,f,et('cu','#e08a4a','#b8602a','#ffe0b0',.6,.22,ic=.10,lek=1.,tb=.1)));tup(np.c_[0*x[:20],np.linspace(9,40,20),0*x[:20]+1.12],1.5,et('kilf','#2b3038','#15181d','#b8c8d8',.4,.35,ic=.03,lek=1.,tb=.1),18)
    F=Film('#a8dcff',.34,nx=240,ny=70);g=np.random.default_rng(4);n=520;T_=Toplu(n,parla_mat('#4fb4ff',1.7),2);f=g.random(n);sx=g.normal(0,1,n);yy=g.uniform(-1.3,-.6,n);r=g.uniform(.16,.34,n);dr=g.random(n);S_=[Simsek([(0,-.9,.2),(s*1.5,-1.,-6),(s*4.5,-1.1,-14),(s*6.5,-1.2,-24)],2,.8,.055) for s in(-1,.15,1)]
    KR=Simsek([(-1.6,-.8,.25),(0,-.9,.1),(1.6,-.8,.25)],3,.35,.05)
    def kare(u,t):
        w=ss(.46,.58,u);F.o.hide_render=bool(w<.02);F.kur(lambda x,y:w*(.34+.10*np.sin(x*1.1+t*2)+.45*np.exp(-(np.abs(x)/2.2)**2))*np.exp(-(np.abs(x)/13)**6));q=(f+t*(.55+.35*w))%1;gec=dr<(.05+.95*w)
        # kuru: yüzeyde yayılır ve söner; ıslak: derine iner
        kz=.1-1.05*np.minimum(1,q*1.6)**.7;kx=sx*3.4*q**.8;ik=q**1.15;dz=.1-25*ik;dx=sx*(1.0+3.2*ik)*np.minimum(1,ik*5)**.5+.5*np.sin(q*9+f*20);X=np.where(gec,dx,kx);Z=np.where(gec,dz,kz);s=r*np.minimum(1,q*9)*np.clip((1-q)*(5 if 1 else 3),0,1)*np.where(gec,1.,.8);T_.kare(np.c_[X,yy-.2,Z],s+1e-4)
        [z.kare(t+i*2.3,w,ss(.48,.70,u)) for i,z in enumerate(S_)];KR.kare(t,1-.4*w)
        kamera(lerp(34,30,ss(0,.42,u))+17*ss(.46,.8,u),lerp(.22,-.18,u),lerp(.16,.12,u),(0,0,lerp(-.8,-6.8,ss(.46,.82,u))));anc('der',(4.2,-.4,-.5))
    return kare
def v3():
    """sinirin kısa sinyali; ardından şebeke akımı"""
    lens(34);fon();isik(1.9,1.);dip(150,9.);g=np.random.default_rng(5);K=170;na=26;z=np.linspace(-22,22,K);YR=[(0,-2.6),(-4.4,-.2),(4.4,-.4),(-2.3,3.),(2.3,3.1),(-6.6,3.4),(6.7,3.3)];vv=[];ff=[];cc=[];bz=[];b=0
    for i,(x,y) in enumerate(YR):
        p=np.c_[0*z+x,0*z+y,z];v,f=tupler([p],2.12,na);vv.append(v);ff.append(f+b);b+=len(v);st=.5+.5*np.sin(v[:,2]*5.2);cc.append(C('#e0605a')*(.52+.62*st[:,None])*g.uniform(.92,1.08))
    V_=np.concatenate(vv);AX=np.repeat(np.array([(x,y) for x,y in YR]),K*na,0);i_=np.repeat(np.arange(7),K*na);bz=gur(V_,.45,.18);m=akim_kat(vet('#ffc0a8',.5,.26,.08,.12,1.6,1.),1.5);o=ob(mesh('lif',V_,np.concatenate(ff),m,col=np.concatenate(cc)));akim_ac(o)
    # sinir: soldan gelir, dallanır, plaklarla oturur
    seg=[];YL=[];kok=_yolk([(-17,-6.5,13),(-11,-6.4,8.5),(-6.5,-6.2,5.)],26);nn=0.
    for a,c_ in zip(kok[:-1],kok[1:]):seg.append((a,c_,nn,.52));nn+=1
    PL=[(0,-4.85,1.2),(-4.6,-2.45,2.4),(4.5,-2.7,-.6)];pm=mesh('plk',*kure(1,3),et('plk','#ffd24a','#f0a028','#fff6c8',.7,.25,ic=.25,lek=.8,tb=.1))
    PO=[]
    for p in PL:
        y=_yolk([kok[-1],(kok[-1]+np.array(p))/2+[0,-.9,.6],p],18);m_=nn
        for a,c_ in zip(y[:-1],y[1:]):seg.append((a,c_,m_,.30));m_+=1
        YL.append(np.r_[kok,y])
        for d in((0,0,0),(.55,.05,.5),(-.5,.05,.55),(.4,.05,-.55),(-.45,.05,-.5)):PO.append(ob(pm,np.array(p)+np.array(d)*1.15,(0,0,0),(.42,.24,.42)))
    SO,ay,G_,_=dallar(seg,et('sinir','#ffd24a','#f0a028','#fff6c8',.7,.25,ic=.22,lek=.6,tb=.1),10,.05);ay(np.ones(len(G_)));P0=[tuple(q_.location) for q_ in PO];pu=ob(mesh('pul',*kure(1.15,3),parla_mat('#fff2a0',3.2)));p2=[ob(mesh('pul2',*kure(.9,3),parla_mat('#fff2a0',3.))) for _ in PL];S_=[Simsek([(x,y-2.6,22),(x,y-2.7,7),(x,y-2.7,-7),(x,y-2.6,-22)],2,.6,.055) for x,y in YR[:3]];AT_=(.10,.27)
    def kare(u,t):
        kas=0.;dal=np.zeros(len(V_));sal=[]
        for a in AT_:
            v_=(u-a)/.085;kas=max(kas,ss(a+.075,a+.115,u)*(1-ss(a+.125,a+.165,u)));sal.append(v_)
            if 0<u-a-.07<.12:d=(u-a-.07)/.10*24;dal=np.maximum(dal,.9*np.exp(-((np.abs(V_[:,2]-1)-d)/2.2)**2)*(1-ss(.08,.12,u-a-.07)))
        ks=ss(.50,.60,u);k=max(.85*kas,ks*(.97+.03*math.sin(t*38)));s=1-.20*k;r=1/math.sqrt(s)*(1+.05*k);W_=V_.copy();W_[:,:2]=AX+(V_[:,:2]-AX)*(r+bz[:,None]*.35)+AX*.10*k;W_[:,2]=V_[:,2]*s;upd(o,W_)
        if ks>0:dal=np.maximum(dal*(1-ks),ks*(.20+.80*np.clip(np.sin(V_[:,2]*.55-t*15+i_*.8),0,1)**3))
        akim_yaz(o,dal);SO.location=(0,-.62*k,0);[setattr(q_,'location',Vector(q0)+Vector((0,-.55*k,0))) for q_,q0 in zip(PO,P0)];x=[q for q in sal if 0<=q<=1];pu.scale=p2[0].scale=p2[1].scale=p2[2].scale=(1e-3,)*3
        if x:
            q=x[0]
            for y,w in zip(YL,p2):w.location=Vector(yol(y,q));w.scale=(.9,)*3
        [w.kare(t+i*2.7,ks) for i,w in enumerate(S_)]
        kamera(lerp(47,42,u),lerp(-.34,.20,u),lerp(.16,.04,u),(-1.2+1.2*ss(.4,.7,u),0,1.2));anc('sinir',(-9.5,-7,7.4))
    return kare
def v8():
    """kalsiyum depodan dökülür; toplanmadan yenisi gelir"""
    lens(34);fon(renk='#4a1030');isik(1.7,1.05);g=np.random.default_rng(6);YR=[(0,-1.2),(-6.3,2.2),(6.3,2.4)];R=2.25;K=240;na=30;z=np.linspace(-20,20,K);vv=[];ff=[];cc=[];b=0
    for x,y in YR:
        v,f=tupler([np.c_[0*z+x,0*z+y,z]],R,na);ph=(v[:,2]/6.2)%1;kar=np.exp(-((ph-.5)/.26)**6);zz=np.exp(-((np.minimum(ph,1-ph))/.045)**2);c=C('#ffb09c')*(1-kar[:,None])+C('#b0323c')*kar[:,None];c=c*(1-.75*zz[:,None]);a=np.tile(np.arange(na),K);c=c*(1-.16*(a%3==0)[:,None]);vv.append(v+np.c_[gur(v,.5,.10),0*v[:,0],0*v[:,0]]);ff.append(f+b);b+=len(v);cc.append(c)
    ob(mesh('mfb',np.concatenate(vv),np.concatenate(ff),vet('#ffd0c0',.5,.28,.10,.10,2.,1.),col=np.concatenate(cc)))
    # sarkoplazmik ağ
    P=[];RR=[];KY=[]
    for x,y in YR:
        for zc in np.arange(-18.6,19,3.1):
            a=np.linspace(0,2*math.pi,40);r=R+.62;w=.32*np.sin(a*4+zc);P.append(np.c_[x+r*np.cos(a),y+r*np.sin(a),zc+w]);RR.append(np.full(40,.40 if int(round((zc+18.6)/3.1))%2==0 else .24))
        for zc in np.arange(-18.6,16,3.1):
            for a0 in np.arange(0,2*math.pi,2*math.pi/11):
                q=np.linspace(0,1,40);a=a0+.30*np.sin(q*math.pi+a0*3)+.12*np.sin(q*7);r=R+.60+.10*np.sin(q*math.pi);p=np.c_[x+r*np.cos(a),y+r*np.sin(a),zc+3.1*q];P.append(p);RR.append(np.full(40,.17));KY+=[(p[j],np.array([math.cos(a[j]),math.sin(a[j]),0])) for j in(3,14,26,36)]
    v,f=tupler(np.array(P),np.array(RR),8);sm=akim_kat(mat('sr','#7f8cff','#e4e8ff',.9,.22,ic=.16,camsi=True,alfa=.55,tane=.2,tolc=2.),1.1);so=ob(mesh('sr',v,f,sm));akim_ac(so);vz=v[:,2]
    KY=[k for k in KY if k[1][1]<.55];i=g.choice(len(KY),640);h0=np.array([KY[j][0] for j in i]);no=np.array([KY[j][1] for j in i]);n=640;ic=g.random(n)<.45;hed=h0+no*np.where(ic,-.55,g.uniform(.6,2.4,n))[:,None]+g.normal(0,.75,(n,3))*[1,.7,1];hed[:,1]=np.minimum(hed[:,1],h0[:,1]-.45);fz=g.random(n);T_=Toplu(n,mat('ca','#ffd838','#fffbe0',.9,.2,ic=.75),2);r=g.uniform(.17,.27,n);e=g.uniform(0,6.28,(n,3));VU=(.08,.50,.62,.74)
    def duz(u):
        c=0.
        for a in VU:c=max(c,ss(a,a+.07,u)*(1-(.94 if a<.4 else .42)*ss(a+.10,a+(.30 if a<.4 else .24),u)))
        return c
    def kare(u,t):
        c=duz(u);w=np.clip(c*1.45-fz*.45,0,1);w=w*w*(3-2*w);P_=h0*(1-w)[:,None]+hed*w[:,None]+.16*w[:,None]*np.sin(t*4+e);P_[:,1]-=.25*(1-w);T_.kare(P_,r*(.25+.85*w));d=0*vz
        for a in VU:q=(u-a+.02)/.09;d=np.maximum(d,np.exp(-((vz-(22-44*q))/3.)**2)*(0<q<1.1))
        akim_yaz(so,.9*d);kamera(lerp(36,29,u),lerp(.30,-.24,u),lerp(.14,.04,u),(0,0,lerp(1,-.5,u)));j=int(np.argmin(np.abs(hed-np.array([2.6,-4.6,2.4])).sum(1)));anc('ca',P_[j])
    return kare
def v4():
    """aktin-miyozin kayması, kilitlenme"""
    lens(34);fon(renk='#5a0f2a');isik(1.7,1.05);g=np.random.default_rng(3);TX=[(-5.4,0.),(0,-.8),(5.4,0.),(-2.7,4.4),(2.7,4.4)];AX=[(-8.1,0.4),(-2.7,-.6),(2.7,-.6),(8.1,.4),(-5.4,4.2),(0,3.8),(5.4,4.2)];LT=9.2;LA=10.5
    mm=et('miy','#d8444e','#a8202e','#ffb8a8',.6,.26,ic=.12,lek=.7,tb=.2);P=[];q=np.linspace(-LT,LT,70)
    for x,y in TX:
        for k in range(3):a=q*.9+k*2.09;P.append(np.c_[x+.26*np.cos(a),y+.26*np.sin(a),q])
    v,f=tupler(np.array(P),np.repeat((.34*np.clip((LT-np.abs(q))/1.2+.35,0,1))[None],len(P),0),8);ob(mesh('miy',v,f,mm))
    # aktin yarımları: çift sarmal boncuk
    am=mat('akt','#ffc85a','#fff4d0',.7,.25,ic=.14,tane=.15,tolc=2.);tm=mat('tro','#7fe0ff','#ffffff',.8,.25,ic=.35);AY=[]
    for s in(1,-1):
        c_=[];tr=[]
        for x,y in AX:
            for j in range(38):
                zz=-j*LA/38
                for k in(0,math.pi):a=j*.52+k;c_.append((x+.30*math.cos(a),y+.30*math.sin(a),s*zz))
                if j%6==3:tr.append((x,y-.55,s*zz))
        v,f=toplar(np.array(c_),.34,2);o=ob(mesh('akt',v,f,am));v,f=toplar(np.array(tr),.20,2);p=ob(mesh('tro',v,f,tm));p.parent=o;zd=[];
        G_=np.linspace(-11.5,11.5,9)
        for x0 in G_:zd+=[_yolk([(x0-1.5,6.5,0),(x0,2.2,.35*math.sin(x0)),(x0+1.2,-2.2,0)],16)]
        for y0 in np.linspace(-2.2,6.5,5):zd+=[_yolk([(-12.5,y0,.2),(0,y0,-.2),(12.5,y0,.2)],16)]
        v,f=tupler(np.array(zd),.40,8);d=ob(mesh('zd',v,f,et('zd','#b48cff','#7a55d0','#f0e6ff',.7,.28,ic=.14,lek=.8,tb=.2)));d.parent=o;AY.append((o,s))
    # kollar
    HK=[]
    for x,y in TX:
        for s in(1,-1):
            for j in range(8):
                for a in(0,1,2,3):
                    an=a*math.pi/2+j*.6+math.pi/4;HK.append((x,y,s,1.3+j*1.0+a*.22,an,g.random()))
    HK=np.array(HK);n=len(HK);K=7;v,f=tupler(np.zeros((n,K,3))+np.linspace(0,1,K)[None,:,None],.12,6);ho=ob(mesh('kol',v,f,mm));TB=Toplu(n,mat('bas','#ff7a72','#ffe0d8',.7,.25,ic=.16,tane=.3,tolc=2.5),2);TB.o.visible_shadow=True;ca=Toplu(70,mat('ca','#ffe14a','#fffbe0',.9,.2,ic=.9),2);cp=np.c_[g.uniform(-9,9,70),g.uniform(-3.6,-1.4,70),g.uniform(-12,12,70)];ce=g.uniform(0,6.28,(70,3))
    AXY=np.array(AX);yk=np.array([AXY[np.argmin(np.hypot(AXY[:,0]-h[0]-1.2*math.cos(h[4]),AXY[:,1]-h[1]-1.2*math.sin(h[4])))] for h in HK]);dy=yk-HK[:,:2];dl=np.linalg.norm(dy,axis=1)[:,None];dy=dy/dl;uz=np.clip(dl[:,0]-.62,1.2,2.3)
    def kare(u,t):
        L_=lerp(16.6,12.4,ss(.12,.52,u))+.07*math.sin(t*34)*ss(.5,.58,u)
        for o,s in AY:o.location=(0,0,s*L_)
        ak=ss(.05,.14,u);ph=(HK[:,5]+t*1.25)%1;tut=(ph<.55)*1.;sw=np.where(ph<.55,ph/.55,1-(ph-.55)/.45);sw=sw*sw*(3-2*sw);acik=np.where(ph<.55,1,1-.45*np.sin((ph-.55)/.45*math.pi))*ak+.45*(1-ak);tepe=HK[:,3]+(1.05-1.7*sw)*ak;r0=np.stack([HK[:,0]+dy[:,0]*.35,HK[:,1]+dy[:,1]*.35,HK[:,2]*(HK[:,3]+.6)],1);r1=np.stack([HK[:,0]+dy[:,0]*uz*acik,HK[:,1]+dy[:,1]*uz*acik,HK[:,2]*tepe],1);w=np.linspace(0,1,K)[None,:,None];upd(ho,tupler(r0[:,None]*(1-w)+r1[:,None]*w+np.array([0,-.12,0])*np.sin(w*math.pi),.12,6)[0]);TB.kare(r1,.36);ca.kare(cp+.35*np.sin(t*2.2+ce)+np.array([0,-5,0])*(1-ss(0,.16,u)),.22*ss(0,.1,u))
        kamera(lerp(52,43,u),lerp(-.30,.22,u),lerp(.12,.03,u),(0,0,0));anc('mi',(0,-1.4,1.0));anc('ak',(2.7,-1.1,L_-9))
    return kare
def v5():
    """yandan ön kol: kapatanlar ve açanlar"""
    lens(34);fon();isik(2.3,1.05);E=El();KL=[Simsek([(0,-3.2,3.5),(0,-3.4,-6),(x,-4.1,-18),(x,-4.1,-34)],2,.5,.05) for x in(-2.,2.)]+[Simsek([(1,2.4,3),(1,2.9,-6),(x,3.9,-18),(x,3.8,-34)],2,.5,.05) for x in(2.,)]
    def kare(u,t):
        k1=ss(.04,.12,u)*(1-ss(.20,.26,u));k2=ss(.26,.33,u)*(1-ss(.42,.48,u));b=ss(.53,.60,u);tit=.012*math.sin(t*45)*b;a=lerp(.30,.74,k1)-.26*k2;a=a*(1-ss(.54,.62,u))+.98*ss(.54,.62,u)+tit;kp=max(k1,b*(.94+.06*math.sin(t*39)));ac=max(k2,b*.9)
        def ak(w,z,ki):d=akim_dalga(t,1.)(w,z,ki);return np.where(ki<4,max(b,0)*d+.16*k1*(1-b),b*d+.16*k2*(1-b))
        E.kare(a,kp,ac,ak);[x.kare(t+i*2.1,b,ss(.53,.68,u)) for i,x in enumerate(KL)]
        kamera(lerp(66,60,u),lerp(-1.25,-1.02,ss(.1,.5,u))+.45*ss(.55,1,u),.05,(0,-.6,lerp(-7.5,-5.5,u)));anc('kap',(-2.4,-3.2,-20));anc('ac',(-1.8,3.6,-17))
    return kare
def v6():
    """kalbin elektrik dalgası; sonra parçalanır"""
    lens(34);fon(renk='#5a0f1c');isik(1.5,1.05);q=np.load(os.path.join(_d,'kalp.npz'));hv=q['v'].astype(float);m=et('kalp','#ffffff','#ffffff','#ffb8a0',.55,.24,ic=.07,tb=.22,to=2.2,coat=1);n=m.node_tree;at=n.nodes.new('ShaderNodeVertexColor');at.layer_name='Col';P=n.nodes['P'];n.links.new(at.outputs[0],P.inputs['Base Color']);n.links.new(at.outputs[0],P.inputs['Emission Color']);akim_kat(m,1.25,('#0c2a90','#2f8cff','#c4e8ff'));o=ob(mesh('kalp',hv,q['f'],m,col=q['c']));akim_ac(o)
    g=np.random.default_rng(4);z=hv[:,2];ust=z.max();d=np.hypot(hv[:,0]+1.8,(z-5.)*1.0)+.25*hv[:,1];d=(d-d.min())/(np.percentile(d,99)-d.min());MZ=np.array([(-1.8,-2.5,1.5),(2.2,-2.6,-1.),(.6,-2.4,-5.),(3.6,0,-4.5),(-2.4,0,-2.),(1.2,2.6,-2)]);DD=[np.linalg.norm(hv-c_,axis=1) for c_ in MZ];AA=[np.arctan2(hv[:,2]-c_[2],hv[:,0]-c_[0]) for c_ in MZ];nn=np.stack([gur(hv+i*17,.55,1.) for i in range(4)],1);kas=1-ss_(z,2.6,4.6);n_=hv/np.linalg.norm(hv,axis=1)[:,None];S_=Simsek([(-13,-4,3.5),(-4,-5.4,.5),(4,-5.6,-2.5),(13,-3.5,-4)],4,.9,.036,K=110)
    def kare(u,t):
        b=ss(.49,.55,u);v=hv.copy();dal=0*z
        for a in(.05,.24,):
            x=(u-a)/.15
            if -.1<x<1.3:dal=np.maximum(dal,np.exp(-((d-x*1.05)/.075)**2)*(1-ss(1.05,1.25,x)));s=ss(.35,.85,x)*(1-ss(.95,1.3,x));v=atis(hv,s,ss(0,.3,x)*(1-ss(.4,.7,x)))
        if b>0:
            y=0*z
            for i,(D_,A_) in enumerate(zip(DD,AA)):y=np.maximum(y,np.clip(np.cos(A_*(1 if i%2 else -1)+D_*2.1-t*(9+i*1.3)+nn[:,i%4]*2.4),0,1)**5*np.exp(-(D_/3.6)**2)*1.25)
            dal=dal*(1-b)+b*y*kas;tt=np.array([math.sin(t*(21+5*i)+i*2) for i in range(4)]);v=v+n_*(b*.17*kas*(nn@tt))[:,None]
        upd(o,v);akim_yaz(o,dal);S_.kare(t,ss(.47,.52,u)*(1-.35*ss(.7,.9,u)));kamera(lerp(33,28,ss(0,.45,u))+3*ss(.5,.6,u),lerp(-.30,.26,u),lerp(.10,.02,u),(.6,0,lerp(.4,-.6,u)));anc('dal',(-1.6,-3.2,1.2))
    return kare
def v9():
    """küçük iz, altta ısınan ve ölen kas"""
    lens(34);fon();isik(2.2,1.);b=Blok(kil=False);b.kur(lambda v:v);isi_ekle(b.p,.95);S_=[Simsek([(0,-1.,.3),(s*.8,-1.2,-7),(s*4,-1.3,-18),(s*9,-1.3,-27),(s*17,-1.2,-31)],2,.7,.06) for s in(-1,1)];g=np.random.default_rng(5);BH=Toplu(90,parla_mat('#ff9a40',2.4),2);bx=g.normal(0,5.5,90);bz=g.uniform(-34,-17,90);bf=g.random(90)
    def iz(v):return np.exp(-((v[:,0]/1.9)**2+(np.maximum(v[:,1]-1.,0)/2.6)**2)**1.6)
    def kare(u,t):
        k=ss(.03,.20,u);sn=ss(.34,.62,u);ol=ss(.40,.85,u)
        def f(v):
            x,z=v[:,0],v[:,2];d=-z;gen=.9+.10*d+5.5*ss_(d,13,20);y=np.exp(-(np.abs(x)/gen)**2.4)*np.exp(-(np.maximum(v[:,1]-6,0)/5)**2);on=ss(0,1,1)*(1-ss_(d,36*k-2,36*k+4));dal=.75+.25*np.sin(d*.7-t*7);return y*on*dal*(.50+.45*ss_(d,14,19))*(1-.80*sn)
        isi_yaz(b.p,f)
        for p in b.p:
            q=(iz(p.v)*np.exp(np.minimum(p.v[:,2],0)/1.2)*k*.92)[:,None];c=p.col*(1-q)+C('#2e1a14')*q
            if p in(b.kas,b.on):
                x,z=p.v[:,0],p.v[:,2];w=(ol*np.exp(-(np.abs(x)/(7.6+.5*np.sin(z*1.3)))**4)*ss_(-z,16.4,17.6)*.86)[:,None];c=c*(1-w)+(c.mean(1,keepdims=True)*.55+C('#8f7f74')*.42)*w
            p.renk(np.clip(c,0,1))
        for i,s in enumerate(S_):s.kare(t+i*3,k*(1-ss(.26,.36,u)),ss(.02,.18,u))
        q=(bf+t*.35)%1;BH.kare(np.c_[bx+.4*np.sin(q*8+bf*9),0*bx-1.3,bz+3*q],.5*np.sin(q*math.pi)*k*(1-ss(.5,.75,u))+1e-4)
        y_=ss(.24,.38,u)*(1-ss(.58,.72,u));kamera(lerp(78,72,u)-26*y_,lerp(-.22,.20,u),lerp(.34,.24,u)+.30*y_,(0,.5*y_,lerp(-13,-15.5,u)+9*y_));anc('iz',(0,1.2,.05));anc('kas',(3.2,-.9,-22))
    return kare
def v11():
    """acı beyne, 'bırak' emri kola; akım kolda sürer"""
    def ek(G):
        p=G.sinyal_yolu('kol')[::-1];A=Akis([p],'#8dffa0',70,.62,.55,2.6,9);b=ob(mesh('rb',*kure(1.7,3),parla_mat('#8dffa0',4.)));kp=np.array(G.at['kol'][2:]);S_=[Simsek(kp+np.array([0,-2.6,0]),3,1.3,.10,K=70),Simsek(kp[3:]+np.array([.6,-3.2,0]),3,1.1,.10,K=60)];AK_=Akis([kp[::-1]+np.array([0,-2.4,0])],MV,150,.62,1.3,2.2,7)
        def f(u,t,g):
            q=min(1,max(0,(u-.42)/.20));A.kare(t,1. if u>.42 else 0.,.8,bas=q,olc=.8);b.location=Vector(p[int(q*159)]);b.scale=(1. if 0<q<1 else 1e-3,)*3;[s.kare(t+i*2,1.) for i,s in enumerate(S_)];AK_.kare(t,1.,.7)
        return f
    return govde_sahne([(0,(92,.16,.03,(22,0,20))),(.08,(92,.16,.03,(22,0,20))),(.34,'beyin'),(.46,'beyin'),(.68,(104,.10,.03,(17,0,34))),(1,(88,.18,.03,(23,0,22)))],yara='el',sinyal=[('el',.02,.32)],parla={'beyin':[(.24,0),(.36,1),(.6,.3)],'omurilik':[(.1,0),(.2,.6),(.6,.4)]},ek=ek)
def v12():
    """titreyen kalp, kansız beyin, kilitli göğüs"""
    def ek(G):
        k=np.array(G.at['kol']);k=k[2:];yl=np.r_[k[::-1]+[0,-3.4,0],[[10,-7,56],[2,-9.5,49],[-8,-8,53]],np.array(_ayna(k))+[0,-3.4,0]];S_=Simsek(yl,4,1.7,.12,K=110);AK_=Akis([yl],MV,170,.7,1.5,2.2,7);g=np.stack([gur(G.hv+i*17,.55,1.) for i in range(4)],1);n_=G.hv/np.linalg.norm(G.hv,axis=1)[:,None];kk_=1-ss_(G.hv[:,2],2.6,4.6)
        def f(u,t,_):
            tt=np.array([math.sin(t*(21+5*i)+i*2) for i in range(4)]);upd(G.O['kalp'][0],G.hv+n_*(.24*kk_*(g@tt))[:,None]);a=max(1-ss(.06,.16,u),ss(.52,.58,u));S_.kare(t,a);AK_.kare(t,a,.6)
        return f
    return govde_sahne([(0,'gogus'),(.08,'kalp'),(.20,'kalp'),(.36,'beyin'),(.47,'beyin'),(.64,'gogus'),(1,'ust')],damar={'atar':[(0,1.),(.2,.62)],'ten_damar':[(0,1.),(.3,.4)]},ten=[(0,1.,'#ffb59a'),(.45,1.2,'#8fa4d8')],parla={'kalp':[(0,.5)],'beyin':[(.24,.25),(.42,-1)],'akciger':[(.5,0),(.66,-.7)]},nefes=(.30,0.,.50,.56),ek=ek)
def v13():
    """hasarlı kas: potasyum kalbe, miyoglobin böbreğe"""
    k='#d59bff';m='#ff7a3a'
    def ek(G):
        g=np.random.default_rng(3);Pk=np.array([BOB[s]+np.array([s*.5-.9+g.normal(0,.75),2.1+g.uniform(0,.4),g.uniform(-3.8,3.8)]) for s in(1,-1) for _ in range(75)]);f_=g.random(150);M=Toplu(150,parla_mat(m,2.),2)
        def f(u,t,_):
            kk=np.clip((ss(.66,.92,u)*1.4-f_)/.3,0,1);M.kare(Pk+.12*np.sin(t*2+f_[:,None]*[20,31,17]),.42*kk+1e-4)
            if .26<u<.60:s,a=vur(1.35*t+.42*math.sin(2.6*t)+.16*math.sin(5.3*t));upd(G.O['kalp'][0],atis(G.hv,s,a))
        return f
    return govde_sahne([(0,'kol'),(.12,'kol'),(.32,'kalp'),(.47,'kalp'),(.68,'bobrek'),(1,'bobrek')],yara='kol',yarak=[(0,1),(.3,0)],akis=[('kol','kalp',k,.02,.26,110),('kol','bobrek',m,.40,.68,90),('kol','bobrek2',m,.40,.68,90)],parla={'kalp':[(.24,0),(.34,.6),(.55,0)],'bobrek':[(.60,0),(.72,.9),(.86,-.8)]},ek=ek)
def v7():
    """sigorta iner, akım kesilir, el açılır"""
    lens(34);fon();isik(2.4,1.);E=El();X0=-46.
    def kutu(ad,b_,yer,m,r=.35):
        import bmesh;bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);[setattr(v,'co',Vector((v.co.x*b_[0],v.co.y*b_[1],v.co.z*b_[2]))) for v in bm.verts];bmesh.ops.bevel(bm,geom=bm.edges[:],offset=r,segments=4,affect='EDGES',profile=.6);me=bpy.data.meshes.new(ad);bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(m);me.set_sharp_from_angle(angle=.7) if hasattr(me,'set_sharp_from_angle') else None;return ob(me,yer)
    pl=et('pla','#e9edf2','#cfd6de','#ffffff',.35,.38,ic=.05,lek=.2,tb=.05,to=1.,coat=.3);gr=et('gri','#39414d','#262c35','#a8c0d8',.4,.4,ic=.03,lek=.3,tb=.05,coat=.2);kr=et('kir','#ff8a1e','#e06a08','#fff0c8',.5,.3,ic=.14,lek=.3,tb=.05);kutu('pano',(25,3,34),(X0,3.6,4),gr,.8)
    for i,dx in enumerate((-7.2,0,7.2)):
        kutu('sg',(6.6,4.2,20),(X0+dx,1.2,4),pl,.45);kutu('yv',(4.2,.7,7.4),(X0+dx,-1.0,4),gr,.25)
        if i!=1:q=kutu('kl',(3.2,4.6,2.2),(X0+dx,-2.2,6.0),gr,.4);q.rotation_euler=(-.42,0,0)
    kol=kutu('kolu',(3.4,5.6,2.4),(X0,-2.4,4),kr,.5);lm=mat('led','#5cff8a','#ffffff',.6,.3,ic=1.8);l2=mat('led2','#ff4a3a','#ffffff',.6,.3,ic=1.8);v,f=kure(.75,3);L1=ob(mesh('l1',v*[1,.5,1],f,lm),(X0,-1.2,11.6));L2=ob(mesh('l2',v*[1,.5,1],f,l2),(X0,-1.2,11.6))
    kb=_yolk([(X0,.6,-6),(X0,-1.,-13),(X0+9,-2.2,-13),(-33,-2.3,2),(-29,TEL[1],TEL[2]),(-24,TEL[1],TEL[2])],120);tup(kb,1.0,et('kilf','#2b3038','#15181d','#b8c8d8',.4,.35,ic=.03,lek=1.,tb=.1),16);AK_=Akis([np.r_[kb,_yolk([kb[-1],(8,TEL[1],TEL[2])],40)]],MV,170,.62,1.25,2.6,3);S1=Simsek([(-9,TEL[1]-.9,TEL[2]),(0,TEL[1]-1.6,TEL[2]),(9,TEL[1]-.9,TEL[2])],3,.55,.055)
    def kare(u,t):
        s=ss(.31,.35,u);kol.rotation_euler=(lerp(-.50,.50,s),0,0);kol.location=(X0,-2.4,lerp(5.4,2.6,s));k=1-ss(.33,.37,u);L1.hide_render=bool(k<.5);L2.hide_render=bool(k>=.5);AK_.kare(t,k,.30,olc=max(k,.01));S1.kare(t,k);a=.98-.94*ss(.56,.80,u);E.kare(a+.012*math.sin(t*45)*k,k+.15*(1-k),.8*k,akim_dalga(t,k))
        w=ss(.385,.50,u);h=np.array([X0+1,0,2.5])*(1-w)+np.array([.8,-1,-2.5])*w;kamera(lerp(lerp(66,58,ss(0,.3,u)),66,w)+22*math.sin(w*math.pi),lerp(.42,.10,ss(0,.4,u))-.28*ss(.5,1,u),lerp(.12,.05,u),h);anc('sig',(X0,-5,5.4 if s<.5 else 2.6))
    return kare
exec(RUN)
