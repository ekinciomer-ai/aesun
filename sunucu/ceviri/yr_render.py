#!/usr/bin/env python3
"""Yolu Seç Short'unu başka dile çevirir: üst/alt bantları yeniden kurar (Türkçe yazı kalkar),
yeni başlık/altyazı yazar, Türkçe sesi ayrılmış arka planla (demucs no_vocals) yeni seslendirmeyi karıştırır.
Kullanım: yr_render.py <ceviri.json> <dil> <kaynak.mp4> <arka_plan.wav|-> <tts_klasoru> <cikti.mp4>"""
import json, os, sys, subprocess, textwrap, tempfile
cj, dil, src, bg, ttsd, out = sys.argv[1:7]
d = json.load(open(cj, encoding="utf-8")); L = d["diller"][dil]
F = os.environ.get("YR_FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
tmp = tempfile.mkdtemp()
def tf(s, n):
    p = os.path.join(tmp, f"t{n}.txt"); open(p, "w", encoding="utf-8").write(s); return p
def dur(p):
    return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip() or 0)
dt = lambda p, size, color, y, extra="": (f"drawtext=fontfile={F}:textfile={p}:fontsize={size}:fontcolor={color}:x=(w-text_w)/2:y={y}"
                                          f":line_spacing=12:text_align=C:borderw=3:bordercolor=black@0.55:shadowx=0:shadowy=3:shadowcolor=black@0.6{extra}")
v = ("[0:v]split=2[a][b];[a]crop=1080:940:0:412[m];"
     "[b]crop=1080:940:0:412,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=28:2,eq=brightness=-0.30:saturation=0.8[bgv];"
     "[bgv][m]overlay=0:412,drawbox=x=0:y=409:w=iw:h=3:color=0xC9A227@0.9:t=fill,drawbox=x=0:y=1352:w=iw:h=3:color=0xC9A227@0.9:t=fill")
v += "," + dt(tf(L["baslik"], "b"), 50, "white", 222)
v += "," + dt(tf(L["alt"], "a"), 27, "0xF2C14E", 292)
ps = L["parcalar"]
for i, p in enumerate(ps):
    son = ps[i+1]["bas"] if i+1 < len(ps) else d["sure"]
    son = max(p["son"], min(son, p["son"] + 1.2))
    txt = "\n".join(textwrap.wrap(p["metin"], 34))
    v += "," + dt(tf(txt, f"s{i}"), 44, "white", "1530-text_h/2", f":enable='between(t,{p['bas']:.2f},{son:.2f})'")
v += "[vo]"
# ses
ins = ["-i", src]; a_parts = []; idx = 1
if bg != "-":
    ins += ["-i", bg]; a_parts.append(f"[{idx}:a]volume=0.9[bga]"); mix = ["[bga]"]; idx += 1
else:
    mix = []
for i, p in enumerate(ps):
    mp = os.path.join(ttsd, f"S{i+1:02d}.mp3")
    if not os.path.exists(mp): continue
    sl = (ps[i+1]["bas"] if i+1 < len(ps) else d["sure"]) - p["bas"] + 0.15
    du = dur(mp); tempo = min(1.25, max(1.0, du / max(sl, 0.5)))
    ins += ["-i", mp]
    a_parts.append(f"[{idx}:a]aresample=48000,atempo={tempo:.3f},adelay={int(p['bas']*1000)}|{int(p['bas']*1000)},volume=1.6[n{i}]"); mix.append(f"[n{i}]"); idx += 1
if mix:
    a = ";".join(a_parts) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,alimiter=limit=0.95[ao]"
    amap = ["-map", "[ao]"]
else:
    a = None; amap = ["-map", "0:a?"]
fc = v + (";" + a if a else "")
cmd = ["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map","[vo]",*amap,"-t",str(d["sure"]),
       "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",out]
subprocess.run(cmd, check=True)
print("NOT:", os.path.basename(out), "hazır")
