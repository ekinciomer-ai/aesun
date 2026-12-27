"""Doğalgaz sayacı · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
MAVI = (.30, .72, 1); TURC = (1, .58, .16)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'suluboya', f, s, .8, 1.4, 'daire', d - .75, d - .15, 'daire', tuple(a['zarl']))
    elif i == 5: return ara(im, 'kagit', f, s, .7, 1.3, 'capraz')
    elif i == 6: return ara(im, 'hologram', f, s, d * KZ['bas'] - .3, d * KZ['bas'] + .2, 'daire', d - .6, d - .1, 'daire', tuple(a['giris']))
    elif i == 7: return ara(im, 'piksel', f, s, .7, 1.3, 'piksel')
    elif i == 8: return ara(im, 'tahta', f, s, .7, 1.3, 'yan')
    elif i == 9: return ara(im, 'roman', f, s, d * .47 + .25, d * .47 + .75, 'capraz')
    elif i == 12: return montaj(im, f, s, d)
    return im
def damga(L, yz, renk, q, y=80, b=92, h=130):
    b = int(min(b, b * 880 / F(b).getlength(yz)))
    if q > 0: L.ciz(lambda c: panel(c, 60, y, 960, h, q, renk)); L.yazi(yz, 540, y + h / 2 + 2, b, renk, q, 900, 'mm')
def ok2(c, x0, y0, x1, y1, w, r, a=1):
    n = math.hypot(x1 - x0, y1 - y0) + 1e-6; tx, ty = (x1 - x0) / n, (y1 - y0) / n; c.set_source_rgba(*r, a); c.set_line_width(w); c.set_line_cap(1); c.move_to(x0, y0); c.line_to(x1 - tx * w * 1.6, y1 - ty * w * 1.6); c.stroke()
    bx, by = x1 - tx * w * 2.4, y1 - ty * w * 2.4; c.move_to(x1, y1); c.line_to(bx - ty * w * 1.7, by + tx * w * 1.7); c.line_to(bx + ty * w * 1.7, by - tx * w * 1.7); c.close_path(); c.fill()
def carpi(c, x, y, r, q, w=30): c.set_source_rgba(*KIR, q); c.set_line_width(w); c.set_line_cap(1); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke(); c.move_to(x - r * .69, y - r * .69); c.line_to(x + r * .69, y + r * .69); c.stroke()
def pervane(L, t, q, x=290, y=300):
    """yanlış bilinen: pervane; üstüne çarpı gelir"""
    def fn(c):
        panel(c, x - 210, y - 200, 420, 400, q, KIR); c.set_source_rgba(.75, .82, .9, q)
        for n in range(4): c.save(); c.translate(x, y); c.rotate(t * 5 + n * math.pi / 2); c.move_to(0, 0); c.curve_to(30, -60, 80, -130, 10, -150); c.curve_to(-50, -140, -40, -60, 0, 0); c.close_path(); c.fill(); c.restore()
        c.set_source_rgba(*SARI, q); c.arc(x, y, 24, 0, 7); c.fill()
    L.ciz(fn)
def kova(L, n, q, x=790, y=300):
    def fn(c):
        panel(c, x - 210, y - 200, 420, 400, q, YES); c.set_source_rgba(*MAVI, .9 * q); c.move_to(x - 88, y - 62); c.line_to(x + 88, y - 62); c.line_to(x + 62, y + 100); c.line_to(x - 62, y + 100); c.close_path(); c.fill_preserve(); c.set_source_rgba(1, 1, 1, q); c.set_line_width(10); c.stroke(); c.new_sub_path(); c.arc(x, y - 62, 88, math.pi, 2 * math.pi); c.stroke()
    L.ciz(fn); L.yazi(str(n), x, y + 22, 96, BEY, q, 900, 'mm')
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda n: d * KZ[n]
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('DOĞALGAZ SAYACI') + 56, 96, cik, SARI)); L.yazi('DOĞALGAZ SAYACI', 88, 119, 58, SARI, cik)
        if .06 * d < s < .06 * d + 1: patlama(L, 'FOŞŞ!', 800, 420, s - .06 * d, 110)
        if s > Q('kutu'): etiket(L, N('sayac'), 60, 330, 'Bu kutu', '', B(Q('kutu') + .5), SARI, 54)
        if s > Q('bil'): L.yazi('NEREDEN BİLİYOR?', 540, 1330, 96, SARI, B(Q('bil'), .3), 900, 'mm', 10)
    elif i == 1:
        q = B(.3, .3); pervane(L, t, q); x_ = B(Q('asl'), .25)
        if x_ > 0: L.ciz(lambda c: carpi(c, 290, 300, 165, x_)); kova(L, 1 + int(max(0, s - Q('asl')) / .45), x_)
    elif i == 3:
        etiket(L, N('zarl'), 40, 1290, 'İki körük', '', B(Q('kor')), KIR, 52); q = B(Q('oda'), .3)
        if q > 0:
            for n in range(4):
                x, y = a[f'oda{n + 1}']; g = cl(q * 2 - n * .3)
                if g > 0: L.ciz(lambda c: (c.set_source_rgba(*KOY, .9 * g), c.arc(x, y, 34, 0, 7), c.fill_preserve(), c.set_source_rgba(*MAVI, g), c.set_line_width(5), c.stroke())); L.yazi(str(n + 1), x, y + 2, 46, BEY, g, 900, 'mm')
        etiket(L, N('oda4'), 660, 1290, 'Dört oda', '', B(Q('oda') + .4), MAVI, 52); etiket(L, N('svl'), 40, 420, 'İki kapak', '', B(Q('kap')), YES, 52); etiket(L, N('kol'), 700, 420, 'Kol', '', B(Q('kol')), SARI, 52)
    elif i == 4:
        damga(L, 'SOLA GAZ DOLUYOR', MAVI, B(.2, .3) * (s < Q('kar') - .1), 80, 88); damga(L, 'SAĞDAN GAZ ÇIKIYOR', TURC, B(Q('kar'), .3), 80, 88)
        x, y = a['zarl']; q = B(Q('it'), .3); z = 26 * math.sin(s * 7)
        if q > 0: L.ciz(lambda c: ok2(c, x - 190 + z, y - 60, x - 45 + z, y - 60, 26, BEY, q))
        etiket(L, N('zarl'), 60, 1290, 'Körük yana gider', '', B(Q('it') + .2), KIR, 54)
    elif i == 5:
        etiket(L, N('svl'), 560, 250, 'Kapak kayar', '', B(.16 * d), YES, 54); damga(L, 'ŞİMDİ SAĞDAN DOLUYOR', MAVI, B(Q('otk'), .3), 80, 80)
        x, y = a['zarl']; q = B(Q('geri'), .3); z = 26 * math.sin(s * 7)
        if q > 0: L.ciz(lambda c: ok2(c, x + 190 - z, y - 60, x + 45 - z, y - 60, 26, BEY, q))
        etiket(L, N('zarl'), 60, 1290, 'Körük geri gelir', '', B(Q('geri') + .2), KIR, 54)
    elif i == 6:
        z = Q('bas'); damga(L, 'İŞTE SIR', SARI, B(.0, .3) * (s < Q('mot') - .1), 80, 110); damga(L, 'MOTOR YOK', KIR, B(Q('mot'), .25) * (s < z), 80, 96); damga(L, 'ELEKTRİK YOK', KIR, B(Q('elk'), .25) * (s < z), 224, 96); damga(L, 'GAZIN KENDİ BASINCI', YES, B(z, .3), 80, 88)
        q = B(z + .3, .3); g = 18 * math.sin(s * 8); x, y = a['giris']
        if q > 0: L.ciz(lambda c: ok2(c, x - 96, y - 40 + g, x - 96, y + 150 + g, 26, MAVI, q)); x2, y2 = a['cikis']; L.ciz(lambda c: ok2(c, x2 + 96, y2 + 150 - g, x2 + 96, y2 - 40 - g, 26, TURC, q))
    elif i == 7:
        n = 0 if abs(k['vl']) > abs(k['vr']) else 1; q = B(.25, .3)
        def fn(c):
            for z, x in enumerate((60, 550)): on = z == n; panel(c, x, 80, 470, 130, q, YES if on else (.45, .5, .6))
        if q > 0: L.ciz(fn)
        for z, x in enumerate((295, 785)): on = z == n; L.yazi(f'{z + 1}. KÖRÜK ' + ('İTER' if on else 'DURUR'), x, 147, 43, YES if on else (.62, .67, .75), q, 900, 'mm')
        etiket(L, N('kol'), 640, 330, 'Kol takılmaz', '', B(Q('kol7')), SARI, 52)
    elif i == 8:
        etiket(L, N('disli'), 610, 1270, 'Küçük dişliler', '', B(Q('dis')), SARI, 52); etiket(L, N('rk0'), 40, 250, 'Rakamlar', '', B(Q('rak')), BEY, 54); damga(L, '1 TUR = HEP AYNI GAZ', YES, B(Q('tur'), .3), 80, 84)
    elif i == 9:
        if u < .47: damga(L, '1 TUR ≈ 1,2 LİTRE', MAVI, B(.2, .3) * (u < .46), 80, 100, 140)
        else:
            q = B(d * .48, .3); L.ciz(lambda c: panel(c, 60, 70, 960, 270, q, SARI)); L.yazi(f'{int(round(k["tur"]))} TUR', 540, 175, 150, SARI, q, 900, 'mm'); L.yazi('1 metreküp gaz için', 540, 292, 50, BEY, q, 700, 'mm')
    elif i == 10:
        if u < .34: damga(L, 'KOMBİ YANIYOR', TURC, B(.1, .3) * (u < .32), 80, 96); etiket(L, N('dgos'), 560, 1230, 'Hızlı döner', '', B(.10 * d), SARI, 52)
        elif s < Q('her'): damga(L, 'KOMBİ KAPALI', BEY, 1, 80, 96); damga(L, 'SAYAÇ DURDU', YES, B(.40 * d, .25), 225, 92)
        else:
            damga(L, 'HER ŞEY KAPALI', BEY, B(Q('her'), .3), 80, 92); damga(L, 'RAKAM İLERLİYOR MU?', SARI, B(Q('ilr'), .3), 225, 80); damga(L, 'KAÇAK OLABİLİR!', KIR, B(Q('kac'), .25), 1270, 104, 145); x, y = a['dsag']; x0, y0 = a['dsol']; q = B(Q('ilr'), .3)
            if q > 0: L.ciz(lambda c: (rr(c, x0 - 14, y0 - 12, x - x0 + 28, y - y0 + 24, 16), c.set_source_rgba(*SARI, q * (.55 + .45 * math.sin(s * 9))), c.set_line_width(10), c.stroke()))
    elif i == 11:
        if u < .47:
            damga(L, 'DÜĞMEYE DOKUNMA', KIR, B(.14 * d, .3), 80, 100); x, y = a['anah']; q = B(Q('dug'), .25)
            if q > 0: L.ciz(lambda c: carpi(c, x, y, 105, q, 26))
        elif s < Q('cam'): damga(L, '1 · VANAYI KAPAT', SARI, B(.47 * d, .25), 80, 100); etiket(L, N('vana'), 60, 1250, 'Gaz vanası', '', B(.49 * d, .3), KIR, 52)
        else: damga(L, '2 · CAMI AÇ', SARI, B(Q('cam'), .25), 80, 100); damga(L, '3 · DIŞARI ÇIK, ARA:', SARI, B(Q('dis11'), .25), 225, 76); damga(L, '187', YES, B(Q('y187'), .25), 370, 190, 220)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
KZ = dict(kutu=0.53, bil=0.79, asl=0.51, kor=0.16, oda=0.33, kap=0.69, kol=0.86, it=0.29, kar=0.55, otk=0.52, geri=0.8, mot=0.24, elk=0.37, bas=0.56, kol7=0.61, dis=0.17, rak=0.31, tur=0.56, her=0.51, ilr=0.67, kac=0.84, dug=0.27, cam=0.62, dis11=0.73, y187=0.83)
