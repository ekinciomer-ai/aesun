from harita import *
W,H=1440,2560;K=np.full((H,W,3),(222,240,247),np.uint8);ol=1.0
def kart(g,x,y):
    h,w=g.shape[:2];m=np.zeros((h,w),np.uint8);r=34;cv2.rectangle(m,(r,0),(w-r,h),255,-1);cv2.rectangle(m,(0,r),(w,h-r),255,-1);[cv2.circle(m,p,r,255,-1,cv2.LINE_AA) for p in((r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1))]
    cv2.rectangle(K,(x+r,y-6),(x+w-r,y+h+6),(30,20,22),-1);cv2.rectangle(K,(x-6,y+r),(x+w+6,y+h-r),(30,20,22),-1);[cv2.circle(K,(x+a,y+b),r+6,(30,20,22),-1,cv2.LINE_AA) for a,b in((r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1))]
    a=m[...,None]/255.;K[y:y+h,x:x+w]=(g*a+K[y:y+h,x:x+w]*(1-a)).astype(np.uint8)
RK={'Uygur Kağanlığı':(217,105,74),'Karahanlılar':(47,140,155),'Gazneliler':(140,92,180),'Büyük Selçuklu':(226,75,60),'Anadolu Selçuklu':(63,143,208),'Osmanlı':(63,157,107),'Türkiye Cumhuriyeti':(200,30,45)}
# genel harita
g,P,_=ciz(1340,800,65.2,41.6,87,.8,gizle=('MOĞOLİSTAN','TÜRKİYE','BULGARİSTAN','YUNANİSTAN','KIRGIZİSTAN','TÜRKMENİSTAN','AFGANİSTAN','SURİYE'));pt=[P(a[1],a[2]) for a in SEHIR];rota(g,pt[:8],.85)
of={0:(-10,62),1:(40,-56),2:(58,56),3:(-30,-52),4:(-62,-46),5:(-42,60),6:(50,-50)}
for i in range(7):
    x,y=pt[i];g=pin(g,x,y,i+1,1,18,RK[SEHIR[i][4]][::-1]);g,_,_=etiket(g,SEHIR[i][0],x+of[i][0],y+of[i][1],.8,RK[SEHIR[i][4]],30)
a,b=P(25.6,42.6);c,d=P(34.2,37);cv2.rectangle(g,(int(a),int(b)),(int(c),int(d)),(30,20,22),7,cv2.LINE_AA);cv2.rectangle(g,(int(a),int(b)),(int(c),int(d)),(255,255,255),3,cv2.LINE_AA);g,_,_=etiket(g,'8–13 aşağıda',(a+c)/2+18,d+34,.8,(52,56,72),26)
kart(g,50,300)
g,P,_=ciz(1340,700,29.95,39.62,11.2,1.,gizle=('TÜRKİYE',));pt=[P(q[1],q[2]) for q in SEHIR];rota(g,[(1420,250)]+pt[7:],1.)
of={7:(116,38),8:(-118,0),9:(-30,76),10:(20,72),11:(130,-46),12:(60,70)}
for i in range(7,13):
    x,y=pt[i];g=pin(g,x,y,i+1,1,22,RK[SEHIR[i][4]][::-1]);g,_,_=etiket(g,SEHIR[i][0],x+of[i][0],y+of[i][1],1,RK[SEHIR[i][4]],32)
kart(g,50,1150)
im=Image.fromarray(K[...,::-1]);d=ImageDraw.Draw(im);d.text((W/2,112),'TÜRK DEVLETLERİNİN BAŞKENTLERİ',font=font(66,880),fill=(22,20,30),anchor='mm');d.text((W/2,212),"Ötüken'den Ankara'ya 13 başkent, sırasıyla",font=font(42,650),fill=(90,80,95),anchor='mm')
K=np.array(im)[...,::-1].copy()
for i,q in enumerate(SEHIR):
    x=90+(i//7)*690;y=1932+(i%7)*82;K=pin(K,x+20,y,i+1,1,24,RK[q[4]][::-1]);im=Image.fromarray(K[...,::-1]);d=ImageDraw.Draw(im);d.text((x+64,y-17),q[0],font=font(34,850),fill=(22,20,30),anchor='lm');d.text((x+64,y+19),q[4]+(' · '+q[3] if q[3]!='Türkiye' else ''),font=font(25,620),fill=(90,80,95),anchor='lm');K=np.array(im)[...,::-1].copy()
im=Image.fromarray(K[...,::-1]);ImageDraw.Draw(im).text((W/2,2512),'Bugünkü sınırlar gösterilmiştir. Harita verisi: Natural Earth',font=font(23,600),fill=(120,110,125),anchor='mm');im.save('Baskentler_haritasi.jpg',quality=94)
