# Birleşik film: segment ses klasörlerini ve metinlerini kurar, parcalar.py ile her segmentin voice/ dosyalarını üretir.
import json, os, glob, shutil, subprocess, sys
R='/root/tampon/yumurta-stili/stories'; F='/home/claude/film'; A='/home/claude/film/vox'  # aesun sunucu/vox_kuyruk/cikti/*_pftr_pXX.mp3 kopyaları
PAR='/home/claude/aesun/video/pumpkin2/motor/parcalar.py'
def vox(k):
    fs=sorted(glob.glob(f'{A}/*_pftr_p{k:02d}.mp3')); assert fs, k; return fs[-1]
def sil(p, d): subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'anullsrc=r=48000:cl=mono','-t',str(d),p],check=True)
L=json.load(open(f'{F}/film_metin.json'))['parcalar']; TXT={int(a[1:]):(b,g) for a,b,g in L}
SEG={
 'A':('pumpkin-pasaport',[('P01',None,4.0)]+[(f'P{i:02d}',i,None) for i in range(2,12)]+[('P12',None,3.0)]),
 'B':('pumpkin-ninja',[('P01',None,4.5),('P02',12,None)]+[(f'P{i:02d}',i+10,None) for i in range(3,11)]+[('P11',None,3.0),('P12',None,2.5)]),
 'C':('pumpkin-cati',[(f'P{i:02d}',i+20,None) for i in range(1,11)]),
 'H':('pumpkin-kanca',[('P01',1,None)]),
}
for seg in sys.argv[1:] or SEG:
    story, parts = SEG[seg]; d=f'{F}/ses_{seg}'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    met=[]
    for ad, fk, dummy in parts:
        p=f'{d}/{seg}__{ad}.mp3'
        if fk is None: sil(p,dummy); met.append([ad,'…',0])
        else:
            src = f'/root/p5vox/PUMPKIN5V_TR__P{fk-10:02d}.mp3' if 13<=fk<=20 else vox(fk)
            shutil.copy(src,p); met.append([ad,TXT[fk][0],TXT[fk][1]])
    json.dump({'parcalar':met},open(f'{d}/metin.json','w'),ensure_ascii=False)
    os.makedirs(f'{R}/{story}',exist_ok=True)
    subprocess.run(['python3','-I',PAR,d,seg,f'{d}/metin.json',f'{R}/{story}'],check=True)
