"""Dikiş makinesi · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
MAVI = (.30, .72, 1)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'suluboya', f, s, .7, 1.3, 'capraz', d - .75, d - .15)
    elif i == 6: return ara(im, 'neon', f, s, .7, 1.3, 'daire', d - .75, d - .15, 'daire', (540, 960))
    elif i == 8: return ara(im, 'kagit', f, s, .7, 1.3, 'yan')
    elif i == 9: return ara(im, 'tahta', f, s, .6, 1.2, 'capraz')
    elif i == 10: return ara(im, 'riso', f, s, .6, 1.2, 'yan', d * .44 - .5, d * .44)
    elif i == 12: return montaj(im, f, s, d)
    return im
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('DİKİŞ MAKİNESİ') + 56, 96, cik, SARI)); L.yazi('DİKİŞ MAKİNESİ', 88, 119, 58, SARI, cik)
        if s < 1.0: patlama(L, 'TAK TAK!', 330, 420, s, 96)
        if u > KZ['K00soru']: L.yazi('ALTTA KİM', 540, 1240, 118, SARI, B(d * KZ['K00soru'], .3), 900, 'mm', 10); L.yazi('BAĞLIYOR?', 540, 1360, 118, SARI, B(d * KZ['K00soru'] + .15, .3), 900, 'mm', 10)
    elif i == 1:
        e = u < .54; q = B(.1, .3); r = SARI if e else YES; L.ciz(lambda c: panel(c, 60, 80, 960, 130, q, r)); L.yazi('ELLE: tamamen geçer' if e else 'MAKİNE: geri döner', 540, 147, 76, r, q, 900, 'mm')
    elif i == 3:
        etiket(L, N('ustip'), 40, 330, 'Üst ip', 'iğneden geçer', B(d * KZ['ust']), (1, .55, .2), 46); etiket(L, N('masura'), 40, 1290, 'Masura', 'alt ip burada', B(d * KZ['masura']), MAVI, 46); etiket(L, N('cengel'), 640, 1290, 'Çengel', 'döner', B(d * KZ['cengel']), SARI, 46)
    elif i == 4: etiket(L, N('goz'), 600, 1290 if u < .5 else 260, 'İpin deliği', 'iğnenin ucunda', B(d * .55), SARI, 50)
    elif i == 5:
        if u < .60: etiket(L, N('ilm0'), 620, 330, 'İlmek', 'iğne biraz kalkınca', B(d * .30), (1, .55, .2), 50)
        else: patlama(L, 'YAKALADI!', 700, 330, s - d * .72, 84)
    elif i == 6: etiket(L, N('ilmek'), 60, 130, 'İlmek', 'masuranın etrafından geçer', B(.3), (1, .55, .2), 48); etiket(L, N('altip'), 600, 1300, 'Alt ip', 'ilmeğin içinde kaldı', B(d * .66), MAVI, 44)
    elif i == 7:
        q = B(.1, .3)
        if u < .62: L.ciz(lambda c: panel(c, 60, 80, 960, 130, q, SARI)); L.yazi('İP YUKARI ÇEKİLİR', 540, 147, 80, SARI, q, 900, 'mm')
        else: patlama(L, 'KİLİT!', 300, 330, s - d * .64, 100); etiket(L, N('kilit2'), 60, 1290, 'Birleşme noktası', 'kumaşın ortası', B(d * .70), YES, 50)
    elif i == 8: etiket(L, N('disli'), 60, 1290, 'Dişliler', 'kumaşı 1 adım iter', B(d * .10), SARI, 50); etiket(L, N('kumasu'), 60, 130, 'Çengel: 2 tur', 'her dikişte', 0)
    elif i == 9:
        q = B(.2, .3); z = eo(.3, d * .35, s); L.ciz(lambda c: panel(c, 60, 80, 960, 150, q, BEY)); L.yazi('ELLE', 110, 157, 64, BEY, q); L.yazi(f'≈{40 * z:.0f}', 560, 157, 104, SARI, q); L.yazi('/dk', 880, 160, 48, BEY, q, 700)
        q2 = B(d * KZ['bin'], .3); z2 = eo(d * KZ['bin'], d * KZ['bin'] + 1.1, s); v = f'{1100 * z2:.0f}'; v = v if len(v) < 4 else v[0] + '.' + v[1:]; L.ciz(lambda c: panel(c, 60, 1270, 960, 160, q2, YES)); L.yazi('MAKİNE', 110, 1352, 64, BEY, q2); L.yazi(v, 500, 1352, 116, YES, q2); L.yazi('/dk', 880, 1356, 48, BEY, q2, 700)
    elif i == 10:
        if u < .46: etiket(L, N('gdik'), 60, 130, 'ÜST İP', '', B(d * .30), (1, .55, .2), 56)
        elif u > .65: etiket(L, N('gdik'), 60, 130, 'ALT İP', '', B(d * .66), MAVI, 56)
    elif i == 11:
        q = B(.1, .3); L.ciz(lambda c: panel(c, 60, 80, 960, 130, q, KIR)); L.yazi('PARMAĞINI UZAK TUT', 540, 146, 78, KIR, q, 900, 'mm')
        q = B(d * .58, .3); L.ciz(lambda c: panel(c, 60, 1300, 960, 120, q, KIR)); L.yazi('İP TAKARKEN KAPAT', 540, 1361, 78, SARI, q, 900, 'mm')
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
KZ = dict(K00soru=.60, ust=.26, masura=.40, cengel=.62, bin=.73)   # cümle zamanları (bölüm oranı)
