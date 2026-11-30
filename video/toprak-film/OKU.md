# Toprak Uğruna — tam film (yumurta kafa stili, 16:9, açık tema, ~31 dk)

Senaryo v2 (onaylı, 30.11.2026): Fragman → Dosya 1 Bayram Sabahı → Dosya 2 Sahte Barış → Mahkeme finali (geri sar + kararlar) → izleyiciye soru.
- `plan.json`: 393 satır {i, sahne, kar, metin}. Sesler `video/toprak-pilot/ses_v2/` işlerinden (Vox, `ses_pilot_vox.yml`), dosya adı `v2_###.mp3`.
- `ses_kur.py <mp3 klasörü>` → `voice/voice.m4a`, `words.json` (part = L###), `env.json`.
- `story.js`: 17 set (avlu, ahır, 3 iç mekân, köy, dere, tarla, ova, meydan, kahve, cami, sokak, berber, mahkeme, kepçe yangını, barış odası), 24 karakter,
  otomatik kamera (sahne başında geniş, konuşana yakın, "!" ve kilit kelimelerde ani zoom + flaş), haber bülteni katmanı (CANLANDIRMA, alt bant, isim etiketi,
  başlık kartları, GERİ SAR, karar kartı + damga, nesne kartları: sandıktaki kâğıt, 400.000 TL, 33 dakika sayacı, soru kartları).
- `mix.py`: sahne türüne göre kodla müzik + efekt, -14 LUFS. `motor/yatay.patch`: 16:9, yatay altyazı, tüfek eşyası, başörtüsü (yazma).
- Render: `yumurta_render_yatay.yml` proje=toprak-film, scale=0.75, parca=40 (24 fps).
