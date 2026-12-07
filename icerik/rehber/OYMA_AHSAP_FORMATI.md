# Oyma Ahşap Masal formatı (Format #14)

Esin: Oscar adayı kısa film *Forevergreen* (Nathan Engelhardt & Jeremy Spears, 2025). Yalnız **teknik ve stil** alınır; karakterler, hikâye, isimler ve görseller alınmaz (ayı yavrusu, baba ağaç, çöp/ayı hikâyesi YOK). Her bölüm özgün karakter ve özgün hikâyeyle yapılır.

## Formatın 3 ayağı: karakter · sahne · nesne
| Ayak | Kural |
|---|---|
| **Karakter** | Hepsi oyma tahta. Aynı malzemeden olmak = aralarında bağ. Parçalar (baş, kanat, bacak) katı döner: tahta lastik gibi bükülmez ("malzemenin doğruluğu"). Bıçak izi yüzeyler, köşeli siluet (az köşeli elips). Göz: oyulmuş çukur + açık halka. Duygu: göz büyüklüğü, kaş kalası açısı, baş açısı. |
| **Sahne** | Bütün dünya ahşap: gökyüzü yatay boyalı kalaslar (afiş bantları), dağ/tepe katmanları, oyma güneş diski. Renk: eski milli park afişleri (lacivert, petrol, mor dağ, yeşil çam, okra toprak, sıcak güneş). Ön/orta/arka katman paralaksı. Işık tek yönden (sağ üst), gün batımına doğru ısınır. |
| **Nesne** | Hikâyenin çatışma nesnesi **plastik**: pürüzsüz, parlak, doygun renk, kaynamaz. Ahşap dünyaya yabancı = cazibe/tehlike. Seyirci ilk bakışta "bu buraya ait değil" der. |

## Hareket dili (stop-motion hissi)
1. **Değişken kare hızı:** normal ikilerde (12 kare/sn), hızlı aksiyon birlerde (24), duygusal/yavaş sahne üçlerde (8).
2. **İç doku kaynaması:** her tutulan karede ahşap damar ve bıçak izi deseni değişir (her kare ayrı oyulmuş gibi).
3. **Siluet kaynaması:** kenar noktaları her karede 1–1,5 px titrer.
4. **Değişken ışık:** tutulan kare başına ±%2 ışık titremesi (nostaljik).
5. Plastik nesne kaynamaz, titremez: zıtlık budur.

## Anlatım
- Diyalogsuz, müzikli masal (dil bağımsız → TR/EN/ES aynı video, yalnız yazılar değişir).
- Kanca: ilk 3 sn ekranda kısa yazı ("Bu vadide her şey tahtadan… biri hariç.").
- Yapı: düzen → plastik nesne gelir → küçük karakter kapılır → tehlike → büyük karakter kurtarır → ders (tek cümle yazı) → seri adı.
- Duygu geçişi 3 adım (fark etme → işleme → tepki), ses önce, tepki 0,2–0,4 sn sonra (ANIMASYON_KARAKTER_REHBERI).

## Ses
- Müzik: marimba (ahşap enstrüman) + yumuşak pad, kodla sentez → telif yok.
- Efekt: tahta "tok" (zıplama, iniş), plastik gıcırtı/patlama, rüzgâr katmanı her zaman.

## Üretim yolları
| Yol | Araç | Maliyet |
|---|---|---|
| **Kod (ücretsiz)** | `video/oyma_ahsap/render.py` + `ses.py` (Python, PIL, numpy, ffmpeg). 33 sn dikey ≈ 2 dk render, CPU. | Ücretsiz |
| **AI animasyon (onaydan sonra)** | Karakter sayfaları (SOUL 2.0) → Seedance 2.5 sahneler; prompta: "hand-carved wood, chisel marks, stop-motion on twos, texture boil, rigid wooden parts, mid-century national park poster palette; the plastic object glossy and smooth". Kredi harcar, önce fiyat + onay. | Kredili |

## Bölüm 1 (deneme): "Tahta Vadi"
Karakterler: **Çıta** (oyma çam kuşu, küçük, meraklı) · **Dede Baykuş** (oyma ceviz, sakin, koruyucu). Nesne: kırmızı plastik balon. Çıta balona kapılır, yükselir, balon çamın iğnesinde patlar, düşer; Dede Baykuş havada yakalar. Son: Çıta plastik parçayı bırakır, baykuşa sokulur. Yazı: "Her parlayan senin değildir."

## Kare kare denetim
Ayaklar dala basıyor mu · taşınan kuş baykuşun başında duruyor mu · plastik kaynamıyor mu · yazı Türkçe karakter (ğ, ş, İ) doğru mu (Alfa Slab'da yok → Bitter kullan) · ışık yönü sabit mi.
