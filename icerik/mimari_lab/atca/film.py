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
    kn=T['Z'].get('kaynak')
    if kn and kn[0]<=t<kn[1]:
        y_,l_=yazi(kn[2],J(28),(255,255,255),J(4));blit(f,y_,W/2-l_/2,H-J(330),.9)
    Yl=T['Z'].get('yil')
    if Yl:
        a=max((y for y in Yl if y[0]<=t),key=lambda y:y[0],default=None)
        if a and a[1]:
            n=next((y for y in Yl if y[0]>a[0]),a);yy=a[1]
            if len(a)>2 and isinstance(n[1],int):yy=int(a[1]+(n[1]-a[1])*min(1,(t-a[0])/max(.01,n[0]-a[0])))
            k=kutu(str(yy),(28,32,46),J(74));p=pop((t-Yl[0][0])/.3);blit(f,k,W/2-k.shape[1]/2,J(130),min(1,p))
    for g in T['altyazi']:
        if g['b']<=t<g['s']:
            B,G,KK=(J(60),J(17),J(8)) if YAT else (J(78),J(20),J(10));sat=[[]];w=0
            for q in g['k']:
                l=yazi(q['k'],B,(255,255,255),KK)[1]
                if w and w+l>(1500 if YAT else 930)*OL:sat.append([]);w=0
                sat[-1].append((q,l));w+=l+G
            u=pop((t-g['b'])/.16+.55);y0=J(950 if YAT else (345 if T['Z'].get('yil') else 300))-(len(sat)-1)*J(48)
            for i,L in enumerate(sat):
                x=W/2-(sum(l for _,l in L)+G*(len(L)-1))/2
                for q,l in L:
                    blit(f,yazi(q['k'],B,(255,205,50) if q['b']<=t<q['s'] else (255,255,255),KK)[0],x-KK-2,y0+i*J(96)-KK+(1-u)*22*OL,min(1,u+.2));x+=l+G
    cv2.rectangle(f,(0,0),(int(W*t/T['sure']),J(9)),(50,205,255),-1);return f
async def calis(no,kareler,yol):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=await b.new_page(viewport={'width':300,'height':300})
        g.on('pageerror',lambda e:print('HATA',e,flush=True));g.on('console',lambda m:print('K',m.text[:900],flush=True) if m.type in('error','warning') else None)
        await g.goto(f'file://{D}/sehir.html?ss={SS}&w={W}&h={H}&sm={os.environ.get('SM','3072')}');await g.wait_for_function('window.YUKLU');await g.evaluate('z=>kur(z)',T['Z'])
        ff=None
        if yol:ff=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {F} -i - -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -g 60 -threads 1 {yol}'.split(),stdin=subprocess.PIPE)
        z=time.time()
        for n,k in enumerate(kareler):
            t=k/F;r=await g.evaluate('t=>kare(t)',t);f=cv2.imdecode(np.frombuffer(base64.b64decode(r['j']),np.uint8),1);f=ustyazi(f,t,r['M'])
            if ff:ff.stdin.write(f.tobytes())
            else:cv2.imwrite(f'{D}/k_{t:05.1f}.jpg',f,[1,92])
            if n%60==0:print(no,n,len(kareler),round((time.time()-z)/(n+1),2),flush=True)
        if ff:ff.stdin.close();ff.wait()
        await b.close()
if __name__=='__main__':
    if sys.argv[1]=='kare':asyncio.run(calis(0,[int(float(x)*F) for x in sys.argv[2:]],None))
    elif sys.argv[1]=='ara':
        a,b=int(sys.argv[2]),int(sys.argv[3]);asyncio.run(calis(0,range(a,b),f'{D}/'+sys.argv[4]))
    else:
        N=int(T['sure']*F);n=int(sys.argv[3]) if len(sys.argv)>3 else 2;P=[Process(target=lambda i:asyncio.run(calis(i,range(N*i//n,N*(i+1)//n),f'{D}/{AD}_p{i}.mp4')),args=(i,)) for i in range(n)]
        [x.start() for x in P];[x.join() for x in P];open(f'{D}/l.txt','w').write(''.join(f"file '{D}/{AD}_p{i}.mp4'\n" for i in range(n)));subprocess.check_call(f'ffmpeg -y -v error -f concat -safe 0 -i {D}/l.txt -c copy {D}/{sys.argv[2]}'.split())
