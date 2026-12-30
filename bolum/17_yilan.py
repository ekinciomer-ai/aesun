import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
ZH='#b6e02a'   # zehir rengi
def zehir_mat(ad='zhr',ic=.45):return mat(ad,ZH,'#f8ffd0',.9,.12,ic=ic)
def ymesh(r=1.,renk='#7fd0ff',ic=.22):
    """Y biçimli antikor: kollar +z'ye açılır, sap -z'de, orta nokta 0"""
    m=mat('ab'+renk,renk,'#ffffff',.85,.22,ic=ic)
    kv,kf=kure(1,2);T3=[(0,0,-1.25,.31),(.85,0,1.,.33),(-.85,0,1.,.33),(0,0,0,.33)];tv=np.concatenate([kv*q[3]+np.array(q[:3]) for q in T3]);tf=np.concatenate([kf+i*len(kv) for i in range(4)])
    # borular r ile ölçekli merkez hattı kullanır
    V_=[];F_=[];b=0
    for a,c,q in(((0,0,-1.25),(0,0,0),.22),((0,0,-.05),(.85,0,1.),.20),((0,0,-.05),(-.85,0,1.),.20)):v,f=tupler([_yolk([a,c],12)],1.28*q*(1+.05*np.sin(np.linspace(0,1,12)*12))[None],10);V_.append(v);F_+=[tuple(x) for x in f+b];b+=len(v)
    V_.append(tv);F_+=[tuple(x) for x in tf+b];return mesh('ab',np.concatenate(V_)*r,F_,m)
def dis(boy=1.,m=None,alfa=1.):
    """engerek dişi: uç (0,0,0), kök yukarıda; döner (nesne, yol)"""
    p=_yolk([(5.2,0,15.),(4.3,0,10.5),(2.5,0,5.6),(.8,0,2.),(0,0,0)],120);q=np.linspace(0,1,120);R=1.45*np.clip(1-q,0,1)**.62*(1+.0*q)+.02
    m=m or et('dis','#fff4dc','#e8cfa0','#ffffff',.6,.16,ic=.10,lek=.3,tb=.06,to=.6,coat=1.);return tek(p*boy,R*boy,'dis',m,28),p*boy
def yilan_bas():
    """ağzı açık engerek başı; dişler ayrı"""
    def fn(P):
        Q=P*np.array([1,.80,1],np.float32);U=_kap(Q,(-5.6,0,10.4),(9,0,17),2.5,5.4);U=_sm(U,_kap(Q,(-6.2,0,9.4),(-2,0,11),1.9,2.4),1.2);U=_sm(U,_el(P,(-1.4,-3.6,14.6),(3.,1.3,.9)),.9);A_=_kap(Q,(12.5,0,13),(5.6,0,2.3),3.0,1.5);D=_sm(U,A_,1.6);return _sm(D,_kap(P,(10,0,16),(30,5,36),5.2,5.6),3.5)
    v,f=_ag(fn,((-12,34),(-9,12),(-1,42)),.30);n=np.zeros_like(v);o0=mesh('t',v,f);nn=np.zeros(len(v)*3,np.float32);o0.vertices.foreach_get('normal',nn);n=nn.reshape(-1,3);n=n*np.sign((n*(v-np.array([1.,0,12.])))[v[:,0]<6].sum())
    ag=np.array([4.2,0,8.4]);d=ag-v;d/=np.linalg.norm(d,axis=1)[:,None];ic=ss_((n*d).sum(1),.15,.55)*ss_(np.linalg.norm(v-ag,axis=1),12.5,9.)*ss_(v[:,0],12.5,9.5)
    g=np.random.default_rng(4);s=v[g.choice(len(v),3400,False)];dd,_=cKDTree(s).query(v,k=2);e=np.clip((dd[:,1]-dd[:,0])/.30,0,1);pul=(.22*np.sqrt(e)-.22)*(1-ic);v=v+n*pul[:,None]
    bant=ss_(np.sin(v[:,0]*.55+v[:,2]*.35+1.2*np.sin(v[:,1]*.5)),.15,.5)*ss_(n[:,2],-.35,.25);goz=np.exp(-((v[:,2]-13.4-.35*(v[:,0]+2))/1.0)**2)*(v[:,0]>-3)*(v[:,0]<13)
    c=C('#b89a58')*(1-bant[:,None])+C('#4a3418')*bant[:,None];c=c*(1-.75*goz[:,None])+C('#24180c')*.75*goz[:,None];c=c*(.45+.55*e[:,None]);c=c*(1-ic[:,None])+C('#e88a88')*ic[:,None];O=[ob(mesh('bas',v,f,vet('#fff0c0',.35,.35,.06,.15,2.,.6),col=c))]
    kv,kf=kure(1,4);gm=mat('goz','#f0b020','#fff0a0',.5,.08,ic=.35);gm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1
    for s_ in(-1,1):O.append(ob(mesh('goz',kv*1.05,kf,gm),(-1.6,s_*4.05,13.6)));O.append(ob(mesh('bbk',kv*[.22,.2,.82],kf,mat('bbk','#050505','#101010',.1,.1)),(-1.75,s_*5.02,13.6)))
    return O
def v1():
    """engerek ısırır; zehir dişlerin ucundan alt deriye yayılır, morluk büyür"""
    lens(34);fon();isik(2.2,1.05);b=Blok(kil=False);E=bpy.data.objects.new('yl',None);S.collection.objects.link(E);B=yilan_bas();DS=[]
    for y in(-1.0,3.6):o,p=dis(.92);o.location=(-5.2,y,-4.6);DS.append(o)
    kl=et('klf','#f0a09a','#d8706e','#ffe0dc',.5,.25,ic=.06,lek=.6,tb=.2);kv,kf=kure(1,4)
    for y in(-1.0,3.6):DS.append(ob(mesh('klf',kv*[2.1,1.7,2.5],kf,kl),(-.7,y,8.6)))
    for o in B+DS:o.parent=E
    g=np.random.default_rng(3);n=420;d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];r=g.random(n)**.55;uc=np.array([-5.2,-1.,-4.6]);K_=np.c_[d[:,0]*r*8.5,-.15-.75*np.abs(d[:,1])*r,d[:,2]*r*3.6-.6];s=g.uniform(.10,.24,n)*(1.15-.5*r);T_=Toplu(n,zehir_mat(),2);f=g.random(n);par=ob(mesh('pr',*kure(1.6,3),parla_mat(ZH,2.2)));P3=(b.on,b.kol,b.ep);mor=C('#5a0a1c')
    def kare(u,t):
        v=ss(.02,.17,u);h=9.5*(1-v)+.12*math.sin(t*9)*v*(1-ss(.2,.4,u));E.location=(1.6*(1-v),0,h);E.rotation_euler=(0,-.16*(1-v),0);ba=.55*ss(.09,.19,u);F_=[ezme(float(ba),R=1.,der=1.5,lam=3.,yan=.4)];b.kur(lambda w:F_[0](w+[4.2,0,0])-[4.2,0,0])
        q=np.clip((u-.20)*2.1-r*.55-f*.12,0,1);q=1-(1-q)**2;T_.kare(uc+K_*q[:,None]+.05*np.sin(t*1.6+K_*5),s*np.minimum(1,q*6)+1e-4);par.location=Vector(uc+[0,-.3,-.2]);par.scale=((.5+.12*math.sin(t*8))*ss(.18,.26,u)*(1-ss(.8,1,u)*.5)+1e-3,)*3
        G_=lerp(.1,10.,ss(.26,1,u))
        for p in P3:rr=np.hypot(p.v[:,0]-uc[0],(p.v[:,2]-uc[2])*1.7)+1.2*np.sin(p.v[:,0]*1.7+p.v[:,2]*2.1);k=(.66*(1-ss_(rr,G_-2.6,G_+.4))*ss(.26,.36,u))[:,None];p.renk(p.col*(1-k)+mor*k)
        z=ss(.20,.58,u);kamera(lerp(62,27,z),lerp(-.42,.12,u),lerp(.22,.05,z),(lerp(2.4,-3.4,z),0,lerp(6.2,-2.6,z)));anc('zehir',uc+[1.5,-1.,-1.4])
    return kare
def v2():
    """içi kanallı diş: zehir ucundan akar; dört dişten biri kuru"""
    lens(34);fon();isik(1.9,1.05);cm=mat('dsc','#ffe9c4','#ffffff',.95,.10,ic=.10,camsi=True,alfa=.26);kl=et('klf','#f0a09a','#d8706e','#ffe0dc',.5,.25,ic=.06,lek=.6,tb=.2);YR=[(0,0),(12.5,0),(0,-25.),(12.5,-25.)];g=np.random.default_rng(5);n=46;D=[];kv,kf=kure(1,4)
    for i,(x,z) in enumerate(YR):
        o,p=dis(1.45,cm);o.location=(x-3,0,z-8);o.visible_shadow=False;q=np.linspace(0,1,100);k=p[4:104]+[0,-.05,0];son=k[-1];R_=.50*np.clip((1-q)/.04,.35,1)
        kn=tek(k+[x-3,0,z-8],R_,'knl',mat('knl%d'%(i==3),'#e8f59a' if i<3 else '#6a5a4a','#ffffff',.8,.15,ic=.14,camsi=True,alfa=.35),18);kn.visible_shadow=False
        kz=np.linspace(0,1,70);kp=_yolk([(p[14][0],.0,p[14][2]),tuple(p[0]),(p[0][0]+2.2,0,p[0][2]+7.5)],70)+[x-3,.3,z-8];tek(kp,np.interp(kz,[0,.05,.16,.5,.8,.95,1],[1.9,2.5,2.95,3.05,2.5,1.3,.05]),'klf',kl,30);T_=Toplu(n,zehir_mat('zh2',.6),2) if i<3 else None;DM=Toplu(7,zehir_mat('zh3',.5),3) if i<3 else None;D.append((T_,DM,k+[x-3,0,z-8],g.random(n),g.normal(0,1,(n,3))*.13,g.uniform(.20,.34,n)))
    def kare(u,t):
        for i,(T_,DM,k,f,e,s) in enumerate(D):
            if T_ is None:continue
            q=(f+t*.32)%1;b=min(1,u*N/30*.75+.35);T_.kare(np.array([yol(k,x) for x in q])+e,s*np.clip((b-q)*20,0,1)+1e-4);w=((np.arange(7)/7+t*.42+i*.05)%1);uc=k[-1]+np.array([-.25,-.3,-.35]);P=np.c_[uc[0]-.4*w,0*w+uc[1],uc[2]-np.maximum(0,w-.35)**2*26];DM.kare(P,.62*np.minimum(1,w/.35)**.6*(1-ss_(w,.85,1.))*(b>.98)+1e-4)
        z=ss(.42,.66,u);kamera(lerp(lerp(44,37,ss(0,.4,u)),92,z),lerp(-.40,.16,u),lerp(.06,.0,u),(lerp(.6,6.6,z),0,lerp(-.4,-11.2,z)));k=D[0][2];anc('knl',k[62]);anc('kuru',(12.5,-1,-28.))
    return kare
def damar_(nx=170,na=96,x0=-21.,x1=21.,R=5.2,m=None):
    x=np.linspace(x0,x1,nx);a=np.linspace(0,2*math.pi,na,endpoint=False);X,A_=np.meshgrid(x,a,indexing='ij');nz=gur(np.c_[X.ravel(),(R*np.cos(A_)).ravel(),(R*np.sin(A_)).ravel()],.45,.28).reshape(X.shape);m=m or mat('duv','#ee4a50','#ffc4b4',.9,.22,ic=.10,camsi=True,alfa=.17,tane=.35,tolc=1.1);o=ob(mesh('duv',np.c_[X.ravel(),(R*np.cos(A_)).ravel(),(R*np.sin(A_)).ravel()],izgara(nx,na,True),m));o.visible_shadow=False;return o,X,A_,nz
def alylar(n,g,r=1.2,R=3.4):al=al_mesh(r);return [(ob(al),g.random(),g.random()**.5*R,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(n)]
def ag_kur(R,nx=11,na=12,x0=-20.,x1=20.):
    """damarı saran kolajen ağı: baklava düğümleri arası parçalar (x,açı)"""
    ad=2*math.pi/na;xs=np.linspace(x0,x1,nx*2+1);E_=[]
    for i in range(len(xs)-1):
        for j in range(na):a=(j+(i%2)*.5)*ad;E_+=[(xs[i],a,xs[i+1],a+.5*ad),(xs[i],a,xs[i+1],a-.5*ad)]
    return np.array(E_)
def v8():
    """kılcal duvarı saran kolajen ağı; enzimler keser"""
    lens(34);fon();isik(1.7,1.05);dip(200,9.);g=np.random.default_rng(4);R=5.2;o,X,A_,nz=damar_(R=R);AL=alylar(46,g);E_=ag_kur(R+.35);n=len(E_);K=9;w=np.linspace(0,1,K)
    ort=(E_[:,1]+E_[:,3])/2;on=np.cos(ort+math.pi/2)*0+(-np.cos(ort))   # kameraya bakan (y<0)
    mx=(E_[:,0]+E_[:,2])/2;kay=g.random(n);kes=np.where((on>-.25)&(np.abs(mx)<15)&(kay<.80),.40+.50*g.random(n),9.);rr=g.uniform(.13,.22,n);fz=g.uniform(0,6.28,n)
    def yer(x,a,r):return np.stack([x,r*np.cos(a),r*np.sin(a)],-1)
    v,f=tupler(np.zeros((2*n,K,3))+w[None,:,None],.2,7);fb=ob(mesh('kolj',v,f,mat('kolj','#ffd9a0','#ffffff',.8,.3,ic=.20)))
    adn=np.flatnonzero((kes<2)&(on>.35)&(np.abs(mx)<8));adn=adn[np.argsort(kes[adn])];NE=9;GR=[adn[i::NE] for i in range(NE)];EM=[ob(protein('enz',ZH,1.0,i%3+1,.30)) for i in range(NE)];BS=g.uniform([-15,-15,-15],[15,-9,15],(NE,3));PF=[ob(mesh('pf',*kure(1.1,2),parla_mat('#fff0a0',3.))) for _ in range(NE)]
    def kare(u,t):
        h=R+.35+.10*math.sin(t*5);c=np.clip((u-kes)*N/30*1.6,0,1);P=[]
        for yn in(0,1):
            s=w[None]*.5*(1-.62*c[:,None]*(2-c[:,None]));k=s if yn==0 else 1-s;x=E_[:,:1]+(E_[:,2:3]-E_[:,:1])*k;a=E_[:,1:2]+(E_[:,3:4]-E_[:,1:2])*k;kv=c[:,None]*w[None]**2;P.append(yer(x+.5*kv*np.sin(fz)[:,None],a+.10*kv*np.cos(fz*3)[:,None],h+1.3*kv+.05*np.sin(t*2+fz)[:,None]*c[:,None]))
        upd(fb,tupler(np.concatenate(P),np.tile(rr,2)[:,None]*(1-.55*np.tile(c,2)[:,None]*w[None]),7)[0])
        gz=ss(.45,1,u);r=R+nz+.10*np.sin(t*5)+gz*.45*np.exp(-(X/9)**2)*(1+.3*np.sin(X*1.1+A_*3));upd(o,np.stack([X,r*np.cos(A_),r*np.sin(A_)],-1).reshape(-1,3))
        for q,f_,r_,b_,e in AL:x=lerp(-22,22,(f_+t*.10)%1);q.location=(x,r_*math.cos(b_),r_*math.sin(b_));q.rotation_euler=e+t*1.1
        for i,(m_,G_,b0) in enumerate(zip(EM,GR,BS)):
            hd=[yer(np.array(mx[j]),np.array(ort[j]),R+1.35) for j in G_];z=[.18]+[kes[j] for j in G_];p=np.array(b0,float)
            for j,h_ in enumerate(hd):k=ss(z[j]+(.0 if j else .02),z[j+1]-.01,u);p=p*(1-k)+h_*k+np.array([0,-1.6*math.sin(k*math.pi),0])*(j>0)
            m_.location=Vector(p+.12*np.sin(t*3+i));m_.rotation_euler=(t*.8+i,t*.5,i);y=max([math.exp(-max(0,(u-kes[j])*N/30)*5)*(u>=kes[j]) for j in G_] or [0]);PF[i].location=m_.location;PF[i].scale=(y+1e-3,)*3
        kamera(lerp(36,28,u),lerp(-.42,.22,u),lerp(.12,.02,u),(0,0,0));anc('ag',yer(np.array(-1.8),np.array(math.pi+.35),R+.4)*[1,1,-1]);anc('enz',EM[0].location)
    return kare
def v3():
    """zayıf duvar balonlaşır, yırtılır, alyuvarlar dışarı kaçar"""
    lens(34);fon();isik(1.7,1.05);dip(230,9.);g=np.random.default_rng(6);R=4.6;o,X,A_,nz=damar_(200,130,R=R,m=mat('duv','#ee4a50','#ffd0c0',1.,.22,ic=.10,camsi=True,alfa=.34,tane=.35,tolc=1.1));YR=[(-.6,math.pi-.95,.42,1.05),(3.2,math.pi+.95,.58,.8),(-6.2,math.pi+.60,.70,.62)];AL=alylar(58,g,1.15,3.);Y=(np.angle(np.exp(1j*(A_-math.pi))))
    import bmesh;bm=bmesh.new();bm.from_mesh(o.data);bm.verts.ensure_lookup_table();sil=[]
    for x,a,_,_ in YR:i=int(np.argmin((X.ravel()-x)**2+((A_.ravel()-a)*R)**2));sil+=[q for q in bm.verts[i].link_faces]
    bmesh.ops.delete(bm,geom=list(set(sil)),context='FACES_ONLY');bm.to_mesh(o.data);bm.free();al=al_mesh(1.1);n=80;KC=[(ob(al),i%3 if i%5 else 0,g.random(),g.normal(0,1,3),g.uniform(0,6.28,3)) for i in range(n)]
    def yer(x,a,r):return np.array([x,r*math.cos(a),r*math.sin(a)])
    def kare(u,t):
        x,a,r=X.copy(),A_.copy(),R+nz+.12*np.sin(t*6)
        for x0,a0,ts,b in YR:
            sis=ss(.10,ts,u)*(1-.35*ss(ts,ts+.10,u))*(1+.10*math.sin(t*6));dx,da=X-x0,(A_-a0)*R;d=np.hypot(dx,da)+1e-6;r=r+2.9*b*sis*np.exp(-(d/2.9)**2.2);h=1.55*b*ss(ts,ts+.10,u)*(1+.12*np.sin(5*np.arctan2(da,dx))+.08*np.sin(9*np.arctan2(da,dx)+1));k=(np.sqrt(d*d+h*h)/d-1)*np.exp(-d/3.4);x=x+dx*k;a=a+da*k/R
        upd(o,np.stack([x,r*np.cos(a),r*np.sin(a)],-1).reshape(-1,3))
        for q,f_,r_,b_,e in AL:xx=lerp(-22,22,(f_+t*.13)%1);q.location=(xx,r_*math.cos(b_),r_*math.sin(b_));q.rotation_euler=e+t*1.3
        for q,i,f_,e,r_ in KC:
            x0,a0,ts,b=YR[i];w=(u-ts-.03-.42*f_)*N/30
            if w<=0:q.scale=(1e-3,)*3;continue
            c=1-math.exp(-w*1.1);p=yer(x0-1.2*(1-min(1,w*3)),a0,R-1.4+min(1,w*3)*3.4)+np.array([e[0]*3.2,-2.2-abs(e[1])*2.2,e[2]*2.6-1.5*w*.4])*c;q.location=Vector(p);q.rotation_euler=r_+w*1.7*np.array([1,.6,.3]);q.scale=(min(1,w*4),)*3
        kamera(lerp(31,36,ss(.35,.9,u)),lerp(-.34,.26,u),lerp(.02,.12,u),(-.4,0,0));anc('bal',yer(YR[0][0],YR[0][1],R+2.4));anc('kan',yer(YR[0][0]+1.,YR[0][1],R+3.6)-[0,0,2.4])
    return kare
def pihti(g,al,tr,fm,s=1.):
    """küçük pıhtı: iplik yumağı + alyuvar + trombosit; boş nesneye bağlı"""
    E=bpy.data.objects.new('ph',None);S.collection.objects.link(E);K=26;P=[]
    for _ in range(34):p=np.cumsum(g.normal(0,1,(6,3)),0)*.62;p=p-p.mean(0);n=np.linalg.norm(p,axis=1)[:,None];p=p/np.maximum(1,n/1.9);P.append(CubicSpline(np.arange(6),p)(np.linspace(0,5,K)))
    v,f=tupler(np.array(P),.075,6);o=ob(mesh('ip',v,f,fm));o.parent=E
    for i in range(10):d=g.normal(size=3);d=d/np.linalg.norm(d)*g.uniform(.6,1.5);o=ob(al,d,g.uniform(0,6.28,3));o.parent=E
    for i in range(3):d=g.normal(size=3);d=d/np.linalg.norm(d)*g.uniform(1.,1.8);o=ob(tr[i%4],d,g.uniform(0,6.28,3));o.parent=E
    return E
def v4():
    """zehir proteinleri akan kanda boş yere küçük pıhtılar başlatır"""
    lens(34);fon();isik(1.6,1.05);dip(200,12.);g=np.random.default_rng(8);R=8.4;o,X,A_,nz=damar_(R=R,x0=-26,x1=26);al=al_mesh(1.15);AL=[(ob(al),g.random(),g.random()**.5*7.,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(92)];TM=trombosit(.55);fm=mat('fib','#ffe7a8','#ffffff',.8,.3,ic=.30);NP=9;PH=[pihti(g,al_mesh(.80),TM,fm) for _ in range(NP)];PM=[protein('zp',ZH,.72,i+1,.35) for i in range(3)];ZP=[ob(PM[i%3]) for i in range(NP+16)];YE=np.array([(-1.4,-3.6,.6),(3.6,-3.,6.2),(-5.,-2.4,-6.4),(4.6,-2.2,-3.8),(-7.2,-3.,3.8),(.2,-1.,-7.),(8.6,-2.,1.6),(-10.5,-2.,-1.8),(-1.6,1.,6.9)]);Z0=.16+.06*np.arange(NP);PF=[ob(mesh('pf',*kure(1.9,3),parla_mat('#fff0a0',3.))) for _ in range(NP)];ZF=g.random(16);ZR=g.uniform([-6,-6],[2,6],(16,2));TR=[(ob(TM[i%4]),g.random(),g.uniform([-6,-6],[4,6],2)) for i in range(16)]
    def kare(u,t):
        r=R+nz+.12*np.sin(t*5);upd(o,np.stack([X,r*np.cos(A_),r*np.sin(A_)],-1).reshape(-1,3))
        for q,f_,r_,b_,e in AL:x=lerp(-27,27,(f_+t*.075)%1);p=np.array([x,r_*math.cos(b_),r_*math.sin(b_)]);q.location=Vector(p);q.rotation_euler=e+t*.9;y=min(np.linalg.norm((p-(YE[i]+[1.6*(u-.5)*3,0,0]))) for i in range(NP));q.scale=(max(.001,min(1,(y-1.2*ss(.1,.6,u))/1.4)),)*3
        for i in range(NP):
            p=YE[i]+np.array([1.6*(u-.5)*3,.2*math.sin(t+i),.25*math.sin(t*1.3+i*2)]);k=ss(Z0[i],Z0[i]+.22,u);PH[i].location=Vector(p);PH[i].rotation_euler=(t*.3+i,t*.24,i);PH[i].scale=((1.05+.25*math.sin(i*5))*k+1e-3,)*3;w=ss(Z0[i]-.16,Z0[i],u);b0=p+np.array([-9,-5,4*math.sin(i*2.)]);s=ss(Z0[i]+.02,Z0[i]+.18,u);q=b0*(1-w)+p*w+np.array([3.,-1.4,2.2*math.cos(i)])*s;ZP[i].location=Vector(q);ZP[i].rotation_euler=(t+i,t*.7,0);y=max(0,(u-Z0[i])*N/30);PF[i].location=Vector(p);PF[i].scale=(math.exp(-y*2.6)*(u>=Z0[i])+1e-3,)*3
        for i in range(16):ZP[NP+i].location=(lerp(-20,20,(ZF[i]+t*.09)%1),ZR[i,0],ZR[i,1]);ZP[NP+i].rotation_euler=(t+i,i,t*.6)
        for q,f_,e in TR:q.location=(lerp(-20,20,(f_+t*.08)%1),e[0],e[1]);q.rotation_euler=(t,f_*9,t*.5)
        kamera(lerp(23,34,ss(.1,.95,u)),lerp(-.30,.26,u),lerp(.10,.0,u),(lerp(-1.,0,u),0,lerp(.6,0,u)));anc('zeh',ZP[0].location);anc('pih',PH[0].location)
    return kare
def v9():
    """fibrinojen çubukları ipliğe dizilir; zehir hepsini tüketir, ortam boşalır"""
    lens(34);fon(renk='#6a1230');isik(1.6,1.05);g=np.random.default_rng(9);v,f=kure(1,4);L_=1.45;V_=[];F_=[];b=0
    for x,r in((0,.40),(-L_,.50),(L_,.50)):V_.append(v*(1+gur(v+x*3,1.6,.22))[:,None]*r+[x,0,0]);F_.append(f+b);b+=len(v)
    me=mesh('fgt',np.concatenate(V_),np.concatenate(F_),mat('fgt','#ffc23e','#ffffff',.7,.3,ic=.20,tane=.35,tolc=2.5));q=np.linspace(-L_,L_,60);tv,tf=tupler(np.stack([np.c_[q,.13*np.sin(q*7+a),.13*np.cos(q*7+a)] for a in(0,2.09,4.19)]),.075,6);mk=mesh('fgk',tv,tf,mat('fgk','#ffe59a','#ffffff',.7,.3,ic=.2));MO=[]
    for r in range(6):
        for i in range(9):MO.append(((i-4)*2*L_*1.12+(r%2)*1.5,-.6*(r%2)+.4*math.sin(i*.9+r),(r-2.5)*3.7+.55*math.sin(i*.8+r*2)))
    MO=np.array(MO);n=len(MO);yr=np.array(sec(n,((-12,12),(-4,4),(-15,15)),2.6));from scipy.optimize import linear_sum_assignment
    while len(yr)<n:yr=np.r_[yr,g.uniform([-12,-4,-15],[12,4,15],(1,3))]
    _,es=linear_sum_assignment(np.linalg.norm(yr[:,None]-MO[None],axis=2));MO=MO[es];sr=np.clip(np.abs(MO[:,0])/14*.6+g.random(n)*.4,0,1);OB=[(ob(me),ob(mk),g.uniform(-1.2,1.2,3)) for _ in range(n)];NZ=11;PM=[protein('zp',ZH,1.15,i+1,.34) for i in range(3)];ZP=[ob(PM[i%3]) for i in range(NZ)];sah=np.arange(n)%NZ;gi=.50+.36*np.argsort(np.argsort(g.random(n)))/n;ZB=np.array([(-15*(-1)**i,-2.6,15*math.sin(i*2.4)) for i in range(NZ)]);nk=n*5;KR=Toplu(nk,mat('kr','#ffdf90','#ffffff',.8,.3,ic=.25),2);kd=g.normal(0,1,(nk,3))
    def kare(u,t):
        KP=np.zeros((nk,3));KS=np.zeros(nk)+1e-4
        for i,(a,b_,e) in enumerate(OB):
            q=ss(.03+.16*sr[i],.17+.18*sr[i],u);p=(yr[i]+.4*np.sin(t*.8+e*5))*(1-q)+MO[i]*q;s=ss(gi[i]-.02,gi[i]+.05,u);r=(e+.3*np.sin(t*.9+e*7))*(1-q)+e*1.4*s;p=p+.10*np.sin(t*1.4+MO[i]*.4)
            for o in(a,b_):o.location=Vector(p);o.rotation_euler=r;o.scale=((1-s)+1e-3,)*3
            w=max(0,(u-gi[i])*N/30);j=slice(i*5,i*5+5);KP[j]=p+kd[j]*(.8+1.5*(1-math.exp(-w*1.6)));KS[j]=.24*(w>0)*math.exp(-w*1.5)+1e-4
        KR.kare(KP,KS)
        for h,o in enumerate(ZP):
            j=np.flatnonzero(sah==h);j=j[np.argsort(gi[j])];p=ZB[h].copy();z0=.36
            for k in j:w=ss(z0,gi[k],u);p=p*(1-w)+(MO[k]+[0,-1.1,0])*w;z0=gi[k]
            o.location=Vector(p+.25*np.sin(t*1.7+h));o.rotation_euler=(t*.9+h,t*.6,h)
        kamera(lerp(30,38,u),lerp(-.34,.28,u),lerp(-.06,.12,u),(0,0,0));k=int(np.argmin(np.linalg.norm(MO-[1.2,-.5,1.5],axis=1)));anc('fib',OB[k][0].location if u<.5 else MO[k]);anc('zeh',ZP[2].location)
    return kare
def leke(ad,c,ol,n,tohum=1):
    """biriken kan: iç içe geçen yumuşak öbekler; döner kare(k)"""
    g=np.random.default_rng(tohum);v,f=kure(1,4);m=mat(ad,'#b40816','#ff6a5a',.7,.10,ic=.16,tane=.2,tolc=1.);O=[]
    for i in range(n):
        d=g.normal(size=3);d[1]*=.25;d=d/np.linalg.norm(d)*(i/n)**.6*.72;w=v*(1+gur(v+i*7,1.5,.30))[:,None];O.append((ob(mesh(ad,w*np.array(ol)*(.62-.24*i/n),f,m),np.array(c)+d*np.array(ol)),i/n))
    def kare(k):
        for o,s in O:o.scale=(ss(s*.55,s*.55+.45,k)+1e-3,)*3
    return kare
def kanama(G):
    """parmaktaki küçük yara durmadan damlar; beyinde kan birikir"""
    g=np.random.default_rng(3);nd=7;D=Toplu(nd,mat('kan','#d0101c','#ff9a8a',.8,.08,ic=.16),3);f=np.arange(nd)/nd;GL=ob(mesh('gol',np.zeros((60*8,3)),izgara(8,60,True),mat('gol','#c00e1a','#ff8a7a',.7,.06,ic=.12)));a=np.linspace(0,2*math.pi,60,endpoint=False);rn=1+.12*np.sin(a*3+1)+.07*np.sin(a*5);HM=leke('hem',(2.6,-5.9,88.),(3.5,1.9,3.2),11,3);uc=np.array(YER['parmak'])+[0,-.6,-.6]
    def kare(u,t,G):
        w=(f+t*.42)%1;D.kare(np.c_[uc[0]+0*w,uc[1]+0*w,uc[2]-16*np.maximum(0,w-.3)**2*1.],.50*np.minimum(1,w/.3)**.7*(w<.98)*(u<.62)+1e-4);R=lerp(1.,5.2,ss(0,.55,u));h=np.array([0,.3,.6,.85,1.,1.04,1.02,1.0])[:,None]*R*rn[None];z=np.array([.30,.30,.28,.24,.15,.06,0,-.02])[:,None]*np.ones(60);upd(GL,np.stack([uc[0]+h*np.cos(a),uc[1]+h*np.sin(a),uc[2]-8.+z],-1).reshape(-1,3))
        HM(ss(.52,.98,u))
    return kare
def v5():return govde_sahne([(0,(34,.55,.10,(30.5,-3,1))),(.36,(38,.40,.12,(30.5,-3,-.5))),(.60,(56,-.10,.06,(1,0,84))),(1,(40,.22,.05,(1,0,85)))],yara='parmak',yarak=[(0,.55),(.4,.55),(.5,0)],parla={'beyin':[(.52,0),(.7,.25),(1,.1)]},capa={'yara':(31,-4.6,-1.6),'kanama':(2.6,-9.,88.)},nabiz=(1.4,),ek=kanama)
def v11():
    """ısırık acısı koldan beyne; hipofiz kanaması"""
    def hip(G):
        L_=leke('hk',np.array(YER['hipofiz'])+[.2,-.7,-.4],(1.9,1.0,1.5),7,2)
        def kare(u,t,G):L_(ss(.62,.95,u))
        return kare
    h=(26,-.25,-.06,(0,-1,80.6));return govde_sahne([(0,(60,.34,.03,(25,0,26))),(.10,(74,.22,.03,(23,0,32))),(.32,'beyin'),(.46,'beyin'),(.66,h),(1,(22,.16,-.08,(0,-1,80.4)))],yara='kol',yarak=[(0,1),(.4,1),(.6,.3)],sinyal=[('kol',.04,.30)],parla={'beyin':[(.24,0),(.34,1),(.52,.1),(1,0)],'omurilik':[(.10,0),(.24,.7),(.8,.2)],'hipotalamus':[(.48,0),(.62,1.2),(.8,.5)]},nabiz=(1.2,1.7,.3,.6),ek=hip)
def v12():
    """tansiyon düşer, adrenalin, kalp hızlanır"""
    return govde_sahne([(0,(150,-.20,.04,(4,0,42))),(.24,(120,-.10,.04,(3,0,46))),(.40,'beyin'),(.50,'beyin'),(.66,(46,.5,.0,(4,0,36))),(.76,(46,.4,.0,(3,0,38))),(1,(44,-.04,.03,(1,-1,49)))],yara='kol',yarak=[(0,.8),(.4,.3)],sinyal=[('beyin>adrenal',.48,.62),('beyin>adrenal2',.48,.62)],akis=[('adrenal','kalp','#ffb020',.64,.84,40),('adrenal2','kalp','#ffb020',.64,.84,40)],parla={'beyin':[(.32,0),(.42,1),(.6,.3)],'adrenal':[(.58,0),(.66,1.2),(1,.6)],'kalp':[(.76,0),(.86,.9)]},damar={'atar':[(0,1.),(.30,.58),(.7,.58),(.95,.8)],'topl':[(0,1.),(.30,.6)],'ten_damar':[(0,1.),(.3,.45)]},ten=[(0,1.,'#ffb59a'),(.3,.8,'#b8c4d8'),(1,.9,'#b8c4d8')],nabiz=(1.1,2.6,.60,.85),gizle=('mide','bagirsak','karaciger'))
def v13():
    """böbreğe küçük pıhtılar takılır; karaciğer fibrinojen üretir"""
    def ph(G):
        g=np.random.default_rng(6);T_=[];kv=[]
        for o in G.O['bobrek']:
            M_=o.matrix_basis if hasattr(o,'matrix_basis') else o.matrix_world;v=np.array([(M_@x.co)[:] for x in o.data.vertices]);kv.append(v[g.choice(np.flatnonzero(v[:,1]<np.percentile(v[:,1],38)),46,False)])
        P=np.concatenate(kv)+[0,.02,0];n=len(P);s=g.uniform(.16,.34,n);f=g.random(n);T_=Toplu(n,mat('ph','#4a0410','#c02a34',.5,.25,ic=.10),3)
        def kare(u,t,G):T_.kare(P,s*np.clip(ss(.10,.48,u)*1.6-f*.6,0,1)*(1+.08*math.sin(t*6))+1e-4)
        return kare
    return govde_sahne([(0,(74,.30,.03,(0,0,34))),(.16,(50,.42,.0,(3.6,0,33))),(.52,(44,.62,.0,(4.6,0,32.5))),(.68,'karaciger'),(1,(60,-.22,.03,(-1,0,42)))],akis=[('kalp','bobrek','#c0182a',.02,.16,40),('kalp','bobrek2','#c0182a',.02,.16,40),('karaciger','kalp','#ffc23e',.70,.86,60)],parla={'bobrek':[(.10,0),(.3,.5),(.5,-.55),(1,-.5)],'karaciger':[(.60,0),(.72,.9),(1,.5)]},gizle=('bagirsak','mide'),nabiz=(1.8,1.3,.5,.9),ek=ph)
def v6():
    """antikorlar zehir proteinlerine yapışır, onları durdurur"""
    lens(34);fon();isik(1.7,1.05);dip(220,10.);g=np.random.default_rng(11);n=15;yr=np.array(sec(n,((-6.8,6.8),(-2.5,2.5),(-11.5,11.5)),4.3));n=len(yr);R=1.25;PM=[protein('zp%d'%i,ZH,R,i%3+1,.40) for i in range(n)];Z=[ob(m) for m in PM];gri=[m.materials[0] for m in PM];YM=ymesh(1.15);Y=[];Z0=.14+.60*np.argsort(np.argsort(np.linalg.norm(yr-[0,0,8],axis=1)))/n
    for i in range(n):
        d=g.normal(size=(4,3));d[:,1]-=.4;d/=np.linalg.norm(d,axis=1)[:,None]
        for k in range(4):Y.append((ob(YM),i,d[k],g.uniform(0,.10),np.array([g.uniform(-14,14),-10+g.uniform(-4,4),20+g.uniform(0,8)]),g.uniform(0,6.28,3)))
    SB=[(ob(YM),g.uniform([-9,-5,-14],[9,6,14]),g.uniform(0,6.28,3)) for _ in range(14)];ic0=[m.node_tree.nodes['P'].inputs['Emission Strength'].default_value for m in gri]
    def kare(u,t):
        KP=[]
        for i,o in enumerate(Z):s=ss(Z0[i]+.04,Z0[i]+.18,u);p=yr[i]+(1-.85*s)*np.array([.9*math.sin(t*2.1+i),0,.9*math.cos(t*1.8+i*2)]);KP.append(p);o.location=Vector(p);o.rotation_euler=(t*(1-s)*1.4+i,i,t*.9*(1-s));P=gri[i].node_tree.nodes['P'];P.inputs['Emission Strength'].default_value=ic0[i]*(1-.88*s);o.scale=(1-.10*s,)*3
        for o,i,d,e,b0,r in Y:
            q=ss(Z0[i]-.12+e,Z0[i]+.06+e,u);h=KP[i]+d*(R+1.05);o.location=Vector((b0*(1-q)+h*q));y=Vector((-d).tolist()).to_track_quat('Z','Y');y0=Euler(r+t*1.2).to_quaternion();o.rotation_mode='QUATERNION';o.rotation_quaternion=y0.slerp(y,q);o.scale=(min(1,ss(Z0[i]-.12+e,Z0[i]-.06+e,u))+1e-3,)*3
        for o,p,r in SB:o.location=Vector(p+[.5*math.sin(t+p[0]),0,.8*math.sin(t*.7+p[2])]);o.rotation_euler=r+t*.6;o.scale=(ss(.02,.2,u)*.85+1e-3,)*3
        k=int(np.argmin(np.linalg.norm(yr-[1.5,-1,2.5],axis=1)));kamera(lerp(31,38,u),lerp(-.34,.28,u),lerp(.10,.0,u),(0,0,0));anc('zeh',KP[k]);anc('ant',KP[k]+np.array([1.2,-2.2,1.2]))
    return kare
def v7():
    """kol atelde, yüzük çıkarılır, diş izleri; kol kıpırdamaz"""
    lens(34);fon(renk='#123a5c');isik(2.3,1.);H=El(tel=False);H.kare(.10,0.,.08);H.tnd.hide_render=False;kv,kf=kure(1,3);au=mat('alt','#ffc23a','#fff6c8',.7,.12,ic=.14);au.node_tree.nodes['P'].inputs['Metallic'].default_value=.75;a=np.linspace(0,2*math.pi,80);p=np.c_[1.26*np.cos(a),1.26*np.sin(a),0*a];HL=ob(mesh('yzk',*boru([p],.24,14),au));tas=ob(mesh('tas',kv*[.42,.42,.36],kf,mat('tas','#58e0ff','#ffffff',1.,.05,ic=.4)),(0,-1.5,0));tas.parent=HL;j=H.J[1]
    tm=et('tht','#d8a060','#a8703a','#ffe8c0',.4,.4,ic=.05,lek=.5,tb=.2,to=1.)
    def lev(x,b_,y):
        n=24;q=np.linspace(-1,1,n);X,Z_=np.meshgrid(q,np.linspace(0,1,60),indexing='ij');V_=[];
        import bmesh;bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
        for v in bm.verts:v.co=Vector((v.co.x*b_[0],v.co.y*b_[1],v.co.z*b_[2]))
        bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.4,segments=4,affect='EDGES',profile=.6);me=bpy.data.meshes.new('lv');bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.materials.append(tm);return ob(me,(x,y,0))
    LV=lev(0,(8.6,1.1,46),4.9);bz=mat('bez','#f4f0e6','#ffffff',.4,.6,ic=.06);BZ=[]
    for z0,z1,R0,R1 in((-8.5,-3.6,3.5,3.7),(-29.5,-24.2,4.75,4.95)):
        q=np.linspace(0,1,420);an=q*2*math.pi*4.5-math.pi/2;rx=(R0*(1-q)+R1*q)
        P=np.c_[rx*np.cos(an),np.where(np.sin(an)>0,5.8*np.sin(an),(rx*.92)*np.sin(an)),z0+(z1-z0)*q];w=.85;prof=np.linspace(-1,1,9);v=(P[:,None]+np.stack([0*prof,0*prof,prof*w],-1)[None]);n_=np.c_[np.cos(an),np.sin(an),0*an];v=v+n_[:,None]*(.12-.10*prof[None,:,None]**2+.10*q[:,None,None]);BZ.append((ob(mesh('bz',v.reshape(-1,3),izgara(420,9),bz)),v,q))
    iz=[ob(mesh('iz',kv*[.42,.25,.42],kf,mat('iz','#8a0a18','#ff6a5a',.6,.2,ic=.35)),(x,-3.62,-15.6)) for x in(-1.1,1.1)];Y=Yara((0,-3.9,-15.6),r=1.5)
    def kare(u,t):
        q=ss(.20,.42,u);c=ss(.36,.46,u);e=(j[3]-j[0])/np.linalg.norm(j[3]-j[0]);p=lerp(j[0]*.55+j[1]*.45,j[3]+e*3.2,q)+np.array([2.6,-3.,4.])*c;k=1+.0*q;HL.location=Vector(p);HL.rotation_euler=Vector(e.tolist()).to_track_quat('Z','Y').to_euler();HL.rotation_euler.rotate_axis('Z',.6*math.sin(q*9)*(1-q)+t*1.4*c);HL.scale=(1.-.12*q,)*3
        LV.location=(0,4.9+16*(1-ss(.0,.14,u)),-13)
        for i,(o,v,w) in enumerate(BZ):s=np.clip(ss(.10+.08*i,.34+.08*i,u)*1.02,0,1);top=np.minimum(w,s);ix=(top*419).astype(int);upd(o,v[ix].reshape(-1,3));o.hide_render=bool(s<.01)
        Y.kare(t,.8*ss(0,.06,u)*(1-.5*ss(.6,.9,u)));kamera(lerp(66,82,ss(.0,.3,u))+lerp(0,-6,ss(.5,1,u)),lerp(-.42,.34,u),lerp(.12,.04,u),(0,0,lerp(-6.,-8.5,ss(.1,.4,u))));anc('yzk',HL.location);anc('ate',(-3.6,-1,-20.));anc('iz',(1.1,-3.9,-15.6))
    return kare
exec(RUN)
