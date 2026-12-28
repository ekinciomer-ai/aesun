"""Silecek · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır. Etiket anları alt.json'daki kelimelerden bulunur: KE(bölüm, 'kelime başı')."""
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
    elif i == 6: return ara(im, 'suluboya', f, s, .8, 1.4, 'daire', None, None, 'daire', tuple(a['dip']))
    elif i == 7: return ara(im, 'kagit', f, s, .7, 1.3, 'capraz')
    elif i == 9: return ara(im, 'sessizfilm', f, s, .5, 1.0, 'yan')
    elif i == 10: return ara(im, 'roman', f, s, KE(10, 'saat') - .5, KE(10, 'saat'), 'capraz')
    elif i == 12: return montaj(im, f, s, d)
    return im
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda b, n=0: KE(i, b, n)
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('SİLECEK') + 56, 96, cik, SARI)); L.yazi('SİLECEK', 88, 119, 58, SARI, cik)
        if .12 < s < 1.12: patlama(L, 'FIŞT!', 800, 320, s - .12, 120)
        q = B(Q('sağa'), .25); g = 26 * math.sin(s * 8)
        if q > 0: L.ciz(lambda c: (ok2(c, 620, 1330, 850 + g, 1330, 30, SARI, q), ok2(c, 460, 1330, 230 - g, 1330, 30, SARI, q)))
    elif i == 1:
        m = Q('çoğu') - .1; q = B(.15, .3) * (s < m)
        if q > 0: L.ciz(lambda c: (panel(c, 190, 70, 700, 330, q, MAVI), ok2(c, 560, 235, 790, 235, 34, BEY, q), ok2(c, 520, 235, 290, 235, 34, BEY, q))); L.yazi('MOTOR BÖYLE Mİ?', 540, 355, 52, BEY, q, 900, 'mm')
        x = B(Q('aslında'), .25) * (s < m)
        if x > 0: L.ciz(lambda c: carpi(c, 540, 235, 120, x))
        q = B(m, .3)
        if q > 0: L.ciz(lambda c: (panel(c, 190, 70, 700, 330, q, YES), donok(c, 540, 196, 78, 28, YES, q, t * 6))); L.yazi('HEP AYNI YÖNE!', 540, 355, 56, YES, q, 900, 'mm')
    elif i == 3:
        etiket(L, N('motor'), 40, 1290, 'Motor', '', B(Q('motor')), MAVI, 54); etiket(L, N('vida'), 560, 1290, 'Sonsuz vida', '', B(Q('sonsuz')), BEY, 54); etiket(L, N('cark'), 860, 640, 'Çark', '', B(Q('dişli')), SARI, 54); etiket(L, N('kol'), 560, 760, 'Kısa kol', '', B(Q('kısa')), KIR, 54); etiket(L, N('cub1'), 60, 720, 'Uzun çubuklar', '', B(Q('uzun')), TRK, 54)
    elif i == 4:
        o = k['tur'] * 50 - KB4; q = B(.2, .3)
        L.ciz(lambda c: panel(c, 60, 70, 960, 270, q, SARI)); L.yazi(nk(max(0, o)), 290, 170, 140, MAVI, q, 900, 'mm'); L.yazi('motor turu', 290, 285, 44, BEY, q, 700, 'mm'); L.yazi(tr(max(0, o) / 50), 790, 170, 140, KIR, q, 900, 'mm'); L.yazi('kısa kol turu', 790, 285, 44, BEY, q, 700, 'mm')
        damga(L, 'HIZ 50 KAT AZALIR', MAVI, B(Q('düşürür', 0) - .5, .3) * (s < Q('çevirme')), 365, 84); damga(L, 'KUVVET 50 KAT ARTAR', TURC, B(Q('çevirme'), .3), 365, 84); etiket(L, N('vida'), 560, 1330, 'Sonsuz vida', '', B(Q('sonsuz')), BEY, 54)
    elif i == 5:
        damga(L, 'ASIL HİLE BURADA', SARI, B(.0, .25) * (s < Q('kısa') - .1), 80, 100); x, y = a['merkez']; q = B(Q('tam') - .2, .3) * (s < Q('ucundaki') - .05); damga(L, 'KISA KOL: TAM TUR', KIR, B(Q('kısa'), .3) * (s < Q('ucundaki') - .05), 80, 88)
        if q > 0: L.ciz(lambda c: (c.save(), c.translate(2 * x, 0), c.scale(-1, 1), donok(c, x, y, 270, 24, KIR, q, -1.2, 4.6), c.restore()))   # kol ekranda saat yönünün tersine döner
        it = Q('bir', 0); ce = Q('bir', 1); cx, cy = a['cub1']; r = B(it, .2); yon = 1 if math.sin(k['don'] + .6) > 0 else -1
        if r > 0: dx, dy = a['dip'][0] - a['kol'][0], a['dip'][1] - a['kol'][1]; n = math.hypot(dx, dy); dx, dy = dx / n * yo5(k), dy / n * yo5(k); L.ciz(lambda c: ok2(c, cx - dx * 110 - 20, cy - dy * 110 - 90, cx + dx * 130 - 20, cy + dy * 130 - 90, 30, TURC, r)); damga(L, 'İTER' if yo5(k) > 0 else 'ÇEKER', TURC, r, 80, 110)
    elif i == 6:
        etiket(L, N('dip'), 60, 1290, 'Dipteki kol sallanır', '', B(Q('dibindeki')), SARI, 52); damga(L, 'DÖNME', KIR, B(Q('dönme'), .25), 80, 100, 130); damga(L, 'SAĞA SOLA SÜPÜRME', YES, B(Q('sağa'), .25), 225, 84)
    elif i == 7:
        etiket(L, N('cub2o'), 60, 1290, 'İkinci çubuk', '', B(.15), TRK, 56); damga(L, '1 MOTOR = 2 SİLECEK', SARI, B(Q('tek'), .3), 80, 90)
    elif i == 8:
        ac = k['akim'] > .5; h = Q('gizli') if any(w['t'].lower().startswith('gizli') for g in ALTY for w in g['w']) else Q('içerideki'); damga(L, 'DÜĞME: KAPALI', KIR, B(Q('kapatınca') - .2, .3) * (s < h), 80, 100); damga(L, 'AKIM HÂLÂ VAR' if ac else 'AKIM KESİLDİ', YES if ac else KIR, B(h, .3), 80, 100)
        etiket(L, N('parmak'), 620, 1330, 'Park anahtarı', '', B(h + .3), SARI, 50); damga(L, 'SİLECEK EN ALTTA', BEY, B(.82 * d, .3), 225, 84)
    elif i == 9:
        q = cl(s / .3) * cik; sayac(L, '1903', 'cam silecek patenti · Mary Anderson, ABD', SARI, q, 70, 150); etiket(L, N('tkol'), 560, 1280, 'Elde çevrilir', '', B(Q('elde')), TURC, 54); damga(L, 'MOTOR YOK!', KIR, B(Q('motor'), .25), 335, 100)
    elif i == 10:
        m = Q('saat') - .35; sayac(L, nk(45 * eo(Q('dakikada'), Q('kez') + .1, s)), 'dakikada en az · hızlı kademe', MAVI, B(Q('dakikada') - .2, .3) * (s < m)); sayac(L, nk(2700 * eo(m + .3, Q('2.700') + .4, s)), 'bir saatte gidiş-geliş (45 × 60)', SARI, B(m, .3))
    elif i == 11:
        x, y = a['lastik']; q = B(Q('çalıştırma'), .25) * (s < Q('önce')); damga(L, 'CAMA DONDUYSA ÇALIŞTIRMA', KIR, B(Q('silecek'), .25) * (s < Q('önce')), 80, 80, 150)
        if q > 0: L.ciz(lambda c: carpi(c, 540, y - 60, 190, q))
        damga(L, 'ÖNCE BUZU ÇÖZ', YES, B(Q('önce'), .25), 80, 100, 150); damga(L, 'LASTİK YIRTILIR', BEY, B(Q('lastik'), .25), 245, 80, 120); damga(L, 'MOTOR ZARAR GÖRÜR', BEY, B(Q('motor'), .25), 375, 80, 120)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
KB4 = min(q['tur'] for q in K if q['i'] == 4) * 50
CX5 = {}
for _z in range(1, len(K)):   # çubuk itiyor mu çekiyor mu: dip mafsalının ekrandaki hareketi
    if K[_z]['i'] == 5: CX5[round(K[_z]['s'], 3)] = 1 if K[_z]['w'] > K[_z - 1]['w'] else -1
def yo5(k): return CX5.get(round(k['s'], 3), 1) * YN5
YN5 = -1
