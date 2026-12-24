# Matematik Düellosu: Cetvel öğretmen vs Küp YouTuber, katmanlı SVG karakterler (kodla çizildi) + 49×51 tanıtım.
import math,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
FPS,SN,W,H=30,9,1080,1920
def eo(x): x=min(1,max(0,x)); return 1-(1-x)**3
def ob(x):
    x=min(1,max(0,x)); c=1.7; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def goz(x,y,kir,sag=0):
    return f'<ellipse cx="{x}" cy="{y}" rx="16" ry="{20*kir:.1f}" fill="#fff" stroke="#222" stroke-width="4"/><circle cx="{x+3+sag}" cy="{y+2}" r="{8*min(1,kir*1.5):.1f}" fill="#222"/>'
def agiz(x,y,ac,genis=34):
    if ac<0.1: return f'<path d="M{x-genis/2} {y} Q{x} {y+10} {x+genis/2} {y}" fill="none" stroke="#222" stroke-width="5" stroke-linecap="round"/>'
    return f'<path d="M{x-genis/2} {y} Q{x} {y+40*ac} {x+genis/2} {y}Z" fill="#7a1f1f" stroke="#222" stroke-width="4"/>'
def cetvel(t,kon,kir,isa):
    # id'li katmanlar: govde, cizgiler, yuz, gozluk, biyik, kol, isaret_cubugu
    ac=abs(math.sin(t*14))*kon
    cub=-35+isa*55
    cz=''.join(f'<line x1="-75" y1="{y}" x2="{-75+(28 if i%2 else 16)}" y2="{y}" stroke="#7a5a00" stroke-width="4"/>' for i,y in enumerate(range(-250,330,32)))
    return f'''<g id="cetvel">
<g id="govde"><rect x="-80" y="-270" width="160" height="610" rx="18" fill="#ffd54f" stroke="#3e2a00" stroke-width="7"/></g>
<g id="cizgiler">{cz}</g>
<g id="yuz">{goz(-22,-150,kir)}{goz(32,-150,kir)}{agiz(5,-70,ac,40)}</g>
<g id="gozluk" fill="none" stroke="#3e2a00" stroke-width="5"><circle cx="-22" cy="-150" r="27"/><circle cx="32" cy="-150" r="27"/><line x1="5" y1="-150" x2="5" y2="-150"/><path d="M5 -152 h0"/></g>
<g id="biyik"><path d="M-25 -98 Q5 -118 35 -98 Q5 -88 -25 -98Z" fill="#5d4037"/></g>
<g id="kol" transform="rotate({cub} 80 -10)"><line x1="80" y1="-10" x2="170" y2="-10" stroke="#3e2a00" stroke-width="10" stroke-linecap="round"/>
<g id="isaret_cubugu"><line x1="165" y1="-10" x2="300" y2="-10" stroke="#8d6e63" stroke-width="9" stroke-linecap="round"/><circle cx="302" cy="-10" r="9" fill="#d32f2f"/></g></g>
<g id="ayaklar" stroke="#3e2a00" stroke-width="10" stroke-linecap="round"><line x1="-35" y1="340" x2="-40" y2="420"/><line x1="35" y1="340" x2="40" y2="420"/></g>
</g>'''
def kup(t,kon,kir,zip_):
    ac=abs(math.sin(t*16))*kon
    return f'''<g id="kup" transform="translate(0 {-zip_})">
<g id="govde"><path d="M-150 -110 L-60 -200 H190 L190 50 L100 140 H-150Z" fill="#ef6c00" stroke="#3a1a00" stroke-width="7"/>
<path d="M-150 -110 H100 V140 H-150Z" fill="#ff9800" stroke="#3a1a00" stroke-width="7"/><path d="M100 -110 L190 -200 V50 L100 140Z" fill="#e65100" stroke="#3a1a00" stroke-width="7"/></g>
<g id="yuz">{goz(-60,-30,kir,4)}{goz(10,-30,kir,4)}{agiz(-25,40,ac,50)}</g>
<g id="sapka"><path d="M-110 -150 Q-25 -260 70 -150Z" fill="#1565c0" stroke="#0d2a5c" stroke-width="6"/><path d="M-130 -150 H-60" stroke="#0d2a5c" stroke-width="12" stroke-linecap="round"/></g>
<g id="kulaklik" fill="none" stroke="#212121" stroke-width="10"><path d="M-150 -40 Q-150 -175 0 -180"/><rect x="-170" y="-60" width="34" height="60" rx="12" fill="#212121"/></g>
<g id="telefon" transform="rotate({-10+zip_*0.3} 170 0)"><rect x="150" y="-60" width="70" height="120" rx="12" fill="#263238" stroke="#000" stroke-width="4"/><circle cx="185" cy="-35" r="8" fill="#ff1744" opacity="{0.4+0.6*abs(math.sin(t*4))}"/></g>
<g id="ayaklar" stroke="#3a1a00" stroke-width="10" stroke-linecap="round"><line x1="-90" y1="140" x2="-95" y2="220"/><line x1="40" y1="140" x2="45" y2="220"/></g>
</g>'''
def balon(x,y,metin,o,renk):
    w=34*len(metin)*0.62+60
    return f'<g opacity="{o:.2f}"><rect x="{x-w/2}" y="{y-60}" width="{w}" height="100" rx="30" fill="#fff" stroke="{renk}" stroke-width="6"/><text x="{x}" y="{y+8}" text-anchor="middle" font-family="DejaVu Sans" font-weight="700" font-size="40" fill="#212121">{metin}</text></g>'
def kare(n):
    t=n/FPS; p=[]
    kirC=0.1 if abs(t-2.2)<0.08 or abs(t-6.4)<0.08 else 1
    kirK=0.1 if abs(t-3.1)<0.08 or abs(t-7.6)<0.08 else 1
    konC=1 if 2.6<t<4.4 else 0; konK=1 if 4.8<t<6.8 else 0
    isa=eo((t-2.6)/0.4) if t<4.4 else 1-eo((t-4.4)/0.4)
    zp=abs(math.sin((t-4.8)*7))*30 if 4.8<t<6.8 else 0
    p.append(f'<text x="540" y="230" text-anchor="middle" font-family="DejaVu Sans" font-weight="700" font-size="76" fill="#fff" opacity="{eo(t/0.5)}">Çarpım Düellosu</text>')
    k=ob((t-0.7)/0.5)
    if k>0: p.append(f'<g transform="translate(540 470) scale({k})"><rect x="-230" y="-80" width="460" height="150" rx="28" fill="#ffffff" opacity=".12"/><text x="0" y="30" text-anchor="middle" font-family="DejaVu Sans" font-weight="700" font-size="104" fill="#ffeb3b">49 × 51</text></g>')
    gc=eo((t-1.0)/0.6); gk=eo((t-1.4)/0.6)
    p.append(f'<g transform="translate({-200+460*gc} 1160)">{cetvel(t,konC,kirC,isa)}</g>')
    p.append(f'<g transform="translate({1300-490*gk} 1300)">{kup(t,konK,kirK,zp)}</g>')
    p.append(f'<text x="260" y="1650" text-anchor="middle" font-family="DejaVu Sans" font-weight="700" font-size="38" fill="#ffd54f" opacity="{gc}">Cetvel Hoca</text>')
    p.append(f'<text x="810" y="1650" text-anchor="middle" font-family="DejaVu Sans" font-weight="700" font-size="38" fill="#ffa726" opacity="{gk}">Küp</text>')
    if 2.6<t<4.6: p.append(balon(330,680,'Alt alta çarparız!',eo((t-2.6)/0.3),'#ffd54f'))
    if 4.8<t: p.append(balon(720,800,'50² − 1 = 2499',eo((t-4.8)/0.3),'#ffa726'))
    if t>7.0:
        k=ob((t-7.0)/0.5)
        p.append(f'<g transform="translate(540 600) scale({k})"><text x="0" y="0" text-anchor="middle" font-family="DejaVu Sans" font-weight="700" font-size="60" fill="#69f0ae">Hangisi daha hızlı?</text></g>')
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4a148c"/><stop offset="1" stop-color="#0d47a1"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/><rect y="1520" width="{W}" height="400" fill="#000" opacity=".25"/>{''.join(p)}</svg>'''
    open(f'k/{n:04d}.svg','w').write(s)
    subprocess.run(['rsvg-convert',f'k/{n:04d}.svg','-o',f'k/{n:04d}.png'],check=True); os.remove(f'k/{n:04d}.svg')
os.makedirs('k',exist_ok=True)
nn=[int(a) for a in sys.argv[1:]] or range(FPS*SN)
with ThreadPoolExecutor(2) as ex: list(ex.map(kare,nn))
