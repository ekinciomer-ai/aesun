"""Bölüm 25 · Selimiye Camii, Edirne. VS bugün uçuş, GS bugün, US 1574 (aynı bitiş kamerası); SN Sinan şantiyede; K0-K4 ayak, kemer, kubbe, ağırlık kulesi (aynı kamera);
KT cami kapalı, KC ön yarısı kalkmış kesit (aynı kamera); MF müezzin mahfili, TL ters lale; MK minare, MN minare kesiti (aynı kamera). +y kıble, -y avlu. Kent dokusu, süsleme, kuruluş sırası ve merdiven genişliği temsilî."""
from klasik import *
from kabartma import *
for a,c in dict(kef=(.88,.80,.65),kef2=(.80,.71,.55),kef3=(.93,.87,.75),kursun=(.50,.56,.62),kursun2=(.42,.48,.55),kes=(.72,.50,.38),kes2=(.62,.42,.32),siva25=(.95,.91,.82),kirmk=(.72,.22,.16),lacv=(.12,.26,.52),turk=(.12,.52,.58),yald=(.90,.68,.22),cam25=(.62,.80,.90),camy=(1.,.92,.62),hali=(.52,.15,.15),halk=(.48,.10,.12),hali_=(.90,.70,.38),mrm=(.93,.91,.87),mrm2=(.80,.78,.75),ahs=(.50,.31,.17),ahs2=(.35,.21,.12),islik=(.13,.11,.10),keten=(.93,.89,.78),yesil2=(.26,.44,.30),mor2=(.42,.22,.40),lacivert=(.14,.25,.46),sarr=(.88,.66,.24),evb=(.94,.90,.82),evp=(.86,.66,.54),evs=(.90,.78,.54),evm=(.66,.76,.80),asf=(.42,.43,.45),apt=(.90,.88,.84),apt2=(.84,.74,.62),sakal=(.92,.91,.88),kagt=(.95,.90,.74),merd1=(.80,.26,.18),merd2=(.16,.40,.66),merd3=(.90,.68,.20),halat=(.80,.68,.44)).items():M[a]=mat(a,c,.9,o=.7)
karis('ova25',(.62,.60,.36),(.44,.53,.24),.02);karis('cim25',(.50,.58,.28),(.42,.52,.24),.08);karis('sokk',(.78,.70,.56),(.68,.60,.46),.08);karis('santi',(.80,.69,.52),(.70,.58,.42),.10)
gn=lambda a,b,c:noise.noise(Vector((a,b,c)));ss=lambda x:(lambda q:q*q*(3-2*q))(max(0,min(1,x)))
ESKI=ad in('US','SN','K0','K1','K2','K3','K4','KT','KC');KESIK=ad=='KC'
CY=22.;YC=20.5;RP=17.4;RI=15.64;ZK=27.;PA=[rad(22.5+45*i) for i in range(8)]
class G(dict):
    def __missing__(s,k):s[k]=L();return s[k]
    def koy(s,x=0,y=0,z=0,a=0,on=True,sadece=None):
        for (m,p),t in s.items():
            if t.v and (on or p!=30) and (sadece is None or p in sadece):t.tasi(x,y,z,a).ob(m,p)
def kb(g,m,p,x0,x1,y0,y1,z0,z1):   # kesit çizgisinden ikiye bölünen kutu
    if y0<YC:g[m,30].kutu(x0,x1,y0,min(y1,YC),z0,z1)
    if y1>YC:g[m if y0>=YC else m,p].kutu(x0,x1,max(y0,YC),y1,z0,z1)
def rev(t,prof,a0,a1,cx,cy,n,kapak=True):   # kapalı kesiti a0-a1 arası döndür
    b=len(t.v);m=len(prof)
    for i in range(n+1):a=a0+(a1-a0)*i/n;t.v+=[(cx+r*cos(a),cy+r*sin(a),z) for r,z in prof]
    for i in range(n):
        for j in range(m):t.f.append((b+i*m+j,b+(i+1)*m+j,b+(i+1)*m+(j+1)%m,b+i*m+(j+1)%m))
    if kapak:t.f+=[tuple(b+j for j in range(m)),tuple(b+n*m+j for j in reversed(range(m)))]
def kubbe(t,x,y,z,R,k=20,b=.92):t.torna([(R*cos(pi/2*i/8)+.001,z+R*b*sin(pi/2*i/8)) for i in range(9)],x,y,k)
def alem(t,x,y,z,s=1.):t.torna([(.10*s,z),(.28*s,z+.4*s),(.10*s,z+.8*s),(.20*s,z+1.15*s),(.05*s,z+1.5*s),(.02*s,z+2.4*s)],x,y,8)
def yon(a):return CY+RP*sin(a)>YC
def kemr(t,a,b,r0,r1,zs,zu,k=14):   # iki ayak arasında sivri kemer; üstü zu'ya kadar dolu
    A0,B0=(r0*cos(a),CY+r0*sin(a)),(r0*cos(b),CY+r0*sin(b));A1,B1=(r1*cos(a),CY+r1*sin(a)),(r1*cos(b),CY+r1*sin(b));n=len(t.v)
    for i in range(k+1):
        u=i/k;q=2*abs(u-.5);h=zs+(zu-1.6-zs)*(1-q**2.3)**.62 if q<1 else zs
        for P,Q in((A0,B0),(A1,B1)):
            X,Yy=P[0]+(Q[0]-P[0])*u,P[1]+(Q[1]-P[1])*u;t.v+=[(X,Yy,h),(X,Yy,zu)]
    for i in range(k):e=n+4*i;t.f+=[(e,e+4,e+5,e+1),(e+2,e+3,e+7,e+6),(e,e+2,e+6,e+4),(e+1,e+5,e+7,e+3)]
    t.f+=[(n,n+1,n+3,n+2),(n+4*k,n+4*k+2,n+4*k+3,n+4*k+1)]
def ayaklar(ids=None,ic=True):
    for i,a in enumerate(PA):
        t=T();x,y=RP*cos(a),CY+RP*sin(a);R=1.75;t.torna([(R*1.25,0),(R*1.25,.8),(R,1.1),(R*.98,14.2),(R*1.12,14.6),(R*1.3,16.2)],x,y,12,lambda q,z:1+.035*abs(sin(6*q)));t.ob('kef3',(ids or (40,)*8)[i]);
        if ic:t=T();[t.torna([(R*1.02,z),(R*1.02,z+.35)],x,y,12) for z in(9.6,13.6)];t.ob('kirmk',(ids or (40,)*8)[i])
def kubbe_kab(t,a0,a1,n,ri=RI,ro=16.7):
    k=14;zz=lambda R,q:(R*cos(q),ZK+(R/RI)*(42.25-ZK)*sin(q));P=[zz(ri,pi/2*i/k) for i in range(k+1)]+[zz(ro,pi/2*i/k) for i in reversed(range(k+1))];P[k]=(.01,P[k][1]);P[k+1]=(.01,P[k+1][1]);rev(t,P,a0,a1,0,CY,n)
def selimiye(avlu=True,p=20):
    g=G();W=26.;D=44.
    # alt gövde
    def cep(m,x0,x1,y0,y1,z0,z1,ek):   # pencereli duvar
        kb(g,m,p,x0,x1,y0,y1,z0,z1)
    for y0,y1 in((0,2.2),(D-2.2,D)):cep('kef',-W,W,y0,y1,-2,14,'x')
    for s in(-1,1):cep('kef',*sorted((s*W,s*(W-2.2))),2.2,D-2.2,-2,14,'y')
    for z in(5.2,9.8,13.6):
        for y0,y1 in((-.15,.05),(D-.05,D+.15)):kb(g,'kef3',p,-W-.15,W+.15,y0,y1,z,z+.4)
        for s in(-1,1):kb(g,'kef3',p,*sorted((s*W,s*(W+.15))),0,D,z,z+.4)
    for q in range(12):
        x=-W+3.2+q*4.15
        for z,h in((1.6,2.6),(6.4,2.4),(10.8,2.0)):
            if abs(x)<4 and z<6:continue
            g['cam25',30].kutu(x-.65,x+.65,-.06,.3,z,z+h);g['kirmk',30].kutu(x-.85,x+.85,-.10,.1,z+h,z+h+.32);g['camy' if KESIK else 'cam25',p].kutu(x-.65,x+.65,D-2.26,D+.06,z,z+h)
    for q in range(9):
        y=3.8+q*4.55
        for z,h in((1.6,2.6),(6.4,2.4),(10.8,2.0)):
            for s in(-1,1):g['camy' if KESIK and y>YC else 'cam25',30 if y<YC else p].kutu(*sorted((s*(W-2.26),s*(W+.06))),y-.65,y+.65,z,z+h);g['kirmk',30 if y<YC else p].kutu(*sorted((s*W,s*(W+.1))),y-.85,y+.85,z+h,z+h+.32)
    kb(g,'islik',p,-2.1,2.1,-.12,.1,0,6.2);kb(g,'mrm',p,-3.2,3.2,-.35,-.1,0,.4);g['mrm',30].kutu(-3.2,-2.1,-.35,.1,0.4,6.19).kutu(2.1,3.2,-.35,.1,0.4,6.19).kutu(-3.2,3.2,-.35,.1,6.2,9.)
    # damlar: yan kanatlar
    for s in(-1,1):kb(g,'kursun',p,*sorted((s*(W+.3),s*17.2)),-.3,D+.3,14,14.5)
    for y0,y1 in((-.3,5.),(39.,D+.3)):kb(g,'kursun',p,-17.2,17.2,y0,y1,14,14.5)
    for s in(-1,1):
        for y in(5.5,14.,31,39):kubbe(g['kursun',30 if y<YC else p],s*21.6,y,14.45,3.4,16)
    # üst gövde: sekizgen duvar, pencereli kemer alınları
    for i in range(8):
        a,b=PA[i],PA[(i+1)%8]+(2*pi if i==7 else 0);m=(a+b)/2;on=30 if CY+RP*sin(m)<YC-3 else p;yan=abs(sin(m))<.1
        def seg(a,b,pp):
            t=g['kef',pp];rev(t,[(17.6,14),(19.0,14),(19.0,24.4),(17.6,24.4)],a,b,0,CY,1);rev(g['kef3',pp],[(17.9,24.4),(19.5,24.4),(19.5,25.),(17.9,25.)],a,b,0,CY,1)
        if yan:
            c=math.asin((YC-CY)/18.5)*(1 if cos(m)>0 else -1)+(0 if cos(m)>0 else pi)
            for u,v in((min(a,b),c),(c,max(a,b))):
                if i==7 and u<pi:pass
                seg(u+(2*pi if (i==7 and u<1) else 0),v+(2*pi if (i==7 and v<1) else 0),30 if CY+18.5*sin((u+(2*pi if (i==7 and u<1) else 0)+v+(2*pi if (i==7 and v<1) else 0))/2)<YC else p)
        else:seg(a,b,on)
        for row,(z,n) in enumerate(((15.2,5),(18.6,4),(21.6,3))):
            for q in range(n):
                u=a+(b-a)*(.5+(q-(n-1)/2)*.15);ca,sa=cos(u),sin(u);w=L();w.kutu(-.55,.55,-.95,.95,0,2.0);x,y=17.75*ca,CY+17.75*sa;w.tasi(x,y,z,u+pi/2);k=g['camy' if KESIK and y>YC else 'cam25',30 if y<YC else p];n0=len(k.v);k.v+=w.v;k.f+=[tuple(n0+e for e in f) for f in w.f]
    # köşe yarım kubbeleri
    for sx in(-1,1):
        for sy in(-1,1):x,y=sx*17.4,CY+sy*17.4;kubbe(g['kursun',30 if sy<0 else p],x*.93,CY+(y-CY)*.93,15.6,5.0,18,.8)
    # ağırlık kuleleri
    for a in PA:
        x,y=20.*cos(a),CY+20.*sin(a);pp=30 if y<YC else p;t=g['kef3',pp];t.torna([(1.75,14),(1.75,30.2),(2.05,30.5),(2.05,31.1)],x,y,8);t=g['kursun',pp];t.torna([(1.95,31.1),(1.85,32),(1.3,33.2),(.5,34.1),(.05,34.6)],x,y,8);alem(g['yald',pp],x,y,34.4,.7)
        w=L();w.kutu(-.7,.7,-2.4,.6,24.6,28.6);w.tasi(18.6*cos(a),CY+18.6*sin(a),0,a+pi/2);k=g['kef',pp];n0=len(k.v);k.v+=w.v;k.f+=[tuple(n0+e for e in f) for f in w.f]
    # kasnak ve kubbe
    c0=math.asin((YC-CY)/17.);c1=pi-c0
    for a0,a1,pp,n in((c0,c1,p,36),(c1-2*pi,c0,30,36)):
        rev(g['kef',pp],[(16.,24.4),(17.7,24.4),(17.7,28.4),(16.,28.4)],a0,a1,0,CY,n);rev(g['kef3',pp],[(16.,28.4),(18.1,28.4),(18.1,28.9),(16.,28.9)],a0,a1,0,CY,n)
        kubbe_kab(g['kursun' if pp==30 else 'kursun',pp],a0,a1,n,15.95,16.8)
        for q in range(28):   # kurşun dikişleri
            a=a0+(a1-a0)*(q+.5)/28;P=[(16.83*cos(e)*cos(a),CY+16.83*cos(e)*sin(a),ZK+(16.83/RI)*(42.25-ZK)*sin(e)) for e in(rad(8+q2*10) for q2 in range(8))];tel(g['kursun2',pp],P,.09,.05,5)
        for q in range(32):
            a=a0+(a1-a0)*(q+.5)/32 if pp==p else a0+(a1-a0)*(q+.5)/32
            if q%2:continue
            w=L();w.kutu(-.6,.6,-1.,.95,25.2,27.7);w.tasi(16.85*cos(a),CY+16.85*sin(a),0,a+pi/2);k=g['camy' if KESIK and pp==p else 'cam25',pp];n0=len(k.v);k.v+=w.v;k.f+=[tuple(n0+e for e in f) for f in w.f]
    alem(g['yald',p],0,CY+.8,43.2,1.7)
    # mihrap çıkıntısı
    g['kef',p].kutu(-6,6,D,D+5,-2,14);t=g['kursun',p];kubbe(t,0,D+.6,14.4,5.6,18,.7)
    for x,y in((-28.6,1.),(28.6,1.),(-28.6,43.),(28.6,43.)):minare(g,x,y,30 if y<YC else p)
    if avlu:avlu_(g,p)
    g.koy(on=not KESIK)
def minare(g,x,y,p,z0=-2):
    t=g['kef3',p];t.kutu(x-3,x+3,y-3,y+3,z0,12);t.torna([(3.0,12),(2.0,16),(1.9,17)],x,y,16)
    zz=17
    for i,z in enumerate((31,42,53)):
        r=1.9-.12*i;t.torna([(r,zz),(r,z-2.2),(r*1.3,z-1.1),(r*1.62,z),(r*1.62,z+.15),(r*1.55,z+.15),(r*1.55,z+1.25),(r*1.48,z+1.25),(r*1.48,z+.15),(r*.93,z+.2)],x,y,18,lambda a,q:1+.03*abs(sin(8*a)));zz=z+.2
    t.torna([(1.62,zz),(1.55,59.5),(1.8,60)],x,y,16);t=g['kursun',p];t.torna([(1.85,60),(.12,69.4),(.02,69.6)],x,y,16);alem(g['yald',p],x,y,69.2,.8)
def avlu_(g,p=20):
    W=26.;y0=-44.
    for a in((-W,W,y0,y0+1.4),(-W,-W+1.4,y0+1.4,-.4),(W-1.4,W,y0+1.4,-.4)):g['kef',30].kutu(*a,-2,8.2);g['kef3',30].kutu(a[0]-.15,a[1]+.15,a[2]-.15,a[3]+.15 if a[2]==y0 else a[3],8.2,8.7)
    for q in range(11):x=-W+3+q*4.6;(g['cam25',30].kutu(x-.7,x+.7,y0-.06,y0+.2,2,5) if abs(x)>3 else 0)
    g['mrm',30].kutu(-4,4,y0-1.4,y0+.1,-1,12.2);g['islik',30].kutu(-1.7,1.7,y0-1.5,y0-1.3,-1,6);g['kef3',30].kutu(-4.3,4.3,y0-1.6,y0+.2,12.2,12.7)
    P=[(-W+4.2+i*(2*W-8.4)/6,y0+4.2) for i in range(7)]+[(s*(W-4.2),y0+4.2+j*7.) for s in(-1,1) for j in range(1,5)]+[(-W+4.8+i*(2*W-9.6)/4,-4.) for i in range(5)]
    for i,(x,y) in enumerate(P):R=3.1 if i<15 else 4.;z=8.9 if i<15 else 12.4;g['kef3',30].kutu(x-R-.35,x+R+.35,y-R-.3,y+R+.3,z-1.1,z);kubbe(g['kursun',30],x,y,z,R,18,.85)
    for i in range(7):x=-W+7.8+i*6.05;g['mrm',30].torna([(.45,0),(.38,.4),(.36,6.4),(.62,7.4)],x,y0+7.9,10)
    for s in(-1,1):[g['mrm',30].torna([(.45,0),(.38,.4),(.36,6.4),(.62,7.4)],s*(W-7.9),y0+8+j*6.6,10) for j in range(5)]
    [g['mrm',30].torna([(.6,0),(.5,.5),(.48,9.4),(.85,11.2)],-W+.8+i*10.08,-8.2,12) for i in range(6)]
    g['mrm2',30].kutu(-W+1.4,W-1.4,y0+1.4,-.4,-.3,.02);t=g['mrm',30];t.torna([(3.2,0),(3.2,1.9),(3.4,2.),(3.4,2.3),(3.,2.3)],0,-24,16);[t.torna([(.14,0),(.12,3.4)],3.6*cos(q*pi/4),-24+3.6*sin(q*pi/4),7) for q in range(0)]
# --- iç mekân (kesitte)
def ic():
    c0=math.asin((YC-CY)/16.);c1=pi-c0;g=G();p=60;D=44.
    kubbe_kab(g['siva25',p],c0,c1,40,RI-.02,15.9)
    zz=lambda R,q:(R*cos(q),ZK+(R/RI)*(42.25-ZK)*sin(q))
    def serit(m,q0,q1,a0,a1,n,R=RI-.07):
        P=[zz(R,q0+(q1-q0)*i/6) for i in range(7)];t=g[m,p];b=len(t.v)
        for i in range(n+1):a=a0+(a1-a0)*i/n;t.v+=[(r*cos(a),CY+r*sin(a),z) for r,z in P]
        t.f+=[(b+i*7+j,b+i*7+j+1,b+(i+1)*7+j+1,b+(i+1)*7+j) for i in range(n) for j in range(6)]
    serit('lacv',rad(74),rad(76.5),c0,c1,36);serit('kirmk',rad(55),rad(57.5),c0,c1,40);serit('yald',rad(52),rad(53.2),c0,c1,40);serit('kirmk',rad(4),rad(7),c0,c1,40);serit('yald',rad(8.6),rad(9.8),c0,c1,40)
    for i in range(16):   # dilimli kalem işi
        a=c0+(c1-c0)*(i+.5)/16;d=(c1-c0)/16;serit('lacv' if i%2 else 'kirmk',rad(15),rad(47),a-d*.20,a+d*.20,3);serit('yald',rad(24),rad(38),a-d*.09,a+d*.09,2,RI-.13)
    for i in range(14):a=c0+(c1-c0)*(i+.5)/14;d=(c1-c0)/14;serit('turk',rad(60),rad(70),a-d*.22,a+d*.22,2)
    rev(g['siva25',p],[(15.7,24.4),(16.05,24.4),(16.05,27.02),(15.7,27.02)],c0,c1,0,CY,40);rev(g['kirmk',p],[(15.6,23.9),(16.2,23.9),(16.2,24.4),(15.6,24.4)],c0,c1,0,CY,40)
    for i in range(8):
        a,b=PA[i],PA[(i+1)%8]+(2*pi if i==7 else 0);m=(a+b)/2
        if CY+RP*sin(m)<YC-3:continue
        if abs(sin(m))<.1:
            c=c0 if cos(m)>0 else c1
            continue
        kemr(g['siva25',p],a,b,15.9,17.55,14.8,24.4);t=g['kirmk',p]
        A0,B0=(15.86*cos(a),CY+15.86*sin(a)),(15.86*cos(b),CY+15.86*sin(b))
        for q in range(15):   # kemer taşları iki renk
            if q%2:continue
            for e in range(2):
                pass
            u0,u1=(q+.5)/16,(q+1.5)/16;h=lambda u:14.8+(24.4-1.6-14.8)*(1-(2*abs(u-.5))**2.3)**.62;n=len(t.v)
            for u in(u0,u1):X,Yy=A0[0]+(B0[0]-A0[0])*u,A0[1]+(B0[1]-A0[1])*u;t.v+=[(X,Yy,h(u)+.02),(X+(.5-u)*0,Yy,h(u)+1.0)]
            t.f.append((n,n+2,n+3,n+1))
    # yan kemerlerin arka yarıları
    for s in(-1,1):
        a=PA[0] if s>0 else PA[3];x,y=16.7*cos(a),CY+16.7*sin(a);n=10;t=g['siva25',p];b0=len(t.v)
        for i in range(n+1):
            u=i/n;Yy=YC+(y-YC)*u;q=min(1,max(0,(Yy-CY)/(y-CY)));h=14.8+8.*(1-q**2.3)**.62;[t.v.extend([(s*X,Yy,h),(s*X,Yy,24.4)]) for X in(15.6,17.55)]
        t.f+=[f for i in range(n) for e in(b0+4*i,) for f in((e,e+4,e+5,e+1),(e+2,e+3,e+7,e+6),(e,e+2,e+6,e+4))]+[(b0,b0+1,b0+3,b0+2)]
    for i in(0,1,2,3):   # ayaklar
        a=PA[i];x,y=RP*cos(a),CY+RP*sin(a);R=1.7;g['mrm',p].torna([(R*1.25,0),(R*1.25,.8),(R,1.1),(R*.98,13.6),(R*1.12,14.),(R*1.3,15.6)],x,y,20,lambda q,z:1+.035*abs(sin(8*q)));[g['kirmk',p].torna([(R*1.03,z),(R*1.03,z+.35)],x,y,16) for z in(9.6,13.)]
    # zemin, kıble duvarı, mihrap, minber
    g['hali',p].kutu(-23.7,23.7,YC,41.7,-.4,.03);[g['hali_',p].kutu(-23.7,23.7,y,y+.10,.03,.05) for y in(YC+1.5+q*1.75 for q in range(11))];g['kes2',p].kutu(-26,26,YC-.02,YC+.02,-2,-.02)
    g['siva25',p].kutu(-23.8,-6,41.4,41.75,0,14).kutu(6,23.8,41.4,41.75,0,14);g['siva25',p].kutu(-23.8,23.8,41.38,41.7,12.9,14);[g['siva25',p].kutu(*sorted((s*23.8,s*23.45)),YC,41.4,0,14) for s in(-1,1)]
    for x in(-20,-14.6,-9.2,9.2,14.6,20):
        for z in(1.6,6.0,10.):g['camy',p].kutu(x-.75,x+.75,41.28,41.5,z,z+2.7);g['turk' if z<5 else 'kirmk',p].kutu(x-1.05,x+1.05,41.32,41.45,z-.3,z+3.1)
    for s in(-1,1):
        for y in(24.5,29.5,34.5,39):[g['camy',p].kutu(*sorted((s*23.38,s*23.6)),y-.75,y+.75,z,z+2.7) for z in(1.6,6.,10.)]
        g['mrm',p].kutu(*sorted((s*18.6,s*23.4)),YC,41,5.0,5.5);[g['mrm',p].torna([(.32,0),(.26,.3),(.25,4.2),(.45,5.)],s*18.9,YC+.8+q*3.3,10) for q in range(6)];[g['mrm',p].kutu(*sorted((s*18.62,s*18.72)),YC+.5+q*.42,YC+.62+q*.42,5.5,6.3) for q in range(46)];g['mrm',p].kutu(*sorted((s*18.58,s*18.78)),YC,41,6.3,6.45)
    g['siva25',p].kutu(-6,-5.6,41.4,47,0,14).kutu(5.6,6,41.4,47,0,14).kutu(-6,6,46.8,47.2,0,14);kubbe(g['siva25',p],0,46.8,12.9,6.,20,.8) if 0 else None
    g['turk',p].kutu(-5.6,5.6,46.6,46.8,0,6.4);[g['lacv' if (i+j)%2 else 'mrm',p].kutu(-5.4+i*.9,-4.65+i*.9,46.52,46.62,.4+j*1.,1.2+j*1.) for i in range(12) for j in range(6) if abs(-5.+i*.9)>1.9];g['mrm',p].kutu(-1.9,1.9,46.3,46.62,0,7.6);g['islik',p].kutu(-1.0,1.0,46.2,46.32,0,3.6);g['yald',p].kutu(-1.9,1.9,46.22,46.32,6.4,7.)
    t=g['mrm',p];n0=len(t.v);t.v+=[(x,y,z) for x in(9.,9.9) for y,z in((40.8,0),(33.4,0),(33.4,.4),(40.8,7.2))];t.f+=[(n0,n0+1,n0+2,n0+3),(n0+7,n0+6,n0+5,n0+4),(n0+1,n0+5,n0+6,n0+2),(n0+2,n0+6,n0+7,n0+3),(n0,n0+3,n0+7,n0+4)];[t.kutu(9.+a,9.12+a,q,q+.12,7.2,10.) for a in(0,.78) for q in(39.4,40.7)];t.torna([(.8,10.),(.02,14.)],9.45,40.1,8)
    # müezzin mahfili ve avize
    mahfil(g,0,24.4,p)
    for R,z in((9.6,5.6),(5.6,5.9)):
        P=[(R*cos(q*pi/24),CY+4.5+R*.75*sin(q*pi/24),z) for q in range(49)];tel(g['yald',p],P,.05,.05,6);[g['camy',p].torna([(.07,z-.05),(.12,z+.1),(.07,z+.25)],P[q][0],P[q][1],7) for q in range(0,48,2)];[kapsul(g['islik',p],P[q],(P[q][0]*.55,CY+4.5+(P[q][1]-CY-4.5)*.55,22),.009,.009,4) for q in range(0,48,12)]
    # kesit yüzleri
    k=g['kes',61]
    for s in(-1,1):k.kutu(*sorted((s*26,s*23.8)),YC-.03,YC+.02,-2,14);k.kutu(*sorted((s*23.8,s*17.5)),YC-.03,YC+.02,13.2,14.4);k.kutu(*sorted((s*15.6,s*19.)),YC-.03,YC+.02,22.6,26.99);k.kutu(*sorted((s*16.95,s*19.)),YC-.03,YC+.02,27.,28.4)
    zk=[zz(15.66,pi/2*i/20) for i in range(21)];zo=[zz(16.8,pi/2*i/20) for i in range(21)]
    for s in(-1,1):n=len(k.v);k.v+=[(s*r,YC-.03,z) for r,z in zk]+[(s*r,YC-.03,z) for r,z in zo];k.f+=[(n+i,n+i+1,n+21+i+1,n+21+i) for i in range(20)]
    g.koy();r=random.Random(5)
    for i in range(44):
        x,y=r.uniform(-15,15),r.uniform(YC+.8,39)
        if abs(x)<4.4 and y<29 or math.hypot(x,y-CY)>16:continue
        osm(x,y,.05,r.uniform(-.5,.5)+pi,i,r.randrange(3))
def mahfil(g,x,y,p,s=1.):
    w=3.1*s;h=2.5*s;[g['mrm',p].torna([(.17*s,0),(.12*s,.2*s),(.11*s,h-.35*s),(.2*s,h)],x-w+.15+i*(2*w-.3)/3,y-w+.15+j*(2*w-.3)/3,12) for i in range(4) for j in range(4) if i in(0,3) or j in(0,3)]
    g['mrm',p].kutu(x-w,x+w,y-w,y+w,h,h+.22*s);g['kirmk',p].kutu(x-w-.12*s,x+w+.12*s,y-w-.12*s,y+w+.12*s,h+.22*s,h+.55*s);g['yald',p].kutu(x-w-.15*s,x+w+.15*s,y-w-.15*s,y+w+.15*s,h+.55*s,h+.63*s)
    for a in((x-w,x+w,y-w,y-w+.07*s),(x-w,x+w,y+w-.07*s,y+w),(x-w,x-w+.07*s,y-w+.075*s,y+w-.075*s),(x+w-.07*s,x+w,y-w+.075*s,y+w-.075*s)):g['yesil2',p].kutu(*a,h+1.25*s,h+1.38*s);n=16;lx,ly=a[1]-a[0],a[3]-a[2];[g['yesil2',p].kutu(a[0]+(lx-.06*s)*q/n if lx>ly else a[0],(a[0]+(lx-.06*s)*q/n+.06*s) if lx>ly else a[1],a[2] if lx>ly else a[2]+(ly-.06*s)*q/n,a[3] if lx>ly else a[2]+(ly-.06*s)*q/n+.06*s,h+.63*s,h+1.25*s) for q in range(n+1)]
    t=g['mrm2',p];t.torna([(.75*s,0),(.75*s,.45*s),(.80*s,.5*s),(.68*s,.52*s),(.66*s,.40*s),(.02,.40*s)],x,y,12);t.torna([(.10*s,.4*s),(.08*s,.75*s),(.24*s,.85*s),(.05*s,.88*s)],x,y,10);g['su',p].torna([(.65*s,.43*s),(.02,.44*s)],x,y,12)
def osm(x,y,z,g,i=0,k=0,b=1.70,sakalli=False,yk=False):   # kavuklu, kaftanlı
    n0=len(OB);insan(x,y,z,g,('keten','kirmk','yesil2','lacivert','sarr','mor2')[i%6],90+i%6,(((.15,-.5),(.1,-.5)),((.5,-.2),(.5,-.2)),((.55,.0),(.1,-.5)))[k%3],b,0,.07,.98);sac_ac(x,y,z,g,b,n0)
    if yk:yuzc(x,y,z,g,b)
    t=L();t.torna([(b*.052,b*.945),(b*.082,b*.965),(b*.088,b*.99),(b*.070,b*1.02),(b*.045,b*1.045),(b*.03,b*1.07),(.004,b*1.075)],0,b*.004,16,lambda a,q:1+.03*sin(9*a+q*40));t.tasi(x,y,z,g).ob('keten',90+i%6,False)
    if sakalli:t=L();kapsul(t,(0,-b*.036,b*.872),(0,-b*.058,b*.79),b*.040,b*.016,14);[tel(t,[(s*b*.050,-b*.006,b*.915),(s*b*.044,-b*.030,b*.890),(s*b*.018,-b*.046,b*.872)],b*.013,b*.018,8) for s in(-1,1)];[kapsul(t,(s*b*.003,-b*.056,b*.9005),(s*b*.022,-b*.050,b*.893),b*.0065,b*.004,7) for s in(-1,1)];t.tasi(x,y,z,g).ob('sakal',99,False)
def yuzc(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.032)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98)
def sac_ac(x,y,z,g,b,n0):
    import bmesh
    for o in OB[n0:]:
        if o.data.materials[0]!=M['sac']:continue
        bm=bmesh.new();bm.from_mesh(o.data);c,s=cos(g),sin(g);bmesh.ops.delete(bm,geom=[v for v in bm.verts if -(v.co.x-x)*s+(v.co.y-y)*c<b*.020 and v.co.z-z<b*.950],context='VERTS');bm.to_mesh(o.data);bm.free()
# --- kent
def hz(x,y):d=math.hypot(x/1.15,y-5);return -2.4-20*ss((d-78)/170)+1.*gn(x*.01,y*.01,3)*ss((d-90)/50)
def arazi():
    X=[-1500+i*60 for i in range(17)]+[-480+i*16 for i in range(61)]+[540+i*60 for i in range(17)];Y=[-700+i*40 for i in range(9)]+[-340+i*16 for i in range(46)]+[400+i*70 for i in range(30)];v=[(x,y,hz(x,y)) for y in Y for x in X];nx=len(X);A=([],[])
    for j in range(len(Y)-1):
        for i in range(nx-1):q=(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i);x=sum(v[k][0] for k in q)/4;y=sum(v[k][1] for k in q)/4;A[1 if math.hypot(x,y)<330 else 0].append(q)
    [ob('ar',v,q,m,4,False) for q,m in zip(A,('ova25','sokk'))];daglar(-24)
    v=[];[v.extend([(x,560+40*sin(x*.006),-19),(x,600+40*sin(x*.006),-19)]) for x in range(-1500,1560,40)];ob('nh',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(76)],'su',8)
def kirma(t,x0,x1,y0,y1,z,h,ad=.9):
    m=(y0+y1)/2;k=min((y1-y0)/2,(x1-x0)/2-.3);a,b=x0+k,x1-k
    for p,q,n in(((x0,y0,x1,y0),(a,m,b,m),(x1-x0)),((x1,y1,x0,y1),(b,m,a,m),(x1-x0)),((x1,y0,x1,y1),(b,m,b,m+.01),(y1-y0)),((x0,y1,x0,y0),(a,m+.01,a,m),(y1-y0))):egim(t,p,q,z,z+h,int(n/ad))
def ev25(x,y,i,g):   # Osmanlı evi
    r=random.Random(i);w,d,h=r.uniform(4,6.4),r.uniform(3.6,5.4),r.choice((5.6,6.2,8.4));z=hz(x,y);p=100+3*(i%45);t=L();t.kutu(-w,w,-d,d,-5,2.6);t.tasi(x,y,z,g).ob('kef2',p);t=L();t.kutu(-w-.5,w+.5,-d-.6,d,2.6,h);t.tasi(x,y,z,g).ob(('evb','evp','evs','evm','evb')[i%5],p+1);k=L();a=L()
    n=int(2*w/2.1)
    for e in range(n):
        X=-w+(e+.5)*2*w/n
        for zz_ in((3.4,) if h<7 else (3.4,6.1)):k.kutu(X-.42,X+.42,-d-.66,-d-.5,zz_,zz_+1.5);k.kutu(X-.42,X+.42,d-.02,d+.05,zz_,zz_+1.5)
    k.kutu(-.7,.7,-d-.05,-d+.1,0,2.2);[a.kutu(-w-.55,w+.55,-d-.66,-d-.5,q,q+.18) for q in(2.6,h-.2)];k.tasi(x,y,z,g).ob('ahs2',p+1);a.tasi(x,y,z,g).ob('ahs',p);t=L();kirma(t,-w-1.3,w+1.3,-d-1.5,d+.9,h,2.1);t.tasi(x,y,z,g).ob('kiremit',p+2)
def apt_(x,y,i,g):
    r=random.Random(i);w,d,kt=r.uniform(6,10),r.uniform(5,7.5),r.choice((3,4,4,5));h=3.1*kt+.5;z=hz(x,y);p=100+3*(i%45);t=L();t.kutu(-w,w,-d,d,-6,h);t.tasi(x,y,z,g).ob(('apt','apt2','evb','evs','apt')[i%5],p);k=L();b=L()
    for q in range(kt):
        for yy in(-d,d):[k.kutu(X-.8,X+.8,yy-.05,yy+.05,1.+q*3.1,2.5+q*3.1) for X in(-w+1.7+e*2.9 for e in range(int((2*w-1.4)/2.9)))]
        [k.kutu(s*w-.05,s*w+.05,Y_-.7,Y_+.7,1.+q*3.1,2.5+q*3.1) for s in(-1,1) for Y_ in(-d*.5,d*.5)]
        if q:b.kutu(-w*.35,w*.35,-d-1.1,-d,q*3.1,q*3.1+.9)
    k.tasi(x,y,z,g).ob('cam25',p+1);b.tasi(x,y,z,g).ob('beyaz',p+1);t=L();kirma(t,-w-.6,w+.6,-d-.6,d+.6,h,2.2,1.2);t.tasi(x,y,z,g).ob('kiremit',p+2)
def eskicami(x,y,z,p,s=1.):   # yakındaki eski cami: dokuz kubbe
    T().kutu(x-24*s,x+24*s,y-24*s,y+24*s,z-6,z+13*s).ob('kef',p);t=T();[kubbe(t,x+a*15.5*s,y+b*15.5*s,z+13.4*s,7.*s,18,.8) for a in(-1,0,1) for b in(-1,0,1)];t.ob('kursun',p+1);g=G();minare(g,x-22*s,y-25*s,p+2,-8);g.koy(0,0,z-22)
def genis():
    r=random.Random(12);arazi();selimiye();n=0
    T().kutu(-64,64,-70,72,-5,-1.9).ob('kef2',10);t=T();[t.kutu(*a,-1.9,1.2) for a in((-64,64,-70,-69),(-64,-63,-69,71),(63,64,-69,71),(-64,64,71,72))];t.ob('kef',11);T().kutu(-63,63,-69,71,-1.95,-1.86).ob('cim25' if not ESKI else 'santi',12);t=T();[t.kutu(*a,-1.86,-1.82) for a in((-5,5,-69,-45),(-36,-30,-69,71),(30,36,-69,71),(-63,-36.02,-56,-50),(-29.98,-5.02,-56,-50),(5.02,29.98,-56,-50),(36.02,63,-56,-50))];t.ob('mrm2',13)
    # arasta ve medreseler
    t=T();q=T();t.kutu(-72,-65,-66,68,-10,2.6);[kubbe(q,-68.5,-62+e*8,2.5,3.1,14,.8) for e in range(17)]
    for s in(-1,1):t.kutu(*sorted((s*40,s*62)),50,70,-6,3.4);[kubbe(q,s*(43+e*5.3),54+k*12,3.3,2.4,12,.85) for e in range(4) for k in(0,1)]
    t.ob('kef',14);q.ob('kursun',15)
    eskicami(-128,-96,hz(-128,-96),16,.9);eskicami(150,-150,hz(150,-150),16,.7) if 0 else None
    for y in range(-330,330,23 if not ESKI else 17):
        for x in range(-330,340,25 if not ESKI else 17):
            X,Yy=x+r.uniform(-3,3),y+r.uniform(-2.5,2.5);n+=1
            if abs(X)<80 and -84<Yy<84 or math.hypot(X,Yy)>330 or math.hypot(X+128,Yy+96)<42 or r.random()<.14 or X>-20 and Yy<-90 and abs(X-20)<24:continue
            if -160<X<-20 and -330<Yy<-240:pass
            (ev25 if ESKI else apt_)(X,Yy,n,r.choice((0,pi/2,pi,.12,-.1)))
    agac([(x,y,(-1.9 if abs(x)<63 and abs(y)<69 else hz(x,y)),r.uniform(5,9)) for x,y in((r.uniform(-300,300),r.uniform(-310,300)) for _ in range(330)) if (abs(x)>74 or abs(y)>84 or (38<abs(x)<61 and -66<y<46))])
    t=T();t.kutu(4,16,-330,-72,-30,-2.) if 0 else None
    for i in range(60):x,y=(r.uniform(-5,5),r.uniform(-68,-46)) if i%2 else (r.choice((-33,33))+r.uniform(-2,2),r.uniform(-64,66));(osm(x,y,-1.82,r.random()*6.3,i,r.randrange(3)) if ESKI else bb.turist(x,y,-1.82,i,r.random()*6.3))
    if not ESKI:
        v=[];[v.extend([(20-8,y,hz(20,y)+.25),(20+8,y,hz(20,y)+.25)]) for y in range(-330,-80,8)];ob('yo',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(31)],'asf',17)
        for i in range(16):y=-320+i*15;x=20+(-3.5 if i%2 else 3.5);z=hz(x,y)+.3;m=('kirmk','beyaz','lacivert','sarr')[i%4];T().kutu(x-.9,x+.9,y-2.1,y+2.1,z+.3,z+.95).ob(m,18);T().kutu(x-.75,x+.75,y-1.1,y+1.3,z+.95,z+1.5).ob('cam25',18)
YS_=lambda u:((-210+144*u,-330+216*u,170-104*u),(-10+9*u,10-2*u,14+5*u),34)
G0=dict(gunes=(-.62,-.50,.60),guc=4.0,gg=.88)
if ad in('VS','GS','US'):
    p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);genis()
    bitir(dict(mer=(0,0,0),kubbe=(0,CY,44),min=(-28.6,1,66),avlu=(0,-24,3)),**G0,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad in('K0','K1','K2','K3','K4'):
    kam((-34,-46,48),(.5,20,14.5),36,20000);v=int(ad[1]);arazi();r=random.Random(4);T().kutu(-64,64,-70,72,-5,-.05).ob('santi',10)
    t=T();W=26;D=44   # alçak dış duvar
    for a in((-W,W,0,2.2),(-W,W,D-2.2,D),(-W,-W+2.2,2.2,D-2.2),(W-2.2,W,2.2,D-2.2)):
        lx,ly=a[1]-a[0],a[3]-a[2];n=int(max(lx,ly)/2.2)
        for z in(0,.8,1.6,2.4):
            for q in range(n):u,w=q/n,(q+1)/n;tirtik(t,a[0]+(lx*u if lx>ly else 0)+.02,(a[0]+lx*w if lx>ly else a[1])-.02,a[2]+(0 if lx>ly else ly*u)+.02,(a[3] if lx>ly else a[2]+ly*w)-.02,z,z+.78,r,.03)
    t.ob('kef',20);T().kutu(-W+2,W-2,2,D-2,-.1,.06).ob('mrm2',21)
    for x,y in((-28.6,1.),(28.6,1.),(-28.6,43.),(28.6,43.)):t=T();t.kutu(x-3,x+3,y-3,y+3,0,5.5);t.ob('kef3',22)
    if v>=1:ayaklar(list(range(40,48)))
    if v>=2:
        for i in range(8):t=T();a,b=PA[i],PA[i]+pi/4;kemr(t,a,b,15.8,18.4,16.2,26.);t.ob('kef3' if i%2 else 'kef',50+i)
        T().torna([(15.7,25.98),(18.6,25.98),(18.6,27.),(15.7,27.)],0,CY,64,kapak=False).ob('kef3',58) if 0 else None
    if v>=3:
        t=T();rev(t,[(15.8,26.02),(17.9,26.02),(17.9,28.6),(15.8,28.6)],0,2*pi,0,CY,64,False);t.ob('kef',60);t=T();[(lambda w:(w.kutu(-.6,.6,-1.2,1.2,26.4,28.2),w.tasi(17.,0,0,0)))(L()) for _ in()];
        for q in range(24):a=2*pi*(q+.5)/24;w=L();w.kutu(-.6,.6,-1.15,1.15,26.5,28.2);w.tasi(16.85*cos(a),CY+16.85*sin(a),0,a+pi/2);w.ob('cam25',60)
        t=T();kubbe_kab(t,0,2*pi,64,15.9,16.8);t.ob('kursun',60,False);t=T();alem(t,0,CY,43.3,1.7);t.ob('yald',60)
    if v>=4:
        for i,a in enumerate(PA):x,y=19.6*cos(a),CY+19.6*sin(a);t=T();t.torna([(1.9,0.05),(1.9,30.2),(2.2,30.5),(2.2,31.1)],x,y,8);t.ob('kef3',61+i);t=T();t.torna([(2.1,31.1),(1.95,32),(1.4,33.2),(.5,34.1),(.05,34.6)],x,y,8);t.ob('kursun',61+i);t=T();alem(t,x,y,34.4,.7);t.ob('yald',61+i)
    for i in range(70):
        a=r.random()*6.28;x,y=r.uniform(-44,44),r.uniform(-22,60)
        if (abs(x)<27 and -1<y<45) and not(abs(x)<13 and 9<y<35):continue
        osm(x,y,0,r.random()*6.3,i,r.randrange(3))
    t=T();[tirtik(t,x-w,x+w,y-w*.6,y+w*.6,z,z+.8,r,.04) for x,y,z,w in((r.uniform(-46,46),r.uniform(-26,-6),r.choice((0,0,.8)),r.uniform(.6,1.1)) for _ in range(90))];t.ob('kef',23);t=T();[kapsul(t,(x-3,y,.3+.4*k),(x+3,y+.3,.3+.4*k),.22,.22,8) for x,y in((-38,12),(-38,16),(37,20),(36,30)) for k in range(3)];t.ob('ahs',24)
    for x,y in((-36,-12),(34,-9)):   # ahşap vinç
        t=T();[kapsul(t,(x+a,y+b,0),(x,y,17),.22,.16,8) for a,b in((-3,-2.4),(3,-2.4),(0,3.4))];kapsul(t,(x,y,16),(x+(5 if x<0 else -5),y+4,20),.2,.14,8);t.ob('ahs',25);t=T();kapsul(t,(x+(5 if x<0 else -5),y+4,20),(x+(5 if x<0 else -5),y+4,7),.05,.05,5);t.ob('halat',25);T().kutu(x+(5 if x<0 else -5)-1,x+(5 if x<0 else -5)+1,y+3.4,y+4.6,5.9,7).ob('kef3',26)
    for i in range(120):x,y=r.uniform(-190,190),r.uniform(80,260);(ev25(x,y,i,r.choice((0,pi/2,pi))) if True else 0)
    bitir(dict(ayak=(RP*cos(PA[4]),CY+RP*sin(PA[4]),9),kemer=(0,CY-17,23),kubbe=(-4,CY-8,40),kule=(19.6*cos(PA[5]),CY+19.6*sin(PA[5]),31),orta=(0,CY,16)),**G0)
elif ad in('KT','KC'):
    kam((-9,-86,31),(0,20,19.),57,20000);arazi();T().kutu(-64,64,-70,72,-5,-1.9).ob('santi',10);selimiye(False);r=random.Random(8)
    if KESIK:ic();[osm(x,y,-1.9,pi+r.uniform(-.6,.6),i,i%3) for i,(x,y) in enumerate(((-12,-9),(-9,-11),(6,-8),(14,-12),(20,-7)))]
    else:[osm(r.uniform(-22,22),r.uniform(-20,-2),-1.9,r.random()*6.3,i,i%3) for i in range(26)]
    for i in range(110):x,y=r.uniform(-220,220),r.uniform(84,260);ev25(x,y,i,r.choice((0,pi/2,pi)))
    bitir(dict(tepe=(0,YC,42.25),dip=(0,YC,0.),mah=(0,21.5,2.8),kubbe=(0,34,36),ayak=(RP*cos(PA[1]),CY+RP*sin(PA[1]),8),mihrap=(0,46,4),orta=(0,22,16),min=(-28.6,43,48),yan=(-16.6,YC,0)),gunes=(-.42,-.72,.60),guc=4.1,gg=1.0)
elif ad=='MF':   # müezzin mahfili
    kam((-4.6,-9.2,2.5),(.1,0,1.75),38,300);g=G();g['hali',5].kutu(-60,60,-30,24,-.3,0);[g['hali_',5].kutu(-30,30,-8+q*1.3,-7.93+q*1.3,0,.012) for q in range(24)];mahfil(g,0,0,40);[g['mrm',41].torna([(2.1,0),(2.1,.8),(1.7,1.1),(1.68,14)],x,y,26,lambda q,z:1+.03*abs(sin(8*q))) for x,y in((-9.5,13),(9.5,13))]
    g['siva25',42].kutu(-60,60,24,24.6,0,46);[g['camy',43].kutu(x-.9,x+.9,23.9,24.1,z,z+2.9) for x in(-16,-11,-5.5,5.5,11,16) for z in(1.6,6.2,10.8)];[g['turk' if z<5 else 'kirmk',42].kutu(x-1.25,x+1.25,23.94,24.05,z-.35,z+3.3) for x in(-16,-11,-5.5,5.5,11,16) for z in(1.6,6.2,10.8)];g['turk',42].kutu(-3.4,3.4,23.9,24.1,0,7);g['mrm',44].kutu(-1.6,1.6,23.7,24.,0,7.6);g['islik',44].kutu(-.85,.85,23.6,23.8,0,3.4)
    P=[(6.5*cos(q*pi/20),3+6.5*sin(q*pi/20),5.4) for q in range(41)];tel(g['yald',45],P,.045,.045,6);[g['camy',45].torna([(.06,5.35),(.11,5.5),(.06,5.65)],P[q][0],P[q][1],8) for q in range(40)];[kapsul(g['islik',45],P[q],(P[q][0]*.6,3+(P[q][1]-3)*.6,18),.012,.012,4) for q in range(0,40,5)];g.koy()
    for i,(x,y,a,k) in enumerate(((-4.6,2.4,2.4,1),(4.5,-1.4,-1.5,0),(5.6,3.4,-2.2,1),(-5.4,5.5,2.8,0),(-1.0,8,3.1,1),(2.2,9,3.1,1))):osm(x,y,0,a,i,k,yk=True)
    osm(-1.2,.3,3.15,.2,0,1,yk=True);osm(1.1,.6,3.15,-.2,4,1,yk=True);isik((0,-2,8),260,1.2,(1,.88,.66))
    bitir(dict(mah=(0,-3.1,3.6),hav=(0,-.6,.5),sut=(-2.95,-2.95,1.4),lale=(2.95,-3.1,1.5)),gunes=(-.45,-.75,.60),guc=2.7,gg=1.05)
elif ad=='TL':   # ters lale kabartması
    kam((-.30,-2.0,1.36),(0,0,1.28),56,100);k=K(.42,1.25,520);k.pol([(0,0),(.42,0),(.42,1.25),(0,1.25)],.0,0,.01);[k.oyuk(P,.004,.006) for P in(((.03,.03),(.39,.03),(.39,1.22),(.03,1.22),(.03,.03)),)]
    x=.21;k.yol([(x,1.10),(x+.010,1.0),(x-.004,.90),(x,.80)],.013,.012,.016);0 and k.pol([(x-.085,.72),(x-.105,.60),(x-.085,.47),(x-.035,.36),(x-.055,.50),(x-.045,.62),(x-.02,.72)],.022,1,.022);k.pol([(x-.03,.815),(x-.085,.77),(x-.112,.68),(x-.105,.58),(x-.125,.46),(x-.065,.55),(x-.04,.52),(x,.42),(x+.04,.52),(x+.065,.55),(x+.125,.46),(x+.105,.58),(x+.112,.68),(x+.085,.77),(x+.03,.815)],.030,1,.04);[k.oyuk([(x+s*.03,.80),(x+s*.052,.68),(x+s*.05,.545)],.004,.012) for s in(-1,1)];0 and k.pol([(x+.085,.72),(x+.105,.60),(x+.085,.47),(x+.035,.36),(x+.055,.50),(x+.045,.62),(x+.02,.72)],.022,1,.022);0 and k.pol([(x-.04,.735),(x-.055,.60),(x,.33),(x+.055,.60),(x+.04,.735)],.030,1,.03)
    for s in(-1,1):k.pol([(x+s*.004,1.07),(x+s*.06,1.04),(x+s*.13,.93),(x+s*.145,.83),(x+s*.09,.92),(x+s*.03,1.0)],.014,1,.02)
    k.oyuk([(x,.76),(x,.50)],.003,.006);k.elips(x,1.13,.035,.022,.018,1);k.ob({0:'mrm',1:'mrm'},40,0,0,.65,0,.34,.0004);T().kutu(-.24,.24,-.02,.40,0,.62).kutu(-.24,.24,-.02,.40,1.92,2.1).kutu(-.30,.30,-.08,.46,2.09,2.5).ob('mrm',41);T().kutu(-3,3,-.12,.5,2.5,2.9).ob('kirmk',42);T().kutu(-3,3,-.16,.5,2.9,3.).ob('yald',42)
    for q in(-1.5,1.5):T().torna([(.17,0),(.12,.2),(.11,2.1),(.24,2.5)],q,.15,20).ob('mrm',43)
    T().kutu(-20,20,-20,20,-.2,0).ob('hali',5);T().kutu(-20,20,13,13.4,0,9).ob('siva25',44);[T().kutu(q-.9,q+.9,12.9,13.1,1.2,4.2).ob('camy',45) for q in(-7,-3.4,3.4,7)];[T().kutu(q-1.2,q+1.2,12.95,13.05,.8,4.6).ob('turk',44) for q in(-7,-3.4,3.4,7)]
    bitir(dict(lale=(0,-.03,1.2),uc=(0,-.03,1.0)),gunes=(-.80,-.45,.42),guc=3.4,gg=.80)
elif ad in('MK','MN'):   # minare gövdesi ve üç merdiven
    kam((-3.,-19.5,42.5),(0,0,36.9),44,20000);arazi();r=random.Random(3)
    for i in range(230):x,y=r.uniform(-240,240),r.uniform(20,330);ev25(x,y,i,r.choice((0,pi/2,pi)))
    R=2.6;Z0,Z1=27.,44.;g=G()
    rev(g['kef3',20],[(R-.38,Z0-30),(R,Z0-30),(R,Z1+.5),(R-.38,Z1+.5)],rad(-8),rad(188),0,0,30);rev(g['kef3',30],[(R-.38,Z0),(R,Z0),(R,Z1),(R-.38,Z1)],rad(188),rad(352),0,0,26);rev(g['kef3',21],[(.01,Z0-30),(R,Z0-30),(R,Z0),(.01,Z0)],0,2*pi,0,0,40,False)
    [rev(g['kef2',20 if s else 30],[(R-.02,z),(R+.06,z),(R+.06,z+.10),(R-.02,z+.10)],*((rad(-8),rad(188)) if s else (rad(188),rad(352))),0,0,26) for z in(28.6+q*2.2 for q in range(7)) for s in(0,1)]
    t=g['mrm',20];t.torna([(R,Z1),(R*1.28,Z1+1.3),(R*1.55,Z1+2.2),(R*1.55,Z1+2.4)],0,0,30);t.torna([(R*1.55,Z1+2.4),(R*1.55,Z1+3.6),(R*1.48,Z1+3.6),(R*1.48,Z1+2.4)],0,0,30);g['kef3',20].torna([(R*.9,Z1+2.4),(R*.88,Z1+12)],0,0,26)
    if ad=='MN':
        g['kef2',40].torna([(.36,Z0),(.36,Z1+.4)],0,0,18);H=6.6;n=30   # her kol 6,6 m'de bir tur
        for k,m in enumerate(('merd1','merd2','merd3')):
            q=0
            while True:
                z=Z0-H+q*H/n;a=2*pi*(q/n+k/3)
                if z>Z1-.1:break
                if z>=Z0-.05:rev(g[m,41+k],[(.34,z-.16),(R-.40,z-.16),(R-.40,z+.06),(.34,z+.06)],a,a+2*pi/n*1.12,0,0,2)
                q+=1
    g.koy(on=ad=='MK')
    if ad=='MN':
        for k,(zz_,m) in enumerate(((34.7,3),(36.9,0),(39.1,4))):   # ön yüzden geçen basamak
            H=6.6;a0=rad(262);q=(a0/(2*pi)-k/3)%1;z=Z0-H+q*H
            while z<zz_-1.6:z+=H
            osm(1.45*cos(a0+.06),1.45*sin(a0+.06),z+.10+H*.01,-1.45,m,0,1.52,yk=True)
    bitir(dict(m1=(1.2,-1.2,30.6),m2=(1.2,-1.2,32.8),m3=(1.2,-1.2,35.),ser=(0,-3.6,45.6),orta=(0,0,36)),gunes=(-.42,-.78,.50),guc=3.9,gg=1.0)
elif ad=='SN':   # Sinan şantiyede
    kam((-1.6,-5.6,1.75),(.35,0,1.45),56,20000);arazi();T().kutu(-64,64,-70,72,-5,-.0).ob('santi',10);r=random.Random(3)
    for i,a in enumerate(PA):x,y=RP*cos(a),62+RP*sin(a);h=(9,12,15.6,15.6,13,10,6,7)[i];t=T();t.torna([(2.1,0),(2.1,.8),(1.8,1.1),(1.75,h)],x,y,12);t.ob('kef3',40+i);t=T();[kapsul(t,(x+e*2.8,y+f*2.8,0),(x+e*2.8,y+f*2.8,h+2.5),.11,.10,6) for e in(-1,1) for f in(-1,1)];[t.kutu(x-3,x+3,y-3,y-2.6,z,z+.14) for z in range(3,int(h+2),3)];t.ob('ahs',50)
    t=T();[kapsul(t,(-13+a,34+b,0),(-13,34,18),.24,.16,8) for a,b in((-3,-2.4),(3,-2.4),(0,3.4))];kapsul(t,(-13,34,17),(-7,34,20),.2,.14,8);t.ob('ahs',51);t=T();kapsul(t,(-7,34,20),(-7,34,11),.05,.05,5);t.ob('halat',51);T().kutu(-8.2,-5.8,33.4,34.6,9.8,11).ob('kef3',52)
    t=T();[tirtik(t,x-w,x+w,y-w*.6,y+w*.6,z,z+.8,r,.04) for x,y,z,w in((r.uniform(-26,26),r.uniform(16,38),r.choice((0,.8)),r.uniform(.6,1.1)) for _ in range(80))];t.ob('kef',53)
    [osm(r.uniform(-16,16),r.uniform(9,40),0,r.random()*6.3,i,i%3) for i in range(34)]
    t=T();t.kutu(-.95,1.75,-.45,.45,.88,.96);[t.kutu(x,x+.09,y,y+.09,0,.88) for x in(-.9,1.6) for y in(-.4,.3)];t.ob('ahs',60);T().kutu(-.55,.55,-.38,.36,.962,.972).ob('kagt',61);t=T()   # plan çizimi: sekizgen, kare
    pl=[(.24*cos(a),.24*sin(a)*.95) for a in PA];[t.kutu(x-.022,x+.022,y-.022,y+.022,.973,.978) for x,y in pl];[kapsul(t,(.235*cos(q*pi/20),.235*sin(q*pi/20)*.95,.975),(.235*cos((q+1)*pi/20),.235*sin((q+1)*pi/20)*.95,.975),.004,.004,4) for q in range(40)];[kapsul(t,(*a,.975),(*b,.975),.006,.006,4) for a,b in(((-.45,-.32),(.45,-.32)),((.45,-.32),(.45,.31)),((.45,.31),(-.45,.31)),((-.45,.31),(-.45,-.32)))];t.ob('kirmk',62)
    # küçük ahşap maket
    x0,y0=1.18,-.02;t=T();t.kutu(x0-.34,x0+.34,y0-.27,y0+.27,.96,1.10);[t.torna([(.024,1.10),(.024,1.30),(.002,1.34)],x0+.225*cos(a),y0+.225*sin(a),8) for a in PA];[t.torna([(.022,.96),(.018,1.62),(.001,1.72)],x0+e*.36,y0+f*.27,8) for e in(-1,1) for f in(-1,1)];t.torna([(.215,1.10),(.215,1.24)],x0,y0,24);t.ob('ahs2',63);t=T();kubbe(t,x0,y0,1.24,.205,24,.9);t.ob('ahs',63,False)
    osm(.05,.75,0,.10,2,1,1.70,True,True);osm(-1.55,.35,0,1.1,3,0,1.66,yk=True);osm(2.05,.95,0,-.8,4,2,1.68,yk=True)
    bitir(dict(sinan=(.05,.6,1.55),plan=(0,-.2,.98),maket=(1.18,-.2,1.35)),gunes=(-.45,-.70,.55),guc=4.0,gg=.95)
