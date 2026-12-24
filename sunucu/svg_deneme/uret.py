"""Unlimited-SVG deneme: tek görsel -> SVG (Unlimited-SVG) + karşılaştırma için VTracer.
Kullanım: python uret.py <görsel> <çıktı_klasörü>   (llama-server 127.0.0.1:8080'de açık olmalı)
Çıktı: <ad>.svg, <ad>_vt.svg, <ad>_kare.jpg (girdi | Unlimited | VTracer), <ad>.json (süre, token, benzerlik)."""
import base64, io, json, re, subprocess, sys, time, urllib.request
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw, ImageFont
import numpy as np
from skimage.metrics import structural_similarity as ssim

src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
ad = src.stem
foto = "foto" in ad  # Baidu önerisi: fotoğrafta sıcaklık 0.5-0.8, diğerlerinde 0
sicaklik = 0.6 if foto else 0.0


def duzle(im):
    if im.mode not in ("RGBA", "LA", "PA") and "transparency" not in im.info:
        return im.convert("RGB")
    rgba = im.convert("RGBA"); bg = Image.new("RGB", rgba.size, (255, 255, 255))
    bg.paste(rgba, mask=rgba.getchannel("A")); return bg


with Image.open(src) as im:
    kare = ImageOps.pad(duzle(ImageOps.exif_transpose(im)), (2048, 2048),
                        method=Image.Resampling.BICUBIC, color=(127, 127, 127))
gp = out / f"{ad}_girdi2048.png"; kare.save(gp)
buf = io.BytesIO(); kare.save(buf, format="PNG")
url = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

istek = {"messages": [{"role": "user", "content": [
    {"type": "image_url", "image_url": {"url": url}}, {"type": "text", "text": " SVG:"}]}],
    "temperature": sicaklik, "top_k": 0, "top_p": 1, "min_p": 0, "repeat_penalty": 1,
    "max_tokens": 16000, "seed": 1}
t0 = time.time(); ham, hata, kul = "", "", {}
try:
    r = urllib.request.urlopen(urllib.request.Request(
        "http://127.0.0.1:8080/v1/chat/completions", json.dumps(istek).encode(),
        {"Content-Type": "application/json"}), timeout=1800)
    j = json.load(r); ham = j["choices"][0]["message"]["content"] or ""; kul = j.get("usage", {})
    zam = j.get("timings", {})
except Exception as e:
    hata, zam = str(e)[:300], {}
sure = round(time.time() - t0, 1)
(out / f"{ad}_ham.txt").write_text(ham, encoding="utf-8")

m = re.search(r"<svg\b.*?</svg>", ham, re.S)
tamam = bool(m)
if m:
    (out / f"{ad}.svg").write_text(m.group(), encoding="utf-8")
elif "<svg" in ham:  # yarım kalan çizimi de görmek için kapat
    (out / f"{ad}.svg").write_text(ham[ham.index("<svg"):] + "</svg>", encoding="utf-8")

# VTracer (klasik çevirici) aynı 2048 kare girdiyle
t1 = time.time()
try:
    import vtracer
    vtracer.convert_image_to_svg_py(str(gp), str(out / f"{ad}_vt.svg"), colormode="color")
except Exception as e:
    hata += f" | vtracer: {e}"
vt_sure = round(time.time() - t1, 1)


def ciz(svg):
    if not svg.exists(): return None
    p = svg.with_suffix(".render.png")
    k = subprocess.run(["rsvg-convert", "-w", "2048", "-h", "2048", "--keep-aspect-ratio",
                        "-b", "white", str(svg), "-o", str(p)], capture_output=True, timeout=120)
    if k.returncode or not p.exists(): return None
    im = Image.open(p).convert("RGB")
    if im.size != (2048, 2048): im = ImageOps.pad(im, (2048, 2048), color=(255, 255, 255))
    return im


def benz(a, b):
    if b is None: return None
    A = np.asarray(a.convert("L").resize((512, 512))); B = np.asarray(b.convert("L").resize((512, 512)))
    return round(float(ssim(A, B, data_range=255)), 3)


us, vt = ciz(out / f"{ad}.svg"), ciz(out / f"{ad}_vt.svg")
sonuc = {"ad": ad, "tamam": tamam, "sure_sn": sure, "sicaklik": sicaklik,
         "token": kul.get("completion_tokens"), "token_sn": round(zam.get("predicted_per_second", 0), 1),
         "goruntu_isleme_sn": round(zam.get("prompt_ms", 0) / 1000, 1),
         "benzerlik_us": benz(kare, us), "benzerlik_vt": benz(kare, vt), "vt_sure_sn": vt_sure,
         "svg_kb_us": round((out / f"{ad}.svg").stat().st_size / 1024, 1) if (out / f"{ad}.svg").exists() else None,
         "svg_kb_vt": round((out / f"{ad}_vt.svg").stat().st_size / 1024, 1) if (out / f"{ad}_vt.svg").exists() else None,
         "hata": hata}
(out / f"{ad}.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=1), encoding="utf-8")

# yan yana kare: girdi | Unlimited-SVG | VTracer
S = 600; f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
k = Image.new("RGB", (S * 3, S + 50), "white"); d = ImageDraw.Draw(k)
for i, (im, t) in enumerate([(kare, "Girdi"), (us, f"Unlimited-SVG {sonuc['benzerlik_us']}"),
                             (vt, f"VTracer {sonuc['benzerlik_vt']}")]):
    if im is not None: k.paste(im.resize((S, S)), (i * S, 50))
    else: d.text((i * S + 20, S // 2), "çıktı yok", fill="red", font=f)
    d.text((i * S + 10, 10), t, fill="black", font=f)
k.save(out / f"{ad}_kare.jpg", quality=85)
for p in out.glob("*.render.png"): p.unlink()
gp.unlink()
print("NOT:", json.dumps(sonuc, ensure_ascii=False))
