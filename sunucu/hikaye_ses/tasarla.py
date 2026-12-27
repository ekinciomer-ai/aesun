"""Karaktere özel ses tasarımı (VoxCPM2, Apache-2.0): tarif -> referans kayıt. python tasarla.py video/<proje>/sesler.json <cikti>
sesler.json: {"rifat": {"tarif": "...(İngilizce)", "metin": "örnek cümle", "tohum": [1,2]}}  Çıktı: <ad>_<tohum>.mp3 + rapor.json"""
import sys, json, os, subprocess, numpy as np, torch, soundfile as sf
from voxcpm import VoxCPM
torch.set_num_threads(os.cpu_count() or 4); os.makedirs(sys.argv[2], exist_ok=True); M = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False); SR = M.tts_model.sample_rate; R = {}
def perde(x):
    f = []; n = int(.08 * SR)
    for i in range(0, len(x) - n, n // 3):
        w = x[i:i + n]
        if np.sqrt((w ** 2).mean()) < .3 * np.sqrt((x ** 2).mean()): continue
        w = (w - w.mean()) * np.hanning(n); a = np.correlate(w, w, "full")[n - 1:]; lo, hi = SR // 420, SR // 65; l = lo + int(np.argmax(a[lo:hi]))
        if a[l] > .4 * a[0]: f.append(SR / l)
    return round(float(np.median(f)), 1) if f else 0
for ad, s in json.load(open(sys.argv[1], encoding="utf-8")).items():
    for t in s.get("tohum", [1, 2]):
        torch.manual_seed(t * 111); x = np.asarray(M.generate(text=f"({s['tarif']}){s['metin']}", cfg_value=2.0, inference_timesteps=12), dtype=np.float32); h = f"{sys.argv[2]}/{ad}_{t}.wav"; sf.write(h, x, SR)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", h, "-af", "loudnorm=I=-18:TP=-2", "-ar", "48000", "-b:a", "192k", h[:-3] + "mp3"], check=True); os.remove(h); R[f"{ad}_{t}"] = dict(perde=perde(x), sure=round(len(x) / SR, 2)); print("NOT:", ad, t, R[f"{ad}_{t}"], flush=True)
json.dump(R, open(sys.argv[2] + "/rapor.json", "w"))
