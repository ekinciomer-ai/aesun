# SVG Üret (Baidu Unlimited-SVG, MIT)
Tek görseli katmanlı, düzenlenebilir SVG çizimine çevirir; parçalar adlandırılır (kafa, göz, kol…), animasyonda ayrı ayrı oynatılır.
- Girdi: `sunucu/svg_kuyruk/<ad>.png|jpg|webp`. Ad: küçük harf, rakam, tire. Adında `foto` geçerse fotoğraf ayarıyla çizilir.
- Push edilince `svg_uret.yml` GitHub'ın ayrı makinesinde üretir; sunucuya dokunmaz, sır kullanmaz.
- Çıktı: `cikti/<ad>.svg`, `cikti/<ad>_onizleme.jpg` (girdi | SVG), `cikti/<ad>.json` (süre, tamam mı, benzerlik). Girdi `tamam/` altına taşınır.
- Uygun: ikon, logo, basit karakter, şema, grafik (1,5–4 dk). Ayrıntılı logo ~7 dk, kalabalık sahne 15–30 dk ve yarım kalabilir.
- Uygun değil: gerçek fotoğraf, yüz, kalabalık sahne, ölçü/rakam doğruluğu gereken çizim. Yazılar bozulabilir; yayından önce elle düzeltilir.
- Depo AÇIKTIR: müşteri, şirket, kişi ya da gizli tasarım görseli konmaz. Telifli karakter ve marka görseli konmaz.
- Sunucuya kurulmadı: çalışırken ~6,9 GB bellek ister (24 Ara 2026 ölçümü). Deneme kaydı: `sunucu/svg_deneme/`.
