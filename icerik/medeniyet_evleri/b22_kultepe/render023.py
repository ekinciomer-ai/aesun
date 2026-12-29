"""Bölüm 22 · Kültepe (Kaniş). VS bugün uçuş, GS bugün, US MÖ 1875 civarı (aynı bitiş kamerası); KR sokakta eşek kervanı; EV tüccar evi, EU damı kalkmış, EG üst katı kalkmış,
YF yangın, YK yanmış ve çökmüş ev (beşi aynı kamera); AR arşiv odası, ZF tablet ve zarf yakın, SC toprak kesiti, TL tablet ve telefon. +y güneybatı (höyük, Erciyes). Mesafeler sıkıştırılmış; ev planı, saray ve eşya temsilî."""
from klasik import *
for a,c in dict(kerpic=(.80,.63,.43),kerpic2=(.72,.55,.37),kerpic3=(.87,.74,.55),siva23=(.90,.82,.66),dam=(.74,.61,.42),tasb=(.62,.58,.50),tasb2=(.52,.48,.42),kirmizi=(.62,.16,.10),lacivert=(.13,.24,.45),sari=(.88,.64,.20),yesil2=(.28,.42,.26),keten=(.93,.89,.78),mor2=(.42,.22,.36),kil=(.78,.60,.42),kil2=(.70,.52,.36),kil3=(.84,.68,.50),cizi=(.36,.23,.14),esek=(.50,.45,.40),esek2=(.40,.32,.26),yele=(.16,.12,.10),agiz=(.86,.82,.74),kup23=(.72,.40,.24),kup24=(.82,.58,.38),hasir=(.82,.67,.38),ahs=(.46,.29,.16),ahs2=(.33,.20,.11),islik=(.13,.10,.09),yanik=(.30,.20,.16),yanik2=(.58,.30,.18),kul=(.52,.48,.44),kar=(.96,.97,.99),dagm=(.50,.52,.58),toprak1=(.45,.33,.21),toprak2=(.64,.50,.34),toprak3=(.55,.41,.27),yesilmesaj=(.45,.78,.52),grimesaj=(.86,.88,.91),lacivk=(.10,.12,.18),duvarm=(.82,.80,.76)).items():M[a]=mat(a,c,.9,o=.8)
M['kar']=mat('kar',(.96,.97,.99),.8,o=.05);karis('ova23',(.70,.63,.40),(.50,.54,.26),.03);karis('hoy',(.68,.60,.39),(.52,.53,.28),.05);karis('mah',(.78,.66,.47),(.68,.56,.39),.10);karis('kazi',(.76,.64,.46),(.66,.54,.38),.12)
def isiyan(ad_,c,g):
    m=bpy.data.materials.new(ad_);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=g;M[ad_]=m
isiyan('alev1',(.90,.20,.03),.9);isiyan('alev2',(1.,.48,.06),1.);isiyan('alev3',(1.,.82,.30),1.1);isiyan('ekrn',(.95,.97,1.),.55)
gn=lambda a,b,c:noise.noise(Vector((a,b,c)))
ss=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x)))
HC=(20,370);HA,HB=285,250
ESKI=ad in('US','KR','EV','EU','EG','YF','YK')
def hz(x,y):
    e=math.hypot((x-HC[0])/HA,(y-HC[1])/HB);z=21*ss((1.03-e)/.26)+.5*gn(x*.02,y*.02,3)
    if e<1.05:z+=1.5*gn(x*.035,y*.035,5)*ss((1.05-e)/.2)*(.35 if ESKI else 1.)
    if not ESKI and e<.62:z-=2.2*ss((.62-e)/.05)*(gn(x*.012+3,y*.014,8)>.02)
    if y<108 and abs(x)<(150 if ESKI else 58) and y>-95:return -.12
    if not ESKI and y<122 and abs(x)<72 and y>-108:return -.1+2.3*ss(max((abs(x)-58)/5,(y-108)/5,(-95-y)/5))
    return z+(2.2 if not ESKI and e>1 else 0)
def arazi():
    X=sorted(set([-1500+i*50 for i in range(23)]+[-400+i*9 for i in range(100)]+[500+i*50 for i in range(22)]+[-58.,58.,-63.,63.,-150.,150.]));Y=sorted(set([-420+i*20 for i in range(15)]+[-128+i*7 for i in range(120)]+[720+i*50 for i in range(28)]+[-95.,-100.,108.,113.]))
    v=[(x,y,hz(x,y)) for y in Y for x in X];nx=len(X);A=([],[],[])
    for j in range(len(Y)-1):
        for i in range(nx-1):
            q=(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i);x=sum(v[k][0] for k in q)/4;y=sum(v[k][1] for k in q)/4
            A[2 if -95<y<108 and abs(x)<(150 if ESKI else 63) else 1 if math.hypot((x-HC[0])/HA,(y-HC[1])/HB)<1.03 else 0].append(q)
    [ob('ar',v,q,m,p,False) for q,m,p in zip(A,('ova23','hoy','mah' if ESKI else 'kazi'),(6,5,4))]
    ob('uf',[(-9000,2060,-6),(9000,2060,-6),(9000,6500,-6),(-9000,6500,-6)],[(0,1,2,3)],'ova23',8)
    v=[];f=[[],[]];N=120;K=16;cx,cy=-330,5200;R0,HH=2350,900   # Erciyes
    for k in range(K+1):
        u=k/K
        for i in range(N):a=2*pi*i/N;R_=R0*(1-u)**1.25*(1+.16*gn(cos(a)*2.2,sin(a)*2.2,u*2)+.10*gn(cos(a)*7,sin(a)*7,u*4))+30;v.append((cx+R_*cos(a),cy+R_*sin(a)*.6,-10+HH*u*(1+.05*gn(cos(a)*3,sin(a)*3,4))))
    for k in range(K):
        for i in range(N):f[1 if k/K>.55+.13*gn(cos(2*pi*i/N)*5,sin(2*pi*i/N)*5,2) else 0].append((k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i))
    ob('er',v,f[0],'dagm',9,False);ob('er2',v,f[1],'kar',9,False);v=[];f=[]
    for i in range(190):x=-6000+i*64;v+=[(x,3900,-20),(x,3900,30+150*max(0,gn(i*.09,3,1)+.45))]
    ob('dg',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(189)],'tepe',9)
def kavak(P,m='selvi'):   # ince uzun kavak
    t=T()
    for x,y,z,h in P:
        ph=x*3+y;t.torna([(.22,z-.3),(.18,z+h*.2)],x,y,6);t.torna([(.2,z+h*.12),(h*.085,z+h*.3),(h*.095,z+h*.5),(h*.07,z+h*.78),(.05,z+h)],x,y,9,lambda a,q:1+.16*sin(3*a+q*1.7+ph))
    t.ob(m,7,False)
def kup_(t,x,y,z,s=1.,k=16):t.torna([(.05*s,z),(.17*s,.10*s+z),(.27*s,.36*s+z),(.26*s,.58*s+z),(.15*s,.82*s+z),(.13*s,.87*s+z),(.18*s,.93*s+z)],x,y,k)
def sac_ac(x,y,z,g,b,n0):
    import bmesh
    for o in OB[n0:]:
        if o.data.materials[0]!=M['sac']:continue
        bm=bmesh.new();bm.from_mesh(o.data);c,s=cos(g),sin(g);bmesh.ops.delete(bm,geom=[v for v in bm.verts if -(v.co.x-x)*s+(v.co.y-y)*c<b*.020 and v.co.z-z<b*.950],context='VERTS');bm.to_mesh(o.data);bm.free()
KOL=(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.55,-.15),(.55,-.15)),((.35,.1),(.1,-.5)),((.1,.75),(.1,-.5)),((.35,.42),(.35,.42)))
REN=('keten','kirmizi','sari','lacivert','yesil2','mor2')
def yuzc(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.032)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98);t=L();kapsul(t,(0,-b*.052,b*.925),(0,-b*.063,b*.904),.007,.013,7);t.tasi(x,y,z,g).ob('ten',98,False)
def adam(x,y,z,g,i=0,k=0,yk=False,b=None,e=0,sakal=None):   # uzun giysili; çift: erkek (başlık, sakal), tek: kadın (örtü)
    b=b or (1.70 if i%2==0 else 1.60);n0=len(OB);insan(x,y,z,g,REN[i%6],90+i%6,KOL[k] if isinstance(k,int) else k,b,e,.07,.98)
    if e:return
    if yk:yuzc(x,y,z,g,b)
    sac_ac(x,y,z,g,b,n0);t=L()
    if i%2==0:
        t.torna([(b*.060,b*.945),(b*.066,b*.955),(b*.062,b*.985),(b*.035,b*1.02),(.004,b*1.03)],0,b*.004,14);t.tasi(x,y,z,g).ob(('kirmizi','keten','ahs','sari')[i//2%4],90+i%6,False);t=L()
        kapsul(t,(0,-b*.040,b*.895),(0,-b*.050,b*.835),b*.030,b*.018,10);t.tasi(x,y,z,g).ob('sac',90+i%6,False)
    else:t.torna([(b*.085,b*.74),(b*.080,b*.84),(b*.068,b*.93),(b*.050,b*.985),(.004,b*1.005)],0,b*.022,16,lambda a,q:1 if sin(a)>-.40 else .52);t.tasi(x,y,z,g).ob(('keten','sari','keten')[i//2%3],90+i%6,False)
def esek(x,y,z,g,i=0,yuk=True,ad_=0):   # g=0: +x'e bakar
    J=lambda a,b,c:(a,b,c);t=L();u=.10*(1 if ad_%2 else -1)
    tel(t,[J(-.52,0,.86),J(-.2,0,.82),J(.2,0,.80),J(.50,0,.88)],.235,.215,16);tel(t,[J(.46,0,.92),J(.66,0,1.10),J(.80,0,1.28)],.17,.105,14);tel(t,[J(.76,0,1.31),J(.92,0,1.20),J(1.10,0,1.04)],.115,.066,14)
    for s in(-1,1):
        kapsul(t,J(.76,s*.055,1.36),J(.70,s*.13,1.62),.042,.026,9)
        for a,d in((.44,u*s),(-.50,-u*s)):tel(t,[J(a,s*.115,.80),J(a+d*.5,s*.12,.42),J(a+d,s*.12,.05)],.092 if a>0 else .115,.042,10);kapsul(t,J(a+d,s*.12,.05),J(a+d+.03,s*.12,.0),.05,.055,9)
    n0=len(OB);t.tasi(x,y,z,g);yontu(t,('esek','esek2')[i%2],50+i%8,.024);t=L();kapsul(t,J(1.04,0,1.09),J(1.13,0,1.01),.074,.066,12);t.tasi(x,y,z,g).ob('agiz',50+i%8,False)
    t=L();tel(t,[J(.50,0,1.12),J(.62,0,1.25),J(.72,0,1.40)],.05,.045,8);tel(t,[J(-.72,0,.98),J(-.82,0,.75),J(-.82,0,.42)],.028,.045,8);[kapsul(t,J(.90,s*.092,1.25),J(.905,s*.102,1.25),.016,.013,8) for s in(-1,1)];t.tasi(x,y,z,g).ob('yele',50+i%8,False)
    if yuk:
        r=random.Random(i+3)
        for s,m in((-1,('kirmizi','keten','lacivert')[i%3]),(1,('sari','kirmizi','keten')[i%3])):t=L();[kapsul(t,J(-.38,s*(.36+.02*k),.66+.21*k),J(.32,s*(.36+.02*k),.66+.21*k),.135,.135,12) for k in range(2)];t.tasi(x,y,z,g).ob(m,60+i%8,False)
        t=L();kapsul(t,J(-.30,0,1.20),J(.24,0,1.20),.17,.17,12);t.tasi(x,y,z,g).ob('hasir',60+i%8,False);t=L()
        for a in(-.22,.16):P=[J(a,b_,c_) for b_,c_ in((-.44,.58),(-.53,.72),(-.53,.88),(-.44,1.02),(-.20,1.28),(0,1.385),(.20,1.28),(.44,1.02),(.53,.88),(.53,.72),(.44,.58))];tel(t,P,.016,.016,6)
        t.tasi(x,y,z,g).ob('ahs2',60+i%8,False)
    t=L();tel(t,[J(.98,0,1.12),J(.90,.09,1.30),J(.86,0,1.37),J(.90,-.09,1.30),J(.98,0,1.12)],.012,.012,6);t.tasi(x,y,z,g).ob('kirmizi',60+i%8,False)
# --- mahalle dokusu
def yerler():
    P=[];xs_=[];x=2.1
    for k in range(13):
        xs_.append(x+4.9);x+=9.9
        if k%2==1:x+=3.2
    ys_=[];y=-88
    while y<98:
        for k in range(2):ys_.append(y+4.9);y+=9.9
        y+=3.6
    for s in(-1,1):
        for x in xs_:
            for y in ys_:P.append((s*x,y))
    return P
def kev(x,y,i,z=0.,yakin=False):   # taş temelli, kerpiç, düz damlı ev
    r=random.Random(i*7+1);w,d=4.85-.25*r.random(),4.85-.25*r.random();kt=2 if r.random()<.78 else 1;g=(0,pi/2,pi,-pi/2)[i%4] if not yakin else (pi/2 if x<0 else -pi/2);p=100+3*(i%48);h=2.75*kt+.15;m=('kerpic','kerpic3','siva23','kerpic2')[r.randrange(4)]
    t=L();t.kutu(-w-.06,w+.06,-d-.06,d+.06,-.4,.75);t.tasi(x,y,z,g).ob('tasb',p);t=L();k=L();a=L();ic=r.random()<.55 and kt==2
    P=[(-.55,.55,.75,2.05)]+[(q-.28,q+.28,1.6,2.15) for q in(-3,2.6)]+([(q-.32,q+.32,3.9,4.7) for q in(-2.8,0,2.8)] if kt==2 else [])
    if ic:   # üst kat yarım: önde teras
        t.duvar(-w,w,.75,2.9,P[:3],-d,-d+.3).kutu(-w,w,-d+.32,d,.75,2.9);t.duvar(-w,w,2.88,h,[(q-.32,q+.32,3.7,4.5) for q in(-2.8,2.8)]+[(-.5,.5,2.9,4.7)],-.6,-.3).kutu(-w,w,-.28,d,2.88,h);k.kutu(-w+.3,w-.3,-.36,-.3,2.9,h-.3);U=((-w,w,-d,-d+.25,2.9),(-w,-w+.25,-d+.25,-.6,2.9),(w-.25,w,-d+.25,-.6,2.9),(-w,w,-.6,-.35,h),(-w,w,d-.25,d,h),(-w,-w+.25,-.35,d-.25,h),(w-.25,w,-.35,d-.25,h))
    else:t.duvar(-w,w,.75,h,P,-d,-d+.3).kutu(-w,w,-d+.32,d,.75,h);U=((-w,w,-d,-d+.25,h),(-w,w,d-.25,d,h),(-w,-w+.25,-d+.25,d-.25,h),(w-.25,w,-d+.25,d-.25,h))
    [t.kutu(*u[:4],u[4]-.01,u[4]+.4) for u in U];k.kutu(-w+.3,w-.3,-d+.24,-d+.3,.8,2.7 if ic else h-.2)
    [a.kutu(-w+.5+q*1.1,-w+.68+q*1.1,-d-.35,-d+.1,zz_-.35,zz_-.18) for q in range(int((2*w-.6)/1.1)) for zz_ in((2.75,h) if kt==2 and not ic else (2.9,))];a.kutu(-.75,.75,-d-.05,-d+.05,2.05,2.22);a.kutu(-w-.03,w+.03,-d-.03,d+.03,1.42,1.54)
    t.tasi(x,y,z,g).ob(m,p+1);k.tasi(x,y,z,g).ob('islik',p+1);a.tasi(x,y,z,g).ob('ahs',p+2)
    if r.random()<.5:t=L();[kup_(t,r.uniform(-3.8,3.8),r.uniform(1,3.8),h,r.uniform(.8,1.2),10) for _ in range(3)];t.tasi(x,y,z,g).ob('kup23',p+2,False)
    if r.random()<.35:o=ob('s',[(x-1.6,y+1,h+z+1.9),(x+1.6,y+1,h+z+1.9),(x+1.6,y+3,h+z+1.7),(x-1.6,y+3,h+z+1.7)],[(0,1,2,3)],REN[i%6],p+2);t=T();[t.kutu(x+a_-.05,x+a_+.05,y+b_-.05,y+b_+.05,h+z-.1,h+z+1.85) for a_ in(-1.5,1.5) for b_ in(1.05,2.95)];t.ob('ahs',p+2)
def temel(t,x,y,i,r,hh=.75):   # bugün: taş temel planı
    w,d=4.7,4.7;c=r.uniform(-1.6,1.6);e=r.uniform(-1.4,1.4)
    for a in((-w,-d,-1,-d),(1.,-d,w,-d),(-w,d,w,d),(-w,-d,-w,d),(w,-d,w,d),(c,-d,c,e-.6),(c,e+.5,c,d),(-w,e,c-1.1,e),(c,e+.8,w,e+.8)):
        (x0,y0,x1,y1)=a;Lg=math.hypot(x1-x0,y1-y0);n=max(1,int(Lg/.62))
        for k in range(n):
            if r.random()<.07:continue
            u=(k+.5)/n;X,Yy=x+x0+(x1-x0)*u,y+y0+(y1-y0)*u;h=hh*r.uniform(.45,1.25)*(1.5 if gn(X*.08,Yy*.08,2)>.1 else 1);l_=Lg/n/2+.02;q=(l_,.30) if y0==y1 else (.30,l_);tirtik(t,X-q[0],X+q[0],Yy-q[1],Yy+q[1],-.4,h,r,.06)
def sokak(eski,x0,x1,y0,y1,r,ek=0):
    t=T();y=y0
    while y<y1:
        g=r.uniform(.55,.95);x=x0
        while x<x1:
            w=r.uniform(.6,1.2)
            if r.random()>ek:tirtik(t,x+.02,min(x1,x+w)-.02,y+.02,y+g-.02,-.4,.02+.04*r.random(),r,.03)
            x+=w
        y+=g
    t.ob('tasb' if eski else 'tasb2',1)
def hoyuk_ustu(eski):
    r=random.Random(9)
    if eski:
        z=hz(20,300)+.2;t=T();q=T();k=T()   # saray: avlulu, payandalı büyük yapı
        for x0,x1,y0,y1,h in((-42,82,212,232,10.),(-42,-18,232,322,9),(58,82,232,322,9),(-42,82,322,340,11),(-6,46,252,262,7)):
            t.kutu(x0,x1,y0,y1,z-6,z+h);[t.kutu(*u,z+h-.01,z+h+1.) for u in((x0,x1,y0,y0+.8),(x0,x1,y1-.8,y1),(x0,x0+.8,y0+.8,y1-.8),(x1-.8,x1,y0+.8,y1-.8))]
            [q.kutu(x0+1+i*5.,x0+3.2+i*5.,y0-.7,y0+.1,z-6,z+h+.3) for i in range(int((x1-x0-2)/5))];[k.kutu(x0+3.7+i*5.,x0+4.7+i*5.,y0-.06,y0+.1,z+h*.55,z+h*.55+1.5) for i in range(int((x1-x0-4)/5))]
        for x in(8,32):t.kutu(x-5,x+5,208,216,z-6,z+14);[t.kutu(x-5+i*2.2,x-3.8+i*2.2,207.9,209,z+14,z+15) for i in range(5)]
        k.kutu(16,24,211.8,212.2,z-.5,z+5);t.ob('kerpic3',30 if 0 else 20);q.ob('kerpic',21);k.ob('islik',22);t=T();q=T()
        n=84   # kale duvarı
        for i in range(n):
            a,b=2*pi*i/n,2*pi*(i+1)/n;A=[(HC[0]+HA*.86*cos(c),HC[1]+HB*.86*sin(c)) for c in(a,b)];(xa,ya),(xb,yb)=A;cx,cy=(xa+xb)/2,(ya+yb)/2
            if cy>HC[1]+60:continue
            w=L();u=math.hypot(xb-xa,yb-ya)/2+.3;zc=hz(cx,cy);w.kutu(-u,u,-1.6,1.6,-6,6.5).kutu(-u,u,-1.8,-1.1,6.49,7.6);w.tasi(cx,cy,zc,math.atan2(yb-ya,xb-xa));w.ob('kerpic',23)
            if i%4==0:w=L().kutu(-3,3,-3.6,3,-6,9.5);w.tasi(xa,ya,hz(xa,ya),a+pi/2).ob('kerpic3',24)
        for i in range(150):
            a=r.random()*6.28;R_=r.random()**.5*.80;x,y=HC[0]+HA*R_*cos(a),HC[1]+HB*R_*sin(a)
            if -54<x<94 and 198<y<350 or y>470:continue
            kev(x,y,300+i,hz(x,y)-.1)
    else:
        t=T()
        for i in range(12):
            for j in range(9):
                x,y=-46+i*11.5,206+j*11.5
                if r.random()<.72:temel(t,x,y,i,r,1.4)
        for q in range(len(t.v)):X,Yy,Z=t.v[q];t.v[q]=(X,Yy,Z+hz(X,Yy)+.1)
        t.ob('tasb',20);t=T();[t.kutu(x-3,x+3,y-2,y+2,hz(x,y)-1,hz(x,y)+2.6) for x,y in((-64,196),(-54,192))];t.ob('beyaz',21)
def genis(eski):
    r=random.Random(23);arazi();hoyuk_ustu(eski);P=yerler();S_=T()
    if eski:
        for i,(x,y) in enumerate(P):
            if abs(x)<118 and not(abs(x)<8 and 48<y<58):kev(x,y,i,0,abs(x)<8)
        sokak(True,-2.1,2.1,-95,106,r);[sokak(True,-60,60,-88+19.8+k*23.4+.05,-88+23.4+k*23.4-.05,r) for k in range(7)]
        n=60
        for i in range(n):   # aşağı şehir suru
            x0=-124+i*248/n;z=0
            if abs(x0+2)<5:continue
            T().kutu(x0,x0+248/n+.05,-98.5,-95.5,-.5,5.2).kutu(x0,x0+248/n+.05,-98.6,-97.9,5.19,6.1).ob('kerpic2',12);(T().kutu(x0,x0+5,-100,-94,-.5,7.6).ob('kerpic3',13) if i%9==4 else 0)
        for i in range(70):s=r.random();adam(*((r.uniform(-1.7,1.7),r.uniform(-90,100)) if s<.6 else (r.uniform(-50,50),-88+21.6+23.4*r.randrange(6)+r.uniform(-1.2,1.2))),.06,r.random()*6.3,i,r.randrange(4))
        for i in range(9):esek(r.uniform(-1.,1.),-88+i*3.1,.05,pi/2+r.uniform(-.1,.1),i,True,i)
        for i in range(8):esek(1.5*(i%2)-.7,-104-i*3.6,.1,pi/2,i,True,i)
        kavak([(x,y,hz(x,y),r.uniform(7,13)) for x,y in((r.choice((-1,1))*r.uniform(156,330),r.uniform(-160,240)) for _ in range(150))]);agac([(x,y,hz(x,y),r.uniform(3,5)) for x,y in((r.uniform(-140,140),r.uniform(-190,-108)) for _ in range(34)) if abs(x)>7])
        for i in range(40):x,y=r.uniform(-320,320),r.uniform(-260,-120);(T().kutu(x-14,x+14,y-9,y+9,-.6,.35+hz(x,y)).ob(('yesil2','hasir','sari')[i%3],14) if abs(x)>22 and i%2 else 0)
    else:
        for i,(x,y) in enumerate(P):
            if abs(x)<54:temel(S_,x,y,i,r)
        S_.ob('tasb',30-10+5);sokak(False,-2.1,2.1,-94,106,r,.25);[sokak(False,-52,52,-88+19.8+k*23.4+.1,-88+23.4+k*23.4-.1,r,.35) for k in range(7)]
        for i in range(46):bb.turist(*((r.uniform(-1.7,1.7),r.uniform(-90,100)) if i%2 else (r.uniform(-50,50),-88+21.6+23.4*r.randrange(6)+r.uniform(-1,1))),.05,i,r.random()*6.3)
        for x,y in((-24,14),(26,38)):   # kazı gölgeliği
            t=T();[t.kutu(x+a-.06,x+a+.06,y+b-.06,y+b+.06,0,3.4) for a in(-4,4) for b in(-3,3)];t.ob('beyaz',26);v=[(x-4.6,y-3.6,3.4),(x+4.6,y-3.6,3.4),(x+4.6,y+3.6,3.4),(x-4.6,y+3.6,3.4),(x,y,4.6)];ob('gl',v,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],'keten',27)
        t=T();v=[]
        for i in range(60):x=74+3*sin(i*.2);y=-420+i*10;v+=[(x-2.6,y,hz(x,y)+.12),(x+2.6,y,hz(x,y)+.12)]
        ob('yo',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(59)],'kir',19)
        kavak([(x,y,hz(x,y),r.uniform(8,14)) for x,y in((r.choice((-1,1))*r.uniform(84,330),r.uniform(-200,150)) for _ in range(110))]);otlar([(x,y,hz(x,y)) for x,y in((r.uniform(-130,130),r.uniform(-170,125)) for _ in range(3600)) if abs(x)>60 or y<-98 or y>110],r,.7)
        for i in range(18):x,y=r.choice((-1,1))*r.uniform(120,340),r.uniform(-120,180);T().kutu(x-22,x+22,y-14,y+14,1.,2.3+hz(x,y)*0+.35).ob(('yesil2','sari','hasir')[i%3],14)
YS_=lambda u:((-170+150*u,-250+178*u,120-72*u),(-6+8*u,20+34*u,0),30+2*u)
G=dict(gunes=(-.62,-.50,.60),guc=4.1,gg=.86)
# --- tüccar evi (yakın): 10 x 11 m, ön yüzü -y
W,DD,H1,H2=5.2,5.6,2.75,2.7
def delikli(a0,a1,z0,z1,dl,d0,d1,m,p,eks='x'):T().duvar(a0,a1,z0,z1,dl,d0,d1,eks).ob(m,p)
def pislik(t,x,y,z,r,n=6):[kapsul(t,(x+r.uniform(-.3,.3),y+r.uniform(-.3,.3),z),(x+r.uniform(-.3,.3),y+r.uniform(-.3,.3),z+.1),.05,.05,6) for _ in range(n)]
def tabl(t,x,y,z,w,h,d,g=0,yat=False,k=10,mm=6):   # yastık biçimli kil tablet (dik durur; yat: yatık)
    n=len(t.v);p=lambda v,e:math.copysign(abs(v)**e,v)
    for j in range(mm+1):
        ph=-pi/2+pi*j/mm
        for i in range(k):
            th=2*pi*i/k;X=w/2*p(cos(ph),.35)*p(cos(th),.35);Yy=d/2*p(cos(ph),.35)*p(sin(th),.6);Z=h/2*p(sin(ph),.45)
            if yat:Yy,Z=Z,-Yy
            t.v.append((x+X*cos(g)-Yy*sin(g),y+X*sin(g)+Yy*cos(g),z+Z))
    t.f+=[(n+j*k+i,n+j*k+(i+1)%k,n+(j+1)*k+(i+1)%k,n+(j+1)*k+i) for j in range(mm) for i in range(k)]
def zemin_kat():
    r=random.Random(5);m='siva23';e=.55;z=H1
    t=T();dl=[(-2.6,-1.4,.0,2.05),(2.2,2.9,1.5,2.1)];t.duvar(-W,W,0,.7,[(-2.6,-1.4,0,.7)],-DD,-DD+e).kutu(-W,W,DD-e,DD,0,.7).kutu(-W,-W+e,-DD+e,DD-e,0,.7).kutu(W-e,W,-DD+e,DD-e,0,.7).ob('tasb',40)
    t=T();t.duvar(-W,W,.7,z,dl,-DD,-DD+e).kutu(-W,W,DD-e,DD,.7,z).kutu(-W,-W+e,-DD+e,DD-e,.7,z).kutu(W-e,W,-DD+e,DD-e,.7,z);t.ob('kerpic3',41);t=T()   # iç duvarlar
    t.duvar(-DD+e,DD-e,0,z,[(-2.7,-1.7,0,2.),(2.6,3.5,0,2.)],.55,.95,'y').duvar(.95,W-e,0,z,[(1.5,2.4,0,1.9)],-.15,.22).duvar(-W+e,.55,0,z,[(-3.2,-2.2,0,2.)],1.2,1.57);t.ob('kerpic',42)
    T().kutu(-W+e,W-e,-DD+e,DD-e,-.2,.03).ob('mah',43);t=T();[t.kutu(-W-.03,W+.03,-DD-.03,-DD+.05,q,q+.13) for q in(1.3,)];t.kutu(-2.85,-1.15,-DD-.05,-DD+.1,2.05,2.25);[t.kutu(-W+.3+i*1.03,-W+.5+i*1.03,-DD-.4,-DD+.1,z-.32,z-.12) for i in range(11)];t.ob('ahs',44)
def esya():   # zemin kat eşyası
    t=T();r=random.Random(6)   # mutfak (sol arka): kubbe fırın, ocak
    t.torna([(.80,0),(.82,.3),(.72,.75),(.45,1.05),(.18,1.18),(.16,1.2)],-3.6,3.9,22);t.ob('kil2',45,False);T().kutu(-3.95,-3.3,3.05,3.18,.05,.5).ob('islik',45);t=T();t.torna([(.42,.0),(.46,.22),(.34,.24),(.30,.06)],-1.7,3.2,16);t.ob('kil2',45);t=T();[t.torna([(.10,.06),(.13,.2),(.05,.4),(.01,.5)],-1.7+.1*cos(q*2),3.2+.1*sin(q*2),8) for q in range(3)];t.ob('kor',45)
    t=T();[kup_(t,x,y,.02,s) for x,y,s in((-.3,4.5,1.25),(.1,3.9,1.),(-.5,2.2,1.1),(-4.2,2.1,1.),(-3.6,2.2,.8))];t.ob('kup23',46,False)
    t=T();n=10   # merdiven (ön oda sağ duvar boyunca)
    for i in range(n):t.kutu(-.35,.5,-.9-i*.36-.36,-.9-i*.36,0 if i<1 else i*.26-.06,(i+1)*.265)
    t.ob('ahs',47);t=T();t.kutu(-4.5,-3.7,-4.2,-1.6,0,.45).ob('kerpic2',48);t=T();[kapsul(t,(-4.1,-3.9+i*.62,.62),(-4.1,-3.5+i*.62,.62),.17,.17,10) for i in range(4)];t.ob('kirmizi',48,False);ob('kl',[(-3.2,-3.9,.05),(-1.2,-3.9,.05),(-1.2,-1.0,.05),(-3.2,-1.0,.05)],[(0,1,2,3)],'kirmizi',49);ob('kl2',[(-2.9,-3.6,.06),(-1.5,-3.6,.06),(-1.5,-1.3,.06),(-2.9,-1.3,.06)],[(0,1,2,3)],'sari',49)
    # depo (sağ arka): kumaş topları
    t=T();[kapsul(t,(1.6+i*.55,4.6,.2+.34*k),(1.6+i*.55,3.6,.2+.34*k),.17,.17,10) for i in range(3) for k in range(2)];t.ob('lacivert',56,False);t=T();[kapsul(t,(3.5+i*.45,4.6,.2),(3.5+i*.45,3.6,.2),.17,.17,10) for i in range(3)];t.ob('sari',56,False);t=T();[t.kutu(1.4+i*.5,1.75+i*.5,1.2,1.5,.02+.14*k,.14+.14*k) for i in range(5) for k in range(3)];t.ob('celik',57)
    # arşiv odası (sağ ön): raflar, küpler
    t=T();q=T()
    for k in range(3):
        z=.45+.55*k;t.kutu(W-1.0,W-.57,-4.8,-.5,z,z+.06)
        for i in range(20):tabl(q,W-.80,-4.6+i*.205,z+.06+.13,.10,.24,.06,pi/2+.15*(i%3-1),False,8,5)
    [t.kutu(W-1.0,W-.57,y,y+.07,0,1.7) for y in(-4.86,-2.7,-.55)];t.ob('ahs',58);q.ob('kil3',59,False);t=T();u=T()
    for x,y,s in((1.55,-4.5,.95),(2.3,-4.6,.85),(1.5,-3.7,.85)):t.torna([(.10*s,.02),(.27*s,.15),(.36*s,.42*s),(.34*s,.62*s),(.28*s,.70*s),(.31*s,.76*s),(.25*s,.74*s),(.24*s,.6*s)],x,y,16);[tabl(u,x+.15*cos(a*1.3),y+.15*sin(a*1.3),.74*s,.13,.17,.05,a*1.7,False,8,5) for a in range(5)]
    t.ob('kup24',60,False);u.ob('kil3',61,False);t=T();t.kutu(2.6,3.4,-2.6,-1.7,.42,.5);[t.kutu(*q_,0,.42) for q_ in((2.62,2.7,-2.58,-2.5),(3.3,3.38,-2.58,-2.5),(2.62,2.7,-1.8,-1.72),(3.3,3.38,-1.8,-1.72))];t.ob('ahs2',62);t=T();tabl(t,3.0,-2.15,.54,.30,.38,.08,.3,True);t.ob('kil3',63,False)
def ust_kat(p=30,m='kerpic3'):
    e=.45;z0=H1+.02;z1=H1+H2;t=T();dl=[(-3.6,-2.9,z0+1.,z0+1.9),(-.35,.35,z0+1.,z0+1.9),(2.9,3.6,z0+1.,z0+1.9)];t.duvar(-W,W,z0,z1,dl,-DD,-DD+e).kutu(-W,W,DD-e,DD,z0,z1).kutu(-W,-W+e,-DD+e,DD-e,z0,z1).kutu(W-e,W,-DD+e,DD-e,z0,z1);t.ob(m,p)
    T().kutu(-W+e,W-e,-DD+e,DD-e,z0,z0+.14).ob('ahs',p);t=T();t.duvar(-DD+e,DD-e,z0+.14,z1,[(-1.3,-.4,z0,z0+2.),(2.2,3.1,z0,z0+2.)],-.2,.15,'y').duvar(.15,W-e,z0+.14,z1,[(1.2,2.1,z0,z0+2.)],.6,.95).duvar(-W+e,-.2,z0+.14,z1,[(-1.9,-1.,z0,z0+2.)],.9,1.25);t.ob('kerpic',p)
    t=T();[t.kutu(-W-.03,W+.03,-DD-.03,-DD+.05,q,q+.13) for q in(z0+.02,)];[t.kutu(-W+.3+i*1.03,-W+.5+i*1.03,-DD-.4,-DD+.1,z1-.32,z1-.12) for i in range(11)];t.ob('ahs',p)
    if p!=30:return
    zf=z0+.14   # yataklar, sandık, dokuma tezgâhı
    for x,y,c in((-3.8,3.6,'kirmizi'),(-3.8,-3.2,'lacivert'),(3.6,3.3,'sari')):t=T();t.kutu(x-.55,x+.55,y-1.,y+1.,zf+.18,zf+.34);[t.kutu(x+a-.05,x+a+.05,y+b-.05,y+b+.05,zf,zf+.4) for a in(-.5,.5) for b in(-.95,.95)];t.ob('ahs2',p);T().kutu(x-.5,x+.5,y-.95,y+.45,zf+.34,zf+.50).ob(c,p);t=T();kapsul(t,(x-.35,y+.72,zf+.46),(x+.35,y+.72,zf+.46),.14,.14,10);t.ob('keten',p,False)
    t=T();t.kutu(1.,2.1,-4.9,-4.2,zf,zf+.55).kutu(.95,2.15,-4.95,-4.15,zf+.55,zf+.64);t.kutu(2.6,2.7,-1.6,-1.5,zf,zf+1.7).kutu(4.2,4.3,-1.6,-1.5,zf,zf+1.7).kutu(2.5,4.4,-1.62,-1.48,zf+1.6,zf+1.72);t.ob('ahs2',p);T().kutu(2.75,4.15,-1.57,-1.53,zf+.5,zf+1.6).ob('keten',p);T().kutu(2.75,4.15,-1.58,-1.52,zf+.5,zf+.8).ob('kirmizi',p);t=T();[kup_(t,x,y,zf,.7) for x,y in((-1.,4.5),(-.7,3.9),(4.3,1.5))];t.ob('kup23',p,False);ob('kl',[(-2.8,-4.2,zf+.02),(-1.0,-4.2,zf+.02),(-1.,-1.6,zf+.02),(-2.8,-1.6,zf+.02)],[(0,1,2,3)],'yesil2',p)
def dam_(p=31):
    z=H1+H2+.01;t=T();t.kutu(-W-.05,W+.05,-DD-.05,DD+.05,z,z+.22);t.ob('dam',p);t=T();[t.kutu(*u,z+.2,z+.62) for u in((-W-.05,W+.05,-DD-.05,-DD+.22),(-W-.05,W+.05,DD-.22,DD+.05),(-W-.05,-W+.22,-DD+.22,DD-.22),(W-.22,W+.05,-DD+.22,DD-.22))];t.ob('kerpic3',p)
    t=T();[kup_(t,x,y,z+.2,s) for x,y,s in((3.8,3.8,1.2),(3.2,4.3,1.),(-3.9,4.2,1.1))];t.ob('kup23',p,False);ob('hs',[(-3.2,-3.4,z+.25),(-.6,-3.4,z+.25),(-.6,-.8,z+.25),(-3.2,-.8,z+.25)],[(0,1,2,3)],'hasir',p);t=T();[kapsul(t,(-2.8+q*.16,-3+w*.5,z+.3),(-2.72+q*.16,-2.9+w*.5,z+.3),.06,.05,6) for q in range(12) for w in range(4)];t.ob('kirmizi',p,False)
def komsu(hal='EV'):   # çevre evler ve sokak
    r=random.Random(31);i=500
    PP=[(x,y) for x in(-32.4,-21.9,-11.0,0.,11.0,21.9,32.4) for y in(-15.6,0,10.8,24.6,35.,49,59.5,74,84.5) if (x,y)!=(0.,0)]
    if hal!='YK':
        for x,y in PP:kev(x,y,i,0);i+=1
    else:
        t=T();u=T();w=T()
        for x,y in PP:
            i+=1;temel(t,x,y,i,r,1.7);T().kutu(x-5,x+5,y-5,y+5,-.2,.07).ob('kul',70)
            for q in range(26):a,b=x+r.uniform(-4.3,4.3),y+r.uniform(-4.3,4.3);s_=r.uniform(.15,.5);tirtik(u,a-s_,a+s_,b-s_*.7,b+s_*.7,0,s_+.1,r,.1)
            for q in range(4):a,b=x+r.uniform(-3,3),y+r.uniform(-3,3);g_=r.random()*3;kapsul(w,(a-1.6*cos(g_),b-1.6*sin(g_),.2),(a+1.6*cos(g_),b+1.6*sin(g_),r.uniform(.6,1.7)),.12,.10,7)
        t.ob('yanik2',71);u.ob('yanik',72);w.ob('islik',73)
    sokak(True,-40,40,-DD-4.6,-DD-.1,r)
    for x in(-32,-21.6,-11,0.2,11,21.6,32):T().kutu(x-5.2,x+5.2,-DD-14,-DD-4.7,-.5,.9).ob('kerpic2',80) if 0 else None
def sahne_ev(hal):
    kam((-6.4,-16.2,22.5),(.1,.1,1.4),41,20000);arazi();hoyuk_ustu(True);komsu(hal)
    r=random.Random(3)
    if hal in('EV','EU','EG','YF'):
        zemin_kat();esya()
        if hal!='EG':ust_kat(30)
        if hal in('EV','YF'):dam_(31)
        if hal=='EG':
            adam(-2.9,2.7,.04,2.3,1,2,True);adam(3.0,-3.1,.04,pi+.1,2,2,True);adam(-2.4,-2.2,.04,.6,4,3,True);adam(2.4,2.6,.04,-.9,3,1)
        if hal=='EV':[adam(x,y,.05,g,i,k) for i,(x,y,g,k) in enumerate(((-1.7,-7.2,.3,1),(1.4,-8.4,-1.2,0),(5.5,-7.4,1.5,2),(-6.6,-8.,1.2,0)))];esek(3.6,-8.3,.05,pi,2,True)
    if hal=='YF':
        D=[T(),T(),T()]
        for i in range(190):
            if i>=120:q_=((-11,0),(11,0),(0,10.8),(-11,10.8),(11,10.8),(21.9,10.8),(0,24.6))[i%7];x,y,z=q_[0]+r.uniform(-4,4),q_[1]+r.uniform(-4,4),r.choice((3.2,5.8));h=r.uniform(1.2,3.6)
            elif i%3==0:x,y,z=r.choice((-3.25,0,3.25,-2.))+r.uniform(-.4,.4),-DD-.15,H1+r.uniform(.5,1.6);h=r.uniform(.9,2.2)
            else:x,y=r.uniform(-W,W),r.uniform(-DD,DD);z=H1+H2+.1;h=r.uniform(1.2,4.2)*(1.2-abs(x)/9)
            w=h*r.uniform(.16,.25);ph=r.random()*6;ex=r.uniform(-.1,.4)*h
            for k,o in enumerate((1.,.66,.36)):
                t=T();hh=h*o;ww=w*o;t.torna([(ww*.55,0),(ww,hh*.18),(ww*.86,hh*.42),(ww*.45,hh*.72),(.02,hh)],0,0,9,lambda a,q:1+.14*sin(3*a+ph));n=len(D[k].v);D[k].v+=[(x+a+ex*(c/h)**1.6+.12*h*sin(c/h*5+ph)*c/h,y+b-.25*k*w-.02*k,z+c) for a,b,c in t.v];D[k].f+=[tuple(n+e for e in f) for f in t.f]
        [q.ob(m,32,False) for q,m in zip(D,('alev1','alev2','alev3'))];[isik((x,-8,7),500,.8,(1,.45,.12)) for x in(-3,3)]
        [adam(x,-8.4+.4*(i%2),.05,g,i,((.2,.75),(.2,.75)) if i%2 else 1) for i,(x,g) in enumerate(((-6.,-1.4),(-8.,-1.3),(6.4,1.4),(8.6,1.5)))]
    if hal=='YK':
        t=T();e=.55
        for (x0,y0,x1,y1) in((-W,-DD+.3,-2.6,-DD+.3),(-1.4,-DD+.3,W,-DD+.3),(-W,DD-.3,W,DD-.3),(-W+.3,-DD,-W+.3,DD),(W-.3,-DD,W-.3,DD),(.75,-DD,.75,-2.7),(.75,-1.7,.75,2.6),(-W,1.4,-3.2,1.4),(1.,.05,W,.05)):
            Lg=math.hypot(x1-x0,y1-y0);n=max(2,int(Lg/.42))
            for k in range(n):u=(k+.5)/n;X,Yy=x0+(x1-x0)*u,y0+(y1-y0)*u;h=max(.6,1.35+1.5*gn(X*.45,Yy*.45,4)+r.uniform(-.12,.12));q=(Lg/n/2+.01,.28) if y0==y1 else (.28,Lg/n/2+.01);tirtik(t,X-q[0],X+q[0],Yy-q[1],Yy+q[1],0,h,r,.05)
        t.ob('yanik2',41);T().kutu(-W+.3,W-.3,-DD+.3,DD-.3,-.2,.08).ob('kul',43);t=T();u=T();w=T()
        for i in range(230):x,y=r.uniform(-W+.6,W-.6),r.uniform(-DD+.6,DD-.6);s=r.uniform(.12,.45);tirtik(u if i%2 else w,x-s,x+s,y-s*.7,y+s*.7,0,s*1.1+.1,r,.09)
        for i in range(18):x,y=r.uniform(-4,4),r.uniform(-4.4,4.4);a=r.random()*3;kapsul(t,(x-1.6*cos(a),y-1.6*sin(a),r.uniform(.1,.4)),(x+1.6*cos(a),y+1.6*sin(a),r.uniform(.5,1.6)),.11,.09,7)
        t.ob('islik',44);u.ob('yanik2',45);w.ob('yanik',46);t=T();[tabl(t,r.uniform(1.4,4.4),r.uniform(-4.8,-.6),r.uniform(.42,.7),.26,.34,.09,r.random()*6,True) for _ in range(34)];t.ob('kil3',47,False)
        T().kutu(-W-.8,W+.8,-DD-1.3,-DD-.05,-.2,.055).ob('kul',48)
    bitir(dict(kapi=(-2,-DD,1.4),yatak=(-3.8,3.2,H1+.7),tez=(3.5,-1.6,H1+1.6),firin=(-3.6,3.9,1.1),arsiv=(3.2,-3.4,1.),raf=(W-.8,-2.8,1.5),depo=(2.3,4.1,.8),orta=(0,0,2),dam=(0,0,5.8),tabl=(3,-2.6,.6),tas=(-4,-DD,.4),kerp=(1.2,-DD,1.8),ust=(1.8,-DD,4.6),a1=(-3,-DD,4.),a2=(0,0,6.6),a3=(3,-DD,4.)),**(G if hal!='YF' else dict(gunes=(-.62,-.50,.60),guc=2.2,gok=(.70,.55,.50),gg=.6)))
# --- yakın tablet
def cizgili(cx,cy,cz,w,h,d,tilt,p,m='kil3',satir=9,zarf=False,sd=1,g=0.):
    """yastık tablet + çivi yazısı; tilt: geriye yatma, ön yüz -y"""
    p_=lambda v,e:math.copysign(abs(v)**e,v);F=lambda X,Z:d/2*max(0,1-abs(2*X/w)**3.4)**.45*max(0,1-abs(2*Z/h)**3.4)**.45;ct,st=cos(tilt),sin(tilt);cg,sg=cos(g),sin(g)
    def J(X,Yy,Z):
        X,Z=X*math.sqrt(max(.1,1-.20*(2*Z/h)**4)),Z*math.sqrt(max(.1,1-.20*(2*X/w)**4));Y2,Z2=Yy*ct+Z*st,-Yy*st+Z*ct;return (cx+X*cg-Y2*sg,cy+X*sg+Y2*cg,cz+Z2)
    t=T();NA,NB=72,40
    for sgn in(-1,1):
        n=len(t.v)
        for j in range(NB+1):
            for i in range(NA+1):
                a=-1+2*i/NA;b=-1+2*j/NB;X=w/2*math.sin(a*pi/2);Z=h/2*math.sin(b*pi/2);t.v.append(J(X,sgn*F(X*.9999,Z*.9999)*(1+.03*gn(X*9/w,Z*9/h,sd)),Z))
        t.f+=[((n+j*(NA+1)+i,n+j*(NA+1)+i+1,n+(j+1)*(NA+1)+i+1,n+(j+1)*(NA+1)+i) if sgn<0 else (n+j*(NA+1)+i,n+(j+1)*(NA+1)+i,n+(j+1)*(NA+1)+i+1,n+j*(NA+1)+i+1)) for j in range(NB) for i in range(NA)]
    t.ob(m,p,False);r=random.Random(sd);k=T();c=T();U=h*.86/satir;YF=lambda X,Z:-F(X,Z)-.0035*h
    def ucg(A):n=len(k.v);k.v+=[J(X,YF(X,Z),Z) for X,Z in A];k.f.append(tuple(range(n,n+len(A))))
    def civi(X,Z,s,yon):   # baş + kuyruk
        if yon==0:ucg([(X-.32*s,Z+.5*s),(X+.32*s,Z+.5*s),(X,Z+.08*s)]);ucg([(X-.07*s,Z+.22*s),(X+.07*s,Z+.22*s),(X,Z-.62*s)])
        elif yon==1:ucg([(X-.5*s,Z+.32*s),(X-.08*s,Z),(X-.5*s,Z-.32*s)]);ucg([(X-.22*s,Z+.07*s),(X+.66*s,Z),(X-.22*s,Z-.07*s)])
        else:ucg([(X-.30*s,Z),(X+.18*s,Z+.36*s),(X+.05*s,Z),(X+.18*s,Z-.36*s)])
    for q in range(satir):
        z=h*.43-U*(q+.5)
        if zarf and satir*.30<q<satir*.66:continue
        x=-w*.41
        while x<w*.40:
            s=U*.62;nn=r.choice((2,3,3,4))
            for e in range(nn):
                a,b=r.uniform(-.2,.2)*U,r.uniform(-.14,.14)*U;y=r.choice((0,0,1,1,2));X=x+e*U*.36
                if X<w*.42 and abs(z)<h*.45:civi(X+a*.3,z+b,s*r.uniform(.6,.95),y)
            x+=nn*U*.36+U*.42
        if q and not zarf:
            for e in range(24):X0,X1=-w*.44+w*.88*e/24,-w*.44+w*.88*(e+1)/24;Z=z+U*.5;n=len(c.v);c.v+=[J(X0,YF(X0,Z),Z-.004*h),J(X1,YF(X1,Z),Z-.004*h),J(X1,YF(X1,Z),Z+.004*h),J(X0,YF(X0,Z),Z+.004*h)];c.f.append((n,n+1,n+2,n+3))
    if zarf:   # silindir mühür baskısı: tören sahnesi bandı
        z0,z1=-h*.14,h*.115
        for zz_ in(z0,z1):
            for e in range(30):X0,X1=-w*.45+w*.9*e/30,-w*.45+w*.9*(e+1)/30;n=len(c.v);c.v+=[J(X0,YF(X0,zz_)-.004*h,zz_-.007*h),J(X1,YF(X1,zz_)-.004*h,zz_-.007*h),J(X1,YF(X1,zz_)-.004*h,zz_+.007*h),J(X0,YF(X0,zz_)-.004*h,zz_+.007*h)];c.f.append((n,n+1,n+2,n+3))
        b=T();hh=z1-z0
        for e in range(7):   # sade figürler
            X=-w*.39+w*.78*e/6;S_=hh*.86;q=lambda a,u:J(X+a*S_,YF(X+a*S_,z0+u*S_)+.004*h,z0+hh*.07+u*S_)
            if e==3:kapsul(b,q(0,.05),q(0,.62),.05*S_,.03*S_,8);kapsul(b,q(-.16,.70),q(.16,.70),.05*S_,.05*S_,8);continue
            kapsul(b,q(0,.02),q(0,.60),.12*S_,.08*S_,10);kapsul(b,q(0,.76),q(0,.84),.075*S_,.07*S_,10);kapsul(b,q(0,.60),q((.22 if e<3 else -.22),.70),.035*S_,.03*S_,7)
        b.ob(m,p,False)
    k.ob('cizi',p+1);(c.ob('kil2',p+1) if c.v else None);return J
if ad in('VS','GS','US'):
    p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);genis(ad=='US')
    bitir(dict(mer=(0,0,0),saray=(20,215,hz(20,212)+14),hoyuk=(-60,190,20),mah=(9,-8,5),kaz=(14,-10,1),erc=(-330,4200,700),sok=(0,-20,.2)),**G,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad=='KR':   # sokağa giren kervan
    kam((-.75,-19.8,3.05),(.35,-4,1.75),31,20000);arazi();hoyuk_ustu(True);r=random.Random(11)
    for i,(x,y) in enumerate(yerler()):
        if abs(x)<40 and y>-31:kev(x,y,i,0,abs(x)<8)
    sokak(True,-2.1,2.1,-24,106,r);T().kutu(-60,60,-60,-14,-.4,-.05).ob('mah',4)
    for i,(x,y) in enumerate(((.75,-13.4),(-.15,-10.2),(.8,-7.2),(-.2,-4.3),(.7,-1.3),(0,1.8),(.6,4.8))):esek(x,y,.05,-pi/2+.06*(i%3-1),i,True,i)
    adam(-1.05,-13.6,.05,.16,0,1,True);adam(1.65,-11.2,.05,-.25,2,0,True);adam(-1.35,-8.2,.05,.2,4,3,True);adam(1.6,-4.6,.05,-.1,6,0,True);adam(-1.7,-12.2,.05,1.2,1,4,True);adam(-1.75,-5.4,.05,1.4,3,2,True);adam(1.7,1,.05,-1.2,5,0);adam(-1.6,3,.05,.5,8,0)
    [adam(r.uniform(-1.5,1.5),y,.05,r.random()*6,i,0) for i,y in enumerate((9,13,18,26,35))]
    bitir(dict(bas=(.75,-14.5,1.3),yuk=(.75,-13.4,1.3),kumas=(.42,-13.4,.95),kalay=(-.15,-10.2,1.3),saray=(20,215,34),adam=(-.55,-14,1.5)),gunes=(-.30,-.72,.62),guc=4.2,gg=.95)
elif ad in('EV','EU','EG','YF','YK'):sahne_ev(ad)
elif ad=='AR':   # arşiv odası, ön duvarı açık
    kam((-.7,-6.9,2.7),(.02,1.0,1.22),41,900);r=random.Random(4);T().kutu(-2.6,2.6,-2.4,2.6,-.3,0).ob('mah',43);t=T();t.kutu(-2.6,2.6,2.4,2.9,0,.7).kutu(-2.9,-2.4,-2.4,2.4,0,.7).kutu(2.4,2.9,-2.4,2.4,0,.7).ob('tasb',40);t=T();t.kutu(-2.6,2.6,2.42,2.9,.7,3.1).kutu(-2.9,-2.42,-2.4,2.42,.7,3.1).kutu(2.42,2.9,-2.4,2.42,.7,3.1).ob('kerpic3',41)
    t=T();[t.kutu(-2.9,2.9,y,y+.22,3.1,3.32) for y in(-2.3,-1.4,-.5,.4,1.3,2.2)];t.ob('ahs2',44);T().kutu(-2.9,2.9,-1.9,2.9,3.33,3.62).ob('dam',42)
    t=T();q=[T(),T(),T()]   # raflar
    for k in range(4):
        z=.55+.60*k;t.kutu(-1.9,1.9,1.92,2.4,z,z+.07);x=-1.78
        while x<1.75:
            if (k,int((x+1.8)//.9)) in((0,1),(2,3),(3,0)):   # sepet veya kutu
                q[2].kutu(x,x+.62,1.98,2.34,z+.07,z+.36);[tabl(q[1],x+.1+.105*e,2.15,z+.40,.09,.22,.07,.1*(e%3-1),False,9,6) for e in range(5)];x+=.74;continue
            w=r.uniform(.12,.17);tabl(q[r.randrange(2)],x+w/2,2.12,z+.07+.14,w,r.uniform(.22,.28),.07,r.uniform(-.12,.12),False,12,8);x+=w+.02
    [t.kutu(x,x+.09,1.90,2.42,0,2.75) for x in(-1.98,-.05,1.90)];t.ob('ahs',58);q[0].ob('kil3',59,False);q[1].ob('kil',57,False);q[2].ob('hasir',56);t=T();u=T()
    for x,y,s in((-1.75,.9,1.25),(-1.95,-.1,1.05),(-1.2,.35,1.)):
        t.torna([(.10*s,0),(.25*s,.10*s),(.36*s,.38*s),(.35*s,.58*s),(.27*s,.70*s),(.31*s,.77*s),(.25*s,.75*s),(.24*s,.5*s)],x,y,26);[tabl(u,x+.13*s*cos(a*1.26),y+.13*s*sin(a*1.26),.78*s,.15,.20,.06,a*1.5,False,10,6) for a in range(5)]
    t.ob('kup24',60,False);u.ob('kil3',61,False)
    t=T();t.kutu(.35,1.75,-.55,.35,.62,.70);[t.kutu(x,x+.08,y,y+.08,0,.62) for x in(.4,1.62) for y in(-.5,.22)];t.ob('ahs2',62);cizgili(.80,-.22,.735,.34,.44,.10,-1.25,64,'kil3',7,False,3);cizgili(1.36,-.20,.735,.30,.36,.12,-1.25,66,'kil',7,True,4);t=T();t.torna([(.05,.70),(.12,.73),(.13,.77),(.10,.76),(.02,.74)],1.05,.18,14);t.ob('kup23',68);t=T();t.torna([(.025,.77),(.03,.82),(.004,.90)],1.10,.16,8);t.ob('alev3',69);isik((1.1,.1,1.0),14,.08)
    adam(1.05,.95,.02,.0,2,((.62,-.30),(.62,-.30)),True,1.70);adam(-.62,-.35,.02,.75,1,((.55,.05),(.5,.0)),True,1.60);t=T();tabl(t,-.36,-.72,1.21,.17,.22,.06,.75,False,12,8);t.ob('kil3',70,False);kapsul(t:=T(),(.92,.42,.93),(.86,.12,.80),.012,.008,7);t.ob('ahs',71)
    ob('kl',[(-1.3,-1.9,.01),(1.6,-1.9,.01),(1.6,-.75,.01),(-1.3,-.75,.01)],[(0,1,2,3)],'kirmizi',49);ob('kl2',[(-1.1,-1.75,.02),(1.4,-1.75,.02),(1.4,-.9,.02),(-1.1,-.9,.02)],[(0,1,2,3)],'keten',49)
    bitir(dict(raf=(.6,2.1,1.9),kup=(-1.75,.8,.9),zarf=(1.36,-.3,.78),yazici=(1.05,.9,1.5),kadin=(-.62,-.35,1.4),tab=(.8,-.3,.78)),gunes=(-.30,-.80,.50),guc=3.0,gg=1.15)
elif ad=='ZF':   # zarf ve mektup yakın
    kam((0,-3.0,1.35),(0,0,.52),44,100);T().kutu(-3,3,-1.6,2.2,-.2,0).ob('ahs',40);[T().kutu(-3,3,-1.6+i*.55,-1.592+i*.55,-.01,.002).ob('ahs2',41) for i in range(7)];ob('ar',[(-6,2.2,-.2),(6,2.2,-.2),(6,2.2,6),(-6,2.2,6)],[(0,1,2,3)],'kerpic3',42)
    cizgili(-.44,.12,.60,.74,.94,.26,.18,50,'kil',10,True,7,.10);cizgili(.46,-.22,.47,.60,.74,.17,.24,54,'kil3',11,False,9,-.14)
    t=T();r=random.Random(3)   # kırılan zarf parçaları
    for i in range(9):x,y=r.uniform(-.15,1.05),r.uniform(-.95,-.52);s=r.uniform(.05,.12);tirtik(t,x-s,x+s,y-s*.7,y+s*.7,0,.05,r,.025)
    t.ob('kil',58);t=T();t.torna([(.07,0),(.075,.02),(.075,.24),(.07,.26)],-.98,-.62,20,lambda a,q:1-.12*(sin(5*a+q*40)>.2)*(.03<q<.23));t.ob('lacivert',60);t=T();kapsul(t,(.95,-.05,.03),(1.12,-.75,.03),.022,.012,8);t.ob('hasir',61)
    bitir(dict(zarf=(-.44,-.02,.85),muhur=(-.44,-.05,.58),mek=(.46,-.34,.62),sil=(-.98,-.62,.2),kir=(.5,-.75,.05)),gunes=(-.62,-.55,.55),guc=3.4,gg=.75)
elif ad=='SC':   # toprak kesiti: üstte bugün, altta yanmış ev
    kam((-1.0,-9.6,.9),(.1,0,-.75),32,20000);r=random.Random(8);NX=90
    def bant(z0f,z1f,m,p):
        t=T()
        for i in range(NX):x0,x1=-7+14*i/NX,-7+14*(i+1)/NX;n=len(t.v);t.v+=[(x0,0,z0f(x0)),(x1,0,z0f(x1)),(x1,0,z1f(x1)),(x0,0,z1f(x0))];t.f.append((n,n+1,n+2,n+3))
        t.ob(m,p)
    f0=lambda x:.06*gn(x*.6,0,1);f1=lambda x:-.42+.10*gn(x*.5,3,1);f2=lambda x:-1.45+.22*gn(x*.4,5,1);f3=lambda x:-2.15+.20*gn(x*.5,7,1);f4=lambda x:-2.62+.10*gn(x*.6,9,1);f5=lambda x:-3.05
    bant(f1,f0,'toprak1',40);bant(f2,f1,'toprak2',41);bant(f3,f2,'toprak3',42);bant(f4,f3,'yanik2',43);bant(f5,f4,'islik',44);bant(lambda x:-3.25,f5,'kerpic3',45);bant(lambda x:-9.,lambda x:-3.25,'toprak3',46)
    v=[];[v.extend([(x,0,f0(x)),(x,60,.4)]) for x in(-7+14*i/NX for i in range(NX+1))];ob('ust',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(NX)],'ova23',6,False);arazi() if 0 else ob('uz',[(-900,60,.4),(900,60,.4),(900,2500,-4),(-900,2500,-4)],[(0,1,2,3)],'ova23',6)
    v=[];f=[];N=90   # höyük silueti ve Erciyes
    for i in range(N):x=-420+i*840/(N-1);h=26*ss((1-abs(x-40)/330)/.35);v+=[(x,420,-5),(x,420,.5+h),(x,640,.5+h)]
    ob('hy',v,[(3*i+a,3*i+3+a,3*i+4+a,3*i+1+a) for i in range(N-1) for a in(0,1)],'hoy',5,False);v=[];f=[[],[]]
    for i in range(80):x=-1500+i*36;h=480*max(0,1-abs(x+150)/1150)**1.35*(1+.12*gn(i*.3,1,1));[v.append((x,3000,-20+(h+20)*k/6)) for k in range(7)]
    [f[1 if v[i*7+k][2]>235+60*gn(i*.4,k,3) else 0].append((i*7+k,i*7+7+k,i*7+8+k,i*7+1+k)) for i in range(79) for k in range(6)];ob('e1',v,f[0],'dagm',9);ob('e2',v,f[1],'kar',9)
    t=T()   # duvar kesitleri: taş temel + kerpiç
    for x in(-3.0,2.75):
        for k in range(3):[tirtik(t,x-.42+.42*e,x-.02+.42*e,-.10,.2,-3.05+.24*k,-2.83+.24*k,r,.025) for e in range(2)]
    t.ob('tasb',47);t=T();[tirtik(t,x-.38+.38*e+(.0 if k%2 else .06),x-.02+.38*e,-.07,.2,-2.33+.2*k,-2.15+.2*k,r,.02) for x,n in((-3.,4),(2.75,3)) for k in range(n) for e in range(2)];t.ob('yanik2',48)
    t=T();s=1.15;t.torna([(.12*s,-3.04),(.30*s,-2.93),(.43*s,-2.58),(.41*s,-2.36),(.31*s,-2.22),(.35*s,-2.14),(.28*s,-2.16)],-.95,.02,30);t.ob('kup24',49,False);t=T();[tabl(t,-.95+(-.24+.12*a)*s,-.10-.05*(a%2),-2.10+.04*(a%2),.17,.24,.07,.2*(a%3-1),False,12,8) for a in range(5)];t.ob('kil3',50,False)
    [cizgili(x,-.06,z,w,h,.10,.05,52+4*i,'kil3',6,i==1,11+i,0) for i,(x,z,w,h) in enumerate(((.55,-2.74,.42,.52),(1.32,-2.62,.46,.56),(-2.05,-2.76,.38,.46)))]
    t=T();[tabl(t,r.uniform(-2.4,2.2),-.03,r.uniform(-2.98,-2.7),.17,.22,.07,r.uniform(-.5,.5),False,10,6) for _ in range(12)];t.ob('kil',70,False);t=T();[kapsul(t,(x,-.02,z),(x+a,-.02,z+b),.06,.05,7) for x,z,a,b in((.0,-2.5,.9,.28),(-1.9,-2.42,.6,.22),(1.7,-2.35,.7,.1))];t.ob('islik',71);t=T();[kapsul(t,(x,-.01,z),(x+.03,-.03,z),s_,s_*.8,7) for x,z,s_ in((r.uniform(-4,4),r.uniform(-2.,-.5),r.uniform(.04,.13)) for _ in range(46))];t.ob('tasb2',72,False)
    for i,(x,y,g) in enumerate(((-1.7,1.3,.5),(1.6,1.6,-.4),(2.5,2.8,.6))):bb.turist(x,y,.06,i+1,g)
    kavak([(-26,90,0,13),(-31,96,0,14),(22,110,0,13),(30,104,0,15),(38,112,0,12),(-12,150,0,12)]);otlar([(r.uniform(-5,5),r.uniform(.05,9),.03) for _ in range(420)],r,.35)
    bitir(dict(bugun=(1.6,1.5,1.4),yan=(1.9,0,-2.42),tab=(1.32,-.1,-2.6),kup=(-.95,-.4,-2.5),h0=(3.6,0,.0),h1=(3.6,0,-3.0)),gunes=(-.35,-.75,.62),guc=3.8,gg=.95)
elif ad=='TL':   # dört bin yıllık mektup ile telefon yan yana
    kam((0,-3.0,1.25),(0,0,.60),44,100);T().kutu(-3,3,-1.5,1.6,-.2,0).ob('duvarm',40);ob('ar',[(-6,1.6,-.2),(6,1.6,-.2),(6,1.6,6),(-6,1.6,6)],[(0,1,2,3)],'mavi',42)
    cizgili(-.46,.02,.56,.66,.84,.20,.20,50,'kil3',11,False,9,.12);t=T();t.kutu(-.70,-.22,.0,.30,0,.10);t.ob('ahs2',56)
    q=L();q.kutu(-.235,.235,-.025,.025,0,.98);e=L();e.kutu(-.212,.212,-.031,-.026,.03,.95);b1=L();b2=L();a=[];z=.80
    for i,(w,s,h) in enumerate(((.25,-1,.07),(.20,1,.07),(.29,-1,.11),(.17,1,.07),(.24,1,.10),(.22,-1,.07))):x0=-.19 if s<0 else .19-w;(b1 if s<0 else b2).kutu(x0,x0+w,-.037,-.032,z-h,z);z-=h+.03
    b=L();b.kutu(-.05,.05,-.036,-.030,.90,.915)
    def egik(o,m,p):
        c_,s_=cos(-.20),sin(-.20);o.v=[(X,Yy*c_-Z*s_,Yy*s_+Z*c_) for X,Yy,Z in o.v];o.tasi(.46,-.12,.075,-.12).ob(m,p)
    egik(q,'lacivk',60);egik(e,'ekrn',61);egik(b1,'grimesaj',62);egik(b2,'yesilmesaj',63);egik(b,'lacivk',64);t=T();t.kutu(.22,.70,-.14,.16,0,.075);t.ob('ahs2',57)
    bitir(dict(tab=(-.46,-.1,.7),tel=(.46,-.1,.7)),gunes=(-.62,-.55,.60),guc=3.2,gg=.8)
