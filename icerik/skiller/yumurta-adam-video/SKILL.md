---
name: "yumurta-adam-video"
description: "Yumurta kafa (yumurta adam) stilinde, kodla, ücretsiz, sunucuda dikey hikâye videosu üretir: karakter, set, ışık, kamera, seslendirme, müzik, render, kontrol. 'yumurta adam videosu', 'yumurta stiliyle yap' dendiğinde."
---

# Yumurta adam videosu (kodla, ücretsiz, sunucuda)

Kaynak motor: GitHub `kodlaciz/yumurta-stili` (MIT; three.js + Canvas 2D + puppeteer; Remotion/Blender/AI video yok). Depo adı `yumurta-stil` DEĞİL, `yumurta-stili`.
Çalışılmış örnek (şablon olarak kopyala): `ekinciomer-ai/aesun` → `video/pumpkin2/` (Pumpkin 2: İstanbul'da Kaybolan Aslan, TR+EN, 3 set, 23.11.2026).
Ölçüm ve stil hedefleri: `yumurta-stili-analiz` skill'i (İs Odası dökümü + analiz betikleri). Önce onu oku.

## Kurallar (Ömer)
- Her iş sunucuda; Ömer'in bilgisayarına hiçbir şey kurulmaz. Dış depo önce tampon bölgede.
- Senaryo ve karakter onaylanmadan ses ve render alınmaz. Önce: senaryo tablosu (görüntü / TR / EN) + karakter sayfası → onay.
- Seri karakteri varsa (ör. Pumpkin: `icerik/animasyon_formatlari/.../*_KARAKTER.md`) önce kartı bul; stile uyarlarken ayırt edici işaretleri (saç, kıyafet rengi, aksesuar) koru, kafa beyaz kalır. Seri başka stilde ise hangi stille üretileceğini Ömer'e sor.
- Tek ses: bütün video aynı ses, aynı model. Karakter replikleri de aynı sesle (stilin kuralı).
- Telif: gerçek marka, logo, kişi yok; film karakterine benzeyen tasarım yok; müzik ve efekt kodla.
- Uzun işte kısa ara durum mesajı at (render saatler sürebilir).

## 1. Kurulum (tampon bölge)
```bash
mkdir -p ~/tampon && cd ~/tampon && git clone --depth 1 https://github.com/kodlaciz/yumurta-stili.git
cd yumurta-stili/engine && npm install          # Chrome: /usr/bin/google-chrome ya da CHROME_PATH
git apply <aesun>/video/pumpkin2/motor/toon_pumpkin.patch   # uzun saç, etek, bot, yanak, yele/kulak/burun, kuyruk, fular, simit, drop
git apply <aesun>/video/pumpkin2/motor/faces_full.patch     # karakter sayfasında tam boy (--full)
```
Deneme: `node render.mjs is-odasi --stills=0.5,27 --scale=0.5` (2 kare ≈ 11 sn).

## 2. Karakter
`stories/<ad>/story.js` içinde `export const LOOK = {...}`. Eklenen alanlar (patch):
`longHair:'#renk', hairLen`, `skirt`, `boots`, `blush`, `pattern:'hstripes', stripe`, `mane, ears, nose` (hayvan), `tail, tailSide`, `scarf, scarfY`, `drop` (gövdeyi indirip bacağı kısaltır: çocuk 120, tıknaz 150), `height` (m).
Hazır alanlar: `hat` (sarik, sarik-big, kulah, cook), `beard, mustache, cloth, trim, sash, apron, buttons, pocket, body:'robe'|'sit'`. Eldeki nesne: `propL/propR` (brush, trowel, lantern, scroll, pen, spoon, simit, simitYarim).
Sayfa: `node faces.mjs <ad> --full` → `out/faces_full.png` (her karakter × 11 ifade). Onaya bunu gönder.

## 3. Senaryo → parçalar
- Kalıp: paradoks kanca (ilk 5 sn'de 3-4 görüntü) → "Bakın," → kurulum → biri güler/itiraz eder → tırmanış → gündelik benzetme → son vuruş. Türkçe 2,4-2,9 kelime/sn.
- Metni 8-12 PARÇAYA böl (cümle ya da replik başına bir parça, P01..Pnn). Görüntüler kelimeye değil parçaya bağlanır: `P(k, oran)`. Böylece aynı story.js TR ve EN seste çalışır (EN klasörü: `export * from '../<ad>/story.js'; export const NAME = '<ad>-en';`).
- `metin_tr.json`: `{"parcalar": [["P01", "metin", parçadan_sonra_sessizlik_sn], ...]}` (gülme/an için 0,9 sn bırakılabilir).

## 4. Seslendirme (sunucu kuyruğu, ücretsiz)
- aesun deposuna `sunucu/tts_kuyruk/<KOD>.json` push → GitHub Actions sunucuda okur → `sunucu/tts_kuyruk/cikti/<KOD>__P01.mp3...` depoya geri yazılır (10-15 dk). Push yetkisi gerekir (`add_repo access:push`).
```json
{"kod":"X_TR","dil":"tr","motor":"gemini","ses":"kore","model_tercih":"gemini-2.5-flash-preview-tts","model_kilit":true,"yedek_motor":"google",
 "parcalar":[{"ad":"P01","ses":"kore","ton":"gizem","metin":"..."}]}
```
- Sesler: kadın/çocuk anlatıcı `kore`, tok erkek `charon`, `puck`. Tonlar: normal, anlatici, heyecan, fisilti, gizem, gerilim, soru, vurgu, sakin, komik, canli.
- `dil: en` İngilizce okutur. `yedek_motor: google` YALNIZ Türkçede (Chirp tr-TR sesidir).
- Kota: bir model dolunca kilitli iş durur ve parçalar eksik kalır. Eksik kalırsa BÜTÜN metni başka modelle baştan okut (iki ses karışmasın). Günlük: `sunucu/tts_kuyruk/cikti/gunluk.txt`. İş durumu: `gh api repos/ekinciomer-ai/aesun/actions/runs`.
- Çıktıyı al: `git fetch --depth=5 --filter=blob:limit=2m origin main && git checkout origin/main -- <mp3 yolları>`; kopyaladıktan sonra depodaki kopyaları sil (izlenmeyen mp3 `git pull --rebase`'i durdurur).
- Birleştir: `python3 -I video/pumpkin2/motor/parcalar.py <mp3_klasörü> <KOD> metin_tr.json stories/<ad>` → `voice/voice.wav`, `words.json` (her kelimede `part`), `env.json` (ağız).

## 5. Setler, ışık, kamera (story.js)
Şablon: `video/pumpkin2/story.js`. Setler x ekseninde ayrı (0, 200, 300); kamera hangi setteyse o set görünür (`camSet`).
- Dokular kodla boyanır (zemin, kabuk, yaprak, deniz); uzak manzara `vistaMat` panoraması (gün batımı, liman, uzak orman, uzak siluet kubbe+minare).
- Işık: set başına TEK anahtar ışık görüntüde (güneş, lamba) + soğuk dolgu. Güneşi kameranın ARKASINA/YANINA koy: kameraya doğru gelen güneş her şeyi siyah gösterir (ilk denemede orman kapkaraydı). Orman: Hemisphere ~2,3 + güneş 3,6 + huzmeler. Gün batımı: güneş karakterlerin arkasında, kenar ışığı + mor dolgu.
- Kamera anahtarları `{t, pos, look, fov, move:'whip', dur, creep, drift}`; `t` = kameranın VARDIĞI an. Sert kesme yerine whip (0,28-0,32 sn); setler arası whip otomatik whip pan olur. Darbe: `cp.kick(t)`.
- Karakter kartı kameraya döner; `castFrom(güneş_yönü, true)` gerçek gölge.

## 6. Kareler → taslak (motion kontrolü)
```bash
node render.mjs <ad> --stills=0.3,1.5,2.6,... --scale=0.5 --cols=10 --name=s1.jpg   # 10 kare ≈ 30-40 sn
```
Her vuruşu karede gör. Bu projede yakalananlar (tekrar kontrol et):
- Kamera bir ağacın/nesnenin İÇİNDE (siyah kare) → yakındaki nesneleri kamera yolundan çek.
- Çalı/kütük karakteri saklıyor (çalı yüksekliği ≤ 0,8 m; küçük karakteri kütüğün ARKASINA koyma, önüne koy).
- Karakter kadraj kenarında kesik (dikey kadrajda yatay görüş ~28°; 2,8 m'de yarım genişlik ~0,7 m) → karakterleri birbirine yaklaştır, kamerayı geri al.
- Koşan karakter kadrajdan çıkıyor → hızı düşür (≈2 m/s), kamerayı koşu başında çevir (`drift` ile).
- Kanca ağaç arkası: gövde kadrajın yarısını kapatmasın; karakter gövdenin AÇIK kenarından baksın.
- Son plan fazla geri çekilirse karakterler küçülür (son konum ~4,5 m).
Taslak video: `node render.mjs <ad> --scale=0.5` (38 sn ≈ 37 dk, ekran kartsız sunucuda).

## 7. Müzik ve efekt
`video/pumpkin2/mix.py` şablon: Re majör pentatonik kalimba + pizzikato bas + çıngırak, bölümler ilk 3 `whoosh` ipucundan. Efekt tipleri: whoosh, rise, birds, rustle, boom, tremble, horn, gulls, crowd, steps, snap, shimmer, evening. İpuçları story.js `CUES` (parçalara bağlı). Miks: müzik sesin 17 dB altı, konuşurken %45 kısık, `loudnorm I=-14 TP=-2.8` (AAC tepeyi yükseltir).
```bash
node render.mjs <ad> --cues && python3 -I ../stories/<ad>/mix.py ../stories/<ad>
```

## 8. Kontrol (yumurta-stili-analiz)
`olc.py` → `ozet2.py kareler.json planlar.json` (planlar = parça başlangıçları). Kabul: boş kare 0, her planda kontrast ≥ 0,57, sıcak pay ≤ %75, sabit kamera %1-7, itme ~%0,25-0,37/kare, -14 LUFS, TP ≤ -2,3. Sonra 1 fps kontak sayfasına ve her whip şeridine GÖZLE bak.
Pumpkin 2 taslağı: boş kare 0, kontrast 0,73-0,89, -14,0 LUFS, -2,7 dB. Orman yeşil olduğu için "soğuk pay" düşük çıkar; bu orman setinde normal.

## 9. Final render (ekran kartsız sunucu)
- Tam 1080 çözünürlük çok yavaş (~2,5 saat / 38 sn). 0,75 ölçekte çiz, iki çekirdekte iki parça paralel, sonra birleştir ve 1080×1920'ye büyüt:
```bash
node render.mjs <ad> --scale=0.75 --from=0 --to=19 --name=a &  node render.mjs <ad> --scale=0.75 --from=19 --name=b &
# bitince: video akışlarını birleştir, mix.wav'ı ekle, lanczos ile 1080x1920
ffmpeg -f concat -safe 0 -i liste.txt -i ../stories/<ad>/audio/mix.wav -map 0:v -map 1:a -vf scale=1080:1920:flags=lanczos -c:v libx264 -crf 17 -preset slow -c:a aac -b:a 256k -shortest final.mp4
```
- Süre (2 çekirdek, 0,75): 38 sn video ≈ 70-80 dk; whip kareleri 16 alt kare çizildiği için en pahalı kısım.
- Bekleme sırasında taslağı (yarım çözünürlük) Ömer'e gönder; final hazır oldukça gönder.

## 10. Kayıt ve teslim
- Üretim dosyaları aesun `video/<ad>/` (story.js, mix.py, metin json, OKU.md, karakter sayfası); onaylı metin `icerik/senaryolar/`.
- Yükleme Yöneticisi havuzu yalnız tanımlı kanalları kabul eder (`sunucu/havuz/yonetici.py` KANALLAR). Kanalı olmayan videoyu doğrudan Ömer'e gönder.
- Açıklama notu: "kodla üretilmiş animasyon; yapay zekâ seslendirme".