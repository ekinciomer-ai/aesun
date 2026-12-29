"""Şifreli asma kilit · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır. Etiket anları alt.json'daki kelimelerden: KE(bölüm, 'kelime başı')."""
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
def EN():
    """eski mezara geçiş anı (bölüm 10): sifreli.py ile aynı kelime"""
    v = [w['a'] - T0[10] for g in ALTY for w in g['w'] if T0[10] - .02 <= w['a'] < T0[11] and w['t'].lower().startswith(('en', 'bilinen'))]; return float(v[0]) - .02 * D[10] if v else .5 * D[10]
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 5: z = KE(5, 'doğru'); return ara(im, 'suluboya', f, s, .5, 1.1, 'daire', z - .1, z + .45, 'daire', tuple(a['cen']))
    elif i == 6: return ara(im, 'hologram', f, s, .7, 1.3, 'yan')
    elif i == 8: return ara(im, 'kagit', f, s, .7, 1.3, 'capraz')
    elif i == 9: return ara(im, 'piksel', f, s, .6, 1.3, 'piksel')
    elif i == 10: z = EN(); return ara(im, 'sessizfilm', f, s, z + .15, z + .7, 'capraz')
    elif i == 12: return montaj(im, f, s, d)
    return im
def sifre(L, k, q, renkli=True, y=70):
    """dört haneli canlı şifre paneli; doğru hane yeşil, yanlış kırmızı"""
    if q <= 0: return
    def fn(c):
        panel(c, 150, y, 780, 230, q, SARI)
        for n in range(4): r = (YES if k[f'o{n}'] > .5 else KIR) if renkli else BEY; rr(c, 180 + 184 * n, y + 28, 168, 174, 24); c.set_source_rgba(*r, .20 * q); c.fill_preserve(); c.set_source_rgba(*r, q); c.set_line_width(7); c.stroke()
    L.ciz(fn)
    for n in range(4): r = (YES if k[f'o{n}'] > .5 else KIR) if renkli else BEY; L.yazi(str(int(k[f'd{n}'])), 264 + 184 * n, y + 116, 140, r, q, 900, 'mm')
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda b, n=0: KE(i, b, n)
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('ŞİFRELİ KİLİT') + 56, 96, cik, SARI)); L.yazi('ŞİFRELİ KİLİT', 88, 119, 58, SARI, cik)
        if .27 * d < s < .27 * d + 1: patlama(L, 'ÇIT!', 800, 420, s - .27 * d, 120)
        damga(L, 'NEREDEN BİLİYOR?', BEY, B(Q('nereden'), .3), 195, 84, 120)
    elif i == 1:
        z = Q('aslında'); q = B(.15, .3) * (s < z - .1); damga(L, 'HAFIZASI MI VAR?', BEY, q, 80, 96); x = B(max(.5, Q('sanırsın') - .1), .25) * (s < z - .1)
        if x > 0: L.ciz(lambda c: carpi(c, 540, 145, 115, x))
        damga(L, 'BOŞLUKLAR HİZALANIR!', YES, B(Q('boşluklar'), .3), 80, 92)
    elif i == 3:
        etiket(L, N('halka'), 40, 560, 'Halka', '', B(.55), BEY, 54); etiket(L, N('disk'), 40, 420, 'Çentikli disk', '', B(max(.9, Q('disk'))), SARI, 54); etiket(L, N('cubuk'), 560, 300, 'Dişli çubuk', '', B(Q('dişli')), TURC, 54); etiket(L, N('yay'), 60, 1280, 'Yay', '', B(Q('yay')), YES, 54)
    elif i == 4:
        sifre(L, k, B(.2, .3)); etiket(L, N('dolu'), 560, 1270, 'Dolu yüz', '', B(Q('dolu')) * (s < Q('kilidi') - .05), SARI, 54); damga(L, 'DİŞ TAKILIR!', KIR, B(Q('çubuk') - .1, .25), 325, 100, 125)
    elif i == 5:
        z = Q('doğru'); etiket(L, N('cen'), 560, 300, 'Çentik', '', B(.4) * (s < Q('çentik') - .1), SARI, 58); damga(L, 'ÇENTİK DİŞİN ÖNÜNDE', YES, B(Q('çentik'), .3), 80, 88)
    elif i == 6:
        sifre(L, k, B(.15, .3)); etiket(L, N('tutan'), 620, 1290, 'Bu disk tutuyor', '', B(Q('biri')), KIR, 54); damga(L, '3 DOĞRU YETMEZ', KIR, B(Q('biri') + .1, .3), 325, 96, 125)
    elif i == 7:
        z = (Q('alttaki') + .06 * d); sifre(L, k, B(.15, .3)); damga(L, 'YAY İTER', YES, B(Q('alttaki'), .3) * (s < Q('kilit') - .05), 325, 100, 125); damga(L, 'AÇILDI!', YES, B(Q('kilit'), .25), 325, 110, 125)
    elif i == 8:
        etiket(L, N('bhalka'), 60, 300, 'Halka ayrılır', '', B(Q('ayrılır') - .2) * (s < Q('halka', 1) - .05), SARI, 58); damga(L, 'YENİ RAKAM', SARI, B(Q('halka', 1), .3), 80, 100); etiket(L, N('bdisk'), 600, 1270, 'Disk yerinde', '', B(Q('disk', 1)), YES, 56)
    elif i == 9:
        sayac(L, nk(k['say'] + (1 if k['say'] > 9990 else 0)), 'farklı şifre', SARI, B(.2, .3), 70, 150)
        damga(L, 'HEPSİ: NEREDEYSE 3 SAAT', KIR, B(Q('neredeyse') - .1, .3), 335, 78, 120)
    elif i == 10:
        z = EN()
        if s < z: damga(L, 'BAVULDA VE BİSİKLETTE', SARI, B(.2, .3) * (s < z - .15), 80, 84)
        else: damga(L, 'BİLİNEN EN ESKİSİ', SARI, B(z + .3, .3), 80, 92); damga(L, 'Roma dönemi mezarı, Atina (temsilî)', BEY, B(Q('roma'), .3), 225, 50, 90)
    elif i == 11:
        damga(L, 'HAZIR ŞİFREYİ DEĞİŞTİR', KIR, B(Q('ilk'), .3), 80, 84, 130); damga(L, 'KAPATINCA KARIŞTIR', YES, B(Q('kapatınca'), .3), 225, 84, 125)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
