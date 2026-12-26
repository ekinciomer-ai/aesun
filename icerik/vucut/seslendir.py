"""python3 seslendir.py 2 3 4 ... -> icerik/dugum/ses_kuyruk/IVnn.json (paralel Chatterbox kuyruğu; çıktı ses_cikti/IVnn__P01.mp3)"""
import sys, json, os
from metinler import M
D = os.path.dirname(os.path.abspath(__file__)); TON = ["anlatici", "anlatici", "anlatici", "anlatici", "anlatici", "anlatici", "anlatici", "anlatici", "vurgu", "anlatici"]
for n in map(int, sys.argv[1:]):
    assert len(M[n][1]) == 10
    json.dump({"kod": f"IV{n:02d}", "dil": "tr", "ref": "icerik/dugum/ses_ref/charon_ref.mp3", "max_deneme": 4, "parcalar": [{"ad": f"P{i + 1:02d}", "ton": t, "metin": m} for i, (t, m) in enumerate(zip(TON, M[n][1]))]},
              open(f"{D}/../dugum/ses_kuyruk/IV{n:02d}.json", "w"), ensure_ascii=False, indent=1)
