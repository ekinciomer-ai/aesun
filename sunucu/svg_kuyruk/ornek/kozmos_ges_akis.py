# Kozmos Lab: GES enerji akışı şeması (SVG Üret çıktısı) canlandırma. Kutular sırayla gelir, DC düz akar, AC dalgalanır.
import math,os,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
S=open(sys.argv[1]).read().replace('>Sbekke<','>Şebeke<').replace('>Inverter<','>İnverter<').replace('DejaVu Sans Mono, monospace','DejaVu Sans')
def ic(i): return re.search(rf'<g id="{i}"[^>]*>(.*?)</g>',S,re.S).group(1)
FPS,SN,W,H=30,7,1080,1920
def ob(x):
    x=min(1,max(0,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def eo(x): x=min(1,max(0,x)); return 1-(1-x)**3
def kare(n):
    t=n/FPS; p=[]
    Z=1.7; X=540; YS={'panel':720,'inverter':1110,'sbekke':1500}; CX={'panel':176,'inverter':513,'sbekke':849}
    p.append(f'<g opacity="{eo(t/0.5)}" font-family="DejaVu Sans" font-weight="700" font-size="74" fill="#fff" text-anchor="middle" transform="translate(0 {-30*(1-eo(t/0.5))})"><text x="540" y="300">GES Enerji Akışı</text></g>')
    if t>0.4:
        k=ob((t-0.4)/0.5); r=58*k; pul=1+0.08*math.sin(t*5); cx,cy=540,470
        ray=''.join(f'<line x1="{cx+math.cos(a)*(r+18)*pul:.1f}" y1="{cy+math.sin(a)*(r+18)*pul:.1f}" x2="{cx+math.cos(a)*(r+44)*pul:.1f}" y2="{cy+math.sin(a)*(r+44)*pul:.1f}" stroke="#ffc400" stroke-width="11" stroke-linecap="round"/>' for a in [i*math.pi/4+t*0.6 for i in range(8)])
        p.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#ffc400"/>{ray}')
        if t>1.0:
            for j in range(3):
                q=((t*1.4+j/3)%1); p.append(f'<circle cx="{cx+(j-1)*60}" cy="{565+q*45}" r="8" fill="#ffe082" opacity="{1-q}"/>')
    for ad,bas in (('panel',0.6),('inverter',1.2),('sbekke',1.8)):
        k=ob((t-bas)/0.45)
        if k>0.001: p.append(f'<g transform="translate({X} {YS[ad]}) scale({Z*k}) translate({-CX[ad]} -498)">{ic(ad)}</g>')
    for y0,bas in ((850,1.0),(1240,1.6)):
        h=eo((t-bas)/0.4)*130
        if h>1: p.append(f'<line x1="540" y1="{y0}" x2="540" y2="{y0+h}" stroke="#b0bec5" stroke-width="10"/>' + (f'<path d="M515 {y0+130}L565 {y0+130} 540 {y0+160}Z" fill="#b0bec5"/>' if h>125 else ''))
    if t>2.3:
        for i in range(5):
            q=((t-2.3)*0.8+i/5)%1
            p.append(f'<circle cx="540" cy="{850+q*150:.1f}" r="13" fill="#ff7a00"/>')
            q2=((t-2.3)*0.8+i/5+0.1)%1
            p.append(f'<circle cx="{540+math.sin(q2*math.pi*4)*34:.1f}" cy="{1240+q2*150:.1f}" r="13" fill="#29b6f6"/>')
    if t>2.6:
        o=eo((t-2.6)/0.4)
        p.append(f'<g opacity="{o}" font-family="DejaVu Sans" font-size="54" font-weight="700"><text x="610" y="945" fill="#ff7a00">DC</text><text x="610" y="1335" fill="#29b6f6">AC</text></g>')
    if t>3.6:
        o=eo((t-3.6)/0.5)
        p.append(f'<g opacity="{o}" font-family="DejaVu Sans" font-size="40" fill="#e3f2fd" text-anchor="middle"><text x="540" y="1720">Panel doğru akım (DC) üretir.</text><text x="540" y="1780">İnverter onu alternatif akıma (AC)</text><text x="540" y="1840">çevirip şebekeye verir.</text></g>')
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><radialGradient id="g" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#16244a"/><stop offset="1" stop-color="#060b1a"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/>
{''.join(p)}</svg>'''
    open(f'k/{n:04d}.svg','w').write(s)
    subprocess.run(['rsvg-convert',f'k/{n:04d}.svg','-o',f'k/{n:04d}.png'],check=True); os.remove(f'k/{n:04d}.svg')
os.makedirs('k',exist_ok=True)
nn=[int(a) for a in sys.argv[2:]] or range(FPS*SN)
with ThreadPoolExecutor(2) as ex: list(ex.map(kare,nn))
