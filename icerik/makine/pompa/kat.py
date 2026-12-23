"""Benzin pompası · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'neon', f, s, .85, 1.5, 'daire', d - .75, d - .15, 'daire', tuple(a['valf']))
    elif i == 5: return ara(im, 'hologram', f, s, .65, 1.3, 'dik', d - .75, d - .15)
    elif i == 6: return ara(im, 'suluboya', f, s, .65, 1.3, 'capraz', d * .8 - .45, d * .8)
    elif i == 8: return ara(im, 'riso', f, s, .5, 1.1, 'capraz')
    elif i == 9: return ara(im, 'sessizfilm', f, s, -2, -1, 'yan')
    elif i == 10: return ara(im, 'kagit', f, s, .5, 1.1, 'yan')
    elif i == 12: return montaj(im, f, s, d)
    return im
def carp(c, x, y, r, al, w=16): c.set_source_rgba(*KIR, al); c.set_line_width(w); c.set_line_cap(1); c.move_to(x - r, y - r); c.line_to(x + r, y + r); c.move_to(x + r, y - r); c.line_to(x - r, y + r); c.stroke()
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik
    if i == 0:
        ks = d * .46; L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('BENZİN TABANCASI') + 56, 96, cik, SARI)); L.yazi('BENZİN TABANCASI', 88, 119, 58, SARI, cik)
        v = 40 - 3.6 * max(0, 1 - s / ks); dur = s >= ks; L.ciz(lambda c: panel(c, 60, 1290, 960, 150, cik, KIR if dur else YES)); L.yazi('LİTRE', 110, 1366, 54, BEY, cik, 700); L.yazi(tr(v), 330, 1366, 112, SARI, cik); L.yazi('DURDU' if dur else 'doluyor', 700, 1366, 58, KIR if dur else YES, cik)
        if dur: patlama(L, 'TIK!', 720, 420, s - ks)
        if s > ks + 1.05: L.yazi('NASIL BİLDİ?', 540, 330, 118, SARI, B(ks + 1.05, .3), 900, 'mm', 10)
    elif i == 1:
        q = eo(.1, .45, s) * cik; L.ciz(lambda c: panel(c, 60, 90, 960, 150, q, KIR)); L.yazi('BİLGİSAYAR', 110, 165, 84, (.62, .68, .76), q); z = eo(.9, 1.3, s)
        if z > 0: L.ciz(lambda c: (c.set_source_rgba(*KIR, cik), c.set_line_width(14), c.set_line_cap(1), c.move_to(100, 168), c.line_to(100 + (F(84).getlength('BİLGİSAYAR') + 20) * z, 160), c.stroke()))
        L.yazi('YOK', 800, 165, 80, KIR, B(1.1, .3))
        for j, w in enumerate(('DELİK', 'ZAR', 'YAY')):
            z = B(d * (.66, .80, .89)[j], .25)
            if z > 0: L.ciz(lambda c, j=j, z=z: panel(c, 60 + 325 * j, 1290, 305, 130, z, SARI)); L.yazi(w, 212 + 325 * j, 1356, 72, SARI, z, 900, 'mm')
    elif i == 3:
        etiket(L, N('delik'), 60, 1190, 'Minik delik', '', B(.15)); etiket(L, N('boru'), 560, 1130, 'Hava borusu', '', B(d * .38)); etiket(L, N('zar'), 60, 360, 'Zar', '', B(d * .70), b=48); etiket(L, N('valf'), 640, 160, 'Ana valf', '', B(d * .82))
    elif i == 4:
        etiket(L, N('valf'), 60, 150, 'Valf açılır', '', B(.4) * (1 - cl((u - .42) / .05)), YES, 48) if u < .47 else etiket(L, N('bogaz'), 60, 1240, 'Dar boğaz', 'hız artar, basınç düşer', B(d * .52), SARI, 54)
    elif i == 5: etiket(L, N('delik'), 560, 1180, 'Hava girer', '', B(.3) * (1 - cl((u - .42) / .06)), (.45, .85, 1), 50) if u < .48 else etiket(L, N('bogaz'), 470, 1290, 'Emiş burada', '', B(d * .55), SARI, 50)
    elif i == 6:
        kt = u > .50; etiket(L, N('delik'), 60, 1290, 'DELİK KAPANDI' if kt else 'Delik açık', '', B(.25), KIR if kt else YES, 54)
        if kt: q = B(d * .68, .3); L.ciz(lambda c: panel(c, 60, 90, 960, 130, q, KIR)); L.yazi('HAVA GELMİYOR', 540, 156, 84, KIR, q, 900, 'mm')
    elif i == 7:
        kt = u > .70
        if not kt: etiket(L, N('zar'), 60, 130, 'Zar yükselir', '', B(d * .10), KIR, 50); etiket(L, N('bilye'), 560, 1250, 'Kilit bilyeleri', '', B(d * .42), SARI, 44)
        else: patlama(L, 'ÇAT!', 740, 330, s - d * .70); etiket(L, N('valf'), 560, 150, 'VALF KAPALI', '', B(d * .70 + 1.0, .3), KIR, 50) if s > d * .70 + 1.0 else None
    elif i == 8:
        etiket(L, N('kol'), 560, 1130, 'Kol boşta', 'sıksan da itmez', B(d * .50), SARI, 50); q = B(.2, .4); L.ciz(lambda c: panel(c, 210, 1310, 660, 120, q)); L.yazi('AKIŞ: 0', 540, 1370, 76, SARI, q, 900, 'mm')
    elif i == 9:
        q = B(.15, .3); L.ciz(lambda c: panel(c, 330, 70, 420, 130, q, (.9, .85, .7))); L.yazi('1939', 540, 137, 104, (1, .95, .8), q, 900, 'mm'); etiket(L, N('samandira'), 480, 300, 'Şamandıra', 'su dolunca keser', B(d * .45), (1, .92, .7), 46)
        if s > d * .78: L.yazi('!', max(90, a['samandira'][0] - 430), 560 - 20 * math.sin(s * 7), 190, SARI, B(d * .78, .2), 900, 'mm', 12)
    elif i == 10: etiket(L, N('parmak'), 60, 1290, 'Delik kapalı', '', B(d * .52), KIR, 48); etiket(L, N('yanak'), 560, 200, 'Emiş büyür', '', B(d * .74), SARI, 50)
    elif i == 11:
        q = B(.1, .3); L.ciz(lambda c: panel(c, 60, 90, 960, 130, q, KIR)); L.yazi('ÜSTÜNE DOLDURMA', 540, 156, 84, KIR, q, 900, 'mm'); etiket(L, N('agiz'), 60, 1290, 'Taşar', 'buhar filtresini bozabilir', B(d * .58), KIR, 54)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
