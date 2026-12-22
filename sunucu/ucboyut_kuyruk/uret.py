# 3D Üret: tek görselden 3D model (TripoSR, MIT). Kullanım: uret.py <girdi klasörü> <çıktı klasörü>
import sys, os, glob, time, re
import numpy as np, trimesh
from PIL import Image, ImageOps

def temizle(m, hedef=80000):
    """Dalgalı yüzeyi yumuşatır, küçük kopuk parçaları atar, modeli hafifletir; renkler korunur."""
    import fast_simplification
    from scipy.spatial import cKDTree
    renk = np.asarray(m.visual.vertex_colors)[:, :4].copy()
    trimesh.smoothing.filter_taubin(m, lamb=0.5, nu=0.53, iterations=10)
    v, f = np.asarray(m.vertices, np.float32), np.asarray(m.faces)
    if len(f) > hedef: v2, f2 = fast_simplification.simplify(v, f, 1 - hedef / len(f))
    else: v2, f2 = v, f
    n = trimesh.Trimesh(v2, f2, vertex_colors=renk[cKDTree(v).query(v2)[1]], process=False)
    et = trimesh.graph.connected_component_labels(n.face_adjacency, node_count=len(n.faces))
    say = np.bincount(et); n.update_faces(say[et] >= max(20, 0.002 * len(n.faces))); n.remove_unreferenced_vertices()
    if n.volume < 0: n.invert()
    return n

def onizle(m, yol, S=600):
    """Ön, sağ, arka, sol görünüm (tek resim)."""
    o0 = m.bounds.mean(0); olc = np.abs(m.vertices - o0).max()
    P, fi = trimesh.sample.sample_surface(m, 3_000_000, seed=1); P = (P - o0) / olc
    col = (np.asarray(m.visual.vertex_colors)[:, :3] / 255.)[m.faces[fi]].mean(1); nor = m.face_normals[fi]; out = []
    for a in (0, 90, 180, 270):
        t = np.radians(a); d = np.array([np.cos(t), np.sin(t), 0]); r = np.array([-np.sin(t), np.cos(t), 0]); u = np.array([0, 0, 1.])
        L = d + u * .6 + r * .3; L /= np.linalg.norm(L)
        g = nor @ d > 0; Q, c2, n2 = P[g], col[g], nor[g]  # arkaya bakan yüzeyler çizilmez
        o = np.argsort(Q @ d); im = np.full((S, S, 3), .17)
        ix = (((Q @ r) * .46 + .5) * S)[o].astype(int).clip(0, S - 1); iy = ((.5 - (Q @ u) * .46) * S)[o].astype(int).clip(0, S - 1)
        im[iy, ix] = (c2 * (.45 + .55 * np.clip(n2 @ L, 0, 1))[:, None])[o]; out.append(im)
    Image.fromarray((np.hstack(out).clip(0, 1) * 255).astype("uint8")).save(yol, quality=88)

def main(girdi, cikti):
    import torch
    asil = torch.load
    torch.load = lambda *a, **k: asil(*a, **{**k, "weights_only": True})  # model dosyası kod çalıştıramaz
    from tsr.system import TSR
    from tsr.utils import resize_foreground
    model = TSR.from_pretrained(os.environ.get("TSR_MODEL", "stabilityai/TripoSR"), config_name="config.yaml", weight_name="model.ckpt")
    model.renderer.set_chunk_size(8192); model.eval(); oturum = None
    for p in sorted(sum((glob.glob(f"{girdi}/*.{u}") for u in ("png", "jpg", "jpeg", "webp")), [])):
        ad = re.sub(r"[^A-Za-z0-9_-]", "_", os.path.splitext(os.path.basename(p))[0]); t = time.time()
        try:
            im = ImageOps.exif_transpose(Image.open(p)); im.thumbnail((1600, 1600)); im = im.convert("RGBA")
            if im.getextrema()[3][0] == 255:
                import rembg
                oturum = oturum or rembg.new_session("isnet-general-use"); im = rembg.remove(im, session=oturum)
            if im.getchannel("A").getbbox() is None: raise ValueError("görselde obje bulunamadı")
            a = np.array(resize_foreground(im, 0.85)).astype(np.float32) / 255
            a = a[..., :3] * a[..., 3:] + (1 - a[..., 3:]) * 0.5
            with torch.no_grad(): kod = model([Image.fromarray((a * 255).astype(np.uint8))], device="cpu")
            m = temizle(model.extract_mesh(kod, True, resolution=320)[0])
            onizle(m, f"{cikti}/{ad}.jpg"); m.export(f"{cikti}/{ad}.glb")
            print(f"NOT: {ad} hazır · {len(m.faces)} yüzey · {os.path.getsize(f'{cikti}/{ad}.glb')/1e6:.1f} MB · {time.time()-t:.0f} sn", flush=True)
        except Exception as e:
            print(f"NOT: HATA {ad}: {type(e).__name__} {str(e)[:150]}", flush=True)

if __name__ == "__main__": main(*sys.argv[1:3])
