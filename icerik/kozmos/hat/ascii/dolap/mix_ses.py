# müzik + bölünmüş seslendirme -> tek ses dosyası
import sys, json, subprocess
muzik, ses, bilgi, starts, cikti = sys.argv[1:6]
B = json.load(open(bilgi)); ST = [float(v) for v in starts.split(',')]
f = []; labs = []
for i, p in enumerate(B['parcalar']):
    d = int((ST[i] + 0.4) * 1000)
    f.append(f"[1:a]atrim={p['kaynak_bas']}:{p['kaynak_son']},asetpts=PTS-STARTPTS,adelay={d}|{d}[v{i}]")
    labs.append(f"[v{i}]")
f.append(f"{''.join(labs)}amix=inputs={len(labs)}:normalize=0,volume=1.0[vo]")
f.append("[0:a]volume=0.5[mu]")
f.append("[mu][vo]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[out]")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', muzik, '-i', ses, '-filter_complex', ';'.join(f),
                '-map', '[out]', '-ar', '44100', '-ac', '2', cikti], check=True)
print('ok', cikti)
