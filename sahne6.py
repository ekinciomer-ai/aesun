"""Bolum 6: kalp kur. Motor sahne.py + sahne2..5 yardimcilari, ayni arguman duzeni"""
import os
_d=os.path.dirname(os.path.abspath(__file__));exec(open(os.path.join(_d,'sahne5.py')).read().split('def m1():')[0])
c.transparent_max_bounces=48
_KL=os.path.join(_d,'kalp.npz')
KAN='#ff4a42';MOR='#6f7dff'
# --- dis kalp (cm; tepe asagi-saga, on taraf -y) ---
def boru(P,p,r):
    d=None
    for a,b in zip(p[:-1],p[1:]):q=kaps(P,a,b,r,r);d=q if d is None else np.minimum(d,q)
    return d
AOP=egri([(.1,-.1,2.8),(-.5,-.3,4.6),(-.75,-.1,6.4),(-.1,.5,7.9),(1.1,1.2,8.2),(2.0,2.0,7.2),(2.2,2.3,5.4)],15)
PUP=egri([(-.5,-1.9,2.4),(.25,-1.75,3.9),(1.1,-1.0,5.3),(2.3,.1,6.1),(4.2,.6,6.5)],10)
def dsdf(P):
    P=P.astype(np.float32);Q=P*np.array([1,1.14,1],np.float32);k={}
    k['v']=kaps(Q,(.65,.25,1.0),(2.05,-.55,-4.5),3.25,1.55);k['rv']=smn(elp(P,(-1.55,-1.05,.55),(2.95,2.35,3.0)),kaps(P,(-1.1,-1.0,.6),(1.25,-1.05,-4.0),2.45,1.25),1.0)
    at=np.minimum(elp(P,(-3.45,.4,4.0),(1.7,1.8,2.15)),elp(P,(1.6,1.5,4.2),(2.4,1.6,1.6)));at=smn(at,elp(P,(-2.2,-1.35,4.35),(1.25,.95,.95)),.4);k['at']=smn(at,elp(P,(3.0,-.55,3.75),(1.05,1.05,.75)),.4)
    ao=boru(P,AOP,.98);dl=[((-.55,.2,7.6),(-1.6,.0,9.9),.40),((.15,.6,8.1),(.05,.3,10.2),.32),((.9,1.1,8.3),(1.5,.9,10.2),.33)]
    for a,b,r in dl:ao=smn(ao,kaps(P,a,b,r,r),.25)
    pu=boru(P,PUP,.92);pu=smn(pu,kaps(P,(1.4,-.6,5.6),(-3.9,1.4,5.9),.68,.6),.3);vc=smn(kaps(P,(-3.25,.5,5.2),(-3.0,.4,9.9),.80,.76),kaps(P,(-3.3,.9,2.6),(-3.0,1.4,-2.4),.85,.85),.2);k['ao']=ao;k['pu']=pu;k['vc']=vc
    D=smn(k['v'],k['rv'],.35);D=smn(D,k['at'],.45);D=smn(D,ao,.22);D=smn(D,pu,.25);D=smn(D,vc,.3)
    ic=boru(P,np.r_[AOP[3:],[[2.2,2.4,3.]]],.80)
    for a,b,r in dl:b=np.array(b);ic=np.minimum(ic,kaps(P,a,b+(b-np.array(a))*.3,r*.62,r*.62))
    for a,b,r in(((-3.2,.5,6.2),(-2.9,.4,11),.62),(PUP[-3],PUP[-2],.68),(PUP[-2],PUP[-1],.68),(PUP[-1],2*PUP[-1]-PUP[-3],.68),((-1,.3,5.7),(-6,2.1,6.0),.46)):ic=np.minimum(ic,kaps(P,a,b,r,r))
    D=np.maximum(D,-ic);D=np.maximum(D,P[...,2]-9.3);D=np.maximum(np.maximum(D,P[...,0]-4.15*1.0-.55*(P[...,2]<5)*1.0),-(P[...,0]+5.2));return D,k
_dk=open(os.path.join(_d,'sahne3.py')).read();_dk=_dk[_dk.index('def dallar('):_dk.index('def trakea(')].replace('def dallar(','def dallar_d(').replace('(.33,0,.93),(.7,0,.92),(1,0,1),(1,.55,.83),(1,.88,.47),(1,1.0,.05)','(1,0,1),(1,.5,.80),(1,.8,.35),(1,.9,.03)');exec(_dk)
def vur(ph):
    """atim egrisi: 0..1 faz; (karincik,kulakcik) kasilma"""
    ph=ph%1;return ss(.18,.34,ph)*(1-ss(.46,.74,ph)),ss(.0,.10,ph)*(1-ss(.16,.30,ph))
def atis(v,s,a):
    """karinciklar burularak kisalir, kulakciklar buzulur"""
    z=v[:,2];w=1-ss_(z,1.6,4.2);wa=ss_(z,2.2,3.4)*(1-ss_(z,5.2,6.4));tp=np.clip((3-z)/9,0,1);ex=.35+tp*2.0;ey=-.1-tp*.6;k=1-.115*s*w-.10*a*wa*np.clip((np.abs(v[:,0])-1.6)/1.2,0,1)+.03*s*ss_(z,3.5,6);x=v[:,0]-ex;y=v[:,1]-ey;o=.16*s*w*tp;c_,s_=np.cos(o),np.sin(o)
    return np.c_[ex+k*(x*c_-y*s_),ey+k*(x*s_+y*c_),z+s*w*(.10+.75*tp)-.22*s*ss_(z,1,3)*(1-ss_(z,4,7))]
class Dis:
    def __init__(o,kor=True,klp=False):
        q=np.load(_KL);o.v=q['v'].astype(float);m=et('kalp','#ffffff','#ffffff','#ffb8a0',.55,.24,ic=.07,tb=.22,to=2.2,coat=1);n=m.node_tree;at=n.nodes.new('ShaderNodeVertexColor');at.layer_name='Col';P=n.nodes['P'];n.links.new(at.outputs[0],P.inputs['Base Color']);n.links.new(at.outputs[0],P.inputs['Emission Color']);o.m=m
        ms=[m];o.o=ob(mesh('kalp',o.v,q['f'],m,col=q['c']));o.c=q['c'];o.ay=[]
        if kor:
            for t_,(r1,r2,k_) in enumerate((('#ff4a34','#d01c1c','#ffd0b0'),('#5a78ff','#3448b8','#d0d8ff'))):
                i=np.flatnonzero(q['t']==t_);mm=et('kor%d'%t_,r1,r2,k_,.7,.2,ic=.22,lek=.6,tb=.08);ms.append(mm);d_,ay,G,_=dallar_d([(q['a'][j],q['b'][j],q['g'][j],q['r'][j]) for j in i],mm,7,.02);o.ay.append((d_,ay,G,mm))
        o.d=[klip(x,.12) for x in ms] if klp else []
        for d in o.d:
            for x in d.id_data.nodes:
                if x.type=='MAP_RANGE' and x.inputs[1].default_value<-1.2:x.inputs[1].default_value=-.42;x.inputs[4].default_value=1.3
        o.bk=None
    def kare(o,s,a,g=99):
        upd(o.o,atis(o.v,s,a))
        for d_,ay,G,_ in o.ay:
            if o.bk!=g:ay(np.clip((g-G)/.13,0,1));q=np.zeros(len(d_.data.vertices)*3,np.float32);d_.data.vertices.foreach_get('co',q);setattr(o,'h'+d_.name.replace('.',''),q.reshape(-1,3).astype(float))
            upd(d_,atis(getattr(o,'h'+d_.name.replace('.','')),s,a))
        o.bk=g
# --- kesit kalp: her karede yeniden orulen sdf ---
class Kes:
    def __init__(o,f,x=(-5.6,5.3),z=(-7.2,9.),h=.125,y1=4.4):
        o.f=f;o.h=h;o.g=[np.arange(*x,h),np.arange(-h*1.02,y1,h),np.arange(*z,h)];o.P=np.stack(np.meshgrid(*o.g,indexing='ij'),-1).astype(np.float32)
        o.m=mat('kes','#ffffff','#ffc4a8',.35,.27,ic=.11,attr=True,tane=.22,tolc=2.6);P=o.m.node_tree.nodes['P'];P.inputs['Coat Weight'].default_value=1;P.inputs['Coat Roughness'].default_value=.12;o.o=ob(mesh('kes',[(0,0,0),(1,0,0),(0,1,0)],[(0,1,2)],o.m));o.C=[np.array(linlin(q)) for q in('#e2655a','#7c1424','#c24a50','#c43a40','#ffd9a8')]
    def kare(o,renk=None,**k):
        D,ic,dis=o.f(o.P,**k);v,f,n,_=marching_cubes(np.pad(D,1,constant_values=1.),0,spacing=(o.h,)*3);v=(v-o.h+np.array([a[0] for a in o.g])).astype(np.float32);f=f[:,::-1].copy();_,ic,dis=o.f(v,**k)
        c1,c2,c3,c4,c5=o.C;kap=np.clip(1-(v[:,1]+.02)/.10,0,1)[:,None]*(ic>.02)[:,None];tel=.5+.5*np.sin((ic*17+1.2*np.sin(v[:,2]*2.1+v[:,0]*3)));ck=c1*(.62+.38*tel[:,None])+c4*(.38-.38*tel[:,None]);ye=np.exp(-(dis/.10)**2)[:,None]*.75;ck=ck*(1-ye)+c5*ye
        ii=np.exp(-np.maximum(ic,0)/.10)[:,None];tr=(.5+.5*np.sin(v[:,0]*8+2.2*np.sin(v[:,2]*3.1)+v[:,1]*6))**2;cd=c4*(1-ii)+(c2*(1-.45*tr[:,None])+c3*.45*tr[:,None])*ii;c=cd*(1-kap)+ck*kap
        if renk:c=renk(v,c,ic)
        old=o.o.data;o.o.data=mesh('kes',v,f,o.m,col=c);bpy.data.meshes.remove(old);return v
def tek(P,s=0.,a=0.,pap=0.):
    """tek karincikli taslak pompa"""
    V_=kaps(P,(.05,0,.6),(.55,0,-3.3),2.5-.62*s,1.2-.5*s);A_=elp(P,(-1.75,0,4.95),(2.0-.4*a,1.85-.3*a,1.55-.25*a));ic=np.minimum(smn(V_,kaps(P,(-1.5,0,2.0),(-1.6,0,4.2),1.12,1.12),.35),smn(A_,kaps(P,(-2.2,0,5.8),(-2.7,0,10),.85,.85),.5));ic=np.minimum(ic,smn(kaps(P,(1.35,0,1.4),(1.8,0,10),.86,.86),kaps(P,(1.55,0,4.3),(1.56,0,4.6),1.05,1.05),.3))
    dis=smn(kaps(P,(.1,.0,.6),(.65,0,-3.6),3.62-.12*s,2.15-.1*s),elp(P,(-1.75,0,4.95),(2.42-.35*a,2.25-.3*a,1.95-.2*a)),.6);dis=smn(dis,kaps(P,(-2.2,0,5.8),(-2.7,0,10),1.15,1.15),.4);dis=smn(dis,kaps(P,(1.35,0,1.4),(1.8,0,10),1.18,1.18),.35);D=np.maximum(dis,-ic)
    if pap>0:
        for p0,p1 in(((-2.0,1.0,-2.3),(-1.95,.62,-.55)),((1.3,1.1,-2.6),(-.05,.62,-.75))):p0,p1=np.array(p0),np.array(p1);D=smn(D,kaps(P,p0,p0+(p1-p0)*pap,.62*pap,.34*pap),.25)
    return np.maximum(np.maximum(D,-P[...,1]),P[...,2]-8.6),ic,dis
def dort(P,s=0.,a=0.,w=1.12,sep=99.):
    """dort odacik; sep: bolmenin ust sinir z'si, w: sol duvar"""
    R=kaps(P,(-2.65,0,1.1),(-.35,0,-3.1),1.55-.42*s,.75-.35*s);L=kaps(P,(1.35,0,1.0),(1.95,0,-3.7),1.45-.5*s,.75-.4*s);RA=elp(P,(-2.95,.1,4.45),(1.6-.3*a,1.6-.25*a,1.55-.25*a));LA=elp(P,(1.85,.1,4.4),(1.55-.3*a,1.5-.25*a,1.4-.25*a))
    rt=kaps(P,(-2.7,0,1.6),(-2.8,0,4.),.98,.98);lt=kaps(P,(1.5,0,1.6),(1.7,0,4.),.92,.92);sag=smn(np.minimum(smn(R,rt,.3),RA),kaps(P,(-3.2,.2,5.6),(-3.45,.2,10),.62,.62),.4);sol=smn(np.minimum(smn(L,lt,.3),LA),kaps(P,(3.0,.1,4.8),(6,.2,5.6),.42,.42),.3);ic=np.minimum(sag,sol)
    dis=smn(kaps(P,(-2.65,0,1.1),(-.35,0,-3.1),1.95-.1*s,1.15-.1*s),kaps(P,(1.35,0,1.0),(1.95,0,-3.7),1.45+w-.12*s,.75+w-.1*s),1.1);da=np.minimum(elp(P,(-2.95,.1,4.45),(1.95-.28*a,1.95-.2*a,1.9-.2*a)),elp(P,(1.85,.1,4.4),(1.9-.28*a,1.85-.2*a,1.75-.2*a)));da=smn(da,kaps(P,(-3.2,.2,5.6),(-3.45,.2,10),.86,.86),.3);da=smn(da,kaps(P,(3.0,.1,4.8),(6,.2,5.6),.62,.62),.3);da=np.minimum(da,elp(P,(-.5,.5,3.0),(2.2,1.3,1.0)));dis=smn(dis,da,.45)
    if sep<7:
        b=np.minimum(smn(R,L,3.2),smn(RA,LA,4.2));ic=np.minimum(ic,np.maximum(np.maximum(b,dis+.32),sep-P[...,2]))
    pi=np.minimum(boru(P,PV,.62),kaps(P,(-1.75,0,1.7),(-1.45,0,2.6),.70,.62));ai=np.minimum(boru(P,AV,.62),kaps(P,(.75,.3,1.6),(.35,.8,2.8),.66,.62));D=np.maximum(np.maximum(dis,-ic),-P[...,1]);D=np.maximum(D,-kaps(P,(-1.75,0,1.7),(-1.38,0,2.75),.70,.62));D=np.maximum(D,-kaps(P,(.75,.3,1.6),(.35,.8,2.8),.66,.62))
    ao=np.maximum(np.maximum(boru(P,AV,.84),-ai),1.1-P[...,1]*1.0-.0);ao=np.where(P[...,2]>5.6,np.maximum(np.maximum(boru(P,AV,.84),-ai),.95-P[...,1]),np.maximum(ao,2.4-P[...,2]));pu=np.maximum(np.maximum(boru(P,PV,.82),-pi),np.maximum(-P[...,1],2.2-P[...,2]));D=np.minimum(D,np.minimum(ao,pu))
    return np.maximum(D,P[...,2]-8.3),np.minimum(ic,np.minimum(pi,ai)),dis
PV=[(-1.45,0,2.5),(-.85,-.0,4.2),(.05,.0,5.7),(.75,.05,7.2),(1.1,.1,10)];AV=[(.35,.8,2.7),(-.15,1.1,4.2),(-.85,1.1,5.8),(-1.15,1.0,7.4),(-1.2,1.0,10)]
class Kapak:
    """iki yaprakli kapi: k=1 acik, 0 kapali, -1 ters donmus. yon=-1 asagi, +1 yukari acilir"""
    def __init__(o,c,R,yon=-1,m=None,uz=1.45):
        o.c,o.R,o.y,o.uz=np.array(c,float),R,yon,uz;o.n,o.k=16,14;m=m or et('kapak','#ffe2c4','#f0a890','#fff6e8',.8,.24,ic=.16,lek=1.2,tb=.15,to=3);o.fi=[np.linspace(math.pi/2+.02,math.pi+.06,o.n),np.linspace(math.pi/2-.02,-.06,o.n)];o.o=[]
        for _ in(0,1):x=ob(mesh('kp',np.zeros((o.n*o.k,3)),izgara(o.n,o.k),m));q=x.modifiers.new('k','SOLIDIFY');q.thickness=.13*R;q.offset=0;o.o.append(x)
    def uc(o,k,j):
        f=o.fi[j];x,y=np.cos(f)*o.R,np.sin(f)*o.R;sg=-1 if j==0 else 1;ka=np.stack([sg*.03+0*x,y*.97,o.y*(.42*o.R)*(1-.25*np.sin(f))],-1);ac=np.stack([x*.78+sg*.04,y*.84,o.y*o.uz*o.R*(.62+.42*np.sin(np.linspace(0,math.pi,o.n)))],-1);tr=np.stack([x*.50+sg*.10,y*.85,-o.y*o.R*(1.05-.1*np.sin(f))],-1);return ka*(1-k)+ac*k if k>=0 else ka*(1+k)-tr*k
    def tut(o,k,j,n):
        i=np.linspace(1,o.n-2,n).astype(int);f=o.fi[j][i];h=np.stack([np.cos(f)*o.R,np.sin(f)*o.R,0*f],-1);w=(.50+.5*((np.arange(n)*.618)%1))[:,None];return o.c+h*(1-w)+o.uc(k,j)[i]*w
    def kur(o,k,g=1):
        for j,x in enumerate(o.o):
            f=o.fi[j];h=np.stack([np.cos(f)*o.R*1.05,np.sin(f)*o.R*1.05,0*f],-1);t=h+(o.uc(k,j)-h)*g;b=(h+t)/2+np.array([0,0,o.y])*(.10*o.R if k>=0 else -.35*o.R)*(1-.5*max(k,0));w=np.linspace(0,1,o.k)[None,:,None];upd(x,(o.c+(1-w)**2*h[:,None]+2*w*(1-w)*b[:,None]+w*w*t[:,None]).reshape(-1,3))
            x.hide_render=bool(g<.02)
class Ip:
    """kiris ipleri"""
    def __init__(o,n,r=.045,m=None,k=9,ns=7):
        o.n,o.k,o.ns,o.r=n,k,ns,r;o.o=ob(mesh('ip',np.zeros((n*k*ns,3)),(izgara(k,ns,True)[None]+np.arange(n)[:,None,None]*k*ns).reshape(-1,4),m or mat('ip','#fff2dc','#ffffff',.8,.22,ic=.30)))
    def kur(o,A_,B_,g=1.,sar=0.):
        w=np.linspace(0,1,o.k)*max(g,1e-3);A_,B_=np.array(A_),np.array(B_);C_=A_[:,None]+(B_-A_)[:,None]*w[None,:,None];C_[...,2]-=sar*np.sin(w*math.pi)[None];C_[...,0]+=sar*.5*np.sin(w*math.pi*1.0)[None]*np.where(np.arange(o.n)%2,1,-1)[:,None];T_=B_-A_;T_/=np.linalg.norm(T_,axis=1)[:,None];X,Y=cerceve(T_);a=np.linspace(0,2*math.pi,o.ns,endpoint=False);r=o.r*(1.5-.5*np.sin(np.linspace(0,1,o.k)*math.pi))[None,:,None,None];upd(o.o,(C_[:,:,None]+r*(np.cos(a)[None,None,:,None]*X[:,None,None]+np.sin(a)[None,None,:,None]*Y[:,None,None])).reshape(-1,3));o.o.hide_render=bool(g<.02)
def adimla(f,t,T_,D_,pay=.42):
    """kapili akis: q<pay dolusta, q>pay atista ilerler"""
    n=math.floor(t/T_);ph=t/T_-n;q=(f+D_*(n+ph))%1;w=ss(pay-.05,pay+.05,q);dol=ss(.55,1.,ph);at=ss(.12,.45,ph);return (f+D_*(n+dol*(1-w)+at*w))%1
def sys_(ph):ph%=1;return ss(.05,.32,ph)*(1-ss(.52,.80,ph))
def acm(ph,yon):
    """giris kapisi dolusta, cikis kapisi atista acik"""
    ph%=1;a=ss(.06,.14,ph)*(1-ss(.44,.54,ph));return a if yon>0 else 1-ss(.0,.08,ph)*(1-ss(.52,.64,ph))
# === SAHNELER
def h1():
    """kalp asagidan yukari orulur, sonra atar"""
    lens(34);fon();isik(.62,.95);K_=Dis(True,True);toz=damla('toz','#ff7a5a',.05,1.4);ps=[(ob(toz),rng.uniform(0,6.28),rng.uniform(1.,2.2),rng.random()) for _ in range(90)]
    def kare(u,t):
        zc=lerp(-6.2,11,ss(-.10,.38,u));
        for d in K_.d:d.inputs[1].default_value=zc
        s,a=vur(max(0,t-2.0)/.84);k=ss(.26,.36,u);K_.kare(s*k,a*k)
        for o,b,r,f_ in ps:q=(f_+t*1.1)%1;rr=r*(1+q)*(.6+.9*ss(-7,0,zc));o.location=(lerp(2.6,0,ss(-6,3,zc))+rr*math.cos(b),rr*math.sin(b)-.5,zc-.4+1.2*q);o.scale=((1-q)*(1-ss(.30,.38,u))+1e-3,)*3
        d=lerp(22.5,31.5,ss(.05,.5,u));a_=lerp(-.55,.20,ss(0,1,u));h=lerp(-1.5,1.4,ss(.0,.42,u));bak((d*math.sin(a_),-d*math.cos(a_),h+lerp(2.5,1.8,u)),(.1,0,h))
    return kare
def h2():
    """tek hucre kendi basina seger; uc uca kilitlenince hepsi birlikte atar"""
    lens(36);fon();isik(1.35,.95);L_=9.4;g=[np.arange(-2.6,4.4,.13),np.arange(-2.3,2.4,.13),np.arange(-5.6,5.7,.13)];P=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype(np.float32);ME=[]
    for y in(1,-1):
        D=np.maximum(kaps(P,(0,0,-6),(0,0,6),1.5,1.5),np.abs(P[...,2])-L_/2);D=smn(D,elp(P,(0,0,0),(1.72,1.72,2.7)),.6);D=smn(D,kaps(P,(0,0,-1.2*y),(3.3,.2,2.2*y),.95,.80),.8);v,f,_,_=marching_cubes(np.pad(D,1,constant_values=1.),0,spacing=(.13,)*3);v=v-.13+np.array([a[0] for a in g]);c1,c2,c3=[np.array(linlin(q)) for q in('#ff8a78','#a81c30','#ffd2bc')];ko=v[:,0]>1.55;l=np.where(ko,v[:,2]*.7+v[:,0]*.75*y,v[:,2]);w=(.5+.5*np.sin(l*7.4+.25*np.sin(v[:,0]*3+v[:,1]*2)))[:,None];n_=np.clip(.5+gur(v,.8),0,1)[:,None];c=c1*w+c2*(1-w);c=c*(1-.25*n_)+c3*.25*n_;v[:,:2]*=(1+.022*(w-.5));ME.append((v,f[:,::-1].copy(),c))
    m=mat('hc','#ffffff','#ffd0bc',.7,.26,ic=.09,attr=True,tane=.10,tolc=2.5);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=.8;mm=[mesh('hc',*q[:2],m,col=q[2]) for q in ME];a=np.linspace(0,2*math.pi,72,endpoint=False);r=np.linspace(.01,1.62,14);dv=np.array([(q*math.cos(b),q*math.sin(b),.20*math.sin(q*5+b*3)*min(1,q)+.10*math.sin(b*7)) for q in r for b in a]);dm=mesh('disk',dv,izgara(14,72,True),mat('disk',ALT_,'#fff4c4',.9,.25,ic=.75))
    HU=[];X_=3.45
    for i in range(-3,4):
        for j in range(-3,4):
            for k in(0,1):
                c=np.array([i*X_+k*1.7,k*4.2,(j+(.5 if i%2 else 0)+.27*k)*L_]);ilk=(i==0 and j==0 and k==0);o=ob(mm[(i+j)%2],c);dk=ob(dm);q=rng.normal(0,1,3);r_=np.hypot(c[0],c[2]);HU.append((o,dk,c,ilk,np.array([np.sign(c[0]+.01)*rng.uniform(8,16),rng.uniform(0,8),np.sign(c[2]+.01)*rng.uniform(10,22)]),rng.random(),.46+.0040*r_+.03*rng.random(),q))
    def kas(ph):ph%=1;return ss(0,.16,ph)*(1-ss(.26,.62,ph))
    def kare(u,t):
        bir=ss(.62,.68,u)
        for o,dk,c,ilk,uz,f_,b,q in HU:
            g=1. if ilk else ss(b-.10,b+.04,u);s=lerp(kas(t/.92 if ilk else t/.8+f_),kas(t/.92),bir);kz=1-.125*s;kx=1+.07*s;p=c*[1,1,lerp(1,kz,bir)]*[lerp(1,1+.02*s,bir),1,1]+uz*(1-g);o.location=Vector(p);o.scale=(kx,kx,kz);o.rotation_euler=Vector(q*.5*(1-g));o.hide_render=bool(g<=0)
            e=ss(b+.03,b+.09,u);dk.location=Vector(p+np.array([0,0,L_/2*kz]));dk.scale=(kx*(e+1e-3),kx*(e+1e-3),1.*(e+1e-3))
        m.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.09+.26*bir*kas(t/.92)
        z=ss(.38,.66,u);d=lerp(21,50,z);a_=lerp(-.55,.42,u);bak((d*math.sin(a_),-d*math.cos(a_),lerp(4,13,z)),(lerp(.6,0,z),0,0),roll=.16*z);anc('hc',(1.3,-1.,2.6));anc('disk',(X_*1.0+.2,-1.5,0))
    return kare
def h3():
    """kas yapragi sarilip kese olur; lifler sarmala doner; havlu gibi sikilir"""
    lens(36);fon();isik(1.45,.95);ZA,ZU=-10.,6.5;rz=lambda z:6.1*np.sqrt(np.clip(1-((z-2.2)/12.4)**2,.0,1))*np.clip((z-ZA+.02)/.9,0,1)**.45+.05
    ns,nz=130,90;s=sk_=np.linspace(-math.pi,math.pi,ns);z=np.linspace(ZA,ZU,nz);S_,Z=np.meshgrid(s,z,indexing='ij');q=izgara(ns,nz);mi=et('ic','#8c1828','#5e0c1a','#ff9c88',.35,.34,ic=.06,lek=.3,tb=.4,to=1.2);md=et('ara','#8e1826','#66101c','#ff8c78',.3,.36,ic=.05,lek=.3,tb=.3,to=1);oi=ob(mesh('i',np.zeros((ns*nz,3)),q,mi));od=ob(mesh('d',np.zeros((ns*nz,3)),q[:,::-1].copy(),md));ok=ob(mesh('k',np.zeros((ns*7,3)),izgara(ns,7),et('kn','#e8685c','#b83040','#ffc8b0',.4,.3,ic=.10,lek=.8,tb=.2,to=3)))
    KT=[]
    for kt,(dr,n,yn,m_) in enumerate(((.28,1500,1,et('l0','#e8483f','#b51f2c','#ffb89c',.7,.25,ic=.10,lek=.45,tb=.1,to=3)),(.34,520,1,et('l1','#ff8a70','#dc4a42','#ffd8c0',.7,.25,ic=.12,lek=.45,tb=.1,to=3)),(-1.18,900,-1,et('l2','#c23844','#8c1a2c','#ff9c90',.5,.3,ic=.08,lek=.45,tb=.1,to=3)))):
        zz=rng.uniform(0,1,n*3);zz=ZA+(ZU-ZA)*zz;kb=rng.random(n*3)<rz(zz)/6.2;zz=zz[kb][:n];n=len(zz);ss0=rng.uniform(-math.pi,math.pi,n);bo=rng.uniform(3.2,5.4,n);w=np.linspace(-.5,.5,11);a6=np.linspace(0,2*math.pi,6,endpoint=False);ra=.20*np.sqrt(np.clip(1-(2*w)**4,0,1))+.004;o=ob(mesh('lif',np.zeros((n*66,3)),(izgara(11,6,True)[None]+np.arange(n)[:,None,None]*66).reshape(-1,4),m_));KT.append((o,dr,yn,zz,ss0,bo,w,a6,ra))
    al=al_mesh(.62);PS=[(ob(al),rng.uniform(0,6.28),rng.random()**.5,rng.random(),rng.uniform(0,6.28,3)) for _ in range(150)]
    def yer(s,z,d,g,tw,sk):
        r=rz(z);ro=(r+d)*(1-sk*.17*np.clip((ZU+1-z)/6,0,1));zt=z+sk*1.5*np.clip((ZU-z)/16,0,1);s2=s+tw*np.clip((ZU-z)/16,0,1);k=max(g,1e-3);x=(r+0*d)/k*np.sin(s*k)*(1-g)+ro*np.sin(s2)*g;y=((-(r)/k*np.cos(s*k)+r/k*1.0-6.0-d)*(1-g)+(-ro*np.cos(s2))*g);return np.stack([x,y,zt],-1)
    def yer2(s,z,d,g,tw,sk):
        """egrilik g ile sarma: acilim sabit yay uzunlugu"""
        r=rz(z)*(1-sk*.17*np.clip((ZU+1-z)/6,0,1));k=max(g,2e-2);zt=z+sk*1.5*np.clip((ZU-z)/16,0,1);an=s*k+tw*np.clip((ZU-z)/16,0,1);R_=r/k;return np.stack([(R_+d)*np.sin(an),R_-r*g-6*(1-g)-(R_+d)*np.cos(an),zt],-1)
    def kare(u,t):
        g=ss(.04,.36,u);sp=ss(.40,.60,u);sk=0.
        if u>.60:ph=((t-.60*8.3)/1.30);sk=(ss(0,.42,ph%1)*(1-ss(.60,1,ph%1)))
        tw=1.15*sk;f_=lambda s,z,d:yer2(s,z,d,g,tw,sk)
        upd(oi,f_(S_,Z,-1.0*np.clip((Z-ZA)/1.5,0,1)).reshape(-1,3));upd(od,f_(S_,Z,.10+0*Z).reshape(-1,3));w=np.linspace(0,1,7);upd(ok,np.stack([f_(sk_,0*sk_+ZU+.35*math.sin(q*math.pi),0*sk_-1.0+1.1*q) for q in w],1).reshape(-1,3))
        for o,dr,yn,zz,s0,bo,w,a6,ra in KT:
            te=yn*lerp(.10,.98,sp);z=zz[:,None]+w[None]*bo[:,None]*math.cos(te);z=np.clip(z,ZA+.3,ZU-.05);r=np.maximum(rz(z),.7);s=s0[:,None]+np.cumsum(np.gradient(w)[None]*bo[:,None]*math.sin(te)/r,1)-bo[:,None]*math.sin(te)/r*.5
            if g<.97:s=np.clip(s,-math.pi,math.pi)
            rr=ra[None,:,None];sf=s[...,None]+rr*np.cos(a6)*math.cos(te)/r[...,None];zf=z[...,None]-rr*np.cos(a6)*math.sin(te);df=dr*np.clip((z[...,None]-ZA)/1.5,.12,1)+rr*np.sin(a6);upd(o,f_(sf,zf,df).reshape(-1,3))
        for o,b,r,f0,e in PS:
            q=(f0+t*.77)%1;zz=lerp(-3,19,q);rr=r*lerp(3.4,2.6,q)*(1 if zz<7 else 1+.12*(zz-7));o.location=(rr*math.cos(b+t*.8),rr*math.sin(b+t*.8),zz);o.rotation_euler=e+t*1.5;o.scale=(ss(.60,.68,u)*min(1,q*6,(1-q)*4)+1e-3,)*3
        y=ss(.05,.40,u);d=lerp(86,46,y);e=lerp(.10,.42,y);a_=lerp(-.35,.28,u);bak((d*math.sin(a_)*math.cos(e),-d*math.cos(a_)*math.cos(e),d*math.sin(e)),(0,0,lerp(-1.5,0,ss(.55,.7,u))));anc('lif',f_(np.array([-.35]),np.array([-1.]),np.array([.5]))[0])
    return kare
YOL1=egri([(-2.6,0,9.5),(-2.1,0,6.2),(-1.65,0,4.4),(-1.4,0,2.4),(-1.0,0,0),(.2,0,-2.7),(1.0,0,-1.0),(1.4,0,1.8),(1.6,0,4.4),(1.8,0,9.5)],240)
def kanli(n,yol_,r=.30,gen=None,renk=None):
    al=al_mesh(r) if not renk else mesh('al',rbc(12,28)[0]/R0*r,rbc(12,28)[1],mat('al2',renk,'#d8dcff',.7,.3,ic=.16));N_=len(yol_);T_=np.gradient(yol_,axis=0);T_/=np.linalg.norm(T_,axis=1)[:,None];X=np.cross(T_,[0,1,0]);X/=np.linalg.norm(X,axis=1)[:,None];gen=np.ones(N_) if gen is None else gen;R=[]
    for i in range(n):R.append((ob(al),(i+rng.random())/n,rng.uniform(-1,1),rng.uniform(-.35,.9),rng.uniform(0,6.28,3)))
    def yer(q,x,y):i=min(N_-1,int(q*(N_-1)));return yol(yol_,q)+X[i]*x*gen[i]+np.array([0,y*gen[i]*.8,0])
    return R,yer
def gen1():q=np.linspace(0,1,240);z=YOL1[:,2];return np.where(z>3.6,.62,np.where((z>1.9),.62,.62+1.15*np.clip((1.9-z)/2.2,0,1)*(1-.45*np.clip((-z-1.5)/2,0,1))))
def h4():
    """kapisiz pompa kani geri kacirir; tek yonlu kapilar"""
    lens(36);fon();isik(.66,.95);K_=Kes(tek);G1=Kapak((-1.55,0,3.05),1.12,-1);G2=Kapak((1.52,0,4.0),.90,1,uz=1.25);R,yer=kanli(230,YOL1,.33,gen1());T_=.95
    def kare(u,t):
        g=ss(.46,.60,u);ph=t/T_;s=sys_(ph);K_.kare(s=.85*s,a=.6*ss(.72,.95,ph%1)*(1-ss(.0,.08,ph%1)))
        k1=acm(ph,-1);k2=acm(ph,1);G1.kur(k1,g);G2.kur(k2,g);kp=ss(.52,.62,u)
        for o,f_,x,y,e in R:
            q0=f_+.055*math.sin(2*math.pi*(ph-.06))*math.sin(min(1,max(0,f_))*math.pi)**.3;q0=max(.001,min(.999,q0));q1=adimla(f_,max(0,t-.52*6.4),T_,.17,.36) if kp>0 else q0
            p=yer(q0,x,y) if kp<=0 else (yer(q1,x,y) if abs(q1-q0)>.4 else yer(q0+(q1-q0)*kp,x,y));q=q0 if kp<=0 else q1;p=p*1.
            if p[2]<2:p=np.array([p[0]*(1-.18*s),p[1],p[2]*(1-.10*s)])
            o.location=Vector(p);o.rotation_euler=e+t*1.2+q*9;o.scale=(min(1,q*12,(1-q)*12)+1e-3,)*3
        d=lerp(29,24.5,ss(.36,.62,u));a_=lerp(-.22,.16,u);h=lerp(1.4,2.2,ss(.36,.62,u));bak((d*math.sin(a_),-d*math.cos(a_),h+2.2),(0,0,h));anc('g1',(-1.55,-.1,2.7));anc('g2',(1.55,-.1,4.4))
    return kare
def h5():
    """basinc kapiyi ters cevirir; ipler tutar"""
    lens(36);fon();isik(.66,.95);K_=Kes(tek,x=(-4.8,4.6),z=(-5.5,8.2),h=.105);G1=Kapak((-1.55,0,3.05),1.12,-1);G2=Kapak((1.52,0,4.0),.90,1,uz=1.25);N_=9;I=[Ip(N_,.042) for _ in(0,1)];pt=[np.array([-1.95,.40,-.45]),np.array([-.25,.40,-.65])];pm=et('pm','#ff8a74','#d8463e','#ffd6c4',.7,.25,ic=.14,lek=.7,tb=.12,to=3);PM=[tup(egri([b_,(np.array(b_)+p)/2+[0,.05,0],p],30),np.linspace(.62,.24,30),pm,14) for p,b_ in zip(pt,((-1.45,.95,-1.9),(.25,1.2,-2.9)))];R,yer=kanli(120,YOL1,.30,gen1());R=[q for q in R if .30<q[1]<.62 and rng.random()<.55];al=al_mesh(.27);KC=[(ob(al),rng.random(),rng.uniform(-1,1),rng.uniform(0,.9),rng.uniform(0,6.28,3)) for _ in range(70)]
    def kare(u,t):
        bs=ss(.10,.26,u)*(1-ss(.46,.56,u));pg=ss(.44,.60,u);ig=ss(.54,.70,u);v2=ss(.74,.80,u)+.12*math.sin(t*9)*ss(.80,.84,u)
        k=-1.0*ss(.14,.26,u)*(1-ss(.47,.60,u));k+= .10*math.sin(t*17)*float(k<-.6);k=k+ .55*ss(.55,.64,u)*(1-ss(.70,.76,u));s=max(bs,ss(.70,.80,u));K_.kare(s=.8*s);G1.kur(k);G2.kur(ss(.72,.80,u)*.9)
        for x in PM:x.data.bevel_factor_end=max(.004,float(pg));x.hide_render=bool(pg<.01)
        for j in(0,1):
            tp=G1.tut(k,j,N_);b=pt[j]*pg+np.array([pt[j][0],1.0,-2.3])*(1-pg);A_=b+np.c_[.16*np.cos(np.arange(N_)*2.4),.10*np.sin(np.arange(N_)*2.4),0*np.arange(N_)];I[j].kur(A_,tp,float(ig),.30*(1-ss(.70,.76,u)))
        for i,(o,f_,x,y,e) in enumerate(R):p=yer(f_,x,y)+.12*np.sin(t*3+e);p=np.array([p[0]*(1-.17*s),p[1],p[2]*(1-.10*s)]);o.location=Vector(p);o.rotation_euler=e+t
        for o,f_,x,y,e in KC:q=(f_+t*1.25)%1;o.location=(-1.55+x*lerp(1.1,.55,min(1,q*2)) *(1 if q<.6 else 1+q),y,lerp(-.8,6.0,q));o.rotation_euler=e+t*3;o.scale=(float(ss(.17,.22,u)*(1-ss(.44,.50,u)))*min(1,q*6,(1-q)*5)+1e-3,)*3
        z=ss(.42,.62,u);d=lerp(15.5,19,z);a_=lerp(-.30,.18,u);h=lerp(2.7,1.5,z);bak((-1.1+d*math.sin(a_),-d*math.cos(a_),h+lerp(.6,2.0,z)),(-1.0,0,h));anc('ip',(G1.c+G1.uc(k,1)[8]+pt[1])/2);anc('pap',pt[0]+[0,-.3,-.6]);anc('kp',(-1.55,-.2,3.9))
    return kare
YSAG=egri([(-3.45,.1,9.2),(-3.2,.1,6.),(-2.8,0,3.6),(-2.55,0,1.4),(-1.5,0,-1.6),(-1.5,0,.6),(-1.55,0,2.4),(-.85,0,4.2),(.05,0,5.7),(.75,0,7.2),(.95,0,9.4)],240)
YSOL=egri([(5.8,.1,5.6),(3.4,.1,4.9),(1.9,0,4.2),(1.6,0,1.6),(1.7,0,-2.4),(1.0,.1,-.4),(.6,.6,2.2),(-.1,.95,4.2),(-.85,.95,5.8),(-1.15,.9,7.4),(-1.2,.9,9.4)],240)
def gen4(Y):z=Y[:,2];q=np.linspace(0,1,240);return np.where(q<.2,.38,np.where(q<.62,.62,.34))
class Dort:
    def __init__(o,ip=True,h=.125):
        o.K=Kes(dort,x=(-5.4,5.4),z=(-6.3,8.6),h=h,y1=3.6);o.a=Kapak((-2.75,0,2.85),1.0,-1,uz=1.25);o.b=Kapak((1.6,0,2.85),.94,-1,uz=1.25);o.g=[];o.tp=[(-3.0,.5,-.4),(-1.9,.5,-.7),(1.2,.45,-.9),(2.1,.45,-.9)]
        o.pm=et('pm','#d8504a','#a82434','#ffb8a4',.5,.28,ic=.10,lek=.6,tb=.1);o.i=[Ip(6,.026) for _ in range(4)] if ip else []
        if ip:
            for p,k in zip(o.tp,((-3.4,.9,-.5),(-1.5,.9,-2.2),(1.0,1.0,-2.6),(2.4,1.0,-2.6))):tup(np.array([k,(np.array(k)+p)/2+[0,.05,0],p]),[.34,.28,.16],o.pm,12)
    def kare(o,s,a=0,kap=None,renk=None,**k):
        o.K.kare(s=s,a=a,renk=renk,**k);kp=(1-ss(.05,.25,s)) if kap is None else kap;o.a.kur(kp);o.b.kur(kp)
        for j,i in enumerate(o.i):q=(o.a,o.a,o.b,o.b)[j];tp=q.tut(kp,j%2,6);i.kur(np.array(o.tp[j])+np.c_[.07*np.cos(np.arange(6)*2.4),.05*np.sin(np.arange(6)*2.4),np.zeros(6)],tp,1.,.12*kp)
def h6():
    """temiz ve kirli kan karisir; ortadan duvar yukselir, iki pompa"""
    lens(36);fon();isik(.66,.95);K_=Dort();T_=.95;R1,y1=kanli(120,YSAG,.27,gen4(YSAG),MOR);R2,y2=kanli(120,YSOL,.27,gen4(YSOL));
    M_=[];g_=np.random.default_rng(3)
    for R,y,s in((R1,y1,0),(R2,y2,1)):
        for q in R:
            while 1:
                p=np.array([g_.uniform(-3.6,3.),g_.uniform(.0,.9),g_.uniform(-3.4,5.4)]);d,ic,_=dort(p[None].astype(np.float32),sep=-9)
                if ic[0]<-.35:break
            M_.append((q,y,p,g_.uniform(0,6.28)))
    def kare(u,t):
        g=ss(.40,.58,u);sep=lerp(-5.,6.9,ss(.40,.60,u));ph=t/T_;s=sys_(ph);K_.kare(.8*s,.5*ss(.75,.95,ph%1),sep=sep if u<.61 else 99,kap=acm(ph,-1))
        for (o,f_,x,y,e),yr,p,b in M_:
            c=np.array([math.sin(t*1.5+b),.0,math.cos(t*1.3+b)])*.55;a=p+c;a[0]=a[0]*(1-.1*s);q=adimla(f_,t,T_,.15,.46);k=ss(.36,.52,u) ;o.location=Vector(a*(1-k)+yr(q,x,y)*k);o.rotation_euler=e+t*1.1;o.scale=(lerp(1,min(1,q*12,(1-q)*12),k)+1e-3,)*3
        z=ss(.3,.66,u);d=lerp(23,28,z);a_=lerp(-.24,.16,u);h=lerp(.8,1.3,z);bak((d*math.sin(a_),-d*math.cos(a_),h+2.),(-.05,0,h));anc('sep',(-.35,-.05,-.4));anc('akc',(.95,.0,7.9));anc('vuc',(-1.2,.6,7.9));anc('tem',(1.8,0,-1));anc('kir',(-2.4,0,.5))
    return kare
def h7():
    """kisa akciger turu, uzun beden turu; sonra kalbe yaklas: sol duvar kalinlasir"""
    lens(34);fon(1600);O_=np.array([.018,-.035,1.265])*100;gunes((.45,.75,-.62),2.2,(1,.95,.88),15);gunes((-.9,.35,.30),1.1,(1,.55,.50),20);gunes((.25,-.8,-.5),1.0,(1,.75,.65),20);gunes((.8,.5,.35),.5,(.55,.62,1),20)
    ins=ob(mesh('insan',V['iv']*100-O_,V['if'],mat('insan','#1b3a63','#9fd0ff',1.0,.4,ic=.03,camsi=True,alfa=.08)));K_=Dort();ma=mat('at','#ff3a35','#ffc0a8',.7,.3,ic=.8);mt=mat('to','#5a78ff','#d0d8ff',.7,.3,ic=.7);T1=[];T2=[]
    c=lambda p:np.array(p,float)*100-O_
    for sg in(-1,1):
        T1+=[tup(egri([c((.01,-.05,1.30)),c((sg*.05,-.05,1.35)),c((sg*.10,-.03,1.33)),c((sg*.115,-.03,1.25))],50),np.linspace(1.1,.7,50),mt,8),tup(egri([c((sg*.115,-.03,1.25)),c((sg*.10,-.03,1.19)),c((sg*.06,-.04,1.20)),c((.018,-.04,1.26))],50),np.linspace(.7,1.1,50),ma,8)]
        T2+=[tup(egri([c((.015,-.02,1.28)),c((.015,.02,1.12)),c((.015,.02,.98)),c((sg*.07,0,.90)),c((sg*.105,0,.72)),c((sg*.112,.005,.5)),c((sg*.12,.015,.3)),c((sg*.125,.01,.08))],120),np.linspace(1.3,.7,120),ma,8)]
        T2+=[tup(egri([c((sg*.140,.012,.08)),c((sg*.142,.02,.3)),c((sg*.134,.01,.5)),c((sg*.128,.005,.72)),c((sg*.09,.005,.90)),c((-.02,.02,.98)),c((-.022,.02,1.12)),c((-.02,0,1.25))],120),np.linspace(.7,1.3,120),mt,8)]
    sr=mat('iz','#fff0a8','#ffffff',1,.3,ic=2.);kb=mesh('iz',*kure(1,3),sr);P1=np.r_[egri([c((.01,-.05,1.30)),c((.05,-.05,1.35)),c((.10,-.03,1.33)),c((.115,-.03,1.25))],50),egri([c((.115,-.03,1.25)),c((.10,-.03,1.19)),c((.06,-.04,1.20)),c((.018,-.04,1.26))],50)]
    P2=np.r_[egri([c((.015,-.02,1.28)),c((.015,.02,1.12)),c((.015,.02,.98)),c((.07,0,.90)),c((.105,0,.72)),c((.112,.005,.5)),c((.12,.015,.3)),c((.125,.01,.08))],120),egri([c((.140,.012,.08)),c((.142,.02,.3)),c((.134,.01,.5)),c((.128,.005,.72)),c((.09,.005,.90)),c((-.02,.02,.98)),c((-.022,.02,1.12)),c((-.02,0,1.25))],120)]
    hz=[1.];IZ=[(ob(kb),P1*[s,1,1] if s<0 else P1,i) for s in(1,-1) for i in range(5)]+[(ob(kb),P2*[s,1,1] if s<0 else P2,i) for s in(1,-1) for i in range(12)]
    kv,kf=kure(1,4);gl=ob(mesh('gl',kv*[5.2,4.5,6.8],kf,mat('gl','#ff3a3a','#ffb0a0',.9,.3,ic=.9)))
    R1,y1=kanli(80,YSAG,.27,gen4(YSAG),MOR);R2,y2=kanli(80,YSOL,.27,gen4(YSOL))
    def kare(u,t):
        z=ss(.40,.66,u);g1=ss(.02,.12,u);g2=ss(.10,.36,u)
        for i,o in enumerate(T1):o.data.bevel_factor_end=max(.004,ss(0,.5,g1) if i%2==0 else ss(.5,1,g1));o.hide_render=bool(z>.72)
        for i,o in enumerate(T2):o.data.bevel_factor_end=max(.004,ss(0,.5,g2) if i%2==0 else ss(.5,1,g2));o.hide_render=bool(z>.72)
        for j,(o,p,i) in enumerate(IZ):
            q=(t*(1.15 if len(p)==100 else .33)-i*(.045 if len(p)==100 else .014))%1;v_=float(q<(g1 if len(p)==100 else g2));o.location=Vector(yol(p,q));o.scale=((1.0 if len(p)==100 else 1.35)*(1-i/14)*v_*(1-ss(.3,.6,z))+1e-3,)*3
        gl.scale=((1+.06*math.sin(t*7))*(1-ss(.45,.62,z))+1e-3,)*3;ins.data.materials[0].node_tree.nodes['GEN'].inputs[1].default_value=1-ss(.45,.8,z);ins.hide_render=bool(z>=.8)
        yakin=z>.40;ph=t/.95;s=sys_(ph);w=lerp(.42,1.16,ss(.66,.84,u));gor=float(ss(.5,.65,z))
        for o in [K_.K.o]+K_.a.o+K_.b.o+[i.o for i in K_.i]:o.hide_render=not yakin
        if yakin:
            def rk(v,c,ic):
                k=ss_(v[:,0]-.35*(v[:,2]+0)*0,1.6,3.0)*(1-ss_(v[:,2],2.2,2.9))*(ic>.03)*.55*ss(.64,.70,u)*(1-ss(.90,1,u));return c*(1-k[:,None])+np.array(linlin(ALT_))*1.1*k[:,None]
            K_.kare(.8*s,0,w=w,kap=acm(ph,-1),renk=rk)
        for R,yr in((R1,y1),(R2,y2)):
            for o,f_,x,y,e in R:q=adimla(f_,t,.95,.15,.46);o.location=Vector(yr(q,x,y));o.rotation_euler=e+t;o.scale=(gor*min(1,q*12,(1-q)*12)+1e-3,)*3
        d=math.exp(lerp(math.log(330),math.log(28),z));h=lerp(np.array([0,0,-38.]),np.array([0,0,1.2]),1-(1-z)**1.0 if z>0 else 0);h=np.array([0,0,1.2-39.2*((d-28)/302)]);a_=lerp(-.22,.14,u);bak((h[0]+d*math.sin(a_),-d*math.cos(a_),h[2]+d*.07),h);anc('akc',c((.115,-.03,1.29)));anc('vuc',c((.13,0,.30)));anc('duv',(3.45,-.05,-.2))
    return kare
def h8():
    """hepsi ayni anda sikarsa dolmaz; kivilcim ustte baslar, dugumde bekler, sonra alta iner"""
    lens(36);fon();isik(.66,.85);K_=Dort();SA=np.array([-3.9,.1,5.6]);AVN=np.array([-.75,.0,3.0]);sr=et('sin','#ffd23c','#ffb020','#fff6c8',.9,.2,ic=.5,lek=1.,tb=.05)
    kv,kf=kure(1,4);sa=ob(mesh('sa',kv*[.30,.22,.42],kf,sr),SA+[0,-.18,0]);av=ob(mesh('av',kv*[.27,.22,.27],kf,sr),AVN+[0,-.12,0]);hl=mat('hal',ALT_,'#fff4c0',1.2,.3,ic=1.2,camsi=True,alfa=.02);h1_=ob(mesh('hs',kv,kf,hl),sa.location);h2_=ob(mesh('ha',kv,kf,hl),av.location)
    # demet + purkinje: kesit yuzunde
    y=-.07;def_=[]
    B=egri([(AVN[0],y,AVN[2]),(-.62,y,2.0),(-.45,y,.6),(.05,y,-.6)],26);sg=[];L0=[0.]
    def ekle(P_,g0,r0,r1):
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))];r=np.linspace(r0,r1,len(P_))
        for i in range(len(P_)-1):sg.append((P_[i],P_[i+1],g0+L[i],r[i]))
        return g0+L[-1],L
    e,_=ekle(B,0,.10,.09);SB=egri([B[-1],(.30,y,-2.4),(1.0,y,-4.35),(2.1,y,-4.95),(3.0,y,-3.6),(3.35,y,-1.2),(3.35,y,.8),(3.1,y,1.9)],80);RB=egri([(-.45,y,.6),(-.25,y,-1.2),(-.05,y,-2.6),(-.35,y,-3.95),(-1.25,y,-3.05),(-2.35,y,-1.6),(-3.55,y,.1),(-4.35,y,1.5)],80)
    for P_,g0 in((SB,e),(RB,e-1.3)):
        _,L=ekle(P_,g0,.085,.045);yn=1
        for i in range(8,78,4):
            yn=-yn;T__=P_[i+1]-P_[i-1];T__/=np.linalg.norm(T__);N__=np.array([-T__[2],0,T__[0]])*yn;q=[P_[i]];b=(.55 if P_ is SB else .20)*rng.uniform(.7,1.2);
            for k in range(5):q.append(q[-1]+(T__*.75+N__*.75)*b/5+rng.normal(0,.012,3)*[1,0,1])
            ekle(np.array(q),g0+L[i],.04,.018)
    d0,ay0,G,_=dallar(sg,mat('p0','#c89a50','#fff0c8',.4,.3,ic=.10),6,.015);ay0(np.ones(len(G)));d1,ay1,_,_=dallar([(a+[0,-.03,0],b+[0,-.03,0],g,r*1.35) for a,b,g,r in sg],mat('p1',ALT_,'#fff8d0',.8,.2,ic=1.5),6,.02)
    R1,y1=kanli(100,YSAG,.27,gen4(YSAG),MOR);R2,y2=kanli(100,YSOL,.27,gen4(YSOL));al=np.array(linlin(ALT_))
    TA,TV=.40,.70
    def kare(u,t):
        # once: hepsi birlikte
        ph=t/.80;er=1-ss(.30,.36,u);s0=(ss(.0,.25,ph%1)*(1-ss(.45,.8,ph%1)))*er
        wa=lerp(0,7.6,ss(TA,TA+.12,u));hold=ss(TA+.10,TA+.13,u);wv=lerp(-.3,15,ss(TV,TV+.17,u));a=max(s0,ss(TA+.05,TA+.13,u)*(1-ss(TV-.03,TV+.05,u)));s=max(s0,ss(TV+.09,TV+.17,u)*(1-ss(.97,1.05,u)))
        def rk(v,c,ic):
            dA=np.linalg.norm(v-SA,axis=1);ust=ss_(v[:,2],2.7,3.3)*(1-ss_(v[:,2],6.3,7.0));w1=np.exp(-((dA-wa)/.75)**2)*ust*float(TA<u<TA+.16);w2=ust*.22*float(a)*(1-er)
            zz=np.clip((4.95+v[:,2])/7.,0,1);akt=6.8+zz*7.5;alt=1-ss_(v[:,2],2.3,2.9);w3=(np.exp(-((wv-akt)/1.7)**2)+.20*(wv>akt))*alt*float(u>TV)*(1-ss(.96,1,u));k=np.clip(w1+w2+w3,0,1)[:,None]*.8;return c*(1-k)+al*1.5*k
        K_.kare(.85*s,.9*a,renk=rk,kap=float(1-ss(.1,.3,s)))
        ay1(np.clip((wv-G)/.5,0,1)*float(u>TV));p1=ss(TA-.03,TA,u)*(1-ss(TA+.05,TA+.12,u));p2=hold*(1-ss(TV,TV+.06,u));nb=.5+.5*math.sin(t*11)
        sa.scale=(1+.5*p1,)*3;av.scale=(1+.35*p2*(1+.4*nb),)*3;h1_.scale=(p1*(.6+1.1*ss(TA-.03,TA+.10,u))+1e-3,)*3;h2_.scale=(p2*(.55+.18*nb)+1e-3,)*3;sr.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.5+1.0*max(p1,p2)
        for R,yr in((R1,y1),(R2,y2)):
            for i,(o,f_,x,y_,e) in enumerate(R):
                q=(f_*1.0+.10*a*(1-er)+.12*s*(1-er)*float(f_>.4)+.012*math.sin(ph*6.28)*er)%1;az=1 if i%4==0 or f_<.28 or f_>.66 else ss(.34,.42,u);p=yr(q,x,y_);
                if p[2]<2.3:p[0]=p[0]-.16*s*np.sign(p[0]+.6)
                o.location=Vector(p);o.rotation_euler=e+t*.6;o.scale=(az*min(1,q*12,(1-q)*12)+1e-3,)*3
        z=ss(.36,.5,u)*(1-ss(TV-.04,TV+.08,u));d=lerp(27.5,23.5,z);a_=lerp(-.16,.14,u);h=lerp(np.array([0,0,1.2]),np.array([-1.,0,2.8]),z);bak((h[0]+d*math.sin(a_),-d*math.cos(a_),h[2]+1.8),h);anc('sa',sa.location);anc('av',av.location);anc('pu',(3.3,-.1,-.8))
    return kare
def h9():
    """koronerler yuzeye yayilir, kalp calisir"""
    lens(34);fon();isik(.62,.95);K_=Dis(True);al=al_mesh(.30);PA=egri([*(AOP[2:]),(2.3,2.5,1.)],80);TB=[egri([(-.75,-.1,6.4),(-.75,.2,7.6),(-1.6,.0,9.9),(-2.4,-.3,13.5)],60),egri([(-.75,-.1,6.4),(.0,.6,8.0),(.05,.3,10.2),(-.1,0,14)],60),egri([(-.1,.5,7.9),(.9,1.1,8.4),(1.5,.9,10.2),(2.4,.6,14)],60)];PS=[(ob(al),TB[i%3],rng.random(),rng.normal(0,.10,3),rng.uniform(0,6.28,3)) for i in range(90)]
    def kare(u,t):
        g=lerp(-.2,14.,ss(.03,.40,u)**1.15);c=ss(.36,.44,u);s,a=vur(max(0,t-.36*10.8)/.84);K_.kare(s*c,a*c,round(float(g),2) if u<.42 else 99)
        for _,_,_,m in K_.ay:m.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.22+.75*ss(.05,.2,u)*(1-ss(.42,.58,u))+.18*s*c
        for o,p,f_,j,e in PS:q=(f_+t*.62)%1;o.location=Vector(yol(p,q)+j*(1+4*q));o.rotation_euler=e+t*2;o.scale=(c*(.55+.6*ss(.4,1,q))*min(1,q*5,(1-q)*4)+1e-3,)*3
        d=lerp(20,31,ss(.10,.62,u));a_=lerp(-.42,.30,u);h=lerp(-.6,1.5,ss(.10,.55,u));bak((d*math.sin(a_),-d*math.cos(a_),h+1.8),(.1,0,h));anc('kor',(1.35,-3.2,.2))
    return kare
def _gizle(ad):
    def kur():
        k=_KUR[ad]();giz=set()
        def kare(u,t):
            k(u,t)
            for o in S.objects:
                if o.type!='MESH':continue
                az=max(abs(x) for x in o.scale)<.0025
                if az and not o.hide_render:o.hide_render=True;giz.add(o.name)
                elif not az and o.name in giz:o.hide_render=False;giz.discard(o.name)
        return kare
    return kur
_KUR={'h%d'%i:globals()['h%d'%i] for i in range(1,10)}
for _i in _KUR:globals()[_i]=_gizle(_i)
exec(_t)
