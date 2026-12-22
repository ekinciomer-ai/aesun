import sys,json,base64,asyncio
from playwright.async_api import async_playwright
# bak.py <cikti onek> t1 t2 ... | s3:0.5 = sahne 3'ün yarısı
D=json.load(open('dur.json'));A=json.load(open('alt.json'));T=[sum(D[:i]) for i in range(13)]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=await b.new_page()
        g.on('console',lambda x:print('K:',x.text[:300]) if x.type in('error','warning') and 'GPU stall' not in x.text else 0);g.on('pageerror',lambda e:print('HATA',str(e)[:500]))
        await g.goto('http://127.0.0.1:8124/index.html');await g.wait_for_function('window.HAZIR',timeout=60000);print(await g.evaluate('([a,b])=>kur(a,b)',[D,A]))
        if any(x.startswith('s11') for x in sys.argv): await g.evaluate('fayans()')
        for x in sys.argv[2:]:
            if x[0]=='s': i,o=x[1:].split(':');t=T[int(i)]+D[int(i)]*float(o)
            else: t=float(x)
            import time;q=time.time()
            try: u=await g.evaluate('t=>kare(t)',t);open(f"{sys.argv[1]}{x.replace(':','_')}.jpg",'wb').write(base64.b64decode(u[23:]));print(x,round(time.time()-q,2))
            except Exception as e: print(x,'HATA',str(e)[:600])
asyncio.run(m())
