"""Direksiyon · çizim stili çizelgesi (hibrit) ve etiketler (katman). ust.py içinde çalışır."""
MAVI = (.30, .78, 1); TURC = (1, .55, .12); MOR = (.75, .5, 1); TRK = (.20, .85, .82)
def KE(i, b, n=0, v=.5):
    """i. bölümde b ile başlayan n. kelimenin bölüm içi zamanı (sn); yoksa v oranı"""
    nr = lambda x: x.lower().replace('i̇', 'i').replace('ı', 'i'); b = tuple(nr(x) for x in ((b,) if isinstance(b, str) else b))
    z = [w['a'] - T0[i] for g in ALTY for w in g['w'] if T0[i] - .02 <= w['a'] < T0[i + 1] and nr(w['t']).startswith(b)]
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
    if i == 1: g = KE(1, ('bugün', 'şimdi'), 0, .6); return ara(im, 'sessizfilm', f, s, .15, .6, 'yan', g - .45, g - .05, 'capraz')
    elif i == 2: return tarama2(im, s, t)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 4: g = KE(4, 'düz', 0, .4) - .03 * d; return ara(im, 'suluboya', f, s, .25, .8, 'daire', g - .5, g - .05, 'daire')
    elif i == 7: return ara(im, 'tahta', f, s, .55 * d, .55 * d + .6, 'capraz')
    elif i == 9: return ara(im, 'ukiyoe', f, s, .7, 1.3, 'yan')
    elif i == 12: return montaj(im, f, s, d)
    return im
def basinc(L, b, q):
    """pistonun iki yanındaki basınç göstergesi"""
    if q <= 0: return
    sol, sag = .5 + .5 * b, .5 - .5 * b
    def fn(c):
        panel(c, 60, 225, 960, 120, q, SARI)
        for x, v in ((210, sol), (760, sag)): rr(c, x, 262, 230, 46, 16); c.set_source_rgba(1, 1, 1, .15 * q); c.fill(); rr(c, x, 262, max(32, 230 * (.12 + .88 * v)), 46, 16); c.set_source_rgba(.15 + .85 * v, .45 - .25 * v, 1 - .9 * v, q); c.fill()
    L.ciz(fn); L.yazi('SOL', 195, 285, 46, BEY, q, 900, 'rm'); L.yazi('SAĞ', 745, 285, 46, BEY, q, 900, 'rm'); None
def zaman(L, q, p):
    """1926 - 1951 zaman çizgisi; p: ilerleme"""
    if q <= 0: return
    L.ciz(lambda c: (panel(c, 60, 250, 960, 190, q, SARI), rr(c, 130, 380, 820, 16, 8), c.set_source_rgba(1, 1, 1, .2 * q), c.fill(), rr(c, 130, 380, max(16, 820 * p), 16, 8), c.set_source_rgba(*SARI, q), c.fill(), c.arc(130 + 820 * p, 388, 20, 0, 7), c.fill())); L.yazi('1926', 130, 320, 72, BEY, q); L.yazi(str(int(round(1926 + 25 * p))), 950, 320, 72, YES if p > .99 else SARI, q, 900, 'rm')
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.45: cl((s - t_) / sr) * cik; Q = lambda b, n=0, v=.5: KE(i, b, n, v)
    if i == 0:
        h = Q(('bu', 'sana'), 0, .65); baslik(L, 'DİREKSİYON', cik); damga(L, 'TEK PARMAKLA!', YES, B(Q('tek', 0, .2), .3) * (s < h - .05), 190, 100, 120); damga(L, 'GÜCÜ KİM VERDİ?', BEY, B(h, .3), 190, 92, 120)
    elif i == 1:
        g = Q(('bugün', 'şimdi'), 0, .6); damga(L, 'ESKİDEN TER DÖKERDİK', BEY, B(Q('eskiden', 0, .3), .3) * (s < g - .05), 80, 80); damga(L, 'YARDIMCIN: YAĞ', SARI, B(g, .3), 80, 104)
    elif i == 3:
        etiket(L, N('pin'), 60, 1365, 'Küçük dişli', '', B(Q('küçük', 0, .15)), SARI, 54); etiket(L, N('cub'), 60, 330, 'Dişli çubuk', '', B(Q(('uzun',), 0, .5)), BEY, 54); etiket(L, N('pis'), 640, 1365, 'Piston', '', B(Q('piston', 0, .9) - .35), YES, 56)
    elif i == 4:
        g = Q('düz', 0, .4); h = Q('piston', 0, .8); etiket(L, N('pom'), 620, 300, 'Yağ pompası', '', B(.3) * (s < g - .1), SARI, 54); damga(L, 'POMPA YAĞI DOLAŞTIRIR', SARI, B(.1, .3) * (s < g - .05), 80, 82); damga(L, 'DÜZ GİDERKEN: EŞİT', YES, B(g, .3) * (s < h - .05), 80, 90); damga(L, 'PİSTON KIPIRDAMAZ', YES, B(h, .3), 80, 92); basinc(L, k['bur'], B(g, .3))
    elif i == 5:
        g = Q(('içerideki',), 0, .35); h = Q(('yağın', 'yağa'), 0, .8); damga(L, 'DİREKSİYONU ÇEVİR', BEY, B(.1, .3) * (s < g - .05), 80, 90); etiket(L, N('bur'), 60, 1290, 'Burulma çubuğu', '', B(g) * (s < h - .6), SARI, 54); damga(L, 'ÇUBUK HAFİFÇE BURULUR', SARI, B(g, .3) * (s < h - .25), 80, 80); damga(L, 'YAĞIN YOLU AÇILIR', KIR, B(h - .2, .3), 80, 92)
    elif i == 6:
        g = Q('piston', 1 if Q('piston', 1, 0) > 0 else 0, .4); h = Q('tekerlekler', 0, .6); e = Q(('ağır', 'asıl'), 0, .8); damga(L, 'YAĞ TEK YANA DOLAR', KIR, B(.1, .3) * (s < g - .05), 80, 88); damga(L, 'PİSTON ÇUBUĞU İTER', YES, B(g, .3) * (s < h - .05), 80, 90); damga(L, 'TEKERLEKLER DÖNER', SARI, B(h, .3) * (s < e - .05), 80, 90); damga(L, 'AĞIR İŞİ YAĞ YAPAR', YES, B(e, .3), 80, 92); basinc(L, k['bur'], B(.2, .3)); x, y = N('pis'); q = B(g, .3) * (s < h); q > 0 and L.ciz(lambda c: ok2(c, x - 190, y + 190 , x + 60 + 14 * math.sin(t * 7), y + 190, 22, YES, q))
    elif i == 7:
        h = Q('bırakınca', 0, .6); e = Q(('yardım', 'yağ'), 0 if KE(7, 'yardım', 0, 0) > h else -1, .85) if False else h + .4 * (d - h); damga(L, 'ÇOK ZORLA: ÇOK YARDIM', SARI, B(.1, .3) * (s < h - .05), 80, 80); damga(L, 'BIRAK: YARDIM KESİLİR', YES, B(h, .3), 80, 82); q = B(.2, .3); b = k['bur']; q > 0 and L.ciz(lambda c: (panel(c, 60, 225, 960, 110, q, SARI), rr(c, 390, 252, 590, 56, 18), c.set_source_rgba(1, 1, 1, .15 * q), c.fill(), rr(c, 390, 252, max(38, 590 * b), 56, 18), c.set_source_rgba(.3 + .7 * b, .8 - .5 * b, .3, q), c.fill())); L.yazi('YARDIM', 95, 281, 54, BEY, q)
    elif i == 8:
        g = Q(('direksiyon', 'araba'), 0, .3); g = g if g > .15 * d else .3 * d; h = Q(('ama', 'fakat'), 0, .8); damga(L, 'YAĞ BİTERSE?', KIR, B(.1, .3) * (s < g - .05), 80, 108); damga(L, 'DİŞLİLER BAĞLI, DÖNER', YES, B(g, .3) * (s < h - .05), 80, 82); damga(L, 'AMA ÇOK AĞIRLAŞIR', KIR, B(h, .3), 80, 90)
    elif i == 9:
        h = Q(('seri', 'satılan', 'ama'), 0, .5); zaman(L, B(.3, .3), cl((s - h) / max(.4, .55 * (d - h)))); damga(L, 'İCAT: 1926', SARI, B(.15, .3) * (s < h - .05), 80, 108); damga(L, 'OTOMOBİLE 25 YIL SONRA', YES, B(h, .3), 80, 80); damga(L, 'Yeni araçlarda yardımcı: elektrik', BEY, B(h + .3, .3), 1290, 50, 92)
    elif i == 10:
        g = Q('yağ', 0, .5); h = Q(('ustana', 'hemen'), 0, .75); damga(L, 'DÖNERKEN SES Mİ VAR?', BEY, B(.1, .3) * (s < g - .05), 80, 82); damga(L, 'YAĞ AZALMIŞ OLABİLİR', KIR, B(g, .3) * (s < h - .05), 80, 84); damga(L, 'KONTROL ETTİR', YES, B(h, .3), 80, 108); etiket(L, N('sev'), 660, 330, 'Yağ seviyesi', '', B(g) * (s < h - .1), KIR, 52)
    elif i == 11:
        uyari(L, s); h = Q('pompa', 0, .5); e = Q('direksiyon', 0, .7); damga(L, 'GİDERKEN KAPATMA!', KIR, B(.35, .3) * (s < h - .05), 80, 92); damga(L, 'POMPA DURUR', SARI, B(h, .3) * (s < e - .05), 80, 108); damga(L, 'DİREKSİYON AĞIRLAŞIR', KIR, B(e, .3), 80, 84)
    elif i == 12: kapanis(L, s)
