"""Özgün duvar resmi dokusu (kodla çizilir, gerçek bir freskin kopyası değildir): üç kuşak, haleli figürler, yıpranma. python3 fresk.py cikti.jpg"""
import numpy as np,cv2,sys,math
W,H=2100,1300;S=2;I=np.zeros((H*S,W*S,3),np.uint8);r=np.random.default_rng(6);C=lambda h:tuple(int(h[i:i+2],16) for i in(4,2,0))
def P(p,c):cv2.fillPoly(I,[np.int32(np.float32(p)*S*8)],C(c),cv2.LINE_AA,3)
def E(x,y,a,b,c,k=-1,ac=0):cv2.ellipse(I,(int(x*S),int(y*S)),(int(a*S),int(b*S)),ac,0,360,C(c),k if k<0 else k*S,cv2.LINE_AA)
def Z(p,c,w):cv2.polylines(I,[np.int32(np.float32(p)*S*8)],False,C(c),int(w*S),cv2.LINE_AA,3)
REN=('8c2f22','2f5a57','b07a2c','5a3552','35507c','7c4a22')
def aziz(x,y,s,c1,c2,yas=0,kanat=0,yon=0):   # y: ayak ucu; boy ~ 7s
    q=lambda a,b:(x+a*s,y-b*s)
    if kanat:
        for e in(-1,1):P([q(e*.5,5.2),q(e*1.9,5.9),q(e*2.2,4.),q(e*1.7,1.6),q(e*1.0,3.)],'b9905a');[Z([q(e*.7,4.9-.3*i),q(e*(2.05-.08*i),4.6-.6*i)],'7a5228',2) for i in range(5)]
    P([q(-1.05,.1),q(-1.15,2.),q(-.95,4.4),q(-.4,5.05),q(.4,5.05),q(.95,4.4),q(1.15,2.),q(1.05,.1)],c1);P([q(-.35,5.),q(-1.0,4.3),q(-1.12,2.2),q(-.2,1.0),q(.75,2.7),q(.5,4.4)],c2)
    for i in range(4):Z([q(-.75+.45*i,.2),q(-.6+.36*i,2.4),q(-.35+.22*i,4.2)],'2a1c18',2)
    P([q(-.55,.1),q(-.15,.1),q(-.2,-.16),q(-.7,-.12)],'3a241a');P([q(.15,.1),q(.55,.1),q(.7,-.12),q(.2,-.16)],'3a241a')
    E(*q(0,6.0),1.05*s,1.05*s,'d9a441');E(*q(0,6.0),1.05*s,1.05*s,'6b2418',3);E(*q(0,5.9),.60*s,.72*s,'4a2c1c' if not yas else 'cfc6b6');E(*q(yon*.06,5.82),.42*s,.58*s,'c99566')
    if yas:P([q(-.4,5.7),q(.4,5.7),q(.25,4.75),q(0,4.55),q(-.25,4.75)],'cfc6b6');E(*q(0,5.55),.13*s,.05*s,'8a3b2c')
    else:Z([q(-.12,5.52),q(.12,5.52)],'8a3b2c',3)
    for e in(-1,1):E(*q(e*.17+yon*.05,5.92),.09*s,.045*s,'f0e2c8');E(*q(e*.17+yon*.05,5.92),.045*s,.045*s,'1e1410');Z([q(e*.07,6.06),q(e*.29,6.05)],'2a1c18',3)
    Z([q(0,5.92),q(.04,5.68)],'8a5a3a',2);P([q(.2,3.5),q(.75,4.2),q(.95,3.9),q(.5,3.1)],c1);E(*q(.62,4.05),.17*s,.2*s,'c99566');P([q(-.75,3.0),q(-.15,3.1),q(-.18,3.85),q(-.78,3.75)],'d9a441');Z([q(-.75,3.0),q(-.15,3.1),q(-.18,3.85),q(-.78,3.75),q(-.75,3.0)],'5a2a18',2)
def pano(x0,y0,x1,y1,zem):
    P([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],'7a2a1c');m=9;P([(x0+m,y0+m),(x1-m,y0+m),(x1-m,y1-m),(x0+m,y1-m)],'e2cfa0');m=14;P([(x0+m,y0+m),(x1-m,y0+m),(x1-m,y1-m),(x0+m,y1-m)],zem);P([(x0+m,y1-m-(y1-y0)*.20),(x1-m,y1-m-(y1-y0)*.20),(x1-m,y1-m),(x0+m,y1-m)],'8c7a44')
I[:]=C('b89a6a');k=0
for j,(ya,yb,n) in enumerate(((20,420,6),(430,860,5),(870,1280,9))):
    for i in range(n):
        x0,x1=15+i*(W-30)/n,15+(i+1)*(W-30)/n;pano(x0,ya,x1,yb,('27406b','34558a','27406b')[j]);c=(x0+x1)/2;k+=1;A=REN[k%6];B=REN[(k*2+3)%6]
        if j==2:aziz(c,yb-34,46,A,B,k%2,0,(-1,1)[k%2])
        elif i%3==1:   # oturan ana figür ve iki melek
            P([(c-80,yb-60),(c-70,ya+150),(c+70,ya+150),(c+80,yb-60)],'b07a2c');[Z([(c-74,ya+170+40*q),(c+74,ya+170+40*q)],'6b4a1c',3) for q in range(4)];aziz(c,yb-40,48,'5a2436','2f4a78');aziz(c+13,yb-150,20,'c98a3a','a04a2a');[aziz(c+e*128,yb-42,36,B,A,0,1,-e) for e in(-1,1)]
        elif i%3==0:[aziz(c+(q-1)*92,yb-40-(q%2)*10,42,REN[(k+q)%6],REN[(k+2*q+3)%6],q%2,0,1-q) for q in range(3)]
        else:   # dağ, mağara ve figürler
            P([(x0+16,yb-90),(c-60,ya+110),(c,ya+180),(c+70,ya+80),(x1-16,yb-100)],'a08a5a');E(c+30,yb-130,62,80,'1e1a1c');aziz(c+30,yb-66,26,'d9c9a4','c98a3a');[aziz(c+e*105,yb-38,38,A,B,int(e>0),0,-e) for e in(-1,1)]
I=cv2.resize(I,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
def g(s):return cv2.resize(r.standard_normal((H//s+2,W//s+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
n=g(170)+.6*g(60)+.35*g(20);m=np.clip((n-1.25)*4,0,1)[...,None];I=I*(1-m)+np.float32([140,172,196])*m;n=g(25)+.7*g(8);m=np.clip((n-1.75)*5,0,1)[...,None]*.8;I=I*(1-m)+np.float32([150,180,200])*m;I*=(1+.06*g(120)[...,None]+.03*g(5)[...,None])
cv2.imwrite(sys.argv[1],np.clip(I,0,255).astype(np.uint8),[1,92])
