"""Sunucuda son montaj: sahne klipleri + ses + altyazi + bilgi kartlari."""
import os, subprocess, json
B = "/home/claude/kz3d"
K = os.path.join(B, "kareler")
def ff(*a): subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *a], check=True)
MI = "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1"

# zaman cizelgesi (saniye), ses_hizli.mp3'e gore
plan = [
    ("s1",  "s1", 7.6, dict(fps=7.9)),                      # ocak, yaklasma
    ("s1b", "s7_kilit", 5.0, dict(fps=6)),                # "kapagi neden zorla acmamali"
    ("s2",  "s2_acik", 11.5, dict(fps=8)),
    ("s3",  "s3_kesit", 13.4, dict(fps=6)),
    ("s4",  "s4_nohut", 9.3, dict(fps=6)),
    ("s5",  "s1", 14.3, dict(fps=4.2, koyu=True)),         # Erzurum: ocak planlari yavas ve koyu
    ("s6",  "s6_dudu", 11.9, dict(fps=6)),
    ("s7",  "s7_kilit", 9.4, dict(fps=6, bas=0.5)),
    ("s8",  "s1", 5.8, dict(fps=10.3, ters=True)),        # kapanis: geri cekilme
]
parcalar = []
for ad, kaynak, sure, o in plan:
    klasor = os.path.join(B, kaynak) if kaynak == "s1" else os.path.join(K, kaynak)
    cik = os.path.join(K, f"_m_{ad}.mp4")
    vf = []
    if o.get("ters"): vf.append("reverse")
    vf += [MI, f"trim=start={o.get('bas', 0)}:duration={sure}", "setpts=PTS-STARTPTS"]
    if o.get("koyu"): vf.append("eq=brightness=-0.10:saturation=0.75,gblur=sigma=6")
    vf.append("scale=1080:1920:flags=lanczos,format=yuv420p")
    ff("-framerate", str(o["fps"]), "-pattern_type", "glob", "-i", os.path.join(klasor, "f_*.png"),
       "-vf", ",".join(vf), "-c:v", "libx264", "-crf", "16", "-preset", "medium", cik)
    parcalar.append(cik)
open(os.path.join(K, "_m_liste.txt"), "w").write("".join(f"file '{p}'\n" for p in parcalar))
ff("-f", "concat", "-safe", "0", "-i", os.path.join(K, "_m_liste.txt"), "-c", "copy", os.path.join(K, "_m_sessiz.mp4"))
ff("-i", os.path.join(K, "_m_sessiz.mp4"), "-i", os.path.join(B, "ses_hizli.mp3"),
   "-vf", "ass=" + os.path.join(B, "altyazi_tam.ass"), "-c:v", "libx264", "-crf", "17", "-preset", "slow",
   "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
   os.path.join(B, "KozmosLab_AslindaNasilCalisir_01_DudukluTencere.mp4"))
print("HAZIR")
