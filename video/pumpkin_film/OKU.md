# Pumpkin — Birleşik Film (4 + 5 + 6), TR

Ömer'in isteği (08.12.2026): 4. bölüm (Kayıp Pasaport), 5. bölüm (Ninja Turnuvası) ve 6. bölüm (Çatıya Kovalamaca) tek akışlı bir film olarak birleştirilsin, EN sonra.

## Akış (30 parça, `film_metin.json`)
- **Kanca (P01):** çatıdan ileri atlama. Kesmeler 3. perdeden alınır (`kanca_story.js`): çatı → kenardaki fare → kanalda kırmızı dalga → uçak.
- **1. perde (P02–P11):** havalimanı → pasaport yok → otel çekmecesi → taksi → trafik. Görüntü `video/pumpkin4/story.js`.
- **2. perde (P12–P20):** taksi kapısı → rögar → kanal → turnuva → "Benim… sanırım." Görüntü `video/pumpkin5/story.js`.
- **3. perde (P21–P30):** fare kaçar → kanal kovalamacası → rögardan sokağa → yangın merdiveni (5 kat) → çatı, baş dönmesi → tepeden uçak. Görüntü `video/pumpkin6/story.js`.
- Her bölümün kendi kancası ve "Devamı yarın" kapanışı çıkarıldı. Film tek kancayla açılır, açılıştaki kareye (çatı) dönerek kapanır.

## Ses
Tek ses: VoxCPM2 `kadin_enerjik`, hız 1,05 (iş dosyaları `sunucu/vox_kuyruk/alindi/pftr_p01..p30`). P13–P20 cümleleri 5. bölümün aynı sesteki kayıtlarıdır.

## Üretim
1. `kur.py` → her segmentin `voice/` dosyaları. Atlanan eski parçalar (eski kancalar, "Devamı yarın") sessiz yer tutucudur. Bu yüzden story.js dosyaları değişmeden çalışır. Altyazıda görünmemeleri için kelimeleri boşaltılır.
2. Her segmentte `render.mjs --cues` + `mix.py`, sonra `render.sh 1` ve `render.sh 2` (iki işçi, 0,75 ölçek).
3. `seg.sh` ile segmentler kesilir: A 3,967–34,3, B 4,567–31,1, C 0–29,6 sn. Kanca 7,45 sn, sesi `kanca_ses.py`.
4. Birleştirme, 1080×1920 lanczos, −14 LUFS.
