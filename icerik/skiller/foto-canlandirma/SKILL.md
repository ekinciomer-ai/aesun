---
name: foto-canlandirma
description: Tarihi fotoğraf veya ünlü tabloyu canlandırıp dikey kısa video (Shorts/Reels/TikTok) yapar; tablonun içinde hareket, fırçayla boyama, gizli detay efekti, bilgi anlatımı veya mizahi "biz çizdik" sürümü. "Tabloyu canlandır", "fotoğrafı hareketlendir", "tablo serisi" dendiğinde kullan.
---

# Foto / Tablo Canlandırma (dikey kısa video)

Bir tabloyu ya da tarihi fotoğrafı 30–45 saniyelik dikey videoya çevirir. Görüntü durağan kalmaz: kamera tablonun içinde gezer, figürler kımıldar, eklenen nesneler fırçayla boyanarak belirir, gizli detaylar ekranda ortaya çıkar.

## Ne zaman hangi tarz

| Tarz | Ne zaman | Örnek |
|---|---|---|
| **Bilgi + canlı hareket** | Tablonun gerçekten şaşırtıcı, kaynakla doğrulanmış bir bilgisi varsa | Elçiler'deki gizli kafatası, Medusa'nın Salı için morg çalışması |
| **Mizahi "biz çizdik"** | Bilgi zayıfsa ya da tanıdık bir tabloya eğlence katmak istiyorsan | Sütçü Kız'a çay, simit ve semaver ekleyip kızı gülümsetmek |

Kural: sıradan bilgi ("ressam şu yılda yaptı") tek başına video olmaz. "Bunu kimin işine yarar?" sorusuna cevap yoksa ya daha şaşırtıcı bir bilgi bul ya da mizahi tarza geç.

## Adımlar

### 1. Konu ve doğrulama
- Tabloyu seç; en az 2 bağımsız kaynakla (müze sayfası, ansiklopedi, ciddi yayın) 4–6 bilgi doğrula.
- Tartışmalı bilgiyi kesin gibi söyleme: "bazı tarihçilere göre", "bir görüşe göre".
- Aynı tablo kanalda son 30 günde yapıldıysa tekrar yapma; farklı bir tablo öner.

### 2. Senaryo (7 satır, 30–45 sn)
1. **Kanca** (ilk 2 sn): soru ya da şok cümle. "Bu tabloda bir ölü saklanıyor. Görebiliyor musun?"
2. **Künye:** ressam, eser adı, yıl, bugün nerede.
3–6. **Bilgi akışı:** her satır tek bir yeni bilgi; en şaşırtıcısı 4. ya da 5. satırda.
7. **Kapanış sorusu:** "Sence …? Yorumlara yaz!"

Her satır için ekranın üstüne üç kısa başlık yaz: küçük etiket, büyük satır 1, büyük satır 2 (ör. "YANDAN BAKINCA / KAFATASI / BELİRİYOR!").

### 3. Görsel kaynak
- Tablo için **kamu malı** yüksek çözünürlüklü dosya kullan. Wikimedia Commons'ta "Google Art Project" sürümleri en iyisidir. Lisansı her dosyada kontrol et; CC BY ise kaynak adını videoya ve açıklamaya yaz.
- **Gerçek kişilerin web'den bulunan fotoğrafını kullanma.** Tarihi bir kişiyi anlatırken kişisiz temsilî sahne üret (kara tahta, masa, oda, nesneler).
- Yapay zekâ görselinde uydurma belge, gazete manşeti ya da tarih yazısı çıkarsa o kısmı kırp ya da görseli yeniden üret.

### 4. Canlandırma
**a) Kamera hareketi (ücretsiz):** Kırpım + yavaş yakınlaşma. Her satırda anlatılan detaya yaklaş: kafatası, mektup, kum saati, ufuktaki gemi gibi. `kurgu.py` bunu `odak` → `odak2` kutularıyla yapar (0–1 oran).

**b) Figürlere hareket (ücretli, video modeli):** Tablodan ilgili bölgeyi kırp ve görselden videoya modeli ile 5 sn klip üret (kullanılan: Higgsfield MiniMax H3, 5 sn ≈ 10 kredi; Kling/Wan/Seedance da olur). İstem kalıbı:
> Living oil painting, static locked camera, painterly texture preserved. [kim ne yapıyor: yavaşça göz kırpar, bezi sallar, kayık süzülür…]. Very subtle natural motion, no camera movement, no new objects, no text.
- Cesede, yaralıya, şiddete hareket verme; yalnız canlı figürlere, suya, buluta, ışığa ver.
- Video sırasında tepki istiyorsan (şaşırma, gülümseme) bunu istemde sırayla yaz: "önce şaşırır, sonra çayı doldurur, bardak dolunca izleyiciye dönüp gülümser."

**c) Fırçayla boyama (ücretsiz):** Tabloya bir şey eklenecekse önce yapay zekâyla düzenlenmiş hâlini üret (orijinali referans ver, "aynı tablo, yalnız şunu ekle"). Sonra `firca.py` ile orijinalden yeni hâle fırça darbeleriyle geç. Adım adım ekleme için bölge ver:
```
python3 firca.py orijinal.jpg yeni.jpg aski.mp4 2.2 0.5,0,1,0.5
python3 firca.py ara.png yeni.jpg sepet.mp4 2.0 0.6,0.55,1,1
```

**d) Gizli detay efekti (ücretsiz):** Anamorfik ya da bozuk görünen bir detayı ekranda düzeltmek için `kurgu.py` içindeki `kafatasi` sahne tipi (merkez, açı, sıkıştırma oranı). Elçiler'deki kafatası için: merkez [0.47, 0.885], açı −24, sıkıştırma 0.25.

**e) Yeniden üretim gereken durum:** Klip başka bir ara görselden üretildiyse (ör. sepet önceden görünüyorsa), o bölgeyi doğru kareden yumuşak maskeyle geri koy; sahneler arasında nesne "zıplamasın".

### 5. Ses
- Her satır ayrı ses dosyası (ör. `KOD__s1.mp3` … `s7.mp3`). Ücretli ElevenLabs ya da ücretsiz Gemini/Google TTS; popüler hazır sesleri kullanma.
- Arka planda telifsiz, özgün, kısık bir ambiyans (müzik ses seviyesi ≈ %9–10). Son karışım −14 LUFS.

### 6. Kurgu
`plan.json` yaz ve `python3 scripts/kurgu.py plan.json` çalıştır. Çıktı: 1080x1920 MP4 + 480p önizleme.

```json
{
 "cikti": "KOD.mp4", "marka": "KANAL ADI",
 "not": "Tablo kamu malı · Hareket: yapay zekâ ile canlandırma · Ses: yapay zekâ",
 "muzik": "ambiyans.wav", "muzik_seviye": 0.09,
 "sahneler": [
  {"gorsel": [{"tip": "resim", "img": "tablo.jpg", "odak": [0,0,1,1], "odak2": [0.15,0.55,0.85,1]}],
   "ses": "KOD__s1.mp3", "kucuk": "ELÇİLER", "b1": "GİZLİ", "b2": "BİR ÖLÜ",
   "alt": "Bu tabloda bir ölü saklanıyor. Görebiliyor musun?"},
  {"gorsel": [{"tip": "klip", "yol": "klip.mp4", "bas": 0, "son": 4.3}], "ses": "KOD__s2.mp3", "...": "..."},
  {"gorsel": [{"tip": "kafatasi", "img": "tablo.jpg", "merkez": [0.47,0.885], "aci": -24, "sikistir": 0.25,
     "kutu": [0.12,0.66,0.84,1], "kutu2": [0.31,0.75,0.63,1], "sure": 3.0}], "ses": "KOD__s4.mp3", "ses_bas": 0.1, "...": "..."},
  {"...": "son sahne", "yorum": true}
 ]
}
```
- Sahne süresi sesten otomatik hesaplanır; `min` ile uzatabilirsin.
- `yorum: true` son sahnede kırmızı "YORUMLARA YAZ" düğmesi çıkarır.
- Altyazı 3 satırı aşarsa yazı tipi otomatik küçülür; künye şeridiyle çakışmaz.
- Türkçe harfler (İ, Ş, Ğ) için Inter gibi tam destekli bir yazı tipi kullan; dekoratif yazı tiplerinde kutucuk çıkar.

### 7. Kontrol (yayından önce)
- Her sahneden kare al, gözle bak: anlatılan detay ekranda mı, yazı taşıyor mu, bir nesne yanlış yerde mi beliriyor?
- Videonun sonunda 1–2 sn'den fazla boşluk bırakma.
- Künye şeridi doğru mu: tablo kamu malı, hareket ve ses yapay zekâ, varsa CC BY kaynağı.
- Önce 480p önizlemeyi onaya sun; onay olmadan yayınlama.
- Platformda "yapay zekâ ile oluşturulmuş içerik" beyanını işaretle.

## Başlık kalıpları
- "Bu tablodaki gizli ölüyü görebiliyor musun? 💀"
- "Ressam bu tablo için morgdan ceset parçası taşıdı 🌊"
- "Vermeer'in sildiklerini geri çizdik 🫖🖼️"
- "Bu kraliçe güzel görünmek için yüzünü kurşunla boyadı"

## Maliyet (örnek)
- Görsel düzenleme: ≈ 0,25 kredi/görsel
- 5 sn canlı klip: ≈ 10 kredi; video başına 1–2 klip yeterli
- Kamera hareketi, fırça, kafatası efekti, kurgu: ücretsiz (kod)

## Dosyalar
- `scripts/kurgu.py` — kurgu motoru (kırpım, klip, kafatası efekti, başlık, altyazı, ses karışımı)
- `scripts/firca.py` — fırça darbesiyle boyama geçişi
- `ornek/plan_elciler.json` — Elçiler videosunun gerçek planı
