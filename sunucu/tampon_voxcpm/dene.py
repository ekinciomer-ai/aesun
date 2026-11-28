"""Tampon bölge: VoxCPM2 (OpenBMB, Apache-2.0) Türkçe seslendirme denemesi.
GitHub'ın ayrı test makinesinde çalışır; sunucuya ve diğer uygulamalara dokunmaz.
Aynı metin MiMo/Gemini denemesiyle aynıdır (docs/tampon/mimo) ki karşılaştırılabilsin.
Çıktı: docs/tampon/voxcpm/*.wav (iş akışı mp3'e çevirir) + gunluk.txt
"""
import os, sys, time
import soundfile as sf
from voxcpm import VoxCPM

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
METIN = ("Türkiye’nin çatısı neresi? Gelin, en yüksek on dağı haritada tek tek dolaşalım. "
         "Onuncu sıradan başlıyoruz… Ve birinci… Ağrı Dağı! Beş bin yüz otuz yedi metre ile Türkiye’nin zirvesi.")
SESLER = {
    "vox_erkek_belgesel": "A Turkish man in his 40s, deep warm voice, documentary narrator, dramatic and curious, clear Turkish pronunciation, expressive not monotone",
    "vox_kadin_enerjik": "A Turkish woman in her 30s, energetic and friendly voice, lively social media narrator, clear Turkish pronunciation, expressive",
    "vox_erkek_gizem": "A Turkish man, low calm voice, mysterious storyteller, slow pace, suspenseful",
    "vox_tasarimsiz": None,
}
gunluk = open(os.path.join(OUT, "gunluk.txt"), "w")
def yaz(s):
    print("NOT:", s, flush=True); gunluk.write(s + "\n"); gunluk.flush()

t0 = time.time()
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False)
yaz(f"model yüklendi ({time.time()-t0:.0f} sn, cihaz: işlemci)")
for ad, tarif in SESLER.items():
    t = time.time()
    try:
        metin = f"({tarif}){METIN}" if tarif else METIN
        wav = model.generate(text=metin, cfg_value=2.0, inference_timesteps=10)
        sr = model.tts_model.sample_rate
        sf.write(os.path.join(OUT, ad + ".wav"), wav, sr)
        sure = len(wav) / sr; gecen = time.time() - t
        yaz(f"{ad}: tamam — {sure:.1f} sn ses, {gecen:.0f} sn sürdü (hız oranı {gecen/sure:.1f})")
    except Exception as e:
        yaz(f"{ad}: HATA {type(e).__name__}: {str(e)[:200]}")
