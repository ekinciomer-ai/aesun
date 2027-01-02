import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
YAG,KRM,MIK,YSL='#ffc23a','#ff3a2a','#3ad6b0','#5cf2a0'
def duz(L_,u):return float(np.interp(u,[a for a,_ in L_],[b for _,b in L_]))
# ---------- gözenek kesiti: deri yüzü z=9, kesik yüz y=0 kameraya; kanal ekseni x=0; yağ bezi sağda ----------
def rl(z):return np.interp(z,[-10.5,-9.6,-8,-6,-3,0,3,6,7.6,9.2],[.05,1.0,1.15,.85,.8,.95,1.15,1.15,1.35,1.95])
LOB=(((5.0,.2,.5),2.1),((7.7,.3,.3),2.2),((9.4,.3,-2.1),1.9),((7.3,.3,-3.6),2.3),((4.8,.3,-2.9),1.9))
def bez_sdf(P):
    D=np.linalg.norm(P-np.array(LOB[0][0]),axis=-1)-LOB[0][1]
    for c,r in LOB[1:]:D=_sm(D,np.linalg.norm(P-np.array(c),axis=-1)-r,.35)
    return _sm(D,_kap(P,(4.2,0,1.2),(.9,0,3.2),.85,.62),.5)
class Goz:
    """gozenek. kare(t,sis şişme,tum yüzey tümseği,kiz kızarıklık,yirt duvar yırtığı,ac ağız açıklığı,cuk çukur iz,sik sıkma)"""
    def __init__(o,kil=True,kapak=False,bez=True,tohum=1,en=17,alt=-22,hucre=True):
        o.K=bos();g=np.random.default_rng(tohum);o.t=0;o.par=dict(sis=0.,tum=0.,ac=0.,cuk=0.,sik=0.);KT=.62;o.L=[]
        def sdf(P):
            x,y,z=P[...,0],P[...,1],P[...,2];r=np.hypot(x,y);top=z-9-.10*np.sin(x*1.9+y)*np.sin(y*2.1)-.16*np.exp(-((np.hypot(x,y)-3.2)/.8)**2);d=np.maximum(np.maximum(top,alt-z),np.maximum(-y,np.maximum(y-7,np.abs(x)-en)));d=np.maximum(d,-(r-rl(z)-KT))
            return np.maximum(d,-bez_sdf(P)) if bez else d
        v,f=_ag(sdf,((-en-.5,en+.5),(-.5,7.5),(alt-.5,9.7)),.19);z=v[:,2];n1=gur(v*.35,1.3,1.);n2=gur(v*1.1+9,1.7,1.);nx=z-1.0*np.sin(v[:,0]*1.25+.7*np.sin(v[:,0]*.5))*.45
        def k(a,b):return ss_(nx,a,b)[:,None]
        c=C('#d8788a')*(1+.16*n1+.10*n2)[:,None];lif=.5+.5*np.sin(z*3.2+2.2*np.sin(v[:,0]*.55)+3*n1);c=c*(1-.22*lif**3)[:,None]+C('#ffd0c4')*(.14*lif**3)[:,None];yv=ss_(-z,9.5,11.5+0*z)[:,None];c=c*(1-yv)+C('#f6c65a')*(1+.15*n2)[:,None]*yv;c=c*(1-k(6.7,7.0))+C('#e8909a')*k(6.7,7.0)*(1+.1*n2)[:,None];c=c*(1-k(8.2,8.45))+C('#f6cfae')*k(8.2,8.45);c=np.clip(c,0,1)
        o.c0=c;o.dv=v;o.dr=np.maximum(np.hypot(v[:,0],v[:,1])-rl(z)-KT,0);o.d=ob(mesh('deri',v,f,vet('#ffe4dc',.35,.36,.07,.16,1.6,.5),col=c));o.L.append((o.d,v))
        if z.min()<-12 or True:
            qy=np.array(sec(150,((-en,en),(-.15,.2),(alt+1,-12)),1.75,kabul=lambda p:True));a,b=toplar(qy,g.uniform(.85,1.1,len(qy)),3,.05);o.yg=ob(mesh('yagd',a,b,et('yagd','#ffd66a','#e8a83a','#fff4c0',.6,.25,ic=.07,lek=.8,tb=.12)));o.L.append((o.yg,a))
        # kanal duvarı: yarım boru, yırtılabilir
        nz,nf=150,34;zz=np.linspace(-9.9,9.02,nz);ph=np.linspace(0,math.pi,nf);R0,R1=rl(zz),rl(zz)+KT;pr=np.concatenate([np.c_[R0,zz],np.c_[R1,zz][::-1]]);m=len(pr);V=np.stack([np.stack([pr[:,0]*math.cos(a),pr[:,0]*math.sin(a),pr[:,1]],1) for a in ph]);F=[(i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m) for i in range(nf-1) for j in range(m)];kap=[(i*m+j,i*m+j+1,i*m+m-2-j,i*m+m-1-j) for i in(0,nf-1) for j in range(nz-1)];V=V.reshape(-1,3);o.dp=np.repeat(ph,m);h=np.abs((V[:,2]*2.1)%1-.5)*2;ic_=np.tile(np.r_[np.ones(nz),np.zeros(nz)],nf);cw=(C('#f0a0a4')*(1-.16*h[:,None]))*(1-ic_[:,None])+(C('#ffcdb4')*(1-.10*h[:,None]))*ic_[:,None];o.w0=V;o.wc=cw;o.w=ob(mesh('dvr',V,np.array(F+kap),vet('#fff0e8',.4,.28,.10,.10,2.4,.8),col=cw))
        if bez:
            v,f=_ag(lambda P:np.maximum(np.maximum(bez_sdf(P),-bez_sdf(P)-.28),np.maximum(-P[...,1],-(np.hypot(P[...,0],P[...,1])-rl(P[...,2])))),((.4,12),(-.3,3.2),(-6.6,4.8)),.14);bz=ob(mesh('bzk',v,f,et('bzk','#f0a070','#d87848','#ffe6c8',.5,.28,ic=.10,lek=.8,tb=.15)));o.L.append((bz,v))
            if hucre:
                q=np.array(sec(420,((2.6,11.5),(-.15,1.3),(-6.2,3.)),.66,kabul=lambda p:bez_sdf(np.array(p,float))<-.42));o.hd=np.clip((-bez_sdf(q)-.4)/1.5,0,1);o.hc=q;o.hb,fb=kure(1,2);o.hb=o.hb*(1+gur(o.hb,1.5,.05))[:,None];o.hr=g.uniform(.9,1.1,len(q));cc=C('#f08a6a')*(1-o.hd[:,None])+C('#ffe48a')*o.hd[:,None];o.hcx=cc;o.ho=ob(mesh('hcr',np.zeros((len(q)*len(o.hb),3)),(fb[None]+np.arange(len(q))[:,None,None]*len(o.hb)).reshape(-1,3),vet('#fffbe0',.6,.16,.16,.06,4.,1.),col=np.repeat(cc,len(o.hb),0)));o.hucre(0,0)
        if kil:o.s=tek(_yolk([(0,0,-9.3),(0,0,0),(0,0,7),(.25,-.2,11),(1.2,-.8,15),(3.4,-2,20)],90),np.r_[np.full(70,.34),np.linspace(.34,.10,20)],'kil',vet('#c89060',.5,.25,.10,.05,2.,.8),12,np.tile(C('#4a2414'),(90*12,1)));so=ob(mesh('sgn',*toplar([(0,.1,-9.2)],[.85],4,.06),et('sgn','#8a4a34','#5c2a1c','#ffd0b0',.5,.3,ic=.08)))
        if kapak:v,f=_ag(lambda P:np.maximum(np.maximum(_el(P,(0,0,8.9),(2.7,2.7,1.5)),-_el(P,(0,0,8.55),(2.2,2.2,1.25))),np.maximum(-P[...,1],8.5-P[...,2])),((-3,3),(-.3,3),(8,10.8)),.11);o.kp=ob(mesh('kpk',v,f,et('kpk','#f8d8be','#eab898','#fff4e6',.5,.3,ic=.10,lek=.5,tb=.1)));o.L.append((o.kp,v))
        for i,(P,r) in enumerate(() if en<10 else (([(-17,-.05,-7),(-12,-.1,-6),(-8,-.1,-3.5),(-5.4,-.1,-.5),(-4.2,-.1,3.5),(-5.2,-.1,6.),(-8,-.1,5.6),(-12,-.1,6),(-17,-.1,5.4)],.42),([(17,-.1,-8.5),(13.5,-.1,-7.6),(11.9,-.1,-3),(11.6,-.1,2),(9,-.1,5),(6,-.1,5.8),(4.,-.1,5.4),(3.,-.1,3.9+1.9)],.34))):
            p=_yolk(P,120);a=boru([p],np.full((1,120),r),12);q=ob(mesh('dmr',*a,et('dmr%d'%i,'#e0283a','#a81428','#ff9a90',.5,.22,ic=.14,lek=.8,tb=.08)));o.L.append((q,a[0]))
            if i==0:o.dy=p
        o.kare()
    def don_(o,P,**k):
        """dinlenme konumunu bozulmuş konuma taşır (içindekiler de bununla gider)"""
        a={**o.par,**k};P=np.array(P,float);x,y,z=P[...,0],P[...,1],P[...,2];r=np.hypot(x,y)+1e-6;L_=rl(z);dr=(a['sis']*2.7*np.exp(-((z-3.6)/3.3)**2)+a['ac']*.9*np.exp(-((z-9)/1.9)**2))*np.exp(-np.maximum(r-L_-.6,0)/4.2)*np.minimum(r/L_,1);s=1+dr/r;Q=np.stack([x*s,y*s,z],-1);R=np.hypot(Q[...,0],Q[...,1]);e=np.exp(np.minimum(z-9,0)/4.5);Q[...,2]+=a['tum']*2.1*np.exp(-(R/4.6)**2)*e-a['cuk']*3.4*np.exp(-(R/(2.3+.4*np.sin(x*1.7)))**2)*np.exp(np.minimum(z-9,0)/4.)-a['sik']*1.9*np.exp(-((np.abs(x)-6.2)/2.4)**2)*e+a['sik']*.8*np.exp(-(R/3)**2)*e;Q[...,0]-=a['sik']*1.5*np.sign(x)*np.clip(np.abs(x)/3.,0,1)*np.exp(-((z-7)/4)**2)*np.exp(-np.maximum(np.abs(x)-6,0)/4);return Q
    def kare(o,t=0.,kiz=0.,yirt=0.,iyi=0.,**k):
        o.par.update(k)
        for b,v in o.L:upd(b,o.don_(v))
        dz=o.w0[:,2]-2.6;g=np.exp(-((o.dp-math.pi)/.8)**2);W=o.don_(o.w0);a=yirt*g*np.exp(-np.abs(dz)/1.1);W[:,2]+=np.sign(dz)*a*1.5;W[:,0]-=a*1.7;upd(o.w,W);renk_yaz(o.w,np.clip(o.wc*(1-.35*kiz)+C('#ff5a4a')*.42*kiz,0,1))
        m=np.clip(kiz*np.exp(-(o.dr/(3.2+2.6*kiz))**2)*np.exp(-((o.dv[:,2]-3.5)/9)**2),0,1)[:,None]*(.9+.1*math.sin(t*5));renk_yaz(o.d,np.clip(o.c0*(1-.62*m)+C('#f0301e')*.66*m,0,1))
    def hucre(o,t,dol,pat=None):
        """dol: dolgunluk 0..1; pat: patlama evresi fn(hd)->0..1"""
        r=(.26+.34*o.hd*(.35+.65*dol))*o.hr*(1+.05*np.sin(t*3+o.hc[:,0]*3));
        if pat is not None:p=pat(o.hd);r=r*np.where(p<.5,1+.5*p,np.maximum(1.25-(p-.5)*2.5,.02))
        upd(o.ho,o.don_(o.hc[:,None]+o.hb[None]*r[:,None,None]).reshape(-1,3))
class IzDeri:
    """iyileşmiş çukur iz: kanalsız deri kesiti, altında düzensiz soluk kolajen demetleri"""
    def __init__(o,en=17,alt=-22,tohum=3):
        g=np.random.default_rng(tohum)
        def ust(x,y):r=np.hypot(x*(1+.12*np.sin(y*1.3)),y);return 9+.10*np.sin(x*1.9+y)*np.sin(y*2.1)+.30*np.exp(-((r-3.3)/.9)**2)-3.9*(1-ss_(r,.9,3.1))
        def sdf(P):x,y,z=P[...,0],P[...,1],P[...,2];return np.maximum(np.maximum((z-ust(x,y))*.75,alt-z),np.maximum(-y,np.maximum(y-7,np.abs(x)-en)))
        v,f=_ag(sdf,((-en-.5,en+.5),(-.5,7.5),(alt-.5,9.9)),.19);n1=gur(v*.35,1.3,1.);n2=gur(v*1.1+9,1.7,1.);h=np.maximum(ust(v[:,0],v[:,1])-v[:,2],0);h=h+.35*np.sin(v[:,0]*1.25)*(1-np.exp(-(v[:,0]/4)**2));z=v[:,2];lif=.5+.5*np.sin(z*3.2+2.2*np.sin(v[:,0]*.55)+3*n1);c=C('#d8788a')*(1+.16*n1+.10*n2)[:,None]*(1-.22*lif**3)[:,None];yv=ss_(-z,9.5,11.5+0*z)[:,None];c=c*(1-yv)+C('#f6c65a')*(1+.15*n2)[:,None]*yv;k=1-ss_(h,1.9,2.2)[:,None];c=c*(1-k)+C('#e8909a')*k;k=1-ss_(h,.6,.85)[:,None];c=c*(1-k)+C('#f6cfae')*k;iz=np.exp(-(v[:,0]/3.4)**2-((z-1.5)/5.)**2)[:,None]*ss_(h,2.,2.6)[:,None];c=c*(1-.75*iz)+C('#f4dcd4')*.75*iz;yz=np.exp(-(np.hypot(v[:,0],v[:,1])/3.)**2)[:,None]*(h<.6)[:,None];c=c*(1-.45*yz)+C('#e88878')*.45*yz;o.L=[ob(mesh('izd',v,f,vet('#ffe4dc',.35,.36,.07,.16,1.6,.5),col=np.clip(c,0,1)))]
        q=np.linspace(0,1,24);n=70;a=g.normal(0,.9,n);p0=np.c_[g.normal(0,1.9,n),g.uniform(-.12,.1,n),g.uniform(-4.5,2.6,n)];L_=g.uniform(1.6,3.6,n);P=np.stack([p0[:,:1]+(q-.5)*L_[:,None]*np.cos(a)[:,None],p0[:,1:2]+0*q,p0[:,2:]+(q-.5)*L_[:,None]*np.sin(a)[:,None]+.25*np.sin(q*7+a[:,None]*9)],-1);v,f=tupler(P,g.uniform(.10,.20,(n,1)),7);o.L.append(ob(mesh('klj',v,f,et('klj','#f8e6dc','#e0b8ac','#ffffff',.5,.3,ic=.10,lek=.8,tb=.1))))
    def gor(o,k):
        for x in o.L:x.hide_render=not k
class Yag:
    """kanalı dolduran yağ sütunu: kare(G,za,zu,k)"""
    def __init__(o,alfa=.55,ic=.28):o.q=np.linspace(0,1,70);v,f=boru(np.zeros((1,70,3))+o.q[None,:,None],.5,20);o.m=mat('ygs',YAG,'#fff6c8',.9,.06,ic=ic,camsi=True,alfa=alfa);o.o=ob(mesh('ygs',v,f,o.m));o.o.visible_shadow=False
    def kare(o,G,za,zu,k=.9,t=0.):z=za+(zu-za)*o.q;u=np.sqrt(np.clip(1-np.abs(2*o.q-1)**14,0,1));R=rl(z)*k*(u+1e-3)*(1+.03*np.sin(z*2.2-t*4));P=np.c_[0*z,0*z,z];upd(o.o,G.don_(boru([P],R[None],20)[0]));o.o.hide_render=bool(zu-za<.15)
def pul(ad,renk,n,ic=.10):
    v,f=kure(1,3);w=v*[1.,.85,.22];w[:,2]+=.20*(v[:,0]**2-.3);w*=(1+gur(v*1.2,1.5,.18))[:,None];return Cok(n,w,f,mat(ad,renk,'#fffdf0',.55,.34,ic=ic,tane=.25,tolc=2.5))
class Tikac:
    """ölü hücre pulları + yağ: kare(G,w birikme 0..1 (n,) ya da sayı)"""
    def __init__(o,n=230,renk='#ecd6a4',za=4.2,zu=9.1,tohum=2,ad='pul',r=.50,ic=.02):
        g=np.random.default_rng(tohum);z=np.sort(g.uniform(za,zu,n));a=g.uniform(0,2*math.pi,n);q=np.sqrt(g.random(n))*.80*rl(z);o.P=np.c_[q*np.cos(a),q*np.sin(a)*.9-.12,z];o.e=np.c_[g.uniform(-.7,.7,n),0*z,g.uniform(0,6.3,n)];o.r=r*g.uniform(.75,1.2,n);o.f=g.random(n);o.a=g.uniform(0,6.28,n);o.n=n;o.C=pul(ad,renk,n,ic)
    def kare(o,G,w=1.,t=0.,ks=1.):
        """w<1 iken pul duvardan ve yukarıdan gelir"""
        w=np.broadcast_to(np.asarray(w,float),(o.n,));R=rl(o.P[:,2]);s0=np.c_[R*.92*np.cos(o.a),-np.abs(R*.92*np.sin(o.a))*.5-.2,o.P[:,2]-1.2+2.4*o.f];e=w**1.6;P=s0*(1-e)[:,None]+o.P*e[:,None];o.C.kare(G.don_(P),o.r*ks*np.clip(w*6,0,1)+1e-4,don(o.e+((1-w)*3)[:,None]))
def cubuk(n,renk=MIK,ic=.30):
    v,f=kure(1,3);w=v*[.5,.5,.5];w[:,0]+=np.sign(v[:,0])*.62*np.clip(np.abs(v[:,0])*3,0,1);w*=(1+gur(v,2.2,.08))[:,None];return Cok(n,w,f,mat('bak'+renk,renk,'#eafff6',.9,.25,ic=ic,tane=.3,tolc=4.))
class Bakteri:
    def __init__(o,n=150,za=-1.5,zu=6.,tohum=4,r=.40,on=True):g=np.random.default_rng(tohum);z=g.uniform(za,zu,n);a=g.uniform(math.pi,2*math.pi,n);q=np.sqrt(g.uniform(.05,1,n))*.86*rl(z);o.P=np.c_[q*np.cos(a),q*np.sin(a)-.25,z];o.e=g.uniform(0,6.28,(n,3));o.e[:,1]*=.15;o.f=np.sort(g.random(n));o.r=r*g.uniform(.8,1.15,n);o.n=n;o.C=cubuk(n)
    def kare(o,G,k,t,olu=0.):s=np.clip((k*1.15-o.f)/.10,0,1);P=G.don_(o.P)+.10*np.sin(t*np.array([2.3,1.7,2.9])+o.f[:,None]*60);o.Q=P;o.s=s;o.C.kare(P,o.r*s*(1-olu)+1e-4,don(o.e+.25*np.sin(t*2.+o.f[:,None]*40)))
class Akyu:
    """çok sayıda akyuvar (yumrulu küre, loblu çekirdek)"""
    def __init__(o,n,r=.62,renk='#dfe6ff',cek='#6a4ad0',alfa=.55,tohum=5,ic=.07):g=np.random.default_rng(tohum);v,f=kure(1,3);o.n=n;o.r=r*g.uniform(.85,1.15,n);o.C=Cok(n,v*(1+gur(v*1.2,1.6,.20)+gur(v*3,2,.06))[:,None],f,mat('akh'+renk,renk,'#ffffff',.9,.25,ic=ic,camsi=True,alfa=alfa));a,b=toplar([(-.30,0,.12),(.06,-.1,-.2),(.34,0,.14)],[.27,.27,.25],2);o.N=Cok(n,a,b,mat('akn'+cek,cek,'#e8dcff',.6,.3,ic=.25));o.e=g.uniform(0,6.28,(n,3));o.f=g.random(n)
    def kare(o,P,s,t):s=np.broadcast_to(np.asarray(s,float),(o.n,))*o.r+1e-4;R=don(o.e+t*.5);P=np.asarray(P)+.08*np.sin(t*np.array([2.,1.6,2.4])+o.f[:,None]*50);o.C.kare(P,s*(1+.04*np.sin(t*4+o.f*30)),R);o.N.kare(P,s,R)
def isk(k=1.,sicak=1.):alan((20,-30,26),(0,0,4),15000*k,15,(1,.95,.9));alan((-24,-20,4),(0,0,0),6500*k,14,(1,.62,.56));alan((0,16,30),(0,2,8),9000*k,13,(1,.82,.72));alan((8,-26,-18),(2,0,-4),3600*k,13,(.75,.72,1))
def v1():
    """kızarık sivilce; kamera yüzeyden kesite iner, sorunun içeride olduğu görülür"""
    lens(34);fon(renk='#3a4a78',g=.95);isk();G=Goz(kapak=True);T=Tikac(zu=9.6);Y=Yag();B=Bakteri(110,-.5,6);h=isikli(1.,KRM,.55);HK=Halka(3,'#ff8a6a',.014,1.8)
    def kare(u,t):
        n=.5+.5*math.sin(t*4.2);G.kare(t,.85+.15*n,0,sis=.95+.06*n,tum=1.1+.08*n);T.kare(G);Y.kare(G,-3,7.4,.94,t);B.kare(G,1,t);koy(h,(0,1.5,3.6),4.2+.5*n);HK.kare((0,-3,3.6),(t*.9)%1.35,8.,k=ss(.46,.54,u)*.9);q=ss(.06,.50,u);kamera(lerp(lerp(30,38,q),33,ss(.6,1,u)),lerp(.55,-.16,q)+.22*ss(.55,1,u),lerp(.72,.08,q),(0,0,lerp(8.5,2.6,q)));anc('tkc',(1.8,-1.4,3.6))
    return kare
def v2():
    """yağ bezi: hücreler dolar, patlar; yağ kanaldan yüzeye çıkar"""
    lens(34);fon(renk='#3a4a78',g=.95);isk();G=Goz();Y=Yag(.5);n=120;D=Toplu(n,mat('dml','#ffce4a','#fffbe0',1.,.06,ic=.40),2);g=np.random.default_rng(3);f=g.random(n);yo=_yolk([(8.6,-.9,-2.6),(6.8,-1.,-1.4),(5.,-1.,.6),(2.9,-.9,2.2),(1.,-.9,3.4),(.2,-1.0,5.6),(.3,-1.1,8.6),(1.6,-1.0,9.6),(4.6,-.9,9.5)],160);sp=g.normal(0,1,(n,3))*[.26,.18,.26];hl=isikli(1.,YAG,.5)
    def kare(u,t):
        d=ss(.14,.46,u);b=ss(.44,.60,u);G.kare(t);G.hucre(t,d,lambda hd:np.clip(b*((t*.55+hd*3.1+np.sin(G.hc[:,0]*5+G.hc[:,2]*3))%1.6)*(hd>.35),0,1));w=(f+t*.30)%1;r=.24*np.sin(np.clip(w*1.03,0,1)*math.pi)**.5;D.kare(yo[(w*159).astype(int)]+sp*np.minimum(1,w*3)[:,None],r*np.clip(b*2-f,0,1)+1e-4);Y.kare(G,3.2,lerp(3.3,9.1,ss(.52,.78,u)),.72,t);koy(hl,(6.6,3.4,-1.2),1e-3)
        q=ss(.04,.34,u);p=ss(.60,.92,u);kamera(lerp(lerp(42,25,q),31,p),lerp(-.24,.20,u),lerp(.10,.06,q)+.10*p,(lerp(lerp(.6,5.6,q),2.,p),0,lerp(lerp(3.5,-1.2,q),3.6,p)));anc('bez',(7.3,-1.,-1.));anc('kil',(.1,-.5,8.));anc('yag',(.6,-1.,6.6))
    return kare
YER['yumurta']=(2.6,-3.,10)
def v11():
    """beyin → hipofiz → yumurtalık/testis ve böbrek üstü → yüz"""
    def ek(G):
        g1=mat('ynl','#ffb0c0','#fff0f0',.9,.25,ic=.45);O_=[ob(mesh('yn',*kure(1.,4),g1)) for _ in(0,1)];H=[isikli(1.,'#ff7ab0',1.1) for _ in(0,1)];HY=isikli(1.,YAG,.8);A=Akis([[(0,-1.8,79.9),(1.2,-3.5,70),(2.2,-5,56),(2.,-5.5,40),(3.,-4.,22),(s*3.6,-3.5,10)] for s in(1,-1)],'#8fd0ff',70,.55,.5,2.8,3);Q=[[(s*3.6,-4,10),(s*2.4,-6.5,24),(1.4,-7,40),(1.6,-7.5,50),(s*2.4,-4.5,64),(s*3.4,-6.5,74),(s*2.2,-10.,80)] for s in(1,-1)]+[[(s*5.2,1.,37.6),(s*2.,-3,42),(1.6,-7.5,50),(s*2.8,-4.5,65),(s*3.4,-7.,75),(s*2.8,-10.,82)] for s in(1,-1)];B=Akis(Q,'#ffb020',150,.55,.6,2.8,4);hp=isikli(1.,'#8fd0ff',1.2);YN=Toplu(26,mat('yz','#ffd24a','#fffbe0',1.,.08,ic=.6),2);g=np.random.default_rng(1);yp=np.array([(x,-9.3+abs(x)*.55+.1*(z-80)**2*.06,z) for x,z in zip(g.uniform(-4.8,4.8,26),g.uniform(75.5,90,26))])
        def fn(u,t,_):
            koy(hp,(0,-1.8,79.9),1.5*ss(.12,.20,u)*(1-ss(.5,.6,u))+1e-3);k=ss(.36,.48,u)
            for s,o,h in zip((1,-1),O_,H):koy(o,(s*3.6,-3.5,10),1.);o.scale=(1.9*ss(.0,.3,u)+1e-3,1.1*ss(0,.3,u)+1e-3,1.3*ss(0,.3,u)+1e-3);koy(h,(s*3.6,-4.,10),3.2*k*(1+.12*math.sin(t*7))+1e-3)
            A.kare(t,ss(.16,.24,u)*(1-ss(.56,.66,u)),.6);B.kare(t,ss(.50,.58,u),.55);z=ss(.74,.92,u);YN.kare(yp,(.52+.06*np.sin(t*3+yp[:,0]*4))*np.clip(z*2-np.arange(26)/26,0,1)+1e-4);koy(HY,(0,-7.,81),1e-3);G.saydam(1+2.2*z);anc('hpf',(0,-2.6,79.6));anc('yum',(3.8,-5,10));anc('yuz',(3.4,-9.5,82))
        return fn
    return govde_sahne([(0,(44,-.42,.05,(0,0,81))),(.20,(36,-.24,.04,(0,0,81))),(.40,(96,.16,.03,(0,0,18))),(.50,(98,.18,.03,(0,0,19))),(.62,(112,.22,.03,(0,0,36))),(1,(54,-.55,.05,(0,0,79)))],parla={'hipotalamus':[(0,0),(.10,1.2),(.5,.2)],'hipofiz':[(.08,0),(.18,1.4),(.5,.3)],'adrenal':[(.38,0),(.50,1.5),(1,.8)]},nabiz=(1.2,),nefes=(.28,),gizle=('mide','bagirsak','karaciger','safra'),ek=ek)
def v3():
    """ölü hücreler kanalda yapışır, yağla tıkaç olur; yağ altta birikir"""
    lens(34);fon(renk='#3a4a78',g=.95);isk();G=Goz();T=Tikac(300,za=4.6,zu=9.3);Y=Yag(.55);o_=np.clip((T.P[:,2]-4.6)/4.7,0,1);hl=isikli(1.,YAG,.5);HK=Halka(3,'#ffd060',.014,1.8)
    def kare(u,t):
        sr=.5*(1-o_)+.5*T.f;w=np.clip((u-.06-.36*sr)/.14,0,1);s=ss(.66,.98,u);G.kare(t,0,sis=.62*s,tum=.25*s);T.kare(G,w,t);zu=duz([(0,1.2),(.46,3.),(.60,5.0),(1,5.4)],u)+.5*abs(math.sin(t*5))*(.62<u<.95)*.5;Y.kare(G,-4.5,zu,.94,t);koy(hl,(0,1.,2.),3.6*s*(1+.1*math.sin(t*6))+1e-3);HK.kare((0,-2.6,5.2),(t*1.)%1.35,5.,k=ss(.62,.68,u));q=ss(.02,.36,u);kamera(lerp(lerp(38,22,q),29,ss(.56,.86,u)),lerp(-.34,.24,u),lerp(.24,.12,u),(lerp(.6,0,q),0,lerp(lerp(3,6.2,q),3.8,ss(.56,.86,u))));j=int(np.argmin(np.abs(T.P[:,2]-6.6)+np.abs(T.P[:,0]-.4)));anc('pul',G.don_(T.P[j])+[0,-.6,0]);anc('tik',G.don_((.3,-1.2,7.)));anc('yag',G.don_((.5,-1.2,1.6)))
    return kare
def v8():
    """açık ağız: siyah nokta; kapalı ağız: beyaz nokta"""
    lens(34);fon(renk='#3a4a78',g=.95);isk();N0=set(x.name for x in S.objects);A=Goz(kil=False,bez=False,en=4.7,tohum=2);na=[x for x in S.objects if x.name not in N0 and x.type=='MESH'];TA=Tikac(210,'#ecd6a4',3.6,7.4,2,'pla');TS=Tikac(130,'#2a1408',6.9,9.5,5,'plk',.52,.03);YA=Yag();na+=[TA.C.o,TS.C.o,YA.o];B=Goz(kil=False,bez=False,en=4.7,tohum=3,kapak=True);TB=Tikac(300,'#f4e8cc',3.6,9.5,7,'plb');YB=Yag();nb=[x for x in S.objects if x.name not in N0 and x.type=='MESH' and x not in na];DX=4.85
    for x in na:x.location.x-=DX
    for x in nb:x.location.x+=DX
    O2=Toplu(60,parla_mat('#bfe8ff',1.5),2);g=np.random.default_rng(4);f=g.random(60);ox=g.uniform(-3.,3.,60);ho=isikli(1.,'#9fe0ff',.5);hb=isikli(1.,'#fff4d0',.45);KM=TS.C.o.active_material.node_tree.nodes['RENK'].outputs[0]
    def kare(u,t):
        n=.03*math.sin(t*3);A.kare(t,0,sis=.55+n,tum=.1,ac=1.2);B.kare(t,.10,sis=.60+n,tum=.55+n);TA.kare(A);k=ss(.50,.80,u);c=C('#f6dca0')*(1-k)+C('#1c0c06')*k;k1=ss(.04,.16,u)*(1-ss(.42,.48,u));c=c if u>.46 else C('#2a1408');KM.default_value=(*(C('#1c0c06')*(1-0) if u<.46 else c),1)
        TS.kare(A);YA.kare(A,-3,4.6,.94,t);TB.kare(B);YB.kare(B,-3,4.6,.94,t);w=(f+t*.45)%1;O2.kare(np.c_[-DX+ox*(1-w*.7),-1.4+0*w,16-6.6*w],.34*np.sin(w*math.pi)*ss(.46,.56,u)+1e-4);koy(ho,(-DX,1.,10.2),1e-3);koy(hb,(DX,1.,10.8),1e-3)
        q=ss(.46,.62,u);kamera(lerp(lerp(44,41,ss(0,.4,u)),20,q),lerp(-.16,.16,ss(0,.46,u))*(1-q)+lerp(.3,-.16,u)*q,lerp(.34,.30,q),(lerp(0,-DX,q),0,lerp(5.5,7.9,q)));anc('syh',(-DX,-1.2,8.9));anc('byz',(DX,-1.4,9.6))
    return kare
def v4():
    """kanalda bakteriler çoğalır, yağı yer, asit duvara sızar"""
    lens(34);fon(renk='#26445c',g=.95);isk();G=Goz(hucre=True);G.par.update(sis=.75,tum=.35);T=Tikac(260,za=5.6,zu=9.3);Y=Yag(.42,.22);B=Bakteri(260,-1.5,6.2,r=.42);n=150;A=Toplu(n,mat('ast','#d8ff3a','#fbffd0',1.1,.1,ic=.8),2);g=np.random.default_rng(8);f=g.random(n);i=g.integers(0,B.n,n);a=g.choice([math.pi*1.02,-.04],n)+g.uniform(-.25,.25,n);zt=g.uniform(-.5,6.,n);hl=[isikli(1.,'#ff5a2a',.55) for _ in(0,1)]
    def kare(u,t):
        k=.05+.95*ss(.04,.46,u)**1.4;ki=.55*ss(.60,.95,u);G.kare(t,ki,sis=.75+.02*math.sin(t*5)+.15*ss(.6,1,u));T.kare(G);B.kare(G,k,t);Y.kare(G,-4.5,lerp(5.9,5.5,u),.97,t);w=(f+t*.62)%1;R=rl(zt)+.25;d=G.don_(np.c_[R*np.cos(a),-np.abs(R*np.sin(a))-.5,zt]);P=B.Q[i]*(1-w)[:,None]+d*w[:,None]+[0,-.5,0]*np.sin(w*math.pi)[:,None];s=ss(.48,.60,u);A.kare(P,.17*np.sin(np.clip(w,0,1)*math.pi)**.6*s*(B.s[i]>.5)+1e-4)
        for h,x in zip(hl,(-1,1)):koy(h,(x*3.9,.2,3.2),3.*ki/.55*(1+.12*math.sin(t*8+x))+1e-3)
        kamera(lerp(25,17.5,ss(0,.5,u))+5*ss(.56,.8,u),lerp(.30,-.26,u),lerp(.14,.05,u),(0,0,lerp(4.4,2.6,ss(0,.5,u))));j=int(np.argmin(np.abs(B.P[:,2]-2.2)+np.abs(B.P[:,0]-.3)+B.f*1.2));anc('bak',B.Q[j]+[0,-.5,0]);anc('ast',G.don_((-1.0,-.3,2.6)))
    return kare
def v9():
    """alarm molekülleri, damardan çıkan akyuvarlar, kızarma ve şişme"""
    lens(34);fon(renk='#4a2436',g=.95);isk();G=Goz();T=Tikac(260,za=5.6,zu=9.3);Y=Yag(.45);B=Bakteri(170,-1,6.);n=54;W=Akyu(n,.66);g=np.random.default_rng(6);f=np.sort(g.random(n));i0=g.integers(26,92,n);zt=g.uniform(-1.6,7.,n);xo=g.uniform(0,2.0,n);M=Toplu(90,mat('alr','#ff9a2a','#fff0c0',1.,.1,ic=.9),2);mf=g.random(90);mz=g.uniform(0,6,90);mi=g.integers(26,92,90);RBC=Cok(46,*(lambda v,fc:(v*[1,1,.42]*(1-.45*np.exp(-(np.hypot(v[:,0],v[:,1])/.45)**2)*np.array([[0],[0],[1]]).T.repeat(len(v),0)[:,2])[:,None],fc))(*kure(.30,3)),mat('aly','#ff2a30','#ffb0a8',.7,.25,ic=.25));re=g.uniform(0,6.28,(46,3));rf=g.random(46);hl=isikli(1.,KRM,.5);HK=Halka(4,'#ffae4a',.014,1.9);DG=AK=ob(mesh('mak',kure(1.25,4)[0]*(1+gur(kure(1,4)[0]*1.2,1.5,.28))[:,None],kure(1,4)[1],mat('mak','#c9b0ff','#ffffff',.9,.25,ic=.14,camsi=True,alfa=.6)));AN=ob(mesh('man',*kure(.5,3),mat('man','#7a4ad0','#e8dcff',.6,.3,ic=.3)))
    def kare(u,t):
        k=ss(.44,.96,u);ki=.12+.9*k;G.kare(t,ki,sis=.72+.34*k+.02*math.sin(t*6),tum=.35+.85*k);T.kare(G);Y.kare(G,-4,5.7,.95,t);B.kare(G,1,t);dm=G.don_(G.dy);hd=G.don_(np.c_[-(rl(zt)+1.0+xo),0*zt-.5,zt]);w=np.clip((u-.40-.40*f)/.16,0,1);w=w*w*(3-2*w);s=dm[i0]+[0,-.35,0];P=s*(1-w)[:,None]+hd*w[:,None];P[:,1]-=.7*np.sin(w*math.pi);W.kare(P,np.clip((u-.36-.40*f)/.05,0,1),t)
        a=(mf+t*.55)%1;s1=G.don_(np.c_[-(rl(mz)+.9),0*mz-.8,mz]);M.kare(s1*(1-a)[:,None]+(dm[mi]+[0,-.5,0])*a[:,None],.20*np.sin(a*math.pi)*ss(.16,.26,u)*(1-.6*ss(.7,.9,u))+1e-4);al=ss(.08,.16,u);p=np.array(G.don_(np.array([-2.7,-.8,1.2])))+[.1*math.sin(t*3),0,.1*math.cos(t*2.4)];koy(AK,p,1+.06*math.sin(t*6));koy(AN,p+[-.1,-.2,0],1.);HK.kare(p+[0,-1.6,0],(t*1.)%1.35,5.,k=al*(1-ss(.44,.52,u)));r=(rf+t*.22)%1;RBC.kare(dm[(r*119).astype(int)]+[0,-.42,0],np.where((r>.02)&(r<.98),1.,1e-3),don(re+t));koy(hl,(-2,4.5,3.5),5.2*k*(1+.06*math.sin(t*6))+1e-3)
        kamera(lerp(lerp(27,24,ss(0,.3,u)),36,ss(.52,.95,u)),lerp(.16,-.24,u),lerp(.06,.18,u),(lerp(-2.6,-.6,ss(.5,.95,u)),0,lerp(2.4,4.6,ss(.5,.95,u))));anc('alr',p+[0,-1,.6]);j=3;anc('aky',P[j]+[0,-.6,0])
    return kare
def v5():
    """duvar içeri yırtılır; ölü akyuvar ve bakteri birikip irin olur"""
    lens(34);fon(renk='#4a2436',g=.95);isk();G=Goz();T=Tikac(260,za=5.8,zu=9.3);Y=Yag(.45);B=Bakteri(120,-1,5.8,tohum=9);n=150;W=Akyu(n,.60,'#dcb860','#7a5a20',.80,6,.0);g=np.random.default_rng(7);f=np.sort(g.random(n));a=g.uniform(0,2*math.pi,n);q=np.sqrt(g.random(n));cx=np.array([-5.0,-.75,2.0]);hd=cx+np.c_[q*np.cos(a)*3.0,g.uniform(-.9,.3,n)-.35*(1-q),q*np.sin(a)*3.6];B2=cubuk(46,MIK,.25);e2=g.uniform(0,6.28,(46,3));b2=cx+g.normal(0,1,(46,3))*[1.4,.25,1.6]+[0,-.75,0];f2=g.random(46);v,fc=kure(1,5);nz=gur(v,1.4,.16);IR=ob(mesh('irn',v.copy(),fc,mat('irn','#e8c060','#fff4c8',.7,.18,ic=.03,camsi=True,alfa=.35)));IR.visible_shadow=False;hl=isikli(1.,KRM,.6);HK=Halka(3,'#ff6a4a',.014,1.8)
    def kare(u,t):
        b=ss(.0,.24,u);y=ss(.26,.40,u);ir=ss(.34,.86,u);tt=.04*math.sin(t*16)*(b>.5)*(1-y);G.kare(t,.85,y,sis=1.02+.32*b*(1-.55*y)+tt,tum=1.05+.15*b);T.kare(G);B.kare(G,1,t);Y.kare(G,-4,5.8,.95,t);s0=G.don_(np.array([(-1.1,-.6,2.6)]))[0];w=np.clip((u-.32-.44*f)/.12,0,1);P=s0*(1-w)[:,None]+hd*w[:,None];W.kare(P,np.clip(w*4,0,1),t*(1-.8*ir));w2=np.clip((u-.32-.4*f2)/.14,0,1);B2.kare(s0*(1-w2)[:,None]+b2*w2[:,None],.40*np.clip(w2*4,0,1)+1e-4,don(e2));r=ir**.5;upd(IR,v*[3.7*r+1e-3,1.15*r+1e-3,4.3*r+1e-3]*(1+nz+.02*np.sin(t*2+v[:,2]*4))[:,None]);IR.location=(-5.0,-.5,2.0);koy(hl,(-3.4,5.5,2.8),4.6*(.6+.4*y)*(1+.08*math.sin(t*7))+1e-3);HK.kare((-2.9,-2.4,2.6),max(0,(u-.28)*9),6.,k=float(u>.28));kamera(lerp(lerp(27,20,ss(0,.3,u)),25,ss(.5,.9,u)),lerp(.24,-.20,u),lerp(.14,.05,u),(lerp(-1.2,-3.4,ss(.1,.6,u)),0,lerp(4.2,2.6,ss(0,.4,u))));anc('yrt',(-3.0,-1.1,2.6));anc('irn',(-5.4,-2.,2.4))
    return kare
def v12():
    """şeker → pankreas insülini, karaciğer büyüme etkeni → yüz"""
    def ek(G):
        v,f=_ag(lambda P:_sm(_sm(_kap(P,(-3.6,-3.4,31.5),(-1.,-4.4,33.5),2.0,1.5),_kap(P,(-1.,-4.4,33.5),(4.,-4.2,34.6),1.5,1.25),.8),_kap(P,(4.,-4.2,34.6),(9.,-2.6,36.6),1.25,.8),.8)+.14*np.sin(P[...,0]*3.1)*np.sin(P[...,2]*3.3)*np.sin(P[...,1]*3),((-7,11),(-8,0),(28,39)),.24);pm=et('pnk','#ffcf6a','#e8983a','#fff4d0',.6,.28,ic=.22,lek=.9,tb=.2);ob(mesh('pnk',v,f,pm));sk=mat('skr','#ffffff','#cfe8ff',.9,.12,ic=.5);a=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)*.55;SK=Cok(40,a,np.array([(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]),sk);g=np.random.default_rng(3);f0=g.random(40);e=g.uniform(0,6.28,(40,3));yo=_yolk([(0,-9.5,77),(0,-3,72),(0,-.5,62),(1,-1,50),(4,-4.5,42),(5.5,-6.,38),(1.5,-7,34),(-2,-6.4,33)],160);hp=isikli(1.,'#ffd24a',1.);hk=isikli(1.,'#ff8a5a',.9);hy=isikli(1.,YAG,.8);I=Akis([[(2,-5.5,34),(1.4,-6.5,40),(1.6,-7.5,50),(s*2.6,-4.5,64),(s*3.4,-7,75),(s*2.6,-10,81)] for s in(1,-1)],'#5ad0ff',80,.55,.5,2.8,5);L=Akis([[(-5,-8.5,40),(-1.6,-7.5,45),(1.6,-7.5,50),(s*2.8,-4.5,64),(s*3.4,-7.,76),(s*3.,-10,83)] for s in(1,-1)],'#ff9a3a',80,.55,.5,2.8,6)
        def fn(u,t,_):
            w=(f0+t*.24)%1;SK.kare(yo[(w*159).astype(int)]+.5*np.sin(e*3),1.15*np.sin(np.clip(w,0,1)*math.pi)**.4*(1-ss(.34,.44,u))+1e-4,don(e+t*1.5));koy(hp,(1.5,-6.5,33.8),2.8*ss(.30,.38,u)*(1-.5*ss(.56,.66,u))*(1+.1*math.sin(t*7))+1e-3);koy(hk,(-6,-9,40),3.*ss(.52,.60,u)*(1-.5*ss(.76,.84,u))*(1+.1*math.sin(t*6))+1e-3);I.kare(t,ss(.40,.48,u),.55);L.kare(t,ss(.58,.66,u),.55);koy(hy,(0,-7.,81),1e-3);anc('pnk',(3.5,-6,34.4));anc('krc',(-6.5,-9,41))
        return fn
    return govde_sahne([(0,(118,-.26,.03,(0,0,54))),(.30,(56,-.12,.03,(0,0,36))),(.64,(60,.10,.03,(-1,0,40))),(1,(92,.20,.03,(0,0,62)))],parla={'karaciger':[(.50,0),(.60,1.),(1,.5)]},nabiz=(1.3,),nefes=(.28,),gizle=('bagirsak','safra'),ek=ek)
def v13():
    """stres: beyin → böbrek üstü bezleri → yüz"""
    def ek(G):
        hb=isikli(1.,KRM,.9);hy=isikli(1.,KRM,.9);HK=Halka(4,'#ff6a4a',.016,2.);B=Akis([[(s*5.2,1.,37.6),(s*2.,-3,42),(1.6,-7.5,50),(s*2.8,-4.5,65),(s*3.4,-7.,75),(s*2.8,-10.,82)] for s in(1,-1)],'#ffb020',120,.55,.6,2.8,4);g=np.random.default_rng(2);n=16;SV=Toplu(n,et('svl','#ff5a48','#e02a20','#ffe0c8',.6,.25,ic=.35,lek=1.,tb=.05),3);yp=np.array([(x,-9.2+abs(x)*.55,z) for x,z in zip(g.uniform(-4.6,4.6,n),g.uniform(75.5,90,n))]);f=np.arange(n)/n
        def fn(u,t,_):koy(hb,(0,-3,86),5.*ss(.04,.14,u)*(1-.7*ss(.36,.46,u))*(1+.10*math.sin(t*11))+1e-3);HK.kare((0,-10,86),(t*1.1)%1.35,13.,k=ss(.06,.14,u)*(1-ss(.26,.34,u)));B.kare(t,ss(.38,.48,u),.55);z=ss(.58,.94,u);SV.kare(yp,(.78+.05*np.sin(t*4+f*20))*np.clip(z*1.6-f*1.2,0,1)+1e-4);koy(hy,(0,-7,81),1e-3);G.saydam(1+2.2*z);anc('yuz',(3.4,-9.5,81))
        return fn
    return govde_sahne([(0,(58,-.34,.04,(0,0,80))),(.14,(56,-.28,.04,(0,0,80))),(.38,(60,.20,.03,(0,0,42))),(.48,(66,.20,.03,(0,0,46))),(.68,(50,-.10,.03,(0,0,78))),(1,(50,.52,.05,(0,0,79)))],sinyal=[('beyin>adrenal',.10,.34)],parla={'adrenal':[(.26,0),(.38,1.5),(1,.7)],'beyin':[(0,.3),(.14,1.),(.5,.3)]},nabiz=(1.4,),nefes=(.34,),gizle=('mide','bagirsak','karaciger','safra'),ek=ek)
def parmak_mesh(s):
    """işaret parmağı ucu; uç noktası orijinde, gövde yukarı-dışa; s=+1 sağdan gelir"""
    d=np.array([.62,0,.78]);d/=np.linalg.norm(d);nn=np.array([.78,0,-.62])
    def fn(P):
        Q=P.copy();Q[...,0]=Q[...,0]*s;D=_kap(Q,tuple(d*2.6),tuple(d*9),2.55,2.75);D=_sm(D,_kap(Q,tuple(d*9),tuple(d*26+[2,0,2]),2.75,3.),1.);D=_sm(D,_el(Q,tuple(d*2.6-nn*.5),(2.3,2.4,2.3)),.6);q=(Q-d*9)@d;D=D+.10*np.exp(-(q/.35)**2)+.08*np.exp(-((q-.9)/.3)**2);r=(Q-d*3.2);D=-_sm(-D,np.maximum(np.abs(r@d)-2.1,np.maximum(np.abs(Q[...,1])-1.75,-(r@nn)+2.33)),.15);return D
    b=((-3.5,24) if s>0 else (-24,3.5),(-3.6,3.6),(-1,26));a=ob(mesh('prm',*_ag(fn,b,.22),et('prm','#eab090','#d8906e','#ffe8d4',.45,.38,ic=.07,lek=.4,tb=.35,to=3.)))
    v,f=kure(1,4);w=np.clip(v*1.15,-1,1)*[1.9,1.65,.30];M=np.stack([d,[0,1,0],nn],0);w=w@M+d*3.1+nn*(2.28+.0);w[:,0]*=s;t=ob(mesh('trn',w,f,et('trn','#ffd2c4','#f4b4a4','#ffffff',.5,.14,ic=.10,lek=.2,tb=.02)));t.parent=a;return a
def v6():
    """parmaklar sıkar, içerik derine kaçar; sonra çukur iz"""
    lens(34);fon(renk='#4a2436',g=.95);isk();N0=set(x.name for x in S.objects);G=Goz(kapak=False);T=Tikac(260,za=5.8,zu=9.3);Y=Yag(.45);B=Bakteri(120,-1,5.8);PL,PR=parmak_mesh(-1),parmak_mesh(1);n=130;W=Akyu(n,.55,'#dcb860','#7a5a20',.80,6,.0);g=np.random.default_rng(7);f=np.sort(g.random(n));a=g.uniform(2.3,5.0,n);q=g.uniform(.3,1,n)**.5;hd=np.c_[-1.5+5.6*q*np.cos(a),g.uniform(-1.4,-.4,n),-3.0+7.2*q*np.sin(a)*.9];hl=isikli(1.,KRM,.65);GL=[x for x in S.objects if x.name not in N0 and x.type in('MESH','CURVE')];IZ=IzDeri();HG={x.name:0 for x in GL}
    def kare(u,t):
        p=ss(.04,.20,u)*(1-ss(.46,.54,u));z=p*(.85+.15*math.sin(t*9));y=ss(.18,.28,u);ce=0.;son=u>.575;ki=.85+.15*y-.72*ss(.60,.84,u);G.kare(t,ki,y*(1-ce),sis=(1.1-.25*z)*(1-ce),tum=(1.1)*(1-ce),sik=z,cuk=ce);T.kare(G,1,t,1-ss(.50,.60,u));B.kare(G,1,t,ss(.5,.6,u));Y.kare(G,-4,lerp(5.8,-3.9,ss(.50,.62,u)),.95,t)
        for o,s in((PL,-1),(PR,1)):o.location=(s*(lerp(15,5.1,ss(0,.14,u))+12*ss(.46,.56,u)-1.1*z),-.2,lerp(17,8.1,ss(0,.14,u))-.9*z+12*ss(.46,.56,u))
        s0=G.don_(np.array([(-1.1,-.6,2.)]))[0];w=np.clip((u-.20-.20*f)/.10,0,1);W.kare(s0*(1-w)[:,None]+hd*w[:,None],np.clip(w*4,0,1)*(1-ss(.56,.72,u)),t);koy(hl,(-2.6,7.5,-2.),6.4*ss(.24,.40,u)*(1-ss(.58,.78,u))*(1+.06*math.sin(t*6))+1e-3);IZ.gor(son);[setattr(x,'hide_render',True) for x in GL] if son else [setattr(x,'hide_render',False) for x in GL if x is not Y.o];q_=ss(.50,.80,u);kamera(lerp(lerp(42,38,u),27,q_),lerp(.10,-.10,ss(0,.5,u))-.24*q_,lerp(.06,.40,q_),(lerp(-.4,0,q_),0,lerp(lerp(4.2,2.,ss(.1,.24,u)),6.6,q_)));anc('drn',(-4.,-1.6,-2.2));anc('iz',(.3,-.1,5.6))
    return kare
def v7():
    """köpük ve su yüzeyden geçer; tıkaç erir, gözenek iyileşir"""
    lens(34);fon(renk='#1e5a74',g=1.);isk();G=Goz();T=Tikac(240,za=5.2,zu=9.3);Y=Yag(.5);B=Bakteri(90,-1,5.6);n=150;g=np.random.default_rng(5);KP=Toplu(n,mat('kpk','#9fdcf4','#ffffff',.8,.05,ic=.02,camsi=True,alfa=.20),3);x0=g.uniform(-15,15,n);y0=g.uniform(-.4,6.4,n);r=g.uniform(.25,1.0,n)**1.5*1.25+.15;f=g.random(n);sm=mat('su','#9fe0ff','#ffffff',1.,.03,ic=.10,camsi=True,alfa=.34);X,Y_=np.meshgrid(np.linspace(-17,17,150),np.linspace(-.3,7,34),indexing='ij');SU=ob(mesh('su',np.c_[X.ravel(),Y_.ravel(),0*X.ravel()],izgara(150,34),sm));SU.visible_shadow=False;hl=isikli(1.,YSL,.35);IS=Toplu(26,parla_mat('#eafff4',1.8),2);ix=g.uniform(-9,9,26);iz=g.uniform(9.8,13,26)
    def kare(u,t):
        m=ss(.48,.86,u);G.kare(t,.45*(1-m),sis=.62*(1-m),tum=.55*(1-m));T.kare(G,1,t,1-m);B.kare(G,1-.75*m,t,.5*m);Y.kare(G,lerp(-4.,1.,m),lerp(5.4,8.6,m),lerp(.95,.42,m),t);k=ss(.0,.10,u)*(1-ss(.34,.46,u));sl=2.2*math.sin(t*1.7);P0=np.c_[x0+sl*(.6+.4*f),y0,0*x0+9.];zt=G.don_(np.c_[P0[:,:2],0*x0+9.])[:,2];P0[:,2]=zt+r*.55+.25*np.abs(np.sin(t*2+f*9))+ss(.34,.48,u)*(4+6*f);KP.kare(P0,r*k*(.85+.15*np.sin(t*4+f*30))+1e-4)
        sx=ss(.30,.36,u)*(1-ss(.46,.56,u));zs=G.don_(np.c_[X.ravel(),np.maximum(Y_.ravel(),0),0*X.ravel()+9])[:,2];upd(SU,np.c_[X.ravel(),Y_.ravel(),zs+.35+.22*np.sin(X.ravel()*1.1-t*9)+.12*np.sin(Y_.ravel()*1.7+t*6)-1.2*(1-sx)]);SU.hide_render=bool(sx<.03);koy(hl,(0,4.,4.),1e-3);w=(t*.5+ix)%1;IS.kare(np.c_[ix,-1.8+0*ix,iz],.26*np.sin(w*math.pi)*ss(.78,.9,u)+1e-4)
        q=ss(.30,.60,u);kamera(lerp(38,33,q),lerp(-.30,.18,u),lerp(.34,.12,q),(0,0,lerp(8.,4.2,q)))
    return kare
exec(RUN)
