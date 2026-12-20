"""Dogalgaz kokusu: kurgu.json'daki her sahneyi Blender ile PNG dizisi olarak render eder.
Kullanim:  python cek.py <blender_yolu> [ornek=64] [adim=1]
Ciktilar:  kareler/<sahne_kodu>/f_####.png  (yarim kalirsa tekrar calistir: biten kareler atlanir)"""
import json, os, subprocess, sys, math
BURADA = os.path.dirname(os.path.abspath(__file__))
blender = sys.argv[1] if len(sys.argv) > 1 else "blender"
ornek = sys.argv[2] if len(sys.argv) > 2 else "64"
ADIM0 = sys.argv[3] if len(sys.argv) > 3 else "1"
kurgu = json.load(open(os.path.join(BURADA, os.environ.get("KZ_KURGU", "kurgu.json")), encoding="utf-8"))
for sh in kurgu["sahneler"]:
    adim = sh.get("adim", ADIM0)
    klasor = os.path.join(BURADA, "kareler", sh["kod"]); os.makedirs(klasor, exist_ok=True)
    toplam = math.ceil(sh.get("render_sure", sh["sure"]) * 24) + 6
    eksik = [f for f in range(1, toplam + 1, int(adim)) if not os.path.exists(os.path.join(klasor, f"f_{f:04d}.png"))]
    if not eksik:
        print("tamam:", sh["kod"]); continue
    env = dict(os.environ, KZ_ANIM=f"{eksik[0]},{toplam}", KZ_ADIM=adim, KZ_TOPLAM=str(toplam),
               KZ_KAM_SON=sh["kam_son"], KZ_HEDEF=sh["hedef"])
    if sh.get("kam_bas"): env["KZ_KAM_BAS"] = sh["kam_bas"]
    env.update(sh.get("env", {}))
    if sh.get("hedef_bas"): env["KZ_HEDEF_BAS"] = sh["hedef_bas"]
    print(">>", sh["kod"], sh["kare"], toplam, "kare", flush=True)
    subprocess.run([blender, "-b", "--factory-startup", "-P", os.path.join(BURADA, "sahne.py"), "--",
                    sh["kare"], os.path.join(klasor, "f_"), sh.get("olcek", "1.0"), ornek], env=env, check=True)
print("HEPSI BITTI")
