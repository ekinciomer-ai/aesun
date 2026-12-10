import asyncio, subprocess, sys, os, http.server, threading, functools
from playwright.async_api import async_playwright
WEB="/home/claude/baraj/web"; PORT=8766
OUT=sys.argv[1]; FRAMES=sys.argv[2] if len(sys.argv)>2 else "all"; SC=float(os.environ.get("SC","0.5"))
W,H=round(1080*SC),round(1920*SC)
def serve():
    h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=WEB); h.log_message=lambda *a:None
    http.server.ThreadingHTTPServer(("127.0.0.1",PORT),h).serve_forever()
threading.Thread(target=serve,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg=await b.new_page(viewport={"width":W,"height":H}); msgs=[]
        pg.on("console",lambda m:msgs.append(m.text)); pg.on("pageerror",lambda e:msgs.append(str(e)))
        if os.environ.get("DUR"): await pg.add_init_script(f"window.DUR={os.environ['DUR']};")
        await pg.goto(f"http://127.0.0.1:{PORT}/index.html?s={SC}")
        try: await pg.wait_for_function("window.READY===true",timeout=120000)
        except Exception: print("\n".join(msgs)); raise
        await pg.evaluate("document.fonts.ready"); total=await pg.evaluate("window.TOTAL")
        if FRAMES!="all":
            for f in [int(x) for x in FRAMES.split(",")]:
                await pg.evaluate(f"window.setFrame({f})"); await pg.screenshot(path=f"{OUT}_{f}.png")
            print("stills ok",total, "\n".join(msgs[-5:])); await b.close(); return
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p",OUT],stdin=subprocess.PIPE)
        for f in range(total):
            await pg.evaluate(f"window.setFrame({f})"); ff.stdin.write(await pg.screenshot(type="jpeg",quality=92))
            if f%150==0: print("frame",f,"/",total,flush=True)
        ff.stdin.close(); ff.wait(); await b.close(); print("ok",total/30)
asyncio.run(main())
