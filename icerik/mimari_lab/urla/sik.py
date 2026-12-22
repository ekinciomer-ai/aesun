"""Uzun susmaları kısaltır, ağır okunan cümleyi en çok %15 hızlandırır (perde değişmez)."""
import sys,subprocess,re,os
import json;M={"urla":(0,json.load(open("metin.json")))}
a=sys.argv[1]
for i,(_,m) in enumerate(M[a][1]):
    p=f'ses_{a}/s{i+1:02d}.wav';o=p.replace('.wav','.ham.wav')
    if not os.path.exists(o):os.rename(p,o)
    d=float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',o]))
    S=[(float(x),float(y)) for x,y in re.findall(r'silence_start: ([\d.\-]+)[\s\S]*?silence_end: ([\d.]+)',subprocess.run(['ffmpeg','-i',o,'-af','silencedetect=n=-36dB:d=0.2','-f','null','-'],capture_output=True,text=True).stderr)]
    P=[];x=0
    for s,e in S:
        s=max(0,s);L=.04 if s<.02 else .10 if e>d-.05 else .30
        if e-s<=L:continue
        P.append((x,s+L/2 if s>=.02 else 0));x=e-L/2 if e<d-.05 else d
        if e>=d-.05:P[-1]=(P[-1][0],s+L)
    if x<d:P.append((x,d))
    P=[q for q in P if q[1]-q[0]>.02];n=sum(b-c for c,b in P);t=min(1.15,max(1,n/(len(m)/14.5)))
    f=''.join(f'[0:a]atrim={c:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{j}];' for j,(c,b) in enumerate(P))+''.join(f'[a{j}]' for j in range(len(P)))+f'concat=n={len(P)}:v=0:a=1,atempo={t:.3f}[o]'
    subprocess.check_call(['ffmpeg','-y','-v','error','-i',o,'-filter_complex',f,'-map','[o]','-ar','48000','-ac','1',p]);print(p,round(d,2),'->',round(n/t,2),round(t,2))
