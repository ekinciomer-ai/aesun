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
# zamanlama: her cümle planlanan anda ya da öncekinin bitiminden sonra başlar (üst üste binmez)
zam = []; bitis = 0.0
for i, p in enumerate(ps):
    mp = os.path.join(ttsd, f"S{i+1:02d}.mp3")
    du = dur(mp) if os.path.exists(mp) else (p["son"] - p["bas"])
    hedef = (ps[i+1]["bas"] if i+1 < len(ps) else d["sure"]) - p["bas"]
    tempo = min(1.12, max(1.0, du / max(hedef, 0.5)))
    bas = max(p["bas"], bitis + 0.15 if i else p["bas"])
    son = bas + du / tempo
    zam.append((bas, son, tempo, mp)); bitis = son
SURE = max(d["sure"], bitis + 0.6)
EK = SURE - d["sure"]
for i, p in enumerate(ps):
    bas, son = zam[i][0], zam[i][1]
    ileri = zam[i+1][0] if i+1 < len(ps) else SURE
    son = min(ileri, son + 0.5)
    txt = "\n".join(textwrap.wrap(p["metin"], 34))
    v += "," + dt(tf(txt, f"s{i}"), 44, "white", "1530-text_h/2", f":enable='between(t,{bas:.2f},{son:.2f})'")
v = v.replace("[0:v]split=2", f"[0:v]tpad=stop_mode=clone:stop_duration={EK:.2f},split=2", 1)
v += "[vo]"
# ses
ins = ["-i", src]; a_parts = []; idx = 1
if bg != "-":
    ins += ["-i", bg]; a_parts.append(f"[{idx}:a]aresample=48000,apad=pad_dur={EK+1:.2f},volume=0.9[bga]"); mix = ["[bga]"]; idx += 1
else:
    mix = []
for i, (bas, son, tempo, mp) in enumerate(zam):
    if not os.path.exists(mp): continue
    ins += ["-i", mp]; ms = int(bas*1000)
    a_parts.append(f"[{idx}:a]aresample=48000,atempo={tempo:.3f},adelay={ms}|{ms},volume=1.6[n{i}]"); mix.append(f"[n{i}]"); idx += 1
if mix:
    a = ";".join(a_parts) + ";" + "".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first,alimiter=limit=0.95[ao]"
    amap = ["-map", "[ao]"]
else:
    a = None; amap = ["-map", "0:a?"]
fc = v + (";" + a if a else "")
cmd = ["ffmpeg","-v","error","-y",*ins,"-filter_complex",fc,"-map","[vo]",*amap,"-t",f"{SURE:.2f}",
       "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",out]
subprocess.run(cmd, check=True)
print("NOT:", os.path.basename(out), "hazır")
