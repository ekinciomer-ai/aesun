# How It's Wired · DNA Kartı (Kozmos Lab "Devre Atölyesi" serisi)

İncelenen: https://how-its-wired.vercel.app (10.12.2026). Evdeki elektriği 3B, etkileşimli derslerle anlatan tarayıcı kursu (7 bölüm, ~37 ders). Değerler sitenin kendi CSS ve JS paketinden okundu.

## Görsel dil (koddan ölçülen)
| Öğe | Sitedeki değer | Bizde |
|---|---|---|
| Zemin | `--bg #f6eddd`, krem; 3B zeminde ince ızgara | Aynı krem, 5/25 birimlik ızgara, merkezden kenara solan |
| Kart | `--card #f9f2e5`, kenar `--line #cec0ad` 1.5px, köşe 9px | Aynı, dikeyde 2.6px / 16px |
| Ana renk | Lacivert `--navy #18213d`, vurgu turkuaz `--teal #1aa3a1` | Aynı |
| Kablo renkleri | Faz `#e8842a` (turuncu), nötr `#2f7fd8` (mavi), toprak `#3aa845` + sarı şerit | Artı/faz turuncu, eksi/nötr mavi |
| Yazı | Sofia Sans (gövde), Sofia Sans Semi Condensed 700 BÜYÜK HARF başlık ve etiket, JetBrains Mono (değerler) | Aynı aileler (OFL, fontsource) |
| Kamera | Ortografik, azimut 36°, yükseklik 43°, zoom 8.4 | Ortografik, 34°→41° yavaş dönüş, 40–42° |
| Çizgi | Derinlik + normal kenar bulma geçişi, çizgi `#141a2c`, kalınlık 1.3 | Aynı yöntem, 1.7 px (dikey video için) |
| Işık | Yarıküre `#fffaf3`/`#c2ae90` 0.5, ana ışık `#fff6ea` 1.2, ortam 0.4, gölge `#7a5532` %32 | Aynı değerler |
| Malzeme | Mat plastik (pürüzlülük .35–.5), tahta taban, seramik, metal vida | Aynı |
| Akım | Kablonun üstünde akan krem çizgiler (renk %75 `#fff6d6`'ya karışır), hız akımla artar | Aynı, hız akımın integraliyle |
| Lamba | Sarı hale `#ffd75a`, cam yanar | Aynı + sıcak nokta ışık |
| Etiket | Beyaz kutu, lacivert çerçeve, BÜYÜK HARF, ince bağlantı çizgisi | Aynı; değerler lacivert mono hapta ("3 V · 0,30 A") |
| Hareket | `outBack` ile parçalar yerine oturur, `inOutCubic` geçiş | Aynı yumuşatmalar |
| Şema | Sağ panelde canlı devre şeması (SVG), lamba yanınca parlar | Kartın altında canlı şema |

## Anlatım kalıbı
1. Tek soru başlık: "Neden…?" / "Nasıl…?"
2. Bileşenler tezgâha tek tek oturur, kablolar çizilerek gelir.
3. Adım adım deney: bir şey değiştir (anahtar, pil yönü), sonucu hemen gör (akım çizgisi, lamba, sayı).
4. Her adımda tek kural, sayıyla: "1,5 + 1,5 = 3 volt".
5. Kapanışta iki satır özet + sıradaki ders.
Ton: sakin, öğretmen gibi, kısa cümle. Seslendirme yok; ekranda kart metni + müzik ve küçük efektler.

## Bizim farkımız (kopya değil)
- Ad, logo, arayüz bizim: "Devre Atölyesi · Kur · Dene · Öğren", Kozmos yörünge logosu.
- Dikey kısa video (1080×1920, 30 fps); sitede olmayan konular.
- Sitedeki dersler tekrar edilmez: lamba, ikinci lamba, fiş, grup priz, sayaç, sigorta kutusu, kaçak akım, topraklama, vavien, merdiven otomatiği, sensörlü ışık, dimmer, motor, vantilatör, depo, kapı, trafo, zil, termostat, ekmek kızartma, termosifon, buzdolabı, klima, güneş, jeneratör.

## Üretim hattı (ücretsiz, tamamen kod)
- `kaynak/motor.js`: three.js sahne, kenar çizgisi geçişi, kablo + akış, hale, etiket katmanı.
- `kaynak/<konu>.html`: sahne + zaman çizelgesi; `window.kare(t)` belirli anı çizer.
- `kaynak/kareler.mjs`: Playwright + Chrome (SwiftShader) ile kare kare JPG (≈0,5–0,7 sn/kare, 3 paralel).
- `kaynak/ses.py`: müzik (pad + marimba, 84 BPM) ve efektler numpy ile; olaylar `olaylar_<konu>.json`.
- Birleştirme: `ffmpeg -framerate 30 -i kare/%05d.jpg -i ses.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac`.

## Sıradaki konu önerileri
Telefon şarj aleti (230 V → 5 V), elektrikli su ısıtıcısının taban kontağı, uzatma kablosu makarası neden açılmalı, kapı kilidi bobini, el mikseri hız kademesi, sensörlü musluk, elektrikli araç şarj kablosu.
