"""Sabunluk pompası · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
MAVI = (.30, .72, 1); PEM = (1, .42, .62)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'suluboya', f, s, .8, 1.4, 'daire', d - .75, d - .15, 'daire', tuple(a['oda']))
    elif i == 5: return ara(im, 'kagit', f, s, .7, 1.3, 'capraz')
    elif i == 6: return ara(im, 'neon', f, s, d * .40, d * .40 + .5, 'daire', d - .7, d - .15, 'daire', tuple(a['oda']))
    elif i == 8: return ara(im, 'tahta', f, s, .7, 1.3, 'yan')
    elif i == 9: return ara(im, 'roman', f, s, .5, 1.0, 'capraz')
    elif i == 10: return ara(im, 'piksel', f, s, .4, .9, 'piksel')
    elif i == 12: return montaj(im, f, s, d)
    return im
def damga(L, yz, renk, q, y=80, b=92, h=130):
    b = int(min(b, b * 880 / F(b).getlength(yz)))
    if q > 0: L.ciz(lambda c: panel(c, 60, y, 960, h, q, renk)); L.yazi(yz, 540, y + h / 2 + 2, b, renk, q, 900, 'mm')
def ok2(c, x0, y0, x1, y1, w, r, a=1):
    n = math.hypot(x1 - x0, y1 - y0) + 1e-6; tx, ty = (x1 - x0) / n, (y1 - y0) / n; c.set_source_rgba(*r, a); c.set_line_width(w); c.set_line_cap(1); c.move_to(x0, y0); c.line_to(x1 - tx * w * 1.6, y1 - ty * w * 1.6); c.stroke()
    bx, by = x1 - tx * w * 2.4, y1 - ty * w * 2.4; c.move_to(x1, y1); c.line_to(bx - ty * w * 1.7, by + tx * w * 1.7); c.line_to(bx + ty * w * 1.7, by - tx * w * 1.7); c.close_path(); c.fill()
def carpi(c, x, y, r, q, w=30): c.set_source_rgba(*KIR, q); c.set_line_width(w); c.set_line_cap(1); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke(); c.move_to(x - r * .69, y - r * .69); c.line_to(x + r * .69, y + r * .69); c.stroke()
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda n: d * KZ[n]
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('SABUNLUK POMPASI') + 56, 96, cik, SARI)); L.yazi('SABUNLUK POMPASI', 88, 119, 58, SARI, cik)
        if .10 * d < s < .10 * d + 1: patlama(L, 'FIŞŞ!', 800, 430, s - .10 * d, 110)
        if s > Q('neden'): L.yazi('NEDEN KAÇMIYOR?', 540, 1330, 100, SARI, B(Q('neden'), .3), 900, 'mm', 10)
    elif i == 1:
        if s < Q('asl'): etiket(L, N('dbas'), 60, 130, 'Bastığın yer', '', B(.3, .4), SARI, 54)
        else:
            etiket(L, N('dsiv'), 60, 1290, 'Şişedeki sabun', 'yerinden oynamıyor', B(Q('asl')), PEM, 54); damga(L, 'ŞİŞEYE DOKUNMUYORSUN', YES, B(Q('dok'), .3), 90, 80)
    elif i == 3:
        etiket(L, N('boru'), 640, 1290, 'Uzun boru', '', B(Q('boru')), YES, 50); etiket(L, N('bilye'), 40, 1290, 'Bilye', '', B(Q('bil')), BEY, 50); etiket(L, N('yay'), 700, 470, 'Yay', '', B(Q('yay')), MAVI, 50); etiket(L, N('piston'), 40, 300, 'Piston', '', B(Q('pis')), SARI, 50)
    elif i == 4:
        q = B(.4, .3); x, y = a['basl']; L.ciz(lambda c: ok2(c, 200, 330 + 14 * math.sin(s * 8), 200, 560 + 14 * math.sin(s * 8), 26, SARI, q)) if q > 0 else None
        L.yazi('BAS', 200, 260, 76, SARI, q, 900, 'mm', 8); etiket(L, N('oda'), 40, 1290, 'Küçük oda', 'sıkışıyor', B(Q('oda')), KIR, 52); etiket(L, N('agz'), 700, 250, 'Sabun çıkar', '', B(Q('cik')), PEM, 50)
    elif i == 5:
        etiket(L, N('bilye'), 60, 1290, 'Bilye', 'yolu kapatır', B(Q('bil5')), SARI, 56)
        if .20 * d < s < .20 * d + 1: patlama(L, 'TIK!', 820, 560, s - .20 * d, 120)
        q = B(Q('geri'), .3); x, y = a['tup'][0], a['bilye'][1] + 210
        if q > 0: L.ciz(lambda c: carpi(c, x, y, 92, q, 24)); damga(L, 'GERİ DÖNÜŞ YOK', KIR, q, 90, 100)
    elif i == 6:
        if s < .40 * d: damga(L, 'İŞTE SIR', SARI, cl(s / .3), 90, 110)
        else:
            etiket(L, N('yay'), 700, 1290, 'Yay iter', '', B(Q('yay6')), MAVI, 52); q = B(Q('bos'), .3); etiket(L, N('bos'), 40, 330, 'BOŞLUK', 'vakum oluşur', q, YES, 60)
            x, y = a['piston']; q = B(Q('yay6'), .3); L.ciz(lambda c: [ok2(c, x + 250 * z + 20, y + 60 - 26 * abs(math.sin(s * 5)), x + 250 * z + 20, y - 130 - 26 * abs(math.sin(s * 5)), 22, SARI, q) for z in (1,)]) if q > 0 else None
    elif i == 7:
        etiket(L, N('ust'), 640, 200, 'Üst kapak', 'kapandı', B(Q('ust')), KIR, 52); etiket(L, N('bilye'), 40, 560, 'Bilye', 'kalktı: yol açık', B(Q('bil7')), YES, 52)
        q = B(Q('cek'), .3); x, y = a['tup'][0], a['boru'][1]; L.ciz(lambda c: ok2(c, x + 130, y + 130 - 40 * (s % .6), x + 130, y - 130 - 40 * (s % .6), 22, PEM, q)) if q > 0 else None
        if s > Q('dolar'): damga(L, 'ODA DOLDU', YES, B(Q('dolar'), .3), 1290, 90)
    elif i == 8:
        uo, ao = k['ust'] > .5, k['alt'] > .5; q = B(.5, .3)
        for y, yz, o in ((70, 'ÜST KAPAK', uo), (210, 'ALT KAPAK', ao)):
            if q > 0: r = YES if o else KIR; L.ciz(lambda c: panel(c, 60, y, 960, 122, q, r)); L.yazi(yz, 100, y + 63, 66, BEY, q); L.yazi('AÇIK' if o else 'KAPALI', 980, y + 63, 76, r, q, 900, 'rm')
        if s > Q('yon'): etiket(L, N('agz'), 600, 1290, 'Hep tek yön', '', B(Q('yon')), PEM, 54)
    elif i == 9:
        damga(L, 'RAKİPLERE POMPA KALMASIN', KIR, B(Q('rak'), .3) * (s < Q('yuz') - .1), 90, 80)
        if s > Q('yuz') - .1:
            q = eo(0, 1, (s - Q('yuz') + .1) / (d * .97 - Q('yuz'))); n = int(100e6 * q); n = n if q < .995 else 100000000; L.ciz(lambda c: panel(c, 60, 70, 960, 230, 1, SARI)); L.yazi(f'{n:,}'.replace(',', '.'), 540, 160, 128, SARI, cik, 900, 'mm'); L.yazi('pompa siparişi', 540, 256, 50, BEY, cik, 700, 'mm')
    elif i == 10:
        n = min(3, int(max(0., (u - .06) / .94 * 3.4))); l = ('1. BASIŞ · HAVA', '2. BASIŞ · HAVA', '3. BASIŞ · DOLUYOR', '4. BASIŞ · SABUN!'); damga(L, l[n], YES if n == 3 else MAVI if n < 2 else SARI, B(.3, .3), 90, 88); etiket(L, N('tup'), 640, 1290, 'Sabun yükselir', '', B(Q('yuks')), PEM, 50)
        if n < 2: etiket(L, N('oda'), 40, 420, 'Odada hava', '', B(Q('hava')), MAVI, 50)
    elif i == 11:
        if u < .56:
            damga(L, 'ÜSTÜNE EKLEME', KIR, B(.1, .3), 80, 100); q = B(d * .24, .25); etiket(L, N('mik'), 560, 860, 'Mikrop üreyebilir', '', B(d * .36), YES, 50)
            if q > 0: L.ciz(lambda c: carpi(c, 800, 460, 130, q))
        else:
            for n, (yz, z) in enumerate((('1 · YIKA', 'yika'), ('2 · KURUT', 'kuru'), ('3 · DOLDUR', 'dold'))): damga(L, yz, YES, B(Q(z), .25), 70 + n * 134, 80, 118)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
KZ = dict(neden=.66, asl=.50, dok=.72, boru=.08, bil=.34, yay=.60, pis=.80, oda=.34, cik=.66, bil5=.14, geri=.62, yay6=.46, bos=.68, ust=.08, bil7=.32, cek=.50, dolar=.84, yon=.66, rak=.24, yuz=.62, yuks=.45, hava=.35, yika=.60, kuru=.72, dold=.84)
