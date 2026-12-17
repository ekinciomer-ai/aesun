"""ACE Music (audio.cpp, işlemci) — servis olmadan motoru doğrudan çalıştırır.
Kullanım: python3 uret.py <tarif.json> <cikis.wav> "<açıklama>" [--soz dosya] [--sure 30] [--seed 42]
Tarif: install.py'nin yazdığı MODELS/audio.cpp/<ad>.json (family, path, backend …).
"""
import argparse, base64, glob, json, os, subprocess, sys, tempfile, time, urllib.request

a = argparse.ArgumentParser()
a.add_argument("tarif"); a.add_argument("cikis"); a.add_argument("aciklama")
a.add_argument("--soz"); a.add_argument("--sure", type=float, default=30); a.add_argument("--seed", type=int, default=42)
a.add_argument("--port", type=int, default=8899)
x = a.parse_args()

ikili = sorted(glob.glob(os.path.expanduser("~/.local/share/acemusic/audiocpp/**/audiocpp_server"), recursive=True))
if not ikili: sys.exit("NOT: audiocpp_server bulunamadı")
ikili = ikili[-1]
tarif = json.load(open(x.tarif))
yol = tarif["path"] if os.path.isabs(tarif["path"]) else os.path.join(os.path.dirname(os.path.abspath(x.tarif)), tarif["path"])
giris = {k: tarif[k] for k in ("family", "mode", "session_options") if k in tarif}
giris.update(path=yol, id="output", task="gen")
spec = os.path.join(os.path.dirname(ikili), "model_specs", giris["family"] + ".json")
if os.path.isfile(spec): giris["model_spec_override"] = spec
tmp = tempfile.mkdtemp()
cfg = os.path.join(tmp, "server.json")
json.dump(dict(host="127.0.0.1", port=x.port, backend=tarif.get("backend", "cpu"), threads=os.cpu_count() or 4, lazy_load=False, models=[giris]), open(cfg, "w"))
log = open(os.path.join(os.path.dirname(os.path.abspath(x.cikis)) or ".", "motor_" + os.path.basename(x.cikis) + ".log"), "w")
p = subprocess.Popen([ikili, "--config", cfg, "--no-ui"], cwd=tmp, stdout=log, stderr=log, stdin=subprocess.DEVNULL)
URL = f"http://127.0.0.1:{x.port}"
def istek(yol, govde=None, sure=7200):
    req = urllib.request.Request(URL + yol, data=json.dumps(govde).encode() if govde else None, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=sure) as r: return json.loads(r.read())
bas = time.time(); params = None
while time.time() - bas < 900 and p.poll() is None:
    try:
        params = {f["name"]: f for f in istek("/v1/models?include_params=true", sure=5)["data"][0]["params"]}; break
    except Exception: time.sleep(2)
if params is None: p.kill(); sys.exit(f"NOT: motor açılmadı (çıkış {p.poll()})")
print(f"NOT: motor hazır ({time.time()-bas:.0f} sn) · ayarlar: {', '.join(sorted(params))[:300]}", flush=True)
sec = {}
if "seed" in params: sec["seed"] = x.seed
if x.soz and "lyrics" in params: sec["lyrics"] = open(x.soz, encoding="utf-8").read()
for k in ("duration_sec", "duration", "audio_length", "seconds"):
    if k in params: sec[k] = x.sure; break
bas = time.time()
try:
    r = istek("/v1/tasks/run", {"model": "output", "request": {"text": x.aciklama, "options": sec}})
    open(x.cikis, "wb").write(base64.b64decode(r["audio"]))
    print(f"NOT: üretildi · {time.time()-bas:.0f} sn", flush=True)
finally:
    p.kill()
