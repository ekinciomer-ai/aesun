"""Bolum 5: uyluk kemigi kur. Motor sahne.py + sahne2..4 yardimcilari, ayni arguman duzeni"""
import os
_d=os.path.dirname(os.path.abspath(__file__));_q4=open(os.path.join(_d,'sahne4.py')).read()
exec(_q4.split('def k1():')[0]);exec('def ss_'+_q4.split('def ss_')[1].split('def nefron')[0])
from skimage.measure import marching_cubes
cam.data.clip_end=30000
KEM=lambda ic=.10,dam=None,dol=.5,to=1.6,lek=.3,**k:et('kemik','#f8e8ca','#e6bd92','#fff8e8',.5,.34,ic=ic,lek=lek,dam=dam,dol=dol,dkal=.018,tb=.30,to=to,coat=.6,**k)
ALT_='#ffc23c';FIL='#f3c9a0'
def updc(o,c):o.data.color_attributes['Col'].data.foreach_set('color',np.c_[c,np.ones(len(c))].astype(np.float32).ravel())
def klip(m,nk=.35):
    """nesne z'si DEGER'in ustundeyse saydam; sinirda parlak serit"""
    n=m.node_tree.nodes;L=m.node_tree.links;o=[x for x in n if x.type=='OUTPUT_MATERIAL'][0];son=o.inputs[0].links[0].from_socket
    tx=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');L.new(tx.outputs['Object'],sp.inputs[0]);nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.1;L.new(tx.outputs['Object'],nz.inputs['Vector'])
    k=n.new('ShaderNodeMath');k.operation='MULTIPLY_ADD';k.inputs[1].default_value=nk*6;L.new(nz.outputs[0],k.inputs[0]);L.new(sp.outputs[2],k.inputs[2])
    f=n.new('ShaderNodeMath');f.name='DEGER';f.operation='SUBTRACT';L.new(k.outputs[0],f.inputs[0]);f.inputs[1].default_value=0
    g=n.new('ShaderNodeMath');g.operation='GREATER_THAN';g.inputs[1].default_value=0;L.new(f.outputs[0],g.inputs[0])
    pr=n.new('ShaderNodeMapRange');pr.inputs[1].default_value=-1.3;pr.inputs[2].default_value=0;pr.inputs[3].default_value=0;pr.inputs[4].default_value=2.2;L.new(f.outputs[0],pr.inputs[0]);e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*linlin(ALT_),1);L.new(pr.outputs[0],e.inputs[1]);ad=n.new('ShaderNodeAddShader');L.new(son,ad.inputs[0]);L.new(e.outputs[0],ad.inputs[1])
    t=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');L.new(g.outputs[0],mx.inputs[0]);L.new(ad.outputs[0],mx.inputs[1]);L.new(t.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],o.inputs[0]);return f
# --- uyluk kemigi (cm, z 0..45, bas +x) ---
def smn(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def kaps(P,a,b,ra,rb):a,b=np.array(a,np.float32),np.array(b,np.float32);d=b-a;t=np.clip(((P-a)@d)/float(d@d),0,1);return np.linalg.norm(P-a-t[...,None]*d,axis=-1)-(ra+(rb-ra)*t)
def elp(P,c,r):r=np.array(r,np.float32);q=(P-np.array(c,np.float32))/r;l=np.linalg.norm(q,axis=-1);return (l-1)*l/np.maximum(np.linalg.norm(q/r,axis=-1),1e-6)
def fsdf(P):
    P=P.astype(np.float32);D=smn(kaps(P,(-1.2,.1,7),(-1.6,-.5,22),1.75,1.38),kaps(P,(-1.6,-.5,22),(-1.5,-.1,36),1.38,1.75),.6)
    al=smn(elp(P,(1.35,.75,2.7),(2.0,2.9,2.45)),elp(P,(-3.0,.75,2.8),(2.05,3.0,2.4)),.7);al=smn(al,elp(P,(-.9,-.55,4.9),(3.3,2.0,3.0)),1.1);D=smn(D,al,1.8)
    D=smn(D,elp(P,(-3.0,.3,38.0),(1.55,1.7,2.9)),1.3);D=smn(D,kaps(P,(-1.7,0,36.6),(2.6,-.3,41.3),1.95,1.45),1.3);D=smn(D,elp(P,(.15,.95,34.0),(.95,.9,1.3)),.9);return smn(D,np.linalg.norm(P-np.array([3.5,-.4,42.2],np.float32),axis=-1)-2.35,.35)
KAL=lambda z:.17+.50*ss_(z,7.,13.)*(1-ss_(z,31.5,36.5))
def femur(h=.17,mod='dis',z0=-.6,z1=45.4):
    g=[np.arange(-5.6,6.6,h),np.arange(-3.4,4.6,h),np.arange(z0,z1,h)];P=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype(np.float32);D=fsdf(P)
    if mod!='dis':D=np.maximum(np.maximum(D,-(D+KAL(P[...,2]))),-(P[...,1]-.0))
    D=np.pad(D,1,constant_values=1.);v,f,_,_=marching_cubes(D,0,spacing=(h,)*3);v=v-h+np.array([a[0] for a in g]);f=f[:,::-1].copy()
    return v,f
def halat(mer,R_,adim,H_,nz=150,kat=((0,1),(1,6)),ns=7,z0=0):
    """bukulmus ip demeti: tek mesh kose+yuz + tel no"""
    z=np.linspace(z0,z0+H_,nz);V_=[];r=R_/3.05;an=np.linspace(0,2*math.pi,ns,endpoint=False)
    for q,(x,y) in enumerate(mer):
        for kk,n in kat:
            for j in range(n):
                a=2*math.pi*j/n+z*2*math.pi/adim*(1 if q%2 else -1)+q;c=np.stack([x+2*r*kk*np.cos(a),y+2*r*kk*np.sin(a),z],-1);b=1+.07*np.sin(z*5.2+q*2+j)
                V_.append(c[:,None]+np.stack([np.outer(b*r*1.04,np.cos(an)),np.outer(b*r*1.04,np.sin(an)),np.zeros((nz,ns))],-1))
    V_=np.array(V_);n=len(V_);F=(izgara(nz,ns,True)[None]+np.arange(n)[:,None,None]*nz*ns).reshape(-1,4);tel=np.repeat(np.arange(n),nz*ns);v=V_.reshape(-1,3)
    c1,c2,c3=[np.array(linlin(x)) for x in('#f7dcb4','#e79a78','#c9604e')];w=.5+.5*np.sin(v[:,2]*5.2+tel*1.0);k=(tel%7==0)[:,None];col=c1*(w[:,None])+c2*(1-w[:,None]);col=np.where(k,col*.55+c3*.45,col);return v,F,col
def buk(v,k,z0=0):
    """sabit egrilikle bukme (xz)"""
    if abs(k)<1e-5:return v
    q=(v[:,2]-z0)*k;return np.c_[(1-np.cos(q))/k+v[:,0]*np.cos(q),v[:,1],z0+np.sin(q)/k-v[:,0]*np.sin(q)]
def petek(n,a):
    p=[(a*(i+j*.5),a*j*.8660254) for i in range(-9,10) for j in range(-9,10)];p.sort(key=lambda q:q[0]**2+q[1]**2);return p[:n]
def kristal(r=.55,h=.22):
    a=np.arange(6)*math.pi/3;v=np.r_[np.c_[r*np.cos(a),r*np.sin(a),0*a-h],np.c_[r*np.cos(a),r*np.sin(a),0*a+h]];return mesh('kris',v,[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)],mat('kris','#8fe6ea','#ffffff',.9,.12,ic=.22),smooth=False)
def m1():
    """uyluk kemigi asagidan yukari kurulur, basina 30 agirlik iner"""
    lens(34);fon();isik(2.7,1.0);m=KEM(to=.9,lek=.22);d_=klip(m);v,f=femur(.15);v=v+0;ob(mesh('fem',v,f,m))
    mk=mat('disk',ALT_,'#fff6d0',.5,.25,ic=.12);an=np.linspace(0,2*math.pi,48,endpoint=False);pr=[(.0,.0),(2.9,0),(3.05,.08),(3.05,.25),(2.9,.33),(0,.33)];dv=np.array([(r*math.cos(a),r*math.sin(a),z) for r,z in pr for a in an]);dm=mesh('disk',dv,izgara(6,48,True)[:,::-1].copy(),mk,smooth=False);DS=[ob(dm) for _ in range(30)]
    toz=damla('toz',ALT_,.10,1.2);ps=[(ob(toz),rng.uniform(0,6.28),rng.uniform(1.6,4.2),rng.random()) for _ in range(90)]
    def kare(u,t):
        g=ss(-.05,.36,u);zc=lerp(-1,50,g);d_.inputs[1].default_value=zc
        sal=.05*math.sin(t*16)*ss(.46,.5,u)*(1-ss(.92,1,u))
        for i,o in enumerate(DS):
            b=.44+i*.0155;q=max(0,min(1,(u-b)/.045));o.location=(3.5+.10*math.sin(i*2.1),-.4+.10*math.cos(i*1.7),44.5+i*.36+7*(1-q)**2);o.scale=(ss(b-.005,b+.008,u)+1e-3,)*3
        for i,(o,a,r,f_) in enumerate(ps):q=(f_+t*1.1)%1;cx=-1.5+(5*max(0,(zc-37)/8) if zc>37 else 0);o.location=(cx+r*(1+q)*math.cos(a),r*math.sin(a),zc-1.5+3*q);o.scale=((1-q)*(1-ss(.27,.34,u))+1e-3,)*3
        z=ss(.12,.62,u);d=lerp(62,126,z);a=lerp(-.60,.20,u);h=lerp(12,37.5,z);bak((d*math.sin(a),-d*math.cos(a),h+lerp(3,7,z)),(.3,0,h));anc('fem',(-2.9,-.8,22));anc('disk',(6.3,-.4,50))
    return kare
def m2():
    """kolajen halatlari orulur, sonra lastik gibi bukulur"""
    lens(36);fon();isik(1.5,.95);m=mat('kol','#ffffff','#fff2dc',.65,.28,ic=.07,attr=True,tane=.12,tolc=3);v,F,c=halat(petek(19,3.7),1.95,13,62,nz=230,z0=-35);o=ob(mesh('hal',v,F,m,col=c));r0=np.hypot(v[:,0],v[:,1])
    def kare(u,t):
        g=ss(-.12,.42,u);zc=-35+66*g-r0*.55*(1-g);w=v.copy();w[:,2]=np.minimum(v[:,2],np.maximum(zc,-34.9))
        k=.021*ss(.46,.60,u)*math.sin(max(0,(u-.46))*17);upd(o,buk(w,k,-35))
        z=ss(.02,.55,u);d=lerp(38,92,z);a=lerp(-.40,.25,u);bak((d*math.sin(a),-d*math.cos(a),lerp(10,8,u)),(0,0,lerp(-6,0,z)));i=int(np.argmin(np.abs(v[:,2]-5)+np.abs(v[:,0]-3)+(v[:,1]+7)*.6));anc('kol',buk(w[i:i+1],k,-35)[0])
    return kare
def m3():
    """kristaller halat arasina; sonra uc sutun pres testi"""
    lens(36);fon();isik(2.0,.95);H_=30.;mh=mat('kol','#ffffff','#fff2dc',.65,.28,ic=.07,attr=True,tane=.12,tolc=3);v,F,c=halat(petek(7,2.75),1.42,9,H_,nz=130,z0=-15);X=[-12.2,0,12.0];km=kristal()
    o1=ob(mesh('h',v,F,mh,col=c),(0,0,0));o2=ob(mesh('h2',v,F,mh,col=c),(X[2],0,0));me=np.array(petek(7,2.75))
    # ortadaki kristaller: halat araliklari
    KR=[]
    for p in sec(620,((-4.4,4.4),(-4.6,4.2),(-14.6,14.6)),.70,lambda p:math.hypot(p[0],p[1])<4.6 and 1.18<np.min(np.hypot(me[:,0]-p[0],me[:,1]-p[1]))<2.3 and p[1]<2.5):
        e=rng.normal(0,1,3);e[1]=-abs(e[1])-1;KR.append((ob(km),p,p+e/np.linalg.norm(e)*rng.uniform(12,24),rng.random(),rng.uniform(0,6.28,3)))
    # sol: yalniz kristal sutunu
    KS=[]
    for p in sec(760,((-4.2,4.2),(-4.2,4.2),(-14.8,14.8)),.92,lambda p:math.hypot(p[0],p[1])<4.3 and p[1]<2.8):
        w=np.array([p[0]*2.4+rng.normal(0,5),p[1]*2-4+rng.normal(0,4),rng.uniform(2,17)]);KS.append((ob(km),p,w,rng.uniform(0,6.28,3),rng.normal(0,7,3)))
    mp=mat('pres','#8fa3bd','#e8f2ff',.6,.22,ic=.05);an=np.linspace(0,2*math.pi,56,endpoint=False);pr=[(0,0),(4.9,0),(5.2,.3),(5.2,1.5),(4.9,1.8),(0,1.8)];pm=mesh('pr',np.array([(r*math.cos(a),r*math.sin(a),z) for r,z in pr for a in an]),izgara(6,56,True)[:,::-1].copy(),mp,smooth=False)
    cu=mesh('mil',np.array([(1.1*math.cos(a),1.1*math.sin(a),z) for z in(1.8,40) for a in an]),izgara(2,56,True)[:,::-1].copy(),mp);AL=[ob(pm,(x,0,-17)) for x in X];US=[(ob(pm),ob(cu)) for _ in X]
    def kare(u,t):
        for o,p,b,f_,r in KR:
            q=ss(.03+.16*f_,.13+.16*f_,u);o.location=Vector(b*(1-q)+p*q);o.rotation_euler=r+(1-q)*4;o.scale=(ss(.0+.16*f_,.05+.16*f_,u)+1e-3,)*3
        gs=ss(.23,.32,u);T0,T1,T2=.40,.55,.68
        yk=[lerp(15,-13.5,min(1,max(0,(u-T0)/.05))**1.5),15.15-.35*ss(T2,T2+.03,u),lerp(15,6.5,ss(T1,T1+.09,u))]
        for i,(a,b) in enumerate(US):
            ge=ss((.27,.27,.27)[i],.37,u);z=lerp(36,15.1,ge) if u<(T0,T2,T1)[i] else yk[i];a.location=b.location=(X[i],0,z)
        for i,o in enumerate(AL):o.location=(X[i],0,lerp(-40,-16.9,gs))
        ts=max(0,u-T0-.012)*9.7
        for o,p,w,r,h in KS:
            k=max(0,ts-(14.8-p[2])*.008);q=p+w*min(k,2.2)+np.array([0,0,-26*k*k]);q[2]=max(q[2],-14.9+.0*p[0]) if math.hypot(q[0],q[1])<5 else q[2];o.location=Vector(q+[X[0],0,lerp(-36,0,gs)]);o.rotation_euler=r+h*min(k,1.4)
        s=ss(T1,T1+.09,u)*(1+.05*math.sin(t*9)*(1-ss(T1+.09,T1+.25,u)));w=v.copy();zz=(v[:,2]+15)/30;w[:,2]=-15+zz*30*(1-.283*s);w[:,0]+=7.2*s*np.sin(zz*math.pi)*.62;upd(o2,w);o2.location=(X[2],0,lerp(-36,0,gs))
        tit=.10*math.sin(t*40)*ss(T2,T2+.02,u)*(1-ss(T2+.05,T2+.12,u));o1.location=(tit,0,0)
        z=ss(.20,.38,u);d=lerp(34,111,z);a=lerp(-.30,.10,u);bak((d*math.sin(a),-d*math.cos(a),lerp(5,9,z)),(lerp(0,1.0,z),0,lerp(0,1.0,z)));anc('kris',(1.4,-4.5,3));anc('p0',(X[0],-4,-9));anc('p1',(X[1],-4,-9));anc('p2',(X[2],-4,-9))
    return kare
def m4():
    """catlak duz gecer; levhalar halkalara sarilir, her halkada lif yonu degisir"""
    lens(36);fon();isik(1.75,.9);N_=6;R_=[2.7+1.32*i for i in range(N_)];MS=[et('lev%d'%i,a,b,'#fff4de',.5,.30,ic=.07,lek=.5,tb=.18,to=2) for i,(a,b) in enumerate((('#ecd2aa','#d8a67e'),('#d99a74','#b96a54')))];ML=[mat('lif%d'%i,a,b,.7,.25,ic=.10) for i,(a,b) in enumerate((('#fff0cf','#ffffff'),('#ffb98e','#ffe6cf')))]
    L_=[];Z0=-19.
    for i,r in enumerate(R_):
        w=math.pi*r;ns=int(90+22*i);s=np.linspace(-w,w,ns);z=np.linspace(0,1,60);d_=np.array([-.52,.52]);top=lambda g,i=i:lerp(15.,15.5-3.5*i,g)
        # kutu kesiti: dis, ust, ic yuz
        pr=[(.42,0.,0),(.42,1.,0)] ;zs=np.r_[z,1,1,1,z[::-1]];dd=np.r_[0*z+.5,.25,0,-.25,0*z-.5];nr=len(zs);S_,ZZ=np.meshgrid(s,zs,indexing='ij');DD=np.repeat(dd[None],ns,0);o=ob(mesh('lev',np.zeros((ns*nr,3)),izgara(ns,nr),MS[i%2]))
        n=int(2*w*36/3.1);fs=rng.uniform(-w,w,n);fz=rng.uniform(Z0,16,n);aci=(1 if i%2 else -1)*.72;bo=rng.uniform(4,7,n);q=np.linspace(-.5,.5,9);LS=fs[:,None]+q[None]*bo[:,None]*math.sin(aci);LZ=fz[:,None]+q[None]*bo[:,None]*math.cos(aci);a6=np.linspace(0,2*math.pi,5,endpoint=False);rad=.15*np.sqrt(np.clip(1-(2*q)**8,0,1))
        FS=LS[...,None]+rad[None,:,None]*np.cos(a6)[None,None]*math.cos(aci);FZ=LZ[...,None]-rad[None,:,None]*np.cos(a6)[None,None]*math.sin(aci);FD=.52+rad[None,:,None]*np.sin(a6)[None,None]+0*FS;lf=ob(mesh('lif',np.zeros((n*45,3)),(izgara(9,5,True)[None]+np.arange(n)[:,None,None]*45).reshape(-1,4),ML[i%2]));L_.append((i,r,o,S_,ZZ,DD,lf,FS,FZ,FD,top))
    def sar(s,z,d,r,i,g):
        ka=max(1e-4,g/r);yc=lerp(-1.32*i-2.7,-r,g);return np.stack([(1/ka+d)*np.sin(s*ka),yc+1/ka-(1/ka+d)*np.cos(s*ka),z],-1).reshape(-1,3)
    g_=np.random.default_rng(5);cz=np.linspace(15.3,-19,26);cx=np.cumsum(g_.normal(0,.75,26));cx=cx-np.linspace(cx[0],cx[-1],26)*1.0;yv=-(1.32*5+2.7)-.62;ck=np.c_[cx,0*cx+yv,cz];c1=tup(ck,np.linspace(.62,.40,26),mat('cat','#1a0206',None,0,.8),8);c2=tup(ck+[0,-.42,0],np.linspace(.26,.14,26),mat('kor','#ff5a1e','#ffd080',1,.4,ic=2.6),6);yn=[]
    for k in(5,9,13,18):p=ck[k];s=1 if k%2 else -1;yn.append((tup(np.array([p,p+[s*1.6,0,-.9],p+[s*2.6,0,-2.6],p+[s*4.0,0,-3.2]])+[0,-.1,0],np.linspace(.34,.08,4),mat('kor2','#c9360e','#ff9050',1,.4,ic=1.4),6),k/26))
    def kare(u,t):
        g=ss(.38,.64,u);
        for i,r,o,S_,ZZ,DD,lf,FS,FZ,FD,top in L_:
            gi=ss(.38+.012*i,.60+.012*i,u);tp=top(ss(.50,.72,u));upd(o,sar(S_,Z0+(tp-Z0)*ZZ,DD,r,i,gi));upd(lf,sar(FS,np.minimum(FZ,tp+.02),FD-(.6*(FZ>tp+.02)),r,i,gi))
        c=ss(.02,.30,u);k=1-ss(.36,.42,u)
        for o in(c1,c2):o.data.bevel_factor_end=max(.004,c);o.hide_render=bool(k<=0);o.data.bevel_depth=max(.01,k)
        for o,b in yn:o.data.bevel_factor_end=max(.004,ss(b,b+.25,c));o.hide_render=bool(k<=0 or c<=b);o.data.bevel_depth=max(.01,k)
        z=ss(.30,.66,u);d=lerp(46,56,z);a=lerp(-.22,.30,u);e=lerp(.16,.50,z);h=lerp(0,3.5,z);bak((d*math.sin(a)*math.cos(e),-d*math.cos(a)*math.cos(e),h+d*math.sin(e)),(0,0,h));anc('cat',ck[9]+[0,-.5,0]);anc('hal',(R_[4]*.55,-R_[4]*.85,-1.));anc('lif',(R_[2]*-.7,-R_[2]*.75,6.))
    return kare
def m5():
    """osteon ustten: kanal acilir, tuneller hucreleri besler"""
    lens(36);fon();isik(1.7,.9);RI=2.35;RD=10.6;nr,na=150,200;r=np.linspace(RI,RD,nr);a=np.linspace(0,2*math.pi,na,endpoint=False);lam=np.linspace(RI,RD,8);
    # hucreler
    HU=[]
    for k,(q,n) in enumerate(((3.95,6),(5.75,9),(7.55,12),(9.35,15))):
        for j in range(n):b=2*math.pi*(j+.5*(k%2))/n+rng.normal(0,.05);HU.append((k,q+rng.normal(0,.10),b))
    HP=np.array([(q*math.cos(b),q*math.sin(b)) for _,q,b in HU])
    X=np.outer(r,np.cos(a));Y=np.outer(r,np.sin(a));fr=((r-RI)/(RD-RI)*7)%1;ol=-.30*np.exp(-(np.minimum(fr,1-fr)/.085)**2);ol[-1]=-.3;Z=np.repeat(ol[:,None],na,1);p=np.c_[X.ravel(),Y.ravel(),0*X.ravel()];Z=Z.ravel()+gur(p,.7,.12)+gur(p,2.6,.05);dq,_=cKDTree(HP).query(p[:,:2]);Z0=Z.copy();Z=Z-.55*np.exp(-(dq/.62)**4);p[:,2]=Z
    c1,c2,c3=[np.array(linlin(h)) for h in('#f6e4c4','#dba57c','#8c4434')];kk=((r-RI)/(RD-RI)*7).astype(int)%2;w=np.repeat(kk[:,None],na,1).ravel()[:,None]*.45;col=c1*(1-w)+c2*w;e=np.exp(-(dq/.72)**4)[:,None];col=col*(1-.8*e)+c3*.8*e;l=np.clip(-np.repeat(ol[:,None],na,1).ravel()/.30,0,1)[:,None];col=col*(1-.6*l)+c3*.6*l
    mk=mat('kem','#ffffff','#fff4de',.25,.34,ic=.05,attr=True,tane=.25,tolc=2.4);
    zz=np.linspace(0,-26,30);kan=lambda R0,f:mesh('kan',np.stack([np.outer(R0+0*zz,np.cos(a)),np.outer(R0+0*zz,np.sin(a)),np.repeat(zz[:,None],na,1)],-1).reshape(-1,3),(izgara(30,na,True) if f else izgara(30,na,True)[:,::-1].copy()),et('ic','#d49a78','#a8604c','#ffe0c4',.4,.4,ic=.05,lek=.5,tb=.2,to=1.6))
    ob(mesh('ost',p,izgara(nr,na,True),mk,col=col));ob(kan(RI,1))
    st=(slice(None,None,2),);ks=[(21.4*math.cos(b),21.4*math.sin(b)) for b in np.arange(6)*math.pi/3+.26];kf=kan(RI,1);pz=p.copy();pz[:,2]=Z0;cz=col*.86;kom=mesh('ost2',pz,izgara(nr,na,True),mk,col=cz)
    for q in ks+[(37*math.cos(b),37*math.sin(b)) for b in np.arange(6)*math.pi/3+.26+math.pi/6]:ob(kom,(*q,-.1),(0,0,rng.uniform(0,6)));ob(kf,(*q,-.1));tup(np.array([(*q,-26),(q[0]+.2,q[1],-1.5)]),1.1,AT(),12)
    g=np.linspace(-60,60,140);gx,gy=np.meshgrid(g,g,indexing='ij');q=np.c_[gx.ravel(),gy.ravel(),0*gx.ravel()];q[:,2]=-.42+gur(q,.5,.25);mer=np.array([(0,0)]+ks);dm,_=cKDTree(mer).query(q[:,:2]);q[:,2]-=9*(dm<7);ob(mesh('ara',q,izgara(140,140),et('ara','#d9ab84','#b06f58','#ffe6cc',.3,.42,ic=.05,lek=.35,dam='#7c3428',dol=.3,dkal=.03,tb=.3,to=1.2)))
    tpa=ob(mesh('tapa',np.array([(rr*math.cos(b),rr*math.sin(b),.02) for rr in np.linspace(.01,RI+.1,12) for b in a]),izgara(12,na,True),et('tapa','#ead0a8','#cf9a74','#fff0d8',.3,.4,ic=.06,lek=.8,tb=.3,to=2)))
    # hucre + tuneller
    MH=[mat('hu%d'%k,'#6a5a72','#c8b8d8',.6,.3,ic=.08) for k in range(4)];hv,hf=kure(1,4);hv=hv*(1+gur(hv,1.6,.22))[:,None];HO=[]
    for (k,q_,b),h in zip(HU,HP):HO.append((ob(mesh('hu',hv*[.40,.62,.34],hf,MH[k]),(h[0],h[1],-.05),(0,0,b)),k,rng.uniform(0,6.28)))
    sg=[];YO=[];SO=[]
    for (k,q_,b),h in zip(HU,HP):
        for j in range(9):
            b2=b+(j-4)/4*.47*2*math.pi/(6,9,12,15)[k];r0=RI+.02 if k==0 else q_-1.8*.5;r1=q_
            for yon,(ra,rb) in((0,(r1-.35,r0)),(1,(r1+.35,min(RD-.1,q_+.95)))):
                n=6;w=np.linspace(0,1,n);rr=lerp(ra,rb,w);bb=lerp(b+(b2-b)*.35,b2,w)+.018*np.sin(w*9+j+k);pp=np.c_[rr*np.cos(bb),rr*np.sin(bb),.10+.05*np.sin(w*5+j)]
                if yon==0:pp=pp[::-1]
                for i in range(n-1):sg.append((pp[i],pp[i+1],np.hypot(*pp[i,:2]),.036 if j%2 else .048))
                if yon==0 and j%2==0:YO.append(pp)
    _,ay0,G,_=dallar(sg,mat('tun0','#7a3c30','#c08068',.3,.5,ic=.03),5,.03);ay0(np.ones(len(G)));sg2=[(x+[0,0,.03],y+[0,0,.03],g_,r_*1.2) for x,y,g_,r_ in sg];_,ay1,_,_=dallar(sg2,mat('tun1',ALT_,'#fff2c0',.6,.3,ic=.28),5,.03)
    da=[];alk=al_mesh(.42);AK=[]
    for (dx,dy,R1,m_) in((.92,-.25,1.02,AT()),(-1.08,.35,.98,TO())):
        pf=[(R1,-26),(R1*1.02,-5),(R1,.15),(R1*.93,.42),(R1*.82,.45),(R1*.72,.28),(R1*.70,-3)];k_=np.array([(q*math.cos(b)*(1+.04*math.sin(3*b+dx)),q*math.sin(b),z) for q,z in pf for b in a]);da.append(ob(mesh('dmr',k_,izgara(7,na,True),m_),(dx,dy,0)));kn=ob(mesh('kn',np.array([(q*math.cos(b),q*math.sin(b),-.35+.12*(q/R1)**2) for q in np.linspace(.01,R1*.74,8) for b in a]),izgara(8,na,True),mat('kn','#7c0a18' if dx>0 else '#2a1e6a','#ff7a66' if dx>0 else '#98a2ff',.4,.12,ic=.12)));kn.parent=da[-1]
        for i in range(7):o=ob(alk);AK.append((o,np.array([dx,dy,0]),rng.uniform(0,6.28),R1*.50*rng.random()**.5,rng.random()))
    be=damla('bes',ALT_,.15,1.8);NP=[(ob(be),YO[int(rng.integers(len(YO)))],rng.random()) for _ in range(150)]
    c0,cp=np.array(linlin('#5c5066')),np.array(linlin('#ff8fb4'))
    def kare(u,t):
        k=ss(.34,.44,u);tpa.scale=(1-k+1e-3,1-k+1e-3,1);tpa.hide_render=bool(k>=1);
        gd=ss(.38,.52,u)
        for o in da:o.location.z=lerp(-9,0,gd);o.scale=(1+.035*math.sin(t*7),1+.035*math.sin(t*7),1)
        for i,(o,m0,b_,r0,f_) in enumerate(AK):q=(f_+t*.45)%1;o.location=Vector(m0+[r0*math.cos(b_+t),r0*math.sin(b_+t),lerp(-1.6,.9,q)]);o.rotation_euler=(t*1.5+i,i,t);o.scale=(ss(.50,.56,u)*min(1,(1-q)*5)+1e-3,)*3
        fr_=lerp(RI-.5,RD+2,ss(.54,.84,u));ay1(np.clip((fr_-G)/1.0,0,1))
        for j,m in enumerate(MH):
            s=ss((3.95+1.8*j)-.5,(3.95+1.8*j)+.8,fr_);n=m.node_tree.nodes;n['RENK'].outputs[0].default_value=(*(c0*(1-s)+cp*s),1);n['P'].inputs['Emission Strength'].default_value=.08+.55*s
        for o,j,f_ in HO:s=ss((3.95+1.8*j)-.5,(3.95+1.8*j)+.8,fr_);o.scale=(lerp(.86,1.12,s)*(1+.05*math.sin(t*4+f_)*s),)*3
        for o,y,f_ in NP:q=(f_+t*.8)%1;o.location=Vector(yol(y,q)+[0,0,.12]);o.scale=(float(np.hypot(*y[0][:2])<fr_-.8)*min(1,q*5,(1-q)*5)+1e-3,)*3
        z=ss(.0,.62,u);d=lerp(50,36,z);e=lerp(.75,.98,z);a=lerp(-.45,.22,u);bak((d*math.sin(a)*math.cos(e),-d*math.cos(a)*math.cos(e),d*math.sin(e)),(0,lerp(0,-.4,z),0));anc('kan',(1.2,-.3,.5));i=12;anc('huc',(*HP[int(np.argmin(np.hypot(HP[:,0]+5.5,HP[:,1]+4)))],.3));anc('tun',(6.6,-1.0,.2))
    return kare
def m6():
    """yuzlerce osteon demeti; ortasi bosalir"""
    lens(36);fon();isik(2.5,.9);H_=26.;an=np.linspace(0,2*math.pi,28,endpoint=False);pr=[(.98,-H_),(.98,-.10),(.90,0),(.74,.0),(.70,-.07),(.66,0),(.52,0),(.48,-.07),(.44,0),(.30,0),(.24,-.1),(.22,-3)];me=[]
    for j,(a,b) in enumerate((('#f4e2c0','#dcae84'),('#ecd0a6','#cf946e'),('#f7ead0','#e4bd92'))):me.append(mesh('os',np.array([(r*math.cos(q),r*math.sin(q),z) for r,z in pr for q in an]),izgara(12,28,True),et('os%d'%j,a,b,'#fff6e2',.45,.33,ic=.06,lek=.5,tb=.22,to=1.8)))
    mk=mat('kn','#d8303a','#ff9a90',.6,.3,ic=.25);kb=mesh('kn',np.array([(.21*math.cos(q),.21*math.sin(q),z) for z in(-2,-.14) for q in an]+[(0,0,-.10)]),[(i,(i+1)%28,28+(i+1)%28,28+i) for i in range(28)]+[(28+i,28+(i+1)%28,56) for i in range(28)],mk)
    OR=[]
    p=[(1.93*(i+j*.5),1.93*j*.8660254) for i in range(-16,17) for j in range(-16,17)];p=[q for q in p if math.hypot(*q)<14.3]
    for x,y in p:
        x,y=x+rng.normal(0,.07),y+rng.normal(0,.07);r=math.hypot(x,y);s=rng.uniform(.93,1.06);k=int(rng.integers(3));z=rng.normal(0,.13);OR.append((ob(me[k],sc=(s,s,1)),ob(kb,sc=(s,s,1)),x,y,r,z,rng.random(),r<7.6))
    print('dal',len(OR));na=160;an2=np.linspace(0,2*math.pi,na,endpoint=False)
    def halka(ri,rd,zt,m,b=.25):
        pr=[(rd,-H_),(rd,zt-b),(rd-b,zt),(ri+b,zt),(ri,zt-b),(ri,-H_)];v=np.array([(r*math.cos(q),r*math.sin(q),z) for r,z in pr for q in an2]);v[:,:2]*=(1+.6*gur(v,.12,.05)+gur(v,.4,.012))[:,None];return ob(mesh('ha',v,izgara(6,na,True),m))
    md=KEM(dol=.25,to=1.1);ara=et('ara','#d2a07a','#a8664e','#ffe6cc',.3,.42,ic=.05,lek=.35,tb=.3,to=1.2);hd=halka(14.9,16.6,.25,md);ha=halka(7.7,15.1,-.38,ara);zr=halka(16.55,17.0,-.9,et('zar','#e87a78','#b83c4c','#ffc8bc',.6,.26,ic=.08,lek=.3,dam='#7c0c20',dol=.3,dkal=.03,tb=.2,to=1.2),.1);tk=ob(mesh('tk',np.array([(r*math.cos(q),r*math.sin(q),z) for r,z in((7.75,-H_),(7.75,-.38),(.01,-.38)) for q in an2]),izgara(3,na,True),ara));kok=bpy.data.objects.new('kok',None);S.collection.objects.link(kok)
    for q in OR:q[0].parent=q[1].parent=kok
    for o in(hd,ha,zr,tk):o.parent=kok
    il=ob(mesh('ilk',np.array([(r*math.cos(q),r*math.sin(q),-24.+.0*r) for r in np.linspace(.01,7.7,20) for q in an2]),izgara(20,na,True),mat('dip','#4a0d14',None,0,.6)));il.parent=kok
    def kare(u,t):
        b=ss(.42,.47,u);ha_=ss(.66,.86,u)
        kok.location=(0,0,-3.4*b*(1-ha_)-1.0*math.sin(min(1,max(0,(u-.45)/.10))*math.pi)*(u>.45)*(1-ha_)+2.2*ha_)
        for o,k,x,y,r,z,f_,ic in OR:
            g=ss(.0+.012*r+.05*f_,.17+.012*r+.05*f_,u);d=(1-g)*-(H_+8);s=ss(.60+.05*f_+.004*(7.6-r),.80+.05*f_,u) if ic else 0
            o.location=k.location=(x,y,z+d-34*s*s);o.hide_render=k.hide_render=bool(s>=1 or g<=0)
        c=ss(.60,.80,u);tk.location=(0,0,-34*c-(1-ss(.02,.2,u))*30);tk.hide_render=bool(c>=1)
        for o,j in((hd,.18),(ha,.03),(zr,.26)):o.location=(0,0,-(H_+8)*(1-ss(j,j+.16,u)))
        z=ss(.05,.8,u);d=lerp(56,66,z);e=lerp(.62,.80,z);a=lerp(-.40,.25,u);bak((d*math.sin(a)*math.cos(e),-d*math.cos(a)*math.cos(e),d*math.sin(e)-4),(0,0,-4.5));anc('os',(6.3,-8.,.3));anc('bos',(1.,-3.0,-7))
    return kare
def _kes():
    """bas kesiti: kabuk + kafes akis cizgileri (cm)"""
    v,f=femur(.10,'kes',27.5,45.4);C=np.array([3.5,42.2]);Y_=[];q=np.linspace(0,1,46)[:,None]
    def bz(a,b,c):return (1-q)**2*np.array(a)+2*q*(1-q)*np.array(b)+q*q*np.array(c)
    ic=[];dz=np.linspace(28,45,60);
    for y in np.linspace(.18,1.75,6):
        for k in np.linspace(0,1,12):   # basinc demeti: ic korteks -> bas tepesi
            a=lerp(-.35,1.30,k)+rng.normal(0,.04);u_=C+2.5*np.array([math.sin(a-.25),math.cos(a-.25)]);b=(-.15+.25*k,31.+5.6*k);Y_.append((bz((*b,),(1.1+.9*k,36.2+3.6*k),(*u_,)),y,0,k))
        for k in np.linspace(0,1,11):   # cekme kemeri: dis korteks -> bas alti
            b=(-2.75-.10*k,30.8+6.3*k);u_=C+2.45*np.array([math.sin(2.0-1.15*k),math.cos(2.0-1.15*k)]);Y_.append((bz((*b,),(-1.6+.6*k,40.0+2.6*k),(*u_,)),y,1,k))
        for k in np.linspace(0,1,8):    # trokanter demeti
            Y_.append((bz((-.2,31.6+3.0*k),(-1.7,36.0+2*k),(-3.6+1.6*k,40.6)),y,0,k));Y_.append((bz((-2.9+.25*k,31.5+3*k),(-4.6+1.2*k,36.5),(-3.9+2.0*k,40.8)),y,1,k))
    sg=[];YL=[]
    for p,y,t_,k in Y_:
        P=np.c_[p[:,0]+.16*np.sin(np.arange(46)*.6+k*9+y*3)*.6,0*p[:,0]+y+.14*np.sin(np.arange(46)*.45+k*17),p[:,1]];D=fsdf(P);ok=(D+KAL(P[:,2])<.10);ii=np.flatnonzero(ok)
        if len(ii)<5:continue
        P=P[ii[0]:ii[-1]+1];r=rng.uniform(.085,.135)*(1.15 if t_==0 else .9);L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
        for i in range(0,len(P)-1,2):j=min(i+2,len(P)-1);sg.append((P[i],P[j],L_[i],r*(1+.25*math.sin(i+k*30))))
        YL.append((P,t_,y))
    uc=np.array([s[0] for s in sg]);T_=cKDTree(uc);n=0
    for i in rng.permutation(len(uc))[:900]:     # capraz baglar
        for j in T_.query(uc[i],k=14)[1][6:]:
            d=uc[j]-uc[i]
            if .35<np.linalg.norm(d)<.95 and abs(d[1])>.12:sg.append((uc[i],uc[j],sg[i][2]+1.5,rng.uniform(.05,.085)));n+=1;break
    return v,f,sg,YL
def m7():
    """basin kesiti: kafes yuk cizgileri boyunca buyur, yuk altin isikla akar"""
    lens(34);fon();isik(1.05,1.25);v,f,sg,YL=_kes();print('dal',len(sg));D_=fsdf(v);ici=ss_(-D_/KAL(v[:,2]),.55,.9)*(v[:,1]>.06);c1,c2=[np.array(linlin(h)) for h in('#fbe9c8','#6e1322')];lk=(np.clip(.5+gur(v,1.1,.9),0,1)*.35)[:,None];cc=c1*(1-lk)+np.array(linlin('#dca982'))*lk;cc=cc*(1-ici[:,None])+c2*ici[:,None];mk=mat('kab','#ffffff','#fff6e2',.4,.34,ic=.09,attr=True,tane=.25,tolc=3);ob(mesh('kab',v,f,mk,col=cc));o,ay,G,_=dallar(sg,et('kaf','#fbecca','#e2b288','#fffaf0',.7,.28,ic=.17,lek=1.2,tb=.12,to=4),7,.03)
    al=damla('yk',ALT_,.105,1.0);ps=[]
    B_=[p for p,t_,y in YL if t_==0 and y<1.3 and p[-1,2]>40.3 and p[-1,0]>1.2]
    B_=[np.r_[np.c_[np.linspace(-.42,p[0,0],14),np.full(14,max(.05,p[0,1]*.5)),np.linspace(27,p[0,2],14)],p] for p in B_]
    for i in range(260):p=B_[int(rng.integers(len(B_)))];ps.append((ob(al),p[::-1]-[0,.20,0],rng.random()))
    ok=[];mo=mat('ok',ALT_,'#fff4c8',.6,.25,ic=.22);kv=[(0,-0),(1.0,1.5),(.42,1.5),(.42,4.6),(0,4.6)];an=np.linspace(0,2*math.pi,32,endpoint=False);okm=ob(mesh('ok',np.array([(r*math.cos(a),r*math.sin(a),z) for r,z in kv for a in an]),izgara(5,32,True)[:,::-1].copy(),mo,smooth=False),(4.1,-.2,45),(0,.22,0))
    def kare(u,t):
        ay(np.clip((lerp(-.5,15,ss(.05,.62,u))-G)/1.0,0,1))
        g=ss(.52,.62,u);okm.scale=(g+1e-3,)*3;okm.location=(4.05+.0*t,-.3,44.65+.35*abs(math.sin(t*4.2))+2*(1-g))
        for i,(o,p,f_) in enumerate(ps):q=(f_+t*.55)%1;o.location=Vector(yol(p,q));o.scale=(ss(.56,.68,u)*min(1,q*8,(1-q)*6)+1e-3,)*3
        z=ss(0,.75,u);d=lerp(22,33,z);a=lerp(-.34,.20,u);h=lerp(36.6,39.4,z);bak((.4+d*math.sin(a),-d*math.cos(a),h+lerp(3,1.5,z)),(lerp(1.6,.4,z),0,h));anc('kaf',(.9,.3,37.5));anc('ok',(4.05,-.3,46.6))
    return kare
def m8():
    """trabekul bosluklari kemik iligiyle dolar, alyuvarlar dogar"""
    lens(42);fon();isik(1.7,.95);h=.42;g=[np.arange(-17,17,h),np.arange(-3,17,h),np.arange(-28,28,h)];P=np.stack(np.meshgrid(*g,indexing='ij'),-1).astype(np.float32);nk=sec(130,((-19,19),(-2,18),(-30,30)),6.0);D=np.full(P.shape[:3],9.,np.float32);T_=cKDTree(nk);E_=set()
    for i in range(len(nk)):
        for j in T_.query(nk[i],k=5)[1][1:4]:E_.add((min(i,j),max(i,j)))
    for i,j in E_:
        a,b=nk[i],nk[j];lo=np.minimum(a,b)-3.4;hi=np.maximum(a,b)+3.4;s=tuple(slice(max(0,int((lo[k]-g[k][0])/h)),max(0,int((hi[k]-g[k][0])/h)+1)) for k in range(3))
        if min(D[s].shape)<2:continue
        p=P[s];n=np.sin(p[...,0]*.8+i)*np.cos(p[...,2]*.7+j)*.16;D[s]=smn(D[s],kaps(p,a,b,1.05,1.05)+n,1.3)
    v,f,_,_=marching_cubes(np.pad(D,1,constant_values=3.),0,spacing=(h,)*3);v=v-h+np.array([x[0] for x in g]);ob(mesh('tra',v,f[:,::-1].copy(),KEM(dol=.35,to=1.3,ic=.07,dam=None)));kt=cKDTree(v[::3])
    pts=sec(470,((-15,15),(.2,13),(-25,25)),2.2,lambda p:kt.query(p)[0]>1.15 and float(D[tuple(int(np.clip((p[k]-g[k][0])/h,0,D.shape[k]-1)) for k in range(3))])>.6);print('dal',len(E_),len(pts))
    kv,kf=kure(1,4);MM=[mesh('h%d'%k,kv*(1+gur(kv+k*4,1.7,.12))[:,None],kf,mat('hc%d'%k,c,e,.7,.25,ic=.08,camsi=True,alfa=.45)) for k,(c,e) in enumerate((('#d97aa8','#ffd8ea'),('#c84a62','#ffb8b8'),('#b487d8','#eedcff')))];mc=mesh('ck',*kure(1,3),mat('ck','#5a2a94','#c8a4ff',.6,.3,ic=.18,tane=.5,tolc=3));my=mesh('yag',kv,kf,mat('yag','#f2bd55','#fff0b8',.7,.15,ic=.12));HC=[]
    for i,p in enumerate(pts):
        r=rng.uniform(1.0,1.3);z=rng.random();b=np.hypot(p[0],p[2])/30
        if z<.10:HC.append((ob(my),None,p,r*1.25,b,rng.uniform(0,6.28,3)))
        else:HC.append((ob(MM[int(rng.integers(3))]),ob(mc),p,r,b,rng.uniform(0,6.28,3)))
    al=al_mesh(.98);RB=[]
    for i in range(190):p=pts[int(rng.integers(len(pts)))];RB.append((ob(al),p,np.array([p[0]*1.25+rng.normal(0,3),-rng.uniform(15,27),p[2]*1.05-rng.uniform(4,18)]),rng.random(),rng.uniform(0,6.28,3)))
    def kare(u,t):
        for o,c,p,r,b,f_ in HC:
            s=ss(.03+.24*b,.13+.24*b,u)*(1+.04*math.sin(t*3+f_[0]));q=p+.15*np.sin(t+f_);o.location=Vector(q);o.scale=(r*s+1e-3,)*3;o.rotation_euler=f_+t*.2
            if c:c.location=Vector(q+[.15,-.25,.1]);c.scale=(r*.56*s+1e-3,)*3
        for o,a,b,f_,r in RB:q=(f_+t*.30)%1;o.location=Vector(a*(1-q)+b*q+np.array([0,0,2.2*math.sin(q*math.pi)]));o.rotation_euler=r+t*np.array([.9,.6,.4]);o.scale=(ss(.36,.50,u)*min(1,q*4,(1-q)*7)*1.0+1e-3,)*3
        d=lerp(34,47,ss(.0,.7,u));a=lerp(-.30,.22,u);bak((d*math.sin(a),-d*math.cos(a),lerp(4,1,u)),(0,3,0));anc('ilk',pts[int(np.argmin(np.abs(pts-np.array([-5,-3,6])).sum(1)))]);anc('kem',v[int(np.argmin(np.abs(v-np.array([5,-3,-6])).sum(1)))])
    return kare
def m9():
    """yikan hucre oyar, yapan hucreler doldurur; sonra bacaktaki kemige uzaklas"""
    lens(34);K_=25.;zf=22.;yb=np.linspace(-4,0,400);yq=yb[int(np.argmax(fsdf(np.c_[0*yb-1.6,yb,0*yb+zf])<0))];O_=np.array([-1.6,yq,zf]);fon(9000)
    gunes((.45,.75,-.62),1.8,(1,.95,.88),15);gunes((-.9,.35,.30),1.0,(1,.55,.50),20);gunes((.25,-.8,-.5),.95,(1,.75,.65),20);gunes((.8,.5,.35),.45,(.55,.62,1),20)
    # yuzey yamasi: silindir benzeri, sdf'den y
    nx,nz=170,250;xs=np.linspace(-30,30,nx);zs=np.linspace(-46,46,nz);X,Z=np.meshgrid(xs,zs,indexing='ij');lo=np.full(X.size,yq-.6);hi=np.full(X.size,yq+1.6);px=X.ravel()/K_+O_[0];pz=Z.ravel()/K_+zf
    for _ in range(22):m_=(lo+hi)/2;ic=fsdf(np.c_[px,m_,pz])<0;hi=np.where(ic,m_,hi);lo=np.where(ic,lo,m_)
    Y0=((hi-yq)*K_).reshape(nx,nz);pp=np.c_[X.ravel(),0*X.ravel(),Z.ravel()];pu=(gur(pp,.22,.55)+gur(pp,.8,.16)).reshape(nx,nz);sc=(gur(pp+31,.30,1.0)).reshape(nx,nz);ken=np.clip((30-np.abs(X))/5,0,1)*np.clip((46-np.abs(Z))/6,0,1)
    c1,c2,c3,c4=[np.array(linlin(h)) for h in('#eed8b2','#c98a64','#c2604e','#fff3d6')];lk=np.clip(.5+gur(pp+9,.35,1.2),0,1)[:,None];ana=c1*(1-.55*lk)+c2*.55*lk;kb_=ken.ravel()[:,None]**1.5;fl=np.clip(.5+gur(np.c_[px,(hi),pz],.8,1.),0,1)[:,None];duz=c1*(1-.45*fl)+c2*.45*fl;ana=ana*kb_+(1-kb_)*duz;ym=ob(mesh('yama',np.c_[X.ravel(),Y0.ravel(),Z.ravel()],izgara(nx,nz),mat('yama','#ffffff','#fff4de',.25,.36,ic=.12,attr=True,tane=.35,tolc=1.6),col=ana))
    # osteoklast
    mo=mat('ok','#b45ad0','#f6d8ff',.8,.22,ic=.08,camsi=True,alfa=.55,tane=.2,tolc=.8);kv,kf=kure(1,6);bv=kv*[8.2,4.6,7.4];bv=bv*(1+gur(kv,1.5,.28)+gur(kv,4,.07))[:,None];ok=ob(mesh('okl',bv,kf,mo));cm_=mesh('ck',*kure(1,3),mat('ck','#4a1f8c','#d0a8ff',.7,.3,ic=.25,tane=.5,tolc=2));CK=[(ob(cm_,sc=1.35),np.array([4.3*math.cos(a)*(1 if i<7 else .3),-1.2-.6*(i%2),3.8*math.sin(a)*(1 if i<7 else .3)])) for i,a in enumerate(np.linspace(0,2*math.pi,7,endpoint=False).tolist()+[.5,3.4])]
    fr=[];zfn=np.linspace(0,1,40)
    # asit damlalari/kopan parcalar
    kr=kristal(.42,.2);KR=[(ob(kr),rng.uniform(-6,6),rng.uniform(-6,3),rng.random(),rng.normal(0,1,3)) for _ in range(70)]
    # osteoblastlar
    hv,hf=kure(1,4);q=np.sign(hv)*np.abs(hv)**.62;q=q*(1+gur(hv,2,.08))[:,None];mb=mat('obl','#ffb43a','#fff0c0',.8,.25,ic=.16,camsi=True,alfa=.62);mbm=mesh('obl',q*[1.45,1.15,1.35],hf,mb);cn=mesh('cn',*kure(.62,3),mat('cn','#b0462a','#ffc8a0',.6,.3,ic=.2));OB=[(ob(mbm),ob(cn),(i%5-2)*2.75+(.9 if (i//5)%2 else -.4),(i//5)*2.75,rng.uniform(0,6.28)) for i in range(20)]
    # uzak: kemik + beden
    fv,ff=femur(.2);fr_=(gur(fv+3,.55,1.)+1)/2;fr_=np.argsort(np.argsort(fr_))/len(fr_);fw=(fv-O_)*K_;fw[:,1]+=.9;lk=np.clip(.5+gur(fv,.8,1.),0,1)[:,None];fc=c1*(1-.45*lk)+c2*.45*lk;fem=ob(mesh('fem',fw,ff,mat('fem','#ffffff','#fff6e2',.45,.36,ic=.30,attr=True,tane=.2,tolc=.05),col=fc));sgl=2500.
    ins=ob(mesh('insan',V['iv'],V['if'],mat('insan','#1b3a63','#9fd0ff',1.0,.4,ic=.03,camsi=True,alfa=.16)),((0+.112)*sgl,40,(-(zf/100+.472))*sgl),(0,0,0),sgl);al=np.array(linlin(ALT_))
    def oy(z_,x_,za,zb):
        """za: klast z'si (asagi gider), zb: blast on kenari"""
        en=6.4+1.2*np.sin(z_*.45);pr=np.clip(1-(np.abs(x_)/en)**4,0,1);kaz=ss_(z_,za-3,za+3)*(1-ss_(z_,30,35));dol=ss_(z_,zb-2,zb+7);return pr*kaz,dol
    def kare(u,t):
        a_=min(u,.62);za=lerp(9,-24,(a_/.62)**.9);zb=lerp(44,4,ss(.08,.46,u));o_,dl=oy(Z,X,za,zb);der=4.6*o_*(1-dl)*(1+.35*sc);Y=Y0+pu*ken*(1-ss(.1,.55,ss(.46,.80,u)))+der+(1-ken)*1.0
        zs_=ss(.46,.62,u);an_=ana*(1-zs_)+duz*zs_;k=np.clip(o_*(1-dl),0,1).ravel()[:,None];y=np.clip(o_*dl,0,1).ravel()[:,None];c=an_*(1-k)+c3*k;c=c*(1-y)+c4*y;upd(ym,np.c_[X.ravel(),Y.ravel(),Z.ravel()]);updc(ym,c)
        ok.location=(.5*math.sin(t*1.3),-.4,za);ok.scale=(1+.04*math.sin(t*3),1+.05*math.sin(t*2.4),1-.04*math.sin(t*3));ok.rotation_euler=(0,.12*math.sin(t*1.1),0)
        for o,p in CK:o.location=Vector(p+np.array(ok.location)+.2*np.sin(t*1.6+p))
        for i,(o,x,z,f_,e) in enumerate(KR):q=(f_+t*.8)%1;o.location=(x*(1+.7*q),2.5-13*q,za+z+3*q*e[2]);o.rotation_euler=e*3+t*3*e;o.scale=(min(1,q*6,(1-q)*4)*1.1+1e-3,)*3
        for o,n,x,dz,f_ in OB:z_=zb+dz-1.0;s=1-ss(33,40,z_);o.location=(x,2.0+.02*x*x+.25*math.sin(t*3+f_)-2.2*(dz/11),z_);n.location=(x,o.location[1]-.5,z_);o.scale=n.scale=(s+1e-3,)*3;o.rotation_euler=(.1*math.sin(t*2+f_),.1*math.cos(t*2.3+f_),0)
        z=ss(.46,.80,u);d=math.exp(lerp(math.log(74),math.log(4300),z));w=ss(.52,.80,u);w2=((fr_-t*.055)%1)<.13;w2=np.clip((.13-((fr_-t*.055)%1))/.02,0,1)[:,None]*ss(.70,.80,u);updc(fem,fc*(1-w2)+al*2.6*w2)
        yn=ym.data.materials[0].node_tree.nodes;yn['P'].inputs['Emission Strength'].default_value=lerp(.12,.30,ss(.0,.16,z));[setattr(q.inputs['Strength'],'default_value',.35*(1-ss(.05,.5,z))) for q in yn if q.type=='BUMP'];ym.hide_render=bool(z>.80);fem.hide_render=bool(z<.12)
        ga=ss(.45,.95,z);ins.data.materials[0].node_tree.nodes['GEN'].inputs[1].default_value=ga;ins.hide_render=bool(ga<=0);h=lerp(np.array([0,0,-1.]),np.array([.10*sgl,0,-30.]),z**6);a=lerp(-.30,.16,u);bak((h[0]+d*math.sin(a),h[1]-d*math.cos(a),h[2]+d*.10),h);anc('okl',(3.,-4.6,za+1.));anc('obl',(-3.,-1.,zb+3));anc('fem',(0,0,0))
    return kare
def _gizle(ad):
    def kur():
        k=_KUR[ad]();giz=set()
        def kare(u,t):
            k(u,t)
            for o in S.objects:
                if o.type!='MESH':continue
                az=max(abs(x) for x in o.scale)<.0025
                if az and not o.hide_render:o.hide_render=True;giz.add(o.name)
                elif not az and o.name in giz:o.hide_render=False;giz.discard(o.name)
        return kare
    return kur
_KUR={'m%d'%i:globals()['m%d'%i] for i in range(1,10)}
for _i in _KUR:globals()[_i]=_gizle(_i)
exec(_t)
