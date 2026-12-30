"""Bölüm 24 · Alacahöyük. VS bugün uçuş, GS bugün, US MÖ 1300 civarı, GH MÖ 2400 civarı (üçü aynı bitiş kamerası); SB sfenksli kapı bugün, SH Hitit dönemi (aynı kamera); OR kral, kraliçe, boğa kabartması;
MZ açık mezar, MK kalaslar, MC kil, ML sığır başları, KA 1935 kazısı (dördü aynı kamera); KZ topraktaki kurs, MU müze vitrini. +y kuzey (höyük). Kapı genişliği, kent dokusu, giysiler, eşya dizilişi temsilî."""
from klasik import *
from kabartma import *
for a,c in dict(and1=(.66,.61,.55),and2=(.56,.51,.46),and3=(.74,.69,.62),kerpic=(.82,.65,.45),kerpic2=(.73,.56,.38),siva24=(.90,.82,.66),ahs=(.50,.31,.17),ahs2=(.35,.21,.12),dam=(.74,.61,.42),islik=(.12,.10,.09),keten=(.93,.89,.78),kirm=(.68,.20,.13),lacivert=(.14,.25,.46),sarr=(.88,.64,.22),yesil2=(.30,.44,.28),mor2=(.42,.22,.36),kil=(.72,.53,.36),kil2=(.62,.44,.29),tunc=(.66,.42,.17),tunc2=(.50,.31,.13),altn=(.96,.72,.20),gumus=(.80,.82,.84),top1=(.55,.41,.27),top2=(.66,.51,.35),boynuz=(.86,.80,.66),post=(.48,.29,.17),post2=(.66,.46,.28),burun=(.24,.16,.13),tas_=(.70,.66,.60),tas2_=(.60,.55,.49),duvm=(.30,.36,.44),kaide=(.90,.88,.84),haki=(.74,.66,.46),hasir=(.86,.72,.40),cam_=(.80,.90,.93)).items():M[a]=mat(a,c,.9,o=.8)
karis('ova24',(.80,.70,.40),(.60,.62,.30),.03);karis('hoy',(.70,.64,.40),(.52,.55,.28),.05);karis('mey',(.78,.68,.50),(.68,.58,.42),.10);karis('topr',(.60,.45,.30),(.50,.37,.24),.35);karis('kilk',(.76,.58,.40),(.66,.49,.33),.5)
gn=lambda a,b,c:noise.noise(Vector((a,b,c)));ss=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x)))
D={'US':'hitit','SH':'hitit','GH':'hatti'}.get(ad,'bugun');HC=(6,142);HA,HB=158,140;MX,MY=15,58
def hz(x,y):
    e=math.hypot((x-HC[0])/HA,(y-HC[1])/HB);h=(8.5 if D=='hatti' else 13);z=h*ss((1.02-e)/.24)+1.1*gn(x*.03,y*.03,5)*ss((1.02-e)/.3)*(1 if D=='bugun' else .4)
    if D!='hatti':
        k=ss((11.5-abs(x))/3)*ss((62-y)/22);z=z*(1-k)+k*max(0,min(6.5,(y-9)*.13))
        if D=='bugun':q=ss((25-math.hypot((x-MX),(y-MY)*1.1))/6);z=z*(1-q)+6.0*q
    else:q=ss((24-math.hypot(x-2,(y-26)*1.0))/8);z=z*(1-q)+2.2*q
    return z+.15*gn(x*.1,y*.1,3)*(1 if y<0 or D=='bugun' else .3)
def arazi():
    X=sorted(set([-1400+i*50 for i in range(24)]+[-230+i*4 for i in range(120)]+[260+i*50 for i in range(24)]+[-14+i*1. for i in range(29)]));Y=sorted(set([-500+i*25 for i in range(16)]+[-104+i*4 for i in range(76)]+[205+i*40 for i in range(46)]))
    v=[(x,y,hz(x,y)) for y in Y for x in X];nx=len(X);A=([],[],[])
    for j in range(len(Y)-1):
        for i in range(nx-1):
            q=(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i);x=sum(v[k][0] for k in q)/4;y=sum(v[k][1] for k in q)/4
            A[2 if (abs(x+4*gn(y*.05,1,1))<7+2.5*gn(y*.11,3,1)+3*(y>-14) and -400<y<60) or math.hypot(x-MX,y-MY)<22 or (D!='bugun' and math.hypot((x-HC[0])/HA,(y-HC[1])/HB)<.9) or (D=='hatti' and math.hypot(x-2,y-26)<22) else 1 if math.hypot((x-HC[0])/HA,(y-HC[1])/HB)<1.03 else 0].append(q)
    [ob('ar',v,q,m,p,False) for q,m,p in zip(A,('ova24','hoy','mey'),(4,4,4))];daglar(-8)
def hev(x,y,i,z=None,s=1.,g=None):   # taş temelli, kerpiç, düz damlı ev
    r=random.Random(i*5+2);w,d,h=r.uniform(3.2,5.)*s,r.uniform(3.,4.4)*s,(r.choice((3.,3.2,5.4)) if D=='hitit' else r.choice((2.7,3.)))*s;g=r.choice((0,0,pi/2,-pi/2)) if g is None else g;z=hz(x,y) if z is None else z;p=100+3*(i%45)
    L().kutu(-w-.1,w+.1,-d-.1,d+.1,-3,.7).tasi(x,y,z,g).ob('tas_',p);t=L();k=L();a=L();P=[(-.55,.55,.7,2.3)]+([(q-.35,q+.35,h-1.5,h-.8) for q in(-w*.6,w*.6)] if h>5 or i%2 else [])
    t.duvar(-w,w,.7,h,P,-d,-d+.25).kutu(-w,w,-d+.3,d,.7,h);[t.kutu(*u,h-.01,h+.4) for u in((-w,w,-d,-d+.3),(-w,w,d-.3,d),(-w,-w+.3,-d+.3,d-.3),(w-.3,w,-d+.3,d-.3))];k.kutu(-w+.1,w-.1,-d+.2,-d+.29,.75,h-.1);[a.kutu(-w+.4+q*1.05,-w+.58+q*1.05,-d-.35,-d+.1,h-.32,h-.14) for q in range(int((2*w-.5)/1.05)+1)];a.kutu(-.75,.75,-d-.05,-d+.05,2.3,2.48)
    t.tasi(x,y,z,g).ob(('siva24','kerpic','kerpic2')[i%3],p+1);k.tasi(x,y,z,g).ob('islik',p+1);a.tasi(x,y,z,g).ob('ahs',p+2)
def mazg(t,x0,x1,y0,y1,z):
    n=max(1,round((x1-x0)/1.7));w=(x1-x0)/n
    for i in range(n):
        for yy in(y0,y1-.6):t.kutu(x0+i*w,x0+i*w+w*.58,yy,yy+.6,z,z+.75);t.profil([(yy,z+.74),(yy+.6,z+.74),(yy+.6,z+1.0),(yy+.3,z+1.25),(yy,z+1.0)],x0+i*w,x0+i*w+w*.58)
    n=max(1,round((y1-y0)/1.7));w=(y1-y0)/n
    for i in range(1,n):
        for xx in(x0,x1-.6):t.kutu(xx,xx+.6,y0+i*w,y0+i*w+w*.58,z,z+1.0)
# --- kabartmalar
AND=dict(enumerate(('and2','and3','and3','and3','and3','and3','islik')))
def boga(k,x,z,s,y=1,m=1):
    q=lambda a,b:(x+y*a*s,z+b*s);H=.05
    k.pol([q(*p) for p in((-.62,.10),(-.60,.30),(-.40,.36),(-.05,.33),(.25,.40),(.48,.36),(.58,.14),(.54,-.12),(.32,-.22),(-.10,-.16),(-.40,-.17),(-.60,-.08))],H,m,.10*s);k.pol([q(*p) for p in((.40,.36),(.52,.46),(.66,.46),(.77,.37),(.87,.22),(.90,.10),(.82,.04),(.73,.08),(.66,.04),(.60,-.12),(.42,-.10))],H*1.05,m,.07*s)
    for a,b,e in((-.52,-.12,-.02),(-.36,-.16,.10),(.30,-.20,-.04),(.46,-.14,.10)):k.pol([q(a-.10,b+.12),q(a+.10,b+.12),q(a+.06,b-.10),q(a+e*.5+.045,b-.22),q(a+e*.5+.05,-.50),q(a+e*.5+.09,-.56),q(a+e*.5-.05,-.56),q(a+e*.5-.03,-.22)],H*.8,m,.05*s)
    k.yol([q(.64,.44),q(.74,.50),q(.86,.60),q(.88,.74)],.045*s,.014*s,H*.9,m);k.pol([q(*p) for p in((.54,.42),(.42,.50),(.40,.42),(.50,.36))],H,m,.03*s);k.yol([q(-.60,.28),q(-.70,.18),q(-.70,-.20),q(-.67,-.34)],.025*s,.035*s,H*.7,m)
    k.elips(*q(.70,.32),.035*s,.028*s,H*.3,m,H*.95);k.oyuk([q(.64,.33),q(.70,.36),q(.77,.32)],.010*s,.010);k.oyuk([q(.86,.11),q(.78,.14)],.010*s,.012);k.elips(*q(.85,.17),.015*s,.015*s,-.01,m,H);[k.oyuk([q(.28+.07*i,.34-.02*i),q(.24+.07*i,.14),q(.30+.06*i,-.06)],.008*s,.008) for i in range(3)];k.oyuk([q(-.34,.30),q(-.26,.14),q(-.34,-.04)],.010*s,.010)
def tapan(k,x,z,s,y,tip):   # yandan ayakta kral (0) / kraliçe (1); y: baktığı yön
    q=lambda a,b:(x+y*a*s,z+b*s);H=.045
    if tip==0:k.pol([q(*p) for p in((-.17,-.40),(-.16,.05),(-.15,.24),(-.06,.33),(.07,.32),(.13,.20),(.10,-.02),(.13,-.40))],H,1,.05*s);k.oyuk([q(-.10,.28),q(.02,.10),q(.10,-.36)],.012*s,.014);[k.oyuk([q(-.17,-.36+.04*i),q(.13,-.36+.04*i)],.007*s,.008) for i in(0,1)]
    else:k.pol([q(*p) for p in((-.26,-.40),(-.18,-.05),(-.15,.24),(-.06,.33),(.07,.32),(.12,.20),(.10,-.02),(.14,-.40))],H,1,.05*s);[k.oyuk([q(-.12+.045*i,.0),q(-.23+.07*i,-.38)],.009*s,.012) for i in range(6)];k.oyuk([q(-.16,.02),q(.10,.02)],.012*s,.012)
    [k.pol([q(a-.05,-.40),q(a+.05,-.40),q(a+.07,-.455),q(a+.16,-.47),q(a+.20,-.44),q(a+.21,-.50),q(a-.05,-.50)],H*.8,1,.025*s) for a in((-.09,.06) if tip==0 else (-.10,.05))]
    k.kap(q(.0,.31),q(.02,.42),.050*s,.048*s,H*.9,1);bas(k,*q(.03,.50),.23*s,y,1,H*.95)
    if tip==0:k.pol([q(*p) for p in((-.10,.52),(-.08,.60),(.0,.635),(.09,.61),(.115,.545),(.02,.545))],H*1.25,1,.03*s);k.elips(*q(-.045,.49),.030*s,.035*s,H*.5,1,H*.95)
    else:k.pol([q(*p) for p in((-.13,.30),(-.14,.50),(-.09,.60),(.0,.63),(.08,.60),(.02,.54),(-.04,.44),(-.05,.30))],H*1.2,1,.03*s)
    k.yol([q(.02,.26),q(.16,.18),q(.27,.33)],.042*s,.028*s,H,1,.012);k.elips(*q(.285,.36),.028*s,.036*s,H,1,.012)
    if tip==0:k.yol([q(.06,.22),q(.10,.06),q(.20,-.02)],.040*s,.028*s,H,1,.014);k.yol([q(.18,.02),q(.20,-.08),q(.24,-.28),q(.33,-.36),q(.40,-.30),q(.37,-.22)],.017*s,.014*s,H*.8,1,.008)
def pano(px=130,W_=3.6):
    k=K(W_,1.25,px);k.pol([(0,0),(W_,0),(W_,.06),(0,.06)],.05,1,.01);k.pol([(0,1.20),(W_,1.20),(W_,1.25),(0,1.25)],.04,1,.01)
    k.pol([(.10,.06),(.10,.34),(1.36,.34),(1.36,.06)],.045,1,.015);k.oyuk([(.14,.25),(1.32,.25)],.006,.012);boga(k,.70,.69,.62);k.pol([(1.60,.06),(1.66,.12),(1.68,.50),(1.56,.58),(1.56,.66),(1.96,.66),(1.96,.58),(1.84,.50),(1.86,.12),(1.92,.06)],.045,1,.02);[k.oyuk([(1.69+.04*i,.14),(1.69+.04*i,.50)],.005,.010) for i in range(5)]
    tapan(k,2.42,.58,1.02,-1,0);tapan(k,3.12,.57,1.0,-1,1);k.oyuk([(1.44,.06),(1.45,.5),(1.43,1.2)],.006,.020);return k
def alay(px=60,W_=3.6,n=4,toh=1):
    k=K(W_,1.25,px);k.pol([(0,0),(W_,0),(W_,.06),(0,.06)],.05,1,.01)
    for i in range(n):x=.5+i*(W_-.8)/(n-1);(boga(k,x,.52,.52,1) if (i+toh)%4==0 else tapan(k,x,.56,.95,1,(i+toh)%2))
    k.oyuk([(W_*.5,.06),(W_*.49,1.25)],.008,.02);return k
# --- sfenksli kapı
def sfenks(sx,pid,yeni):
    x=sx*2.15;t=T();m='and3' if yeni else 'and1';y=-.30;ay=.0   # gövde: göğüs, ön ayaklar
    kapsul(t,(x,y+.10,1.02),(x,y-.01,1.52),.34,.33,18)
    for s in(-1,1):kapsul(t,(x+s*.20,y-.05,1.10),(x+s*.20,y-.12,.34),.155,.125,14);kapsul(t,(x+s*.20,y-.05,.30),(x+s*.20,y-.42,.27),.135,.115,12);[kapsul(t,(x+s*.20+q*.07,y-.40,.25),(x+s*.20+q*.075,y-.52,.23),.045,.040,8) for q in(-1,0,1)]
    t.kutu(x-.42,x+.42,y-.05,.2,.18,1.5);kapsul(t,(x,y-.02,1.44),(x,y-.06,1.72),.18,.17,14)
    t.torna([(.10,1.56),(.33,1.62),(.37,1.86),(.355,2.06),(.27,2.20),(.05,2.26)],x,y+.05,22)
    for s in(-1,1):   # omuza inen, ucu kıvrık saç
        tel(t,[(x+s*.315,y-.10,2.02),(x+s*.335,y-.20,1.74),(x+s*.325,y-.29,1.46),(x+s*.26,y-.33,1.26)],.105,.085,14);[kapsul(t,(x+s*(.27+.085*cos(a)),y-.35,1.19+.085*sin(a)),(x+s*(.27+.085*cos(a+.7)),y-.35,1.19+.085*sin(a+.7)),.042,.042,8) for a in(q*.7 for q in range(9))]
    kapsul(t,(x-.20,y-.10,1.60),(x+.20,y-.10,1.60),.17,.17,14)
    yontu(t,m,pid,.020);yuz(x,y-.15,1.86,.285,0,m,pid);t=T();tel(t,[(x+.31*sin(a),y+.0-.42*cos(a),2.10+.03*cos(a)) for a in(-1.25+2.5*i/12 for i in range(13))],.034,.034,8);tel(t,[(x+.22*sin(a),y-.01-.345*cos(a*.8),1.50-.07*cos(a)) for a in(-1.2+2.4*i/12 for i in range(13))],.024,.024,8);t.ob(m,pid,False)
def blokd(t,x0,x1,y0,y1,z0,z1,r,ust=None,e=.025,b=(1.1,2.)):   # iri taş duvar
    z=z0
    while z<z1-.1:
        g=min(r.uniform(.6,.95),z1-z);x=x0+(-r.random()*.6)
        while x<x1:
            w=r.uniform(*b);a,c=max(x0,x),min(x1,x+w)
            if c-a>.12 and (ust is None or z+g*.5<ust((a+c)/2)):tirtik(t,a+.02,c-.02,y0,y1,z+.01,z+g-.01,r,e)
            x+=w
        z+=g
def kapi(yeni,r,px=70):
    m='and1' if not yeni else 'and3';t=T()
    for s in(-1,1):tirtik(t,*sorted((s*1.55,s*3.0)),-.05,1.7,-.4,3.96,r,.03);sfenks(s,30+(s>0),yeni)
    t.ob(m,22)
    for s in(-1,1):   # kabartmalı ön yüz
        t=T();ust=None if yeni else (lambda x:2.75+.9*gn(x*.45,1,3))
        a,b=sorted((s*3.05,s*12.2));T().kutu(a,b,.14,2.4,-.5,1.32).ob('and2',23);blokd(t,a,b,.0,2.4,1.33,3.9 if yeni else 3.9,r,ust);T().kutu(a,b,-.35,.6,-.5,.06).ob('and2',24)
        for q in range(2):
            c=s*(3.05+2.0+q*3.9);(pano(px) if s<0 and q==0 else alay(px,3.6,4,q+(s>0)*2)).ob(AND,25,c,.10,.07,0,.2,.0006)
        t.kutu(*sorted((s*7.0-.15,s*7.0+.12)),-.02,.3,.06,1.32) if 0 else None;t.ob(m,26)
        if yeni:
            t=T();h=10.5;t.kutu(a,b,.15,12.,3.89,h);[t.kutu(q,q+.8,-.12,.2,3.89,h) for q in(a+.0,a+2.9,a+5.6,b-.8)];mazg(t,a,b,.05,12.,h);t.ob('siva24',27);w=T();[w.kutu(q-.35,q+.35,.02,.3,7.0,8.4) for q in(a+2.2,a+4.7,a+7.0)];w.ob('islik',27) if 0 else w.ob('islik',28);t=T();[t.kutu(a-.05,b+.05,.0,.2,z,z+.3) for z in(3.9,6.4,9.9)];t.ob('ahs',29)
            t=T();blokd(t,*sorted((s*1.7,s*3.05)),1.7,12.,-.4,4.,r);t.ob(m,26)
        else:t=T();blokd(t,*sorted((s*3.05,s*4.6)),2.4,14.,-.4,3.,r,lambda x:1.6+1.2*gn(x*.7,s*3,3));t.ob(m,26)
    if yeni:
        T().kutu(-3.05,3.05,.0,1.8,3.97,4.7).ob('ahs',32);t=T();t.kutu(-3.05,3.05,.35,8,4.69,8.6);mazg(t,-3.05,3.05,.3,8,8.6);t.ob('kerpic',33);t=T();[t.kutu(*sorted((s*1.0,s*1.55)),1.0,1.25,0,3.96) for s in(-1,1)];t.ob('ahs2',34)
    doseme(r,-3,3,-14,9,.0 if yeni else .3,'and2' if not yeni else 'and1')
def insn(x,y,g,i,z=0.,kol=0,b=None,donem='hitit',yk=False,e=0):   # dönem insanı
    b=b or (1.70 if i%2==0 else 1.60);KOL=(((.15,-.5),(.1,-.5)),((.55,-.18),(.55,-.18)),((.75,.0),(.1,-.5)),((.35,.0),(.35,.0)),((.45,.38),(.1,-.5)));n0=len(OB);insan(x,y,z,g,('keten','kirm','sarr','lacivert','yesil2','mor2')[i%6],90+i%6,KOL[kol] if isinstance(kol,int) else kol,b,e,.07,.98 if i%2 or donem=='hitit' else .55)
    if e:return
    sac_ac(x,y,z,g,b,n0)
    if yk:yuzc(x,y,z,g,b)
    if donem=='hitit' and i%4==0:t=L();t.torna([(b*.066,b*.95),(b*.060,b*1.0),(b*.03,b*1.10),(.004,b*1.18)],0,b*.006,14);t.tasi(x,y,z,g).ob('sarr',90+i%6,False)
def yuzc(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.032)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98)
def sac_ac(x,y,z,g,b,n0):
    import bmesh
    for o in OB[n0:]:
        if o.data.materials[0]!=M['sac']:continue
        bm=bmesh.new();bm.from_mesh(o.data);c,s=cos(g),sin(g);bmesh.ops.delete(bm,geom=[v for v in bm.verts if -(v.co.x-x)*s+(v.co.y-y)*c<b*.020 and v.co.z-z<b*.950],context='VERTS');bm.to_mesh(o.data);bm.free()
# --- güneş kursu: yerel XZ düzlemi, ön yüz -y; s: yarıçap
def boru(t,P,r0,r1=None,k=12,kapali=False):   # kesintisiz boru
    r1=r0 if r1 is None else r1;P=[mu.Vector(p) for p in P];n=len(t.v);m=len(P)
    for i,p in enumerate(P):
        d=(P[(i+1)%m]-P[i-1]) if kapali else (P[min(m-1,i+1)]-P[max(0,i-1)]);d.normalize();u=mu.Vector((0,1,0));w=d.cross(u).normalized();r=r0+(r1-r0)*i/max(1,m-1)
        for j in range(k):a=2*pi*j/k;t.v.append(tuple(p+u*r*cos(a)+w*r*sin(a)))
    for i in range(m if kapali else m-1):
        for j in range(k):a,b=n+i*k,n+((i+1)%m)*k;t.f.append((a+j,a+(j+1)%k,b+(j+1)%k,b+j))
    if not kapali:t.f+=[tuple(n+j for j in reversed(range(k))),tuple(n+(m-1)*k+j for j in range(k))]
def kurs(x,y,z,s,m='tunc',pid=60,g=0.,yat=0.,sap=None,K_=10,m2=None):
    """halka içinde kafes, üstte çiçek biçimli çıkıntılar, altta iki boynuz; yat: geriye yatma"""
    t=L();e=.045*s;N=40;c=s*1.25
    [boru(t,[(q*s*cos(2*pi*i/N),0,c+q*s*sin(2*pi*i/N)) for i in range(N)],w*s,None,K_,True) for q,w in((1,.085),(.84,.035))]
    for u in(-.60,-.30,0,.30,.60):   # çapraz kafes
        q=s*.86*math.sqrt(1-u*u)*.98
        for d in(1,-1):
            a=pi/4*d;f=lambda l:(u*s*.98*-sin(a)+l*cos(a),0,c+u*s*.98*cos(a)+l*sin(a));kapsul(t,f(-q),f(q),e,e,K_)
    for i in range(7):   # üstteki tomurcuklar
        a=rad(18+24*i);p=lambda r,da=0:(r*cos(a+da),0,c+r*sin(a+da));kapsul(t,p(s*1.05),p(s*1.24),.05*s,.045*s,8);kapsul(t,p(s*1.24),p(s*1.36),.095*s,.085*s,12);[kapsul(t,p(s*1.34,.0),p(s*1.42,w),.03*s,.02*s,7) for w in(-.06,0,.06)]
    for q in(-1,1):boru(t,[(q*s*(.08+.80*sin(a*pi/2)),0,s*(.14-.12*sin(a*pi)+.56*a**2.2)) for a in(i/14 for i in range(15))],.10*s,.022*s,12)   # boynuzlar
    t.kutu(-.14*s,.14*s,-.06*s,.06*s,-.30*s,.30*s)
    if yat:C,Q=cos(yat),sin(yat);t.v=[(X,Yy*C+Z*Q,-Yy*Q+Z*C) for X,Yy,Z in t.v]
    t.tasi(x,y,z,g).ob(m,pid,False)
    if sap:t=T();kapsul(t,(x,y,z-sap),(x,y,z-.05),.025,.022,8);t.ob('ahs',pid)
def geyik(x,y,z,s,g,pid,tip=0,m='tunc',sap=0):   # tunç geyik (0) / boğa (1) heykelciği
    t=L();kapsul(t,(-.40*s,0,.72*s),(.36*s,0,.76*s),.17*s,.16*s,12);kapsul(t,(.36*s,0,.80*s),(.62*s,0,1.20*s),.11*s,.075*s,10);kapsul(t,(.60*s,0,1.22*s),(.88*s,0,1.12*s),.085*s,.05*s,10)
    for a in(-.38,.34):
        for b in(-.09,.09):kapsul(t,(a*s,b*s,.65*s),(a*s,b*s,.02),.055*s,.035*s,8)
    if tip==0:
        for q in(-1,1):tel(t,[(.58*s,q*.05*s,1.28*s),(.42*s,q*.24*s,1.60*s),(.46*s,q*.40*s,1.98*s),(.62*s,q*.44*s,2.2*s)],.035*s,.02*s,8);[kapsul(t,(a*s,q*b*s,c*s),((a+.24)*s,q*(b+.03)*s,(c+.20)*s),.024*s,.014*s,7) for a,b,c in((.45,.22,1.52),(.43,.34,1.78),(.47,.41,2.0))]
    else:[tel(t,[(.60*s,q*.05*s,1.28*s),(.58*s,q*.28*s,1.42*s),(.66*s,q*.36*s,1.72*s)],.045*s,.018*s,8) for q in(-1,1)]
    t.kutu(-.5*s,.46*s,-.12*s,.12*s,-.06*s,.03*s);t.tasi(x,y,z,g).ob(m,pid,False)
    if sap:t=T();kapsul(t,(x,y,z-sap),(x,y,z-.02),.025,.022,8);t.ob('ahs',pid)
def otobus():pass
def genis():
    r=random.Random(9);arazi();yeni=D=='hitit'
    if D!='hatti':kapi(yeni,r,40)
    if D=='bugun':
        t=T()   # temel sıraları
        for q in range(26):
            x0,y0=r.uniform(-90,90),r.uniform(50,190);w,d=r.uniform(4,9),r.uniform(4,8)
            if math.hypot(x0-MX,y0-MY)<26 or abs(x0)<14 and y0<60:continue
            for a in((-w,-d,w,-d),(-w,d,w,d),(-w,-d,-w,d),(w,-d,w,d),(0,-d,0,d*.4)):
                Lg=math.hypot(a[2]-a[0],a[3]-a[1]);n=int(Lg/.9)
                for k in range(n):
                    if r.random()<.88:u=(k+.5)/n;X,Yy=x0+a[0]+(a[2]-a[0])*u,y0+a[1]+(a[3]-a[1])*u;z=hz(X,Yy);tirtik(t,X-.45,X+.45,Yy-.4,Yy+.4,z-.4,z+r.uniform(.4,1.),r,.05)
        for s in(-1,1):   # sur temeli
            for k in range(60):
                a=-pi/2+s*(.09+k*.018);x,y=HC[0]+HA*.97*cos(a),HC[1]+HB*.97*sin(a);z=hz(x,y)
                if abs(x)>12.6:tirtik(t,x-.95,x+.95,y-.8,y+.8,z-1,z+r.uniform(.5,1.5),r,.08)
        t.ob('and1',18)
        for i,(x,y) in enumerate(((5,52),(15,50),(25,54),(8,64),(19,65),(28,67))):   # ayağa kaldırılmış mezarlar
            z=hz(x,y);t=T();[blokd(t,*u,z-.3,z+.75,r,None,.04,(.5,.9)) for u in((x-3.6,x+3.6,y-2.1,y-1.6),(x-3.6,x+3.6,y+1.6,y+2.1))];[tirtik(t,a,a+.5,y-1.6,y+1.6,z-.3,z+.75,r,.04) for a in(x-3.6,x+3.1)];t.ob('tas_',19);t=T();[kapsul(t,(x-3.0+q*.62,y-2.3,z+.85),(x-3.0+q*.62,y+2.3,z+.85),.14,.13,8) for q in range(4 if i%2 else 10)];t.ob('ahs',20,False)
        for i in range(34):x,y=(r.uniform(-7,7),r.uniform(-52,-4)) if i%2 else (r.uniform(-2,30),r.uniform(42,72));bb.turist(x,y,hz(x,y)+.02,i,r.random()*6.3)
        for x,y,w,d in((-52,-36,13,7),):   # müze binası
            t=T();t.kutu(x-w,x+w,y-d,y+d,0,5.4).ob('siva24',14);t=T();[t.kutu(x-w+1.6+q*3.4,x-w+3.4+q*3.4,y-d-.05,y-d+.1,1.5,3.9) for q in range(7)];t.ob('islik',14);t=T();cati2(t,x-w,x+w,y-d,y+d,5.4,2.6,.9,.9);t.ob('kiremit',15)
        for i in range(34):x,y=r.choice((-1,1))*r.uniform(95,260),r.uniform(-130,60);w=r.uniform(4,7);T().kutu(x-w,x+w,y-4,y+4,-1,5).ob(('krem','siva24','beyaz')[i%3],100+i);t=T();cati2(t,x-w,x+w,y-4,y+4,5,2.2,.9,.6);t.ob('kiremit',101+i)
        agac([(x,y,hz(x,y),r.uniform(4,8)) for x,y in((r.uniform(-280,280),r.uniform(-170,60)) for _ in range(190)) if (abs(x)>17 and y<-6 or abs(x)>80) and not(-60<x<40 and y<-22) and math.hypot(x+52,y+36)>17]);otlar([(x,y,hz(x,y)) for x,y in((r.uniform(-90,90),r.uniform(-60,70)) for _ in range(3800)) if abs(x)>12.5 or y<-54],r,.55)
        for i in range(46):x,y=r.uniform(-700,700),r.uniform(290,900);T().kutu(x-40,x+40,y-24,y+24,-1,.7).ob(('sarr','hasir','ot','ova')[i%4],16)
    elif D=='hitit':
        for s in(-1,1):
            for k in range(56):
                a=-pi/2+s*(.080+k*.022);b=a+s*.0225;xa,ya,xb,yb=HC[0]+HA*.965*cos(a),HC[1]+HB*.965*sin(a),HC[0]+HA*.965*cos(b),HC[1]+HB*.965*sin(b)
                if abs(xa)<12.3 and abs(xb)<12.3:continue
                w=L();u=math.hypot(xb-xa,yb-ya)/2+.1;cx,cy=(xa+xb)/2,(ya+yb)/2;zc=hz(cx,cy);g=math.atan2(yb-ya,xb-xa);w.kutu(-u,u,-1.9,1.9,-3,2.4);w.tasi(cx,cy,zc,g).ob('and3',40);w=L();w.kutu(-u,u,-1.6,1.6,2.39,7.4);mazg(w,-u,u,-1.6,1.6,7.4);w.tasi(cx,cy,zc,g).ob('siva24',41)
                if k%7==5:w=L();w.kutu(-3.6,3.6,-3.4,3.2,-3,3.);w.tasi(cx,cy,zc,g).ob('and3',42);w=L();w.kutu(-3.4,3.4,-3.2,3.,2.99,10.6);mazg(w,-3.4,3.4,-3.2,3.,10.6);w.tasi(cx,cy,zc,g).ob('kerpic',43)
        i=0
        for y in range(34,240,12):
            for x in range(-130,142,12):
                X,Yy=x+r.uniform(-1.4,1.4),y+r.uniform(-1.2,1.2);i+=1
                if math.hypot((X-HC[0])/HA,(Yy-HC[1])/HB)<.90 and abs(X)>9 and not(12<X<70 and 74<Yy<132) and r.random()<.9:hev(X,Yy,i)
        z=hz(40,100);t=T();a=T();k=T()   # tapınak-saray: avlulu büyük yapı
        for x0,x1,y0,y1,h in((16,66,78,88,9),(16,27,88,120,8),(55,66,88,120,8),(16,66,120,130,11)):
            t.kutu(x0,x1,y0,y1,z-5,z+h);[t.kutu(x0+q*3.,x0+1.4+q*3.,y0-.5,y0+.1,z-5,z+h+.2) for q in range(int((x1-x0)/3)+1)];mazg(t,x0,x1,y0,y1,z+h);[k.kutu(x0+1.8+q*3.,x0+2.6+q*3.,y0-.04,y0+.1,z+h*.55,z+h*.55+1.6) for q in range(int((x1-x0)/3))]
        t.ob('siva24',44);k.ob('islik',45)
        for i in range(60):x,y=r.uniform(-7,7),r.uniform(-58,30);(insn(x,y,r.choice((0,pi))+r.uniform(-.5,.5),i,hz(x,y)+.06,r.randrange(4)) if abs(x)<1.3 or y<-2 or y>14 else 0)
        agac([(x,y,hz(x,y),r.uniform(3,6)) for x,y in((r.uniform(-280,280),r.uniform(-170,20)) for _ in range(120)) if abs(x)>16 and math.hypot((x-HC[0])/HA,(y-HC[1])/HB)>1.06])
        for i in range(30):x,y=r.uniform(-240,240),r.uniform(-160,-40);(T().kutu(x-14,x+14,y-8,y+8,-1,.35).ob(('sarr','yesil2','hasir')[i%3],16) if abs(x)>24 else 0)
    else:
        i=0
        for y in range(6,240,11):
            for x in range(-130,142,11):
                X,Yy=x+r.uniform(-1.8,1.8),y+r.uniform(-1.6,1.6);i+=1
                if math.hypot((X-HC[0])/HA,(Yy-HC[1])/HB)<.97 and math.hypot(X-2,Yy-26)>21 and r.random()<.84:hev(X,Yy,i,None,.92)
        for j,(x,y,ac) in enumerate(((2,24,1),(-11,33,0),(13,36,0),(-9,17,0),(15,20,0))):   # mezarlık
            z=hz(x,y)
            if ac:t=T();[tirtik(t,a,a+.6,b,b+.5,z-.2,z+.35,r,.05) for b in(y-2.2,y+1.7) for a in(x-3.6+q*.62 for q in range(12))];[tirtik(t,a,a+.5,b,b+.6,z-.2,z+.35,r,.05) for a in(x-3.9,x+3.6) for b in(y-1.7+q*.62 for q in range(6))];t.ob('tas_',19);T().kutu(x-3.4,x+3.6,y-1.7,y+1.7,z-.1,z+.12).ob('islik',20)
            else:t=T();t.torna([(3.6,z-.3),(3.4,z+.3),(2.4,z+.55),(.1,z+.62)],x,y,18,lambda a,q:1+.05*sin(3*a+x));t.v=[(X,y+(Yy-y)*.6,Z) for X,Yy,Z in t.v];t.ob('kil',21,False);[sigir(x+a,y-.5+b,z+.55,-pi/2,22,.8) for a in(-1.6,0,1.6) for b in(0,)]
        for i in range(74):a=r.random()*6.28;R_=r.uniform(4.6,12);x,y=2+R_*cos(a),24+R_*.72*sin(a);insn(x,y,a+pi/2+pi if 0 else math.atan2(-(24-y),-(2-x))-pi/2+pi,i,hz(x,y)+.02,r.randrange(4),donem='hatti')
        for q in(-1,1):kurs(2+q*4.6,20.4,hz(2,20)+2.2,.42,'tunc',60,0,0,2.2);
        geyik(2,28.2,hz(2,28)+2.1,.7,0,61,0,'tunc',2.1)
        for i in range(26):x,y=r.uniform(-30,30),r.uniform(-50,-2);insn(x,y,r.random()*6.3,i,hz(x,y),r.randrange(4),donem='hatti')
        agac([(x,y,hz(x,y),r.uniform(3,7)) for x,y in((r.uniform(-280,280),r.uniform(-170,10)) for _ in range(230)) if abs(x)>14 and math.hypot((x-HC[0])/HA,(y-HC[1])/HB)>1.06])
def sigir(x,y,z,g,pid,s=1.,m='post'):   # yere konmuş sığır başı (+x'e bakar)
    t=L();tel(t,[(-.16*s,0,.24*s),(.10*s,0,.25*s),(.34*s,0,.15*s),(.50*s,0,.10*s)],.185*s,.10*s,14);[kapsul(t,(-.12*s,q*.17*s,.30*s),(-.16*s,q*.36*s,.26*s),.055*s,.03*s,8) for q in(-1,1)];t.tasi(x,y,z,g).ob(m,pid,False);t=L();[boru(t,[(s*(-.10+.22*a*a),q*s*(.12+.36*sin(a*1.9)),s*(.36+.10*a+.42*a*a)) for a in(i/9 for i in range(10))],.060*s,.012*s,12) for q in(-1,1)];t.tasi(x,y,z,g).ob('boynuz',pid,False)
    t=L();kapsul(t,(.50*s,0,.10*s),(.56*s,0,.09*s),.095*s,.08*s,12);[kapsul(t,(.13*s,q*.150*s,.31*s),(.15*s,q*.158*s,.31*s),.028*s,.02*s,8) for q in(-1,1)];t.tasi(x,y,z,g).ob('burun',pid,False)
# --- açık mezar (yakın): çukur 6,6 x 3,2, derinlik 1,2
PW,PD,PH=3.3,1.6,1.2
def cukur(hal,r):
    n=26;v=[];f=[]   # çevre toprağı: ortası delik
    for a in(((-40,-PW-.45,-30,40)),((PW+.45,40,-30,40)),((-PW-.45,PW+.45,-30,-PD-.45)),((-PW-.45,PW+.45,PD+.45,40))):ob('yr',[(a[0],a[2],0),(a[1],a[2],0),(a[1],a[3],0),(a[0],a[3],0)],[(0,1,2,3)],'mey' if hal!='KA' else 'topr',4)
    T().kutu(-PW-.5,PW+.5,-PD-.5,PD+.5,-PH-.3,-PH).ob('topr',5);t=T()
    for u in((-PW-.5,PW+.5,-PD-.5,-PD),(-PW-.5,PW+.5,PD,PD+.5)):blokd(t,*u,-PH,.16,r,None,.035,(.45,.85))
    for x in(-PW-.5,PW):
        z=-PH
        while z<.10:
            g=r.uniform(.26,.36);y=-PD
            while y<PD-.05:w=r.uniform(.4,.7);tirtik(t,x,x+.5,y+.015,min(PD,y+w)-.015,z+.01,min(.16,z+g)-.01,r,.03);y+=w
            z+=g
    t.ob('tas_',10)
def olu(z=-PH):   # dizleri karnına çekili, sağ yanına yatmış
    x,y=-1.75,.15;t=L();kapsul(t,(-.62,.10,.26),(-.05,.16,.27),.21,.23,16);t.tasi(x,y,z,0).ob('kirm',12,False);t=L();kapsul(t,(-.05,.12,.26),(.38,-.36,.24),.20,.14,14);kapsul(t,(.38,-.36,.24),(.02,-.70,.20),.13,.09,12);t.tasi(x,y,z,0).ob('kirm',12,False);t=L();kapsul(t,(.02,-.70,.17),(.02,-.86,.16),.055,.045,9);kapsul(t,(-.52,-.06,.34),(-.30,-.40,.28),.065,.055,10);kapsul(t,(-.30,-.40,.28),(-.62,-.44,.26),.052,.042,10);kapsul(t,(-.66,.08,.27),(-.76,.05,.27),.065,.06,10);t.torna([(.004,.13),(.10,.17),(.135,.27),(.10,.37),(.004,.41)],-.90,.0,16);t.tasi(x,y,z,0).ob('ten',13,False)
    t=L();t.torna([(.004,.115),(.12,.16),(.155,.27),(.12,.385),(.004,.425)],-.94,.05,16);t.tasi(x,y,z,0).ob('sac',14,False);t=L();P=[(-.90+.165*cos(a),.0+.165*sin(a),.30+.03*cos(a)) for a in(q*pi/10 for q in range(21))];tel(t,P,.022,.022,7);P=[(-.60,.0+.17*cos(a),.28+.20*sin(a)) for a in(q*pi/6 for q in range(13))];tel(t,P,.024,.024,7);t.tasi(x,y,z,0).ob('altn',15,False)
    ob('hs',[(x-1.2,y-1.05,z+.02),(x+.85,y-1.05,z+.02),(x+.85,y+.75,z+.02),(x-1.2,y+.75,z+.02)],[(0,1,2,3)],'hasir',11)
def altin_kap(x,y,z,s,tip,m='altn',pid=16):
    t=T()
    if tip==0:t.torna([(.05*s,z),(.14*s,z+.06*s),(.17*s,z+.17*s),(.12*s,z+.28*s),(.055*s,z+.33*s),(.05*s,z+.44*s),(.085*s,z+.50*s)],x,y,18,lambda a,q:1+.03*sin(10*a));tel(t,[(x+.05*s,y,z+.46*s),(x+.19*s,y,z+.42*s),(x+.20*s,y,z+.28*s),(x+.15*s,y,z+.20*s)],.016*s,.016*s,7)
    else:t.torna([(.09*s,z),(.03*s,z+.03*s),(.03*s,z+.16*s),(.10*s,z+.20*s),(.13*s,z+.36*s),(.12*s,z+.36*s),(.09*s,z+.22*s),(.01,z+.20*s)],x,y,18)
    t.ob(m,pid,False)
def esyalar(z=-PH):
    for x,y,s,tip in((-.25,.95,1.15,0),(.35,1.10,1.0,0),(.05,.55,1.05,1),(.55,.60,.95,1),(-.45,.45,.9,1)):altin_kap(x,y,z,s,tip,'altn' if tip==0 or x>0 else 'gumus')
    kurs(1.35,.55,z+.12,.40,'tunc',60,-.10,.42);kurs(2.45,.45,z+.12,.36,'tunc',61,.12,.42);kurs(1.9,-.75,z+.10,.33,'tunc2',62,0,.75);geyik(.75,-.55,z+.06,.42,.25,63,0,'tunc');geyik(2.75,-.75,z+.06,.38,pi-.3,64,1,'tunc')
    t=T();kapsul(t,(-.6,-1.1,z+.06),(.35,-1.2,z+.06),.022,.022,8);t.ob('ahs2',17,False);t=T();t.torna([(.01,z+.0),(.07,z+.03),(.08,z+.08),(.05,z+.13),(.01,z+.14)],.38,-1.2,12).ob('altn',17,False);t=T();t.torna([(.10,z),(.20,z+.10),(.22,z+.22),(.13,z+.34),(.15,z+.38)],2.95,1.25,16);t.torna([(.08,z),(.17,z+.09),(.18,z+.2),(.11,z+.30),(.13,z+.33)],2.5,1.32,16);t.ob('kil2',18,False)
def kalas():
    r=random.Random(12)
    for i in range(14):x=-3.42+i*.526;t=T();kapsul(t,(x+r.uniform(-.03,.03),-PD-.62-r.random()*.15,.30),(x+r.uniform(-.03,.03),PD+.60+r.random()*.15,.30),.150,.135,12);t.ob('ahs' if i%3 else 'ahs2',40+i,False)
def kilust(bas_=True):
    t=T();NX,NY=60,34
    for j in range(NY+1):
        for i in range(NX+1):u,w=2*i/NX-1,2*j/NY-1;e=(1-abs(u)**5)*(1-abs(w)**5);t.v.append((u*(PW+.95)*(1+.02*gn(w*3,1,1)),w*(PD+1.08)*(1+.04*gn(u*4,2,1)),.01+.60*max(0,e)**.33+.07*gn(u*7,w*4,6)*e))
    t.f=[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NY) for i in range(NX)];t.ob('kilk',70,False)
    if not bas_:return
    for i in range(6):x=-2.45+(i//2)*2.45+(i%2)*.0;y=(-.42,.48)[i%2];sigir(x-.1,y,.55,-pi/2 if 0 else 0,71+i,1.05,'post' if i%3 else 'post2')
    for i in range(3):   # ön ayaklar
        x=.95-2.45+i*2.45;t=T();[(kapsul(t,(x+q*.10,-.55+q*.5,.64),(x+.42+q*.08,-.60+q*.5,.64),.055,.045,9)) for q in(0,1,2)];t.ob('post',71+2*i,False);t=T();[kapsul(t,(x+.42+q*.08,-.60+q*.5,.64),(x+.50+q*.08,-.61+q*.5,.63),.055,.05,9) for q in(0,1,2)];t.ob('burun',71+2*i,False)
def isci(x,y,z,g,i,kol,egik=0):
    b=1.70;t=L();e=lambda P:[(X,(Yy-(Z-.8)*sin(egik)) if Z>.8 else Yy,.8+(Z-.8)*cos(egik) if Z>.8 else Z) for X,Yy,Z in P]
    for s in(-1,1):kapsul(t,(s*.09,0,.86),(s*.13,s*.16,.06),.10,.085,10)
    t.tasi(x,y,z,g).ob(('haki','kot','ahs2')[i%3],90+i%6,False);t=L();[t.kutu(s*.13-.05,s*.13+.05,s*.16-.17,s*.16+.07,0,.09) for s in(-1,1)];t.tasi(x,y,z,g).ob('islik',90+i%6);t=L();t.torna([(.15,.80),(.17,.92),(.20,1.20),(.19,1.36),(.07,1.43)],0,0,14,lambda a,q:1-.28*abs(sin(a)));el=L()
    for s,(il,u) in zip((-1,1),kol):om=(s*.20,0,1.33);di=(s*.27,-il*.30,1.33+u*.32-.04);h=(s*.18,-il*.60,1.33+u*.62);kapsul(t,om,di,.062,.052);kapsul(t,di,h,.050,.040);kapsul(el,h,(h[0],h[1]-.05,h[2]+.02),.045,.038,8)
    t.v=e(t.v);t.tasi(x,y,z,g).ob(('beyaz','krem','hasir','beyaz')[i%4],90+i%6,False);el.torna([(.045,1.40),(.045,1.46)],0,0,10);el.torna([(.004,1.45),(.07,1.48),(.098,1.56),(.092,1.64),(.05,1.70),(.004,1.71)],0,-.01,14);el.v=e(el.v);el.tasi(x,y,z,g).ob('ten',90+i%6,False);t=L()
    if i%3==0:t.torna([(.22,1.645),(.22,1.66),(.11,1.67),(.10,1.77),(.01,1.785)],0,0,18)
    else:t.torna([(.112,1.62),(.135,1.67),(.12,1.71),(.01,1.73)],0,0,16);t.kutu(-.08,.08,-.20,-.08,1.635,1.65)
    t.v=e(t.v);t.tasi(x,y,z,g).ob('ahs2' if i%2 else 'haki',90+i%6,False)
G=dict(gunes=(-.62,-.50,.60),guc=4.1,gg=.86)
YS_=lambda u:((-150+133*u,-230+189*u,104-77*u),(8-5*u,60-42*u,3-.5*u),31)
if ad in('VS','GS','US','GH'):
    p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);genis()
    bitir(dict(mer=(0,0,0),kapi=(0,-.4,3.2),mez=(15,56,6.8),sar=(40,80,hz(40,80)+9),mzr=(2,24,hz(2,24)+.3),hoy=(-60,90,hz(-60,90))),**G,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad in('SB','SH'):
    kam((-2.1,-13.2,1.75),(-.15,0,2.9),45,20000);arazi();r=random.Random(9);kapi(ad=='SH',r,130)
    if ad=='SB':
        [bb.turist(x,y,.06,i,g) for i,(x,y,g) in enumerate(((-3.8,-3.6,2.9),(-4.7,-3.3,3.3),(.4,-1.2,.2),(3.9,-4.2,-2.6),(.9,8,3.0),(-.6,12,3)))];agac([(x,y,hz(x,y),r.uniform(3,6)) for x,y in((r.choice((-1,1))*r.uniform(14,60),r.uniform(6,40)) for _ in range(26))]);otlar([(x,y,hz(x,y)) for x,y in((r.uniform(-14,14),r.uniform(-12,-.6)) for _ in range(420)) if abs(x)>3.2],r,.28)
    else:
        for i in range(24):hev((-1)**i*r.uniform(8,34),r.uniform(34,80),i)
        for i,(x,y,g,k) in enumerate(((-.45,-3.2,3.0,2),(.75,-4.6,2.9,0),(-1.3,-6.6,2.7,3),(1.9,-7.4,-2.7,1),(.2,3,3.1,0),(-.5,6,.1,0),(4.6,-3.6,-2.8,1),(-4.6,-3.4,2.9,1),(-5.6,-3.0,3.2,3))):insn(x,y,g,i,.05,k,yk=True)
    bitir(dict(sf1=(-2.15,-.6,1.95),sf2=(2.15,-.6,1.95),kab=(-5.05,-.05,.7),ust=(0,0,6),tas=(-2.3,-.1,3.4),kapi=(0,0,2)),gunes=(-.58,-.62,.52),guc=4.1,gg=.95)
elif ad=='OR':
    kam((.35,-4.3,.95),(.10,0,.72),42,300);r=random.Random(3);pano(400).ob(AND,25,0,0,0,0,.2,.0012);T().kutu(-9,9,-.45,.6,-.6,-.01).ob('and2',24);t=T();blokd(t,-6,6,-.03,.6,1.26,4.2,r,None,.02);t.ob('and3',26);T().kutu(-6,6,.35,.7,1.2,4.2).ob('and2',28);alay(110,3.6,4,1).ob(AND,27,3.64,.02,0,0,.2,.0008);alay(110,3.6,4,3).ob(AND,27,-3.64,.02,0,0,.2,.0008);T().kutu(-9,9,-9,-.45,-.9,-.35).ob('mey',4);otlar([(r.uniform(-3,3),r.uniform(-.7,-.5),-.35) for _ in range(40)],r,.2)
    bitir(dict(boga=(-1.0,-.05,.95),kral=(.62,-.05,.95),kra=(1.32,-.05,.95),sunak=(-.04,-.05,.5),orta=(0,0,.65)),gunes=(-.80,-.45,.50),guc=3.9,gg=.72)
elif ad in('MZ','MK','MC','ML','KA'):
    kam((-2.3,-8.6,8.6),(.05,.35,-.45),57,900);r=random.Random(5);cukur(ad,r)
    if ad!='KA':
        olu();esyalar()
        if ad!='MZ':kalas()
        if ad in('MC','ML'):kilust(ad=='ML')
        for i,(x,y,g,k) in enumerate(((-4.6,2.6,.5,3),(-3.3,3.3,.2,1),(-1.9,3.5,.1,3),(-.4,3.7,0,1),(1.2,3.5,-.1,3),(2.8,3.4,-.2,1),(4.4,2.7,-.6,3),(-5.2,.9,1.2,1),(5.2,.9,-1.2,1),(-4.2,4.6,.3,0),(-2.4,4.8,.1,0),(.4,5.,0,0),(2.2,4.8,-.2,0),(3.9,4.5,-.4,0))):insn(x,y,g,i,0,k,donem='hatti',yk=i<9)
        kurs(-2.6,2.75,1.75,.30,'tunc',65,0,0,1.75);geyik(2.0,2.8,1.75,.42,0,66,0,'tunc',1.75);kurs(5.2,-.5,1.75,.28,'tunc',67,0,0,1.75)
        t=T();[t.torna([(.12,0),(.30,.18),(.33,.42),(.17,.66),(.20,.72)],x,y,16) for x,y in((-5.0,-2.4),(-4.4,-2.9),(4.9,-2.6))];t.ob('kil2',19,False)
    else:
        v=[];NX,NY=46,26;t=T()   # yarı kazılmış dolgu
        for j in range(NY+1):
            for i in range(NX+1):x,y=-PW+2*PW*i/NX,-PD+2*PD*j/NY;t.v.append((x,y,-PH+.05+.85*ss((-.5-x+.6*gn(y*.8,1,1))/.8)+.10*gn(x*1.4,y*1.4,2)))
        t.f=[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NY) for i in range(NX)];t.ob('topr',20,False);kurs(.65,.45,-PH-.10,.42,'tunc2',60,-.15,.35);kurs(1.75,-.35,-PH-.02,.36,'tunc2',61,.25,.95);geyik(2.55,.55,-PH-.02,.42,.3,63,0,'tunc2');altin_kap(-.05,-.75,-PH+.02,1.,0)
        isci(2.75,-.75,-PH+.08,1.9,1,((.55,-.45),(.55,-.45)),.5);isci(-1.9,.6,-.28,-1.6,2,((.6,-.35),(.4,-.5)),.45);isci(.7,2.7,.0,.1,0,((.45,-.12),(.45,-.12)));isci(2.4,2.9,0,-.3,4,((.2,-.5),(.55,.05)));isci(-4.6,1.6,0,1.2,5,((.5,-.3),(.5,-.3)));isci(-3.2,3.4,0,.4,7,((.1,-.5),(.1,-.5)))
        t=T();kapsul(t,(2.1,-1.35,-PH+.1),(1.95,-.55,-PH+.75),.02,.02,7);kapsul(t,(-2.4,.35,-.30),(-1.3,.05,-.18),.022,.022,7);t.ob('ahs',21,False);t=T();u=L();u.kutu(-.5,.5,-.32,.32,.35,.70);[kapsul(u,(-.5,q*.28,.45),(-1.3,q*.30,.55),.03,.03,7) for q in(-1,1)];kapsul(u,(.62,-.05,.22),(.62,.05,.22),.22,.22,16);u.tasi(-4.9,-1.6,0,.5).ob('ahs2',22);t.torna([(1.5,0),(1.1,.35),(.5,.75),(.05,.9)],5.3,1.9,16,lambda a,q:1+.1*sin(3*a));t.ob('topr',23,False);t=T();[t.kutu(x-.03,x+.03,y-.03,y+.03,0,.7) for x in(-3.95,3.95) for y in(-2.25,2.25)];t.kutu(-3.95,3.95,-2.26,-2.24,.6,.62).kutu(-3.95,3.95,2.24,2.26,.6,.62);t.ob('beyaz',24);t=T();t.kutu(.45,.98,2.10,2.13,1.05,1.42);t.ob('beyaz',25) if 0 else None
    bitir(dict(olu=(-1.9,-.1,-.8),bas=(-2.65,.15,-.85),altin=(-.1,.9,-.8),kurs=(1.35,.7,-.55),kurs2=(2.45,.6,-.6),geyik=(.75,-.5,-.6),orta=(0,0,-.3),duvar=(-2.4,-PD,-.5),tasd=(1.6,PD+.2,-.4),kalas=(.4,-.4,.42),bas1=(0,-.4,.95),kil=(1.6,-1.2,.5)),gunes=(-.42,-.50,.90),guc=3.9,gg=1.0)
elif ad=='KZ':   # topraktan çıkan kurs, yakın
    kam((-.35,-2.05,1.05),(.0,.05,.40),58,20000);r=random.Random(8);t=T();NX=90
    for j in range(NX+1):
        for i in range(NX+1):x,y=-3+6*i/NX,-1.6+5*j/NX;d=math.hypot(x*1.0,(y-.12)*1.2);t.v.append((x,y,.02+.10*gn(x*1.7,y*1.7,1)+.03*gn(x*7,y*7,2)+.62*ss((d-.55)/1.2)*(y>-.1 or abs(x)>.8)*min(1,max(0,(y+1.2)))))
    t.f=[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NX) for i in range(NX)];t.ob('topr',5,False);kurs(0,.06,.02,.34,'tunc',60,.12,.30,None,16)
    t=T();[tirtik(t,x-s,x+s,y-s,y+s,z-.05,z+s,r,.02) for x,y,z,s in((-.75,-.35,.05,.07),(.62,-.55,.03,.05),(.85,.1,.16,.09),(-.95,.35,.22,.10),(-.35,-.62,.03,.035),(.35,-.72,.02,.03))];t.ob('tas_',6);t=T();kapsul(t,(.42,-.42,.075),(.70,-.30,.10),.020,.026,10);t.ob('ahs',7,False);t=T();t.kutu(.27,.43,-.485,-.415,.03,.085).ob('boynuz',8) if 0 else None;t=L();t.kutu(-.10,.0,-.045,.045,-.018,.018);t.tasi(.43,-.42,.07,.40).ob('boynuz',8);t=L();[t.kutu(-.25+q*.1,-.15+q*.1,-.02,.02,0,.012) for q in(0,2,4)];t.tasi(-.30,-.50,.05,-.1).ob('islik',9);t=L();[t.kutu(-.25+q*.1,-.15+q*.1,-.02,.02,0,.012) for q in(1,3)];t.tasi(-.30,-.50,.05,-.1).ob('beyaz',9)
    ob('gk',[(-900,3.2,.45),(900,3.2,.45),(900,900,.3),(-900,900,.3)],[(0,1,2,3)],'mey',10);daglar(0)
    bitir(dict(kurs=(0,-.05,.50),ust=(0,.1,.85),boy=(-.24,-.05,.15)),gunes=(-.66,-.55,.62),guc=3.8,gg=.85)
elif ad=='MU':   # müze vitrini
    kam((-.75,-3.7,1.62),(.02,0,1.42),40,100);T().kutu(-6,6,1.6,1.9,-.2,12).ob('duvm',4);T().kutu(-6,6,-6,1.6,-.2,0).ob('ahs',5);T().kutu(-.62,.62,-.42,.42,0,1.02).ob('kaide',6);T().kutu(-.20,.20,-.12,.12,1.02,1.12).ob('islik',7);kurs(0,0,1.17,.30,'tunc',60,.0,0,None,16)
    t=T();[t.kutu(*u) for u in((-.60,-.585,-.40,-.385,1.02,2.12),(.585,.60,-.40,-.385,1.02,2.12),(-.60,-.585,.385,.40,1.02,2.12),(.585,.60,.385,.40,1.02,2.12),(-.60,.60,-.40,-.385,2.12,2.135),(-.60,.60,.385,.40,2.12,2.135),(-.60,-.585,-.385,.385,2.12,2.135),(.585,.60,-.385,.385,2.12,2.135))];t.ob('cam_',8)
    T().kutu(-.26,.26,-.435,-.42,.62,.80).ob('beyaz',9);t=T();[t.kutu(-.20,.20-.06*q,-.438,-.434,.755-.04*q,.767-.04*q) for q in range(3)];t.ob('islik',9)
    for x,m in((-2.1,0),(2.2,1)):T().kutu(x-.55,x+.55,.5,1.2,0,1.02).ob('kaide',10);geyik(x,.85,1.10,.34,.4 if x<0 else pi-.4,11+m,m,'tunc')
    bb.turist(-1.25,.55,0,4,-1.4);bb.turist(1.35,.75,0,3,1.7);bb.turist(1.75,1.05,0,7,1.6);isik((0,-.6,3.2),46,.35,(1,.88,.66));isik((-2.2,-.4,3.2),30,.3,(1,.88,.66));isik((2.2,-.4,3.2),30,.3,(1,.88,.66))
    bitir(dict(kurs=(0,-.05,1.55),et=(0,-.44,.7)),gunes=(-.35,-.80,.55),guc=2.2,gg=.75)
