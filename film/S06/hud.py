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
