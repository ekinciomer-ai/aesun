"""Su sayacı · çizim stili zaman çizelgesi (hibrit) ve bölüm etiketleri (katman). ust.py içinde çalışır."""
MAVI = (.30, .72, 1); TURK_ = (.25, .85, .80)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']; h = .42 * D[2]
    if i == 2:
        if h - .6 <= s < h: return tara(im, (s - h + .6) / .45, t)
        if h <= s < h + .7: return tara(im, (s - h - .1) / .6, t, True)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: return ara(im, 'suluboya', f, s, .8, 1.4, 'daire', d - .75, d - .15, 'daire', tuple(a['cark']))
    elif i == 5: return ara(im, 'kagit', f, s, .7, 1.3, 'capraz')
    elif i == 6: return ara(im, 'neon', f, s, d * KZ['neon'], d * KZ['neon'] + .5, 'daire', d - .7, d - .15, 'daire', tuple(a['miko']))
    elif i == 7: return ara(im, 'tahta', f, s, .7, 1.3, 'yan')
    elif i == 8: return ara(im, 'piksel', f, s, d * .60 + .25, d * .60 + .75, 'piksel')
    elif i == 9: return ara(im, 'roman', f, s, d * .44 + .25, d * .44 + .7, 'capraz')
    elif i == 12: return montaj(im, f, s, d)
    return im
def damga(L, yz, renk, q, y=80, b=92, h=130):
    b = int(min(b, b * 880 / F(b).getlength(yz)))
    if q > 0: L.ciz(lambda c: panel(c, 60, y, 960, h, q, renk)); L.yazi(yz, 540, y + h / 2 + 2, b, renk, q, 900, 'mm')
def donus(c, x, y, r, a, renk, q, w=12):
    c.set_source_rgba(*renk, q); c.set_line_width(w); c.set_line_cap(1)
    for z in (0, math.pi):
        c.save(); c.translate(x, y); c.scale(1, .34); c.new_sub_path(); c.arc(0, 0, r, a + z, a + z + 2.1); c.restore(); c.stroke()
        e = a + z; px, py = x + r * math.cos(e), y + .34 * r * math.sin(e); tx, ty = math.sin(e), -.34 * math.cos(e); n = math.hypot(tx, ty); tx, ty = tx / n, ty / n
        c.move_to(px + tx * 30, py + ty * 30); c.line_to(px - ty * 20, py + tx * 20); c.line_to(px + ty * 20, py - tx * 20); c.close_path(); c.fill()
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.55: cl((s - t_) / sr) * cik; Q = lambda n: d * KZ[n]
    if i == 0:
        L.ciz(lambda c: panel(c, 60, 70, F(58).getlength('SU SAYACI') + 56, 96, cik, SARI)); L.yazi('SU SAYACI', 88, 119, 58, SARI, cik)
        if .10 * d < s < .10 * d + 1: patlama(L, 'ŞIRRR!', 790, 460, s - .10 * d, 96)
        if s > Q('kim'): L.yazi('KİM SAYIYOR?', 540, 1330, 112, SARI, B(Q('kim'), .3), 900, 'mm', 10)
    elif i == 1:
        etiket(L, N('sayac'), 60, 250, 'Su sayacı', '', B(.35, .4), SARI, 56)
        damga(L, 'PİL YOK', YES, B(Q('pil'), .3), 1290, 104, 140)
    elif i == 3:
        etiket(L, N('cark'), 560, 1290, 'Çark', '', B(Q('cark')), TURK_, 50); etiket(L, N('mikalt'), 40, 1290, 'İki mıknatıs', '', B(Q('mik')), KIR, 50); etiket(L, N('disli'), 40, 400, 'Dişliler', '', B(Q('disli')), SARI, 50); etiket(L, N('rkir'), 620, 400, 'Rakamlar', '', B(Q('rakam')), BEY, 50)
    elif i == 4:
        etiket(L, N('giris'), 40, 1240, 'Su girer', '', B(.5), MAVI, 50)
        q = B(Q('cok'), .3)
        damga(L, 'ÇOK SU = ÇOK TUR', MAVI, q, 100, 88)
        L.ciz(lambda c: donus(c, a['cark'][0] - 60, a['cark'][1] + 40, 330, t * (2 + 3 * q), SARI, .9 * B(d * .3, .3)))
    elif i == 5:
        etiket(L, N('islak'), 60, 1300, 'Islak bölme', 'çark burada', B(Q('islak')), MAVI, 52); etiket(L, N('kuru'), 60, 150, 'Kuru bölme', 'rakamlar burada', B(Q('kuru')), SARI, 52); etiket(L, N('plaka'), 620, 1300, 'Duvar', 'delik yok', B(Q('delik')), KIR, 52)
    elif i == 6:
        x, y0, y1 = a['miko'][0], a['mikust'][1], a['mikalt'][1]
        q = B(Q('neon') + .3, .4)
        if q > 0: L.ciz(lambda c: [(c.set_source_rgba(1, .85, .3, .85 * q * (.45 + .55 * abs(math.sin(t * 5 + n)))), c.set_line_width(7), c.move_to(x + sx * (120 + 62 * n), y1 + 30), c.curve_to(x + sx * (180 + 95 * n), y1 - 20, x + sx * (180 + 95 * n), y0 + 20, x + sx * (120 + 62 * n), y0 - 30), c.stroke()) for sx in (-1, 1) for n in range(3)])
        etiket(L, N('mikalt'), 60, 1310, 'Alt mıknatıs', 'çarkla döner', B(Q('alt')), KIR, 50); etiket(L, N('mikust'), 60, 130, 'Üst mıknatıs', 'peşinden sürüklenir', B(Q('ust')), MAVI, 50)
    elif i == 7:
        etiket(L, N('pin'), 560, 1290, 'Küçük dişli', 'hızlı', B(Q('hizli')), KIR, 50); etiket(L, N('disli'), 40, 1290, 'Büyük dişli', 'yavaş', B(Q('yavas')), YES, 50)
        damga(L, 'HIZ DÜŞER, SAYI OLUR', SARI, B(Q('sayi'), .3), 100, 76)
    elif i == 8:
        if u < .60: etiket(L, N('rakam'), 50, 170, 'Siyah: m³', 'metreküp', B(Q('siyah')), BEY, 56); etiket(L, N('rkir'), 640, 170, 'Kırmızı', 'litre', B(Q('kirm')), KIR, 56)
        else:
            q = cl((s - .60 * d) / .3) * cik; damga(L, '1 m³ = 1.000 LİTRE', SARI, q, 100, 92, 150); etiket(L, N('litre'), 60, 330, '1 litre', '', B(.60 * d + .5), SARI, 46)
    elif i == 9:
        if u < .44: damga(L, 'SANİYEDE 1 DAMLA', MAVI, B(.15, .3), 100, 88); etiket(L, N('musluk'), 640, 420, 'Kaçak', '', B(.4), KIR, 50)
        else:
            q = cl((u - .46) / .42); L.ciz(lambda c: panel(c, 60, 90, 960, 210, 1, KIR)); L.yazi(('KAÇ LİTRE?' if q < .06 else f'{int(round(11000 * q, -2)):,}'.replace(',', '.') + ('+' if q >= 1 else '') + ' LİTRE'), 540, 170, 104, KIR, cik, 900, 'mm'); L.yazi('bir yılda', 540, 256, 48, BEY, cik, 700, 'mm')
    elif i == 10:
        if u < .46: damga(L, '1 · MUSLUKLARI KAPAT', YES, B(Q('kapat'), .3), 100, 76)
        else:
            q = cl((u - .46) / .22); st = 2 * q; damga(L, '2 · İKİ SAAT BEKLE' if u < .68 else 'RAKAM DEĞİŞTİ: KAÇAK VAR', YES if u < .68 else KIR, cl((s - .46 * d) / .3) * cik, 100, 80 if u < .68 else 64)
            def saat(c):
                c.new_path(); c.arc(860, 420, 120, 0, 7); c.set_source_rgba(*KOY, .92); c.fill_preserve(); c.set_source_rgba(*SARI, 1); c.set_line_width(10); c.stroke(); c.set_line_cap(1)
                for z in range(12): w = z * math.pi / 6; c.move_to(860 + 98 * math.cos(w), 420 + 98 * math.sin(w)); c.line_to(860 + 108 * math.cos(w), 420 + 108 * math.sin(w)); c.stroke()
                for w, l, g in ((st * 2 * math.pi, 88, 8), (st * math.pi / 6 + math.pi / 2, 56, 13)): c.set_source_rgba(1, 1, 1, 1); c.set_line_width(g); c.move_to(860, 420); c.line_to(860 + l * math.sin(w), 420 - l * math.cos(w)); c.stroke()
            L.ciz(saat)
            if u > .68: q2 = B(.68 * d, .3); x, y = a['skir']; L.ciz(lambda c: (c.set_source_rgba(*SARI, q2), c.set_line_width(9), rr(c, x - 105, y - 78, 270, 156, 20), c.stroke()))
    elif i == 11:
        if u < .62:
            damga(L, 'ATEŞ YOK · SICAK SU YOK', KIR, B(.1, .3), 80, 72); x, y = a['alev']; q = B(d * .22, .25)
            if q > 0: L.ciz(lambda c: (c.set_source_rgba(*KIR, q), c.set_line_width(30), c.set_line_cap(1), c.new_sub_path(), c.arc(min(x, 860), y, 150, 0, 7), c.stroke(), c.move_to(min(x, 860) - 104, y - 104), c.line_to(min(x, 860) + 104, y + 104), c.stroke()))
        else: damga(L, 'VANAYI KAPAT', YES, cl((s - .62 * d) / .3) * cik, 80, 96); etiket(L, N('vana'), 60, 1300, 'Vana', 'sonra su idaresini ara', B(.70 * d), YES, 52)
        L.ciz(lambda c: (c.set_source_rgba(*KIR, max(0, .75 * math.sin(s * 9)) * max(0, 1 - s / 1.4)), c.set_line_width(46), c.rectangle(0, 0, W, H), c.stroke()))
    elif i == 12: kapanis(L, s)
KZ = dict(kim=.72, pil=.64, cark=.10, mik=.34, disli=.54, rakam=.80, cok=.62, islak=.10, kuru=.34, delik=.72, neon=.28, alt=.30, ust=.50, hizli=.40, yavas=.62, sayi=.78, siyah=.04, kirm=.38, kapat=.28)
