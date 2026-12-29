import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
def bos(ad='bos',ana=None):e=bpy.data.objects.new(ad,None);S.collection.objects.link(e);e.parent=ana;return e
YAN=math.pi/2   # yandan bakış: kamera +x'te, yüz solda (-y)
class Kafa:
    """yandan kesit kafa. Beyin merkezi (0,0,0), yüz -y. kesik=True: beyin de ortadan kesik, renkli kesit yüzü.
    kare(yer,rot,kay,don): kay beynin (y,z) gecikmesi cm, don beynin x ekseninde geri kalma açısı (merkez daha çok geri kalır)"""
    def __init__(o,kesik=False,kafatasi=True,h=.36,ten=.75,duvar=True):
        o.E=bos('kafa');o.kesik=kesik;g=((-9,9),(-13,12),(-19,11))
        def dis(P):
            Q=P.copy();Q[...,0]=np.abs(Q[...,0]);D=_sm(_el(P,(0,.2,-.4),(7.9,9.9,8.6)),_el(P,(0,-3.6,-8.4),(5.6,6.4,6.2)),3.2);D=_sm(D,_kap(P,(0,-9.2,-3.2),(0,-11.2,-6.6),.7,1.25),1.3);D=_sm(D,_kap(P,(0,-9.0,-9.6),(0,-9.4,-10.6),1.1,1.1),.9);D=_sm(D,_el(Q,(7.7,1.2,-5.0),(.9,1.9,3.2)),.8);D=_sm(D,_kap(P,(0,2.4,-8),(0,3.4,-22),5.6,5.8),3.);return D
        v,f=_ag(dis,g,h);m=mat('ten','#7a2a26','#ffb59a',ten,.35,ic=.02,camsi=True,alfa=.0);m.node_tree.nodes['CAM'].inputs[4].default_value=.40;o.ten=ob(mesh('ten',v,f,m));o.ten.parent=o.E;o.ten.visible_shadow=False
        if kafatasi:
            def tas(P):
                d=_sm(_el(P,(0,.2,-.2),(7.25,9.2,7.9)),_el(P,(0,-4.4,-7.0),(4.7,4.4,4.6)),2.2);d=_sm(d,_kap(P,(0,-3.2,-12.2),(0,-7.4,-12.2),1.5,1.4),1.6);ic_=_sm(_el(P,(0,.2,.15),(6.65,8.55,6.9)),_kap(P,(0,3.2,-4),(0,3.4,-20),1.5,1.5),1.);goz=_el(P,(-3.4,-8.4,-4.6),(2.1,2.4,1.8));bur=_el(P,(0,-8.4,-8.0),(1.3,2.4,1.6));d=np.maximum(d,-ic_);d=-_sm(-d,np.minimum(goz,bur),.3);d=-_sm(-d,_kap(P,(0,4,-12),(0,12,-12),3.4,4.),.6);d=np.maximum(d,-_kap(P,(0,-1,-14),(0,-1,-9.6),3.,2.4));return np.maximum(d,P[...,0]-.05)
            v,f=_ag(tas,g,h*.72);km=et('kem','#efe2c8','#d8c29a','#fffaf0',.5,.4,ic=.09,lek=.7,tb=.25,to=2.);o.tas=ob(mesh('tas',v,f,km));o.tas.parent=o.E
        # sıvı: iki kabuk arası mavi ışıltı
        b,fb=kure(1,5);w=b*[6.6,8.5,6.75]+[0,.2,.1];w[:,0]=np.minimum(w[:,0],.02);sm_=mat('bos','#3f9ed8','#bfeaff',.9,.1,ic=.10,camsi=True,alfa=.16);o.siv=ob(mesh('bos',w,fb,sm_));o.siv.parent=o.E;o.siv.visible_shadow=False
        # beyin
        b,fb=kure(1,6);x=b[:,0];g_=b*[6.0,7.75,5.6];g_[:,2]+=np.where(g_[:,2]<-1.6,(-1.6-g_[:,2])*.42,0);r,r2=_kivrim(g_);ya=np.exp(-(x/.045)**2)*(b[:,2]>-.25)*(0 if kesik else 1);kk=1-.15*r-.07*r2-.24*ya;g_=g_*kk[:,None];q=np.clip(.9*r+.5*r2+ya,0,1)[:,None];o.bc=C('#f0a8a0')*(1-.88*q)+C('#7a1626')*.8*q
        if kesik:g_[:,0]=np.minimum(g_[:,0],0)
        o.bm=vet('#ffd8d0',.45,.28,.10,.12,1.2,1.);o.B=bos('beyin');o.b0=g_;o.b=ob(mesh('beyin',g_,fb,o.bm,col=o.bc));o.b.parent=o.B
        c,fc=kure(1,5);c=c*[4.3,2.8,2.4];c=c*(1+.035*np.sin(c[:,2]*13+.6*np.abs(c[:,0])))[:,None]+[0,4.7,-4.7]
        if kesik:c[:,0]=np.minimum(c[:,0],-.01)
        o.c0=c;o.cb=ob(mesh('bycik',c,fc,o.bm,col=np.tile(C('#d98a86'),(len(c),1))*(.8+.25*np.sin(c[:,2:3]*13))));o.cb.parent=o.B
        s,fs=boru([_yolk([(0,.6,-1.6),(0,1.4,-4.2),(0,2.8,-7.),(0,3.3,-11.),(0,3.6,-18.)],50)],np.interp(np.linspace(0,1,50),[0,.25,.4,1],[1.5,1.75,1.2,.75])[None],18)
        if kesik:s[:,0]=np.minimum(s[:,0],-.01)
        o.s0=s;o.sp=ob(mesh('sap',s,fs,o.bm,col=np.tile(C('#e8b8a0'),(len(s),1))));o.sp.parent=o.B
        if kesik:o._yuz()
        if duvar:
            a=et('duv','#5f7f9c','#3a5570','#cfe6ff',.4,.45,ic=.05,lek=.5,tb=.3,to=1.6,coat=.4);k,fk=kure(1,5);k=k/np.power((np.abs(k)**8).sum(1),1/8)[:,None];o.duv=ob(mesh('duv',k*[13,3.2,30],fk,a))
        o.kare()
    def _yuz(o):
        """kesit yüzü: kutupsal ızgara, renkler anatomiden"""
        nr,na=90,420;a=np.linspace(0,2*math.pi,na,endpoint=False);d=np.c_[0*a,np.cos(a),np.sin(a)];e=d*[6.,7.75,5.6];e[:,2]+=np.where(e[:,2]<-1.6,(-1.6-e[:,2])*.42,0);r,r2=_kivrim(e);R=e*(1-.15*r-.07*r2)[:,None];q=np.linspace(0,1,nr);P=(R[None]*q[:,None,None]).reshape(-1,3);P[:,0]=.03;y,z=P[:,1],P[:,2];rho=np.repeat(q,na);A_=np.tile(np.arange(na),nr)
        der=np.clip(r+.8*r2,0,1)[A_];w=.10+.0*rho;gri=ss_(rho,.80-.22*der,.86-.18*der);kov=np.exp(-((1-rho)/(.02+.22*der))**2)*der;c=C('#f8e6d2')*(1-gri[:,None])+C('#d98a90')*gri[:,None];c=c*(1-.75*np.clip(kov,0,1))[:,None]+C('#6a1424')*(.75*np.clip(kov,0,1))[:,None]
        el=lambda cy,cz,ry,rz:np.hypot((y-cy)/ry,(z-cz)/rz)
        cc=el(.3,-.7,4.0,2.5);kal=np.exp(-((cc-1)/.13)**2)*ss_(z,-1.1,-.3);kar=np.exp(-((cc-.74)/.12)**4)*ss_(z,-.9,-.2);tal=1-ss_(el(.9,-1.1,2.0,1.15),.85,1.05);hip=1-ss_(el(-1.2,-2.5,.9,.7),.8,1.1)
        for k,rk in((kal,'#fffaf0'),(kar*.85,'#8c1f3a'),(tal,'#c98a7a'),(hip,'#ffb84a')):c=c*(1-k[:,None])+C(rk)*k[:,None]
        o.y0=P;o.yc=c;F=izgara(nr,na,True);o.ym=vet('#ffe8dc',.25,.32,.10,.18,1.6,.9);o.yz=ob(mesh('yuz',P,F,o.ym,col=c));o.yz.parent=o.B
        # beyincik ağacı
        n=60;t=np.linspace(0,2*math.pi,200,endpoint=False);q=np.linspace(0,1,50);k=1+.05*np.sin(t*22);D=np.stack([0*t,2.75*np.cos(t)*k+4.7,2.35*np.sin(t)*k-4.7],-1);m_=np.array([0,3.0,-4.6]);P=(m_+(D-m_)[None]*q[:,None,None]).reshape(-1,3);P[:,0]=.02;dal=np.abs(np.sin(np.tile(t,50)*11+np.repeat(q,200)*2.))**6*(np.repeat(q,200)<.9);c=C('#cf7f84')*(1-dal[:,None])+C('#fbeede')*dal[:,None];k=np.exp(-(np.repeat(q,200)/.28)**2)[:,None];c=c*(1-k)+C('#fbeede')*k;o.y1=P;o.yb=ob(mesh('yuzb',P,izgara(50,200,True),o.ym,col=c));o.yb.parent=o.B
        # sap yüzü
        p=_yolk([(0,.6,-1.6),(0,1.4,-4.2),(0,2.8,-7.),(0,3.3,-11.),(0,3.6,-18.)],50);rr=np.interp(np.linspace(0,1,50),[0,.25,.4,1],[1.5,1.75,1.2,.75])*.98;T=np.gradient(p,axis=0);T/=np.linalg.norm(T,axis=1)[:,None];nn=np.cross(T,[1,0,0]);w=np.linspace(-1,1,14);P=(p[:,None]+nn[:,None]*(rr[:,None]*w)[...,None]).reshape(-1,3);P[:,0]=.025;c=np.tile(C('#f3d8c4'),(len(P),1))*(1-.18*np.abs(np.sin(np.tile(w,50)*5)))[:,None];o.y2=P;o.ys=ob(mesh('yuzs',P,izgara(50,14),o.ym,col=c));o.ys.parent=o.B
        # kaymayı gösteren ışıklı çizgiler
        L_=[]
        for z in np.linspace(-1.6,4.4,6):
            m=7.4*math.sqrt(max(0,1-(z/5.5)**2));L_.append(np.c_[np.full(70,.07),np.linspace(-m,m,70),np.full(70,z)])
        o.L0=np.array(L_);o.lm=mat('ciz','#ffe26a','#ffffff',.5,.3,ic=1.3);o.lz=ob(mesh('ciz',*boru(o.L0,.055,6),o.lm));o.lz.parent=o.B
    def bur(o,v,don,kay2=0.):
        """x ekseninde burulma: merkez geri kalır, kenar kafatasıyla gelir"""
        r=np.hypot(v[:,1]/7.8,v[:,2]/5.8);a=don*np.clip(1-r**2,0,1);c_,s_=np.cos(a),np.sin(a);w=v.copy();w[:,1]=v[:,1]*c_-v[:,2]*s_+kay2*np.clip(1-r**2,0,1);w[:,2]=v[:,1]*s_+v[:,2]*c_;return w
    def kare(o,yer=(0,0,0),rot=0.,kay=(0,0),don=0.,ez=0.,kay2=0.):
        for e in(o.E,o.B):e.rotation_euler=(rot,0,0);e.location=yer
        o.B.location=Vector(yer)+Vector((0,kay[0]*math.cos(rot)-kay[1]*math.sin(rot),kay[0]*math.sin(rot)+kay[1]*math.cos(rot)))
        f=lambda v:o.bur(v,don,kay2)*[1,1-ez,1+.5*ez]
        upd(o.b,f(o.b0))
        if o.kesik:
            upd(o.yz,f(o.y0));L=f(o.L0.reshape(-1,3)).reshape(o.L0.shape);upd(o.lz,boru(L,.055,6)[0])
            upd(o.yb,f(o.y1));upd(o.ys,f(o.y2));upd(o.cb,f(o.c0));upd(o.sp,f(o.s0))
def son_(t,w,s):return math.exp(-t*s)*math.cos(t*w) if t>0 else 1.
def halka_dalga(n=3,renk='#ffb070'):
    a=np.linspace(0,2*math.pi,80);return [ob(mesh('hd',*boru([np.c_[np.cos(a),0*a,np.sin(a)]],.05,8),parla_mat(renk,2.6))) for _ in range(n)]
def v1():
    """kafatası durur, beyin öne çarpar ve geri seker"""
    lens(34);fon();isik(2.2,1.05);K_=Kafa();H_=halka_dalga();K_.duv.location=(-1.,-14.2,2)
    def kare(u,t):
        T0=.235;a=min(1,u/T0);Y=lerp(24,0,a**1.25);s=max(0,(u-T0)*N/30)
        geri=.8*ss(0,.5,s)-.25*ss(.5,1.6,s);Yk=Y+geri
        # yavaş çekim: beyin öne gider, sonra arkaya
        g=-.80*ss(.10,.55,s)+1.45*ss(.9,1.7,s)-.95*ss(2.0,2.8,s)+.30*ss(3.,3.7,s) if s>0 else 0.
        ez=.10*math.exp(-((s-.62)/.22)**2)+.06*math.exp(-((s-1.75)/.25)**2)
        K_.kare((0,Yk,0),-.10*ss(0,.35,s)+.16*ss(.4,1.3,s)-.06*ss(1.4,2.4,s),(g,.15*abs(g)),0.,ez)
        for i,o in enumerate(H_):q=np.clip((s-.05-i*.14)/.8,0,1);o.location=(.0,-10.6,2.0);o.scale=(1+9*q,1,1+9*q);o.hide_render=bool(q<=0 or q>=1)
        z=ss(.22,.46,u);kamera(lerp(64,61,z),lerp(YAN-.34,YAN-.12,u),lerp(.10,.05,u),(0,lerp(3.,-1.7,z)+.35*max(0,Yk)*(1-z),lerp(-3.4,-1.8,z)));anc('beyin',(3,Yk+g-1.,3.2))
    return kare
def v2():
    """baş aniden döner; doku katmanları kayar"""
    lens(34);fon();isik(2.2,1.05);K_=Kafa(True,duvar=False);g=np.random.default_rng(3);n=170;a=g.uniform(0,2*math.pi,n);BK=Toplu(n,mat('bk','#8fd8ff','#ffffff',.9,.1,ic=.8),2);a0=a[(a>-.0)&((a<3.6)|(a>5.9))];a=np.resize(a0,n);rb=g.uniform(.955,1.0,n);bs=g.uniform(.05,.11,n)
    def aci(t):   # baş açısı ve beynin gecikmesi
        return (.42*ss(0,.55,t)-.62*ss(1.0,1.7,t)+.42*ss(2.2,3.,t)-.14*ss(3.3,4.2,t))
    F=.0
    def kare(u,t):
        s=(u-.50)*N/30;r=.03*math.sin(t*1.1)+(aci(s) if s>0 else 0);l=(aci(s)-aci(s-.24))*2.4+(.10*math.sin(t*9)*math.exp(-max(0,s-3)*1.) if s>0 else 0) if s>0 else 0.
        p=np.array([0,3.,-13.]);c_,s_=math.cos(r),math.sin(r);yer=p-np.array([0,p[1]*c_-p[2]*s_,p[1]*s_+p[2]*c_]);K_.kare(yer,r,(0,0),-l,0.);K_.lz.hide_render=bool(u<.5)
        L=.5+.5*ss(.05,.14,u)*(1-ss(.44,.52,u));K_.siv.data.materials[0].node_tree.nodes['P'].inputs['Emission Strength'].default_value=.10+.55*ss(.06,.16,u)*(1-ss(.42,.52,u))
        w=a+.05*np.sin(t*.8+a*3);P=np.c_[0*w+.25,8.3*np.cos(w)*rb+.2,6.55*np.sin(w)*rb+.1];P=np.c_[P[:,0],P[:,1]*c_-P[:,2]*s_+yer[1],P[:,1]*s_+P[:,2]*c_+yer[2]];BK.kare(P,bs)
        z=ss(.05,.25,u)*(1-ss(.42,.60,u));kamera(lerp(60,48,z),lerp(YAN-.30,YAN-.06,u),lerp(.09,.04,u),(0,lerp(-.4,-.2,z),lerp(-1.6,1.6,z)))
        q=2.2;anc('bos',(.4,8.3*math.cos(q)*.99*c_-6.5*math.sin(q)*s_+yer[1],8.3*math.cos(q)*s_+6.6*math.sin(q)*c_+yer[2]));v=K_.bur(np.array([[0,.8,1.6]]),-l)[0];anc('kay',(.2,v[1]*c_-v[2]*s_+yer[1],v[1]*s_+v[2]*c_+yer[2]))
    return kare
def v8():
    """akson gerilir, içindeki raylar kopar, paketler birikir"""
    lens(34);fon(renk='#4a1030');isik(1.8,1.05);dip(150,9.);g=np.random.default_rng(4);K=150;q=np.linspace(-1,1,K);X=q*22
    eg=lambda x,t:np.c_[x,.35*np.sin(x*.16+.6),1.1*np.sin(x*.13+t*.35)]
    zm=mat('akz','#f2b04a','#fff2c8',.9,.2,ic=.07,camsi=True,alfa=.20);zm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;zar=ob(mesh('zar',*boru([eg(X,0)],3.2,40),zm));zar.visible_shadow=False
    # arkadaki komşu lifler (miyelin boğumlu)
    mm=et('miy','#f3dfc0','#d9b48c','#fffaf0',.45,.3,ic=.07,lek=.4,tb=.15);AR=[]
    for y,z,r in((6.5,8.6,2.1),(5.5,-9.,2.3),(9,15.6,2.),(8.4,-16.5,2.2),(10,2.,1.9)):
        d=g.uniform(0,6);AR.append((z,y,d,r));
    ab=np.array([[1-.55*math.exp(-(((x+d+40)%11-5.5)/.55)**2) for x in X] for _,_,d,_ in AR])*np.array([a[3] for a in AR])[:,None];ap=lambda e,t:np.array([np.c_[X*(1+.10*e),0*X+y,z*(1-.03*e)+.6*np.sin(X*.1+d+t*.3)] for z,y,d,_ in AR]);ark=ob(mesh('ark',*boru(ap(0,0),ab,20),mm))
    # mikrotüpler: boncuklu raylar, ortadan kopar
    nm=7;YZ=np.array([(1.5*math.cos(i*2*math.pi/6),1.55*math.sin(i*2*math.pi/6)) for i in range(6)]+[(0,0)]);kop=g.uniform(-2.6,2.6,nm);km=mat('mt','#58c8ff','#e6faff',.7,.25,ic=.30);qh=np.linspace(0,1,80);ry=ob(mesh('mt',*boru(np.zeros((2*nm,80,3))+qh[None,:,None],.22,9),km))
    KM=[mat('pk'+str(i),c_,'#ffffff',.8,.25,ic=.30) for i,c_ in enumerate(('#ff6ab0','#9be25a','#ffd34d'))];n=54;PK=[(ob(mesh('pk',*kure(1.,3),KM[i%3])),i%nm,g.random(),g.uniform(.42,.62),1 if i%2 else -1,g.normal(0,1,3)) for i in range(n)]
    def kare(u,t):
        e=ss(.28,.42,u)*(1+.10*math.sin((u-.42)*60)*math.exp(-max(0,u-.42)*18));k=ss(.36,.44,u);bi=ss(.48,.92,u);XX=X*(1+.10*e);R=3.2*(1-.16*e*np.exp(-(X/9)**2))*(1-.10*e)+1.9*bi*np.exp(-(X/4.6)**2)+.10*np.sin(X*2.1+t*2);P=eg(XX,t);upd(zar,boru([P],R,40)[0]);upd(ark,boru(ap(e,t),ab*(1-.08*e),20)[0])
        yol_=[]
        for i,(y,z) in enumerate(YZ):
            bz=k*(1.4+.4*(i%3))
            for s in(-1,1):
                x=(kop[i]+s*bz)*(1-qh)+s*23*qh if k>0 else kop[i]*(1-qh)+s*23*qh;c_=eg(x,t);uc=np.exp(-np.abs(x-(kop[i]+s*bz))/1.5)*k;yol_.append(c_+np.c_[0*x,y*(1-.15*e)+.5*uc*math.cos(i*2.)+.25*bi*np.sin(x*1.5+i)*np.exp(-(x/8)**2),z*(1-.15*e)+.7*uc*math.sin(i*2.6)+.35*bi*np.sin(x*1.3+i*2)*np.exp(-(x/8)**2)])
        upd(ry,boru(np.array(yol_),.22,9)[0])
        for o,i,f,r,s,d in PK:
            y,z=YZ[i];ta=min(t,.40*N/30);x0=(((f+s*ta*.10)%1)-.5)*42;ts=max(0,t-.40*N/30);ge=abs(x0-kop[i])/7.;w=ss(ge*.8,ge*.8+1.3,ts) if abs(x0)<15 else 0;hed=np.array([d[0]*1.9,d[1]*1.1-.9,d[2]*1.5]);p=eg(np.array([x0]),t)[0]+[0,y*1.0-.45,z+.3];p=p*(1-w)+(hed+eg(np.array([hed[0]]),t)[0])*w+[0,.12*math.sin(t*3+f*9),.12*math.sin(t*2.6+f*7)];o.location=Vector(p);o.scale=(r,)*3
        kamera(lerp(37,31,ss(.45,.95,u)),lerp(-.30,.22,u),lerp(.14,.05,u),(lerp(2,0,u),0,0));anc('ray',eg(np.array([-4.]),t)[0]+[0,-1.6,1.4]);anc('yuk',(1.,-2.5,-1.2))
    return kare
class Zar:
    """hücre zarı kesiti: çift sıra lipit. kare(gerilme, delikler [(x,yarıçap)])"""
    def __init__(o,nx=56,ny=9,ad=.92,y0=-2.6,renk=('#ff8a7a','#ffb09c')):
        g=np.random.default_rng(1);x=(np.arange(nx)-(nx-1)/2)*ad;y=y0+np.arange(ny)*ad*1.02;X,Y=np.meshgrid(x,y,indexing='ij');X=X+(np.arange(ny)%2)[None]*ad*.5;o.X=X.ravel()+g.normal(0,.05,nx*ny);o.Y=Y.ravel()+g.normal(0,.05,nx*ny);o.n=nx*ny;o.f=g.uniform(0,6.28,o.n);m=mat('lip',renk[0],'#ffe4da',.7,.25,ic=.12,tane=.15,tolc=2.);o.B=Toplu(2*o.n,m,2,True);o.q=np.linspace(0,1,7);tm=mat('kuy','#ffd9a0','#fff6e0',.5,.4,ic=.10);i=np.flatnonzero(o.Y<y0+3.2*ad);o.ku=i;o.T=ob(mesh('kuy',*boru(np.zeros((4*len(i),7,3))+o.q[None,:,None],.09,5),tm))
    def yuz(o,x,t):return .45*np.sin(x*.22+t*.9)+.18*np.sin(x*.5-t*.6)
    def kare(o,t,ger=0.,delik=(),olc=1.):
        x=o.X*(1+.10*ger);y=o.Y.copy();it=np.zeros(o.n)
        for dx,r in delik:
            d=np.hypot(x-dx,(y+.6)*.8)+1e-6;k=r*np.exp(-(d/(1.6+1.5*r))**2);x=x+(x-dx)/d*k*1.15;y=y+(y+.6)/d*k*.55;it+=np.exp(-((d+k-r*1.05)/.85)**2)*min(1,r)
        z=o.yuz(x,t);h=1.75*(1-.14*ger);bk=.12*np.sin(t*2.2+o.f);it=np.clip(it,0,1);us=np.c_[x,y,z+h*(1-.35*it)+bk];al=np.c_[x,y,z-h*(1-.35*it)-bk];o.B.kare(np.r_[us,al],.47*olc);i=o.ku;w=o.q[None,:,None];L=[]
        for A,s in((us,-1),(al,1)):
            for e in(-.17,.17):p=A[i];b=p+np.c_[np.full(len(i),e*1.3)+.12*np.sin(t*2+o.f[i]),0*i,s*(h-.15)*np.ones(len(i))];L.append(p[:,None]*(1-w)+b[:,None]*w+np.stack([e*np.sin(w[...,0]*math.pi)+.10*np.sin(w[...,0]*7+o.f[i][:,None]),0*w[...,0]+0*o.f[i][:,None],0*w[...,0]+0*o.f[i][:,None]],-1))
        upd(o.T,boru(np.concatenate(L),.09,5)[0])
def v3():
    """zar gerilir, delikler açılır; potasyum yukarı kaçar, kalsiyum aşağı dolar"""
    lens(34);fon(renk='#4a1030');isik(1.8,1.05);dip(140,10.);Z=Zar();D=[-6.2,.6,7.3];g=np.random.default_rng(6);nk,nc=110,90
    KA=Toplu(nk,mat('k','#b06cff','#f0e2ff',.8,.2,ic=.42),2,True);CA=Toplu(nc,mat('ca','#ffb52e','#fff4cc',.8,.2,ic=.50),2,True);k0=np.c_[g.uniform(-13,13,nk),g.uniform(-3,3,nk),g.uniform(-13,-3.2,nk)];c0=np.c_[g.uniform(-13,13,nc),g.uniform(-3,3,nc),g.uniform(3.2,14,nc)];kf,cf=g.random(nk),g.random(nc);kd,cd=g.integers(0,3,nk),g.integers(0,3,nc)
    def git(p0,f,di,t0,sur,t,s):
        q=np.clip((t-t0-f*sur)/2.0,0,1);D_=np.array(D)[di];q=q*q*(3-2*q);a=np.clip(q/.5,0,1)[:,None];b=np.clip((q-.5)/.5,0,1)[:,None];kap=np.c_[D_+.5*np.sin(f*50),-1.+.5*np.cos(f*31),0*f];son=np.c_[D_+(f*7919%1-.5)*9,-2.+3*(f*331%1-.5),s*(4+8*(f*127%1))];P=p0*(1-a)+kap*a;return P*(1-b)+son*b+.22*np.sin(t*2.+p0*3)
    def kare(u,t):
        ge=ss(.06,.24,u);ac=ss(.20,.40,u)*(1+.06*math.sin(t*5));Z.kare(t,ge,[(d,1.35*ac*(1-.12*i)) for i,d in enumerate(D)]);T=N/30
        P=git(k0,kf*.75,kd,.42*T,.62*T,t,1.);Q=git(c0,cf*.6,cd,.60*T,.45*T,t,-1.);KA.kare(P,.40);CA.kare(Q,.46)
        kamera(lerp(29,35,ss(.3,.7,u)),lerp(-.32,.24,u),lerp(.30,.16,u),(0,0,lerp(.4,0,u)))
        i=int(np.argmin(np.abs(P[:,2]-5.)+.4*np.abs(P[:,0]-1.)+(P[:,1]>0)*2));anc('k',(1.2,-1.6,5.4));anc('ca',(-1.,-1.6,-5.2))
    return kare
class Noron:
    def __init__(o,p,r,tohum,m,cm,hed=(),kol=6):
        g=np.random.default_rng(tohum);o.p=np.array(p,float);v,f=kure(1,5);D=[];P=[];R=[];K=46;q=np.linspace(0,1,K)
        for h in hed:D.append((np.array(h,float)-o.p,True))
        for i in range(kol):a=i*2*math.pi/kol+g.uniform(-.4,.4)+tohum;D.append((np.array([math.cos(a),g.uniform(-.35,.35),math.sin(a)])*r*g.uniform(3.,4.6),False))
        s=np.zeros(len(v))
        for d,ak in D:
            n=d/np.linalg.norm(d);s=np.maximum(s,np.exp((v@n-1)*9));y=np.cross(n,[0,1,0]);w=d[None]*q[:,None]+y[None]*(np.sin(q*math.pi*1.6+g.uniform(0,6))*np.sin(q*math.pi)*r*.5)[:,None];P.append(o.p+w);R.append(r*(.30*np.exp(-q*7)+(.13 if ak else .10*(1-.55*q)))*(1+.08*np.sin(q*40)));
            if ak:o.uc=o.p+d
            else:
                for _ in range(2):
                    j=g.integers(16,34);b=w[j];e=n+g.normal(0,.55,3);e/=np.linalg.norm(e);L=np.linalg.norm(d)*g.uniform(.35,.6);P.append(o.p+b+e[None]*q[:,None]*L+y[None]*(np.sin(q*4)*.12*r)[:,None]);R.append(r*.075*(1-.6*q))
        w=v*(1+.55*s+gur(v+tohum*4,1.4,.12))[:,None]*r;vb,fb=boru(np.array(P),np.array(R),12);o.m=m;o.o=ob(mesh('nor',w+o.p,f,m));o.o2=ob(mesh('nob',vb,fb,m));akim_ac(o.o);akim_ac(o.o2);o.w=w;o.vb=vb;o.d1=np.linalg.norm(w,axis=1)/r;o.d2=np.linalg.norm(vb-o.p,axis=1)/r;o.ck=ob(mesh('nck',*kure(r*.42,4),cm),o.p+[0,-r*.72,0]);o.P=P
    def isik(o,k,on):
        """k parlaklık; on: dalganın ulaştığı uzaklık (r birimi)"""
        akim_yaz(o.o,0*o.d1+k*min(1,on*2));akim_yaz(o.o2,k*np.clip((on*9-o.d2)*1.2,0,1)*(.75+.25*np.sin(o.d2*5-on*20)))
def v4():
    """glutamat patlaması; komşu nöronlar art arda yanar"""
    lens(34);fon(renk='#3a0c34');isik(1.9,.95);dip(110,12.);m=akim_kat(mat('no','#c86a9a','#ffd6ec',.7,.3,ic=.07,tane=.2,tolc=1.4),1.,('#5a1400','#ff8a2a','#fff0b0'));cm=mat('nc','#7a3cc0','#e8d8ff',.7,.3,ic=.25);NR=[Noron((-4.6,1,6.6),2.5,1,m,cm,hed=[(1.2,-.6,.8)]),Noron((5.4,.6,-3.8),2.7,2,m,cm),Noron((-6.2,1.5,-7.6),2.3,3,m,cm),Noron((7.6,2.5,8.8),2.2,4,m,cm),Noron((-10.5,4,.0),2.,5,m,cm),Noron((1.,4,-14.),2.1,6,m,cm),Noron((.5,5,15.5),2.1,7,m,cm)]
    uc=NR[0].uc;ob(mesh('dug',*kure(1.25,4),m),uc);g=np.random.default_rng(5);n=420;d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];f=g.random(n);GL=Toplu(n,mat('gl','#8df06a','#f4ffe0',.8,.2,ic=.75),2);hed=np.array([nr.p for nr in NR[1:4]])[np.arange(n)%3];ZM=(.36,.50,.62,.74,.82,.88)
    def kare(u,t):
        q=ss(.08,.30,u);r=1.3+(3.+9.*f)*q+.6*np.sin(t*1.4+f*20)*q;P=uc+d*r[:,None]*[1,.55,1];k=ss(.30,.62,u)*(.35+.4*f);P=P*(1-k[:,None])+(hed+d*[3.6,2.2,3.6])*k[:,None];GL.kare(P,(.13+.13*f)*ss(.05,.12,u))
        NR[0].isik(.9*(ss(.0,.08,u))*(.8+.2*math.sin(t*16)),1.)
        for nr,z in zip(NR[1:],ZM):a=(u-z)*N/30;nr.isik(.95*(.75+.25*math.sin(t*14+z*40)) if a>0 else 0.,min(1,max(0,a/.7)))
        kamera(lerp(27,46,ss(.28,.85,u)),lerp(-.30,.22,u),lerp(.10,.03,u),tuple(np.array([.2,0,.8])*(1-ss(.28,.8,u))));anc('glu',(3.4,-1.5,3.4))
    return kare
def v5():
    """iyon pompaları son hızda; enerji ışığı söner, kan yavaşlar"""
    lens(34);fon(renk='#4a1030');isik(1.9,1.05);dip(140,10.);g=np.random.default_rng(8);Z=Zar(renk=('#e8808a','#ffb09c'));PX_=(-8.4,-2.8,2.8,8.4);PM=[]
    pm=akim_kat(mat('pmp','#4f9be8','#e2f2ff',.8,.25,ic=.14,tane=.3,tolc=1.2),1.,('#0a2a5a','#3fd0ff','#e6ffff'))
    kv,kf=kure(1,5)
    for i,x in enumerate(PX_):
        L=[]
        for s in(-1,1):w=kv*[1.15,1.35,2.9]*(1+gur(kv+i+s*5,1.5,.20))[:,None];o=ob(mesh('pmp',w,kf,pm));akim_ac(o);L.append(o)
        PM.append(L)
    AT=[(ob(mesh('atp',*kure(.42,3),mat('atp','#ffe04a','#ffffff',.9,.2,ic=1.1))),g.random(),i%4,g.uniform(-1,1,3)) for i in range(64)]
    KI=[(ob(mesh('io',*kure(.42,3),mat('io'+str(i%2),('#b06cff','#ffb52e')[i%2],'#ffffff',.8,.2,ic=.45))),(i//2)%4,g.random(),i%2) for i in range(56)]
    # altta kılcal damar
    q=np.linspace(-19,19,90);VP=np.c_[q,0*q+.8,-11.6+.7*np.sin(q*.2)];dm=mat('kd','#e0303a','#ffc0b0',.8,.2,ic=.10,camsi=True,alfa=.22);kd=ob(mesh('kd',*boru([VP],3.1,30),dm));kd.visible_shadow=False;am=al_mesh(1.75);AL_=[(ob(am),i/13,g.uniform(0,6.28,3)) for i in range(13)];hz=faz(.11,.022,.50,.66,N/30)
    def kare(u,t):
        T=N/30;yor=ss(.42,.78,u);fr=faz_p(u);Z.kare(t,.0)
        for i,L in enumerate(PM):
            ph=fr*2*math.pi+i*1.6;a=.30*math.sin(ph)
            for s,o in zip((-1,1),L):o.location=(PX_[i]+s*(.95+.10*abs(math.sin(ph))),-1.4,float(Z.yuz(np.array([PX_[i]]),t)[0]));o.rotation_euler=(0,s*a,0);akim_yaz(o,np.full(len(kv),(.62+.25*math.sin(ph*2))*(1-.92*yor)))
        for o,f,i,d in AT:c_=(f+fr*.55)%1;p=np.array([PX_[i]+d[0]*3.2*(1-c_),-1.6+d[1],lerp(-6.8,-2.6,c_)]);k=1-ss(.36+.40*f,.46+.42*f,u);o.location=Vector(p+[0,-.6,0]);o.scale=(math.sin(c_*math.pi)**.5*k+1e-3,)*3
        for o,i,f,tur in KI:c_=(f+fr*.45)%1;c_=c_ if tur else 1-c_;z=lerp(-6.5,7.5,c_);b=math.exp(-(z/3)**2);o.location=(PX_[i]+(1-b)*4.2*math.sin(f*40),-1.6-1.3*b,z);o.scale=(min(1,8*c_*(1-c_))+1e-3,)*3
        F=hz(u)
        for o,f,r in AL_:c_=(f+F)%1;p=VP[int(c_*89)];o.location=Vector(p+[0,.5*math.sin(r[0]),.7*math.sin(r[1])]);o.rotation_euler=r+t*.25*(1-.7*yor);o.hide_render=bool(yor>.3 and (r[2]>4.4) and False)
        z=ss(.46,.66,u);kamera(lerp(28,39,z),lerp(-.30,.22,u),lerp(.16,.07,u),(0,0,lerp(.2,-3.6,z)));anc('pom',(PX_[1],-2.4,2.0));anc('kan',(2.6,-2.2,-10.6))
    faz_p=faz(1.5,.22,.42,.80,N/30)
    return kare
def v9():
    """yorgun beyin yavaşça toparlanır; ikinci darbe gölgesi"""
    lens(34);fon();isik(2.2,1.0);K_=Kafa(duvar=False,ten=.55);b0=K_.b0;g=np.random.default_rng(2);r=gur(b0,.28,1.);yama=np.clip(.55+1.5*r,0,1);d=np.linalg.norm((b0-[2.5,-6.2,2.2])/[5,4.4,4.4],axis=1);yama=np.clip(.75*yama+.9*np.exp(-d**2),0,1);isi_kat(K_.bm,.85);[o.data.attributes.new('Isi','FLOAT','POINT') for o in(K_.b,K_.cb,K_.sp)];DG=halka_dalga(3,'#ff6a4a')
    def kare(u,t):
        k=(1-.78*ss(.10,.50,u))*(.86+.14*math.sin(t*3.2));s=(u-.56)*N/30;k=k+.62*ss(0,.25,s)*(1-.25*ss(.4,3,s))*(.9+.1*math.sin(t*9));sol=1-.45*k;K_.b.data.color_attributes['Col'].data.foreach_set('color',np.c_[K_.bc*(1-.35*min(1,k)),np.ones(len(b0))].astype(np.float32).ravel());K_.b.data.attributes['Isi'].data.foreach_set('value',np.clip(yama*k*.92,0,1).astype(np.float32));K_.b.data.update()
        sar=.55*math.exp(-max(0,s)*1.6)*math.sin(s*13) if s>0 else 0;K_.kare((0,sar,0),.10*sar,(-1.1*sar,0),0)
        for i,o in enumerate(DG):q=np.clip((s-i*.16)/.9,0,1);o.location=(0,-10.9,2.);o.scale=(1+9*q,1,1+9*q);o.hide_render=bool(q<=0 or q>=1)
        kamera(lerp(62,58,ss(0,.9,u)),lerp(YAN+.55,YAN-.42,u),lerp(.16,.06,u),(0,-1.3,-2.4))
    return kare
def v6():
    """yastıkta dinlenen baş, sakin beyin"""
    lens(34);fon(renk='#1c2a5a',g=.9);isik(2.4,.80);alan((10,-30,34),(0,0,0),5200,16,(.62,.75,1));K_=Kafa(duvar=False,ten=.95);k,fk=kure(1,6);y=k/np.power((np.abs(k)**3.4).sum(1),1/3.4)[:,None];y=y*[15,14.,4.6];cu=np.exp(-((y[:,0]/8)**2+((y[:,1]-.5)/8.)**2));y[:,2]-=2.6*cu*(y[:,2]>0);y=y*(1+gur(y,.16,.05))[:,None];y[:,2]+=.18*np.sin(y[:,0]*.7+2*np.sin(y[:,1]*.3))*np.exp(-((np.hypot(y[:,0],y[:,1])-9)/4)**2)
    ym=et('yas','#dfe8fb','#b4c4e6','#ffffff',.55,.7,ic=.07,lek=.3,tb=.5,to=3.,coat=.0);ob(mesh('yas',y,fk,ym),(-1.,0,-13.0));q,fq=kure(1,5);bt=et('ort','#4a6cc0','#2f4a90','#cfe0ff',.5,.7,ic=.05,lek=.4,tb=.4,to=2.,coat=.0);q=q/np.power((np.abs(q)**4).sum(1),1/4)[:,None];ob(mesh('ort',q*[20,34,3.],fq,bt),(-1.,10,-19.5));isi_kat(K_.bm,.55);[o.data.attributes.new('Isi','FLOAT','POINT') for o in(K_.b,K_.cb,K_.sp)];b0=K_.b0
    DAL=halka_dalga(3,'#8fc4ff')
    def kare(u,t):
        ne=.5+.5*math.sin(t*1.5);K_.kare((0,0,.10*ne),-math.pi/2+.12);dl=np.exp(-((b0[:,2]-(-7+((t*.32)%1)*16))/1.8)**2);K_.b.data.attributes['Isi'].data.foreach_set('value',(.34*dl).astype(np.float32));K_.b.data.update()
        for i,o in enumerate(DAL):o.hide_render=True
        kamera(lerp(68,62,u),lerp(YAN-.62,YAN-.18,u),lerp(.34,.20,u),(0,-2.6,lerp(-2.4,-1.2,u)))
    return kare
def v7():
    """burundan berrak sıvı; beyinde düzensiz ışıklar"""
    lens(34);fon();isik(2.2,1.0);K_=Kafa(duvar=False);v,f=kure(1,4);v=v.copy();v[:,2]=np.where(v[:,2]>0,v[:,2]*(1+1.1*v[:,2]**2),v[:,2]);v[:,:2]*=np.where(v[:,2:]>0,(1-.55*np.clip(v[:,2:]/2.1,0,1)),1);sm=mat('dml','#cfeeff','#ffffff',1.1,.03,ic=.35,camsi=True,alfa=.40);sm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;dm=mesh('dml',v*.62,f,sm);DM=[(ob(dm),i/4) for i in range(4)];b0=K_.b0;isi_kat(K_.bm,1.);[o.data.attributes.new('Isi','FLOAT','POINT') for o in(K_.b,K_.cb,K_.sp)];g=np.random.default_rng(4);od=b0[g.integers(0,len(b0),9)];od[:,0]=np.abs(od[:,0]);Dd=[np.exp(-(np.linalg.norm(b0-p,axis=1)/2.2)**2) for p in od];bu=np.array([.0,-11.3,-7.9]);sz=ob(mesh('sz',*boru([_yolk([(0,-8.6,-5.4),(0,-10.4,-6.8),tuple(bu)],30)],.22,10),sm))
    def kare(u,t):
        K_.kare((0,0,0),.05*math.sin(t*.9));s=ss(.12,.26,u)
        for o,f_ in DM:c_=(f_+t*.42)%1;b=min(1,c_/.35);o.location=Vector(bu+[0,-.1,-.35-13*max(0,c_-.35)**2*2.2]);o.scale=((.35+.65*b)*s+1e-3,)*3;o.hide_render=bool(s<.05)
        sz.hide_render=bool(s<.05);k=sum(d*max(0,math.sin(t*(5+i*1.3)+i*2.1))**3 for i,d in enumerate(Dd))*ss(.02,.12,u);kr=ss(.60,.72,u)*(.5+.5*math.sin(t*7))*.55;K_.b.data.attributes['Isi'].data.foreach_set('value',np.clip(k*.85+kr,0,1).astype(np.float32));K_.b.data.update()
        z=ss(.16,.36,u)*(1-ss(.60,.80,u));kamera(lerp(60,42,z),lerp(YAN-.62,YAN-.20,u),lerp(.08,.03,u),(0,lerp(-1.4,-7.6,z),lerp(-2.8,-6.2,z)));anc('damla',tuple(bu+[0,-.2,-.9]))
    return kare
def v11():
    """darbe -> beyin sapı şaşar -> kalp ve damarlar"""
    return govde_sahne([(0,(60,-.70,.10,(0,0,80))),(.10,'beyin'),(.34,'beyin'),(.62,'kalp'),(.80,'kalp'),(1,'gogus')],yara=(-3.5,-9.6,86),yarak=[(0,1),(.3,1),(.5,.2)],sinyal=[('beyin>kalp',.30,.56)],parla={'beyin':[(0,.3),(.08,1.1),(.5,.5)],'omurilik':[(.26,0),(.40,.8),(.8,.2)],'kalp':[(.54,0),(.66,.9)]},nabiz=(1.1,2.5,.54,.70),nefes=(.25,.45,.5,.8),damar={'atar':[(.56,1.),(.76,1.35)]})
def v12():
    """sempatik sinir -> böbreküstü -> adrenalin; mide bulanır"""
    h='#ffd23f';return govde_sahne([(0,(120,-.24,.05,(0,0,60))),(.20,(50,-.30,.06,(0,0,37))),(.40,(50,-.22,.05,(0,0,38))),(.60,(66,-.20,.05,(2,0,42))),(1,(58,.06,.04,(4,0,40)))],sinyal=[('beyin>adrenal',.0,.16),('beyin>adrenal2',.0,.16)],akis=[('adrenal','kalp',h,.20,.42,110),('adrenal2','kalp',h,.20,.42,110)],parla={'adrenal':[(.10,0),(.20,1.4),(.6,.7)],'mide':[(.54,0),(.66,.8)]},nabiz=(1.4,2.2,.2,.4),ek=bulanti,gizle=('bagirsak','safra','karaciger'))
def bulanti(G):
    """mide duvarı dalgalanır"""
    o=G.O['mide'][0];v=np.array([x.co[:] for x in o.data.vertices]);c=np.array([6.,-2.4,39.]);d=v-c
    [setattr(x,'hide_render',True) for x in bpy.data.objects if x.name.startswith('saf')]
    def f(u,t,_):k=ss(.50,.62,u);upd(o,c+d*(1+k*(.09*np.sin(v[:,2]*1.1+t*6)+.05*math.sin(t*4)))[:,None]+[.35*k*math.sin(t*5),0,0])
    return f
def v13():
    """hipofiz yaralanır -> hormon kesilir -> böbrek suyu tutamaz"""
    def ek(G):
        g=np.random.default_rng(3);Y=[]
        for s in(1,-1):p=_yolk([(s*4.4,3.4,30.5),(s*3.4,2.4,24),(s*3.8,.6,15),(s*2.,-3.4,8.4),(s*.5,-4.6,6.6)],160);Y.append(p);tek(p,.42,'ure',et('ur','#f3c9a0','#d9a070','#fff0d8',.5,.3,ic=.10,lek=.6,tb=.1),10)
        v,f=kure(1,5);m=mat('mes','#f0b890','#fff0dc',.8,.25,ic=.08,camsi=True,alfa=.30);me=ob(mesh('mes',v,f,m),(0,-4.6,5.4));sv=ob(mesh('idr',v,f,mat('idr','#ffe25a','#fffbd0',.8,.15,ic=.40)),(0,-4.6,5.4));A=Akis(Y,'#ffe25a',200,.55,.35,2.2,4)
        def f_(u,t,_):A.kare(t,1. if u>.52 else 0.,.75,bas=min(1,max(0,(u-.52)/.16)));k=ss(.62,1.,u);me.scale=(3.6+2.2*k,3.+1.4*k,2.8+1.9*k);sv.scale=(3.3+2.2*k,2.7+1.4*k,(2.4+1.9*k)*(.55+.40*k))
        return f_
    return govde_sahne([(0,'beyin'),(.12,(33,-.42,.04,(0,-1,81))),(.34,(31,-.30,.04,(0,-1,80.6))),(.60,(66,-.24,.04,(1,0,25))),(1,(60,.14,.04,(1.5,0,21)))],yara='hipofiz',yarak=[(0,0),(.08,.55),(.36,.55),(.46,0)],parla={'hipotalamus':[(0,1.3),(.12,1.3),(.20,-.7),(1,-.7)],'bobrek':[(.46,0),(.60,.9)]},ek=ek,gizle=('mide','bagirsak','karaciger','safra'))
exec(RUN)
