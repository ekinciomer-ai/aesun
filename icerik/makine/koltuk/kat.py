"""Ofis koltuğu gazlı silindiri · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'piksel', f, s, .7, 1.3, 'piksel', d - .75, d - .15, 'piksel')
    elif i == 5: return ara(im, 'neon', f, s, 1.1, 1.7, 'daire', d - .75, d - .15, 'daire', tuple(a['valf']))
    elif i == 6: return ara(im, 'suluboya', f, s, .7, 1.3, 'capraz', d - .75, d - .15)
    elif i == 9: return ara(im, 'tahta', f, s, .5, 1.1, 'capraz')
    elif i == 10: return ara(im, 'kagit', f, s, .5, 1.1, 'yan')
    elif i == 12: return montaj(im, f, s, d)
    return im
def ok_(c, x, y, b, r, a=1, yon=1):
    c.set_source_rgba(*r, a); c.set_line_width(b * .34); c.set_line_cap(1); c.set_line_join(1); c.move_to(x, y); c.line_to(x, y + yon * b * 1.5); c.move_to(x - b * .5, y + yon * b); c.line_to(x, y + yon * b * 1.5); c.line_to(x + b * .5, y + yon * b); c.stroke()
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik
    if i == 0:
        ks = d * .50; L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('OFİS KOLTUĞU') + 56, 96, cik, SARI)); L.yazi('OFİS KOLTUĞU', 88, 119, 58, SARI, cik)
        if s < ks: L.ciz(lambda c: ok_(c, 130, 640 + 50 * math.sin(s * 6), 110, SARI, B(d * .12, .2)))
        else: patlama(L, 'KLİK!', 760, 1180, s - ks, 110)
        if s > ks + 1.05: L.yazi('NASIL DURDU?', 540, 1290, 112, SARI, B(ks + 1.05, .3), 900, 'mm', 10)
    elif i == 1:
        for j, w in enumerate(('YAY', 'MOTOR')):
            q = B(.1 + j, .25); x = 60 + 490 * j; L.ciz(lambda c, q=q, x=x: panel(c, x, 90, 470, 140, q, KIR)); L.yazi(w, x + 235, 162, 80, (.62, .68, .76), q, 900, 'mm'); z = eo(.5 + j, .8 + j, s); wl = F(80).getlength(w) / 2 + 24
            if z > 0: L.ciz(lambda c, x=x, z=z, wl=wl: (c.set_source_rgba(*KIR, cik), c.set_line_width(14), c.set_line_cap(1), c.move_to(x + 235 - wl, 170), c.line_to(x + 235 - wl + 2 * wl * z, 156), c.stroke()))
        etiket(L, N('silindir'), 60, 1290, 'Sıkışmış gaz', 'bu silindirin içinde', B(d * .68), SARI, 54)
    elif i == 3:
        etiket(L, N('gaz'), 40, 560, 'Azot gazı', '', B(.15), (.45, .85, 1), 46); etiket(L, N('piston'), 700, 860, 'Piston', '', B(d * .45)); etiket(L, N('mil'), 640, 1310, 'Mil', 'tabana bağlı', B(d * .68), SARI, 46); etiket(L, N('valf'), 700, 420, 'Valf', '', B(d * .84), KIR, 46)
    elif i == 4:
        etiket(L, N('ustoda'), 40, 330, 'Üst oda', '', B(.3), (.45, .85, 1), 46); etiket(L, N('altoda'), 40, 1290, 'Alt oda', '', B(d * .25), YES, 46); etiket(L, N('valf'), 640, 160, 'VALF KAPALI', '', B(d * .52), KIR, 46)
    elif i == 5:
        if u < .44: etiket(L, N('pim'), 60, 130, 'Pim aşağı', '', B(d * .16), SARI, 50)
        else: etiket(L, N('valf'), 60, 120, 'VALF AÇIK', '', B(d * .44), YES, 48); etiket(L, N('kanal'), 640, 1310, 'İnce kanal', '', B(d * .70), SARI, 48)
    elif i in (6, 7):
        r = KIR if i == 6 else YES; y = 1 if i == 6 else -1; ko = i == 6 or u > .16
        if ko: L.ciz(lambda c: [ok_(c, x, 620 + 40 * math.sin(s * 6) - 60 * y, 110, r, B(.2 if i == 6 else d * .18, .3), y) for x in (110, 970)])
        q = B(.15, .3); L.ciz(lambda c: panel(c, 60, 80, 960, 130, q, r)); L.yazi('AĞIRLIK > GAZ' if i == 6 else 'GAZ KAZANIR', 540, 147, 88, r, q, 900, 'mm')
        if i == 7: etiket(L, N('mil'), 640, 1310, 'Mil yer kaplar', 'alttan itiş azalır', B(d * .42), SARI, 42)
    elif i == 8:
        kt = u > .32; etiket(L, N('valf'), 60, 130, 'VALF KAPANDI' if kt else 'Valf açık', '', B(.1, .3), KIR if kt else YES, 50)
        if kt: patlama(L, 'KLİK!', 780, 330, s - d * .32, 100); q = B(d * .55, .3); L.ciz(lambda c: panel(c, 210, 1310, 660, 120, q)); L.yazi('GAZ HAPSOLDU', 540, 1370, 68, SARI, q, 900, 'mm')
    elif i == 9:
        q = B(.2, .3); z = eo(.3, d * .36, s); L.ciz(lambda c: panel(c, 60, 80, 960, 160, q, SARI)); L.yazi(f'{40 * z:.0f} BAR', 540, 162, 120, SARI, q, 900, 'mm'); q2 = B(d * .68, .3)
        L.ciz(lambda c: panel(c, 60, 1290, 960, 150, q2, KIR)); L.yazi('lastik 2,3 bar', 100, 1366, 46, BEY, q2, 700); L.yazi('17 KAT', 560, 1366, 104, KIR, q2)
    elif i == 10: etiket(L, N('amor'), 560, 1290, 'Gazlı amortisör', 'kapağı o kaldırır', B(d * .45), SARI, 46)
    elif i == 11:
        q = B(.1, .3); L.ciz(lambda c: panel(c, 60, 80, 960, 130, q, KIR)); L.yazi('SÖKME · DELME · ISITMA', 540, 146, 68, KIR, q, 900, 'mm'); etiket(L, N('gaz'), 40, 1290, 'Yüksek basınç', '≈ 40 bar', B(d * .64), KIR, 54)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
