# termos_ses.py <dil> : iki okumadan iyi olanı seçer, sesi sahnelere kurar, ASS + plan yazar
import json,re,difflib,subprocess,sys,os
dil=sys.argv[1]; D=dil.upper(); R='/home/user/aesun'
mp=f'{R}/sunucu/ses_kuyruk/cikti/KZGB1219_{D}_termos.mp3'
H=json.load(open(f'{R}/icerik/kozmos/gunluk/ses1219/kelimeler/KZGB1219_{D}_termos.json'))
m=json.load(open(f'{R}/sunucu/vox_kuyruk/alindi/kozmos_termos_{dil}.json'))['metin']
P=[re.sub(r'\[[^\]]*\]','',x).strip() for x in m.split('[dur 1.4]') if x.strip()]
SAY={'3':'üç'}
def nm(w): w=SAY.get(w.strip('.,'),w); return re.sub(r"[^a-zçğıöşü0-9']","",w.replace('İ','i').replace('I','ı').lower())
ref=[(ti,nm(w)) for ti,x in enumerate(P) for w in x.split()]
hyp=[nm(x['k']) for x in H]
sm=difflib.SequenceMatcher(None,[w for _,w in ref],hyp,autojunk=False)
z=[None]*len(ref)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal':
        for k in range(i2-i1): z[i1+k]=(H[j1+k]['b'],H[j1+k]['s'],1)
    elif op=='replace':
        n=i2-i1; b0,s0=H[j1]['b'],H[j2-1]['s']
        for k in range(n): z[i1+k]=(b0+(s0-b0)*k/n,b0+(s0-b0)*(k+1)/n,0)
U=[]; i=0
while i<len(P):
    alts=[i]+([i+1] if i+1<len(P) and P[i+1]==P[i] else [])
    best=None
    for ti in alts:
        idx=[k for k,(t,_) in enumerate(ref) if t==ti]; zz=[z[k] for k in idx]
        sk=sum(1 for q in zz if q and q[2])/len(idx); kn=[q for q in zz if q]
        if not kn: continue
        a,b=kn[0][0],kn[-1][1]; dur=b-a; exp=len(P[ti])*0.065
        skor=sk-0.15*max(0,dur/exp-1.4)-2*max(0,0.7-dur/exp)
        if best is None or skor>best[0]+1e-9: best=(skor,ti,a,b,idx,sk)
    OV=({2:(19.7,25.45)} if dil=='tr' else {})
    if len(U) in OV:
        a,b=OV[len(U)]; ti=alts[0]; idx=[k for k,(t,_) in enumerate(ref) if t==ti]; ws=P[ti].split(); tot=sum(len(w) for w in ws); x=a
        for k,w in zip(idx,ws): d=(b-a)*len(w)/tot; z[k]=(x,x+d,1); x+=d
        best=(1.0,ti,a,b,idx,1.0)
    U.append(best); i+=len(alts)
print([ (round(u[0],2),u[1],round(u[3]-u[2],1)) for u in U])
SC=[[0,1],[2,3],[4],[5,6,7],[8,9,10],[11]]
LEAD,IC,ARA,SONP=0.5,0.35,0.8,1.6; HIZ=1.08
t=LEAD; filt=[]; labs=[]; W=[]; sahne=[]; n=0
for si,grp in enumerate(SC):
    s0=t-(LEAD if si==0 else ARA/2)
    for ci in grp:
        sk,ti,a,b,idx,_=U[ci]; a=max(0,a-0.06); b=b+0.12
        L=(b-a)/HIZ
        filt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,atempo={HIZ},afade=t=in:d=0.02,afade=t=out:st={L-0.06:.3f}:d=0.06,adelay={int(t*1000)}|{int(t*1000)}[c{n}]"); labs.append(f'[c{n}]'); n+=1
        words=P[ti].split()
        for k,w in zip(idx,words):
            zb,zs,_=z[k]; W.append([ci,w,round(t+(zb-a)/HIZ,3),round(t+(zs-a)/HIZ,3)])
        t+=L+IC
    t+=ARA-IC
    sahne.append(round(t-ARA/2-s0,3))
toplam=t-ARA/2+SONP; sahne[-1]=round(sahne[-1]+SONP,3)
O=f'/tmp/kz/termos/{dil}'; os.makedirs(O,exist_ok=True)
filt.append(f"{''.join(labs)}amix=inputs={n}:normalize=0,apad=whole_dur={toplam:.3f}[o]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',mp,'-filter_complex',';'.join(filt),'-map','[o]','-ac','1','-ar','44100',f'{O}/ses.wav'],check=True)
json.dump({'sahne':sahne,'toplam':round(toplam,3)},open(f'{O}/plan.json','w'))
# ASS
ust=open('/home/user/aesun/icerik/kozmos/hat/nasil/denetim/ass_ust.txt').read()
def ts(x): x=max(0,x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
TUR="&H0028A0FF&"; sat=[]
b1,b2=(("Termos","nasıl sıcak tutar")) if dil=='tr' else ("How a thermos","keeps tea hot")
ust_y="ASLINDA NASIL ÇALIŞIR" if dil=='tr' else "SO THAT'S HOW"
sat.append(f"Dialogue: 1,{ts(0.15)},{ts(3.2)},Ust,,0,0,0,,{{\\fad(200,250)}}{ust_y}")
sat.append(f"Dialogue: 1,{ts(0.15)},{ts(3.2)},Baslik,,0,0,0,,{{\\fad(200,250)\\pos(62,215)\\an7}}{b1}\\N{b2}{{\\c{TUR}}}?")
for ci in range(len(SC and U)):
    ws=[x for x in W if x[0]==ci]; g=[]; G=[]
    for x in ws:
        g.append(x)
        if len(g)>=3 or x[1].endswith((',','.','?','!',':')): G.append(g); g=[]
    if g: G.append(g)
    for gi,g in enumerate(G):
        for j,x in enumerate(g):
            bas=x[2]; bit=g[j+1][2] if j+1<len(g) else x[3]+0.15
            if j+1==len(g) and gi+1<len(G): bit=min(bit,G[gi+1][0][2])
            bit=max(bit,bas+0.08)
            parca=' '.join((f"{{\\c{TUR}}}{y[1]}{{\\c&H00FFFFFF&}}" if y is x else y[1]) for y in g)
            sat.append(f"Dialogue: 0,{ts(bas)},{ts(bit)},Alt,,0,0,0,,{parca}")
open(f'{O}/altyazi.ass','w').write(ust+'\n'.join(sat)+'\n')
print(dil,'sahne',sahne,'toplam',round(toplam,2))
