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
ekle(vur(48,1.2),AC+.02,.5); a=an(0,'önce',.16); b=an(0,'on',.6); m=an(0,'idama',.85)
duduk(a,.16); tren(a,b-a-.2,.30); kalabalik(a+.15,b-a-.1,.34); ekle(vur(44,1.4),b,.75); ruzgar(b,T[1]-b,.10,120,500); kagit_(b+.05,.4,.4); damga(m,.95)
# 1
for j in range(5): kagit_(T[1]+.25+j*.16,.14,.16)
q=an(1,'küçüğü',.38); cirt(q-.15,.5,.22); b1=an(1,'asker',.45); c1=an(1,'süvari',.7)
z=b1+.05
while z<c1-.1: nal1(z,.20); z+=.24
cirt(an(1,'birinci',.85),.45,.22)
# 2
nal(T[2],D[2]*.55,.20,.42,4); nal(T[2]+D[2]*.5,D[2]*.52,.44,.42,1); nal(T[2]+D[2]*.5,D[2]*.52,.15,.42,2); ruzgar(T[2],D[2],.12)
e=an(2,'cephe',.8); qq=tt(.5); ekle(np.sin(2*np.pi*62*qq)*np.exp(-qq*9),e-.05,.7)
# 3
B=an(3,'isyanları',.8)
for k,y in(('anzavur',.32),('düzce',.44),('yozgat',.56)): t=an(3,k,y); ekle(vur(72,.35),t-.45,.5); nal(t-.4,.65,.26,.36)
for j in range(3): ekle(vur(120,.16),B-.3+j*.13,.4)
damga(B-.1,.7)
# 4
y=an(4,'yozgat',.6); ruzgar(T[4],y-T[4],.12,100,420); f=an(4,'fidye',.45); kagit_(f-.35,.45,.45); ekle(vur(50,.8),f,.5); o=an(4,'iki',.85); o=[w['b'] for w in Z if nr(w['k'])=='on' and T[4]<w['b']<T[5]]; o=o[0] if o else T[5]-1.5
for j in range(12): qq=tt(.09); ekle(np.sin(2*np.pi*(105-3*j)*qq)*np.exp(-qq*30)*1.3,an(4,'iki',.85)-.55+j*.09,.30,(j%4-1.5)*.4)
ekle(vur(40,1.6),an(4,'iki',.85)+.55,.7)
# 5
b5=an(5,'çerkez',.42); s5=an(5,'asi',.86); mars(T[5],b5-T[5]+.5,.42); mars(b5+.5,max(.5,s5-b5-1),.14); nal1(b5,.3); kagit_(s5-.6,.45,.45); damga(s5,.95)
# 6
ruzgar(T[6]-.1,D[6]+.2,.34,280,1000)
z=.25
while z<D[6]-.2: qq=tt(.12); ekle(bant(R.normal(0,1,len(qq)),70,380)*np.exp(-qq*28)*np.minimum(1,qq/.015)*1.6,T[6]+z,.24); z+=.36
# 7
k2=an(7,'kimine',.3,1); h=[w['b'] for w in Z if w['k']=='O' and w['b']>=T[7]]; h=h[0] if h else T[7]+D[7]*.62
for t in(T[7]+.1,k2): qq=tt(.5); ekle(np.sin(2*np.pi*np.cumsum(190+60*np.sin(2*np.pi*3*qq))/SR)*zarf(qq,.1,.3)*(.4+.6*np.sin(2*np.pi*31*qq)**2),t,.07); ekle(vur(80,.3),t+.12,.35)
cirt(an(7,'hatam',.75)-.05,.9,.28); cirt(an(7,'hain',.88)-.1,.7,.28)
# 8
n=an(8,'dönmedi',.45); kagit_(T[8]+.05,.4,.35); ruzgar(T[8],D[8],.17,220,800); kagit_(n+.3,.7,.3); ekle(vur(38,2.0),an(8,'öldü',.93)+.1,.6)
# 9
for k,yy in(('kahraman',.18),('hain',.36),('ikisi',.58)): ekle(vur(95,.22),an(9,k,yy),.6)

# açılış: kös, ışık değişimi, kamera girişi
_a=json.load(open('acilis.json'))['A']
for t,g in((.02,.9),(_a['kah']-.05,.6),(_a['hain']-.05,.75),(_a['on'],.6),(_a['dosya']-.1,.7)): ekle(vur(52,1.1),t,g); ekle(bant(R.normal(0,1,int(.12*SR)),120,900)*np.exp(-tt(.12)*40),t,g*.5)
for j in range(10): ekle(vur(150,.12),.05+j*.05,.16,(j%3-1)*.5)
kalabalik(.3,_a['dosya']-.4,.09)
ruzgar(_a['dosya'],AC-_a['dosya'],.10,120,500)

fx[:]=sosfilt(butter(4,2400,'low',fs=SR,output='sos'),fx,axis=0)
