"""Ses parçalarından (yoksa tahminden) çekim ve altyazı zamanlarını kurar."""
import json,re,os,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__));B=json.load(open(f'{D}/bolum.json',encoding='utf-8'))
AR=.22;t=.0;C=[];A=[];SES=[]
OKU={'1.900':'bin dokuz yüz','12.000':'on iki bin','262':'iki yüz altmış iki',"1970'lerde,":'bin dokuz yüz yetmişlerde','9':'dokuz'}
uz=lambda w:len(re.sub(r'\W','',OKU.get(w,w)))+1.6
def sure(p):return float(subprocess.check_output(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',p]))
for s in B['sahne']:
    p=f"{D}/ses/{s['ad']}.wav";m=s['metin'];ws=m.split();var=os.path.exists(p)
    d=sure(p) if var else len(m)/15.2
    sil=[]
    if var:
        o=subprocess.run(['ffmpeg','-i',p,'-af','silencedetect=n=-34dB:d=0.16','-f','null','-'],capture_output=True,text=True).stderr
        sil=[(float(a),float(b)) for a,b in re.findall(r'silence_start: ([\d.\-]+)[\s\S]*?silence_end: ([\d.]+)',o)]
    bas=sil[0][1] if sil and sil[0][0]<=.02 else 0.; son=sil[-1][0] if sil and sil[-1][1]>=d-.05 else d
    ic=[x for x in sil if x[0]>bas+.05 and x[1]<son+.001 and x[1]<d-.05]
    # noktalamadan böl, en uzun sessizliklerle eşle
    seg=[[]]
    for w in ws:
        seg[-1].append(w)
        if re.search(r'[.!?…,:]$',w):seg.append([])
    seg=[x for x in seg if x]
    ag=lambda x:sum(uz(w) for w in x)
    top=sum(map(ag,seg));kon=son-bas-sum(b-a for a,b in ic);kes=[];kk=0.;kul=set()
    for i in range(len(seg)-1):
        kk+=ag(seg[i])/top;h=bas+kk*kon   # sessizlik öncesi beklenen konuşma anı
        en=None
        for j,(a,b) in enumerate(ic):
            if j in kul:continue
            konus=a-sum(y-x for x,y in ic[:j]);f=abs(konus-h)
            if f<.75 and (en is None or f<en[0]) and (not kul or j>max(kul)):en=(f,j)
        if en:kul.add(en[1]);kes.append(ic[en[1]])
        else:kes.append(None)
    # segment sınırları
    i=0;x=bas;W=[]
    while i<len(seg):
        j=i
        while j<len(seg)-1 and kes[j] is None:j+=1
        son2=kes[j][0] if j<len(seg)-1 else son
        gr=[w for q in seg[i:j+1] for w in q];g=ag(gr);y=x
        for w in gr:
            l=uz(w)/g*(son2-x);W.append([w,y,y+l]);y+=l
        x=kes[j][1] if j<len(seg)-1 else son;i=j+1
    ofs=t;SES.append({'ad':s['ad'],'b':t})
    gr=[]
    def bos():
        global gr
        if gr:A.append({'b':round(ofs+gr[0][1]-.04,3),'s':0,'k':[{'k':w.strip(),'b':round(ofs+a-.02,3),'s':round(ofs+b+.02,3)} for w,a,b in gr]});gr=[]
    for w in W:
        if gr and (len(gr)>=4 or sum(len(q[0])+1 for q in gr)+len(w[0])>24):bos()
        gr.append(w)
        if re.search(r'[.!?…,:]$',w[0]):bos()
    bos();sz=d+AR
    if s is B['sahne'][-1]:sz=d+1.3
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
