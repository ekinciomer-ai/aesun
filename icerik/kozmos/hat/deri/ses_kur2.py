"""v2: cümle başına aday okumalar (eski + yeni), whisper puanı en yüksek olan seçilir.
Kesik olmasın diye uçlar whisper'a göre geniş kesilir, sonra sessizlik eşiğiyle kırpılır; cümle içi uzun duraklar kısaltılır.
python3 ses_kur2.py <plan.json> <cikti_dir> [tempo]
plan.json: [{"metin":..., "aday":[[wav, kelime_json], ...]}, ...]"""
import json, re, sys, subprocess, difflib, os
P=json.load(open(sys.argv[1])); OUT=sys.argv[2]; tempo=float(sys.argv[3]) if len(sys.argv)>3 else 1.08
os.makedirs(OUT,exist_ok=True); SR=24000; LEAD=0.45
BOLUM={2,5,7,9,11,14,15,18,20}
def norm(s): s=s.replace('İ','i').replace('I','ı').lower(); return re.sub(r"[^a-zçğıöşüâ0-9 ]"," ",s).split()
def hece(w): return max(1,len(re.findall(r"[aeıioöuüâAEIİOÖUÜ]",w)))
def sure(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
parca=[]; t=0.0; Z={"cumle":[],"kelime":[]}
for ci,c in enumerate(P):
    best=None
    for wav,kj in c["aday"]:
        W=json.load(open(kj)); sc=difflib.SequenceMatcher(None,norm(c["metin"]),norm(" ".join(w["k"] for w in W))).ratio()
        if best is None or sc>best[0]+0.02: best=(sc,wav,W)
    sc,wav,W=best; print(ci,round(sc,2),os.path.basename(wav)," ".join(w["k"] for w in W))
    a=max(0,W[0]["b"]-0.15); b=min(sure(wav),W[-1]["s"]+0.35)
    klip=f"{OUT}/c{ci:02d}.wav"
    af=("silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.03,"
        "areverse,silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.06,areverse,"
        "silenceremove=stop_periods=-1:stop_duration=0.32:stop_threshold=-44dB:stop_silence=0.2,"
        "afade=t=in:d=0.015,areverse,afade=t=in:d=0.04,areverse")
    subprocess.run(["ffmpeg","-v","error","-y","-i",wav,"-ss",f"{a:.2f}","-to",f"{b:.2f}","-af",af,"-ar",str(SR),"-ac","1",klip],check=True)
    if ci>0:
        g=0.45 if ci in BOLUM else 0.2; s=f"{OUT}/s{ci:02d}.wav"
        subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i",f"anullsrc=r={SR}:cl=mono","-t",f"{g:.2f}",s],check=True); parca.append(s); t+=g
    d=sure(klip); ws=c["metin"].split(); top=sum(hece(w) for w in ws); x=0
    for w in ws:
        dx=d*hece(w)/top; Z["kelime"].append({"w":w,"a":round(LEAD+(t+x)/tempo,3),"b":round(LEAD+(t+x+dx)/tempo,3),"c":ci}); x+=dx
    Z["cumle"].append({"a":round(LEAD+t/tempo,3),"b":round(LEAD+(t+d)/tempo,3)}); parca.append(klip); t+=d
open(f"{OUT}/liste.txt","w").write("".join(f"file '{p}'\n" for p in parca))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{OUT}/liste.txt","-af",f"atempo={tempo},adelay={int(LEAD*1000)}:all=1,apad=pad_dur=3","-ar","48000","-ac","1",f"{OUT}/ses.wav"],check=True)
json.dump(Z,open(f"{OUT}/zaman.json","w"),ensure_ascii=False); print("bitis",Z["cumle"][-1]["b"])
