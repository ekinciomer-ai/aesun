# Dinlere göre ölü defni — 1. bölüm İslam (deneme, iki stil)

Seri: Antik Stüdyo inanç-tarih, 12 bölüm (1–7 tek inanç, 8–12 karşılaştırma). Ölü bedeni hiç gösterilmez; yazı/hat yok.

| Dosya | Ne |
|---|---|
| `story.js` | 1. bölüm tam sürüm, yumurta kafa AÇIK TEMA (5 set: kabristan, ev, yıkama, musalla, menü taşları), P01–P10 |
| `story_deneme_gunbatimi.js` | İlk deneme (gün batımı, P01–P02) |
| `metin_tr.json` | Tam bölüm parça listesi ve sessizlikler |
| `motor/toon_basortu_yuruyus.patch` | Motora başörtüsü (`hat:'basortu'`) ve yürüme döngüsü (`walk` faz, `walkDir` 0 önden / ±1 yandan, `stride`) |
| `kagit/ortak.js`, `kagit/karakterler.html` | Kâğıt kukla kütüphanesi ve karakter sayfası (eklemde pirinç çivi) |
| `kagit/sahne.html`, `kagit/kaydet.py` | Kâğıt animasyon sahnesi (Canvas 2D, `__setTime`) ve kayıt (`python3 kaydet.py words.json --video çıkış.mp4`) |
| `mix.py` | Kodla müzik: Re minör pad, drone, rüzgâr, kuş, whoosh; -14 LUFS |
| `metin_tr_deneme.json` | P01–P02 parça listesi (parcalar.py için) |

Ses: `sunucu/tts_kuyruk/tamam/OLUM_ISLAM_TR.json` (Gemini, Charon, tüm bölüm P01–P10).

## 04.12.2026
Ömer yumurta kafa + açık temayı seçti. Tam bölüm: 52,8 sn, 0,75 ölçekte 2 parça (~25 dk, 2 çekirdek) + lanczos 1080×1920, -14,8 LUFS, tepe -2,4 dB.
P10 sıradaki bölümü Hinduizm olarak duyurur → seri sırası: 1 İslam, 2 Hinduizm.
