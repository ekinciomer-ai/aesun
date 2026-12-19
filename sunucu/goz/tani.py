"""Teşhis: domates için ham OWLv2 bulguları (tam resim, farklı istemler) + işaretli sonuç resimleri günlüğe (GOZIMG)."""
import base64, glob, os, sys, cv2
import motor
k = sys.argv[1]
if os.path.exists(f"{k}/ham_domates.jpg"):
    bgr = motor.resim_oku(f"{k}/ham_domates.jpg")
    h, w = bgr.shape[:2]
    print("NOT: domates boyut", w, h, flush=True)
    for istem in (["tomato"], ["red tomato"], ["tomato fruit", "leaf"]):
        d = motor.owl_bul(bgr, istem, 0.08)
        en = sorted(zip(d.confidence, d.class_id, d.xyxy.astype(int).tolist()), key=lambda x: -x[0])[:8]
        print("NOT: istem", istem, "adet", len(d), [(round(float(s), 2), int(c), b) for s, c, b in en], flush=True)
        im = bgr.copy()
        for s, c, b in zip(d.confidence, d.class_id, d.xyxy.astype(int)):
            if c == 0:
                cv2.rectangle(im, tuple(b[:2]), tuple(b[2:]), (0, 0, 255), 3)
                cv2.putText(im, f"{s:.2f}", (b[0], b[1] - 3), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
        cv2.imwrite(f"{k}/ham_{'_'.join(istem).replace(' ', '')}.jpg", im)
for f in sorted(glob.glob(f"{k}/*.jpg")):
    im = cv2.imread(f)
    o = 600 / max(im.shape[:2])
    ok, b = cv2.imencode(".jpg", cv2.resize(im, None, fx=o, fy=o), [cv2.IMWRITE_JPEG_QUALITY, 72])
    print(f"GOZIMG {os.path.basename(f)} {base64.b64encode(b).decode()}", flush=True)
