"""Makinenin İçinde · yüzey kuralları: from yuzey import *; sahne kurulduktan sonra yuzey_uygula() çağrılır. Modeli değiştirmez; malzeme, kenar pahı ve ışığı iyileştirir.
Kurallar: pah genişliği malzemeye göre parçanın kısa kenarının %1–3'ü (metal), %5'i (plastik/boya) · kenar ışığı yakalar (Bevel düğümü) · kenarlar hafif parlak, girintiler hafif koyu ·
pürüz tek değer değil, ince fırça izi ve leke · şerit ışıklar uzun, net yansıma verir."""
from ortak3b import *
def _bag(nt, a, b): nt.links.new(a, b)
def malzeme_iyilestir(m, r=.10, asinma=.30, kir=.35):
    if not m or not m.use_nodes or m.get('yuzey'): return
    nt = m.node_tree; b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if not b or b.inputs['Emission Strength'].default_value > .5 or b.inputs['Alpha'].default_value < .95: return
    m['yuzey'] = 1; I = b.inputs; met = I['Metallic'].default_value; N = nt.nodes.new
    # kenar pahı: ışık her köşede ince bir çizgi yakalar
    bv = N('ShaderNodeBevel'); bv.samples = 4; bv.inputs['Radius'].default_value = r; eski = I['Normal'].links[0].from_node if I['Normal'].links else None
    if eski and eski.type == 'BUMP': _bag(nt, bv.outputs[0], eski.inputs['Normal'])
    else: _bag(nt, bv.outputs[0], I['Normal'])
    # kenar maskesi: pahlı normal ile gerçek normal ne kadar ayrışıyor
    g = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; _bag(nt, g.outputs['Normal'], d.inputs[0]); _bag(nt, bv.outputs[0], d.inputs[1])
    e = N('ShaderNodeMapRange'); e.inputs[1].default_value = .995; e.inputs[2].default_value = .82; _bag(nt, d.outputs['Value'], e.inputs[0])
    tc = N('ShaderNodeTexCoord'); ns = N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value = 2.2; ns.inputs['Detail'].default_value = 6; _bag(nt, tc.outputs['Object'], ns.inputs['Vector'])
    k = N('ShaderNodeMath'); k.operation = 'MULTIPLY'; _bag(nt, e.outputs[0], k.inputs[0]); _bag(nt, ns.outputs[0], k.inputs[1])
    k2 = N('ShaderNodeMath'); k2.operation = 'MULTIPLY'; k2.inputs[1].default_value = asinma * (2.0 if met > .5 else 1.0); k2.use_clamp = True; _bag(nt, k.outputs[0], k2.inputs[0])
    c = tuple(I['Base Color'].default_value)[:3]; acik = tuple(min(1, x * 1.25 + (.10 if met > .5 else .05)) for x in c)
    mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*c, 1); mx.inputs[7].default_value = (*acik, 1); _bag(nt, k2.outputs[0], mx.inputs[0])
    # girintilerde hafif koyuluk (temas gölgesi)
    ao = N('ShaderNodeAmbientOcclusion'); ao.samples = 4; ao.inputs['Distance'].default_value = 1.1
    am = N('ShaderNodeMapRange'); am.inputs[3].default_value = 1 - kir; am.inputs[4].default_value = 1; _bag(nt, ao.outputs['AO'], am.inputs[0])
    hv = N('ShaderNodeMix'); hv.data_type = 'RGBA'; hv.blend_type = 'MULTIPLY'; hv.inputs[0].default_value = 1; _bag(nt, mx.outputs[2], hv.inputs[6]); _bag(nt, am.outputs[0], hv.inputs[7]); _bag(nt, hv.outputs[2], I['Base Color'])
    if I['Coat Weight'].default_value >= .75: return   # vernikli boya (araba, gösterge gövdesi): pürüz lekesi kum gibi durur, eklenmez
    # pürüz: ince iz + geniş leke
    ro = I['Roughness'].default_value; f = N('ShaderNodeTexNoise'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, 22) if met > .5 else (1, 1, 1); f.inputs['Scale'].default_value = 7 if met > .5 else 26; f.inputs['Detail'].default_value = 4
    _bag(nt, tc.outputs['Object'], mp.inputs[0]); _bag(nt, mp.outputs[0], f.inputs['Vector']); o = N('ShaderNodeMath'); o.operation = 'MULTIPLY'; _bag(nt, f.outputs[0], o.inputs[0]); _bag(nt, ns.outputs[0], o.inputs[1])
    w = N('ShaderNodeMapRange'); w.inputs[1].default_value = .10; w.inputs[2].default_value = .40; w.inputs[3].default_value = max(.05, ro * .72); w.inputs[4].default_value = min(.9, ro * 1.12); _bag(nt, o.outputs[0], w.inputs[0]); _bag(nt, w.outputs[0], I['Roughness'])
    if met > .5: I['Anisotropic'].default_value = .35
def yansima(guc=1.0):
    """metallerin yansıttığı stüdyo: kamerada görünmez; altta koyu, ufukta ince parlak şerit, üstte yumuşak ışık"""
    nt = sc.world.node_tree; N = nt.nodes.new; cik = next(n for n in nt.nodes if n.type == 'OUTPUT_WORLD'); bg = next(n for n in nt.nodes if n.type == 'BACKGROUND')
    tc = N('ShaderNodeTexCoord'); sp = N('ShaderNodeSeparateXYZ'); _bag(nt, tc.outputs['Generated'], sp.inputs[0]); mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value = -1; mr.inputs[2].default_value = 1; _bag(nt, sp.outputs['Z'], mr.inputs[0])
    r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .0; e[0].color = (.02, .025, .035, 1); e[1].position = 1; e[1].color = (.55, .60, .68, 1)
    for p_, c in ((.47, (.03, .035, .05, 1)), (.52, (.95, .93, .88, 1)), (.60, (.75, .78, .82, 1)), (.68, (.10, .13, .18, 1)), (.80, (.16, .19, .25, 1)), (.88, (.95, .96, 1, 1))): q = e.new(p_); q.color = c
    _bag(nt, mr.outputs[0], r.inputs[0]); b2 = N('ShaderNodeBackground'); b2.inputs[1].default_value = guc; _bag(nt, r.outputs[0], b2.inputs[0])
    lp = N('ShaderNodeLightPath'); mx = N('ShaderNodeMixShader'); _bag(nt, lp.outputs['Is Glossy Ray'], mx.inputs[0]); _bag(nt, bg.outputs[0], mx.inputs[1]); _bag(nt, b2.outputs[0], mx.inputs[2]); _bag(nt, mx.outputs[0], cik.inputs[0])
KESM = {}
def kesit_malz(m):
    """kesit yüzü beyaz alçı gibi durmasın: parçanın kendi malzemesinin taze kesilmiş, açık hâli"""
    if m.name in KESM: return KESM[m.name]
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); c = [x for x in b.inputs['Base Color'].default_value][:3]; met = b.inputs['Metallic'].default_value
    ac = tuple(min(.95, x * .80 + .26 if met > .5 else x * .8 + .13) for x in c); KESM[m.name] = mat('kesit_' + m.name, ac, .55 if met > .5 else 0, .34, .25)[0]; return KESM[m.name]
def yuzey_uygula(haric=('zemin', 'duvar', 'ten', 'sac', 'beyaz', 'cizgi'), isik=True):
    for o in sc.objects:
        if o.type == 'MESH' and len(o.material_slots) == 2 and o.material_slots[1].material == KESIT and o.material_slots[0].material != KESIT: o.material_slots[1].material = kesit_malz(o.material_slots[0].material)
    kul = {s.material for o in sc.objects if o.type in ('MESH', 'CURVE', 'FONT') for s in o.material_slots if s.material}
    for m in kul:
        if m.name.split('.')[0] in haric or m.name.startswith('kesit'): continue
        b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None); malzeme_iyilestir(m, .09 if b and b.inputs['Metallic'].default_value > .5 else .16)
    for o in sc.objects:
        for q in getattr(o, 'modifiers', []):
            if q.type == 'BEVEL' and o.data.materials and o.data.materials[0].name.split('.')[0] not in haric:
                kisa = min(x for x in o.dimensions if x > 1e-4); b = next((n for n in o.data.materials[0].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
                q.width = max(.05, min(q.width * 1.6, kisa * (.06 if b and b.inputs['Metallic'].default_value > .5 else .12))); q.segments = max(q.segments, 4)
    if isik: yansima()
    if isik:   # uzun, dar şerit ışıklar: metalde net yansıma çizgisi; genel dolgu biraz kısılır
        for o in sc.objects:
            if o.type == 'LIGHT' and o.name.split('.')[0] in ('dolgu', 'ust'): o.data.energy *= .5
        for ad, loc, hed, x, y, w, c in (('serit1', (-30, -46, 30), (0, 0, 15), 2, 60, 8000, (1, .95, .88)), ('serit2', (34, -40, 34), (0, 0, 15), 1.6, 60, 5000, (.72, .86, 1)), ('serit3', (0, 30, 58), (0, 0, 16), 60, 3, 12000, (1, 1, 1))):
            l = bpy.data.lights.new(ad, 'AREA'); l.energy = w; l.color = c; l.shape = 'RECTANGLE'; l.size = x; l.size_y = y; o = bpy.data.objects.new(ad, l); o.location = loc
            o.rotation_euler = (Vector(hed) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
    sc.view_settings.look = 'AgX - High Contrast'; sc.cycles.adaptive_threshold = .04; sc.cycles.glossy_bounces = 4; sc.cycles.max_bounces = 4
