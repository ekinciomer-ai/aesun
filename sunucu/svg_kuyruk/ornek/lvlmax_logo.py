# LVL MAX logo canlandırma: SVG Üret çıktısının katmanları (kürsüler, rakamlar, taç, yazı) ayrı oynatılır.
import math,os,re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
S=open(sys.argv[1]).read().replace('LVM AX','LVL MAX')
def grup(i):
    m=re.search(rf'<g id="{i}"([^>]*)>(.*?)</g>',S,re.S); return m.group(1),m.group(2)
defs=re.search(r'<defs>.*?</defs>',S,re.S).group()
rak=re.findall(r'<path d="[^"]+"/>',grup('podium-numerals')[1])  # 2,1,3
FPS,SN,W,H=30,6,1080,1920
def ob(x):  # easeOutBack
    x=min(1,max(0,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def eo(x): x=min(1,max(0,x)); return 1-(1-x)**3
def kare(n):
    t=n/FPS
    p=[]
    # kürsüler: 3 -> 2 -> 1 aşağıdan yükselir (taban y=641)
    for ad,bas in (('third-place-podium',0.3),('second-place-podium',0.6),('first-place-podium',0.9)):
        k=ob((t-bas)/0.5); a,ic=grup(ad)
        p.append(f'<g transform="translate(0 641) scale(1 {max(k,0.0001)}) translate(0 -641)">{ic}</g>')
    # rakamlar kürsü oturunca büyüyerek gelir
    for d,(cx,cy,bas) in zip(rak,((296,558,1.0),(513,490,1.3),(718,582,0.75))):
        k=ob((t-bas)/0.35)
        if k>0.001: p.append(f'<g fill="#fff" transform="translate({cx} {cy}) scale({k}) translate({-cx} {-cy})">{d}</g>')
    # taç yukarıdan düşer, sonra hafif süzülür
    dy=-700*(1-eo((t-1.6)/0.45)) if t<2.05 else -abs(math.sin((t-2.05)*9))*18*math.exp(-(t-2.05)*4)
    if t>3: dy+=math.sin((t-3)*2.6)*5
    a,ic=grup('crown')
    if t>1.6: p.append(f'<g transform="translate(0 {dy})">{ic}</g>')
    # parıltı yıldızları taç oturunca
    if 2.05<t<3.0:
        q=(t-2.05)/0.95
        for i,(x,y) in enumerate(((400,215),(625,205),(512,165))):
            s=math.sin(min(1,q*1.3+i*0.12)*math.pi)*22
            if s>0: p.append(f'<path transform="translate({x} {y})" fill="#fff" d="M0 {-s}L{s*.25} {-s*.25} {s} 0 {s*.25} {s*.25} 0 {s} {-s*.25} {s*.25} {-s} 0 {-s*.25} {-s*.25}Z"/>')
    # yazı soldan sağa açılır, ışıltı nabız gibi
    acik=eo((t-2.4)/0.6)*900
    nab=0.45+0.3*(0.5+0.5*math.sin((t-3)*4)) if t>3 else 0.65
    ga,gi=grup('text-glow'); ta,ti=grup('text')
    gi=gi.replace('opacity="0.65"',f'opacity="{nab:.2f}"')
    p.append(f'<clipPath id="ac"><rect x="100" y="600" width="{acik}" height="300"/></clipPath><g clip-path="url(#ac)"><g{ga}>{gi}</g><g{ta}>{ti}</g></g>')
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}
<defs><radialGradient id="isik" cx=".5" cy=".42" r=".6"><stop offset="0" stop-color="#2a2550"/><stop offset="1" stop-color="#0b0a16"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="url(#isik)"/><g transform="translate({W/2} {H/2}) scale(1.35) translate(-512 -540)">{''.join(p)}</g></svg>'''
    open(f'k/{n:04d}.svg','w').write(s)
    subprocess.run(['rsvg-convert',f'k/{n:04d}.svg','-o',f'k/{n:04d}.png'],check=True); os.remove(f'k/{n:04d}.svg')
os.makedirs('k',exist_ok=True)
nn=[int(a) for a in sys.argv[2:]] or range(FPS*SN)
with ThreadPoolExecutor(2) as ex: list(ex.map(kare,nn))
