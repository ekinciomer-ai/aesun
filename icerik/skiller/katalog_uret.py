"""icerik/skiller/katalog.json üretir: her SKILL.md (ad, açıklama, tür, maliyet, anahtar kelimeler) + icerik/VIDEO_FORMATLARI.md tablosu.
Claude, Antigravity (Anti) ve GPT aynı kataloğu okur. Yeni skill eklenince: python3 icerik/skiller/katalog_uret.py"""
import json, os, re, time
K = os.path.dirname(os.path.abspath(__file__)); KOK = os.path.dirname(os.path.dirname(K))
TUR = {"ses": ["ses", "seslendirme", "tts", "klon"], "analiz": ["analiz", "dna", "kare kare", "çöz"],
       "fikir": ["fikir", "ilham", "istem", "prompt", "senaryo", "plan"], "video": ["video", "film", "shorts", "render", "animasyon"]}
ELLE = {"ses-atolyesi": "ses", "video-dna-cikar": "analiz", "yumurta-stili-analiz": "analiz", "youtube-ajan": "kanal",
        "kanal-uretim-hatti": "kanal", "video-skill-havuzu": "kanal", "ai-kisa-video-fikir-kutusu": "fikir", "gorsel-video-istem": "fikir",
        "karakter-video-promptu": "fikir", "antik-studyo-icerik": "fikir", "tarih-dm-icerik": "fikir"}
def tur_bul(ad, t):
    return ELLE.get(ad, "video")
def maliyet(t):
    t = t.lower()
    if "ücretsiz" in t or "kodla" in t or "kod ile" in t: return "ücretsiz"
    if "kredi" in t or "higgsfield" in t or "topview" in t: return "kredili"
    return "ücretsiz/düşük"
def on_bilgi(md):
    m = re.match(r"^---\n(.*?)\n---\n", md, re.S); d = {}
    if m:
        for l in m.group(1).splitlines():
            if ":" in l: a, b = l.split(":", 1); d[a.strip()] = b.strip().strip('"').strip("'")
    return d
sk = []
for ad in sorted(os.listdir(K)):
    p = os.path.join(K, ad, "SKILL.md")
    if not os.path.isfile(p): continue
    md = open(p, encoding="utf-8").read(); f = on_bilgi(md)
    gov = md[md.find("---", 3) + 3:] if md.startswith("---") else md
    baslik = (re.search(r"^#\s+(.+)$", gov, re.M) or [None, ad])[1]
    tetik = [x.strip("\\ ") for x in re.findall(r"['\"“]([^'\"”]{4,40})['\"”]", f.get("description", "")) if len(x.strip("\\ ")) > 3]
    sk.append({"id": ad, "tip": "skill", "ad": baslik.strip()[:80], "aciklama": f.get("description", "")[:400],
               "tur": tur_bul(ad, f.get("description", "")), "maliyet": maliyet(md[:3000]),
               "tetik": tetik[:8], "yol": f"icerik/skiller/{ad}/SKILL.md", "boyut": len(md)})
fm = os.path.join(KOK, "icerik", "VIDEO_FORMATLARI.md")
if os.path.isfile(fm):
    for l in open(fm, encoding="utf-8"):
        h = [x.strip() for x in l.strip().strip("|").split("|")]
        if len(h) >= 6 and h[0].isdigit():
            ad = re.sub(r"\*\*", "", h[1])
            sk.append({"id": "format_" + h[0], "tip": "format", "ad": f"Format {h[0]} · {ad}"[:90], "aciklama": re.sub(r"\*\*", "", h[2])[:400],
                       "ornek": h[3][:200], "arac": h[4][:200], "tur": "video", "maliyet": re.sub(r"\*\*", "", h[5])[:60], "yol": "icerik/VIDEO_FORMATLARI.md"})
an = os.path.join(KOK, "icerik", "analiz", "sonuc")
analizler = []
if os.path.isdir(an):
    for f in sorted(os.listdir(an), reverse=True):
        if f.endswith(".md"):
            md = open(os.path.join(an, f), encoding="utf-8").read()
            analizler.append({"kod": f[:-3], "baslik": (re.search(r"^#\s+(.+)$", md, re.M) or [None, f[:-3]])[1][:100],
                              "ozet": re.sub(r"\s+", " ", re.sub(r"^#.*$", "", md, flags=re.M)).strip()[:300], "yol": f"icerik/analiz/sonuc/{f}"})
json.dump({"guncelleme": time.strftime("%Y-%m-%d %H:%M"), "kayitlar": sk, "analizler": analizler},
          open(os.path.join(K, "katalog.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(sk)} kayıt, {len(analizler)} analiz")
