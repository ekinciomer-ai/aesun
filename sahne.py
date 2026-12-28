# Deney 02: bir çubuğun gölgesiyle Dünya'nın çevresi. Tek sürekli teras; kur(t) bütün sahneyi t anına getirir.
from ortak import *
Z=json.load(open(YOL+'/zaman.json'));SON=Z['son'];B=lambda k:Z[k][0];S=lambda k:Z[k][1]
tan=math.tan;rad=math.radians
NY=1.75;BW=-1.75;TZ0=.15          # kuzey tezgahı üstü
# ---------- malzeme
kum=mat('kum','#e8c98c',.9,doku='benek',renk2='#d6b070',olcek=4,kabart=.3);tas=mat('tas','#d9cbb0',.8,doku='benek',renk2='#b9a888',olcek=6,kabart=.4);toprak=mat('toprak','#9a6238',.9,doku='benek',renk2='#7c4b29',olcek=5);kaya=mat('kaya','#6f5a50',.9,doku='benek',renk2='#54433c',olcek=5)
cimen=mat('cimen','#a9cf7a',.85,doku='benek',renk2='#97bf69',olcek=4);su=mat('su','#1f86c9',.12,doku='benek',renk2='#1670b0',olcek=3);deniz=mat('deniz','#2a93d2',.18,doku='benek',renk2='#1b78b8',olcek=2)
cubuk_m=mat('cubuk','#d99a55',.5,doku='ahsap',renk2='#a86b34',olcek=2);kuc=mat('kuc','#e0341f',.35);huzme=mat('huzme','#ffe49a',.5,saydam=.22,isik=2.5);gsari=mat('gsari','#ffb400',.4,isik=1.6);isin_m=mat('isin_m','#ff9d00',.4,isik=.9)
def dunya_m():
    m=mat('dunya','#5fae4a',.45);n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];tc=n.new('ShaderNodeTexCoord');z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=9;z.inputs['Detail'].default_value=4
    c=n.new('ShaderNodeValToRGB');c.color_ramp.interpolation='CONSTANT';c.color_ramp.elements[0].color=ren('#2f8fd0');c.color_ramp.elements[1].color=ren('#6dbb52');c.color_ramp.elements[1].position=.53
    l.new(tc.outputs['Object'],z.inputs[0]);l.new(z.outputs[0],c.inputs[0]);l.new(c.outputs[0],b.inputs['Base Color']);return m
dunya=dunya_m()
# ---------- teras
kutu('masa',(1.36,.92,.035),(0,.02,-.0175),masa_m,.012);kutu('masa_kenar',(1.34,.90,.05),(0,.02,-.06),ahsap,.006)
for x in(-.6,.6):
    for y in(-.36,.40):silin('ayak',.028,.68,(x,y,-.42),ahsap,.02)
kutu('zemin',(7,7,.05),(.5,0,-.785),yer,0)
kutu('tezgah',(4.0,.62,.04),(.2,NY-.30,.13),ahsap,.008);kutu('tezgah_g',(3.96,.56,.86),(.2,NY-.27,-.33),mat('siva','#f1e2c6',.85,doku='benek',renk2='#e6d3b0',olcek=4,kabart=.3),.01)
for i in range(6):kutu('kare',(.52,.012,.52),(-1.5+i*.66,NY-.556,-.36),mat('karom'+str(i%3),['#2f8f8b','#e2a63c','#d9663f'][i%3],.35),.006)
kutu('bati',(.1,7,3.2),(BW-.05,0,.8),duvar,0).visible_shadow=False;kutu('supurgelik',(.03,7,.12),(BW+.012,0,-.70),beyaz,.005)
kutu('korkuluk',(.12,5,.9),(2.6,-.6,-.33),mat('siva'),.02);kutu('korkuluk2',(.18,5,.04),(2.6,-.6,.13),ahsap,.008)
gok=mat('gok2','#7fc4f0',1,isik=1.0);kutu('gokp',(120,.1,110),(0,42,30),gok,0)
bl=mat('bulut','#ffffff',1,isik=1.5)
for x,z,s in((-9,13,1.1),(6,15.5,1.5),(13,11,1),(-2,17.5,.9)):
    for dx,dz,r in((0,0,1),(1.1,-.1,.75),(-1.1,-.15,.7),(.5,.5,.7)):kure('bulut',r*s,(x+dx*s,40,z+dz*s),bl,(1.2,.3,.8))
bina(-6.5,20,4.5,8.6,bn[1]);bina(-1.2,22,5,7.2,bn[0]);bina(3.8,24,3.6,8.4,bn[2]);bina(-11.5,24,5,10,bn[3]);bina(8.6,22,4,7.0,bn[3]);bina(14,24,5,9,bn[1])
for i in range(11):calik(-8+i*1.6,11+rn.uniform(-1,1),-2.0+rn.uniform(-.25,.3),1.15)
bitki(-1.55,.98,-.76,3.0,50);bitki(.58,.34,0,.7);bitki(2.05,NY-.2,.15,1.1)
kutu('direk',(.05,.05,2.3),(2.15,NY-.05,.4),ahsap,.006)
a0,a1=V((BW,NY-.1,1.55)),V((2.15,NY-.05,1.5));tel=[a0.lerp(a1,u)-V((0,0,.26*(1-(2*u-1)**2))) for u in np.linspace(0,1,40)];boru('tel',tel,.004,siyah).visible_shadow=False
for i in range(2,38,4):silin('duy',.010,.02,tel[i]-V((0,0,.012)),siyah,pah=0);kure('ampul',.022,tel[i]-V((0,0,.04)),mat('ampul','#ffe9b8',.3,isik=2),(1,1,1.2),n=16)
# teleskop
TL=bos('TL',(-.40,.72,.16));
for a in(0,2.1,4.2):boru('tlb',[(0,0,-.02),(.24*cos(a+.5),.20*sin(a+.5),-.92)],.010,ahsap,TL)
TB=bos('TBO',(0,0,.03),TL);TB.rotation_euler=(rad(-52),0,.5);silin('t1',.038,.30,(0,0,.08),mat('beyazp','#f4f1ea',.25),.004,ata=TB) if 0 else silin('t1',.038,.30,(0,0,.08),mat('beyazp','#f4f1ea',.25),ata=TB)
silin('t2',.046,.05,(0,0,.24),kirmizi if 0 else mat('kirmp','#d5402b',.3),ata=TB);silin('t3',.022,.12,(0,0,-.12),koyu,ata=TB);silin('t4',.040,.015,(0,0,-.06),altin,ata=TB)
# ---------- ışık
VAR=Euler((rad(38),rad(27),0)).to_matrix()@V((0,0,1))
GUN=gunes((0,0,0),4.0,.02,(1,.92,.78));GUN.rotation_mode='QUATERNION'
def gun(v,e=4.0):GUN.rotation_quaternion=V(v).to_track_quat('Z','Y');GUN.data.energy=e
NK=nokta((0,0,0),0,.012,(1,.86,.6))
# ---------- ana masa: kadran, çubuk, telefon, levha
CX,CY=0,-.10;H=.26;DISK=.006
silin('kadran',.27,DISK,(CX,CY,DISK/2),mat('kadran','#fbf3de',.6),ata=None,n=96)
boru('kh',[(CX+.262*cos(a),CY+.262*sin(a),DISK) for a in np.linspace(0,2*pi,97)[:-1]],.0022,mat('kirmp'),kapali=True);boru('kh2',[(CX+.17*cos(a),CY+.17*sin(a),DISK) for a in np.linspace(0,2*pi,97)[:-1]],.0009,murekkep,kapali=True)
def gsaat(u):  # u 0..1 gün: güneş doğudan batıya, arkamızdan
    a=rad(168-156*u);e=rad(38+20*sin(pi*u));return V((-cos(a)*cos(e),-sin(a)*cos(e),sin(e)))   # a: gölgenin açısı
for i in range(9):
    v=gsaat(i/8);a=math.atan2(-v.y,-v.x);yazi('ks',str(8+i),.044,(CX+.215*cos(a),CY+.215*sin(a),DISK+.0004),murekkep,don=(0,0,0),kal=.0002);boru('kc',[(CX+.17*cos(a),CY+.17*sin(a),DISK),(CX+.183*cos(a),CY+.183*sin(a),DISK)],.0014,murekkep)
silin('yuva',.013,.010,(CX,CY,DISK+.005),altin,pah=.001)
def cubuk(ad,h,r):
    o=bos(ad);silin('g',r,h*.88,(0,0,h*.44),cubuk_m,ata=o,pah=0,n=24);silin('u',r*1.02,h*.12,(0,0,h*.94),kuc,ata=o,pah=min(.001,r*.3),n=24);return o
CB=cubuk('CB',H,.0062)
LV=bos('LV');kutu('lv',(.30,.012,.085),(0,0,.0425),ahsap,.006,LV);yazi('lvy','GÖZLEMEVİ',.044,(0,-.0068,.0425),murekkep,ata=LV);kutu('lva',(.30,.05,.008),(0,.005,.004),koyuah,.003,LV)
TF=bos('TF',(.40,-.16,.012));TF.rotation_euler=(rad(58),0,-.10);kutu('tf',(.082,.166,.009),(0,.083,0),siyah,.0042,TF);kutu('tfe',(.075,.158,.0006),(0,.083,.0046),mat('tfek','#12365e',.3,isik=1.0),0,TF)
kutu('tfs',(.11,.05,.014),(.40,-.145,.007),ahsap,.003)
YD=(0,0,0)
TFY=[yazi('tf1','ARKADAŞ',.0190,(0,.138,.0052),mat('byz','#ffffff',.5,isik=1.0),'PatrickHand-Regular',don=YD,kal=.0001,ata=TF),yazi('tf2','800 km güney',.0110,(0,.120,.0052),mat('acks','#9fe0ff',.5,isik=.8),'Fredoka',don=YD,kal=.0001,ata=TF)]
TFB=silin('tfb',.0125,.0012,(0,.038,.0053),yesil,ata=TF,pah=0);TFG=kure('tfg',.020,(0,.084,.004),dunya,(1,1,.10),TF)
TFH=[boru('tfh',[(cos(a),sin(a),0) for a in np.linspace(0,2*pi,41)[:-1]],.06,yesil,TF,True) for _ in range(3)]
for o in TFH:o.location=(0,.038,.0055)
KU=bos('KU',(-.44,-.22,0));torna('kupa',[(0,.004),(.034,.004),(.040,.012),(.042,.09),(.040,.092),(.037,.088),(.035,.015),(0,.012)],(0,0,0),mat('kupa','#f0b429',.25),48,KU);silin('cay',.036,.002,(0,0,.075),mat('kahve','#4a2413',.1),ata=KU,pah=0);boru('kupak',[(-.040,0,.075),(-.066,0,.070),(-.068,0,.035),(-.040,0,.025)],.0055,mat('kupa'),KU,tip='NURBS')
DF=bos('DF',(-.42,.10,0));DF.rotation_euler=(0,0,.22);kutu('df',(.17,.23,.009),(0,0,.0045),mat('dfk','#2f7f8c',.6),.003,DF);kutu('dfs',(.155,.215,.003),(.004,0,.0100),mat('kagit','#fbf7ea',.9),.0005,DF);yazi('dfy','DENEY 02',.030,(.004,.078,.0117),murekkep,'Caveat',don=YD,kal=.0001,ata=DF);yazi('dfy2','dünyayı ölç!',.026,(0,.035,.0117),kirmizi,'Caveat',don=(0,0,.05),kal=.0001,ata=DF)
KD=kure('kd',.055,(0,0,0),dunya)                                   # küçük dünya
IP=boru('ip',[(0,0,0),(0,0,1)],.0014,mat('ipm','#d5281a',.5,isik=.4));GZ=boru('gz',[(0,0,0)]*8,.0024,turuncu);
def ucgen(b):
    v=[b.verts.new(p) for p in((0,0,0),(.0001,0,0),(.033,0,-H),(0,0,-H))];b.faces.new((v[0],v[3],v[2]))
UC=ekle('uc',bmm('uc',ucgen),mat('ucm','#ff8a1f',.5,saydam=.35,isik=.6),puruzsuz=False)
AY=boru('ay',[(0,0,0)]*14,.0022,turuncu)
# ---------- Dünya maketi (kavisi değişen yer)
R=.75;X0=-.30;DY=1.36;ZT=.47;h3=.09;SS=(0,.20,.58);SL,SR=-.075,.70;NK_=90
GHN=.2/tan(.2/R)                                                    # çubuk tepesinden yakın güneşe yükseklik
def yuz(s,k):
    kp=k/R
    if kp<1e-4:return X0+s,ZT,0.
    f=kp*s;return X0+sin(f)/kp,ZT-(1-cos(f))/kp,f
def yer_kur():
    ks=np.linspace(SL,SR,NK_);L=5;v=[(0,0,0)]*(NK_*L*2);f=[];mi=[]
    ix=lambda i,j,b:(i*L+j)*2+b
    for i in range(NK_-1):
        f.append((ix(i,0,0),ix(i+1,0,0),ix(i+1,0,1),ix(i,0,1)));mi.append(0)
        for j in range(L-1):
            f.append((ix(i,j,0),ix(i,j+1,0),ix(i+1,j+1,0),ix(i+1,j,0)));mi.append((0,1,1,2)[j]);f.append((ix(i,j,1),ix(i+1,j,1),ix(i+1,j+1,1),ix(i,j+1,1)));mi.append(1)
    for i in(0,NK_-1):
        for j in range(L-1):q=(ix(i,j,0),ix(i,j,1),ix(i,j+1,1),ix(i,j+1,0));f.append(q if i==0 else q[::-1]);mi.append((0,1,1,2)[j])
    me=bpy.data.meshes.new('yerk');me.from_pydata(v,[],f)
    for m in(cimen,toprak,kaya):me.materials.append(m)
    me.polygons.foreach_set('material_index',mi);return ekle('yerk',me,None,puruzsuz=False)
YR=yer_kur();_yk=[None]
def yer_yaz(k):
    if _yk[0]==round(k,4):return
    _yk[0]=round(k,4);c=[]
    for s in np.linspace(SL,SR,NK_):
        x,z,_=yuz(s,k);d=(0,.016,.05,.085,max(.09,z-TZ0-.012))
        for q in d:c+=[(x,DY-.12,z-q),(x,DY+.12,z-q)]
    YR.data.vertices.foreach_set('co',np.array(c).ravel());YR.data.update()
kutu('mkt',(.92,.32,.014),(-.01,DY,TZ0+.007),koyuah,.004);yazi('mkty','kavis abartılmıştır',.020,(-.01,DY-.161,TZ0+.007),mat('soluk','#f0dfbf',.7),'PatrickHand-Regular',kal=.0002)
MC=[cubuk(f'mc{i}',h3,.0042) for i in range(3)]
def evci(ad):return bos(ad)
def palmiye(ata,p,s=1,n=9):
    boru('gv',[V(p)+V((.02*s*u*u,0,.13*s*u)) for u in np.linspace(0,1,8)],.0055*s,ahsap,ata)
    def f(b):
        for i in range(n):
            a=2*pi*i/n;d=V((cos(a),sin(a),0));y=V((-sin(a),cos(a),0));L=.075*s;q=[]
            for u in np.linspace(0,1,6):c=V(p)+V((.02*s,0,.13*s))+d*L*u+V((0,0,s*(.035*u-.075*u*u)));w=.013*s*sin(pi*(.12+.85*u));q.append((b.verts.new(c-y*w),b.verts.new(c+V((0,0,.004*s))),b.verts.new(c+y*w)))
            for k in range(5):b.faces.new((q[k][0],q[k][1],q[k+1][1],q[k+1][0]));b.faces.new((q[k][1],q[k][2],q[k+1][2],q[k+1][1]))
    ekle('py',bmm('py',f),yaprak,ata=ata)
def ev(ata,p,m,s=1):
    kutu('ev',(.07*s,.05*s,.06*s),V(p)+V((0,0,.03*s)),m,.002,ata)
    def f(b):
        w,d,h=.042*s,.031*s,.034*s;v=[b.verts.new(V(p)+V(q)) for q in((-w,-d,.06*s),(w,-d,.06*s),(0,-d,.06*s+h),(-w,d,.06*s),(w,d,.06*s),(0,d,.06*s+h))]
        for q in((0,1,2),(4,3,5),(0,3,4,1),(1,4,5,2),(3,0,2,5)):b.faces.new([v[i] for i in q])
    ekle('cati',bmm('cati',f),saksi,ata=ata,puruzsuz=False);kutu('kp',(.014*s,.003,.028*s),V(p)+V((0,-.026*s,.014*s)),koyuah,.001,ata)
    for x in(-.022,.022):kutu('pn',(.012*s,.003,.014*s),V(p)+V((x*s,-.026*s,.036*s)),mat('pencam','#8fd0ee',.2),.001,ata)
EVD=[evci('E0'),evci('E1'),evci('E2')]
palmiye(EVD[0],(-.035,.05,0),1.0);ev(EVD[0],(.03,.07,0),mat('evs','#f2b25a',.7),.8);ev(EVD[1],(-.005,.07,0),mat('evm','#7fb7e0',.7),1.05)
kure('iglo',.042,(0,.06,.0),mat('kar','#f4f8fb',.6),(1,1,.9),EVD[2]);silin('iglok',.017,.05,(0,.03,.004),mat('kar'),ata=EVD[2],don=(pi/2,0,0));silin('iglod',.012,.052,(0,.029,.003),koyu,ata=EVD[2],don=(pi/2,0,0),pah=0);kutu('karz',(.13,.14,.003),(0,.03,.0),mat('kar'),.001,EVD[2])
GO=bos('GO');kure('go',.045,(0,0,0),mat('gunm','#ffb51f',.5,isik=2.6),ata=GO)
for i in range(12):
    a=2*pi*i/12;o=silin('gd',.011,.030,(.068*cos(a),0,.068*sin(a)),gsari,.0005,ata=GO,pah=0,n=16);o.rotation_euler=(0,pi/2-a,0)
for o in GO.children:o.visible_shadow=False
RAY=[boru(f'ry{i}',[(0,0,0),(0,0,1)],.0042,isin_m) for i in range(9)]
for o in RAY:o.visible_shadow=False
GM=[boru(f'gm{i}',[(0,0,0)]*10,.0024,m) for i,m in enumerate((turuncu,mavi))];KV=boru('kv',[(0,0,0)]*50,.0045,kirmizi)
for o in GM+[KV]:o.visible_shadow=False
def golge_s(s,k,yakin):                     # gölge ucunun yay konumu
    x,z,f=yuz(s,k)
    if yakin:return s+h3*s/GHN
    if k<1e-3:return s
    return R/k*math.asin(min(1,sin(f)+h3*sin(f)*k/R))
def golge_yaz(o,s,k,yakin,g=1,dy=-.0):
    e=golge_s(s,k,yakin);p=[]
    for u in np.linspace(0,g,10):x,z,_=yuz(s+(e-s)*u,k);p.append((x,DY-.045+dy,z+.002))
    goster(True,o);boru_yaz(o,p);return V(p[-1])
MY=DY-.045
def maket(t,k,acik=(1,1,0)):                # çubuk ve evleri yere yerleştir
    yer_yaz(k)
    for i,s in enumerate(SS):
        x,z,f=yuz(s,k);q=acik[i]
        for o,y in((MC[i],MY),(EVD[i],DY)):
            q=1 if (i<2 and o is EVD[i]) else acik[i]
            goster(q>.01,o);o.location=(x,y,z);o.rotation_euler=(0,f,0);o.scale=(q,)*3
# ---------- Mısır
EX=-1.02;EY=1.36;EH=.17;EG=bos('EG',(EX,EY,TZ0));wx=-.20
kutu('kb1',(.13,.34,EH),(-.335,0,EH/2),kum,.004,EG);kutu('kb2',(.55,.34,EH),(.125,0,EH/2),kum,.004,EG);kutu('kb3',(.12,.20,EH),(wx-.01,.07,EH/2),kum,.0,EG);kutu('kb4',(.12,.14,.02),(wx-.01,-.10,.01),tas,.0,EG);kutu('suy',(.115,.135,.012),(wx-.01,-.10,.026),su,.002,EG)
for i in range(5):
    for s in(-1,1):kutu('tgl',(.012,.13,.027),(wx-.01+s*.053,-.098,.045+i*.029),tas,.003,EG)
    kutu('tgl2',(.10,.012,.027),(wx-.01,-.036,.045+i*.029),tas,.003,EG)
torna('bilezik',[(.043,0),(.043,.038),(.064,.038),(.066,.0),(.043,0)],(wx-.01,-.098,EH-.002),tas,40,EG)
HZ=silin('hz',.030,1,(0,0,0),huzme,pah=0);HZ.visible_shadow=False;PAR=silin('par',.034,.002,(EX+wx-.01,EY-.10,TZ0+.034),isikli,pah=0)
palmiye(EG,(-.34,.05,EH),1.5);palmiye(EG,(.02,.13,EH),1.2);palmiye(EG,(-.37,-.10,EH),.9)
def kutuphane():
    o=bos('KT',(.24,.075,EH),EG)
    for i in range(3):kutu('bs',(.27-.02*i,.16-.02*i,.012),(0,0,.006+.012*i),tas,.002,o)
    kutu('arka',(.21,.05,.12),(0,.035,.096),mat('siva'),.002,o);kutu('kirs',(.235,.12,.016),(0,0,.164),tas,.002,o)
    for i in range(6):silin('stn',.0085,.12,(-.095+i*.038,-.04,.096),beyaz,.0075,o,20,0);kutu('sb',(.022,.022,.008),(-.095+i*.038,-.04,.152),tas,.001,o)
    def f(b):
        w,d,h=.122,.062,.05;v=[b.verts.new(q) for q in((-w,-d,.172),(w,-d,.172),(0,-d,.172+h),(-w,d,.172),(w,d,.172),(0,d,.172+h))]
        for q in((0,1,2),(4,3,5),(0,3,4,1),(1,4,5,2),(3,0,2,5)):b.faces.new([v[i] for i in q])
    ekle('aln',bmm('aln',f),saksi,ata=o,puruzsuz=False);yazi('kty','KÜTÜPHANE',.018,(0,-.0608,.164),murekkep,ata=o);return o
kutuphane()
def adam(ata,p,m,sakal=True,s=1):
    F=bos('F',p,ata);F.scale=(s,s,s);torna('govde',[(.034,0),(.036,.01),(.022,.06),(.015,.078),(0,.08)],(0,0,0),m,32,F);kure('bas',.0165,(0,0,.092),ten,ata=F)
    if sakal:kure('sakal',.0125,(0,-.010,.082),beyaz,(1,.75,1.25),F);kure('sac',.0172,(0,.004,.096),beyaz,(1,.95,.8),F)
    else:kure('sac',.0172,(0,.003,.097),koyuah,(1,1,.75),F)
    for q in(-1,1):kure('goz',.0022,(q*.006,-.0158,.095),siyah,ata=F,n=12);boru('kl',[(q*.012,0,.066),(q*.026,-.012,.05),(q*.020,-.026,.046)],.0052,m,F);kure('el_',.0055,(q*.020,-.028,.046),ten,ata=F,n=12)
    return F
ER=adam(EG,(.045,-.015,EH),mat('tog','#f2efe6',.85,doku='benek',renk2='#e2ddcf',olcek=9),True,1.15);boru('sr',[(.09,0,.62*0),(.10,0,0)],.001,kirmizi,ER) if 0 else silin('rulo',.007,.055,(0,-.032,.046),mat('kagit'),ata=ER,don=(0,pi/2,0),pah=0)
MCE=cubuk('MCE',.10,.0045);MCE.parent=EG;MCE.location=(-.055,-.10,EH)
OL=[adam(EG,(0,0,EH),mat('olc'+str(i),c,.8),False,.9) for i,c in enumerate(('#c8562f','#2f7f8c'))]
AD=[kutu('ayz',(.009,.005,.0012),(-.12+i*.022,-.135+.010*(i%2),EH+.0008),mat('ayzm','#9a6f3a',.9),.0005,EG) for i in range(21)]
# ---------- pasta
PX,PY=1.02,-.72;PR=.17;PH=.052
silin('ptab',.27,.03,(PX,PY,-.015),ahsap,n=64,pah=.006);silin('ptab2',.03,.70,(PX,PY,-.38),koyuah);silin('ptab3',.17,.03,(PX,PY,-.745),koyuah)
torna('ptabk',[(0,.003),(.17,.003),(.215,.014),(.219,.015),(.217,.011),(.17,0),(0,0)],(PX,PY,0),porselen,72)
kek=mat('kek','#e9b566',.85,doku='benek',renk2='#d99a4a',olcek=7,kabart=.4);kremam=mat('kremam','#fff5e2',.5)
def dilim(i,N=50):
    a0=-pi/2-pi/N+i*2*pi/N;g=.0016/PR;aa=[a0+g*.5,a0+pi/N,a0+2*pi/N-g*.5];me=bpy.data.meshes.new('dl');v=[];f=[];mi=[]
    zz=[.006,.024,.030,.048,PH+.002,PH+.008]
    pts=[(.004*cos(aa[1]),.004*sin(aa[1]))]+[(PR*cos(a),PR*sin(a)) for a in aa]
    for z in zz:
        for k,(x,y) in enumerate(pts):q=.994 if z==zz[-1] else 1;v.append((x*q,y*q,z))
    for l in range(5):
        for k in range(4):q=(k+1)%4;f.append((l*4+k,l*4+q,l*4+4+q,l*4+4+k));mi.append((0,1,0,1,2)[l])
    f.append((20,21,22,23));mi.append(2);f.append((3,2,1,0));mi.append(0)
    me.from_pydata(v,[],f)
    for m in(kek,kremam,dunya):me.materials.append(m)
    me.polygons.foreach_set('material_index',mi);return ekle('dl',me,None,(PX,PY,0),False)
DLM=[dilim(i) for i in range(50)]
HK=boru('hk',[(PX+(PR+.012)*cos(-pi/2+a),PY+(PR+.012)*sin(-pi/2+a),PH+.012) for a in np.linspace(0,2*pi,101)],.0032,turuncu);KUS=boru('kus',[(cos(a),sin(a),0) for a in np.linspace(0,2*pi,65)[:-1]],.045,kirmizi,kapali=True)
BD=kure('bd',.105,(PX,PY,.2),dunya,n=64)
# ---------- kara tahta
TY=.20;TZ=.60;TH=bos('TH',(BW,TY,TZ));kutu('th',(.03,1.30,.95),(.015,0,0),koyuah,.008,TH);kutu('thi',(.03,1.22,.87),(.019,0,0),tahta,.002,TH);kutu('thr',(.07,1.2,.02),(.05,0,-.485),koyuah,.004,TH)
for i,c in enumerate((tebesir,tebesir_s,tebesir_y)):silin('tbs',.008,.07,(.06,-.3+i*.1,-.467),c,ata=TH,don=(pi/2,0,.3*i))
def satir(ad,s,y,z,boy,m):return yazi(ad,s,boy,(.0355,y,z),m,'Caveat',don=(pi/2,0,pi/2),kal=.0003,hiza='LEFT',ata=TH)
T1=[('hata: %2 mi, %15 mi?',-.40,.30,.120,tebesir),('250 000 stadion',-.40,.14,.125,tebesir_s),('157 m ise: 39 250 km',-.40,-.05,.112,tebesir_y),('185 m ise: 46 250 km',-.40,-.20,.112,tebesir),('1 stadion = ? m',-.36,-.36,.135,tebesir_s)]
T1=[(satir(f'a{i}',*x),x[0]) for i,x in enumerate(T1)];ALTC=boru('altc',[(.036,-.36,-.43)]*3,.004,kirmizi,TH)
# ---------- deniz tepsisi
SX=1.10;SY=1.36;DN=bos('DN',(SX,SY,TZ0))
for s in(-1,1):kutu('tk',(.92,.02,.07),(0,s*.18,.035),koyuah,.004,DN);kutu('tk2',(.02,.36,.07),(s*.45,0,.035),koyuah,.004,DN)
NX_,NY_=90,36;xx,yy=np.meshgrid(np.linspace(-.44,.44,NX_),np.linspace(-.17,.17,NY_),indexing='ij');n_=np.arange(NX_*NY_).reshape(NX_,NY_);me=bpy.data.meshes.new('dnz');me.from_pydata(np.c_[xx.ravel(),yy.ravel(),0*xx.ravel()].tolist(),[],np.stack([n_[:-1,:-1],n_[1:,:-1],n_[1:,1:],n_[:-1,1:]],-1).reshape(-1,4).tolist());DNZ=ekle('dnz',me,deniz,ata=DN)
dz=lambda x,y,t:.056+.0045*np.sin(x*32-t*3.2+y*9)+.003*np.sin(x*19+y*34+t*2.3)
kure('avr',.13,(-.39,.03,.03),cimen,(1,1.0,.5),DN);ka=bos('ka',(-.375,.03,.088),DN)
for x,h in((-.028,.07),(.028,.07),(0,.10)):silin('kule',.015,h,(x,0,h/2),tas,ata=ka);silin('kulec',.019,.03,(x,0,h+.015),mat('kirmp'),.0004,ka,pah=0)
kutu('sur',(.06,.012,.04),(0,-.004,.02),tas,.002,ka)
AS=bos('AS',(.36,.03,.03),DN);kure('ass',.11,(0,0,0),kum,(1,1,.45),AS)
for i in range(3):kutu('pg',(.056-.012*i,.056-.012*i,.022),(0,0,.058+.034*i),mat('kirmp'),.002,AS);silin('pgc',.052-.011*i,.016,(0,0,.076+.034*i),koyu,.018-.004*i,AS,4,0,(0,0,pi/4))
AM=bos('AM',(.20,.03,-.07),DN);kure('amr',.125,(0,0,0),cimen,(1,1.1,.5),AM);palmiye(AM,(-.02,-.03,.055),1.0);palmiye(AM,(.05,.02,.05),1.25);kure('amt',.05,(.03,.07,.03),agac,(1.2,1,1.1),AM)
def gemi():
    o=bos('GM_',(0,0,0),DN)
    def f(b):
        r=[]
        for u in np.linspace(0,1,9):
            w=.024*sin(pi*min(1,.18+.82*(1-abs(2*u-1)**2.4)/1))**.7;x=-.055+.115*u;tz=.030+.018*(2*u-1)**2;r.append([b.verts.new(q) for q in((x,-w,tz),(x*.9,-w*.6,.004),(x*.9,w*.6,.004),(x,w,tz))])
        for a,c in zip(r,r[1:]):
            for j in range(3):b.faces.new((a[j],a[j+1],c[j+1],c[j]))
            b.faces.new((a[0],c[0],c[3],a[3]))
        b.faces.new(r[0][::-1]);b.faces.new(r[-1]);bmesh.ops.recalc_face_normals(b,faces=b.faces)
    ekle('gvd',bmm('gvd',f),koyuah,ata=o,puruzsuz=False)
    for x,h in((-.022,.085),(.020,.105)):
        silin('drk',.0022,h,(x,0,.03+h/2),ahsap,ata=o,pah=0,n=12)
        def y(b,x=x,h=h):
            g=[[b.verts.new((x+.004+.016*sin(pi*v)*cos((u-.5)*2.2),(u-.5)*.066*(1.1-.15*v),.045+v*(h-.03))) for v in np.linspace(0,1,7)] for u in np.linspace(0,1,9)]
            for i in range(8):
                for j in range(6):b.faces.new((g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]))
        ekle('ylk',bmm('ylk',y),mat('yelken','#fdf6e6',.8),ata=o)
        kutu('hac',(.0015,.030,.007),(x+.022,0,.045+(h-.03)*.5),mat('kirmp'),0,o);kutu('hac2',(.0015,.007,.030),(x+.022,0,.045+(h-.03)*.5),mat('kirmp'),0,o)
    return o
GE=gemi()
# ---------- kamera planı
A0=((.05,-1.02,.40),(.0,.05,.14))
KAM_=[
 (0,*A0,(.02,-.90,.36),(.0,.05,.14),35,0),
 (B('s01_1')-.12,(-.12,-1.12,.38),(-.06,.10,.17),(-.08,-1.04,.35),(-.06,.10,.18),35,0),
 (B('s02_0')-.15,(.10,-.74,.60),(0,-.05,.05),(-.06,-.70,.62),(0,-.05,.05),35,.1),
 (B('s02_1')-.12,(.0,-.90,.30),(0,-.05,.18),(.03,-.84,.29),(0,-.05,.19),35,0),
 (B('s03_0')-.2,(.33,-.62,.24),(.40,-.14,.085),(.36,-.53,.20),(.40,-.14,.085),35,0),
 (B('s03_1')-.15,(-.10,.12,.76),(-.10,DY,.47),(-.12,.20,.74),(-.12,DY,.48),35,.1),
 (B('s03_2')-.1,(.02,-.02,.70),(-.06,DY,.56),(-.04,.10,.72),(-.08,DY,.57),35,0),
 (B('s04_0')-.15,(-.31,.86,.66),(X0+.01,DY,.52),(-.30,.90,.63),(X0+.01,DY,.515),35,0),
 (B('s04_1')-.12,(-.16,.82,.64),(-.07,DY-.02,.49),(-.12,.93,.60),(-.075,DY-.03,.475),35,0),
 (B('s05_0')-.2,(-.12,.10,.50),(-.12,DY,.62),(-.12,.02,.42),(-.12,DY,.92),32,0),
 (B('s05_1')-.1,(-.20,-.04,.62),(-.03,DY,.60),(-.02,-.02,.66),(-.03,DY,.56),33,0),
 (B('s06_0')-.15,(.10,.10,.70),(-.02,DY,.52),(.02,.16,.66),(-.04,DY,.49),33,0),
 (B('s07_0')-.2,(EX+.18,.42,.62),(EX+.12,EY,.42),(EX+.12,.62,.54),(EX+.12,EY,.41),35,.1),
 (B('s07_1')+.85,(EX-.05,.52,.60),(EX-.15,EY,.36),(EX-.17,.78,.42),(EX-.20,EY,.31),35,0),
 (B('s08_0')-.15,(EX+.10,.78,.58),(EX+.0,EY-.08,.38),(EX+.05,.88,.52),(EX-.01,EY-.09,.37),35,0),
 (B('s08_1')-.12,(EX+.22,.42,.52),(EX+.07,EY-.1,.40),(EX+.10,.42,.50),(EX+.07,EY-.1,.40),35,0),
 (B('s09_0')-.2,(-.10,-.68,.26),(.02,-.10,.13),(.02,-.60,.22),(.018,-.10,.13),35,.15),
 (B('s09_2')-.1,(.06,-.50,.25),(.022,-.10,.15),(.04,-.46,.24),(.022,-.10,.15),35,0),
 (B('s10_0')-.2,(PX-.05,-1.30,.52),(PX,PY,.05),(PX+.02,-1.24,.50),(PX,PY,.05),35,.1),
 (B('s10_1')-.1,(PX+.10,-1.18,.30),(PX,PY-.08,.05),(PX+.04,-1.14,.27),(PX,PY-.09,.045),35,0),
 (B('s11_1')-.12,(PX,-1.36,.44),(PX,PY,.10),(PX,-1.30,.44),(PX,PY,.13),35,0),
 (B('s12_0')-.2,(-.22,.12,.66),(BW,.18,.66),(-.30,.17,.64),(BW,.19,.62),33,.25),
 (B('s12_1')-.1,(-.34,.19,.55),(BW,.165,.48),(-.42,.17,.52),(BW,.165,.46),33,0),
 (B('s13_0')-.2,(SX-.12,.34,.56),(SX-.10,SY,.35),(SX-.02,.34,.52),(SX+.0,SY,.35),35,.1),
 (B('s13_1')-.1,(SX+.10,.36,.50),(SX+.15,SY,.34),(SX+.14,.44,.46),(SX+.17,SY,.33),35,0),
 (B('s14_0')-.2,(-.08,.0,.66),(-.10,DY,.60),(-.14,-.16,.70),(-.11,DY,.80),33,.1),
 (B('s14_0')+3.4,(-.12,-.14,.72),(-.10,DY,.78),(-.09,-.06,.72),(-.09,DY,.76),33,0),
 (B('s15_0')-.12,(-.12,.30,.70),(-.12,DY,.50),(-.09,.40,.66),(-.10,DY,.47),35,0),
 (B('s15_1')-.12,(.10,.26,.72),(.20,DY,.50),(.16,.30,.66),(.20,DY,.42),35,0),
 (B('s15_2')-.15,(.10,.52,.60),(.14,DY,.36),(.20,.62,.52),(.17,DY,.33),35,0),
 (B('s16_0')-.2,(.34,-.58,.22),(.40,-.14,.085),(.38,-.50,.19),(.40,-.14,.085),35,.1),
 (B('s17_0')-.2,(.40,.42,.62),(.13,DY,.47),(.36,.50,.58),(.15,DY,.43),35,.1),
 (B('s18_0')-.2,(.31,-.60,.25),(.40,-.14,.105),(.34,-.52,.22),(.40,-.14,.105),35,.1),
 (B('s19_0')-.2,(.05,-.06,.66),(.03,DY,.46),(.04,.06,.64),(.03,DY,.45),35,.1),
 (B('s19_1')-.15,(.07,-.90,.34),(.0,.0,.24),(.0,-.98,.36),(.0,.02,.24),35,.1)]
kamera_plan(KAM_,SON)
TFC=yazi('tf3','94 cm',.030,(0,.062,.0052),mat('byz'),'PatrickHand-Regular',don=YD,kal=.0001,ata=TF)
GIZ=[TFC,EL,CB,LV,KD,IP,GZ,UC,AY,GO,*RAY,*GM,KV,HZ,PAR,MCE,*OL,*AD,HK,KUS,BD,CARPI,TIK,ALTC,AM,AS,*TFH]
KOY=1.15;TUT=lambda p:V(p)+V((0,0,.17))
SU_=(-.62,.72,-.30);AV_=(-.2,.3,-.92)
def titre(t,t0,g=.1):return g*sin((t-t0)*18)*math.exp(-(t-t0)*5) if t>t0 else 0
def yazdir(o,s,a,b,t):
    n=int(round(len(s)*lin(a,b,t)));goster(n>0,o)
    if n and o.data.body!=s[:n]:o.data.body=s[:n]
def kur(t):                                  # bölüm sonu (s17, s19_0) maket sahnesini aynı kurallarla, zamanı eşleyerek kullanır
    kamera_yaz(t);g=t;gec=B('s15_2')-.1;a,b,c=B('s17_0'),B('s17_1'),B('s18_0')
    if a-.05<t<c-.02:
        u=gec-.02-B('s15_1');t=B('s15_1')+min(u,.35+(g-a)*.62) if g<b-.05 else min(B('s16_0')-.15,gec+.02+(g-b+.05))
    elif B('s19_0')-.02<=t<B('s19_1')+.02:t=B('s16_0')-.15
    kur_(t,g)
def kur_(t,G):
    uc=G>B('s17_0')-.05;ke=B('s19_1')+.02
    for o in GIZ:goster(False,o)
    for o in YZ.values():goster(False,o)
    gun(VAR);NK.data.energy=0;bg.inputs[1].default_value=.75
    H0=V((CX,CY,DISK))
    # --- A: çubuğu dik
    bas=lambda q:rota(q,(0,(.055,-.36,.13)),(KOY-.25,H0+V((0,0,.05))),(KOY,H0))
    if t<KOY+1.1:
        p=bas(t);h=TUT(p) if t<KOY+.12 else rota(t,(KOY+.12,TUT(H0)),(KOY+.75,(.50,-.62,.34)))
        goster(True,CB);CB.location=p;CB.rotation_euler=(0,.35*(1-yum(.2,KOY-.2,t)),0)
        M=Matrix.Rotation(CB.rotation_euler.y,3,'Y')
        if t<KOY+.12:h=p+M@V((0,0,.17))
        el(h,SU_,AV_,'tut')
    elif not B('s16_0')-.1<t or t>=ke:goster(True,CB);CB.location=H0;CB.rotation_euler=(0,0,0)
    if B('s01_1')-.05<t<B('s02_0')-.05:
        goster(True,LV);LV.location=(-.10,.20,.0+.6*(1-yum(B('s01_1')-.05,B('s01_1')+.28,t))**2);LV.rotation_euler=(titre(t,B('s01_1')+.25),0,.06)
    # --- B: saat
    if B('s02_0')-.2<t<B('s02_1')-.0:gun(gsaat(yum(B('s02_0')-.0,S('s02_0')+.0,t)));u=yum(B('s02_0'),S('s02_0'),t);d=8*60+8*60*u;havada('st',f'{int(d//60):02d}:{int(d%60)//10*10:02d}',(0,.25,.20),.085,beyaz,yay(B('s02_0')-.05,t))
    elif B('s02_1')-.0<=t<B('s03_0')-.0:
        gun(gsaat(1));k=yay(B('s02_1')-.05,t);goster(True,KD);KD.location=(.115,-.02,.24);KD.scale=(k,)*3;KD.rotation_euler=(.3,0,t*1.2);havada('sr','?',(.115,-.085,.245),.095,beyaz,yay(B('s02_1')+.2,t))
        if t>B('s02_1')+.65:simge_koy(CARPI,(.115,-.12,.235),yay(B('s02_1')+.65,t),1.15)
    # --- C: telefon
    son=t>40;TFY[0].data.body='3. ÇUBUK' if son else 'ARKADAŞ';TFY[1].data.body='4 000 km kuzey' if son else '800 km güney'
    b0=B('s16_0') if son else B('s03_0');TFG.rotation_euler=(0,0,t*.8)
    if b0-.25<t<(S('s16_1')+.6 if son else B('s03_1')):
        M=TF.matrix_world if 0 else Matrix.Translation(TF.location)@TF.rotation_euler.to_matrix().to_4x4();q=M@V((0,.038,.007));nn=(M.to_3x3()@V((0,0,1)));u=b0+.15
        el(rota(t,(u-.2,q+V((.16,-.24,.03))),(u+.35,q+nn*.02),(u+.47,q),(u+.62,q+nn*.02),(u+1.3,q+V((.18,-.26,.02)))),(-.38,.88,-.05),(-.15,-.1,-1),'isaret')
        for i,o in enumerate(TFH):
            f=((t-u-.47)*1.3-i/3)
            if f>0:f%=1;goster(True,o);r=.014+.030*f;o.scale=(r,r,r*.6*(1-f)+.001)
        TFB.scale=(1.15,1.15,1) if abs(t-u-.5)<.09 else (1,1,1)
    cev=t>B('s18_0')-.2 and t<ke;goster(not cev,TFG,TFB)
    if cev:
        k_=yay(B('s18_0')+.85,t)*(1+.25*yay(B('s18_1')+.05,t));TFC.scale=(max(k_,.001),)*3;goster(k_>.01,TFC)
        if t>B('s18_1')-.05:simge_koy(TIK,(.462,-.15,.115),yay(B('s18_1')+.75,t),.5)
    if t>=ke:
        k_=yay(ke+.1,t,.45);p=V((CX,CY,H+.085));goster(True,BD,KUS);BD.location=p;BD.scale=(.62*k_,)*3;BD.rotation_euler=(.2,0,t*.9);KUS.location=p;KUS.rotation_euler=(.2,0,0);KUS.scale=(.068*k_,)*3
        havada('son','40 000 km',(CX,CY-.02,H+.205),.056,kirmizi,yay(ke+1.0,t))
    # --- D: maket
    k=1.;ac=(1,1,0);a3=B('s03_1')
    if t<a3+2:ac=(yay(a3+.30,t),1,0)
    s5,s6=B('s05_2'),B('s06_1');k=1-yum(s5-.05,s5+.55,t)+yum(s6-.05,s6+.5,t)
    s14,s15=B('s14_0'),B('s15_1');gec=B('s15_2')-.1
    if t>s14-.3:k=1-yum(s14+.75,s14+1.35,t)+yum(gec,gec+.5,t);ac=(1,1,yay(s15+.2,t))
    maket(t,k,ac)
    if a3-.2<t<B('s07_0')-.1 or s14-.3<t<B('s16_0')-.1:
        fx,fz,_=yuz(0,k);yx=(0,0,1);gun(yx,4.0);SUNZ=ZT+h3+GHN
        if a3-.2<t<B('s05_1')+.2:
            u=yum(B('s03_2')-.1,B('s03_2')+1.3,t);p=V((X0-.42*(1-u)**1.0+.0,DY,ZT+.33-.12*(1-u)))
            if t<B('s03_2')+1.35:gun((-.9*(1-u),-.25*(1-u),1))
            ba=yay(B('s03_2')-.15,t)
            if t>B('s05_0')-.05:
                w=lin(B('s05_0')-.05,B('s05_0')+1.15,t);p=p+V((.12*w+1.0*w**3,14*w**3,1.0*w+5.0*w**3));ba*=1+4.5*w**3
            if ba:goster(True,GO);GO.location=p;GO.scale=(ba,)*3;GO.rotation_euler=(0,t*.6,0)
        if B('s04_0')+.1<t<B('s04_1')-.05:simge_koy(TIK,(X0+.055,MY-.02,ZT+.07),yay(B('s04_0')+.55,t),.42);
        if B('s04_1')+.1<t<B('s05_0'):
            e=golge_yaz(GM[0],SS[1],1,False,yum(B('s04_1')+.35,B('s04_1')+.9,t))
            if t>B('s04_2')-.05:havada('kc','kaçak gölge',(-.075,MY-.09,ZT-.045),.033,beyaz,yay(B('s04_2')-.03,t))
        # paralel ışınlar
        if B('s05_1')-.1<t<B('s07_0')-.1 or (t>gec+.35 and t<B('s16_0')-.1):
            a=B('s05_1')-.05 if t<40 else gec+.35
            for i,o in enumerate(RAY):
                g=yum(a+.05*i,a+.05*i+.5,t)
                if g>.01:
                    x=X0-.05+.078*i;kp=max(1e-4,k/R);q=(x-X0)*kp;z=ZT-(1-math.sqrt(max(0,1-q*q)))/kp;goster(True,o);boru_yaz(o,[(x,MY+.10 if 0 else DY+.11,1.35),(x,DY+.11,1.35-(1.35-z)*g)])
        if s5-.05<t<B('s06_0'):havada('dz','düz',(.10,MY-.09,.36),.075,beyaz,yay(s5+.1,t))
        if s5+1.0<t<B('s06_0')-.05:simge_koy(CARPI,(.27,MY-.09,.37),yay(s5+1.0,t),.75)
        if s6-.05<t<B('s07_0')-.1:
            g=yum(s6+.1,s6+.7,t);ps=[yuz(SL+(SR-SL)*g*u,k) for u in np.linspace(0,1,50)];goster(True,KV);boru_yaz(KV,[(x,DY-.122,z+.001) for x,z,_ in ps]);simge_koy(TIK,(.02,MY-.10,.33),yay(s6+.55,t),.9)
        # yakın güneş
        if s14-.3<t<gec+.05:
            i=yum(s14+1.3,s14+2.3,t);bg.inputs[1].default_value=.75-.35*i;gun((0,0,1),4*(1-i));P=V((X0,MY,SUNZ+1.2*(1-i)));NK.location=P;NK.data.energy=24*i
            goster(i>0,GO);GO.location=P;GO.scale=(1,)*3;GO.rotation_euler=(0,t*.6,0)
            if s14+2.4<t<s15-.1:havada('km6','≈ 6 300 km',(X0+.32,MY,SUNZ-.02),.078,kirmizi,yay(s14+2.4,t))
            if t>s14+2.6:
                for j,s in enumerate(SS):
                    a=(s14+2.6+.2*j) if j<2 else s15+.55;g=yum(a,a+.45,t)
                    if g>.01:
                        e=V((X0+golge_s(s,0,True),MY,ZT));goster(True,RAY[j]);boru_yaz(RAY[j],[P,P.lerp(e,g)])
            if t>s14+3.3:golge_yaz(GM[0],SS[1],0,True,yum(s14+3.3,s14+3.9,t))
            if s14+4.2<t<s15-.1:havada('esit','aynı gölge',(-.05,MY-.09,.385),.052,beyaz,yay(s14+4.2,t))
            if B('s15_0')-.05<t<B('s15_0')+1.45:simge_koy(TIK,(.105,MY-.09,.385),yay(B('s15_0')+.5,t),.62)
            elif B('s15_0')+1.45<=t<s15-.1:simge_koy(CARPI,(.105,MY-.09,.385),yay(B('s15_0')+1.5,t),.62)
            if t>s15+.9:golge_yaz(GM[1],SS[2],0,True,yum(s15+.9,s15+1.3,t));havada('dz2','düz: 76 cm' if uc else 'düz',(.22,MY-.09,.38) if not uc else (.16,MY-.17,.40),.06 if not uc else .050,beyaz,yay(s15+1.0,t))
        if t>=gec+.05 and t<B('s16_0')-.1 and t>40:
            if t>gec+.5:
                g=yum(gec+.5,gec+.95,t);golge_yaz(GM[0],SS[2],1,False,g);x,z,f=yuz(SS[2],1);e=SS[2]+h3*SS[2]/GHN;ps=[yuz(SS[2]+(e-SS[2])*u,1) for u in np.linspace(0,1,10)]
                goster(True,GM[1]);boru_yaz(GM[1],[(x,MY-.022,z+.002) for x,z,_ in ps]);havada('yv','yuvarlak: 94 cm' if uc else 'yuvarlak',(.075,MY-.09,.305) if not uc else ((.105,MY-.17,.31) if G<B('s19_0')-.1 else (.0,MY-.10,.325)),.050 if not uc else (.036 if G<B('s19_0')-.1 else .050),beyaz,yay(gec+.6,t))
                if not uc or G>B('s19_0')-.1:simge_koy(TIK,(.075,MY-.09,.225) if not uc else (-.01,MY-.10,.245),yay(gec+1.0,t) if not uc else yay(B('s19_0')+.7,G),.7)
    # --- E: Mısır
    if B('s07_0')-.3<t<B('s09_0'):
        gun((-.30,-.35,1));goster(True,MCE);wp=V((EX+wx-.01,EY-.10,TZ0+.034))
        a=B('s07_1')+1.5
        if t>B('s07_1')+.85:gun((0,0,1))
        if a<t<B('s08_0')-.05:
            g=yum(a,a+.6,t);L=.95*g;goster(True,HZ);HZ.location=wp+V((0,0,.95-L/2));HZ.scale=(1,1,L)
            if g>.97:goster(True,PAR)
        if B('s08_0')-.2<=t<B('s08_1')-.05:
            gun((-.42,.0,1));e=V((EX-.055,EY-.10,TZ0+EH+.002));g=yum(B('s08_0')+.7,B('s08_0')+1.1,t)
            if g>.01:goster(True,GM[0]);boru_yaz(GM[0],[e+V((.042*g*u,0,0)) for u in np.linspace(0,1,10)])
            if g>.5:goster(True,IP);boru_yaz(IP,[e+V((.042,0,0)),e+V((0,0,.10))])
        if t>=B('s08_1')-.1:
            gun(VAR);u=lin(B('s08_1')-.1,S('s08_1')+.25,t)
            for i,o in enumerate(OL):x=-.10+.42*u-.065*i;goster(True,o);w=u*30+i*1.5;o.location=(x,-.13,EH+.006*abs(sin(w)));o.rotation_euler=(0,.10*sin(w),.9)
            goster(False,MCE)
            for i,o in enumerate(AD):goster(-.12+i*.022<-.11+.42*u-.09,o)
            n=int(5000*yum(0,.92,u));havada('adm',f'{n:,}'.replace(',',' ')+' stadion',(EX+.09,EY-.15,.565),.048,kirmizi,yay(B('s08_1')-.0,t))
    ER.rotation_euler=(0,0,-.35+.12*sin(t*2.1));ER.location.z=EH
    # --- F: ölçüm
    if B('s09_0')-.2<t<B('s10_0')-.02:
        A=rad(7.2);gun((-sin(A),0,cos(A)),4.0);w=H*tan(A);e=H0+V((w,-.0,.0015));T_=H0+V((0,0,H));u=B('s09_1')
        g=yum(B('s09_0')+.2,B('s09_0')+.7,t);goster(g>.01,GZ);boru_yaz(GZ,[H0+V((w*g*v,-.007,.0015)) for v in np.linspace(0,1,8)])
        g=yum(u+.75,u+1.55,t);uc=e.lerp(T_,g)
        if t>u+.2:goster(True,IP);boru_yaz(IP,[e,uc+V((0,0,.0001))])
        if u-.35<t<B('s09_2')+.35:el(rota(t,(u-.35,(.34,-.52,.16)),(u+.25,e+V((.004,-.004,.004)))) if t<u+.75 else (uc+V((.004,-.004,.004)) if t<u+1.6 else rota(t,(u+1.6,T_+V((.004,-.004,.004))),(u+2.2,(.40,-.60,.42)))),SU_,AV_,'tut')
        if t>B('s09_2')-.05:
            k_=yum(B('s09_2')-.05,B('s09_2')+.3,t);goster(True,UC,AY);UC.location=T_+V((0,-.001,0));UC.scale=(k_,1,1);r=.16;boru_yaz(AY,[T_+V((r*sin(A*k_*v),-.003,-r*cos(A*k_*v))) for v in np.linspace(0,1,14)])
            havada('y7','7,2°',(.080,-.11,.135),.044,kirmizi,yay(B('s09_2')+.35,t))
    # --- G: pasta
    if B('s10_0')-.3<t<B('s12_0'):
        gun((-.35,-.45,1));u=B('s10_0');g=yum(u+.0,u+.75,t);a1=B('s11_1')
        cek=yum(u+.95,u+1.5,t)*(1-yum(a1-.15,a1+.15,t))
        sayi=1+49*yum(a1+.05,B('s11_2')+.35,t)
        for i,o in enumerate(DLM):
            z=0;y=0
            if i==0:y=-.085*cek;z=.012*cek
            if t>a1:q=sayi-i;z+=.022*math.exp(-((q-1)/2.5)**2) if t<B('s11_2')+.8 else 0
            o.location=(PX,PY+y,z)
        if t<a1-.1:
            goster(g>.01,HK);HK.data.bevel_factor_end=g;HK.data.bevel_factor_start=0
            if t<u+1.0:havada('p360','360°',(PX,PY,.13),.075,kirmizi,yay(u+.1,t))
            else:havada('p50','1 / 50',(PX,PY+.02,.115),.062,kirmizi,yay(u+1.0,t)) if t<B('s11_0')-.05 else havada('p8','800 km',(PX,PY-.10,.125),.062,kirmizi,yay(B('s11_0'),t))
        else:
            n=int(round(sayi))*800;son_=t>B('s11_3')-.1
            havada('pk',f'{n:,}'.replace(',',' ')+' km',(PX,PY-.12,.115 if not son_ else .085),.062,kirmizi,1)
            if son_:
                k_=yay(B('s11_3')-.1,t,.45);goster(True,BD,KUS);BD.location=(PX,PY,.215);BD.scale=(k_,)*3;BD.rotation_euler=(.2,0,t*.9);KUS.location=(PX,PY,.215);KUS.rotation_euler=(.2,.0,0);KUS.scale=(.1085*k_,)*3
    # --- H: tahta
    b12=B('s12_0')
    for i,(o,s) in enumerate(T1):
        a,b=[(b12-.1,b12+.9),(b12+1.0,b12+1.6),(b12+1.7,b12+2.4),(b12+2.4,b12+3.0),(B('s12_1')+.1,B('s12_1')+1.0)][i];yazdir(o,s,a,b,t)
    if B('s12_1')+1.0<t<B('s13_0'):
        g=yum(B('s12_1')+1.0,B('s12_1')+1.4,t);goster(True,ALTC);boru_yaz(ALTC,[(.036,-.36,-.435),(.036,-.36+.38*g,-.428),(.036,-.36+.76*g,-.437)])
    # --- I: deniz
    if B('s13_0')-.3<t<B('s14_0'):
        u=t-B('s13_0');gun(VAR);v=np.c_[xx.ravel(),yy.ravel(),dz(xx,yy,t).ravel()];DNZ.data.vertices.foreach_set('co',v.ravel());DNZ.data.update();a=B('s13_1');car=a+1.35
        x=-.22+.29*lin(0,car-B('s13_0'),u)**1.0+(-.012*math.exp(-(t-car)*4)*sin((t-car)*16) if t>car else 0);y=-.045;z=float(dz(x,y,t))-.056+.050
        GE.location=(x,y,z);GE.rotation_euler=(.06*sin(t*2.1),-.05*cos(t*2.6)-(.22*math.exp(-(t-car)*4) if t>car else 0),0)
        yk=yum(car-.35,car+.10,t);goster(True,AM);AM.location=(.21,.0,-.13+.165*yk);goster(yk>.01,AM)
        ku=yum(car-.45,car+.05,t);goster(ku<.98,AS);AS.location=(.31+.09*ku,.03,.03);AS.scale=(1-ku+.001,)*3
        if ku<.4:havada('asy','ASYA',(SX+.30,SY-.05,.405),.050,kirmizi,yay(B('s13_0')+.6,t))
        if t>car:havada('amr','AMERİKA',(SX+.19,SY-.05,.425),.052,yesil,yay(car,t))
        if u<a-B('s13_0')-.1:k_=yay(B('s13_0')+.25,t);goster(True,KD);KD.location=(SX-.10,SY,.50);KD.scale=(.95*k_,)*3;KD.rotation_euler=(.3,0,t);havada('kc2','28 800 km',(SX-.10,SY-.06,.415),.056,kirmizi,yay(B('s13_0')+.45,t))
if __name__=='__main__':
    a=sys.argv;cik=a[1];gen=int(a[2]);orn=int(a[3]);kar_=a[4:]
    os.makedirs(cik,exist_ok=True);render_ayar(gen,gen*16//9,orn)
    if kar_[0]=='dilim':i,n=int(kar_[1]),int(kar_[2]);fr=list(range((int(kar_[3]) if len(kar_)>3 else 0)+i,int(SON*FPS+.999),n))
    else:fr=[int(round(float(x)*FPS)) for x in kar_]
    import time
    for f in fr:
        y=f'{cik}/{f:04d}.jpg'
        if os.path.exists(y):continue
        T=time.time();kur(f/FPS);SC.render.filepath=y;bpy.ops.render.render(write_still=True);print('kare',f,round(time.time()-T,1),flush=True)
