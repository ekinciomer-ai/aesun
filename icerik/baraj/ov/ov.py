import asyncio, subprocess, sys, os, http.server, threading, functools
from playwright.async_api import async_playwright
WEB=os.path.dirname(os.path.abspath(__file__)); PORT=8767; OUT=sys.argv[1]
def serve():
    h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=WEB); h.log_message=lambda *a:None
    http.server.ThreadingHTTPServer(("127.0.0.1",PORT),h).serve_forever()
threading.Thread(target=serve,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        await pg.add_init_script(f"window.DUR={os.environ['DUR']};")
        await pg.goto(f"http://127.0.0.1:{PORT}/index.html?s=1&ov=1")
        await pg.wait_for_function("window.READY===true",timeout=120000); await pg.evaluate("document.fonts.ready")
        total=await pg.evaluate("window.TOTAL"); print("toplam",total,flush=True)
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","24","-c:v","png","-i","-","-c:v","qtrle","-pix_fmt","argb",OUT],stdin=subprocess.PIPE)
        for f in range(total):
            await pg.evaluate(f"window.setFrame({f})"); ff.stdin.write(await pg.screenshot(type="png",omit_background=True))
            if f%300==0: print("ov",f,flush=True)
        ff.stdin.close(); ff.wait(); await b.close(); print("ok")
asyncio.run(main())
