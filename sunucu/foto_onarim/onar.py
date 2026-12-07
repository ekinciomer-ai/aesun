"""Eski fotoğraf onarımı — doğal ayar.
Kullanım: onar.py <girdi_klasörü> <çıktı_klasörü>
Büyütme: realesr-general-x4v3 (gürültü giderme düşük → cilt dokusu korunur).
Yüz: GFPGAN sonucu orijinal büyütmeyle karıştırılır (makyajlı/plastik görünümü önler).
Her fotoğraf için üç sürüm:
  <ad>_yuz0.jpg  : yüz yapay zekâsı yok, yalnız büyütme + hafif ton düzeltme
  <ad>_yuz30.jpg : yüz düzeltme %30
  <ad>_yuz55.jpg : yüz düzeltme %55
"""
import os
import sys
import time

import cv2
import numpy as np
import torch
from gfpgan import GFPGANer
from realesrgan import RealESRGANer
from realesrgan.archs.srvgg_arch import SRVGGNetCompact

torch.set_num_threads(max(1, os.cpu_count() or 1))
GIR, CIK = sys.argv[1], sys.argv[2]
os.makedirs(CIK, exist_ok=True)
GUC = [0.0, 0.30, 0.55]          # yüz düzeltme oranları
DENOISE = 0.25                   # 0 = doku tamamen korunur, 1 = en çok yumuşatma


def buyutucu():
    m = SRVGGNetCompact(num_in_ch=3, num_out_ch=3, num_feat=64, num_conv=32, upscale=4, act_type="prelu")
    return RealESRGANer(scale=4, model_path=["/app/agirlik/realesr-general-x4v3.pth", "/app/agirlik/realesr-general-wdn-x4v3.pth"],
                        dni_weight=[DENOISE, 1 - DENOISE], model=m, tile=0, tile_pad=10, pre_pad=0, half=False)


def ton_duzelt(img):
    # hafif: uç değer kırpma (pus/solukluk) + çok hafif yerel kontrast; doygunluk eklenmez
    out = np.empty_like(img)
    for c in range(3):
        lo, hi = np.percentile(img[:, :, c], (0.5, 99.7))
        out[:, :, c] = np.clip((img[:, :, c].astype(np.float32) - lo) * 255.0 / max(hi - lo, 1), 0, 255)
    img = cv2.addWeighted(img, 0.5, out, 0.5, 0)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=1.2, tileGridSize=(8, 8)).apply(l)
    return cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2BGR)


B = buyutucu()
dosyalar = sorted(f for f in os.listdir(GIR) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff")))
for f in dosyalar:
    t0 = time.time()
    img = cv2.imread(os.path.join(GIR, f), cv2.IMREAD_COLOR)
    if img is None:
        print(f"NOT: {f} okunamadı"); continue
    h, w = img.shape[:2]
    olcek = 4 if max(h, w) <= 1000 else 2
    taban, _ = B.enhance(img, outscale=olcek)
    yuz = GFPGANer(model_path="/app/agirlik/GFPGANv1.4.pth", upscale=olcek, arch="clean", channel_multiplier=2, bg_upsampler=None)
    yuz.face_helper.clean_all()
    yuz.face_helper.read_image(img)
    yuz.face_helper.get_face_landmarks_5(only_center_face=False, eye_dist_threshold=5)
    yuz.face_helper.align_warp_face()
    for kirp in yuz.face_helper.cropped_faces:
        t = torch.from_numpy(cv2.cvtColor(kirp, cv2.COLOR_BGR2RGB).astype(np.float32) / 255.0).permute(2, 0, 1)
        t = ((t - 0.5) / 0.5).unsqueeze(0)
        with torch.no_grad():
            o = yuz.gfpgan(t, return_rgb=False)[0][0]
        o = ((o.clamp(-1, 1) + 1) / 2).permute(1, 2, 0).numpy()
        yuz.face_helper.add_restored_face(cv2.cvtColor((o * 255).round().astype(np.uint8), cv2.COLOR_RGB2BGR))
    yuz.face_helper.get_inverse_affine(None)
    yuzlu = yuz.face_helper.paste_faces_to_input_image(upsample_img=taban.copy())
    ad = os.path.splitext(f)[0]
    for g in GUC:
        son = taban if g == 0 else cv2.addWeighted(yuzlu, g, taban, 1 - g, 0)
        cv2.imwrite(os.path.join(CIK, f"{ad}_yuz{int(g*100)}.jpg"), ton_duzelt(son), [cv2.IMWRITE_JPEG_QUALITY, 93])
    print(f"NOT: {f}: {w}x{h} -> {taban.shape[1]}x{taban.shape[0]}, {len(yuz.face_helper.cropped_faces)} yüz, {time.time()-t0:.0f} sn")
