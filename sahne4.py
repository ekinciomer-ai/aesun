"""Bolum 4: bobrek kur. Motor sahne.py + sahne2.py + sahne3.py yardimcilari, ayni arguman duzeni"""
import os
_d=os.path.dirname(os.path.abspath(__file__));_q3=open(os.path.join(_d,'sahne3.py')).read()
exec(_q3.split('def a1():')[0])
SU='#5fe3ff';SARI='#ffc82e';BEYAZ='#ffffff'
def damla(ad,renk,r,ic=.8,sub=2):v,f=kure(r,sub);return mesh(ad,v,f,mat(ad,renk,'#fff6e0',.8,.22,ic=ic))
def tuz(r):
    k=np.array([(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)*r*.8;return mesh('tuz',k,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat('tuz','#ffffff','#ffffff',.6,.25,ic=.55),smooth=False)
def al_mesh(r):v,f,_=rbc(12,28);return mesh('al',v/R0*r,f,mat('al',KIR,PEM,.7,.3,ic=.12))
def egri(p,n=200):
    from scipy.interpolate import CubicSpline
    p=np.array(p,float);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(l/l[-1],p)(np.linspace(0,1,n))
def yol(P,q):x=np.clip(q,0,1)*(len(P)-1);i=int(min(x,len(P)-2));return P[i]*(1-(x-i))+P[i+1]*(x-i)
# --- bobrek (cm, 11 x 6) ---
def bobrek(yan,nz=150,na=150,pur=1.):
    """yan=+1 goruntude sag; gobek ice bakar"""
    th=np.linspace(.002,math.pi-.002,nz);a=np.linspace(0,2*math.pi,na,endpoint=False);z=5.6*np.cos(th);s=np.sin(th)**.86
    x=np.outer(s*3.1,np.cos(a));y=np.outer(s*2.25,np.sin(a));Z=np.repeat(z[:,None],na,1);d=np.exp(-(Z/1.55)**2)*np.clip(-np.cos(a),0,1)[None]**2.2;x=x+1.75*d-.058*Z**2;v=np.stack([yan*x,y,Z],-1).reshape(-1,3)
    n=v/np.linalg.norm(v,axis=1)[:,None];v=v+n*(pur*(gur(v,.45,.20)+gur(v,1.3,.05)))[:,None];f=izgara(nz,na,True)
    return v,(f if yan<0 else f[:,::-1].copy())
def bob_mat():return et('bob','#c8493f','#8e2430','#ff9f86',.6,.26,ic=.06,lek=.30,dam='#5e0f1e',dol=.38,dkal=.03,tb=.22,to=1.5,coat=1)
AT=lambda:et('atar','#ee3036','#b01020','#ffb09c',.6,.26,ic=.12,lek=.4,tb=.1)
TO=lambda:et('toplar','#4a5ed6','#2b3a9c','#c2ccff',.6,.26,ic=.12,lek=.4,tb=.1)
def k1():
    """iki bobrek siser, aorttan kan girer"""
    lens(34);fon();isik(1.35,.9);m=bob_mat();bo=[]
    for y in(-1,1):v,f=bobrek(y);bo.append((y,v,ob(mesh('b',v,f,m),(y*6.2,0,.5*y))))
    z=np.linspace(17,-19,120);ma,mt=AT(),TO();A_=np.c_[.95+.12*np.sin(z*.3),.2+0*z,z];tup(A_,.92,ma,18);tup(np.c_[-1.15+.12*np.sin(z*.3+1),.5+0*z,z],1.08,mt,18);KY=[]
    for y in(-1,1):
        p=egri([(.95,-.1,2.2+.5*y),(y*2.4,-1.0 if y<0 else -.4,1.6+.5*y),(y*4.3,-.5,.8+.5*y),(y*5.4,-.1,.4+.5*y)],60);tup(p,np.linspace(.5,.42,60),ma,14);KY.append(np.r_[egri([(.95,.0,17),(.95,-.1,9),(.95,-.1,2.2+.5*y)],60),p])
        tup(egri([(-1.15,.1,.2+.5*y),(y*2.5,-.9 if y>0 else -.2,-.3+.5*y),(y*4.4,.1,-.4+.5*y),(y*5.4,.2,-.3+.5*y)],60),np.linspace(.62,.5,60),mt,14)
        tup(egri([(y*5.0,.3,-1.4+.5*y),(y*3.9,.2,-3.4),(y*3.3,.3,-8),(y*2.8,.3,-19)],80),.27+.03*np.sin(np.linspace(0,40,80)),et('ur','#f3c79a','#d8946c','#fff0dc',.5,.3,ic=.08,lek=.5,tb=.1),12)
    al=al_mesh(.36);ps=[(ob(al),KY[i%2],rng.random(),rng.normal(0,.28,3)) for i in range(120)]
    def kare(u,t):
        g=ss(.02,.50,u);k=.22+.78*g+.012*math.sin(t*6.5)*g
        for y,v,o in bo:h=np.array([-y*1.6,0,0]);w=v-h;yk=1-.20*(1-g)*np.sin(w[:,2]*1.6+y)*np.cos(w[:,1]*1.7);upd(o,h+w*k*yk[:,None])
        for i,(o,p,f_,j) in enumerate(ps):q=(f_+t*.30)%1;o.location=Vector(yol(p,q)+j*(1-.4*q)+np.array([0,-1.02 if q<.5 else -.55,0]));o.rotation_euler=(t*2+i,i,t);o.scale=(ss(.30,.45,u)*min(1,q*8,(1-q)*9)+1e-3,)*3
        d=lerp(44,52,ss(0,.8,u));a=lerp(-.34,.16,u);bak((d*math.sin(a),-d*math.cos(a),lerp(5,3,u)),(0,0,-1.6));anc('bob',(7.6,-2,2.2));anc('atar',(1.,-.9,8))
    return kare
def k2():
    """camsi damar: hepsi karisik; once hepsi disari, sonra iyi olanlar geri"""
    lens(36);fon();isik(1.3,.9);mz=mat('zar','#e86a72','#ffb8ae',.8,.2,ic=.05,camsi=True,alfa=.10);R_=5.2;nz,na=150,90;z=np.linspace(-26,26,nz);a=np.linspace(0,2*math.pi,na,endpoint=False);v=np.stack([np.outer(R_*(1+.03*np.sin(z*.5)),np.cos(a)),np.outer(R_*(1+.03*np.sin(z*.5)),np.sin(a)),np.repeat(z[:,None],na,1)],-1).reshape(-1,3);ob(mesh('d',v+gur(v,.3,.18)[:,None]*v*[.2,.2,0],izgara(nz,na,True),mz))
    al=al_mesh(1.45);AL=[(ob(al),p,rng.uniform(0,6.28,3)) for p in sec(26,((-3.2,3.2),(-2.5,3.2),(-24,24)),2.7,lambda p:math.hypot(p[0],p[1])<3.6)]
    tip=[(damla('ure',SARI,.34),95,0),(damla('su',SU,.30),120,1),(tuz(.30),75,1),(damla('sek','#ff9ae0',.30),55,1)];ps=[]
    for me,n,iyi in tip:
        for _ in range(n):
            r=4.6*rng.random()**.5;b=rng.uniform(0,6.28);zz=rng.uniform(-20,20);sg=1 if math.cos(b)>0 else -1;ps.append((ob(me),np.array([r*math.cos(b),r*math.sin(b),zz]),np.array([sg*rng.uniform(6.9,11.5),rng.uniform(-3.5,4),zz+rng.uniform(-2,2)]),iyi,rng.uniform(0,.10),rng.uniform(0,6.28,3)))
    def kare(u,t):
        for o,p,f_ in AL:q=(p[2]+t*2.2+24)%48-24;o.location=(p[0],p[1],q);o.rotation_euler=f_+t*.5
        for i,(o,p,d_,iyi,ge,f_) in enumerate(ps):
            c=ss(.47+ge,.60+ge,u);g=ss(.76+ge,.90+ge,u) if iyi else 0;k=c*(1-g);o.location=Vector(p*(1-k)+d_*k+.45*np.sin(t*1.1+f_));o.rotation_euler=f_+t*.6
        d=lerp(40,56,ss(.35,.62,u));a=lerp(-.25,.15,u);bak((d*math.sin(a),-d*math.cos(a),lerp(7,3,u)),(0,0,0));anc('ure',ps[int(np.argmin([abs(p[2]-5)+(0 if d_[0]>0 else 50)+abs(d_[0]-9) for _,p,d_,_,_,_ in ps[:95]]))][0].location)
    return kare
# --- yumak ---
def yumak(R_=8.,n=11,seed=4):
    """damar yumagi: ust kutuptan girip donen ilmekler"""
    g=np.random.default_rng(seed);K_=[];i=np.arange(n)
    for j in i:
        th=math.acos(1-1.72*(j+.5)/n-.0);ph=j*2.399963;c=-np.array([math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),math.cos(th)-.12]);X,Y=cerceve(c[None]);X,Y=X[0],Y[0];p=[np.array([-1.0,0,R_*.98])]
        w=R_*.36
        for k,(ra,f_,yk) in enumerate(((.30,0,.3),(.62,1.2,.9),(.86,2.5,1.),(.93,3.9,.95),(.80,5.3,1.),(.64,6.6,.75),(.86,7.9,.62),(.60,9.2,.7),(.30,10.2,.4))):
            q=c*R_*ra+w*yk*(X*math.cos(f_)+Y*math.sin(f_))+g.normal(0,.35,3);m=np.linalg.norm(q);p.append(q*min(1,R_*.93/m))
        p.append(np.array([1.0,0,R_*.98]));K_.append(egri(p,220))
    return K_
def k3():
    """yumak kurulur, basinc suyu duvardan iter"""
    lens(36);fon();isik(1.15,.9);K_=yumak();m=et('yum','#f0454a','#b81a30','#ffb8a6',.6,.24,ic=.10,lek=.35,dam='#7c0c20',dol=.5,dkal=.03,tb=.2,to=1.6,coat=1);T_=[tup(p,.98*(1+.07*np.sin(np.linspace(0,30,220)+i)),m,16) for i,p in enumerate(K_)]
    ma=AT();mb=et('cik','#d63c50','#8c1c3c','#ffb0ac',.6,.26,ic=.1,lek=.4,tb=.1);g1=egri([(-9.5,1,21),(-5.5,.5,16.5),(-2.4,0,11.5),(-1.1,0,7.2)],80);g2=egri([(1.1,0,7.2),(2.4,0,11.5),(5.6,.5,16),(9.5,1,20)],80);B1=tup(g1,np.linspace(2.0,1.6,80),ma,18);B2=tup(g2,np.linspace(1.1,1.25,80),mb,18)
    P_=np.concatenate(K_);dd=np.linalg.norm(P_,axis=1);ds=P_[dd>5.6];su=damla('su',SU,.27);ps=[]
    for i in range(300):p=ds[int(rng.integers(len(ds)))];e=p/np.linalg.norm(p)+rng.normal(0,.18,3);ps.append((ob(su),p,e/np.linalg.norm(e),rng.random(),rng.uniform(.7,1.25)))
    al=al_mesh(.75);KA=[(ob(al),rng.random(),rng.normal(0,.5,3)) for _ in range(20)]
    def kare(u,t):
        B1.data.bevel_factor_end=max(.01,ss(-.05,.10,u));B2.data.bevel_factor_end=max(.01,ss(.44,.56,u))
        for i,o in enumerate(T_):o.data.bevel_factor_end=max(.004,ss(.04+i*.012,.40+i*.012,u))
        pu=1+.018*math.sin(t*6.5)*ss(.4,.5,u)
        for o in T_:o.scale=(pu,)*3
        for i,(o,p,e,f_,h) in enumerate(ps):q=(f_+t*.42*h)%1;o.location=Vector(p*1.02+e*(.6+6.2*q)+np.array([0,0,-1.2*q*q]));o.scale=(ss(.50,.62,u)*min(1,q*7,(1-q)*5)*1.1+1e-3,)*3
        for i,(o,f_,j) in enumerate(KA):q=(f_+t*.5)%1;o.location=Vector(yol(g1,q*.9)+np.array([0,-1.9,0])+j*[1,.2,1]);o.rotation_euler=(t*2+i,i,t);o.scale=(0*ss(.1,.2,u)+1e-3,)*3
        d=lerp(37,48,u);a=lerp(-.45,.28,u);bak((d*math.sin(a),-d*math.cos(a),lerp(7,4,u)),(0,0,lerp(2.6,1.0,u)));anc('yum',(-5.2,-5,-2.2));anc('su',ps[7][0].location)
    return kare
def k4():
    """tek kilcal: podositler gecme parmaklarla sarar"""
    lens(38);fon();isik(1.05,.95);R_=6.;nz,na=170,120;z=np.linspace(-26,26,nz);a=np.linspace(0,2*math.pi,na,endpoint=False);v=np.stack([np.outer(R_+0*z,np.cos(a)),np.outer(R_+0*z,np.sin(a)),np.repeat(z[:,None],na,1)],-1).reshape(-1,3);v=v*(1+gur(v,.35,.03)[:,None]*[1,1,0]);ob(mesh('kil',v,izgara(nz,na,True),mat('kil','#ea5a62','#ff9c90',.6,.22,ic=.10,camsi=True,alfa=.30)))
    al=al_mesh(2.5);AL=[(ob(al),p,rng.uniform(0,6.28,3)) for p in sec(11,((-2.6,2.6),(-2.4,2.4),(-25,25)),4.4,lambda p:math.hypot(p[0],p[1])<3)]
    m1=et('pod','#f6cfa6','#dd9a7c','#fff2e0',.7,.24,ic=.10,lek=.5,dam='#c06a58',dol=.5,dkal=.025,tb=.2,to=1.6,coat=1);m2=et('pod2','#d9a4c8','#a86a9c','#ffe4f6',.7,.24,ic=.10,lek=.5,dam='#7c3c74',dol=.5,dkal=.025,tb=.2,to=1.6,coat=1)
    KO=8;adim=2*math.pi/KO;P0=[[],[]];ana=[];uz=[]
    sg=([],[])
    for k in range(KO):
        th0=k*adim+.10;tt=lambda z_:th0+.10*np.sin(z_*.22+k)
        zz=np.linspace(-25,25,120);r=R_+.95;ana.append((tup(np.c_[r*np.cos(tt(zz)),r*np.sin(tt(zz)),zz],.62*(1+.12*np.sin(zz*.9+k)),(m1,m2)[k%2],14),k))
        for zi in np.arange(-24,24,1.36):
            for yon in(1,-1):
                z0=zi+(.68 if yon<0 else 0);w=np.linspace(0,1,7);an_=tt(z0)+yon*w*adim*.84;rr=R_+.95-.62*np.clip(w*3.2,0,1);p=np.c_[rr*np.cos(an_),rr*np.sin(an_),z0+.10*np.sin(w*5+zi)+0*w]
                for j in range(6):sg[k%2].append((p[j],p[j+1],j,.33))
    AY=[]
    for i in(0,1):o,ay,G,_=dallar(sg[i],(m1,m2)[i],8,.1);AY.append((ay,G,np.array([s[0][2] for s in sg[i]])))
    kv,kf=kure(1,5);GO=[]
    for i,(k,zc) in enumerate(((6,4.5),(5,-13.),(7,-9.),(6,19),(7,14),(5,12))):
        th=k*adim+.10;c=np.array([math.cos(th),math.sin(th),0])*(R_+2.7)+[0,0,zc];b=kv*np.array([2.5,2.3,3.0])*(1+gur(kv+i*3,1.2,.16))[:,None];O=ob(mesh('gov',b,kf,(m1,m2)[k%2]),c);GO.append((O,i))
        for s in(-1,1):p=egri([c+[0,0,s*1.6],c*[.93,.93,1]+[0,0,s*3.6],np.array([math.cos(th)*(R_+.95),math.sin(th)*(R_+.95),zc+s*5.6])],30);GO.append((tup(p,np.linspace(1.35,.6,30),(m1,m2)[k%2],14),i))
    su=damla('su',SU,.22);ps=[(ob(su),rng.uniform(math.pi*1.05,math.pi*1.95),rng.uniform(-15,15),rng.random()) for _ in range(190)];pr=damla('prot','#ffb347',.85,.3,3);PR=[(ob(pr),rng.uniform(math.pi*1.1,math.pi*1.9),rng.uniform(-14,14),rng.random()) for _ in range(12)]
    def kare(u,t):
        for o,p,f_ in AL:q=(p[2]+t*4+25)%50-25;o.location=(p[0]+.3*math.sin(t+f_[0]),p[1],q);o.rotation_euler=f_+np.array([.5,.3,.7])*t
        for o,k in ana:o.data.bevel_factor_end=max(.004,ss(.20+.008*k,.34+.008*k,u))
        for ay,G,zz in AY:ay(np.clip((u-.36-.004*np.abs(zz+3))/.17*6-G,0,1))
        for o,i in GO:
            g=ss(.30+.015*i,.42+.015*i,u) if o.type!='CURVE' else ss(.36+.015*i,.47+.015*i,u)
            if o.type=='CURVE':o.data.bevel_factor_end=max(.004,g);o.hide_render=bool(g<=0)
            else:o.scale=(g+1e-3,)*3
        for i,(o,th,z_,f_) in enumerate(ps):q=(f_+t*.45)%1;r=R_-1.4+q*6.5;o.location=(r*math.cos(th),r*math.sin(th),z_+.3*math.sin(t+i));o.scale=(ss(.60,.70,u)*min(1,q*7,(1-q)*5)+1e-3,)*3
        for i,(o,th,z_,f_) in enumerate(PR):q=abs(math.sin(t*1.3+f_*6.28));r=R_-2.6+1.5*q;o.location=(r*math.cos(th),r*math.sin(th),z_);o.scale=(ss(.55,.65,u)+1e-3,)*3
        z=ss(.40,1,u);d=lerp(44,33,z);a=lerp(-.42,.20,u);bak((d*math.sin(a),-d*math.cos(a),lerp(8,3,z)),(0,0,lerp(1,-.8,z)));th=6*adim+.1;anc('pod',(math.cos(th)*(R_+4.6),math.sin(th)*(R_+4.6),4.5));anc('su',(5.2,-6.5,-6))
    return kare

def k5():
    """kesik Bowman kasesi yumagi sarar, sivi alttan akar"""
    lens(36);fon();isik(1.25,.95);K_=yumak();m=et('yum','#f0454a','#b81a30','#ffb8a6',.6,.24,ic=.10,lek=.35,dam='#7c0c20',dol=.5,dkal=.03,tb=.2,to=1.6,coat=1)
    for i,p in enumerate(K_):tup(p*.86,.86*(1+.07*np.sin(np.linspace(0,30,220)+i)),m,14)
    ma=AT();mb=et('cik','#d63c50','#8c1c3c','#ffb0ac',.6,.26,ic=.1,lek=.4,tb=.1);tup(egri([(-9.5,1,21),(-5.5,.5,16.),(-2.4,0,11.),(-1.1,0,6.2)],80),np.linspace(1.9,1.5,80),ma,18);tup(egri([(1.1,0,6.2),(2.4,0,11.),(5.6,.5,16),(9.5,1,20)],80),np.linspace(1.05,1.2,80),mb,18)
    # profil: agiz ustte, govde kure, altta boru
    th=np.linspace(math.radians(24),math.radians(166),150);R_=11.2;rr=np.r_[R_*np.sin(th),np.linspace(R_*math.sin(th[-1]),2.5,14)[1:],np.full(60,2.5)];zz=np.r_[R_*np.cos(th),np.linspace(R_*math.cos(th[-1]),-13.2,14)[1:],np.linspace(-13.4,-34,60)];nr=len(rr);na=160;an=np.linspace(-.06*math.pi,1.06*math.pi,na);l=np.linspace(0,1,nr)
    def kab(dr,p):
        nx=np.gradient(zz);nz_=-np.gradient(rr);q=np.hypot(nx,nz_);nx,nz_=-nx/q,-nz_/q;b=np.stack([np.outer(rr+dr*nx,np.cos(an)),np.outer(rr+dr*nx,np.sin(an)),np.repeat((zz+dr*nz_)[:,None],na,1)],-1);g=gur(b.reshape(-1,3),.35,.22*p).reshape(nr,na,1);return b+g*np.stack([np.outer(nx,np.cos(an)),np.outer(nx,np.sin(an)),np.repeat(nz_[:,None],na,1)],-1)
    v0=kab(0,1);v1=kab(-1.15,1) if np.linalg.norm(kab(1.,0)[60,80])<np.linalg.norm(kab(0,0)[60,80]) else kab(1.15,1);mi=et('ic','#f6b48c','#e08a72','#fff0dc',.5,.28,ic=.10,lek=.3,dam='#c0604c',dol=.35,dkal=.02,tb=.2,to=1.2);md=et('dis','#e0906c','#b8604e','#ffd8bc',.5,.34,ic=.06,lek=.3,tb=.3,to=.9);mk=et('kes','#ffd6ae','#f0a884','#fff2de',.4,.4,ic=.10,lek=.8,tb=.2,to=3);q=izgara(nr,na);G=[ob(mesh('i',v0.reshape(-1,3),q,mi)),ob(mesh('d',v1.reshape(-1,3),q[:,::-1].copy(),md))];KV=[v0.reshape(-1,3),v1.reshape(-1,3)]
    w=np.linspace(0,1,7)
    for j in(0,-1):x=v0[:,j][:,None]*(1-w)[None,:,None]+v1[:,j][:,None]*w[None,:,None]+np.stack([0*w,-.35*np.sin(w*math.pi),0*w],-1)[None];G.append(ob(mesh('k',x.reshape(-1,3),izgara(nr,7),mk)));KV.append(x.reshape(-1,3))
    su=damla('su',SU,.30);sa=damla('ure',SARI,.32);sk=damla('sek','#ff9ae0',.28);tz=tuz(.27);ps=[]
    for i in range(420):e=rng.normal(0,1,3);e[1]=-abs(e[1])*.6 if i%3 else e[1];e/=np.linalg.norm(e);ps.append((ob((su,su,su,sa,sk,tz)[i%6]),e,rng.random(),rng.uniform(.8,1.2),rng.uniform(0,6.28),1.9*rng.random()**.5))
    def kare(u,t):
        g=ss(.0,.30,u)
        for o,v in zip(G,KV):
            k=np.clip((g*1.25-(v[:,2]*-1+11)/48*.25),0,1)[:,None];x=v.copy();x[:,2]=v[:,2]-26*(1-g);sc=1-.55*(1-g);x[:,:2]*=sc;upd(o,x)
        for i,(o,e,f_,h,ph,r0) in enumerate(ps):
            q=(f_+t*.34*h)%1
            if q<.35:p=e*lerp(7.6,9.9,q/.35)
            elif q<.62:w=(q-.35)/.27;a_=math.acos(e[2]);a1=lerp(a_,math.pi-.18,w);xy=e[:2]/max(1e-3,np.linalg.norm(e[:2]));p=np.r_[xy*9.7*math.sin(a1),9.7*math.cos(a1)-1.2*w]
            else:w=(q-.62)/.38;xy=e[:2]/max(1e-3,np.linalg.norm(e[:2]));p=np.r_[xy*lerp(1.7,r0,min(1,w*3)),lerp(-10.7,-34,w)]
            o.location=Vector(p);o.rotation_euler=(t+i,i,0);o.scale=(ss(.28,.40,u)*min(1,q*8)*1.15+1e-3,)*3
        d=lerp(44,60,ss(0,.6,u));a=lerp(-.30,.22,u);bak((d*math.sin(a),-d*math.cos(a),lerp(8,2,u)),(0,0,lerp(1.,-5.5,ss(0,.6,u))));anc('kase',(9.6,-1.,-5.4))
    return kare
def k6():
    """yarik tup: firca kenar uzar, iyi olanlar yandaki damarlara doner"""
    lens(38);fon();isik(1.15,.95);nz,na=360,150;z=np.linspace(-30,30,nz);an=np.linspace(-.04*math.pi,1.04*math.pi,na);R_=6.3;mx_=lambda z_:2.6*np.sin(z_*.105)
    def kab(r,p=0):b=np.stack([np.outer(r+0*z,np.cos(an))+mx_(z)[:,None],np.outer(r+0*z,np.sin(an)),np.repeat(z[:,None],na,1)],-1);return b
    b=kab(R_);nn=np.stack([-np.repeat(np.cos(an)[None],nz,0),-np.repeat(np.sin(an)[None],nz,0),0*b[...,0]],-1)
    th=rng.uniform(-.05*math.pi,1.05*math.pi,900);zz=rng.uniform(-31,31,900);sd=np.stack([R_*np.cos(th)+mx_(zz),R_*np.sin(th),zz],-1);k_=sec(330,((-.05*math.pi*R_,1.05*math.pi*R_),(-31,31)),1.75);th=k_[:,0]/R_;sd=np.stack([R_*np.cos(th)+mx_(k_[:,1]),R_*np.sin(th),k_[:,1]],-1)
    dq,_=cKDTree(sd).query(b.reshape(-1,3),k=2);e=np.clip((dq[:,1]-dq[:,0])/1.1,0,1);vi=b+nn*(1.0*np.sqrt(e)-.3).reshape(nz,na,1);vo=kab(R_+1.7);mi=et('huc','#f2a07e','#dc6e60','#ffe6d0',.5,.26,ic=.09,lek=.25,tb=.15,to=1.6);md=et('dis','#d8866a','#a8524a','#ffd0b4',.5,.36,ic=.05,lek=.3,tb=.3,to=.9);mk=et('kes','#ffd2a8','#ee9c7c','#fff0dc',.4,.4,ic=.10,lek=.8,tb=.2,to=2.4);q=izgara(nz,na)
    ob(mesh('i',vi.reshape(-1,3),q,mi));ob(mesh('d',vo.reshape(-1,3),q[:,::-1].copy(),md));w=np.linspace(0,1,8);KS=[]
    for j in(0,-1):x=vi[:,j][:,None]*(1-w)[None,:,None]+vo[:,j][:,None]*w[None,:,None]+np.stack([0*w,-.5*np.sin(w*math.pi),0*w],-1)[None];ob(mesh('k',x.reshape(-1,3),izgara(nz,8),mk))
    # firca
    i=rng.choice(nz*na,15000);i=i[(e[i]>.25)];P_=vi.reshape(-1,3)[i];N_=nn.reshape(-1,3)[i]+rng.normal(0,.10,(len(i),3));N_/=np.linalg.norm(N_,axis=1)[:,None];o,ay=tarla(P_-N_*.05,N_,1.15,et('fir','#ffc49a','#f09078','#fff4e4',.8,.25,ic=.12,lek=.5,tb=.1,to=3),7,7)
    # yan damarlar
    ma=AT()
    for s in(-1,1):zz=np.linspace(-31,31,200);tup(np.c_[mx_(zz)+s*(R_+3.35)+.35*np.sin(zz*.4+s),-.9+.4*np.sin(zz*.3),zz],1.45+.08*np.sin(zz*.7),ma,18)
    me=[(damla('sek','#ff9ae0',.34),1),(damla('su',SU,.34),1),(tuz(.34),1),(damla('su',SU,.34),1),(damla('ure',SARI,.36),0)];ps=[]
    for i in range(330):m_,iyi=me[i%5];ps.append((ob(m_),iyi,rng.uniform(-1,1),rng.uniform(-3.0,1.5),rng.random(),rng.uniform(.15,.75),1 if rng.random()>.5 else -1,rng.uniform(0,6.28)))
    def kare(u,t):
        g=np.clip((u-.10-(30-P_[:,2])/60*.18)/.16,0,1);ay(np.maximum(g*g*(3-2*g),.001),t*1.3,.14);ac=ss(.38,.50,u)
        for i,(o,iyi,x,y,f_,cik,s,ph) in enumerate(ps):
            q=(f_+t*.13)%1;zz=lerp(24,-26,q);px=x*3.8;py=y;sc=1.
            if iyi:
                k=ss(cik,cik+.16,q)*ac;px=lerp(px,s*(R_+3.2),k);py=lerp(py,-2.3-1.3*math.sin(k*math.pi),k);sc=1-ss(cik+.15,cik+.22,q)*ac
            o.location=(px+mx_(zz)+.3*math.sin(t*1.2+ph),py,zz+.3*math.cos(t+ph));o.rotation_euler=(t+i,i,t*.6);o.scale=(sc*min(1,q*10,(1-q)*10)+1e-3,)*3
        z=ss(.05,.9,u);d=lerp(40,46,z);a=lerp(-.22,.16,u);h=lerp(8,-3,u);bak((d*math.sin(a),-d*math.cos(a),h+6),(0,0,h));anc('fir',(mx_(-2)+3.2,1.5,-4));anc('dam',(mx_(3)+R_+3.4,-2.2,3))
    return kare
def k7():
    """Henle kulpu: tuzlu dokuda derin U, su disari cekilir"""
    lens(36);fon();isik(1.6,.9);nx,nz=200,330;xs,zs=np.meshgrid(np.linspace(-15,15,nx),np.linspace(-26,26,nz),indexing='ij');p=np.c_[xs.ravel(),0*xs.ravel()+4.2,zs.ravel()];h=gur(p,.30,.8)+gur(p,.9,.22);p[:,1]+=h;ob(mesh('doku',p,izgara(nx,nz)[:,::-1].copy(),et('doku','#e2706a','#b03c50','#ffc0b0',.4,.36,ic=.06,lek=.22,dam='#8a1a30',dol=.22,dkal=.022,tb=.3,to=.9)))
    P0=egri([(-4.6,0,30),(-4.6,0,16),(-4.4,0,2),(-4.3,0,-11),(-3.2,0,-17.6),(0,0,-20.4),(3.2,0,-17.6),(4.3,0,-11),(4.4,0,2),(4.6,0,16),(4.6,0,30)],320);s=np.linspace(0,1,320);r=np.where(s<.5,lerp(1.95,1.35,ss_(s,.05,.35)),lerp(1.35,2.05,ss_(s,.62,.8)))
    tb=tup(P0,r,mat('tb','#ffd9a0','#fff2d8',.95,.18,ic=.12,camsi=True,alfa=.22),20)
    me=[];tz=tuz(.29);TZ=[]
    for i in range(560):
        zz=26-52*rng.random()**.52;x=rng.uniform(-14,14);TZ.append((ob(tz),np.array([x,rng.uniform(1.6,3.6) if abs(abs(x)-4.4)<2.6 and zz>-19 else rng.uniform(-2,3.4),zz]),rng.uniform(0,6.28,3),rng.random()))
    ok=[not(np.min(np.linalg.norm((P0-x)[:,[0,2]],axis=1))<2.7 and x[1]<1.5) for _,x,_,_ in TZ]
    for k,q in zip(ok,TZ):
        if not k:bpy.data.objects.remove(q[0])
    TZ=[q for k,q in zip(ok,TZ) if k]
    su=damla('su',SU,.38);sa=damla('ure',SARI,.38);IC=[(ob(sa),i/46,rng.normal(0,.55,3)) for i in range(46)];SUI=[(ob(su),rng.random(),rng.normal(0,.6,3),rng.uniform(.06,.44),rng.choice([-1,1]),rng.uniform(4,8)) for _ in range(230)]
    def kare(u,t):
        tb.data.bevel_factor_end=max(.004,ss(-.07,.34,u));gt=lambda f_:ss(.36+.18*f_,.48+.18*f_,u);ac=ss(.52,.66,u)
        for o,x,f_,g in TZ:o.location=Vector(x+.15*np.sin(t+f_));o.rotation_euler=f_+t*.3;o.scale=(gt(1-(x[2]+26)/52*.9)*(.8+.5*g)*lerp(1.15,.7,(x[2]+26)/52)+1e-3,)*3
        b=ss(.10,.40,u)
        for i,(o,f_,j) in enumerate(IC):q=(f_+t*.09)%1;o.location=Vector(yol(P0,q)+j);o.scale=(b*float(q<ss(-.07,.34,u)*1.0)*1.05+1e-3,)*3
        for i,(o,f_,j,cik,yn,uz_) in enumerate(SUI):
            q=(f_+t*.13)%1;y0=yol(P0,q)+j;k=ss(cik,cik+.13,q)*ac;y1=y0+np.array([yn*uz_ if yn<0 else uz_*.55,-1.6*math.sin(k*math.pi)-.8*k,-1.]);o.location=Vector(y0*(1-k)+y1*k);sc=1-ss(cik+.15,cik+.22,q)*ac;o.scale=(b*sc*float(q<ss(-.07,.34,u))+1e-3,)*3
        z=ss(0,.5,u);d=lerp(50,66,z);a=lerp(-.16,.14,u);h=lerp(6,-3.2,z);bak((d*math.sin(a),-d*math.cos(a),h+3),(0,0,h));anc('tuz',(9.5,-1,-13));anc('kulp',(-4.4,-1.6,8))
    return kare
def ss_(x,a,b):q=np.clip((x-a)/(b-a),0,1);return q*q*(3-2*q)
def nefron(ns=8,k=1.):
    """tek nefron: yumak+kase, kivrimli tup, kulp, birlesik mesh (z asagi mm benzeri birim)"""
    g=np.random.default_rng(3);p=[(0,0,0),(0,0,-1.3)]
    for i in range(9):a=i*1.9;p.append((1.0+.95*math.cos(a)*(1-.03*i),.75*math.sin(a),-1.5-.18*i+.35*math.sin(i*2.6)))
    p+=[(1.3,0,-3.8),(1.2,0,-7),(1.3,0,-12.4),(1.75,0,-13.6),(2.2,0,-12.4),(2.3,0,-7),(2.4,0,-3.4)]
    for i in range(6):a=i*2.1;p.append((2.9+.7*math.cos(a),.6*math.sin(a),-1.9+.16*i))
    p+=[(4.2,0,-1.2),(4.5,0,-4),(4.5,0,-15)];return egri(p,420)
def k8():
    """bir nefron; sonra bobrek kesitinde binlerce"""
    lens(36);fon();isik(1.5,.95);P0=nefron();s=np.linspace(0,1,len(P0));r=np.where(s<.42,.34,np.where(s<.66,.17,.30));mt=et('tup','#f8c28e','#e08e70','#fff2de',.7,.26,ic=.12,lek=.6,tb=.1,to=2);my=et('yum','#f0454a','#b81a30','#ffb8a6',.6,.24,ic=.14,lek=1.2,tb=.2,to=4,coat=1)
    N0=[tup(P0,r,mt,12)]+[tup(p*.125+[0,0,.55],.125,my,8) for p in yumak()];kv,kf=kure(1.38,4);N0.append(ob(mesh('kas',kv+[0,0,.45],kf,mat('kas','#ffd6ae','#fff2de',.9,.2,ic=.05,camsi=True,alfa=.10))));N0+=[tup(egri([(-3.2,.4,3.6),(-1.6,.2,2.6),(-.1,0,1.55)],30),.24,AT(),10),tup(egri([(.12,0,1.55),(1.2,.2,2.7),(2.6,.4,3.6)],30),.17,TO(),10)]
    kok=bpy.data.objects.new('kok',None);S.collection.objects.link(kok)
    for o in N0:o.parent=kok
    # bobrek kesiti: duz yuz y=0, kabuk, piramitler
    BK=46.;v,f=bobrek(1,pur=.5);v=v*BK/5.6;arka=v.copy();arka[:,1]=np.maximum(arka[:,1],0);mb=bob_mat();ob(mesh('ark',arka,f,mb),(0,.6,0))
    q=v.reshape(150,150,3);kon=np.r_[q[:,0],q[::-1,75]][:, [0,2]];mer=np.array([2.,0]);ka=np.linspace(0,1,60);dz=(mer[None,None]+(kon-mer)[None]*ka[:,None,None]);nk=len(kon);uz=np.arctan2(kon[:,1]-mer[1],kon[:,0]-mer[0])
    # yuz rengi: kabuk acik, medulla koyu piramit
    yv=np.c_[dz[...,0].ravel(),0*dz[...,0].ravel(),dz[...,1].ravel()];kk=np.repeat(ka,nk);aa=np.tile(uz,60);pir=np.clip(.5+.9*np.cos(aa*7),0,1);med=ss_(kk,.30,.36)*(1-ss_(kk,.68,.72))*ss_(pir,.2,.5);pel=1-ss_(kk,.22,.30);c1,c2,c3=[np.array(linlin(h)) for h in('#e0705c','#8e2436','#f4c08e')];col=c1*(1-med[:,None])+c2*med[:,None];col=col*(1-pel[:,None])+c3*pel[:,None];yv[:,1]+=gur(yv,.12,.7)+.8*med-.5;ob(mesh('yuz',yv,izgara(60,nk,True),mat('yuz','#ffffff','#ffc8b0',.35,.32,ic=.08,attr=True,tane=.3,tolc=.8),col=col))
    # orneklenmis basit nefronlar
    st=slice(None,None,5);Q=P0[st];Rq=r[st];n=len(Q);TT=np.gradient(Q,axis=0);TT/=np.linalg.norm(TT,axis=1)[:,None];X,Y=cerceve(TT);c5=np.linspace(0,2*math.pi,5,endpoint=False);tv=(Q[:,None]+1.35*Rq[:,None,None]*(np.cos(c5)[None,:,None]*X[:,None]+np.sin(c5)[None,:,None]*Y[:,None])).reshape(-1,3);m1=mesh('ntup',tv,izgara(n,5,True),mt);kv2,kf2=kure(1.05,2);m2=mesh('nyum',kv2+[0,0,.45],kf2,my);OR=[]
    for i in range(1500):
        a_=rng.uniform(-math.pi,math.pi);
        if abs(a_)>2.45:continue
        kn=kon[int(np.argmin(np.abs(uz-a_)))];d_=kn-mer;L_=np.linalg.norm(d_);d_/=L_;w=rng.uniform(.76,.955);pz=mer+(kn-mer)*w;if_=rng.uniform(1.05,1.5)
        E_=Euler((0,math.atan2(d_[0],d_[1]),0));o1=ob(m1,(pz[0],-1.0-rng.uniform(0,1.6),pz[1]),E_);o2=ob(m2,o1.location,E_);OR.append((o1,o2,if_*(L_/46.)**.5,np.hypot(pz[0]-10,pz[1]-34)))
    kc=kon[int(np.argmin(np.abs(uz-math.atan2(37,16))))];kc=mer+(kc-mer)*.86;kok.location=(kc[0],-4.2,kc[1]);dm=max(x[3] for x in OR)
    def kare(u,t):
        for i,o in enumerate(N0):
            if o.type=='CURVE' and i==0:o.data.bevel_factor_end=max(.01,ss(-.05,.22,u))
        g=ss(.36,.86,u)*1.12
        for o1,o2,k,d_ in OR:e=ss(d_/dm-.02,d_/dm+.10,g);o1.scale=o2.scale=(k*e+1e-3,)*3;o1.hide_render=o2.hide_render=bool(e<=0)
        kok.rotation_euler=(0,.40,0);z=ss(.24,.90,u);d=math.exp(lerp(math.log(40),math.log(176),z));a=lerp(-.35,.08,u);hd=lerp(np.array([kc[0]-2.6,-4,kc[1]-5.6]),np.array([-1.,0,-4]),ss(.34,.86,u));bak((hd[0]+d*math.sin(a),hd[1]-d*math.cos(a),hd[2]+d*.05),hd);anc('nef',(kc[0]-1.5,-5.4,kc[1]-4))
    return kare
def k9():
    """180 L su kupu + insan; %99 geri doner, 1,8 L kalir"""
    lens(34);fon(220);
    for p,g,b,c in(((-4,-6,6),330,3,(1,.95,.9)),((5,1,4),260,3,(1,.6,.52)),((0,5,4),300,4,(1,.72,.62))):alan(p,(0,0,.9),g,b,c)
    ix=-.37;ins=ob(mesh('insan',V['iv'],V['if'],mat('insan','#1b3a63','#9fd0ff',1.0,.4,ic=.03,camsi=True,alfa=.30)),(ix,0,0),(0,0,.12));mb=et('bobk','#ff6a54','#d23a3c','#ffd0b8',.7,.3,ic=.6,lek=9,tb=.2,to=20)
    for y in(-1,1):v,f=bobrek(y,80,80);o=ob(mesh('b',v*.0118,f,mb),(y*.062,.01,1.08+.008*y));o.parent=ins
    for y in(-1,1):o=tup(egri([(y*.05,.01,1.06),(y*.035,0,1.0),(y*.012,-.02,.93)],20),.004,mat('u',SARI,'#fff0c0',.5,.3,ic=.8),8);o.parent=ins
    a_=.5646;cx=.34;ms=mat('su','#2fb8f0','#c8f6ff',.9,.08,ic=.38,camsi=True,alfa=.42);mc=mat('cam','#dff4ff','#ffffff',.9,.1,ic=.05,camsi=True,alfa=.03);n=46
    gx,gy=np.meshgrid(np.linspace(-.5,.5,n),np.linspace(-.5,.5,n),indexing='ij');ust=ob(mesh('ust',np.c_[gx.ravel(),gy.ravel(),0*gx.ravel()]*a_,izgara(n,n)[:,::-1].copy(),mat('ust','#7fe0ff','#e8fdff',.7,.08,ic=.45,camsi=True,alfa=.55)),(cx,0,0));h=a_/2;kv=np.array([(x*h,y*h,z) for z in(0,1) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]);kf=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0)];su=ob(mesh('su',kv,kf,ms,False),(cx,0,.005));H2=a_+.05;kc=kv*[1.03,1.03,H2];ob(mesh('cam',kc,kf[:4],mc,False),(cx,0,0))
    me=mat('kenr','#ffffff','#ffffff',.4,.3,ic=.7)
    for i,j in((4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7),(0,1),(1,2),(2,3),(3,0)):tup(np.array([kc[i],kc[j]])+[cx,0,0],.0042,me,6)
    b=.1216;kb=kv/h*b/2;kb=ob(mesh('sari',kb*[1,1,1],kf+[(4,5,6,7)],mat('sar',SARI,'#fff4c8',.8,.1,ic=.75),False),(cx,-.52,.004))
    zem=ob(mesh('zem',[(-3,-3,-.003),(3,-3,-.003),(3,3,-.003),(-3,3,-.003)],[(0,1,2,3)],mat('zem','#3a0610',None,.0,.6,ic=.25,spec=.12)))
    dm=damla('dm',SU,.012,.9);ps=[(ob(dm),rng.random(),rng.normal(0,.020,3),rng.uniform(0,6.28)) for _ in range(170)];A0=egri([(ix,-.05,1.09),(ix+.25,-.12,1.30),(cx-.12,-.10,1.12),(cx,0,.60)],60)
    def kare(u,t):
        dl=ss(.02,.36,u);bo=ss(.45,.66,u);l=max(.004,a_*(dl-1.0*bo));su.scale=(1,1,l);ust.location=(cx,0,.005+l);ust.hide_render=su.hide_render=bool(l<.006);w=.006*np.sin(gx*14+t*5)*np.cos(gy*11+t*4);upd(ust,np.c_[gx.ravel()*a_,gy.ravel()*a_,w.ravel()]);kk=ss(.67,.77,u);kb.scale=(kk+1e-3,kk+1e-3,a_*kk+1e-3)
        ak=float(ss(.0,.05,u)*(1-ss(.34,.39,u)));ge=float(ss(.43,.48,u)*(1-ss(.64,.69,u)))
        for i,(o,f_,j,ph) in enumerate(ps):
            q=(f_+t*.75)%1;q2=q if ak>0 else 1-q;p=yol(A0,q2)
            if q2>.985:p=p+np.array([0,0,0])
            o.location=Vector(p+j*(1+.5*math.sin(ph+t*3)));o.scale=(max(ak,ge)*min(1,q*8,(1-q)*8)+1e-3,)*3
        z=ss(.70,1,u);d=lerp(4.45,3.9,z);a=lerp(-.20,.16,u);hd=lerp(np.array([-.04,0,.86]),np.array([-.02,0,.74]),z);bak((hd[0]+d*math.sin(a),-d*math.cos(a),hd[2]+.35),hd);anc('sar',(cx+.07,-.58,.10));anc('kup',(cx+a_/2,-a_/2,.45))
    return kare
def _gizle(ad):
    # sifira yakin olcekli nesneler gurultu gidericide iz birakiyor: gizle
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
_KUR={'k%d'%i:globals()['k%d'%i] for i in range(1,10)}
for _i in _KUR:globals()[_i]=_gizle(_i)
exec(_t)
