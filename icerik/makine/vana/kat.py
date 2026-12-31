"""Radyatör vanası · çizim stili çizelgesi (hibrit) ve etiketler (katman). ust.py içinde çalışır."""
MAVI = (.30, .78, 1); TURC = (1, .55, .12); MOR = (.75, .5, 1); TRK = (.20, .85, .82)
def KE(i, b, n=0, v=.5):
    """i. bölümde b ile başlayan n. kelimenin bölüm içi zamanı (sn); yoksa v oranı"""
    z = [w['a'] - T0[i] for g in ALTY for w in g['w'] if T0[i] - .02 <= w['a'] < T0[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b)]
    if len(z) <= n: print('NOT: kelime yok', i, b); return v * D[i]
    return float(z[n])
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
def okdik(c, x, y0, y1, q, renk, t):
    """aşağı/yukarı titreyen kalın ok"""
    z = 14 * math.sin(t * 7) * (1 if y1 > y0 else -1); ok2(c, x, y0 + z, x, y1 + z, 20, renk, q)
def uyari(L, s): L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
def tarama2(im, s, t):
    h = .42 * D[2]
    if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
    if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    return im
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']
    if i == 2: return tarama2(im, s, t)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: g = KE(4, 'çubuğu', 0, .7); return ara(im, 'suluboya', f, s, .6, 1.3, 'daire', g - .5, g, 'daire', tuple(a['kapsul']))
    elif i == 5: return ara(im, 'hologram', f, s, .5 * d, .5 * d + .6, 'yan')
    elif i == 7: g = KE(7, 'kapsül', 0, .3) + .33 * d; return ara(im, 'ukiyoe', f, s, g, g + .6, 'capraz')
    elif i == 8: return ara(im, 'tahta', f, s, .7, 1.35, 'yan')
    elif i == 9: g = KE(9, 'milimetrenin', 0, .4) + .24 * d; return ara(im, 'piksel', f, s, g, g + .5, 'piksel')
    elif i == 12: return montaj(im, f, s, d)
    return im
def grafik(L, q, p):
    """iki ayarın oda sıcaklığı: aynı hızla ısınır, 3 yirmi derecede durur, 5 daha geç durur"""
    if q <= 0: return
    X0, Y0, GW, GH = 190, 400, 760, 260; ty = lambda c_: Y0 - (c_ - 12) / 18 * GH; r3 = lambda x: 12 + min(8, 24 * x) if x < .30 else 19.2 + .8 * (1 - math.exp(-(x - .3) * 20)) ; r5 = lambda x: 12 + 24 * x if x < .62 else 26.88 + 1.1 * (1 - math.exp(-(x - .62) * 20))
    def fn(c):
        panel(c, 60, 70, 960, 390, q, SARI); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(1, 1, 1, .8 * q); c.set_line_width(5); c.move_to(X0, Y0 - GH - 20); c.line_to(X0, Y0); c.line_to(X0 + GW + 20, Y0); c.stroke()
        for fn_, ren, w in ((r5, TURC, 13), (r3, MAVI, 13)):
            c.set_source_rgba(*ren, q); c.set_line_width(w); n = max(2, int(120 * p))
            for j in range(n): x = p * j / (n - 1); (c.move_to if j == 0 else c.line_to)(X0 + GW * x, ty(fn_(x)) + (7 if fn_ is r3 and x < .3 else 0))
            c.stroke()
    L.ciz(fn); L.yazi('ODA', 80, 170, 38, BEY, q); L.yazi('zaman', 960, 435, 30, BEY, q, 700, 'rm'); a3, a5 = cl((p - .4) / .1) * q, cl((p - .7) / .1) * q; L.yazi('3: 20°’de durur', 520, ty(20) + 42, 42, MAVI, a3); L.yazi('5: geç durur', 690, ty(28) + 58, 42, TURC, a5); L.yazi('aynı hız', 330, ty(14.6) + 6, 40, SARI, cl((p - .2) / .1) * q)
def akis(L, q, gp, ren):
    """alttan geçen sıcak su göstergesi"""
    if q > 0: L.ciz(lambda c: (panel(c, 60, 225, 960, 120, q, ren), rr(c, 420, 255, 560, 60, 20), c.set_source_rgba(1, 1, 1, .15 * q), c.fill(), rr(c, 420, 255, max(42, 560 * gp), 60, 20), c.set_source_rgba(*TURC, q), c.fill())); L.yazi('SICAK SU', 95, 287, 56, BEY, q)
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda b, n=0, v=.5: KE(i, b, n, v)
    if i == 0:
        yz = 'RADYATÖR VANASI'; L.ciz(lambda c: panel(c, 60, 70, F(58).getlength(yz) + 56, 96, cik, SARI)); L.yazi(yz, 88, 119, 58, SARI, cik); h = Q('hayır', 0, .88)
        etiket(L, N('isr'), 40, 1290, 'Vana 5’te', '', B(Q('5', 0, .3)) * (s < h), KIR, 60)
        if 0 < s - h < 1: patlama(L, 'HAYIR!', 700, 470, s - h, 110)
    elif i == 1:
        g = Q('aslında'); q = B(.1, .3) * (s < g - .1); damga(L, 'SIRADAN BİR MUSLUK MU?', BEY, q, 80, 92); x = B(max(.5, Q('sanırsın') - .1), .25) * (s < g - .1)
        if x > 0: L.ciz(lambda c: carpi(c, 540, 145, 115, x))
        damga(L, 'SICAKLIĞI HİSSEDER', YES, B(Q('sıcaklığını', 0, .7), .3), 80, 90)
    elif i == 3:
        etiket(L, N('kapsul'), 700, 330, 'Sıvı dolu kapsül', '', B(Q('kapsül')), MAVI, 50); etiket(L, N('cubuk'), 40, 760, 'Çubuk', '', B(Q('çubuk')), BEY, 54); etiket(L, N('yay'), 700, 800, 'Yay', '', B(Q('yay')), YES, 54); etiket(L, N('tapa'), 700, 1280, 'Tapa', '', B(Q('tapa', 0, .85)), TRK, 54)
    elif i == 4:
        g, h = Q('genleşir', 0, .45), Q('çubuğu', 0, .7); damga(L, 'ODA ISINIYOR', TURC, B(.2, .3) * (s < g - .05), 80, 104); damga(L, 'SIVI BÜYÜR', KIR, B(g, .3) * (s < h - .05), 80, 112); damga(L, 'ÇUBUĞU İTER', SARI, B(h, .3), 80, 108); x, y = N('uc'); q = B(h, .3); q > 0 and L.ciz(lambda c: okdik(c, x + 210, y - 60, y + 130, q, SARI, t))
    elif i == 5:
        damga(L, 'YOL DARALIR', KIR, B(Q('yol'), .3), 80, 108, 125); akis(L, B(.2, .4), k['gp'], TURC); etiket(L, N('tapa'), 660, 1290, 'Tapa', '', B(.15) * (s < Q('yol')), TRK, 56)
    elif i == 6:
        g, h = Q('sıvı', 0, .3), Q('yay', 0, .45); damga(L, 'ODA SOĞUYOR', MAVI, B(.15, .3) * (s < h - .05), 80, 104, 125); damga(L, 'YAY GERİ İTER', YES, B(h, .3) * (s < Q('sıcak', 0, .75) - .05), 80, 100, 125); damga(L, 'SU YENİDEN AKAR', TURC, B(Q('sıcak', 0, .75), .3), 80, 96, 125); akis(L, B(.2, .4), k['gp'], TURC); etiket(L, N('yay'), 700, 1000, 'Yay', '', B(h), YES, 56)
    elif i == 7:
        g = Q('kapsül', 0, .3); h = Q('yani', 0, .6); damga(L, 'BAŞLIĞI ÇEVİR', BEY, B(.1, .3) * (s < g - .1 * d), 80, 100); etiket(L, N('sol'), 40, 1290, 'Kapsül kayar', '', B(g) * (s < h), MAVI, 56) if s > g - .09 * d else None; damga(L, 'SAYI = SICAKLIK', YES, B(h, .3), 80, 104)
        if g < s < h: x, y = N('kapsul'); L.ciz(lambda c: okdik(c, min(1000, x + 190), y + 90 * (1 if k['kd'] > 0 else -1), y - 90 * (1 if k['kd'] > 0 else -1), cik, MAVI, t))
    elif i == 8: grafik(L, B(.25, .4), cl((s - .9) / max(.5, Q('geç', 0, .85) - .6)))
    elif i == 9:
        g = Q('milimetrenin', 0, .4); e = Q('elektrik', 0, .7); q = B(.2, .35); sayac(L, '+1 °C' if s < g else '0,2 mm', 'oda ısındı' if s < g else 'çubuk yalnızca bu kadar iner', TURC if s < g else SARI, q * (s < e - .05), 70, 150); damga(L, 'ELEKTRİK YOK, PİL YOK', YES, B(e, .3), 80, 84)
        if s < e: damga(L, 'hareket büyütülerek gösterildi', BEY, B(g + .3, .3), 1290, 44, 80)
    elif i == 10:
        g = Q('sıcak', 0, .35); h = Q('erken', 0, .85); damga(L, 'ÜSTÜNÜ ÖRTME', KIR, B(.2, .3) * (s < g - .05), 80, 110); damga(L, 'SICAK HAVA BURADA KALIR', TURC, B(g, .3) * (s < h - .3), 80, 80); damga(L, 'ERKEN KAPANIR', KIR, B(h - .25, .3), 80, 104); x, y = N('bas'); q = B(g + .3, .4)
        if q > 0: L.ciz(lambda c: [okdik(c, x + dx, y + 260 + 20 * math.sin(t * 3 + dx), y + 90, .9 * q, TURC, t + dx) for dx in (-190, 0, 190)])
    elif i == 11:
        h = Q('kar', 0, .6); damga(L, 'TAM KAPATMA', KIR, B(Q('tam', 0, .4), .3) * (s < h - .05), 80, 112); damga(L, 'DONMAYA KARŞI KORUR', MAVI, B(h, .3), 80, 88); x, y = N('isr'); q = B(h + .1 * d, .3); q > 0 and L.ciz(lambda c: (c.set_source_rgba(*MAVI, q), c.set_line_width(14), c.new_sub_path(), c.arc(x, y, 120 + 8 * math.sin(t * 6), 0, 7), c.stroke())); uyari(L, s)
    elif i == 12: kapanis(L, s)
