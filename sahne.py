"""5to3 tarzi 'alyuvar' filmi - Blender/Cycles. Kullanim:
python sahne.py SAHNE KARE_BAS KARE_SON ADIM TOPLAM OLCEK CIKTI [ORNEK]"""
import bpy,sys,math,json,os,time
import numpy as np
from mathutils import Vector,Matrix,Euler,noise
A=sys.argv; SC=A[1];F0,F1,ST,N=map(int,A[2:6]);OL=float(A[6]);OUT=A[7];SPP=int(A[8]) if len(A)>8 else 16
V=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'veri.npz'))
rng=np.random.default_rng(7)
BG=(.0032,.0058,.0135)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'
c.samples=SPP;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
c.max_bounces=int(os.environ.get('SEK','3'));c.diffuse_bounces=min(1,c.max_bounces);c.glossy_bounces=1;c.transmission_bounces=2;c.transparent_max_bounces=12;c.caustics_reflective=False;c.caustics_refractive=False
c.sample_clamp_indirect=4
S.render.use_persistent_data=True;S.render.resolution_x=1080;S.render.resolution_y=1920;S.render.resolution_percentage=int(OL*100)
S.view_settings.view_transform='Standard'; S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=93
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(*BG,1)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));S.collection.objects.link(cam);S.camera=cam;cam.data.clip_start=.05;cam.data.clip_end=5000
cam.data.sensor_fit='VERTICAL'
def lens(fov): cam.data.angle=math.radians(fov)
def bak(p,t,roll=0,dof=None,f=2.8):
    p=Vector(p);t=Vector(t); q=(t-p).to_track_quat('-Z','Y'); cam.location=p; cam.rotation_mode='QUATERNION'; cam.rotation_quaternion=q@Euler((0,0,roll)).to_quaternion()
    if dof is not None: cam.data.dof.use_dof=True;cam.data.dof.focus_distance=dof;cam.data.dof.aperture_fstop=f
def ss(a,b,x): x=max(0,min(1,(x-a)/(b-a)));return x*x*(3-2*x)
def lerp(a,b,t): return a+(b-a)*t
def linlin(h):
    h=h.lstrip('#');r=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(((x+.055)/1.055)**2.4 if x>.04 else x/12.92 for x in r)
FOG=[]
def mat(ad,renk,kenar=None,kg=.6,puruz=.35,yay=0,tane=0,tolc=1,sis=0,alfa=1,camsi=False,koyu=None,sis0=0,spec=.5,ic=0,attr=False,leke=None):
    """renk: ana, kenar: fresnel isik rengi, yay: emisyon, tane: bump, sis: uzaklik sisi"""
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links;n.clear()
    r=linlin(renk) if isinstance(renk,str) else renk
    P=n.new('ShaderNodeBsdfPrincipled');P.name='P';P.inputs['Base Color'].default_value=(*r,1);P.inputs['Roughness'].default_value=puruz;P.inputs['Specular IOR Level'].default_value=spec
    son=P.outputs[0]; lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.45
    rgb=n.new('ShaderNodeRGB');rgb.name='RENK';rgb.outputs[0].default_value=(*r,1);col=rgb.outputs[0]
    if attr:
        at=n.new('ShaderNodeVertexColor');at.layer_name='Col';col=at.outputs[0]
    if leke:
        tx=n.new('ShaderNodeTexCoord');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=leke[1];no.inputs['Detail'].default_value=3;L.new(tx.outputs['Object'],no.inputs['Vector'])
        mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=.42;mr.inputs[2].default_value=.62;L.new(no.outputs[0],mr.inputs[0])
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';L.new(mr.outputs[0],mx.inputs[0]);L.new(col,mx.inputs[6]);mx.inputs[7].default_value=(*linlin(leke[0]),1);col=mx.outputs[2]
    L.new(col,P.inputs['Base Color'])
    if ic or yay: L.new(col,P.inputs['Emission Color']);P.inputs['Emission Strength'].default_value=ic+yay
    if tane:
        tx=n.new('ShaderNodeTexCoord');vo=n.new('ShaderNodeTexNoise');vo.inputs['Scale'].default_value=tolc;vo.inputs['Detail'].default_value=4;L.new(tx.outputs['Object'],vo.inputs['Vector'])
        bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=tane;bu.inputs['Distance'].default_value=.3;L.new(vo.outputs[0],bu.inputs['Height']);L.new(bu.outputs[0],P.inputs['Normal'])
    if kenar:
        e=n.new('ShaderNodeEmission');e.name='KENAR';e.inputs[0].default_value=(*linlin(kenar),1);pw=n.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.2;L.new(lw.outputs['Facing'],pw.inputs[0])
        mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=kg;L.new(pw.outputs[0],mu.inputs[0]);L.new(mu.outputs[0],e.inputs[1])
        ad_=n.new('ShaderNodeAddShader');L.new(son,ad_.inputs[0]);L.new(e.outputs[0],ad_.inputs[1]);son=ad_.outputs[0]
    if alfa<1 or camsi:
        t=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');mx.name='ALFA'
        if camsi:
            mr=n.new('ShaderNodeMapRange');mr.name='CAM';L.new(lw.outputs['Facing'],mr.inputs[0]);mr.inputs[3].default_value=alfa;mr.inputs[4].default_value=min(1,alfa+.75);gl=n.new('ShaderNodeMath');gl.name='GEN';gl.operation='MULTIPLY';gl.inputs[1].default_value=1;L.new(mr.outputs[0],gl.inputs[0]);L.new(gl.outputs[0],mx.inputs[0])
        else: mx.inputs[0].default_value=alfa
        L.new(t.outputs[0],mx.inputs[1]);L.new(son,mx.inputs[2]);son=mx.outputs[0]
    if sis:
        cd=n.new('ShaderNodeCameraData');sb=n.new('ShaderNodeMath');sb.operation='SUBTRACT';sb.inputs[1].default_value=sis0;L.new(cd.outputs['View Distance'],sb.inputs[0])
        mr=n.new('ShaderNodeMath');mr.operation='MULTIPLY';mr.inputs[1].default_value=-sis;L.new(sb.outputs[0],mr.inputs[0]);ex=n.new('ShaderNodeMath');ex.operation='EXPONENT';L.new(mr.outputs[0],ex.inputs[0]);ex.use_clamp=True
        e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*BG,1);mx=n.new('ShaderNodeMixShader');L.new(ex.outputs[0],mx.inputs[0]);L.new(e.outputs[0],mx.inputs[1]);L.new(son,mx.inputs[2]);son=mx.outputs[0]
    o=n.new('ShaderNodeOutputMaterial');L.new(son,o.inputs[0]);return m
def mesh(ad,v,f,m=None,smooth=True,col=None):
    me=bpy.data.meshes.new(ad);v=np.asarray(v,np.float32);
    if isinstance(f,np.ndarray):
        k=f.shape[1];me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.astype(np.int32).ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32));me.update(calc_edges=True)
    else: me.from_pydata(v.tolist(),[],f)
    me.polygons.foreach_set('use_smooth',[smooth]*len(me.polygons))
    if col is not None:
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[col,np.ones(len(col))].astype(np.float32).ravel())
    if m: me.materials.append(m)
    return me
def ob(me,loc=(0,0,0),rot=(0,0,0),sc=1):
    o=bpy.data.objects.new(me.name,me);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=(sc,)*3 if np.isscalar(sc) else sc;return o
def alan(loc,hed,guc,boy,renk=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.energy=guc;l.size=boy;l.color=renk;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(hed)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
def gunes(yon,g,renk=(1,1,1),aci=20):
    l=bpy.data.lights.new('s','SUN');l.energy=g;l.color=renk;l.angle=math.radians(aci);o=bpy.data.objects.new('s',l);S.collection.objects.link(o);o.rotation_euler=Vector(yon).to_track_quat('-Z','Y').to_euler();return o
def kure(r=1,sub=3):
    import bmesh;b=bmesh.new();bmesh.ops.create_icosphere(b,subdivisions=sub,radius=r);v=np.array([x.co for x in b.verts]);f=np.array([[q.index for q in p.verts] for p in b.faces]);b.free();return v,f
# --- alyuvar profili (Evans-Fung, mikrometre) ---
R0=3.91
def prof(r):
    x=np.clip(r/R0,0,1);return .5*np.sqrt(np.clip(1-x*x,0,1))*(0.81+7.83*x*x-4.39*x**4)
def rbc(nr=22,na=64,a0=0,a1=2*math.pi):
    """donel yuzey; (r,ust/alt) profili; tam tur ya da yarim"""
    th=np.linspace(0,math.pi/2,nr);r=R0*np.sin(th);z=prof(r);r=np.r_[r,r[-2::-1]];z=np.r_[z,-z[-2::-1]]
    tam=abs(a1-a0-2*math.pi)<1e-6; an=np.linspace(a0,a1,na,endpoint=not tam);m=len(r)
    v=np.stack([np.outer(np.cos(an),r),np.outer(np.sin(an),r),np.tile(z,(na,1))],-1).reshape(-1,3)
    f=[]
    for i in range(na if tam else na-1):
        j=(i+1)%na
        for k in range(m-1): f.append((i*m+k,j*m+k,j*m+k+1,i*m+k+1))
    return v,np.array(f),(r,z)
KIR='#d3262b';PEM='#ff7a66'
def tup(pts,rad,m,seg=10,ad='tup'):
    cu=bpy.data.curves.new(ad,'CURVE');cu.dimensions='3D';cu.bevel_depth=1;cu.bevel_resolution=seg//2;cu.use_fill_caps=True
    sp=cu.splines.new('POLY');sp.points.add(len(pts)-1);sp.points.foreach_set('co',np.c_[pts,np.ones(len(pts))].astype(np.float32).ravel())
    rad=np.full(len(pts),rad) if np.isscalar(rad) else rad;sp.points.foreach_set('radius',np.asarray(rad,np.float32));sp.use_smooth=True
    cu.materials.append(m);o=bpy.data.objects.new(ad,cu);S.collection.objects.link(o);return o
def sec(n,kutu,ara,kabul=lambda p:True,dene=40000):
    pts=[];
    for _ in range(dene):
        p=np.array([rng.uniform(a,b) for a,b in kutu])
        if kabul(p) and (not pts or np.min(np.sum((np.array(pts)-p)**2,1))>ara*ara): pts.append(p)
        if len(pts)>=n:break
    return np.array(pts)
def rmat(o,r):o.rotation_euler=r
ANK={} # etiket noktalari
def anc(ad,p): ANK[ad]=Vector(p)
import types
# =================== SAHNELER: kur() + kare(u,t) ===================
def damar(kemik=False,son=False):
    """S1 / S9: damar icinde akis"""
    lens(62); Lz=230;Rv=21
    mk=mat('kan',KIR,PEM,.55,.32,ic=.10,sis=.016,sis0=10)
    v,f,_=rbc();me=mesh('rbc',v,f,mk)
    yol=lambda z:np.array([9*math.sin(z*.016),6*math.sin(z*.021+1),z])
    pts=sec(330 if not kemik else 120,[(-Rv,Rv),(-Rv,Rv),(0,Lz)],6.6 if not kemik else 9.5,lambda p:math.hypot(p[0],p[1])<Rv-4.2 and math.hypot(p[0],p[1])>2.6)
    hiz=rng.uniform(-1,1,len(pts));rot=rng.uniform(0,6.28,(len(pts),3));om=rng.normal(0,.5,(len(pts),3))
    obs=[ob(me,sc=rng.uniform(.93,1.05)) for _ in pts]
    if not kemik: # endotel duvar
        nz,na=300,150;zz=np.linspace(-20,Lz+90,nz);an=np.linspace(0,2*math.pi,na,endpoint=False)
        seeds=np.array([[a+ (i%2)*.5*2*math.pi/9,z] for i,z in enumerate(np.arange(-26,Lz+100,9.)) for a in np.linspace(0,2*math.pi,9,endpoint=False)])
        seeds+=rng.normal(0,1,seeds.shape)*[.09,1.2]
        vs=np.zeros((nz,na,3));
        for i,z in enumerate(zz):
            y=yol(z)
            d=np.sqrt((((an[:,None]-seeds[None,:,0]+math.pi)%(2*math.pi)-math.pi)*Rv*1.0)**2+((z-seeds[None,:,1])*.62)**2);d.sort(axis=1);e=d[:,1]-d[:,0]
            h=1.0*np.clip(e/3.5,0,1)**.5+1.0*np.exp(-(d[:,0]/2.1)**2)
            rr=Rv+1.2-h;vs[i]=np.c_[y[0]+rr*np.cos(an),y[1]+rr*np.sin(an),np.full(na,z)]
        i,j=np.meshgrid(np.arange(nz-1),np.arange(na),indexing='ij');q=np.stack([i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j],-1).reshape(-1,4)
        ob(mesh('duvar',vs.reshape(-1,3),q,mat('duvar','#8e3550','#ff8fa0',.25,.5,ic=.05,sis=.016,sis0=10,tane=.25,tolc=.9)))
    else: # ilik hucreleri
        mc=mat('ilik','#c98ab0','#ffd0e8',.5,.4,ic=.05,sis=.014,sis0=10,tane=.3,tolc=2,camsi=True,alfa=.30);mn=mat('cek','#4a2478','#b48cff',.4,.5,ic=.10,sis=.014,sis0=10,tane=.8,tolc=3)
        kv,kf=kure(1,4);kv=kv*(1+.07*np.array([noise.noise(Vector(p)*1.7) for p in kv]))[:,None];mc_=mesh('ilik',kv,kf,mc);mn_=mesh('cek',*kure(1,3),mn)
        mt=mat('yag','#e8b75a','#ffe6a8',.5,.25,ic=.06,sis=.014,sis0=10);yg=mesh('yag',kv,kf,mt)
        q=sec(760,[(-Rv-13,Rv+13),(-Rv-13,Rv+13),(-15,Lz)],6.9,lambda p:Rv+1.5<math.hypot(p[0],p[1])<Rv+12)
        for p in q:
            y=yol(p[2]);loc=(p[0]+y[0],p[1]+y[1],p[2]);r=rng.uniform(4.0,5.2);ro=rng.uniform(0,6,3)
            if rng.random()<.1: ob(yg,loc,ro,r*1.15)
            else:
                ob(mc_,loc,ro,r);ob(mn_,np.array(loc)-[*(p[:2]/math.hypot(*p[:2])*1.0),0],ro,r*rng.uniform(.48,.6))
    lu=[alan((0,0,0),(0,0,1),5200,9,(1,.93,.86)) for _ in range(1)];gunes((.2,-.9,.5),.55,(1,.75,.72));gunes((-.3,.8,.6),.35,(.5,.65,1))
    def kare(u,t):
        # t saniye; kamera ileri, hucreler kameraya dogru (kemik) ya da ondan hizli akar
        cz=30+ (9 if not kemik else 4)*t; k=yol(cz);h=yol(cz+30); 
        bak(k+[1.5*math.sin(t*.5),1.2*math.cos(t*.43),0],h,roll=.10*math.sin(t*.35),dof=26,f=1.2)
        lu[0].location=k+np.array([3,9,-4]);lu[0].rotation_euler=(Vector(h)-Vector(lu[0].location)).to_track_quat('-Z','Y').to_euler()
        for i,o in enumerate(obs):
            v0=(24 if not kemik else -21)
            z=cz-12+((pts[i,2]+ (v0-9*(not kemik)-4*kemik)*t+1.6*hiz[i]*math.sin(t*.8+i))%Lz);y=yol(z)
            r=math.hypot(pts[i,0],pts[i,1]);
            mn=(7.5 if not kemik else 9)*(1-ss(16,34,z-cz)); g=mn/r if r<mn else 1  # kamera onu acik
            o.location=(y[0]+pts[i,0]*g,y[1]+pts[i,1]*g,z);o.rotation_euler=rot[i]+om[i]*t
    return kare
def s1():return damar()
def s9():return damar(True)
def s2():
    """tek hucre, kesit, cekirdegin atilmasi"""
    lens(34)
    mk=mat('kan',KIR,PEM,.7,.28,ic=.10,tane=.08,tolc=1.3)
    mb=mat('kan2',KIR,PEM,.7,.28,ic=.10,tane=.08,tolc=1.3,alfa=.999)
    v,f,(r,z)=rbc(40,120,0,math.pi);arka=ob(mesh('arka',v,f,mk));v2=v.copy();v2[:,:2]*=-1;on=ob(mesh('on',v2,f,mb))
    # kesit yuzu y=0 duzleminde
    x=np.linspace(-R0*.985,R0*.985,241);h=prof(abs(x))*.955;ny=25;ys=np.linspace(-1,1,ny)
    kv=np.stack([np.tile(x[:,None],(1,ny)),np.full((241,ny),.02),h[:,None]*ys[None]],-1).reshape(-1,3);i,j=np.meshgrid(np.arange(240),np.arange(ny-1),indexing='ij');q=np.stack([i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1],-1).reshape(-1,4)
    mi=mat('ic','#7d0f18',None,puruz=.6,ic=.10);yuz=ob(mesh('kesit',kv,q,mi))
    # ic: hemoglobin tanecikleri
    sv,sf=kure(.085,2);mh=mat('hb','#ff5a4a','#ffd2b0',.5,.35,ic=.16);hm=mesh('hbk',sv,sf,mh);
    pp=[]
    while len(pp)<1500:
        a=rng.uniform(-R0*.97,R0*.97);b=rng.uniform(-1.3,1.3)
        if abs(b)<prof(abs(a))-.13 and (not pp or np.min(np.sum((np.array(pp)[:,::2]-[a,b])**2,1))>.0165): pp.append((a,rng.uniform(-.03,.05),b))
        elif rng.random()<.0004:break
    grp=[ob(hm,p,sc=rng.uniform(.85,1.12)) for p in pp]
    kok=bpy.data.objects.new('kok',None);S.collection.objects.link(kok)
    for o in [arka,on,yuz]+grp:o.parent=kok
    # cekirdek
    nv,nf=kure(1,5);nv=nv*(1+.10*np.array([noise.noise(Vector(p)*2.6) for p in nv]))[:,None]
    cek=ob(mesh('cek',nv,nf,mat('cek','#5a35a8','#c9b0ff',.8,.35,ic=.14,leke=('#2a1160',3.0),tane=.5,tolc=5,alfa=.999)))
    # arkaplan bulanik hucreler
    v3,f3,_=rbc();mbg=mat('bg',KIR,PEM,.4,.4,ic=.03,sis=.05,sis0=12);me=mesh('bg',v3,f3,mbg)
    bg=[ob(me,p,rng.uniform(0,6,3)) for p in sec(46,[(-26,26),(14,60),(-34,34)],9)]
    alan((-9,-14,13),(0,0,0),1500,7,(1,.95,.9));alan((13,-3,-8),(0,0,0),700,8,(.55,.65,1));alan((3,14,8),(0,0,0),900,6,(1,.6,.5))
    def kare(u,t):
        # 0-.42 donus; .42-.58 kesit acilir; .55-.8 cekirdek cikar
        d=ss(0,.46,u);kok.rotation_euler=(lerp(1.25,.32,ss(.1,.5,u)),lerp(.5,0,ss(.2,.5,u)),0)
        kok.rotation_euler.x+=.0; kok.rotation_euler=(lerp(2.2,.30,d),lerp(.7,.0,d),lerp(-1.2,.0,d))
        ac=ss(.44,.58,u);on.location=(0,-3.2*ac,-1.5*ac)
        mb.node_tree.nodes['ALFA'].inputs[0].default_value=.999*(1-ac);on.hide_render=ac>.995;yuz.hide_render=False
        for o in grp:o.hide_render=ac<=0
        c1=ss(.60,.86,u);p=lerp(np.array([2.45,-.35,0.]),np.array([5.2,-3.5,6.2]),c1);cek.location=(*p,);cek.scale=((lerp(1.12,1.35,ss(.6,.7,u)))*ss(.47,.58,u)+1e-3,)*3;cek.rotation_euler=(t*.4,t*.3,0)
        cek.hide_render=u<.47;cek.data.materials[0].node_tree.nodes['ALFA'].inputs[0].default_value=.999*(1-ss(.80,.93,u))
        z=ss(.86,1,u)**1.6;kk=lerp(np.array([0,-24,1.2]),np.array([-2.0,-4.2,.2]),z);hh=lerp(np.array([0,0,0.3]),np.array([-2.35,0,0.0]),ss(.8,.97,u))
        kk[1]+=lerp(5,0,ss(0,.35,u))*-1
        bak(kk,hh,dof=float(np.linalg.norm(kk-hh)),f=1.0 if z<.5 else 4)
        for i,o in enumerate(bg):o.rotation_euler=(i+t*.2,i*2+t*.15,i)
        anc('hucre',(3.6,0,-1.6));anc('cekirdek',cek.location+Vector((0,0,1.3)));anc('ic',(-2.4,-.1,.0))
    return kare
def hbmesh(k,m):
    vv=[];ff=[];cc=[];b=0;R={'A':linlin('#d83a3e'),'C':linlin('#c22c3a'),'B':linlin('#f08a5a'),'D':linlin('#e6744c')}
    for ch in 'ABCD':
        v=V[k+'v'+ch];f=V[k+'f'+ch];vv.append(v);ff.append(f+b);cc.append(np.tile(R[ch],(len(v),1)));b+=len(v)
    return mesh('hb',np.concatenate(vv),np.concatenate(ff),m,col=np.concatenate(cc))
def s3():
    """hemoglobin kalabaligi"""
    lens(52);m=mat('hb','#d83a3e','#ffc9a8',.40,.34,ic=.16,sis=.0060,sis0=60,attr=True);me=hbmesh('k',m)
    pts=sec(1100,[(-150,150),(-230,230),(-60,430)],62,dene=26000);ph=rng.uniform(0,6.28,(len(pts),6))
    obs=[ob(me) for _ in pts];o2v=mesh('su',*kure(1,2),mat('o2','#6fd3ff','#d5f4ff',.9,.3,ic=.6,sis=.007,sis0=45));mw=[]
    gunes((.5,.7,.6),4.2,(1,.94,.88));gunes((-.8,-.2,.3),1.0,(.45,.55,1));gunes((.1,-1,.1),.5,(1,.6,.5))
    def kare(u,t):
        cz=-150+lerp(0,185,u**.9);k=np.array([14*math.sin(t*.4),10*math.cos(t*.35),cz])
        bak(k,k+[6*math.sin(t*.3),0,60],roll=t*.035,dof=95,f=.35)
        for i,o in enumerate(obs):
            p=ph[i];q=pts[i].copy();r=math.hypot(q[0],q[1])
            mn=66*(1-ss(70,130,q[2]-cz));q[:2]*=(mn/max(r,1) if r<mn else 1)
            o.location=q+3.0*np.array([math.sin(t*1.7+p[0]),math.sin(t*1.5+p[1]),math.sin(t*1.9+p[2])]);o.rotation_euler=(p[3]+.45*math.sin(t*.9+p[0]),p[4]+.45*math.sin(t*.8+p[1]),p[5]+.5*math.sin(t*.7+p[2]))
        j=int(np.argmin(np.abs(pts[:,2]-(cz+120))+np.hypot(pts[:,0]-28,pts[:,1]-45)));anc('hb',obs[j].location)
    return kare
def s4():
    """tek hemoglobin: 4 demir, 4 oksijen"""
    lens(30);kok=bpy.data.objects.new('kok',None);S.collection.objects.link(kok)
    my=mat('yuz','#d83a3e','#ffc9a8',.5,.35,ic=.07,attr=True,alfa=.999);yz=ob(hbmesh('y',my));yz.parent=kok
    mt={k:mat('tup'+k,'#7a1526' if k in 'AC' else '#9a3a34','#ff9a8a',.55,.3,ic=.06) for k in 'ABCD'}
    ko={'A':linlin('#74172c'),'C':linlin('#74172c'),'B':linlin('#94402f'),'D':linlin('#94402f')};pa={'A':linlin('#e8303a'),'C':linlin('#e8303a'),'B':linlin('#ff8552'),'D':linlin('#ff8552')}
    mh=mat('hem','#ffb13d','#fff0c0',.5,.3,ic=.35);mf=mat('fe','#ff7a1a','#fff2c8',1.0,.2,ic=1.0);mo=mat('o2','#59c8ff','#e2f8ff',.9,.2,ic=.55)
    ks=mesh('at',*kure(1,3),mf);oks=mesh('o',*kure(1,3),mo);fes=[];o2=[]
    for ch in 'ABCD':
        tup(V['tup'+ch],1.25,mt[ch],10).parent=kok
        hp=V['hp'+ch]
        for a,b in V['hb'+ch]:tup(hp[[a,b]],.42,mh,6).parent=kok
        fe=V['fe'+ch];no=V['no'+ch];o=ob(ks,fe,sc=1.7);o.parent=kok;fes.append(o)
        yan=np.cross(no,[0.3,.2,.9]);yan/=np.linalg.norm(yan);e1=fe+no*2.5;e2=e1+no*1.0+yan*1.9
        dis=fe/np.linalg.norm(fe)
        yon=no*.6+dis;yon/=np.linalg.norm(yon)
        pr=[ob(oks,sc=1.45),ob(oks,sc=1.45)]
        for x in pr:x.parent=kok
        o2.append((pr,e1,e2,yon,dis))
    # ortamda yuzen oksijenler
    ser=[(rng.normal(0,1,3),rng.uniform(0,6.28,3)) for _ in range(46)];sob=[]
    for d,p in ser:sob.append((ob(oks,sc=1.2),ob(oks,sc=1.2)))
    alan((-60,-90,90),(0,0,0),150000,50,(1,.95,.9));alan((90,-20,-50),(0,0,0),60000,60,(.5,.62,1));alan((10,90,60),(0,0,0),80000,50,(1,.6,.5))
    gir=[.50,.57,.63,.69]
    def kare(u,t):
        kok.rotation_euler=(.25*math.sin(t*.25),0,-.5+t*.17);kok.rotation_euler.x+=.2
        al=1-ss(.13,.30,u);my.node_tree.nodes['ALFA'].inputs[0].default_value=.999*al;yz.hide_render=al<=.001
        d=lerp(205,172,ss(.0,.5,u))+30*ss(.93,1,u)*0;bak((0,-d,0),(0,0,-4),dof=d-12,f=.35)
        S_=bpy.context.view_layer;S_.update()
        for i,ch in enumerate('ABCD'):
            pr,e1,e2,yon,dis=o2[i];g=ss(gir[i]-.17,gir[i],u);w=(1-g);sap=np.array([math.sin(t*1.3+i),math.cos(t*1.1+i),math.sin(t+i*2)])*5*w
            of=yon*75*w**1.3+sap;pr[0].location=e1+of;pr[1].location=e2+of
            b=ss(gir[i]-.01,gir[i]+.07,u);nk=mt[ch].node_tree.nodes['RENK'].outputs[0];c0=lerp(np.array(ko[ch]),np.array(pa[ch]),b);nk.default_value=(*c0,1)
            par=math.exp(-((u-gir[i]-.02)/.025)**2);fes[i].scale=(1.7*(1+.5*par+.18*math.sin(t*3+i)*ss(.3,.36,u)*(1-b)),)*3
            anc('fe'+ch,kok.matrix_world@Vector(V['fe'+ch]))
        for (d,p),(a,b) in zip(ser,sob):
            dd=d/np.linalg.norm(d);q=dd*(46+22*abs(math.sin(p[0])))+5*np.sin(t*np.array([.9,1.1,.8])+p);q=q+dd*60*(1-ss(.28,.45,u));x=np.array([math.sin(t*2+p[1]),math.cos(t*2+p[1]),math.sin(t*1.4+p[2])]);x/=np.linalg.norm(x);a.location=q+x*1.1;b.location=q-x*1.1
        anc('o2',(kok.matrix_world@Vector(o2[1][0][0].location)))
    return kare
def s5():
    """1 milyar oksijen: hucre isikla dolar"""
    lens(34);v,f,_=rbc(40,120);m=mat('kan','#b01c28',PEM,.9,.3,ic=.16,camsi=True,alfa=.42);h=ob(mesh('rbc',v,f,m))
    mo=mat('o2','#59c8ff','#e2f8ff',.8,.3,ic=1.0);sv=mesh('o',*kure(.052,1),mo)
    n=2600;r=R0*.93*np.sqrt(rng.random(n));a=rng.uniform(0,6.28,n);z=prof(r)*.8*rng.uniform(-1,1,n);son=np.c_[r*np.cos(a),r*np.sin(a),z];dr=rng.normal(0,1,(n,3));dr/=np.linalg.norm(dr,axis=1)[:,None];ge=rng.uniform(.02,.62,n);uz=rng.uniform(7,15,n)
    # tek mesh icinde tum noktalar (hizli)
    bv,bf=kure(.05,2);nb=len(bv);F=(bf[None]+np.arange(n)[:,None,None]*nb).reshape(-1,3);me=mesh('o2s',np.zeros((n*nb,3)),F,mo);oo=ob(me)
    v3,f3,_=rbc();me2=mesh('bg',v3,f3,mat('bg',KIR,PEM,.4,.4,ic=.03,sis=.05,sis0=12));bg=[ob(me2,p,rng.uniform(0,6,3)) for p in sec(46,[(-26,26),(14,60),(-34,34)],9)]
    alan((-9,-14,13),(0,0,0),1400,7,(1,.95,.9));alan((13,-3,-8),(0,0,0),700,8,(.55,.65,1));alan((3,14,8),(0,0,0),1100,6,(1,.6,.5))
    def kare(u,t):
        R=Euler((1.0-.35*u,.25*math.sin(t*.4),t*.22)).to_matrix();h.rotation_euler=R.to_euler();Rn=np.array(R)
        k=np.clip((u-ge)/.26,0,1);k=k*k*(3-2*k);a0=t*.5*(1-k);w=(1-k)[:,None]
        p=(son+.03*np.sin(t*3+np.arange(n)[:,None]*[1,2,3]))@Rn.T+dr*uz[:,None]*w+np.c_[np.sin(a0*2+ge*20),np.cos(a0*2+ge*9),np.sin(a0+ge*30)]*w
        me.vertices.foreach_set('co',(p[:,None]+bv[None]*(1+.7*w[:,None])).astype(np.float32).ravel());me.update()
        c0=lerp(np.array(linlin('#7a1424')),np.array(linlin('#ff3b34')),ss(.1,.75,u));m.node_tree.nodes['RENK'].outputs[0].default_value=(*c0,1)
        d=lerp(27,23,u);bak((0,-d,0),(0,0,-.2),dof=d,f=1.2)
        for i,o in enumerate(bg):o.rotation_euler=(i+t*.2,i*2+t*.15,i)
    return kare
def s6():
    """kilcal damar: daralan boru, sekil degistiren alyuvar, dokuya oksijen"""
    lens(40)
    rt=lambda z:2.75+7.5*(1-ss(-15,-3,z)) # yaricap
    mt=mat('tup','#c25a70','#ffb0b8',.45,.4,ic=.07,tane=.25,tolc=1.4)
    nz,na=340,110;zz=np.linspace(-46,40,nz);an=np.linspace(math.pi*-.12,math.pi*1.12,na) # on (y<0) acik
    def kabuk(dr,sgn):
        vs=np.zeros((nz,na,3))
        for i,z in enumerate(zz):
            cek=0
            r=rt(z)+dr+ (.35*np.exp(-(((z%9)-4.5)/1.6)**2)*np.exp(-((np.sin(an*1.0+(z//9)*2.1)-.8)/.5)**2) if sgn>0 else 0)
            vs[i]=np.c_[r*np.cos(an),r*np.sin(an),np.full(na,z)]
        return vs
    ic_,ds=kabuk(.12,-1),kabuk(.62,1)
    i,j=np.meshgrid(np.arange(nz-1),np.arange(na-1),indexing='ij');q=np.stack([i*na+j,i*na+j+1,(i+1)*na+j+1,(i+1)*na+j],-1).reshape(-1,4)
    kap_=[]
    for e in (0,na-1):
        for k in range(nz-1):kap_.append((k*na+e,(k+1)*na+e,nz*na+(k+1)*na+e,nz*na+k*na+e))
    ob(mesh('kilcal',np.concatenate([ic_.reshape(-1,3),ds.reshape(-1,3)]),np.concatenate([q,q+nz*na,np.array(kap_)]),mt))
    # doku hucreleri
    kv,kf=kure(1,5);kv=kv*(1+.13*np.array([noise.noise(Vector(p)*1.5) for p in kv]))[:,None]
    md=mat('doku','#3f9a8c','#b8ffe9',.55,.42,ic=.06,sis=.03,sis0=36,camsi=True,alfa=.55,tane=.2,tolc=2);mn=mat('cek','#6a4bc0','#cbb8ff',.6,.4,ic=.12,sis=.03,sis0=36,leke=('#371f86',2.5))
    dm=mesh("doku",kv,kf,md);nm=mesh('cek',*kure(1,3),mn)
    pts=sec(260,[(-24,24),(-3,24),(-24,34)],6.1,lambda p:math.hypot(p[0],max(p[1],0))>rt(p[2])+5.3);dok=[]
    for p in pts:
        s=rng.uniform(3.5,4.1);ro=rng.uniform(0,6,3);dok.append(ob(dm,p,ro,s));ob(nm,p+rng.normal(0,.5,3),ro,s*.42)
    # alyuvarlar (kare basina bukulur)
    v0,f0,_=rbc(26,72);n=7;mk=[];rb=[]
    for i in range(n):
        m=mat('k%d'%i,KIR,PEM,.6,.28,ic=.12);mk.append(m);rb.append(ob(mesh('r%d'%i,v0,f0,m)))
    ar=9.6;mo=mat('o2','#59c8ff','#e2f8ff',.9,.3,ic=.9);bv,bf=kure(.17,2);nb=len(bv);no=520;F=(bf[None]+np.arange(no)[:,None,None]*nb).reshape(-1,3);om_=mesh('o2',np.zeros((no*nb,3)),F,mo);ob(om_)
    f_=rng.random(no);oz=rng.uniform(-1,22,no);oa=rng.uniform(-.15,math.pi+.15,no);oa=np.where(rng.random(no)<.55,np.where(rng.random(no)<.5,rng.uniform(-.35,.35,no),math.pi+rng.uniform(-.35,.35,no)),oa);uz=rng.uniform(4,11,no)
    alan((-14,-30,24),(0,0,2),5200,14,(1,.95,.9));alan((26,-14,-14),(0,0,0),2400,14,(.55,.7,1));alan((0,-26,-20),(0,0,-8),1500,12,(1,.8,.75))
    rho=np.hypot(v0[:,0],v0[:,1])
    def kare(u,t):
        for i in range(n):
            z=-25+((i*ar+7.0*t*.9)%(n*ar));o=rb[i]
            s=min(1,rt(z)*.90/R0);d=1-s;k=d/(1-2.75*.9/R0)
            v=v0.copy();v[:,:2]*=s; v[:,2]=v0[:,2]*(1+.35*k)-k*2.9*(rho/R0)**2+k*1.3
            tilt=(1-k);R=np.array(Euler((tilt*(1.0+.5*math.sin(t*.8+i*2)),tilt*.7*math.sin(t*.6+i),i+t*.2)).to_matrix());v=v@R.T
            wob=tilt*np.array([2.2*math.sin(i*2.4+1),1.5*math.cos(i*3.1),0]);o.data.vertices.foreach_set('co',(v+wob+[0,0,z]).astype(np.float32).ravel());o.data.update()
            b=ss(-2,24,z);c0=lerp(np.array(linlin('#ee2a2c')),np.array(linlin('#7c1430')),b);mk[i].node_tree.nodes['RENK'].outputs[0].default_value=(*c0,1)
        g=ss(.38,.55,u);ph=(f_+t*.16)%1;rr=2.3+uz*ph;gor=(ph<.97)*g*np.minimum(1,ph*8)*np.minimum(1,(1-ph)*4)
        p=np.c_[rr*np.cos(oa),rr*np.sin(oa)*.9-.6*(np.sin(oa)<.35),oz+ph*2+.4*np.sin(t*2+f_*40)];om_.vertices.foreach_set('co',(p[:,None]+bv[None]*gor[:,None,None]).astype(np.float32).ravel());om_.update()
        cz=lerp(-9,7,ss(.12,.6,u));d=lerp(39,34,ss(.1,.6,u));k=np.array([3*math.sin(t*.22),-d,cz+3]);bak(k,(0,0,cz),dof=d-1,f=.9)
        anc('dar',(2.9,0,1.0));anc('doku',(8,3,cz+7));anc('o2',(5.2,0,cz-3))
    return kare
def s7():
    """bir dakikalik tur: insan govdesi"""
    lens(28);mi=mat('insan','#1b3a63','#6fb4ff',.75,.4,ic=.03,camsi=True,alfa=.02);ob(mesh('insan',V['iv'],V['if'],mi))
    from math import sin,cos
    def eg(p,n=60):
        p=np.array(p,float);from scipy.interpolate import splprep,splev
        k=min(3,len(p)-1);tck,_=splprep(p.T,s=0,k=k);return np.array(splev(np.linspace(0,1,n),tck)).T
    H=np.array([.018,-.035,1.265])
    mA=mat('atar','#ff3a35','#ffb0a0',.6,.35,ic=.35);mB=mat('toplar','#4a6cff','#b8c6ff',.6,.35,ic=.30)
    def dal(p,r0,r1,m):e=eg(p);tup(e,np.linspace(r0,r1,len(e)),m,8);return e
    ao=dal([H,(.01,-.03,1.33),(.03,-.0,1.345),(.03,.02,1.28),(.018,.02,1.12),(.015,.02,.98)],.0105,.0085,mA)
    vc=dal([(-.02,.02,.98),(-.022,.02,1.12),(-.022,.005,1.22),H+[-.03,0,0]],.0085,.0105,mB)
    leg=None
    for sg in(-1,1):
        a=dal([(.015,.02,.98),(sg*.07,.0,.90),(sg*.105,0,.72),(sg*.112,.005,.5),(sg*.12,.015,.3),(sg*.125,.01,.08)],.0075,.003,mA);b=dal([(sg*.140,.012,.08),(sg*.138,.02,.3),(sg*.128,.01,.5),(sg*.122,.005,.72),(sg*.085,.005,.90),(-.02,.02,.98)],.003,.0075,mB)
        if sg==1:leg=(a,b)
        dal([(.02,-.005,1.345),(sg*.10,0,1.37),(sg*.2,.0,1.36),(sg*.27,.01,1.12),(sg*.345,-.03,.87),(sg*.365,-.035,.78)],.006,.002,mA);dal([(sg*.355,-.02,.78),(sg*.335,-.015,.87),(sg*.258,.02,1.12),(sg*.185,.01,1.34),(sg*.09,.01,1.355),(-.02,.0,1.32),H+[-.025,0,.02]],.002,.006,mB)
        dal([(.02,-.005,1.345),(sg*.03,0,1.42),(sg*.032,0,1.54),(sg*.04,-.01,1.66),(sg*.02,-.02,1.72)],.0055,.0015,mA);dal([(sg*.03,.02,1.72),(sg*.055,.01,1.64),(sg*.042,.01,1.52),(sg*.038,.01,1.42),(-.02,0,1.33)],.0015,.0055,mB)
        # akciger dallari
        for k in range(26):
            r=rng.normal(0,1,3);r/=np.linalg.norm(r);uç=np.array([sg*.092,0,1.27])+r*[.045,.045,.095];orta=np.array([sg*.05,0,1.275])+r*.012;dal([H,(H+orta)/2+[0,.02,.01],orta,uç],.004,.0009,mB if k%2 else mA)
        ey,ef=kure(1,4);ob(mesh('akc',ey*[.058,.062,.115]*(1-.25*np.clip(ey[:,2:3],0,1))+[sg*.093,.005,1.265],ef,mat('akc','#ff9ab0','#ffd5de',.45,.5,camsi=True,alfa=.05)))
    kv,kf=kure(1,4);kv=kv*(1+.1*np.array([noise.noise(Vector(p)*1.4) for p in kv]))[:,None];kv[:,0]*=1-.35*np.clip(-kv[:,2],0,1);kalp=ob(mesh('kalp',kv*[.034,.032,.043],kf,mat('kalp','#ff2f3a','#ffb0a0',.8,.3,ic=.4)),H,(0,.45,0))
    # yol: kalp->akciger->kalp->bacak->kalp
    ak=eg([H,(.05,-.02,1.285),(.10,-.01,1.32),(.115,0,1.25),(.07,0,1.24),H],80)
    YOL=np.concatenate([ak,ao,leg[0],leg[1],vc]);dd=np.r_[0,np.cumsum(np.linalg.norm(np.diff(YOL,axis=0),axis=1))];dd/=dd[-1];P=lambda s:np.array([np.interp(s%1,dd,YOL[:,k]) for k in range(3)])
    mg=mat('iz','#fff0a8','#ffffff',1,.3,ic=2.2);iz=[ob(mesh('iz%d'%i,*kure(1,2),mg)) for i in range(26)]
    gunes((.4,.8,-.4),1.6,(1,.95,.9));gunes((-.8,.3,-.2),.8,(.5,.65,1))
    def kare(u,t):
        s=lerp(0,1,ss(.02,.93,u)*.35+.65*max(0,min(1,(u-.02)/.91)))
        for i,o in enumerate(iz):
            q=max(0,s-i*.0035);o.location=P(q) if s<1 else P(.99999-i*.0035);o.scale=(.0125*(1-i/28)**1.2,)*3
        b=1+.09*max(0,math.sin(t*2*math.pi*1.1))**3;kalp.scale=(b,)*3
        a=lerp(-.45,.35,u);y=ss(.16,.5,u);d=lerp(1.45,4.1,y);z=lerp(1.27,.86,y);bak((d*sin(a),-d*cos(a),z+.05*d/4),(0,0,z))
        anc('kalp',H);anc('akc',(-.115,0,1.31));anc('hucre',iz[0].location)
    return kare
def s8():
    """makrofaj yasli alyuvari yutar"""
    lens(36);from skimage.measure import marching_cubes
    v0,f0,_=rbc(40,120);nz=np.array([noise.fractal(Vector(p)*.55+Vector((3,1,2)),1,2,3) for p in v0]);nr=np.array([(p/np.linalg.norm(p)) for p in v0]);v1=v0+nr*(nz*.55)[:,None]
    esk=ob(mesh('eski',v1,f0,mat('eski','#8c2a2e','#d08070',.45,.55,ic=.05,tane=.5,tolc=2,leke=('#5a1a26',.9))))
    mm=mat('mak','#a58ad8','#efe2ff',.65,.36,ic=.06,camsi=True,alfa=.66,tane=.35,tolc=1.1);mk=bpy.data.objects.new('mak',bpy.data.meshes.new('mak'));S.collection.objects.link(mk)
    nv,nf=kure(1,5);nv=nv*(1+.16*np.array([noise.noise(Vector(p)*1.8) for p in nv]))[:,None];nv[:,0]*=1+.0;cek=ob(mesh('cek',nv*[3.3,2.6,3.0],nf,mat('cek','#4a2a96','#b79cff',.5,.4,ic=.12,leke=('#2a1260',2.0))))
    gr=[(rng.normal(0,1,3),rng.uniform(.25,.6)) for _ in range(40)];gm=mesh('gran',*kure(1,3),mat('gran','#e59ad0','#ffe0f5',.6,.3,ic=.12));go=[]
    for d,r in gr:d=d/np.linalg.norm(d);go.append((ob(gm,sc=r),d))
    ge=np.arange(-14,14.01,.27);X,Y,Z=np.meshgrid(ge,ge,ge,indexing='ij');P=np.stack([X,Y,Z],-1).astype(np.float32)
    # sabit gurultu alani
    from scipy.ndimage import gaussian_filter
    g1=gaussian_filter(rng.normal(0,1,X.shape).astype(np.float32),5);g1/=g1.std();g2=gaussian_filter(rng.normal(0,1,X.shape).astype(np.float32),5);g2/=g2.std()
    v3,f3,_=rbc();me2=mesh('bg',v3,f3,mat('bg',KIR,PEM,.4,.4,ic=.03,sis=.035,sis0=30));bg=[ob(me2,p,rng.uniform(0,6,3)) for p in sec(60,[(-32,32),(16,70),(-44,44)],9)]
    alan((-14,-26,22),(0,0,0),4200,12,(1,.96,.93));alan((22,-8,-14),(0,0,0),2000,14,(.5,.62,1));alan((4,22,14),(0,0,0),3000,12,(1,.65,.75))
    def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
    def smax(a,b,k):return -smin(-a,-b,k)
    def kare(u,t):
        g=ss(.12,.80,u) # yutma
        ec=np.array([lerp(4.6,.9,g)+.0,-lerp(1.5,1.8,g),lerp(7.2,2.6,g)]);er=Euler((1.0+.2*t*(1-g),.4+.12*t*(1-g),.3));esk.location=ec;esk.rotation_euler=er;esk.scale=(lerp(1,.80,ss(.7,1,u)),)*3
        gv=np.array([-1.2,0,-2.6])
        yon=(ec-gv)/np.linalg.norm(ec-gv);q=P-gv;D=np.linalg.norm(q*np.array([1,1.05,1.02],np.float32),axis=-1)-(7.2+.25*g)
        # kollar: hedefin etrafinda halka seklinde yalanci ayaklar
        a1=np.cross(yon,[0,1,0]);a1/=np.linalg.norm(a1);a2=np.cross(yon,a1);uz=ss(.05,.5,u);kap=ss(.42,.80,u)
        for k in range(8):
            an=k*math.pi/4+.2;yo=a1*math.cos(an)+a2*math.sin(an);ta=ec-yon*2.5+yo*4.9
            top=ec+yon*lerp(-1,3.3,kap)*uz+yo*lerp(5.0,.9,kap)
            for A0,B0,ra,rb in((gv+yon*4+yo*4,ta,2.6,1.7),(ta,lerp(ta,top,uz),1.7,1.25)):
                dd=B0-A0;n2=max(1e-3,float(dd@dd));tt=np.clip(((P-A0.astype(np.float32))@dd.astype(np.float32))/n2,0,1);w=np.linalg.norm(P-A0.astype(np.float32)-tt[...,None]*dd.astype(np.float32),axis=-1)-(ra+(rb-ra)*tt);D=smin(D,w,1.5)
        # hucrenin cukuru
        Rm=np.array(er.to_matrix()).astype(np.float32);l=(P-ec.astype(np.float32))@Rm;rr=np.hypot(l[...,0],l[...,1]);cu=np.sqrt(np.maximum(rr-2.6,0)**2+l[...,2]**2)-(1.75);D=smax(D,-cu,.6)
        D=D+.24*(g1*math.cos(t*.9)+g2*math.sin(t*.9))
        v,f,_,_=marching_cubes(D,0,spacing=(.27,)*3);me=mesh('mak',v-14,f[:,::-1].copy(),mm);es=mk.data;mk.data=me;bpy.data.meshes.remove(es)
        cek.location=(-3.2,1.2,-4.6);cek.rotation_euler=(.2*math.sin(t*.4),.3,t*.08)
        for i,(o,d) in enumerate(go):
            p=gv+d*5.6;w=ec-p
            if np.linalg.norm(w)<3.6:p=p-w/np.linalg.norm(w)*(3.6-np.linalg.norm(w))
            o.location=p+.25*np.sin(t*1.2+i)
        d=lerp(60,52,u);bak((3*math.sin(t*.2),-d,3),(0.8,0,1.2),dof=d-5,f=.9)
        for i,o in enumerate(bg):o.rotation_euler=(i+t*.2,i*2+t*.15,i)
        anc('mak',(-6.4,-3,-4.5));anc('eski',ec)
    return kare
t0=time.time();kare=globals()[SC]();print('kur',round(time.time()-t0,1),flush=True)
from bpy_extras.object_utils import world_to_camera_view as wc
os.makedirs(OUT,exist_ok=True)
for fr in range(F0,F1,ST):
    p=f'{OUT}/{SC}_{fr:04d}.jpg'
    if os.path.exists(p) and os.path.getsize(p)>1000:continue
    t1=time.time();ANK.clear();kare(fr/max(1,N-1),fr/30);bpy.context.view_layer.update()
    S.cycles.seed=fr;S.render.filepath=p+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(p+'.tmp.jpg',p)
    json.dump({k:[round(q,4) for q in wc(S,cam,v)] for k,v in ANK.items()},open(p[:-3]+'json','w'));print(SC,fr,round(time.time()-t1,1),flush=True)
