"""Hidrolik kriko · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py bu dosyayı kendi içinde çalıştırır."""
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .5 * D[2]
    if i == 2:
        if h - .75 <= s < h: return tara(im, (s - h + .75) / .55, t)
        if h <= s < h + .8: return tara(im, (s - h - .2) / .6, t, True)
    elif i == 3:
        im = ara(im, 'mavikopya', f, s, .95, 1.6, 'yan')
        if s > d - .32: return tara(im, (s - d + .32) / .25, t)
    elif i == 4:
        if s < .42: return tara(im, (s - .05) / .37, t, True)
        return ara(im, 'suluboya', f, s, 1.0, 1.7, 'capraz', d - .75, d - .15)
    elif i == 5: return ara(im, 'neon', f, s, .9, 1.6, 'daire', d - .7, d - .1, 'daire', tuple(a['b1'] if s < 3 else a['b2']))
    elif i == 6: return ara(im, 'hologram', f, s, .10, .65, 'dik', d * .50, d * .50 + .6, 'daire', tuple(a['yagram']))
    elif i == 7: return ara(im, 'piksel', f, s, .95, 1.45, 'piksel', d - .55, d - .1)
    elif i == 8: return ara(im, 'tahta', f, s, .30, .95, 'capraz')
    elif i == 9: return ara(im, 'sessizfilm', f, s, -2, -1, 'yan', d * .50, d * .50 + .7, 'daire', (540, 700))
    elif i == 10: return ara(im, 'kagit', f, s, d * .30, d * .30 + .65, 'yan')
    elif i == 11: c = d * .245; return ara(im, 'roman', f, s, c + .06, c + .07, 'yan', c + .95, c + 1.25, 'capraz')
    elif i == 12:
        n = int(s / MS)
        if n < len(MONTAJ): return stil(MONTAJ[n], im, f)
        if s > d - .55: return tara(im, (s - d + .55) / .5, t)
    return im
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; cik = 1 - cl((s - d + .18) / .15)
    if i == 0:
        q = eo(d * .5, d * .5 + .3, s) * cik
        L.ciz(lambda c: (panel(c, 60, 62, F(46).getlength('HİDROLİK KRİKO') + 48, 76, q, SARI), None)); L.yazi('HİDROLİK KRİKO', 84, 100, 46, SARI, q)
    elif i == 1:
        t = N('tut'); t = (min(t[0], 1010), t[1]); L.ciz(lambda c: Z.yumurta(c, t[0], t[1], 830 - .12 * max(0, 760 - t[1]) + (0 if t[1] > 760 else 14 * math.sin(s * 8)), min(1260, t[1] + 500), 470, s)); etiket(L, (t[0] - 4, t[1] - 18), 400, 90, '14 kg', 'elinin uyguladığı kuvvet', bas(u, s, 1.5), b=70)
        q = bas(u, s, 1.8)
        if q > 0:
            y = t[1] - 74 + 16 * math.sin(s * 9)
            L.ciz(lambda c: (c.set_source_rgba(*SARI, q), c.move_to(t[0] - 40, y - 30), c.line_to(t[0], y + 22), c.line_to(t[0] + 40, y - 30), c.set_line_width(14), c.set_line_cap(1), c.set_line_join(1), c.stroke()))
        etiket(L, (max(26, a['ram'][0]), a['ram'][1]), 60, 90, '2.000 kg', 'yük', bas(u, s, .25), KIR, 56)
    elif i == 3:
        etiket(L, N('ppiston'), 700, a['ppiston'][1] - 300, 'Küçük piston', 'Ø 10 mm', bas(u, s, .15) * cik)
        etiket(L, N('ram'), 60, a['ram'][1] - 190, 'Büyük piston', 'Ø 30 mm', bas(u, s, 1.25) * cik)
        etiket(L, N('b1'), 745, a['b1'][1] - 20, 'İki çelik bilye', 'tek yönlü valf', bas(u, s, 2.35) * cik, b=40)
        etiket(L, N('hazne'), 60, a['hazne'][1] + 260, 'Yağ haznesi', '', bas(u, s, 3.4) * cik)
    elif i == 4:
        etiket(L, N('yag'), 60, 130, 'Yağ haznesi', '', bas(u, s, 3.0) * cik) if 0 < a['yag'][0] < W else None
        etiket(L, N('ppalt'), 640, 560 if False else a['ppalt'][1] - 470, 'Emiyor', 'küçük piston yukarı', bas(u, s, .7) * cik)
        ac = k['b1'] > .5; etiket(L, N('b1'), 250, a['b1'][1] + 58, '1. bilye ' + ('AÇIK' if ac else 'KAPALI'), '', bas(u, s, 1.6) * cik, YES if ac else KIR, 36)
    elif i == 5:
        etiket(L, N('b1'), 640, a['b1'][1] - 230, '1. bilye KAPALI', '', bas(u, s, .5) * cik, KIR, 36)
        ac = k['b2'] > .5; etiket(L, N('b2'), 330, a['b2'][1] + 105, '2. bilye ' + ('AÇIK' if ac else 'KAPALI'), '', bas(u, s, 1.9) * cik, YES if ac else KIR, 38)
    elif i == 6:
        q = eo(0, .4, s) * cik; P = k['P'] * 278
        def g(c):
            panel(c, 50, 1196, 980, 262, q); cx, cy, r = 190, 1327, 108; c.set_line_width(20); c.set_line_cap(1)
            c.set_source_rgba(.25, .30, .38, q); c.arc(cx, cy, r, .75 * math.pi, 2.25 * math.pi); c.stroke()
            e = .75 * math.pi + 1.5 * math.pi * P / 350; c.set_source_rgba(*(SARI if P < 150 else KIR), q); c.arc(cx, cy, r, .75 * math.pi, e + .001); c.stroke()
            c.set_line_width(8); c.set_source_rgba(1, 1, 1, q); j = .015 * math.sin(s * 60) * (P > 200); c.move_to(cx, cy); c.line_to(cx + 80 * math.cos(e + j), cy + 80 * math.sin(e + j)); c.stroke(); c.arc(cx, cy, 13, 0, 7); c.fill()
            z = eo(d * .55, d * .55 + 1.1, s)
            c.set_source_rgba(*SARI, q * bas(u, s, d * .5)); rr(c, 660, 1400 - 4, 6 + .8, 22, 3); c.fill()
            if z > 0: c.set_source_rgba(*KIR, q); rr(c, 660, 1352, 8 + 330 * z, 22, 8); c.fill()
        L.ciz(g); L.yazi(f'{P:.0f}', 330, 1300, 120, KIR if P > 150 else BEY, q); L.yazi('bar', 336, 1400, 46, (.75, .8, .88), q, 700)
        z = bas(u, s, d * .5); L.yazi('×120', 660, 1262, 92, SARI, z * cik); L.yazi('lastik basıncının', 660, 1326, 30, BEY, z * cik, 700); L.yazi('lastik: 2,3 bar', 690, 1408, 28, SARI, z * cik, 700)
    elif i == 7:
        q = eo(0, .35, s) * cik; z = eo(1.5, 3.3, s); n = z * 9
        def g(c):
            panel(c, 50, 1180, 980, 280, q); c.set_source_rgba(*SARI, q); c.arc(150, 1310, 38, 0, 7); c.fill()
            c.set_source_rgba(*KIR, .30 * q); c.arc(395, 1310, 114, 0, 7); c.fill_preserve(); c.set_source_rgba(*KIR, q); c.set_line_width(5); c.stroke()
            for j in range(9):   # 9 küçük daire = aynı alan
                m = cl(n - j); 
                if m <= 0: continue
                an = j * 2 * math.pi / 8; r_ = 0 if j == 8 else 76
                c.set_source_rgba(*SARI, .92 * q * m); c.arc(395 + r_ * math.cos(an), 1310 + r_ * math.sin(an), 29.0 * m if j < 8 else 38 * m, 0, 7); c.fill()
        L.ciz(g); L.yazi('10 mm', 150, 1436, 28, SARI, q, 700, 'mm'); L.yazi('30 mm', 395, 1440, 28, BEY, q, 700, 'mm')
        L.yazi('ALAN', 560, 1246, 34, BEY, q, 700); L.yazi(f'×{max(1, int(n + .01))}', 560, 1310, 84, SARI, q)
        z2 = bas(u, s, d * .66); L.yazi('KUVVET', 790, 1246, 34, BEY, z2 * cik, 700); L.yazi('×9', 790, 1310, 84, KIR, z2 * cik); L.yazi('222 kg → 2.000 kg', 560, 1400, 42, BEY, z2 * cik)
    elif i == 8:
        t = N('tut'); L.ciz(lambda c: Z.yumurta(c, t[0], t[1], t[0] - 150, min(1330, t[1] + 430), 400, s, s > .72))
        q = eo(0, .35, s) * cik; L.ciz(lambda c: panel(c, 90, 520, 900, 190, q, SARI)); y = 615
        for t_, x, c_, w_ in (('9', 190, KIR, .3), ('×', 300, BEY, .5), ('16', 430, SARI, .8), ('=', 580, BEY, d * .55), ('144', 790, YES, d * .58)): L.yazi(t_, x, y - 10, 104, c_, bas(u, s, w_, .25) * cik, 900, 'mm')
        L.yazi('piston', 190, y + 66, 28, KIR, bas(u, s, .3) * cik, 700, 'mm'); L.yazi('kol', 430, y + 66, 28, SARI, bas(u, s, .8) * cik, 700, 'mm'); L.yazi('kat kuvvet', 790, y + 66, 28, YES, bas(u, s, d * .58) * cik, 700, 'mm')
        etiket(L, ((a['tut'][0] * .55 + a['pim'][0] * .45), (a['tut'][1] * .55 + a['pim'][1] * .45)), 60, 1360, 'Kol 40 cm', 'pompa kolu 2,5 cm', bas(u, s, .8) * cik, b=38)
    elif i == 9:
        p = 1 - k['p']; el = p * 30; yk = p * 2.2; q = eo(0, .35, s) * cik
        def g(c):
            panel(c, 50, 1180, 980, 270, q)
            for y_, c_, o in ((1262, SARI, p), (1382, KIR, p * 2.2 / 300)):
                c.set_source_rgba(.25, .3, .38, q); rr(c, 90, y_, 580, 34, 17); c.fill(); c.set_source_rgba(*c_, q); rr(c, 90, y_, max(8, 580 * o), 34, min(17, max(4, 290 * o))); c.fill()
        L.ciz(g); L.yazi('ELİN İNER', 90, 1230, 32, SARI, q); L.yazi(f'{el:.0f} cm', 990, 1262, 66, SARI, q, 900, 'rm'); L.yazi('YÜK KALKAR', 90, 1350, 32, KIR, q); L.yazi(f'{tr(yk)} mm', 990, 1384, 66, KIR, q, 900, 'rm')
    elif i == 10:
        etiket(L, (max(40, a['vidauc'][0]), a['vidauc'][1]), 40, a['vidauc'][1] - 150, 'Vida ' + ('GEVŞEK' if k['v'] > .4 else 'SIKILI'), '', bas(u, s, .25) * cik, YES if k['v'] > .4 else SARI)
        etiket(L, N('yagram'), 640, a['yagram'][1] - 330, 'Yük iner', '', bas(u, s, d * .55) * cik, b=44)
    elif i == 11:
        z = s - d * .245
        if u < .46:
            etiket(L, N('kapust'), 600, a['kapust'][1] + 40, 'Conta kaçırdı', 'basınç bir anda düşer', bas(u, s, .7), KIR, 42)
            if .04 < z < 1.0:
                b = eo(.04, .22, z) * (1 + .04 * math.sin(z * 50))
                def pat(c):
                    for o, col in ((1.10, (.05, .05, .07)), (1., (1, .82, .12)), (.80, (1, .30, .12))):
                        for j in range(28):
                            r_ = (300 if j % 2 else 205 + 30 * math.sin(j * 5)) * b * o; w_ = j * math.pi / 14; (c.move_to if j == 0 else c.line_to)(720 + r_ * 1.1 * math.cos(w_), 420 + r_ * .8 * math.sin(w_))
                        c.close_path(); c.set_source_rgba(*col, 1); c.fill()
                L.ciz(pat); L.yazi('GÜM!', 720, 420, max(10, int(130 * b)), BEY, 1, 900, 'mm', 10)
            if z > 0:
                g = max(0, 1 - z / 1.1) * (.6 + .4 * math.sin(z * 30)); L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, g) * .9), c.set_line_width(56), c.rectangle(0, 0, W, H), c.stroke()))
        else:
            v = (s - .72 * d) / .5; x = min(max(a['sehpa'][0], 80), 1000); etiket(L, (x, a['sehpa'][1]), 560, 110, 'Sehpa koy', 'yükü kriko değil, sehpa taşısın', cl(v), YES, 52)
    elif i == 12:
        q = cl((s - 1.55) / 1.9)
        if q > 0: L.ciz(lambda c: Z.fourier(c, q * q * (3 - 2 * q), 540, 310, .86))
