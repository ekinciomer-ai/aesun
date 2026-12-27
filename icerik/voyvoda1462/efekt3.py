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
ekle(vur(48,1.2),AC+.02,.5); a=an(0,'romanyada',.2); b=an(0,'osmanlıya',.6); ekle(vur(44,1.4),a,.7); kalabalik(a+.1,b-a-.1,.2); ekle(vur(40,1.8),b,.7)
def celik(t,g):
    q=tt(.5); ekle(sum(np.sin(2*np.pi*f*q)*np.exp(-q*(9+k*4))/(1+k) for k,f in enumerate((620,930,1410)))*np.minimum(1,q/.004)*.5,t,g)
def davul(t0,d,g,hiz=.5):
    z=0;k=0
    while z<d: ekle(vur(62 if k%2==0 else 92,.35 if k%2==0 else .16),t0+z,g*(1 if k%2==0 else .5)); z+=hiz*(.62 if k%2==0 else .38)*1.0; k+=1
def ates(t0,d,g):
    q=tt(d); x=bant(R.normal(0,1,len(q)),60,420)*(.7+.3*np.sin(2*np.pi*3.1*q)*np.sin(2*np.pi*1.3*q)); ekle(x*zarf(q,.2,.4)*.7,t0,g)
    z=.1
    while z<d-.1: ekle(vur(R.uniform(150,260),.05),t0+z,g*R.uniform(.2,.6),R.uniform(-.6,.6)); z+=R.uniform(.05,.22)
celik(a+.5,.18)
# 1
c=an(1,'çocukken',.35)-.1; a1=an(1,'altı',.7)-.12; ekle(vur(60,.6),T[1]+.1,.45); ekle(vur(48,1.2),c,.55)
z=c+.3
while z<a1-.2: ekle(vur(120,.09),z,.28); ekle(vur(105,.09),z+.17,.2); z+=.36
ekle(vur(44,1.4),a1,.6); davul(a1+.5,T[2]-a1-.7,.28,.8)
# 2
f=an(2,'suçluları',.42)-.12; h=an(2,'sonra',.72)-.12; dz=an(2,'düzeni',.3)
davul(T[2]+.1,dz-T[2]-.2,.35,.7); ekle(vur(38,1.8),dz,.85); kalabalik(dz+.1,f-dz-.1,.18)
ekle(vur(36,2.0),f,.7)
for k in range(9): ekle(vur(74-k,.3),f+.12+k*.11,.42,(k-4)*.15)
ekle(vur(60,.5),h,.4)
for k in range(8): celik(h+.25+k*.13,.07)
damga(an(2,'kesti',.94),1.0)
# 3
k3=an(3,'köyleri',.55)-.12; nal(T[3]+.02,k3-T[3],.55,.40,3); ekle(vur(44,1.2),T[3]+.02,.6); ates(k3,T[4]-k3,.6); ekle(vur(40,1.6),k3,.7); kalabalik(k3+.1,T[4]-k3-.1,.3)
# 4
y=an(4,'yirmi',.4)-.1; ekle(vur(54,1.0),T[4]+.05,.45); ekle(vur(42,1.4),y,.6); s=an(4,'fazla',.75)
z=y+.1
while z<s+.2: ekle(vur(170,.05),z,.2); z+=.07
ekle(vur(40,1.6),s+.25,.8)
# 5
b=an(5,'bir',.45)-.12; m=an(5,'ama',.8)-.12; davul(T[5]+.05,b-T[5]-.1,.6,.62); mars(T[5]+.05,b-T[5]-.1,.3); kalabalik(T[5]+.1,b-T[5]-.1,.14)
ekle(vur(36,2.0),b,.8); nal(b+.1,m-b,.6,.38,3); ates(b,T[6]-b,.35); kalabalik(b+.6,m-b-.6,.3); celik(b+1.5,.2); celik(b+2.1,.16)
for k in range(5): damga(m+.25+k*.07,.35)
ekle(vur(44,1.3),m,.7); nal(m+.3,T[6]-m-.3,.4,.4)
# 6
ekle(vur(34,2.4),T[6]+.05,.8)
for k in range(4): ekle(vur(40,1.8),T[6]+1.4+k*1.35,.42)
ekle(vur(36,2.2),an(6,'kaynaklar',.6)-.1,.75)
# 7
davul(T[7]+.1,an(7,'radu',.75)-T[7]-.4,.36,.7); ekle(vur(44,1.4),an(7,'radu',.75)-.1,.7)
# 8
a=an(8,'ama',.12)-.12; m=an(8,'gerekçe',.22)-.12; o=an(8,'on',.45,1)-.12; s=an(8,'son',.58)-.12; k=an(8,'kısa',.68)-.12; q8=an(8,'dört',.75)-.12
ekle(vur(56,.9),T[8]+.05,.4); ekle(vur(38,1.8),a,.85); damga(a+.3,.6)
for i in range(3): kagit_(m+.1+i*.14,.3,.5)
damga(m+.8,.6); damga(an(8,'sahteydi',.4)-.03,.95)
ekle(vur(36,2.0),o,.7)
for i in range(7): celik(o+.25+i*.21,.08)
davul(s+.05,k-s-.15,.45,.6); celik(s+.35,.18); ekle(vur(34,2.4),k,.9)
ekle(vur(42,1.6),q8,.6)
for i in range(9): ekle(vur(130,.06),q8+.2+i*.33,.14,(i%3-1)*.5)
ekle(vur(36,2.2),an(8,'drakula',.94)-.1,.95)
# 9
for k,yy in(('kahraman',.18),('hain',.36),('ikisi',.58)): ekle(vur(95,.22),an(9,k,yy),.6)

# açılış: kös, ışık değişimi, kamera girişi
_a=json.load(open('acilis.json'))['A']
for t,g in((.02,.9),(_a['kah']-.05,.6),(_a['hain']-.05,.75),(_a['on'],.6),(_a['dosya']-.1,.7)): ekle(vur(52,1.1),t,g); ekle(bant(R.normal(0,1,int(.12*SR)),120,900)*np.exp(-tt(.12)*40),t,g*.5)
for j in range(10): ekle(vur(150,.12),.05+j*.05,.16,(j%3-1)*.5)
kalabalik(.3,_a['dosya']-.4,.09)
ruzgar(_a['dosya'],AC-_a['dosya'],.10,120,500)

fx[:]=sosfilt(butter(4,2400,'low',fs=SR,output='sos'),fx,axis=0)
