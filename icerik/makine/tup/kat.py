"""Yangın tüpü · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır. Etiket anları alt.json'daki kelimelerden bulunur: KE(bölüm, 'kelime başı')."""
MAVI = (.30, .78, 1); TURC = (1, .55, .12); TRK = (.20, .85, .82); KREM = (1, .86, .50)
def KE(i, b, n=0, ek=0.):
    """i. bölümde b ile başlayan n. kelimenin bölüm içi zamanı (sn)"""
    z = [w['a'] - T0[i] for g in ALTY for w in g['w'] if T0[i] - .02 <= w['a'] < T0[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]
    if len(z) <= n: print('NOT: kelime yok', i, b); return .5 * D[i]
    return float(z[n]) + ek
def damga(L, yz, renk, q, y=80, b=92, h=130):
    b = int(min(b, b * 880 / F(b).getlength(yz)))
    if q > 0: L.ciz(lambda c: panel(c, 60, y, 960, h, q, renk)); L.yazi(yz, 540, y + h / 2 + 2, b, renk, q, 900, 'mm')
def ok2(c, x0, y0, x1, y1, w, r, a=1):
    n = math.hypot(x1 - x0, y1 - y0) + 1e-6; tx, ty = (x1 - x0) / n, (y1 - y0) / n; c.set_source_rgba(*r, a); c.set_line_width(w); c.set_line_cap(1); c.move_to(x0, y0); c.line_to(x1 - tx * w * 1.6, y1 - ty * w * 1.6); c.stroke()
    bx, by = x1 - tx * w * 2.4, y1 - ty * w * 2.4; c.move_to(x1, y1); c.line_to(bx - ty * w * 1.7, by + tx * w * 1.7); c.line_to(bx + ty * w * 1.7, by - tx * w * 1.7); c.close_path(); c.fill()
def donok(c, x, y, r, w, renk, a, bas, uzun=4.9):
    """dönen yay ok (bas: başlangıç açısı)"""
    c.set_source_rgba(*renk, a); c.set_line_width(w); c.set_line_cap(1); c.new_sub_path(); c.arc(x, y, r, bas, bas + uzun); c.stroke(); e = bas + uzun; px, py = x + r * math.cos(e), y + r * math.sin(e); tx, ty = -math.sin(e), math.cos(e); nx, ny = math.cos(e), math.sin(e)
    c.move_to(px + tx * w * 2, py + ty * w * 2); c.line_to(px + nx * w * 1.6, py + ny * w * 1.6); c.line_to(px - nx * w * 1.6, py - ny * w * 1.6); c.close_path(); c.fill()
def carpi(c, x, y, r, q, w=30): c.set_source_rgba(*KIR, q); c.set_line_width(w); c.set_line_cap(1); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke(); c.move_to(x - r * .69, y - r * .69); c.line_to(x + r * .69, y + r * .69); c.stroke()
def tamam(c, x, y, r, q, w=30): c.set_source_rgba(*YES, q); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke(); c.move_to(x - r * .5, y); c.line_to(x - r * .12, y + r * .42); c.line_to(x + r * .55, y - r * .42); c.stroke()
def sayac(L, yz, alt, renk, q, y=70, b=140, h=250):
    if q > 0: b = int(min(b, b * 880 / F(b).getlength(yz))); L.ciz(lambda c: panel(c, 60, y, 960, h, q, renk)); L.yazi(yz, 540, y + h * .40, b, renk, q, 900, 'mm'); L.yazi(alt, 540, y + h * .81, int(min(46, 46 * 880 / F(46, 700).getlength(alt))), BEY, q, 700, 'mm')
def nk(x): return f'{int(round(x)):,}'.replace(',', '.')
def ok_asagi(L, xs, y0, y1, q, renk, t):
    if q > 0: L.ciz(lambda c: [ok2(c, x, y0 + 14 * math.sin(t * 7), x, y1 + 14 * math.sin(t * 7), 17, renk, q) for x in xs])
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'kagit', f, s, .7, 1.3, 'capraz', .55 * d, .55 * d + .5, 'daire', tuple(a['pim']))
    elif i == 6: return ara(im, 'suluboya', f, s, .55 * d, .55 * d + .6, 'yan')
    elif i == 8: g = KE(8, 'ama') + .35; return ara(im, 'tahta', f, s, g, g + .6, 'yan')
    elif i == 9: g = KE(9, '6', 1); return ara(im, 'piksel', f, s, g + .05, g + .55, 'piksel')
    elif i == 11: g = KE(11, 'yangın'); return ara(im, 'roman', f, s, g, g + .5, 'capraz')
    elif i == 12: return montaj(im, f, s, d)
    return im
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda b, n=0: KE(i, b, n)
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('YANGIN TÜPÜ') + 56, 96, cik, SARI)); L.yazi('YANGIN TÜPÜ', 88, 119, 58, SARI, cik)
        z = Q('hiçbir') if any(w['t'].lower().startswith('hiçbir') for g in ALTY for w in g['w'] if g['a'] < D[0]) else .3 * d
        if z < s < z + 1: patlama(L, 'TIK?', 760, 420, s - z, 130)
        etiket(L, N('pim0'), 60, 1290, 'Pim yerinde!', '', B(Q('pimi') - .1), SARI, 60)
    elif i == 1:
        g = Q('aslında'); q = B(.15, .3) * (s < g - .1); damga(L, 'İÇİNDE SU MU VAR?', BEY, q, 80, 92); etiket(L, N('su'), 60, 1180, 'Su', '', B(.5) * (s < g), MAVI, 60); x = B(g, .25)
        if x > 0: L.ciz(lambda c: carpi(c, *N('su'), 120, x, 24))
        damga(L, 'HAYIR, KURU TOZ!', YES, B(Q('un'), .3), 80, 96); etiket(L, N('tozy'), 620, 1180, 'Toz', '', B(Q('un')), KREM, 60)
    elif i == 3:
        etiket(L, N('toz'), 40, 1290, 'Toz', '', B(Q('toz')), KREM, 54); etiket(L, N('gaz'), 40, 400, 'Azot gazı', '', B(Q('üstte')), MAVI, 54); etiket(L, N('boru'), 560, 1290, 'Boru', '', B(Q('ortada')), BEY, 54); etiket(L, N('kapak'), 640, 330, 'Yaylı kapak', '', B(Q('tepede')), TRK, 54)
    elif i == 4:
        etiket(L, N('pim'), 60, 1290, 'Pim', '', B(.15), SARI, 60); g = Q('o') if False else Q('kol', 1) if len([1 for g_ in ALTY for w in g_['w'] if T0[4] <= w['a'] < T0[5] and w['t'].lower().startswith('kol')]) > 1 else .5 * d
        damga(L, 'KOL İNEMEZ', KIR, B(g, .25), 80, 110); etiket(L, N('kapak'), 560, 1290, 'Kapak kapalı', '', B(Q('kapak')), TRK, 54)
    elif i == 5:
        damga(L, 'PİMİ ÇEK', SARI, B(Q('pimi'), .25) * (s < Q('sıkınca') - .1), 80, 110); damga(L, 'KOLU SIK', TURC, B(Q('sıkınca') - .05, .25) * (s < Q('açılır') - .1), 80, 110); damga(L, 'YOL AÇILDI!', YES, B(Q('açılır') - .05, .25), 80, 110)
        etiket(L, N('mil'), 60, 340, 'Çubuk', '', B(Q('ince')) * (s < Q('açılır') + .2), BEY, 54); etiket(L, N('kapak'), 60, 1290, 'Kapak', '', B(Q('kapak')), TRK, 54)
    elif i == 6:
        x, y = N('seviye'); g = B(Q('gaz') if s >= 0 else 0, .4) * (s < .55 * d); ok_asagi(L, (x - 130, x + 130), y - 210, y - 50, g, MAVI, t); damga(L, 'GAZ TOZU İTER', MAVI, B(Q('gaz'), .3) * (s < Q('borunun') - .1), 80, 100); damga(L, 'TOZ YUKARI ÇIKAR', KREM, B(Q('borunun'), .3), 80, 92); etiket(L, N('dip'), 60, 1300, 'Dipten girer', '', B(Q('dibinden')), KREM, 54)
    elif i == 7:
        g1, g2, g3 = Q('örter') - .3, Q('zincirini') if any(w['t'].lower().startswith('zincirini') for g_ in ALTY for w in g_['w'] if T0[7] <= w['a'] < T0[8]) else Q('keser') - .2, Q('söner') - .1
        damga(L, 'ÜSTÜNÜ ÖRTER', KREM, B(g1, .3) * (s < g2 - .1), 80, 100); damga(L, 'ALEVİ KESER', TURC, B(g2, .3) * (s < g3 - .05), 80, 104)
        damga(L, 'SÖNDÜ!', YES, B(g3, .25), 80, 118)
    elif i == 8:
        g = Q('ama'); etiket(L, N('yay'), 60, 1290, 'Yay geri iter', '', B(Q('yay')) * (s < g), YES, 54); damga(L, 'KAPAK KAPANDI', TRK, B(Q('kapağı'), .3) * (s < g), 80, 96); damga(L, 'BİR KEZ BİLE KULLANILSA', BEY, B(Q('bir'), .3), 80, 76); damga(L, 'SERVİSE GİTMELİ', SARI, B(Q('servise') - .1, .3), 225, 92, 120)
    elif i == 9:
        g = Q('6', 1); q = B(.2, .3) * (s < g - .05)
        if q > 0:
            v = eo(0, 1, cl((s - .2) / 1.4))
            def fn(c):
                panel(c, 60, 70, 960, 260, q, MAVI)
                for y_, w_, r in ((110, 500 * v, MAVI), (220, 500 * v * 2.4 / 15, TURC)): rr(c, 300, y_, max(44, w_), 66, 20); c.set_source_rgba(*r, q); c.fill()
            L.ciz(fn); L.yazi('TÜP', 95, 143, 56, MAVI, q); L.yazi('LASTİK', 95, 253, 50, TURC, q); L.yazi('15 bar', 850, 143, 46, BEY, q); L.yazi('2,4 bar', 470, 253, 46, BEY, q)
        p = cl((u - g / d) / (.97 - g / d)); sayac(L, f'{int(round(15 * p))} saniye', '6 kiloluk tüp boşalıyor', KREM, B(g - .05, .3), 70, 140)
    elif i == 10:
        g = Q('iğne'); damga(L, 'GÖSTERGEYE BAK', BEY, B(.3, .3) * (s < g - .05), 80, 92); damga(L, 'YEŞİL: HAZIR', YES, B(g, .3) * (s < Q('kırmızıdaysa')), 80, 104); damga(L, 'KIRMIZI: SERVİS', KIR, B(Q('kırmızıdaysa'), .3), 80, 100)
    elif i == 11:
        g = Q('dibine'); h = Q('yangın'); x, y = N('tepe'); q = B(Q('alevin') if s >= 0 else 0, .25) * (s < g - .1)
        if q > 0: L.ciz(lambda c: carpi(c, x, y, 105, q, 24))
        q2 = B(g, .25) * (s < h); x2, y2 = N('dibi')
        if q2 > 0: L.ciz(lambda c: tamam(c, x2, y2 - 30, 100, q2, 24))
        damga(L, 'ALEVİN DİBİNE SIK', YES, q2 * (s < Q('en') - .05), 80, 92); q3 = B(Q('en'), .3) * (s < h - .05); damga(L, 'EN AZ 2 METRE', SARI, q3, 80, 100)
        if q3 > 0: xa, xb, yy = N('ayak')[0], N('kova')[0], N('ayak')[1] + 70; L.ciz(lambda c: (ok2(c, (xa + xb) / 2, yy, xa, yy, 14, SARI, q3), ok2(c, (xa + xb) / 2, yy, xb, yy, 14, SARI, q3)))
        damga(L, 'BÜYÜKSE HEMEN ÇIK!', KIR, B(h, .25), 80, 88); damga(L, '112', SARI, B(h + .8, .25), 225, 120, 140)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
