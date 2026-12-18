# 19.12.2026 partisi: TR + EN seslendirme metinleri → sunucu/vox_kuyruk işleri
import json, os, re, sys
K = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../sunucu/vox_kuyruk'))
H = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../hat'))
def is_(ad, dil, metin, hiz=1.0, etiket=None):
    assert not re.search(r'[0-9°%]', re.sub(r'\[dur [0-9.]+\]', '', metin)), (ad, metin)
    json.dump({"ad": etiket or ad, "ses": "cb_charon", "hiz": hiz, "oto_ton": False, "dil": dil, "metin": metin},
              open(f'{K}/{ad}.json', 'w'), ensure_ascii=False, indent=1)
    print(ad)
# 1-2) Çizim Seti: blok başına ayrı iş
for nn, konu in ((13, 'jeotermal'), (14, 'seker')):
    for dil, d, on in (('tr', f'{H}/cizim/video/{konu}.json', 'cizim2'), ('en', f'{H}/cizim/video/en/{konu}.json', 'cizimen')):
        B = json.load(open(d))
        parca = [(f'b{k:02d}', b['ses']) for k, b in enumerate(B['bloklar'])] + [('b99', ' '.join(B['son']))]
        for kod, tx in parca:
            is_(f'kozmos_{on}_{nn}_{konu}_{kod}_{dil}', dil, '[anlatici] ' + tx, etiket=f'Kozmos Cizim {nn} {konu} {kod} {dil.upper()}')
M = json.load(open(os.path.join(os.path.dirname(__file__), 'metinler.json')))
for ad, v in M.items():
    for dil in ('tr', 'en'):
        if v['tip'] == 'cumle_iki':   # Nasıl Çalışır: her cümle iki kez okunur, iyi olanı seçilir
            metin = ' [dur 1.4] '.join(f'{ton} {c}' for ton, c in v[dil] for _ in range(2))
        else:
            metin = v[dil]
        is_(f'kozmos_{ad}_{dil}', dil, metin, hiz=v.get('hiz', 1.0))
