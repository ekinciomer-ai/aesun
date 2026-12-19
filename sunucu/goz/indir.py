"""İmaj kurulurken model ağırlıklarını indirir ve lisanslarını denetler (yalnız izinli lisanslar)."""
import os
import shutil
import sys

from huggingface_hub import HfApi, snapshot_download

MODELLER = {
    "owlv2": "google/owlv2-base-patch16-ensemble",
    "rtdetr": "PekingU/rtdetr_r18vd_coco_o365",
    "clipseg": "CIDAS/clipseg-rd64-refined",
}
IZINLI = {"apache-2.0", "mit", "bsd-3-clause", "bsd-2-clause"}
hedef = sys.argv[1] if len(sys.argv) > 1 else "/modeller"
api = HfApi()
for ad, depo in MODELLER.items():
    bilgi = api.model_info(depo)
    lisans = (getattr(bilgi.card_data, "license", None) or "").lower() if bilgi.card_data else ""
    if lisans not in IZINLI:
        # kart lisans yazmıyorsa etiketlerden bak
        etiket = [t.split(":", 1)[1] for t in (bilgi.tags or []) if t.startswith("license:")]
        lisans = (etiket[0] if etiket else lisans).lower()
    print(f"model {ad}: {depo} lisans={lisans or 'yok'}", flush=True)
    if lisans not in IZINLI:
        sys.exit(f"HATA: {depo} lisansı izinli listede değil ({lisans})")
    yol = os.path.join(hedef, ad)
    snapshot_download(depo, local_dir=yol, ignore_patterns=["*.msgpack", "*.h5", "*.onnx", "*.ot", "flax_*", "tf_*", "*.md", ".gitattributes"])
    if os.path.exists(os.path.join(yol, "model.safetensors")):
        for f in os.listdir(yol):
            if f.endswith(".bin"):
                os.remove(os.path.join(yol, f))
    shutil.rmtree(os.path.join(yol, ".cache"), ignore_errors=True)
    boyut = sum(os.path.getsize(os.path.join(k, f)) for k, _, fs in os.walk(yol) for f in fs)
    print(f"  {boyut / 1e6:.0f} MB", flush=True)
