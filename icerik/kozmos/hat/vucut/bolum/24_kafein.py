import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
MAVI,TUR='#3f8cff','#ff9a2e'
# ---------- moleküller: aynı çift halka, farklı uzantılar ----------
def _mol(tur):
    """'ade' adenozin, 'kaf' kafein; halka düzlemi x-z, yarıçap ~1.6"""
    a=np.radians([90,150,210,270,330,30]);H6=np.c_[np.cos(a),0*a,np.sin(a)]*.78+[-.55,0,0];p,q=H6[4],H6[5];m=(p+q)/2
    H5=np.array([p,q,m+[.74,0,.62],m+[1.22,0,0],m+[.74,0,-.62]]);A=[*H6,*H5[2:]];r=[.27]*9;B=[(i,(i+1)%6) for i in range(6)]+[(5,6),(6,7),(7,8),(8,4)]
    def ekle(i,d,rr,l=.72):d=np.array(d,float);A.append(A[i]+d/np.linalg.norm(d)*l);r.append(rr);B.append((i,len(A)-1));return len(A)-1
    if tur=='kaf':ekle(0,(0,0,1),.30);ekle(1,(-1,0,.5),.42);ekle(2,(-1,0,-.5),.30);ekle(3,(0,0,-1),.42);ekle(6,(.5,0,1),.42)
    else:
        ekle(0,(0,0,1),.34);k=ekle(8,(.5,0,-1),.24,.7);c=A[k]+np.array([.35,0,-.62]);w=np.radians([110,38,-34,-106,182]);j=[]
        for x in w:A.append(c+.52*np.array([math.cos(x),0,math.sin(x)]));r.append(.24);j.append(len(A)-1)
        B+= [(j[i],j[(i+1)%5]) for i in range(5)]+[(k,j[0])];ekle(j[2],(1,0,-.3),.26,.55);ekle(j[3],(-.2,0,-1),.26,.55)
    A=np.array(A);v,f=kure(1,2);V=[x+v*s for x,s in zip(A,r)];F=[f+i*len(v) for i in range(len(A))];n=len(v)*len(A)
    vb,fb=boru(np.array([[A[i]*(1-t)+A[j]*t for t in(0,.5,1)] for i,j in B]),.13,8);return np.concatenate(V),np.concatenate(F),vb,fb
class Mol:
    """n molekül: kare(P,s,E). top ve çubuk iki ayrı mesh, tek renk ailesi"""
    def __init__(o,tur,n,renk=None,ic=.45):
        renk=renk or (MAVI if tur=='ade' else TUR);a,b,c,d=_mol(tur);m=mat('m'+tur,renk,'#ffffff',.8,.18,ic=ic);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.A=Cok(n,a,b,m);o.B=Cok(n,c,d,mat('c'+tur,renk,'#ffffff',.6,.25,ic=ic*.6));o.n=n
    def kare(o,P,s,E):R=don(np.asarray(E,float));s=np.broadcast_to(np.asarray(s,float),(o.n,));o.A.kare(P,s,R);o.B.kare(P,s,R)
class Almac:
    """zarı yedi kez geçen algılayıcı; yuvası üstte (tepe). isik(k,renk)"""
    def __init__(o,x=0.,y=-.6,s=1.,renk='#58c8a0'):
        o.p=np.array([x,y,0.]);o.m=mat('alm',renk,'#eafff6',.9,.2,ic=.16);o.m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.r0=np.array(linlin(renk));o.E=bos();P=[];z=np.linspace(-2.9,3.0,90)
        for i in range(7):
            a=i*2*math.pi/7+.22;r=1.62+.22*(z/3)**2*np.sign(z)+.12*math.sin(i*3);w=z*3.4+i;P.append(np.c_[r*np.cos(a+.05*z)+.30*np.cos(w),r*np.sin(a+.05*z)*.9+.30*np.sin(w),z+.25*math.sin(i*2.1)])
        v,f=boru(np.array(P),.25*s,10);ob(mesh('alm',v,f,o.m)).parent=o.E
        for i in range(6):
            u=1 if i%2==0 else -1;A,B=P[i][-1 if u>0 else 0],P[i+1][-1 if u>0 else 0];q=(A+B)/2*[1.12,1.12,1]+[0,0,.75*u];tek(_yolk([A,q,B],20),.17,'alm',o.m,8).parent=o.E
        o.E.location=o.p.tolist();o.E.scale=(s,)*3;o.s=s;o.yuva=o.p+[0,-.75*s,2.75*s];o.L=isikli(1.,MAVI,.9);koy(o.L,o.p+[0,.6,-2.6*s],1e-3)
    def isik(o,k,renk=MAVI,b=1.):n=o.m.node_tree.nodes;c=o.r0*(1-k)+np.array(linlin(renk))*k;n['RENK'].outputs[0].default_value=(*c,1);n['P'].inputs['Emission Strength'].default_value=.16+.7*k*b;koy(o.L,o.p+[0,1.2,-3.2*o.s],2.6*o.s*k*b+1e-3)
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
class Ay:
    def __init__(o,yer,s=1.):
        v,f=kure(1,5);c=np.ones((len(v),1))*C('#fff0b8');g=np.random.default_rng(2);d=g.normal(size=(16,3));d/=np.linalg.norm(d,axis=1)[:,None];r=g.uniform(.10,.30,16);k=np.max(np.clip(1-np.arccos(np.clip(v@d.T,-1,1))/r,0,1),1);v=v*(1-.10*k**.6)[:,None];c=c*(1-.35*k[:,None]);o.m=vet('#ffffff',.6,.5,.30,.1,3.,.5);o.o=ob(mesh('ay',v,f,o.m,col=c));o.o.location=yer;o.o.scale=(s,)*3;o.h=isikli(1.,'#ffe9a0',.35);koy(o.h,np.array(yer)+[0,1.5*s,0],s*1.7)
def v1():
    """fincandan çıkan kafein, mavi yorgunluk haberlerini beyne varmadan keser"""
    lens(34);fon(renk='#2a1424');isik(2.3,1.05);K_=Kupa((0,0,-9.2),1.55);BH=Buhar(5,1.6,8.);B,bm=beyin_(.74,(0,0,6.));B.rotation_euler=(0,0,.12);g=np.random.default_rng(3);n=30;M_=Mol('kaf',n);a=np.arange(n)*2.39996;zz=1-2*(np.arange(n)+.5)/n;D=np.c_[np.sqrt(1-zz**2)*np.cos(a),np.sqrt(1-zz**2)*np.sin(a),zz];E=g.uniform(-.5,.5,(n,3));gf=np.sort(g.random(n));m=46;d=g.normal(size=(m,3));d[:,1]=-np.abs(d[:,1])*.7;d/=np.linalg.norm(d,axis=1)[:,None];f=g.random(m);HB=Mol('ade',m);he=g.uniform(-1,1,(m,3));HL=isikli(1.,MAVI,.6)
    def kare(u,t):
        BH.kare((0,0,-6.6),t);q=np.clip((ss(.12,.58,u)*1.5-gf*.5),0,1);q=q*q*(3-2*q);A=D@np.array([[math.cos(t*.5),math.sin(t*.5),0],[-math.sin(t*.5),math.cos(t*.5),0],[0,0,1]]);h=A*[6.6,7.6,6.2]+[0,0,6.];b=np.c_[1.2*np.sin(gf*40+t),-1.+0*gf,-6.8+0*gf];y=np.sin(q*math.pi);P=b*(1-q)[:,None]+h*q[:,None]+np.c_[2.5*y*np.cos(gf*30),-6.*y,0*y];M_.kare(P,.85*np.clip(q*6,0,1)+1e-4,E+np.c_[0*a,0*a,.4*np.sin(t+a)])
        w=(f+t*.42)%1;kal=ss(.40,.62,u);R1=lerp(4.4,8.4,kal);x=np.where(w<.55,18-(18-R1)*(w/.55),R1+kal*(w-.55)*16);sz=np.where(w<.55,1,np.where(kal>.5,1-(w-.55)/.45,np.clip(1-(w-.55)*9,0,1)));HB.kare(d*x[:,None]*[1,1,.95]+[0,0,6.],.62*sz*np.clip(w*8,0,1)+1e-4,he*3+t);k=ss(.0,.10,u)*(1-kal);koy(HL,(0,5,6),7.6*k*(1+.05*math.sin(t*8))+1e-3);bm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.10+.25*kal
        kamera(lerp(50,46,ss(0,.8,u)),lerp(-.20,.18,u),lerp(.12,.06,u),(0,0,lerp(-.4,1.8,ss(.1,.7,u))));anc('kaf',(4.6,-5.5,9.8));anc('hab',(-5.2,-3,10.2))
    return kare
def v2():
    """sinir hücresinin çevresinde adenozin birikir; algılayıcıya oturur, hücre yavaşlar"""
    lens(34);fon(renk='#0e2450');isik(2.0,1.05);m1=akim_kat(mat('nrn','#8a7ae0','#efeaff',.8,.28,ic=.16),.8,('#3a1a00','#ffb020','#fff2c0'));cm=mat('nck','#ffb050','#fff0d0',.7,.3,ic=.3);N=[Noron((-2.6,0,3.5),2.3,3,m1,cm,((4.,1.,-9.),)),Noron((5.6,3.,-9.5),2.,5,m1,cm)];o1=[x.o for x in N]+[x.o2 for x in N]+[x.ck for x in N]
    g=np.random.default_rng(5);n=64;A=Mol('ade',n);p=g.uniform([-9,-6,-15],[9,2,15],(n,3));e=g.uniform(-1.5,1.5,(n,3));f=np.sort(g.random(n));p[3]=(1.,-5.,2.5);Z=LZar();X=[-6.4,0,6.4];AL=[Almac(x) for x in X];n2=26;A2=Mol('ade',n2);p2=g.uniform([-10,-3.5,5.5],[10,2,13],(n2,3));e2=g.uniform(-1.,1.,(n2,3));o2=[Z.B.o if hasattr(Z.B,'o') else None,Z.T]+[c for al in AL for c in al.E.children]+[al.L for al in AL]+[A2.A.o,A2.B.o];HK=Halka(4,'#5aa8ff',.014,1.6)
    def gor(L,v):
        for x in L:
            if x is not None:x.hide_render=not v
    def kare(u,t):
        a=u<.46;gor(o1+[A.A.o,A.B.o],a);gor(o2,not a)
        if a:
            v=u/.46;[x.isik(1.,(t*1.5+.4*i)%1.3) for i,x in enumerate(N)];s=np.clip((v*1.15-f)*6,0,1);A.kare(p+.4*np.sin(t+e*3),.72*s+1e-4,e+[0,0,.3*t]);HK.kare((0,0,-40),-1,1);kamera(lerp(40,34,v),lerp(-.32,.10,v),.06,(0,0,-1.));anc('ade',p[3]);return
        v=(u-.46)/.54;k=[ss(.10+.13*i,.30+.13*i,v) for i in(0,1,2)];Z.kare(t,0,[(x,2.1) for x in X]);P=p2+.4*np.sin(t*1.3+e2*4);E_=e2+np.c_[0*e2[:,0],0*e2[:,0],.4*np.sin(t+e2[:,0]*9)]
        for i,al in enumerate(AL):P[i]=np.array([X[i]+2.*(1-k[i])*(-1)**i,-3.,10.])*(1-k[i])+al.yuva*k[i];E_[i]=E_[i]*(1-k[i]);al.isik(ss(.8,1.,k[i]),MAVI,.75+.25*math.sin(t*3))
        A2.kare(P,.88,E_);y=ss(.55,.75,v);HK.kare((0,-2.2,-5.2),(t*.5)%1.5 if y>.1 else -1,8.,None,y);kamera(lerp(31,27,v),lerp(-.26,.18,v),lerp(.16,.06,v),(0,0,lerp(2.4,.9,v)));anc('ade',P[1]);anc('alm',AL[1].p+[1.6,-1.6,-1.6])
    return kare
def v8():return govde_sahne([(0,(52,-.36,.03,(3.5,-2,35))),(.14,(52,-.28,.03,(3.5,-2,33))),(.40,(66,.10,.03,(0,-2,24))),(.60,(100,.16,.04,(0,0,52))),(.84,(56,-.30,.07,(0,0,78))),(1,(50,-.18,.07,(0,0,81)))],akis=[('mide','bagirsak',TUR,.06,.34,80),('bagirsak','kalp',TUR,.34,.60,80),('kalp','beyin',TUR,.56,.84,90)],parla={'mide':[(0,1.),(.24,.3)],'bagirsak':[(.16,0),(.32,.9),(.6,.2)],'kalp':[(.5,0),(.62,.5),(.8,.1)],'beyin':[(.76,0),(.90,1.),(1,.8)]},nabiz=(1.2,),capa={'mid':(6.2,-7.,38),'bag':(0,-8,20),'by':(0,-7.6,87)})
def v3():
    """yan yana adenozin ve kafein; kafein yuvaya oturur, adenozin geri seker"""
    lens(34);fon(renk='#301848');isik(2.0,1.05);Z=LZar(46,9);AL=Almac(0,-.6,1.3);A=Mol('ade',9);K_=Mol('kaf',7);g=np.random.default_rng(2);p=g.uniform([-7,-2,9],[7,3,15],(9,3));e=g.uniform(-1,1,(9,3));p2=g.uniform([-7,1,8],[7,4,15],(7,3));e2=g.uniform(-1,1,(7,3));FL=isikli(1.,'#ff5a4a',1.1)
    def kare(u,t):
        Z.kare(t,0,[(0,2.7)]);y=AL.yuva;b=ss(.30,.44,u);P2=p2+.3*np.sin(t+e2*5);E2=e2*1.;P2[0]=np.array([3.0,-3.2,8.6+.12*math.sin(t*2)])*(1-b)+y*b;E2[0]=[0,0,.12*math.sin(t)*(1-b)];s2=np.full(7,.85);s2[0]=1.24;s2[1:]*=ss(.4,.6,u);K_.kare(P2,s2+1e-4,E2)
        w=max(0,(u-.52)/.48)*3;h=abs(math.cos(w*math.pi/1.)) if u>.52 else 1;P=p+.3*np.sin(t+e*5);E_=e*1.;P[0]=np.array([-3.1+2.1*(1-h),-3.2,lerp(6.7,9.0,h)+(.12*math.sin(t*2) if u<.52 else 0)]);E_[0]=[0,0,.5*(1-h)*math.sin(t*3)];s=np.full(9,.85);s[0]=1.24;s[1:]*=ss(.5,.7,u);A.kare(P,s+1e-4,E_);AL.isik(.0);koy(FL,(-.8,-1.5,5.4),1.3*ss(.35,0.,h)*(u>.54)+1e-3)
        z=ss(.26,.46,u);kamera(lerp(31,27,z),lerp(-.16,.20,u),lerp(.03,.09,z),(0,0,lerp(8.0,4.2,z)));anc('ade',P[0]+([-.6,-.6,1.2] if u<.5 else [.9,-.6,-1.]));anc('kaf',P2[0]+[.6,-.6,1.2]);anc('yuv',y+[1.6,-.6,-1.6])
    return kare
def v11():
    """fren kalkınca sinir ağı hızlı ateşler, uyanıklık maddeleri salınır"""
    lens(34);fon(renk='#3a1240');isik(2.0,1.05);m1=akim_kat(mat('nrn','#ff8ab0','#ffeaf2',.8,.28,ic=.16),.85,('#3a1a00','#ffb020','#fff2c0'));cm=mat('nck','#7a5af0','#e8e0ff',.7,.3,ic=.35);y=[(-4.6,0,9.),(4.6,1.5,6.),(-3.4,1.,-2.),(4.4,-.5,-5.),(-4.6,.5,-11.5)];N=[Noron(p,1.9,i+2,m1,cm,(y[(i+1)%5],) if i<4 else ()) for i,p in enumerate(y)];g=np.random.default_rng(3);n=150;T1=Toplu(n,parla_mat('#7affc8',2.2),2);T2=Toplu(n,parla_mat('#ffd24a',2.2),2);i1=g.integers(0,4,n);d=g.normal(size=(n,3));f=g.random(n)
    def kare(u,t):
        hz=lerp(1.0,2.4,ss(.05,.4,u))
        for i,x in enumerate(N):x.isik(1.,(t*hz+.27*i)%1.15)
        U=np.array([N[i].uc for i in range(4)])[i1];w=(f+t*.8)%1;k=ss(.42,.58,u);s=.24*k*np.sin(w*math.pi)+1e-4;P=U+d*(1.2+3.2*w[:,None]);T1.kare(P,s*(f<.5)+1e-4);T2.kare(P,s*(f>=.5)+1e-4);kamera(lerp(42,34,ss(0,.9,u)),lerp(-.34,.22,u),lerp(.06,.02,u),(0,0,lerp(-1.5,1.5,u)));anc('mad',N[0].uc+[0,-1.4,1.]);anc('sin',np.array(y[2])+[0,-1.6,0])
    return kare
def v12():return govde_sahne([(0,(50,-.30,.02,(3,0,34))),(.16,(50,-.20,.02,(3,0,35))),(.42,(62,.14,.04,(1,-1,47))),(.60,(52,.24,.03,(1,-1,49))),(.80,(66,-.10,.05,(0,0,54))),(1,(62,-.18,.05,(0,0,56)))],akis=[('adrenal','kalp','#ffc23a',.06,.34,120),('kalp','kol','#ffc23a',.30,.55,60)],parla={'adrenal':[(0,.3),(.10,1.4),(.4,.5)],'kalp':[(.28,0),(.45,1.),(1,.5)],'akciger':[(.70,0),(.82,.8),(1,.6)]},nabiz=(1.2,2.3,.4,.66),nefes=(.3,.5,.7,.9),damar={'atar':[(.16,1.),(.4,.76)]},gizle=('mide','bagirsak'),capa={'adr':(5.0,.6,38.4),'kal':(1.8,-9.,48),'akc':(-7,-6,56)})
def suz(G):
    """böbrekten su damlası ve tuz küpü iner; karaciğerde kafein parçalanır"""
    g=np.random.default_rng(3);v=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)],float);fk=np.array([(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);n=70;T_=Cok(n,v*.30,fk,mat('tuz','#ffffff','#e8f4ff',.8,.2,ic=.7));SU=Toplu(n,mat('sud','#4ab8ff','#ffffff',1.,.1,ic=.6),2);f=g.random(n);sg=np.where(np.arange(n)%2,1,-1);d=g.normal(0,.42,(n,3));e=g.uniform(0,6,(n,3));b=np.array(YER['bobrek'],float);Y=_yolk([(b[0]*.72,b[1]-2.6,b[2]),(3.4,-2.4,b[2]-7),(3.2,-3.,b[2]-14),(1.4,-3.4,b[2]-22),(.2,-3.6,b[2]-26)],160);m=26;K_=Mol('kaf',m);k0=np.array(YER['karaciger'],float)+[0,-4.6,0];p=k0+g.uniform([-5.5,-1,-2.6],[5.5,1,3],(m,3));ke=g.uniform(-1,1,(m,3));kf=g.permutation(m)/m;KR=Toplu(m*4,parla_mat('#ffd08a',1.8),1);kd=g.normal(size=(m*4,3))
    def kare(u,t,G):
        w=(f+t*.38)%1;s=ss(.10,.2,u)*(1-ss(.48,.56,u))*np.sin(w*math.pi)**.5;P=Y[(w*159).astype(int)]*np.c_[sg,1+0*f,1+0*f]+d;T_.kare(P,s*(f<.42)+1e-4,don(e+t));SU.kare(P,.40*s*(f>=.42)+1e-4)
        a=ss(.52,.60,u);q=ss(.68,.92,u);o=np.clip((q*.5-kf*1.)*14,0,1);K_.kare(p+.2*np.sin(t+ke*5),.6*a*(1-o)+1e-4,ke+[0,0,.3*t]);oo=np.repeat(o,4);KR.kare(np.repeat(p,4,0)+kd*(1.4*oo[:,None]),.22*np.sin(oo*math.pi)+1e-4)
    return kare
def v13():return govde_sahne([(0,(56,-.26,.02,(0,0,31))),(.14,(56,-.18,.02,(0,0,29))),(.44,(60,.10,.02,(0,0,25))),(.60,(50,-.30,.03,(-3,0,40))),(1,(43,-.08,.03,(-4,0,41)))],parla={'bobrek':[(0,.2),(.12,1.),(.5,.2)],'karaciger':[(.5,0),(.62,.6),(1,.4)]},nabiz=(1.4,),gizle=('mide','bagirsak'),capa={'bob':(6.4,-2.8,33),'kc':(-6,-9,43)},ek=suz)
def v4():
    """kafein yarılana yarılana azalır; sekiz saatlik uykudan bir saatten fazlası gider"""
    lens(34);fon(renk='#0c1a4a');isik(2.2,1.0);AY=Ay((5.4,6.,12.2),2.5);n=64;g=np.random.default_rng(4);K_=Mol('kaf',n);a=np.arange(n)*2.39996;r=.92*np.sqrt(np.arange(n)+.5);r0=np.c_[r*np.cos(a),0*a-.6,r*np.sin(a)*1.05]+[0,0,-1.5];sr=g.permutation(n);e=g.uniform(-.6,.6,(n,3));E=bos();KP=Kupa((-4.6,2,11.2),1.);BH=Buhar(4,.9,3.6)
    m0=mat('uyk','#5a8cff','#dff0ff',.9,.2,ic=.55);m1=mat('uyx','#ff6a5a','#fff0e0',.9,.2,ic=.7);v,f=kure(1,4);v=v/np.power((np.abs(v)**6).sum(1),1/6)[:,None]*[4.6,1.1,.92];B=[ob(mesh('uyk',v,f,m0 if i<7 else m1)) for i in range(8)];v2=v*[1,1,.16/.92*1.4];B9=ob(mesh('uyk2',v2+[0,0,.0],f,m1))
    def kare(u,t):
        k=ss(.02,.12,u);q=ss(.44,.54,u);k1=ss(.16,.24,u);k2=ss(.30,.38,u);kal=np.where(sr<16,1,np.where(sr<32,1-k2,1-k1));K_.kare(r0+np.c_[0*a,-6*(1-kal),(1-kal)*4]+.15*np.sin(t+e*9),.80*k*kal*(1-q)+1e-4,e+np.c_[0*a,0*a,.3*np.sin(t+a)]);[setattr(x,'hide_render',q>.98) for x in KP.E.children];KP.E.scale=(1.*(1-q)+1e-3,)*3;BH.kare((-4.6,2,12.8),t,.6*(1-q))
        y=ss(.72,.88,u)
        for i,b in enumerate(B):
            s=ss(.50+.018*i,.57+.018*i,u);z=-10.6+2.25*i;b.scale=(s+1e-3,)*3;b.location=(0,0,z)
            if i==7:b.location=(11*y*y,-3*y,z+3*y);b.rotation_euler=(0,1.2*y,0);b.scale=(max(1e-3,s*(1-ss(.6,1,y))),)*3
        s=ss(.6,.68,u);B9.location=(-11*y*y,-3*y,-10.6+2.25*6+1.02+4*y);B9.rotation_euler=(0,-1.*y,0);B9.scale=(max(1e-3,s*(1-ss(.6,1,y))),)*3
        kamera(lerp(47,44,u),lerp(-.16,.16,u),.04,(0,0,.6));anc('kaf',(0,-1,6.6));anc('uyk',(0,-1.4,-1.6));anc('kay',np.array(B[7].location)+[0,-1.4,1.])
    return kare
def v5():
    """adenozin dışarıda birikir; kafein yuvadan çıkınca hepsi oturur"""
    lens(34);fon(renk='#141c48');isik(2.0,1.05);Z=LZar();X=[-6.4,0,6.4];AL=[Almac(x) for x in X];K_=Mol('kaf',3);n=70;A=Mol('ade',n);g=np.random.default_rng(6);p=g.uniform([-10,-3.2,5.6],[10,3,14.5],(n,3));e=g.uniform(-1,1,(n,3));f=np.sort(g.random(n));f[:3]=0;p[:3]=[(-4.4,-3,7.4),(2.2,-3,7.8),(8.2,-3,7.4)];p[8]=(.8,-2.,9.4)
    def kare(u,t):
        Z.kare(t,0,[(x,2.1) for x in X]);P=p+.35*np.sin(t*1.3+e*5);E_=e+np.c_[0*f,0*f,.4*np.sin(t+f*9)];Pk=[];Ek=[]
        for i,al in enumerate(AL):
            c=ss(.48+.05*i,.60+.05*i,u);o=ss(.58+.05*i,.70+.05*i,u);Pk.append(al.yuva*(1-c)+np.array([X[i]*1.6+(i-1)*2,-9.,11.])*c);Ek.append([.8*c,0,1.5*c]);P[i]=P[i]*(1-o)+al.yuva*o;E_[i]*=1-o;al.isik(ss(.85,1,o),MAVI,.75+.25*math.sin(t*3))
        K_.kare(np.array(Pk),.88*(1-ss(.72,.86,u))+1e-4,np.array(Ek));A.kare(P,.72*np.clip((ss(.0,.44,u)*1.2-f)*5,0,1)+1e-4,E_);y=ss(.72,.95,u);bpy.context.scene.view_settings.exposure=EX-.55*y;kamera(lerp(29,33,ss(0,.4,u)) if u<.45 else lerp(33,28,ss(.45,.9,u)),lerp(.24,-.16,u),lerp(.10,.07,u),(0,0,lerp(3.0,2.4,u)));anc('kaf',Pk[1]+np.array([.9,-.5,.6]));anc('ade',P[8]);anc('otu',AL[1].yuva+[0,-.6,1.1])
    EX=bpy.context.scene.view_settings.exposure
    return kare
def v9():
    """uyuyan beyinde adenozine üç fosfat eklenir: yeniden enerji molekülü"""
    lens(34);fon(renk='#0c1650');isik(2.2,1.);B,bm=beyin_(.98,(0,9,1.));B.rotation_euler=(0,0,.12);AY=Ay((6.6,14,15.5),2.4);n=14;A=Mol('ade',n);g=np.random.default_rng(8);p=np.array([(-3.4,-4,6.5),(3.6,-4.5,3.2),(-3.2,-5,-1.2),(3.3,-4,-5.),(-3.8,-4,-8.6)]+[(x,y,z) for x,y,z in g.uniform([-8,-2,-12],[8,2,13],(n-5,3))]);e=np.r_[np.zeros((5,3)),g.uniform(-1,1,(n-5,3))];s=np.r_[np.full(5,1.25),np.full(n-5,.7)];sr=np.r_[np.arange(5)*.12,g.uniform(.1,.7,n-5)];F=Toplu(3*n,mat('fos','#ffc83a','#ffffff',.9,.15,ic=1.1),3);BG=ob(mesh('fbg',*boru(np.zeros((n,8,3))+np.linspace(0,1,8)[None,:,None],.1,8),mat('fbg','#ffe08a','#ffffff',.7,.2,ic=.9)));HL=Toplu(n,parla_mat('#ffc23a',.55),3);am=A.A.o.data.materials[0].node_tree.nodes
    a_,_,_,_=_mol('ade');uc=a_[a_[:,2].argmin()]*[1,1,.96];bag=np.array([-.75,0,-.62])
    def kare(u,t):
        P=p+.25*np.sin(t*.9+np.arange(n)[:,None]*[1.3,2.,1.7]);k=np.clip((u-.40-.32*sr)/.22,0,1);E_=e+np.c_[0*k,0*k,.18*np.sin(t+np.arange(n))];R=don(E_);pf=[];sf=[];BP=[]
        for i in range(n):
            pp=[]
            for j in range(3):
                q=np.clip(k[i]*2-.4*j,0,1);q=q*q*(3-2*q);L=uc+bag*(j+.75);w=P[i]+R[i]@L*s[i];w0=w+np.array([-5+j*4,-4,-6.]);pp.append(w0*(1-q)+w*q);sf.append(.40*s[i]*min(1,q*4))
            pf+=pp;u0=P[i]+R[i]@uc*s[i];BP.append(np.linspace(u0,u0+(np.array(pp[2])-u0)*ss(.85,1,k[i]),8))
        F.kare(np.array(pf),np.array(sf)+1e-4);upd(BG,boru(np.array(BP),np.repeat((.13*s*(k>.85)+1e-4)[:,None],8,1),8)[0]);A.kare(P,s*ss(0,.08,u)+1e-4,E_);HL.kare(P+[0,1.4,-.5],1.7*s*np.clip(k*2-1,0,1)*(1+.05*np.sin(t*5+sr*20))+1e-4);y=.5+.5*math.sin(t*1.4);bm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.06+.12*y+.35*ss(.7,1,u);kamera(lerp(46,42,u),lerp(.18,-.14,u),.04,(0,0,1.5));anc('ade',P[0]+[0,-.8,1.6]);anc('ene',np.array(pf[3*1+1])+[0,-.6,-.5]);anc('fos',np.array(pf[3*2+2]))
    return kare
def v6():
    """dört fincan sırayla dolar: 95 mg'dan 400 mg sınırına"""
    lens(34);fon(renk='#3a1a20');isik(2.3,1.05);Y=[(-4.5,0,4.6),(4.1,0,4.6),(-4.5,0,-5.2),(4.1,0,-5.2)];K_=[Kupa(p,1.38) for p in Y];B=[Buhar(4,1.2,4.) for _ in Y];n=48;M_=Mol('kaf',n);g=np.random.default_rng(3);f=g.random(n);i_=np.repeat(np.arange(4),12);e=g.uniform(-1,1,(n,3));Yp=np.array(Y)
    dm=mat('dok','#6a300e','#ffd8a0',.7,.12,ic=.14);DK=[tek(np.c_[0*np.linspace(0,1,20),0*np.linspace(0,1,20),np.linspace(0,7,20)],.34,'dok',dm,12) for _ in Y]
    def kare(u,t):
        for i,k in enumerate(K_):
            a=.04+(0 if i==0 else .40+.12*(i-1));d=ss(a,a+.14,u);k.dol(d);h=ss(a-.05,a-.01,u)*(1-ss(a+.12,a+.17,u));koy(DK[i],Yp[i]+[0,0,-1.6],(max(h,1e-3),)*2+(1.,));B[i].kare(Yp[i]+[0,0,2.2],t,d);s=ss(a+.10,a+.22,u);q=i_==i;f[q]=f[q]
        g_=np.array([ss(a+.12,a+.24,u) for a in(.04,.44,.56,.68)])[i_];w=(f+t*.35)%1;M_.kare(Yp[i_]+np.c_[2.6*np.sin(f*40)*(.6+.4*w),-3.2+0*f,2.0+3.4*w],.50*g_*np.sin(w*math.pi)**.6+1e-4,e+t*.4);z=ss(.30,.46,u);kamera(lerp(26,54,z),lerp(-.20,.14,u),lerp(.34,.24,u),(lerp(-4.2,0,z),0,lerp(4.8,.6,z)));anc('fin',Yp[0]+[0,-3.4,-1.])
    return kare
def v7():
    """altı saat halkası; hamilelikte iki fincan; geçmeyen çarpıntı"""
    lens(34);fon(renk='#141a4e');isik(2.3,1.05);AY=Ay((0,3,12.6),2.3);K1=Kupa((0,0,-2.6),1.45);BH=Buhar(4,1.4,4.);n=48;v,f=kure(1,2);b=v*[.16,.16,.62];a=np.arange(n)*2*math.pi/n;M_=np.array([0,1.,-1.6]);P=M_+np.c_[7.4*np.sin(a),0*a,7.4*np.cos(a)];Rm=np.zeros((n,3,3));Rm[:,0,0]=np.cos(a);Rm[:,0,2]=np.sin(a);Rm[:,2,0]=-np.sin(a);Rm[:,2,2]=np.cos(a);Rm[:,1,1]=1;S0=Cok(n,b,f,mat('t0','#4a64a0','#c8dcff',.5,.3,ic=.14));S1=Cok(n,b*1.5,f,mat('t1','#ffd24a','#ffffff',.7,.2,ic=1.1));K2=[Kupa((x,0,5.4),1.18) for x in(-4.3,3.6)];B2=[Buhar(4,1.1,3.6) for _ in K2]
    x=np.linspace(-9.5,9.5,400);w=((x+9.5)/4.75)%1;pls=lambda c,s:np.exp(-((w-c)/s)**2);y=.35*pls(.2,.04)-.6*pls(.40,.018)+3.9*pls(.45,.022)-1.3*pls(.505,.02)+.75*pls(.72,.05);EK=Tel([[tuple(p) for p in np.c_[x,0*x-1.,y-5.6]]],.17,400,10,'#a03038',('#5a0810','#ff3a2a','#ffd0c0'),1.8,1.);NK=isikli(1.,'#ff4a3a',1.4)
    def kare(u,t):
        q=ss(.40,.50,u);c=1-q;K1.E.scale=(1.45*c+1e-3,)*3;AY.o.scale=(2.3*c+1e-3,)*3;koy(AY.h,(0,6,12.6),3.9*c+1e-3);BH.kare((0,0,-.2),t,c);s=(1+.3*(np.arange(n)%4==0))*c+1e-4;S0.kare(P,s,Rm);k=ss(.06,.30,u)*n/2;S1.kare(P+[0,-.2,0],s*(np.arange(n)<=k)+1e-4,Rm);[setattr(z,'hide_render',c<.02) for z in K1.E.children]
        d=ss(.46,.58,u);
        for i,z in enumerate(K2):z.E.scale=(1.18*d+1e-3,)*3;B2[i].kare(np.array(z.E.location)+[0,0,2.],t,d);[setattr(r,'hide_render',d<.02) for r in z.E.children]
        h=ss(.66,.76,u);EK.o.hide_render=h<.02;EK.o.scale=(1,1,max(h,.01));EK.o.location=(0,0,-5.6*(1-max(h,.01)));p=(t*1.1)%1;EK.kare(lambda w_,i:h*np.exp(-np.maximum(0,p-w_)*6)*(w_<=p)+.12*h);j=int(p*399);koy(NK,(x[j],-1.4,y[j]-5.6),.9*h+1e-3);kamera(lerp(47,45,u),lerp(-.16,.14,u),lerp(.10,.16,q),(0,0,lerp(2.4,.8,q)));anc('saa',M_+[7.4,0,0]);anc('kad',(0,-3.2,8.8));anc('ekg',(0,-1.5,-2.2))
    return kare
exec(RUN)
