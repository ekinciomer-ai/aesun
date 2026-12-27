import sys,asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch();g=await b.new_page(viewport={'width':1600,'height':1300});g.on('pageerror',lambda e:print('HATA',e));g.on('console',lambda x:print(x.text) if x.type=='error' else 0)
        await g.goto('http://127.0.0.1:8131/'+sys.argv[1]);await g.wait_for_timeout(1200);await g.screenshot(path=sys.argv[2],type='jpeg',quality=85)
asyncio.run(m())
