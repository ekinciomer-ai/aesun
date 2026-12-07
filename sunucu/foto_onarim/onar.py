"""Eski fotoğraf onarımı: büyütme + yüz netleştirme + renk/ton düzeltme.
Kullanım: onar.py <girdi_klasörü> <çıktı_klasörü>
Her fotoğraf için iki sürüm yazar:
  <ad>_dogal.jpg  : büyütülmüş, yüzler netleştirilmiş, renkler olduğu gibi
  <ad>_canli.jpg  : aynısı + soluk/puslu tona düzeltme (kontrast, beyaz denge, hafif doygunluk)
"""
import os
import sys
import time

import cv2
import numpy as np
import torch
from basicsr.archs.rrdbnet_arch import RRDBNet
from gfpgan import GFPGANer
from realesrgan import RealESRGANer

torch.set_num_threads(max(1, os.cpu_count() or 1))
GIR, CIK = sys.argv[1], sys.argv[2]
os.makedirs(CIK, exist_ok=True)


def motor(olcek):
    bg = RealESRGANer(scale=4, model_path="/app/agirlik/RealESRGAN_x4plus.pth",
                      model=RRDBNet(num_in_ch=3, num_out_ch=3, num_feat=64, num_block=23, num_grow_ch=32, scale=4),
                      tile=400, tile_pad=10, pre_pad=0, half=False)
    return GFPGANer(model_path="/app/agirlik/GFPGANv1.4.pth", upscale=olcek, arch="clean",
                    channel_multiplier=2, bg_upsampler=bg)


def ton_duzelt(img):
    # 1) her kanalda uç değerleri kırp (beyaz denge + seviye) — pusu ve soluk görüntüyü açar
    out = np.empty_like(img)
    for c in range(3):
        lo, hi = np.percentile(img[:, :, c], (0.7, 99.6))
        out[:, :, c] = np.clip((img[:, :, c].astype(np.float32) - lo) * 255.0 / max(hi - lo, 1), 0, 255)
    img = cv2.addWeighted(img, 0.35, out, 0.65, 0)
    # 2) yerel kontrast (yalnız parlaklık kanalında, hafif)
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = cv2.createCLAHE(clipLimit=1.6, tileGridSize=(8, 8)).apply(l)
    img = cv2.cvtColor(cv2.merge((l, a, b)), cv2.COLOR_LAB2BGR)
    # 3) hafif doygunluk
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.15, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)


dosyalar = sorted(f for f in os.listdir(GIR) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff")))
for f in dosyalar:
    t0 = time.time()
    img = cv2.imread(os.path.join(GIR, f), cv2.IMREAD_COLOR)
    if img is None:
        print(f"NOT: {f} okunamadı"); continue
    h, w = img.shape[:2]
    olcek = 4 if max(h, w) <= 1000 else 2          # küçük fotoya 4x, büyüğe 2x
    _, yuzler, sonuc = motor(olcek).enhance(img, has_aligned=False, only_center_face=False, paste_back=True, weight=0.5)
    ad = os.path.splitext(f)[0]
    cv2.imwrite(os.path.join(CIK, f"{ad}_dogal.jpg"), sonuc, [cv2.IMWRITE_JPEG_QUALITY, 95])
    cv2.imwrite(os.path.join(CIK, f"{ad}_canli.jpg"), ton_duzelt(sonuc), [cv2.IMWRITE_JPEG_QUALITY, 95])
    print(f"NOT: {f}: {w}x{h} -> {sonuc.shape[1]}x{sonuc.shape[0]}, {len(yuzler)} yüz, {time.time()-t0:.0f} sn")
