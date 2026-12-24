"""Bölüm 8 · İnsula (Ostia). V9 bugün geniş, U9 MS 150 geniş, R9 bugün sokak, D9 apartman tamam, K9 ön duvar kalkmış kesit, F9 gece yangın,
S9 dükkân yakın, B9 birinci kat yakın, O9 en üst kat yakın, M9 merdiven yakın. Cephe y=0, sokak -Y. Kesit ve oda dağılımı temsilîdir."""
from ortak import *
def tuglam(ad_,c,c2,ol_=1.):   # tuğla örgü dokusu (x+y, z düzleminde)
    m=bpy.data.materials.new(ad_);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.9
    g=n.nodes.new('ShaderNodeNewGeometry');s=n.nodes.new('ShaderNodeSeparateXYZ');a=n.nodes.new('ShaderNodeMath');k=n.nodes.new('ShaderNodeCombineXYZ');t=n.nodes.new('ShaderNodeTexBrick')
    n.links.new(g.outputs['Position'],s.inputs[0]);n.links.new(s.outputs[0],a.inputs[0]);n.links.new(s.outputs[1],a.inputs[1]);n.links.new(a.outputs[0],k.inputs[0]);n.links.new(s.outputs[2],k.inputs[1]);n.links.new(k.outputs[0],t.inputs['Vector'])
    t.inputs['Scale'].default_value=1/ol_;t.inputs['Brick Width'].default_value=.62;t.inputs['Row Height'].default_value=.20;t.inputs['Mortar Size'].default_value=.014;t.inputs['Mortar Smooth'].default_value=.2
    t.inputs['Color1'].default_value=(*c,1);t.inputs['Color2'].default_value=(*c2,1);t.inputs['Mortar'].default_value=(*[min(1,v*1.25+.08) for v in c],1);n.links.new(t.outputs[0],b.inputs['Base Color']);M[ad_]=m
tuglam('tugla',(.62,.31,.17),(.70,.38,.21));tuglam('tugla2',(.56,.29,.17),(.64,.36,.22));tuglam('harabe',(.60,.36,.23),(.68,.45,.30))
for a,c in dict(sari9=(.86,.62,.26),kirmizi9=(.62,.17,.11),krem=(.88,.79,.62),kirec=(.80,.72,.58),yesil9=(.40,.50,.34),mavi9=(.25,.40,.52),kumas=(.90,.84,.70),ekmek=(.72,.42,.16),kup=(.70,.38,.20),su=(.22,.48,.60),travert=(.80,.73,.60),bronz=(.66,.44,.16),yatak=(.74,.58,.40)).items():M[a]=mat(a,c,.9,o=.7)
karis('cim9',(.46,.50,.20),(.60,.55,.27),.12);karis('sokak9',(.62,.54,.42),(.55,.48,.38),.25);karis('kent9',(.66,.56,.40),(.60,.52,.36),.05)
W9=9.;KT=[0,4.6,9.0,13.3,17.3];YB=5.6;MR=(0,3.)   # kat kotları, oda derinliği, merdiven kovası
ODA=[[(-9,-4.5),(-4.5,0),(3,9)],[(-9,0),(3,9)],[(-9,-4.5),(-4.5,0),(3,9)],[(-9,-6),(-6,-3),(-3,0),(3,6),(6,9)]]
PEN=[[],[(x-.65,x+.65,5.9,8.1) for x in(-7.7,-5.6,-3.5,-1.4,1.5,4.2,6.,7.8)],[(x-.5,x+.5,10.3,12.1) for x in(-7.7,-5.6,-3.5,-1.4,1.5,4.2,6.,7.8)],[(x-.38,x+.38,14.7,16.1) for x in(-7.7,-6.4,-5.1,-3.8,-2.5,-1.2,1.5,3.9,5.2,6.6,7.9)]]
DUK=[(-8.4,-5.1),(-3.9,-.6),(3.9,8.1)]
REN=('k1','k4','ahsap','k3','k2','k1')
def yuz(x,y,z,g,b):   # sade göz, kaş, burun, ağız
    t=L();[t.torna([(.001,-.011*b/1.6),(.011,0),(.001,.011*b/1.6)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.030)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98);t=L();kapsul(t,(0,-b*.052,b*.925),(0,-b*.063,b*.904),.007,.013,7);t.tasi(x,y,z,g).ob('ten',98,False)
def kisi(x,y,z,g,i=0,k=0,b=1.62,e=0,uzun=.95):yuz(x,y,z,g,b);insan(x,y,z,g,REN[i%6],90+i%6,(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.55,-.15),(.55,-.15)),((.1,.75),(.1,-.5)))[k],b,e,.08,uzun)
def testi(t,x,y,z,s=1.):t.torna([(.05*s,0+z),(.12*s,.08*s+z),(.16*s,.24*s+z),(.11*s,.38*s+z),(.05*s,.44*s+z),(.075*s,.52*s+z)],x,y,12)
def amfora(t,x,y,z,s=1.):t.torna([(.02*s,z),(.09*s,.15*s+z),(.17*s,.45*s+z),(.17*s,.70*s+z),(.07*s,.86*s+z),(.06*s,1.05*s+z),(.09*s,1.08*s+z)],x,y,12)
def on_duvar():   # kalkan ön yüz: kimlik 30-34
    d=[(a,b,0,3.3) for a,b in DUK]+[(.75,2.25,0,2.9)]+[((a+b)/2-.45,(a+b)/2+.45,3.62,4.2) for a,b in DUK]
    T().duvar(-W9,W9,0,KT[1],d,0,.5).ob('tugla',30);t=T()
    for k in(1,2,3):t.duvar(-W9,W9,KT[k],KT[k+1],PEN[k],0,.5)
    t.ob('tugla',30);t=T();h=T();k2=T()
    for a,b in DUK:t.kutu(a-.22,b+.22,-.10,.12,3.3,3.58);k2.kutu(a,b,.9,.95,3.0,3.3)
    t.kutu(.45,.75,-.16,.12,0,3.05).kutu(2.25,2.55,-.16,.12,0,3.05).kutu(.35,2.65,-.22,.12,3.05,3.35)
    n=len(t.v);t.v+=[(.3,-.25,3.35),(2.7,-.25,3.35),(1.5,-.25,3.95),(.3,.1,3.35),(2.7,.1,3.35),(1.5,.1,3.95)];t.f+=[(n,n+1,n+2),(n+3,n+5,n+4),(n,n+2,n+5,n+3),(n+1,n+4,n+5,n+2)]
    for z in KT[1:4]:t.kutu(-W9-.08,W9+.08,-.12,.1,z-.1,z+.12)
    t.kutu(-W9-.2,W9+.2,-.32,.1,17.0,17.3);t.ob('travert',31)
    for k in(1,2,3):   # pencere üstü tuğla kemer + ahşap kepenk
        for a,b,z0,z1 in PEN[k]:
            c=(a+b)/2;R=(b-a)/2+.12
            for i in range(7):
                u0,u1=pi*(.18+.64*i/7),pi*(.18+.64*(i+1)/7)-.03;j=len(h.v)
                for y in(-.07,.05):
                    for r_,u in((R,u0),(R,u1),(R+.24,u1),(R+.24,u0)):h.v.append((c+r_*cos(u),y,z1-.35+r_*sin(u)*.8))
                h.f+=[tuple(j+q for q in f) for f in((0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0))]
    h.ob('kirec',32);h=T()
    for k in(1,2,3):
        for i,(a,b,z0,z1) in enumerate(PEN[k]):
            g=(b-a)/2
            for s in(-1,1):
                if (i*3+k+(s>0))%4!=0:x=a-g*.92 if s<0 else b+g*.02;q_=-.034*(s>0);h.kutu(x,x+g*.9,-.09+q_,-.02+q_*.5,z0+.02+q_*.2,z1-.05+q_*.2);[h.kutu(x+.03,x+g*.87,-.115+q_,-.08+q_,z0+q*(z1-z0),z0+q*(z1-z0)+.07) for q in(.1,.5,.88)]
    h.ob('ahsap',33);b=T();p=T()   # birinci kat balkonu
    b.kutu(-8.6,-.4,-1.5,0,4.62,4.82);[b.kutu(x-.12,x+.12,-1.45,0,4.2,4.62) for x in(-8.4,-6.8,-4.5,-2.2,-.6)];[p.kutu(-8.55+i*.33,-8.48+i*.33,-1.46,-1.39,4.82,5.72) for i in range(25)];p.kutu(-8.6,-.4,-1.5,-1.36,5.72,5.82);b.ob('ahsap',34);p.ob('ahsap',34)
def bez(x,w,renk):   # dükkân tentesi: ön duvarla kalkar
    ob('t',[(x-w/2,-.02,3.25),(x+w/2,-.02,3.25),(x+w/2,-1.7,2.55),(x-w/2,-1.7,2.55),(x+w/2,-1.7,2.3),(x-w/2,-1.7,2.3)],[(0,3,2,1),(3,5,4,2)],renk,34)
def govde(r):   # döşemeler, bölmeler, arka duvarlar, çatı, merdiven (kesitte de kalır)
    t=T()
    for s in(-1,1):t.kutu(*sorted((s*W9,s*(W9-.5))),.02,12,0,17.3)
    t.kutu(-W9,W9,11.6,12,0,17.3);t.ob('tugla2',36);t=T();b=T()
    for k in(1,2,3,4):
        t.kutu(-W9+.05,MR[0],.06,YB,KT[k]-.32,KT[k]).kutu(MR[1],W9-.05,.06,YB,KT[k]-.32,KT[k])
        for x in [-8.7+i*.75 for i in range(12)]+[3.3+i*.75 for i in range(8)]:b.kutu(x-.11,x+.11,.03,YB,KT[k]-.56,KT[k]-.32)
    t.kutu(-W9,W9,.06,YB,-.3,.03);t.ob('kirec',37);b.ob('ahsap',38);sv=[['krem','kirec','krem'],['kirmizi9','sari9'],['krem','yesil9','krem'],['kirec','krem','kirec','krem','kirec']]
    for k in range(4):   # oda arka duvarı + bölmeler
        for i,(a,c) in enumerate(ODA[k]):
            m=sv[k][i];T().kutu(a+.12,c-.12,YB,YB+.2,KT[k],KT[k+1]-.32).ob(m,40+k*5+i);T().kutu(a if a>-9 else -8.5,(a if a>-9 else -8.5)+.13,.1,YB,KT[k],KT[k+1]-.32).kutu((c if c<9 else 8.5)-.13,c if c<9 else 8.5,.1,YB,KT[k],KT[k+1]-.32).ob(m,40+k*5+i)
            if k==1:   # boyalı panolar: iyi daire
                q=T();z=KT[1];n=5 if i==0 else 3;w=(c-a-1.2)/n;[q.kutu(a+.6+j*w+.12,a+.6+(j+1)*w-.12,YB-.03,YB+.02,z+1.1,z+2.9) for j in range(n)];q.ob('sari9' if i==0 else 'kirmizi9',61);q=T();q.kutu(a+.15,c-.15,YB-.05,YB+.02,z+.0,z+.75).kutu(a+.15,c-.15,YB-.05,YB+.02,z+3.15,z+3.3);q.ob('koyu' if 0 else 'yesil9',62)
            elif k!=1:q=T().kutu(a+.14,c-.14,YB-.03,YB+.02,KT[k],KT[k]+.9);q.ob('travert' if k==0 else 'yatak',63)
    t=T()   # merdiven kovası: her katta iki kol
    for k in range(4):
        z0,z1=KT[k],KT[k+1];n=11;h=(z1-z0)/(2*n)
        if k==3:n=0
        for j in range(n):t.kutu(.2+j*.235,.2+(j+1)*.235,.5,1.9,z0+j*h-.12,z0+(j+1)*h);t.kutu(2.8-(j+1)*.235,2.8-j*.235,2.3,3.7,z0+(n+j)*h-.12,z0+(n+j+1)*h)
        if k<3:t.kutu(.13,.43,.47,3.9,z1-.17,z1+.012);t.kutu(2.57,2.87,.44,3.93,(z0+z1)/2-.17,(z0+z1)/2+.012)
    t.ob('travert',64);T().kutu(0,3,4.2,4.4,0,17).ob('kirec',65);t=L();cati2(t,-W9,W9,0,12,17.3,2.7,.5,.6);t.ob('kiremit',66);T().kutu(-W9-.3,W9+.3,-.35,0,17.12,17.34).ob('ahsap',66)
def yatakli(x,y,z,w,renk,pid,g=2.0):T().kutu(x,x+g,y,y+w,z+.38,z+.50).kutu(x,x+.09,y,y+.09,z,z+.75).kutu(x,x+.09,y+w-.09,y+w,z,z+.75).kutu(x+g-.09,x+g,y,y+.09,z,z+.5).ob('ahsap',pid);T().kutu(x+.08,x+g-.05,y+.03,y+w-.03,z+.50,z+.64).ob(renk,pid+1);t=T();kapsul(t,(x+.26,y+.12,z+.72),(x+.26,y+w-.12,z+.72),.11,.11,10);t.ob('kumas',pid+1,False)
def ocak(x,y,z,s=1.):t=T();t.torna([(.30*s,z+.35*s),(.36*s,z+.50*s),(.33*s,z+.52*s),(.10*s,z+.44*s)],x,y,16);[kapsul(t,(x+.24*s*cos(a),y+.24*s*sin(a),z+.4*s),(x+.32*s*cos(a),y+.32*s*sin(a),z),.03,.025,6) for a in(.5,2.6,4.7)];t.ob('bronz',70);t=T();r=random.Random(3);[t.torna([(.02,z+.42*s),(.06,z+.50*s),(.01,z+.56*s)],x+.2*s*r.uniform(-1,1),y+.2*s*r.uniform(-1,1),6) for _ in range(14)];t.ob('kor',71)
def icler():
    A=T();K_=T();B_=T();R_=T()
    # zemin: 1) sıcak yemek dükkânı
    T().kutu(-8.3,-5.6,1.1,1.9,.03,1.05).kutu(-8.3,-7.55,1.9,3.6,.03,1.05).ob('kirmizi9',72);t=T();t.kutu(-8.36,-5.54,1.04,1.96,1.05,1.14).kutu(-8.36,-7.5,1.96,3.66,1.05,1.14);t.ob('mermer',73)
    for x,y in((-7.9,1.5),(-7.15,1.5),(-6.4,1.5),(-7.93,2.5)):T().torna([(.27,1.10),(.29,1.17),(.22,1.18)],x,y,18).ob('kup',74);T().torna([(.21,1.17),(.21,1.185)],x,y,16).ob('koyu',74)
    for z in(1.9,2.5,3.1):A.kutu(-8.2,-5.,5.2,5.55,z,z+.06);[testi(K_,-7.9+i*.42,5.35,z+.06,.62+.1*(i%3)) for i in range(7)]
    # 2) fırın: kemerli ocak + değirmen + ekmek rafı
    t=T();t.kutu(-4.2,-1.9,3.4,5.5,.03,2.3);t.ob('tugla2',75);t=T();n=14;j=len(t.v);t.v+=[(-3.05+.62*cos(pi*i/n),3.36,.95+.72*sin(pi*i/n)) for i in range(n+1)];t.f.append(tuple(range(j,j+n+1)));t.ob('kor',76);T().kutu(-3.85,-2.25,3.2,3.4,.80,.95).ob('travert',75)
    t=T();t.torna([(.55,.03),(.55,.35),(.42,.4),(.16,.95),(.15,1.0),(.42,1.5),(.44,1.62),(.30,1.6)],-1.15,2.2,20);t.ob('bazalt9',77,False);kapsul(A,(-1.9,2.2,1.),(-.45,2.2,1.),.05,.05,8);A.kutu(-4.25,-2.4,.95,1.75,.03,.95);[R_.torna([(.17,.96),(.19,1.02),(.12,1.10),(.01,1.12)],-4.0+i*.4,1.2+.36*(i%2),12) for i in range(4)];[R_.torna([(.15,z),(.17,z+.06),(.10,z+.13),(.01,z+.14)],-1.55+i*.36,5.3,12) for z in(2.06,2.66) for i in range(4)];[A.kutu(-1.75,-.2,5.1,5.55,z,z+.06) for z in(2.,2.6)]
    # 3) şarap dükkânı
    for j in range(3):
        for i in range(7-j):amfora(K_,4.2+i*.52+j*.26,4.7-j*.05,.03+j*.72,1.05)
    A.kutu(5.6,8.2,1.3,2.,.86,.95).kutu(5.7,5.85,1.4,1.9,.03,.86).kutu(7.95,8.1,1.4,1.9,.03,.86);[testi(K_,5.9+i*.45,1.65,.95,.6) for i in range(5)]
    z=KT[1]   # birinci kat: iyi daire
    yatakli(-8.1,3.7,z,1.0,'kirmizi9',78);yatakli(-3.0,3.7,z,1.0,'mavi9',78,2.2);t=T();t.torna([(.30,z),(.08,z+.08),(.07,z+.62),(.55,z+.68),(.55,z+.74)],-4.6,2.9,22);t.ob('mermer',80);[testi(K_,-4.8+i*.3,2.9,z+.74,.5) for i in range(2)];R_.torna([(.1,z+.74),(.2,z+.84),(.02,z+.80)],-4.4,3.1,12)
    t=T();[t.torna([(.18,z),(.03,z+.06),(.03,z+1.5),(.16,z+1.55),(.02,z+1.6)],x,4.8,12) for x in(-5.7,-3.5)];t.ob('bronz',81);T().kutu(-6.6,-3.0,1.2,4.6,z,z+.03).ob('mavi9',82);T().kutu(-6.3,-3.3,1.5,4.3,z+.03,z+.045).ob('kirmizi9',82)
    A.kutu(3.6,4.9,4.9,5.5,z,z+1.9);A.kutu(5.6,7.6,2.4,3.5,z+.72,z+.8);[A.kutu(x,x+.1,y,y+.1,z,z+.72) for x in(5.65,7.45) for y in(2.45,3.35)];[testi(K_,5.9+i*.5,2.9,z+.8,.55) for i in range(3)];z=KT[2]   # ikinci kat
    yatakli(-8.3,3.9,z,.95,'yesil9',83);A.kutu(-6.1,-5.,4.7,5.4,z,z+.62);A.kutu(-6.3,-5.2,2.0,2.8,z+.66,z+.73);[A.kutu(x,x+.07,2.05,2.75,z,z+.66) for x in(-6.25,-5.32)];testi(K_,-5.7,2.4,z+.73,.6)
    [A.kutu(x,x+.09,3.8,3.9,z,z+2.2) for x in(-3.6,-1.6)];A.kutu(-3.7,-1.4,3.78,3.92,z+2.1,z+2.2);T().kutu(-3.45,-1.65,3.83,3.87,z+.75,z+2.1).ob('mavi9',84);yatakli(6.2,3.9,z,.95,'k4',83);A.kutu(3.7,4.9,4.6,5.4,z,z+.7);ocak(4.6,2.1,z);testi(K_,5.5,4.9,z,1.1)
    z=KT[3]   # en üst: dar odalar, yer yatağı, mangal, küp
    for i,(a,c) in enumerate(ODA[3]):
        x=a+.35;t=T();t.kutu(x,x+1.7,4.2,5.2,z,z+.14);t.ob(('yatak','k1','yatak','k4','yatak')[i],86);t=T();kapsul(t,(x+.2,4.35,z+.22),(x+.2,5.05,z+.22),.10,.10,8);t.ob('kumas',86,False)
        if i in(0,2,4):ocak(a+2.1,2.0,z,.85)
        testi(K_,c-.5,4.7,z,1.35);A.kutu(a+.9,a+1.5,2.9,3.3,z+.38,z+.44).kutu(a+.95,a+1.0,2.95,3.25,z,z+.38).kutu(a+1.4,a+1.45,2.95,3.25,z,z+.38)
    t=T();[kapsul(t,(a+.15,3.6,z+2.6),(c-.15,3.6,z+2.6),.015,.015,5) for a,c in(ODA[3][1],ODA[3][3])];t.ob('koyu',87)
    for j,(x,r_) in enumerate(((-5.4,'k1'),(-4.6,'k3'),(-3.9,'k4'),(3.6,'k2'),(4.5,'k1'),(5.2,'k3'))):T().kutu(x,x+.62,3.58,3.62,z+1.75,z+2.62).ob(r_,87)
    A.ob('ahsap',88);K_.ob('kup',89,False);R_.ob('ekmek',89,False)
    # insanlar
    kisi(-6.9,2.7,.03,0,4,2);kisi(-3.0,2.5,.03,pi-.3,0,2);kisi(6.9,2.6,.03,0,3,1);kisi(-6.6,3.0,KT[1],-.5,1,1,1.6);kisi(-2.4,2.6,KT[1],.5,4,2);kisi(6.6,4.2,KT[1],0,3,2);kisi(-5.7,3.5,KT[2],0,0,2);kisi(-2.6,3.1,KT[2],pi,1,2);kisi(4.6,3.1,KT[2],0,3,2,1.55)
    kisi(-7.2,3.0,KT[3],.7,2,2,1.55);kisi(-3.9,2.4,KT[3],.2,5,0,1.6);kisi(-1.5,3.2,KT[3],-.4,3,2,1.55);kisi(4.6,2.3,KT[3],-.2,0,0,1.58);kisi(7.1,3.1,KT[3],.9,4,2)
    for k,j,y in((0,5,1.2),(1,6,1.2),(2,4,1.2)):   # merdivende su taşıyanlar
        h=(KT[k+1]-KT[k])/22;x=.2+(j+.5)*.235;z=KT[k]+(j+1)*h;kisi(x,y,z,pi/2,(0,3,1)[k],3,1.55);t=T();testi(t,x-.0+.30*0,y-.24,z+1.50,1.15);t.ob('kup',97,False)
M['kiremit2']=mat('kiremit2',(.56,.22,.13));M['alev']=mat('alev',(1.,.55,.10),.6);M['bazalt9']=mat('bazalt9',(.34,.32,.30),.9,o=1.5)
def fistik(P,pid=7):   # şemsiye çamı
    t=T();g=T()
    for x,y,z,h in P:
        ph=x*3;kapsul(g,(x,y,z-.3),(x+.05*h*sin(ph),y,z+h*.72),h*.028,h*.018,8)
        for k in range(5):a=ph+k*1.256;kapsul(g,(x+.05*h*sin(ph),y,z+h*.66),(x+h*.22*cos(a),y+h*.22*sin(a),z+h*.84),h*.012,h*.007,6)
        for k in range(6):
            a=ph+k*1.05;R=h*(.21 if k else .24);X=x+(h*.21*cos(a) if k else 0);Y=y+(h*.21*sin(a) if k else 0);Z=z+h*(.86+.03*(k%2));t.torna([(R*.35,Z-R*.16),(R*.95,Z-R*.08),(R*1.02,Z+R*.08),(R*.75,Z+R*.34),(R*.3,Z+R*.46),(.01,Z+R*.48)],X,Y,12,lambda u,q:1+.09*sin(5*u+q*4+ph))
    t.ob('selvi',pid,False);g.ob('ahsap',pid,False)
def blok(x,y,w,d,h,g,pid,yan=True,m='tugla',kat=None):   # komşu apartman: dükkânlı zemin, sıra pencereler, kiremit çatı
    kat=kat or max(2,round(h/4.2));kh=h/kat;t=L();dl=[];n=int((w-1)/2.3)
    for k in range(kat):
        for i in range(n):c=-w/2+(i+.5)*w/n;dl.append((c-.75,c+.75,0,2.8) if k==0 else (c-.42,c+.42,k*kh+1.2,k*kh+2.8))
    t.duvar(-w/2,w/2,0,h,dl,-d/2,-d/2+.3).kutu(-w/2,-w/2+.3,-d/2+.3,d/2,-1,h).kutu(w/2-.3,w/2,-d/2+.3,d/2,-1,h).kutu(-w/2+.3,w/2-.3,d/2-.3,d/2,-1,h);t.tasi(x,y,0,g).ob(m,pid);u=L();u.kutu(-w/2+.3,w/2-.3,-d/2+.5,d/2-.3,-1,h-.1)
    if yan:
        for s in(-1,1):
            for k in range(1,kat):
                for i in range(int((d-1)/2.6)):c=-d/2+1.5+i*2.6;X=s*(w/2+.02);u.kutu(X-.03,X+.03,c-.42,c+.42,k*kh+1.2,k*kh+2.8)
    u.tasi(x,y,0,g).ob('koyu',pid+1);t=L();[t.kutu(-w/2-.1,w/2+.1,-d/2-.14,-d/2+.05,k*kh-.1,k*kh+.12) for k in range(1,kat)];t.kutu(-w/2-.25,w/2+.25,-d/2-.3,d/2+.25,h-.2,h+.02);t.tasi(x,y,0,g).ob('travert',pid+1);t=L();cati2(t,-w/2,w/2,-d/2,d/2,h,d*.20,.8,.45);t.tasi(x,y,0,g).ob('kiremit' if int(abs(x)*7+abs(y)*3)%3 else 'kiremit2',pid+2)
def harabe_duvar(t,x0,x1,y0,y1,ust,r,e=.05):   # kademeli kırık tuğla duvar; ust(u)
    lx=x1-x0>y1-y0;a,b=(x0,x1) if lx else (y0,y1);u=a
    while u<b-.05:
        w=min(b-u,r.uniform(.5,1.1));h=max(.25,ust(u+w/2))
        if lx:t.kutu(u,u+w,y0,y1,-.3,h)
        else:t.kutu(x0,x1,u,u+w,-.3,h)
        u+=w
def zemin9(m,X,Y,n,f_,mm=6):
    v=[(X[0]+(X[1]-X[0])*i/(n-1),Y[0]+(Y[1]-Y[0])*j/(n-1)) for j in range(n) for i in range(n)];ob('z',[(x,y,f_(x,y)) for x,y in v],[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],m,mm,False)
def tas_yol(x0,x1,y0,y1,r,pid=14,eks=0):   # çok köşeli bazalt kaldırım
    t=T();s=1.05;ny=int((y1-y0)/s);nx=int((x1-x0)/s)
    for j in range(ny):
        for i in range(nx):
            if r.random()<eks:continue
            cx=x0+(i+.5+.5*(j%2))*s;cy=y0+(j+.5)*s;k=len(t.v);m=6;z=r.uniform(.02,.06);t.v+=[(cx+s*.57*cos(2*pi*q/m+.5)*r.uniform(.86,1.),cy+s*.57*sin(2*pi*q/m+.5)*r.uniform(.86,1.),z) for q in range(m)]+[(cx+s*.62*cos(2*pi*q/m+.5),cy+s*.62*sin(2*pi*q/m+.5),-.1) for q in range(m)];t.f.append(tuple(range(k,k+m)));t.f+=[(k+q,k+m+q,k+m+(q+1)%m,k+(q+1)%m) for q in range(m)]
    t.ob('bazalt9',pid)
SOK=('R9','D9','K9','F9','S9','B9','O9','M9')
if ad in SOK:
    r=random.Random(9);h9=lambda x,y:-.08+.05*noise.noise(Vector((x*.2,y*.2,1)));gece=ad=='F9'
    {'S9':lambda:kam((-6.2,-8.2,2.7),(-4.6,2.,1.75),42),'B9':lambda:kam((-6.6,-9.5,8.3),(-4.3,2.5,6.7),44),'O9':lambda:kam((-3.4,-10.5,16.9),(-4.3,2.5,14.9),44),'M9':lambda:kam((-1.2,-15,11.),(1.6,1.5,8.6),50)}.get(ad,lambda:kam((-10,-45,17.5),(0,0,7.6),70))()
    zemin9('cim9' if ad=='R9' else 'sokak9',(-60,60),(-60,60),90,h9);tas_yol(-40,40,-9.5,-2.6,r,14,.06 if ad=='R9' else 0);T().kutu(-40,40,-2.6,-.02,-.2,.12).kutu(-40,40,-11.6,-9.5,-.2,.12).ob('travert' if ad!='R9' else 'harabe',15)
    if ad!='R9':
        govde(r);icler()
        if ad=='D9':on_duvar();bez(-6.75,3.6,'k2');bez(-2.25,3.6,'kumas');bez(6.,4.4,'k3')
        for x,w,h,m in((-20.5,17,15.5,'tugla2'),(20.5,17,16.6,'tugla')):blok(x,6,w,12,h,0,100 if x<0 else 104,True,m)
        for i,(x,y,w,d,h) in enumerate(((-26,28,20,14,14),(-3,29,22,14,15.5),(22,30,20,14,13),(-14,50,26,14,15),(16,51,24,14,16.5),(-40,50,20,14,14))):blok(x,y,w,d,h,0,108+i*3,False)
        daglar(-90)
        if ad in('D9','K9','F9'):
            P=[(-7.6,-1.2,.12,.3,1,1),(-5.4,-1.5,.12,2.9,4,0),(-2.9,-1.3,.12,3.1,3,2),(1.5,-1.4,.12,.1,0,0),(5.,-1.6,.12,2.7,2,1),(7.4,-1.3,.12,-.4,5,0),(-9.8,-5.,.05,1.6,3,0),(-4.4,-6.3,.05,-1.5,0,2),(-3.5,-5.4,.05,-1.6,4,0),(2.6,-5.2,.05,1.5,1,0),(8.6,-6.8,.05,-1.5,3,0),(9.6,-4.6,.05,1.6,2,0),(-8.2,-10.6,.12,.2,2,0),(-6.9,-10.4,.12,-.5,1,1),(3.4,-10.8,.12,3.,0,0),(6.2,-8.4,.05,1.4,4,0)]
            for x,y,z,g,i,k in(P if not gece else P[:3]+P[9:12]):kisi(x,y,z,g,i,k)
            t=L();t.kutu(-.7,.7,-1.2,1.2,.62,.74);[t.kutu(s*.7-.04,s*.7+.04,-1.2,1.2,.74,1.15) for s in(-1,1)]   # el arabası
            for s in(-1,1):n=len(t.v);t.torna([(.004,-.05),(.55,-.05),(.55,.05),(.004,.05)],0,0,18);t.v[n:]=[(s*.86+c,b,.55+a) for a,b,c in t.v[n:]]
            kapsul(t,(-.5,-1.2,.7),(-.4,-2.4,.9),.04,.04,6);kapsul(t,(.5,-1.2,.7),(.4,-2.4,.9),.04,.04,6);t.tasi(4.8,-7.0,.05,-pi/2).ob('ahsap',98);t=L();[amfora(t,a,b,.70,.95) for a in(-.35,.1,.45) for b in(-.8,-.2,.4,.9)];t.tasi(4.8,-7.,.05,-pi/2).ob('kup',98,False)
        # ön meydan: çeşme (aşağıdaki su), tezgâhlar
        t=T();t.kutu(-4.6,-.4,-18.4,-15.6,0,.95).kutu(-3.1,-1.9,-15.6,-14.9,0,2.3).kutu(-3.3,-1.7,-15.7,-14.8,2.3,2.5);t.ob('travert',16);T().kutu(-4.25,-.75,-18.05,-15.9,.95,.97).ob('su',17);t=T();kapsul(t,(-2.5,-15.6,1.7),(-2.5,-15.95,1.62),.09,.07,9);kapsul(t,(-2.5,-15.95,1.6),(-2.5,-16.15,.97),.05,.06,7);t.ob('su',17)
        T().kutu(-40,40,-21.5,-11.6,-.2,.05).ob('zemin',18)
        for i,(x,y,m) in enumerate(((-9.6,-15.5,'k4'),(5.2,-15.,'k2'),(10.2,-16.4,'k3'),(-12.8,-19,'k1'),(6.8,-20.2,'kumas'))):
            t=T();[t.kutu(x+a*1.5-.06,x+a*1.5+.06,y+b*1.1-.06,y+b*1.1+.06,0,2.1) for a in(-1,1) for b in(-1,1)];t.kutu(x-1.4,x+1.4,y-.8,y+.3,.75,.9);t.ob('ahsap',19);ob('te',[(x-1.75,y-1.5,2.15),(x+1.75,y-1.5,2.15),(x+1.75,y+1.4,2.75),(x-1.75,y+1.4,2.75)],[(0,1,2,3)],m,19);t=T();[t.torna([(.05,.9),(.22,.98),(.25,1.12),(.02,1.2)],x-1.1+q*.55,y-.45+.35*(q%2),10) for q in range(5)];t.ob(('ekmek','yesil9','kup')[i%3],19,False)
        t=T();[amfora(t,-6.3+q*.42,-19.4+.3*(q%2),.05,1.1) for q in range(4)];t.ob('kup',19,False)
        for x,y,g,i,k in((-1.0,-19.,pi+.2,0,2),(-3.6,-19.1,pi-.2,3,1),(-5.4,-17.2,-pi/2-.2+pi,4,0),(.5,-17.,pi/2+pi,1,2),(-9.4,-13.7,0,5,1),(5.4,-13.4,0,2,2),(4.4,-17.4,pi,1,0),(9.4,-13.9,.2,0,0),(8.9,-18.7,2.8,4,0),(2.6,-14.6,1.,5,0),(-7.4,-18.,1.4,3,0)):kisi(x,y,.05,g,i,k)
        if ad in('S9',):kisi(-5.2,-.4,.05,pi+.3,1,1);kisi(-8.0,-.6,.05,pi-.4,3,0);kisi(-2.6,.1,.05,pi+.2,0,2)
        if gece:   # en üst odada yangın
            t=T()
            for i in range(16):x,y=7.5+1.1*cos(i*2.4)*(i/16),2.+1.3*sin(i*2.4)*(i/16);h=1.9*(1-i/22);t.torna([(.05,KT[3]),(.26,KT[3]+h*.2),(.20,KT[3]+h*.45),(.09,KT[3]+h*.75),(.005,KT[3]+h)],x,y,9,lambda a,q:1+.2*sin(3*a+q*4+i))
            t.ob('alev',72,False)
            for x,y,z,e in((-6.7,2.,3.6,150),(-2.8,2.6,2.6,170),(6,2.2,3.6,120),(-4.6,2.4,7.6,210),(6.4,2.6,7.4,110),(-6.8,2.2,11.6,70),(-2.4,2.3,11.6,55),(5.,2.2,11.4,80),(-7.4,2,15.6,55),(7.4,2.6,14.6,420),(6.6,-2,17.2,260),(4.5,2.4,15.3,120),(1.5,1.6,7,40)):isik((x,y,z),e,.25,(1,.62,.28) if e<400 else (1,.45,.14))
    else:   # bugün
        t=T();hr=lambda s,a,b,c=1.:(lambda u:max(a,min(b,(a+b)/2+c*(b-a)*(.9*noise.noise(Vector((u*.22,s,2)))+.45*noise.noise(Vector((u*.7,s,7)))))))
        yu=hr(1,3.9,8.4,1.4);d=[(a,b,0,3.3) for a,b in DUK]+[(.75,2.25,0,2.9)]
        x=-W9
        while x<W9-.02:   # ön yüz: dükkân açıklıkları ayakta, üst kat kırık
            w=min(.6,W9-x);c=x+w/2;h=yu(c);ac=[q for q in d if q[0]<c<q[1]]
            pn=[q for q in PEN[1] if q[0]-.05<c<q[1]+.05]
            if ac:t.kutu(x,x+w,0,.5,ac[0][3],max(h,ac[0][3]+.5) if not pn else min(max(h,4.4),5.9)); 
            elif pn and h>5.9:t.kutu(x,x+w,0,.5,-.3,5.9)
            else:t.kutu(x,x+w,0,.5,-.3,h)
            x+=w
        for s in(-1,1):harabe_duvar(t,*sorted((s*W9,s*(W9-.5))),.5,11.57,hr(4+s,3.2,8.4,1.2),r)
        for q in(-4.5,0,3):harabe_duvar(t,q-.2,q+.2,.5,YB,hr(q,2.6,6.6,1.2),r)
        harabe_duvar(t,-W9+.03,W9-.03,YB,YB+.4,hr(9,3.4,8.6,1.3),r);harabe_duvar(t,-W9,W9,11.6,12,hr(12,2.6,6.4,1.3),r);t.ob('harabe',30);t=T();[t.kutu(.2+j*.235,.2+(j+1)*.235,.55,1.9,-.1,(j+1)*.21) for j in range(11)];[t.kutu(a-.22,b+.22,-.10,.12,3.3,3.58) for a,b in DUK];t.ob('travert',64)
        for x,w in((-20.5,17),(20.5,17)):
            t=T();s=x*.3
            for k in range(5):q=x-w/2+k*w/4;harabe_duvar(t,q-.25,q+.25,.03,11.97,hr(s+k,1.2,4.6,1.2),r)
            harabe_duvar(t,x-w/2,x+w/2,5.6,6,hr(s+7,1.5,5.2,1.2),r);harabe_duvar(t,x-w/2,x+w/2,11.6,12,hr(s+9,1.4,4.2),r);[harabe_duvar(t,x-w/2+k*w/4,x-w/2+k*w/4+1.1,0,.5,hr(s+k+20,1.6,4.4),r) for k in range(4)];t.ob('harabe',34)
        t=T();[harabe_duvar(t,a,a+r.uniform(5,13),y,y+.5,hr(y+a,.8,4.2),r) for y in(20,27,36,46) for a in(-38,-20,-4,12,28)];[harabe_duvar(t,a,a+.5,y+.03,y+7,hr(y-a,.8,3.6),r) for y in(20,36) for a in(-34,-26,-15,-6,3,12,21,31)];t.ob('harabe',35)
        t=T();[harabe_duvar(t,a,a+w,y,y+.5,hr(a+y,.35,1.7),r) for a,w,y in((-13,6,-14),(-5,4,-14.4),(4,8,-14),(-12,9,-20),(2,10,-20.4))];[harabe_duvar(t,a,a+.5,y+.03,y+5.97,hr(a-y,.35,1.6),r) for a,y in((-12.5,-20),(-3,-20),(4,-20),(11.5,-20))]
        for _ in range(60):x,y,s=r.uniform(-15,15),r.uniform(-24,-12.4),r.uniform(.2,.7);tirtik(t,x,x+s*1.5,y,y+s,-.1,s*.5,r,.05)
        t.ob('harabe',19);T().kutu(6.5,9.7,-19.2,-16.6,0,.5).ob('travert',16);bb.turist(1.8,-17.2,.0,3,2.4);bb.turist(2.8,-17.6,.0,10,2.0)
        G=[]
        for _ in range(3600):
            x,y=r.uniform(-34,34),r.uniform(-30,44)
            if -11.8<y<.2 or(abs(x)<9.6 and y<12.4 and r.random()<.75):continue
            G.append((x,y,h9(x,y)))
        otlar(G,r,.42);otlar([(r.uniform(-9,9),.25,yu(0)+0) for _ in range(0)],r);fistik([(-19,19,0,15),(-7,24,0,17),(11,21,0,16),(23,24,0,15),(1,40,0,18),(-30,34,0,17),(31,42,0,18),(-15,52,0,19),(17,55,0,19)]+[(r.uniform(-120,120),r.uniform(66,130),0,r.uniform(13,20)) for _ in range(46)]);daglar(-90)
        for i,(x,y,g) in enumerate(((-6.4,-5.6,pi+.2),(-5.3,-6.2,pi-.2),(1.6,-4.2,pi),(4.6,-6.6,1.7),(5.7,-6.3,1.5),(7.6,-3.8,2.4),(-8.6,-10.4,pi+.5),(-1.6,3.1,.4),(6.1,2.6,-.5))):bb.turist(x,y,.05,i,g)
    n=dict(mer=(1.5,0,0),orta=(0,0,8.6),alt=(0,0,.1),t0=(9.6,-.1,.1),t20=(9.6,-.1,20.),ust=(0,0,17.3),d1=(-6.75,1.,1.2),d2=(-2.6,1.4,1.2),d3=(6.8,1.6,1.),k1=(-4.5,2.,KT[1]+1.4),k2=(-4.5,2,KT[2]+1.4),k3=(-4.5,2,KT[3]+1.4),k2s=(6,2,KT[2]+1.4),k1s=(6,2,KT[1]+1.4),k3s=(7.5,2,KT[3]+1.2),mer1=(1.5,1.2,6.),mer2=(1.2,1.,KT[2]+2.),balkon=(-4.5,-1.5,5.3),pen=(-1.4,0,7.),kup=(-.5,4.7,KT[3]+.4),man=(-6.9,2.,KT[3]+.5),dolia=(-7.15,1.5,1.15),ekmek=(-3.6,1.4,1.05),firin=(-3.05,3.3,1.2),ates=(7.5,1.5,KT[3]+1.),catiates=(6.8,0,KT[4]+1.2),yatak=(-5.1,4.6,KT[3]+.15))
    bitir(n,**(dict(gunes=(-.42,-.72,.55),guc=4.0,gg=.85) if not gece else dict(gunes=(-.4,-.6,.6),guc=.30,gg=.16,gok=(.30,.38,.75))))
else:
    yeni=ad=='U9';kam((-34,-130,82),(2,44,0),40);S.camera.data.clip_end=20000;r=random.Random(90);karis('cimg',(.44,.50,.20),(.60,.55,.27),.03)
    hz=lambda x,y:-.2+.25*noise.noise(Vector((x*.05,y*.05,1)))-7*max(0,min(1,(y-158)/10))   # kuzeyde Tiber
    XX=[-700+i*20 for i in range(28)]+[-140+i*4 for i in range(76)]+[164+i*20 for i in range(30)];YY=[-180+i*6 for i in range(52)]+[132+i*3 for i in range(14)]+[260+i*30 for i in range(40)];nx=len(XX);nehir=lambda y:-7*(1 if 170<=y<=250 else 0)
    ob('ar',[(x,y,(hz(x,min(y,150)) if y<160 else -3.5 if y<246 else 0)) for y in YY for x in XX],[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(YY)-1) for i in range(nx-1)],'cimg',6,False);ob('su',[(-900,150,-1.2),(900,150,-1.2),(900,252,-1.2),(-900,252,-1.2)],[(0,1,2,3)],'deniz',8);daglar(0)
    if yeni:T().kutu(-125,150,-92,150,-1,.02).ob('kent9',5)
    # sokak ızgarası
    XS=[-118,-88,-58,-24,10,42,74,106,138];YS=[-88,-60,-32,-4,24,54,84,112,140];t=T()
    for x in XS:t.kutu(x-3,x+3,-90,146,-.5,.06)
    for y in YS:t.kutu(-121,141,y-3,y+3,-.5,.065)
    t.ob('yer' if yeni else 'bazalt9',14);TM=(-7,69);pid=20;P=[];F=[]
    for i,(xa,xb) in enumerate(zip(XS,XS[1:])):
        for j,(ya,yb) in enumerate(zip(YS,YS[1:])):
            x0,x1,y0,y1=xa+4,xb-4,ya+4,yb-4;cx,cy=(x0+x1)/2,(y0+y1)/2;w,d=x1-x0,y1-y0;pid=20+(i*8+j)*3%180
            if (i,j) in((3,5),):   # Capitolium: yüksek tuğla tapınak
                T().kutu(x0,x1,y0-2,y1+2,-.3,.12).ob('zemin' if yeni else 'yer',15);t=T();X,Y=cx,cy+4;t.kutu(X-8,X+8,Y-8,Y+9,0,5.4)
                [t.kutu(X-6,X+6,Y-8-1.0*(q+1),Y-8-1.0*q,0,5.4-.75*(q+1)) for q in range(7)]
                if yeni:t.ob('travert',210);T().kutu(X-7.5,X+7.5,Y-2,Y+8.5,5.4,17).ob('tugla',211);[T().torna([(1.0,5.4),(1.0,5.9),(.8,6),(.7,16),(1.,16.8),(1.05,17)],X-7+q*2.8,Y-7,14).ob('mermer',212,False) for q in range(6)];t=L();t.kutu(-8.2,8.2,-8.4,9,0,1.2);t.tasi(X,Y,17,0).ob('mermer',212);t=L();cati2(t,-8.6,8.8,-8.4,8.4,0,3.6,.8);t.tasi(X,Y,18.2,pi/2).ob('kiremit',213)
                else:
                    t.ob('harabe',210);t=T();hh=lambda u:14.5+2.6*noise.noise(Vector((u*.4,1,1)));harabe_duvar(t,X-7.5,X-6.3,Y-2,Y+8.5,hh,r);harabe_duvar(t,X+6.3,X+7.5,Y-2,Y+8.5,hh,r);harabe_duvar(t,X-7.5,X+7.5,Y+7.3,Y+8.5,hh,r);[harabe_duvar(t,a,b,Y-2,Y-.8,hh,r) for a,b in((X-7.5,X-2),(X+2,X+7.5))];t.ob('harabe',211)
                continue
            if (i,j)==(3,4):   # forum meydanı
                T().kutu(x0,x1,y0,y1,-.3,.13).ob('zemin' if yeni else 'yer',15)
                for q in range(9):
                    for X in(x0+1.2,x1-1.2):
                        Y=y0+1+q*(d-2)/8
                        if yeni:T().torna([(.6,.1),(.6,.5),(.42,.6),(.36,5.),(.6,5.4)],X,Y,12).ob('mermer',214,False)
                        elif r.random()<.7:T().torna([(.6,.1),(.6,.5),(.42,.6),(.40,r.uniform(1,4.5))],X,Y,12).ob('mermer',214,False)
                if yeni:T().kutu(x0+.5,x0+1.9,y0,y1,5.4,6.1).kutu(x1-1.9,x1-.5,y0,y1,5.4,6.1).ob('travert',214);[kisi(r.uniform(x0+3,x1-3),r.uniform(y0+2,y1-2),.13,r.random()*6,q,q%3) for q in range(22)]
                continue
            if yeni:
                h=r.choice((12,14.5,16.5,17.,13));q=r.random();dd=min(8.2,d*.36)
                blok(cx,y0+dd/2,w,dd,h,0,pid,True,('tugla','tugla2')[(i+j)%2]);blok(cx,y1-dd/2,w,dd,h-r.choice((0,0,2.)),pi,pid,True,('tugla','tugla2')[(i+j)%2])
                if q<.7:
                    for s in(-1,1):blok(cx+s*(w/2-3.2),cy,d-2*dd,6.2,h-1.2,s*pi/2,pid,False,('tugla','tugla2')[(i+j)%2])
                P+=[(cx+r.uniform(-4,4),cy,0,r.uniform(5,8)) for _ in range(1+(q>.7))]
                if j<5:
                    for a in range(int(w/4.6)):
                        if r.random()<.62:X=x0+2.4+a*4.6;ob('te',[(X-1.7,y0-.02,3.0),(X+1.7,y0-.02,3.0),(X+1.7,y0-1.7,2.4),(X-1.7,y0-1.7,2.4)],[(0,3,2,1)],r.choice(('k2','k4','k3','kumas','yesil9')),200+a%5)
            else:
                t=T();q=r.uniform(.5,1.2);yk=r.random()<.25;hu=lambda u,s=0:max(.4,(1.9 if not yk else 3.6)*q+2.8*noise.noise(Vector((u*.16,s+i*3.1,j*2.7))));nb=5
                for s,y in enumerate((y0,y0+d*.3,y0+d*.7,y1-.6)):harabe_duvar(t,x0,x1,y,y+.6,lambda u,s=s:hu(u,s),r)
                for k in range(nb+1):
                    X=x0+k*(w-.6)/nb
                    for s,(a,b) in enumerate(((y0,y0+d*.3),(y0+d*.7,y1))):
                        if r.random()<.88:harabe_duvar(t,X+.02,X+.58,a+.03,b-.03,lambda u,s=s:hu(u,s+9+k),r)
                t.ob('harabe',pid);[F.append((r.uniform(x0+2,x1-2),r.uniform(y0+2,y1-2),0,r.uniform(9,15))) for _ in range(r.choice((0,0,1,1,2)))]
    if yeni:
        for i in range(230):
            if i%2:x,y=r.choice(XS[2:7])+r.uniform(-2,2),r.uniform(-86,110)
            else:x,y=r.uniform(-80,100),r.choice(YS[:6])+r.uniform(-2,2)
            kisi(x,y,.07,r.random()*6,i,i%3)
        agac(P)
        for x,y,a in((-60,205,.1),(20,196,-.06),(95,210,.12),(-150,214,0)):   # nehir tekneleri
            t=L()
            for j in range(9):u=j/8;w=3.6*sin(pi*min(1,.12+u*.88))**.6;z0=-1.+(abs(u-.5)*2)**3*2.4;t.v+=[(-12+24*u,-w,1.6+z0+1),(-12+24*u,0,-1),(-12+24*u,w,1.6+z0+1)]
            for j in range(8):b=j*3;t.f+=[(b,b+3,b+4,b+1),(b+1,b+4,b+5,b+2),(b,b+2,b+5,b+3)]
            t.kutu(-.22,.22,-.22,.22,1,14);t.tasi(x,y,-1.2,a).ob('ahsap',250);L().kutu(-.4,-.25,-5.6,5.6,5,12.5).tasi(x,y,-1.2,a+.6).ob('yelken',251)
    else:
        for i in range(46):x,y=(r.choice(XS[2:7])+r.uniform(-2,2),r.uniform(-80,110)) if i%2 else (r.uniform(-70,90),r.choice(YS[1:6])+r.uniform(-2,2));bb.turist(x,y,.07,i,r.random()*6)
        G=[]
        for _ in range(5000):
            x,y=r.uniform(-125,145),r.uniform(-110,140)
            if min(abs(x-q) for q in XS)<3.2 or min(abs(y-q) for q in YS)<3.2:continue
            G.append((x,y,0))
        otlar(G,r,.9)
    F+=[(r.uniform(-330,-135),r.uniform(-60,150),0,r.uniform(12,19)) for _ in range(46)]+[(r.uniform(152,360),r.uniform(-60,150),0,r.uniform(12,19)) for _ in range(46)]+[(r.uniform(-300,330),r.uniform(262,420),0,r.uniform(12,19)) for _ in range(80)]+[(r.uniform(-130,140),r.uniform(-150,-98),0,r.uniform(8,11)) for _ in range(12)]
    fistik([q for q in F if math.hypot(q[0]+34,q[1]+130)>42])
    bitir(dict(mer=(-7,69,0),tap=(-7,74,18),nehir=(20,196,0),sokak=(10,-10,0),ev=(26,-18,16)),gunes=(-.45,-.62,.62),guc=4.2,gg=.8,YOL=(lambda u:((-34+34*u,-130+66*u,82-46*u),(2+4*u,44-6*u,0),40)) if len(sys.argv)>4 else None)
