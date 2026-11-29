---
name: "aksam"
description: "Akşam/karanlık doğa (dark nature) manzara videosu üretirken: puslu orman, yağmur, ay ışığı, sokak lambası sahneleri için teknik reçete, renk, ses, metin ve prompt şablonu."
---

# Akşam — Karanlık Doğa Manzara Videosu Reçetesi

Kaynak analiz: TikTok @darkneeess5 ("Dark Nature", 64K takipçi, 2M beğeni), 7 Kasım 2026. En çok izlenenler: 4.1M, 2.2M, 1.8M, 1.2M.
Amaç: aynı tarzda ÖZGÜN video üretmek. Onların videosu ve müziği asla kullanılmaz (telif/yayın yasağı riski).

## 1. Teknik format
- Çözünürlük: 720x1280 (9:16 dikey). Üretimde 1080x1920 çek/üret, platform zaten düşürür.
- Süre: 15–40 sn (ölçülen: 15.4 sn, 22.5 sn, 39.3 sn). Hedef 15–25 sn, döngüye (loop) uygun bitiş.
- Kare hızı: 30 fps.
- Kamera: sabit ya da çok yavaş hareket (tripod, hafif el titremesi, yavaş yürüyüş POV). Hızlı kesme yok; çoğu tek plan.
- Kesme yok veya en fazla 2–3 plan, yumuşak geçiş.

## 2. Sahne listesi (izlenmeye göre)
1. Pencereden puslu/yağmurlu bahçe, içeriden (4.1M)
2. Gece bulutlar arasından ay, çam silueti (2.2M)
3. Gece sis içinde tek sokak lambası, ağaç, ıslak çimen (1.8M)
4. Soğuk yağmur, karanlık sokak (1.2M)
5. Islak asfaltta ayaklar / boş zemin POV (536K), betonda ışıklı yağmurlu saçak (551K)
Diğerleri: sisli orman, çıplak ağaç dalları, kuşlu gri gökyüzü, durgun suda kayık, boş salıncak, dağ gölü, fırtına bulutu, palmiye arkasında ay, eski tren yolu.
Ortak öğe: insan yok (ya da yüzsüz), tek ışık kaynağı, yalnızlık, sis/yağmur.

## 3. Renk ve ışık
- Pozlama düşük (-1 / -1.5 EV), siyahlar ezik ama detay kaybolmadan.
- Doygunluk düşük (%30–50), bazen tamamen siyah-beyaz.
- Gölgeler soğuk: teal / camgöbeği-mavi. Tek sıcak nokta: sokak lambası, ay, uzak ışık (turuncu-sarı).
- Kontrast orta-yüksek, hafif film grain, hafif vinyet.
- Saat: mavi saat (gün batımından 20–40 dk sonra), gece, sisli sabah.

Sunucuda renk (ffmpeg, ücretsiz):
```
ffmpeg -i girdi.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=brightness=-0.08:contrast=1.15:saturation=0.45,colorbalance=bs=0.12:gs=0.04:rs=-0.06:rh=0.05,noise=alls=8:allf=t,vignette=PI/5" -r 30 -c:v libx264 -preset veryfast -crf 20 -c:a aac -b:a 160k cikti.mp4
```

## 4. Ses
- Doğal ortam sesi (yağmur, rüzgar, uzak gök gürültüsü) + sakin melankolik müzik (lofi piyano, ambient). Kaynakta kullanılanlar: Øneheart tarzı ambient, "sped up + reverb" parçalar.
- Bizde: yalnızca telifsiz/kendi müziğimiz (YouTube Ses Kitaplığı, Pixabay Music) veya kendi ürettiğimiz ses. TikTok'ta platformun lisanslı ses kitaplığı kullanılabilir.
- Ses seviyesi düşük, ani yükselme yok.

## 5. Metin (açıklama)
- Kısa, küçük harf, melankolik İngilizce cümle + nokta boşlukları: "cold mist .  .  .", "silence . . .", "lost in the mist", "make peace with yourself".
- Videonun üstüne yazı yok ya da çok kısa tek satır.
- Hashtag (3–5): #darknature #darkforest #mist #rain #rainyday #calming #peaceful #darkaesthetic #cold #darkvibes #memories

## 6. Yapay zeka video prompt şablonu
```
Vertical 9:16 cinematic footage, [SAHNE], blue hour / night, dense fog, light rain,
single warm light source ([sokak lambası/ay]) against cold teal shadows, desaturated,
low exposure, crushed blacks, subtle film grain, static tripod shot with very slow
movement, no people, melancholic, peaceful, realistic, 30fps, seamless loop
```
Negatif: bright colors, people faces, text, logo, fast motion, oversaturated.

## 7. Üretim akışı (sunucuda)
1. Sahne seç (bölüm 2).
2. Görüntü: kendi çekim, Pixabay/Pexels telifsiz klip veya AI üretim (bölüm 6).
3. ffmpeg renk (bölüm 3), 15–25 sn kes, loop bitiş.
4. Ses: telifsiz ortam + müzik (bölüm 4).
5. Açıklama + hashtag (bölüm 5). Yayın akşam saatinde (20:00–23:00).

## Eksikler / not
- Kaynak videoların bitrate ve codec bilgisi alınamadı (TikTok vermiyor); ölçülen: 720x1280, süreler.
- Bu tarz uzun versiyonu (1–3 saat) YouTube'da arka plan/uyku videosu olarak da kullanılabilir.