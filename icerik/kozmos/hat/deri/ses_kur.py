"""Her cümlenin 2 okumasından whisper puanı en yüksek olanı seçer, sesi kurar, zaman.json yazar.
python3 ses_kur.py <cumleler.json> <klip_dir k00.wav..> <kelimeler_dir KZDR_TR_00.json..> <cikti_dir> [tempo]"""
import json, re, sys, subprocess, difflib, os
C=json.load(open(sys.argv[1])); KD, WD, OUT = sys.argv[2:5]; tempo=float(sys.argv[5]) if len(sys.argv)>5 else 1.1
os.makedirs(OUT, exist_ok=True); SR=24000; LEAD=0.5
PAR={1,6,8,10,13,14,16}
def norm(s): s=s.replace('İ','i').replace('I','ı').lower(); return re.sub(r"[^a-zçğıöşüâ ]"," ",s).split()
def hece(w): return max(1,len(re.findall(r"[aeıioöuüâAEIİOÖUÜ]",w)))
secim={}; rapor=[]
for ci,(_,metin) in enumerate(C):
    best=None
    for k in (2*ci, 2*ci+1):
        W=json.load(open(f"{WD}/KZDR_TR_{k:02d}.json"))
        hyp=norm(" ".join(w["k"] for w in W)); ref=norm(metin)
        sc=difflib.SequenceMatcher(None,ref,hyp).ratio()
        if best is None or sc>best[0]+0.02: best=(sc,k,W)
    secim[ci]=best; rapor.append((ci,best[1],round(best[0],2)," ".join(w["k"] for w in best[2])))
for r in rapor: print(r)
parca=[]; t=0.0; Z={"cumle":[],"kelime":[]}
for ci,(_,metin) in enumerate(C):
    sc,k,W=secim[ci]; a=max(0,W[0]["b"]-0.08) if W else 0; b=W[-1]["s"]+0.18 if W else None
    klip=f"{OUT}/c{ci:02d}.wav"
    cmd=["ffmpeg","-v","error","-y","-i",f"{KD}/k{k:02d}.wav","-ss",f"{a:.2f}"]+(["-to",f"{b:.2f}"] if b else [])+["-af","afade=t=in:d=0.02,areverse,afade=t=in:d=0.06,areverse","-ar",str(SR),"-ac","1",klip]
    subprocess.run(cmd,check=True)
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",klip],capture_output=True,text=True).stdout)
    ws=metin.split(); top=sum(hece(w) for w in ws); x=0
    for w in ws:
        dx=d*hece(w)/top; Z["kelime"].append({"w":w,"a":round(LEAD+(t+x)/tempo,3),"b":round(LEAD+(t+x+dx)/tempo,3),"c":ci}); x+=dx
    Z["cumle"].append({"a":round(LEAD+t/tempo,3),"b":round(LEAD+(t+d)/tempo,3)})
    parca.append(klip); t+=d
    if ci<len(C)-1:
        g=0.3+(0.4 if ci in PAR else 0); s=f"{OUT}/s{ci:02d}.wav"
        subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i",f"anullsrc=r={SR}:cl=mono","-t",f"{g:.2f}",s],check=True); parca.append(s); t+=g
open(f"{OUT}/liste.txt","w").write("".join(f"file '{p}'\n" for p in parca))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{OUT}/liste.txt","-af",f"atempo={tempo},adelay={int(LEAD*1000)}:all=1,apad=pad_dur=2.5","-ar","48000","-ac","1",f"{OUT}/ses.wav"],check=True)
json.dump(Z,open(f"{OUT}/zaman.json","w"),ensure_ascii=False)
print("bitis",Z["cumle"][-1]["b"])
