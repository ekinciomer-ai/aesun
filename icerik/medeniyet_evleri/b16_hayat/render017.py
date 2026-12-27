"""Bölüm 16 · Osmanlı hayatlı evi, Safranbolu. VH bugün uçuş, GH bugün geniş, UH 1820 geniş, DH ev tamam, KH ön duvar kalkmış kesit,
OH oda gündüz, NH oda akşam (yatak serili), CH dolap kapalı, AH dolap açık (gusülhane), LH dönme dolap. Cephe y=0, sokak -Y. Plan ve eşya temsilîdir."""
from ortak import *
import numpy as np
for a,c in dict(tasev=(.70,.64,.53),tasev2=(.60,.54,.44),kirecb=(.93,.90,.83),kirecb2=(.90,.84,.72),kahve=(.33,.19,.10),kahve2=(.45,.27,.14),ceviz=(.50,.30,.15),cam_=(.62,.60,.44),kup=(.68,.36,.20),bakir=(.76,.40,.18),saman=(.86,.70,.32),kerp=(.66,.49,.32),hali1=(.62,.14,.10),hali2=(.14,.22,.38),hali3=(.88,.72,.40),yastik=(.70,.20,.14),dosek=(.92,.86,.74),yorgan=(.24,.40,.50),kursun=(.52,.55,.58),asfalt=(.36,.36,.37),toprakd=(.72,.60,.42),esek=(.46,.40,.36),inek=(.62,.36,.18),deve=(.76,.58,.34),at=(.40,.23,.12),mor=(.45,.20,.36),yesil=(.30,.44,.28),mavi=(.22,.38,.55),gul=(.80,.42,.40),beton=(.82,.80,.76),cini=(.20,.50,.58),alev=(1.,.55,.10),tavan=(.60,.38,.20),tarlah=(.52,.56,.24),beyazh=(.95,.94,.92),kirmiziA=(.72,.12,.10),karanlik=(.10,.075,.055)).items():M[a]=mat(a,c,.9,o=.7)
karis('cimh',(.46,.51,.21),(.60,.56,.30),.05);karis('sokakh',(.70,.62,.49),(.62,.54,.42),.3);karis('tasduv',(.72,.66,.55),(.58,.52,.43),1.4)
class G(dict):
    def __missing__(s,k):s[k]=L();return s[k]
    def koy(s,x=0,y=0,z=0,a=0):
        for (m,p),t in s.items():
            if t.v:t.tasi(x,y,z,a).ob(m,p)
def yer(x,y,g,p):c,q=cos(g),sin(g);return(x+p[0]*c-p[1]*q,y+p[0]*q+p[1]*c,p[2])
def kirma(t,x0,x1,y0,y1,z,h,ad=.6):   # kırma (dört yana eğimli) kiremit çatı
    m=(y0+y1)/2;k=min((y1-y0)/2,(x1-x0)/2-.3);a,b=x0+k,x1-k
    for p,q,n in(((x0,y0,x1,y0),(a,m,b,m),(x1-x0)),((x1,y1,x0,y1),(b,m,a,m),(x1-x0)),((x1,y0,x1,y1),(b,m,b,m+.01),(y1-y0)),((x0,y1,x0,y0),(a,m+.01,a,m),(y1-y0))):egim(t,p,q,z,z+h,int(n/ad))
    n=len(t.v);t.v+=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)];t.f.append((n+3,n+2,n+1,n))
def pencere(g,x,y,z,w,h,p,yan=0,kafes=False):   # y düzleminde (yan: x düzleminde) ahşap çerçeveli pencere
    def K(m,a,b,d0,d1,u,v):g[m,p].kutu(a,b,y+d0,y+d1,u,v) if not yan else g[m,p].kutu(*sorted((x+yan*d0*-1,x+yan*d1*-1)),y+a-x,y+b-x,u,v)
    K('cam_',x-w/2,x+w/2,-.03,.02,z,z+h)
    for a,b in((x-w/2-.09,x-w/2+.03),(x+w/2-.03,x+w/2+.09)):K('kahve',a,b,-.09,.03,z-.06,z+h+.06)
    for u in(z-.10,z+h):K('kahve',x-w/2-.14,x+w/2+.14,-.12,.03,u,u+.10)
    K('kahve',x-.025,x+.025,-.06,.03,z,z+h);K('kahve',x-w/2,x+w/2,-.06,.03,z+h*.5-.025,z+h*.5+.025)
def konak(x,y,z,g_,pid,w,d,r,kat=3,sv='kirecb',yakin=False):
    g=G();h0,h1,h2=2.8,2.6,3.1;c=.75;n=max(3,int(w/1.75))
    g['tasduv',pid].kutu(-w/2,w/2,0,d,-7,h0);g['kahve2',pid].kutu(-.75,.75,-.06,.02,0,2.2);g['kahve',pid].kutu(-.9,.9,-.1,.02,2.2,2.38)
    zz=h0
    for k in range(kat-1):
        h=(h1,h2)[k] if kat==3 else h2;o=c if k==kat-2 else .0;y0=-o
        g[sv,pid+1].kutu(-w/2-o*.5,w/2+o*.5,y0,d,zz,zz+h)
        for u in(zz-.02,zz+h-.16):g['kahve',pid].kutu(-w/2-o*.5-.05,w/2+o*.5+.05,y0-.05,d+.05,u,u+.18)
        for s in(-1,1):g['kahve',pid].kutu(*sorted((s*(w/2+o*.5+.05),s*(w/2+o*.5-.14))),y0-.05,y0+.12,zz,zz+h)
        for i in range(n):pencere(g,-w/2+(i+.5)*w/n,y0,zz+.75,.72,h-1.35,pid+1)
        for s in(-1,1):
            for j in range(int(d/2.4)):
                X=s*(w/2+o*.5);Y=y0+1.3+j*2.2
                g['cam_',pid+1].kutu(*sorted((X-s*.02,X+s*.03)),Y-.34,Y+.34,zz+.75,zz+h-.6);g['kahve',pid+1].kutu(*sorted((X-s*.02,X+s*.07)),Y-.44,Y-.32,zz+.7,zz+h-.55).kutu(*sorted((X-s*.02,X+s*.07)),Y+.32,Y+.44,zz+.7,zz+h-.55).kutu(*sorted((X-s*.02,X+s*.08)),Y-.46,Y+.46,zz+h-.62,zz+h-.5).kutu(*sorted((X-s*.02,X+s*.08)),Y-.46,Y+.46,zz+.66,zz+.76)
        if o:
            for i in range(n+1):X=-w/2+.15+i*(w-.3)/n;kapsul(g['kahve',pid],(X,.05,zz-.9),(X,-o+.1,zz-.03),.07,.07,6)
        zz+=h
    o=c+.95;kirma(g['kiremit',pid+2],-w/2-o,w/2+o,-o,d+.95,zz,min(w,d)*.20,.62)
    if r.random()<.8:g['tasev',pid+2].kutu(w*.18,w*.18+.6,d*.55,d*.55+.6,zz,zz+min(w,d)*.2+1.1);g['kiremit',pid+2].kutu(w*.18-.1,w*.18+.7,d*.55-.1,d*.55+.7,zz+min(w,d)*.2+1.1,zz+min(w,d)*.2+1.25)
    g.koy(x,y,z,g_);return zz
def kubbe(t,x,y,z,R,k=22):t.torna([(R*cos(pi/2*i/8)+.001,z+R*.82*sin(pi/2*i/8)) for i in range(9)],x,y,k)
def cami(x,y,z,pid):
    g=G();g['tasduv',pid].kutu(-9,9,-9,9,-6,8).kutu(-7.5,7.5,-7.5,7.5,8,10.5);t=g['tasduv',pid];t.torna([(7.2,10.5),(7.2,12)],0,0,16);kubbe(g['kursun',pid+1],0,0,12,7.4)
    for i in range(5):kubbe(g['kursun',pid+1],-7.2+i*3.6,-11.2,5.6,1.8,14)
    g['tasduv',pid].kutu(-9,9,-13,-9,5.2,5.6);[g['mermer',pid].torna([(.3,0),(.25,.3),(.24,4.6),(.4,5.2)],-9+i*3.6,-12.7,10) for i in range(6)]
    for s in(-1,1):
        for zz in(2.2,5.4):[g['cam_',pid+1].kutu(i*4-.6,i*4+.6,-9.03,-8.9,zz,zz+1.9).kutu(*sorted((s*9.03,s*8.9)),i*4-.6,i*4+.6,zz,zz+1.9) for i in(-1.5,-.5,.5,1.5)]
    t=g['kirecb',pid+2];t.kutu(9.2,11.8,-8.6,-6,-6,8);t.torna([(1.25,8),(.95,9.4),(.9,20),(1.5,20.8),(1.5,21.8),(.85,21.8),(.8,25)],10.5,-7.3,16);g['kursun',pid+1].torna([(1.05,25),(.02,31)],10.5,-7.3,16);g.koy(x,y,z,.12)
def han(x,y,z,pid):   # avlulu kervansaray
    g=G();t=g['tasduv',pid];W=17
    for a in((-W,W,-W,-W+6),(-W,W,W-6,W),(-W,-W+6,-W+6,W-6),(W-6,W,-W+6,W-6)):t.kutu(*a,-6,8.2)
    for i in range(9):
        for a,b in((-W+2.2+i*3.7,-W+3),(-W+2.2+i*3.7,W-3)):kubbe(g['kursun',pid+1],a,b,8.2,1.45,12)
        if 0<i<8:[kubbe(g['kursun',pid+1],e*(W-3),-W+2.2+i*3.7,8.2,1.45,12) for e in(-1,1)]
        for zz in(4.9,):g['karanlik',pid+1].kutu(-W+2.2+i*3.7-.45,-W+2.2+i*3.7+.45,-W-.03,-W+.1,zz,zz+1.5);g['karanlik',pid+1].kutu(-W-.03,-W+.1,-W+2.2+i*3.7-.45,-W+2.2+i*3.7+.45,zz,zz+1.5)
        g['karanlik',pid+1].kutu(-W+7.4+i*2.3,-W+8.8+i*2.3,W-6.04,W-5.9,.3,3.2).kutu(-W+7.4+i*2.3,-W+8.8+i*2.3,W-6.04,W-5.9,4.4,7) if i<9 else 0
    t.kutu(-3,3,-W-1.2,-W,-6,9);g['karanlik',pid+1].kutu(-1.5,1.5,-W-1.24,-W-1.1,-1,4);g.koy(x,y,z,-.10)
def hayvan(x,y,z,g,tip='esek',pid=94,yuk=True):
    B,by,bk,ln,m=dict(esek=(1.02,.24,.42,.55,'esek'),at=(1.38,.30,.62,.75,'at'),inek=(1.22,.34,.22,.75,'inek'),deve=(1.85,.36,.95,.85,'deve'))[tip]
    t=L();K=lambda p,q,a,b:kapsul(t,p,q,a,b,10);K((0,ln,B),(0,-ln,B+.02),by,by*1.02)
    for sx in(-1,1):
        for yy in(-ln*.88,ln*.88):K((sx*by*.55,yy,B-.05),(sx*by*.55,yy+.03,B*.45),by*.34,by*.20);K((sx*by*.55,yy+.03,B*.45),(sx*by*.55,yy,.04),by*.20,by*.17)
    hy=-ln-.32;hz=B+bk
    if tip=='deve':K((0,-ln,B-.05),(0,-ln-.55,B-.1),.22,.17);K((0,-ln-.55,B-.1),(0,-ln-.62,hz),.17,.12);hy=-ln-.62;t.torna([(.42,B+.15),(.34,B+.45),(.12,B+.68),(.01,B+.70)],0,.05,12)
    else:K((0,-ln+.05,B+.05),(0,hy,hz),by*.68,by*.45)
    K((0,hy+.06,hz+.02),(0,hy-.34,hz-.14),by*.50,by*.32)
    for s in(-1,1):K((s*.07,hy+.05,hz+.06),(s*.11,hy+.05,hz+(.32 if tip=='esek' else .20)),.04,.018)
    K((0,ln+.12,B+.08),(0,ln+.24,B*.5),.05,.03);t.tasi(x,y,z,g).ob(m,pid,False);t=L()
    [t.torna([(.001,-.02),(.02,0),(.001,.02)],s*by*.42,hy-.06,7) for s in(-1,1)];n0=len(t.v);t.v=[(X,Y,Z+hz+.02) for X,Y,Z in t.v];t.ob('koyu',pid) if 0 else t.tasi(x,y,z,g).ob('koyu',pid)
    if yuk:
        t=L();u=L()
        for s in(-1,1):kapsul(t,(s*(by+.18),ln*.55,B+.02),(s*(by+.18),-ln*.45,B+.02),.22,.22,10)
        t.tasi(x,y,z,g).ob('saman' if pid%2 else 'dosek',pid,False);u.kutu(-by-.2,by+.2,-ln*.5,ln*.6,B+by-.02,B+by+.06);u.tasi(x,y,z,g).ob('hali1',pid)
def sac_ac(x,y,z,g,b,n0):   # kadın ve çocukta saçın çeneyi kaplayan önünü aç
    import bmesh
    for o in OB[n0:]:
        if o.data.materials[0]!=M['sac']:continue
        bm=bmesh.new();bm.from_mesh(o.data);c,s=cos(g),sin(g);bmesh.ops.delete(bm,geom=[v for v in bm.verts if -(v.co.x-x)*s+(v.co.y-y)*c<b*.020 and v.co.z-z<b*.950],context='VERTS');bm.to_mesh(o.data);bm.free()
def kisi(x,y,z,g,i=0,kad=False,k=0,b=1.66,e=0):
    P=(((.12,-.5),(.12,-.5)),((.80,.02),(.12,-.5)),((.55,-.12),(.55,-.12)),((.12,.7),(.12,-.5)))[k]
    ren=(('mor','gul','mavi','yesil','kirmiziA','hali3') if kad else ('mavi','kirmiziA','yesil','ceviz','hali2','mor'))[i%6];t=L()
    [t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.030)),-b*.0555,-b*.046,b*.9345,b*.9385)
    if kad:t.kutu(-b*.010,b*.010,-b*.0545,-b*.045,b*.8885,b*.8915)
    else:t.kutu(-b*.024,b*.024,-b*.0590,-b*.045,b*.8955,b*.9035)
    t.tasi(x,y,z,g).ob('sac',98);n0=len(OB);insan(x,y,z,g,ren,90+i%6,P,b,e,.08,.98);sac_ac(x,y,z,g,b,n0) if kad else None;t=L()
    if kad:   # başörtüsü
        n=len(t.v);A=[-pi/2+.62+i2*(2*pi-1.24)/20 for i2 in range(21)]
        for r_,zz in((.115,.77),(.086,.82),(.074,.86),(.077,.91),(.074,.955),(.050,.995),(.004,1.010)):t.v+=[(b*r_*cos(a),b*(r_*sin(a)+.010),b*zz) for a in A]
        t.f+=[(n+j*21+q,n+j*21+q+1,n+j*21+22+q,n+j*21+21+q) for j in range(6) for q in range(20)];t.tasi(x,y,z,g).ob('beyazh' if i%2 else 'hali3',90+i%6,False)
    else:   # sarık + kuşak
        t.torna([(b*.056,b*.945),(b*.080,b*.955),(b*.086,b*.985),(b*.070,b*1.015),(b*.03,b*1.025)],0,b*.006,18,lambda a,q:1+.05*sin(5*a+q*30));t.tasi(x,y,z,g).ob('beyazh',90+i%6,False);t=L();t.torna([(b*.030,b*1.02),(b*.028,b*1.055),(.004,b*1.06)],0,b*.006,12);t.tasi(x,y,z,g).ob('kirmiziA',90+i%6,False);t=L();t.torna([(b*.098,b*.565),(b*.104,b*.60),(b*.096,b*.635)],0,0,20,lambda a,q:1-.28*abs(sin(a)));t.tasi(x,y,z,g).ob('hali3',90+i%6,False)
def oturan(x,y,z,g,i=0,kad=False,sedir=True):   # bağdaş kurmuş ya da sedirde oturan
    ren=(('mor','gul','mavi','yesil') if kad else ('mavi','kirmiziA','yesil','ceviz'))[i%4];te=L();gi=L();sa=L();bo=L()
    gi.torna([(.24,0),(.25,.10),(.17,.26),(.17,.42),(.19,.52),(.07,.60)],0,.05,20,lambda a,q:1-.24*abs(sin(a)))
    for s in(-1,1):
        kapsul(gi,(s*.12,0,.12),(s*.34,-.30,.12),.12,.10,10);kapsul(gi,(s*.34,-.30,.11),(-s*.05,-.42,.09),.10,.07,10)
        di=(s*.28,-.06,.27);kapsul(gi,(s*.18,.05,.50),di,.062,.052);kapsul(te,di,(s*.14,-.34,.25),.04,.03)
    te.torna([(.05,.56),(.048,.68)],0,.05,12);te.torna([(.004,.655),(.058,.675),(.083,.72),(.090,.77),(.083,.83),(.004,.88)],0,.03,18);kapsul(te,(0,-.055,.775),(0,-.075,.735),.011,.018,7)
    for s in(-1,1):sa.kutu(*sorted((s*.016,s*.050)),-.064,-.03,.798,.806);sa.kutu(*sorted((s*.024,s*.040)),-.066,-.03,.768,.782)
    sa.kutu(*((-.018,.018,-.062,-.03,.706,.711) if kad else (-.042,.042,-.066,-.03,.716,.731)))
    if kad:
        n=len(bo.v);A=[-pi/2+.62+q*(2*pi-1.24)/20 for q in range(21)]
        for r_,zz in((.19,.53),(.14,.61),(.112,.67),(.112,.76),(.105,.84),(.072,.895),(.004,.915)):bo.v+=[(r_*cos(a),r_*sin(a)+.045,zz) for a in A]
        bo.f+=[(n+j*21+q,n+j*21+q+1,n+j*21+22+q,n+j*21+21+q) for j in range(6) for q in range(20)]
    else:bo.torna([(.092,.815),(.135,.83),(.142,.88),(.115,.93),(.05,.945)],0,.035,18,lambda a,q:1+.05*sin(5*a+q*30))
    for q,m in((te,'ten'),(gi,ren),(sa,'sac'),(bo,'beyazh' if (not kad or i%2) else 'hali3')):q.tasi(x,y,z,g).ob(m,90+i%6,False)
def testi(t,x,y,z,s=1.):t.torna([(.05*s,z),(.12*s,.08*s+z),(.16*s,.24*s+z),(.11*s,.38*s+z),(.05*s,.44*s+z),(.075*s,.52*s+z)],x,y,12)
def kup_(t,x,y,z,s=1.):t.torna([(.10*s,z),(.26*s,.22*s+z),(.32*s,.50*s+z),(.27*s,.78*s+z),(.16*s,.94*s+z),(.20*s,1.0*s+z)],x,y,14)
def hali(x0,x1,y0,y1,z,pid,a='hali1',b='hali2'):
    T().kutu(x0,x1,y0,y1,z,z+.02).ob(a,pid);t=T();w,h=x1-x0,y1-y0;t.kutu(x0+.12,x1-.12,y0+.12,y1-.12,z+.02,z+.026);t.ob(b,pid);t=T();t.kutu(x0+.24,x1-.24,y0+.24,y1-.24,z+.026,z+.032);t.ob(a,pid);t=T();n=max(2,int(h/.55))
    for i in range(n):
        c=y0+.3+(i+.5)*(h-.6)/n;k=len(t.v);m=(x0+x1)/2;q=(h-.6)/n*.42;t.v+=[(m-w*.24,c,z+.036),(m,c-q,z+.036),(m+w*.24,c,z+.036),(m,c+q,z+.036)];t.f.append((k,k+1,k+2,k+3))
    t.ob('hali3',pid)
def ocak(g,x,y,z,p,w=1.3,h=2.3):   # davlumbazlı ocak, arka duvar y
    t=g['kirecb',p];t.kutu(x-w/2,x-w/2+.2,y-.55,y,z,z+1.15).kutu(x+w/2-.2,x+w/2,y-.55,y,z,z+1.15);k=len(t.v);t.v+=[(x-w/2-.08,y-.68,z+1.15),(x+w/2+.08,y-.68,z+1.15),(x+w/2+.08,y,z+1.15),(x-w/2-.08,y,z+1.15),(x-w*.2,y-.2,z+h),(x+w*.2,y-.2,z+h),(x+w*.2,y,z+h),(x-w*.2,y,z+h)];t.f+=[(k+3,k+2,k+1,k),(k,k+1,k+5,k+4),(k+1,k+2,k+6,k+5),(k+3,k,k+4,k+7),(k+4,k+5,k+6,k+7)]
    g['kahve',p].kutu(x-w/2-.14,x+w/2+.14,y-.74,y,z+1.08,z+1.17);g['karanlik',p].kutu(x-w/2+.2,x+w/2-.2,y-.08,y-.02,z,z+1.1);g['tasev',p].kutu(x-w/2,x+w/2,y-.75,y,z,z+.07)
    [g['alev',p].torna([(.03,z+.10),(.09,z+.2),(.05,z+.36),(.004,z+.5)],x-.15+i*.15,y-.3+.04*(i%2),8) for i in range(3)];[kapsul(g['kahve2',p],(x-.3,y-.35+i*.1,z+.10),(x+.3,y-.25-i*.05,z+.12),.05,.05,7) for i in range(3)]
W5=5.5;K1,K2,K3=3.0,5.65,9.1;CK=.9;DR=8.
P1=[(x-.4,x+.4,K1+.75,K1+2.1) for x in(-4.4,-2.9,-.7,.9,2.9,4.4)];P2=[(x-.4,x+.4,K2+.75,K2+2.75) for x in(-4.7,-3.6,-2.5,-.75,.35,2.4,3.5,4.6)]
def on_ev():   # kalkan ön yüz: 30-34
    T().duvar(-W5,W5,0,K1-.1,[(-.95,.95,0,2.35),(-4.1,-2.9,1.6,2.2),(3.2,4.4,1.6,2.2)],0,.55).ob('tasduv',30);t=T();k=T()
    k.kutu(-.95,-.02,.05,.14,0,2.3).kutu(.02,.95,.05,.14,0,2.3);k.kutu(-4.1,-2.9,.2,.25,1.6,2.2).kutu(3.2,4.4,.2,.25,1.6,2.2);k.ob('kahve2',32);k=T();k.kutu(-1.15,1.15,-.08,.2,2.35,2.55);[k.kutu(s*.98-.1,s*.98+.1,-.06,.2,0,2.4) for s in(-1,1)];[k.kutu(-4.1+i*.2,-4.06+i*.2,-.02,.05,1.6,2.2).kutu(3.2+i*.2,3.24+i*.2,-.02,.05,1.6,2.2) for i in range(7)]
    t.duvar(-W5,W5,K1,K2,P1,.02,.25);t.duvar(-W5-.0,W5+.0,K2,K3,P2,-CK,-CK+.23);t.ob('kirecb',31)
    for u,y in((K1-.12,.0),(K2-.16,-.02),(K2+.02,-CK-.05),(K3-.2,-CK-.05)):k.kutu(-W5-.06,W5+.06,y-.05,y+.2,u,u+.18)
    for s in(-1,1):k.kutu(*sorted((s*(W5+.06),s*(W5-.16))),-.04,.2,K1,K2).kutu(*sorted((s*(W5+.06),s*(W5-.16))),-CK-.05,-CK+.2,K2,K3)
    for x in(-1.75,1.75):k.kutu(x-.09,x+.09,-.02,.2,K1,K2).kutu(x-.09,x+.09,-CK-.03,-CK+.2,K2,K3)
    for i in range(8):X=-5.2+i*10.4/7;kapsul(k,(X,.0,K2-1.05),(X,-CK+.12,K2-.04),.075,.075,7)
    k.kutu(-W5,W5,-CK,.0,K2-.07,K2+.03);k.ob('kahve',33);g=G()
    for i,(a,b,z0,z1) in enumerate(P1+P2):
        y=.02 if i<len(P1) else -CK;pencere(g,(a+b)/2,y,z0,b-a,z1-z0,34)
        for s in(-1,1):   # açık kepenk
            if (i*2+(s>0))%3 or i>=len(P1):
                if i>=len(P1) and (i+(s>0))%4==0:continue
            g['kahve2',34].kutu(*sorted(((a if s<0 else b)+s*.10,(a if s<0 else b)+s*(.10+.31))),y-.075,y-.03,z0,z1)
        n=6;[g['kahve2',34].kutu(a+j*(b-a)/n-.012,a+j*(b-a)/n+.012,y-.10,y-.075,z0,(z0+z1)/2) for j in range(n+1)];[g['kahve2',34].kutu(a,b,y-.105,y-.08,z0+j*.11,z0+j*.11+.022) for j in range(int((z1-z0)/2/.11)+1)]
    g.koy()
def govde():
    g=G()
    for s in(-1,1):
        g['tasduv',36].kutu(*sorted((s*W5,s*(W5-.5))),.02,DR,-1,K1-.1);g['kirecb',37].kutu(*sorted((s*W5,s*(W5-.2))),.03,DR,K1,K2-.02).kutu(*sorted((s*W5,s*(W5-.2))),-CK+.02,DR,K2-.02,K3)
        for z0,z1,y0 in((K1,K2,.02),(K2,K3,-CK+.01)):   # kesilen kenarda ahşap iskelet + kerpiç
            g['kahve',38].kutu(*sorted((s*(W5+.03),s*(W5-.23))),y0-.02,y0+.16,z0,z1)
    g['tasduv',36].kutu(-W5,W5,DR,DR+.4,-1,K1-.1);g['kirecb',37].kutu(-W5,W5,DR,DR+.25,K1,K3);g['toprakd',35].kutu(-W5+.4,W5-.4,.0,DR,-.3,.03)
    for z,y0 in((K1,.02),(K2,-CK+.02),(K3,-CK+.02)):
        g['kahve2',38].kutu(-W5+.05,W5-.05,y0,DR,z-.10,z);[g['kahve',38].kutu(x-.09,x+.09,y0-.02,DR,z-.30,z-.10) for x in np.linspace(-5.2,5.2,15)]
    for z0,z1,xs,y0 in((0,K1-.3,(-1.75,1.75),.1),(K1,K2-.3,(-1.75,1.75),.03),(K2,K3-.3,(-1.75,1.75),-CK+.03)):
        for x in xs:(g['tasduv',39] if z0==0 else g['kirecb2',39]).kutu(x-.1,x+.1,y0,DR,z0,z1);g['kahve',38].kutu(x-.12,x+.12,y0-.03,y0+.13,z0,z1)
    kirma(g['kiremit',66],-W5-1.3,W5+1.3,-CK-1.2,DR+1.2,K3+.12,2.5,.5);g['kahve2',67].kutu(-W5-1.3,W5+1.3,-CK-1.2,DR+1.2,K3+.0,K3+.13);g['tasev',66].kutu(-3.9,-3.1,6.,6.8,K3,K3+3.6).kutu(3.1,3.9,6.,6.8,K3,K3+3.6)
    # iç merdivenler (orta sofa)
    for z0,z1,yb in((0,K1,4.2),(K1,K2,4.6)):
        n=12
        for j in range(n):g['ceviz',68].kutu(-1.45+j*.21,-1.45+(j+1)*.21+.02,yb,yb+1.0,z0+j*(z1-z0)/n if j>9 else max(z0,z0+j*(z1-z0)/n-.12),z0+(j+1)*(z1-z0)/n)
        for j in range(0,n,2):g['kahve',68].kutu(-1.42+j*.21,-1.37+j*.21,yb-.02,yb+.04,z0+(j+1)*(z1-z0)/n,z0+(j+1)*(z1-z0)/n+.8)
        kapsul(g['kahve',68],(-1.4,yb,z0+1.05),(-1.4+(n-1)*.21,yb,z1+.75),.035,.035,6)
    g.koy()
def sedir(g,x0,x1,y0,y1,z,p,yon,m='hali2'):
    g['kahve2',p].kutu(x0,x1,y0,y1,z,z+.30);g[m,p].kutu(x0,x1,y0,y1,z+.30,z+.44)
    n=max(1,int(max(x1-x0,y1-y0)/.75))
    for i in range(n):
        if yon in'ea':a=x0+(i+.08)*(x1-x0)/n;b=x0+(i+.92)*(x1-x0)/n;g[('yastik','hali3')[i%2],p].kutu(a,b,y1-.18,y1-.01,z+.44,z+.86)
        else:a=y0+(i+.08)*(y1-y0)/n;b=y0+(i+.92)*(y1-y0)/n;(g[('yastik','hali3')[i%2],p].kutu(x0+.01,x0+.18,a,b,z+.44,z+.86) if yon=='b' else g[('yastik','hali3')[i%2],p].kutu(x1-.18,x1-.01,a,b,z+.44,z+.86))
def dolap(g,x0,x1,y,z,h,p,n=3):   # oymalı yüklük
    g['ceviz',p].kutu(x0,x1,y-.5,y,z,z+h);w=(x1-x0)/n
    for i in range(n):
        for u,v in((.10,h*.55),(h*.60,h-.12)):g['kahve2',p].kutu(x0+i*w+.05,x0+(i+1)*w-.05,y-.54,y-.5,z+u,z+v);g['tavan',p].kutu(x0+i*w+.14,x0+(i+1)*w-.14,y-.555,y-.54,z+u+.1,z+v-.1)
def ev_ici():
    g=G()   # zemin: ahır - hayat - ambar
    [kapsul(g['saman',70],(-4.9+.32*i,5.9+.2*(i%2),.25+.36*j),(-4.6+.32*i,6.9,.25+.36*j),.22,.22,8) for i in range(8) for j in range(3)]
    g['kahve2',71].kutu(-4.9,-2.0,3.5,4.0,.45,.75).kutu(-4.8,-4.7,3.6,3.9,0,.45).kutu(-2.2,-2.1,3.6,3.9,0,.45);g['saman',70].kutu(-4.85,-2.05,3.55,3.95,.72,.84)
    for j in range(5):   # odun istifi
        for i in range(8-j%2):kapsul(g['kahve2' if (i+j)%3 else 'tavan',72],(4.72-.28*i-(j%2)*.14,3.4,.17+.25*j),(4.72-.28*i-(j%2)*.14,4.6,.17+.25*j),.13,.13,9)
    [kup_(g['kup',73],2.3+.75*i,6.3,.03,1.25) for i in range(4)];[g['dosek',74].torna([(.24,.03),(.30,.2),(.28,.55),(.12,.72),(.15,.80)],2.25+i*.62,1.7+.3*(i%2),12) for i in range(3)];g['kahve2',71].kutu(2.0,4.8,7.4,7.9,1.6,1.68);[testi(g['kup',73],2.3+i*.4,7.6,1.68,.8) for i in range(6)]
    [kapsul(g['kirmiziA',75],(2.1+i*.3,1.1,K1-.45),(2.1+i*.3,1.1,K1-.75),.035,.01,6) for i in range(9)]
    # orta kat: mutfak/kış odası - sofa - oda
    ocak(g,-3.5,DR,K1,76,1.5,2.2);sedir(g,-5.25,-4.5,1.,6.5,K1,77,'b');g['kahve2',78].kutu(-2.35,-1.88,5.2,7.6,K1+1.2,K1+1.26).kutu(-2.35,-1.88,5.2,7.6,K1+1.7,K1+1.76);[g['bakir',79].torna([(.05,K1+1.26),(.15,K1+1.32),(.17,K1+1.46)],-2.1,5.4+i*.42,12) for i in range(5)];g['bakir',79].torna([(.12,K1+.42),(.26,K1+.5),(.28,K1+.7),(.20,K1+.74)],-3.5,DR-.35,14);g['kahve2',78].kutu(1.88,1.95,6.2,7.6,K1,K1+1.9)
    dolap(g,2.1,5.2,DR,K1,2.25,80,4);sedir(g,4.5,5.25,1.,6.6,K1,77,'d')
    # üst kat: başoda - sofa - oda
    sedir(g,-5.25,-4.45,-.4,6.9,K2,81,'b','hali1');ocak(g,-3.4,DR,K2,82,1.5,2.9);sedir(g,-2.6,-1.9,3.2,6.6,K2,81,'d','hali1');dolap(g,2.1,5.2,DR,K2,2.9,83,4)
    for x0,x1 in((-5.25,-1.9),(1.9,5.25)):   # süslü tavan
        g['tavan',84].kutu(x0,x1,-CK+.1,DR,K3-.36,K3-.30);[g['kahve2',84].kutu(x,x+.05,-CK+.1,DR,K3-.40,K3-.36) for x in np.arange(x0+.1,x1,.36)]
    sedir(g,-1.0,1.0,7.1,7.9,K2,81,'a','hali2');g.koy()
    hali(-4.2,-2.7,.6,5.4,K2,85);hali(2.4,4.8,.3,4.4,K2,85,'hali2','hali1');hali(-4.3,-2.4,1.,5.6,K1,85,'hali2','hali1');hali(2.3,4.3,.9,4.8,K1,85);hali(-.9,.9,.2,3.8,K2,85,'hali3','hali1')
    hayvan(-3.4,2.3,.03,-.5+pi,'inek',94,False);hayvan(-2.35,.95,.03,.9,'esek',95,False)
    kisi(.2,1.8,.03,.3,1,False,1);kisi(4.0,2.5,.03,.6,3,False,2);kisi(-3.1,6.6,K1,.4+pi,0,True,2,1.6);oturan(-4.75,3.0,K1+.44,1.2,2,True);oturan(-4.8,4.6,K1+.44,1.4,1,True);kisi(3.2,3.6,K1,.4,5,True,1,1.6);kisi(.5,1.9,K1,-.3,2,False,0)
    for i,(y,kd) in enumerate(((.8,0),(2.6,0),(4.4,0))):oturan(-4.75,y,K2+.44,1.25-.2*i,i,False)
    g=G();g['kahve2',86].kutu(-3.7,-3.1,2.4,3.,K2+.05,K2+.38);g['bakir',87].torna([(.44,K2+.38),(.48,K2+.42)],-3.4,2.7,22);[g['beyazh',87].torna([(.035,K2+.42),(.05,K2+.49)],-3.4+.25*cos(i*2),2.7+.25*sin(i*2),9) for i in range(4)];g.koy()
    kisi(-2.6,1.2,K2,-1.0,3,False,2);kisi(3.4,4.9,K2,.5,1,True,2,1.6);oturan(.4,7.3,K2+.44,0,3,True);kisi(-.2,2.2,K2,.2,4,True,1,1.6)
    T().kutu(2.6,4.4,1.3,3.4,K2+.03,K2+.20).ob('dosek',88);T().kutu(2.62,4.42,1.28,2.6,K2+.20,K2+.29).ob('yorgan',88);t=T();[kapsul(t,(3.0+i*.85,3.15,K2+.28),(3.4+i*.85,3.15,K2+.28),.11,.11,8) for i in range(2)];t.ob('beyazh',88,False)
def sokak_h(r,eski=True):
    t=T();s=.62
    for j in range(16):
        for i in range(80):
            if r.random()<.02:continue
            x=-25+(i+.5*(j%2))*s;y=-1.-j*s*.9;m=6;k=len(t.v);z=r.uniform(.02,.05);t.v+=[(x+s*.53*cos(2*pi*q/m+.4)*r.uniform(.84,1),y+s*.5*sin(2*pi*q/m+.4)*r.uniform(.84,1),z) for q in range(m)];t.f.append(tuple(range(k,k+m)))
    t.ob('tasev2',14)
EVK=('DH','KH')
if ad in EVK:
    r=random.Random(16);h9=lambda x,y:-.06+.05*noise.noise(Vector((x*.2,y*.2,1)))+max(0,y-16)*.24
    kam((-9.5,-36,10.5),(0,1.,5.5),67);n=80;v=[(-60+120*i/(n-1),-50+130*j/(n-1)) for j in range(n) for i in range(n)];ob('z',[(x,y,h9(x,y)) for x,y in v],[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'sokakh',6,False);sokak_h(r)
    govde();ev_ici()
    if ad=='DH':on_ev()
    for x,w,p in((-14.2,10.5,100),(14.4,10.6,104)):konak(x,.8,0,0,p,w,8.5,r)
    for i,(x,y,w) in enumerate(((-22,20,11),(-6,22,11),(9,21,11),(24,23,11),(-14,35,12),(3,37,12),(19,36,12),(-30,38,11),(33,40,11),(-22,52,12),(-4,54,12),(13,53,12),(30,56,12))):konak(x,y,h9(x,y-1)+.2,0,108+i*3,w,8.5,r)
    agac([(x,y,h9(x,y),h) for x,y,h in((-8.4,12,6),(8.3,13,6.5),(-29,14,7),(1,17.5,6),(29,15,7),(-15,29,7),(16,30,6),(0,31,6),(-9,46,7),(8,46,7),(25,47,7))]);daglar(10)
    # sokakta hayat
    hayvan(5.4,-7.0,.05,pi/2+.1,'esek',95);kisi(7.3,-6.8,.05,pi/2,3,False,1);kisi(-7.6,-3.0,.05,-.5,1,False,0);kisi(-8.5,-3.6,.05,1.2,4,False,2);kisi(7.3,-2.4,.05,2.6,2,True,0,1.6);kisi(-7.6,-6.2,.05,1.5,0,True,1,1.6);kisi(-6.7,-6.6,.05,1.6,3,True,0,1.35)
    hayvan(-5.2,-8.8,.05,-pi/2,'at',94,True);kisi(-7.3,-8.9,.05,-pi/2,5,False,1);kisi(9.3,-8.6,.05,-1.4,0,False,0)
    t=T();t.kutu(-13.5,-10.4,-1.9,-.4,0,.75).kutu(-12.9,-11.0,-.75,-.35,0,2.4).kutu(-13.1,-10.8,-.85,-.25,2.4,2.6);t.ob('tasev',16);T().kutu(-13.2,-10.7,-1.7,-.8,.75,.77).ob('cini',17)
    if ad=='KH':[isik((x,2.2,z),e,.3) for x,z,e in((-3.4,2.3,35),(0,2.4,25),(3.5,2.3,35),(-3.4,K2-.7,45),(0,K2-.7,35),(3.5,K2-.7,45),(-3.4,K3-.9,60),(0,K3-.9,45),(3.5,K3-.9,60))]
    bitir(dict(mer=(0,0,0),orta=(0,0,5),hayat=(.1,1.5,1.6),ahir=(-3.4,1.8,1.4),odun=(3.6,3.4,1.1),ambar=(3.4,1.6,.7),k1=(-3.4,2,K1+1.3),k2=(-3.4,2,K2+1.6),sofa2=(0,1,K2+1.6),oda2=(3.5,2.,K2+1.),ocak=(-3.5,DR-.6,K1+.8),iskelet=(1.75,-CK,K2+1.4),dolap=(3.6,DR-.5,K2+1.8),kapi=(0,0,1.4),basoda=(-4.6,1.,K2+1.2),ust=(0,-CK,K3),t0=(6,-.1,0),t9=(6,-.1,K3),tk=(1.75,0,K1+1.3)),gunes=(-.40,-.74,.55),guc=4.0,gg=.9)
elif ad in('OH','NH','CH','AH'):   # tek oda: gündüz / akşam, dolap kapalı / açık
    X=2.75;Y1=5.6;H=3.35;ak=ad=='NH';ac=ad=='AH'
    if ad in('OH','NH'):kam((.45,-2.3,1.95),(-.22,3.2,1.16),36)
    else:kam((.35,.5,1.7),(1.72,Y1-.3,1.22),43)
    g=G();g['kahve2',10].kutu(-X,X,-5,Y1,-.1,0);[g['kahve',10].kutu(-X,X,-5+i*.42,-4.985+i*.42,.0,.004) for i in range(26)]
    PN=[(-1.2,-.3,.95,2.6),(.35,1.25,.95,2.6),(1.9,2.8,.95,2.6),(3.45,4.35,.95,2.6)]
    g['kirecb',11].duvar(-5,Y1,0,H,PN,-X-.3,-X,'y').kutu(X,X+.3,-5,Y1,0,H).kutu(-X,X,Y1,Y1+.3,0,H)
    for a,b,z0,z1 in PN:   # pencere: doğrama ve alt yarıda kafes
        [g['kahve',12].kutu(-X-.06,-X+.05,u-.05,u+.05,z0-.05,z1+.05) for u in(a,b)];[g['kahve',12].kutu(-X-.06,-X+.06,a-.09,b+.09,u-.05,u+.05) for u in(z0,z1)];g['kahve',12].kutu(-X-.05,-X+.02,a,b,1.76,1.82);[g['ceviz',12].kutu(-X-.10,-X-.08,a+j*.1-.01,a+j*.1+.01,z0,1.78) for j in range(1,9)];[g['ceviz',12].kutu(-X-.11,-X-.09,a,b,z0+j*.1,z0+j*.1+.02) for j in range(1,9)]
    g['cini',13].kutu(-X-14,-X-13.8,-12,16,-6,3.) if 0 else None
    # tavan: göbekli ahşap
    g['tavan',14].kutu(-X,X,-5,Y1,H,H+.1);[g['kahve2',14].kutu(x-.03,x+.03,-5,Y1,H-.05,H) for x in np.linspace(-X+.05,X-.05,15)];[g['kahve2',14].kutu(-X,X,y-.03,y+.03,H-.045,H) for y in np.arange(-4.8,Y1,.42)];g['kahve',14].kutu(-X,X,Y1-.12,Y1,H-.2,H).kutu(-X,-X+.12,-5,Y1,H-.2,H).kutu(X-.12,X,-5,Y1,H-.2,H)
    n=len(g['hali3',15].v);t=g['hali3',15];t.torna([(.62,H-.10),(.55,H-.13),(.2,H-.15),(.02,H-.2)],0,2.4,8);g['kahve',15].torna([(.72,H-.02),(.70,H-.09),(.60,H-.10)],0,2.4,8)
    g['kahve',16].kutu(-X,-X+.07,-5,Y1,.0,.12).kutu(X-.07,X,-5,Y1,0,.12);g['kahve',16].kutu(X-.16,X,-5,Y1-.62,2.25,2.33);[testi(g['bakir' if i%2 else 'kup',17],X-.1,.4+i*.62,2.33,.55) for i in range(6)]
    # arka duvar: solda ocak, ortada ve sağda dolap; en sağ göz gusülhane
    ocak(g,-1.75,Y1,0,18,1.45,3.1);dd=Y1-.95
    y0=Y1-.62;D=[(-.85,.0),(.0,.85),(.85,1.72),(1.72,2.68)];g['ceviz',19].kutu(-.95,-.85,y0,Y1,0,2.9);[g['ceviz',19].kutu(b-.04,b+.04,y0,Y1,0,2.9) for a,b in D];g['ceviz',19].kutu(-.95,X,y0-.05,Y1,2.72,2.92).kutu(-.95,X,y0,Y1,0,.08).kutu(-.95,X,Y1-.04,Y1,0,2.9);[g['kahve2',20].kutu(-.93+i*.23,-.80+i*.23,y0-.08,y0-.05,2.75,2.89) for i in range(16)]
    def kapak(a,b,z0,z1,acik=0):
        w=b-a
        if acik:   # menteşesi solda/sağda, odaya açılmış kapak
            s=acik;q=L();q.kutu(0,w,-.04,0,z0,z1);q2=L();q2.kutu(.10,w-.10,-.055,-.04,z0+.12,z1-.12).kutu(.10,w-.10,0,.015,z0+.12,z1-.12);an=-1.75 if s<0 else pi+1.95
            for k,m in((q,'kahve2'),(q2,'tavan')):k.tasi(a if s<0 else b,y0,0,an).ob(m,21)
            return
        g['kahve2',21].kutu(a,b,y0-.045,y0,z0,z1);g['tavan',21].kutu(a+.09,b-.09,y0-.06,y0-.045,z0+.11,z1-.11);k=len(g['hali3',22].v);t=g['hali3',22];cx,cz=(a+b)/2,(z0+z1)/2;w2,h2=w*.22,(z1-z0)*.24;t.v+=[(cx-w2,y0-.066,cz),(cx,y0-.066,cz-h2),(cx+w2,y0-.066,cz),(cx,y0-.066,cz+h2)];t.f.append((k,k+1,k+2,k+3));g['bakir',22].torna([(.02,cz-.02),(.025,cz),(.02,cz+.02)],b-.05,y0-.07,8)
    for i,(a,b) in enumerate(D):
        a+=.05;b-=.05
        if i<2:   # yüklük: gündüz yataklar içeride; akşam boş ve açık
            if ak:g['karanlik',23].kutu(a,b,Y1-.1,Y1-.05,.1,1.9);kapak(a,b,.10,1.86,-1 if i==0 else 1)
            else:kapak(a,b,.10,1.86)
            kapak(a,b,1.94,2.68)
        elif i==2:kapak(a,b,.10,1.2);kapak(a,b,1.28,1.86);kapak(a,b,1.94,2.68)
        else:
            if ac:
                kapak(a,b,.10,2.2,1);g['tasev',24].kutu(a,b,y0-.0,Y1-.05,.08,.13);g['cini',25].kutu(a,b,Y1-.07,Y1-.04,.13,2.2);[g['beyazh',25].kutu(a,b,Y1-.075,Y1-.05,.13+j*.26,.142+j*.26) for j in range(9)];[g['beyazh',25].kutu(a+j*.215,a+.012+j*.215,Y1-.075,Y1-.05,.13,2.2) for j in range(5)]
                g['kahve2',26].kutu(a+.07,a+.40,Y1-.45,Y1-.14,.32,.37);[g['kahve2',26].kutu(q,q+.04,w_,w_+.04,.13,.32) for q in(a+.08,a+.35) for w_ in(Y1-.44,Y1-.19)];g['bakir',27].torna([(.12,.13),(.17,.20),(.19,.27),(.20,.28)],b-.24,Y1-.33,16);g['bakir',27].torna([(.06,.72),(.11,.80),(.10,.95),(.045,1.04),(.05,1.12),(.07,1.13)],b-.2,Y1-.22,14);g['kahve2',26].kutu(b-.38,b,Y1-.38,Y1-.06,.68,.72);kapsul(g['bakir',27],(b-.28,Y1-.24,.86),(b-.42,Y1-.28,1.02),.022,.014,7);g['karanlik',27].kutu(a+.42,a+.52,Y1-.52,Y1-.42,.131,.137)
                g['beyazh',28].kutu(a+.05,a+.30,Y1-.10,Y1-.08,1.15,1.75);g['kahve',26].kutu(a+.02,a+.34,Y1-.11,Y1-.06,1.75,1.79)
            else:kapak(a,b,.10,2.2)
            kapak(a,b,2.26,2.68)
    sedir(g,-X,-X+.82,-3.4,4.55,0,29,'b','hali1');sedir(g,-X+.0,-X+.0,0,0,0,29,'b') if 0 else None
    g['beyazh',29].kutu(-X+.82,-X+.835,-3.4,4.55,.05,.44);g.koy()
    if not ak:
        hali(-1.45,1.75,-1.6,3.9,0,30)
        if ad=='OH':
            for i,(y,kd) in enumerate(((3.6,0),(2.5,0),(1.35,1))):oturan(-X+.50,y,.44,1.25-.12*i,i+(2 if kd else 0),bool(kd))
            g=G();g['kahve2',86].kutu(-.55,.15,1.75,2.45,.04,.30);g['bakir',87].torna([(.55,.30),(.60,.335),(.60,.345)],-.2,2.1,26);[g['beyazh',87].torna([(.05,.345),(.09,.40),(.095,.41)],-.2+.34*cos(i*1.57+.4),2.1+.34*sin(i*1.57+.4),12) for i in range(4)];g['kup',87].torna([(.10,.345),(.17,.42),(.16,.50)],-.2,2.1,16);g.koy()
            oturan(.75,2.25,.04,-1.45,3,True);oturan(-.15,3.15,.04,-.05,1,False);kisi(1.45,3.9,0,.35,1,True,2,1.6)
        else:kisi(1.02,4.12,0,2.25,1,True,1,1.6) if ac else None
        for (x,y,z,e) in((0,-1.5,2.9,70),(.6,2.2,3.0,65)):isik((x,y,z),e,.6,(1,.90,.74))
        gn=dict(gunes=(-.80,-.30,.52),guc=5.5,gg=1.5)
    else:
        hali(-1.45,1.75,-1.6,3.9,0,30);T().kutu(-1.0,.95,.7,3.1,.04,.22).ob('dosek',31);T().kutu(-1.03,.98,.62,2.35,.22,.33).ob('yorgan',32);T().kutu(-1.03,.98,2.12,2.36,.33,.355).ob('beyazh',32);t=T();[kapsul(t,(-.78+i*.92,2.78,.34),(-.18+i*.92,2.78,.34),.13,.13,10) for i in range(2)];t.ob('beyazh',33,False);t=T();[t.kutu(-1.0+i*.49,-.985+i*.49,.61,2.12,.33,.337) for i in range(1,4)];t.ob('hali3',32)
        kisi(1.45,2.3,0,-pi/2-.0,1,True,2,1.6);kisi(-1.35,3.55,0,.4,1,False,0)
        g=G();g['bakir',34].torna([(.16,.44),(.05,.47),(.035,.95),(.12,.98),(.11,1.0)],-X+.42,.35,14);g['alev',34].torna([(.02,1.0),(.045,1.06),(.004,1.16)],-X+.42,.35,8);g.koy();isik((-X+.6,.35,1.35),60,.12,(1,.62,.28));isik((-1.75,Y1-.9,.7),70,.2,(1,.50,.18));isik((.3,-1.2,2.8),34,.7,(1,.74,.46));isik((1.6,3.2,2.7),26,.5,(1,.70,.42))
        gn=dict(gunes=(-.8,-.3,.4),guc=.25,gok=(.18,.26,.60),gg=.55)
    bitir(dict(sedir=(-X+.5,2.5,.7),yatak=(0,1.8,.4),yukluk=(.0,y0-.05,1.2),gus=(2.2,y0-.05,1.3),ocak=(-1.75,Y1-.6,.9),tavan=(0,2.4,H-.1),orta=(0,2.5,1.2),ibrik=(2.42,Y1-.25,.95),pen=(-X,2.3,2.2),kapak=(2.2,y0,1.2)),**gn)
elif ad=='LH':   # dönme dolap: iki oda arası duvar kesiti
    kam((-.35,-3.7,1.95),(.0,1.2,1.30),38);X=3.4;Y1=3.4;H=3.2;g=G();g['kahve2',10].kutu(-X,X,-7,Y1,-.1,0);[g['kahve',10].kutu(-X,X,-7+i*.42,-6.985+i*.42,0,.004) for i in range(25)]
    for s,m in((-1,'kirecb'),(1,'kirecb2')):
        g[m,11+(s>0)].kutu(*sorted((0,s*X)),Y1,Y1+.3,0,H).kutu(*sorted((s*X,s*(X+.3))),-7,Y1,0,H);g['tavan',14].kutu(*sorted((s*.1,s*X)),-7,Y1,H,H+.1);[g['kahve2',14].kutu(s*x-.03,s*x+.03,-7,Y1,H-.05,H) for x in np.linspace(.3,X-.1,8)];[g['kahve2',14].kutu(*sorted((s*.1,s*X)),y-.03,y+.03,H-.045,H) for y in np.arange(-6.8,Y1,.45)]
    g['kirecb',13].kutu(-.14,.14,1.75,Y1,0,H).kutu(-.14,.14,.05,1.75,2.25,H).kutu(-.14,.14,.05,1.75,0,.45);g['kirecb',13].kutu(-.14,.14,-7,.05,H-.28,H);g['kahve',15].kutu(-.19,.19,.02,1.80,2.2,2.34).kutu(-.19,.19,.02,1.80,.36,.50).kutu(-.17,.17,1.66,1.82,.5,2.2);g['ceviz',15].kutu(-.03,.03,.25,1.6,.6,2.12)
    # silindir dolap: eksen etrafında döner, raflı
    c=(0,.92);R=.70;t=g['ceviz',30];n=20
    for z in(.55,1.05,1.55,2.10):t.torna([(R,z),(R,z+.05)],*c,28)
    g['kahve',31].torna([(.045,.5),(.045,2.2)],*c,10)
    for a0,a1 in((.9,pi-.9),):   # arka ve yan sac: önü seyirciye açık kesit
        for i in range(n):
            a,b=a0*1.+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n;k=len(t.v)
            for rr_ in(R,R-.04):t.v+=[(c[0]+rr_*cos(a),c[1]+rr_*sin(a),.55),(c[0]+rr_*cos(b),c[1]+rr_*sin(b),.55),(c[0]+rr_*cos(b),c[1]+rr_*sin(b),2.15),(c[0]+rr_*cos(a),c[1]+rr_*sin(a),2.15)]
            t.f+=[(k,k+1,k+2,k+3),(k+4,k+7,k+6,k+5)]
    b=g['bakir',32]
    for x,y,z in((-.30,.62,1.10),(.32,.66,1.10),(.0,.55,.60),(-.28,.66,1.60)):b.torna([(.10,z),(.20,z+.04),(.21,z+.06)],x,y,18);g['kup' if x else 'saman',33].torna([(.05,z+.05),(.13,z+.11),(.12,z+.17),(.02,z+.20)],x,y,14)
    [testi(g['kup',33],.28+.0*i,.62,1.60,.62) for i in range(1)]
    for s,m in((-1,'hali2'),(1,'hali1')):sedir(g,*sorted((s*X,s*(X-.8))),-2.5,2.6,0,29,'b' if s<0 else 'd',m)
    ocak(g,-1.85,Y1,0,18,1.3,2.9);dolap(g,1.0,2.55,Y1,0,2.5,20,2);g.koy();hali(-2.35,-.55,-2.6,1.9,0,34);hali(.55,2.35,-2.6,1.9,0,35,'hali2','hali1')
    kisi(-1.02,.75,0,pi/2,1,True,2,1.6);kisi(1.05,.75,0,-pi/2,1,False,2,1.7);oturan(X-.5,-.2,.44,-1.2,0,False);oturan(X-.5,1.2,.44,-1.3,2,False);oturan(-X+.5,.1,.44,1.2,3,True)
    for x in(-1.8,1.8):isik((x,-1.4,2.8),85,.6,(1,.88,.70));isik((x,1.6,2.8),45,.5,(1,.88,.70))
    bitir(dict(dolap=(0,.5,1.35),harem=(-1.9,1,2.5),selamlik=(1.9,1,2.5),kadin=(-1.02,.7,1.5),erkek=(1.05,.7,1.6),orta=(0,1,1.4)),gunes=(-.3,-.8,.5),guc=2.4,gg=1.3)
else:   # VH GH UH: kasaba
    eski=ad=='UH';r=random.Random(160);YH=lambda u:((-64+28*u,-128+30*u,66-14*u),(-4+6*u,34,10-1*u),34+3*u)
    kam(*YH(0 if ad=='VH' else 1),20000)
    def hz(x,y):
        q=max(0,y-8);return .4*noise.noise(Vector((x*.03,y*.03,4)))+min(q*.30,30+q*.05)+max(0,-y-60)*.10+(3.5*noise.noise(Vector((x*.012,y*.012,9))))*min(1,q/40)
    XX=[-500+i*20 for i in range(18)]+[-150+i*3.5 for i in range(88)]+[160+i*20 for i in range(18)];YY=[-160+i*4 for i in range(75)]+[142+i*20 for i in range(30)];nx=len(XX);v=[(x,y,hz(x,y)) for y in YY for x in XX];ob('ar',v,[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(YY)-1) for i in range(nx-1)],'cimh',6,False);daglar(24)
    t=T()   # yollar: çarşı yolu ve yamaç yolları
    def yol(P,w):
        for (xa,ya),(xb,yb) in zip(P,P[1:]):
            N=max(2,int(math.hypot(xb-xa,yb-ya)/2.));d=math.hypot(xb-xa,yb-ya);p,q=-(yb-ya)/d*w/2,(xb-xa)/d*w/2
            for i in range(N):
                k=len(t.v)
                for e in(i/N,(i+1.04)/N):x,y=xa+(xb-xa)*e,ya+(yb-ya)*e;t.v+=[(x-p,y-q,max(hz(x-p,y-q),hz(x,y))+.22),(x+p,y+q,max(hz(x+p,y+q),hz(x,y))+.22)]
                t.f.append((k,k+1,k+3,k+2))
    ANA=[(-160,-34),(-60,-30),(-10,-26),(50,-30),(160,-24)];yol(ANA,7);[yol(P,4) for P in([(-8,-26),(-4,0),(-12,24),(6,48),(-6,74),(10,104)],[(-120,22),(-60,23),(0,22),(60,24),(120,22)],[(-120,55),(-40,57),(20,54),(120,57)],[(-120,88),(-20,90),(60,88),(130,90)])];t.ob('toprakd' if eski else 'asfalt',17)
    cami(30,-4,hz(30,-4),40);han(-34,-4,hz(-34,-4)+.5,44)
    t=G();[t['tasduv',48].kutu(a,a+8,b,b+8,-3,4.2) for a,b in((58,-8),(66.1,-8),(58,.1))];[kubbe(t['kursun',49],a,b,4.2,3.6,16) for a,b in((62,-4),(70.2,-4),(62,4.2))];t.koy(0,0,hz(62,0))
    E=[(30,-4,17),(-34,-4,25),(66,-2,13)];pid=52;P=[]
    def ek(x,y,w,d,g=0.):
        global pid
        if any(math.hypot(x-a,y+d/2-b)<q+w*.52 for a,b,q in E):return
        E.append((x,y+d/2,w*.60));konak(x,y,hz(x,y)+.6,g,pid,w,d,r,3 if r.random()<.7 else 2,'kirecb' if r.random()<.8 else 'kirecb2');pid=52+(pid-52+3)%180
        P.append((x+w*.5+2.2,y+d*.7,hz(x+w*.5+2,y+d*.7),r.uniform(4,7)))
    for y in(8,26.5,41,60,75,93,108,124):
        for i in range(-9,10):
            x=i*16.4+r.uniform(-1.6,1.6)+(8 if int(y)%2 else 0)
            if y==8 and abs(x)<56 and x<20:pass
            if abs(x-(-3))<6 and y<120 or r.random()<.10:continue
            ek(x,y+r.uniform(-.8,.8),r.uniform(10,12.6),r.uniform(8,9.5),r.uniform(-.07,.07))
    for x in(-150,-128,-104,-82,82,102,124,146):ek(x,-22+r.uniform(-1,1),11,9)
    for i in range(12):   # çarşı dükkânları
        x=-14+i*5.6 if i<4 else 48+(i-4)*5.6
        if any(math.hypot(x-a,-17-b)<q for a,b,q in E):continue
        g=G();g['ahsap',230].kutu(-2.4,2.4,0,4,0,2.7);kirma(g['kiremit',231],-2.9,2.9,-1.2,4.4,2.7,1.1,.6);g['karanlik',230].kutu(-1.9,1.9,-.03,.1,.7,2.2);g[('k4','k2','k3')[i%3],232].kutu(-1.9,1.9,-1.1,0,2.25,2.3);g.koy(x,-20,hz(x,-20)+.1,0);E.append((x,-18,3.5))
    for x in(-52,-30,-12,8,28,52,-74,72):   # yolun beri yanı
        ek(x+r.uniform(-1,1),-55-r.uniform(0,3),11.5,9,pi if 0 else 0.)
    for _ in range(1200):
        x,y=r.uniform(-190,190),r.uniform(-120,240)
        if any(math.hypot(x-a,y-b)<q+3.2 for a,b,q in E) or abs(y+29)<7 or any(abs(y-b)<4 for b in(22.5,56,89)) or abs(x+3)<5 and -30<y<110:continue
        P.append((x,y,hz(x,y),r.uniform(3,7.5)))
    agac(P)
    if eski:
        for i in range(9):hayvan(-46+i*5.2,-28.5+.5*(i%2)+.05*i,hz(-46+i*5.2,-28)+.25,pi/2,'deve' if i else 'esek',90+i%6)
        for i in range(4):hayvan(24+i*4.4,-30.5,hz(24,-30)+.25,-pi/2,('at','esek')[i%2],90+i%6)
        for i in range(60):x=r.uniform(-70,80);y=r.uniform(-32.5,-23.5);kisi(x,y,hz(x,y)+.25,r.random()*6,i,i%3==0)
        for i in range(26):x=r.uniform(-60,60);y=22.6+r.uniform(-1.4,1.4);kisi(x,y,hz(x,y)+.25,r.random()*6,i,i%2==0)
    else:
        def araba(x,y,g,i):
            q=G();m=('kirmiziA','beyazh','mavi','kursun','koyu')[i%5];q[m,90+i%6].kutu(-.88,.88,-2.1,2.1,.35,.95);q[m,90+i%6].kutu(-.72,.72,-.95,1.45,1.38,1.46);q['cam',90+i%6].kutu(-.74,.74,-1.05,1.5,.95,1.38)
            for a in(-1,1):
                for b in(-1.3,1.3):t=q['koyu',90+i%6];n=len(t.v);t.torna([(.01,-.1),(.33,-.1),(.33,.1),(.01,.1)],0,0,12);t.v[n:]=[(a*.82+Z,b+Y,.33+X) for X,Y,Z in t.v[n:]]
            q.koy(x,y,hz(x,y)+.24,g)
        for i in range(22):x=-100+i*9.4+r.uniform(-2,2);y=np.interp(x,[p[0] for p in ANA],[p[1] for p in ANA]);araba(x,y+(1.6 if i%2 else -1.6),pi/2 if i%2 else -pi/2,i)
        for i in range(12):x=-95+i*16+r.uniform(-3,3);b=(22.8,56)[i%2];araba(x,b+1.,pi/2,i+2)
        t=T();h=T()   # elektrik direkleri
        for i in range(13):
            x=-110+i*18;y=-23.6;z=hz(x,y);kapsul(t,(x,y,z-.5),(x,y,z+8.5),.14,.09,7);t.kutu(x-.06,x+.06,y-.9,y+.9,z+7.8,z+7.95)
            for e in(-.8,.8):
                if i<12:z2=hz(x+18,y);[kapsul(h,(x+18*u/6,y+e,z+8+(z2-z)*u/6-1.1*sin(pi*u/6)),(x+18*(u+1)/6,y+e,z+8+(z2-z)*(u+1)/6-1.1*sin(pi*(u+1)/6)),.03,.03,4) for u in range(6)]
        t.ob('celik',46);h.ob('koyu',46)
        for i,(x,y,w,d,h_) in enumerate(((-150,170,26,13,22),(-112,182,22,13,26),(-70,176,24,13,20),(60,186,24,13,24),(98,176,26,13,28),(140,184,24,13,22),(10,196,22,13,20),(-30,200,22,13,24))):   # tepede yeni mahalle
            q=G();q['beton',236].kutu(-w/2,w/2,0,d,-9,h_);[q['cam',237].kutu(-w/2+1.2+a*3,-w/2+2.8+a*3,-.05,.1,b*3+1,b*3+2.3) for a in range(int((w-1)/3)) for b in range(int(h_/3))];q['kiremit',238].kutu(-w/2-.4,w/2+.4,-.4,d+.4,h_,h_+.5);q.koy(x,y,hz(x,y),0)
        for i in range(60):x=r.uniform(-70,80);y=r.choice((-33.8,-24.4))+r.uniform(-.6,.6);bb.turist(x,y,hz(x,y)+.2,i,r.random()*6)
        for i in range(24):x=r.uniform(-60,60);bb.turist(x,21.2,hz(x,21)+.25,i,r.random()*6)
    bitir(dict(mer=(0,-20,0),cami=(30,-6,20),han=(-34,-14,9),kervan=(-20,-28,3),yamac=(20,75,34),carsi=(-4,-26,1),ev=(-20,45,20)),gunes=(-.55,-.60,.58),guc=4.2,gg=.85,YOL=YH if ad=='VH' and len(sys.argv)>4 else None)
