"""Bisiklet vitesi · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
MAVI = (.30, .72, 1); TURK_ = (1, .50, .18)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'kagit', f, s, .75, 1.35, 'capraz')
    elif i == 6: return ara(im, 'roman', f, s, d * .62, d * .62 + .5, 'capraz')
    elif i == 7: return ara(im, 'tahta', f, s, .7, 1.3, 'yan')
    elif i == 8: return ara(im, 'ukiyoe', f, s, .6, 1.2, 'yan')
    elif i == 9: return ara(im, 'sessizfilm', f, s, .4, 1.0, 'daire')
    elif i == 10: return stil('sessizfilm', im, f)
    elif i == 12: return montaj(im, f, s, d)
    return im
def damga(L, yz, renk, q, y=80, b=92, h=130):
    b = int(min(b, b * 880 / F(b).getlength(yz)))
    if q > 0: L.ciz(lambda c: panel(c, 60, y, 960, h, q, renk)); L.yazi(yz, 540, y + h / 2 + 2, b, renk, q, 900, 'mm')
def ok2(c, x0, y0, x1, y1, w, r, a=1):
    n = math.hypot(x1 - x0, y1 - y0) + 1e-6; tx, ty = (x1 - x0) / n, (y1 - y0) / n; c.set_source_rgba(*r, a); c.set_line_width(w); c.set_line_cap(1); c.move_to(x0, y0); c.line_to(x1 - tx * w * 1.6, y1 - ty * w * 1.6); c.stroke()
    bx, by = x1 - tx * w * 2.4, y1 - ty * w * 2.4; c.move_to(x1, y1); c.line_to(bx - ty * w * 1.7, by + tx * w * 1.7); c.line_to(bx + ty * w * 1.7, by - tx * w * 1.7); c.close_path(); c.fill()
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda n: d * KZ[n]
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('BİSİKLET VİTESİ') + 56, 96, cik, SARI)); L.yazi('BİSİKLET VİTESİ', 88, 119, 58, SARI, cik)
        if .46 * d < s < .46 * d + 1: patlama(L, 'TIK!', 790, 420, s - .46 * d, 120)
        if s > Q('kim'): L.yazi('KİM İTTİ?', 540, 1330, 130, SARI, B(Q('kim'), .3), 900, 'mm', 10)
    elif i == 1:
        etiket(L, N('kol'), 60, 1290, 'Vites kolu', 'zincire dokunmaz', B(.2, .4), SARI, 54); etiket(L, N('gtel'), 560, 330, 'Çelik tel', 'işi o taşır', B(Q('tel')), TURK_, 54)
        if u > .64: x, y = a['bnc']; L.ciz(lambda c: ok2(c, x + 150, y + 90, x - 10, y + 90, 18, SARI, B(d * .66, .2)))
    elif i == 3:
        etiket(L, N('buyuk'), 40, 330, 'Dişliler', '', B(Q('dis')), SARI, 50); etiket(L, N('govde'), 40, 1290, 'Hareketli gövde', '', B(Q('gov')), TURK_, 50); etiket(L, N('alt'), 640, 1290, 'İki makara', '', B(Q('mak')), MAVI, 50); etiket(L, N('yay'), 700, 330, 'Yay', '', B(Q('yay')), YES, 50)
    elif i == 4:
        etiket(L, N('tel'), 560, 150, 'Tel çekilir', '', B(d * .06), SARI, 52); etiket(L, N('ust'), 40, 1290, 'Makaralar', 'gövdeyle gider', B(Q('makg')), MAVI, 52)
        q = B(d * .24, .3); x, y = a['govde']; L.ciz(lambda c: ok2(c, x - 40, y - 150, x - 300 - 24 * math.sin(s * 7), y - 150, 24, KIR, q)) if q > 0 else None
        if q > 0: L.yazi('İÇERİ', max(60, x - 330), y - 215, 60, KIR, q, 900, 'lm', 8)
    elif i == 5:
        etiket(L, N('ust'), 560, 1310, 'Üst makara', 'zinciri yana iter', B(.25), SARI, 50)
        if s > Q('tir'): damga(L, 'ZİNCİR TIRMANIR', YES, B(Q('tir'), .3), 90, 90)
    elif i == 6:
        if s < .30 * d: damga(L, 'TEL BIRAKILDI', SARI, cl((s - .15) / .3), 90, 92)
        elif s > .34 * d: etiket(L, N('yay'), 40, 1300, 'Yay', 'gövdeyi geri çeker', B(.35 * d), YES, 54)
        if .62 * d < s < .62 * d + 1: patlama(L, 'TAK!', 800, 330, s - .62 * d, 120)
    elif i == 7:
        etiket(L, N('alt'), 640, 1295, 'Alt makara', 'geriye çeker', B(Q('altm')), MAVI, 54); q = B(Q('altm') + .2, .3); x, y = a['alta']
        if q > 0: L.ciz(lambda c: ok2(c, x - 60, y, x - 230 - 22 * math.sin(s * 7), y, 22, MAVI, q))
        damga(L, 'HEP GERGİN' if s > Q('ger') else 'İŞTE SIR', YES if s > Q('ger') else SARI, B(.15 if s < Q('ger') else Q('ger'), .3), 90, 104)
    elif i == 8:
        if u < .55: damga(L, 'BÜYÜK DİŞLİ', TURK_, cl(s / .3), 80, 100); damga(L, 'YOKUŞ · KOLAY PEDAL', BEY, B(Q('kolay'), .3), 225, 76)
        else:
            z = s - d * .55; damga(L, 'KÜÇÜK DİŞLİ', YES, cl(z / .3) * cik, 80, 100); damga(L, 'HIZ · ZOR PEDAL', BEY, cl((z - .9) / .3) * cik, 225, 80); L.ciz(lambda c: [(c.set_source_rgba(1, 1, 1, .75), c.set_line_width(6), c.move_to((n * 337 - t * 2600) % 1500 - 300, 420 + n * 97), c.line_to((n * 337 - t * 2600) % 1500 - 60, 420 + n * 97), c.stroke()) for n in range(8)])
    elif i == 9:
        damga(L, 'FRANSA BİSİKLET TURU', SARI, B(.2, .3), 80, 78); q = B(Q('yil'), .25)
        if q > 0: L.yazi('1937', 540, 350, int(230 * (1 + .25 * (1 - q))), SARI, q, 900, 'mm', 12)
    elif i == 10: damga(L, '1937’DEN ÖNCE', SARI, cl(s / .3) * cik, 80, 92); damga(L, 'SÖK · ÇEVİR · TAK', BEY, B(Q('sok'), .3), 225, 90)
    elif i == 11:
        if u < .58:
            damga(L, 'PARMAĞINI YAKLAŞTIRMA', KIR, B(.1, .3), 80, 72); x, y = a['elu']; q = B(d * .22, .25)
            if q > 0: L.ciz(lambda c: (c.set_source_rgba(*KIR, q), c.set_line_width(30), c.set_line_cap(1), c.new_sub_path(), c.arc(x, y, 150, 0, 7), c.stroke(), c.move_to(x - 104, y - 104), c.line_to(x + 104, y + 104), c.stroke()))
        else: damga(L, 'PEDAL DÖNERKEN DEĞİŞTİR', YES, cl((s - .58 * d) / .3) * cik, 80, 72)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
KZ = dict(kim=.80, tel=.70, dis=.10, gov=.36, mak=.60, yay=.84, makg=.58, tir=.72, altm=.26, ger=.52, kolay=.32, yil=.50, sok=.62)
