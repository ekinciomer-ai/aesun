"""Seslendirme mp3'lerinden: anlatım wav'ları, dur.json, miks (ses.m4a) ve teardown sesi.
python3 ses_hazirla.py <baraj> <iş klasörü>"""
import sys, os, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icerik as I
KOK = os.path.dirname(os.path.abspath(__file__)); BAR = os.path.join(KOK, '..'); CIK = os.path.join(KOK, '..', '..', 'dugum', 'ses_cikti')
b, IS = sys.argv[1], sys.argv[2]; os.makedirs(f'{IS}/vo', exist_ok=True)
KOD = I.KOD[b]
def sure(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
AF = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo=1.08,loudnorm=I=-16:TP=-1.5"
dur = []
for i, ad in enumerate(I.AD):
    src = f'{CIK}/NY_DUNYA_{KOD}__{ad}.mp3'
    if os.path.exists(f'{CIK}/NY_DUNYA_FIX__{KOD}_{ad}.mp3'): src = f'{CIK}/NY_DUNYA_FIX__{KOD}_{ad}.mp3'
    out = f'{IS}/vo/v{i:02d}.wav'
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', src, '-af', AF, '-ar', '44100', '-ac', '1', out], check=True)
    dur.append(round(sure(out) + .45, 2))
json.dump(dur, open(f'{BAR}/{b}/dur.json', 'w'))
env = dict(os.environ, BARAJ_HARITA='3', BARAJ_TURBIN=str(I.B[b]['turbin']))
subprocess.run(['python3', f'{BAR}/ses.py', f'{BAR}/{b}/dur.json', f'{IS}/vo/v', f'{IS}/mix.wav'], check=True, env=env)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{IS}/mix.wav', '-c:a', 'aac', '-b:a', '192k', f'{BAR}/{b}/ses.m4a'], check=True)
# teardown anlatımı
td = f'{CIK}/NY_DUNYA_TD__{b.upper()}_TD.mp3'
if os.path.exists(td):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', td, '-af', AF, '-ar', '44100', '-ac', '1', f'{IS}/vo_td.wav'], check=True)
print(json.dumps({'baraj': b, 'dur': dur, 'toplam': round(sum(dur), 2)}))
