import asyncio,json,os
from playwright.async_api import async_playwright
from shapely.geometry import Polygon,LineString,Point
from shapely.strtree import STRtree
D=os.path.dirname(os.path.abspath(__file__));T=json.load(open('atca.json'))
async def f():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=await b.new_page()
        g.on('pageerror',lambda e:print('HATA',e));g.on('console',lambda m:print(m.text[:120]) if m.text.startswith(('YER','EV')) else None)
        await g.goto(f'file://{D}/sehir.html?w=300&h=300&sm=512');await g.wait_for_function('window.YUKLU');await g.evaluate('z=>kur(z)',T['Z'])
        r=await g.evaluate('()=>[DENET,DENET0]');await b.close();return r
A,B=asyncio.run(f());json.dump([A,B],open('/tmp/denet.json','w'))
# çizilen gerçek yol genişlikleri (kaldırım dahil), yuvarlak uçlu
CIZ=[22,6.6,16,6,8]
def say(ad,TAB,yol):
    P=[(a,Polygon(k)) for a,k in TAB];P=[q for q in P if q[0]!='agac'];t=STRtree(yol);n=0;by={}
    for a,q in P:
        c=max([q.intersection(yol[i]).area for i in t.query(q)]+[0])
        if c>.02:n+=1;by[a]=by.get(a,0)+1
    t2=STRtree([q for _,q in P]);m=sum(1 for i,(a,q) in enumerate(P) for j in t2.query(q) if j>i and q.intersection(P[j][1]).area>.05)
    print(ad,'yapı',len(P),'| yola değen',n,by,'| birbirine giren',m)
say('YENİ',A['TAB'],[LineString([s[:2],s[2:4]]).buffer(CIZ[s[5]]/2) for s in A['SEG'] if s[:2]!=s[2:4]]+[Point(0,0).buffer(66)])
say('ESKİ KASABA',B['TAB'],[LineString([s[:2],s[2:4]]).buffer(2.2) for s in B['SEG']])
