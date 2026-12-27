import sys,base64,asyncio,json
from playwright.async_api import async_playwright
# bak.py t1 t2 ... -> bak.jpg kontak | cek.py gibi: bak.py --video cikti bas son
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=await b.new_page()
        g.on('console',lambda x:print('K:',x.text[:300]) if x.type=='error' and '404' not in x.text else 0);g.on('pageerror',lambda e:print('HATA',str(e)[:500]))
        await g.goto('http://127.0.0.1:8140/aesun/video/kapanmayan-hat/hibrit/index.html');await g.wait_for_function('window.HAZIR',timeout=90000);al=lambda t,q:g.evaluate('([t,q])=>kare(t,q)',[t,q])
        if sys.argv[1]=='--video':
            import subprocess;a,z=int(sys.argv[3]),int(sys.argv[4]);f=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
            for i in range(a,z):
                f.stdin.write(base64.b64decode((await al(i/30+1e-4,.95))[23:]))
                if i%60==0: print(i,flush=True)
            f.stdin.close();f.wait();return
        import time
        for i,x in enumerate(sys.argv[1:]): q=time.time();open(f'/tmp/b_{i:02d}.jpg','wb').write(base64.b64decode((await al(float(x),.9))[23:]));print(x,round(time.time()-q,2),end=' ')
asyncio.run(m())
