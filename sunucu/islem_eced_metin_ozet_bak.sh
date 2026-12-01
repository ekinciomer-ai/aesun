#!/bin/bash
# /opt/aesun/eced/metin/<id>.txt içinden teknik/ticari anahtar satırları (bağlamıyla) çıkarır; günlüğe sıkıştırılmış verir. Yalnız okur.
set -u
python3 - <<'P'
import re,glob,os,json,gzip,base64
K=r'(yat[ıi]r[ıi]m (bedeli|tutar|maliyet)|proje bedeli|toplam maliyet| TL|milyon|panel|mod[üu]l|Wp|inverter|evirici|invert[öo]r|trafo|transformat|kV|\bTM\b|ba[ğg]lant[ıi]|tracker|takip sistem|sabit (montaj|sistem)|kaz[ıi]k|konstr[üu]ks|personel|[çc]al[ıi][şs]acak|i[şs][çc]i|in[şs]aat s[üu]re|termin|i[şs] program|ay i[çc]inde|kWh|[üu]retim miktar|depolama|batarya|MWh|ada|parsel|mevki|k[öo]y[üu]|mahalle|EPC|y[üu]klenici|[şs]ebeke|enerji nakil|ENH|OG|YG|kablo)'
out={}
for f in sorted(glob.glob('/opt/aesun/eced/metin/*.txt')):
    L=[l.rstrip() for l in open(f,encoding='utf-8',errors='ignore')]
    keep=set()
    for i,l in enumerate(L):
        if re.search(K,l,re.I):
            for j in range(max(0,i-1),min(len(L),i+2)): keep.add(j)
    sec=[L[i] for i in sorted(keep) if L[i].strip()]
    seen=set(); s2=[]
    for l in sec:
        k=re.sub(r'\s+',' ',l.strip())
        if k in seen or len(k)<4: continue
        seen.add(k); s2.append(k)
    out[os.path.basename(f)[:-4]]='\n'.join(s2)[:120000]
b=base64.b64encode(gzip.compress(json.dumps(out,ensure_ascii=False).encode())).decode()
print('NOT: özet', {k:len(v) for k,v in out.items()})
for i in range(0,len(b),3000): print('METIN64:'+b[i:i+3000])
P
