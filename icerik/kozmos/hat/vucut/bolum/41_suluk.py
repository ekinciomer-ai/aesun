"""41: kopan parmağı kurtaran sülük. Bütün sahneler tek dünyada: koyu petrol yeşili ameliyathane, yeşil örtü, aynı parmak.
Parmak (kesit pencereli, dolu deri), Suluk (halkalı gövde), ortam() (örtü + bulanık ışıklar), Kume (iki dünyalı sahne). x: kök(-) -> uç(+), y: arkaya, z: yukarı. Birim ~mm/1,6."""
import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
BGK=BG;PET='#0f4f54'
class Kume:
    def __init__(o):o.once=set(x.name for x in S.objects);o.L=[]
    def bitti(o):o.L=[x for x in S.objects if x.name not in o.once and x.type in('MESH','CURVE') and not x.hide_render];return o
    def gor(o,k):
        for x in o.L:x.hide_render=not k
_G=np.random.default_rng(11).random((32,32,32))*2-1
def vn(p,s=1.):
    """vektörel değer gürültüsü -1..1"""
    q=np.asarray(p,float)*s+100.;i=np.floor(q).astype(int);f=q-i;f=f*f*(3-2*f);i%=32;j=(i+1)%32;r=0
    for a in(0,1):
        for b in(0,1):
            for c_ in(0,1):r=r+_G[(j if a else i)[:,0],(j if b else i)[:,1],(j if c_ else i)[:,2]]*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c_ else 1-f[:,2])
    return r
def mx_(a,b,k):k=np.atleast_1d(np.asarray(k,float))[:,None];return a*(1-k)+b*k
XT,XC=16.,-5.
class Parmak:
    """kare(ac,sis,mor,pem,dik): pencere açıklığı, şişlik, morluk, pembelik, kesik izi (1 taze, 0 yok)"""
    def __init__(o,nx=330,na=150,i=(70,190),j=(50,104),pen=(-19.,4.6),aci=(-52,44),alt=True):
        o.nx,o.na,o.i,o.j,o.pen,o.aci=nx,na,i,j,pen,np.radians(aci);F=izgara(nx,na,True);ii,jj=F[:,0]//na,F[:,0]%na;h=(ii>=i[0])&(ii<i[1])&(jj>=j[0])&(jj<j[1])
        o.m=vet('#ffd9c4',.22,.43,.05,.10,2.6,.30);P=o.m.node_tree.nodes['P'];P.inputs['Subsurface Weight'].default_value=.0
        o.o=ob(mesh('ten',np.zeros((nx*na,3)),F[~h],o.m,col=np.zeros((nx*na,3))));o.im=vet('#ffe0b0',.35,.28,.07,.25,1.6,.9);o.ic=ob(mesh('ici',np.zeros((nx*na,3)),F[~h][:,::-1].copy(),o.im,col=np.zeros((nx*na,3))))
        a=[(p,j[0]) for p in range(i[0],i[1])]+[(i[1],q) for q in range(j[0],j[1])]+[(p,j[1]) for p in range(i[1],i[0],-1)]+[(i[0],q) for q in range(j[1],j[0],-1)];o.hal=np.array([p*na+q for p,q in a]);n=len(a);o.nk=10;w=np.linspace(0,1,o.nk);c=np.where((w<.10)[:,None],C('#d99a7c'),np.where((w<.50)[:,None],C('#ee9c92'),C('#eeb64c')));o.kn=ob(mesh('kenar',np.zeros((o.nk*n,3)),izgara(o.nk,n,True),vet('#fff0dc',.35,.3,.08,.3,2.4,1.),col=np.repeat(c,n,0)))
        g=np.random.default_rng(4);s=np.c_[g.uniform(-40,XT,1500),g.uniform(-math.pi,math.pi,1500)*3.4];o.agac=cKDTree(s);o.ton=g.uniform(.80,1.15,1500)
        nx2,na2=70,46;o.tn=(nx2,na2);o.tx=np.linspace(0,1,nx2);o.ta=np.linspace(-1,1,na2);o.tm=vet('#ffffff',.35,.14,.05,.03,2.,1.);o.t=ob(mesh('tirnak',np.zeros((nx2*na2,3)),izgara(nx2,na2)[:,::-1].copy(),o.tm,col=np.zeros((nx2*na2,3))))
        o.ns=17;o.sa=np.linspace(-math.pi,math.pi,o.ns,endpoint=False)+.12;v,f=boru(np.zeros((o.ns,15,3))+np.linspace(0,1,15)[None,:,None],.1,7);o.di=ob(mesh('dikis',v,f,mat('iplik','#14161c','#6a7c90',.5,.35,ic=.01)));o.dg=Toplu(o.ns,o.di.data.materials[0],2,True);o.sis=0
    def r0(o,x):
        r=np.interp(x,[-40,-30,-22,-12,-5,-1,2.2,5,9],[5.6,5.55,5.35,4.95,4.75,4.85,4.95,4.6,4.45]);w=np.clip((x-8.)/(XT-8.),0,1);return r*np.sqrt(np.clip(1-w**2.6,0,1))
    def yuz(o,x,a,off=0.):
        x,a=np.broadcast_arrays(np.asarray(x,float),np.asarray(a,float));m=ss_(x,XC-.3,XC+2.2)*(1-.35*ss_(x,11,16));r=o.r0(x)*(1+.17*o.sis*m)+off*1.;e=ss_(x,13,16);return np.stack([x+off*e*.6,-r*np.cos(a)*1.02,r*np.sin(a)*.93],-1)
    def prm(o,ac):
        ac=max(ac,.004);xm=(o.pen[0]+o.pen[1])/2;x0,x1=[xm+(p-xm)*ac for p in o.pen];am=o.aci.mean();a0,a1=[am+(p-am)*min(1,ac*1.0) for p in o.aci];i,j=np.arange(o.nx),np.arange(o.na);w=np.clip((i-o.i[1])/(o.nx-1-o.i[1]),0,1);x=np.where(i<=o.i[0],-40+(x0+40)*np.clip(i/o.i[0],0,1)**.8,np.where(i<=o.i[1],x0+(x1-x0)*(i-o.i[0])/(o.i[1]-o.i[0]),x1+(XT-x1)*(1-(1-w)**1.7)));a=np.interp(j,[0,o.j[0],o.j[1],o.na],[-math.pi,a0,a1,math.pi]);return np.meshgrid(x,a,indexing='ij')
    def kare(o,ac=0.,sis=0.,mor=0.,pem=0.,dik=1.,t=0.,isir=None,dikis=True,yara=0.):
        o.sis=sis;X,A=o.prm(ac);x,a=X.ravel(),A.ravel();q=o.yuz(x,a);n=np.c_[0*x,-np.cos(a),np.sin(a)];k1=vn(q,.42);k2=vn(q,1.5);ust=.5+.5*np.sin(a-.3);bo=np.exp(-((x-2.2)/1.5)**2)
        kr=sum(np.exp(-((x-c_-.22*np.sin(a*2+c_*3))/.14)**2) for c_ in(.6,1.5,2.3,3.1,4.0))*ust*(1-.6*sis)+.6*sum(np.exp(-((x-c_-.25*np.sin(a*2.2+c_))/.16)**2) for c_ in(-25.5,-24,-22.6,-21.2))*ust
        cz=np.exp(-((x-XC-.18*np.sin(a*5))/.22)**2);d=.05*k1-.13*kr+.035*np.abs(vn(q*[2.4,1,1],2.3))-.34*cz*dik+.16*dik*np.exp(-((np.abs(x-XC)-.75)/.5)**2)+.30*sis*np.exp(-((x-XC-1.)/.9)**2)
        xb=6.5+1.5*np.clip(np.abs(a-1.15)/.66,0,1.3)**2.6*(1-np.clip((x-6.5)/8.9,0,1))**1.5;sd=np.maximum(xb-x,(np.abs(a-1.15)-.66)*4.3);tk=(x>5)&(x<15.2);d=d+np.where(tk,.22*np.exp(-((sd-.30)/.30)**2)-.14*ss_(sd,.12,-.10),0)
        m=ss_(x,XC-.1,XC+.5);c=mx_(C('#dc9a7a'),C('#cf8468'),np.clip(.5+.8*k1,0,1));c=c*(1+.07*k2)[:,None]*(1-.22*np.clip(kr,0,1))[:,None];uc=ss_(x,7,15);c=mx_(c,C('#e08a78'),.35*uc*(1-mor));c=mx_(c,C('#f07c70'),.50*pem*m);c=mx_(c,C('#c9b49c'),.55*m*max(0,-pem));mr=np.clip(mor*m*(.84+.10*k1+.10*uc),0,1);c=mx_(c,C('#6a2a55'),mr);c=mx_(c,C('#421848'),.55*mr*np.clip(.25+.6*k1+.5*k2,0,1));c=mx_(c,C('#8c1420'),np.clip(cz*(.35+.6*dik)*(dik>.02),0,1));c=mx_(c,C('#c65a50'),.35*dik*np.exp(-((x-XC)/1.4)**2)*(1-mr))
        if isir is not None:
            u_=(x-isir[0]);v_=(a-isir[1])*4.6;rr=np.hypot(u_,v_);y_=min_=np.full(len(x),9.)
            for b in(math.pi/2,math.pi/2+2.094,math.pi/2-2.094):e_=u_*math.cos(b)+v_*math.sin(b);y_=np.minimum(y_,np.hypot(np.maximum(np.maximum(-e_,e_-1.15),0),-u_*math.sin(b)+v_*math.cos(b)))
            z_=np.exp(-(y_/.17)**2)*yara;d-=.3*z_;c=mx_(c,C('#a00c18'),np.clip(z_*1.4,0,1));c=mx_(c,C('#c84048'),.4*yara*np.exp(-(rr/1.9)**4))
        q=q+n*d[:,None];o.q=q;upd(o.o,q);renk_yaz(o.o,c)
        D,ix=o.agac.query(np.c_[x,a*3.4],k=2);e=np.clip((D[:,1]-D[:,0])/.55,0,1);ic=o.yuz(x,a,-1.15)+n*(-.42*np.sqrt(e))[:,None]*1.;ic[:,0]=np.where(x>14,np.minimum(ic[:,0],15.1),ic[:,0]);upd(o.ic,ic);cc=mx_(C('#c8504a'),C('#eeb44a'),.25+.75*e)*o.ton[ix[:,0]][:,None];renk_yaz(o.ic,cc);h=o.hal;w=np.linspace(0,1,o.nk)[:,None,None];V_=q[h][None]*(1-w)+ic[h][None]*w;upd(o.kn,V_.reshape(-1,3));o.ic.hide_render=o.kn.hide_render=bool(ac<.01)
        X,A=np.meshgrid(6.5+8.9*o.tx,o.ta,indexing='ij');gn=.70*(1-.10*(1-o.tx)**2);A=1.15+A*gn[:,None];xk=X+.0;ya=np.abs(o.ta)[None];X=X+1.5*ya**2.6*(1-o.tx[:,None])**1.5-.5*ya**3*o.tx[:,None]**3;gm=np.minimum(1,np.minimum((1-ya)*7,o.tx[:,None]*12+ .0));p=o.yuz(np.minimum(X,13.6),A,-.20+.34*gm**.6);p[...,0]=X;y=np.clip((X-13.6)/2.2,0,1);p[...,2]-=.5*y**2;p[...,1]+=.22*y**2;upd(o.t,p.reshape(-1,3));tx=np.repeat(o.tx,len(o.ta));ta=np.tile(o.ta,len(o.tx));c=mx_(C('#f0aa9c'),C('#f6ccb8'),.5*ss_(tx,0,1));c=mx_(c,C('#fbeade'),.8*(1-ss_(np.hypot((tx)/.20,ta/.55),.75,1.)));c=mx_(c,C('#6a3a72'),.82*mor);c=mx_(c,C('#f8ece0'),ss_(tx,.88,.92)*(1-.3*mor));renk_yaz(o.t,c)
        s=np.linspace(-1,1,15);P=np.stack([o.yuz(XC+s*1.15+.10*np.sin(b*9),b+.03*np.sin(b*7)*s,.10+.20*(1-s**4)-.25*np.abs(s)**8) for b in o.sa]);gz=~((o.sa>o.aci[0]-.1)&(o.sa<o.aci[1]+.1)&(ac>.02)) if dikis else np.zeros(o.ns,bool);upd(o.di,boru(P,np.where(gz,.085,1e-4)[:,None]*np.ones(15),7)[0]);o.dg.kare(P[:,4]+(P[:,4]-P[:,3])*0+np.c_[0*o.sa,-np.cos(o.sa),np.sin(o.sa)]*.06,np.where(gz,.19,1e-4))
def doku_(P,R,ad,m,ns=12):return tek(np.asarray(P,float),R,ad,m,ns)
SX=lambda a,b,n=70:np.linspace(a,b,n)
class Ic:
    """pencerenin içi: kemik, tel, atardamar, toplardamar ağı. kare(sis,kop,bos,t)"""
    def __init__(o,dikili=True):
        km=et('kem','#efe0c2','#d8bc90','#fffaf0',.45,.34,ic=.20,lek=.5,tb=.18,to=1.6);o.km=km;o.k=[]
        for a,b,pr in((-26,XC-.10,((-26,1.75),(-20,1.5),(-9,1.45),(XC-.1,1.55))),(XC+.10,1.5,((XC+.1,1.55),(-3,1.55),(-.6,1.95),(.9,2.15),(1.5,1.5))),(2.5,13,((2.5,1.5),(3.1,2.15),(4.6,1.75),(8,1.25),(11.5,1.45),(13,.8)))):
            x=np.linspace(a,b,60);r=np.interp(x,*zip(*pr));v,f=boru([np.c_[x,0*x+.55,0*x-.05]],r[None],40);v=v+np.c_[0*v[:,0],vn(v,1.2)*.06,vn(v+9,1.2)*.06]
            ob(mesh('kemik',np.r_[v,[[a,.55,-.05],[b,.55,-.05]]],[tuple(q) for q in f]+[(len(v),(j+1)%40,j) for j in range(40)]+[(len(v)+1,59*40+j,59*40+(j+1)%40) for j in range(40)],km))
        ob(mesh('kik',*kure(1,4),mat('kk','#cfe8ee','#ffffff',.8,.15,ic=.12)),(2.0,.55,-.05),sc=(.62,1.95,1.95))
        o.am=akim_kat(vet('#ffb09c',.55,.2,.12,.06,2.,1.),.9,('#5a0408','#ff2a20','#ffb080'));o.vm=akim_kat(vet('#b8c8ff',.55,.2,.12,.06,2.,1.),.9,('#0a1450','#3a6aff','#a8d0ff'));n=90;o.w=np.linspace(0,1,n)
        xa=SX(-26,10,n);o.A=np.c_[xa,-2.15+.25*np.sin(xa*.35),-2.15+.28*np.sin(xa*.5+1)];o.Ar=.52-.16*o.w
        xv=SX(-26,9,n);o.V=np.c_[xv,-2.1+.22*np.sin(xv*.4+2),1.85+.26*np.sin(xv*.55)];o.Vr=.66-.20*o.w
        o.a=tek(o.A,o.Ar,'atar',o.am,16,np.tile(C('#e0242a'),(n*16,1)));akim_ac(o.a);o.v1=tek(o.V,o.Vr,'top',o.vm,16,np.tile(C('#4658d8'),(n*16,1)));o.v2=tek(o.V,o.Vr,'top',o.vm,16,np.tile(C('#4658d8'),(n*16,1)));[akim_ac(x) for x in(o.v1,o.v2)]
        g=np.random.default_rng(8);o.dal=[];
        def ag(ta,z0,z1,n_,x0,x1):
            L_=[]
            for _ in range(n_):
                a=g.uniform(x0,x1);u=np.linspace(0,1,24);L_.append(np.c_[a+u*g.uniform(1.,3.)+.3*np.sin(u*7+a),-2.45-.55*np.sin(u*math.pi)+.1*np.sin(u*9+a),z0+(z1-z0)*u+.22*np.sin(u*8+a*2)])
            return np.array(L_)
        o.P1=ag(0,-2.0,1.7,7,-3.6,3.);o.P0=ag(0,-2.0,1.7,7,-21,-9.);ns=8;o.cu=np.tile(np.repeat(np.linspace(0,1,24),ns),7)
        for nm,P in(('p1',o.P1),('p0',o.P0)):
            v,f=boru(P,.15,ns);k=ss_(o.cu,.35,.65);x=ob(mesh('kil',v,f,vet('#ffc8c8',.5,.2,.12,.05,2.,1.),col=mx_(C('#e0242a'),C('#4658d8'),k)));setattr(o,nm,x)
        x=SX(-26,9,50);doku_(np.c_[x,-1.2+.1*np.sin(x),.95+.2*np.sin(x*.3+2)],.24,'sinir',et('sn','#ffd86a','#e8a838','#fff6c8',.6,.3,ic=.10,lek=.8,tb=.1))
        o.ts=ob(mesh('tromb',*(lambda v,f:(v*(1+vn(v,2.4)*.22)[:,None],f))(*kure(1,4)),vet('#ff9a88',.4,.22,.06,.4,2.,1.),col=np.tile(C('#5e0a1c'),(642,1))));o.an=[tek(np.c_[0*o.w[:30],np.cos(np.linspace(0,6.283,30)),np.sin(np.linspace(0,6.283,30))],.07,'dk',mat('dk','#10131a','#8090a8',.4,.3),6) for _ in range(2)]
        o.kanV=Cok(60,*(lambda v,f,_:(v/R0,f))(*rbc(8,18)),mat('alk','#8c1638','#d86a8a',.7,.25,ic=.25));o.kanA=Cok(46,*(lambda v,f,_:(v/R0,f))(*rbc(8,18)),mat('aly','#f0302a',PEM,.8,.25,ic=.45));o.f=g.random(46);o.g=g.normal(0,1,(46,3));o.e=g.uniform(0,6,(46,3))
    def kare(o,t,sis=0.,kop=1.,atar=1.,parA=0.,parV=0.,tk=0.,koyu=0.):
        """kop: toplardamar kesikte ayrık (1) / bağlı (0); atar: atardamar dikili (1) / ayrık (0); parA/parV ışık; tk pıhtı; koyu: uçtaki kan koyuluğu"""
        x=o.A[:,0];w=ss_(x,XC-.2,XC+.2);A=o.A.copy();g=(1-atar)*.55
        r=o.Ar*(1+.05*np.sin(t*7.5-x*.5));r=r*(1-g*1.7*np.exp(-((x-XC)/.28)**2)*1.0);A[:,2]+=-.25*g*w;upd(o.a,boru([A],np.maximum(r,1e-3)[None],16)[0]);ak=np.repeat(parA*np.exp(-((((x+26)/36-t*.55)%1-.5)/.13)**2)*(1 if atar>.5 else (x<XC)),16);akim_yaz(o.a,ak)
        V_=o.V;x=V_[:,0];s=1+1.05*sis*ss_(x,XC-.2,XC+1.5)*(1+.22*np.sin(x*2.1))
        for e,y in((o.v1,-1),(o.v2,1)):
            k=(x<=XC-.45*kop) if y<0 else (x>=XC+.35*kop);d=np.clip((XC-.45*kop-x) if y<0 else (x-XC-.35*kop),0,1);P=V_.copy();P[:,0]=np.minimum(x,XC-.45*kop) if y<0 else np.maximum(x,XC+.35*kop);u=np.clip((P[:,0]+26)/35,0,1)
            for c_ in(1,2):P[:,c_]=np.interp(P[:,0],x,V_[:,c_])
            ro=o.Vr*(s if y>0 else 1-.30*kop*ss_(x,-14,XC))*np.where(k,1,1e-3)*(1-.55*kop*np.exp(-(d/.35)**2));upd(e,boru([P],np.maximum(ro,1e-3)[None],16)[0]);akim_yaz(e,np.repeat(parV*np.exp(-((((-x+9)/35-t*.5)%1-.5)/.13)**2),16))
            if y>0:renk_yaz(e,np.tile(mx_(C('#4658d8'),C('#2a1648'),[koyu]),(len(x)*16,1)))
        upd(o.p1,boru(o.P1,.15*(1+1.0*sis),8)[0]);k=ss_(o.cu,.35,.65);renk_yaz(o.p1,mx_(mx_(C('#e0242a'),C('#4658d8'),k),C('#3a1444'),.8*koyu*np.ones(len(k))));koy(o.ts,(XC+.55,np.interp(XC+.5,x,V_[:,1]),np.interp(XC+.5,x,V_[:,2])),(.75*tk+1e-3,(.62+.5*sis)*tk+1e-3,(.62+.5*sis)*tk+1e-3))
        for i,a in enumerate(o.an):koy(a,(XC-.16+.32*i,np.interp(XC,o.A[:,0],o.A[:,1]),np.interp(XC,o.A[:,0],o.A[:,2])),(.5*atar*(atar>.5)+1e-3))
    def aly(o,P,R,t,hiz,k=1.,bas=1.,b=.30):
        """alyuvarları P yolu boyunca akıt (damarın ön yüzünde)"""
        q=(o.f+t*hiz)%1;s=np.minimum(1,np.minimum(q,1-q)*16)*k*(q<bas);i=np.clip((q*(len(P)-1)).astype(int),0,len(P)-1);rr=np.broadcast_to(R,(len(P),))[i];o.kanA.kare(P[i]+np.c_[0*q,-rr*1.05-.05,o.g[:,2]*rr*.35],b*s+1e-4,don(o.e+t*1.3))
def yigin(I,t0,hiz=5.):
    """toplardamarda kesiğe varıp sıkışan koyu alyuvarlar"""
    i=np.arange(60);sx=XC+.55+.34*(i//3);x=np.minimum(9.,np.maximum(sx,9.-hiz*np.clip(t0-i*.075,0,99)));V_=I.V;y,z=np.interp(x,V_[:,0],V_[:,1]),np.interp(x,V_[:,0],V_[:,2]);I.kanV.kare(np.c_[x,y-.72,z+((i%3)-1)*.42],np.where((x<8.9)&(t0>0),.27,1e-4),don(np.c_[i*1.3,i*2.1,i*.7]+np.c_[x,x,x]*.8))
def suluk_r(s,dol):
    r=np.interp(s,[0,.02,.05,.10,.30,.62,.82,.93,.965,.985,1],[.74,.80,.50,.52,.86,1.20,1.02,.60,.62,1.05,.98]);return r*(1+.42*dol*np.exp(-((s-.55)/.30)**4))
class Suluk:
    """halkalı, yağlı görünümlü sülük. kare(noktalar (ağız->kuyruk), R, dol, dalga, t)"""
    def __init__(o,n=520,na=40,camsi=False,alfa=.3):
        o.n,o.na=n,na;o.s=np.linspace(0,1,n);o.a=np.linspace(0,2*math.pi,na,endpoint=False);s=np.repeat(o.s,na);a=np.tile(o.a,n);u=np.cos(a);hal=.5+.5*np.cos(s*2*math.pi*96);sr=np.exp(-((np.abs(np.sin(a))-.52)/.085)**2)*(u>-.2);k2=np.exp(-((np.abs(np.sin(a))-.86)/.07)**2);be=np.exp(-((((s*96/5)%1)-.5)/.13)**2)
        c=mx_(C('#3a4220'),C('#20260f'),(1-hal)*.85);c=mx_(c,C('#c8722a'),.92*sr*(.55+.45*be));c=mx_(c,C('#11160c'),.75*np.exp(-((np.abs(np.sin(a))-.68)/.05)**2)*(u>-.3));c=mx_(c,C('#8d8a4a'),ss_(-u,.25,.8)*.8);c=mx_(c,C('#a8814e'),.6*((s<.03)|(s>.975)))
        o.m=vet('#c8d890',.20,.27,.025,.22,3.5,.65,**(dict(camsi=True,alfa=alfa) if camsi else {}));o.o=ob(mesh('suluk',np.zeros((n*na+2,3)),[tuple(q) for q in izgara(n,na,True)]+[(n*na,(j+1)%na,j) for j in range(na)]+[(n*na+1,(n-1)*na+j,(n-1)*na+(j+1)%na) for j in range(na)],o.m,col=np.r_[c,c[:1],c[-1:]]))
        o.hal=hal
    def kare(o,pts,R=1.,dol=0.,dalga=0.,t=0.,duz=(0,1,0),hiz=1.):
        P=CubicSpline(np.linspace(0,1,len(pts)) if len(pts)<4 else np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(pts,float),axis=0),axis=1))]/np.sum(np.linalg.norm(np.diff(np.array(pts,float),axis=0),axis=1)),np.array(pts,float))(o.s);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];Y=np.asarray(duz,float)[None]-T*(T@np.asarray(duz,float))[:,None];Y/=np.linalg.norm(Y,axis=1)[:,None];N_=np.cross(Y,T);r=suluk_r(o.s,dol)*R*(1+dalga*.11*np.sin(o.s*9-t*hiz*5)*np.sin(o.s*math.pi))
        a=o.a[None];rr=np.repeat(r[:,None],o.na,1)*(1+.017*(o.hal.reshape(o.n,o.na)-.5)*2*(np.minimum(o.s,1-o.s)*18).clip(0,1)[:,None]);v=P[:,None]+rr[...,None]*(np.cos(a)[...,None]*N_[:,None]*.80+np.sin(a)[...,None]*Y[:,None]);o.P,o.N,o.r=P,N_,r;upd(o.o,np.r_[v.reshape(-1,3),P[:1],P[-1:]])
def tutun(f,xa=10.6,aa=.12,xk=-10.5,ak=1.2,h=8.,t=0.,sal=.25):
    """parmağa tutunmuş sülüğün omurgası: ağız parmak ucunun etinde (tırnağın altında), kuyruk kesiğin gerisinde"""
    a=f.yuz(xa,aa,.05);b=f.yuz(xk,ak,.1);na=np.array([.05,-math.cos(aa),math.sin(aa)]);nb=np.array([-.10,-math.cos(ak),math.sin(ak)]);z=sal*math.sin(t*1.7);return [a,a+na*1.6+[0,0,.1],a+[-.2+.3*z,-3.5,2.6],a+[-2.2+z,-2.4,h*.98+z*.6],a+[-7.5+z*.6,.4,h*1.30+z],a+[-13.5,1.6,h*1.05+z*.5],b+nb*2.0+[1.5,0,.2],b]
def ortam(z=-5.6,isi=1.,lamba=True,ort=True,d=900):
    """koyu petrol yeşili ameliyathane: örtü, bulanık ışıklar"""
    global BG
    BG=(.0016,.0062,.0078);fon(renk=PET,g=.62,d=d);BG=BGK;k=1.9*isi
    alan((-20,-34,34),(0,0,0),9200*k,15,(1,.97,.93));alan((30,-16,2),(2,0,0),2600*k,12,(.62,.90,1));alan((10,26,26),(0,0,0),9000*k,13,(.60,.95,.98));alan((-26,-6,-4),(0,0,0),1300*k,10,(1,.62,.5))
    if ort:
        nx,ny=230,290;x=np.linspace(-70,70,nx);y=np.linspace(-95,80,ny);X,Y=np.meshgrid(x,y,indexing='ij');p=np.c_[X.ravel(),Y.ravel(),0*X.ravel()];w=p[:,:2]@np.array([[.9,.35],[-.35,.9]]);h=1.7*np.exp(-vn(np.c_[w[:,0]*.04,w[:,1]*.10,0*w[:,0]],1.)**2*16)+1.1*vn(p,.085)+.16*vn(p,.5);uz=ss_(np.hypot(p[:,0]*.9,p[:,1]),7,24);p[:,2]=z+h*uz-.6*(1-uz)-1.6*uz;m=et('ortu','#125a50','#0c4038','#6fc8b8',.16,.85,ic=.01,lek=.12,tb=.22,to=5.,coat=0);o=ob(mesh('ortu',p,izgara(nx,ny),m))
    if lamba:
        for x,y,z_,r,c_,g in((-22,130,30,9,'#cfeeff',.46),(-4,140,38,6.5,'#dff6ff',.42),(17,130,26,6,'#8fe6ff',.28),(27,145,12,4.5,'#58d8c8',.24),(-33,140,8,5.5,'#5ac8d8',.20),(10,148,46,8,'#e8fbff',.38),(-13,150,10,3.5,'#ffd9a0',.26),(4,150,14,2.6,'#8fe6ff',.28),(-24,150,52,5,'#9fe8ff',.26),(25,150,48,4,'#ffe2b0',.24)):b=ob(mesh('bok',*kure(r,4),parla_mat(c_,g)),(x,y,z_));b.visible_shadow=b.visible_diffuse=b.visible_glossy=False
def netlik(d,f=1.6):cam.data.dof.use_dof=True;cam.data.dof.focus_distance=d;cam.data.dof.aperture_fstop=f
def cek(d,a,e,h,egim=-.10):
    """kamera + hafif yatıklık"""
    h=np.array(h,float);bak(h+[d*math.sin(a)*math.cos(e),-d*math.cos(a)*math.cos(e),d*math.sin(e)],h,roll=egim)
def v1():
    """mor, dikişli parmağın üstünde canlı sülük"""
    lens(32);ortam();F_=Parmak();L=Suluk()
    def kare(u,t):
        F_.kare(0,.85+.03*math.sin(t*3),.92,t=t);L.kare(tutun(F_,t=t),1.9,.1+.25*u,1.,t);cek(lerp(64,112,ss(0,.55,u))-7*ss(.6,1,u),lerp(.42,.05,ss(0,.8,u)),lerp(.20,.30,u),(lerp(6.5,1.5,ss(0,.5,u)),0,lerp(2.2,2.8,u)));anc('suluk',L.P[170]+L.N[170]*1.2)
    return kare
def v2():
    """kemik telle sabitlenir, atardamar dikilir, kan ve renk döner"""
    lens(32);ortam();F_=Parmak();I=Ic();tm=et('tel','#d8dde4','#aab4c0','#ffffff',.8,.16,ic=.05,lek=1.,tb=.02);T_=tek(np.c_[np.linspace(0,26,40),np.zeros(40),np.zeros(40)],np.r_[np.linspace(.02,.20,5),np.full(35,.20)],'tel',tm,12);PR=isikli(1,'#ffe0b0',2.4);ig=tek(_yolk([(0,0,0),(1.1,-.9,.5),(2.4,-.9,1.4),(3.3,0,2.2)],30),np.r_[np.linspace(.01,.07,8),np.full(22,.07)],'igne',tm,8)
    def kare(u,t):
        ac=ss(0,.10,u);at=ss(.38,.46,u);p=ss(.58,.90,u);F_.kare(ac,.10*p,0,lerp(-1,.9,p),t=t);I.kare(t,0,0,at,parA=p*.9,parV=.0);koy(T_,(lerp(6.5,-13,ss(.06,.28,u)),.55-1.95,-.05));q=np.array([XC,-2.4,-2.2]);a=t*5;koy(ig,q+np.array([-1.3+1.2*math.sin(a),-.5,-.4+.5*math.cos(a)]),1.05*ss(.30,.34,u)*(1-ss(.47,.52,u))+1e-3,(0,.6*math.sin(a),.2));koy(PR,q+np.array([0,-.8,0]),1.5*ss(.44,.48,u)*(1-ss(.49,.58,u))+1e-3);I.aly(I.A,I.Ar,t,.42,ss(.50,.56,u),bas=ss(.48,.70,u))
        cek(lerp(112,54,ss(.05,.36,u))+34*ss(.60,.95,u),lerp(-.25,.14,u),lerp(.26,.10,ss(.1,.5,u)),(lerp(0,XC+1,ss(.05,.36,u))+4.5*ss(.6,.95,u),0,-.6));anc('tel',(-1.,-1.7,0));anc('atar',(np.array([XC+2.2,-2.6,-2.0])))
    return kare

def v3():
    """toplardamar kopuk: kan girer, çıkamaz"""
    lens(32);ortam();F_=Parmak();I=Ic();HL=isikli(1,'#7fa8ff',.9)
    def kare(u,t):
        b=ss(.66,.96,u);F_.kare(1,.12+.40*b,.45*b,.9*(1-b),t=t);I.kare(t,.15+.55*b,1,1,parA=.8,parV=.75*(1-ss(.5,.62,u)),tk=ss(.40,.5,u),koyu=.5*b);I.aly(I.A,I.Ar,t,.42,1);yigin(I,t-.18*N/30,5.);koy(HL,(XC+.3,-3.0,np.interp(XC,I.V[:,0],I.V[:,2])),1.7*ss(.56,.62,u)*(1-.35*math.sin(t*7)**2)*(1-ss(.9,1,u))+1e-3)
        cek(lerp(92,52,ss(.0,.50,u))+8*ss(.75,1,u),lerp(.24,-.14,u),lerp(.16,.08,u),(lerp(1.,XC+2.6,ss(0,.5,u)),0,.3),-.12);anc('top',(3.2,-2.9,np.interp(3.2,I.V[:,0],I.V[:,2])));anc('tikac',(XC,-2.9,np.interp(XC,I.V[:,0],I.V[:,2])))
    return kare
def v4():
    """şişer ve morarır"""
    lens(32);ortam();F_=Parmak();I=Ic()
    def kare(u,t):
        b=ss(0,.66,u);n_=.03*math.sin(t*5)*b;F_.kare(1-ss(.60,.76,u),.45+.60*b+n_,.35+.65*b,0,t=t);I.kare(t,.6+.5*b+n_,1,1,parA=.8*(1-ss(.2,.55,u)),tk=1,koyu=.5+.5*b);I.aly(I.A,I.Ar,t*(1-.35*b),.40,1-ss(.3,.6,u));yigin(I,99)
        cek(lerp(56,104,ss(.10,.74,u))-10*ss(.8,1,u),lerp(-.14,.26,u),lerp(.08,.20,u),(lerp(XC+4,1.,ss(.1,.7,u)),0,.2),-.12);anc('mor',(2.,-3.4,1.6) if u<.66 else (4.,-4.8,.5))
    return kare
def donel(pr,n=90):
    a=np.linspace(0,2*math.pi,n,endpoint=False);return np.array([(r*math.cos(q),r*math.sin(q),z) for r,z in pr for q in a]),izgara(len(pr),n,True)
def yuzen(m,eks,L_,t,f,g=1.5):
    """yüzen sülük omurgası: eksen boyunca ilerleyen dalga"""
    q=np.linspace(-.5,.5,11);e=np.asarray(eks,float);e/=np.linalg.norm(e);d_=np.cross([0,1,0],e);d_/=np.linalg.norm(d_);return [np.asarray(m,float)+e*L_*x+d_*g*(.5+abs(x))*math.sin(x*8.2-t*4.2+f) for x in q]
def v5():
    """cam kavanozda sülükler"""
    lens(32);ortam(z=-13.4);cm=mat('cam','#d8f4f4','#f4ffff',.75,.05,ic=.02,camsi=True,alfa=.03);cm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;pr=[(0,-12.4),(8.6,-12.4),(9.9,-11.9),(10.4,-10.6),(10.4,8.2),(10.1,9.6),(8.7,11.),(8.3,11.8),(8.3,14.2)];P=np.array(pr);q=np.linspace(0,1,70);l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];pp=list(zip(np.interp(q*l[-1],l,P[:,0]),np.interp(q*l[-1],l,P[:,1])))
    k=ob(mesh('kav',*donel(pp),cm));k.visible_shadow=False;k2=ob(mesh('kav',*donel([(r*.955,z+.25) for r,z in pp]),cm));k2.visible_shadow=False;sm=mat('su','#8fdce0','#e8ffff',.6,.04,ic=.05,camsi=True,alfa=.07);sm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;r_=np.linspace(0,9.85,22);v,f=donel([(r,7.6) for r in r_]);so=ob(mesh('su',v,f,sm));so.visible_shadow=False;tek(np.c_[9.85*np.cos(np.linspace(0,6.2832,80)),9.85*np.sin(np.linspace(0,6.2832,80)),np.full(80,7.62)],.10,'sh',mat('sh','#c8ffff','#ffffff',.8,.1,ic=.25),8)
    kp=et('kpk','#c8d0d4','#9aa6ac','#ffffff',.7,.24,ic=.03,lek=.6,tb=.03);a=np.linspace(0,2*math.pi,160,endpoint=False);v,f=donel([(0,16.1),(8.5,16.1),(9.1,15.8),(9.25,15.2),(9.25,12.8),(9.0,12.5)],160);rr=np.hypot(v[:,0],v[:,1]);di=(rr>9.15);v[di,:2]*=(1+.014*np.sign(np.sin(np.tile(a,6)[di]*40)))[:,None];ob(mesh('kapak',v,f,kp))
    L=[Suluk(n=420,na=32) for _ in range(3)];g=np.random.default_rng(3);B=Toplu(36,mat('hb','#dffcff','#ffffff',1.3,.05,ic=.25,camsi=True,alfa=.15),2);bp=np.c_[g.uniform(-7,7,36),g.uniform(-7,2,36),g.random(36)];bs=g.uniform(.07,.22,36)
    def kare(u,t):
        L[0].kare(yuzen((-.8+1.2*math.sin(t*.5),-3.6,2.2+.8*math.sin(t*.7)),(1,.15,.42),13.5,t,0,1.7),1.25,.1,1,t);L[1].kare(yuzen((1.2,-.5,-5.2+.7*math.sin(t*.6+1)),(-1,.2,.30+.1*math.sin(t*.4)),12.,t*.9,2,1.5),1.1,.1,1,t);L[2].kare([(7.2,3.,-11.6),(6.6,2.4,-8.),(6.9,2.4+.5*math.sin(t),-3.5),(5.6+.6*math.sin(t*1.2),2.2,.6),(3.8+1.2*math.sin(t*1.2),1.6,3.2)],1.0,0,1,t)
        z=-11.5+((bp[:,2]+t*.10)%1)*18.8;B.kare(np.c_[bp[:,0]+.3*np.sin(t*2+bp[:,2]*30),bp[:,1],z],bs*(z<7.3)+1e-4);cek(lerp(104,62,ss(0,.55,u))-4*ss(.6,1,u),lerp(-.34,.22,u),lerp(.14,.06,u),(0,0,lerp(1.5,-.6,ss(0,.6,u))),0);anc('suluk',L[0].P[250]+np.array([0,-1.2,0]))
    return kare
def v6():
    """ağız: üç dişli çene, sonra salya"""
    lens(32);ortam(ort=False);n,na=70,200;a=np.linspace(0,2*math.pi,na,endpoint=False);r=np.r_[np.linspace(.3,3.2,20),np.linspace(3.3,8.,36),np.linspace(8.05,7.,14)];y=np.r_[np.linspace(3.6,1.6,20),1.6-2.9*np.sin(np.linspace(0,1,36)*math.pi*.62)**1.3,np.linspace(-1.1,4.5,14)];R_,A_=np.meshgrid(r,a,indexing='ij');Y_=y[:,None]+0*A_;ic=ss_(R_,2.4,4.)*(1-ss_(R_,7.4,8.));Y_=Y_-.16*ic*np.cos(A_*34+.8*np.sin(A_*3))-.3*ic*np.cos(3*(A_-math.pi/2));Y_[56:]=np.linspace(Y_[55].mean(),6.,15)[1:,None]
    R2=R_*(1+.018*np.sin(A_*5+1));R2[56:]=7.9-np.linspace(0,1.6,14)[:,None];v=np.c_[(R2*np.cos(A_)).ravel(),Y_.ravel(),(R2*np.sin(A_)).ravel()];nn=vn(v,.9);k=ss_(R_.ravel(),2.2,6.6);c=mx_(C('#5a1a22'),C('#c47a68'),ss_(R_.ravel(),.5,3.2));c=mx_(c,C('#8a6a3c'),k*.85);c=mx_(c,C('#3c4420'),ss_(R_.ravel(),6.6,7.9));c[56*na:]=C('#39421f');c=c*(1+.22*nn)[:,None]*(1-.20*(ic.ravel()*(.5+.5*np.cos(A_.ravel()*34+.8*np.sin(A_.ravel()*3)))))[:,None];ob(mesh('agiz',v,izgara(n,na,True),vet('#ffe0b0',.25,.24,.06,.25,2.,1.),col=c))
    Lb=Suluk(n=420);jm=vet('#fff4e0',.45,.24,.10,.12,2.,1.);dm=mat('dis','#fff6e0','#ffffff',.9,.14,ic=.16);J=[]
    for b in(math.pi/2,math.pi/2+2.0944,math.pi/2-2.0944):
        E_=bos();th=np.linspace(-.10,math.pi+.10,60);w=np.linspace(-1,1,13);TH,W_=np.meshgrid(th,w,indexing='ij');kal=.62*np.sqrt(np.clip(1-W_**2,0,1));q=[]
        rd=np.linspace(0,1,16);V=[];
        for side in(-1,1):
            RD,T2=np.meshgrid(rd,th,indexing='ij');V.append(np.c_[(2.55*RD*np.cos(T2)).ravel(),(-2.35*RD*np.sin(T2)).ravel(),(side*.58*np.sqrt(np.clip(1-RD**3,0,1))).ravel()])
        F1=izgara(16,60);v=np.concatenate(V);f=np.r_[F1,F1[:,::-1]+16*60];rr=np.hypot(v[:,0]/2.55,v[:,1]/2.35);c=mx_(C('#c86a5c'),C('#ffe6c8'),ss_(rr,.35,.95));o=ob(mesh('cene',v,f,jm,col=c));o.parent=E_;vv=[];ff=[];m=30
        for i,q_ in enumerate(np.linspace(.16,math.pi-.16,m)):
            p0=np.array([2.50*math.cos(q_),-2.30*math.sin(q_),0]);nr=np.array([math.cos(q_),-math.sin(q_),0]);tg=np.array([math.sin(q_),math.cos(q_),0]);ba=[p0+tg*.115*math.cos(x)+np.array([0,0,.17])*math.sin(x) for x in np.linspace(0,2*math.pi,8,endpoint=False)];vv+=ba+[p0+nr*.46];ff+=[(i*9+j,i*9+(j+1)%8,i*9+8) for j in range(8)]
        o=ob(mesh('disler',np.array(vv),np.array(ff),dm));o.parent=E_;E_.rotation_mode='QUATERNION';J.append((E_,b))
    g=np.random.default_rng(5);nS=70;SA=Toplu(nS,mat('sly','#8dff5a','#f4ffe0',1.1,.1,ic=.40),3);f_=g.random(nS);an=g.uniform(0,6.283,nS);sr=g.uniform(.10,.30,nS);ro=g.uniform(.4,6.,nS)
    def kare(u,t):
        for i,(E_,b) in enumerate(J):
            s=math.sin(t*6.5+i*.4)*ss(.05,.14,u);yr=2.75-.35*s;E_.location=(yr*math.cos(b),-.45-.25*s,yr*math.sin(b));E_.rotation_quaternion=Matrix.Rotation(-b,4,'Y').to_quaternion()@Euler((0,0,.34*s)).to_quaternion()
        Lb.kare([(0,3.,0),(.4,9,.4),(1.6,18,2.5),(3,30,7),(3,44,13)],8.2,0,0,t)
        k=ss(.48,.60,u);q=(f_+t*.33)%1;SA.kare(np.c_[ro*q**.7*np.cos(an)+.25*np.sin(t*2+an*5),1.4-6.*q,ro*q**.7*np.sin(an)-.9*q*q],sr*np.minimum(1,np.minimum(q,1-q)*8)*(f_*.99<k)+1e-4)
        cek(lerp(74,42,ss(0,.42,u))+6*ss(.5,.8,u),lerp(-.55,.20,ss(0,.8,u)),lerp(.22,.05,u),(0,0,-.1),lerp(.25,-.10,u));anc('cene',(0,-2.6,2.9));anc('salya',(1.9,-2.8,-1.9))
    return kare
def icinde(L,n,f,t,hiz,k,sp=.45):
    """sülüğün içinde ağızdan gövdeye giden taneler"""
    q=np.clip((f+t*hiz)%1,0,1)*.86+.02;i=(q*(L.n-1)).astype(int);a=f*97%6.283;r=L.r[i]*sp*(f*13%1)**.5;return L.P[i]+L.N[i]*(r*np.cos(a))[:,None]+np.array([0,1.,0])[None]*(r*np.sin(a))[:,None],q,i
def v8():
    """sülük sıkışan kanı çeker"""
    lens(32);ortam();F_=Parmak();I=Ic();L=Suluk(camsi=True,alfa=.42);g=np.random.default_rng(9);n=150;f=g.random(n);K_=Cok(n,*(lambda v,f,_:(v/R0,f))(*rbc(8,18)),mat('alk2','#a01434','#ff7a8a',.8,.25,ic=.35));e=g.uniform(0,6,(n,3));g2=g.normal(0,1,(n,3))
    def kare(u,t):
        b=ss(.10,1.,u);F_.kare(1,1.02-.62*b,.98-.50*b,0,t=t);I.kare(t,1.05-.75*b,1,1,parA=.8*ss(.4,.7,u),tk=1,koyu=1-.7*b);I.aly(I.A,I.Ar,t,.40,ss(.45,.7,u));L.kare(tutun(F_,t=t),1.9,.10+.75*b,1.1,t,hiz=1.3)
        vx=np.linspace(XC+.6,9.,40);V_=np.c_[vx,np.interp(vx,I.V[:,0],I.V[:,1])-.75,np.interp(vx,I.V[:,0],I.V[:,2])];ag=L.P[0];yol_=np.r_[V_,np.linspace(V_[-1],ag,8)[1:]];q=(f+t*.16)%1;P=np.empty((n,3));a=q<.34;j=np.clip(q/.34*(len(yol_)-1),0,len(yol_)-1).astype(int);P[a]=(yol_[j]+g2*[.1,.1,.33])[a];w=np.clip((q-.34)/.66,0,1);i=((.01+.72*w)*(L.n-1)).astype(int);r=(L.r[i]*.50)[:,None];P[~a]=(L.P[i]+L.N[i]*g2[:,:1]*.45*r+np.array([0,1.,0])*g2[:,1:2]*.45*r)[~a];K_.kare(P,np.where(a&(P[:,0]>4.7)&(P[:,1]>-5.),1e-4,.33)*np.minimum(1,(1-q)*12)*((q<ss(.02,.50,u)*1.05)|(u>.5)),don(e+t))
        cek(lerp(84,112,ss(.0,.5,u))-4*ss(.6,1,u),lerp(-.20,.20,u),lerp(.12,.18,u),(lerp(4.,1.2,u),0,3.4),-.08);anc('akis',(1.5,-2.9,1.7))
    return kare
def gazli(x=9.,y=-9.,z=-5.3,w=11.,h=8.):
    """gazlı bez"""
    a=np.linspace(-1,1,120);X,Y=np.meshgrid(a,a,indexing='ij');ke=np.minimum(1,np.minimum(1-np.abs(X),1-np.abs(Y))*14);Z=z+.95*ke**.5+.10*np.sin(X*95)*np.sin(Y*80)+.22*np.sin(X*3+Y*2);o=ob(mesh('gaz',np.c_[(x+w*X).ravel(),(y+h*Y).ravel(),Z.ravel()],izgara(120,120),vet('#ffffff',.2,.8,.06,.2,3.,0),col=np.tile(C('#eef0ea'),(14400,1))));o['x']=1;return o,np.c_[(x+w*X).ravel(),(y+h*Y).ravel()],Z.ravel()
def v9():
    """hirudin trombini kilitler; sonra yara sızar, parmak rahatlar"""
    global BG
    lens(32);A=Kume();BG=(.020,.0016,.0040);fon(renk='#7a0f22',g=.7);BG=BGK
    T_=[];g=np.random.default_rng(2);v,f=kure(1,5)
    def trb(r):
        w=v*(1+.20*vn(v*1.,1.9)+.09*vn(v+5,4.2))[:,None];y=np.exp(-((v[:,2]-.12*np.sin(v[:,0]*3))/.20)**2)*ss_(-v[:,1],.05,.6);w=w*(1-.42*y)[:,None];c=mx_(C('#ff9a3c'),C('#ffc46a'),.5+.5*vn(v,3.));c=mx_(c,C('#a8300c'),np.clip(y*1.1,0,1));o=ob(mesh('trombin',w*r,f,vet('#fff0c8',.6,.24,.14,.12,2.,.9),col=c));return o,c
    main,cm_=trb(5.2);yan=[trb(2.6)[0] for _ in range(2)]
    hm=mat('hir','#58e070','#f0ffe0',.8,.2,ic=.24);hb,hf=kure(1,4);hb=hb*(1+.22*vn(hb,2.2))[:,None]
    class Hir:
        def __init__(o):o.b=ob(mesh('hir',hb,hf,hm));o.k=tek(np.c_[np.linspace(0,1,40),np.zeros(40),np.zeros(40)],.2,'kuy',hm,12);o.t=Toplu(14,hm,2)
        def kare(o,p,uc,s=1.,t=0.):
            q=np.linspace(0,1,40)[:,None];p=np.asarray(p,float);uc=np.asarray(uc,float);P=p*(1-q)+uc*q+np.c_[0*q,-.9*np.sin(q*math.pi),.5*np.sin(q*9+t*3)*np.sin(q*math.pi)]*s;koy(o.b,p,1.55*s,(t*.4,.3,t*.3));upd(o.k,boru([P],(.50*s*(1-.45*q[:,0]))[None],12)[0]);o.t.kare(P[3::3][:13].tolist()+[P[-1]],.62*s*np.linspace(1,.75,14))
    H1,H2,H3=Hir(),Hir(),Hir();fm=mat('fib','#ffe08a','#fffbe0',.7,.3,ic=.25);nf=16;q=np.linspace(0,1,50);FP=[]
    for i in range(nf):y0=g.uniform(1,7);z0=g.uniform(-15,15);FP.append(np.c_[-16+32*q,y0+1.2*np.sin(q*5+i),z0+g.uniform(-7,7)*(q-.5)+1.6*np.sin(q*6+i*2)])
    FP=np.array(FP);FO=ob(mesh('fib',*boru(FP,.2,8),fm));AL=[ob(al_mesh(3.3)) for _ in range(11)];ap=np.c_[g.uniform(-13,13,11),g.uniform(9,20,11),g.uniform(-22,22,11)];ae=g.uniform(0,6,(11,3));HA=isikli(1,'#8dff9a',1.2);A.bitti()
    B=Kume();ortam();F_=Parmak();L=Suluk();gz,gxy,gZ=gazli(12.5,-10.,-6.1,10.,7.5);DM=Toplu(16,mat('kan','#b80c1c','#ff8a80',.9,.06,ic=.10),3);b_=0;B.bitti()
    def kare(u,t):
        k=u<.53;A.gor(k);B.gor(not k)
        if k:
            w=u/.53;d_=ss(.20,.50,w);ol=ss(.50,.66,w);koy(main,(0,0,0),1,(.10*math.sin(t),.12*math.sin(t*.8),.1*math.sin(t*.7)));renk_yaz(main,mx_(cm_,C('#8a93a8'),.72*ol))
            a0=np.array([-9.,-9.,13.])*(1-d_)+np.array([-2.5,-4.4,1.5])*d_;u0=a0+np.array([5.,-1.,-4.])*(1-d_)+(np.array([4.6,-3.6,-2.6])-np.array([-2.5,-4.4,1.5]))*d_;H1.kare(a0,u0,1.,t)
            for i,(y,p) in enumerate(zip(yan,((-7.5,6,-13),(7.8,7,13.)))):koy(y,np.array(p)+[0,0,.5*math.sin(t+i)],1,(t*.2,i,t*.3))
            H2.kare((lerp(-15,-9.,ss(.3,.8,w)),3.,-10.5),(lerp(-10,-5.8,ss(.3,.8,w)),2.8,-13.5),.7,t+1);H3.kare((lerp(15,9.4,ss(.4,.9,w)),4.,15.4),(lerp(10,6.,ss(.4,.9,w)),3.8,12.5),.7,t+2)
            gr=ss(0,.36,w);so=1-ss(.52,.86,w);R=.20*np.clip((gr*1.1-np.linspace(0,1,50))*12,0,1)[None]*so*np.ones((nf,1));upd(FO,boru(FP,np.maximum(R,1e-3),8)[0])
            for i,o in enumerate(AL):koy(o,ap[i]+[((t*1.6+i*3)%30)-15-ap[i,0],0,.5*math.sin(t+i)],1,ae[i]+t*.3)
            koy(HA,(0,3.5,0),9.*ol*(1-.4*w)+1e-3);bak((7*math.sin(-.3+.6*w),-lerp(64,54,w),3),(0,0,lerp(.8,0,w)));anc('hir',a0+[0,-1.4,0]);anc('trom',(2.9,-4.4,1.6));anc('b',(0,0,0))
        else:
            w=(u-.53)/.47;F_.kare(0,.45-.15*w,.50-.22*w,0,t=t,isir=(10.6,.12),yara=1.);y0=F_.yuz(10.6,.12,.15);x=12.2
            L.kare([(20.5,-13.4,-4.3),(17.5,-15.4,-4.2),(13.,-15.2+.2*math.sin(t),-4.1),(9.,-13.2,-4.1),(6.2,-12.4,-4.2),(4.,-14.,-4.4)],1.55,1.,.5,t,duz=(0,0,-1))
            P=[];R=[]
            for i in range(16):
                q=(i/16+t*.42)%1
                if q<.62:z=q/.62;aa=.12-1.15*z;p=F_.yuz(10.6+.3*math.sin(z*3),aa,.10);r=.20+.30*z
                else:z=(q-.62)/.38;p=F_.yuz(10.7,-1.03,.10)+np.array([0,0,-1.9*z*z]);r=.50
                P.append(p);R.append(r)
            DM.kare(P,R);rr=np.hypot(gxy[:,0]-10.7,(gxy[:,1]+2.9)*1.1);st=np.clip((1.6+2.6*w+.7*vn(np.c_[gxy,0*rr],.8)-rr)*1.6,0,1);renk_yaz(gz,mx_(C('#eef0ea'),C('#a81220'),st*.92));cek(lerp(66,88,ss(0,.8,w)),lerp(.34,.12,w),lerp(.30,.34,w),(lerp(10.5,7.,w),-3,-1.2),-.10);anc('hir',y0);anc('trom',y0);anc('b',y0)
    return kare
def v10():
    """sülüğün bağırsağındaki bakteriler; antibiyotik"""
    lens(32);ortam();F_=Parmak();I=Ic();L=Suluk(camsi=True,alfa=.30);g=np.random.default_rng(6);n=120;f=g.random(n);v,fc=kure(1,2);b=v*[.20,.20,.20];b[:,2]+=np.sign(v[:,2])*.24;BK=Cok(n,b,fc,mat('bak','#7dff4a','#f6ffd8',1.,.2,ic=.75));g2=g.normal(0,1,(n,3)).clip(-1.6,1.6);e=g.uniform(0,6,(n,3));na=90;AB=Toplu(na,mat('ab','#6fd0ff','#ffffff',1.,.15,ic=1.1),2);fa=g.random(na);ga=g.normal(0,1,(na,3)).clip(-1.5,1.5);kac=f<.34;hx=g.uniform(-3.6,4.0,n);hz=g.uniform(-2.9,1.6,n)
    def kare(u,t):
        k=ss(.26,.56,u);ol=ss(.66,.92,u);F_.kare(1,.55,.55-.1*ol,0,t=t);I.kare(t,.45,1,1,parA=.7,tk=1,koyu=.5);I.aly(I.A,I.Ar,t,.4,1);L.kare(tutun(F_,t=t),1.9,.75,1.,t)
        i=((.30+.48*((f*7)%1))*(L.n-1)).astype(int);r=(L.r[i]*.42)[:,None];P=L.P[i]+L.N[i]*g2[:,:1]*.55*r+np.array([0,1.,0])*g2[:,1:2]*.5*r+.12*np.sin(t*3+e);w=np.clip(k*1.7-f*2.,0,1)*kac;ag=L.P[0];j=(i*(1-np.clip(w*2,0,1))).astype(int);P2=L.P[j]+g2*[.1,.1,.1];hd=np.c_[hx,np.full(n,-3.0),hz];z=np.clip(w*2-1,0,1)[:,None];P2=np.where(w[:,None]>.5,ag*(1-z)+hd*z+.10*np.sin(t*4+e),P2);P=np.where(w[:,None]>0,np.where(w[:,None]<.12,P*(1-w[:,None]/.12)+P2*w[:,None]/.12,P2),P)
        s=np.where(kac&(w>.5),np.clip(1-(ol*1.5-f*1.4),0,1),1.);gz=kac&(P[:,0]>4.7)&(P[:,0]<10.2)&(P[:,1]>-4.9);BK.kare(P,np.where(gz,1e-4,s*(1.+.0*f)),don(e+t*.8))
        q=(fa+t*.30)%1;A_=I.A[np.clip(q*89,0,89).astype(int)];yy=ss_(q,.5,.8)[:,None];P=A_+[0,-.75,0]+ga*[.2,.1,.25]+np.c_[0*q,-.25*yy[:,0],(1.6+1.4*ga[:,2])*yy[:,0]];AB.kare(P,.17*np.clip(ss(.56,.72,u)*1.5-fa*.5,0,1)*np.minimum(1,np.minimum(q,1-q)*10)*(P[:,0]<4.6)+1e-4)
        cek(lerp(72,104,ss(.22,.50,u))-14*ss(.62,.95,u),lerp(.30,-.16,ss(0,.8,u)),lerp(.22,.12,u),(lerp(4.5,1.5,ss(.2,.5,u))-1.5*ss(.6,1,u),0,lerp(8.,2.8,ss(.2,.5,u))-1.2*ss(.6,1,u)),-.08);anc('bak',L.P[260]+np.array([0,-1.6,0]))
    return kare
_fon=fon
def v11():
    """kan kaybı; böbrek -> kemik iliği"""
    global BG,fon
    BG=(.0016,.0062,.0078);fon=lambda d=900,g=1.,renk=None:_fon(d,.62,PET)
    return govde_sahne([(0,(64,.42,.05,(28,-2,9))),(.14,(58,.50,.05,(29,-3,7))),(.40,(150,-.10,.04,(6,0,38))),(.54,'bobrek_on'),(.68,'bobrek_on'),(.86,'bacak'),(1,(72,.25,.03,(9,0,-8)))],akis=[('el','kalp','#ff4a4a',.02,.30,60),('bobrek','ilik','#ffd24a',.62,.84,120)],parla={'bobrek':[(.42,0),(.54,1.1),(.9,.3)],'ilik':[(.74,0),(.88,1.2)],'kalp':[(0,.4),(.3,.2)]},nabiz=(1.5,),gizle=('mide','bagirsak','karaciger','safra'))
def v12():
    """yeni damarlar kesiği aşar"""
    lens(32);ortam();F_=Parmak();I=Ic();g=np.random.default_rng(12);n=22;K=60;q=np.linspace(0,1,K);P=[]
    for i in range(n):
        x0=XC+g.uniform(.9,6.);x1=XC-g.uniform(.9,6.);z0=np.interp(x0,I.V[:,0],I.V[:,2])-.1 if i%3 else g.uniform(-1.9,.6);z1=np.interp(x1,I.V[:,0],I.V[:,2])-.1 if i%3 else g.uniform(-1.9,.6);h=g.uniform(-2.6,1.1) if i%3 else g.uniform(-.8,.8);P.append(np.c_[x0+(x1-x0)*q+.15*np.sin(q*11+i),-2.55-.75*np.sin(q*math.pi)-.06*i/n+.10*np.sin(q*9+i*2),z0+(z1-z0)*q+h*np.sin(q*math.pi)+.16*np.sin(q*13+i*3)])
    P=np.array(P);f=g.uniform(0,.45,n);R=g.uniform(.13,.27,n);m=akim_kat(vet('#e0e8ff',.6,.2,.16,.05,2.,1.),1.1,('#401060','#8a6aff','#e8d8ff'));o=ob(mesh('yeni',*boru(P,.1,9),m,col=np.tile(mx_(C('#6a6ae8'),C('#c86ad0'),g.random(n)).repeat(K*9,0),(1,1))));akim_ac(o);w_=np.tile(np.repeat(q,9),n);i_=np.repeat(np.arange(n),K*9);KV=Cok(70,*(lambda v,f,_:(v/R0,f))(*rbc(8,18)),mat('alk3','#a81a48','#ff9ab0',.8,.25,ic=.35));kf=g.random(70)
    def kare(u,t):
        gr=np.clip((ss(.04,.60,u)*1.5-f)/1.0,0,1);b=ss(.25,.95,u);F_.kare(1,.45-.38*b,.45*(1-b),.55*b,dik=1-.5*b,t=t);I.kare(t,.35*(1-b),1,1,parA=.8,tk=1-.6*b,koyu=.4*(1-b));I.aly(I.A,I.Ar,t,.42,1);fr=np.clip((gr[:,None]*1.06-q[None])*16,0,1);Ry=R[:,None]*fr**.5*(1+.12*np.sin(q*20+t*3));upd(o,boru(P,np.maximum(Ry,1e-3),9)[0]);uc=np.exp(-((w_-gr[i_])/.07)**2)*(gr[i_]<.99);ak=ss(.55,.7,u)*np.exp(-(((w_-t*.8+i_*.37)%1-.5)/.12)**2)*.6;akim_yaz(o,np.maximum(uc,ak))
        k=(kf+t*.35)%1;j=np.arange(70)%n;p=P[j,np.clip(k*59,0,59).astype(int)];KV.kare(p+[0,-.26,0],.20*(ss(.56,.72,u)*1.2>kf)*np.minimum(1,np.minimum(k,1-k)*12)+1e-4,don(np.c_[kf*9,kf*5,kf*7]+t))
        cek(lerp(66,44,ss(0,.50,u))+30*ss(.62,1,u),lerp(.22,-.12,u),lerp(.12,.08,u),(lerp(0,XC+.2,ss(0,.5,u))+4*ss(.62,1,u),0,.3),-.12);anc('yeni',(XC,-3.5,2.1))
    return kare
def v7():
    """154 parmak; sonra iyileşmiş parmak"""
    lens(32);ortam(ort=False);A=Kume();v,f=kure(1,3);b=v*[.36,.36,.36];b[:,2]=np.where(v[:,2]>0,b[:,2]+.55,b[:,2]*.6-.45);t_=v*[.24,.12,.30]+[0,-.30,.60];n=154;g=np.random.default_rng(3);i=np.arange(n);PZ=np.c_[(i%11-5)*1.42,0*i,11.2-(i//11)*1.95];iyi=np.ones(n,bool);iyi[g.permutation(n)[:30]]=False;m1=mat('p1','#f0a080','#ffe8d8',.5,.3,ic=.18);m0=mat('p0','#4a4058','#a8a0c0',.5,.4,ic=.05);tm=mat('pt','#ffe0d4','#ffffff',.5,.15,ic=.20);t0=mat('pt0','#6a6078','#c0b8d0',.5,.2,ic=.05);K1,K0,T1,T0=Cok(124,b,f,m1),Cok(30,b,f,m0),Cok(124,t_,f,tm),Cok(30,t_,f,t0);KA=Cok(30,b,f,m1);f_=g.random(n);A.bitti()
    B=Kume();ob(mesh('ort',*(lambda X,Y,p:(np.c_[p[:,:2],-5.9+1.3*np.exp(-vn(p*[.05,.10,0],1.)**2*14)+.9*vn(p,.085)-1.5*np.exp(-(p[:,1]/9)**2)],izgara(160,200)))(*(lambda X,Y:(X,Y,np.c_[X.ravel(),Y.ravel(),0*X.ravel()]))(*np.meshgrid(np.linspace(-70,70,160),np.linspace(-95,80,200),indexing='ij'))),et('ortu','#125a50','#0c4038','#6fc8b8',.16,.85,ic=.01,lek=.12,tb=.22,to=5.,coat=0)));F_=Parmak();B.bitti()
    def kare(u,t):
        k=u<.47;A.gor(k);B.gor(not k)
        if k:
            w=u/.47;s=np.clip((ss(0,.34,w)*1.4-f_)*4,0,1)*.92;so=ss(.40,.58,w);P=PZ+np.c_[0*i,0*i,.06*np.sin(t*3+i)];K1.kare(P[iyi],s[iyi]*(1+.10*so)+1e-4);T1.kare(P[iyi],s[iyi]*(1+.10*so)+1e-4);q=s[~iyi]*(1-.14*so)+1e-4;K0.kare(P[~iyi],q*(so>.5)+1e-4);T0.kare(P[~iyi],q+1e-4);KA.kare(P[~iyi],q*(so<=.5)+1e-4);bak((8*math.sin(-.5+w),-lerp(106,97,w),0),(0,0,-2.1))
        else:
            w=(u-.47)/.53;F_.kare(0,0,0,.55,dik=.14,t=t,dikis=False);cek(lerp(72,112,ss(0,.9,w)),lerp(-.25,.22,w),lerp(.18,.26,w),(lerp(-1.,1.5,w),0,.6),-.14)
        anc('x',(0,0,0))
    return kare
exec(RUN)
