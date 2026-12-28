"""Debriyaj · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır. Etiket anları alt.json'daki kelimelerden bulunur: KE(bölüm, 'kelime başı')."""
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
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 5: return ara(im, 'suluboya', f, s, .7, 1.2, 'daire', d * .40, d * .40 + .5, 'daire', tuple(a['pedal']))
    elif i == 6: return ara(im, 'tahta', f, s, .40 * d, .40 * d + .55, 'yan')
    elif i == 8: return ara(im, 'kagit', f, s, .8, 1.4, 'capraz')
    elif i == 10: return ara(im, 'roman', f, s, .5, 1.05, 'capraz', .48 * d - .25, .48 * d, 'yan')
    elif i == 12: return montaj(im, f, s, d)
    return im
def ikili(L, m, t_, q, y=70):
    """motor ve tekerlek hız çubukları (0-1)"""
    if q <= 0: return
    def fn(c):
        panel(c, 60, y, 960, 250, q, SARI)
        for j, (v, r) in enumerate(((m, MAVI), (t_, YES))): rr(c, 390, y + 45 + 100 * j, 580, 60, 20); c.set_source_rgba(1, 1, 1, .16 * q); c.fill(); rr(c, 390, y + 45 + 100 * j, max(40, 580 * v), 60, 20); c.set_source_rgba(*r, q * (1 if v > .01 else .25)); c.fill()
    L.ciz(fn); L.yazi('MOTOR', 100, y + 76, 58, MAVI, q); L.yazi('TEKER', 100, y + 176, 58, YES, q)
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda b, n=0: KE(i, b, n)
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('DEBRİYAJ') + 56, 96, cik, SARI)); L.yazi('DEBRİYAJ', 88, 119, 58, SARI, cik)
        if .14 * d < s < .14 * d + 1: patlama(L, 'ÇIT!', 800, 330, s - .14 * d, 120)
        ikili(L, .8 + .02 * math.sin(t * 40), 0, B(Q('motor'), .3), 195); etiket(L, N('deb0'), 420, 1290, 'Ne ayrıldı?', '', B(Q('içeride')), SARI, 60)
    elif i == 1:
        q = B(.15, .3) * (s < Q('birbirine') - .1); damga(L, 'DİŞLİLER Mİ?', BEY, q, 80, 100); x = B(Q('aslında'), .25) * (s < Q('birbirine') - .1)
        if x > 0: L.ciz(lambda c: carpi(c, 540, 145, 115, x))
        damga(L, 'İKİ DÜZ YÜZEY!', YES, B(Q('birbirine'), .3), 80, 100); etiket(L, N('deb0'), 500, 1290, 'Debriyaj', '', B(Q('birbirine') + .2), SARI, 56)
    elif i == 3:
        etiket(L, N('volan'), 40, 400, 'Volan', '', B(Q('volan')), BEY, 54); etiket(L, N('disk'), 330, 270, 'Disk', '', B(Q('disk')), TURC, 54); etiket(L, N('plaka'), 620, 400, 'Baskı plakası', '', B(Q('baskı')), MAVI, 54); etiket(L, N('yayalt'), 620, 1290, 'Büyük yay', '', B(Q('yay')), SARI, 54)
    elif i == 4:
        ikili(L, .8, .8 * k['hiz'], B(.2, .3)); g = B(Q('bastırır') - .3, .3) * (s < Q('hepsi')); damga(L, 'YAY SIKIŞTIRIR', SARI, g, 340, 90, 120); damga(L, 'TEK PARÇA GİBİ', YES, B(Q('hepsi'), .3) * (s < Q('güç')), 340, 90, 120); damga(L, 'GÜÇ TEKERLEĞE GİDER', YES, B(Q('güç'), .3), 340, 84, 120)
    elif i == 5:
        etiket(L, N('pedal'), 60, 1290, 'Sol pedal', '', B(.15) * (u < .40), SARI, 52); h = Q('halka') if any(w['t'].lower().startswith('halka') for g in ALTY for w in g['w'] if g['a'] >= T0[5] and g['a'] < T0[6]) else Q('bilezik'); ad = 'Halka' if h == Q('halka') else 'Bilezik'
        etiket(L, N('bilezik'), 640, 330, ad + ' iter', '', B(h), TRK, 54); damga(L, 'YAY: TAHTEREVALLİ GİBİ', SARI, B(Q('yay', -1 if 0 else 1), .3), 80, 80); etiket(L, N('kenar'), 60, 330, 'Kenar geri', '', B(Q('kenarı')), YES, 54)
    elif i == 6:
        ikili(L, .8, .8 * k['hiz'], B(.2, .3)); damga(L, 'DİSK BOŞTA', TURC, B(Q('disk'), .3) * (s < Q('motor')), 340, 96, 120); damga(L, 'GÜÇ GEÇMEZ!', KIR, B(Q('güç'), .25), 340, 100, 120)
    elif i == 7:
        ikili(L, .8 - .10 * math.sin(math.pi * cl((u - .34) / .3)), .8 * k['hiz'], B(.2, .3)); damga(L, 'ÖNCE KAYAR', TURC, B(Q('önce'), .3) * (s < Q('sonra')), 340, 96, 120); damga(L, 'SONRA YETİŞİR', YES, B(Q('sonra'), .3), 340, 96, 120)
    elif i == 8:
        etiket(L, N('gobek'), 60, 330, 'Göbek yayları', '', B(Q('küçük')), SARI, 58); damga(L, 'SARSINTIYI YUTAR', YES, B(Q('sarsıntısını'), .3), 80, 92)
        q = B(Q('motorun'), .3)
        if q > 0:
            def fn(c):
                for j, (gn, r, y) in enumerate(((46, KIR, 1190), (9, YES, 1310))): c.set_source_rgba(*r, q); c.set_line_width(9); [(c.move_to if n == 0 else c.line_to)(400 + n * 6, y + gn * math.sin(n * .36 + t * 14)) for n in range(98)]; c.stroke()
            L.ciz(lambda c: panel(c, 60, 1120, 960, 250, q, SARI)); L.ciz(fn); L.yazi('MOTOR', 100, 1190, 52, KIR, q); L.yazi('ARABA', 100, 1310, 52, YES, q)
    elif i == 9:
        p = k['ped']; b8 = Q('sekiz'); sayac(L, tr(8 * p) + ' mm', 'yayın ortası ilerler', TRK, B(.2, .3) * (s < Q('plaka')), 70, 150); sayac(L, tr(2 * p) + ' mm', 'plaka yalnızca bu kadar açılır', SARI, B(Q('plaka'), .3), 70, 150); etiket(L, N('boslukust'), 40, 1290, 'Ayıran boşluk', '', B(Q('motoru')), KIR, 54); damga(L, 'KAMYON DEBRİYAJI ÖRNEĞİ', BEY, B(.3, .3), 335, 56, 90)
    elif i == 10:
        if u < .47: damga(L, 'YOKUŞTA DEBRİYAJLA TUTMA', KIR, B(Q('yokuşta') + .3, .3), 80, 80, 140)
        else: damga(L, 'DİSK KAYIYOR', TURC, B(.50 * d, .25) * (s < Q('ısınır') - .05), 80, 100); damga(L, 'ISINIR', KIR, B(Q('ısınır') - .05, .25), 80, 110); damga(L, 'HIZLA İNCELİR', BEY, B(Q('hızla'), .25), 225, 90, 120)
    elif i == 11:
        x, y = a['isik']; q = B(Q('kırmızı') - .1, .25) * (s < Q('yanık'))
        damga(L, 'IŞIKTA BOŞA AL', YES, B(Q('boşa'), .25) * (s < Q('yanık')), 80, 100, 140); damga(L, 'AYAĞINI PEDALDAN ÇEK', SARI, B(Q('ayağını'), .25) * (s < Q('yanık')), 235, 76, 120); damga(L, 'YANIK KOKUSU?', KIR, B(Q('yanık'), .25), 80, 104, 140); damga(L, 'DİSK KAYIYOR OLABİLİR', BEY, B(Q('disk'), .25), 235, 76, 120)
        w = k['isi'] * cik
        if w > 0:
            x0, y0 = a['deb0']
            def dm(c):
                for n in range(7): z = (t * .55 + n / 7) % 1; c.set_source_rgba(.55, .55, .58, .8 * w * (1 - z)); c.new_sub_path(); c.arc(x0 + 34 * math.sin(n * 2.1 + t * 2) + 60 * z * math.sin(n), y0 - 60 - 420 * z, 26 + 70 * z, 0, 7); c.fill()
            L.ciz(dm)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
