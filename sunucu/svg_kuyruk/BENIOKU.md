# SVG Üret (Baidu Unlimited-SVG, MIT)
Tek görseli katmanlı, düzenlenebilir SVG çizimine çevirir; parçalar adlandırılır (kafa, göz, kol…), animasyonda ayrı ayrı oynatılır.
- Girdi: `sunucu/svg_kuyruk/<ad>.png|jpg|webp`. Ad: küçük harf, rakam, tire. Adında `foto` geçerse fotoğraf ayarıyla çizilir.
- Push edilince `svg_uret.yml` GitHub'ın ayrı makinesinde üretir; sunucuya dokunmaz, sır kullanmaz.
- Çıktı: `cikti/<ad>.svg`, `cikti/<ad>_onizleme.jpg` (girdi | SVG), `cikti/<ad>.json` (süre, tamam mı, benzerlik). Girdi `tamam/` altına taşınır.
- Uygun: ikon, logo, basit karakter, şema, grafik (1,5–4 dk). Ayrıntılı logo ~7 dk, kalabalık sahne 15–30 dk ve yarım kalabilir.
- Uygun değil: gerçek fotoğraf, yüz, kalabalık sahne, ölçü/rakam doğruluğu gereken çizim. Yazılar bozulabilir; yayından önce elle düzeltilir.
- Depo AÇIKTIR: müşteri, şirket, kişi ya da gizli tasarım görseli konmaz. Telifli karakter ve marka görseli konmaz.
- Sunucuya kurulmadı: çalışırken ~6,9 GB bellek ister (24 Ara 2026 ölçümü). Deneme kaydı: `sunucu/svg_deneme/`.

## Canlandırma örnekleri (`ornek/`, 24 Ara 2026)
Her betik 1080x1920 kare dizisi çizer (rsvg-convert), ffmpeg ile mp4 olur; ücretsiz, video modeli yok.
- `robot_canlandir.py`: göz kırpma, anten, kol sallama, baş, zıplama.
- `lvlmax_logo.py`: LVL MAX girişi; kürsüler 3-2-1 yükselir, taç düşer, yazı açılır ("LVM AX" hatası düzeltildi).
- `kozmos_ges_akis.py`: Kozmos Lab GES şeması dikey; DC düz, AC dalgalı akış ("Sbekke" → "Şebeke").
- `duello_49x51.py`: Matematik Düellosu tanıtımı; Cetvel Hoca ve Küp doğrudan katmanlı SVG olarak kodla çizildi (SVG Üret gerekmedi).
- `pumpkin_limon.py`: karakter sayfasından SVG Üret ile çevrilen Pumpkin ve Limon; ağız konuşur, göz kırpar, Limon çiçek sallar.
Not: iki SVG aynı sahnede kullanılırken renk tanımı adları çakışır; önce her dosyaya önek eklenir (betikte `_x.svg`).
