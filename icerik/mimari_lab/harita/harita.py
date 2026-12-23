"""Mimari Lab harita motoru: konturlu, kabartmalı harita (Natural Earth, kamu malı). ciz(W,H,merkez,genişlik°) -> BGR kare"""
import json,math,numpy as np,cv2,cairocffi as C,os
from PIL import Image,ImageDraw,ImageFont
Image.MAX_IMAGE_PIXELS=None
D=os.path.dirname(os.path.abspath(__file__));my=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
INK=(.086,.078,.118)
SEHIR=[('ORDU-BALIK',102.66,47.43,'bugün Moğolistan','Uygur Kağanlığı'),('BALASAGUN',75.25,42.75,'bugün Kırgızistan','Karahanlılar'),('GAZNE',68.42,33.55,'bugün Afganistan','Gazneliler'),('NİŞABUR',58.80,36.21,'bugün İran','Büyük Selçuklu'),('REY',51.44,35.59,'bugün İran','Büyük Selçuklu'),('İSFAHAN',51.68,32.66,'bugün İran','Büyük Selçuklu'),('MERV',62.19,37.66,'bugün Türkmenistan','Büyük Selçuklu'),('İZNİK',29.72,40.43,'Türkiye','Anadolu Selçuklu'),('KONYA',32.48,37.87,'Türkiye','Anadolu Selçuklu'),('BURSA',29.06,40.18,'Türkiye','Osmanlı'),('EDİRNE',26.56,41.68,'Türkiye','Osmanlı'),('İSTANBUL',28.97,41.01,'Türkiye','Osmanlı'),('ANKARA',32.86,39.93,'Türkiye','Türkiye Cumhuriyeti')]
ULKE=[('MOĞOLİSTAN',104,45.4),('ÇİN',96,37.5),('RUSYA',95,55),('KAZAKİSTAN',67,48.6),('KIRGIZİSTAN',74.6,41.2),('ÖZBEKİSTAN',63.6,41.8),('TÜRKMENİSTAN',58.6,39.4),('AFGANİSTAN',65.6,32.2),('PAKİSTAN',68.5,28.6),('HİNDİSTAN',77.5,26),('İRAN',55.8,31.2),('IRAK',43.6,32.6),('SURİYE',38.6,35.1),('TÜRKİYE',35.6,38.9),('YUNANİSTAN',21.8,39.5),('BULGARİSTAN',25,42.75),('UKRAYNA',32,49),('SUUDİ ARABİSTAN',44,25)]
DENIZ=[('Karadeniz',34.5,43.4),('Hazar Denizi',50.8,41.6),('Akdeniz',30.2,34.6),('Marmara',28.15,40.72),('Ege',25.2,38.6),('Basra Körfezi',51.3,27)]
V=json.load(open(f'{D}/veri.json'));VR={}
for k in('10m','50m'):
    for l in V[k]['kara']:
        x=[p[0] for p in l]
        if max(x)-min(x)>300:
            for p in l:p[0]+=360 if p[0]<-100 else 0
for k in('10m','50m'):
    VR[k]={n:[(lambda a:(a,a.min(0),a.max(0)))(np.array([[x,my(y)] for x,y in l])) for l in V[k][n]] for n in('kara','sinir')}
UL={k:[(lambda a:(a,a.min(0),a.max(0)))(np.array([[x,my(y)] for x,y in l])) for l in v] for k,v in V['ulke'].items()}
# zemin dokusu: 5..130 D, 5..68 K ; 30 px/derece
R0,R1,PX=-8,140,30;Y0,Y1=my(-32),my(76)
_z=f'{D}/zemin.png'
if not os.path.exists(_z):
    im=np.array(Image.open(f'{D}/bd/mpl_toolkits/basemap_data/shadedrelief.jpg').convert('RGB'));h=int((Y1-Y0)*PX);w=(R1-R0)*PX
    yy=Y1-(np.arange(h)+.5)/PX;la=np.degrees(2*np.arctan(np.exp(np.radians(yy)))-np.pi/2);mx=((R0+(np.arange(w)+.5)/PX)+180)*30-.5;m1=((90-la)*30-.5)
    a=cv2.remap(im,np.repeat(mx[None].astype(np.float32),h,0),np.repeat(m1[:,None].astype(np.float32),w,1),cv2.INTER_CUBIC).astype(np.float32)/255
    L=a.mean(2);kr=(a[...,2]<a[...,1]+.015).astype(np.float32);kr=cv2.erode(kr,np.ones((3,3)));bl=lambda q,g:cv2.GaussianBlur(q*kr,(0,0),g)/(cv2.GaussianBlur(kr,(0,0),g)+1e-3);buy=bl(L,14);L=np.where(kr>0,L,buy);hs=(L-buy)*2.6;kur=np.clip((bl(a[...,0]-a[...,1],5)+.012)*16,0,1)[...,None]
    yes=np.array([.62,.81,.40]);col=np.array([.93,.79,.50]);dag=np.array([.80,.62,.40]);r=yes*(1-kur)+col*kur
    s=cv2.GaussianBlur(np.abs(L-buy),(0,0),7);k=np.clip(s*22-.35,0,1)[...,None]*.55;r=r*(1-k)+dag*k
    q=np.round(np.clip(hs,-.3,.3)*18)/18*.55+np.clip(hs,-.3,.3)*.45;r=np.clip(r*(1+q[...,None]),0,1);Image.fromarray((r*255).astype(np.uint8)).save(_z)
ZM=cv2.imread(_z)
def font(s,w=800,_f={}):
    if (s,w) not in _f:f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf',s);f.set_variation_by_axes([w]);_f[s,w]=f
    return _f[s,w]
def ciz(W,H,lon,lat,gen,ol=1.,yazi=True,vurgu=None,gizle=()):
    """gen: genişlik (derece). ol: çizgi ölçeği"""
    s=W/gen;cy=my(lat);X=lambda x:(x-lon)*s+W/2;Y=lambda y:(cy-y)*s+H/2;k='10m' if gen<30 else '50m'
    M=np.array([[s/PX,0,X(R0)],[0,s/PX,Y(Y1)]],np.float64);z=cv2.warpAffine(ZM,M,(W,H),flags=cv2.INTER_CUBIC if s>PX else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    sf=C.ImageSurface(C.FORMAT_ARGB32,W,H);c=C.Context(sf);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    x0,x1,y0,y1=lon-gen/2-1,lon+gen/2+1,cy-H/s/2-1,cy+H/s/2+1
    def yol(L,kapa):
        c.new_path()
        for a,mn,mxx in L:
            if mxx[0]<x0 or mn[0]>x1 or mxx[1]<y0 or mn[1]>y1:continue
            p=np.column_stack([X(a[:,0]),Y(a[:,1])]);d=np.abs(np.diff(p,axis=0)).sum(1);t=np.floor(np.concatenate([[0],np.cumsum(np.minimum(d,50))])/1.3);p=p[np.concatenate([[True],np.diff(t)>0])]
            if len(p)<3:continue
            c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]]
            if kapa:c.close_path()
    c.set_source_rgb(.235,.655,.80);c.paint();yol(VR[k]['kara'],1);kp=c.copy_path()
    for g,r in((46,(.33,.73,.85)),(28,(.47,.81,.89)),(13,(.66,.90,.93))):c.set_line_width(g*ol);c.set_source_rgb(*r);c.stroke_preserve()
    zz=np.dstack([z,np.full((H,W),255,np.uint8)]);zs=C.ImageSurface.create_for_data(bytearray(zz.tobytes()),C.FORMAT_ARGB32,W,H,W*4)
    c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.clip();c.set_source_surface(zs);c.paint();c.restore()
    if vurgu:
        yol(UL[vurgu],1);c.set_source_rgba(1,.93,.35,.33);c.fill()
    yol(VR[k]['sinir'],0);c.set_dash([9*ol,7*ol]);c.set_line_width(2.2*ol);c.set_source_rgba(*INK,.42);c.stroke();c.set_dash([])
    if vurgu:yol(UL[vurgu],1);c.set_line_width(4*ol);c.set_source_rgba(.85,.29,.23,.85);c.stroke()
    c.new_path();c.append_path(kp);c.set_line_width(3.6*ol);c.set_source_rgb(*INK);c.stroke()
    f=np.frombuffer(sf.get_data(),np.uint8).reshape(H,sf.get_stride()//4,4)[:,:W,:3].copy()
    if yazi:
        im=Image.fromarray(f[...,::-1]);d=ImageDraw.Draw(im,'RGBA')
        for t,x,y in ULKE:
            if t in gizle:continue
            a,b=X(x),Y(my(y));n=int((21 if gen>14 else 25)*ol)
            if -150<a<W+150 and -20<b<H+20:d.text((a,b),' '.join(t) if gen<40 else t,font=font(n,750),fill=(40,34,52,150),anchor='mm')
        if gen<60:
            for t,x,y in DENIZ:
                a,b=X(x),Y(my(y))
                if (t in('Marmara','Ege') and gen>16):continue
                if -150<a<W+150 and -20<b<H+20:d.text((a,b),t,font=font(int(22*ol),650),fill=(255,255,255,220),anchor='mm')
        f=np.array(im)[...,::-1].copy()
    return f,(lambda lo,la:(X(lo),Y(my(la)))),s
def rota(f,P,ol,son=1.,renk=(45,60,226)):
    """P: ekran noktaları; son: son parçanın çizilen oranı. Yaylı kesikli yol"""
    I=lambda p:(int(p[0]*8),int(p[1]*8))
    for i in range(len(P)-1):
        a,b=np.array(P[i],float),np.array(P[i+1],float);d=b-a;L=np.hypot(*d)
        if L<2:continue
        n=np.array([d[1],-d[0]])/L*L*.14*(1 if d[0]<0 else -1);u=son if i==len(P)-2 else 1.;m=max(3,int(L/3));t=np.linspace(0,1,m+1);t=t[t<=u+1e-6][:,None]
        if len(t)<2:continue
        q=(1-t)**2*a+2*t*(1-t)*(a+b+2*n)/2+t*t*b;pts=(q*8).astype(np.int32).reshape(-1,1,2)
        cv2.polylines(f,[pts],False,(30,20,22),max(1,int(13*ol)),cv2.LINE_AA,3);cv2.polylines(f,[pts],False,(255,255,255),max(1,int(9*ol)),cv2.LINE_AA,3)
        st=max(1,int(16*ol/3));
        for j in range(0,len(pts)-1,st):
            if (j//st)%2==0:cv2.polylines(f,[pts[j:j+st+1]],False,renk,max(1,int(5.5*ol)),cv2.LINE_AA,3)
def pin(f,x,y,no,ol,r=17,renk=(45,60,226)):
    if not(-60<x<f.shape[1]+60 and -60<y<f.shape[0]+60):return f
    I=(int(x*8),int(y*8));cv2.circle(f,I,int((r+6)*8*ol),(30,20,22),-1,cv2.LINE_AA,3);cv2.circle(f,I,int((r+3)*8*ol),(255,255,255),-1,cv2.LINE_AA,3);cv2.circle(f,I,int(r*8*ol),renk,-1,cv2.LINE_AA,3)
    im=Image.fromarray(f[...,::-1]);ImageDraw.Draw(im).text((x,y-ol*.5),str(no),font=font(max(8,int(r*1.18*ol)),850),fill=(255,255,255),anchor='mm');return np.array(im)[...,::-1].copy()
def etiket(f,t,x,y,ol,renk,b=38,alt=None,o=1.):
    s=int(b*ol);w=int(max(font(s,800).getlength(t),font(int(s*.62),700).getlength(alt) if alt else 0))+int(50*ol);h=int(s*(2.45 if alt else 1.7));S=3;i=Image.new('RGBA',(w*S,h*S));d=ImageDraw.Draw(i);k=S*ol;rr=int(min(h,s*1.7)*S/2)
    for e,q in((0,(22,20,30,255)),(3,(255,255,255,255)),(8,tuple(renk)+(255,))):d.rounded_rectangle((e*k,e*k,w*S-1-e*k,h*S-1-e*k),max(1,rr-e*k),fill=q)
    i=i.resize((w,h),Image.LANCZOS);d=ImageDraw.Draw(i);d.text((w/2,(h*.36 if alt else h/2)-1),t,font=font(s,800),fill=(255,255,255),anchor='mm')
    if alt:d.text((w/2,h*.71),alt,font=font(int(s*.62),700),fill=(255,255,255),anchor='mm')
    a=np.array(i);im=Image.fromarray(f[...,::-1]);
    if o<1:a[...,3]=(a[...,3]*o).astype(np.uint8);i=Image.fromarray(a)
    im.paste(i,(int(x-w/2),int(y-h/2)),i);return np.array(im)[...,::-1].copy(),w,h
