# Kullanım: python3 kaydet.py words.json --stills=0.3,2.5,... | --video cikis.mp4
import sys, json, subprocess, io
from playwright.sync_api import sync_playwright
words=open(sys.argv[1]).read(); html=open('sahne.html').read().replace('__WORDS__',words); open('_sahne.html','w').write(html)
mode=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':540,'height':960},device_scale_factor=2)
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file:///root/tampon/kagit/_sahne.html'); pg.wait_for_timeout(500)
    if errs: print('ERR',errs); sys.exit(1)
    el=pg.locator('#c')
    if mode.startswith('--stills='):
        from PIL import Image
        ts=[float(x) for x in mode.split('=')[1].split(',')]; ims=[]
        for t in ts:
            pg.evaluate(f'window.__setTime({t})'); ims.append(Image.open(io.BytesIO(el.screenshot(type='jpeg',quality=85))).resize((360,640)))
        sheet=Image.new('RGB',(360*len(ims),640)); [sheet.paste(im,(i*360,0)) for i,im in enumerate(ims)]; sheet.save('stills.jpg',quality=85); print('stills.jpg')
    else:
        out=sys.argv[3]; dur=pg.evaluate('window.__duration'); n=int(round(dur*30))
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=1080:1920','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f'window.__setTime({i/30})'); ff.stdin.write(el.screenshot(type='jpeg',quality=92))
            if i%60==0: print(i,'/',n,flush=True)
        ff.stdin.close(); ff.wait(); print('->',out)
    b.close()
