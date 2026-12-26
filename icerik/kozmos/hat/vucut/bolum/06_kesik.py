import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
def trombosit(r=.3,n=4):
    """dikensi uzantılı trombosit ağları"""
    m=mat('trb','#e9c6ff','#ffffff',.8,.28,ic=.16,tane=.2,tolc=2.);O=[];g=np.random.default_rng(3);v,f=kure(1,3)
    for i in range(n):
        d=g.normal(size=(9,3));d/=np.linalg.norm(d,axis=1)[:,None];h=np.max(np.exp(((v@d.T)-1)*26),1);w=v*[1,1,.62]*(1+gur(v+i*4,1.6,.18))[:,None]+v*(h*.95)[:,None];O.append(mesh('trb',w*r,f,m))
    return O
def akyuvar(r,renk='#cfe3ff',c0='#4f63c8',tohum=1,alfa=.55):
    """savunma hücresi: saydam gövde + loblu çekirdek; döner (gövde, taban köşeler, çekirdekler)"""
    v,f=kure(1,5);g=gur(v+tohum*5,1.3,.22)+gur(v+tohum*9,3.4,.07);w=v*(1+g)[:,None]*r;o=ob(mesh('aky',w,f,mat('aky',renk,'#ffffff',.85,.25,ic=.08,camsi=True,alfa=alfa,tane=.35,tolc=2./r)));cm=mesh('akc',*kure(r*.30,3),mat('akc',c0,'#d6e0ff',.6,.3,ic=.14));C_=[ob(cm) for _ in range(4)]
    gr=mesh('grn',*kure(r*.045,1),mat('grn','#ffd7f0','#ffffff',.6,.3,ic=.3));g=np.random.default_rng(tohum);G_=[(ob(gr),g.normal(size=3)*r*.36) for _ in range(34)];return o,w,C_,G_
def aky_kare(A_,p,t,r,uz=(0,0,0),k=0.):
    """uz: uzanma yönü (birim), k: uzanma"""
    o,w,C_,G_=A_;d=np.array(uz,float);s=w@d/r;upd(o,w*(1+.05*np.sin(w[:,[1,2,0]]*3/r+t*2.2))+d*(np.maximum(s,0)**2.2*r*k)[:,None]);o.location=p
    for i,c_ in enumerate(C_):a=i*1.35+.4*math.sin(t*.7);c_.location=Vector(np.array(p)+[r*.36*math.cos(a),-r*.30+.05*r*math.sin(t+i),r*.34*math.sin(a)])
    for c_,q in G_:c_.location=Vector(np.array(p)+q*[1,1,1]+.05*r*np.sin(t*1.5+q*9)-[0,.2*r,0])
def dip(n=260,y=4.,renk=('#c9584e','#a83a40'),ard='#7a1c28',s=1.,seed=4):
    """yara içi arka doku"""
    g=np.random.default_rng(seed);q=np.linspace(0,1,16);p0=g.uniform([-24*s,y,-20*s],[14*s,y+6*s,20*s],(n,3));an=g.normal(0,.55,n);L_=g.uniform(8,17,n)*s;P=np.stack([p0[:,:1]+q*L_[:,None]*np.cos(an)[:,None],p0[:,1:2]+.5*s*np.sin(q*6+an[:,None]*9),p0[:,2:]+q*L_[:,None]*np.sin(an)[:,None]+.5*s*np.sin(q*8+an[:,None]*20)],-1);v,f=tupler(P,g.uniform(.12,.40,(n,1))*s,7);ob(mesh('ko',v,f,et('ko','#e39a8c',renk[0],'#ffe8dc',.5,.35,ic=.05,lek=.4/s,tb=.2,to=2.2/s)));k=44*s;ob(mesh('ard',[(-k,y+7*s,-k),(k,y+7*s,-k),(k,y+7*s,k),(-k,y+7*s,k)],[(0,1,2,3)],et('ard',ard,'#4e101c','#ff9a88',.2,.5,ic=.05,lek=.3/s,tb=.5,to=.6/s)))
def kanlar(n,D,gen,tohum=2,r=.30):
    """yarık içinde yükselen alyuvarlar"""
    g=np.random.default_rng(tohum);me=ALY(r);return [(ob(me),g.uniform(-.85,.85),g.random(),g.uniform(-.9,0),g.uniform(0,6.28,3),g.uniform(.7,1.2)) for _ in range(n)]
def v1():
    """kâğıt keser, kan dolar, kesik kapanır (hızlandırılmış)"""
    lens(34);fon();isik(2.0,1.);b0=Blok(kil=False);b0.kur(lambda v:v);b=Blok(kil=False);Y=Yarik(b);D_=Dolgu(Y);R_=kanlar(260,6.2,1.7)
    n=40;y=np.linspace(-9,13,n);z=np.linspace(0,26,n);YY,ZZ=np.meshgrid(y,z,indexing='ij');kv=np.c_[(.35*np.sin(YY*.25)+.25*np.sin(ZZ*.22)).ravel()*np.clip(ZZ.ravel()/5,0,1),YY.ravel(),ZZ.ravel()];kg=ob(mesh('kagit',np.r_[kv-[.05,0,0],kv+[.05,0,0]],np.r_[izgara(n,n),izgara(n,n)[:,::-1]+n*n],mat('kagit','#fbf7ee','#ffffff',.3,.7,ic=.16,tane=.1,tolc=3.)))
    def kare(u,t):
        i=ss(.02,.12,u);c_=ss(.14,.26,u);kg.location=(0,lerp(5,-3,ss(.04,.24,u)),lerp(12,-4.6,i)+26*c_);kg.rotation_euler=(.10-.2*i,0,0);kg.hide_render=bool(c_>.99);a=ss(.07,.24,u);kp=ss(.60,.93,u);gen=2.3*a*(1-kp)+.02
        tam=bool(u<.072 or kp>.985)
        for q_ in b0.p:q_.o.hide_render=not tam
        for q_ in b.p:q_.o.hide_render=tam
        Y.kur(gen);dl=ss(.26,.46,u);D_.o.hide_render=bool(dl<.02 or kp>.97);D_.kur(gen,lerp(-5.6,.12,dl))
        for o,q,f,y_,r,s in R_:
            k=ss(.20+f*.22,.34+f*.22,u);z=lerp(-5.8,-.1+.4*f,k)*(1 if f<.8 else .7);w=float(Y.w(np.array([min(z,0)]),gen)[0]);o.location=(q*w,-.35+y_*.3,z);o.rotation_euler=r+t*(1-k)*2;o.scale=(s*min(1,k*5)*(1-ss(.62,.86,u))+1e-3,)*3
        kamera(lerp(56,42,ss(.05,.9,u)),lerp(-.34,.20,u),lerp(.34,.24,u),(0,1.5,lerp(1.2,-2.,ss(.1,.8,u))));anc('kes',(1.2*gen+.4,-.2,-1.2))
    return kare
def v2():
    """kesik damar kasılır, trombositler tıkaç kurar"""
    lens(34);fon();isik(1.5,1.05);dip();g=np.random.default_rng(7);nx,na=150,72;s=np.linspace(0,1,nx);a=np.linspace(0,2*math.pi,na,endpoint=False);S_,A_=np.meshgrid(s,a,indexing='ij');x0,x1=-22.,2.6;N_=gur(np.c_[(S_*24).ravel(),(3*np.cos(A_)).ravel(),(3*np.sin(A_)).ravel()],.55,1.).reshape(S_.shape);yir=.9*np.sin(A_*3+.5)+.5*np.sin(A_*7)
    di=ob(mesh('dd',np.zeros((nx*na,3)),izgara(nx,na,True),mat('dd','#ee4a50','#ffc4b4',.9,.22,ic=.10,camsi=True,alfa=.22,tane=.35,tolc=1.1)));ic=ob(mesh('di',np.zeros((nx*na,3)),izgara(nx,na,True)[:,::-1].copy(),mat('di','#ff8a80','#ffd8cc',.7,.25,ic=.08,camsi=True,alfa=.12)));agz=ob(mesh('ag',np.zeros((na*8,3)),izgara(8,na,True),et('ag','#ffb09a','#e8685e','#ffe6da',.4,.3,ic=.14,lek=.8,tb=.3)))
    al=al_mesh(1.25);AL=[(ob(al),g.random(),g.random()**.5,g.uniform(0,6.28),g.uniform(0,6.28,3),g.normal(0,1,3)) for _ in range(110)];TM=trombosit(.62);n=230;TR=[]
    for i in range(n):
        q=i/n;an=g.uniform(0,6.28);r=(1-q**.8)*g.uniform(.86,1.08)*3.1 if i<n*.8 else g.random()*3.;p=np.array([x1+.5+g.normal(0,.40)+.9*(1-r/3.1),r*math.cos(an),r*math.sin(an)]);TR.append((ob(TM[i%4]),p,q,g.normal(0,1,3),g.uniform(0,6.28,3),g.uniform(.8,1.25)))
    def kare(u,t):
        kas=ss(.04,.30,u);R=lambda s:4.0*(1-.26*kas*np.exp(-((1-s)/.16)**2))+.10*np.sin(t*5)*(1-kas)
        def yz(dr,ge=0):r=(R(S_)+dr+.22*N_);x=x0+(x1-x0+yir*.75)*S_;return np.stack([x,r*np.cos(A_),r*np.sin(A_)+1.2*np.sin((x-x1)*.12)],-1)
        d_,i_=yz(0),yz(-.62);upd(di,d_.reshape(-1,3));upd(ic,i_.reshape(-1,3));w=np.linspace(0,1,8)[:,None,None];h=i_[-1][None]*(1-w)+d_[-1][None]*w+np.array([.25,0,0])*np.sin(w*math.pi);upd(agz,h.reshape(-1,3))
        ak=1-ss(.50,.80,u)
        for o,f,r,b_,rr,e in AL:
            q=(f+t*.30)%1;x=lerp(x0,x1+13,q);dis=max(0,x-x1);gor=1 if dis<=0 else ak*(1-dis/13)**.5;rr_=r*(2.35-.75*kas*math.exp(-((x-x1)/4)**2))
            if x>x1-5 and ak<.98:gor*=min(1,ak+max(0,(x1-.8-x)/2.2)) if dis<=0 else ak
            o.location=(x,rr_*math.cos(b_)+e[1]*dis*.28-.1*dis,rr_*math.sin(b_)+1.2*math.sin(min(0,x-x1)*.12)+e[2]*dis*.30);o.rotation_euler=rr+t*2;o.scale=(max(0,gor)+1e-3,)*3
        for o,p,q,e,rr,s in TR:k=ss(.20+q*.52,.34+q*.52,u);b0=np.array([x1-9*abs(e[0]) if e[2]>0 else x1+9,e[1]*1.6-(0 if e[2]>0 else 7),e[2]*1.8]);o.location=Vector(b0*(1-k)+p*k+.05*np.sin(t*3+q*40));o.rotation_euler=rr+(1-k)*5;o.scale=(s*min(1,k*8)+1e-3,)*3
        kamera(lerp(38,31,ss(.1,.9,u)),lerp(.62,.42,u),lerp(.10,.16,u),(lerp(0,1.2,u),0,.2));anc('tr',(x1+1.4,-1.4,1.6))
    return kare
def v3():
    """fibrin ağı örülür, alyuvarlar takılır"""
    lens(36);fon();isik(1.6,1.);dip(150,9.);g=np.random.default_rng(5)
    dg=np.array(sec(120,((-13,13),(-5,6),(-17,17)),2.9));T_=cKDTree(dg);E_=set()
    for i,p in enumerate(dg):
        for j in T_.query(p,k=5)[1][1:]:E_.add((min(i,j),max(i,j)))
    E_=np.array(sorted(E_));K=18;w=np.linspace(0,1,K)[None,:,None];A_,B_=dg[E_[:,0]][:,None],dg[E_[:,1]][:,None];ph=g.uniform(0,6.28,(len(E_),1,3));P=[]
    for k in range(3):P.append(A_*(1-w)+B_*w+np.sin(w*math.pi)*(.30*np.sin(w*5+ph+k*2.1)+.10*np.sin(w*13+ph*2+k)))
    P=np.concatenate(P);n=len(P);v,f=tupler(P,g.uniform(.05,.13,(n,1)),6);nv=K*6;bas=np.repeat(P[:,:1],nv,1).reshape(-1,3);wv=np.repeat(np.linspace(0,1,K),6)[None].repeat(n,0).ravel();ge=np.tile(np.clip((dg[E_[:,0]][:,2]+17)/34*.6+g.random(len(E_))*.4,0,1),3).repeat(nv);fb=ob(mesh('fib',v,f,mat('fib','#ffe7a8','#ffffff',.8,.3,ic=.24)));dgm=mesh('dg',*kure(.20,2),mat('dgm','#fff0c0','#ffffff',.8,.3,ic=.3));DG=[ob(dgm,p) for p in dg]
    al=al_mesh(1.55);AL=[];yr=np.array(sec(95,((-12,12),(-5,5),(-16,16)),2.5))
    for i,p in enumerate(yr):AL.append((ob(al),p,g.random(),g.uniform(0,6.28,3),g.uniform(.85,1.1)))
    TM=trombosit(.7);TR=[(ob(TM[i%4],p,g.uniform(0,6.28,3)),g.random()) for i,p in enumerate(dg[::4])]
    def kare(u,t):
        s=np.clip((ss(.03,.60,u)*1.5-ge)/.5,0,1);top=np.minimum(wv,s);i=top*(K-1);i0=np.minimum(i.astype(int),K-2);fr=(i-i0)[:,None];m_=np.repeat(np.arange(n),nv);mer=P[m_,i0]*(1-fr)+P[m_,i0+1]*fr;mr=np.repeat(P,6,1).reshape(-1,3);ince=np.clip(s*8,0,1)[:,None];sal=.10*np.sin(t*1.6+mer*.35);upd(fb,mer+(v-mr)*ince*(wv<=s+.06)[:,None]+sal)
        for o,p in zip(DG,dg):o.location=Vector(p+.10*np.sin(t*1.6+p*.35));o.scale=(ss(.02,.35,u)+1e-3,)*3
        for o,p,f_,r,s_ in AL:
            k=ss(.06+f_*.42,.40+f_*.42,u);h=(1-k)**1.6;o.location=Vector(p+np.array([-34*h,-2*h,3*math.sin(h*4+f_*6)])+.10*np.sin(t*1.6+p*.35));o.rotation_euler=r+h*7;o.scale=(s_,)*3
        for o,f_ in TR:o.scale=(1+.06*math.sin(t*3+f_*9),)*3
        kamera(lerp(43,33,u),lerp(-.36,.30,u),lerp(-.08,.14,u),(0,0,0));anc('fib',(2.5,-4.5,2.5))
    return kare
def bakteri(n,r=.34,L=1.0):
    a=np.linspace(0,2*math.pi,14,endpoint=False);q=np.linspace(-math.pi/2,math.pi/2,9);pr=[(r*math.cos(x),-L/2+r*math.sin(x)) for x in q[:5]]+[(r*math.cos(x),L/2+r*math.sin(x)) for x in q[4:]];v=np.array([(max(x,1e-3)*math.cos(b),max(x,1e-3)*math.sin(b),z) for x,z in pr for b in a]);m=mat('bak','#58d06a','#e4ffd8',.8,.3,ic=.14,tane=.5,tolc=5.);T=[]
    g=np.random.default_rng(6);K=12;w=np.linspace(0,1,K);P=[]
    for i in range(5):b=i*1.26;P.append(np.c_[.25*r*math.cos(b)+.22*np.sin(w*8+b),.25*r*math.sin(b)+.22*np.cos(w*8+b),-L/2-r*.8-w*1.3])
    tv,tf=tupler(P,.035,5);V_=np.r_[v,tv];F_=[tuple(x) for x in izgara(len(pr),14,True)]+[tuple(x+len(v)) for x in tf];me=mesh('bak',V_,np.array(F_),m);return [ob(me) for _ in range(n)]
def v4():
    """savunma hücreleri mikropları yutar"""
    lens(34);fon();isik(1.6,1.05);dip(230,5.);g=np.random.default_rng(3);r=[3.9,3.3,3.0];H_=[akyuvar(r[0],tohum=1),akyuvar(r[1],'#d8d2ff','#6a4fc8',2),akyuvar(r[2],'#cfe3ff','#4f63c8',4)];n=34;BK=bakteri(n);yer=np.array(sec(n,((-8.5,8.5),(-2.6,1.5),(-11,11)),2.0))
    son=[(-2.6,-1.2,2.6),(3.6,-1.4,-5.0),(4.2,-.6,8.6)];bas=[(-20,1,9),(21,0,-9),(19,1,17)];sah=np.argmin(np.stack([np.linalg.norm((yer-np.array(q))*[1,.6,1],axis=1)-k for q,k in zip(son,r)]),0);sira=np.zeros(n)
    for i in range(3):j=np.flatnonzero(sah==i);d=np.linalg.norm(yer[j]-np.array(son[i]),axis=1);sira[j[np.argsort(d)]]=np.linspace(0,1,len(j))
    R_=g.uniform(0,6.28,(n,3));kr=mesh('kr',*kure(.24,1),mat('kr','#c9a08c','#ffe0d0',.4,.5,ic=.06),smooth=False);KR=[(ob(kr),p,g.random()) for p in sec(70,((-10,10),(-1.5,3),(-14,14)),1.1)]
    def kare(u,t):
        PS=[]
        for i,(A_,b0,s0) in enumerate(zip(H_,bas,son)):
            k=ss(.02+.05*i,.40+.06*i,u);p=np.array(b0)*(1-k)+np.array(s0)*k+np.array([.9*math.sin(t*.55+i*2),0,.9*math.cos(t*.45+i)])*k;PS.append(p);h=[j for j in range(n) if sah[j]==i and .40+.42*sira[j]>u-.03];d=yer[h[0]]-p if h else np.array([1,0,0.]);d=d/(np.linalg.norm(d)+1e-6)
            if k<.8:d=np.array(s0)-np.array(b0);d=d/np.linalg.norm(d)
            aky_kare(A_,p,t,r[i],d,.30+.30*math.sin(t*1.8+i)**2)
        for j,o in enumerate(BK):
            q=ss(.36+.42*sira[j],.47+.42*sira[j],u);sn=ss(.58+.38*sira[j],.72+.36*sira[j],u);c_=PS[sah[j]];h=np.array([.38*math.cos(j*2.4),-.40,.38*math.sin(j*2.4)])*r[sah[j]];p=yer[j]+.35*np.sin(t*1.7+R_[j]);o.location=Vector(p*(1-q)+(c_+h)*q);o.rotation_euler=R_[j]+np.array([.4*math.sin(t*2+j),t*.5*(1-q),.3*math.sin(t*1.4+j)]);o.scale=((1.15-.35*q)*(1-sn)+1e-3,)*3
        for o,p,f in KR:o.location=Vector(p+.1*np.sin(t+p));o.scale=(1-ss(.40+f*.45,.52+f*.45,u)+1e-3,)*3
        kamera(lerp(42,36,u),lerp(.28,-.22,u),lerp(.12,.04,u),(0,0,0));anc('mk',Vector(PS[0])+Vector((.5,-3,1.6)));k_=int(np.argmax(np.where(sah==1,sira,-1)));anc('mi',BK[k_].location)
    return kare
def v5():
    """iki kenardan üst deri hücreleri yürür"""
    lens(34);fon();isik(1.7,1.);b=Blok(kil=False);Y=Yarik(b,D=5.2);GN=3.6;Y.kur(GN);D_=Dolgu(Y,'#6e0c18','#b8323c');D_.kur(GN,.75);kb=D_.m;g=np.random.default_rng(2);TB=Dolgu(Y,'#e06a62','#f0968a');TB.kur(GN,-1.75);TB.o.location=(0,-.12,0)
    # yürüyen dil: her kenardan iki sıra hücre
    m=vet('#ffeade',.6,.28,.12,.08,3.,.9);v0,f0=kure(1,3);nv=len(v0);HC=[]
    for s in(-1,1):
        for sr in range(2):
            for i in range(11):
                for yy in range(5):HC.append((s,sr,i,yy))
    HC=np.array(HC,float);n=len(HC);rs=g.normal(0,1,(n,3));col=np.repeat(np.clip(C('#ff9f8e')*g.uniform(.85,1.12,(n,1)),0,1),nv,0);ho=ob(mesh('yur',np.zeros((n*nv,3)),(f0[None]+np.arange(n)[:,None,None]*nv).reshape(-1,3),m,col=col));cm=mesh('yc',*kure(.13,2),mat('yc','#7a3fb8','#e0c8ff',.6,.3,ic=.16));CK=[ob(cm) if h[3]==0 else None for h in HC]
    def kare(u,t):
        k=ss(.06,.80,u);ac=GN-.05;uc=lerp(ac+1.4,.10,k);s,sr,i,yy=HC.T;x=uc+i*.62+sr*.36+.05*np.sin(t*4+i)*(k<.99);z=-1.62+.40*sr+.20*np.clip((x-ac)/2,0,1)+.10*np.sin(x*1.5+s)*(1-sr*.4)+.05*rs[:,2];y=-.42+yy*.75+.06*rs[:,1];on=np.exp(-(i/1.2)**2)*(1-ss(.76,.9,u));sx=.40+.26*on*(1+.35*np.sin(t*6+s));sz=.25-.06*on;gor=(x<ac+1.2+.4*sr)*1.
        ce=np.stack([s*x,y,z],-1);sc=np.stack([sx,0*sx+.40,sz],-1)*gor[:,None]+1e-4;upd(ho,(ce[:,None]+v0[None]*sc[:,None]).reshape(-1,3))
        for c_,p,gg in zip(CK,ce,gor):
            if c_:c_.location=Vector(p+[0,-.34,.02]);c_.scale=(gg+1e-3,)*3
        kamera(lerp(29,22,ss(.05,.8,u)),lerp(-.24,.20,u),lerp(.14,.08,u),(0,0,lerp(-1.8,-1.4,u)));anc('yur',(-(uc+.5),-.9,-1.3))
    return kare
def v6():
    """yeni kolajen + kasılan hücre kenarları çeker"""
    lens(34);fon();isik(1.7,1.05);g=np.random.default_rng(8);nz,ny=120,34;z=np.linspace(-19,19,nz);y=np.linspace(-1.5,9,ny);DV=[]
    md=et('dvr','#e8857a','#c4504e','#ffd8cc',.45,.32,ic=.08,lek=.35,dam='#a02438',dol=.25,dkal=.03,tb=.45,to=1.2)
    for s in(-1,1):
        q=np.linspace(0,1,14);pr=[(x,-1.5) for x in np.linspace(14,0,18)[:-1]]+[(0,yy) for yy in y];V_=np.array([(s*(a+(.9*math.sin(zz*.35+s)+.35*math.sin(zz*1.1))*(1 if a<1 else math.exp(-a/3))),b_+(.35*math.sin(zz*.8+a*.9)),zz) for a,b_ in pr for zz in z]);V_=V_+np.c_[gur(V_,.7,.25),gur(V_+7,.6,.25),0*V_[:,0]];f=izgara(len(pr),nz);DV.append((ob(mesh('dv',V_,f if s>0 else f[:,::-1].copy(),md)),s))
    dip(120,9.)
    n=170;K=30;q=np.linspace(0,1,K);z0=g.uniform(-16,16,n);z1=z0+g.normal(0,2.6,n);y0=g.uniform(-.8,6,n);ph=g.uniform(0,6.28,(n,3));R0_=g.uniform(.10,.24,n);kf=izgara(K,7,True);ko=ob(mesh('ko2',np.zeros((n*K*7,3)),(kf[None]+np.arange(n)[:,None,None]*K*7).reshape(-1,4),et('ko2','#ffe6d8','#f2b8a8','#ffffff',.6,.3,ic=.12,lek=.4,tb=.15)));ge=g.random(n)
    v0,f0=kure(1,5);mm=mat('myo','#ffb35e','#fff0d0',.8,.26,ic=.12,camsi=True,alfa=.42,tane=.3,tolc=1.5);MY=[]
    for i,(zz,yy) in enumerate(((5.6,-2.1),(-3.4,-2.4),(-11.5,-1.8),(13.2,-1.8))):MY.append((ob(mesh('myo',v0,f0,mm)),ob(mesh('mc',*kure(1,3),mat('mc','#8a3fc0','#ecd0ff',.6,.3,ic=.14))),zz,yy,i))
    L6=6;ip=np.linspace(-1,1,24);io=ob(mesh('ip',np.zeros((len(MY)*L6*24*5,3)),(izgara(24,5,True)[None]+np.arange(len(MY)*L6)[:,None,None]*120).reshape(-1,4),mat('ip','#ff5a4a','#ffd0b0',.7,.3,ic=.3)))
    def kare(u,t):
        kas=ss(.54,.92,u);g_=7.2-3.6*kas-.0*t;dal=.12*math.sin(t*5)*(u>.54)*(1-kas)
        for o,s in DV:o.location=(s*(g_+dal),0,0)
        w=np.clip((ss(.02,.50,u)*1.5-ge)/.5,0,1)[:,None];X=-g_-.6+(2*g_+1.2)*q[None]*w;qq=q[None]*w;P=np.stack([X,y0[:,None]+.35*np.sin(qq*7+ph[:,:1]),z0[:,None]*(1-qq)+z1[:,None]*qq+(.35+.35*kas)*np.sin(qq*9+ph[:,1:2])],-1);r=R0_[:,None]*np.clip(w*6,0,1)*(1-(2*q[None]-1)**8*.6);P=P+np.array([1e-4,0,0])*np.arange(K)[None,:,None];upd(ko,tupler(P,r,7)[0])
        IP=[]
        for o,c_,zz,yy,i in MY:
            k=ss(.40+i*.03,.54+i*.03,u);L_=(g_+.9)*k+.02;a=np.abs(v0[:,0]);kal=(1.75+.75*kas)*k;pr=np.clip(1-a**1.5,0,1)**.9*.94+.07;ek_=.55*np.sin(v0[:,0]*5+i*2)*a**1.5
            yn=v0[:,1:]/np.maximum(np.linalg.norm(v0[:,1:],axis=1),1e-3)[:,None]*np.minimum(1,np.linalg.norm(v0[:,1:],axis=1)*1.4)[:,None];catal=np.clip((a-.72)/.28,0,1)*np.sign(v0[:,2])*.30
            upd(o,np.stack([v0[:,0]*L_,yn[:,0]*pr*kal*.75,yn[:,1]*pr*kal+(ek_+catal)*k],-1));o.location=(0,yy,zz);c_.location=(.25*math.sin(t),yy-.75*k,zz);c_.scale=(1.05*k*(1-.2*kas)+1e-3,.55*k+1e-3,.62*k+1e-3)
            for j in range(L6):h=(j-(L6-1)/2)/L6;IP.append(np.c_[ip*L_*.86,0*ip+yy-.95*k*(1-ip**2)-.12,zz+h*2.2*kal*(1-np.abs(ip)**1.6*.75)+.1*np.sin(ip*(14+10*kas)+j)])
        upd(io,tupler(np.array(IP),.055+.03*kas,5)[0]);io.hide_render=bool(u<.42)
        kamera(lerp(40,35,u),lerp(-.22,.20,u),lerp(.14,.06,u),(0,0,0));anc('kol',(1.5,-.8,-6.5));anc('myo',(.8,-3.2,5.8))
    return kare
def v7():
    """iz kalan yeni doku; ardından gazlı bezle baskı"""
    lens(34);fon();isik(2.1,1.);b=Blok(kil=False);Y=Yarik(b,D=6.2);b.on.o.hide_render=False
    # iz dokusu: tek yöne dizili lifler ve soluk çizgi
    g=np.random.default_rng(3);yu=np.exp(-(np.abs(b.ust.v[:,0])/1.9)**4)*(1-ss_(b.ust.v[:,1],9,15));iz=C('#ffc4b4');kiz=(b.ust.col*(1-yu[:,None])+iz*yu[:,None])
    D_=Dolgu(Y,'#7c0f1c','#c02a34');SD=Dolgu(Y,'#f0a898','#ffc8b8');n=44;zz=np.linspace(-5.2,-1.35,n);K=14;q=np.linspace(-1,1,K);LF=ob(mesh('izl',np.zeros((n*K*6,3)),(izgara(K,6,True)[None]+np.arange(n)[:,None,None]*K*6).reshape(-1,4),et('izl','#f8c8b8','#e8a294','#fff0e8',.5,.3,ic=.08,lek=.5,tb=.1)))
    R_=kanlar(150,6.2,1.6,5);nn=46;x=np.linspace(-6.5,6.5,nn);y=np.linspace(-1.2,10,nn);X_,Y_=np.meshgrid(x,y,indexing='ij');V_=[]
    for k,s in((0,1),(1,-1)):V_.append(np.c_[X_.ravel(),Y_.ravel(),(1.5 if k==0 else 0)+.10*np.sin(X_.ravel()*5)*np.sin(Y_.ravel()*5)*s])
    f=izgara(nn,nn);m2=nn*nn;ke=[i*nn for i in range(nn)]+[(nn-1)*nn+j for j in range(nn)]+[i*nn+nn-1 for i in range(nn)][::-1]+[j for j in range(nn)][::-1];yf=[(a,b_,b_+m2,a+m2) for a,b_ in zip(ke[:-1],ke[1:])];bz=ob(mesh('bez',np.concatenate(V_),np.r_[f,f[:,::-1]+m2,np.array(yf)],et('bez','#f6f1e8','#d9d2c6','#ffffff',.4,.7,ic=.06,lek=2.,tb=.5,to=5.,coat=0)))
    def kare(u,t):
        ik=u>=.47   # ikinci cümle: kanayan derin kesik
        gen=(.55+.03*math.sin(t*2)) if not ik else lerp(.4,1.9,ss(.47,.55,u))*(1-.72*ss(.64,.80,u));p=ss(.62,.80,u) if ik else 0.
        ff,uu=Y.fn(gen);ez=ezme(p*.55,R=4.2,der=1.8,lam=9.,yan=.5)
        for pr in b.p:pr.def_((lambda v:ez(uu(v))) if pr is b.ust else (lambda v:ez(ff(v))))
        b.ust.renk(Y.c if ik else kiz);SD.o.hide_render=LF.hide_render=ik;D_.o.hide_render=not ik
        if not ik:
            SD.kur(gen,-.02);w=Y.w(zz,gen);g_=ss(.02,.30,u);P=np.stack([q[None]*(w[:,None]+.22)*g_,-.30-.06*np.cos(q*3+zz[:,None]*9),zz[:,None]+.05*np.sin(q*5+zz[:,None]*7)],-1)+np.array([1e-4,0,0])*np.arange(K)[None,:,None];upd(LF,tupler(P,.055,6)[0])
        else:D_.kur(gen,.1);D_.o.location=(0,0,-1.25*p)
        bz.hide_render=not ik;bz.location=(0,0,lerp(15,.02,p)-1.05*p)
        for o,a,f_,y_,r,s in R_:
            k=(f_+t*.45)%1;zc=lerp(-5.6,.5,min(1,k*1.2));wd=float(Y.w(np.array([min(zc,0)]),gen)[0]);o.location=(a*wd+(a*3*(k-.83)*6 if k>.83 else 0),-.5+y_*.3,zc-1.2*p);o.rotation_euler=r+t;o.scale=((s*min(1,k*6)*min(1,(1-k)*9)*(1-ss(.72,.86,u))*ss(.47,.54,u) if ik else 0)+1e-3,)*3
        kamera(lerp(34,44,ss(0,.47,u))+14*ss(.47,.66,u),lerp(-.26,.18,u),lerp(.36,.28,u),(0,1.5,-1.8-.6*ss(.47,.7,u)))
    return kare
def v8():
    """fibrinojen -> trombin keser -> fibrin ipliği"""
    lens(34);fon(renk='#6a1230');isik(1.6,1.05);g=np.random.default_rng(9);v,f=kure(1,4);L_=1.55
    def cub(renk,kn,ic):
        top=[(0,.40),(-L_,.50),(L_,.50)];V_=[];F_=[];b=0
        for x,r in top:w=v*(1+gur(v+x*3,1.6,.22))[:,None]*r+[x,0,0];V_.append(w);F_.append(f+b);b+=len(v)
        me=mesh('fgt',np.concatenate(V_),np.concatenate(F_),mat('fgt'+renk,renk,'#ffffff',.7,.3,ic=ic,tane=.35,tolc=2.5));q=np.linspace(-L_,L_,60);P=np.stack([np.c_[q,.13*np.sin(q*7+a),.13*np.cos(q*7+a)] for a in(0,2.09,4.19)]);tv,tf=tupler(P,.075,6);return me,mesh('fgk',tv,tf,mat('fgk'+kn,kn,'#ffffff',.7,.3,ic=ic))
    A1,A2=cub('#7fa8ff','#b9cdff',.12);B1,B2=cub('#ffc23e','#ffe59a',.26);km=mesh('kap',*kure(.24,2),mat('kap','#ff5a8a','#ffd8e4',.8,.25,ic=.35))
    MO=[]
    for r in range(7):
        for i in range(9):
            for s in range(2):MO.append(((i-4)*2*L_*1.16+s*L_*1.16+(r%2)*.7,-.5*s+.35*math.sin(r*2.1),(r-3)*4.1+s*.62-.31))
    MO=np.array(MO);MO=MO[np.abs(MO[:,0])<13.5];n=len(MO);yr=np.array(sec(n,((-13,13),(-4.5,4),(-17,17)),2.4))
    while len(yr)<n:yr=np.r_[yr,g.uniform([-13,-4,-17],[13,4,17],(1,3))]
    # her molekül en yakın yuvasına
    from scipy.optimize import linear_sum_assignment
    D=np.linalg.norm(yr[:,None]-MO[None],axis=2);_,es=linear_sum_assignment(D);MO=MO[es];sr=(MO[:,2]+13)/26*.55+np.abs(MO[:,0])/14*.25+g.random(n)*.12;OB=[(ob(A1),ob(A2),ob(B1),ob(B2),[ob(km) for _ in range(2)],g.uniform(-1.2,1.2,3)) for _ in range(n)]
    # trombin: yarıklı enzim
    tv,tf=kure(1,5);d=tv@np.array([0,-.55,-.83]);yar=np.exp(-(tv[:,0]/.20)**2)*np.clip(d,0,1);tw=tv*(1+gur(tv,1.5,.26)+gur(tv+4,4.,.09)-.55*yar)[:,None]*1.7;tm=mesh('trm',tw,tf,mat('trm','#3fcf9a','#e0fff2',.8,.3,ic=.12,tane=.4,tolc=1.6));TR=[ob(tm) for _ in range(4)];hd=[np.argsort(sr)[j::4] for j in range(4)]
    kes=.34+.50*(sr-sr.min())/(sr.max()-sr.min())
    def kare(u,t):
        for i,(a,b_,c_,d_,kp,e) in enumerate(OB):
            q=ss(kes[i],kes[i]+.14,u);k=u>=kes[i];p0=yr[i]+.5*np.sin(t*.8+e*5);p=p0*(1-q)+MO[i]*q+[0,-1.2*math.sin(q*math.pi),0];r=(e+.35*np.sin(t*.9+e*7))*(1-q)
            for o,g_ in((a,not k),(b_,not k),(c_,k),(d_,k)):o.location=Vector(p);o.rotation_euler=r;o.hide_render=bool(not g_)
            R_=Euler(r).to_matrix();ay_=ss(kes[i],kes[i]+.10,u)
            for j,o in enumerate(kp):o.location=Vector(p if not k else p0)+R_@Vector((0,-.42,(.22 if j else -.22)))+Vector(((j-.5)*5*ay_,-3*ay_,2.5*ay_*(j-.5)));o.scale=(1-ay_+1e-3,)*3
        for j,o in enumerate(TR):
            h=hd[j];kk=kes[h];kk=np.sort(kk);ii=h[np.argsort(kes[h])];x=float(np.interp(u,kk,np.arange(len(kk))));a=int(x);b_=min(a+1,len(ii)-1);w=ss(0,1,x-a);gel=ss(.14,kk[0],u);p=yr[ii[a]]*(1-w)+yr[ii[b_]]*w;p=p*gel+np.array([(-1)**j*17.,-3,-9+6*j])*(1-gel);o.location=Vector(p+[0,-1.7,1.2]);o.rotation_euler=(.3*math.sin(t*2+j),.3*math.cos(t*1.7+j),.4*math.sin(t+j));o.scale=(1+.07*math.sin(t*9+j),)*3
        kamera(lerp(38,45,u),lerp(-.22,.20,u),lerp(.12,.04,u),(0,0,0));i=int(np.argmin(np.abs(yr-np.array([.5,-3.5,2.5])).sum(1)));anc('fg',OB[i][0].location);anc('tb',min((o.location for o in TR),key=lambda q:abs(q.x)+.5*abs(q.z)))
    return kare
def v9():
    """oksijeni azalan yarada damar filizlenir"""
    lens(34);fon(renk='#3a1440');isik(1.7,1.);dip(200,4.5,('#8a5a78','#6a3a5c'),'#3c1838');g=np.random.default_rng(21);seg=[];YL=[]
    def uz(p,yon,g0,r,der,yl):
        for i in range(9):
            yon=yon+g.normal(0,.26,3);yon[1]*=.35;yon/=np.linalg.norm(yon);q=p+yon*1.35;q[1]=float(np.clip(q[1],-2.4,1.));seg.append((p,q,g0,r));yl=yl+[q];p=q;g0+=1.;r*=.93
            if der and g.random()<.27:uz(p,yon+g.normal(0,.8,3),g0,r*.78,der-1,list(yl))
        YL.append((np.array(yl),g0))
    BY=[]
    for s in(-1,1):
        z=np.linspace(-22,22,160);e=np.c_[s*(8.0+.7*np.sin(z*.28+s)),-.4+.4*np.sin(z*.4),z];BY.append(e);tup(e,1.35+.10*np.sin(z*1.1),et('by','#e83a42','#b8182a','#ffc0b0',.8,.22,ic=.12,lek=.35,tb=.15),18)
        for z0 in(-11.5,-6.,-.8,4.8,10.5):i=int(np.argmin(np.abs(z-z0)));p=e[i]-[s*1.0,.3,0];uz(p,np.array([-s*1.,0,g.normal(0,.25)]),0.,.50,2,[p])
    _,ay,G_,_=dallar(seg,et('yd','#ff4a4e','#d81e30','#ffd0c0',.8,.22,ic=.20,lek=.4,tb=.1),10,.08);mx=G_.max();ucm=mesh('ucm',*kure(.48,3),mat('ucm','#ffb0c8','#ffffff',.9,.25,ic=.25,tane=.4,tolc=3.));UC=[(ob(ucm),y,g0) for y,g0 in YL];o2=o2mesh(.17);O_=[(ob(o2),int(g.integers(len(YL))),g.random(),g.uniform(-1,1,3)) for _ in range(150)];sin_=mesh('sg',*kure(.26,2),mat('sg','#b48cff','#f0e6ff',.8,.3,ic=.6));SG=[(ob(sin_),g.uniform([-3,-2,-12],[3,0,12]),g.random(),g.choice([-1,1])) for _ in range(90)]
    def kare(u,t):
        bu=lerp(-.5,mx+1.5,ss(.26,.96,u));ay(np.clip(bu-G_,0,1))
        for o,y,g0 in UC:
            b0=g0-(len(y)-1);x=np.clip(bu-b0,0,len(y)-1);o.location=Vector(yol(y,x/(len(y)-1)));o.scale=(ss(0,.4,bu-b0)*(1-.75*ss(0,1.2,bu-g0))+1e-3,)*3
        for o,i,f,e in O_:
            y,g0=YL[i];b0=g0-(len(y)-1);ul=np.clip(bu-b0,0,len(y)-1)/(len(y)-1);q=(f+t*.3)%1;w=max(0,(q-.6)/.4);o.location=Vector(yol(y,min(1,q/.6)*ul)+np.array([0,-.75,0])+e*2.2*w);o.rotation_euler=e*3+t;o.scale=(ss(.1,.5,ul)*min(1,q*6)*(1-w)+1e-3,)*3
        for o,p,f,s in SG:q=(f+t*.42)%1;o.location=Vector(p*(1-q)+np.array([s*7.2,-1.6,p[2]*1.05])*q);o.scale=(math.sin(q*math.pi)*(1-ss(.42,.62,u))+1e-3,)*3
        kamera(lerp(44,36,u),lerp(.24,-.20,u),lerp(.12,.04,u),(0,0,0));j=int(np.argmin([abs(y[len(y)//2][2]-1.5)+abs(y[len(y)//2][0]) for y,_ in YL]));anc('fil',UC[j][0].location)
    return kare
exec(open(os.path.join(_d,'govde.py')).read())
def v11():
    """trombosit: kemik iliği, fibrinojen: karaciğer"""
    p='#ffd9a0';f='#ffc23e';return govde_sahne([(0,(58,1.15,.03,(9,-.5,-8))),(.30,(58,1.15,.03,(9,-.5,-8))),(.56,'karaciger'),(.76,'karaciger'),(1,(150,.10,.03,(12,0,36)))],yara='parmak',yarak=[(0,0),(.7,0),(.84,1)],akis=[('ilik','kalp',p,.12,.44,110),('karaciger','parmak',f,.62,.94,110)],parla={'ilik':[(.02,0),(.14,1.3),(.5,.3)],'karaciger':[(.46,0),(.60,.8)]})
def v12():
    """çok kan kaybı: basınç algılayıcısı, beyin, kalp, akciğer"""
    k='#ff3a3c';return govde_sahne([(0,'govde'),(.18,'boyun'),(.30,'boyun'),(.48,'beyin'),(.54,'beyin'),(.72,'gogus'),(.80,'gogus'),(1,'ust')],damar={'atar':[(0,1.),(.24,.70)],'ten_damar':[(0,1.),(.24,.4)]},ten=[(0,1.,'#ffb59a'),(.3,1.3,'#9fb4d8')],sinyal=[('karotis',.24,.42),('beyin>kalp',.50,.64)],akis=[('kalp','beyin',k,.78,.94,100)],parla={'beyin':[(.38,0),(.48,.9),(.62,.2),(.78,.2),(.90,1)],'kalp':[(.58,0),(.68,.6)],'akciger':[(.62,0),(.74,.4),(.84,0)],'bagirsak':[(.6,0),(.8,-1)]},nabiz=(1.15,2.5,.54,.72),nefes=(.25,.6,.55,.75))
def v13():
    """böbrek su ve tuz tutar, EPO salar; ilik alyuvar üretir"""
    b='#7fd4ff';e='#d08cff';return govde_sahne([(0,'bobrek_on'),(.46,'bobrek_on'),(.74,(58,1.15,.03,(9,-.5,-8))),(.86,(58,1.15,.03,(9,-.5,-8))),(1,(150,.25,.03,(6,0,20)))],gizle=('mide','bagirsak','karaciger','safra'),akis=[('bobrek','kalp',b,.06,.30,60),('bobrek2','kalp',b,.06,.30,60),('bobrek','ilik',e,.44,.70,80),('ilik','kalp','#ff3030',.80,.98,130)],parla={'bobrek':[(0,0),(.10,1.),(.5,.8)],'ilik':[(.64,0),(.76,1.4)]},damar={'atar':[(0,.75),(.4,1.)]},nabiz=(2.2,1.3,.1,.5))
exec(RUN)
