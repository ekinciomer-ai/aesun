"""Yazıcı · çizim stili çizelgesi (hibrit) ve etiketler (katman). ust.py içinde çalışır."""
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
PMB = (1, .30, .62); CYN = (.25, .75, 1)
def hibrit(im, f, k):
    i, s, t, d, a = k['i'], k['s'], f / FPS, D[k['i']], k['a']
    if i == 2: return tarama2(im, s, t)
    elif i == 3: return ara(im, 'mavikopya', f, s, .75, 1.4, 'yan')
    elif i == 6: g = KE(6, ('delik', 'sıra'), 0, .8); return ara(im, 'suluboya', f, s, .35, .9, 'daire', g - .5, g - .05, 'daire')
    elif i == 7: return ara(im, 'riso', f, s, .62 * d, .62 * d + .6, 'capraz')
    elif i == 9: g = KE(9, 'bu', 0, .5); return ara(im, 'sessizfilm', f, s, g + 1.15, g + 1.6, 'yan')
    elif i == 10: g = KE(10, ('menüden', 'yazıcının'), 0, .7); return ara(im, 'piksel', f, s, g - .5, g, 'piksel', d - .7, d - .2, 'piksel')
    elif i == 12: return montaj(im, f, s, d)
    return im
def evre(L, p, q):
    """damla döngüsü: ısıt, kabarcık, damla, dol"""
    if q <= 0: return
    n = 0 if p < .09 else 1 if p < .36 else 2 if p < .58 else 3; AD = ('ISIT', 'KABARCIK', 'DAMLA', 'DOLDUR'); RN = (KIR, BEY, CYN, YES)
    def fn(c):
        for j in range(4): panel(c, 60 + 242 * j, 225, 232, 92, q * (1 if j == n else .55), RN[j] if j == n else None)
    L.ciz(fn)
    for j, a in enumerate(AD): L.yazi(a, 176 + 242 * j, 272, 38, RN[j] if j == n else (.6, .66, .75), q * (1 if j == n else .7), 900, 'mm')
def katman(L, f, k):
    i, u, s, a = k['i'], k['u'], k['s'], k['a']; N = lambda q: tuple(a[q]); d = D[i]; t = f / FPS; cik = 1 - cl((s - d + .18) / .15); B = lambda t_, sr=.45: cl((s - t_) / sr) * cik; Q = lambda b, n=0, v=.5: KE(i, b, n, v)
    if i == 0:
        g = Q('milyonlarca', 0, .25); h = Q('nasıl', 0, .8); baslik(L, 'YAZICI', cik); damga(L, 'MİLYONLARCA DAMLA', CYN, B(g, .3) * (s < h - .25), 190, 92, 120); damga(L, 'NASIL ATIYOR?', BEY, B(h - .2, .3), 190, 100, 120)
    elif i == 1:
        g = Q(('kafası', 'hayır'), 0, .4); h = Q('damlaları', 0, .7); damga(L, 'KÂĞIDA SÜRMEZ', BEY, B(.1, .3) * (s < g - .05), 80, 100); damga(L, 'KAFA KÂĞIDA DEĞMEZ', KIR, B(g, .3) * (s < h - .05), 80, 88); damga(L, 'DAMLAYI FIRLATIR', YES, B(h, .3), 80, 98); etiket(L, N('ara'), 60, 1270, 'Arada yaklaşık 1 mm', '', B(g + .2), SARI, 52)
    elif i == 3:
        etiket(L, N('dep'), 60, 250, 'Mürekkep deposu', '', B(Q('mürekkep', 0, .1)), CYN, 54); etiket(L, N('del_'), 60, 1290, 'İncecik delikler', '', B(Q('incecik', 0, .4)), YES, 54); etiket(L, N('isit'), 560, 470, 'Minik ısıtıcı', '', B(Q(('ısıtıcı',), 0, .85) - .3), KIR, 54)
    elif i == 4:
        g = Q(('saniyenin',), 0, .3); h = Q('kaynar', 0, .7); evre(L, k['p'], B(.2)); damga(L, 'ISITICI YANAR', KIR, B(.1, .3) * (s < g - .05), 80, 104); damga(L, 'SANİYENİN MİLYONDA BİRİ', SARI, B(g, .3) * (s < h - .05), 80, 80); damga(L, 'KABARCIK DOĞAR', BEY, B(h, .3), 80, 100)
    elif i == 5:
        g = Q(('fırla',), 0, .8); evre(L, k['p'], cik); damga(L, 'KABARCIK İTER', BEY, B(.1, .3) * (s < g - .05), 80, 104); damga(L, 'DAMLA FIRLAR!', CYN, B(g, .3), 80, 108); x, y = N('kab'); q = B(.35 * d, .3) * (s < g); q > 0 and [L.ciz(lambda c, e=e: okdik(c, x + e, y + 20, y + 190, q, SARI, t)) for e in (-150, 150)]
        if k['p'] > .44: z = s - g; 0 < z < 1 and patlama(L, 'PAT!', 800, 1240, z, 104)
    elif i == 6:
        g = Q('mürekkep', 0, .5); h = Q(('delik', 'sıra'), 0, .8); evre(L, k['p'], cik); damga(L, 'KABARCIK SÖNER', BEY, B(.1, .3) * (s < g - .05), 80, 100); damga(L, 'YENİ MÜREKKEP DOLAR', CYN, B(g, .3) * (s < h - .05), 80, 86); damga(L, 'DELİK YENİDEN HAZIR', YES, B(h, .3), 80, 88)
    elif i == 7:
        g = Q('kâğıt', 0, .25); h = Q('yüzlerce', 0, .5); e = Q('resim', 0, .75); damga(L, 'KAFA SAĞA SOLA', SARI, B(.1, .3) * (s < g - .05), 80, 100); damga(L, 'KÂĞIT ADIM ADIM', CYN, B(g, .3) * (s < h - .05), 80, 96); damga(L, 'YÜZLERCE DELİK', BEY, B(h, .3) * (s < e - .05), 80, 104); damga(L, 'RESİM ŞERİT ŞERİT', YES, B(e, .3), 80, 94)
    elif i == 8:
        h = Q('gözün', 0, .75); damga(L, 'RENKLER NEREDEN?', BEY, B(.1, .3) * (s < Q('mavi', 0, .35) - .05), 80, 92); q0 = (s < h - .05)
        for j, (b, y_, r, v) in enumerate((('mavi', 'MAVİ', CYN, .35), ('pembe', 'PEMBE', PMB, .42), ('sarı', 'SARI', (1, .85, .1), .48), ('siyah', 'SİYAH', (.75, .78, .82), .55))):
            q = B(Q(b, 0, v), .25) * q0; q > 0 and (L.ciz(lambda c: panel(c, 60 + 242 * j, 80, 232, 120, q, r)), L.yazi(y_, 176 + 242 * j, 142, 50, r, q, 900, 'mm'))
        damga(L, 'GÖZÜN KARIŞTIRIR', YES, B(h, .3), 80, 96)
    elif i == 9:
        g = Q('bu', 0, .5); q = B(.25, .3) * (s < g - .15); etiket(L, N('sac'), 60, 330, 'Saç teli', '', q, SARI, 56); etiket(L, N('dlk'), 60, 1340, 'Yazıcı deliği', '', B(.6) * (s < g - .15), CYN, 54); sayac(L, '1 / 10', 'saç telinin onda biri (yaklaşık 0,01 mm)', SARI, B(Q('onda', 0, .3), .3) * (s < g - .15), 70, 150); damga(L, '1970’LER: BİR KAZA', SARI, B(g, .3) * (s < Q(('kazara',), 0, .8) - .3), 80, 92); damga(L, 'DEĞDİ VE FIŞKIRDI!', CYN, B(Q(('kazara',), 0, .8) - .25, .3), 80, 94)
    elif i == 10:
        g = Q(('bazı', 'delikler'), 0, .35); h = Q(('menüden', 'yazıcının'), 0, .7); damga(L, 'BEYAZ ÇİZGİLER', BEY, B(.1, .3) * (s < g - .05), 80, 100); damga(L, 'MÜREKKEP KURUMUŞ', KIR, B(g, .3) * (s < h - .05), 80, 92); damga(L, 'KAFA TEMİZLİĞİ', YES, B(h, .3), 80, 106)
    elif i == 11:
        uyari(L, s); h = Q(('düğmesinden', 'önce'), 0, .4); e = Q(('böylece', 'kafa'), 0, .6); damga(L, 'FİŞTEN ÇEKME!', KIR, B(.35, .3) * (s < h - .05), 80, 108); q = B(1.0, .3) * (s < h - .1); q > 0 and L.ciz(lambda c: carpi(c, *N('fis'), 130, q)); damga(L, 'DÜĞMESİNDEN KAPAT', YES, B(h, .3) * (s < e - .05), 80, 90); damga(L, 'KAPAK DELİKLERİ ÖRTER', CYN, B(e, .3), 80, 82)
    elif i == 12: kapanis(L, s)
