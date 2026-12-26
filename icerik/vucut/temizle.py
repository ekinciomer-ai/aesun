"""Chatterbox satır temizliği: python3 temizle.py HAM_KLASÖR TEMİZ_KLASÖR [bölüm …]
Cümle aralarındaki uydurma fısıltı/uğultuyu ve uzun boşlukları atar; her adımı yazıya çevirip metinle karşılaştırır, kötüleşirse ham hâli kalır.
Çıktı: temiz mp3'ler + rapor.json {"IV02__P01": [benzerlik, süre, harf/sn, duyulan]}. Aynı klasöre ikinci okuma verilirse satırın iyisi kalır."""
import sys, os, re, json, glob, difflib, subprocess
from multiprocessing import Pool
import numpy as np
from metinler import M
ASR = os.environ.get("ASR", "/home/user/asr"); SR = 44100


def oku(p, sr=SR): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
def yaz(p, x): subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k", p], input=x.astype(np.float32).tobytes(), check=True)
def sade(s): return re.sub(r"[^a-zçğıöşü]", "", s.replace("112'yi", "yüz on ikiyi").replace("112", "yüz on iki").replace("İ", "i").replace("I", "ı").lower())


def parcala(x, at=0):
    """baş/son sessizliği kırpar; cümle arasındaki sessiz (at>0: ya da konuşmanın o oranından kısık) uzun bölümün ortasını çıkarır"""
    n = SR // 50; e = np.array([np.sqrt((x[i:i + n] ** 2).mean()) for i in range(0, len(x), n)]); y = np.convolve(e ** 2, np.ones(8) / 8, "same") ** .5
    d = np.where(e > .008)[0]; a, b = max(0, d[0] - 4), min(len(e), d[-1] + 7); az = y < (at * np.percentile(y[a:b], 90) if at else .008)
    ks = []; i = a
    while i < b:
        if az[i]:
            j = i
            while j < b and az[j]: j += 1
            if i > a + 5 and j < b - 12 and j - i > (35 if at else 24): ks.append((i + 10, j - 10))
            i = j
        i += 1
    o = []; t = a; r = np.linspace(0, 1, SR // 50)
    for p, q in ks + [(b, b)]:
        c = x[t * n:p * n].copy(); c[:len(r)] *= r; c[-len(r):] *= r[::-1]; o.append(c); t = q
    return np.concatenate(o)


_r = None
def duy(x16):
    global _r
    if _r is None:
        import sherpa_onnx
        d = glob.glob(ASR + "/sherpa*")[0]; _r = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d + "/small-encoder.int8.onnx", decoder=d + "/small-decoder.int8.onnx", tokens=d + "/small-tokens.txt", language="tr", task="transcribe", num_threads=1)
    st = _r.create_stream(); st.set_option("max_tokens_per_second", "30"); st.accept_waveform(16000, x16); _r.decode_stream(st); return st.result.text.strip()


def satir(q):
    f, cik = q; ad = os.path.basename(f)[:-4]; no, i = int(ad[2:4]), int(ad[-2:]); m = sade(M[no][1][i - 1]); os.makedirs(cik, exist_ok=True); en = None
    h = oku(f); A = [parcala(h, k) for k in (0, .45, .6)]
    for k, x in enumerate(A):
        if k and len(A[k - 1]) - len(x) < .3 * SR: continue
        t = f"{cik}/_{ad}.mp3"; yaz(t, x); d = duy(oku(t, 16000)); r = difflib.SequenceMatcher(None, m, sade(d)).ratio(); sn = len(x) / SR
        if en is None or r >= en[0] - .006: en = [round(r, 3), round(sn, 2), round(len(m) / sn, 1), d]; os.replace(t, f"{cik}/{ad}.yeni")
        else: os.remove(t)
    return ad, en


if __name__ == "__main__":
    ham, cik = sys.argv[1:3]; no = set(sys.argv[3:]); os.makedirs(cik, exist_ok=True); rp = cik + "/rapor.json"; R = json.load(open(rp)) if os.path.exists(rp) else {}
    fs = [f for f in sorted(glob.glob(ham + "/IV*__P*.mp3")) if not no or os.path.basename(f)[2:4] in no]
    puan = lambda e: e[0] - .02 * max(0, 9.5 - e[2])
    with Pool(4) as p:
        for ad, e in p.imap_unordered(satir, [(f, cik) for f in fs]):
            if ad in R and puan(R[ad]) >= puan(e): os.remove(f"{cik}/{ad}.yeni")
            else: R[ad] = e; os.replace(f"{cik}/{ad}.yeni", f"{cik}/{ad}.mp3")
    json.dump(R, open(rp, "w"), ensure_ascii=False, indent=0)
    for ad in sorted(R):
        if (R[ad][0] < .95 or R[ad][2] < 9.5 or R[ad][2] > 19) and (not no or ad[2:4] in no): print(ad, *R[ad], "\n     <", M[int(ad[2:4])][1][int(ad[-2:]) - 1])
