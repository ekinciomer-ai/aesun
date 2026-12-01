"""Fasulye kukla v2: kostüm sözlüğüyle her ülke/kişi; göz kırpma, bakış, kaş, ağız, kollar, nefes. Kodla, ücretsiz."""
import math, cairo

CIZGI = (0.13, 0.09, 0.07)
TEN = {"bugday": (0.85, 0.65, 0.38), "acik": (0.95, 0.80, 0.64), "pembe": (0.96, 0.78, 0.70), "esmer": (0.70, 0.50, 0.32)}

def golge(r, k=0.75): return tuple(x * k for x in r)

KADRO = {
    "denizci":   dict(ten="bugday", ust=(0.13, 0.19, 0.35), yaka=True, sapka="fes", kil="biyik"),
    "kaptan":    dict(ten="bugday", ust=(0.12, 0.17, 0.33), dugme=True, sapka="kasket", kil="biyik"),
    "mehmetcik": dict(ten="bugday", ust=(0.55, 0.50, 0.36), kemer=True, sapka="kabalak", kil="biyik"),
    "alman":     dict(ten="acik", ust=(0.48, 0.50, 0.45), dugme=True, sapka="sivri", kil="biyik"),
    "kaiser":    dict(ten="acik", ust=(0.45, 0.47, 0.44), dugme=True, madalya=True, sapka="sivri_kartal", kil="kaiser", pelerin=(0.36, 0.38, 0.36)),
    "george":    dict(ten="pembe", ust=(0.10, 0.12, 0.25), dugme=True, madalya=True, sapka="tac", kil="sakal_kisa"),
    "nikola":    dict(ten="pembe", ust=(0.32, 0.36, 0.26), dugme=True, madalya=True, sapka="furajka", kil="sakal"),
    "avusturya": dict(ten="acik", ust=(0.50, 0.58, 0.66), dugme=True, sapka="kepi", kil="biyik"),
    "arsiduk":   dict(ten="pembe", ust=(0.62, 0.74, 0.86), dugme=True, madalya=True, sapka="tuylu", kil="biyik_buyuk"),
    "sophie":    dict(ten="pembe", ust=(0.97, 0.96, 0.93), sapka="kadin", kil=None, kadin=True),
    "princip":   dict(ten="acik", ust=(0.18, 0.18, 0.20), sapka="kasket_duz", kil=None),
    "sofor":     dict(ten="acik", ust=(0.20, 0.22, 0.26), sapka="kasket_duz", kil="biyik"),
    "ingiliz":   dict(ten="pembe", ust=(0.55, 0.48, 0.32), kemer=True, sapka="brodie", kil=None),
    "fransiz":   dict(ten="pembe", ust=(0.45, 0.58, 0.75), dugme=True, sapka="adrian", kil="biyik"),
    "fransiz14": dict(ten="pembe", ust=(0.20, 0.25, 0.50), dugme=True, sapka="kepi_kirmizi", kil="biyik", pantolon=(0.70, 0.12, 0.12)),
    "rus":       dict(ten="pembe", ust=(0.42, 0.44, 0.30), kemer=True, sapka="furajka", kil="biyik"),
    "anzak":     dict(ten="bugday", ust=(0.60, 0.52, 0.34), kemer=True, sapka="anzak", kil=None),
    "amerikan":  dict(ten="pembe", ust=(0.42, 0.42, 0.28), kemer=True, sapka="brodie", kil=None),
    "churchill": dict(ten="pembe", ust=(0.12, 0.12, 0.14), papyon=True, sapka="melon", kil=None, tombul=True),
    "italyan":   dict(ten="bugday", ust=(0.45, 0.48, 0.40), dugme=True, sapka="kepi", kil="biyik"),
    "sivil":     dict(ten="bugday", ust=(0.42, 0.30, 0.22), sapka=None, kil="biyik"),
    "kadin_isci": dict(ten="pembe", ust=(0.35, 0.40, 0.50), sapka="bone", kil=None, kadin=True),
}

def _bean(c, w, h):
    c.new_path(); c.move_to(0, -h / 2)
    c.curve_to(w * 0.62, -h / 2, w * 0.58, -h * 0.05, w * 0.50, h * 0.12)
    c.curve_to(w * 0.44, h * 0.42, w * 0.30, h / 2, 0, h / 2)
    c.curve_to(-w * 0.34, h / 2, -w * 0.50, h * 0.40, -w * 0.52, h * 0.10)
    c.curve_to(-w * 0.58, -h * 0.10, -w * 0.60, -h / 2, 0, -h / 2); c.close_path()

def _st(c, lw, renk=CIZGI):
    c.set_source_rgb(*renk); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()

def _fill_st(c, renk, lw):
    c.set_source_rgb(*renk); c.fill_preserve(); _st(c, lw)

def _kol(c, x0, y0, s, aci, uzun, lw, renk, el):
    a = math.radians(aci); dx, dy = s * math.sin(a) * uzun, math.cos(a) * uzun
    mx, my = x0 + dx * 0.5 + s * uzun * 0.12, y0 + dy * 0.5
    for gen, rk in ((3.0, CIZGI), (1.7, renk)):
        c.move_to(x0, y0); c.curve_to(mx, my, mx, my, x0 + dx, y0 + dy); _st(c, lw * gen, rk)
    c.arc(x0 + dx, y0 + dy, lw * 2.1, 0, 2 * math.pi); _fill_st(c, el, lw * 0.4)
    return x0 + dx, y0 + dy

def _sapka(c, tip, W, H, lw, t):
    top = -H / 2
    if tip is None: return
    c.save()
    if tip == "fes":
        c.translate(W * 0.02, top + H * 0.06); c.rotate(-0.07); fw, fh = W * 0.30, H * 0.30
        c.move_to(-fw, 0); c.line_to(-fw * .78, -fh); c.line_to(fw * .78, -fh); c.line_to(fw, 0); c.curve_to(fw * .5, fh * .12, -fw * .5, fh * .12, -fw, 0)
        _fill_st(c, (0.55, 0.10, 0.11), lw * 1.3)
        s = math.sin(t * 3.1) * 0.18; c.move_to(0, -fh); c.curve_to(-fw * .5, -fh * .9, -fw * (.95 + s), -fh * .5, -fw * (1 + s), -fh * .15); _st(c, lw * 1.4)
    elif tip in ("kasket", "furajka", "kepi", "kepi_kirmizi"):
        renk = {"kasket": (0.08, 0.09, 0.14), "furajka": (0.38, 0.40, 0.28), "kepi": (0.45, 0.52, 0.58), "kepi_kirmizi": (0.70, 0.12, 0.12)}[tip]
        c.translate(0, top + H * 0.05)
        if tip.startswith("kepi"):
            c.rectangle(-W * 0.27, -H * 0.22, W * 0.54, H * 0.22); _fill_st(c, renk, lw * 1.2)
        else:
            c.save(); c.scale(1, 0.38); c.arc(0, -H * 0.18, W * 0.42, 0, 2 * math.pi); c.restore(); _fill_st(c, renk, lw * 1.2)
        c.move_to(-W * 0.30, H * 0.02); c.curve_to(-W * .05, H * .11, W * .25, H * .11, W * .40, H * .02); _st(c, lw * 1.6)
        c.arc(0, -H * 0.06, W * 0.045, 0, 2 * math.pi); c.set_source_rgb(0.86, 0.68, 0.22); c.fill()
    elif tip in ("sivri", "sivri_kartal"):
        c.translate(0, top + H * 0.08); c.save(); c.scale(1, 0.55); c.arc(0, 0, W * 0.40, math.pi, 2 * math.pi); c.restore(); c.close_path()
        _fill_st(c, (0.12, 0.11, 0.10), lw * 1.3)
        c.move_to(-W * .06, -H * .21); c.line_to(0, -H * .38); c.line_to(W * .06, -H * .21); c.close_path(); _fill_st(c, (0.80, 0.66, 0.30), lw)
        if tip == "sivri_kartal":
            c.arc(0, -H * 0.10, W * 0.08, 0, 2 * math.pi); _fill_st(c, (0.86, 0.72, 0.30), lw * 0.7)
        c.move_to(-W * .44, 0); c.line_to(W * .44, 0); _st(c, lw * 1.6)
    elif tip == "tac":
        c.translate(0, top + H * 0.04); w2 = W * 0.26
        c.move_to(-w2, 0); c.line_to(-w2, -H * .14); c.line_to(-w2 * .5, -H * .07); c.line_to(0, -H * .18); c.line_to(w2 * .5, -H * .07); c.line_to(w2, -H * .14); c.line_to(w2, 0); c.close_path()
        _fill_st(c, (0.92, 0.75, 0.22), lw * 1.2)
        for x in (-w2 * .5, 0, w2 * .5): c.arc(x, -H * .04, W * .025, 0, 6.3); c.set_source_rgb(0.75, 0.12, 0.15); c.fill()
    elif tip == "tuylu":
        c.translate(0, top + H * 0.08); c.save(); c.scale(1, 0.55); c.arc(0, 0, W * 0.38, math.pi, 2 * math.pi); c.restore(); c.close_path()
        _fill_st(c, (0.55, 0.60, 0.66), lw * 1.2)
        sway = math.sin(t * 2.3) * W * 0.04
        for i in range(7):
            c.move_to(0, -H * .18); c.curve_to(W * (0.05 + i * .03) + sway, -H * (.38 - i * .02), W * (.22 + i * .04) + sway, -H * (.30 - i * .03), W * (.30 + i * .04) + sway, -H * (.10 - i * .02))
            _st(c, lw * 1.6, (0.20, 0.55, 0.30))
    elif tip == "kadin":
        c.translate(0, top + H * 0.06); c.save(); c.scale(1, 0.25); c.arc(0, 0, W * 0.62, 0, 6.3); c.restore(); _fill_st(c, (0.97, 0.96, 0.92), lw * 1.2)
        c.save(); c.scale(1, .6); c.arc(0, -H * .1, W * .28, math.pi, 2 * math.pi); c.restore(); _fill_st(c, (0.97, 0.96, 0.92), lw * 1.2)
        c.arc(W * .18, -H * .07, W * .06, 0, 6.3); c.set_source_rgb(0.85, 0.35, 0.45); c.fill()
    elif tip == "kasket_duz":
        c.translate(0, top + H * 0.07); c.save(); c.scale(1, 0.42); c.arc(0, -H * .12, W * .40, math.pi * 1.0, math.pi * 2.0); c.restore(); c.close_path()
        _fill_st(c, (0.30, 0.28, 0.26), lw * 1.2); c.move_to(W * .05, 0); c.line_to(W * .44, H * .02); _st(c, lw * 1.8)
    elif tip in ("brodie", "adrian"):
        renk = (0.40, 0.42, 0.32) if tip == "brodie" else (0.45, 0.55, 0.68)
        c.translate(0, top + H * 0.08)
        if tip == "brodie":
            c.save(); c.scale(1, .22); c.arc(0, 0, W * .55, 0, 6.3); c.restore(); _fill_st(c, renk, lw * 1.2)
            c.save(); c.scale(1, .55); c.arc(0, -H * .02, W * .32, math.pi, 2 * math.pi); c.restore(); c.close_path(); _fill_st(c, renk, lw * 1.2)
        else:
            c.save(); c.scale(1, .55); c.arc(0, 0, W * .40, math.pi, 2 * math.pi); c.restore(); c.close_path(); _fill_st(c, renk, lw * 1.2)
            c.move_to(-W * .05, -H * .21); c.curve_to(0, -H * .27, 0, -H * .27, W * .05, -H * .21); _st(c, lw * 2.2, renk)
            c.move_to(-W * .46, 0); c.line_to(W * .46, 0); _st(c, lw * 1.8)
    elif tip == "kabalak":
        c.translate(0, top + H * 0.08); c.save(); c.scale(1, .6); c.arc(0, 0, W * .36, math.pi, 2 * math.pi); c.restore(); c.close_path()
        _fill_st(c, (0.62, 0.56, 0.40), lw * 1.2)
        for k in range(3):
            c.move_to(-W * .33, -H * (.03 + k * .055)); c.line_to(W * .33, -H * (.06 + k * .055)); _st(c, lw * .8, golge((0.62, 0.56, 0.40), .7))
    elif tip == "anzak":
        c.translate(0, top + H * 0.08); c.save(); c.scale(1, .22); c.arc(0, 0, W * .62, 0, 6.3); c.restore(); _fill_st(c, (0.55, 0.47, 0.32), lw * 1.2)
        c.save(); c.scale(1, .6); c.arc(0, -H * .02, W * .30, math.pi, 2 * math.pi); c.restore(); c.close_path(); _fill_st(c, (0.55, 0.47, 0.32), lw * 1.2)
        c.move_to(-W * .62, 0); c.curve_to(-W * .62, -H * .2, -W * .4, -H * .18, -W * .3, -H * .05); _fill_st(c, (0.50, 0.43, 0.29), lw)
    elif tip == "melon":
        c.translate(0, top + H * 0.08); c.save(); c.scale(1, .2); c.arc(0, 0, W * .42, 0, 6.3); c.restore(); _fill_st(c, (0.08, 0.08, 0.09), lw * 1.2)
        c.save(); c.scale(1, .8); c.arc(0, -H * .02, W * .26, math.pi, 2 * math.pi); c.restore(); c.close_path(); _fill_st(c, (0.08, 0.08, 0.09), lw * 1.2)
    elif tip == "bone":
        c.translate(0, top + H * 0.10); c.save(); c.scale(1, .6); c.arc(0, 0, W * .38, math.pi, 2 * math.pi); c.restore(); c.close_path()
        _fill_st(c, (0.80, 0.30, 0.30), lw * 1.2)
    c.restore()

def ciz(c, x, y, boy, tip="denizci", t=0.0, kirp=0.0, bak=(0.0, 0.0), agiz=0.0, sol_kol=8, sag_kol=-8,
        egim=0.0, kas=0.0, yon=1, ziplama=0.0, alfa=1.0):
    k = KADRO[tip]; ten = TEN[k["ten"]]
    W, H = boy * (0.62 if k.get("tombul") else 0.54), boy * 0.82; lw = boy * 0.018
    nefes = math.sin(t * 2 * math.pi / 3.2 + x * 0.01) * boy * 0.006
    c.save(); c.translate(x, y - ziplama * boy * 0.12); c.scale(yon, 1)
    if alfa < 1: c.push_group()
    for sx in (-0.17, 0.17):
        c.move_to(W * sx, -boy * 0.20); c.line_to(W * sx * 1.1, -boy * 0.02); _st(c, lw * 2.3)
        c.move_to(W * sx, -boy * 0.20); c.line_to(W * sx * 1.1, -boy * 0.02); _st(c, lw * 1.3, k.get("pantolon", golge(k["ust"], 0.8)))
        c.save(); c.translate(W * sx * 1.1 + lw, -boy * 0.012); c.scale(1.6, 1); c.arc(0, 0, lw * 1.5, math.pi, 2 * math.pi); c.restore()
        c.close_path(); c.set_source_rgb(*CIZGI); c.fill()
    c.save(); c.translate(0, -boy * 0.18 - H / 2 + nefes); c.rotate(math.radians(egim))
    sn = 1 + nefes / boy * 0.8; c.scale(sn, 1 / sn)
    if k.get("pelerin"):
        c.save(); c.translate(0, H * 0.05); c.move_to(-W * .55, -H * .05); c.curve_to(-W * .75, H * .3, -W * .6, H * .5, -W * .4, H * .52)
        c.line_to(W * .4, H * .52); c.curve_to(W * .6, H * .5, W * .75, H * .3, W * .55, -H * .05); c.close_path(); _fill_st(c, k["pelerin"], lw * 1.2); c.restore()
    _bean(c, W, H); c.set_source_rgb(*ten); c.fill_preserve(); c.save(); c.clip()
    c.arc(W * 0.35, H * 0.25, W * 0.55, 0, 2 * math.pi); c.set_source_rgba(*golge(ten, 0.78), 0.55); c.fill()
    alt = H * (0.10 if k.get("kadin") else 0.02)
    c.rectangle(-W, alt, 2 * W, H); c.set_source_rgb(*k["ust"]); c.fill()
    if k.get("kadin") and k["ust"][0] > 0.9:
        for i in range(4): c.move_to(-W * .5, alt + H * (.08 + i * .1)); c.line_to(W * .5, alt + H * (.08 + i * .1)); _st(c, lw * .5, (0.85, 0.83, 0.78))
    if k.get("yaka"):
        for i, yy in enumerate((0.02, 0.06)):
            c.move_to(-W * .6, H * yy); c.curve_to(-W * .2, H * (yy + .14), W * .2, H * (yy + .14), W * .6, H * yy); _st(c, lw * (.8 if i else 1.0), (0.95, 0.95, 0.95))
        c.move_to(-W * .14, H * .05); c.line_to(0, H * .20); c.line_to(W * .14, H * .05); c.close_path(); c.set_source_rgb(0.97, 0.97, 0.97); c.fill()
    if k.get("dugme"):
        for bx in (-0.10, 0.10):
            for by in (0.16, 0.28, 0.40): c.arc(W * bx, H * by, lw * 0.9, 0, 6.3); c.set_source_rgb(0.86, 0.68, 0.22); c.fill()
    if k.get("kemer"):
        c.rectangle(-W, H * .30, 2 * W, H * .06); c.set_source_rgb(0.30, 0.20, 0.12); c.fill()
        c.rectangle(-W * .06, H * .29, W * .12, H * .08); c.set_source_rgb(0.75, 0.62, 0.30); c.fill()
    if k.get("madalya"):
        for i, rk in enumerate(((0.85, 0.2, 0.2), (0.2, 0.4, 0.8), (0.9, 0.75, 0.2))):
            c.rectangle(-W * .36 + i * W * .07, H * .10, W * .055, H * .06); c.set_source_rgb(*rk); c.fill()
    if k.get("papyon"):
        c.move_to(0, H * .06); c.line_to(-W * .12, H * .01); c.line_to(-W * .12, H * .11); c.close_path()
        c.move_to(0, H * .06); c.line_to(W * .12, H * .01); c.line_to(W * .12, H * .11); c.close_path(); c.set_source_rgb(0.55, 0.1, 0.12); c.fill()
    c.save(); c.translate(-W * .22, -H * .34); c.rotate(-.5); c.scale(1, 2.2); c.arc(0, 0, W * .05, 0, 6.3); c.restore(); c.set_source_rgba(1, 1, 1, .35); c.fill()
    c.restore()
    _bean(c, W, H); _st(c, lw * 1.6)
    # yüz
    gy = -H * 0.20; gx = W * 0.17; er = W * 0.14
    for s in (-1, 1):
        ex = s * gx - W * 0.02
        c.save(); c.translate(ex, gy); c.scale(1, 1.12); c.arc(0, 0, er, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill_preserve(); _st(c, lw * .9)
        px, py = bak[0] * er * .42, bak[1] * er * .38
        c.arc(px, py, er * .46, 0, 6.3); c.set_source_rgb(.06, .05, .05); c.fill()
        c.arc(px - er * .14, py - er * .16, er * .13, 0, 6.3); c.set_source_rgb(1, 1, 1); c.fill()
        if kirp > 0.01:
            c.save(); c.arc(0, 0, er * 1.02, 0, 6.3); c.clip(); c.rectangle(-er * 1.2, -er * 1.2, er * 2.4, er * 2.4 * kirp); c.set_source_rgb(*ten); c.fill(); c.restore()
            c.move_to(-er, -er + er * 2 * kirp); c.line_to(er, -er + er * 2 * kirp); _st(c, lw * .8)
        c.restore()
        ky = gy - er * (1.45 + 0.35 * max(0, kas)); eg = er * 0.28 * max(0, -kas) * s
        c.move_to(ex - er * .7, ky - eg); c.line_to(ex + er * .7, ky + eg); _st(c, lw * 1.0)
    my = gy + er * 1.55; kil = k.get("kil")
    if kil in ("sakal", "sakal_kisa"):
        c.save(); c.translate(-W * .02, my + er * .6); uz = 1.0 if kil == "sakal" else 0.6
        c.move_to(-W * .30, -er * .9); c.curve_to(-W * .32, er * 1.4 * uz, W * .32, er * 1.4 * uz, W * .30, -er * .9)
        c.curve_to(W * .1, -er * .2, -W * .1, -er * .2, -W * .30, -er * .9); c.set_source_rgb(0.36, 0.22, 0.12); c.fill(); c.restore()
    if kil in ("biyik", "biyik_buyuk", "sakal", "sakal_kisa", "kaiser"):
        b = 1.35 if kil == "biyik_buyuk" else 1.0
        for s in (-1, 1):
            c.move_to(-W * .02, my)
            if kil == "kaiser":
                c.curve_to(s * W * .12, my - er * .1, s * W * .20, my + er * .1, s * W * .26, my - er * .55)
                c.curve_to(s * W * .20, my - er * .1, s * W * .10, my + er * .2, -W * .02, my + er * .12)
            else:
                c.curve_to(s * W * .08 * b, my - er * .25, s * W * .17 * b, my - er * .05, s * W * .20 * b, my + er * .18)
                c.curve_to(s * W * .14 * b, my + er * .12, s * W * .06 * b, my + er * .18, -W * .02, my + er * .10)
            c.close_path(); c.set_source_rgb(.08, .06, .05) if kil not in ("sakal", "sakal_kisa") else c.set_source_rgb(.30, .18, .10); c.fill()
    ah = er * (0.08 + 0.55 * agiz)
    c.save(); c.translate(-W * .02, my + er * .45 + ah * .4); c.scale(1, max(.08, ah / (er * .32))); c.arc(0, 0, er * .32, 0, 6.3); c.restore()
    c.set_source_rgb(.42, .10, .10); c.fill_preserve(); _st(c, lw * .6)
    if k.get("kadin"):
        c.arc(-W * .30, gy + er * 1.2, er * .35, 0, 6.3); c.set_source_rgba(.95, .45, .45, .45); c.fill()
        c.arc(W * .26, gy + er * 1.2, er * .35, 0, 6.3); c.fill()
    _sapka(c, k.get("sapka"), W, H, lw, t)
    yk = H * 0.10; el = ten
    _kol(c, W * .46, yk, 1, sag_kol, H * .42, lw, k["ust"] if not k.get("pelerin") else k["pelerin"], el)
    _kol(c, -W * .48, yk, -1, sol_kol, H * .42, lw, k["ust"] if not k.get("pelerin") else k["pelerin"], el)
    c.restore()
    if alfa < 1: c.pop_group_to_source(); c.paint_with_alpha(alfa)
    c.restore()
