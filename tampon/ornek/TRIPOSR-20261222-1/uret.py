import sys, os, glob, time
import numpy as np, torch
from PIL import Image
from tsr.system import TSR
from tsr.utils import resize_foreground
t0 = time.time()
model = TSR.from_pretrained("stabilityai/TripoSR", config_name="config.yaml", weight_name="model.ckpt")
model.renderer.set_chunk_size(8192); model.eval()
if "--indir" in sys.argv: print("model hazır"); sys.exit(0)
print(f"NOT: model yüklendi ({time.time()-t0:.0f} sn)", flush=True)
g, c = sys.argv[1:3]
for p in sorted(glob.glob(g + "/*.png")):
    ad = os.path.splitext(os.path.basename(p))[0]; t = time.time()
    im = Image.open(p)
    if im.mode != "RGBA" or im.getextrema()[3][0] == 255:
        print(f"NOT: {ad}: saydam arka plan yok, atlandı"); continue
    a = np.array(resize_foreground(im, 0.85)).astype(np.float32) / 255
    a = a[..., :3] * a[..., 3:] + (1 - a[..., 3:]) * 0.5
    with torch.no_grad(): kod = model([Image.fromarray((a * 255).astype(np.uint8))], device="cpu")
    m = model.extract_mesh(kod, True, resolution=256)[0]
    if m.volume < 0: m.invert()
    m.export(f"{c}/{ad}.glb")
    print(f"NOT: {ad}: {len(m.faces)} yüzey, {time.time()-t:.0f} sn", flush=True)
