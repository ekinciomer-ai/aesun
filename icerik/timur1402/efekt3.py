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
ekle(vur(48,1.2),AC+.02,.5); a=an(0,'taşkent',.18); b=an(0,'anadolu',.58); ekle(vur(70,.5),a,.5); kalabalik(a+.1,b-a-.1,.22); ekle(vur(42,1.6),b,.85); ekle(vur(50,.9),b+.7,.35)
# 1
b1=an(1,'gençliğinde',.42)
for k in range(3): ekle(vur(110,.14),T[1]+.5+k*.16,.2)
for k,y in(('gençliğinde',.42),('kolundan',.6),('bacağından',.7)): ekle(vur(85,.3),an(1,k,y),.5)
z=an(1,'aksak',.9)-.2; s=0
while z<T[2]-.1: nal1(z,.26 if s%2 else .4); z+=.36 if s%2 else .55; s+=1
# 2
kalabalik(T[2]+.1,D[2]-.2,.3)
for k in range(4): ekle(vur(56,.7),T[2]+.1+k*1.15,.55); ekle(vur(80,.25),T[2]+.1+k*1.15+.32,.3)
# 3
A=[an(3,k,y) for k,y in(('bağdat',.4),('delhi',.5),('halep',.6),('şam',.7))]
nal(T[3]+.4,A[0]-T[3]-.3,.3,.42,2)
for q in A: ekle(vur(66,.4),q-.02,.6); nal(q+.1,.5,.24,.36)
damga(an(3,'şehirler',.8),.8)
# 4
o=an(4,'kılıçtan',.38); y=an(4,'sivas',.68)-.15
z=o-.1
while z<y-.2: ekle(vur(46,.6),z,.5); z+=.92
for k in range(14): qq=tt(.09); ekle(np.sin(2*np.pi*(120-3*k)*qq)*np.exp(-qq*30)*1.2,o-.1+k*.15,.26,(k%4-1.5)*.4)
ekle(vur(38,1.8),an(4,'yetmiş',.6),.8); ekle(vur(44,1.4),y,.6); damga(an(4,'kurtulamadı',.92),.95)
# 5
b5=an(5,'bin',.4)-.12; s5=an(5,'padişah',.85)-.1; ekle(vur(40,1.6),T[5]+.05,.9); ekle(vur(48,1.0),an(5,'yıldırım',.2),.5)
nal(b5,s5-b5,.44,.42,4); kalabalik(b5,s5-b5+.4,.4)
for k in range(5): ekle(vur(60,.6),b5+k*.62,.5)
damga(an(5,'esir',.95),.95)
# 6
kalabalik(T[6],D[6],.22)
for k in range(11): ekle(vur(150,.1),an(6,'bir',.35)-.3+k*.082,.3)
ekle(vur(60,.6),an(6,'bir',.35)+.62,.6)
# 7
for q in(T[7]+.1,an(7,'kimine',.5,1)): qq=tt(.5); ekle(np.sin(2*np.pi*np.cumsum(190+60*np.sin(2*np.pi*3*qq))/SR)*zarf(qq,.1,.3)*(.4+.6*np.sin(2*np.pi*31*qq)**2),q,.07); ekle(vur(80,.3),q+.12,.4)
# 8
b=an(8,'torunu',.3)-.12; c=an(8,'bin',.48)-.12; e8=an(8,'bin',.68,1)-.12; z=T[8]+.2; s=0
while z<b-.1: q=tt(.1); ekle((np.sin(2*np.pi*(880 if s%2 else 760)*q)+.5*np.sin(2*np.pi*1420*q))*np.exp(-q*55),z,.10,(-1)**s*.4); z+=.31; s+=1
kalabalik(T[8]+.1,b-T[8],.14)
for k in range(6): q=tt(.7); ekle(np.sin(2*np.pi*(523,587,659,784,880,1046)[k]*q)*np.exp(-q*6),b+.3+k*.25,.05,(k%3-1)*.4)
ekle(vur(40,1.8),c+.1,.7); ekle(vur(40,1.8),an(8,'öldü',.6),.6)
q=tt(1.1); ekle(bant(R.normal(0,1,len(q)),50,260)*zarf(q,.2,.3)*(.6+.4*np.sin(2*np.pi*13*q))*1.3,e8+.1,.5); ekle(vur(44,1.0),e8+1.15,.7)
kagit_(an(8,'kemikler',.86)-.2,.4,.5); damga(an(8,'aksıyordu',.96),.8)
# 9
for k,yy in(('kahraman',.18),('hain',.36),('ikisi',.58)): ekle(vur(95,.22),an(9,k,yy),.6)

# açılış: kös, ışık değişimi, kamera girişi
_a=json.load(open('acilis.json'))['A']
for t,g in((.02,.9),(_a['kah']-.05,.6),(_a['hain']-.05,.75),(_a['on'],.6),(_a['dosya']-.1,.7)): ekle(vur(52,1.1),t,g); ekle(bant(R.normal(0,1,int(.12*SR)),120,900)*np.exp(-tt(.12)*40),t,g*.5)
for j in range(10): ekle(vur(150,.12),.05+j*.05,.16,(j%3-1)*.5)
kalabalik(.3,_a['dosya']-.4,.09)
ruzgar(_a['dosya'],AC-_a['dosya'],.10,120,500)

fx[:]=sosfilt(butter(4,2400,'low',fs=SR,output='sos'),fx,axis=0)
