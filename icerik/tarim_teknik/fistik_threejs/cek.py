import sys,base64,time,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/fistik')
W=int(sys.argv[1]);mode=sys.argv[2]
class Hh(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',0),Hh);threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page();pg.on('console',lambda m:print('LOG',m.text) if m.type=='error' else None);pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto(f'http://127.0.0.1:{s.server_port}/sahne.html?w={W}');pg.wait_for_function('window.hazir',timeout=180000)
    info=pg.evaluate('bilgi')
    if mode=='test':
        for a in sys.argv[3:]:
            i,k=map(float,a.split('.')) if False else (int(a.split(':')[0]),float(a.split(':')[1]))
            t=info['B'][i]+(info['S'][i]-info['B'][i])*k;t0=time.time()
            open(f'test/{i}_{int(k*100):03d}.jpg','wb').write(base64.b64decode(pg.evaluate('t=>kare(t)',t).split(',')[1]));print(a,round(time.time()-t0,2))
    else:
        fps=int(sys.argv[3]);a,n=map(int,sys.argv[4].split('/'));N=int(info['SURE']*fps)
        for f in range(N*a//n,N*(a+1)//n):
            y=f'kare/{f:05d}.jpg'
            if os.path.exists(y):continue
            open(y,'wb').write(base64.b64decode(pg.evaluate('t=>kare(t)',f/fps).split(',')[1]))
        print('bitti',a,N)
    b.close()
