"""Hibrit teardown üretimi: köşe kutuları (kutu.webm, 420x420 saydam) + araya giren sahne (td.mp4) + ekle.txt.
Kullanım: python3 uret.py <baraj> <td_ses.wav süresi sn> <çıkış klasörü>"""
import sys, os, json, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo, ciz

FPS = 24
CFG = {
 "ataturk": dict(tip="kil", ad="ATATÜRK BARAJI", y=169, kutular={5: "tunel", 6: "cekirdek", 7: "dolgu", 9: "turbin"}, ekle=9,
   metin="Peki bu dev gövdenin içinde ne var? Ortada kil çekirdek, iki yanında filtreler, dışta milyonlarca ton kaya. Altta beton perde, dipte türbinler."),
 "keban": dict(tip="karma", ad="KEBAN BARAJI", y=207, kutular={5: "tunel", 6: "karma", 7: "beton", 9: "turbin"}, ekle=9,
   metin="Peki içinde ne var? Bir yanda kil çekirdekli kaya dolgu, öbür yanda katman katman beton. Altta beton perde, dipte sekiz türbin."),
 "ilisu": dict(tip="cfrd", ad="ILISU BARAJI", y=135, kutular={5: "tunel", 6: "kaya_yuz", 7: "dolgu", 8: "plaka", 9: "turbin"}, ekle=9,
   metin="Peki içinde ne var? Gövde baştan sona sıkıştırılmış kaya. Suyu ön yüzdeki beton plakalar tutuyor, plint de onları temele bağlıyor."),
}
VO_BAS = .35

def main(baraj, vo_sure, out):
    c = CFG[baraj]; os.makedirs(out, exist_ok=True)
    kok = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", baraj)
    dur = json.load(open(os.path.join(kok, "dur.json")))
    sega = [0]
    for d in dur: sega.append(sega[-1] + d)
    T = round(sega[c["ekle"] + 1] * FPS) / FPS
    L = round((VO_BAS + vo_sure + 1.3) * FPS) / FPS
    L = max(L, 8.0)
    # 1) araya giren sahne
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", os.path.join(out, "td.mp4")], stdin=subprocess.PIPE)
    for i in range(int(round(L * FPS))):
        s = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1920); cr = cairo.Context(s)
        ciz.tam_sahne(cr, i / FPS, c["tip"], c["ad"], c["y"], L, c["metin"], VO_BAS, vo_sure)
        s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()
    # 2) köşe kutuları (ana zaman çizelgesi üzerinde, 420x420 saydam)
    toplam = sega[-1]
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", "420x420", "-r", str(FPS), "-i", "-",
                          "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "30", "-deadline", "good", "-cpu-used", "5",
                          "-auto-alt-ref", "0", os.path.join(out, "kutu.webm")], stdin=subprocess.PIPE)
    bos = bytes(420 * 420 * 4)
    for i in range(int(round(toplam * FPS))):
        t = i / FPS; yaz = None
        for sg, tur in c["kutular"].items():
            a0, a1 = sega[sg] + .5, sega[sg + 1] - .35
            if a0 <= t <= a1:
                a = ciz.seg(t, a0, a0 + .35) * (1 - ciz.seg(t, a1 - .35, a1))
                s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 420, 420); cr = cairo.Context(s)
                cr.translate(-10, -1010); ciz.kutu(cr, tur, t - a0, a1 - a0, a); s.flush()
                b = np.frombuffer(s.get_data(), np.uint8).reshape(420, 420, 4).astype(np.float32)
                al = b[..., 3:4]; rgb = np.where(al > 0, b[..., :3] * 255 / np.maximum(al, 1), 0)
                yaz = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], al[..., 0]]).clip(0, 255).astype(np.uint8).tobytes()
        p.stdin.write(yaz or bos)
    p.stdin.close(); p.wait()
    open(os.path.join(out, "ekle.txt"), "w").write(f"{T:.4f}\n")
    print(json.dumps({"T": T, "L": L, "toplam": toplam}))

if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]), sys.argv[3])
