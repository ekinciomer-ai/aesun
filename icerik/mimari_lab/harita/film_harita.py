"""Eski sessiz filme şehir aralarında harita uçuşu ekler. python3 film_harita.py kare t.. | film"""
import sys,os,json,subprocess,bisect
HD=os.environ.get('HD')=='1';os.environ.update(AD='bas',OL='1' if HD else '.667');B='/home/claude/baskent';sys.path.insert(0,B)
import film as FL,harita as Q,numpy as np,cv2,math
T=FL.T;W,H=FL.W,FL.H;KK=W/720;S=[c['b'] for c in T['cekim']]+[T['sure']];F=30
def kel(i,k):return next(q for g in T['altyazi'] for q in g['k'] if S[i]-.05<=q['b']<S[i+1] and q['k'].lower().startswith(k.lower()))
G=[0]+[1.9]+[1.25]*11+[3.4];G[4]=1.2;G[7]=1.7      # eklenen sessiz harita süresi
ON=.30;AR=[.55]*14;AR[4]=kel(4,'seçti')['s']-S[4]+.1  # harita: S-ON .. (S+G) .. S+G+AR
AR[7]=.9;AR[13]=.25
top=0;YB=[]                                             # yeni zamanda bölüm başı (konuşma)
for i in range(14):top+=G[i];YB.append(S[i]+top)
SURE=T['sure']+top
def eski(t):
    i=max(j for j in range(14) if j==0 or YB[j]-G[j]<=t);return (max(S[i],t-YB[i]+S[i]),i)
SK={0:0,1:0,2:1,3:2,4:3,5:5,6:6,7:7,8:8,9:9,10:10,11:11,12:12}  # bölüm -> şehir
RK=[(217,105,74),(47,140,155),(140,92,180),(226,75,60),(226,75,60),(226,75,60),(226,75,60),(63,143,208),(63,143,208),(63,157,107),(63,157,107),(63,157,107),(200,30,45)]
VU=['Mongolia','Kyrgyzstan','Afghanistan','Iran','Iran','Iran','Turkmenistan']+['Turkey']*6
C=lambda k:(Q.SEHIR[k][1],Q.SEHIR[k][2]);e3=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,x)))
def gen0(k):return 26 if k<7 else 9.5
def ara2(a,b,u,ga,gb):
    e=e3(u);xa,ya=a[0],Q.my(a[1]);xb,yb=b[0],Q.my(b[1]);d=math.hypot(xb-xa,yb-ya);t=max(ga,gb,d*1.45);g=math.exp((1-e)*math.log(ga)+e*math.log(gb));g=g+(t-g)*max(0,math.sin(math.pi*e))**1.2*(1 if t>max(ga,gb) else .0)
    x=xa+(xb-xa)*e;y=ya+(yb-ya)*e;return x,math.degrees(2*math.atan(math.exp(math.radians(y)))-math.pi/2),g
AD=['MOĞOLİSTAN','KIRGIZİSTAN','AFGANİSTAN','İRAN','İRAN','İRAN','TÜRKMENİSTAN']+['TÜRKİYE']*6
def sahne(lon,lat,g,k,oran,et,vur=True,hepsi=False):
    f,P,s=Q.ciz(W,H,lon,lat,g,.78*KK,vurgu=VU[k] if vur else None,gizle=(AD[k],) if g<30 else ());p=[P(*C(i)) for i in range(k+1)]
    if k>0:Q.rota(f,p,.8*KK,oran)
    for i in range(k if oran<.97 else k+1):f=Q.pin(f,*p[i],i+1,.8*KK,20 if i<k or hepsi else 26,RK[i][::-1])
    L=[(k,et)]if not hepsi else []
    for i,o in L:
        if o>0:
            x,y=p[i];z=min(1,o);f,_,_=Q.etiket(f,Q.SEHIR[i][0],min(W-150*KK,max(150*KK,x)),y+84*z*KK,.78*KK*(.6+.4*z),RK[i],54,Q.SEHIR[i][3] if i<7 else Q.SEHIR[i][4],z)
    return f
def harita(i,t):
    """i. bölümün haritası, t yeni zaman"""
    a=YB[i]-G[i]-ON;b=YB[i]
    if i==1:
        u=(t-a)/(b-a);e=e3(u*1.12);c=C(0);g=math.exp((1-e)*math.log(50)+e*math.log(26));x=80+(c[0]-80)*e3(u*1.3);return sahne(x,42+(c[1]-42)*e3(u*1.3),g,0,1,(t-b+.45)/.25)
    if i==13:
        u=(t-a)/(b+AR[13]-a);e=e3(u);x0,x1=93,36;lon=x0+(x1-x0)*e;lat=41+(39.5-41)*e;g=44-10*e
        f,P,s=Q.ciz(W,H,lon,lat,g,.78*KK,gizle=tuple(set(AD)));p=[P(*C(k)) for k in range(13)];Q.rota(f,p,.8*KK,1)
        dy=[1,1,1,-1,1,1,-1,0,0,0,0,0,-1]
        for k in range(13):f=Q.pin(f,*p[k],k+1,(.8 if k<7 else .62)*KK,20,RK[k][::-1])
        for k in(0,1,2,3,4,5,6,8,12):
            if -80<p[k][0]<W+80:f,_,_=Q.etiket(f,Q.SEHIR[k][0],p[k][0]+(46*KK if k==12 else 0),p[k][1]+KK*(46 if dy[k]>0 or k==8 else (-88 if k==6 else -46)),.78*KK,RK[k],34)
        return f
    if i==4:
        m=kel(4,'sonra')['b']-S[4]+YB[4]-.05
        if t<m:u=(t-a)/(b-a);return sahne(*ara2(C(2),C(3),u,26,22),3,e3(u*1.15),(t-b+.35)/.25)
        u=(t-m)/.62;return sahne(*ara2(C(3),C(4),u,22,20),4,e3(u*1.15),(t-m-.45)/.25)
    k=SK[i];u=(t-a)/(b-a);ga=20 if i==5 else gen0(k-1);return sahne(*ara2(C(k-1),C(k),u,ga,gen0(k)),k,e3(u*1.12),(t-b+.35)/.25)
def altyazi(f,t):
    sv=T['cekim'];al=T['altyazi'];i=max(j for j in range(14) if S[j]<=t+1e-6);T['altyazi']=[g for g in al if g['b']>=S[i]-.06];T['cekim']=[{'b':0,'s':99999,'etiket':[]}]
    try:return FL.ustyazi(f,t,np.eye(4).ravel())
    finally:T['cekim']=sv;T['altyazi']=al
def kare(t,al):
    te,i=eski(t);j=next((q for q in range(1,14) if YB[q]-G[q]-ON<=t<YB[q]+AR[q]),None);f=None;o=0
    if j:o=min(1,(t-(YB[j]-G[j]-ON))/.16,(YB[j]+AR[j]-t)/.2)
    if not j or o<1:f=al(te)
    if j:
        m=harita(j,t);bek=YB[j]-G[j]<=t<YB[j]
        if not bek:m=altyazi(m,te if t>=YB[j] else min(te,S[j]-.07))
        f=m if o>=1 else cv2.addWeighted(m,o,f,1-o,0)
    f=f.copy();h=FL.J(9);f[:h+1]=f[h+3];cv2.rectangle(f,(0,0),(int(W*t/SURE),h),(50,205,255),-1);return f
class Oku:
    def __init__(s,n0):s.n=n0;s.p=subprocess.Popen(f'ffmpeg -v quiet -ss {max(0,n0/F-1e-4):.4f} -i {B}/{'bashd_v' if HD else 'bas_v'}.mp4 -f rawvideo -pix_fmt bgr24 -'.split(),stdout=subprocess.PIPE,bufsize=W*H*3*2);s.f=None;s.i=n0-1
    def __call__(s,t):
        n=max(0,int(round(t*F)))
        while s.i<n:
            b=s.p.stdout.read(W*H*3)
            if len(b)<W*H*3:break
            s.f=np.frombuffer(b,np.uint8).reshape(H,W,3);s.i+=1
        return s.f
def parca(i,n):
    N=int(SURE*F);a,b=N*i//n,N*(i+1)//n;al=Oku(int(round(eski(a/F)[0]*F)));p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -g 60 -threads 1 /home/claude/harita/p{i}.mp4'.split(),stdin=subprocess.PIPE)
    for k in range(a,b):p.stdin.write(kare(k/F,al).tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    print(round(SURE,2),[round(x,2) for x in YB])
    Y=dict(T);Y['sure']=SURE;Y['ses']=[dict(s,b=YB[i]) for i,s in enumerate(T['ses'])];Y['cekim']=[dict(c,b=YB[i]-(G[i]-.1 if G[i] else 0),s=0) for i,c in enumerate(T['cekim'])];json.dump(Y,open(f'{B}/bas2.json','w'),ensure_ascii=False)
    if sys.argv[1]=='kare':
        L=[]
        for t in map(float,sys.argv[2:]):L.append(cv2.resize(kare(t,Oku(int(round(eski(t)[0]*F)))),(360,640),interpolation=cv2.INTER_AREA))
        while len(L)%8:L.append(L[-1]*0)
        cv2.imwrite('/tmp/k.jpg',np.vstack([np.hstack(L[i:i+8]) for i in range(0,len(L),8)]))
    else:
        from multiprocessing import Process
        P=[Process(target=parca,args=(i,2)) for i in range(2)];[p.start() for p in P];[p.join() for p in P]
        open('l.txt','w').write("file 'p0.mp4'\nfile 'p1.mp4'\n");subprocess.check_call('ffmpeg -y -v error -f concat -safe 0 -i l.txt -c copy v.mp4'.split())
