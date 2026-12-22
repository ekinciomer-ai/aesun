"""Bolum 3: akciger kur. Motor sahne.py + sahne2.py yardimcilari. ayni arguman duzeni"""
import os
_d=os.path.dirname(os.path.abspath(__file__));_q=open(os.path.join(_d,'sahne2.py')).read()
exec(_q.split('def b1():')[0])
exec('def parmak'+_q.split('def parmak')[1].split('def b4():')[0])
exec('def hucreli'+_q.split('def hucreli')[1].split('def b5():')[0])
from scipy.spatial import cKDTree
# --- akciger bicimi (cm). yan=+1 goruntude sag (kalp centigi olan sol akciger) ---
H=22.
def kesit(yan,z,a):
    """yukseklik orani z, aci a -> eksene gore x,y yaricaplari; cos(a)>0 dis yan"""
    p=np.clip(1-z**2.5,0,1)**.55*(.90+.10*np.sin(np.clip(z*2.2,0,1)*math.pi/2));ca,sa=np.cos(a),np.sin(a)
    ax=np.where(ca>0,5.7,3.0);ay=6.4;n=2.35;r=(np.abs(ca/ax)**n+np.abs(sa/ay)**n)**(-1/n)
    if yan>0:r=r*(1-.42*np.exp(-((z-.26)/.20)**2)*np.exp(-((a-math.pi*1.20)/.55)**2))
    return r*p
def eks(yan,z):return yan*(5.35-1.5*z**2)
def taban(a):return -2.4*np.clip(np.cos(a),0,1)-.9*np.sin(a)
def akc(yan,nb=26,nz=150,na=150,fis=1.,pur=1.):
    a=np.linspace(0,2*math.pi,na,endpoint=False);V_=[]
    for s in np.linspace(.02,1,nb,endpoint=False):
        r=kesit(yan,0.,a)*s;V_.append(np.stack([eks(yan,0)+yan*r*np.cos(a),r*np.sin(a),taban(a)*s**3+4.6*(1-s*s)**1.0],-1))
    for z in np.linspace(0,.9995,nz)**.92:
        r=kesit(yan,z,a);V_.append(np.stack([eks(yan,z)+yan*r*np.cos(a),r*np.sin(a),taban(a)*(1-z)**2+H*z],-1))
    v=np.array(V_);m=v.reshape(-1,3);c=np.array([yan*5.,0,9.]);d=(m-c);d/=np.linalg.norm(d,axis=1)[:,None]
    f=izgara(len(v),na,True)
    if yan<0:f=f[:,::-1].copy()
    dz=np.zeros(len(m))
    if fis:
        for (no,k) in ((np.array([0,.62,.78]),9.4),)+(((np.array([0,.05,1.]),12.2),) if yan<0 else ()):
            e=m@no-k+.35*np.sin(m[:,0]*.9+m[:,1]*.5);on=np.ones(len(m)) if abs(no[1])>.3 else (m[:,1]<1.5);dz-=fis*.75*np.exp(-(e/.30)**2)*on
    dz+=pur*(gur(m,.35,.28)+gur(m,1.1,.09));return m+d*dz[:,None],f
def icte(yan,p,k=.86):
    z=np.clip(p[:,2]/H,0,1);x=yan*(p[:,0]-eks(yan,z));a=np.arctan2(p[:,1],x);r=np.hypot(x,p[:,1]);tb=taban(a)*(1-z)**2;ri=kesit(yan,z,a)
    return (r<k*ri)&(p[:,2]>4.6*(1-np.clip(r/np.maximum(ri,1e-3),0,1)**2)+.8)&(p[:,2]<H*.97)
# --- hava yolu agaci: hacmi boler ---
CAR=np.array([0,1.0,15.2])
def agac_kur(nokta=2300,durak=3,mx=13):
    seg=[]
    def bol_(p0,pts,g,yon,no,r):
        c=pts.mean(0);d=c-p0;L_=np.linalg.norm(d);k=.47 if g>1 else .40;p1=p0+d*k
        seg.append((p0,p1,g,r))
        if len(pts)<=durak or g>=mx or L_<.25:return
        yon=d/L_;q=pts-c;q=q-np.outer(q@yon,yon);w,vv=np.linalg.eigh(q.T@q);n=vv[:,-1]
        if g>3:n=n*.75+np.cross(yon,no)*.5
        s=(pts-c)@n
        for a in(s>=np.median(s),s<np.median(s)):
            if a.sum():bol_(p1,pts[a],g+1,yon,n,r*.80*rng.uniform(.94,1.05))
    for y in(-1,1):
        p=np.c_[rng.uniform(-14,14,60000),rng.uniform(-7,7,60000),rng.uniform(-3,H,60000)];p=p[np.sign(p[:,0])==y];p=p[icte(y,p)][:nokta];h=np.array([y*2.9,.8,12.0]);seg.append((CAR,h,1,.68));q=p
        s=q[:,2]-11-.25*q[:,1]
        for a in(s>=np.median(s),s<np.median(s)):bol_(h,q[a],2,None,np.array([0,1.,0]),.52)
    return seg
def dallar(seg,m,ns=8,rmin=.045):
    """tek mesh; ayar(g): her dalin buyume orani"""
    A_=np.array([s[0] for s in seg]);B_=np.array([s[1] for s in seg]);G=np.array([s[2] for s in seg]);R_=np.maximum(np.array([s[3] for s in seg]),rmin);D_=B_-A_;Ln=np.linalg.norm(D_,axis=1);T_=D_/Ln[:,None];X,Y=cerceve(T_)
    st=[(0,0,1),(.33,0,.93),(.7,0,.92),(1,0,1),(1,.55,.83),(1,.88,.47),(1,1.0,.05)];an=np.linspace(0,2*math.pi,ns,endpoint=False);n=len(seg);nr=len(st)
    F=(izgara(nr,ns,True)[None]+np.arange(n)[:,None,None]*nr*ns).reshape(-1,4);o=ob(mesh('dal',np.zeros((n*nr*ns,3)),F,m));c_,s_=np.cos(an),np.sin(an)
    def ayar(g):
        g=np.broadcast_to(g,(n,));V_=np.zeros((n,nr,ns,3));k=np.clip(g*5,0,1)
        for i,(s,e,w) in enumerate(st):
            c=A_+D_*(s*g)[:,None]+T_*(e*R_*k)[:,None];rr=(R_*w*k)[:,None,None];V_[:,i]=c[:,None]+rr*(c_[None,:,None]*X[:,None]+s_[None,:,None]*Y[:,None])
        upd(o,V_.reshape(-1,3))
    return o,ayar,G,B_
def trakea(m,z1=27.,r=.98):
    zz=np.linspace(z1,CAR[2]-.2,190);rr=r*(1+.085*np.sin((zz-z1)*2*math.pi/.95));return tup(np.c_[0*zz,1.0+0*zz,zz],rr,m,18)
def dis_mat(alfa=1,camsi=False):
    if camsi:return mat('zar','#e88a90','#ffc4bc',.75,.3,ic=.03,camsi=True,alfa=alfa)
    return et('akc','#f29a94','#d25f6c','#ffd6cc',.55,.33,ic=.07,lek=.22,dam='#a02438',dol=.42,dkal=.03,tb=.3,to=1.3)
O2='#5fe3ff'
def o2mat():return mat('o2',O2,'#e8fdff',.9,.25,ic=.9)
def o2mesh(r):
    v,f=kure(r,2);return mesh('o2',np.r_[v+[r*.62,0,0],v-[r*.62,0,0]],np.r_[f,f+len(v)],o2mat())
def a1():
    """iki balon siser"""
    lens(34);fon();isik(1.55,.85);m=et('balon','#f4908c','#dc606a','#ffd8ce',.65,.22,ic=.08,lek=.10,dam='#b8324a',dol=.16,dkal=.025,tb=.12,to=.5,coat=1);bo=[]
    for y in(-1,1):v,f=akc(y,fis=0,pur=.5);bo.append((y,v,ob(mesh('b',v,f,m))))
    mt=et('tr','#f6c8b4','#e09a8a','#fff0e4',.5,.35,ic=.08,lek=.5,tb=.2,to=2);trakea(mt)
    for y in(-1,1):q=np.linspace(0,1,40);tup(np.c_[y*3.6*q,1-.2*q,CAR[2]-3.8*q**1.2],.72*(1+.07*np.sin(q*36)),mt,14)
    ho=o2mesh(.17);ps=[(ob(ho),rng.random(),rng.uniform(0,6.28),rng.uniform(.1,.6)) for _ in range(46)]
    def kare(u,t):
        g=ss(.02,.74,u);k=.20+.80*g+.018*math.sin(t*3.2)*g
        for y,v,o in bo:
            h=np.array([y*3.4,.8,11.6]);w=v-h;yk=1-.22*(1-g)*np.sin(w[:,2]*.8+y)*np.cos(w[:,1]*.9);upd(o,h+w*k*[1,1,1.0]*yk[:,None])
        for i,(o,f_,a,r) in enumerate(ps):q=(f_+t*.55)%1;o.location=(r*math.cos(a)*(1+2*(1-q)),1.0-1.5*(1-q)+r*math.sin(a),lerp(36,26.4,q));o.rotation_euler=(t+i,i,t*.6);o.scale=(min(1,q*6,(1-q)*8)*(1-ss(.70,.82,u))+1e-3,)*3
        d=lerp(56,66,ss(0,.8,u));a=lerp(-.38,.16,u);bak((d*math.sin(a),-d*math.cos(a),lerp(17,14,u)),(0,0,lerp(15.5,12.8,ss(0,.8,u))));anc('bal',(7,-6,9))
    return kare
def a2():
    """duz torba kesiti: oksijen ortada dolasir, cok azi duvardan gecer"""
    lens(36);fon();isik(1.5,.95);nr,na=230,170;s=np.linspace(0,1,nr);an=np.linspace(math.pi*-.04,math.pi*1.04,na);th=np.pi*(1-s*.93)
    R0_=12.5;zz=-R0_*1.18*np.cos(np.pi*(1-s*.93))*-1;rr=R0_*np.sin(th)**.92;zz=R0_*1.18*np.cos(th)
    k=ss;bo=np.array([max(0,(x-.86)/.14) for x in s]);rr=np.where(s>.80,np.maximum(rr,2.3+.3*np.sin(s*160)),rr);zz=zz+bo*5.5
    def kab(dr,p):
        r_=rr+dr;b=np.stack([np.outer(r_,np.cos(an)),np.outer(r_,np.sin(an))*.8,np.repeat((zz+np.where(s<.5,-dr*np.cos(th)*-1,0))[:,None],na,1)],-1);g=gur(b.reshape(-1,3),.18,.45*p).reshape(nr,na,1)+gur(b.reshape(-1,3)+7,.55,.16*p).reshape(nr,na,1);return b+g*b/np.linalg.norm(b,axis=-1)[...,None]
    vi,vo=kab(0,.5),kab(1.25,1.);mi=et('ic','#f28a86','#d9565f','#ffd2c4',.45,.28,ic=.10,lek=.14,dam='#a8203a',dol=.17,dkal=.03,tb=.22,to=.9);md=et('dis','#d8545f','#a83044','#ffb0a4',.5,.36,ic=.05,lek=.2,dam='#74102a',dol=.14,dkal=.05,tb=.35,to=.8);mk=et('kes','#ffb894','#ea7a70','#ffe0cc',.35,.4,ic=.08,lek=.7,tb=.3,to=3)
    q=izgara(nr,na);ob(mesh('i',vi.reshape(-1,3),q,mi));ob(mesh('d',vo.reshape(-1,3),q[:,::-1].copy(),md))
    for j in(0,-1):
        w=np.linspace(0,1,7);K_=vi[:,j][:,None]*(1-w)[None,:,None]+vo[:,j][:,None]*w[None,:,None]+np.stack([0*w,-.55*np.sin(w*math.pi),0*w],-1)[None];ob(mesh('k',K_.reshape(-1,3),izgara(nr,7),mk))
    # duvarin disinda birkac damar
    mv=et('dam','#e0303a','#a01428','#ffb0a0',.6,.28,ic=.12,lek=.4,tb=.1)
    for i in range(5):
        a=[-.02,.3,2.0,2.75,3.16][i];ii=np.linspace(12,int(nr*.8),90).astype(int);tup(np.stack([(rr[ii]+1.8)*np.cos(a+.10*np.sin(ii*.06+i)),(rr[ii]+1.8)*.8*np.sin(a+.1*np.sin(ii*.06+i))-(.6 if i in(0,4) else 0),zz[ii]],-1),.42+.08*np.sin(ii*.05),mv,12)
    ho=o2mesh(.30);ps=[]
    for i in range(150):
        r=9.8*rng.random()**.5;a=rng.uniform(0,6.28);b=rng.uniform(-10,10);ps.append((ob(ho),np.array([r*math.cos(a)*math.sqrt(max(.1,1-(b/14)**2)),r*math.sin(a)*.45,b]),rng.uniform(0,6.28,3)))
    gc=[(ob(ho),rng.random(),rng.uniform(-6,6),sg) for sg in(-1,1) for _ in range(5)]
    def kare(u,t):
        gi=ss(0,.22,u)
        for i,(o,p,f_) in enumerate(ps):
            o.location=Vector((p*[1,1,1]+1.1*np.sin(t*np.array([.9,.7,.8])+f_))*gi+np.array([p[0]*.14,p[1]*.2,16+(i%40)*.28])*(1-gi));o.rotation_euler=(t*(.4+(i%7)*.2)*(1-2*(i%2))+i,t*.5+i*1.7,i*2.3)
        for i,(o,f_,z,sg) in enumerate(gc):
            q=(f_+t*.22)%1;R_=np.interp(z,zz[:int(nr*.8)],rr[:int(nr*.8)]);o.location=(sg*lerp(R_-3.5,R_+2.0,q),-.9,z-1.5*q);o.scale=(min(1,q*6,(1-q)*6)*ss(.28,.4,u)*1.15+1e-3,)*3;o.rotation_euler=(t+i,i,0)
        d=lerp(58,50,u);a=lerp(-.22,.16,u);bak((d*math.sin(a),-d*math.cos(a),lerp(5,2,u)),(0,0,1.6));anc('duvar',(10.6,-1.0,-6.5));anc('o2',ps[3][0].location)
    return kare
def a3():
    """hava yolu agaci buyur"""
    lens(34);fon();isik(1.5,1.0);seg=agac_kur();print('dal',len(seg));m=et('agac','#f8cdb6','#e58d80','#fff2e6',.75,.32,ic=.13,lek=.35,tb=.12,to=1.2);o,ay,G,uc=dallar(seg,m);tr=trakea(m,28,.95);cm_=dis_mat(.05,True);ak=[]
    for y in(-1,1):v,f=akc(y,nz=110,na=110);ak.append(ob(mesh('z',v,f,cm_)))
    ho=o2mesh(.13);yol=[]
    cocuk={}
    for i,s in enumerate(seg):cocuk.setdefault(tuple(np.round(s[0],4)),[]).append(i)
    for _ in range(150):
        k=int(rng.integers(0,len(seg)));p=[np.array([0,1,27.]),CAR];key=tuple(np.round(CAR,4))
        while key in cocuk:
            i=cocuk[key][int(rng.integers(0,len(cocuk[key])))];p.append(seg[i][1]);key=tuple(np.round(seg[i][1],4))
        p=np.array(p);l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];yol.append((ob(ho),p,l/l[-1],rng.random(),rng.normal(0,.12,3)))
    def kare(u,t):
        gg=lerp(-.4,G.max()+1.,ss(.0,.86,u)**.85);ay(np.clip(gg-G+.4,0,1));tr.data.bevel_factor_end=1
        for i,(x,p,l,f_,j) in enumerate(yol):
            q=(f_+t*.20)%1;x.location=[np.interp(q,l,p[:,k])+j[k] for k in range(3)];x.location.y-=.55*(1-q)+.15;x.scale=(ss(.66,.82,u)*min(1,q*8,(1-q)*8)*1.1+1e-3,)*3
        z=ss(.0,.55,u);d=lerp(30,60,z);a=lerp(-.5,.30,u);hz_=lerp(15.5,12.2,z);bak((d*math.sin(a),-d*math.cos(a),hz_+3),(0,0,hz_));anc('dal',seg[0][1]);anc('uc',uc[np.argmin(np.linalg.norm(uc-np.array([9,-3,8]),axis=1))])
    return kare
# --- alveol salkimi (birim ~100 mikron) ---
def salkim(n=95,R_=4.6,r=1.18,seed=1):
    g=np.random.default_rng(seed);p=[];
    for i in range(n):
        th=math.acos(1-2*(i+.5)/n);ph=i*2.399963;q=np.array([math.sin(th)*math.cos(ph),math.sin(th)*math.sin(ph),math.cos(th)]);p.append(q*R_*(1+.10*g.normal())*np.array([1,1,1.18]))
    return np.array(p),r*g.uniform(.86,1.16,n)
def a4():
    """dal ucunda alveoller siser, sonra yuzlerce salkim"""
    lens(36);fon();isik(1.35,.9);gunes((.35,.8,-.55),1.5,(1,.86,.8),25);m=[et('al%d'%i,a,b,'#ffe2d8',.75,.20,ic=.09,lek=.35,tb=.12,to=1.4,coat=1,dam=None,sis=.0040,sis0=60) for i,(a,b) in enumerate((('#f79a94','#e8727a'),('#f7a89c','#ea8080'),('#f08c8e','#dc646e')))];v,f=kure(1,4);hm=[mesh('a',v*(1+gur(v+i*3,1.3,.05))[:,None],f,m[i]) for i in range(3)];mb=et('br','#f0a894','#d87870','#ffe6d8',.6,.32,ic=.09,lek=.4,tb=.2,to=1.6,sis=.0040,sis0=60)
    # ana dal: uc uca
    ana=[((0,0,0),1.0,1),((-7.6,1.5,-5.4),.86,2),((7.8,.6,-4.6),.90,3)];tb_=[]
    q=np.linspace(0,1,60)[:,None];kok=np.array([0,1.5,22.]);cat=np.array([0,1.,8.6])
    def eg(a,b,c):return (1-q)**2*a+2*q*(1-q)*b+q*q*c
    tb_.append(tup(np.r_[eg(kok,np.array([1.2,1.5,16]),cat),np.linspace(cat,[0,0,3.5],20)],np.r_[1.35+.09*np.sin(np.arange(60)*1.0),np.linspace(1.2,.9,20)],mb,16))
    for c,s,_ in ana[1:]:tb_.append(tup(eg(cat+[0,0,1.2],np.array([c[0]*.75,1.3,6.5]),np.array(c)+[0,0,3.0]),np.linspace(1.1,.75,60),mb,14))
    A_=[]
    for c,s,sd in ana:
        p,r=salkim(seed=sd)
        for i in range(len(p)):A_.append((ob(hm[i%3],rot=tuple(rng.uniform(0,6,3))),np.array(c)+p[i]*s,r[i]*s,np.array(c)+[0,0,4.8*s],rng.uniform(0,6.28)))
    od=np.array([np.linalg.norm(a[1]-a[3]) for a in A_]);od/=od.max()
    # uzak salkimlar: birlesik mesh
    bm=[]
    for k in range(3):
        p,r=salkim(80,seed=10+k);vv,ff=kure(1,3);n=len(p);V_=(vv[None]*r[:,None,None]+p[:,None]).reshape(-1,3);F=(ff[None]+np.arange(n)[:,None,None]*len(vv)).reshape(-1,3);bm.append(mesh('sk',V_,F,m[k]))
    uz=[]
    for x in np.arange(-66,67,10.6):
        for z in np.arange(-66,72,11.2):
            for y in(9,20):
                pz=np.array([x+(5.3 if y>9 else 0)+rng.normal(0,1.3),y+rng.normal(0,1.5),z+rng.normal(0,1.5)])
                if y<12 and abs(pz[0])<14 and -12<pz[2]<26:pz[1]=20
                o=ob(bm[int(rng.integers(0,3))],pz,tuple(rng.uniform(0,6,3)));uz.append((o,rng.uniform(.95,1.2),np.hypot(x,z)/95))
    def kare(u,t):
        for (o,p,r,k,f_),d_ in zip(A_,od):
            g=min(1.,max(0,(u-.03-d_*.26)/.14));g=1-(1-g)**3*math.cos(g*5);g=max(1e-3,g);o.location=Vector(k+(p-k)*(.35+.65*min(1,g)));o.scale=(r*g*(1+.035*math.sin(t*2.2+f_*.3)),)*3
        for o,s,d_ in uz:g=ss(.40+d_*.25,.52+d_*.25,u);o.hide_render=bool(g<=0);o.scale=(s*g+1e-3,)*3
        z=ss(.36,.96,u);d=lerp(38,118,z);a=lerp(.35,-.14,u);bak((d*math.sin(a),-d*math.cos(a),lerp(5,6,z)),(0,0,lerp(1.5,2.5,z)),dof=d-4,f=2.4);anc('al',(3.6,-3.4,2.0))
    return kare
def a5():
    """kilcal ag alveolleri sarar; O2 disari, kan maviden kirmiziya"""
    lens(36);fon();isik(1.2,.85);from scipy.spatial import SphericalVoronoi
    ms=mat('zar','#f6b0a8','#ffe4dc',.55,.18,ic=.05,camsi=True,alfa=.34);mo=et('arka','#d86a74','#a83c50','#ffb8ac',.6,.3,ic=.05,lek=.3,tb=.2,to=1.5,sis=.02,sis0=42);kv,kf=kure(1,5)
    top=[(np.array([0,0,1.]),6.6,1),(np.array([-9.4,3.2,-6.2]),5.2,2),(np.array([9.3,3.6,-5.4]),5.0,3),(np.array([8.6,3.8,8.6]),4.8,4),(np.array([-8.6,4.2,9.0]),5.0,5),(np.array([.4,5,-12.5]),5.0,6),(np.array([.8,6,14.2]),5.0,7)]
    for c,r,k in top:ob(mesh('al',kv*(1+gur(kv+k,1.1,.035))[:,None]*r,kf,ms),c)
    for i in range(34):
        c=np.array([rng.uniform(-30,30),rng.uniform(15,34),rng.uniform(-34,36)]);ob(mesh('ar',kv*rng.uniform(4.5,6.2),kf,mo),c)
    mav,kir=np.array(linlin('#3f58d6')),np.array(linlin('#f0282e'));KEN=[];renk_m=et('kil','#ffffff','#ffffff','#ffd0c8',.45,.24,ic=.16,lek=None,tb=.06) if False else mat('kil','#ffffff','#ffc8c0',.5,.24,ic=.22,attr=True);P0=[];P1=[];YOL=[]
    segs=[];sr=[]
    for c,r,k in top:
        g=np.random.default_rng(k);n=int(2.3*r*r);i=np.arange(n);th=np.arccos(1-2*(i+.5)/n);ph=i*2.399963;q=np.c_[np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)]+g.normal(0,.055,(n,3));q/=np.linalg.norm(q,axis=1)[:,None];sv=SphericalVoronoi(q);sv.sort_vertices_of_regions();ek=set()
        for rg in sv.regions:
            for a,b in zip(rg,rg[1:]+rg[:1]):ek.add((min(a,b),max(a,b)))
        kom={}
        for a,b in ek:
            A_,B_=sv.vertices[a],sv.vertices[b];kom.setdefault(a,[]).append(b);kom.setdefault(b,[]).append(a);w=np.linspace(0,1,6)[:,None];p=A_*(1-w)+B_*w;p/=np.linalg.norm(p,axis=1)[:,None]
            for j in range(5):segs.append((c+p[j]*r*1.045,c+p[j+1]*r*1.045,k,.27 if k==1 else .25));sr.append(segs[-1][3])
        YOL.append((c,r,sv.vertices,kom))
    o,ay,_,_=dallar(segs,renk_m,8,.1);print('kilcal',len(segs));mid=np.array([(s[0]+s[1])/2 for s in segs]);x_=np.clip((mid[:,0]+15)/30+.10*np.sin(mid[:,2]*.5),0,1);nv=len(o.data.vertices)//len(segs);at=o.data.color_attributes.new('Col','FLOAT_COLOR','POINT')
    # besleyen damarlar
    mV=et('ven','#4a5ce0','#2c3aa4','#c4ccff',.6,.26,ic=.14,lek=.4,tb=.1);mA=et('art','#f03038','#b8141f','#ffb8a8',.6,.26,ic=.14,lek=.4,tb=.1);q=np.linspace(0,1,70);BS=[tup(np.c_[-17+9.5*q+1.0*np.sin(q*6),-1.5+.5*np.sin(q*5)-1.2*q,-20+18*q**.9],lerp(1.3,.55,q),mV,16),tup(np.c_[6.6+11*q+.8*np.sin(q*6),-2.6+.5*np.sin(q*5)+1.5*q,3+18*q],lerp(.55,1.3,q),mA,16)]
    ho=o2mesh(.24);gz=[(ob(ho),rng.normal(0,1,3),rng.random(),rng.uniform(0,6.28,3)) for _ in range(130)]
    kd=[mesh('kh',rbc(12,24)[0]*.085,rbc(12,24)[1],mat('k%d'%i,h,PEM,.6,.3,ic=.25)) for i,h in enumerate(('#3d4fc8','#ff2a30'))];ky=[]
    c,r,vs,kom=YOL[0]
    for i in range(70):
        a=int(rng.integers(0,len(vs)));p=[a];on=-1
        for _ in range(16):
            s=[b for b in kom[p[-1]] if b!=on] or kom[p[-1]];s=sorted(s,key=lambda b:-vs[b][0]+rng.normal(0,.35));on=p[-1];p.append(s[0])
        ky.append((ob(kd[0]),p,rng.random()*16))
    bas=np.clip((x_*.62+.0)+rng.uniform(0,.05,len(segs)),0,1)
    def kare(u,t):
        g=np.clip((u-.05-bas*.42)/.07,0,1);ay(g);oks=ss(.52,.82,u);w=np.clip(x_*.35+oks*1.15*np.clip(.25+x_*1.5,0,1)-.05,0,1)[:,None];col=mav*(1-w)+kir*w;at.data.foreach_set('color',np.repeat(np.c_[col,np.ones(len(col))],nv,0).astype(np.float32).ravel())
        BS[0].data.bevel_factor_end=max(.01,ss(0,.12,u));BS[1].data.bevel_factor_end=max(.01,ss(.40,.52,u))
        for i,(o_,d_,f_,ph) in enumerate(gz):
            e=d_/np.linalg.norm(d_);q=(f_+t*.16)%1;gg=ss(.40,.52,u);rr=lerp(1.0,6.9,q**.8);o_.location=Vector(np.array([0,0,1.])+e*rr+.35*np.sin(t+ph));o_.rotation_euler=(t+i,i,t*.5);o_.scale=(gg*min(1,q*6,(1-q)*7)+1e-3,)*3
        for i,(o_,p,f_) in enumerate(ky):
            q=(f_+t*2.0)%16;j=int(q);A_,B_=vs[p[j]],vs[p[j+1]];x=A_+(B_-A_)*(q-j);x/=np.linalg.norm(x);o_.location=Vector(c+x*r*1.105);o_.rotation_mode='QUATERNION';o_.rotation_quaternion=Vector(x).to_track_quat('Z','Y');o_.scale=(1.0*ss(.48,.56,u)*min(1,q*2,(16-q)*2)+1e-3,)*3;o_.data=kd[int((x[0]+1)/2*.9+oks*.9>.8)]
        z=ss(.42,1,u);d=lerp(50,30,z);a=lerp(-.30,.20,u);bak((d*math.sin(a),-d*math.cos(a),lerp(4,3,z)),(0,0,lerp(.6,1.2,z)),dof=d-6,f=1.6);anc('kil',(-3.4,-5.3,4.2));anc('o2',gz[4][0].location)
    return kare
def a6():
    """kesit alveol: soner, surfaktan filmi surulur, acilir"""
    lens(36);fon();isik(1.3,.95);na,nt=150,110;a=np.linspace(math.pi*-.02,math.pi*1.02,na);th=np.linspace(.0,math.pi,nt);D_=np.stack([np.outer(np.sin(th),np.cos(a)),np.outer(np.sin(th),np.sin(a)),np.repeat(np.cos(th)[:,None],na,1)],-1);D1=D_.reshape(-1,3)
    mi=et('ic','#f39a92','#dc6a70','#ffdcd0',.5,.34,ic=.10,lek=.5,dam='#c0304a',dol=.32,dkal=.05,tb=.22,to=1.2);mk=et('kes','#f8b29c','#ea8a80','#ffe8d8',.35,.4,ic=.09,lek=.35,tb=.25,to=3);mf=mat('film','#8fe6ff','#ffffff',1.0,.06,ic=.10,camsi=True,alfa=.12);md=et('dis','#c85460','#983048','#ffa89c',.45,.4,ic=.05,lek=.4,tb=.3,to=1.2)
    kv=[(0,0,7.0)];
    for i in range(6):b=i*math.pi/3+.5236;kv.append((12.4*math.cos(b),12.4*math.sin(b),4.55))
    for i in range(12):b=i*math.pi/6;kv.append((22.8*math.cos(b),22.8*math.sin(b),4.7))
    ng=gur(D1,2.2,.05);nk=gur(D1+5,3.2,1.);nk2=gur(D1+11,7.,.5);Q=izgara(nt,na);sf_=[]
    # doku govdesi: delikli duz kesit yuzeyi
    n=300;gx,gz=np.meshgrid(np.linspace(-26,26,n),np.linspace(-36,36,int(n*1.38)),indexing='ij');gp=np.c_[gx.ravel(),gz.ravel()];kq=np.array([k[:2] for k in kv]);kr=np.array([k[2] for k in kv]);d0=gp[:,None]-kq[None];L0=np.linalg.norm(d0,axis=2);s0=L0-kr[None];ic0=s0.min(1)<0;j0=s0.argmin(1);ii=np.arange(len(gp));gp[ic0]=kq[j0[ic0]]+d0[ii,j0][ic0]/np.maximum(L0[ii,j0][ic0],1e-6)[:,None]*kr[j0[ic0]][:,None]
    fq=izgara(*gx.shape);fq=fq[~ic0[fq].all(1)];d0=gp[:,None]-kq[None];L0=np.linalg.norm(d0,axis=2);s0=np.maximum(L0-kr[None],0);W0=1/(s0+.03)**2;W0/=W0.sum(1)[:,None];yon0=d0/np.maximum(L0,1e-6)[...,None];e0=np.clip(s0.min(1)/.9,0,1);y0=-.60*np.sqrt(e0*(2-e0))+.18*np.sin(gp[:,0]*.7)*np.sin(gp[:,1]*.6)*e0;kes=ob(mesh('kes',np.c_[gp[:,0],y0,gp[:,1]],fq,mk))
    for i,(x,z,r) in enumerate(kv):
        o=ob(mesh('h',D1*r,Q,mi),(x,0,z));f=ob(mesh('f',D1*r*.93,Q,mf),(x,0,z));sf_.append((o,f,x,z,r,i))
    # tip 2 hucreler + damlalar
    v,f=kure(1,4);mt=et('t2','#ffd2b8','#f09a88','#fff0e4',.6,.3,ic=.12,lek=.9,tb=.3,to=3);mc=mat('ck','#6a2f8e','#d9b0ff',.5,.4,ic=.14);hm=mesh('t2',v*(1+gur(v,2,.12))[:,None],f,mt);cm_=mesh('ck',v,f,mc);t2=[];
    for q in(.45,1.5,2.75,3.9,5.2):t2.append((ob(hm),ob(cm_),q))
    dm=mesh('dam',*kure(.20,3),mat('sf','#8fe6ff','#ffffff',1.,.1,ic=.7));da=[(ob(dm),int(rng.integers(0,5)),rng.random(),rng.normal(0,.7),rng.uniform(-3.5,-.3)) for _ in range(90)]
    ho=o2mesh(.22);ps=[(ob(ho),rng.normal(0,1,3),rng.uniform(0,6.28,3)) for _ in range(36)]
    mR=et('kd','#e83038','#a81426','#ffb0a0',.6,.28,ic=.14,lek=.5,tb=.1);BK=[]
    for i in range(6):b=i*math.pi/3;BK.append(ob(mesh('kd',v*[.95,.35,.6],f,mR),(9.0*math.cos(b),-.25,9.0*math.sin(b)),(0,-b+1.2,0)))
    def kare(u,t):
        so=ss(.10,.36,u);fi=ss(.42,.62,u);ac=ss(.52,.78,u);c0=so*(1-ac);R=[]
        for o,f_,x,z,r,i in sf_:
            c=c0*(1. if i==0 else (.55+.25*math.sin(i*2.1)));rr=r*(1-.44*c+.025*math.sin(t*2.4+i)*(1-c));w=1+ng+c*(.20*nk+.12*nk2);R.append(rr);y=(D1*rr*w[:,None]);upd(o,y)
            g=fi if i==0 else ss(.50+.012*i,.70+.012*i,u);k=np.clip((g*2.3-1.15-D1[:,2]*-1)/.25,0,1);f_.hide_render=bool(g<=.01);upd(f_,y*(1-(.075*k)+.03*(1-k))[:,None]+[0,-.02,0])
        # delikler: kesit yuzeyi en yakin deligin kenarina itilir
        p=gp-(W0[...,None]*yon0*(kr-np.array(R))[None,:,None]).sum(1);upd(kes,np.c_[p[:,0],y0,p[:,1]])
        for o,o2,q in t2:
            r=R[0]*.97;o.location=(r*math.cos(q),.55,r*math.sin(q));o.scale=(1.05,.9,1.05);o2.location=(r*1.03*math.cos(q),-.38,r*1.03*math.sin(q));o2.scale=(.42,.2,.42)
        for i,(o,k,f_,b,y) in enumerate(da):
            q=(f_+t*.5)%1;an0=t2[k][2]+b*q*1.3;r=R[0]*(.88-.10*math.sin(q*3.1));o.location=(r*math.cos(an0),y*0+.2+abs(y)*q,r*math.sin(an0));o.scale=(ss(.38,.46,u)*(1-ss(.70,.84,u))*min(1,q*5,(1-q)*5)+1e-3,)*3
        for i,(o,d_,ph) in enumerate(ps):
            e_=d_/np.linalg.norm(d_);o.location=Vector(e_*[1,.5,1]*R[0]*.62*np.array([1,1,1])+[0,1.6,0]+.4*np.sin(t*1.1+ph));o.rotation_euler=(t+i,i,0);o.scale=(1-.5*c0,)*3
        for i,o in enumerate(BK):pass
        z=ss(.0,.5,u);dd=lerp(50,39,z);al=lerp(.28,-.20,u);bak((dd*math.sin(al),-dd*math.cos(al),3+2*math.sin(u*2)),(0,0,0));anc('t2',(R[0]*math.cos(5.2),-.6,R[0]*math.sin(5.2)));anc('film',(R[0]*.62*math.cos(2.2),R[0]*.6,R[0]*.62*math.sin(2.2)))
    return kare
def a7():
    """tuyler dalga halinde mukusu ve tozu tasir"""
    lens(40);fon(300);isik(1.0,.95);mh=et('hc','#e2747a','#bc4456','#ffc8b8',.4,.38,ic=.06,lek=.3,dam='#8a1830',dol=.14,dkal=.02,tb=.3,to=1.2,sis=.016,sis0=28)
    d=4.6;hx=np.array([((i+(j%2)*.5)*d+rng.normal(0,.3),j*d*.866+rng.normal(0,.3)) for i in range(-12,13) for j in range(-7,20)]);kd=cKDTree(hx);n1,n2=340,320;xs,ys=np.meshgrid(np.linspace(-44,44,n1),np.linspace(-22,64,n2),indexing='ij');xy=np.c_[xs.ravel(),ys.ravel()]
    def yuk(p):q,_=kd.query(p,k=2);e=q[:,1]-q[:,0];return 1.0*np.sqrt(np.clip(e/2.0,0,1))-1.4*np.exp(-(e/.28)**2)
    ob(mesh('tab',np.c_[xy,yuk(xy)],izgara(n1,n2)[:,::-1].copy(),mh))
    g=.60;P_=np.array([((i+(j%2)*.5)*g,j*g*.866) for i in range(-64,65) for j in range(-32,110)]);P_+=rng.normal(0,.07,P_.shape);q,ix=kd.query(P_,k=2);kad=(ix[:,0]*7919)%6==0;k=(q[:,1]-q[:,0]>.55)&~kad&(np.abs(P_[:,0])<9+.60*(P_[:,1]+20));P_=P_[k];P3=np.c_[P_,yuk(P_)-.05];n=len(P3);print('tuy',n)
    ka=np.unique(ix[kad,0]);v,f=kure(1,4);gm=mesh('kad',v*[1.75,1.75,1.5]*(1+gur(v,1.6,.10))[:,None],f,et('kadeh','#ffdca0','#eeb070','#fff4d8',.7,.25,ic=.14,lek=.5,tb=.2,to=2,sis=.016,sis0=28))
    for i in ka:ob(gm,(hx[i][0],hx[i][1],.6))
    m=et('tuy','#ffb8a4','#f2807c','#fff0e6',.8,.32,ic=.13,lek=.35,tb=0,to=2,sis=.016,sis0=28);nr,ns=9,6;s=np.linspace(0,1,nr);an=np.linspace(0,2*math.pi,ns,endpoint=False);rt=.125*(1-.45*s);F=(izgara(nr,ns,True)[None]+np.arange(n)[:,None,None]*nr*ns).reshape(-1,4);o=ob(mesh('c',np.zeros((n*nr*ns,3)),F,m));bo=rng.uniform(4.3,4.9,n)
    mm=mat('mukus','#ffe2a0','#fff4d0',.22,.06,ic=.02,camsi=True,alfa=.05);nm=170;mx,my=np.meshgrid(np.linspace(-40,40,nm),np.linspace(-17,60,nm),indexing='ij');mu=ob(mesh('mu',np.zeros((nm*nm,3)),izgara(nm,nm)[:,::-1].copy(),mm));mg=gur(np.c_[mx.ravel()*.5,my.ravel()*.5,0*mx.ravel()],.35,1.).reshape(nm,nm)
    tz=[mesh('tz',v*(1+gur(v*[1,1,1]+i*4,1.7,.45)+gur(v+i,4,.16))[:,None],f,et('toz%d'%i,a,b,'#d8c8b8',.35,.7,ic=.03,lek=1.2,tb=.8,to=3,coat=.1,sis=.016,sis0=28)) for i,(a,b) in enumerate((('#6b6058','#3a322e'),('#8a7a66','#5a4a3c'),('#4c5058','#2c3038')))];T_=[(ob(tz[i%3]),rng.uniform(-24,24),rng.uniform(-9,36),rng.uniform(.45,1.35),rng.uniform(0,6.28,3),rng.uniform(0,.30)) for i in range(52)]
    def kare(u,t):
        gr=np.clip((u-.20-(P_[:,1]+20)/85*.18-(np.abs(P_[:,0])/40)*.05)/.12,0,1);gr=np.maximum(gr*gr*(3-2*gr),.003);w=t*7.0-P_[:,0]*.42+P_[:,1]*.10;f_=(w/(2*math.pi))%1;ac=np.where(f_<.34,-.42+.98*(lambda y:y*y*(3-2*y))(f_/.34),.56-.98*(lambda y:y*y*(3-2*y))((f_-.34)/.66));kv=np.where(f_<.34,.05,-.75*np.sin((f_-.34)/.66*math.pi))
        th=(ac[:,None]*s[None]*.9+kv[:,None]*s[None]**2*.9);dl=1/(nr-1);X=np.cumsum(np.sin(th),1)*dl;Z=np.cumsum(np.cos(th),1)*dl;X-=X[:,:1];Z-=Z[:,:1];L_=(bo*gr)[:,None];cx=P3[:,:1]+X*L_;cz=P3[:,2:]+Z*L_;kk=np.minimum(1,gr*3)[:,None];V_=np.stack([cx[...,None]+rt[None,:,None]*np.cos(an)*np.cos(th)[...,None]*kk[...,None],np.broadcast_to(P3[:,1,None,None],(n,nr,ns))+rt[None,:,None]*np.sin(an)*kk[...,None],cz[...,None]-rt[None,:,None]*np.cos(an)*np.sin(th)[...,None]*kk[...,None]],-1);upd(o,V_.reshape(-1,3))
        mk_=ss(.34,.46,u);z0=5.0;mz=z0+.30*np.sin(mx*.42-t*7.0*1.0-my*.10+math.pi)*1.0+.55*mg+.25*np.sin(mx*.21-t*1.4);mu.hide_render=bool(mk_<=0);mu.data.materials[0].node_tree.nodes['GEN'].inputs[1].default_value=mk_*.55;upd(mu,np.stack([mx,my,mz],-1).reshape(-1,3))
        tas=max(0,t-(.50*KN));
        for i,(x,a,b,r,ph,ge) in enumerate(T_):
            du=ss(-.02+ge*.5,.17+ge*.5,u);kx=(a+tas*4.2+26)%52-26 if tas>0 else a;x.location=(kx+.5*math.sin(t+ph[0])*(1-du),b,lerp(15,z0+.10+.25*r,du)+.22*math.sin(kx*.42-t*7+math.pi)*mk_);x.rotation_euler=(ph[0]+t*.5,ph[1]+t*.8*(1-.6*du),ph[2]);x.scale=(r,)*3
        z=ss(.0,.9,u);kp=lerp(np.array([-9,-25,19.]),np.array([6.,-20,15.5]),z);hd=lerp(np.array([0,6,3.]),np.array([0,1.5,3.]),z);bak(kp,hd,dof=float(np.linalg.norm(kp-hd)),f=1.4);anc('tuy',(2.5,-6,3.2));anc('muk',(-4,2,5.3))
    return kare
KN=9.0
def a8():
    """diyafram iner, akcigerler dolar"""
    lens(34);fon();isik(1.65,.95);ma=dis_mat();A_=[]
    for y in(-1,1):v,f=akc(y);A_.append((y,v,ob(mesh('ak',v,f,ma))))
    mt=et('tr','#f6c8b4','#e09a8a','#fff0e4',.5,.35,ic=.08,lek=.5,tb=.2,to=2);trakea(mt)
    for y in(-1,1):q=np.linspace(0,1,40);tup(np.c_[y*3.6*q,1-.2*q,CAR[2]-3.8*q**1.2],.72*(1+.07*np.sin(q*36)),mt,14)
    # kalp golgesi: kucuk, sol
    v,f=kure(1,5);mkp=et('kalp','#c8323c','#8a1828','#ff9a90',.5,.3,ic=.06,lek=.3,dam='#e08a6a',dol=.20,dkal=.018,tb=.3,to=1.2);kp=ob(mesh('kalp',v*[3.3,2.7,4.7]*(1+gur(v,1.2,.10))[:,None]*np.c_[1+.42*v[:,2]-.12*v[:,2]**2,1+.36*v[:,2],np.ones(len(v))],f,mkp),(1.0,-1.9,6.8),(0,-.55,0))
    q=np.linspace(0,1,60);mao=et('ao','#e8424a','#b01e30','#ffb0a4',.6,.28,ic=.08,lek=.4,tb=.12,to=1.2)
    for pp,rr in((np.c_[-.3+.2*q+2.2*q**2,-2.6+4.0*q,10.2+5.2*np.sin(q*2.3)],1.0),(np.c_[1.5+1.0*q,-2.9+2.4*q,9.6+3.6*q],.95),):tup(pp,rr,mao,16).parent=kp
    for o in S.collection.objects:
        if o.parent==kp:o.matrix_parent_inverse=Matrix.Translation((1.0,-1.9,6.8)).inverted()@Matrix.Identity(4) if False else (Matrix.Translation((1.0,-1.9,6.8))@Euler((0,-.55,0)).to_matrix().to_4x4()).inverted()
    # diyafram
    na,nr=170,60;an=np.linspace(0,2*math.pi,na,endpoint=False);rs=np.linspace(.01,1,nr);md=et('diy','#d8404a','#9c1c30','#ffa89a',.55,.34,ic=.07,lek=.25,tb=.35,to=1.2);dy=ob(mesh('d',np.zeros((nr*na,3)),izgara(nr,na,True),md));mten=et('ten','#f6d0b8','#e8a890','#fff4e8',.5,.35,ic=.08,lek=.3,tb=.2,to=1.5);
    lf=[]
    ribs=et('kab','#fff0d8','#e2c49c','#fffaf0',.5,.4,ic=.07,lek=.5,tb=.25,to=2);RB=[]
    for i in range(9):
        z=20.5-i*2.75;rx=8.2+4.4*math.sin(min(1,(i+1)/7)*math.pi/2);ry=6.8+2.3*math.sin(min(1,(i+1)/7)*math.pi/2)
        for y in(-1,1):
            q=np.linspace(math.pi*.52,-math.pi*.17,60);p=np.c_[y*rx*np.cos(q),ry*np.sin(q)+.6,z+3.0*np.sin(q)-0*q];RB.append((y,tup(p,.42+.05*np.sin(q*9),ribs,10)))
    oz=np.linspace(-9,25,17)
    for z in oz:ob(mesh('om',v*[1.25,1.0,.85]*(1+gur(v,2,.10))[:,None],f,ribs),(0,8.0,z))
    ho=o2mesh(.20);ps=[(ob(ho),rng.random(),rng.uniform(0,6.28),rng.uniform(.1,.75),rng.choice([-1,1])) for _ in range(90)]
    def nefes(t):# 0 bos, 1 dolu
        x=max(0,t-2.6);p=(x%2.7)/2.7;return (ss(0,.46,p)*(1-ss(.52,1,p)))
    def kare(u,t):
        g=ss(.08,.24,u);b=nefes(t)*1.0
        for y,v_,o in A_:
            h=np.array([y*3.4,.8,12.]);w=v_-h;al=np.clip((14-v_[:,2])/16,0,1);upd(o,np.c_[h[0]+w[:,0]*(1+.10*b),h[1]+w[:,1]*(1+.09*b),h[2]+w[:,2]*(1+.03*b)-3.4*b*al**1.2])
        for y,o in RB:o.scale=(1+.055*b,1+.06*b,1);o.location.z=.55*b
        kp.location.z=6.8-1.5*b;kp.scale=(1+.035*max(0,math.sin(t*7.2)),)*3
        R_=np.minimum(1,rs[:,None]);X=12.0*(1+.05*b);Y=8.4*(1+.05*b);kub=(1-R_**2.6);hd=lerp(4.3,-.2,b);z=-4.6+(-1.2)*R_**6+kub*(hd+4.6)*(1-.22*np.exp(-((np.cos(an)[None]*R_)/.16)**2));z=z+.16*np.sin(an*42)*np.clip((R_-.42)*3,0,1)*(1-R_**8);r_=R_*g;upd(dy,np.stack([X*r_*np.cos(an),Y*r_*np.sin(an)+.6,lerp(-9,0,g)+z-.55],-1).reshape(-1,3))
        gx=ss(.24,.32,u)
        for i,(o,f_,a,r,sg) in enumerate(ps):
            hz=1.;q=(f_+t*.42)%1;x0=np.array([r*math.cos(a)*(1+3*max(0,.3-q)*3),1-(.3-q)*9*(q<.3)-1.35+0*r,lerp(37,16,q)]);o.location=Vector(x0);o.rotation_euler=(t+i,i,t);o.scale=(gx*min(1,q*6,(1-q)*8)*(.15+.85*min(1,b*1.6+.25*(b>.02)))+1e-3,)*3
        d=lerp(64,74,ss(0,.3,u));a=lerp(.30,-.24,u);bak((d*math.sin(a),-d*math.cos(a),13),(0,0,9.6));anc('diy',(-7.5,-6.6,-2.2-2.0*b));anc('ak',(-8,-5,12))
    return kare
def a9():
    """yarim tenis kortu + insan; metre (11.89 x 10.97 = 130 m2)"""
    global parmak
    lens(36);fon(220);
    for p,g,b,c in(((-10,-14,16),4300,9,(1,.95,.9)),((14,5,10),4200,9,(1,.6,.52)),((0,16,9),4800,10,(1,.72,.62))):alan(p,(0,0,0),g,b,c)
    X,Y=10.97,11.885;nx,ny=230,250;xs,ys=np.meshgrid(np.linspace(-X/2,X/2,nx),np.linspace(-Y/2,Y/2,ny),indexing='ij');p=np.c_[xs.ravel(),ys.ravel(),0*xs.ravel()];m=et('hali','#e87a7c','#b84458','#ffd0c0',.5,.35,ic=.06,lek=1.0,dam='#a01c30',dol=.9,dkal=.03,tb=.4,to=4);zem=ob(mesh('zem',p+0,izgara(nx,ny)[:,::-1].copy(),m))
    # alveol halisi: kabarciklar
    def parmak(nr=7,na=10):
        s=np.linspace(0,1,nr);h=np.sin(s*math.pi/2)*.55;r=.50*np.cos(s*math.pi/2)*(1+.12*np.sin(s*math.pi));an=np.linspace(0,2*math.pi,na,endpoint=False);return np.stack([np.outer(r,np.cos(an)),np.outer(r,np.sin(an)),np.repeat(h[:,None],na,1)],-1).reshape(-1,3),izgara(nr,na,True),0*np.repeat(h,na)
    globals()['parmak']=parmak;g=.185;Q=np.array([((i+(j%2)*.5)*g,j*g*.866) for i in range(-32,33) for j in range(-40,41)]);Q=Q[(abs(Q[:,0])<X/2-.07)&(abs(Q[:,1])<Y/2-.07)];Q=Q+rng.normal(0,.012,Q.shape);o,ay=tarla(np.c_[Q,0*Q[:,0]],np.tile([[0,0,1.]],(len(Q),1)),.215,et('al','#f8a29a','#e06c74','#ffe6dc',.7,.2,ic=.10,lek=1.0,tb=.15,to=5,coat=1),8,12)
    mc=mat('cizgi','#ffffff','#ffffff',.3,.4,ic=.95);kt=[];zc=.17
    def ser(x0,y0,x1,y1,w=.075):
        dx,dy=(w/2,0) if x0==x1 else(0,w/2);kt.append(ob(mesh('c',[(x0-dx,y0-dy,zc),(x1+dx if x0==x1 else x1,y0-dy,zc),(x1+dx if x0==x1 else x1,y1+dy if y0==y1 else y1,zc),(x0-dx,y1+dy if y0==y1 else y1,zc)],[(0,1,2,3)],mc)))
    s=4.115;sv=Y/2-6.40
    for q in((-X/2,-Y/2,-X/2,Y/2),(X/2,-Y/2,X/2,Y/2),(-X/2,-Y/2,X/2,-Y/2),(-X/2,Y/2,X/2,Y/2),(-s,-Y/2,-s,Y/2),(s,-Y/2,s,Y/2),(-s,sv,s,sv),(0,sv,0,Y/2)):ser(*q)
    FL=[];mg=mat('ag','#ffffff','#ffffff',.2,.5,ic=.35)
    for z in np.linspace(.12,1.0,12):FL.append(tup(np.array([(-X/2,Y/2,z*1.07),(0,Y/2,z*.914),(X/2,Y/2,z*1.07)]),.008 if z<.99 else .04,mg,6))
    for x in np.linspace(-X/2,X/2,110):FL.append(tup(np.array([(x,Y/2,.1),(x,Y/2,.914+.156*(2*abs(x)/X))]),.006,mg,4))
    for x in(-X/2,X/2):FL.append(tup(np.array([(x,Y/2,0),(x,Y/2,1.10)]),.05,mg,10))
    ix,iy=-.3,-1.6;ins=ob(mesh('insan',V['iv'],V['if'],mat('insan','#1b3a63','#9fd0ff',1.0,.4,ic=.03,camsi=True,alfa=.30)),(ix,iy,.12),(0,0,-.2));ml=et('akg','#ff9a92','#e0606c','#ffe6da',.6,.3,ic=.55,lek=9,tb=.2,to=20)
    for y in(-1,1):v,f=akc(y,nz=80,na=80);ob_=ob(mesh('ag',(v-[0,0,11])*.0100,f,ml),(0,0,1.33));ob_.parent=ins
    zt=np.linspace(1.50,1.37,20);tb=tup(np.c_[0*zt,0*zt,zt],.010,ml,8);tb.parent=ins
    def kare(u,t):
        k=ss(.08,.52,u);d=np.hypot(Q[:,0]-ix,Q[:,1]-iy);R_=k*11.;gg=np.clip((R_-d)/.8,0,1);ay(np.maximum(gg*gg*(3-2*gg),.002),t,0);dd=np.hypot(p[:,0]-ix,p[:,1]-iy);sc=np.minimum(1,(R_+.3)/np.maximum(dd,1e-6));v=p.copy();v[:,0]=ix+(p[:,0]-ix)*sc;v[:,1]=iy+(p[:,1]-iy)*sc;upd(zem,v);ck=ss(.48,.58,u)
        for o_ in FL:o_.hide_render=bool(ck<=0);o_.location.z=-1.2*(1-ck)
        for o_ in kt:o_.hide_render=bool(ck<=0);o_.location.z=-.25*(1-ck)
        z=ss(.03,.56,u);kk=lerp(np.array([ix-.05,iy-2.5,1.50]),np.array([2.6,-25.2,17.4]),z);hd=lerp(np.array([ix,iy,1.30]),np.array([0,.1,.2]),z);bak(kk+np.array([-2.4*(u-.6)*(u>.6),0,0]),hd);anc('gog',(ix,iy,1.4))
    return kare
exec(_t)
