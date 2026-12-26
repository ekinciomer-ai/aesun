import sys,json,base64,asyncio,subprocess
from playwright.async_api import async_playwright
out=sys.argv[1];a,b=[int(x) for x in sys.argv[2].split('-')];FPS=int(sys.argv[3]) if len(sys.argv)>3 else 30
Z=json.load(open('acilis.json'));J=json.load(open('zaman.json'));H=json.load(open('harita.json'))
async def m():
    async with async_playwright() as p:
        br=await p.chromium.launch();g=await br.new_page();g.on('pageerror',lambda e:print('HATA',str(e)[:300]))
        await g.goto('http://127.0.0.1:8130/index.html');await g.wait_for_function('window.HAZIR',timeout=60000);await g.evaluate('([a,b,c,d])=>kur(a,b,c,d)',[J['D'],J['K'],J['A'],H])
        f=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(a,b):f.stdin.write(base64.b64decode((await g.evaluate('t=>akare(t[0],t[1],t[2],t[3],.95)',[i/FPS+1e-4,Z['A'],Z['S'],Z['alt']]))[23:]))
        f.stdin.close();f.wait()
asyncio.run(m())
