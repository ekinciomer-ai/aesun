"""Ses Üretim Atölyesi işçisi (VoxCPM2, Apache-2.0). GitHub'ın ayrı makinesinde çalışır.
Kullanım: python isci.py <giris_klasoru> <cikis_klasoru>
giris: kutuphane.json, referans/<dosya>, kuyruk/<kod>.json
cikis: cikti/<kod>.mp3, durum/<kod>.json, referans/<id>.wav (tasarım sesi için ilk örnek), kutuphane_guncel.json
Her iş bitince TESLIM ortam değişkenindeki komut "<kod>" ile çağrılır (sonuç hemen sunucuya gider).
Günlüğe metin YAZILMAZ (depo açık); yalnız kod, süre ve hata türü yazılır.

Metin etiketleri (Gemini/edge kuyruğuyla aynı): [normal] [anlatici] [heyecan] [fisilti] [gizem] [gerilim] [soru] [vurgu]
[sakin] [komik] [hizli] [yavas] [uzgun] [mutlu] [ciddi] ve es için [dur 0.6]. oto_ton açıkken: ? → soru, ! → heyecan, … → gizem.
"""
import json, os, re, subprocess, sys, time
import numpy as np
import soundfile as sf

GIR, CIK = sys.argv[1], sys.argv[2]
for k in ("cikti", "durum", "referans"):
    os.makedirs(os.path.join(CIK, k), exist_ok=True)

TON = {
    "normal": "", "anlatici": "documentary narrator style",
    "heyecan": "excited, energetic, enthusiastic", "fisilti": "whispering softly, quiet",
    "gizem": "mysterious, suspenseful, slightly slower", "gerilim": "tense, dramatic, urgent",
    "soru": "curious, questioning intonation", "vurgu": "emphatic, strong emphasis",
    "sakin": "calm, relaxed, gentle", "komik": "playful, humorous, light-hearted",
    "hizli": "faster pace", "yavas": "slower pace", "uzgun": "sad, emotional, soft",
    "mutlu": "happy, cheerful, warm smile", "ciddi": "serious, authoritative",
}
ORNEK_METIN = "Merhaba, ben bu kanalın anlatıcısıyım. Bugün sizlere çok ilginç bir hikâye anlatacağım; hazırsanız başlayalım."
ETIKET = re.compile(r"\[(dur\s+[0-9.]+|[a-zçğıöşü]+)\]", re.I)


def gunluk(s):
    print("NOT:", s, flush=True)


def jyaz(p, v):
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(v, f, ensure_ascii=False, indent=1)
    os.replace(p + ".tmp", p)


def wav_yap(src, hedef):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ac", "1", "-ar", "24000", hedef], check=True)
    return hedef


def parcala(metin, oto):
    """Metni (ton, cümle | ('dur', saniye)) parçalarına ayırır. Ton, bir sonraki etikete kadar geçerlidir."""
    out, ton = [], "normal"
    konum = 0
    def cumleler(blok, ton):
        for paragraf in re.split(r"\n\s*\n", blok):
            for c in re.findall(r"[^.!?…]+(?:[.!?…]+|$)", paragraf.replace("...", "…")):
                c = c.strip()
                if not c:
                    continue
                t, o = ton, False
                if oto and ton == "normal":
                    t = "soru" if c.endswith("?") else "heyecan" if c.endswith("!") else "gizem" if c.endswith("…") else "normal"
                    o = t != "normal"
                out.append(("c", t, c, o))
            out.append(("p", 0.35))   # paragraf arası
        if out and out[-1][0] == "p":
            out.pop()
    for m in ETIKET.finditer(metin):
        cumleler(metin[konum:m.start()], ton)
        e = m.group(1).lower()
        if e.startswith("dur"):
            try:
                out.append(("p", min(3.0, float(e.split()[1]))))
            except Exception:
                pass
        elif e in TON:
            ton = e
        konum = m.end()
    cumleler(metin[konum:], ton)
    return out


def grupla(parcalar, tam_klon, sinir=260):
    """Aynı tondaki ardışık cümleleri tek parçada birleştirir (daha az parça = ses kaymaz, daha hızlı).
    Tam klon modunda otomatik (noktalamadan gelen) tonlar kaldırılır: model tonlamayı referanstan ve noktalamadan alır."""
    out = []
    for p in parcalar:
        if p[0] == "p":
            out.append(p); continue
        _, ton, c, oto = p
        if tam_klon and oto:
            ton = "normal"
        if out and out[-1][0] == "c" and out[-1][1] == ton and len(out[-1][2]) + len(c) < sinir:
            out[-1] = ("c", ton, out[-1][2] + " " + c)
        else:
            out.append(("c", ton, c))
    return out


def main():
    from voxcpm import VoxCPM
    import torch
    kut = json.load(open(os.path.join(GIR, "kutuphane.json"), encoding="utf-8"))
    sesler = {s["id"]: s for s in kut.get("sesler", [])}
    isler = sorted(f for f in os.listdir(os.path.join(GIR, "kuyruk")) if f.endswith(".json"))
    if not isler:
        gunluk("kuyruk boş"); return
    t0 = time.time()
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False, optimize=False)
    SR = model.tts_model.sample_rate
    gunluk(f"model hazır ({time.time()-t0:.0f} sn) · {len(isler)} iş")
    guncel = False

    def referans(s):
        """Sesin referans wav yolu; tasarım sesinde ilk kez örnek üretir (sonraki işlerde aynı ses)."""
        nonlocal guncel
        if s.get("ref"):
            for kok in (os.path.join(CIK, "referans"), os.path.join(GIR, "referans")):
                p = os.path.join(kok, s["ref"])
                if os.path.isfile(p):
                    w = os.path.join(CIK, "_ref_" + s["id"] + ".wav")
                    return w if os.path.isfile(w) else wav_yap(p, w)
        if s.get("tur") == "tasarim" and s.get("tarif"):
            torch.manual_seed(1234)
            wav = model.generate(text=f"({s['tarif']}){ORNEK_METIN}", cfg_value=2.0, inference_timesteps=10)
            p = os.path.join(CIK, "referans", s["id"] + ".wav")
            sf.write(p, wav, SR)
            s["ref"] = s["id"] + ".wav"; s["ref_metin"] = ORNEK_METIN; guncel = guncel or not s["id"].startswith("oz_")
            gunluk(f"tasarım sesi örneği üretildi: {s['id']}")
            return wav_yap(p, os.path.join(CIK, "_ref_" + s["id"] + ".wav"))
        return None

    for f in isler:
        js = json.load(open(os.path.join(GIR, "kuyruk", f), encoding="utf-8"))
        kod = js["kod"]
        durum = {k: v for k, v in js.items() if k != "metin"}
        durum.update(durum="işleniyor", basla=int(time.time()))
        bas = time.time()
        try:
            s = sesler.get(js["ses"])
            if js.get("tarif"):  # işe özel tasarım sesi: aynı tarif = aynı sabit referans (tohum 1234), kütüphaneye yazılmaz
                import hashlib
                sid = "oz_" + hashlib.md5(js["tarif"].encode()).hexdigest()[:10]
                s = {"id": sid, "tur": "tasarim", "tarif": js["tarif"]}
                if os.path.isfile(os.path.join(CIK, "referans", sid + ".wav")):
                    s["ref"], s["ref_metin"] = sid + ".wav", ORNEK_METIN
            if not s:
                raise ValueError("ses kütüphanede yok")
            ref = referans(s)
            ref_metin = (s.get("ref_metin") or "").strip()
            stil = (js.get("stil") or "").strip()
            parcalar = grupla(parcala(js["metin"], js.get("oto_ton", True)), bool(ref and ref_metin))
            ara = np.zeros(int(SR * float(js.get("ara", 0.25))), dtype=np.float32)
            ses_parca, n = [], sum(1 for p in parcalar if p[0] == "c")
            torch.manual_seed(1234)
            i = 0
            for p in parcalar:
                if p[0] == "p":
                    ses_parca.append(np.zeros(int(SR * p[1]), dtype=np.float32)); continue
                _, ton, cumle = p[:3]
                tarif = ", ".join(x for x in (stil, TON.get(ton, "")) if x)
                if not ref and s.get("tarif"):
                    tarif = ", ".join(x for x in (s["tarif"], tarif) if x)
                # Klon/referans seste parantezli tarif okunur (İngilizce karışır): yalnız referanssız tasarım sesinde ver
                metin = f"({tarif}){cumle}" if (tarif and not ref) else cumle
                kw = dict(text=metin, cfg_value=float(js.get("cfg", 2.0)), inference_timesteps=int(js.get("adim", 10)))
                if ref:
                    kw["reference_wav_path"] = ref
                    if ref_metin:
                        kw.update(prompt_wav_path=ref, prompt_text=ref_metin)
                wav = model.generate(**kw)
                ses_parca += [np.asarray(wav, dtype=np.float32), ara]
                i += 1
                gunluk(f"{kod}: {i}/{n} cümle")
            tum = np.concatenate(ses_parca) if ses_parca else np.zeros(SR, dtype=np.float32)
            ham = os.path.join(CIK, f"_{kod}.wav")
            sf.write(ham, tum, SR)
            hiz = float(js.get("hiz", 1.0))
            filtre = (f"atempo={hiz}," if abs(hiz - 1) > 0.01 else "") + "loudnorm=I=-16:TP=-1.5:LRA=11"
            mp3 = os.path.join(CIK, "cikti", f"{kod}.mp3")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", ham, "-af", filtre, "-ar", "48000", "-b:a", "192k", mp3], check=True)
            os.remove(ham)
            sure = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3],
                                        capture_output=True, text=True).stdout.strip() or 0)
            durum.update(durum="hazır", sure=round(sure, 1), uretim_sn=int(time.time() - bas), bitti=int(time.time()), cumle=n)
            gunluk(f"{kod}: hazır · {sure:.1f} sn ses · {time.time()-bas:.0f} sn")
        except Exception as e:
            durum.update(durum="hata", hata=f"{type(e).__name__}: {str(e)[:200]}", bitti=int(time.time()))
            gunluk(f"{kod}: HATA {type(e).__name__}")
        jyaz(os.path.join(CIK, "durum", f"{kod}.json"), durum)
        if os.environ.get("TESLIM"):
            subprocess.run([*os.environ["TESLIM"].split(), kod])
    if guncel:
        jyaz(os.path.join(CIK, "kutuphane_guncel.json"), {"sesler": list(sesler.values())})


if __name__ == "__main__":
    main()
