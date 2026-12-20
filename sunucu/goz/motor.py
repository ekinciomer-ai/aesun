"""AE Göz · görüntü işleme motoru (CPU, ücretsiz, lisansı serbest modeller).

Modeller (ağırlıklar imaja gömülü, çalışırken internet gerekmez):
  OWLv2  google/owlv2-base-patch16-ensemble   Apache-2.0  yazıyla istenen her nesneyi bulur
  RT-DETR PekingU/rtdetr_r18vd_coco_o365      Apache-2.0  videoda araç/insan/hayvan için hızlı motor
  CLIPSeg CIDAS/clipseg-rd64-refined          Apache-2.0  bulut, gökyüzü, yeşil alan gibi bölgeleri boyar
  supervision (Roboflow)                       MIT         takip (ByteTrack) ve çizgiden geçen sayımı
Bitki takibi ayrıca model gerektirmeyen yeşillik (ExG) ölçümü kullanır.

GOZ_SAHTE=1 iken modeller yüklenmez; sahte sonuçlarla akış denenir.
"""
import json
import math
import os
import subprocess
import threading
import time

import cv2
import numpy as np
import supervision as sv
from PIL import Image, ImageDraw, ImageFont, ImageOps

from sozluk import ascii_tr

SAHTE = os.environ.get("GOZ_SAHTE") == "1"
MODEL_KOK = os.environ.get("GOZ_MODEL", "/modeller")
IS_PARCACIGI = int(os.environ.get("GOZ_CEKIRDEK", "4"))
FONT_YOL = os.environ.get("GOZ_FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")

ESIK = {  # hassasiyet -> eşik (düşük eşik = daha çok bulur, daha çok yanlış da olabilir)
    "owl": {"dusuk": 0.25, "orta": 0.15, "yuksek": 0.10},   # mutlak alt sınır
    "owl_oran": {"dusuk": 0.60, "orta": 0.45, "yuksek": 0.30},  # aynı türün en emin bulgusuna oranla alt sınır
    "detr": {"dusuk": 0.55, "orta": 0.40, "yuksek": 0.28},
    "seg": {"dusuk": 0.50, "orta": 0.40, "yuksek": 0.30},
}

RENKLER = [(255, 64, 64), (0, 196, 255), (255, 182, 51), (76, 251, 18), (205, 58, 255),
           (255, 118, 51), (0, 214, 193), (255, 57, 201)]  # RGB

_kilit = threading.Lock()
_M = {}


# ---------------------------------------------------------------- modeller
def _torch():
    import torch
    torch.set_num_threads(IS_PARCACIGI)
    return torch


def _yukle(ad):
    with _kilit:
        if ad in _M:
            return _M[ad]
        if SAHTE:
            _M[ad] = None
            return None
        _torch()
        if ad == "owl":
            from transformers import Owlv2ForObjectDetection, Owlv2Processor
            yol = f"{MODEL_KOK}/owlv2"
            _M[ad] = (Owlv2Processor.from_pretrained(yol), Owlv2ForObjectDetection.from_pretrained(yol).eval())
        elif ad == "detr":
            from transformers import RTDetrForObjectDetection, RTDetrImageProcessor
            yol = f"{MODEL_KOK}/rtdetr"
            _M[ad] = (RTDetrImageProcessor.from_pretrained(yol), RTDetrForObjectDetection.from_pretrained(yol).eval())
        elif ad == "seg":
            from transformers import CLIPSegForImageSegmentation, CLIPSegProcessor
            yol = f"{MODEL_KOK}/clipseg"
            _M[ad] = (CLIPSegProcessor.from_pretrained(yol), CLIPSegForImageSegmentation.from_pretrained(yol).eval())
        return _M[ad]


def _pil(bgr):
    return Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))


def _bos():
    return sv.Detections(xyxy=np.zeros((0, 4), np.float32), confidence=np.zeros(0, np.float32),
                         class_id=np.zeros(0, int))


def _sahte_kutular(bgr, n_sinif, n=12):
    h, w = bgr.shape[:2]
    rng = np.random.default_rng(int(bgr[::17, ::17].sum()) % 10000)
    xy = []
    for _ in range(n):
        x, y = rng.uniform(0, w * 0.9), rng.uniform(0, h * 0.9)
        s = rng.uniform(0.04, 0.12) * min(w, h)
        xy.append([x, y, min(w - 1, x + s), min(h - 1, y + s)])
    return sv.Detections(xyxy=np.array(xy, np.float32), confidence=rng.uniform(0.3, 0.9, n).astype(np.float32),
                         class_id=rng.integers(0, max(1, n_sinif), n))


def owl_bul(bgr, istemler, esik):
    """OWLv2: istemler listesindeki her şeyi bulur. class_id = istem sırası."""
    if not istemler:
        return _bos()
    if SAHTE:
        return _sahte_kutular(bgr, len(istemler))
    torch = _torch()
    proc, model = _yukle("owl")
    h, w = bgr.shape[:2]
    girdi = proc(text=[[f"a photo of a {i}" for i in istemler]], images=_pil(bgr), return_tensors="pt")
    with torch.no_grad():
        cikti = model(**girdi)
    s = max(h, w)  # OWLv2 görüntüyü kareye tamamlar; kutular bu kareye göredir
    r = proc.post_process_object_detection(outputs=cikti, threshold=esik, target_sizes=torch.tensor([[s, s]]))[0]
    if len(r["scores"]) == 0:
        return _bos()
    xy = r["boxes"].numpy().astype(np.float32)
    xy[:, [0, 2]] = xy[:, [0, 2]].clip(0, w - 1)
    xy[:, [1, 3]] = xy[:, [1, 3]].clip(0, h - 1)
    return sv.Detections(xyxy=xy, confidence=r["scores"].numpy().astype(np.float32),
                         class_id=r["labels"].numpy().astype(int))


def detr_bul(bgr, coco_hedef, esik):
    """RT-DETR (COCO sınıfları). coco_hedef: {'car': hedef_no, ...}."""
    if not coco_hedef:
        return _bos()
    if SAHTE:
        # sahte: kırmızı lekeleri nesne say (takip ve çizgi sayımını denemek için)
        m = ((bgr[..., 2] > 150) & (bgr[..., 1] < 80)).astype(np.uint8)
        n, _, st, _ = cv2.connectedComponentsWithStats(m, 8)
        xy = [[st[i, 0], st[i, 1], st[i, 0] + st[i, 2], st[i, 1] + st[i, 3]] for i in range(1, n) if st[i, 4] > 200]
        if not xy:
            return _bos()
        return sv.Detections(xyxy=np.array(xy, np.float32), confidence=np.full(len(xy), 0.9, np.float32),
                             class_id=np.zeros(len(xy), int))
    torch = _torch()
    proc, model = _yukle("detr")
    h, w = bgr.shape[:2]
    girdi = proc(images=_pil(bgr), return_tensors="pt")
    with torch.no_grad():
        cikti = model(**girdi)
    r = proc.post_process_object_detection(cikti, target_sizes=torch.tensor([[h, w]]), threshold=esik)[0]
    adlar = model.config.id2label
    xy, sk, cid = [], [], []
    for b, s, l in zip(r["boxes"].numpy(), r["scores"].numpy(), r["labels"].numpy()):
        ad = str(adlar.get(int(l), "")).lower()
        if ad in coco_hedef:
            xy.append(b); sk.append(s); cid.append(coco_hedef[ad])
    if not xy:
        return _bos()
    return sv.Detections(xyxy=np.array(xy, np.float32), confidence=np.array(sk, np.float32), class_id=np.array(cid, int))


def seg_olasilik(bgr, istem):
    """CLIPSeg: istenen bölgenin olasılık haritası (0-1, görüntü boyutunda)."""
    h, w = bgr.shape[:2]
    if SAHTE:
        hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
        return ((hsv[..., 2] > 170) & (hsv[..., 1] < 60)).astype(np.float32)
    torch = _torch()
    proc, model = _yukle("seg")
    girdi = proc(text=[istem], images=[_pil(bgr)], padding=True, return_tensors="pt")
    with torch.no_grad():
        try:
            lg = model(**girdi, interpolate_pos_encoding=True).logits
        except (TypeError, ValueError):
            girdi = proc(text=[istem], images=[_pil(bgr).resize((224, 224))], padding=True, return_tensors="pt",
                         size={"height": 224, "width": 224})
            lg = model(**girdi).logits
    p = torch.sigmoid(lg).reshape(-1, lg.shape[-2], lg.shape[-1])[0].numpy()
    return cv2.resize(p, (w, h), interpolation=cv2.INTER_LINEAR)


# ---------------------------------------------------------------- yardımcılar
def resim_oku(yol, en_buyuk=4000):
    im = ImageOps.exif_transpose(Image.open(yol)).convert("RGB")
    if max(im.size) > en_buyuk:
        im.thumbnail((en_buyuk, en_buyuk))
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)


def nms(d, iou=0.45):
    if len(d) == 0:
        return d
    return d.with_nms(threshold=iou, class_agnostic=True)


def buyukleri_at(d, h, w, oran=0.45):
    """Tek bir meyve/hayvan aranırken bütün ağacı ya da bütün kümeyi saran dev kutuları atar (tür başına)."""
    if len(d) <= 3:
        return d
    alan = (d.xyxy[:, 2] - d.xyxy[:, 0]) * (d.xyxy[:, 3] - d.xyxy[:, 1])
    keep = np.ones(len(d), bool)
    for c in np.unique(d.class_id):
        s = d.class_id == c
        if s.sum() <= 3:
            continue
        ort = np.median(alan[s])
        keep &= ~s | ((alan < oran * h * w) & (alan < 25 * max(ort, 1)))
    return d[keep]


def ayikla(d, hassasiyet, oranli=True):
    """Göreli eşik (her türün en emin bulgusuna göre), parça kutuları ve iç içe tekrarları temizler."""
    if len(d) == 0:
        return d
    keep = d.confidence >= ESIK["owl"][hassasiyet]
    if oranli:
        for c in np.unique(d.class_id):
            s = d.class_id == c
            keep &= ~s | (d.confidence >= ESIK["owl_oran"][hassasiyet] * d.confidence[s].max())
    d = d[keep]
    if len(d) < 2:
        return d
    xy = d.xyxy
    alan = (xy[:, 2] - xy[:, 0]) * (xy[:, 3] - xy[:, 1])
    n = len(d)
    # icinde[i, j]: j kutusu i'nin içinde ve ondan belirgin küçük (aynı tür)
    ix = np.clip(np.minimum(xy[:, None, 2], xy[None, :, 2]) - np.maximum(xy[:, None, 0], xy[None, :, 0]), 0, None)
    iy = np.clip(np.minimum(xy[:, None, 3], xy[None, :, 3]) - np.maximum(xy[:, None, 1], xy[None, :, 1]), 0, None)
    icinde = (ix * iy > 0.6 * alan[None, :]) & (alan[None, :] < 0.5 * alan[:, None]) & (d.class_id[:, None] == d.class_id[None, :])
    np.fill_diagonal(icinde, False)
    sayi = icinde.sum(1)
    tut = sayi < 3                      # içinde 3+ nesne olan kutu = küme/bitki/ağaç kutusu -> at
    for i in np.where(tut & (sayi > 0))[0]:
        tut &= ~icinde[i]               # içinde 1-2 küçük kutu varsa onlar aynı nesnenin parçasıdır -> at
    d, alan = d[tut], alan[tut]
    if len(d) >= 4:
        d = d[alan >= 0.08 * np.median(alan)]   # kesilmiş küçük parçalar
    return d


def _parcalar(h, w, detayli):
    if not detayli:
        return []
    n = 2 if max(h, w) < 1800 else 3
    tw, th = int(w / n * 1.25), int(h / n * 1.25)
    ax, ay = (w - tw) / max(1, n - 1), (h - th) / max(1, n - 1)
    return [(int(i * ax), int(j * ay), tw, th) for j in range(n) for i in range(n)]


def parcali_bul(bgr, istemler, esik, detayli, ilerleme=None, hassasiyet="orta", bul=None):
    """Küçük ve çok sayıda nesne için görüntüyü örtüşen parçalara bölüp ayrı ayrı tarar.
    bul: (bgr) -> Detections; verilmezse OWLv2 düşük eşikle kullanılır, sonra ayıklanır."""
    h, w = bgr.shape[:2]
    owl = bul is None
    if owl:
        bul = lambda x: owl_bul(x, istemler, 0.06)
    kutular = [bul(bgr)]
    pr = _parcalar(h, w, detayli)
    for say, (x0, y0, tw, th) in enumerate(pr, 1):
        p = bul(bgr[y0:y0 + th, x0:x0 + tw])
        if len(p):
            p.xyxy[:, [0, 2]] += x0
            p.xyxy[:, [1, 3]] += y0
            kutular.append(p)
        if ilerleme:
            ilerleme(10 + 75 * say / len(pr), f"Detaylı tarama {say}/{len(pr)}")
    d = sv.Detections.merge([k for k in kutular if len(k)]) if any(len(k) for k in kutular) else _bos()
    d = nms(d)
    if owl:
        d = ayikla(d, hassasiyet)
    else:
        d = ayikla(d, hassasiyet, oranli=False)
    return buyukleri_at(d, h, w)


def _font(boy):
    try:
        return ImageFont.truetype(FONT_YOL, boy)
    except OSError:
        return ImageFont.load_default()


def kutulari_ciz(bgr, d, adlar, numara=True):
    out = bgr.copy()
    h, w = out.shape[:2]
    kalin = max(2, round(min(h, w) / 400))
    olcek = max(0.4, min(h, w) / 1400)
    sayac = {}
    for k in range(len(d)):
        x0, y0, x1, y1 = d.xyxy[k].astype(int)
        c = int(d.class_id[k]) if d.class_id is not None else 0
        r, g, b = RENKLER[c % len(RENKLER)]
        cv2.rectangle(out, (x0, y0), (x1, y1), (b, g, r), kalin, cv2.LINE_AA)
        sayac[c] = sayac.get(c, 0) + 1
        if numara and len(d) <= 400:
            etiket = str(sayac[c])
            if d.tracker_id is not None and k < len(d.tracker_id) and d.tracker_id[k] is not None:
                etiket = f"#{int(d.tracker_id[k])}"
            (tw, th), _ = cv2.getTextSize(etiket, cv2.FONT_HERSHEY_SIMPLEX, olcek, 1)
            cv2.rectangle(out, (x0, max(0, y0 - th - 6)), (x0 + tw + 6, max(th + 6, y0)), (b, g, r), -1)
            cv2.putText(out, etiket, (x0 + 3, max(th + 2, y0 - 3)), cv2.FONT_HERSHEY_SIMPLEX, olcek, (255, 255, 255), 1, cv2.LINE_AA)
    return out


def bolge_ciz(bgr, maske, renk_rgb, parcalar=True):
    """Maskeyi yarı saydam boyar, sınırlarını çizer, ayrı parçaları numaralar."""
    out = bgr.copy()
    r, g, b = renk_rgb
    boya = np.zeros_like(out)
    boya[:] = (b, g, r)
    m3 = maske.astype(bool)
    out[m3] = cv2.addWeighted(out, 0.55, boya, 0.45, 0)[m3]
    kontur, _ = cv2.findContours(maske.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    kalin = max(2, round(min(out.shape[:2]) / 450))
    cv2.drawContours(out, kontur, -1, (b, g, r), kalin, cv2.LINE_AA)
    return out


def maske_temizle(m, en_kucuk_oran=0.0008):
    m = m.astype(np.uint8)
    k = max(3, (min(m.shape) // 200) | 1)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((k, k), np.uint8))
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((k, k), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    en_kucuk = en_kucuk_oran * m.size
    temiz = np.zeros_like(m)
    parca = 0
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] >= en_kucuk:
            temiz[lab == i] = 1
            parca += 1
    return temiz, parca


def bolge_maske(bgr, istem, hassasiyet):
    p = seg_olasilik(bgr, istem)
    m = p >= ESIK["seg"][hassasiyet]
    if istem == "cloud":
        gok = (p >= 0.25) | (seg_olasilik(bgr, "sky") >= 0.3)
        gok = cv2.dilate(gok.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
        if gok.mean() > 0.03:
            f = bgr.astype(np.float32)
            hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
            rb = (f[..., 2] + 1) / (f[..., 0] + 1)              # bulut beyaz/gri: kırmızı/mavi oranı yüksek
            renk = ((rb > 0.72) | (hsv[..., 1] < 45)) & (hsv[..., 2] > 90)
            m = (gok & renk) | m
    return maske_temizle(m)


def baslik_ciz(bgr, satirlar):
    """Görüntünün üstüne Türkçe karakterli özet bandı ekler."""
    im = _pil(bgr)
    w, h = im.size
    boy = max(16, int(w / 42))
    f = _font(boy)
    bant = int(boy * 1.6 * len(satirlar) + boy * 0.6)
    yeni = Image.new("RGB", (w, h + bant), (24, 27, 32))
    yeni.paste(im, (0, bant))
    dr = ImageDraw.Draw(yeni)
    for i, (metin, renk) in enumerate(satirlar):
        dr.text((int(boy * 0.6), int(boy * 0.4 + i * boy * 1.6)), metin, fill=renk, font=f)
    return cv2.cvtColor(np.asarray(yeni), cv2.COLOR_RGB2BGR)


def jpg_yaz(yol, bgr, kalite=88):
    cv2.imwrite(yol, bgr, [cv2.IMWRITE_JPEG_QUALITY, kalite])


# ---------------------------------------------------------------- fotoğraf
def foto_analiz(yol, hedefler, hassasiyet, detayli, cikti_klasor, ilerleme=lambda p, m: None):
    t0 = time.time()
    bgr = resim_oku(yol)
    h, w = bgr.shape[:2]
    nesne = [x for x in hedefler if x["tur"] == "nesne"]
    alan = [x for x in hedefler if x["tur"] == "alan"]
    sonuc = {"tur": "foto", "boyut": [w, h], "sayim": {}, "alanlar": {}, "uyarilar": [], "nesneler": []}
    cizim = bgr.copy()
    satirlar = []

    for k, a in enumerate(alan):
        ilerleme(5 + 20 * k / max(1, len(alan)), f"Bölge aranıyor: {a['ad']}")
        m, parca = bolge_maske(bgr, a["istem"], hassasiyet)
        yuzde = round(100.0 * m.mean(), 1)
        renk = RENKLER[(len(nesne) + k) % len(RENKLER)]
        cizim = bolge_ciz(cizim, m, renk)
        sonuc["alanlar"][a["ad"]] = {"yuzde": yuzde, "parca": parca}
        satirlar.append((f"{a['ad']}: görüntünün %{yuzde} kadarı · {parca} ayrı parça", renk))

    if nesne:
        ilerleme(30, "Nesneler aranıyor")
        coco_hedef = {c: k for k, x in enumerate(nesne) if x["coco"] for c in x["coco"]}
        owl_no = [k for k, x in enumerate(nesne) if not x["coco"]]
        parca = []
        if coco_hedef:
            dd = parcali_bul(bgr, None, None, detayli, ilerleme, hassasiyet,
                             bul=lambda x: detr_bul(x, coco_hedef, ESIK["detr"][hassasiyet] - 0.05))
            if len(dd):
                parca.append(dd)
        if owl_no:
            do = parcali_bul(bgr, [nesne[k]["istem"] for k in owl_no], None, detayli, ilerleme, hassasiyet)
            if len(do):
                do.class_id = np.array([owl_no[int(c)] for c in do.class_id], int)
                parca.append(do)
        d = sv.Detections.merge(parca) if parca else _bos()
        cizim = kutulari_ciz(cizim, d, [x["ad"] for x in nesne])
        for k, x in enumerate(nesne):
            n = int((d.class_id == k).sum()) if len(d) else 0
            sonuc["sayim"][x["ad"]] = n
            satirlar.append((f"{x['ad']}: {n} adet", RENKLER[k % len(RENKLER)]))
        for k in range(len(d)):
            sonuc["nesneler"].append({"ad": nesne[int(d.class_id[k])]["ad"], "guven": round(float(d.confidence[k]), 2),
                                      "kutu": [round(float(v)) for v in d.xyxy[k]]})
        if len(d) >= 60 and not detayli:
            sonuc["uyarilar"].append("Çok sayıda nesne var; 'Detaylı tarama' açılırsa küçük olanlar da yakalanır.")

    sonuc["toplam"] = sum(sonuc["sayim"].values())
    ilerleme(92, "Sonuç resmi hazırlanıyor")
    cizim = baslik_ciz(cizim, satirlar or [("Bir şey bulunamadı", (230, 230, 230))])
    jpg_yaz(os.path.join(cikti_klasor, "cikti.jpg"), cizim)
    sonuc["dosyalar"] = ["cikti.jpg"]
    sonuc["sure_sn"] = round(time.time() - t0, 1)
    return sonuc


# ---------------------------------------------------------------- video
class SayimCizgisi:
    """İki nokta arasındaki çizgiden geçen takipli nesneleri sayar (giren: çizginin bir yanından öbürüne)."""

    def __init__(self, x1, y1, x2, y2):
        self.a, self.b = np.array([x1, y1], float), np.array([x2, y2], float)
        self.son = {}
        self.sayildi = set()
        self.giren = self.cikan = 0

    def _yan(self, p):
        d = self.b - self.a
        return float(d[0] * (p[1] - self.a[1]) - d[1] * (p[0] - self.a[0]))

    def _cizgi_uzerinde(self, p, q):
        """p->q hareketinin çizgiyi kestiği nokta çizginin iki ucu arasında mı (biraz pay ile)."""
        sp, sq = self._yan(p), self._yan(q)
        if sp == sq:
            return False
        t = sp / (sp - sq)
        x = p + t * (q - p)
        d = self.b - self.a
        u = float(np.dot(x - self.a, d) / max(1e-9, np.dot(d, d)))
        return -0.03 <= u <= 1.03

    def guncelle(self, d):
        if d.tracker_id is None:
            return
        for k in range(len(d)):
            tid = d.tracker_id[k]
            if tid is None or int(tid) < 0:
                continue
            tid = int(tid)
            x0, y0, x1, y1 = d.xyxy[k]
            p = np.array([(x0 + x1) / 2, (y0 + y1) / 2])
            yan = self._yan(p)
            if yan == 0:
                continue  # tam çizgi üstünde: bir sonraki karede karar verilir
            onceki = self.son.get(tid)
            self.son[tid] = (p, yan)
            if onceki is None or tid in self.sayildi:
                continue
            op, oyan = onceki
            if (oyan > 0) != (yan > 0) and self._cizgi_uzerinde(op, p):
                self.sayildi.add(tid)
                if yan > 0:
                    self.giren += 1
                else:
                    self.cikan += 1


def _video_bilgi(yol):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                        "stream=width,height,r_frame_rate,avg_frame_rate:stream_side_data=rotation:stream_tags=rotate:format=duration",
                        "-of", "json", yol], capture_output=True, text=True, timeout=60)
    try:
        j = json.loads(r.stdout)
        st = j["streams"][0]
    except Exception:
        raise ValueError("Video açılamadı (desteklenmeyen biçim olabilir).")

    def oran(s):
        try:
            p, q = s.split("/")
            return float(p) / float(q) if float(q) else 0.0
        except Exception:
            return 0.0
    fps = oran(st.get("avg_frame_rate", "0/0")) or oran(st.get("r_frame_rate", "0/0")) or 25.0
    if not (1 <= fps <= 240):
        fps = 25.0
    w, h = int(st["width"]), int(st["height"])
    rot = 0
    for sd in st.get("side_data_list", []) or []:
        rot = int(sd.get("rotation", 0) or 0)
    rot = rot or int((st.get("tags") or {}).get("rotate", 0) or 0)
    if abs(rot) % 180 == 90:
        w, h = h, w
    sure = float(j.get("format", {}).get("duration", 0) or 0)
    return {"fps": fps, "w": w, "h": h, "sure": sure}


class _VideoOkuyucu:
    """ffmpeg ile kareleri istenen hızda ve en çok 960 piksel boyutunda okur (döndürme bilgisi uygulanır)."""

    def __init__(self, yol, fps, sure, bilgi):
        w, h = bilgi["w"], bilgi["h"]
        o = min(1.0, 960 / max(w, h))
        self.w, self.h = max(2, int(w * o) // 2 * 2), max(2, int(h * o) // 2 * 2)
        self.p = subprocess.Popen(
            ["ffmpeg", "-loglevel", "error", "-t", f"{sure:.2f}", "-i", yol, "-an",
             "-vf", f"fps={fps:.4f},scale={self.w}:{self.h}", "-pix_fmt", "bgr24", "-f", "rawvideo", "-"],
            stdout=subprocess.PIPE, bufsize=self.w * self.h * 3 * 2)
        self.boy = self.w * self.h * 3

    def __iter__(self):
        while True:
            b = self.p.stdout.read(self.boy)
            if len(b) < self.boy:
                return
            yield np.frombuffer(b, np.uint8).reshape(self.h, self.w, 3).copy()

    def kapat(self):
        try:
            self.p.stdout.close()
            self.p.kill()
            self.p.wait(timeout=10)
        except Exception:
            pass


class _VideoYazici:
    def __init__(self, yol, w, h, fps):
        self.p = subprocess.Popen(
            ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}",
             "-r", f"{fps:.3f}", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "26",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", yol],
            stdin=subprocess.PIPE)

    def yaz(self, kare):
        self.p.stdin.write(kare.tobytes())

    def kapat(self):
        self.p.stdin.close()
        self.p.wait(timeout=600)


def video_analiz(yol, hedefler, hassasiyet, cizgi, cikti_klasor, ilerleme=lambda p, m: None, en_uzun_sn=900):
    """cizgi: [x1,y1,x2,y2] 0-1 oranında ya da None. Çizgi varsa geçişler (giren/çıkan) sayılır."""
    t0 = time.time()
    bilgi = _video_bilgi(yol)
    fps, sure = bilgi["fps"], bilgi["sure"]
    kare_say = int(sure * fps)
    nesne = [x for x in hedefler if x["tur"] == "nesne"]
    alan = [x for x in hedefler if x["tur"] == "alan"]
    sonuc = {"tur": "video", "sayim": {}, "gecis": None, "alanlar": {}, "uyarilar": [], "zaman": []}

    # motor seçimi: bütün nesneler COCO'da varsa hızlı motor, yoksa yazıyla arayan motor (yavaş)
    hizli = bool(nesne) and all(x["coco"] for x in nesne)
    coco_hedef = {}
    if hizli:
        for k, x in enumerate(nesne):
            for c in x["coco"]:
                coco_hedef.setdefault(c, k)
    hedef_fps = 5.0 if hizli else 1.0   # sunucu işlemcisi için: hızlı motor saniyede 5, diğerleri 1 kare
    adim = max(1, round(fps / hedef_fps))
    islenen_fps = fps / adim
    sonuc["motor"] = "hızlı (RT-DETR)" if hizli else ("yazıyla arama (OWLv2)" if nesne else "bölge (CLIPSeg)")
    if sure > en_uzun_sn:
        sonuc["uyarilar"].append(f"Video {int(sure // 60)} dk; yalnız ilk {en_uzun_sn // 60} dakikası işlendi.")

    tracker = sv.ByteTrack(track_activation_threshold=ESIK["detr" if hizli else "owl"][hassasiyet],
                           lost_track_buffer=int(max(8, 2.5 * islenen_fps)), frame_rate=max(1, round(islenen_fps)),
                           minimum_consecutive_frames=2 if islenen_fps >= 3 else 1)
    cizgi_bolge = None
    yazici = None
    goruldu = {}  # tracker_id -> {sinif: adet}
    alan_seri = {a["ad"]: [] for a in alan}
    islenen = 0
    t_kare = None
    oku_sure = min(sure, en_uzun_sn) if sure else en_uzun_sn
    okuyucu = _VideoOkuyucu(yol, islenen_fps, oku_sure, bilgi)
    h, w = okuyucu.h, okuyucu.w
    hedef_toplam = max(1, int(oku_sure * islenen_fps))
    for i_kare, kare in enumerate(okuyucu):
        i = int(round(i_kare * adim))
        if yazici is None:
            yazici = _VideoYazici(os.path.join(cikti_klasor, "cikti.mp4"), w, h, islenen_fps)
            jpg_yaz(os.path.join(cikti_klasor, "ilk_kare.jpg"), kare)
            if cizgi and len(cizgi) == 4:
                cizgi_bolge = SayimCizgisi(cizgi[0] * w, cizgi[1] * h, cizgi[2] * w, cizgi[3] * h)
        ts = time.time()
        cizim = kare
        for k, ar in enumerate(alan):
            m, parca = bolge_maske(kare, ar["istem"], hassasiyet)
            alan_seri[ar["ad"]].append(round(100.0 * m.mean(), 1))
            cizim = bolge_ciz(cizim, m, RENKLER[(len(nesne) + k) % len(RENKLER)])
        anlik = {}
        if nesne:
            d = detr_bul(kare, coco_hedef, ESIK["detr"][hassasiyet]) if hizli else \
                buyukleri_at(ayikla(nms(owl_bul(kare, [x["istem"] for x in nesne], 0.06)), hassasiyet), h, w)
            d = tracker.update_with_detections(d)
            if cizgi_bolge is not None and len(d):
                cizgi_bolge.guncelle(d)
            for k in range(len(d)):
                tid, c = d.tracker_id[k], int(d.class_id[k])
                if tid is None or int(tid) < 0:
                    continue
                goruldu.setdefault(int(tid), {}).setdefault(c, 0)
                goruldu[int(tid)][c] += 1
                anlik[c] = anlik.get(c, 0) + 1
            cizim = kutulari_ciz(cizim, d, [x["ad"] for x in nesne])
        if cizgi_bolge is not None:
            cv2.line(cizim, tuple(cizgi_bolge.a.astype(int)), tuple(cizgi_bolge.b.astype(int)), (0, 255, 255), 3, cv2.LINE_AA)
        # sol üst sayaç
        yazi = []
        if nesne:
            toplam_benzersiz = {}
            for sayac in goruldu.values():
                c = max(sayac, key=sayac.get)
                toplam_benzersiz[c] = toplam_benzersiz.get(c, 0) + 1
            for k, x in enumerate(nesne):
                yazi.append(f"{ascii_tr(x['ad'])}: {anlik.get(k, 0)} (toplam {toplam_benzersiz.get(k, 0)})")
        if cizgi_bolge is not None:
            yazi.append(f"cizgi: giren {cizgi_bolge.giren} / cikan {cizgi_bolge.cikan}")
        for ar in alan:
            yazi.append(f"{ascii_tr(ar['ad'])}: %{alan_seri[ar['ad']][-1]}")
        olcek = max(0.5, w / 1500)
        for s, metin in enumerate(yazi):
            y = int(28 * olcek * 1.6 * (s + 1))
            cv2.putText(cizim, metin, (12, y), cv2.FONT_HERSHEY_SIMPLEX, olcek, (0, 0, 0), 4, cv2.LINE_AA)
            cv2.putText(cizim, metin, (12, y), cv2.FONT_HERSHEY_SIMPLEX, olcek, (255, 255, 255), 1, cv2.LINE_AA)
        yazici.yaz(cizim)
        sonuc["zaman"].append({"sn": round(i / fps, 1), **{nesne[k]["ad"]: v for k, v in anlik.items()},
                               **{a: s[-1] for a, s in alan_seri.items()}})
        islenen += 1
        t_kare = (time.time() - ts) if t_kare is None else 0.8 * t_kare + 0.2 * (time.time() - ts)
        kalan = max(0, hedef_toplam - islenen) * (t_kare or 0)
        ilerleme(min(97, 3 + 94 * islenen / hedef_toplam), f"Kare {islenen}/{hedef_toplam} · kalan ~{int(kalan // 60)} dk {int(kalan % 60)} sn")
    okuyucu.kapat()
    if yazici is None:
        raise ValueError("Videodan kare okunamadı.")
    yazici.kapat()

    for k, x in enumerate(nesne):
        sonuc["sayim"][x["ad"]] = sum(1 for s in goruldu.values() if max(s, key=s.get) == k)
    if cizgi_bolge is not None:
        sonuc["gecis"] = {"giren": cizgi_bolge.giren, "cikan": cizgi_bolge.cikan,
                          "toplam": cizgi_bolge.giren + cizgi_bolge.cikan}
    for a, s in alan_seri.items():
        if s:
            sonuc["alanlar"][a] = {"ortalama": round(float(np.mean(s)), 1), "en_az": min(s), "en_cok": max(s)}
    sonuc["toplam"] = sum(sonuc["sayim"].values())
    sonuc["video_sn"] = round(min(sure, en_uzun_sn), 1)
    sonuc["islenen_kare"] = islenen
    sonuc["dosyalar"] = ["cikti.mp4", "ilk_kare.jpg"]
    sonuc["sure_sn"] = round(time.time() - t0, 1)
    if len(sonuc["zaman"]) > 600:  # grafik için seyrelt
        st = math.ceil(len(sonuc["zaman"]) / 600)
        sonuc["zaman"] = sonuc["zaman"][::st]
    return sonuc


# ---------------------------------------------------------------- bitki takibi
def bitki_analiz(yol, meyveler, hassasiyet, cikti_klasor, ilerleme=lambda p, m: None):
    """Model gerektirmeyen yeşillik ölçümü (ExG) + isteğe bağlı meyve/çiçek sayımı."""
    t0 = time.time()
    bgr = resim_oku(yol, 2400)
    h, w = bgr.shape[:2]
    f = bgr.astype(np.float32)
    b, g, r = f[..., 0], f[..., 1], f[..., 2]
    top = b + g + r + 1e-6
    rn, gn, bn = r / top, g / top, b / top
    exg = 2 * gn - rn - bn                                     # yeşillik indeksi
    exgr = exg - (1.4 * rn - gn)                                # ExG - ExR: >0 bitki (bej/kahverengi/gri dışarıda)
    parlak = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)[..., 2] > 25
    m, parca = maske_temizle((exgr > 0.02) & parlak, 0.0002)
    alan_yuzde = round(100.0 * m.mean(), 2)
    sonuc = {"tur": "bitki", "boyut": [w, h], "uyarilar": [], "sayim": {}}
    if m.sum() == 0:
        sonuc["uyarilar"].append("Yeşil bitki bulunamadı. Fotoğraf bitkiyi göstermeli.")
        satir, sut = np.array([]), np.array([])
    else:
        n_, lab_, st_, _ = cv2.connectedComponentsWithStats(m, 8)
        ana = np.zeros_like(m)
        for i_ in range(1, n_):
            if st_[i_, cv2.CC_STAT_AREA] >= 0.015 * m.sum():
                ana[lab_ == i_] = 1
        satir = np.where(ana.sum(1) > 0.002 * w)[0]
        sut = np.where(ana.sum(0) > 0.002 * h)[0]
    ust, alt = (int(satir.min()), int(satir.max())) if len(satir) else (0, 0)
    sol, sag = (int(sut.min()), int(sut.max())) if len(sut) else (0, 0)
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    # bitkinin dış hattı içi (yaprak arası boşluklar dahil): sararan yaprak yeşil maskede delik olarak kalır
    ic = np.zeros((h, w), np.uint8)
    kont, _ = cv2.findContours(m.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(ic, kont, -1, 1, -1)
    sari = (hsv[..., 0] >= 15) & (hsv[..., 0] <= 34) & (hsv[..., 1] > 120) & (hsv[..., 2] > 120) & (ic > 0) & ~m.astype(bool)
    bitki_px = max(1, int(m.sum()))
    sonuc.update({
        "yesil_alan_yuzde": alan_yuzde,
        "yukseklik_oran": round(100.0 * (alt - ust) / h, 1) if alt > ust else 0,
        "genislik_oran": round(100.0 * (sag - sol) / w, 1) if sag > sol else 0,
        "yesillik": round(float(exg[m.astype(bool)].mean()), 3) if m.any() else 0,
        "sararma_yuzde": round(100.0 * sari.sum() / (bitki_px + sari.sum()), 1),
        "parca": parca,
    })
    cizim = bolge_ciz(bgr, m, (76, 251, 18))
    if alt > ust:
        k = max(2, w // 500)
        cv2.line(cizim, (0, ust), (w, ust), (255, 255, 0), k, cv2.LINE_AA)
        cv2.line(cizim, (0, alt), (w, alt), (255, 255, 0), k, cv2.LINE_AA)
    satirlar = [(f"Yeşil alan %{alan_yuzde} · boy %{sonuc['yukseklik_oran']} · en %{sonuc['genislik_oran']}", (120, 255, 120)),
                (f"Sararma (yaklaşık) %{sonuc['sararma_yuzde']} · yeşillik {sonuc['yesillik']}", (255, 210, 90))]
    if meyveler:
        ilerleme(40, "Meyve/çiçek sayılıyor")
        d = parcali_bul(bgr, [x["istem"] for x in meyveler], None, True, ilerleme, hassasiyet)
        cizim = kutulari_ciz(cizim, d, [x["ad"] for x in meyveler])
        for k, x in enumerate(meyveler):
            n = int((d.class_id == k).sum()) if len(d) else 0
            sonuc["sayim"][x["ad"]] = n
            satirlar.append((f"{x['ad']}: {n} adet", RENKLER[k % len(RENKLER)]))
    cizim = baslik_ciz(cizim, satirlar)
    jpg_yaz(os.path.join(cikti_klasor, "cikti.jpg"), cizim)
    kucuk = bgr if max(h, w) <= 900 else cv2.resize(bgr, (int(w * 900 / max(h, w)), int(h * 900 / max(h, w))), interpolation=cv2.INTER_AREA)
    jpg_yaz(os.path.join(cikti_klasor, "kucuk.jpg"), kucuk, 82)
    sonuc["dosyalar"] = ["cikti.jpg", "kucuk.jpg"]
    sonuc["sure_sn"] = round(time.time() - t0, 1)
    return sonuc


def isit():
    """Servis açılınca modelleri belleğe alır (ilk iş beklemesin)."""
    for ad in ("owl", "detr", "seg"):
        try:
            _yukle(ad)
        except Exception as e:  # model yoksa servis yine açılır, iş sırasında hata verir
            print(f"model yüklenemedi {ad}: {e}", flush=True)


if __name__ == "__main__":
    print(json.dumps({"sahte": SAHTE}))
