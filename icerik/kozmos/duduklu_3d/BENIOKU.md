# Kozmos Lab · Aslında Nasıl Çalışır 01 · Düdüklü Tencere (tamamen kod, ücretsiz)

Blender (Cycles) ile kodla üretilen gerçekçi 3D sahneler. Ücretli araç yok.

1. Render: `python cek.py "<blender yolu>" 64 1`  → `kareler/<sahne>/f_####.png` (yarıda kalırsa tekrar çalıştır, biten kareler atlanır). Ekran kartı varsa betik kendisi kullanır.
2. Ses: `ses.mp3` (aesun vox kuyruğu, cb_charon) ve `altyazi.ass` bu klasöre konur.
3. Birleştir: `python birlestir.py 1` → `KozmosLab_AslindaNasilCalisir_01_DudukluTencere.mp4` (ffmpeg gerekir).

Sahneler `kurgu.json` içinde (kamera başlangıç/bitiş, hedef, süre). Fontlar: Inter Display Black, JetBrains Mono ExtraBold (OFL).
