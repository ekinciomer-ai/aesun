"""Teşhis: ham OWLv2 skorları + işaretli sonuç küçük resimleri günlüğe (GOZIMG satırları, base64)."""
import base64, glob, os, sys, cv2
import motor, sozluk
k = sys.argv[1]
bgr = motor.resim_oku(f"{k}/bus.jpg")
d = motor.owl_bul(bgr, ["person", "bus"], 0.05)
print("NOT: bus ham (eşik 0.05):", sorted([(int(c), round(float(s), 2)) for c, s in zip(d.class_id, d.confidence)], key=lambda x: -x[1])[:14], flush=True)
for f in sorted(glob.glob(f"{k}/*.jpg")):
    im = cv2.imread(f)
    o = 520 / max(im.shape[:2])
    ok, b = cv2.imencode(".jpg", cv2.resize(im, None, fx=o, fy=o), [cv2.IMWRITE_JPEG_QUALITY, 70])
    print(f"GOZIMG {os.path.basename(f)} {base64.b64encode(b).decode()}", flush=True)
