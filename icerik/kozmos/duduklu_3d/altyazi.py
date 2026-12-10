"""Kelime kelime altyazi (.ass): sesteki sessizliklerden cumle sinirlarini bulur,
cumle icinde kelimeleri harf sayisina gore dagitir. Aktif kelime Kozmos turuncusu.
Kullanim: python3 altyazi.py ses.mp3 metin.json cikti.ass [baslik_bitis_sn]
metin.json: vox is dosyasi (ton etiketleri ayiklanir)."""
import json, re, subprocess, sys

ses, metin_dosya, cikti = sys.argv[1:4]
baslik_bit = float(sys.argv[4]) if len(sys.argv) > 4 else 0

metin = json.load(open(metin_dosya))["metin"]
temiz = re.sub(r"\[[^\]]*\]", " ", metin)
cumleler = [c.strip() for c in re.split(r"(?<=[.!?])\s+", temiz) if c.strip()]

# sessizlikler
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", ses, "-af", "silencedetect=noise=-35dB:d=0.18", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
bas = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
son = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
sure = float(re.search(r"Duration: (\d+):(\d+):([\d.]+)", log).group(3)) + 60 * int(re.search(r"Duration: (\d+):(\d+):", log).group(2))
# konusma araliklari
araliklar, t = [], 0.0
for s, e in zip(bas, son + [sure]):
    if s - t > 0.15: araliklar.append([t, s])
    t = e
if sure - t > 0.15: araliklar.append([t, sure])

# araliklari cumlelere esle: cumle sayisi kadar en uygun bolunme (uzunluk orani ile acgozlu)
toplam_harf = sum(len(c) for c in cumleler)
konusma = sum(e - s for s, e in araliklar)
seg = []
i = 0
for c in cumleler:
    hedef = len(c) / toplam_harf * konusma
    s0 = araliklar[i][0]; dolu = 0.0
    while i < len(araliklar):
        dolu += araliklar[i][1] - araliklar[i][0]
        e0 = araliklar[i][1]; i += 1
        kalan_c = len(cumleler) - len(seg) - 1
        if dolu >= hedef * 0.75 or len(araliklar) - i <= kalan_c:
            break
    seg.append((c, s0, e0))

def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

ust = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Alt,Inter Display Black,74,&H00FFFFFF,&H00FFFFFF,&H00141414,&H64000000,-1,0,0,0,100,100,0,0,1,6,2,2,90,90,430,1
Style: Ust,JetBrains Mono ExtraBold,34,&H00F0F0F0,&H00FFFFFF,&H00141414,&H00000000,-1,0,0,0,100,100,6,0,1,3,0,7,70,70,150,1
Style: Baslik,Inter Display Black,150,&H00FFFFFF,&H00FFFFFF,&H00141414,&H50000000,-1,0,0,0,100,100,-2,0,1,7,3,7,62,62,200,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
TURUNCU = "&H0028A0FF&"   # BGR: turuncu
satirlar = []
if baslik_bit:
    satirlar.append(f"Dialogue: 1,{ts(0.15)},{ts(baslik_bit)},Ust,,0,0,0,,{{\\fad(200,250)}}ASLINDA NASIL ÇALIŞIR")
    satirlar.append(f"Dialogue: 1,{ts(0.15)},{ts(baslik_bit)},Baslik,,0,0,0,,{{\\fad(200,250)\\pos(62,215)\\an7}}Düdüklü\\NTencere{{\\c{TURUNCU}}}.")

for c, s0, e0 in seg:
    kel = c.split()
    # 2-4 kelimelik gruplar halinde goster (okunur), grup icinde aktif kelime renkli
    gruplar, g = [], []
    for k in kel:
        g.append(k)
        if len(g) >= 3 or k.endswith((",", ".", "?", "!")):
            gruplar.append(g); g = []
    if g: gruplar.append(g)
    harf = sum(len(k) + 1 for k in kel); t = s0; dur = e0 - s0
    for g in gruplar:
        for j, k in enumerate(g):
            d = (len(k) + 1) / harf * dur
            parca = " ".join((f"{{\\c{TURUNCU}}}{w}{{\\c&H00FFFFFF&}}" if jj == j else w) for jj, w in enumerate(g))
            satirlar.append(f"Dialogue: 0,{ts(t)},{ts(t + d)},Alt,,0,0,0,,{parca}")
            t += d
open(cikti, "w").write(ust + "\n".join(satirlar) + "\n")
print("cumle", len(cumleler), "aralik", len(araliklar), "sure", round(sure, 1))
for c, s0, e0 in seg: print(round(s0, 2), round(e0, 2), c[:50])
