"""Düğüm serisi & genel Türkçe seslendirme · Chatterbox Multilingual (resemble-ai, MIT), işlemcide.
Kullanım: python cb_seslendir.py <kuyruk_klasoru> <cikti_klasoru>
Tam ve eksiksiz okuma koruması:
- Sayı/yazı eşitlemeli Whisper denetimi (1972 <-> bin dokuz yüz yetmiş iki vb.)
- Cümle sonu ASLA erken kırpılmaz; yalnızca sonda >=2 fazladan uydurma kelime varsa güvenli payla (+0.32 sn) temizlenir.
- En çok max_deneme (varsayılan 5) deneme yapılır, hem benzerliği yüksek hem eksik kelimesi olmayan en tam okuma seçilir.
"""
import json, os, sys, time, gc, shutil
import torch, torchaudio, difflib, re, unicodedata
from faster_whisper import WhisperModel
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

TON = {"heyecan": (0.68, 0.38), "vurgu": (0.62, 0.42), "anlatici": (0.48, 0.52), "sakin": (0.42, 0.52)}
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

SAYI_SOZLUK = {
    "1972": "bin dokuz yüz yetmiş iki",
    "1969": "bin dokuz yüz altmış dokuz",
    "1974": "bin dokuz yüz yetmiş dört",
    "1970": "bin dokuz yüz yetmiş",
    "70": "yetmiş",
    "40": "kırk",
    "30": "otuz",
    "24": "yirmi dört",
    "15": "on beş",
    "10": "on",
    "8": "sekiz",
    "3": "üç",
    "2": "iki",
    "1": "bir",
}

def norm(t):
    t = unicodedata.normalize("NFC", t.lower()).replace("i̇", "i").replace("â", "a").replace("î", "i").replace("û", "u")
    for rakam, yazi in sorted(SAYI_SOZLUK.items(), key=lambda x: -len(x[0])):
        t = re.sub(rf"\b{rakam}\b", yazi, t)
    return re.sub(r"[^a-zçğıöşü0-9 ]", " ", t).split()

def denetle(wav, sr, metin, yol):
    torchaudio.save(yol, wav, sr)
    seg, _ = ASR.transcribe(yol, language="tr", word_timestamps=True, beam_size=5)
    kel = [w for s in seg for w in (s.words or [])]
    hedef = norm(metin)
    duyulan = norm(" ".join(w.word for w in kel))
    puan = difflib.SequenceMatcher(None, hedef, duyulan).ratio()
    fazla = len(duyulan) - len(hedef)
    # YALNIZCA sonda 2 veya daha fazla fazladan uydurma kelime varsa son hedef kelimesinden +0.32 sn sonrasını kes
    kes_sn = None
    if fazla >= 2 and hedef and len(kel) > len(hedef):
        son_hedef = hedef[-1]
        for idx_w in range(max(0, len(hedef) - 2), min(len(kel), len(hedef) + 2)):
            kw = "".join(norm(kel[idx_w].word))
            if kw == son_hedef or difflib.SequenceMatcher(None, kw, son_hedef).ratio() > 0.72:
                kes_sn = kel[idx_w].end + 0.32
    return puan, kes_sn, " ".join(duyulan), fazla

def tr_hazirla(metin, js):
    """Türkçe telaffuz düzeltmesi. Model metni Python lower() ile küçültüyor: 'I'->'i', 'İ'->'i̇' olur
    (Irak->irak, Ilısu->ilısu) ve özel adlar yabancı gibi okunur. Önce Türkçe kuralla küçült,
    özel ad eklerindeki kesme işaretini kaldır (Elazığ'da -> elazığda), iş dosyasındaki 'telaffuz' sözlüğünü uygula."""
    if js.get("tr_duzelt", True) is False:
        return metin
    for k, v in (js.get("telaffuz") or {}).items():
        metin = re.sub(rf"(?<!\w){re.escape(k)}", v, metin)
    metin = re.sub(r"(?<=\w)['’](?=\w)", "", metin)
    return metin.replace("I", "ı").replace("İ", "i").lower()

for f in isler:
    js = json.load(open(os.path.join(KUY, f), encoding="utf-8"))
    kod = js["kod"]
    max_try = int(js.get("max_deneme", 5))
    full_chunks = []
    zamanlar = []
    cur_t = 0.0
    default_gap = float(js.get("ara_sn", 0.28))

    for idx_p, p in enumerate(js["parcalar"]):
        ex, cw = TON.get(p.get("ton"), (0.48, 0.52))
        t = time.time()
        en = None
        for d in range(max_try):
            torch.manual_seed(1200 + d * 137 + idx_p * 17)
            with torch.inference_mode():
                wav = model.generate(
                    tr_hazirla(p["metin"], js),
                    language_id="tr",
                    audio_prompt_path=js["ref"],
                    exaggeration=ex if d < 2 else max(0.36, ex - 0.10),
                    cfg_weight=cw if d < 3 else min(0.62, cw + 0.08),
                )
            puan, kes_sn, duy, fazla = denetle(wav, model.sr, p["metin"], "/tmp/_d.wav")
            if kes_sn is not None:
                wav = wav[:, :min(wav.shape[1], int(kes_sn * model.sr))]
            # Eksik okumalara (-2 veya daha fazla eksik kelime) ceza ver ki tam okuma seçilsin
            eksik_ceza = 0.08 * abs(fazla) if fazla <= -2 else (0.04 * fazla if fazla >= 3 else 0.0)
            skor = puan - eksik_ceza
            print(f"NOT:   {kod}/{p['ad']} d{d+1}: puan={puan:.2f} skor={skor:.2f} fark={fazla:+d} | {duy}", flush=True)
            if en is None or skor > en[0]:
                en = (skor, puan, wav, duy)
            if puan >= 0.93 and -1 <= fazla <= 1:
                break
        skor, puan, wav, duy = en
        dur_p = wav.shape[1] / model.sr
        if not js.get("yalniz_tam"):
            torchaudio.save(os.path.join(CIK, f"{kod}__{p['ad']}.wav"), wav, model.sr)
        if js.get("birlestir"):
            full_chunks.append(wav)
            zamanlar.append({
                "ad": p["ad"],
                "start": round(cur_t, 3),
                "end": round(cur_t + dur_p, 3),
                "metin": p["metin"],
                "duyulan": duy,
                "puan": round(puan, 2),
            })
            cur_t += dur_p
            if idx_p < len(js["parcalar"]) - 1:
                es_s = float(p.get("es", default_gap))
                full_chunks.append(torch.zeros((1, int(es_s * model.sr))))
                cur_t += es_s
        gc.collect()
        print(f"NOT: {kod}/{p['ad']} {'tamam' if puan>=0.88 else 'KONTROL'} puan {puan:.2f} ({dur_p:.1f} sn, {time.time()-t:.0f} sn)", flush=True)

    if js.get("birlestir") and full_chunks:
        full_wav = torch.cat(full_chunks, dim=1)
        torchaudio.save(os.path.join(CIK, f"{kod}__FULL.wav"), full_wav, model.sr)
        json.dump(zamanlar, open(os.path.join(CIK, f"{kod}__FULL_zaman.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)

    shutil.move(os.path.join(KUY, f), os.path.join(KUY, "tamam", f))
print(f"NOT: toplam {time.time()-t0:.0f} sn")
