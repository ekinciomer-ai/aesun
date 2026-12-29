"""Mutfak tartısı · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır. Etiket anları alt.json'daki kelimelerden: KE(bölüm, 'kelime başı')."""
MAVI = (.30, .78, 1); TURC = (1, .55, .12); MOR = (.75, .5, 1); TRK = (.20, .85, .82)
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
Q9 = .46
def UNB():
    """un dökme anı (bölüm 10): tarti.py ile aynı kelime"""
    v = [w['a'] - T0[10] for g in ALTY for w in g['w'] if T0[10] - .02 <= w['a'] < T0[11] and w['t'].lower().startswith(('geriye', 'ekranda'))]; return float(v[0]) if v else .7 * D[10]
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 5: return ara(im, 'hologram', f, s, .62 * d, .62 * d + .6, 'capraz')
    elif i == 6: return ara(im, 'neon', f, s, .6, 1.2, 'yan', .48 * d - .1, .48 * d + .4, 'yan')
    elif i == 7: return ara(im, 'tahta', f, s, .7, 1.35, 'yan')
    elif i == 8: return ara(im, 'piksel', f, s, .42 * d, .42 * d + .7, 'piksel')
    elif i == 9: return ara(im, 'kagit', f, s, Q9 * d + .2, Q9 * d + .8, 'capraz')
    elif i == 10: return ara(im, 'suluboya', f, s, .5, 1.1, 'daire', UNB() - .6, UNB(), 'daire', tuple(a['dbtn']))
    elif i == 12: return montaj(im, f, s, d)
    return im
def kopru(L, q, z):
    """dört telin köprüsü: iki kol zorlaşır (kırmızı), iki kol kolaylaşır (mavi); ortadaki ibre farkı gösterir"""
    if q <= 0: return
    X, Y_, R_ = 330, 330, 165; P_ = [(X, Y_ - R_), (X + R_, Y_), (X, Y_ + R_), (X - R_, Y_)]
    def fn(c):
        panel(c, 60, 70, 960, 520, q, SARI); c.set_line_cap(1); c.set_line_join(1)
        for n in range(4):
            (x0, y0), (x1, y1) = P_[n], P_[(n + 1) % 4]; r = KIR if n % 2 == 0 else MAVI; dx, dy = x1 - x0, y1 - y0; g = 26 * (1 + (.35 * z if n % 2 == 0 else -.35 * z)); w = 9 - (3.5 * z if n % 2 == 0 else -3.5 * z); m = math.hypot(dx, dy); nx, ny = -dy / m, dx / m
            c.set_source_rgba(*r, q); c.set_line_width(w); c.move_to(x0, y0); c.line_to(x0 + dx * .2, y0 + dy * .2)
            for j in range(1, 8): e = .2 + .6 * j / 8; sg = (1 if j % 2 else -1) * g; c.line_to(x0 + dx * e + nx * sg, y0 + dy * e + ny * sg)
            c.line_to(x0 + dx * .8, y0 + dy * .8); c.line_to(x1, y1); c.stroke()
        for x, y in P_: c.set_source_rgba(1, 1, 1, q); c.arc(x, y, 13, 0, 7); c.fill()
        gx, gy = 765, 400; c.set_source_rgba(1, 1, 1, .9 * q); c.set_line_width(8); c.new_sub_path(); c.arc(gx, gy, 150, math.pi * 1.08, math.pi * 1.92); c.stroke()
        for j in range(9): an = math.pi * (1.1 + .8 * j / 8); c.move_to(gx + 132 * math.cos(an), gy + 132 * math.sin(an)); c.line_to(gx + 150 * math.cos(an), gy + 150 * math.sin(an)); c.stroke()
        an = math.pi * (1.14 + .66 * z); c.set_source_rgba(*SARI, q); c.set_line_width(12); c.move_to(gx, gy); c.line_to(gx + 122 * math.cos(an), gy + 122 * math.sin(an)); c.stroke(); c.arc(gx, gy, 18, 0, 7); c.fill()
    L.ciz(fn); L.yazi('FARK = AĞIRLIK', 765, 480, 44, SARI, q, 900, 'mm'); L.yazi('zor', 505, 180, 40, KIR, q, 900, 'mm'); L.yazi('kolay', 160, 180, 40, MAVI, q, 900, 'mm')
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda b, n=0: KE(i, b, n)
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('MUTFAK TARTISI') + 56, 96, cik, SARI)); L.yazi('MUTFAK TARTISI', 88, 119, 58, SARI, cik)
        if .30 * d < s < .30 * d + 1: patlama(L, '1 GRAM!', 790, 380, s - .30 * d, 92)
        etiket(L, N('tuz'), 60, 1240, 'Bir tutam tuz', '', B(Q('tartı')), SARI, 58)
    elif i == 1:
        q = B(.15, .3) * (s < Q('aslında') - .1); damga(L, 'YAY MI EZİLİYOR?', BEY, q, 80, 92); x = B(max(.5, Q('sanırsın') - .1), .25) * (s < Q('aslında') - .1)
        if x > 0: L.ciz(lambda c: carpi(c, 540, 145, 115, x))
        damga(L, 'ÇUBUK BÜKÜLÜYOR!', YES, B(Q('bükülen'), .3), 80, 92); etiket(L, N('cubuk'), 420, 1240, 'Metal çubuk', '', B(Q('kalın')), SARI, 56)
    elif i == 3:
        etiket(L, N('cubuk'), 420, 1240, 'Delikli çubuk', '', B(Q('delikli')), SARI, 54); etiket(L, N('sabit'), 50, 1120, 'Gövdeye bağlı', '', B(Q('gövdeye')), MAVI, 54); etiket(L, N('tabakuc'), 560, 400, 'Tabağa bağlı', '', B(Q('tabağa')), YES, 54); etiket(L, N('tel'), 60, 520, 'İnce teller', '', B(Q('incecik')), TURC, 54)
    elif i == 4:
        etiket(L, N('uc'), 560, 1240, 'Bu uç iner', '', B(Q('ucu')) * (s < Q('çubuk') - .05), SARI, 56); damga(L, 'GÖZÜN FARK ETMEZ', YES, B(Q('gözün'), .3), 80, 92); damga(L, 'bükülme büyütülerek gösterildi', BEY, B(.45 * d, .3), 1260, 44, 80)
    elif i == 5:
        etiket(L, N('us'), 50, 330, 'Uzar', '', B(Q('uzar')), KIR, 66); etiket(L, N('ug'), 480, 330, 'Kısalır', '', B(Q('kısalır')), MAVI, 66); etiket(L, N('as_'), 60, 1230, 'Kısalır', '', B(Q('teller')), MAVI, 58); etiket(L, N('ag'), 560, 1230, 'Uzar', '', B(Q('teller') + .15), KIR, 58)
    elif i == 6:
        damga(L, 'UZAYAN TEL: ZOR GEÇER', KIR, B(Q('incelir'), .3), 330, 80, 120); damga(L, 'KISALAN TEL: KOLAY GEÇER', MAVI, B(Q('kalınlaşır'), .3), 1290, 74, 120)
        damga(L, 'ELEKTRİK', SARI, B(.2, .3), 80, 100)
    elif i == 7:
        kopru(L, B(.35, .4), k['dl'])
    elif i == 8:
        damga(L, 'ÇİP FARKI BÜYÜTÜR', YES, B(Q('büyütür') - .15, .3) * (s < Q('sen')), 80, 88); etiket(L, N('cip'), 60, 1240, 'Çip', '', B(Q('çip')) * (u < .55), SARI, 60)
        sayac(L, nk(k['gr']) + ' g', 'elmanın ağırlığı', SARI, B(Q('sen'), .3), 70, 150)
    elif i == 9:
        if u < Q9: damga(L, '1 GRAM TUZ', SARI, B(.2, .3), 80, 110)
        else:
            q = B(Q9 * d + .15, .3); etiket(L, N('sac'), 60, 420, 'Saç teli', 'yaklaşık 0,08 mm', q, BEY, 58)
            z = B(Q('binde') - .1, .35); sayac(L, '1/1000', '1 gram, 5 kiloluk çubuğu en çok bu kadar eğer', YES, z, 70, 160)
    elif i == 10:
        b = UNB(); sif = Q('sıfırla') + .04 * d
        sayac(L, nk(k['gr']) + ' g', 'kap' if s < sif else ('kap sayılmaz' if k['un'] < .02 else 'yalnızca un'), BEY if s < sif else YES, B(.2, .3), 70, 150)
        etiket(L, N('dbtn'), 560, 1240, 'Sıfırla', '', B(Q('sıfırla') - .3) * (s < b - .4), KIR, 60)
    elif i == 11:
        damga(L, 'ÜSTÜNE BASTIRMA', KIR, B(Q('üstüne'), .3), 80, 96, 140); damga(L, 'ÇUBUK EĞRİ KALABİLİR', SARI, B(Q('çubuk') + .15, .3), 235, 80, 120)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
