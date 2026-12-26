"""Bölümleri sırayla üretir: python3 uret.py ÇIKTI_KLASÖRÜ 2 3 4 … (ses satırları dugum/ses_cikti'da hazır olmalı)"""
import sys, os, re, subprocess
import ses
from metinler import M
D = os.path.dirname(os.path.abspath(__file__))


def olc(p):
    e = subprocess.run(["ffmpeg", "-i", p, "-vn", "-af", "ebur128=peak=true:framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    return re.findall(r"Duration: ([\d:.]+)", e)[0], re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1], re.findall(r"Peak:\s+(-?[\d.]+)", e)[-1]


if __name__ == "__main__":
    kl = sys.argv[1]; os.makedirs(kl, exist_ok=True)
    for no in map(int, sys.argv[2:]):
        ses.zaman(no, M[no][1]); p = f"{kl}/bolum{no:02d}.mp4"
        subprocess.run([sys.executable, f"{D}/bolum{no:02d}.py", "tam", p], check=True, cwd=D); print(no, *olc(p), flush=True)
