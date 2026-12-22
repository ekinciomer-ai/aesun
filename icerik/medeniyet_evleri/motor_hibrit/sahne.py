"""Bölüm sahneleri için ortak yardımcılar: kamera, ışık, çıkış, insan, kapsül. Kullanım: python render04.py <sahne> [olcek%] [ornek] [n0 n1 NF]"""
import sys,os,json
os.environ.setdefault('HILE','.35')
from genel import *
import mathutils as mu
ad=sys.argv[1];ol=float(sys.argv[2]) if len(sys.argv)>2 else 100;orn=int(sys.argv[3]) if len(sys.argv)>3 else 24
EX=os.environ.get('EX','/home/claude/c/exr');os.makedirs(EX,exist_ok=True)
def kam(p,h,f,son=9000):
    c=bpy.data.cameras.new('k');c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=f;c.clip_start=.05;c.clip_end=son;o=bpy.data.objects.new('k',c);S.collection.objects.link(o);o.location=p
    o.rotation_euler=(mu.Vector(h)-mu.Vector(p)).to_track_quat('-Z','Y').to_euler();S.camera=o
def isik(p,e,r=.3,c=(1,.72,.42)):
    l=bpy.data.lights.new('i','POINT');l.energy=e;l.shadow_soft_size=r;l.color=c;o=bpy.data.objects.new('i',l);S.collection.objects.link(o);o.location=p
def kapsul(t,p,q,r0,r1,K=10):
    p,q=mu.Vector(p),mu.Vector(q);d=q-p;R=d.to_track_quat('Z','Y').to_matrix();n=len(t.v)
    for u,r in((0,r0*.4),(.03,r0),(.5,(r0+r1)/2),(.97,r1),(1,r1*.4)):
        for i in range(K):a=2*pi*i/K;t.v.append(tuple(p+d*u+R@mu.Vector((r*cos(a),r*sin(a),0))))
    for j in range(4):
        for i in range(K):i2=(i+1)%K;t.f.append((n+j*K+i,n+j*K+i2,n+(j+1)*K+i2,n+(j+1)*K+i))
    t.f+=[tuple(n+i for i in reversed(range(K))),tuple(n+4*K+i for i in range(K))]
def insan(x,y,z,rot,renk,pid,kol=((.1,-.5),(.1,-.5)),b=1.66,egik=0,adim=.10,etek=.72):
    """deri giysili insan; kol: her kol için (ileri, yukarı) el yönü (boyun katı); egik: öne eğilme"""
    def eg(P):   # belden öne eğ
        o=[]
        for X,Y,Z in P:
            if Z>b*.5 and egik:dz=Z-b*.5;c,s=cos(egik),sin(egik);Y,Z=Y*c-dz*s,b*.5+dz*c+Y*s*.3
            o.append((X,Y,Z))
        return o
    ten=L();giy=L();sac=L()
    for s2 in(-1,1):kapsul(ten,(s2*b*.055,0,b*.48),(s2*b*.06,s2*adim*b,b*.02),b*.045,b*.026);ten.kutu(s2*b*.06-.045,s2*b*.06+.045,s2*adim*b-.16,s2*adim*b+.06,0,.07)
    giy.torna([(b*.135,b*(.48-.40*etek*.9)),(b*.125,b*.36),(b*.118,b*.44),(b*.095,b*.55),(b*.088,b*.60),(b*.115,b*.74),(b*.10,b*.80),(b*.04,b*.825)],0,0,20,lambda a,q:(1-.30*abs(sin(a)))*(1+.05*sin(9*a+x*3)))
    giy.torna([(b*.093,b*.585),(b*.097,b*.60),(b*.093,b*.615)],0,0,20,lambda a,q:1-.28*abs(sin(a)))
    for s2,(i,u) in zip((-1,1),kol):
        om=(s2*b*.125,0,b*.775);el=(s2*b*(.13-.02*abs(i)),-b*i*.62-.02,b*(.775+u*.62));di=(s2*b*.19,-b*i*.28,b*(.775+u*.36)-.02)
        kapsul(ten,om,di,b*.032,b*.026);kapsul(ten,di,el,b*.025,b*.019)
    ten.torna([(b*.03,b*.80),(b*.03,b*.87)],0,0,12);ten.torna([(.004,b*.848),(b*.036,b*.862),(b*.05,b*.89),(b*.054,b*.92),(b*.05,b*.955),(.004,b*.985)],0,-b*.006,16)
    sac.torna([(b*.05,b*.84),(b*.062,b*.89),(b*.061,b*.94),(b*.045,b*.98),(.004,b*.998)],0,b*.014,16,lambda a,q:1+.06*sin(7*a))
    for t,m in((ten,'ten'),(giy,renk),(sac,'sac')):t.v=eg(t.v);t.tasi(x,y,z,rot).ob(m,pid,False)
def bitir(NK,gunes=(-.55,-.62,.62),guc=4.2,gok=(.62,.74,.95),gg=.75,YOL=None):
    from bpy_extras.object_utils import world_to_camera_view as wc
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    if not any(n.type=='OUTPUT_WORLD' for n in w.node_tree.nodes):o=w.node_tree.nodes.new('ShaderNodeOutputWorld');w.node_tree.links.new(b.outputs[0],o.inputs[0])
    b.inputs[0].default_value=(*gok,1);b.inputs[1].default_value=gg
    l=bpy.data.lights.new('g','SUN');l.energy=guc;l.angle=.012;l.color=(1,.90,.74);o=bpy.data.objects.new('g',l);S.collection.objects.link(o);o.rotation_euler=mu.Vector(gunes).to_track_quat('Z','Y').to_euler()
    S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=orn;C.use_adaptive_sampling=False;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=4;C.diffuse_bounces=3;C.glossy_bounces=1;C.transmission_bounces=0
    S.render.film_transparent=True;S.render.resolution_x=round(1530*ol/100);S.render.resolution_y=round(2720*ol/100);S.view_settings.view_transform='Standard'
    V=S.view_layers[0];V.use_pass_normal=True;V.use_pass_z=True;V.use_pass_object_index=True;I=S.render.image_settings
    try:I.media_type='MULTI_LAYER_IMAGE'
    except Exception as e:print(e)
    I.file_format='OPEN_EXR_MULTILAYER';I.color_depth='16';S.render.use_file_extension=False
    bpy.context.view_layer.update();O={}
    for k,v in NK.items():q=wc(S,S.camera,mu.Vector(v));O[k]=[round(q.x*1530,1),round((1-q.y)*2720,1)]
    json.dump(O,open(f'{EX}/{ad}.json','w'));print('yuz',sum(len(o.data.polygons) for o in OB))
    if YOL is None:S.render.filepath=f'{EX}/{ad}.exr';bpy.ops.render.render(write_still=True);return
    S.render.use_persistent_data=True;n0,n1,NF=(int(q) for q in sys.argv[4:7]);c=S.camera
    for q in range(n0,n1):
        u=q/(NF-1);u=u*u*(3-2*u)*.6+u*.4;p,h,f=YOL(u);c.location=p;c.data.lens=f;c.rotation_euler=(mu.Vector(h)-mu.Vector(p)).to_track_quat('-Z','Y').to_euler()
        S.render.filepath=f'{EX}/{ad}_{q:03d}.exr'
        if not os.path.exists(S.render.filepath):bpy.ops.render.render(write_still=True)
