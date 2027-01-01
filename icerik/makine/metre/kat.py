"""Şerit metre · çizim stili çizelgesi (hibrit) ve etiketler (katman). ust.py içinde çalışır."""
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
    if i == 2: return tarama2(im, s, t)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'suluboya', f, s, .5 * d, .5 * d + .6, 'daire')
    elif i == 7: return ara(im, 'tahta', f, s, .55 * d, .55 * d + .6, 'capraz')
    elif i == 8: g = KE(8, ('kenara', 'tahtaya'), 0, .4) - .22 * d; return ara(im, 'hologram', f, s, .25, .7, 'yan', g - .5, g - .05, 'yan')
    elif i == 10: g = KE(10, ('üstünde', 'okuduğun'), 0, .7); return ara(im, 'piksel', f, s, g, g + .5, 'piksel')
    elif i == 12: return montaj(im, f, s, d)
    return im
def sifir(c, a, b, q):
    """kesikli sıfır çizgisi"""
    c.set_source_rgba(*KIR, q); c.set_line_width(7); c.set_dash([22, 14]); c.move_to(*a); c.line_to(*b); c.stroke(); c.set_dash([])
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.45: cl((s - t_) / sr) * cik; Q = lambda b, n=0, v=.5: KE(i, b, n, v)
    if i == 0:
        baslik(L, 'ŞERİT METRE', cik); z = s - (Q(('bıraktı', 'bir'), 0, .35) + .12 * d)
        if 0 < z < 1: patlama(L, 'ŞAK!', 790, 520, z, 120)
        damga(L, 'İÇERİ KİM ÇEKİYOR?', BEY, B(Q(('onu', 'peki'), 0, .75), .3), 190, 84, 116)
    elif i == 1:
        g = Q(('aslında', 'hayır'), 0, .55); damga(L, 'KANCA BOZUK MU?', BEY, B(.1, .3) * (s < g - .05), 80, 98); etiket(L, N('kan'), 60, 1290, 'Oynayan kanca', '', B(.35) * (s < g), SARI, 54); damga(L, 'BİLEREK GEVŞEK!', YES, B(g, .3), 80, 104)
    elif i == 3:
        etiket(L, N('mak'), 690, 330, 'Makara', '', B(Q(('makara', 'büyük'), 0, .2)), YES, 54); etiket(L, N('ser'), 60, 330, 'Çelik şerit', '', B(Q(('çelik', 'şerit'), 0, .4)), SARI, 54); etiket(L, N('yay'), 60, 1290, 'Yassı yay', '', B(Q('yassı', 0, .8)), MAVI, 56)
    elif i == 4:
        g = Q(('ortadaki', 'yay'), 0, .4); h = Q(('senin', 'kolunun'), 0, .65); damga(L, 'ŞERİT ÇEKİLİR, MAKARA DÖNER', SARI, B(.1, .3) * (s < g - .05), 80, 80); damga(L, 'YAY SIKIŞIR', MAVI, B(g, .3) * (s < h - .05), 80, 108); damga(L, 'GÜCÜN YAYDA BİRİKİR', YES, B(h, .3), 80, 88); yaygos(L, k['T'] / 6, B(.2))
    elif i == 5:
        h = Q(('makarayı', 'makara'), 0, .4); damga(L, 'YAY AÇILIR', MAVI, B(.1, .3) * (s < h - .05), 80, 108); damga(L, 'ŞERİDİ GERİ SARAR', YES, B(h, .3), 80, 92); yaygos(L, k['T'] / 6, B(.1)); x, y = N('ort'); q = B(.3) * .9; q > 0 and L.ciz(lambda c: donok(c, x, y, 395, 20, SARI, q, -2.5 + t * 3 % 6.28, 1.3))
    elif i == 6:
        g = Q(('bir', 'takoz'), 0, .35); h = Q('yay', 0, .6); etiket(L, N('dug'), 640, 330, 'Kilit düğmesi', '', B(.1) * (s < g + .3), KIR, 50); damga(L, 'ŞERİDİ SIKIŞTIRIR', KIR, B(g + .1 * d, .3) * (s < h - .05), 80, 96); damga(L, 'YAY ÇEKER, ŞERİT DURUR', YES, B(h, .3), 80, 84); x, y = N('kil'); q = B(g, .3) * (s < h); q > 0 and L.ciz(lambda c: okdik(c, x - 130, y - 190, y - 40, q, KIR, t))
    elif i == 7:
        g = Q(('çünkü', 'ortası'), 0, .45); etiket(L, N('ust'), 560, 250, 'Ortası çukur', 'dik durur', B(g), YES, 52); etiket(L, N('alt'), 60, 1290, 'Düz şerit', 'hemen bükülür', B(.25 * d), KIR, 52); damga(L, 'OLUK GİBİ: SERT', YES, B(Q('tıpkı', 0, .65), .3), 80, 100)
    elif i == 8:
        g, h = Q(('kenara', 'tahtaya'), 0, .4), Q('duvara', 0, .6); e = Q(('ölçü', 'böylece'), 0, .85); q = B(g - .3, .3); q > 0 and L.ciz(lambda c: sifir(c, N('sif'), N('sif2'), q)); q > 0 and L.yazi('SIFIR', N('sif2')[0], N('sif2')[1] + 40, 46, KIR, q, 900, 'mm'); damga(L, 'OYNAMA = KANCA KALINLIĞI', SARI, B(.3, .3) * (s < g - .35), 80, 80); damga(L, 'TAHTADA: ÖNE ÇIKAR', TURC, B(g, .3) * (s < h - .15), 80, 92); damga(L, 'DUVARDA: GERİ GİDER', MAVI, B(h, .3) * (s < e - .05), 80, 88); damga(L, 'İKİSİNDE DE DOĞRU', YES, B(e, .3), 80, 96)
    elif i == 9:
        g = Q(('kancayı', 'onu'), 0, .55); o = Q('yaklaşık', 0, .2); damga(L, 'NE KADAR OYNAR?', BEY, B(.1, .3) * (s < o - .05), 80, 100); q = B(o, .35) * (s < g - .05); sayac(L, '≈ 1,5 mm', 'kancanın oynaması (1/16 inç)', SARI, q, 70, 150); damga(L, 'hareket büyütülerek gösterildi', BEY, B(.5, .3) * (s < g - .05), 1290, 44, 80); damga(L, 'SAKIN ÇAKMA!', KIR, B(g, .3), 80, 110); z = k['cek'] % .62 - .28 if k['cek'] >= 0 else -1
        if 0 < z < .3: x, y = N('per'); L.ciz(lambda c: [(c.set_source_rgba(1, .85, .3, 1 - z * 3.3), c.set_line_width(8), c.move_to(x + 60 * math.cos(j), y + 60 * math.sin(j)), c.line_to(x + (90 + 300 * z) * math.cos(j), y + (90 + 300 * z) * math.sin(j)), c.stroke()) for j in np.arange(10) * .628])
        e = B(g + .9, .3); e > 0 and L.ciz(lambda c: carpi(c, 540, 1180, 120, e))
    elif i == 10:
        g, h = Q(('kutuyu', 'kutunun'), 0, .45), Q(('üstünde', 'okuduğun'), 0, .7); damga(L, 'DOLABIN İÇİ', SARI, B(.2, .3) * (s < g - .05), 80, 104); damga(L, 'KUTUYU DUVARA DAYA', YES, B(g, .3) * (s < h - .05), 80, 92); sayac(L, '43 + 7 = 50 cm', 'okunan sayı + kutunun boyu (örnek)', SARI, B(h, .3), 70, 120)
    elif i == 11:
        uyari(L, s); h = Q(('yavaş', 'onu'), 0, .75); damga(L, 'BİRDEN BIRAKMA', KIR, B(.35, .3) * (s < Q(('kenarı', 'keskin'), 0, .35) - .05), 80, 100); damga(L, 'KENARI KESKİN!', KIR, B(Q(('kenarı', 'keskin'), 0, .35), .3) * (s < h - .05), 80, 104); damga(L, 'YAVAŞÇA SAR', YES, B(h, .3), 80, 110)
    elif i == 12: kapanis(L, s)
def yaygos(L, p, q):
    """yayda biriken güç göstergesi"""
    if q > 0: p = cl(p); L.ciz(lambda c: (panel(c, 60, 225, 960, 110, q, MAVI), rr(c, 330, 252, 650, 56, 18), c.set_source_rgba(1, 1, 1, .15 * q), c.fill(), rr(c, 330, 252, max(38, 650 * p), 56, 18), c.set_source_rgba(.25 + .75 * p, .7 - .2 * p, 1 - .85 * p, q), c.fill())); L.yazi('YAY', 95, 281, 54, BEY, q)
