"""Hikâye videoları için Chatterbox (MIT) seslendirme: metin_tr.json'daki her parçayı aynı referans sesle okur, yazıya döküp denetler.
Kullanım: python cb.py <metin_tr.json> <cikti> <tohum>   Çıktı: <P..>_<tohum>.mp3 + rapor_<tohum>.json (döküm, kelime zamanı, benzerlik, perde)"""
import sys, json, os, re, difflib, subprocess, numpy as np, soundfile as sf, torch
metin, cik, tohum = sys.argv[1], sys.argv[2], int(sys.argv[3]); os.makedirs(cik, exist_ok=True)
KAY = lambda ad: next((p for p in (os.path.join(os.path.dirname(metin), 'ref', ad + '.mp3'),) if os.path.exists(p)), f'sunucu/ses_atolyesi/tohum/{ad}.mp3')     # önce projenin kendi karakter sesi
def ref(ad):  # sunucu/ses_atolyesi/tohum/<ad>.mp3 (parçanın 4. alanı; yoksa gm_charon)
    y = f"/tmp/ref_{ad}.wav"
    if not os.path.exists(y): subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", KAY(ad), "-ac", "1", "-ar", "24000", y], check=True)
    return y
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel
torch.set_num_threads(os.cpu_count() or 4); M = ChatterboxMultilingualTTS.from_pretrained(device="cpu"); W = WhisperModel("small", device="cpu", compute_type="int8"); SR = M.sr
sade = lambda s: re.sub(r"[^\wçğıöşü ]", "", s.replace("I", "ı").replace("İ", "i").lower()).split()
def perde(x):
    f = []
    for i in range(0, len(x) - 1920, 480):
        w = x[i:i + 1920]
        if np.sqrt((w ** 2).mean()) < .25 * np.sqrt((x ** 2).mean()): continue
        w = (w - w.mean()) * np.hanning(1920); a = np.correlate(w, w, "full")[1919:]; l = 80 + int(np.argmax(a[80:340]))
        if a[l] > .4 * a[0]: f.append(SR / l)
    return round(float(np.median(f)), 1) if f else 0
R = {}
for k, (ad, m, _, *ses) in enumerate(json.load(open(metin, encoding="utf-8"))["parcalar"]):
    torch.manual_seed(tohum * 100 + k)
    with torch.inference_mode(): x = M.generate(m, language_id="tr", audio_prompt_path=ref(ses[0] if ses else "gm_charon"), exaggeration=ses[1] if len(ses) > 1 else .42, cfg_weight=.5).squeeze(0).cpu().numpy().astype(np.float32)
    ham = f"{cik}/{ad}_{tohum}.wav"; sf.write(ham, x, SR); s, _ = W.transcribe(ham, language="tr", word_timestamps=True)
    w = [[q.word.strip(), round(q.start, 2), round(q.end, 2)] for g in s for q in g.words]; d = " ".join(q[0] for q in w)
    R[ad] = dict(dokum=d, kelime=w, sure=round(len(x) / SR, 2), benzer=round(difflib.SequenceMatcher(None, "".join(sade(m)), "".join(sade(d))).ratio(), 3), perde=perde(x))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", ham, "-ar", "48000", "-b:a", "192k", ham[:-3] + "mp3"], check=True); os.remove(ham); print("NOT:", ad, R[ad]["benzer"], R[ad]["perde"], R[ad]["sure"], flush=True)
json.dump(R, open(f"{cik}/rapor_{tohum}.json", "w", encoding="utf-8"), ensure_ascii=False)
