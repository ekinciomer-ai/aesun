# Konuşmayla senkron altyazı: ALTYAZI env -> [{"b":..,"s":..,"w":[[kelime,b,s],..]},..] (genel zaman çizelgesi)
import os, json
CH = json.load(open(os.environ['ALTYAZI'], encoding='utf-8')) if os.environ.get('ALTYAZI') else None

def aktif(T):
    if not CH: return None
    for c in CH:
        if c['b'] <= T <= c['s']: return c
    return None

def ciz(d, T, y, font, LW, INK):
    c = aktif(T)
    if not c: return
    a = min(1.0, (T - c['b']) / 0.12, (c['s'] - T) / 0.12)
    a = max(0.0, a)
    # satırlara böl
    words = c['w']; sp = d.textlength(' ', font=font); maxw = LW - 120
    lines, cur, cw = [], [], 0
    for w in words:
        ww = d.textlength(w[0], font=font)
        if cur and cw + sp + ww > maxw:
            lines.append((cur, cw)); cur, cw = [], 0
        cw = cw + (sp if cur else 0) + ww; cur.append((w, ww))
    if cur: lines.append((cur, cw))
    lh = 58
    for li, (ln, lw) in enumerate(lines):
        x = (LW - lw) / 2; yy = y + li * lh
        for (w, ww) in ln:
            said = T >= w[1] - 0.03
            fill = (200, 70, 45, int(255*a)) if said else (110, 120, 145, int(170*a))
            d.text((x, yy), w[0], font=font, fill=fill, stroke_width=5, stroke_fill=(255, 255, 255, int(235*a)))
            x += ww + sp
