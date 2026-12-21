# Hb yuzeyi/tup + insan govdesi meshlerini bir kez uretir -> veri.npz
import numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
from scipy.interpolate import splprep,splev
at=[];het=[]
for l in open('4hhb.pdb'):
    if l.startswith('ATOM') : at.append((l[21],l[12:16].strip(),int(l[22:26]),[float(l[30:38]),float(l[38:46]),float(l[46:54])]))
    if l.startswith('HETATM') and l[17:20]=='HEM': het.append((l[21],l[12:16].strip(),[float(l[30:38]),float(l[38:46]),float(l[46:54])]))
allp=np.array([a[3] for a in at]); C=allp.mean(0); out={}
lo=allp.min(0)-8; sp=.8; n=((allp.max(0)+8-lo)/sp).astype(int)
def yuzey(p,sig,lev):
    g=np.zeros(n,np.float32); i=((p-lo)/sp).round().astype(int); np.add.at(g,tuple(i.T),1); g=gaussian_filter(g,sig/sp)
    v,f,_,_=marching_cubes(g,lev*g.max()); return v*sp+lo-C,f
for c in 'ABCD':
    p=np.array([a[3] for a in at if a[0]==c]); v,f=yuzey(p,1.7,.22); out['yv'+c]=v;out['yf'+c]=f
    v,f=yuzey(p,3.0,.25); out['kv'+c]=v[:];out['kf'+c]=f
    ca=np.array([a[3] for a in at if a[0]==c and a[1]=='CA'])
    w=ca.copy(); w[1:-1]=(ca[:-2]+2*ca[1:-1]+ca[2:])/4
    tck,_=splprep(w.T,s=len(w)*.15); out['tup'+c]=np.array(splev(np.linspace(0,1,900),tck)).T-C
    h=[x for x in het if x[0]==c]; hp=np.array([x[2] for x in h]); nm=[x[1] for x in h]
    d=np.linalg.norm(hp[:,None]-hp[None],axis=-1); b=np.argwhere(np.triu((d<2.25)&(d>.5),1)); out['hp'+c]=hp-C; out['hb'+c]=b
    fe=hp[nm.index('FE')]; r=87 if c in 'AC' else 92
    ne=np.array([a[3] for a in at if a[0]==c and a[1]=='NE2' and a[2]==r][0]); nn=(fe-ne)/np.linalg.norm(fe-ne)
    out['fe'+c]=fe-C; out['no'+c]=nn; print(c,np.linalg.norm(fe-ne),len(b))
# insan SDF (birim: m), z yukari
s=.0085; X,Y,Z=np.meshgrid(np.arange(-.62,.62,s),np.arange(-.2,.2,s),np.arange(-.03,1.80,s),indexing='ij'); P=np.stack([X,Y,Z],-1).astype(np.float32)
def kap(a,b,ra,rb,ey=1.):
    a=np.array(a);b=np.array(b);d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);q=P-(a+t[...,None]*d); q[...,1]*=ey
    return np.linalg.norm(q,axis=-1)-(ra+(rb-ra)*t)
def elip(c,r):
    q=(P-np.array(c))/np.array(r); k=np.linalg.norm(q,axis=-1); return (k-1)*min(r)
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
D=elip((0,0,1.655),(.086,.10,.112)); D=smin(D,elip((0,-.025,1.585),(.062,.075,.065)),.03)
D=smin(D,kap((0,.01,1.42),(0,0,1.56),.055,.05),.03)
D=smin(D,kap((-.13,0,1.36),(.13,0,1.36),.085,.085,1.0),.05)
D=smin(D,kap((-.075,0,1.28),(-.06,0,1.05),.105,.085,1.),.06);D=smin(D,kap((.075,0,1.28),(.06,0,1.05),.105,.085,1.),.06)
D=smin(D,kap((-.07,0,.95),(.07,0,.95),.105,.105),.07)
for sg in (-1,1):
    D=smin(D,elip((sg*.185,0,1.385),(.07,.065,.07)),.05)
    a=kap((sg*.2,0,1.37),(sg*.285,.01,1.1),.052,.040); a=smin(a,kap((sg*.285,.01,1.1),(sg*.355,-.03,.86),.041,.027),.02)
    a=smin(a,elip((sg*.375,-.035,.79),(.028,.036,.075)),.025); a=smin(a,kap((sg*.35,-.06,.81),(sg*.352,-.075,.75),.013,.010),.012)
    D=smin(D,a,.03)
    l=kap((sg*.095,0,.90),(sg*.115,0,.5),.092,.056); l=smin(l,kap((sg*.115,0,.5),(sg*.125,.01,.09),.056,.034),.02); l=smin(l,elip((sg*.12,.02,.36),(.052,.06,.12)),.03)
    l=smin(l,kap((sg*.125,.015,.05),(sg*.145,-.13,.025),.038,.028),.03); D=smin(D,l,.04)
v,f,_,_=marching_cubes(gaussian_filter(D,.9),0,spacing=(s,)*3); out['iv']=v+np.array([-.62,-.2,-.03]);out['if']=f
np.savez_compressed('veri.npz',**out); print({k:v.shape for k,v in out.items()})
