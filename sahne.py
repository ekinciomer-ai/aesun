# Deney 01: çikolatayla ışık hızı. Tek sürekli mutfak; kur(t) bütün sahneyi t anına getirir.
from kit import *
Z=json.load(open(YOL+'/zaman.json'));SON=Z['son'];b_=lambda k:Z[k][0];s_=lambda k:Z[k][1]
FPS=30
# ---------- malzemeler
nane=mat('nane','#7fc7b4',.32);krem=mat('krem','#f3ead6',.4);koyu=mat('koyu','#23282d',.35);celik=mat('celik','#b9bec4',.28,1);icboya=mat('icboya','#d9dedf',.35)
masa_m=mat('masa','#efebe3',.35,doku='terrazo',renk2='#a99a8a',olcek=1);ahsap=mat('ahsap','#c58a4e',.5,doku='ahsap',renk2='#8a5a2e',kabart=.15);koyuah=mat('koyuah','#7a4a28',.5,doku='ahsap',renk2='#4b2b16',kabart=.15)
duvar=mat('duvar','#efdcb8',.85,doku='benek',renk2='#e5cfa6',olcek=3,kabart=.35);karo=mat('karo','#f4f0e4',.2,doku='karo',olcek=.13,renk2='#b9ae9a',kabart=.5);yer=mat('yer','#c4714a',.6,doku='karo_yer',olcek=.36,renk2='#6f4634',kabart=.5)
siyah=mat('siyah','#15171a',.4);beyaz=mat('beyaz','#f7f6f2',.4);porselen=mat('porselen','#fbfaf6',.15);cam=mat('cam','#cfe6ea',.05,saydam=.10);kapicam=mat('kapicam','#5c6b6c',.05,saydam=.16);tabla=mat('tabla','#a9d8e0',.06,saydam=.30)
xray=mat('xray','#35b8e8',.1,saydam=.10,isik=.35);xkenar=mat('xkenar','#8fe6ff',.3,isik=1.6)
kirmizi=mat('kirmizi','#d9140c',.4,isik=.55);yesil=mat('yesil','#06a035',.4,isik=.5);turuncu=mat('turuncu','#ff5a00',.4,isik=.8);mavi=mat('mavi','#0a4dff',.4,isik=.8);sari=mat('sari','#ffa800',.4,isik=.7);camgob=mat('camgob','#00b4dd',.4,isik=.7);pembe=mat('pembe','#ff1470',.4,isik=.7)
isikli=mat('isikli','#ffe0a0',.5,isik=7);ekran=mat('ekran','#5dffb0',.5,isik=2.2);altin=mat('altin','#e8b23a',.25,1);bakir=mat('bakir','#c8703a',.3,1);yaprak=mat('yaprak','#3d8a35',.6,doku='benek',renk2='#1f5a20',olcek=3);saksi=mat('saksi','#c8562f',.7)
tebesir=mat('tebesir','#f6f4ea',.9,isik=.45);tebesir_s=mat('tebesir_s','#ffd84d',.9,isik=.5);tebesir_y=mat('tebesir_y','#7dea8a',.9,isik=.5);tahta=mat('tahta','#24453a',.8,doku='benek',renk2='#1c382f',olcek=2)
murekkep=mat('murekkep','#23262b',.7);kahve=mat('kahve','#4a2413',.1);kahve2=mat('kahve2','#5a2e19',.4);sarihot=mat('sicak','#ff3a10',.4,saydam=.25,isik=2.2);cetvel_m=mat('cetvel','#f6c52f',.35);folyo=mat('folyo','#d9dde2',.25,1)
# ---------- oda
kutu('masa',(1.36,.92,.035),(0,.02,-.0175),masa_m,.012);kutu('masa_kenar',(1.34,.90,.05),(0,.02,-.06),ahsap,.006)
for x in(-.6,.6):
    for y in(-.36,.40):silin('ayak',.028,.68,(x,y,-.42),ahsap,.02)
kutu('zemin',(6,7,.05),(0,0,-.785),yer,0)
WX0,WX1,WZ0,WZ1=-.12,1.22,.34,1.42;NY=1.75
for ad,s,p in[('n1',(1.9+WX0+.4,.1,2.9),((-2.3+WX0)/2,NY+.05,.69)),('n2',(1.1,.1,2.9),(WX1+.55,NY+.05,.69)),('n3',(WX1-WX0,.1,WZ0+.76),((WX0+WX1)/2,NY+.05,(WZ0-.76)/2)),('n4',(WX1-WX0,.1,.72),((WX0+WX1)/2,NY+.05,WZ1+.36))]:kutu(ad,s,p,karo,0)
for s,p in[((WX1-WX0+.1,.12,.05),((WX0+WX1)/2,NY,WZ0)),((WX1-WX0+.1,.06,.05),((WX0+WX1)/2,NY,WZ1)),((.05,.06,WZ1-WZ0),(WX0,NY,(WZ0+WZ1)/2)),((.05,.06,WZ1-WZ0),(WX1,NY,(WZ0+WZ1)/2)),((.03,.04,WZ1-WZ0),((WX0+WX1)/2,NY+.02,(WZ0+WZ1)/2))]:kutu('pencere',s,p,beyaz,.006)
kutu('tezgah',(3.9,.62,.04),(0,NY-.30,.13),ahsap,.008);kutu('dolap',(3.9,.56,.84),(0,NY-.27,-.32),nane,.004)
for i in range(6):
    x=-1.6+i*.64;kutu('kapak',(.58,.02,.70),(x,NY-.555,-.30),nane,.008);silin('kulp',.008,.16,(x+.2,NY-.585,-.05),altin,don=(0,pi/2,0))
BW=-1.75
kutu('bati',(.1,7,2.9),(BW-.05,0,.69),duvar,0);d=kutu('dogu',(.1,7,2.9),(2.05,0,.69),duvar,0);d.visible_shadow=False;d.visible_diffuse=False
g=kutu('guney',(6,.1,2.9),(0,-2.55,.69),duvar,0);g.visible_shadow=False;g.visible_diffuse=False
for ob in (d,g):ob.visible_camera=True
kutu('supurgelik',(.03,7,.12),(BW+.012,0,-.70),beyaz,.005);kutu('supurgelik2',(6,.03,.12),(0,-2.49,-.70),beyaz,.005)
# güney: raf ve tablo (arkadan çekimde görünür)
kutu('konsol',(1.5,.4,.75),(.1,-2.3,-.38),ahsap,.01)
for i in range(3):kutu('cek',(.46,.02,.6),(-.38+i*.48,-2.09,-.38),krem,.008);kure('tok',.018,(-.38+i*.48,-2.07,-.25),altin)
kutu('cerceve',(.7,.03,.5),(1.75,-2.48,.55),koyuah,.006);kutu('resim',(.62,.01,.42),(1.75,-2.46,.55),mavi if 0 else mat('resim','#e9a23b',.7,doku='benek',renk2='#2f7f8c',olcek=.4),0)
for x,c in((-.45,'#d9503c'),(-.3,'#3c79b8'),(.65,'#7fb069')):torna('vazo',[(0,0),(.05,0),(.075,.07),(.045,.16),(.03,.2),(.04,.23)],(x,-2.3,0),mat('v'+c,c,.25))
# kuzey tezgah eşyaları
kutu('raf',(1.2,.2,.025),(-.98,NY-.1,.95),ahsap,.005)
rn=np.random.default_rng(3)
for i in range(7):
    x=-1.48+i*.165;c=['#c9502f','#e8b23a','#6a8f3c','#f0e2c4','#8a4a2a','#d98a3a','#4d7f8c'][i]
    silin('kavanoz',.052,.15,(x,NY-.1,1.04),mat('k'+c,c,.35));silin('kapakk',.054,.022,(x,NY-.1,1.125),altin if i%2 else koyuah)
def bitki(x,y,z,s=1,n=34):
    torna('saksi',[(0,0),(.05*s,0),(.07*s,.10*s),(.078*s,.10*s),(.078*s,.125*s),(.065*s,.125*s),(.06*s,.1*s),(0,.1*s)],(x,y,z),saksi)
    def f(b):
        for i in range(n):
            a=rn.uniform(0,2*pi);e=rn.uniform(.25,1.35);L=s*rn.uniform(.10,.2);w=.022*s;d=V((cos(a)*cos(e),sin(a)*cos(e),sin(e)));y_=V((-sin(a),cos(a),0));o=V((0,0,.1*s));p=[]
            for k in range(5):
                u=k/4;c=o+d*L*u-V((0,0,.07*s*u*u));q=w*sin(pi*min(.97,u*.9+.08));p.append((b.verts.new(c-y_*q),b.verts.new(c+V((0,0,-.004*s))),b.verts.new(c+y_*q)))
            for k in range(4):
                b.faces.new((p[k][0],p[k][1],p[k+1][1],p[k+1][0]));b.faces.new((p[k][1],p[k][2],p[k+1][2],p[k+1][1]))
    ekle('yaprak',bmm('y',f),yaprak,(x,y,z))
bitki(1.42,NY-.2,.15,1.15);bitki(-.72,NY-.07,.97,.5);bitki(.55,.36,0,.8);bitki(-1.55,-1.9,-.76,3.2,60)
# dışarısı
gok=mat('gok','#8ec9ef',1,isik=1.0);kutu('gokp',(60,.1,40),(0,42,6),gok,0)
bn=[mat('bn0','#e9d9b6',.9),mat('bn1','#e6a184',.9),mat('bn2','#dfe3e4',.9),mat('bn3','#f0c987',.9)];pcm=mat('pcm','#3f5f7d',.2);
def bina(x,y,w,h,m,z0=-6):
    kutu('bina',(w,2,h),(x,y,z0+h/2),m,0);kutu('cati',(w+.2,2.2,.18),(x,y,z0+h),saksi,0)
    def f(b):
        for i in range(int(w/.75)):
            for j in range(int(h/.95)):
                r=bmesh.ops.create_cube(b,size=1);bmesh.ops.scale(b,vec=(.34,.06,.52),verts=r['verts']);bmesh.ops.translate(b,vec=(x-w/2+.5+i*.75,y-1.0,z0+.6+j*.95),verts=r['verts'])
    ekle('pc',bmm('pc',f),pcm,(0,0,0),False)
bina(-6.5,20,4.5,10.5,bn[1]);bina(-1.2,22,5,9.4,bn[0]);bina(3.4,24,3.6,8.2,bn[2]);bina(-11,24,5,12,bn[3]);bina(15,24,5,9,bn[1])
cim=mat('cim','#5f9e3f',.9,doku='benek',renk2='#3c7a2c',olcek=.25);kure('tepe',5,(9.2,27,-6.2),cim,(1.35,1,1.72),n=48)
agac=mat('agac','#2f7a2c',.8,doku='benek',renk2='#15491a',olcek=2.2,kabart=1)
def calik(x,y,z,r):
    o=ekle('calik',bmm('c',lambda b:bmesh.ops.create_icosphere(b,subdivisions=5,radius=r)),agac,(x,y,z));tx=bpy.data.textures.get('ct') or bpy.data.textures.new('ct','CLOUDS');tx.noise_scale=.35;md=o.modifiers.new('d','DISPLACE');md.texture=tx;md.strength=.7*r;md.texture_coords='GLOBAL'
for i in range(9):calik(-5+i*1.5,11+rn.uniform(-1,1),-2.0+rn.uniform(-.25,.3),1.15)
AYNA=V((8.4,25.3,2.45));ayna=silin('ayna',.42,.08,AYNA,folyo,don=(pi/2,0,.3));silin('aynak',.5,.06,AYNA+V((0,.06,0)),kirmizi,don=(pi/2,0,.3));silin('direk',.07,1.4,AYNA+V((0,.05,-.9)),koyuah)
# ışık
SC.world=bpy.data.worlds.new('w');SC.world.use_nodes=True;bg=SC.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.80,.88,1,1);bg.inputs[1].default_value=.75
def gunes(don,e,aci,renk):
    l=bpy.data.lights.new('g','SUN');l.energy=e;l.angle=aci;l.color=renk;o=bpy.data.objects.new('g',l);KOL.objects.link(o);o.rotation_euler=don;return o
gunes((math.radians(38),math.radians(27),0),4.0,.03,(1,.90,.74))
def nokta(p,e,r,renk=(1,.8,.5)):
    l=bpy.data.lights.new('n','POINT');l.energy=e;l.shadow_soft_size=r;l.color=renk;o=bpy.data.objects.new('n',l);KOL.objects.link(o);o.location=p;return o
# masa üstü eşyalar
DEF=bos('DEF',(-.27,-.30,0));DEF.rotation_euler=(0,0,.22);kutu('df',(.17,.23,.009),(0,0,.0045),mat('dfk','#c8452f',.6),.003,DEF);kutu('dfs',(.155,.215,.003),(.004,0,.0100),mat('kagit','#fbf7ea',.9),.0005,DEF)
for i in range(9):kutu('dfc',(.12,.0009,.0004),(.004,-.085+i*.021,.0116),mat('cizgi','#8fb3cf',.9),0,DEF)
yazi('dfy','DENEY 01',.030,(.004,.078,.0117),murekkep,'Caveat',don=(0,0,0),kal=.0001,ata=DEF);yazi('dfy2','ışığı ölç!',.026,(.0,.035,.0117),kirmizi,'Caveat',don=(0,0,.05),kal=.0001,ata=DEF)
KLM=bos('KLM',(-.265,-.345,.0155));KLM.rotation_euler=(0,pi/2,1.15);silin('km1',.0045,.14,(0,0,0),mat('kalem','#e8a31c',.4),ata=KLM,n=6,pah=0);silin('km2',.0045,.016,(0,0,.078),krem,.0008,ata=KLM,n=12,pah=0)
KU=bos('KU',(.46,-.16,0));torna('kupa',[(0,.004),(.034,.004),(.040,.012),(.042,.09),(.040,.092),(.037,.088),(.035,.015),(0,.012)],(0,0,0),mat('kupa','#f0b429',.25),48,KU);silin('cay',.036,.002,(0,0,.075),kahve,ata=KU,pah=0);boru('kupak',[(.040,0,.075),(.066,0,.070),(.068,0,.035),(.040,0,.025)],.0055,mat('kupa'),KU,tip='NURBS')
PK=bos('PK',(.275,-.20,0));PK.rotation_euler=(0,0,-.22);kutu('pk',(.17,.085,.014),(0,0,.007),mat('paket','#7b2fa0',.35),.003,PK);yazi('pky','ÇİKOLATA',.028,(0,.008,.0143),mat('pky','#ffd36b',.4),don=(0,0,0),kal=.0002,ata=PK);yazi('pky2','%70 kakao',.013,(0,-.020,.0143),krem,don=(0,0,0),kal=.0002,ata=PK)
# ---------- mikrodalga  (boşluk x -.24...12, merkez XC)
XC=-.06;YC=.12;ZF=.045;MW=bos('MW')
gv=[kutu('alt',(.54,.38,.03),(.015,.13,.03),nane,.008,MW),kutu('ust',(.54,.38,.03),(.015,.13,.285),nane,.008,MW),kutu('sol',(.02,.38,.25),(-.247,.13,.157),nane,.006,MW),kutu('arka',(.54,.02,.25),(.015,.31,.157),nane,.006,MW),kutu('sag',(.155,.36,.25),(.2,.125,.157),nane,.006,MW)]
ic=[kutu('ic1',(.36,.004,.226),(XC,.298,.158),icboya,0,MW),kutu('ic2',(.004,.34,.226),(-.236,.13,.158),icboya,0,MW),kutu('ic3',(.004,.34,.226),(.121,.13,.158),icboya,0,MW),kutu('ic4',(.36,.34,.004),(XC,.13,ZF-.001),icboya,0,MW),kutu('ic5',(.36,.34,.004),(XC,.13,.269),icboya,0,MW)]
gorun=gv+ic;asil=[o.material_slots[0].material for o in gorun]
pan=[kutu('panel',(.13,.006,.225),(.2,-.056,.157),krem,.004,MW),kutu('ekr',(.105,.006,.042),(.2,-.060,.235),siyah,.003,MW)]
for i in range(3):
    for j in range(3):pan.append(kutu('tus',(.027,.008,.019),(.166+j*.034,-.061,.188-i*.028),beyaz if (i,j)!=(2,2) else kirmizi,.003,MW))
pan+=[silin('dugme',.024,.02,(.2,-.066,.078),celik,ata=MW,don=(pi/2,0,0)),kutu('dugmei',(.004,.006,.02),(.2,-.079,.086),kirmizi,.001,MW)]
SURE=yazi('sure','0:20',.034,(.2,-.0640,.2345),ekran,'SairaStencilOne-Regular',ata=MW);pan.append(SURE)
marka=yazi('marka','KOZMOZ LAB',.026,(XC,-.0885,.0335),murekkep,ata=None)
for x in(-.21,.24):
    for y in(-.02,.28):silin('ayakm',.014,.016,(x,y,.008),siyah,ata=MW)
KP=bos('KP',(-.25,-.062,0),MW)   # kapı menteşesi solda
kp=[kutu('k1',(.375,.024,.030),(.1885,-.012,.042),nane,.006,KP),kutu('k2',(.375,.024,.034),(.1885,-.012,.280),nane,.006,KP),kutu('k3',(.035,.0225,.2145),(.0175,-.012,.158),nane,.006,KP),kutu('k4',(.040,.0225,.2145),(.356,-.012,.158),nane,.006,KP)]
KC=kutu('kc',(.31,.006,.215),(.185,-.012,.158),kapicam,0,KP);kol_=boru('kulpk',[(.357,-.024,.085),(.357,-.05,.095),(.357,-.05,.22),(.357,-.024,.23)],.007,celik,KP)
marka.parent=KP;marka.location=(.1885,-.0248,.042);marka.data.size=.025
# cam görünüm kenarları
x0,x1,y0,y1,z0,z1=-.255,.285,-.06,.32,.016,.30
KEN=bos('KEN',ata=MW)
for a,b in[((x0,y0,z0),(x1,y0,z0)),((x0,y1,z0),(x1,y1,z0)),((x0,y0,z1),(x1,y0,z1)),((x0,y1,z1),(x1,y1,z1)),((x0,y0,z0),(x0,y1,z0)),((x1,y0,z0),(x1,y1,z0)),((x0,y0,z1),(x0,y1,z1)),((x1,y0,z1),(x1,y1,z1)),((x0,y0,z0),(x0,y0,z1)),((x1,y0,z0),(x1,y0,z1)),((x0,y1,z0),(x0,y1,z1)),((x1,y1,z0),(x1,y1,z1)),((.121,y0,z0),(.121,y0,z1)),((.121,y0,z1),(.121,y1,z1))]:boru('ke',[a,b],.0016,xkenar,KEN)
ICI=nokta((XC,.05,.255),0,.03)
# arka etiket
ET_=bos('ETI',(.02,.3215,.17));kutu('et',(.24,.002,.15),(0,0,0),beyaz,0,ET_);kutu('ets',(.24,.003,.034),(0,0,.058),kirmizi,0,ET_)
AR=(pi/2,0,pi)
yazi('e1','KOZMOZ LAB · MD-01',.019,(0,.0022,.058),beyaz,don=AR,ata=ET_);yazi('e2','2450 MHz',.050,(0,.0016,.010),murekkep,don=AR,ata=ET_);yazi('e3','230 V ~ 50 Hz   800 W',.016,(0,.0016,-.036),murekkep,don=AR,ata=ET_);yazi('e4','frekans',.017,(.082,.0016,.034),murekkep,'PatrickHand-Regular',don=AR,ata=ET_)
for i in range(9):kutu('yarik',(.02,.004,.006),(-.18+0*i,.321,.09+i*.018),siyah,0,MW)
KABLO=boru('kablo',[(.22,.32,.06),(.25,.40,.03),(.42,.43,.006),(.62,.47,.004),(.69,.5,-.1),(.7,.55,-.5)],.005,siyah,tip='NURBS')
# ---------- çikolata
class Cik:
    NX,NY_=200,120
    def __init__(s,ad,L=.15,W=.09,bx=5,by=3):
        s.L,s.W=L,W;x=np.linspace(-L/2,L/2,s.NX);y=np.linspace(-W/2,W/2,s.NY_);s.X,s.Y=np.meshgrid(x,y,indexing='ij')
        u=(s.X/L+.5)*bx;v=(s.Y/W+.5)*by;s.iu=np.minimum(u.astype(int),bx-1);s.iv=np.minimum(v.astype(int),by-1);fu=np.abs(u-s.iu-.5)*2;fv=np.abs(v-s.iv-.5)*2;m=np.maximum(fu,fv)
        sg=np.clip((.93-m)/.26,0,1);ic_=np.clip((.52-m)/.05,0,1);s.h0=.0075+.0055*sg-.0011*ic_*(1-np.clip((.44-m)/.05,0,1))
        e=np.minimum(np.minimum(s.X+L/2,L/2-s.X),np.minimum(s.Y+W/2,W/2-s.Y));s.kn=np.clip(e/.0016,0,1)**.5
        n=np.arange(s.NX*s.NY_).reshape(s.NX,s.NY_);f=np.stack([n[:-1,:-1],n[1:,:-1],n[1:,1:],n[:-1,1:]],-1).reshape(-1,4)
        me=bpy.data.meshes.new(ad);me.from_pydata(np.c_[s.X.ravel(),s.Y.ravel(),(s.h0*s.kn).ravel()].tolist(),[],f.tolist());me.attributes.new('erime','FLOAT','POINT')
        s.o=ekle(ad,me,s.malz());s.son=None
    @staticmethod
    def malz():
        if 'cik' in bpy.data.materials:return bpy.data.materials['cik']
        m=mat('cik','#5b2d17',.36,kopek=.05);n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];a=n.new('ShaderNodeAttribute');a.attribute_name='erime'
        r=n.new('ShaderNodeMapRange');r.inputs[3].default_value=.38;r.inputs[4].default_value=.06;l.new(a.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],b.inputs['Roughness'])
        c=n.new('ShaderNodeValToRGB');c.color_ramp.elements[0].color=ren('#4c2211');c.color_ramp.elements[1].color=ren('#2a1007');l.new(a.outputs['Fac'],c.inputs[0]);l.new(c.outputs[0],b.inputs['Base Color']);return m
    def yaz(s,erime=0,tum=0,eksik=(),dalga=0):
        k=(round(erime,3),round(tum,3),tuple(eksik),round(dalga,2))
        if k==s.son:return
        s.son=k;m=np.zeros_like(s.X)
        if erime>0:
            for cx in(-.03,.03):
                d=np.hypot((s.X-cx),(s.Y)*.92)*(1+.10*np.sin(3*np.arctan2(s.Y,s.X-cx)+cx*90)+.06*np.sin(5*np.arctan2(s.Y,s.X-cx)+1));R=.0205*erime
                m=np.maximum(m,np.clip((R-d)/.0045+.5,0,1))
        X,Y=s.X,s.Y
        if tum>0:
            q=.5+.5*np.sin(X*70+1)*np.sin(Y*90+.5);m=np.maximum(m,np.clip(tum*1.7-q*.7,0,1));g=1+.10*tum*(1+.5*np.sin(np.arctan2(Y/s.W,X/s.L)*5));X,Y=X*g,Y*g
        m=m*m*(3-2*m);eri=.0062+.0006*np.sin(X*160)*np.cos(Y*140)+.0004*dalga*np.sin(X*300+dalga)
        h=(s.h0*(1-m)+eri*m)*s.kn*(1-.25*tum)
        for (i,j) in eksik:h=np.where((s.iu==i)&(s.iv==j),-.002,h)
        me=s.o.data;me.vertices.foreach_set('co',np.stack([X,Y,h],-1).ravel());me.attributes['erime'].data.foreach_set('value',m.ravel());me.update()
CK=Cik('cikolata');parca=Cik('parca',.03,.03,1,1);parca.yaz()
TB=torna('tabak',[(0,.003),(.062,.003),(.072,.006),(.100,.016),(.104,.017),(.103,.013),(.075,.001),(.06,0),(0,0)],(0,0,0),porselen,72)
TB2=TB.copy();KOL.objects.link(TB2)
TT=bos('TT');torna('ttc',[(0,.004),(.135,.004),(.142,.011),(.146,.011),(.144,.002),(.138,0),(0,0)],(0,0,0),tabla,72,TT)
for i in range(3):kutu('tr',(.10,.006,.0015),(cos(i*2*pi/3)*.06,sin(i*2*pi/3)*.06,.0045),cam,0,TT).rotation_euler=(0,0,i*2*pi/3)
MIL=silin('mil',.012,.01,(XC,YC,ZF+.004),siyah)
# sıcak noktalar, dalgalar
SN=[kure('sn',.017,(0,0,0),sarihot,(1,1,.55)) for _ in range(2)]
HAL=[boru('hal',[(.0225*cos(a),.0225*sin(a),0) for a in np.linspace(0,2*pi,49)[:-1]],.0011,turuncu,kapali=True) for _ in range(2)]
N=140;DL=[boru(f'd{i}',[(i*.01,0,0) for i in range(N)],r,m) for i,(r,m) in enumerate([(.0040,sari),(.0038,kirmizi),(.0038,mavi),(.0032,sari)])]
CIZ=[boru('ciz',[(0,0,-.05),(0,0,.05)],.0014,turuncu) for _ in range(3)]
DUG=[kure('dug',.0075,(0,0,0),mavi) for _ in range(5)]
OK=[]
def ok(m,ad):
    o=bos(ad);silin('g',.004,.06,(-.02,0,0),m,ata=o,don=(0,pi/2,0),pah=0);silin('u',.011,.024,(.02,0,0),m,0,ata=o,don=(0,pi/2,0),pah=0);return o
OKK=[ok(yesil,f'ok{i}') for i in range(3)]
# simgeler
def simge(ad,m,ps):
    o=bos(ad)
    for (cx,cz,L,a) in ps:kutu('s',(L,.012,.022),(cx,0,cz),m,.005,o).rotation_euler=(0,-a,0)
    return o
CARPI=simge('carpi',kirmizi,[(0,0,.12,pi/4),(0,0,.12,-pi/4)]);TIK=simge('tik',yesil,[(-.034,-.012,.058,-pi/4),(.018,.008,.115,pi/3.4)])
def simge_koy(o,p,k,s=1):
    goster(k>.01,o);o.location=p;o.scale=(max(k,.001)*s,)*3
    q=bak(KAM.location,p);o.rotation_mode='QUATERNION';o.rotation_quaternion=q@Quaternion((1,0,0),-pi/2)
YZ={}
def havada(ad,s,p,boy,m,k=1,font='SairaStencilOne-Regular'):
    if ad not in YZ:YZ[ad]=yazi('h'+ad,s,1,(0,0,0),m,font,kal=.03)
    o=YZ[ad]
    if o.data.body!=s:o.data.body=s
    goster(k>.01,o);o.location=p;o.scale=(boy*max(k,.001),)*3;o.rotation_mode='QUATERNION';o.rotation_quaternion=bak(KAM.location,p)
# laboratuvar levhası
LV=bos('LV',(.02,.05,.30));kutu('lv',(.30,.012,.085),(0,0,.0425),ahsap,.006,LV);yazi('lvy','LABORATUVAR',.040,(0,-.0068,.0425),murekkep,ata=LV);kutu('lva',(.30,.05,.008),(0,.005,.004),koyuah,.003,LV)
# ---------- önlük + radar lambası (batı duvarı)
OY=-1.25;OZ=.62;bz=mat('onluk','#eef0ee',.85,doku='benek',renk2='#dfe4e6',olcek=8,kabart=.2)
def onluk():
    ny,nz=140,170;yy=np.linspace(-1,1,ny);zz=np.linspace(0,1,nz);Yg,Zg=np.meshgrid(yy,zz,indexing='ij')
    om=np.clip(Zg/.09,0,1)**.6;w=.15+.13*om+.03*Zg;dep=(.07+.03*om)*np.sqrt(np.clip(1-(np.abs(Yg)*.98)**3.2,0,1));fo=.008*np.sin(Yg*13+2*np.sin(Zg*4))*np.clip(Zg-.35,0,1)*1.6
    P=np.stack([dep+fo+.02,Yg*w,-(Zg*1.05)-(1-om)*.02+.045*(1-np.abs(Yg))*(1-om)],-1).reshape(-1,3)
    n=np.arange(ny*nz).reshape(ny,nz);f=np.stack([n[:-1,:-1],n[1:,:-1],n[1:,1:],n[:-1,1:]],-1).reshape(-1,4);me=bpy.data.meshes.new('onl');me.from_pydata(P.tolist(),[],f.tolist());return me
ON=bos('ON',(BW,OY,OZ+.42));ekle('onluk',onluk(),bz,ata=ON)
for s in(-1,1):
    boru('kolu',[(.05,s*.25,-.10),(.055,s*.30,-.28),(.05,s*.315,-.5),(.055,s*.31,-.74)],.052,bz,ON,tip='NURBS')
    def yk(b,s=s):
        v=[b.verts.new(p) for p in[(.124,s*.012,-.46),(.128,s*.03,-.02),(.112,s*.085,.0),(.128,s*.115,-.15),(.137,s*.075,-.19)]];r=b.faces.new(v if s>0 else v[::-1]);bmesh.ops.solidify(b,geom=[r],thickness=.004)
    ekle('yaka',bmm('yk',yk),beyaz,ata=ON,puruzsuz=False)
for i in range(4):silin('dgm',.009,.005,(.128,0,-.50-i*.13),krem,ata=ON,don=(0,pi/2,0))
silin('askı',.012,.10,(.03,0,.07),altin,ata=ON,don=(0,pi/2,0));boru('ask',[(.05,0,.07),(.05,0,.02)],.004,celik,ON)
CE=bos('CE',(.128,.135,-.36),ON);CE.rotation_euler=(0,0,.10)
kutu('cep',(.012,.13,.13),(.004,0,-.02),bz,.005,CE);kutu('cepb',(.015,.134,.018),(.005,0,.042),beyaz,.004,CE)
CB=kutu('cik_bar',(.010,.072,.10),(.000,.0,.075),kahve2,.003,CE)
for i in range(2):
    for j in range(2):kutu('cbk',(.006,.029,.021),(.007,-.0165+i*.033,.108-j*.025),kahve2,.003,CB if 0 else CE)
FL=kutu('folyo',(.013,.076,.05),(.0,0,.052),folyo,.003,CE)
kutu('kart',(.004,.105,.045),(.0125,0,-.028),beyaz,.002,CE);yazi('kartt','P. SPENCER',.0165,(.0148,0,-.028),murekkep,don=(pi/2,0,pi/2),ata=CE)
LEKE=[kure('leke',1,(.012+.0*i,y,z),kahve,(.004,r,r*1.2),ata=CE) for i,(y,z,r) in enumerate([(-.02,.045,.022),(.018,.04,.026),(.0,.02,.024),(.032,.012,.014)])]
DAM=[boru('dam',[(.013,y,.03),(.014,y,.02)],r,kahve,CE) for y,r in((-.022,.006),(.004,.0075),(.026,.005))]
SY=OY+.50;SF=bos('SF',(BW,SY,OZ-.06));kutu('sfr',(.24,.36,.025),(.12,0,0),ahsap,.005,SF)
silin('mg1',.055,.05,(.12,0,.04),koyu,ata=SF);silin('mg2',.050,.13,(.12,0,.13),bakir,ata=SF)
for i in range(7):silin('fin',.075,.004,(.12,0,.08+i*.017),bakir,ata=SF)
MGC=silin('mg3',.022,.07,(.12,0,.23),isikli,.012,ata=SF);silin('mg4',.026,.012,(.12,0,.20),celik,ata=SF);yazi('mgy','RADAR LAMBASI',.026,(.2415,0,-.0005),murekkep,don=(pi/2,0,pi/2),ata=SF);kutu('mgyp',(.004,.23,.034),(.239,0,-.0005),altin,.002,SF)
MGN=nokta((BW+.16,SY,OZ+.2),0,.04)
RD=[boru('rd',[(0,0,0)]*40,.0028,turuncu) for _ in range(4)]
# ---------- ilk fırın (dev dolap)
DV=bos('DV',(.93,-.02,-.76));kutu('dv',(.62,.6,1.78),(0,0,.93),mat('dvm','#aab2b6',.35,.85),.012,DV);kutu('dva',(.64,.62,.05),(0,0,.025),siyah,.005,DV);kutu('dvu',(.64,.62,.03),(0,0,1.81),koyu,.005,DV)
kutu('dvk',(.44,.03,.36),(-.03,-.305,1.28),celik,.012,DV);kutu('dvc',(.30,.034,.22),(-.03,-.307,1.28),kapicam,.01,DV);boru('dvh',[(.15,-.32,1.17),(.15,-.36,1.18),(.15,-.36,1.38),(.15,-.32,1.39)],.010,siyah,DV)
for i in range(3):silin('dvg',.045,.02,(-.18+i*.16,-.305,1.62),beyaz,ata=DV,don=(pi/2,0,0));kutu('ibre',(.004,.006,.034),(-.18+i*.16,-.318,1.625),kirmizi,0,DV).rotation_euler=(0,.6-i*.7,0);silin('dvgh',.049,.016,(-.18+i*.16,-.303,1.62),siyah,ata=DV,don=(pi/2,0,0))
for i in range(7):kutu('dvy',(.40,.006,.014),(-.03,-.302,.22+i*.04),siyah,.002,DV)
yazi('dvt','340 kg',.13,(-.02,-.3025,.86),murekkep,ata=DV);yazi('dvt2','1947',.07,(-.02,-.3025,.68),kirmizi,ata=DV)
for x in(-.29,.29):
    for z in(.08,.55,1.02,1.5,1.76):kure('perc',.011,(x,-.30,z),celik,ata=DV)
BO=bos('BO',(.50,-.36,-.76));silin('bo',.007,1.70,(0,0,.93),yesil,ata=BO,pah=0);silin('bu',.024,.06,(0,0,1.79),yesil,0,ata=BO,pah=0);silin('ba',.024,.06,(0,0,.05),yesil,.0,ata=BO,pah=0).rotation_euler=(pi,0,0)
# ---------- cetvel
CT=bos('CT');kutu('ct',(.205,.032,.003),(.09,0,.0015),cetvel_m,.0008,CT)
def cz(b):
    for i in range(0,181):
        u=i/1000;L=.012 if i%10==0 else .008 if i%5==0 else .005;r=bmesh.ops.create_cube(b,size=1);bmesh.ops.scale(b,vec=(.0006 if i%10==0 else .0003,L,.0003),verts=r['verts']);bmesh.ops.translate(b,vec=(u,.016-L/2,.0031),verts=r['verts'])
ekle('cz',bmm('cz',cz),murekkep,ata=CT,puruzsuz=False)
for i in range(19):yazi('cs',str(i),.0088,(i/100,-.0025,.0031),murekkep,'Fredoka',don=(0,0,0),kal=.0002,ata=CT)
yazi('csm','KOZMOZ LAB',.007,(.09,-.0115,.0031),murekkep,don=(0,0,0),kal=.0002,ata=CT)
# ---------- kara tahta
TY=.35;TZ=.60;TH=bos('TH',(BW,TY,TZ));kutu('th',(.03,1.30,.95),(.015,0,0),koyuah,.008,TH);kutu('thi',(.03,1.22,.87),(.019,0,0),tahta,.002,TH);kutu('thr',(.07,1.2,.02),(.05,0,-.485),koyuah,.004,TH)
for i,c in enumerate((tebesir,tebesir_s,tebesir_y)):silin('tbs',.008,.07,(.06,-.3+i*.1,-.467),c,ata=TH,don=(pi/2,0,.3*i))
def satir(ad,s,y,z,boy,m):return yazi(ad,s,boy,(.0355,y,z),m,'Caveat',don=(pi/2,0,pi/2),kal=.0003,hiza='LEFT',ata=TH)
T1=[('dalga boyu:  12 cm',-.42,.30,.115,tebesir),('titreşim:  2 450 000 000',-.42,.155,.115,tebesir),('12 cm × 2 450 000 000',-.42,-.01,.115,tebesir_s),('= 294 000 km/s',-.40,-.175,.165,tebesir_s),('gerçeği: 299 792   hata: %2',-.42,-.345,.098,tebesir_y)]
T1=[(satir(f'a{i}',*x),x[0]) for i,x in enumerate(T1)]
T2=[('1983',-.17,.30,.22,tebesir),('ışık = 299 792 458 m/s',-.42,.09,.120,tebesir_s),('1 metre = ışığın',-.42,-.12,.115,tebesir),('1/299 792 458 saniyede gittiği yol',-.42,-.26,.082,tebesir)]
T2=[(satir(f'b{i}',*x),x[0]) for i,x in enumerate(T2)]
ALTC=boru('altc',[(.036,-.40,-.29),(.036,0,-.283),(.036,.38,-.292)],.004,kirmizi,TH)
KL=bos('KL',(.06,.24,.30),TH);kutu('kl',(.03,.10,.085),(0,0,-.02),altin,.01,KL);silin('klh',.012,.004,(.0165,0,-.012),siyah,ata=KL,don=(0,pi/2,0));kutu('klh2',(.004,.008,.024),(.0165,0,-.03),siyah,0,KL)
KLH=boru('klk',[(0,.03*cos(a),.035+.032*sin(a)) for a in np.linspace(0,pi,16)],.007,celik,KL)
# ---------- Galileo dioraması (kuzey tezgahı)
GX=-.95;GY=NY-.42;GZ=.15;GB=bos('GB',(GX,GY,GZ));kutu('gt',(.82,.34,.02),(0,0,.01),koyuah,.005,GB)
for s in(-1,1):kure('gtp',.17,(s*.225,0,.02),mat('cim2','#69a845',.9,doku='benek',renk2='#3f7d2e',olcek=2),(1,.85,.95),GB)
for i in range(9):kure('gag',.022,(-.12+i*.03,.10+.03*(i%2),.035),agac,(1,1,1.2),GB,16)
FEN=[];cub=[mat('cub0','#7a3b2a',.8),mat('cub1','#2f4a78',.8)]
for q,s in enumerate((-1,1)):
    F=bos('F',(s*.225,-.0,.178),GB);torna('govde',[(.034,0),(.036,.01),(.022,.06),(.015,.078),(0,.08)],(0,0,0),cub[q],32,F);kure('bas',.0155,(0,0,.092),ten,ata=F);kure('sapka',.017,(0,.002,.099),siyah if q else koyuah,(1,1,.62),F)
    if q==0:kure('sakal',.011,(.004,-.010,.083),beyaz,(.9,.7,1.2),F)
    boru('kl',[(0,-.01,.06),(-s*.03,-.018,.062),(-s*.045,-.02,.068)],.0055,cub[q],F)
    lf=bos('lf',(-s*.05,-.021,.05),F);silin('lf1',.013,.004,(0,0,-.016),siyah,ata=lf,pah=0);silin('lf2',.014,.012,(0,0,.018),siyah,.003,ata=lf,pah=0);c=silin('lf3',.0105,.028,(0,0,0),isikli,ata=lf,pah=0);k=silin('lf4',.0125,.029,(0,0,0),siyah,ata=lf,pah=0);FEN.append((c,k,nokta((GX+s*.175,GY-.05,GZ+.23),0,.012)))
ISN=boru('isn',[(-.2,0,0),(.2,0,0)],.0028,isikli,GB)
# ---------- Fizeau: pencerede dişli
DZ=bos('DZ',(.50,NY-.34,.33))
def dis(b):
    n=36;pr=[]
    for i in range(n):
        for u,r in((0,.115),(.5,.115),(.5,.135),(1,.135)):a=2*pi*(i+u)/n;pr.append((r*cos(a),0,r*sin(a)))
    v=[b.verts.new(p) for p in pr];f=b.faces.new(v);q=bmesh.ops.extrude_face_region(b,geom=[f]);bmesh.ops.translate(b,vec=(0,.01,0),verts=[x for x in q['geom'] if isinstance(x,bmesh.types.BMVert)]);bmesh.ops.recalc_face_normals(b,faces=b.faces)
DS=bos('DS',ata=DZ);ekle('dis',bmm('dis',dis),mat('pirinc','#d99a22',.35,.3),ata=DS,puruzsuz=False);silin('gob',.025,.03,(0,0,0),celik,ata=DS,don=(pi/2,0,0))
for i in range(5):kutu('del',(.018,.012,.06),(.07*cos(i*2*pi/5),0,.07*sin(i*2*pi/5)),koyuah,.004,DS).rotation_euler=(0,-i*2*pi/5+pi/2,0)
kutu('dzs',(.03,.03,.17),(0,.03,-.09),koyuah,.004,DZ);kutu('dzt',(.2,.12,.02),(0,.02,-.17),koyuah,.005,DZ)
LMB=bos('LMB',(.52,NY-.50,.46));
ISF=[boru('isf',[(0,0,0),(1,1,1)],.006,isikli),boru('isf2',[(0,0,0),(1,1,1)],.006,turuncu)]
# madalya
MD=bos('MD');silin('md1',.024,.006,(0,0,0),altin,ata=MD,don=(pi/2,0,0));yazi('md2','1',.034,(0,-.0032,0),murekkep,ata=MD)
for s in(-1,1):kutu('krd',(.014,.002,.05),(s*.011,.002,.036),kirmizi,.0005,MD).rotation_euler=(0,s*.35,0)
# ---------- kamera planı: (başlangıç, konum, hedef, bitiş konumu, bitiş hedefi, odak, savrulma kavisi, diyafram)
MS=(0,-.27,0)
A0=((.06,-1.02,.44),(.02,.05,.13));KAMP=[
 (0,*A0,(.03,-.93,.40),(.01,.05,.13),35,0),
 (b_('s01_1')-.12,(.00,-1.12,.42),(.02,.05,.17),(.02,-1.04,.38),(.02,.05,.18),35,0),
 (b_('s02_0')-.15,(-.05,-.46,.28),(XC,.10,.075),(-.02,-.40,.25),(XC,.10,.07),30,0),
 (b_('s03_0')-.15,(.10,-.98,.44),(.0,-.02,.12),(.06,-.90,.42),(.0,-.02,.12),35,0),
 (b_('s03_1')-.1,(-.04,-.52,.31),(XC,.06,.08),(-.05,-.47,.29),(XC,.08,.08),32,0),
 (b_('s03_2')-.12,(.10,-.86,.30),(.03,.0,.14),(.05,-.78,.28),(.03,.0,.14),35,0),
 (b_('s04_0')-.2,(-.02,-.30,.24),(XC+.01,.10,.05),(-.03,-.20,.225),(XC,.11,.05),30,0),
 (b_('s04_1')-.1,(XC-.05,-.10,.235),(XC,.115,.05),(XC-.02,-.07,.22),(XC,.118,.05),32,0),
 (b_('s05_0')-.25,(.20,-.84,.42),(-.01,.10,.14),(.06,-.72,.34),(-.03,.10,.14),35,0),
 (b_('s06_0')-.15,(-.12,-.62,.27),(XC,.12,.12),(.03,-.56,.25),(XC,.12,.115),32,0),
 (b_('s07_0')-.15,(.10,-.52,.46),(XC,.11,.06),(-.12,-.50,.44),(XC,.11,.06),32,0),
 (b_('s08_0')-.2,(-1.08,-1.18,.62),(BW+.1,-1.10,.62),(-1.18,-1.15,.63),(BW+.1,-1.11,.65),35,0),
 (b_('s08_1')-.1,(-.62,-.90,.74),(BW+.1,-.89,.63),(-.68,-.90,.73),(BW+.1,-.90,.64),35,0),
 (b_('s09_0')-.2,(.45,-2.35,.62),(.74,.0,.17),(.34,-2.22,.52),(.72,.0,.20),32,0),
 (b_('s10_0')-.2,(.02,-.60,.36),(.0,-.27,.02),(.02,-.545,.31),(.012,-.275,.015),35,0),
 (b_('s10_2')-.1,(.03,-.585,.30),(.03,-.27,.03),(.045,-.555,.27),(.04,-.27,.035),35,0),
 (b_('s11_0')-.2,(.18,1.04,.36),(.02,.30,.15),(.06,.94,.28),(.02,.30,.16),35,.5),
 (b_('s11_1')-.1,(.0,.90,.30),(.02,.31,.235),(.03,.86,.28),(.02,.31,.24),35,0),
 (b_('s12_0')-.2,(-.22,.26,.66),(BW,.33,.60),(-.30,.31,.64),(BW,.33,.60),33,.25),
 (b_('s12_2')-.1,(-.33,.33,.55),(BW,.345,.48),(-.40,.34,.53),(BW,.345,.46),33,0),
 (b_('s13_0')-.2,(-.78,.26,.56),(GX,GY,.34),(-.93,.32,.48),(GX,GY,.35),35,0),
 (b_('s14_0')-.2,(.20,.12,.60),(.60,NY,.58),(.32,.26,.52),(.66,NY,.62),33,0),
 (b_('s14_1')-.15,(.10,-.70,.27),(.0,-.27,.045),(.03,-.65,.24),(.0,-.27,.05),35,.3),
 (b_('s15_0')-.2,(-.70,.30,.80),(BW,.33,.78),(-.55,.33,.74),(BW,.33,.72),33,.3),
 (b_('s15_1')-.1,(-.22,.33,.66),(BW,.33,.60),(-.30,.34,.62),(BW,.33,.57),33,0),
 (b_('s16_0')-.2,(.06,-.60,.30),(.03,-.29,.02),(.05,-.52,.24),(.03,-.30,.02),35,.3),
 (b_('s16_1')-.15,(.03,-.72,.36),(.02,-.24,.06),(.03,-.76,.37),(.02,-.20,.08),35,0),
 (b_('s16_2')-.1,(.05,-.95,.42),(.02,.0,.12),*A0,35,0)]
def kamera(t):
    t=max(0,min(SON,t))
    def tek(i,t):
        k=KAMP[i];a=k[0];b=KAMP[i+1][0] if i+1<len(KAMP) else SON;u=lin(a-.2,b+.2,t);u=u*.7+.3*(1-(1-u)**2);return [V(k[1]).lerp(V(k[3]),u),V(k[2]).lerp(V(k[4]),u),k[5]]
    i=max(j for j,k in enumerate(KAMP) if t>=k[0]-.17 or j==0)
    p,h,o=tek(i,t)
    if i and t<KAMP[i][0]+.19:
        p0,h0,o0=tek(i-1,t);w=lin(KAMP[i][0]-.17,KAMP[i][0]+.19,t);w=w**2.2/(w**2.2+(1-w)**2.2)
        d0=(h0-p0);d1=(h-p);d=d0.normalized().slerp(d1.normalized(),w,d1.normalized())*(d0.length*(1-w)+d1.length*w)
        p=p0.lerp(p,w)+V((0,0,KAMP[i][6]*sin(pi*w)));h=p+d;o=o0*(1-w)+o*w
    s=V((sin(t*1.7)+.5*sin(t*3.1),0,cos(t*1.3)+.4*sin(t*2.7)))*.0016;return p+s,h+s*.4,o
def kamera_yaz(t,anahtar=True):
    KAM.rotation_mode='QUATERNION'
    if KAM.animation_data:KAM.animation_data_clear()
    if kd.animation_data:kd.animation_data_clear()
    if anahtar:
        q0=None
        for f in(-1,0,1):
            p,h,o=kamera(t+f/FPS);q=bak(p,h)
            if q0 and q.dot(q0)<0:q.negate()
            q0=q;KAM.location=p;KAM.rotation_quaternion=q;kd.lens=o;KAM.keyframe_insert('location',frame=100+f);KAM.keyframe_insert('rotation_quaternion',frame=100+f)
        SC.frame_set(100)
    p,h,o=kamera(t);KAM.location=p;KAM.rotation_quaternion=bak(p,h);kd.lens=o;kd.dof.focus_distance=(h-p).length;kd.dof.aperture_fstop=max(1.8,min(9,3.2/max(.25,(h-p).length)**1.0))
# ---------- zaman çizgisi
def dalga(o,x0,x1,f,y=YC,z=.155):
    x=np.linspace(x0,x1,N);boru_yaz(o,np.c_[x,np.full(N,y),z+f(x)])
K=2*pi/.12
def rota(t,*ks):   # (zaman, nokta) listesi, yumuşak geçiş
    if t<=ks[0][0]:return V(ks[0][1])
    for (a,p),(b,q) in zip(ks,ks[1:]):
        if t<=b:return V(p).lerp(V(q),yum(a,b,t))
    return V(ks[-1][1])
GIZ=[LV,KEN,TB,TB2,TT,EL,CK.o,parca.o,DV,BO,CT,CARPI,TIK,ALTC,KL,ISN,*ISF,MD,*SN,*HAL,*DL,*CIZ,*DUG,*OKK,*RD,*LEKE,*DAM]
def kur(t):
    for o in GIZ:goster(False,o)
    for o in YZ.values():goster(False,o)
    kamera_yaz(t);B=b_;S=s_
    ICD=V((XC,YC,ZF+.005))
    # kapı açısı
    ac=0
    ac=max(ac,1-yum(2.75,3.35,t) if t<4 else 0, yum(-.6,.2,t) if t<2 else 0)
    ac=max(ac,yum(B('s03_0')-.25,B('s03_0')+.2,t)*(1-yum(S('s03_1')-.05,S('s03_1')+.3,t)))
    ac=max(ac,yum(S('s03_2')-.55,S('s03_2')-.1,t)*(1-yum(S('s04_2')+.1,S('s04_2')+.5,t)))
    ac=max(ac,yum(B('s16_2')+.1,B('s16_2')+.8,t))
    KP.rotation_euler=(0,0,-ac*1.95)
    x=B('s05_0')-.05<t<B('s08_0')-.15     # cam görünüm
    for o,m in zip(gorun,asil):o.material_slots[0].material=xray if x else m
    goster(x,KEN);goster(not x,*pan,*kp,KC,kol_,marka);goster(not x or 0,ET_)
    cal=(3.35<t<B('s03_0')-.3) or (S('s03_1')+.35<t<S('s03_2')-.55) or x
    ICI.data.energy=1.5 if cal else (.9 if ac>.1 else 0.0)
    # süre göstergesi
    if B('s03_1')<t<S('s03_2'):k=20*(1-lin(S('s03_1')+.35,S('s03_2')-.6,t));s='0:%02d'%round(k)
    elif 3.35<t<B('s03_0'):s='0:%02d'%max(0,20-int((t-3.35)*2.6))
    else:s='0:20'
    if SURE.data.body!=s:SURE.data.body=s
    # --- bölüm A,B: dönen tabak
    donen=t<B('s03_0')+.95 or B('s07_0')-.15<t<B('s08_0')-.15 or t>B('s16_2')-.1
    goster(not donen or True,MIL)
    if t<B('s03_0')-.12:
        goster(True,TT,TB,CK.o);a=max(0,t-3.4)*1.5;TT.location=(XC,YC,ZF+.007);TT.rotation_euler=(0,0,a)
        p=rota(t,(.0,(.075,-.42,.175)),(.35,(.07,-.41,.175)),(1.3,(XC+.02,-.22,.135)),(2.0,(XC,YC,ZF+.014)));TB.location=p;CK.o.location=p+V((0,0,.005));CK.o.rotation_euler=(0,0,a);TB.rotation_euler=(0,0,a)
        CK.yaz(tum=yum(B('s02_0')+.2,S('s02_0')+.6,t)*.95)
        if t<3.0:
            h=p+V((.103,-.01,.018)) if t<2.05 else rota(t,(2.05,V((XC,YC,ZF+.014))+V((.103,-.01,.018))),(2.7,(.52,-.62,.26)))
            el(h,(-.86,.42,-.12),(-.1,.55,-.8) if 0 else (.0,.35,-.94),'tut')
        if B('s02_1')-.05<t:simge_koy(CARPI,(XC,-.09,.185),yay(B('s02_1'),t),.7)
    if B('s01_1')-.05<t<B('s02_0')-.1:goster(True,LV);LV.scale=(1,1,1);LV.location=(.02,.05,.30+.5*(1-yum(B('s01_1')-.05,B('s01_1')+.28,t))**2);LV.rotation_euler=(.10*sin((t-B('s01_1'))*18)*math.exp(-(t-B('s01_1'))*5) if t>B('s01_1')+.25 else 0,0,0)
    # --- C: tabla çıkıyor, tabak sabit
    if B('s03_0')-.12<=t<B('s03_1')-.1:
        goster(True,TT);p=rota(t,(B('s03_0')+.55,(XC,YC,ZF+.007)),(B('s03_0')+.8,(XC,YC-.02,ZF+.05)),(B('s03_0')+1.55,(.62,-.72,.22)));TT.location=p;TT.rotation_euler=(0,0,.3)
        h=p+V((.128,-.055,.012));h=h if t>B('s03_0')+.5 else rota(t,(B('s03_0')-.1,(.55,-.6,.25)),(B('s03_0')+.45,h));el(h,(-.80,.58,-.12),(.1,.3,-.95),'tut')
    if B('s03_1')-.1<=t<B('s07_0')-.15:
        goster(True,TB,CK.o);p=ICD.copy();TB.rotation_euler=CK.o.rotation_euler=(0,0,0)
        if t<B('s03_1')+.9:
            p=rota(t,(B('s03_1')-.1,(.10,-.26,.16)),(B('s03_1')+.50,ICD));h=p+V((.103,-.01,.018)) if t<B('s03_1')+.55 else rota(t,(B('s03_1')+.55,ICD+V((.103,-.01,.018))),(B('s03_1')+1.0,(.45,-.5,.22)));el(h,(-.80,.58,-.10),(0,.35,-.94),'tut')
        TB.location=p;CK.o.location=p+V((0,0,.005))
        e=yum(S('s03_1')+.5,S('s03_2')-.5,t)*.35+.65*yum(B('s04_0')+.2,B('s04_2'),t);CK.yaz(erime=e)
        if B('s03_1')+.55<t<S('s03_1')+.15:simge_koy(TIK,(XC+.02,-.06,.20),yay(B('s03_1')+.6,t),.55)
        if B('s04_0')-.1<t<B('s04_1')+.0:      # parmak sert kısma basıyor
            q=ICD+V((.062,-.032,.0185));u=B('s04_0');el(rota(t,(u-.1,q+V((.10,-.14,.12))),(u+.3,q+V((0,0,.012))),(u+.42,q),(u+.6,q+V((0,0,.012))),(u+.75,q),(u+1.05,q+V((0,0,.012))),(u+1.5,q+V((.14,-.16,.14)))),(-.50,.62,-.62),(-.35,.35,-.9),'isaret')
        if t>B('s04_2')-.05 and t<B('s05_0')-.1:
            for i,q in enumerate(HAL):goster(True,q);q.location=ICD+V((-.03+.06*i,0,.0175));k=yay(B('s04_2')-.05+.18*i,t)*(1+.05*sin(t*9));q.scale=(k,k,1)
    # --- D: dalgalar
    if B('s05_0')<t<B('s06_0'):
        u=t-B('s05_0');w=K*.0+7.0
        g=lin(0,.7,u);x1=-.238+.356*g;goster(True,DL[1]);dalga(DL[1],-.238,max(-.23,x1),lambda x:.042*np.sin(K*(x-XC)-w*u*1.6))
        if t>B('s05_1')-.3:
            g=lin(B('s05_1')-.3,B('s05_1')+.4,t);goster(True,DL[2]);dalga(DL[2],.118-.356*g,.118,lambda x:.042*np.sin(K*(x-XC)+w*u*1.6),y=YC-.012)
        A=yum(B('s05_1')+1.3,S('s05_1')-.3,t)
        if A>0:goster(True,DL[0]);dalga(DL[0],-.238,.118,lambda x:A*.084*np.sin(K*(x-XC))*cos(w*u*1.6),y=YC-.03)
        for i in range(2):
            kk=(t-B('s05_1')-.35*i)
            if 0<kk<1.6:goster(True,OKK[i]);OKK[i].location=((-.02 if i==0 else -.10)+ (1 if i==0 else -1)*.07*lin(0,1.2,kk),YC-.05,.235);OKK[i].rotation_euler=(0,0,0 if i==0 else pi)
    if B('s06_0')<=t<B('s07_0')-.12:
        u=t-B('s05_0');w=11.2;goster(True,DL[0],DL[3]);c=cos(w*u);dalga(DL[0],-.238,.118,lambda x:.078*np.sin(K*(x-XC))*c,y=YC);dalga(DL[3],-.238,.118,lambda x:.0*x+0,y=YC);goster(False,DL[3])
        for i,d in enumerate(DUG):
            goster(True,d);d.location=(XC-.12+.06*i,YC-.004,.155);k=yay(B('s06_0')+.15+.13*i,t);d.scale=(k*1.1,)*3
        k=yum(B('s06_0')+1.9,B('s06_0')+2.2,t)
        if k:
            for i,(q,o) in enumerate(zip(SN,CIZ)):
                xx=XC-.03+.06*i;goster(True,q,o);q.location=(xx,YC,ZF+.020);q.scale=(k*(1+.15*sin(t*14)),k*(1+.15*sin(t*14)),.5*k);boru_yaz(o,[(xx,YC,.155-.08*k),(xx,YC,.155+.08*k)])
    if B('s07_0')-.15<=t<B('s08_0')-.15:       # dönen tabak, sabit sıcak noktalar
        u=t-B('s07_0')+.15;a=u*2.0;goster(True,TT,TB,CK.o);TT.location=(XC,YC,ZF+.007);TB.location=(XC,YC,ZF+.014);CK.o.location=(XC,YC,ZF+.019)
        for o in(TT,TB,CK.o):o.rotation_euler=(0,0,a)
        CK.yaz(tum=.25+.6*lin(0,3,u))
        for i,q in enumerate(SN):goster(True,q);q.location=(XC-.03+.06*i,YC,ZF+.036);k=1+.12*sin(t*12);q.scale=(k,k,.55*k)
        dalga(DL[0],-.238,.118,lambda x:.05*np.sin(K*(x-XC))*cos(11*u),y=YC,z=.18);goster(True,DL[0])
        boru_yaz(HAL[0],[(.125*cos(q),.125*sin(q),0) for q in np.linspace(a,a+1.6,48)]) if 0 else None
    # --- E: Spencer
    MGN.data.energy=0
    if B('s08_0')-.25<t<B('s09_0'):
        e=yum(B('s08_1')+1.6,S('s08_1')-.3,t);yan=yum(B('s08_1')+.2,B('s08_1')+.8,t);MGN.data.energy=1.5*yan
        for i,o in enumerate(RD):
            f=((t*1.1+i/4)%1)
            if yan>.5 and f>.03:
                goster(True,o);c=V((BW+.13,SY-.07-.24*f,OZ+.10-.02*f));r=.03+.10*f;boru_yaz(o,[c+V((r*.7*cos(a)*.9,-.25*r*cos(a),r*.9*sin(a))) for a in np.linspace(-pi/2,pi/2,40)])
        for i,o in enumerate(LEKE):
            k=yum(.12*i,.5+.12*i,e)
            if k>0:goster(True,o);r=(.022,.026,.024,.014)[i]*k;o.scale=(.005,r,r*1.25)
        for i,o in enumerate(DAM):
            k=yum(.25+.12*i,1,e);y=(-.022,.004,.026)[i]
            if k>0:goster(True,o);boru_yaz(o,[(.0135,y,.03),(.0150,y,.03-(.10,.15,.08)[i]*k)])
        CB.scale=(1,1+.12*e,1-.35*e);CB.location=(0,0,.075-.02*e)
        for o in CE.children:
            if o.name.startswith('cbk'):o.scale=(1,1,1-.8*e);o.hide_render=e>.55
    # --- F: dev fırın
    if B('s09_0')-.25<t<B('s10_0')-.1:
        goster(True,DV);u=t-B('s09_0')-.05;z=1.9*(1-min(1,max(0,u)/.34)**2);r=0
        if u>.34:q=u-.34;z=.05*abs(sin(q*14))*math.exp(-q*8)
        DV.location=(.98,.05,-.76+z)
        k=yum(B('s09_0')+.9,B('s09_0')+1.5,t)
        if k:goster(True,BO);BO.location=(.56,-.40,-.76);BO.scale=(1,1,k);havada('m2','≈ 2 m',(.33,-.42,.80),.17,yesil,yay(B('s09_0')+1.3,t))
        goster(True,TB,CK.o);TB.location=ICD;CK.o.location=ICD+V((0,0,.005));CK.o.rotation_euler=(0,0,0)
    # --- G: ölçüm (tabak masada)
    MM=V(MS);cu=V((-.03,MS[1]-.062,.018))
    if B('s10_0')-.25<=t<B('s11_0')-.0 or B('s14_1')-.3<t<B('s15_0')-.0:
        goster(True,TB,CK.o);TB.location=MM;TB.rotation_euler=CK.o.rotation_euler=(0,0,0);CK.o.location=MM+V((0,0,.005));CK.yaz(erime=1)
    if B('s10_0')-.25<=t<B('s11_0'):
        goster(True,CT);u=B('s10_0');p=rota(t,(u,(.30,-.50,.16)),(u+.8,cu+V((0,0,.02))),(u+1.0,cu));CT.location=p;CT.rotation_euler=(0,0,.5*(1-yum(u,u+.8,t)))
        q=p+V((.150,-.010,.004));
        if t>u+1.15:q=rota(t,(u+1.15,q),(u+1.7,(.42,-.55,.2)))
        if t<u+1.75:el(q,(-.62,.72,-.30),(-.2,.3,-.92),'tut')
        zt=.040
        for i in range(3):
            xx=-.03+.06*i;a0=(B('s10_0')+1.15+.2*i) if i<2 else B('s10_3')
            k=yum(a0,a0+.25,t)
            if k and not(i==1 and t>B('s10_3')+.0 and False):goster(True,CIZ[i]);boru_yaz(CIZ[i],[(xx,MS[1]-.045,.0205),(xx,MS[1]-.045+.0,.0205+.052*k)])
        if B('s10_1')-.1<t<B('s10_2')+.0:havada('6','6 cm',(0,MS[1]-.047,.092),.034,turuncu,yay(B('s10_1')-.05,t))
        if t>=B('s10_2')-.05:
            g=.5*yum(B('s10_2')-.05,B('s10_2')+.4,t)+.5*yum(B('s10_3')-.05,B('s10_3')+.4,t);goster(True,DL[0]);dalga(DL[0],-.03,-.03+.12*g+1e-4,lambda x:.020*np.cos(K*(x+.03)),y=MS[1]-.045,z=.050)
            y=t<B('s10_3')-.05;havada('y',('yarısı' if y else '12 cm'),((0 if y else .03),MS[1]-.047,.100),.030 if y else .036,turuncu,yay(B('s10_2')+.1 if y else B('s10_3'),t))
    # --- H: etiket
    if B('s11_0')-.3<t<B('s12_0')-.05:
        if t<B('s11_0')+1.75 and t>B('s11_0')+.1:
            q=V((-.02,.328,.150));u=B('s11_0')+.1;el(rota(t,(u,(-.35,.75,.05)),(u+.55,q+V((0,.012,0))),(u+.7,q),(u+1.1,q+V((-.06*0,.012,0))),(u+1.6,(-.4,.8,0))),(.55,-.75,.25),(.2,-.6,-.6),'isaret')
        if t>B('s11_1')-.05:
            g=lin(B('s11_1')+.1,S('s11_1')-.5,t);g=1-(1-g)**3;n=int(round(2450000000*g));s=f'{n:,}'.replace(',',' ');havada('say',s,(.02,.33,.375),.044,kirmizi,yay(B('s11_1')-.05,t));havada('say2','kez / saniye',(.02,.33,.336),.028,kirmizi,yay(B('s11_1')+.1,t))
            goster(True,DL[0]);dalga(DL[0],-.11,.15,lambda x:.013*np.sin(x*260+t*(8+60*g)),y=.345,z=.078)
    # --- I: tahta
    tv=0 if t<B('s13_0') else 1
    for i,(o,s) in enumerate(T1):
        a,b=[(B('s12_0')-.6,B('s12_0')-.3),(B('s12_0')-.5,B('s12_0')-.1),(B('s12_0')+.05,B('s12_1')+.1),(B('s12_1')+.15,B('s12_1')+1.0),(B('s12_3')-.05,B('s12_3')+.7)][i]
        n=int(round(len(s)*lin(a,b,t)));goster(tv==0 and n>0,o)
        if o.data.body!=s[:n] and n:o.data.body=s[:n]
    for i,(o,s) in enumerate(T2):
        a,b=[(B('s15_0')-.05,B('s15_0')+.35),(B('s15_1')-.1,B('s15_1')+1.2),(B('s15_2')-.1,B('s15_2')+.35),(B('s15_2')+.35,B('s15_2')+1.1)][i]
        n=int(round(len(s)*lin(a,b,t)));goster(tv==1 and n>0,o)
        if o.data.body!=s[:n] and n:o.data.body=s[:n]
    if B('s12_2')-.05<t<B('s13_0'):
        g=yum(B('s12_2')-.05,B('s12_2')+.35,t);goster(True,ALTC);boru_yaz(ALTC,[(.036,-.40,-.265),(.036,-.40+.36*g,-.258),(.036,-.40+.72*g,-.267)])
    if B('s12_3')+.5<t<B('s13_0')-.05:simge_koy(TIK,(BW+.10,TY+.44,TZ-.13),yay(B('s12_3')+.5,t),1.2)
    if B('s15_1')+1.1<t<B('s16_0')-.05:
        goster(True,KL);k=yay(B('s15_1')+1.1,t);KL.scale=(k,k,k);KLH.location=(0,0,.022*(1-yum(B('s15_1')+1.7,B('s15_1')+1.85,t)))
    # --- J: Galileo
    for i,(c,k,l) in enumerate(FEN):
        a=False
        if B('s13_0')-.2<t<B('s14_0'):
            u=t-B('s13_0')-.5;a=(u>0 and (u%1.1)<.62) if i==0 else (u>.10 and ((u-.10)%1.1)<.62)
        goster(a,c);goster(not a,k);l.data.energy=.55 if a else 0
        if a and i==0:goster(True,ISN);boru_yaz(ISN,[(-.17,-.021,.228),(.17,-.021,.228)])
    if B('s13_1')+.75<t<B('s14_0')-.05:simge_koy(CARPI,(GX,GY-.1,.52),yay(B('s13_1')+.75,t),1.0)
    if B('s13_1')-.05<t<B('s14_0')-.05:havada('q','? sn',(GX,GY-.05,.50),.09,kirmizi,yay(B('s13_1')-.05,t)) if t<B('s13_1')+.8 else None
    # --- K: Fizeau
    DS.rotation_euler=(0,t*2.2,0)
    if B('s14_0')-.2<t<B('s14_1')-.0:
        L0=V((.625,NY-.352,.33));g=yum(B('s14_0')+.3,B('s14_0')+1.1,t);goster(True,ISF[0]);A=V((.625,NY-.34,.33))
        ISF[0].data.bevel_depth=.005;boru_yaz(ISF[0],[L0,L0.lerp(AYNA,max(.001,g))])
        g=yum(B('s14_0')+1.2,B('s14_0')+1.9,t)
        if g:goster(True,ISF[1]);b0=AYNA+V((-.10,0,-.08));ISF[1].data.bevel_depth=.0045;boru_yaz(ISF[1],[b0,b0.lerp(V((.612,NY-.352,.300)),g)])
        if t>B('s14_0')+.9:havada('km','8 km',(.93,NY+.2,1.00),.13,turuncu,yay(B('s14_0')+.95,t))
        if t>B('s14_0')+2.6:havada('h5','%5 hata',(.90,NY+.1,.82),.10,kirmizi,yay(B('s14_0')+2.65,t))
    # --- L: madalya
    if B('s14_1')-.1<t<B('s15_0')-.1:
        goster(True,MD);u=t-B('s14_1')-.1;k=1-(1-lin(0,.35,u))**2;MD.location=(0,MS[1]-.050,.25-.205*k+.01*abs(sin(max(0,u-.35)*13))*math.exp(-max(0,u-.35)*6));MD.rotation_euler=(-.25,0,(1-k)*6);MD.scale=(1.25,)*3
        havada('b2','%2',(-.062,MS[1]-.05,.088),.036,yesil,yay(B('s14_1')+.45,t));havada('b5','%5',(.062,MS[1]-.05,.088),.036,kirmizi,yay(B('s14_1')+.65,t))
    # --- M: cetvel ve yeme
    if t>B('s16_0')-.25:
        ye=B('s16_1')
        if t<B('s16_2')+.05:
            goster(True,TB2,CK.o);p2=MM+V((0,.03,0));TB2.location=p2;CK.o.rotation_euler=(0,0,0);CK.o.location=p2+V((0,0,.005));al=t>ye+.45;CK.yaz(erime=1,eksik=[(4,0)] if al else [])
            pp=p2+V((.06,-.03,.005))
            if al:
                goster(True,parca.o);v=rota(t,(ye+.45,pp),(ye+.75,pp+V((.01,-.03,.05))),(ye+1.35,(.10,-.80,.30)));parca.o.location=v;parca.o.rotation_euler=(.4*yum(ye+.5,ye+1.2,t),0,.3*yum(ye+.5,ye+1.2,t));h=v+V((.013,-.004,.010))
            else:h=rota(t,(ye-.15,(.35,-.62,.2)),(ye+.35,pp+V((.013,-.004,.012))),(ye+.45,pp+V((.013,-.004,.010))))
            if ye-.15<t<ye+1.4:el(h,(-.45,.70,-.55),(-.3,.45,-.84),'tut')
        if t<ye+.05:
            goster(True,CT);u=B('s16_0');p=rota(t,(u+.1,(-.055,MS[1]-.075,.004)),(u+.9,(-.055,MS[1]-.085,.03)),(ye-.2,(-.055,MS[1]-.08,.035)));CT.location=p;CT.rotation_euler=(.45*yum(u+.1,u+.9,t),0,0)
            if t>u+.0:el(p+V((.148,-.012,.004)),(-.62,.72,-.30),(-.2,.3,-.92),'tut')
            simge_koy(TIK,(.02,MS[1]-.02,.115),yay(u+1.35,t),.42)
        if t>=B('s16_2')-.1:
            goster(True,TT);TT.location=(XC,YC,ZF+.007);TT.rotation_euler=(0,0,0)
            if t>=B('s16_2')+.05:                       # başa bağlanan el: yeni kalıp giriyor
                goster(True,TB,CK.o);CK.yaz();p=rota(t,(B('s16_2')+.0,(.55,-.80,.30)),(SON-.25,(.075,-.42,.175)));TB.location=p;TB.rotation_euler=CK.o.rotation_euler=(0,0,0);CK.o.location=p+V((0,0,.005));el(p+V((.103,-.01,.018)),(-.86,.42,-.12),(.0,.35,-.94),'tut')
if __name__=='__main__':
    a=sys.argv;cik=a[1];gen=int(a[2]);orn=int(a[3]);kar_=a[4:]
    os.makedirs(cik,exist_ok=True);render_ayar(gen,gen*16//9,orn)
    if kar_[0]=='dilim':i,n=int(kar_[1]),int(kar_[2]);fr=list(range(i,int(SON*FPS),n))
    else:fr=[int(round(float(x)*FPS)) for x in kar_]
    import time
    for f in fr:
        y=f'{cik}/{f:04d}.jpg'
        if os.path.exists(y):continue
        T=time.time();kur(f/FPS);SC.render.filepath=y;bpy.ops.render.render(write_still=True);print('kare',f,round(time.time()-T,1),flush=True)
