---
name: "hayatimizda-yz-video"
description: "Kozmos Lab 'Yapay Zekâyı Hayatımızda Nerede Kullanırız?' Shorts serisi: sinematik low-poly 3D, aydınlık, oval, Fredoka, Enceladus sesi; üretim, ses, render, havuz teslimi. 'hayatımızda yz', 'durak bölümü' dendiğinde."
---

# Hayatımızda Yapay Zekâ · Shorts serisi

Ömer'in onayladığı video biçimi. Her bölüm bir "durak": hayatın içinde yapay zekânın kullanıldığı bir yer. "YZ nedir" değil, "nerede kullanırız". Derin teknik bilgi yok; bakış açısı ve kalıcı bilgi verilir.

## Değişmez kurallar
- **Ücretli üretim YOK** (Higgsfield, ElevenLabs, ücretli görsel/video modeli kullanılmaz). Her şey kodla, sunucuda / GitHub Actions'ta.
- **Örnekler gerçek ve doğrulanmış, bireylerden** (X, YouTube, TikTok, GitHub, Reddit). Şirket ürün demosu ana örnek olmaz. Her örnek için orijinal paylaşım bulunur; bulunamazsa kullanılmaz. Varsayım yok.
- **Telefonla da yapılabildiği gösterilir** (herkesin laptopu yok): soru telefonda sorulur, telefon POV çekimi.
- Ebeveyn mesajı: çocuğa tablet vermek yerine birlikte yapay zekâyla bir şey üretmek.
- Telif: başkasının görüntüsü/logosu/karakteri kullanılmaz; kişi adı gerekmedikçe yazılmaz.

## Görsel stil (ep2 otel bölümü referans: artifact 2cbe915c-da8b-45b9-859f-3d4ac57242a9)
- three.js r128, tek HTML, 9:16, ~9 çekim × 5.5–6.5 sn (sesli hâlde süre = ses + 0.5 sn).
- **Aydınlık** gündüz; ACESFilmic, sRGB, exposure ~0.85–1.0. Hemi ~0.75, fill ~1.1. Pencere güneşi gölge **atmaz** (titreme yapıyor); ışık sabit, yanıp sönmez.
- **Oval** köşeler: tüm kutular RB() (ExtrudeGeometry bevel). Keskin köşe yok.
- **Baskın çizim**: koyu kahve (0x2a1a0c) ters-hull dış çizgi (HULL), çok ince parçalarda kapalı.
- Doygun sıcak renkler (teal yatak, kırmızı valiz/perde, sıcak duvar). Neon tabelalar MeshBasic + toneMapped:false, bir harf yanıp söner (yalnız tabelada).
- Dış mekân grubu yalnız açılış çekiminde görünür (iç zeminle z-fighting titremesi yapar).
- Kamera: smoothstep ile p0→p1 + lookAt. POV çekimlerde hafif yürüyüş sallantısı.
- POV nesneleri (valiz, telefon) dünya koordinatında her karede kameranın önüne konur; valiz önde gider, kol alçak (~0.9 m), tutamak kameraya yakın sağ altta.
- Yazılar **Fredoka** (Türkçe tam destek), base64 gömülü. Altyazı alt bantta, anahtar kelime turuncu.

## Bölüm akışı
0 Kanca (mekânın dışı, tabela, "Yapay zekâ X'te") · 1 Soru (POV giriş) · 2 Gerçek olay (bireyin paylaşımı) · 3 Yapay zekâya telefondan sorma · 4–5 Ne yaptı / sonuç · 6 Kalıcı bilgi · 7 Ne yapmalı (3–4 adım) · 8 Kapanış + "Sıradaki durak: …".

## Ses
- Gemini TTS, `gemini-3.1-flash-tts-preview`, ses **Enceladus** (yumuşak erkek, sakin, heyecansız), `model_kilit: true`, `tek_istek: true`, duygu etiketi yok.
- İş: `sunucu/tts_kuyruk/<KOD>.json` push → `tts_kuyruk.yml` → `cikti/<KOD>__<parça>.mp3`. Sonra ffmpeg `atempo=1.12`. -14 LUFS.
- Günlük ücretsiz kota ~10–12 istek; 429 olursa eksikler ertesi gün 11:00 TR sonrası aynı modelle `_B` işi olarak gönderilir; başka ses/model karıştırılmaz.

## Render ve teslim
- Sayfaya `video/merak/arac/kayit.js` arayüzü: `window.HAZIR`, `kurgu(k)`, `kare(t)` (zaman dışarıdan sürülür). 1080×1920 30 fps, ses ffmpeg ile birleştirilir.
- Kontrol: 6–8 kareden şerit; siyah kare, titreyen ışık, taşan yazı, görünmeyen nesne yok.
- Teslim: Kozmos Lab TR (@kozmoslabtr) için Yükleme Yöneticisi havuzu: `sunucu/havuz/gelen/<KOD>.mp4` + `sunucu/havuz/teslim/<KOD>.json` (başlık ≤70 karakter, açıklamada kaynaklar + "kodla ve yapay zekâ ile üretildi" beyanı). İşlem betiği yalnız `teslim` + `planla`; yayın Ömer'in panel onayıyla.
- Kod biçimi: `KZ_HAYAT_<NN>_<DURAK>`.

## Duraklar (sıra)
1 Arabada (Jeep, Zulali) · 2 Otelde (gizli kamera taraması) · Çocuğumuzla · Atölyede · Tarlada · Masamızda (sesle bilgisayar yönetimi, ör. açık kaynak VoiceUse, bireysel X demoları) · Telefonumuzda (telefonu kendi kullanan açık kaynak ajanlar: droidclaw, Panda, PokeClaw) · Alışverişte (sesle kıyafet deneme: MirrorMirror hackathon projesi).