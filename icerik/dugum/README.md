# Düğüm Nasıl Atılır? (Nasıl Yapıldı kanalı serisi)

Gerçekçi 3D halat animasyonu, tamamen kodla ve ücretsiz üretilir (three.js + headless Chrome, telifsiz).

- `web/knot.js` · düğüm yolu (kontrol noktaları P = gevşek, TIGHT = sıkışmış hal), 3 damarlı burgulu halat, ahşap masa,
  sarı = üstten geçer / mor = alttan geçer, kullanım sahneleri (iskele babası, ağaç, halka + yük).
- `render3d.py <çıktı.mp4> [kareler]` · kareleri Chrome'da çizip ffmpeg'e verir. `DUR='[...]'` ortam değişkeni
  sahne sürelerini seslendirme parçalarına göre ayarlar (başlık, 5 adım, sıkıştır, bitmiş, 3 kullanım).
- `muzik.py <sn>` · özgün prosedürel müzik (numpy), telif yok.
- Seslendirme: `sunucu/tts_kuyruk/NY_DUGUM_<AD>.json` (Gemini, Puck), parça adları D00..D10.

Yeni düğüm: P ve TIGHT kontrol noktalarını, STEPS ve USAGE metinlerini değiştir; z = +1 üstten, -1 alttan.
Sıradaki: Sekiz Düğümü, Kazık Bağı, Balıkçı Düğümü, Kravat, Yük Bağı.
