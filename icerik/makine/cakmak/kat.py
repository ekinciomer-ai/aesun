"""Çakmak · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
MAVI = (.30, .78, 1); TURC = (1, .55, .12)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'suluboya', f, s, .8, 1.4, 'daire', d - .75, d - .15, 'daire', tuple(a['temas']))
    elif i == 6: return ara(im, 'kagit', f, s, .7, 1.3, 'capraz')
    elif i == 7: return ara(im, 'tahta', f, s, .7, 1.3, 'yan')
    elif i == 9: return ara(im, 'sessizfilm', f, s, .5, 1.0, 'yan')
    elif i == 10: return ara(im, 'roman', f, s, d * .72 + .1, d * .72 + .6, 'capraz')
    elif i == 12: return montaj(im, f, s, d)
    return im
def damga(L, yz, renk, q, y=80, b=92, h=130):
    b = int(min(b, b * 880 / F(b).getlength(yz)))
    if q > 0: L.ciz(lambda c: panel(c, 60, y, 960, h, q, renk)); L.yazi(yz, 540, y + h / 2 + 2, b, renk, q, 900, 'mm')
def ok2(c, x0, y0, x1, y1, w, r, a=1):
    n = math.hypot(x1 - x0, y1 - y0) + 1e-6; tx, ty = (x1 - x0) / n, (y1 - y0) / n; c.set_source_rgba(*r, a); c.set_line_width(w); c.set_line_cap(1); c.move_to(x0, y0); c.line_to(x1 - tx * w * 1.6, y1 - ty * w * 1.6); c.stroke()
    bx, by = x1 - tx * w * 2.4, y1 - ty * w * 2.4; c.move_to(x1, y1); c.line_to(bx - ty * w * 1.7, by + tx * w * 1.7); c.line_to(bx + ty * w * 1.7, by - tx * w * 1.7); c.close_path(); c.fill()
def carpi(c, x, y, r, q, w=30): c.set_source_rgba(*KIR, q); c.set_line_width(w); c.set_line_cap(1); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke(); c.move_to(x - r * .69, y - r * .69); c.line_to(x + r * .69, y + r * .69); c.stroke()
def tamam(c, x, y, r, q, w=30): c.set_source_rgba(*YES, q); c.set_line_width(w); c.set_line_cap(1); c.set_line_join(1); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke(); c.move_to(x - r * .5, y); c.line_to(x - r * .12, y + r * .42); c.line_to(x + r * .55, y - r * .42); c.stroke()
def gosterge(L, der, mak, renk, yz, q, y=70):
    if q <= 0: return
    def fn(c): panel(c, 60, y, 960, 250, q, renk); c.set_source_rgba(1, 1, 1, .2 * q); rr(c, 100, y + 200, 880, 26, 13); c.fill(); c.set_source_rgba(*renk, q); rr(c, 100, y + 200, max(26, 880 * min(1, der / mak)), 26, 13); c.fill()
    L.ciz(fn); L.yazi(f'{int(round(der)):,}'.replace(',', '.') + '°C', 540, y + 78, 122, renk, q, 900, 'mm'); L.yazi(yz, 540, y + 166, 44, BEY, q, 700, 'mm')
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda n: d * KZ[n]
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('ÇAKMAK') + 56, 96, cik, SARI)); L.yazi('ÇAKMAK', 88, 119, 58, SARI, cik)
        if .10 * d < s < .10 * d + 1: patlama(L, 'ÇIT!', 790, 330, s - .10 * d, 130)
        if s > Q('ner'): L.yazi('NEREDEN DOĞUYOR?', 540, 1330, 86, SARI, B(Q('ner'), .3), 900, 'mm', 10)
    elif i == 1:
        x, y = a['kaya']; q = B(.3, .3); L.yazi('TAŞ MI?', 270, 330, 84, BEY, q * (s < Q('asl')), 900, 'mm', 10); L.yazi('METAL Mİ?', 800, 330, 84, BEY, q * (s < Q('asl')), 900, 'mm', 10); x_ = B(Q('asl'), .25)
        if x_ > 0: L.ciz(lambda c: carpi(c, x, y, 150, x_)); damga(L, 'TAŞ DEĞİL', KIR, x_, 80, 96)
        etiket(L, N('metal'), 420, 1240, 'Çakmak taşı', '', B(Q('met')), YES, 60); damga(L, 'METAL!', YES, B(Q('met'), .25), 225, 110)
    elif i == 3:
        etiket(L, N('cark'), 640, 330, 'Çark', '', B(Q('cark')), SARI, 54); etiket(L, N('tas'), 640, 520, 'Çakmak taşı', '', B(Q('tas')), KIR, 54); etiket(L, N('yay'), 690, 1040, 'Yay', '', B(Q('yay')), BEY, 54); etiket(L, N('sivi'), 40, 1230, 'Sıvı gaz', '', B(Q('siv')), MAVI, 54)
    elif i == 4:
        damga(L, 'ÇARK TAŞI KAZIR', SARI, B(.2, .3) * (s < Q('hav')), 80, 96); damga(L, 'HAVADA YANAR!', TURC, B(Q('hav'), .3), 80, 100); etiket(L, N('temas'), 40, 1280, 'Metal tozu', '', B(Q('toz')), KIR, 56)
    elif i == 5:
        damga(L, 'KIVILCIM BU!', SARI, B(.0, .25) * (s < Q('bin') - .15), 80, 110); q = B(Q('bin'), .3); gosterge(L, 3000 * eo(Q('bin'), Q('bin') + 1.2, s), 3000, KIR, 'kıvılcımın sıcaklığı (en çok)', q); etiket(L, N('kiv'), 60, 1280, 'Minicik', 'hemen söner', B(Q('son')), BEY, 56)
    elif i == 6:
        x, y = a['kol']; q = B(Q('kol'), .3); g = 20 * math.sin(s * 7)
        if q > 0: L.ciz(lambda c: ok2(c, min(960, x), y - 330 + g, min(960, x), y - 190 + g, 28, SARI, q))
        damga(L, 'KOLA BASAR', SARI, B(.15, .3) * (s < Q('kalk')), 80, 100); damga(L, 'GAZIN YOLU AÇILIR', YES, B(Q('kalk'), .3), 80, 92); etiket(L, N('kapak'), 40, 1290, 'Kapak kalkar', '', B(Q('kalk')), KIR, 54); etiket(L, N('gaz'), 60, 330, 'Gaz çıkar', '', B(Q('cik')), MAVI, 54)
    elif i == 7:
        ac = s > Q('acl'); damga(L, 'BASINÇ ALTINDA: SIVI', MAVI, B(.2, .3) * (not ac), 80, 82); damga(L, 'YOL AÇILDI: KAYNAR', TURC, B(Q('acl'), .25), 80, 84); etiket(L, N('sivi'), 40, 1290, 'Sıvı gaz', '', B(.10 * d) * (not ac), MAVI, 56); etiket(L, N('gaz'), 560, 330, 'Gaza dönüşür', '', B(Q('gzd')), TURC, 54)
    elif i == 8:
        if .22 * d < s < .22 * d + 1: patlama(L, 'PUF!', 800, 420, s - .22 * d, 130)
        damga(L, 'KIVILCIM + GAZ = ALEV', TURC, B(.40 * d, .3) * (u < .59), 80, 84); damga(L, 'PARMAĞINI ÇEK: YOL KAPANIR', BEY, B(.60 * d, .3), 80, 80); etiket(L, N('kapak'), 40, 1290, 'Kapak kapandı', '', B(.68 * d), KIR, 54)
    elif i == 9:
        q = cl(s / .3) * cik; L.ciz(lambda c: panel(c, 60, 70, 960, 250, q, SARI)); L.yazi('1903', 540, 165, 160, SARI, q, 900, 'mm'); L.yazi('kıvılcım çıkaran metal', 540, 278, 50, BEY, q, 700, 'mm'); etiket(L, N('cub'), 560, 420, 'Törpü sürünce kıvılcım', '', B(Q('ege')), TURC, 52)
    elif i == 10:
        if u < .40: damga(L, 'TAŞ YOK', KIR, B(Q('yok'), .3) * (u < .39), 80, 110); etiket(L, N('dugme'), 520, 1290, 'Düğme yayı gerer', '', B(.12 * d) * (u < .39), SARI, 50)
        elif u < .69:
            etiket(L, N('kcek'), 560, 300, 'Çekiç', '', B(.42 * d, .3) * (u < .68), BEY, 56); etiket(L, N('kris'), 40, 1230, 'Kristal', '', B(Q('kri'), .3) * (u < .68), (.75, .5, 1), 58)
            if .645 * d < s < .72 * d: patlama(L, 'TAK!', 300, 480, s - .645 * d, 120)
        else: damga(L, 'ELEKTRİK KIVILCIMI', MAVI, B(.72 * d, .3), 80, 88); etiket(L, N('uc'), 480, 1120, 'Ucunda atlar', '', B(.75 * d), SARI, 54)
    elif i == 11:
        w = k['isi']; gosterge(L, 24 + 36 * w, 60, KIR if 24 + 36 * w > 50 else SARI, 'araba güneşte ısınıyor', B(.2, .3) * (s < Q('coc') - .1)); x, y = a['cak']; q = B(Q('elli'), .25) * (s < Q('coc') - .1)
        if q > 0: L.ciz(lambda c: carpi(c, x, y, 190, q)); damga(L, '50°C ÜSTÜ TEHLİKELİ', KIR, q, 335, 84)
        damga(L, 'ÇOCUKLARDAN UZAK TUT', SARI, B(Q('coc'), .25), 80, 80, 150)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
KZ = dict(ner=0.72, asl=0.57, met=0.79, cark=0.14, tas=0.38, yay=0.62, siv=0.84, hav=0.72, toz=0.38, bin=0.34, son=0.74, kol=0.24, kalk=0.55, cik=0.76, acl=0.6, gzd=0.82, ege=0.68, yok=0.2, kri=0.56, elli=0.47, coc=0.77)
