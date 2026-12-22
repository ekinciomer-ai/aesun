"""Ses parçalarından (yoksa tahminden) çekim ve altyazı zamanlarını kurar."""
import json,re,os,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__));B=json.load(open(f'{D}/bolum.json',encoding='utf-8'))
HIZ=1.06;t=.0;C=[];A=[]   # tek parça, tek ses: kelime zamanları whisper'dan
import difflib
dz=lambda w:re.sub(r"[^0-9a-zçğıöşü]","",w.replace('I','ı').replace('İ','i').lower())
K=[];KZ=[]
for q in json.load(open(f'{D}/tek/kelime.json',encoding='utf-8')):
    w=dz(q['k'])
    for i,h in enumerate(w):K.append(h);KZ.append((q['b']+(q['s']-q['b'])*i/len(w),q['b']+(q['s']-q['b'])*(i+1)/len(w)))
TW=[(si,w) for si,s in enumerate(B['sahne']) for w in s['metin'].split()];M=[];MI=[]
for i,(si,w) in enumerate(TW):
    for h in dz(('dokuz' if w=='9' else w).replace('12.000','12bin').replace('1.900','1900')):M.append(h);MI.append(i)
Z=[None]*len(TW)
for bl in difflib.SequenceMatcher(None,M,K,False).get_matching_blocks():
    for q in range(bl.size):
        i=MI[bl.a+q];b0,s0=KZ[bl.b+q];Z[i]=(min(Z[i][0],b0),max(Z[i][1],s0)) if Z[i] else (b0,s0)
eks=[TW[i][1] for i,q in enumerate(Z) if q is None];assert not eks,eks
ZW=[[TW[i][1],q[0]/HIZ,q[1]/HIZ] for i,q in enumerate(Z)];SU=float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',f'{D}/tek/tam.wav']))
BAS=[min(ZW[i][1] for i in range(len(TW)) if TW[i][0]==k) for k in range(len(B['sahne']))];SES=[{'ad':'tam','b':0}]
for si,s in enumerate(B['sahne']):
    t=0. if si==0 else round(BAS[si]-.14,3);sz=(BAS[si+1]-.14 if si+1<len(BAS) else SU+1.2)-t
    W=[[w,b-t,e-t] for (k,_),(w,b,e) in zip(TW,ZW) if k==si]
    ofs=t
    gr=[]
    def bos():
        global gr
        if gr:A.append({'b':round(ofs+gr[0][1]-.04,3),'s':0,'k':[{'k':w.strip(),'b':round(ofs+a-.02,3),'s':round(ofs+b+.02,3)} for w,a,b in gr]});gr=[]
    for w in W:
        if gr and (len(gr)>=4 or sum(len(q[0])+1 for q in gr)+len(w[0])>24):bos()
        gr.append(w)
        if re.search(r'[.!?…,:]$',w[0]):bos()
    bos()
    ck=s['cekim'];o=0
    for i,c in enumerate(ck):
        pay=c.pop('pay',1);c=dict(c)
        if 'kelime' in c:   # çekim belirli kelimede başlar
            k=c.pop('kelime');b=next(w[1] for w in W if w[0].lower().startswith(k.lower()))-.12
        else:b=o
        c['b']=round(ofs+(b if i else 0),3)
        for e in c.get('etiket',[]):
            if isinstance(e[5],str):
                k=e[5];e[5]=round(ofs+next((w[1] for w in W if w[0].lower().startswith(k.lower())),0)-c['b']-.05,3);e[5]=max(.1,e[5])
            if e[6] is None:e[6]=99
        if C:C[-1]['s']=c['b']
        C.append(c)
    t+=sz
C[-1]['s']=t
for i,g in enumerate(A):
    n=A[i+1]['b'] if i+1<len(A) else t;g['s']=round(min(n,g['k'][-1]['s']+.45),3)
    if n-g['s']<.3:g['s']=n
json.dump({'sure':round(t,3),'cekim':C,'altyazi':A,'ses':SES,'yer':C[1]['b']},open(f'{D}/zaman.json','w'),ensure_ascii=False,indent=1)
print('süre',round(t,1),'çekim',len(C));[print(c['g'],c['b'],c['s']) for c in C]
