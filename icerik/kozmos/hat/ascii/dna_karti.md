# ASCII Video DNA Kartı (Kozmos Lab)

İncelenen hesaplar (10.12.2026):
- **TikTok @ansenjeo**: 28,1K takipçi, 510K beğeni. Bağımsız geliştiricinin "hayalimdeki ASCII MMORPG" günlüğü. En iyiler: zincir zırh 551K, karakter ve gölge 294K, nehir 216K, karakter görünümü 208K, şelale 175K.
- **TikTok @ascii_gaming** (ASCII & PIXELS Gaming): 2,1K takipçi, 59K beğeni. Solo geliştirici, rahat/nostaljik ASCII oyunlar. En iyiler: gece yolunda araba 189K, "tamamı ASCII ile" 90K.

## Görsel dil
| Öğe | @ansenjeo | @ascii_gaming | Kozmos uyarlaması |
|---|---|---|---|
| Zemin | Simsiyah | Lacivert gece göğü, pembe ufuk | Dış sahneler lacivert-mor gökyüzü + göz kırpan yıldız, iç sahneler simsiyah |
| Karakter seti | Malzemeye göre özel: zincir zırhta `@$&8(`, çimende `,.'"`, suda beyaz `.:'` | Yoğun küçük glifler, `*` yıldız/kar | Her malzemenin kendi seti: beton `.:-=+*#%@`, su `.-~=`, çelik `.:oO0@$`, bakır `.:+*#`, çimen `,.'"`, direk `X+` |
| Yoğunluk | Yüksek, ~100 sütun, 3D sahne ışıkla gölgelenmiş | Çok yüksek, piksel hissi | 90 sütun × 96 satır (12×20 px hücre), ışık + kenar parlaması |
| Renk | Malzeme rengi, su beyaz-mavi, çimen yeşil | Sıcak sarı çizgiler, pembe ışık | Malzeme rengi + parıltı (bloom) + hafif vinyet |
| Hareket | Yavaş kamera, şelale/nehir parçacıkları, yüzeylerde kısa süre beliren semboller | 10 sn döngü, kayan yol | Yavaş yörünge kamerası, su parçacıkları, yüzeyde yanıp sönen `*+'^` |
| Arayüz | Üstte araç menüsü (CRAFT, sekmeler) | Köşede piksel HUD ($0, SCORE) | Üstte "KOZMOS//LAB" HUD + aktif sekme ([REZERVUAR] [BORU] [TÜRBİN] [JENERATÖR] [HAT]) + akan "güç: MW" sayacı |
| Metin | Ortada beyaz kalın başlık + küçük alt satır | Yok, açıklama altta | Ortanın altında başlık + bir cümle açıklama, etiket kutuları (CEBRİ BORU vb.) |
| Ses | Ambient / slowed+reverb müzik, seslendirme yok | Orijinal ses | Kodla ambient pad + sahneye göre su, gürleme, 50 Hz uğultu, kıvılcım, geçiş sesi; seslendirme yok |
| Süre | ~45 sn, 720×1280 | 10–18 sn | 43 sn, 1080×1920, 30 fps |

## Bizim farkımız (kopya değil)
- Onlar oyun geliştirme günlüğü yapıyor; biz ASCII'yi **tesis/sistem nasıl çalışır** anlatımı için kullanıyoruz.
- Geçişler kendi buluşumuz: hücreler rastgele sırayla `01#%@$` karmaşasından geçerek bir sonraki sahneye dönüşüyor.
- Kesit sahnesinde teknik çizim taraması (`\` ve `.`) ile mühendislik paftası hissi.

## Üretim hattı (ücretsiz, tamamen kod)
- `kaynak/engine.py`: numpy SDF raymarch → hücre başına ışık → malzeme glifi → PIL glif atlası → bloom.
- `kaynak/scenes.py`: sahneler (baraj dışı, kesit, türbin, jeneratör, iletim hattı, logo).
- `kaynak/render.py`: kurgu, geçiş, HUD, etiket, başlık; ffmpeg'e akıtır. 4 çekirdekte ~43 sn video ≈ birkaç dakika.
- `kaynak/audio.py`: tüm ses numpy ile sentezleniyor.
- Komut: `python3 render.py cikti.mp4` sonra `python3 audio.py ses.wav`, ffmpeg ile birleştir.

## Seri için konu önerileri (aynı motorla)
1. Rüzgâr türbini içi (dişli kutusu, jeneratör)
2. Su arıtma tesisi (çöktürme, filtre, klor)
3. Nükleer santral (reaktör, buhar, türbin)
4. Metro tüneli açan TBM makinesi
5. Güneş paneli fabrikası (silisyumdan panele)

Not: Plastik granül tesisi bu seride YOK; o konu 3D çizim sohbetinde, oranın tarzıyla yapılıyor.
