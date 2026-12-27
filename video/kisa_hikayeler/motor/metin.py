# SENARYOLAR.md -> video/kh_NN_ad/metin_tr.json (ses iş akışının beklediği yer) + bilgi.json.  Kullanım: python3 motor/metin.py 02 [03 ...]
import re, json, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def oku():
    B = {}
    for b in re.split(r'^## (?=\d\d )', open('SENARYOLAR.md', encoding='utf-8').read(), flags=re.M)[1:]:
        s = b.strip().split('\n'); no, ad, bas = re.match(r'(\d\d) (\w+) \| (.+)', s[0]).groups(); d = dict(no=no, ad=ad, baslik=bas, P=[])
        for l in s[1:]:
            if m := re.match(r'(P\d\d) (.+)', l): d['P'].append([m[1], m[2].strip(), .4])
            elif m := re.match(r'(soru|muzik|gorsel): (.+)', l): d[m[1]] = m[2]
        B[no] = d
    return B
if __name__ == '__main__':
    B = oku()
    for n in sys.argv[1:]:
        d = B[n]; k = f"../kh_{n}_{d['ad']}"; os.makedirs(k, exist_ok=True); json.dump(dict(parcalar=d['P']), open(k + '/metin_tr.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0); json.dump({q: d[q] for q in d if q != 'P'}, open(k + '/bilgi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(k)
    if len(sys.argv) == 1: [print(n, len(d['P']), sum(len(p[1].split()) for p in d['P']), len(d['baslik']), all(q in d for q in ('soru', 'muzik', 'gorsel')), d['baslik']) for n, d in B.items()]
