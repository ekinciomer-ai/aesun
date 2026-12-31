"""Para çekme makinesi · çizim stili çizelgesi (hibrit) ve etiketler (katman). ust.py içinde çalışır."""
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
def KZ_(i, b, n=0, v=.5): return KE(i, b, n, v)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']
    if i == 2: return tarama2(im, s, t)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'kagit', f, s, .55 * d, .55 * d + .6, 'capraz')
    elif i == 7: g = KE(7, 'yenisini', 0, .75); return ara(im, 'piksel', f, s, g - .15, g + .35, 'piksel')
    elif i == 8: g = KE(8, 'sayı', 0, .45); return ara(im, 'suluboya', f, s, .6, 1.3, 'daire', g - .6, g - .1, 'daire', tuple(a['tepsi']))
    elif i == 9: return ara(im, 'sessizfilm', f, s, .02, .5, 'dik')
    elif i == 10: g = KE(10, 'birçok', 0, .4); return ara(im, 'riso', f, s, .6, 1.3, 'yan', g - .1, g + .4, 'yan')
    elif i == 11: g = KE(11, 'kart', 0, .55); return ara(im, 'roman', f, s, g, g + .5, 'capraz')
    elif i == 12: return montaj(im, f, s, d)
    return im
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda b, n=0, v=.5: KE(i, b, n, v)
    if i == 0:
        yz = 'PARA ÇEKME MAKİNESİ'; g = Q('yapış', 0, .45); L.ciz(lambda c: panel(c, 60, 70, F(56).getlength(yz) + 56, 96, cik, SARI)); L.yazi(yz, 88, 119, 56, SARI, cik)
        z = s - g
        if 0 < z < 1: patlama(L, 'YAPIŞTI!', 760, 440, z, 84)
        if s > g - .1 * d + .05: etiket(L, N('ucan'), 40, 1260, '2 para birden', '', B(g), KIR, 58)
    elif i == 1:
        g = Q('aslında'); q = B(.15, .3) * (s < g - .1); damga(L, 'SAYIYI MI OKUYOR?', BEY, q, 80, 92); x = B(max(.5, Q('sanırsın') - .1), .25) * (s < g - .1)
        if x > 0: L.ciz(lambda c: carpi(c, 540, 145, 115, x))
        damga(L, 'KALINLIĞI ÖLÇÜYOR!', YES, B(Q('kalınlığına', 0, .75), .3), 80, 92); etiket(L, N('ara'), 60, 1260, 'Kâğıt para', '', B(g + .7) * (.40 < (s - g) / (d - g) < 1), SARI, 56)
    elif i == 3:
        etiket(L, N('kutu'), 560, 1290, 'Para kutuları', '', B(Q('para')), YES, 54); etiket(L, N('emici2'), 40, 1040, 'Lastik emiciler', '', B(Q('lastik')), KIR, 54); etiket(L, N('bant'), 40, 1290, 'Taşıma bandı', '', B(Q('bant')), MAVI, 54); etiket(L, N('tepsi'), 60, 380, 'Tepsi', '', B(Q('tepsi', 0, .85) - .2), TRK, 54)
    elif i == 4:
        damga(L, 'HER KUTUDA TEK ÇEŞİT', YES, B(Q('tek') - .1, .3) * (s < .52 * d), 80, 84); damga(L, 'SAYIYA BAKMAZ', SARI, B(max(.56 * d, Q('sayı', 0, .7) - .1), .3), 80, 104)
        for n, b in enumerate(('kutu2', 'kutu', 'kutu0')): x, y = N(b); q = B(.5 + .45 * n, .3) * (s < .5 * d); q > 0 and L.ciz(lambda c, x=x, y=y, q=q: tamam(c, x, y, 62, q, 18))
    elif i == 5:
        g, h = Q('en', 0, .3), Q('geri', 0, .6); etiket(L, N('emici'), 50, 1260, 'Lastik emici', '', B(.1), KIR, 58); damga(L, 'YAKALAR', TRK, B(g, .3) * (s < h - .05), 80, 110); damga(L, 'TEK TEK AYIRIR', YES, B(h, .3), 80, 100)
    elif i == 6:
        v = k['kalk']   # ölçülen değer, sonraki para gelene kadar ekranda tutulur
        if v < .3:
            for j in range(1, 40):
                e = K[max(0, f - j)]
                if e['i'] != 6: break
                if e['kalk'] > .9: v = round(e['kalk']); break
        q = B(.15, .4); g2 = s > Q('çift', 0, .7) - .1; ren = KIR if v > 1.3 else (YES if v > .3 else BEY)
        def fn(c):
            panel(c, 60, 70, 960, 270, q, ren); rr(c, 110, 225, 860, 70, 20); c.set_source_rgba(1, 1, 1, .15 * q); c.fill()
            if v > .02: rr(c, 110, 225, max(44, 860 * min(1, v / 2.08)), 70, 20); c.set_source_rgba(*ren, q); c.fill()
            c.set_source_rgba(1, 1, 1, .9 * q); c.set_line_width(5); c.move_to(540, 212); c.line_to(540, 308); c.stroke()
        if q > 0: L.ciz(fn); L.yazi('ÇİFT PARA: 2 KAT!' if v > 1.3 else ('TEK PARA' if v > .3 else 'ARALIK'), 540, 150, 84, ren, q, 900, 'mm')
        etiket(L, N('ust'), 60, 1290, 'Silindir açılır', '', B(Q('tek')) * (s < Q('çift', 0, .7)), SARI, 54)
    elif i == 7:
        g = Q('yenisini', 0, .75); damga(L, 'YAPIŞIK! KENARA AYIR', KIR, B(.25, .3) * (s < g - .2), 80, 84); etiket(L, N('ayik'), 420, 1290, 'Ayıklama kutusu', '', B(Q('ayrı', 0, .45)) * (s < g - .1), KIR, 54); damga(L, 'YERİNE YENİSİ', YES, B(g, .3), 80, 108)
    elif i == 8:
        n = int(k['npar']); sayac(L, f'{n * 100} lira', f'{n} × 100', YES if n >= 5 else SARI, B(.15, .3), 70, 150); etiket(L, N('kapak'), 60, 1290, 'Kapak açılır', '', B(Q('kapak', 0, .8)), SARI, 56)
    elif i == 9:
        g = Q('1967', 0, .3); sayac(L, '1967', 'ilk para makinesi · Londra', SARI, B(max(.2, g - .2), .35), 70, 160); h = Q('kart', 0, .55); damga(L, 'KART YOK, KÂĞIT ÇEK', BEY, B(h, .3), 1290, 80, 120)
    elif i == 10:
        g, h = Q('birçok', 0, .4), Q('içeri', 0, .8); damga(L, 'PARAYI UNUTTUN!', SARI, B(.25, .3) * (s < g - .1), 80, 96); q = B(g, .3) * (s < h - .1); p = cl((s - g) / max(.1, h - g - .1))
        if q > 0: L.ciz(lambda c: (panel(c, 390, 60, 300, 300, q, SARI), c.set_source_rgba(1, 1, 1, .18 * q), c.arc(540, 210, 110, 0, 7), c.fill(), c.set_source_rgba(*SARI, q), c.move_to(540, 210), c.arc(540, 210, 110, -math.pi / 2, -math.pi / 2 + 6.283 * (1 - p)), c.close_path(), c.fill()))
        damga(L, 'GERİ ÇEKİLİR', KIR, B(h - .1, .25), 80, 110)
    elif i == 11:
        h = Q('kart', 0, .55); damga(L, 'TUŞLARI ELİNLE KAPAT', YES, B(Q('tuşların', 0, .3), .3) * (s < h - .05), 80, 88); damga(L, 'YUVA OYNUYORSA TAKMA', KIR, B(h, .3), 80, 86); x, y = N('kartY'); q = B(Q('takma', 0, .85) - .1, .25)
        if q > 0: L.ciz(lambda c: carpi(c, x, y, 150, q, 28))
        uyari(L, s)
    elif i == 12: kapanis(L, s)
