import re, json, math
iz=open('/home/claude/dugum/web/knots/izbarco.js').read()
P0=json.loads(re.search(r'const P = (\[.*?\]);',iz,re.S).group(1))
T0=json.loads(re.search(r'const TIGHT = (\[.*?\]);',iz,re.S).group(1))
BX,BY=700,-700
def arc(r, a0, a1, n, lift=0):
    return [[round(BX+r*math.cos(math.radians(a))),round(BY+r*math.sin(math.radians(a))),0] for a in [a0+(a1-a0)*i/(n-1) for i in range(n)]]
# P: salıncak tarafı (alttan) -> ilmeğin içinden geçer -> sağdan yukarı -> direğin etrafından -> ana ipe iner
preP=[[140,1250,0],[120,1050,0],[170,860,0],[245,800,0],[300,788,1],[355,785,0],[500,780,0],[640,781,0],[694,782,-1],[748,775,0],[835,740,0],[905,480,0],[910,60,0],[880,-380,0]]
preP+= arc(165, 20, -200, 8)          # açı: y aşağı pozitif; 20°→-200° üstten dolanır
preP+= [[505,-500,0]]
P=preP+[list(p) for p in P0[1:]]
# izbarço büyük ilmek: ana ip geçerken sol kenar altta, sağ kenar üstte
def ins(L, after_xy, pt):
    i=[k for k,p in enumerate(L) if p[0]==after_xy[0] and p[1]==after_xy[1]][0]; L.insert(i+1,pt)
ins(P,(285,700),[292,755,0]); ins(P,(292,755),[298,792,-1]); ins(P,(298,792),[312,830,0]); ins(P,(705,720),[699,750,0]); ins(P,(699,750),[693,778,1]); ins(P,(693,778),[685,810,0])
preT=[[200,1250],[180,1050],[215,860],[262,800],[312,786],[362,784],[505,780],[650,781],[700,782],[750,775],[800,740],[830,480],[830,60],[826,-380]]
preT+= [[p[0],p[1]] for p in arc(126, 20, -200, 8)]
preT+= [[520,-520]]
T=preT+[[p[0],p[1]] for p in T0[1:]]
ins(T,(305,770),[307,782]); ins(T,(307,782),[310,792]); ins(T,(310,792),[318,815]); ins(T,(705,750),[703,766]); ins(T,(703,766),[700,780]); ins(T,(700,780),[695,800])
assert len(P)==len(T), (len(P),len(T))
def m(i):
    p=P0[i]; return [k for k,q in enumerate(P) if q[0]==p[0] and q[1]==p[1]][0]
steps=[[1, m(2), '1. Ucu dalın üstünden aşırıp ana ipe indir'],
       [m(2), m(12), '2. Ana ipte küçük bir ilmek yap'],
       [m(12), m(20), '3. Ucu ana ipin etrafından dolaştır'],
       [m(20), m(25), '4. Ucu küçük ilmeğe alttan sok'],
       [m(25), m(29), '5. Ana halatın arkasından dolaştır'],
       [m(29), len(P)-1, '6. Aynı delikten geri indir']]
off=0
print(len(P), off, steps)
js=f"""// Salıncak bağı (kayar izbarço / running bowline, ABOK #1117): ucu dalın üstünden aşırılır,
// ana ipin etrafında izbarço atılır; çekince ilmek dala kadar kayar, dalı sıkıca sarar.
const P = {json.dumps(P)};
const TIGHT = {json.dumps(T)};
const STEPS = {json.dumps(steps, ensure_ascii=False)};
export default {{
  P, TIGHT, STEPS, dogal: true, el: [0, 0, 0.42],
  direk: {{ at: [{BX}, {BY}], r: 1.08, h: 1.3 }},
  view: {{ ty: 2.2, d: 30, tx: 0.6 }},
  title: 'SALINCAK BAĞI', sub: 'Kayar izbarço: dalı sıkıca sarar', usageSub: 'Salıncak bağı',
  tightCap: 'Ana ipi çek: ilmek dala doğru kayar', endCap: 'Bitmiş hali: çekince sıkar, kolay çözülür',
  USAGE: [
    ['dal', 'Salıncağı ağaç dalına asmak', {{ v: true, at: [{BX}, {BY}], d: 40, tz: 2.2, a0: -1.0 }}],
    ['trunk', 'Çamaşır ipini ağaca bağlamak', {{ at: [{BX}, {BY}], g: 'grass', rel: true }}],
    ['dalKutuk', 'Kovayı, aleti dala asmak', {{ v: true, at: [{BX}, {BY}], d: 40, tz: 2.2, a0: 0.45 }}],
  ],
}};
"""
open('/home/claude/dugum/web/knots/salincak.js','w').write(js)
