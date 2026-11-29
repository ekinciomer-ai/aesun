---
name: "fotoya-2d-karikatur-ekleme"
description: "Gerçek fotoğrafa özgün 2D çizgi karakter ekleyip karakterin gerçek dünyaya dokunduğu kısa video üretir (suya atlama, araba su sıçratması); 'fotoya 2D karikatür ekle', 'çizgi karakter × gerçek' dendiğinde."
---

# Fotoya 2D Karikatür Ekleme (Format 11)

Gerçek bir fotoğrafa özgün bir 2D çizgi karakter yerleştirilir. Karakter gerçek dünyaya dokunur, gerçek dünya da gerçekçi tepki verir: su sıçrar, araba su sıçratır, toz kalkar. Videonun sonunda "ORİJİNAL ÇEKİM" karesi gösterilir, böylece önce/sonra farkı görünür.

**Onaylı örnek:** Tutu × Galata yağmur, 10 sn. Tutu yağmurda şemsiyeyle duruyor, araba su birikintisinden geçip onu ıslatıyor.
https://github.com/ekinciomer-ai/aesun/blob/main/docs/ornek/fotoya-2d-karikatur/Tutu_Galata_Yagmur.mp4
**Esin:** @storyboard.co.th "2D Animation on real footage" (TikTok 7696443816798096658). Kaydetme oranı %59, yani izleyenler videoyu "sonra yaparım" diye kaydediyor.

## Kural: kodla çizim yolu kullanılmaz
Karakteri ve efekti kodla çizen ücretsiz motor (`video/dokunma_efekti/motor.py`) denendi. Ömer sonucu kalitesiz buldu. Bu formatta kalite yalnız YZ görsel + YZ video modeliyle elde ediliyor.

## Karakter kartı: Tutu (bize ait)
Tutu küçük, neşeli bir çocuktur:
- Başında kıvrık uçlu, uzun kırmızı Frig külahı var.
- Diz boyu kırmızı tunik giyer, belinde sarı şerit vardır.
- Kahverengi botları, pembe yanakları ve iri yuvarlak gözleri vardır.
- Düz renkli (cel-shaded), kalın siyah mürekkep çizgili, modern masal kitabı tarzında çizilir.
- Aksesuar sahneye göre değişir (örneğin sarı şemsiye).

Başka hesapların karakterleri kopyalanmaz. Yeni karakter gerekirse önce kartı yazılır ve bu dosyaya eklenir.

## Üretim hattı (tamamı sunucuda, bilgisayara bir şey kurulmaz)
1. **Fotoğraf:** Ömer'in kendi çekimi ya da telifsiz/kamu malı bir fotoğraf. Sahneyi Ömer anlatır, örneğin "yağmur yağsın, şemsiye tutsun, araba su sıçratsın".
2. **Higgsfield'a yükleme:** Önce `media_upload` ile yüklemeyi dene. Sunucu upload.higgsfield.ai adresine bağlanamıyorsa (bu oturumda izin yoktu) `media_upload_widget` aç; Ömer fotoğrafı kutudan bir kez daha seçer ve media_id gelir.
3. **İlk kare:** `generate_image`, model `gpt_image_2_6`, oran 9:16, fotoğraf referans olarak verilir (rol otomatik `image_references` olur). Maliyet 0,25 kredi. Komut kalıbı:
   > Keep this real photograph exactly as it is (same buildings, people, camera angle, photographic realism), but [hava/ışık değişikliği, ör. rainy evening, wet glossy cobblestones, a large puddle …]. Add ONE original hand-drawn 2D cartoon character [konum] : [Tutu kartı] holding [aksesuar]. Flat cel-shaded colors, clean thick black ink outlines, modern storybook cartoon style, clearly 2D animation drawn on top of real footage, soft cast shadow and reflection on the ground. No text, no logos.
4. **Video:** `generate_video`, model `seedance_2_5`, oran 9:16, süre 8 sn, ilk kare iş numarası referans olarak verilir (mod otomatik `omni_reference` olur). Maliyet 56 kredi. Komutta üç şey olmalı:
   - Gerçek ortamın canlılığı (yağmur, yürüyen insanlar).
   - Karakterin baştan sona 2D kaldığı ("stays 2D cartoon the whole time").
   - Dokunma anı ve gerçek fizik: "real water physics on the real street".
   - Sonunda karakterin çizgi film tepkisi (donma, ifadesiz bakış, köpek gibi silkinme).
   - Sabit kamera.
5. **Kurgu (ffmpeg):** Video 30 fps'ye çevrilir. Sona orijinal fotoğraftan 2 sn'lik bir kare eklenir: üstünde pembe (#FF6EA0) "ORİJİNAL ÇEKİM" yazısı, sessiz ses kanalı. Çıktı 720×1280, yaklaşık 10 sn.
6. **Kontrol:** 6 kare çıkarılıp tek görselde yan yana bakılır. Karakter tutarlı mı, dokunma anı görünüyor mu, yazı/logo var mı?
7. **Teslim:** Video SendUserFile ile gönderilir. Örnek değerinde olanlar `docs/ornek/fotoya-2d-karikatur/` klasörüne konur. Yayına giderse Yükleme Yöneticisi ve YAYIN_TAKIBI kuralları uygulanır.

## Dokunma fikirleri (gerçek nesne tepki verir)
- Yağmur + araba su sıçratır (onaylı).
- Suya atlama: halka halka dalga ve sıçrama.
- Tarihî sütuna dokunma: toz ve küçük taş parçaları dökülür.
- Kapadokya balonu: karakter balona tutunup yükselir.
- GES paneline dokunma: güneş ışığı parlar.
- Rüzgârda şemsiye ters döner.

## Bilinen durumlar
- Seedance `omni_reference` modunda kadraj biraz yakınlaşır, sokak daralır. İlk kare sabit kalsın istenirse ilk-kare (first frame) modu denenmeli.
- Seedance sesli video verir, ses ayrıca kontrol edilir. Trend müzik eklenmez.

## Telif ve güvenlik
- Başkasının fotoğrafı yalnız deneme için kullanılır. Yayından önce fotoğraf Ömer'in kendi çekimi ya da telifsiz olmalı.
- Karakter özgündür. Plaka, marka ve logo görünürse kurguda bulanıklaştırılır.
- Her video Higgsfield kredisi harcar. Üretmeden önce `get_cost` ile maliyet kontrol edilip Ömer'e söylenir.

## Eksikler (yapıldıkça sil)
- Sunucudan upload.higgsfield.ai'ye doğrudan yükleme izni yok. Şimdilik yükleme kutusu kullanılıyor.
- Tutu'nun karakter sayfası (önden, yandan, ifadeler) çıkarılmadı. Seri üretimde tutarlılık için gerekli.
- İlk-kare (first frame) moduyla kadraj sabitleme denenmedi.
- Ücretsiz yol (yerel GPU ile Wan vb.) AKSARAY 1'de denenmedi.