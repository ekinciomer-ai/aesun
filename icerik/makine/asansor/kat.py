"""Asansör freni · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .5 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'neon', f, s, .75, 1.4, 'daire', d - .75, d - .15, 'daire', tuple(a['kurt']))
    elif i == 5: return ara(im, 'piksel', f, s, .2, .7, 'piksel', d * .46 + .02, d * .46 + .3, 'piksel')
    elif i == 6: return ara(im, 'suluboya', f, s, .65, 1.3, 'capraz', d - .75, d - .15)
    elif i == 8: return ara(im, 'tahta', f, s, .5, 1.1, 'capraz')
    elif i == 9: return ara(im, 'sessizfilm', f, s, -2, -1, 'yan')
    elif i == 10: return ara(im, 'riso', f, s, max(.3, d * .5 - .6), d * .5 - .02, 'daire', mer=(540, 1000))
    elif i == 12: return montaj(im, f, s, d)
    return im
def ok_(c, x, y, b, r, a=1, yon=1):
    c.set_source_rgba(*r, a); c.set_line_width(b * .34); c.set_line_cap(1); c.set_line_join(1); c.move_to(x, y); c.line_to(x, y + yon * b * 1.5); c.move_to(x - b * .5, y + yon * b); c.line_to(x, y + yon * b * 1.5); c.line_to(x + b * .5, y + yon * b); c.stroke()
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik
    if i == 0:
        ks = d * .46; q = B(0, .25) if s < ks else 0
        if q: L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('ASANSÖR') + 56, 96, q, SARI)); L.yazi('ASANSÖR', 88, 119, 58, SARI, q)
        if s > ks: patlama(L, 'ÇAT!', 330, 420, s - ks); L.ciz(lambda c: [ok_(c, 70 + 0 * j, 760 + 130 * j + 130 * ((s * 3) % 1), 60, KIR, cik * (.4 + .3 * j)) for j in range(3)])
        if s > ks + 1.0: L.yazi('DÜŞER Mİ?', 540, 1290, 100, SARI, B(ks + 1.0, .3), 900, 'mm', 10)
    elif i == 1:
        n = 0
        for j in range(5):
            z = B(d * .30 + j * .22, .2); p = N(f'h{j}'); n += z > .5
            if z > 0: L.ciz(lambda c, z=z, p=p: (c.set_source_rgba(*SARI, 1), c.arc(p[0], p[1], 30 * z, 0, 7), c.fill())); L.yazi(str(j + 1), p[0], p[1], 36, (.03, .05, .08), z, 900, 'mm')
        if n: L.yazi(f'{n} HALAT', 540, 1290, 116, SARI, cik, 900, 'mm', 10)
    elif i == 3:
        etiket(L, N('reg'), 560, 96, 'Hız regülatörü', '', B(.15), b=40); etiket(L, N('kamas'), 30, a['kamas'][1] + 190, 'Çelik kamalar', '', B(d * .42)); etiket(L, N('raya'), 660, min(1365, a['raya'][1] + 130), 'Kılavuz ray', '', B(d * .74))
    elif i == 4:
        v = 1. if u < .50 else 1 + .15 * cl((u - .50) / .28); q = B(0, .35); L.ciz(lambda c: panel(c, 60, 1290, 960, 150, q, KIR if v > 1.1 else SARI)); L.yazi('HIZ', 110, 1366, 54, BEY, q, 700); L.yazi(f'%{v * 100:.0f}', 270, 1366, 112, KIR if v > 1.1 else SARI, q); L.yazi('normal' if v < 1.02 else 'hızlanıyor!', 620, 1366, 50, BEY, q, 700)
        _k, _p = N('kurt'), N('agir'); etiket(L, min((_p, (2 * _k[0] - _p[0], 2 * _k[1] - _p[1])), key=lambda q: q[1]), 60, 90, 'Ağırlık dışa savrulur', '', B(d * .70), SARI, 44) if u > .70 else None
    elif i == 5:
        kt = u > .50; q = B(0, .35); L.ciz(lambda c: panel(c, 60, 1290, 960, 150, q, KIR)); L.yazi('SINIR', 110, 1366, 54, BEY, q, 700); L.yazi('+%15', 330, 1366, 112, KIR, q); L.yazi('KİLİTLENDİ' if kt else 'aşıldı', 650, 1366, 48, KIR if kt else BEY, q)
        etiket(L, N('cene'), 600, 1130, 'Çene halatı tutar', '', B(d * .53), YES, 42); 
        if kt: patlama(L, 'TAK!', 770, 250, s - d * .5, 110)
    elif i == 6:
        etiket(L, N('klp'), 560, a['klp'][1] + 150, 'İnce halat DURDU', '', B(.3), KIR, 40); etiket(L, N('kama'), 60, 130, 'Kamalar yukarı', '', B(d * .55), YES, 44)
        L.ciz(lambda c: ok_(c, 120, 560 + 40 * math.sin(s * 5), 80, SARI, B(.2))); L.yazi('KABİN', 40, 510, 44, SARI, B(.2), 900, 'lm', 6)
    elif i == 7:
        p = N('kama'); g_ = k['vur']
        if g_ > .02:
            R_ = np.random.default_rng(f)
            def kiv(c):
                for sx in (-1, 1):
                    x0 = N('raya')[0] + sx * 34
                    for _ in range(int(60 * g_)):
                        y0 = p[1] + R_.uniform(-190, 190); w_ = -math.pi / 2 + sx * R_.uniform(.1, 1.1); r_ = R_.uniform(40, 330) * (.4 + g_); l_ = R_.uniform(18, 70); c.set_source_rgba(1, R_.uniform(.55, .95), R_.uniform(.1, .5), 1); c.set_line_width(R_.uniform(2, 6)); c.move_to(x0 + r_ * math.cos(w_), y0 + r_ * math.sin(w_)); c.line_to(x0 + (r_ + l_) * math.cos(w_), y0 + (r_ + l_) * math.sin(w_)); c.stroke()
            L.ciz(kiv)
        z = B(d * .45, .5); rx = N('raya')[0]
        L.ciz(lambda c: [(c.save(), c.translate(rx + sx * (300 - 40 * math.sin(s * 6)), p[1]), c.rotate(sx * math.pi / 2), ok_(c, 0, 0, 90, KIR, z), c.restore()) for sx in (-1, 1)] if z > 0 else None)
        etiket(L, N('raya'), 330, 1300, 'Kama rayı sıkar', '', B(.5), YES, 46)
    elif i == 8:
        p = N('kabin'); L.ciz(lambda c: ok_(c, p[0], p[1] - 120 + 26 * math.sin(s * 5), 170, KIR, B(d * .45))); etiket(L, N('tavan'), 60, 110, 'Kabinin ağırlığı', 'freni o sıkar', B(d * .5), KIR, 48)
        q = B(.2, .4); L.ciz(lambda c: panel(c, 210, 1310, 660, 120, q)); L.yazi('ELEKTRİK: 0', 540, 1370, 68, SARI, q, 900, 'mm')
    elif i == 9:
        q = B(.15, .3); L.ciz(lambda c: panel(c, 330, 70, 420, 130, q, (.9, .85, .7))); L.yazi('1854', 540, 137, 104, (1, .95, .8), q, 900, 'mm'); ks = d * .64
        if s > ks: patlama(L, 'KES!', 810, 420, s - ks, 110)
        etiket(L, N('oyay'), 60, 260, 'Yay açılır', 'dişlere takılır', B(ks + .9), (1, .92, .7), 44)
    elif i == 10: etiket(L, N('tampon'), 60, 1290, 'Tampon', 'kuyunun dibinde', B(d * .35), SARI, 50)
    elif i == 11:
        q = B(.1, .3); L.ciz(lambda c: panel(c, 60, 90, 960, 130, q, KIR)); L.yazi('KAPIYI ZORLAMA', 540, 156, 84, KIR, q, 900, 'mm'); etiket(L, N('panel'), 560, 1290, 'ALARM', 'bas ve bekle', B(d * .62), YES, 60)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
