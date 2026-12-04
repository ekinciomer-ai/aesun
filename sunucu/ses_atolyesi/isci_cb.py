"""Ses Atölyesi işçisi · Chatterbox Multilingual (resemble-ai, MIT). Voicebox'ın Türkçe motoru.
GitHub'ın ayrı makinesinde, Vox'tan ayrı bir Python ortamında çalışır (kütüphaneler çakışmasın diye).
Kullanım: python isci_cb.py <giris_klasoru> <cikis_klasoru>   (giriş/çıkış düzeni isci.py ile aynı)
Ses = kütüphanedeki referans kaydının klonu (motor: "chatterbox", ref: <dosya>, ayar: {exaggeration, cfg_weight}).
Etiketler isci.py ile aynı; Chatterbox tarif okumaz, ton vurgu ayarıyla verilir. Günlüğe metin YAZILMAZ.
"""
import json, os, subprocess, sys, time
import numpy as np
import soundfile as sf
from isci import parcala, grupla, gunluk, jyaz, wav_yap, GIR, CIK   # aynı metin bölme kuralları

# ton → (vurgu, sese bağlılık). None: sesin kendi ayarı
TON_AYAR = {"heyecan": (0.75, 0.3), "vurgu": (0.7, 0.35), "gerilim": (0.7, 0.35), "komik": (0.7, 0.35), "mutlu": (0.65, 0.4),
            "soru": (0.6, 0.45), "sakin": (0.4, 0.5), "fisilti": (0.35, 0.5), "gizem": (0.45, 0.45), "uzgun": (0.4, 0.5),
            "ciddi": (0.45, 0.5), "yavas": (0.4, 0.5), "hizli": (0.6, 0.3)}


def main():
    kut = json.load(open(os.path.join(GIR, "kutuphane.json"), encoding="utf-8"))
    sesler = {s["id"]: s for s in kut.get("sesler", [])}
    isler = sorted(f for f in os.listdir(os.path.join(GIR, "kuyruk")) if f.endswith(".json"))
    if not isler:
        gunluk("chatterbox: kuyruk boş"); return
    import torch
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    torch.set_num_threads(os.cpu_count() or 4)
    t0 = time.time()
    model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    SR = model.sr
    gunluk(f"chatterbox hazır ({time.time()-t0:.0f} sn) · {len(isler)} iş")
    for f in isler:
        js = json.load(open(os.path.join(GIR, "kuyruk", f), encoding="utf-8"))
        kod = js["kod"]
        durum = {k: v for k, v in js.items() if k != "metin"}
        durum.update(durum="işleniyor", basla=int(time.time()), motor="chatterbox")
        bas = time.time()
        try:
            s = sesler.get(js["ses"])
            if not s:
                raise ValueError("ses kütüphanede yok")
            ref = None
            if s.get("ref"):
                p = os.path.join(GIR, "referans", s["ref"])
                if os.path.isfile(p):
                    ref = wav_yap(p, os.path.join(CIK, "_cbref_" + s["id"] + ".wav"))
            if not ref:
                raise ValueError("sesin referans kaydı yok")
            ayar = s.get("ayar") or {}
            v0, c0 = float(ayar.get("exaggeration", 0.5)), float(ayar.get("cfg_weight", 0.5))
            parcalar = grupla(parcala(js["metin"], js.get("oto_ton", True)), False, sinir=220)
            ara = np.zeros(int(SR * float(js.get("ara", 0.25))), dtype=np.float32)
            ses_parca, n, i = [], sum(1 for p in parcalar if p[0] == "c"), 0
            torch.manual_seed(1234)
            for p in parcalar:
                if p[0] == "p":
                    ses_parca.append(np.zeros(int(SR * p[1]), dtype=np.float32)); continue
                _, ton, cumle = p[:3]
                v, c = TON_AYAR.get(ton, (v0, c0))
                with torch.inference_mode():
                    wav = model.generate(cumle, language_id=(js.get("dil") or "tr"), audio_prompt_path=ref, exaggeration=v, cfg_weight=c)
                ses_parca += [wav.squeeze(0).cpu().numpy().astype(np.float32), ara]
                i += 1
                gunluk(f"{kod}: {i}/{n} cümle")
            tum = np.concatenate(ses_parca) if ses_parca else np.zeros(SR, dtype=np.float32)
            ham = os.path.join(CIK, f"_{kod}.wav")
            sf.write(ham, tum, SR)
            hiz = float(js.get("hiz", s.get("hiz", 1.0)))
            filtre = (f"atempo={hiz}," if abs(hiz - 1) > 0.01 else "") + "loudnorm=I=-16:TP=-1.5:LRA=11"
            mp3 = os.path.join(CIK, "cikti", f"{kod}.mp3")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", ham, "-af", filtre, "-ar", "48000", "-b:a", "192k", mp3], check=True)
            os.remove(ham)
            sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3],
                                        capture_output=True, text=True).stdout.strip() or 0)
            durum.update(durum="hazır", sure=round(sure, 1), uretim_sn=int(time.time() - bas), bitti=int(time.time()), cumle=n)
            gunluk(f"{kod}: hazır · {sure:.1f} sn ses · {time.time()-bas:.0f} sn (chatterbox)")
        except Exception as e:
            durum.update(durum="hata", hata=f"{type(e).__name__}: {str(e)[:200]}", bitti=int(time.time()))
            gunluk(f"{kod}: HATA {type(e).__name__} (chatterbox)")
        jyaz(os.path.join(CIK, "durum", f"{kod}.json"), durum)
        if os.environ.get("TESLIM"):
            subprocess.run([*os.environ["TESLIM"].split(), kod])


if __name__ == "__main__":
    main()
