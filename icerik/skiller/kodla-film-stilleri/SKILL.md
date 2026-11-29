---
name: "kodla-film-stilleri"
description: "Video modeli kullanmadan, tamamen kodla (canvas/SVG) 22 film stilinde animasyon/kısa video üretir; 'kodla film', 'film stili', 'Fourier harita', 'Ukiyo-e/suluboya/neon/çizgi sanat… animasyon' dendiğinde."
---

# Kodla Film Stilleri (22 stil)

Kaynak fikir: TikTok @artofthepossible.ai "20 film styles" videosu → açık kaynak **lemomo-ai/lemo-opuscar** (MIT, ~8.3K yıldız, Kasım 2026'da denetlendi: gizli talimat yok). Biz kütüphaneyi çalıştırmıyoruz; stil tariflerini okuyup **kendi kodumuzu** yazıyoruz. Ücretsiz, video modeli/kredi yok.

## Kurallar
- Her şey sunucuda. Ömer'in bilgisayarına hiçbir şey kurulmaz.
- Dış repo kodu doğrudan çalıştırılmaz; önce tampon klasörde (`tampon/`) okunur, gerekirse kendi kodumuzla yeniden yazılır.
- Telif: tanınmış karakter, logo, film karesi kopyalanmaz. Referanslar yalnız "dil/gramer" olarak kullanılır.
- Video formatı istendiyse önce VIDEO_FORMATLARI kataloğu gösterilir (genel kural).
- Her stilde **tek vurgu rengi** kuralı: vurgu yalnız hikâyenin tek önemli şeyine.

## Hareket kuralları (MOTION_RULES — eraycoskunai/opus-animasyon-rehberi, Kasım 2026'da okundu; lisans dosyası yok, kod kopyalanmadı, yalnız kurallar alındı)
- **Önce brif, sonra kod:** tek cümlelik hedef (izleyici ne hatırlayacak) + sahne listesi + süreler + her geçişin hangi nesne üzerinden olacağı Ömer'e gösterilir. Kod ondan sonra yazılır.
- **Görünüm yasakları:** ortalanmış başlık + mor/mavi gradyan şablonu yok; anlamsız parçacık, lens flare, neon parlama, RGB kayması, sürekli kamera sallantısı yok; her şeyi zıplatan elastik easing yok (easing işe göre: ışık/sabit hız = doğrusal, arayüz = sıkı yay, kamera = yumuşak gir-çık). En fazla 2 yazı tipi.
- Her sahnenin tek işi var. Metin en az 1,2 sn tam okunur kalır.
- Geçişler önceki sahnede zaten görünen bir nesneden doğar (ör. ışık noktası Dünya'ya varınca Dünya aydınlanır).
- Büyük anlardan önce 300–600 ms durgunluk.
- **Ölü zaman yok:** 0,5 sn'den uzun hiçbir şeyin değişmediği an olmaz. Aynı bilgiyi iki kez gösterme (ör. sayaç '08:19' + yazı '8 dk 19 sn'); yerine anlamı gösteren bir olay koy.
- **Ses:** müzik yoksa sentez (numpy/Web Audio); her ses ekranda görünen bir olaya bağlı. Müzik verilirse önce BPM/vuruş/enerji analizi, görüntü ona göre zamanlanır.
- **Shorts:** ses kapalıyken anlaşılmalı; ilk kare tek başına kapak olarak çalışmalı; üst %12 ve alt %20'ye önemli içerik konmaz; yazı ≥ ekran genişliğinin %7'si; son kare ilk kareye bağlanır (döngü, draw(DUR) = draw(0)).
- **Cilalama turu:** ilk sürümden sonra rol değişir (sert motion direktörü): her sahneden ve geçiş ortasından kontak sayfası → 1–10 puan (netlik, ritim, easing, tipografi, kompozisyon, geçiş sürekliliği, renk, okunabilirlik) + 'yapay zekâ şablonu gibi duran anlar' + ölü zaman listesi, saniye/kare ile. P0 ve P1 düzeltilir; en çok 3 tur, hedef her puan ≥ 8.
- Düzeltmeler kare diliyle alınır/verilir: '30 fps'te 12 kare = 0,4 sn'.
- 'Kod çalışıyor' ile 'görüntü doğru' aynı şey değil: kontak sayfasına bakmadan teslim yok.

## Üretim hattı
1. Konu + stil seç (aynı konuyu farklı stillerde de çizebilirsin).
2. Tek HTML dosyası: 1280×720 (yatay) veya 1080×1920 (Shorts) canvas. Her sahne `draw(g, t)` saf fonksiyonu (t = saniye). Rastgelelik için tohumlu `rng(seed)` kullan, `Math.random()` kullanma (kayıt deterministik olsun).
3. Sayfada `window.__duration`, `window.__setTime(t)` (eski projelerde `window.renderAt(i, t)`) ve `window.__REC` bayrağı bulunsun (kare kare kayıt için). Adrese `?t=3.2` eklenince o anı çizip dursun (tek kare kontrolü). Sayaçta rakamlar sabit genişlikte çizilir (titremesin). Pilot: 'Güneş ışığı 8 dk 19 sn' Shorts (23 Kas 2026, 20 sn, Canvas 2D + numpy ses, 600 kare ≈ 2 dk render) ilk denemede çalıştı.
4. Kontrol: Playwright (Python, `/usr/bin/google-chrome`) ile her sahnenin 3.9. saniyesinden kare al, temas sayfası yap, gözle bak. Konsol hatası 0 olmalı.
5. Kayıt: her kareyi `el.screenshot(type='jpeg',quality=92)` → `ffmpeg -f image2pipe -framerate 24 -c:v mjpeg -i - -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -movflags +faststart`. 100 sn ≈ 4 dk (2 çekirdek).
6. Ses gerekirse ayrı katman (lisanssız/ücretsiz müzik, klon ses) ffmpeg ile karıştırılır.
7. Teslim: MP4 + oynatılabilir HTML. Artifact yayını izinliyse yayınla, değilse dosya gönder.

## 20 stil — tarifler
| # | Stil (slug) | Anahtar teknik | Renk / doku |
|---|---|---|---|
| 01 | Suluboya (watercolor) | düzensiz "blob" yıkamalar, multiply, alttan yukarı açılış | sıcak lifli kâğıt, düşük opaklık maviler/turuncu |
| 02 | Terminal (ascii-crt) | küçük gri "negatif" tuvale çiz → hücre parlaklığı → ` .:-=+*#%@` glif; daktilo satırı | amber fosfor, tarama çizgisi, titreşim, vinyet |
| 03 | Tuğla Oyuncak (brick-toy) | zamanı 12 fps'e yuvarla (stop-motion), çıkıntılı tuğla + gölge | ahşap masa, parlak plastik |
| 04 | Ukiyo-e (ukiyoe) | blok blok baskı sırası, 2 px kayık baskı, siyah anahtar çizgi, el kaydırma geçişi | washi, bokashi gök, kırmızı mühür, dikey kartuş |
| 05 | Veri Hikâyesi (dataviz) | çubuklar sırayla büyür; renk = değer (ortalamaya göre ıraksayan) ; kalem halkası + el yazısı not | krem kâğıt, mürekkep |
| 06 | Sessiz Film (silent-film) | hareket 16 fps, gren/titreşim 24 fps; kapı sallantısı, dikey çizik; ara yazı kartı | sepya gümüş, ağır vinyet |
| 07 | Cam Render (glass-product) | siyah sahne, kenar ışık süpürmesi, yavaş yörünge, ince tipografi | tek ışık vurgu rengi (buz mavisi) |
| 08 | Piksel Oyun (pixel-rpg) | 320×180 tampon, 4×4 Bayer dither, tamsayı hareket, yazılan diyalog kutusu | ~16–32 renk sabit palet |
| 09 | Vitray (stained-glass) | Voronoi parçalar + kurşun çizgiler; ışık arkadan artar | doygun cam renkleri, koyu taş |
| 10 | Ekran Kaydı (living-screencast) | gerçek arayüz, zoom, imleç tıklama halkası, ezilip uzayan piksel maskot | ürünün kendi renkleri + tek maskot rengi |
| 11 | Yarım Ton (halftone-dossier) | nokta yarıçapı = koyuluk; damga ölçekle iner | krem kâğıt, siyah + kırmızı damga |
| 12 | Kâğıt Kesik (papercut-red) | katmanlar aşağıdan kalkar, gölgeli; destination-out ile delikler | Çin kırmızısı tonları, altın yalnız bir kez |
| 13 | Tekno Lansman (dark-keynote) | dev sayı sayar, ızgaraya oturur, ritme bağlı | siyah, kılcal ızgara, tek parlak vurgu |
| 14 | Mürekkep (ink-wash) | dağlar aşağı doğru sise erir, fırça darbesi, kaligrafi | pirinç kâğıdı, tek vermilyon mühür |
| 15 | Hologram (hologram-hud) | dönen tel kafes, köşe parantezli hedef kutusu, değer kilitlenince vurgu rengi | tek ton camgöbeği + kilit sarısı |
| 16 | Casus Jeneriği (spy-titles) | çapraz kesik kâğıt parçaları, siluet figür, oynak tip | 4 düz mürekkep, gradyan yok |
| 17 | Beyaz Tahta (whiteboard) | çizgiler adım adım çizilir, el yazısı etiket | en çok 3 marker rengi, her biri anlamlı |
| 18 | Mavi Kopya (blueprint) | teknik çizgi, ölçü çizgisi, antet; sonda tek kırmızı damga | mavi tabaka #18336B→#2A58A6, açık çizgi |
| 19 | Neon (neon-tubes) | 3 katmanlı parıltı (lighter), yanıp oturma titreşimi | gerçek gaz renkleri, tuğla duvar |
| 20 | Risograf (risograph) | her renk ayrı plaka, multiply, plaka kayması, mürekkep boşlukları | 2–3 spot mürekkep, sıcak kâğıt |
| 21 | Çizgi Sanat Sokak (line-art-street) | tek ince titrek kalem, SVG; yürüyüşte ayak yere basılı kalır (gait çözücü), elbise bacak iskeletine göre çizilir, kol/atkı/fener yaylarla sallanır; gün→gece döngüsü | sıcak kâğıt #fdfcf8, mürekkep #1c1c1c; 1–2 düz vurgu (kırmızı şemsiye/fener); gece: indigo kâğıt + soluk mürekkep + sıcak pencere ışığı |

| 22 | Fourier Harita (fourier-map) | şeklin (harita sınırı, logo, siluet) kenarını eşit aralıkla örnekle → DFT → katsayıları genliğe göre sırala → N dönen çember (epicycle) uç uca çizgiyi çizer; x(t), y(t) için iki zincir (mavi/turuncu) olabilir | krem kâğıt #f3efe3, yeşil çizgi #1f6b3a, mavi/turuncu kollar, soluk gri çemberler; üstte başlık + "N = 32" + "hata %" sayacı, formül satırı |

### 22 · Fourier Harita — ayrıntı
Kaynak: TikTok @mapas.em.giro ("Florida drawn with nothing but spinning circles", 5,7K beğeni, 65 yorum). Tamamen kodla, ücretsiz, sunucuda.
- **Veri**: sınır için Natural Earth / OSM (açık veri) ya da il sınırı GeoJSON. Yolu uzunluğa göre 256–1024 eşit noktaya böl.
- **Hesap**: karmaşık DFT (x + iy), frekans −N/2…N/2, genliğe göre sırala. N=4–8 (kaba) ile başla, 32 → 128'e çık; şekil netleşir, hata % düşer — izleyiciyi tutan bu.
- **Kare**: `draw(g,t)` içinde t∈0…1 yolu çiz; çemberler soluk, kollar renkli, uçta kırmızı nokta, arkada hedef şeklin soluk gölgesi. Bitince önemli şehir noktaları + adları belirir.
- **Kanca/etkileşim**: yorumlardan gelen fikir — haritayı başta gösterme, çizilirken ipucu ver ("Başkenti en büyük şehri değil…"), sonda aç = tahmin oyunu. Kapanış: "Sıradaki il hangisi? Yorumla."
- **Seri fikirleri**: Türkiye'nin 81 ili (her gün bir il), ülkeler, tarihî imparatorluk sınırları (Antik Stüdyo), gezegen/takımyıldız siluetleri (Kozmos Lab), GES sahası parsel sınırı (Aksaray Enerji tanıtımı).
- Telif: harita verisi açık lisans (kaynak yazılır); referans videonun yazısı/logosu kullanılmaz.

### 21 · Çizgi Sanat Sokak — ayrıntı
Kaynak: TikTok @github.signals → **JDhruv14/line-art-animation** (MIT, Kasım 2026'da tampon klasörde okundu: gizli talimat yok, dışarı veri gönderen kod yok). Kütüphane bağımlılıksız 4 TS dosyası (`lib/ink.ts`, `gait.ts`, `motion.ts`, `daynight.ts`); gerekirse tampondan kopyalanır ya da kendi kodumuzla yeniden yazılır.
- **Kalem**: figür birimiyle 1.35 (95 birim boy); detay çizgisi 0.4–0.6×. Hafif titreme: SVG turbulence 0.6 / displacement 0.45 / blur 0.12. Cetvel düzlüğünde çizgi yok, eklemler yuvarlak.
- **Figür**: ~95 birim boy, ayak y=120, x=40'ta +x'e bakar; `place(g,x,y,yön,ölçek)` ile yerleştir. Yüzsüz küçük oval kafa; karakter şapka/saçtan gelir. Uzuvlar **iki açık çizgi** (kâğıt dolgulu bant, uçta birleşmez) — stilin imzası. Kol boyu ≈ 0.44×boy.
- **Yürüyüş**: serbest sinüs YASAK. `x += yön·speed·ölçek·dt` tam bu hızla; basan ayak sabit kalır, salınan ayak minimum-jerk eğrisiyle; son %14'te topuk kalkar; kalça yüksekliği çözülür. Yetişkin ≈2 adım/sn, çocuk koşu ≈4 adım/sn. Hızlandırılmış gün olsa da yürüyüş doğal hızda; sıkıştırılan şey insanların geliş sıklığı.
- **Sallananlar**: kol yeni, atkı, çanta, fener, perde, söğüt → `spring(sertlik,sönüm)` / `pendulum()`; rüzgâr ve taşıyıcının ivmesiyle sürülür.
- **Hareketsiz an yok**: nefes (±0.35), kuyruk/kulak kıpırtısı, kuş zıplaması, duman, su çizgileri; aralıkları rastgele (tohumlu).
- **Mimari**: perspektifsiz cephe (elevation); kiremit kanalları, kafes çıtaları, tabelada gerçek yazı; zengin detay binalarda, gökyüzü boş kâğıt.
- **Gece**: çizim tersine döner (soluk mürekkep / indigo kâğıt); pencere, fener, sokak lambası `screen` katmanında sıcak radyal parıltı; hilal ay, yıldız.
- **Kayıt**: `?debug` → `window.__step(sn)` ile kare kare (bizim `renderAt` kuralıyla aynı mantık). Sayfa arka planı sahneyle değişmez (bileşen "kart").
- **Yasaklar**: referans klipten karakter kopyalamak; hepsini bir anda üretmek — önce tek figür/tek köşe yap, Ömer'e göster, onay sonra devam.

Kütüphanede toplam ~100 stil daha var (ör. chalkboard, map-explainer, satellite-briefing, teardown, newsreel, comic-history, shadow-puppet, woodcut). İhtiyaç olursa: `git clone --depth 1 https://github.com/lemomo-ai/lemo-opuscar` → `tampon/` içine; yalnız `styles/<slug>/STYLE.md` okunur.

## Ömer'in kanallarına uyarlama
- **Antik Stüdyo**: Ukiyo-e, Sessiz Film, Vitray, Mürekkep, Kâğıt Kesik, Çizgi Sanat Sokak (eski çarşı/sokak hayatı, gün→gece) → tarih anlatımı.
- **Ömür Dediğin (65+)**: Çizgi Sanat Sokak → eski mahalle/çarşı nostaljisi, sakin ambient.
- **Kara Kutu**: Mavi Kopya, Hologram, Yarım Ton dosya → kaza/afet analizi.
- **Kozmos Lab**: Neon, Hologram, Cam Render, Tekno Lansman, Fourier Harita (takımyıldız/gezegen siluetleri) → uzay/teknoloji.
- **Sayısal/matematik serisi**: Fourier Harita → "81 il dönen çemberlerle" tahmin oyunu.
- **Aksaray Enerji / GES**: Beyaz Tahta, Mavi Kopya, Veri Hikâyesi, Ekran Kaydı → teklif, tanıtım, sosyal medya. Çizgi Sanat Sokak → villa sitesi / mahalle tanıtımı (Bağlıkaya), gece pencere ışıklarıyla çatı GES vurgusu.
- Shorts için 1080×1920, sahne başı 2–3 sn, ilk 1 sn kanca.

## Format: "Tek Komut" — adım adım kurulan 3D dünya (dikey Shorts)
Kaynak fikir: TikTok @artofthepossible.ai "I gave Fable 5.2 one prompt". Bizim sürüm: `tek-komut-ges-adasi` (uçan GES adası, 31 sn, 1080×1920, 30 fps, müzikli).

**Akış (31 sn):**
| Süre | Bölüm | Görüntü | Ekrandaki kod satırı |
|---|---|---|---|
| 0–2.2 | Kanca | renkli dünya + kırmızı bant "YAPAY ZEKÂYA TEK KOMUT VERDİM" | — |
| 2.2–5 | Komut | koyu kart, komut daktilo gibi yazılır, son cümle mavi vurgulu → "Ve yaptı." | — |
| 5–9 | 01 Şekil | siyah zemin, parlayan tel kafes, parçalar sırayla belirir, üçgen sayacı | dünya.şekil() |
| 9–12.5 | 02 Işık | gri kil malzeme, tek güneş, yumuşak gölge | dünya.ışık(güneş) |
| 12.5–16 | 03 Renk | gerçek renkler + mavi gökyüzü | dünya.boya() |
| 16–19.5 | 04 Hareket | türbin döner, bulut/balon/şelale/taşlar hareketlenir | dünya.hareket() |
| 19.5–23 | 05 Hayat | ekip yürür, kuşlar; şövaledeki tablo adanın kendisini gösterir (render target) | dünya.yaşat() |
| 23–26.5 | 06 Ses | 120 BPM vuruşla nabız atan halka + ekolayzer | python muzik.py |
| 26.5–31 | Final | "Kamera yok." → "Her piksel kod." → marka; kamera tablonun içine dalar = videonun başına döngü | — |

**Teknik:**
- three.js (MIT), `npm i three` sunucuda kendi klasöre. Tek dosya teslim: three.module.min.js base64 `data:` URL olarak importmap'e gömülür (internetsiz çalışır).
- Her parça için 1 MeshStandardMaterial (flatShading) + EdgesGeometry çizgileri; bölüm geçişi = renk lerp (siyah → gri kil → gerçek renk) + çizgi opaklığı.
- Low-poly: Cylinder/Cone/Icosahedron + köşe titretme (jitter), `toNonIndexed()`.
- Dikey kadraj: dikey fov 34°, ada yarıçapı ~4.3 için kamera uzaklığı ~30–34 (yakın olursa ada taşar).
- Tablo özyinelemesi: WebGLRenderTarget; render sırasında tablonun kendisini gizle. Tablo kamerası açılış kamerasıyla aynı açıda → son kare ile ilk kare birleşir (sonsuz döngü).
- Kaplama (bölüm no, başlık, alt yazı, kod hapı, ilerleme çubukları) HTML, `cqw` birimleriyle; `renderAt(t)` hem WebGL'i hem kaplamayı deterministik günceller.
- Kayıt: modül için yerel `python3 -m http.server`; Chrome `--use-angle=swiftshader --enable-unsafe-swiftshader`; viewport 1080×1920; `#st` öğesi jpeg → ffmpeg + `muzik.wav`. 31 sn ≈ 4 dk.
- Müzik (numpy sentez, telifsiz): Am–F–C–G, 2 sn/ölçü. Kanca whoosh+vuruş, yazarken tıkırtı, Şekil'de dijital blip, Işık'ta pad+bas, Renk'te arpej, Hareket'te hi-hat, Hayat'ta çan melodisi, Ses'te tam ritim, finalde çözülen akor.

**Uyarlama:** Konu değiştir (villa sitesi, Taşeli sahası, antik şehir, uzay istasyonu); 6 bölüm iskeleti aynı kalır. Kanca/komut metni kanal diline göre (TR/EN/ES). Gerçek bir modeli "tek komutla yaptı" diye iddia etme; komut kartı temsili.

## Format: "Diorama" — tek şablonla 10 sn döngülü 3D dünya (dikey)
Kaynak: TikTok @nocode.joshua 7697743014395006224 ("Prompt Template · 3D Animation"). Tek Komut'tan farkı: anlatı yok, parametrik; 7 alan değişince yeni dünya. Müşteri reklamı ve seri Shorts için.

**7 alan:** süre · dünya · parçalar · hareket · renkler (kırık beyaz zemin + 3 renk + turuncu vurgu) · buzlu cam kart başlığı · 3 artan sayaç.
**Sabit teknik:** Three.js import map, RoundedBoxGeometry, MeshStandardMaterial, tek güneş (yumuşak gölge) + hemisphere, ACES, GTAO, 1080×1920, otomatik oynatma; ilk saniyede parçalar aşmalı yükselir; kamera yavaş yörünge + hafif yaklaşma, atlamasız döngü. Doku ve 3D yazı yok.
**Bizim ek:** `window.renderAt(t)` deterministik; `#kayit` adresinde kendi döngüsü kapalı.
**Kayıt (sunucu):** yerel http sunucu + Chrome swiftshader, viewport 540×960 ×2; `typeof window.renderAt` elle yoklanır (Playwright `wait_for_function` bu sayfada takılıyor); ~2 sn/kare → 10 sn ≈ 10 dk. Müzik numpy sentez.
**Kamera:** dikey fov 30°, 9 birimlik taban için uzaklık ~46, lookAt y≈1.6 (kart üstte kalsın).
**Veri seti:** `3d_diorama_sablonu/` — dunyalar.json (22 kart: AE/GES, villa/konut, Kozmos, Antik, Nasıl Yapıldı, Ömür, müşteri, maç), istem_uret.py, istemler.md, ges_sahasi.html pilotu, kaydet.py. Pilot ae-01 GES sahası (17 Kas 2026) ilk denemede çalıştı.
**Kural:** müşteri/şirket kartında sayaçlar gerçek veri; yoksa metin. Logo/marka/kulüp yok.

## Eksik / not
- lemo-opuscar'ın kendi kurulum betiği (setup.sh) güvenlik katmanınca çalıştırılmadı; tam ses/müzik hattı istenirse önce tampon sunucuda Ömer onayıyla kurulmalı.
- Artifact yayını bu oturumda izin almadı; dosya olarak teslim edildi.