"""Çizim hatası taraması: python3 tara.py [adım sn] bölüm … (videoya dökmeden her sahneyi çizer, hata veren anları yazar)"""
import sys, importlib, traceback
from multiprocessing import Pool


def bak(q):
    try: importlib.import_module("bolum%02d" % q[0]).B.kare(q[1])
    except Exception: return q, traceback.format_exc().strip().splitlines()[-3:]


if __name__ == "__main__":
    a = float(sys.argv[1]); I = [(no, i * a) for no in map(int, sys.argv[2:]) for i in range(int(importlib.import_module("bolum%02d" % no).B.top / a))]; g = {}
    with Pool(4) as p:
        for r in p.imap_unordered(bak, I, 20):
            if r: g.setdefault((r[0][0], r[1][-1]), []).append((round(r[0][1], 1), r[1]))
    print(len(I), "kare"); [print(k, v[0][0], v[-1][0], len(v), v[0][1]) for k, v in g.items()]
