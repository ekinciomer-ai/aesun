AC=float(T[1]); T=T[1:]; D=D[1:]
import re
Z=[dict(z,b=z['b']+AC,s=z['s']+AC) for z in json.load(open('zaman.json'))['K']]
def nr(s): return re.sub(r'[^a-zçğıöşü0-9]','',s.replace('İ','i').replace('I','ı').lower())
def an(i,k,y=.5,n=0):
    c=0
    for w in Z:
        if T[i]-.05<=w['b']<T[i+1] and nr(w['k']).startswith(k):
            if c==n: return w['b']
            c+=1
    return T[i]+D[i]*y
def zarf(q,a,b): return np.minimum(1,q/a)*np.minimum(1,(q[-1]-q)/b)
def kagit_(t,d=.4,g=.3): ekle(vur(88,.16),t+d*.6,g*.7)
def yan(t,g=.3): ekle(vur(58,.7),t+.05,g*.9)
def damga(t,g=.8): ekle(vur(66,.5),t,g); ekle(vur(140,.12),t,g*.5)
def nal1(t,g,p=0): q=tt(.07); ekle((np.sin(2*np.pi*R.uniform(170,230)*q)+.6*np.sin(2*np.pi*R.uniform(420,540)*q))*np.exp(-q*75),t,g*1.25,p)
def nal(t0,d,g,hiz=.42,n=1):
    for a in range(n):
        z=R.uniform(0,.2)
        while z<d-.1:
            k=min(1,z/.25)*min(1,(d-z)/.35)
            for o in(0,.09,.18): nal1(t0+z+o+R.uniform(-.008,.008),g*k*R.uniform(.7,1.1)*(1.2 if o==.18 else 1),R.uniform(-.5,.5) if n>1 else 0)
            z+=hiz*R.uniform(.96,1.04)
def ruzgar(*a,**k): pass
def kalabalik(t0,d,g):
    q=tt(d); x=np.zeros(len(q))
    for i in range(26):
        f=R.uniform(170,420); v=np.cumsum(f*(1+.05*np.sin(2*np.pi*R.uniform(3,6)*q+i)+.12*np.sin(2*np.pi*R.uniform(.4,1)*q+i*2)))/SR
        s=((v%1)*2-1)*(.5+.5*np.sin(2*np.pi*R.uniform(.7,2.2)*q+i*3))**2; x+=bant(s,R.uniform(450,750),R.uniform(1100,2300))
    ekle((x*.18)*zarf(q,.35,.5),t0,g)
def tren(t0,d,g):
    z=0
    while z<d: q=tt(.2); ekle(bant(R.normal(0,1,len(q)),60,320)*np.exp(-q*17)*1.6*np.minimum(1,q/.01),t0+z,g*(1-.4*z/d)); z+=.24+.10*z/d
def duduk(t0,g): q=tt(1.0); ekle(sum(np.sin(2*np.pi*f*q+.6*np.sin(2*np.pi*5*q))for f in(392,466,587))/3*zarf(q,.08,.35),t0,g)
def mars(t0,d,g):
    z=0
    while z<d: q=tt(.13); ekle(bant(R.normal(0,1,len(q)),90,900)*np.exp(-q*30)*1.5,t0+z,g*min(1,z/.3+.4)*min(1,(d-z)/.4)); z+=.419
def cirt(*a,**k): pass
for i in range(1,10): yan(T[i],.42)
# 0
ekle(vur(48,1.2),AC+.02,.5); a=an(0,'kimine',.2); b=an(0,'kimine',.6,1); ekle(vur(44,1.4),a,.7); kalabalik(a+.1,b-a-.1,.2); ekle(vur(40,1.8),b,.7)
# 1
kalabalik(T[1]+.1,2.6,.2)
for k in range(4): ekle(vur(56,.7),T[1]+.1+k*.8,.45)
s=an(1,'savaş',.5)-.1; o=an(1,'osmanlının',.72)-.1
for k in range(3): ekle(vur(42,1.0),s+.15+k*.35,.65,(k-1)*.4)
for k in range(12): ekle(vur(130,.08),o+.05+k*.09,.18)
ekle(vur(60,.7),o+1.15,.5)
# 2
kagit_(T[2]+.05,.4,.5); b=an(2,'yabancı',.42)-.12; damga(an(2,'imzalandı',.3)+.2,.5)
for q0 in(b+.1,b+1.3): q=tt(1.3); ekle((np.sin(2*np.pi*92*q)+.6*np.sin(2*np.pi*138*q)+.3*np.sin(2*np.pi*184*q))*zarf(q,.15,.4)*.5,q0,.30)
ekle(vur(38,1.8),b,.7)
# 3
ekle(vur(66,.5),T[3]+.1,.5); kagit_(T[3]+.1,.4,.5); ekle(vur(80,.3),an(3,'anadoluya',.35),.5); damga(an(3,'onayladı',.5),.9)
for q in(an(3,'kimine',.58),an(3,'kimine',.8,1)): ekle(vur(80,.3),q-.05,.45)
kalabalik(an(3,'kimine',.58),T[4]-an(3,'kimine',.58),.14)
# 4
ekle(vur(40,1.6),T[4]+.05,.85); f=an(4,'direnişçilere',.5)-.12; k4=an(4,'üzerlerine',.76)-.12
for k in range(6): ekle(vur(70,.25),T[4]+.3+k*.22,.25)
for k in range(5): kagit_(f+.05+k*.35,.3,.35)
ekle(vur(50,1.0),f,.6)
z=k4
while z<T[5]-.1: ekle(vur(64,.2),z,.5); ekle(vur(110,.1),z+.03,.2); z+=.45
# 5
ekle(vur(38,1.8),T[5]+.05,.8); kagit_(T[5]+.15,.4,.5); damga(an(5,'onayladı',.8),1.0)
# 6
for k in range(5): ekle(vur(58,.45),T[6]+.15+k*.16,.55,(k-2)*.25)
s=an(6,'saltanat',.35)-.12; kalabalik(s,an(6,'ama',.6)-s,.2); ekle(vur(44,1.0),an(6,'ama',.6)-.1,.5); damga(an(6,'tasdik',.85),.8)
# 7
ekle(vur(40,1.8),T[7]+.05,.7); damga(an(7,'kaldırıldı',.3),.95); b=an(7,'on',.42)-.12
for q0 in(b+.2,an(7,'istanbuldan',.8)): q=tt(1.7); ekle((np.sin(2*np.pi*84*q)+.6*np.sin(2*np.pi*126*q)+.3*np.sin(2*np.pi*168*q))*zarf(q,.2,.5)*.5,q0,.34)
# 8
for q in(T[8]+.4,T[8]+.95): ekle(vur(90,.25),q,.4)
damga(an(8,'kaçındı',.8),.6); b=an(8,'san',.3)-.12; o=an(8,'borcu',.5); h=an(8,'haciz',.6)-.12
ekle(vur(60,.6),b,.4); kalabalik(o-.9,h-o+.9,.22); ekle(vur(42,1.6),h,.75); damga(h+.8,.85)
# 9
for k,yy in(('kahraman',.18),('hain',.36),('ikisi',.58)): ekle(vur(95,.22),an(9,k,yy),.6)

# açılış: kös, ışık değişimi, kamera girişi
_a=json.load(open('acilis.json'))['A']
for t,g in((.02,.9),(_a['kah']-.05,.6),(_a['hain']-.05,.75),(_a['on'],.6),(_a['dosya']-.1,.7)): ekle(vur(52,1.1),t,g); ekle(bant(R.normal(0,1,int(.12*SR)),120,900)*np.exp(-tt(.12)*40),t,g*.5)
for j in range(10): ekle(vur(150,.12),.05+j*.05,.16,(j%3-1)*.5)
kalabalik(.3,_a['dosya']-.4,.09)
ruzgar(_a['dosya'],AC-_a['dosya'],.10,120,500)

fx[:]=sosfilt(butter(4,2400,'low',fs=SR,output='sos'),fx,axis=0)
