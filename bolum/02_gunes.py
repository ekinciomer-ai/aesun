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
exec(RUN)
