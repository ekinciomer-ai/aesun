from motor import *
KL = {}
def K(ad, bas=0., hiz=1.):
    k = (ad, bas, hiz)
    if k not in KL: KL[k] = Klip(UC if ad == '3d' else f'klip/{ad}.mp4', bas, hiz)
    return KL[k]
def g(ad, t, d, bas=0., z=(1.02, 1.09)): return renk(tam(K(ad, bas).al(t), z[0]+(z[1]-z[0])*t/d))
def grc(ad, bas=0., ust=None):
    def f(t, d):
        b, s, c = yuzey(g(ad, t, d, bas)); ust and ust(c, t, d); s.flush(); return b[:, :, :3]
    return f
def kgt(fn):
    def f(t, d): b, s, c = yuzey(kagit()); fn(c, t, d); s.flush(); return b[:, :, :3]
    return f
def ucb(bas, hiz, fn, sag=True):
    def f(t, d):
        z, r = dikey(K('3d', bas, hiz).al(t), sag); b, s, c = yuzey(z); fn(c, t, d, r); s.flush(); return b[:, :, :3]
    return f
def dunya_zemin(c, vur, t, oy=130):
    pr = lambda p: wp(p, oy=oy)
    for ad, rs in WJ:
        q = an(t, vur[ad][1], .5) if ad in vur else 0; yolciz(c, rs, pr); c.set_source_rgb(*(mix((.80, .74, .61), vur[ad][0], q) if ad in vur else (.80, .74, .61))); c.fill_preserve(); c.set_source_rgb(*KAG); c.set_line_width(1.4); c.stroke()
    return pr
def pin(c, x, y, s1, s2, t, t0, col, dx=0, dy=-70, sz=44):
    a = cl((t-t0)/.4)
    if a <= 0: return
    k = pop(a); c.set_source_rgb(*INK); c.set_line_width(3); c.move_to(x, y); c.line_to(x+dx*k, y+dy*k); c.stroke(); c.arc(x, y, 9*k, 0, 7); c.set_source_rgb(*INK); c.fill()
    c.save(); c.translate(x+dx, y+dy); c.scale(k, k); c.set_font_face(BLD); c.set_font_size(sz); w = max(c.text_extents(s1)[4], 0); c.set_font_size(sz*.72); w = max(w, c.text_extents(s2)[4])+44; h = sz*2.2; kutu(c, -w/2, -h, w, h, (1, .98, .93), 14); rr(c, -w/2, -h, w, h, 14); c.set_source_rgb(*col); c.set_line_width(5); c.stroke(); yaz(c, s1, 0, -h+sz*1.02, sz, INK, 'c'); yaz(c, s2, 0, -h+sz*1.86, sz*.72, col, 'c'); c.restore()
CIN, HIN, NIJ, ABD, TRK = 'China', 'India', 'Nigeria', 'United States of America', 'Turkey'
def R(ad): return next(r for a, r in WJ if a == ad)
def s_dunya(c, t, d):
    pr = dunya_zemin(c, {CIN: (KIR, .3), TRK: (TUR, d*.55)}, t); baslik(c, 'Yer fıstığını kim üretiyor?', t); kaynak(c, 'FAOSTAT, 2024')
    x, y = merkez(R(CIN), pr); pin(c, x, y, 'Çin', '%34', t, .7, KIR, 40, -60, 56); x, y = merkez(R(TRK), pr); pin(c, x, y, 'Türkiye', '26. sırada', t, d*.6, TUR, -30, -110, 52)
def s_verim(c, t, d):
    baslik(c, 'Dönüm başına verim', t); kaynak(c, 'BATEM; Alparslan Üni. (FAO verisi)')
    for i, (ad, v, col, t0) in enumerate((('Dünya ortalaması', 165, (.62, .54, .42), .5), ('Türkiye', 400, TUR, 1.3))):
        y = 330+i*250; q = an(t, t0, 1.); yaz(c, ad, 90, y, 46); cubuk(c, 90, y+28, 1380, 104, v*q/400*.97, col); yaz(c, f'{v*q:.0f} kg', 90+max(150, 1400*v*q/400*.97)+34, y+100, 64, col if i else INK)
    a = cl((t-2.4)/.4); 
    if a > 0: c.save(); c.translate(1690, 330); c.scale(pop(a), pop(a)); c.arc(0, 0, 150, 0, 7); c.set_source_rgb(*YES); c.fill(); yaz(c, '2,5', 0, 22, 120, (1, 1, 1), 'c'); yaz(c, 'katı', 0, 76, 44, (1, 1, 1), 'c'); c.restore()
IL = {'Adana': (KIR, '%46', '89.832 ton'), 'Osmaniye': (TUR, '%24', '46.752 ton')}
def tr_ciz(c, t, vur, q=0., zum=2.1, sx=.5, sy=.52):
    pr = lambda p: trp(p, 98., 130., 165.); fx, fy = pr(np.array([35.75, 37.35])); gx, gy = pr(np.array([35.2, 39.0])); z = 1.12+(zum-1.12)*q
    c.save(); c.translate(W*(.5+(sx-.5)*q), H*(.55+(sy-.55)*q)); c.scale(z, z); c.translate(-(gx+(fx-gx)*q), -(gy+(fy-gy)*q))
    for ad, rs in TRJ:
        k = an(t, vur[ad][1], .5) if ad in vur else 0; yolciz(c, rs, pr); c.set_source_rgb(*(mix((.82, .76, .63), vur[ad][0], k) if ad in vur else (.82, .76, .63))); c.fill_preserve(); c.set_source_rgb(*KAG); c.set_line_width(2.4/z); c.stroke()
    m = c.get_matrix(); c.restore()
    def yer(ad): x, y = merkez(next(r for a, r in TRJ if a == ad), pr); return m.transform_point(x, y)
    return yer
def s_cukurova(c, t, d):
    z = ez((t-.6)/2.2); yer = tr_ciz(c, t, {k: (v[0], .8) for k, v in IL.items()}, z, sx=.62); baslik(c, 'Türkiye 2025', t); kaynak(c, 'TÜİK 2025 (Adana Ticaret Borsası)'); q = an(t, d*.45, 1.2)
    if t > d*.45: kutu(c, 90, 400, 620, 230, (1, .98, .93), 18, .95); yaz(c, tl(193619*q), 130, 520, 124, TUR); yaz(c, 'ton kabuklu yer fıstığı', 134, 584, 42, INK, f=NRM)
def s_iller(c, t, d):
    yer = tr_ciz(c, 9, {k: (v[0], 0) for k, v in IL.items()}, 1, 2.1+.05*t/d, .42, .62); baslik(c, 'Çukurova\'nın payı', t); kaynak(c, 'TÜİK 2025; Osmaniye İl Tarım verisi')
    x, y = yer('Adana'); pin(c, x, y, 'Adana', '%46 · 89.832 ton', t, .4, KIR, -230, -110, 54); x, y = yer('Osmaniye'); pin(c, x, y, 'Osmaniye', '%24 · 46.752 ton', t, d*.33, TUR, 300, 190, 54)
    for i in range(10):
        a = cl((t-d*.62-i*.07)/.25)
        if a > 0: k = pop(a); fistik(c, 1300+(i % 5)*118, 330+(i//5)*130, .44*k, i < 7)
    a = an(t, d*.74); a > 0 and (kutu(c, 1220, 240, 632, 380, (1, .98, .93), 24, 0), yaz(c, '10 kilonun 7\'si', 1536, 580, 56, KIR, 'c', a))
def fistik(c, x, y, s, dolu=True, ic=None):
    c.save(); c.translate(x, y); c.rotate(.5); c.scale(s, s); c.new_path(); c.move_to(-120, 0); c.curve_to(-120, -75, -35, -75, 0, -42); c.curve_to(35, -75, 125, -80, 125, 0); c.curve_to(125, 80, 35, 75, 0, 42); c.curve_to(-35, 75, -120, 75, -120, 0); c.close_path()
    col = (.83, .60, .30) if dolu else (.82, .76, .63); c.set_source_rgb(*(ic or col)); c.fill_preserve(); c.set_source_rgb(*((.45, .27, .10) if dolu or ic else (.70, .63, .50))); c.set_line_width(9); c.stroke()
    if dolu and not ic:
        c.set_line_width(5); 
        for q in (-28, 0, 28): c.move_to(-105, q*.8); c.curve_to(-60, q*1.6, -20, q*.8, 0, q*.8); c.curve_to(30, q*.8, 60, q*1.6, 110, q*.8); c.stroke()
    c.restore()
def u_tescil(c, t, d): serit(c, 'Osmaniye Yer Fıstığı', t, 'AB\'de korunan menşe adı · 2024'); kaynak(c, 'Kaynak: Osmaniye İl Tarım ve Orman Müdürlüğü', (1, 1, 1))
def s_pay(c, t, d):
    vur = {CIN: (KIR, d*.36), HIN: (TUR, d*.46), NIJ: (YES, d*.53), ABD: (MAV, d*.60), TRK: ((.45, .1, .4), d*.8)}; pr = dunya_zemin(c, vur, t); baslik(c, 'Dünya üretimi', t); kaynak(c, 'FAOSTAT 2024; ukragroconsult/INC')
    q = an(t, .5, 1.2); kutu(c, 90, 790, 470, 150, (1, .98, .93), 18, .94); yaz(c, f'{57.5*q:.1f}'.replace('.', ',')+' milyon ton', 116, 862, 50, KIR); yaz(c, 'dünya toplamı, kabuklu', 116, 912, 30, INK, f=NRM)
    for ad, s1, s2, dx, dy in ((CIN, 'Çin', '1.', 40, -50), (HIN, 'Hindistan', '2.', -70, 190), (NIJ, 'Nijerya', '3.', -90, 200), (ABD, 'ABD', '4.', 150, 150), (TRK, 'Türkiye', '%0,4', -20, -120)): x, y = merkez(R(ad), pr); pin(c, x, y, s1, s2, t, vur[ad][1]+.1, vur[ad][0], dx, dy, 40)
def u_ginofor(c, t, d, r):
    y = 330; yaz(c, 'Baklagil', 120, y, 96, SAR, a=an(t, .3)); yaz(c, 'nohut, fasulye ve soyanın akrabası', 120, y+58, 36, (1, 1, 1), a=an(t, .6), f=NRM)
    for i, (s, q) in enumerate((('1  Çiçek dalda açar', .30), ('2  Ginofor toprağa iner', .55), ('3  Kabuk karanlıkta oluşur', .80))): a = an(t, d*q); a > 0 and yaz(c, s, 120-40*(1-a), 540+i*92, 54, (1, 1, 1), a=a)
def s_besin(c, t, d):
    baslik(c, '100 gram çiğ yer fıstığında', t); kaynak(c, 'USDA FoodData Central'); p = (('Yağ', 49.2, TUR), ('Protein', 25.8, KIR), ('Karbonhidrat', 16.1, YES), ('Su ve kül', 8.9, (.62, .54, .42))); a0 = -math.pi/2; q = an(t, .5, 1.8)
    for ad, v, col in p: a1 = a0+2*math.pi*v/100*q; c.move_to(560, 590); c.arc(560, 590, 330, a0, a1); c.close_path(); c.set_source_rgb(*col); c.fill(); a0 = a1
    c.arc(560, 590, 175, 0, 7); c.set_source_rgb(*KAG); c.fill(); fistik(c, 560, 590, 1.0)
    for i, (ad, v, col) in enumerate(p[:3]): a = an(t, 1.+i*.6); kutu(c, 1060, 330+i*190, 28, 110, col, 10, a); yaz(c, f'{v:.1f}'.replace('.', ',')+' g', 1120, 405+i*190, 84, col, a=a); yaz(c, ad+(' (8,5 g lif)' if i == 2 else ''), 1120, 448+i*190, 36, INK, a=a, f=NRM)
def s_mineral(c, t, d):
    baslik(c, '100 gram, günlük ihtiyacın ne kadarı?', t); kaynak(c, 'USDA, çiğ yer fıstığı; günlük değer %')
    for i, (ad, mg, v, t0) in enumerate((('Magnezyum', '168 mg', 40, .22), ('Fosfor', '376 mg', 30, .42), ('Çinko', '3,3 mg', 30, .52), ('Demir', '4,6 mg', 25, .72), ('Potasyum', '705 mg', 15, .84))):
        y = 262+i*142; q = an(t, d*t0, .9); col = (KIR, TUR, MAV, (.55, .30, .16), YES)[i]; yaz(c, ad, 90, y+48, 50); yaz(c, mg, 90, y+90, 30, INK, f=NRM, a=.7); cubuk(c, 440, y+10, 1180, 66, v/50*q, col); yaz(c, f'%{v*q:.0f}', 1800, y+64, 66, col, 'r')
def u_alerji(c, t, d): serit(c, 'Alerji uyarısı', t, 'Yer fıstığı ciddi alerjik tepki yapabilir')
def u_sicak(c, t, d):
    serit(c, 'Sıcak iklim bitkisi', t); kaynak(c, 'Kaynak: BATEM', (1, 1, 1)); x, y0, hh = 1060, 860, 560; kutu(c, x-150, y0-hh-90, 300, hh+190, (.10, .07, .04), 26, .72); q = an(t, d*.3, 1.); v = 8+10*q+13*an(t, d*.6, 1.); f = lambda s: y0-(s-0)/40*hh
    kutu(c, x-22, y0-hh, 44, hh+20, (.95, .92, .86), 22); kutu(c, x-14, f(v), 28, y0-f(v)+20, KIR, 14); c.arc(x, y0+34, 42, 0, 7); c.set_source_rgb(*KIR); c.fill()
    if t > d*.6: c.rectangle(x-22, f(33), 44, f(28)-f(33)); c.set_source_rgba(*YES, .75); c.fill()
    yaz(c, f'{v:.0f}°C', x, y0-hh-28, 60, (1, 1, 1), 'c')
    if t > d*.3: sayac(c, '18°C', 'ekim için en az, toprakta', 560, 520, t, d*.3, sz=140)
    if t > d*.6: sayac(c, '28–33°C', 'en iyi gelişme', 560, 780, t, d*.6, (.62, .95, .35), 120)
def u_toprak(c, t, d, r):
    yaz(c, 'Nasıl toprak?', 700+140, 250, 80, SAR, a=an(t, .2))
    for i, (ok, s, q) in enumerate(((1, 'Kumlu tınlı, gevşek', .15), (1, 'Kil oranı %7\'nin altında', .3), (1, 'pH 6,0–6,4', .4), (0, 'Ağır killi toprak', .52), (0, 'Su göllenen tarla', .7))):
        a = an(t, d*q); y = 380+i*110
        if a > 0:
            c.arc(870, y-18, 30*pop(a), 0, 7); c.set_source_rgb(*(YES if ok else KIR)); c.fill(); c.set_source_rgb(1, 1, 1); c.set_line_width(8); c.set_line_cap(1)
            if ok: c.move_to(857, y-18); c.line_to(867, y-7); c.line_to(885, y-30); c.stroke()
            else: c.move_to(858, y-30); c.line_to(882, y-6); c.move_to(882, y-30); c.line_to(858, y-6); c.stroke()
            yaz(c, s, 930, y, 54, (1, 1, 1), a=a)
def u_kalsiyum(c, t, d, r):
    yaz(c, '1  Kalsiyum', 120, 280, 92, SAR, a=an(t, .3)); a = an(t, d*.45, 1.); x, y = 460, 620; c.set_line_width(64); c.set_source_rgba(1, 1, 1, .18*an(t, .5)); c.arc(x, y, 190, 0, 7); c.stroke(); c.set_source_rgb(.35, .78, 1); c.arc(x, y, 190, -math.pi/2, -math.pi/2+2*math.pi*.70*a); a > 0 and c.stroke(); yaz(c, f'%{70*a:.0f}', x, y+36, 110, (1, 1, 1), 'c'); yaz(c, 'topraktan, ginoforlarla', x, y+290, 40, (1, 1, 1), 'c', an(t, d*.6), NRM)
def u_jips(c, t, d): serit(c, 'Tarım alçısı (jips)', t, 'Çiçeklenme döneminde, toprak analizine göre'); kaynak(c, 'Kaynak: BATEM', (1, 1, 1))
def u_bakteri(c, t, d, r):
    yaz(c, '2  Doğru bakteri', 840, 280, 84, SAR, a=an(t, .2)); yaz(c, 'Köklerdeki yumrular havanın azotunu bağlar', 840, 340, 36, (1, 1, 1), a=an(t, .6), f=NRM); q = an(t, d*.72, .8)
    if t > d*.72: yaz(c, f'+%{30*q:.0f}', 840, 620, 210, (.62, .95, .35)); yaz(c, 'verim, ilk kez fıstık ekilen tarlada', 850, 690, 40, (1, 1, 1), f=NRM)
def s_su(c, t, d):
    baslik(c, '3  Damla sulama', t); kaynak(c, 'BATEM'); c.rectangle(0, 640, W, H-640); c.set_source_rgb(.46, .30, .17); c.fill(); c.rectangle(0, 640, W, 16); c.set_source_rgb(.36, .22, .12); c.fill()
    for i in range(6):
        x = 190+i*310; r = 40+75*an(t, .8+i*.1, 2.5); c.save(); c.translate(x, 660); c.scale(1.25, 1); c.arc(0, 0, r, 0, math.pi); c.set_source_rgb(.30, .20, .13); c.fill(); c.restore()
        c.set_line_width(12); c.set_source_rgb(.30, .50, .20); c.move_to(x+70, 640); c.line_to(x+70, 560); c.stroke()
        for k in range(7): an_ = -math.pi*(.08+k*.14); c.save(); c.translate(x+70, 565); c.rotate(an_+.04*math.sin(t*1.7+i+k)); c.scale(1, .42); c.arc(62, 0, 46, 0, 7); c.set_source_rgb(*((.25, .52, .20) if k % 2 else (.33, .62, .25))); c.fill(); c.restore()
        for k in range(2): q = (t*1.1+k*.5+i*.17) % 1; y = 624+34*q*q; c.arc(x, y, 7, 0, 7); c.set_source_rgb(.18, .55, .85); c.fill()
    c.set_line_width(20); c.set_line_cap(1); c.set_source_rgb(.10, .10, .11); c.move_to(-20, 616); c.line_to(W+20, 616); c.stroke()
    for x, s1, s2, q, col in ((560, '%25–40', 'verim artışı', .32, YES), (1360, '%40–50', 'su tasarrufu', .68, MAV)):
        a = cl((t-d*q)/.35)
        if a > 0: c.save(); c.translate(x, 330); c.scale(pop(a), pop(a)); yaz(c, s1, 0, 0, 150, col, 'c'); yaz(c, s2, 0, 62, 46, INK, 'c'); c.restore()
def s_olgun(c, t, d):
    baslik(c, 'Kabuğun içine bak', t, 'Koyu kahverengi iç yüzey = olgun fıstık'); kaynak(c, 'BATEM')
    for i in range(10):
        a = cl((t-.5-i*.10)/.3); x, y = 330+(i % 5)*315, 420+(i//5)*300
        if a > 0: q = an(t, d*.62+i*.10, .3) if i < 7 else 0; fistik(c, x, y, 1.0*pop(a), False, mix((.93, .84, .66), (.40, .22, .10), q))
    a = an(t, d*.80); a > 0 and yaz(c, '10 kabuğun 6–7\'si koyuysa söküm zamanı', W/2, 905, 54, KIR, 'c', a)
def s_kayip(c, t, d):
    baslik(c, 'Yanlış zamanda sökmenin bedeli', t, 'Dönüm başına kayıp, ABD Georgia denemesi'); kaynak(c, 'BATEM\'in aktardığı Georgia denemesi'); 
    c.set_source_rgb(*INK); c.set_line_width(5); c.move_to(200, 860); c.line_to(1720, 860); c.stroke()
    for i, (s, v, col, t0) in enumerate((('2 hafta erken', 74, TUR, .30), ('1 hafta erken', 21, (.93, .70, .40), .42), ('Tam zamanı', 0, YES, .5), ('1 hafta geç', 60, (.88, .50, .42), .58), ('2 hafta geç', 175, KIR, .66))):
        x = 230+i*305; q = an(t, d*t0, .8); h = 460*v/175*q; h > 2 and kutu(c, x, 860-h, 230, h, col, 12); yaz(c, s, x+115, 912, 36, INK, 'c'); yaz(c, f'−{v*q:.0f} kg' if v else 'kayıp yok', x+115, 845-h, 54 if v else 40, col, 'c', q)
def koklu(c, x, y, s, don=0., kopuk=0.):          # yer fıstığı bitkisi; (x,y)=boğaz, don=derece
    c.save(); c.translate(x, y); c.rotate(math.radians(don)); c.scale(s, s); c.set_line_cap(1)
    for i in range(9):
        a_ = math.radians(-160+i*17.5); L = 120+34*(i % 3); ex, ey = L*math.cos(a_), L*math.sin(a_); c.set_line_width(7); c.set_source_rgb(.36, .55, .22); c.move_to(0, 0); c.line_to(ex, ey); c.stroke()
        for k in (-1, 0, 1):
            c.save(); c.translate(ex, ey); c.rotate(a_+k*.8); c.scale(1, .55); c.arc(26, 0, 27, 0, 7); c.set_source_rgb(*((.25, .52, .20) if (i+k) % 2 else (.33, .62, .25))); c.fill(); c.restore()
    c.set_source_rgb(.72, .60, .40); c.set_line_width(8); c.move_to(0, 0); c.curve_to(6, 40, -8, 80, 4, 130); c.stroke()
    for i, (px, py) in enumerate(((-95, 62), (-52, 100), (52, 92), (98, 58), (-20, 128), (28, 134))):
        c.set_line_width(4); c.set_source_rgba(.60, .48, .28, 1-kopuk); c.move_to(0, 0); c.curve_to(px*.5, -6, px, 10, px, py-14); c.stroke()
        if kopuk < .5: fistik(c, px, py, .2)
    c.restore()
def s_sokum(c, t, d):
    baslik(c, 'Hasat üç adımda', t); kaynak(c, 'BATEM'); yy_ = 640
    for i, (q, ad, alt) in enumerate(((.02, 'Söküm', 'bıçak kökün altından geçer'), (.30, 'Ters çevirme', '7–10 gün güneşte kurur'), (.60, 'Harman', 'kabuk saptan ayrılır'))):
        a = an(t, d*q, .5)
        if a <= 0: continue
        x0 = 90+i*590; ts = max(0, t-d*q); c.save(); c.translate(0, 40*(1-a)); rr(c, x0, 190, 560, 690, 24); c.save(); c.clip(); c.push_group()
        c.rectangle(x0, 190, 560, 690); c.set_source_rgb(.99, .97, .91); c.fill(); c.rectangle(x0, yy_, 560, 120); c.set_source_rgb(.46, .30, .17); c.fill(); c.rectangle(x0, yy_, 560, 12); c.set_source_rgb(.36, .22, .12); c.fill()
        if i == 0:
            bx = x0+110+min(1, ts/2.6)*270; [koklu(c, px, yy_-(90*cl((bx-px+70)/110)), .95) for px in (x0+150, x0+400)]
            c.set_source_rgb(.30, .32, .35); c.move_to(bx-10, yy_-230); c.line_to(bx+16, yy_-230); c.line_to(bx+16, yy_+80); c.line_to(bx+84, yy_+104); c.line_to(bx-30, yy_+104); c.close_path(); c.fill()
        if i == 1:
            sx, sy = x0+455, 290
            for k in range(12): w = k*math.pi/6+t*.35; c.set_source_rgb(*SAR); c.set_line_width(9); c.move_to(sx+62*math.cos(w), sy+62*math.sin(w)); c.line_to(sx+86*math.cos(w), sy+86*math.sin(w)); c.stroke()
            c.arc(sx, sy, 50, 0, 7); c.set_source_rgb(1, .78, .15); c.fill(); q2 = ez(ts/1.1); [koklu(c, px, yy_-60-70*math.sin(math.pi*q2)-52*q2, .9, 180*q2) for px in (x0+165, x0+395)]
        if i == 2:
            kutu(c, x0+130, 330, 300, 170, (.85, .25, .12), 20); c.set_source_rgb(.70, .19, .09); c.move_to(x0+170, 500); c.line_to(x0+390, 500); c.line_to(x0+330, 560); c.line_to(x0+230, 560); c.close_path(); c.fill()
            c.save(); c.translate(x0+280, 415); c.rotate(t*5); c.set_source_rgb(1, .93, .85); c.set_line_width(12); [(c.move_to(0, 0), c.line_to(58*math.cos(k*math.pi/3), 58*math.sin(k*math.pi/3)), c.stroke()) for k in range(6)]; c.arc(0, 0, 16, 0, 7); c.fill(); c.restore()
            q3 = (ts*.8) % 1; koklu(c, x0+20+110*q3, 400, .5, 90)
            for k in range(7): q4 = (ts*1.0+k/7) % 1; fistik(c, x0+280+(k-3)*24*q4, 560+62*q4, .2)
            for k in range(min(16, int(ts*5))): fistik(c, x0+180+(k*61 % 200), yy_-6-(k//8)*22, .2)
            for k in range(8): q4 = (ts*.9+k/8) % 1; c.set_source_rgba(.45, .56, .25, 1-q4); c.set_line_width(7); xx = x0+430+110*q4; y_ = 390+90*q4*q4+(k*37 % 50); c.move_to(xx, y_); c.line_to(xx+22, y_-10); c.stroke()
        c.pop_group_to_source(); c.paint_with_alpha(a); c.restore(); yaz(c, f'{i+1}  {ad}', x0+28, 806, 46, KIR, 'l', a); yaz(c, alt, x0+28, 852, 32, INK, 'l', a, NRM); c.restore()
def u_sokum(c, t, d): serit(c, 'İki aşamalı hasat', t, 'Söküm → 7–10 gün güneş → harman'); kaynak(c, 'Kaynak: BATEM', (1, 1, 1))
def u_kurutma(c, t, d): serit(c, 'Kurutma', t, 'Küf ve aflatoksine karşı'); kaynak(c, 'Kaynak: BATEM', (1, 1, 1)); sayac(c, '%10\'un altı', 'tanede nem', W/2, 640, t, d*.38)
def adam(c, x, y, s, col): c.arc(x, y-62*s, 20*s, 0, 7); c.set_source_rgb(*col); c.fill(); kutu(c, x-24*s, y-38*s, 48*s, 74*s, col, 16*s)
def s_iscilik(c, t, d):
    baslik(c, 'Hasatta gereken iş gücü', t, 'Aynı alan için, İran\'daki deneme'); kaynak(c, 'Taghinazhad ve Rahmani, 2023')
    for k, (ad, n, x0, col, t0) in enumerate((('Elle hasat', 20, 140, INK, .15), ('Makineli hasat', 9, 1060, YES, .5))):
        yaz(c, ad, x0, 300, 56, col, a=an(t, d*t0))
        for i in range(20):
            a = cl((t-d*t0-i*.05)/.25)
            if a > 0: adam(c, x0+50+(i % 5)*145, 440+(i//5)*140, 1.05*pop(a), col if i < n else (.85, .79, .66))
    a = cl((t-d*.75)/.4); 
    if a > 0: c.save(); c.translate(W/2-35, 580); c.scale(pop(a), pop(a)); c.arc(0, 0, 105, 0, 7); c.set_source_rgb(*TUR); c.fill(); yaz(c, 'yaklaşık', 0, -18, 34, (1, 1, 1), 'c'); yaz(c, 'yarısı', 0, 42, 60, (1, 1, 1), 'c'); c.restore()
def u_ayar(c, t, d): serit(c, 'Makine kaybı artırabilir', t, 'Aynı denemede kayıp %6\'dan %10,6\'ya çıktı'); kaynak(c, 'Temsili görüntü · Kaynak: Taghinazhad ve Rahmani, 2023', (1, 1, 1))
def s_uydu(c, t, d):
    baslik(c, 'Uydu destekli dümenleme', t); kaynak(c, 'Vellidis ve ark., Agronomy 2014'); xo = t*150
    for k, (y0, ad, sap, col) in enumerate(((330, 'Elle sürüş', 26, KIR), (640, 'Uydu destekli', 0, YES))):
        kutu(c, 90, y0-80, 1180, 230, (.46, .30, .17), 16); c.save(); rr(c, 90, y0-80, 1180, 230, 16); c.clip()
        for r in (-36, 104):
            for i in range(-1, 26): bx = 90+i*56-(xo % 56); c.arc(bx, y0+r, 15, 0, 7); c.set_source_rgb(.30, .55, .22); c.fill()
        f = lambda x: sap*math.sin((x+xo)/150)
        for r in (-36, 104): c.set_line_width(12); c.set_source_rgba(*col, .85); [c.line_to(x, y0+r+f(x)) for x in range(90, 760, 8)]; c.stroke()
        yy_ = y0+34+f(760); kutu(c, 690, yy_-46, 170, 92, (.85, .25, .12), 16); kutu(c, 735, yy_-32, 70, 64, (.15, .12, .10), 10)
        for q in (-1, 1): kutu(c, 700, yy_+q*62-14, 60, 28, (.08, .08, .08), 8); kutu(c, 800, yy_+q*56-10, 40, 20, (.08, .08, .08), 6)
        c.restore(); kutu(c, 110, y0-64, 300, 54, (1, .98, .93), 12); yaz(c, ad, 126, y0-24, 36, col)
    if t > d*.62: q = an(t, d*.72, .9); kutu(c, 1330, 300, 500, 440, (1, .98, .93), 24); yaz(c, 'dönümde', 1580, 380, 44, INK, 'c', f=NRM); yaz(c, f'+{45*q:.0f}–{58*q:.0f}', 1580, 520, 128, YES, 'c'); yaz(c, 'kilo fazla fıstık', 1580, 600, 46, INK, 'c'); yaz(c, 'ABD, 2 yıllık deneme', 1580, 680, 32, INK, 'c', .7, NRM)
def u_tekno(c, t, d):
    serit(c, 'İşçiliği azaltan teknolojiler', t); kaynak(c, 'Temsili görüntü', (1, 1, 1))
    for i, s in enumerate(('Nem sensörlü sulama', 'Kontrollü kurutma', 'Renge göre ayıklama')): a = an(t, d*(.12+.2*i)); a > 0 and (kutu(c, 90, 300+i*110, 640*a, 86, (.10, .07, .04), 14, .8), a > .8 and yaz(c, s, 124, 358+i*110, 46, (1, 1, 1)))
def u_kapanis(c, t, d):
    a = an(t, .2); 
    if t < d*.55: serit(c, 'Gücümüz: verim', t, 'Sıradaki adım: kaybı ve işçiliği azaltmak')
    else: b = pop(cl((t-d*.55)/.4)); c.save(); c.translate(W/2, 470); c.scale(b, b); yaz(c, 'En büyük sorun sizce ne?', 0, 0, 104, (1, 1, 1), 'c', dis=22, dcol=(.08, .05, .03)); yaz(c, 'Yorumlara yazın', 0, 96, 60, SAR, 'c', dis=14, dcol=(.08, .05, .03)); c.restore(); yaz(c, 'TARIM LAB', W/2, 800, 54, (1, 1, 1), 'c', an(t, d*.7), dis=10)

SAHNE = {'dunya': kgt(s_dunya), 'verim': kgt(s_verim), 'cukurova': kgt(s_cukurova), 'iller': kgt(s_iller), 'tescil': grc('fistik_el', 0, u_tescil), 'pay': kgt(s_pay), 'ginofor': None, 'besin': kgt(s_besin), 'mineral': kgt(s_mineral), 'alerji': grc('ezme', 0, u_alerji), 'sicak': ucb(12.2, .26, lambda c, t, d, r: u_sicak(c, t, d)), 'toprak': ucb(53.2, .6, u_toprak, False), 'kalsiyum': ucb(44.6, .2, u_kalsiyum), 'jips': grc('toprak_el', 0, u_jips), 'bakteri': ucb(6.5, .5, u_bakteri, False), 'su': kgt(s_su), 'olgun': kgt(s_olgun), 'kayip': kgt(s_kayip), 'sokum': kgt(s_sokum), 'kurutma': grc('fistik_el', 6, u_kurutma), 'iscilik': kgt(s_iscilik), 'ayar': grc('tirmik', 0, u_ayar), 'uydu': kgt(s_uydu), 'teknoloji': grc('sulama', 0, u_tekno), 'kapanis': grc('gunbatimi', 0, u_kapanis)}
def _gin(t, d):                                    # çiçek → ginofor → kabuk: 3D filmin üç ayrı yeri
    q = t/d; bas, a0 = ((12.2, 0), (19.6, .42), (34.4, .72))[0 if q < .42 else 1 if q < .72 else 2]
    z, r = dikey(K('3d', bas, 1.05).al(t-a0*d)); b, s, c = yuzey(z); u_ginofor(c, t, d, r); s.flush(); return b[:, :, :3]
SAHNE['ginofor'] = _gin
