"""Bölüm 13 · Troya. VB/GB bugün geniş, UB MÖ 1300 geniş, FB yangın (MÖ 1180), SB 1873 yarık, HB hazine, KC tepe kesilmeden, KB dokuz katman kesiti,
DB sur yakın, EB iç kale evleri, PB yedinci Troya: küpler ve sapan taşları. Geniş bakış güneyden kuzeye: +y kuzey, deniz arkada. Ölçek sıkıştırılmış, yerleşim temsilîdir."""
from ortak import *
import bugun as bb,numpy as np
for a,c in dict(kirec=(.80,.72,.58),kirec2=(.68,.60,.47),kerpic=(.76,.56,.36),kerpic2=(.66,.47,.30),siva=(.86,.75,.57),siva2=(.80,.62,.44),dam=(.66,.54,.36),su=(.16,.40,.52),yun1=(.54,.18,.13),yun2=(.20,.32,.46),yun3=(.72,.54,.20),yun4=(.36,.42,.24),keten=(.90,.84,.70),altins=(.88,.54,.09),gumus=(.72,.72,.70),bakir=(.62,.32,.16),kup=(.70,.38,.20),kup2=(.78,.52,.32),kuru=(.76,.66,.40),toprakd=(.68,.54,.35),fes=(.62,.10,.08),yelek=(.22,.18,.18),bronz=(.66,.44,.16),mermer=(.86,.83,.76),brans=(.90,.88,.82),
 k1t=(.62,.47,.31),k2t=(.70,.30,.17),k3t=(.80,.62,.38),k4t=(.58,.44,.33),k5t=(.84,.70,.47),k6t=(.66,.52,.34),k7t=(.42,.28,.21),k8t=(.76,.62,.44),k9t=(.88,.78,.58)).items():M[a]=mat(a,c,.9,o=.8)
M['alev']=mat('alev',(1.,.62,.16),.6);karis('ovaB',(.74,.66,.36),(.54,.56,.26),.03);karis('ovaY',(.72,.63,.36),(.52,.54,.26),.16);karis('sokakB',(.76,.62,.43),(.68,.55,.36),.05);karis('yarik',(.68,.52,.34),(.54,.39,.25),.12)
def tabaka():   # 1873 yarığının katmanlı duvarı
    m=bpy.data.materials.new('tabaka');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.95;g=n.nodes.new('ShaderNodeNewGeometry');v=n.nodes.new('ShaderNodeMapping');v.inputs['Scale'].default_value=(.05,.05,.42);t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.;t.inputs['Detail'].default_value=5;r=n.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.34;e[1].position=.68;e[0].color=(.40,.25,.15,1);e[1].color=(.84,.68,.44,1);q=e.new(.50);q.color=(.66,.46,.28,1)
    n.links.new(g.outputs['Position'],v.inputs[0]);n.links.new(v.outputs[0],t.inputs['Vector']);n.links.new(t.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],b.inputs['Base Color']);M['tabaka']=m
tabaka()
REN=('yun1','yun2','yun3','keten','yun4','yun1');KOL=(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.5,-.2),(.5,-.2)),((.8,-.5),(.8,-.55)),((.1,-.5),(.7,.3)))
GB_=dict(gunes=(-.52,-.62,.58),guc=4.2,gg=.85)
def halkB(P):
    for i,q in enumerate(P):
        x,y,z,g=q[:4];k=q[4] if len(q)>4 else i%3;b=1.60+.03*(i%4);insan(x,y,z,g,REN[i%6],90+i%6,KOL[k],b,.5 if k==3 else 0,.10,.95 if i%2 else .55)
        if i%2:t=L();t.torna([(b*.075,b*.80),(b*.072,b*.86),(b*.070,b*.93),(b*.052,b*.99),(.01,b*1.01)],0,b*.024,14,lambda a,q:1 if sin(a)>-.3 else .6);t.tasi(x,y,z,g).ob('sac',90+i%6)
def savasci(x,y,z,g,pid):   # tunç miğfer, mızrak, kalkan
    insan(x,y,z,g,'yun1',pid,((.7,.1),(.35,-.2)),1.70,0,.10,.55);t=L();t.torna([(.105,1.54),(.115,1.60),(.09,1.72),(.01,1.80)],0,0,12);kapsul(t,(-.32,-.36,.0),(-.32,-.36,2.4),.022,.022,6);t.torna([(.004,2.35),(.05,2.46),(.004,2.72)],-.32,-.36,7);t.tasi(x,y,z,g).ob('bronz',pid);t=L();n=len(t.v);t.torna([(.004,-.06),(.30,-.03),(.42,.02),(.42,.05),(.004,.05)],0,0,18);t.v[n:]=[(a+.30,-c-.42,b+1.0) for a,b,c in t.v[n:]];t.tasi(x,y,z,g).ob('yun3',pid)
def pit(t,x,y,z,s=1.):t.torna([(.10*s,z),(.34*s,.18*s+z),(.50*s,.70*s+z),(.47*s,1.12*s+z),(.27*s,1.46*s+z),(.25*s,1.54*s+z),(.34*s,1.62*s+z),(.34*s,1.68*s+z)],x,y,18)
def megaron(x,y,z,w,d,h,g,p,r,kat=2,yk=False):   # dar yüzünde sundurması olan uzun ev; giriş -Y
    t=L();a,b=w/2,d/2;s=2.4 if yk else 1.8;H=h*kat
    t.kutu(-a,a,-b+s,b,-5,H);[t.kutu(*sorted((q*a,q*(a-.6))),-b,-b+s,-5,H-.005) for q in(-1,1)];t.kutu(-a-.03,a+.03,-b-.03,-b+s-.01,H-.6,H-.012);t.kutu(-a-.14,a+.14,-b-.14,b+.14,H-.01,H+.55) if 1 else 0
    if kat==2:t.kutu(-a+.02,a-.02,-b+.05,-b+s+.1,h-.15,h+.15)
    t.tasi(x,y,z,g).ob(('siva','siva2','kerpic')[p%3],p);t=L();t.kutu(-a+.3,a-.3,-b+.3,b-.3,H+.5,H+.6).tasi(x,y,z,g).ob('dam',p)
    t=L();t.kutu(-a-.10,a+.10,-b+s-.05,b+.10,-5,1.3);t.tasi(x,y,z,g).ob('kirec2',p)
    k=L();k.kutu(-.7,.7,-b+s-.10,-b+s+.1,0,2.5);[k.kutu(*sorted((q*(a+.05),q*(a-.1))),c-.35,c+.35,zz,zz+.9) for q in(-1,1) for c in np.arange(-b+s+1.6,b-1,2.6) for zz in((h+.9,) if kat==2 else (h-1.4,))]
    if kat==2:[k.kutu(c-.35,c+.35,-b+s-.06,-b+s+.1,h+.7,h+2.) for c in(-a*.5,a*.5)]
    k.tasi(x,y,z,g).ob('koyu',p);t=L();[t.torna([(.22,-.2),(.24,.1),(.17,.2),(.21,h*kat-.65)],q*a*.38,-b+.35,9) for q in(-1,1)];[t.kutu(-a-.35,-a+.05,c-.09,c+.09,H-.5,H-.3) for c in np.arange(-b+.6,b,1.1)];t.tasi(x,y,z,g).ob('ahsap',p)
# ---- geniş arazi
ss=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
EA,EB,EY=76.,56.,40.
ee=lambda x,y:np.sqrt((np.asarray(x,float)/EA)**2+((np.asarray(y,float)-EY)/EB)**2)
def hzT(x,y,yeni=True):
    x=np.asarray(x,float);y=np.asarray(y,float);e=ee(x,y);o=1.0*np.sin(x*.04+1)*np.cos(y*.047)+.6*np.sin(x*.1+y*.07);kuz=ss((y-92)/75)
    z=o*(1-.6*kuz)*np.where(e<1.1,.25,1)-13*kuz
    if yeni:z=np.where(e<1.0,0,z);tep=6*ss((1.04-e)/.03)+3.5*ss((.70-e)/.03)+3.5*ss((.37-e)/.03);z=np.maximum(z,-13+13*ss((1.35-e)/.3))*(e<1.36)+z*(e>=1.36) if 0 else z+tep+13*kuz*ss((1.25-e)/.22)
    else:
        z=z+(18.0+1.5*np.sin(x*.09)*np.cos(y*.11)+.8*np.sin(x*.23+y*.19))*ss((1.14-e)/.42)+13*kuz*ss((1.25-e)/.3)
        yr=ss((10.5-np.abs(x+6-.05*(y-40)))/3.2)*ss((y-6)/7);z=z-yr*(np.maximum(0,z-1.2)*.96)   # Schliemann yarığı
        for a,b,c,d in((30,28,12,8),(-36,42,11,10),(34,58,10,7)):z=z-3.2*ss((1.15-np.maximum(np.abs(x-a)/c,np.abs(y-b)/d))/.2)   # kazı alanları
    D=np.sqrt((x/205)**2+((y-20)/148)**2);
    if yeni:z=z-3.2*np.exp(-((D-1)*24)**2)-5*ss((y-205)/22)
    return z
def genisB(ad):
    yeni=ad!='bugun';gece=ad=='yangin';hz=lambda x,y:float(hzT(x,y,yeni));r=random.Random(13)
    X=np.concatenate([np.arange(-900,-230,18),np.arange(-230,230,1.5),np.arange(230,900,18)]);Y=np.concatenate([np.arange(-240,-150,3.),np.arange(-150,175,1.5),np.arange(175,700,14)]);XX,YY=np.meshgrid(X,Y);ZZ=hzT(XX,YY,yeni)-.1;E=ee(XX,YY);DD=np.sqrt((XX/205)**2+((YY-20)/148)**2);nx=len(X);v=list(zip(XX.ravel().tolist(),YY.ravel().tolist(),ZZ.ravel().tolist()));zz=ZZ.ravel();e_=E.ravel();dd=DD.ravel();A=[];B=[];K=[]
    for j in range(len(Y)-1):
        for i in range(nx-1):
            q=(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i);dz=max(zz[k] for k in q)-min(zz[k] for k in q);c=q[0]
            (K if dz>1.25 and abs(X[i])<235 else B if (yeni and (dd[c]<.955 and Y[j]<96 or e_[c]<1.03)) else A).append(q)
    ob('arazi',v,A,'ovaB',6,False);ob('dik',v,K,'kirec2' if yeni else 'yarik',6,False);(ob('ic',v,B,'sokakB',6,False) if B else 0)
    if yeni:ob('koy',[(-2500,196,-13.7),(2500,190,-13.7),(2500,2300,-13.7),(-2500,2300,-13.7)],[(0,1,2,3)],'su',8)
    else:ob('ova',[(-4000,690,-13.2),(4000,690,-13.2),(4000,1500,-13.2),(-4000,1500,-13.2)],[(0,1,2,3)],'ovaB',6);ob('koy',[(-5000,1250,-12.9),(5000,1150,-12.9),(5000,2500,-12.9),(-5000,2500,-12.9)],[(0,1,2,3)],'su',8)
    v=[];f=[]
    for j,(yy,hh) in enumerate(((2300,90),(2900,190))):
        n=len(v)
        for i in range(190):x=-4900+i*52;q=max(0,noise.noise(Vector((i*.10,j*5.,3)))+.45)*hh;v+=[(x,yy,-60),(x,yy,q)]
        for i in range(189):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9)
    def elips(a,e=1.):return e*EA*cos(a),EY+e*EB*sin(a)
    KP=[rad(x) for x in(-97,-38,22,150,205)]   # kapılar
    def sur(a0,a1,p,h1,h2,kr=None):   # testere dişi bölümler; eğimli taş + kerpiç
        n=max(1,round(abs(a1-a0)*66/9.))
        for i in range(n):
            A0,A1=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n;xa,ya=elips(A0,1.055);xb,yb=elips(A1,1.055);L0=math.hypot(xb-xa,yb-ya);g=math.atan2(yb-ya,xb-xa);cx,cy=(xa+xb)/2,(ya+yb)/2;z=min(hz(cx*1.03,cy+(cy-EY)*.03),hz(cx,cy),2) if yeni else hz(cx*1.02,cy+(cy-EY)*.02)
            H1=h1*(1 if kr is None else kr(i));t=L();y0=-1.5+(.35 if i%2 else 0);k=0;w=L0/2+.05
            pr=[(y0-1.3,-2),(y0-1.2,0),(y0,H1),(4,H1),(4,-2)];t.profil(pr,-w,w);t.tasi(cx,cy,z,g).ob('kirec',p)
            if h2:t=L();t.kutu(-w,w,y0+.35,1.6,H1-.02,H1+h2).kutu(-w,w,y0+.3,y0+.75,H1+h2-.02,H1+h2+1.0).tasi(cx,cy,z,g).ob('kerpic',p+1)
    if yeni:
        KP2=sorted(KP);ar=rad(3.2)
        for a,b in zip(KP2,KP2[1:]+[KP2[0]+2*pi]):sur(a+ar,b-ar,20,5.2,3.8)
        for a,p in((rad(-91.5),24),(rad(-62),26),(rad(-31),24),(rad(5),26),(rad(-128),26),(rad(-165),24)):   # kuleler
            x,y=elips(a,1.10);g=a+pi/2;t=L();z=min(hz(*elips(a,1.16)),2);t.profil([(-5.6,-2),(-5.4,0),(-4.4,6.4),(5,6.4),(5,-2)],-5.,5.);t.tasi(x,y,z,g).ob('kirec',p);t=L();t.kutu(-4.7,4.7,-4.1,4.8,6.38,12.6);[t.kutu(*q,12.58,13.8) for q in((-4.8,4.8,-4.2,-3.7),(-4.8,4.8,4.4,4.9),(-4.8,-4.3,-3.7,4.4),(4.3,4.8,-3.7,4.4))];t.tasi(x,y,z,g).ob('kerpic',p+1);k=L();[k.kutu(q-.35,q+.35,-4.16,-4.,9.4,10.6) for q in(-2.2,2.2)];k.tasi(x,y,z,g).ob('koyu',p+1)
        # iç kale: üç halka megaron
        for hal,(e,n,w,d) in enumerate(((.865,23,8.6,13.),(.545,12,9.,14.),)):
            for i in range(n):
                a=2*pi*i/n+.13*hal
                if min(abs((a-k+pi)%(2*pi)-pi) for k in KP)<rad(6.5 if hal==0 else 5):continue
                x,y=elips(a,e);w2=w*r.uniform(.85,1.12);d2=min(d*r.uniform(.8,1.),13.5 if hal else 12.6);megaron(x,y,hz(x,y)+.1,w2,d2*(1. if hal else .98),r.uniform(3.2,3.7),a+pi/2+r.uniform(-.06,.06)+(pi if hal==0 else 0)*0,30+hal*24+i,r,2 if r.random()<.72 else 1)
        megaron(-6,38,hz(-6,38)+.1,14,26,5.,.15,80,r,2,True);megaron(13,46,hz(13,46)+.1,9,17,4.4,.05,82,r,2,True)
        # aşağı şehir
        EV=[];yolf=lambda x,y:min([abs(x+9+.05*(y+20)) if y<-10 else 9e9]+[abs(math.atan2((y-EY)/EB,x/EA)-a)*math.hypot(x,y-EY) if y>-60 else 9e9 for a in(rad(-38),)])
        for _ in range(26000):
            if len(EV)>420:break
            x,y=r.uniform(-196,196),r.uniform(-122,90);d=math.sqrt((x/205)**2+((y-20)/148)**2)
            if d>.915 or ee(x,y)<1.30 or yolf(x,y)<4.6 or any((x-a)**2+(y-b)**2<8.4**2 for a,b in EV):continue
            EV.append((x,y))
        for i,(x,y) in enumerate(EV):
            a,b,h=r.uniform(2.8,4.),r.uniform(2.6,3.6),r.uniform(2.8,3.6)*(1.7 if i%7==0 else 1);g=r.uniform(-.25,.25);z=min(hz(x-3,y-3),hz(x+3,y+3),hz(x,y));p=100+i%70;t=L();t.kutu(-a,a,-b,b,-3,h);[t.kutu(*q,h-.01,h+.42) for q in((-a,a,-b,-b+.3),(-a,a,b-.3,b),(-a,-a+.3,-b+.3,b-.3),(a-.3,a,-b+.3,b-.3))];t.tasi(x,y,z,g).ob(('siva','kerpic','siva2')[i%3],p);L().kutu(-a+.31,a-.31,-b+.31,b-.31,h,h+.07).tasi(x,y,z,g).ob('dam' if i%4 else 'kuru',p);k=L().kutu(-.5,.5,-b-.05,-b+.1,0,2.).kutu(a*.4,a*.4+.7,-b-.05,-b+.1,h-1.5,h-.7);k.tasi(x,y,z,g).ob('koyu',p)
        t=T()   # hendek arkasında ahşap çit
        for i in range(330):
            a=pi+pi*i/329*1.0;x,y=.945*205*cos(a),20+.945*148*sin(a)
            if abs(x+9+.05*(y+20))<4:continue
            z=hz(x,y);t.kutu(x-.62,x+.62,y-.16,y+.16,z-.6,z+2.5+.3*(i%2))
        t.ob('ahsap',172)
        w=T();P=[(3,-240),(0,-180),(-4,-120),(-9,-40),(-9.5,-22),(-9.5,-8)]
    else:
        # bugün: sur parçaları, temeller, odeon, koruma çatısı, gezi yolu
        kr=lambda i:.55+.45*noise.noise(Vector((i*.6,2,1)))
        sur(rad(-88),rad(-42),20,4.6,0,lambda i:.75+.3*noise.noise(Vector((i*.5,1,1))));sur(rad(-34),rad(16),22,4.8,0,lambda i:.8+.35*noise.noise(Vector((i*.5,4,1))));sur(rad(-150),rad(-112),24,3.,0,kr)
        x,y=elips(rad(-31),1.10);t=L();t.profil([(-5.6,-2),(-5.4,0),(-4.6,4.6),(5,4.6),(5,-2)],-5.,5.);t.tasi(x,y,hz(x,y),rad(-31)+pi/2).ob('kirec',26)
        t=T()
        def sira(x0,y0,x1,y1,h0,h1,g_=.55):
            n=max(1,int(math.hypot(x1-x0,y1-y0)/1.15))
            for i in range(n):x,y=x0+(x1-x0)*(i+.5)/n,y0+(y1-y0)*(i+.5)/n;tirtik(t,x-.62,x+.62,y-g_,y+g_,hz(x,y)-.8,hz(x,y)+r.uniform(h0,h1),r,.14)
        for a,b,c,d in((30,28,10,6),(-36,42,9,8),(34,58,8,5),(-30,18,8,5),(8,20,6,5),(50,40,7,6),(-52,30,7,6),(-20,64,6,7),(16,72,8,6)):
            sira(a-c,b-d,a+c,b-d,.5,1.6);sira(a-c,b+d,a+c,b+d,.5,1.6);sira(a-c,b-d,a-c,b+d,.5,1.6);sira(a+c,b-d,a+c,b+d,.5,1.6);sira(a-c*.2,b-d,a-c*.2,b+d,.4,1.2)
        for k in range(3):sira(-10+k*.3+3*k,14,-10+3*k+2,14.2,.5,1.4)
        t.ob('kirec',34)
        t=T()   # odeon
        for k in range(8):
            R=5+k*1.15
            for i in range(26):a,b=pi*i/26+pi*0,pi*(i+1)/26;x0,y0=-8,-31;j=len(t.v);zz_=.5+k*.62;t.v+=[(x0+q*cos(u),y0+q*sin(u),h) for h in(-1,zz_) for q,u in((R,a),(R+1.2,a),(R+1.2,b),(R,b))];t.f+=[(j+4,j+5,j+6,j+7),(j,j+1,j+5,j+4),(j+3,j+7,j+6,j+2),(j,j+4,j+7,j+3)]
        t.kutu(-15,-1,-33.4,-32,-.5,.7);t.ob('mermer',36)
        x,y=22,47;z=hz(x,y);t=T();[kapsul(t,(x+a,y+b,z-1),(x+a*1.05,y+b*1.05,z+7),.16,.13,7) for a in(-9,0,9) for b in(-6,6)];t.ob('celik',38);v=[];n=12   # gerili koruma çatısı
        for j in range(n+1):
            for i in range(n+1):u,w_=i/n*2-1,j/n*2-1;v.append((x+u*11,y+w_*7.6,z+7+1.6*(1-u*u)*(1-.5*w_*w_)+.5*abs(w_)))
        ob('cati',v,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],'brans',39,False)
        t=T()   # sütun tamburları, mermer bloklar
        for _ in range(60):x,y=r.uniform(-60,60),r.uniform(-46,-24);z=hz(x,y);s=r.uniform(.5,1.);(tirtik(t,x-s,x+s,y-s*.5,y+s*.5,z-.3,z+s*.8,r,.06) if r.random()<.7 else t.torna([(s*.6,z-.2),(s*.6,z+s*1.4)],x,y,14)) if abs(x+8)>17 or y<-44 else 0
        t.ob('mermer',37);w=T();P=[(40,-240),(26,-150),(16,-90),(14,-52),(30,-34),(56,-26),(80,0)]
    for (xa,ya),(xb,yb) in zip(P,P[1:]):
        N=max(2,int(math.hypot(xb-xa,yb-ya)/2.));d=math.hypot(xb-xa,yb-ya);p,q=-(yb-ya)/d*2.2,(xb-xa)/d*2.2
        for i in range(N):
            k=len(w.v)
            for e in(i/N,(i+1)/N):x,y=xa+(xb-xa)*e,ya+(yb-ya)*e;zc=max(hz(x,y),0 if yeni and y<-100 else -9);w.v+=[(x-p,y-q,max(hz(x-p,y-q),zc)+.2),(x+p,y+q,max(hz(x+p,y+q),zc)+.2)]
            w.f.append((k,k+1,k+3,k+2))
    w.ob('toprakd',17)
    def yolda():
        j=r.randrange(len(P)-1);e=r.random();return P[j][0]+(P[j+1][0]-P[j][0])*e+r.uniform(-1.6,1.6),P[j][1]+(P[j+1][1]-P[j][1])*e
    if yeni:
        if not gece:halkB([(lambda q:(*q,max(hz(*q),0 if q[1]<-100 else -5)+.25,r.random()*6))(yolda()) for _ in range(46)]+[(x,y,hz(x,y)+.1,r.random()*6) for x,y in((r.uniform(-30,30),r.uniform(16,24)) for _ in range(16))])
        else:halkB([(lambda q:(*q,max(hz(*q),0 if q[1]<-100 else -5)+.25,r.uniform(-.4,.4)))(yolda()) for _ in range(70)])
        if gece:   # yanan çatılar
            e=M['alev'].node_tree.nodes['Principled BSDF'];e.inputs['Emission Color'].default_value=(1,.45,.08,1);e.inputs['Emission Strength'].default_value=2.2;q=random.Random(77);YN=[elips(q.random()*6.28,q.choice((.86,.55,.84))) for _ in range(20)]+[(-6,38),(13,46)]+q.sample(EV,34);t=T();t2=T()
            for i,(x,y) in enumerate(YN):
                ic_=ee(x,y)<1;z=hz(x,y)+(7.2 if ic_ else 3.2);sc=1.5 if ic_ else 1.
                for k in range(7):
                    X,Y=x+q.uniform(-2.4,2.4)*sc,y+q.uniform(-2.,2.)*sc;h=q.uniform(2.,5.4)*sc;w_=h*.19;(t if k%2 else t2).torna([(w_*.5,z-.5),(w_,z+h*.18),(w_*.75,z+h*.45),(w_*.3,z+h*.75),(.02,z+h)],X,Y,8,lambda a,u:1+.16*sin(3*a+u*2))
                if i%2==0 or ic_:isik((x,y-1,z+2.5*sc),9000*sc,1.2,(1,.42,.12))
            t.ob('alev',190,False);t2.ob('kor',191,False)
        for i,(x,y,a) in enumerate(((-150,300,.3),(-60,330,-.2),(70,290,.5),(170,340,.1),(20,420,-.4),(-220,400,.2),(260,300,-.3))):   # koydaki gemiler
            t=L()
            for j in range(9):u=j/8;q=3.*sin(pi*min(1,.12+u*.88))**.6;z0=-1.+(abs(u-.5)*2)**3*3;t.v+=[(-11+22*u,-q,1.4+z0+1),(-11+22*u,0,-1),(-11+22*u,q,1.4+z0+1)]
            for j in range(8):b=j*3;t.f+=[(b,b+3,b+4,b+1),(b+1,b+4,b+5,b+2),(b,b+2,b+5,b+3)]
            t.kutu(-.2,.2,-.2,.2,1,13);t.tasi(x,y,-13.9,a).ob('ahsap',180);L().kutu(-.4,-.25,-5.5,5.5,5,12).tasi(x,y,-13.9,a+.5).ob('keten',181)
    else:
        for i in range(46):x,y=yolda();bb.turist(x,y,hz(x,y)+.22,i,r.random()*6)
        for i,(x,y) in enumerate(((-6,-37),(-9,-36.5),(2,-40),(12,16),(14,15.4),(40,18),(-24,30))):bb.turist(x,y,hz(x,y)+.05,i,r.random()*6)
    yu=lambda x,y:min(math.hypot(x-(a[0]+(b[0]-a[0])*k/8),y-(a[1]+(b[1]-a[1])*k/8)) for a,b in zip(P,P[1:]) for k in range(9))
    G=[];AG=[]
    for _ in range(5200):
        x,y=r.uniform(-210,210),r.uniform(-215,110)
        if yu(x,y)<4 or yeni and (math.sqrt((x/205)**2+((y-20)/148)**2)<1.06 or ee(x,y)<1.3) or not yeni and (abs(x+8)<17 and -46<y<-16):continue
        G.append((x,y,hz(x,y)))
    otlar(G,r,1.1)
    for _ in range(3000):
        x,y=r.uniform(-260,260),r.uniform(-205,190)
        if len(AG)>(95 if yeni else 100):break
        if yu(x,y)<9 or math.sqrt((x/205)**2+((y-20)/148)**2)<(1.1 if yeni else 0) or ee(x,y)<1.32 or (abs(x)<34 and y<-20) or y<-125 and abs(x+20)<70:continue
        AG.append((x,y,hz(x,y)-.3,r.uniform(5,8.5)))
    if not yeni:AG+=[(-58,60,hz(-58,60),6),(-46,14,hz(-46,14),5),(62,20,hz(62,20)-2,6)]
    agac(AG)
SON=((-40,-186,92),(-3,30,-2),50)
Yw=lambda u:(lambda a:((-40-44*a,-186-46*a,92+24*a),(-3+6*a,30+12*a,-2),50))(1-u)
if ad in('VB','GB','UB','FB'):
    kam(*SON,20000);genisB('bugun' if ad in('VB','GB') else 'kale' if ad=='UB' else 'yangin');h_=lambda x,y:float(hzT(x,y,ad in('UB','FB')))
    n=dict(mer=(-6,38,10),yarik=(-6,62,3),sur=(56,-2,5),kale=(-6,38,h_(-6,38)+10),asagi=(-70,-60,4),asagi2=(90,-55,4),hendek=(60,-112,-2),odeon=(-8,-26,3),cati=(22,47,h_(22,47)+8),kapi=(-9,-18,6),deniz=(60,320,-13),b1=(-40,30,16),b2=(30,24,16),b3=(-6,38,24),b4=(55,40,14),b5=(-60,-50,5),b6=(60,-60,5),b7=(0,70,18),b8=(110,-20,5),b9=(-110,-10,5))
    g=GB_ if ad!='FB' else dict(gunes=(.7,.3,.35),guc=1.2,gg=.45,gok=(.45,.45,.75));bitir(n,**g,YOL=Yw if len(sys.argv)>4 else None)
elif ad=='SB':   # 1873: yarığın içi
    r=random.Random(5);kam((-1.0,-25,6.2),(.3,6,5.0),24);W_=8.2;H=14.
    for s in(-1,1):
        v=[];ny,nz=120,40
        for j in range(nz+1):
            for i in range(ny+1):y=-32+i*.85;z=H*j/nz;q=noise.noise(Vector((y*.22,z*.5,s*4)))*.7+noise.noise(Vector((y*.9,z*1.6,s*7)))*.25+(.35 if int(z/2.3)%2 else 0);v.append((s*(W_+z*.16+q),y,z+.4*noise.noise(Vector((y*.2,s,1)))*(j==nz)))
        ob('dv',v,[(j*(ny+1)+i,j*(ny+1)+i+1,(j+1)*(ny+1)+i+1,(j+1)*(ny+1)+i)[::s] for j in range(nz) for i in range(ny)],'tabaka',20+(s>0),False)
        ust=[(s*(W_+H*.16-.2),-32,H),(s*60,-32,H+1.5),(s*60,72,H+1.5),(s*(W_+H*.16-.2),72,H)];ob('ust',ust,[(0,1,2,3)[::s]],'ovaY',6);t=T();k=T()
        for y,z,L0,kat in((-14,1.2,7,3),(-2,6.3,6,4),(9,.8,9,4),(14,8.4,7,3),(24,4.2,10,3),(-9,9.8,6,3),(36,8.6,9,3),(4,11.6,8,2),(-20,5.4,5,3)):   # duvarda kalan eski surlar
            for c in range(kat):
                u=0
                while u<L0:w=r.uniform(.7,1.3);x=s*(W_+(z+c*.62)*.16-.35);a,b=sorted((x,x+s*1.6));tirtik(t,a,b,y+u,y+u+w-.05,z+c*.62,z+c*.62+.58,r,.07);u+=w
        for _ in range(16):y,z=r.uniform(-20,40),r.uniform(1,12);x=s*(W_+z*.16-.15);pit(k,x,y,z,.45)
        t.ob('kirec2',24+(s>0));k.ob('kup',26,False);otlar([(s*(W_+H*.16+r.uniform(.2,9)),r.uniform(-26,60),H+.1) for _ in range(260)],r,.6)
    n=70;ob('z',[(-10+20*i/n,-34+j*1.6,.22*noise.noise(Vector((i*.3,j*.35,2)))) for j in range(n) for i in range(n+1)],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n-1) for i in range(n)],'yarik',7,False)
    v=[(-12,70,0),(12,70,0),(12,74,13.6),(-12,74,13.6)];ob('son',v,[(0,1,2,3)],'tabaka',22);daglar(-40)
    t=T()
    for x,y,h in((-5.6,-8,1.5),(5.4,4,1.8),(-5.2,16,2.),(5.8,-14,1.2)):
        for _ in range(110):a,b=r.gauss(x,.95),r.gauss(y,1.6);s_=r.uniform(.12,.5);q=max(0,h-math.hypot(a-x,(b-y)*.6)*.9);tirtik(t,a,a+s_*1.3,b,b+s_,q-.5,q+s_*.5,r,.07)
    t.ob('kir',30)
    def isci(x,y,g,i,k,z=.05):
        insan(x,y,z,g,('keten','yelek','kerpic','yelek')[i%4],90+i%6,KOL[k],1.68,.55 if k==3 else 0,.12,.80);t=L();e=.55 if k==3 else 0;t.torna([(.098,1.60),(.085,1.76),(.01,1.765)],0,.01,14);o=[]
        for X,Y,Z in t.v:dz=Z-.84;c,s=cos(e),sin(e);o.append((X,Y*c-dz*s,.84+dz*c))
        t.v=o if e else t.v;t.tasi(x,y,z,g).ob('fes',90+i%6)
        if k==3:t=L();kapsul(t,(0,-.75,.62),(.05,-1.35,.10),.028,.028,7);kapsul(t,(-.32,-1.32,.18),(.40,-1.38,.02),.045,.02,7);t.tasi(x,y,z,g).ob('ahsap',90+i%6)
    for i,(x,y,g,k) in enumerate(((-4.6,-10.4,-.9,3),(-4.2,-6.2,-1.6,3),(4.2,1.6,1.4,3),(4.5,5.4,1.9,3),(-3.9,13.6,-1.4,3),(-3.8,18,-1.7,3),(4.6,-15.4,1.7,3),(.8,9,.2,2),(-.8,22,pi,0),(1.6,28,.3,1),(-2,34,0,2),(3,40,pi,0))):isci(x,y,g,i,k)
    def elar(x,y,g,p):   # el arabası
        t=L();t.kutu(-.42,.42,-.55,.55,.42,.52);[t.kutu(*q,.5,.86) for q in((-.46,-.40,-.55,.55),(.40,.46,-.55,.55),(-.42,.42,-.60,-.54))];[kapsul(t,(s*.36,-.5,.45),(s*.36,1.35,.72),.035,.03,6) for s in(-1,1)];n_=len(t.v);t.torna([(.02,-.05),(.32,-.05),(.32,.05),(.02,.05)],0,0,16);t.v[n_:]=[(c,-.85+a,.33+b) for a,b,c in t.v[n_:]];[t.kutu(*sorted((s*.30,s*.36)),.45,.52,0,.45) for s in(-1,1)];t.tasi(x,y,.05,g).ob('ahsap',p);t=L();t.torna([(.40,.5),(.42,.8),(.2,1.0),(.01,1.05)],0,0,10);t.tasi(x,y,.05,g).ob('kir',p)
    elar(1.0,-9.6,.1,32);isci(.85,-8.0,.1,13,2);elar(-1.6,1.6,pi+.1,33);isci(-1.45,.0,pi+.1,14,2);elar(1.,16,0,34);isci(1.,17.6,0,15,2)
    [isci(x,y,g,i+3,k) for i,(x,y,g,k) in enumerate(((-3.4,-16.4,-1.1,3),(3.6,-18.6,1.2,3),(-1.9,-13.4,2.4,1)))];insan(2.7,-12.2,.05,2.2,'yelek',95,((.8,.05),(.1,-.5)),1.72,0,.06,.85);t=L();t.torna([(.20,1.655),(.20,1.675),(.115,1.68),(.105,1.80),(.02,1.82)],0,0,16);t.tasi(2.7,-12.2,.05,2.2).ob('keten',95)   # şapkalı kazı yöneticisi
    for s,y in((-1,-3.),(1,20)):   # merdivenler
        t=T();[kapsul(t,(s*5.6,y+q,.1),(s*10.0,y+q,14.6),.07,.06,7) for q in(-.35,.35)];[kapsul(t,(s*(5.6+4.4*i/20),y-.35,.1+14.5*i/20),(s*(5.6+4.4*i/20),y+.35,.1+14.5*i/20),.04,.04,6) for i in range(1,20)];t.ob('ahsap',35)
    bitir(dict(mer=(0,0,5),dip=(0,-6,.2),sol=(-8.8,2,6),sag=(9.2,12,6),kuyu=(-10.2,-16,.3),kuyut=(-10.2,-16,14)),gunes=(-.42,-.50,.76),guc=4.6,gg=1.1)
elif ad=='HB':   # hazine: altın kaplar, takılar
    r=random.Random(3);kam((-.55,-3.5,3.15),(.0,.18,.12),43);n=90
    hh=lambda x,y:.22*noise.noise(Vector((x*.7,y*.7,2)))+.06*noise.noise(Vector((x*2.6,y*2.6,5)))+.34*max(0,math.hypot(x,y*.9)-1.45)**1.15
    ob('z',[(-6+12*i/n,-6+13*j/n,hh(-6+12*i/n,-6+13*j/n)) for j in range(n+1) for i in range(n+1)],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],'yarik',7,False);t=T()
    for _ in range(420):
        a=r.random()*6.28;R=r.uniform(1.5,4.6);x,y=R*cos(a),R*sin(a);s=r.uniform(.03,.20);tirtik(t,x,x+s*1.4,y,y+s,hh(x,y)-.05,hh(x,y)+s*.6,r,.03)
    t.ob('kir',30);t=T()
    for i in range(9):x=-2.3+i*.58;tirtik(t,x,x+.55,1.55+.1*sin(i),2.1,-.2,.75+.12*sin(i*2.),r,.05)
    for i in range(8):x=-2.1+i*.6;tirtik(t,x,x+.57,1.65,2.2,.78,1.45,r,.05);tirtik(t,x-.3,x+.26,1.8,2.4,1.47,2.2,r,.05);tirtik(t,x-.1,x+.46,1.95,2.5,2.22,3.0+.2*sin(i*3.),r,.05)
    t.ob('kirec2',31)
    def kap(pr,x,y,m,p,s=1.,eg=0,g=0):
        t=L();t.torna([(a*s,b*s) for a,b in pr],0,0,34,None,False);t.v=[(X,Y*cos(eg)-Z*sin(eg),Y*sin(eg)+Z*cos(eg)) for X,Y,Z in t.v];t.tasi(x,y,hh(x,y)+.01+abs(sin(eg))*.18*s,g).ob(m,p,False)
    KA=[(.001,0),(.16,.0),(.10,.05),(.09,.12),(.22,.24),(.30,.42),(.33,.62),(.31,.62),(.27,.42),(.001,.22)];SI=[(.001,0),(.17,.02),(.30,.18),(.33,.36),(.24,.56),(.13,.66),(.12,.80),(.18,.88),(.16,.88),(.10,.80),(.02,.6)];KZ=[(.001,0),(.42,.04),(.62,.20),(.68,.42),(.62,.56),(.70,.62),(.66,.62),(.56,.5),(.001,.08)];FI=[(.001,0),(.12,.01),(.26,.10),(.40,.24),(.46,.34),(.43,.34),(.34,.2),(.2,.09),(.001,.06)]
    kap(KZ,-.95,.72,'bakir',40,1.);kap(SI,.10,.86,'gumus',41,1.05);kap(SI,.72,.98,'altins',42,.95);kap(KA,1.22,.42,'altins',43,.9);kap(KA,-.18,.22,'altins',44,.85);kap(SI,-1.35,.02,'gumus',45,.7,1.35,.6);kap(FI,.98,-.42,'altins',46,1.);kap(KA,.36,-.05,'gumus',47,.62,1.2,-.7);kap(FI,-.55,-.92,'bakir',48,.9)
    t=T()   # iki kulplu altın sosluk
    ob_=L();ob_.torna([(.02,0),(.12,.0),(.10,.05),(.26,.16),(.30,.30),(.28,.36),(.26,.36),(.2,.2),(.02,.12)],0,0,34,lambda a,q:1+.55*abs(cos(a))**3,False);ob_.tasi(-.62,-.22,hh(-.62,-.22)+.02,.4).ob('altins',49,False);t=L();[tel(t,[(-.05+.0,s*.24,.12),(0,s*.42,.18),(0,s*.44,.30),(0,s*.27,.34)],.022,.022,8) for s in(-1,1)];t.tasi(-.62,-.22,hh(-.62,-.22)+.02,.4).ob('altins',49,False)
    t=T();tp=T()   # zincirli taç, düz serili
    cx,cy=.12,-.98;P_=[(cx-.62+1.24*i/30,cy+.34+.05*sin(pi*i/30)) for i in range(31)];zt=lambda x,y:hh(x,y)+.03;[kapsul(t,(*p,zt(*p)),(*q,zt(*q)),.022,.022,7) for p,q in zip(P_,P_[1:])]
    for i in range(0,31):
        x,y=P_[i];uz=.62 if i<6 or i>24 else .26
        for k in range(int(uz/.045)):yy=y-.045*(k+1);tp.torna([(.004,zt(x,yy)-.008),(.017,zt(x,yy)+.004),(.004,zt(x,yy)+.018)],x+.006*sin(k*2.),yy,6)
        tp.torna([(.004,zt(x,y-uz-.03)-.004),(.032,zt(x,y-uz-.03)+.004),(.004,zt(x,y-uz-.03)+.014)],x,y-uz-.05,7)
    t.ob('altins',50,False);tp.ob('altins',50,False);t=T()
    for i in range(230):   # boncuklar, küçük halkalar
        a=r.gauss(0,.8);b=r.gauss(-.25,.55);z=hh(a,b);q=r.uniform(.016,.034);t.torna([(q*.3,z),(q,z+q*.6),(q,z+q*1.2),(q*.3,z+q*1.8)],a,b,8)
    t.ob('altins',51,False);t=T()
    for i,(x,y) in enumerate(((.75,-.95),(1.3,-.12),(-1.05,-.55),(-.2,-.45),(-1.5,.55),(1.05,-1.0),(.45,.42))):   # bilezikler
        R=.13+.03*(i%3);z=hh(x,y)+.03;Q=[(x+R*cos(2*pi*k/20),y+R*sin(2*pi*k/20),z) for k in range(21)];[kapsul(t,p,q,.020,.020,7) for p,q in zip(Q,Q[1:])]
    t.ob('altins',52,False);t=T();[t.kutu(x-.05,x+.05,y-.34,y+.34,hh(x,y)+.02,hh(x,y)+.06) for x,y in((1.55,-.55),(1.70,-.50))];t.ob('bronz',53)
    isik((-.9,-1.3,1.9),26,.3,(1,.86,.6));bitir(dict(mer=(0,0,.2),kupa=(-.62,-.22,.35),tac=(.12,-1.0,.05),kazan=(-.95,.72,.6),surahi=(.72,.98,.85)),gunes=(-.60,-.30,.74),guc=4.2,gg=.8)
elif ad in('KB','KC'):   # tepenin kesiti: dokuz katman (yükseklik abartılı, temsilî)
    r=random.Random(9);kam((-4,-120,30),(0,0,21.),72);ZS=[0,4.8,9.6,12.2,14.6,17.0,22.6,27.0,30.2,33.4];MT=['k1t','k2t','k3t','k4t','k5t','k6t','k7t','k8t','k9t']
    fr=lambda x:max(.0,1-.30*(abs(x)/22)**2.4);pz=lambda i,x:ZS[i]*fr(x)+(.45*noise.noise(Vector((x*.16,i*3.,1))) if 0<i<9 else 0)*min(1,fr(x)*2)
    n=120;XS=[-32+64*i/n for i in range(n+1)]
    for i in range(9):
        v=[];f=[]
        for x in XS:v+=[(x,0,pz(i,x)-.0),(x,0,max(pz(i,x),pz(i+1,x)))]
        f=[(2*j,2*j+2,2*j+3,2*j+1) for j in range(n) if v[2*j+1][2]-v[2*j][2]>.02 or v[2*j+3][2]-v[2*j+2][2]>.02];ob('kat',v,f,MT[i],31+i)
    ys=[34*j/30 for j in range(31)];kup_=lambda y:math.sqrt(max(0,1-(y/34)**2));ob('arka',[(x,y,(pz(9,x)-.02)*kup_(y)) for y in ys for x in XS],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(30) for i in range(n)],'ovaY',45,False)
    ob('zem',[(-400,-150,-.05),(400,-150,-.05),(400,500,-.05),(-400,500,-.05)],[(0,1,2,3)],'ovaB',6);ob('on',[(-32,-.02,0),(32,-.02,0),(32,-.02,-14),(-32,-.02,-14)],[(0,1,2,3)],'yarik',7) if 0 else None;daglar(-20)
    def tas(t,x0,x1,z0,z1,h=.75,e=.05,b=(.8,1.6),eg=0):
        z=z0
        while z<z1-.1:
            hh=min(z1-z,h*r.uniform(.85,1.1));x=x0+eg*(z-z0)
            while x<x1-.05-0:w=min(x1-x,r.uniform(*b));tirtik(t,x+.02,x+w-.02,-.42,.4,z+.015,z+hh-.015,r,e);x+=w
            z+=hh
    def kat_z(i,x):return pz(i,x)
    # I: ilk köy, küçük taş evler, ocak
    t=T();[tas(t,x,x+.8,kat_z(0,x)+.15,2.9*fr(x)+.2,.5) for x in(-15,-10.4,-7.,-2.4,1.,5.6,9.6,14.2)];t.ob('kirec2',31);t=T();[pit(t,x,-.1,.25,.75) for x in(-12.8,-9.4,3.1,4.2,11.8)];t.ob('kup2',31,False);t=T();[t.kutu(x,x+w,-.3,.3,3.0*fr(x),3.25*fr(x)) for x,w in((-15.2,5.8),(-7.2,5.8),(.8,5.8),(9.4,5.8))];t.ob('ahsap',31)
    # II: yanmış kale, büyük duvarlar, hazine
    t=T();[tas(t,x,x+w,kat_z(1,x)+.25,kat_z(1,x)+h,.7) for x,w,h in((-17,2.6,3.4),(-8.6,1.3,3.),(-.8,1.3,3.),(7.2,1.3,3.),(13.6,2.8,3.4))];t.ob('kirec',32);t=T();[t.kutu(x,x+w,-.3,.3,z+.0,z+.22) for x,w,z in((-13.8,4.2,6.6),(1.6,4.8,6.2),(9,3.9,6.4))];t.ob('koyu',32);t=T();g=T()
    for i in range(16):x=-5.6+r.uniform(-1.6,2.4);g.torna([(.06,5.2),(.22,5.3),(.26,5.55),(.16,5.75),(.2,5.9)],x,-.25-.1*(i%3),12)
    g.ob('altins',49,False)
    # III–V: ince yerleşmeler
    for k,(ii,q) in enumerate(((2,-3),(3,2),(4,-1))):
        t=T();[tas(t,x+q,x+q+.7,kat_z(ii,x+q)+.12,kat_z(ii,x+q)+1.75,.42,.03,(.5,.9)) for x in range(-15,16,5)];t.ob('kirec2',33+k);t=T();[pit(t,x+q+2.,-.1,kat_z(ii,x+q+2)+.15,.55) for x in range(-15,14,7)];t.ob('kup',33+k,False)
    # VI: görkemli eğimli surlar, büyük evler
    for s in(-1,1):
        t=T();z=kat_z(5,18)+.1
        for c in range(6):
            w=3.6-.32*c;x0=s*17.8
            u=0
            while u<w-.1:q=min(w-u,r.uniform(1.,1.6));a,b=sorted((x0-s*(u+0),x0-s*(u+q-.03)));tirtik(t,a-s*.32*c,b-s*.32*c,-.5,.4,z+.02,z+.76,r,.04);u+=q
            z+=.78
        t.ob('kirec',36);t=T();b=sorted((s*15.9,s*14.3));t.kutu(*b,-.4,.4,z,z+1.2);t.ob('kerpic',36)
    t=T();[tas(t,x,x+1.0,kat_z(5,x)+.2,kat_z(5,x)+3.9,.7) for x in(-11,-4.4,-1.4,5.4,8.6)];t.ob('kirec',36);t=T();[t.torna([(.42,kat_z(5,x)+.2),(.42,kat_z(5,x)+.5),(.28,kat_z(5,x)+.6),(.32,kat_z(5,x)+3.7)],x,-.1,14) for x in(-8.2,2.,11.2)];t.ob('ahsap',36)
    # VII: gömülü küpler, yangın izi
    t=T();[pit(t,x,-.15,kat_z(6,x)+.2,.95+.15*sin(x)) for x in(-14,-12.4,-10.8,-5.6,-4.,-2.4,3.2,4.8,6.4,11.4,13.)];t.ob('kup',37,False);t=T();[tas(t,x,x+.8,kat_z(6,x)+.15,kat_z(6,x)+3.,.55) for x in(-16.4,-8.4,.4,8.6,15)];t.ob('kirec2',37);t=T();[t.torna([(.10,z:=kat_z(6,x)+.2+.24*k),(.16,z+.12),(.10,z+.24)],x+.18*(k%2)+q*.32,-.2,8) for x in(-7.2,1.8,9.9) for q in range(4) for k in range(3 if q in(1,2) else 2)];t.ob('mermer',37)
    # VIII–IX: Yunan ve Roma
    t=T();[tas(t,x,x+2.6,kat_z(7,x)+.15,kat_z(7,x)+2.3,.75,.02,(1.2,1.7)) for x in(-13,-4,6,12)];t.ob('mermer',38);t=T();[t.torna([(.62,kat_z(8,x)+.1),(.62,kat_z(8,x)+.4),(.46,kat_z(8,x)+.5),(.44,kat_z(8,x)+2.4)],x,-.1,18) for x in(-9,-6.2,-3.4,3.4,6.2,9)];[tas(t,x,x+2,kat_z(8,x)+.1,kat_z(8,x)+1.7,.8,.02,(.9,1.2)) for x in(-14,11.6)];t.ob('mermer',39)
    t=T();zt=lambda x:pz(9,x)
    for x,y,h in((-6,3,5.6),(-3.6,3,5.6),(-1.2,3,3.2),(3.8,4,2.2)):t.torna([(.75,zt(x)-.5),(.75,zt(x)+.3),(.52,zt(x)+.4),(.44,zt(x)+h)],x,y,18)
    t.kutu(-6.9,-2.7,2.3,3.7,zt(-5)+5.5,zt(-5)+6.5);t.ob('mermer',46)
    for i,(x,y,g) in enumerate(((7.,2.,pi-.4),(8.1,2.3,2.6),(-10,2.4,.6))):bb.turist(x,y,zt(x)-.1,i,g)
    otlar([(x,y,(zt(x)-.05)*kup_(y)) for x,y in((r.uniform(-22,22),r.uniform(.3,16)) for _ in range(500))],r,.7)
    if ad=='KC':
        ys=[-34+34*j/40 for j in range(41)]+[.6];ob('onn',[(x,y,(pz(9,x)+.25)*kup_(min(0,y))) for y in ys for x in XS],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(41) for i in range(n)],'ovaY',30,False);G=[]
        for _ in range(1500):x,y=r.uniform(-26,26),-34*r.random()**.8;G.append((x,y,(pz(9,x)+.2)*kup_(y)))
        t=T()
        for x,y,z in G:
            for q in range(5):g=r.random()*6.28;h=r.uniform(.4,.9);j=len(t.v);t.v+=[(x-.05,y,z-.03),(x+.05,y,z-.03),(x+.3*h*cos(g),y+.3*h*sin(g),z+h)];t.f.append((j,j+1,j+2))
        t.ob('ot',30);agac([(x,y,(pz(9,x)+.1)*kup_(y),h) for x,y,h in((-14,-20,4.6),(12,-24,5),(17,-14,4.4),(-19,-12,4.),(5,-30,4.2))],'selvi',30);t=T()
        for _ in range(60):x,y=r.uniform(-22,22),r.uniform(-31,-3);s=r.uniform(.3,1.);z=(pz(9,x)+.2)*kup_(y);tirtik(t,x,x+s*1.4,y,y+s,z-.3,z+s*.6,r,.08)
        t.ob('kirec2',30)
    n_={f'k{i+1}':(14 if i%2 else -14,-.3,(pz(i,14)+pz(i+1,14))/2) for i in range(9)};n_.update(mer=(0,0,17),alt=(0,0,2.5),ust=(0,0,32),altin=(-5.,-.3,5.6),dip=(0,0,0));
    for o in OB:o.scale[2]*=1.35
    n_={k:(a,b,c*1.35) for k,(a,b,c) in n_.items()};bitir(n_,gunes=(-.45,-.72,.52),guc=4.,gg=.9)
elif ad=='DB':   # altıncı Troya'nın suru
    r=random.Random(6);kam((13.5,-34,4.4),(-2.6,0,7.6),29);h0=lambda x,y:.2*noise.noise(Vector((x*.08,y*.08,1)))-.03;n=110;v=[(x,y,h0(x,y)) for y in(-60+i*190/(n-1) for i in range(n)) for x in(-120+j*240/(n-1) for j in range(n))];ob('z',v,[(j*n+i,j*n+i+1,j*n+n+i+1,j*n+n+i) for j in range(n-1) for i in range(n-1)],'ovaY',6,False);daglar(-25)
    HT=8.
    def egik(x0,x1,y0,H,p,m='kirec',eg=.27,yan=None):   # dizi dizi, içe eğimli kireçtaşı
        g=T();z=-.2
        while z<H-.1:
            h=min(H-z,r.uniform(.68,.95));x=x0
            while x<x1-.05:
                w=min(x1-x,r.uniform(1.1,2.3));w=x1-x if x1-x-w<.5 else w;tirtik(g,x+.012,x+w-.012,y0+z*eg-r.uniform(0,.05),y0+z*eg+1.6,z+.012,z+h-.012,r,.025);x+=w
            for s,X in((-1,x0),(1,x1)):   # görünen yan yüz
                if yan and s in yan:
                    y=y0+z*eg
                    while y<yan[s]:w=min(yan[s]-y,r.uniform(1.,1.9));q=sorted((X,X-s*.9));tirtik(g,q[0]-(.03 if s<0 else 0),q[1]+(.03 if s>0 else 0),y+.012,y+w-.012,z+.012,z+h-.012,r,.025);y+=w
            z+=h
        g.ob(m,p);T().profil([(y0+.8,-1),(y0+H*eg+.7,H-.03),(y0+7,H-.03),(y0+7,-1)],x0+.4,x1-.4).ob('kirec2',p)
    def kerp(x0,x1,y0,H,h,p,m='kerpic'):   # kerpiç üst duvar, ahşap hatıl
        g=T();a=T();g.kutu(x0,x1,y0,y0+2.4,H-.02,H+h);z=H+.12
        while z<H+h-.2:
            x=x0-r.random()*.5
            while x<x1:q,w=max(x,x0),min(x+.62,x1);(g.kutu(q+.012,w-.012,y0-.045,y0+.05,z,z+.21) if w-q>.1 else 0);x+=.64
            z+=.235
        [a.kutu(x0-.02,x1+.02,y0-.09,y0+.1,zz,zz+.2) for zz in(H+.0,H+h*.52)];g.kutu(x0-.05,x1+.05,y0-.05,y0+.55,H+h,H+h+1.0);g.ob(m,p);a.ob('ahsap',p)
    X=[-60,-50,-40.8,-31.6,-22.4,-13.2]   # testere dişli bölümler
    for i,(a,b) in enumerate(zip(X,X[1:])):y0=-2.2-(i%2)*.35;egik(a,b,y0,HT,20+i%2,yan={1:y0+3} if i%2 else None);kerp(a,b,y0+HT*.27+.35,HT,3.4,22+i%2)
    # kule
    egik(-13.2,-2.6,-8.4,HT+1.2,24,yan={-1:2,1:2});y=-8.4+(HT+1.2)*.27+.3;kerp(-12.6,-3.2,y,HT+1.2,5.6,26);g=T();a=T();k=T()
    [g.kutu(*sorted((x,x+s*2.2)),y+.02,2.5,HT+1.15,HT+6.78) for x,s in((-12.63,1),(-3.17,-1))];[g.kutu(*sorted((x-.0,x+s*.5)),y+.57,2.5,HT+6.7,HT+7.77) for x,s in((-12.68,1),(-3.12,-1))];g.ob('kerpic',26);[k.kutu(x-.45,x+.45,y-.07,y+.1,HT+4.4,HT+5.9) for x in(-10.2,-5.6)];k.ob('koyu',27);[a.kutu(-12.3+i*1.0,-12.1+i*1.0,y-.5,y+.1,HT+6.35,HT+6.55) for i in range(10)];a.ob('ahsap',26)
    # kapı: kule ile sur arasındaki geçit
    k=T().kutu(-2.7,1.6,1.2,1.5,0,8);k.ob('koyu',28);a=T();a.kutu(-3.,2.,-.9,.3,4.6,5.2).kutu(-2.75,-2.3,-.8,.1,0,4.6).kutu(1.2,1.65,-.8,.1,0,4.6);a.ob('ahsap',29);g=T();tas_=[(-3.,2.,-.7,1.3,5.2,8.1)];g.kutu(*tas_[0]);g.ob('kirec2',28);kerp(-3.2,2.,-.3,HT,3.4,28)
    for i,(p,q) in enumerate(((1.6,10.6),(10.6,19.8),(19.8,29),(29,38.2),(38.2,60))):y0=-2.4-(i%2)*.35;egik(p,q,y0,HT,30+i%2,yan={-1:y0+3} if i%2==0 else None);kerp(p,q,y0+HT*.27+.35,HT,3.4,32+i%2)
    for i,(x,y,w,d) in enumerate(((-26,20,10,14),(-12,24,11,15),(8,20,11,15),(24,22,10,14),(40,24,12,14))):megaron(x,y,5.5,w,d,4.4,0,60+i,r,2)
    w=T();P=[(15,-60),(9,-34),(4.5,-20),(1.,-12),(-.6,-6),(-.6,1.2)]
    for (xa,ya),(xb,yb) in zip(P,P[1:]):
        N=max(2,int(math.hypot(xb-xa,yb-ya)/1.5));d=math.hypot(xb-xa,yb-ya);p,q=-(yb-ya)/d*1.7,(xb-xa)/d*1.7
        for i in range(N):
            j=len(w.v)
            for e in(i/N,(i+1)/N):x,y=xa+(xb-xa)*e,ya+(yb-ya)*e;w.v+=[(x-p,y-q,h0(x,y)+.07),(x+p,y+q,h0(x,y)+.07)]
            w.f.append((j,j+1,j+3,j+2))
    w.ob('toprakd',14);savasci(-3.6,-9.6,0,.25,96);savasci(1.6,-5.6,0,-.2,97);[savasci(x,y+.9,HT+6.8,0,98) for x in(-10.8,-5)];[savasci(x,.9,HT+3.4,0,98) for x in(7,16,25,-20,-29)]
    halkB([(5.4,-23.4,0,pi+.3),(6.8,-24.2,0,pi+.3),(.2,-9.8,0,pi),(3.4,-17,0,.3),(-6.,-14,0,1.5),(-4.6,-14.4,0,-1.6),(-13,-13,0,1.2),(9,-9,0,-1.8),(-.6,-3.2,0,pi)])
    G=[(r.uniform(-40,60),r.uniform(-30,-3.4)) for _ in range(1000)];otlar([(x,y,h0(x,y)) for x,y in G if not(-14<x<-2 and y>-9) and abs(x-4.6-(-y-20)*.32)>4.],r,.42);t=T()
    for _ in range(50):x,y=r.uniform(-26,34),r.uniform(-28,-5);s=r.uniform(.15,.5);(tirtik(t,x,x+s*1.4,y,y+s,-.1,s*.6,r,.05) if not(-14<x<1) else 0)
    t.ob('kirec2',35)
    bitir(dict(tas=(6,-1.5,4.2),kerpic=(6,.2,9.8),kule=(-8,-6,13),kapi=(-.6,-.9,3),mer=(-2,-4,6),olt=(3.2,-2.4,.0),olu=(3.2,-.2,8.),dis=(10.6,-1.4,3)),gunes=(-.62,-.58,.50),guc=4.2,gg=.85)
elif ad=='EB':   # iç kale: teraslar ve büyük evler
    r=random.Random(8);kam((-3.,-31,9.8),(1.2,10,7.2),23);T().kutu(-80,80,-60,6,-1,0).ob('sokakB',6);T().kutu(-80,80,6,60,-1,3.2).ob('sokakB',6);t=T();g=T()
    for a,b in((-60,-3.6),(3.6,60)):   # teras duvarı
        z=0
        while z<3.1:
            x=a
            while x<b-.1:w=min(b-x,r.uniform(1.,2.));tirtik(t,x+.015,x+w-.015,5.4+z*.12,6.6,z+.012,z+.78,r,.03);x+=w
            z+=.8
    t.ob('kirec',20);[g.kutu(-3.6,3.6,-1.4+i*.75,7,-.5,.32*(i+1)) for i in range(10)];g.ob('kirec2',21);t=T()   # basamaklı rampa
    y=-34
    while y<-1.6:
        h=r.uniform(.9,1.4);x=-4.2
        while x<4.2:w=min(4.2-x,r.uniform(1.,1.9));t.kutu(x+.03,x+w-.03,y+.03,y+h-.03,-.3,.05+.03*r.random());x+=w
        y+=h
    t.ob('kirec2',22)
    megaron(-10.6,-8,0,10.5,17,4.5,pi/2-1.57+.0,30,r,2,True);megaron(11.6,-6.5,0,11,17,4.4,0,32,r,2,True);megaron(-24,-6,0,10,16,4.2,0,33,r,2,True);megaron(26,-4,0,11,16,4.6,0,34,r,2,True)
    megaron(-13,20,3.2,12,18,4.6,0,36,r,2,True);megaron(1,30,3.2,13,20,5.4,0,37,r,2,True);megaron(15.6,20,3.2,12,17,4.5,0,38,r,2,True);megaron(-29,22,3.2,11,16,4.4,0,39,r,2,True);megaron(31,23,3.2,12,16,4.6,0,41,r,2,True);daglar(-30)
    k=T();[pit(k,x,y,z,s) for x,y,z,s in((-5.0,-17.6,0,1.),(-4.9,-19.,0,.85),(5.6,-15.6,0,1.),(5.5,-17.,0,.8),(-6.2,8.2,3.2,1.),(6.2,8.,3.2,.9),(7.4,8.1,3.2,1.))];k.ob('kup',50,False);t=T()   # tente ve tezgâh
    for x in(6.2,9.4):[t.kutu(x-.07,x+.07,y-.07,y+.07,0,2.6) for y in(-20.6,-18.2)]
    t.kutu(6.2,9.4,-20.2,-19.4,.8,.92);t.ob('ahsap',51);ob('ten',[(5.9,-21.,2.4),(9.7,-21.,2.4),(9.7,-17.9,2.9),(5.9,-17.9,2.9)],[(0,1,2,3)],'yun1',52);t=T();[t.torna([(.10,.92),(.16,1.0),(.02,1.1)],6.6+i*.38,-19.8,10) for i in range(7)];t.ob('kup2',53)
    halkB([(-1.4,-15,.05,.2),(-.2,-14.4,.05,-1.3),(1.6,-20.4,.05,pi),(2.6,-20.9,.05,pi),(-2.6,-9,.05,pi),(.8,1.2,1.3,pi),(-1.2,4,2.6,.1),(7.6,-18.3,0,.1,2),(7.,-22.,0,pi,1),(-3.6,-22.5,.05,2.6),(-11,-15.6,0,.2),(11.8,-14.2,0,-.2),(2.6,9.5,3.2,.4),(-4,10,3.2,-.5),(1.,16,3.2,.1),(-.6,-24,.05,.1,2)]);savasci(-4.4,5.0,3.2,.1,96) if 0 else savasci(-4.3,-2.4,0,.1,96);savasci(4.4,-2.4,0,-.1,97)
    bitir(dict(ev=(-10.6,-15,8.2),ev2=(11.6,-14,8.),saray=(1,21,14),rampa=(0,1,1.6),mer=(0,0,5),kup=(5.6,-15.6,1.6)),gunes=(-.40,-.66,.62),guc=4.3,gg=.95)
elif ad=='PB':   # yedinci Troya: gömülü küpler, sapan taşları
    r=random.Random(14);kam((-6.4,-16,9.),(.3,1.6,2.3),39);T().kutu(-60,60,-40,40,-1,0).ob('sokakB',6);daglar(-30);t=T();z=0
    while z<6.2:
        x=-40
        while x<40:w=r.uniform(1.2,2.2);tirtik(t,x+.015,x+w-.015,9.+z*.14,11,z+.012,z+.86,r,.03);x+=w
        z+=.88
    t.ob('kirec',20);t=T().kutu(-40,40,10.3,12.5,6.1,10);[t.kutu(-40,40,10.25,10.4,zz,zz+.03) for zz in np.arange(6.3,10,.3)];t.kutu(-40,40,10.2,10.7,9.98,11.);t.ob('kerpic',21);T().kutu(-40,40,10.16,10.4,7.9,8.1).ob('ahsap',21)
    # sura yaslanmış sıkışık odalar (üstü açık görünür)
    g=T();k=T()
    for x0,x1,y0 in((-14,-7.6,2.6),(-7.6,-1.2,3.),(-1.2,5.4,2.4),(5.4,12,3.),(12,19,2.5)):
        for a,b,c,d in((x0,x0+.5,y0,9.3),(x0,(x0+x1)/2-.7,y0,y0+.5),((x0+x1)/2+.7,x1,y0,y0+.5)):
            z=0
            while z<2.3:
                h=.46;u=a if b-a>d-c else c;son=b if b-a>d-c else d
                while u<son-.05:w=min(son-u,r.uniform(.5,1.));(tirtik(g,u+.01,u+w-.01,c,d,z+.01,z+h-.01,r,.03) if b-a>d-c else tirtik(g,a,b,u+.01,u+w-.01,z+.01,z+h-.01,r,.03));u+=w
                z+=h
    g.ob('kirec2',22);w=T();[w.kutu(x-.35,x+.05,y,y+.4,2.28,2.5) for x in np.arange(-13.6,19,.9) for y in(2.7,)];w.ob('ahsap',23)
    t=T();kp=T();tk=T()   # tabana gömülü küpler: yalnız ağızları üstte
    for i,(x,y) in enumerate(((-6.4,4.6),(-5.0,4.4),(-3.6,4.7),(-2.3,4.5),(-6.3,6.4),(-4.9,6.3),(-3.5,6.5),(-2.4,6.4),(0.,4.2),(1.4,4.4),(2.8,4.1),(4.2,4.3),(.2,6.),(1.6,6.2),(3.,6.),(4.3,6.1),(6.8,4.9),(8.3,4.8),(9.8,5.0),(-12,4.8),(-10.4,4.7),(-9.,5.))):
        pit(t,x,y,-1.12,1.08)
        if i%3==1:tk.torna([(.40,.69),(.42,.74),(.10,.80),(.10,.9),(.01,.92)],x,y,18)
        else:kp.torna([(.31,.62),(.01,.63)],x,y,16)
    t.ob('kup',30,False);tk.ob('kirec2',31);kp.ob('kuru',32);t=T()   # avluda yarı gömülü büyük küpler
    for x,y,s in((-4.4,-.6,1.25),(-2.9,-1.2,1.15),(-5.6,-1.6,1.2)):pit(t,x,y,-.8,s)
    t.ob('kup2',33,False);t=T();tk=T();[tk.torna([(.40*s,-.8+1.69*s),(.01,-.8+1.70*s)],x,y,16) for x,y,s in((-4.4,-.6,1.25),(-2.9,-1.2,1.15),(-5.6,-1.6,1.2))];tk.ob('kuru',33)
    def yigin(x,y,n,s=.17):   # sapan taşı yığını
        for k in range(n):
            m=n-k
            for i in range(m):
                for j in range(m):t.torna([(s*.4,z:=k*s*1.45),(s*.95,z+s*.45),(s,z+s*.9),(s*.7,z+s*1.45),(.01,z+s*1.7)],x+(i-m/2)*s*2+r.uniform(-.02,.02),y+(j-m/2)*s*1.9,9)
    yigin(2.4,-1.4,6);yigin(4.9,-.4,5);yigin(.4,-3.4,5);t.ob('mermer',34,False);t=T();[kapsul(t,(6.6+i*.28,2.0,0),(6.9+i*.28,2.75,2.5),.03,.03,6) for i in range(6)];t.ob('ahsap',35);t=T();[t.torna([(.004,2.42),(.05,2.56),(.004,2.84)],6.9+i*.28,2.75,7) for i in range(6)];t.ob('bronz',35)
    halkB([(-3.6,-2.6,0,-.2+pi,4),(-1.6,-1.0,0,1.3,2),(3.4,-3.0,0,2.7,3),(1.6,-4.4,0,2.4,3),(5.9,-1.8,0,2.,2),(-7.4,-.6,0,-1.9,2),(-4.2,3.7,0,pi,1),(2.1,3.2,0,pi,2),(-9,-4,0,1.4),(-8,-4.4,0,-1.7),(8.4,-3.4,0,1.2)]);savasci(7.6,.8,0,.2,96);savasci(-.2,.6,0,-.1,97);[savasci(x,11.4,10,pi*0,98) for x in(-9,-3,4,10)]
    bitir(dict(kup=(-4.4,-.6,1.3),gomulu=(1.4,4.4,.7),sapan=(2.4,-1.4,1.5),sur=(0,10,8),mer=(0,0,1)),gunes=(-.55,-.60,.58),guc=4.2,gg=.85)
