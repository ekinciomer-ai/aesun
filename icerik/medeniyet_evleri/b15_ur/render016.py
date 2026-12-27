"""Bölüm 15 · Ur. VU/GU bugün geniş, UU MÖ 2000 geniş, ZU ziggurat MÖ 2000, ZB aynı kamera bugün, BU tuğla ve zift, SU dar sokak, EU ev (üst kat kimlik 30),
KU aynı ev üstü açık, MU zemin altı mezar kesiti. Geniş bakış +y; Fırat -x tarafında. Ölçek sıkıştırılmış; terasların üçü, tapınak ve ev içi temsilîdir."""
from ortak import *
import bugun as bb,numpy as np
for a,c in dict(kerpic=(.80,.64,.44),kerpic2=(.72,.55,.36),kerpic3=(.86,.72,.52),tugla=(.74,.47,.30),tugla2=(.66,.40,.26),zift=(.055,.05,.05),siva=(.90,.83,.68),dam=(.72,.58,.38),su=(.17,.40,.48),hasir=(.80,.64,.34),palmiye=(.26,.42,.14),kup=(.70,.40,.22),kup2=(.80,.56,.36),keten=(.93,.89,.78),keten2=(.84,.74,.56),bordo=(.58,.14,.10),lacivert=(.12,.24,.46),sari=(.88,.64,.18),yesil=(.30,.42,.22),toprakd=(.74,.60,.42),toprakk=(.58,.44,.30),kefen=(.86,.78,.62),araba=(.84,.84,.82),lastik=(.07,.07,.08),camk=(.12,.18,.24),asfalt=(.42,.41,.40),ekmek=(.72,.44,.18),bakir=(.72,.38,.18),esek=(.50,.44,.38),mavis=(.16,.34,.56)).items():M[a]=mat(a,c,.9,o=.8)
M['alev']=mat('alev',(1.,.62,.16),.6);karis('colU',(.84,.71,.50),(.75,.61,.41),.03);karis('colY',(.84,.71,.51),(.76,.62,.43),.2);karis('ovaU',(.50,.56,.26),(.70,.64,.36),.02);karis('sokakU',(.80,.67,.47),(.72,.58,.40),.06)
GU_=dict(gunes=(-.52,-.60,.60),guc=4.1,gg=.88)
KOL=(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.55,-.15),(.55,-.15)),((.8,-.55),(.8,-.55)),((.1,.75),(.1,-.5)),((.35,.42),(.35,.42)))
REN=('keten','bordo','keten2','lacivert','sari','yesil')
def sac_ac(x,y,z,g,b,n0):   # kadın ve çocukta saçın çeneyi kaplayan önünü aç
    import bmesh
    for o in OB[n0:]:
        if o.data.materials[0]!=M['sac']:continue
        bm=bmesh.new();bm.from_mesh(o.data);c,s=cos(g),sin(g);bmesh.ops.delete(bm,geom=[v for v in bm.verts if -(v.co.x-x)*s+(v.co.y-y)*c<b*.020 and v.co.z-z<b*.950],context='VERTS');bm.to_mesh(o.data);bm.free()
def yuz(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.032)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98);t=L();kapsul(t,(0,-b*.052,b*.925),(0,-b*.063,b*.904),.007,.013,7);t.tasi(x,y,z,g).ob('ten',98,False)
def kisi(x,y,z,g,i=0,k=0,b=1.62,e=0,yk=False):   # çift: üstü açık, saçaklı etekli erkek; tek: tek omuz sargılı kadın
    if yk and not e:yuz(x,y,z,g,b)
    if i%2:
        n0=len(OB);insan(x,y,z,g,REN[i%6],90+i%6,KOL[k],b,e,.06,.98);(sac_ac(x,y,z,g,b,n0) if not e else 0);t=L();t.torna([(b*.078,b*.76),(b*.080,b*.84),(b*.072,b*.93)],0,b*.026,14,lambda a,q:1 if sin(a)>-.35 else .55);(t.tasi(x,y,z,g).ob('sac',90+i%6) if not e else None)
    else:
        insan(x,y,z,g,'ten',90+i%6,KOL[k],b,e,.08,.10);t=L()
        for q in range(4):t.torna([(b*(.150-.010*q),b*(.17+.095*q)),(b*(.136-.010*q),b*(.27+.095*q))],0,0,26,lambda a,u:(1-.24*abs(sin(a)))*(1+.05*sin(17*a)),False)
        t.tasi(x,y,z,g).ob(REN[i%6],90+i%6)
def kup_(t,x,y,z,s=1.):t.torna([(.04*s,z),(.17*s,.10*s+z),(.26*s,.34*s+z),(.26*s,.56*s+z),(.16*s,.80*s+z),(.13*s,.86*s+z),(.18*s,.92*s+z)],x,y,14)
def palm(P,pid=7):
    t=T();g=T()
    for x,y,z,h in P:
        ph=x*3;kapsul(g,(x,y,z-.3),(x+.06*h*sin(ph),y,z+h*.82),h*.03,h*.022,8)
        for k in range(12):
            a=ph+k*2*pi/12;X,Y,Z=x+.06*h*sin(ph),y,z+h*.82;R=h*.36;d=.5 if k%2 else .1;pr=[(0,0),(.35*R,.22*R*(1-d)),(.72*R,.05*R-d*.2*R),(R,-.45*R-d*.3*R)]
            for (u,w),(u2,w2) in zip(pr,pr[1:]):
                j=len(t.v);s1,s2=.07*h*(1-.4*u/R),.07*h*(1-.9*u2/R);t.v+=[(X+u*cos(a)-s1*sin(a),Y+u*sin(a)+s1*cos(a),Z+w),(X+u*cos(a)+s1*sin(a),Y+u*sin(a)-s1*cos(a),Z+w),(X+u2*cos(a)+s2*sin(a),Y+u2*sin(a)-s2*cos(a),Z+w2),(X+u2*cos(a)-s2*sin(a),Y+u2*sin(a)+s2*cos(a),Z+w2)];t.f.append((j,j+1,j+2,j+3))
    t.ob('palmiye',pid);g.ob('ahsap',pid,False)
def hex_(t,A,B):   # alt dörtgen A, üst dörtgen B
    j=len(t.v);t.v+=list(A)+list(B);t.f+=[(j+3,j+2,j+1,j),(j+4,j+5,j+6,j+7)]+[(j+i,j+(i+1)%4,j+4+(i+1)%4,j+4+i) for i in range(4)]
def frus(t,w,d,z0,z1,e):a,b=w/2,d/2;h=(z1-z0)*e;hex_(t,[(-a,-b,z0),(a,-b,z0),(a,b,z0),(-a,b,z0)],[(-a+h,-b+h,z1),(a-h,-b+h,z1),(a-h,b-h,z1),(-a+h,b-h,z1)])
def paye(t,w,d,z0,z1,e,ad_=4.2,gen=2.1,cik=.55):   # yüzeydeki eğimli payeler
    h=(z1-z0)*e
    for uz,der,yon in((w,d,0),(w,d,2),(d,w,1),(d,w,3)):
        n=max(2,int((uz-gen)/ad_));c,s=cos(yon*pi/2),sin(yon*pi/2)
        for i in range(n+1):
            x=-(uz/2-gen/2-.15)+i*(uz-gen-.3)/n;f=1-2*h/uz;y=-der/2;F=lambda X,Y,Z:(X*c-Y*s,X*s+Y*c,Z)
            hex_(t,[F(x-gen/2,y-cik,z0),F(x+gen/2,y-cik,z0),F(x+gen/2,y+.3,z0),F(x-gen/2,y+.3,z0)],[F(x*f-gen/2,y+h-cik,z1),F(x*f+gen/2,y+h-cik,z1),F(x*f+gen/2,y+h+.3,z1),F(x*f-gen/2,y+h+.3,z1)])
W1,D1,H1,EG=62.,43.,11.5,.10
def zig(o,rot,eski,p=30,n=34,r=None,det=False):
    ox,oy,oz=o;C=lambda t,m,q,d=True:t.tasi(ox,oy,oz,rot).ob(m,q,d) if t.v else None
    t=L();frus(t,W1,D1,-2,H1,EG);C(t,'tugla',p);t=L();paye(t,W1,D1,-.2,H1,EG);C(t,'tugla',p+1);yt=-D1/2+H1*EG
    if det:   # tuğla sıra çizgileri + nem delikleri
        t=L();k=L()
        for i in range(1,18):z=i*H1/18;h=z*EG+.02;a,b=W1/2-h,D1/2-h;t.kutu(-a-.6,a+.6,-b-.60,-b+.2,z,z+.035)
        for i in range(12):
            x=-26+i*4.7;z=(3.2,6.6)[i%2]
            if abs(x)>5:k.kutu(x-.10,x+.10,-D1/2+z*EG-.62,-D1/2+z*EG-.3,z,z+.75)
        C(t,'tugla2',p+1);C(k,'koyu',p+1)
    # üç merdiven: ortadaki öne, ikisi cephe boyunca; kapı kulesinde birleşir
    t=L();U=30.;HT=H1
    for i in range(n):z=(i+1)*HT/n;y=yt-3.2-U+i*U/n;t.kutu(-2.4,2.4,y,yt+1,-.5 if i==0 else z-HT/n-.8,z)
    for s in(-1,1):
        j=(s*2.4,s*3.3);a,b=sorted(j);k_=len(t.v);P=[(yt-3.4-U,-.6),(yt-3.,-.6),(yt-3.,HT+.9),(yt-3.4-U,.9)];t.v+=[(a,y,z) for y,z in P]+[(b,y,z) for y,z in P];t.f+=[(k_,k_+1,k_+2,k_+3),(k_+7,k_+6,k_+5,k_+4)]+[(k_+i,k_+4+i,k_+4+(i+1)%4,k_+(i+1)%4) for i in range(4)]
        for i in range(n):z=(i+1)*HT/n;x=s*(31.5-i*27./n);t.kutu(*sorted((x,s*3.8)),yt-4.2,yt-.9+ (z*0),z-HT/n-.02 if i else -.5,z) if 0 else t.kutu(*sorted((x,x-s*27./n-s*.02)),yt-4.6,yt+.4,-.5,z)
        k_=len(t.v);P=[(s*31.7,-.6),(s*3.98,-.6),(s*3.98,HT+.9),(s*31.7,.9)];t.v+=[(x,yt-5.4,z) for x,z in P]+[(x,yt-4.5,z) for x,z in P];t.f+=[(k_,k_+1,k_+2,k_+3),(k_+7,k_+6,k_+5,k_+4)]+[(k_+i,k_+4+i,k_+4+(i+1)%4,k_+(i+1)%4) for i in range(4)]
    t.kutu(-4.,4.,yt-5.4,yt+1.5,-.5,HT);C(t,'tugla2',p+2)
    if eski:
        t=L();[t.kutu(*sorted((s*2.,s*4.2)),yt-5.6,yt+.8,HT-.01,HT+5.4) for s in(-1,1)];t.kutu(-2.02,2.02,yt-5.4,yt+.6,HT+3.7,HT+5.38);[t.kutu(-4.3+q*1.24,-3.55+q*1.24,yt-5.65,yt-5.0,HT+5.38,HT+6.0) for q in range(8)];C(t,'kerpic3',p+3)
        t=L();e=.35;a,b=W1/2-H1*EG,D1/2-H1*EG
        for q in((-a,a,-b,-b+.7),(-a,a,b-.7,b),(-a,-a+.7,-b+.7,b-.7),(a-.7,a,-b+.7,b-.7)):t.kutu(*q,H1-.02,H1+1.05)
        C(t,'tugla',p+4);t=L();z=H1
        def kat(w,d,h,m,q,dy):
            nonlocal z
            t=L();frus(t,w,d,z-.3,z+h,.07);paye(t,w,d,z,z+h,.07,3.4,1.6,.35);t.v=[(X,Y+dy,Z) for X,Y,Z in t.v];C(t,m,q);t=L();a,b=w/2-h*.07,d/2-h*.07;[t.kutu(*u,z+h-.02,z+h+.8) for u in((-a,a,-b,-b+.5),(-a,a,b-.5,b),(-a,-a+.5,-b+.5,b-.5),(a-.5,a,-b+.5,b-.5))];t.v=[(X,Y+dy,Z) for X,Y,Z in t.v];C(t,m,q);z+=h
        kat(37,25,6.2,'kerpic2',p+5,2.5);z1=z;kat(21,14.5,4.2,'tugla',p+6,3.4);z2=z
        t=L();m=16
        for i in range(m):zz=H1+(i+1)*6.2/m;t.kutu(-2.2,2.2,-10-5.6+i*5.6/m,-9,H1,zz)
        for i in range(12):zz=z1+(i+1)*4.2/12;t.kutu(-1.8,1.8,-3.9-3.8+i*3.8/12,-3.4,z1,zz)
        C(t,'tugla2',p+7)
        t=L();dy=3.8;t.duvar(-5.6,5.6,z2,z2+5.4,[(-1.1,1.1,z2,z2+3.4)],-4.+dy,-3.3+dy).kutu(-5.6,5.6,-3.3+dy,4.+dy,z2,z2+5.4);[t.kutu(-5.5+q*1.7,-4.9+q*1.7,-4.2+dy,-3.98+dy,z2,z2+5.4) for q in range(7) if q!=3 or 0];[t.kutu(*q,z2+5.38,z2+6.1) for q in((-5.75,5.75,-4.15+dy,-3.7+dy),(-5.75,5.75,3.7+dy,4.15+dy),(-5.75,-5.3,-3.7+dy,3.7+dy),(5.3,5.75,-3.7+dy,3.7+dy))];C(t,'mavis',p+8);t=L();t.kutu(-5.7,5.7,-4.24+dy,-3.96+dy,z2+4.5,z2+4.9);C(t,'sari',p+8);t=L().kutu(-1.1,1.1,-3.4+dy,-3.2+dy,z2,z2+3.4);C(t,'koyu',p+8)
        return z2
    # bugün: üstte aşınmış ikinci kat
    t=L();N=44;K=9;w,d=17.5,11.2
    for k in range(K+1):
        u=k/K;q=1-.60*u**1.35
        for i in range(N):a=2*pi*i/N;e=(abs(cos(a))**5+abs(sin(a))**5)**(-1/5);f=1+.10*noise.noise(Vector((cos(a)*2.2,sin(a)*2.2,u*3)))+.05*noise.noise(Vector((cos(a)*6,sin(a)*6,u*6)));t.v.append((w*e*q*f*cos(a),2.5+d*e*q*f*sin(a),H1-.2+6.6*u*(1+.22*noise.noise(Vector((cos(a)*1.4,sin(a)*1.4,7)))) ))
    t.f=[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in range(K) for i in range(N)]+[tuple(K*N+i for i in range(N))];C(t,'kerpic2',p+5,False);t=L();g=r or random.Random(4)
    for _ in range(120):a=g.random()*6.28;R=g.uniform(.95,1.35);x,y=18.*R*cos(a),2.5+12*R*sin(a);s=g.uniform(.3,1.1);(tirtik(t,x-s,x+s,y-s*.6,y+s*.6,H1-.1,H1+s*.7,g,.15) if abs(x)<28 and abs(y)<18 else 0)
    C(t,'kerpic2',p+6)
# ---- geniş
ss=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
ZG=(4,92)
nehir=lambda y:-150+34*np.sin(np.asarray(y,float)*.011+.6)
def hzU(x,y,eski):
    x=np.asarray(x,float);y=np.asarray(y,float);e=np.sqrt(((x-6)/128)**2+((y-62)/112)**2);z=.5*np.sin(x*.03)*np.cos(y*.028)+.25*np.sin(x*.11+y*.07)
    z=z+5.*ss((1.08-e)/.22)
    d=x-nehir(y)
    if eski:z=z-5.5*np.exp(-(d/17)**4)-4.6*np.exp(-(((x+92)/27)**4+((y-6)/17)**4))   # Fırat ve liman
    else:z=z-1.3*np.exp(-(d/22)**4)+ss((e-.2)/.2)*ss((1.1-e)/.2)*(1.5*np.sin(x*.07+1)*np.cos(y*.08)+.8*np.sin(x*.19+y*.13))
    return z
def genisU(eski):
    r=random.Random(16);hz=lambda x,y:float(hzU(x,y,eski));X=np.concatenate([np.arange(-900,-215,18),np.arange(-215,190,2.0),np.arange(190,900,18)]);Y=np.concatenate([np.arange(-215,215,2.0),np.arange(215,1500,18)]);XX,YY=np.meshgrid(X,Y);ZZ=hzU(XX,YY,eski)-.08;nx=len(X);v=list(zip(XX.ravel().tolist(),YY.ravel().tolist(),ZZ.ravel().tolist()));E=np.sqrt(((XX-6)/128)**2+((YY-62)/112)**2).ravel();A=[];B=[]
    for j in range(len(Y)-1):
        for i in range(nx-1):q=(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i);(B if eski and E[q[0]]<1.03 else A).append(q)
    ob('arazi',v,A,'ovaU' if eski else 'colU',6,False);(ob('ic',v,B,'sokakU',6,False) if B else 0)
    if eski:
        w=T();
        for i in range(200):
            k=len(w.v)
            for e in(i,i+1):y=-215+e*8.5;x=float(nehir(y));w.v+=[(x-24,y,-2.4),(x+24,y,-2.4)]
            w.f.append((k,k+1,k+3,k+2))
        k=len(w.v);w.v+=[(-140,-14,-2.41),(-62,-14,-2.41),(-62,26,-2.41),(-140,26,-2.41)];w.f.append((k,k+1,k+2,k+3));w.ob('su',8)
        for i in range(26):   # kıyı ötesi tarlalar, kanallar
            x=float(nehir(0))-60-(i%6)*46;y=-150+(i//6)*74;t=T().kutu(x-19,x+19,y-30,y+30,-.6,.62+.06*(i%3));t.ob(('yesil','palmiye','hasir')[i%3],9)
    ev=[(-900,1500,-8),(900,1500,-8),(900,6000,-8),(-900,6000,-8)];ob('uf',[(x*6,y,z) for x,y,z in ev],[(0,1,2,3)],'ovaU' if eski else 'colU',6)
    z0=hz(*ZG);n0=len(OB);zig((*ZG,z0-.2),0,eski,30,34,r);k_=1.4
    for o in OB[n0:]:o.scale=(k_,)*3;o.location=((1-k_)*ZG[0],(1-k_)*ZG[1],(1-k_)*(z0-.4))   # genelde ziggurat seçilsin diye büyütülür
    DO=[(ZG[0],ZG[1]-8,W1*.7+7,D1*.7+30)]
    TX0,TX1,TY0,TY1=-58,66,18,140   # kutsal alan duvarı
    if eski:
        t=T();q=T()
        def dvr(xa,ya,xb,yb,h,kal=2.2):
            n=max(1,int(math.hypot(xb-xa,yb-ya)/6))
            for i in range(n):a,b=i/n,(i+1)/n;x0,x1=sorted((xa+(xb-xa)*a,xa+(xb-xa)*b));y0,y1=sorted((ya+(yb-ya)*a,ya+(yb-ya)*b));z=hz((x0+x1)/2,(y0+y1)/2);t.kutu(x0-kal/2,x1+kal/2,y0-kal/2,y1+kal/2,z-3,z+h);(q.kutu((x0+x1)/2-1.1,(x0+x1)/2+1.1,y0-kal/2-.5,y1+kal/2+.5,z-3,z+h+.01) if xb!=xa else q.kutu(x0-kal/2-.5,x1+kal/2+.5,(y0+y1)/2-1.1,(y0+y1)/2+1.1,z-3,z+h+.01))
        for s in((TX0,TY0,-7,TY0),(15,TY0,TX1,TY0),(TX0,TY1,TX1,TY1),(TX0,TY0,TX0,TY1),(TX1,TY0,TX1,TY1)):dvr(*s,6.)
        [t.kutu(x-3.4,x+3.4,TY0-3,TY0+3,0,hz(x,TY0)+10) for x in(-8,16)];t.ob('kerpic3',20);q.ob('kerpic',21);t=T();[t.kutu(x-3.,x+3.,TY0-3.3,TY0-3.,hz(x,TY0)+8.4,hz(x,TY0)+9.2) for x in(-8,16)];t.ob('mavis',22)
        def yapi(x,y,w,d,h,p,av=True):   # avlulu büyük yapı
            z=hz(x,y);t=T();a=w/2;b=d/2;c=min(w,d)*.24
            for u in((x-a,x+a,y-b,y-c),(x-a,x+a,y+c,y+b),(x-a,x-c,y-c,y+c),(x+c,x+a,y-c,y+c)):t.kutu(*u,z-3,z+h)
            for u in((x-a,x+a,y-b,y-b+.5),(x-a,x+a,y+b-.5,y+b),(x-a,x-a+.5,y-b+.5,y+b-.5),(x+a-.5,x+a,y-b+.5,y+b-.5)):t.kutu(*u,z+h-.02,z+h+.8)
            t.ob('kerpic3',p);t=T();[t.kutu(x-a+1.+i*2.4,x-a+1.9+i*2.4,y-b-.35,y-b,z-3,z+h+.4) for i in range(int((w-1)/2.4))];t.ob('kerpic',p+1);DO.append((x,y,a+1,b+1))
        yapi(-46,34,20,24,6,40);yapi(54,36,20,28,6.5,42);yapi(-48,124,16,24,5.5,44);yapi(57,122,14,26,6,46)
        EV=[];SK=lambda x,y:min(abs(x-(4+5*math.sin(y*.05))) if y<18 else 9e9,abs(y-(-2+4*math.sin(x*.05))) if y<18 else 9e9,abs(math.hypot((x-6)/1.14,(y-62))-104))
        for _ in range(30000):
            if len(EV)>640:break
            x,y=r.uniform(-122,134),r.uniform(-50,174);e=math.hypot((x-6)/128,(y-62)/112)
            if e>.925 or TX0-6<x<TX1+6 and TY0-6<y<TY1+6 or SK(x,y)<4.2 or (x+92)**4/30**4+(y-6)**4/20**4<1 or any((x-a)**2+(y-b)**2<6.9**2 for a,b in EV):continue
            EV.append((x,y))
        for i,(x,y) in enumerate(EV):
            a,b,h=r.uniform(2.9,3.7),r.uniform(2.9,3.6),r.uniform(3.,3.8)*(1.75 if i%3 else 1);z=min(hz(x-3,y-3),hz(x+3,y+3),hz(x,y));p=100+i%70;g=r.uniform(-.14,.14);t=L();c=1.05
            for u in((-a,a,-b,-c),(-a,a,c,b),(-a,-c,-c,c),(c,a,-c,c)) if i%2 else ((-a,a,-b,b),):t.kutu(*u,-3,h)
            for u in((-a,a,-b,-b+.28),(-a,a,b-.28,b),(-a,-a+.28,-b+.28,b-.28),(a-.28,a,-b+.28,b-.28)):t.kutu(*u,h-.01,h+.45)
            t.tasi(x,y,z,g).ob(('kerpic','kerpic3','siva','kerpic2')[i%4],p);k=L().kutu(-.5,.5,-b-.05,-b+.1,0,1.95);(k.kutu(a*.45,a*.45+.6,-b-.05,-b+.1,h-1.5,h-.8) if i%3 else 0);k.tasi(x,y,z,g).ob('koyu',p)
        n=66;t=T();q=T()   # şehir suru
        for i in range(n):
            a,b=2*pi*i/n,2*pi*(i+1)/n;xa,ya,xb,yb=6+128*cos(a),62+112*sin(a),6+128*cos(b),62+112*sin(b)
            if xb<-74 and -16<ya<30:continue
            cx,cy=(xa+xb)/2,(ya+yb)/2
            if abs(cx-4)<7 and cy<0:continue
            w=L();z=hz(cx,cy);u=math.hypot(xb-xa,yb-ya)/2+.2;w.kutu(-u,u,-1.6,1.6,-3,6.2);w.kutu(-u,u,-1.75,-1.2,6.19,7.1);w.tasi(cx,cy,z,math.atan2(yb-ya,xb-xa)+(0 if 0 else 0));j=len(t.v);t.v+=w.v;t.f+=[tuple(j+e for e in f) for f in w.f]
            if i%4==0:w=L().kutu(-2.8,2.8,-3.2,2.8,-3,9.);w.tasi(xa,ya,hz(xa,ya),a+pi/2);j=len(q.v);q.v+=w.v;q.f+=[tuple(j+e for e in f) for f in w.f]
        t.ob('kerpic',24);q.ob('kerpic3',25)
        def gemi(x,y,a,p,s=1.):
            t=L()
            for j in range(9):u=j/8;q=1.7*sin(pi*min(1,.12+u*.88))**.6;z0=(abs(u-.5)*2)**3*2.4;t.v+=[(-6+12*u,-q,.7+z0),(-6+12*u,0,-.5+z0*.6),(-6+12*u,q,.7+z0)]
            for j in range(8):b=j*3;t.f+=[(b,b+3,b+4,b+1),(b+1,b+4,b+5,b+2),(b,b+2,b+5,b+3)]
            t.v=[(X*s,Y*s,Z*s) for X,Y,Z in t.v];t.kutu(-.1,.1,-.1,.1,.4,7*s);t.tasi(x,y,-2.3,a).ob('zift' if p%2 else 'hasir',p);L().kutu(-.12,.0,-2.6*s,2.6*s,3*s,6.6*s).tasi(x,y,-2.3,a+.4).ob('keten',p+1)
        for i,(x,y,a) in enumerate(((-118,-4,.2),(-104,12,-.1),(-90,-6,.1),(-82,14,.5),(-128,10,1.3),(float(nehir(-90)),-90,1.4),(float(nehir(-140))+6,-140,1.5),(float(nehir(70)),70,1.5),(float(nehir(130)),130,1.4),(float(nehir(-50))-6,-50,1.6))):gemi(x,y,a,180+i*2,1.35)
        palm([(x,y,hz(x,y),r.uniform(6,10)) for x,y in [(float(nehir(q))+r.choice((-1,1))*r.uniform(27,36),q) for q in(r.uniform(-190,330) for _ in range(130))]+[(r.uniform(-60,150),r.uniform(-120,-62)) for _ in range(46)] if not(abs(x-4)<9) and math.hypot((x-6)/128,(y-62)/112)>1.05])
        for i in range(150):
            if i%3==0:x,y=r.uniform(-24,34),r.uniform(20,30)
            elif i%3==1:y=r.uniform(-110,14);x=4+5*math.sin(y*.05)+r.uniform(-2,2)
            else:x=r.uniform(-64,-58)+0;y=r.uniform(-12,24)
            kisi(x,y,hz(x,y)+.1,r.random()*6.3,i)
        P=[(4,-215),(6,-120),(4,-60),(4,-46)]
    else:
        t=T()   # kazılmış ev temelleri
        for gx,gy,nx_,ny_ in((58,-6,7,6),(-46,4,6,5),(72,60,3,5)):
            for i in range(nx_+1):
                for j in range(ny_+1):
                    for d_ in(0,1):
                        L0=5.6;x,y=gx+i*L0+r.uniform(-.6,.6),gy+j*L0+r.uniform(-.6,.6)
                        if r.random()<.22 or(d_==0 and i==nx_) or (d_==1 and j==ny_):continue
                        for q in range(5):X_,Y_=(x+q*1.12+.5,y) if d_==0 else (x,y+q*1.12+.5);z=hz(X_,Y_);tirtik(t,X_-(.58 if d_==0 else .3),X_+(.58 if d_==0 else .3),Y_-(.3 if d_==0 else .58),Y_+(.3 if d_==0 else .58),z-1,z+max(.3,1.15+.9*noise.noise(Vector((X_*.12,Y_*.12,3)))),r,.10)
        t.ob('tugla',50);t=T()
        for _ in range(200):x,y=r.uniform(-120,130),r.uniform(-50,170);s=r.uniform(.3,1.1);(tirtik(t,x,x+s*1.4,y,y+s,hz(x,y)-.3,hz(x,y)+s*.5,r,.15) if not(abs(x-4)<44 and 40<y<130) else 0)
        t.ob('kerpic2',51);P=[(60,-215),(44,-120),(26,-50),(10,-6),(4,14)]
        for i in range(34):
            if i%2:x,y=ZG[0]+r.uniform(-14,14),r.uniform(2,16)
            else:j=r.randrange(1,len(P)-1);e=r.random();x,y=(P[j][q]+(P[j+1][q]-P[j][q])*e for q in(0,1))
            bb.turist(x,y,hz(x,y)+.2,i,r.random()*6)
        for i in range(5):q=.1+i*.18;bb.turist(ZG[0]+r.uniform(-1.8,1.8),ZG[1]+k_*(-D1/2+H1*EG-33.2+30*q),z0-.2+k_*q*H1+.3,i+3,pi)
        for x,y,g,c in((30,-22,.4,'araba'),(35,-20,.45,'araba'),(46,-96,.2,'keten2')):
            z=hz(x,y)+.15;t=L().kutu(-1.0,1.0,-2.3,2.3,.55,1.2).kutu(-.92,.92,-1.2,2.2,1.2,2.0);t.tasi(x,y,z,g).ob(c,56);t=L().kutu(-.95,.95,-1.,2.0,1.3,1.8).kutu(-.8,.8,-1.24,-1.15,1.25,1.85);t.tasi(x,y,z,g).ob('camk',57);t=L()
            for a in(-1,1):
                for b in(-1.4,1.4):n=len(t.v);t.torna([(.02,-.12),(.42,-.12),(.42,.12),(.02,.12)],0,0,14);t.v[n:]=[(a*.95+q,b+p_,.42+u) for p_,u,q in t.v[n:]]
            t.tasi(x,y,z,g).ob('lastik',58)
        otlar([(x,y,hz(x,y)) for x,y in((r.uniform(-190,190),r.uniform(-190,120)) for _ in range(900))],r,.7)
    w=T()
    for (xa,ya),(xb,yb) in zip(P,P[1:]):
        N=max(2,int(math.hypot(xb-xa,yb-ya)/2.2));d=math.hypot(xb-xa,yb-ya);p,q=-(yb-ya)/d*2.4,(xb-xa)/d*2.4
        for i in range(N):
            k=len(w.v)
            for e in(i/N,(i+1)/N):x,y=xa+(xb-xa)*e,ya+(yb-ya)*e;zc=hz(x,y);w.v+=[(x-p,y-q,max(hz(x-p,y-q),zc)+.14),(x+p,y+q,max(hz(x+p,y+q),zc)+.14)]
            w.f.append((k,k+1,k+3,k+2))
    w.ob('toprakd' if eski else 'asfalt',17)
SON=((-62,-164,88),(-28,50,-2),38);Yw=lambda u:(lambda a:((-62-40*a,-164-50*a,88+22*a),(-28+10*a,50+14*a,-2),38))(1-u)
if ad in('VU','GU','UU'):
    kam(*SON,20000);genisU(ad=='UU')
    bitir(dict(mer=(ZG[0],ZG[1]-20,8),zig=(ZG[0]-14,ZG[1]-30,17),tepe=(ZG[0],ZG[1],44),liman=(-92,2,0),nehir=(float(nehir(-60)),-60,-2),kuru=(float(nehir(-40)),-40,0),ev=(60,-10,9),harabe=(76,8,7)),**GU_,YOL=Yw if len(sys.argv)>4 else None)
elif ad in('ZU','ZB'):
    r=random.Random(5);eski=ad=='ZU';kam((-25,-77,10.5),(.6,-4,14.),32);h0=lambda x,y:.15*noise.noise(Vector((x*.05,y*.05,1)))-.05;n=130;v=[(x,y,h0(x,y)) for y in(-95+i*330/(n-1) for i in range(n)) for x in(-190+j*380/(n-1) for j in range(n))];ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'sokakU' if eski else 'colY',6,False);ob('uf',[(-6000,230,-1),(6000,230,-1),(6000,6000,-1),(-6000,6000,-1)],[(0,1,2,3)],'ovaU' if eski else 'colU',6)
    z2=zig((0,0,0),0,eski,30,100,random.Random(4),True) or 0
    if eski:
        t=T();u=T()
        for x0,x1,y0,y1,h in((-74,74,36,39,7),(-74,-71,-60,36,7),(71,74,-60,36,7)):t.kutu(x0,x1,y0,y1,-1,h);[u.kutu(x0-.5,x1+.5,q,q+2.2,-1,h+.01) if x1-x0<4 else u.kutu(q,q+2.2,y0-.5,y1+.5,-1,h+.01) for q in np.arange(y0 if x1-x0<4 else x0,(y1 if x1-x0<4 else x1)-2,6.)]
        t.ob('kerpic3',50);u.ob('kerpic',51);palm([(-62,18,0,11),(-56,26,0,9),(58,22,0,11),(64,10,0,9),(-60,-8,0,10),(62,-12,0,10)]);pr=[]
        for i in range(44):   # merdivende ve meydanda tören
            if i<16:q=i/16;yy=-D1/2+H1*EG-3.2-30+q*30;pr.append((r.choice((-1.1,1.1)),yy+.1,(q)*H1+.12,pi))
            elif i<24:q=(i-16)/8;s=-1 if i%2 else 1;pr.append((s*(30.5-q*26),-D1/2+H1*EG-2.6,(q*26.5/27+.02)*H1+.1,-s*pi/2))
            else:pr.append((r.uniform(-34,30),r.uniform(-74,-56),0,pi+r.uniform(-.6,.6)))
        for i,(x,y,z,g) in enumerate(pr):kisi(x,y,z,g,i,5 if i%4==0 and i<16 else i%3)
        [kisi(x,-D1/2+H1*EG+1.2,H1,0,i*2) for i,x in enumerate((-20,-12,12,20))]
        t=T();[t.kutu(-45+i*1.6+.03,-43.4+i*1.6-.03,-74+j*1.6+.03,-72.4+j*1.6-.03,-.3,.05+.02*r.random()) for i in range(56) for j in range(27) if (abs(-44+i*1.6)>2.9 or j<11) and (abs(-44+i*1.6)>33 or j<27)];t.ob('tugla2',14)
        for s in(-1,1):   # ateş kapları
            t=T();t.torna([(.7,0),(.5,.3),(.35,1.2),(.9,1.7),(1.,1.9),(.8,1.85)],s*7,-56,18);t.ob('bakir',52,False);t=T();[t.torna([(.08,1.8),(.28,2.3),(.12,2.9),(.02,3.5)],s*7+.3*cos(q),-56+.3*sin(q),8) for q in(0,2.1,4.2)];t.ob('alev',53,False)
    else:
        t=T()
        for _ in range(260):x,y=r.uniform(-60,60),r.uniform(-76,34);s=r.uniform(.15,.7);(tirtik(t,x,x+s*1.4,y,y+s,-.2,s*.5,r,.06) if not(abs(x)<34 and y>-26) and not(abs(x)<4 and y>-58) else 0)
        t.ob('tugla',50)
        for i,(x,y,g) in enumerate(((-6,-62,pi),(-7.4,-61,pi-.3),(7,-64,pi+.2),(12,-60,2.4),(-22,-50,2.7),(-23.5,-50.6,2.5),(20,-58,pi),(-14,-70,pi),(28,-52,2.2))):bb.turist(x,y,h0(x,y)+.05,i,g)
        yb=-D1/2+H1*EG-3.2-30
        for i,q in enumerate((.12,.3,.34,.55,.8)):bb.turist((-1)**i*1.,yb+q*30+.1,q*H1+.12,i+4,pi)
        [bb.turist(x,-15.6,H1+.02,i+2,.3) for i,x in enumerate((-9,8,9.4))];otlar([(x,y,h0(x,y)) for x,y in((r.uniform(-60,60),r.uniform(-78,30)) for _ in range(420)) if not(abs(x)<34 and y>-27) and not(abs(x)<4 and y>-58)],r,.5)
    yt=-D1/2+H1*EG
    bitir(dict(tapinak=(0,-.2,z2+3.5 if eski else 20),orta=(0,yt-18,6.2),sol=(-19,yt-5.4,5.),sag=(19,yt-5.4,5.),kapi=(0,yt-5.6,H1+3),mer=(0,yt,6),teras=(-18,-9,H1+4),yuz=(-14,yt-1,6),ust=(0,0,18)),gunes=(-.62,-.52,.56),guc=4.2,gg=.85)
elif ad=='BU':   # kerpiç çekirdek, pişmiş tuğla, zift
    r=random.Random(7);kam((-4.6,-7.4,3.4),(.35,.6,1.35),31);h0=lambda x,y:.05*noise.noise(Vector((x*.5,y*.5,1)))-.03;n=90;v=[(x,y,h0(x,y)) for y in(-10+i*60/(n-1) for i in range(n)) for x in(-30+j*60/(n-1) for j in range(n))];ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'colY',6,False);ob('uf',[(-900,48,-.2),(900,48,-.2),(900,3000,-.2),(-900,3000,-.2)],[(0,1,2,3)],'ovaU',6)
    kt,kh,kz=.155,.40,.045;t=T();t2=T();b=T();Z=17   # pişmiş tuğla kaplama y 0..1.6, x -5..2.2 ; çekirdek arkada
    for k in range(Z):
        z=k*(kt+kz);y0=.0+k*.022;xs=1.3 if k<9 else 1.3-(k-8)*.42;b.kutu(-6,xs-.01,y0+.015,1.6,z-kz,z+.001);b.kutu(-6,xs-.02,y0+.03,1.58,z,z+kt)
        for j in range(4):
            x=-6-(k%2)*kh/2-(j%2)*.1
            while x<xs-.05:
                w=min(kh,xs-x);(t if (k+int(x*3))%3 else t2).kutu(max(-6,x)+.022,x+w-.022,y0+j*kh+.012*(1-j%2),y0+j*kh+kh-.022,z,z+kt+(.004 if j else 0)) if w>.08 else None;x+=kh
    t.ob('tugla',20);t2.ob('tugla2',20);b.ob('zift',21);t=T();b=T()   # kerpiç çekirdek
    for k in range(11):
        z=k*.27;xs=3.6-(max(0,k-5))*.42;b.kutu(-6,xs-.02,1.64,6,z,z+.265)
        for j in range(9):
            x=-6-(k%2)*.3
            while x<xs-.05:w=min(.62,xs-x);(tirtik(t,max(-6,x)+.012,x+w-.012,1.62+j*.5,2.1+j*.5,z+.012,z+.262,r,.008) if w>.12 and (j==0 or k>=10-0 or x+w>xs-.7) else 0);x+=.62
    t.ob('kerpic3',22);b.ob('kerpic2',23)
    # zift kazanı, tuğla yığınları, işçiler
    t=T();[tirtik(t,3.7+.55*cos(a)-.14,3.7+.55*cos(a)+.14,-2.2+.55*sin(a)-.12,-2.2+.55*sin(a)+.12,0,.26,r,.03) for a in np.arange(0,6.2,.55)];t.ob('kaya',24);t=T();t.torna([(.10,.26),(.40,.32),(.52,.55),(.48,.78),(.54,.82)],3.7,-2.2,24);t.ob('bakir',25,False);T().torna([(.47,.74),(.01,.745)],3.7,-2.2,24).ob('zift',26);t=T();[t.torna([(.05,.02),(.13,.16),(.05,.34),(.01,.44)],3.7+.3*cos(q),-2.2+.3*sin(q),8) for q in(0,1.3,2.6,3.9,5.2)];t.ob('alev',27,False)
    for cx,cy,q in((-3.6,-2.2,5),(-2.6,-2.9,3)):
        t=T();[t.kutu(cx+i*.42,cx+i*.42+.39,cy+j*.42,cy+j*.42+.39,k*.165,k*.165+.155) for i in range(2) for j in range(2) for k in range(q)];t.ob('tugla',28)
    kisi(.45,.62,8*.2+.12,.25+pi*0,0,3,1.62,.62);kisi(2.9,-1.6,0,-1.1,2,2,1.62,0,True);kisi(-1.1,-1.5,0,pi-.4,4,2,1.62,0,True);kisi(-4.6,-1.7,0,1.8,1,0,1.56,0,True);kisi(5.,1.6,0,-1.9,3,0,1.56,0,True);t=T();[t.kutu(-1.42+.0,-1.02,-1.12+.0,-.74,.98+k*.165,1.13+k*.165) for k in range(2)];t.ob('tugla',29)
    t=T();[t.kutu(-6,3.3,1.75+.02*i,1.78+.02*i,1.9,1.92) for i in range(0)];zg=T();palm([(9,16,0,8),(12,20,0,7),(-14,24,0,8),(16,13,0,6)])
    t=T();[t.kutu(x-w/2,x+w/2,y-3,y+3,0,h) for x,y,w,h in((14,30,9,5),(24,34,10,6),(-20,34,10,5),(5,38,9,4.5))];t.ob('kerpic3',40)
    bitir(dict(tugla=(-1.2,.12,1.5),zift=(.3,.1,.85),cekirdek=(2.3,1.6,.95),kazan=(3.7,-2.2,.8),mer=(0,.2,1.2)),gunes=(-.60,-.62,.50),guc=4.1,gg=.9)
elif ad=='SU':   # dar sokak
    r=random.Random(9);kam((-1.45,-12.6,1.95),(.62,4,2.3),25);T().kutu(-40,40,-20,70,-.4,0).ob('sokakU',6)
    kv=lambda y:1.5*math.sin((y+3)*.13)
    for s in(-1,1):
        y=-16.;i=0
        while y<44:
            Lg=r.uniform(4.2,6.6);h=r.uniform(5.4,7.);x=kv(y+Lg/2)+s*(1.45+r.uniform(-.1,.18));p=30+(i*2+(s>0))%40;a,b=sorted((x,x+s*7));t=T();t.kutu(a,b,y,y+Lg-.02,-.2,h).kutu(a-.03*(s>0) if s>0 else a,b+.03*(s<0),y,y+Lg-.02,h-.02,h+.4);t.ob(('kerpic3','siva','kerpic')[(i+(s>0))%3],p);t=T()
            for k in range(7):   # tuğla etek
                q=y
                while q<y+Lg-.05:w=min(y+Lg-q,.36);X=sorted((x-s*.05,x+s*.1));t.kutu(*X,q+.012,q+w-.012,k*.14,k*.14+.128);q+=.36
            t.ob('tugla',p+1);k=T();c=T();cy=y+Lg*.5;X=sorted((x-s*.07,x+s*.05))
            if i%2==(s>0):k.kutu(*X,cy-.5,cy+.5,0,2.0);c.kutu(*sorted((x-s*.12,x+s*.05)),cy-.68,cy-.5,0,2.2).kutu(*sorted((x-s*.12,x+s*.05)),cy+.5,cy+.68,0,2.2).kutu(*sorted((x-s*.12,x+s*.05)),cy-.68,cy+.68,2.0,2.2)
            k.kutu(*X,cy+1.0,cy+1.4,4.0,4.6);k.ob('koyu',p+1);(c.ob('ahsap',p+1) if c.v else 0);c=T();[c.kutu(*sorted((x-s*.45,x+s*.1)),q,q+.14,h-.75,h-.60) for q in np.arange(y+.4,y+Lg-.3,.8)];c.ob('ahsap',p+1);y+=Lg;i+=1
    t=T()   # hasır gölgelik, su oluğu, küpler
    t.v=[(-1.0,3.,4.5),(2.9,3.,4.3),(3.2,6.,4.4),(-.6,6.,4.65)];t.f=[(0,1,2,3)];t.ob('hasir',80);t=T();[kup_(t,x,y,0,s) for x,y,s in((1.05,-6.2,1.0),(1.1,-5.5,.8),(-1.05,-1.4,1.0),(-1.0,8,1.),(1.05,2.2,.9)) for x in(x+kv(y),)];t.ob('kup',81,False)
    def esek(x,y,g):
        t=L();kapsul(t,(0,.5,.95),(0,-.5,.97),.25,.24,12);kapsul(t,(0,-.5,1.05),(0,-.85,1.38),.15,.11,10);kapsul(t,(0,-.82,1.4),(0,-1.2,1.22),.10,.07,10)
        for s in(-1,1):kapsul(t,(s*.07,-.80,1.48),(s*.12,-.78,1.76),.04,.015,6);[kapsul(t,(s*.13,q,.85),(s*.13,q,.03),.07,.04,7) for q in(-.42,.44)]
        t.tasi(x,y,0,g).ob('esek',82,False);t=L();[t.torna([(.03,.62),(.22,.7),(.27,.95),(.20,1.2),(.05,1.3)],s*.42,0,12,lambda a,q:1.2 if abs(sin(a))>.6 else 1) for s in(-1,1)];t.tasi(x,y,0,g).ob('hasir',83,False)
    esek(-.05+kv(-2.4),-2.4,pi+.1);kisi(.75+kv(-1.6),-1.6,0,pi,2,0,1.64,0);kisi(-.55+kv(-6.6),-6.6,0,.15,1,0,1.58,0,True);kisi(.35+kv(3.6),3.6,0,.1,0,0,1.64,0,True);kisi(-.5+kv(6.6),6.6,0,pi,3,0);kisi(1.0+kv(11),11,0,.2,4,0);kisi(.1+kv(16),16,0,pi,5,0);kisi(-1.05+kv(2.6),2.6,0,1.4,4,1,1.62,0,True)
    bitir(dict(kapi=(-1.4,0,1.4),mer=(0,0,2),golge=(0,4.5,4.4)),gunes=(-.36,-.42,.83),guc=4.6,gg=1.05)
elif ad in('EU','KU'):   # avlulu iki katlı ev; EU üst kat kimlik 30
    r=random.Random(10);kam((-5.6,-14.5,20.5),(5.15,5.0,.9),58);T().kutu(-60,70,-50,70,-.4,0).ob('sokakU',6);W,D=10.4,11.;H=3.0;k=.55;g={}
    def G_(m,p):return g.setdefault((m,p),T())
    AV=(3.3,7.1,3.7,7.5)   # avlu
    a0,a1,b0,b1=AV
    def dl(t,eks,s,u0,u1,z0,z1,del_=()):t.duvar(u0,u1,z0,z1,list(del_),s,s+k,eks)
    ALT=[('x',0,0,W,[(1.0,2.0,0,2.05)]),('x',D-k,0,W,[]),('y',0,k,D-k,[]),('y',W-k,k,D-k,[]),('x',b0-k,k,W-k,[(1.2,2.1,0,2.0),(4.7,5.7,0,2.0)]),('x',b1,k,W-k,[(4.6,5.8,0,2.05),(1.1,1.9,0,2.0)]),('y',a0-k,b0,b1,[(5.2,6.1,0,2.0)]),('y',a1,b0,b1,[(5.1,6.0,0,2.0)]),('y',a0-k,k,b0-k,[(1.2,2.1,0,2.0)]),('y',6.6,k,b0-k,[]),('y',6.6,b1+k,D-k,[(8.4,9.2,0,2.0)])]
    KES=1.6
    for eks,s,u0,u1,d_ in ALT:dl(G_('kerpic3',36),eks,s,u0,u1,1.0,KES,[(p,q,max(1.,z),w) for p,q,z,w in d_]);dl(G_('tugla',37),eks,s,u0,u1,0,1.0,[(p,q,z,1.0) for p,q,z,w in d_])
    if ad=='EU':
        for eks,s,u0,u1,d_ in ALT:dl(G_('kerpic3',30),eks,s,u0,u1,KES,H,[])
        t=G_('dam',30);[t.kutu(*q,H,H+.25) for q in((0,W,0,b0),(0,W,b1,D),(0,a0,b0,b1),(a1,W,b0,b1))]
        for eks,s,u0,u1,d_ in(('x',0,0,W,[(1.4,2.,4.2,4.9),(4.6,5.2,4.2,4.9),(8.2,8.8,4.2,4.9)]),('x',D-k,0,W,[]),('y',0,k,D-k,[(2,2.6,4.2,4.9),(8,8.6,4.2,4.9)]),('y',W-k,k,D-k,[]),('x',b0-k-1.0,k,W-k,[(3.8,4.7,H,5.1),(7.2,8.,H,5.1)]),('x',b1+1.0,k,W-k,[(2.2,3.1,H,5.1),(6.4,7.3,H,5.1)]),('y',a0-k-1.,b0-1.,b1+1.,[(5.2,6.1,H,5.1)]),('y',a1+1.,b0-1.,b1+1.,[(5.2,6.1,H,5.1)])):dl(G_('siva',30),eks,s,u0,u1,H+.25,6.1,d_)
        t=G_('dam',30);[t.kutu(*q,6.1,6.32) for q in((0,W,0,b0-.9),(0,W,b1+.9,D),(0,a0-.9,b0-.9,b1+.9),(a1+.9,W,b0-.9,b1+.9))];t=G_('siva',30);[t.kutu(*q,6.3,6.85) for q in((0,W,0,.3),(0,W,D-.3,D),(0,.3,.3,D-.3),(W-.3,W,.3,D-.3))]
        t=G_('ahsap',30);[t.kutu(x-.07,x+.07,y-.07,y+.07,H+.2,6.1) for x in(a0+.05,a1-.05) for y in(b0+.05,b1-.05)];[t.kutu(*q,H+1.0,H+1.08) for q in((a0,a1,b0,b0+.07),(a0,a1,b1-.07,b1),(a0,a0+.07,b0,b1),(a1-.07,a1,b0,b1))];[t.kutu(x-.02,x+.02,y-.02,y+.02,H+.2,H+1.) for x in np.arange(a0+.3,a1,.3) for y in(b0+.03,b1-.03)]
        t=G_('hasir',30);t.kutu(1.,3.,1.2,2.6,6.33,6.38);tt=G_('kup',30);[kup_(tt,8.6+.5*(i%2),1.2+i*.55,6.32,.9) for i in range(3)]
    G_('tugla2',38).kutu(k,W-k,k,D-k,-.2,.012)
    # avlu döşemesi ve gider
    t=G_('tugla',39)
    for i in range(10):
        for j in range(10):t.kutu(a0+i*.38+.01,a0+i*.38+.37,b0+j*.38+.01,b0+j*.38+.37,0,.045+.01*r.random())
    G_('koyu',40).torna([(.16,.05),(.01,.062)],5.2,5.4,16);t=G_('kerpic2',41)   # merdiven (sol oda)
    for i in range(11):t.kutu(.6,1.65,.7+i*.24,3.1,0,.20*(i+1))
    # tuvalet: taban, yarık, basamaklar (avlunun sağı)
    G_('tugla',42).kutu(7.75,W-k,3.75,6.3,.012,.12);G_('koyu',43).kutu(8.30,9.40,5.62,5.80,.12,.128);G_('siva',43).kutu(8.2,8.29,5.3,6.1,.12,.20).kutu(9.41,9.5,5.3,6.1,.12,.20);G_('siva',42).kutu(7.75,W-k,6.32,6.44,0,1.6);kup_(G_('kup',44),8.0,6.05,.12,.62)
    # mutfak: fırın, ocak, öğütme taşı (sağ ön)
    t=G_('kerpic2',45);t.torna([(.62,0),(.66,.4),(.52,.85),(.30,1.05),(.24,1.0)],9.2,2.4,20);G_('koyu',46).kutu(8.62,8.68,2.2,2.6,.1,.5);G_('kaya',47).kutu(7.35,8.0,.85,1.25,.0,.4);t=G_('ekmek',48);[t.torna([(.13,.40),(.16,.45),(.01,.52)],7.5+.32*i,1.05,12) for i in range(2)];t=G_('alev',49);[t.torna([(.04,.1),(.10,.24),(.02,.5)],9.05+.12*i,2.05,8) for i in range(2)]
    [kup_(G_('kup2',50),7.35+.0*i,2.75-.0*i,.012,1.1) for i in(0,)];[kup_(G_('kup',44),4.+.55*i,.95,.012,1.05) for i in range(4)];G_('hasir',51).kutu(3.7,6.2,1.7,2.9,.012,.03)
    # arka konuk odası: sedir, kilim, sehpa; aile sunağı (sağ arka)
    t=G_('siva',52);t.kutu(.7,3.6,9.7,10.4,0,.42);G_('bordo',53).kutu(.75,3.55,9.75,10.35,.42,.50);G_('lacivert',51).kutu(2.3,6.0,8.35,9.5,.012,.03);G_('sari',51).kutu(2.45,5.85,8.5,9.35,.03,.034);G_('bordo',51).kutu(2.6,5.7,8.65,9.2,.034,.038);t=G_('ahsap',54);t.kutu(3.7,4.7,8.75,9.15,.36,.42);[t.kutu(x,x+.06,y,y+.06,.03,.36) for x in(3.75,4.6) for y in(8.8,9.05)];kup_(G_('kup2',50),4.2,8.95,.42,.42)
    t=G_('tugla',55);t.kutu(7.6,9.4,9.6,10.4,0,.55);G_('siva',56).kutu(8.1,8.9,10.15,10.42,.55,1.7);G_('mavis',57).kutu(8.25,8.75,10.10,10.15,.75,1.55);[kup_(G_('kup',44),x,9.85,.55,.4) for x in(7.85,9.15)]
    G_('hasir',58).kutu(.8,2.3,4.2,5.0,.012,.12).kutu(.8,2.3,5.9,6.7,.012,.12);G_('keten',59).kutu(1.2,2.32,4.17,5.03,.12,.17).kutu(1.2,2.32,5.87,6.73,.12,.17)
    for (m,p),t in g.items():t.ob(m,p,m not in('kup','kup2'))
    for x,y,gg_,i,kk in((4.4,5.1,.6,0,0),(6.1,6.6,-2.2,1,1),(8.1,1.9,pi/2+.4,3,2),(5.4,3.,2.6,5,0),(3.,8.95,1.4,2,0),(5.6,8.9,-1.5,4,1),(1.5,-.9,pi,2,0),(-2.2,-2.2,1.5,1,0),(5.2,-2.4,-1.5,0,0),(8.4,-1.6,.4,3,1),(4.6,6.9,2.,5,0)):kisi(x,y,.03,gg_,i,kk,1.2 if (x,y)==(4.6,6.9) else 1.6,0,True)
    kup_(t:=T(),6.7,4.1,.04,.95);kup_(t,6.65,7.1,.04,.8);t.ob('kup',61,False)
    def komsu(x,y,w,d,h,p,m,c):   # avlulu komşu ev
        t=T();A,B=w*.3,d*.3
        for q in((x,x+w,y,y+B),(x,x+w,y+d-B,y+d),(x,x+A,y+B,y+d-B),(x+w-A,x+w,y+B,y+d-B)):t.kutu(*q,-.2,h)
        for q in((x,x+w,y,y+.3),(x,x+w,y+d-.3,y+d),(x,x+.3,y+.3,y+d-.3),(x+w-.3,x+w,y+.3,y+d-.3)):t.kutu(*q,h-.01,h+.5)
        t.ob(m,p);t=T();[t.kutu(x+w*q-.5,x+w*q+.5,y-.05,y+.05,0,2.) for q in(.3,)];[t.kutu(x+w*q-.3,x+w*q+.3,y-.05,y+.05,h-1.8,h-1.1) for q in(.2,.55,.85)];t.ob('koyu',p+1);t=T();[t.kutu(x+.5+i*1.,x+.65+i*1.,y-.35,y+.05,h-.7,h-.55) for i in range(int(w-1))];t.ob('ahsap',p+1)
    for i,(x,y,w,d,h) in enumerate(((-12.2,-1,9.8,11,5.9),(-12.4,12.5,10,10,3.4),(-.6,13.4,10.2,10,5.8),(11.8,13,10.5,11,6.1),(12.8,-1.2,10,12,3.5),(-13,-16.5,10,11,3.5),(-.5,-16.8,11,10.8,5.8) if 0 else (12.6,-16.5,10,11,3.6),(-26,0,11,12,5.8),(-26,14,11,12,6),(25,0,11,12,6),(-13,25,11,11,6),(0,26,11,11,3.5),(13,26,11,11,5.9),(25,14,11,11,3.5),(-26,-15,11,11,5.9))):komsu(x,y,w,d,h,70+i*2,('kerpic3','siva','kerpic')[i%3],i)
    bitir(dict(avlu=(5.2,5.6,.1),tuvalet=(8.85,5.7,.15),mutfak=(9.2,2.4,1.),sunak=(8.5,10.1,1.2),merdiven=(1.1,2.2,1.4),konuk=(4.2,8.95,.5),gider=(5.2,5.4,.06),mer=(5.2,5.5,0),kapi=(1.5,0,1.6),yatak=(1.5,5.5,.2)),gunes=(-.46,-.52,.72),guc=4.3,gg=.98)
elif ad=='MU':   # zeminin altı: tonozlu tuğla mezar kesiti
    r=random.Random(12);kam((-1.6,-15.5,2.4),(.1,1.0,-.55),47);W_=9.;ZD=-6.2;TX,TW,TZ,TH=.4,2.5,-4.3,1.55   # mezar: merkez, yarım genişlik, taban, düz duvar boyu
    n=22;P=[(TX-TW,TZ),(TX-TW,TZ+TH)]+[(TX-TW*cos(pi*i/n),TZ+TH+1.35*sin(pi*i/n)) for i in range(1,n)]+[(TX+TW,TZ+TH),(TX+TW,TZ)]
    def on(m,z0,z1,p,xa=-W_,xb=W_,N=70):   # ön kesit yüzü (mezar açıklığı hariç) ince sütunlarla
        v=[];f=[]
        def tav(x):q=(x-TX)/TW;return TZ+TH+1.35*math.sqrt(max(0,1-q*q)) if abs(q)<1 else None
        for i in range(N):
            x0,x1=xa+(xb-xa)*i/N,xa+(xb-xa)*(i+1)/N;c=(x0+x1)/2;kesik=abs(c-TX)<TW
            for a,b in(((z0,min(z1,TZ)),(None,z1)) if kesik else ((z0,z1),)):
                if a is None:t0,t1=tav(x0) or TZ+TH,tav(x1) or TZ+TH;lo0,lo1=max(z0,t0),max(z0,t1);
                else:lo0=lo1=a
                if b-max(min(lo0,b),min(lo1,b))<.0 or (lo0>=b and lo1>=b):continue
                j=len(v);v+=[(x0,0,min(lo0,b)),(x1,0,min(lo1,b)),(x1,0,b),(x0,0,b)];f.append((j,j+1,j+2,j+3))
        ob('on',v,f,m,p)
    on('toprakk',ZD-3,-3.,10,N=144);on('toprakd',-3.,-1.4,11,N=144);on('kerpic2',-1.4,-.32,12,N=144);T().kutu(-W_,W_,-.0,.02,-.32,-.30).ob('zift',13)
    t=T()   # zemin tuğlası kesiti
    for i in range(50):[t.kutu(-W_+i*.36+(k%2)*.18+.01,-W_+i*.36+(k%2)*.18+.35,-.03,.4,-.30+k*.15,-.30+k*.15+.14) for k in range(2)]
    t.ob('tugla',14);T().kutu(-W_,W_,.0,7.,-.3,-.005).ob('tugla2',15);t=T();[t.kutu(-W_,W_,.4+i*.45,.4+i*.45+.02,-.01,.004) for i in range(15)];[t.kutu(-W_+i*.45,-W_+i*.45+.02,.3,7,-.01,.004) for i in range(41)];t.ob('tugla',15)
    r2=random.Random(3);t=T()   # topraktaki taş ve kırık çömlek
    for _ in range(90):
        x,z=r2.uniform(-W_+.3,W_-.4),r2.uniform(-7.,-.6);s=r2.uniform(.06,.24)
        if abs(x-TX)<TW+.5 and z<TZ+TH+1.9 and z>TZ-.5:continue
        tirtik(t,x,x+s*1.5,-.05,.1,z,z+s*.8,r2,s*.15)
    t.ob('kaya',16);d=5.2   # mezar odası: iç yüz, arka duvar, tuğla kemer
    m=len(P);v=[(x,0,z) for x,z in P]+[(x,d,z) for x,z in P];ob('mz',v,[(i,m+i,m+i+1,i+1) for i in range(m-1)],'tugla2',20);ob('ar',[(x,d,z) for x,z in P],[tuple(range(m))],'tugla',20);ob('tb',[(TX-TW,0,TZ),(TX+TW,0,TZ),(TX+TW,d,TZ),(TX-TW,d,TZ)],[(0,1,2,3)],'toprakd',21);t=T()
    for i in range(24):   # kemer taşları (ön halka)
        a,b=pi*i/24,pi*(i+1)/24-.012;j=len(t.v)
        for y in(-.06,.25):t.v+=[(TX-(TW+q)*cos(e),y,TZ+TH+(1.35+q)*sin(e)) for q,e in((.02,a),(.02,b),(.34,b),(.34,a))]
        t.f+=[(j,j+1,j+2,j+3),(j+7,j+6,j+5,j+4),(j,j+4,j+5,j+1),(j+3,j+2,j+6,j+7),(j,j+3,j+7,j+4),(j+1,j+5,j+6,j+2)]
    for s in(-1,1):
        for k in range(10):t.kutu(*sorted((TX+s*(TW+.02),TX+s*(TW+.34))),-.06,.25,TZ+k*.155,TZ+k*.155+.145)
    t.ob('tugla',22);t=T();[t.kutu(TX-TW*1.,TX+TW*1.,d-.02,d-.005,TZ+k*.16,TZ+k*.16+.018) for k in range(10)];t.ob('zift',20)
    for i,(x,y,g) in enumerate(((TX-1.1,1.5,.10),(TX-1.0,3.2,-.05))):   # hasıra sarılı, kapalı bohça hâlinde yatanlar
        t=L();t.torna([(.05,-.95),(.17,-.90),(.25,-.45),(.27,.1),(.22,.55),(.14,.72),(.17,.88),(.08,1.02)],0,0,18);t.v=[(c,a*.9,b*.72+.21) for a,b,c in t.v];t.tasi(x,y,TZ,g).ob(('kefen','hasir')[i],24+i,False);t=L();[halka_(t,c) for c in()];[t.kutu(c-.02,c+.02,-.26,.26,.0,.41) for c in(-.6,-.1,.4)];t.tasi(x,y,TZ,g).ob('kahve_' if 0 else 'ahsap',24+i)
    t=T();[kup_(t,x,y,TZ,s) for x,y,s in((TX+1.4,.8,.95),(TX+1.95,1.3,.8),(TX+1.5,2.2,.9),(TX+2.0,2.9,.8),(TX+1.3,3.6,1.))];t.ob('kup',27,False);t=T();[t.torna([(.04,TZ),(.14,TZ+.05),(.20,TZ+.13),(.18,TZ+.13),(.03,TZ+.05)],x,y,14) for x,y in((TX+.4,.7),(TX+.75,1.1),(TX+.5,1.7))];t.ob('kup2',28,False);t=T();t.torna([(.05,TZ),(.11,TZ+.03),(.12,TZ+.08)],TX+.55,2.6,12);t.ob('kup',28);t=T();t.torna([(.02,TZ+.07),(.045,TZ+.14),(.004,TZ+.28)],TX+.55,2.6,8);t.ob('alev',29);isik((TX+.5,2.4,TZ+.75),90,.2,(1,.66,.34));isik((TX,.2,TZ+1.9),40,.8,(1,.85,.65))
    # üstteki oda: aile sunağı, aile
    t=T();t.kutu(-W_,-1.6,6.6,7.,0,3.3).kutu(-1.6,-.6,6.6,7.,2.1,3.3).kutu(-.6,W_,6.6,7.,0,3.3);t.kutu(-W_,-W_+.5,.2,6.6,0,3.3).kutu(W_-.5,W_,.2,6.6,0,3.3);t.ob('siva',30);t=T();[t.kutu(-W_+.5+i*.36,-W_+.5+i*.36+.345,6.52,6.62,k*.15,k*.15+.138) for i in range(48) for k in range(6) if not(-1.62<-W_+.5+i*.36+.2<-.55)];t.ob('tugla',31);T().kutu(-1.6,-.6,6.9,6.98,0,2.1).ob('koyu',32)
    T().kutu(2.6,5.,5.4,6.5,0,.6).ob('tugla',33);T().kutu(3.2,4.4,6.1,6.5,.6,2.2).ob('siva',34);T().kutu(3.4,4.2,6.06,6.1,.85,2.0).ob('mavis',35);t=T();[kup_(t,x,5.75,.6,.45) for x in(2.9,4.75)];t.ob('kup',36,False);t=T();t.torna([(.03,.62),(.07,.8),(.01,1.)],3.8,5.7,8);t.ob('alev',37);T().kutu(-6.6,-3.2,3.,5.4,0,.03).ob('bordo',38);T().kutu(-6.4,-3.4,3.2,5.2,.03,.036).ob('sari',38);T().kutu(-6.2,-3.6,3.4,5.,.036,.042).ob('lacivert',38);t=T();[kup_(t,-7.8+.6*i,6.1,0,1.1) for i in range(3)];t.ob('kup',39,False)
    for x,y,g,i,k,b in((1.9,4.4,2.5,0,5,1.64),(3.3,4.0,pi,1,5,1.56),(4.6,4.3,pi+.5,2,0,1.64),(2.6,3.4,2.8,5,0,1.15),(-4.6,4.4,.4,3,0,1.56),(-6.0,3.8,.9,4,1,1.62)):kisi(x,y,.01,g,i,k,b,0,True)
    bitir(dict(mezar=(TX,0,TZ+TH+1.5),kisi=(TX-1.1,1.5,TZ+.4),zemin=(5.5,0,-.15),sunak=(3.8,6.1,1.5),mer=(0,0,-1),ku=(TX+1.4,.8,TZ+.8)),gunes=(-.30,-.62,.72),guc=3.9,gg=1.05)
