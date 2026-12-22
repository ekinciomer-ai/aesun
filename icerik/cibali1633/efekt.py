import re
AL=json.load(open('alt.json'))
def an(i,k,y=.5):
    for g in AL:
        for w in g['w']:
            if T[i]-.01<=w['a']<T[i+1] and re.sub(r'\W','',w['t'].replace('İ','i').replace('I','ı').lower()).startswith(k): return w['a']
    return T[i]+D[i]*y
def ates(t0,d,g):
    q=tt(d);z=np.minimum(1,q/.3)*np.minimum(1,(d-q)/.35);ekle((bant(R.normal(0,1,len(q)),90,700)*(1+.4*np.sin(2*np.pi*3.1*q+np.sin(q*7)))*.8)*z,t0,g)
    c=0
    while c<d-.1: ekle(bant(R.normal(0,1,int(.03*SR)),900,6000)*np.exp(-tt(.03)*150)*6,t0+c,g*R.uniform(.5,1.6),R.uniform(-.8,.8)); c+=R.exponential(.055)
def damga(t): ekle(vur(70,.5),t,.75); ekle(bant(R.normal(0,1,int(.12*SR)),300,3000)*np.exp(-tt(.12)*45),t,.7)
def tahta(t,g=.5): ekle(metal([210,460,790],.22,26),t,g); ekle(vur(110,.18),t,g*.6)
def kagit_(t,d=.4,g=.3): q=tt(d); ekle(bant(R.normal(0,1,len(q)),1800,8000)*np.sin(np.pi*q/d)*(.6+.4*np.sin(2*np.pi*21*q)),t,g)
# yanan geçiş
for i in range(1,12): ekle(hus(.55,200,2600),T[i]-.12,.32); ates(T[i]-.05,.6,.30)
acilis(); ates(0,D[0],.42); damga(an(0,'suçlu')+.0)
q=tt(D[1]); ekle(bant(R.normal(0,1,len(q)),200,900)*(.5+.5*np.sin(2*np.pi*.45*q))*np.minimum(1,(q[-1]-q)/.4),T[1],.16)
for z,f in((.7,2300),(1.0,2050),(2.0,2400)): ekle(np.sin(2*np.pi*np.cumsum(f-500*tt(.2)/.2)/SR)*np.sin(np.pi*tt(.2)/.2),T[1]+z,.05,.5)
a=an(2,'ateş'); [tahta(T[2]+z,.4) for z in np.arange(.15,a-T[2]-.1,.36)]; ekle(hus(.7,150,3500),a-.1,.7); ates(a,T[3]-a,.6)
for k in('unkapan','zeyrek','saraçhane'): t=an(3,k); ekle(cizik(.42),t-.4,.42); ekle(tik(),t+.1,.3); ates(t,.7,.35)
for j in range(20): t=T[4]+.35+j*D[4]*.55/20; ekle(bip(500+j*28,.06),t,.22,(-1)**j*.3)
ates(T[4]+.4,D[4]-.4,.4); damga(T[4]+.35+D[4]*.55)
for z in(.0,.35): [ekle(tik(),T[5]+z+j*.045,.16) for j in range(7)]
damga(an(5,'tütün'))
ekle(cizik(.7),T[6]+.8,.25); tahta(an(6,'kahve')+.12,.7); tahta(an(6,'tütün')+.12,.7); damga(an(6,'kötü')+.1)
t=an(7,'ferman'); kagit_(t-.45,.5,.4); kagit_(t,.5,.5); t=an(7,'kapat'); [tahta(t+j*.07,.55) for j in range(5)]; damga(t+.05)
s8=an(8,'kapanıyor')+.25; [ (tahta(z,.34), ekle(np.sign(bip(700,.05)),z,.05)) for z in np.arange(T[8]+.3,s8,.33)]; piksel(s8)
o=an(8,'ocak',.7); [tahta(o+j*.09+R.uniform(0,.04),.6) for j in range(8)]; ekle(vur(45,.9),o,.6)
projektor(T[9],D[9]); damga(an(9,'ölüm')-.25)
t=an(10,'değil'); ekle(cizik(.18),t-.15,.6); ekle(cizik(.18),t+.02,.6); t=an(10,'kayık'); damga(t+.05); ekle(cizik(.6),t+.3,.4); ates(t,T[11]-t,.55)
q=tt(1.9); ekle(np.sin(2*np.pi*np.cumsum(330+330*q/1.9+25*np.sin(2*np.pi*6*q))/SR)*np.sin(np.pi*q/1.9)**.5,T[11]+.7,.08); damga(T[11]+2.6); ekle(metal([1318,1975,2637],1.2,4),an(11,'yorum'),.2)
