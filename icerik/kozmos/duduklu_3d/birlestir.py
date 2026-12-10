"""Kareleri, sesi ve altyaziyi tek dikey videoda birlestirir (ffmpeg gerekir).
Kullanim: python birlestir.py [adim=1]   ->  KozmosLab_AslindaNasilCalisir_01_DudukluTencere.mp4"""
import json, os, subprocess, sys
B = os.path.dirname(os.path.abspath(__file__))
adim = int(sys.argv[1]) if len(sys.argv) > 1 else 1
k = json.load(open(os.path.join(B, "kurgu.json"), encoding="utf-8"))
parca = []
for i, sh in enumerate(k["sahneler"]):
    giris = os.path.join(B, "kareler", sh["kod"], "f_%04d.png")
    cik = os.path.join(B, "kareler", f"_{i:02d}_{sh['kod']}.mp4")
    vf = (f"minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1," if adim > 1 else "fps=30,") + \
         f"trim=duration={sh['sure']},setpts=PTS-STARTPTS," + \
         ("eq=brightness=-0.06:saturation=0.85," if sh.get("koyu") else "") + "format=yuv420p"
    gir = ["-framerate", str(24 // adim), "-start_number", "1", "-i", giris]
    if adim > 1:   # adimli dizi: yalniz tek numarali kareler var
        gir = ["-framerate", str(24 // adim), "-pattern_type", "glob", "-i", os.path.join(B, "kareler", sh["kod"], "f_*.png")]
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *gir, "-vf", vf,
                    "-c:v", "libx264", "-crf", "16", "-preset", "slow", cik], check=True)
    parca.append(cik)
liste = os.path.join(B, "kareler", "_liste.txt")
open(liste, "w").write("".join(f"file '{p}'\n" for p in parca))
sessiz = os.path.join(B, "kareler", "_sessiz.mp4")
subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", liste, "-c", "copy", sessiz], check=True)
ass = os.path.join(B, "altyazi.ass").replace("\\", "/").replace(":", "\\:")
son = os.path.join(B, k["cikti"])
subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", sessiz, "-i", os.path.join(B, k["ses"]),
                "-vf", f"ass='{ass}':fontsdir='{os.path.join(B, 'fontlar').replace(chr(92), '/').replace(':', chr(92) + ':')}'", "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", son], check=True)
print("HAZIR:", son)
