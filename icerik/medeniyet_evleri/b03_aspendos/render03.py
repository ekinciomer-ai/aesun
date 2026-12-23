"""Bölüm 3 · Aspendos Tiyatrosu. V3 bugün uçuş, R3 bugün, S3 Selçuklu (MS 1220), U3 Roma (MS 170) - dördü aynı bitiş kamerası.
D3 seyirci gözünden Roma, F3 aynı kamera bugün gece opera, K3 yazıt ve iki kardeş. Seyirci -y, sahne binası +y, merkez (0,0)."""
from ortak import *
M['oturma']=mat('oturma',(.84,.76,.62),.95,o=.2);M['oturma2']=mat('oturma2',(.70,.62,.49),.95,o=.35);M['duvar']=mat('duvar',(.72,.60,.44),o=.5);M['bez']=mat('bez',(.95,.88,.72),.9,o=.2);M['bez2']=mat('bez2',(.72,.20,.13),.9,o=.2);M['cini']=mat('cini',(.10,.50,.58),.4,o=2);M['kizil']=mat('kizil',(.62,.12,.08),.8,o=1);M['badana']=mat('badana',(.93,.89,.80),.9,o=.4);M['perde']=mat('perde',(.50,.06,.08),.9);M['tarla']=mat('tarla',(.70,.62,.30),.95,o=.05);M['tarla2']=mat('tarla2',(.36,.47,.18),.95,o=.05)
karis('yamac',(.62,.55,.30),(.38,.45,.18),.06)
DON={'V3':0,'R3':0,'F3':0,'S3':1,'U3':2,'D3':2,'K3':2}[ad]   # 0 bugün, 1 Selçuklu, 2 Roma
RR=random.Random(303);R0=12.4;DY=.80;DZ=.45;N1=21;GEC=2.0;N=40;YW=15.0;HW=22.6;XW=24.0
def rz(i):return R0+i*DY+(GEC if i>=N1 else 0),i*DZ+(1.3 if i>=N1 else 0)
RT=rz(N)[0];ZT=rz(N)[1]
Aci=pi/2+.06
def halka(t,r0,r1,z0,z1,a0,a1,n):   # dolu halka dilimi; açı -y'den ölçülür
    for i in range(n):
        p,q=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n;k=len(t.v)
        for z in(z0,z1):t.v+=[(r0*sin(p),-r0*cos(p),z),(r0*sin(q),-r0*cos(q),z),(r1*sin(q),-r1*cos(q),z),(r1*sin(p),-r1*cos(p),z)]
        t.f+=[(k+4,k+5,k+6,k+7),(k,k+1,k+5,k+4),(k+2,k+3,k+7,k+6),(k+1,k+2,k+6,k+5),(k+3,k,k+4,k+7),(k+3,k+2,k+1,k)]
def cavea():
    t=T();m=T();r=random.Random(5);e=T()
    for i in range(N):
        R,z=rz(i);n=int(2*Aci*R/1.5);kn=10 if i<N1 else 21
        for k in range(n):
            u=(k+.5)/n;a0,a1=-Aci+2*Aci*k/n+.004/R,-Aci+2*Aci*(k+1)/n-.004/R;kama=abs((u*(kn-1))%1-.5)>.5-.42*(kn-1)/(2*Aci*R)
            if kama:halka(m,R,R+DY+.02,z-.6,z+DZ*.5,a0,a1,1);halka(m,R+DY*.5,R+DY+.02,z,z+DZ,a0,a1,1);continue
            if DON==0 and r.random()<.02:halka(e,R+.05,R+DY,z-.6,z+DZ-.12,a0,a1,1);continue
            d=r.uniform(-.05,.02) if DON==0 else 0;halka(t if r.random()>(.22 if DON==0 else .06) else e,R,R+DY+.03,z-.6,z+DZ+d,a0,a1,1)
    t.ob('oturma',10);m.ob('oturma2',11);e.ob('oturma2',10)
    t=T();R,z=rz(N1-1);halka(t,R+DY,R+DY+GEC,z-.3,z+DZ,-Aci,Aci,70);halka(t,R+DY+GEC-.35,R+DY+GEC+.02,z,rz(N1)[1]+.02,-Aci,Aci,70);halka(t,0,R0,-.5,.0,-pi,pi,60);halka(t,R0-.5,R0,0,.9,-Aci,Aci,50);t.ob('mermer',12)
    # üst galeri: kemerli revak
    t=T();n=59;W=3.6;H=5.0;halka(t,RT,RT+W,ZT-1.5,ZT+.35,-Aci,Aci,100);halka(t,RT+W-.5,RT+W,ZT,ZT+H+.6,-Aci,Aci,100);halka(t,RT+W-1.2,RT+W-.02,-6,ZT-1,-Aci,Aci,100);t.ob('duvar',13);t=T();c=T()
    for k in range(n):
        a=-Aci+2*Aci*(k+.5)/n;w=2*Aci*RT/n;yik=DON<2 and noise.noise(Vector((k*.35,3.3,DON)))>(.30 if DON==0 else .42)
        if yik:continue
        q=L();q.kutu(-w/2,-w/2+.42,0,.7,.35,H).kutu(w/2-.42,w/2,0,.7,.35,H);g=w/2-.42
        for i in range(8):
            u0,u1=pi*i/8,pi*(i+1)/8;j=len(q.v)
            for yy in(0,.7):q.v+=[(g*cos(u0),yy,H-1.55+g*sin(u0)),(g*cos(u1),yy,H-1.55+g*sin(u1)),(g*cos(u1),yy,H),(g*cos(u0),yy,H)]
            q.f+=[(j,j+1,j+2,j+3),(j,j+4,j+5,j+1),(j+7,j+6,j+5,j+4)]
        q.kutu(-w/2,w/2,-.1,.75,H,H+.55)
        q.v=[(x,-y,zz) for x,y,zz in q.v];q.tasi(RT*sin(a),-RT*cos(a),ZT,a);t.f+=[tuple(e2+len(t.v) for e2 in f) for f in q.f];t.v+=q.v
    t.ob('duvar',14)
    if DON==2:t=T();halka(t,RT-.3,RT+W+.4,ZT+H+.55,ZT+H+.8,-Aci,Aci,100);t.ob('kiremit',15)
    # yan duvarlar (parodos) ve dış payandalar
    t=T()
    for s in(-1,1):
        for i in range(0,N,2):
            R,z=rz(i);a=Aci;x,y=R*sin(a)*s,-R*cos(a);t.kutu(*sorted((x,x+s*(2*DY+(GEC if i==N1-1 else .02)))),y-.3,YW-6.5+.01*i,-1,z+1.4)
        t.kutu(*sorted((s*RT*.997,s*(RT+W))),-2,YW-6.2,-1,ZT+(H if DON==2 else 2.5))
    t.ob('duvar',16)
    t=T()
    for k in range(30):
        a=-Aci+2*Aci*k/29;q=L();q.kutu(-.6,.6,-.1,1.0,-6,ZT-1.2);q.v=[(x,-y,zz) for x,y,zz in q.v];q.tasi((RT+W)*sin(a),-(RT+W)*cos(a),0,a);t.f+=[tuple(e2+len(t.v) for e2 in f) for f in q.f];t.v+=q.v
    t.ob('duvar',17)
PX=[-20.6,-15.6,-10.6,-6.4,-2.6,2.6,6.4,10.6,15.6,20.6]   # 10 kaide, her birinde çift sütun
def alin(t,x0,x1,z,h,tip,y0=YW-1.95,y1=YW):   # küçük alınlık
    c=(x0+x1)/2;w=(x1-x0)/2
    P=[(-w,0),(w,0),(0,h)] if tip==0 else [(-w,0),(w,0)]+[(w*cos(pi*i/10),h*sin(pi*i/10)) for i in range(1,10)]
    n=len(t.v);m=len(P);t.v+=[(c+x,y0,z+zz) for x,zz in P]+[(c+x,y1,z+zz) for x,zz in P];t.f+=[tuple(n+i for i in range(m)),tuple(n+m+i for i in reversed(range(m)))]+[(n+i,n+(i+1)%m,n+m+(i+1)%m,n+m+i) for i in range(m)]
def sahne_bina():
    r=random.Random(9);z1=3.1;h1=5.0;e1=z1+h1;z2=e1+1.0+1.0;h2=4.5;e2=z2+h2
    mid=[(PX[i]+PX[i+1])/2 for i in range(9)]
    kap=[(x-(1.35 if abs(x)<.1 else .95),x+(1.35 if abs(x)<.1 else .95),1.4,1.4+(4.6 if abs(x)<.1 else 3.4)) for x in mid[::2]]
    nis1=[(x-.75,x+.75,3.5,6.4) for x in mid[1::2]]+[(s*22.6-.5,s*22.6+.5,3.5,6.2) for s in(-1,1)]
    nis2=[(x-.75,x+.75,z2+.7,z2+3.5) for x in mid];pen=[(x-.6,x+.6,16.4,18.2) for x in mid];dk=[(x-.45,x+.45,1.4-1.35,1.4-.35) for x in(-18,-9,0,9,18)]
    T().duvar(-XW,XW,0,HW,kap+nis1+nis2+pen,YW,YW+1.6).ob('duvar',20);t=T()
    for h in nis1+nis2:t.kutu(h[0],h[1],YW+.75,YW+1.5,h[2],h[3])
    t.ob('oturma2',21);t=T()
    for h in kap+pen:t.kutu(h[0],h[1],YW+1.3,YW+1.5,h[2],h[3])
    t.ob('koyu',22)
    t=T();f=T()   # bina gövdesi: arka duvar, yan kanatlar
    t.duvar(-XW-7,XW+7,-1,HW,[(-28+i*4.0,-26.6+i*4.0,zz,zz+2.2) for i in range(15) for zz in(3,9,15.5)],YW+7.5,YW+9)
    for s in(-1,1):
        t.kutu(*sorted((s*XW,s*(XW+7))),YW+.02,YW+7.5,-1,HW-.02);t.kutu(*sorted((s*XW,s*(XW+7))),YW-8.8,YW,-1,HW-3.5)
        for zz in(4.2,10.4):f.kutu(*sorted((s*(XW-.06),s*XW)),YW-5.2,YW-3.6,zz,zz+3)
    t.kutu(-XW,XW,YW+1.6,YW+7.5,HW-1.4,HW-.9).kutu(-XW-7.3,XW+7.3,YW-.1,YW+9.3,HW-.9,HW-.5) if DON else t.kutu(-XW,XW,YW+1.6,YW+7.5,5.6,6)
    t.ob('duvar',23);f.ob('koyu',22)
    T().kutu(-XW,XW,YW-6.8,YW,0,1.4).ob('ahsap' if DON else 'zemin',24);t=T()   # sahne
    if DON:
        for i in range(30):t.kutu(-XW+i*1.6,-XW+i*1.6+.05,YW-6.8,YW-.2,1.4,1.415)
        t.ob('koyu',24)
    t=T();[t.kutu(-XW+i*2.4+.05,-XW+i*2.4+2.35,YW-6.95,YW-6.8,.1,1.3) for i in range(20)];t.ob('mermer',25)
    # cephe düzeni
    pd=T();ent=T();hy=0
    for k,(z,h) in enumerate(((z1,h1),(z2,h2))):
        rs=.30 if k==0 else .25;kol=T()
        for j,x in enumerate(PX):
            if k==0:pd.kutu(x-1.05,x+1.05,YW-1.9,YW,1.4,z-.1).kutu(x-1.15,x+1.15,YW-2.0,YW+.01,z-.18,z).kutu(x-1.15,x+1.15,YW-2.0,YW+.01,1.39,1.65)
            else:pd.kutu(x-1.0,x+1.0,YW-1.8,YW,z-1.0,z) if DON==2 else None
            if DON==2:
                for s in(-.55,.55):
                    kol.torna([(rs*1.4,z),(rs*1.4,z+.14),(rs*1.1,z+.22),(rs*1.25,z+.32),(rs,z+.4),(rs*.86,z+h-.75),(rs*1.0,z+h-.72),(rs*1.15,z+h-.45),(rs*1.55,z+h-.12)],x+s,YW-1.2,14);kol.kutu(x+s-rs*1.6,x+s+rs*1.6,YW-1.2-rs*1.6,YW-1.2+rs*1.6,z+h-.12,z+h)
                ent.kutu(x-1.05,x+1.05,YW-1.75,YW,z+h,z+h+.6).kutu(x-1.25,x+1.25,YW-1.95,YW,z+h+.6,z+h+.8);[ent.kutu(x-1.0+q*.25,x-.87+q*.25,YW-1.86,YW-1.75,z+h+.48,z+h+.6) for q in range(8)]
            elif r.random()<.8:ent.kutu(x-.9,x+.9,YW-r.uniform(.55,1.0),YW+.03,z+h-.03,z+h+.56)   # kırık konsol
        kol.ob('bal',26+k,False)
        L0=[(-XW+.02,XW-.02)] if DON==2 else [(a,min(a+r.uniform(3,7),e-.4)) for a,e in((-23,-14),(-14,-5),(-5,3.5),(3.5,12),(12,18),(18.,24.4))]
        for a,b in L0:ent.kutu(a,min(b,XW-.02),YW-.32,YW+.01,z+h+.02,z+h+.5).kutu(a-.02,min(b,XW-.02)+.01,YW-.5,YW+.02,z+h+.49,z+h+.72)
    if DON==2:
        for j,x in enumerate(PX):
            if j not in(4,5):alin(ent,x-1.2,x+1.2,e2+.8,.95,j%2)
        for s in(-1,1):   # ortada iki kaideyi saran kırık alınlık
            a=len(ent.v);P=[(3.9,0),(1.3,0),(1.3,1.7)];ent.v+=[(s*x,YW-1.95,e2+.8+zz) for x,zz in P]+[(s*x,YW,e2+.8+zz) for x,zz in P];ent.f+=[(a,a+1,a+2),(a+3,a+5,a+4),(a,a+2,a+5,a+3),(a,a+3,a+4,a+1),(a+1,a+4,a+5,a+2)]
        ent.kutu(-1.3,1.3,YW-.5,YW,e2+.8,e2+2.9)
    pd.ob('mermer',28);ent.ob('mermer',29)
    for h in kap:   # kapı ve niş çerçeveleri
        t=T();[t.kutu(h[0]-d,h[0]-d+.16,YW-o,YW,h[2],h[3]+d).kutu(h[1]+d-.16,h[1]+d,YW-o,YW,h[2],h[3]+d).kutu(h[0]-d-.01,h[1]+d+.01,YW-o-.01,YW,h[3]+d-.16,h[3]+d+.01) for d,o in((.34,.12),(.18,.18))];t.ob('mermer',30)
    t=T()
    for j,h in enumerate(nis1+nis2):
        t.kutu(h[0]-.2,h[0],YW-.14,YW,h[2]-.2,h[3]+.05).kutu(h[1],h[1]+.2,YW-.14,YW,h[2]-.2,h[3]+.05).kutu(h[0]-.35,h[1]+.35,YW-.3,YW,h[3]+.05,h[3]+.22).kutu(h[0]-.3,h[1]+.3,YW-.3,YW,h[2]-.3,h[2]-.02)
        if DON or j%3:alin(t,h[0]-.35,h[1]+.35,h[3]+.22,.45,j%2,YW-.3)
    t.ob('mermer',31)
    if DON==2:
        for j,h in enumerate(nis1+nis2):figur((h[0]+h[1])/2,YW+.3,h[2],2.3,'heykel',32,0,True,((.5,-.1),(.9,0),(.2,.5))[j%3])
        t=T();[t.duvar(-XW,XW,0,.01,[],0,.01) for _ in range(0)]
    if DON==1:   # Selçuklu sarayı: badana üstüne kırmızı zikzak, çini kuşak, kemerli kapı
        w=T();k=T();c=T()
        for s,x0,x1 in((0,-XW+.3,XW-.3),):
            w.kutu(x0,x1,YW-.03,YW-.004,15.4,HW-1.2)
            n=48
            for zz in(15.8,19.0,20.4):
                for i in range(n):
                    a=x0+(x1-x0)*i/n;g=(x1-x0)/n;j=len(k.v);k.v+=[(a,YW-.06,zz),(a+g/2,YW-.06,zz+.75),(a+g/2,YW-.06,zz+1.05),(a,YW-.06,zz+.3),(a+g,YW-.06,zz),(a+g,YW-.06,zz+.3)];k.f+=[(j,j+1,j+2,j+3),(j+1,j+4,j+5,j+2)]
            c.kutu(x0,x1,YW-.08,YW-.03,14.7,15.35)
        for s in(-1,1):
            w.kutu(*sorted((s*(XW+.4),s*(XW+6.6))),YW-8.86,YW-8.81,2,HW-4)
            for zz in(3,6,9,12,15):
                for i in range(8):a=s*(XW+3.5)-3.1+i*.775;j=len(k.v);k.v+=[(a,YW-8.92,zz),(a+.3875,YW-8.92,zz+.6),(a+.3875,YW-8.92,zz+.95),(a,YW-8.92,zz+.35),(a+.775,YW-8.92,zz),(a+.775,YW-8.92,zz+.35)];k.f+=[(j,j+1,j+2,j+3),(j+1,j+4,j+5,j+2)]
        for h in pen:w.kutu(h[0]-.0,h[1],YW-.02,YW,h[2],h[2]+.01)
        w.ob('badana',33);k.ob('kizil',34);c.ob('cini',35);t=T();cati2(t,-XW-7,XW+7,YW-.2,YW+9.2,HW-.5,2.6,.9);t.ob('kiremit',36)
    if DON==2:   # eğimli ahşap sahne çatısı
        t=T();b=T();ya,yb=YW-8.3,YW;za,zb=HW-.6,HW-3.6;n=30
        for i in range(n):
            a=-XW+2*XW*i/n;j=len(t.v);g=2*XW/n-.05
            for dz in(0,.22):t.v+=[(a,ya,za+dz),(a+g,ya,za+dz),(a+g,yb,zb+dz),(a,yb,zb+dz)]
            t.f+=[(j,j+3,j+2,j+1),(j+4,j+5,j+6,j+7),(j,j+1,j+5,j+4)]
        for i in range(13):a=-XW+.4+i*(2*XW-.8)/12;kapsul(b,(a,ya+.1,za-.2),(a,yb,zb-.2),.17,.17,7)
        b.kutu(-XW,XW,ya-.15,ya+.2,za-.5,za-.1);b.kutu(-XW,XW,ya-.3,ya-.12,za-.35,za+.35);t.ob('ahsap',37);b.ob('koyu',37)
        t=T();cati2(t,-XW-7,XW+7,YW-.2,YW+9.2,HW-.5,2.6,.9);t.ob('kiremit',36)
def golgelik(ic=27.,A0=.50):   # 58 direk, halatlar, bez dilimler; arka orta dilim açık
    t=T();h=T();n=58;ZD=ZT+11.5;zi=ZT+5.0;b=T();b2=T()
    for k in range(n):
        a=-Aci+2*Aci*(k+.5)/n;R=RT+4.1;x,y=R*sin(a),-R*cos(a);kapsul(t,(x,y,ZT+2),(x,y,ZD),.17,.12,8);(kapsul(h,(x,y,ZD-.1),(ic*sin(a),-ic*cos(a),zi),.03,.03,5) if abs(a)>A0-.1 or k%3==0 else 0)
        if k<n-1:
            a1=a+2*Aci/n;am=(a+a1)/2
            if abs(am)<A0:continue
            q=b if k%4 else b2;m=8;j=len(q.v)
            for i in range(m+1):
                u=i/m;r_=R-.6+(ic-R+.6)*u;z=ZD-.3+(zi-ZD+.3)*u-1.5*sin(pi*u)*.7
                for aa,dz in((a+.004,0),(am,-.28),(a1-.004,0)):q.v.append((r_*sin(aa),-r_*cos(aa),z+dz))
            q.f+=[(j+3*i+c,j+3*i+c+1,j+3*i+c+4,j+3*i+c+3) for i in range(m) for c in(0,1)]
    for i in range(60):a,a1=-Aci+2*Aci*i/60,-Aci+2*Aci*(i+1)/60;kapsul(h,(ic*sin(a),-ic*cos(a),zi),(ic*sin(a1),-ic*cos(a1),zi),.07,.07,5)
    t.ob('ahsap',40);h.ob('ahsap',41);b.ob('bez',42,False);b2.ob('bez2',43,False)
def oturan(n,r,mods,yer=None,gece=False,rmin=0):
    P=[]
    for _ in range(n):
        i=r.randrange(rmin,N);a=r.uniform(-Aci+.05,Aci-.05);R,z=rz(i)
        if yer and not yer(R*sin(a),-R*cos(a)):continue
        P.append((R*sin(a)+.45*sin(a),-(R+.45)*cos(a),z+DZ,a))
    m=len(mods)
    for c in range(m):
        t=T();b=T();s=T()
        for x,y,z,a in P[c::m]:
            fx,fy=-sin(a),cos(a);t.torna([(.20,z),(.22,z+.12),(.17,z+.42),(.20,z+.58),(.07,z+.68)],x,y,9);kapsul(t,(x,y,z+.12),(x+fx*.42,y+fy*.42,z+.10),.16,.13,7);kapsul(t,(x+fx*.42,y+fy*.42,z+.08),(x+fx*.46,y+fy*.46,z-.36),.12,.12,7);b.torna([(.01,z+.66),(.09,z+.72),(.105,z+.82),(.08,z+.91),(.01,z+.94)],x,y,9);s.torna([(.10,z+.84),(.112,z+.88),(.08,z+.95),(.01,z+.97)],x-fx*.02,y-fy*.02,9)
        t.ob(mods[c],90+c%6,False);b.ob('ten',90+c%6,False);s.ob('sac',90+c%6,False)
def yuk(x,y):   # tepe: -y tarafında akropol yamacı
    R=math.hypot(x,y);n=noise.noise(Vector((x*.02,y*.02,2)));q=max(0,min(1,(-y+18)/40));h=(ZT-3+5*n)*q
    if R>70:h+=max(0,(-y-25))*.10*q
    if y<9 and R<RT+2.6:h=min(h,-1.2)
    if abs(x)<XW+8 and y>=8:h=-.4
    return h-.35
def arazi():
    X=sorted({-420+i*14 for i in range(61)}|{-110+i*3 for i in range(74)});Y=sorted({-230+i*8 for i in range(20)}|{-80+i*3 for i in range(60)}|{100+i*20 for i in range(60)})
    v=[(x,y,yuk(x,y)) for y in Y for x in X];nx=len(X);ob('arazi',v,[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Y)-1) for i in range(nx-1)],'yamac',6,False)
    r=random.Random(77);daglar(0)
    for i in range(80):
        x,y=r.uniform(-500,500),r.uniform(90,1150);w,d=r.uniform(35,90),r.uniform(35,100);t=L();t.v+=[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0)];t.f.append((0,1,2,3));t.tasi(x,y,-.25+.004*i,r.uniform(-.2,.2)).ob(r.choice(('tarla','tarla2')),1+i%4)
    P=[]
    for _ in range(1300):
        x,y=(r.uniform(-260,260),r.uniform(-150,420)) if _<900 else (r.uniform(-75,60),r.uniform(-86,-50))
        if math.hypot(x,y)<RT+12 or abs(x)<48 and 0<y<62 or (DON==0 and abs(x-10)<8 and y>20):continue
        P.append((x,y,yuk(x,y),r.uniform(2.5,7)))
    agac(P);t=T()
    for _ in range(500):x,y=r.uniform(-120,120),r.uniform(-120,60);s=r.uniform(.3,1.5);(tirtik(t,x,x+s*1.5,y,y+s,yuk(x,y)-.3,yuk(x,y)+s*.6,r,.1) if math.hypot(x,y)>RT+7 and not(abs(x)<34 and y>0) else 0)
    t.ob('kaya',7)
    # uzakta su kemeri (kuzey)
    t=T();r=random.Random(4);zk=15
    for i in range(46):
        x=-230+i*7.4;y=250+.10*x
        if DON<2 and noise.noise(Vector((i*.22,7,1)))>.12:t.kutu(x,x+1.7,y,y+3,-2,r.uniform(2,10));continue
        t.kutu(x,x+1.7,y,y+3,-2,zk).kutu(x,x+7.4,y,y+3,zk,zk+2.2)
        for q in range(8):
            u0,u1=pi*q/8,pi*(q+1)/8;k=len(t.v);g=2.85;c=x+4.55
            for yy in(y,y+3):t.v+=[(c+g*cos(u0),yy,zk-3+g*sin(u0)),(c+g*cos(u1),yy,zk-3+g*sin(u1)),(c+g*cos(u1),yy,zk),(c+g*cos(u0),yy,zk)]
            t.f+=[(k,k+1,k+2,k+3),(k,k+4,k+5,k+1)]
    for x in(-120,60):t.kutu(x,x+6,250+.1*x-1,255+.1*x,-2,zk+(12 if DON==2 else 7))
    t.ob('duvar',8)
    if DON==2:   # kent evleri
        r=random.Random(31);E=[]
        for _ in range(700):
            x,y=r.uniform(-150,150),r.uniform(-120,190);w,d,h=r.uniform(7,12),r.uniform(6,9),r.uniform(3.6,6.5)
            if math.hypot(x,y)<RT+17 or abs(x)<46 and -5<y<66 or any(abs(x-a)<13 and abs(y-b)<11 for a,b in E):continue
            E.append((x,y));ev(x,y,yuk(x,y),w,d,h,r.uniform(-.15,.15),50+len(E)%3*10,('siva','siva2')[len(E)%2])
def zemin_bina():
    T().kutu(-44,44,YW+9,64,-.5,-.02).ob('zemin' if DON else 'yer',2);t=T();r=random.Random(2);y=YW+9.4
    while y<62:
        x=-43
        while x<42:w=r.uniform(1.8,3.4);t.kutu(x+.04,x+w-.04,y+.04,y+1.7,-.05,.03) if r.random()>(.4 if DON==0 else .02) else None;x+=w
        y+=1.75
    t.ob('yer',2)
UP=lambda u:((44-62*u,-172+91*u,96-39*u),(6-6*u,30-24*u,2+4*u),33+1.5*u)
DP=lambda u:((-10+13*u,-37.5+7*u,18.6-3.2*u),(1-1*u,15,9.2+.4*u),19.5+4.5*u)
NK=dict(sahne=(0,YW-4,1.5),cephe=(0,YW,10),cati=(6,YW-6,HW-1.5),bina=(-27,YW-8.8,14),zikzak=(8,YW,19.5),cini=(-9,YW,15),mer=(0,YW-3,0),galeri=(-36,-32,ZT+4),dir=(-RT*.86,-RT*.5,ZT+9),bez=(-32,-18,ZT+8),sira=(-22,-22,rz(20)[1]),sira2=(16,-26,rz(22)[1]),sutun=(6.4,YW-1.2,6),heykel=(8.5,YW,11.5),orkestra=(0,0,0),kemer=(-100,240,14),yazit=(0,0,2.2),seyirci=(-9,-14,4))
G=dict(gunes=(-.60,-.50,.62),guc=4.2,gg=.85)
if ad!='K3':cavea();sahne_bina()
if ad in('V3','R3','S3','U3'):
    p,h,f=UP(0 if ad=='V3' else 1);kam(p,h,f);arazi();zemin_bina();r=random.Random(8)
    if DON==0:
        for i in range(150):
            j=r.randrange(N);a=r.uniform(-1.4,1.4);R,z=rz(j);bb.turist((R+.4)*sin(a),-(R+.4)*cos(a),z+DZ,i,a+pi+r.uniform(-.5,.5))
        for i in range(40):bb.turist(r.uniform(-9,9),r.uniform(-9,7),0,i,r.random()*6)
        for i in range(26):bb.turist(r.uniform(-40,40),r.uniform(30,55),0,i,r.random()*6)
    elif DON==1:
        for i in range(46):x,y=(r.uniform(-10,10),r.uniform(-9,7)) if i%3 else (r.uniform(-20,20),r.uniform(YW-6,YW-2.4));insan(x,y,0 if i%3 else 1.4,r.random()*6,('k3','kizil','k4','k1')[i%4],90+i%6,((.2,-.4),(.2,-.4)),1.68,0,.04,1.0)
        t=T();b=T()   # bahçe çadırları
        for x,y in((-6,-3),(6.5,-4)):t.torna([(2.6,0),(2.6,2.0),(2.9,2.0),(.05,4.2)],x,y,12);b.torna([(2.92,1.75),(2.95,2.1)],x,y,12)
        t.ob('badana',44);b.ob('kizil',45)
        for i in range(40):j=r.randrange(N);a=r.uniform(-1.4,1.4);R,z=rz(j);insan((R+.4)*sin(a),-(R+.4)*cos(a),z+DZ,a+pi,('k3','kizil','k4','k1')[i%4],90+i%6,((.2,-.4),(.2,-.4)),1.68,0,.04,1.0)
    else:
        golgelik();oturan(3600,r,('k1','k4','k2','k3','k1','siva2'))
        for i,(x,y,g) in enumerate(((-3,11,0),(-1,10.4,.3),(3.4,11.2,-.3),(6,10.6,0),(-8,11.4,.4))):figur(x,y,1.4,1.75,('k2','k1','k3','k4','k1')[i],90+i,g,False,((.9,.6),(.5,-.3))[i%2])
        for i in range(14):a=pi*i/14+.1;figur(6.5*cos(a),-1+6*sin(a)*.6,0,1.68,('k1','k4')[i%2],90+i%6,0,False,(.8,.8))
    bitir(NK,**G,YOL=UP if ad=='V3' and len(sys.argv)>4 else None)
elif ad in('D3','F3'):
    p,h,f=DP(1 if ad=='F3' else (0 if len(sys.argv)>4 else 1));kam(p,h,f);r=random.Random(18);arazi() if ad=='D3' else daglar(0)
    q=lambda x,y:math.dist((x,y),(3,-30.5))>4.6 and math.dist((x,y),(-10,-37.5))>3.2 and math.dist((x,y),(-4,-34))>3.4
    if ad=='D3':
        golgelik();oturan(2600,r,('k1','k4','k2','k3','k1','siva2'),q)
        for i,(x,y,g) in enumerate(((-3.2,10.6,.2),(-.6,9.6,-.2),(3.0,10.8,-.3),(7.2,10.2,-.1),(-8,10.8,.4),(12,11,.1))):figur(x,y,1.4,1.8,('k2','k1','k3','k4','k1','k2')[i],90+i,g,False,((.9,.6),(.5,-.3))[i%2])
        for i in range(15):a=pi*i/14;figur(7*cos(a),.5+5*sin(a)*.7,0,1.7,('k1','k4','k3')[i%3],90+i%6,0,False,(.8,.8))
        bitir(NK,**G,YOL=DP if len(sys.argv)>4 else None)
    else:   # bugün gece: opera
        oturan(2600,r,('k2','kot','k3','canta','beyaz','k4'),q);t=T()
        for s in(-1,1):   # ışık kuleleri
            for X in(s*17.5,):
                for a,b in((0,0),(1,0),(0,1),(1,1)):t.kutu(X+a-.06,X+a+.06,5.6+b-.06,5.6+b+.06,0,11)
                for z in range(11):t.kutu(X-.05,X+1.05,5.55,5.65,z+.9,z+1.0)
                for z in(8,9.2,10.4):
                    for a in range(3):T().kutu(X-.2+a*.5,X+.15+a*.5,5.9,6.4,z,z+.45).ob('canta',47)
        t.ob('celik',46)
        for i,x in enumerate((-15,-10.6,-5,0,5,10.6,15)):isik((x,YW-3.4,1.9),420,.25,((1,.45,.18),(1,.72,.38))[i%2]);isik((x,YW-2.6,10.),260,.3,((1,.55,.25),(.55,.45,1))[i%2])
        for s in(-1,1):isik((s*17,6.2,10),1500,.3,(1,.86,.62))
        isik((0,-6,9),900,2,(1,.80,.55));isik((-20,-20,24),2600,4,(.55,.66,1));isik((22,-20,24),2600,4,(.55,.66,1))
        T().kutu(-9,9,YW-6.4,YW-3,1.4,1.8).ob('perde',48)
        for i in range(26):x=-10+i*.8;figur(x,YW-3.6-.5*(i%2),1.8,1.72,('beyaz','k1')[i%2],90+i%6,0,False,(.4,.2))
        figur(-1.2,9.4,1.4,1.85,'perde',91,.2,False,(.9,.7));figur(1.4,9.6,1.4,1.85,'canta',92,-.3,False,(.8,.6))
        for i in range(30):a=pi*i/29;rr_=(7.6,5.4)[i%2];figur(rr_*cos(a),1.5-rr_*sin(a)*.55,0,1.35,'canta',90+i%6,pi*0+a-pi/2,False,(.7,.7))
        bitir(NK,gunes=(-.3,-.5,.8),guc=.22,gok=(.12,.18,.42),gg=.38)
elif ad=='K3':   # kapı üstündeki yazıt, iki kardeş ve mimar
    kam((-.5,-9.6,2.3),(0,0,3.75),38);r=random.Random(6);t=T()
    y=0
    for j in range(26):   # büyük taş blokları
        x=-8.0+(.0 if j%2 else -.9)
        while x<8:
            w=r.uniform(1.5,2.2);a,b=max(x,-8),min(x+w,8)
            if j*.62+.62<=3.45 and b>-1.55 and a<1.55:
                if a<-1.55:t.kutu(a+.012,-1.56,0,1,j*.62+.012,j*.62+.608)
                if b>1.55:t.kutu(1.56,b-.012,0,1,j*.62+.012,j*.62+.608)
            else:t.kutu(a+.012,b-.012,0+r.uniform(0,.02),1,j*.62+.012,j*.62+.608)
            x+=w
    t.ob('duvar',10);T().kutu(-1.56,1.56,.25,.35,0,3.46).ob('koyu',11);t=T()
    for d,o in((.42,.16),(.24,.24)):t.kutu(-1.5-d,-1.5-d+.2,-o,0,0,3.4+d).kutu(1.5+d-.2,1.5+d,-o,0,0,3.4+d).kutu(-1.51-d,1.51+d,-o-.01,0,3.4+d-.2,3.41+d)
    t.kutu(-2.9,2.9,-.2,0,4.1,5.85).kutu(-3.05,3.05,-.34,0,5.85,6.1).kutu(-3.05,3.05,-.30,0,3.95,4.1);t.ob('mermer',12)
    fo=bpy.data.fonts.load([q for q in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf') if os.path.exists(q)][0])
    for s_,z,b in(('ΖΗΝΩΝ ΘΕΟΔΩΡΟΥ',5.22,.46),('ΑΡΧΙΤΕΚΤΩΝ ΤΟΥ',4.76,.34),('ΘΕΑΤΡΟΥ',4.32,.34)):
        c=bpy.data.curves.new('y','FONT');c.font=fo;c.body=s_;c.size=b;c.align_x='CENTER';c.extrude=.012;c.materials.append(M['kizil']);o=bpy.data.objects.new('y',c);S.collection.objects.link(o);o.location=(0,-.215,z);o.rotation_euler=(pi/2,0,0);o.pass_index=13
    T().kutu(-14,14,-14,.1,-.3,0).ob('zemin',1);t=T();y=-13
    while y<-.2:
        x=-9
        while x<9:w=r.uniform(1.3,2.3);t.kutu(x+.02,x+w-.02,y+.02,y+1.08,0,.03);x+=w
        y+=1.1
    t.ob('yer',1)
    figur(-1.55,-2.0,.03,1.80,'k2',90,.45,False,(.55,-.2));figur(-.35,-2.2,.03,1.74,'k4',91,.0,False,(.3,.75));figur(1.45,-2.1,.03,1.77,'k3',92,-.45,False,(.8,.5),True)
    for i,(x,y) in enumerate(((-4.6,-1.4),(4.7,-1.6))):figur(x,y,.03,1.7,'k1',93+i,(.5,-.5)[i],False,(.3,.2))
    bitir(dict(yazit=(0,-.2,5.0),kardes1=(-1.45,-2.6,1.5),kardes2=(-.35,-2.2,1.5),zenon=(1.35,-2.7,1.5),orta=(0,-.3,2.4)),gunes=(-.50,-.62,.60),guc=4.0,gg=.95)
