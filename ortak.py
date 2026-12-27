# Deney serisi ortak parçalar: renkler, bitki, bina, çalı, ışık, simge, havada yazı, kara tahta, kamera savrulması
from kit import *
FPS=30;rn=np.random.default_rng(3)
nane=mat('nane','#7fc7b4',.32);krem=mat('krem','#f3ead6',.4);koyu=mat('koyu','#23282d',.35);celik=mat('celik','#b9bec4',.28,1);icboya=mat('icboya','#d9dedf',.35)
masa_m=mat('masa','#efebe3',.35,doku='terrazo',renk2='#a99a8a',olcek=1);ahsap=mat('ahsap','#c58a4e',.5,doku='ahsap',renk2='#8a5a2e',kabart=.15);koyuah=mat('koyuah','#7a4a28',.5,doku='ahsap',renk2='#4b2b16',kabart=.15)
duvar=mat('duvar','#efdcb8',.85,doku='benek',renk2='#e5cfa6',olcek=3,kabart=.35);karo=mat('karo','#f4f0e4',.2,doku='karo',olcek=.13,renk2='#b9ae9a',kabart=.5);yer=mat('yer','#c4714a',.6,doku='karo_yer',olcek=.36,renk2='#6f4634',kabart=.5)
siyah=mat('siyah','#15171a',.4);beyaz=mat('beyaz','#f7f6f2',.4);porselen=mat('porselen','#fbfaf6',.15);cam=mat('cam','#cfe6ea',.05,saydam=.10);kapicam=mat('kapicam','#5c6b6c',.05,saydam=.16);tabla=mat('tabla','#a9d8e0',.06,saydam=.30)
xray=mat('xray','#35b8e8',.1,saydam=.10,isik=.35);xkenar=mat('xkenar','#8fe6ff',.3,isik=1.6)
kirmizi=mat('kirmizi','#d9140c',.4,isik=.55);yesil=mat('yesil','#06a035',.4,isik=.5);turuncu=mat('turuncu','#ff5a00',.4,isik=.8);mavi=mat('mavi','#0a4dff',.4,isik=.8);sari=mat('sari','#ffa800',.4,isik=.7);camgob=mat('camgob','#00b4dd',.4,isik=.7);pembe=mat('pembe','#ff1470',.4,isik=.7)
isikli=mat('isikli','#ffe0a0',.5,isik=7);ekran=mat('ekran','#5dffb0',.5,isik=2.2);altin=mat('altin','#e8b23a',.25,1);bakir=mat('bakir','#c8703a',.3,1);yaprak=mat('yaprak','#3d8a35',.6,doku='benek',renk2='#1f5a20',olcek=3);saksi=mat('saksi','#c8562f',.7)
tebesir=mat('tebesir','#f6f4ea',.9,isik=.45);tebesir_s=mat('tebesir_s','#ffd84d',.9,isik=.5);tebesir_y=mat('tebesir_y','#7dea8a',.9,isik=.5);tahta=mat('tahta','#24453a',.8,doku='benek',renk2='#1c382f',olcek=2)
murekkep=mat('murekkep','#23262b',.7);kahve=mat('kahve','#4a2413',.1);kahve2=mat('kahve2','#5a2e19',.4);sarihot=mat('sicak','#ff3a10',.4,saydam=.25,isik=2.2);cetvel_m=mat('cetvel','#f6c52f',.35);folyo=mat('folyo','#d9dde2',.25,1)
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
# dışarısı
gok=mat('gok','#8ec9ef',1,isik=1.0);
bn=[mat('bn0','#e9d9b6',.9),mat('bn1','#e6a184',.9),mat('bn2','#dfe3e4',.9),mat('bn3','#f0c987',.9)];pcm=mat('pcm','#3f5f7d',.2);
def bina(x,y,w,h,m,z0=-6):
    kutu('bina',(w,2,h),(x,y,z0+h/2),m,0);kutu('cati',(w+.2,2.2,.18),(x,y,z0+h),saksi,0)
    def f(b):
        for i in range(int(w/.75)):
            for j in range(int(h/.95)):
                r=bmesh.ops.create_cube(b,size=1);bmesh.ops.scale(b,vec=(.34,.06,.52),verts=r['verts']);bmesh.ops.translate(b,vec=(x-w/2+.5+i*.75,y-1.0,z0+.6+j*.95),verts=r['verts'])
    ekle('pc',bmm('pc',f),pcm,(0,0,0),False)
agac=mat('agac','#2f7a2c',.8,doku='benek',renk2='#15491a',olcek=2.2,kabart=1)
def calik(x,y,z,r):
    o=ekle('calik',bmm('c',lambda b:bmesh.ops.create_icosphere(b,subdivisions=5,radius=r)),agac,(x,y,z));tx=bpy.data.textures.get('ct') or bpy.data.textures.new('ct','CLOUDS');tx.noise_scale=.35;md=o.modifiers.new('d','DISPLACE');md.texture=tx;md.strength=.7*r;md.texture_coords='GLOBAL'
# ışık
SC.world=bpy.data.worlds.new('w');SC.world.use_nodes=True;bg=SC.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.80,.88,1,1);bg.inputs[1].default_value=.75
def gunes(don,e,aci,renk):
    l=bpy.data.lights.new('g','SUN');l.energy=e;l.angle=aci;l.color=renk;o=bpy.data.objects.new('g',l);KOL.objects.link(o);o.rotation_euler=don;return o
def nokta(p,e,r,renk=(1,.8,.5)):
    l=bpy.data.lights.new('n','POINT');l.energy=e;l.shadow_soft_size=r;l.color=renk;o=bpy.data.objects.new('n',l);KOL.objects.link(o);o.location=p;return o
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
    if ad not in YZ:YZ[ad]=yazi('h'+ad,s,1,(0,0,0),m,font,kal=.03);YZ[ad].visible_shadow=False
    o=YZ[ad]
    if o.data.body!=s:o.data.body=s
    goster(k>.01,o);o.location=p;o.scale=(boy*max(k,.001),)*3;o.rotation_mode='QUATERNION';o.rotation_quaternion=bak(KAM.location,p)

KAMP=[];SON=0
def kamera_plan(k,son):
    global SON
    KAMP[:]=k;SON=son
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
def rota(t,*ks):   # (zaman, nokta) listesi, yumuşak geçiş
    if t<=ks[0][0]:return V(ks[0][1])
    for (a,p),(b,q) in zip(ks,ks[1:]):
        if t<=b:return V(p).lerp(V(q),yum(a,b,t))
    return V(ks[-1][1])
