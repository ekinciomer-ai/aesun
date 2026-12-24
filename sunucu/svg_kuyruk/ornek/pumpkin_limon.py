# Pumpkin + Limon: SVG Üret çıktısındaki katmanlarla konuşma, göz kırpma, nefes, çiçek sallama.
import math,os,re,subprocess,sys
from lxml import etree
from concurrent.futures import ThreadPoolExecutor
NS='{http://www.w3.org/2000/svg}'
def oku(f):
    r=etree.parse(f).getroot(); d=r.find(NS+'defs')
    g={c.get('id'):c for c in r if c.tag==NS+'g'}
    return (etree.tostring(d,encoding='unicode') if d is not None else ''),g
def ic(e): return etree.tostring(e,encoding='unicode')
def ac_(e): return '<g '+' '.join(f'{k}="{v}"' for k,v in e.attrib.items() if k!='id')+'>'
pd,pg=oku('pumpkin-notr_x.svg'); ld,lg=oku('limon-notr_x.svg')
pfy=[etree.tostring(c,encoding='unicode') for c in pg['facial-details']]  # 0-1 kaş, 2-5 göz, 6 ağız
lfy=[etree.tostring(c,encoding='unicode') for c in lg['face-details']]    # 0-1 kaş, 2-3 göz, 4 burun, 5 ağız, 6+ bıyık
def ad(t,sira): return any(a<=t<=b for a,b in sira)
FPS,SN,W,H=30,8,1080,1920
def eo(x): x=min(1,max(0,x)); return 1-(1-x)**3
def kirp(t,anlar): 
    k=1
    for a in anlar:
        d=abs(t-a)
        if d<0.09: k=max(0.08,d/0.09)
    return k
def agiz(x,y,ac,renk):
    return f'<ellipse cx="{x}" cy="{y}" rx="{15+ac*3:.1f}" ry="{3+ac*13:.1f}" fill="{renk}" stroke="#2a1a1a" stroke-width="3"/>'
def pumpkin(t):
    kon=ad(t,[(1.0,3.0),(5.8,7.4)]); ac=abs(math.sin(t*15)) if kon else 0
    k=kirp(t,[0.6,3.6,6.9]); nef=1+0.012*math.sin(t*2.4)
    yuz=ac_(pg['facial-details'])+''.join(pfy[0:2])+f'<g transform="translate(0 288) scale(1 {k}) translate(0 -288)">{"".join(pfy[2:6])}</g>'+(agiz(512,348,ac,'#8b2a2a') if kon else pfy[6])+'</g>'
    bas=math.sin(t*1.7)*2.5+(math.sin(t*9)*2 if kon else 0)
    gov=''.join(ic(pg[i]) for i in ('hair-back','legs','shoes','dress','bodice','belt','apron-pocket'))
    kafa=''.join(ic(pg[i]) for i in ('hair-front','face'))+yuz+ic(pg['headband'])
    return f'{pd}<g transform="translate(0 930) scale(1 {nef}) translate(0 -930)">{gov}<g transform="rotate({bas} 512 430)">{kafa}</g></g>'
def limon(t):
    kon=ad(t,[(3.4,5.4)]); ac=abs(math.sin(t*13)) if kon else 0
    k=kirp(t,[1.5,4.9,7.6]); nef=1+0.012*math.sin(t*2.1+1)
    yuz=ac_(lg['face-details'])+''.join(lfy[0:2])+f'<g transform="translate(0 317) scale(1 {k}) translate(0 -317)">{"".join(lfy[2:4])}</g>'+lfy[4]+(agiz(513,382,ac,'#7a2020') if kon else lfy[5])+''.join(lfy[6:])+'</g>'
    sal=math.sin((t-3.4)*7)*14 if 3.4<t<5.6 else math.sin(t*1.3)*3
    bas=math.sin(t*1.5+2)*2.5+(-6*math.sin(min(1,(t-6.2)/0.4)*math.pi) if 6.2<t<6.6 else 0)+(math.sin(t*8)*2 if kon else 0)
    cicek=''.join(ic(lg[i]) for i in ('flower-stems','flower-pompoms'))
    gov=''.join(ic(lg[i]) for i in ('legs','arms','body','belt','belt-buckle'))
    kafa=ic(lg['flower-petals'])+ic(lg['head'])+yuz+ic(lg['flower-headpiece'])
    return f'{ld}<g transform="translate(0 800) scale(1 {nef}) translate(0 -800)"><g transform="rotate({bas} 512 480)">{ic(lg["flower-petals"])}</g>{gov}<g transform="rotate({sal} 395 735)">{cicek}</g><g transform="rotate({bas} 512 480)">{ic(lg["head"])}{yuz}{ic(lg["flower-headpiece"])}</g></g>'
def balon(x,y,m,o,ok):
    w=len(m)*24+70
    return f'<g opacity="{o:.2f}"><rect x="{x-w/2}" y="{y-58}" width="{w}" height="98" rx="34" fill="#fff" stroke="#5d4037" stroke-width="5"/><path d="M{ok-18} {y+38} L{ok} {y+90} L{ok+18} {y+38}Z" fill="#fff" stroke="#5d4037" stroke-width="5"/><rect x="{ok-16}" y="{y+30}" width="32" height="12" fill="#fff"/><text x="{x}" y="{y+8}" text-anchor="middle" font-family="DejaVu Sans" font-weight="700" font-size="40" fill="#3e2723">{m}</text></g>'
def kare(n):
    t=n/FPS; p=[]
    p.append(f'<g transform="translate(-283 640) scale(1.1)">{pumpkin(t)}</g>')
    p.append(f'<g transform="translate(237 640) scale(1.1)">{limon(t)}</g>')
    if 1.0<t<3.2: p.append(balon(360,640,'Merhaba, ben Pumpkin!',eo((t-1.0)/0.25),290))
    if 3.4<t<5.6: p.append(balon(700,640,'Ben de Limon. Selam!',eo((t-3.4)/0.25),790))
    if 5.8<t: p.append(balon(380,640,'Maceraya hazır mıyız?',eo((t-5.8)/0.25),290))
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs><linearGradient id="gk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ec8ff"/><stop offset="1" stop-color="#ffe0b2"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="url(#gk)"/><ellipse cx="540" cy="1760" rx="900" ry="260" fill="#8bc34a"/><ellipse cx="540" cy="1790" rx="900" ry="230" fill="#7cb342"/>
<g opacity="{eo(t/0.5)}">{''.join(p)}</g></svg>'''
    open(f'k/{n:04d}.svg','w').write(s)
    subprocess.run(['rsvg-convert',f'k/{n:04d}.svg','-o',f'k/{n:04d}.png'],check=True); os.remove(f'k/{n:04d}.svg')
os.makedirs('k',exist_ok=True)
nn=[int(a) for a in sys.argv[1:]] or range(FPS*SN)
with ThreadPoolExecutor(2) as ex: list(ex.map(kare,nn))
