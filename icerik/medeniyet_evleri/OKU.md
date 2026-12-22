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

## Hibrit çizim yöntemi (2. bölümden itibaren, tamamen ücretsiz · Ömer 22 Ara 2026: "ücretsiz araçlarla hibrit çizim, farklı ol")
Zincir: Blender (`pip install bpy`, ekran kartı gerekmez) → `boya.py` mürekkep + suluboya + kâğıt → `film.py` kurgu.
1. `model.py`: yapıyı parça parça kurar; her parçanın kimlik numarası vardır. `render.py <sahne> 100 24` kareyi (1530x2720) işler, ~90 sn. Etiket noktaları `exr/<sahne>.json` dosyasına kendiliğinden yazılır.
2. `boya.py <sahne>`: renkli resim, yalnız çizgi hali (`_c`) ve kimlik haritası üretir.
3. Gerçek 3B kamera: `render.py M1 70.6 4 0 82 82` (15 kare/sn), sonra `anim.py`.
4. `film.py` hareketleri: `boya` (eskiz suluboyaya döner), `kur` (parçalar inip oturur), `kaldir` (cephe/çatı kalkar), `yikil` (deprem), `gece`, `olcu`, `cizgi`.
5. Çıkışta renk: `eq=saturation=1.32:contrast=1.05` (pastel kalmasın).
Kontrol: bugünü gösteren karede dönem insanı ve olmayan çatı bulunmaz; abartılı çizim etikette söylenir.

## Ömer'in 22.12 düzeltmeleri (her bölümde geçerli)
- **Genel görünüm şart:** bölüm, yapıyı çevresiyle gösteren kuş bakışı çizimle açılır (`motor_hibrit/genel.py`, sahne `U` durağan, `UF` uçuş); yer adları etiketlenir. Yakın sahnelerin arka planı genel görünümle aynı dokuda olur.
- **Tek tip ses:** metnin tamamı TEK istekte okutulur (`"tek_istek": true`, tek ton, duygu etiketi yok). Sahne sahne okutma yasak: model ve ton değişince ses değişiyor. Kelime zamanları `ses_hizala.yml` ile alınır, kurgu `zaman_tek_ses.py` ile kurulur.
- **Kurgu yönü (Ömer, 22.12):** önce BUGÜNKÜ hal gösterilir, sonra zaman geriye sarılır ve yapının en parlak dönemine varılır. `motor_hibrit/bugun.py` (harabe), film.py `yuksel` (şehir yükselir), `geri` (sahne tersine akar), `yil` (yıl sayacı).
- Ses metninde ünlem kullanma: perde sıçrıyor. Okumayı `perde` ölçümüyle karşılaştır, en düzünü seç.
