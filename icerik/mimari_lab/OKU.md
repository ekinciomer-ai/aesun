# Mimari Lab — üretim (format 16, ücretsiz, tamamen kod)
Kural (Ömer, 22 Ara 2026): ÜCRETLİ ARAÇ YOK. Görsel üretimi yalnız kodla.
1. Yeni klasör: `motor/*` + bölümün `sehir.js`, `bolum.py`, `sehir.html` dosyaları. `npm i three esbuild`.
2. Ses: `sunucu/tts_kuyruk/<KOD>.json` (Charon) → `ses/s01.wav ...`. Müzik: `muzik.mp3` (Müzik Üret).
3. `bash on.sh 0.5 13 40` seçili kareleri çizer. Bitince: `python3 bolum.py && python3 ses.py && python3 film.py film g.mp4 2`, sonra `g.mp4` + `ses.wav` birleştirilir.
4. Süre: 65 sn'lik film iki çekirdekte, ekran kartı olmadan yaklaşık 14 dk.
- `motor.js`: tek malzeme, kodla doku (tuğla, çim, asfalt, taş, parke, cam, panel, su, cephe), gölge, kontur, gece ışığı. `Parca` ile kutu, silindir, halka, şekil eklenir.
- `sehir.js`: yer altı boruları, yol katmanları, dönel kavşak, katları açılan apartman, okul, market, park, araç, yaya, bisiklet. Yeni bölümler bu parçaları kullanır.
- Zamanlama kelimeden gelir: `bolum.py` içinde `w(sahne,'kelime')`.
- `b00_safranbolu`: ücretli çizimle başlanıp durdurulan deneme; çizimler hazır, yeni kredi gerekmez.

## Yayın öncesi zorunlu denetim (Ömer'in düzeltmeleri, 22 Aralık 2026)
1. Hiçbir yapı yola, kaldırıma ya da başka bir yapıya değmez. `atca/denet.py` saçak dahil bütün tabanları sayar; sonuç 0 olmalı.
2. Kavşak köşeleri kavisli, dönel kavşak geniş olur. Hiçbir araç dönüşte kaldırıma ya da çime çıkmaz. `gece_turu/denet.py` ve `b01_sehir/denet.py` araç izlerini sayar; sonuç 0 olmalı.
3. Taşkın ve benzeri sahnelerde insanlar suyun içinde kalmaz.
4. Ağaç yola, raya, suya dikilmez; yaya havuzun ve göletin içinden geçmez (YASAK ve ITE kuralları).
5. Ev bölümlerinde `ev/tepe.py` ile her kat tepeden bakılıp denetlenir: eşya duvara girmez, kapı önü ve merdiven başı boş kalır.

## Ev Tasarımları (`ev/`)
- `kit.js`: kapı ve pencere boşluklu duvar, doğrama, 25 mobilya, insan, araç, panel, katman zamanlaması. Her ev ayrı dosyadır (`avlu.js`, `dar.js`, `mini.js`).
- `metin.py` seslendirme işini yazar; `bolumler.py <ev>` etiket, kamera ve zamanlamayı sesten kurar; `bak.sh <ev> 1 5 9` seçili kareleri çizer.

## Uydudan Model (`urla/`)
- `hazirla.py` harita ve yükseklik verisinden `veri.js` üretir; bina-yol ve bina-bina çakışması 0 olmadan devam edilmez. Arazi deseni 27 izohipsleri çizer (5 m ince, 25 m kalın).

## Ses kuralı (Ömer, 22 Aralık 2026)
"Çın", tık, patlama, cırcır böceği efekti YOK. Ses yalnız `temiz.py` ile karıştırılır: seslendirme + baştan sona akan müzik + geçişte çok hafif rüzgâr. Müzik konuya göre seçilir: ev → `mimarilab_ev_sicak_1`, Ege → `mimarilab_ege_1`, şehir → `mimarilab_sehir_1`.

## Harita (icerik/mimari_lab/harita)
Konturlu kabartmalı harita motoru. Veri: npm world-atlas + pip basemap-data (Natural Earth, kamu malı; `bd/` içine açılır, `node cikar.cjs` ile veri.json). `harita.py` ciz/rota/pin/etiket, `film_harita.py film` bitmiş sessiz filme şehirler arası harita uçuşu ekler, `pafta.py` tek sayfa harita.
