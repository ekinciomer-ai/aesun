"""parca.py <i> <N> : kurgu.json sahnelerinin karelerini N makineye böler (i. pay), kareler/<kod>/f_####.png yazar"""
import json, math, os, subprocess, sys
i, N = int(sys.argv[1]), int(sys.argv[2])
for si, sh in enumerate(json.load(open("kurgu.json"))["sahneler"]):
    adim = int(sh["adim"]); toplam = math.ceil(sh["render_sure"]*24)+6
    bas = 1+((i+si*5) % N)*adim          # sahne başına kaydır: yük dengeli olsun
    if bas > toplam: continue
    k = f"kareler/{sh['kod']}"; os.makedirs(k, exist_ok=True)
    env = dict(os.environ, KZ_ANIM=f"{bas},{toplam}", KZ_ADIM=str(adim*N), KZ_TOPLAM=str(toplam), KZ_KAM_BAS=sh["kam_bas"], KZ_KAM_SON=sh["kam_son"], KZ_HEDEF=sh["hedef"], KZ_HEDEF_BAS=sh["hedef_bas"])
    r = subprocess.run([sys.executable, "sahne.py", "--", sh["kare"], os.path.abspath(k)+"/f_", sh["olcek"], "8"], env=env, stdout=subprocess.DEVNULL)
    print(sh["kod"], len(os.listdir(k)), r.returncode, flush=True)
    if r.returncode: sys.exit(1)
