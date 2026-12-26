"""Kapı kapatıcı · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
MAVI = (.35, .74, 1); TURC = (1, .60, .12)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'suluboya', f, s, .8, 1.4, 'daire', d - .75, d - .15, 'daire', tuple(a['disli']))
    elif i == 5: return ara(im, 'kagit', f, s, .7, 1.3, 'capraz')
    elif i == 7: return ara(im, 'tahta', f, s, .7, 1.3, 'yan')
    elif i == 9: return ara(im, 'riso', f, s, .5, 1.0, 'yan')
    elif i == 10: return ara(im, 'roman', f, s, .5 * d, .5 * d + .5, 'yan')
    elif i == 12: return montaj(im, f, s, d)
    return im
def damga(L, yz, renk, q, y=80, b=92, h=130):
    b = int(min(b, b * 880 / F(b).getlength(yz)))
    if q > 0: L.ciz(lambda c: panel(c, 60, y, 960, h, q, renk)); L.yazi(yz, 540, y + h / 2 + 2, b, renk, q, 900, 'mm')
def ok2(c, x0, y0, x1, y1, w, r, a=1):
    n = math.hypot(x1 - x0, y1 - y0) + 1e-6; tx, ty = (x1 - x0) / n, (y1 - y0) / n; c.set_source_rgba(*r, a); c.set_line_width(w); c.set_line_cap(1); c.move_to(x0, y0); c.line_to(x1 - tx * w * 1.6, y1 - ty * w * 1.6); c.stroke()
    bx, by = x1 - tx * w * 2.4, y1 - ty * w * 2.4; c.move_to(x1, y1); c.line_to(bx - ty * w * 1.7, by + tx * w * 1.7); c.line_to(bx + ty * w * 1.7, by - tx * w * 1.7); c.close_path(); c.fill()
def carpi(c, x, y, r, q, w=30): c.set_source_rgba(*KIR, q); c.set_line_width(w); c.set_line_cap(1); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke(); c.move_to(x - r * .69, y - r * .69); c.line_to(x + r * .69, y + r * .69); c.stroke()
def kapigos(L, ac, q, y=70, renk=SARI, yon=''):
    """kapının üstten görünüşü: açı canlı okunur"""
    if q <= 0: return
    def fn(c):
        panel(c, 60, y, 960, 330, q, renk); hx, hy, r = 170, y + 70, 215; w = math.radians(ac); c.set_line_cap(1); c.set_source_rgba(.6, .66, .75, q); c.set_line_width(18); c.move_to(95, hy); c.line_to(hx - 14, hy); c.move_to(hx + r + 24, hy); c.line_to(hx + r + 95, hy); c.stroke()
        c.set_source_rgba(*renk, .28 * q); c.move_to(hx, hy); c.arc(hx, hy, r, 0, w); c.close_path(); c.fill(); c.set_source_rgba(1, 1, 1, .35 * q); c.set_line_width(3); c.arc(hx, hy, r, 0, math.pi / 2); c.stroke(); c.set_source_rgba(*renk, q); c.set_line_width(20); c.move_to(hx, hy); c.line_to(hx + r * math.cos(w), hy + r * math.sin(w)); c.stroke(); c.set_source_rgba(1, 1, 1, q); c.arc(hx, hy, 12, 0, 7); c.fill()
    L.ciz(fn); L.yazi(f'{int(round(ac))}°', 780, y + 140, 150, renk, q, 900, 'mm'); L.yazi(yon or 'kapı, üstten bakış', 780, y + 262, 42, BEY, q, 700, 'mm')
def termo(L, x, y, der, mak, renk, yz, q):
    if q <= 0: return
    def fn(c): panel(c, x, y, 450, 250, q, renk); c.set_source_rgba(1, 1, 1, .2 * q); rr(c, x + 30, y + 196, 390, 26, 13); c.fill(); c.set_source_rgba(*renk, q); rr(c, x + 30, y + 196, max(26, 390 * min(1, der / mak)), 26, 13); c.fill()
    L.ciz(fn); L.yazi(yz, x + 225, y + 46, 42, BEY, q, 700, 'mm'); L.yazi(f'{int(der)}°C', x + 225, y + 124, 104, renk, q, 900, 'mm')
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda n: d * KZ[n]
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('KAPI KAPATICI') + 56, 96, cik, SARI)); L.yazi('KAPI KAPATICI', 88, 119, 58, SARI, cik)
        if .14 * d < s < .40 * d: L.ciz(lambda c: [(c.set_source_rgba(1, 1, 1, .7), c.set_line_width(7), c.move_to(500 + 70 * n, 700 + 130 * n), c.line_to(500 + 70 * n - 190, 700 + 130 * n + 26), c.stroke()) for n in range(4)])
        if .93 * d < s: L.yazi('tık', 860, 900, 90, BEY, 1, 900, 'mm', 8)
        if s > Q('neden'): L.yazi('NEDEN ÇARPMIYOR?', 540, 1330, 96, SARI, B(Q('neden'), .3), 900, 'mm', 10)
    elif i == 1:
        if u < .4: damga(L, 'MOTOR YOK', KIR, B(Q('mot'), .25) * (u < .385), 90, 100); damga(L, 'ELEKTRİK YOK', KIR, B(Q('elk'), .25) * (u < .385), 236, 100)
        else: damga(L, 'GÜÇ SENİN KOLUNDAN', YES, B(Q('guc'), .3), 90, 88); etiket(L, N('kutu'), 560, 260, 'Gücü saklar', '', B(Q('guc') + .5), SARI, 50)
    elif i == 3:
        etiket(L, N('disli'), 60, 420, 'Dişli', '', B(Q('dis')), SARI, 54); etiket(L, N('piston'), 40, 1230, 'Piston', '', B(Q('pis')), MAVI, 54); etiket(L, N('yay'), 700, 420, 'Yay', '', B(Q('yay')), BEY, 54); etiket(L, N('yag'), 640, 1230, 'Yağ', 'her yer dolu', B(Q('yag')), TURC, 54)
    elif i == 4:
        kapigos(L, k['aci'], B(.2, .3), 60, YES, 'kapı açılıyor'); etiket(L, N('disli'), 60, 1270, 'Dişli döner', '', B(Q('dis4')), SARI, 50); etiket(L, N('yay'), 600, 1270, 'Yay sıkışır', 'güç birikir', B(Q('yay4')), KIR, 50)
    elif i == 5:
        damga(L, 'YAĞ RAHAT GEÇER', YES, B(Q('gec'), .3), 90, 92); etiket(L, N('kapak'), 560, 1280, 'Tek yönlü kapak', 'açık', B(Q('kpk')), YES, 52); q = B(Q('kpk') + .3, .3); x, y = a['kapak']
        if q > 0: L.ciz(lambda c: ok2(c, x + 200 - 30 * math.sin(s * 7), y - 300, x - 60 - 30 * math.sin(s * 7), y - 300, 24, YES, q))
    elif i == 6:
        if s < .44 * d:
            damga(L, 'İŞTE SIR', SARI, cl(s / .3), 90, 110); etiket(L, N('kapak'), 560, 1280, 'Kapak kapandı', '', B(d * .37, .3), KIR, 54)
            if .36 * d < s < .36 * d + .9: patlama(L, 'TAK!', 800, 480, s - .36 * d, 120)
        else: kapigos(L, k['aci'], B(.46 * d, .3), 60, TURC, 'kapı kapanıyor'); etiket(L, N('kanal'), 330, 1260, 'İncecik kanal', 'tek yol burası', B(Q('kan')), TURC, 56)
    elif i == 7:
        dar = k['v1'] < .5; r = KIR if not dar else YES; q = B(.15, .3); damga(L, 'KANAL DAR' if dar else 'KANAL GENİŞ', r, q, 80, 96); damga(L, 'KAPI YAVAŞ' if dar else 'KAPI HIZLI', BEY, B(Q('kap7'), .3) if dar else q, 225, 88); etiket(L, N('ig1'), 560, 1300, 'Vida ucu', 'yolu kısar', B(.24 * d), YES, 50)
    elif i == 8:
        damga(L, '2 AYAR VİDASI', SARI, B(.15, .3) * (u < .27), 90, 100)
        if .27 < u < .55: etiket(L, N('v1'), 560, 1290, '1 · Kapanış hızı', '', B(Q('hiz')), YES, 54)
        if u > .55: etiket(L, N('v2'), 28, 1300, '2 · Son santimler', 'yumuşak kilit', B(Q('son')), KIR, 54)
        if u > .27: kapigos(L, k['aci'], B(.28 * d, .3), 60, YES if u < .55 else KIR, 'hızı ayarlar' if u < .55 else 'son birkaç santim')
    elif i == 9:
        z = min(5., max(0., s - .35)); q = cl(s / .3) * cik; L.ciz(lambda c: panel(c, 60, 70, 960, 240, q, SARI)); L.yazi(f'{z:.1f}'.replace('.', ',') + ' sn', 540, 165, 140, YES if z >= 5 else SARI, q, 900, 'mm'); L.yazi('90°’den 12°’ye: en az 5 saniye', 540, 270, 46, BEY, q, 700, 'mm')
    elif i == 10:
        p = sm_(.05, .55, u); termo(L, 60, 90, 22 + 15 * p, 600, MAVI, 'KAPI KAPALI', B(.2, .3)); termo(L, 570, 90, 22 + 516 * p, 600, KIR, 'KAPI AÇIK', B(.2, .3))
        if s > Q('kir'): L.yazi('40°C’nin altı', 285, 1390, 56, MAVI, B(Q('kir'), .3), 900, 'mm', 8)
        if s > Q('bes'): L.yazi('500°C’den fazla', 795, 1390, 56, KIR, B(Q('bes'), .3), 900, 'mm', 8)
    elif i == 11:
        if u < .58:
            damga(L, 'YANGIN KAPISINA TAKOZ YOK', KIR, B(.1, .3), 80, 72); x, y = a['takoz']; q = B(d * .25, .25)
            if q > 0: L.ciz(lambda c: carpi(c, x, y, 135, q))
        else: damga(L, 'YAĞ SIZDIRIYORSA', SARI, cl((s - .58 * d) / .3) * cik, 80, 92); damga(L, 'USTAYA DEĞİŞTİRT', YES, B(Q('usta'), .3), 225, 92); etiket(L, N('siz'), 560, 1290, 'Yağ kaçağı', '', B(.66 * d), TURC, 52)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
def sm_(a, b, x): t = cl((x - a) / (b - a)); return t * t * (3 - 2 * t)
KZ = dict(neden=.72, mot=.16, elk=.28, guc=.46, dis=.08, pis=.28, yay=.48, yag=.72, dis4=.22, yay4=.62, kpk=.18, gec=.40, kan=.68, kap7=.62, hiz=.30, son=.58, kir=.42, bes=.80, usta=.76)
