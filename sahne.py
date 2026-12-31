# Deney 03: Cavendish'in burulma terazisi. Tek sürekli atölye; kur(t) bütün sahneyi t anına getirir.
from ortak import *
Z=json.load(open(YOL+'/zaman.json'));SON=Z['son'];B=lambda k:Z[k][0];S=lambda k:Z[k][1]
rad=math.radians;BW=-1.75;TZ0=.15;NY=1.75
# ---------- malzeme
kursun=mat('kursun','#7d8794',.42,.75,doku='benek',renk2='#626b77',olcek=3,kabart=.15);kursun2=mat('kursun2','#97a2b0',.35,.8);tel_m=mat('tel','#d8b25a',.25,1);tas=mat('tas','#a79c8c',.85,doku='benek',renk2='#7f7466',olcek=5,kabart=.5)
suk=mat('suk','#3fa9e8',.08,saydam=.55);kabuk=mat('kabuk','#8a5a38',.8);manto=mat('manto','#e0662a',.7,isik=.25);cekd=mat('cekd','#ff9d1e',.5,isik=1.1);cekic=mat('cekic','#ffe06a',.5,isik=2.2);sicak=mat('sicak','#ff5a1f',.5,isik=1.2)
def dunya_m():
    m=mat('dunya','#5fae4a',.45);n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];tc=n.new('ShaderNodeTexCoord');z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=2.4;z.inputs['Detail'].default_value=4
    c=n.new('ShaderNodeValToRGB');c.color_ramp.interpolation='CONSTANT';c.color_ramp.elements[0].color=ren('#2f8fd0');c.color_ramp.elements[1].color=ren('#6dbb52');c.color_ramp.elements[1].position=.52
    l.new(tc.outputs['Object'],z.inputs[0]);l.new(z.outputs[0],c.inputs[0]);l.new(c.outputs[0],b.inputs['Base Color']);return m
dunya=dunya_m()
# ---------- atölye
kutu('masa',(1.36,.92,.035),(0,.02,-.0175),masa_m,.012);kutu('masa_kenar',(1.34,.90,.05),(0,.02,-.06),ahsap,.006)
for x in(-.6,.6):
    for y in(-.36,.40):silin('ayak',.028,.68,(x,y,-.42),ahsap,.02)
kutu('zemin',(7,7,.05),(.5,0,-.785),yer,0)
kutu('tezgah',(4.4,.62,.04),(.4,NY-.30,.13),ahsap,.008);kutu('tezgah_g',(4.36,.56,.86),(.4,NY-.27,-.33),mat('siva','#f1e2c6',.85,doku='benek',renk2='#e6d3b0',olcek=4,kabart=.3),.01)
for i in range(7):kutu('kare',(.52,.012,.52),(-1.5+i*.66,NY-.556,-.36),mat('karom'+str(i%3),['#2f8f8b','#e2a63c','#d9663f'][i%3],.35),.006)
kutu('bati',(.1,7,3.2),(BW-.05,0,.8),duvar,0).visible_shadow=False;kutu('supurgelik',(.03,7,.12),(BW+.012,0,-.70),beyaz,.005)
for n,s,p in(('ka',(4.6,.10,.30),(.4,NY+.05,.30)),('kb',(4.6,.10,.9),(.4,NY+.05,1.95)),('kc',(.55,.10,1.2),(-1.5,NY+.05,.95)),('kd',(.6,.10,1.2),(2.35,NY+.05,.95))):kutu(n,s,p,mat('duvar2','#ebd7b0',.9),0).visible_shadow=False
for x in(-1.22,-.10,1.0,2.05):kutu('pd',(.035,.05,1.05),(x,NY-.01,.97),beyaz,.004).visible_shadow=False
for z in(.46,.98,1.49):kutu('py',(3.3,.05,.035),(.415,NY-.01,z),beyaz,.004).visible_shadow=False
gok=mat('gok2','#7fc4f0',1,isik=1.0);kutu('gokp',(120,.1,110),(0,42,30),gok,0);bl=mat('bulut','#ffffff',1,isik=1.5)
for x,z,s in((-9,13,1.1),(6,15.5,1.5),(13,11,1),(-2,9.5,.9)):
    for dx,dz,r in((0,0,1),(1.1,-.1,.75),(-1.1,-.15,.7),(.5,.5,.7)):kure('bulut',r*s,(x+dx*s,40,z+dz*s),bl,(1.2,.3,.8))
bina(-6.5,20,4.5,8.6,bn[1]);bina(-1.2,22,5,7.2,bn[0]);bina(3.8,24,3.6,8.4,bn[2]);bina(-11.5,24,5,10,bn[3]);bina(8.6,22,4,7.0,bn[3]);bina(14,24,5,9,bn[1])
for i in range(11):calik(-8+i*1.6,11+rn.uniform(-1,1),-1.6+rn.uniform(-.25,.3),1.15)
bitki(-1.55,.98,-.76,3.0,50);bitki(2.35,NY-.2,.15,1.1)
# askı kirişi
SOLD=[];CX,CY=0,.05;TU=1.30;RZ=.46;RL=.36;AZ=.37
kutu('kiris',(1.9,.09,.09),(0,CY,TU+.055),ahsap,.008)
for s in(-1,1):d_=kutu('direk',(.07,.07,2.1),(s*.90,CY,.32),ahsap,.006);q_=kutu('pay',(.06,.05,.26),(s*.80,CY,TU-.04),koyuah,.005);q_.rotation_euler=(0,s*pi/4,0);SOLD+=[d_,q_] if s<0 else []
silin('kanca0',.022,.02,(CX,CY,TU),altin);
# ---------- ışık
VAR=Euler((rad(40),rad(24),0)).to_matrix()@V((0,0,1));GUN=gunes((0,0,0),3.8,.03,(1,.93,.80));GUN.rotation_mode='QUATERNION';GUN.rotation_quaternion=VAR.to_track_quat('Z','Y')
IC=nokta((0,0,0),0,.02,(1,.8,.5))
# ---------- burulma terazisi
TEL=boru('tel',[(CX,CY,TU),(CX,CY,RZ)],.0042,tel_m)
RB=bos('RB',(CX,CY,RZ));kutu('cb',(2*RL+.03,.016,.016),(0,0,0),ahsap,.003,RB);silin('gob',.016,.03,(0,0,.004),altin,ata=RB,pah=.002)
for s in(-1,1):kutu('uc',(.012,.020,.020),(s*(RL+.016),0,0),kirmizi,.003,RB)
SB=[]
for s in(1,-1):
    o=bos('sb',(s*RL,0,0),RB);silin('ip',.0012,RZ-AZ,(0,0,-(RZ-AZ)/2),siyah,ata=o,pah=0,n=12);kure('kt',.031,(0,0,-(RZ-AZ)),kursun2,ata=o);SB.append(o)
SEK=[]                                                              # tel boyunca burulmayı gösteren küçük bayraklar
for i in range(7):o=bos('sk',(CX,CY,.56+i*.105));kutu('skk',(.050,.004,.012),(.025,0,0),mat('bay','#e8482f',.5,isik=.2),.001,o);SEK.append(o)
BR=.105;GAP=.215;BP=[(RL,CY-GAP),(-RL,CY+GAP)]
def buyuk(ad):
    o=bos(ad);kure('bt',BR,(0,0,AZ),kursun,ata=o,n=48);torna('cnk',[(.0,.0),(.085,.0),(.085,.018),(.035,.03),(.030,AZ-BR-.03),(.060,AZ-BR+.022),(.056,AZ-BR+.028),(.0,AZ-BR+.004)],(0,0,0),ahsap,48,o);kure('hlk',.012,(0,0,AZ+BR+.003),altin,ata=o);return o
BB=[buyuk('BB0'),buyuk('BB1')]
def ok(ad,m,r=.006):                                                 # +X yönünde birim ok
    o=bos(ad);g=silin('og',r,1,(.5,0,0),m,ata=o,pah=0,n=20,don=(0,pi/2,0));u=silin('ou',r*2.6,r*6,(1,0,0),m,r2=0,ata=o,pah=0,n=24,don=(0,pi/2,0));o['r']=r
    for q in(g,u):q.visible_shadow=False
    return o,g,u
def ok_koy(O,a,b,k=1):
    o,g,u=O;a=V(a);d=(V(b)-a)*k;L=d.length
    if L<.004:return goster(False,o)
    goster(True,o);o.location=a;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('X','Z');h=o['r']*6;gl=max(.001,L-h);g.scale=(1,1,gl);g.location=(gl/2,0,0);u.location=(L-h/2,0,0)
OK=[ok('ok0',kirmizi,.006),ok('ok1',kirmizi,.006),ok('ok2',mavi,.010),ok('ok3',kirmizi,.0045)];OC=[ok(f'oc{i}',mavi,.008) for i in range(4)]
YAY=[boru(f'yy{i}',[(0,0,0)]*20,.009,kirmizi) for i in range(2)]
# cetvel (çubuk ucu)
CT=bos('CT',(CX+RL+.055,CY-.035,RZ-.013));kutu('ct',(.045,.150,.004),(0,0,0),mat('fildisi','#f6ecd2',.5),.001,CT)
for i in range(5):kutu('cz',(.020 if i in(0,4) else .013,.0016,.0008),(-.012 if i in(0,4) else -.0155,.035-.0148*i,.0024),siyah,0,CT);yazi('cy',str(i),.013,(.010,.035-.0148*i,.0024),murekkep,don=(0,0,pi/2),kal=.0001,ata=CT)
yazi('cym','mm',.009,(.010,-.045,.0024),murekkep,don=(0,0,pi/2),kal=.0001,ata=CT)
kutu('ctd',(.012,.012,RZ-.015),(CX+RL+.085,CY+.05,(RZ-.015)/2),koyuah,.002)
LV=bos('LV');kutu('lv',(.26,.012,.085),(0,0,.0425),ahsap,.006,LV);yazi('lvy','TERAZİ',.046,(0,-.0068,.0425),murekkep,ata=LV);kutu('lva',(.26,.05,.008),(0,.005,.004),koyuah,.003,LV)
DF=bos('DF',(-.50,-.28,0));DF.rotation_euler=(0,0,.22);kutu('df',(.17,.23,.009),(0,0,.0045),mat('dfk','#2f7f8c',.6),.003,DF);kutu('dfs',(.155,.215,.003),(.004,0,.0100),mat('kagit','#fbf7ea',.9),.0005,DF);yazi('dfy','DENEY 03',.030,(.004,.078,.0117),murekkep,'Caveat',don=(0,0,0),kal=.0001,ata=DF);yazi('dfy2','dünyayı tart!',.026,(0,.035,.0117),kirmizi,'Caveat',don=(0,0,.05),kal=.0001,ata=DF)
# ---------- yan masa: mutfak terazisi, Dünya, küpler
PX,PY=1.35,-.52
silin('ptab',.33,.03,(PX,PY,-.015),ahsap,n=64,pah=.006);silin('ptab2',.03,.70,(PX,PY,-.38),koyuah);silin('ptab3',.20,.03,(PX,PY,-.745),koyuah)
MT=bos('MT');kutu('mt',(.17,.15,.075),(0,0,.0375),mat('mtk','#e2553d',.3),.014,MT);torna('mtc',[(0,.0),(.03,.0),(.03,.02),(.075,.024),(.095,.040),(.092,.042),(.072,.029),(0,.027)],(0,0,.075),celik,64,MT)
silin('mtd',.031,.004,(0,-.076,.037),beyaz,ata=MT,don=(pi/2,0,0),pah=0)
for i in range(9):a=rad(210-i*30);kutu('mtt',(.007,.001,.0014),(.025*cos(a),-.0785,.037+.025*sin(a)),siyah,0,MT).rotation_euler=(0,-a,0)
IB=bos('IB',(0,-.0795,.037),MT);kutu('ibk',(.0024,.0012,.024),(0,0,.010),kirmizi,0,IB)
DUN=kure('dun',1,(0,0,0),dunya,n=64)
# kesik Dünya: önü açık kabuk + katmanlı kesit
DK=bos('DK')
def dilimli(r,a0,a1,n=60,k=32):
    v=[];f=[]
    for i in range(n+1):
        a=a0+(a1-a0)*i/n
        for j in range(k+1):p=pi*j/k;v.append((r*sin(p)*cos(a),r*sin(p)*sin(a),r*cos(p)))
    for i in range(n):
        for j in range(k):q=i*(k+1)+j;f.append((q,q+1,q+k+2,q+k+1))
    me=bpy.data.meshes.new('dl');me.from_pydata(v,[],f);return me
DA0,DA1=rad(-28),rad(208)
ekle('dkk',dilimli(1,DA0,DA1),dunya,ata=DK)
for a in(DA0,DA1):
    for r0,r1,m in((0,.55,cekd),(.55,.965,manto),(.965,1,kabuk)):
        v=[(q*cos(p)*cos(a),q*cos(p)*sin(a),q*sin(p)) for p in np.linspace(-pi/2,pi/2,41) for q in(r0,r1)];me=bpy.data.meshes.new('ks');me.from_pydata(v,[],[(i*2,i*2+1,i*2+3,i*2+2) for i in range(40)]);ekle('ks',me,m,puruzsuz=False,ata=DK)
CEK=kure('cek',.55,(0,0,0),cekd,ata=DK,n=48);CEI=kure('cei',.20,(0,-.44,.0),cekic,ata=DK)
KESK=boru('kesk',[(0,0,0)]*2,.004,kirmizi)
# hesap topları
HK=kure('hk',.028,(0,0,0),kursun2);HB=kure('hb',.085,(0,0,0),kursun,n=48)
# eşit kollu küp terazisi
KT=bos('KT',(PX,PY,0));silin('kta',.075,.016,(0,0,.008),koyuah,ata=KT);silin('ktd',.010,.22,(0,0,.12),altin,ata=KT);KK=bos('KK',(0,0,.235),KT);kutu('kkk',(.40,.014,.016),(0,0,0),altin,.004,KK);kure('kkt',.016,(0,0,.006),kirmizi,ata=KK)
TB=[]
for s in(-1,1):
    o=bos('tb',(0,0,0),KT)
    for q in(-1,1):boru('tbi',[(0,0,0),(q*.055,0,-.12)],.0015,siyah,o)
    silin('tbt',.070,.006,(0,0,-.123),celik,ata=o);TB.append(o)
KP=.056
KD=kutu('kd',(KP,)*3,(0,0,0),dunya,.003);KD.scale=(1,1,1);KS=kutu('kst',(KP,)*3,(0,0,0),tas,.004)
SK=[kutu(f'su{i}',(KP*.96,KP*.96,KP*.96),(0,0,0),suk,.004) for i in range(5)]+[kutu('suy',(KP*.96,KP*.96,KP*.48),(0,0,0),suk,.004)]
AG=bos('AG');torna('agr',[(0,0),(.05,0),(.055,.012),(.052,.07),(.030,.085),(.014,.092),(.014,.104),(.026,.114),(.024,.130),(0,.136)],(0,0,0),altin,48,AG);yazi('agy','kg',.040,(0,-.0555,.040),murekkep,ata=AG)
# ---------- arka tezgah: adamlar, Cavendish'in odası, laboratuvarlar
def adam(ata,p,m,sac,s=1,peruk=True,sapka=False):
    F=bos('F',p,ata);F.scale=(s,)*3;torna('govde',[(.030,0),(.032,.01),(.024,.05),(.017,.078),(0,.08)],(0,0,0),m,32,F);kure('bas',.0165,(0,0,.092),ten,ata=F);kure('sac',.0175,(0,.004,.096),sac,(1.05,.95,.85),F)
    if peruk:
        for q in(-1,1):kure('per',.0075,(q*.0165,.002,.086),sac,(.8,.9,1.2),F)
    if sapka:silin('sap',.026,.003,(0,.002,.107),siyah,ata=F,pah=0);silin('sap2',.015,.018,(0,.002,.117),siyah,ata=F,pah=.001)
    kutu('yaka',(.012,.004,.016),(0,-.0165,.070),beyaz,.001,F)
    for q in(-1,1):kure('goz',.0022,(q*.006,-.0158,.095),siyah,ata=F,n=12);boru('kl',[(q*.013,0,.066),(q*.027,-.012,.05),(q*.020,-.026,.046)],.0052,m,F);kure('el_',.0055,(q*.020,-.028,.046),ten,ata=F,n=12)
    return F
def mini(ata,p,s=1):                                                # küçük burulma terazisi
    o=bos('mn',p,ata);o.scale=(s,)*3
    for q in(-1,1):kutu('md',(.008,.008,.17),(q*.10,0,.085),koyuah,.001,o)
    kutu('mk',(.22,.012,.012),(0,0,.172),koyuah,.002,o);silin('mt_',.0012,.10,(0,0,.118),tel_m,ata=o,pah=0,n=10);r=bos('mr',(0,0,.068),o);kutu('mrb',(.15,.005,.005),(0,0,0),ahsap,.001,r)
    for q in(-1,1):silin('mi',.0007,.02,(q*.072,0,-.010),siyah,ata=r,pah=0,n=8);kure('mb',.008,(q*.072,0,-.024),kursun2,ata=r,n=20);kure('mg',.022,(q*.072,-q*.038,.044),kursun,ata=o,n=28);silin('mga',.008,.024,(q*.072,-q*.038,.012),ahsap,ata=o,pah=0)
    return o,r
# adamlar
FX,FY=-1.05,1.36
MIC=adam(None,(FX-.12,FY,TZ0),mat('micm','#6a4a86',.8),mat('gri','#c9c4ba',.8),1.5,True,True);CAV=adam(None,(FX+.12,FY,TZ0),mat('cavm','#2f6b4c',.8),mat('gri2','#e9e6de',.8),1.5)
SAN=bos('SAN',(FX,FY-.04,TZ0));kutu('sn',(.15,.10,.012),(0,0,.006),ahsap,.002,SAN)
for q in(-1,1):kutu('sny',(.15,.008,.07),(0,q*.046,.035),ahsap,.002,SAN);kutu('sny2',(.008,.10,.07),(q*.071,0,.035),ahsap,.002,SAN)
MN0,MR0=mini(SAN,(0,0,.012),.62)
def isim(ad,s,x):
    o=bos(ad,(x,FY-.17,TZ0));kutu('ik',(.19,.010,.040),(0,0,.020),koyuah,.003,o);yazi('iy',s,.0235,(0,-.0056,.020),tebesir_s,'PatrickHand-Regular',ata=o);return o
IM=[isim('im0','John Michell',FX-.125),isim('im1','Henry Cavendish',FX+.125)]
# kapalı oda
OX,OY=.02,1.38;OD=bos('OD',(OX,OY,TZ0));dv=mat('odv','#d9b98a',.85,doku='benek',renk2='#c9a575',olcek=4,kabart=.3)
kutu('oz',(.46,.32,.012),(0,0,.006),koyuah,.002,OD);kutu('oa',(.46,.012,.27),(0,.154,.147),dv,.001,OD);kutu('ol',(.012,.32,.27),(-.224,0,.147),dv,.001,OD)
for s,p in(((.012,.32,.085),(.224,0,.054)),((.012,.32,.145),(.224,0,.2095)),((.012,.13,.04),(.224,-.095,.117)),((.012,.13,.04),(.224,.095,.117))):kutu('or',s,p,dv,.0,OD)
kutu('ocat',(.50,.35,.014),(0,0,.289),saksi,.002,OD);ONC=kutu('onc',(.45,.004,.27),(0,0,0),mat('odcam','#bfe3ec',.05,saydam=.06),0,OD)
MN1,MR1=mini(OD,(-.03,.03,.012),1.15)
CV2=adam(None,(0,0,0),mat('cavm'),mat('gri2'),1.25)
TS=bos('TS');silin('ts1',.011,.085,(0,0,0),mat('kirmp','#d5402b',.3),ata=TS,don=(0,pi/2,0));silin('ts2',.014,.014,(-.040,0,0),altin,ata=TS,don=(0,pi/2,0));silin('ts3',.003,.115,(.0,0,-.062),koyuah,ata=TS,pah=0)
HAV=[boru(f'hv{i}',[(0,0,0)]*24,.0030,sicak) for i in range(3)]
# laboratuvarlar
LX=1.42;LB=[]
for i in range(3):
    o=bos('lb',(LX+(i-1)*.265,1.38,TZ0));silin('lba',.115,.014,(0,0,.007),koyuah,ata=o);m_,r_=mini(o,(0,0,.014),.90);kure('lbf',.112,(0,0,.075),mat('fanus','#d7eef3',.05,saydam=.05),(1,1,1.22),o,48);kure('lbt',.010,(0,0,.216),altin,ata=o);LB.append((o,r_))
# ---------- kara tahta
TY=.20;TZ=.60;TH=bos('TH',(BW,TY,TZ));kutu('th',(.03,1.30,.95),(.015,0,0),koyuah,.008,TH);kutu('thi',(.03,1.22,.87),(.019,0,0),tahta,.002,TH);kutu('thr',(.07,1.2,.02),(.05,0,-.485),koyuah,.004,TH)
for i,c in enumerate((tebesir,tebesir_s,tebesir_y)):silin('tbs',.008,.07,(.06,-.3+i*.1,-.467),c,ata=TH,don=(pi/2,0,.3*i))
T1=[("Dünya'nın kütlesi:",-.40,.28,.110,tebesir),('6 000 000 000 000',-.40,.09,.118,tebesir_s),('000 000 000 000 kg',-.40,-.07,.118,tebesir_s),('= 6 × 10²⁴ kg',-.32,-.29,.140,tebesir_y)]
T1=[(yazi(f'a{i}',s,b,(.0355,y,z),m,'Caveat',don=(pi/2,0,pi/2),kal=.0003,hiza='LEFT',ata=TH),s) for i,(s,y,z,b,m) in enumerate(T1)]
KUM=kure('kum',.0042,(0,0,0),mat('kumt','#ffd27a',.4,isik=.9),(1,.8,.9),n=10)
# ---------- kamera planı
OD_=(OX,OY,TZ0+.14)
KAM_=[
 (0,(.20,-1.42,.98),(.0,CY,1.06),(.12,-1.50,.78),(.0,CY,.64),35,0),
 (B('s01_1')-.12,(-.16,-1.36,.62),(-.03,CY,.42),(-.10,-1.28,.58),(-.02,CY,.42),35,0),
 (B('s02_0')-.2,(PX-.10,-1.42,.34),(PX,PY,.13),(PX-.02,-1.34,.32),(PX,PY,.14),35,.1),
 (B('s02_1')-.12,(PX+.12,-1.72,.44),(PX,PY,.36),(PX+.02,-1.80,.46),(PX,PY,.38),35,0),
 (B('s03_0')-.2,(.20,-1.66,.74),(.0,CY,.50),(.12,-1.62,.72),(.0,CY,.48),35,.15),
 (B('s03_1')-.1,(-.22,-1.62,.74),(.0,CY,.46),(-.04,-1.58,.68),(.0,CY,.43),35,0),
 (B('s04_0')-.2,(.10,-1.94,.86),(.0,CY,.36),(.0,-1.84,.82),(.0,CY,.36),35,0),
 (B('s04_2')-.15,(.84,-.34,.74),(.35,-.045,.37),(.80,-.32,.70),(.35,-.04,.37),35,0),
 (B('s05_0')-.15,(.82,-.24,.80),(.35,-.045,.38),(.80,-.18,.78),(.35,-.04,.38),35,0),
 (B('s05_1')-.12,(-.36,-.66,.86),(.0,CY,.80),(-.24,-.62,.82),(.0,CY,.74),35,0),
 (B('s05_2')-.12,(.0,-1.16,1.62),(.0,CY-.02,.40),(.0,-1.06,1.68),(.0,CY-.01,.40),35,0),
 (B('s06_0')-.2,(FX+.02,.36,.48),(FX-.02,FY,TZ0+.12),(FX+.02,.44,.44),(FX-.01,FY,TZ0+.11),35,.1),
 (B('s06_1')-.1,(FX+.20,.38,.44),(FX+.01,FY,TZ0+.12),(FX+.12,.44,.42),(FX+.01,FY,TZ0+.13),35,0),
 (B('s07_0')-.2,(OX-.10,.26,.52),(OX,OY,TZ0+.14),(OX-.05,.34,.48),(OX,OY,TZ0+.13),35,.1),
 (B('s07_1')-.1,(OX-.10,.44,.42),(OX,OY,TZ0+.12),(OX-.05,.50,.40),(OX,OY,TZ0+.12),35,0),
 (B('s07_2')-.1,(OX+.24,.12,.48),(OX+.10,OY,TZ0+.13),(OX+.16,.18,.46),(OX+.10,OY,TZ0+.13),35,0),
 (B('s08_0')-.2,(CX+RL+.40,CY-.05,.72),(CX+RL+.035,CY-.035,RZ-.01),(CX+RL+.33,CY-.045,.68),(CX+RL+.035,CY-.040,RZ-.01),38,.15),
 (B('s08_1')-.12,(.86,-.34,.66),(.35,-.045,.40),(.82,-.30,.64),(.35,-.045,.41),35,0),
 (B('s08_2')-.12,(.02,-.86,.46),(.10,-.42,.17),(.05,-.76,.38),(.10,-.42,.18),38,0),
 (B('s09_0')-.2,(PX+.04,-1.56,.76),(PX-.07,PY,.66),(PX,-1.50,.76),(PX-.07,PY,.66),35,.1),
 (B('s09_2')-.12,(PX+.10,-1.86,.66),(PX,PY,.47),(PX+.04,-1.80,.64),(PX,PY,.46),35,0),
 (B('s09_3')-.12,(PX-.10,-1.80,.62),(PX,PY,.44),(PX-.04,-1.72,.58),(PX,PY,.42),35,0),
 (B('s10_0')-.2,(.02,-.06,.70),(BW,.09,.64),(-.05,.0,.66),(BW,.09,.61),35,.25),
 (B('s11_0')-.2,(PX-.08,-1.36,.34),(PX,PY,.10),(PX-.03,-1.28,.32),(PX,PY,.10),35,.2),
 (B('s11_1')-.12,(PX+.10,-1.64,.42),(PX,PY,.20),(PX+.03,-1.58,.40),(PX,PY,.20),35,0),
 (B('s12_0')-.15,(PX-.12,-1.62,.38),(PX,PY,.19),(PX-.05,-1.56,.38),(PX,PY,.19),35,0),
 (B('s12_1')-.12,(PX+.16,-1.86,.50),(PX,PY,.29),(PX+.04,-1.68,.44),(PX,PY,.30),35,0),
 (B('s13_0')-.2,(LX-.20,-.06,.56),(LX,1.38,TZ0+.15),(LX-.08,.0,.52),(LX,1.38,TZ0+.15),35,.15),
 (B('s13_1')-.1,(LX+.10,.03,.50),(LX,1.38,TZ0+.16),(LX+.02,.0,.50),(LX,1.38,TZ0+.16),35,0),
 (B('s14_0')-.2,(-.26,-1.80,.80),(.0,CY,.42),(-.16,-1.76,.78),(.0,CY,.42),35,.15),
 (B('s14_1')-.12,(.12,-1.80,.72),(.0,CY,.36),(.0,-1.68,.68),(.0,CY,.34),35,0)]
kamera_plan(KAM_,SON)
GIZ=[EL,DF,OD,*[o for o,_ in LB],*SOLD,TEL,RB,*SEK,*BB,*[o[0] for o in OK+OC],*YAY,CT,LV,MT,DUN,DK,KESK,HK,HB,KT,KD,KS,*SK,AG,MIC,CAV,SAN,*IM,CV2,TS,*HAV,KUM,CARPI,TIK,ONC]
SU_=(-.62,.72,-.30);AV_=(-.2,.3,-.92);TUT=lambda p:V(p)+V((.0,-.01,.015))
def yazdir(o,s,a,b,t):
    n=int(round(len(s)*lin(a,b,t)));goster(n>0,o)
    if n and o.data.body!=s[:n]:o.data.body=s[:n]
A_=.165
def cek_(t,a,sur=1.5):                                               # çekilip sönümlenen dönüş
    x=t-a
    return .12 if x<=0 else -A_+(A_+.12)*math.exp(-x*1.3)*cos(x*2.6)
def aci(t):
    if t<B('s04_2')+.15:return .12+.008*sin((t-B('s04_2')-.15)*1.9)
    if t<B('s05_1')-.02:return cek_(t,B('s04_2')+.15)
    if t<B('s05_2')-.02:return cek_(t,B('s05_1')+.15)
    if t<B('s06_0'):return -A_+.03*math.exp(-(t-B('s05_2'))*1.2)*cos((t-B('s05_2'))*3)
    if t<B('s08_1')-.05:return -A_*yum(B('s08_0')+.15,B('s08_0')+1.35,t)
    return -A_+.006*sin(t*1.7)
def kur(t):
    for o in GIZ:goster(False,o)
    for o in YZ.values():goster(False,o)
    kamera_yaz(t);bg.inputs[1].default_value=.80;IC.data.energy=0;GUN.data.energy=3.8
    b=B;giz=b('s06_0')-.14<=t<b('s08_0')-.16 or b('s10_0')-.05<t<b('s11_0')-.05;goster(not b('s10_0')-.05<t<b('s11_0')-.05,*SOLD);goster(not giz and not b('s08_0')-.05<t<b('s08_1')-.05,DF);goster(b('s07_0')-.12<t<b('s08_0')-.16,OD);goster(b('s13_0')-.12<t<b('s14_0')-.02,*[o for o,_ in LB])
    # --- burulma terazisi (ana masa)
    th=aci(t);cub=t>b('s03_1')-.05 and not giz;buy=t>b('s04_0')-.05 and not giz
    ucz=RZ+.012
    if t<b('s01_1')+.3:
        a0,a1=.35,1.55;p=rota(t,(0,(CX,CY,TU-.12)),(a0,(CX,CY,TU-.12)),(a1,(CX,CY,RZ+.012)));ucz=p.z
        h=TUT(p) if t<a1+.12 else rota(t,(a1+.12,TUT(p)),(a1+.75,(.50,-.62,.50)));el(h,SU_,AV_,'tut')
    goster(not giz,TEL);boru_yaz(TEL,[(CX,CY,TU),(CX,CY,ucz)])
    if not cub and not giz:
        KUM.scale=(1.9,1.9,1.9);goster(True,KUM);KUM.location=(CX,CY,ucz)          # telin ucundaki halka
    if b('s01_1')-.05<t<b('s02_0')-.05:
        LV.location=(-.10,-.16,.6*(1-yum(b('s01_1')-.05,b('s01_1')+.28,t))**2);LV.rotation_euler=(.1*sin((t-b('s01_1')-.25)*18)*math.exp(-(t-b('s01_1')-.25)*5) if t>b('s01_1')+.25 else 0,0,.06);goster(True,LV);simge_koy(TIK,(.115,-.17,.075),yay(b('s01_1')+.45,t),.6)
    if cub:
        u=b('s03_1');goster(True,RB);k=yay(u+.25,t,.4);RB.scale=(max(.02,k),1,1);RB.rotation_euler=(0,0,th)
        for i,o in enumerate(SB):
            q=yay(b('s03_2')+.45+.35*i,t,.4);goster(q>.01,o);o.scale=(q/max(.02,k),q,q) if q>.01 else (1,1,1)
        if t<u+1.25:
            h=rota(t,(u-.05,(.45,-.65,.60)),(u+.22,(CX,CY-.012,RZ+.012)),(u+.45,(CX,CY-.012,RZ+.012)),(u+1.0,(.50,-.62,.50)));el(h,SU_,AV_,'tut')
        for i,o in enumerate(SEK):
            goster(t>b('s04_0'),o);z=o.location.z;o.rotation_euler=(0,0,-.55+(th*(TU-z)/(TU-RZ))*3.2)
    if buy:
        for i,o in enumerate(BB):
            s=1 if i==0 else -1;q=yum(b('s04_0')+.15+.12*i,b('s04_0')+1.25+.12*i,t);goster(q>0,o);o.location=(BP[i][0]+s*.62*(1-q),BP[i][1],0);o.rotation_euler=(0,0,3*(1-q))
        if b('s04_1')-.05<t<b('s04_2')-.05:
            havada('kg0','158 kg',(RL-.03,CY-GAP-.06,.585),.075,kirmizi,yay(b('s04_1')+.35,t));havada('kg1','158 kg',(-RL+.02,CY+.10,.585),.075,kirmizi,yay(b('s04_1')+.55,t))
        r=RB.matrix_basis.to_3x3();
        def sp(s):return V((CX+s*RL*cos(th),CY+s*RL*sin(th),AZ))
        if b('s05_0')+.2<t<b('s05_1')-.02 or b('s05_2')+.1<t<b('s06_0')-.1:
            for i,s in enumerate((1,-1)):
                a=sp(s);c=V((*BP[i],AZ));d=(c-a).normalized();up=V((0,0,.085));g=yum(b('s05_0')+.25,b('s05_0')+.75,t)
                if t<b('s05_1') and i==0:ok_koy(OK[0],a+V((-.055,0,.05))-d*.0,a+V((-.055,0,.05))+d*.075,g);ok_koy(OK[1],c+V((.0,0,BR+.03)),c+V((0,0,BR+.03))-d*.075,g)
        if t>b('s05_2')+.1 and t<b('s06_0')-.1:
            for i,s in enumerate((1,-1)):
                g=yum(b('s05_2')+.15,b('s05_2')+.8,t);goster(True,YAY[i]);f0=.62 if 1 else 0;ps=[]
                for v in np.linspace(0,1,20):f=(f0-.75*g*v);ps.append((CX+s*.25*cos(f),CY+s*.25*sin(f),RZ+.03))
                boru_yaz(YAY[i],ps);e=V(ps[-1]);d=(e-V(ps[-3])).normalized();ok_koy(OK[i],e-d*.01,e+d*.05,min(1,g*2))
        if b('s08_0')-.2<t<b('s08_1')-.05:
            goster(True,CT);goster(False,BB[0]);havada('mm','4 mm',(CX+RL+.03,CY-.10,RZ+.065),.032,kirmizi,yay(b('s08_0')+1.35,t))
        if b('s08_1')-.05<t<b('s08_2')-.05:
            a=sp(1);c=V((*BP[0],AZ));d=(c-a).normalized();ok_koy(OK[3],a+V((-.05,0,.055)),a+V((-.05,0,.055))+d*.10,yum(b('s08_1')+.1,b('s08_1')+.5,t));havada('oran','1 / 50 000 000',(RL,-.04,.63),.046,kirmizi,yay(b('s08_1')+1.35,t))
    if b('s08_2')-.15<t<b('s09_0')-.1:
        u=b('s08_2');p=rota(t,(u-.15,(.30,-.80,.02)),(u+.35,(.10,-.42,.12)));p=p+V((0,0,.004*sin(t*3)));el(p,(-.75,.62,.10),(.05,-.25,1),'duz')
        for o in BB:goster(False,o)
        z=rota(t,(u+.15,p+V((0,0,.30))),(u+.55,p+V((0,0,.0135))));goster(True,KUM);KUM.scale=(1.6,1.3,1.4);KUM.location=z
        havada('gr','0,00002 g',(.10,-.42,.245),.036,kirmizi,yay(u+.65,t));ok_koy(OK[3],p+V((0,-.0,.100)),p+V((0,0,.028)),yum(u+.65,u+.95,t))
    # --- mutfak terazisi ve Dünya
    if b('s02_0')-.25<t<b('s03_0')+.0:
        u=b('s02_0');w=b('s02_1');g=yum(w-.05,w+.55,t);R=.105+.175*g;goster(True,MT,DUN)
        dus=yum(u+.0,u+.42,t);sal=math.exp(-(t-u-.42)*5)*sin((t-u-.42)*20)*.012 if t>u+.42 else 0
        if g<=0:MT.location=(PX,PY,0);MT.scale=(1.15,1.15,1.15*(1-.10*yum(u+.38,u+.5,t)));p=V((PX,PY,.225+(1-dus)*.55+sal));IB.rotation_euler=(0,2.0*dus*(1+.3*sin(t*30)) if t>u+.38 else -2.0,0)
        else:
            p=V((PX,PY,.225+(.30-.225)*g));a=pi*0;MT.location=(PX,PY,0+.575*g+.12*sin(pi*g));MT.location.x+=-.36*sin(pi*g);k=1.15-.35*g;MT.scale=(k,)*3;IB.rotation_euler=(0,-2.0,0)
        DUN.location=p;DUN.scale=(R,)*3;DUN.rotation_euler=(.2,0,t*.35)
        if g<=0 and t>u+.75:simge_koy(CARPI,(PX+.13,PY-.14,.12),yay(u+.75,t),.75)
    # --- hesap
    if b('s09_0')-.25<t<b('s10_0')+.0:
        u=b('s09_0');R=.28;c=V((PX,PY,.30));k3=yum(b('s09_3')+.0,b('s09_3')+.35,t);kes=t>b('s09_3')+.12
        o=DK if kes else DUN;goster(True,o);o.location=c;o.scale=(R*(1+.05*sin(pi*k3)),)*3;o.rotation_euler=(0,0,0) if kes else (.2,0,t*.35)
        s=V((PX+.04,PY,.72));bb=V((PX-.17,PY,.72));goster(True,HK,HB);HK.location=s+V((-.008*sin(t*2.2)**2,0,0));q=yay(u+.05,t,.4);HB.scale=(q,)*3;goster(q>.01,HB);HB.location=bb
        ok_koy(OK[3],s+V((-.0,0,.055)),s+V((-.085,0,.055)),yum(b('s09_1')+.25,b('s09_1')+.6,t))
        if t>b('s09_2'):ok_koy(OK[2],s+V((0,0,-.036)),s+V((0,0,-.125)),yum(b('s09_2')+.1,b('s09_2')+.5,t));havada('ellim','× 50 000 000',(PX+.02,PY-.05,.85),.064,mavi,yay(b('s09_2')+.75,t))
        if kes:goster(True,KESK);g=yum(b('s09_3')+.35,b('s09_3')+.95,t);x=PX+.0;boru_yaz(KESK,[(PX+.04,PY-.16,.575),(PX+.01,PY-.165,.575-.265*g)]);havada('alti','6 371 km',(PX+.13,PY-.30,.44),.046,murekkep,yay(b('s09_3')+.8,t))
    # --- tahta
    c=b('s10_0')
    for i,(o,s) in enumerate(T1):
        x,y=[(c-.05,c+1.0),(b('s10_1')-.15,b('s10_1')+.75),(b('s10_1')+.75,b('s10_1')+1.55),(b('s10_2')-.05,b('s10_2')+.6)][i];yazdir(o,s,x,y,t)
    # --- yoğunluk
    if b('s11_0')-.25<t<b('s12_1')-.05:
        if t<b('s11_1')-.05:
            u=b('s11_0');AG.location=(PX-.10,PY,0);k=yay(u+.05,t);goster(k>.01,AG);AG.scale=(1.25*k,)*3;q=yay(u+1.05,t);goster(q>.01,KD);KD.location=(PX+.11,PY,.045*1.5);KD.scale=(1.6*q,)*3;KD.rotation_euler=(0,0,.5+t*.3)
            simge_koy(CARPI,(PX-.10,PY-.11,.09),yay(u+.65,t),.75);simge_koy(TIK,(PX+.13,PY-.10,.19),yay(u+1.35,t),.7) if t>u+1.35 else None
        else:
            u=b('s11_1');tas_=t>b('s12_0')-.05;w=b('s12_0');n=2.7 if tas_ else 5.5;goster(True,KT)
            if not tas_:den=.30*(1-yum(u+.95,u+1.35,t));m=lin(u+.15,u+1.2,t)*5.5
            else:den=-.32*yum(w+.1,w+.5,t)*(1-yum(w+.9,w+1.4,t));m=5.5-2.8*yum(w+.8,w+1.4,t)
            if t>u+1.35:den+=.03*math.exp(-(t-u-1.35)*2.5)*sin((t-u-1.35)*9)
            KK.rotation_euler=(0,-den,0)
            for i,s in enumerate((-1,1)):TB[i].location=(s*.19*cos(den),0,.235+s*.19*sin(den))
            tz=lambda i:TB[i].location.z-.118
            o=KS if tas_ else KD;goster(True,o);o.scale=(1,1,1);o.rotation_euler=(0,0,.3);o.location=(PX+TB[0].location.x,PY,tz(0)+KP/2)
            yer=[(-.030,0),(.030,0),(-.030,1),(.030,1),(0,2),(0,2.76)]
            if tas_ and t>w+.8:yer=[(-.030,0),(.030,0),(0,1),(0,1.8),(0,2.8),(0,3.7)]
            for i,o in enumerate(SK):
                k=min(1,max(0,(m-i)*(1 if i<5 else 2)))
                if k>.02:goster(True,o);o.scale=(k,)*3;o.location=(PX+TB[1].location.x+yer[i][0],PY,tz(1)+KP/2+yer[i][1]*KP)
            havada('kat','5,5 kat' if not tas_ else '3 kattan az',(PX+(.03 if tas_ else .02),PY-.05,.395),.085,kirmizi,yay(u+1.35,t) if not tas_ else yay(w+1.5,t))
            if not tas_ and t>b('s11_2')+.7:havada('yb','hata: %1',(PX-.02,PY-.24,.035),.050,murekkep,yay(b('s11_2')+.8,t))
            if tas_:havada('tasy','taş',(PX-.18,PY-.16,tz(0)-.055),.058,murekkep,yay(w+.3,t))
            elif t<b('s12_0'):havada('duny','Dünya',(PX-.18,PY-.16,tz(0)-.055),.054,murekkep,yay(u+.2,t))
            havada('suya','su',(PX+.18,PY-.16,tz(1)-.055),.058,mavi,yay(u+.3,t))
    if b('s12_1')-.05<=t<b('s13_0')+.0:
        u=b('s12_1');R=.28;kes=t>u+.55;o=DK if kes else DUN;goster(True,o);o.location=(PX,PY,.30);x=sin(pi*lin(u+.4,u+.8,t));o.scale=(R*(1+.06*x),)*3;o.rotation_euler=(.0,0,(.0 if kes else .3*(t-u)))
        nb=1+.04*sin(t*5) if t>b('s12_2') else 1;CEK.scale=(nb,)*3
        if t>b('s12_2')-.1:havada('dem','DEMİR',(PX,PY-.33,.375),.08,murekkep,yay(b('s12_2')+.35,t))
    # --- adamlar
    if b('s06_0')-.3<t<b('s07_0')+.0:
        u=b('s06_0');v=b('s06_1');ol=yum(u+2.2,u+2.85,t);goster(True,SAN,IM[0]);MIC.scale=(1.5*(1-ol)+.001,)*3;goster(ol<.98,MIC);MIC.location=(FX-.12,FY-.0,TZ0);MIC.rotation_euler=(0,0,.35)
        kay=yum(v+.35,v+1.1,t);SAN.location=(FX-.02+.03*kay,FY-.05,TZ0);kal=yum(v+.95,v+1.5,t);MN0.location=(0,0,-.05+.062*kal) ;MN0.scale=(.62*max(.02,kal),)*3;MR0.rotation_euler=(0,0,-.25*sin(t*2)*math.exp(-max(0,t-v-1.5)))
        g=yum(v-.25,v+.35,t);goster(g>0,CAV);CAV.location=(FX+.14+.45*(1-g),FY,TZ0+.012*abs(sin(t*14))*(1-g));CAV.rotation_euler=(0,0,-.4)
        q=yay(v+.2,t);IM[1].scale=(max(.001,q),)*3;goster(q>.01,IM[1])
        if t>b('s06_2')-.05:havada('yil','1798',(FX+.01,FY-.02,TZ0+.285),.070,kirmizi,yay(b('s06_2')+.0,t))
    # --- kapalı oda
    dis=t>b('s07_2')+.0;IC.location=(OX-.10,OY-.05,TZ0+.255)
    if b('s07_0')-.3<t<b('s08_0')+.0:
        IC.data.energy=1.6;goster(True,CV2);u=b('s07_1');w=b('s07_2');gec=yum(w+.0,w+.55,t)
        ic_=V((OX+.155,OY-.085,TZ0+.012));ds=V((OX+.375,OY+.0,TZ0));p=ic_.lerp(ds,gec)+V((.0,-.16*sin(pi*gec),.0));CV2.location=p;CV2.rotation_euler=(0,0,-1.1-.45*gec)
        sz=yum(u-.1,u+.4,t)*(1-yum(w-.1,w+.3,t));MR1.rotation_euler=(0,0,.32*sz*sin((t-u)*5.5)-.12*(1-sz)*yum(w+.4,w+1.4,t))
        if t<b('s07_1')-.05:
            MR1.rotation_euler=(0,0,.10*sin(t*3))
        if sz>.02:
            for i,o in enumerate(HAV):
                goster(True,o);ps=[]
                for v in np.linspace(0,1,24):x=OX+.115-.20*v*sz;ps.append((x,OY-.075+.012*i,TZ0+.075+.038*i+.010*sin(v*14-t*9+i)))
                boru_yaz(o,ps)
        k=yum(w+.55,w+.95,t);goster(k>0,ONC);ONC.location=(0,-.160,.147+.30*(1-k))
        if gec>.6:goster(True,TS);TS.location=(OX+.300,OY,TZ0+.120)
        if t>w+1.9:simge_koy(TIK,(OX-.13,OY-.19,TZ0+.06),yay(w+1.9,t),.7)
    # --- laboratuvarlar
    if b('s13_0')-.3<t<b('s14_0')+.0:
        for i,(o,r) in enumerate(LB):
            r.rotation_euler=(0,0,-.12+.07*sin(t*1.6+i*2))
            havada(f'g{i}',('6,674 18','6,674 48','6,673 66')[i],(o.location.x,1.38-.14,TZ0+.29+.03*(i==1)),.050,(kirmizi,mavi,turuncu)[i],yay(b('s13_1')+1.3+.35*i,t))
        if t<b('s13_1')+1.2:havada('gs','G = ?',(LX,1.24,TZ0+.31),.075,kirmizi,yay(b('s13_0')+.35,t))
    # --- final
    if b('s14_0')+.4<t<b('s14_1')-.1:simge_koy(TIK,(0,CY-.10,.20),yay(b('s14_0')+.55,t),1.5)
    if b('s03_0')-.15<t<b('s03_1')+.1:                               # tartılan şey: çekim
        u=b('s03_0');k=yay(u+.1,t,.5)*(1-yum(b('s03_1')-.35,b('s03_1')-.02,t));goster(k>.01,DUN);DUN.scale=(.13*k,)*3;c=V((0,CY-.05,.20));DUN.location=c;DUN.rotation_euler=(.2,0,t*.6)
        for i,a in enumerate((25,155,205,335)):
            d=V((cos(rad(a)),-.25,sin(rad(a))));q=yum(u+1.35+.08*i,u+1.7+.08*i,t)*(k>.6);w_=.012*sin((t-u)*6);ok_koy(OC[i],c+d*(.29+w_),c+d*(.155+w_),q)
    if t>b('s14_1')-.05:
        u=b('s14_1');k=yay(u+1.3,t,.5);goster(k>.01,DUN);DUN.scale=(.135*k,)*3;DUN.location=(0,CY-.10,.225);DUN.rotation_euler=(.2,0,t*.9)
        if t>u+1.8:havada('sonk','6 × 10²⁴ kg',(0,CY-.32,.055),.13,kirmizi,yay(u+1.9,t))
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
