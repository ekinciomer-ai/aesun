"""Araba camı · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
MAVI = (.30, .72, 1)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'neon', f, s, .9, 1.5, 'daire', d - .75, d - .15, 'daire', tuple(a['temas']))
    elif i == 5: return ara(im, 'suluboya', f, s, .7, 1.3, 'capraz', d - .75, d - .15)
    elif i == 6: return ara(im, 'roman', f, s, .5, 1.1, 'capraz')
    elif i == 9: return ara(im, 'piksel', f, s, d * .60, d * .60 + .5, 'piksel')
    elif i == 10: return ara(im, 'kagit', f, s, .5, 1.1, 'yan')
    elif i == 12: return montaj(im, f, s, d)
    return im
def ok_(c, x, y, b, r, a=1, yon=1):
    c.set_source_rgba(*r, a); c.set_line_width(b * .34); c.set_line_cap(1); c.set_line_join(1); c.move_to(x, y); c.line_to(x, y + yon * b * 1.5); c.move_to(x - b * .5, y + yon * b); c.line_to(x, y + yon * b * 1.5); c.line_to(x + b * .5, y + yon * b); c.stroke()
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('ARABA CAMI') + 56, 96, cik, SARI)); L.yazi('ARABA CAMI', 88, 119, 58, SARI, cik)
        if .06 * d < s < .06 * d + 1: patlama(L, 'BIZZT!', 760, 420, s - .06 * d, 96)
        if .12 < u < .52: L.ciz(lambda c: ok_(c, 980, 820 + 40 * math.sin(s * 6), 100, SARI, B(d * .12, .2), -1))
        if u > KZ['K00soru']: L.yazi('KİM KALDIRIYOR?', 540, 1330, 106, SARI, B(d * KZ['K00soru'], .3), 900, 'mm', 10)
    elif i == 1:
        if u < .30: etiket(L, N('dugme'), 60, 1290, 'Düğme', 'yalnız elektrik verir', B(.1, .4), SARI, 54)
        else: etiket(L, N('motor'), 480, 330, 'Küçük motor', 'asıl iş onda', B(d * .55), YES, 54)
    elif i == 3:
        etiket(L, N('motor'), 520, 1310, 'Motor', '', B(d * KZ['motor']), SARI, 46); etiket(L, N('sekt'), 40, 1310, 'Büyük dişli', '', B(d * KZ['disli']), YES, 46); etiket(L, N('mafsal'), 640, 560, 'Makas kollar', '', B(d * KZ['kol']), MAVI, 46); etiket(L, N('ray'), 40, 330, 'Cam rayı', '', B(d * KZ['ray']), (1, .55, .2), 46)
    elif i == 4: etiket(L, N('vida'), 60, 1300, 'Sonsuz vida', 'hızlı döner', B(d * .16), (1, .55, .2), 52); etiket(L, N('disli'), 60, 140, 'Dişli', 'yavaş ama güçlü', B(d * .60), YES, 52)
    elif i == 5: etiket(L, N('ana'), 60, 1300, 'Uzun kol', '', B(d * .20), SARI, 50); etiket(L, N('ray'), 60, 130, 'Ray', 'camı taşır', B(d * .47), (1, .55, .2), 50)
    elif i == 6:
        q = B(.1, .3); L.ciz(lambda c: panel(c, 60, 80, 960, 130, q, KIR)); L.yazi('TEK KOL OLSAYDI', 540, 147, 88, KIR, q, 900, 'mm')
        patlama(L, 'SIKIŞTI!', 760, 1240, s - d * .74, 92)
    elif i == 7:
        q = B(.1, .3); L.ciz(lambda c: panel(c, 60, 80, 960, 130, q, YES)); L.yazi('İKİNCİ KOL' if u < .55 else 'HEP DÜMDÜZ', 540, 147, 92, YES, q, 900, 'mm')
        if u > .30: etiket(L, N('mafsal'), 640, 1310, 'Orta mafsal', '', B(d * .32), MAVI, 48)
        if u > .55:
            y = a['camu'][1]; q = B(d * .55, .3); L.ciz(lambda c: (c.set_source_rgba(*YES, .95 * q), c.set_line_width(7), c.set_dash([26, 16]), c.move_to(60, y - 12), c.line_to(1020, y - 12), c.stroke(), c.set_dash([])))
    elif i == 8:
        if u < .40: L.ciz(lambda c: [ok_(c, x, 330 + 30 * math.sin(s * 9), 100, KIR, B(.25, .2)) for x in (90, 990)]); q = B(.5, .3); L.ciz(lambda c: panel(c, 210, 80, 660, 130, q, SARI)); L.yazi('İNMİYOR', 540, 147, 96, SARI, q, 900, 'mm')
        else:
            q = B(d * .44, .3); L.ciz(lambda c: panel(c, 60, 80, 960, 130, q, YES)); L.yazi('vida  →  dişli', 110, 147, 72, YES, q); L.yazi('✓' if False else 'DÖNER', 970, 147, 60, YES, q, 900, 'rm')
            q2 = B(d * .68, .3); L.ciz(lambda c: panel(c, 60, 1300, 960, 130, q2, KIR)); L.yazi('dişli  →  vida', 110, 1367, 72, KIR, q2); L.yazi('KİLİT', 970, 1367, 68, KIR, q2, 900, 'rm')
    elif i == 9:
        if .31 < u < .60: patlama(L, 'DUR!', 300, 330, s - d * .31, 110)
        if u < .30: etiket(L, N('top'), 60, 130, 'Araya bir şey girerse', '', B(.2), SARI, 46)
        q = B(d * KZ['yuz'], .3); L.ciz(lambda c: panel(c, 60, 80, 960, 150, q, SARI)); L.yazi('SINIR 100 N', 540, 157, 112, SARI, q, 900, 'mm'); q2 = B(d * KZ['on'], .3); L.ciz(lambda c: panel(c, 60, 1290, 960, 140, q2, YES)); L.yazi('≈ 10 kg’lık kuvvet', 540, 1361, 84, YES, q2, 900, 'mm')
    elif i == 10: etiket(L, N('pmaf'), 60, 1300, 'Aynı makas', 'ortadan mafsallı', B(d * .35), MAVI, 52)
    elif i == 11:
        q = B(.1, .3); L.ciz(lambda c: panel(c, 60, 80, 960, 130, q, KIR)); L.yazi('ÖNCE CAMA BAK', 540, 146, 92, KIR, q, 900, 'mm'); q = B(d * .55, .3); L.ciz(lambda c: panel(c, 60, 1300, 960, 120, q, KIR)); L.yazi('KOL · PARMAK SIKIŞIR', 540, 1361, 72, SARI, q, 900, 'mm')
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
KZ = dict(K00soru=.62, motor=.04, disli=.24, kol=.435, ray=.66, yuz=.46, on=.67)
