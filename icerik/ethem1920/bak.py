import sys,json,base64,asyncio,time
from playwright.async_api import async_playwright
J=json.load(open('zaman.json'));H=json.load(open('harita.json'));T=[sum(J['D'][:i]) for i in range(11)]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page();g.on('pageerror',lambda e:print('HATA',str(e)[:400]))
        await g.goto('http://127.0.0.1:8130/index.html');await g.wait_for_function('window.HAZIR',timeout=60000);await g.evaluate('([a,b,c,d])=>kur(a,b,c,d)',[J['D'],J['K'],J['A'],H])
        for i,x in enumerate(sys.argv[2:]):
            t=T[int(x[1:].split(':')[0])]+J['D'][int(x[1:].split(':')[0])]*float(x.split(':')[1]) if x[0]=='s' else float(x)
            q=time.time()
            try:u=await g.evaluate('t=>kare(t)',t);open(f'{sys.argv[1]}{i:02d}.jpg','wb').write(base64.b64decode(u[23:]));print(x,round(t,2),round(time.time()-q,2))
            except Exception as e:print(x,'HATA',str(e)[:500])
asyncio.run(m())
