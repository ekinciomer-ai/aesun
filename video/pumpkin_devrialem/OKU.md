# Pumpkin: 80 Günde Devriâlem

Hibrit, tamamen ücretsiz üretim. Sezon: 10 bölüm. Bölüm 1 bitti (TR, 43 sn, 1080x1920, -14 LUFS).

| Katman | Araç | Dosya |
|---|---|---|
| Kapadokya uçuşu | Kendi C ışın motorumuz (gölge, ortam kapanması, su yansıması) | `motor/foto.c` |
| Ayasofya, balon, simit tezgâhı, dönen dünya | three.js (ekran kartsız, SwiftShader) | `motor/istanbul.js`, `balon.js`, `tezgah.js`, `dunya.js` |
| Sahne geçişleri | ASCII harfler | `b01/film.js` içinde `ascii()` |
| Karakterler | yumurta-stili `Toon` (Pumpkin, Limon, Pamuk, Hasan Dede) | `b01/film.js` |
| Ses ve müzik | VoxCPM2 `kadin_enerjik` + sentez | `b01/mix1.py` |

Sıra: `i4.json` (sabit katmanlar), `hazir.sh` (uçuş kareleri), `zaman1.py ses`, `cek1.mjs video`, `mix1.py`, ffmpeg birleştirme.
Süreler (2 çekirdek): Kapadokya uçuşu ~28 dk, İstanbul uçuşu ~4 dk, dünya ~2 dk, kurgu ~3 dk.
Harita verisi: Natural Earth (world-atlas), kamu malı. `geo.js`: `npx esbuild kaynak.js --bundle`.
