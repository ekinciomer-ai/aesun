"""python sahne.py s1 BAS SON ADIM OLCEK CIKTI ORNEK  → CIKTI/s1_0000.jpg"""
import os,sys,json
_d=os.path.dirname(os.path.abspath(__file__));exec(open(os.path.join(_d,'set.py')).read())
FONT=D.fonts.load(_f);Z=json.load(open(os.path.join(_d,'zaman.json')))
GAZ,ZEH='#ffc400','#a84be0'
def yol_(x0,x1,y,w):  # asfalt
    q=G().kutu(((x0+x1)/2,y,.02),(x1-x0,w,.06),0)
    for x in np.arange(x0+1,x1,3.2):q.kutu((x,y,.055),(1.5,.14,.01),1)
    for s in(-1,1):q.kutu(((x0+x1)/2,y+s*(w/2+.12),.06),(x1-x0,.24,.16),2)
    return q.nes('yol',[mat('asf','#5a5d62',.9,tane=.5,tol=9,lek=.3),mat('ciz','#f2eee0',.7),mat('bor','#b9b5aa',.85)])
def beton(c,s,r='#b7b3a8'):return G().kutu(c,s).nes('beton',mat('bet',r,.88,tane=.35,tol=2.5,lek=.35,lekc='#8f8b80'),.05)
def cop_kutu(ac=True):
    q=G().torna([(.01,.1),(.5,.1),(.62,1.3),(.68,1.3),(.68,1.4),(.56,1.4),(.45,.2),(.01,.2)],m=0,n=40)
    for i in range(16):a=2*pi*i/16;q.boru([(.51*cos(a),.51*sin(a),.18),(.625*cos(a),.625*sin(a),1.26)],.022,0,6)
    for s in(-1,1):q.sil((s*.42,.3,.14),.14,.1,1,(0,pi/2,0))
    q.torna([(.66,1.0),(.70,1.0),(.70,1.1),(.67,1.1)],m=2,n=40);return q.ag('cop',[mat('ck','#2f8f57',.4,coat=.3,tane=.1,tol=20),mat('te','#22262a',.6),mat('se','#f4f1e6',.4)])
def yigin(yer_,r,h,n,ol=.5,tohum=1,Y=None,taban='#5d4526'):
    Y=Y or yemekler();g=np.random.default_rng(tohum);nes(G().kure((0,0,0),1,0,40,ol=(r*.93,r*.93,h*.9),z0=0).ag('ytab',mat('ytab',taban,.95,tane=1.,tol=3,lek=.6)),yer_)
    for i in range(n):
        a=g.uniform(0,2*pi);q=1.06*g.random()**.42;z=h*math.sqrt(max(0,1-min(q,1)**2));nes(Y[int(g.integers(len(Y)))],(yer_[0]+r*q*cos(a),yer_[1]+r*q*sin(a),yer_[2]+z+ol*.1),tuple(g.uniform(0,6.28,3)),ol*g.uniform(.75,1.2))
def koy(mw_list,n=9,iki=True):
    g=random.Random(4);R=['#f3e3c3','#e9c9a4','#f0ead8','#d9e0d3','#efd1bd'];C=['#b5482f','#9c3d2c','#a8583a','#7d4a3a'];mm=[]
    for i in range(n):
        for s in((-1,1) if iki else (1,)):
            M=mat('cam%d%d'%(i,s),'#27364a',.15,e='#ffc766',eg=0.);mm.append((i,s,M));o=nes(ev_ag((i*2+(s>0))%3,M,R[(i+s)%5],C[(i*3+s)%4]),(s*(7.6+g.uniform(0,1)),6+i*9.,0),(0,0,-s*pi/2+0));o.rotation_euler=(0,0,s*-pi/2 if s>0 else pi/2)
    return mm
# ------------------------------------------------------------------
def s1():
    """akşam köyü: çöp kutusundan çıkan kablo ışıkları yakıyor"""
    bg,gn=ortam('aksam',170);yer('#4f7a38','#76984a',duz=70);y=G().kutu((0,45,.02),(5.2,110,.06),0);[y.kutu((0,z,.055),(.14,1.6,.01),1) for z in np.arange(-6,95,3.4)];[y.kutu((s*2.75,45,.08),(.3,110,.18),2) for s in(-1,1)];[y.kutu((s*4.,45,.04),(2.2,110,.09),3) for s in(-1,1)]
    y.nes('sokak',[mat('as','#5b5a62',.75,tane=.4,tol=8,lek=.3),mat('cz','#f2eee0',.7),mat('bo','#b9b2a4',.85),mat('kal','#a49a8b',.85,tane=.3,tol=5,lek=.3)],.02)
    E=koy(None,9);agaclar(70,30,150,bos=lambda x,y:abs(x)<14 and -5<y<95);A=[direk((s*3.2,5+k*9+(4.5 if s>0 else 0),0),0) for k in range(6) for s in(-1,1)]
    nes(cop_kutu(),(.62,-.6,.05),(0,0,.4),1.05);Y=yemekler();g=np.random.default_rng(3)
    for i,(k,x,yy,zz) in enumerate(((0,.62,-.75,1.45),(1,.25,-.72,1.52),(5,1.02,-.8,1.5),(4,.85,-.35,1.62),(3,.42,-.35,1.6),(7,.7,-.95,1.5),(2,.98,-.55,1.72),(6,.45,-1.02,1.45))):nes(Y[k],(x,yy,zz),tuple(g.uniform(-.7,.7,3)+(0,0,.3)),.42)
    P=kose_yol([(.2,-.95,.9),(-.25,-1.15,.62),(-.8,-1.0,.14),(-1.5,.6,.13),(-2.2,3,.14),(-3.2,4.7,.14),(-3.2,5,.4)],.5);G().boru(P,.035,0,8).nes('kablo',mat('kb','#1f2328',.45));K=Toplar(5,.085,mat('ki','#fff2b0',.3,e='#ffd24a',eg=14))
    # ampul kutunun önünde
    AM=mat('amp','#fff3c8',.2,e='#ffc54d',eg=0.);amp=G().torna(ampul_p(),n=28).ag('amp',AM);nes(amp,(-.62,-1.2,.62),(0,0,0),1.35);nes(G().torna([(.01,-.4),(.11,-.38),(.12,-.17),(.01,-.17)],n=20).ag('duy',mat('duy','#aab0b5',.3,1.)),(-.62,-1.2,.62),(0,0,0),1.35);G().boru(egri([(.2,-.95,.7),(-.1,-1.25,.35),(-.45,-1.35,.1),(-.62,-1.2,.2)],20),.03,0,8).nes('kb2',mat('kb3','#1f2328',.45));L1=lamba((-.62,-1.6,1.1),0,'#ffc766',.2,tip='POINT')
    def kare(u,t):
        for i in range(5):K.o[i].location=yolda(P,cl(t*1.1-i*.09-.15)) if 0<t*1.1-i*.09-.15<1 else (0,0,-99)
        isik(AM,lp(.0,3.6,ss(t,.15,.35))*(1+.12*sin(t*37)*(t<.6)));L1.data.energy=60*ss(t,.15,.35)
        for i,s,M in E:isik(M,3.4*ss(t,.75+i*.13+(s>0)*.07,.82+i*.13+(s>0)*.07))
        for i,a in enumerate(A):isik(a,14*ss(t,.7+i*.1,.76+i*.1))
        k=ss(u);bak(lv((-.35,-5.4,1.75),(-.15,-4.5,2.3),k),lv((.08,2,1.5),(.12,6,1.7),k),26)
    return kare
def s2():
    """mutfak masası: artıklar kovaya atlıyor"""
    bg,gn=ortam('gun',9e4,False);bg.inputs[1].default_value=.55;gn.data.energy=0
    G().kutu((0,-2.4,-.1),(9,8.2,.2)).nes('masa',mat('masa','#b9793f',.42,tane=.2,tol=3,lek=.6,lekc='#8f5527',ezme=(.5,7,7),coat=.4),.05);G().kutu((0,4.5,1),(16,.2,10),0).kutu((0,4.38,-.6),(16,.12,2.6),1).nes('duvar',[mat('dv','#f2dcb4',.9),mat('fay','#7fb8b0',.3,coat=.4)]);G().kutu((0,2,-3),(16,8,.1)).nes('zem',mat('zem','#8a5a3a',.7))
    q=G();
    for i in range(12):
        for j in range(3):q.kutu((-6+i*1.1,4.3,.3-j*.8),(1.04,.06,.74),0)
    q.nes('fayans',mat('fy','#8cc7bd',.25,coat=.6),.02)
    q=G().kutu((-1.7,4.3,3.1),(2.9,.15,3.),0).kutu((-1.7,4.22,3.1),(2.5,.1,2.6),1).kutu((-1.7,4.16,3.1),(.12,.1,2.6),0).kutu((-1.7,4.16,3.1),(2.5,.1,.12),0).kutu((-1.7,4.05,1.55),(3.2,.6,.12),0).nes('pen',[mat('pc','#fffaf0',.5),mat('pcam','#bfe3ff',.2,e='#cfeaff',eg=1.6)],.03)
    lamba((-3.5,-1.5,5),260,'#fff0d8',2.,(0,0,0));lamba((3.5,-3,3.5),120,'#ffd9b0',2.5,(0,0,.5));lamba((-1.7,3.6,3.6),130,'#d8efff',2.,(0,0,0))
    TX=-1.15;G().torna([(.01,.03),(.55,.03),(.95,.14),(1.0,.15),(.97,.18),(.55,.075),(.01,.07)],n=64).nes('tabak',mat('tab','#fbfaf5',.12,coat=1.)).location=(TX,-.15,0)
    kv=nes(kova(),(1.12,.15,0),(0,0,.5),1.2);Y=yemekler();g=np.random.default_rng(5)
    # pilav taneleri
    v=G().kure((0,0,0),.05,0,8,ol=(.45,.45,1.2));pm=v.ag('pir',mat('pir','#fbf3dc',.45,sss=.1));PI=[]
    for i in range(170):r=.42*math.sqrt(g.random());a=g.uniform(0,6.28);PI.append((nes(pm,(0,0,0),tuple(g.uniform(0,3,3))),np.array([TX+r*cos(a),-.15+r*sin(a),.10+.26*(1-(r/.42)**2)*g.random()**.5])))
    IT=[(0,(-1.95,-.95,.42),.62,(0,0,.5)),(0,(-.55,-1.1,.42),.55,(0,0,-.4)),(1,(-2.35,.55,.12),.8,(pi/2-.05,0,.4)),(1,(-1.9,.95,.3),.75,(pi/2-.3,0,-.3)),(5,(.1,-.85,.22),.6,(pi,0,0)),(2,(-.1,.75,.3),.62,(0,1.4,.6)),(7,(-2.5,-.45,.12),.6,(0,0,1))];N=[nes(Y[k],p,r,o) for k,p,o,r in IT]
    s2_=Z['s2']['bas'][1]
    def kare(u,t):
        bas=[s2_+.0,s2_+.25,s2_+.75,s2_+.95,.55,.9,1.3]
        for b,(k,p,o,r),t0 in zip(N,IT,bas):
            w=cl((t-t0)/.55);e=(1.12+.15*sin(k*3),.15,.55);b.location=(lp(p[0],e[0],w),lp(p[1],e[1],w),lp(p[2],e[2],w)+4*w*(1-w)*1.75);b.rotation_euler=(r[0]+w*5,r[1]+w*3,r[2]);b.scale=(o*(1-.35*ss(w,.8,1)),)*3
        for i,(b,p) in enumerate(PI):
            w=cl((t-s2_-1.75-.35*tohum_kar(i))/.5);e=np.array([1.12+.3*(tohum_kar(i,1)-.5),.15,.7]);q=p*(1-w)+e*w;b.location=(q[0],q[1],q[2]+4*w*(1-w)*1.3);b.scale=(1-.99*ss(w,.92,1),)*3
        vur=sum(math.exp(-((t-x-.55)/.07)**2) for x in bas);kv.scale=(1.2*(1+.05*vur),1.2*(1+.05*vur),1.2*(1-.05*vur));a=lp(-.18,.14,ss(u));bak((7.2*sin(a),-7.*cos(a),lp(4.6,3.6,ss(u))),(-.15,-.1,lp(.45,.7,u)),lp(31,33,ss(u)))
    return kare
def kamyon():
    e=D.objects.new('kam',None);sc.collection.objects.link(e);q=G();q.kutu((0,0,.72),(7.2,1.9,.24),3);q.kutu((2.75,0,1.72),(1.75,2.2,1.9),0);q.levha([(-.88,-.5),(.88,-.5),(.88,.1),(.55,.55),(-.88,.55)],2.16,0,(2.75,0,2.9));q.kutu((3.64,0,2.15),(.05,1.9,.85),1);q.kutu((2.95,-1.11,2.2),(1.,.04,.75),1);q.kutu((2.95,1.11,2.2),(1.,.04,.75),1);q.kutu((3.72,0,.95),(.2,2.25,.45),2);q.kutu((3.66,0,1.5),(.06,1.3,.3),3)
    for s in(-1,1):q.kutu((3.68,s*.85,1.42),(.08,.35,.26),4)
    o=[q.nes('sase',[mat('kbn','#f08a24',.3,coat=.8),mat('kcam','#1d2b3a',.08,coat=1.),mat('tmp','#e9ebec',.4),mat('sas','#2a2f35',.6),mat('far','#fff6d8',.2,e='#fff0c0',eg=2.)],.05)]
    q=G();q.levha([(-2.6,-1.05),(1.75,-1.05),(1.75,1.15),(-1.9,1.15),(-2.6,.45)],2.2,0,(0,0,1.15));[q.kutu((x,s*1.12,1.2),(.12,.08,2.05),0) for x in(-1.6,-.6,.4,1.4) for s in(-1,1)];q.kutu((-.1,-1.19,1.35),(2.7,.05,.8),1);q.kutu((-.1,1.13,1.35),(1.9,.05,.9),1);k=q.nes('kasa',[mat('ksa','#2f9a5c',.35,coat=.5),mat('pan','#f7f4e8',.4)],.05);k.parent=e;k.location=(-.05-1.75,0,.85);k.location=(0,0,.85)
    y1=yazi('YEMEK ARTIĞI',.36,mat('yk','#23744a',.5),(-.1,-1.24,1.35),kal=.01);y1.parent=k;TEK=[]
    for x in(2.6,-1.3,-2.4):
        for s in(-1,1):w=G().torna([(.01,-.2),(.3,-.2),(.52,-.18),(.56,-.1),(.56,.1),(.52,.18),(.3,.2),(.01,.2)],m=[2,0,0,0,0,0,2],n=36,rot=(pi/2,0,0));[w.sil((0,s*.2,0),.24,.06,1,(pi/2,0,0),24) if a<.1 else w.kutu((.15*cos(a),s*.235,.15*sin(a)),(.05,.03,.05),2) for a in np.linspace(0,2*pi,6)[:5]];z=w.nes('tek',[mat('las','#24272b',.8,tane=.3,tol=12),mat('jan','#d9dde0',.35,.6),mat('som','#24272b',.8)]);z.location=(x,s*.95,.56);z.parent=e;TEK.append(z)
    for b in o:b.parent=e
    return e,k,TEK
def tesis_arka():
    """uzakta tank+kubbe ve bina"""
    t_=tank(False,5.,4.2);t_.location=(13,24,0);k=Kubbe(5.,4.4);k.kur(.7);k.o.location=(13,24,0);t2=tank(False,4.,3.6);t2.location=(2.5,28,0);k2=Kubbe(4.,3.8);k2.kur(.55);k2.o.location=(2.5,28,0);q=G().kutu((-12,24,2.2),(12,6,4.4),0);[q.kutu((-18+i*.6,20.95,2.2),(.12,.1,4.4),1) for i in range(21)];q.kutu((-12,24,4.55),(12.6,6.6,.3),2).kutu((-13.5,20.9,1.6),(3.2,.2,3.2),2);q.nes('bina',[mat('bi','#e8e2d2',.7),mat('bi2','#cfc8b6',.7),mat('bi3',YES,.5)],.03)
def s3():
    bg,gn=ortam('gun',750);yer();yol_(-60,40,0,6);agaclar(80,38,150);tesis_arka();cimen(-16,14,-9,-3.4,16000,.13);cimen(-16,14,3.4,10,6000,.22)
    q=G();[q.kutu((x,4.4,.7),(.14,.14,1.4),0) for x in np.arange(-24,24,2.4)];[q.kutu((0,4.34,z),(48,.08,.16),0) for z in(.55,1.1)];q.nes('cit',mat('cit','#f4efe2',.7),.02);e,k,T=kamyon()
    Y=yemekler();g=np.random.default_rng(2)
    for i in range(16):b=nes(Y[i%8],(-1.6+(i%8)*.42,g.uniform(-.7,.7),1.3+g.uniform(0,.15)),tuple(g.uniform(0,6,3)),.62);b.parent=k
    def kare(u,t):
        x=lp(-13,1.2,1-(1-u)**1.5);e.location=(x,-.2,.06+.02*sin(t*22));
        for w in T:w.rotation_euler=(0,x/.56,0)
        bak((lp(2.5,6.2,u),-11.2,lp(1.3,2.2,ss(u))),(x+.9,0,lp(1.9,1.7,u)),lp(31,28,u))
    return kare
def s4():
    bg,gn=ortam('gun',750);yer();agaclar(80,34,150);tesis_arka();beton((0,3,.0),(26,18,.16));cimen(-14,14,-10.5,-6.4,12000,.13);Y=yemekler();yigin((.4,1.5,.05),3.3,2.2,420,.72,Y=Y)
    q=G();q.kutu((0,6.2,1.3),(11,.5,2.6),0);q.kutu((-5.5,3,1.3),(.5,6.6,2.6),0).kutu((5.7,3,1.3),(.5,6.6,2.6),0);q.nes('duv',mat('dvb','#aaa79c',.9,tane=.4,tol=2,lek=.4),.05)
    F=Toplar(26,.05,mat('sin','#15120f',.6));KO=[G().boru(egri([(.0,0,0),(.35,.0,.6),(-.3,.05,1.3),(.35,0,2.),(-.1,0,2.7)],50),np.sin(np.linspace(.05,pi-.05,50))**.8*.1,0,10).nes('koku',mat('kk%d'%i,'#a9c23f',.5,e='#b9d048',eg=.3,alfa=.38)) for i in range(5)];U=Toplar(46,.2,BALON('#ffe21a'));g2=Z['s4']['bas'][1]
    def kare(u,t):
        for i,b in enumerate(F.o):a=t*(3+2*tohum_kar(i))+i;r=1.2+2.4*tohum_kar(i,1);b.location=(.4+r*cos(a),1.2+r*.8*sin(a*1.1),2.0+1.2*tohum_kar(i,2)+.35*sin(a*2.7));b.scale=(1,1,1)
        for i,k in enumerate(KO):w=(t*.42+i*.2)%1;k.location=(-2.0+i*1.2,-.6+(i%2)*.8,1.2+w*1.1);k.rotation_euler=(0,.15*sin(t*2+i),0);k.scale=(1,1,.4+.6*ss(w,0,.35));k.scale=tuple(x*(1-.99*ss(w,.72,1)) for x in k.scale)
        def f(i):
            w=(t*.42+tohum_kar(i))%1;gz=ss(t,g2-.35,g2+.1);a=tohum_kar(i,3)*6.28;r=2.2*tohum_kar(i,4);return(.4+r*cos(a)+.4*sin(w*6+i),1.2+r*.7*sin(a),1.8+w*8,gz*(.6+w*1.2)*(1-ss(w,.85,1)))
        U.kare(f);k=ss(t,g2-.5,g2+1.2);bak(lv((-2.6,-7.6,1.7),(-1.2,-11.2,1.6),k),lv((.3,1.5,1.55),(.4,1.5,4.3),k),27)
    return kare
def disli_mil(m):
    q=G();q.sil((0,0,0),.34,5.2,1,(pi/2,0,0),24)
    for j,y in enumerate(np.linspace(-2.3,2.3,9)):
        n=5;pts=[]
        for i in range(n):
            a=2*pi*i/n+j*.42
            for r,d in((.52,0),(.56,.38),(1.06,.62),(1.02,.86),(.6,1.0)):pts.append((r*cos(a+d*2*pi/n),r*sin(a+d*2*pi/n)))
        q.levha(pts[::-1],.3,0,(0,y,0))
    return q.ag('mil',m,.025)
def s5():
    bg,gn=ortam('gun',9e4);bg.inputs[1].default_value=.8;G().kutu((0,0,-5.2),(40,40,.2)).nes('zem',mat('zem','#8f8a7d',.85,tane=.3,tol=1.5,lek=.4));lamba((-4,-6,9),900,'#fff0d8',3,(0,0,0));lamba((5,-4,-1),420,'#ffcf9a',2,(0,0,-3))
    M=[mat('cel','#c2c8cd',.28,.95,tane=.12,tol=8,lek=.3,lekc='#8a6a48'),mat('cel2','#5f676e',.4,.9)];A=nes(disli_mil(M),(-.93,.6,0));B=nes(disli_mil(M),(.93,.6,0))
    # huni ve gövde: ön açık
    q=G();h=2.9
    for s in(-1,1):q.ekle([(s*2.05,-2.2,-.9),(s*2.05,3.4,-.9),(s*2.05,3.4,.9),(s*2.05,-2.2,.9),(s*3.6,-2.2,h),(s*3.6,3.4,h)],[(0,1,2,3),(3,2,5,4)],0);q.kutu((s*3.62,.6,h),(.22,5.8,.26),1);q.kutu((s*2.12,.6,-.95),(.3,5.8,.3),1);q.kutu((s*2.3,-2.1,-3),(.3,.3,4.2),2);q.kutu((s*2.3,3.2,-3),(.3,.3,4.2),2)
    q.ekle([(-2.05,3.4,-.9),(2.05,3.4,-.9),(2.05,3.4,.9),(-2.05,3.4,.9),(3.6,3.4,h),(-3.6,3.4,h)],[(0,1,2,3),(3,2,4,5)],0);q.kutu((0,3.42,h),(7.4,.22,.26),1);q.nes('huni',[mat('hu',TUR,.38,coat=.4,lek=.2,lekc='#b45f12',tol=2),mat('hu2','#3a4047',.45,.5),mat('ay','#4a5158',.5,.5)],.03)
    q=G();q.torna([(.01,-4.95),(2.9,-4.95),(2.9,-2.9),(3.02,-2.9),(3.02,-3.05)],m=0,n=48,a0=0,a1=pi);q.torna([(.01,-4.95),(2.9,-4.95)],m=0,n=48);o=q.nes('hav',mat('hav','#4f8f6a',.4,coat=.3));o.location=(0,.6,0);co=Corba(2.85,-.5);co.alt=-4.93;co.o.location=(0,.6,0);Y=yemekler();g=np.random.default_rng(1);N=30;IT=[nes(Y[i%8],(0,0,-99),tuple(g.uniform(0,6,3)),.95) for i in range(N)];PM=G().kure((0,0,0),1,0,10,ol=(1,.8,.7)).ag('par',mat('par','#8a5a24',.4,lek=.8,lekc='#c98b3c',tol=1.2,coat=.6));PA=Toplar(150,.1,None,ag=PM);b1=Z['s5']['bas'][1]
    def kare(u,t):
        a=t*3.1;A.rotation_euler=(0,a,0);B.rotation_euler=(0,-a+.3,0)
        for i,b in enumerate(IT):
            w=((t*.62+i/N)%1);x=(tohum_kar(i,2)-.5);yy=(tohum_kar(i,3)-.5)*3.6+.6;zz=lp(6.4,1.15,ss(w,0,.42)**1.2) if w<.42 else lp(1.15,-.35,(w-.42)/.58)+.07*sin(t*30+i);b.location=(x*lp(4.4,.9,ss(w,0,.7)),yy,zz);b.scale=(.95*(1-.75*ss(w,.7,1))*(w>.004),)*3
        def f(i):
            w=(t*1.25+tohum_kar(i))%1;return((tohum_kar(i,1)-.5)*1.9*(1+.2*w),(tohum_kar(i,5)-.5)*4+.6,-.9-2.6*w*w,.10+.10*tohum_kar(i,2))
        PA.kare(f);co.kur(-3.75+.4*u,t,.10,4.);k=ss(t,b1-.35,b1+.5);bak(lv((-2.4,-8.0,6.9),(1.6,-10.8,-.3),k),lv((0,.4,.9),(0,.6,-1.5),k),lp(30,31,k))
    return kare
def zemin_dis():yer();agaclar(80,40,150);tesis=None
def karistir(yk=0):
    q=G().boru([(0,0,5.4),(0,0,1.2)],.09,1,10)
    for z in(1.3,2.9):
        for i in range(3):a=2*pi*i/3;q.kutu((1.0*cos(a),1.0*sin(a),z),(1.9,.08,.42),0,(.5,0,a))
    return q.nes('kar',[mat('kn',TUR,.4,coat=.3),mat('ks','#c5cbd0',.3,.9)],.02)
def s6():
    bg,gn=ortam('gun',750);yer();agaclar(80,34,150);beton((0,2,-.05),(19,19,.14));tank();KY=-1.9;C=Corba(5.6,KY);R=karistir();R.location=(0,1.2,0);cimen(-14,14,-15,-7.7,20000,.14);P=kose_yol([(-9.5,1,0),(-9.5,1,6.5),(-3.2,1,6.5),(-3.2,1,5.6)],.7);G().boru(P,.32,0,20).sil((-3.2,1,5.6),.42,.2,1).sil((-6.2,1,6.5),.42,.2,1,(0,pi/2,0)).nes('boru',[mat('bor',TUR,.35,coat=.4),mat('fl','#d5dadd',.3,.8)]);SU=G().boru(np.array([(-3.2,1,z) for z in np.linspace(5.6,.3,20)]),.24+.03*np.sin(np.arange(20)*1.7),0,16).nes('su',mat('su','#8a5a24',.25,tane=.4,tol=3,lek=.6,lekc='#c0893f',coat=.8));K=Kubbe(6.,5.2,kesik=False);b1=Z['s6']['bas'][1];SP=Toplar(26,.09,mat('sp','#9c6a2c',.3,coat=.6));VN=G().torna([(5.9,5.2),(6.16,5.2),(6.16,5.42),(5.9,5.42)],n=72).nes('halka',mat('hal','#dfe5e8',.3,.8))
    HV=[nes(G().boru(egri([(0,0,0),(.8,.1,.12),(1.6,0,-.1),(2.4,0,.05)],20),np.linspace(.09,.02,20),0,8).boru(egri([(1.9,0,0),(2.4,0,.05)],3),np.array([.2,.1,.01]),0,8).ag('hav',mat('hv','#7cc4ff',.4,e='#8fd0ff',eg=.8,alfa=.8))) for _ in range(3)]
    lamba((0,-10.5,3.0),420,'#fff0d8',2,(0,0,2.8))
    def kare(u,t):
        z=lp(.45,3.6,ss(t,0,b1+.2));C.kur(z,t,.07+.05*(t<b1),3.);R.rotation_euler=(0,0,t*1.4);ak=ss(t,b1-.25,b1);SU.scale=(1-ak*.999,1-ak*.999,1);SU.location=(-3.2*ak*.999,1*ak*.999,0)
        SP.kare(lambda i:(lambda w,a:(-3.2+cos(a)*w*1.3,1+sin(a)*w*1.3,z+1.1*w*(1-w)*3,(1-ak)*(1-w)))((t*2+tohum_kar(i))%1,tohum_kar(i,1)*6.28))
        g=ss(t,b1-.1,b1+.55);d=lp(9,0,g);vu=math.exp(-max(0,t-b1-.55)*7)*sin(max(0,t-b1-.55)*30);K.kur(.12,d+.06*vu*(t>b1+.55),t);VN.location=(0,0,d)
        for i,h in enumerate(HV):w=(t*1.1+i*.33)%1;ek=ss(t,b1+.7,b1+.9);a=(-.5,.3,1.1)[i];h.location=(-7.6+w*1.3+i*.25,-4.2,7.2-i*.85);h.scale=(ek*(.6+.4*sin(w*pi)),)*3
        k=ss(u);bak(lv((-3.2,-20.5,6.8),(1.5,-21.,8.0),k),(-.35,0,3.0),29)
    return kare
# ---------- bakteri işçiler
def bakteri_ag(uyku=False):
    q=G();q.torna([(.01,-.95)]+[(.5*cos(a),-.5+.5*sin(a)) for a in np.linspace(-1.4,0,8)]+[(.5*cos(a),.5+.5*sin(a)) for a in np.linspace(0,1.5,9)]+[(.01,1.)],m=0,n=30)
    for s in(-1,1):
        if uyku:q.boru([(s*.2+.12*cos(a),-.475+.03*abs(cos(a)),.42-.07*sin(a)) for a in np.linspace(.2,pi-.2,8)],.022,2,6)
        else:q.kure((s*.2,-.40,.45),.155,1,18);q.kure((s*.19,-.53,.45),.075,2,14);q.kure((s*.19-.02,-.595,.485),.024,1,8)
        q.boru(egri([(s*.46,-.05,.05),(s*.7,-.14,-.08),(s*.66,-.34,.05)],8),.075,0,8);q.kure((s*.66,-.36,.07),.1,0,10)
        q.boru([(s*.18,-.05,-.9),(s*.2,-.08,-1.15)],.08,0,8);q.kure((s*.2,-.15,-1.17),.11,0,10,ol=(1,1.5,.8))
    if uyku:q.boru([(-.1,-.49,.2),(-.03,-.5,.225),(.03,-.5,.2),(.1,-.49,.225)],.02,2,6)
    else:q.ekle([(.15*cos(x),-.50+.03*abs(cos(x)),.25+.15*sin(x)) for x in np.linspace(pi,2*pi,12)],[tuple(range(12))],2).ekle([(.08*cos(x),-.515+.02*abs(cos(x)),.145+.045*sin(x)) for x in np.linspace(0,2*pi,12,endpoint=False)],[tuple(range(12))],3)
    q.kure((0,0,.72),.47,4,28,z0=.0,ol=(1,1,.95));q.torna([(.46,.70),(.62,.69),(.62,.73),(.46,.77)],m=4,n=28,ol=(1,1.12,1));q.boru([(0,.47*cos(a),.72+.47*sin(a)*.95) for a in np.linspace(.1,pi-.1,14)],.045,4,8)
    return q.ag('bak'+('u' if uyku else ''),[BM,BGZ,BPB,BAG,BKS])
def bakteri_mat():
    global BM,BGZ,BPB,BAG,BKS
    BM=mat('bakt','#35c9a5',.32,coat=.6,sss=.15,tane=.05,tol=12);BGZ=mat('bgz','#ffffff',.15,coat=1.);BPB=mat('bpb','#14181c',.15,coat=1.);BAG=mat('bag','#8c2438',.4);BKS=mat('bks','#ffc61f',.25,coat=.8)
def mikro(soguk=False):
    bg,gn=ortam('gun',9e4,False);bg.inputs[1].default_value=0.;w=bg.inputs[0]
    for l in list(sc.world.node_tree.links):
        if l.to_socket==w:sc.world.node_tree.links.remove(l)
    gn.data.energy=0;bakteri_mat()
def s7(cold=False):
    mikro();w=sc.world.node_tree.nodes;bg=[x for x in w if x.type=='BACKGROUND'][0];bg.inputs[1].default_value=.9
    AR=mat('ark','#6b4216',.9,lek=.9,lekc='#a86f2a',tol=.5,e='#7a4a18',eg=.25);G().kutu((0,9,0),(60,.2,60)).nes('arka',AR);ZM=G().ekle(*(lambda X,Y:(np.c_[X.ravel(),Y.ravel(),-3.1+.35*gur2(X.ravel(),Y.ravel(),1.4)],[(i*50+j,(i+1)*50+j,(i+1)*50+j+1,i*50+j+1) for i in range(49) for j in range(49)]))(*np.meshgrid(np.linspace(-14,14,50),np.linspace(-6,9,50),indexing='ij'))).nes('dip',mat('dip','#7a4c1c',.5,tane=.6,tol=1.4,lek=.7,lekc='#b57d35',coat=.4))
    L1=lamba((-5,-6,7),700,'#fff0cf',3,(0,0,0));L2=lamba((6,2,3),420,'#ffb45e',2,(0,0,0));L3=lamba((-6,5,0),260,'#7fe0ff',2,(0,0,0))
    A,U=bakteri_ag(),bakteri_ag(True);g=np.random.default_rng(6);YR=[(0,-1.6,-1.0,1.25),(-2.1,.2,-1.55,1.),(2.15,.0,-1.5,1.05),(-1.35,1.6,.95,.95),(1.5,1.4,1.05,.95),(-3.1,2.4,.2,.9),(3.2,2.4,.3,.9),(0.1,3.,2.3,.85),(-2.2,4,3.2,.8),(2.4,4.,3.3,.8),(-3.6,4.5,-1.4,.9),(3.8,4.5,-1.2,.9),(0,4.6,-.4,.9),(-1.,5.5,4.7,.8),(1.7,5.5,5.3,.8)]
    BA=[nes(A,p[:3],(0,0,0),p[3]) for p in YR];Y=yemekler();KR=G().kure((0,0,0),1,0,10,ol=(1,.8,.75)).ag('kir',mat('kir','#e0a54a',.4,lek=.8,lekc='#c24e33',tol=2.,coat=.5));K=Toplar(34,.16,None,ag=KR);B=Toplar(80,.17,BALON('#ffe21a'));KAR=Toplar(60,.045,mat('kar','#eaf6ff',.4,e='#dff1ff',eg=1.2))
    b=Z['s8' if cold else 's7']['bas'];b1=b[1] if not cold else 0;b2=b[2] if not cold else 0
    def kare(u,t):
        so=ss(t,0,.55) if cold else 0.;renk(BM,'#35c9a5','#5f8fd8',so);bg.inputs[0].default_value=(*lv(lin('#b98a4a')[:3],lin('#5d86c8')[:3],so),1);L1.data.color=lv(lin('#fff0cf')[:3],lin('#a8ccff')[:3],so);L2.data.energy=420*(1-so*.8);renk(AR,'#6b4216','#2c4670',so);pr(AR)['Emission Color'].default_value=(*lv(lin('#7a4a18')[:3],lin('#27406e')[:3],so),1)
        for i,(o,p) in enumerate(zip(BA,YR)):
            f=tohum_kar(i)*6.28;o.data=U if (cold and t>.55+.06*(i%5)) else A
            if cold:tt=.045*sin(t*55+f)*ss(t,.2,.5);o.location=(p[0]+tt,p[1],p[2]-.12*so);o.rotation_euler=(.12*so,tt*.8,.15*sin(f));o.scale=(p[3]*(1+.04*so),)*3
            else:
                hop=.16*abs(sin(t*4.2+f));o.location=(p[0]+.12*sin(t*1.7+f),p[1],p[2]+hop);sq=.05*cos(2*(t*4.2+f));o.scale=(p[3]*(1-sq),p[3]*(1-sq),p[3]*(1+sq));o.rotation_euler=(0,.10*sin(t*4.2+f),.25*sin(t*1.3+f))
        def fk(i):
            j=i%len(YR);w=(t*(.9 if not cold else .0)+tohum_kar(i))%1;p=YR[j];g_=(1-so)*(1 if cold else ss(t,b2-.7,b2-.1));a=tohum_kar(i,2)*6.28;s=np.array([p[0]+2.4*cos(a),p[1]-1.4,p[2]+1.8*sin(a)]);e=np.array([p[0],p[1]-.52*p[3],p[2]+.2*p[3]]);q=s*(1-w)+e*w;return(*q,g_*(1-ss(w,.86,1))*ss(w,0,.15)*(.11+.09*tohum_kar(i,4)))
        K.kare(fk)
        def fb(i):
            j=i%len(YR);w=(t*.55+tohum_kar(i,5))%1;p=YR[j];g_=(1-so) if cold else ss(t,b2+.35,b2+.8);return(p[0]+.5*(tohum_kar(i,6)-.5)+.25*sin(w*9+i),p[1]+.1,p[2]+.9+w*5.5,g_*(.5+.9*tohum_kar(i,7))*ss(w,0,.12))
        B.kare(fb);KAR.kare(lambda i:((tohum_kar(i,1)-.5)*8,-2.5+5*tohum_kar(i,2),4.5-((t*.22+tohum_kar(i,3))%1)*8,so*(.6+tohum_kar(i,4))))
        k=ss(u)
        if cold:bak((lp(.4,-.1,k),lp(-9.2,-8.2,k),.4),(0,0,.45),30,(0,-2,-1),4.)
        else:
            q=ss(t,b1-.35,b1+.25);bak(lv((1.6,-13.2,1.6),(-.25,-9.4,.35),q),(0,0,lp(1.2,.45,q)),30,(0,-2,-1),4.)
    return kare
def s8():return s7(True)
def s9():
    bg,gn=ortam('gun',750);yer();agaclar(80,34,150);beton((0,2,-.05),(24,20,.14));T=tank(False,6.,5.4);K=Kubbe(6.,5.6);K.kur(.45);cimen(-12,12,-15.5,-8.2,18000,.13);ib=ibre_saat((-1.6,-6.6,3.55),1.6);B=nes(adam(),(2.05,-7.5,.02),(0,0,.12),1.6);kl=0
    ib2=ibre_saat((2.05,-7.5,4.15),.78);[None]
    HP=mat('hp','#f0661f',.3,coat=.4,e='#ff5a1a',eg=0.);q=G()
    for i,z in enumerate((.7,1.35)):q.boru([(6.28*cos(a),6.28*sin(a),z) for a in np.linspace(-pi*.98,-.02,70)],.16,0,12)
    q.nes('isi',HP);q=G()
    for x in(-6,6):q.kutu((x*1.0,-6.7,.35),(.3,.3,.7))
    IS=Toplar(26,.07,mat('isp','#ffb36b',.4,e='#ff8a3a',eg=2.5));s_='='
    es=yazi('=',1.1,mat('es','#ffffff',.4,e='#ffffff',eg=.6),(.62,-7.8,4.1),kal=.05)
    def kare(u,t):
        k=ss(t,.35,1.7);w=.02*sin(t*9)*k;ibre(ib,lp(.12,.57,geri(k) if k<1 else 1)+w*.3);ibre(ib2,lp(.4,.56,ss(t,1.2,1.9))+w*.3);isik(HP,1.1*ss(t,.3,1.1)*(1+.15*sin(t*5)));K.kur(.45,0,t);B.rotation_euler=(0,.02*sin(t*3),.12+.05*sin(t*2));q_=geri(ss(t,1.35,1.75));es.scale=(max(q_,.001),)*3
        IS.kare(lambda i:(lambda w,a:(6.3*cos(a),6.3*sin(a),1.5+w*2.2,ss(t,.6,1.2)*sin(w*pi)))((t*.7+tohum_kar(i))%1,-pi*(.1+.8*tohum_kar(i,1))));e=ss(u);bak(lv((-2.2,-20.4,3.0),(.8,-19.2,3.4),e),lv((-.1,-6,2.75),(.1,-6,2.95),e),32)
    return kare
def s10():
    bg,gn=ortam('gun',750);yer();agaclar(80,40,150);beton((0,2,-.05),(19,19,.14));cimen(-15,15,-17,-7.7,24000,.15);tank();C=Corba(5.6,-1.9);R=karistir();R.location=(0,1.2,0);K=Kubbe(6.,5.2);VN=G().torna([(5.9,5.1),(6.16,5.1),(6.16,5.42),(5.9,5.42)],n=72).nes('halka',mat('hal','#dfe5e8',.3,.8));B=Toplar(150,.17,BALON('#ffe21a'));bakteri_mat();A=bakteri_ag();BA=[nes(A,((i-2.5)*1.7+(i%2)*.3,-2.6,.95+1.15*((i*7)%3)/1.4),(0,0,0),.52) for i in range(6)];b1,b2=Z['s10']['bas'][1:];Y_=yazi('BİYOGAZ',2.2,mat('by','#ff7a00',.4,e='#ff7a00',eg=.35),(0,-6.6,7.4),kal=.12);lamba((0,-10.5,3.0),420,'#fff0d8',2,(0,0,2.8));ad=nes(adam(),(7.7,-5.5,.02),(0,0,-.5),1.15)
    def kare(u,t):
        C.kur(3.4,t,.07,2.5);R.rotation_euler=(0,0,t*1.4);k=geri(ss(t,b1-.2,b1+1.8));K.kur(lp(.06,1.05,k),0,t)
        for i,o in enumerate(BA):o.location.z=.95+1.0*((i*7)%3)/1.4+.18*abs(sin(t*4+i));o.rotation_euler=(0,.12*sin(t*4+i),.3*sin(t+i))
        def f(i):
            w=(t*.42+tohum_kar(i))%1;x=(tohum_kar(i,1)-.5)*9.6;return(x+.2*sin(w*12+i),-1.98-.2*tohum_kar(i,3),.4+w*(3.1 if i%4 else 4.4),(.4+.8*tohum_kar(i,2))*ss(w,0,.1)*(1-ss(w,.96,1)))
        B.kare(f);q=geri(ss(t,b2-.05,b2+.35));Y_.scale=(max(q,.001),)*3;Y_.location=(.2,-1,10.7);e=ss(t,b1-.4,b1+1.6);bak(lv((-1.2,-14.2,2.8),(2.2,-23.5,6.6),e),lv((0,-1,2.4),(0,0,5.6),e),30);ad.rotation_euler=(-.05*e,0,-.5)
    return kare
def s11():
    """cam boruda gaz ve zehir; sonra paslanan piston"""
    bg,gn=ortam('gun',9e4);bg.inputs[1].default_value=.6;G().kutu((20,8,0),(110,.2,40)).nes('ark',mat('ark','#2f6f63',.8,lek=.3,tol=.4));G().kutu((20,0,-6.2),(110,30,.2)).nes('zem',mat('zem','#7d8a86',.6,lek=.3,tol=.6));lamba((-5,-7,7),900,'#fff2dc',3,(0,0,0));lamba((6,-3,4),500,'#ffd2a0',2,(0,0,0));lamba((0,5,5),300,'#bfe8ff',3,(0,2,0))
    CAM=mat('cam','#e6f7ff',.03,alfa=.16,coat=1.);q=G();q.torna([(1.5,-4.2),(1.5,4.2)],n=48,rot=(0,pi/2,0));q.nes('cb',CAM);q=G()
    for s in(-1,1):q.torna([(1.45,0),(1.85,0),(1.85,.4),(1.45,.4)],(s*4.2-.2,0,0),(0,pi/2,0),48,0);q.torna([(1.5,0),(1.5,9)],(s*4.2+(0 if s>0 else -9),0,0),(0,pi/2,0),48,1);[q.sil((s*4.2+s*.25,1.67*cos(a),1.67*sin(a)),.09,.16,2,(0,pi/2,0),8) for a in np.linspace(0,2*pi,13)[:12]]
    q.nes('fla',[mat('fl','#d5dadd',.3,.85),mat('bo',TUR,.35,coat=.4),mat('ci','#7c858c',.3,.9)],.03);GZ=Toplar(90,.2,mat('gz','#ffe21a',.2,coat=1.,e='#ffd000',eg=.4,alfa=.8))
    # zehir: mor, kızgın yüzlü
    q=G().kure((0,0,0),1,0,22)
    for i in range(14):
        a=2.4*i;z=1-2*(i+.5)/14;r=math.sqrt(1-z*z);d=np.array([r*cos(a),r*sin(a),z]);q.boru([d*.9,d*1.35],np.array([.16,.02]),0,7)
    for s in(-1,1):q.kure((s*.33,-.86,.15),.24,1,14);q.kure((s*.30,-1.06,.12),.11,2,10);q.boru([(s*.58,-1.0,.52),(s*.12,-1.08,.30)],.07,2,6)
    q.boru([(.3*cos(a),-1.0,-.52+.2*sin(a)) for a in np.linspace(.2,pi-.2,8)],.05,2,6);ZA=q.ag('zeh',[mat('zm',ZEH,.35,coat=.5,e=ZEH,eg=.25),mat('zb','#ffffff',.2,coat=1.),mat('zs','#1a0f22',.3)]);ZZ=[nes(ZA,(0,0,-99)) for _ in range(9)]
    # piston sahnesi x=40
    X=40;PS=mat('ps','#d7dde1',.22,.95,tane=.0,tol=3,lek=.01);px=pr(PS);PM=mat('pas','#9a4a1c',.9,tane=1.,tol=5,lek=.8,lekc='#d07a2c');q=G().torna([(.01,1.3),(1.75,1.3),(1.8,1.22),(1.8,1.0),(1.7,1.0),(1.7,.88),(1.8,.88),(1.8,.66),(1.7,.66),(1.7,.54),(1.8,.54),(1.8,-1.2),(1.5,-1.2),(1.4,.3),(.01,.3)],n=64);q.kutu((0,0,-2.4),(.75,.5,3.2),0);q.torna([(.3,-.3),(.8,-.3),(.8,.3),(.3,.3),(.3,-.3)],(0,0,-4.0),(pi/2,0,0),36);pme=q.ag('pis',PS,.02)
    # pas karışımı: gürültü eşiği animasyonlu
    n=PS.node_tree.nodes;L=PS.node_tree.links;P=[x for x in n if x.type=='BSDF_PRINCIPLED'][0];tc=n.new('ShaderNodeTexCoord');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.7;no.inputs['Detail'].default_value=7;L.new(tc.outputs['Object'],no.inputs['Vector']);mr=n.new('ShaderNodeMapRange');L.new(no.outputs['Fac'],mr.inputs[0]);cr=n.new('ShaderNodeMix');cr.data_type='RGBA';cr.inputs[6].default_value=lin('#d7dde1');no2=n.new('ShaderNodeTexNoise');no2.inputs['Scale'].default_value=7;L.new(tc.outputs['Object'],no2.inputs['Vector']);r2=n.new('ShaderNodeValToRGB');r2.color_ramp.elements[0].color=lin('#5c2410');r2.color_ramp.elements[1].color=lin('#d9822f');r2.color_ramp.elements[0].position=.35;r2.color_ramp.elements[1].position=.65;L.new(no2.outputs['Fac'],r2.inputs[0]);L.new(mr.outputs[0],cr.inputs[0]);L.new(r2.outputs[0],cr.inputs[7]);L.new(cr.outputs[2],P.inputs['Base Color']);iv=n.new('ShaderNodeMapRange');iv.inputs[3].default_value=.95;iv.inputs[4].default_value=0.;L.new(mr.outputs[0],iv.inputs[0]);L.new(iv.outputs[0],P.inputs['Metallic']);iv2=n.new('ShaderNodeMapRange');iv2.inputs[3].default_value=.2;iv2.inputs[4].default_value=.95;L.new(mr.outputs[0],iv2.inputs[0]);L.new(iv2.outputs[0],P.inputs['Roughness'])
    pis=nes(pme,(X,0,.6),(0,0,.35));q=G().torna([(1.86,-3.6),(1.86,4.2),(2.5,4.2),(2.5,-3.6),(1.86,-3.6)],n=48,a0=.0,a1=pi);[q.torna([(2.5,z),(2.9,z),(2.9,z+.14),(2.5,z+.14)],n=48,a0=0,a1=pi) for z in np.arange(-3,4,.5)];q.nes('sil',mat('sil','#5c6a75',.45,.6)).location=(X,0,0);lamba((X-5,-7,6),900,'#fff2dc',3,(X,0,0));lamba((X+6,-3,3),500,'#ffd2a0',2,(X,0,0));lamba((X,-6,-3),150,'#d0b0ff',3,(X,0,0))
    b1,b2=Z['s11']['bas'][1:]
    def kare(u,t):
        if t<b2-.12:
            GZ.kare(lambda i:(lambda w,a,r:(-6+w*12,r*cos(a),r*sin(a)+.1*sin(w*9+i),.6+.8*tohum_kar(i,3)))((t*.28+tohum_kar(i))%1,tohum_kar(i,1)*6.28,1.15*math.sqrt(tohum_kar(i,2))))
            for i,z in enumerate(ZZ):w=(t*.17+i/9+.05)%1;k=geri(ss(t,b1-.15+i*.04,b1+.3+i*.04));z.location=(-5.4+w*10.8,-.55+.5*sin(i*2.2),.85*sin(i*1.9)+.08*sin(t*3+i));z.scale=(max(.001,.36*k*(1+.05*sin(t*9+i))),)*3;z.rotation_euler=(.1*sin(t*2+i),.2*sin(t*3+i),.25*sin(t+i))
            k=ss(t,b1-.3,b1+.7);bak(lv((-1.2,-12.5,1.6),(.3,-8.2,.5),k),(0,0,lp(-.2,-.1,k)),30,eg=lp(.62,.42,k))
        else:
            q=cl((t-b2)/1.9);e=lp(.80,.30,ss(q,.05,.95));mr.inputs[1].default_value=e;mr.inputs[2].default_value=e+.07;hz=lp(1,.12,ss(q,.2,.9));fa=b2+(t-b2)*lp(1,.55,q);pis.location=(X,0,.5+1.1*sin((fa-b2)*9)*lp(1,.35,q)+.03*sin(t*60)*q);GZ.kare(lambda i:(0,0,-99,0))
            for i,z in enumerate(ZZ):a=i*.7+t*1.1;z.location=(X+2.2*cos(a)*(1-.0),-1.7-.5*sin(a),2.6+.6*sin(i*2.1)-.8*q+.12*sin(t*5+i));z.scale=(.3,)*3;z.rotation_euler=(0,.2*sin(t*4+i),.0)
            bak((X+lp(-1.6,1.4,q),-11.8,lp(4.6,3.9,q)),(X,0,1.0),32)
    return kare
def s12():
    bg,gn=ortam('gun',9e4);bg.inputs[1].default_value=.65;G().kutu((0,8,0),(60,.2,40)).nes('ark',mat('ark','#d9d2be',.85,lek=.2,tol=.4));q=G();[q.kutu((x,7.85,0),(.2,.1,40)) for x in np.arange(-14,15,2.)];q.nes('oluk',mat('olk','#c6bfaa',.8));G().kutu((0,0,-4.7),(60,30,.2)).nes('zem',mat('zem','#8b928f',.6,lek=.3,tol=.6));lamba((-5,-8,7),1000,'#fff2dc',3,(0,0,0));lamba((6,-4,3),500,'#ffd2a0',2,(0,0,0));lamba((0,4,6),300,'#bfe8ff',3,(0,1,0))
    CAM=mat('cam','#e6f7ff',.03,alfa=.13,coat=1.);G().torna([(2.4,-2.7),(2.4,2.7)],n=64).nes('cam',CAM);q=G()
    for s in(-1,1):q.torna([(2.35,s*2.7-.18),(2.75,s*2.7-.18),(2.75,s*2.7+.18),(2.35,s*2.7+.18)],n=64,m=0);[q.sil((2.6*cos(a),2.6*sin(a),s*2.7),.09,.5,0,n=8) for a in np.linspace(0,2*pi,17)[:16]]
    q.kure((0,0,2.8),2.42,1,48,z0=0,ol=(1,1,.42));q.kure((0,0,-2.8),2.42,1,48,z1=0,ol=(1,1,.42));[q.kutu((2.0*cos(a),2.*sin(a),-4.0),(.28,.28,1.4),1) for a in(.8,2.35,3.93,5.5)];q.boru(kose_yol([(-9,0,-4.05+.4),(-.0,0,-4.05+.4),(0,0,-3.6)],.01,2),.42,2,24);q.boru(kose_yol([(0,0,3.7),(0,0,4.9),(9,0,4.9)],.8),.42,3,24);q.nes('kap',[mat('fl','#d5dadd',.3,.85),mat('kp',YES,.4,coat=.4),mat('b1',TUR,.35,coat=.4),mat('b2','#ffd23f',.35,coat=.4)],.02)
    # pas talaşları
    g=np.random.default_rng(4);PM=mat('pas','#a4501d',.85,tane=.6,tol=4,lek=.9,lekc='#d8812e');q=G();N=[]
    for i in range(330):
        r=2.05*math.sqrt(g.random());a=g.uniform(0,6.28);c=np.array([r*cos(a),r*sin(a),g.uniform(-1.75,1.75)]);N.append(c);k=int(g.integers(3))
        if k==0:q.boru([(.26*cos(b)*1.,.26*sin(b),b*.05) for b in np.linspace(0,7,16)],.05,0,6)
        elif k==1:q.kutu((0,0,0),(.55,.2,.06))
        else:q.boru(egri(g.normal(0,.22,(4,3)),10),.055,0,6)
        q.v[-1]=q.v[-1]@np.array(Euler(tuple(g.uniform(0,6,3))).to_matrix()).T+c
    q.nes('talas',PM);T=G().sil((0,0,-1.95),2.36,.08,0,n=48).sil((0,0,1.95),2.36,.08,0,n=48).nes('izg',mat('izg','#aab2b8',.4,.8));GZ=Toplar(110,.17,mat('gz','#ffe21a',.2,coat=1.,e='#ffd000',eg=.5))
    q=G().kure((0,0,0),1,0,22)
    for i in range(14):
        a=2.4*i;z=1-2*(i+.5)/14;r=math.sqrt(1-z*z);d=np.array([r*cos(a),r*sin(a),z]);q.boru([d*.9,d*1.35],np.array([.16,.02]),0,7)
    for s in(-1,1):q.kure((s*.33,-.86,.15),.24,1,14);q.kure((s*.33,-1.06,.18),.11,2,10)
    q.kure((0,-.95,-.38),.17,2,10,ol=(1,.5,1.2));ZA=q.ag('zeh',[mat('zm',ZEH,.35,coat=.5,e=ZEH,eg=.3),mat('zb','#ffffff',.2,coat=1.),mat('zs','#1a0f22',.3)]);ZZ=[nes(ZA,(0,0,-99)) for _ in range(16)];b1=Z['s12']['bas'][1];HD=[(1.75*cos(-pi/2+d),1.95*sin(-pi/2+d)-.05,z) for d,z in zip(np.tile([-.75,-.25,.25,.75],4)+np.repeat([.1,-.1,.1,-.1],4),np.repeat([-1.5,-.7,.15,1.],4))]
    def kare(u,t):
        def f(i):
            w=(t*.34+tohum_kar(i))%1;a=tohum_kar(i,1)*6.28;r=2.0*math.sqrt(tohum_kar(i,2));a=-abs(a%pi) if i%3 else a;x,y=r*cos(a),r*sin(a)
            y=min(y,-1.2*tohum_kar(i,4)-.9) if i%2 else y
            if x*x+y*y>4.4:q=2.1/math.hypot(x,y);x*=q;y*=q
            gg=ss(t,.3,1.);k=ss(w,0,.15)*(1-ss(w,.85,1));return(x*k,y*k,-3.3+w*7.0,gg*(.7+.5*tohum_kar(i,3)))
        GZ.kare(f)
        for i,(z,h) in enumerate(zip(ZZ,HD)):
            t0=.55+i*.17;w=ss(t,t0,t0+1.15);y=np.array([0,-.3,-3.4]);m_=np.array([h[0]*.6,h[1],-2.4]);q=(1-w)**2*y+2*w*(1-w)*m_+w*w*np.array(h);z.location=q+(0,0,.03*sin(t*30+i)*(w>=1)*math.exp(-(t-t0-1.15)*3));z.scale=(max(.001,.27*ss(t,t0,t0+.2)*(1+.25*math.exp(-((t-t0-1.15)/.08)**2))),)*3;z.rotation_euler=(0,.2*sin(t*2+i),h[0]*.35)
        k=ss(t,b1+1.1,b1+2.4);e=ss(t,0,1.6);bak(lv(lv((-3.2,-16,-.5),(-.6,-12.2,.2),e),(2.2,-15.6,2.4),k),lv((0,0,-.2),(.6,0,1.2),k),30)
    return kare
# ---------- motor odası
def oda():
    bg,gn=ortam('gun',9e4,False);bg.inputs[1].default_value=.4;gn.data.energy=0;G().kutu((0,5,3),(60,.3,14),0).kutu((0,0,-2.6),(60,30,.2),1).nes('oda',[mat('od','#2d6a58',.7,lek=.2,tol=.3),mat('ozm','#8d9490',.35,lek=.3,tol=.5,coat=.4)]);q=G();[q.kutu((x,4.8,3),(.22,.12,14)) for x in np.arange(-20,30,2.5)];q.nes('ol',mat('ol','#255a4a',.7));q=G();[q.kutu((x,2.8,7.6),(5,.35,.16)) for x in(-5,2,9,16)];q.nes('fl',mat('flo','#fff4d8',.3,e='#ffe3ae',eg=9));lamba((-4,-8,8),1100,'#fff0d8',3,(0,0,0));lamba((9,-7,7),1000,'#ffe2bf',3,(8,0,0));lamba((3,-6,-1),160,'#ffc890',3,(3,0,0))
def motor():
    """4 silindirli kesit motor; kare(aci) döndürür"""
    q=G();q.kutu((0,.55,-1.75),(7.4,2.2,.9),0);q.kutu((0,1.75,.8),(7.4,.3,4.6),0);[q.kutu((x,.55,.9),(.24,2.2,3.4),0) for x in(-3.6,-1.8,0,1.8,3.6)];q.kutu((0,.55,2.95),(7.6,2.3,.75),1);[q.sil((x,-.2,3.5),.16,.7,2) for x in(-2.7,-.9,.9,2.7)];q.boru([(-3.4,1.2,3.75),(3.6,1.2,3.75)],.26,3,18);[q.boru(kose_yol([(x,1.2,3.75),(x,.5,3.75),(x,.5,3.3)],.2),.13,3,12) for x in(-2.7,-.9,.9,2.7)];q.boru(kose_yol([(-3.4,1.2,3.75),(-5.2,1.2,3.75),(-5.2,1.2,9)],.5),.26,3,18);q.kutu((0,.55,-2.3),(7.8,2.5,.3),4);[q.sil((x,.0,-.95+.0),.3,.3,4,(0,pi/2,0)) for x in(-3.6,-1.8,0,1.8,3.6)]
    q.nes('blok',[mat('mb',YES,.4,coat=.35,lek=.2,tol=1.5),mat('mk','#c9cfd3',.35,.75),mat('bj','#f4f1e6',.3),mat('gb','#ffd23f',.35,coat=.4),mat('mt','#3a4147',.5,.5)],.04)
    SM=mat('pss','#dfe4e7',.2,.95);pm=G().torna([(.01,.42),(.7,.42),(.72,.36),(.72,.24),(.67,.24),(.67,.16),(.72,.16),(.72,-.4),(.01,-.4)],n=36).sil((0,0,-.1),.14,1.1,0,(pi/2,0,0)).ag('p4',SM);X=(-2.7,-.9,.9,2.7);F=(0,pi,pi,0);PS=[nes(pm,(x,.3,1)) for x in X];bi=[nes(G().boru([(0,0,0),(0,0,1)],.13,0,10).ag('biy',mat('biy','#9aa4ab',.3,.9)),(x,-.35,0)) for x in X]
    q=G();r=.62
    for x,f in zip(X,F):
        d=r*(1 if f==0 else -1);[q.levha([(-.3,-.75*(1 if d>0 else -1)),(.3,-.75*(1 if d>0 else -1)),(.26,d+.22*(1 if d>0 else -1)),(-.26,d+.22*(1 if d>0 else -1))][::1 if d>0 else -1],.2,0,(0,0,0),(0,0,pi/2)) or q.v.__setitem__(-1,q.v[-1]+np.array([x+s*.42,0,0])) for s in(-1,1)];q.sil((x,0,d),.16,.8,1,(0,pi/2,0),16)
    q.sil((0,0,0),.2,8.6,1,(0,pi/2,0),20);q.torna([(.01,-.22),(1.35,-.22),(1.45,-.12),(1.45,.12),(1.35,.22),(.01,.22)],(4.45,0,0),(0,pi/2,0),56,0);[q.sil((4.45-.24,.95*cos(a),.95*sin(a)),.2,.06,2,(0,pi/2,0),16) for a in np.linspace(0,2*pi,7)[:6]];kr=q.nes('krank',[mat('kr','#7f8a92',.3,.9),mat('kr2','#e3e7ea',.2,.95),mat('kr3',TUR,.4)],.02);kr.location=(0,-.35,-.95)
    AL=[(mat('al%d'%i,'#ffb340',.4,e='#ff9a2e',eg=0.,alfa=.0),) for i in range(4)];AO=[nes(G().torna([(.01,0),(.66,0),(.66,1.),(.01,1.)],n=24).ag('alv',a[0]),(x,.3,1.6)) for x,a in zip(X,AL)];LL=[lamba((x,-.9,2.2),0,'#ffa040',.3,tip='POINT') for x in X];S=(0,2,3,1)
    def don(a):
        kr.rotation_euler=(-a,0,0)
        for i,(x,f) in enumerate(zip(X,F)):
            y=r*sin(a+f);z=-.95+r*cos(a+f);h=2.05;pz=z+math.sqrt(h*h-y*y);PS[i].location=(x,.3,pz);p,q_=Vector((x,-.35+y,z)),Vector((x,-.35,pz-.1));d=q_-p;bi[i].location=p;bi[i].rotation_euler=d.to_track_quat('Z','Y').to_euler();bi[i].scale=(1,1,d.length)
            w=((a/(4*pi)+[0,.75,.25,.5][i])%1);g=ss(w,0,.02)*(1-ss(w,.08,.22));AO[i].location=(x,.3,pz+.42);AO[i].scale=(1,1,max(.01,2.6-pz-.42));isik(AL[i][0],14*g);pr(AL[i][0])['Alpha'].default_value=.85*g;LL[i].data.energy=160*g
    return don
def jenerator(X=9.):
    q=G();q.torna([(1.75,-2.),(2.15,-2.),(2.15,2.),(1.75,2.),(1.75,-2.)],(X,0,-.95),(0,pi/2,0),56,0,a0=-pi*.02+pi*0,a1=pi*1.02+0) ;q.v[-1]=q.v[-1]
    [q.torna([(2.15,x),(2.3,x),(2.3,x+.1),(2.15,x+.1)],(X,0,-.95),(0,pi/2,0),56,0,a0=-.06,a1=pi+.06) for x in np.linspace(-1.8,1.7,8)];q.kutu((X,.3,-2.45),(4.6,3.,.4),2);[q.kutu((X+s*2.4,.0,-1.85),(.35,1.6,1.6),2) for s in(-1,1)]
    for i in range(9):
        a=pi*(i+.5)/9
        q.torna([(1.42,-1.6),(1.72,-1.6),(1.72,1.6),(1.42,1.6),(1.42,-1.6)],(X,0,-.95),(0,pi/2,0),6,1,a0=a-.13,a1=a+.13)
        for s in(-1,1):q.boru([(X+s*1.6,1.57*sin(b)*1.,-.95+1.57*cos(b)*-1*-1) for b in np.linspace(a-.13,a+.13,5)],.14,1,8)
    o=q.nes('jen',[mat('jg','#2f7fb8',.38,coat=.4),mat('bak','#e0793a',.25,.9,tane=.5,tol=9,ezme=(.3,6,6)),mat('ja','#3a4147',.5,.5)],.02)
    q=G();q.sil((0,0,0),.24,6.2,2,(0,pi/2,0),20)
    for i in range(4):
        a=pi/2*i;q.torna([(.3,-1.5),(1.22,-1.5),(1.3,-1.4),(1.3,1.4),(1.22,1.5),(.3,1.5)],(0,0,0),(0,pi/2,0),10,i%2,a0=a-.5,a1=a+.5)
        for s in(-1,1):q.ekle([(s*1.5,.3*sin(b)*-0+.3*cos(b),.3*sin(b)) for b in(a-.5,a+.5)]+[(s*1.5,1.22*cos(b),1.22*sin(b)) for b in np.linspace(a+.5,a-.5,8)],[tuple(range(10))],i%2)
    rt=q.nes('rot',[mat('rk','#e23b33',.35,coat=.5),mat('rm','#3d7fe0',.35,coat=.5),mat('mi','#dfe4e7',.2,.95)]);rt.location=(X,0,-.95);return rt
def s13():
    oda();d=motor();jenerator()
    def kare(u,t):
        d(1.2+t*9.5);k=ss(u);bak(lv((-5.6,-13.2,3.4),(-1.6,-12.0,2.3),k),lv((-.6,0,1.0),(.0,0,1.0),k),30)
    return kare
def s14():
    oda();d=motor();rt=jenerator();b1=Z['s14']['bas'][1];P=kose_yol([(9,-1.2,-2.2),(9,-2.4,-2.42),(12.4,-2.4,-2.42),(14.2,-1,-2.42),(14.2,3.6,-2.42),(14.2,4.5,-1),(14.2,4.5,8)],.6);G().boru(P,.17,0,14).nes('kab',mat('kab','#20252a',.4,coat=.4));lamba((9,-5,1.5),260,'#fff0d8',2,(9,0,-1));KP=Toplar(16,.24,mat('kp','#fff3b0',.3,e='#ffd84a',eg=16))
    SM=mat('sim','#ffffff',.3,e='#ffe35a',eg=0.);SI=[]
    for i in range(7):SI.append(nes(G().ag_dummy() if False else G().boru([(0,0,0),(1,0,0)],.03,0,6).ag('s',SM),(0,0,-99)))
    q=G().kutu((14.2,4.55,1.2),(1.7,.5,2.4),0).kutu((14.2,4.28,1.55),(1.1,.06,.9),1);q.nes('pano',[mat('pn','#d9dde0',.4),mat('pe','#143024',.2,e='#54ff9a',eg=0.6)],.03);sm=G().levha([(.12,.55),(-.3,-.08),(-.02,-.08),(-.12,-.55),(.3,.08),(.02,.08)][::-1],.06).nes('yld',mat('yl','#ffd21f',.3,e='#ffc81f',eg=2.5));sm.location=(9,-2.6,3.0);sm.rotation_euler=(0,0,0);me=[]
    def kare(u,t):
        a=1.2+2.5*9.5+t*9.5;d(a);rt.rotation_euler=(-a,0,0);g=ss(t,b1-.35,b1+.1)
        for i,k in enumerate(KP.o):w=(t*.55+i/16)%1;k.location=yolda(P,w);k.scale=(max(.001,g),)*3
        for i,o in enumerate(SI):
            f=int(t*18)+i*7;aa=pi*(.05+.9*tohum_kar(f,1))+pi;x=9+3*(tohum_kar(f,2)-.5);o.location=(x,1.36*cos(aa)*-1*-.9,-.95-1.36*sin(aa)*-1*-1*-1*-1);o.location=(x,-1.0*abs(cos(aa)),-.95+1.36*(tohum_kar(f,3)*1.0));o.scale=(.5*g,g,g) if g>.01 else (.001,)*3;o.rotation_euler=(0,tohum_kar(f,4)*3,tohum_kar(f,5)*3)
        isik(SM,20*g);q=geri(ss(t,b1,b1+.4))*(1+.05*sin(t*8));sm.scale=(max(.001,2.*q),)*3;k=ss(t,.2,b1-.1);e=ss(t,b1,b1+1.6);bak(lv(lv((1.5,-12.4,2.0),(7.9,-9.6,1.5),k),(10.0,-11.4,2.0),e),lv(lv((2.4,0,.5),(8.4,0,.0),k),(9.2,0,.5),e),30)
    return kare
def s15():
    """motordan çıkan sıcak su turuncu boruyla tanka; bakteriler ısınıp uyanıyor"""
    bg,gn=ortam('gun',750);yer();agaclar(80,40,150);beton((4,2,-.05),(34,19,.14));cimen(-14,22,-12.5,-7.7,20000,.14);tank();C=Corba(5.6,-1.9);K=Kubbe(6.,5.2);K.kur(.9);G().torna([(5.9,5.1),(6.16,5.1),(6.16,5.42),(5.9,5.42)],n=72).nes('halka',mat('hal','#dfe5e8',.3,.8));bakteri_mat();A,U=bakteri_ag(),bakteri_ag(True);BA=[nes(A,((i-3)*1.35,-2.75-.35*(i%2),1.3+1.05*(i%2)),(0,0,0),.62) for i in range(7)]
    q=G().kutu((14.5,1,.25),(8,5,.5),1);q.kutu((14.5,3.4,3),(8,.25,5.4),0).kutu((18.4,1,3),(.25,5,5.4),0).kutu((14.5,1,5.75),(8.8,5.8,.3),2);q.nes('kulube',[mat('ku',KRE,.75),mat('kt','#8d9490',.7),mat('kc',YES,.5)],.04);don=motor();ms=[o for o in D.objects if o.name.split('.')[0] in('blok','p4','biy','krank','alv')];E=D.objects.new('E',None);sc.collection.objects.link(E);[setattr(o,'parent',E) for o in ms];E.scale=(.78,)*3;E.location=(14.6,.9,2.35);[D.objects.remove(o) for o in list(D.objects) if o.type=='LIGHT' and o.data.type=='POINT'] if False else None
    ls=[o for o in D.objects if o.type=='LIGHT' and o.data.type=='POINT'];[setattr(o,'parent',E) for o in ls];HP=mat('hp','#f0661f',.3,coat=.4,e='#ff5a1a',eg=.5);SB=mat('sb','#3f8fd6',.3,coat=.4);P=kose_yol([(11.4,-.7,1.6),(9.6,-.7,1.6),(9.6,-3.2,.55),(6.2,-3.2,.55),(4.6,-2.6,.55),(-4.6,-2.6,.55),(-4.6,-2.6,.95)],.5);G().boru(P,.2,0,14).nes('sic',HP);T=Toplar(22,.27,mat('st','#ffd08a',.3,e='#ff7a1f',eg=7.));B=Toplar(60,.16,BALON('#ffe21a'));b1=Z['s15']['bas'][1];IS=Toplar(22,.09,mat('isp','#ffb36b',.4,e='#ff8a3a',eg=3.))
    def kare(u,t):
        don(t*9.5);C.kur(3.4,t,.06,2.5);K.kur(.9,0,t)
        for i,o in enumerate(T.o):w=i/22+(t*.12)%(1/22);on=ss(t,.3,b1+1.1)*1.05;o.location=yolda(P,w);o.scale=(max(.001,ss(on-w,0,.05)),)*3
        so=1-ss(t,b1+.9,b1+1.6);renk(BM,'#35c9a5','#5f8fd8',so)
        for i,o in enumerate(BA):f=i*1.3;w=t>b1+1.0+.08*i;o.data=A if w else U;tt=0 if w else .03*sin(t*55+f);h=.2*abs(sin(t*4.4+f)) if w else 0;o.location=((i-3)*1.35+tt,-2.75-.35*(i%2),1.45+1.05*(i%2)+h);o.rotation_euler=(0,.12*sin(t*4.4+f) if w else .1*sin(f),.2*sin(f))
        B.kare(lambda i:(lambda w:((tohum_kar(i,1)-.5)*9,-2.1,1.4+w*2.1,(1-so)*(.5+.7*tohum_kar(i,2))*ss(w,0,.1)))((t*.5+tohum_kar(i))%1));IS.kare(lambda i:(lambda w:((tohum_kar(i,1)-.5)*8.6,-2.7,.7+w*1.6,(1-so)*sin(w*pi)))((t*.8+tohum_kar(i,4))%1))
        k=ss(t,b1-.5,b1+1.3);bak(lv((11.8,-11.8,3.6),(-.4,-14.2,3.0),k),lv((13.4,0,2.3),(0,-1,2.5),k),30)
    return kare
def s16():
    bg,gn=ortam('gun',750);yer('#5f8f3a','#86a94a');agaclar(80,46,150);tk=tank(False,5.,4.2);tk.location=(-10,42,0);k=Kubbe(5.,4.4);k.kur(.8);k.o.location=(-10,42,0);TP=mat('top','#6b4526',.95,tane=1.,tol=4,lek=.6,lekc='#4a2d17');nx,ny=150,110;X,Y=np.meshgrid(np.linspace(-14,14,nx),np.linspace(-5,30,ny),indexing='ij');Zz=.22*np.abs(np.cos(X*pi/2.6))**.7+.05*gur2(X*3,Y*3,1.3)+.03;G().ekle(np.c_[X.ravel(),Y.ravel(),Zz.ravel()],[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]).nes('tarla',TP);cimen(-14,14,-9,-5.2,5000,.25)
    # karpuz: çizgili
    KM=mat('kpz','#3f9a3f',.3,coat=.6);n=KM.node_tree.nodes;L=KM.node_tree.links;P=[x for x in n if x.type=='BSDF_PRINCIPLED'][0];tc=n.new('ShaderNodeTexCoord');wv=n.new('ShaderNodeTexGradient');wv.gradient_type='RADIAL';L.new(tc.outputs['Object'],wv.inputs[0]);no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=5.;L.new(tc.outputs['Object'],no.inputs['Vector']);ma=n.new('ShaderNodeMath');ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=2*pi*9;L.new(wv.outputs['Fac'],ma.inputs[0]);m2=n.new('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=3.2;L.new(no.outputs['Fac'],m2.inputs[0]);L.new(m2.outputs[0],ma.inputs[2]);si=n.new('ShaderNodeMath');si.operation='SINE';L.new(ma.outputs[0],si.inputs[0]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin('#1f5c2a');r.color_ramp.elements[1].color=lin('#8cc85a');r.color_ramp.elements[0].position=.42;r.color_ramp.elements[1].position=.6;mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;L.new(si.outputs[0],mr.inputs[0]);L.new(mr.outputs[0],r.inputs[0]);L.new(r.outputs[0],P.inputs['Base Color'])
    km=G().kure((0,0,0),.62,0,36,ol=(1,1,.88)).boru([(0,0,.52),(.05,0,.7),(.16,.05,.76)],.04,1,7).ag('kpz',[KM,mat('ksp','#6f8f3a',.6)]);YM=mat('yap','#4fa03a',.55,lek=.5,lekc='#7cc24e',tol=3,sss=.05);g=np.random.default_rng(8)
    def bitki():
        q=G()
        for i in range(11):
            a=i*2.4;L_=g.uniform(.45,1.0);d=np.array([cos(a),sin(a)]);h=g.uniform(.2,.5);q.boru(egri([(0,0,0),(*d*L_*.5,h),(*d*L_,h*.8)],7),.025,0,5);pts=[(0,0),(.16,.1),(.13,.22),(.27,.24),(.2,.4),(.1,.42),(0,.6),(-.1,.42),(-.2,.4),(-.27,.24),(-.13,.22),(-.16,.1)];sc_=g.uniform(.7,1.1);V=[((x*-d[1]+z*d[0])*sc_+d[0]*L_*.85,(x*d[0]+z*d[1])*sc_+d[1]*L_*.85,h*.8+.06*abs(x)*4-.12*z) for x,z in pts];q.ekle(V+[(d[0]*(L_*.85+.25),d[1]*(L_*.85+.25),h*.8-.05)],[(j,(j+1)%12,12) for j in range(12)],0)
        return q.ag('bit',YM)
    BT=[bitki() for _ in range(3)];BI=[]
    for i,x in enumerate((-5.2,-2.6,0,2.6,5.2)):
        for j in range(9):y=-2.6+j*2.5+(i%2)*.7;BI.append((nes(BT[(i+j)%3],(x,y,.24),(0,0,g.uniform(0,6))),nes(km,(x+.55*(1 if j%2 else -1),y-.62,.55),(0,.3*(1 if j%2 else -1),g.uniform(0,6))),y,abs(x)))
    # gübre hortumu: üst boru + damlalar
    q=G().boru([(-14,0,0),(14,0,0)],.13,0,14);[q.boru([(x,0,0),(x,0,-.5)],.07,1,10) for x in np.arange(-13,13.1,1.3)];[q.sil((s*7,0,-1.6),.5,.24,2,(0,pi/2,0),30) for s in(-1,1)];[q.boru([(s*7,0,0),(s*7,0,-1.6)],.08,1,10) for s in(-1,1)];H=q.nes('hort',[mat('hr',TUR,.35,coat=.4),mat('hn','#c5cbd0',.3,.9),mat('ht','#24272b',.8)]);DM=Toplar(200,.06,mat('dm','#7a4d1e',.3,coat=.7));b1=Z['s16']['bas'][1]
    def kare(u,t):
        yy=lp(-3.6,16,cl(t/(b1+.3)));H.location=(0,yy,2.25)
        def f(i):w=(t*2.2+tohum_kar(i))%1;x=-13+1.3*(i%21);return(x+.12*(tohum_kar(i,2)-.5)*w*3,yy-.4*w+.3*(tohum_kar(i,3)-.5)*w,1.7-1.45*w*w,1.+.6*tohum_kar(i,1))
        DM.kare(f);renk(TP,'#7d5a3a','#4f3018',ss(t,0,b1))
        for i,(b,k,y,x) in enumerate(BI):
            t0=.35+(y+3.6)/19.6*(b1+.3)*.9;q=geri(cl((t-t0)/1.2));b.scale=(max(.001,lp(.22,1.12,q)),)*3;kq=geri(cl((t-max(t0+.6,b1-.15)-.1*tohum_kar(i))/.85));k.scale=(max(.001,kq),)*3
        k=ss(u);bak(lv((-2.2,-9.2,4.6),(.6,-7.0,3.0),k),lv((0,3,.6),(.1,2.2,.6),k),29)
    return kare
def s17():
    """kova → ampul, 10 günlük takvim"""
    bg,gn=ortam('gun',9e4,False);gn.data.energy=0;bg.inputs[1].default_value=.35;DU=mat('dv','#2f5d6b',.85);G().kutu((0,3.2,2),(30,.2,16)).nes('duv',DU);G().kutu((0,-1.6,-.12),(12,9.2,.24)).nes('masa',mat('masa','#b9793f',.42,tane=.2,tol=3,lek=.6,lekc='#8f5527',ezme=(.5,7,7),coat=.4),.05);LG=lamba((-3,-6,7),700,'#fff0d8',3,(0,0,1));lamba((4,-6,3),130,'#ffd2a0',3,(0,0,1))
    kv=nes(kova('#3f8fd6'),(-1.35,.3,0),(0,0,.4),1.35);Y=yemekler();g=np.random.default_rng(3);IT=[(0,-1.6,.05,1.75,.62,(0,.2,.2)),(1,-1.0,.0,1.7,.6,(.2,.3,-.2)),(4,-1.2,.55,1.85,.6,(.3,-.5,0)),(3,-1.75,.5,1.7,.7,(0,0,0)),(5,-.85,.4,1.62,.6,(2.6,.3,0)),(2,-1.35,-.15,1.72,.55,(.3,1.,0)),(7,-1.4,.3,1.95,.6,(0,0,1.))];[nes(Y[k],(x,y,z),r,o) for k,x,y,z,o,r in IT]
    AM=mat('amp','#fff3c8',.15,e='#ffc54d',eg=0.,coat=1.);nes(G().torna(ampul_p(),n=36).ag('amp',AM),(1.45,.2,1.12),(0,0,0),2.3);q=G().torna([(.01,-.55),(.42,-.55),(.45,-.5),(.45,-.42),(.16,-.36),(.13,-.17),(.01,-.17)],n=32).nes('duy',mat('duy','#e9ecee',.3,coat=.6));q.location=(1.45,.2,1.12);q.scale=(2.1,2.1,2.0);L=lamba((1.45,-.5,2.0),0,'#ffcb6b',.4,tip='POINT')
    PK=egri([(-.7,-.2,.35),(-.3,-.75,.05),(.4,-.8,.05),(.9,-.4,.06),(1.2,0,.08)],40);G().boru(PK,.05,0,10).nes('kb',mat('kb','#20252a',.4));KP=Toplar(7,.09,mat('kp','#fff3b0',.3,e='#ffd84a',eg=14))
    # takvim
    q=G().kutu((0,3.0,4.6),(2.7,.12,2.7),0).kutu((0,2.93,5.72),(2.7,.14,.5),1);[q.sil((x,2.86,6.0),.09,.5,2,n=12) for x in(-.8,.8)];q.nes('tak',[mat('tk','#fffdf5',.6),mat('tk2','#e2453b',.5),mat('tk3','#cfd6da',.3,.9)],.03);SY=mat('sy','#22303a',.5);NU=[yazi(str(i),1.55,SY,(0,2.9,4.5)) for i in range(1,11)];yazi('GÜN',.32,mat('gu','#ffffff',.5),(0,2.84,5.72));t0=.55;s_=Z['s17']['sure'][0]
    def kare(u,t):
        g_=ss(t,.35,.5);gun=cl((t-.75)/(s_-1.25))*9;i=int(round(gun));[setattr(o,'scale',(1,1,1) if j==i else (.0001,)*3) for j,o in enumerate(NU)];p=1+.18*math.exp(-((gun+.5)%1)*6)*(gun<9);NU[i].scale=(p,)*3
        gn_=.5+.5*cos(gun/9*2*2*pi);LG.data.energy=lp(260,700,gn_);bg.inputs[1].default_value=lp(.2,.4,gn_);renk(DU,'#2c5068','#4f94a6',gn_);isik(AM,3.6*g_);L.data.energy=230*g_
        for j,k in enumerate(KP.o):w=(t*.8+j/7)%1;k.location=yolda(PK,w);k.scale=(max(.001,g_*sin(w*pi)**.3),)*3
        k=ss(u);bak(lv((-.9,-10.2,4.6),(.25,-9.3,4.1),k),(0,.6,2.2),30)
    return kare
def s18():
    """son lokma penceredeki masada; kamera geri çekilir, köy ışıkları"""
    bg,gn=ortam('gece',260);yer('#355a34','#4b7440',duz=70);E=koy(None,9);agaclar(60,34,150,bos=lambda x,y:abs(x)<15 and -14<y<95);y=G().kutu((0,45,.02),(5.2,110,.06),0);[y.kutu((0,z,.055),(.14,1.6,.01),1) for z in np.arange(-6,95,3.4)];[y.kutu((s*2.75,45,.08),(.3,110,.18),2) for s in(-1,1)];[y.kutu((s*4.,45,.04),(2.2,110,.09),3) for s in(-1,1)];y.nes('sokak',[mat('as','#5b5a62',.6,tane=.4,tol=8),mat('cz','#f2eee0',.7),mat('bo','#b9b2a4',.85),mat('kal','#a49a8b',.85)],.02);A=[direk((s*3.2,2+k*9+(4.5 if s>0 else 0),0),0) for k in range(7) for s in(-1,1)];[isik(a,16) for a in A]
    [lamba((s*3.2,2+k*9+(4.5 if s>0 else 0),4.1),330,'#ffc56e',.3,tip='POINT') for k in range(4) for s in(-1,1)]
    # pencere önü: çerçeve kameraya yakın, köye bakan masa
    q=G()
    for x in(-2.1,2.1):q.kutu((x,-13,6.4),(.22,.28,5.6),0)
    q.kutu((0,-13,3.65),(4.6,.5,.2),0).kutu((0,-13,9.2),(4.6,.3,.22),0).kutu((0,-13,7.6),(4.4,.14,.1),0);[q.kutu((s*5.2,-13,6),(6,.3,14),1) for s in(-1,1)];q.kutu((0,-13,.8),(5,.3,5.5),1).kutu((0,-13,12.),(5,.3,5.4),1);q.nes('cer',[mat('pc','#fbf4e4',.45),mat('pd','#c98f5e',.9)],.03)
    G().kutu((0,-15.,3.45),(9,3.6,.2)).nes('masa',mat('masa','#a86a36',.42,tane=.2,tol=3,lek=.6,lekc='#7f4a22',ezme=(.5,7,7),coat=.5),.04);tb=G().torna([(.01,.03),(.55,.03),(.95,.14),(1.0,.15),(.97,.18),(.55,.075),(.01,.07)],n=64).nes('tabak',mat('tab','#fbfaf5',.12,coat=1.));tb.location=(-.25,-15.2,3.55);Y=yemekler();LK=nes(Y[1],(-.25,-15.2,3.85),(.35,.1,.3),.5);g=np.random.default_rng(5);pm=G().kure((0,0,0),.05,0,8,ol=(.45,.45,1.2)).ag('pir',mat('pir','#fbf3dc',.45));[nes(pm,(-.25+g.normal(0,.3),-15.2+g.normal(0,.3),3.66),tuple(g.uniform(0,3,3))) for _ in range(26)]
    q=G().boru([(.9,-15.7,3.6),(1.35,-14.9,3.62)],.04,0,8).boru(egri([(1.35,-14.9,3.62),(1.42,-14.75,3.66),(1.5,-14.6,3.62)],5),np.array([.05,.09,.1,.09,.02]),0,8).nes('kas',mat('kas','#d8dde0',.15,1.));LI=lamba((-1.6,-17.5,6.8),75,'#ffd9a0',1.2,(0,-15,3.6));IZ=Toplar(26,.06,mat('iz','#ffc21a',.3,e='#ff9a08',eg=2.2));P=egri([(-.25,-15.2,3.9),(-.2,-13.6,4.35),(.25,-10,4.3),(-.35,-4,3.7),(.4,3,3.1),(-.2,14,2.6)],90);ev=[M for i,s,M in E if i==0 and s<0] or [E[0][2]];s0=Z['s18']['sure'][0]
    def kare(u,t):
        g_=ss(t,1.5,2.5);LK.scale=(.5*(1+.05*sin(t*6)*(t<2)+.12*math.exp(-((t-1.1)/.12)**2))*max(.002,1-ss(t,1.12,1.4)),)*3
        for i,o in enumerate(IZ.o):w=(t-1.12-i*.02)/1.6;v=max(0,min(1,w));o.location=yolda(P,1-(1-v)**2.2);o.scale=(max(.001,(1.25-i/26)*(0<w<1)),)*3
        for i,s,M in E:a=2.45+i*.12+(s>0)*.06;isik(M,(3.4 if t>a else .0)*(1+.5*math.exp(-max(0,t-a)*6)))
        k=ss(t,1.15,3.4);dy=max(0,t-1.5)*.55*k;bak(lv((.35,-18.6,5.7),(.2,-7.2+dy,3.3),k),lv((-.15,-14.9,4.15),(-.4,8+dy,3.9),k),lp(30,25,k))
    return kare
if __name__=='__main__':
    s,b,e,a,ol,cik,orn=sys.argv[1],*map(int,sys.argv[2:5]),float(sys.argv[5]),sys.argv[6],int(sys.argv[7]);temiz();t0=time.time();kare=globals()[s]();r=sc.render;r.engine='CYCLES';c=sc.cycles;c.samples=orn;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=8;c.use_adaptive_sampling=False;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4;c.sample_clamp_direct=12;r.use_persistent_data=True
    r.resolution_x,r.resolution_y=1080,1920;r.resolution_percentage=round(ol*100);r.image_settings.file_format='JPEG';r.image_settings.quality=94
    try:sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
    except Exception as x:print('AgX yok',x)
    sc.view_settings.exposure=.35;N=Z[s]['n'];os.makedirs(cik,exist_ok=True);print('kur',s,round(time.time()-t0,1),flush=True)
    for f in range(b,min(e,N),a):
        t0=time.time();kare(f/(N-1),f/30);r.filepath=os.path.abspath(f'{cik}/{s}_{f:04d}.jpg');bpy.ops.render.render(write_still=True);print(s,f,round(time.time()-t0,1),flush=True)
