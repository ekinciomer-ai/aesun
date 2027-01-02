import os;_k=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'kit.py');__file__=_k;exec(open(_k).read())
exec(open(os.path.join(_d,'govde.py')).read());exec(open(os.path.join(_d,'ortak.py')).read())
class Kapi:
    """zara gömülü TRPV1: dört alt birim, ortası açılır. kare(t,ac,yer,isil)"""
    def __init__(o,renk='#7f8cff',r=1.45):
        o.r=r;o.O=[];o.m=mat('trp',renk,'#ffffff',.9,.22,ic=.16,tane=.2,tolc=2.)
        for i in range(4):
            P=[_yolk([(a,b,-3.3),(a*1.1+.1,b,-1),(a*.95,b+.1,1.2),(a*1.15,b,2.8)],26) for a,b in((-.55,-.35),(.55,-.35),(-.5,.45),(.5,.45),(0,.05))]+[_yolk([(-.6,.1,-3.4),(-.9,.3,-4.6),(.3,.5,-5.2),(.9,.2,-4.2)],26)];v,f=boru(np.array(P),np.full(6,.50),12);v=v+np.c_[gur(v,1.2,.08),gur(v+5,1.2,.08),0*v[:,0]];o.O.append(ob(mesh('alt',v,f,o.m)))
    def kare(o,t,ac,yer=(0,0,0),isil=0.):
        for i,x in enumerate(o.O):a=i*math.pi/2+math.pi/4;R=o.r*(.92+.62*ac);x.location=(yer[0]+R*math.sin(a),yer[1]-R*math.cos(a),yer[2]);x.rotation_euler=(.10*ac*math.cos(a),.10*ac*math.sin(a),a+.35*ac)
        o.m.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.16+.5*isil
GR,MY=6.,-9.2   # göz küresi yarıçapı; ayna ekseni x (burun sırtı)
def gor(x,z):
    """göz yüzeyinin y'si: kornea kubbesi + sklera"""
    q=x*x+z*z;return np.where(q<3.05**2,-3.51-np.sqrt(np.maximum(3.44**2-q,0)),-np.sqrt(np.maximum(GR**2-q,0)))
def yuzy(x,z):
    """kapalı yüz derisinin y'si (burun, kaş, yanak)"""
    q=x*x+z*z;s=np.sqrt(np.maximum((GR+.55)**2-q,0))+.55*np.exp(-q/7);d=x-MY;bz=np.interp(z,[-17.5,-15.5,-14,-11,-4,2,5,9,14],[0,3.2,7.2,7.8,5.,2.5,1.9,1.5,.6]);bw=np.interp(z,[-17,-13,-9,0,6,14],[3.4,3.3,2.5,1.9,2.4,4.])
    p=3.2+bz*np.exp(-(d/bw)**2)+1.25*np.exp(-((z-7.9+.05*(x-1)**2*.5)/2.1)**2)-.012*np.maximum(x-3,0)**2*2+1.2*np.exp(-((z+9.5)/5)**2-((x-3)/7)**2)
    k=1.5;h=np.clip(.5+.5*(s-p)/k,0,1);return -(p*(1-h)+s*h+k*h*(1-h))
def orta(x):return -.45+.10*x*.6
def aralik(x,ac):
    """üst ve alt kapak kenarının z'si"""
    q=np.clip(1-np.abs((x+.1)/5.6)**2.1,0,1)**.72;return orta(x)-.55*q*(1-ac)+3.25*ac*q,orta(x)-.55*q*(1-ac)-1.75*ac*q-.03
TC=dict(a='#e2a284',b='#b9694e',k='#3a0c16')
class Goz:
    """kapaklı göz + yüz derisi, x=MY'de aynalı. kare(ac, kiz, ac2): kapak açıklığı 0..1, kızarıklık 0..1; ac2 aynadaki göz"""
    def __init__(o,deri=True,ayna=True,sinir=False,bez=False,kanal=False):
        o.E=bos('goz');o.A=bos('ayna') if ayna else None
        if ayna:o.A.location=(2*MY,0,0);o.A.scale=(-1,1,1)
        g=np.random.default_rng(3);v,f=kure(1,6);v=v*GR;k=(v[f].mean(1)[:,1]<-5.05)&(np.hypot(v[f].mean(1)[:,0],v[f].mean(1)[:,2])<3.0);o.sb=v;q=np.hypot(v[:,0],v[:,2]);o.sk=(ss_(q,3.,5.8)*(v[:,1]<1))[:,None];o.sm=vet('#ffffff',.25,.16,.10,.04,1.2,1.);o.sc=ob(mesh('skl',v,f[~k],o.sm,col=np.tile(C('#f6efe6'),(len(v),1))));o._ek(o.sc)
        a=np.linspace(0,2*math.pi,100);o._ek(tek(np.c_[3.06*np.cos(a),0*a-5.12,3.06*np.sin(a)],.13,'lim',mat('lim','#5d7280','#a8c4d0',.3,.3,ic=.03),8))
        # iris
        nr,na=40,240;r=np.linspace(0,1,nr);a=np.linspace(0,2*math.pi,na,endpoint=False);o.ir,o.ia=np.repeat(r,na),np.tile(a,nr);n1=np.sin(a*37+2*np.sin(a*5))*.5+np.sin(a*61+1)*.3+np.sin(a*23+3)*.3;n1=np.tile(n1,nr)
        c=C('#1d6f8e')*(1-o.ir[:,None])+C('#0c3350')*o.ir[:,None];i_=np.exp(-((o.ir-.18)/.17)**2)[:,None];c=c*(1-i_)+C('#d8a24a')*i_;c=np.clip(c*(1+.55*n1[:,None]),0,1);c=c*(1-.85*ss_(o.ir,.90,1.))[:,None];m=vet('#9fe8ff',.15,.3,.22,.2,3.,.6);o.iri=ob(mesh('iris',np.zeros((nr*na,3)),izgara(nr,na,True),m,col=c));o._ek(o.iri)
        v_,f_=kure(1,4);o.pup=ob(mesh('pup',v_*[1,.05,1],f_,mat('pup','#020206','#10182a',.1,.5,spec=.1)));o._ek(o.pup)
        r=np.linspace(0,3.08,26);P=np.array([(x*math.cos(b),0,x*math.sin(b)) for x in r for b in np.linspace(0,2*math.pi,72,endpoint=False)]);P[:,1]=gor(P[:,0],P[:,2]);o.km=mat('kor','#dff4ff','#eafaff',.9,.03,ic=.02,camsi=True,alfa=.03);o.km.node_tree.nodes['CAM'].inputs[4].default_value=.55;o.km.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;o.kor=ob(mesh('kor',P,izgara(26,72,True),o.km));o.kor.visible_shadow=False;o._ek(o.kor)
        # sklera damarları
        Y=[];R=[]
        for i in range(120):
            b=i*2*math.pi/120+g.normal(0,.04);t=np.linspace(g.uniform(1.15,1.5),g.uniform(.57,.75),36);b=b+np.convolve(np.pad(np.cumsum(g.normal(0,.030,36)),4,'edge'),np.ones(9)/9,'valid')+.035*np.sin(t*14+i);p=np.c_[np.sin(t)*np.cos(b),-np.cos(t),np.sin(t)*np.sin(b)]*(GR+.02);Y.append(p);R.append(g.uniform(.5,1.)*np.linspace(1,.35,36))
        o.vy,o.vr=np.array(Y),np.array(R);o.vm=mat('dmr','#d8202a','#ff9a90',.4,.2,ic=.16);o.ven=ob(mesh('ven',*boru(o.vy,o.vr*.03,6),o.vm));o.ven.visible_shadow=False;o._ek(o.ven)
        if deri:
            x=np.r_[np.linspace(MY,-6.2,30,endpoint=False),np.linspace(-6.2,6.2,120,endpoint=False),np.linspace(6.2,15,40)];o.x=x;K=70;w=np.linspace(0,1,K)**1.5;o.w=w;o.rim=4;n=len(x);V=np.zeros((2*n*(K+4),3));F=izgara(n,K+4);F=np.r_[F[:,::-1],F+n*(K+4)];o.dm=mat('dri','#ffffff','#ffcdb0',.30,.42,ic=.05,attr=True,tane=.18,tolc=3.2,camsi=True,alfa=1.);o.dm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=.25;o.dr=ob(mesh('dri',V,F,o.dm,col=np.ones((len(V),3))));o.dr.visible_shadow=True;n_=o.dm.node_tree.nodes;L_=o.dm.node_tree.links;at=n_.new('ShaderNodeAttribute');at.attribute_name='Op';mu=n_.new('ShaderNodeMath');mu.operation='MULTIPLY';L_.new(n_['GEN'].outputs[0],mu.inputs[0]);L_.new(at.outputs['Fac'],mu.inputs[1]);L_.new(mu.outputs[0],n_['ALFA'].inputs[0]);o.dr.data.attributes.new('Op','FLOAT','POINT');o._ek(o.dr);o.kir=[]
            # kirpikler
            km=mat('krp','#1a0c0a','#8a5a48',.3,.4);o.kn=(74,46);o.kx=[np.linspace(-4.7,5.2,o.kn[0])+g.normal(0,.05,o.kn[0]),np.linspace(-4.0,5.0,o.kn[1])+g.normal(0,.05,o.kn[1])];o.kj=[g.uniform(.8,1.15,n_) for n_ in o.kn];o.kr=ob(mesh('krp',*boru(np.zeros((sum(o.kn),9,3))+np.linspace(0,1,9)[None,:,None],.05,5),km));o._ek(o.kr)
            # kaş
            P=[]
            for i in range(300):X=g.uniform(-5.2,7.2);zc=7.2+1.1*math.sin((X+5)/12*2.6)-.02*max(0,X-3)**2*2;Z=zc+g.normal(0,.5)*np.interp(X,[-5.2,-3,7.2],[1,1,.35]);d=np.array([1.,.55-.13*(X+5)])*g.uniform(.9,1.4);q=np.linspace(0,1,7);xx=X+d[0]*q;zz=Z+d[1]*q*.8;P.append(np.c_[xx,yuzy(xx,zz)-.10-.16*np.sin(q*2.6),zz])
            v,f=boru(np.array(P),np.linspace(.06,.012,7)[None].repeat(len(P),0),5);o._ek(ob(mesh('kas',v,f,km)))
        else:o.dr=None
        o.sn=None
        if sinir:
            Y=[]
            for i in range(30):
                b=i*2*math.pi/30+g.normal(0,.05);q=np.linspace(3.9,g.uniform(.25,1.1),5);bb=b+np.cumsum(np.r_[0,g.normal(0,.16,4)]);Y.append([(a*math.cos(c),float(gor(a*math.cos(c),a*math.sin(c)))-.02,a*math.sin(c)) for a,c in zip(q,bb)])
                for j in(1,2,3):
                    c=bb[j]+np.array([0,.13,.30])*(1 if (i+j)%2 else -1);a=q[j]-np.array([0,.35,.75]);a=np.maximum(a,.15);Y.append([(u_*math.cos(w_),float(gor(u_*math.cos(w_),u_*math.sin(w_)))-.02,u_*math.sin(w_)) for u_,w_ in zip(a,c)])
            o.sn=Tel(Y,np.array([.030 if i%4==0 else .018 for i in range(len(Y))]),30,6);o._ek(o.sn.o);o.syl=Y
        if bez:
            c=sec(85,((-2.6,2.6),(-1.0,1.0),(-1.5,1.5)),.50,kabul=lambda p:(p[0]/2.5)**2+(p[1]/1.)**2+(p[2]/1.35)**2<1);v,f=toplar(c,g.uniform(.34,.5,len(c)),3,.06);o.bzm=et('bez','#f2907c','#c84a50','#ffe0d0',.55,.24,ic=.14,lek=.8,tb=.15);o.bz=ob(mesh('bez',v,f,o.bzm),(4.4,-2.7,5.5),(0,.42,0));o.BZ=np.array([4.4,-3.6,5.4]);o._ek(o.bz)
            o.kny=np.array([_yolk([(3.2+.8*i,-2.9,4.9-.3*i),(2.6+.8*i,-4.0,4.3-.42*i),(2.2+.75*i,-4.9+.25*i,3.5-.4*i)],20) for i in range(4)]);o._ek(ob(mesh('kny',*boru(o.kny,.11,8),mat('kny','#ffd8c8','#ffffff',.6,.25,ic=.12))))
        if kanal:
            m=mat('knl','#ff9a8c','#ffe8e0',.9,.2,ic=.10,camsi=True,alfa=.30);o.ky=[_yolk([(-5.15,-3.9,s*.75-.9),(-5.8,-4.1,s*1.25-.6),(-7.0,-4.0,s*.45-.1),(-7.5,-4.0,-.2)],40) for s in(1,-1)];[o._ek(ob(mesh('kn',*boru([p],.20,12),m))) for p in o.ky];v,f=kure(1,4);o._ek(ob(mesh('kes',v*[.62,.55,1.5],f,m),(-7.5,-4.0,-.9)));o.kd=_yolk([(-7.5,-4.0,-1.2),(-7.7,-4.1,-5.),(-7.9,-4.6,-8.5),(-8.1,-6.,-12.),(-8.0,-8.2,-14.6)],80);o._ek(ob(mesh('kd',*boru([o.kd],np.interp(np.linspace(0,1,80),[0,.6,1],[.36,.42,1.0])[None],14),m)))
        o.kare(1.)
    def _ek(o,x):
        x.parent=o.E
        if o.A:y=ob(x.data);y.parent=o.A;y.location=x.location;y.rotation_euler=x.rotation_euler;y.scale=x.scale;y.visible_shadow=x.visible_shadow;x['es']=y.name
    def saydam(o,k):
        """k 1 dolu deri, 0 saydam"""
        n=o.dm.node_tree.nodes['CAM'];n.inputs[3].default_value=lerp(.10,1.,k);n.inputs[4].default_value=lerp(.45,1.,k);o.dr.visible_shadow=bool(k>.5)
    def kare(o,ac,kiz=0.,pup=.36,sis=0.):
        r=pup+(1-pup)*o.ir;X,Z=2.95*r*np.cos(o.ia),2.95*r*np.sin(o.ia);upd(o.iri,np.c_[X,-5.02+.30*np.exp(-((r-pup)/.2)**2)*0-.14*np.sin(np.clip((r-pup)/(1-pup),0,1)*math.pi)+.0*X,Z]);koy(o.pup,(0,-4.95,0),2.95*pup+.1)
        if o.A:
            for nm in(o.pup,):y=bpy.data.objects[nm['es']];y.location=nm.location;y.scale=nm.scale
        upd(o.ven,boru(o.vy,o.vr*(.022+.055*kiz),6)[0]);c=C('#f6efe6')*(1-min(.62,.5*kiz)*o.sk)+C('#ff5a50')*min(.62,.5*kiz)*o.sk-C('#0a1a1a')*.25*o.sk;renk_yaz(o.sc,np.clip(c,0,1))
        if o.dr is None:return
        x=o.x;zu,zl=aralik(x,ac);V=[];c=[];op=[]
        ac_=np.clip(1-np.abs((x+.1)/5.6)**2.1,0,1)**.5
        for s,ze,zs in((1,zu,np.full(len(x),24.)),(-1,zl,np.full(len(x),-26.))):
            zz=ze[:,None]*(1-o.w)+zs[:,None]*o.w;xx=np.repeat(x[:,None],len(o.w),1);y=yuzy(xx,zz);d=s*(zz-ze[:,None])
            if s>0:y=y+(.30+.15*ac)*np.exp(-((d-lerp(2.6,1.15,ac))/.24)**2)*ac_[:,None]
            else:y=y+.14*np.exp(-((d-1.9)/.35)**2)*ac_[:,None]
            q=np.linspace(0,1,4)[None];rz=ze[:,None]-s*.02*(1-q);ry=y[:,:1]+.62*(1-q)*ac_[:,None];ry=np.minimum(ry,np.where(np.hypot(x[:,None],rz)<GR,gor(xx[:,:1],rz)-.02,9));V.append(np.stack([np.concatenate([np.repeat(x[:,None],4,1),xx],1),np.concatenate([ry,y],1),np.concatenate([rz+s*.10*(1-q)*0,zz],1)],-1).reshape(-1,3))
            k=np.clip(.5+.35*np.sin(xx*.9+zz*.6)*np.sin(zz*.7-xx*.3),0,1)[...,None];cc=C(TC['a'])*k+C('#d28a6c')*(1-k);e=np.exp(-(d/.45)**2)[...,None]*ac_[:,None,None];cc=cc*(1-.55*e)+C('#d8605a')*.55*e;e=(np.exp(-((d-(lerp(2.6,1.15,ac) if s>0 else 1.9))/.3)**2)*ac_[:,None])[...,None];cc=cc*(1-.45*e)
            fd=ss_(np.abs(zz+2.),18.,10.)*ss_(xx,14.5,8.);op.append(np.concatenate([np.ones((len(x),4)),fd],1).ravel());rm=np.repeat(C('#e88a80')[None,None],len(x),0).repeat(4,1);c.append(np.concatenate([rm,cc],1).reshape(-1,3))
        V=np.concatenate(V);upd(o.dr,V);renk_yaz(o.dr,np.concatenate(c));o.dr.data.attributes['Op'].data.foreach_set('value',np.concatenate(op).astype(np.float32));L=[]
        for h,(kx,kj,z_) in enumerate(zip(o.kx,o.kj,aralik(np.concatenate(o.kx),ac))):
            z_=z_[:o.kn[0]] if h==0 else z_[o.kn[0]:];s=1 if h==0 else -1;q=np.linspace(0,1,9)[None];y0=yuzy(kx,z_)+.05;b=(1.55 if h==0 else .95)*kj*(1-.25*np.abs(kx/5)**2);eg=lerp(-.55,1.,ac) if h==0 else lerp(.5,1.,ac);L.append(np.stack([kx[:,None]+(.13*kx*b)[:,None]*q**1.3,y0[:,None]-b[:,None]*(1.15*q-.35*q*q),z_[:,None]+s*b[:,None]*eg*(.15*q+.85*q**2.2)],-1))
        upd(o.kr,boru(np.concatenate(L),np.linspace(.055,.010,9)[None].repeat(sum(o.kn),0),5)[0])
def toz_(r=.34,tohum=2):
    v,f=kure(1,4);g=np.random.default_rng(tohum);d=g.normal(size=(12,3));d/=np.linalg.norm(d,axis=1)[:,None];h=np.max(np.exp(((v@d.T)-1)*14),1);w=v*(1+.55*h+gur(v,1.6,.35)+gur(v,4.,.12))[:,None]*[1.15,.9,.85];return ob(mesh('toz',w*r,f,et('toz','#8a6a48','#4a3420','#ffe0b0',.45,.6,ic=.08,lek=1.4,tb=.5,to=3.)))
def su_mat(ic=.12,alfa=.30,renk='#a8e4ff'):m=mat('su',renk,'#ffffff',1.1,.03,ic=ic,camsi=True,alfa=alfa);m.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;return m
class Yas:
    """alt kapakta biriken gözyaşı şeridi + yanaktan süzülen damlalar. kare(t,dol,ac,ak): dol 0..1 birikme, ak 0..1 akış"""
    def __init__(o,nd=3,ayna=None):
        o.m=su_mat(.16,.34);o.q=np.linspace(-4.9,4.9,70);o.s=ob(mesh('mns',*boru([np.c_[o.q,0*o.q,0*o.q]],.1,12),o.m));o.s.visible_shadow=False;v,f=kure(1,4);o.me=mesh('dml',v*[.8,.55,1.]*(1-.28*np.clip(v[:,2:],0,1)),f,o.m);o.d=[(ob(o.me),x,k) for x,k in((1.6,0.),(-1.7,.36),(3.2,.68))[:nd]];o.iz=[ob(mesh('iz',*boru([np.c_[o.q*0,o.q*0,o.q]],.1,8),o.m)) for _ in o.d]
        for x in o.iz+[a for a,_,_ in o.d]:x.visible_shadow=False
        if ayna:
            o.es=[(x,ob(x.data)) for x in [o.s]+o.iz+[a for a,_,_ in o.d]]
            for _,y in o.es:y.parent=ayna;y.visible_shadow=False
        else:o.es=[]
    def kare(o,t,dol,ac,ak,hiz=.35):
        zl=aralik(o.q,ac)[1]+.10;r=(.04+.30*dol)*np.clip(1-np.abs(o.q/4.95)**4,0.02,1);y=np.minimum(gor(o.q,zl),yuzy(o.q,zl)+.45)-.10*dol-.05;upd(o.s,boru([np.c_[o.q,y,zl+.10*dol]],r[None],12)[0])
        for (d,x0,k),iz in zip(o.d,o.iz):
            w=(t*hiz+k)%1;z0=float(aralik(np.array([x0]),ac)[1][0]);z=z0-.1-15*w**1.5;X=x0+.5*math.sin(z*.35+k*9);s=ak*.62*min(1,w*6)*(1 if w<.95 else (1-w)*20);koy(d,(X,float(yuzy(np.array([X]),np.array([z]))[0])-.16*s,z),max(s,1e-3));zz=np.linspace(z+.2,max(z+.3,min(z0,z+5.5)),70);xx=x0+.5*np.sin(zz*.35+k*9);upd(iz,boru([np.c_[xx,yuzy(xx,zz)+.02,zz]],(s*.42*np.linspace(1,.3,70))[None]+1e-4,8)[0])
        for a,b in o.es:b.location=a.location;b.scale=a.scale
def ondan(f0,f1,t):return f0+(f1-f0)*t
def kirp_(u,L,g=.022):
    """kırpma: L'deki u anlarında kapak kapanır; 1 açık 0 kapalı"""
    return 1-max([math.exp(-((u-x)/g)**4) for x in L]+[0])
TZ=np.array([.95,0,.75]);TZ[1]=float(gor(TZ[0],TZ[2]))-.22
def v1():
    """toz uçar, korneaya konar; korneanın sinir ağı alarm gibi yanar"""
    lens(34);fon(renk='#16324a',g=.9);isik(1.9,1.05);G=Goz(sinir=True);D=toz_(.30);hl=isikli(1.,'#ff7a30',1.6);ha=Halka(4,'#ffb060',.02,1.6);g=np.random.default_rng(2);n=60;T=Toplu(n,mat('tz','#c8a880','#fff0d0',.6,.5,ic=.25),1);tp=g.uniform([-8,-14,-9],[8,-8,10],(n,3));G.sn.o.visible_shadow=False
    def kare(u,t):
        q=ss(.02,.20,u);p=np.array([-5.5,-17,8.])*(1-q)+TZ*q+np.array([1.2*math.sin(q*6),0,1.5*math.sin(q*3.1)])*(1-q);koy(D,p,1.,(t*3*(1-q)+.4,t*2*(1-q),.3));T.kare(tp+np.c_[.8*np.sin(t*.6+tp[:,2]),.3*np.sin(t+tp[:,1]),.6*np.cos(t*.5+tp[:,0])],.05)
        ac=(1.06-.10*ss(.20,.30,u))*(1-.55*max(0,math.sin((u-.24)*40))*ss(.22,.25,u)*(1-ss(.34,.40,u)));G.kare(ac,.45*ss(.3,.8,u),lerp(.42,.30,ss(.2,.4,u)));a=ss(.20,.30,u);dd=np.array([math.hypot(y[-1][0]-TZ[0],y[-1][2]-TZ[2]) for y in G.syl]);b=ss(.44,.66,u)
        G.sn.kare(lambda w,i:np.clip(a*np.exp(-(dd[i]/1.1)**2)*(.7+.3*np.sin(t*14))+b*(.62+.38*np.sin(w*12+t*9+i)),0,1)+.10);koy(hl,TZ+[0,.5,0],(.85*a+.0)*(1+.2*math.sin(t*12))*(1-.5*b)+1e-3);ha.kare(tuple(TZ+[0,-.2,0]),(u-.21)*4.,4.)
        z=ss(.38,.66,u);kamera(lerp(lerp(40,34,ss(0,.3,u)),17,z),lerp(-.30,.24,u),lerp(.06,.14,u),(lerp(-.4,0,z),-4,lerp(-.4,0,z)));anc('toz',TZ+[0,-.3,0]);anc('sin',(-1.5,float(gor(-1.5,1.4)),1.4))
    return kare
def v2():
    """yandan kornea; sonra 1 mm karede yedi bin uç"""
    lens(34);fon(renk='#102a48',g=.9);isik(1.9,1.05);G=Goz(deri=False,ayna=False,sinir=True);G.sn.o.visible_shadow=False;hm=mat('hk','#9ff0ff','#ffffff',.8,.2,ic=1.1);a=np.linspace(0,2*math.pi,90);hk=tek(np.c_[3.1*np.cos(a),0*a-5.12,3.1*np.sin(a)],.045,'hk',hm,8);n=1500;g=np.random.default_rng(4);s=.62;xz=g.uniform(-s,s,(n,2));P=np.c_[xz[:,0],gor(xz[:,0],xz[:,1])-.03,xz[:,1]];T=Toplu(n,mat('uc','#ffb040','#fff0c0',.9,.25,ic=.9),1);f=g.random(n);q=np.linspace(-1,1,20);kn=np.concatenate([np.c_[q*s,0*q+s],np.c_[0*q+s,-q*s],np.c_[-q*s,0*q-s],np.c_[0*q-s,q*s]]);kr=tek(np.c_[kn[:,0],gor(kn[:,0],kn[:,1])-.05,kn[:,1]],.022,'kr',mat('kr','#ffffff','#ffffff',.5,.2,ic=1.3),8)
    G.km.node_tree.nodes['CAM'].inputs[3].default_value=.10
    def kare(u,t):
        k=ss(.02,.16,u)*(1-ss(.40,.5,u));G.kare(1.,.12,.34);G.km.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.02+.55*k;hm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=1.4*k+.02;hk.scale=(1,1,1) if k>.02 else (1e-3,)*3;z=ss(.40,.66,u);G.sn.kare(lambda w,i:.10+.55*z*(.6+.4*np.sin(w*12+t*8+i)));b=ss(.58,.92,u)*1.15;T.kare(P,.0125*np.clip((b-f)*8,0,1)*(1+.35*np.sin(t*9+f*40))+1e-5);kr.scale=(1,1,1) if z>.5 else (1e-3,)*3
        kamera(math.exp(lerp(math.log(30),math.log(4.6),z)),lerp(-1.02,-.18,ss(.28,.66,u))+.12*u,lerp(.10,.14,u),(0,lerp(-4.2,-6.9,z),0));anc('kor',(0,-6.95,lerp(.0,0,u)));anc('uc',(.25,-7.,.2))
    return kare
def v8():
    """toz sürter, sinir ucundaki kapılar açılır, iyonlar girer"""
    lens(34);fon(renk='#3a1444');isik(1.9,1.05);dip(140,11.,('#8a4a7a','#5a2a5a'),'#2c1030');Z=LZar();K=[Kapi(),Kapi('#58c8b8')];KX=(-3.6,4.4);D=toz_(5.,3);g=np.random.default_rng(5);n=170;NA=Toplu(n//2,mat('na','#ffd84a','#ffffff',.8,.2,ic=.5),2);CA=Toplu(n-n//2,mat('ca','#5ad8ff','#ffffff',.8,.2,ic=.5),2);c0=np.c_[g.uniform(-10,10,n),g.uniform(-4,1,n),g.uniform(3.6,10,n)];cf=g.random(n);ck=g.integers(0,2,n);PF=isikli(1.,'#ffb040',.6);SI=Simsek([(-16,-3,-11),(0,-3,-10),(16,-3,-11)],4,1.,.16,'#ffe08a',3.4,70,9)
    def kare(u,t):
        q=ss(-.05,.14,u);x=-8+15*(.5-.5*math.cos(min(1,max(0,(u-.05)/.55))*2*math.pi*1.25));koy(D,(x,-1.,8.9+9*(1-q)+.25*math.sin(t*20)*(u<.6)),1.,(.2,.05*x+.3,.3));ac=ss(.28,.42,u);Z.kare(t,.5*ac+.1*math.sin(t*8)*(u<.5),[(k_,3.0+.6*ac) for k_ in KX])
        for k,k_ in zip(K,KX):k.kare(t,ac*(1+.05*math.sin(t*6)),(k_,-.4,0),.6*ac*(1+.2*math.sin(t*8)))
        q=np.clip((u-.40-.42*cf)/.17,0,1);a=np.clip(q/.45,0,1)[:,None];kx=np.array(KX)[ck];kp=np.c_[kx+.25*np.sin(cf*50),-.5+.25*np.cos(cf*31),3.2+0*cf];ic=kp*[1,1,-1.6];sn=np.c_[kx+(cf*7919%1-.5)*9,-3+4*(cf*331%1),-7-8*(cf*127%1)];m=np.clip((q-.45)/.2,0,1)[:,None];b=np.clip((q-.62)/.38,0,1)[:,None];P=c0*(1-a)+kp*a;P=P*(1-m)+ic*m;P=P*(1-b)+sn*b+.15*np.sin(t*2+c0*3);NA.kare(P[:n//2],.34);CA.kare(P[n//2:],.34);SI.kare(t,ss(.66,.78,u),ss(.66,.92,u));koy(PF,(0,2.,-9),6.5*ss(.66,.84,u)+1e-3)
        kamera(lerp(34,38,ss(.3,.8,u)),lerp(-.30,.20,u),lerp(.16,.06,u),(0,0,lerp(2.4,-2.6,ss(.35,.85,u))));anc('kap',(KX[0],-1.8,1.5));anc('na',(KX[0]+.4,-2.,-4.6));anc('ca',(KX[1],-2.,-5.4))
    return kare
def v3():
    """iki göz birden kırpılır; kapak sıvıyı siler"""
    lens(34);fon(renk='#4a1c14',g=.8);isik(2.3,1.05);G=Goz();D=toz_(.34);Y=Yas(2,G.A);FI=su_mat(.10,.10,'#c8f0ff');nx=60;q=np.linspace(0,1,nx);x=np.linspace(-4.6,4.6,nx);fo_=ob(mesh('flm',np.zeros((nx*30,3)),izgara(nx,30),FI));fo_.visible_shadow=False
    def kare(u,t):
        ac=kirp_(u,(.16,.32,.68,.90),.045 if u>.5 else .026);ac=min(1.,max(.0,ac));G.kare(ac,.45);koy(D,TZ+np.array([.25*math.sin(t*3),0,-.9*ss(.68,.80,u)]),1. if ac>.35 or u<0 else 1e-3);Y.kare(t,.45+.35*ss(.5,1,u),ac,0.)
        zu,zl=aralik(x,ac);w=np.linspace(0,1,30)[None];zz=zl[:,None]*(1-w)+zu[:,None]*w;upd(fo_,np.stack([np.repeat(x[:,None],30,1),gor(x[:,None],zz)-.05-.05*np.sin(zz*5-t*6)*ss(.5,.6,u)*.5,zz],-1).reshape(-1,3))
        z=ss(.42,.60,u);kamera(lerp(92,26,z),lerp(.0,.22,z)+lerp(-.16,.10,u),lerp(.03,.02,u),(lerp(MY,.0,z),-3,lerp(-2.4,-.6,z)));anc('g1',(0,-7,0));anc('g2',(2*MY,-7,0));anc('kap',(.6,-6.9,float(aralik(np.array([.6]),ac)[0][0])+.5))
    return kare
def v4():
    """deri saydamlaşır, gözyaşı bezi görünür; asetilkolin gelir, sıvı boşalır"""
    lens(34);fon(renk='#2c1030',g=.9);isik(1.9,1.1);G=Goz(bez=True);D=toz_(.30);Y=Yas(3);koy(D,TZ);yol=[(10.,-1.,13.),(8.2,-2.6,9.6),(6.4,-3.2,7.2)];TL=Tel([yol]+[[yol[-1],(4.4+a,-3.9,5.6+b)] for a,b in((-2.,.6),(-1.,-.8),(.2,.7),(1.2,-.6),(1.7,.2))],[.17]+[.07]*5,40,8);g=np.random.default_rng(3);n=90;AC=Toplu(n,mat('ach','#8cff9a','#ffffff',.9,.2,ic=.8),2);af=g.random(n);a0=np.array([(4.4+a,-4.3,5.6+b) for a,b in((-2.,.6),(-1.,-.8),(.2,.7),(1.2,-.6),(1.7,.2))])[g.integers(0,5,n)];ad=g.normal(0,.9,(n,3))*[1,.25,.8];m=150;DR=Toplu(m,su_mat(.3,.55),2);df=g.random(m);di=g.integers(0,4,m);dx=g.normal(0,1.,m)
    def kare(u,t):
        k=ss(.06,.26,u);G.saydam(1-.93*k);b=ss(.30,.46,u);G.kare(1.,.45);e=ss(.52,.66,u);TL.kare(lambda w,i:np.where(i==0,(w<b*1.05),(b>.95)*1.)*(.6+.4*np.sin(w*14-t*12+i))*k+.05);w=(af+t*.9)%1;AC.kare(a0+ad*w[:,None],.10*np.sin(w*math.pi)*ss(.44,.54,u)*k+1e-5);G.bzm.node_tree.nodes['P'].inputs['Emission Strength'].default_value=.14+.45*e*(1+.2*math.sin(t*8));G.bz.scale=tuple(np.array([1,1,1])*(1+.05*e*math.sin(t*7)))
        w=(df+t*.55)%1;p0=G.kny[di,np.clip((w*3*19).astype(int),0,19)];a=np.clip((w-.33)/.67,0,1);X=p0[:,0]+(dx*1.6-1.6)*a;z1=aralik(X,1.)[1]+.2;Z=p0[:,2]*(1-a)+z1*a;yy=np.where(a>0,np.where(np.hypot(X,Z)<5.9,gor(X,Z)-.10,p0[:,1]),p0[:,1]);DR.kare(np.c_[X,yy,Z],.15*np.minimum(1,w*8)*np.minimum(1,(1-w)*8)*e+1e-5);Y.kare(t,.25+.75*ss(.6,.95,u),1.,ss(.74,.84,u),.5)
        kamera(lerp(38,lerp(26,31,ss(.66,.95,u)),ss(.05,.35,u)),lerp(-.14,.34,ss(0,.6,u))-.14*ss(.6,1,u),lerp(.04,.12,u),(lerp(0,2.9,k)-1.5*ss(.66,.95,u),-4,lerp(-.4,3.2,k)-3.4*ss(.66,.95,u)));anc('bez',G.BZ+[.6,0,.2]);anc('ach',(3.4,-4.4,6.1));anc('yas',(1.,-6.3,-1.9))
    return kare
def v9():
    """gözyaşının içi: lizozim duvarı keser, laktoferrin demiri kapar"""
    lens(34);fon(renk='#0c3450',g=1.);isik(1.9,1.1);g=np.random.default_rng(4);q=np.linspace(-1,1,44);L_,R=5.2,2.3;B=bos();na=26;RZ=[];HA=[]
    for z in np.linspace(-L_-1.6,L_+1.6,22):r=R*math.sqrt(max(.03,1-(max(0,abs(z)-L_+.6)/2.35)**2));a=np.linspace(0,2*math.pi,61);HA.append(np.c_[r*np.cos(a),r*np.sin(a),0*a+z])
    wm=mat('dvr','#ff9a5a','#fff0d8',.8,.3,ic=.18);n=22*na;dv=Cok(n,*kure(1,2),wm);P0=[];NR=[]
    for h in HA:
        for j in range(na):p=h[int(j*60/na)];P0.append(p);NR.append([p[0],p[1],p[2]*.35])
    P0,NR=np.array(P0),np.array(NR);NR/=np.linalg.norm(NR,axis=1)[:,None];v,f=kure(1,5);r=np.hypot(v[:,0],v[:,1]);iv=np.c_[v[:,0]*2.0,v[:,1]*2.0,np.sign(v[:,2])*np.minimum(np.abs(v[:,2])*1.9+4.7*np.minimum(1,np.abs(v[:,2])*3),6.7)];iv=iv*(1+gur(iv,.7,.05))[:,None];im=mat('ic','#7fd66a','#eaffd8',1.,.2,ic=.16,camsi=True,alfa=.35);I_=ob(mesh('ic',iv,f,im));dz=Toplu(120,mat('dz','#c8ff8a','#ffffff',.6,.3,ic=.5),2);d0=np.c_[g.normal(0,.7,120),g.normal(0,.7,120),g.uniform(-5,5,120)];dd=g.normal(0,1,(120,3))
    lm=[mat('lz','#5ad0ff','#ffffff',.9,.22,ic=.24,tane=.2,tolc=2.),mat('lf','#ff8ad0','#ffffff',.9,.22,ic=.24,tane=.2,tolc=2.)];v5,f5=kure(1,5)
    def loz(m,t_):w=v5*(1+gur(v5+t_,1.5,.34)+gur(v5+t_*3,3.6,.10))[:,None];ag=np.exp(-((v5[:,2]/.30)**2))*np.clip(v5[:,0],0,1)**1.5;return mesh('lz',w*(1-.62*ag)[:,None]*1.25,f5,m)
    ML=loz(lm[0],3.);hd=[(12,0.),(12,1.6),(7,-.9),(16,-1.5),(5,1.1),(9,2.6),(17,.6)];LZ=[]
    for zi,a in hd:
        j=zi*na+int((a%(2*math.pi))*na/2/math.pi)%na;LZ.append((ob(ML),P0[j],NR[j],g.normal(0,1,3)*[9,3,6]+[0,-6,0]))
    ML2=loz(lm[1],7.);FX=[(ob(ML2),np.array([x,-3.+y,z]),i) for i,(x,y,z) in enumerate(((-4.6,0,4.4),(4.4,-1,2.0),(-3.8,-1.4,-4.6),(4.8,0,-5.8),(.4,-2.4,6.6),(-1.2,-3.,-1.2),(1.8,1.,-3.2),(-.6,2.,3.2),(.9,-2.,-7.4)))];fm=mat('fe','#ff5a2a','#ffe0b0',.9,.2,ic=.7);fv,ff=kure(.42,3);FE=[(ob(mesh('fe',fv,ff,fm)),g.uniform([-7,-5,-9],[7,-1,9]),i%9,i) for i in range(18)]
    def kare(u,t):
        k=ss(.20,.50,u);B_=ss(.34,.56,u);hz=ss(.56,.66,u);kop=np.zeros(len(P0))
        for (o,p,nn,s) in LZ:q=ss(.03,.22,u);koy(o,(p+nn*1.3)*q+(p+s)*(1-q)+nn*(.25*math.sin(t*9+p[2]))+np.array([0,-5,0])*hz*2,1-hz*.999,yon(-nn));d=np.linalg.norm(P0-p,axis=1);kop=np.maximum(kop,np.clip((k*6.5-d)*.7,0,1))
        P=P0+NR*(kop*(2.+5*B_)*(.4+.6*((np.arange(len(P0))*37%100)/100)))[:,None]+.05*np.sin(t*3+P0);dv.kare(P,.40*(1-.7*kop*B_)*(1-.0*hz)*(1-ss(.5,.64,u)*.999*(kop>.5))+1e-4);s=1+.28*B_;I_.scale=(s*(1-.5*ss(.5,.62,u)),s*(1-.5*ss(.5,.62,u)),1-.35*ss(.5,.62,u));im.node_tree.nodes['GEN'].inputs[1].default_value=1-ss(.52,.66,u);dz.kare(d0+dd*(6*ss(.46,.72,u))+.1*np.sin(t*4+d0*5),.24*(1-ss(.62,.78,u))+1e-4)
        for o,p,i in FX:koy(o,p+np.array([8*(1-ss(.54,.68,u))*(1 if p[0]>0 else -1),0,.4*math.sin(t*1.4+i)]),ss(.53,.62,u)*1.05+1e-3,(t*.3,i,t*.2))
        for o,p,h,i in FE:q=ss(.64+.011*i,.80+.008*i,u);a=FX[h][1]+np.array([.95*(1 if i<9 else -1),-.7,.4*math.sin(t*1.4+h)]);koy(o,(p+.5*np.sin(t*1.1+i+p))*(1-q)+a*q,ss(.54,.64,u)+1e-3)
        kamera(lerp(38,30,ss(0,.45,u))-2*ss(.55,.75,u),lerp(-.5,.15,u),lerp(.22,.06,u),(0,0,0));anc('lz',LZ[3][0].location);anc('dv',P0[10*na+20]);anc('lf',np.array(FX[5][0].location)+[0,-.8,0]);anc('fe',np.array(FE[14][0].location))
    return kare
def v13():
    """gözyaşı iç köşedeki deliklerden kese, kanal, burun, boğaz; fazlası yanaktan"""
    lens(34);fon(renk='#2c1030',g=.9);isik(2.2,1.1);G=Goz(kanal=True);Y=Yas(3,G.A);A=[Akis([_yolk([(4.5,-4.4,-1.1),(1.5,-6.3,-2.0),(-2.5,-5.6,-1.8),(-4.6,-4.2,-1.2)]+[tuple(q) for q in p[::8]]+[tuple(q) for q in G.kd[4::6]],160)],'#7fdcff',150,.26,.16,2.4,5+i) for i,p in enumerate(G.ky)];hl=isikli(1.,'#7fe0ff',1.);BD=[(ob(Y.me),k) for k in(0.,.5)]
    def kare(u,t):
        k=ss(.02,.18,u);G.saydam(1-.9*k*(1-ss(.60,.72,u)*.75));G.kare(1.-.06*math.sin(t*2)**2,.5);b=ss(.06,.50,u)
        for a in A:a.kare(t,1.-.5*ss(.7,.8,u),.30,bas=b,olc=.8)
        koy(hl,(-5.15,-4.3,-.9),.8*ss(.10,.2,u)*(1-ss(.3,.4,u))*(1+.2*math.sin(t*9))+1e-3);Y.kare(t,.6+.4*ss(.5,.8,u),1.,ss(.68,.80,u),.45)
        for o,f in BD:w=(t*.5+f)%1;koy(o,(MY+1.9,-7.2,-15.4-7*max(0,w-.35)**1.6),.75*min(1,w*3)*ss(.50,.60,u)*(1 if w<.9 else (1-w)*10)+1e-3)
        z=ss(.20,.50,u);y=ss(.66,.84,u);kamera(lerp(lerp(30,46,z),60,y),lerp(.22,-.18,z)+.16*y,lerp(.06,.02,u),(lerp(lerp(-3.,-5.5,z),-5.,y),-4,lerp(lerp(-.6,-7.,z),-7.,y)));anc('dlk',(-5.15,-4.4,-.5));anc('knl',G.kd[34]+[0,-.5,0]);anc('brn',(MY+1.9,-7.4,-15.5));anc('yan',(1.8,-5.4,-8.))
    return kare
def v5():
    """P maddesi yayılır, göz damarları genişler, göz kızarır"""
    lens(34);fon(renk='#16324a',g=.9);isik(1.9,1.05);G=Goz(sinir=True);D=toz_(.30);koy(D,TZ);g=np.random.default_rng(6);n=260;SP=Toplu(n,mat('sp','#c88aff','#ffffff',.9,.2,ic=.9),2);a=g.uniform(0,6.28,n);f=g.random(n);Y=Yas(1)
    def kare(u,t):
        kz=ss(.34,.84,u);G.kare(1.1,.10+1.15*kz);e=ss(.04,.16,u);G.sn.kare(lambda w,i:.08+e*(.5+.4*np.sin(w*14-t*12+i))*(1-.4*kz));q=(f+t*.35)%1;r=2.4+3.1*q;X,Z=r*np.cos(a+.3*np.sin(q*6+f*9)),r*np.sin(a+.3*np.sin(q*6+f*9));SP.kare(np.c_[X,gor(X,Z)-.14,Z],.095*np.sin(q*math.pi)*ss(.12,.26,u)*(1-.5*ss(.7,.95,u))+1e-5);Y.kare(t,.5,1.1,0.)
        z=ss(.28,.52,u);kamera(lerp(lerp(26,20,ss(0,.25,u)),17,z)+9*ss(.72,.95,u),lerp(-.22,-.62,z)+.5*ss(.72,1,u),lerp(.04,.08,u),(lerp(0,-3.2,z)*(1-ss(.72,.95,u)),-4.5,lerp(0,.3,z)));anc('sp',(-2.2,float(gor(-3.,1.4))-.2,1.5));anc('dmr',(-4.3,float(gor(-4.3,.5)),.5))
    return kare
def v6():
    """toz korneayı çizer; kenar hücreleri kayarak kapatır"""
    lens(34);fon(renk='#102a48',g=.9);isik(1.9,1.1);g=np.random.default_rng(7);D=toz_(1.5,5);ad=1.02;P=np.array([(i*ad+(j%2)*ad*.5,j*ad*.87) for i in range(-16,17) for j in range(-22,23)])+g.normal(0,.06,(33*45,2));n=len(P);v,f=kure(1,3);hx=np.arctan2(v[:,1],v[:,0]);v=v*np.c_[.60/np.maximum(np.cos((hx%(math.pi/3))-math.pi/6),.8),.60/np.maximum(np.cos((hx%(math.pi/3))-math.pi/6),.8),0*hx+.34];zm=mat('hcr','#8fd0e8','#ffffff',.8,.18,ic=.12,attr=True);zm.node_tree.nodes['P'].inputs['Coat Weight'].default_value=1;H=Cok(n,v,f,zm);H2=Toplu(n,mat('cek','#3a6ad0','#cfe4ff',.6,.3,ic=.25),2);c0=np.array([C('#8fd0e8')*x for x in g.uniform(.85,1.1,n)]);nv=len(v)
    me=H.o.data
    if 'Col' not in me.color_attributes:me.color_attributes.new('Col','FLOAT_COLOR','POINT')
    gz=lambda x,y:-.018*(x*x+y*y);X,Y_=np.meshgrid(np.linspace(-18,18,70),np.linspace(-21,21,80),indexing='ij');ob(mesh('str',np.c_[X.ravel(),Y_.ravel(),gz(X,Y_).ravel()-1.0],izgara(70,80),et('str','#e8b0a8','#c87880','#ffe8e0',.4,.3,ic=.12,lek=.3,tb=.1)));sn=Tel([[(x,y,float(gz(x,y))-.62),(x+4,y+1.5,float(gz(x+4,y+1.5))-.62),(x+8,y+.4,float(gz(x+8,y+.4))-.62)] for x,y in((-9,-4),(-8,3),(-2,6),(0,-6),(-4,-.6))],.13,40,7);dir_=np.array([.94,.34]);dik=np.array([-.34,.94]);al,be=P@dir_,P@dik;bur_=.5*np.sin(al*.8)+.3*np.sin(al*1.9);be=be-bur_;sg=np.where(be<0,-1.,1.)
    def kare(u,t):
        xx=lerp(-11,10,ss(.06,.36,u));ac=ss_(al,xx+.3,xx-1.5)*ss_(al,-9.5,-7.5)*ss_(al,9.2,7.5);kp=ss(.50,.90,u);w=1.55*ac*(1-kp);b=be+sg*w*np.exp(-np.abs(be)/3.2);sk=np.exp(-np.abs(be)/2.2)*ac*ss(.46,.56,u)*(1-ss(.88,.98,u));q=b+bur_;Q=al[:,None]*dir_+q[:,None]*dik;z=gz(Q[:,0],Q[:,1])+.06*np.sin(t*2+P[:,0])*.5;R=np.repeat(np.eye(3)[None],n,0);R=R*(1+.22*sk*np.sin(t*5+al))[:,None,None];H.kare(np.c_[Q,z],1.,R);H2.kare(np.c_[Q,z+.24],.21);c=c0*(1-.75*sk[:,None])+C('#5cf2c0')*.75*sk[:,None];k=(ac*np.exp(-(be/1.2)**2)*(1-ss(.44,.56,u)))[:,None];c=c*(1-.5*k)+C('#ff6a5a')*.5*k;me.color_attributes['Col'].data.foreach_set('color',np.c_[np.repeat(c,nv,0),np.ones(n*nv)].astype(np.float32).ravel())
        e=ss(.10,.34,u)*(1-ss(.66,.92,u));sn.kare(lambda w,i:.1+e*(.6+.4*np.sin(w*12-t*12+i)));p=dir_*xx;p=p+dik*(.5*math.sin(xx*.8)+.3*math.sin(xx*1.9));koy(D,(p[0],p[1],float(gz(*p))+1.0+.12*math.sin(t*25)+12*ss(.36,.48,u)),1.,(xx*.4,.3,xx*.3))
        kamera(lerp(25,21,ss(0,.4,u))+3*ss(.5,.9,u),lerp(-.35,.25,u),lerp(.72,.95,u),(lerp(-1.2,.6,u),0,-.6));anc('ciz',(0,0,.2));j=int(np.argmin(np.abs(al-2.)+np.abs(be+1.2)));anc('hcr',(Q[j,0],Q[j,1],z[j]+.3));anc('toz',np.array(D.location)+[0,0,1.])
    return kare
def v7():
    """su tozu alıp götürür; sonra uyarı kızarır"""
    lens(34);fon(renk='#0e3a52',g=1.);isik(2.,1.1);G=Goz();D=toz_(.34);Y=Yas(3);g=np.random.default_rng(8);m=1100;S_=Toplu(m,su_mat(.22,.42),2);f=g.random(m);dx=g.normal(0,.55,m);dy=g.normal(0,.35,m);S_.b=S_.b*[.55,.55,1.7];hl=Halka(4,'#ff4a3a',.018,1.6)
    def kare(u,t):
        s=ss(.10,.20,u)*(1-ss(.50,.58,u));ac=min(1.,max(0,kirp_(u,(.06,.30,.42),.022)))*.96;k=ss(.60,.72,u);G.kare(ac,.55-.35*ss(.3,.6,u)+.9*k);w=(f+t*1.1)%1;h=14-30*w;x=4.2-5.2*np.clip(w*1.9,0,1)+dx*(1+1.6*np.clip(w*2-.6,0,1));z=np.where(w<.45,lerp(13.,.6,np.clip(w/.45,0,1)),.6-17*np.clip((w-.45)/.55,0,1)**1.2);yy=np.where(w<.45,-12+5.*(w/.45),yuzy(x,z)-.25+dy*.3)-.2;S_.kare(np.c_[x,yy,z],(.15+.13*f)*np.minimum(1,w*9)*np.minimum(1,(1-w)*6)*s+1e-5)
        q=ss(.26,.42,u);p=TZ*(1-q)+np.array([-1.2,-6.2,-2.6])*q if q<1 else None;r=ss(.42,.54,u);p=p if q<1 else np.array([-1.2-.6*r,float(yuzy(np.array([-1.2-.6*r]),np.array([-2.6-13*r]))[0])-.2,-2.6-13*r]);koy(D,p,(1. if ac>.3 or q>.9 else 1e-3)*(1-ss(.52,.56,u))+1e-3);Y.kare(t,.5-.3*ss(.5,.6,u),ac,.8*ss(.2,.3,u)*(1-ss(.5,.6,u)),.6);hl.kare((0,-7.6,0),(t*.55)%1.3 if k>.5 else 0,8.)
        kamera(lerp(38,33,ss(0,.5,u))-7*k,lerp(.22,-.18,u),lerp(.06,.02,u),(0,-4,lerp(-.6,-.4,u)))
    return kare
# ---------- beden ----------
GZ=(3.2,-7.2,82.4);YER['goz']=GZ;_sy=Govde.sinyal_yolu;SAP=(0,1.4,79.4)
def _esit(P,n=160):P=np.asarray(P,float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];q=np.linspace(0,l[-1],n);return np.stack([np.interp(q,l,P[:,i]) for i in range(3)],1)
TRI=[GZ,(3.6,-4.8,82.2),(3.4,-2.2,80.8),(2.,.2,80.),SAP]
Govde.sinyal_yolu=lambda o,ad,hedef='beyin':_esit(_yolk(TRI,160)) if ad=='goz' else _sy(o,ad,hedef)
def gozler(G):
    """kafada iki göz küresi + trigeminal dal"""
    v,f=kure(1,4);sm=vet('#ffffff',.5,.18,.16,.02,1.,1.);O=[]
    for s in(1,-1):
        c=np.array([s*GZ[0],GZ[1]+1.5,GZ[2]]);w=v*1.5;r=np.hypot(v[:,0],v[:,2]);k=((v[:,1]<0)&(r<.5))[:,None];q=((v[:,1]<0)&(r<.22))[:,None];O.append(ob(mesh('gk',w,f,sm,col=np.where(q,C('#05060a'),np.where(k,C('#2a86b0'),C('#f6efe6')))),c));tek(_yolk([(s*a,b,c_) for a,b,c_ in TRI],50),.26,'tri',G.M['omurilik'],8)
    return O
def v11():
    """göz → beyin sapı → iki emir: kırp, gözyaşı"""
    BZ=(5.4,-5.6,84.8)
    def ek(G):
        gozler(G);hl=isikli(1.,'#ffe04a',1.3);v,f=kure(1,3);bz=ob(mesh('bz',*toplar(np.random.default_rng(2).normal(0,.42,(26,3)),.34,2),et('bz','#ff9a84','#d8565a','#ffe8d8',.6,.24,ic=.25,lek=1.,tb=.1)),BZ);kp=isikli(1.,'#5affc0',1.2);A=Akis([_esit(_yolk([SAP,(3.2,1.,78.),(6.2,-1.6,79.6),(5.9,-4.4,82.2),(3.6,-7.,83.9)],160))],'#5affc0',70,.42,.5,2.6,4);B=Akis([_esit(_yolk([SAP,(2.4,2.2,82.),(5.6,1.,85.6),(6.6,-2.4,86.4),BZ],160))],'#7fd0ff',70,.42,.5,2.6,7)
        def fn(u,t,_):
            k=ss(.34,.44,u);koy(hl,SAP,2.6*k*(1+.15*math.sin(t*11))+1e-3);b=ss(.50,.68,u)
            for a in(A,B):a.kare(t,1. if u>.5 else 0.,.7,bas=b,olc=.7)
            e=ss(.66,.74,u);koy(kp,(3.2,-7.4,83.7),1.5*e*(1+.2*math.sin(t*9))+1e-3);bz.scale=(1+.12*e*math.sin(t*8),)*3
        return fn
    return govde_sahne([(0,(24,-.10,.02,(1.8,-4,82))),(.10,(24,.0,.02,(1.8,-4,82))),(.38,(34,.80,.08,(0,-2,81))),(.56,(33,.92,.10,(1,-2,81.6))),(1,(29,.42,.08,(2.4,-3,82.4)))],yara='goz',yarak=[(0,.35),(.4,.22),(1,.18)],sinyal=[('goz',.06,.36)],parla={'omurilik':[(.3,0),(.42,.5),(1,.4)]},capa={'sap':SAP,'bez':BZ,'kap':(3.2,-7.8,83.6)},ek=ek)
def v12():
    """göze basınç → beyin sapı → vagus → kalp yavaşlar"""
    def ek(G):
        gozler(G);a=np.linspace(0,2*math.pi,50);m=mat('bs','#ff5a3c','#ffffff',.6,.2,ic=1.3);h=[tek(np.c_[np.cos(a),0*a,np.sin(a)],.07,'bs',m,8) for _ in range(4)]
        def fn(u,t,_):
            for i,o in enumerate(h):q=(t*.9+i/4)%1;koy(o,np.array(GZ)+[0,-.8-4*(1-q),0],(3.2-2.0*q)*ss(.0,.06,u)*(1-ss(.34,.44,u))*min(1,(1-q)*5)+1e-3)
        return fn
    return govde_sahne([(0,(28,.34,.02,(2.,-4,82))),(.16,(26,.42,.02,(2.,-4,82))),(.34,(48,.62,.06,(1,-2,76))),(.56,(58,.20,.03,(1,-1,56))),(.66,'kalp'),(1,(48,-.06,.02,(1,-1,48.5)))],yara='goz',yarak=[(0,.2),(.1,.5),(.34,.4),(.5,.1)],sinyal=[('goz',.10,.28),('beyin>kalp',.30,.56)],parla={'kalp':[(.5,0),(.6,.8),(1,.3)]},nabiz=(1.5,.55,.54,.66),nefes=(.3,),capa={'vagus':(.6,1.5,66)},ek=ek)
exec(RUN)
