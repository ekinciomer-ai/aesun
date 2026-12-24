"""Bölüm 9 · Zeugma. VZ bugün geniş (baraj gölü), TZ 2000 (su yükseliyor, kurtarma kazısı), UZ MS 220 geniş, FZ yağma gecesi, PZ dubalı köprü,
DZ villa avlusu, QZ aynı villa 2000'de, MZ mozaik yakın, HZ müze. Güney yamaç +y, nehir y<0. Yerleşim ve villa temsilîdir."""
from ortak import *
for a,c in dict(krem=(.88,.79,.62),kirec=(.80,.72,.58),sari9=(.86,.62,.26),kirmizi9=(.62,.17,.11),mavi9=(.25,.40,.52),yesil9=(.40,.50,.34),kumas=(.90,.84,.70),sucz=(.42,.66,.70),kup=(.70,.38,.20),nehir=(.20,.44,.48),travert=(.80,.73,.60),bronz=(.66,.44,.16),kum=(.74,.60,.40),ekmek=(.72,.42,.16),toprak9=(.60,.42,.26),brnd=(.24,.38,.66),duvarm=(.36,.33,.34),taban=(.74,.64,.48)).items():M[a]=mat(a,c,.9,o=.7)
M['kiremit2']=mat('kiremit2',(.56,.22,.13));M['tas8']=mat('tas8',(.70,.63,.52),.9,o=.6)
karis('yamac',(.66,.56,.34),(.50,.50,.24),.03);karis('sehirz',(.70,.58,.40),(.64,.54,.36),.05);karis('kazi',(.66,.48,.30),(.58,.42,.26),.4)
def mozmat():
    p=next(q for q in('/home/claude/c/mozaik.png',os.environ.get('GITHUB_WORKSPACE','.')+'/icerik/medeniyet_evleri/b09_zeugma/mozaik.jpg','/home/claude/d/r/icerik/medeniyet_evleri/b09_zeugma/mozaik.jpg') if os.path.exists(q))
    m=bpy.data.materials.new('moz');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.7;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(p);n.links.new(t.outputs[0],b.inputs['Base Color']);M['moz']=m
mozmat()
def mozaik(P,pid):   # P: sol alt, sağ alt, sağ üst, sol üst
    o=ob('moz',P,[(0,1,2,3)],'moz',pid);u=o.data.uv_layers.new()
    for l,q in zip(u.data,((0,0),(1,0),(1,1),(0,1))):l.uv=q
    return o
REN=('k1','k4','ahsap','k3','k2','k1')
def yuz(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.030)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98);t=L();kapsul(t,(0,-b*.052,b*.925),(0,-b*.063,b*.904),.007,.013,7);t.tasi(x,y,z,g).ob('ten',98,False)
def kisi(x,y,z,g,i=0,k=0,b=1.62,e=0,uzun=.95):yuz(x,y,z,g,b);insan(x,y,z,g,REN[i%6],90+i%6,(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.55,-.15),(.55,-.15)))[k],b,e,.08,uzun)
def asker(x,y,z,g,pid=96):
    kisi(x,y,z,g,4,1,1.7,0,.5);t=L();t.torna([(.085,1.52),(.125,1.56),(.135,1.66),(.10,1.77),(.01,1.81)],0,.01,14);kapsul(t,(-.30,-.42,.0),(-.30,-.42,2.2),.02,.02,6);t.torna([(.004,2.15),(.045,2.27),(.004,2.5)],-.30,-.42,7);t.tasi(x,y,z,g).ob('bronz',pid);t=L();t.kutu(.24,.62,-.34,-.27,.45,1.35);t.tasi(x,y,z,g).ob('kirmizi9',pid)
def amfora(t,x,y,z,s=1.):t.torna([(.02*s,z),(.09*s,.15*s+z),(.17*s,.45*s+z),(.17*s,.70*s+z),(.07*s,.86*s+z),(.06*s,1.05*s+z),(.09*s,1.08*s+z)],x,y,12)
def esek(x,y,z,g,pid=93):
    t=L();kapsul(t,(0,.6,1.05),(0,-.6,1.08),.27,.25,12);kapsul(t,(0,-.6,1.2),(0,-1.05,1.55),.15,.11,10);kapsul(t,(0,-1.0,1.55),(0,-1.42,1.38),.12,.08,10);[kapsul(t,(a,-1.02,1.62),(a*1.5,-1.0,1.88),.04,.02,6) for a in(-.07,.07)];[kapsul(t,(a,b,.95),(a,b,.04),.08,.05,7) for a in(-.14,.14) for b in(-.52,.52)];t.tasi(x,y,z,g).ob('bazalt9',pid,False);t=L();[t.kutu(*sorted((q*.26,q*.62)),-.35,.4,.75,1.25) for q in(-1,1)];t.tasi(x,y,z,g).ob('kup',pid)
M['bazalt9']=mat('bazalt9',(.44,.38,.33),.9,o=1.5)
def zam(q):return max(0,min(1,q))
def hz(x,y):   # nehir yatağı, basamaklı yamaç, Belkıs Tepe
    n=noise.noise(Vector((x*.02,y*.02,3)))
    if y<-78:k=zam((-78-y)/8);return -4+7*k+.5*n*k
    if y<2:return -4
    s=(y-2)*.42 if y<150 else 62.2+(y-150)*.12
    s=min(s,(y-2)*1.2)-1.5*(1-zam(y/8));b=9.;m=s/b;f_=m%1;q=(int(m)+zam((f_-.62)/.38))*b if y<150 else s
    k=1/(1+((x-48)/40)**4+((y-205)/42)**4);return .35*s+.65*q+3.5*n*zam((y-10)/30)+46*k
BIN=[]
def yamac_kaz(yeni,r):   # evlerin yerleri: teras sıraları
    L_=[];y=17
    for j in range(8):
        x=-150+r.uniform(0,8)
        while x<165:
            w=r.uniform(17,23);L_.append((x+w/2,y+r.uniform(-1.,1.),w-3.2,j));x+=w
        y+=17.5
    return L_
def harabe(t,x,y,w,d,r,h=1.6):
    for a,b,c,e in((-w/2,w/2,-d/2,-d/2+.6),(-w/2,w/2,d/2-.6,d/2),(-w/2,-w/2+.6,-d/2,d/2),(w/2-.6,w/2,-d/2,d/2),(-w*.15,-w*.15+.6,-d/2,d/2),(-w/2,w/2,0,.6)):
        lx=b-a>e-c;u=a if lx else c;s=b if lx else e
        while u<s-.1:
            q=min(s-u,r.uniform(.8,1.8));hh=h*r.uniform(.2,1.);X=x+(u if lx else a);Y=y+(c if lx else u);z=hz(X,Y)
            if r.random()<.82:tirtik(t,X,X+(q if lx else .7),Y,Y+(.7 if lx else q),z-1.2,z+hh,r,.08)
            u+=q
def tekne(x,y,z,a,s=1.,yel=True):
    t=L()
    for j in range(9):u=j/8;w=2.2*s*sin(pi*min(1,.12+u*.88))**.6;z0=-.6+(abs(u-.5)*2)**3*1.6;t.v+=[(s*(-7+14*u),-w,.9+z0+.6),(s*(-7+14*u),0,-.7),(s*(-7+14*u),w,.9+z0+.6)]
    for j in range(8):b=j*3;t.f+=[(b,b+3,b+4,b+1),(b+1,b+4,b+5,b+2),(b,b+2,b+5,b+3)]
    if yel:t.kutu(-.15,.15,-.15,.15,.5,9*s)
    t.tasi(x,y,z,a).ob('ahsap',250)
    if yel:L().kutu(-.3,-.2,-3.4*s,3.4*s,3,8*s).tasi(x,y,z,a+.5).ob('yelken',251)
def kopru(r):   # x=0, y -82..4 : dubalar üstünde yol
    n=17;t=T();d=T()
    for i in range(n):
        y=-80+i*82/(n-1);k=len(t.v)
        for j in range(9):u=j/8;w=1.35*sin(pi*min(1,.10+u*.85))**.5;z0=(abs(u-.5)*2)**3*1.2;t.v+=[(-6.5+13*u,y-w,.75+z0),(-6.5+13*u,y,-.7),(-6.5+13*u,y+w,.75+z0)]
        for j in range(8):b=k+j*3;t.f+=[(b,b+3,b+4,b+1),(b+1,b+4,b+5,b+2),(b,b+2,b+5,b+3)]
        [d.kutu(s*2.2-.12,s*2.2+.12,y-.12,y+.12,.6,2.4) for s in(-1,1)]
    for i in range(98):y=-84+i*.92;d.kutu(-2.3,2.3,y,y+.86,1.05,1.2)
    [d.kutu(s*2.2-.06,s*2.2+.06,-84,6,z,z+.1) for s in(-1,1) for z in(1.75,2.25)];[d.kutu(a-.12,a+.12,-84,6,.85,1.05) for a in(-1.8,0,1.8)];t.ob('ahsap',230);d.ob('kum',231)
GEN=('VZ','TZ','UZ','FZ','PZ')
if ad in GEN:
    r=random.Random(77);yeni=ad in('UZ','FZ','PZ');SU=dict(VZ=26,TZ=13).get(ad,0)
    if ad=='PZ':kam((-9.5,-104,10.5),(1.,-30,6.),38)
    else:kam((-44,-205,100),(6,95,24),40)
    S.camera.data.clip_end=20000
    XX=[-900+i*25 for i in range(28)]+[-200+i*4 for i in range(104)]+[218+i*25 for i in range(28)];YY=[-330+i*10 for i in range(22)]+[-110+i*2.6 for i in range(140)]+[258+i*20 for i in range(40)];nx=len(XX);v=[(x,y,hz(x,min(y,400))-(max(0,y-255)*.10)) for y in YY for x in XX];f=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(YY)-1) for i in range(nx-1)]
    ic=lambda q:(lambda x,y:-155<x<170 and 4<y<158)(sum(v[i][0] for i in q)/4,sum(v[i][1] for i in q)/4)
    if yeni:ob('ic',v,[q for q in f if ic(q)],'sehirz',5,False);f=[q for q in f if not ic(q)]
    ob('arazi',v,f,'yamac',6,False);daglar(30)
    ob('su',[(-1500,-420,SU),(1500,-420,SU),(1500,150,SU),(-1500,150,SU)],[(0,1,2,3)],'nehir',8)
    t=T()   # su çizgileri
    for _ in range(420):
        x,y=r.uniform(-190,190),r.uniform(-175,2+SU/.42)
        if hz(x,y)>SU-1 or hz(x+7,y)>SU-1 or (yeni and abs(x)<9) or (yeni and y<-80):continue
        w=r.uniform(3,9);t.kutu(x,x+w,y,y+.22,SU+.005,SU+.015)
    t.ob('sucz',8);EV=yamac_kaz(yeni,random.Random(5));yol=lambda x,y:abs(x-(4+.12*y))<5
    P=[];G=[]
    if yeni:
        i=0
        for x,y,w,j in EV:
            if yol(x,y) or abs(x-(4+.12*y))<w/2+3.5:continue
            q=(i*7+j*3)%10;zz=max(hz(x+a*w/2,y+b*7) for a in(-1,0,1) for b in(-1,1));sv=('siva','krem','siva2')[(i+j)%3];pid=20+(i*3)%180;i+=1
            if j==2 and -70<x<-22:continue
            if q<6:avlulu(x,y,zz+.2,w,14.4,r.uniform(4.6,6.),r.uniform(-.05,.05),pid,sv)
            else:ev(x-w*.25,y-1,zz+.1,w*.46,10,r.uniform(5,7.5),0,pid,sv,True);ev(x+w*.26,y+1,zz+.1,w*.44,9,r.uniform(4,6),r.choice((0,pi/2)),pid+1,('krem','siva')[i%2]);P.append((x,y+7,zz,7))
        z=max(hz(a,b) for a in(-70,-24) for b in(44,62));T().kutu(-70,-24,42,64,z-14,z+.1).ob('zemin',14);stoa(-69,62,-25,62,5,5,210,1,z,None,3.4)   # agora terası
        for q in range(16):kisi(r.uniform(-67,-28),r.uniform(44,59),z+.12,r.random()*6,q,q%3)
        t=T()   # ana yokuş yolu
        for k in range(150):
            y=3+k*1.;x=4+.12*y;t.kutu(x-3.2,x+3.2,y,y+.96,hz(x,y)-1.5,max(hz(x-3,y),hz(x+3,y),hz(x,y))+.25)
        t.ob('yer',15);zt=hz(48,200);t=T();[t.kutu(48-14+q,48+14-q,188+q,218-q,zt-4+q*.8,zt-3.2+q*.8) for q in range(6)];t.ob('travert',16);z=zt+.8   # tepedeki kutsal alan
        [T().torna([(.8,z),(.8,z+.4),(.6,z+.5),(.52,z+7),(.85,z+7.6)],48-6+q*2.4,197,12).ob('mermer',17,False) for q in range(6)];T().kutu(42,54,199.5,211,z,z+7.6).ob('krem',18);T().kutu(41,55,196,212,z+7.6,z+8.5).ob('mermer',17);t=L();cati2(t,-8.4,8.4,-7.2,7.2,0,3,.8);t.tasi(48,204,z+8.5,pi/2).ob('kiremit',19)
        kopru(r)
        if ad!='FZ':
            for q in range(26):
                y=r.uniform(-80,2);x=r.choice((-1,1))*r.uniform(.4,1.5);kisi(x,y,1.2,r.choice((0,pi)),q,q%3)
            for y in(-66,-41,-17):esek(.3,y,1.2,pi)
            for y,x in((-83.5,-3.4),(-83.5,3.4),(-85.,-4.4),(-85.,4.6)):asker(x,y,hz(x,y)+.05,.2*(1 if x<0 else -1),96)
            [asker(-1.0+(q%2)*1.5,-56+q*1.4,1.2,pi,96) for q in range(6)]
            for q in range(40):x=4+r.uniform(-2.6,2.6);y=r.uniform(5,140);kisi(x+.12*y,y,max(hz(x+.12*y-2,y),hz(x+.12*y+2,y))+.3,r.choice((0,pi)),q,q%3)
        for x,y,a in((-60,-46,.1),(-105,-24,-.1),(52,-52,.05),(92,-22,.2),(-34,-16,0)):tekne(x,y,0,a,1.2)
        t=T();[t.kutu(-120+i*4,-116.1+i*4,.5,4.5,-3,1.3) for i in range(66) if abs(-118+i*4)>5];t.ob('travert',12)
        # yakın kıyı: köprü başı, tezgâhlar, yol
        t=T();[t.kutu(-3,3,-84-(q+1)*1.5,-84-q*1.5-.05,-1,max(hz(-3,-84-q*1.5),hz(3,-85-q*1.5),1.2)+.12) for q in range(50)];t.ob('taban',13)
        for i,(x,y,m) in enumerate(((-11,-92,'k2'),(10.5,-91,'k4'),(-17.5,-90,'k3'),(17,-95,'k1'),(24,-90,'k2'),(-25,-94,'k4'))):
            if ad=='PZ' and -20<x<0:continue
            z=hz(x,y);t=T();[t.kutu(x+a*1.6-.07,x+a*1.6+.07,y+b*1.2-.07,y+b*1.2+.07,z-.3,z+2.15) for a in(-1,1) for b in(-1,1)];t.kutu(x-1.5,x+1.5,y-.8,y+.3,z+.75,z+.9);t.ob('ahsap',217);ob('te',[(x-1.9,y-1.6,z+2.2),(x+1.9,y-1.6,z+2.2),(x+1.9,y+1.5,z+2.9),(x-1.9,y+1.5,z+2.9)],[(0,1,2,3)],m,217);t=T();[amfora(t,x-1.2+q*.5,y+1.6,z,1.) for q in range(5)];t.ob('kup',217,False);kisi(x+.4,y-2.4,z+.05,pi+.3*i,i,2)
        if ad!='PZ':
            for x,y,g,i in((-6,-88,2,1),(7,-90,1,3),(-8,-98,-1,0),(5,-104,3,4),(-4.5,-108,.2,2)):kisi(x,y,hz(x,y)+.05,g,i,i%3)
        else:
            for x,y,g,i in((-6.4,-88.5,2.4,1),(-5.4,-89.4,-1.2,3),(6.4,-88.,-2.4,0),(7.2,-89.2,1.,5),(-9.,-86.5,pi,2)):kisi(x,y,hz(x,y)+.05,g,i,i%3)
            esek(-6.6,-93.4,hz(-6.6,-93.4)+.03,1.9);esek(-9.6,-92.6,hz(-9.6,-92.6)+.03,1.8);kisi(-4.6,-94.,hz(-4.6,-94)+.05,1.8,0,1);kisi(-8.1,-94.4,hz(-8,-94)+.05,2.6,5,0);kisi(-5.6,-91.2,hz(-5.6,-91)+.05,-.6,2,2)
            t=T();[amfora(t,-11.2+(q%5)*.5,-89.6+(q//5)*.5,hz(-10,-89.5),1.) for q in range(13)];t.ob('kup',218,False);T().kutu(-8.,-6.9,-90.2,-89.3,hz(-7,-90)-.1,hz(-7,-90)+.75).kutu(-7.8,-7.,-90.1,-89.4,hz(-7,-90)+.75,hz(-7,-90)+1.3).ob('ahsap',219)
            esek(1.0,-88.,1.45,pi-.1);kisi(-.2,-88.6,1.5,pi,1,1)
        P+=[(x,y,hz(x,y)-.3,r.uniform(5,9)) for x,y in((r.uniform(-190,200),r.uniform(158,250)) for _ in range(60)) if not(24<x<74 and y>180)]+[(s*r.uniform(26,110),r.uniform(-112,-88),2.4,r.uniform(5,8)) for s in(-1,1) for _ in range(9)]
    else:
        t=T();rk=random.Random(8)
        for x,y,w,j in EV:
            z=hz(x,y)
            if z<SU+1.5 or rk.random()<(.45 if ad=='VZ' else .25) or (ad=='VZ' and abs(x-22)<34 and 66<y<104) or y>125:continue
            harabe(t,x,y,w*.8,11,rk,1.5)
        t.ob('tas8',30);P+=[(x+r.uniform(-1,1),y+r.uniform(-1,1),hz(x,y)-.2,r.uniform(3,4.6)) for x in range(-190,200,11) for y in range(150,196,11) if not(18<x<78 and y>175)]   # fıstık bahçeleri
        P+=[(x,y,hz(x,y)-.2,r.uniform(3,5)) for x,y in((r.uniform(-190,200),r.uniform(30,150)) for _ in range(150)) if hz(x,y)>SU+2 and not(abs(x-22)<36 and 60<y<108) and (ad=='VZ' or y>85)]
        G+=[(x,y,hz(x,y)) for x,y in((r.uniform(-150,170),r.uniform(20,150)) for _ in range(2600)) if hz(x,y)>SU+.4 and not(ad=='VZ' and abs(x-22)<32 and 66<y<102)]
        if ad=='VZ':   # koruma çatısı + gezi yolu
            z=max(hz(a,b) for a in(-6,50) for b in(70,98))+1;t=T();k=T()
            for q in range(7):
                a=-8+q*8.6;zz=z+7.5+1.2*sin(q*pi/6);t.v+=[(a,68,zz-3),(a+8.6,68,z+7.5+1.2*sin((q+1)*pi/6)-3),(a+8.6,100,z+9+1.2*sin((q+1)*pi/6)),(a,100,zz+1.5)];n=len(t.v);t.f.append((n-4,n-3,n-2,n-1));[k.kutu(a-.2,a+.2,b-.2,b+.2,hz(a,b)-1,z+(4.6 if b<80 else 8.8)) for b in(68.5,99.5)];k.kutu(a-.12,a+.12,68,68.3,z+4.2,z+4.6)
            t.ob('beyaz',31);k.ob('celik',32);t=T();[t.kutu(-7,51,66.6+q*3.4,68.2+q*3.4,max(hz(a,67+q*3.4) for a in(-6,20,50))+.6,max(hz(a,67+q*3.4) for a in(-6,20,50))+.8) for q in(0,3,6)];t.ob('celik',33)
            for i in range(14):x=-4+i*4;bb.turist(x,67.3,max(hz(a,67) for a in(-6,20,50))+.8,i,pi*(i%2))
            for i in range(10):x,y=r.uniform(-60,-12),r.uniform(72,90);bb.turist(x,y,hz(x,y)+.05,i,r.random()*6)
            tekne(-38,-62,SU,.3,1.5,False);T().kutu(-42,-34,-64,-60,SU+1.4,SU+3.4).ob('beyaz',252);tekne(70,-20,SU,-.4,1.2,False);tekne(-86,10,SU,.1,1.1,False)
        else:   # 2000: açmalar, çadırlar, ekipler, kamyonlar
            t=T();b_=T()
            for x,y,w,d in((-20,44,16,10),(8,46,18,10),(36,45,15,10),(-52,46,16,10),(22,62,16,9),(-8,63,14,9),(64,48,14,9)):
                z=min(hz(x+a*w/2,y+b*d/2) for a in(-1,1) for b in(-1,1));T().kutu(x-w/2,x+w/2,y-d/2,y+d/2,z-2,z+.9).ob('kazi',34);harabe(t,x,y,w*.8,d*.8,r,2.6)
                zz=z+.95;mozaik([(x-2.6,y-2.2,zz),(x+2.6,y-2.2,zz),(x+2.6,y+2.2,zz),(x-2.6,y+2.2,zz)],35)
                for q in range(6):X,Y=x+r.uniform(-w/2,w/2),y+r.choice((-1,1))*r.uniform(2.6,d/2);bb.turist(X,Y,zz,q,r.random()*6)
            t.ob('tas8',36)
            for i,(x,y) in enumerate(((-34,60),(46,62),(-70,58),(4,76),(-26,78),(60,66),(34,78))):z=hz(x,y)-.3;ob('cad',[(x-3,y-2.6,z),(x+3,y-2.6,z),(x+3,y+2.6,z),(x-3,y+2.6,z),(x-3,y,z+3.4),(x+3,y,z+3.4)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],('beyaz','brnd','beyaz')[i%3],37+i%3)
            for x,y in((18,86),(-44,84)):z=max(hz(x-3,y),hz(x+3,y));T().kutu(x-3.4,x+1.4,y-1.2,y+1.2,z+.9,z+2.).kutu(x+1.6,x+3.4,y-1.2,y+1.2,z+.7,z+2.8).ob('k4',40);t=T();[t.kutu(x+q-.5,x+q+.5,y-1.35,y+1.35,z,z+1.) for q in(-2.4,2.4)];t.ob('canta',41)
            for x,y,a in((-10,22,.2),(30,18,-.2)):tekne(x,y,SU,a,.8,False)
    agac([(x,y,z,h) for x,y,z,h in P if math.hypot(x+44,y+205)>60 and (ad!='PZ' or math.hypot(x+15,y+101)>14)],'selvi');otlar(G,r,1.1)
    if yeni:otlar([(x,y,hz(x,y)) for x,y in((r.uniform(-90,90),r.uniform(-135,-86)) for _ in range(900)) if abs(x)>4],r,.8)
    n=dict(mer=(4,6,0),su=(10,-10,26),su2=(-55,-30,26),cati=(22,84,48),tepe=(48,204,hz(48,204)+10),kop=(0,-40,2),kbas=(0,-84,3),kaz=(8,46,hz(8,46)+2),kaz2=(-20,44,hz(-20,44)+2),e1=(-40,30,14),e2=(40,34,18),e3=(-60,80,38),e4=(60,70,34),e5=(90,30,14),e6=(-100,50,24),e7=(20,110,48),duba=(5.5,-49,1),yamv=(-30,18,12))
    gece=ad=='FZ'
    if gece:[isik((x,y,hz(x,y)+13),9000,1.5,(1,.42,.13)) for x,y in((-40,26),(40,30),(-60,76),(60,66),(90,26),(-100,46),(20,106))]
    bitir(n,**(dict(gunes=(-.50,-.62,.60),guc=4.2,gg=.8) if not gece else dict(gunes=(-.4,-.6,.6),guc=.35,gg=.2,gok=(.30,.38,.75))),YOL=(lambda u:((-44+30*u,-205+74*u,100-38*u),(6+8*u,95-10*u,24+6*u),40)) if len(sys.argv)>4 else None)
elif ad in('DZ','QZ'):   # villa: avlu ortada (0,0), +y nehir tarafı
    yeni=ad=='DZ';r=random.Random(12);kam((-7.5,-19,16.5),(.4,.8,.3),36);A,B=6.2,5.2;OX,OY=11.6,10.6;H=4.4
    zy=lambda x,y:-.25-max(0,abs(y)-OY-1)*(.55 if y>0 else -.3)+.3*noise.noise(Vector((x*.1,y*.1,2)));su=-30 if yeni else -1.15
    v=[(x,y,max(zy(x,y),-34)) for y in [-40+i*2 for i in range(140)] for x in [-120+i*3 for i in range(82)]];ob('ar',v,[(j*82+i,j*82+i+1,j*82+82+i+1,j*82+82+i) for j in range(139) for i in range(81)],'yamac' if yeni else 'kazi',6,False)
    ob('su',[(-900,0,su),(900,0,su),(900,170 if yeni else 420,su),(-900,170 if yeni else 420,su)],[(0,1,2,3)],'nehir',8);t=T()
    for _ in range(260):x,y=r.uniform(-90,110),r.uniform(16,165);w=r.uniform(1.5,6);t.kutu(x,x+w,y,y+.16,su+.005,su+.012)
    t.ob('sucz',8);v=[(x,y,(-31 if yeni else -2.5)+min(1,(y-(168 if yeni else 410))/60)*(26+14*noise.noise(Vector((x*.01,y*.01,5))))) for y in [(168 if yeni else 410)+i*12 for i in range(60)] for x in [-900+i*20 for i in range(92)]];ob('kar',v,[(j*92+i,j*92+i+1,j*92+92+i+1,j*92+92+i) for j in range(59) for i in range(91)],'yamac',6,False);daglar(-10)
    T().kutu(-OX,OX,-OY,OY,-2.,0).ob('travert' if yeni else 'kum',10);t=T()   # döşeme
    for i in range(11):
        for j in range(9):
            x,y=-A+i*2*A/11,-B+j*2*B/9
            if abs(x+A/11)<3.35 and abs(y+B/9)<2.95:continue
            if yeni or r.random()>.35:t.kutu(x+.03,x+2*A/11-.03,y+.03,y+2*B/9-.03,0,.05)
    t.ob('mermer',11);t=T();t.kutu(-3.35,3.35,-2.95,-2.6,0,.32).kutu(-3.35,3.35,2.6,2.95,0,.32).kutu(-3.35,-3.,-2.6,2.6,0,.32).kutu(3.,3.35,-2.6,2.6,0,.32);t.ob('mermer' if yeni else 'tas8',12);mozaik([(-3.,-2.6,.06),(3.,-2.6,.06),(3.,2.6,.06),(-3.,2.6,.06)],13)
    KX=[-A+.2+i*(2*A-.4)/4 for i in range(5)];KY=[-B+.2+i*(2*B-.4)/3 for i in range(4)];SP=[(x,y) for x in KX for y in KY if x in(KX[0],KX[-1]) or y in(KY[0],KY[-1])]
    def sut(x,y,h,kir=False):T().torna([(.34,0),(.34,.16),(.29,.22),(.24,.32),(.215,h-.45),(.24,h-.4),(.22,h-.36),(.33,h-.12),(.33,h)] if not kir else [(.34,0),(.34,.16),(.29,.22),(.24,.32),(.23,h*.97),(.14,h)],x,y,18).ob('mermer',14,False)
    ic=[('x',-OX,OX,OY),('x',-OX,OX,-OY),('y',-OY,OY,-OX),('y',-OY,OY,OX)]
    if yeni:
        for x,y in SP:sut(x,y,3.5) if y>KY[0]+.1 else sut(x,y,1.0,True) if 0 else sut(x,y,3.5) if x in(KX[0],KX[-1]) else None
        # arka ve yan kanatlar çatılı, ön kanat kesit (alçak duvar)
        t=T();dl=[(-9.2,-7.6,0,2.5),(-3.6,-1.2,0,2.7),(1.2,3.6,0,2.7),(7.6,9.2,0,2.5)]
        T().duvar(-OX,OX,0,H,dl,B+1.7,B+2.).ob('kirmizi9',15);T().kutu(-OX,OX,OY-.4,OY,0,H).kutu(-OX,-OX+.4,-OY+4.6,OY-.4,0,H).kutu(OX-.4,OX,-OY+4.6,OY-.4,0,H).ob('siva',16)
        for s in(-1,1):T().duvar(-OY+4.6,B+1.7,0,H,[(-3.4,-2.2,0,2.5),(.8,2.,0,2.5)],*sorted((s*(A+1.7),s*(A+2.))),eks='y').ob('sari9' if s<0 else 'kirmizi9',17)
        t=T();[t.kutu(x0,x1,B+1.66,B+1.70,1.,2.6) for x0,x1 in((-7.2,-4.2),(-.8,.8),(4.2,7.2))];t.ob('sari9',18);t=T();t.kutu(-A-1.7,A+1.7,B+1.62,B+1.7,0,.7);t.ob('yesil9',18)
        t=T();t.kutu(-A,A,B-.35,B+.05,3.5,3.9);[t.kutu(*sorted((s*(A+.05),s*(A-.35))),-B,B,3.5,3.9) for s in(-1,1)];t.ob('mermer',19)
        t=L();egim(t,(-A-.3,B-.6,A+.3,B-.6),(-OX,B+2.,OX,B+2.),3.9,H+.6,30);cati2(t,-OX,OX,B+2.,OY,H+.4,1.3,.7,.35);t.ob('kiremit',20)
        for s in(-1,1):
            t=L();q=(s*(A-.6),-B-.1,s*(A-.6),B+2.0);w=(s*(A+2.),-B-.1,s*(A+2.),B+2.);egim(t,q,w,3.9,H+.6,20);t.ob('kiremit',21);t=L();cati2(t,-OY+4.6,OY-.0,-1.8,1.8,0,1.1,.7,.2);t.tasi(s*(A+3.7),0,H+.4,pi/2).ob('kiremit',22)
        # ön kanat: kesilmiş odalar (h 1.3)
        t=T();t.kutu(-OX,OX,-OY,-OY+.4,0,.7);[t.kutu(x-.15,x+.15,-OY+.4,-B-1.7,0,1.3) for x in(-7.7,-2.6,2.6,7.7)];t.duvar(-OX,OX,0,1.3,[(-10,-8.9,0,2),(-5.6,-4.4,0,2),(-.7,.7,0,2),(4.4,5.6,0,2),(8.9,10,0,2)],-B-1.7,-B-1.4);t.kutu(-OX,-OX+.4,-OY+.4,-B-1.7,0,1.3).kutu(OX-.4,OX,-OY+.4,-B-1.7,0,1.3);t.ob('krem',23)
        T().kutu(-7.,-6.05,-9.9,-7.9,.35,.5).kutu(3.2,5.2,-9.9,-9.,.35,.5).ob('ahsap',24);T().kutu(-6.98,-6.07,-9.8,-8.,.5,.66).ob('mavi9',25);T().kutu(3.3,5.1,-9.85,-9.05,.5,.66).ob('kirmizi9',25);t=T();[amfora(t,-11+i*.42,-9.8+.4*(i%2),0,1.05) for i in range(6)];[amfora(t,8.4+i*.42,-9.8+.4*(i%2),0,1.05) for i in range(6)];t.ob('kup',26,False)
        T().kutu(-1.3,1.3,-9.4,-8.5,.7,.8).kutu(-1.2,-1.05,-9.3,-8.6,0,.7).kutu(1.05,1.2,-9.3,-8.6,0,.7).ob('ahsap',24);t=T();[t.torna([(.05,.8),(.17,.86),(.19,.95),(.02,.9)],-.9+q*.6,-8.95,12) for q in range(4)];t.ob('ekmek',26)
        for x,y in((-4.6,-3.6),(4.6,-3.6),(-4.6,3.4),(4.6,3.4)):T().torna([(.22,.05),(.30,.15),(.42,.55),(.40,.7),(.34,.72)],x,y,16).ob('kup',27,False);agac([(x,y,.55,1.7)],'selvi',28)
        for x,y,g,i,k in((-4.2,-.6,-1.4+pi,4,1),(4.3,.9,1.3+pi,3,2),(.2,3.9,.1,0,0),(1.3,4.2,-.5,1,1),(-5.,-8.4,.4,5,0),(.4,-7.7,.0,3,2),(9.3,-8.4,-.4,1,2),(-9.6,-8.5,.3,0,2),(-2.2,-4.,pi+.4,2,0)):kisi(x,y,.05,g,i,k)
        ob('hv',[(-3.,-2.6,.12),(3.,-2.6,.12),(3.,2.6,.12),(-3.,2.6,.12)],[(0,1,2,3)],'cam9',13) if 0 else None
        agac([(-10.5,-14.5,0,3.4),(-1.5,-13.2,0,2.8),(4.4,-14.,0,3.2),(9.4,-13.,0,3.),(-15.5,-6,0,3.8),(-15,2,0,3.4)],'selvi',29);t=T();[t.kutu(-13+i*1.3,-11.8+i*1.3,-12.3+.1*(i%2),-11.1+.1*(i%2),-.35,.0) for i in range(22)];t.ob('travert',30);kisi(-5.2,-11.7,.0,1.4,3,0);esek(-7.6,-11.7,.0,1.5);otlar([(r.uniform(-16,14),r.uniform(-17,-12.8),-.3) for _ in range(160)],r,.35)
        for i in range(9):x=-60+i*17;ev(x,34+(i%3)*6,zy(0,34+(i%3)*6)+.5,12,9,5,0,100+i*2,('siva','krem')[i%2])   # aşağı mahalle
        for x,y,a in((-30,110,.1),(26,92,-.1),(60,128,.1)):tekne(x,y,su,a,1.6)
    else:
        for x,y in SP:
            q=r.random()
            if q<.75:sut(x,y,r.uniform(.5,2.3),True)
        t=T()
        def kd(x0,x1,y0,y1,h):
            lx=x1-x0>y1-y0;u,s=(x0,x1) if lx else (y0,y1)
            while u<s-.05:
                w=min(s-u,r.uniform(.6,1.3));hh=h*r.uniform(.35,1);(tirtik(t,u,u+w-.03,y0,y1,-.1,hh,r,.05) if lx else tirtik(t,x0,x1,u,u+w-.03,-.1,hh,r,.05));u+=w
        kd(-OX,OX,OY-.6,OY,1.1);kd(-OX,OX,B+1.6,B+2.1,2.3);kd(-OX,-OX+.5,-OY,OY,2.4);kd(OX-.5,OX,-OY,OY,2.);kd(-A-2.1,-A-1.6,-OY,B,2.2);kd(A+1.6,A+2.1,-OY,B,1.9);kd(-OX,OX,-B-1.9,-B-1.4,1.);[kd(x-.25,x+.25,-OY,-B-1.7,1.2) for x in(-7.7,-2.6,2.6,7.7)];kd(-OX,OX,-OY,-OY+.5,.8);t.ob('tas8',15)
        t=T();[t.torna([(.02,.0),(.9,.02),(.6,.35),(.15,.6),(.01,.62)],x,y,12,lambda a,q:1+.15*sin(3*a)) for x,y in((-9.6,2),(9.6,-1),(-9.4,-4.5),(5,-8.8),(9.7,4.5))];t.ob('kazi',16,False)
        # mozaiği sarma silindiri: kenarda ikinci pano
        t=T();n=len(t.v);t.torna([(.004,-1.5),(1.,-1.5),(1.,1.5),(.004,1.5)],0,0,28);t.v=[(-4.9+a*.8,.0+c,.85+b*.8) for a,b,c in t.v];t.ob('kum',17);t=T();t.torna([(.004,-1.62),(1.06,-1.62),(1.06,-1.5),(.004,-1.5)],0,0,28).torna([(.004,1.5),(1.06,1.5),(1.06,1.62),(.004,1.62)],0,0,28);t.v=[(-4.9+a*.8,c,.85+b*.8) for a,b,c in t.v];t.ob('celik',18)
        t=T();[t.kutu(4.2,5.5,-1.8+i*1.0,-1.0+i*1.,.05,.55) for i in range(3)];t.kutu(4.4,5.3,-1.6,-.9,.55,1.);t.ob('ahsap',19);t=T();[t.torna([(.16,.0),(.20,.32),(.18,.33)],x,y,14) for x,y in((-2.2,-3.6),(2.4,3.5),(3.7,-3.6))];t.ob('k4',20);t=T()   # pompa hortumu
        PT=[(7.6,10.4,.2),(6.,8.,.2),(6.6,6.2,.2),(3.8,4.8,.1),(3.9,3.3,.1)];[kapsul(t,p,q,.10,.10,8) for p,q in zip(PT,PT[1:])];t.ob('brnd',21,False);T().kutu(7.2,8.6,9.6,10.8,0,1.).ob('kirmizi9',22)
        t=T();[t.kutu(-10+i*.75,-9.35+i*.75,OY+.1+.3*(j%2),OY+.7+.3*(j%2),-.9+j*.3,-.62+j*.3) for i in range(27) for j in range(5)];t.ob('kumas',23)   # kum torbaları
        t=T();[t.torna([(.02,-.6),(2.,-.5),(1.3,.4),(.4,1.),(.01,1.05)],x,y,14,lambda a,q:1+.14*sin(3*a+x)) for x,y in((-9.4,-14.2),(8.,-13.6),(-15.2,-2.))];t.ob('kazi',24,False);ob('cad',[(-4.6,-15.2,-.3),(.2,-15.2,-.3),(.2,-12.4,-.3),(-4.6,-12.4,-.3),(-4.6,-13.8,1.9),(.2,-13.8,1.9)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)],'brnd',25);t=T();[t.kutu(1.6+i*1.1,2.5+i*1.1,-13.4,-12.6,-.4,.3) for i in range(4)];t.kutu(2.2,3.1,-13.3,-12.7,.3,.9);t.ob('ahsap',26);[bb.turist(x,y,-.25,i,g) for i,(x,y,g) in enumerate(((1.,-14.2,2.),(-6.2,-12.4,.4),(5.9,-12.2,2.6)))]
        for i,(x,y,g) in enumerate(((-2.2,-1.9,.3),(1.6,-1.6,-.5),(2.3,1.3,1.8),(-1.6,1.8,2.9),(-3.9,-1.4,1.5),(-4.4,2.1,.4),(4.6,3.2,-.8),(6.9,8.8,.5),(-6.6,4.6,2.),(.4,-4.2,pi),(1.5,-4.1,pi+.3),(-8.8,-8.4,1),(5.,-6.2,.4),(-1.,6.3,.3))):bb.turist(x,y,.07,i,g)
    n=dict(mer=(0,0,0),mozk=(0,0,.1),havuz=(2.,-2.6,.3),sutun=(KX[-1],KY[2],2.5),oda=(-6.5,-8.9,.6),rulo=(-4.9,0,1.6),su=(6,24,su),duv=(0,B+1.7,1.8),torba=(2,OY+.3,.5))
    bitir(n,gunes=(-.50,-.50,.68),guc=4.,gg=.85)
elif ad=='MZ':
    r=random.Random(3);kam((-.35,-4.6,6.6),(.02,-.12,0),44);T().kutu(-9,9,-9,9,-.4,-.02).ob('mermer',10);t=T();[t.kutu(-9+i*1.2+.03,-9+i*1.2+1.17,-9+j*1.2+.03,-9+j*1.2+1.17,-.02,.0) for i in range(15) for j in range(15)];t.ob('travert',11)
    mozaik([(-2.4,-2.4,.012),(2.4,-2.4,.012),(2.4,2.4,.012),(-2.4,2.4,.012)],12);t=T();t.kutu(-2.75,2.75,-2.75,-2.4,0,.16).kutu(-2.75,2.75,2.4,2.75,0,.16).kutu(-2.75,-2.4,-2.4,2.4,0,.16).kutu(2.4,2.75,-2.4,2.4,0,.16);t.ob('mermer',13)
    for x,y in((-3.6,-3.4),(-3.6,.4),(-3.6,4.2),(3.6,-3.4),(3.6,.4),(3.6,4.2),(0,4.2)):T().torna([(.42,0),(.42,.2),(.36,.28),(.29,.4),(.26,4)],x,y,24).ob('mermer',14,False)
    bitir(dict(yuz=(.0,.62,0),yaba=(1.0,1.9,0),mer=(0,0,0),tas=(-.9,-1.6,0),balik=(-1.45,1.35,0)),gunes=(-.62,-.15,.75),guc=3.6,gg=.95)
elif ad=='HZ':   # müze salonu
    r=random.Random(6);kam((-3.2,-11.5,2.5),(.3,2,2.75),31);T().kutu(-14,14,-16,8,-.4,0).ob('zemin',10);T().kutu(-14,14,6,6.5,0,9).ob('duvarm',11);T().kutu(-14.4,-9.,-16,6,0,9).kutu(9,14,-16,6,0,9).ob('duvarm',12);t=T();[t.kutu(-9,9,y,y+.35,7.4,7.9) for y in(-10,-6,-2,2,5)];t.ob('celik',13);T().kutu(-14,14,-16,6.5,8.2,8.5).ob('duvarm',13)
    mozaik([(-2.9,5.9,.95),(2.9,5.9,.95),(2.9,5.9,6.75),(-2.9,5.9,6.75)],14);t=T();t.kutu(-3.15,3.15,5.86,6,.7,.95).kutu(-3.15,3.15,5.86,6,6.75,7.).kutu(-3.15,-2.9,5.86,6,.95,6.75).kutu(2.9,3.15,5.86,6,.95,6.75);t.ob('kum',15);T().kutu(-3.6,3.6,3.3,3.4,.9,.96).ob('celik',16);t=T();[t.torna([(.18,0),(.18,.03),(.025,.05),(.025,.93)],-3.5+q*1.75,3.35,10) for q in range(5)];t.ob('celik',16)
    for x in(-6.6,6.6):T().torna([(.55,0),(.55,.25),(.42,.4),(.36,3.4),(.5,3.7)],x,4.2,22).ob('mermer',17,False)
    T().kutu(-1.6,1.6,-4.4,-3.6,.42,.55).kutu(-1.4,-1.2,-4.3,-3.7,0,.42).kutu(1.2,1.4,-4.3,-3.7,0,.42).ob('kum',18)
    for i,(x,y,g) in enumerate(((-1.9,1.2,pi+.1),(-.9,.8,pi-.1),(1.7,1.7,pi),(3.4,.2,pi+.5),(-4.6,2.2,pi-.7),(2.5,.9,pi+.15),(-3.0,-1.6,pi-.25))):bb.turist(x,y,0,i,g)
    for x in(-3,0,3):isik((x,2.2,7.2),520,.3,(1,.90,.74))
    for x in(-6.6,6.6):isik((x,1.8,7),300,.3,(1,.86,.66))
    isik((-3,-3.5,5.6),330,.8,(1,.93,.82));isik((3,-3.5,5.6),330,.8,(1,.93,.82));isik((-2,-9,5.6),300,.6,(1,.92,.8));bitir(dict(moz=(0,5.9,3.85),mer=(0,2,0),ust=(0,5.9,5.4)),gunes=(-.3,-.8,.5),guc=.25,gg=.45)
