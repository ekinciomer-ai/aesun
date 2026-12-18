"""Kombi bolumu montaji: kare dizileri -> minterpolate 30 fps -> birlestir -> ses + altyazi."""
import os, subprocess
B = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(B, "kareler")
MI = "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1"
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
plan = [  # ad, klasor, sure, ayar
    ("p1", "k1_dis", 11.6, dict(fps=5.5)),
    ("p2", "k2_brulor", 12.1, dict(fps=6)),
    ("p3", "k3_xray", 7.2, dict(fps=6)),
    ("p4", "k4_yogusma", 9.4, dict(fps=6)),
    ("p5", "k5_plaka", 15.7, dict(fps=5.15)),
    ("p6", "k6_gosterge", 12.1, dict(fps=6)),
    ("p7", "k7_ayar", 12.2, dict(fps=6)),
    ("p8", "k6_gosterge", 4.6, dict(fps=6)),
    ("p9", "k1_dis", 6.6, dict(fps=9.5, ters=True)),
]
parcalar = []
for ad, kaynak, sure, o in plan:
    cik = os.path.join(K, f"_m_{ad}.mp4"); vf = []
    if os.path.exists(cik): parcalar.append(cik); continue
    if o.get("ters"): vf.append("reverse")
    vf += [MI, f"trim=start={o.get('bas', 0)}:duration={sure}", "setpts=PTS-STARTPTS", "scale=1080:1920:flags=lanczos,format=yuv420p"]
    ff("-framerate", str(o["fps"]), "-pattern_type", "glob", "-i", os.path.join(K, kaynak, "f_*.png"),
       "-vf", ",".join(vf), "-c:v", "libx264", "-crf", "16", "-preset", "medium", cik)
    parcalar.append(cik)
open(os.path.join(K, "_m_liste.txt"), "w").write("".join(f"file '{p}'\n" for p in parcalar))
ff("-f", "concat", "-safe", "0", "-i", os.path.join(K, "_m_liste.txt"), "-c", "copy", os.path.join(K, "_m_sessiz.mp4"))
ff("-i", os.path.join(K, "_m_sessiz.mp4"), "-i", os.path.join(B, "ses_hizli.mp3"),
   "-vf", "ass=" + os.path.join(B, "altyazi_tam.ass"), "-c:v", "libx264", "-crf", "17", "-preset", "slow",
   "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
   os.path.join(B, "KozmosLab_AslindaNasilCalisir_02_YogusmaliKombi.mp4"))
print("HAZIR")
