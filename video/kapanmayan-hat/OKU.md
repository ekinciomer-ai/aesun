# Kapanmayan Hat (yumurta kafa stili, dikey, 74 sn)
Senaryo ve karakterler onaylı (27.12.2026). Hedef kanal: Ömür Dediğin. Yayın, final izlendikten sonra onayla.
- Ses: Chatterbox "Charon Klon", 4 okumadan seçildi (`ses_birlestir.py`), iş akışı `hikaye_chatterbox.yml`.
- Müzik: Müzik Üret `kapanmayan_hat_1`. Karışım: `mix.py` (-14 LUFS). Efektler kodla.
- Motor yamaları sırayla: pumpkin2/motor/toon_pumpkin.patch, faces_full.patch, motor/toon_telefon.patch. Çizim 0,75 ölçek, 1080x1920'ye büyütme.
Açıklama notu: kodla üretilmiş animasyon; yapay zekâ seslendirme.

## Hibrit sürüm (Ömer 27.12.2026: "telesekreter sesini ekle, anne konuşsun, videoyu hibrit yap, tek yumurtadan ilerleme")
- Stiller: 3B telefon, kâğıt eskiz liste, yumurta kafa, siluet, suluboya (anne), çizgi roman, ince kalem ev kesiti, kâğıt kesik. `hibrit/kisi.js`: aynı üç kişi her stilde (yeniden kullanılabilir).
- Akış: `metin_ek.json` -> `hikaye_chatterbox.yml` (metin=metin_ek) -> `secim.json` -> `zaman_kur.py` -> `mix2.py` -> yumurta kareleri (`hibrit/yumurta_story.js`, `hibrit/kareler/`) -> `/home/claude` kökünde `python3 -m http.server 8140` -> `hibrit/bak.py` (kare denemesi / `--video`).
- Anne sesi: Chatterbox, `cb_kadin_enerjik` referansı, telefon hattı süzgeci. A2 aynı kaydın son cümlesidir.
