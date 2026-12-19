# kes.py in.mp3 in.json out.mp3 out.json a1:b1 [a2:b2..]  -> aralıkları sesten ve kelimelerden çıkarır
import sys,json,subprocess
mi,ji,mo,jo=sys.argv[1:5]; R=[tuple(map(float,x.split(':'))) for x in sys.argv[5:]]
cond='+'.join(f'between(t,{a},{b})' for a,b in R)
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',mi,'-af',f"aselect='not({cond})',asetpts=N/SR/TB",'-ar','44100',mo],check=True)
def sh(t): return t-sum(min(b,t)-a for a,b in R if t>a)
W=[dict(x,b=round(sh(x['b']),3),s=round(sh(x['s']),3)) for x in json.load(open(ji)) if not any(a<=x['b']<b for a,b in R)]
json.dump(W,open(jo,'w'),ensure_ascii=False)
