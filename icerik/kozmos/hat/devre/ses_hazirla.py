# Ham seslendirmeyi bölümlere ayırır, uzun sessizlikleri kısaltır, 1.2x hızlandırır, bölümleri 0,7 sn arayla birleştirir.
# kullanım: python3 ses_hazirla.py ham.mp3 cikti.wav kesim1,kesim2,...   (kesimler: ham dosyada bölüm aralarındaki sessizliğin ortası, sn)
import sys, subprocess, json, wave
ham, out, kes = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')]
sinir=[0]+kes+[None]; parts=[]; durs=[]
for i in range(len(sinir)-1):
    p=f'/tmp/parca{i}.wav'; a=sinir[i]; b=sinir[i+1]
    cmd=['ffmpeg','-loglevel','error','-y','-ss',str(a)]+(['-t',str(b-a)] if b else [])+['-i',ham,'-af',
      'silenceremove=start_periods=1:start_threshold=-40dB:stop_periods=-1:stop_duration=0.45:stop_threshold=-40dB:stop_silence=0.4,atempo=1.2,aresample=44100','-ac','1',p]
    subprocess.run(cmd,check=True); parts.append(p)
    durs.append(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout))
GAP=0.7
lst=open('/tmp/parca.txt','w')
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t',str(GAP),'/tmp/bosluk.wav'],check=True)
for i,p in enumerate(parts):
    lst.write(f"file '{p}'\n");
    if i<len(parts)-1: lst.write("file '/tmp/bosluk.wav'\n")
lst.close()
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','/tmp/parca.txt','-c','pcm_s16le',out],check=True)
t=0; starts=[]
for d in durs: starts.append(round(t,3)); t+=d+GAP
print(json.dumps({'starts':starts,'durs':[round(d,2) for d in durs],'toplam':round(t-GAP,2)}))
