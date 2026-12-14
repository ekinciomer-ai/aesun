# Kozmos Lab · Merak Lab (otomatik Shorts hattı)

Format: chionglab tarzı "soru → 3D mekanizma → adım adım hesap → net cevap → yorum çağrısı". Türkçe, ~60 sn, dikey 1080×1920, 30 fps.
Kanal: Kozmos Lab TR (`KZ_TR`). Seri: **Merak Lab**. Kod: `KZ_MRK_<NN>_<KISA_AD>`.

## Akış (bilgisayar gerekmez)
1. Senaryo JSON'u `video/merak/kuyruk/` klasörüne push edilir.
2. `.github/workflows/merak_uret.yml` kendiliğinden çalışır: sunucuda Gemini seslendirme (onaylı ses kütüphanesi `sunucu/tts/kutuphane`, ses `charon`) → kurgu → 3D kare kare render (three.js, headless Chrome) → kodla ses tasarımı → mp4.
3. Video sunucuya (`/opt/aesun/video_bekleyen/`) ve `video-onizleme` dalına gider, Yükleme Yöneticisi'ne kart teslim edilir (`sunucu/havuz/teslim/`).
4. **Ömer onaylamadan hiçbir şey yayınlanmaz.** Plan ve yayın saati Yükleme Yöneticisi'nde.
5. Günlük zamanlanmış görev her gün 2 yeni senaryo yazar (konu bankasından), kuyruğa koyar.

## Ses
- gTTS ve edge-tts **kullanılmaz** (Ömer 17.11.2026: gerçekçi değil). Ses yalnız onaylı kütüphaneden (Gemini: puck = canlı Shorts anlatıcısı, charon = tok, kore = kadın). **Ömer 22.11.2026: ses Charon (tok erkek anlatıcı); bütün bölüm tek ses, tek model (Gemini TTS), araya farklı ses girmez.** Senaryoda `"ses":"charon"`. Video başına **tek** Gemini isteği: `canli` yönergesi cümleden cümleye ton değiştirir (soruda merak, sayıda vurgu, karşılaştırmada oyunbaz, kapanışta sıcak); ses sonra faster-whisper ile parçalara bölünür. Neden: ücretsiz anahtar günde ~10 istek veriyor; parça başına istek günde 1 video demek. Anahtar: kasa `gemini_api_anahtar_kozmos` (yoksa ortak anahtar).

## Senaryo kuralları
- 8–10 parça, toplam ~140–160 kelime (≈ 55–65 sn). Parça başına 1–2 cümle.
- Parça 1: kanca soru (merak boşluğu) + "tahminini aklında tut" / "cevap: hemen değil" gibi bekletme.
- Ortada: her parçada **tek** sayı/işlem; sayılar ekranda (`ekran`), sayılar metinde yazıyla okunur.
- Son parça: cevabı tekrar göster + "Yorumlara yaz" (yorum = algoritma sinyali).
- Bilgi %100 doğrulanmış olmalı; `kaynaklar` alanı zorunlu, güvenilir kaynak (NASA, ESA, bakanlık, hakemli makale, üretici veri sayfası). Tartışmalı rakamda temkinli ifade ("yaklaşık", "altına").
- Metin TTS için yazılır: kısaltma yok, sayılar yazıyla ("yüz elli milyon"), `°C`/`km` gibi birimler yazıyla.
- **Hayatın içinden örnek zorunlu:** her büyük sayının yanına gündelik bir karşılaştırma (ör. 8 dk = bir çay demi, −18 °C = derin dondurucu, 19 Wh = su ısıtıcısında 35 sn, 150 milyon km = 330 bin kez İstanbul–Ankara). Karşılaştırma da doğrulanır ve kaynaklara yazılır; ekranda `etiket` olarak gösterilir.
- Sağlık tavsiyesi, siyaset, marka/logo, telifli karakter yok.

## JSON biçimi
```json
{"kod":"KZ_MRK_03_AY","no":"MERAK #03","tema":"acik","soru":{"ust":"MERAK LAB","t":"AY'A ARABAYLA<br><i>KAÇ GÜNDE?</i>"},
 "ses_modu":"uzay",          // uzay | enerji (atmosfer akoru)
 "parcalar":[{"id":"s01","sahne":"gunes","p":{"mod":"son"},"metin":"...","ekran":[]},
   {"id":"s02","sahne":"isik","p":{"mod":"mesafe","kart":52},"metin":"...",
    "ekran":[{"tip":"sayi","ust":"ETİKET","say":384400,"dec":0,"on":"≈ ","ek":"km","k":"üç"},
             {"tip":"formul","y":"384.400 <em>÷</em> 100","k":"böl"},
             {"tip":"etiket","y":"≈ 160 gün","k":"yüz"}]}],
 "yayin":{"baslik":"... #shorts","aciklama":"... kaynaklar ... #kozmoslab","etiketler":["..."]},
 "kaynaklar":["..."]}
```
- `k`: ekrandaki öğe bu kelime söylendiğinde çıkar (kelimenin başı). `say`: sayaç animasyonu; `den`: başlangıç (ör. 15 → −18); `sure`: sayma süresi; `soguk`: mavi.
- `p.kart`: kartın dikey yeri (% ekran, varsayılan 57). Ardışık aynı sahneli parçalar tek 3D blok olur (kamera akar).

## Sahne kütüphanesi (`sahneler.js`)
| sahne | p | ne gösterir |
|---|---|---|
| `gunes` | `mod: son` (an: sönme anı 0–1) / `halka` (tutulma halkası, kapanış) | Güneş yakın plan |
| `isik` | `mod: hiz / mesafe / sure / son` | Güneş→Dünya ışık yolu, ölçü çizgisi, sayaç, son ışık kabuğu |
| `yorunge` | (2 parça: dönüş + teğetten kaçış) | Yörünge, kütleçekim dalgası, hız oku |
| `jupiter` | — | Güneş→Jüpiter→Dünya ışık yolu |
| `donma` | — | Dünya buz tutar |
| `panel` | `mod: soru / olcu / isin`, `son:true` (kapanış) | Güneş paneli, ölçüler, ışın → %21 elektrik / %79 ısı |
| `gun` | — | 1 m² üzerine gün boyu güneş, enerji sütunu |
| `enerji` | — | Batarya dolar, kayıplar kopar |
| `telefon` | — | Telefon %0 → %100 |
| `izgara` | — | 85 telefon ızgarası (ekran[1] anında dolar) |
| `santral` | — | 1 MW GES sahası uçuş |
| `ay` | `mod: soru / mesafe / hiz / saat / takvim / uyku / roket / isik / son` | Dünya→Ay yolu, araba (saat/gün/ay sayacı), roket, ışık, Ay'a park |
| `iss` | `mod: soru / irtifa / hiz / harita (gec:true geçiş) / tur / gun / son` | Uzay İstasyonu: 400 km ölçü, hız izi + uçak, Türkiye şeridi geçiş sayacı, 90 dk tur, 16 gün doğumu |
| `ev` | `mod: soru / kwh / test / km / yuru / benzin / son` | Elektrikli araba: 1 kWh pil, 100 km test sayacı, 5 km yol (üstten), yürüyen insan, elektrik/benzin enerji çubukları |
| `turbin` | `mod: soru / olcu / tur / uc / enerji / telefon / son` | 5 MW rüzgâr türbini (12,1 dev/dk), çap ölçüsü, tur yayı, uç izi, batarya, 300 telefon duvarı |
| `donus` | `mod: soru / cevre / hiz / enlem / sonuc / ses / hisset / gun (yeni:true) / son` | Dönen Dünya durur, ekvator çemberi, İstanbul (41°) işareti, doğuya hız okları (ekvator/İstanbul/ses), dönmeyen Dünya çevresinde Güneş (gün=yıl) |
| `mars` | `mod: soru / gun / fark / uzak / yil / iki / sol / yas / son` | Mars yakın plan; Dünya–Mars yan yana dönüş (24 sa / 24 sa 37 dk, hafta sayacı); üstten yörüngeler (1× / 1,5× ölçü, gün/tur/sol sayacı); yaş karşılaştırması |
| `toz` | `mod: soru / uret / toz / isin / takvim / telefon / yil / robot / son` | Panel + kirlenme örtüsü, tozda duran ışınlar, 365 günlük takvim (11–18 gün gri), yan telefonlar, temizlik robotu |
| `ucak` | `mod: soru / mesafe / hiz / saat / gun / yil / hava / parker / hizli / son` | Güneş↑–Dünya↓ yolu, 150 milyon km ölçü, yolcu uçağı (saat/gün/yıl sayacı), atmosfer halkası + düşen uçak, Parker sondası (iz, gün sayacı) |
| `trafo` | `mod: soru / frekans / cekirdek / uzama / olcu / iki / hesap / nota / abd / son` | Lamine demir çekirdek + bakır bobinler, ses halkaları (100/120 Hz), yan alanda akım/boy grafiği (sin → sin²), saç teli vs 1 µm, piyano (sol tuşu) |
| `kilit` | `mod: soru / tur / eksen / masa / siskin / fren / kilit / yuzde / son` | Dünya çevresinde Ay (Dünya'ya bakan kırmızı yüz işareti), tur çizgisi + gün sayacı, eksen + dönüş oku, 3 hayalet konum (masa deneyi), gelgit şişkinliği, fren (hızlı dönüş yavaşlar), yalpalama + 10 dilimlik pizza (%59) |
| `baraj` | `mod: soru / turbin / yukseklik / debi / ton / havuz / sekiz / son` | Baraj kesiti (rezervuar, cebri boru, Francis çarkı, su akışı), 151 m ölçü + 45 katlı bina, 8 ünite sırası, 241 küp ızgarası, boşalan olimpik havuz (sn sayacı) |
| `boyut` | `mod: soru / cap / dizi / top / kup / hesap / gun / kutle / son` | Jüpiter + Dünya, 11× çap ölçüsü, 11 Dünya dizisi, golf topu→47 cm + 2 basketbol topu, 11×11×11 küp, hayalet Jüpiter içinde 1.321 küre (sayaç/yıl), terazi (318 Dünya) |
| `kablo` | `mod: soru / tel / direnc / akim / formul / bir / iki / seksen / son` | Uzatma + çoklu priz + 2 ısıtıcı, büyütülmüş kablo kesiti (gidiş/dönüş damarı, elektron akışı), ısınan bakır + ısı dalgaları, W ısı sütunu, 60 W akkor ampul |
| `yildiz` | `mod: soru / hiz / yil / mesafe / lise / voyager / sure / gobekli / son` | Güneş↓–Proxima↑ yolu, ışık atımı (yıl sayacı), ışık yılı çentikleri + lise sınıfları, Dünya çevresinde 7,5 tur, Voyager sondası (yıl sayacı), Göbeklitepe T dikili taşı vs yolculuk sütunu |
| `sicak` | `mod: soru / stc / katsayi / yaz / kayip / kis / neden / gun / son` | Eğik panel, termometre (°C), güç/voltaj sütunu (%), sıcakta ısı dalgası + turuncu örtü, kışta kar, yaz/kış güneş yayları |
| `saturn` | `mod: soru / hacim / kutle / yogun / su / buz / bat / gaz / son` | Halkalı Satürn + okyanus yüzeyi, hayalet içinde 766 küre (95'i turuncu), su tankında 1 cm³ küpler (buz %90, Satürn %69 batar), Satürn'ün %70 batışı + buzdağı |
| `maden` | `mod: soru / guc / saat / gun / araba / camasir / telefon / yil / son` | Madencilik cihazı (fanlar), W sayacı, 2 su ısıtıcısı, 24 saat kadranı, kWh sütunu, İstanbul→Ankara yolu + araba, 84 çamaşır makinesi, 3.650 telefon, 365 gün takvimi |
| `zipla` | `mod: soru / cekim / tarti / dunya / hesap / pota / sure / giysi / son` | Ay yüzeyi (kraterler, gökte Dünya), zıplayan kişi + gölge, m cetveli ve anlık yükseklik, Dünya/Ay çekim okları (9,8 / 1,62), tartı (80→13 kg) + damacana, basketbol potası (3,05 m), havada kalma sayacı, astronot giysisi (84 kg) |
| `alan` | `mod: soru / tuketim / isin / verim / kayip / hesap / istanbul / turkiye / gece / son` | Şematik Türkiye haritası (1 birim = 111 km), Konya civarında ölçekli GES karesi (1.316 km²) + kırmızı halka, İstanbul ili karesi (5.712 km², 4 çeyrek), 365 günlük takvim, 1 m² panel + Güneş ışınları + kWh sütunları (%23 elektrik / %77 ısı, %20 kayıp), Ay + batarya |
| `pedal` | `mod: soru / guc / eski / sure / mac / led / ledsure / sarki / son` | Jeneratörlü bisiklet + pedal çeviren kişi, kablo, ampul (akkor/LED), 60 dk saat kadranı (dolum, ilk yarı 45 dk çentiği) |
| `notron` | `mod: soru / kutle / cap / sikis / atom / kup / dag / insan / donus / son` | Nötron yıldızı (meridyenler, pulsar ışınları), terazi (Güneş vs mini yıldız; şeker küpü vs dağ / insan kalabalığı), 20 km ölçü + şehir silueti, küçülen Güneş, atom vs nötron yığını, şeker küpü + ton sayacı |
| `kaynat` | `mod: soru / isi / fark / hesap / wh / telefon / sure / kayip / ipucu / son` | Cam su ısıtıcısı (su seviyesi, kabarcık, buhar), termometre (°C), Wh sütunu, ısı kaybı dalgaları, 5 telefon (sırayla dolar), 4 dk'lık kronometre (178 sn) |
| `kacis` | `mod: soru / dunya / gunes / sikis / misket / isik / ufuk / kat / son` | Kara delik (birikim diski, kesik olay ufku çemberi, düşen/kaçan ışık parçacıkları), Dünya'dan ve Güneş'ten kaçan roket (iz + km/s sayacı), küçülen Güneş (yarıçap sayacı 695.700→3 km), misket kadar Dünya, Dünya çevresinde ışık turu (tur sayacı), 11,2 vs 299.792 km/s sütunları |
| `buzdolabi` | `mod: soru / etiket / yil / gun / telefon / guc / motor / eski / kaynat / son` | Buzdolabı (kapakta A–G enerji etiketi, yan motor + titreşim), kWh sütunları (2020: 181 / 1990: 477), günlük dilim (0,5 kWh), 26 telefon ızgarası, LED ampuller (≈ 21 W), motor aç-kapa grafiği, 5 su ısıtıcısı |

| `venus` | `mod: soru / yil / tur / kiyas / yuru / ters / gunes / takvim / son` | Venüs yakın plan (ters dönüş oku, ekvator çubuğu, tur çizgisi + gün sayacı); üstten yörünge (Güneş, gün sayacı, iz, %tur, Güneş yönü çizgisi = güneş günü); eksen kameraya dönük Venüs üstünde yürüyen kişi; Dünya ⟲ / Venüs ⟳ yan yana; Eylül–Ocak takvimi (117 gün çubuğu, iki Güneş) |
| `gerilim` | `mod: soru / gerilim / guc / dusuk / yuksek / kayip / saat / basamak / ev / son` | Santral → yükseltici trafo → 3 kafes direk (sarkık teller, akım parçacıkları) → indirici trafo → ahşap direk + direk trafosu → ev; priz; 500 su ısıtıcısı ızgarası (1 MW); kalın 230 V kablo (yoğun elektron, kızaran tel + ısı dalgası) vs ince 380 kV tel (3 elektron) + su ısıtıcısı; 1 saat / 311 yıl kadranları; basamakta kamera zincir boyunca kayar |
| `hiz` | `mod: soru / hiz / ucak / dakika / ankara / hisset / yil / ocak / son` | Güneş çevresinde yörünge (üstten eğik), Dünya + kalın turuncu iz + km sayacı (1.787 km / 940 milyon km); yakın planda teğet hız oku (Güneş gizli); uçak vs Dünya hız sütunları (900 / 107.208 km/sa); 4 kez İstanbul–Ankara yolu; Dünya üstünde duran kişi; Ocak (30,3) / Temmuz (29,3 km/s) işaretleri |
| `sarj` | `mod: soru / kural / gun / yil / hesap / telefon / kaynat / sinir / son` | Duvar prizinde boş şarj aleti (sarkan kablo, seyrek elektron), üstte güç ölçer (? / 0,10 / 0,00 W), yavaş dolan telefon (gün sayacı), 12 aylık takvim (8.760 saat), Wh sütunu (876), 45 telefon ızgarası, 9 su ısıtıcısı, fişin çekilmesi |
| `uzak` | `mod: soru / mesafe / ayna / lazer / hiz / tirnak / kapi / neden / gun / son` | Dünya↓–Ay↑ (385.000 km ölçü, 30 küçük Dünya zinciri), Ay yüzünde Apollo 11 aynası, gidip gelen yeşil lazer atımı, Ay yanında cm cetveli + yukarı ok (3,8 cm sayacı), parmak + uzayan tırnak + mm cetveli (ay sayacı), kapı + kişi + 2,17 m ölçü (1969→2026), gelgit şişkinliği + dönüş halkası, saat kadranı (+0,002 sn / 100 yıl → 50.000 yıl) |
| `merdiven` | `mod: soru / kutle / formul / hesap / wh / telefon / kaynat / otuz / isi / son` | 10 basamaklı 3 m merdiven + üst kat, çıkan kişi (80 KG), 3 m ölçü, g oku, J/Wh enerji sütunu, telefon (%3,4), su ısıtıcısı + kronometre (1,2 sn), 30 katlı kule (kat sayacı + dolan telefon), ısı halkaları |
| `voyager` | `mod: soru / yil / isik / gun / mesafe / gunes / hiz / komut / son` | Dünya↓–Voyager 1↑ yolu, sonda (1977→2026 yıl sayacı), ışık/mesaj atımı (saat sayacı, komutta gidiş-dönüş 48 sa), 25,9 milyar km ölçü, 173 çentik + Güneş, Dünya çevresinde ışık turu (7,5), 24 saat kadranı (86.400 sn), İstanbul–Ankara yolu + sonda (sn sayacı) |
| `ruzgar` | `mod: soru / alan / hava / iki / kare / sekiz / guc / yari / son` | 5 MW türbin + rüzgâr parçacıkları, süpürülen daire (126 m ölçü, m² sayacı), 1 saniyelik hava dilimi (76→153 ton/sn), iki araba fren çizgisi (6 m / 24 m), 1 küp vs 2×2×2 = 8 küp (v³), güç sütunları (0,95 / 7,6 MW), yarı rüzgârda 8→1 küp |
| `marsyol` | `mod: soru / yolculuk / mesafe / duz / yay / aci / pencere / yakit / son` | Üstten eğik Güneş sistemi (Dünya 1 / Mars 1,52 yörünge), Hohmann yarım elipsi (Kepler zamanlaması, 259 gün → ekranda 203 gün sayacı), sonda + turuncu iz, 30.07.2020 / 18.02.2021 etiketleri, 3 × Dünya–Güneş cetveli, düz yol denemesi (Mars kaçar, kırmızı X, 24 km/sn), 44° açı yayı, 780 günlük pencere (ay sayacı, açı 44°'ye döner), kısa yol = çok yakıt (kırmızı elips) |
| `kus` | `mod: soru / gerilim / akim / direnc / ayak / hesap / kiyas / tehlike / son` | 2 kafes direk + sarkık 4 tel, tele konan kuş (iniş + kanat çırpma), tel boyunca elektronlar, 380.000 V sayacı + priz, 1 km direnç etiketi, ayaklar arası 5 cm ölçü, FARK mV sayacı, kalem pil, direğe yakın ikinci kuş: kanat travers kolu ile tele değer → kıvılcım + ⚠ |
| `hafif` | `mod: soru / guc / formul / hesap / havuz / yas / dunya / kutle / oran / son` | Güneş + genişleyen ışık kabukları ve dışa giden ışık parçacıkları, kütle küpü → ışık parlaması (formul), dışa akan kütle küpleri (hesap); yan alanlar: 1.700 olimpik havuz ızgarası (sayaçla dolar), 0–4,6 milyar yıl zaman çizgisi + kayan Güneş, 100 Dünya ızgarası, Güneş kütlesi karesi + köşede ölçekli kırmızı kayıp karesi (‱3) ve halka |
| `devir` | `mod: soru / frekans / miknatis / saniye / dakika / camasir / sabit / baraj / son` | Jeneratör (stator halkası, 6 bakır bobin, dönen N/S mıknatıs, yavaş çekim) + önünde canlı sinüs dalgası (miknatis: 1 tur = 1 dalga, nokta izler; saniye: 1→50 tur/sn); çamaşır makinesi (dönen tambur) + 1.400 / 3.000 hız sütunları; frekans kadranı 50→49 Hz + 4 ev (ikisi kararır, ⚠ yük atma); 40 kutuplu baraj jeneratörü (yavaş döner) |
| `galaksi` | `mod: soru / hiz / ankara / yil / tur / dinozor / yas / son` | Üstten eğik spiral Samanyolu (2 kol, turuncu şişkinlik, MERKEZ), kesik yörünge + turuncu iz, Güneş (teğet hız oku + km/sa sayacı), tur/yıl sayacı (230 milyon yıl, 20 tur); İstanbul–Ankara yolu (gerçek zamanlı 2,25 sn), 42 Güneş–Dünya çifti ızgarası, genel bir uzun boyunlu dinozor + eğrelti |
| `elektron` | `mod: soru / deniz / akim / hesap / metre / ev / neden / titre / son` | Yarı saydam bakır tel (atom kafesi + serbest elektronlar, termal titreşim + yavaş sürüklenme), anahtar + ampul, 20 A etiketi, mm cetvelinde gerçek hızla (0,45 mm/sn) ilerleyen sarı elektron, 1 m cetvel + dakika kadranı (37 dk), direk → ev 30 m kablo (saat sayacı), itme dalgası + su dolu hortum, AC'de yerinde ileri-geri |
| `ensicak` | `mod: soru / mesafe / gunduz / gece / venus / hava / sera / fark / son` | Güneş solda, Merkür + Venüs dizisi (57 / 108 milyon km ölçüleri, ? işaretleri); yan yana Merkür + Venüs (°C sayaçları, Merkür gündüz kızıl / gece mavi buz ve karanlık, Venüs sıcak halesi, +34 °C, EN SICAK); yakın Venüs: kalın atmosfer kabuğu, CO2 etiketleri, giren ışık parçacıkları, kabukta geri dönen ısı dalgaları |
| `isipompa` | `mod: soru / isitici / buzdolabi / tasir / elektrik / kat / tasarruf / soguk / son` | Dış ünite (dönen fan, kompresör) → sıcak/soğuk borular → ev + iç ünite (ısı dalgaları), dış havadan üniteye akan ısı parçacıkları, elektrik kablosu + akım; kWh küp denklemi (1 sarı + 2 mavi → 3 kırmızı); dirençli ısıtıcı (kızaran teller, 1 → 1 küp); buzdolabı (iç soğuk, arkadan ısı dalgası); 4 küp vs 1 küp tasarruf; kar + °C sayacı |
| `icerik` | `mod: soru / izlenme / nufus / bol / uretici / dagit / yuzde / yeni / son` | Shorts ekranlı büyük telefon (canlı izlenme sayacı, saçılan izlenme noktaları), dönen Dünya (8,2 milyar), 24 saatlik kadran + 24 telefon (saatte 1 Shorts), 50 kişilik üretici kalabalığı (1 figür = 1 milyon; telefondan dağılan izlenme; %4 profesyonel turuncu, kollar havada), WEF sütunları (+170 / −92 milyon) |
| `halkalar` | `mod: soru / cap / uzan / ay / parca / kalin / oran / kagit / son` | Halkalı Satürn (önde 9 Dünya dizisi + 120.500 km ölçü), 282.000 km uzanım diski + ölçü, Dünya–Ay yolu (384.400 km) + ¾ turuncu çubuk, halka içi buz/kaya parçaları + ev, 10 m kalınlık dilimi + 3 katlı bina, yandan bakış (≈ 10 M), 3 km genişlikte kâğıt + altında küçük evler |
| `geri` | `mod: soru / uretim / borc / kuzey / guney / kiyas / omur / kat / son` | Fabrika → panele uçan kırmızı enerji küpleri, borç sütunu (kırmızı iner, yeşil dolar, ay sayacı, ÖDENDİ ✓), Güneş ışınları (kuzeyde seyrek), BU YAZ → SENEYE YAZ yayı + 11 ay, 20 yıllık küp şeridi (1 kırmızı + 19 yeşil), 1 kırmızı küp vs 20 yeşil küp |
| `pluton` | `mod: soru / kesif / mesafe / isik / yil / hesap / pizza / bitis / son` | Plüton yakın plan (kalp bölgesi); üstten eğik eliptik yörünge (Kepler zamanlaması, Güneş odakta), 1930 işareti, Güneş→Plüton ölçüsü + 39 çentik, Güneş→Plüton ışık atımı (sa/dk sayacı), 248 yıllık tur (yıl sayacı + turuncu iz), 1930→2026 turuncu yay (%39), 2026→2178 gri yay, 10 dilimlik pizza (4 turuncu) |
| `led` | `mod: soru / eski / isi / led / hesap / kiyas / guc / tasarruf / son` | Ayaklı akkor (tel, yanar/söner ✕) ve LED ampul, saat sayaçları (1.000 / 15.000 SA), 12 aylık şerit (11 ay), ısı halkaları + 10 küp (%90 ısı / %10 ışık), 14 yıllık şeritler (akkor ≈ 0,9 / LED 13,7), büyüyen çocuk (6→19 yaş) + LED, 60 W / 9 W sütunları, 900 / 135 kWh sütunları + 765 kWh farkı + 4 buzdolabı |
| `goktasi` | `mod: soru / ne / gun / saniye / yil / eyfel / neden / son` | Dünya + atmosferde yanan göktaşları (iz + parıltı), ATMOSFER etiketi; 44 kayalık duvar (1 kaya = 1 ton, ton sayacı); kronometre (1 sn) = yarım litrelik su şişesi; 365 günlük takvim (ton sayacı); 2 Eyfel Kulesi (7.300 TON) + gri +0,2; Dünya'ya yağan ince toz |
| `pelet` | `mod: soru / olcu / komur / kwh / hesap / dolap / telefon / cubuk / son` | Masada uranyum yakıt peleti (8 mm / 1,3 cm ölçüleri); 1 pelet = 1 ton kömür yığını; yarım kilo kömür → ok → ampul (1 kWh); kWh sütunu (1.934); buzdolabı + 11 kare yıl şeridi (10,7); 100 telefon ızgarası (1 = 1.000 şarj); 3,7 m yakıt çubuğu dolar + insan |
| `olimpos` | `mod: soru / yukseklik / everest / hesap / maraton / genislik / egim / neden / son` | Mars zemininde Olimpos kalkan yanardağı (kaldera, eş yükselti halkaları, 25 KM ölçüsü), yanında üst üste dizilen 3 Everest (8.849 M) + 25 KM çizgisi, maraton yolu (42,2 KM) + koşucu + 25 KM sütunu, üstten 550 KM ölçülü dağ + İstanbul–Ankara yolu (450 km) + araba, 5° eğimli yamaçta yürüyen kişi, kalderadan akan lav + sıcak nokta + ZAYIF ÇEKİM oku |
| `mikro` | `mod: soru / frekans / su / deney / nokta / dalga / hesap / gercek / son` | Tezgâhta mikrodalga fırın (dönen tabla, 2.450 MHz), üstünde akan dalga; titreyen su molekülleri + ısı halkaları + yön değiştiren alan oku; fırın içi: tabla kalkar, çikolata kayar, 4 erime noktası (6 CM ölçüsü), duran dalga (12 CM), ilerleyen dalga (c = λ × f); 294.000 / 299.792 km/sn sütunları + FARK ≈ %2 |
| `uranus` | `mod: soru / egim / yil / bebek / mevsim / kis / kiyas / gun / son` | Yan yatmış Uranüs (97,77° eksen, kırmızı kuzey kutbu, ince halka, dönüş lekesi); Dünya (23°) ile yan yana eğiklik yayları; üstten yörünge (Güneş, 84 yıl sayacı + turuncu iz, 4 mevsim yayı: YAZ/SONBAHAR/KIŞ/İLKBAHAR · 21 YIL); kutbu Güneş'e dönük Uranüs + gece yarıküresi + ışınlar (21 YIL GÜNDÜZ / 21 YIL KIŞ); büyüyen kişi + YAŞ sayacı + mini yörünge + pasta; 17 SA kadranı |
| `watt` | `mod: soru / kalori / jul / watt / ampul / gun / telefon / sinif / son` | Ayakta kişi + direkli akkor ampul (? W → ≈ 97 W / 100 W), besin etiketi kartı (2.000 kcal), J sütunu (8,4 milyon J), 86.400 SN kadranı, vücut ısı halkaları, kWh sütunu (2,3), 120 telefon ızgarası (sırayla dolar), 50 kişilik sınıf + ısı halkaları + 2 su ısıtıcısı (W sayacı) |
| `halley` | `mod: soru / son86 / tur / uzak / yavas / hizli / cekirdek / toz / hesap / son` | Yakın plan: patates biçimli koyu çekirdek + koma + parçacık kuyruğu (toz turuncu / iyon mavi), 1986'da yanında Dünya, 15 KM ölçüsü, 2061 yazısı; üstten Güneş sistemi: ince uzun yörünge (Kepler zamanlaması, günberi 0,587 AU / günöte 35,25 AU), Neptün yörüngesi, 76 yıllık tur (YIL sayacı + turuncu iz), Güneş→günöte ölçüsü + 35 çentik, günötede yavaş iz (0,9 KM/SN), Güneş yakınında hızlı geçiş (Dünya yörüngesi + kırmızı iz), 2026→2061 dönüş yayı (yıl sayacı); Dünya + toz akışı + kayan yıldız çizgileri |
| `ocak` | `mod: soru / gaz / kayip / rezistans / induksiyon / kat / su / fark / yari / son` | 3 tezgâh (gazlı ocak: mavi alev halkası + ızgara; rezistanslı: kızaran halkalar; indüksiyon: cam + bakır bobin, mavi alan yayları, tencere kalkar, taban kızarır) + tencere; enerji parçacıkları (oran kadarı tencereye turuncu, kalanı kenarlardan kırmızı kaçar), mutfağa ısı halkaları; %32 / %75–80 / %85 sütunları + ≈ 3× oku; su tenceresi + Wh sütunu (93 → 290) + 15 telefon (5 dolu, 10 havaya); gaz/indüksiyon yan yana + kadranlar (indüksiyonda yarı sürede kaynama kabarcıkları) |
| `fobos` | `mod: soru / boy / yakin / tur / gelgit / yaklas / ay / halka / son` | Mars + patates biçimli Fobos (kesik yörünge, içe ok, ?), yakın plan dev Fobos + 27 KM ölçüsü, 6.000 KM yükseklik ölçüsü, Mars 1 dönüşte Fobos 3 tur (tur sayacı), turuncu gelgit şişkinliği + içe sarmal, insan + 1,8 M ölçüsü + 100 yıl kadranı, Dünya+Ay (yeşil ↑) / Mars+Fobos (kırmızı ↓), içe sarmal → parçacık halkası (milyon yıl sayacı), ÇARPMA ? / HALKA ? |
| `hidrojen` | `mod: soru / ayir / enerji / kwh / harca / hesap / kayip / basinc / son` | Elektroliz kabı (iki elektrot, ⚡ güç kutusu, H₂/O₂ kabarcıkları 2:1), H₂O molekülü ayrılır, H₂ tüpü (1 KG); H₂ vs benzin bidonu sütunları (≈ 3×); kWh sütunları (33 yeşil / 55 sarı) + buzdolabı gün sayacı; % sayacı; 22 kWh kırmızı kayıp + ısı halkaları + su ısıtıcısı + saat kadranı; tüp + manometre (bar sayacı) + okyanus su sütunu (≈ 7 KM) |
| `neptun` | `mod: soru / mesafe / isik / ruzgar / ucak / dunya / ankara / leke / son` | Bantlı Neptün + yüzeyde akan rüzgâr parçacıkları ve kıvrık oklar, uçak + ?; Güneş↓–Neptün↑ yolu (30 çentik = 30 AU, Dünya işareti, ışık atımı + SA sayacı); hız sütunları (uçak 900 / Dünya rüzgârı 400 + 5 blok / Neptün 2.000 km/sa); İstanbul–Ankara yolu boyunca rüzgâr bulutu + dakika kadranı (13,5 dk); Büyük Karanlık Leke içinde Dünya + Voyager 2 |
| `jeotermal` | `mod: soru / yuzey / derin / kat / bir / uc / bes / elektrik / son` | Yer kesiti (0–5 km, sıcaklık renk geçişi, km çizgileri), ev + kişi + sondaj kulesi, kuyuda inen sonda + °C sayacı (BGS: 1 km 40, 3 km 90, 5 km 140), sığ bant (10–25 °C), +27 °C/km oku, 12 katlı bina + 37 m ölçü, su ısıtıcısı (100 °C), granit bölgesi (200 °C), santral + kuyudan yükselen sıcak su + buhar + ampul |
| `europa` | `mod: soru / cap / buz / soguk / okyanus / dunya / hesap / su / clipper / son` | Buzlu Europa (kırmızımsı çizgiler), Jüpiter çevresinde yörünge; Ay yanında çap ölçüleri (3.100 / 3.474 km); 25 km buz sütunu + üst üste 3 Everest (sayaç); yüzey °C sayacı + dondurucu; yarım kesit (buz / mavi okyanus + akan parçacıklar / kaya çekirdek, abartılı ölçek); derinlik sütunları (Dünya 3,7 km / Europa 100 km, ≈ 27 ×); Dünya ve Europa üstünde su küreleri (≈ 2 ×); Europa Clipper sondası (2024→2030 yıl sayacı) |
| `fren` | `mod: soru / kutle / formul / hesap / telefon / hiz / isi / regen / yuzde / son` | Yol + araba (frenle durur, fren izi; km/sa ve m/sn etiketi, 1.500 KG, v oku), Wh sütunu (J→Wh sayaç, 40 → 161 Wh) + dolan telefonlar (2 / 8) + 4 ×; yakın plan fren diski + kaliper (yavaşlar, kızarır, ısı halkaları); elektrikli araba + akü (tekerlerden aküye yeşil enerji akışı, MOTOR → JENERATÖR); % geri kazanım çubuğu (ŞEHİR İÇİ, %32) |
| `titan` | `mod: soru / boyut / cekim / tarti / basinc / yogun / hesap / kanat / soguk / son` | Pus kabuklu turuncu Titan (arkada halkalı Satürn, ?), Ay ile yan yana çap ölçüleri (5.150 / 3.474 km); Titan yüzeyi (metan gölü, kayalar, pus kubbesi) + kanatlı astronot (kanat çırpar, koşup havalanır, uçar), Dünya 9,8 / Titan 1,35 çekim okları, tartı (80→11 kg), KALDIRMA / AĞIRLIK okları (≈ 30 ×), dondurucu (−18 °C) + °C sayacı; 15 m su sütunu + dalgıç + kabarcıklar (≈ 1,6 × basınç); 1 m³ hava küpleri (Dünya 12 parçacık / Titan 48, kg sayacı, ≈ 4 ×) |
| `kopru` | `mod: soru / kural / katsayi / uzunluk / sicaklik / hesap / derz / tel / son` | Asma köprü (2 kule, ana kablo + askılar, güverte ısıyla uzar, sağ ayakta dişli genleşme derzi), termometre (−15→40 °C) + kar / Güneş, 1.275 M ölçüsü, güverte ucunda kırmızı uzama + CM sayacı + 1 m cetvel (84 cm); titreşen atom kafesi (soğuk mavi → sıcak kırmızı, aralık açılır); 1 m çelik çubuk + büyütülmüş kırmızı uzama (+0,012 mm / +1 °C); iki kafes direk arası tel (kış / yaz sarkması, +1 M / KM) |
Konu kütüphanedeki sahnelerle anlatılamıyorsa: `sahneler.js`'e yeni sahne eklenir (aynı arayüz: `S.ad=()=>({sc,c,bl,kur(o)})`, `kur` yalnız `o`'ya bakar). Yardımcılar `motor.js` (`M.*`): gunes, dunya, jupiter, panel, telefon, olcu, yazi, dyazi, cizgi, pts, uzay, izgara…
Yerel deneme: `python3 arac/uret.py kuyruk/X.json --sahte-ses --adim ses,kurgu,goruntu --kareler 60,300,900` → `arac/sayfa.py` ile kontrol sayfası.

## Görsel kurallar
- **Tema: açık** (Ömer 17.11.2026): chionglab gibi kâğıt beyazı zemin, ince koyu kontur, düz renkler, bloom yok. `tema` alanı yoksa açık kabul edilir (`"koyu"` yalnız istenirse).
- Ana nesne ekranın %20–55 bandında (üstte soru başlığı, %57'de hesap kartı, %73'te altyazı, alt %18 platform arayüzü).
- Koyu temada: ACES + bloom; Güneş beyaza patlamasın. Altyazı kelime kelime, sarı vurgu.
- Ses: atmosfer akoru konuşma altında −9 dB kısılır; geçişte yumuşak ton süzülmesi + darbe, sayıda tık + çan. Müzik sesi bastırmaz.
- **Gürültü (fış/hışırtı) efekti yok** (Ömer 23.11.2026: "fış" sesi itici): whoosh, rüzgâr ve tık hışırtısı kaldırıldı; efektler yalnız tonal.

## Durum
- Bölüm 1 (Güneş yok olsa) ve 2 (Tek panel kaç telefon) — 17.11.2026, ilk üretim.
- Bölüm 3 (Ay'a arabayla) ve 4 (Türbinin tek turu) — 18.11.2026, günlük görev.
- Bölüm 5 (Uzay İstasyonu) ve 6 (Elektrikli araba 1 kWh) — 18.11.2026.
- Bölüm 7 (Dünya dursa kaç km/sa) ve 8 (Ampul için kaç dakika pedal) — 19.11.2026, günlük görev; yeni sahneler `donus`, `pedal`.
- Bölüm 9 (Mars'ta gün/yıl) ve 10 (Panel tozlanınca kayıp) — 20.11.2026, günlük görev; yeni sahneler `mars`, `toz`.
- Bölüm 11 (Güneş'e uçakla) ve 12 (Trafo neden uğuldar) — 21.11.2026, günlük görev; yeni sahneler `ucak`, `trafo` (kamera parçalar arasında önceki pozdan akar).
- Bölüm 13 (Ay neden hep aynı yüz) ve 14 (Baraj türbininden saniyede kaç ton) — 22.11.2026, günlük görev; yeni sahneler `kilit`, `baraj` (kamera pozları parametreyle akar: hedef, uzaklık, açı).
- Bölüm 15 (Jüpiter'e kaç Dünya sığar) ve 16 (Akım 2 kat → ısı 4 kat, I²R) — 23.11.2026, günlük görev; yeni sahneler `boyut`, `kablo`.
- Bölüm 17 (Işık hızıyla Proxima'ya) ve 18 (Panel sıcakta mı soğukta mı) — 23.11.2026, Ömer isteğiyle ek üretim; yeni sahneler `yildiz`, `sicak`.
- Bölüm 19 (Satürn suda yüzer mi) ve 20 (Bitcoin cihazı günde kaç kWh) — 23.11.2026, Ömer isteğiyle ek üretim; yeni sahneler `saturn`, `maden`.
- Bölüm 21 (Ay'da zıplasan kaç metre) ve 22 (Türkiye'nin elektriği için kaç km² panel) — 24.11.2026, günlük görev; yeni sahneler `zipla`, `alan`.
- Bölüm 23 (Nötron yıldızından şeker küpü kaç ton) ve 24 (1 litre su kaynatmak kaç telefon) — 25.11.2026, günlük görev; yeni sahneler `notron`, `kaynat`.
- Bölüm 25 (Kara delikten kaçış hızı) ve 26 (Buzdolabı günde kaç kWh) — 26.11.2026, günlük görev; yeni sahneler `kacis`, `buzdolabi`.
- Bölüm 27 (Venüs'te gün mü yıl mı uzun) ve 28 (Neden 380 bin volt) — 27.11.2026, günlük görev; yeni sahneler `venus`, `gerilim`.
- Bölüm 29 (Bu videoda Dünya ile kaç km) ve 30 (Prizdeki şarj aleti yılda ne yer) — 28.11.2026, günlük görev; yeni sahneler `hiz`, `sarj`.
- Bölüm 31 (Ay her yıl ne kadar uzaklaşıyor) ve 32 (Bir kat merdiven kaç % şarj) — 29.11.2026, günlük görev; yeni sahneler `uzak`, `merdiven`.
- Bölüm 33 (Voyager 1 bir ışık günü) ve 34 (Rüzgâr 2 kat → güç 8 kat) — 30.11.2026, günlük görev; yeni sahneler `voyager`, `ruzgar`.
- Bölüm 35 (Mars'a neden 7 ayda gidilir) ve 36 (Kuşlar telde neden çarpılmaz) — 01.12.2026, günlük görev; yeni sahneler `marsyol`, `kus`.
- Bölüm 37 (Güneş saniyede kaç ton hafifler) ve 38 (Jeneratör dakikada kaç tur döner) — 02.12.2026, günlük görev; yeni sahneler `hafif`, `devir`.
- Bölüm 39 (Güneş galakside kaç yılda tur atar) ve 40 (Kablodaki elektron saniyede kaç mm) — 03.12.2026, günlük görev; yeni sahneler `galaksi`, `elektron`.
- Bölüm 41 (Güneş'e en yakın gezegen en sıcak mı) ve 42 (Isı pompası 1 kWh → 3 kWh ısı) — 04.12.2026, günlük görev; yeni sahneler `ensicak`, `isipompa`.
- Bölüm 43 (Günde kaç Shorts izleniyor) — 05.12.2026, Ömer isteğiyle **Geleceğin Meslekleri** serisinin 1. bölümü (Merak Lab formatında); yeni sahne `icerik`.
- Bölüm 44 (Satürn'ün halkaları kaç metre kalın) ve 45 (Güneş paneli enerjisini kaç yılda geri öder) — 05.12.2026, günlük görev; yeni sahneler `halkalar`, `geri`.
- Bölüm 46 (Plüton keşfinden beri kaç tur attı) ve 47 (LED ampul kaç yıl dayanır) — 06.12.2026, günlük görev; yeni sahneler `pluton`, `led`.
- Bölüm 48 (Gökten her gün kaç ton göktaşı düşer) ve 49 (Tek nükleer yakıt peleti kaç kilo kömür) — 07.12.2026, günlük görev; yeni sahneler `goktasi`, `pelet`.
- Bölüm 50 (Mars'taki Olimpos Dağı kaç Everest) ve 51 (Mikrodalgayla ışık hızı) — 08.12.2026, günlük görev; yeni sahneler `olimpos`, `mikro`.
- Bölüm 52 (Uranüs'te bir kış kaç yıl) ve 53 (Sen kaç vatlık bir makinesin) — 09.12.2026, günlük görev; yeni sahneler `uranus`, `watt`.
- Bölüm 54 (Halley dönünce kaç yaşında olacaksın) ve 55 (Ocaktaki ısının yüzde kaçı tencereye gider) — 10.12.2026, günlük görev; yeni sahneler `halley`, `ocak`.
- Bölüm 56 (Mars'ın uydusu Fobos ne zaman çakılacak) ve 57 (Sudan 1 kg hidrojen kaç kWh) — 11.12.2026, günlük görev; yeni sahneler `fobos`, `hidrojen`.
- Bölüm 58 (Neptün'de rüzgâr uçaktan hızlı mı) ve 59 (Yerin 1 km altı kaç derece) — 12.12.2026, günlük görev; yeni sahneler `neptun`, `jeotermal`.
- Bölüm 60 (Ay'dan küçük Europa'da 2 kat su) ve 61 (Araba fren yapınca enerji nereye gider) — 13.12.2026, günlük görev; yeni sahneler `europa`, `fren`.
- Bölüm 62 (Titan'da kanatla uçabilir misin) ve 63 (Çelik köprü yazın kaç cm uzar) — 14.12.2026, günlük görev; yeni sahneler `titan`, `kopru`.
- Düzeltme 18.11: parçalar arası 0,22 sn boşlukta sahne son parçanın moduna sıçrıyordu (kısa titreme); artık önceki parçada kalır (`calistir.js`). #01–#04 bu hatayla üretildi.
- TikTok/Reels: Kozmos Lab hesapları sunucu oturumuna bağlanınca kartlara `tiktok`/`instagram` eklenecek (şu an yalnız YouTube Shorts).
