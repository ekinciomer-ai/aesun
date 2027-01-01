#!/bin/bash
# capa.sh 27_sigara [v1 v3 ...] : etiket çapaları kadrajda mı (.04 ölçekli deneme kareleri, ~1 dk). '<<<' = kadraj ya da altyazı bölgesi dışında
cd $(dirname $0)/..; B=$1; shift; C=$(mktemp -d); PY=${PY:-/home/user/v/venv/bin/python}
cat > $C/a.py <<'E'
import json,sys
m,b,c,*S=sys.argv[1:];k=json.load(open(f'bolum/{b[:2]}_kareler.json'));d=json.load(open(f'bolum/{b}.json'))['sahneler'];L=[]
for v,x in d.items():
    if S and v not in S:continue
    for e in x.get('etiket',[]):
        f=[int(u*(k[v]-1)) for u in(e[3],(e[3]+e[4])/2,e[4])]
        if m=='liste':L+=[f'{v}:{i}/{k[v]}' for i in f]
        else:
            r=[json.load(open(f'{c}/k/{v}_{i:04d}.json')).get(e[0],[9,9]) for i in f];r=[tuple(round(q,2) for q in a[:2]) for a in r];print(v,e[0],r,'<<<' if any(not(.05<q[0]<.95 and .2<q[1]<.92) for q in r) else '')
print(' '.join(sorted(set(L))))
E
bash dene.sh $B $C/k .04 1 $($PY $C/a.py liste $B $C "$@") | grep Error | grep -v CUEW; $PY $C/a.py bak $B $C "$@"; rm -rf $C
