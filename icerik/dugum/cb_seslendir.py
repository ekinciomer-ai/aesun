"""Düğüm serisi & genel Türkçe seslendirme · Chatterbox Multilingual (resemble-ai, MIT), işlemcide.
Kullanım: python cb_seslendir.py <kuyruk_klasoru> <cikti_klasoru>
Her iş: {kod, ref, birlestir(opsiyonel), parcalar:[{ad, ton, metin}]} → <cikti>/<kod>__<ad>.wav ; biten iş kuyruk/tamam/ altına.
birlestir=true ise tüm parçaları doğal eslerle tek <kod>__FULL.wav + <kod>__FULL_zaman.json olarak da birleştirir.
"""
import json, os, sys, time, gc, shutil
import torch, torchaudio, difflib, re, unicodedata
from faster_whisper import WhisperModel
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

TON = {"heyecan": (0.7, 0.35), "vurgu": (0.65, 0.4), "anlatici": (0.5, 0.5), "sakin": (0.42, 0.5)}
KUY, CIK = sys.argv[1], sys.argv[2]
os.makedirs(CIK, exist_ok=True)
os.makedirs(os.path.join(KUY, "tamam"), exist_ok=True)
isler = sorted(f for f in os.listdir(KUY) if f.endswith(".json"))
if not isler:
    print("NOT: kuyruk boş"); sys.exit(0)

torch.set_num_threads(os.cpu_count() or 4)
t0 = time.time()
model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
print(f"NOT: model hazır ({time.time()-t0:.0f} sn)", flush=True)
ASR = WhisperModel("small", device="cpu", compute_type="int8")

def norm(t):
    t = unicodedata.normalize("NFC", t.lower()).replace("i̇", "i")
    return re.sub(r"[^a-zçğıöşü0-9 ]", " ", t).split()

def denetle(wav, sr, metin, yol):
    torchaudio.save(yol, wav, sr)
    seg, _ = ASR.transcribe(yol, language="tr", word_timestamps=True, beam_size=5)
    kel = [w for s in seg for w in (s.words or [])]
    hedef = norm(metin); duyulan = norm(" ".join(w.word for w in kel))
    puan = difflib.SequenceMatcher(None, hedef, duyulan).ratio()
    son = None
    if hedef:
        for w in kel:
            if norm(w.word)[-1:] == hedef[-1:] or difflib.SequenceMatcher(None, "".join(norm(w.word)), hedef[-1]).ratio() > 0.7:
                son = w.end
    fazla = len(duyulan) - len(hedef)
    return puan, son, " ".join(duyulan), fazla

for f in isler:
    js = json.load(open(os.path.join(KUY, f), encoding="utf-8"))
    kod = js["kod"]
    max_try = int(js.get("max_deneme", 4))
    full_chunks = []
    zamanlar = []
    cur_t = 0.0
    gap_s = float(js.get("ara_sn", 0.28))
    gap_wav = torch.zeros((1, int(gap_s * model.sr)))

    for idx_p, p in enumerate(js["parcalar"]):
        ex, cw = TON.get(p.get("ton"), (0.5, 0.5))
        t = time.time()
        en = None
        for d in range(max_try):
            torch.manual_seed(1000 + d * 97)
            with torch.inference_mode():
                wav = model.generate(p["metin"], language_id="tr", audio_prompt_path=js["ref"],
                                     exaggeration=ex if d < 2 else max(0.38, ex - 0.12), cfg_weight=cw)
            puan, son, duy, fazla = denetle(wav, model.sr, p["metin"], "/tmp/_d.wav")
            if son:
                wav = wav[:, :min(wav.shape[1], int((son + 0.18) * model.sr))]
            print(f"NOT:   {kod}/{p['ad']} deneme {d+1}: puan {puan:.2f} fazla {fazla} | {duy}", flush=True)
            if en is None or puan > en[0]:
                en = (puan, wav)
            if puan >= 0.91 and fazla <= 1:
                break
        puan, wav = en
        dur_p = wav.shape[1] / model.sr
        if not js.get("yalniz_tam"):
            torchaudio.save(os.path.join(CIK, f"{kod}__{p['ad']}.wav"), wav, model.sr)
        if js.get("birlestir"):
            full_chunks.append(wav)
            zamanlar.append({"ad": p["ad"], "start": round(cur_t, 3), "end": round(cur_t + dur_p, 3), "metin": p["metin"], "puan": round(puan, 2)})
            cur_t += dur_p
            if idx_p < len(js["parcalar"]) - 1:
                full_chunks.append(gap_wav)
                cur_t += gap_s
        gc.collect()
        print(f"NOT: {kod}/{p['ad']} {'tamam' if puan>=0.85 else 'ZAYIF'} puan {puan:.2f} ({dur_p:.1f} sn ses, {time.time()-t:.0f} sn)", flush=True)

    if js.get("birlestir") and full_chunks:
        full_wav = torch.cat(full_chunks, dim=1)
        torchaudio.save(os.path.join(CIK, f"{kod}__FULL.wav"), full_wav, model.sr)
        json.dump(zamanlar, open(os.path.join(CIK, f"{kod}__FULL_zaman.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    shutil.move(os.path.join(KUY, f), os.path.join(KUY, "tamam", f))
print(f"NOT: toplam {time.time()-t0:.0f} sn")
