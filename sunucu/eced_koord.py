#!/usr/bin/env python3
"""Drive'daki 'EÇED PTD Dosyaları' klasörüne inen PTD/ÇED PDF'lerinden proje alanı koordinatlarını çıkarır.
Durum: <D>/koord.json (işlenen dosya adı -> sonuç). Yalnız yeni dosyaları işler, süre sınırı vardır."""
import json, os, subprocess, sys, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from eced_koord_cikar import isle
D = sys.argv[1]; C = '/opt/aesun/drive/rclone_oku.conf'; KL = 'gdrive:'; KOK = '1KTwZCXwoPmq_4TYjcJwYdZiQf2iFAzKk'
SURE = int(os.environ.get('SURE', '2400')); bas = time.time()
kp = os.path.join(D, 'koord.json')
koord = json.load(open(kp)) if os.path.exists(kp) else {}
liste = json.load(open(os.path.join(D, 'liste.json')))
yeni = [f for f in liste if f['Name'].lower().endswith('.pdf') and not f['Name'].startswith('_') and f['Name'] not in koord]
yeni.sort(key=lambda f: f.get('Size', 0))
islenen = 0
for f in yeni:
    if time.time() - bas > SURE: break
    ad = f['Name']; tmp = os.path.join(D, 'tmp', 'a.pdf'); txt = tmp + '.txt'
    try:
        subprocess.run(['rclone', '--config', C, '--drive-root-folder-id', KOK, 'copyto', KL + ad, tmp], check=True, timeout=1800, capture_output=True)
        subprocess.run(['pdftotext', '-layout', tmp, txt], timeout=600, capture_output=True)
        t = open(txt, encoding='utf-8', errors='ignore').read() if os.path.exists(txt) else ''
        r = isle(t) if t.strip() else {'yontem': None, 'not': 'metin_yok'}
    except Exception as e:
        r = {'yontem': None, 'not': 'hata ' + str(e)[:80]}
    for p in (tmp, txt):
        try: os.remove(p)
        except OSError: pass
    if r.get('nokta'):  # haritada hafif kalsın: en fazla 80 köşe
        n = r['nokta']; adim = max(1, len(n) // 80); r['nokta'] = n[::adim][:80]
    r.pop('ham', None)
    r['id'] = ad.split('_')[0]; koord[ad] = r; islenen += 1
    json.dump(koord, open(kp, 'w'), ensure_ascii=False)
ok = sum(1 for v in koord.values() if v.get('merkez'))
print(f"NOT: koordinat: bu tur {islenen} dosya işlendi, kalan {len(yeni)-islenen}; toplam {len(koord)} dosya, {ok} tam konumlu, {sum(1 for v in koord.values() if v.get('not')=='metin_yok')} metinsiz (taranmış)")
