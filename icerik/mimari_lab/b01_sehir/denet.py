import asyncio,json
from playwright.async_api import async_playwright
from shapely.geometry import Polygon,Point,box
T=json.load(open('zaman.json'))
async def f():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=await b.new_page()
        g.on('pageerror',lambda e:print('HATA',e))
        await g.goto('file:///home/claude/sehir/sehir.html?w=96&h=96&sm=256&ss=1');await g.wait_for_function('window.YUKLU');await g.evaluate('z=>kur(z)',T['Z'])
        r=await g.evaluate('''()=>{const O=[];const kos=(x,z,ry,L,W)=>[[-1,-1],[1,-1],[1,1],[-1,1]].map(([a,b])=>[x+a*W/2*Math.cos(ry)+b*L/2*Math.sin(ry),z-a*W/2*Math.sin(ry)+b*L/2*Math.cos(ry)]);
          for(let t=42;t<72;t+=.4){kare(t);for(const m of ARABALAR){m.geometry.computeBoundingBox();const b=m.geometry.boundingBox,q=m.position;if(Math.hypot(q.x,q.z)<34)O.push([b.max.z-b.min.z>7?'otobus':'araba',t,kos(q.x,q.z,m.rotation.y,b.max.z-b.min.z,b.max.x-b.min.x)]);}}return[O,ADALAR];}''');await b.close();return r
O,A=asyncio.run(f());A=[Polygon(a).buffer(0) for a in A]+[Point(0,0).buffer(6.9)]+[box(a*4 if a>0 else -11,b*23 if b>0 else -70,11 if a>0 else -4,70 if b>0 else -23) for a in(1,-1) for b in(1,-1)]
say={}
for ad,t,k in O:
    q=Polygon(k);e=max(q.intersection(a).area for a in A);c=say.setdefault(ad,[0,0,0,0]);c[0]+=1;c[1]+=e>.01
    if e>c[2]:c[2]=round(e,2);c[3]=[round(v) for v in k[0]]
print(say)
