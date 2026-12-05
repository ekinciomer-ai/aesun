"""Konuya uygun ortam sesi (Openverse · yalnız Freesound + CC0) — efekt_ekle.py tarafından çağrılır.
Kurgu dosyasındaki sahnelerin metni (ad, b1, b2, etiket, o aralıktaki kelimeler/altyazı) okunur; sözlükteki ilk eşleşen
anahtar kelimeye göre ya sahne boyunca hafif bir ORTAM sesi (yağmur, kalabalık…) ya da sahne başında tek bir VURGU sesi
(uçak geçişi, kasa…) seçilir. Ses düzeyleri anlatımın çok altındadır (ortam -32 LUFS, vurgu -27 LUFS; anlatım ~-14).
Din/ibadet sesleri ve şiddet içeren sesler (silah vb.) bilerek sözlükte yok.
"""
import json, os, re, subprocess, urllib.parse, urllib.request

# (kök listesi, İngilizce arama, tür)  — tür: "ortam" sahne boyu, "vurgu" sahne başında tek ses
SOZLUK = [
    (["yağmur", "sağanak"], "rain ambience", "ortam"),
    (["fırtına", "şimşek", "yıldırım", "gök gürültü"], "thunder storm", "ortam"),
    (["rüzgar", "rüzgâr", "kasırga", "tayfun"], "wind howling", "ortam"),
    (["deniz", "okyanus", "dalga", "sahil", "plaj", "kıyı"], "ocean waves", "ortam"),
    (["nehir", "dere", "şelale", "ırmak"], "river stream water", "ortam"),
    (["orman", "ağaçlar"], "forest birds ambience", "ortam"),
    (["kuş"], "birds chirping", "ortam"),
    (["gece"], "night crickets", "ortam"),
    (["stadyum", "tribün", "taraftar", "gol", "maç", "şampiyon", "kupa", "lig"], "stadium crowd cheering", "ortam"),
    (["kalabalık", "miting", "meydan", "seyirci", "halk", "protesto"], "crowd murmur", "ortam"),
    (["şehir", "trafik", "cadde", "sokak"], "city traffic ambience", "ortam"),
    (["okul", "sınıf", "öğrenci", "öğretmen", "ders"], "classroom ambience", "ortam"),
    (["pazar", "çarşı", "market", "bakkal"], "market crowd ambience", "ortam"),
    (["fabrika", "üretim", "makine", "tezgah"], "factory machinery", "ortam"),
    (["inşaat", "şantiye", "beton", "vinç"], "construction site", "ortam"),
    (["savaş", "cephe", "muharebe", "ordu", "asker", "seferberlik"], "battle ambience distant", "ortam"),
    (["kar", "kış", "buz", "soğuk", "çığ"], "winter wind snow", "ortam"),
    (["ateş", "yangın", "alev", "ocak", "şömine"], "fire crackling", "ortam"),
    (["uzay", "yıldız", "galaksi", "gezegen", "teleskop", "astronot", "roket", "nasa"], "space ambience drone", "ortam"),
    (["tren", "demiryolu", "istasyon", "lokomotif", "hızlı tren", "marmaray"], "train passing", "vurgu"),
    (["liman", "gemi", "vapur", "feribot", "denizcilik"], "ship horn harbor", "vurgu"),
    (["uçak", "havacılık", "pilot", "havaalanı", "hava kuvvet", "jet"], "airplane flyby", "vurgu"),
    (["araba", "otomobil", "otoyol", "otobüs", "kamyon", "sürücü"], "car pass by", "vurgu"),
    (["hastane", "ameliyat"], "hospital ambience", "ortam"),
    (["ofis", "büro", "memur", "toplantı"], "office ambience", "ortam"),
    (["kütüphane", "kitap", "roman", "yazar", "fuar"], "book page turn", "vurgu"),
    (["gazete", "haber", "manşet"], "newspaper page turn", "vurgu"),
    (["deprem", "sarsıntı", "fay"], "earthquake rumble", "vurgu"),
    (["patlama", "bomba", "infilak"], "distant explosion", "vurgu"),
    (["alarm", "siren", "ambulans"], "siren distant", "vurgu"),
    (["telefon"], "phone ringing", "vurgu"),
    (["geri sayım", "saat kulesi", "tik tak"], "clock ticking", "ortam"),
    (["para", "altın", "lira", "maaş", "borsa", "dolar"], "cash register coins", "vurgu"),
    (["imza", "kanun", "yasa", "yönetmelik", "dilekçe", "sözleşme", "tapu"], "pen writing paper", "vurgu"),
    (["daktilo"], "typewriter", "vurgu"),
    (["kapı"], "door knock", "vurgu"),
    (["kalp atış", "nabız"], "heartbeat", "vurgu"),
    (["kamera", "fotoğraf", "çekim"], "camera shutter", "vurgu"),
    (["zil", "teneffüs"], "bell ring", "vurgu"),
]
DUZEY = {"ortam": -32, "vurgu": -27}


def kucuk(s):
    return (s or "").replace("İ", "i").replace("I", "ı").lower()


def sahne_metinleri(k):
    sah = [s for s in k.get("sahneler", []) if isinstance(s, dict) and "bas" in s and "son" in s]
    kel = k.get("kelimeler") or []
    alt = k.get("altyazi") or []
    out = []
    for s in sah:
        b, e = float(s["bas"]), float(s["son"])
        parca = [s.get("ad", ""), s.get("b1", ""), s.get("b2", ""), s.get("etiket") or ""]
        parca += [w.get("k", "") for w in kel if isinstance(w, dict) and b <= float(w.get("b", -1)) < e]
        parca += [a.get("metin", "") for a in alt if isinstance(a, dict) and float(a.get("bas", 0)) < e and float(a.get("son", 0)) > b]
        out.append((b, e, kucuk(" ".join(str(p) for p in parca if p))))
    return out


def eslestir(metin):
    kelimeler = re.findall(r"[a-zçğıöşüâîû]+", metin)
    for kokler, sorgu, tur in SOZLUK:
        for kok in kokler:
            if " " in kok:
                if kok in metin: return kok, sorgu, tur
            elif any(w.startswith(kok) for w in kelimeler) and (len(kok) >= 4 or kok in kelimeler):
                return kok, sorgu, tur
    return None


def openverse(sorgu, tur, tmp, onbellek):
    if sorgu in onbellek: return onbellek[sorgu]
    q = {"q": sorgu, "source": "freesound", "license": "cc0", "page_size": 20}
    req = urllib.request.Request("https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode(q), headers={"User-Agent": "aesun-video/1.0"})
    sonuc = None
    try:
        js = json.load(urllib.request.urlopen(req, timeout=30))
        ust = 600000 if tur == "ortam" else 60000   # ms; uzun kayıt kırpılır
        alt = 4000 if tur == "ortam" else 500
        aday = [x for x in js.get("results", []) if x.get("license") == "cc0" and x.get("provider") == "freesound" and x.get("url")
                and alt <= (x.get("duration") or 0) <= ust and (x.get("category") or "") != "music"]
        for x in aday[:4]:
            try:
                ham = os.path.join(tmp, "ov_" + str(len(onbellek)) + os.path.splitext(urllib.parse.urlparse(x["url"]).path)[1])
                urllib.request.urlretrieve(x["url"], ham)
                sonuc = (ham, {"baslik": x.get("title"), "yapan": x.get("creator"), "lisans": "CC0 1.0",
                               "sayfa": x.get("foreign_landing_url"), "openverse_id": x.get("id")})
                break
            except Exception:
                continue
        if not sonuc: print(f"NOT: Openverse '{sorgu}': uygun CC0 ses yok ({len(js.get('results', []))} sonuç)")
    except Exception as e:
        print(f"NOT: Openverse '{sorgu}' alınamadı ({type(e).__name__})")
    onbellek[sorgu] = sonuc
    return sonuc


def olaylar(kurgu_yolu, tmp):
    """Döner: (olay listesi, sahne başlangıçları) — olay: {t, dosya, seviye, ses, kaynak, lisans}"""
    k = json.load(open(kurgu_yolu, encoding="utf-8"))
    sahneler = sahne_metinleri(k)
    # 1) sahne → eşleşme; art arda aynı ORTAM sesi tek parça olur; her VURGU sesi videoda bir kez; sınır: 3 ortam + 3 vurgu
    parcalar = []
    for b, e, metin in sahneler:
        m = eslestir(metin)
        if not m: continue
        kok, sorgu, tur = m
        if tur == "ortam" and parcalar and parcalar[-1][3] == sorgu and abs(parcalar[-1][1] - b) < 0.3:
            parcalar[-1][1] = e; continue
        parcalar.append([b, e, kok, sorgu, tur])
    secilen, goruldu, say = [], set(), {"ortam": 0, "vurgu": 0}
    for b, e, kok, sorgu, tur in parcalar:
        if e - b < 1.5 or (tur == "vurgu" and sorgu in goruldu) or say[tur] >= 3: continue
        goruldu.add(sorgu); say[tur] += 1; secilen.append((b, e, kok, sorgu, tur))
    sonuc, onbellek = [], {}
    for i, (b, e, kok, sorgu, tur) in enumerate(secilen):
        bulunan = openverse(sorgu, tur, tmp, onbellek)
        if not bulunan: continue
        ham, lis = bulunan
        uz = (e - b) if tur == "ortam" else min(2.5, e - b)
        f = os.path.join(tmp, f"ortam_{i}.wav")
        fade = min(0.8, uz / 4)
        bas_sessiz = "silenceremove=start_periods=1:start_threshold=-40dB," if tur == "vurgu" else ""
        filtre = (f"{bas_sessiz}loudnorm=I={DUZEY[tur]}:TP=-8:LRA=11,"
                  f"afade=t=in:d={fade:.2f},afade=t=out:st={max(0, uz - fade):.2f}:d={fade:.2f}")
        ok = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1" if tur == "ortam" else "0", "-i", ham,
                             "-t", f"{uz:.2f}", "-af", filtre, "-ar", "48000", "-ac", "2", f], capture_output=True).returncode == 0
        if not ok: continue
        sonuc.append({"t": round(b, 3), "dosya": f, "seviye": 1.0, "ses": f"{tur}: {sorgu} ({lis['baslik']})",
                      "kaynak": lis["sayfa"], "lisans": "CC0 1.0 (Freesound, kaynak göstermek gerekmez)", "anahtar": kok, "kayit": lis})
        print(f"NOT: {b:.1f}-{e:.1f} sn · '{kok}' → {tur}: {sorgu}")
    return sonuc, [round(b, 3) for b, _, _ in sahneler]
