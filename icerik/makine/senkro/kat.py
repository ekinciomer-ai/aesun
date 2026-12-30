"""Senkromeç · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır. Etiket anları alt.json'daki kelimelerden bulunur: KE(bölüm, 'kelime başı')."""
MAVI = (.35, .70, 1); TURC = (1, .50, .16); TRK = (.20, .85, .74); PRC = (1, .74, .28)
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
def VAR(i, b): return any(T0[i] - .02 <= w['a'] < T0[i + 1] and w['t'].lower().replace('i̇', 'i').startswith(b) for g in ALTY for w in g['w'])
def KV(i, *bl):
    """verilen kelimelerden metinde ilk bulunanın zamanı"""
    return next((KE(i, b) for b in bl if VAR(i, b)), .5 * D[i])
def hiz2(L, a, b, q, y=70):
    """dişli ve bilezik hız çubukları"""
    if q <= 0: return
    def fn(c):
        panel(c, 60, y, 960, 250, q, SARI)
        for j, (v, r) in enumerate(((a, TURC), (b, TRK))): rr(c, 430, y + 45 + 100 * j, 545, 60, 20); c.set_source_rgba(1, 1, 1, .16 * q); c.fill(); rr(c, 430, y + 45 + 100 * j, max(40, 545 * min(1, v)), 60, 20); c.set_source_rgba(*r, q); c.fill()
    L.ciz(fn); L.yazi('DİŞLİ', 95, y + 76, 58, TURC, q); L.yazi('BİLEZİK', 95, y + 176, 58, TRK, q)
def disler(L, sl, kl, t, q, y=190):
    """açılmış kilit dişleri: solda bilezik, ortada halka, sağda dişli. kl .5: yol kapalı, 0: açık"""
    if q <= 0: return
    P = 74; H_ = 330; dx = 235 * sl
    def dis(c, x0, x1, yy, sol, sag, h, renk):
        c.move_to(x0, yy); c.line_to(x0 + sol, yy - h); c.line_to(x1 - sag, yy - h); c.line_to(x1, yy); c.line_to(x1 - sag, yy + h); c.line_to(x0 + sol, yy + h); c.close_path(); c.set_source_rgba(*renk, q); c.fill_preserve(); c.set_source_rgba(.02, .03, .05, q); c.set_line_width(4); c.stroke()
    def fn(c):
        panel(c, 60, y, 960, H_, q, SARI); c.save(); rr(c, 64, y + 4, 952, H_ - 8, 20); c.clip(); o = (t * 70) % P
        for n in range(-2, 7):
            yy = y + n * P + o
            dis(c, 500, 615, yy + P * kl + P / 2, 34, 0, 17, PRC); dis(c, 650, 790, yy + P / 2, 38, 0, 17, TURC)
            dis(c, 150 + dx, 478 + dx, yy, 0, 34, 16, TRK)
        c.set_source_rgba(*TURC, q); c.rectangle(790, y, 240, H_); c.fill(); c.set_source_rgba(*TRK, q); c.rectangle(60, y, 90 + dx, H_); c.fill(); c.restore()
    L.ciz(fn)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 1: g = KE(1, 'aslında') + .55; return ara(im, 'hologram', f, s, g, g + .6, 'yan')
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 8: return ara(im, 'tahta', f, s, .8, 1.4, 'yan')
    elif i == 9: g = KE(9, 'ondan'); return ara(im, 'sessizfilm', f, s, g + .1, g + .6, 'daire')
    elif i == 11: g = KE(11, 'çatal') - .02 * d; return ara(im, 'roman', f, s, .5, 1.1, 'capraz', g - .3, g - .02, 'yan')
    elif i == 12: return montaj(im, f, s, d)
    return im
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda b, n=0: KE(i, b, n); halka = lambda x, y, r, q, renk: L.ciz(lambda c: (c.set_source_rgba(*renk, q), c.set_line_width(14), c.new_sub_path(), c.arc(x, y, r, 0, 7), c.stroke())) if q > 0 else None
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('VİTES KUTUSU') + 56, 96, cik, SARI)); L.yazi('VİTES KUTUSU', 88, 119, 58, SARI, cik)
        if .16 * d < s < .16 * d + 1: patlama(L, 'TAK!', 780, 420, s - .16 * d, 130)
        damga(L, 'DİŞLER NEDEN KIRILMIYOR?', SARI, B(KV(0, 'neden'), .3), 190, 74, 116)
    elif i == 1:
        g = Q('aslında'); q = B(.15, .3) * (s < g - .1); damga(L, 'DİŞLİLER Mİ TAKILIYOR?', BEY, q, 80, 80); etiket(L, N('vk0'), 60, 1290, 'Vites kolu', '', B(.3) * (s < g - .1), SARI, 56)
        damga(L, 'HEP İÇ İÇE!', YES, B(KV(1, 'hep', 'iç') - .1, .3), 80, 110); q = B(KV(1, 'hep', 'iç') + .1, .4); halka(*N('kavA'), 92 + 8 * math.sin(t * 7), q, YES); halka(*N('kavB'), 92 + 8 * math.sin(t * 7), q, YES)
    elif i == 3:
        etiket(L, N('alt'), 60, 1330, 'Motordan gelen mil', '', B(Q('altta')), BEY, 50); etiket(L, N('ust'), 40, 400, 'Tekerleğe giden mil', '', B(Q('üstte')), SARI, 50); etiket(L, N('db'), 690, 520, 'Boşta döner', '', B(Q('boşta') - .2), TURC, 50); etiket(L, N('bil2'), 420, 270, 'Kayan bilezik', '', B(Q('kayan') - .1), TRK, 54)
    elif i == 4:
        etiket(L, N('cat'), 560, 300, 'Çatal', '', B(Q('çatal')), PRC, 56); etiket(L, N('bil'), 60, 1290, 'Bilezik', '', B(Q('bileziği')), TRK, 56); damga(L, 'VİTES TAKILDI', YES, B(KV(4, 'takılır') - .15, .25), 80, 104)
    elif i == 5:
        g = Q('hemen'); hiz2(L, .92, .30, B(.2, .3)); etiket(L, N('dis2'), 640, 1290, 'Dişli: hızlı', '', B(Q('dişli')) * (s < g), TURC, 52); etiket(L, N('bil'), 60, 1290, 'Bilezik: yavaş', '', B(Q('bilezik')) * (s < g), TRK, 52)
        z = g + .13 * d
        if z < s < z + 1: patlama(L, 'GIRÇ!', 560, 560, s - z, 140)
        damga(L, 'DİŞ DİŞE ÇARPAR', KIR, B(KV(5, 'çarpar') - .5, .25), 335, 92, 120)
    elif i == 6:
        e = cl((k['wo'] - .35) / (42 / 38 - .35)); hiz2(L, .92, .30 + .62 * e, B(.2, .3)); etiket(L, N('hal'), 420, 1290, 'Halka', '', B(Q('halka')) * (s < Q('hızları') - .3), PRC, 56); etiket(L, N('kon'), 700, 420, 'Koni', '', B(KV(6, 'huni', 'koni')) * (s < Q('dişliye')), BEY, 56)
        damga(L, 'SÜRTÜNÜR', TURC, B(KV(6, 'sürtünür') - .1, .25) * (s < Q('hızları') - .05), 335, 100, 120); damga(L, 'HIZLAR EŞİT!', YES, B(Q('hızları') + .2 * d, .25), 335, 100, 120)
    elif i == 7:
        g = Q('eşitlenince'); disler(L, k['sl'], k['kl'], t, B(.1, .3)); damga(L, 'YOL KAPALI', KIR, B(.3, .3) * (s < g - .05), 60, 96, 116); damga(L, 'YOL AÇIK', YES, B(g, .25), 60, 96, 116); z = KV(7, 'kayar') + .08 * d
        if z < s < z + 1: patlama(L, 'TIK!', 800, 1230, s - z, 130)
    elif i == 8:
        P_ = [N('mot'), N('alt'), N('kavB'), N('bil'), N('ust') if False else N('tek')]; q = B(KV(8, 'güç'), 1.6); damga(L, 'TEK PARÇA GİBİ', YES, B(Q('tek'), .3) * (s < KV(8, 'güç') - .05), 80, 100); damga(L, 'GÜCÜN YOLU', SARI, B(KV(8, 'güç'), .3), 80, 104)
        if q > 0:
            P2 = [P_[0], (P_[2][0], P_[0][1] + (P_[1][1] - P_[0][1]) * 1.0), P_[2], (P_[2][0], P_[3][1]), P_[3], (P_[3][0], P_[4][1]), P_[4]]; P2 = [P_[0], (P_[2][0], P_[1][1]), (P_[2][0], P_[3][1]), P_[4]]; u_ = np.r_[0, np.cumsum([math.dist(x, y) for x, y in zip(P2, P2[1:])])]; yer = lambda v: (float(np.interp(v, u_, [p[0] for p in P2])), float(np.interp(v, u_, [p[1] for p in P2])))
            def fn(c):
                c.set_line_cap(1); c.set_line_join(1); uz = u_[-1] * q
                for w, r in ((34, (1, .55, .05, .30)), (16, (1, .74, .15, 1))):
                    c.set_line_width(w); c.set_source_rgba(*r); c.move_to(*P2[0]); [c.line_to(*yer(v)) for v in np.linspace(0, uz, 60)]; c.stroke()
                for n in range(12):
                    v = (n / 12 + t * .5) % 1 * u_[-1]
                    if v < uz: c.set_source_rgba(1, 1, 1, cik); c.arc(*yer(v), 12, 0, 7); c.fill()
            L.ciz(fn)
    elif i == 9:
        g = Q('ondan'); sayac(L, '1928', 'halkanın otomobile girdiği yıl', PRC, B(KV(9, '1928') - .1, .3) * (s < g), 70, 150); etiket(L, N('hal'), 420, 1290, 'Senkron halkası', '', B(.3) * (s < g - .1), PRC, 54)
        r = (s / d - g / d); n = int(r > .20) + int(r > .40); damga(L, 'ÖNCEDEN DEBRİYAJA', BEY, B(g + .2, .3), 70, 84, 120); damga(L, '2 KEZ BASILIRDI', SARI, B(KV(9, '2') - .1, .3), 200, 92, 120)
        for j in (1, 2):
            z = g + .2 * j * d
            if z < s < z + .8: patlama(L, str(j), 250 + 580 * (j - 1), 620, s - z, 190)
    elif i == 10:
        g = Q('araba'); damga(L, 'GERİ VİTES', SARI, B(.15, .3) * (s < Q('halka') - .05), 80, 110); etiket(L, N('geri'), 60, 1300, 'Ara dişli', '', B(.2 * d) * (s < g), SARI, 54); damga(L, 'BURADA HALKA YOK', KIR, B(Q('halka'), .3) * (s < g), 80, 90); damga(L, 'ÖNCE TAM DUR', YES, B(g, .3), 80, 104); z = g + .24 * d
        if z < s < z + 1: patlama(L, 'GIRÇ!', 700, 480, s - z, 140)
    elif i == 11:
        g = Q('çatal'); damga(L, 'ELİNİ KOLDA TUTMA', KIR, B(Q('elini'), .25) * (s < g - .05), 80, 88); x, y = N('vk0'); q = B(Q('elini') + .4, .25) * (s < g - .3)
        if q > 0: L.ciz(lambda c: carpi(c, x, y, 120, q, 24))
        etiket(L, N('cat'), 560, 420, 'Çatal', '', B(g), KIR, 56); damga(L, 'ZAMANLA AŞINIR', KIR, B(KV(11, 'zamanla') - .1, .25), 80, 96)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
