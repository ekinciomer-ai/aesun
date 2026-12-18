import json, re, math
f='/home/claude/dugum/web/knots/hamak.js'; h=open(f).read()
PT_old=json.loads(re.search(r'const PT = (\[\[.*?\]\]);',h).group(1))
head=PT_old[:31]
Z=1.7
def hitch(o):
    return [(-1.6+o,-1.3,Z,0),(-1.95+o,-1.25,Z,0),(-2.2+o,-0.98,Z+0.18,0),(-2.27+o,-0.6,Z+0.34,1),
            (-2.22+o,-0.22,Z+0.16,0),(-2.0+o,0.02,Z,0),(-1.8+o,-0.18,Z-0.16,0),(-1.76+o,-0.6,Z-0.34,-1),
            (-1.74+o,-0.97,Z-0.28,0),(-1.72+o,-1.28,Z-0.34,-1),(-1.78+o,-1.62,Z-0.16,0),(-2.15+o,-1.85,Z,0),(-2.65+o,-1.8,Z,0)]
P=[list(p) for p in head]
st=[]
for k,o in enumerate([0,-1.6]):
    a=len(P); P+= [list(p) for p in hitch(o)]; st.append((a-1,len(P)-1))
P+= [[-4.75,-1.7,Z-0.2,0],[-5.0,-1.6,Z-0.75,0]]
# I noktalarına "üstte" işareti: uç altından geçtiği yerde
for (a,b) in st:
    P[a+1][3]=1
PT=[list(p) for p in head]
for p in P[31:]:
    x,y,z,l=p; PT.append([round(-1.3+(x+1.3)*0.72,3), round(-0.6+(y+0.6)*0.62,3), z, l])
P=[[round(v,3) if i<3 else v for i,v in enumerate(p)] for p in P]
h=re.sub(r'const P = \[\[.*?\]\];','const P = '+json.dumps(P)+';',h)
h=re.sub(r'const PT = \[\[.*?\]\];','const PT = '+json.dumps(PT)+';',h)
h=re.sub(r"\[30, \d+, '3\.",f"[30, {st[0][1]}, '3.",h); h=re.sub(r"\[\d+, \d+, '4\.",f"[{st[0][1]}, {len(P)-1}, '4.",h)
h=re.sub(r"camSteps: \[.*?\],","camSteps: [null, null, { d: 1.6, h: 6.4, tz: 1.7, tx: -2.1 }, { d: 1.6, h: 6.6, tz: 1.7, tx: -3.0 }],",h)
h=re.sub(r"camEnd: \{.*?\},","camEnd: { d: 1.8, h: 6.8, tz: 1.7, tx: -2.6 },",h)
open(f,'w').write(h); print(len(P), st)
