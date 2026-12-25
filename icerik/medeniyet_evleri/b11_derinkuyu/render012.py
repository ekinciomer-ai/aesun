"""Bölüm 11 · Derinkuyu. VY bugün kasaba geniş, GY kesilmemiş toprak, KY bugün kesit (boş), DY MS 900 kesit (dolu), AY ahır, MY mutfak, PY şarap presi,
CY kilise, BY baca-kuyu, EY 1963 evin duvarı, TY taş kapı açık, TK kapalı. Kesit düzlemi y=0, odalar +y içeri. Oda dağılımı temsilîdir."""
from ortak import *
import bugun as bb
for a,c in dict(tuf1=(.84,.70,.50),oda=(.80,.66,.47),odaz=(.62,.50,.36),badana=(.90,.86,.76),tasev=(.80,.70,.54),tasev2=(.72,.62,.47),yun1=(.52,.20,.14),yun2=(.24,.34,.46),yun3=(.62,.50,.26),yun4=(.40,.42,.24),keten=(.88,.82,.68),kup=(.66,.35,.20),kup2=(.76,.50,.30),su=(.20,.46,.58),sarap=(.42,.08,.16),uzum=(.30,.12,.34),saman=(.86,.70,.32),ekmek=(.70,.42,.16),hasir=(.76,.60,.34),demir=(.34,.34,.36),siyahs=(.06,.05,.05),koyun=(.92,.88,.78),inek=(.52,.30,.17),degir=(.62,.58,.52),asfalt=(.46,.45,.44),kirmizi=(.64,.15,.09),mavi=(.16,.32,.52),altins=(.88,.64,.18),siva63=(.70,.78,.72),dam=(.68,.56,.40)).items():M[a]=mat(a,c,.9,o=.8)
M['alev']=mat('alev',(1.,.62,.16),.6);karis('ovaz',(.72,.64,.38),(.60,.58,.30),.03);karis('bahce',(.52,.56,.26),(.66,.60,.34),.06)
def kesitm():   # katmanlı tüf kesiti
    m=bpy.data.materials.new('kesit');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.95;g=n.nodes.new('ShaderNodeNewGeometry');v=n.nodes.new('ShaderNodeMapping');v.inputs['Scale'].default_value=(.035,.03,.22);t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.;t.inputs['Detail'].default_value=6;r=n.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.32;e[1].position=.70;e[0].color=(.56,.42,.27,1);e[1].color=(.84,.70,.49,1);q=e.new(.5);q.color=(.72,.56,.37,1)
    n.links.new(g.outputs['Position'],v.inputs[0]);n.links.new(v.outputs[0],t.inputs['Vector']);n.links.new(t.outputs[0],r.inputs[0]);n.links.new(r.outputs[0],b.inputs['Base Color']);M['kesit']=m
kesitm()
REN=('yun1','yun2','yun3','keten','yun4','yun1')
KOL=(((.15,-.5),(.1,-.5)),((.8,.0),(.1,-.5)),((.55,-.15),(.55,-.15)),((.1,.75),(.1,-.5)),((.7,.1),(.7,.1)),((.30,-.12),(.30,-.12)))
def yuz(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.030)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98);t=L();kapsul(t,(0,-b*.052,b*.925),(0,-b*.063,b*.904),.007,.013,7);t.tasi(x,y,z,g).ob('ten',98,False)
def kisi(x,y,z,g,i=0,k=0,b=1.62,e=0,ayr=True):   # yün gömlekli köylü; i tek ise başörtülü
    if ayr:yuz(x,y,z,g,b)
    insan(x,y,z,g,REN[i%6],90+i%6,KOL[k],b,e,.08,.95 if i%2 else .55)
    if i%2:t=L();t.torna([(b*.10,b*.77),(b*.085,b*.84),(b*.076,b*.93),(b*.055,b*.99),(.01,b*1.01)],0,b*.030,14,lambda a,q:1 if sin(a)>-.45 else .55);t.tasi(x,y,z,g).ob(('badana','yun1','yun2')[(i//2+(1 if i%6 in(3,) else 0))%3],90+i%6)
def kup_(t,x,y,z,s=1.):t.torna([(.05*s,z),(.18*s,.10*s+z),(.27*s,.36*s+z),(.27*s,.56*s+z),(.16*s,.80*s+z),(.14*s,.86*s+z),(.19*s,.92*s+z)],x,y,14)
def hayvan(x,y,z,g,tip,pid):   # inek / koyun
    t=L();s=1. if tip=='inek' else .58;kal=.30 if tip=='inek' else .42
    kapsul(t,(0,.65*s,1.02*s),(0,-.65*s,1.05*s),kal*s,kal*s*.95,14);kapsul(t,(0,-.6*s,1.15*s),(0,-1.0*s,1.38*s),.17*s,.13*s,10);[kapsul(t,(a*s,b*s,.9*s),(a*s,b*s,.03),.075*s,.055*s,8) for a in(-.17,.17) for b in(-.5,.5)];t.tasi(x,y,z,g).ob(tip,pid,False)
    t=L();kapsul(t,(0,-.95*s,1.42*s),(0,-1.42*s,1.18*s),.14*s,.09*s,10);[kapsul(t,(q*.10*s,-1.0*s,1.45*s),(q*.30*s,-1.0*s,1.44*s),.045*s,.02*s,6) for q in(-1,1)];t.tasi(x,y,z,g).ob(tip if tip=='inek' else 'siyahs',pid,False)
    if tip=='inek':t=L();[kapsul(t,(q*.09,-.98,1.53),(q*.24,-1.02,1.76),.03,.008,6) for q in(-1,1)];t.tasi(x,y,z,g).ob('keten',pid,False)
def lamba(x,y,z,e=26,a=True,c=(1,.70,.38)):
    if a:t=T();t.torna([(.05,z),(.11,z+.04),(.12,z+.07)],x,y,12);t.ob('kup',72);t=T();t.torna([(.02,z+.06),(.045,z+.12),(.02,z+.20),(.003,z+.27)],x,y,8);t.ob('alev',73)
    isik((x,y-.12,z+.42),e,.12,c)
GEN=('GY','KY','DY','AY','MY','PY','CY','BY')
# katlar: 17 kat, 5 m aralık; taban kotu -5(k+1)
KT=[-5.2-4.98*k for k in range(17)];YUK=3.3
def odalar():
    r=random.Random(21);O=[];tur=['depo','oda','kiler','oda','depo','yatak']
    for k,z in enumerate(KT):
        kap=27-abs(k-6)*.9 if k<14 else 17-(k-14)*2.5;x=-kap+r.uniform(0,2.5)
        while x<kap-3:
            w=r.uniform(4.2,7.8)
            if x<1.6 and x+w>-1.6:x=1.75;continue   # büyük baca
            if x+w>kap+2:break
            O.append(dict(x0=x,x1=x+w,z=z,k=k,h=YUK+r.uniform(-.35,.15),t=r.choice(tur)));x+=w+r.uniform(1.3,2.4)
    def oz(k,sx,t,w):   # belirli odaları sabitle
        z=KT[k];O[:]=[o for o in O if not(o['k']==k and o['x1']>sx-1.3 and o['x0']<sx+w+1.3)];O.append(dict(x0=sx,x1=sx+w,z=z,k=k,h=3.5,t=t))
    oz(1,-15,'ahir',9.);oz(3,5.,'mutfak',7.6);oz(5,-14.,'pres',8.);oz(8,5.5,'kilise',7.2)
    return O
def oda_yap(o,pid,n=10):   # kemer kesitli oda: iç yüzey + ön yüzde köşe dolgusu
    x0,x1,z,h=o['x0']+.012,o['x1']-.012,o['z']+.012,o['h']-.02;d=6.2 if o['t'] in('kilise','ahir','pres','mutfak') else 4.4;R=h-1.9;c=(x0+x1)/2;a=(x1-x0)/2
    P=[(x0,z)]+[(c-a*cos(pi*i/n),z+1.9+R*sin(pi*i/n)) for i in range(n+1)]+[(x1,z)]
    m=len(P);v=[(x,.0,q) for x,q in P]+[(x,d,q) for x,q in P];f=[(i,i+1,m+i+1,m+i) for i in range(m-1)];ob('oda',v,f,'oda',pid);ob('arka',[(x,d,q) for x,q in P],[tuple(range(m))],'odaz' if 0 else 'oda',pid);ob('tab',[(x0,0,z),(x1,0,z),(x1,d,z),(x0,d,z)],[(0,1,2,3)],'dam',pid)
    t=T()
    for s in(0,1):
        K=P[1:n//2+2] if s==0 else P[n//2+1:n+2];kx=x0-.06 if s==0 else x1+.06;c_=K[-1] if s==0 else K[0];w_=K[0] if s==0 else K[-1];Q=[(kx,z+h+.07),(kx,w_[1])]+(K if s==0 else K[::-1])+[(c_[0],z+h+.07)];j=len(t.v);t.v+=[(x,-.004,q) for x,q in Q];t.f.append(tuple(range(j,j+len(Q))))
    t.ob('kesit',10);return d
def esya(o,r,q):   # dolu odalar
    x0,x1,z,t=o['x0'],o['x1'],o['z'],o['t'];w=x1-x0;c=(x0+x1)/2;K_=T();A=T();H=T();S_=T()
    if t=='depo':
        [kup_(K_,x0+.7+i*.75,1.0+.5*(i%2)+j*1.1,z,1.35) for i in range(int((w-1)/.75)) for j in range(2)]
    elif t=='kiler':
        for i in range(int((w-1)/.8)):S_.torna([(.25,z),(.37,z+.14),(.38,z+.5),(.25,z+.7),(.10,z+.78),(.16,z+.9)],x0+.7+i*.8,1.2+.4*(i%2),12)
        A.kutu(x0+.5,x1-.5,3.4,4.0,z+1.1,z+1.18);[kup_(K_,x0+.9+i*.6,3.7,z+1.18,.6) for i in range(int((w-1.4)/.6))]
    elif t=='oda':
        A.kutu(c-.8,c+.8,1.6,2.4,z+.38,z+.46).kutu(c-.7,c-.6,1.7,2.3,z,z+.38).kutu(c+.6,c+.7,1.7,2.3,z,z+.38);[S_.torna([(.10,z+.46),(.15,z+.53),(.01,z+.58)],c-.5+i*.4,2,10) for i in range(3)];H.kutu(x0+.4,x1-.4,.9,3.4,z,z+.03);kup_(K_,x1-.6,3.4,z,1.1)
    elif t=='yatak':
        for i in range(max(1,int(w/2.2))):X=x0+.4+i*2.1;S_.kutu(X,X+1.7,2.2,3.2,z,z+.22);H.kutu(X+.35,X+1.72,2.15,3.25,z+.2,z+.28)
        kup_(K_,x1-.6,1.2,z,1.)
    K_.ob('kup',74,False);A.ob('ahsap',75);H.ob(('yun1','yun2','yun3')[q%3],76);S_.ob('hasir',77,False)
def oz_esya(O,dolu):
    for o in O:
        x0,x1,z,t=o['x0'],o['x1'],o['z'],o['t'];c=(x0+x1)/2
        if t=='ahir':   # yemlik oyukları kayadan (iki dönemde de)
            T().kutu(x0+.3,x1-.3,4.9,5.7,z,z+.85).ob('oda',78);T().kutu(x0+.5,x1-.5,5.0,5.5,z+.85,z+.87).ob('saman' if dolu else 'siyahs',79)
            if dolu:
                for i,(q,tp) in enumerate(((1.2,'inek'),(3.1,'inek'),(5.0,'inek'))):hayvan(x0+q+.3,3.4,z,pi+.12*(i-1),tp,80+i)
                for i,(q,y,g) in enumerate(((6.7,2.6,.9),(7.7,3.4,2.2),(6.3,1.3,-1.2),(7.9,1.6,1.6))):hayvan(x0+q,y,z,g,'koyun',84+i)
                kisi(x0+4.6,1.2,z,.3,0,2);kisi(x0+2.2,1.3,z,pi/2+.4,3,1);t=T();[t.torna([(.9-.3*q,z+.0),(.7,z+.35),(.3,z+.62),(.01,z+.7)],x0+.95,1.2,14,lambda a,u:1+.1*sin(5*a)) for q in range(1)];t.ob('saman',88,False);t=T();[kup_(t,x1-.7,1.+.0,z,1.)];t.ob('kup',74,False)
        if t=='mutfak':
            T().torna([(1.0,z),(1.05,z+.35),(.95,z+.62),(.5,z+.66),(.42,z+.60),(.40,z+.3)],x0+2.0,3.4,22).ob('oda',78);T().kutu(x0+4.4,x1-.35,4.9,5.7,z,z+.85).ob('oda',78)   # tandır + tezgâh
            if dolu:
                t=T();[t.torna([(.03,z+.35),(.10,z+.55),(.05,z+.8),(.004,z+.98)],x0+2.0+.2*cos(i*2.1),3.4+.2*sin(i*2.1),8) for i in range(4)];t.ob('alev',73);isik((x0+2.,2.9,z+1.1),70,.15,(1,.55,.22));K_=T();[kup_(K_,x0+4.8+i*.5,5.3,z+.85,.62) for i in range(5)];kup_(K_,x0+.5,1.6,z,1.3);kup_(K_,x0+.6,4.9,z,1.3);K_.ob('kup',74,False)
                A=T();A.kutu(x0+4.6,x0+6.6,1.7,2.6,z+.62,z+.72);[A.kutu(a,a+.09,b,b+.09,z,z+.62) for a in(x0+4.7,x0+6.4) for b in(1.75,2.45)];A.ob('ahsap',75);t=T();[t.torna([(.15,z+.72),(.18,z+.79),(.01,z+.86)],x0+4.9+i*.36,2.0+.3*(i%2),12) for i in range(5)];t.ob('ekmek',77)
                kisi(x0+3.2,2.6,z,-pi/2-.5,1,4);kisi(x0+5.6,3.2,z,.05,3,2);kisi(x0+4.0,1.0,z,pi/2+.3,0,1);kisi(x0+7.0,1.2,z,-.6,5,2,1.25)
        if t=='pres':
            T().kutu(x0+.5,x0+4.3,2.6,5.6,z,z+1.0).ob('oda',78);T().kutu(x0+.8,x0+4.0,2.9,5.3,z+1.0,z+1.01).ob('uzum' if dolu else 'odaz',79);t=T();t.kutu(x0+.5,x0+4.3,2.6,2.85,z+1.,z+1.35).kutu(x0+.5,x0+.75,2.85,5.6,z+1,z+1.35).kutu(x0+4.05,x0+4.3,2.85,5.6,z+1,z+1.35);t.ob('oda',78);T().torna([(.62,z),(.66,z+.4),(.56,z+.42),(.54,z+.25)],x0+2.4,1.7,20).ob('oda',78)
            if dolu:
                T().torna([(.54,z+.30),(.54,z+.31)],x0+2.4,1.7,20).ob('sarap',79);t=T();kapsul(t,(x0+2.4,2.62,z+.9),(x0+2.4,2.1,z+.82),.05,.05,8);kapsul(t,(x0+2.4,2.1,z+.8),(x0+2.4,1.95,z+.32),.035,.03,7);t.ob('sarap',79,False);t=T();rr_=random.Random(3);[t.torna([(.01,z+1.0),(.09,z+1.06),(.01,z+1.14)],x0+rr_.uniform(.9,3.9),rr_.uniform(3.0,5.2),6) for _ in range(90)];t.ob('uzum',89,False)
                kisi(x0+1.6,3.8,z+1.0,.4,0,5);kisi(x0+3.0,4.2,z+1.0,-.4,2,5);kisi(x0+3.6,1.4,z,pi/2+pi+.0,1,2);K_=T();[kup_(K_,x0+5.0+i*.72,3.9+.7*j,z,1.5) for i in range(4) for j in range(2)];K_.ob('kup',74,False);kisi(x0+6.2,2.2,z,pi-.3,4,2);t=T();[t.torna([(.22,z),(.34,z+.2),(.38,z+.42),(.30,z+.5),(.01,z+.56)],x0+5.2+i*.9,1.1,14) for i in range(2)];t.ob('hasir',77);t=T();[t.torna([(.01,z+.46),(.11,z+.54),(.01,z+.64)],x0+5.2+i*.9+.16*cos(j),1.1+.16*sin(j),6) for i in range(2) for j in range(7)];t.ob('uzum',89,False)
        if t=='kilise':
            t=T();[t.kutu(a,a+.45,4.5,4.95,z,z+2.5) for a in(x0+1.7,x1-2.15)];t.kutu(x0+.1,x1-.1,4.45,5.,z+2.5,z+2.72);t.ob('badana',78);T().kutu(c-.75,c+.75,5.2,6.0,z,z+1.0).ob('badana',78);t=T();t.kutu(c-.09,c+.09,6.12,6.18,z+1.35,z+2.75).kutu(c-.45,c+.45,6.12,6.18,z+2.15,z+2.33);t.ob('kirmizi',79);t=T();[t.kutu(a-.05,a+.05,6.14,6.18,z+1.7,z+2.3).kutu(a-.2,a+.2,6.14,6.18,z+2.02,z+2.12) for a in(x0+.95,x1-.95)];t.ob('kirmizi',79)
            if dolu:
                [lamba(c+q,5.45,z+1.0,24) for q in(-.55,.55)];kisi(c,4.1,z,pi,2,5,1.66);[kisi(c+a,b,z,pi+.15*a,i,5,1.45+.05*(i%4)) for i,(a,b) in enumerate(((-2.4,2.6),(-1.4,2.3),(1.3,2.5),(2.4,2.4),(-2.,1.1),(-.7,1.3),(.8,1.2),(2.0,.9)))]
if ad in GEN:
    r=random.Random(5);dolu=ad not in('GY','KY');solid=ad=='GY';O=odalar();N_=dict(ust=(0,0,0),dip=(0,0,-85),t0=(-31.5,0,0),t1=(-31.5,0,-85),mer=(0,0,0),b0=(0,0,-1),b1=(0,0,-55))
    for o in O:
        if o['t'] in('ahir','mutfak','pres','kilise'):N_[o['t']]=((o['x0']+o['x1'])/2,1,o['z']+1.4)
    q={'AY':'ahir','MY':'mutfak','PY':'pres','CY':'kilise'}.get(ad)
    if q:o=next(o for o in O if o['t']==q);c=(o['x0']+o['x1'])/2;kam((c-1.8,-15.5,o['z']+4.6),(c,1.5,o['z']+1.75),52)
    elif ad=='BY':kam((-3.5,-27,-46.),(.0,1.2,-49.4),60)
    else:kam((0,-190,22),(0,0,-37.2),114)
    S.camera.data.clip_end=20000
    D=[];T_=[]   # kesit yüzü delikleri
    if not solid:
        for o in O:D.append((o['x0'],o['x1'],o['z'],o['z']+o['h']))
        for k in range(17):   # aynı kattaki odaları bağlayan tüneller
            q=sorted((o for o in O if o['k']==k),key=lambda o:o['x0'])
            for a,b in zip(q,q[1:]):
                T_+=[(a['x1'],b['x0'],a['z'],a['z']+1.85)] if a['x1']*b['x0']>0 or k>10 else [(a['x1'],-.95,a['z'],a['z']+1.85),(.95,b['x0'],a['z'],a['z']+1.85)]   # baca kesintisiz iner
        rk=random.Random(8);M_=[]
        for k in range(16):   # katlar arası merdiven kovaları
            for sx in rk.sample((-17.6,-12.4,-7,7,12.6,17.6),2):
                a=[o for o in O if o['k']==k and o['x0']+.3<sx-1.2 and o['x1']-.3>sx+1.2];b=[o for o in O if o['k']==k+1 and o['x0']+.3<sx-1.2 and o['x1']-.3>sx+1.2]
                if a and b and a[0]['t'] in('oda','depo','kiler','yatak') and b[0]['t'] in('oda','depo','kiler','yatak'):M_.append((sx,b[0]['z'],a[0]['z'],b[0]['h']))
        D+=T_+[(sx-1.1,sx+1.1,z0+h-1.6,z1+.02) for sx,z0,z1,h in M_]+[(-.8,.8,-55.5,.5)]+[(x-.22,x+.22,z,.5) for x,z in((-21.5,-32),(-3.4 if 0 else 21.2,-37),)]+[(-6.2,-4.2,KT[0]+.02,.5)]
        D=[(a,b,max(-88,c),min(0,d)) for a,b,c,d in D]
    T().duvar(-60,60,-96,0,D,0,.35).ob('kesit',10);T().kutu(-60,60,0,.35,-130,-96).ob('kesit',10)
    T().kutu(-60,60,.4,90,-.5,-.02).ob('bahce' if not dolu else 'ovaz',11) if solid else T().kutu(-60,-7,.4,90,-.5,-.02).kutu(-4,-1,.4,90,-.5,-.02).kutu(1,60,.4,90,-.5,-.02).kutu(-7,-4,6,90,-.5,-.02).kutu(-1,1,2.1,90,-.5,-.02).ob('bahce' if not dolu else 'ovaz',11)
    ob('ova',[(-3000,90,-.6),(3000,90,-.6),(3000,2600,-.6),(-3000,2600,-.6)],[(0,1,2,3)],'ovaz',8);v=[];f=[]   # ufukta sönmüş yanardağ
    for i in range(121):x=-1500+i*25;v+=[(x,1500,-20),(x,1500,20+230*math.exp(-abs((x-240)/330)**1.5)+90*math.exp(-abs((x+620)/300)**1.6)+10*noise.noise(Vector((x*.01,1,1))))]
    f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(120)];ob('dag',v,f,'tepe',9)
    if not solid:
        for i,o in enumerate(O):
            d=oda_yap(o,20+i%50)
            if ad in('AY','MY','PY','CY') and (abs((o['x0']+o['x1'])/2-c)>12 or abs(o['z']-next(p for p in O if p['t']==q_)['z'] if (q_:={'AY':'ahir','MY':'mutfak','PY':'pres','CY':'kilise'}[ad]) else 0)>11):continue
            if ad=='BY' and (abs((o['x0']+o['x1'])/2)>14 or abs(o['z']+49)>16):continue
            cx=(o['x0']+o['x1'])/2
            if dolu:
                esya(o,r,i);lamba(o['x0']+.6,2.6,o['z']+1.75,30,True);isik((cx,1.5,o['z']+2.7),24,.3,(1,.76,.48))
                if o['t'] in('oda','yatak','depo','kiler'):
                    for j in range(r.choice((1,2,2,3))):kisi(r.uniform(o['x0']+.8,o['x1']-.8),r.uniform(.5,1.1),o['z'],r.uniform(-1.2,1.2),r.randrange(6),r.randrange(6),r.choice((1.62,1.55,1.68,1.2)),0,ad not in('DY',))
            else:
                isik((cx,2,o['z']+2.7),30 if o['k']<8 else 16,.3,(1,.86,.66))
                if o['k']<8 and i%3==0:[bb.turist(cx+j*.9-.5,1.4+.4*j,o['z'],i+j,r.uniform(-1,1)) for j in range(2)]
        oz_esya(O,dolu)
        for x0,x1,z0,z1 in T_:   # tünel içleri
            z0+=.014;z1-=.01;t=T();t.v+=[(x0-.05,0,z0),(x1+.05,0,z0),(x1+.05,1.6,z0),(x0-.05,1.6,z0),(x0-.05,0,z1),(x1+.05,0,z1),(x1+.05,1.6,z1),(x0-.05,1.6,z1)];t.f+=[(0,1,2,3),(4,5,6,7),(3,2,6,7)];t.ob('odaz',71)
        t=T();u=T()
        for sx,z0,z1,h in M_:
            n=16;H=z1-z0;[t.kutu(sx-1.05,sx+1.05,.25+(n-1-j)*0+.12*0+j*.10,.25+(j+1)*.10+.02,z0,z0+(j+1)*H/n) for j in range(n)];u.kutu(sx-1.1,sx+1.1,2.0,2.1,z0+h-1.7,z1);u.kutu(sx-1.2,sx-1.1,.3,2.1,z0+h-1.4,z1).kutu(sx+1.1,sx+1.2,.3,2.1,z0+h-1.4,z1)
        t.ob('tuf1',70);u.ob('odaz',71)
        T().kutu(-.95,-.8,.3,1.9,-56,0).kutu(.8,.95,.3,1.9,-56,0).kutu(-.95,.95,1.9,2.05,-56,0).ob('odaz',69);T().kutu(-.8,.8,.02,1.9,-55.5,-53.6).ob('su',68);t=T()   # büyük baca-kuyu
        for x,z in((-21.5,-32),(21.2,-37)):t.kutu(x-.3,x+.3,.6,.75,z,0)
        t.ob('odaz',69);t=T();n=12;[t.kutu(-6.15,-4.25,.3+j*.38,.3+(j+1)*.38+.02,KT[0],-j*.40-.2) for j in range(n)];t.ob('tuf1',70);T().kutu(-6.35,-6.2,.3,6,KT[0],0).kutu(-4.2,-4.05,.3,6,KT[0],0).kutu(-6.3,-4.1,5.,5.1,KT[0],0).ob('odaz',69)
        for k in(2,4,6,9,11):   # tünel ağızlarında yuvarlak taş kapılar
            q=[t for t in T_ if abs(t[2]-KT[k])<.1]
            for x0,x1,z0,z1 in q[::2]:
                X=x0-.85 if x0!=.95 else x1+.85   # taş, bacanın değil odanın ağzında durur
                N_[f'kapi{k}_{0 if X<0 else 1}']=(X,.1,z0+.97);t=L();t.torna([(.12,0),(.95,0),(.97,.06),(.97,.24),(.95,.3),(.12,.3)],0,0,28);t.v=[(a,b,c) for a,b,c in t.v];t.v=[(X+a,.14+c*.9,z0+.97+b) for a,b,c in t.v];t.ob('degir',67)
        if dolu:   # kuyudan su çeken, bacadaki ip
            t=T();kapsul(t,(0,.8,-53.6),(0,.8,1.6),.03,.03,6);t.ob('ahsap',66);t=T();t.torna([(.14,-49.3),(.22,-49.2),(.25,-48.8),(.20,-48.78)],0,.8,14);t.ob('ahsap',66);[isik((0,-.6,z),30,.3,(.8,.9,1)) for z in(-52,-46,-38,-28,-16)] if ad!='BY' else [isik((0,-.9,z),60,.3,(.85,.92,1)) for z in(-53,-49,-45)]
        else:[isik((0,-.6,z),30,.3,(.8,.9,1)) for z in(-52,-40,-28,-14)]
    # yer üstü
    if ad in('GY','KY','DY'):
        if dolu:
            t=T();k=T()
            for i,(x,y,w,d,h) in enumerate(((-24,8,7,6,3.2),(-14,14,8,7,3.4),(9,7,7,6,3.1),(19,12,9,7,3.6),(28,6,6,6,3.),(-33,15,8,7,3.2),(3,20,8,7,3.4),(-5,27,9,7,3.5),(14,28,8,7,3.2),(-22,30,9,8,3.4),(27,27,8,7,3.4),(37,17,8,7,3.2))):
                T().duvar(x-w/2,x+w/2,0,h,[(x-.5,x+.5,0,2),(x+1.4,x+2.,1.3,2)],y-d/2,y-d/2+.4).kutu(x-w/2,x-w/2+.4,y-d/2+.4,y+d/2,0,h).kutu(x+w/2-.4,x+w/2,y-d/2+.4,y+d/2,0,h).kutu(x-w/2+.4,x+w/2-.4,y+d/2-.4,y+d/2,0,h).ob(('tasev','tasev2')[i%2],100+i*2);T().kutu(x-w/2-.15,x+w/2+.15,y-d/2-.15,y+d/2+.15,h,h+.3).ob('dam',101+i*2)
            for i in range(26):x=r.uniform(-28,28);kisi(x,r.uniform(.8,4),0,(pi/2 if x<-5 else -pi/2)+pi*0+r.uniform(-.3,.3),i,i%6,1.62,0,False)
            for i in range(9):hayvan(-12-i*1.5,2.4+(i%3)*.9,0,pi/2+.1,'koyun' if i%3 else 'inek',84+i)
            t=T();t.torna([(1.3,0),(1.3,.8),(.95,.82),(.95,.1)],0,1.2,20);t.ob('degir',65)
        else:
            for i,(x,y,w,d,h) in enumerate(((-24,9,9,8,6.5),(-13,12,8,8,3.6),(9,9,8,8,6.4),(19,10,9,8,3.8),(29,9,8,8,6.6),(-35,10,9,8,3.8),(-20,26,10,8,7),(-7,28,9,8,4),(5,27,9,8,6.5),(17,28,10,8,7),(29,27,9,8,4),(-34,27,9,8,6.8),(40,16,9,8,6.4))):ev(x,y,0,w,d,h,0,100+i*3,('siva','tasev','badana')[i%3],True)
            for x,m in((-3,'kirmizi'),(14,'beyaz'),(-30,'mavi')):t=T();t.kutu(x-2.1,x+2.1,1.2,2.9,.35,1.0).kutu(x-1.2,x+1.2,1.3,2.8,1.0,1.55);t.ob(m,64);t=T();[t.kutu(x+q-.32,x+q+.32,1.1,3.0,0,.65) for q in(-1.3,1.3)];t.ob('siyahs',63)
            if ad=='KY':[bb.turist(-9+i*1.1,2.6+.6*(i%2),0,i,pi/2+pi*0) for i in range(5)]
            T().kutu(-60,60,.6,4.4,-.2,.01).ob('asfalt',62)
        agac([(x,y,0,h) for x,y,h in((-44,20,8),(-28,20,7),(1,14,6),(36,30,8),(24,18,7),(-10,40,9),(12,42,9),(46,12,8),(-50,9,7),(48,30,8))],'selvi')
    bitir(N_,gunes=(-.45,-.72,.52),guc=3.0 if ad in('KY','DY','GY') else 1.7,gg=.75 if ad in('KY','DY','GY') else .5)
elif ad=='EY':   # 1963: bodrumda yıkılan duvar
    r=random.Random(3);kam((-1.6,-6.4,2.2),(.1,1,1.45),45);T().kutu(-4,4,-11,2.42,-.3,0).ob('dam',10);T().kutu(-4.4,-3.,-11,2.4,0,3.6).kutu(3.,4.4,-11,2.4,0,3.6).ob('siva63',12);T().kutu(-4,4,-11,2.4,3.4,3.7).ob('badana',13);t=T();[t.kutu(-3,3,y,y+.2,3.15,3.4) for y in(-6,-4.6,-3.2,-1.8,-.4,1.)];t.ob('ahsap',14)
    # taş örgü duvar, ortasında düzensiz delik
    t=T();sv=T();j=0;z=0
    while z<3.4:
        h=.30;x=-3.0-(j%2)*.25
        while x<3.0:
            w=r.uniform(.42,.66);cx,cz=x+w/2,z+h/2;R=1.05+.18*noise.noise(Vector((cx*1.4,cz*1.4,2)))
            if ((cx-.35)/(.95*R))**2+((cz-1.15)/(1.15*R))**2>1:
                X0,X1=max(-3,x),min(3,x+w);t.kutu(X0+.012,X1-.012,2.0+r.uniform(-.02,.03),2.4,z+.012,min(3.39,z+h-.012))
                if ((cx-.35)/1.6)**2+((cz-1.15)/1.75)**2>1:sv.kutu(X0,X1,1.955,1.98,z,min(3.4,z+h))
            x+=w
        z+=h;j+=1
    t.ob('tasev',15);sv.ob('siva63',16);o=dict(x0=-2.6,x1=3.4,z=-.02,h=3.2,t='kilise')   # arkadaki oyma oda
    n=12;P=[(-2.6,-.02)]+[(.4-3*cos(pi*i/n),1.8+1.4*sin(pi*i/n)) for i in range(n+1)]+[(3.4,-.02)];m=len(P);ob('od',[(x,2.42,q) for x,q in P]+[(x,8,q) for x,q in P],[(i,i+1,m+i+1,m+i) for i in range(m-1)],'oda',20);ob('ta',[(-2.6,2.4,-.01),(3.4,2.4,-.01),(3.4,8,-.01),(-2.6,8,-.01)],[(0,1,2,3)],'dam',21)
    t=T();t.duvar(-2.6,3.4,-.02,3.3,[(-.1,1.1,-.1,1.9)],8,8.4);t.ob('oda',22);T().kutu(-.4,1.5,8.4,12,-.3,.0).kutu(-.5,-.1,8.4,12,0,2).kutu(1.1,1.5,8.4,12,0,2).kutu(-.5,1.5,8.4,12,1.9,2.2).kutu(-.5,1.5,12,12.3,0,2.2).ob('odaz',23);[isik(p,e,.2,(1,.72,.42)) for p,e in(((.6,5.6,2.),75),((.5,9.6,1.5),22))]
    t=T();[tirtik(t,x,x+w,y,y+w*.8,0,w*.6,r,.04) for x,y,w in((r.uniform(-1.2,2.0),r.uniform(.5,1.9),r.uniform(.14,.42)) for _ in range(38))];t.ob('tasev',17)
    bb.turist(-1.25,.35,0,4,pi-.75);t=T();kapsul(t,(-.72,-.05,.32),(-.98,.18,1.12),.022,.022,8);t.ob('ahsap',30);t=T();kapsul(t,(-.93,-.18,.16),(-.50,.06,.20),.085,.085,10);t.ob('demir',31)   # balyozlu adam
    A=T();[A.kutu(-2.98,-2.45,-3.2,.2,q,q+.06) for q in(.9,1.6,2.3)];[A.kutu(-2.98,-2.9 if 0 else -2.45,y,y+.08,0,2.4) for y in(-3.2,.12)];A.ob('ahsap',32);K_=T();[kup_(K_,-2.7,-2.9+i*.5,q+.06,.5) for q in(.9,1.6) for i in range(6)];[kup_(K_,2.5,-1.6+i*.75,0,1.2) for i in range(3)];K_.ob('kup',33,False)
    t=T();kapsul(t,(.2,-1.2,3.4),(.2,-1.2,2.75),.012,.012,5);t.ob('siyahs',34);t=T();t.torna([(.03,2.75),(.05,2.68),(.075,2.60),(.05,2.53),(.005,2.51)],.2,-1.2,12);t.ob('alev',35);isik((.2,-1.25,2.35),75,.12,(1,.86,.62));isik((0,-5,2.8),65,.8,(1,.90,.74));T().kutu(1.4,2.4,-.9,-.2,.0,.5).ob('ahsap',36)
    bitir(dict(delik=(.35,2,1.3),adam=(-1.25,.35,1.5),mer=(.35,2,1.2)),gunes=(0,-1,.3),guc=.05,gg=.32)
else:
    if ad in('TY','TK'):   # içeriden yuvarlak taş kapı
        r=random.Random(3);kap=ad=='TK';kam((-1.5,-5.9,2.15),(.12,1,1.15),46);T().kutu(-5,5,-10,2.42,-.3,0).ob('dam',10);t=T();t.duvar(-5,5,0,3.6,[(-.62,.62,0,1.75)],1.6,2.4);t.ob('tuf1',11);T().kutu(-3.6,-2.9,-10,1.6,0,3.6).kutu(2.9,3.6,-10,1.6,0,3.6).ob('oda',12);n=12
        ob('kem',[(-2.9*cos(pi*i/n),y,2.0+1.35*sin(pi*i/n)) for y in(-10,1.62) for i in range(n+1)],[(i,i+1,n+1+i+1,n+1+i) for i in range(n)],'oda',13)
        T().kutu(-.62,.62,2.4,9,-.3,.0).kutu(-1.0,-.62,2.4,9,0,1.8).kutu(.62,1.0,2.4,9,0,1.8).kutu(-1,1,2.4,9,1.75,2.1).kutu(-1,1,9,9.3,0,2).ob('oda',14);[isik((0,q,1.45),16,.12,(1,.62,.32)) for q in(4.,7.)]
        t=T();t.kutu(-.85,3.,.92,1.02,0,.12).kutu(.72,2.9,1.02,1.6,1.95,2.25).kutu(2.55,2.9,.9,1.6,0,2.0);t.ob('oda',15)   # taş yatağı
        X=.0 if kap else 1.62;t=L();t.torna([(.10,-.19),(.86,-.19),(.90,-.14),(.90,.14),(.86,.19),(.10,.19)],0,0,40,kapak=False);t.v=[(X+a,1.30+c,.90+b) for a,b,c in t.v];m=40;t.f+=[(5*m+i,5*m+(i+1)%m,(i+1)%m,i) for i in range(m)];t.ob('degir',30)
        t=T();q=random.Random(5);[kapsul(t,(X+a*.75*cos(b),1.10,.9+a*.75*sin(b)),(X+a*.75*cos(b)+.12,1.10,.9+a*.75*sin(b)+.06),.008,.008,5) for a,b in((q.uniform(.3,1),q.uniform(0,6.28)) for _ in range(26))];t.ob('siyahs',31)
        g=T();kapsul(g,(X+1.35 if kap else X+.4,.2,.35),(X+.62 if kap else X+.95,1.0,.55),.045,.04,8) if kap else kapsul(g,(2.75,.9,.0),(2.72,1.35,1.9),.045,.04,8);g.ob('ahsap',32)
        if kap:kisi(1.15,.35,0,pi/2+pi-.0,0,4,1.7,.25);kisi(1.75,-.25,0,-pi/2-.4,2,4,1.68,.2);kisi(-1.5,-.2,0,pi/2+.6,1,2);kisi(-2.1,.5,0,1.1,3,5);kisi(-1.75,-.9,0,2.2,5,5,1.2)
        else:kisi(.05,.2,0,.15,1,2);kisi(-.95,.1,0,.5,3,5,1.25);kisi(.0,3.2,0,.0,5,2);kisi(1.4,-.1,0,-pi/2-.5,0,1,1.7);kisi(-1.9,-.6,0,1.4,4,3)
        K_=T();[kup_(K_,-2.5,-1.6+i*.7,0,1.25) for i in range(3)];[kup_(K_,2.5,-2.2+i*.7,0,1.1) for i in range(2)];K_.ob('kup',33,False);lamba(-2.55,1.2,1.5,24);lamba(2.5,.2,2.05,22) ;T().kutu(2.35,2.9,0,.5,1.9,2.05).kutu(-2.9,-2.3,.95,1.5,1.35,1.5).ob('oda',34);isik((-.6,-4.2,2.5),150,.8,(1,.84,.62))
        bitir(dict(tas=(X,1.1,1.0),agiz=(0,1.6,1.),mer=(0,1.5,1.2),delik=(X,1.1,.9)),gunes=(0,-1,.3),guc=.05,gg=.32)
    else:   # VY bugün
        kam((-46,-140,74),(0,20,0),46);S.camera.data.clip_end=20000;r=random.Random(12);hz=lambda x,y:.4*noise.noise(Vector((x*.02,y*.02,1)))-.2
        XX=[-900+i*30 for i in range(26)]+[-130+i*6 for i in range(48)]+[158+i*30 for i in range(28)];YY=[-240+i*8 for i in range(80)]+[400+i*40 for i in range(50)];nx=len(XX);ob('ar',[(x,y,hz(x,y)-.15) for y in YY for x in XX],[(j*nx+i,j*nx+i+1,j*nx+nx+i+1,j*nx+nx+i) for j in range(len(YY)-1) for i in range(nx-1)],'bahce',6,False);ob('ova',[(-4000,300,-1.5),(4000,300,-1.5),(4000,3400,-1.5),(-4000,3400,-1.5)],[(0,1,2,3)],'ovaz',8)
        v=[]
        for i in range(161):x=-2400+i*30;v+=[(x,2300,-20),(x,2300,24+250*math.exp(-abs((x-260)/430)**1.45)+130*math.exp(-abs((x+900)/420)**1.7)+16*noise.noise(Vector((x*.008,1,1))))]
        ob('dag',v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(160)],'tepe',9)
        XS=[-104,-72,-40,-8,24,56,88,120];YS=[-86,-58,-30,-2,26,54,82,110,138,166];t=T();[t.kutu(x-2.6,x+2.6,-90,172,-.5,.02) for x in XS];[t.kutu(-108,124,y-2.6,y+2.6,-.5,.03) for y in YS];t.ob('asfalt',14);P=[];pid=20
        for i,(xa,xb) in enumerate(zip(XS,XS[1:])):
            for j,(ya,yb) in enumerate(zip(YS,YS[1:])):
                if (i,j)==(3,4):continue
                for a in range(3):
                    for b in range(2):
                        x,y=xa+6.6+a*9.4,ya+7.4+b*13.2
                        if r.random()<.12:P+=[(x+r.uniform(-3,3),y+r.uniform(-3,3),0,r.uniform(4,7)) for _ in range(2)];continue
                        pid=20+(pid-20+3)%180;ev(x,y,0,r.uniform(7,8.4),r.uniform(6.8,8.2),r.choice((3.6,3.8,6.4,6.7)),(0,pi)[b],pid,('siva','tasev','badana','tasev2')[r.randrange(4)],j<5)
                P+=[(xa+4.2,ya+13.8,0,r.uniform(5,8)),(xb-4.2,ya+13.8,0,r.uniform(4,7))]
        T().kutu(-5,21,29,51,-.3,.08).ob('zemin',15);T().kutu(3,13,40,47,0,3.6).ob('tasev',210);T().kutu(2.6,13.4,39.6,47.4,3.6,4.).ob('dam',211);T().kutu(6.8,9.2,39.7,40.1,0,2.4).ob('siyahs',212)   # yeraltı şehri girişi
        [bb.turist(8+r.uniform(-.6,.6)-.0,38.6-i*.85,.08,i,pi) for i in range(9)];[bb.turist(r.uniform(-3,19),r.uniform(30,38),.08,i,r.random()*6) for i in range(16)]
        for i in range(34):
            m=('beyaz','kirmizi','mavi','demir','degir')[i%5];L_=L();L_.kutu(-2.,2.,-.85,.85,.35,1.0).kutu(-1.1,1.1,-.78,.78,1.0,1.5);u=L();[u.kutu(q-.32,q+.32,-.9,.9,0,.66) for q in(-1.25,1.25)]
            x,y,a=(r.choice(XS)+r.choice((-1.3,1.3)),r.uniform(-84,160),pi/2) if i%2 else (r.uniform(-100,118),r.choice(YS)+r.choice((-1.3,1.3)),0);L_.tasi(x,y,.03,a).ob(m,220+i%8);u.tasi(x,y,.03,a).ob('siyahs',230)
        for i in range(40):x,y=(r.choice(XS)+r.choice((-3.3,3.3)),r.uniform(-84,120));bb.turist(x,y,.05,i,r.random()*6)
        P+=[(r.uniform(-300,-112),r.uniform(-60,240),0,r.uniform(5,9)) for _ in range(70)]+[(r.uniform(128,330),r.uniform(-60,240),0,r.uniform(5,9)) for _ in range(70)]+[(r.uniform(-200,220),r.uniform(176,300),0,r.uniform(5,9)) for _ in range(70)]
        agac([q for q in P if math.hypot(q[0]+46,q[1]+140)>45],'selvi')
        bitir(dict(mer=(8,40,0),giris=(8,40,4)),gunes=(-.5,-.55,.6),guc=4.2,gg=.8,YOL=(lambda u:((-46+40*u,-140+66*u,74-38*u),(0,20-16*u,0),46)) if len(sys.argv)>4 else None)
