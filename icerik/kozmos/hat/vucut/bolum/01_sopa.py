import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
MOR,KIRM=C('#5a1030'),C('#a50f1e')
def cizgi(v,gen=1.0,mer=3.1):
    """iki paralel çizginin maskesi (x=±mer)"""
    x=np.abs(v[:,0]+.25*np.sin(v[:,1]*.5));return np.clip(1.35*np.exp(-(np.abs(x-mer)/gen)**2.6),0,1)*(1-.30*np.clip(gur(v,.9,1.6),0,1))
def boya(b,k,renk=KIRM,mer=3.1,gen=.95,_c={}):
    if 'm' not in _c:_c['m']=cizgi(b.ust.v,gen,mer)[:,None]
    m=np.clip(_c['m']*k*.88,0,1);b.ust.renk(b.ust.col*(1-m)+renk*m)
class Kan:
    """yırtık damarlardan sızan alyuvarlar"""
    def __init__(o,n=260,r=.21,mer=3.1):
        g=np.random.default_rng(5);me=ALY(r);o.q=[]
        for i in range(n):
            s=1 if i%2 else -1;k=int(g.integers(3));z0=(-2.9,-3.5,-5.9)[k];o.q.append((ob(me),np.array([s*mer,-.55,z0]),np.array([s*mer+g.normal(0,1.25),-.62-g.random()*.35,np.clip(g.normal(-3.9,1.35),-6.6,-1.8)]),g.random(),g.uniform(0,6.28,3)))
    def kare(o,k,t,fn=None):
        for m,a,b,f,r in o.q:
            q=ss(f*.75,f*.75+.25,k);p=a*(1-q)+b*q+.05*np.sin(t*1.3+r);p=fn(p[None])[0] if fn else p;m.location=Vector(p);m.rotation_euler=r+t*.25+q*2;m.scale=(min(1,q*5)+1e-3,)*3
def v1():
    """sopa iner, iki çizgi belirir"""
    lens(34);fon();isik(2.1,1.);b=Blok();s=sopa()
    def kare(u,t):
        z=lerp(17,-.72,min(1,u/.17)**2.2) if u<.17 else (-.72 if u<.24 else lerp(-.72,26,ss(.24,.48,u)));g=ss(.150,.175,u)*(1-ss(.24,.33,u));yay=.16*math.sin((u-.33)*70)*math.exp(-(u-.33)*16)*(u>.33)
        b.kur(ezme(g+yay));s.location=(0,-.8,z+2.4);boya(b,ss(.33,.80,u));sar=.35*math.exp(-max(0,u-.165)*40)*(u>.165)
        kamera(lerp(72,60,ss(.2,.9,u)),lerp(-.24,.14,u),lerp(.42,.66,ss(.2,.9,u)),(sar*math.sin(t*90),3,-4+sar*math.cos(t*77)));anc('iz1',(-3.1,7,0));anc('iz2',(3.1,7,0))
    return kare
def v2():
    """yavaş çekim: temas, kan yanlara itilir"""
    lens(34);fon();isik(2.0,1.);b=Blok();s=sopa();g_=np.random.default_rng(2);me=ALY(.24);R_=[]
    for i in range(150):k=int(g_.choice([0,1,2,3],p=[.34,.40,.12,.14]));R_.append((ob(me),k,g_.random(),g_.uniform(0,6.28,3)))
    def kare(u,t):
        g=ss(.22,.62,u);fn=ezme(g);b.kur(fn);s.location=(0,-.8,2.42+lerp(5,0,ss(0,.22,u))-3.2*g)
        for m,k,f,r in R_:
            p,rr,_=b.dam[k];x=lerp(-13,13,f)+.9*t*(1 if k%2==0 else -1)*.6;x=(x+13)%26-13;x=x+np.sign(x or 1)*g*3.0*math.exp(-(x/4.5)**2);i=int(np.argmin(np.abs(p[:,0]-x)));q=np.array([x,p[i,1]-rr*1.02,p[i,2]]);m.location=Vector(fn(q[None])[0]);m.rotation_euler=r+t*.5;m.scale=(1,)*3
        kamera(lerp(46,36,ss(0,.7,u)),lerp(.22,-.12,u),lerp(.20,.12,u),(0,0,-4.2));anc('orta',fn(np.array([[0,-.6,-5.6]]))[0]);anc('yan',fn(np.array([[4.6,-.8,-3.]]))[0])
    return kare
def v3():
    """yakın: kenardaki damar gerilir ve yırtılır"""
    lens(36);fon();isik(1.35,1.);b=[]
    nz=170;q=np.linspace(-1,1,nz);na=60;a=np.linspace(0,2*math.pi,na,endpoint=False);md=et('dv','#e0404a','#a81a2c','#ffb8a8',.55,.24,ic=.08,lek=.35,dam='#6e0818',dol=.35,dkal=.04,tb=.3,to=1.2,coat=1);mi=et('dvi','#ff8a80','#d84a50','#ffd0c4',.5,.3,ic=.12,lek=.4,tb=.2)
    PR=[]
    for s in(-1,1):
        for r0,mm in((4.3,md),(3.6,mi)):PR.append((s,r0,ob(mesh('d',np.zeros((nz*na,3)),izgara(nz,na,True)[:,::(1 if (r0>4)==(s>0) else -1)].copy(),mm))))
    g_=np.random.default_rng(8);tir=.9*np.sin(a*5+1)+.7*np.sin(a*9)+.5*np.sin(a*14+2);me=ALY(1.25);R_=[(ob(me),g_.random(),g_.uniform(0,6.28),g_.random()**.5,g_.uniform(0,6.28,3),g_.normal(0,1,3)) for _ in range(190)]
    n=210;P=np.stack([g_.uniform(-34,34,n)[:,None]+np.linspace(-15,15,16)[None],g_.uniform(7,16,n)[:,None]+.6*np.sin(np.linspace(0,7,16)[None]+g_.uniform(0,6,(n,1))),g_.uniform(-36,36,n)[:,None]+np.linspace(-1,1,16)[None]*g_.uniform(-5,5,(n,1))],-1);v,f=tupler(P,g_.uniform(.25,.7,n)[:,None]*(1-np.linspace(-1,1,16)**4*.92)[None],7);ob(mesh('kl',v,f,et('kl','#d98078','#a84a50','#ffd6c8',.4,.4,ic=.05,lek=.4,tb=.2)))
    def kare(u,t):
        ge=ss(.05,.40,u);y=ss(.40,.56,u)*(1);w=np.linspace(0,1,nz)
        for s,r0,o in PR:
            x1=y*5.0;xx=s*(x1+(tir[None]*.55*y*(1-w[:,None])**6)+w[:,None]*(34-0))
            in_=r0*(1-.34*ge*np.exp(-(w*34/7)**2)*(1-y))*(1+.22*y*np.exp(-(w*34/3)**2));rr=in_[:,None]*(1+.03*np.sin(t*5+w[:,None]*9));V_=np.stack([xx,rr*np.cos(a)[None],rr*np.sin(a)[None]+3.0*ge*(1-y*.5)*(1-np.exp(-(np.abs(xx)/12)**2))-1.5],-1);upd(o,V_.reshape(-1,3))
        for m,f_,b_,r,e,d in R_:
            x=((f_*68+t*9*(1-.6*y))%68)-34
            if y>.05 and abs(x)<x1_(y):
                k=(f_*7+t*.6)%1;p=np.array([d[0]*2,-2-abs(d[1])*3,d[2]*2])*1+np.array([d[0]*5,-6-abs(d[1])*5,d[2]*7-3])*k*y;s=min(1,(1-k)*4)
            else:
                rm=2.4*(1-.34*ge*math.exp(-(x/7)**2)*(1-y));z=3.0*ge*(1-y*.5)*(1-math.exp(-(x/12)**2))-1.5;p=np.array([x,r*rm*math.cos(b_),z+r*rm*math.sin(b_)]);s=1
            m.location=Vector(p);m.rotation_euler=e+t*np.array([.7,.5,.9]);m.scale=(s+1e-3,)*3
        kamera(lerp(62,50,ss(0,.6,u)),lerp(-.30,.22,u),.10,(0,0,-1));anc('yir',(0,-4.5,3.2));anc('dmr',(-11,-4,1))
    return kare
def x1_(y):return y*5.6
def v4():
    """sopa kalkar: orta soluk, iki yanda kan göllenir"""
    lens(34);fon();isik(2.0,1.);b=Blok();s=sopa();k=Kan(560)
    def kare(u,t):
        g=1-ss(.02,.20,u);yay=.12*math.sin((u-.2)*60)*math.exp(-(u-.2)*14)*(u>.2);fn=ezme(g+yay);b.kur(fn);s.location=(0,-.8,-.78+lerp(0,26,ss(.02,.28,u)));q=ss(.18,.86,u);boya(b,q);k.kare(ss(.16,.95,u),t,fn)
        kamera(lerp(40,52,ss(.1,.9,u)),lerp(-.16,.20,u),lerp(.16,.50,ss(.25,.9,u)),(0,lerp(0,1.5,u),lerp(-3.6,-3.6,u)));anc('sol',(-3.1,6,.1));anc('orta',(0,6,.1));anc('kan',(3.3,-1.2,-3.6))
    return kare
def v5():
    """makrofaj dökülen alyuvarları yutar"""
    lens(36);fon();isik(1.7,1.);g_=np.random.default_rng(4);h=.62;ge=np.arange(-19,19.01,h);X,Y,Z=np.meshgrid(ge,ge,ge,indexing='ij');P=np.stack([X,Y,Z],-1).astype(np.float32);mm=mat('mak','#b79ae6','#f2e8ff',.7,.30,ic=.07,camsi=True,alfa=.55,tane=.3,tolc=.9);mk=ob(bpy.data.meshes.new('mak'))
    g1=sum(np.sin(P@g_.normal(0,.42,3).astype(np.float32)+g_.uniform(0,6)) for _ in range(5))/5;g2=sum(np.sin(P@g_.normal(0,.42,3).astype(np.float32)+g_.uniform(0,6)) for _ in range(5))/5
    kv,kf=kure(1,5);cek=ob(mesh('cek',kv*(1+gur(kv,1.7,.16))[:,None]*[4.4,3.4,3.9],kf,et('cek','#5a38b0','#331a78','#c8b0ff',.6,.35,ic=.10,lek=.8,tb=.4,to=1.)),(1.5,1.5,-3));me=al_mesh(3.3);HD=[(np.array(p,float),g0) for p,g0 in(((-15,-4,9),.10),((13,-6,13),.32),((-10,-7,-14),.52))]
    AL=[(ob(me),p,g0,g_.uniform(0,6.28,3)) for p,g0 in HD];ED=[(ob(me),p,g_.uniform(0,6.28,3)) for p in sec(46,((-26,26),(-6,24),(-42,42)),7.5,lambda p:np.linalg.norm(p)>19)]
    n=150;Q=np.linspace(-1,1,18);P2=np.stack([g_.uniform(-34,34,n)[:,None]+Q*22,g_.uniform(18,34,n)[:,None]+1.2*np.sin(Q*5+g_.uniform(0,6,(n,1))),g_.uniform(-50,50,n)[:,None]+Q*g_.uniform(-7,7,(n,1))],-1);v,f=tupler(P2,g_.uniform(.35,1.0,n)[:,None]*(1-Q**4*.92)[None],7);ob(mesh('kl',v,f,et('kl','#c9706c','#8c3a44','#ffd6c8',.4,.4,ic=.05,lek=.4)))
    def kare(u,t):
        D=np.linalg.norm(P*np.array([1,1.05,1.],np.float32),axis=-1)-10.2+1.7*(g1*math.cos(t*.8)+g2*math.sin(t*.8))
        for o,p,g0,r in AL:
            q=ss(g0+.10,g0+.34,u);c_=p*(1-q)+p*.36*q;o.location=Vector(c_);o.rotation_euler=r+t*.3*(1-q);o.scale=(lerp(1,.72,q)*(1-ss(g0+.40,g0+.60,u)*.55),)*3
            uz=ss(g0-.06,g0+.10,u);yon=p/np.linalg.norm(p);B_=p*(.62+.55*uz) if q<.02 else c_+yon*(3.5*(1-q)+1);d=kaps_(P,yon*6,B_*uz+yon*6*(1-uz),4.5,3.4+1.2*q);D=smin_(D,d,3.2)
        v,f,_,_=marching_cubes(np.pad(D,1,constant_values=5.),0,spacing=(h,)*3);e=mk.data;mk.data=mesh('mak',v-19-h,f[:,::-1].copy(),mm);bpy.data.meshes.remove(e)
        for o,p,r in ED:o.location=Vector(p+.4*np.sin(t*.7+r));o.rotation_euler=r+t*.15
        cek.rotation_euler=(.2*t,.1*t,0);kamera(lerp(74,60,u),lerp(-.28,.24,u),.08,(0,0,0));anc('mak',(6,-9,1));anc('al',AL[0][0].location)
    return kare
from skimage.measure import marching_cubes
def kaps_(P,a,b,ra,rb):a,b=np.array(a,np.float32),np.array(b,np.float32);d=b-a;t=np.clip(((P-a)@d)/max(1e-3,float(d@d)),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def smin_(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
ASAMA=[(0,C('#c01f2a')),(.16,C('#5e1c56')),(.40,C('#6a2450')),(.52,C('#4f7a2c')),(.66,C('#6d8a2a')),(.76,C('#e0ac28')),(.86,C('#d8a030')),(.96,C('#9c6236'))]
def v6():
    """üstten: çizgiler renk değiştirir"""
    lens(34);fon();isik(2.1,1.);b=Blok();b.kur(lambda v:v)
    def kare(u,t):
        k=[a for a,_ in ASAMA];r=np.array([np.interp(u,k,[c_[j] for _,c_ in ASAMA]) for j in range(3)]);boya(b,1-.25*ss(.7,1,u),r,gen=1.0+.0*u);kamera(lerp(50,44,u),lerp(.26,-.20,u),lerp(.74,.92,u),(0,8,-1));anc('iz',(3.1,8,.1))
    return kare
def v7():
    """iz silinir, dokuda demir lekesi kalıp kaybolur"""
    lens(34);fon();isik(2.1,1.);b=Blok();b.kur(lambda v:v);g_=np.random.default_rng(6);sg=mesh('hs',*kure(.16,2),mat('hs','#a8602a','#ffc890',.6,.35,ic=.12));N_=[(ob(sg),np.array([(1 if i%2 else -1)*3.1+g_.normal(0,.8),-.6,g_.uniform(-6,-1.9)]),g_.random()) for i in range(120)]
    def kare(u,t):
        k=1-ss(.0,.62,u);boya(b,.72*k,C('#9c6236'))
        for o,p,f in N_:o.location=Vector(p);o.scale=(1-ss(f*.5,f*.5+.2,u)+1e-3,)*3
        kamera(lerp(46,66,ss(0,.9,u)),lerp(-.22,.18,u),lerp(.50,.36,u),(0,2,-4))
    return kare
exec(RUN)
