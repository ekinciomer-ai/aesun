import re
AL=json.load(open('alt.json'))
def an(i,k,y=.5):
    for g in AL:
        for w in g['w']:
            if T[i]-.01<=w['a']<T[i+1] and re.sub(r'\W','',w['t'].replace('İ','i').replace('I','ı').lower()).startswith(k): return w['a']
    return T[i]+D[i]*y
def gurle(t0,d,g):
    q=tt(d);z=np.minimum(1,q/.12)*np.minimum(1,(d-q)/.5);n=R.normal(0,1,len(q));ekle((bant(n,28,120)*2.6*(1+.5*np.sin(2*np.pi*6.5*q))+bant(n,120,420)*.6*(1+.6*np.sin(2*np.pi*9*q)))*z,t0,g)
def cat(t,g=.5): ekle(bant(R.normal(0,1,int(.09*SR)),500,5000)*np.exp(-tt(.09)*70)*1.6,t,g,R.uniform(-.5,.5)); ekle(vur(90,.2),t,g*.5)
def damga(t): ekle(vur(70,.5),t,.75); ekle(bant(R.normal(0,1,int(.12*SR)),300,3000)*np.exp(-tt(.12)*45),t,.7)
def tahta(t,g=.5): ekle(metal([210,460,790],.22,26),t,g); ekle(vur(110,.18),t,g*.6)
def yikil(t0,d,g):
    c=0
    while c<d: (tahta if R.random()<.5 else cat)(t0+c,g*R.uniform(.3,1)); c+=R.exponential(.07)
def cirit(t0,d,g):
    for z in np.arange(0,d,.19):
        q=tt(.09); ekle(np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*38*q)>0)*np.sin(np.pi*q/.09),t0+z,g*R.uniform(.6,1),.5)
def cam(t,g=.4): ekle(metal([2100,3300,4700,6100],.35,14),t,g); cat(t,g)
for i in range(1,12): cat(T[i],.75); cat(T[i]+.07,.5); gurle(T[i]-.04,.55,.5)
acilis(); gurle(0,min(3.4,D[0]*.6),.75); yikil(.35,D[0]*.5,.42); t=an(0,'meyve'); ekle(bip(660,.25),t-.1,.3); ekle(bip(990,.3),t+.02,.3)
cirit(T[1]+.2,D[1]-.4,.05); [ekle(tik(),T[1]+z,.3) for z in np.arange(.25,D[1]-.2,.5)]; t=an(1,'dört'); [ekle(metal([392,784,1176],1.4,3),t+j*.02,.22) for j in (0,)]
f=an(2,'birden'); cirit(T[2],f-T[2],.045); gurle(f,T[3]-f,.95); yikil(f+.2,T[3]-f-.3,.3); [cam(f+.75+i*.13,.45) for i in range(4)]
t=an(3,'yarılıyor'); gurle(t-.1,1.3,.95); yikil(t,.8,.3); ekle(cizik(.5),an(3,'3')-.1,.4); t=an(3,'ray'); ekle(metal([180,410,655,980],1.4,3),t-.1,.4)
gurle(T[4],1.6,.5)
for k in('nazilli','sarayköy','denizli'): damga(an(4,k)); 
damga(an(4,'80')+.05)
for k in('osmanlı','alman'): ekle(hus(.3,900,6000),an(5,k)-.15,.35)
damga(an(5,'749')); damga(an(5,'1050'))
t=an(6,'incir'); ekle(hus(.5,200,3000),t-.35,.5); damga(t); ekle(metal([1318,1975,2637],1.2,4),t+.1,.2)
cirit(T[7],D[7],.06); c=0
while c<D[7]-.1: ekle(bant(R.normal(0,1,int(.03*SR)),900,6000)*np.exp(-tt(.03)*150)*6,T[7]+c,.18*R.uniform(.5,1.6),.3); c+=R.exponential(.09)
projektor(T[8],D[8])
for k,y in(('krabow',.3),('yıkıntıları',.45),('18',.62),('karede',.8)): t=an(8,k,y); ekle(bant(R.normal(0,1,int(.35*SR)),700,8000)*np.exp(-tt(.35)*12),t,.75); ekle(tik(),t-.02,.5)
[ (ekle(vur(150,.07),T[9]+z,.33,.3), ekle(tik(),T[9]+z+.01,.10,.3)) for b in np.arange(.1,D[9]-.4,.44) for z in (b,b+.1,b+.2)]; [ekle(np.sign(bip(r_,.05)),T[9]+z,.07) for z,r_ in zip(np.arange(.2,1.4,.13),R.choice([700,900,1200],10))]
[tahta(T[10]+z,.4) for z in np.arange(.2,D[10]*.72,.15)]; piksel(T[10]+D[10]*.72)
q=tt(1.9); ekle(np.sin(2*np.pi*np.cumsum(330+330*q/1.9+25*np.sin(2*np.pi*6*q))/SR)*np.sin(np.pi*q/1.9)**.5,T[11]+.8,.07); gurle(T[11],1.5,.45); ekle(metal([1318,1975,2637],1.2,4),an(11,'yorum'),.2)
