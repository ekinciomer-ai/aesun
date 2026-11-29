---
name: "tarih-dm-icerik"
description: "Tarih DM / History DM kanalı için tarihi olayların modern mizahi uyarlaması: senaryo, karakter, harita ve sahne promptu üretir (TR+EN). Tarih kanalı, bölüm, senaryo, karakter dendiğinde."
---

# Tarih DM — İçerik Üretim Skill'i

Yüz gösterilmeyen (faceless) TikTok / Instagram Reels / YouTube kanalı. Herkesin bildiği tarihi olayları bugünün teknolojisi, uygulamaları ve gündelik diliyle mizahi anlatır. Proje adına bağlı değildir; eksik bilgi bu dosyaya eklenir.

## Kaynak belge
Kanal kitabı: https://claude.ai/artifact/FoRevaGivkE6h3SFh83kFe (Claude Docs). Çelişki olursa kanal kitabı günceldir.

## Sabit kadro (görsel tutarlılık için değiştirme)
| Karakter | Modern kişilik | Görsel | Lafı |
|---|---|---|---|
| Jül Sezar | Kendini influencer sanan CEO | Defne taç, kırmızı pelerin, büyük burun, AirPods | Geldim, gördüm, paylaştım. |
| Kleopatra | Strateji meraklısı marka yöneticisi, görüldüde bırakır | Siyah kâkül, altın yılan taç, kedi göz | Ben cevap vermem, karar veririm. |
| Brutus | Grupta kanka, ayrı grupta dedikodu | Kısa saç, suçlu gülümseme | Ben de mi? Evet, ben de. |
| Fatih Sultan Mehmet | Gantt takıntılı proje müdürü | Beyaz kavuk, sakal, tablet | Gemiler karadan, deadline yarın. |
| Napolyon | Konum atar, gelmez | Bicorne, eli ceketinde, minik | Rusya'ya kışın gitmek iyi fikir. |
| Kanuni | Her şeyi yönetmeliğe bağlayan site yöneticisi | Uzun kavuk, kaftan, akıllı saat | Madde 3: ... |
| Atilla | Gamer, her şey raid | Kürk, at, kulaklık | GG Roma. |
| Kolomb | Yanlış konum | Gemi, dürbün | Konum yanlış değil, dünya yanlış. |
| Baykuş (Tarihçi Bot) | Sabit anlatıcı, "Aslında" kartı | Gözlüklü baykuş | Aslında... |

Yeni karakter eklenirse aynı sütunlarla bu tabloya ve kanal kitabına eklenir.

## Formatlar
Telefon ekranı (DM/grup/story) · 2D animasyon · 3D animasyon · Tarihçi anlatısı · Film sahnesi parodisi · Harita animasyonu. Format belirtilmezse: diyalog esprisi → telefon; rota/sefer → harita; büyük olay → 2D (3D yalnız kullanıcı isterse).

## Senaryo çıktısı (her istek için bu sırayla)
1. Başlık TR + EN, format, süre (20–60 sn; 3D/tarihçi 90 sn'ye kadar)
2. Beş vuruş: Kanca (0–2 sn) → Kurulum → Tırmanış (3 espri, artan absürtlük) → Patlama (gerçek sonuç modern dille) → Aslında kartı (tek cümle gerçek bilgi + kaynak)
3. Diyalog: `[Ekran/Sahne notu]` + `KARAKTER: replik`. Telefon formatında saat damgası ve bildirimler.
4. Sahne listesi: her sahne için görsel prompt (İngilizce, sabit karakter tarifini birebir kullan, stil: "2D flat cartoon, bold outlines, warm palette" veya "3D stylized animation").
5. Ses notu: karakter, duygu, hız (ElevenLabs).
6. İngilizce sürüm: çeviri değil, yeniden yazım; Türkçeye özgü espriler yerel karşılıkla.
7. Hashtag + açıklama TR ve EN (en fazla 5 hashtag).

## Harita çıktısı
- Antik/partişon harita + modern navigasyon UI (mavi konum noktası, rota, "tahmini varış", "yeniden rota oluşturuluyor", trafik uyarısı).
- SVG üret; 9:16 için viewBox 1080x1920. Renkler: Roma #B23A2E, Osmanlı #2E7D4F, Mısır #C9A227, Fransa #2F5DA8, deniz #CFE3E8, kara #EFE3C6.
- Şehir ve sınırlar gerçeğe yakın; espri arayüzde, coğrafyada değil. Belirsiz koordinat varsa web'den doğrula.

## Görsel/video üretim
- Kullanıcının bağlı araçları: Higgsfield (görsel, video, 3D, TikTok yayın), Topview (canvas, zaman çizelgesi), ElevenLabs (ses).
- Karakter referans görseli varsa her sahnede referans olarak ver; yoksa önce referans üret.
- Kredi harcayan toplu üretimden önce adet ve tahmini krediyi söyle.

## Doğruluk
"Aslında" kartındaki tarih, sayı ve kaynak web aramasıyla doğrulanır. Antik kaynak (Herodot, Plutark, Suetonius, Aşıkpaşazade, Tursun Bey) aktarılabilir; modern tarihçi görüşü kendi cümlemizle, adı anılarak, uzun alıntı yok.

## Yasak listesi (her senaryoda kontrol)
- Film/dizi/çizgi film karakteri, logo, müzik, birebir replik yok; parodi yalnız sahne yapısını ima eder.
- Peygamberler, kutsal şahsiyetler, dini ritüeller yok.
- Atatürk mizahi karakter değil (5816).
- Yaşayan kişi ve 20. yy sonrası siyasi figür yok.
- Soykırım, katliam, yakın dönem savaşı mizah konusu değil.
- Millet/etnik stereotip esprisi yok; espri karakterin kişiliğinden.
- Platformda AI içerik etiketi açık hatırlatılacak.

## Üslup
Kısa, hızlı, sevimli-absürt. Replikler 12 kelimeyi geçmez. Kullanıcıya çıktı dışında yorum ekleme.