# Pumpkin 3: Karlı Balon (yumurta kafa stili)

Onaylı metin: `icerik/senaryolar/pumpkin_3_karli_balon_yumurta.md` (Ömer 07.12.2026'da onayladı). Şablon: `video/pumpkin2/`.

| Dosya | Ne |
|---|---|
| `story.js` | 2 set: VADİ (şafak, yerdeki balon, peribacaları, x≈0) ve GÖK (havadaki balon, 45 m aşağıda vadi, x≈200). Kar parçacıkları, kar şapkalı peribacaları, brülör alevi. Zamanlar ses PARÇASINA bağlı (P01–P11) |
| `en/story.js` | İngilizce: sahneleri Türkçe dosyadan alır |
| `metin_tr.json`, `en/metin_en.json` | Seslendirme parçaları |
| `mix.py` | Pumpkin 2 müziği + yeni efektler: `burner` (brülör), `wind` (yüksek rüzgâr), `laugh` (iki çan) |

Ses: Gemini Kore, tek model gemini-2.5-flash-preview-tts. İşler: `sunucu/tts_kuyruk/PUMPKIN3_TR.json`, `PUMPKIN3_EN.json`.
Motor yamaları: `video/pumpkin2/motor/` (patch'ler `engine/` içinde `patch -p0` ile uygulanır; `git apply` yol uyuşmazlığı verir).

Üretim (0,75 ölçek, 2 parça paralel, 2 çekirdek): 40 sn video ≈ 25 dk. TR: -14,1 LUFS, tepe -2,8 dB, siyah kare yok.
Teknik not: Gökte kaldırılan kamera için `frame()` içinde kamera yüksekliğine `lift` eklenir (CamPath anahtarları sabit kalır).
