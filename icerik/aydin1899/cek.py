import sys,json,base64,asyncio,subprocess
from playwright.async_api import async_playwright
out=sys.argv[1];K=[int(x) for x in sys.argv[2].split('-')];D=json.load(open('dur.json'));A=json.load(open('alt.json'))
async def m():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=await br.new_page()
        await g.goto('http://127.0.0.1:8125/index.html');await g.wait_for_function('window.HAZIR',timeout=90000);await g.evaluate('([a,b])=>kur(a,b)',[D,A])
        if K[1]>1200: await g.evaluate('fayans()')
        f=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','24','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(*K): f.stdin.write(base64.b64decode((await g.evaluate('t=>kare(t,.95)',i/24+1e-4))[23:]))
        f.stdin.close();f.wait()
asyncio.run(m())
