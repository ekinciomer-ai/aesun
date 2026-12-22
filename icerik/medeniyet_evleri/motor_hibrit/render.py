"""python render.py <sahne> <cikti> [olcek%] [ornek]"""
import sys,os
ad=sys.argv[1];ol=float(sys.argv[2]) if len(sys.argv)>2 else 100;orn=int(sys.argv[3]) if len(sys.argv)>3 else 24
os.environ.setdefault('HILE','.35')
from model import *
import mathutils as mu
KM={}
def kam(p,h,f):
    c=bpy.data.cameras.new('k');c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=f;c.clip_end=600;o=bpy.data.objects.new('k',c);S.collection.objects.link(o);o.location=p
    o.rotation_euler=(mu.Vector(h)-mu.Vector(p)).to_track_quat('-Z','Y').to_euler();S.camera=o
gunes=(-.55,-.62,.62);guc=4.2;gok=(.62,.74,.95);gg=.75
ISIK=[]
def isik(p,e,r=.3,c=(1,.72,.42)):
    l=bpy.data.lights.new('i','POINT');l.energy=e;l.shadow_soft_size=r;l.color=c;o=bpy.data.objects.new('i',l);S.collection.objects.link(o);o.location=p
HALK=[(-4.6,-7.6,0,'k2',.4),(-3.6,-7.9,0,'k1',-.7),(3.4,-6.9,0,'k3',2.9,1.72,(.4,0),True),(6.9,-9.4,0,'k4',2.4),(7.8,-9.0,0,'k1',-2.4),(-8.8,-10.8,0,'k3',2.6),(1.0,-12.6,0,'k2',3.1,1.72,(0,.5),True),(-1.1,-3.2,Z0-.02,'k4',3.0),(5.5,-3.1,Z0-.1,'k1',.2,1.72,(.5,0),True),(-11.6,-8,0,'k1',1.)]
A=dict(p=(-13.5,-33,13.0),h=(.9,-.2,8.0),f=47)
GECE=False;YOL=None
if ad in('A1','W1','A2','W2','A3','N','M1'):
    kam(**A);cevre();basamak();n=dict(A1=0,W1=1,A2=2,W2=3,A3=4,N=4,M1=4)[ad]
    if n:cephe(n>=2);heykeller()
    if n>=3:ust(n>=4);
    if n>=4:dis_duvar();cati()
    halk(HALK if n>=4 else [q for q in HALK if q[2]==0])
    if ad=='N':
        GECE=True;guc=.55;gunes=(.5,-.6,.75);gok=(.10,.16,.36);gg=.42
        for x in(-5.2,0,5.2):isik((x,-.9,Z0+2.4),170,.25);isik((x,-.8,ZU+1.9),95,.25)
        for x in(-10.,10.):isik((x,-6.6,3.2),260,.2)
        isik((-4.1,-8.6,2.6),120,.2)
    if ad=='M1':YOL=lambda u:((-3.5-10*u,-17.5-15.5*u**.9,1.9+11.1*u**1.25),(.2+.7*u,-.2,7.6+.4*u),24+23*u)
elif ad in('U','UF'):
    from genel import *
    sehir();basamak();cephe();heykeller();ust();dis_duvar();cati();halk_genel()
    UP=lambda u:((24-37.5*u,-112+79*u,63-50*u**.9),(5-4.1*u,14-14.2*u,1.5+6.5*u),38+9*u)
    p,h,f=UP(0);kam(p,h,f);S.camera.data.clip_end=9000;gunes=(-.55,-.50,.62)
    if ad=='UF':YOL=UP
elif ad in('V','VF','QT','QZ1','QZ2','QZ4','QR'):
    from bugun import *
    UP=lambda u:((24-37.5*u,-112+79*u,63-50*u**.9),(5-4.1*u,14-14.2*u,1.5+6.5*u),38+9*u)
    p,h,f=UP(0 if ad[0]=='V' else 1);kam(p,h,f);S.camera.data.clip_end=12000;gunes=(-.55,-.50,.62) if ad[0]=='V' else gunes
    sehir_bugun(ad in('V','VF','QT'));basamak()
    if ad=='VF':YOL=UP
    if ad!='QR':n=int(ad[2]) if ad[1:2]=='Z' else 4;cephe(n>=2,True);heykeller();(ust(True,True) if n>=4 else 0)
    else:
        t=T();r=random.Random(5)
        for i in range(16):
            x,y=r.uniform(-10,9),r.uniform(-12,-3) if i%2 else r.uniform(1,9);z=(0 if y<-6 else 2.2) ;w,d,h=r.uniform(.5,1.6),r.uniform(.4,.9),r.uniform(.3,.8);t.kutu(x,x+w,y,y+d,z-.1,z+h)
        t.ob('mermer',84)
        for i in range(7):
            x,y=r.uniform(-9,8),r.uniform(-11,-7);v=T().torna([(.36,0),(.35,r.uniform(1.2,3.6))],0,0,22)
            o=v.ob('bal',85+i%3,False,(x,y,.36));o.rotation_euler=(pi/2,0,r.uniform(0,3))
        T().duvar(-9.9,-1,Z0,Z0+2.2,[(-6.1,-4.3,Z0,Z0+2.2)],0,.9).duvar(1,9.9,Z0,Z0+1.3,[(4.3,6.1,Z0,Z0+1.3)],0,.9).ob('duvar',30)
        T().torna([(.38,Z0),(.36,Z0+2.4)],XS[5],-1.75).ob('bal',15,False)
elif ad in('Z1','Z2','Z3','Z4'):
    kam(**A);cevre();basamak();n=int(ad[1]);cephe(n>=2,True);heykeller()
    if n>=3:ust(n>=4,True)
elif ad=='B':
    kam((-3.2,-19.5,1.3),(-.2,0,8.4),25);cevre();basamak();cephe();heykeller();ust();dis_duvar();cati();halk([(-3.4,-9.2,0,'k2',2.9),(1.6,-8.4,0,'k1',2.6,1.72,(0,.8)),(3.0,-3.2,Z0,'k3',.2,1.72,(.4,0),True)])
elif ad=='P':
    kam((-1.2,-20.5,1.7),(.75,-10,2.75),25);cevre();basamak();cephe(True,True);heykeller();ust(True,True);telefon(.75,-15.2,.05,1.75,-.16)
elif ad=='C':  # tam karşıdan, hile
    kam((0,-46,8.6),(0,0,8.9),48);cevre();basamak();cephe();heykeller();ust();dis_duvar();cati();halk([(-5.2,-8.2,0,'k2',2.9),(5.8,-7.6,0,'k1',2.6)])
elif ad in('CT','M4'):   # bölüm 3: bugün, tam karşıdan (C ile aynı kamera) / heykellerin önünden kayan kamera
    from bugun import *
    sehir_bugun(ad=='M4');basamak();cephe(True,True);heykeller();ust(True,True)
    if ad=='CT':
        kam((0,-46,8.6),(0,0,8.9),48);S.camera.data.clip_end=12000
        turist(2.3,-27,.05,1,pi+.35);turist(-.9,-19.5,.05,2,.1);turist(-1.7,-19.2,.05,4,-.15)
        for i,(x,y,r) in enumerate(((-7.5,-12,pi),(-6.7,-12.4,pi+.4),(6.2,-10.5,pi),(8.1,-14,2.6),(-4.6,-9,.3),(4.2,-8.2,pi),(-9.4,-17,2.4),(9.6,-20,pi+.5),(.8,-10.5,pi))):turist(x,y,.05,i,r)
        for i,(x,y) in enumerate(((-2.9,-3.2),(1.3,-3.2),(6.1,-3.1))):turist(x,y,Z0,i+3,.2)
    else:
        YOL=lambda u:((-8.9+8.4*u,-7.6-.5*u,4.7-.2*u),(-7.5+9.0*u,.1,4.95),27+3*u);kam(*YOL(0));S.camera.data.clip_end=12000
elif ad=='CH':  # alt cephe, tam karşıdan, dört heykel
    kam((0,-46,7.4),(0,0,6.3),74);cevre();basamak();cephe();heykeller();ust();dis_duvar();cati()
elif ad=='SU':  # kenar ve orta sütun yan yana (fark büyütülmüş)
    kam((-.1,-27,3.1),(-.1,-9,3.7),80);cevre();T().kutu(-3.1,3.1,-10.4,-7.6,0,.35).ob('mermer',2);sutun(-1.45,-9,.35,5.75,.29,10);sutun(1.45,-9,.35,6.6,.37,14);halk([(2.75,-10.7,0,'k2',.5,1.72,(.8,0))])
elif ad=='M5':  # salondan yerin altına inen kamera
    kes=9.6;YOL=lambda u:((-1.8+1.0*u,-7.5+10.2*u**1.1,7.0-9.1*u),(.2-.2*u,11,6.0-8.7*u),25+4*u);kam(*YOL(0));salon(True,kes);mezar(kes);halk([(-4.6,10.3,Z0,'k2',.3,1.72,(.6,0),True),(4.4,10.4,Z0,'k3',2.9,1.72,(0,.9))])
    isik((-1.7,kes+.55,-1.9),75,.12);isik((1.9,kes+.5,-1.9),75,.12);isik((0,kes-3,7.5),260,1.5,(1,.86,.66));gg=.9;guc=2.2;gunes=(-.3,-.9,.5)
elif ad=='D':  # heykeller yakın
    kam((-2.55,-8.3,4.4),(-2.6,.1,5.0),31);cevre();basamak();cephe();heykeller();ust();halk([(-.35,-3.0,Z0,'k3',.7,1.72,(.4,0),True)])
elif ad=='E':  # cephesiz: salon görünür (A ile aynı kamera)
    kam(**A);cevre();basamak();salon();masalar();halk([q for q in HALK if q[2]==0]+[(-3.3,5.2,Z0,'k2',3.1,1.72,(.5,.2),True),(3.4,6.4,Z0,'k3',3.2),(-1.,4.0,Z0,'k4',.6,1.72,(.4,0),True)])
    isik((0,6,10.5),900,1.5)
elif ad in('F','M2','Y'):
    kam((-1.7,-1.6,6.3),(.9,12,6.6),17.5);salon(False);masalar();halk([(-3.3,5.0,Z0,'k2',3.1,1.72,(.5,.2),True),(2.2,6.3,Z0,'k3',2.7),(4.2,6.4,Z0,'k1',-2.7,1.72,(.5,0),True),(-6.7,10.2,Z0,'k4',2.8,1.72,(0,.9)),(6.6,11.35,Z0+3.75+.48,'k2',.3,1.72,(.6,0),True),(-4.3,11.35,Z0+7.98,'k1',2.9,1.72,(0,.7))] if ad!='Y' else [])
    if ad!='Y':isik((0,4,12.),1500,1.2,(1,.86,.66));isik((-7,8,4.5),60,.1);isik((7,8,4.5),60,.1);gg=1.1;guc=2.6;gunes=(-.25,-.9,.62)
    else:
        GECE=True;gg=.25;gok=(.30,.12,.08);guc=.25
        for p,e in(((-7.6,9,4),600),((7.7,6.5,4),600),((-5,11.2,3.6),420),((5.2,11.2,7.6),420),((6.6,11,11.),300)):isik(p,e,.5,(1,.36,.08))
    if ad=='M2':YOL=lambda u:((-4.6+5.2*u,-2.2+2.6*u,6.6-1.2*u),(-1.4+3.4*u,12,6.4+1.0*u),17+2.5*u)
elif ad=='G':
    kam((2.6,4.6,19.5),(7.0,11.0,3.4),40);salon();T().kutu(-60,60,-20,70,-.4,-.1).ob('tepe',1);T().kutu(-10.3,-9.25,1,14.2,Z0,Z0+.05).kutu(9.25,10.3,1,14.2,Z0,Z0+.05).kutu(-10.3,10.3,12.8+1.0,13.75,Z0,Z0+.05).ob('koyu',79);halk([(4.9,8.6,Z0,'k2',2.4,1.72,(0,.9)),(1.4,6.5,Z0,'k3',-.6,1.72,(.5,0),True)]);gg=.9;guc=3.6;gunes=(-.5,-.35,.8)
elif ad=='H':  # mezar kesiti
    kam((-2.6,-9.0,2.2),(.25,10.3,-.35),29);kes=9.6;salon(True,kes);mezar(kes);halk([(-4.6,10.3,Z0,'k2',.3,1.72,(.6,0),True),(4.4,10.4,Z0,'k3',2.9,1.72,(0,.9))])
    isik((-1.7,kes+.55,-1.9),75,.12);isik((1.9,kes+.5,-1.9),75,.12);isik((0,kes-3,7.5),260,1.5,(1,.86,.66));gg=.9;guc=2.2;gunes=(-.3,-.9,.5)
elif ad=='R':  # harabe + yeniden kurulum: yalnız alt cephe ve yıkıntı
    kam(**A);cevre();basamak();t=T();r=random.Random(5)
    for i in range(16):
        x,y=r.uniform(-10,9),r.uniform(-12,-3) if i%2 else r.uniform(1,9);z=(0 if y<-6 else 2.2) ;w,d,h=r.uniform(.5,1.6),r.uniform(.4,.9),r.uniform(.3,.8);t.kutu(x,x+w,y,y+d,z-.1,z+h)
    t.ob('mermer',84);
    for i in range(7):
        x,y=r.uniform(-9,8),r.uniform(-11,-7);v=T().torna([(.36,0),(.35,r.uniform(1.2,3.6))],0,0,22)
        o=v.ob('bal',85+i%3,False,(x,y,.36));o.rotation_euler=(pi/2,0,r.uniform(0,3))
    T().duvar(-9.9,-1,Z0,Z0+2.2,[(-6.1,-4.3,Z0,Z0+2.2)],0,.9).duvar(1,9.9,Z0,Z0+1.3,[(4.3,6.1,Z0,Z0+1.3)],0,.9).ob('duvar',30)
    sutun(XS[2],-1.75,Z0,HL,.36,12);T().torna([(.38,Z0),(.36,Z0+2.4)],XS[5],-1.75).ob('bal',15,False)
# dünya
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
if not any(n.type=='OUTPUT_WORLD' for n in w.node_tree.nodes):
    o=w.node_tree.nodes.new('ShaderNodeOutputWorld');w.node_tree.links.new(b.outputs[0],o.inputs[0])
b.inputs[0].default_value=(*gok,1);b.inputs[1].default_value=gg
l=bpy.data.lights.new('g','SUN');l.energy=guc;l.angle=.012;l.color=(1,.90,.74);o=bpy.data.objects.new('g',l);S.collection.objects.link(o);o.rotation_euler=mu.Vector(gunes).to_track_quat('Z','Y').to_euler()
S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=orn;C.use_adaptive_sampling=False;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=4;C.diffuse_bounces=3;C.glossy_bounces=1;C.transmission_bounces=0
S.render.film_transparent=True;S.render.resolution_x=round(1530*ol/100);S.render.resolution_y=round(2720*ol/100)
S.view_settings.view_transform='Standard'
V=S.view_layers[0];V.use_pass_normal=True;V.use_pass_z=True;V.use_pass_object_index=True
I=S.render.image_settings
try:I.media_type='MULTI_LAYER_IMAGE'
except Exception as e:print(e)
I.file_format='OPEN_EXR_MULTILAYER';I.color_depth='16'
EX=os.environ.get('EX','/home/claude/c/exr');S.render.filepath=f'{EX}/{ad}.exr';S.render.use_file_extension=False
os.makedirs('/home/claude/c/exr',exist_ok=True)
print('yuz',sum(len(o.data.polygons) for o in OB))
import json
if YOL and os.environ.get('U'):_p,_h,_f=YOL(float(os.environ['U']));_c=S.camera;_c.location=_p;_c.data.lens=_f;_c.rotation_euler=(mu.Vector(_h)-mu.Vector(_p)).to_track_quat('-Z','Y').to_euler();YOL=None;S.render.filepath=f"{EX}/{ad}{os.environ['U']}.exr"
from bpy_extras.object_utils import world_to_camera_view as wc
NK=dict(orta_u=(1.7,-1.75,ZL),orta_a=(1.7,-1.75,Z0+.95),kenar_u=(8.7,-1.75,ZL),kenar_a=(8.7,-1.75,Z0+.95),kapi=(0,-.3,Z0+2),heykel=(-2.6,.1,Z0+3.6),hey1=(-7.8,.1,Z0+3.),hey2=(-2.6,.1,Z0+3.),hey3=(2.6,.1,Z0+3.),hey4=(7.8,.1,Z0+3.),nis=(4.2,12,Z0+2.2),nis2=(-4.2,12,Z0+6),galeri=(6.0,10.9,Z0+4.5),apsis=(0,12.9,Z0+4.6),bosluk=(9.75,9.0,HZ),bosluk2=(5.5,13.2,HZ),arka=(5.0,14.05,HZ),dis=(10.6,8.0,HZ),lahit=(0,9.6+1.2,-2.6),kitap=(5.6,12,Z0+2),bas1=(-10,-6,.2),bas9=(-7.4,-2.8,Z0),alin=(0,-2.4,ZU+HU+1.6),ruloN=(4.2,12,Z0+2),sut=(-6.9,-2.1,Z0+3),tel=(.75,-15.2,2.),yikik=(-3.5,-2.1,Z0+4),yeryer=(0,-8,.3),g_kut=(0,-2,18),g_agora=(74,31,6),g_yamac=(-62,-60,34),g_cadde=(-28,-96,6),g_liman=(135,470,0),g_kapi=(15,-12,10.6),**{f'pod{i}':(-10.6+21.2*i/12,-2.7,Z0+bomb(-10.6+21.2*i/12)) for i in range(13)})
bpy.context.view_layer.update()
def izd():
    o={}
    for k,v in NK.items():q=wc(S,S.camera,mu.Vector(v));o[k]=[round(q.x*1530,1),round((1-q.y)*2720,1)]
    return o
json.dump(izd(),open(f'/home/claude/c/exr/{ad}.json','w'))
if YOL is None:bpy.ops.render.render(write_still=True)
else:
    S.render.use_persistent_data=True;n0,n1,NF=int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]);c=S.camera
    for q in range(n0,n1):
        u=q/(NF-1);u=u*u*(3-2*u)*.6+u*.4;p,h,f=YOL(u);c.location=p;c.data.lens=f;c.rotation_euler=(mu.Vector(h)-mu.Vector(p)).to_track_quat('-Z','Y').to_euler()
        S.render.filepath=f'/home/claude/c/exr/{ad}_{q:03d}.exr'
        if not os.path.exists(S.render.filepath):bpy.ops.render.render(write_still=True)
