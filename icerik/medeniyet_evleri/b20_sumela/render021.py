"""Bölüm 20 · Sümela Manastırı. VS bugün uçuş, GS bugün, US 1870'ler (aynı bitiş kamerası), HS vadiden bütün boy; KB ön yapı, KC ön yapı kalkmış (avlu, mağara kilise), KY yanmış hali (aynı kamera);
RD resimli duvarlar, AQ su kemeri, AM 1923 ayrılış (aynı kamera), RS onarım, FG gece. +x doğu(sağ), +y kayanın içi, avlu z=0, vadi tabanı z=-300. İç düzen ve kat ölçüleri yaklaşık."""
from klasik import *
for a,c in dict(sva=(.86,.80,.68),sva2=(.80,.71,.56),tasd=(.64,.58,.48),kaya20=(.62,.57,.49),kaya21=(.50,.46,.40),islik=(.13,.10,.09),kadife=(.10,.10,.13),ahs=(.46,.28,.15),ahs2=(.34,.20,.11),ladin=(.10,.24,.13),ladin2=(.17,.32,.14),cam20=(.10,.12,.16),turuncu=(.95,.45,.10),ip=(.92,.90,.82),yosun=(.36,.44,.20)).items():M[a]=mat(a,c,.9,o=.6)
karis('orman',(.20,.32,.14),(.32,.40,.18),.06);karis('kayak',(.66,.61,.53),(.52,.48,.42),.05);M['su']=mat('su',(.30,.52,.55),.3,o=.2)
def isiyan(ad_,c,g):
    m=bpy.data.materials.new(ad_);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=g;M[ad_]=m
isiyan('isik',(1.,.66,.25),1.6);isiyan('alev1',(.90,.20,.03),.9);isiyan('alev2',(1.,.48,.06),1.);isiyan('alev3',(1.,.82,.30),1.1)
def doku():
    p=next(q for q in(os.path.dirname(os.path.abspath(__file__))+'/fresk.jpg',os.environ.get('GITHUB_WORKSPACE','.')+'/icerik/medeniyet_evleri/b20_sumela/fresk.jpg') if os.path.exists(q))
    m=bpy.data.materials.new('fre');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.9;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(p);n.links.new(t.outputs[0],b.inputs['Base Color']);M['fre']=m
doku()
def resim(P,uv,pid):   # P: sol alt, sağ alt, sağ üst, sol üst
    o=ob('fr',P,[(0,1,2,3)],'fre',pid);u=o.data.uv_layers.new();(a,b,c,d)=uv
    for l,q in zip(u.data,((a,b),(c,b),(c,d),(a,d))):l.uv=q
def silindir(cx,cy,R_,z0,z1,a0,a1,uv,pid,n=20):
    v=[];f=[]
    for i in range(n+1):a=a0+(a1-a0)*i/n;v+=[(cx+R_*cos(a),cy+R_*sin(a),z0),(cx+R_*cos(a),cy+R_*sin(a),z1)]
    f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)];o=ob('sl',v,f,'fre',pid,False);u=o.data.uv_layers.new();k=0
    for i in range(n):
        for q,w in((i,0),(i+1,0),(i+1,1),(i,1)):u.data[k].uv=(uv[0]+(uv[2]-uv[0])*q/n,uv[1]+(uv[3]-uv[1])*w);k+=1
gn=lambda a,b,c:noise.noise(Vector((a,b,c)))
def girinti(x,z):   # avluyu saran kaya boşluğu
    if z<-.9:return 0
    q=((abs(x-18.5)/22.5)**3+(max(0,z)/15.5)**3);return 1 if q<1 else max(0,1-(q-1)*2.2)
def ky(x,z):   # kaya yüzünün derinliği
    n=5.5*gn(x*.022,z*.016,2)+2.2*gn(x*.07,z*.05,5)+.7*gn(x*.22,z*.12,7)+1.6*abs(gn(x*.05,z*.012,9))+(2.6*abs(gn(x*.085,z*.018,14))+1.5*((z*.075+x*.012+1.3*gn(x*.03,z*.03,15))%1)-.7 if z>16 else 0)
    y=11+n+max(0,z-14)*.10+(max(0,z-95)*.9)
    if z<-10:y-=(-10-z)*(.50+.06*gn(x*.01,z*.01,4))
    if z<-262:y=min(y,ky(x,-262)-(-262-z)*3.)
    if -76<x<44 and -14<z<18:y=max(y,9.6+.5*gn(x*.3,z*.3,3))
    m=girinti(x,z)
    if m>0:y=y*(1-m)+((16.6 if x<16.4 and z>8.3 else 22.5)+.8*gn(x*.3,z*.3,8))*m
    return y
def kaya():
    X=[-420+i*12 for i in range(26)]+[-108+i*1.5 for i in range(118)]+[69+i*3 for i in range(12)]+[105+i*12 for i in range(28)];Z=[-300+i*6 for i in range(42)]+[-48+i*2 for i in range(12)]+[-24+i*.9 for i in range(53)]+[24+i*2.5 for i in range(30)]+[99+i*8 for i in range(20)]
    v=[(x,ky(x,z),z) for z in Z for x in X];nx=len(X);F=[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(Z)-1) for i in range(nx-1)]
    def ye(q):x=sum(v[i][0] for i in q)/4;z=sum(v[i][2] for i in q)/4;return z<-16+7*gn(x*.05,z*.05,1) or z>128+14*gn(x*.03,z*.03,2)
    def oy(q):x=sum(v[i][0] for i in q)/4;z=sum(v[i][2] for i in q)/4;return girinti(x,z)>.5
    a=[],[]
    for q in F:a[1 if ye(q) else 0].append(q)
    ob('k0',v,a[0],'kayak',6,False);ob('k1',v,a[1],'orman',5,False)
def cam_(t,x,y,z,h,r):
    ph=x*3+y;t.torna([(.12,z-.6),(.12,z+h*.12)],x,y,5)
    for k in range(4):zz_=z+h*(.10+.21*k);R_=h*(.21-.042*k);t.torna([(R_,zz_),(R_*.55,zz_+h*.15),(R_*.18,zz_+h*.30)],x,y,8,lambda a,q:1+.16*sin(4*a+ph+k))
def orman(r,n=5200):
    t=[T(),T()]
    for i in range(n):
        x=r.uniform(-190,230);z=r.uniform(-290,-19) if r.random()<.90 else r.uniform(18,150)
        if z>0 and gn(x*.035,z*.03,12)<.16 and z<120:continue
        if z>-26 and -72<x<44:continue
        if -20<z<20 and -72<x<46:continue
        h=r.uniform(6,14)*(.55 if z>0 else 1);cam_(t[i%2],x,ky(x,z)-.4,z,h,r)
    for i in range(500):   # vadi tabanı
        x=r.uniform(-260,280);y=r.uniform(-300,-190)
        if abs(y+232+12*sin(x*.02))<13:continue
        cam_(t[i%2],x,y,-300,r.uniform(8,16),r)
    t[0].ob('ladin',7,False);t[1].ob('ladin2',7,False)
def vadi():
    ob('vt',[(-900,-1500,-300.5),(900,-1500,-300.5),(900,-120,-300.5),(-900,-120,-300.5)],[(0,1,2,3)],'orman',5);v=[]
    for i in range(80):x=-500+i*13;y=-232+12*sin(x*.02);v+=[(x,y-6-1.5*sin(i),-299.6),(x,y+6+1.5*cos(i*1.3),-299.6)]
    ob('dere',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(79)],'su',8)
    v=[];f=[]
    for j,(yy,hh,z0) in enumerate(((620,180,120),(1100,260,190))):
        n=len(v)
        for i in range(150):x=-1700+i*24;v+=[(x,yy,-300),(x,yy,z0+max(0,gn(i*.10,j*5.,4)+.5)*hh)]
        for i in range(149):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'orman',9)
XA,XB=0.,38.;NC,NR_=12,6;ZT0,KH=-6.,3.05;ZT1=ZT0+NR_*KH
def pencereler():return [(XA+1.35+i*(XB-XA-1.7)/NC-.0,XA+1.35+i*(XB-XA-1.7)/NC+1.25,ZT0+j*KH+.85,ZT0+j*KH+2.45) for i in range(NC) for j in range(NR_)]
def altyapi():   # yamaca oturan kemerli altlık
    t=T();n=7;w=(XB-XA)/n
    for i in range(n+1):t.kutu(XA+i*w-.9,XA+i*w+.9,-1.0,8,-22,ZT0-.3)
    for i in range(n):
        c=XA+(i+.5)*w;R_=w/2-.9
        for k in range(10):a,b=pi*k/10,pi*(k+1)/10;q=len(t.v);t.v+=[(c+R_*cos(a),-1.,ZT0-3.4+R_*.9*sin(a)),(c+R_*cos(b),-1.,ZT0-3.4+R_*.9*sin(b)),(c+R_*cos(b),-1.,ZT0-.3),(c+R_*cos(a),-1.,ZT0-.3),(c+R_*cos(a),4.,ZT0-3.4+R_*.9*sin(a)),(c+R_*cos(b),4.,ZT0-3.4+R_*.9*sin(b))];t.f+=[(q,q+1,q+2,q+3),(q,q+4,q+5,q+1)]
    t.kutu(XA-.9,XB+.9,4,8.2,-22,ZT0-.3).kutu(XA-1.0,XB+1.0,-1.1,8.,ZT0-.32,ZT0).ob('tasd',40)
    T().kutu(XA,XB,6.9,8.0,ZT0,-.02).ob('tasd',41);T().kutu(-3.,40.5,7.,23.4,-1.,0).ob('yer',42)
def onyapi(hal):   # hal: 0 1870'ler, 1 bugün, 2 yanık, 3 gece
    P=pencereler();t=T();t.duvar(XA,XB,ZT0,ZT1,P,-.8,0.).ob('sva' if hal!=2 else 'sva2',30);t=T()
    t.duvar(XA,XB,ZT0,ZT1,[(XA+2+i*4.2,XA+3.4+i*4.2,.9+j*KH,2.6+j*KH) for i in range(8) for j in range(4)],6.3,6.9);t.kutu(XA,XA+.8,0,6.3,ZT0,ZT1).kutu(XB-.8,XB,0,6.3,ZT0,ZT1);[t.kutu(XA+.8,XB-.8,0,6.3,ZT0+j*KH-.12,ZT0+j*KH) for j in range(1,NR_)] if hal in(0,3) else [t.kutu(XA+i*(XB-XA)/6-.3,XA+i*(XB-XA)/6+.3,0,6.3,ZT0,ZT1-r_) for i,r_ in zip(range(1,6),(1.5,4,2.6,.8,3.4))]
    t.ob('sva2',30);c=T();s=T()
    for a,b,z0,z1 in P:c.kutu(a-.02,b+.02,-.22,-.16,z0-.02,z1+.02);s.kutu(a-.16,b+.16,-.86,-.78,z0-.16,z0).kutu(a-.16,b+.16,-.86,-.78,z1,z1+.18).kutu(a-.14,a,-.86,-.78,z0,z1).kutu(b,b+.14,-.86,-.78,z0,z1)
    if hal==3:
        d=T();rr_=random.Random(4);c=T()
        for a,b,z0,z1 in P:(d if rr_.random()<.55 else c).kutu(a-.02,b+.02,-.22,-.16,z0-.02,z1+.02)
        d.ob('isik',33)
    c.ob('islik' if hal==2 else 'cam20',33);s.ob('tasd' if hal!=2 else 'sva',30)
    if hal in(0,3) :
        t=T();b=T()   # üst iki katta boydan boya balkon, altta tek tek
        for j in(4,5):
            z=ZT0+j*KH+.1;t.kutu(XA-.2,XB+.2,-2.6,-.8,z-.18,z)
            for i in range(NC*2+1):x=XA+.1+i*(XB-XA-.2)/(NC*2);t.kutu(x-.08,x+.08,-2.55,-2.39,z,z+KH-.2);b.kutu(x-.05,x+.05,-2.5,-2.42,z+.05,z+1.) if i%1 else None
            t.kutu(XA-.1,XB+.1,-2.56,-2.42,z+.95,z+1.05)
            for i in range(110):x=XA+i*(XB-XA)/109;b.kutu(x-.035,x+.035,-2.52,-2.46,z,z+.95)
            for i in range(NC+1):x=XA+.4+i*(XB-XA-.8)/NC;kapsul(b,(x,-.85,z-1.1),(x,-2.4,z-.2),.08,.08,6)
        for j in(1,2,3):
            for i in range(NC):
                if (i+j)%2 and j<3:continue
                a=XA+1.35+i*(XB-XA-1.7)/NC;z=ZT0+j*KH+.6;t.kutu(a-.35,a+1.6,-2.,-.8,z-.12,z).kutu(a-.35,a+1.6,-2.,-1.92,z+.85,z+.93);[b.kutu(a-.33+q*.21,a-.27+q*.21,-1.98,-1.93,z,z+.86) for q in range(10)];[b.kutu(X,X+.05,-1.95,-.8,z+.86,z+.92) for X in(a-.34,a+1.55)]
        t.ob('ahs',32);b.ob('ahs2',32);t=T();cati2(t,XA-.6,XB+.6,-2.9,7.4,ZT1,3.6,.6,.5);t.ob('kiremit',31);t=T()
        for e in(XA-.4,XB+.1):q=len(t.v);t.v+=[(e,-.6,ZT1),(e,7.,ZT1),(e,2.3,ZT1+3.3),(e+.3,-.6,ZT1),(e+.3,7.,ZT1),(e+.3,2.3,ZT1+3.3)];t.f+=[(q,q+1,q+2),(q+3,q+5,q+4)]
        for x in(8,19,30):t.kutu(x-.5,x+.5,4.2,5.2,ZT1,ZT1+4.6)
        t.ob('sva',31)
    else:
        rr_=random.Random(8);t=T();[t.kutu(XA+i*(XB-XA)/24,XA+(i+1)*(XB-XA)/24+.01,-.8,0,ZT1-.02,ZT1+(rr_.uniform(0,.9) if hal==2 else .35)) for i in range(24)];t.ob('sva2' if hal==2 else 'tasd',30)
        if hal==2:
            t=T();u=T()
            for a,b,z0,z1 in P:q=len(t.v);w=rr_.uniform(.1,.5);t.v+=[(a-.05,-.88,z1+.1),(b+.05,-.88,z1+.1),(b+.05-w*.6,-.88,z1+.1+rr_.uniform(.5,1.4)),(a-.05+w,-.88,z1+.1+rr_.uniform(.5,1.4))];t.f.append((q,q+1,q+2,q+3))
            for i in range(16):x=rr_.uniform(1,37);kapsul(u,(x,rr_.uniform(0,6),rr_.uniform(2,11)),(x+rr_.uniform(-4,4),rr_.uniform(0,6),rr_.uniform(9,14)),.16,.12,6)
            for i in range(9):x=1.5+i*4.4;kapsul(u,(x,-.9,ZT0+4*KH-.1),(x+rr_.uniform(-.3,.3),-2.,ZT0+4*KH-.2-rr_.random()),.09,.07,6)
            t.ob('islik',33);u.ob('islik',32)
def alev():   # yangın: çatıda ve balkonlarda alevler
    r=random.Random(12);D=[T(),T(),T()]
    for i in range(150):
        x=r.uniform(XA,XB)
        if i%3:y=r.uniform(-2.6,6.6);z=ZT1+3.6*(1-abs(y-2.3)/5.0)-.4;h=r.uniform(1.6,5.2)*(1.25-abs(x-20)/38)
        else:y=-2.6;z=ZT0+r.choice((3,4,5))*KH+.2;h=r.uniform(1.2,2.9)
        w=h*r.uniform(.17,.26);ph=r.random()*6;ex=r.uniform(-.25,.35)*h
        for k,o in enumerate((1.,.66,.36)):
            t=T();hh=h*o;ww=w*o;t.torna([(ww*.55,0),(ww,hh*.18),(ww*.86,hh*.42),(ww*.45,hh*.72),(.02,hh)],0,0,9,lambda a,q:1+.14*sin(3*a+ph));n=len(D[k].v);D[k].v+=[(x+a+ex*(c/h)**1.6+.12*h*sin(c/h*5+ph)*c/h,y+b-.25*k*w-.02*k,z+c) for a,b,c in t.v];D[k].f+=[tuple(n+e for e in f) for f in t.f]
    [q.ob(m,32,False) for q,m in zip(D,('alev1','alev2','alev3'))];[isik((x,-5,10),1500,1.,(1,.45,.12)) for x in(6,19,32)]
def kucukcati(x0,x1,y0,y1,z,h,pid,al=False):
    t=L()
    if al:cati2(t,y0,y1,-x1,-x0,z,h,.5,.4);t.v=[(-b,a,c) for a,b,c in t.v]
    else:cati2(t,x0,x1,y0,y1,z,h,.5,.4)
    t.ob('kiremit',pid)
def kapi(hal):   # soldaki giriş kulesi, evler, merdiven
    f=lambda a0,a1,z0,z1,n,k:[(a0+(i+.35)*(a1-a0)/n,a0+(i+.35)*(a1-a0)/n+.9,z0+1.1+j*3.,z0+2.6+j*3.) for i in range(n) for j in range(k)]
    for q,(x0,x1,y0,z0,z1,n,k) in enumerate(((-9.4,-1.2,1.6,-9,9.4,3,6),(-17.6,-9.6,3.2,-8,3.6,3,3))):
        t=T();P=f(x0,x1,z0,z1,n,k);t.duvar(x0,x1,z0,z1,P,y0,y0+.7).kutu(x0,x0+.7,y0+.7,10.5,z0,z1).kutu(x1-.7,x1,y0+.7,10.5,z0,z1).ob(('sva','sva2')[q],44+q);c=T();[c.kutu(a,b,y0+.45,y0+.5,u,v) for a,b,u,v in P];c.ob('isik' if hal==3 else 'cam20',44+q);kucukcati(x0,x1,y0,11,z1,2.1,46+q);T().kutu(x0-.6,x1+.4,y0-.5,11,-24,z0+.01).ob('tasd',48)
patika=lambda x:-7.+max(0,min(1,(x+64)/44.))*7.6
def yol():
    t=T();r=random.Random(3);x=-104.
    while x<-17.4:
        z=patika(x);d=5.0 if x>-70 else 4.2;t.kutu(x,x+.62,d-1.4,10.6,z-14,z+.02*r.random());x+=.6
    t.ob('yer',49);t=T();x=-104.
    while x<-18.:z=patika(x);d=5. if x>-70 else 4.2;t.kutu(x,x+.18,d-1.3,d-1.14,z,z+1.);t.kutu(x,x+1.8,d-1.27,d-1.17,min(z,patika(x+1.8))+.92,max(z,patika(x+1.8))+1.02) if patika(x)==patika(x+1.8) else kapsul(t,(x,d-1.22,z+.97),(x+1.8,d-1.22,patika(x+1.8)+.97),.05,.05,6);x+=1.8
    t.ob('ahs2',50)
def kemer(harap=False):   # kayaya yaslanan su kemeri: on göz
    t=T();n=10;w=4.7;x0=-65.6;zt=9.2;R_=1.72;y0,y1=7.6,9.9
    for i in range(n+1):x=x0+i*w;t.kutu(x-.63,x+.63,y0,y1,patika(x)-3,zt-1.35-R_-.15)
    for i in range(n):
        c=x0+(i+.5)*w
        for k in range(14):
            a,b=pi*k/14,pi*(k+1)/14;zc=zt-1.35-R_-.15;q=len(t.v);t.v+=[(c+R_*cos(a),y0,zc+R_*sin(a)),(c+R_*cos(b),y0,zc+R_*sin(b)),(c+R_*cos(b),y0,zt-.35),(c+R_*cos(a),y0,zt-.35),(c+R_*cos(a),y1,zc+R_*sin(a)),(c+R_*cos(b),y1,zc+R_*sin(b))];t.f+=[(q,q+1,q+2,q+3),(q,q+4,q+5,q+1)]
        t.kutu(c-w/2,c+w/2+.01,y0+.0,y0+.02,zt-1.36,zt-.35) if 0 else None
        for e in(-1,1):t.kutu(*sorted((c+e*R_,c+e*(w/2+.005))),y0,y1,zt-1.36-R_-.15,zt-.35)
    t.kutu(x0-.7,x0+n*w+.7,y0-.18,y1,zt-.35,zt-.12).kutu(x0-.7,x0+n*w+.7,y0,y0+.45,zt-.12,zt+.35).ob('tasd',52);t=T()
    for i in range(n):
        c=x0+(i+.5)*w
        for k in range(11):a=pi*(k+.5)/11;b=.13;zc=zt-1.35-R_-.15;q=len(t.v);t.v+=[(c+R_*cos(a-b),y0-.06,zc+R_*sin(a-b)),(c+R_*cos(a+b),y0-.06,zc+R_*sin(a+b)),(c+(R_+.5)*cos(a+b),y0-.06,zc+(R_+.5)*sin(a+b)),(c+(R_+.5)*cos(a-b),y0-.06,zc+(R_+.5)*sin(a-b))];t.f.append((q,q+1,q+2,q+3))
    t.ob('sva2',53);T().kutu(x0-.7,-9.,y0+.45,y1,zt-.12,zt+.12).ob('su',54)
def avlu(hal=0):
    t=T();t.kutu(.6,16.3,15.6,16.4,0,8.7).ob('sva2',60);resim([(.6,15.56,0),(16.3,15.56,0),(16.3,15.56,8.7),(.6,15.56,8.7)],(0,0,1,1),61)   # mağara ağzındaki resimli duvar
    t=T();c=T();t.kutu(2.3,4.5,15.35,15.58,0,3.5);c.kutu(2.6,4.2,15.30,15.36,0,3.1);P=[(5.6,3.6),(14.2,3.6),(3.,5.6),(6.2,5.9),(14.4,6.1)]
    for x,z in P:t.kutu(x-.55,x+.55,15.40,15.58,z-.15,z+1.75);c.kutu(x-.36,x+.36,15.36,15.41,z,z+1.55)
    t.ob('sva',62);c.ob('islik',63)
    cx,cy,R_=10.2,13.6,1.95;t=T();t.kutu(cx-R_,cx+R_,cy,15.6,0,5.6).ob('sva2',64);silindir(cx,cy,R_,0,5.6,-pi,0,(0,0,.62,.70),65);[resim([(cx+e*(R_+.02),*( (15.55,0) if e<0 else (cy,0))),(cx+e*(R_+.02),*((cy,0) if e<0 else (15.55,0))),(cx+e*(R_+.02),*((cy,5.6) if e<0 else (15.55,5.6))),(cx+e*(R_+.02),*((15.55,5.6) if e<0 else (cy,5.6)))],(.65,0,.8,.7),65) for e in(-1,1)]
    t=T();n=22   # apsisin çatısı
    for i in range(n):a,b=-pi+pi*i/n,-pi+pi*(i+1)/n;q=len(t.v);t.v+=[(cx+(R_+.4)*cos(a),cy+(R_+.4)*sin(a),5.55),(cx+(R_+.4)*cos(b),cy+(R_+.4)*sin(b),5.55),(cx,cy+.2,7.2)];t.f.append((q,q+1,q+2))
    q=len(t.v);t.v+=[(cx-R_-.4,cy,5.55),(cx-R_-.4,15.55,5.55),(cx,15.55,7.2),(cx,cy+.2,7.2),(cx+R_+.4,cy,5.55),(cx+R_+.4,15.55,5.55)];t.f+=[(q,q+1,q+2,q+3),(q+4,q+3,q+2,q+5)];t.ob('kiremit',66)
    t=T();t.torna([(.95,0),(1.0,.75),(1.12,.85),(1.12,.98),(.9,.98),(.85,.5)],6.4,11.4,8).ob('tasd',67);T().torna([(.86,.8),(.86,.82)],6.4,11.4,8).ob('su',67)   # ayazma teknesi
    t=T();c=T();P=[(19.,19.8,1.2,2.6)];t.duvar(17.6,22.2,0,4.6,[(20.4,21.5,0,2.4),(18.4,19.2,1.3,2.7)],17.2,17.8).kutu(17.6,18.2,17.8,22,0,4.6).kutu(21.6,22.2,17.8,22,0,4.6);q=len(t.v);t.v+=[(17.6,17.2,4.6),(22.2,17.2,4.6),(19.9,17.2,6.4)];t.f.append((q,q+1,q+2));t.ob('sva',68);T().kutu(18.2,21.6,18.6,18.7,0,4.6).ob('islik',68);kucukcati(17.6,22.2,17.,22.4,4.6,1.75,69,True)
    P=[(25.2+i*2.9,26.4+i*2.9,1.+j*3.4,2.6+j*3.4) for i in range(4) for j in range(2)];t=T();t.duvar(24.4,37.6,0,6.9,P,15.,15.6).kutu(24.4,25,15.6,22,0,6.9).kutu(37,37.6,15.6,22,0,6.9).ob('sva',70);T().kutu(25,37,15.9,16,0,6.9).ob('islik' if hal!=3 else 'isik',71);kucukcati(24.4,37.6,13.2 if hal==0 else 14.8,22.4,6.9,2.2,72)
    if hal==0:   # avluya bakan ahşap sundurma
        t=T();t.kutu(24.2,37.8,13.3,15,3.25,3.45).kutu(24.2,37.8,13.3,13.42,4.35,4.45)
        for i in range(7):x=24.4+i*2.2;t.kutu(x-.09,x+.09,13.3,13.48,0,6.9)
        for i in range(48):x=24.3+i*.284;t.kutu(x-.03,x+.03,13.34,13.40,3.45,4.35)
        t.ob('ahs',73)
    t=T();n=14   # girişten avluya inen merdiven
    for i in range(n):t.kutu(-3+i*.42,-3+(i+1)*.42+.01,8.2,10.6,-.5,(n-i)*.40)
    t.ob('yer',74)
def kesis(x,y,z,g,i,kol=None,yuk=False):
    insan(x,y,z,g,'kadife',90+i%6,kol or (((.1,-.5),(.1,-.5)),((.45,.0),(.1,-.5)),((.35,-.1),(.35,-.1)))[i%3],1.68,.05,.10,1.0);t=L();t.torna([(.115,1.60),(.12,1.62),(.125,1.80),(.02,1.82)],0,.0,14);t.torna([(.09,1.36),(.10,1.46),(.06,1.52)],0,-.05,10);t.v[-0:];t.tasi(x,y,z,g).ob('kadife',90+i%6,False)
    if yuk:t=L();t.kutu(-.26,.26,.14,.50,.95,1.45);t.tasi(x,y,z,g).ob(('k2','ahs','k4','krem')[i%4],90+i%6)
def ladinler_yakin(r):
    t=[T(),T()]
    for i in range(210):x=r.uniform(-75,60);z=r.uniform(-62,-24);cam_(t[i%2],x,ky(x,z)-1.,z,r.uniform(5,9),r)
    t[0].ob('ladin',7,False);t[1].ob('ladin2',7,False)
YS_=lambda u:((-150+128*u,-300+232*u,-50+66*u),(6+6*u,-10+15*u,-24+25*u),31+2*u)
G=dict(gunes=(-.52,-.70,.50),guc=4.0,gg=.9)
def tum(hal):kaya();vadi();r=random.Random(20);orman(r);ladinler_yakin(r);altyapi();onyapi(hal);kapi(hal);yol();kemer();avlu(0 if hal in(0,) else hal)
if ad in('VS','GS','US','RS','FG','HS'):
    p,h,f=YS_(0 if ad=='VS' else 1);kam(p,h,f,20000);hal={'US':0,'FG':3}.get(ad,1)
    if ad=='HS':kam((-66,-352,-70),(8,-60,-128),30,20000)
    tum(hal);r=random.Random(5)
    if ad in('VS','GS','HS'):[bb.turist(x,4.6,patika(x)+.02,i,(pi/2 if i%3 else -pi/2)) for i,x in enumerate(r.uniform(-100,-19) for _ in range(26))]
    if ad=='US':[kesis(x,4.8,patika(x)+.02,(-pi/2,pi/2)[i%2],i) for i,x in enumerate((-22,-27,-34,-41,-49,-60))];[kesis(x,-1.7,ZT0+5*KH+.1,pi+r.uniform(-.5,.5)-pi,i) for i,x in enumerate((4,9.5,17,23.6,31))]
    if ad=='RS':   # halatlı işçiler ve çelik ağ
        t=T();c=T();A=[(4,46,30),(14,50,24),(25,44,20),(34,52,33),(-8,48,27)]
        for i,(x,za,zb) in enumerate(A):
            P=[(x+.3*sin(q),ky(x,za+(zb-za)*q/8)-1.0-.2*(q>0),za+(zb-za)*q/8) for q in range(9)];tel(t,P,.09,.09,6);y=P[-1][1]-.5;bb.turist(x,y,zb-1.7,i*3+1,pi);q=T();q.torna([(.17,zb),(.18,zb+.08),(.12,zb+.24),(.01,zb+.29)],x,y,12);q.ob('turuncu',90+i%6,False)
        for i in range(8):x=9+i*3.4;tel(c,[(x,ky(x,z)-.7,z) for z in range(22,44,3)],.03,.03,5)
        for j in range(7):z=22+j*3.4;tel(c,[(9+q*2.4,ky(9+q*2.4,z)-.7,z) for q in range(11)],.03,.03,5)
        t.ob('turuncu',98);c.ob('celik',97)
        for i in range(7):bb.turist(-60+i*6.5,4.7,patika(-60+i*6.5)+.02,i*3+1,1.5)
    g=G if ad!='FG' else dict(gunes=(.45,-.60,.66),guc=.55,gok=(.30,.40,.75),gg=.22)
    if ad=='FG':[isik((x,-4,z),260,.6) for x in(6,19,32) for z in(-2,8)];isik((-5,0,6),160,.5)
    bitir(dict(mer=(18,0,ZT0),cep=(19,-1,3),cepu=(19,-1,ZT1+2),balkon=(28,-2.5,ZT0+5*KH),p0=(8,-1,1),kem=(-42,7,8),kapi=(-5,1,6),v0=(18,-150,-299),v1=(18,-1,ZT0-2),ag=(20,ky(20,34),34),isci=(14,ky(14,24),24),dere=(-20,-236,-299)),**g,YOL=YS_ if ad=='VS' and len(sys.argv)>4 else None)
elif ad in('KB','KC','KY','KF'):
    kam((3,-43,38),(17.0,8,-.2),43,20000);kaya();r=random.Random(20);ladinler_yakin(r);altyapi();kapi(0);yol();kemer();avlu(0 if ad!='KY' else 2)
    if ad!='KC':onyapi(0 if ad in('KB','KF') else 2)
    if ad=='KF':alev()
    if ad not in('KY','KF'):
        for i,(x,y,g) in enumerate(((3.6,13.9,2.8),(7.8,10.2,.8),(13.6,11.,-2.),(14.8,10.6,1.4),(19.,14.5,.4),(26,11.4,-1.2),(31,10.2,2.2),(22.6,9.4,.2))):kesis(x,y,.02,g,i)
        for i,(x,c) in enumerate(((16.,'k2'),(29.5,'k4'),(34,'mavi'))):kisi(x,12.4 if i else 12.8,.02,1.5*i,i+1)
    bitir(dict(avlu=(20,11.5,0),magara=(4,15.6,5.),kilise=(8,15.5,7.),apsis=(10.2,11.7,4.6),konuk=(31,14,6),cati=(19,2,ZT1+3),b0=(XA,-2.6,ZT0+4*KH),pen=[19,-1,2][0:3],mer=(18,0,ZT0),a1=(10,-1,10),a2=(24,-1,6),a3=(32,-1,11),a4=(5,-1,4),a5=(18,-1,13)),**G)
elif ad=='RD':
    kam((15.4,7.6,2.7),(7.2,15.5,3.9),27,3000);kaya();altyapi();avlu(0);kesis(5.4,13.6,.02,2.7,0,((.5,.55),(.1,-.5)));kesis(3.7,12.6,.02,2.4,2);kisi(12.7,10.7,.02,2.6,1);T().kutu(-2,40,6.3,6.9,-6,4).ob('sva2',30)
    bitir(dict(duvar=(13.6,15.5,2.),apsis=(10.0,11.7,3.4),kapi=(3.4,15.3,2.6),ust=(6.6,15.5,7.4),orta=(8,15.5,4),tekne=(6.4,11.4,1)),gunes=(.10,-.80,.62),guc=3.4,gg=1.15)
elif ad in('AQ','AM'):
    kam((-82,-19,9.5),(-38,8.2,2.2),34,20000);kaya();r=random.Random(20);vadi();orman(r);ladinler_yakin(r);altyapi();onyapi(0);kapi(0);yol();kemer()
    if ad=='AQ':
        for i,(x,y,g) in enumerate(((-60,5.4,pi/2),(-58.6,6.2,pi/2),(-47,5.2,-pi/2),(-38,5.6,pi/2),(-30,5.4,-pi/2))):(kesis if i%2==0 else kisi)(x,y,patika(x)+.03,g,i)
    else:[kesis(-68+k*2.9+.4*(k%2),5.1+.9*(k%2),patika(-68+k*2.9)+.03,-pi/2,k,None,k%3!=1) for k in range(15)]
    bitir(dict(goz=(-49.1,7.5,6.5),su=(-56,7.6,9.3),kuyruk=(-60,5.4,patika(-60)+1.3),kap=(-14,3,3),orta=(-44,7,3)),**G)
