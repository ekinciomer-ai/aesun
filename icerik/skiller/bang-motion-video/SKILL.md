---
name: "bang-motion-video"
description: "Ömer'in kanallarında (spor efsaneleri vb.) Bang Motion ile kodla sinematik dikey video üretir; kamera tek dünyada dolaşır, canlı sayaç, kâğıt gibi dağılan geçiş, pençe izi efekti. \"bang motion\", \"motion video\", \"pençe geçişi\", \"efsane futbolcu videosu\" dendiğinde."
---

# Bang Motion video hattı (Ömer)

Kaynak: github.com/bangtutorial/bang-motion — MIT, v1.19.0, ~694 yıldız, 3 commit (genç proje).
Güvenlik taraması (22.11.2026): gizli karakter yok, veri gönderen kod yok, sadece GSAP/three.js CDN ve Google Fonts. "kirim ke sini" = "ses dosyasını sohbete gönder" (zararsız). Yeni sürüm çekilirse taramayı tekrarla (gizli karakter + fetch/curl/token/webhook grep).

## Kurallar (Ömer'in kalıcı tercihleri)
- Her şey SUNUCUDA; Ömer'in bilgisayarına kurulum yok. Önce tampon bölgede dene, sonra hatta bağla.
- Ücretsiz/en ucuz yol. Topview: görsel ~0,3 kredi (Seedream 5.5, 2K, 9:16); 5 sn canlandırma Kling V3 720p = 4 kredi (Seedance 2.5 = 7,5, pahalı).
- Gerçek oyuncu fotoğrafı: sadece lisanslı (Wikimedia Commons'ta PD/CC0/CC BY, AA/Getty satın alma, kulüp izni). Ekran görüntüsü, filigranlı haber fotoğrafı, kulüp afişi YOK. AI ile gerçek kişinin yüzü üretilmez.
- Kulüp logosu yok; takım rengi sadece şerit olarak.
- AI ile üretilen gerçekçi sahnelere "Temsili canlandırma" etiketi (YouTube sentetik içerik kuralı).
- Bilgiler kaynaklı ve doğrulanmış olacak; tarih/skor/sayı uydurma.
- Ses: video boyunca tek ses (Gemini TTS Charon/Puck/Kore), tonlu, robotik değil. Müzik: YouTube Ses Kitaplığı / Pixabay Music (telifsiz).
- Ömer yazılımcı değil: sonucu sade dille anlat, teknik işi sen yap.

## Kurulum (sunucu / tampon bölge)
1. `git clone --depth 1 https://github.com/bangtutorial/bang-motion.git`
2. Çalışma klasöründe: `npm i gsap@3.12.5 puppeteer-core` (Chrome: /usr/bin/google-chrome; yoksa chromium kur).
3. Fontları npm'den çek (CDN engelli olabilir): `npm pack @fontsource/barlow-condensed @fontsource/ibm-plex-mono` → latin + latin-ext .woff dosyalarını `assets/fonts/` içine koy, @font-face ile unicode-range ayır (Türkçe ŞĞİ için latin-ext şart).
4. `gsap.min.js`'i `assets/` içine kopyala; HTML yerel yoldan yüklesin.

## Proje yapısı
```
proje/
  index.html           # starter-explainer-jurnalisme.html'den türetilir, 1080x1920
  assets/gsap.min.js
  assets/fonts/*.woff
  assets/img/*.jpg     # Topview sahne görselleri (1200 px genişlik, q88)
  assets/panter.mp4    # canlandırma klibi (sessiz)
  assets/shard.jpg     # parçalanma anının donmuş karesi (2. geçişte üretilir)
```

## Skill kuralları (SKILL.md özeti — Endonezce orijinali okumadan bunlar yeterli)
- Video, slayt değil: sahneler fade ile değişmez; KAMERA tek dünyada gezer (into/settle/look/home, push-through, whip).
- Sahne başına en fazla 2 metin seviyesi (büyük cümle + etiket). Metin ≥ 44 px (etiket ≥ 30 px), telefonda okunur.
- Metin kelime kelime yükselir + yönlü motion blur; tek vurgu biçimi (biz: kırmızı fosforlu kalem #E30A17).
- Deterministik: Math.random/Date.now yok; her şey tl.time()'a bağlı (seed'li rnd kullan).
- Önce style brief (tema, palet+kaynak, font, vurgu, hareket imzası, zemin hareketi, özel an), sonra kod.
- Doğrulama: 6–20 kare kontak sayfası (snap) ile göz kontrolü; tam render sadece MP4 için.
- Ek hareket kuralları (MOTION_RULES): büyük andan (pençe izi, parçalanma) önce 300–600 ms durgunluk; 0,5 sn'den uzun ölü zaman yok; aynı bilgi iki kez gösterilmez; elastik easing yok; her ses ekrandaki bir olaya bağlı; Shorts güvenli alan üst %12 / alt %20; ilk kare tek başına kapak olur. Ayrıntı: kodla-film-stilleri skill'i, 'Hareket kuralları' bölümü.
- Cilalama turu: ilk sürümden sonra kontak sayfası → 1–10 puan + 'yapay zekâ şablonu gibi duran anlar', saniye/kare ile; P0–P1 düzelt, en çok 3 tur.

## Style brief — Futbol Efsaneleri (örnek: Berlin Panteri)
- Gazetecilik/kolaj modu, siyah arşiv zemini #0B0B0C + grain + vinyet, krem #F5F2EA, ay-yıldız kırmızısı #E30A17, eski kâğıt sarısı #E9C46A (anotasyon).
- Font: Barlow Condensed (manşet) + IBM Plex Mono (kaynak etiketi).
- Özel an: canlı sayaç (ör. 115.584 seyirci), tabular-nums + min-width.

## Sahne akışı şablonu (9:16, ~27 sn; 60 sn için sahne ekle)
| sn | sahne | kamera | metin |
|---|---|---|---|
| 0–5.6 | arşiv sahnesi (stadyum) | close-up 1.9 → home | hook + kırmızı vurgu |
| 5.6–11.4 | skorbord | whip sağa | tarih etiketi + canlı sayaç + skor |
| 11.4–18 | gazete → kâğıttaki hayvan/simge canlanır (Kling klibi) | push-down, sonra geri çekil, sonda dal | lakap cümlesi |
| 18.0 | 3 yırtık pençe izi + ekran sarsıntısı | — | — |
| 18.6 | kare ~56 kâğıt parçasına bölünüp dağılır, arkada sonraki sahne | kamera anında S4'e | — |
| 18.6–27 | kariyer: oyuncu foto alanı + yıl çizgisi + takım | home + nefes | "20 yıl, tek forma" + kulüp etiketi |

## Video klibi zamanlayıcıya bağlama (render'da kayma olmasın)
```js
const PV=document.getElementById('pv'),PV_AT=13.0;
function pvTime(t){return Math.max(0,Math.min(t-PV_AT,(isFinite(PV.duration)?PV.duration:5)-1/60));}
// OPENER.seekFrame(t): seek + video.currentTime=pvTime(t) + 'seeked' bekle (export bunu çağırır)
```

## Pençe izi (yırtık kâğıt görünümlü, uçları sivri)
- Her çizik: ikinci derece eğri boyunca örneklenmiş kalınlık = W·sin(πt)^0.7; 3 katman: kenar #EFE6D2 (W40), iç #120c0a (W25), derin #5a0d10 (W9).
- SVG filtre: feTurbulence(0.9) + feDisplacementMap(scale 22) + drop-shadow. Katmanlar 0.16 sn'de clipPath inset ile açılır, 0.08 sn arayla.
- Sarsıntı: #stage translate = sin/cos ile azalan genlik (26 px → 0, 0.5 sn).

## Kâğıt gibi dağılma
- 4×7 ızgara, seed'li titreşimli köşeler, her hücre 2 üçgen (~56 parça).
- PERFORMANS: her parça kendi sınır kutusu kadar div olmalı (tam ekran div + drop-shadow = render 50× yavaşlar). İç div: background shard.jpg, position -bx -by, clip-path polygon (yerel koordinat).
- Parça: drop-shadow(0 0 2px #EFE6D2) kâğıt kenarı + drop-shadow(0 20px 14px rgba(0,0,0,.5)).
- Hareket: merkezden dışa + yerçekimi (y +900..1400), rotation/rotationX/rotationY ±, 1.5–2 sn power2.in, mesafeye göre gecikme.
- shard.jpg iki geçişte üretilir: `?clean=1&cap=1` (vinyet+etiket gizli) ile parçalanmadan hemen önceki kare (ör. 18.58 sn) yakalanır.

## Dışa aktarma
- snap/export: puppeteer-core, executablePath Chrome, `--no-sandbox --allow-file-access-from-files`, viewport 1080×1920, her karede `OPENER.seekFrame(t)` + 2 rAF, JPEG q92, 30 fps (810 kare ≈ 3,5 dk).
- ffmpeg: `-framerate 30 -i frames/f%05d.jpg ... -c:v libx264 -crf 19 -pix_fmt yuv420p -movflags +faststart`.
- Ses katmanları: seslendirme + müzik + klibin kendi sesi (adelay) + pençe "vuş" (beyaz gürültü, highpass 1500, 3×80 ms) + kâğıt yırtılma (pembe gürültü, bandpass 3k, tremolo 28 Hz). Hepsini amix normalize=0 + alimiter.

## Topview istem şablonları
- Sahne (Seedream 5.5, 9:16, 2K): "Authentic 1951 black and white press photograph, ... face not visible, heavy film grain, 35mm documentary look, no text, no logos"
- Canlandırma (Kling V3, 720, 5 sn, firstFrame = gazete görseli): "Static camera... the black ink-drawn panther printed on the old newspaper comes alive... leaps straight toward the camera lens, swiping a huge claw... Realistic, cinematic, film grain."
- Skorbord gibi yazılı sahnelerde rakamları açıkça yaz ("only 1 and 2, nothing else written"); modern kıyafet/beyzbol hatası çıkarsa yeniden üret.

## Eksikler / sonraki adım
- 60 sn tam sürüm + TR/EN/ES (sadece metin ve ses değişir).
- Lisanslı oyuncu fotoğrafı (Turgay Şeren için Commons'ta Nationaal Archief / Anefo 1958 fotoğrafları aday; lisansı dosya sayfasında doğrula, atfı açıklamaya yaz).
- Sunucuda üretim hattına (Yükleme Yöneticisi) bağlama.