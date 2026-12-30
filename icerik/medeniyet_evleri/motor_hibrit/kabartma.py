"""Alçak kabartma: yükseklik haritasıyla oyulmuş taş levha. K(en,boy) -> kap/pol/daire/oyuk ile şekil, koy(...) ile levhayı sahneye yerleştirir (ön yüz -Y).
Şekiller sırayla üst üste biner; m: malzeme sırası (0 = zemin), h: kabartma yüksekliği (m), taban: altındaki seviye."""
import numpy as np,cv2,math
from ortak import *
class K:
    def __init__(s,w,h,px=150):s.w,s.h,s.px=w,h,px;s.n=(int(h*px)+1,int(w*px)+1);s.H=np.zeros(s.n,np.float32);s.I=np.zeros(s.n,np.uint8);zz,xx=np.mgrid[0:s.n[0],0:s.n[1]].astype(np.float32);s.X=xx/px;s.Z=zz/px
    def koyu(s,h,mk,m):
        u=mk&(h>s.H-1e-6);s.H=np.where(u,h,s.H);s.I[u]=m;return s
    def kap(s,p,q,r0,r1,h=.03,m=1,taban=.0,us=.5):   # kapsül
        dx,dz=q[0]-p[0],q[1]-p[1];L2=dx*dx+dz*dz+1e-9;t=np.clip(((s.X-p[0])*dx+(s.Z-p[1])*dz)/L2,0,1);d=np.hypot(s.X-p[0]-t*dx,s.Z-p[1]-t*dz);r=r0+(r1-r0)*t;u=d/r
        return s.koyu(taban+h*np.clip(1-u*u,0,1)**us,u<1,m)
    def yol(s,P,r0,r1,h=.03,m=1,taban=0.):
        for i in range(len(P)-1):s.kap(P[i],P[i+1],r0+(r1-r0)*i/(len(P)-1),r0+(r1-r0)*(i+1)/(len(P)-1),h,m,taban)
        return s
    def elips(s,x,z,a,b,h=.03,m=1,taban=0.,aci=0.,us=.5):
        c,q=math.cos(aci),math.sin(aci);X=(s.X-x)*c+(s.Z-z)*q;Z=-(s.X-x)*q+(s.Z-z)*c;u=(X/a)**2+(Z/b)**2;return s.koyu(taban+h*np.clip(1-u,0,1)**us,u<1,m)
    def pol(s,P,h=.03,m=1,kenar=.02,taban=0.):   # kenarı yuvarlatılmış çokgen
        k=np.zeros(s.n,np.uint8);cv2.fillPoly(k,[np.int32([[x*s.px*8,z*s.px*8] for x,z in P])],1,cv2.LINE_8,3);d=cv2.distanceTransform(k,cv2.DIST_L2,5)/s.px;u=np.clip(d/kenar,0,1);return s.koyu(taban+h*np.sqrt(1-(1-u)**2),k>0,m)
    def oyuk(s,P,r=.006,d=.008,m=None):   # çizgi oyuğu
        k=np.zeros(s.n,np.uint8);cv2.polylines(k,[np.int32([[x*s.px*8,z*s.px*8] for x,z in P])],False,255,max(1,int(2*r*s.px)),cv2.LINE_AA,3);g=cv2.GaussianBlur(k.astype(np.float32)/255,(0,0),max(.6,r*s.px*.5))
        if m is None:s.H=s.H-d*g
        else:s.H=np.where(g>.4,s.H-d*g*(d<0),s.H);s.I[g>.4]=m
        return s
    def kivrim(s,x0,x1,z0,z1,n,d=.006,m=1,eg=0.,yelp=0.):   # giysi kıvrımı: dikey dalga
        a=(s.I==m)&(s.X>x0)&(s.X<x1)&(s.Z>z0)&(s.Z<z1);u=(s.X-x0-eg*(s.Z-z0))/(x1-x0)*n+yelp*((s.Z-z0)/(z1-z0))**2;s.H=np.where(a,s.H+d*np.abs(np.sin(np.pi*u))-d*.5,s.H);return s
    def ob(s,mats,pid,x=0,y=0,z=0,a=0.,kal=.12,puruz=.0006,ayna=False,pidler=None,adim=1,toh=1):
        g=np.random.default_rng(toh);H=cv2.GaussianBlur(s.H,(0,0),.8);q=cv2.resize(g.standard_normal((s.n[0]//5+2,s.n[1]//5+2)).astype(np.float32),s.n[::-1],interpolation=cv2.INTER_CUBIC);H=np.maximum(H+puruz*q,-.010);H[:2]=0;H[-2:]=0;H[:,:2]=0;H[:,-2:]=0
        H=H[::adim,::adim];I=s.I[::adim,::adim];X=s.X[::adim,::adim];Z=s.Z[::adim,::adim];nz,nx=H.shape;c,b=cos(a),sin(a);x_=(s.w-X if ayna else X)-s.w/2;Yy=-H
        V=[(float(x+p*c-r*b),float(y+p*b+r*c),float(z+e)) for p,r,e in zip(x_.ravel(),Yy.ravel(),Z.ravel())];F={}
        for j in range(nz-1):
            for i in range(nx-1):
                m=int(max(I[j,i],I[j+1,i],I[j,i+1],I[j+1,i+1])) if I[j,i] else int(I[j,i]);f=(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i);F.setdefault(m,[]).append(f[::-1] if ayna else f)
        for m,f in F.items():
            u=sorted({i for q in f for i in q});w={i:k for k,i in enumerate(u)};ob('kb',[V[i] for i in u],[tuple(w[i] for i in q) for q in f],mats[m],(pidler or {}).get(m,pid),False)
        L().kutu(-s.w/2+.012,s.w/2-.012,.013,kal,.001,s.h-.001).tasi(x,y,z,a).ob(mats[1],pid)
        return s
def bas(k,x,z,s,yon=1,m=1,h=.03,ten=None,sac=None,taban=0.):   # yandan baş; yon=1 sağa bakar; s: baş boyu
    ten=ten or m;sac=sac or m;q=lambda a,b:(x+yon*a*s,z+b*s)
    k.pol([q(*p) for p in((-.30,.05),(-.12,-.45),(.10,-.50),(.26,-.44),(.30,-.34),(.27,-.27),(.33,-.22),(.29,-.16),(.34,-.12),(.30,-.06),(.44,.02),(.34,.17),(.33,.30),(.18,.48),(-.15,.52),(-.36,.36),(-.42,.12))],h,ten,.16*s,taban)
    k.pol([q(*p) for p in((.34,.28),(.20,.50),(-.05,.58),(-.32,.48),(-.47,.22),(-.46,-.15),(-.42,-.55),(-.20,-.62),(-.12,-.40),(-.04,-.05),(.06,.12),(.20,.22))],h*1.08,sac,.12*s,taban)
    for i in range(6):k.oyuk([q(-.12-.06*i,.46-.05*i),q(-.18-.05*i,.10-.03*i),q(-.16-.05*i,-.52)],.012*s,.10*h)
    k.elips(*q(.17,.14),.075*s,.05*s,h*.22,ten,taban+h*.92);k.oyuk([q(.07,.15),q(.17,.21),q(.27,.14)],.014*s,h*.2);k.oyuk([q(.07,.13),q(.17,.08),q(.27,.13)],.012*s,h*.2);k.oyuk([q(.05,.27),q(.18,.32),q(.30,.27)],.016*s,h*.18);k.oyuk([q(.17,-.20),q(.31,-.17)],.014*s,h*.25)
    return k
