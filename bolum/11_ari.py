import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
ZEH,HIS='#d8f05a','#ffab2e'
def bos(ad='bos',ana=None):e=bpy.data.objects.new(ad,None);S.collection.objects.link(e);e.parent=ana;return e
class Ari:
    """bal arısı. Yerel başlangıç: karnın ucu (iğne çıkışı) deri yüzeyinde; baş +x yönünde"""
    def __init__(o,yaw=.5,s=1.,kil=2600):
        o.b=bos('ari');o.yaw=yaw;o.b.rotation_euler=(0,0,yaw);o.b.scale=(s,)*3;g=np.random.default_rng(3);ek=lambda q,a=None:(setattr(q,'parent',a or o.b),q)[1];koyu,bal,sari=C('#2a1710'),C('#d98a1e'),C('#f2b84a');gm=vet('#ffcf8a',.55,.32,.08,.25,5.,.6)
        # karın: ucu aşağı bükük, bantlı
        K=170;na=48;q=np.linspace(0,1,K);p=_yolk([(0,0,1.0),(.6,0,2.4),(2.3,0,4.2),(4.6,0,5.2),(6.9,0,5.6)],K);R=np.interp(q,[0,.06,.22,.5,.78,.94,1],[.16,.62,1.45,2.15,2.05,1.1,.5]);bd=(q*6.2)%1;R=R*(1+.035*np.sin(bd*math.pi));v,f=boru([p],R[None],na);w=np.repeat(bd,na);bant=np.clip((w-.42)/.10,0,1)*np.clip((.99-w)/.05,0,1);c=bal[None]*(1-bant[:,None])+koyu[None]*bant[:,None];c[np.repeat(q,na)<.07]=koyu*1.3;ek(ob(mesh('karin',v,f,gm,col=c)));o.kp,o.kR=p,R
        # göğüs, baş
        v,f=kure(1,5);tg=v*[2.35,2.05,2.1];ek(ob(mesh('gogus',tg*(1+gur(v,3.,.04))[:,None],f,gm,col=np.tile(C('#7a4a1c'),(len(v),1))),(9.0,0,5.9)));v4,f4=kure(1,4);ek(ob(mesh('bas',v4*[1.05,1.55,1.5],f4,gm,col=np.tile(C('#4a2c18'),(len(v4),1))),(12.0,0,5.0)));ek(tek(_yolk([(10.6,0,5.6),(11.6,0,5.2)],8),.7,'boyun',gm,12,np.tile(koyu,(96,1))))
        gz=et('goz','#2c1a14','#120a08','#ffb27a',.8,.14,ic=.05,lek=3.,tb=.2)
        for s_ in(1,-1):
            ek(ob(mesh('goz',v4*[.72,.42,1.12],f4,gz),(12.15,s_*1.28,5.25),(s_*.25,0,s_*-.25)));a=_yolk([(12.8,s_*.4,5.6),(13.6,s_*.8,6.7),(14.9,s_*1.5,6.3),(15.6,s_*1.9,5.7)],30);ek(tek(a,np.linspace(.15,.10,30),'anten',gm,8,np.tile(koyu,(240,1))))
        ek(tek(_yolk([(12.8,0,4.3),(13.1,0,3.3),(12.8,0,2.5)],14),np.linspace(.32,.10,14),'dil',gm,8,np.tile(C('#6b3a18'),(112,1))))
        # tüyler
        P=[];cc=[];n1=int(kil*.72)
        d=g.normal(size=(n1,3));d/=np.linalg.norm(d,axis=1)[:,None];b_=np.array([9.0,0,5.9])+d*[2.3,2.0,2.05];L=g.uniform(.45,.95,n1);dd=d+g.normal(0,.22,(n1,3))+[-.25,0,0]
        for a,e,l in zip(b_,dd,L):P.append([a,a+e*l*.55,a+e*l+[-.12*l,0,-.10*l]]);cc.append(sari*g.uniform(.6,1.1))
        i=g.integers(12,165,kil-n1);an=g.uniform(0,6.28,kil-n1);T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]
        for k,a in zip(i,an):
            y=np.array([0,1.,0]);x=np.cross(T[k],y);n=x*math.cos(a)+y*math.sin(a);b0=p[k]+n*R[k]*.98;l=g.uniform(.25,.5);e=n*.55-T[k]*.8;P.append([b0,b0+e*l*.6,b0+e*l]);cc.append(sari*g.uniform(.55,1.))
        P=np.array(P);v,f=tupler(P,np.array([.026,.020,.004])[None].repeat(len(P),0),4);ek(ob(mesh('tuy',v,f,vet('#ffe8b0',.7,.5,.12,.0,1.,.1),col=np.repeat(cc,12,0)))).visible_shadow=False
        # bacaklar
        for s_ in(1,-1):
            for L_ in([(10.2,s_*1.2,4.6),(11.6,s_*2.6,5.),(12.6,s_*3.4,2.),(13.4,s_*3.7,.12)],[(9.,s_*1.4,4.3),(9.2,s_*3.8,5.),(9.6,s_*5.2,1.8),(9.9,s_*5.9,.12)],[(7.8,s_*1.3,4.4),(6.4,s_*3.6,5.2),(4.6,s_*5.,2.2),(3.4,s_*5.8,.12)]):
                a=np.concatenate([np.array(x)*(1-np.linspace(0,1,14)[:,None])+np.array(y)*np.linspace(0,1,14)[:,None] for x,y in zip(L_[:-1],L_[1:])]);from scipy.ndimage import gaussian_filter1d;a=gaussian_filter1d(a,1.3,axis=0,mode='nearest');u_=np.linspace(0,1,len(a));ek(tek(a+np.c_[0*u_,0*u_,1e-4*np.arange(len(a))],np.interp(u_,[0,.2,.4,.62,.75,1],[.34,.42,.28,.40,.20,.10]),'bacak',gm,10,np.tile(koyu*1.4,(len(a)*10,1))))
        # kanatlar
        wm=mat('kanat','#f0e6d0','#ffffff',.9,.12,ic=.05,camsi=True,alfa=.10);wm.node_tree.nodes['CAM'].inputs[4].default_value=.45;vm=mat('kdam','#8a5a28','#ffe0b0',.5,.4,ic=.08);o.kan=[];n=50;q=np.linspace(0,1,n)
        for s_ in(1,-1):
            for L_,z0,x0,ac in((8.4,7.7,9.6,.52),(5.6,7.5,8.6,.30)):
                e=bos('ke',o.b);e.location=(x0,s_*1.1,z0);o.kan.append((e,s_,ac));ust=.75*np.sin(q*math.pi)**.6*(.5+.6*q)*L_/8;alt=-1.75*np.sin(q*math.pi)**.55*(.35+.75*q)*L_/8;V_=np.array([(-L_*x,s_*(-(a*(1-w)+b*w)),.08*math.sin(w*8)*math.sin(x*4)) for x,a,b in zip(q,ust,alt) for w in np.linspace(0,1,10)]);k=ob(mesh('kanat',V_,izgara(n,10),wm));k.parent=e;k.visible_shadow=False;L2=[np.c_[-L_*q,-s_*(ust*(1-w)+alt*w),0*q+.03] for w in(0.,.2,.45,.7,1.)];v,f=boru(np.array(L2),.05,5);k=ob(mesh('kd',v,f,vm));k.parent=e
        o.kur(0)
    def kur(o,t,ucus=0.):
        for i,(e,s_,ac) in enumerate(o.kan):
            if ucus:e.rotation_euler=(s_*(.2+.85*math.sin(t*67+i*.3)),-.05,-s_*(1.0+.1*ac))
            else:e.rotation_euler=(s_*.10,.06+.02*math.sin(t*3),-s_*ac*.75)
    def yer(o,p,rz=0,ry=0,rx=0):o.b.location=p;o.b.rotation_euler=(rx,ry,o.yaw+rz)
class Igne:
    """dik iğne: ucu -z. L boy, r kalınlık. kur(a,b): iki testerenin kayması"""
    def __init__(o,L=9.,r=.42,ana=None,n=10):
        o.b=bos('igne',ana);o.L=L;K=70;q=np.linspace(0,1,K);ek=lambda x:(setattr(x,'parent',o.b),x)[1]
        sm=mat('stil','#c9782a','#ffe2a8',.8,.18,ic=.12,camsi=True,alfa=.42,tane=.15,tolc=1.5/r);sm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;lm=et('lanset','#d8862e','#8a4414','#ffe6b0',.8,.20,ic=.12,lek=.8/r,tb=.15,to=2./r,coat=1.)
        z=-L*.90*q;ek(tek(np.c_[0*q,0*q+r*.55,z],r*1.12*np.interp(q,[0,.12,.7,.93,1],[1.25,1.,.82,.45,.04]),'stil',sm,24)).visible_shadow=False;o.T=[]
        for s in(-1,1):
            e=bos('lan',o.b);o.T.append(e);z=-L*q;R=r*.60*np.interp(q,[0,.6,.9,1],[1.,.92,.55,.03]);p=np.c_[s*r*.62*np.interp(q,[0,.85,1],[1,.95,.35]),0*q-r*.45,z];x=tek(p,R,'lan',lm,18);x.parent=e;P=[];RR=[]
            for i in range(n):
                zq=.985-.058*i-.0012*i*i;j=int(zq*(K-1));c=p[j];w=np.linspace(0,1,9);b=r*(.62+.32*min(1,i/3))*(1-.03*i);P.append(np.c_[c[0]+s*(R[j]*.35+b*1.35*w**.75),c[1]-.12*b*w,c[2]+b*(-.45+1.55*w**1.7)]);RR.append(b*.46*(1-w)**.75+.008*r)
            v,f=boru(np.array(P),np.array(RR),12);x=ob(mesh('cen',v,f,lm));x.parent=e;o.uc=[np.array(a[-1]) for a in P]
    def kur(o,a,b):o.T[0].location.z=a;o.T[1].location.z=b
class Aygit:
    """arının ardından kalan düzenek: soğan, zehir kesesi, kas levhaları, sinir düğümü. z=0 deri, iğne aşağı"""
    def __init__(o,L=5.6,s=1.,kopuk=True):
        o.b=bos('aygit');o.b.scale=(s,)*3;ek=lambda x:(setattr(x,'parent',o.b),x)[1];o.ig=Igne(L,.30,o.b);v,f=kure(1,5)
        sg=mat('sogan','#e08a34','#ffe8b8',.9,.14,ic=.12,camsi=True,alfa=.34);sg.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;w=v*np.where(v[:,2:]>0,[.95,.80,1.05],[.95,.80,1.55]);w[:,:2]*=(1-.35*np.clip(-v[:,2:],0,1)**2);o.sg=ek(ob(mesh('sogan',w,f,sg),(0,0,1.35)));o.sg.visible_shadow=False
        ks=mat('kese','#f3e6b0','#ffffff',1.,.10,ic=.08,camsi=True,alfa=.24,tane=.3,tolc=1.2);ks.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.kv=v*np.interp(v[:,2],[-1,-.6,.1,1],[.55,.85,1.05,.98])[:,None]*np.array([1.75,1.6,2.25])*(1+gur(v,1.3,.06))[:,None];o.ks=ek(ob(mesh('kese',o.kv,f,ks)));o.ks.visible_shadow=False;o.zh=ek(ob(mesh('zeh',o.kv*.88,f,mat('zeh',ZEH,'#fbffd8',.8,.10,ic=.36,camsi=True,alfa=.62))));o.kc=np.array([.7,.35,5.2])
        yo=_yolk([(0,0,2.2),(.1,.15,2.8),(.5,.3,3.5)],20);ek(tek(yo,np.linspace(.42,.55,20),'boru',ks,16)).visible_shadow=False
        # kas demetleri + levhalar
        km=vet('#ff9a88',.5,.26,.10,.16,2.,1.);lv=et('lev','#b8641e','#7a3a10','#ffe0a8',.7,.24,ic=.10,lek=1.,tb=.2);o.KS=[]
        for sx in(-1,1):
            a=np.linspace(-.9,1.0,18);x=np.linspace(0,1,8);V_=np.array([(sx*(1.15+1.5*w_*(1-.3*c_*c_)),-.15-.55*w_,.55+1.75*(c_+1)/2+.55*w_) for c_ in a for w_ in x]);F_=izgara(18,8);ek(ob(mesh('lev',np.r_[V_,V_+[0,.14,0]],np.r_[F_,F_[:,::-1]+len(V_)],lv)));P=[]
            for j in range(9):P.append(_yolk([(sx*.55,-.55,.9+.17*j),(sx*1.35,-.95-.1*(j%2),1.15+.21*j),(sx*2.35,-.72,1.35+.23*j)],16))
            o.KS.append(np.array(P))
        P=np.concatenate(o.KS);o.kq=np.sin(np.linspace(0,1,16)*math.pi);v2,f2=tupler(P,.13,9);o.kas=ek(ob(mesh('kas',v2,f2,km,col=np.repeat(np.array([C('#c4323a')*x for x in np.random.default_rng(2).uniform(.8,1.2,18)]),16*9,0))))
        # sinir düğümü
        nm=et('dug','#ffdc62','#f0a428','#fffad8',.8,.22,ic=.30,lek=1.5,tb=.2);v3,f3=kure(1,4);o.dc=np.array([-1.35,-1.2,3.75]);o.dg=ek(ob(mesh('dug',v3*[.62,.48,.55]*(1+gur(v3,2.,.10))[:,None],f3,nm),o.dc));o.hl=ek(ob(mesh('hl',*kure(1.,3),parla_mat('#ffd84a',1.6)),o.dc));P=[];o.SY=[]
        for h in((-2.0,-.95,2.6),(-1.2,-1.05,2.0),(1.9,-1.1,2.7),(1.2,-1.1,2.0),(.1,-.9,1.9),(-.2,-1.2,4.8)):y=_yolk([o.dc,(o.dc*.55+np.array(h)*.45)+[0,-.35,.25],h],30);P.append(y);o.SY.append(y)
        v4,f4=tupler(np.array(P),np.linspace(.10,.045,30)[None].repeat(6,0),8);ek(ob(mesh('sn',v4,f4,nm)));o.pl=[ek(ob(mesh('pl',*kure(1.,2),parla_mat('#fff2a0',3.)))) for _ in range(12)]
        if kopuk:   # kopmuş doku uçları
            g=np.random.default_rng(8);P=[]
            for j in range(26):a=g.uniform(0,6.28);b=np.array([.4+1.4*math.cos(a),.2+1.2*math.sin(a),6.6+g.uniform(-.8,.6)]);P.append(_yolk([b,b+[.3*math.cos(a),.3*math.sin(a),.7],b+[g.uniform(-.6,.9),g.uniform(-.6,.6),g.uniform(.9,2.0)]],14))
            v5,f5=tupler(np.array(P),np.linspace(.13,.012,14)[None].repeat(26,0),7);o.kp=ek(ob(mesh('kop',v5,f5,vet('#ffd0c0',.6,.22,.10,.1,3.,1.),col=np.repeat(np.array([C('#e8a08c')*x for x in g.uniform(.7,1.2,26)]),14*7,0))))
        o.kur(0,0.,1.)
    def kur(o,t,at=1.,dol=1.,hz=1.5):
        """at: çalışma gücü, dol: zehir doluluğu"""
        f=t*hz*2*math.pi;k=at*(.5+.5*math.sin(f));A_=.34*at*math.sin(f);o.ig.kur(A_,-A_);S_=(.62+.38*dol)*(1-.10*k);o.ks.scale=(S_,S_,S_*(1+.05*k));o.zh.scale=(S_*(.35+.65*dol)**.4,)*3;c=o.kc-[0,0,2.25*(1-S_)*.7];o.ks.location=Vector(c);o.zh.location=Vector(c);o.sg.scale=(1+.05*k,1+.05*k,1-.03*k)
        P=np.concatenate(o.KS).copy();P[...,1]-=.16*k*o.kq[None];R=.13*(1+.45*k*o.kq)[None].repeat(18,0);upd(o.kas,tupler(P,R,9)[0]);o.hl.scale=((.75+.55*k)*min(1,at*2)+1e-3,)*3
        for i,x in enumerate(o.pl):q=(t*1.1+i/12)%1;y=o.SY[i%6];x.location=Vector(yol(y,q)+[0,-.08,0]);x.scale=(.17*math.sin(q*math.pi)*min(1,at*2)+1e-3,)*3
class Damla:
    """iğnenin içinden dokuya akan zehir; P0 iğne üstü, P1 uç, yay: yayılma yarıçapı"""
    def __init__(o,P0,P1,yay,n=260,r=(.07,.18),tohum=4,zmax=-1.2,ic=.45):
        g=np.random.default_rng(tohum);o.n=n;o.P0,o.P1=np.array(P0,float),np.array(P1,float);o.f=g.random(n);a=g.uniform(0,6.28,n);R=g.random(n)**.55;o.h=np.c_[o.P1[0]+yay[0]*R*np.cos(a),o.P1[1]-.15-g.uniform(0,.5,n),np.minimum(o.P1[2]+yay[1]*R*np.sin(a),zmax)];o.r=g.uniform(*r,n);o.T=Toplu(n,mat('zd',ZEH,'#fbffe0',.8,.15,ic=ic),2);o.g=g.uniform(0,6.28,(n,3))
    def kare(o,t,k):
        """k 0..1 ne kadarı çıktı"""
        w=np.clip((k*1.55-o.f)/.55,0,1);a=np.clip(w/.22,0,1);b=np.clip((w-.22)/.78,0,1);b=1-(1-b)**2;P=o.P0*(1-a)[:,None]+o.P1*a[:,None];P=P*(1-b)[:,None]+o.h*b[:,None]+.07*np.sin(t*1.8+o.g)*b[:,None];o.T.kare(P,o.r*np.minimum(1,w*8)*(.6+.4*b)+1e-4)
def cukur(k,R=1.5,x0=0.):
    """iğnenin çevresinde deri yukarı çekilir"""
    def fn(v):w=v.copy();r2=((v[:,0]-x0)/R)**2+(np.maximum(v[:,1]-1.,0)/R)**2;w[:,2]+=k*np.exp(-r2)*np.exp(np.minimum(v[:,2],0)/3.);return w
    return fn
def kab(H,gen=6.):
    def fn(v):w=v.copy();q=np.exp(-(np.abs(v[:,0])/gen)**2.6)*np.exp(-(np.maximum(v[:,1]-4,0)/5.)**2)*(1-ss_(-v[:,2],2.,10.));w[:,2]+=H*q;return w
    return fn
def kizar(b,k,gen=7.):
    for p in(b.ust,b.ep,b.kol,b.on):q=(k*np.exp(-(np.abs(p.v[:,0])/gen)**3)*np.exp(-(np.maximum(p.v[:,1]-6,0)/5)**2)*(1-ss_(-p.v[:,2],4,8)))[:,None];p.renk(p.col*(1-q)+(p.col*.45+C('#ff5a4c')*.62)*q)
def v1():
    """arı sokar, uçar; iğne kalır ve çalışır"""
    lens(34);fon();isik(2.3,1.);b=Blok(kil=False);b.kur(lambda v:v);M=Ari(.32);G=Aygit(4.6,.62);D=Damla((0,-.5,-.2),(0,-.85,-2.9),(4.6,2.0))
    def kare(u,t):
        k=ss(.26,.60,u);M.yer((-1.5*k+12*k**1.5,-.45-5*k**1.5,9.*k+16*k**1.5),.5*k,-.35*k,.12*math.sin(t*2)*k);M.kur(t,1. if u>.16 else 0);M.b.scale=(.86,)*3
        ay=ss(.27,.33,u);G.b.scale=(.62*max(ay,.001),)*3;G.kur(t,ss(.34,.44,u),1-.45*ss(.40,1,u));D.kare(t,ss(.10,1.02,u)*.9);b.kur(kab(1.0*ss(.45,1,u)));kizar(b,.6*ss(.3,.9,u));G.b.location=(0,-.45,.05+.97*ss(.45,1,u))
        kamera(lerp(52,21,ss(.28,.72,u)),lerp(-.42,.16,u),lerp(.16,.07,u),(lerp(4.2,.1,ss(.25,.62,u)),0,lerp(3.0,1.0,ss(.25,.62,u))));anc('igne',(.5,-1.3,3.9))
    return kare
def v2():
    """çengelli iki testere, çok yakın"""
    lens(34);fon(renk='#5a2410');isik(1.7,1.1);dip(150,11.,('#a8563a','#7a3420'),'#451a10');I=Igne(26,1.75);I.b.location=(0,0,13);g=np.random.default_rng(5);n=70;TZ=Toplu(n,parla_mat('#ffd890',1.5),2);tp=g.uniform([-9,-7,-16],[9,5,16],(n,3));tr=g.uniform(.05,.14,n)
    def kare(u,t):
        a=.9*math.sin(t*2.2);I.kur(a,-a);I.b.rotation_euler=(0,.10*math.sin(u*2),lerp(-.75,.55,u));TZ.kare(tp+np.sin(t*.7+tp[:,::-1])*.5,tr)
        k=ss(.42,.72,u);kamera(lerp(47,19.5,k),lerp(-.10,.10,u),lerp(-.06,.10,u),(lerp(0,1.6,k),0,lerp(1.,lerp(-6.5,-4.,ss(.7,1,u)),k)));bpy.context.view_layer.update();anc('cen',I.T[1].matrix_world@Vector(I.uc[4]))
    return kare
def v3():
    """testereler sırayla kayar, iğne derine iner"""
    lens(34);fon();isik(1.9,1.02);b=Blok(kil=False);b.kur(lambda v:v);I=Igne(13.,.85);n=6
    def adim(u):
        """derinlik: sırayla biri iner, öteki tutunur"""
        x=np.clip((u-.04)/.90,0,1)*n;i=min(int(x),n-1);w=ss(.05,.85,x-i);a,c=(i//2+w,i//2) if i%2==0 else (i//2+1,i//2+w);return a/(n/2),c/(n/2)
    def kare(u,t):
        a,c=adim(u);D0,D1=1.1,6.1;za=-(D0+(D1-D0)*a);zc=-(D0+(D1-D0)*c);or_=(za+zc)/2;I.b.location=(0,-.95,or_+13.);I.kur(za-or_,zc-or_)
        def yr(v):w=v.copy();q=np.exp(-np.abs(v[:,0])/2.4)*(1-ss_(v[:,1],1.5,4));dz=np.clip((v[:,2]-or_+.6)/2.,0,1);w[:,0]+=np.sign(v[:,0])*.62*q*dz;w[:,2]-=.38*np.exp(-(v[:,0]/2.2)**2)*np.exp(np.minimum(v[:,2],0)/2.)*(1-ss_(v[:,1],2,5));return w
        b.kur(yr);kizar(b,.35*u,3.5);kamera(lerp(35,22,ss(.10,.8,u)),lerp(-.34,.22,u),lerp(.16,.06,u),(0,0,lerp(1.2,-3.0,ss(.05,.8,u))));anc('tes',(.9,-1.4,or_+3.4));anc('uc',(0,-1.4,min(za,zc)+.3))
    return kare
def v4():
    """arı uçarken iğne karnından kopar"""
    lens(34);fon();isik(2.2,1.);b=Blok(kil=False);b.kur(lambda v:v);M=Ari(.18);G=Aygit(4.6,.62);g=np.random.default_rng(6);n=34;an=g.uniform(0,6.28,n);rr=g.uniform(.1,.95,n)**.6;K=26;q=np.linspace(0,1,K);kop=g.uniform(.30,.47,n);ts=ob(mesh('tel',*tupler(np.zeros((n,K,3))+q[None,:,None],.1,8),vet('#ffd0c0',.6,.2,.12,.1,3.,1.),col=np.repeat(np.array([C('#e58c7c')*x for x in g.uniform(.6,1.25,n)]),K*8,0)));DM=Toplu(60,mat('kd','#ffd28a','#ffffff',.8,.1,ic=.2),2);df=g.random(60);dv=g.normal(0,1,(60,3))
    def kare(u,t):
        c=1.6*ss(.05,.30,u)+3.8*ss(.28,.50,u)+20*ss(.46,.86,u)**1.6;tit=.12*math.sin(t*31)*ss(.05,.12,u)*(1-ss(.44,.5,u));M.b.scale=(.86,)*3;M.yer((-.10*c+tit+.55*max(0,c-6),-.45-.12*max(0,c-6),c),0,-.16*ss(.05,.4,u),tit*.5);M.kur(t,1.);cek=ss(.05,.30,u)*(1-ss(.42,.48,u))
        G.kur(t,ss(.50,.62,u),1.);G.b.location=(0,-.45,.05+.55*cek);G.b.scale=(.62,.62,.62*(1+.10*cek));b.kur(cukur(1.35*cek,2.));kizar(b,.35*ss(.2,.8,u),4.)
        bpy.context.view_layer.update();ust=np.array(M.b.matrix_world@Vector((.35,0,1.6)));al=np.array([.4,-.3,3.9]);P=[];R=[]
        for i in range(n):
            a=al+np.array([.95*rr[i]*math.cos(an[i]),.8*rr[i]*math.sin(an[i]),.25*math.sin(i)]);e=ust+np.array([.55*rr[i]*math.cos(an[i]),.5*rr[i]*math.sin(an[i]),0]);s=ss(kop[i],kop[i]+.05,u);L_=np.linalg.norm(e-a);inc=.15/(1+.22*min(L_,7))
            if s<=0:p=a*(1-q)[:,None]+e*q[:,None];r=inc*(1-.45*np.sin(q*math.pi))
            else:d_=(e-a)/L_;b_=a+d_*lerp(min(L_,6)*.42,.9,s)+np.array([.25*math.sin(i*2.),.2*math.cos(i*3.),0.])*s*2;p=a*(1-q)[:,None]+b_[None]*q[:,None]+np.outer(np.sin(q*5+i)*s*.18*q,[1,.6,0]);r=inc*(1-q)**.7+.006
            P.append(p);R.append(r)
        upd(ts,tupler(np.array(P)+np.arange(K)[None,:,None]*1e-5,np.array(R),8)[0])
        w=np.clip((u-.44)/.40,0,1);DM.kare(np.array([.3,-.4,5.2])+dv*np.array([2.6,2.,1.6])*w*2.2+np.array([0,0,3.*w-9*w*w]),.10*(.4+df)*(w>0)*(1-w)+1e-4)
        k=ss(.44,.72,u);kamera(lerp(26,20.5,k),lerp(-.30,.20,u),lerp(.08,.06,u),(lerp(.8,.2,k),0,lerp(3.6,2.1,k)));anc('kes',(.6,-1.2,3.7))
    return kare
def v5():
    """kopan düzenek yakından: düğüm ateşler, kaslar kasılır, kese boşalır"""
    lens(34);fon();isik(1.8,1.05);b=Blok(kil=False);b.kur(lambda v:v);G=Aygit(6.2,1.05);D=Damla((0,-.95,1.6),(0,-1.05,-5.3),(5.2,1.9),420,(.08,.20),6,-1.5);AK=Toplu(26,mat('ak',ZEH,'#fbffe0',.8,.12,ic=.55),2);f=np.arange(26)/26
    def kare(u,t):
        at=ss(.02,.12,u);G.kur(t,at,1-.75*ss(.12,1.,u),1.35);q=(f+t*.55)%1;z=4.6-10*q;AK.kare(np.c_[.35*np.clip(z-2.4,0,2)/2.2+.05*np.sin(q*40),-.98-.10*np.abs(np.sin(q*30)),z],.13*np.sin(q*math.pi)**.4*at+1e-4);D.kare(t,ss(.08,1.05,u));b.kur(kab(.7*ss(.4,1,u),7.));kizar(b,.7*ss(.2,.9,u));G.b.location=(0,-.75,.1+.65*ss(.4,1,u))
        k=ss(.40,.72,u);kamera(lerp(20,33,k),lerp(-.36,.22,u),lerp(.10,.03,u),(0,0,lerp(3.4,-.6,k)));p=G.dc*1.05;anc('sd',(p[0]-.2,-2.2,p[2]+.1))
    return kare
def v6():
    """alarm kokusu yayılır, öbür arılar gelir"""
    lens(34);fon(renk='#5a2a10');isik(2.6,1.);b=Blok(kil=True);b.kur(lambda v:v);G=Aygit(4.6,.62);G.b.location=(0,1.2,.05);n=520;g=np.random.default_rng(7);T_=Toplu(n,parla_mat('#ffc24a',1.5),2);f=g.random(n);a=g.uniform(0,6.28,n);e=g.uniform(.05,1.25,n);dr=np.c_[np.cos(a)*np.cos(e),np.sin(a)*np.cos(e)*.8,np.sin(e)];r=g.uniform(.10,.30,n);HL=[ob(mesh('dalga',*kure(1,4),mat('dl','#ffb83a','#ffe9a8',.55,.3,ic=.03,camsi=True,alfa=.0))) for _ in range(3)]
    for h in HL:h.visible_shadow=False;h.data.materials[0].node_tree.nodes['CAM'].inputs[4].default_value=.10
    A_=[(Ari(y,1.,1500),np.array(p0,float),np.array(p1,float),h,y) for y,p0,p1,h in((math.pi+.35,(38,4,20),(17,2.5,8.5),.36),(.25,(-46,10,25),(-19,8.5,11.),.46),(math.pi+.9,(26,34,32),(14.5,17,16.5),.54))]
    def kare(u,t):
        G.kur(t,1.,.7);q=(f+t*.30)%1;ac=ss(.02,.14,u);R=lerp(7,19,ss(0,.6,u));P=np.array([0,1.2,1.4])+dr*(.6+R*q**.75)[:,None]+.5*np.sin(t*1.5+f[:,None]*[40,23,31])*q[:,None];T_.kare(P,r*np.sin(np.clip(q,0,1)*math.pi)**.6*ac+1e-4)
        for i,h in enumerate(HL):w=(t*.33+i/3)%1;h.location=(0,1.2,1.);h.scale=(max(.01,R*1.05*w),)*3;h.hide_render=bool(w>.93 or u<.06);h.data.materials[0].node_tree.nodes['GEN'].inputs[1].default_value=1-w
        for i,(m,p0,p1,h,y) in enumerate(A_):k=1-(1-ss(h-.12,h+.38,u))**1.5;p=p0*(1-k)+p1*k+np.array([.7*math.sin(t*2.1+i*2),.5*math.cos(t*1.7+i),.8*math.sin(t*2.7+i)]);m.b.scale=(.62,)*3;m.yer(p,.12*math.sin(t*1.3+i),.18,.08*math.sin(t*2+i));m.kur(t+i*.13,1.)
        kamera(lerp(34,60,ss(.05,.6,u)),lerp(-.20,.16,u),lerp(.14,.20,u),(0,3,lerp(2.6,5.6,ss(.1,.6,u))));anc('koku',(3.5,0,lerp(4.5,7.5,u)))
    return kare
def helis(n=60,L=5.4,r=.55,tur=5.6,kal=.30):q=np.linspace(0,1,n);a=q*tur*2*math.pi;return boru([np.c_[r*np.cos(a),r*np.sin(a),L*(q-.5)]],kal*np.interp(q,[0,.05,.95,1],[.4,1,1,.4])[None],10)
def v8():
    """melittin sarmalları zara girer, halka olup gözenek açar"""
    lens(34);fon(renk='#26124a');isik(1.7,1.1);g=np.random.default_rng(4);ara=1.02;I=[(i+.5*(j%2),j*.87) for i in range(-24,25) for j in range(-12,27)];X=np.array(I)*ara+g.normal(0,.10,(len(I),2));m=len(X);hz=g.normal(0,.10,(m,2));U=Toplu(m,mat('bas','#ff8f6a','#ffe6d0',.7,.24,ic=.14),2,True);A_=Toplu(m,mat('bas2','#ff6f86','#ffe0e0',.7,.24,ic=.12),2,True);tm=vet('#fff0c0',.5,.35,.12,.0,1.,.4);k_=6
    v,f=tupler(np.zeros((m*4,k_,3))+np.linspace(0,1,k_)[None,:,None],.12,5);tl=ob(mesh('kuy',v,f,tm,col=np.tile(C('#ffdf8a'),(len(v),1))));tl.visible_shadow=False;fz=g.uniform(0,6.28,(m*4,2));hv,hf=helis();HM=et('mel',ZEH,'#8fd02a','#fbffd8',.9,.2,ic=.30,lek=.9,tb=.1);NH=9;HS=[(ob(mesh('mel',hv,hf,HM)),i*2*math.pi/NH,g.uniform([-9,-9,9],[9,2,20]),g.uniform(0,6.28,3),g.uniform(0,.22)) for i in range(NH)];EK=[(ob(mesh('mel',hv,hf,HM)),g.uniform([-13,-6,6],[13,10,17]),g.uniform(0,6.28,3)) for _ in range(12)]
    N_=300;IY=Toplu(N_,mat('iyon','#58c8ff','#ffffff',.8,.2,ic=.5),2);iF=g.random(N_);ia=g.uniform(0,6.28,N_);ir=g.random(N_)**.5;ib=g.uniform([-11,-6,-15],[11,9,-5],(N_,3));is_=g.uniform(.20,.42,N_);PR=[(ob(protein('ip',c_,1.0,i+1,.14)),g.uniform([-10,-3,-13],[10,8,-6]),g.uniform(0,6.28,3)) for i,c_ in enumerate(['#b06af0','#f06aa8','#6a8af0','#b06af0','#f06aa8'])]
    def kare(u,t):
        gz=3.3*ss(.40,.66,u);r=np.hypot(X[:,0],X[:,1])+1e-6;r2=np.sqrt(r*r+gz*gz);Y=X*(r2/r)[:,None];dal=.40*np.sin(X[:,0]*.35+t*1.3)+.35*np.sin(X[:,1]*.4-t*1.1);kv=np.exp(-np.maximum(r2-gz,0)/1.0)*(gz/3.3);zu=2.45*(1-.52*kv)+dal+hz[:,0];za=-2.45*(1-.52*kv)+dal+hz[:,1];U.kare(np.c_[Y,zu],.54);A_.kare(np.c_[Y,za],.54);P=[];q=np.linspace(0,1,k_)
        for s,z in((1,zu),(-1,za)):
            for c_ in(0,1):
                i=(0 if s>0 else 2)+c_;F_=fz[i*m:(i+1)*m];L_=2.05*(1-.45*kv);p=np.zeros((m,k_,3));p[:,:,0]=Y[:,:1]+(.22 if c_ else -.22)+.20*np.sin(F_[:,:1]+q*5+t*2)*q;p[:,:,1]=Y[:,1:]+.20*np.sin(F_[:,1:]+q*4+t*1.7)*q;p[:,:,2]=z[:,None]-s*(.35+L_[:,None]*q);P.append(p)
        upd(tl,tupler(np.concatenate(P),.12,5)[0])
        for i,(o,a,b0,ro,f_) in enumerate(HS):
            k=ss(.05+f_*.5,.30+f_,u);k2=ss(.30,.55,u);R=max(gz-.35,1.2+.6*(1-k2));h=np.array([R*math.cos(a),R*math.sin(a),lerp(3.6,.2,k2)+.3*math.sin(t+a)]);o.location=Vector(b0*(1-k)+h*k+np.array([.5*math.sin(t*1.4+i),0,.5*math.cos(t*1.2+i)])*(1-k));yt=np.array([-math.sin(a),math.cos(a),0.]);dd=yt*(1-k2)+np.array([.10*math.cos(a),.1*math.sin(a),1])*k2;dd=dd*k+np.array([math.sin(ro[0]+t*.6),math.cos(ro[1]+t*.4),math.sin(ro[2])])*(1-k);o.rotation_euler=yon(dd/np.linalg.norm(dd))
        for o,p,ro in EK:o.location=Vector(p+.6*np.sin(t*.8+ro));o.rotation_euler=ro+t*.4
        ak=ss(.56,.70,u);q=(iF+t*.42)%1;gi=iF<.75;R_=max(gz-1.35,.1)*ir;yp=np.c_[R_*np.cos(ia),R_*np.sin(ia),0*ia];w1=np.clip(q/.45,0,1)[:,None];w2=np.clip((q-.45)/.55,0,1)[:,None];alt=yp+[0,0,-3];ust=yp+[0,0,3.];P1=ib*(1-w1)+alt*w1;P2=alt*(1-np.minimum(1,w2*3))+ust*np.minimum(1,w2*3);sac=np.c_[np.cos(ia),np.sin(ia)*.8,1.+0*ia]*(np.clip(w2-.33,0,1)*[13,11,11]);PP=np.where(w2>0,P2+sac,P1);dur=ib+.4*np.sin(t+ia[:,None]*[1,2,3]);ak_=np.clip((ak*1.3-iF*.4)*3,0,1)[:,None]*gi[:,None];IY.kare(dur*(1-ak_)+PP*ak_,is_*np.where(ak_[:,0]>.5,np.minimum(1,(1-q)*5),1)+1e-4)
        for o,p,ro in PR:o.location=Vector(p+.5*np.sin(t*.7+ro)-np.array([0,0,1.5])*ak);o.rotation_euler=ro+t*.3
        k=ss(.40,.70,u);kamera(lerp(36,32,k),lerp(-.40,.12,u),lerp(.20,.52,k),(0,0,lerp(1.6,.4,k)));anc('mel',HS[2][0].location);anc('goz',(1.2,-gz*.6,1.))
    return kare
def v9():
    """melittin sinir ucuna gelir, sıcak kanalı açılır, sinyal koşar"""
    lens(34);fon(renk='#4a1430');isik(1.7,1.08);dip(170,9.);g=np.random.default_rng(5);UC=[(-7.0,-.6,8.4),(-2.2,-1.4,11.0),(3.2,-1.2,9.4),(7.6,-.4,6.2),(-6.8,-1.,1.2)];KK=[(0,0,-26),(.6,0,-18),(-.3,-.3,-11),(0,-.4,-5.5)];sm=et('sinir','#ffd24a','#f0a028','#fff6c8',.7,.25,ic=.20,lek=.5,tb=.15);YL=[];P=[];R=[]
    for u_ in UC:
        d=np.array([u_[0]*.28,-.7,.3]);y=_yolk(KK+([tuple(d)] if u_[2]>4 else [])+[tuple(d*.45+np.array(u_)*.55+np.array([0,-.4,.6])),u_],110);YL.append(y);q=np.linspace(0,1,110);P.append(y);R.append(np.interp(q,[0,.45,.62,.9,1],[1.25,1.1,.70,.52,.60])*(1+.10*np.sin(q*70)))
    v,f=boru(np.array(P),np.array(R),16);ob(mesh('sin',v,f,sm));kv,kf=kure(1,5);bm=et('uc','#ffdc62','#f4b034','#fffad8',.8,.22,ic=.24,lek=.6,tb=.2)
    # kanal: dört yaprak
    km=mat('kanal','#ff5a4a','#ffe0d0',.85,.2,ic=.24,tane=.15,tolc=3.);yv=_yolk([(.34,0,-.75),(.44,0,-.1),(.62,0,.45),(.82,0,.72)],16);YM=mesh('yap',*boru([yv],np.interp(np.linspace(0,1,16),[0,.3,.8,1],[.16,.30,.34,.16])[None],12),km);KN=[]
    for i,u_ in enumerate(UC):
        r=1.75 if i<4 else 1.35;ob(mesh('ucb',kv*(1+gur(kv+i*3,1.6,.10))[:,None]*r,kf,bm),u_)
        for j in range(5):
            a=j*1.257+i;d=np.array([math.cos(a)*.9,-.62-.25*(j%2),math.sin(a)*.9]);d/=np.linalg.norm(d);e=bos('kn');e.location=Vector(np.array(u_)+d*(r+.10));e.rotation_euler=yon(d);Y_=[]
            for k in range(4):h=bos('kl',e);h.rotation_euler=(0,0,k*math.pi/2+.4);y=ob(YM);y.parent=h;y.scale=(1.15,)*3;Y_.append(y)
            KN.append((np.array(u_)+d*(r+.10),d,Y_,i,g.random()))
    hv,hf=helis(50,2.4,.26,4.6,.14);hm=mesh('mel',hv,hf,et('mel',ZEH,'#8fd02a','#fbffd8',.9,.2,ic=.32,lek=1.5,tb=.1));MS=[]
    for p,d,_,i,f_ in KN:
        for j in range(2):w=np.cross(d,[.2,.3,1]);w/=np.linalg.norm(w);MS.append((ob(hm),p+d*.75+w*(1.05 if j else -1.05),f_,g.uniform(0,6.28,3),p+np.array([g.normal(0,7),g.uniform(-9,-4),g.uniform(6,15)])))
    EK=[(ob(hm),g.uniform([-11,-6,-9],[11,-1,18]),g.uniform(0,6.28,3)) for _ in range(26)];n=len(KN)*9;IY=Toplu(n,parla_mat('#ff9a3c',2.4),2);ik=np.repeat(np.arange(len(KN)),9);iF=g.random(n);io=g.normal(0,1,(n,3));pm=mesh('sp',*kure(1.,3),parla_mat('#ffe98a',2.));PU=[(ob(pm),i%5,i/20) for i in range(20)];HL=[ob(mesh('hl',*kure(1.,3),parla_mat('#ff7a3a',.9)),u_) for u_ in UC];kp=np.array([k[0] for k in KN]);kd=np.array([k[1] for k in KN])
    def kare(u,t):
        ac=ss(.40,.54,u)
        for o,h,f_,ro,b in MS:k=ss(.02+.20*f_,.22+.20*f_,u);o.location=Vector(b*(1-k)+h*k+.3*np.sin(t*1.6+ro)*(1-k));o.rotation_euler=ro+t*1.1*(1-k)
        for o,p,ro in EK:o.location=Vector(p+.6*np.sin(t*.9+ro));o.rotation_euler=ro+t*.5
        for p,d,Y_,i,f_ in KN:
            k=ss(.36+.10*f_,.48+.10*f_,u)
            for y in Y_:y.location=(.02+.42*k,0,.0);y.rotation_euler=(0,.30*k,0)
        q=(iF+t*.6)%1;P=kp[ik]+kd[ik]*(3.4*(1-q)-1.2)[:,None]+io*(.95*np.clip(1-q*1.5,0,1)+.06)[:,None];IY.kare(P,.34*np.sin(q*math.pi)*ac+1e-4)
        ak=ss(.50,.60,u)
        for o,i,f_ in PU:q=(f_+t*.30)%1;q2=1-q;o.location=Vector(yol(YL[i],q2)+[0,-.6,0]);o.scale=((1.05+.35*(q2<.5))*min(1,q*10)*min(1,(1-q)*8)*ak+1e-3,)*3
        for i,h in enumerate(HL):h.scale=(3.0*ss(.40,.62,u)*(.8+.22*math.sin(t*7+i))+1e-3,)*3
        k=ss(.02,.30,u);k2=ss(.58,.90,u);kamera(lerp(lerp(34,23,k),43,k2),lerp(-.28,.22,u),lerp(.12,.04,u),(0,0,lerp(lerp(7.4,8.6,k),0,k2)));anc('kan',KN[7][0]+KN[7][1]*.6)
    return kare
def v11():
    """acı beyne; böbreküstünden adrenalin; kalp ve nefes hızlanır"""
    h=HIS;return govde_sahne([(0,'kol'),(.05,'kol'),(.22,'beyin'),(.36,'beyin'),(.52,'karin'),(.62,'karin'),(.80,'gogus'),(1,(70,-.10,.05,(0,0,51)))],yara='kol',yarak=[(0,1),(1,1)],sinyal=[('kol',.0,.20),('beyin>adrenal',.34,.50)],akis=[('adrenal','kalp',h,.52,.72,90),('adrenal','akciger',h,.62,.82,60),('adrenal','akciger2',h,.62,.82,60)],parla={'beyin':[(.14,0),(.24,1.),(.6,.4)],'adrenal':[(.44,0),(.54,1.3)],'kalp':[(.66,0),(.80,.8)],'akciger':[(.70,0),(.86,.45)]},nabiz=(1.15,2.3,.62,.80),nefes=(.25,.7,.62,.85),gizle=('mide','bagirsak','karaciger','safra'))
def v12():
    """alerji: histamin bütün vücuda, hava yolu daralır, tansiyon düşer"""
    h=HIS;return govde_sahne([(0,'govde'),(.24,'govde'),(.46,'gogus'),(.62,'gogus'),(.80,'kalp'),(1,(56,.02,.04,(1,-1,49)))],yara='kol2',damar={'ten_damar':[(0,1.),(.24,2.1)],'atar':[(0,1.),(.60,1.),(.85,1.45)]},ten=[(0,1.,'#ffb59a'),(.24,1.8,'#ff5038'),(1,1.4,'#ff6048')],akis=[('kol2','kalp',h,.0,.12,80),('kalp','beyin',h,.08,.26,60),('kalp','bacak',h,.08,.26,60),('kalp','bacak2',h,.08,.26,60),('kalp','kol',h,.08,.26,60),('kalp','akciger',h,.28,.46,70),('kalp','akciger2',h,.28,.46,70)],parla={'akciger':[(.34,0),(.48,.7),(.70,-.6)],'kalp':[(.62,0),(.78,.6),(.95,.15)]},nabiz=(1.2,2.7,.2,.6),nefes=(.3,1.0,.3,.55))
def v13():
    """çok sayıda iğne: alyuvar ve kas kalıntıları böbreğe yığılır"""
    kr,ks='#e0202c','#b8542a';yr=[(17.5,-3.2,40),(-18.5,-3,43),(23,-3.8,30),(-24,-3.6,30),(5,-9.4,55),(-6,-9.2,33),(8.5,-7,-4),(-8.5,-7,-10),(9.,-6,-30),(-15.5,-4,55),(12.,-6.5,62),(-3,-9.6,60)]
    def ek(G):
        Y=[Yara(p,'#e8ff5a',1.15) for p in yr]
        def f(u,t,_):
            for i,y in enumerate(Y):y.kare(t+i*.37,ss(.01+.02*i,.05+.02*i,u)*(1-.6*ss(.4,.6,u)))
        return f
    return govde_sahne([(0,'govde'),(.30,(150,-.10,.04,(0,0,40))),(.58,'bobrek'),(1,(52,math.pi+.30-2*math.pi,.05,(0,3,33)))],akis=[('kol','bobrek',kr,.14,.42,130),('kol2','bobrek2',kr,.14,.42,130),('bacak','bobrek',ks,.20,.48,120),('bacak2','bobrek2',ks,.20,.48,120)],parla={'bobrek':[(.40,0),(.60,1.1),(.78,.6),(.96,-.75)]},ek=ek,nabiz=(1.3,))
def v7():
    """tırnak iğneyi yana sıyırır"""
    lens(34);fon(renk='#4a1424');isik(2.3,1.);b=Blok(kil=False);b.kur(lambda v:v);G=Aygit(4.6,.62);D=Damla((0,-.5,-.2),(0,-.85,-2.9),(4.4,1.9))
    # parmak: yerelde ucu (0,0,0), gövde -x ve yukarı
    h=.22;gx,gy,gz=[np.arange(a,b_,h,dtype=np.float32) for a,b_ in((-24,3.6),(-3.6,3.6),(-3.4,12))];Q=np.stack(np.meshgrid(gx,gy,gz,indexing='ij'),-1);F=_kap(Q,(0,0,0),(-7,0,2.2),2.05,2.5);F=_sm(F,_kap(Q,(-7,0,2.2),(-22,0,8.),2.5,3.0),1.4);F=_sm(F,_el(Q,(-.4,0,-.9),(2.0,1.9,1.5)),.8);v,f,_a,_b=_mc(np.pad(F,1,constant_values=9.),0,spacing=(h,)*3);v=v-h+np.array([gx[0],gy[0],gz[0]]);e=bos('parmak');ten=et('ten','#d99a7c','#c67f62','#ffd8c0',.35,.42,ic=.06,lek=.5,tb=.3,to=3.,coat=.3);x=ob(mesh('prm',v,f[:,::-1].copy(),ten));x.parent=e
    na,nb=26,18;NV=[]
    for i in range(na):
        w=i/(na-1);X_=-3.4+6.4*w
        for j in range(nb):a=(j/(nb-1)-.5)*1.75*(1-.12*(1-w));r=2.16+.05*w;NV.append((X_-.9*(a/.9)**2*(w>.6)*w,r*math.sin(a),r*math.cos(a)-.285*max(0,X_)**1.25+.10*max(0,-X_)+.02))
    NV=np.array(NV);F_=izgara(na,nb);nl=ob(mesh('tir',np.r_[NV,NV-[0,0,.13]],np.r_[F_,F_[:,::-1]+len(NV)],et('tir','#ffd9cc','#ffc4b4','#ffffff',.7,.14,ic=.10,lek=.3,tb=.05,to=1.,coat=1.)));nl.parent=e;e.rotation_euler=(0,.42,0)
    def kare(u,t):
        g_=ss(.06,.27,u);s=ss(.27,.42,u);X0=lerp(-19,-3.3,g_)+15*s**1.3;e.location=(X0+10*ss(.42,.62,u),-.2,lerp(8,2.35,g_)+7*ss(.40,.60,u)+.6);it=max(0,X0+3.3);cik=ss(.275,.33,u);H=.9-.55*ss(.5,1,u)
        G.kur(t,1-cik,.7);G.b.rotation_euler=(0,min(1.45,.25*it)+2.*ss(.33,.6,u),0);G.b.location=(it*1.05+6*ss(.40,.62,u),-.45,.05+2.6*cik+7*ss(.36,.62,u)+H*.95*(1-cik));b.kur(kab(H));kizar(b,.65-.35*ss(.5,1,u));D.kare(t,.52+.04*u)
        k=ss(.46,.74,u);kamera(lerp(31,40,k),lerp(-.30,.16,u),lerp(.15,.12,u),(lerp(-1.,0,k),0,lerp(1.7,-1.6,k)));anc('igne',Vector(G.b.location)+Vector((.4,-1.,3.0*(1-cik)+.4)))
    return kare
exec(RUN)
