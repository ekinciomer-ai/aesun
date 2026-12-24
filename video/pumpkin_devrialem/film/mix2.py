import json,subprocess,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;K='/home/claude/p7/';M=json.load(open(K+'meta2.json'));KD=M['KOD'];LS=M['LS'];DUR=M['DUR'];N=int(DUR*SR)+1;rg=np.random.default_rng(80)
raw=subprocess.run(['ffmpeg','-v','error','-i',K+'ses2/voice/voice.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
x=np.frombuffer(raw,np.float32);v=np.zeros(N,np.float32);v[:min(N,len(x))]=x[:N];mu=np.zeros(N,np.float32);fx=np.zeros(N,np.float32);T=lambda d:np.arange(int(d*SR))/SR
def put(b,t,x,g=1.):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    if i>=N:return
    x=x[:N-i];b[i:i+len(x)]+=(x*g).astype(np.float32)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);ns=lambda d:rg.standard_normal(int(d*SR))
def tone(f,d,k=4,h=(1,.3,.1)):
    t=T(d);return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-t*k)*np.minimum(1,t*300)
def slide(f0,f1,d,k=0):
    t=T(d);f=f0*(f1/f0)**(t/d);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t*200)*np.minimum(1,(d-t)*60)*np.exp(-t*k)
def boom(d=1.4):
    t=T(d);return np.sin(2*np.pi*(42*t+4*(1-np.exp(-t*14))))*np.exp(-t*3.2)+bp(ns(d),60,400)*np.exp(-t*4)*.6
def whoosh(d=.6,a=400,b=4000):
    t=T(d);return bp(ns(d),a,b)*np.sin(np.pi*t/d)**2
def bell(f,d=1.6):
    t=T(d);return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in[(1,1,3),(2.76,.35,6),(5.4,.12,11)])
tik=lambda:bp(rg.standard_normal(1800),1800,8000)*np.exp(-np.arange(1800)/SR*160)
def yatak(a,b,lo,hi,g,mod=.9,der=.2):
    d=b-a
    if d<=.3:return
    t=T(d);put(fx,a,bp(ns(d),lo,hi)*(1-der+der*np.sin(t*mod*2))*np.minimum(1,t/.35)*np.minimum(1,(d-t)/.35),g)
s=lambda k:KD[k][0];e=lambda k:KD[k][1];w=lambda k,n:KD[k][2][min(n,len(KD[k][2])-1)];o=lambda k,f:s(k)+(e(k)-s(k))*f
def gak(t,g=.45):
    d=.34;q=T(d);f=520-170*q/d+30*np.sin(q*190);z=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.6+rg.standard_normal(len(q))*.5;put(fx,t,bp(z,650,2600)*np.minimum(1,q*50)*np.minimum(1,(d-q)*12),g)
def kanat(a,b,g=.2,r=.19):
    t=a
    while t<b:put(fx,t,whoosh(.12,200,1400),g);t+=r
def ding(t,g=.10):
    for i,f in enumerate([659,784,988,1319]):put(fx,t+i*.07,bell(f,1.8),g)
def hmm(t,fs,g=.09):
    for i,f in enumerate(fs):put(fx,t+i*.09,bell(f,1.5),g)
def damga(t):put(fx,t,boom(.6),.8);put(fx,t,bp(ns(.12),300,3000)*np.exp(-T(.12)*30),.5)
def pat(t,g=.5):put(fx,t,boom(1.2),g);put(fx,t,bp(ns(.4),500,5000)*np.exp(-T(.4)*9),g*.5)
def adim(a,b,r=.33,lo=300,hi=1600,g=.16):
    t=a
    while t<b:put(fx,t,bp(ns(.09),lo,hi)*np.exp(-T(.09)*40),g);t+=r
def damla(a,b,g=.35):yatak(a,b,900,7000,g*.4,.3,.05);yatak(a,b,200,900,g*.35)
def gok(t,g=.8):
    d=2.6;q=T(d);put(fx,t,bp(ns(d),35,240)*np.exp(-q*1.6)*(1+.6*np.sin(q*17)),g)
def korna(t,f,d,g=.25,dus=1.0):
    q=T(d);ff=f*(dus**(q/d));z=sum(np.sin(2*np.pi*np.cumsum(ff*m)/SR)*a for m,a in[(1,1),(1.26,.8),(2,.4),(3,.3)]);put(fx,t,z*np.minimum(1,q*40)*np.minimum(1,(d-q)*14),g)
def marti(t,g=.06):
    for i in range(4):
        d=.24;q=T(d);f=1500+500*np.sin(np.pi*q/d);put(fx,t+i*.27,np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*q/d),g*(1-.15*i))
# --- dunya gecisleri
for L in LS:
    if L['dun'] or L['id']=='B2D':
        a,b=L['s'],L['e'];d=b-a
        for c in(a,b):
            for i in range(26):put(fx,c-.24+rg.random()*.5,tik(),.13)
        put(fx,a,whoosh(.6),.12)
        for i in range(9):put(fx,a+.25+d*.075*i,tik(),.35)
        for i in range(7):put(fx,a+.3+d*.09*i,bell([587,659,740,880,988,1175,1319][i],.8),.035)
        put(fx,a+.5,boom(.8),.22)
# --- sahne sesleri
yatak(0,e('A5')+.3,1800,5200,.010,3,.7);hmm(w('A1',1),[587,740,880]);put(fx,w('A3',2),slide(500,250,.5),.12)
for i in range(3):put(fx,w('A3',2)+i*.12,tone(620-i*90,.2,14),.16)
hmm(w('A4',4),[523,659,784,1047],.10);put(fx,o('A5',.72),whoosh(.4,900,6000),.10)
yatak(s('B1')-.3,o('B2',.5),180,900,.09)
for i in(2,4,7):put(fx,w('B1',i),bell(880+i*40,.8),.08);put(fx,w('B1',i),tik(),.4)
put(fx,w('B2',5),whoosh(.3,900,8000),.25);put(fx,w('B2',5)+.2,slide(700,240,.7),.14);yatak(o('B2',.5),s('B3')-.3,300,1500,.16)
hmm(s('B3'),[587,740,880,1175]);marti(s('B3')+.5);marti(s('B5')+.6,.03)
c=w('B3',5)+.2;put(fx,c-.9,slide(1500,300,.9),.16);pat(c,1.0)
for i in range(18):put(fx,c+.4+rg.random(),tone(170+rg.random()*160,.08,45),.15)
yatak(c,e('B5'),250,1400,.03);damga(w('B5',2)+.18);ding(w('B5',5))
yatak(s('C1')-.3,s('C3'),200,700,.05);c=o('C2',.5);kanat(c-.9,c+1.1,.30,.17);put(fx,c,slide(300,1300,.22),.35);gak(c+.45);
for i in range(4):put(fx,s('C2')-.1+i*.45,tik(),.5)
kanat(s('C3'),e('C3'),.10,.24);t=s('C3')
while t<e('C3'):put(fx,t,tone(1900,.05,60),.05);t+=.11
for q in(.12,.3):put(fx,o('C3',q),bell(2300,.5),.14)
yatak(s('C4'),e('C4')+.4,200,1800,.30,1.4,.35);yatak(e('C4')+.3,s('C6'),200,900,.10);put(fx,o('C5',.1),slide(420,160,.9),.13);hmm(w('C6',7)-.1,[392,523,659,784],.12);pat(w('C6',7)-.1,.4)
adim(s('D1')-.2,s('D2'),.36);yatak(s('D1')-.3,e('D2'),200,800,.05);
for i in range(5):put(fx,o('D1',.52)+i*.08,bell(1400+i*130,.9),.04)
def cn(t,g=.12):put(fx,t,bell(830,1.4),g);put(fx,t+.16,bell(1050,1.2),g*.7)
cn(s('D2')+.1);cn(s('D2')+.7);cn(o('D2',.75));hmm(w('D3',2),[440,554,659,880]);t=w('D4',1)
while t<o('D4',.48):put(fx,t,tone(130,.14,26,(1,.5,.3)),.6);t+=.24
put(fx,o('D4',.52),bp(ns(1.1),200,900)*np.sin(np.pi*T(1.1)/1.1),.05);ding(o('D5',.35));cn(o('D5',.35)+.2,.16)
hmm(w('E1',1),[587,740,880,1109]);
for z in(o('E1',.72),o('E1',.86)):
    d=.75;q=T(d);f=70+16*np.sin(q*33);put(fx,z,bp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),60,420)*np.sin(np.pi*q/d),.6)
hmm(w('E2',2),[784,988],.1);put(fx,o('E2',.66),slide(520,170,.6),.18)
t=s('E3')
while t<e('E4'):put(fx,t,tone(2200+rg.random()*1400,.22,20),.05);put(fx,t+.05,bp(ns(.12),600,3000)*np.sin(np.pi*T(.12)/.12),.10);t+=.17
yatak(s('E3'),e('E4'),2500,9000,.05,2,.3);put(fx,o('E3',.55),slide(200,900,.5),.14)
for i in range(9):put(fx,s('E4')+.2+i*.27,slide(900,300,.12),.12);put(fx,s('E4')+.32+i*.27,bp(ns(.12),400,3500)*np.exp(-T(.12)*25),.25)
hmm(o('E4',.55),[523,659,784,1047]);ding(s('E5')+.3);
for i in range(3):put(fx,o('E5',.56)+i*.28,tone(880,.16,14,(1,.6,.4)),.16)
yatak(s('F1')-.3,s('F4'),250,1100,.12);yatak(s('F4')-.1,e('F4')+.2,250,2600,.30,1.3,.35);yatak(s('F5'),e('F6'),250,1200,.10);pat(w('F1',1),.5)
for i in range(14):put(fx,w('F1',1)+i*(o('F1',.7)-w('F1',1))/14,tik(),.3)
put(fx,o('F2',.5),slide(300,900,.25),.2)
for i in range(6):put(fx,s('F2')+.4+i*.09,tone(300,.05,60),.10)
hmm(o('F3',.72),[523,659,784],.07);c=o('F4',.62);put(fx,c,whoosh(1.1,1500,9000),.35);put(fx,c,slide(1400,2600,.7),.10);hmm(w('F5',1),[523,659,784,1047,1319],.11);pat(w('F5',1),.4)
yatak(s('F6'),w('F6',5),400,5000,.30,3,.25);put(fx,s('F6'),slide(300,1200,.5),.14);ding(w('F6',10))
q=T(.9);put(fx,w('F6',5)+.2,bp(np.sign(np.sin(2*np.pi*np.cumsum(98+8*np.sin(q*9))/SR)),80,700)*np.sin(np.pi*q/.9),.25)
marti(s('G1')+.3,.03);ding(o('G1',.62));yatak(s('G2')-.1,e('G2')+.5,120,900,.32,6,.3);yatak(o('G2',.6),e('G2')+.8,500,4000,.26);put(fx,o('G2',.62),slide(500,1500,1.0),.16)
yatak(s('H1')-.3,e('H1'),150,900,.08);hmm(w('H1',0),[659,784,988,1175]);damla(s('H1')-.3,e('H1'),.10)
def bip(t,fs,g=.12):
    for i,f in enumerate(fs):put(fx,t+i*.09,np.sign(np.sin(2*np.pi*f*T(.07)))*.5*np.exp(-T(.07)*14),g)
bip(w('H2',5),[880,1175,1568]);t=o('H2',.42)
while t<e('H2')+.3:
    for i in range(4):put(fx,t+i*.2,bp(ns(.18),1500,6000)*np.sin(np.pi*T(.18)/.18),.14)
    for i in range(4):put(fx,t+.9+i*.2,tone(210,.08,34),.35)
    t+=1.74
bip(s('H3'),[600,500,400,300,220]);yatak(s('H3')+.1,w('H3',5),1500,8000,.12);bip(w('H3',5)+.05,[784,988,1175,1568,1976],.14);ding(o('H4',.45))
yatak(s('I1')-.3,e('I6'),50,240,.34,.3,.3)
for i in range(5):put(fx,s('I1')+.3+i*1.5,bell(1480,2.6),.05)
rgb=np.random.default_rng(3)
for i in range(26):put(fx,s('I1')+rgb.random()*(e('I1')-s('I1')),slide(300+rgb.random()*300,900,.09),.05)
c=w('I2',1)+.1;put(fx,c,slide(420,60,.8),.35);pat(c,.35);t=c+.5
while t<o('I3',.5):put(fx,t,tone(440,.35,5,(1,.5,.3)),.07);t+=.9
yatak(o('I2',.66),s('I3')+.75,2500,9000,.22);put(fx,s('I3')+.6,tone(120,.2,20),.6);put(fx,o('I3',.55),bell(1175,1.6),.12);put(fx,o('I3',.55),tik(),.8)
for i in range(46):put(fx,s('I4')+.1+rgb.random()*(e('I5')-s('I4')+.5),bell([1175,1319,1480,1760,1976,2349,2637][int(rgb.random()*7)],2.4),.018+.02*rgb.random())
damga(w('I6',2)+.18);ding(o('I6',.52))
yatak(s('J1')-.3,e('J1'),200,1100,.10,.8,.5);marti(s('J1')+.6,.05);marti(o('J1',.7),.04);t=o('J1',.62)
while t<e('J1')+.2:put(fx,t,bp(ns(.25),900,4000)*np.sin(np.pi*T(.25)/.25),.12);t+=.39
damla(s('J2')-.1,e('J4')+.2,.42);yatak(s('J2')-.1,e('J4')+.2,120,700,.30,.7,.5);gok(s('J2')+.1);gok(o('J2',.8),.6);gok(o('J3',.7),.6);gok(o('J4',.3),.5);c=o('J2',.36)+.2;put(fx,c,slide(900,300,1.0),.2);pat(c+.95,.5);yatak(c+.9,c+1.9,500,5000,.4)
t=s('J3')
while t<e('J3')+.45:put(fx,t,bell(830,1.3),.20);put(fx,t,bell(1660,.7),.07);t+=.196*2
hmm(o('J4',.82),[523,659,784,1047,1319],.12);yatak(s('J5')-.1,e('J5')+.3,300,1200,.07,.8,.5)
for i in range(5):put(fx,o('J5',.5)+i*(e('J5')-o('J5',.5))/5,tone(130+i*8,.3,9),.18)
damla(s('K1')-.3,e('K3')+.7,.36);gok(s('K1')+.6,.35);yatak(s('K1'),e('K1'),1500,7000,.07);put(fx,s('K1')-.05,bp(ns(.6),60,500)*np.exp(-T(.6)*5),.5);pat(o('K2',.05),.25)
adim(w('K3',3),e('K3')+.6,.36,200,900,.2);yatak(s('K4')-.1,e('K6')+.2,250,900,.07,.6,.4);t=s('K5')+.2
while t<o('K5',.8):put(fx,t,bp(ns(.16),2500,8000)*np.sin(np.pi*T(.16)/.16),.10);t+=.21
hmm(o('K6',.72),[523,659,784],.08);t=s('K7')
while t<o('K7',.6):put(fx,t,bp(ns(.1),150,800)*np.exp(-T(.1)*30),.25);t+=.2
yatak(s('K7'),o('K7',.6),60,260,.25,3,.4);ding(o('K7',.6))
yatak(s('L1')-.3,e('L3'),120,900,.12,.8,.3)
for z,f in((s('L1')+.2,420),(o('L1',.4),350),(o('L1',.75),460)):korna(z,f,.28,.08)
c=w('L2',4)-.1;d=c-s('L2')+.05;q=T(d);put(fx,s('L2')-.05,(np.sin(2*np.pi*np.cumsum(2300+130*np.sign(np.sin(q*190)))/SR))*np.minimum(1,q*30)*np.minimum(1,(d-q)*20),.13)
for i in range(6):q=T(.55);put(fx,c-.05+i*.07,np.sin(2*np.pi*np.cumsum(1500+i*160-500*q)/SR)*np.exp(-q*4),.07)
for i in range(3):korna(c+.5+i*.2,380+i*50,.18,.09)
c=s('L3');yatak(c-.1,o('L3',.52),70,420,.55,9,.3);put(fx,c-.1,slide(1700,1300,.5),.08);q=o('L3',.52)+.35;put(fx,q,slide(300,1300,.6),.2);pat(q+1.2,.4);korna(o('L3',.55),110,1.4,.22)
yatak(o('L3',.5),e('L4'),200,1100,.10,.8,.5);korna(w('L4',0)+.1,392,.22,.16);korna(w('L4',0)+.36,392,.35,.16);put(fx,w('L4',4),slide(400,1200,.7),.12);ding(o('L4',.52)+.1)
yatak(s('M1')-.2,e('M1'),150,1000,.16,6,.3);hmm(w('M1',0),[659,784,988,1319]);c=o('M2',.38)
for i in range(5):put(fx,c+i*.06,bell(2093+i*230,1),.06)
yatak(s('M2')-.2,e('M5')+.2,250,1000,.05);t=s('M3')+.2;j=0
while t<e('M4'):
    if t<o('M4',.7):
        q=T(.10);put(fx,t,np.sin(2*np.pi*np.cumsum(2600+900*np.sin(q*60))/SR)*np.sin(np.pi*q/.1),.045)
    j+=1;t+=[.22,.18,.7,.25,1.0][j%5]
gak(o('M3',.42),.16);hmm(o('M4',.62),[523,659,784,1047],.07);put(fx,o('M5',.52)+.45,bp(ns(.25),600,4000)*np.exp(-T(.25)*14),.4);hmm(o('M5',.6),[587,740,880,1175],.1);yatak(o('M5',.6),e('M5')+.2,120,1200,.16)
c=w('N1',5);yatak(s('N1')-.3,c,180,900,.10);put(fx,c,slide(500,180,1.0),.10)
for i in range(4):put(fx,c+.6+i*.5,tik(),.35)
gak(w('N2',2)-.02,.5);gak(w('N2',2)+.35,.35);c=o('N2',.36)
for i in range(30):gak(c+rg.random()*2.6,.07+.10*rg.random())
kanat(c,e('N3')+.6,.20,.09);yatak(s('N3')-.1,e('N3')+.4,250,1800,.20)
yatak(s('N4')-.2,s('N6')-.1,3500,5200,.012,9,.9)
for i in range(8):put(fx,o('N4',.36)+i*(o('N4',.62)-o('N4',.36))/8,tik(),.4)
put(fx,o('N4',.75),slide(330,120,1.2),.14);korna(w('N5',1),233,.75,.20,.86);korna(e('N5')+.08,207,1.0,.20,.72)
c=s('N6')-.12;pat(c,.35);hmm(c,[523,659,784,1047,1319,1568],.13)
def alkis(a,b,g):
    for i in range(int((b-a)*70)):put(fx,a+rg.random()*(b-a),bp(rg.standard_normal(1400),700,3500)*np.exp(-np.arange(1400)/SR*140),g*(.4+.6*rg.random()))
alkis(c,c+2.6,.16);d=2.2;q=T(d);put(fx,c,bp(ns(d),500,1800)*np.sin(np.pi*q/d)*(1+.4*np.sin(q*21)),.30)
hmm(w('N7',10),[659,784,988,1319],.11);put(fx,s('N8')-.1,bp(ns(.35),1500,8000)*np.sin(np.pi*T(.35)/.35)**2,.12);put(fx,o('N8',.52),bp(ns(.35),1500,8000)*np.sin(np.pi*T(.35)/.35)**2,.14)
hmm(o('N9',.5)+.35,[523,784,1047],.10);c=e('N10');hmm(c+.15,[523,659,784,1047,1319],.13);alkis(c+.2,c+2.4,.09);put(fx,c+.9,slide(400,800,.12),.14)
# ---------------- muzik: sahne sahne ezgi
n=lambda k:440*2**((k-69)/12)
def yay(f,d,g=1):
    q=T(d);z=sum(np.sin(2*np.pi*f*m*q+.5*np.sin(2*np.pi*5.2*q))*a for m,a in[(1,1),(2,.5),(3,.3),(4,.16)]);return z*np.minimum(1,q*9)*np.minimum(1,(d-q)*7)
def ney(f,d):
    q=T(d);return (np.sin(2*np.pi*f*q+.35*np.sin(2*np.pi*5*q)*np.minimum(1,q*3))+.18*np.sin(4*np.pi*f*q)+.05*rg.standard_normal(len(q)))*np.minimum(1,q*16)*np.minimum(1,(d-q)*10)
def pad(f,d):
    q=T(d);return sum(np.sin(2*np.pi*f*m*q+p)*a for m,a,p in[(1,1,0),(1.004,.8,1),(2,.35,2),(3.003,.12,3)])*np.minimum(1,q*1.6)*np.minimum(1,(d-q)*1.6)
MJ=[0,2,4,7,9];MN=[0,3,5,7,10];HZ=[0,1,4,5,7,8,11];YO=[0,2,5,7,9];LY=[0,2,4,6,7,9,11];DO=[0,2,3,5,7,9,10]
# (bas kod, son kod, kok, dizi, bpm, calgi, vurus, akorlar(derece yari ses), ses)
B=[('A1','A5',62,MJ,88,'kal',0,[0,7,9,5],.9),('B1','B2',62,MJ,120,'kal',2,[0,5,7,0],1),('B3','B5',62,HZ,112,'ney',2,[0,0,1,0],1),('C1','C2',62,HZ,100,'ney',1,[0,5,1,0],1),('C3','C3',62,HZ,152,'kal',3,[0,0,1,1],1.05),('C4','C6',62,MN,76,'yay',0,[0,8,5,7],.9),('D1','D2',62,HZ,92,'ney',1,[0,0,1,0],.9),('D3','D5',62,HZ,96,'yay',1,[0,5,1,0],1),('E1','E1',62,LY,96,'kal',1,[0,2,0,7],1),('E2','E5',62,LY,132,'kal',3,[0,2,7,0],1),('F1','F3',57,MN,72,'yay',0,[0,8,3,10],1),('F4','F4',57,MN,96,'yay',1,[0,8,5,7],.9),('F5','F6',60,MJ,126,'yay',3,[0,5,9,7],1.1),('G1','G2',62,YO,138,'kal',3,[0,7,5,0],1.05),('H1','H4',57,YO,124,'bip',3,[0,5,9,7],1),('I1','I1',50,DO,60,'pad',0,[0,3,5,0],1),('I2','I3',50,MN,84,'pad',1,[0,1,0,1],.8),('I4','I6',57,MJ,64,'pad',0,[0,9,5,7],1.25),('J1','J1',62,MJ,132,'ney',3,[0,5,7,0],1),('J2','J4',57,MN,144,'yay',3,[0,8,10,7],1),('J5','J5',62,MJ,104,'ney',1,[0,5,9,7],1),('K1','K3',57,MN,66,'yay',0,[0,8,3,10],1),('K4','K6',60,MJ,72,'ney',0,[0,9,5,7],1.15),('K7','K7',62,YO,126,'ney',3,[0,5,7,0],1.05),('L1','L4',55,MJ,144,'kal',3,[0,9,5,7],1.05),('M1','M2',60,MJ,120,'ney',2,[0,9,5,7],1),('M3','M5',60,MJ,76,'yay',0,[0,9,5,7],1.1),('N1','N1',57,MN,60,'pad',0,[0,0,8,8],.8),('N2','N3',60,MJ,138,'yay',3,[0,5,9,7],1.2),('N4','N5',57,MN,58,'pad',0,[0,8,5,7],.8),('N6','N7',62,MJ,126,'kal',3,[0,5,9,7],1.15),('N8','N9',62,MJ,72,'yay',0,[0,9,5,7],1.1),('N10','N10',62,MJ,128,'kal',3,[0,5,7,0],1.15)]
bas=[]
for i,b in enumerate(B):
    a=0 if i==0 else s(b[0])-.25;bas.append(a)
bas.append(DUR-.2)
for i,(ka,kb,kok,D,bpm,cl,vr,ch,g) in enumerate(B):
    a,b=bas[i],bas[i+1];b8=60/bpm/2;r=np.random.default_rng(100+i*7);sz=len(D);tm=mu if 1 else 0
    # motif: 2 olcu, cevap; adim adim yuruyen ezgi
    mot=[]
    for m in range(3):
        p=int(r.integers(sz,sz+3));z=[]
        for j in range(8):
            if j==0 or r.random()<(.62 if vr else .42):z.append(p);p=int(np.clip(p+r.choice([-2,-1,-1,1,1,2]),sz-2,2*sz+1))
            else:z.append(None)
        mot.append(z)
    sira=[0,1,0,2];t=a;k=0;env=lambda t:min(1,(t-a)/.25+.2)*min(1,(b-t)/.35)
    while t<b-.12:
        ol=(k//8);ak=ch[ol%4];z=mot[sira[ol%4]][k%8];G=g*env(t);sn=b8*min(3,next((q for q in range(1,8) if k%8+q<8 and mot[sira[ol%4]][k%8+q] is not None),8-k%8))
        if z is not None:
            if k%8==0:   # guclu vurus akor sesine
                z=min(range(sz-1,2*sz+1),key=lambda q:min(abs((12*(q//sz)+D[q%sz]-ak-c)%12) for c in(0,7))+.2*abs(q-z))
            f=n(kok+12*(z//sz)+D[z%sz]-(0 if cl!='pad' else 0));L=min(sn*1.15,b-t)
            if cl=='kal':put(mu,t,tone(f,.8,6,(1,.4,.3,.2)),.13*G);put(mu,t,tone(2*f,.4,10),.03*G)
            elif cl=='bip':put(mu,t,tone(f,.35,9,(1,0,.33,0,.2)),.13*G)
            elif cl=='ney':put(mu,t,ney(f,L),.075*G)
            elif cl=='yay':put(mu,t,yay(f,L),.050*G)
            else:put(mu,t,bell(f,2.6),.045*G)
        if k%8==0:
            d=min(8*b8*1.02,b-t)
            if d>.4:
                for q in((0,7,12) if ak in(0,5,7) or vr else(0,7,15 if D is MN else 16)):put(mu,t,pad(n(kok-12+ak+q),d),(.030 if vr else .045)*G)
        if vr and k%4==0:put(mu,t,tone(n(kok-24+ak+(7 if k%8==4 else 0)),.5,7,(1,.5,.2)),.24*G)
        if not vr and k%8==0:put(mu,t,tone(n(kok-24+ak),1.4,2.2,(1,.4,.1)),.16*G)
        if vr>=2 and k%2==1:put(mu,t,bp(rg.standard_normal(2200),5000,12000)*np.exp(-np.arange(2200)/SR*75),.06*G)
        if vr>=3:
            if k%8 in(0,3,4):put(mu,t,slide(150,55,.16,12),.30*G)
            if k%8 in(2,6):put(mu,t,bp(rg.standard_normal(4800),900,6000)*np.exp(-np.arange(4800)/SR*32),.10*G)
        elif vr>=1 and k%8 in(0,3,6):put(mu,t,slide(190,120,.12,14),.18*G)
        k+=1;t+=b8
dl=int(.21*SR);wt=np.zeros(N,np.float32)
for j in range(1,4):wt[dl*j:]+=mu[:-dl*j]*.28**j
mu+=wt
from scipy.ndimage import uniform_filter1d as uf
en=np.sqrt(uf(v**2,4800));dk=uf(1-.52*np.clip(en/(.22*np.percentile(en,99.5)),0,1),9600)
rms=lambda x:np.sqrt(np.mean(x[np.abs(x)>1e-4]**2));print('ses',20*np.log10(rms(v)),'muzik',20*np.log10(rms(mu)),'efekt',20*np.log10(rms(fx)))
Vr=rms(v);mu*=Vr*10**(-11.5/20)/rms(mu);fx*=Vr*10**(-10/20)/rms(fx);fx=np.tanh(fx/ (Vr*2.6))*(Vr*2.6)
y=v+mu*dk+fx*(.55+.45*dk);y[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR));y/=np.abs(y).max()*1.05
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-ar','48000','-ac','2',K+'mix2.wav'],input=y.astype(np.float32).tobytes(),check=True)
