import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
G=np.random.default_rng(11)
def nok(n,z,x=(-15,15),y=-.9,s=2):g=np.random.default_rng(s);return [(g.uniform(*x),y,z(g) if callable(z) else z) for _ in range(n)]
def ust_nok(n,x=(-14,14),zz=.1,s=3):g=np.random.default_rng(s);return [(g.uniform(*x),g.uniform(.5,16),zz) for _ in range(n)]
def v1():
    """film ışığı tutar"""
    lens(34);fon(renk='#4a1a5c');isik(2.1,.95);b=Blok();b.kur(lambda v:v);F=Film();i1=Isin(ust_nok(46,zz=.55,s=1),MORU,hiz=.62,pb=.75);i2=Isin(ust_nok(34,zz=.55,s=2),MAVU,hiz=.55,tohum=4,pb=.75);i3=Isin(nok(22,.45,s=9),MORU,hiz=.6,tohum=6,pb=.6)
    F.kur(lambda x,y:.50+0*x)
    def kare(u,t):
        i1.kare(t+.9);i2.kare(t+.9);i3.kare(t+.9);kamera(lerp(66,54,ss(0,.9,u)),lerp(-.22,.14,u),lerp(.40,.50,u),(0,3,-2));anc('film',(4,3,.6))
    return kare
def v2():
    """UVB epidermiste, UVA dermiste biter"""
    lens(34);fon(renk='#4a1a5c');isik(2.0,.95);b=Blok();b.kur(lambda v:v);iB=Isin(nok(26,lambda g:g.uniform(-1.05,-.35),s=1),MORU,hiz=.50,par='#d9a6ff',pb=.5);iA=Isin(nok(26,lambda g:g.uniform(-6.6,-3.2),s=5),MAVU,hiz=.46,tohum=7,par='#9cc4ff',pb=.6)
    def kare(u,t):
        iB.kare(t+1,ss(.10,.26,u));iA.kare(t+1,ss(.55,.72,u));kamera(lerp(56,38,ss(0,.55,u)),lerp(-.18,.16,u),lerp(.30,.16,u),(0,1,lerp(-1,-1.9,u)));anc('ub',(-4.0,-.8,-.7));anc('ua',(3.5,-.9,-5.0))
    return kare
def v3():
    """DNA'da iki komşu basamak yapışır"""
    lens(36);fon(renk='#4a1a5c');isik(.95,1.);BZ=dna();n=len(BZ);i=[k for k in range(n-1) if BZ[k][4]=='T' and BZ[k+1][4]=='T'];i=min(i,key=lambda k:abs(k-n/2));A_,B_=BZ[i][0],BZ[i+1][0];l0,l1=A_.location.copy(),B_.location.copy();r0=A_.rotation_euler.copy();mT=mat('hata','#ff4a3a','#ffd0a0',.9,.3,ic=.5)
    kok=bpy.data.objects.new('kok',None);S.collection.objects.link(kok)
    for o in list(S.collection.objects):
        if o.name.startswith(('baz','tup')):o.parent=kok
    kop=[tup(np.array([[0,0,-.5],[0,0,.5]]),.12,mT,8) for _ in range(2)];foton=Isin([(0,0,0)],MORU,yon=(.35,.55,-.55),boy=2.6,kal=.2,hiz=1);fm=foton.q[0][0];pl=foton.q[0][1];g=np.random.default_rng(3);tz=mesh('tz',*kure(.09,1),mat('tz','#c9a0ff','#ffffff',.8,.3,ic=.8));TZ=[(ob(tz),g.uniform([-9,-3,-14],[9,9,14]),g.uniform(0,6.28,3)) for _ in range(120)]
    for k in kop:k.parent=kok
    c_=(l0+l1)/2;yarA=math.atan2(c_.y,c_.x)
    def kare(u,t):
        kok.rotation_euler=(0,0,-math.pi/2-yarA+lerp(-2.1,-1.15,ss(0,.8,u)));R_=Euler(kok.rotation_euler).to_matrix();h=R_@c_;q=min(1,u/.27);d=Vector(foton.d.tolist())
        fm.location=h-d*20*(1-q);fm.scale=(1,)*3 if q<1 else (1e-4,)*3;p=ss(.27,.31,u)*(1-ss(.33,.50,u));pl.location=h;pl.scale=(p*1.8+1e-4,)*3
        k=ss(.29,.42,u);dz=(l1.z-l0.z)*.5*.42*k;A_.location=l0+Vector((0,0,dz));B_.location=l1-Vector((0,0,dz));dis=Vector((c_.x,c_.y,0)).normalized();tit=.05*math.sin(t*30)*math.exp(-max(0,u-.3)*18)*(u>.3)
        A_.location+=dis*(.35*k+tit);B_.location+=dis*(.35*k-tit)
        for o in(A_,B_):
            if k>.4 and o.material_slots[0].material!=mT:o.material_slots[0].link='OBJECT';o.material_slots[0].material=mT
            elif k<=.4:o.material_slots[0].link='DATA'
        yan=Vector((-dis.y,dis.x,0))
        for j,o in enumerate(kop):o.location=c_+dis*(.35*k)+yan*(.16 if j else -.16)+dis*(.12);o.scale=(k+1e-3,k+1e-3,max(1e-3,k*(l1.z-l0.z)*.62))
        for o,p_,f_ in TZ:o.location=Vector(p_+.5*np.sin(t*.6+f_))
        kamera(lerp(23,10.5,ss(.22,.75,u)),0,lerp(.12,.05,u),(h.x*.6*ss(.2,.7,u),0,lerp(0,c_.z,ss(.1,.6,u))));anc('baz',h+Vector((0,-.6,0)))
    return kare
def molekul():
    """organik filtre: iki halkalı zincir"""
    c_=[];a=np.arange(6)*math.pi/3
    for s in(-1,1):c_+=[(s*1.55+.62*math.cos(x),.0,.62*math.sin(x)) for x in a]
    c_+=[(-.45,0,.12),(.45,0,-.12),(-2.75,0,.25),(2.75,0,-.25)];return toplar(np.array(c_)*.115,.052,2)
def yakin(mineral=False):
    lens(34);fon(renk='#4a1a5c');isik(.75,1.05);b=Blok(kil=False,kas=False);b.kur(lambda v:v);F=Film('#ffffff' if mineral else '#ffe9c4',.30 if not mineral else .22,nx=260);F.kur(lambda x,y:1.75+0*x);g=np.random.default_rng(5);P=sec(150 if not mineral else 120,((-6.5,6.5),(-.75,-.35),(.25,1.55)),.36 if not mineral else .42)
    if mineral:
        a=np.arange(6)*math.pi/3;v=np.r_[np.c_[.15*np.cos(a),.15*np.sin(a),0*a-.14],np.c_[.15*np.cos(a),.15*np.sin(a),0*a+.14]];mk=[mat('zn%d'%i,'#f4f7ff','#ffffff',.6,.18,ic=.22) for i in range(8)];ME=[mesh('zn',v,[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)],m,smooth=False) for m in mk]
    else:
        v,f=molekul();mk=[mat('ml%d'%i,'#ffb52e','#fff0c0',.6,.25,ic=.25) for i in range(8)];ME=[mesh('ml',v,f,m) for m in mk]
    MO=[(ob(ME[i%8],p,g.uniform(0,6.28,3) if mineral else (g.normal(0,.5),g.uniform(-.8,.8),g.normal(0,.4))),p,g.uniform(0,6.28,3)) for i,p in enumerate(P)]
    I1=Isin([P[i] for i in range(0,len(P),3)],MORU,boy=.8,kal=.05,hiz=.62,yol=9,pb=.30,yon=(.30,0,-1));I2=Isin([P[i] for i in range(1,len(P),4)],MAVU,boy=.8,kal=.05,hiz=.55,yol=9,pb=.30,tohum=3,yon=(.30,0,-1))
    TR_=cKDTree(P);src=[(I1,j) for j in range(len(I1.q))]+[(I2,j) for j in range(len(I2.q))];bag=[TR_.query(I.q[j][2])[1] for I,j in src]
    isi=mesh('isi',*kure(.055,1),mat('isi','#ff7a2e','#ffe0b0',.9,.3,ic=1.4));IS=[(ob(isi),int(g.integers(len(src))),g.random(),g.normal(0,.35),g.uniform(.6,1.5)) for _ in range(150)]
    def kare(u,t):
        kk=ss(.28,.42,u) if not mineral else 1.;T_=t+.6;sk=(lambda i:i%19==4) if mineral else None;I1.kare(T_,kk,sk);I2.kare(T_,kk,sk);en=np.zeros(len(P))
        for (I,j),m in zip(src,bag):
            f_=I.q[j][3];c=(f_+T_*I.h)%1
            if f_*.999<kk and c>.78 and not(sk and sk(j)):en[m]=max(en[m],1-(c-.78)/.22)
        for i,(o,p,r) in enumerate(MO):o.location=Vector(p+.012*np.sin(t*1.5+r)+en[i]*.05*np.sin(t*55+r));s=1+.45*en[i];o.scale=(s,)*3
        for o,j,f_,dx,h in IS:
            I,q=src[j];a=I.q[q][3];c=(a+T_*I.h)%1;w=(c-.78)/.22
            if a*.999<kk and w>0 and not(sk and sk(q)):p=I.q[q][2];o.location=Vector(p+np.array([dx*w*1.5,-.1,(h*(1 if dx>0 else -.35))*w]));o.scale=((1-w)*1.1+1e-3,)*3
            else:o.scale=(1e-4,)*3
        kamera(lerp(21,13.5,ss(0,.55,u)),lerp(-.16,.14,u),lerp(.18,.10,u),(0,0,lerp(1.1,1.0,u)));anc('mol',P[int(np.argmin(np.abs(P-np.array([1.2,-.7,1.0])).sum(1)))]);anc('film',(-1.6,-.4,1.6))
    return kare
def v4():return yakin()
def v5():return yakin(True)
def v6():
    """kalın film tutar, incelince ışın sızar"""
    lens(34);fon(renk='#4a1a5c');isik(2.0,.95);b=Blok();b.kur(lambda v:v);F=Film();n=64;g=np.random.default_rng(2);U=[(g.uniform(-13,13),-.9,.35) for _ in range(n)];A_=[(x+(.4+z)*-.0+.32*(.35-z)*1.,y,z) for (x,y,_),z in zip(U,g.uniform(-1.05,-.35,n))]
    iU=Isin(U,MORU,hiz=.58,pb=.6);iA=Isin(A_,MORU,hiz=.58,par='#ff4a4a',pb=.75)
    def kare(u,t):
        inc=ss(.52,.72,u);F.kur(lambda x,y:lerp(.72,.12,inc)*(1+.75*inc*np.sin(x*1.1+.5*np.sin(y*.5))));T_=t+1
        iU.kare(T_);iA.kare(T_)
        for i in range(n):
            gec=(i%33==5) if inc<.5 else (i%5<2)
            for I,k in((iU,not gec),(iA,gec)):
                if not k:I.q[i][0].scale=I.q[i][1].scale=(1e-4,)*3
        kamera(lerp(50,40,ss(0,.8,u)),lerp(.16,-.14,u),lerp(.26,.20,u),(0,1,-.6));anc('film',(3.2,-.3,.6))
    return kare
def v7():
    """ter filmi böler, yeni kat kapatır"""
    lens(34);fon(renk='#4a1a5c');isik(2.1,.95);b=Blok();b.kur(lambda v:v);F=Film();g=np.random.default_rng(8);dm=mat('ter','#bfe6ff','#ffffff',1.,.05,ic=.06,camsi=True,alfa=.35);v,f=kure(1,3);v=v*[1,1,.62];me=mesh('ter',v,f,dm);TR_=[(ob(me),p,g.uniform(.5,1.15),g.random()) for p in sec(34,((-13,13),(.5,17),(.1,.11)),2.6)];C_=np.array([p for _,p,_,_ in TR_])
    IS=Isin(ust_nok(40,zz=.2,s=7),MORU,hiz=.6,pb=.7)
    def kare(u,t):
        k=ss(.05,.42,u);y=ss(.58,.86,u);on=lerp(-20,20,y)
        def th(x,yy):
            d=np.min(np.stack([(x-c[0])**2+(yy-c[1])**2 for c in C_]),0);dl=np.exp(-d/2.6)*1.8*k;h=.45*(1-np.clip(dl,0,1.15));yeni=ss_(on-x,0,2.5);return h*(1-yeni)+(.55+.35*np.exp(-((x-on+1.4)/1.0)**2)*(y<.99))*yeni
        F.kur(th)
        for o,p,r,f_ in TR_:s=r*ss(f_*.18,f_*.18+.2,u)*(1-ss(p[0]-1.5,p[0]+.5,on));o.location=(p[0],p[1],.12);o.scale=(s+1e-3,)*3
        IS.kare(t+1,.9);kamera(lerp(50,64,ss(.1,.95,u)),lerp(-.18,.16,u),lerp(.62,.44,u),(0,4,-1.5));anc('ter',(*C_[3][:2],.6))
    return kare
def v8():
    """UVA kolajen liflerine iner; enzimler keser, üst deri kırışır"""
    lens(34);fon(renk='#4a1a5c');isik(1.5,1.);b=Blok(kas=False,kil=False,yogun=.35);g=np.random.default_rng(21);n=64;K=60;q=np.linspace(-1,1,K);z0=g.uniform(-6.6,-1.95,n);an=g.normal(0,.16,n);ph=g.uniform(0,6.28,(n,2));yy=g.uniform(-1.6,-.75,n);x=q[None]*15+g.uniform(-2,2,(n,1));ok=[]
    P0=np.stack([x,yy[:,None]+.10*np.sin(q*7+ph[:,:1]),z0[:,None]+x*np.sin(an)[:,None]*.35+.22*np.sin(q*9+ph[:,1:])],-1);P0[...,2]=np.minimum(P0[...,2],-1.75);kc=g.uniform(-.28,.28,n);kr=g.random(n)*.55;ke=np.arange(n)%5<3;nl=3;ip=[]
    m=vet('#fff2e6',.6,.30,.09,.10,3.,.8);R0_=g.uniform(.12,.22,n);ns=7;F=(izgara(K,ns,True)[None]+np.arange(n*2)[:,None,None]*K*ns).reshape(-1,4);col=np.repeat(np.clip(C('#ffd9c4')*g.uniform(.75,1.15,(n,1)),0,1),K*ns,0);lf=ob(mesh('lif',np.zeros((n*2*K*ns,3)),F,m,col=np.r_[col,col]))
    TM=[];kv,kf=kure(1,4)
    for i in range(3):TM.append(mesh('enz',kv*(1+gur(kv+i*5,1.7,.25))[:,None]*[.62,.5,.5]*(1-.55*np.exp(-((kv[:,2]/.16)**2))*(kv[:,0]>.2))[:,None],kf,mat('enz','#58d0a0','#e4fff0',.8,.28,ic=.14,tane=.3,tolc=2.5)))
    KS=[i for i in range(n) if ke[i]];EN=[(ob(TM[j%3]),i,g.normal(0,1,3)) for j,i in enumerate(KS) if j%2==0];KS=KS[::2];I=Isin([(g.uniform(-11,11),-1.7,g.uniform(-6.2,-2.6)) for _ in range(34)],MAVU,hiz=.62,tohum=7,par='#9cc4ff',pb=.32)
    OY=[(-5.4,1.),(-.9,1.25),(3.8,1.),(8.6,.8),(-10.2,.8)]
    def kare(u,t):
        kk=ss(.50,.92,u);fn=lambda v:np.stack([v[:,0],v[:,1],v[:,2]-kk*np.exp(np.minimum(v[:,2],0)/2.6)*sum(1.25*h*np.exp(-np.abs((v[:,0]-c+.35*np.sin(v[:,1]*.6+c))/.62)**1.5)-.22*h*np.exp(-((np.abs(v[:,0]-c)-1.5)/.8)**2) for c,h in OY)],1);b.kur(fn)
        k=np.clip((ss(.40,.86,u)*1.5-kr)/.28,0,1)*ke;L=[]
        for s in(-1,1):
            w=np.where(s<0,(q[None]+1)/2*(kc[:,None]+1)-1,(q[None]+1)/2*(1-kc[:,None])+kc[:,None]);ix=(w+1)/2*(K-1);i0=np.minimum(ix.astype(int),K-2);fr=(ix-i0)[...,None];p=P0[np.arange(n)[:,None],i0]*(1-fr)+P0[np.arange(n)[:,None],i0+1]*fr;d=np.abs(w-kc[:,None])*15;e=np.exp(-d/2.4)*k[:,None];p=p+np.stack([s*(1.5*e),-.5*e,-.9*e*np.sin(d*.9+ph[:,:1])-.5*e],-1);r=R0_[:,None]*np.where(k[:,None]>0,np.clip(d/.25,.12,1),1);v,_=tupler(p,r,ns);L.append(v)
        upd(lf,np.concatenate(L));gz=ss(.30,.44,u)
        for o,i,d in EN:
            c_=P0[i,int((kc[i]+1)/2*(K-1))];y=ss(.30+kr[i]*.30,.42+kr[i]*.30,u);o.location=Vector(c_+np.array([.2,-.35,.15])+(1-y)*np.array([d[0]*2.2,-1.6,d[2]*.9-.6])+.10*np.sin(t*3+d*9)+k[i]*np.array([d[0],-.8,-1.2]));o.rotation_euler=(d[0]*.4,.5*math.sin(t*7+i)*(1-k[i])+math.pi*(.5),d[2]*.3);o.scale=(gz*(1.05-.75*ss(.74+kr[i]*.2,.90+kr[i]*.2,u))+1e-3,)*3
        I.kare(t+1,ss(.0,.10,u)*(1-.55*ss(.5,.7,u)));kamera(lerp(29,34,ss(.35,1,u)),lerp(-.20,.20,u),lerp(.08,.30,ss(.35,.95,u)),(0,0,lerp(-4.0,-2.2,ss(.3,.9,u))))
        anc('kol',P0[7,34]);j=min(range(len(EN)),key=lambda j:abs(EN[j][0].location.x-1)+abs(EN[j][0].location.z+4)+9*(kr[EN[j][1]]<.2));anc('enz',EN[KS.index(EZ_[0])][0].location if EZ_ else EZ_.append(EN[j][1]) or EN[j][0].location);anc('kir',(-.9,.6,-.9))
    EZ_=[min(KS,key=lambda i:np.abs(P0[i,int((kc[i]+1)/2*(K-1))]-np.array([1.,-1.2,-4.])).sum())]
    return kare
def v9():
    """onarım enzimleri hasarlı parçayı keser, boşluk yeniden yazılır"""
    lens(36);fon(renk='#4a1a5c');isik(1.15,1.);n=30;R,ad=2.0,.68;BZ=dna(n,R,ad);A1=[o for o in S.collection.objects if o.name.startswith('tup')][0];mt=A1.data.materials[0];bpy.data.objects.remove(A1);om=2*math.pi/(10.5*ad);i0,i1=10,20;pt=lambda z:np.c_[R*np.cos(om*z),R*np.sin(om*z),z];zz=lambda i:(i-n/2)*ad;uc=20*ad/8+n*ad/2
    kok=bpy.data.objects.new('kok',None);S.collection.objects.link(kok);par=bpy.data.objects.new('par',None);S.collection.objects.link(par);par.parent=kok;tup(pt(np.linspace(-uc,zz(i0)-.04,90)),.30,mt,14);tup(pt(np.linspace(zz(i1)+.04,uc,90)),.30,mt,14);esk=tup(pt(np.linspace(zz(i0),zz(i1),60)),.30,mt,14)
    for o in list(S.collection.objects):
        if o.name.startswith(('baz','tup')):o.parent=kok
    esk.parent=par;mT=mat('hata','#ff4a3a','#ffd0a0',.9,.3,ic=.5)
    for i in range(i0,i1):BZ[i][0].parent=par
    for i in(14,15):o=BZ[i][0];o.material_slots[0].link='OBJECT';o.material_slots[0].material=mT;o.location.z+=.12 if i==14 else -.12
    YN=[];my=mat('yeni','#ffd6a0','#ffffff',.9,.2,ic=.35)
    for i in range(i0,i1):o=bpy.data.objects.new('yb',BZ[i][0].data);S.collection.objects.link(o);o.parent=kok;s_=tup(pt(np.linspace(zz(i)-.02,zz(i+1)+.02,9)),.31,my,14,'yt');s_.parent=kok;YN.append((o,s_,BZ[i][0].location.copy() if i not in(14,15) else BZ[i][0].location-Vector((0,0,.12 if i==14 else -.12)),BZ[i][0].rotation_euler.copy()))
    kv,kf=kure(1,5);EN=[ob(mesh('enz',kv*(1+gur(kv+j*7,1.3,.30)+gur(kv+j*3,3.6,.08))[:,None]*[1.75,1.55,1.35],kf,mat('enz%d'%j,r_,'#ffffff',.8,.28,ic=.10,camsi=True,alfa=.62,tane=.35,tolc=1.6))) for j,r_ in enumerate(('#58d0a0','#58d0a0','#ffb35e'))];pm=mesh('parla',*kure(1.2,3),parla_mat('#fff0b0'));PL=[ob(pm) for _ in range(2)];g=np.random.default_rng(3);tz=mesh('tz',*kure(.09,1),mat('tz','#c9a0ff','#ffffff',.8,.3,ic=.8));TZ=[(ob(tz),g.uniform([-9,-3,-14],[9,9,14]),g.uniform(0,6.28,3)) for _ in range(110)];za=(zz(i0)+zz(i1))/2;acO=om*za
    def kare(u,t):
        kok.rotation_euler=(0,0,-math.pi/2-acO+lerp(-.55,.45,u));Rm=Euler(kok.rotation_euler).to_matrix();ds=np.array([math.cos(acO),math.sin(acO),0]);c_=ss(.40,.62,u);par.location=Vector(ds*(7.5*c_**1.3)+np.array([0,0,3.*c_]));par.rotation_euler=(.25*c_,0,.15*c_);par.scale=(1-.999*ss(.56,.66,u),)*3
        g_=ss(.02,.26,u);nw=ss(.62,.92,u)*(i1-i0)
        for j,o in enumerate(EN[:2]):h=pt(np.array([zz(i0) if j==0 else zz(i1)]))[0]*1.25;p=np.array(Rm@Vector(h));o.location=Vector(p+np.array([(-1 if j else 1)*9*(1-g_),-6*(1-g_)-.4,(2 if j else -2)*(1-g_)])+(np.array([(-1 if j else 1)*12.,-2,(6 if j else -6)])*ss(.46,.66,u)));o.rotation_euler=(.3*math.sin(t*2+j),.2*math.sin(t*1.5),t*.3);s=1+.12*math.sin(t*20)*math.exp(-((u-.37)/.03)**2);o.scale=(s,)*3
        for j,o in enumerate(PL):o.location=Rm@Vector(pt(np.array([zz(i0) if j==0 else zz(i1)]))[0]*1.1);o.scale=(1.3*math.exp(-((u-.385)/.02)**2)+1e-4,)*3
        zk=zz(i0)+min(nw,i1-i0)*ad;p=np.array(Rm@Vector(pt(np.array([zk]))[0]*1.2));k3=ss(.52,.64,u);o=EN[2];o.location=Vector(p+np.array([8*(1-k3),-5*(1-k3)-.5,0])+np.array([10.,-2,5])*ss(.92,1.,u));o.rotation_euler=(.2*math.sin(t*3),0,t*.4)
        for i,(o,s_,l,r) in enumerate(YN):q=min(1,max(0,nw-i+.4));o.location=l+Vector((ds*4*(1-q)).tolist());o.rotation_euler=r;o.scale=(q+1e-3,)*3;s_.hide_render=bool(nw<i+.35)
        for o,p_,f_ in TZ:o.location=Vector(p_+.5*np.sin(t*.6+f_))
        kamera(lerp(23,19.5,ss(0,.5,u)),lerp(-.10,.12,u),lerp(.14,.06,u),(0,0,za));anc('enz',EN[1].location);anc('bos',Rm@(par.location+Vector((ds*2.).tolist())+Vector((0,0,za))));anc('yen',Rm@Vector(pt(np.array([zz(14)]))[0]))
    return kare
def v10():
    """melanin tanecikleri çekirdeğin üstünde şemsiye olur"""
    lens(34);fon(renk='#4a1a5c');isik(1.55,1.);g=np.random.default_rng(14);kv,kf=kure(1,5);zm=mat('hz','#ffc9b0','#fff0e4',.9,.18,ic=.05,camsi=True,alfa=.16,tane=.25,tolc=.5);hv=kv*(1+gur(kv,1.2,.10))[:,None]*[10.5,9.,10.];ob(mesh('hz',hv,kf,zm));YA=mat('hz2','#d8806e','#ffd8c8',.6,.35,ic=.05,camsi=True,alfa=.55,tane=.4,tolc=.5)
    for p in((-21,3,-2),(21,4,1),(-19,6,18),(20,7,20),(-1,8,-21),(-20,7,-20),(20,6,-19),(0,12,20)):ob(mesh('hz2',kv*(1+gur(kv+np.array(p),1.2,.12))[:,None]*[10.,8.5,9.6],kf,YA),p)
    cz=-2.2;R=4.3;ck=ob(mesh('cek',kv*R*(1+gur(kv,2.,.05))[:,None],kf,mat('cek','#7a5ad8','#e0d0ff',.85,.25,ic=.08,camsi=True,alfa=.42,tane=.3,tolc=.8)),(0,0,cz));q=np.linspace(0,1,70);P=[]
    for i in range(9):f=g.uniform(0,6.28,3);P.append(np.c_[2.5*np.sin(q*7+f[0])*np.cos(q*3+f[1]),2.5*np.sin(q*6+f[1])*np.sin(q*4+f[2]),cz+2.7*np.sin(q*5+f[2])])
    v,f=tupler(P,.17,7);ob(mesh('kro',v,f,mat('kro','#ffb35e','#fff0d0',.8,.3,ic=.3)));mv,mf=kure(1,3);MM=[mesh('mel',mv*[.62,.36,.36],mf,mat('mel%d'%i,c_,'#e0a070',.5,.28,ic=.05)) for i,c_ in enumerate(('#4a2412','#5e3018','#361a0e'))];ML=[];n=300
    for i in range(n):
        th=math.acos(1-g.random()*.80);a=g.uniform(0,6.28);r=R+.55+1.0*g.random()*math.cos(th);h=np.array([r*math.sin(th)*math.cos(a),r*math.sin(th)*math.sin(a),cz+r*math.cos(th)]);d=g.normal(size=3);d/=np.linalg.norm(d);s=np.array(d*[8.6,7.2,8.2]);s=s if np.linalg.norm(s-[0,0,cz])>5.4 else s*1.35;ML.append((ob(MM[i%3]),s,h,g.random(),g.uniform(0,6.28,3)))
    US=[m_[2] for m_ in ML if m_[2][2]>cz+2.6][:46];I=Isin([p+np.array([0,-.2,.35]) for p in US],MORU,hiz=.60,par='#d9a6ff',pb=.62,yon=(.22,.05,-1),boy=1.8,kal=.13)
    def kare(u,t):
        for o,s,h,f_,r in ML:
            k=ss(.06+f_*.30,.26+f_*.30,u);p=s*(1-k)+h*k;d=p-np.array([0,0,cz]);l=np.linalg.norm(d);p=np.array([0,0,cz])+d*max(1,(R+.5)/l);o.location=Vector(p+.12*np.sin(t*1.3+r));o.rotation_euler=r+(1-k)*t*.6;o.scale=(1.05,)*3
        I.kare(t+1,ss(.30,.50,u));kamera(lerp(46,33,ss(0,.7,u)),lerp(-.26,.24,u),lerp(.10,.22,u),(0,0,lerp(0,-.4,u)));anc('mel',ML[int(np.argmax([m_[2][2]-abs(m_[2][0]-1.5) for m_ in ML]))][0].location);anc('cek',(1.2,-3.6,cz-1.4))
    return kare
# ---------- organ sahneleri (govde.py) ----------
exec(open(os.path.join(_d,'govde.py')).read())
def v11():
    """hipotalamus ısıyı algılar, deri damarları açılır, ter"""
    return govde_sahne([(0,'tam'),(.30,'ust'),(.55,'beyin'),(.70,'beyin'),(1,'ust')],ten=[(0,1.,'#ffb59a'),(.35,2.1,'#ff7a3c'),(1,2.4,'#ff6a3c')],damar={'ten_damar':[(0,.7),(.66,.8),(.88,2.3)]},parla={'hipotalamus':[(.34,0),(.52,1.6)],'beyin':[(.36,0),(.50,.35)],'ten_damar':[(.66,0),(.88,1.)]},nabiz=(1.15,1.6,.6,1),ek=_ter)
def _ter(G,n=420):
    g=np.random.default_rng(3);nn=np.zeros(len(G.vb)*3,np.float32);G.beden.data.vertices.foreach_get('normal',nn);nn=nn.reshape(-1,3);i=np.flatnonzero((nn[:,1]<-.15)&(G.vb[:,2]>20));i=g.choice(i,n,False);p,q=G.vb[i],nn[i];f=g.random(n);r=g.uniform(.16,.42,n);b,F=kure(1,2)
    o=ob(mesh('ter',np.zeros((n*len(b),3)),(F[None]+np.arange(n)[:,None,None]*len(b)).reshape(-1,3),mat('ter','#cfeeff','#ffffff',1.1,.05,ic=.5,camsi=True,alfa=.35)))
    def ek(u,t,g_):k=np.clip((u-.70)/.2*1.6-f*.6,0,1);w=(f+t*.12)%1;c=p+q*.12+np.c_[0*w,0*w,-1.6*w*k];upd(o,(c[:,None]+b[None]*(r*k*(1-w**6))[:,None,None]*[1,1,1.25]).reshape(-1,3))
    return ek
def v12():
    """kan deriye akar, kalp hızlanır, böbreğe giden kan azalır"""
    k='#ff4a3c';return govde_sahne([(0,'govde'),(.34,'kalp'),(.58,'kalp'),(.80,'bobrek_on'),(1,'bobrek_on')],gizle=('mide','bagirsak','karaciger','safra'),ten=[(0,2.3,'#ff6a3c')],damar={'ten_damar':[(0,1.4),(.25,2.4)]},akis=[('kalp',y,k,.0,.24,40) for y in('kol','kol2','bacak','bacak2','yuz')],parla={'ten_damar':[(0,.4),(.2,1)],'kalp':[(.30,0),(.42,.45),(.62,.2)],'bobrek':[(.62,0),(.86,-.9)]},nabiz=(1.3,2.1,.25,.5))
def v13():
    """D vitamini: deri -> karaciğer -> böbrek -> bağırsak kalsiyum"""
    d='#ffe04a';return govde_sahne([(0,'ust'),(.26,'karaciger'),(.42,'karaciger'),(.58,'bobrek'),(.68,'bobrek'),(.88,'karin'),(1,'karin')],ten=[(0,2.4,'#ffc04a'),(.3,1.2,'#ffb59a')],akis=[('gogus','karaciger',d,.0,.28,60),('kol','karaciger',d,.0,.28,60),('karaciger','bobrek','#ffb02a',.36,.56,60),('bobrek','bagirsak','#ff8a2a',.60,.84,60)],parla={'karaciger':[(.22,0),(.32,.7),(.5,0)],'bobrek':[(.46,0),(.58,1.1),(.8,.3)],'bagirsak':[(.76,0),(.92,.5)]},ek=_kals)
def _kals(G):
    A=Akis([[(x,-6.6,z),(x*.6,-3.,z+1),(0,1.5,z+3),(-1.6,2.4,z+8)] for x,z in((-6,16),(5,14),(0,20),(6,22),(-5,24))],'#ffffff',90,.42,.5,1.6)
    return lambda u,t,g:A.kare(t,1. if u>.78 else 0.,.35,bas=min(1,max(0,(u-.78)/.16)),olc=.7)
exec(RUN)
