import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read())
TUK,HIS='#a4f04a','#ffab2e'
class Toplu:
    """n küre, tek mesh; kare(P (n,3), s (n,))"""
    def __init__(o,n,m,sub=2,golge=False):o.b,f=kure(1,sub);o.n=n;o.o=ob(mesh('toplu',np.zeros((n*len(o.b),3)),(f[None]+np.arange(n)[:,None,None]*len(o.b)).reshape(-1,3),m));o.o.visible_shadow=golge
    def kare(o,P,s):upd(o.o,(np.asarray(P)[:,None]+o.b[None]*np.broadcast_to(np.asarray(s,float),(o.n,))[:,None,None]).reshape(-1,3))
def tup(P,R,ns=7):
    """tupler gibi, ama çerçeve yol boyunca taşınır: keskin dönüşte boğulma olmaz"""
    P=np.asarray(P,float);N,K=P.shape[:2];R=np.asarray(R,float);R=np.broadcast_to(R if R.ndim==0 else R.reshape(N,-1),(N,K));T=np.gradient(P,axis=1);T/=np.linalg.norm(T,axis=2)[...,None]+1e-9;X=np.zeros_like(P);e=np.eye(3)[np.argmin(np.abs(T[:,0]),1)];x=e
    for k in range(K):x=x-(x*T[:,k]).sum(1)[:,None]*T[:,k];x=x/(np.linalg.norm(x,axis=1)[:,None]+1e-9);X[:,k]=x
    Y=np.cross(T,X);a=np.linspace(0,2*math.pi,ns,endpoint=False);V_=P[:,:,None]+R[...,None,None]*(np.cos(a)[None,None,:,None]*X[:,:,None]+np.sin(a)[None,None,:,None]*Y[:,:,None]);return V_.reshape(-1,3),(izgara(K,ns,True)[None]+np.arange(N)[:,None,None]*K*ns).reshape(-1,4)
def tek(P,R,ad,m,ns=10,col=None):v,f=tup([P],np.broadcast_to(R,(1,len(P))),ns);return ob(mesh(ad,v,f,m,col=col))
class Sinek:
    """dişi sivrisinek. Yerel başlangıç: hortumun ucu deri yüzeyinde; gövde +x yönünde, baş önde. birim ~ blok birimi"""
    def __init__(o,yaw=.95):
        o.b=bpy.data.objects.new('sinek',None);S.collection.objects.link(o.b);o.b.rotation_mode='XYZ';o.yaw=yaw;o.b.rotation_euler=(0,0,yaw);g=np.random.default_rng(3);o.P=[]
        ek=lambda q:(setattr(q,'parent',o.b),o.P.append(q),q)[2];koyu,bey=C('#5a3a2a'),C('#f6ead6')
        gm=vet('#ffcf9a',.45,.36,.09,.35,4.,.5);v,f=kure(1,5);g_=v*[2.15,1.55,1.75];ser=np.clip(np.cos(np.arctan2(v[:,1],v[:,2])*7)*3,0,1)*(v[:,2]>.1)*(np.abs(v[:,0])<.86);c=C('#6b4632')*(1-.75*ser[:,None])+bey*.75*ser[:,None];tn=g_*(1+gur(v,3.,.05))[:,None];ek(ob(mesh('gogus',tn,f,gm,col=c),(4.3,0,5.7)))
        # baş, gözler
        v,f=kure(1,4);ek(ob(mesh('bas',v*[.95,.95,.95],f,gm,col=np.tile(C('#6b4632'),(len(v),1))),(1.55,0,4.75)));tek_=ek(tek(_yolk([(2.2,0,5.0),(3.,0,5.4)],8),.5,'boyun',gm,10,np.tile(C('#6b4632'),(80,1))))
        v,f=kure(1,5);pt=kure(1,3)[0];d=np.max(v@pt.T,1);bmp=np.clip((d-.985)/.015,0,1);gz=vet('#8affd0',.75,.16,.12,.0,1.,1.);c=C('#17614e')*(.55+.75*bmp)[:,None]
        for s in(1,-1):ek(ob(mesh('goz',v*(1+.035*bmp)[:,None]*[.78,.62,.86],f,gz,col=c),(1.25,s*.56,4.85),(0,0,s*.35)))
        # karın: 7 halka, kanla dolar
        K=150;na=40;o.kq=np.linspace(0,1,K);o.kp=_yolk([(5.7,0,5.5),(8.2,0,4.9),(11.,0,4.3),(13.2,0,3.9)],K);o.km=vet('#ffb89a',.6,.22,.10,.2,3.,1.);v,f=tup([o.kp],.8,na);o.kar=ek(ob(mesh('karin',v,f,o.km,col=np.zeros((len(v),3)))));o.kna=na
        # kılıf + iç iğne
        o.sm=vet('#ffd8a8',.5,.4,.08,.4,8.,.3);v,f=tup(np.zeros((1,40,3))+np.linspace(0,1,40)[None,:,None],.2,10);o.kil=ek(ob(mesh('kilif',v,f,o.sm,col=np.tile(C('#4a2f22'),(len(v),1)))));o.im=mat('igne','#ffb84a','#fff0c8',.8,.2,ic=.22,camsi=True,alfa=.6);o.ig=ek(ob(mesh('igne',v,f,o.im)))
        for s in(1,-1):
            ek(tek(_yolk([(.95,s*.30,4.5),(.55,s*.42,3.9),(.35,s*.45,3.35)],14),np.linspace(.13,.17,14),'palp',o.sm,8,np.tile(C('#8a6248'),(112,1))))
            a=_yolk([(.9,s*.35,5.2),(-.6,s*1.1,5.7),(-2.2,s*1.9,5.2)],30);ek(tek(a,np.linspace(.09,.035,30),'anten',o.sm,6,np.tile(C('#6b4632'),(180,1))));k=[]
            for i in range(4,29,3):
                for j in range(6):b=j*1.05;k.append(_yolk([a[i],a[i]+np.array([-.35,.55*math.cos(b),.55*math.sin(b)])*(1.1-i/45)],5))
            v,f=tup(np.array(k),.016,4);ek(ob(mesh('tuy',v,f,o.sm,col=np.tile(C('#a88468'),(len(v),1)))))
        # bacaklar
        for s in(1,-1):
            for p in([(3.4,s*.9,4.6),(2.9,s*2.9,7.4),(3.1,s*3.5,2.4),(2.6,s*3.7,.12),(1.3,s*4.,.06)],[(4.5,s*1.,4.4),(5.4,s*4.2,8.4),(6.3,s*5.9,3.),(6.4,s*6.3,.12),(5.6,s*7.2,.06)],[(5.4,s*.9,4.5),(9.4,s*3.,8.6),(13.2,s*4.2,6.),(16.,s*4.4,9.2),(17.6,s*4.2,11.2)]):
                P=[]
                for a,b in zip(p[:-1],p[1:]):P.append(np.array(a)*(1-np.linspace(0,1,16)[:,None])+np.array(b)*np.linspace(0,1,16)[:,None])
                P=np.concatenate([x[:-1] for x in P]+[np.array([p[-1]])]);K_=len(P);from scipy.ndimage import gaussian_filter1d;P=gaussian_filter1d(P,1.1,axis=0,mode='nearest');q=np.linspace(0,1,K_);R=np.interp(q,[0,.12,.27,.5,.75,1],[.16,.27,.15,.12,.09,.06]);bn=((q>.24)&(q<.29))|((q>.5)&(q<.54))|((q>.70)&(q<.76))|((q>.84)&(q<.89));c=np.where(bn[:,None],bey[None],koyu[None]);ek(tek(P,R,'bacak',o.sm,8,np.repeat(c,8,0)))
        # kanatlar
        wm=mat('kanat','#dfeaf6','#ffffff',.9,.12,ic=.05,camsi=True,alfa=.10);wm.node_tree.nodes['CAM'].inputs[4].default_value=.42;vm=mat('kdam','#8a6248','#ffe0c0',.5,.4,ic=.06);n=60;q=np.linspace(0,1,n);ust=.95*np.sin(q*math.pi)**.55*(.55+.45*q);alt=-1.35*np.sin(q*math.pi)**.6*(.45+.55*q);o.kan=[]
        for s in(1,-1):
            e=bpy.data.objects.new('ke',None);S.collection.objects.link(e);e.parent=o.b;e.location=(4.4,s*.9,6.9);o.kan.append((e,s));V_=np.array([(9.2*x,s*(a*(1-w)+b*w),.10*math.sin(w*9)*math.sin(x*3)) for x,a,b in zip(q,ust,alt) for w in np.linspace(0,1,12)]);f=izgara(n,12);k=ob(mesh('kanat',V_,f,wm));k.parent=e;k.visible_shadow=False
            L_=[np.c_[9.2*q,s*(ust*(1-w)+alt*w),0*q+.03] for w in(.0,.18,.42,.62,.82,1.)];v,f=tup(np.array(L_),.035,5);k=ob(mesh('kd',v,f,vm));k.parent=e
        o.kur(0,0,0)
    def kur(o,t,dol=0.,egik=0.,uc=0.,ucus=0.,gor=1.):
        """dol: karın dolgunluğu, egik: kılıf bükümü (emerken), ucus: kanat çırpma"""
        q=o.kq;hl=.5+.5*np.cos(q*7*2*math.pi);R=np.interp(q,[0,.12,.5,.85,1],[.62,.95,1.02,.72,.2])*(1+.06*hl)*(1+dol*np.interp(q,[0,.2,.55,.9,1],[.1,.75,1.0,.45,.1]));p=o.kp+np.outer(np.sin(q*math.pi)*dol,[0,0,-.55]);v=tup([p],R[None],o.kna)[0];upd(o.kar,v);w=np.repeat(q,o.kna);h=np.repeat(hl,o.kna);k=np.clip((h-.80)/.12,0,1)[:,None];c=C('#54382a')*(1-k)+C('#f6ead6')*k;d=(dol*np.interp(w,[0,.1,.3,.8,.95],[0,.6,1,1,0])*(1-.75*k[:,0]))[:,None];c=c*(1-d)+C('#c8141c')*d;o.kar.data.color_attributes['Col'].data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel())
        a=np.array([.85,0,4.3]);b=np.array([0,0,.05]);w=np.linspace(0,1,40)[:,None];P=a*(1-w)+b*w+np.array([2.0,0,-.3])*egik*np.sin(w*math.pi)**1.4;upd(o.kil,tup([P],(.25-.07*w[:,0]+.05*np.exp(-((w[:,0]-1)/.06)**2))[None],10)[0]);b=np.array([0,0,-uc]);P=a*(1-w)+b*w;upd(o.ig,tup([P],np.minimum(.12,(1.02-w[:,0])*2.2)[None],10)[0])
        for e,s in o.kan:
            if ucus:e.rotation_euler=(0,-.10,s*1.25);e.rotation_euler=(s*(.25+.75*math.sin(t*61)),-.1,s*1.15)
            else:e.rotation_euler=(s*.05,.10+.015*math.sin(t*3),s*.13)
    def yer(o,p,rz=0,ry=0,rx=0):o.b.location=p;o.b.rotation_euler=(rx,ry,o.yaw+rz)
def uclu(ad,renk,r,ic=.35):
    """histamin: halka + kuyruk gibi üçlü top"""
    v,f=kure(1,2);p=[(-.55,0,0,.62),(.35,.35,0,.5),(.45,-.45,.1,.5),(1.15,.1,0,.36)];return mesh(ad,np.concatenate([v*q[3]*r+np.array(q[:3])*r for q in p]),np.concatenate([f+i*len(v) for i in range(4)]),mat(ad,renk,'#fff4d8',.8,.25,ic=ic))
def protein(ad,renk,r,tohum=1,ic=.28):v,f=kure(1,4);return mesh(ad,v*(1+gur(v+tohum*7,1.5,.42)+gur(v+tohum*3,3.6,.14))[:,None]*r,f,mat(ad,renk,'#f6ffe0',.8,.25,ic=ic,tane=.3,tolc=3./r))
def yayil(b,u,H,gen=7.5,renk=True):
    """kabarıklık dönüşümü"""
    def fn(v):
        w=v.copy();x,y,z=v[:,0],v[:,1],v[:,2];yk=np.exp(-(np.abs(x)/gen)**3.2)*np.exp(-(np.maximum(y-6,0)/5.)**2);k=1-ss_(-z,2.,11.);w[:,2]+=H*yk*k;w[:,0]+=.10*H*x/gen*yk*k;return w
    return fn
def kizar(b,k,gen=8.5):
    for p in(b.ust,b.ep,b.kol,b.on):
        q=(k*np.exp(-(np.abs(p.v[:,0])/gen)**3)*np.exp(-(np.maximum(p.v[:,1]-7,0)/5)**2)*(1-ss_(-p.v[:,2],4,8)))[:,None];p.renk(p.col*(1-q)+(p.col*.45+C('#ff5a4c')*.62)*q)
    q=np.exp(-(p.v[:,0]/1)**2)
def v1():
    """emen sivrisinek; tükürük deriye yayılır"""
    lens(34);fon();isik(2.0,1.);b=Blok(kil=False);b.kur(lambda v:v);M=Sinek(.95);Z1=-2.75;ig=tek(_yolk([(0,-.55,.4),(-.1,-.75,-1.2),(-.15,-.8,Z1+.1)],30),np.minimum(.15,np.linspace(1,0,30)*1.6+.02),'ic',M.im,10);hp=tek(_yolk([(.28,-.6,.4),(.45,-.95,-1.1),(.75,-1.05,-1.9)],24),np.minimum(.09,np.linspace(1,0,24)*1.4+.015),'hip',mat('hp',TUK,'#ffffff',.8,.2,ic=.5),8)
    g=np.random.default_rng(3);n=420;T_=Toplu(n,mat('tk',TUK,'#f6ffe0',.8,.2,ic=.45),2);f=g.random(n);an=g.uniform(0,2*math.pi,n);R=6.2*g.random(n)**.6;hed=np.c_[.75+R*np.cos(an)*1.25,-.75-g.uniform(0,.5,n),np.clip(-2.4+R*np.sin(an)*.62,-6.2,-1.0)];KB=Toplu(26,mat('kb',KIR,'#ff9a88',.7,.3,ic=.2),2);kf=np.arange(26)/26
    def kare(u,t):
        M.yer((0,-.35,0),0,.02*math.sin(t*2.2));M.kur(t,.25+.55*u,1.,.3);k=ss(.36,.96,u);w=np.clip((k*1.5-f)/.5,0,1);w=1-(1-w)**2;bas=np.array([.75,-1.1,-1.9]);P=bas*(1-w)[:,None]+hed*w[:,None]+.10*np.sin(t*2+f[:,None]*[31,17,23]);T_.kare(P,g_*np.minimum(1,w*6)+1e-4)
        q=(kf+t*.6)%1;pz=Z1+q*(3.2);KB.kare(np.c_[-.15*(1-q),-.95-0*q,pz],.12*(pz<.3)+1e-4)
        kamera(lerp(56,28,ss(.02,.62,u)),lerp(-.46,.10,u),lerp(.22,.06,ss(.1,.6,u)),(lerp(2.6,.6,ss(.1,.6,u)),1.5*(1-ss(.1,.6,u)),lerp(2.4,-1.2,ss(.08,.62,u))));anc('tuk',(3.6,-1.2,-3.4))
    g_=np.random.default_rng(9).uniform(.10,.26,n);return kare
def v2():
    """karbondioksit bulutunu izler, sıcak deriye konar"""
    lens(34);fon(renk='#5a1020');isik(2.6,1.);b=Blok(kil=True,damar=True);b.kur(lambda v:v);isi_ekle([b.ust],.5);M=Sinek(.75);g=np.random.default_rng(5);v,f=kure(1,2);c1=mat('kar','#3a4350','#c8d8f0',.8,.25,ic=.10);r=.34;n=150
    cm=mesh('c',v*r*.62,f,c1);om=mesh('o',np.r_[v*r*.5+[r*.92,0,0],v*r*.5-[r*.92,0,0]],np.r_[f,f+len(v)],mat('oks','#ff6a5a','#ffe0d8',.8,.25,ic=.22));CO=[]
    for i in range(n):a=ob(cm);d=ob(om);d.parent=a;CO.append((a,g.random(),g.normal(0,1,3),g.uniform(0,6.28,3),g.uniform(.8,1.5)))
    SI=Toplu(120,parla_mat('#ff8a3c',1.7),2);sx=np.c_[g.uniform(-9,9,120),g.uniform(1,16,120)];sf=g.random(120);NZ=np.array([13,-3,-9.])
    def kare(u,t):
        k=ss(.44,.86,u);y=lerp(-20,0,k);h=1-k
        for p in b.p:p.o.location=(0,0,y)
        isi_yaz([b.ust],lambda v:.55*k*np.exp(-(np.abs(v[:,0])/10)**2-((v[:,1]-6)/8)**2)*(.8+.2*math.sin(t*3)))
        M.yer((-2.5*k+.9*math.sin(t*1.7)*h,lerp(-1,3.2,k)+.6*math.sin(t*2.3)*h,lerp(-2.6,0.02,k)+.9*math.sin(t*2.9)*h),.18*math.sin(t*1.3)*h,.14*h);kon=k>.985;M.kur(t,0.,0.,0.,0 if kon else 1)
        for a,f_,e,ro,s in CO:q=(f_+t*.22)%1;x=lerp(17,-17,q);a.location=(x,-2.5+e[1]*2.4,lerp(-3,5,q)+e[2]*3.0*(.5+q)+1.2*math.sin(q*7+e[0])+1.0);a.rotation_euler=ro+t*np.array([.8,.6,.7]);a.scale=(s*min(1,q*7)*min(1,(1-q)*7)*(1-ss(.55,.78,u))+1e-3,)*3
        q=(sf+t*.4)%1;SI.kare(np.c_[sx,y+.2+7*q],.42*np.sin(q*math.pi)*k+1e-4)
        kamera(lerp(50,58,k),lerp(-.55,-.15,u),lerp(.06,.24,k),(lerp(4.5,2.5,k),3,lerp(2.5,1.2,k)));i=min(range(n),key=lambda j:abs(CO[j][0].location.x+3.5)+abs(CO[j][0].location.z-6.5)+abs(CO[j][0].location.y+3));anc('co',CO[i][0].location if CO[i][0].scale[0]>.3 else (-3.5,-3,6.5))
    return kare
def v3():
    """kılıf açılır: altı iğne; dişliler keser"""
    lens(34);fon();isik(1.8,1.05);b=Blok(kil=False);b.kur(lambda v:v);ZT=-11.
    for p in b.p:p.o.location=(0,1.2,ZT)
    K=80;q=np.linspace(0,1,K);km=vet('#ffd8a8',.5,.42,.07,.5,3.,.4);na=30;g=np.random.default_rng(2)
    a=np.linspace(math.pi*.5-2.55,math.pi*.5+2.55,na);KP=ob(mesh('kilif',np.zeros((K*na*2,3)),np.r_[izgara(K,na),izgara(K,na)[:,::-1]+K*na],km,col=np.tile(np.repeat(np.clip(C('#5a3a28')*(.8+.5*(np.sin(q*90)>.3))[:,None],0,1),na,0),(2,1))));PL=g.uniform([0,-2.4],[1,2.4],(190,2));TY=ob(mesh('pul',np.zeros((190*5*4,3)),(izgara(5,4,True)[None]+np.arange(190)[:,None,None]*20).reshape(-1,4),mat('pul','#a87a58','#ffe8c8',.6,.4,ic=.08)))
    amb=mat('lab','#ffb648','#fff2cc',.9,.15,ic=.16,camsi=True,alfa=.45);mk=mat('mak','#ff8f52','#fff0d8',.8,.2,ic=.16,tane=.1,tolc=2.);md=mat('man','#e8d2b0','#ffffff',.7,.22,ic=.14);hy=mat('hyp',TUK,'#ffffff',.8,.18,ic=.35)
    TN=[('lab',0.,.62,amb,0),('hyp',0.,.30,hy,1),('mak',-1,.36,mk,2),('mak',1,.36,mk,3),('man',-1,.24,md,4),('man',1,.24,md,5)];XS=(-.75,.95,-4.1,4.1,-2.4,2.6);OB=[];v0,f0=tup(np.zeros((1,K,3))+q[None,:,None],.2,12)
    for ad,_,r,m,i in TN:OB.append(ob(mesh(ad,v0,f0,m)))
    kv=np.array([(0,-.16,.0),(0,.16,0),(0,0,.26),(.52,0,-.20)]);DS=[]
    for s in(-1,1):DS.append(ob(mesh('dis',(kv[None]*[s*1.15,1.2,1.3]+np.array([[0,0,j*.52] for j in range(11)])[:,None]).reshape(-1,3),np.concatenate([np.array([(0,1,3),(1,2,3),(2,0,3),(0,2,1)])+4*j for j in range(11)]),mk,smooth=False)))
    DM=Toplu(24,parla_mat(TUK,2.2),2);df=np.arange(24)/24
    def kare(u,t):
        ac=ss(.08,.34,u);kes=ss(.48,.60,u);zu=30.
        # kılıf yukarı sıyrılır
        z0=lerp(ZT+1.2,2.5,ac);zz=z0+(zu-z0)*(1-q);R=(1.75+.10*np.sin(q*40))*np.clip((1-q)/.05+.55,0,1);x=np.outer(R,np.cos(a));y=np.outer(R,np.sin(a));V_=np.stack([x+.9*ac*np.sin(q*2.2)[:,None]*0,y+.4,np.repeat(zz[:,None],na,1)],-1);W_=V_*1.;W_[...,0]*=.84;W_[...,1]=(y*.84)+.4;upd(KP,np.r_[V_.reshape(-1,3),W_.reshape(-1,3)])
        c_=np.stack([1.78*np.sin(PL[:,1]),.4+1.78*np.cos(PL[:,1]),z0+(26-z0)*PL[:,0]],1);d=np.c_[np.sin(PL[:,1])*.5,np.cos(PL[:,1])*.5,-0*PL[:,0]-1.1];w=np.linspace(0,1,5)[None,:,None];upd(TY,tup(c_[:,None]+d[:,None]*w,(np.array([.10,.17,.17,.12,.02]))[None].repeat(190,0),4)[0])
        yay=ac*(1-.72*kes)
        for (ad,s,r,m,i),o in zip(TN,OB):
            uz={'lab':0,'hyp':.5,'mak':-.4,'man':.3}[ad];sw=0
            if ad=='mak':sw=1.0*kes*math.sin(t*15+(0 if s<0 else math.pi))
            zt=lerp(ZT+1.6,ZT+3.0,ac)*(1-kes)+(ZT-{'lab':.4,'hyp':.1,'mak':2.6,'man':1.9}[ad])*kes+uz*(1-kes)+sw;xt=XS[i]*(1.0*yay+.06)+(s*.95*kes if ad=='man' else 0)+(s*.40*kes if ad=='mak' else 0);p=np.stack([XS[i]*.10+(xt-XS[i]*.10)*q**1.7,-.55-.20*(i%3)*(1-.0*q)-.6*kes*q,zu+(zt-zu)*q],1);uc=1-q;R=r*np.clip(uc*(zu-zt)/(3.2 if ad!='man' else 2.4),0,1)**.8+.012;upd(o,tup([p],R[None],12)[0])
            if ad=='mak':D_=DS[0 if s<0 else 1];yn=p[-1]-p[-9];yn/=np.linalg.norm(yn);D_.location=Vector(p[-1]-yn*1.3)+Vector((s*.14,0,0));D_.rotation_euler=Vector((-yn).tolist()).to_track_quat('Z','Y').to_euler() if 0 else (0,math.atan2(-yn[0],-yn[2]),0);D_.scale=(max(ac,.001),)*3
            if ad=='hyp':dd=(df+t*.5)%1;PP=np.array([yol(p,.55+.45*x) for x in dd]);PP[:,1]-=.35;DM.kare(PP,.16*np.sin(dd*math.pi)*ac+1e-4)
        gen=.75*kes
        def yr(v):w=v.copy();k=np.exp(-np.maximum(-v[:,2]-0,0)/1.4)*(1-ss_(v[:,1],2.5,5));w[:,0]+=np.sign(v[:,0])*gen*np.exp(-np.abs(v[:,0])/2.5)*k;w[:,2]-=.25*kes*np.exp(-(v[:,0]/1.6)**2)*k;return w
        b.kur(yr);kamera(lerp(35,29,ss(.4,.7,u)),lerp(-.30,.24,u),lerp(.05,.18,u),(0,0,lerp(-3.4,-9.2,ss(.42,.66,u))));anc('kil',(.9,-1.2,lerp(ZT+6,6.2,ac)));anc('tes',Vector(DS[1].location)+Vector((.4,-.2,1.6)))
    return kare
def v8():
    """emici iğne bükülerek damarı arar ve girer"""
    lens(34);fon();isik(1.5,1.);b=Blok(kil=False);b.kur(lambda v:v);K=90;q=np.linspace(0,1,K);im=mat('igne','#ffb23c','#fff4d0',.9,.16,ic=.26,camsi=True,alfa=.55);v0,f0=tup(np.zeros((1,K,3))+q[None,:,None],.2,12);o=ob(mesh('lab',v0,f0,im));o.visible_shadow=False;M=vet('#ffd8a8',.5,.42,.07,.4,4.,.4);e=_yolk([(0,-.9,.05),(1.4,-.9,2.6),(2.3,-.6,6.),(1.6,-.4,11),(0,-.2,20)],60);tek(e,np.r_[.42,.40,np.linspace(.36,.5,58)],'kil',M,14,np.repeat(np.clip(C('#5a3a28')*(.8+.5*(np.sin(np.arange(60)*1.6)>.2))[:,None],0,1),14,0))
    i=int(np.argmin(np.abs(b.dam[0][0][:,0]-3.9)));HD=b.dam[0][0][i]+np.array([0,-.30,.12]);UC=[(0,(0,-1.0,-.9),(0,0,-1)),(.14,(-.6,-1.05,-2.6),(-.4,0,-1)),(.30,(-4.6,-1.1,-3.9),(-1,0,-.12)),(.40,(-1.2,-1.05,-2.3),(-.2,0,-1)),(.56,(4.4,-1.15,-1.95),(1,0,.10)),(.66,(1.0,-1.1,-2.6),(.4,0,-1)),(.78,tuple(HD+[-.35,-.45,.75]),(.5,0,-1)),(.86,tuple(HD),(.6,.2,-1)),(1.,tuple(HD+[.12,0,-.05]),(.7,.1,-1))]
    AL=Toplu(5,parla_mat('#7dfff0',3.),3);KB=Toplu(46,mat('kb','#e0262e','#ff9a88',.7,.3,ic=.3),2);kf=np.arange(46)/46;g=np.random.default_rng(4);al=ALY(.36);AK=[(ob(al),j,g.random(),g.uniform(0,6.28,3)) for j in(0,1) for _ in range(34)]
    def kare(u,t):
        for (a,p,d),(b_,p2,d2) in zip(UC[:-1],UC[1:]):
            if a<=u<=b_:w=ss(a,b_,u);tp=np.array(p)*(1-w)+np.array(p2)*w;dd=np.array(d)*(1-w)+np.array(d2)*w;break
        dd=dd/np.linalg.norm(dd);p0=np.array([0,-.75,8.]);p1=np.array([0,-1.05,-.2]);L_=max(1.2,min(3.2,abs(tp[2])*.75+.35*abs(tp[0])));P=[];n1=30;w=np.linspace(0,1,n1,endpoint=False)[:,None];A_=p0*(1-w)+p1*w;w=np.linspace(0,1,K-n1)[:,None];c1=p1+np.array([0,0,-1])*L_*.62;c2=tp-dd*L_*.72;B_=p1*(1-w)**3+3*c1*w*(1-w)**2+3*c2*w*w*(1-w)+tp*w**3;P=np.r_[A_,B_];uc=np.linalg.norm(P-tp,axis=1);upd(o,tup([P],(.26*np.clip(uc/1.1,0,1)**.7+.015)[None],12)[0])
        ar=1-ss(.80,.86,u);AL.kare(np.array([tp-dd*.12*j for j in range(5)]),np.array([.36,.2,.18,.15,.12])*(.75+.35*math.sin(t*11))*ar+1e-4);k=ss(.85,.93,u);z=(kf+t*.9)%1;PP=np.array([yol(P,1-x) for x in z]);KB.kare(PP+[0,-.12,0],.17*np.minimum(1,(1-z)*8)*np.minimum(1,z*12)*np.clip((k*1.2-z)*8,0,1)+1e-4)
        for a,j,f,r in AK:ek,rr,_=b.dam[j];x=(f+t*(.10 if j==0 else -.07))%1;p=yol(ek,x);a.location=(p[0],p[1]-rr-.03,p[2]);a.rotation_euler=r+t;a.scale=(.62,)*3
        kamera(lerp(25,20.5,ss(.6,.95,u)),lerp(-.26,.20,u),lerp(.13,.07,u),(lerp(0,1.6,ss(.6,.9,u)),0,lerp(-1.7,-3.2,ss(.55,.9,u))));anc('uc',tp);anc('dam',b.dam[0][0][i]+np.array([1.5,-.5,0]))
    return kare
def v4():
    """damarın içi: tükürük akar, kan emilir"""
    lens(34);fon();isik(1.6,1.05);dip(200,7.);g=np.random.default_rng(7);x=np.linspace(-24,24,200);ek=np.c_[x,0*x,-5.2+.9*np.sin(x*.16)];R=4.3;a=np.linspace(0,2*math.pi,72,endpoint=False);A_,X_=np.meshgrid(a,x);r=R*(1+0*A_);V_=np.c_[X_.ravel(),(r*np.cos(A_)).ravel(),(ek[:,2][:,None]+r*np.sin(A_)).ravel()];V_=V_+np.c_[0*V_[:,0],gur(V_,.5,.22),gur(V_+9,.5,.22)];ob(mesh('duv',V_,izgara(200,72,True),mat('duv','#ee4a50','#ffc4b4',.9,.22,ic=.10,camsi=True,alfa=.14,tane=.35,tolc=1.1))).visible_shadow=False
    K=70;q=np.linspace(0,1,K);LY=np.stack([np.interp(q,[0,1],[1.6,-.2]),0*q-.6,np.interp(q,[0,1],[20,-5.6])],1);Rl=1.75*np.clip((1-q)/.10,0,1)**.55+.05;ns=28;kes=np.clip((q-.86)/.14,0,1);v,f=tup([LY],np.r_[np.full(K-7,1.75),np.linspace(1.75,1.35,7)][None],ns);an=np.tile(np.linspace(0,2*math.pi,ns,endpoint=False),K);w=np.repeat(q,ns);v[:,2]+=3.*np.repeat(kes,ns)*(.5+.5*np.sign(v[:,0]-np.repeat(LY[:,0],ns))*np.minimum(1,np.abs(v[:,0]-np.repeat(LY[:,0],ns))/1.6));ob(mesh('lab',v,f,mat('lab','#ffb648','#fff2cc',.9,.12,ic=.12,camsi=True,alfa=.16))).visible_shadow=False
    HY=np.stack([np.interp(q,[0,1],[-6.,-5.2]),0*q-2.4,np.interp(q,[0,1],[20,-3.0])],1);tek(HY,.62*np.clip((1-q)/.12,0,1)**.7+.10,'hyp',mat('hyp','#cfe88a','#ffffff',.85,.15,ic=.12,camsi=True,alfa=.35),16)
    al=al_mesh(1.25);AL=[(ob(al),g.random(),g.random()**.5*2.7,g.uniform(0,6.28),g.uniform(0,6.28,3)) for _ in range(64)];SU=[(ob(al),i/34,g.normal(0,1,3),g.uniform(0,6.28,3)) for i in range(34)];PR_=protein('tk',TUK,.40,2,.45);TK=[(ob(PR_),i/90,g.normal(0,1,3),g.uniform(0,6.28,3),g.uniform(.6,1.2)) for i in range(90)];TM=trombosit(.62);TR=[(ob(TM[i%4]),g.random(),g.uniform(0,6.28),g.uniform(0,6.28,3)) for i in range(12)];g0=LY[-1]
    def kare(u,t):
        for o,f,r,b_,e in AL:p=yol(ek,(f+t*.13)%1);o.location=(p[0],max(-3.,.8+r*math.cos(b_)),p[2]+r*math.sin(b_));o.rotation_euler=e+t*1.1
        em=ss(.30,.55,u)*.6+.4
        for o,f,e,r in SU:
            q_=(f+t*.30)%1
            if q_<.42:w=q_/.42;p=np.array([lerp(-19,g0[0],w**1.15),-.6+e[1]*1.1*(1-w),lerp(-5.2+e[2]*1.5,g0[2]-.4,w)]);s=1.
            else:w=(q_-.42)/.58;p=yol(LY,1-w)+np.array([e[0],0,0])*.22;s=.84
            o.location=Vector(p);o.rotation_euler=r+t*1.6;o.scale=(s*min(1,q_*9)*min(1,(1-q_)*9)+1e-3,)*3
        for o,f,e,r,s in TK:
            q_=(f+t*.26)%1
            if q_<.4:p=yol(HY,.35+.65*q_/.4)+[0,-.1,0];k=.62
            else:w=(q_-.4)/.6;p=HY[-1]+np.array([15*w**1.2+e[0]*2.*w,.6*w+e[1]*1.2*w,-2.2*min(1,w*3)+e[2]*2.*w]);k=1.
            o.location=Vector(p);o.rotation_euler=r+t;o.scale=(s*k*min(1,q_*8)*min(1,(1-q_)*6)*ss(.0,.06,u)+1e-3,)*3
        for o,f,b_,e in TR:p=yol(ek,(f+t*.11)%1);o.location=(p[0],-1.6+.8*math.cos(b_),p[2]+2.6*math.sin(b_));o.rotation_euler=e+t*.9
        kamera(lerp(42,37,u),lerp(-.34,.20,u),lerp(.10,.02,u),(lerp(-2.4,-.6,ss(.35,.7,u)),0,lerp(-1.6,-1.,u)));anc('tuk',HY[-1]+np.array([1.4,-1.,-1.4]))
    return kare
def v9():
    """tükürük proteini antikorlara takılır, mast hücresi histamin boşaltır"""
    lens(34);fon(renk='#4a1236');isik(1.7,1.05);dip(150,10.,('#a85a72','#7a3a58'),'#4a1834');g=np.random.default_rng(8);R=6.6;v,f=kure(1,6);w=v*(1+gur(v,1.2,.10)+gur(v+5,4.5,.045)+gur(v+9,9.,.02))[:,None]*R;o=ob(mesh('mast',w,f,mat('mast','#e79ad8','#ffe6fb',.95,.22,ic=.06,camsi=True,alfa=.16,tane=.3,tolc=1.)));o.visible_shadow=False;v2,f2=kure(1,4);ob(mesh('cek',v2*(1+gur(v2,1.6,.12))[:,None]*[2.9,2.3,2.5],f2,et('cek','#7a4fd0','#5530a8','#e0d0ff',.6,.3,ic=.12,lek=.7,tb=.3)),(.4,1.2,-.4))
    n=230;d=g.normal(size=(n,3));d/=np.linalg.norm(d,axis=1)[:,None];rr=R*g.uniform(.50,.86,n);h0=d*rr[:,None];GR=Toplu(n,mat('grn','#ff9a3a','#fff0c8',.8,.25,ic=.22,tane=.3,tolc=2.),2,True);gf=g.random(n);gs=g.uniform(.38,.62,n)
    # IgE: Y biçimli
    ym=mat('ige','#7fd0ff','#ffffff',.85,.22,ic=.24);yv,yf=[],[];b_=0
    for a,b,r in(((0,0,0),(0,0,1.15),.17),((0,0,1.1),(.62,0,1.95),.17),((0,0,1.1),(-.62,0,1.95),.17)):x,y=tup([_yolk([a,b],10)],r,8);yv.append(x);yf.append(y+b_);b_+=len(x)
    ya=mesh('ige',np.concatenate(yv),np.concatenate(yf),ym);yn=np.array([q for q in np.stack([np.array([math.cos(i*2.399)*math.sqrt(1-(1-2*(i+.5)/70)**2),math.sin(i*2.399)*math.sqrt(1-(1-2*(i+.5)/70)**2),1-2*(i+.5)/70]) for i in range(70)]) if q[1]<.35]);YB=[]
    for q in yn:
        k=int(np.argmax(v@q));s=np.linalg.norm(w[k]);e=ob(ya,q*(s-.05),Vector(q.tolist()).to_track_quat('Z','Y').to_euler());e.rotation_euler.rotate_axis('Z',g.uniform(0,3));YB.append(q*(s+2.05))
    YB=np.array(YB);PM=protein('prt',TUK,.72,2,.34);m=len(YB);i=np.argsort(YB[:,1]*.6+g.random(m)*3)[:22];HD=YB[i]+yn[i]*.35;BS=HD*1.0+np.c_[g.choice([-1,1],22)*g.uniform(10,16,22),g.uniform(-6,-2,22),g.normal(0,8,22)];PO=[(ob(PM),g.uniform(0,6.28,3),j/22) for j in range(22)]
    N_=620;hm=mat('his',HIS,'#fff4d8',.85,.2,ic=.5);HS=Toplu(N_,hm,2);hd=g.normal(size=(N_,3));hd[:,1]=-np.abs(hd[:,1])*.8;hd/=np.linalg.norm(hd,axis=1)[:,None];hf=g.random(N_);hr=g.uniform(4,14,N_);hs=g.uniform(.15,.30,N_)
    def kare(u,t):
        sar=ss(.44,.53,u)*(1-ss(.62,.75,u));upd(o,w*(1+.012*np.sin(w[:,[1,2,0]]*.9+t*2.4)+.03*sar*np.sin(w[:,[2,0,1]]*2.2+t*16)));bs=np.clip((ss(.48,.86,u)*1.25-gf)/.25,0,1);P=h0*(1+(.98*R/rr-1)*np.minimum(1,bs*1.6))[:,None]+.10*np.sin(t*1.7+gf[:,None]*[40,23,31]);GR.kare(P,gs*(1-ss_(bs,.62,1.))+1e-4)
        for (p,r,f_),h,b in zip(PO,HD,BS):k=ss(.03+f_*.28,.20+f_*.26,u);p.location=Vector(b*(1-k)+h*k+np.array([.4*math.sin(t*2+f_*30),0,.4*math.cos(t*1.7+f_*20)])*(1-k*.85));p.rotation_euler=r+t*(1-k)
        w_=np.clip((ss(.50,1.02,u)*1.35-hf*.75)/.6,0,1);HS.kare(hd*(R*.96+hr*(1-(1-w_)**2))[:,None]+.15*np.sin(t*3+hf[:,None]*[50,33,21]),hs*np.minimum(1,w_*9)+1e-4)
        kamera(lerp(35,45,ss(.42,.8,u)),lerp(-.30,.26,u),lerp(.14,.04,u),(0,0,0));anc('pr',PO[2][0].location);j=int(np.argmin(np.abs(hd*8-np.array([-3.5,-5,5.]))[:,:].sum(1)));anc('his',hd[j]*(R+hr[j]*(1-(1-w_[j])**2)))
    return kare
def v5():
    """damarlar genişler, sıvı sızar, deri kabarır"""
    lens(34);fon();isik(1.9,1.);b=Blok(kil=False);b.kur(lambda v:v);p=b.dmr;me=p.o.data;nn=np.zeros(len(p.v)*3,np.float32);me.vertices.foreach_get('normal',nn);nn=nn.reshape(-1,3);g=np.random.default_rng(6);n=420;SV=Toplu(n,mat('sv','#ffd66a','#fffbe6',.9,.12,ic=.30,camsi=True,alfa=.6),2);DM=[b.dam[2][0],b.dam[3][0],b.dam[0][0]];bi=g.integers(0,3,n);bx=g.normal(0,4.6,n);bs=np.array([DM[k][np.argmin(np.abs(DM[k][:,0]-x))] for k,x in zip(bi,bx)]);hd=np.c_[bx*1.15+g.normal(0,1.,n),-.75-g.uniform(0,.5,n),g.uniform(-6.6,-1.5,n)];f=g.random(n);s=g.uniform(.10,.26,n);hm=uclu('his',HIS,.30,.4);HS=[(ob(hm),g.uniform(-6,6),g.uniform(-6,-1.4),g.random(),g.uniform(0,6.28,3)) for _ in range(46)];al=ALY(.30);AK=[(ob(al),j,g.random(),g.uniform(0,6.28,3)) for j in(0,1,2,3) for _ in range(20)];ben=ob(mesh('nok',kure(1,3)[0]*[.34,.34,.10],kure(1,3)[1],et('nk','#a01420','#6a0a14','#ff8a7a',.4,.3,ic=.06)))
    def kare(u,t):
        k=ss(.03,.30,u);H=3.3*ss(.12,.94,u);fn=yayil(b,u,H);b.kur(fn);gn=.24*k*np.exp(-(np.abs(p.v[:,0])/9)**4)*(1+.10*math.sin(t*6));p.def_(lambda v:fn(v+nn*gn[:,None]));kizar(b,.85*ss(.05,.5,u));ben.location=(0,1.2,H*.995+.04)
        q=(f+t*.24)%1;w=1-(1-q)**1.8;P=fn((bs+[0,-.35,0])*(1-w)[:,None]+hd*w[:,None]);SV.kare(P,s*np.minimum(1,q*8)*np.minimum(1,(1-q)*4)*np.clip(k*1.5-f*.5,0,1)*1.2+1e-4)
        for o,x,z,f_,r in HS:P_=fn(np.array([[x+.5*math.sin(t*1.1+f_*20),-1.1,z+.4*math.cos(t*.9+f_*30)]]))[0];o.location=Vector(P_);o.rotation_euler=r+t*.7;o.scale=((1-ss(.45,.8,u))*min(1,.3+f_)+1e-3,)*3
        for o,j,f_,r in AK:ek,rr,_=b.dam[j];x=(f_+t*(.07 if j%2==0 else -.06)*(1+.6*k))%1;q_=fn(yol(ek,x)[None])[0];o.location=(q_[0],q_[1]-rr-.05-.26*k,q_[2]);o.rotation_euler=r+t;o.scale=(.62+.3*k if rr>.3 else .42+.25*k,)*3
        kamera(lerp(30,42,ss(.3,.9,u)),lerp(.26,-.20,u),lerp(.10,.24,ss(.3,.9,u)),(0,.5,lerp(-3.4,-1.4,ss(.3,.9,u))));anc('dam',fn(np.array([[2.4,-1.,-2.6]]))[0])
    return kare
def v6():
    """histamin sinir ucundaki algılayıcıya oturur; yavaş sinyal"""
    lens(34);fon(renk='#4a1030');isik(1.7,1.05);dip(170,8.);g=np.random.default_rng(5);UC=[(-7.4,-.6,7.6),(-2.7,-1.4,10.4),(2.6,-1.2,8.4),(7.2,-.4,10.),(-5.2,-1.,1.0),(6.0,-1.2,2.6)];KK=[(0,0,-26),(.6,0,-18),(-.3,-.3,-11),(0,-.4,-5.5)];DL=[(-1.8,-.7,.6),(-1.8,-.7,.6),(1.9,-.6,.2),(1.9,-.6,.2),(0,-.4,-5.5),(0,-.4,-5.5)];sm=et('sinir','#ffd24a','#f0a028','#fff6c8',.7,.25,ic=.20,lek=.5,tb=.15);YL=[];P=[];R=[]
    for u_,d in zip(UC,DL):
        y=_yolk(KK+([d] if d[2]>-5 else [])+[tuple(np.array(d)*.45+np.array(u_)*.55+np.array([0,-.4,.6])),u_],110);YL.append(y);q=np.linspace(0,1,110);P.append(y);R.append(np.interp(q,[0,.45,.62,.9,1],[1.15,1.05,.62,.44,.50])*(1+.10*np.sin(q*70)))
    v,f=tup(np.array(P),np.array(R),16);ob(mesh('sin',v,f,sm));kv,kf=kure(1,5);bm=et('uc','#ffdc62','#f4b034','#fffad8',.8,.22,ic=.24,lek=.6,tb=.2)
    # algılayıcı: çanak
    a=np.linspace(0,2*math.pi,28,endpoint=False);pr=[(.10,-.42),(.42,-.36),(.62,-.10),(.70,.26),(.60,.30),(.46,.02),(.26,-.16),(.02,-.20)];cv=np.array([(r*math.cos(x),r*math.sin(x),z) for r,z in pr for x in a]);cm=mesh('canak',cv,izgara(len(pr),28,True),mat('canak','#5f8dff','#ffffff',.85,.2,ic=.22));SK=mesh('sap',*tup([_yolk([(0,0,-1.1),(0,0,-.4)],6)],.22,10),mat('sapm','#5f8dff','#ffffff',.85,.2,ic=.2));YV=[]
    for i,u_ in enumerate(UC):
        r=1.55 if i<4 else 1.25;ob(mesh('ucb',kv*(1+gur(kv+i*3,1.6,.10))[:,None]*r,kf,bm),u_)
        for j in range(8):
            d=np.array([math.cos(j*1.05+i),-.55-.35*(j%3==0),math.sin(j*1.05+i)]);d/=np.linalg.norm(d);p=np.array(u_)+d*(r+.55);e=Vector(d.tolist()).to_track_quat('Z','Y').to_euler();ob(cm,p,e,.80);ob(SK,p,e,.80);YV.append((p+d*.12,i))
    hm=uclu('his',HIS,.62,.42);n=len(YV);HS=[(ob(hm),np.array(p),i,g.random(),g.uniform(0,6.28,3),np.array(p)+np.array([g.normal(0,7),g.uniform(-9,-4),g.uniform(6,15)])) for p,i in YV];EK=[(ob(hm),g.uniform([-10,-6,-6],[10,-2,17]),g.uniform(0,6.28,3)) for _ in range(34)];pm=mesh('sin_p',*kure(1.,3),parla_mat('#ffe98a',2.));PU=[(ob(pm),i%6,i/16) for i in range(16)];HL=[ob(mesh('hl',*kure(1.,3),parla_mat('#ffd84a',.9)),u_) for u_ in UC]
    def kare(u,t):
        for o,p,i,f_,r,b in HS:k=ss(.03+.22*f_,.17+.26*f_,u);o.location=Vector(b*(1-k)+p*k+.35*np.sin(t*1.6+r)*(1-k));o.rotation_euler=r+t*1.2*(1-k);o.scale=(.92,)*3
        for o,p,r in EK:o.location=Vector(p+.6*np.sin(t*.9+r));o.rotation_euler=r+t*.6
        ak=ss(.44,.54,u)
        for o,i,f_ in PU:q=(f_+t*.13)%1;q2=1-q;o.location=Vector(yol(YL[i],q2)+[0,-.55,0]);o.scale=((.95+.35*(q2<.5))*min(1,q*10)*min(1,(1-q)*8)*ak*(f_<ak*1.1)+1e-3,)*3
        for i,h in enumerate(HL):h.scale=(2.5*ss(.22,.48,u)*(.75+.25*math.sin(t*6+i))+1e-3,)*3
        kamera(lerp(30,46,ss(.38,.80,u)),lerp(-.30,.20,u),lerp(.12,.04,u),(0,0,lerp(6.,-1.6,ss(.38,.80,u))));anc('his',HS[17][0].location);anc('sin',(0,-1.2,-7.5))
    return kare
def v11():
    """kaşıntı beyne; serotonin omuriliğe"""
    s='#ff8ae0'
    def ek(G):
        p=_yolk(G.OM[:4],160);A=Akis([p+[0,-1.6,0]],s,150,.62,1.0,2.6,9)
        def f(u,t,_):A.kare(t,1. if u>.56 else 0.,.30,bas=min(1,max(0,(u-.56)/.22)),olc=.8)
        return f
    return govde_sahne([(0,'kol'),(.07,'kol'),(.28,'beyin'),(.52,'beyin'),(.76,(74,-.50,.06,(0,0,71))),(1,(70,-.38,.06,(0,0,70)))],yara='kol',yarak=[(0,1),(1,1)],sinyal=[('kol',.02,.28)],parla={'beyin':[(.20,0),(.32,1.),(.62,.6)],'omurilik':[(.08,0),(.16,.6),(.5,.1),(.76,1.2)]},capa={'omurilik':(0,2.6,70)},ek=ek)
def v12():
    """histamini parçalayan enzimler: karaciğer, böbrek, bağırsak"""
    h=HIS;return govde_sahne([(0,'govde'),(.06,'govde'),(.24,'karaciger'),(.36,'karaciger'),(.53,'bobrek'),(.62,'bobrek'),(.80,'karin'),(1,'karin')],yara='kol',akis=[('kol','karaciger',h,.0,.22,100),('kol','bobrek',h,.26,.50,80),('kol','bobrek2',h,.26,.50,80),('kol','bagirsak',h,.60,.78,90)],parla={'karaciger':[(.12,0),(.24,.95),(.5,.2)],'bobrek':[(.38,0),(.52,1.),(.7,.3)],'bagirsak':[(.66,0),(.80,.9)]})
def v13():
    """nadir ağır alerji: damar genişler, kalp hızlanır, hava yolu daralır"""
    h=HIS;return govde_sahne([(0,'govde'),(.24,'govde'),(.40,'kalp'),(.52,'kalp'),(.68,'gogus'),(1,(80,-.10,.05,(0,0,56)))],yara='kol',damar={'ten_damar':[(0,1.),(.22,2.1)],'atar':[(0,1.),(.28,1.35)]},ten=[(0,1.,'#ffb59a'),(.20,1.8,'#ff5038'),(1,1.5,'#ff6048')],akis=[('kol','kalp',h,.0,.14,80),('kalp','beyin',h,.10,.26,60),('kalp','bacak',h,.10,.26,60),('kalp','bacak2',h,.10,.26,60),('kalp','kol2',h,.10,.26,60),('kalp','akciger',h,.50,.66,60),('kalp','akciger2',h,.50,.66,60)],parla={'kalp':[(.28,0),(.38,.6),(.6,.2)],'akciger':[(.52,0),(.66,.6),(.86,-.6)]},nabiz=(1.15,2.6,.12,.36),nefes=(.3,.95,.4,.7))
def v7():
    """soğuk bez kabarıklığın üstüne iner"""
    lens(34);fon(renk='#4a1424');isik(2.2,1.);b=Blok(kil=False);b.kur(lambda v:v);nn=70;x=np.linspace(-9,9,nn);y=np.linspace(-1.4,14,nn);X_,Y_=np.meshgrid(x,y,indexing='ij');kv=np.c_[X_.ravel(),Y_.ravel(),0*X_.ravel()];kr=gur(kv,.30,.55)+gur(kv+7,.8,.16);do=.05*np.sin(kv[:,0]*7)*np.sin(kv[:,1]*7);f=izgara(nn,nn);m2=nn*nn;ke=[i*nn for i in range(nn)]+[(nn-1)*nn+j for j in range(nn)]+[i*nn+nn-1 for i in range(nn)][::-1]+[j for j in range(nn)][::-1];yf=[(a,b_,b_+m2,a+m2) for a,b_ in zip(ke[:-1],ke[1:])];bz=ob(mesh('bez',np.r_[kv,kv],np.r_[f,f[:,::-1]+m2,np.array(yf)],et('bez','#cfe6ff','#9fc4ea','#ffffff',.6,.42,ic=.08,lek=1.4,tb=.5,to=5.,coat=.6)));g=np.random.default_rng(5);n=70;DM=Toplu(n,mat('sd','#bfe6ff','#ffffff',1.,.05,ic=.25,camsi=True,alfa=.5),3);dx=g.uniform(-8.6,8.6,n);df=g.random(n);SG=Toplu(150,parla_mat('#7fd0ff',1.9),2);sx=np.c_[g.normal(0,4.2,150),-.95-g.random(150)*.3];sf=g.random(150);ben=ob(mesh('nok',kure(1,3)[0]*[.34,.34,.10],kure(1,3)[1],et('nk','#a01420','#6a0a14','#ff8a7a',.4,.3,ic=.06)))
    def kare(u,t):
        k=ss(.16,.34,u);H=3.3*(1-.62*ss(.36,.96,u));fn=yayil(b,u,H);b.kur(fn);kizar(b,.85*(1-.65*ss(.36,.96,u)));ben.location=(0,1.2,H+.04);ben.hide_render=bool(k>.97)
        q=fn(np.c_[kv[:,0],np.maximum(kv[:,1],0),0*kv[:,0]]);z=q[:,2]*k+(1-k)*(13+.9*np.sin(kv[:,0]*.4+t*2.)+.05*kv[:,0]**2)+.22+kr*(.5+.5*(1-k))+.3*k;sar=1.6*np.exp(-((kv[:,1]+1.4)/1.1)**2)*(.5+.5*k);z=z-sar*.9;upd(bz,np.r_[np.c_[kv[:,0],kv[:,1],z+do+.42],np.c_[kv[:,0],kv[:,1],z+do]])
        d=(df+t*.55)%1;kz=z.reshape(nn,nn)[np.clip(((dx+9)/18*nn).astype(int),0,nn-1),0];DM.kare(np.c_[dx,0*dx-1.65,kz-.1-(6+5*(1-k))*d**2],.26*(1-.4*d)*np.minimum(1,(1-d)*6)*(df<.75)*np.minimum(1,.3+k)+1e-4)
        s=(sf+t*.3)%1;SG.kare(fn(np.c_[sx,-.4-6.2*s]),.30*np.sin(s*math.pi)*ss(.32,.48,u)+1e-4)
        kamera(lerp(40,47,u),lerp(-.30,.18,u),lerp(.20,.28,u),(0,1.5,lerp(1.6,-.6,ss(.2,.6,u))));anc('bez',(2.5,2,float(z[(nn//2+10)*nn+15])+.4))
    return kare
exec(RUN)
