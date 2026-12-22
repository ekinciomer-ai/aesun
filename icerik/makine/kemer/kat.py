"""Emniyet kemeri · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .5 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .95, 1.6, 'yan')
    elif i == 4: return ara(im, 'riso', f, s, 1.0, 1.7, 'capraz', d - .75, d - .15)
    elif i == 5: return ara(im, 'neon', f, s, .95, 1.65, 'daire', d - .75, d - .15, 'daire', tuple(a['bilye']))
    elif i == 7: return ara(im, 'hologram', f, s, .80, 1.4, 'dik', d - .55, d - .05, 'daire', tuple(a['merk']))
    elif i == 8: return tara(im, (s - .05) / .4, t, True) if s < .45 else im
    elif i == 9: return ara(im, 'ukiyoe', f, s, .5, 1.1, 'capraz')
    elif i == 10: return ara(im, 'kagit', f, s, .5, 1.1, 'yan')
    elif i == 12: return montaj(im, f, s, d)
    return im
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik
    if i == 0:
        ks = .52 * d; q = B(.0, .25) if s < ks else 0
        if q: L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('EMNİYET KEMERİ') + 56, 96, q, SARI)); L.yazi('EMNİYET KEMERİ', 88, 119, 58, SARI, q)
        if s < ks: etiket(L, N('omuz'), 60, 230, 'YAVAŞ', 'gelir', B(.35), YES, 64)
        elif s < ks + 1.0: patlama(L, 'TAK!', 600, 330, s - ks)
        else: etiket(L, N('omuz'), 60, 230, 'KİLİTLİ', '', B(ks + .95, .3), KIR, 64)
    elif i == 1:
        q = eo(.2, .6, s) * cik; L.ciz(lambda c: (panel(c, 60, 130, 960, 150, q, KIR), None)); L.yazi('ELEKTRONİK', 110, 205, 84, (.62, .68, .76), q)
        z = eo(1.1, 1.5, s)
        if z > 0: L.ciz(lambda c: (c.set_source_rgba(*KIR, cik), c.set_line_width(14), c.set_line_cap(1), c.move_to(100, 208), c.line_to(100 + (F(84).getlength('ELEKTRONİK') + 20) * z, 200), c.stroke()))
        L.yazi('YOK', 790, 205, 80, KIR, B(1.3, .3)); etiket(L, N('makara'), 60, 1290, 'Sır bu kutuda', 'kapı direğinin dibinde', B(d * .5), SARI, 48)
    elif i == 3:
        etiket(L, N('makara'), 60, a['makara'][1] - 190, 'Makara', 'kemer buna sarılı', B(.15))
        etiket(L, N('cark'), 40, a['cark'][1] - 210, 'Dişli çark', '', B(d * .36)); etiket(L, N('bilye'), 40, min(1370, a['bilye'][1] + 130), 'Çelik bilye', '', B(d * .55))
        etiket(L, N('mandal'), 640, a['mandal'][1] + 90, 'Mandal', '', B(d * .74))
    elif i == 4:
        etiket(L, N('cark'), 60, 110, 'Serbest döner', '', B(d * .55), YES); etiket(L, N('bilye'), 90, 1240, 'Bilye yuvada', '', B(.3), SARI, 40); etiket(L, N('mandal'), 620, 1240, 'Mandal aşağıda', '', B(d * .33), SARI, 36)
    elif i == 5:
        kt = k['b'] > .85; q = B(.25, .4); x0 = 560; L.ciz(lambda c: (panel(c, 60, 90, 960, 110, q, KIR), c.set_source_rgba(*KIR, q), c.set_line_width(12), c.set_line_cap(1), c.set_line_join(1), [(c.move_to(200 - 46 * j - 20 * ((s * 2.4) % 1), 118), c.line_to(172 - 46 * j - 20 * ((s * 2.4) % 1), 145), c.line_to(200 - 46 * j - 20 * ((s * 2.4) % 1), 172), c.stroke()) for j in range(2)]))
        L.yazi('ANİ FREN', 230, 146, 64, BEY, q); L.yazi('bilye öne kayar', 620, 146, 40, SARI, q, 700)
        etiket(L, N('bilye'), 90, 1260, 'Bilye yokuşu tırmanır', '', B(d * .32), SARI, 38); etiket(L, N('uc'), 640, 1140, 'KİLİTLENDİ', '', B(d * .59, .35), KIR, 44)
    elif i == 6:
        q = eo(0, .4, s) * cik; T_ = cl((s - .9) / 3.0) if d > 4.4 else cl((s - .7) / max(1, d - 1.6)); v = 50 * (1 - T_)
        def g(c):
            panel(c, 50, 1196, 980, 262, q); cx, cy, r = 190, 1327, 108; c.set_line_width(20); c.set_line_cap(1); c.set_source_rgba(.25, .30, .38, q); c.arc(cx, cy, r, .75 * math.pi, 2.25 * math.pi); c.stroke()
            e = .75 * math.pi + 1.5 * math.pi * v / 60; c.set_source_rgba(*SARI, q); c.arc(cx, cy, r, .75 * math.pi, e + .001); c.stroke(); c.set_line_width(8); c.set_source_rgba(1, 1, 1, q); c.move_to(cx, cy); c.line_to(cx + 80 * math.cos(e), cy + 80 * math.sin(e)); c.stroke(); c.arc(cx, cy, 13, 0, 7); c.fill()
            c.set_source_rgba(.25, .30, .38, q); rr(c, 640, 1376, 340, 26, 13); c.fill(); c.set_source_rgba(*KIR, q); rr(c, 640, 1376, 26 + 314 * T_, 26, 13); c.fill()
        L.ciz(g); L.yazi(f'{v:.0f}', 330, 1296, 116, BEY, q); L.yazi('km/saat', 336, 1392, 36, (.75, .8, .88), q, 700); L.yazi(f'{tr(3 * T_)} sn', 640, 1300, 92, SARI, q)
        if 0 < T_ < 1:
            R_ = np.random.default_rng(f // 2); L.ciz(lambda c: [(c.set_source_rgba(1, 1, 1, .5 * (1 - T_)), c.set_line_width(5), c.move_to(x_, y_), c.line_to(x_ + 260 * (1 - T_) + 40, y_), c.stroke()) for x_, y_ in zip(R_.uniform(-80, 1000, 16), R_.uniform(260, 1160, 16))])
        etiket(L, N('omuz'), 700, 250, 'Kemer tutar', '', B(d * .5), YES, 48)
        q2 = B(1.2); L.ciz(lambda c: panel(c, 60, 90, 960, 110, q2, KIR)); L.yazi('KİLİT EŞİĞİ', 110, 146, 50, BEY, q2, 700); L.yazi('0,45 g', 560, 146, 76, SARI, q2); L.yazi('fren', 850, 146, 40, BEY, q2, 700)
    elif i == 7:
        etiket(L, N('savuc'), 60, 100, 'Savrulan mandal', 'hız artınca dışa açılır', B(d * .52), SARI, 44) if k['fl'] > .02 else None
        etiket(L, N('halka'), 90, 1250, 'Sabit dişli halka', '', B(.35) * (1 - cl((s - d * .47) / .2)), SARI, 38); etiket(L, N('savuc'), 640, 1250, 'KİLİT', '', B(d * .80, .35), KIR, 50) if u > .8 else None
    elif i == 8:
        p0, p5 = N('ser0'), N('ser5'); z = eo(d * .30, d * .62, s) * cik; x = min(p0[0], p5[0]) + 135; y1 = p0[1] + (p5[1] - p0[1]) * max(.02, z)
        L.ciz(lambda c: (c.set_source_rgba(*SARI, cik), c.set_line_width(8), c.move_to(x, p0[1]), c.line_to(x, y1), c.move_to(x - 28, p0[1]), c.line_to(x + 28, p0[1]), c.move_to(x - 28, y1), c.line_to(x + 28, y1), c.stroke()))
        L.yazi(f'{5 * z:.0f} cm', x + 44, (p0[1] + y1) / 2, 96, SARI, cik, 900, 'lm', 6); L.yazi('en fazla', x + 48, (p0[1] + y1) / 2 - 78, 38, BEY, B(.3, .3), 700, 'lm', 5)
    elif i == 9:
        etiket(L, N('yserit'), 620, 150, 'Kumaş şerit', '', B(.3)); q = B(d * .55, .3); z = eo(d * .5, d * .75, s)
        L.ciz(lambda c: panel(c, 60, 1290, 960, 160, q, SARI)); L.yazi('en az', 110, 1370, 44, BEY, q, 700); L.yazi(f'{1470 * z:,.0f} kg'.replace(',', '.'), 270, 1370, 104, SARI, q); L.yazi('çekme', 850, 1370, 40, BEY, q, 700)
    elif i == 10:
        g_ = k['g']; m = N('merk'); q = eo(0, .35, s) * cik; L.ciz(lambda c: panel(c, 60, 90, 960, 130, q, KIR if g_ > 25 else SARI)); L.yazi(f'EĞİM {g_:.0f}°', 100, 156, 70, BEY, q)
        L.yazi('KİLİTLİ' if k['b'] > .8 else 'serbest', 660, 156, 60, KIR if k['b'] > .8 else YES, q); etiket(L, N('bilye'), 90, 1250, 'Bilye eğimle yuvarlanır', '', B(d * .5), SARI, 38)
    elif i == 11:
        etiket(L, N('omuz'), 60, 110, 'Kazadan sonra', 'kemer ve makara değişir', B(d * .30), KIR, 56)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
