#!/usr/bin/env python3
"""Ses Atölyesi · Gemini ve ElevenLabs işleri (sunucuda, root). Kuyruktaki işin sesi kütüphanede motor=gemini/elevenlabs ise
mevcut, denenmiş sunucu betikleriyle üretir (islem_tts_kuyruk.sh = Gemini, islem_ses_kuyruk.sh = ElevenLabs),
parçaları birleştirir, hız + ses seviyesi uygular, cikti/<kod>.mp3 ve durum/<kod>.json yazar.
Kullanım: diger_motor.py <ses_klasoru> <motor_klasoru>   (motor_klasoru: uret.py, SES_KUTUPHANESI.json, islem_*.sh)
Metin ve anahtar günlüğe yazılmaz."""
import json, os, re, shutil, subprocess, sys, tempfile, time

V, M = sys.argv[1], sys.argv[2]
IMAJ = "aesun-tts:1"
ETIKET = re.compile(r"\[[^\]]{1,30}\]")


def jyaz(p, v):
    with open(p + ".tmp", "w", encoding="utf-8") as f:
        json.dump(v, f, ensure_ascii=False, indent=1)
    os.replace(p + ".tmp", p)


def jok(p, d=None):
    try:
        return json.load(open(p, encoding="utf-8"))
    except Exception:
        return d


def bol(metin, sinir):
    """Paragraf/cümle sınırında en çok `sinir` karakterlik parçalar."""
    out, cur = [], ""
    for c in re.findall(r"[^.!?…\n]+(?:[.!?…]+|\n+|$)", metin):
        if len(cur) + len(c) > sinir and cur.strip():
            out.append(cur.strip()); cur = ""
        cur += c
    if cur.strip():
        out.append(cur.strip())
    return out or [metin[:sinir]]


def ffmpeg(klasor, *a):
    return subprocess.run(["docker", "run", "--rm", "--memory", "512m", "--cpus", "1", "-v", f"{klasor}:/w", "--entrypoint", "ffmpeg",
                           IMAJ, "-loglevel", "error", "-y", *a], capture_output=True, text=True, timeout=900)


def isle(kod, is_, s):
    T = tempfile.mkdtemp(prefix="ses_diger_")
    os.chmod(T, 0o755)
    try:
        os.makedirs(f"{T}/kuyruk"); os.makedirs(f"{T}/cikti")
        if s["motor"] == "gemini":
            parcalar = [{"ad": f"p{i:02d}", "metin": m} for i, m in enumerate(bol(is_["metin"], 1400))]
            shutil.copy(f"{M}/uret.py", T); shutil.copy(f"{M}/islem_tts_kuyruk.sh", T)
            os.makedirs(f"{T}/kutuphane"); shutil.copy(f"{M}/SES_KUTUPHANESI.json", f"{T}/kutuphane/")
            jyaz(f"{T}/kuyruk/{kod}.json", {"kod": kod, "motor": "gemini", "ses": s.get("gemini_ses", "charon"), "parcalar": parcalar})
            betik = "islem_tts_kuyruk.sh"
        else:
            temiz = re.sub(r"\s+", " ", ETIKET.sub(" ", is_["metin"])).strip()   # ElevenLabs ton etiketlerini okumasın
            parcalar = [{"ad": f"p{i:02d}", "metin": m} for i, m in enumerate(bol(temiz, 4000))]
            shutil.copy(f"{M}/islem_ses_kuyruk.sh", T)
            jyaz(f"{T}/kuyruk/{kod}.json", {"kod": kod, "voice_id": s["voice_id"], "model": s.get("model", "eleven_multilingual_v2"),
                                            "ayar": s.get("ayar", {}), "dil": "tr", "parcalar": parcalar})
            betik = "islem_ses_kuyruk.sh"
        r = subprocess.run(["bash", betik], cwd=T, capture_output=True, text=True, timeout=1800)
        notlar = [l[4:].strip() for l in (r.stdout + r.stderr).splitlines() if l.startswith("NOT:")]
        dosyalar = [f"{T}/cikti/{kod}__{p['ad']}.mp3" for p in parcalar]
        eksik = [d for d in dosyalar if not os.path.isfile(d)]
        if eksik:
            hata = next((n for n in notlar if "HATA" in n), "ses üretilemedi")
            raise RuntimeError(re.sub(r"[A-Za-z0-9_-]{24,}", "…", hata)[:200])
        subprocess.run(["chown", "-R", "1502:1502", T])   # ffmpeg kapsayıcısı (kullanıcı 1502) yazabilsin
        with open(f"{T}/liste.txt", "w") as f:
            for d in dosyalar:
                f.write(f"file '/w/cikti/{os.path.basename(d)}'\n")
        hiz = float(is_.get("hiz", 1.0))
        filtre = (f"atempo={hiz}," if abs(hiz - 1) > 0.01 else "") + "loudnorm=I=-16:TP=-1.5:LRA=11"
        r2 = ffmpeg(T, "-f", "concat", "-safe", "0", "-i", "/w/liste.txt", "-af", filtre, "-ar", "48000", "-b:a", "192k", "/w/son.mp3")
        if not os.path.isfile(f"{T}/son.mp3"):
            raise RuntimeError("birleştirme hatası: " + (r2.stderr or "")[-150:])
        shutil.move(f"{T}/son.mp3", f"{V}/cikti/{kod}.mp3")
        sure = subprocess.run(["docker", "run", "--rm", "-v", f"{V}/cikti:/w", "--entrypoint", "ffprobe", IMAJ, "-v", "error",
                               "-show_entries", "format=duration", "-of", "csv=p=0", f"/w/{kod}.mp3"], capture_output=True, text=True).stdout.strip()
        kalan = next((n for n in notlar if "kalan karakter" in n), "")
        return {"durum": "hazır", "sure": round(float(sure or 0), 1), "not": kalan}
    finally:
        shutil.rmtree(T, ignore_errors=True)


def main():
    kut = {s["id"]: s for s in (jok(f"{V}/kutuphane.json", {}) or {}).get("sesler", [])}
    for f in sorted(os.listdir(f"{V}/kuyruk")):
        if not f.endswith(".json"):
            continue
        p = f"{V}/kuyruk/{f}"
        is_ = jok(p, {})
        s = kut.get(is_.get("ses"))
        if not s or s.get("motor", "vox") not in ("gemini", "elevenlabs"):
            continue
        kod = is_["kod"]
        os.replace(p, f"{V}/isleniyor/{f}")
        dp = f"{V}/durum/{f}"
        d = jok(dp, {}) or {}
        d.update(durum="işleniyor", basla=int(time.time()), motor=s["motor"]); jyaz(dp, d)
        bas = time.time()
        try:
            d.update(isle(kod, is_, s))
            print(f"NOT: {kod}: hazır ({s['motor']})")
        except Exception as e:
            d.update(durum="hata", hata=str(e)[:200])
            print(f"NOT: {kod}: HATA ({s['motor']})")
        d.update(bitti=int(time.time()), uretim_sn=int(time.time() - bas))
        jyaz(dp, d)
        try:
            os.remove(f"{V}/isleniyor/{f}")
        except Exception:
            pass


if __name__ == "__main__":
    main()
