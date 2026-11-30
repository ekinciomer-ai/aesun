# Toprak Uğruna — örnek bölüm (pilot), yumurta kafa stili, yatay 16:9

Senaryo: Lexara'dan iki Yargıtay ceza kararı (isimler/yerler değiştirildi). Bu klasör yalnız açılış + bahçe sahnesinin pilotu (~70 sn).
- `story.js` setler: bayram sabahı köy avlusu (taş ev, ahır cephesi, çeşme, kurbanlık koç) ve ahırın karanlık içi. Karakterler: Durmuş Ağa, Osman, Mahmut, komşu, çocuk.
- Haber bülteni / magazin katmanı (`overlay`): CANLANDIRMA etiketi, ŞÜPHELİ alt bandı, DOSYA 1 başlık kartı, Yargıtay belgesi + fosforlu kalem, isim etiketleri, kayan bant + saat, DEVAM EDİYOR.
- `parcalar.json`: parça → senaryo satırları (satirlar.json `ad` = Ses Atölyesi iş adı).
- `ses_kur.py <mp3 klasörü>`: satır seslerini birleştirir → `voice/voice.m4a`, `words.json`, `env.json`.
- `mix.py`: kodla üretilen telifsiz müzik + efekt, -14 LUFS.
- Motor ekleri: `motor/yatay.patch` (16:9 `?ar=169`, yatay altyazı, `tufek` eşyası). pumpkin2 yamalarından sonra uygulanır.
- Render: `.github/workflows/yumurta_render_yatay.yml` (proje=toprak-pilot).
