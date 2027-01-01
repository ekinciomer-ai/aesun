"""Marş motoru · çizim stili çizelgesi (hibrit) ve etiketler (katman). ust.py içinde çalışır."""
MAVI = (.30, .78, 1); TURC = (1, .55, .12); MOR = (.75, .5, 1); TRK = (.20, .85, .82)
def KE(i, b, n=0, v=.5):
    """i. bölümde b ile başlayan n. kelimenin bölüm içi zamanı (sn); yoksa v oranı"""
    b = (b,) if isinstance(b, str) else b
    z = [w['a'] - T0[i] for g in ALTY for w in g['w'] if T0[i] - .02 <= w['a'] < T0[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(tuple(b))]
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
def baslik(L, yz, q):
    if q > 0: L.ciz(lambda c: panel(c, 60, 70, F(58).getlength(yz) + 56, 96, q, SARI)); L.yazi(yz, 88, 119, 58, SARI, q)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']
    if i == 1: g = KE(1, ('şimdi', 'bugün'), 0, .6); return ara(im, 'sessizfilm', f, s, .15, .6, 'yan', g - .45, g - .05, 'capraz')
    elif i == 2: return tarama2(im, s, t)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: g = KE(4, ('demir', 'çubuğ'), 0, .55); return ara(im, 'suluboya', f, s, .15, .6, 'daire', g - .5, g - .05, 'daire', tuple(a['bob']))
    elif i == 7: return ara(im, 'tahta', f, s, .5 * d, .5 * d + .6, 'capraz')
    elif i == 9: return ara(im, 'piksel', f, s, .48 * d, .48 * d + .5, 'piksel')
    elif i == 11: g = KE(11, 'yoksa', 0, .7) - .03 * d; return ara(im, 'kagit', f, s, .7, 1.25, 'yan', g - .5, g - .05, 'yan')
    elif i == 12: return montaj(im, f, s, d)
    return im
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.45: cl((s - t_) / sr) * cik; Q = lambda b, n=0, v=.5: KE(i, b, n, v)
    if i == 0:
        baslik(L, 'MARŞ MOTORU', cik); g = Q('peki', 0, .6); etiket(L, N('anh'), 40, 1180, 'Anahtar', '', B(.15) * (s < .33 * d), SARI, 54); q = B(g + .15, .3); damga(L, 'İLK KİM DÖNDÜRDÜ?', BEY, q, 190, 84, 116); etiket(L, N('mrs'), 560, 1290, 'Bu küçük motor', '', B(g + .55), TURC, 50)
    elif i == 1:
        g = Q(('şimdi', 'bugün'), 0, .6); damga(L, 'DURAN MOTOR UYANAMAZ', KIR, B(.25, .3) * (s < Q('eskiden', 0, .3) - .05), 80, 80); damga(L, 'ESKİDEN: KOLLA', SARI, B(Q('eskiden', 0, .3), .3) * (s < g - .25), 80, 100); damga(L, 'BUGÜN: MARŞ MOTORU', YES, B(g, .3), 80, 86)
    elif i == 3:
        etiket(L, N('bob'), 90, 330, 'Bobin', '', B(Q('bir', 0, .15)), TURC, 54); etiket(L, N('mot'), 60, 1290, 'Elektrik motoru', '', B(Q('elektrik', 0, .35)), KIR, 50); etiket(L, N('dis'), 640, 1290, 'Küçük dişli', '', B(Q('küçük', 0, .6)), SARI, 50); etiket(L, N('kol'), 720, 330, 'İten kol', '', B(Q('kol', 0, .85)), YES, 54)
    elif i == 4:
        g = Q(('demir', 'çubuğ'), 0, .55); damga(L, 'BOBİN = MIKNATIS', TURC, B(Q('bobin', 0, .3), .3) * (s < g - .05), 80, 96); damga(L, 'ÇUBUĞU ÇEKER', SARI, B(g, .3), 80, 108); x, y = N('cub'); q = B(g, .3); q > 0 and L.ciz(lambda c: ok2(c, x + 190 - 16 * math.sin(t * 7), y + 210, x - 60 - 16 * math.sin(t * 7), y + 210, 20, SARI, q))
    elif i == 5:
        g, h = Q(('küçük', 'iter'), 0, .4), Q(('büyük', 'sokar', 'geçer'), 0, .7); etiket(L, N('kol'), 90, 330, 'Kol', '', B(.1) * (s < g), YES, 56); damga(L, 'DİŞLİYİ İTER', YES, B(g - .1, .3) * (s < h - .05), 80, 108); damga(L, 'DİŞLER GEÇTİ!', SARI, B(h + .05, .3), 80, 104); x, y = N('dis'); q = B(g - .1, .3) * (s < h + .2); q > 0 and L.ciz(lambda c: ok2(c, x - 170 + 14 * math.sin(t * 7), y + 210, x + 90 + 14 * math.sin(t * 7), y + 210, 20, SARI, q)); etiket(L, N('vol'), 690, 330, 'Büyük çark', 'motora bağlı', B(h + .2), BEY, 46)
    elif i == 6:
        g, h = Q(('birleştirir', 'birbirine'), 0, .45), Q('akım', 0, .55); damga(L, 'İKİ UÇ BİRLEŞİR', TURC, B(g - .25, .3) * (s < h - .05), 80, 98); damga(L, 'AKIM GEÇER, MOTOR DÖNER', YES, B(h, .3), 80, 80)
        z = s - g - .02
        if 0 < z < .5: x, y = N('ucl'); L.ciz(lambda c: [(c.set_source_rgba(1, .9, .4, 1 - z * 2), c.set_line_width(7), c.move_to(x + 30 * math.cos(j), y + 30 * math.sin(j)), c.line_to(x + (60 + 190 * z) * math.cos(j), y + (60 + 190 * z) * math.sin(j)), c.stroke()) for j in np.arange(11) * .571])
    elif i == 7:
        q = B(.1, .3); n = k['tur']; L.ciz(lambda c: (panel(c, 60, 70, 465, 200, q, SARI), panel(c, 555, 70, 465, 200, q, BEY))); L.yazi('KÜÇÜK DİŞLİ', 292, 118, 44, SARI, q, 900, 'mm'); L.yazi(f'{tr(n)} tur', 292, 202, 88, BEY, q, 900, 'mm'); L.yazi('BÜYÜK ÇARK', 787, 118, 44, BEY, q, 900, 'mm'); L.yazi(f'{tr(n / 15)} tur', 787, 202, 88, SARI, q, 900, 'mm'); damga(L, 'ORAN YAKLAŞIK 15’E 1', TURC, B(.35 * d, .3) * (s < Q('hız', 0, .68) - .05), 300, 76, 110); damga(L, 'HIZ AZALIR, KUVVET BÜYÜR', YES, B(Q('hız', 0, .68), .3), 300, 70, 110)
    elif i == 8:
        g = Q(('tek', 'dişli'), 0, .4); h = Q('yoksa', 0, .78); etiket(L, N('rul'), 60, 330, 'Makara sıkışır', 'mavi halka dişliyi döndürür', B(.2) * (s < g - .05), KIR, 48); damga(L, 'MAKARALAR GEVŞEDİ', YES, B(g, .3) * (s < h - .05), 80, 88); etiket(L, N('dish'), 50, 1290, 'Motor tarafı', '', B(g + .3) * (s < h), MAVI, 48); etiket(L, N('ich'), 620, 1290, 'Boşta döner', '', B(g + .5) * (s < h), SARI, 48); damga(L, 'KÜÇÜK MOTOR KORUNUR', YES, B(h, .3), 80, 84)
        x, y = N('ort'); q = B(g + .1, .3); q > 0 and L.ciz(lambda c: donok(c, x, y, 150, 18, SARI, q, -t * 6, 4.4) if False else None)
    elif i == 9:
        h = Q('evindeki', 0, .55); sayac(L, '100–300 A', 'marş anında aküden çekilen akım', TURC, B(.3, .35) * (s < h - .05), 70, 150); q = B(h, .3)
        if q > 0:
            m = cl((s - h) / .8); m = m * m * (3 - 2 * m); L.ciz(lambda c: (panel(c, 60, 70, 960, 300, q, SARI), c.set_source_rgba(*TURC, q), rr(c, 360, 110, 620 * m + 30, 90, 18), c.fill(), c.set_source_rgba(*MAVI, q), rr(c, 360, 240, max(20, 620 * 16 / 300), 90, 18), c.fill())); L.yazi('MARŞ', 95, 155, 54, BEY, q); L.yazi('PRİZ', 95, 285, 54, BEY, q); L.yazi('300 A', 660, 155, 58, KOY, cl(m * 2 - 1) * q, 900, 'mm'); L.yazi('en çok 16 A', 420, 285, 54, MAVI, q)
    elif i == 10:
        g = Q(('çoğu',), 0, .4); h = Q(('bobin', 'çubuk'), 0, .65); z = s - Q('tık', 0, .2)
        if 0 < z < 1: patlama(L, 'TIK!', 300, 520, z, 120)
        damga(L, 'AKÜ ZAYIF OLABİLİR', KIR, B(g, .3) * (s < h - .25), 80, 90); damga(L, 'ÇUBUK ÇEKİLİR, MOTOR DÖNMEZ', KIR, B(h, .3), 80, 72)
        if s > h: L.ciz(lambda c: carpi(c, *N('rot'), 95, B(h + .6, .3), 24))
    elif i == 11:
        g = Q('yoksa', 0, .7); uyari(L, s); damga(L, 'EN ÇOK 10–15 SANİYE', SARI, B(.5, .3) * (s < .45 * d), 80, 88); damga(L, 'SONRA BİRAZ BEKLE', YES, B(.46 * d, .3) * (s < g - .05), 80, 92); damga(L, 'AŞIRI ISINIR!', KIR, B(g, .3), 80, 110)
    elif i == 12: kapanis(L, s)
