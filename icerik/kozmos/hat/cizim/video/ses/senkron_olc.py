# Son video sesinin konuşma tanıma dökümünü (kelime zamanlı) kurgu zaman çizelgesiyle karşılaştırır.
import json,re,sys,difflib
sys.path.insert(0,'/mnt/project-files/testit3d/video/ses'); from metin_uret import temiz,SIRA
V='/mnt/project-files/testit3d/video'
def nz(s):
    s=s.replace('I','ı').replace('İ','i').lower()
    for a,b in [('â','a'),('ü','u'),('ö','o'),('ç','c'),('ş','s'),('ğ','g'),('ı','i')]: s=s.replace(a,b)
    return re.sub(r'[^a-z0-9]','',s)
kl=sys.argv[1]; onek=sys.argv[2]; sec=sys.argv[3:]
for i,f in enumerate(SIRA,1):
    n=f'{i:02d}_{f}'
    if sec and n not in sec: continue
    B=json.load(open(f"{V}/{f}.json"))
    import os
    if not os.path.exists(f"{V}/zaman/{B['cikti']}.json") or not os.path.exists(f"{kl}/{onek}{n}.json"): continue
    Z=json.load(open(f'{V}/zaman/{B["cikti"]}.json')); T=Z['T']
    W=json.load(open(f'{kl}/{onek}{n}.json'))
    pen=[]; sorun=[]
    for k in range(len(T)):
        bas=T[k]; son=T[k+1] if k+1<len(T) else 999
        txt=temiz(B['bloklar'][k]['yazi']) if k<len(B['bloklar']) else ' '.join(B['son'])
        ws=[w for w in W if bas-0.05<= (w['b']+w['s'])/2 < son]
        got=' '.join(w['k'] for w in ws); r=difflib.SequenceMatcher(None,nz(txt),nz(got)).ratio()
        if ws:
            gec=ws[0]['b']-bas; tasma=ws[-1]['s']-son if son<999 else 0
        else: gec=tasma=None
        pen.append(r)
        if r<0.8 or (tasma is not None and tasma>0): sorun.append(f'  blok {k}: uyum {r:.2f} | yazı: {txt} | ses: {got}')
    print(f'{n}: ortalama uyum {sum(pen)/len(pen):.2f}, en düşük {min(pen):.2f}, sorunlu {len(sorun)}')
    for s in sorun: print(s)
