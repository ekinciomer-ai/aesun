"""Mimari Lab: şehir motoru -> kare kare 1080x1920 film. python3 film.py kare 1 5 .. | film cikti.mp4 [işçi]"""
import asyncio,json,sys,os,base64,time,subprocess,math,importlib.util,numpy as np,cv2
from multiprocessing import Process
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
D=os.path.dirname(os.path.abspath(__file__));AD=os.environ.get('AD','zaman');T=json.load(open(f'{D}/{AD}.json'));YAT=T.get('yatay',0);OL=float(os.environ.get('OL','1'));W,H=(1920,1080) if YAT else (1080,1920);W=int(W*OL)//2*2;H=int(H*OL)//2*2;F=int(os.environ.get('FPS','30'));SS=os.environ.get('SS','1.5');J=lambda v:max(1,int(round(v*OL)))
FN='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf';_f={};_s={}
def font(s,w=800):
    if (s,w) not in _f:f=ImageFont.truetype(FN,s);f.set_variation_by_axes([w]);_f[s,w]=f
    return _f[s,w]
ease=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def pop(x):
    x=min(1,max(0,x));return 0 if x<=0 else 1+2.9*(x-1)**3+1.9*(x-1)**2
def blit(d,s,x,y,o=1.):
    h,w=s.shape[:2];x=int(round(x));y=int(round(y));x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or o<=0:return
    p=s[y0-y:y1-y,x0-x:x1-x];a=p[...,3:].astype(np.float32)/255*o;r=d[y0:y1,x0:x1];r[:]=(r*(1-a)+p[...,:3]*a).astype(np.uint8)
def yazi(t,s,renk,k=0):
    q=(t,s,renk,k)
    if q not in _s:
        f=font(s,850);L=f.getlength(t);i=Image.new('RGBA',(int(L)+2*k+4,int(s*1.35)+2*k),(0,0,0,0));ImageDraw.Draw(i).text((k+2,k),t,font=f,fill=renk+(255,),stroke_width=k,stroke_fill=(22,20,30,255));_s[q]=(cv2.cvtColor(np.array(i),cv2.COLOR_RGBA2BGRA),L)
    return _s[q]
def kutu(t,renk,s=None,nokta=True):
    s=s or J(34 if YAT else 38)
    q=('k',t,renk,s)
    if q not in _s:
        f=font(s,800);w=int(f.getlength(t))+J(56);h=int(s*1.85);S=3;i=Image.new('RGBA',(w*S,h*S),(0,0,0,0));d=ImageDraw.Draw(i);d.rounded_rectangle((0,0,w*S-1,h*S-1),h*S//2,fill=(22,20,30,255));d.rounded_rectangle((3*S*OL,3*S*OL,w*S-1-3*S*OL,h*S-1-3*S*OL),h*S//2,fill=(255,255,255,255));d.rounded_rectangle((8*S*OL,8*S*OL,w*S-1-8*S*OL,h*S-1-8*S*OL),h*S//2,fill=tuple(renk)+(255,))
        i=i.resize((w,h),Image.LANCZOS);ImageDraw.Draw(i).text((w/2,h/2-1),t,font=f,fill=(255,255,255,255),anchor='mm');_s[q]=cv2.cvtColor(np.array(i),cv2.COLOR_RGBA2BGRA)
    return _s[q]
def ustyazi(f,t,M):
    M=np.array(M,np.float64).reshape(4,4).T
    c=next(c for c in reversed(T['cekim']) if c['b']<=t+1e-6);yer=[]
    for y,p,dx,dy,renk,b,s in c['etiket']:
        tt=t-c['b'];son=min(s,c['s']-c['b']-.15)
        if tt<b or tt>son:continue
        q=M@np.array(p+[1.]);X=(q[0]/q[3]*.5+.5)*W;Y=(.5-q[1]/q[3]*.5)*H;o=min(1,(son-tt)/.18)*min(1,max(0,min(X,W-X,Y+10*OL,H-Y)/(40*OL)))
        if o<=0:continue
        k=kutu(y,tuple(renk));h,w=k.shape[:2];dx*=OL;dy*=OL;cx=min(W-(30 if YAT else 90)*OL-w/2,max(36*OL+w/2,X+dx));cy=min((880 if YAT else 1480)*OL,max((60 if YAT else 520)*OL,Y+dy))
        for a,e,u2 in yer:
            if abs(a-cx)<(u2+w)/2+6 and abs(e-cy)<h+6:cy=e+(h+10)*(1 if cy>=e else -1)
        yer.append((cx,cy,w));u=ease((tt-b)/.25);I=lambda x,y:(int(x*8),int(y*8));ex,ey=X+(cx-X)*u,Y+(cy-Y)*u
        cv2.line(f,I(X,Y),I(ex,ey),(30,20,22),J(11),cv2.LINE_AA,3);cv2.line(f,I(X,Y),I(ex,ey),(255,255,255),J(5),cv2.LINE_AA,3)
        cv2.circle(f,I(X,Y),int(13*8*OL),(30,20,22),-1,cv2.LINE_AA,3);cv2.circle(f,I(X,Y),int(10*8*OL),(255,255,255),-1,cv2.LINE_AA,3);cv2.circle(f,I(X,Y),int(6*8*OL),tuple(int(v) for v in renk[::-1]),-1,cv2.LINE_AA,3)
        z=pop((tt-b-.08)/.28)
        if z>0:
            if z!=1:k=cv2.resize(k,(max(2,int(w*z)),max(2,int(h*z))),interpolation=cv2.INTER_AREA)
            blit(f,k,cx-k.shape[1]/2,cy-k.shape[0]/2,o)
    for g in T['altyazi']:
        if g['b']<=t<g['s']:
            B,G,KK=(J(60),J(17),J(8)) if YAT else (J(78),J(20),J(10));sat=[[]];w=0
            for q in g['k']:
                l=yazi(q['k'],B,(255,255,255),KK)[1]
                if w and w+l>(1500 if YAT else 930)*OL:sat.append([]);w=0
                sat[-1].append((q,l));w+=l+G
            u=pop((t-g['b'])/.16+.55);y0=J(950 if YAT else 300)-(len(sat)-1)*J(48)
            for i,L in enumerate(sat):
                x=W/2-(sum(l for _,l in L)+G*(len(L)-1))/2
                for q,l in L:
                    blit(f,yazi(q['k'],B,(255,205,50) if q['b']<=t<q['s'] else (255,255,255),KK)[0],x-KK-2,y0+i*J(96)-KK+(1-u)*22*OL,min(1,u+.2));x+=l+G
    cv2.rectangle(f,(0,0),(int(W*t/T['sure']),J(9)),(50,205,255),-1);return f
INF={}
def bilgi(I):
    INF.update(I);json.dump(I,open(f'{D}/bilgi.json','w'))
    S=2.0;w=1700;m=np.zeros((w,w,3),np.uint8);m[:]=(58,78,52);P=lambda x,z:(int(x*S+w/2),int(z*S+w/2+160))
    for x in(-210,-126,-42,42,126,210):
        for z in(42,-42,-126,-210):cv2.rectangle(m,P(x-37,z-37),P(x+37,z+(28 if z==42 else 37)),(74,70,64),-1)
    for a,b,c in((-42,40,1),(-42,-210,1),(-42,-126,0),(42,-210,1),(126,-210,1)):
        if c:cv2.rectangle(m,P(a-33,b-30),P(a+33,b+28),(78,122,70),-1)
    pts=np.array([P(x,104+10*math.sin(x/80)) for x in range(-420,421,10)],np.int32);cv2.polylines(m,[pts],False,(190,140,60),int(26*S),cv2.LINE_AA)
    R_=lambda a,b,q=12:cv2.line(m,P(*a),P(*b),(196,190,184),int(q*S),cv2.LINE_AA)
    for z in(0,-84,-168):R_((-420,z),(420,z))
    for x in(-168,-84,84,168):R_((x,-250),(x,72))
    R_((0,-340),(0,420));cv2.circle(m,P(0,0),int(18*S),(196,190,184),-1,cv2.LINE_AA);cv2.circle(m,P(0,0),int(6*S),(78,122,70),-1,cv2.LINE_AA)
    INF['ham']=m;INF['P']=P;INF['SS']=S
    INF['yp']=np.array([[x*S+w/2,z*S+w/2+160] for x,z in I['yol']],np.float32)
def parla(f,x0,y0,x1,y1,r,renk=(38,24,16),o=.62):
    x0,y0,x1,y1=[int(v) for v in(x0,y0,x1,y1)];r=int(r);q=('p',x1-x0,y1-y0,r)
    if q not in _s:
        S=3;i=Image.new('L',((x1-x0)*S,(y1-y0)*S),0);ImageDraw.Draw(i).rounded_rectangle((0,0,(x1-x0)*S-1,(y1-y0)*S-1),r*S,fill=255);_s[q]=np.array(i.resize((x1-x0,y1-y0),Image.LANCZOS)).astype(np.float32)[...,None]/255
    a=_s[q]*o;d=f[y0:y1,x0:x1];d[:]=(d*(1-a)+np.array(renk,np.float32)*a).astype(np.uint8)
def yaz(f,t,x,y,s,renk=(255,255,255),k=0,al='c',o=1.):
    b,L=yazi(t,s,renk,k);x-={'c':L/2,'l':0,'r':L}[al]+k+2;blit(f,b,x,y-b.shape[0]/2,o)
def HUD(f,t,r):
    S=r['S'];v=S['v']*3.6;so=T['Z']['son'];o=ease((t-.5)/.4)*(1-ease((t-so)/.5));kp=INF['dur'];n=sum(1 for k in kp if k['t']<=t);ku=1.
    if o>.02:
        g=f.copy() if o<.98 else f
        # görev kutusu
        X=W/2;Y=J(150 if not YAT else 78);k=kp[min(n,len(kp)-1)];mes=max(0,k['s']-S['s']);bw=J(620);bh=J(118)
        parla(g,X-bw/2,Y-bh/2,X+bw/2,Y+bh/2,J(34));yaz(g,f"GÖREV {min(n+1,len(kp))}/{len(kp)}",X-bw/2+J(38),Y-J(26),J(28),(255,205,50),0,'l');yaz(g,k['ad'],X-bw/2+J(38),Y+J(20),J(46),(255,255,255),0,'l');yaz(g,f"{int(round(mes/5)*5)} m",X+bw/2-J(38),Y,J(46),(120,225,255),0,'r')
        for i in range(len(kp)):cv2.circle(g,(int(X+(i-(len(kp)-1)/2)*J(34)),int(Y+bh/2+J(26))),J(9),(50,205,255) if i<n else (120,110,105),-1,cv2.LINE_AA)
        # mini harita
        R=J(132);cx,cy=(J(172),J(430)) if not YAT else (J(190),H-J(200));sc=OL*1.05;an=S['ry'];S2=INF['SS'];px=S['x']*S2+850;py=S['z']*S2+1010
        c,s=math.cos(an)*sc,math.sin(an)*sc;A=np.array([[c,-s,0],[s,c,0]],np.float32);A[:,2]=np.array([R,R*1.25])-A[:,:2]@np.array([px,py]);mm=cv2.warpAffine(INF['ham'],A,(2*R,2*R),flags=cv2.INTER_AREA,borderValue=(58,78,52))
        yp=(INF['yp']@A[:,:2].T+A[:,2]);i0=int(S['s']/INF['top']*len(yp));cv2.polylines(mm,[np.round(yp[i0:]*8).astype(np.int32)],False,(50,205,255),J(8),cv2.LINE_AA,3)
        for i,k2 in enumerate(kp):
            if i>=n:
                q=A[:,:2]@np.array([k2['x']*S2+850,k2['z']*S2+1010])+A[:,2]-R;d=np.hypot(*q);q=q*min(1,(R-J(20))/max(d,1))+R
                if i==n or d<R:cv2.circle(mm,(int(q[0]),int(q[1])),J(13 if i==n else 8),(255,255,255),-1,cv2.LINE_AA);cv2.circle(mm,(int(q[0]),int(q[1])),J(9 if i==n else 5),(56,70,214),-1,cv2.LINE_AA)
        tr=np.array([[0,-19],[13,14],[0,7],[-13,14]])*OL+np.array([R,R*1.25]);cv2.fillPoly(mm,[np.round(tr*8).astype(np.int32)],(255,255,255),cv2.LINE_AA,3)
        if 'mk' not in _s or _s['mk'].shape[0]!=2*R:
            z=np.zeros((2*R*2,2*R*2),np.uint8);cv2.circle(z,(2*R,2*R),2*R-4,255,-1,cv2.LINE_AA);_s['mk']=cv2.resize(z,(2*R,2*R),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255
        d=g[cy-R:cy+R,cx-R:cx+R];d[:]=(d*(1-_s['mk']*.94)+mm*_s['mk']*.94).astype(np.uint8);cv2.circle(g,(cx,cy),R,(38,24,16),J(10),cv2.LINE_AA);cv2.circle(g,(cx,cy),R-J(1),(255,255,255),J(4),cv2.LINE_AA)
        # hız göstergesi
        gx,gy=(W-J(172),J(430)) if not YAT else (W-J(190),H-J(200))
        parla(g,gx-R,gy-R,gx+R,gy+R,R,o=.62);cv2.ellipse(g,(gx,gy),(R-J(16),)*2,0,135,405,(95,85,80),J(13),cv2.LINE_AA);u=min(1,v/90);col=(255,216,89) if v<52 else (50,205,255);cv2.ellipse(g,(gx,gy),(R-J(16),)*2,0,135,135+270*u,col,J(13),cv2.LINE_AA)
        yaz(g,str(int(round(v))),gx,gy-J(8),J(84));yaz(g,'km/s',gx,gy+J(48),J(26),(200,208,220));vt=1 if v<18 else 2 if v<34 else 3 if v<50 else 4;yaz(g,str(vt) if v>1 else 'P',gx,gy+J(94),J(36),(255,205,50))
        # sinyal
        for a,b,yn in T['sinyal']:
            if a<=t<b and int((t-a)/.36)%2==0:
                x=gx-yn*0;y=gy-R-J(38);p=np.array([[yn*30,0],[0,-24],[0,-10],[-yn*26,-10],[-yn*26,10],[0,10],[0,24]])*OL+np.array([x,y]);cv2.fillPoly(g,[np.round(p*8).astype(np.int32)],(120,235,110),cv2.LINE_AA,3)
        if g is not f:f[:]=cv2.addWeighted(f,1-o,g,o,0)
    # durak alındı
    for i,k in enumerate(kp):
        d=t-k['t']
        if 0<=d<1.5 and i<len(kp)-1:
            q=min(1,(1.5-d)/.3);z=pop(d/.25);yy=J((640 if not YAT else 230))-ease(d/1.5)*J(40);yaz(f,k['ad'],W/2,yy,max(8,int(J(82)*max(.3,z))),(255,205,50),J(10),'c',q);yaz(f,'+100 PUAN',W/2,yy+J(78),J(50),(255,255,255),J(8),'c',q)
    ap=1.7
    for a,b,m1,m2 in T['yazilar']:
        if a<=t<b:
            q=ease((t-a)/.2)*ease((b-t)/.25);yy=J(700 if not YAT else 330);yaz(f,m1,W/2,yy,J(92),(255,255,255),J(11),'c',q)
            if m2:yaz(f,m2,W/2,yy+J(100),J(62),(255,205,50),J(9),'c',q)
    if t<.0:f[:]=0
    return f

async def calis(no,kareler,yol):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=await b.new_page(viewport={'width':300,'height':300})
        g.on('pageerror',lambda e:print('HATA',e,flush=True));g.on('console',lambda m:print('K',m.text[:900],flush=True) if m.type=='error' or 'TRAFIK' in m.text else None)
        await g.goto(f'file://{D}/sehir.html?ss={SS}&w={W}&h={H}&sm={os.environ.get('SM','3072')}');await g.wait_for_function('window.YUKLU');await g.evaluate('z=>kur(z)',T['Z']);I=await g.evaluate('()=>({sure:SUREM,top:TOPLAM,yol:YOLU,dur:DUR,v:Array.from({length:Math.ceil((SUREM+10)*20)},(_,i)=>{const q=SUR(i/20);return[q.v,q.e,q.s]})})');bilgi(I)
        ff=None
        if yol:ff=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -g 60 -threads 1 {yol}'.split(),stdin=subprocess.PIPE)
        z=time.time()
        for n,k in enumerate(kareler):
            t=k/F;r=await g.evaluate('t=>kare(t)',t);f=cv2.imdecode(np.frombuffer(base64.b64decode(r['j']),np.uint8),1);f=HUD(f,t,r)
            if ff:ff.stdin.write(f.tobytes())
            else:cv2.imwrite(f'{D}/k_{t:05.1f}.jpg',f,[1,92])
            if n%60==0:print(no,n,len(kareler),round((time.time()-z)/(n+1),2),flush=True)
        if ff:ff.stdin.close();ff.wait()
        await b.close()
if __name__=='__main__':
    if sys.argv[1]=='kare' and 'HAZIR' not in T:pass
    if sys.argv[1]=='kare':asyncio.run(calis(0,[int(float(x)*F) for x in sys.argv[2:]],None))
    elif sys.argv[1]=='ara':
        a,b=int(sys.argv[2]),int(sys.argv[3]);asyncio.run(calis(0,range(a,b),f'{D}/'+sys.argv[4]))
    else:
        N=int(T['sure']*F);n=int(sys.argv[3]) if len(sys.argv)>3 else 2;P=[Process(target=lambda i:asyncio.run(calis(i,range(N*i//n,N*(i+1)//n),f'{D}/{AD}_p{i}.mp4')),args=(i,)) for i in range(n)]
        [x.start() for x in P];[x.join() for x in P];open(f'{D}/l.txt','w').write(''.join(f"file '{D}/{AD}_p{i}.mp4'\n" for i in range(n)));subprocess.check_call(f'ffmpeg -y -v error -f concat -safe 0 -i {D}/l.txt -c copy {D}/{sys.argv[2]}'.split())
