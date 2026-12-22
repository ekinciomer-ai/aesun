"""Urla İskele: © OpenStreetMap katkıcıları verisi -> veri.js (1 birim = 1 m)"""
import json,math,random,numpy as np
from shapely.geometry import Polygon,LineString,Point,box
from shapely.strtree import STRtree
from shapely.ops import unary_union
random.seed(3);d=json.load(open('ham.json'));B={e['i']:e for e in d['out']};R=lambda a,b:random.uniform(a,b)
X0,X1,Z0,Z1=-2050,2060,-1750,1680;AL=box(X0,Z0,X1,Z1)
P=lambda i:B[i]['p']
kara=P(780294958)+P(780294954)[1:]+P(780294955)[1:]+P(810378592)[1:]+P(780294951)[1:]+P(810383232)[1:]+P(157457272)[1:]
KARA=Polygon([(5200,2300)]+kara+[(-2900,-5200),(-6500,-5200),(-6500,6500),(5200,6500)]).buffer(0)
ADA=Polygon(P(178315351)+P(780294957)[1:]+P(780294956)[1:]+P(643107945)[1:]).buffer(0)
TUM=unary_union([KARA,ADA]);print('ada m2',ADA.area,'kara',KARA.geom_type)
GEN={'tertiary':9,'unclassified':6.5,'residential':5.6,'living_street':5,'road':6,'tertiary_link':7,'pedestrian':4.5,'service':4,'track':3.4,'path':2.4,'footway':2.2}
# binalar
bs=[]
for e in d['out']:
    if 'building' not in e['k'] or len(e['p'])<4:continue
    q=Polygon(e['p']).buffer(0)
    if q.is_empty or q.area<14 or not q.centroid.within(AL):continue
    if q.geom_type!='Polygon':q=max(q.geoms,key=lambda g:g.area)
    r=q.minimum_rotated_rectangle;c=list(r.exterior.coords);a,b,f=c[0],c[1],c[2];w=math.dist(a,b);dd=math.dist(b,f);ry=-math.atan2(b[1]-a[1],b[0]-a[0]);dol=q.area/r.area
    bs.append(dict(q=q,x=r.centroid.x,z=r.centroid.y,w=w,d=dd,ry=ry,dol=dol,k=e['k'],i=e['i']))
yl=[]
for e in d['out']:
    h=e['k'].get('highway')
    if h not in GEN or len(e['p'])<2:continue
    L=LineString(e['p']).intersection(AL)
    for l in (L.geoms if hasattr(L,'geoms') else [L]):
        if l.length>3 and l.geom_type=='LineString':yl.append([l,GEN[h],h,e['i']])
T=STRtree([b['q'] for b in bs]);dar=0
for y in yl:
    m=min([y[0].distance(bs[j]['q']) for j in T.query(y[0].buffer(7))] or [9])
    if m-.35<y[1]/2:y[1]=max(3.0 if y[2] not in('path','footway') else 1.8,2*(m-.35));dar+=1
YB=unary_union([l.buffer(w/2) for l,w,_,_ in yl]);YT=STRtree([l.buffer(w/2) for l,w,_,_ in yl])
def kutu(b,s=0):
    c,n=math.cos(b['ry']),math.sin(b['ry']);return Polygon([(b['x']+u*(b['w']/2+s)*c+v*(b['d']/2+s)*n,b['z']-u*(b['w']/2+s)*n+v*(b['d']/2+s)*c) for u,v in((-1,-1),(1,-1),(1,1),(-1,1))])
iyi=[];cik=0;GR=[]
for b in sorted(bs,key=lambda b:-b['q'].area):
    ok=False
    for _ in range(14):
        g=b['q'].buffer(.3) if b['dol']<.8 or b['q'].area>420 else kutu(b,.35);b['poli']=b['dol']<.8 or b['q'].area>420
        if not any(g.intersects(YT.geometries[j]) for j in YT.query(g)):ok=True;break
        if b['poli']:b['q']=b['q'].buffer(-.6);
        else:b['w']*=.94;b['d']*=.94
        if b['q'].is_empty:break
    if ok and (b['q'].geom_type=='Polygon') and min(b['w'],b['d'])>2.6:iyi.append(b);b['g']=g
    else:cik+=1
T2=STRtree([b['g'] for b in iyi]);at=set()
for i,b in enumerate(iyi):
    for j in T2.query(b['g']):
        if j<i and j not in at and b['g'].intersection(iyi[j]['g']).area>.05:
            if not b['poli']:
                for _ in range(9):
                    b['w']*=.94;b['d']*=.94;b['g']=kutu(b,.2)
                    if b['g'].intersection(iyi[j]['g']).area<.05:break
            if b['g'].intersection(iyi[j]['g']).area>.05:at.add(i)
iyi=[b for i,b in enumerate(iyi) if i not in at]
print('bina',len(bs),'kalan',len(iyi),'daralan yol',dar,'çıkan',cik,len(at))
T3=STRtree([b['g'] for b in iyi]);cak=sum(1 for i,b in enumerate(iyi) for j in T3.query(b['g']) if j<i and b['g'].intersection(iyi[j]['g']).area>.3);yk=sum(1 for b in iyi if any(b['g'].intersects(YT.geometries[j]) for j in YT.query(b['g'])))
su=[b['i'] for b in iyi if not b['g'].within(TUM.buffer(3))];print('çakışan',cak,'yolda',yk,'suda',len(su))
iyi=[b for b in iyi if b['i'] not in su]
BB=unary_union([b['g'] for b in iyi])
dolu=unary_union([BB.buffer(1.2),YB.buffer(1.3)]);from shapely.prepared import prep
pd=prep(dolu);pk=prep(KARA.buffer(-9));pa=prep(ADA.buffer(-12))
KLZ=Polygon(P(178315357));LIM=Polygon(P(475338933)).buffer(12);HAR=Polygon(P(178315493))
AG=[];iz={}
def koy(x,z,t,s,r):
    k=(int(x//r),int(z//r))
    if any(math.dist(q,(x,z))<r for a in(-1,0,1) for b in(-1,0,1) for q in iz.get((k[0]+a,k[1]+b),[])):return
    if pd.intersects(Point(x,z).buffer(1.3)):return
    iz.setdefault(k,[]).append((x,z));AG.append([round(x,1),round(z,1),t,round(s,2)])
kum=Polygon(P(510331418)).buffer(3)
for _ in range(9000):   # adadaki çamlık
    x,z=R(320,1080),R(-1120,60)
    if pa.contains(Point(x,z)):koy(x,z,0,R(.9,1.4),6.6)
TB=STRtree([b['g'].centroid for b in iyi])
for _ in range(16000):  # bahçe ağaçları
    b=random.choice(iyi);a=R(0,6.28);r=R(5,17);x,z=b['x']+math.cos(a)*r,b['z']+math.sin(a)*r
    if pk.contains(Point(x,z)) and not kum.contains(Point(x,z)) and len(AG)<6200:koy(x,z,random.choice([1,1,2,3]),R(.6,.95),6.6)
TARLA=[];tp=[]
for i in range(-15,12):
    for j in range(-2,14):
        x=i*135+R(-10,10)-60;z=j*122+R(-8,8)+80;w,h=R(98,122),R(84,108);q=box(x-w/2,z-h/2,x+w/2,z+h/2)
        if not q.within(KARA.buffer(-70)) or q.intersects(dolu) or q.intersects(KLZ.buffer(20)):
            q2=box(x-w*.27,z-h*.27,x+w*.27,z+h*.27);
            if not q2.within(KARA.buffer(-70)) or q2.intersects(dolu) or q2.intersects(KLZ.buffer(20)):continue
            w*=.5;h*=.5
        t=random.choice([0,0,0,1,1,2,3]);TARLA.append([round(x),round(z),round(w),round(h),t])
        if t==0:
            for u in np.arange(-w/2+6,w/2-4,9.5):
                for v in np.arange(-h/2+6,h/2-4,9.5):koy(x+u,z+v,4,R(.8,1.05),7)
print('ağaç',len(AG),'tarla',len(TARLA))
import glob,shapely
t=json.load(open(glob.glob('/tmp/claude-tool-results/*/mcp-remote-devices-Claude_Browser__javascript_tool-jubscc*.txt')[0]))[0]['text'];HAM=np.array(json.JSONDecoder().raw_decode(t[t.index('['):])[0],float).reshape(226,251)
from scipy.ndimage import gaussian_filter,map_coordinates,maximum_filter
NX,NZ,DX=251,226,20;xs=-2500+np.arange(NX)*DX;zs=-2200+np.arange(NZ)*DX;gx,gz=np.meshgrid(xs,zs);pp=shapely.points(gx.ravel(),gz.ravel());kiy=TUM.boundary;ic=shapely.contains(TUM,pp).reshape(NZ,NX);m=shapely.distance(kiy,pp).reshape(NZ,NX)
hh=gaussian_filter(np.maximum(HAM,0),.8);u=np.clip((m-4)/40,0,1);hh=np.maximum(hh*(.35+.65*u*u*(3-2*u)),.9);hh[~ic]=0
mx=maximum_filter(hh,15)
for a,b in np.argwhere((hh==mx)&(hh>14)):print('tepe',xs[b],zs[a],round(hh[a,b],1))
GH=np.round(np.where(ic,hh,-6)*10).astype(int);print('en yüksek',hh.max())
o=lambda q:[[round(x,1),round(z,1)] for x,z in q]
def yk_(x,z):return float(map_coordinates(np.where(ic,hh,0),[[(z+2200)/DX],[(x+2500)/DX]],order=1)[0])
bin_=[]
for b in iyi:
    a=b['q'].area;t=b['k']['building'];n=3 if t in('hospital','school','university') else 1 if a<55 or t=='greenhouse' else random.choice([1,2,2,2,3] if a<260 else [2,3,3])
    pts=[(b['x'],b['z'])]+list(b['g'].exterior.coords)[:4];y=min(yk_(*p) for p in pts);y2=max(yk_(*p) for p in pts)
    bin_.append([round(b['x'],1),round(b['z'],1),round(b['w'],1),round(b['d'],1),round(b['ry'],3),n,{'greenhouse':1,'hospital':2,'school':3,'university':3,'mosque':4}.get(t,0),round(y,1),round(y2-y,1)]+([o(b['q'].simplify(.4).exterior.coords[:-1])] if b['poli'] else []))
yol=[[round(w,1),{'tertiary':0,'unclassified':1}.get(h,2 if h not in('path','footway','track') else 3),o(l.simplify(.3).coords)] for l,w,h,i in yl if i!=643107947]
dis=lambda g,t=.8:[o(q.exterior.simplify(t).coords[:-1]) for q in (g.geoms if hasattr(g,'geoms') else [g])]
KK=KARA.intersection(box(-4200,-3600,4200,4200))
v=dict(bina=bin_,yol=yol,agac=AG,tarla=TARLA,kara=dis(KK),ada=dis(ADA),sig=dis(KK.buffer(26,join_style=1),2.5)+dis(ADA.buffer(26),2.5),sig2=dis(KK.buffer(62),4)+dis(ADA.buffer(62),4),kum=[o(P(510331418)),o(P(510331420))],klz=o(P(178315357)),lim=o(P(475338933)),har=o(P(178315493)),iskele=o(P(643107946)),kaya=o(P(500791244)),kopru=o(P(643107947)),NX=NX,NZ=NZ,DX=DX,X0=-2500,Z0=-2200)
open('veri.js','w').write('// © OpenStreetMap katkıcıları (ODbL). Yükseklik: Terrain Tiles (Mapzen/AWS; SRTM, EU-DEM)\nexport const V='+json.dumps(v,separators=(',',':'))+';\nexport const YH="'+' '.join(map(str,GH.ravel()))+'".split(" ").map(v=>v/10);\n')
import os;print(os.path.getsize('veri.js')//1024,'KB')
