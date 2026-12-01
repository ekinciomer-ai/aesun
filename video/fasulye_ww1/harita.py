"""1914 Avrupa haritası (kodla, hikâye kitabı stili). Veri: aourednik/historical-basemaps world_1914 (GPL-3), Natural Earth (kamu malı)."""
import json, math, cairo, random

W, H = 1920, 1080
D = json.load(open("/home/claude/ww1/world_1914.geojson"))
NEHIR = json.load(open("/home/claude/ww1/rivers.geojson"))

ITTIFAK = {"German Empire": "ittifak", "Austro-Hungarian Empire": "ittifak", "Ottoman Empire": "osmanli",
           "Kingdom of Italy": "italya", "Bulgaria": "ittifak2",
           "France": "itilaf", "Russian Empire": "itilaf", "United Kingdom of Great Britain and Ireland": "itilaf",
           "Serbia": "sirbistan", "Belgium": "belcika", "Montenegro": "sirbistan", "Grand Duchy of Finland": "itilaf"}
RENK = {"ittifak": (0.70, 0.52, 0.30), "ittifak2": (0.74, 0.60, 0.38), "osmanli": (0.66, 0.30, 0.25), "italya": (0.78, 0.72, 0.45),
        "itilaf": (0.45, 0.62, 0.42), "sirbistan": (0.55, 0.45, 0.62), "belcika": (0.85, 0.78, 0.45), None: (0.86, 0.82, 0.70)}
DENIZ = (0.68, 0.80, 0.84); KAGIT = (0.93, 0.89, 0.78); CIZGI = (0.25, 0.18, 0.12)

class Kamera:
    """lon/lat merkez + ölçek (piksel/derece)"""
    def __init__(self, lon=17, lat=48, olcek=34.0): self.lon, self.lat, self.s = lon, lat, olcek
    def p(self, lon, lat):
        k = math.cos(math.radians(48))
        return W / 2 + (lon - self.lon) * self.s * k, H / 2 - (lat - self.lat) * self.s

def _halkalar(geom):
    if geom["type"] == "Polygon": return [geom["coordinates"]]
    if geom["type"] == "MultiPolygon": return geom["coordinates"]
    return []

def ulke_yolu(c, kam, f):
    for poly in _halkalar(f["geometry"]):
        for ring in poly:
            for i, (lo, la) in enumerate(ring):
                x, y = kam.p(lo, la)
                (c.move_to if i == 0 else c.line_to)(x, y)
            c.close_path()

def ciz(c, kam, boya=None, vurgu=None, sinir_titresim=0.0, t=0.0, nehir=True, ad_goster=None):
    """boya: {ulke_adı: (r,g,b) veya grup} ; vurgu: parlayan ülkeler listesi"""
    c.set_source_rgb(*DENIZ); c.paint()
    # deniz dalga çizgileri
    c.set_source_rgba(1, 1, 1, 0.18); c.set_line_width(2)
    for i in range(0, H, 46):
        c.move_to(0, i)
        for x in range(0, W + 40, 40): c.line_to(x, i + 5 * math.sin(x / 70 + i + t * 0.6))
        c.stroke()
    for f in D["features"]:
        ad = f["properties"].get("NAME")
        g = (boya or {}).get(ad, ITTIFAK.get(ad) if boya is None else None)
        renk = RENK.get(g, g) if not isinstance(g, tuple) else g
        if renk is None: renk = RENK[None]
        c.save()
        if sinir_titresim:
            random.seed(hash(ad) + int(t * 12)); c.translate((random.random() - .5) * sinir_titresim, (random.random() - .5) * sinir_titresim)
        ulke_yolu(c, kam, f); c.set_source_rgb(*renk); c.fill_preserve()
        if vurgu and ad in vurgu:
            c.set_source_rgba(1, 0.95, 0.6, 0.35 + 0.25 * math.sin(t * 5)); c.fill_preserve()
        c.set_source_rgb(*CIZGI); c.set_line_width(1.6); c.set_dash([6, 4]); c.stroke(); c.set_dash([])
        c.restore()
    if nehir:
        c.set_source_rgba(0.35, 0.55, 0.70, 0.8); c.set_line_width(1.8)
        for f in NEHIR["features"]:
            gm = f["geometry"]; cs = gm["coordinates"] if gm["type"] == "MultiLineString" else [gm["coordinates"]]
            for line in cs:
                for i, (lo, la) in enumerate(line):
                    x, y = kam.p(lo, la); (c.move_to if i == 0 else c.line_to)(x, y)
                c.stroke()
    # eski kâğıt dokusu + kenar kararması
    g = cairo.RadialGradient(W / 2, H / 2, H * 0.35, W / 2, H / 2, H * 0.95)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.2, 0.12, 0.05, 0.55)
    c.set_source(g); c.paint()

def etiket(c, x, y, yazi, boy=34, renk=(0.15, 0.1, 0.07), zemin=(0.97, 0.93, 0.82)):
    c.select_font_face("Fira Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(boy)
    e = c.text_extents(yazi); pw, ph = e.width + boy * 0.8, boy * 1.35
    c.rectangle(x - pw / 2, y - ph / 2, pw, ph); c.set_source_rgba(*zemin, 0.92); c.fill_preserve()
    c.set_source_rgb(*renk); c.set_line_width(2.5); c.stroke()
    c.move_to(x - e.width / 2 - e.x_bearing, y + e.height / 2 - (e.height + e.y_bearing)); c.show_text(yazi)

def merkez(ad):
    f = next(f for f in D["features"] if f["properties"].get("NAME") == ad)
    best = max(((p, len(p[0])) for p in _halkalar(f["geometry"])), key=lambda z: z[1])[0][0]
    return sum(p[0] for p in best) / len(best), sum(p[1] for p in best) / len(best)
