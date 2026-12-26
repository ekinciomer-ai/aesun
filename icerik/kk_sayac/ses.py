import json,re
S=open('ses_temel.py').read();exec(S[:S.index("# ---- PIL ----")])
def boing(f0,d=.4):x=T(d);return np.sin(2*np.pi*(f0*x+f0*.5*x*x)+2.2*np.sin(2*np.pi*17*x)*np.exp(-x*6))*np.exp(-x*8)
def snare():return (noise(.14)-lp(noise(.14),5))*np.exp(-T(.14)*24)
def bass(m,d):return np.tanh(2*np.sin(2*np.pi*A(m)*T(d)))*np.exp(-T(d)*5)*np.minimum(1,T(d)*200)
def crash(v):
    k=min(1,v/120);x=T(1.1);y=lp(noise(1.1),6+int(10*k))*np.exp(-x*(8-4*k))*(1.2+k);y+=1.3*np.pad(thud(48,.7),(0,len(y)))[:len(y)]
    for i in range(14):
        a=int((.03+rs.rand()*.5)*SR);z=bell(rs.uniform(1400,4200),.18)*.22;y[a:a+len(z)]+=z[:len(y)-a]
    return y
def skid(d):x=T(d);f=np.cumsum(820+60*np.sin(2*np.pi*9*x)-160*x/d)/SR;return (np.sign(np.sin(2*np.pi*f))*.25+(noise(d)-lp(noise(d),6))*.35)*np.minimum(1,x*20)*np.minimum(1,(d-x)*4)
def radyo(): # Mayday telsiz imzası
    b=np.zeros(int(.62*SR))
    for i in range(3):z=np.sin(2*np.pi*1180*T(.085))*np.minimum(1,T(.085)*200)*np.minimum(1,(.085-T(.085))*200);a=int(i*.14*SR);b[a:a+len(z)]+=z
    b[int(.42*SR):int(.42*SR)+int(.16*SR)]+=(noise(.16)-lp(noise(.16),3))[:int(.16*SR)]*.35
    return b
PR=[[[45,57,60,64],[41,57,60,65],[48,55,60,64],[43,55,59,62]],[[45,57,60,64],[43,55,59,62],[41,53,57,60],[43,55,59,62]],[[38,57,62,65],[46,58,62,65],[41,57,60,65],[48,55,60,64]],[[40,55,59,64],[48,55,60,64],[43,55,59,62],[38,57,62,66]]]
EV=json.load(open('ev.json'))
for no,e in EV.items():
    i=int(no);rs.seed(i*7+1);E=e['e'];D=e['DUR'];N=int(D*SR);b=np.zeros((N,2));mus=np.zeros((N,2));tr=(i*5)%6-3;bpm=[118,126,132,110,122][i%5];U=30/bpm;pr=PR[i%4]
    son=[t for t,k,*r in e['ev'] if k=='son'][0];basla=min([t for t,k,*r in e['ev'] if k in('uyari','birak','basla','motor','yuksel')]+[3])
    n=0
    while n*U<D-.02:
        t=n*U;c=[z+tr for z in pr[(n//8)%4]];lev=0 if t<basla else 1 if t<basla+4 else 2;fin=t>son
        if n%8==0:add(mus,pad([A(z) for z in c[1:]],min(8*U+.2,D-t),.1),t,.13)
        if fin or lev:
            if n%2==0 and (lev==2 or n%4==0):add(mus,kick(),t,.5)
            if n%2==1:add(mus,hat(),t,.11,.2)
            if n%4==2 and lev==2:add(mus,snare(),t,.10)
        add(mus,bass(c[0],U*.9),t,.13)
        pat=[[0,1,2,1,2,0,1,2],[0,2,1,2,0,2,1,0],[2,1,0,1,2,1,0,2]][i%3]
        if lev:add(mus,pluck(A(c[1+pat[n%8]]+12),.25),t,.06,(-1)**n*.4)
        n+=1
    add(b,radyo(),0.02,.30)
    for t,k,*r in e['ev']:
        x=r[0] if r else 0;p=rs.uniform(-.3,.3)
        if k=='crash':add(b,crash(x),t,.95,p)
        elif k=='fren':add(b,skid(1.5),t,.42,p)
        elif k=='dur':add(b,bell(A(76+tr),.6),t,.3);add(b,thud(90,.2),t,.5)
        elif k=='uyari':
            for j in range(4):add(b,pluck(A(81 if j%2 else 76),.12),t+j*.13,.42)
        elif k=='birak':add(b,tap(),t,4);z=T(1.6);add(b,np.sin(2*np.pi*(1000*z-190*z*z))*np.minimum(1,z*5)*np.minimum(1,(1.6-z)*4),t+.1,.13);add(b,whoosh(1.8),t+.3,1.3)
        elif k=='basla':add(b,whoosh(.6),t-.2,1.3);add(b,bell(A(69+tr),.6),t,.35)
        elif k=='vardi':add(b,bell(A(72+tr+x*4),.9),t,.42,p);add(b,bell(A(79+tr+x*4),.7),t+.08,.25,p);add(b,thud(70,.3),t,.6)
        elif k=='motor':z=T(1.7);add(b,np.sin(2*np.pi*np.cumsum(240*np.exp(-z*1.5)+40)/SR)*np.exp(-z*.9),t,.4);[add(b,pluck(A(84),.1),t+.25+j*.3,.38) for j in range(4)]
        elif k=='bip':add(b,pluck(A(84),.09),t,.3);add(b,pluck(A(84),.09),t+.16,.3)
        elif k=='su':add(b,lp(noise(1.7),7)*np.exp(-T(1.7)*2.4),t,1.5);add(b,thud(52,.7),t,1)
        elif k=='teker':add(b,skid(.45),t,.4);add(b,thud(60,.5),t,.9)
        elif k=='yuksel':d,j=x;z=T(d);q=z/d;add(b,np.sin(2*np.pi*np.cumsum(170+j*45+(260+j*110)*q)/SR)*np.minimum(1,z*12)*np.minimum(1,(d-z)*8),t,.13);[add(b,tap(),t+u*d,1.5) for u in np.linspace(0,1,14)**.7]
        elif k=='kon':add(b,thud(88-x*9,.35+.12*x),t,.75+.12*x);add(b,bell(A(69+tr+x*4),.8),t,.3)
        elif k=='surukle':add(b,lp(noise(1.6),12)*np.sin(np.pi*T(1.6)/1.6),t,1.9);add(b,boing(95,.7),t,.45)
        elif k=='gicir':z=T(.55);add(b,np.sin(2*np.pi*np.cumsum(140-x*10+50*np.sin(2*np.pi*23*z))/SR)*np.sin(np.pi*z/.55),t,.24+.05*x);add(b,thud(64,.35),t,.4+.1*x)
        elif k=='isaret':add(b,bell(A(74+tr),1.1),t,.32);add(b,bell(A(74+tr),1.),t+.32,.12)
        elif k=='dip':add(b,thud(40,1.1),t,1.2)
        elif k=='son':[add(b,bell(A(m+tr),1.7),t+.1+j*.07,.26,(-1)**j*.3) for j,m in enumerate([60,64,67,72,76])];add(b,thud(52,.6),t+.1,.9)
    if E=='V' and i==6:add(b,(noise(D)-lp(noise(D),4)),0,.035)
    if E=='Y' and i==14:t0=2.6;add(b,noise(.5)*np.exp(-T(.5)*9),t0,.5);add(b,lp(noise(3.),45)*np.exp(-T(3.)*1.3),13.6,5)
    if E=='G':add(b,lp(noise(D),26)*np.minimum(1,T(D)/3),0,.3)
    n=int(.12*SR);b=verb(b,.27,.16)+mus*.8;b[-n:]*=np.linspace(1,0,n)[:,None];save(b,f'ses/{i:02d}.wav')
print('tamam')
