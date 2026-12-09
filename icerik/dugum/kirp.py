import subprocess, numpy as np, wave, json, sys
# kirp.py <kaynak_onek> <hedef_onek> <adet> <ns> <dur.json>
src, dst, n, ns, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
L=[]
for i in range(n):
    raw=subprocess.check_output(["ffmpeg","-v","error","-i",f"{src}{i:02d}.mp3","-ar","44100","-ac","2","-f","s16le","-"])
    a=np.frombuffer(raw,np.int16).reshape(-1,2).astype(np.float32)
    env=np.abs(a).max(1); thr=env.max()*0.02; idx=np.where(env>thr)[0]
    b=a[max(0,idx[0]-1500):min(len(a),idx[-1]+3000)].astype(np.int16)
    with wave.open(f"{dst}{i:02d}.wav","wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(44100); w.writeframes(b.tobytes())
    L.append(len(b)/44100)
mins=[2.0]+[2.8]*ns+[1.8,2.4]+[2.4]*(n-ns-3)
D=[round(max(m,l+0.45),2) for l,m in zip(L,mins)]; D[-1]=round(D[-1]+0.8,2)
json.dump(D,open(out,"w")); print([round(x,2) for x in L], D, round(sum(D),1))
