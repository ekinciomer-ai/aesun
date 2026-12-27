# Deney serisi ortak kiti: malzeme, biçim, el, kamera yardımcıları (Blender bpy, Cycles)
import bpy,bmesh,math,os,json,sys
import numpy as np
from mathutils import Vector as V, Matrix, Quaternion, Euler
from math import pi,sin,cos
YOL=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
SC=bpy.context.scene;KOL=SC.collection
def yum(a,b,t):
    x=min(1,max(0,(t-a)/(b-a))) if b!=a else float(t>=a);return x*x*(3-2*x)
def lin(a,b,t):return min(1,max(0,(t-a)/(b-a)))
def yay(a,t,s=.35):            # zıplayarak büyüme
    x=(t-a)/s
    if x<=0:return 0
    if x>=1:return 1
    return 1+2.7*(x-1)**3+1.7*(x-1)**2
def kar(a,b,k):return tuple(a[i]*(1-k)+b[i]*k for i in range(len(a)))
def ren(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)];return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
# --- malzeme
_M={}
def mat(ad,renk='#ffffff',puruz=.5,metal=0,doku=None,isik=0,saydam=None,cam=False,kabart=0,kopek=0,olcek=1,renk2=None):
    if ad in _M:return _M[ad]
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;_M[ad]=m
    b=n['Principled BSDF'];o=n['Material Output'];c=ren(renk);c2=ren(renk2) if renk2 else tuple(x*.6 for x in c[:3])+(1,)
    b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=puruz;b.inputs['Metallic'].default_value=metal
    if kopek:
        b.inputs['Subsurface Weight'].default_value=kopek;b.inputs['Subsurface Radius'].default_value=(.012,.004,.002);b.inputs['Subsurface Scale'].default_value=.6
    if isik:
        b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=isik
    if saydam is not None:
        t=n.new('ShaderNodeBsdfTransparent');x=n.new('ShaderNodeMixShader');f=n.new('ShaderNodeLayerWeight');f.inputs[0].default_value=.35
        r=n.new('ShaderNodeMapRange');r.inputs[3].default_value=saydam;r.inputs[4].default_value=min(1,saydam+.45);l.new(f.outputs['Facing'],r.inputs[0])
        l.new(r.outputs[0],x.inputs[0]);l.new(t.outputs[0],x.inputs[1]);l.new(b.outputs[0],x.inputs[2]);l.new(x.outputs[0],o.inputs[0])
    if doku:
        tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');l.new(tc.outputs['Object'],mp.inputs[0]);co=mp.outputs[0]
        cr=n.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].color=c2;cr.color_ramp.elements[1].color=c;yuk=None
        if doku=='ahsap':
            mp.inputs['Scale'].default_value=(1.2*olcek,14*olcek,14*olcek);z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=3;z.inputs['Detail'].default_value=5;z.inputs['Distortion'].default_value=1.2
            l.new(co,z.inputs[0]);cr.color_ramp.elements[0].position=.32;cr.color_ramp.elements[1].position=.62;l.new(z.outputs[0],cr.inputs[0]);yuk=z.outputs[0]
        elif doku=='terrazo':
            z=n.new('ShaderNodeTexVoronoi');z.inputs['Scale'].default_value=70*olcek;l.new(co,z.inputs[0])
            z2=n.new('ShaderNodeTexNoise');z2.inputs['Scale'].default_value=30*olcek;l.new(co,z2.inputs[0])
            a=n.new('ShaderNodeMath');a.operation='ADD';l.new(z.outputs[0],a.inputs[0]);l.new(z2.outputs[0],a.inputs[1])
            cr.color_ramp.elements[0].position=.50;cr.color_ramp.elements[1].position=.56;l.new(a.outputs[0],cr.inputs[0])
        elif doku=='benek':
            z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=9*olcek;z.inputs['Detail'].default_value=6;l.new(co,z.inputs[0]);cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.7;l.new(z.outputs[0],cr.inputs[0]);yuk=z.outputs[0]
        elif doku in('karo','karo_yer'):
            z=n.new('ShaderNodeTexBrick');z.offset=0 if doku=='karo' else .0;z.inputs['Scale'].default_value=1/olcek;z.inputs['Mortar Size'].default_value=.018;z.inputs['Brick Width'].default_value=1;z.inputs['Row Height'].default_value=1;z.inputs['Mortar Smooth'].default_value=.3
            z.inputs['Color1'].default_value=c;z.inputs['Color2'].default_value=tuple(x*.86 for x in c[:3])+(1,);z.inputs['Mortar'].default_value=c2
            if doku=='karo':mp.inputs['Rotation'].default_value=(pi/2,0,0)
            l.new(co,z.inputs[0]);l.new(z.outputs[0],b.inputs['Base Color']);i=n.new('ShaderNodeMath');i.operation='SUBTRACT';i.inputs[0].default_value=1;l.new(z.outputs[1],i.inputs[1]);yuk=i.outputs[0];cr=None
        if cr:l.new(cr.outputs[0],b.inputs['Base Color'])
        if kabart and yuk:
            bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=kabart;bp.inputs['Distance'].default_value=.004;l.new(yuk,bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return m
# --- biçim
def ekle(ad,me,m=None,yer=(0,0,0),puruzsuz=True,ata=None):
    o=bpy.data.objects.new(ad,me);KOL.objects.link(o);o.location=yer
    if m:me.materials.append(m)
    if puruzsuz:me.shade_smooth()
    if ata:o.parent=ata
    return o
def bos(ad,yer=(0,0,0),ata=None):
    o=bpy.data.objects.new(ad,None);KOL.objects.link(o);o.location=yer
    if ata:o.parent=ata
    return o
def bmm(ad,f):
    b=bmesh.new();f(b);m=bpy.data.meshes.new(ad);b.to_mesh(m);b.free();return m
def kutu(ad,s,yer,m,pah=.004,ata=None,ke=3):
    def f(b):
        bmesh.ops.create_cube(b,size=1);bmesh.ops.scale(b,vec=s,verts=b.verts)
        if pah:bmesh.ops.bevel(b,geom=b.edges[:],offset=min(pah,min(s)*.49),segments=ke,profile=.5,affect='EDGES')
    o=ekle(ad,bmm(ad,f),m,yer,False,ata)
    if pah:
        o.data.shade_smooth();md=o.modifiers.new('n','WEIGHTED_NORMAL');md.keep_sharp=False
    return o
def silin(ad,r,h,yer,m,r2=None,ata=None,n=48,pah=.002,don=None):
    def f(b):
        bmesh.ops.create_cone(b,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
        if pah:bmesh.ops.bevel(b,geom=[e for e in b.edges if e.calc_face_angle(0)>.7],offset=pah,segments=2,affect='EDGES')
    o=ekle(ad,bmm(ad,f),m,yer,True,ata)
    o.data.set_sharp_from_angle(angle=.7)
    if don:o.rotation_euler=don
    return o
def kure(ad,r,yer,m,s=(1,1,1),ata=None,n=32):
    o=ekle(ad,bmm(ad,lambda b:bmesh.ops.create_uvsphere(b,u_segments=n,v_segments=n//2,radius=r)),m,yer,True,ata);o.scale=s;return o
def torna(ad,pr,yer,m,n=64,ata=None):   # (r,z) profili döndür
    vs=[];fs=[];k=len(pr)
    for i in range(n):
        a=2*pi*i/n;vs+=[(r*cos(a),r*sin(a),z) for r,z in pr]
    for i in range(n):
        for j in range(k-1):fs.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    me=bpy.data.meshes.new(ad);me.from_pydata(vs,[],fs);return ekle(ad,me,m,yer,True,ata)
def boru(ad,pts,r,m,ata=None,kapali=False,tip='POLY'):
    c=bpy.data.curves.new(ad,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;c.use_fill_caps=True
    s=c.splines.new(tip);s.points.add(len(pts)-1);s.use_cyclic_u=kapali
    if tip=='NURBS':s.order_u=3;s.use_endpoint_u=True
    s.points.foreach_set('co',np.c_[np.array(pts),np.ones(len(pts))].ravel());o=bpy.data.objects.new(ad,c);KOL.objects.link(o);c.materials.append(m)
    if ata:o.parent=ata
    return o
def boru_yaz(o,pts):
    o.data.splines[0].points.foreach_set('co',np.c_[np.asarray(pts),np.ones(len(pts))].ravel());o.data.update_tag();o.update_tag()
_F={}
def yazi(ad,s,boy,yer,m,font='SairaStencilOne-Regular',don=(pi/2,0,0),kal=.0008,hiza='CENTER',ata=None):
    if font not in _F:_F[font]=bpy.data.fonts.load(f'{YOL}/f/{font}.ttf')
    c=bpy.data.curves.new(ad,'FONT');c.font=_F[font];c.body=s;c.size=boy;c.extrude=kal;c.align_x=hiza;c.align_y='CENTER';c.materials.append(m)
    o=bpy.data.objects.new(ad,c);KOL.objects.link(o);o.location=yer;o.rotation_euler=don
    if ata:o.parent=ata
    return o
def goster(k,*os_):
    for o in os_:
        for x in ([o]+list(o.children_recursive)):x.hide_render=not k
# --- el
_e=np.load(YOL+'/el.npz');EV,EF,EW,EH,ET=[_e[k] for k in 'vfwht']
ten=mat('ten','#e0a37e',.48,kopek=.25)
def _el_kur():
    me=bpy.data.meshes.new('el');me.from_pydata(EV.tolist(),[],EF.tolist());o=ekle('el',me,ten);o.modifiers.new('s','SUBSURF').render_levels=1;return o
EL=_el_kur()
kumas=mat('kumas','#27406b',.9,doku='benek',olcek=6,renk2='#1d3157',kabart=.3)
def _kol():
    pr=[];N=70
    for i in range(N):
        u=i/(N-1);x=-.055-u*.62;r=.043+.022*u+.0022*sin(u*60)*(1-u)**2+.0015*sin(u*23)
        if i==0:pr+=[(.036,x-.01),(.038,x+.002)]
        pr.append((r,x))
    o=torna('kol',pr,(0,0,0),kumas,40)
    v=np.empty(len(o.data.vertices)*3);o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);v=np.c_[v[:,2],v[:,0]*1.05,v[:,1]*.9+.004+.0025*np.sin(v[:,2]*70+v[:,0]*40)*(v[:,2]<-.08)]
    o.data.vertices.foreach_set('co',v.ravel());o.parent=EL;return o
KOLU=_kol()
def don_eks(ax,a):return np.array(Matrix.Rotation(a,3,V(ax)))
POZ={ # parmak: (1,2,3 boğum bükülmesi derece, yana açılma)  1=baş parmak
 'tut':{1:(20,14,10,32),2:(48,38,22,2),3:(52,40,22,0),4:(56,44,24,-2),5:(60,46,26,-6)},
 'duz':{1:(2,4,2,0),2:(8,8,5,5),3:(9,9,5,0),4:(11,10,6,-4),5:(14,12,8,-9)},
 'isaret':{1:(30,30,25,35),2:(6,8,5,0),3:(74,82,48,0),4:(80,86,50,0),5:(82,88,52,-2)},
 'kavra':{1:(16,8,6,42),2:(28,30,18,4),3:(30,32,18,0),4:(33,34,20,-4),5:(36,36,22,-9)}}
_pc={}
def el_poz(p):
    if p in _pc:return _pc[p]
    R=[np.eye(3)]*16;T=[np.zeros(3)]*16
    for f,(a,b,c,y) in POZ[p].items():
        PR=np.eye(3);PT=np.zeros(3)
        for j,ac in enumerate((a,b,c)):
            i=1+(f-1)*3+j;h=EH[i]
            if f==1:
                d=ET[i]-EH[i];d/=np.linalg.norm(d);ax=np.cross(d,[0,.55,1]);ax/=np.linalg.norm(ax);L=don_eks(ax,math.radians(ac))
                if j==0:L=don_eks((1,0,0),math.radians(y))@L
            else:
                L=don_eks((0,-1,0),math.radians(ac))
                if j==0:L=don_eks((0,0,1),math.radians(-y))@L
            nt=PR@(h-L@h)+PT;PR=PR@L;PT=nt;R[i]=PR;T[i]=PT
    v=np.zeros_like(EV)
    for i in range(16):v+=EW[:,i:i+1]*(EV@R[i].T+T[i])
    uc=lambda i:ET[i]@R[i].T+T[i]
    pin=(uc(3)+uc(6))/2;_pc[p]=(v,dict(uc=pin,isaret=uc(6)+[.004,0,.0],avuc=np.array([.085,0,.03])));return _pc[p]
_son=[None]
def el(p,x,avuc,poz='tut',nok=None):
    """p: kavrama noktası dünya konumu, x: parmak yönü, avuc: avuç yönü"""
    vv,n=el_poz(poz)
    if _son[0]!=poz:EL.data.vertices.foreach_set('co',vv.ravel());EL.data.update();_son[0]=poz
    X=V(x).normalized();Z=V(avuc);Z=(Z-X*Z.dot(X)).normalized();Y=Z.cross(X);R=Matrix((X,Y,Z)).transposed()
    q=n[nok or ('isaret' if poz=='isaret' else 'avuc' if poz=='duz' else 'uc')]
    EL.matrix_world=Matrix.Translation(V(p)-R@V(q))@R.to_4x4();goster(True,EL)
# --- kamera
kd=bpy.data.cameras.new('kam');KAM=bpy.data.objects.new('kam',kd);KOL.objects.link(KAM);SC.camera=KAM;kd.lens=35;kd.sensor_width=36;kd.clip_start=.01;kd.dof.use_dof=True
def bak(p,h):return (V(h)-V(p)).to_track_quat('-Z','Y')
def render_ayar(gen,yuk,ornek,bulanik=True):
    r=SC.render;r.engine='CYCLES';c=SC.cycles;c.device='CPU';c.samples=ornek;c.use_adaptive_sampling=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=6;c.diffuse_bounces=2;c.glossy_bounces=2;c.transmission_bounces=3;c.transparent_max_bounces=12;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=3;c.blur_glossy=1
    r.resolution_x=gen;r.resolution_y=yuk;r.use_persistent_data=True;r.use_motion_blur=bulanik;r.motion_blur_shutter=.5
    r.image_settings.file_format='JPEG';r.image_settings.quality=93
    SC.view_settings.view_transform='AgX';SC.view_settings.look='AgX - Medium High Contrast'
