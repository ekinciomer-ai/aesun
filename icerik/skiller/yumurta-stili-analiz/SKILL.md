---
name: "yumurta-stili-analiz"
description: "Yumurta kafa stili (kodlaciz/yumurta-stili) kısa videoyu kare kare çözer; ışık, ses, geçiş, efekt, kamera reçetesi ve analiz betikleri. 'yumurta stili', 'kare kare analiz', 'İs Odası gibi' dendiğinde."
---

# Yumurta kafa stili: kare kare analiz ve üretim reçetesi

Bu skill iki iş yapar:
1. **Döküm:** Örnek video "İs Odası"nın (38,8 sn, 1080×1920, 30 fps, 1.165 kare) bütün aşamalarının ölçülmüş dökümü: plan plan kamera, ışık, renk, geçiş, efekt ve ses. Yeni bir video bu sayılara göre kurulur.
2. **Yöntem:** Herhangi bir dikey videoyu (bizim render'ımız ya da bir referans) aynı şekilde kare kare ölçen 3 betik, kontak sayfası komutları ve gözle kontrol listesi.

## Kaynak ve kurallar

- Araç: GitHub `kodlaciz/yumurta-stili` (MIT lisans, 23.11.2026'da yayınlandı, yıldızı az). Önce sunucudaki **tampon bölgede** denenir, sonra sistemlere alınır. Depo adı `yumurta-stil` değil, `yumurta-stili`.
- Depo içinde: `SKILL.md` (üretim hattı), `STIL_KITABI.md` (10 referans Short'tan ölçülmüş sayılar), `analiz/` (7 rapor), `engine/` (three.js + Canvas 2D + puppeteer), `engine/audio/mix.py` (numpy ile sentez müzik ve efekt), `stories/is-odasi/` (örnek), `ornek/is-odasi.mp4`.
- Bütün iş **sunucuda** yapılır; Ömer'in bilgisayarına hiçbir şey kurulmaz.
- Referans videolar yalnızca ölçüm içindir: yüklenmez, karesi kopyalanmaz, kanal adı söylenmez. Hikâye, karakter ve ses bizim. (Telif / yayın yasağı riskine karşı.)
- Gerekenler: `ffmpeg`, Python 3 + `numpy` + `opencv-python-headless`. Kurulum: `pip install --break-system-packages numpy opencv-python-headless`.
- Her betik indirilen dosyalardan ayrı bir klasörde durur; `python3 -I` ile çalıştırılır.

---

## 1. İs Odası: plan plan döküm

Zamanlar sn. Her görsel olay bir kelimeye bağlı (`W('kelime')`); ses değişirse her şey kendiliğinden yeniden hizalanır. Ses: 96 kelime, 38,28 sn, **2,51 kelime/sn**, en uzun boşluk 0,26 sn (0,3 sn'yi geçen boşluk yok).

| # | Zaman | Söz | Görüntü | Kamera (giriş hareketi, süre, itme) | Işık / renk (ölçülen) | Efekt | Ses efekti |
|---|---|---|---|---|---|---|---|
| 0 | 0,00–1,64 | "Mimar Sinan, koca…" | Sinan yakın plan, elinde tüten cam kandil (3B el), kandile bakıyor | Alçak açı, fov 50, itme %0,28/kare + yana kayma 0,05 | Kontrast 0,85; kandil anahtar ışık; sıcak %39 / soğuk %51 | Kandil alevinden ince duman (n 70, size .1) | Kandil cızırtısı yatağı (0–22,98, çok kısık) |
| 1 | 1,64–4,42 | "…camiyi temiz tutmak için bütün dumanı" | Geri çekil ve yukarı bak: kubbe, iki kandil halkası, Sinan kadrajın altında küçük | **Süzülme** 0,85 sn, fov 50→62 | Kontrast 0,61; kubbe pencerelerinden ay huzmeleri | Her ikinci kandilden duman, kapıya doğru akış | — |
| 2 | 4,42–5,78 | "tek bir odaya hapsetti." | Dumanla birlikte yukarı uçuş, kapının üstündeki küçük oda (ızgaralı) | Süzülme 1,25 sn, fov 38; kamera dumanın **yanında**, içinde değil | Kontrast 0,38 (düz) | Duman odaya giriyor; "hapsetti"de **asma kilit** pop (backOut, 12 ışınlı patlama 5 kare) | `rise` 3,17'de 1,25 sn (hava kabarır, kesilir) + `lock` 4,97 (klik, tok vuruş, metal çınlama) |
| 3 | 5,78–8,86 | "Bakın, Süleymaniye'yi geceleri yüzlerce…" | Kandil halkası yakın, arkada çizgili kemer | **WHIP** 0,32 sn (kare 167–172, 6 kare bulanık), fov 50 | Kontrast 0,63 | Hareket bulanıklığı 16 örnek | `whoosh` 5,46 (görüntüden 0,14 sn önce) |
| 4 | 8,86–10,04 | "ve her biri durmadan" | Kandil halkası boyunca kayma, kubbeye dönüş | Süzülme 2,6 sn, fov 54, itme %0,14 | Kontrast 0,50 | Lens bulanıklığı süzülme sırasında **kapanıyor** (sonraki plan kubbe) | — |
| 5 | 10,04–12,08 | "is çıkarıyordu." | Kubbeye dik bakış (tepe madalyonu) | Süzülme 1,2 sn, fov 62 | Kontrast 0,49 | — | — |
| 6 | 12,08–14,66 | "Ustalar gülüyor: Kubbe kararınca boyarız…" | İskelede iki usta, biri kahkahayla | Süzülme 1,0 sn, fov 45 | **Kontrast 0,30 (en düz plan)** | Kahkaha çizgileri, ağız 13 Hz açılıp kapanma, öne-arkaya sallanma | `laugh` 11,53 (1,93 sn) |
| 7 | 14,66–17,60 | "Ama Sinan pencereleri ve kapıları…" | Sinan pencere önünde; panjurlar açılıyor; dışarıda gece şehir manzarası | Süzülme 1,15 sn, fov 43. **Kusur:** 13,90–14,40 arası 12 kare boş lacivert duvar üzerinden geçiş | Kontrast 0,79; pencerede ay parlıyor | Panjur açılışı | `shutters` 14,36 (3 tahta vuruşu, 0,13 sn arayla) |
| 8 | 17,60–20,32 | "…içerideki hava hep aynı yöne akıyor." | Geniş salon, pencerelerden kapıya rüzgâr şeritleri | Süzülme 1,6 sn, fov 56 (16,43–16,67 hızlı yana kayma, 8 kare bulanık) | Kontrast 0,54 | 5 beyaz rüzgâr şeridi (ribbon), toz zerreleri | `wind` 16,40 (3,2 sn) |
| 9 | 20,32–22,60 | "Kandillerin isi kubbeye değil, ana kapının üstündeki küçücük…" | Duman kapıya akıyor | Süzülme 1,4 sn, itme **%0,72/kare** (videonun en hızlısı) | Kontrast 0,46; duman kareyi pusa boğuyor | Yoğun duman | `wind` 18,92 (3,8 sn) |
| 10 | 22,60–22,98 | "odaya sürükleniyor." | Küçük oda, duman ızgaradan giriyor | Süzülme 2,0 sn, fov 40 | Kontrast 0,41 | — | — |
| 11 | 22,98–25,22 | "Tıpkı mutfaktaki dumanın…" | **Tek sert kesme** → mutfak: aşçı, tencereden pencereye duman | **KESME** kare 690 + **2 kare beyaz flaş (0,35)** | Kontrast 0,75; gündüz, sıcak %55 | Duman şeridi kesmenin iki yanında **aynı ekran yüksekliğinde** (hareket eşlemesi) | `cut` (90 Hz tok vuruş) + `simmer` (fokurdama) |
| 12 | 25,22–25,74 | "…açık pencereyi bulması gibi." | Pencere, dışarıda boyalı bahçe-koy panoraması | Süzülme 1,4 sn | **Sıcak %78** (sınır %75) | — | — |
| 13 | 25,74–29,40 | "Aylar sonra o oda kapkara. İs kazınıyor…" | İs odası: Sinan kandil tutuyor, işçi duvarı kazıyor | **WHIP PAN** 0,3 sn (kare 764–772). **Kusur:** 768–769 iki kare boş mor | Kontrast 0,89; soğuk %75; Sinan'ın kandili tek anahtar ışık | "kapkara"da **darbe sarsıntısı** (7 kare), işçide ter damlası, Sinan şaşkın ifade; kazırken is parçacıkları | `whoosh` 25,42; `boom` 26,91; `scrape` 28,02 |
| 14 | 29,40–30,44 | "…zamk ve suyla karıştırılıyor." | Kazan yakın, çubukla karıştırma (3B kol), kandil önde bulanık | Süzülme 1,0 sn, fov 46 | Kontrast 0,86 | Ön plan nesnesi lens bulanıklığıyla | `stir` 29,20 |
| 15 | 30,44–33,46 | "Ve ortaya çıkan mürekkep o kadar dayanıklı…" | Hattat masada; pencere kafesinin gölgesi duvarda; masa lambası | **WHIP PAN** 0,32 sn (kare 907–911). **Kusur:** 3 kare boş / kararmış | Kontrast 0,85; alçak güneş kafesten sıcak desen | Güneş `map` ile kafes gölgesi | `whoosh` 30,12; `pen` 30,46 (6,4 sn) |
| 16 | 33,46–37,12 | "…yüzyıllarca solmayan yazılar yazılıyor. Yani duman kaybolmadı." | Kâğıda iniş: kalem ucu kıvrımlı çizgi çiziyor (3B el kalemi gerçekten tutuyor) | Süzülme 1,6 sn, fov 40 | Parlak %36 (kâğıt) | Lambanın dumanı yükselip **kâğıttaki çizginin üstüne iniyor** | — |
| 17 | 37,12–38,83 | "Sadece yazıya dönüştü." | Kâğıt çok yakın; duman, mürekkep çizgisine dönüşüp kayboluyor | Süzülme 1,3 sn, fov 36, itme %0,30 | Parlaklık 0,96 (beyaz kâğıt doldurur) | Duman sönümü (`fade`) | `shimmer` 37,52 (D majör çan) + müzikte çözülme akoru |

### Kanca (ilk 5,6 sn) = 4 görüntü

Kandil (0–1,6) → kubbe (1,6–4,4) → dumanla uçuş (3,2–4,4) → kilitlenen oda (4,4–5,6). İlk karede karakter ana nesneyle (kandil) bir şey yapıyor. Kanca bir paradoks: "temiz tutmak için bütün dumanı hapsetti".

### Anlatı kalıbı

Paradoks kanca → "Bakın," + kurulum → biri gülüyor (tırnaklı replik) → mekanizma (pencere/kapı → hava akışı) → **gündelik benzetme tam sert kesmede** ("Tıpkı mutfaktaki…") → tırmanış (oda kapkara → kazı → karıştırma → mürekkep) → son vuruş: görsel metafor (duman çizgiye dönüşüyor).

---

## 2. Ölçülen sayılar (bütün video)

| Ölçüm | İs Odası | Referans aralığı (10 Short) |
|---|---|---|
| Orta parlaklık | 0,288 | 0,16 (gece) – 0,57 |
| Karanlık uç p5 | 0,108 (saf siyah yok) | 0,04 – 0,21 |
| Kontrast p95−p5 | 0,66 (p10 0,37 / p90 0,88) | 0,57 – 0,81 |
| Parlak piksel (>0,92) | %2,7 | %0,1 – 5,2 |
| Doygunluk C* p90 | 47 | 30 – 77 |
| Sıcak / soğuk pay (doygun pikseller) | %30 / %56 | sıcak %18–74, soğuk %26–68 |
| Sabit kamera | %2,5 | %1 – 7 |
| İçeri itme olan kare | %80 (çekme %14) | %45 – 76 |
| İtme hızı medyan | %0,31/kare | %0,25 – 0,37 |
| Yana kayma | medyan 4,1 px/kare, p90 66 | p90 6 – 17 (whip'ler hariç) |
| Sert kesme | 1 (+2 kare beyaz flaş) | 0 – 2 |
| Whip | 3 (6–9 kare, 16 örnek hareket bulanıklığı) | 5–9 karelik hızlı zoom/süzülme |
| Darbe sarsıntısı | 2 (kilit 5,00; kapkara 26,90) | — |
| Ses | -13,9 LUFS, LRA 3,0, gerçek tepe -1,9 dBTP | hedef -14 LUFS / TP -2,3 |
| Ses / yatak farkı | 14,5 dB (ses -16,6, müzik+efekt -31,1 dBFS RMS) | müzik ~17 dB, efekt ~11 dB altında |

---

## 3. Üretim reçetesi (aşama aşama)

### Kamera (`engine/src/camera.js`)
- Kamera **hiç durmaz.** Her bekleyiş fov'u kare başına `creep` % küçültür (0,10–0,30; varsayılan 0,25) ve yana kayar (`drift` 0,12, her planda yön değişir; bakış noktası da %85 kaydığı için yörünge değil **truck** olur).
- Geçiş türleri:
  - **Süzülme (glide):** smootherstep (6x⁵−15x⁴+10x³). Süre 0,85–2,6 sn. Önceki planın `creep` birikimi süzülmeye devreder; sıçrama olmaz.
  - **Whip:** 0,30–0,32 sn, cubic in-out. Görüntü 16 alt-kareyle bulanıklaştırılır (`blur: 16`; 8 örnek hayalet kopya bırakır). Setler arası mesafe 30 m'den büyükse **whip pan** olur: ilk yarıda A setinde 75° dönüş, ikinci yarıda B setinde ters dönüşle iniş.
  - **Kesme:** videoda en fazla 1–2. İs Odası'nda tek kesme benzetme cümlesinde, 2 kare 0,35 beyaz flaşla.
- **Darbe (`cp.kick`):** 7 kare, her karede işaret değiştiren, sönen sarsıntı (genlik 0,05 × amp, dikeyde 0,6 katı, hafif yatış). Kelimenin vuruşuna +0,03–0,05 sn.
- fov aralığı: yakın 36–46, orta 49–54, geniş/kubbe 56–62.

### Işık (sahne başına TEK anahtar ışık, görüntüde)
| Set | Anahtar | Dolgu | Not |
|---|---|---|---|
| Salon (gece) | 6 sıcak PointLight `#ffca7c` 9, decay 1,6, 12 m kesim → sıcak **havuzlar** | Hemisphere `#8a92ee` / `#554680` 1,8 (gece ortam rengi) | Ay: SpotLight `#a3b8ff` 3, decay 0, gölgeli; 6 kubbe penceresinden ay huzmesi (beam strength .17); kapı duvarına alttan sıcak ışık (17) |
| Mutfak (gündüz) | DirectionalLight güneş `#ffd89c` 3,7, sadece pencereden (duvar gölge atar) | Hemisphere `#d4dcff` / `#a096b8` 2,65 → gölge mavi-mor, kahverengi değil | Ocak ateşi PointLight `#ff8a3a` 4; pencereden ışık konisi |
| İs odası | Sinan'ın elindeki kandil (light 12, range 10, decay 1,2, gölgeli, halo .52) | Mavi ızgara (HDR .34/.5/1.12) | Duvar `#5a4e80` (is: koyu mor, asla siyah değil) |
| Hattat | Alçak güneş, kafes `map` (gobo) ile duvarda desen | Masa lambası | Kâğıt ışıktan etkilenmeyen krem malzeme |

- Işık veren her şey **beyazdan parlak** (alev `setRGB(3.3, 2.05, .6)`); yalnızca bunlar hale yapar. Beyaz kafa hale yapmaz.
- Hale geniş ve düz: 20 px ötede 0,50, 40 px ötede 0,36 (referans 0,45 / 0,37).

### Renk düzeltme (set başına `look`)
| Set | sat | lift (r,g,b) | bloom | vignette | tint |
|---|---|---|---|---|---|
| Salon | 1,20 | .108 .092 .175 | .85 | .26 | 1 .98 1.02 |
| Mutfak | 1,55 | .098 .090 .150 | .70 | .20 | 1.03 1 .95 |
| İs odası | 1,24 | .115 .100 .200 | .90 | .12 | .95 .95 1.08 |
| Hattat | 0,96 | .105 .095 .140 | .80 | .12 | 1.04 1 .94 |

- `lift` = en koyu ton (lacivert/mor); saf siyah olamaz. Kafa tonu: kart rengi = `FACE / GRADE`.
- Lens bulanıklığı (`coc`): yakın planda 6–8 px, ayrıntıda 12 px, geniş planda 0–3. Odak bir sonraki plana dönerken **kapatılır**.

### Efektler (`engine/src/fx.js`, `props.js`)
- **Duman:** açık sıcak gri `#b9adb8`, nokta n 80, size .5, alpha .3, dalgalı yol (bezier lamba → orta → hedef). Koyu duman gece arka planında kaybolur.
- **Toz zerreleri:** additive, `near` sönümü (lense yakın olan beyaz leke olmasın), her sette ayrı küme.
- **Rüzgâr şeridi:** `ribbon`, 5 adet, pencereden kapıya.
- **Işık huzmesi:** `beam` (r0 .5 → r1 1,7, strength .13–.17).
- **Kart efektleri (layer 1):** asma kilit (backOut pop), 12 ışınlı patlama; kahkaha çizgisi, ter damlası, is lekesi.
- **Son metafor:** dumanın yolu `ramp` ile kâğıttaki çizginin eğrisine karışır ve `fade` ile söner.

### Karakter
- Kafa saf beyaz, dış çizgi mürdüm `#2a1a2c`, alt tarafta üstün ~3 katı kalın. Gözler kapak çizgisinden sarkan yarım daire, aralık kafa genişliğinin %28'i.
- Oynamayan karakter kıpırdamaz. Göz kırpma 0,9–2,4 sn'de bir, 4 kare; her ifade değişimi bir kırpmanın içinde. Hareket kelimeden 2 kare önce.
- İfade her vuruşta değişir (İs Odası: işçi worried → surprised + ter → focused (kazırken) → smile (karıştırırken)).
- El 3B nesneye dokunuyorsa kol `Arm3D` (kandil, karıştırma çubuğu, kalem).

### Altyazı (`captions.js`)
- Tek kelime (≤3 harfli kelime sonrakiyle birleşir, toplam ≤14 karakter). Yükseklik %70, boyut 74 px (1080 genişlikte), Segoe UI Black (Arial Rounded'da ğ/ş yok).
- Beyaz dolgu, `#140c1c` kontur (boyutun %20'si), yumuşak gölge. Her kelime 2 kare %106'dan %100'e "pop".

### Ses (`engine/audio/mix.py`, hiç örnek dosya yok, tamamen numpy)
- **Müzik:** Hicaz (Re), 100 bpm. Ud benzeri Karplus-Strong pluck her 2 vuruşta bir, motif D–Eb–F#–Eb–D–C–Bb–A; def "dum" her 4 vuruşta (ölçülen: tam 2,40 sn arayla), "tek" 2. vuruşta ve ara vuruşta.
- Bölüme göre değişir: salon tam düzen + D2 dron; mutfakta ek A3 pluck; **is odasında melodi susar**, sadece davul + A1 dron (ölçülen: yatağın %82'si alçak bant); hattatta hafif düzen + D3 dron (tiz %51, kalem cızırtısı). Son 1,4 sn D–A–D–F# çözülme akoru.
- Bölüm sınırları ilk 3 `whoosh` cue'sundan ve `cut`tan okunur; ek savrulma sesi için `rise` kullanılır.
- **Efektler (cue → sentez):** whoosh (0,45 sn bant gürültü sin² zarf), rise (kabarıp kesilen hava), lock (klik + 150 Hz tok + 860/1730/2950/4410 Hz çınlama), shutters (3 tahta vuruşu), wind (0,7 Hz dalgalanan), cut (90 Hz tok), simmer (fokurdama), boom (48 Hz düşen sinüs), scrape (5/sn kazıma), stir (1,1 Hz), pen (7/sn cızırtı), shimmer (D majör çan), lamps (kısık cızırtı yatağı), laugh.
- Efekt vuruşları kelimeye bağlı ve ölçümde tam oturuyor: lock 4,97, shutters 14,36, cut 22,98, boom 26,91 (fark 0,00 sn). Whoosh görüntüdeki bulanıklıktan 0,14–0,27 sn önce başlar.
- **Miks:** müzik sesin 17 dB altında, ses varken %45 daha kısılır (ducking); efektler ~11 dB altında; son 0,3 sn fade; `loudnorm I=-14 TP=-2.3 LRA=11`. AAC 256k.
- Seslendirme: TTS çıktısında boşluklar `bosluk_kes.py` ile kısaltılır (cümle sonu .22, virgül .14, iç .09 sn), sonra `atempo` (örnekte ×1,3), hedef Türkçe 2,4–2,9 kelime/sn.

---

## 4. Örnek videoda bulunan kusurlar (bizim videomuzda tekrarlanmasın)

| Kusur | Nerede | Neden | Çözüm |
|---|---|---|---|
| Whip pan ortasında 2–3 kare **boş mor/lacivert** | 25,60–25,63 (kare 768–769), 30,20–30,30 (kare 906–909) | Whip pan setin dışına, boş arka plana dönüyor | Dönüş açısını küçült (75°→45°) ya da dönüşü sette duvar/desen kalacak yöne yap; ara karelerde arka plana desenli panorama koy. Kontrol: `ozet2.py` "boş kare" uyarısı 0 olmalı |
| Süzülme boş duvar üzerinden geçiyor (12 kare konu yok) | 13,90–14,40 (iskele → pencere); 16,43–16,67 (pencere → salon, 3 kare karanlık duvar) | İki plan arası yol düz, desensiz duvara bakıyor | Yolu kandil halkası / desenli duvar görecek şekilde eğ ya da süreyi kısalt (≤0,8 sn) |
| Düz ışık planları (kontrast <0,57) | Ustalar 0,30; oda 0,38; kubbe-duman 0,46–0,50 | Duman pusu ve dolgu ışığı fazla | Plan başına kontrast ≥0,57; duman planında kamerayı akışın yanına al, iskelede anahtar ışığı güçlendir |
| Sıcak tek renk | Mutfak pencere planı %78 | Turuncu ahşap + sıcak güneş | Pencere çevresine soğuk renk (mavi çini/yeşil panjur kadrajda) |
| Gerçek tepe -1,9 dBTP (hedef -2,3) | Final AAC | AAC kodlama tepeyi yükseltiyor | loudnorm'da TP -2,8 ver |

---

## 5. Yöntem: herhangi bir videoyu kare kare analiz etme

Sırayla, sunucuda:

```bash
mkdir -p ~/analiz/kod ~/analiz/cikti        # betikler kod/'a, video ayrı klasöre
# 1) Teknik bilgi
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height,r_frame_rate,nb_frames,duration,sample_rate,channels -of compact VIDEO.mp4
# 2) Kare kare ölçüm (1.165 kare ≈ 1 dk)
python3 -I ~/analiz/kod/olc.py VIDEO.mp4 ~/analiz/cikti/kareler.json
# 3) Özet: genel sayılar + kamera + geçişler + plan bazlı uyarılar (planlar.json isteğe bağlı)
python3 -I ~/analiz/kod/ozet2.py ~/analiz/cikti/kareler.json [planlar.json]
# 4) Ses: loudness, sonra ses/yatak ayrımı ve olaylar (ses kanalı yoksa '-')
ffmpeg -nostats -i VIDEO.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -A14 Summary
ffmpeg -v error -i VIDEO.mp4 -ac 1 -ar 48000 ~/analiz/cikti/final.wav -y
python3 -I ~/analiz/kod/ses.py ~/analiz/cikti/final.wav [voice.wav|-] [words.json|-] [cues.json|-]
# 5) Gözle: saniyede 1 kare, 10'arlı sayfalar
for p in 0 1 2 3; do ffmpeg -v error -y -ss $((p*10)) -t 10 -i VIDEO.mp4 -vf "fps=1,scale=216:384,tile=5x2" -frames:v 1 sayfa$p.jpg; done
# 6) Her geçiş / darbe için kare şeridi (ozet2'nin verdiği kare numaralarıyla, 3 kare önce, 3 kare sonra)
ffmpeg -v error -y -i VIDEO.mp4 -vf "select='between(n\,BAS\,SON)',scale=180:320,drawtext=text='%{n}':x=4:y=4:fontsize=18:fontcolor=yellow,tile=8x2" -vsync 0 -frames:v 1 serit.jpg
```

Kare şeritlerini ve sayfaları Read ile **tek tek aç ve bak**. Sayıların göremedikleri (`SKILL.md` depo kontrol listesi): altyazının yüzü kapatması, kadraj kenarında kesik karakter, lense yapışık lamba, koyu zemin üstünde koyu duman, kesik şapka/nesne, elin bir yerde nesnenin başka yerde olması, düz renkli pencere, planın son saniyesinde kadrajdan kayan figür, ışık kaynağı görünmeyen set, şapka altında kaybolan kaş, titreyen kasa (aynı düzlemde iki yüzey), iki konum arasında zıplayan nesne.

Rapor şablonu: (1) teknik bilgi, (2) bölüm 1'deki gibi plan tablosu (zaman, söz, görüntü, kamera, ışık, efekt, ses), (3) bölüm 2'deki gibi sayılar ile referans aralığı, (4) kusur tablosu ve çözümü.

### olc.py

```python
"""Kare kare ölçüm: parlaklık, kontrast, doygunluk, sıcak/soğuk, parlak piksel, kesme, kamera hareketi, bulanıklık."""
import sys, json, cv2, numpy as np

src, out = sys.argv[1], sys.argv[2]
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
rows, prev_gray = [], None
lk = dict(winSize=(21, 21), maxLevel=3, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 30, .01))
i = 0
while True:
    ok, f = cap.read()
    if not ok:
        break
    small = cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA)
    # altyazı bandını (yüksekliğin %62-78'i) ışık/renk ölçümünden çıkar
    band = np.ones(small.shape[:2], bool); band[int(.62 * 480):int(.78 * 480)] = False
    rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    L = (0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2])[band]
    hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
    H = hsv[..., 0][band].astype(np.float32) * 2; S = hsv[..., 1][band] / 255.; V = hsv[..., 2][band] / 255.
    lab = cv2.cvtColor(small, cv2.COLOR_BGR2LAB).astype(np.float32)
    C = np.hypot(lab[..., 1] - 128, lab[..., 2] - 128)[band]
    sat = (S > .25) & (V > .15)
    warm = sat & (((H >= 0) & (H < 70)) | (H >= 330))        # kırmızı + turuncu + sarı
    cool = sat & (H >= 170) & (H < 290)                       # camgöbeği + mavi + mor
    gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
    r = dict(f=i, t=round(i / fps, 3),
             luma=float(np.median(L)), p5=float(np.percentile(L, 5)), p95=float(np.percentile(L, 95)),
             bright=float((L > .92).mean()), dark=float((L < .08).mean()),
             cstar90=float(np.percentile(C, 90)),
             warm=float(warm.sum() / max(sat.sum(), 1)), cool=float(cool.sum() / max(sat.sum(), 1)),
             satshare=float(sat.mean()),
             sharp=float(cv2.Laplacian(gray, cv2.CV_64F).var()))
    r['contrast'] = r['p95'] - r['p5']
    if prev_gray is not None:
        r['diff'] = float(np.abs(gray.astype(np.int16) - prev_gray.astype(np.int16)).mean())
        hp, hc = [cv2.calcHist([x], [0, 1], None, [30, 32], [0, 180, 0, 256]) for x in (prev_hsv, hsv)]
        r['histcorr'] = float(cv2.compareHist(hp, hc, cv2.HISTCMP_CORREL))
        p0 = cv2.goodFeaturesToTrack(prev_gray, 300, .01, 6)
        r.update(dx=0., dy=0., scale=1., rot=0., inl=0)
        if p0 is not None and len(p0) >= 8:
            p1, st, _ = cv2.calcOpticalFlowPyrLK(prev_gray, gray, p0, None, **lk)
            g = st.ravel() == 1
            if g.sum() >= 8:
                M, inl = cv2.estimateAffinePartial2D(p0[g], p1[g], method=cv2.RANSAC, ransacReprojThreshold=1.5)
                if M is not None:
                    k = 1080 / 270    # 1080 genişliğe çevir
                    r.update(dx=float(M[0, 2]) * k, dy=float(M[1, 2]) * k, scale=float(np.hypot(M[0, 0], M[1, 0])),
                             rot=float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))), inl=int(inl.sum()))
    rows.append(r)
    prev_gray, prev_hsv = gray, hsv
    i += 1
json.dump(dict(fps=fps, n=i, rows=rows), open(out, 'w'))
print('kare', i, 'fps', fps)
```

### ozet2.py

```python
"""olc.py çıktısını özetler. Kullanım: python3 -I ozet2.py kareler.json [planlar.json]
planlar.json (isteğe bağlı): [{"ad": "kanca", "t": 0}, {"ad": "kurulum", "t": 5.6}, ...] — yoksa planlar geçişlerden bölünür."""
import json, sys, numpy as np
D = json.load(open(sys.argv[1])); R = D['rows']; fps = D['fps']
a = lambda k: np.array([r.get(k, np.nan) for r in R], float)
t, diff, hc, sc, dx, dy, rot, sharp, inl = (a(k) for k in ('t', 'diff', 'histcorr', 'scale', 'dx', 'dy', 'rot', 'sharp', 'inl'))
luma, con, warm, cool, brt = a('luma'), a('contrast'), a('warm'), a('cool'), a('bright')
ok = inl >= 20; z = (sc - 1) * 100; sp = np.hypot(dx, dy)
print(f'== Genel ({len(R)} kare, {fps:g} fps, {t[-1] + 1 / fps:.2f} sn) ==')
for k, lo, hi in [('luma', .16, .57), ('p5', .04, .21), ('contrast', .57, .81), ('bright', .001, .052), ('dark', 0, .15), ('cstar90', 30, 77), ('warm', .18, .74), ('cool', .26, .68)]:
    v = a(k); m = np.nanmedian(v); flag = '' if lo <= m <= hi else '  <-- referans dışı'
    print(f'{k:9s} medyan {m:7.3f}  (p10 {np.nanpercentile(v, 10):.3f}, p90 {np.nanpercentile(v, 90):.3f})  ref {lo}-{hi}{flag}')
still = ok & (np.abs(z) < .05) & (sp < .5)
print(f'\n== Kamera ==\nsabit kare %{100 * still.sum() / max(ok.sum(), 1):.1f} (ref 1-7) | itme %{100 * (ok & (z > .05)).sum() / max(ok.sum(), 1):.0f} | çekme %{100 * (ok & (z < -.05)).sum() / max(ok.sum(), 1):.0f}')
print(f'itme hızı medyan %{np.nanmedian(z[ok & (z > .05)]):.3f}/kare (ref .25-.37) | kayma medyan {np.median(sp[ok]):.1f} px/kare, p90 {np.percentile(sp[ok], 90):.1f}')
smed = np.array([np.nanmedian(sharp[max(0, i - 30):i + 31]) for i in range(len(R))])
med = np.array([np.nanmedian(diff[max(0, i - 7):i + 8]) for i in range(len(R))])
blur = sharp < .35 * smed
cut = np.zeros(len(R), bool); cut[1:] = (hc[1:] < .5) & ~blur[1:] & ~blur[:-1]
for i in range(1, len(R) - 3):  # flaşlı kesme: 1-2 kare beyaz, sonra yeni plan -> tek kesme
    if cut[i] and luma[i] - luma[i - 1] > .1:
        cut[i + 1:i + 3] = False
empty = con < .2                 # boş kare: konu/ayrıntı yok (whip ortasında arka plan, düz duvar)
for _ in range(2):
    blur[1:-1] |= blur[:-2] & blur[2:]
blur = blur | empty | ((inl < 20) & (sharp < .6 * smed) & ~cut)
print('\n== Geçişler ==')
i, events = 0, []
while i < len(R):
    if blur[i]:
        j = i
        while j + 1 < len(R) and (blur[j + 1] or cut[j + 1]): j += 1
        if j - i < 2: i = j + 1; continue
        e = empty[i:j + 1].sum()
        lab = 'BOŞ GEÇİŞ (konu yok)' if e == j - i + 1 else 'WHIP/hızlı hareket'
        events.append((lab, i, j)); print(f'{lab:20s}kare {i}-{j} ({j - i + 1} kare)  t {t[i]:.2f}-{t[j]:.2f}  boş kare {e}' + ('  <-- KUSUR: boş kare' if e else ''))
        i = j + 1; continue
    if cut[i]:
        fl = luma[i] - luma[i - 1]
        events.append(('KESME', i, i)); print(f'SERT KESME          kare {i}  t {t[i]:.2f}' + (f'  (beyaz flaş +{fl:.2f})' if fl > .08 else ''))
    i += 1
kick = (diff > 2.5 * med) & (diff > 6) & (hc > .9) & ~blur
for i in np.where(kick)[0]:
    if i == 0 or not kick[i - 1]: print(f'DARBE/SARSINTI      kare {i}  t {t[i]:.2f}')
if len(sys.argv) > 2:
    keys = [(p['ad'], p['t']) for p in json.load(open(sys.argv[2]))]
else:
    b = [0] + [e[2] + 1 for e in events]; keys = [(f'plan{k + 1}', t[min(x, len(t) - 1)]) for k, x in enumerate(b)]
keys.append(('son', t[-1] + 1 / fps))
print(f"\n== Plan bazlı ==\n{'plan':26s} {'başla':>6s} {'süre':>5s} {'parlak':>6s} {'kontr':>5s} {'sıcak':>5s} {'soğuk':>5s} {'p.ışık':>6s} {'zoom%':>6s} {'kayma':>5s}  uyarı")
for (n, s), (_, e) in zip(keys[:-1], keys[1:]):
    m = (t >= s) & (t < e); mm = m & ok
    if not m.any(): continue
    c, w = np.median(con[m]), np.median(warm[m])
    warn = ('düz ışık ' if c < .57 else '') + ('tek renk sıcak ' if w > .75 else '') + ('kamera duruyor' if mm.any() and abs(np.nanmedian(z[mm])) < .05 and np.nanmedian(sp[mm]) < .5 else '')
    print(f"{n:26s} {s:6.2f} {e - s:5.2f} {np.median(luma[m]):6.3f} {c:5.2f} {w:5.2f} {np.median(cool[m]):5.2f} {100 * np.median(brt[m]):5.1f}% {np.nanmedian(z[mm]) if mm.any() else np.nan:6.3f} {np.nanmedian(sp[mm]) if mm.any() else np.nan:5.1f}  {warn}")
```

### ses.py

```python
"""Final sesi ses + yatak (müzik+efekt) olarak ayırır; seviye, ducking, konuşma hızı, efekt vuruşları, bölüm bantları.
Kullanım: python3 -I ses.py final.wav [ses_kanalı.wav|-] [words.json|-] [cues.json|-]"""
import sys, json, subprocess, numpy as np
SR = 48000
def load(p):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)
arg = lambda i: sys.argv[i] if len(sys.argv) > i and sys.argv[i] != '-' else None
fin = load(sys.argv[1])
words = json.load(open(arg(3)))['words'] if arg(3) else None
cues = json.load(open(arg(4)))['cues'] if arg(4) else []
if arg(2): voc = load(arg(2))
else:  # ayrı ses kanalı yoksa konuşma bandıyla (300-3400 Hz) kaba ayrım
    X = np.fft.rfft(fin); f = np.fft.rfftfreq(len(fin), 1 / SR); voc = np.fft.irfft(X * ((f > 300) & (f < 3400)), len(fin))
    print('UYARI: ayrı ses kanalı yok, ses/yatak ayrımı kaba')
voc = np.pad(voc, (0, max(0, len(fin) - len(voc))))[:len(fin)]
n = min(10 * SR, len(fin)); c = np.fft.irfft(np.fft.rfft(fin[:n], 2 * n) * np.conj(np.fft.rfft(voc[:n], 2 * n)))
lag = int(np.argmax(c)); lag = lag if lag < n else lag - 2 * n; voc = np.roll(voc, lag)
g = np.dot(fin, voc) / np.dot(voc, voc); bed = fin - g * voc
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
print(f'gecikme {lag} örnek | final {db(fin):.1f} dBFS RMS, ses {db(g * voc):.1f}, yatak {db(bed):.1f} -> fark {db(g * voc) - db(bed):.1f} dB')
win = int(.05 * SR); ve = np.sqrt(np.convolve(voc ** 2, np.ones(win) / win, 'same')); act = ve > .1 * ve.max()
print(f'ses aktif %{100 * act.mean():.0f} | yatak ses varken {db(bed[act]):.1f}, yokken {db(bed[~act]):.1f} dB')
if words:
    gl = [words[i + 1]['start'] - words[i]['end'] for i in range(len(words) - 1)]
    print(f'{len(words)} kelime, {words[-1]["end"]:.2f} sn, {len(words) / words[-1]["end"]:.2f} kelime/sn, en uzun boşluk {max(gl):.2f} sn')
h = int(.01 * SR); fr = len(bed) // h
edb = 20 * np.log10(np.sqrt((bed[:fr * h].reshape(fr, h) ** 2).mean(1)) + 1e-9)
med = np.array([np.median(edb[max(0, i - 100):i + 100]) for i in range(fr)])
evs = []
for i in np.where((edb - med > 8) & (np.diff(np.r_[edb[0], edb]) > 4))[0]:
    if not evs or i - evs[-1] > 15: evs.append(i)
print('\nyatakta vuruşlar (sn):', ' '.join(f'{i / 100:.2f}' for i in evs))
if len(evs) > 3: print(f'vuruş aralığı medyan {np.median(np.diff(evs)) / 100:.2f} sn')
for cu in sorted(cues, key=lambda x: x['t']):
    near = min(evs, key=lambda i: abs(i / 100 - cu['t'])) / 100 if evs else np.nan
    print(f"cue {cu['t']:6.2f} {cu['type']:9s} -> vuruş {near:6.2f} (fark {near - cu['t']:+.2f})")
def bands(x):
    X = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR); tot = X.sum() + 1e-12
    return [X[(f >= lo) & (f < hi)].sum() / tot for lo, hi in [(20, 200), (200, 2000), (2000, 12000)]]
bounds = [0] + sorted(c['t'] for c in cues if c['type'] in ('whoosh', 'cut') and c['t'] > 1) + [len(bed) / SR]
print('\nyatak bölümleri: dB RMS | alçak/orta/tiz')
for k, (s, e2) in enumerate(zip(bounds[:-1], bounds[1:])):
    if e2 - s < 1: continue
    bl = bands(bed[int(s * SR):int(e2 * SR)])
    print(f'bölüm {k + 1} ({s:.2f}-{e2:.2f}) {db(bed[int(s * SR):int(e2 * SR)]):6.1f} dB | {bl[0]:.2f} / {bl[1]:.2f} / {bl[2]:.2f}')
```

Not: Ses kanalı yokken ayrım kabadır; ducking ve ses/yatak farkı yalnızca ayrı ses kanalıyla (`voice.wav`) güvenilirdir. Whoosh gibi yavaş kabaran sesler vuruş olarak çıkmaz; bunları kare şeridinde bulanıklığın başlangıcıyla karşılaştır.

---

## 6. Bizim kanallarda kullanım

- Yeni bir hikâye: deponun `SKILL.md` hattını izle (konu → olgu kontrolü → metin → ses → `story.js` → stills → taslak → ölçüm → ses → final). Üretim kuralları (kanal kartı, yayın, güvenlik) için `kanal-uretim-hatti` skill'i.
- Her final render'dan sonra bu skill'in 5. bölümünü çalıştır. Kabul ölçütleri: boş kare 0; her planda kontrast ≥0,57; hiçbir planda sıcak pay >%75; sabit kamera %1–7; itme %0,25–0,37/kare; en fazla 2 sert kesme; -14 LUFS, TP ≤ -2,3.
- Uygun kanallar: Antik Stüdyo (tarih), Nasıl Yapıldı (yapım hikâyeleri), Ömür Dediğin. Örnek video Süleymaniye efsanesi; anlatılana göre olduğu açıklamada belirtilmeli.