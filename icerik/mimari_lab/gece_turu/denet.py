import asyncio,json,sys
from playwright.async_api import async_playwright
from shapely.geometry import Polygon,Point
T=json.load(open('surus.json'))
async def f():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);g=await b.new_page()
        g.on('pageerror',lambda e:print('HATA',e));g.on('console',lambda m:print(m.text[:200]) if m.type=='error' or 'TRAF' in m.text else None)
        await g.goto('file:///home/claude/surus/sehir.html?w=96&h=96&sm=256&ss=1');await g.wait_for_function('window.YUKLU');await g.evaluate('z=>kur(z)',T['Z'])
        r=await g.evaluate('''()=>{const O=[];const kos=(x,z,ry,L,W)=>[[-1,-1],[1,-1],[1,1],[-1,1]].map(([a,b])=>[x+a*W/2*Math.cos(ry)+b*L/2*Math.sin(ry),z-a*W/2*Math.sin(ry)+b*L/2*Math.cos(ry)]);
          for(let t=0;t<SUREM;t+=.1){const q=SUR(t);O.push(['oyuncu',t,kos(q.x,q.z,q.ry,4.3,1.86)]);}
          for(let t=0;t<84;t+=.5){kare(t);for(const m of ARABALAR){if(!m.visible)continue;m.geometry.boundingBox||m.geometry.computeBoundingBox();const b=m.geometry.boundingBox;if(Math.hypot(m.position.x,m.position.z)<40)O.push(['trafik'+(b.max.z-b.min.z>7?'-otobus':''),t,kos(m.position.x,m.position.z,m.rotation.y,b.max.z-b.min.z,b.max.x-b.min.x)]);}}
          return[O,ADALAR,SUREM,TOPLAM];}''');await b.close();return r
O,A,su,to=asyncio.run(f());A=[Polygon(a).buffer(0) for a in A]+[Point(0,0).buffer(6.9)]
say={}
for ad,t,k in O:
    q=Polygon(k);e=max(q.intersection(a).area for a in A);c=say.setdefault(ad,[0,0,0,0]);c[0]+=1
    if e>.01:c[1]+=1
    if e>c[2]:c[2]=round(e,2);c[3]=(round(t,1),[round(v) for v in k[0]])
print(say,'süre',su,to)
