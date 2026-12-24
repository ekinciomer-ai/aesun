# SVG Üret çıktısını canlandırma örneği (24 Ara 2026): katmanları (göz, anten, kol, baş) ayrı oynatır, 1080x1920 6 sn kare dizisi çizer.
# Kullanım: robot.svg yanında çalıştır -> k/*.png; ffmpeg -framerate 30 -i k/%04d.png -c:v libx264 -crf 18 -pix_fmt yuv420p robot.mp4
import math,subprocess,os,sys
from lxml import etree
from concurrent.futures import ThreadPoolExecutor
NS='{http://www.w3.org/2000/svg}'
r=etree.parse('robot.svg').getroot()
defs=etree.tostring(r.find(NS+'defs'),encoding='unicode')
g={c.get('id'):etree.tostring(c,encoding='unicode') for c in r if c.tag==NS+'g'}
def ic(i):  # grubun içeriği, kendi id'si olmadan
    s=g[i]; return s[s.index('>')+1:s.rindex('</g>')]
FPS,SN=30,6; W,H=1080,1920
def kare(n):
    t=n/FPS; T=t/SN
    bob=math.sin(2*math.pi*t/1.5)*14
    bas=math.sin(2*math.pi*t/3)*4
    ant=math.sin(2*math.pi*t*1.6)*7
    kol=math.sin(2*math.pi*t/1.5+0.6)*8
    sallama=(math.sin(2*math.pi*t*2.2)*22 if 2.4<t<4.6 else 0)*min(1,max(0,min(t-2.4,4.6-t)*3))
    # göz kırpma 1,6 sn ve 4,9 sn
    kir=1.0
    for k in (1.6,4.9):
        d=abs(t-k)
        if d<0.09: kir=max(0.08,d/0.09)
    golge=1-bob/120
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs}
<defs><linearGradient id="arka" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1fb6ff"/><stop offset="1" stop-color="#7b2ff7"/></linearGradient>
<clipPath id="sol"><rect x="0" y="0" width="512" height="1024"/></clipPath><clipPath id="sag"><rect x="512" y="0" width="512" height="1024"/></clipPath></defs>
<rect width="{W}" height="{H}" fill="url(#arka)"/>
<g transform="translate({W/2-512*1.5} {H/2-560*1.5}) scale(1.5)">
<ellipse cx="512" cy="975" rx="{170*golge}" ry="{22*golge}" fill="#000" opacity=".22"/>
<g transform="translate(0 {bob})">
 <g>{ic('legs')}</g>
 <g transform="rotate({kol} 445 745)"><g clip-path="url(#sol)">{ic('arms')}{ic('hands')}</g></g>
 <g transform="rotate({-kol-sallama} 580 745)"><g clip-path="url(#sag)">{ic('arms')}{ic('hands')}</g></g>
 <g>{ic('torso')}{ic('neck')}</g>
 <g transform="rotate({bas} 512 705)">
  <g transform="rotate({ant} 300 360)"><g clip-path="url(#sol)">{ic('antennae')}</g></g>
  <g transform="rotate({-ant} 724 360)"><g clip-path="url(#sag)">{ic('antennae')}</g></g>
  {ic('head-shell')}{ic('ear-panels')}
  <g transform="translate(0 542) scale(1 {kir}) translate(0 -542)">{ic('eye-sockets')}</g>
  {ic('mouth')}
 </g>
</g></g></svg>'''
    open(f'k/{n:04d}.svg','w').write(s)
    subprocess.run(['rsvg-convert',f'k/{n:04d}.svg','-o',f'k/{n:04d}.png'],check=True); os.remove(f'k/{n:04d}.svg')
os.makedirs('k',exist_ok=True)
nn=[int(a) for a in sys.argv[1:]] or range(FPS*SN)
with ThreadPoolExecutor(2) as ex: list(ex.map(kare,nn))
