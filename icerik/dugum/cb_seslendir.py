"""Düğüm serisi seslendirmesi · Chatterbox Multilingual (resemble-ai, MIT), Türkçe, işlemcide.
Referans: icerik/dugum/ses_ref/puck_ref.wav (serinin sesi aynı kalsın diye ilk videonun anlatıcısı).
Kullanım: python cb_seslendir.py <kuyruk_klasoru> <cikti_klasoru>
Her iş: {kod, ref, parcalar:[{ad, ton, metin}]} → <cikti>/<kod>__<ad>.wav ; biten iş kuyruk/tamam/ altına.
"""
import json, os, sys, time, gc, shutil
import torch, torchaudio
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
TON = {"heyecan": (0.7, 0.35), "vurgu": (0.65, 0.4), "anlatici": (0.5, 0.5), "sakin": (0.4, 0.5)}
KUY, CIK = sys.argv[1], sys.argv[2]; os.makedirs(CIK, exist_ok=True); os.makedirs(os.path.join(KUY, "tamam"), exist_ok=True)
isler = sorted(f for f in os.listdir(KUY) if f.endswith(".json"))
if not isler: print("NOT: kuyruk boş"); sys.exit(0)
torch.set_num_threads(os.cpu_count() or 4)
t0 = time.time(); model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
print(f"NOT: model hazır ({time.time()-t0:.0f} sn)", flush=True)
for f in isler:
    js = json.load(open(os.path.join(KUY, f), encoding="utf-8")); kod = js["kod"]
    for p in js["parcalar"]:
        ex, cw = TON.get(p.get("ton"), (0.5, 0.5)); t = time.time()
        with torch.inference_mode():
            wav = model.generate(p["metin"], language_id="tr", audio_prompt_path=js["ref"], exaggeration=ex, cfg_weight=cw)
        torchaudio.save(os.path.join(CIK, f"{kod}__{p['ad']}.wav"), wav, model.sr); gc.collect()
        print(f"NOT: {kod}/{p['ad']} tamam ({wav.shape[1]/model.sr:.1f} sn ses, {time.time()-t:.0f} sn)", flush=True)
    shutil.move(os.path.join(KUY, f), os.path.join(KUY, "tamam", f))
print(f"NOT: toplam {time.time()-t0:.0f} sn")
