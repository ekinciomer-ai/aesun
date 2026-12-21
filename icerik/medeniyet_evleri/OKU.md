# Medeniyet Evleri (format 15) — üretim
1. Yeni klasör aç; `motor/*.py`, bölümün `bolum.py` dosyası ve `gorsel/*.jpg` aynı klasöre kopyalanır.
2. `ses/s01.wav ...` : tts_kuyruk çıktıları wav'a çevrilir. `muzik.mp3`: `antik_medeniyet_evleri_fon.mp3` (bütün bölümlerde aynı).
3. `python bolum.py && python zaman.py && python ses.py && python film.py film g.mp4`, sonra görüntü ile `ses.wav` birleştirilir.
4. Görseller Higgsfield `auto`, 2K, 9:16 (0,75 kredi). İlk kare üretilir, diğerlerine referans verilir. Çatı kalkışı için "aynı kare, yalnız çatı yok" düzenlemesi istenir; kareler piksel piksel oturur.
5. Tek kural: dönem hatası kontrolü (Çatalhöyük'te yan kapı, pencere, tekerlek, metal yok). Mezar kapalı bohça olarak gösterilir.
## Sıradaki bölümler
Hattuşa (Hitit) · Göbeklitepe çevresi · Efes yamaç evleri (Roma) · Roma apartmanı (insula) · Göktürk/Oğuz otağı · Sümer evi · Mısır işçi köyü Deir el-Medine · Kapadokya yeraltı şehri · Osmanlı hayatlı evi

Ses notu: Charon sesi 1.1 kat hızlandırılır (atempo).
Geçişlerde 'vışh' (whoosh) efekti KULLANILMAZ (Ömer, 22 Ara 2026).
Oyun gibi duyulan düz tonlar (din-don etiket sesi, `muzik_sentez.py` müziği) KULLANILMAZ. Yedek fon: `motor/muzik_saz.py cikti.wav <süre>` (bağlama + def). Etiketlerde yalnız çok hafif ahşap dokunuşu (Ömer, 22 Ara 2026).
