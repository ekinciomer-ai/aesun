"""3B kareyi elle çizilmiş mürekkep + suluboya resme çevirir. boya(ad) -> (renkli, yalnız çizgi, id)"""
import OpenEXR,numpy as np,cv2,sys
def oku(p):
    d={}
    for q in OpenEXR.File(p).parts:
        for k,v in q.channels.items():d[k.replace('ViewLayer.','')]=v.pixels
    return d['Combined'].astype(np.float32),d['Depth.Z'].astype(np.float32),np.dstack([d['Normal.'+c] for c in 'XYZ']).astype(np.float32),d['Object Index.X'].astype(np.float32)
def gurultu(h,w,s,t,okt=4):
    r=np.random.default_rng(t);o=np.zeros((h,w),np.float32);a=1;tp=0
    for _ in range(okt):
        q=r.standard_normal((max(2,int(h/s)+2),max(2,int(w/s)+2))).astype(np.float32);o+=a*cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC);tp+=a;a*=.55;s=max(1.2,s/2.1)
    return o/tp
def kagit(h,w,t=9):
    g=gurultu(h,w,420,t+1,2)*.6;lif=cv2.GaussianBlur(np.random.default_rng(t).standard_normal((h,w)).astype(np.float32),(0,0),1.1)
    return (np.float32([.955,.915,.835])[None,None]*(1+.018*g[...,None]+.030*lif[...,None]))   # RGB
def boya(yol,gece=False,sic=1.0,t=1,gok=True,uz0=3.75,kal=4.,pus=0):
    C,Z,N,I=oku(yol);h,w=Z.shape;k=w/1530;a=C[...,3:4].copy();rgb=np.clip(C[...,:3]/np.maximum(a,1e-3),0,None)
    # ton: hafif S eğrisi, sRGB
    rgb=np.clip(rgb,0,None)*1.02;rgb=rgb/(1+.18*rgb);s=np.clip(np.where(rgb<.0031308,rgb*12.92,1.055*np.power(np.maximum(rgb,1e-6),1/2.4)-.055),0,1).astype(np.float32)
    L=s@np.float32([.3,.59,.11])
    # gölgelere soğuk mor, ışığa sıcak sarı pigment
    g=np.clip((.52-L)/.45,0,1)[...,None];s=s*(1-g*.55)+(s*np.float32([.86,.86,1.14])+np.float32([.035,.02,.065]))*g*.55
    m=s.mean(2,keepdims=True);s=np.clip(m+(s-m)*1.32,0,1)
    # suluboya: kenar koruyan yumuşatma + renk düzlükleri
    b=(s*255).astype(np.uint8);b=cv2.bilateralFilter(b,0,16,max(2,5*k));b=cv2.bilateralFilter(b,0,14,max(2,7*k));s2=b.astype(np.float32)/255
    lv=9;L2=s2.mean(2,keepdims=True);q=np.floor(L2*lv)/lv;fr=(L2*lv)%1;q=q+np.clip((fr-.5)*3+.5,0,1)/lv;s2=s2*(.45+.55*q/np.maximum(L2,.04))
    KG=kagit(h,w)
    if gok:
        yy=np.linspace(0,1,h,dtype=np.float32)[:,None];n1=cv2.resize(gurultu(h,w//3,150*k,t+20,4),(w,h),interpolation=cv2.INTER_CUBIC);n2=cv2.resize(gurultu(h,w//3,75*k,t+30,3),(w,h),interpolation=cv2.INTER_CUBIC)
        bl=np.clip(1.0-1.35*yy+.10*n1,0,1);bul=np.clip((n1*.8+n2*.35-.12)*2.2,0,1);bul=bul*bul*(3-2*bul);bl=bl*(1-.86*bul)
        G=KG*(1-bl[...,None])+KG*np.float32([.50,.72,.90])*bl[...,None];sc=np.clip(yy*3-.55,0,1)*.35;G=G*(1-sc[...,None])+G*np.float32([1.,.90,.74])*sc[...,None]
    if gece:
        yy=np.linspace(0,1,h,dtype=np.float32)[:,None,None];G=KG*(np.float32([.10,.15,.33])*(1-yy)+np.float32([.30,.28,.42])*np.clip(yy*1.6,0,1))*(1+.10*gurultu(h,w,300*k,t+20,4)[...,None]);rs=np.random.default_rng(3);yl=np.zeros((h,w),np.float32)
        for _ in range(260):cv2.circle(yl,(int(rs.random()*w),int(rs.random()**1.4*h*.5)),max(1,int(round((.8+2*rs.random()**4)*k))),float(.5+.5*rs.random()),-1,cv2.LINE_AA)
        G=G+(cv2.GaussianBlur(yl,(0,0),.7*k)+.6*cv2.GaussianBlur(yl,(0,0),4*k))[...,None]*np.float32([1,.95,.8])
    if pus:
        hz=(np.clip((np.log(np.clip(Z,1,9000))-np.log(pus))/2.2,0,1)*.78)[...,None];s2=s2*(1-hz)+(KG*np.float32([.86,.93,.98]))*hz
    R=s2*a+G*(1-a)
    # pigment dokusu: büyük leke + tanecik + kâğıt lifi (çarpan)
    lek=gurultu(h,w,170*k,t+3,5);tan=gurultu(h,w,4*k+1,t+4,2);R*=(1+.050*lek+.016*tan)[...,None];R=R*(KG/np.float32([.955,.915,.835]))**1.2
    # boya kenarı koyulaşması
    bb=cv2.GaussianBlur(R,(0,0),7*k);R=np.clip(R+(R-bb)*.38,0,1)
    # --- mürekkep ---
    Zl=np.log(np.clip(Z,.1,4000));Zl[a[...,0]<.5]=8.4
    def kay(x,d):return np.maximum(np.abs(x-np.roll(x,d,0)),np.abs(x-np.roll(x,d,1)))
    ez=np.zeros((h,w),np.float32)
    # ikinci türev: eğik düzlemde yanlış çizgi yok
    for ax in(0,1):ez=np.maximum(ez,np.abs(2*Zl-np.roll(Zl,1,ax)-np.roll(Zl,-1,ax)))
    en=np.zeros_like(ez)
    for ax in(0,1):en=np.maximum(en,1-np.clip((N*np.roll(N,1,ax)).sum(2),-1,1))
    ei=(kay(I,1)>.5).astype(np.float32)
    uz=np.clip(1-(Zl-uz0)/1.25,.14,1)      # uzakta çizgi hafifler
    dis=np.clip(ez*34/(1+0*uz)-.25,0,1);ic=np.clip(en*2.0-.22,0,1)
    ci=np.maximum(dis,ei*.9);r1=max(1,1.45*k)
    ci=cv2.dilate(ci,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(max(1,int(round(kal*k))),)*2));ci=cv2.GaussianBlur(ci,(0,0),.75*k+.15);ic=cv2.GaussianBlur(ic,(0,0),.62*k+.12)
    # el titremesi + baskı değişimi + taşan ikinci çizgi
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    def titre(x,q,t2):return cv2.remap(x,X+gurultu(h,w,70*k,t2,2)*q*k,Y+gurultu(h,w,70*k,t2+1,2)*q*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    bas=np.clip(.86+.30*gurultu(h,w,60*k,t+8,3),.35,1.1)
    ink=np.maximum(titre(ci,1.6,41)*1.0,titre(ic,1.4,43)*.72)*bas*uz;ink=np.maximum(ink,titre(ci,4.2,47)*.30*uz)
    # gölgede çapraz tarama
    gol=np.clip((.40-L)/.25,0,1)*a[...,0];p=7.5*k;u=(X*.62+Y*.78)+gurultu(h,w,90*k,77,2)*5*k
    tar=np.clip(1.25-np.abs((u%p)-p/2)/(.85*k),0,1)*gol*.34;u2=(X*.8-Y*.6)+gurultu(h,w,90*k,79,2)*5*k;tar=np.maximum(tar,np.clip(1.25-np.abs((u2%p)-p/2)/(.8*k),0,1)*np.clip((.24-L)/.16,0,1)*a[...,0]*.34)
    ink=np.clip(np.maximum(ink,tar*uz),0,1)[...,None]
    KR=np.float32([.155,.105,.085])*(.45 if gece else 1);R=R*(1-ink*.90)+KR*ink*.90
    ciz=KG*(1-ink*.82)+np.float32([.22,.17,.15])*ink*.82
    f=lambda x:cv2.cvtColor((np.clip(x,0,1)*255).astype(np.uint8),cv2.COLOR_RGB2BGR)
    return f(R),f(ciz),I
if __name__=='__main__':
    for ad in sys.argv[1:]:
        r,c,i=boya(f'exr/{ad}.exr',ad in('N','Y'),**(dict(uz0=5.15,kal=2.6,pus=230) if ad in('U','V') else dict(uz0=3.9,pus=230) if ad[0]=='Q' else {}));cv2.imwrite(f'{ad}.png',r,[16,1]);cv2.imwrite(f'{ad}_c.png',c,[16,1]);np.save(f'{ad}_id.npy',np.rint(i).astype(np.uint8))
