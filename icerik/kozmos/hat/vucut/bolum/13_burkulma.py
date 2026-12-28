import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
YER['aybilek']=(13.6,-1.5,-74.5)
ROLL=lambda k:(.62*k,.42*k)
def v1():
    """ayak içe döner, ön bağ gerilip yırtılır"""
    lens(34);fon();isik(2.6,1.05);Y=Ayak();hl=ob(mesh('hl',*kure(1,3),parla_mat('#ff6a2a',2.2)));g=np.random.default_rng(2);e=g.uniform(.0,1,70)
    def kare(u,t):
        q=ss(.26,.40,u);q=q+.06*math.exp(-max(0,u-.40)*22)*math.sin((u-.40)*90)*(u>.40);i,c=ROLL(q);kp=np.clip((ss(.34,.50,u)*1.0-e*1.25)/.12,0,1);Y.kare(i,c,.0,0,kp,0,.05*(1-q),0,.55*q*(1-kp));hl.location=Vector(Y.atfl+[0,-.2,0]);hl.scale=(1.7*ss(.34,.38,u)*(1-ss(.40,.52,u))+1e-3,)*3
        k=ss(.44,.86,u);kamera(lerp(72,30,k),lerp(lerp(1.05,.70,ss(0,.4,u)),.12,k),lerp(.10,.06,u),(lerp(3.5,1.6,k),0,lerp(1.,-1.6,k)));anc('atfl',Y.atfl)
    return kare
def v2():
    """üç bağ sırayla parlar"""
    lens(34);fon();isik(2.2,1.05);Y=Ayak(kas=False)
    def kare(u,t):
        w=.05*math.sin(t*1.6);p=.72+.28*math.sin(t*6);Y.kare(w,.06*math.sin(t*1.1),isi_=dict(ptfl=.62*p*ss(.06,.14,u)*(1-ss(.40,.48,u)),cfl=.62*p*ss(.14,.22,u)*(1-ss(.40,.48,u)),atfl=.75*p*ss(.48,.56,u)))
        k=ss(.42,.85,u);kamera(lerp(38,25,k),lerp(-.55,.30,u),lerp(.08,.04,u),(lerp(0,1.2,k),-1,lerp(-1.8,-1.6,k)));[anc(x,getattr(Y,x)) for x in('ptfl','cfl','atfl')]
    return kare
def v3():
    """yan kaslar geç kasılır"""
    lens(34);fon();isik(2.6,1.05);Y=Ayak();g=np.random.default_rng(4);e=g.uniform(0,1,70);n=90;T_=Toplu(n,parla_mat('#ffe04a',2.4),2);f=g.random(n)
    P=_yolk([(-1.4,-1.2,33),(-2.0,-2.4,27),(-2.6,-4.6,21.5)],160)
    def kare(u,t):
        q=ss(.10,.34,u);ka=ss(.60,.72,u);i,c=ROLL(q*(1-.35*ss(.66,.9,u)));kp=np.clip((ss(.24,.42,u)-e*1.3)/.12,0,1);Y.kare(i,c,.12*ss(.5,1,u),0,kp,0,0,ka,.5*q*(1-ss(.4,.6,u)));w=(f*.9+t*.7)%1;p=P[(w*159).astype(int)]+g_*.18;b=ss(.46,.62,u);T_.kare(p,.26*np.sin(w*math.pi)*(w<b*1.05)*(u>.46)+1e-4)
        kamera(lerp(66,58,u),lerp(.55,.05,u),lerp(.05,.08,u),(1.5,0,lerp(8.5,10.5,u)));anc('kas',Y.kp)
    g_=g.normal(0,1,(n,3));return kare
def v4():
    """üç derece yan yana: mikro, kısmi, tam"""
    lens(34);fon(renk='#5a1024');isik(2.0,1.08);dip(200,7.,s=1.);BB=[Bag(130,1.25,.55,.10,5+i,K=26,sac=.05 if i==2 else .09,ns=7) for i in range(3)];g=np.random.default_rng(3);e=[g.uniform(0,1,130) for _ in range(3)];km=et('kem','#f2e4ca','#d8bc94','#fffaf0',.5,.36,ic=.10,lek=.45,tb=.3,to=1.2);kv,kf=kure(1,5);X=(-4.6,0,4.6)
    for x in X:
        for s in(1,-1):v=kv*[2.15,2.2,1.9];v=v*(1+gur(kv+x+s,1.3,.10))[:,None];ob(mesh('kb',v,kf,km),(x,.6,s*8.2))
    ka=Toplu(120,mat('kd','#c01424','#ff9a88',.7,.25,ic=.12),2);kp_=np.c_[g.uniform(-1.5,1.5,120)+4.6,g.uniform(-2.4,-.8,120),g.normal(0,1.1,120)];kf_=g.random(120)
    def kare(u,t):
        A=(ss(.04,.16,u),ss(.26,.40,u),ss(.54,.64,u))
        for i,(b,x) in enumerate(zip(BB,X)):
            a=A[i];ger=.25*ss(0,.5,a);k=np.clip((a-e[i]*1.1)/.1,0,1)*([.10,.42,1.01][i]>e[i]) if i<2 else np.clip((a*1.15-e[i]*1.)/.12,0,1);cek=(.10,.42,.62)[i];b.kare((x,-.6,6.9),(x,-.6,-6.9),(1,0,0),k,.10*(1-a),.40*a*(1-k)*(1-.7*ss(.7,1,u)),cek)
        s=ss(.62,.8,u);ka.kare(kp_+np.c_[0*kf_,0*kf_,-1.2*((kf_+t*.2)%1)],.20*s*np.sin(((kf_+t*.2)%1)*math.pi)+1e-4);kamera(lerp(37,40,u),lerp(-.20,.20,u),lerp(.08,.02,u),(0,0,.6))
        for i,x in enumerate(X):anc('b%d'%(i+1),(x,-1.6,5.2))
    return kare
def v8():
    """kolajen lifleri: dalgalı, sonra düz, sonra kopar"""
    lens(34);fon(renk='#5a1024');isik(1.9,1.08);dip(180,9.,renk=('#b0444c','#8c2c38'));g=np.random.default_rng(6);n=110;B=Bag(n,5.4,1.25,.30,11,('#fbeedd','#e6b8a4'),K=110,sac=.075,ns=9);e=g.uniform(0,1,n);on=np.argsort(-B.t)[:0];e[B.t<np.quantile(B.t,.35)]*=.55
    kv,kf=kure(1,4);cm=mat('fb','#58d8c8','#eafffa',1.,.18,ic=.16,camsi=True,alfa=.42,tane=.2,tolc=1.4);cn=mat('fc','#1a6a8a','#c8f4ff',.7,.3,ic=.2);HC=[(ob(mesh('fb',kv*[.42,.26,1.9]*(1+gur(kv+i,1.4,.12))[:,None],kf,cm)),ob(mesh('fc',kv*[.24,.2,.62],kf,cn)),x,z) for i,(x,z) in enumerate(((-3.1,5.2),(1.6,2.4),(-.9,-4.6),(3.5,-6.6)))];P0=Toplu(160,parla_mat('#ffb060',2.),2);pi=g.integers(0,n,160);pf=g.random(160);pd=g.normal(0,1,(160,3))
    def kare(u,t):
        d=1.75*(1-ss(.14,.44,u))+.05*math.sin(t*2)*(1-ss(.1,.4,u));k=np.clip((ss(.50,1.,u)*.72-e)/.06,0,1);ge=ss(.20,.55,u);L=17+1.6*ge+.12*math.sin(t*23)*ss(.45,.6,u);B.kare((0,0,L),(0,0,-L),(1,0,0),k,d,.42*ss(.36,.56,u)*(1-k)*(.8+.2*math.sin(t*8)),.36,62.)
        for (o,c,x,z) in HC:o.location=Vector((x+.2*d*math.sin(z),-1.75,z*(1+.05*ge)));c.location=o.location+Vector((0,-.12,0));o.scale=(1,1,1+.25*ge);c.scale=(1,1,1+.15*ge)
        q=np.clip((ss(.50,1.,u)*.72-e[pi]),0,1)*9;y=np.clip(q,0,1);c0=np.c_[B.w[pi],B.t[pi]*0-1.2,L-2*L*B.sc[pi]];P0.kare(c0+pd*y[:,None]*1.5,.17*np.sin(y*math.pi)+1e-4)
        kamera(lerp(30,38,ss(.35,.9,u)),lerp(-.26,.20,u),lerp(.10,.03,u),(0,0,0));anc('lif',(-1.6,-1.5,1.5));j=int(np.argmin(e+.02*np.abs(B.w-1.5)+(B.t>0)*.5));anc('kop',(B.w[j],-1.6,L-2*L*B.sc[j]))
    return kare
def v5():
    """yırtılan damarlardan kan ve sıvı sızar, bilek şişer"""
    lens(34);fon();isik(2.3,1.05);Y=Ayak(kas=False);g=np.random.default_rng(8);am,tm=AT(),TO();Y.kare(0,0);YL=[]
    for r,m,p in((.20,am,[(-2.6,-3.2,20),(-2.2,-3.6,8),(-.2,-3.95,2.),(1.6,-3.4,-1.),(4.2,-2.6,-2.6),(8.4,-1.6,-3.2),(12.5,-1.,-4.9)]),(.24,tm,[(1.4,-3.6,20),(1.2,-3.8,8),(1.2,-3.5,2.4),(3.2,-3.,-.6),(6.6,-2.6,-2.2),(11,-2.4,-4.4)]),(.13,am,[(-.2,-3.95,2.),(-1.8,-4.,.4),(-2.6,-3.6,-2.6),(-1.6,-3.2,-4.6)]),(.12,tm,[(1.2,-3.5,2.4),(.2,-4.2,.2),(.4,-3.9,-2.6),(1.8,-3.2,-5.)])):y=_yolk(p,120);tek(y,r,'dm',m,10);YL.append(y)
    n=420;AL_=Toplu(n,mat('kn','#d01c28','#ffb0a0',.8,.22,ic=.22),2);SV=Toplu(300,mat('sv','#ffd070','#fff6dc',.9,.2,ic=.45),2);ka=np.array([YL[0][66],YL[2][36],YL[3][44]]);o1=ka[g.integers(0,3,n)];d1=g.normal(0,1,(n,3))*[2.3,.5,1.9]+[.3,-.35,-1.1];f1=g.random(n);o2=np.array([YL[i][j] for i,j in zip(g.integers(0,4,300),g.integers(40,100,300))]);d2=g.normal(0,1,(300,3))*[1.5,.4,1.5]+[0,-.3,0];f2=g.random(300)
    e=g.uniform(0,1,70)
    def kare(u,t):
        s=ss(.38,.92,u);Y.kare(0,0,s,ss(.55,.98,u),np.clip(1.2-e*.9,0,1))
        q=(f1+t*.16)%1;a=ss(.02,.30,u);AL_.kare(o1+d1*(1+.6*s)*(1-(1-q)**2)[:,None]+[0,-1.1*s,0],.19*np.minimum(1,q*9)*np.minimum(1,(1-q)*5)*(f1*.99<a)+1e-4);q=(f2+t*.22)%1;a=ss(.22,.46,u);SV.kare(o2+d2*(1+.8*s)*(1-(1-q)**2)[:,None]+[0,-.9*s,0],.15*np.minimum(1,q*9)*np.minimum(1,(1-q)*5)*(f2*.99<a)+1e-4)
        kamera(lerp(25,44,ss(.30,.85,u)),lerp(-.28,.22,u),lerp(.08,.06,u),(lerp(.6,1.8,u),-1,lerp(-1.2,-.2,u)));anc('dam',(.6,-4.2,-.6));anc('sis',(1.0,-5.6,-1.6))
    return kare
def v9():
    """onarım hücreleri boşluğa yeni kolajen örer; lifler zamanla hizalanır"""
    lens(34);fon(renk='#4a1028');isik(1.9,1.06);dip(180,8.,renk=('#b0444c','#8c2c38'));g=np.random.default_rng(12);B=Bag(130,3.2,.95,.17,21,K=44,sac=.05,ns=8);ek=np.clip(1.05-.15*g.random(130),0,1);n=240;K=26;q=np.linspace(0,1,K);x=g.uniform(-3.3,3.3,n);y=g.uniform(-1.5,.6,n);z=g.uniform(-4.2,4.2,n);a=g.uniform(-1.4,1.4,n);L=g.uniform(3.5,7,n);ph=g.uniform(0,6.28,(n,2))
    dag=np.stack([x[:,None]*.9+(q-.5)*L[:,None]*np.sin(a)[:,None]+.35*np.sin(q*7+ph[:,:1]),y[:,None]+.25*np.sin(q*6+ph[:,1:]),z[:,None]+(q-.5)*L[:,None]*np.cos(a)[:,None]],-1);Lz=g.uniform(6.,8.5,n);duz=np.stack([x[:,None]+.10*np.sin(q*9+ph[:,:1]),y[:,None]+.08*np.sin(q*8+ph[:,1:]),z[:,None]*.25+(q-.5)*2*Lz[:,None]],-1)
    v,f=boru(dag,.09,7);k=np.repeat(g.random(n),K*7)[:,None];yo=ob(mesh('yk',v,f,akim_kat(vet('#ffffff',.6,.28,.10,.08,2.,.8),1.,('#4a2a00','#ffb030','#fff0c0')),col=C('#ffe6b8')*(1-k)+C('#f2b98e')*k));akim_ac(yo);dg=g.random(n)
    kv,kf=kure(1,4);cm=mat('fb','#58d8c8','#eafffa',1.,.18,ic=.18,camsi=True,alfa=.46,tane=.2,tolc=1.4);cn=mesh('fc',kv*[.34,.26,.62],kf,mat('fc','#1a6a8a','#c8f4ff',.7,.3,ic=.2));HC=[]
    for i in range(15):
        b=kv*[.62,.42,1.15];uz=np.abs(kv[:,2])**5;b[:,2]*=1+1.1*uz;b=b*(1+gur(kv+i*3,1.5,.16))[:,None];HC.append((ob(mesh('fb',b,kf,cm)),ob(cn),g.uniform([-3.2,-3.,-3.6],[3.2,-2.,3.6]),g.random(),g.uniform(-.9,.9),g.choice([-1,1])))
    kd=Toplu(150,mat('kd','#a01424','#ff9a88',.6,.25,ic=.1),2);kp=np.c_[g.uniform(-3,3,150),g.uniform(-1.6,.8,150),g.uniform(-3.4,3.4,150)];kf_=g.random(150)
    def kare(u,t):
        B.kare((0,0,16),(0,0,-16),(1,0,0),ek,.12,0,.36);h=ss(.46,.92,u);w=np.clip((ss(.06,.50,u)*1.15-dg)/.15,0,1);P=dag*(1-h)+duz*h;m=P[:,K//2][:,None];P=m+(P-m)*(w[:,None,None]*.999+.001);upd(yo,boru(P,(.02+.075*w+.055*h*w)[:,None],7)[0]);akim_yaz(yo,np.repeat(.30*np.exp(-((w-.6)/.3)**2)*(w<.99)+.16*h*(.5+.5*np.sin(t*5+dg*9)),K*7))
        for o,c,p,f_,a_,s in HC:
            k=ss(f_*.18,f_*.18+.14,u);r=a_*(1-h)+.12*a_*h;y_=np.array(p)+[.5*math.sin(t*.8+f_*9)+s*7*(1-k),0,.7*math.cos(t*.7+f_*7)];o.location=c.location=Vector(y_);c.location=c.location+Vector((0,-.10,0));o.rotation_euler=c.rotation_euler=(0,r,0);z_=(1-.35*h)*(k+1e-3);o.scale=c.scale=(z_,z_,z_*(1+.2*h))
        q_=1-ss(.05,.45,u);kd.kare(kp,.24*(kf_<q_)*(1+.1*np.sin(t*3+kf_*9))+1e-4);kamera(lerp(24,33,ss(.1,.9,u)),lerp(-.28,.22,u),lerp(.10,.03,u),(0,0,0));j=min(range(15),key=lambda i:abs(HC[i][2][0]+1.)+abs(HC[i][2][2]-1.));anc('fib',HC[j][0].location);anc('lif',(1.4,-1.5,-.8))
    return kare
def sargi(v,k):
    """bilek sargısı: sarmal kordinat; döner (ön uca göre örtü, şerit deseni)"""
    a=np.arctan2(v[:,1]-.1,v[:,0]+.4)/(2*math.pi);z=v[:,2]-.55*np.maximum(v[:,0]-1.,0)*-1.;s=(8.6-z)/2.1+a;on=lerp(-.6,6.7,k);m=ss_(on-s,-.05,.05)*(s>-.1)*(z>-4.6);y=(s%1);return m,.80+.20*np.minimum(1,np.minimum(y,1-y)*7)
def v6():
    """buz, sargı, sonra hareket"""
    lens(34);fon(renk='#4a1420');isik(2.6,1.05);Y=Ayak(kas=False,bag=False);g=np.random.default_rng(3);kv,kf=kure(1,5);hv=kv*[4.4,1.7,3.6]/np.maximum(np.max(np.abs(kv),1,keepdims=True)**.35,.1);hv=hv*(1+gur(kv,1.6,.10))[:,None];hv[:,1]+=.10*((hv[:,0])**2)*.55;bz=ob(mesh('tor',hv,kf,mat('tor','#7cc8ff','#ffffff',1.1,.10,ic=.16,camsi=True,alfa=.34,tane=.3,tolc=.8)));bz.data.materials[0].node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;m=buz_mat(.62,.35);KB=[]
    c=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],float);cf=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)];cm=mesh('kup',c*.62,cf,m,smooth=False)
    for p in sec(26,((-3.2,3.2),(-.7,.9),(-2.5,2.5)),1.15,lambda p:(p[0]/3.6)**2+(p[2]/2.8)**2<1):o=ob(cm,p,g.uniform(0,6.28,3));o.parent=bz;KB.append(o)
    SG=Toplu(110,parla_mat('#8fdcff',1.8),2);sp=g.normal(0,1,(110,3))*[2.2,.5,1.9]+[.4,-3.4,-1.2];sf=g.random(110);bej=C('#f1e2c8')
    def kare(u,t):
        h=ss(.50,.60,u);uc=h*.36*math.sin((u-.50)*math.pi*2*2.6);k=ss(.26,.50,u);sis=.62*(1-ss(.1,1,u)*.7)
        def boya(v,c,z):
            Q=(v-Y.PIV)@Y.M+Y.PIV;w=np.where((v[:,2]<1.)[:,None],Q,v);m_,y=sargi(w,k);m_=m_[:,None];return c*(1-m_)+bej*y[:,None]*m_,np.maximum(z,m_[:,0])
        Y.kare(0,uc,sis,.75*(1-ss(.2,1,u)*.8),boya=boya if k>0 else None);b=ss(.0,.12,u);bz.location=Vector((lerp(5,.8,b),lerp(-22,-6.9,b)-22*ss(.22,.32,u),lerp(1,-1.1,b)));bz.rotation_euler=(.05*math.sin(t*2),.12*math.sin(t*1.3),.05);bz.hide_render=bool(u>.33)
        for o in KB:o.hide_render=bool(u>.33)
        q=(sf+t*.4)%1;SG.kare(sp+np.c_[0*q,-1.*q,0*q],.20*np.sin(q*math.pi)*ss(.08,.14,u)*(1-ss(.22,.30,u))+1e-4);kamera(lerp(46,66,ss(.2,.62,u)),lerp(-.16,.34,u),lerp(.10,.08,u),(lerp(1.,3.6,ss(.3,.7,u)),0,lerp(-.6,1.8,ss(.3,.7,u))));anc('buz',bz.location+Vector((0,-1.6,1)))
    return kare
def v7():
    """kırık çizgisi; sonra soğuyan, rengi değişen ayak"""
    lens(34);fon();isik(2.5,1.05);Y=Ayak(kas=False);g=np.random.default_rng(5);a=np.linspace(-math.pi*.98,.02,60);zz=1.1+.35*np.cos(a)+np.interp(np.linspace(0,1,60),np.linspace(0,1,15),g.normal(0,.22,15));P=np.c_[-1.05+1.02*np.cos(a),-2.88+.98*np.sin(a),zz];cr=tek(P,.10,'kr',mat('kr','#ff2a1c','#ffd0b0',.8,.3,ic=1.2),8);ko=tek(P+[0,.02,0],.17,'kr2',mat('kr2','#3a0a10',None,.1,.6,ic=.0),8);hl=[ob(mesh('hh',*boru([np.c_[np.cos(np.linspace(0,6.3,70)),0*np.linspace(0,6.3,70),np.sin(np.linspace(0,6.3,70))]],.05,8),mat('hh','#ff5a3c','#ffffff',.5,.3,ic=1.4)),(-1.05,-4.2,1.1)) for _ in range(3)];mv=C('#7f93b8')
    def kare(u,t):
        s=ss(.50,.80,u)
        def boya(v,c,z):k=(s*ss_(v[:,2],3.5,-1.)*.9)[:,None];return c*(1-k)+mv*k*(.9+.1*np.sin(v[:,:1]*2)),np.maximum(z,k[:,0]*.80)
        Y.kare(0,.05*math.sin(t),.35,.35*(1-s),0,boya=boya);k=ss(.05,.12,u);cr.scale=ko.scale=(1,1,1);cr.hide_render=ko.hide_render=bool(k<.5)
        for i,o in enumerate(hl):q=(t*.7+i/3)%1;w=k*(1-ss(.44,.54,u));o.scale=((.9+3.2*q)*w*(1-ss(.7,1,q))+1e-3,)*3;o.hide_render=bool(w<.02)
        z=ss(.40,.80,u);kamera(lerp(26,66,z),lerp(-.30,.42,u),lerp(.08,.12,u),(lerp(-.6,3.4,z),-1,lerp(1.0,.8,z)));anc('kem',(-1.05,-3.9,1.1))
    return kare
AYK=(62,.42,.03,(12,0,-70))
def v11():
    """acı bilekten beyne; konum bilgisi bulanır"""
    return govde_sahne([(0,AYK),(.10,AYK),(.36,(176,-.12,.03,(4,0,30))),(.54,'beyin'),(.74,'beyin'),(1,(56,-.30,.08,(0,0,80)))],yara='aybilek',sinyal=[('aybilek',.02,.50)],parla={'omurilik':[(.20,0),(.32,.9),(.6,.3)],'beyin':[(.46,0),(.56,1),(.8,.45),(1,.8)]})
def v12():
    """sempatik uyarı -> kalp; ilik -> nötrofil -> bilek"""
    w='#d8ecff';return govde_sahne([(0,'ust'),(.14,'kalp'),(.36,'kalp'),(.56,(92,.45,.03,(7,0,-10))),(.68,(92,.40,.03,(7,0,-12))),(.88,(86,.42,.03,(11,0,-62))),(1,AYK)],yara='aybilek',sinyal=[('beyin>kalp',.0,.15)],akis=[('kalp','aybilek',w,.50,.86,150)],parla={'beyin':[(0,.8),(.15,.2)],'kalp':[(.10,0),(.2,.8),(.45,.3)],'ilik':[(.44,0),(.56,1.5),(1,.8)]},nabiz=(1.15,2.2,.08,.24),nefes=(.25,.4,.1,.3),damar={'atar':[(.1,1.),(.3,.86)]})
def v13():
    """haberci -> karaciğer; ibuprofen -> böbrek kan akışı"""
    return govde_sahne([(0,(150,.10,.03,(5,0,-20))),(.10,(150,.10,.03,(5,0,-14))),(.32,'karaciger'),(.48,'karaciger'),(.70,'bobrek'),(1,(52,.36,.05,(0,3,33)))],yara='aybilek',yarak=[(0,1),(.3,1),(.4,0)],akis=[('aybilek','karaciger','#ffd24a',.0,.28,110),('karaciger','aybilek','#7fe0a8',.34,.56,60),('mide','bobrek','#ffffff',.56,.76,70),('mide','bobrek2','#ffffff',.56,.76,70)],parla={'karaciger':[(.20,0),(.32,1.),(.55,.3)],'bobrek':[(.58,0),(.72,.8),(1,-.25)]},damar={'atar':[(.70,1.),(.92,.72)]})
exec(RUN)
