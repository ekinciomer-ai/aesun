import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
KOYU,AK_='#3b1e10','#f4f3ee'
def koy(o,p,s=1.,r=None):
    o.location=Vector(np.asarray(p,float).tolist());o.scale=(max(s,1e-3),)*3 if np.ndim(s)==0 else s
    if r is not None:o.rotation_euler=r
def bos():E=bpy.data.objects.new('bos',None);S.collection.objects.link(E);return E
def fib(n):i=np.arange(n)+.5;a=np.arccos(1-2*i/n);b=math.pi*(1+5**.5)*i;return np.stack([np.cos(b)*np.sin(a),np.sin(b)*np.sin(a),np.cos(a)],-1)
class Sac:
    """pullu saç teli (tek boru), köşe renkli. renk(fn(z 0..1)->koyuluk 0..1)"""
    def __init__(o,P,r,ns=28,K=220,pul=.045,uc=False,ic=.16):
        P=_yolk(P,K) if len(P)!=K else np.asarray(P);q=np.linspace(0,1,K);L=np.linalg.norm(np.diff(P,axis=0),axis=1).sum();pp=(q*L/r*.9)%1;R=r*(1+pul*(1-pp));R=R*(1-.95*ss_(q,.75,1.)) if uc else R;m=vet('#ffffff',.55,.22,ic,.08,3.,1.);v,f=boru([P],R[None],ns);o.o=ob(mesh('sac',v,f,m,col=np.ones((len(v),3))));o.w=np.repeat(q,ns);o.g=1+.10*np.sin(np.tile(np.arange(ns),K)*2*math.pi/ns*9+o.w*7);o.v=v;o.renk(lambda z:1+0*z)
    def renk(o,fn):k=np.clip(fn(o.w),0,1)[:,None];renk_yaz(o.o,np.clip((C(KOYU)*k+C(AK_)*.92*(1-k))*o.g[:,None],0,1))
def melanosit(r=.62,renk='#6a3418',tohum=1,n=9,ic=.16):
    """dallı boya hücresi (tek mesh)"""
    g=np.random.default_rng(tohum);D=fib(n)+g.normal(0,.2,(n,3));D/=np.linalg.norm(D,axis=1)[:,None];D[:,2]=np.abs(D[:,2])*.8+.1*D[:,2];D/=np.linalg.norm(D,axis=1)[:,None];v,f=kure(1,4);h=np.max(np.exp(((v@D.T)-1)*20),1);w=v*(1+gur(v+tohum,1.6,.14)+.5*h)[:,None];P=[];q=np.linspace(0,1,14)
    for d in D:y=np.cross(d,g.normal(size=3));y/=np.linalg.norm(y);P.append(_yolk([d*1.1,d*1.75+y*.18,d*g.uniform(2.1,2.9)+y*.5],14))
    a,b=boru(np.array(P),np.tile(.24*(1-.7*q),(n,1)),8);m=et('mel'+renk,renk,renk,'#ffd8a8',.8,.3,ic=ic,lek=1.,tb=.3,to=3.);b=np.concatenate([b[:,[0,1,2]],b[:,[0,2,3]]]);return mesh('mel',np.concatenate([w,a])*r,np.concatenate([f,b+len(w)]),m)
def kokhuc(r=.55,renk='#4fe0b0',tohum=1,ic=.25):v,f=kure(1,4);return mesh('kh',v*(1+gur(v+tohum*3,1.5,.10))[:,None]*r,f,mat('kh'+renk,renk,'#f0fff8',.9,.25,ic=ic,tane=.2,tolc=3.))
class Kok:
    """kesilmiş saç kökü. z: soğan -12, üst deri +9; ön yarı (y<0) açık. bulge sağda z≈2.6"""
    YED=np.array([3.0,.0,2.7])
    def __init__(o,sac=True,koyu=1.,r=1.35,alt=-6.2,ust=20,hucre=True):
        zz=[-12.6,-12,-10.6,-8.8,-7,-5,-3,0,1.4,2.7,4.,6,10];rz=[.02,1.9,3.7,4.1,3.7,2.9,2.55,2.5,2.7,2.9,2.6,2.45,2.45];ro=lambda z:np.interp(z,zz,rz)
        def d(P,o_=0.):z=P[...,2];x=P[...,0]-.0;b=1.1*np.exp(-((z-2.7)/1.3)**2)*np.clip(x/2.5,0,1)**2;return np.where(z<-8.8,_el(P,(0,0,-8.8),(4.1-o_,4.1-o_,3.8-o_)),(np.hypot(x,P[...,1])-np.maximum(ro(z)-o_+b,.01))*.82)
        o.d=d;B=((-4.8,4.8),(-.3,4.9),(-13.2,9.2));kes=lambda P:-P[...,1]
        for a,b,r1,r2 in((0,.75,'#c86a8a','#a84a6e'),(.80,1.05,'#f0b0a0','#d88a80')):v,f=_ag(lambda P:np.maximum(np.maximum(np.maximum(d(P,a),-d(P,b)),kes(P)),np.maximum(P[...,2]-8.9,(-13-P[...,2]) if a==0 else (-7.-P[...,2]))),B,.14);ob(mesh('kln',v,f,et('kl%d'%int(a*100),r1,r2,'#ffe0dc',.55,.3,ic=.10,lek=1.,tb=.25,to=3.)))
        pap=lambda P:np.maximum(_sm(_el(P,(0,.1,-10.4),(1.7,1.6,1.5)),_kap(P,(0,.1,-10),(0,.1,-7.9),1.2,.55),.8),kes(P)-.5);v,f=_ag(pap,((-2.6,2.6),(-2.4,2.6),(-12.6,-6.6)),.12);ob(mesh('pap',v,f,et('pap','#e0406a','#a01c44','#ffc0cc',.6,.28,ic=.16,lek=1.2,tb=.3,to=3.)))
        for x,c_ in((-.35,'#ff3a34'),(.35,'#5a6cf0')):tek(_yolk([(x,-1.2,-15.5),(x*1.4,-1.5,-12),(x*1.8,-1.55,-10.2),(x*.6,-1.3,-8.6)],40),np.linspace(.24,.10,40),'dm',et('dm'+c_,c_,c_,'#ffffff',.6,.26,ic=.2,lek=1.,tb=.05),9)
        g=np.random.default_rng(5)
        if hucre:
            q=np.array(sec(900,((-4,4),(-.2,1.2),(-12.2,-5.8)),.52,kabul=lambda p:d(np.array(p))<-1.05 and pap(np.array(p,float))>.22 and not(p[2]>-6.6 and abs(p[0])<r)));k=ss_(q[:,2],-11.5,-6)[:,None];a,b=toplar(q,g.uniform(.27,.35,len(q)),2,.05);c=(C('#f2a0a8')*(1-k)+C('#ffd8b0')*k)*g.uniform(.8,1.15,(len(q),1));ob(mesh('mtr',a,b,vet('#fff0e8',.55,.32,.12,.15,4.),col=np.repeat(np.clip(c,0,1),len(a)//len(q),0)))
        dr=lambda P:np.maximum(np.maximum(-d(P,-.05),np.abs(P[...,2]-8.35)-.55),np.maximum(-P[...,1],P[...,1]-7));v,f=_ag(dr,((-14,14),(-.3,7.3),(7.4,9.3)),.26);ob(mesh('dst',v,f,et('dst','#e2a888','#c98464','#ffe6d2',.4,.42,ic=.06,lek=.5,tb=.3)));dip(170,5.2,('#d8847a','#b85a58'),'#7a2830')
        o.S=Sac([(0,0,alt),(0,0,0),(0,0,9),(.5,-.6,14),(1.6,-1.8,20),(1.6+(ust-20)*.35,-1.8-(ust-20)*.2,ust)][:5 if ust<=20 else 6],r) if sac else None
        if o.S:o.S.renk(lambda z:koyu+0*z)
        o.MP=np.array([(1.55*math.sin(a),-.95-.35*math.cos(a),-8.35+1.15*math.cos(a)) for a in np.linspace(-1.75,1.75,7)])
    def yol(o,n=80):
        """yedekten soğana göç yolu (dış kılıf içinde)"""
        return _yolk([tuple(o.YED),(2.55,-.3,1.),(2.3,-.45,-2.),(2.6,-.5,-5.),(2.2,-.8,-7.4),(1.0,-1.2,-7.6)],n)
def v1():
    """beyaz tel boyunca derinin altına, renksiz köke iniş"""
    lens(34);fon(renk='#5a2a30');isik(2.0,1.1);K=Kok(koyu=0.,ust=32);g=np.random.default_rng(3)
    for x,y,e in((-6.4,1.6,-1.2),(6.6,2.2,1.6),(-10.8,3.4,-2),(10.8,3.6,1.2),(3.9,4.8,.8),(-3.4,5.4,-.9)):Sac([(x,y,-4),(x,y,7),(x+e*.4,y-.6,13),(x+e*1.6,y-2.,20),(x+e*4,y-4.,32)],1.15,20,160)
    n=40;IS=Toplu(n,parla_mat('#ffffff',1.6),2);f=g.random(n);a=g.uniform(0,6.28,n)
    def kare(u,t):
        q=ss(.06,.56,u);w=(f+t*.12)%1;IS.kare(np.c_[1.7*np.cos(a),-1.7*np.abs(np.sin(a)),-6+22*w],.22*np.sin(w*math.pi)+1e-4);kamera(lerp(lerp(34,27,q),24,ss(.6,1,u)),lerp(-.32,.20,u),lerp(.16,.02,q),(0,0,lerp(12.4,-6.6,q)));anc('kok',(1.0,-1.3,-5.4))
    return kare
def v2():
    """melanositler boya tanelerini büyüyen telin hücrelerine verir"""
    lens(34);fon(renk='#5a2a30');isik(1.7,1.1);K=Kok(koyu=1.);g=np.random.default_rng(4);ML=[ob(melanosit(.46,tohum=i),p+[0,-.25,0]) for i,p in enumerate(K.MP)];n=260;T_=Toplu(n,mat('mln','#2a1208','#ffb070',.7,.25,ic=.06),2);i=g.integers(0,7,n);f=g.random(n);x=g.uniform(-1.05,1.05,n);yy=-np.sqrt(np.clip(1.42**2-x*x,0,None))-.02;sn=g.normal(0,1,(n,3))*[.5,.2,.3];HL=ob(mesh('hl',*kure(2.6,3),parla_mat('#ffb060',.35)))
    def kare(u,t):
        for j,(o,p) in enumerate(zip(ML,K.MP)):o.scale=(1+.08*math.sin(t*4+j*1.7),)*3;o.rotation_euler=(.08*math.sin(t+j),.12*math.sin(t*.8+j*2),(j-3)*.2)
        q=(f+t*.17)%1;a=np.clip(q/.38,0,1)[:,None];b=np.clip((q-.38)/.62,0,1)[:,None];s0=K.MP[i]+[0,-.6,.2]+sn;s1=np.c_[x,yy-.35,-5.6+0*x];P=s0*(1-a)+s1*a+[0,-.5,0]*np.sin(a*math.pi);P=P*(1-b)+np.c_[x,yy-.06,-5.6+9.5*b[:,0]]*b if 0 else np.where(b>0,np.c_[x,yy-.02,-5.6+9.5*b[:,0]],P);ak=ss(.18,.42,u);T_.kare(P,.115*np.sin(np.clip(q*1.02,0,1)*math.pi)**.35*np.clip(ak*1.6-f*.6,0,1)+1e-4);cz=lerp(-6.2+0*u,-6.2,1);K.S.renk(lambda z:.50+.50*ss_(z,.02,.20));koy(HL,(0,3,-8.),1e-3);kamera(lerp(lerp(27,15.5,ss(0,.26,u)),21,ss(.55,.9,u)),lerp(-.30,.24,u),lerp(.06,.03,u),(0,0,lerp(lerp(-5.5,-8.,ss(0,.26,u)),-4.8,ss(.55,.9,u))));anc('mel',K.MP[4]+[0,-.7,0]);anc('tel',(.5,-1.4,-2.6))
    return kare
def v8():
    """üç tel kesiti: ömelanin, feomelanin, pigment yok"""
    lens(34);fon(renk='#2a3a5c');isik(2.0,1.05);g=np.random.default_rng(6);R=1.62;XS=(-3.9,0.,3.9);rn=(('#7a4a30','#1c0d08'),('#e88a4a','#c23a10'),('#f2f5fa',None));SR=[];n=170
    for x,(a,b) in zip(XS,rn):
        z=np.linspace(-26,26,320);pp=(z*.62+x)%1;m=mat('sc'+a,a,'#ffffff',.95,.18,ic=.12,camsi=True,alfa=.30 if b else .16);E=bos();E.location=(x,0,0);o=tek(np.c_[0*z,0*z,z],R*(1+.06*(1-pp)),'tl',m,40);o.visible_shadow=False;o.parent=E;c=tek(np.c_[0*z,0*z,z],.34+.05*np.sin(z*3),'oz',mat('oz'+a,a,'#ffffff',.6,.3,ic=.2),12);c.parent=E
        if b:
            T_=Toplu(n,mat('pg'+b,b,'#ffd8b0',.7,.25,ic=.10 if b=='#1c0d08' else .35),2);T_.b=T_.b*([.8,.8,1.5] if b=='#1c0d08' else [1,1,1]);T_.o.parent=E;r=np.sqrt(g.uniform(.10,.86,n))*R;a_=g.uniform(0,6.28,n);SR.append((E,T_,np.c_[r*np.cos(a_),r*np.sin(a_)],g.random(n),g.uniform(.16,.27,n)))
        else:SR.append((E,None,None,None,None))
    HV=Toplu(46,mat('hv','#ffffff','#ffffff',1.,.05,ic=.2,camsi=True,alfa=.2),2);h=g.random(46);hx=g.normal(0,.6,(46,2))
    def kare(u,t):
        gi=(ss(-.16,.06,u),ss(.10,.26,u),ss(.52,.68,u))
        for j,(E,T_,P,f,r) in enumerate(SR):
            E.location=(XS[j],0,-34*(1-gi[j])*(1 if j%2==0 else -1));E.rotation_euler=(0,0,t*.35)
            if T_:q=(f+t*.035)%1;T_.kare(np.c_[P,-13+26*q],r*(1+.1*np.sin(t*3+f*30)))
        q=(h+t*.05)%1;HV.kare(np.c_[XS[2]+hx[:,0],hx[:,1],-13+26*q],.17*gi[2]+1e-4);y=ss(.56,.80,u);kamera(lerp(35,33,y),lerp(-.22,.20,u),lerp(.10,.04,u),(lerp(-.6,.5,y),0,0));anc('koyu',(-3.9,-1.5,1.6));anc('kizil',(0,-1.5,-1.6));anc('ak',(3.9,-1.5,1.8))
    return kare
def v3():
    """tel düşer; yedekten doğan boyacılar soğana iner; yeni tel koyu çıkar"""
    lens(34);fon(renk='#5a2a30');isik(1.9,1.1);K=Kok(koyu=1.);Y=Sac([(0,0,-6.2),(0,0,0),(0,0,9),(.3,-.4,20)],1.30,uc=False);Y.renk(lambda z:1+0*z);yv=Y.v.copy();ZT=yv[:,2]+6.2;p=K.yol(120);n=6;KM=[kokhuc(.48,tohum=i) for i in range(3)];ME=[ob(melanosit(.42,tohum=i)) for i in range(n)];GO=[ob(KM[i%3]) for i in range(n)];g=np.random.default_rng(3);yr=[K.YED+np.array(e) for e in((.25,-.35,.0),(-.35,-.5,.75),(.05,-.45,-.85),(-.55,-.7,-.1),(.5,-.1,.75),(-.45,-.5,-1.35),(-.3,-.55,1.5))];ST=[ob(KM[i%3],q) for i,q in enumerate(yr)];HL=ob(mesh('hl',*kure(2.3,3),parla_mat('#58ffc8',.5)))
    def kare(u,t):
        c=ss(.02,.24,u);K.S.o.location=(2.2*c*c,-1.5*c,30*c**1.7);K.S.o.rotation_euler=(0,.16*c,0);K.S.o.hide_render=bool(c>.98)
        for i in range(n):
            a=.18+.045*i;q=ss(a,a+.26,u);k=ss(.62,1,q);h=p[int(q*119)]*(1-k)+(K.MP[(i*3+1)%7]+[0,-.35,0])*k if q<1 else K.MP[(i*3+1)%7]+[0,-.35,0];h=h+[0,-.35*math.sin(q*math.pi),0]+.05*np.sin(t*3+i);koy(GO[i],h,(1-k)*(u>a));koy(ME[i],h,k*(1+.07*math.sin(t*4+i)),(0,.1*math.sin(t+i),0))
        for i,o in enumerate(ST):o.scale=(1+.07*math.sin(t*3+i*2)+.16*ss(.58,.68,u)*max(0,math.sin(t*6+i)),)*3
        b=ss(.52,.98,u);L=26*b;w=yv.copy();w[:,2]=-6.2+np.minimum(ZT,L);f=np.clip((L-ZT)/2.2,.0,1)**.5;w[:,:2]*=f[:,None];upd(Y.o,w);koy(HL,(0,3,0),1e-3);z=ss(.60,.76,u);kamera(lerp(lerp(34,25,ss(.10,.34,u)),21,z),lerp(-.30,.22,u),lerp(.08,.02,u),(lerp(0,.9,z),0,lerp(lerp(0,-4.2,ss(.10,.34,u)),.6,z)));anc('yeni',np.array(ME[1].location)+[0,-.5,0] if u>.3 else p[60]);anc('yedek',K.YED+[-.2,-.9,.6])
    return kare
def v4():
    """yedekler azalır; bir kısmı yolda sıkışır, tel ağarır"""
    lens(34);fon(renk='#4a2838');isik(1.8,1.1);K=Kok(koyu=1.);p=K.yol(120);KM=[kokhuc(.48,tohum=i) for i in range(3)];KS=[kokhuc(.50,'#ffb03a',i,.35) for i in range(3)];yr=[K.YED+np.array(e) for e in((.25,-.35,.0),(-.35,-.5,.75),(.05,-.45,-.85),(-.55,-.7,-.1),(.5,-.1,.75),(-.45,-.5,-1.35),(-.3,-.55,1.5))];ST=[ob(KM[i%3],q) for i,q in enumerate(yr)];SI=[ob(KS[i%3]) for i in range(5)];SY=[ob(KM[i%3]) for i in range(5)];dur=[.42,.50,.33,.58,.26];ME=[ob(melanosit(.42,tohum=i),q+[0,-.35,0]) for i,q in enumerate(K.MP)];HL=ob(mesh('hl',*kure(1.7,3),parla_mat('#ff8a2a',.6)))
    def kare(u,t):
        for i,o in enumerate(ST):o.scale=((1+.07*math.sin(t*3+i*2))*(1-ss(.04+.06*i,.12+.06*i,u)*(i not in(0,)))+1e-3,)*3
        for i,(o,o2) in enumerate(zip(SY,SI)):a=.10+.07*i;q=ss(a,a+.22,u)*dur[i];k=ss(a+.20,a+.28,u);h=p[int(q*119)]+[0,-.42,0]+np.array([.06*math.sin(t*19+i),0,.10*math.sin(t*15+i*2)])*k;koy(o,h,(1-k)*(u>a));koy(o2,h,k*(1+.05*math.sin(t*9+i)))
        for i,o in enumerate(ME):k=1-ss(.30+.07*((i*3)%7),.42+.07*((i*3)%7),u);koy(o,K.MP[i]+[0,-.35,0],k*(1+.06*math.sin(t*4+i)))
        s=ss(.46,1.,u)*1.3;K.S.renk(lambda z:ss_(z,s-.12,s+.02) if s>.02 else 1+0*z);koy(HL,(0,3,0),1e-3);y=ss(.24,.44,u);kamera(lerp(lerp(24,18.5,y),27,ss(.60,.92,u)),lerp(-.26,.26,u),lerp(.05,.02,u),(lerp(1.2,.6,y),0,lerp(lerp(1.8,-2.2,y),-3.4,ss(.6,.92,u))));anc('sik',np.array(SI[0].location)+[0,-.5,0])
    return kare
def h2o2(r=.3):
    v,f=kure(1,2);p=[(-.55,0,0,.62),(.55,0,0,.62),(-1.05,.2,.62,.36),(1.05,-.2,-.62,.36)];c=np.concatenate([np.tile(C('#ff4a3a' if q[3]>.5 else '#ffffff'),(len(v),1)) for q in p]);return mesh('hp',np.concatenate([v*q[3]*r+np.array(q[:3])*r for q in p]),np.concatenate([f+i*len(v) for i in range(4)]),vet('#ffffff',.7,.2,.25,.0,1.,1.),col=c)
def v9():
    """peroksit birikir; enzim temizler, azalınca tel içeriden ağarır"""
    lens(34);fon(renk='#3a2848');isik(1.7,1.1);K=Kok(koyu=1.);g=np.random.default_rng(7);n=64;HM=h2o2(.27);P=np.array(sec(n,((-2.6,2.6),(-2.6,-1.5),(-10,1.5)),.85));n=len(P);HP=[(ob(HM),P[i],g.random(),g.uniform(0,6.28,3)) for i in range(n)];EM=[protein('enz','#38d8c0',.72,i+1,.3) for i in range(3)];EN=[(ob(EM[i%3]),np.array([(-1.9,-2.6,-6.6),(1.9,-2.7,-4.6),(-1.6,-2.7,-2.2),(1.4,-2.6,-8.6),(.2,-3.,.2)][i],float)) for i in range(5)];SUY=Toplu(60,mat('sy','#7fd0ff','#ffffff',1.,.05,ic=.25,camsi=True,alfa=.4),2);sf=g.random(60)
    def kare(u,t):
        az=ss(.56,.80,u)
        for i,(o,p0) in enumerate(EN):k=ss(.40+.02*i,.48+.02*i,u)*(1-ss(.58+.035*i,.68+.035*i,u));koy(o,p0+[.35*math.sin(t*1.6+i),0,.45*math.cos(t*1.3+i*2)],k*(1+.10*max(0,math.sin(t*8+i))),(t*.5+i,i,t*.4))
        for i,(o,p0,f,r) in enumerate(HP):a=ss(.02+.34*f,.10+.34*f,u);d=min(np.linalg.norm(p0-q) for _,q in EN);y=ss(.48,.54,u)*(1-az)*(d<1.7);koy(o,p0+[.15*math.sin(t*2+i),0,.3*math.sin(t*1.4+f*9)],a*(1-y)*(1+.25*az),r+t*.7)
        q=(sf+t*.5)%1;j=(np.arange(60)%5);E=np.array([e for _,e in EN]);SUY.kare(E[j]+np.c_[.9*np.sin(sf*50),-.5-.3*sf,-.3+2.4*q],.16*np.sin(q*math.pi)*ss(.48,.54,u)*(1-az)+1e-4);s=ss(.64,.98,u);K.S.renk(lambda z:1-s*(.55+.45*ss_(z,s*1.2,s*1.2-.4)));kamera(lerp(lerp(23,16.5,ss(0,.3,u)),24,ss(.66,.96,u)),lerp(-.28,.24,u),lerp(.06,.02,u),(0,0,lerp(-5.6,-2.6,ss(.6,.95,u))));k_=min(range(n),key=lambda i:np.linalg.norm(HP[i][1]-np.array([-.8,-2.,-5.4]))+3*HP[i][2]*(HP[i][2]>.3));anc('per',HP[k_][0].location);anc('enz',EN[1][0].location)
    return kare
# ---------- beden sahneleri ----------
SNR=[(0,1.,86.),(0,2.4,80.5),(0,4.2,72),(2.6,3.4,69.5),(5.2,2.4,74.),(7.6,.6,81.),(7.2,-1.6,88.),(4.4,-4.4,92.2),(2.,-5.4,93.2)]
def saclar(ak0=.3,ak1=.7,sin0=.24,sin1=.46,g0=0.):
    """kafa derisinde saç telleri + boyundan saç köklerine sempatik sinir; ak0..ak1 arası bir kısmı ağarır"""
    def ek(G):
        g=np.random.default_rng(5);v=G.vb;nn=norm_(G.beden);nn=nn*np.sign(nn[np.argmax(v[:,2]),2]);i=np.flatnonzero((v[:,2]>84.5)&(v[:,1]>-6.6+.0*v[:,2])&(v[:,2]>93.5-.62*np.maximum(v[:,1]+6.6,0)));i=g.choice(i,420,False);K=16;q=np.linspace(0,1,K)[None,:,None];b=v[i];d=nn[i]*.9+np.array([0,.25,0]);L=g.uniform(3.4,5.4,(len(i),1,1));P=b[:,None]+d[:,None]*L*q+np.array([0,.5,-1.])*L[:,:]*.42*q**2.2;R=np.tile(.12*(1-.75*np.linspace(0,1,K)**2),(len(i),1));m=vet('#ffe8d0',.6,.3,.12,.05,2.,.8);a,f=boru(P,R,6);o=ob(mesh('sclr',a,f,m,col=np.ones((len(a),3))));o.visible_shadow=False;w=np.repeat(g.random(len(i)),K*6);z=np.tile(np.repeat(np.linspace(0,1,K),6),len(i))
        Y=[SNR]+[SNR[:-3]+[(7.2-.3*j,-1.6+1.3*j,88.),tuple(b[k]+[0,0,-.1])] for j,k in enumerate(g.choice(np.flatnonzero((b[:,0]>-2)&(b[:,1]<4)),7,False))]
        for j,y in enumerate(Y):tek(_yolk(y,90),np.linspace(.26 if j==0 else .16,.07,90),'smp',G.M['omurilik'],7)
        A_=Akis([_yolk(y,160) for y in Y],'#fff08a',110,.42,.4,2.6,5);kt=b[g.choice(np.flatnonzero((b[:,0]>-3)&(b[:,1]<5)),60)];NA=Toplu(180,mat('na','#ff6ad0','#ffe0f4',.9,.2,ic=.75),2);nf=g.random(180);nd=g.normal(0,1,(180,3));e0,e1=C('#4a2614'),C('#f6f5f0')
        cm=G.ten.node_tree.nodes['CAM'];G.ten.node_tree.nodes['RENK'].outputs[0].default_value=(*linlin('#d08a70'),1)
        def kare(u,t,G):
            cm.inputs[3].default_value=.62*ss(sin1-.10,sin1+.06,u);A_.kare(t,1. if u>sin0 else 0.,.7,bas=np.clip((u-sin0)/(sin1-sin0),0,1),olc=.75);k=np.clip((ss(ak0,ak1,u)*1.5-w*1.1-z*.3)*4,0,1)[:,None]*(w<.6)[:,None];renk_yaz(o,e0*(1-k)+e1*k);q=(nf+t*.5)%1;NA.kare(kt[np.arange(180)%60]+nd*[.6,.6,.45]*q[:,None]+[0,-.1,.25],.17*np.sin(q*math.pi)*ss(sin1-.02,sin1+.08,u)+1e-4)
        return kare
    return ek
def v11():return govde_sahne([(0,(50,-.42,.08,(0,0,83))),(.16,(42,-.36,.10,(0,0,85))),(.32,(48,.52,.06,(2,0,80))),(.50,(30,.46,.22,(3,-1,90))),(1,(27,.10,.26,(2.6,-2,91.4)))],parla={'beyin':[(0,.2),(.10,1.2),(.4,.6),(.6,.1)],'hipotalamus':[(0,.4),(.12,1.2),(.5,.2)]},nabiz=(1.3,1.8,.1,.3),ten=[(0,1.,'#ffb59a'),(.4,1.1,'#ffb59a'),(1,1.1,'#ffb59a')],capa={'sac':(2.4,-5.6,93.)},ek=saclar(.58,.98,.18,.46))
def v12():return govde_sahne([(0,(60,-.10,.03,(1,-1,51))),(.18,(44,.10,.03,(1,-1,49))),(.32,(60,.40,.02,(2,0,43))),(.44,(40,.46,.04,(4,0,37))),(.60,(74,.22,.04,(1,0,46))),(.78,(38,.44,.14,(3,-1,88))),(1,(30,.16,.22,(2.6,-2,90.6)))],sinyal=[('beyin>adrenal',.22,.42)],akis=[('adrenal','kalp','#ffd24a',.42,.58,90)],parla={'kalp':[(0,.3),(.12,1.),(.36,.3)],'adrenal':[(.34,0),(.44,1.4),(.62,.6)]},gizle=('bagirsak','mide'),nabiz=(1.5,2.5,.05,.4),capa={'adrenal':(5.2,1.2,37.6)},ek=saclar(.72,.98,.64,.76))
def b12_(G):
    """B12: mideden protein alır, ince bağırsağın sonunda emilir; sonra tiroit"""
    p=_yolk([(0,-6,75),(0,-1.4,70),(0,.6,60),(.6,1.,50),(3.4,-1.6,44.5),(7.4,-4.6,40.),(5,-7.,35.6),(1.,-6.4,32),(-3,-7.,26),(3,-7.4,21),(-4,-6.8,15.5)],160);n=26;g=np.random.default_rng(2);B=Toplu(n,mat('b12','#ff3a5a','#ffd0dc',.9,.2,ic=.8),3);PR=Toplu(n,mat('if','#58d8ff','#ffffff',.9,.2,ic=.35,camsi=True,alfa=.35),3);f=g.random(n);d=g.normal(0,.7,(n,3));d[:,1]=-np.abs(d[:,1]);e=np.array([-4,-6.8,15.5]);HL=ob(mesh('hl',*kure(1.9,3),parla_mat('#ffb040',.9)));HL.visible_shadow=False
    def kare(u,t,G):
        q=np.clip((u-.02-.20*f)/.42,0,1);i=(q*159).astype(int);y=np.clip((u-.46-.12*f)/.12,0,1);P=p[i]+d;sn=np.c_[np.full(n,-1.)+d[:,0],3.+0*f,20+16*f];P=P*(1-y[:,None])+sn*y[:,None];k=(q>0)*(1-ss_(y,.7,1.));B.kare(P,.52*k+1e-4);PR.kare(P,.98*k*ss_(q,.42,.56)*(1-ss_(y,.0,.3))+1e-4);koy(HL,(0,8.,68.4),4.4*ss(.72,.82,u)*(1+.1*math.sin(t*7))+1e-3);HL.hide_render=bool(u<.7)
    return kare
def v13():return govde_sahne([(0,(72,-.16,.04,(2,0,46))),(.18,(50,.16,.03,(4,-1,39))),(.36,(58,.05,.03,(0,-1,27))),(.56,(50,-.14,.03,(-1,-1,21))),(.76,(34,-.20,.02,(0,-1,68))),(1,(27,.16,.02,(0,-1,68.4)))],parla={'mide':[(0,0),(.14,1.),(.36,.2)],'bagirsak':[(.34,0),(.46,.45),(.66,.1)]},capa={'tiroit':(1.8,-3.6,69.4),'bagirsak':(-4,-7,15.5),'mide':(7,-6,39)},nabiz=(1.15,),ek=b12_)
def v5():
    """genler: sarmal döner; yaş ilerledikçe önünden geçen tel ağarır"""
    lens(34);fon(renk='#1c2c5a');isik(2.0,1.05);n0=set(S.collection.objects);dna(34,2.3,.72);E=bos();[setattr(o,'parent',E) for o in set(S.collection.objects)-n0 if o!=E and o.parent is None];E.location=(-1.9,1.5,0);g=np.random.default_rng(3);SC=[Sac([(x+3.2,-1.+y,-17),(x+3.0,-1.+y,-5),(x+2.6+e,-1.2+y,6),(x+1.6+e,-1.6+y,17)],.42,16,160) for x,y,e in((0,0,0),(1.05,.5,.3),(-1.05,.7,-.3),(2.,1.2,.4),(.5,1.6,-.1))];a0=[.0,.16,.08,.24,.32];SG=ob(mesh('sg',*kure(1.7,3),parla_mat('#ffd24a',1.1)))
    def kare(u,t):
        E.rotation_euler=(0,.10,t*.55);z=lerp(-7,6,(t*.16)%1);koy(SG,(-1.9,-.8,z),.9*(1-ss(.46,.6,u)*.6)*math.sin(((t*.16)%1)*math.pi)+1e-3)
        for s,a in zip(SC,a0):b=ss(.48+a,.84+a*.5,u)*1.25;s.renk(lambda w:ss_(w,b-.2,b) if b>.01 else 1+0*w)
        kamera(lerp(31,36,ss(.4,.9,u)),lerp(-.22,.18,u),lerp(.10,.02,u),(lerp(-1.4,.4,ss(.36,.6,u)),0,0));anc('gen',(-.6,-.8,2.2))
    return kare
def deri_(z0=-9.,renk=('#e2a888','#c98464')):
    x,y=np.linspace(-16,16,150),np.linspace(-5,18,100);X,Y=np.meshgrid(x,y,indexing='ij');v=np.c_[X.ravel(),Y.ravel(),0*X.ravel()+z0];v[:,2]+=gur(v,.35,.22)+gur(v+9,1.4,.07);ob(mesh('dr',v,izgara(150,100),et('dr',renk[0],renk[1],'#ffe6d2',.4,.42,ic=.06,lek=.5,tb=.35,to=3.)));q=np.linspace(0,1,24)[None];yv=np.stack([np.repeat(x[:,None],24,1),np.full((150,24),-5.),v[:,2].reshape(150,100)[:,:1]*(1-q)+(z0-9)*q],-1).reshape(-1,3);z=yv[:,2]-z0;k=ss_(z,-.7,-1.0)[:,None];ob(mesh('ky',yv,izgara(150,24),vet('#ffc8b4',.3,.4,.06,.4,2.4),col=C('#d08a6a')*(1-k)+C('#e08a80')*k))
def v6():
    """beş telin dibi yeniden koyu çıkar; ötekiler beyaz kalır"""
    lens(34);fon(renk='#24506a');isik(2.0,1.1);deri_();g=np.random.default_rng(8);X=[(-4.6,.5),(-2.3,-.6),(0.1,.2),(2.4,-.5),(4.7,.6)];T_=[];W_=[]
    for x,y in X:T_.append(Sac([(x,y,-9.6),(x+.1,y,-3),(x+.5*(x*.1),y-.5,4),(x*1.10+.4,y-1.4,13)],.50,20,200))
    for x,y in((-7.2,4.5),(-4.8,6.4),(-1.8,5.2),(1.4,6.2),(4.2,5.),(7.4,5.4),(-9.6,7),(9.8,7.4),(0,9),(-3.4,10),(3.6,10)):s=Sac([(x,y,-9.6),(x,y,-3),(x*1.04,y-.5,4),(x*1.12+.4,y-1.4,13)],.50,16,150);s.renk(lambda z:0*z);W_.append(s)
    hl=Toplu(5,parla_mat('#ffc060',1.6),3)
    def kare(u,t):
        for i,s in enumerate(T_):b=ss(.10+.03*i,.60+.03*i,u)*.52;s.renk(lambda z:1-ss_(z,b-.03,b+.03) if b>.005 else 0*z)
        hl.kare(np.array([[x,y-.4,-8.8] for x,y in X]),1.1*ss(.08,.18,u)*(1-ss(.5,.62,u))*(1+.1*math.sin(t*8))+1e-4);y=ss(.56,.92,u);kamera(lerp(34,37,y),lerp(-.30,.26,u),lerp(.12,.30,y),(0,lerp(0,3,y),lerp(-2.4,-3.4,y)));anc('geri',(.3,-.4,lerp(-7.6,-3.2,ss(.1,.5,u))))
    return kare
def makas():
    """makas: iki bıçak + halkalar; pivot 0'da, ağız -x'e bakar. kollar[i].rotation y ile açılır"""
    E=bos();cm=mat('clk','#c8d4e4','#ffffff',.9,.12,ic=.10);cm.node_tree.nodes['P'].inputs['Metallic'].default_value=.75;pm=et('plk','#ff5a4a','#e03a30','#ffd8c8',.6,.25,ic=.12,lek=.3,tb=.03);K=[]
    for s in(1,-1):
        A=bos();A.parent=E;x=np.linspace(0,1,40);w=.52*(1-x)**.55+.03;v=np.concatenate([np.c_[-6.2*x,0*x+y*.10+s*.11,s*(-.10+0*x)+sg*0+(s*w if sg>0 else 0*w)] for y in(-1,1) for sg in(0,1)]);I=lambda a,b:np.array([(a*40+k,b*40+k,b*40+k+1,a*40+k+1) for k in range(39)]);ob(mesh('bc',v,np.concatenate([I(0,1),I(1,3),I(3,2),I(2,0)]),cm,smooth=False)).parent=A
        tek(_yolk([(-.3,s*.11,s*.2),(1.6,s*.11,-s*.35),(3.2,s*.11,-s*.95)],24),np.linspace(.34,.28,24),'kl',cm,12).parent=A;a=np.linspace(0,2*math.pi,60);tek(np.c_[4.5+1.45*np.cos(a),0*a+s*.11,-s*1.5+1.05*np.sin(a)],.30,'hk',pm,12).parent=A;K.append(A)
    ob(mesh('vd',*kure(.28,3),cm),(0,-.2,0)).parent=E;return E,K
def v7():
    """çekince kök zedelenir; makas dibinden keser"""
    lens(34);fon(renk='#4a2c3a');isik(2.0,1.1);K=Kok(koyu=0.,ust=22);E,A=makas();zk=11.2;KS=Sac([(0,0,-6.2),(0,0,0),(0,0,9),(.5,-.6,14),(1.6,-1.8,20),(2.3,-2.2,22)],1.35);KS.renk(lambda z:0*z);v=K.S.v.reshape(-1,28,3);j=int(np.argmax(v.mean(1)[:,2]>zk));me=K.S.o;uv=v.copy();uv[:j]=uv[j];uv=uv.reshape(-1,3);av=v.copy();av[j:]=av[j];upd(KS.o,av.reshape(-1,3));HL=ob(mesh('hl',*kure(3.6,3),parla_mat('#ff3a2a',.7)));HG=ob(mesh('hg',*kure(3.6,3),parla_mat('#58ffb0',.4)))
    for x,y,e in((-6.4,2.6,-1.2),(6.6,3.2,1.6),(-10.8,4.4,-2),(10.8,4.6,1.2)):Sac([(x,y,-4),(x,y,7),(x+e*.4,y-.6,13),(x+e*1.6,y-2.,20)],1.1,20,120)
    w0=uv.copy()
    def kare(u,t):
        ck=ss(.02,.12,u)*(1-ss(.18,.26,u));tt=.35*ck*math.sin(t*22)*.3;k=ss(.42,.60,u);kes=u>.41;upd(me,w0+[0,0,1.5*ck+.02]);me.location=(5.*k*k+tt,-3.*k,(-9.*k*k));me.rotation_euler=(.5*k,1.3*k,0);me.hide_render=bool(k>.97);KS.o.location=(tt,0,1.5*ck);koy(HL,(0,-.6,-8.6),ck*(1+.14*math.sin(t*12))+1e-3);gi=ss(.24,.36,u);ck2=ss(.62,.76,u);koy(E,(1.6+13*(1-gi)+13*ck2,-2.0,zk+.1),1.25,(0,0,0));ac=.42*(1-ss(.37,.41,u))+.10*ss(.46,.56,u)
        for s,a in zip((1,-1),A):a.rotation_euler=(0,s*ac,0)
        koy(HG,(0,-.6,-8.9),.62*ss(.70,.86,u)*(1+.08*math.sin(t*5))+1e-3);a=ss(.18,.32,u);b=ss(.62,.84,u);kamera(lerp(lerp(27,30,a),32,b),lerp(-.28,.20,u),lerp(.04,.10,a)*(1-b*.6),(0,0,lerp(lerp(-5.4,10.6,a),-1.6,b)));anc('kes',(.4,-1.8,zk+.3))
    return kare
exec(RUN)
