"""Bölüm 12 · Ani. VA bugün geniş (uçuş), GA bugün geniş, UA 1040 geniş, CA katedral 1040, CB kubbe çökmüş (1319), RA katedral bugün, IA katedral içi,
WA kuzey surları ve kapı 1040, KA Arpaçay köprüsü ve kervan. Geniş bakış kuzeyden güneye: +y güney, -x doğu (Arpaçay). Şehir ölçeği sıkıştırılmıştır, evler ve köprü temsilîdir."""
from ortak import *
import bugun as bb,numpy as np
for a,c in dict(tufs=(.84,.66,.42),tufk=(.70,.38,.26),tufs2=(.76,.58,.38),siyaht=(.24,.20,.19),kursun=(.62,.44,.32),evt=(.80,.64,.46),evt2=(.72,.50,.38),dam=(.62,.52,.36),su=(.17,.33,.34),bazalt=(.40,.35,.31),toprakd=(.64,.52,.34),yun1=(.54,.18,.13),yun2=(.20,.32,.46),yun3=(.70,.52,.20),yun4=(.36,.42,.24),keten=(.90,.84,.70),deve=(.70,.48,.27),yuk=(.62,.20,.16),ati=(.36,.20,.12),altins=(.88,.64,.18),ictas=(.80,.66,.48),ictas2=(.66,.46,.34)).items():M[a]=mat(a,c,.9,o=.7)
M['alev']=mat('alev',(1.,.62,.16),.6);karis('bozkirA',(.70,.60,.32),(.50,.52,.24),.03);karis('bozkirY',(.68,.58,.33),(.48,.52,.24),.16);karis('sokakA',(.74,.60,.42),(.66,.54,.36),.05);karis('ucurum',(.52,.43,.32),(.40,.34,.27),.06)
REN=('yun1','yun2','yun3','keten','yun4','yun1');KOL=(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.5,-.2),(.5,-.2)))
GA=dict(gunes=(-.50,-.60,.60),guc=4.0,gg=.85)
def halkA(P):
    for i,(x,y,z,g) in enumerate(P):
        b=1.60+.03*(i%4);insan(x,y,z,g,REN[i%6],90+i%6,KOL[i%3],b,0,.10,.95 if i%2 else .75)
        if i%2:t=L();t.torna([(b*.09,b*.79),(b*.08,b*.85),(b*.074,b*.93),(b*.052,b*.99),(.01,b*1.01)],0,b*.028,14,lambda a,q:1 if sin(a)>-.45 else .55);t.tasi(x,y,z,g).ob(('keten','yun1','yun3')[i%3],90+i%6)
def deve(x,y,z,g,pid,yuk=True):   # yüklü iki hörgüçlü deve; yüzü -Y
    t=L();kapsul(t,(0,.95,1.55),(0,-.95,1.58),.40,.38,14);[kapsul(t,(0,q,1.8),(0,q+.02,2.25),.26,.10,10) for q in(-.42,.45)];tel(t,[(0,-.95,1.6),(0,-1.45,1.45),(0,-1.75,1.85),(0,-1.80,2.30)],.23,.14,10);kapsul(t,(0,-1.72,2.36),(0,-2.22,2.22),.15,.09,10)
    for s in(-1,1):
        for q,d in((-.75,.12*s),(.78,-.12*s)):tel(t,[(s*.2,q,1.4),(s*.2,q+d*.5,.78),(s*.2,q+d,.04)],.13,.065,8)
    kapsul(t,(0,1.0,1.6),(0,1.35,1.05),.05,.03,6);t.tasi(x,y,z,g).ob('deve',pid,False)
    if yuk:
        t=L()
        for s in(-1,1):t.torna([(.04,.95),(.26,1.05),(.32,1.35),(.28,1.7),(.05,1.82)],s*.56,0,12,lambda a,q:1.25 if abs(sin(a))>.6 else 1.)
        t.tasi(x,y,z,g).ob('yuk' if pid%2 else 'yun3',pid,False)
def konik(t,x,y,r,z0,h0,h1,n=16,sac=True):   # silindir kasnak + külah
    t.torna([(r*1.04,z0),(r*1.04,z0+.3),(r,z0+.35),(r,z0+h0-.5),(r*1.07,z0+h0-.35),(r*1.10,z0+h0)],x,y,n)
def kulah(t,x,y,r,z,h,n=16):
    t.torna([(r*1.16,z-.1),(r*1.16,z+.22),(.05,z+h)],x,y,n*2,lambda a,q:1-.045*abs(sin(a*n/2)))
def kemerli(t,x,y0,y1,w,z0,zs,sivri=1.0,kal=.35,n=8):   # duvara yapışık kör kemer bandı (yarım daire/sivri), XZ düzleminde
    P=[(x+w*cos(pi*i/n),zs+w*sin(pi*i/n)*sivri) for i in range(n+1)];Q=[(x+(w+kal)*cos(pi*i/n),zs+(w+kal)*sin(pi*i/n)*sivri) for i in range(n+1)];k=len(t.v)
    for y in(y0,y1):t.v+=[(a,y,b) for a,b in P]+[(a,y,b) for a,b in Q]
    m=n+1
    for i in range(n):t.f+=[(k+i,k+i+1,k+m+i+1,k+m+i),(k+i,k+2*m+i,k+2*m+i+1,k+i+1),(k+m+i,k+m+i+1,k+3*m+i+1,k+3*m+i)]
def ucgen(t,x0,x1,y0,y1,z,h,eks,sac=.35):   # beşik çatı; eks: mahya yönü
    if eks=='x':m=(y0+y1)/2;P=[(x0-sac,y0-sac,z),(x1+sac,y0-sac,z),(x1+sac,y1+sac,z),(x0-sac,y1+sac,z),(x0-sac,m,z+h),(x1+sac,m,z+h)];F_=[(0,1,5,4),(3,4,5,2),(0,4,3),(1,2,5),(0,3,2,1)]
    else:m=(x0+x1)/2;P=[(x0-sac,y0-sac,z),(x0-sac,y1+sac,z),(x1+sac,y1+sac,z),(x1+sac,y0-sac,z),(m,y0-sac,z+h),(m,y1+sac,z+h)];F_=[(0,4,5,1),(3,2,5,4),(0,3,4),(1,5,2),(0,1,2,3)]
    k=len(t.v);t.v+=P;t.f+=[tuple(k+i for i in f) for f in F_]
AX,AY=17.15,12.3
def katedral(o,rot,durum,p=30,detay=False,r=None):
    """yerel: uzun eksen x (apsis +x), güney cephe -y. durum: tam | kubbesiz | bugun"""
    ox,oy,oz=o;C=lambda t,m,q,d=True:(t.tasi(ox,oy,oz,rot).ob(m,q,d) if t.v else None);NH,TH=17.6,17.6;SH=12.6
    t=L();[t.kutu(-AX-1.2+.4*i,AX+1.2-.4*i,-AY-1.2+.4*i,AY+1.2-.4*i,-1.2,.3+.3*i) for i in range(3)];C(t,'tufs2',p+4)
    # gövde: köşeler alçak, haç kolları yüksek
    t=L();t.kutu(-AX,AX,-AY,AY,.9,SH);t.kutu(-AX+.01,AX-.01,-5.2,5.2,SH-.1,NH).kutu(-5.6,5.6,-AY+.01,AY-.01,SH-.1,TH);C(t,'tufs',p)
    t=L();q=L()   # çatılar
    ucgen(q,-AX,AX,-5.2,5.2,NH,4.2,'x');ucgen(q,-5.6,5.6,-AY,AY,TH,4.2,'y')
    for sx in(-1,1):
        for sy in(-1,1):   # köşe odalarının tek yönlü çatısı
            a,b=sorted((sx*(AX+.35),sx*5.6));k=len(q.v);q.v+=[(a,sy*(AY+.35),SH),(b,sy*(AY+.35),SH),(b,sy*5.2,SH+3.2),(a,sy*5.2,SH+3.2),(a,sy*5.2,SH),(b,sy*5.2,SH)];q.f+=[(k,k+1,k+2,k+3),(k,k+3,k+4),(k+1,k+5,k+2)]
    C(q,'kursun' if durum!='bugun' else 'bozkirY',p+1)
    # cephe: ince ikiz sütunlu kör kemerler
    t=L();k=L();s_=L();kr=L()
    def cephe(ek,uz,sab,n):   # ek x/y cephesi
        g=L();kk=L();w=2*uz/n
        for i in range(n+1):
            X=-uz+i*w
            for e in((-.17,.17) if detay else (0,)):
                if abs(X+e)<uz:g.torna([(.19,.9),(.19,1.2),(.11,1.3),(.11,8.2),(.20,8.5),(.20,8.8)],X+e,-.12,8)
        for i in range(n):
            X=-uz+(i+.5)*w;hh=1.;kemerli(g,X,-.20,.03,w/2-.28,0,8.8,hh,.30,10)
            orta=i==n//2
            if orta:kk.kutu(X-.95,X+.95,-.06,.05,.9,4.2);kemerli(g,X,-.30,.03,.95,0,4.2,1.,.45,10);kp=[(X+.95*cos(pi*j/8),4.2+.95*sin(pi*j/8)) for j in range(9)];j=len(kk.v);kk.v+=[(a,-.05,b) for a,b in kp];kk.f.append(tuple(range(j,j+9)));kk.kutu(X-.32,X+.32,-.04,.05,6.2,8.8)
            elif i%2==(n//2)%2 or n<6:kk.kutu(X-.24,X+.24,-.04,.05,5.0,8.4);(kemerli(g,X,-.14,.03,.24,0,8.4,1.,.22,8))
        g.kutu(-uz-.12,uz+.12,-.28,.05,SH-.55,SH-.05);kk.kutu(-.35,.35,-.04,.05,13.6,16.6);kemerli(g,0,-.18,.03,.35,0,16.6,1.,.3,8)
        [kk.torna([(.001,-.01),(.55,0)],0,0,3) for _ in()]
        return g,kk
    for ek,uz,sab,rt,n in(('x',AX,AY,0,9),('x',AX,AY,pi,9),('y',AY,AX,pi/2,7),('y',AY,AX,-pi/2,7)):
        g,kk=cephe(ek,uz,sab,n)
        for a,hedef in((g,t),(kk,k)):
            c,s=cos(rt),sin(rt);j=len(hedef.v);hedef.v+=[(x*c-(y-sab)*s,x*s+(y-sab)*c,z) for x,y,z in a.v];hedef.f+=[tuple(j+i for i in f) for f in a.f]
    C(t,'tufs2',p+2);C(k,'koyu',p+3)
    t=L();[t.kutu(a,b,-AY-.04,-AY+.1,z,z+.42) for z in(1.6,4.4,10.6,11.3) for a,b in((-AX,-1.8),(1.8,AX))];C(t,'tufk',p) if detay else 0
    KZ=20.2;R=5.35
    t=L();t.kutu(-R-.3,R+.3,-R-.3,R+.3,17,KZ+.6);C(t,'tufs',p)
    if durum=='tam':
        t=L();konik(t,0,0,R,KZ+.4,9.4,0,36);C(t,'tufs',p+10);g=L();k=L();n=12
        for i in range(n):
            a=2*pi*(i+.5)/n;b=2*pi*i/n;z=KZ+1.2
            for e in(-.05,.05):g.torna([(.16,z),(.10,z+.2),(.10,z+5.6),(.18,z+5.9)],(R+.10)*cos(a+e*.5),(R+.10)*sin(a+e*.5),7)
            w=L();kemerli(w,0,-.16,.05,pi*R/n-.22,0,z+5.9,1.,.26,8);ww=L().kutu(-.26,.26,-.05,.06,z+1.2,z+5.2)
            for A,B in((w,g),(ww,k)):
                j=len(B.v);c,s=cos(b+pi/2),sin(b+pi/2);B.v+=[(x*c-(y-R-.03)*s,x*s+(y-R-.03)*c,q) for x,y,q in A.v];B.f+=[tuple(j+q for q in f) for f in A.f]
        C(g,'tufs2',p+10);C(k,'koyu',p+10);t=L();kulah(t,0,0,R,KZ+9.8,8.0,16);t.torna([(.10,KZ+17.6),(.22,KZ+17.9),(.10,KZ+18.2)],0,0,8).kutu(-.07,.07,-.07,.07,KZ+18.1,KZ+19.4).kutu(-.42,.42,-.07,.07,KZ+18.7,KZ+18.85);C(t,'kursun',p+11)
    else:
        t=L();n=30;r=r or random.Random(3)
        for i in range(n):   # kırık kasnak dibi
            a=2*pi*i/n;h=.5+1.5*max(0,noise.noise(Vector((cos(a)*1.6,sin(a)*1.6,2)))+.3);w=L();tirtik(w,-.62,.62,-.45,.45,0,h,r,.07);c,s=cos(a+pi/2),sin(a+pi/2);j=len(t.v);t.v+=[(x*c-(y+R-.4)*s,x*s+(y+R-.4)*c,KZ+.5+z) for x,y,z in w.v];t.f+=[tuple(j+q for q in f) for f in w.f]
        C(t,'tufs2',p+10);t=L();t.torna([(R-.8,KZ+.62),(.01,KZ+.63)],0,0,24);C(t,'koyu',p+12)
    if durum=='kubbesiz':
        t=L()
        for _ in range(170):x,y=r.gauss(0,9),-AY-2-abs(r.gauss(0,4));s=r.uniform(.2,1.)*(1.2 if y>-AY-6 else .7);tirtik(t,x-s*.7,x+s*.7,y-s*.5,y+s*.5,-.1,s*.8,r,.12)
        for _ in range(60):x,y=r.uniform(-8,8),r.uniform(-AY,AY);s=r.uniform(.3,.9);z=17.6+4.2*(1-abs(y)/6 if abs(x)>5.6 else 1-abs(x)/5.95) if abs(y)<5.5 or abs(x)<5.6 else 13;tirtik(t,x-s*.7,x+s*.7,y-s*.5,y+s*.5,z-.3,z+s*.5,r,.1)
        C(t,'tufs2',p+13)
def kucuk(o,rot,p,tip='tam',R=5.,m='tufk'):   # külahlı küçük kilise
    x,y,z=o;t=L();t.torna([(R+.7,-3),(R+.7,.4),(R,.45),(R,R*1.15),(R*1.05,R*1.2)],0,0,12);q=L();q.torna([(R*1.08,R*1.18),(R*.62,R*1.55)],0,0,12);r2=R*.56
    if tip=='tam':t.torna([(r2,R*1.5),(r2,R*2.35),(r2*1.08,R*2.42)],0,0,16);kulah(q,0,0,r2,R*2.42,R*1.35,12)
    k=L()
    for i in range(12):a=2*pi*(i+.5)/12;w=L().kutu(-.22,.22,-.05,.05,R*.4,R*.9);c,s=cos(a+pi/2),sin(a+pi/2);j=len(k.v);k.v+=[(X*c-(Y-R*.97)*s,X*s+(Y-R*.97)*c,Z) for X,Y,Z in w.v];k.f+=[tuple(j+i2 for i2 in f) for f in w.f]
    if tip=='yarim':   # doğu yarısı çökmüş
        for w in(t,q,k):
            keep=[f for f in w.f if sum(w.v[i][0] for i in f)/len(f)>-.6];w.f=keep
        t.torna([(r2,R*1.5),(r2,R*2.35)],0,0,16);t.f=[f for f in t.f if sum(t.v[i][0] for i in f)/len(f)>-.6]
        g=random.Random(5);[tirtik(t,a-.5,a+.6,b-.5,b+.5,-.3,c,g,.2) for a,b,c in((g.uniform(-R-3,-1),g.uniform(-R,R),g.uniform(.3,1.3)) for _ in range(34))]
    t.tasi(x,y,z,rot).ob(m,p);q.tasi(x,y,z,rot).ob('kursun',p+1);k.tasi(x,y,z,rot).ob('koyu',p+1)
# ---- arazi: üçgen plato, iki yanda vadi
PLA=[(-215,-420),(-122,-70),(-99,-4),(-88,60),(-66,135),(-34,205),(-4,236),(26,206),(60,135),(82,62),(96,8),(122,-34),(210,-66),(520,-90),(520,-420)]
def poly_d(X,Y,P):   # işaretli uzaklık (içeride negatif)
    X=np.asarray(X,float);Y=np.asarray(Y,float);m=np.full(X.shape,1e9);ic=np.zeros(X.shape,bool)
    for (xa,ya),(xb,yb) in zip(P,P[1:]+P[:1]):
        u=np.clip(((X-xa)*(xb-xa)+(Y-ya)*(yb-ya))/((xb-xa)**2+(yb-ya)**2),0,1);m=np.minimum(m,np.hypot(X-xa-(xb-xa)*u,Y-ya-(yb-ya)*u))
        with np.errstate(divide='ignore',invalid='ignore'):ic^=((ya>Y)!=(yb>Y))&(X<(xb-xa)*(Y-ya)/((yb-ya) or 1e-9)+xa)
    return np.where(ic,-m,m)
ss=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
def hzA(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);d=poly_d(x,y,PLA);D=np.where(x<0,40.,30.);o=1.2*np.sin(x*.045+1)*np.cos(y*.05)+.8*np.sin(x*.11+y*.07)
    yar=1+.25*np.sin(x*.16+y*.21)+.15*np.sin(y*.37);v=ss(d*yar/17)*(1-ss((d-44)/30))
    sur=np.exp(-((y+2)/16)**2);z=o*(1-.0*sur)-D*v+ss((d-60)/160)*10*(1+.6*np.sin(x*.02+y*.013))
    kal=15*np.exp(-(((x+4)/25)**4+((y-184)/22)**4))   # iç kale tepesi
    return z*(1-.75*sur*(d<0))+kal
hz=lambda x,y:float(hzA(x,y))
KAT=(-34,84);sehirde=lambda x,y,p=5:float(poly_d(x,y,PLA))<-p and y>8
def surlar(yeni,r):
    tb=T();tk=T();ts=T();ic_=T();mz=T()
    def h_(x,h,kk=0):
        if yeni:return h
        q=noise.noise(Vector((x*.045,kk,3)));return max(.8,h*(min(1,.62+.9*q) if abs(x+6)>26 else 1.))   # kapı çevresi onarılmış
    for kk,(y,H,kal,ar) in enumerate(((0,9.5,1.6,15.),(-14,5.2,1.,19.))):
        x=-97
        while x<95:
            w=2.4
            if not(abs(x+w/2+6)<(2.2 if kk==0 else 2.4)):h=h_(x,H,kk);z=hz(x,y);tb.kutu(x,x+w+.02,y-kal,y+kal,z-4,z+h);(yeni and [mz.kutu(x+.2+q*1.2,x+.95+q*1.2,y-kal-.02,y-kal+.5,z+h-.02,z+h+.95) for q in range(2)])
            x+=w
        n=int(190/ar)
        for i in range(n+1):
            x=-97+i*190/n
            if abs(x+6)<6.5:continue
            R=3.9 if kk==0 else 2.7;h=h_(x+3,H+4.2-kk*1.4,kk+4);z=hz(x,y);tk.torna([(R*1.06,z-4),(R*1.06,z+1),(R,z+1.1),(R,z+h),(R*.7,z+h+.02)],x,y-kal*.6,18)
            if yeni:[mz.kutu(x+R*cos(a)-.45,x+R*cos(a)+.45,y-kal*.6+R*sin(a)-.35,y-kal*.6+R*sin(a)+.35,z+h-.02,z+h+1.) for a in(2*pi*j/9 for j in range(9))]
            if i%3==1:ts.torna([(R*1.012,z+h*.55),(R*1.012,z+h*.55+.8)],x,y-kal*.6,18,None,False)
    z=hz(-6,0)   # Aslanlı Kapı: iki kule arasında kemer
    for s in(-1,1):tk.torna([(4.4,z-4),(4.4,z+1),(4.1,z+1.1),(4.1,z+15),(3.4,z+15.02)],-6+s*6.6,-1.5,20);(yeni and [mz.kutu(-6+s*6.6+4*cos(a)-.45,-6+s*6.6+4*cos(a)+.45,-1.5+4*sin(a)-.35,-1.5+4*sin(a)+.35,z+15,z+16) for a in(2*pi*j/10 for j in range(10))]);ts.torna([(4.15,z+9),(4.15,z+9.8)],-6+s*6.6,-1.5,20,None,False)
    tb.kutu(-9.4,-2.6,-1.6,1.6,z+5.6,z+11.5);k=T().kutu(-8.2,-3.8,-1.65,-1.5,z,z+5.6);k.ob('koyu',24)
    tb.ob('tufs',20);tk.ob('tufs2',21);ts.ob('siyaht',22);(mz.ob('tufs',23) if mz.v else 0)
def kopru(yeni,cx,cy,zs,a,uz=17,kal=3.):   # tek kemer; yerel x boyunca
    t=L();n=18;R=uz
    for i in range(n):
        u0,u1=pi*i/n,pi*(i+1)/n
        if not yeni and .28<(i+.5)/n<.80:continue
        k=len(t.v);H=12.5
        for y in(-kal,kal):t.v+=[(R*cos(u0),y,.8+10.2*sin(u0)),(R*cos(u1),y,.8+10.2*sin(u1)),(R*cos(u1),y,H),(R*cos(u0),y,H)]
        t.f+=[(k,k+1,k+2,k+3),(k+4,k+7,k+6,k+5),(k,k+4,k+5,k+1),(k+3,k+2,k+6,k+7),(k,k+3,k+7,k+4),(k+1,k+5,k+6,k+2)]
    for s in(-1,1):t.kutu(*sorted((s*R,s*(R+9))),-kal-.6,kal+.6,-3,12.5)
    if yeni:[t.kutu(-R-9,R+9,q-.2,q+.2,12.5,13.4) for q in(-kal+.2,kal-.2)];[t.kutu(*sorted((s*(R+3),s*(R+8.5))),-kal-.6,kal+.6,12.4,19) if 0 else None for s in(-1,1)]
    t.tasi(cx,cy,zs,a);return t
KOP=(-122,62)
def genis(yeni):
    r=random.Random(12);X=np.concatenate([np.arange(-760,-230,16),np.arange(-230,190,1.4),np.arange(190,760,16)]);Y=np.concatenate([np.arange(-175,-40,3.),np.arange(-40,275,1.4),np.arange(275,900,14)]);XX,YY=np.meshgrid(X,Y);ZZ=hzA(XX,YY)-.1;D=poly_d(XX,YY,PLA);nx=len(X)
    v=list(zip(XX.ravel().tolist(),YY.ravel().tolist(),ZZ.ravel().tolist()));dd=D.ravel();zz=ZZ.ravel();A=[];B=[];K=[]
    for j in range(len(Y)-1):
        for i in range(nx-1):
            q=(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i);d=dd[q[0]];(K if zz[q[0]]<-5 or abs(zz[q[0]]-zz[q[2]])>1.6 and d>-3 else (B if yeni and d<-4 and Y[j]>3 else A)).append(q)
    ob('arazi',v,A,'bozkirA',6,False);ob('kaya',v,K,'ucurum',6,False);(ob('ic',v,B,'sokakA',5,False) if B else 0)
    ob('su',[(-900,-420,-34),(0,-420,-34),(0,900,-34),(-900,900,-34),],[(0,1,2,3)],'su',8);ob('su2',[(0,-420,-28.6),(400,-420,-28.6),(400,320,-28.6),(0,320,-28.6)],[(0,1,2,3)],'su',8)
    daglar(-12);surlar(yeni,r)
    katedral((*KAT,hz(*KAT)+.6),pi,('kubbesiz' if ad=='UC' else 'tam') if yeni else 'bugun',30,False,random.Random(4))
    kucuk((-56,42,hz(-56,42)),.4,50,'tam' if yeni else 'yarim',5.4,'tufs')   # Kurtarıcı Kilisesi
    kucuk((62,84,hz(62,84)),0,54,'tam',4.6,'tufk')   # Abughamrents
    if yeni:
        kucuk((44,34,hz(44,34)),0,58,'tam',8.,'tufs')   # Gagik'in yuvarlak kilisesi
        kucuk((10,142,hz(10,142)),0,62,'tam',4.2,'tufs');kucuk((-52,132,hz(-52,132)),0,66,'tam',3.8,'tufk')
    else:
        t=T();x,y=44,34   # yuvarlak kilisenin temelleri
        for R,n in((9.,40),(5.5,16)):
            for i in range(n):a=2*pi*i/n;q=r.uniform(.5,1.6);tirtik(t,x+R*cos(a)-.7,x+R*cos(a)+.7,y+R*sin(a)-.6,y+R*sin(a)+.6,hz(x,y)-1,hz(x,y)+q,r,.15)
        t.ob('tufs2',58);x,y=-42,148;t=T();t.kutu(x-7,x+7,y-5,y+5,hz(x,y)-3,hz(x,y)+6.4);t.ob('tufk',62);t=T();t.torna([(1.9,hz(x,y)-2),(1.8,hz(x,y)+19),(2.1,hz(x,y)+19.2),(2.0,hz(x,y)+20)],x+8.5,y-5.5,8);t.ob('tufk',63)   # Menuçihr Camisi
    # iç kale
    t=T();x,y=-4,184;z=hz(x,y)
    if yeni:
        for a,b,c,d,h in((-6,4,8,7,9),(8,-3,6,6,7),(-14,-6,5,6,6),(4,12,7,4,11)):t.kutu(x+a-c,x+a+c,y+b-d,y+b+d,z-9,z+h);[t.kutu(x+a-c-.2,x+a+c+.2,y+b-d-.2,y+b+d+.2,z+h-.02,z+h+.7)]
        t.ob('tufs2',70)
    for i in range(34):
        a=2*pi*i/34;R=23;X,Y=x+R*cos(a),y+R*.86*sin(a);Z=hz(X,Y);T().kutu(X-2.3,X+2.3,Y-1.6,Y+1.6,Z-5,Z+(5.5 if yeni else r.uniform(.6,3.4))).ob('tufs2',71)
    if not yeni:
        t=T()
        for _ in range(46):X,Y=x+r.uniform(-14,14),y+r.uniform(-11,11);tirtik(t,X-1.3,X+1.3,Y-.7,Y+.7,hz(X,Y)-1,hz(X,Y)+r.uniform(.8,4.5),r,.2)
        t.ob('tufs2',70)
    # sokaklar
    yol=[(-14,-175),(-10,-90),(-6,-30),(-6,0),(-6,30),(-2,62),(4,100),(0,130),(-4,162)];yan=[(-6,40),(-28,58),(-58,62),(-84,60)]
    w=T()
    for Yl in(yol,yan):
        for (xa,ya),(xb,yb) in zip(Yl,Yl[1:]):
            N=max(2,int(math.hypot(xb-xa,yb-ya)/2.2));dd_=math.hypot(xb-xa,yb-ya);p,q=-(yb-ya)/dd_*2.3,(xb-xa)/dd_*2.3
            for i in range(N):
                k=len(w.v)
                for e in(i/N,(i+1)/N):X_,Y_=xa+(xb-xa)*e,ya+(yb-ya)*e;zc=hz(X_,Y_);w.v+=[(X_-p,Y_-q,max(hz(X_-p,Y_-q),zc)+.22),(X_+p,Y_+q,max(hz(X_+p,Y_+q),zc)+.22)]
                w.f.append((k,k+1,k+3,k+2))
    w.ob('toprakd',17)
    def seg(x,y,Yl):return min(math.hypot(x-xa-(xb-xa)*(u:=max(0,min(1,((x-xa)*(xb-xa)+(y-ya)*(yb-ya))/((xb-xa)**2+(yb-ya)**2)))),y-ya-(yb-ya)*u) for (xa,ya),(xb,yb) in zip(Yl,Yl[1:]))
    YU=lambda x,y:min(seg(x,y,yol),seg(x,y,yan))
    DO=[(*KAT,23,18),(-56,42,9,9),(62,84,8,8),(44,34,12,12),(10,142,7,7),(-52,132,7,7),(-4,184,27,24)]
    dolu=lambda x,y,p=0:any(abs(x-a)<c+p and abs(y-b)<d+p for a,b,c,d in DO)
    if yeni:
        EV=[]
        for _ in range(16000):
            if len(EV)>430:break
            x,y=r.uniform(-96,96),r.uniform(9,228)
            if not sehirde(x,y,6) or dolu(x,y,3.4) or YU(x,y)<5.6 or any((x-a)**2+(y-b)**2<7.3**2 for a,b in EV):continue
            EV.append((x,y))
        for i,(x,y) in enumerate(EV):
            a,b,h=r.uniform(2.6,3.9),r.uniform(2.4,3.3),r.uniform(3.,6.2);g=r.uniform(-.2,.2)+(pi/2 if i%4==0 else 0);z=min(hz(x-3,y-3),hz(x+3,y+3),hz(x,y));p=100+i%60;t=L();t.kutu(-a,a,-b,b,-4,h);k=L().kutu(-.5,.5,-b-.05,-b+.1,0,2.);[k.kutu(-a+.7+j*1.5,-a+1.2+j*1.5,-b-.05,-b+.1,h-1.7,h-.8) for j in range(int((2*a-1)/1.5))]
            if i%3==0:q=L();ucgen(q,-a,a,-b,b,h,1.7,'x',.3);q.tasi(x,y,z,g).ob('kursun',p)
            else:[t.kutu(*q_,h-.01,h+.45) for q_ in((-a,a,-b,-b+.3),(-a,a,b-.3,b),(-a,-a+.3,-b+.3,b-.3),(a-.3,a,-b+.3,b-.3))];L().kutu(-a+.31,a-.31,-b+.31,b-.31,h,h+.07).tasi(x,y,z,g).ob('dam',p)
            t.tasi(x,y,z,g).ob(('evt','evt2','tufs')[i%3],p);k.tasi(x,y,z,g).ob('koyu',p)
        P=[]
        for i in range(90):
            Yl=yol if i%4 else yan;j=r.randrange(len(Yl)-1);e=r.random();x,y=(Yl[j][q]+(Yl[j+1][q]-Yl[j][q])*e for q in(0,1));P.append((x+r.uniform(-1.8,1.8),y+r.uniform(-1.8,1.8),hz(x,y)+.3,r.random()*6.3))
        halkA(P);[deve(-13.5+i*.5+.4*sin(i),-96+i*7.,hz(-12,-96+i*7)+.25,pi,80+i%2) for i in range(7)]
        [halkA([(-6+r.uniform(-20,14),64+r.uniform(-7,7),hz(-20,62)+.2,r.random()*6)]) for _ in range(0)]
    else:
        t=T()   # evlerin yerinde taş yığınları, temel izleri
        for _ in range(150):
            x,y=r.uniform(-90,90),r.uniform(10,215)
            if not sehirde(x,y,6) or dolu(x,y,2) or YU(x,y)<4:continue
            a,b=r.uniform(2.5,4),r.uniform(2.2,3.4);z=hz(x,y)
            for j in range(9):e=r.random();X_,Y_=((x-a+2*a*e,y-b),(x+a,y-b+2*b*e),(x-a+2*a*e,y+b),(x-a,y-b+2*b*e))[j%4];tirtik(t,X_-.8,X_+.8,Y_-.4,Y_+.4,hz(X_,Y_)-.6,hz(X_,Y_)+r.uniform(.15,.7),r,.15)
        t.ob('tufs2',75)
        for i in range(34):
            j=r.randrange(1,len(yol)-1);e=r.random();x,y=(yol[j][q]+(yol[j+1][q]-yol[j][q])*e for q in(0,1));bb.turist(x+r.uniform(-1.5,1.5),y,hz(x,y)+.3,i,r.random()*6)
    t=T();t.v,t.f=(lambda k:(k.v,k.f))(kopru(yeni,KOP[0]-6,KOP[1],-35.2,.30,17));t.ob('tufs2',72)
    G=[]
    for _ in range(5200):
        x,y=r.uniform(-170,190),r.uniform(-130,215)
        if float(hzA(x,y))<-4 or dolu(x,y) or YU(x,y)<3 or (yeni and sehirde(x,y,2)) or abs(y)<4 or abs(y+14)<3:continue
        G.append((x,y,hz(x,y)))
    otlar(G,r,1.2);t=T()
    for _ in range(420):
        x,y=r.uniform(-190,190),r.uniform(-125,230)
        if dolu(x,y) or YU(x,y)<4 or (yeni and sehirde(x,y,2)) or abs(y)<5 or abs(y+14)<4:continue
        s=r.uniform(.4,1.8);z=hz(x,y);tirtik(t,x,x+s*1.5,y,y+s,z-.5,z+s*.6,r,.2)
    t.ob('bazalt',35)
SON=((14,-146,106),(-8,88,-8),42)
if ad in('VA','GA','UA','UC'):   # UC: 1319 sonrası, kubbesiz
    kam(*SON,20000);genis(ad in('UA','UC'));K=KAT
    n=dict(mer=(-6,0,4),kat=(*KAT,hz(*KAT)+22),kubbe=(*KAT,hz(*KAT)+36),kapi=(-6,-3,12),sur=(40,-15,9),dogu=(-108,40,-20),bati=(86,96,-16),kale=(-4,184,24),yuv=(44,34,24),kop=(KOP[0]-6,KOP[1],-24),sokak=(-4,60,3),y1=(-50,60,8))
    def Y_(u):a=1-u;return ((14+50*a,-146-60*a,106+24*a),(-8+4*a,88+16*a,-8+8*a),42)
    bitir(n,**GA,YOL=Y_ if len(sys.argv)>4 else None)
elif ad in('CA','CB','RA'):
    r=random.Random(5);kam((-29,-52,8.5),(.4,0,14.2),31);h0=lambda x,y:.25*noise.noise(Vector((x*.06,y*.06,1)))*min(1,max(0,max(abs(x)-20,abs(y)-15))/8)-.05-max(0,abs(y)-60)*.02;bug=ad=='RA'
    v=[];n=130;[v.append((x,y,h0(x,y))) for y in(-70+i*220/(n-1) for i in range(n)) for x in(-110+j*220/(n-1) for j in range(n))];ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'bozkirY' if bug else 'sokakA',6,False);daglar(-30)
    katedral((0,0,0),0,dict(CA='tam',CB='kubbesiz',RA='bugun')[ad],30,True,random.Random(9))
    if not bug:
        for i,(x,y,w,d,h,g) in enumerate(((-34,16,9,8,5.5,.1),(-46,4,10,8,6.5,-.1),(-30,32,10,9,6,.0),(34,14,9,8,6,.1),(45,2,10,9,5.5,-.1),(30,30,10,8,7,.0),(-60,22,11,9,6,.2),(58,24,11,9,6,0),(-10,42,10,8,6,0),(8,44,10,8,7,.1),(47,-16,9,8,5.4,.3),(-52,-14,8,7,5,.2))):
            a,b=w/2,d/2;t=L().kutu(-a,a,-b,b,-1,h);k=L().kutu(-.6,.6,-b-.05,-b+.1,0,2.2);[k.kutu(-a+.9+j*2.,-a+1.6+j*2.,-b-.05,-b+.1,h-2.2,h-1.) for j in range(int((w-1)/2))];q=L()
            if i%2:ucgen(q,-a,a,-b,b,h,2.4,'x',.4);q.tasi(x,y,0,g).ob('kursun',100+i)
            else:t.kutu(-a-.15,a+.15,-b-.15,b+.15,h-.01,h+.5)
            t.tasi(x,y,0,g).ob(('evt','evt2','tufs')[i%3],100+i);k.tasi(x,y,0,g).ob('koyu',100+i)
    if not bug:   # taş döşeli meydan, haçlı dikili taşlar, su küpleri
        t=T();y=-46
        while y<-14.2:
            g_=r.uniform(1.1,1.6);x=-34+r.random()
            while x<30:
                w=r.uniform(1.3,2.4)
                if r.random()>.10+.012*max(0,-y-26)*1.:t.kutu(x+.03,x+w-.03,y+.03,y+g_-.03,-.4,.07+.03*r.random())
                x+=w
            y+=g_
        t.ob('tufs2',14);t=T();q=T()
        for x,y,h in((-22.5,-36,2.6),(-20.2,-36.6,2.1),(12,-31,2.6),(14.4,-31.6,2.2)):t.kutu(x-.9,x+.9,y-.6,y+.6,0,.6).kutu(x-.62,x+.62,y-.16,y+.16,.6,.6+h);q.kutu(x-.07,x+.07,y-.20,y-.15,1.1,.4+h).kutu(x-.38,x+.38,y-.20,y-.15,h-.35,h-.2)
        t.ob('tufk',37);q.ob('siyaht',37)
    if ad=='CA':
        halkA([(-17.5,-37.5,.08,2.4),(-16.6,-38.4,.08,2.8),(-24,-33,.08,.6),(6,-33,.08,1.4),(7.2,-33.5,.08,-1.5),(-9.5,-35,.08,pi),(-4,-19,0,.3),(-2.8,-19.6,0,-1.2),(1.5,-16.5,0,pi),(3,-22,0,pi+.3),(9,-20,0,1.2),(10.3,-20.4,0,-1.3),(-12,-24,0,2.8),(-13.2,-23,0,2.4),(-20,-17,0,1.),(15,-26,0,-2.4),(-7,-29,0,pi-.2),(-24,-6,0,.5),(20,-17,0,2.),(-17,-33,0,2.9),(0,-14.4,.9,.1)]);deve(-16.5,-29.5,0,-pi/2+.2,80);deve(-20.6,-28.6,0,-pi/2+.2,81)
    if ad=='CB':halkA([(-9,-25,0,2.7),(-10.4,-24.6,0,2.4),(4,-27,0,pi),(-19,-20,0,2.),(11,-26,0,-2.7)])
    if bug:
        P=[]
        for _ in range(3600):
            x,y=r.uniform(-50,46),r.uniform(-46,60)
            if abs(x)<AX+1.3 and abs(y)<AY+1.3 or (abs(x+4+.12*y)<2 and y<-13):continue
            P.append((x,y,h0(x,y)))
        otlar(P,r,.55);t=T()
        for _ in range(160):
            x,y=r.uniform(-45,45),r.uniform(-36,50)
            if abs(x)<AX+1.6 and abs(y)<AY+1.6 or (abs(x+4)<3 and y<0):continue
            s=r.uniform(.15,1.);tirtik(t,x,x+s*1.4,y,y+s,h0(x,y)-.2,h0(x,y)+s*.6,r,.08)
        t.ob('tufs2',36);G=[(r.uniform(-17,17),r.uniform(-12,12)) for _ in range(500)];otlar([(x,y,(17.5+4.2*(1-abs(y)/5.6) if abs(y)<5.2 else 17.5+4.2*(1-abs(x)/6)) if abs(y)<5.2 or abs(x)<5.6 else 12.5+3.2*(AY-abs(y))/7.1) for x,y in G if not(abs(x)<6 and abs(y)<6)],r,.5)
        for i,(x,y,g) in enumerate(((-2,-20,pi+.1),(-.8,-20.8,pi-.2),(5,-24,pi+.4),(-11,-26,2.7),(-12.2,-25.5,2.5),(13,-19,2.2),(1,-15.2,pi))):bb.turist(x,y,h0(x,y)+.03,i,g)
    n=dict(mer=(0,-AY,1),kubbe=(0,-5.3,26),tepe=(0,0,38.6),dip=(0,-AY,.0),kapi=(0,-AY,3),kemer=(9,-AY,9),kose=(-AX,-AY,.3),usol=(-AX-4,-AY,.0),usolt=(-AX-4,-AY,38.6))
    bitir(n,gunes=(-.62,-.52,.55),guc=4.2,gg=.80)
elif ad=='IA':
    kam((-.5,-15.4,2.0),(.1,6,11.2),19.5);NW=4.35;S1=12.;SV=15.8;t=T();t2=T();k=T()
    def sivri(w,n=10):   # sivri kemer (iki merkez): (x,z) noktaları
        R=w*1.30;c=R-w;am=math.acos(c/R);L_=[(-c+0,0)];P=[(c-R*cos(am*i/n)if 0 else -(-c+R*cos(am*i/n)),R*sin(am*i/n)) for i in range(n+1)];return P+[(-x,z) for x,z in P[-2::-1]]
    def kemer3(t,p0,p1,w,z0,ge,kal):   # p0-p1 arasında (yatay düzlemde) sivri kemer; ge: genişlik (dik)
        ax,ay=p0;bx,by=p1;Lg=math.hypot(bx-ax,by-ay);ux,uy=(bx-ax)/Lg,(by-ay)/Lg;P=sivri(Lg/2);Q=sivri(Lg/2+kal);m=len(P);k_=len(t.v);cx,cy=(ax+bx)/2,(ay+by)/2
        for s in(-ge/2,ge/2):t.v+=[(cx+ux*a-uy*s,cy+uy*a+ux*s,z0+b) for a,b in P]+[(cx+ux*a-uy*s,cy+uy*a+ux*s,z0+b) for a,b in Q]
        for i in range(m-1):t.f+=[(k_+i,k_+i+1,k_+m+i+1,k_+m+i),(k_+2*m+i,k_+3*m+i,k_+3*m+i+1,k_+2*m+i+1),(k_+i,k_+2*m+i,k_+2*m+i+1,k_+i+1)]
    ZG=.0;T().kutu(-12,12,-18,18,-.4,0).ob('ictas2',10);w=T();[w.kutu(-12,12,-18+i*.8,-18+i*.8+.016,-.01,.006) for i in range(45)];[w.kutu(-9.6+i*.8,-9.6+i*.8+.016,-18,18,-.01,.006) for i in range(25)];w.ob('koyu',10)
    for sx in(-1,1):
        for y in(-5.6,5.0):   # demet ayaklar
            x=sx*(NW+.95);t.kutu(x-.62,x+.62,y-1.05,y+1.05,0,S1).kutu(x-1.0,x+1.0,y-.66,y+.66,0,S1);b=T()
            for i in range(20):
                a=2*pi*(i+.5)/20;q=1/max(abs(cos(a))/1.10,abs(sin(a))/1.16)*(.93 if i%5 in(2,) else 1.);b.torna([(.26,0),(.26,.35),(.17,.45),(.155,S1-.75),(.22,S1-.55),(.25,S1-.1)],x+q*cos(a)*.98,y+q*sin(a)*.98,9)
            b.kutu(x-1.36,x+1.36,y-1.40,y+1.40,S1-.12,S1+.32).kutu(x-1.36,x+1.36,y-1.40,y+1.40,0,.22);b.ob('ictas',22+(sx>0)*2+(y>0),True)
        for ya,yb in((-14.2,-6.6),(-4.6,4.0),(6.0,9.5)):   # yan (boyuna) kemerler
            if yb-ya>5:kemer3(t2,(sx*(NW+.95),ya),(sx*(NW+.95),yb),0,S1+.3,1.5,.85)
        t.kutu(*sorted((sx*(NW+.25),sx*(NW+1.7))),-18,9.8,20.0,26.0).kutu(*sorted((sx*(NW+.3),sx*(NW+1.7))),-18,-15.,0,20.1).kutu(*sorted((sx*(NW+.3),sx*(NW+1.7))),6.4,10,S1+.3,20.1)   # üst duvar
        q=T();q.duvar(-18,12,0,20,[(a-.45,a+.45,5.,10.) for a in(-12,0.,8.)],*sorted((sx*9.8,sx*10.6)),eks='y');q.ob('ictas',30)
        for ya,yb in((-18,12),):T().kutu(*sorted((sx*(NW+1.),sx*10.5)),ya,yb,19.,19.3).ob('ictas2',31)
        k2=T()   # boyuna kemer üstü dolgu
        for ya,yb in((-14.2,-6.6),(-4.6,4.0)):
            P=sivri((yb-ya)/2+.8);c=(ya+yb)/2;m=len(P)
            for i in range(m-1):j=len(k2.v);a,b_=P[i],P[i+1];X=sx*(NW+.55);k2.v+=[(X,c+a[0],S1+.3+a[1]),(X,c+b_[0],S1+.3+b_[1]),(X,c+b_[0],20.2),(X,c+a[0],20.2)];k2.f.append((j,j+1,j+2,j+3))
        k2.ob('ictas',32)
    for sx in(-1,1):   # enine kemeri taşıyan yükselen ayak
        for y in(-5.6,5.0):
            x=sx*(NW+.95);t.kutu(x-.9,x+.9,y-.95,y+.95,S1+.3,SV+.35);b=T();[b.torna([(.17,S1+.3),(.155,SV-.2),(.24,SV)],x-sx*.92,y+e,9) for e in(-.7,-.35,0,.35,.7)];b.kutu(x-1.12,x+1.12,y-1.1,y+1.1,SV-.02,SV+.33);b.ob('ictas',26)
    for y in(-5.6,5.0):kemer3(t2,(-NW-.05,y),(NW+.05,y),0,SV+.3,2.1,1.0)   # enine kemerler
    kemer3(t2,(-NW-.05,-12.),(NW+.05,-12.),0,SV+.3,.7,.6)
    def tonoz(y0,y1):
        P=sivri(NW+.9);m=len(P);j=len(k.v);k.v+=[(a,y,SV+.6+b) for y in(y0,y1) for a,b in P];k.f+=[(j+i,j+i+1,j+m+i+1,j+m+i) for i in range(m-1)]
    tonoz(-18,-6.3);tonoz(5.7,10.5);k.ob('ictas2',33);t.ob('ictas2',20);t2.ob('ictas',21)
    # kubbe geçişi, kasnak, kubbe içi
    ZK=23.2;R=4.75;g=T();N=48
    for i in range(N):   # kare -> daire (pandantif yerine düz halka + dolgu)
        a,b=2*pi*i/N,2*pi*(i+1)/N;f=lambda a:(lambda q:(q*cos(a),q*sin(a)-.3))(6.2/max(abs(cos(a)),abs(sin(a))));j=len(g.v);p,q=f(a),f(b);g.v+=[(R*cos(a),R*sin(a)-.3,ZK),(R*cos(b),R*sin(b)-.3,ZK),(*q,ZK-2.4),(*p,ZK-2.4)];g.f.append((j,j+1,j+2,j+3))
    g.ob('ictas',34);g=T();n=12
    for i in range(n*4):   # pencereli kasnak
        a,b=2*pi*i/(n*4),2*pi*(i+1)/(n*4)
        for z0,z1 in(((ZK,ZK+1.6),(ZK+6,ZK+8)) if i%4==0 else ((ZK,ZK+8),)):j=len(g.v);g.v+=[(R*cos(a),R*sin(a)-.3,z0),(R*cos(b),R*sin(b)-.3,z0),(R*cos(b),R*sin(b)-.3,z1),(R*cos(a),R*sin(a)-.3,z1)];g.f.append((j,j+1,j+2,j+3))
    g.ob('ictas2',35);g=T();g.torna([(R*1.02,ZK+7.9),(R*.92,ZK+9.6),(R*.65,ZK+11.4),(R*.3,ZK+12.4),(.05,ZK+12.7)],0,-.3,36,None,False);g.ob('ictas',36);g=T();[g.torna([(R*.985,z),(R*.955,z+.13),(R*.985,z+.3)],0,-.3,36,None,False) for z in(ZK+.1,ZK+7.5)];g.ob('altins',36)
    # apsis: yarım silindir + nişler + yarım kubbe
    g=T();n=30;AR=4.6;yc=10.2
    for i in range(n):
        a,b=pi*i/n,pi*(i+1)/n;pen=i in(7,14,15,22);nis=i%3!=0
        for z0,z1 in(((1.2,1.6),(4.6,6.),(9.6,S1+1.)) if pen else ((1.2,1.6),(4.6,S1+1.))) if nis else ((1.2,S1+1.),):j=len(g.v);g.v+=[(AR*cos(a),yc+AR*sin(a),z0),(AR*cos(b),yc+AR*sin(b),z0),(AR*cos(b),yc+AR*sin(b),z1),(AR*cos(a),yc+AR*sin(a),z1)];g.f.append((j,j+1,j+2,j+3))
        if nis:j=len(g.v);R2=AR+.7;g.v+=[(R2*cos(a),yc+R2*sin(a),1.2),(R2*cos(b),yc+R2*sin(b),1.2),(R2*cos(b),yc+R2*sin(b),4.6),(R2*cos(a),yc+R2*sin(a),4.6)];g.f.append((j,j+1,j+2,j+3))
    for q in range(8):
        u0,u1=pi/2*q/8,pi/2*(q+1)/8
        for i in range(n):a,b=pi*i/n,pi*(i+1)/n;j=len(g.v);g.v+=[(AR*cos(u)*cos(e),yc+AR*cos(u)*sin(e),S1+1+AR*sin(u)) for u,e in((u0,a),(u0,b),(u1,b),(u1,a))];g.f.append((j,j+1,j+2,j+3))
    for i in range(n):   # nişlerin arkasını kapatan dış kabuk
        a,b=pi*i/n,pi*(i+1)/n;R2=AR+.72;j=len(g.v);g.v+=[(R2*cos(a),yc+R2*sin(a),1.),(R2*cos(b),yc+R2*sin(b),1.),(R2*cos(b),yc+R2*sin(b),5.4),(R2*cos(a),yc+R2*sin(a),5.4)];g.f.append((j,j+1,j+2,j+3))
        for q,q2 in((i,a),):
            if i%3!=1:j=len(g.v);e=a if i%3==1 or (i%3==2) else b;e=[a,b][1 if i%3==2 else 0] if i%3 else a;g.v+=[(AR*cos(e),yc+AR*sin(e),1.2),(R2*cos(e),yc+R2*sin(e),1.2),(R2*cos(e),yc+R2*sin(e),4.7),(AR*cos(e),yc+AR*sin(e),4.7)];g.f.append((j,j+1,j+2,j+3))
    T().kutu(-12,12,16.4,16.7,0,5.4).ob('ictas',39)
    g.ob('ictas',37);T().kutu(-4.7,4.7,9.0,15.4,0,1.2).ob('ictas2',38);T().kutu(-1.6,1.6,8.7,9.,0,.4).kutu(-1.6,1.6,8.85,9.02,.4,.8).ob('ictas2',38);[T().kutu(*sorted((s*4.5,s*10.6)),9.8,10.5,0,24).ob('ictas',39) for s in(-1,1)];g=T();P=sivri(NW+.0);g.kutu(-NW-1.6,-AR,9.8,10.3,0,24).kutu(AR,NW+1.6,9.8,10.3,0,24);g.ob('ictas',39)
    j=[((AR-.12)*cos(pi*i/20),9.9,S1+1+(AR-.12)*sin(pi*i/20)) for i in range(21)];v=j+[(x*1.3,9.9,24) for x,_,_ in j];ob('al',v,[(i,i+1,21+i+1,21+i) for i in range(20)],'ictas',39)
    T().kutu(-.9,.9,12.,13.1,1.2,2.3).ob('keten',60);T().kutu(-.07,.07,12.4,12.5,2.3,3.5).kutu(-.35,.35,12.4,12.5,2.95,3.08).ob('altins',60)
    for x,y in((-2.4,8.2),(2.4,8.2),(-3.0,-1.5),(3.,-1.5)):   # şamdanlar
        g=T();g.torna([(.30,0),(.26,.08),(.05,.2),(.05,1.5),(.22,1.6),(.22,1.66)],x,y,12);g.ob('altins',61);g=T();[g.torna([(.03,1.66),(.03,1.95),(.045,2.0),(.004,2.14)],x+.14*cos(q*2.1),y+.14*sin(q*2.1),7) for q in range(3)];g.ob('alev',62);isik((x,y,2.4),45,.12)
    halkA([(-2.2,-9.2,0,pi+.1),(1.5,-8.6,0,pi-.1),(2.3,-9.1,0,pi+.1),(-1.6,-4.5,0,pi+.1),(.9,-3.4,0,pi-.1),(1.8,-3.9,0,pi+.1),(-2.6,-2.6,0,pi),(-.2,-.5,0,pi),(2.7,.8,0,pi-.2),(-3.0,2.0,0,pi),(-6.9,-3,0,2.),(7,-1,0,-2.2)]);insan(0,10.8,1.2,.05,'altins',95,((.7,.35),(.7,.35)),1.72,0,.02,1.)
    for p,e in(((0,-3,17),420),((0,-12,11),260),((-7.6,-1,10),160),((7.6,-1,10),160),((0,9,9),160),((0,-.3,27),500)):isik(p,e,1.2,(1,.90,.74))
    bitir(dict(kemer=(0,-5.6,18.2),ayak=(-NW-.9,-6.9,6.),ayaks=(NW+.9,-6.9,6.),kubbe=(0,-.3,29),apsis=(0,14,8),mer=(0,0,6)),gunes=(-.70,-.30,.62),guc=6.,gg=1.25)
elif ad=='WA':
    r=random.Random(6);kam((-13.8,-40,5.4),(-.6,0,7.4),27);h0=lambda x,y:.2*noise.noise(Vector((x*.08,y*.08,1)))-.03;n=110;v=[(x,y,h0(x,y)) for y in(-60+i*190/(n-1) for i in range(n)) for x in(-120+j*240/(n-1) for j in range(n))];ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'bozkirY',6,False);daglar(-25)
    def tas_kule(x,y,R,H,p,bant=(),dis='tufs'):   # taş taş örülmüş yarım daire kule
        g=T();s=T();z=-.3;q=0
        while z<H-.1:
            h=min(H-z,r.uniform(.62,.82));n=int(2*pi*R/1.35);ka=any(a<z<b for a,b in bant)
            for i in range(n):
                a0,a1=2*pi*(i+.5*(q%2))/n,2*pi*(i+1+.5*(q%2))/n-.012;e=r.uniform(-.03,.03);hd=s if ka and i%2==0 else g;j=len(hd.v)
                for rr_ in(R+e,R-.6):hd.v+=[(x+rr_*cos(a),y+rr_*sin(a),zz) for a,zz in((a0,z+.012),(a1,z+.012),(a1,z+h-.012),(a0,z+h-.012))]
                hd.f+=[(j,j+1,j+2,j+3),(j,j+4,j+5,j+1),(j+3,j+2,j+6,j+7),(j,j+3,j+7,j+4),(j+1,j+5,j+6,j+2)]
            z+=h;q+=1
        g.torna([(R-.2,-.3),(R-.2,H)],x,y,24);n=int(2*pi*R/1.7);[g.kutu(x+(R-.3)*cos(a)-.42,x+(R-.3)*cos(a)+.42,y+(R-.3)*sin(a)-.32,y+(R-.3)*sin(a)+.32,H-.02,H+1.05) for a in(2*pi*i/n for i in range(n))];g.ob(dis,p);(s.ob('siyaht',p) if s.v else 0)
    def tas_duvar(x0,x1,y,H,kal,p,del_=None,m='tufs2'):
        g=T();z=-.3
        while z<H-.1:
            h=min(H-z,r.uniform(.6,.85));x=x0
            while x<x1-.05:
                w=min(x1-x,r.uniform(1.,1.9));w=x1-x if x1-x-w<.4 else w
                if not(del_ and x+w>del_[0] and x<del_[1] and z<del_[2]):tirtik(g,x+.012,x+w-.012,y-r.uniform(0,.05),y+.5,z+.012,z+h-.012,r,.02)
                x+=w
            z+=h
        for a,b,c in(((x0,x1,-.3),) if not del_ else ((x0,del_[0]-.2,-.3),(del_[1]+.2,x1,-.3),(del_[0]-.2,del_[1]+.2,del_[2]+.6))):g.kutu(a,b,y+.3,y+kal,c,H)
        n=int((x1-x0)/1.7);[g.kutu(x0+.3+i*(x1-x0)/n,x0+1.15+i*(x1-x0)/n,y+.02,y+.62,H-.02,H+1.) for i in range(n)];g.ob(m,p)
    tas_duvar(-60,-11,-13,4.6,1.4,20);tas_duvar(-1,90,-13,4.6,1.4,21)   # dış sur (kapı aralığı açık)
    for x in(-10.6,-1.2):tas_kule(x,-12.6,2.0,6.4,22)
    for x in(-26,14,29,45,62):tas_kule(x,-12.8,2.3,6.0,23)
    kx=-1.;tas_duvar(-70,100,0,10.5,2.6,24,(kx-2.1,kx+2.1,6.4),'tufs')   # iç sur
    g=T();R=2.1;N=12   # kapı kemeri
    for i in range(N):
        a,b=pi*i/N,pi*(i+1)/N-.02;j=len(g.v)
        for yy in(-.25,.6):g.v+=[(kx+q*cos(e),yy,4.3+q*sin(e)) for q,e in((R,a),(R,b),(R+.75,b),(R+.75,a))]
        g.f+=[(j,j+1,j+2,j+3),(j+3,j+2,j+6,j+7),(j,j+4,j+5,j+1),(j,j+3,j+7,j+4),(j+1,j+5,j+6,j+2)]
    [g.kutu(kx+s*2.45-.36,kx+s*2.45+.36,-.25,.6,0,4.3) for s in(-1,1)];g.ob('tufk',30);T().kutu(kx-2.1,kx+2.1,2.2,2.5,0,7).ob('koyu',31)
    g=T();s=T()   # kapı üstünde kırmızı-siyah taş kareler
    for i in range(8):
        for j in range(4):(g if (i+j)%2 else s).kutu(kx-2.+i*.5,kx-1.52+i*.5,-.10,.1,7.7+j*.5,8.18+j*.5)
    g.ob('tufk',32);s.ob('siyaht',32)
    for x in(kx-6.2,kx+6.2):tas_kule(x,-.8,3.7,15.,34+(x>kx),((8.6,9.7),))
    for i,x in enumerate((-20.5,-34,18.5,32,46,60)):tas_kule(x,-.6,3.3,13.4,36+i%4,((7.6,8.4),) if i%2 else ())
    t=T();k=T()
    for x,s in((kx-6.2,-1),(26,1),(-19,1)):   # siyah taştan haç bezemesi yerine sade kuşak
        pass
    for x,y,h in((-16,14,13),(18,16,14),(30,20,12)):t.kutu(x-5,x+5,y-4,y+4,0,h-1.5)
    t.ob('evt',50);kucuk((12,40,2),0,52,'tam',9.,'tufs')
    w=T();P=[(-11,-60),(-8,-34),(-6,-14),(-2,-7),(kx,-1),(kx,4)]
    for (xa,ya),(xb,yb) in zip(P,P[1:]):
        N=max(2,int(math.hypot(xb-xa,yb-ya)/1.5));d=math.hypot(xb-xa,yb-ya);p,q=-(yb-ya)/d*1.9,(xb-xa)/d*1.9
        for i in range(N):
            j=len(w.v)
            for e in(i/N,(i+1)/N):x,y=xa+(xb-xa)*e,ya+(yb-ya)*e;w.v+=[(x-p,y-q,h0(x,y)+.07),(x+p,y+q,h0(x,y)+.07)]
            w.f.append((j,j+1,j+3,j+2))
    w.ob('toprakd',14)
    deve(-7.6,-26,0,pi-.12,80);deve(-6.4,-20.2,0,pi-.15,81);deve(-3.6,-8.6,0,pi-.7,82)
    halkA([(-9.4,-25,0,pi),(-4.6,-19.6,0,pi-.2),(2.9,-3.2,0,pi),(5.4,-3.8,0,.2),(-1.2,-8.8,0,pi-.6),(9,-8,0,1.4),(10.3,-8.4,0,-1.6),(-12.5,-21,0,2.),(1,-18,0,-2.5),(2.2,-18.6,0,2.4),(16,-19,0,1.6),(17.4,-19.4,0,-1.5)]);[halkA([(x,1.1,10.5,.1*i)]) for i,x in enumerate((-12,-10,15,18))]
    G=[(r.uniform(-40,60),r.choice((r.uniform(-34,-14),r.uniform(-11,-3.))),0) for _ in range(800)];otlar([(x,y,h0(x,y)) for x,y,_ in G if abs(x+8+(-y-14)*.12*0)>5 and not(-9<x<8 and y>-14)],r,.42)
    bitir(dict(ic=(20,-0,10.),dis=(20,-13,4.8),kapi=(kx,-.2,4),kule=(kx+6.2,-3.,14),kule2=(kx-6.2,-3,14),kare=(kx,-.1,8.7),mer=(kx,0,5)),gunes=(-.62,-.58,.50),guc=4.2,gg=.85)
elif ad=='KA':
    r=random.Random(7);kam((-3,-50,23),(1.,6,9.5),26)
    def hk(x,y):   # boğaz: su z=0; iki yanda bazalt basamaklı yamaç
        ky=(4-y)*.24 if y<4 else 5*math.sin((y-4)*.04);d=abs(x-ky)-15.5;n_=noise.noise(Vector((x*.07,y*.07,3)));n2=noise.noise(Vector((x*.25,y*.25,8)))
        if d<0:return -1.6*min(1,-d/4)
        yol_=11.8*math.exp(-((y-4)/7)**4)*(1 if d<18 else 0)
        z=min(34,(d*1.05+n_*5*min(1,d/6))) if d<60 else 34+n_*3
        bs=5.5;b=math.floor(z/bs)*bs+bs*min(1,max(0,((z/bs)%1-.35)/.35));z=z*.35+b*.65+n2*.7*min(1,d/3);return max(.25*min(1,d/2),z)
    X=[-90+i*1. for i in range(181)];Y=[-56+i*1.3 for i in range(170)];nx=len(X);v=[(x,y,hk(x,y)) for y in Y for x in X];f=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Y)-1) for i in range(nx-1)];dik=lambda q:max(v[i][2] for i in q)-min(v[i][2] for i in q)>1.1;ob('yam',v,[q for q in f if not dik(q)],'bozkirY',6,False);ob('kay',v,[q for q in f if dik(q)],'ucurum',6,False)
    v=[];n=60;[v.append((-40+80*i/n,-56+j*3.4,.10+.05*sin(i*1.1+j*.9)+.04*sin(j*2.3-i*.6))) for j in range(64) for i in range(n+1)];ob('su',v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(63) for i in range(n)],'su',8,False);daglar(20)
    U=16.5;K_=3.1;g=T();s=T();n=34   # kemer: tek tek kilit taşları
    for i in range(n):
        a,b=pi*i/n,pi*(i+1)/n-.008;j=len(g.v)
        for y in(-K_-.08,K_+.08):g.v+=[(q*cos(e),4+y,.4+q2*sin(e)) for q,q2,e in((U,11.2,a),(U,11.2,b),(U+1.1,12.3,b),(U+1.1,12.3,a))]
        g.f+=[(j,j+1,j+2,j+3),(j+4,j+7,j+6,j+5),(j,j+4,j+5,j+1),(j+3,j+2,j+6,j+7),(j,j+3,j+7,j+4),(j+1,j+5,j+6,j+2)]
    g.ob('tufk',40);z=.0;H=lambda x:13.6+1.0*(1-(x/27)**2)
    while z<14.6:   # alın duvarı taşları
        h=.72;x=-27
        while x<27:
            w=min(27-x,r.uniform(1.1,1.9));c=x+w/2;ust=12.3*math.sqrt(max(0,1-(c/(U+1.1))**2))+.4
            if (abs(c)>U+1.1 or z+.35>ust) and z+h<H(c)+.4:
                for y0,y1 in((4-K_,4-K_+.5),(4+K_-.5,4+K_)):tirtik(s,x+.012,x+w-.012,y0-(r.uniform(0,.05) if y0<4 else 0),y1,z+.012,z+h-.012,r,.02)
            x+=w
        z+=h
    for i in range(54):x=-27+i;s.kutu(x,x+1.01,4-K_+.4,4+K_-.4,max(0,(12.3*math.sqrt(max(0,1-((x+.5)/(U+1.1))**2))+.4) if abs(x+.5)<U+1.1 else -1)-.0,H(x+.5));[s.kutu(x+.02,x+.98,4+q-.22,4+q+.22,H(x+.5)-.05,H(x+.5)+.85) for q in(-K_+.22,K_-.22)]
    s.ob('tufs2',41)
    for sx in(-1,1):   # köprü başı kuleleri
        t=T();c=sx*30.5;t.kutu(c-3.8,c+3.8,-.2,8.2,4,20.5);[t.kutu(c-3.8+i*1.62,c-2.9+i*1.62,q-.3,q+.3,20.45,21.5) for i in range(5) for q in(0.1,7.9)];t.ob('tufs',42);k=T().kutu(c-sx*3.9-.06,c-sx*3.9+.06,2.4,5.6,13.6,17.4).kutu(c-.4,c+.4,-.28,-.1,16,18);k.ob('koyu',43)
    for i in range(5):x=-15.5+i*6.4;deve(x,4.+.2*(i%2),H(x)+.02,pi/2,80+i)
    halkA([(-18.5,3.4,H(-18.5),pi/2),(-12.2,5.,H(-12),pi/2),(.6,3.,H(0),pi/2),(13.4,3.3,H(13),pi/2),(20.5,4.4,H(20),-pi/2)])
    # tepede şehir: sur, katedral, evler
    y0=70;t=T();x=-44
    for i in range(9):t.torna([(2.6,28),(2.5,42),(2.6,43)],-88+i*8.4,44+i*6.,14)
    for i in range(8):a=(-88+i*8.4,44+i*6.);j=len(t.v);b=(a[0]+8.4,a[1]+6.);t.v+=[(*a,28),(*b,28),(*b,40),(*a,40)];t.f.append((j,j+1,j+2,j+3))
    t.ob('tufs',44);T().torna([(31,0),(28,14),(25.5,27),(24,33.4)],-43,92,13,lambda a,q:1+.05*sin(3*a+q*.3)+.03*sin(7*a-q*.5)).ob('ucurum',6);katedral((-43,92,33.5),.5,'tam',50);kucuk((-26,104,33),0,64,'tam',5.,'tufk')
    P=[]
    t=T()
    for _ in range(150):y=r.uniform(-50,60);x=((4-y)*.24 if y<4 else 5*math.sin((y-4)*.04))+r.uniform(-13,13);w=r.uniform(.6,2.6);t.kutu(x-w,x+w,y-.05,y+.05,.1,.17)
    t.ob('keten',8);p=[(-7.5,-27),(-8.3,-28),(-11,-22)];halkA([(x,y,hk(x,y),g) for (x,y),g in zip(p,(2.0,1.6,.6))])
    for _ in range(2600):
        x,y=r.uniform(-50,50),r.uniform(-46,60)
        if abs(x-((4-y)*.24 if y<4 else 0))<17.5 or abs(y-4)<4.6 and abs(x)<36:continue
        P.append((x,y,hk(x,y)))
    otlar(P,r,.55);agac([(x,y,hk(x,y)-.2,h) for x,y,h in((-20,-24,5),(-15,-34,4.4),(27,-10,5.5),(-27,22,6),(23,24,5),(34,-26,6),(-24,38,5.5))]);t=T()
    for _ in range(150):y=r.uniform(-46,70);x=((4-y)*.24 if y<4 else 5*math.sin((y-4)*.04))+r.choice((-1,1))*r.uniform(14.4,19);s_=r.uniform(.3,1.4);tirtik(t,x-s_*.6,x+s_*.6,y-s_*.5,y+s_*.5,-.5,hk(x,y)+s_*.55,r,.14)
    t.ob('bazalt',45)
    bitir(dict(kemer=(0,.8,12.),kervan=(.0,4,17),su=(0,-20,.2),mer=(0,4,8),kat=(-43,92,66)),gunes=(-.45,-.66,.60),guc=4.2,gg=.85)
