"""Tampon bölge: Chatterbox Multilingual (resemble-ai, MIT) Türkçe deneme.
Voicebox (jamiepine/voicebox, MIT) uygulamasının Türkçe konuşabilen tek motoru budur.
GitHub'ın ayrı test makinesinde çalışır; sunucuya ve diğer uygulamalara dokunmaz.
Metin Charon/Vox/MiMo denemeleriyle aynıdır (docs/tampon/mimo, docs/tampon/voxcpm) ki karşılaştırılabilsin.
Çıktı: docs/tampon/chatterbox/*.wav (iş akışı mp3'e çevirir) + gunluk.txt
"""
import os, sys, time, re, gc
import torch, torchaudio
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
TOHUM = "sunucu/ses_atolyesi/tohum"
METIN = ("Türkiye’nin çatısı neresi? Gelin, en yüksek on dağı haritada tek tek dolaşalım. "
         "Onuncu sıradan başlıyoruz… Ve birinci… Ağrı Dağı! Beş bin yüz otuz yedi metre ile Türkiye’nin zirvesi.")
DENEMELER = [  # ad, referans ses (klon), ayarlar
    ("cb_varsayilan", None, {}),
    ("cb_klon_charon", f"{TOHUM}/gm_charon.mp3", {}),
    ("cb_klon_charon_canli", f"{TOHUM}/gm_charon.mp3", {"exaggeration": 0.7, "cfg_weight": 0.3}),
    ("cb_klon_erkek_belgesel", f"{TOHUM}/erkek_belgesel.mp3", {}),
    ("cb_klon_kadin_enerjik", f"{TOHUM}/kadin_enerjik.mp3", {"exaggeration": 0.6}),
]
gunluk = open(os.path.join(OUT, "gunluk.txt"), "w")
def yaz(s):
    print("NOT:", s, flush=True); gunluk.write(s + "\n"); gunluk.flush()

torch.set_num_threads(os.cpu_count() or 4)
t0 = time.time()
model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
yaz(f"model yüklendi ({time.time()-t0:.0f} sn, cihaz: işlemci)")
cumleler = [c.strip() for c in re.split(r"(?<=[.?!…])\s+", METIN) if c.strip()]
for ad, ref, ek in DENEMELER:
    t = time.time()
    try:
        parcalar = []
        for c in cumleler:
            with torch.inference_mode():
                parcalar.append(model.generate(c, language_id="tr", audio_prompt_path=ref, **ek) if ref
                                else model.generate(c, language_id="tr", **ek))
            parcalar.append(torch.zeros(1, int(model.sr * 0.25))); gc.collect()
        wav = torch.cat(parcalar, dim=1)
        torchaudio.save(os.path.join(OUT, ad + ".wav"), wav, model.sr)
        sure = wav.shape[1] / model.sr; gecen = time.time() - t
        yaz(f"{ad}: tamam — {sure:.1f} sn ses, {gecen:.0f} sn sürdü (hız oranı {gecen/sure:.1f})")
    except Exception as e:
        yaz(f"{ad}: HATA {type(e).__name__}: {str(e)[:200]}")
yaz(f"toplam {time.time()-t0:.0f} sn")
