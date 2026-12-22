import bpy,math,random,sys,os
from math import sin,cos,pi
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;OB=[]
def mat(ad,c,r=.75,tip=None,o=1.):
    m=bpy.data.materials.new(ad);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=r
    def N(t,**k):
        x=n.nodes.new(t)
        for a,v in k.items():setattr(x,a,v)
        return x
    tc=N('ShaderNodeTexCoord');no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.3*o;no.inputs['Detail'].default_value=6;n.links.new(tc.outputs['Object'],no.inputs['Vector'])
    cr=N('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[1].position=.72
    cr.color_ramp.elements[0].color=(*[v*.74 for v in c],1);cr.color_ramp.elements[1].color=(*[min(1,v*1.12) for v in c],1);n.links.new(no.outputs[0],cr.inputs[0]);son=cr.outputs[0]
    if tip=='damar':
        w=N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=2.2;w.inputs['Detail'].default_value=9;w.inputs['Distortion'].default_value=2.4;n.links.new(tc.outputs['Object'],w.inputs['Vector'])
        r2=N('ShaderNodeValToRGB');e=r2.color_ramp.elements;e[0].position=.47;e[1].position=.5;e.new(.53);e[0].color=(0,0,0,1);e[1].color=(1,1,1,1);e[2].color=(0,0,0,1);n.links.new(w.outputs[0],r2.inputs[0])
        mx=N('ShaderNodeMix',data_type='RGBA');n.links.new(r2.outputs[0],mx.inputs[0]);n.links.new(son,mx.inputs[6]);mx.inputs[7].default_value=(*[v*.45 for v in c],1);son=mx.outputs[2]
    n.links.new(son,b.inputs['Base Color']);return m
M=dict(mermer=mat('mermer',(.80,.74,.64)),duvar=mat('duvar',(.70,.62,.50),o=.6),bal=mat('bal',(.80,.52,.25),.4,'damar'),heykel=mat('heykel',(.86,.82,.75),.6),ic=mat('ic',(.62,.36,.24),o=.7),
 zemin=mat('zemin',(.60,.55,.46),o=.4),toprak=mat('toprak',(.36,.23,.13),.95,o=1.6),kiremit=mat('kiremit',(.66,.27,.14)),ahsap=mat('ahsap',(.36,.20,.10),o=3),rulo=mat('rulo',(.98,.86,.60),o=5),tepe=mat('tepe',(.33,.35,.17),.95,o=.1),
 selvi=mat('selvi',(.10,.20,.09),.95,o=3),ten=mat('ten',(.62,.38,.25)),sac=mat('sac',(.10,.06,.04)),k1=mat('k1',(.86,.82,.72)),k2=mat('k2',(.62,.13,.10)),k3=mat('k3',(.12,.34,.40)),k4=mat('k4',(.78,.52,.16)),koyu=mat('koyu',(.09,.07,.06)),ekran=mat('ekran',(.96,.93,.84),.5),cam=mat('cam',(.03,.035,.05),.25),lahit=mat('lahit',(.88,.84,.76),.5,'damar'),yer=mat('yer',(.74,.64,.52)))
def ob(ad,v,f,m,pid,duz=True,yer=(0,0,0),rot=0,olc=1):
    me=bpy.data.meshes.new(ad);me.from_pydata(v,[],f);me.materials.append(M[m]);me.update()
    if not duz:
        for p in me.polygons:p.use_smooth=True
    o=bpy.data.objects.new(ad,me);S.collection.objects.link(o);o.pass_index=pid;o.location=yer;o.rotation_euler[2]=rot;o.scale=(olc,)*3;OB.append(o);return o
class T:  # birikimli ağ
    def __init__(s):s.v=[];s.f=[]
    def kutu(s,x0,x1,y0,y1,z0,z1):
        n=len(s.v);s.v+=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]
        s.f+=[tuple(n+i for i in q) for q in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))];return s
    def torna(s,pr,x=0,y=0,k=28,kat=None,kapak=True):
        n=len(s.v)
        for r,z in pr:
            for i in range(k):
                a=2*pi*i/k;q=kat(a,z) if kat else 1;s.v.append((x+r*q*cos(a),y+r*q*sin(a),z))
        for j in range(len(pr)-1):
            for i in range(k):i2=(i+1)%k;s.f.append((n+j*k+i,n+j*k+i2,n+(j+1)*k+i2,n+(j+1)*k+i))
        if kapak:s.f.append(tuple(n+(len(pr)-1)*k+i for i in range(k)));s.f.append(tuple(n+i for i in reversed(range(k))))
        return s
    def profil(s,pts,x0,x1):  # y-z profilini x boyunca uzat
        n=len(s.v);m=len(pts);s.v+=[(x0,y,z) for y,z in pts]+[(x1,y,z) for y,z in pts]
        s.f+=[(n+i,n+(i+1)%m,n+m+(i+1)%m,n+m+i) for i in range(m)]+[tuple(n+i for i in reversed(range(m))),tuple(n+m+i for i in range(m))];return s
    def duvar(s,a0,a1,z0,z1,del_,d0,d1,eks='x'):  # delikli duvar: del_=[(a0,a1,z0,z1)]
        xs=sorted({a0,a1,*[q for h in del_ for q in h[:2]]})
        for i in range(len(xs)-1):
            p,q=xs[i],xs[i+1];o=sorted((h[2],h[3]) for h in del_ if h[0]<=p+1e-6 and h[1]>=q-1e-6);z=z0
            for u,w in o+[(z1,z1)]:
                if u>z+1e-6:
                    s.kutu(p,q,d0,d1,z,u) if eks=='x' else s.kutu(d0,d1,p,q,z,u)
                z=max(z,w)
        return s
    def ob(s,*a,**k):return ob('o',s.v,s.f,*a,**k)
def yaprak(t,x,y,z,a,h,w,cik):
    n=len(t.v);K=6
    for j in range(K+1):
        u=j/K;r=.0+cik*u**2.2;zz=z+h*(sin(u*pi*.62)/sin(pi*.62)) if u<.8 else z+h*(1.0-(u-.8)*.55);g=w*(.55+.6*sin(pi*min(1,u*.9)))*(1-u**5*.6)
        for q,d in((-1,.0),(-.5,.035),(0,.06),(.5,.035),(1,.0)):
            rr=r+d;px=rr*cos(a)-q*g*sin(a);py=rr*sin(a)+q*g*cos(a);t.v.append((x+px,y+py,zz))
    for j in range(K):
        for i in range(4):b=n+j*5+i;t.f.append((b,b+1,b+6,b+5))
def sutun(x,y,z,h,r,pid,ust=False):
    ph=.95 if not ust else .7
    t=T();g=r*1.55
    t.kutu(x-g*1.12,x+g*1.12,y-g*1.12,y+g*1.12,z,z+.14).kutu(x-g,x+g,y-g,y+g,z+.14,z+ph-.12).kutu(x-g*1.12,x+g*1.12,y-g*1.12,y+g*1.12,z+ph-.12,z+ph)
    zb=z+ph;t.torna([(r*1.38,zb),(r*1.44,zb+.06),(r*1.36,zb+.12),(r*1.14,zb+.15),(r*1.14,zb+.18),(r*1.26,zb+.21),(r*1.24,zb+.27),(r*1.04,zb+.30)],x,y);t.ob('mermer',pid)
    ch=r*2.25;zt=z+h-ch;pr=[]
    for i in range(13):
        u=i/12;pr.append((r*(1-.15*u**1.7),zb+.30+(zt-zb-.30)*u))
    pr+=[(r*.96,zt),(r*.96,zt+.05)];T().torna(pr,x,y,36).ob('bal',pid,False)
    t=T();t.torna([(r*.84,zt+.05),(r*.86,zt+ch*.45),(r*1.0,zt+ch*.75),(r*1.28,zt+ch*.88)],x,y,24)
    for k,(n,hh,c) in enumerate(((8,.46,.30),(8,.74,.36))):
        for i in range(n):a=2*pi*(i+.5*k)/n;yaprak(t,x+cos(a)*r*.82,y+sin(a)*r*.82,zt+.05,a,ch*hh,r*.26,r*c)
    for i in range(4):
        a=pi/4+i*pi/2;cx,cy=x+cos(a)*r*1.42,y+sin(a)*r*1.42;n=len(t.v)
        for s2 in(-1,1):
            for q in range(12):
                b=2*pi*q/12;t.v.append((cx+cos(a)*cos(b)*r*.27-sin(a)*s2*r*.13,cy+sin(a)*cos(b)*r*.27+cos(a)*s2*r*.13,zt+ch*.72+sin(b)*r*.27))
        for q in range(12):q2=(q+1)%12;t.f.append((n+q,n+q2,n+12+q2,n+12+q))
        t.f+=[tuple(n+q for q in range(12)),tuple(n+12+q for q in reversed(range(12)))]
    g=r*1.5;t.kutu(x-g,x+g,y-g,y+g,zt+ch*.88,zt+ch);t.ob('mermer',pid)
def sacak(x0,x1,yb,yo,z,h,pid,onden=True):
    """arşitrav+friz+dişli korniş; yb arka, yo ön düzlem"""
    a,b,c=h*.36,h*.62,h;t=T()
    t.kutu(x0,x1,yo,yb,z,z+a*.33).kutu(x0-.03,x1+.03,yo-.03,yb,z+a*.33,z+a*.66).kutu(x0-.06,x1+.06,yo-.06,yb,z+a*.66,z+a).kutu(x0-.11,x1+.11,yo-.11,yb,z+a-.05,z+a+.03)
    t.kutu(x0-.02,x1+.02,yo-.02,yb,z+a,z+b)
    n=max(3,int((x1-x0)/.42))
    for i in range(n):  # friz sarmal kabartması yerine rozetler
        cx=x0+(i+.5)*(x1-x0)/n;m=len(t.v);t.torna([(h*.10,0),(h*.10,.05),(h*.04,.07)],0,0,10)
        for q in range(m,len(t.v)):
            X,Y,Z=t.v[q];t.v[q]=(cx+X,yo-.02-Z,z+(a+b)/2+Y)
    n=max(4,int((x1-x0)/.17))
    for i in range(n):p=x0+(i+.2)*(x1-x0)/n;t.kutu(p,p+(x1-x0)/n*.6,yo-.12,yo,z+b,z+b+h*.10)
    for i in range(int((yb-yo)/.17)):p=yo+i*.17;t.kutu(x0-.12,x0,p,p+.1,z+b,z+b+h*.1);t.kutu(x1,x1+.12,p,p+.1,z+b,z+b+h*.1)
    for i,(d,q0,q1) in enumerate(((.15,.72,.76),(.30,.76,.88),(.36,.88,.94),(.42,.94,1.))):t.kutu(x0-d,x1+d,yo-d,yb,z+h*q0,z+h*q1)
    t.ob('mermer',pid)
def figur(x,y,z,boy,m,pid,rot=0,tas=False,kol=(.5,-.3),kitap=False,yas=0):
    h=boy;t=T();f1=random.random()*6
    pr=[(.215,0),(.205,.08),(.175,.22),(.155,.38),(.150,.50),(.135,.58),(.128,.64),(.150,.72),(.158,.77),(.120,.815),(.055,.835)]
    def kv(a,zz):
        u=zz/h;e=1/math.sqrt((cos(a)/1.0)**2+(sin(a)/.66)**2)
        return e*(1+(.085*sin(11*a+f1+5*u)+.04*sin(19*a+2*f1-9*u))*max(.12,1-u*1.05))
    P=[]
    for i in range(len(pr)-1):
        for j in range(3):u=j/3;P.append((h*(pr[i][0]*(1-u)+pr[i+1][0]*u),h*(pr[i][1]*(1-u)+pr[i+1][1]*u)))
    P.append((h*pr[-1][0],h*pr[-1][1]));t.torna(P,0,0,44,kv);o1=t.ob(m,pid,False,(x,y,z),rot)
    t=T()  # çapraz şal kıvrımları
    n0=len(t.v)
    for j in range(8):
        for i in range(17):
            a=-pi*.95+i/16*pi*1.15;zz=h*(.40+.052*j+.10*(i/16));q=[p for p in P if p[1]<=zz][-1][0];e=1/math.sqrt(cos(a)**2+(sin(a)/.66)**2)
            rr=q*e*1.05+h*.014*(1 if j%2 else .1)+h*.006;t.v.append((rr*cos(a),rr*sin(a),zz))
    for j in range(7):
        for i in range(16):b=n0+j*17+i;t.f.append((b,b+1,b+18,b+17))
    t.ob(m if tas else ('k1' if m!='k1' else 'k2'),pid,False,(x,y,z),rot)
    te='heykel' if tas else 'ten';t=T();t.torna([(h*.036,h*.80),(h*.034,h*.87)],0,0,14)
    t.torna([(h*.001,h*.848),(h*.032,h*.858),(h*.047,h*.88),(h*.053,h*.91),(h*.052,h*.945),(h*.040,h*.975),(h*.001,h*.988)],0,-h*.006,18,lambda a,z:1+.10*max(0,-sin(a))**8)
    def kap(p,q,r0,r1):
        import mathutils as mu
        p,q=mu.Vector(p),mu.Vector(q);d=(q-p);R=d.to_track_quat('Z','Y').to_matrix();n=len(t.v);K=10
        for u,r in((0,r0*.4),(.03,r0),(.5,(r0+r1)/2),(.97,r1),(1,r1*.4)):
            for i in range(K):a=2*pi*i/K;t.v.append(tuple(p+d*u+R@mu.Vector((r*cos(a),r*sin(a),0))))
        for j in range(4):
            for i in range(K):i2=(i+1)%K;t.f.append((n+j*K+i,n+j*K+i2,n+(j+1)*K+i2,n+(j+1)*K+i))
    for s2,ac in((-1,kol[0]),(1,kol[1])):
        om=(s2*h*.145,-.01*h,h*.775);di=(s2*h*(.185),-h*.05,h*(.60));el=(s2*h*(.185-.09*abs(ac)),-h*(.06+.15*abs(ac)),h*(.60+.20*ac)) if ac else (s2*h*.18,-h*.05,h*.46)
        kap(om,di,h*.034,h*.028);kap(di,el,h*.027,h*.019)
        if kitap and s2<0:
            z2=len(t.v)
    t.ob(te,pid,False,(x,y,z),rot)
    t=T();t.torna([(h*.056,h*.905),(h*.060,h*.93),(h*.055,h*.965),(h*.035,h*.99),(h*.001,h*.998)],0,h*.010,18,lambda a,z:1+.05*sin(9*a));t.torna([(.001,h*.90),(h*.028,h*.915),(h*.028,h*.94),(.001,h*.955)],0,h*.066,12)
    t.ob('heykel' if tas else 'sac',pid,False,(x,y,z),rot)
    if kitap:
        t=T();t.torna([(h*.022,-h*.09),(h*.022,h*.09)],0,0,12);v=[(p[2]-h*.02,p[0]-h*.20,p[1]+h*.66) for p in t.v];ob('r',v,t.f,'rulo',pid,True,(x,y,z),rot)
XS=[-8.7,-6.9,-3.5,-1.7,1.7,3.5,6.9,8.7]
HILE=float(os.environ.get('HILE','.35'))   # kenar sütunları orta sütunlardan kısa
Z0=2.16;HL=6.6;ZL=Z0+HL;HE=1.15;ZU=ZL+HE;HU=5.0
bomb=lambda x:.16*(1-(x/10.5)**2)
def basamak():
    for i in range(9):
        t=T();y0=-2.7-(8-i)*.42;n=24
        xs=[-10.6+21.2*j/n for j in range(n+1)]
        for j in range(n):
            a,b=xs[j],xs[j+1];zt=(i+1)*.24;k=len(t.v)
            c0,c1=bomb(a)*(i/8),bomb(b)*(i/8)
            t.v+=[(a,y0,i*.24-.3),(b,y0,i*.24-.3),(b,y0,zt+c1),(a,y0,zt+c0),(a,1.2,zt+c0),(b,1.2,zt+c1)];t.f+=[(k,k+1,k+2,k+3),(k+3,k+2,k+5,k+4)]
        t.kutu(-10.6,-10.59,y0,1.2,-.1,(i+1)*.24).kutu(10.59,10.6,y0,1.2,-.1,(i+1)*.24).ob('mermer',2)
    T().kutu(-11.5,-10.6,-6.2,1.2,-.1,2.5).kutu(10.6,11.5,-6.2,1.2,-.1,2.5).ob('mermer',2)
def kapi(t,k,x,w,h,z):
    for d,o in((.38,.16),(.24,.22),(.10,.28)):
        t.kutu(x-w/2-d,x-w/2-d+.14,-o,0,z,z+h+d).kutu(x+w/2+d-.14,x+w/2+d,-o,0,z,z+h+d).kutu(x-w/2-d-.012,x+w/2+d+.012,-o-.012,0,z+h+d-.14,z+h+d+.012)
    t.kutu(x-w/2-.55,x+w/2+.55,-.42,0,z+h+.5,z+h+.62).kutu(x-w/2-.65,x+w/2+.65,-.52,0,z+h+.62,z+h+.74)
MOD=False
def cephe(sutunlu=True,mod=False):
    ks=[(-5.2,1.75,3.6),(0,2.1,4.3),(5.2,1.75,3.6)];ns=[-7.8,-2.6,2.6,7.8]
    dl=[(x-w/2,x+w/2,Z0,Z0+h) for x,w,h in ks]+[(x-.55,x+.55,Z0+5.0,Z0+6.1) for x in(-5.2,5.2)]+[(-.65,.65,Z0+5.35,Z0+6.3)]
    nh=[(x-.62,x+.62,Z0+1.25,Z0+4.35) for x in ns]
    T().duvar(-9.9,9.9,Z0,ZU,dl+nh,0,.9).ob('duvar',30);t=T()
    for h in nh:t.kutu(h[0],h[1],.62,.9,h[2],h[3])
    t.ob('ic',30);t=T()
    for x,w,h in ks:kapi(t,0,x,w,h,Z0)
    for x in ns:
        for s2 in(-1,1):t.kutu(x+s2*.72-.1,x+s2*.72+.1,-.14,0,Z0+1.1,Z0+4.5)
        t.kutu(x-.95,x+.95,-.3,0,Z0+4.5,Z0+4.72).kutu(x-.9,x+.9,-.42,.62,Z0+1.0,Z0+1.25).kutu(x-.7,x+.7,-.25,0,Z0,Z0+1.0)
    # duvar taşı derzleri
    t.ob('mermer',31);t=T()
    for i in range(14):
        z=Z0+.62*i
        for a,b in((-9.92,-8.75),(8.75,9.92)):t.kutu(a,b,-.012,0,z,z+.6) if z+.6<ZU else None
    t.ob('duvar',30)
    mod or T().kutu(-9.8,9.8,1.2,1.3,Z0,ZU).ob('koyu',30);mod or T().kutu(-10.9,-9.9,.25,.9,0,HZ+.1).kutu(9.9,10.9,.25,.9,0,HZ+.1).ob('duvar',34)
    if not sutunlu:return
    for i,x in enumerate(XS):k=HILE*(abs(x)/8.7)**2;sutun(x,-1.75,Z0+bomb(x),HL-bomb(x)-0,.36-.05*(abs(x)>5)*(HILE>0),10+i)
    for i in range(4):sacak(XS[2*i]-.42,XS[2*i+1]+.42,.0,-2.17,ZL,HE,20+i)
    t=T();  # girintili saçak
    for a,b in((-9.95,-9.12),(-6.48,-3.92),(-1.28,1.28),(3.92,6.48),(9.12,9.95)):pass
    sacak(-9.95,9.95,.9,-.18,ZL,HE,24)
def ust(sutunlu=True,mod=False):
    dl=[(x-w/2,x+w/2,ZU+1.0,ZU+3.6) for x,w in((-5.2,1.6),(0,1.9),(5.2,1.6))];T().duvar(-9.9,9.9,ZU,ZU+HU+.85,dl,0,.9).ob('duvar',32)
    t=T()
    for x,w in((-5.2,1.6),(0,1.9),(5.2,1.6)):kapi(t,0,x,w,2.6,ZU+1.0)
    t.ob('mermer',33);mod or T().kutu(-9.8,9.8,1.2,1.3,ZU,ZU+HU).ob('koyu',32)
    if not sutunlu:return
    for i,x in enumerate(XS):sutun(x,-1.75,ZU,HU,.27,40+i,True)
    ZP=ZU+HU;h=.85
    for i,(a,b,tr) in enumerate(((-6.9,-3.5,0),(-1.7,1.7,1),(3.5,6.9,0))):
        x0,x1=a-.36,b+.36;sacak(x0,x1,0,-2.1,ZP,h,50+i);c=(x0+x1)/2;w=(x1-x0)/2+.42;yo=-2.52
        for d,o in((0,0),(.16,.24)):
            if tr:p=[(c-w+d*2.4,ZP+h),(c+w-d*2.4,ZP+h),(c,ZP+h+1.45-d*1.3)]
            else:
                p=[(c-w+d*1.8,ZP+h)];p+=[(c-(w-d*1.8)*cos(pi*q/18),ZP+h+(1.15-d)*sin(pi*q/18)) for q in range(1,18)][::1]+[(c+w-d*1.8,ZP+h)];p=[p[0]]+[p[-1]]+p[1:-1][::-1]
            n=len(p);y0=yo+o if d==0 else yo-.0+.0;v=[(X,yo+(0 if d==0 else .30),Z) for X,Z in p]+[(X,0,Z) for X,Z in p]
            if d==0:
                q=[]
                cz=ZP+h+.12
                for X,Z in p:q.append((c+(X-c)*.80,cz+(Z-cz)*.72 if Z>cz else cz))
                v+= [(X,yo,Z) for X,Z in q]+[(X,yo+.34,Z) for X,Z in q]
                f=[(i2,(i2+1)%n,n+(i2+1)%n,n+i2) for i2 in range(n)]+[(i2,2*n+i2,2*n+(i2+1)%n,(i2+1)%n) for i2 in range(n)]+[(2*n+i2,3*n+i2,3*n+(i2+1)%n,2*n+(i2+1)%n) for i2 in range(n)]+[tuple(3*n+i2 for i2 in range(n))]
                ob('al',v,f,'mermer',50+i)
        t=T();m=len(t.v);t.torna([(.34,0),(.36,.05),(.22,.10),(.05,.13)],0,0,20)
        for q in range(len(t.v)):X,Y,Z=t.v[q];t.v[q]=(c+X,yo+.30-Z,ZP+h+.52+Y)
        t.ob('mermer',50+i)
    for i,x in((0,-8.7),(1,8.7)):sacak(x-.4,x+.4,0,-2.1,ZP,h,53+i)
    sacak(-9.95,9.95,.9,-.18,ZP,h,55)
def heykeller():
    for i,x in enumerate([-7.8,-2.6,2.6,7.8]):figur(x,.12,Z0+1.25,2.55,'heykel',60+i,.12*(1 if x<0 else -1),True,((.5,-.1),(.9,0),(.3,.6),(0,.8))[i])
KT=int(os.environ.get('KT','3'))
def nisler(L):
    return [(c-.62,c+.62,Z0+1.0+k*3.75,Z0+1.0+k*3.75+2.5) for c in L for k in range(KT)]
HZ=Z0+(12.4 if KT==3 else 3.85)
def salon(cift=True,kes=None):
    y0=1.0 if kes is None else kes;Y1=12.;
    yan=[c for c in(3.0,6.2,9.4) if c-.7>y0];ark=[-6.6,-4.2,4.2,6.6]
    na=nisler(ark);nb=nisler(yan)
    t=T().duvar(-8.5,8.5,Z0,HZ,na+[(-2.2,2.2,Z0,min(HZ,Z0+9.5))],Y1,Y1+.75).duvar(y0,Y1,Z0,HZ,nb,-9.25,-8.5,'y').duvar(y0,Y1,Z0,HZ,nb,8.5,9.25,'y');t.ob('ic',70)
    t=T()
    for h in na:t.kutu(h[0],h[1],Y1+.60,Y1+.75,h[2],h[3])
    for h in nb:t.kutu(-9.25,-9.1,h[0],h[1],h[2],h[3]).kutu(9.1,9.25,h[0],h[1],h[2],h[3])
    t.ob('ahsap',70)
    # niş çerçeveleri + rulolar
    c=T();r=T();raf=T()
    def nis(h,kon):
        a,b,z0,z1=h
        def K(p,q,d0,d1,u,w,t):
            if kon=='a':t.kutu(p,q,Y1+d0,Y1+d1,u,w)
            elif kon=='l':t.kutu(-8.5-d1,-8.5-d0,p,q,u,w)
            else:t.kutu(8.5+d0,8.5+d1,p,q,u,w)
        K(a-.16,a,-.08,0,z0-.1,z1+.16,c);K(b,b+.16,-.08,0,z0-.1,z1+.16,c);K(a-.22,b+.22,-.14,0,z1+.16,z1+.32,c);K(a-.22,b+.22,-.14,0,z0-.22,z0-.1,c)
        for j in range(4):
            z=z0+j*(z1-z0)/4;K(a,b,.06,.6,z,z+.04,raf)
            for q in range(3):
                n=7-q
                for i in range(n):
                    if random.random()<.06:continue
                    R=.083;p=a+.10+(i+.5*q)*.172;zz=z+.04+R+q*.146;m=len(r.v);r.torna([(R,0),(R,.42),(R*.3,.42),(R*.3,.47)],0,0,9);o=.05+random.random()*.07
                    for e in range(m,len(r.v)):
                        X,Y,Z=r.v[e];d=.55-Z+o-.05
                        r.v[e]=(p+X,Y1+d,zz+Y) if kon=='a' else ((-8.5-d,p+X,zz+Y) if kon=='l' else (8.5+d,p+X,zz+Y))
    for h in na:nis(h,'a')
    for h in nb:nis(h,'l');nis(h,'r')
    c.ob('mermer',70);r.ob('rulo',72);raf.ob('ahsap',72)
    if cift:T().kutu(-10.3,10.3,Y1+1.75,Y1+2.35,Z0-.0,HZ).kutu(-10.9,-10.3,y0,Y1+2.35,Z0,HZ).kutu(10.3,10.9,y0,Y1+2.35,Z0,HZ).ob('duvar',74)
    # apsis
    t=T();n=20
    for i in range(n):
        a0,a1=pi*i/n,pi*(i+1)/n;p=lambda a,R:(R*cos(a),Y1+.0+R*sin(a)*.72);k=len(t.v)
        for z in(Z0,Z0+8. if KT==3 else HZ):
            for a,R in((a0,2.2),(a1,2.2),(a1,2.5),(a0,2.5)):X,Y=p(a,R);t.v.append((X,Y,z))
        t.f+=[(k,k+1,k+5,k+4),(k+2,k+3,k+7,k+6),(k+4,k+5,k+6,k+7)]
        for j in range(6 if KT==3 else 0):
            b0,b1=j/6*pi/2,(j+1)/6*pi/2;k=len(t.v)
            for a,b in((a0,b0),(a1,b0),(a1,b1),(a0,b1)):t.v.append((2.2*cos(a)*cos(b) if 1 else 0,Y1+2.2*.72*sin(a)*cos(b),Z0+8.+1.5*sin(b)))
            t.f.append((k,k+1,k+2,k+3))
    t.ob('ic',75,False);U=8. if KT==3 else HZ-Z0;t=T().kutu(-2.55,-2.2,Y1-.15,Y1,Z0,Z0+U).kutu(2.2,2.55,Y1-.15,Y1,Z0,Z0+U);n=24 if KT==3 else 0
    for i in range(n):
        a0,a1=pi*i/n,pi*(i+1)/n;k=len(t.v)
        for yy in(Y1-.15,Y1):
            for a,R in((a0,2.2),(a1,2.2),(a1,2.58),(a0,2.58)):t.v.append((R*cos(a),yy,Z0+8+R*sin(a)*.70))
        t.f+=[(k,k+1,k+2,k+3),(k,k+1,k+5,k+4),(k+3,k+2,k+6,k+7)]
    t.ob('mermer',75);T().kutu(-.9,.9,Y1-.2,Y1+1.2,Z0,Z0+1.4).kutu(-1.02,1.02,Y1-.3,Y1+1.2,Z0+1.4,Z0+1.55).ob('mermer',75);figur(0,Y1+.45,Z0+1.55,3.4,'heykel',76,0,True,(.9,0)) if KT==3 else 0
    # galeriler: ince sütun + korkuluk
    for k in((1,2) if KT==3 else ()):
        z=Z0+k*3.75+.3;t=T().kutu(-8.5,-2.7,Y1-1.2,Y1,z,z+.18).kutu(2.7,8.5,Y1-1.2,Y1,z,z+.18).kutu(-8.5,-7.3,y0,Y1,z,z+.18).kutu(7.3,8.5,y0,Y1,z,z+.18)
        for a,b in((-7.3,-2.7),(2.7,7.3)):
            t.kutu(a,b,Y1-1.2,Y1-1.12,z+.95,z+1.03)
            for i in range(int((b-a)/.3)+1):t.kutu(a+i*.3-.025,a+i*.3+.025,Y1-1.185,Y1-1.135,z+.18,z+.95)
        for s2 in(-7.3,7.22):
            t.kutu(s2,s2+.08,y0,Y1-1.2,z+.95,z+1.03)
            for i in range(int((Y1-1.2-y0)/.3)+1):t.kutu(s2+.015,s2+.065,y0+i*.3,y0+i*.3+.05,z+.18,z+.95)
        t.ob('ahsap',73)
    t=T()
    for k in range(KT):
        z=Z0+k*3.75+(.0 if k==0 else .48);h=(3.75 if KT==3 else 3.5)+.3-(0 if k==0 else .48)
        for x,y in[(-7.35,Y1-1.15),(-5.0,Y1-1.15),(-2.75,Y1-1.15),(2.75,Y1-1.15),(5.0,Y1-1.15),(7.35,Y1-1.15)]+[(s2*7.35,q) for s2 in(-1,1) for q in(8.2,5.4,2.6) if q>y0+.2]:
            t.torna([(.17,z),(.17,z+.12),(.12,z+.2),(.105,z+h-.35),(.15,z+h-.2),(.19,z+h-.02)],x,y,14)
    t.ob('bal',73,False)
    # döşeme deseni
    T().kutu(-8.5,8.5,y0,Y1+1.7,Z0-.35,Z0).ob('yer',77);t=T();u=T()
    for i in range(12):
        for j in range(8):
            a,b=-7.2+i*1.2,y0+.4+j*1.2
            if b+1.1<Y1-1.3:(t if (i+j)%2 else u).kutu(a+.04,a+1.16,b+.04,b+1.16,Z0,Z0+.012)
    t.ob('ic',77);u.ob('mermer',77)
def masalar():
    for x,y in((-3.4,6.2),(3.2,7.4)):
        T().kutu(x-1.1,x+1.1,y-.45,y+.45,Z0+.82,Z0+.9).kutu(x-.95,x-.85,y-.35,y+.35,Z0,Z0+.82).kutu(x+.85,x+.95,y-.35,y+.35,Z0,Z0+.82).ob('ahsap',78);r=T()
        for i in range(5):
            m=len(r.v);r.torna([(.05,0),(.05,.4)],0,0,10)
            for e in range(m,len(r.v)):X,Y,Z=r.v[e];r.v[e]=(x-.8+i*.36+X,y-.2+Z,Z0+.95+Y)
        r.ob('rulo',78)
def cati():
    t=T();v=[]
    for s2 in(-1,1):
        n=len(t.v);t.v+=[(s2*11.3,.95,HZ+.3),(s2*11.3,14.6,HZ+.3),(0,14.6,HZ+3.0),(0,.95,HZ+3.0),(s2*11.3,.95,HZ+.1),(s2*11.3,14.6,HZ+.1)];t.f+=[(n,n+1,n+2,n+3),(n,n+4,n+5,n+1)]
        for i in range(34):
            y=1.1+i*.4;k=len(t.v)
            t.v+=[(s2*11.3,y,HZ+.32),(s2*11.3,y+.13,HZ+.42),(s2*11.3,y+.26,HZ+.32),(0,y,HZ+3.02),(0,y+.13,HZ+3.12),(0,y+.26,HZ+3.02)];t.f+=[(k,k+1,k+4,k+3),(k+1,k+2,k+5,k+4)]
    n=len(t.v);t.v+=[(-11.3,.95,HZ+.1),(11.3,.95,HZ+.1),(0,.95,HZ+3.0)];t.f.append((n,n+1,n+2));t.ob('kiremit',71)
def dis_duvar():T().kutu(-10.9,-10.3,.9,14.35,0,HZ+.1).kutu(10.3,10.9,.9,14.35,0,HZ+.1).kutu(-10.9,10.9,13.75,14.35,0,HZ+.1).ob('duvar',74)
def mezar(kes):
    # kes düzleminde toprak kesiti + tonozlu mezar odası (apsisin altı)
    yb=13.9;w=2.3;zt=Z0-.35;z0=-3.6;h=1.9;n=16;pr=[(w*cos(pi*i/n),z0+h+1.35*sin(pi*i/n)) for i in range(n+1)]
    v=[];f=[]
    def q(*p):k=len(v);v.extend(p);f.append(tuple(range(k,k+len(p))))
    X=34.;ZB=-26
    q((-X,kes,ZB),(X,kes,ZB),(X,kes,z0-.4),(-X,kes,z0-.4));q((-X,kes,z0-.4),(-w-.5,kes,z0-.4),(-w-.5,kes,zt),(-X,kes,zt));q((w+.5,kes,z0-.4),(X,kes,z0-.4),(X,kes,zt),(w+.5,kes,zt))
    pr2=[((w+.5)*cos(pi*i/n),z0+h+1.8*sin(pi*i/n)) for i in range(n+1)]
    for i in range(n):q((pr2[i][0],kes,pr2[i][1]),(pr2[i][0],kes,zt),(pr2[i+1][0],kes,zt),(pr2[i+1][0],kes,pr2[i+1][1]))
    ob('kesit',v,f,'toprak',80);v=[];f=[]
    for i in range(n):q((pr[i][0],kes-.02,pr[i][1]),(pr[i+1][0],kes-.02,pr[i+1][1]),(pr2[i+1][0],kes-.02,pr2[i+1][1]),(pr2[i][0],kes-.02,pr2[i][1]));q((pr[i][0],kes,pr[i][1]),(pr[i+1][0],kes,pr[i+1][1]),(pr[i+1][0],yb,pr[i+1][1]),(pr[i][0],yb,pr[i][1]))
    q(*[(x,yb,z) for x,z in pr],(-w,yb,z0),(w,yb,z0));ob('tonoz',v,f,'mermer',81)
    T().kutu(-w-.5,-w,kes-.03,yb,z0,z0+h).kutu(w,w+.5,kes-.03,yb,z0,z0+h).kutu(-w-.5,w+.5,kes-.03,yb,z0-.4,z0).ob('mermer',81)
    r=random.Random(3);t=T()
    for i in range(210):
        x,z=r.uniform(-14,14),r.uniform(-13,1.4)
        if abs(x)<3.3 and z>-4.4:continue
        s2=r.uniform(.1,.34);t.torna([(.01,-s2*.6),(s2*.8,-s2*.3),(s2,0),(s2*.7,s2*.45),(.01,s2*.6)],x,kes+.02,7,lambda a,zz:1+.2*sin(3*a+x));m=len(t.v)-35
        for e in range(m,len(t.v)):t.v[e]=(t.v[e][0],t.v[e][1],t.v[e][2]+z)
    t.ob('zemin',80)
    # lahit
    a,b,y0,y1=-1.35,1.35,kes+1.3,kes+2.6;t=T().kutu(a-.12,b+.12,y0-.12,y1+.12,z0,z0+.2).kutu(a,b,y0,y1,z0+.2,z0+1.25).kutu(a-.08,b+.08,y0-.08,y1+.08,z0+1.15,z0+1.28).kutu(a-.14,b+.14,y0-.14,y1+.14,z0+1.28,z0+1.42);k=len(t.v)
    c=(y0+y1)/2;t.v+=[(a-.14,y0-.14,z0+1.42),(a-.14,y1+.14,z0+1.42),(a-.14,c,z0+1.95),(b+.14,y0-.14,z0+1.42),(b+.14,y1+.14,z0+1.42),(b+.14,c,z0+1.95)];t.f+=[(k,k+3,k+5,k+2),(k+1,k+2,k+5,k+4),(k,k+2,k+1),(k+3,k+4,k+5)]
    for i in range(3):  # çelenk + rozet
        cx=-.86+i*.86
        for j in range(13):
            u=j/12;gx=cx-.38+.76*u;gz=z0+.98-.34*sin(pi*u);t.torna([(.01,gz-.07),(.07,gz),(.01,gz+.07)],gx,y0-.02,8)
        m=len(t.v);t.torna([(.13,0),(.14,.04),(.05,.07)],0,0,12)
        for e in range(m,len(t.v)):XX,Y,Z=t.v[e];t.v[e]=(cx+XX,y0-Z,z0+1.0+Y)
    for sx in(-1,1):
        for sy in(y0-.14,y1+.14):t.torna([(.13,z0+1.42),(.13,z0+1.6),(.02,z0+1.72)],sx*1.42,sy,10)
    t.ob('lahit',82)
    for x in(-1.9,1.9):T().torna([(.12,z0),(.05,z0+.1),(.04,z0+.9),(.14,z0+1.),(.15,z0+1.06)],x,kes+.7,12).ob('koyu',83)
def cevre():
    T().kutu(-60,60,-60,1.2,-.3,0).ob('zemin',1);t=T();r=random.Random(1)
    y=-60
    while y<-6.4:
        g=r.uniform(1.1,1.7);x=-40+r.random()
        while x<40:
            w=r.uniform(1.2,2.6);t.kutu(x+.025,x+w-.025,y+.025,y+g-.025,0,.03+.012*r.random());x+=w
        y+=g
    t.ob('yer',1)
    # sağda Mazeus-Mithridates kapısı (üç kemer, sade)
    t=T();gx=12.6
    for q in(0,2.9,6.6,9.5):t.kutu(gx+q,gx+q+1.1,-5.2,-1.6,0,6.4)
    t.kutu(gx-.2,gx+10.8,-5.4,-1.4,7.7,8.3).kutu(gx-.4,gx+11.,-5.6,-1.2,8.3,8.6).kutu(gx,gx+10.6,-5.2,-1.6,8.6,10.2).kutu(gx-.3,gx+10.9,-5.5,-1.3,10.2,10.6)
    for a,b in((gx+1.1,gx+2.9),(gx+4.,gx+6.6),(gx+7.7,gx+9.5)):
        c=(a+b)/2;R=(b-a)/2;n=12
        for i in range(n):
            u0,u1=pi*i/n,pi*(i+1)/n;k=len(t.v)
            for yy in(-5.2,-1.6):t.v+=[(c+R*cos(u0),yy,6.4+min(1.3,R)*sin(u0)),(c+R*cos(u1),yy,6.4+min(1.3,R)*sin(u1)),(c+R*cos(u1),yy,7.7),(c+R*cos(u0),yy,7.7)]
            t.f+=[(k,k+1,k+2,k+3),(k,k+1,k+5,k+4)]
    t.ob('duvar',3)
    # solda ev kütleleri
    for x,y,w,d,h in((-26,-9,9,10,6.5),(-23,3,11,9,8.5),(-36,2,10,12,7.5),(30,4,12,10,7),(-20,16,12,9,8),(8,20,14,9,8),(26,18,12,10,8.5)):
        T().duvar(x-w/2,x+w/2,0,h,[(x-w/2+1.2+i*2.3,x-w/2+2.0+i*2.3,h-2.6,h-1.3) for i in range(int(w/2.4))],y-d/2,y-d/2+.4).kutu(x-w/2,x+w/2,y-d/2+.5,y+d/2,0,h).ob('duvar',4)
        t=T();k=0;t.v+=[(x-w/2-.5,y-d/2-.5,h),(x+w/2+.5,y-d/2-.5,h),(x+w/2+.5,y+d/2+.5,h),(x-w/2-.5,y+d/2+.5,h),(x-w/2-.5,y,h+2.1),(x+w/2+.5,y,h+2.1)];t.f+=[(0,1,5,4),(3,4,5,2),(0,4,3),(1,2,5)]
        for i in range(int(w/.45)):
            q=x-w/2-.4+i*.45;k=len(t.v);t.v+=[(q,y-d/2-.55,h+.0),(q+.1,y-d/2-.55,h+.12),(q+.2,y-d/2-.55,h),(q,y,h+2.1),(q+.1,y,h+2.22),(q+.2,y,h+2.1)];t.f+=[(k,k+1,k+4,k+3),(k+1,k+2,k+5,k+4)]
        t.ob('kiremit',5)
    # tepeler + selviler
    from mathutils import noise,Vector
    def yuk(x,y):return max(0,(y-24)*.42)*(.75+.7*noise.noise(Vector((x*.03,y*.03,1))))+ (2.2*noise.noise(Vector((x*.11,y*.11,4))) if y>28 else 0)
    v=[];f=[];nx,ny=70,30
    for j in range(ny):
        for i in range(nx):x=-130+i*260/(nx-1);y=14+j*4.2;v.append((x,y,yuk(x,y)-.2))
    for j in range(ny-1):
        for i in range(nx-1):b=j*nx+i;f.append((b,b+1,b+nx+1,b+nx))
    ob('tepe',v,f,'tepe',6,False)
    # yamaçtaki mahalle (genel görünümle aynı doku)
    r2=random.Random(21);EV=[];dv=T();dv2=T();kr=T();ko=T()
    for _ in range(900):
        x,y=r2.uniform(-80,80),r2.uniform(25,84);w,d,h=r2.uniform(7.5,10.5),r2.uniform(6,7.5),r2.uniform(4.5,7)
        if any(abs(x-p)<11 and abs(y-q)<9.5 for p,q in EV):continue
        EV.append((x,y));z=min(yuk(x-w/2,y-d/2),yuk(x+w/2,y-d/2))-.2;H=z+h+max(0,yuk(x,y)-z)*.4;(dv if len(EV)%2 else dv2).kutu(x-w/2,x+w/2,y-d/2,y+d/2,z-4,H)
        for q in range(int((w-1)/2.1)):ko.kutu(x-w/2+1+q*2.1,x-w/2+1.75+q*2.1,y-d/2-.04,y-d/2,H-2.1,H-.95)
        k=len(kr.v);kr.v+=[(x-w/2-.45,y-d/2-.45,H),(x+w/2+.45,y-d/2-.45,H),(x+w/2+.45,y+d/2+.45,H),(x-w/2-.45,y+d/2+.45,H),(x-w/2-.45,y,H+1.7),(x+w/2+.45,y,H+1.7)];kr.f+=[(k,k+1,k+5,k+4),(k+3,k+4,k+5,k+2),(k,k+4,k+3),(k+1,k+2,k+5)]
        n=int((w+.9)/.7)
        for i in range(n+1):
            q=x-w/2-.45+i*(w+.9)/n;k=len(kr.v);kr.v+=[(q-.1,y-d/2-.47,H+.02),(q,y-d/2-.47,H+.15),(q+.1,y-d/2-.47,H+.02),(q-.1,y,H+1.72),(q,y,H+1.85),(q+.1,y,H+1.72)];kr.f+=[(k,k+1,k+4,k+3),(k+1,k+2,k+5,k+4)]
    M.setdefault('siva',mat('siva',(.86,.74,.56),o=.3));dv.ob('siva',4);dv2.ob('duvar',4);kr.ob('kiremit',5);ko.ob('koyu',4);t=T()
    for i in range(150):
        x,y=r.uniform(-75,75),r.uniform(27,95)
        if any(abs(x-p)<6.3 and abs(y-q)<5.3 for p,q in EV):[r.random() for _ in range(1)];continue
        z=yuk(x,y)-.3;h=r.uniform(3.5,8.5)
        if i%3:t.torna([(.12,z),(.55,z+h*.12),(.8,z+h*.3),(.62,z+h*.6),(.3,z+h*.85),(.02,z+h)],x,y,9,lambda a,zz:1+.14*sin(5*a+zz*2))
        else:t.torna([(.15,z),(.15,z+h*.25),(1.5,z+h*.3),(2.0,z+h*.45),(1.5,z+h*.62),(.2,z+h*.72)],x,y,10,lambda a,zz:1+.13*sin(4*a+zz*3))
    for x,y,h in((-13.6,1.5,11),(-15.2,3.4,9.5),(13.6,9,12),(15.4,12,10)):t.torna([(.15,0),(.7,h*.08),(1.05,h*.3),(.8,h*.6),(.38,h*.86),(.02,h)],x,y,14,lambda a,zz:1+.13*sin(6*a+zz*2.2))
    t.ob('selvi',7,False)
def halk(L):
    for a in L:
        x,y,z,m=a[:4];figur(x,y,z,a[5] if len(a)>5 else 1.72,m,90,a[4],False,a[6] if len(a)>6 else (.4,0),a[7] if len(a)>7 else False)

def telefon(x,y,z,g,rot):
    H=g*2.05;t=T();n=[]
    def yuv(w,h,R,y0,y1,t):
        k=len(t.v);p=[]
        for cx,cz,a0 in((w/2-R,h-R,0),(-w/2+R,h-R,pi/2),(-w/2+R,R,pi),(w/2-R,R,3*pi/2)):
            for i in range(7):a=a0+i*pi/12;p.append((cx+R*cos(a),cz+R*sin(a)))
        m=len(p);t.v+=[(a,y0,b) for a,b in p]+[(a,y1,b) for a,b in p];t.f+=[tuple(k+i for i in reversed(range(m))),tuple(k+m+i for i in range(m))]+[(k+i,k+(i+1)%m,k+m+(i+1)%m,k+m+i) for i in range(m)];return t
    P=[yuv(g,H,g*.13,0,g*.09,T()).ob('cam',95,True,(x,y,z),rot)]
    e=yuv(g*.92,H*.955,g*.10,-.006*g,0,T());e.v=[(a,b,c+H*.0225) for a,b,c in e.v];P.append(e.ob('ekran',96,True,(x,y,z),rot))
    raf=T();ru=T()
    for j in range(7):
        zz=H*.075+j*H*.118;raf.kutu(-g*.40,g*.40,-.03*g,0,zz,zz+g*.014)
        for q in range(2):
            for i in range(7-q):
                R=g*.052;m=len(ru.v);ru.torna([(R,0),(R,.05*g),(R*.32,.05*g),(R*.32,.062*g)],0,0,14);cx=-g*.335+(i+.5*q)*g*.112
                for u in range(m,len(ru.v)):X,Y,Z=ru.v[u];ru.v[u]=(cx+X,-Z*.9,zz+g*.014+R+q*g*.092+Y)
    P.append(raf.ob('ahsap',97,True,(x,y,z),rot));P.append(ru.ob('rulo',98,True,(x,y,z),rot))
    for o in P:o.rotation_euler[0]=-.10
