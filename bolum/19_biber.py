import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
KAP='#ffb020';ATS=('#5a1000','#ff5a18','#ffe0a0')   # kapsaisin rengi, sinir ateşi
def koy(o,p,s=1.,r=None):
    o.location=Vector(np.asarray(p,float).tolist());o.scale=(max(s,1e-3),)*3 if np.ndim(s)==0 else s
    if r is not None:o.rotation_euler=r
def bos():E=bpy.data.objects.new('bos',None);S.collection.objects.link(E);return E
def kapsa(r=.4,ic=.45):
    """kapsaisin: halka başlı, uzun kuyruklu molekül; baş 0'da, kuyruk +z"""
    v,f=kure(1,2);p=[(.62*math.cos(a),0,.62*math.sin(a),.42) for a in np.arange(6)*math.pi/3]+[(-1.05,0,-.75,.34),(0,0,1.25,.34),(.38,0,1.75,.36),(0,0,2.3,.32),(.38,0,2.85,.32),(0,0,3.4,.32),(.38,0,3.95,.3)];return mesh('kps',np.concatenate([v*q[3]*r+np.array(q[:3])*r for q in p]),np.concatenate([f+i*len(v) for i in range(len(p))]),mat('kps',KAP,'#fff4c8',.8,.22,ic=ic))
class Tel:
    """parlayan sinir ağı: yollar (kök→uç); kare(fn(w,i)) ateş düzeyi"""
    def __init__(o,yollar,R,K=50,ns=8,renk='#ffd86a'):
        P=np.array([_yolk(p,K) for p in yollar]);n=len(P);R=np.broadcast_to(np.asarray(R,float).reshape(-1,1)*np.linspace(1,.45,K),(n,K));m=akim_kat(vet('#fff6c8',.6,.28,.16,.1,2.,.8),1.5,ATS);v,f=boru(P,R,ns);o.o=ob(mesh('tel',v,f,m,col=np.tile(C(renk),(len(v),1))));akim_ac(o.o);o.w=np.tile(np.repeat(np.linspace(0,1,K),ns),n);o.i=np.repeat(np.arange(n),K*ns);o.P=P
    def kare(o,fn):akim_yaz(o.o,fn(o.w,o.i))
def biber_yol(L=12.,e=2.2,n=90):z=np.linspace(0,1,n);return np.c_[e*np.sin(z*2.4)*z,0*z,-L*z]
def biber(L=12.,R=1.75,e=2.2,renk=('#e0201c','#8e0c12')):
    """bütün kırmızı biber: sap tepesi 0, uç aşağıda; döner boş nesne"""
    E=bos();P=biber_yol(L,e);z=np.linspace(0,1,90);r=R*np.interp(z,[0,.03,.12,.3,.6,.88,1],[.55,.86,1.,.98,.72,.3,.03]);r=np.convolve(np.pad(r,4,'edge'),np.ones(9)/9,'valid');v,f=boru([P],r[None],36);a=np.tile(np.arange(36),90)*2*math.pi/36;c=P.repeat(36,0);v=c+(v-c)*(1+.035*np.sin(a*3+z.repeat(36)*2))[:,None];ob(mesh('bbr',v,f,et('bbr',renk[0],renk[1],'#ffc0a0',.6,.12,ic=.10,lek=.18,tb=.04,to=.6,coat=1.))).parent=E
    ye=et('sap','#4f9a34','#2c6a20','#d8ffb0',.5,.35,ic=.08,lek=.8,tb=.2);v,f=kure(1,4);a=np.arctan2(v[:,1],v[:,0]);ob(mesh('cnk',v*[R*.98,R*.98,.62]*(1+.10*np.cos(a*5))[:,None]+[0,0,-.05],f,ye)).parent=E;q=_yolk([(0,0,.3),(-.1,0,1.6),(-.9,-.2,3.2)],24);tek(q,np.interp(np.linspace(0,1,24),[0,.15,.8,1],[.55,.30,.26,.36]),'sap',ye,12).parent=E;return E
def beyin_(r=.62,yer=(0,0,0)):
    """tek parça beyin; döner (nesne, malzeme)"""
    b,fb=kure(1,6);x=b[:,0];g_=b*[6.3,8.0,5.7];g_[:,2]+=np.where(g_[:,2]<-1.6,(-1.6-g_[:,2])*.42,0);q1,q2=_kivrim(g_);ya=np.exp(-(x/.045)**2)*(b[:,2]>-.25);g_=g_*(1-.15*q1-.07*q2-.24*ya)[:,None];k=np.clip(.9*q1+.5*q2+ya,0,1)[:,None];m=vet('#ffd8d0',.45,.28,.10,.12,1.2,1.);return ob(mesh('beyin',g_*r,fb,m,col=C('#f0a8a0')*(1-.88*k)+C('#7a1626')*.8*k),yer),m
class Dil:
    """papillalı dil, ucu kameraya (-y). z(x,y) üst yüz; yer: dikey kaydırma"""
    def __init__(o,alfa=.55,h=.26,yer=0.):
        fn=lambda P:_sm(_el(P,(0,1.,-1.4),(5.,7.4,2.2)),_el(P,(0,6.5,-1.9),(5.6,6.5,3.2)),1.5)+.34*np.exp(-(P[...,0]/.5)**2)*np.clip((P[...,2]+1.6)/1.5,0,1)*np.clip((P[...,1]+5.5)/3,0,1);v,f=_ag(fn,((-6.5,6.5),(-7.5,13),(-5.8,2)),h)
        o.m=et('dil','#f0837e','#c84a54','#ffd8cc',.6,.25,ic=.10,lek=.7,tb=.2,to=2.2,coat=1.,alfa=alfa);o.o=ob(mesh('dil',v,f,o.m),(0,0,yer));o.o.visible_shadow=False;g=np.random.default_rng(3);nn=norm_(o.o);nn=nn*np.sign(nn[np.argmax(v[:,2]),2]);k=np.flatnonzero((nn[:,2]>.35)&(v[:,1]<9));o.t=v[k]+[0,0,yer];i=g.choice(k,min(900,len(k)),False);r=g.uniform(.10,.19,len(i));a,b=toplar(v[i]+nn[i]*.05,r,2);ob(mesh('pap',a,b,mat('pap','#ffb0a4','#fff0e6',.6,.3,ic=.12)),(0,0,yer)).visible_shadow=False
    def z(o,x,y):return float(o.t[np.argmin((o.t[:,0]-x)**2+(o.t[:,1]-y)**2),2])
def v1():
    """biber dile değer; sinir ateşi beyne tırmanır, beyin 'yangın' sanır"""
    lens(34);fon(renk='#5a1418');isik(2.1,1.05);D=Dil(.62,yer=-7.2);tm=np.array([1.2,-2.6,D.z(1.2,-2.6)]);B=biber(9.5,1.35,1.6);BY,bm=beyin_(.60,(0,2.,7.2));g=np.random.default_rng(2);kk=np.array([0,8.4,-8.6])
    Y=[[kk,(x*.5,4.5,-8.5),(x*.9,y+2,-8.),(x,y,D.z(x,y)-.15)] for x,y in [(1.2,-3.6),(-1.4,-3.8),(2.8,-1.6),(-2.9,-1.4),(.2,-5.0),(3.4,1.),(-3.6,1.4),(1.6,1.2),(-1.5,.8)]];AG=Tel(Y,.15,50);UP=Tel([[kk,(s*1.4,8.6,-4.),(s*1.2,6.2,.4),(s*.35,3.2,5.4)] for s in(1,-1)],.36,60,10)
    n=70;KP=Toplu(n,mat('kp',KAP,'#fff4c8',.8,.2,ic=.7),2);kd=np.c_[g.uniform(-4.2,2.4,n),g.uniform(-2.0,3.2,n)];kf=g.random(n);kz=np.array([D.z(tm[0]+a,tm[1]+b)+.2 for a,b in kd]);HL=[ob(mesh('hl',*kure(1,3),parla_mat(c,g_))) for c,g_ in(('#ff7a20',1.8),('#ff5a18',.8))]
    def kare(u,t):
        q=ss(-.10,.16,u);g_=ss(.40,.56,u);koy(B,tm+np.array([3.3,-.4,8.9])*[-1,1,1]+np.array([-3.,-1,9.])*(1-q)+np.array([-9,-1,11.])*g_,1.,(0,-.36-.10*(1-q),math.pi*0+.2*math.sin(t)));d=ss(.14,.34,u)
        a=np.clip((u-.16-.12*kf)*8,0,1);KP.kare(np.c_[tm[0]+kd[:,0]*a,tm[1]+kd[:,1]*a,kz],.20*a*(1+.15*np.sin(t*5+kf*30))+1e-4);b=ss(.20,.44,u);AG.kare(lambda w,i:(b>1-w)*(.55+.40*np.sin(w*16+t*13+i))*np.where(np.isin(i,(0,1,2,4)),1.,.65*ss(.3,.45,u)));c=ss(.38,.58,u);UP.kare(lambda w,i:(w<c)*(.62+.38*np.sin(w*18-t*13+i)))
        k=ss(.54,.68,u)*(1+.12*math.sin(t*11));bm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.10+.75*k;koy(HL[0],tm+[0,0,.2],1.7*d*(1+.15*math.sin(t*12)));koy(HL[1],(0,9.,7.4),8.4*k);HL[1].hide_render=bool(k<.02);BY.rotation_euler=(0,0,.5+.25*math.sin(t*.5));kamera(lerp(lerp(33,30,ss(0,.2,u)),42,ss(.32,.56,u)),lerp(-.34,.16,u),lerp(.34,.14,ss(.3,.6,u)),(0,0,lerp(-4.2,-.6,ss(.30,.56,u))))
    return kare
def v2():
    """biber kesiti: beyaz damarda kapsaisin; ısırınca dökülür, dile yayılır"""
    lens(34);fon(renk='#5a1c14');isik(2.0,1.1);L,R=17.,4.1;zt=8.8;rr=lambda z:R*np.interp((zt-z)/L,[-.02,.0,.05,.16,.36,.66,.9,1.0],[.0,.55,.86,1.,.95,.70,.32,.02]);ex=lambda z:.9*np.sin(np.clip((zt-z)/L,0,1)*3.)
    def dis(P,o=0.):r=np.maximum(rr(P[...,2])-o,.02);a=np.arctan2(P[...,1],P[...,0]-ex(P[...,2]));d=np.hypot(P[...,0]-ex(P[...,2]),P[...,1]);return (d-r*(1+.05*np.sin(a*3+.6)))*.85
    zk=lambda P:-1.9+.45*np.sin(P[...,0]*2.1)+.3*np.sin(P[...,0]*4.7+P[...,1]*3)
    def kab(P,alt):D=np.maximum(np.maximum(dis(P),-dis(P,.62)),-P[...,1]);D=np.maximum(np.maximum(D,P[...,2]-8.6),-7.75-P[...,2]);return np.maximum(D,(P[...,2]-zk(P)) if alt else (zk(P)-P[...,2]))
    def dam(P,alt):
        z=P[...,2];r=rr(z);x=P[...,0]-ex(z);k=np.clip((z+6.5)/3,0,1);A=np.abs(x+.35*np.sin(z*1.1))-(.62+1.9*np.clip((z-4.6)/3.2,0,1)**2)*k;D=np.maximum(A,np.abs(P[...,1]-.9)-.7)
        for s in(-1,1):D=_sm(D,np.maximum(np.abs(P[...,1]-1.3-.25*np.sin(z*2+s))-.30,np.maximum(np.abs(x-s*r*.36)-r*.30,-(z+4.5))),.5)
        D=np.maximum(np.maximum(D,dis(P,.35)),z-8.)+.10*np.sin(z*3.1+x*2);return np.maximum(D*.8,(z-zk(P)) if alt else (zk(P)-z))
    em_=vet('#ffd0b0',.5,.16,.10,.06,1.5,1.);dm=et('dmr','#fff0cc','#f4cf8e','#ffffff',.6,.3,ic=.14,lek=.8,tb=.25,to=1.8);ALT=bos();UST=bos();DV=None
    for alt,E in((0,UST),(1,ALT)):
        v,f=_ag(lambda P:kab(P,alt),((-5.6,5.6),(-.4,5),(-9.2,9.2)),.15);d=dis(v);k=(ss_(d,-.16,-.03)*(v[:,1]>.12))[:,None];ic=ss_(d,-.45,-.60)[:,None];ob(mesh('kab',v,f,em_,col=C('#c8141a')*k+(1-k)*(C('#ff7a4a')*(1-ic)+C('#ff9a5a')*ic))).parent=E
        v,f=_ag(lambda P:dam(P,alt),((-5.6,5.6),(-.4,5),(-9.2,9.2)),.17);ob(mesh('dam',v,f,dm)).parent=E;DV=v if DV is None else DV
    ye=et('sap','#4f9a34','#2c6a20','#d8ffb0',.5,.35,ic=.08,lek=.8,tb=.2);v,f=kure(1,4);ob(mesh('cnk',v*[2.5,2.3,.9],f,ye),(0,1.2,8.9)).parent=UST;tek(_yolk([(0,1.2,9.),(-.2,1.,11.5),(-1.6,.6,14)],24),np.linspace(.8,.55,24),'sap',ye,14).parent=UST
    g=np.random.default_rng(4);j=DV[(DV[:,1]<.55)&(DV[:,2]>-1.2)&(DV[:,2]<7.6)];cm=et('cek','#ffe9b0','#e8c070','#ffffff',.6,.3,ic=.10,lek=1.,tb=.1);v,f=kure(1,3);cv=v*[.62,.24,.55]
    for p in sec(26,((-3.2,3.2),(-.1,.5),(-1.,6.4)),1.15,kabul=lambda p:.9<abs(p[0]-ex(p[2]))<rr(p[2])-1.1):ob(mesh('ck',cv,f,cm),p,(g.uniform(-.4,.4),g.uniform(0,3),g.uniform(-.4,.4))).parent=UST
    n=230;P0=j[g.choice(len(j),n)]+[0,-.16,0];kf=g.random(n);KP=Toplu(n,mat('kp',KAP,'#fff4c8',.9,.15,ic=.55),2);dz=-22.;D=Dil(1.,yer=dz);s2=np.c_[g.uniform(-3.7,3.7,n),g.uniform(-4.6,4.,n)];SN=np.array([[a,b,D.z(a,b)+.22] for a,b in s2]);r=g.uniform(.13,.30,n);jk=int(np.argmin(np.abs(s2-[-.8,-2.2]).sum(1)))
    def kare(u,t):
        k=np.clip((u-.26-.26*kf)*7,0,1);b=ss(.58,.74,u);ALT.location=(2.4*b,-1.5*b,-9.*b-3*b*b);ALT.rotation_euler=(.5*b,.9*b,0);ALT.scale=(1-ss(.70,.80,u)+1e-3,)*3;q=np.clip((u-.62-.12*kf)/.17,0,1);w=q**1.6;P=P0*(1-w[:,None])+SN*w[:,None];P[:,1]-=2.2*np.sin(q*math.pi);P=P+.05*np.sin(t*3+kf[:,None]*[40,50,60]);KP.kare(P,r*k*(1+.45*q)*(1+.12*np.sin(t*5+kf*30))+1e-4);y=ss(.60,.82,u);kamera(lerp(lerp(36,24,ss(.0,.34,u)),26,y),lerp(-.30,.20,u),lerp(.05,.46,y),(0,0,lerp(lerp(.8,3.2,ss(0,.34,u)),dz-.6,y)));anc('damar',(.2,-.2,3.6));anc('kap',SN[jk])
    return kare
class Zar:
    """hücre zarı kesiti (15_darbe'den): çift sıra lipit. kare(t,gerilme,delikler [(x,yarıçap)])"""
    def __init__(o,nx=58,ny=8,ad=.92,y0=-1.4,renk=('#ff8f86','#ffb6a6')):
        g=np.random.default_rng(1);x=(np.arange(nx)-(nx-1)/2)*ad;y=y0+np.arange(ny)*ad*1.02;X,Y=np.meshgrid(x,y,indexing='ij');X=X+(np.arange(ny)%2)[None]*ad*.5;o.X=X.ravel()+g.normal(0,.05,nx*ny);o.Y=Y.ravel()+g.normal(0,.05,nx*ny);o.n=nx*ny;o.f=g.uniform(0,6.28,o.n);m=mat('lip',renk[0],'#ffe4da',.7,.25,ic=.12,tane=.15,tolc=2.);o.B=Toplu(2*o.n,m,2,True);o.q=np.linspace(0,1,7);tm=mat('kuy','#ffd9a0','#fff6e0',.5,.4,ic=.10);i=np.flatnonzero(o.Y<y0+3.2*ad);o.ku=i;o.T=ob(mesh('kuy',*boru(np.zeros((4*len(i),7,3))+o.q[None,:,None],.09,5),tm))
    def kare(o,t,ger=0.,delik=()):
        x=o.X*(1+.10*ger);y=o.Y.copy();it=np.zeros(o.n)
        for dx,r in delik:d=np.hypot(x-dx,(y+.6)*.8)+1e-6;k=r*np.exp(-(d/(1.6+1.5*r))**2);x=x+(x-dx)/d*k*1.15;y=y+(y+.6)/d*k*.55;it+=np.exp(-((d+k-r*1.05)/.85)**2)*min(1,r)
        z=.45*np.sin(x*.22+t*.9)+.18*np.sin(x*.5-t*.6);h=1.75*(1-.14*ger);bk=.12*np.sin(t*2.2+o.f);it=np.clip(it,0,1);us=np.c_[x,y,z+h*(1-.2*it)+bk];al=np.c_[x,y,z-h*(1-.2*it)-bk];o.B.kare(np.r_[us,al],.47);i=o.ku;w=o.q[None,:,None];L=[]
        for A,s in((us,-1),(al,1)):
            for e in(-.17,.17):p=A[i];b=p+np.c_[np.full(len(i),e*1.3)+.12*np.sin(t*2+o.f[i]),0*i,s*(h-.15)*np.ones(len(i))];L.append(p[:,None]*(1-w)+b[:,None]*w+np.stack([e*np.sin(w[...,0]*math.pi)+.10*np.sin(w[...,0]*7+o.f[i][:,None]),0*w[...,0]+0*o.f[i][:,None],0*w[...,0]+0*o.f[i][:,None]],-1))
        upd(o.T,boru(np.concatenate(L),.09,5)[0])
class Kapi:
    """zara gömülü TRPV1: dört alt birim, ortası açılır. kare(t,ac,yer,isil)"""
    def __init__(o,renk='#7f8cff',r=1.45):
        o.r=r;o.O=[];o.m=mat('trp',renk,'#ffffff',.9,.22,ic=.16,tane=.2,tolc=2.)
        for i in range(4):
            P=[_yolk([(a,b,-3.3),(a*1.1+.1,b,-1),(a*.95,b+.1,1.2),(a*1.15,b,2.8)],26) for a,b in((-.55,-.35),(.55,-.35),(-.5,.45),(.5,.45),(0,.05))]+[_yolk([(-.6,.1,-3.4),(-.9,.3,-4.6),(.3,.5,-5.2),(.9,.2,-4.2)],26)];v,f=boru(np.array(P),np.full(6,.50),12);v=v+np.c_[gur(v,1.2,.08),gur(v+5,1.2,.08),0*v[:,0]];o.O.append(ob(mesh('alt',v,f,o.m)))
    def kare(o,t,ac,yer=(0,0,0),isil=0.):
        for i,x in enumerate(o.O):a=i*math.pi/2+math.pi/4;R=o.r*(.92+.62*ac);x.location=(yer[0]+R*math.sin(a),yer[1]-R*math.cos(a),yer[2]);x.rotation_euler=(.10*ac*math.cos(a),.10*ac*math.sin(a),a+.35*ac)
        o.m.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.16+.5*isil
def v3():
    """kapsaisin zara girer, kapıya oturur; kalsiyum içeri dolar"""
    lens(34);fon(renk='#3a1444');isik(1.9,1.05);dip(140,11.,('#8a4a7a','#5a2a5a'),'#2c1030');Z=Zar();K=Kapi();g=np.random.default_rng(5);KM=kapsa(.42);OB=[(ob(KM),np.array([g.uniform(-9,9),g.uniform(-3.5,1),g.uniform(6,15)]),g.uniform(0,6.28,3)) for _ in range(15)]
    YR=[(-3.1,-1.9,.6),(3.2,-1.8,.5)]+[(x,-1.9+.3*(i%2),.7) for i,x in enumerate((-7.8,-5.6,6.2,8.4,-10,10.5))];nc=150;CA=Toplu(nc,mat('ca','#5ad8ff','#ffffff',.8,.2,ic=.5),2);c0=np.c_[g.uniform(-9,9,nc),g.uniform(-3,2,nc),g.uniform(3.4,15,nc)];cf=g.random(nc);PF=ob(mesh('pf',*kure(4.6,3),parla_mat('#ffb040',.5)))
    def kare(u,t):
        ac=ss(.46,.58,u);Z.kare(t,0.,[(0,3.3+.6*ac)]);K.kare(t,ac*(1+.05*math.sin(t*6)),(0,-.4,0),.6*ss(.36,.5,u)*(1+.2*math.sin(t*8)))
        for i,(o,p,r) in enumerate(OB):
            if i<len(YR):a=.02+.035*i;q=ss(a,a+.20,u);y=np.array(YR[i]);w=ss(.55,1,q);koy(o,p*(1-q)+y*q+.12*np.sin(t*1.7+r)*(1-.6*q),1.,tuple(np.array(r+t*.6*(1-q))*(1-w)+np.array([0,0,.3*i])*w))
            else:koy(o,p+.5*np.sin(t*.8+r),.9,r+t*.4)
        q=np.clip((u-.52-.34*cf)/.16,0,1);a=np.clip(q/.45,0,1)[:,None];kp=np.c_[.25*np.sin(cf*50),-.5+.25*np.cos(cf*31),3.2+0*cf];ic=kp*[1,1,-1.6];sn=np.c_[(cf*7919%1-.5)*13,-3+4*(cf*331%1),-7-8*(cf*127%1)];m=np.clip((q-.45)/.2,0,1)[:,None];b2=np.clip((q-.62)/.38,0,1)[:,None];P=c0*(1-a)+kp*a;P=P*(1-m)+ic*m;P=P*(1-b2)+sn*b2+.15*np.sin(t*2+c0*3);CA.kare(P,.36);koy(PF,(0,-.4,0),ss(.34,.48,u)*(1-.5*ss(.6,.9,u)));kamera(lerp(29,35,ss(.3,.8,u)),lerp(-.34,.22,u),lerp(.26,.12,u),(0,0,lerp(1.4,-1.6,ss(.35,.85,u))));anc('kap',np.array(OB[0][0].location)+[0,-.4,.6]);anc('ca',(1.4,-2.,-7.5))
    return kare
def v8():
    """aynı kapı: önce kızgın sıcakta, sonra serinde kapsaisinle açılır; yanda termometre"""
    lens(34);fon(renk='#5a1410');isik(1.9,1.05);dip(120,11.,('#8a4a5a','#5a2a3a'),'#2c1020');Z=Zar();K=Kapi();g=np.random.default_rng(5);KM=kapsa(.42);OB=[(ob(KM),np.array([g.uniform(-6,6),-2.5,g.uniform(9,16)]),np.array(y)) for y in((-3.1,-1.9,.6),(3.2,-1.8,.5),(5.8,-1.6,.7))]
    E=bos();cm=mat('cam','#dff0ff','#ffffff',1.,.06,ic=.06,camsi=True,alfa=.16);z=np.linspace(-6.,7.2,60);o=tek(np.c_[0*z,0*z,z],np.sqrt(np.clip(1-((np.abs(z-.6)-5.9)/.72).clip(0)**2,.02,1))*.72,'cam',cm,24);o.visible_shadow=False;o.parent=E;sm=mat('civ','#ff2a1c','#ffc0a0',.6,.2,ic=.5);ob(mesh('haz',*kure(1.25,4),sm),(0,0,-6.2)).parent=E;q=np.linspace(0,1,8);col=tek(np.c_[0*q,0*q,q],.38+0*q,'kol',sm,16);col.parent=E;bm=mat('cz','#ffffff','#ffffff',.3,.4,ic=.5)
    for i,h in enumerate(np.linspace(-3.8,6.2,11)):tek(np.array([(.80+(1.15 if i%5==0 else .6)*w,-.2,h) for w in np.linspace(0,1,4)]),.07,'cz',bm,6).parent=E
    E.location=(-4.2,-6.,1.2);E.scale=(.62,)*3;n=120;IS=Toplu(n,parla_mat('#ff7a28',1.6),2);ip=np.c_[g.uniform(-9,9,n),g.uniform(-3.4,3,n)];fr=g.random(n);SG=Toplu(70,mat('ca','#5ad8ff','#ffffff',.8,.2,ic=.5),2);sf=g.random(70);r0,r1=np.array(linlin('#ff2a1c')),np.array(linlin('#3aa8ff'))
    def kare(u,t):
        s=ss(.08,.32,u)*(1-ss(.50,.60,u));k=ss(.66,.78,u);ac=max(ss(.32,.40,u)*(1-ss(.50,.58,u)),ss(.76,.84,u));Z.kare(t,.0,[(0,3.3+.6*ac)]);K.kare(t,ac*(1+.05*math.sin(t*6)),(0,-.4,0),.8*max(s*ss(.3,.4,u),k))
        z=lerp(-2.6,3.9,s)+.06*math.sin(t*6);col.location=(0,0,-5.6);col.scale=(1,1,z+5.6);sm.node_tree.nodes['RENK'].outputs[0].default_value=(*(r1*(1-s)+r0*s),1)
        w=(fr+t*.35)%1;IS.kare(np.c_[ip[:,0]+.4*np.sin(t*2+fr*20),ip[:,1],-12+24*w],(.75*np.sin(w*math.pi)*s)+1e-4)
        for i,(o,p,y) in enumerate(OB):q=ss(.54+.03*i,.72+.03*i,u);koy(o,p*(1-q)+y*q+.1*np.sin(t*2+i),1.,(3*(1-q)+t*.4*(1-q),2*(1-q),i*.3))
        q=(sf+t*.55)%1;b=np.abs(q*2-1);SG.kare(np.c_[(1.6+1.8*b)*np.sin(sf*60)*b+.25*np.sin(sf*50),-.5+.2*np.cos(sf*70),9-18*q],.32*np.sin(q*math.pi)**.4*(ac>.4)*min(1,ac)+1e-4);kamera(lerp(31,29,u),.10*math.sin(t*.4)+lerp(-.10,.10,u),.08,(-1.5,0,.3))
    return kare
# ---------- beden sahneleri ----------
AGZ=(-1.6,-7.6,75.6);YER['agiz']=AGZ;_sy=Govde.sinyal_yolu
def _esit(P,n=160):P=np.asarray(P,float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,l[-1],n);return np.stack([np.interp(q,l,P[:,i]) for i in range(3)],1)
TRI=[AGZ,(-4.4,-4.6,75.8),(-5.6,-1.2,77.8),(-4.2,.4,80.2),(-1.2,1.2,81.2),(0,.4,83.6),(0,-1.,87)]
def _sy2(o,ad,hedef='beyin'):return _sy(o,ad,hedef) if ad!='agiz' else _esit(_yolk(TRI,160))
Govde.sinyal_yolu=_sy2
def dil_(G):
    """kafada küçük dil + trigeminal dalları"""
    m=et('dl','#f0706c','#c8404a','#ffd8cc',.6,.25,ic=.22,lek=1.,tb=.15);v,f=kure(1,5);ob(mesh('dl',v*[2.1,3.4,.95]*(1-.10*np.exp(-(v[:,0:1]/.15)**2)*(v[:,2:]>0)),f,m),(0,-5.0,75.0));sm=G.M['omurilik']
    for s in(1,-1):
        tek(_yolk([(-s*x,y,z) for x,y,z in TRI[:5]],60),.30,'tri',sm,9)
        for p in((3.6,-6.4,79.6),(3.0,-7.,83.4),(2.6,-7.2,72.6)):tek(_yolk([(s*5.6,-1.2,77.8),(s*(p[0]+1.4),-3.8,(p[2]+77.8)/2),(s*p[0],p[1],p[2])],40),np.linspace(.26,.07,40),'tri',sm,8)
def v11():
    """ağızdan trigeminal sinirle beyne; beyin yanık yaşatır"""
    def ek(G):
        dil_(G);B=biber(4.6,.62,.8);HL=ob(mesh('hl',*kure(1,3),parla_mat('#ff6a20',.8)));HL.visible_shadow=False
        def fn(u,t,_):q=ss(-.1,.06,u);koy(B,np.array([-4.8,-10.2,80.2])+np.array([-3,-2,3.])*(1-q)+np.array([-4,-5,4.])*ss(.12,.26,u),1-ss(.2,.28,u),(.55,-.35,0));k=ss(.54,.66,u);koy(HL,(0,11,88),11.*k*(1+.05*math.sin(t*11)));HL.hide_render=bool(k<.02)
        return fn
    return govde_sahne([(0,(27,-.62,.02,(-1.2,-3,77))),(.12,(27,-.62,.02,(-1.2,-3,77))),(.40,(40,-.66,.08,(0,0,81.5))),(.60,(36,-.50,.12,(0,0,84))),(1,(40,.10,.10,(0,0,83)))],yara='agiz',yarak=[(0,.5),(.4,.4),(1,.4)],sinyal=[('agiz',.04,.46)],parla={'beyin':[(.42,0),(.56,1.1),(1,1.)],'omurilik':[(0,.3),(1,.3)]},nabiz=(1.2,),ten=[(0,1.,'#ffb59a'),(.5,1.,'#ffb59a'),(.75,1.6,'#ff6a30')],capa={'sinir':TRI[2]},ek=ek)
def ter_yuz(G):
    """yüz ve göğüste ter, burun damlası"""
    dil_(G);g=np.random.default_rng(6);v=G.vb;i=np.flatnonzero((v[:,1]<-4.2)&(v[:,2]>74)&(v[:,2]<91.5)&(np.abs(v[:,0])<7.2)&~((v[:,2]<80.)&(np.abs(v[:,0])<2.2)));j=np.flatnonzero((v[:,1]<-6.5)&(v[:,2]>50)&(v[:,2]<64));i=np.r_[g.choice(i,150),g.choice(j,110)];P=v[i];D=Toplu(260,mat('ter','#cfeeff','#ffffff',1.1,.05,ic=.55,camsi=True,alfa=.5),3);f=g.random(260);r=np.where(np.arange(260)<150,g.uniform(.16,.34,260),g.uniform(.22,.42,260));b=np.flatnonzero((np.abs(v[:,0])<.9)&(v[:,2]>77.4)&(v[:,2]<79.6));bn=v[b[np.argmin(v[b,1])]];BR=Toplu(8,mat('brn','#bff0ff','#ffffff',1.1,.05,ic=.6,camsi=True,alfa=.6),3);BR.b=BR.b*[.8,.8,1.35];cm=G.ten.node_tree.nodes['CAM'];G.ten.node_tree.nodes['RENK'].outputs[0].default_value=(*linlin('#d8604a'),1)
    def kare(u,t,G):
        cm.inputs[3].default_value=.85*ss(-.02,.16,u)*(1-ss(.52,.66,u));w=(f+t*.18)%1;z=P[:,2]-1.8*np.maximum(0,w-.55);D.kare(np.c_[P[:,0],P[:,1]-.12,z],r*np.sin(w*math.pi)**.6*np.clip(ss(.16,.40,u)*1.7-f*.7,0,1)+1e-4);q=(np.arange(8)/8+t*.30)%1;s=np.where(np.arange(8)%2,1,-1);y=np.clip((q-.45)/.55,0,1);BR.kare(np.c_[bn[0]+s*.62+0*q,bn[1]+.45-.35*np.minimum(q*3,1),bn[2]-.95-6.*y**2],.42*np.minimum(1,q*2.4)*(1-ss_(q,.9,1.))*ss(.34,.46,u)+1e-4)
    return kare
def v12():return govde_sahne([(0,(44,-.46,.03,(0,-1,80))),(.22,(33,-.36,.0,(0,-2,80))),(.48,(31,.12,-.02,(0,-2,79.4))),(.70,(50,.10,.03,(1,-1,50))),(1,(64,-.18,.05,(1,-1,54)))],yara='agiz',yarak=[(0,.4),(.3,.0)],ten=[(0,1.,'#ffb59a'),(.20,1.7,'#ff4a2a'),(.55,1.9,'#ff3a22'),(1,1.5,'#ff5a3a')],damar={'ten_damar':[(0,1.),(.3,1.7)]},parla={'kalp':[(.56,0),(.70,1.),(1,.5)]},nabiz=(1.2,2.3,.5,.7),nefes=(.3,.45,.3,.6),capa={'ter':(2.8,-8.2,86.5)},ek=ter_yuz)
def bag_(G):
    """kapsaisin mideden aşağı iner; bağırsak duvarındaki algılayıcılar yanar"""
    g=np.random.default_rng(3);o=G.O['bagirsak'][0];v=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);P=v[g.choice(np.flatnonzero(v[:,1]<-3.4),120)]+[0,-.15,0];f=g.random(120);T_=Toplu(120,parla_mat('#ff7a28',2.4),2);A_=Akis([_yolk([(0,-6,75),(0,-1.4,70),(0,.6,60),(.6,1.,50),(3.4,-.6,44.5),(7.4,-3.6,40.),(5,-6.,35.6),(0,-5.4,33),(-1,-6,26),(2,-6.6,20)],160)],KAP,110,.55,.7,2.2,4)
    def kare(u,t,G):A_.kare(t,1-.6*ss(.4,.6,u),.30,bas=np.clip(u/.24+.25,0,1),olc=.8);T_.kare(P,.95*np.clip(np.sin(t*7+f*30)*.35+.75,0,1)*np.clip(ss(.58,.78,u)*1.8-f*.8,0,1)+1e-4)
    return kare
def v13():return govde_sahne([(0,(74,-.20,.04,(1,0,47))),(.18,(60,.14,.03,(3,0,38))),(.34,(58,-.42,.03,(-3,0,40))),(.54,(58,-.34,.03,(-2,0,38))),(.72,(52,-.10,.03,(0,-1,23))),(1,(46,.20,.03,(0,-1,21)))],akis=[('bagirsak','karaciger',KAP,.14,.34,90)],parla={'mide':[(0,0),(.12,.8),(.4,.1)],'karaciger':[(.22,0),(.36,1.1),(.62,.2)],'bagirsak':[(.56,0),(.72,.45),(1,.6)]},nabiz=(1.3,),ten=[(0,1.,'#ffb59a'),(.6,1.,'#ffb59a'),(.85,1.4,'#ff7a3c')],ek=bag_)
def v5():
    """su kapsaisini söküp alamaz; süt proteinleri sarıp götürür"""
    lens(34);fon(renk='#5a1c24');isik(1.9,1.1);g=np.random.default_rng(8);nx,ny=200,130;x=np.linspace(-13,13,nx);y=np.linspace(-6,15,ny);X,Y=np.meshgrid(x,y,indexing='ij');pp=np.array(sec(130,((-12,12),(-5.6,14),(-.1,.1)),1.55))[:,:2];pr=g.uniform(.75,1.05,len(pp));ZZ=.35*np.sin(X*.35)*np.cos(Y*.3)
    for (a,b),r in zip(pp,pr):d=np.hypot(X-a,Y-b)/r;ZZ=np.maximum(ZZ,.95*r*np.clip(1-d**4,0,1)**.5+.12*np.sin(X*.35))
    yz=lambda a,b:ZZ[int(np.clip((a+13)/26*(nx-1),0,nx-1)),int(np.clip((b+6)/21*(ny-1),0,ny-1))];ob(mesh('dy',np.c_[X.ravel(),Y.ravel(),ZZ.ravel()],izgara(nx,ny),et('dy','#ee7c78','#c84a56','#ffd8cc',.55,.22,ic=.08,lek=.5,tb=.15,to=2.,coat=1.)));w=np.linspace(0,1,20)[None];yv=np.c_[np.repeat(x,20),np.full(nx*20,-6.),(ZZ[:,:1]*(1-w)-9*w).ravel()];ob(mesh('yn',yv,izgara(nx,20),et('yn','#d85a60','#a83440','#ffc8b8',.4,.3,ic=.06,lek=.4,tb=.3)))
    KM=kapsa(.30,.5);KO=[(ob(KM),np.array([p[0],p[1],yz(p[0],p[1])+.35]),g.uniform(0,6.28,3),g.random()) for p in sec(34,((-6.2,6.2),(-5.,5.),(0,.1)),1.25)];sm=mat('su','#8fdcff','#ffffff',1.2,.04,ic=.14,camsi=True,alfa=.26);sm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;v,f=kure(1,4);sd=mesh('sd',v*[1,1,.86],f,sm);SU=[(ob(sd),g.uniform(-5,5),g.uniform(-5,3),g.uniform(.7,1.5),g.random()) for _ in range(16)]
    mm=mat('mis','#fffdf4','#ffffff',.7,.3,ic=.22);M_=[]
    for i in range(3):d=np.random.default_rng(i).normal(size=(26,3));d/=np.linalg.norm(d,axis=1)[:,None];M_.append(mesh('mis',*toplar(d*.72,g.uniform(.26,.42,26),2),mm))
    MI=[ob(M_[i%3]) for i in range(len(KO))];EX=[(ob(M_[i%3]),g.uniform(-7,7),g.uniform(-5.5,7),g.random(),g.uniform(.6,1.1)) for i in range(46)];jb=min(range(len(SU)),key=lambda i:abs(SU[i][4]-.35)+.05*abs(SU[i][1]));jm=min(range(len(KO)),key=lambda i:abs(KO[i][3]-.75)+.1*abs(KO[i][1][0]-1)+.05*abs(KO[i][1][1]+2))
    def kare(u,t):
        for i,(o,p,r,f_) in enumerate(KO):a=.54+.24*f_;k=ss(a,a+.09,u);y=ss(a+.10,a+.26,u);q=p+np.array([2.6*y,-1.2*y,9.5*y*y])+.05*np.sin(t*3+r);koy(o,q,1.,r+np.array([0,.3*math.sin(t*2+i),t*.5*y]));koy(MI[i],p+(np.array([1.5,-1.5,8.])*(1-k))*(1-y)+(q-p)*y+[0,0,.1],ss(.48,.56,u)*(.7+.3*k),r+t*.4)
        for o,a,b,s,f_ in SU:z=.03+.34*f_;q=np.clip((u-z)/.10,0,1);h=yz(a,b)+s*.62;y=ss(z+.12,z+.34,u);kc=max(0,math.sin((u-z-.1)*60)*math.exp(-(u-z-.1)*22)*.25) if u>z+.1 else 0;koy(o,(a+(3+9*f_)*y*(1 if a>0 else -1),b-3*y,h+13*(1-q)+.3*y),(s*(1+kc),s*(1+kc),s*(1-kc)) if u>z-.02 else 1e-3)
        for o,a,b,f_,s in EX:q=ss(.47+.16*f_,.60+.16*f_,u);w=(f_+t*.12)%1;koy(o,(a+1.2*math.sin(t*.7+f_*9),b,yz(a,b)+1.+9*(1-q)+1.6*w),s*q*.8,(t*.5+f_*6,f_*6,0))
        kamera(lerp(31,28,u),lerp(-.30,.22,u),lerp(.42,.34,u),(0,0,lerp(1.2,2.2,u)));anc('su',SU[jb][0].location);anc('sut',MI[jm].location)
    return kare
class Kus:
    """küçük tarla kuşu; kafa -x'e bakar. kare(yer,kanat açısı,uc 0 kapalı 1 açık,gaga,baş,ölçek,dönme)"""
    def __init__(o):
        o.E=bos();o.B=bos();o.B.parent=o.E;fn=lambda P:_sm(_kap(P,(-.9,0,.5),(1.7,0,-.5),1.45,.95),_kap(P,(1.7,0,-.5),(3.4,0,-1.),.8,.45),.6);v,f=_ag(fn,((-3,4.6),(-2,2),(-2.4,2.6)),.14);c=ss_(v[:,2]+.25*v[:,0],-.15,-.75)[:,None];m=vet('#e8f6ff',.55,.45,.12,.4,4.,.2);mv,tr=C('#3f8fd8'),C('#ffb84e');ob(mesh('gvd',v,f,m,col=mv*(1-c)+tr*c)).parent=o.E
        o.B.location=(-1.3,0,1.7);v,f=kure(1,4);h=v*[1.12,1.02,1.02];c=ss_(h[:,2]+.35*h[:,0],-.10,-.5)[:,None];ob(mesh('kaf',h,f,m,col=mv*(1-c)+tr*c)).parent=o.B;gm=mat('ggm','#3a3230','#ffd8a0',.6,.25,ic=.08);o.G=[];q=np.linspace(0,1,12)
        for s_ in(1,-1):a=tek(np.c_[-.85-1.05*q,0*q,.10*s_-.12*q*q],.34*(1-q)**.8+.02,'gg',gm,10);a.parent=o.B;o.G.append(a)
        em=mat('goz','#0a0a0c','#ffffff',1.,.05,ic=.02);wm=mat('pr','#ffffff','#ffffff',.3,.3,ic=1.)
        for s_ in(-1,1):ob(mesh('gz',*kure(.20,3),em),(-.52,s_*.80,.22)).parent=o.B;ob(mesh('gp',*kure(.06,2),wm),(-.60,s_*.97,.30)).parent=o.B
        o.K=[]
        for s_ in(-1,1):
            P=np.array([_yolk([(-.7+.18*j,0,0),(-.5+.42*j,s_*(1.9-.10*j),.12),(.4+.42*j,s_*(3.9-.32*j),0)],16) for j in range(9)]);v,f=boru(P,np.tile(np.interp(np.linspace(0,1,16),[0,.3,.9,1],[.22,.34,.26,.05]),(9,1)),8);v[:,2]*=.35;k=ss_(np.abs(v[:,1]),1.8,3.6)[:,None];a=ob(mesh('knt',v,f,m,col=mv*(1-k)+C('#1c3f78')*k));a.parent=o.E;a.location=(-.2,s_*.75,.75);o.K.append((a,s_))
        P=[_yolk([(2.6,0,-.7),(4.4,a*.5,-1.1),(6.2,a,-1.5)],14) for a in np.linspace(-.8,.8,6)];v,f=boru(np.array(P),np.full(6,.20),8);ob(mesh('kyr',v,f,m,col=np.tile(C('#2a62a8'),(len(v),1)))).parent=o.E
        for s_ in(-1,1):tek(_yolk([(.2,s_*.45,-1.1),(.3,s_*.45,-1.8),(.1,s_*.45,-2.3)],10),.09,'ayk',gm,7).parent=o.E
    def kare(o,p,kn=0.,uc=0.,gg=0.,bs=0.,s=1.,r=(0,0,0)):
        koy(o.E,p,s,r);o.B.rotation_euler=(0,-bs,0);o.G[0].rotation_euler=(0,.22*gg,0);o.G[1].rotation_euler=(0,-.22*gg,0)
        for a,s_ in o.K:a.rotation_euler=(s_*lerp(-1.25,kn,uc),0,s_*lerp(-1.15,0,uc));a.scale=(lerp(.75,1,uc),lerp(.62,1,uc),1)
def dal_():
    m=et('dal','#5f8a3a','#3c5e22','#d8ffb0',.4,.45,ic=.06,lek=.6,tb=.3);ym=et('yap','#58b04a','#2c7a2c','#e0ffc0',.5,.35,ic=.08,lek=.5,tb=.15);q=_yolk([(-14,1.4,3.6),(-5,.6,2.4),(2,.2,.9),(9,.8,.4),(16,1.6,1.4)],80);tek(q,np.linspace(.50,.34,80),'dal',m,12);g=np.random.default_rng(3);A,B=np.meshgrid(np.linspace(0,1,18),np.linspace(-1,1,9),indexing='ij');w=.95*np.sin(A*math.pi).clip(0)**.75;me=mesh('yap',np.c_[(A*3.6).ravel(),(B*w).ravel(),(.35*np.abs(B)*w-.5*A*A).ravel()],izgara(18,9),ym)
    for i in range(20):ob(me,q[int(g.uniform(2,78))]+[0,.1,0],(g.uniform(-.9,.9),g.uniform(-.9,1.1),g.uniform(-3.1,3.1)),g.uniform(.8,1.3))
def v9():
    """kuş biberi gagalar, yanmaz; uçarken çekirdekleri düşürür"""
    lens(34);fon(renk='#1c5a72',g=1.2);isik(2.1,1.15);dal_();biber(6.6,1.0,1.1).location=(-4.0,-.3,1.7);biber(6.,.95,-1.0).location=(5.6,.6,.2);biber(5.4,.85,.9).location=(-7.4,1.6,2.4);K=Kus();g=np.random.default_rng(4);cm=et('cek','#ffe9b0','#e8c070','#ffffff',.6,.3,ic=.25,lek=1.,tb=.1);v,f=kure(1,3);cme=mesh('ck',v*[.42,.42,.15],f,cm);n=16;CK=[(ob(cme),.56+.026*i,g.normal(size=3),g.uniform(0,6.28,3)) for i in range(n)]
    tz=-17.;X,Y=np.meshgrid(np.linspace(-30,30,60),np.linspace(-9,30,40),indexing='ij');tv=np.c_[X.ravel(),Y.ravel(),0*X.ravel()+tz];tv[:,2]+=gur(tv,.25,1.);ob(mesh('tpr',tv,izgara(60,40),et('tpr','#7a4a2c','#4a2a18','#e0b080',.3,.7,ic=.05,lek=.6,tb=.6,to=1.4)));ym=et('fil','#6cd04a','#2c8a2c','#e8ffc0',.6,.3,ic=.14,lek=.6,tb=.1);FD=[]
    for i in range(7):
        F=bos();F.location=(-1+i*2.6+g.uniform(-.7,.7),g.uniform(-4,4),tz+.1);tek(_yolk([(0,0,-.3),(.1,0,1.2),(0,0,2.2)],16),.13,'fs',ym,8).parent=F
        for s_ in(-1,1):ob(mesh('fy',v*[.95,.48,.10],f,ym),(s_*.9,0,2.4),(0,-s_*.35,0)).parent=F
        FD.append(F)
    def yr(u):w=ss(.46,.94,u);return np.array([1.4,-.4,3.1])*(1-w)+np.array([12.,-1.5,1.5])*w+np.array([0,0,2.6*math.sin(w*math.pi)])
    def kare(u,t):
        h=ss(.44,.52,u);p=yr(u);gz=1-h;pk=max(0,math.sin(t*4.6))**2*gz*(u>.04);K.kare(p+[-.7*pk,0,-.25*pk],.75*math.sin(t*17),h,.9*(math.sin(t*9)>0)*gz,-1.05*pk if gz>.5 else 0,1.12,(0,-.30*pk*gz,math.pi*.86*ss(.45,.55,u)))
        for o,a,e,r in CK:d=max(0,u-a)*N/30;b=yr(a);z=max(tz+.5,b[2]-1.8-7.5*d*d);koy(o,(b[0]+e[0]*.5*d,b[1]-1+e[1]*.4*d,z),1. if u>a else 1e-3,r+(t*3 if z>tz+.6 else 0))
        for i,F in enumerate(FD):F.scale=(1.35*ss(.84+.015*i,.96+.01*i,u)+1e-3,)*3
        y=ss(.50,.86,u);kamera(lerp(31,47,y),lerp(-.26,.12,u),lerp(.04,.10,y),(lerp(-.6,p[0]-1.5,y),0,lerp(1.6,-5.4,y)));anc('kus',p+[-1.,-1.2,1.6]);anc('cek',CK[int(np.argmin([abs(u-c[1]-.09) for c in CK]))][0].location)
    return kare
def v6():
    """sürekli uyarılan sinir söner; krem kapsaisini deriye verir"""
    lens(34);fon();isik(1.8,1.05);b=Blok(kil=False,damar=False);b.kur(lambda v:v);o_,YOL=sinir(b,[(-7.,(-2.,-.6,1.2)),(-.6,(-1.9,-.3,1.5)),(5.6,(-1.6,.2,1.9))],ust=-.12);sm=o_.data.materials[0].node_tree.nodes['P'];g=np.random.default_rng(5);SK=[Simsek(y,2,.16,.05,'#ffb060',3.2,60,9) for y in YOL];hm=[ob(mesh('hl',*kure(1.,3),parla_mat('#ff7a28',1.8)),y[0]) for y in YOL];F_=Film('#fff6e6',.62);n=170;KP=Toplu(n,mat('kp',KAP,'#fff4c8',.8,.2,ic=.6),2);kx=g.uniform(-9,9,n);kf=g.random(n);kd=g.uniform(-4.6,-1.4,n);ki=g.integers(0,len(YOL),n);uc=np.array([YOL[i][0] for i in ki])
    def kare(u,t):
        yor=ss(.10,.44,u);k2=ss(.70,.80,u)*(1-ss(.84,.98,u))*.55;y=(1-yor)*(1+.25*math.sin(t*14))+k2;y=max(0,y);sm.inputs['Emission Strength'].default_value=.06+.40*y;yc=lerp(-20,20,ss(.48,.64,u));F_.kur(lambda X,Y:1.05*ss_(X,yc+2.5,yc-2.5)*(1-.35*ss(.75,1,u)))
        for i,(s,h) in enumerate(zip(SK,hm)):s.kare(t+i*.3,y*.9*(1 if (int(t*3)+i)%3 or yor<.4 else .2));h.scale=(1.05*y*(1+.2*math.sin(t*11+i))+1e-3,)*3
        if u<.5:KP.kare(uc+np.c_[1.1*np.sin(kf*60+t),-.35-.3*kf,.9*np.cos(kf*47+t*1.2)],.15*(1-ss(.42,.49,u))+1e-4)
        else:q=np.clip((u-.62-.12*kf)/.26,0,1)[:,None];P=np.c_[kx,-.75+0*kx,.45+0*kx];e=np.c_[kx+.6*np.sin(kf*40),-.75-.2*kf,kd];KP.kare(P*(1-q)+e*q+.08*np.sin(t*2+kf[:,None]*[30,40,50]),.15*(kx<yc-1.5)+1e-4)
        c=ss(.44,.60,u);kamera(lerp(lerp(17,20,ss(0,.4,u)),27,c),lerp(-.26,.20,u),lerp(.04,.20,c),(lerp(-1.,0,c),0,lerp(-2.6,-1.6,c)));anc('sinir',YOL[4][min(14,len(YOL[4])-1)]);anc('krem',(2.6,-.3,.9))
    return kare
def v7():
    """göze bulaşan kapsaisin bol suyla yıkanır"""
    lens(34);fon(renk='#5a2420');isik(1.9,1.1);g=np.random.default_rng(9);R=4.6;v,f=kure(1,6);a=np.arccos(np.clip(-v[:,1],-1,1));th=np.arctan2(v[:,2],v[:,0]);ri=.46;ip=ss_(a,ri+.02,ri-.02)[:,None];pu=ss_(a,.195,.150)[:,None];tel=(.72+.28*np.sin(th*46+3*np.sin(th*7)))*(.75+.5*ss_(a,.17,.30));irc=(C('#2f8a5a')*tel[:,None]+C('#c89a3a')*(ss_(a,.30,.19)*.8)[:,None])*(1-.75*ss_(a,ri-.07,ri))[:,None]
    dl=np.exp(-(np.abs(gur(v*3.,1.3,1.))/.045)**1.4)+.6*np.exp(-(np.abs(gur(v*6+9,1.2,1.))/.05)**1.4);dl=np.clip(dl*ss_(a,ri,ri+.25),0,1)[:,None];G0=np.tile(C('#f4ece4'),(len(v),1));GZ=ob(mesh('goz',v*R,f,vet('#ffffff',.35,.10,.10,.0,1.,1.),col=G0));k=np.clip(1-(a/.62)**2,0,1);KR=ob(mesh('kor',v*(R*1.012+.42*k[:,None]),f,mat('kor','#ffffff','#ffffff',.9,.03,ic=.0,camsi=True,alfa=.05)));KR.visible_shadow=False
    tm=et('kpk','#e2a07e','#c67a5c','#ffe0c8',.45,.4,ic=.06,lek=.4,tb=.25,to=2.2,coat=.4);nx,ny=120,40;X,Q=np.meshgrid(np.linspace(-1,1,nx),np.linspace(0,1,ny),indexing='ij');KP_=[(ob(mesh('kpk',np.zeros((nx*ny,3)),izgara(nx,ny) if s>0 else izgara(nx,ny)[:,::-1].copy(),tm)),s) for s in(1,-1)];km=mat('krp','#1c1210','#8a6a5a',.3,.4,ic=.02);z10=np.linspace(0,1,10);kr=[tek(np.c_[0*z10,0*z10,z10],np.linspace(.085,.015,10),'krp',km,6) for _ in range(46)];kx=np.linspace(-.86,.86,46)
    def kapak(s,X,Q,ac):
        z0=s*(.34 if s<0 else .56)*R*ac*np.sqrt(np.clip(1-X*X,0,1))**1.15-.15*(1-ac);z=z0+s*(Q**1.25)*(8.6-np.abs(z0)*.4);xx=X*R*1.18*(1+.95*Q);rr=R*1.05;y=-np.sqrt(np.clip(rr*rr*1.02-np.minimum(xx**2*.62+z**2*.75,rr*rr*.93),.05,None))-.12-.18*np.sin(np.clip(Q*5,0,1)*math.pi);return np.stack([xx,np.maximum(y,-R*1.12)+2.6*Q**2.2,z],-1)
    n=60;d=np.c_[g.uniform(-.62,.62,n),np.zeros(n),g.uniform(-.24,.42,n)];d[:,1]=-np.sqrt(1-d[:,0]**2-d[:,2]**2);KS=Toplu(n,mat('kp',KAP,'#fff4c8',.9,.15,ic=.7),2);kf=g.random(n);kr_=g.uniform(.10,.2,n);sm=mat('su','#a8e4ff','#ffffff',1.2,.04,ic=.12,camsi=True,alfa=.22);sm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;ns=420;SU=Toplu(ns,sm,3);sf=g.random(ns);so=g.normal(size=(ns,3))*[.42,.25,.42];sx=g.normal(0,1,ns)
    yo=_yolk([(9.5,-9.,13.),(5.6,-8.2,8.2),(2.6,-6.6,3.6),(.8,-5.4,1.2)],60);AK=tek(yo,1.+0*yo[:,0],'ak',sm,20);ay=boru([yo],np.linspace(.62,.95,60)[None],20)[0];nb=np.repeat(yo,20,0)
    def kare(u,t):
        k=ss(.30,.60,u);kz=(1-k)*(.75+.25*math.sin(t*3));s_=dl*(.25+.6*kz);renk_yaz(GZ,np.clip((G0*(1-s_)+C('#d01818')*s_)*np.array([1,1-.32*kz,1-.36*kz])*(1-ip)+irc*ip*(1-pu)+C('#050506')*pu,0,1));kp=max(math.exp(-((u-c)/.018)**2) for c in(.12,.20,.70,.92));ac=(1-.92*kp)*lerp(.80,1.,k)
        for o,s in KP_:upd(o,kapak(s,X,Q,ac).reshape(-1,3))
        for o,x in zip(kr,kx):p=kapak(1,np.array([[x]]),np.array([[0.02]]),ac)[0,0];L_=1.75*(1-.35*x*x);q=np.c_[p[0]+x*.9*L_*z10,p[1]-.95*L_*z10,p[2]+L_*(-.10*z10+.85*z10*z10*(1-1.4*kp))];upd(o,boru([q],np.linspace(.085,.015,10)[None],6)[0])
        a=np.clip((u-.32-.22*kf)/.10,0,1);P=d*R*1.03+np.c_[-3.*a*a,-1.2*a,-8.5*a*a];P[:,1]-=.45*np.exp(-((d[:,0]**2+d[:,2]**2)/.12));KS.kare(P,kr_*(1-.95*kp)*(1-ss_(a,.8,1.))*(1+.12*np.sin(t*6+kf*20))+1e-4);w=ss(.24,.32,u)*(1-ss(.60,.66,u));upd(AK,nb+(ay-nb)*(w*(1+.10*np.sin(nb[:,2]*2.2+t*22))[:,None]+1e-3));AK.hide_render=bool(w<.02)
        q=(sf+t*1.1)%1;c1=np.clip(q/.35,0,1);c2=np.clip((q-.35)/.65,0,1);yy=np.stack([.8-1.2*c2+sx*2.1*c2**.6,-5.35-.5*c2+1.4*c2**2+.18*np.abs(sx),1.2-9.5*c2**1.5],-1);P=np.where((q>.35)[:,None],yy+so*.5,yo[(c1*59).astype(int)]+so);SU.kare(P,(.20+.22*(sf*7%1))*w*np.sin(q*math.pi)**.4+1e-4);kamera(lerp(27,24,u),lerp(-.22,.20,u),lerp(.06,.02,u),(0,-1,lerp(.6,.2,u)));anc('goz',(1.6,-5.8,2.4))
    return kare
exec(RUN)
