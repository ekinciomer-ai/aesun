---
name: "kanal-uretim-hatti"
description: "Ömer'in tüm YouTube/Shorts kanallarında video üretirken kullan: kanal kartı, rakip DNA analizi, senaryo, ses, görsel, kurgu, önizleme, yayın, test ve güvenlik kuralları."
---

# Kanal Üretim Hattı

Kaynak: Ertan Dönmez (ErtanLabs) – Umut İlhan sohbeti (Ekim 2026) + Ömer'in kendi kuralları. Bu skill yol gösterir, anayasa değildir; her işin kendi farkı var. Bir adımda daha iyi sonuç bulunursa bu dosya güncellenir.

## Temel ilke
- Ömer yalnız üç noktada onay verir: 1) konu/fikir, 2) 480p önizleme (notlarıyla), 3) yayın. Geri kalan her şey otomatik.
- Ömer görmediği hiçbir şeyi yayınlatmaz.
- Her şey sunucuda çalışır; Ömer'in bilgisayarına kurulum yok. Ücretsiz/açık kaynak öncelikli. Yeni araç önce tampon bölgede denenir.
- Montaj hattı: her istasyon tek iş yapar. Senaryo, görsel promptları ve kurgu ayrı adımlarda; hepsi tek seferde istenmez.
- Düşünme işi (senaryo, başlık, kurgu kararı) modelde; tekrar eden mekanik iş (adlandırma, birleştirme, render, zamanlama) scriptte.

## Adım 0 — Kanal kartı (her kanal için bir kez, kanal klasöründe `kanal_karti.md`)
Kart yoksa üretime başlama, önce kartı çıkar:
- Kanal adı, dil, hedef ülke(ler), hedef kitle (yaş dahil; 65+ ise ayrıca not et)
- Konsept ve seriler; evergreen mi haber mi (ana gövde evergreen olmalı)
- Rakip kanal(lar) ve DNA özeti (Adım 1)
- Ses imzası: hangi ses, okuma tarzı (popüler hazır ses YASAK)
- Metin tonu: hitap (sen/siz, 2./3. şahıs), CTA yerleri, giriş kancası kalıbı
- Görsel dil: renk paleti, karakter kartları (ref1/ref2/ref3), sabit animasyon kalıpları
- Kapak dili
- Bağlı Google hesabı ve risk seviyesi

## Adım 1 — Rakip DNA analizi
1. Nişte en çok izlenen kanalı bul; İngilizce doluysa İspanyolca/Almanca boşluğa bak.
2. 20 video topla: kapak, başlık, açıklama, transkript (yt-dlp ile).
3. Çıkar: anlatıcı tonu, hitap, cümle uzunluğu, bölüm yapısı, CTA noktaları, kanca kalıbı, kapak renk/yazı/obje yapısı.
4. Sonucu kanal kartına yaz. Rakip asla birebir kopyalanmaz.

## Adım 2 — Senaryo
1. Konu; kanal kartı + hedef ülkenin gündemi, değerleri, özel günleri.
2. Araştır: verilerin en az %90'ı gerçek ve kaynaklı; kaynak listesi senaryo dosyasının sonuna.
3. Önce Türkçe taslak (Ömer okuyabilsin), sonra hedef dil.
4. Çeviri talimatı: "Bu metni, o ülkede doğmuş ve aynı tonda konuşan biri anlatıyormuş gibi yaz." Argo, jargon, para birimi, örnekler yerel. Düz çeviri yok.
5. Ömer'in anlatım dili: kanal kartındaki ton örneğini kullan; Ömer dikteyle yeni örnek verirse kelime hatalarını düzelt, yapıyı asla bozma, karta ekle.
6. Humanizer ile insansılaştır. Yapay zeka dedektörü atlatmaya ÇALIŞMA (cümleyi bozar).
7. Senaryoda ekranda gösterilecek kritik kelime/sayıları işaretle.
8. Sağlık tavsiyesi yok. Kara Kutu türü içerikte gerçek şiddet/savaş görüntüsü yok.

## Adım 3 — Ses
- Öncelik sırası: (1) Ömer metni Türkçe kendisi okur → kendi sesiyle hedef dile dublaj; (2) Ömer'in klon sesi; (3) az kullanılan/özel tasarlanmış ses.
- Popüler hazır sesler (Brian vb.) kullanılmaz; aynı ses + aynı kapak = otomasyon şüphesi.
- **Ses kütüphanesi (aesun `sunucu/tts/kutuphane/SES_KUTUPHANESI.json`):** Ömer'in onayladığı sesler (17.11.2026) Gemini TTS ile Charon (erkek, tok anlatıcı), Puck (erkek, canlı/Shorts) ve Kore (kadın). Seslendirme sunucuda yapılır: `sunucu/tts_kuyruk/<kod>.json` push edilir. Metne ton etiketleri yazılır (`[gizem] [fisilti] [soru] [heyecan] [gerilim] [vurgu] [anlatici] [komik]`), ses `[ses:kore]` ile, es `[dur 0.6]` ile değiştirilir. edge-tts sesleri beğenilmedi, kullanılmaz. Gemini ücretsiz kotası dardır.
- Müzik sesin altında kalır.
- Ses bitince faster-whisper ile kelime zamanlı transkript çıkar.

## Adım 4 — Görsel ve video
1. Ana karakterleri belirle, her biri için karakter kartı (önden, yandan, eller, ayırt edici detaylar) ve sabit etiket (ref1, ref2, ref3).
2. Her sahne promptunun sonuna sahnedeki karakterin etiketi eklenir.
3. Senaryoda işaretlenen her kelime/sayı o an ekranda görünür.
4. Girişte 5–6 kısa hareketli klip (izleyiciyi tutar); kredi harcamayı sınırla.
5. Evrak, grafik, istatistik → animasyon. Harita → çizerek anlat, sınırlar belirgin; ülke ekonomisi → kabartma harita.
6. Mümkünse gerçek görüntü (NASA, telifsiz arşiv, Ömer'in saha çekimi): gerçek görüntü kanalı en stabil kanaldır.
7. Ücretsiz video üretimi: yerel GPU'da LTX 2.3 (kuruluysa).

## Adım 5 — Kurgu ve önizleme
1. Görseller ve klipler ses zamanına göre otomatik dizilir (HyperFrames + Remotion; haritalı animasyonda HyperFrames).
2. Altyazı: üst üste binen/kötü duran yerlerde çıkarılır, boşluğa yerleştirilir.
3. Önce 480p önizleme → Ömer'e sun. Önizleme ekranında blok blok not alınır; yalnız notlu bloklar yeniden işlenir.
4. Onaydan sonra 1080p/4K render.

## Adım 6 — Kapak ve başlık
1. Kanal kartındaki kapak diline göre 5 alternatif.
2. Birkaç modelle puanlat, gerekçeyi yaz.
3. Son karar Ömer'de. Ömer'in itirazını yapay zeka onayına bağlama; model kolay manipüle olur, kendi değerlendirmeni dürüst ver.
4. Başlık ve açıklama hedef dilde, yerel.

## Adım 7 — Yayın
- Yapay zeka içerik beyanı (containsSyntheticMedia) açık.
- Kanal kartındaki saatlerde otomatik zamanlama.

## Adım 8 — Test ve karar
- Yeni kanal/konsept: 1 haftada 5–7 video.
- Ölçüt: göz atma özellikleri (ana sayfa) trafiği var mı, izlenme süresi, yorumlarda "AI slop / ses kötü / senkron kötü" var mı.
- Trafik yoksa kanal beklemeye; varsa diğer dillere çoğalt.
- Aynı anda en fazla 2–3 aktif test.
- Gerçekçi beklenti: istatistik ~5 gün gecikmeli, ilk ödeme para kazanma açıldıktan ~45 gün sonra.

## Güvenlik kuralları
- Riskli içerik kanalı (ör. kaza/afet) diğer kanallarla aynı Google hesabında, aynı kurtarma e-postası/telefonunda olmaz.
- Topluluk kuralına takılabilecek içerik üretilmez; telifli görüntü, müzik, karakter kullanılmaz.
- E-posta kutuları ajanlara verilmez (prompt injection).
- Her gün üretim klasörleri zip → Drive yedeği; yanlış işlem geri alınabilir olmalı.

## Eksikler (henüz kurulmadıysa önce bunları kur, kurulunca bu listeden sil)
- Kanal başına kanal_karti.md
- Ömer'in anlatım dili örneği (dikte kaydı)
- Sunucuda: faster-whisper, HyperFrames, Remotion, Humanizer
- 480p önizleme + blok not ekranı (portalda)
- Yerel GPU'da LTX 2.3 denemesi
- Günlük Drive yedeği scripti
- Kara Kutu kanallarının ayrı hesaba taşınması