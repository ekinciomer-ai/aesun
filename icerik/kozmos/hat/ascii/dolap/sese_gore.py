# Seslendirme mp3'ünü uzun sessizliklerden sahne parçalarına böler; sahne sürelerini ve ses yerleşimini yazar.
import sys, subprocess, re, json
mp3, n = sys.argv[1], int(sys.argv[2])
pad_on, pad_son = 0.4, 0.7
out = subprocess.run(['ffmpeg', '-i', mp3, '-af', 'silencedetect=noise=-38dB:d=0.75', '-f', 'null', '-'], capture_output=True, text=True).stderr
dur = float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', out).groups()[2]) + 60*int(re.search(r'Duration: (\d+):(\d+)', out).group(2))
sil = [(float(a), float(b)) for a, b in zip(re.findall(r'silence_start: ([\d.]+)', out), re.findall(r'silence_end: ([\d.]+)', out))]
sil = [s for s in sil if s[0] > 0.3 and s[1] < dur - 0.2]
# en uzun n-1 sessizliği sınır al
cuts = sorted(sorted(sil, key=lambda s: -(s[1]-s[0]))[:n-1])
bounds = [0.0] + [(a+b)/2 for a, b in cuts] + [dur]
parts = []
for i in range(n):
    a, b = bounds[i], bounds[i+1]
    # parçanın gerçek ses başlangıç/bitişi
    s0 = cuts[i-1][1] if i > 0 else 0.0
    s1 = cuts[i][0] if i < n-1 else dur
    parts.append({'kaynak_bas': round(s0, 3), 'kaynak_son': round(s1, 3), 'sure': round(s1 - s0, 3)})
sureler = [round(p['sure'] + pad_on + pad_son, 2) for p in parts]
print(json.dumps({'toplam_ses': dur, 'parcalar': parts, 'sureler': sureler}, ensure_ascii=False))
