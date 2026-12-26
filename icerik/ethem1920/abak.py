import sys,json,base64,asyncio
from playwright.async_api import async_playwright
Z=json.load(open('acilis.json')) if __import__('os').path.exists('acilis.json') else {'A':{'kah':.9,'hain':2.3,'on':4.2,'dosya':6.6},'S':8.6,'alt':[]}
J=json.load(open('zaman.json'));H=json.load(open('harita.json'))
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page();g.on('pageerror',lambda e:print('HATA',str(e)[:400]))
        await g.goto('http://127.0.0.1:8130/index.html');await g.wait_for_function('window.HAZIR',timeout=60000);await g.evaluate('([a,b,c,d])=>kur(a,b,c,d)',[J['D'],J['K'],J['A'],H])
        for i,x in enumerate(sys.argv[2:]):
            u=await g.evaluate('([t,A,S,a])=>akare(t,A,S,a)',[float(x),Z['A'],Z['S'],Z['alt']]);open(f'{sys.argv[1]}{i:02d}.jpg','wb').write(base64.b64decode(u[23:]))
asyncio.run(m())
