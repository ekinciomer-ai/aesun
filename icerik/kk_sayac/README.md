# Kara Kutu · Sayaç (40 bölüm, günde 2, 20 gün)
Konuşmasız, tek sorulu, sayaçla ilerleyen dikey Short serisi. Tamamı kodla üretilir, maliyeti yoktur.

- `bolum.js`: 40 bölümün verisi (soru, sayılar, başlık, açıklama, kaynak)
- `motor.js`: 6 sahne tipi. F fren, D düşüş, Y yarış, G süzülüş, B kuleler, V su/derinlik
- `ses.py`: müzik ve efekt sentezi · `hepsi.sh`: 40 videoyu üretir · `kart.js`: havuz kartları

Kurulum: `npm i @napi-rs/canvas`, Python numpy, ffmpeg, Archivo Black yazı tipi. Sıra: `mkdir -p ses out kart; node motor.js ev > ev.json; python3 ses.py; ./hepsi.sh; node kart.js`.

Kurallar (Ömer, 26.12.2026): canlı varlık gösterilmez, konuşma/söylenme yok, aynı sahne tipi art arda gelmez, her sayı hesapla ya da kaynakla doğrulanır.
