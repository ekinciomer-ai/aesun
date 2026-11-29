---
name: "ai-kisa-video-fikir-kutusu"
description: AI ile üretilen kısa dikey videolar (TikTok/Reels/Shorts) için ilham ve fikir üretme skill'i — 12 farklı video yapısı, her biri için örnek, performans, bizim kanallara uyarlama ve fikir üretme adımları. Kopya değil, esinlenme aracı.
---

# AI Kısa Video Fikir Kutusu

**Amaç:** Başka hesapların videolarını kopyalamak değil, onlardan **yapı** öğrenip kendi kanallarımıza özgün fikir üretmek.
**İlk kaynak:** TikTok @shoof14 (SHOOF). 7 Kasım 2026'da 55 video incelendi; hesapta 8.037 takipçi ve 47,3K beğeni var.
Yeni bir hesap incelendikçe Bölüm 2'ye yeni yapı veya örnek eklenir.

---

## 1. Ortak teknik çerçeve (bütün yapılar için)
- Format: 9:16, 720×1280 veya üstü, süre **15–35 sn**.
- Konuşma yok, sakin enstrümantal müzik kullanılır. Böylece video dil bağımsız olur ve global kitleye ulaşır.
- Açıklama: 1 kısa duygusal cümle ve 1–2 etiket, hedef dilde.
- Platformun "AI ile oluşturuldu" etiketi her zaman açık olmalı.
- Üretim ücretsiz araçlarla sunucuda yapılır:
  - Görsel: açık kaynak görsel modeli
  - Hareket: açık kaynak image-to-video modeli (kendi GPU'muzda)
  - Kurgu: ffmpeg

---

## 2. Video yapıları

### Y1 — Canlanan Tablo (sakin an)
- **Ne:** Tek yağlıboya kare. Karakter göz kırpar, saç ve kumaş kıpırdar, kamera yavaşça yaklaşır.
- **SHOOF örneği:** İskelede şapkalı kadın, gül bahçesindeki kadın.
- **Performans:** 6–10K. Hesabın en istikrarlı yapısı.
- **Zorluk:** Çok kolay (1 görsel + 1 hareket).
- **Bize uyarlama:**
  - Tablo yorum kanalı: ünlü bir tablonun *tarzında* özgün bir sahne canlanır, altına tek cümlelik yorum yazılır.
  - Ambient kanal: aynı yapı 1 saatlik döngü videoya uzatılır.

### Y2 — Ressam Müdahalesi / Dördüncü Duvar (VİRAL YAPI)
- **Ne:** Tablo canlanır, kamera geri çekilir ve **dev bir fırça** sahneye bir şey ekler (kar, yağmur, eşya). Karakter fırçayı fark eder, tepki verir ve kendini yeni duruma uydurur.
- **SHOOF örneği:** Pencerede kitap okuyan kadın, üstüne kar boyanır, kadın sinirlenir ve şala sarınır. **519,6K izlenme, 36,8K beğeni, 884 yorum, 5.449 kayıt.** Hesabın beğenilerinin %78'i bu videodan geldi.
- **Zorluk:** Orta. 3–4 kare gerekir ve karakter bütün karelerde aynı görünmelidir.
- **Kural:** Tanıdık sakin açılış → beklenmeyen müdahale → karakterin tepkisi → tatlı bir son. Mümkünse mevsim veya özel günle bağlantı kurulur.
- **Bize uyarlama:**
  - **Antik Stüdyo:** Tarihî bir sahne açılır (Osmanlı kahvehanesi, Roma senatosu). Fırça modern bir eşya çizer (telefon, wifi modemi). Tarihî karakter şaşırır ve eşyayı kendi dönemine göre kullanır. Kanalın mizah çizgisiyle birebir örtüşür.
  - Aynı karakterle haftalık seri yapılabilir ("Ressam yine karıştırdı").

### Y3 — Mini Hikâye (3D / kil karakter)
- **Ne:** Sevimli bir 3D karakter 3–4 kısa sahnede küçük bir duygusal hikâye yaşar.
- **SHOOF örneği:** Yaşlı çift kafede buluşur ve sarılır, açıklamada "aşk yaşla bitmez" yazar (5,5K). Örgü atkılı kız (5,9K).
- **Performans:** 3,6–5,9K.
- **Zorluk:** Orta (karakter tutarlılığı gerekir).
- **Bize uyarlama:**
  - Hayat hikâyeleri kanalı: tarihî bir kişinin hayatı 30 saniyede kil karakterle anlatılır (çocukluk → dönüm noktası → miras).
  - Aynı karakterin tekrar eden seri haline getirilmesi takipçiyi bağlar.

### Y4 — Tek Metafor + Felsefi Cümle
- **Ne:** Sade arka plan, tek karakter ve tek sembolik hareket (karahindiba üflemek gibi). Açıklamada şiir tadında 3–4 satır olur.
- **SHOOF örneği:** Sarı paltolu kız karahindiba üfler, açıklama "tek tohum, tek nefes, gerisi rüzgârın" anlamında (3,8K).
- **Zorluk:** Kolay.
- **Bize uyarlama:**
  - Günlük motivasyon serisi.
  - Tarihî bir özlü sözü sembolik bir sahneyle görselleştirmek. Söz telifsiz ve kamu malı olmalı.

### Y5 — Günün Selamı (#Morning / #goodnight)
- **Ne:** Sabah veya gece temalı tek sahne (kahve, pencere, yatak, ay) ve kısa selam etiketi.
- **SHOOF örneği:** #Morning (3,4K, 4,6K), #goodnight'ta ördek çift yatakta (3,7K, 4,3K).
- **Zorluk:** Çok kolay. Seri slotu olarak kullanılır.
- **Bize uyarlama:** Her sabah ve her gece sabit saatte yayın yapılır. Algoritmaya düzenli sinyal gider ve izleyicide alışkanlık oluşur.

### Y6 — Takvim / Özel Gün
- **Ne:** Ayın ilk günü, Cadılar Bayramı, düğün sezonu, doğum günü gibi tarihlere özel sahne.
- **SHOOF örneği:** #Hello_November çiçekli yazı (4,1K), #Halloween sevimli hayalet (3,5K), #wedding (3,2K), #happy-birthday (2K).
- **Zorluk:** Kolay. Tarihten **en az 1 hafta önce** üretilir.
- **Bize uyarlama:** Türkiye ve hedef ülkelerin bayram ve özel günleri ile tarihte bugün olan olaylar. Antik Stüdyo için "Tarihte bugün" serisi yapılabilir.

### Y7 — Kıyafet / Masal Prensesi Vitrini
- **Ne:** Parıltılı elbiseli figür döner veya dans eder, saray ya da bahçe arka planı kullanılır.
- **SHOOF örneği:** Balo salonu, kırmızı elbise, gelin-damat (1,8–3,2K).
- **Performans:** Zayıf. Ayrıca Disney benzeri prenses görüntüsü **telif riski** taşır.
- **Bize uyarlama:** Tarihî dönem kıyafetleri seçilebilir (Osmanlı kaftanı, Bizans saray giysisi). Özgün ve eğitici olur, telif riski yoktur.

### Y8 — Atmosfer / Manzara (karakter yok veya siluet)
- **Ne:** Gece sahili, yağmurlu sokak, sisli bahçe, fener ışığı; uzaktan görünen bir siluet.
- **SHOOF örneği:** Gece sahili (2,1K), yağmurlu sokakta şemsiyeli siluet (1,5K).
- **Performans:** Kısa formatta zayıf.
- **Bize uyarlama:** Arka plan ve ambient müzik kanalı için ideal. Kısa versiyonu uzun videonun fragmanı olarak kullanılır.

### Y9 — Hesap Kilometre Taşı / Kolaj
- **Ne:** Eski videolardan hızlı bir kolaj ve büyük yazıyla "Bin izlenme / yeni başarı" kartı.
- **SHOOF örneği:** #milestone (2,8K).
- **Zorluk:** Çok kolay, ek üretim gerektirmez.
- **Bize uyarlama:** Ayda bir teşekkür videosu. Topluluk bağı kurar.

### Y10 — AI Beyni / Bilim Kurgu HUD Edit
- **Kaynak:** TikTok @wakemorrow, 10 sn'lik "Claude Code / Second Brain" videosu. 5 günde **130,9K beğeni, 29,9K kayıt.**
- **Ne:** Koyu zemin üzerinde terminal/HUD ekranları: parçacık akışı, düğüm grafiği, koddan dönen halka, nokta bulutu şehir, maliyet eğrisi. Sahneler ~1,5 sn'de bir sert kesmeyle değişir, hızlı müzikle senkron. Etiketler #claude #ai #coding.
- **Neden çalışıyor:** "AI ile çalışan kişi" kimliğine özenme duygusu. Kayıt oranı çok yüksek (%23). Yorumlardaki mizah ("larp") etkileşimi artırıyor.
- **Zorluk:** Orta. Asıl iş HUD sahnelerini hazırlamak; sonrası ekran kaydı ve kurgu. Görsel şablonlar `brain-hud-sablonlari.md` dosyasında.
- **Bize uyarlama:**
  - Brain'in canlı ekran kaydı ile "Benim AI beynim: X sistem, 0 TL" videosu.
  - CutkodA / sosyal medya hizmeti için "AI ile yönetilen şirket" vitrin videosu.
  - GES saha takip panelinin HUD versiyonu.

### Y11 — Uzay Hız Edit (120 FPS warp → gezegen geçidi)
- **Kaynak:** TikTok @sanjariuss (sanjik_edits), 18,6 sn, 576×1024. **5,7M beğeni, 56K yorum, 850K kayıt.** Etiketler: #space #cosmos #universe #aesthetics #galaxy, başlık sadece "120FPS".
- **Sahne akışı:**
  - 0–3 sn: Simsiyah ekranda ışık hızı tüneli. Kameraya doğru uçan yıldız çizgileri ve renkli parlamalar (bokeh) var.
  - 3–6 sn: Yıldız yağmuru, akan ince çizgiler. Hız hissi tavan yapar.
  - 6–9 sn: Ani geçişle mor-mavi kayalık bir gezegen çıkar, önünde göktaşları süzülür.
  - 9–12 sn: Buz-mavi, içten parlayan gezegen. Kamera yaklaşır.
  - 12–16 sn: Pembe-turkuaz gezegen, arkada sakin yıldız alanı.
  - 16–18 sn: Kapanış geçişi.
- **Animasyon kuralları:**
  - Her 3 sn'de yeni sahne, kesmeler müziğin vuruşuna oturur.
  - Hareket hep **kameraya doğru**: zoom-in ve dolly. Statik kare yok.
  - Zemin simsiyah, tek bir canlı neon renk (mor, buz mavisi, pembe). Yazı yok, logo yok.
  - Akıcılık ana vaat: 60–120 fps üretilir veya kare ara doldurmayla (frame interpolation, RIFE gibi ücretsiz araç) akıcılaştırılır.
- **Müzik:** Yaratıcının kendi "orijinal ses"i. Edit tarzı vuruşlu parça, sahne geçişleri vuruşa senkron. Videoyu inceleyebildim ama sesi dinleyemiyorum; müziğin karakterini sen tarif edersen buraya eklerim.
  - **Müzik kopyalanmaz.** Benzer hissi veren telifsiz veya kendi ürettiğimiz bir parça kullanılır.
  - Kesme noktaları vuruşlara göre ayarlanır (ffmpeg + vuruş tespiti, sunucuda).
- **Neden çalışıyor:**
  - "Telefonum kasıyor mu?" merakı: yorumların çoğu "My phone: ▶️⏸️" esprisi, bu da etkileşim yaratıyor.
  - Tekrar tekrar izlenir, çok kaydedilir (kayıt/beğeni %15). Duvar kâğıdı olarak saklanıyor.
  - Dil gerektirmez, global kitleye hitap eder.
- **Zorluk:** Kolay-orta.
  - Gezegenler: açık kaynak görsel modeli.
  - Hareket: image-to-video veya Blender ile prosedürel yıldız tüneli.
  - Akıcılık: kare ara doldurma.
- **Bize uyarlama:**
  - **Kozmos Lab** (uzay kanalları) Shorts serisi: "120 FPS" + gezegen/yıldız geçişleri. Uzun ambient videoların fragmanı olarak da kullanılır.
  - Antik Stüdyo için versiyon: ışık hızı tüneli sonunda tarihî bir şehre "iniş" yapar.
  - Brain/HUD tanıtımında giriş efekti olarak kullanılabilir (Y10 ile birleşir).

### Y12 — Fotoğraf Karuseli + Müzik (Uzaydan Dünya)
- **Kaynak:** TikTok @fairyland985, fotoğraf gönderisi (2022). **3,2M beğeni, 10,5K yorum, 430K kayıt.** Açıklama: "See Earth's sunrise from space" + #wallpaper #cure #painting #sunrise. Arkada sakin bir müzik çalıyor.
- **İçerik (5 kare, kaydırmalı):**
  1. Uzaydan Dünya ufku. Üstte pembe-mor güneş parlaması ve mercek yansımaları, atmosferde ince mavi çizgi.
  2. Dağ sıraları üzerine bulut aralığından inen ışık huzmeleri (god rays). Koyu, sinematik bir kare.
  3. Uzaydan Dünya'da güneş doğuşu: beyaz güneş, bulutların uzun gölgeleri.
  4. Gün batımı tonunda bulut denizi. Turuncu-mavi, uzun gölgeler.
  5. İlk karenin farklı açısı.
- **Neden çalışıyor:**
  - Video değil fotoğraf olduğu için üretim maliyeti neredeyse sıfır.
  - "Duvar kâğıdı" olarak kaydediliyor (kayıt/beğeni %13).
  - Yorumlar "dünyanın en güzel şeyi", "Allah'ın yarattığı dünya" gibi duygusal ve inanç tepkileri. Kitle sakin, hayranlık duyan bir kitle.
  - Dil gerektirmez.
- **Görsel kurallar:**
  - Tek tema (uzaydan Dünya / ışık), 4–6 kare.
  - Her karede güçlü bir ışık kaynağı: güneş, huzme, parlama.
  - Koyu zemin, sinematik kontrast. Yatay ve kare oranlar karışık olabilir.
- **Telif notu:** Bu tarz karelerin çoğu NASA/ESA kaynaklı. NASA görselleri genelde serbest kullanımlıdır, ama **gönderideki görseller kopyalanmaz.** Görseller doğrudan kaynağından (NASA görsel arşivi, ESA) alınır, kaynak açıklamaya yazılır. Ya da AI ile özgün kareler üretilir.
- **Zorluk:** Çok kolay. Günde birkaç tane üretilebilir.
- **Bize uyarlama:**
  - **Kozmos Lab:** Günlük "Uzaydan bugün" karuseli. NASA arşivinden 5 kare, sakin müzik, 1 cümle.
  - Y11 videolarının arasında dolgu içerik olarak kullanılır.
  - Antik Stüdyo için versiyon: "Uzaydan tarihî yerler" (Kapadokya, Piramitler, Çin Seddi). Uydu karesi ve tek satır bilgi.

---

## 3. Performans özeti (SHOOF verisinden)
| Sıra | Yapı | Ortalama izlenme | Not |
|---|---|---|---|
| 1 | Y2 Ressam müdahalesi | 519K (tek örnek) | Kayıt oranı çok yüksek → asıl büyüme motoru |
| 2 | Y1 Canlanan tablo (impasto yağlıboya) | 6–10K | İstikrarlı taban |
| 3 | Y3 Mini hikâye 3D | 3,6–5,9K | Seri yapılırsa yükselir |
| 4 | Y5–Y6 Selam / özel gün | 3–4,6K | Düzen ve alışkanlık sağlar |
| 5 | Y4 Metafor | ~3,8K | Ucuz ve hızlı |
| 6 | Y7–Y8–Y9 | 1,5–3K | Tamamlayıcı, ana gövde olamaz |

**Öğrenilenler:**
- Tek hikâyeli bir kırılma anı, düzinelerce sakin videodan daha çok büyütüyor.
- Kalın fırçalı yağlıboya ile nostaljik sahne, masal prensesi tarzından daha iyi çalışıyor.
- Film alıntısı (Shawshank, 1,4K) hem telif riski taşıyor hem düşük getiri sağlıyor.

## 4. Haftalık karışım önerisi (günde 2–3 video)
- 1× **Y2** ressam müdahalesi (haftanın ana videosu)
- 5× **Y1** canlanan tablo
- 3× **Y3** mini hikâye (aynı karakter)
- 7× **Y5** sabah/gece selamı
- Takvime göre **Y6**
- Kalan slotlar **Y4**
- Ayda 1× **Y9**
- Haftada 1× **Y10** (Brain/HUD ekran kaydı; CutkodA ve kişisel marka için)
- Kozmos Lab için günde 1× **Y11** (uzay hız edit)
- Kozmos Lab için günde 1× **Y12** (uzaydan Dünya fotoğraf karuseli)

---

## 5. Fikir üretme adımları
Bu skill çağrıldığında Claude şu sırayla ilerler:
1. **Hedef kanalı sor/belirle:** Antik Stüdyo, hayat hikâyeleri, tablo kanalı, ambient, CutkodA müşteri içeriği vb.
2. **Takvime bak:** Önümüzdeki 7–14 günün özel günlerini ve mevsim geçişlerini çıkar.
3. **Her yapı için fikir üret:** Hedef kanala uyan yapılardan her biri için 2–3 özgün fikir yaz. Her fikirde şunlar bulunur:
   - Başlık
   - Yapı kodu (Y1–Y12)
   - 3–4 karelik sahne akışı (açılış → gelişme → kırılma → son)
   - Görsel istem iskeleti (İngilizce)
   - Açıklama cümlesi ve etiketler
   - Telif kontrolü notu
4. **Puanla (1–5):**
   - Kırılma anı var mı?
   - Kayıt ettirir mi?
   - Üretim kolay mı?
   - Telif riski yok mu?
   - Seri olabilir mi?
5. **Seç:** En yüksek puanlı 3 fikri haftalık plana yerleştir.

### Görsel istem iskeletleri
- **Y1/Y2 yağlıboya:**
  `thick impasto oil painting, visible palette-knife strokes, [karakter] [eylem] at [mekân], soft pastel blue and cream palette, warm light, nostalgic, vertical 9:16`
- **Y2 kırılma karesi:**
  `same scene zoomed out, a giant paintbrush entering frame painting [öğe] onto the canvas, the character looking up at the brush, surprised/annoyed`
- **Y3 kil/3D:**
  `whimsical 3D clay character, [karakter tanımı], muted warm background, soft studio light, cute proportions, vertical 9:16`
- **Y4 metafor:**
  `minimal illustration, plain beige background, single character [sembolik eylem], lots of negative space, vertical 9:16`

---

## 6. Esinlenme ve telif kuralları (zorunlu)
- Başka hesabın videosunun sahnesi, karakteri, açıklaması veya müziği **birebir kopyalanmaz**. Sadece yapı ve formül alınır.
- Tanınmış karakterler (Disney, Sindirella vb.), filmler, afişler ve repliklerden uzak durulur.
- Tanınmış tablolar birebir kopyalanmaz. Sadece *tarzından* esinlenilir.
- Müzik telifsiz ya da kendi üretimimiz olur. Trend ses gerekiyorsa sadece platformun ticari kütüphanesinden alınır.
- Gerçek kişilerin yüzü kullanılmaz.

## 7. Yayın öncesi kontrol listesi
- [ ] 9:16 format, 15–35 sn, ilk saniyede güçlü bir kare
- [ ] Yapı kodu belli (Y1–Y12) ve haftalık karışıma uyuyor
- [ ] Kırılma anı var (Y2/Y3 için zorunlu)
- [ ] Telif kontrolü yapıldı
- [ ] AI etiketi açık
- [ ] Açıklama 1 cümle ve 1–2 etiketten oluşuyor

## 8. Eksikler / sonra eklenecekler
- Bu dosya şimdilik tek hesabın (SHOOF) verisine dayanıyor. Yeni bir hesap incelendiğinde Bölüm 2'ye o hesaptan örnekler ve yeni yapılar eklenecek.
- Kendi videolarımızın performans verisi geldikçe Bölüm 3 güncellenecek.
