"""Hikâye serisi ortak set: ağ kurucu, malzeme, ortam, eşyalar. kare(u,t) fonksiyonları keyframe'siz."""
import bpy,math,sys,os,random,numpy as np,time
from mathutils import Vector,Euler,Matrix
sc=bpy.context.scene;D=bpy.data;pi=math.pi
def lin(h,a=1):
    if not isinstance(h,str):return (*h[:3],a)
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return (*[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c],a)
def temiz():
    for o in list(D.objects):D.objects.remove(o,do_unlink=True)
sin,cos=math.sin,math.cos
def cl(x,a=0.,b=1.):return max(a,min(b,x))
def ss(x,a=0.,b=1.):q=cl((x-a)/(b-a));return q*q*(3-2*q)
def lp(a,b,k):return a+(b-a)*k
def lv(a,b,k):return tuple(lp(x,y,k) for x,y in zip(a,b))
def geri(x):  # taşmalı giriş
    x=cl(x);c=1.7;return 1+(c+1)*(x-1)**3+c*(x-1)**2
# ---------- malzeme
SIS={'c':'#dfe9f2','d':400.}
def mat(ad,c,r=.5,m=0.,e=None,eg=1.,tane=0.,tol=6.,lek=0.,lekc=None,coat=0.,cam=0.,sss=0.,isima=None,alfa=1.,sis=True,ezme=None):
    M=D.materials.new(ad);M.use_nodes=True;n=M.node_tree.nodes;L=M.node_tree.links;P=[x for x in n if x.type=='BSDF_PRINCIPLED'][0];O=[x for x in n if x.type=='OUTPUT_MATERIAL'][0];I=P.inputs
    I['Base Color'].default_value=lin(c);I['Roughness'].default_value=r;I['Metallic'].default_value=m;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12
    if cam:I['Transmission Weight'].default_value=cam;I['IOR'].default_value=1.08
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.3,.15,.1);I['Subsurface Scale'].default_value=.3
    I['Alpha'].default_value=alfa
    I['Emission Color'].default_value=lin(e or c);I['Emission Strength'].default_value=eg if e else 0.
    if lek or tane:
        tc=n.new('ShaderNodeTexCoord');no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=tol;no.inputs['Detail'].default_value=6;no.inputs['Roughness'].default_value=.62
        if ezme:mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=ezme;L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs['Vector'])
        else:L.new(tc.outputs['Object'],no.inputs['Vector'])
        if lek:
            mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=.38;mr.inputs[2].default_value=.66;L.new(no.outputs['Fac'],mr.inputs[0]);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=lin(c);b=lin(lekc or c);mx.inputs[7].default_value=b if lekc else(b[0]*.45,b[1]*.45,b[2]*.45,1);mm=n.new('ShaderNodeMath');mm.operation='MULTIPLY';mm.inputs[1].default_value=lek;L.new(mr.outputs[0],mm.inputs[0]);L.new(mm.outputs[0],mx.inputs[0]);L.new(mx.outputs[2],I['Base Color'])
        if tane:bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=tane;bu.inputs['Distance'].default_value=.6/tol;L.new(no.outputs['Fac'],bu.inputs['Height']);L.new(bu.outputs[0],I['Normal'])
    if sis and SIS['d']<9e3:
        cd=n.new('ShaderNodeCameraData');q=n.new('ShaderNodeMath');q.operation='DIVIDE';q.inputs[1].default_value=-SIS['d'];L.new(cd.outputs['View Distance'],q.inputs[0]);ex=n.new('ShaderNodeMath');ex.operation='EXPONENT';L.new(q.outputs[0],ex.inputs[0]);iv=n.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L.new(ex.outputs[0],iv.inputs[1]);lpn=n.new('ShaderNodeLightPath');mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(iv.outputs[0],mu.inputs[0]);L.new(lpn.outputs['Is Camera Ray'],mu.inputs[1]);em=n.new('ShaderNodeEmission');em.inputs[0].default_value=lin(SIS['c']);em.inputs[1].default_value=SIS.get('g',1.);ms=n.new('ShaderNodeMixShader');L.new(mu.outputs[0],ms.inputs[0]);L.new(P.outputs[0],ms.inputs[1]);L.new(em.outputs[0],ms.inputs[2]);L.new(ms.outputs[0],O.inputs[0])
    return M
def pr(M):return [x for x in M.node_tree.nodes if x.type=='BSDF_PRINCIPLED'][0].inputs
def isik(M,g,c=None):
    p=pr(M);p['Emission Strength'].default_value=g
    if c:p['Emission Color'].default_value=lin(c)
def renk(M,a,b,k):
    a,b=lin(a),lin(b);p=pr(M)['Base Color']
    c=(*[lp(a[i],b[i],k) for i in range(3)],1)
    if p.is_linked:p.links[0].from_node.inputs[6].default_value=c
    else:p.default_value=c
# ---------- ağ
class G:
    def __init__(o):o.v=[];o.f=[];o.m=[];o.n=0
    def ekle(o,v,f,m=0,yer=(0,0,0),rot=(0,0,0),ol=1.):
        v=np.asarray(v,float)*np.asarray(ol,float)
        if any(rot):v=v@np.array(Euler(rot).to_matrix()).T
        o.v.append(v+np.asarray(yer,float));o.f+=[[i+o.n for i in q] for q in f];o.m+=[m]*len(f) if np.isscalar(m) else list(m);o.n+=len(v);return o
    def kutu(o,c,s,m=0,rot=(0,0,0)):
        x,y,z=[q/2 for q in s];v=[(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)];return o.ekle(v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,c,rot)
    def torna(o,p,c=(0,0,0),rot=(0,0,0),n=32,m=0,a0=0,a1=2*pi,ol=1.):
        """p: (r,z) profil; m tek ya da halka başına"""
        tam=abs(a1-a0-2*pi)<1e-6;k=n if tam else n+1;v=[(r*cos(a0+(a1-a0)*i/n),r*sin(a0+(a1-a0)*i/n),z) for r,z in p for i in range(k)];f=[];mm=[]
        for j in range(len(p)-1):
            for i in range(n):
                a,b=j*k+i,j*k+(i+1)%k;f.append((a,b,b+k,a+k));mm.append(m if np.isscalar(m) else m[j])
        return o.ekle(v,f,mm,c,rot,ol)
    def sil(o,c,r,h,m=0,rot=(0,0,0),n=32):return o.torna([(1e-3,-h/2),(r,-h/2),(r,h/2),(1e-3,h/2)],c,rot,n,m)
    def kure(o,c,r,m=0,n=20,ol=1.,rot=(0,0,0),z0=-1,z1=1):
        a0,a1=math.asin(z0),math.asin(z1);k=n//2;return o.torna([(max(1e-4,r*cos(a0+(a1-a0)*i/k)),r*sin(a0+(a1-a0)*i/k)) for i in range(k+1)],c,rot,n,m,ol=ol)
    def boru(o,P,r,m=0,n=12,kapa=True):
        P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9;u=np.array([0,0,1.]) if abs(T[0][2])<.9 else np.array([1.,0,0]);X=np.cross(u,T[0]);X/=np.linalg.norm(X);v=[];r=np.broadcast_to(r,(len(P),))
        for p,t_,q in zip(P,T,r):
            X=X-t_*np.dot(X,t_);X/=np.linalg.norm(X);Y=np.cross(t_,X);v+=[p+q*(cos(2*pi*i/n)*X+sin(2*pi*i/n)*Y) for i in range(n)]
        f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]
        if kapa:f+=[tuple(range(n))[::-1],tuple(range((len(P)-1)*n,len(P)*n))]
        return o.ekle(v,f,m)
    def levha(o,pts,h,m=0,c=(0,0,0),rot=(0,0,0),mk=None):
        """düz çokgen (x,z) → y kalınlıklı"""
        n=len(pts);v=[(x,-h/2,z) for x,z in pts]+[(x,h/2,z) for x,z in pts];return o.ekle(v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i+n,(i+1)%n+n,(i+1)%n,i) for i in range(n)],[m,m]+[m if mk is None else mk]*n,c,rot)
    def ag(o,ad,ms,kose=0.,duz=False,aci=40):
        me=D.meshes.new(ad);me.from_pydata(np.concatenate(o.v).tolist(),[],o.f);
        for m in(ms if isinstance(ms,(list,tuple)) else [ms]):me.materials.append(m)
        me.polygons.foreach_set('material_index',o.m);me.polygons.foreach_set('use_smooth',[not duz]*len(o.f))
        if not duz:me.set_sharp_from_angle(angle=math.radians(aci))
        me.update();me['kose']=kose;return me
    def nes(o,ad,ms,kose=0.,**k):return nes(o.ag(ad,ms,kose,**k))
def nes(me,yer=(0,0,0),rot=(0,0,0),ol=1.):
    b=D.objects.new(me.name,me);sc.collection.objects.link(b);b.location=yer;b.rotation_euler=rot;b.scale=(ol,)*3 if np.isscalar(ol) else ol
    if me.get('kose',0):
        d=b.modifiers.new('b','BEVEL');d.width=me['kose'];d.segments=2;d.limit_method='ANGLE';d.harden_normals=False
    return b
def egri(pts,n=60):
    """Catmull-Rom"""
    P=np.asarray(pts,float);P=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]];k=len(P)-3;o=[]
    for q in np.linspace(0,k-1e-6,n):
        i=int(q);w=q-i;a,b,c,d=P[i:i+4];o.append(.5*(2*b+(c-a)*w+(2*a-5*b+4*c-d)*w*w+(3*b-a-3*c+d)*w**3))
    return np.array(o)
def kose_yol(pts,r=.4,n=8):
    """dik dönüşleri yuvarlatılmış boru yolu"""
    P=[np.asarray(p,float) for p in pts];o=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        d1=(a-b);d2=(c-b);q=min(r,np.linalg.norm(d1)/2,np.linalg.norm(d2)/2);s=b+d1/np.linalg.norm(d1)*q;e=b+d2/np.linalg.norm(d2)*q
        for i in range(n+1):w=i/n;o.append((1-w)**2*s+2*w*(1-w)*b+w*w*e)
    o.append(P[-1]);return np.array(o)
def yolda(P,k):
    P=np.asarray(P);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=cl(k)*s[-1];return np.array([np.interp(q,s,P[:,i]) for i in range(3)])
def yazi(s,b,m,yer,rot=(pi/2,0,0),kal=.02):
    c=D.curves.new('y','FONT');c.body=s;c.size=b;c.extrude=kal;c.bevel_depth=kal*.3;c.align_x='CENTER';c.align_y='CENTER'
    if FONT:c.font=FONT
    c.materials.append(m);o=D.objects.new('y',c);sc.collection.objects.link(o);o.location=yer;o.rotation_euler=rot;return o
FONT=None
_f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'yazi.ttf')
# ---------- ortam, kamera, render
kam=None
def bak(p,h,mm=30,odak=None,f=5.6,eg=0):
    p,h=Vector(p),Vector(h);kam.location=p;q=(h-p).to_track_quat('-Z','Y');kam.rotation_euler=(q@Euler((0,0,eg)).to_quaternion()).to_euler();kam.data.lens=mm
    kam.data.dof.use_dof=odak is not None
    if odak is not None:kam.data.dof.focus_distance=odak if not isinstance(odak,tuple) else (Vector(odak)-p).length;kam.data.dof.aperture_fstop=f
ORT={'gun':dict(ust='#2f7ad6',alt='#bfe0f7',g=.95,gunes='#fff0d6',gg=4.2,aci=(math.radians(48),0,math.radians(38)),sis='#b9d8f0',sg=.9),
     'aksam':dict(ust='#2b3f86',alt='#ff9d63',g=.55,gunes='#ff9a55',gg=2.6,aci=(math.radians(80),0,math.radians(55)),sis='#e59a7a',sg=.5),
     'gece':dict(ust='#0b1436',alt='#34508f',g=.9,gunes='#9db8ff',gg=1.3,aci=(math.radians(50),0,math.radians(-40)),sis='#23376b',sg=.4)}
def ortam(ad='gun',sis=420.,bulut=True):
    global kam
    A=ORT[ad];SIS.update(c=A['sis'],d=sis,g=A['sg']);w=D.worlds.new('w');sc.world=w;w.use_nodes=True;n=w.node_tree.nodes;L=w.node_tree.links;bg=[x for x in n if x.type=='BACKGROUND'][0];tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');L.new(tc.outputs['Generated'],sp.inputs[0]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=lin(A['alt']);r.color_ramp.elements[1].color=lin(A['ust']);r.color_ramp.elements[0].position=.0;r.color_ramp.elements[1].position=.55;L.new(sp.outputs[2],r.inputs[0]);src=r.outputs[0]
    if bulut:
        mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.3,1.3,4.5);L.new(tc.outputs['Generated'],mp.inputs[0]);no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.6;no.inputs['Detail'].default_value=8;L.new(mp.outputs[0],no.inputs['Vector']);mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=.52;mr.inputs[2].default_value=.74;mr.inputs[4].default_value=.8 if ad!='gece' else .25;L.new(no.outputs['Fac'],mr.inputs[0]);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';L.new(mr.outputs[0],mx.inputs[0]);L.new(src,mx.inputs[6]);mx.inputs[7].default_value=lin({'gun':'#ffffff','aksam':'#ffc49a','gece':'#5a6fa8'}[ad]);src=mx.outputs[2]
    L.new(src,bg.inputs[0]);bg.inputs[1].default_value=A['g']
    s=D.lights.new('gunes','SUN');s.energy=A['gg'];s.color=lin(A['gunes'])[:3];s.angle=math.radians(2.5);o=D.objects.new('gunes',s);sc.collection.objects.link(o);o.rotation_euler=A['aci']
    c=D.cameras.new('k');kam=D.objects.new('k',c);sc.collection.objects.link(kam);sc.camera=kam;c.clip_end=3000;c.clip_start=.02;return bg,o
def lamba(yer,g,c='#ffd9a0',b=.5,hedef=None,tip='AREA'):
    l=D.lights.new('l',tip);l.energy=g;l.color=lin(c)[:3]
    if tip=='AREA':l.size=b
    else:l.shadow_soft_size=b
    o=D.objects.new('l',l);sc.collection.objects.link(o);o.location=yer
    if hedef is not None:o.rotation_euler=(Vector(hedef)-Vector(yer)).to_track_quat('-Z','Y').to_euler()
    return o
def gur2(x,y,s=1.,t=0):
    return (np.sin(x*.7*s+1.3+t)+np.sin(y*.9*s+.4+2.1*np.sin(x*.31*s))+.6*np.sin((x+y)*1.7*s+t)+.4*np.sin((x-1.3*y)*2.9*s))/3
def yer(c='#5f8f3a',lek='#86a94a',b=600,duz=60):
    n=121;q=np.linspace(-1,1,n);q=np.sign(q)*np.abs(q)**2.2*b;X,Y=np.meshgrid(q,q,indexing='ij');R=np.hypot(X,Y);Z=np.clip((R-duz*1.4)/220,0,1)**1.3*(28+26*gur2(X,Y,.016))-.02;v=np.c_[X.ravel(),Y.ravel(),Z.ravel()];f=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(n-1) for j in range(n-1)]
    return G().ekle(v,f).nes('yer',mat('yer',c,.95,lek=.8,lekc=lek,tol=.35,tane=.3))
def cimen(x0,x1,y0,y1,n=5000,h=.22,renkler=('#5b9134','#7fae42','#a3bd57'),bos=lambda x,y:False,tohum=1):
    g=np.random.default_rng(tohum);v=[];f=[];m=[];b=0
    for _ in range(n):
        x,y=g.uniform(x0,x1),g.uniform(y0,y1)
        if bos(x,y):continue
        k=int(g.integers(3))
        for _ in range(5):
            a=g.uniform(0,2*pi);w=.018*h/.22;l=h*g.uniform(.6,1.3);e=l*g.uniform(.2,.7);dx,dy=cos(a),sin(a);px,py=x+g.normal(0,.05),y+g.normal(0,.05);v+=[(px-dy*w,py+dx*w,0),(px+dy*w,py-dx*w,0),(px+dx*e*.4+dy*w*.7,py+dy*e*.4-dx*w*.7,l*.6),(px+dx*e*.4-dy*w*.7,py+dy*e*.4+dx*w*.7,l*.6),(px+dx*e,py+dy*e,l)];f+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)];m+=[k,k];b+=5
    if v:return G().ekle(v,f,m).nes('cimen',[mat('c%d'%i,c,.7) for i,c in enumerate(renkler)],duz=True)
_ag={}
def agac_ag(k):
    if k in _ag:return _ag[k]
    g=np.random.default_rng(k);q=G();q.boru([(0,0,0),(.05,.03,1.2),(-.05,.05,2.6)],np.array([.22,.16,.1]),0,8)
    for i in range(9):
        a=g.uniform(0,2*pi);r=g.uniform(0,1.1);c=np.array([r*cos(a),r*sin(a),2.6+g.uniform(0,2.2)]);s=G().kure((0,0,0),1.,0,14);v=s.v[0];d=1+.16*np.sin(v[:,0]*5+i)+.14*np.sin(v[:,1]*6+v[:,2]*4)+.07*np.sin(v[:,2]*13+v[:,0]*11);q.ekle(v*d[:,None]*g.uniform(.75,1.2),s.f,1+i%2,c)
    _ag[k]=q.ag('agac',[mat('govde','#6b4a30',.9),mat('yap1','#3f7a35',.8,tane=.9,tol=5,lek=.6,lekc='#79a83f'),mat('yap2','#558f3a',.8,tane=.9,tol=5,lek=.6,lekc='#92b84a')]);return _ag[k]
def agaclar(n=60,r0=45,r1=150,tohum=2,bos=lambda x,y:False):
    g=np.random.default_rng(tohum)
    for _ in range(n):
        a=g.uniform(0,2*pi);r=lp(r0,r1,g.random()**.7);x,y=r*cos(a),r*sin(a)
        if bos(x,y):continue
        R=r;z=max(0,(R-84)/220)**1.3*(28+26*float(gur2(x,y,.016)));nes(agac_ag(int(g.integers(4))),(x,y,z-.1),(0,0,g.uniform(0,6)),g.uniform(.9,1.7))
def tohum_kar(i,k=0):return math.modf(abs(sin(i*127.1+k*311.7)*43758.5453))[0]
# ---------- yemek
def yemekler():
    KA,BE,KI=mat('kabuk','#2f7a34',.35,lek=.9,lekc='#7fb956',tol=9,coat=.5,ezme=(1,1,.2)),mat('beyaz','#eef2cf',.5),mat('kirmizi','#e8463c',.35,tane=.2,tol=14,coat=.3)
    def dilim():
        q=G();n=18;A=[pi*1.08+pi*.84*i/n for i in range(n+1)];R=[1.,.93,.87,.62];hl=.16
        v=[(r*cos(a),y*(1 if j<3 else .7),r*sin(a)+.75) for j,r in enumerate(R) for y in(-hl,hl) for a in A];k=n+1
        def id_(j,s,i):return (j*2+s)*k+i
        f=[];m=[]
        for i in range(n):
            f+=[(id_(0,0,i),id_(0,1,i),id_(0,1,i+1),id_(0,0,i+1))];m+=[0]
            for j in range(3):
                for s in(0,1):q_=(id_(j,s,i),id_(j,s,i+1),id_(j+1,s,i+1),id_(j+1,s,i));f.append(q_ if s==0 else q_[::-1]);m.append((1 if j else 0,1,2)[j] if j else 0)
            f.append((id_(3,0,i),id_(3,0,i+1),id_(3,1,i+1),id_(3,1,i)));m.append(2)
        for i in(0,n):
            for j in range(3):f.append((id_(j,0,i),id_(j,1,i),id_(j+1,1,i),id_(j+1,0,i)));m.append(min(j,2))
        return q.ekle(v,f,m).ag('karpuz',[KA,BE,KI],aci=50)
    def ekmek():
        p=[(-.42,-.5),(.42,-.5),(.44,.1),(.55,.22),(.5,.42),(.3,.52),(0,.55),(-.3,.52),(-.5,.42),(-.55,.22),(-.44,.1)];p2=[(x*.88,z*.88) for x,z in p];return G().levha(p,.2,0).levha(p2,.215,1).ag('ekmek',[mat('kab','#a8662c',.7,tane=.4,tol=9),mat('ic','#f0d9a6',.85,tane=.9,tol=16,lek=.3,lekc='#d9b679')],.03)
    def elma():
        return G().torna([(.01,-.5),(.3,-.5),(.36,-.38),(.2,-.2),(.14,0),(.2,.22),(.36,.38),(.3,.5),(.01,.42)],m=[0,0,1,1,1,1,0,0],n=20).boru([(0,0,.42),(.04,0,.62),(.12,0,.75)],.03,2,6).ag('elma',[mat('elk','#c9312b',.3,coat=.6),mat('eli','#f4e6b4',.6,lek=.6,lekc='#c99b52',tol=6),mat('sap','#5a3a20',.8)])
    def domates():return G().kure((0,0,0),.42,0,22,ol=(1,1,.82)).torna([(.01,.36),(.22,.35),(.26,.30)],m=1,n=5).ag('dom',[mat('dk','#dd3a25',.25,coat=.8),mat('dy','#3f8a35',.6)])
    def havuc():return G().torna([(.01,-.7),(.06,-.62),(.15,.1),(.17,.4),(.1,.5),(.01,.5)],m=0,n=14).boru([(0,0,.5),(.06,.02,.8),(.2,.05,1.)],.03,1,6).boru([(0,0,.5),(-.06,.02,.75),(-.16,-.05,.95)],.03,1,6).ag('hav',[mat('ht','#ef8322',.45,tane=.2,tol=9,ezme=(1,1,3)),mat('hy','#4c9a3a',.6)])
    def portakal():return G().kure((0,0,0),.45,0,22,z0=-1,z1=.1).kure((0,0,0),.40,1,22,z0=-1,z1=.1).ag('por',[mat('pk','#f39a1f',.4,tane=.3,tol=30,coat=.3),mat('pi','#fbeecb',.8)])
    def yumurta():return G().kure((0,0,0),.33,0,18,z0=-1,z1=.15,ol=(1,1,1.25)).kure((0,0,0),.30,1,18,z0=-1,z1=.15,ol=(1,1,1.25)).ag('yum',[mat('yk','#ecc9a0',.5),mat('yi','#fffaf0',.4)])
    def muz():
        q=G()
        for i in range(3):a=2*pi*i/3;q.boru(egri([(0,0,.5),(.12*cos(a),.12*sin(a),.3),(.42*cos(a),.42*sin(a),.05),(.7*cos(a),.7*sin(a),-.18)],12),np.linspace(.13,.05,12),0,7)
        return q.boru([(0,0,.45),(0,0,.75)],.06,1,7).ag('muz',[mat('mk','#f2cf3a',.5,lek=.7,lekc='#7a5a22',tol=7),mat('mu','#6b5426',.7)])
    return [dilim(),ekmek(),elma(),domates(),havuc(),portakal(),yumurta(),muz()]
def kova(c='#3f8fd6'):
    return G().torna([(.01,0),(.52,0),(.68,1.15),(.74,1.15),(.74,1.22),(.63,1.22),(.5,.06),(.01,.06)],m=0,n=40).boru([(.72*cos(a),0,1.1-.62*sin(a)) for a in np.linspace(0,pi,24)],.025,1,8).ag('kova',[mat('kov',c,.35,coat=.4),mat('tel','#c9ced4',.3,1.)])
# ---------- tesis
YES,TUR,KRE,GRI='#2f8f57','#f08a24','#efe6d2','#9aa3ab'
CORBA=lambda:mat('corba','#8a5a24',.28,tane=.5,tol=2.2,lek=.6,lekc='#b98237',coat=.7)
def tank(kesik=True,r=6.,h=5.,a0=None,a1=None):
    """kesik: ön (−y) dilim açık"""
    A0,A1=(a0,a1) if a0 is not None else((-pi*.12,pi*1.12) if kesik else(0,2*pi));q=G();q.torna([(r-.35,0),(r,0),(r,h),(r+.12,h),(r+.12,h+.25),(r-.4,h+.25),(r-.4,h),(r-.35,h),(r-.35,0)],m=[1,0,2,2,2,2,2,1],n=72,a0=A0,a1=A1)
    for z in(1.2,2.5,3.8):q.torna([(r,z-.06),(r+.07,z-.06),(r+.07,z+.06),(r,z+.06)],m=2,n=72,a0=A0,a1=A1)
    if kesik:
        for a in(A0,A1):q.ekle([((r-.35)*cos(a),(r-.35)*sin(a),0),(r*cos(a),r*sin(a),0),(r*cos(a),r*sin(a),h),((r-.35)*cos(a),(r-.35)*sin(a),h)],[(0,1,2,3)],3)
    q.torna([(.01,.07),(r-.02,.07),(r-.02,.0)],m=4,n=64)
    n=30
    for i in range(n):
        a=A0+(A1-A0)*(i+.5)/n;q.kutu(((r+.04)*cos(a),(r+.04)*sin(a),h/2),(.1,.16,h),2,(0,0,a))
    return q.nes('tank',[mat('tdis',YES,.45,lek=.25,lekc='#25744a',tol=1.2,coat=.2),mat('tic','#b9b4a6',.8,lek=.4,tol=1.),mat('tcem','#d6dde0',.35,.7),mat('tkes',TUR,.5),mat('ttab','#8d8779',.9)])
class Corba:
    """dalgalı çorba: üst yüz + kesik ön yüz (y=yk düzleminde)"""
    def __init__(o,r=5.6,yk=None,m=None):
        o.r=r;n=56;k=16;A=np.linspace(0,2*pi,n,endpoint=False);R=np.linspace(.02,1,k)*r;o.X=(R[:,None]*np.cos(A)).ravel();Y=(R[:,None]*np.sin(A)).ravel();o.yk=yk if yk is not None else -99;o.Y=np.maximum(Y,o.yk);f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)];o.N=len(o.X);v=np.c_[o.X,o.Y,0*o.X]
        o.w=0;o.alt=.03
        if yk is not None:
            w=math.sqrt(r*r-yk*yk);o.w=48;o.q=np.linspace(-w,w,48);b=o.N;v=np.r_[v,np.c_[o.q,0*o.q+yk,0*o.q],np.c_[o.q,0*o.q+yk,0*o.q]];f+=[(b+i+48,b+i+49,b+i+1,b+i) for i in range(47)]
        o.o=G().ekle(v,f).nes('corba',m or CORBA());o.v=v
    def kur(o,z,t,g=.06,hiz=2.):
        v=o.v.copy();v[:o.N,2]=z+g*gur2(o.X,o.Y,1.6,t*hiz)
        if o.w:v[o.N:o.N+48,2]=z+g*gur2(o.q,0*o.q+o.yk,1.6,t*hiz);v[o.N+48:,2]=o.alt
        o.o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());o.o.data.update()
class Kubbe:
    """gaz örtüsü: kabar(k) 0 çökük … 1 balon"""
    def __init__(o,r=6.,z=5.2,kesik=False,c='#4fb06f'):
        n=96;k=22;A=np.linspace(-pi*.12,pi*1.12,n) if kesik else np.linspace(0,2*pi,n,endpoint=False);R=np.linspace(0.01,1,k);o.r,o.z=r,z;o.R,o.A=np.meshgrid(R,A,indexing='ij');f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n-1 if kesik else n)];o.o=G().ekle(np.zeros((k*n,3)),f).nes('kubbe',mat('kub',c,.38,tane=.12,tol=1.4,coat=.35),aci=80);o.kur(0.)
    def kur(o,k,dz=0.,t=0):
        z=o.z+dz+np.sqrt(np.clip(1-o.R**2,0,1))*o.r*lp(.10,.62,k)*(1+.012*np.sin(o.A*16)*(1-k*.4))-(1-k)*.28*np.abs(np.sin(o.A*8))*np.sin(o.R*pi)*(1-.0*k)+.02*np.sin(o.A*3+t*3);v=np.stack([o.R*o.r*np.cos(o.A),o.R*o.r*np.sin(o.A),z],-1);o.o.data.vertices.foreach_set('co',v.astype(np.float32).ravel());o.o.data.update()
class Toplar:
    """hareketli toplar; kare(fn) fn(i,t)->(x,y,z,olcek)"""
    def __init__(o,n,r,m,seg=16,ag=None):
        me=ag or G().kure((0,0,0),r,0,seg).ag('top',m);o.o=[nes(me,(0,0,-900)) for _ in range(n)]
    def kare(o,fn):
        for i,b in enumerate(o.o):x,y,z,s=fn(i);b.location=(x,y,z);b.scale=(max(s,1e-4),)*3
def BALON(c='#fff3c0'):return mat('balon',c,.08,alfa=.62,e=c,eg=.55,coat=1.)
def ev_ag(k,mw,duvar,cati):
    q=G();w,d,h=[(5,6,3.1),(6,5.4,3.6),(4.6,5.6,4.4)][k%3];q.kutu((0,0,h/2),(w,d,h),0);rh=2.1;o_=.45
    q.levha([(-w/2,h),(w/2,h),(0,h+rh-.1)],d,0)
    for s in(-1,1):
        L=math.hypot(w/2+o_,rh*(w/2+o_)/(w/2));a=math.atan2(rh,w/2);cx=s*(w/2+o_)/2;cz=h+rh-(rh*(w/2+o_)/(w/2))/2+.1;q.kutu((cx,0,cz),(L,d+.9,.2),1,(0,s*a,0))
    q.kutu((w*.25,d*.2,h+rh),(.6,.6,1.6),3)
    for x in(-w*.27,w*.27):
        for zz in([1.6] if h<4 else [1.5,3.4]):
            q.kutu((x,-d/2-.02,zz),(1.05,.1,1.2),2)
            for a in(-.56,0,.56):q.kutu((x+a,-d/2-.06,zz),(.09 if a else .06,.12,1.3),4)
            for a in(-.63,0,.63):q.kutu((x,-d/2-.06,zz+a),(1.2,.12,.08),4)
    q.kutu((0,-d/2-.04,1.),(.95,.12,2.),5);q.kutu((0,-d/2-.3,.08),(1.4,.7,.16),3)
    for s in(-1,1):
        for y in(-d*.22,d*.22):q.kutu((s*(w/2+.02),y,1.7),(.1,1.,1.2),2);q.kutu((s*(w/2+.06),y,1.7),(.1,.06,1.3),4);q.kutu((s*(w/2+.06),y,1.7),(.1,1.1,.06),4)
    return q.ag('ev',[mat('duv',duvar,.85,tane=.25,tol=5,lek=.2,lekc='#b59d7c'),mat('cat',cati,.8,tane=.9,tol=4,ezme=(1,6,1),lek=.4),mw,mat('bac','#a9684a',.9),mat('cer','#f7f1e4',.6),mat('kap','#7a4a2a',.6)],.03)
def direk(yer_,y=1):
    M=mat('dir','#3c444c',.4,.6);A=mat('ampd','#fff0c4',.4,e='#ffcf7a',eg=0.);o=G().boru(egri([(0,0,0),(0,0,3.6),(0,-.25*y,4.3),(0,-1.*y,4.5)],20),.07,0,10).sil((0,0,.2),.16,.4,0).ag('dir',[M]);nes(o,yer_);nes(G().kure((0,0,0),.2,0,14,ol=(1,1,.7)).ag('a',[A]),(yer_[0],yer_[1]-1.*y,yer_[2]+4.36));return A
def adam(c='#2f6fb5'):
    """oyuncak işçi, z=0 ayak, yüzü −y"""
    q=G();T,K,P,B,S,Y=range(6)
    for s in(-1,1):q.boru([(s*.14,0,.05),(s*.13,0,.78)],.12,P,12);q.kutu((s*.14,-.06,.06),(.19,.36,.14),B);q.kure((s*.14+.0,0,.78),.12,P,12)
    q.torna([(.01,.72),(.24,.74),(.27,1.),(.29,1.3),(.22,1.46),(.09,1.52),(.01,1.52)],m=T,n=20,ol=(1.05,.78,1));q.torna([(.275,1.0),(.295,1.02),(.297,1.1),(.28,1.12)],m=Y,n=20,ol=(1.05,.8,1))
    q.boru([(0,0,1.48),(0,0,1.62)],.085,K,10);q.kure((0,-.01,1.76),.2,K,20,ol=(.92,.95,1.08));q.kure((0,-.0,1.80),.225,S,20,z0=.12,ol=(1,1.08,1));q.torna([(.2,1.825),(.29,1.82),(.29,1.84),(.2,1.86)],m=S,n=20,ol=(1,1.12,1));q.kure((0,-.2,1.74),.03,K,8)
    for s in(-1,1):q.kure((s*.075,-.182,1.79),.026,B,8);q.boru(egri([(s*.29,0,1.36),(s*.38,-.04,1.12),(s*.34,-.2,.95)],10),.075,T,10);q.kure((s*.34,-.22,.93),.08,K,10)
    q.boru([(-.06,-.19,1.665),(0,-.2,1.65),(.06,-.19,1.665)],.012,B,6)
    return q.ag('adam',[mat('tul',c,.7,tane=.2,tol=20),mat('ten','#e8b48c',.55,sss=.1),mat('pan','#2a3a52',.75),mat('bot','#2b241f',.6),mat('bar','#ffc928',.3,coat=.6),mat('ser','#e8ff5a',.5)])
def ibre_saat(yer_,r=1.,rot=(0,0,0),maxk='37°'):
    """yüzü −y'ye bakan büyük termometre; döner ibre nesnesi"""
    e=D.objects.new('g',None);sc.collection.objects.link(e);e.location=yer_;e.rotation_euler=rot;q=G();q.torna([(.01,-.1),(1.,-.1),(1.08,-.04),(1.08,.12),(.98,.16),(.98,.06),(.01,.06)],rot=(pi/2,0,0),m=[1,1,1,1,1,0],n=64)
    n=30
    for i in range(n):
        a=math.radians(225-270*(i+.5)/n);k=i/n;q.kutu((.8*cos(a),-.075,.8*sin(a)),(.17,.02,.135),2 if k<.38 else 3 if k<.75 else 4,(0,-a,0))
    b=q.nes('saat',[mat('kad','#fbfaf4',.4),mat('cer','#cfd6da',.25,.9),mat('mv','#3f8fe0',.4,e='#3f8fe0',eg=.25),mat('ys','#4dbb55',.4,e='#4dbb55',eg=.25),mat('kz','#e8463c',.4,e='#e8463c',eg=.25)]);ib=G().levha([(-.05,-.18),(.05,-.18),(.018,.72),(-.018,.72)],.03).sil((0,0,0),.1,.08,1,(pi/2,0,0)).nes('ibre',[mat('ib','#c8231d',.4),mat('gob','#333a40',.4,.5)]);ib.location=(0,-.12,0)
    y=yazi(maxk,.42,mat('yz','#1b2630',.6),(0,-.07,-.48),kal=.008);e.scale=(r,)*3
    for o in(b,ib,y):o.parent=e
    return ib
def ibre(ib,k):ib.rotation_euler=(0,math.radians(-135+270*k),0)

def ampul_p():
    P=egri([(.085,-.2),(.095,-.08),(.17,.08),(.235,.24),(.215,.38),(.13,.49),(.01,.53)],40);return [(.01,-.22)]+[(max(.005,float(x)),float(z)) for x,z in P]
