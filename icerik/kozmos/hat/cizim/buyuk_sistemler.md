# Kozmos Lab · Çizim Seti: Büyük Sistemler

Kullanıcı kararı (10.12.2026): tek alet değil, **büyük tesislerin nasıl çalıştığı**. Tarz: testit3d teknik çizim paftası (`dna_karti.md`). Tamamen kodla, ücretsiz.

Her tesis 3 paftayla anlatılır:
1. **Tüm hat, izometrik** (ortografik kamera, 1:100): istasyonlar 1–10 numaralı, akış okları faz renginde.
2. **Kalp makinesi kesiti** (1:20): tesisin asıl işi yapan makinesi açılır.
3. **Detay, gece paftası** (1:10): ürünün çıktığı son nokta.

Faz şeridi tesisin ana aşamaları (4 renk: gri hazırlık, mavi su/yıkama, kırmızı ısı/enerji, amber ürün).

## Hazır örnek: Plastik granül (geri dönüşüm) tesisi — KZ-GT-001
Kareler (2160x3840): `kareler/KZ_GRANUL_kapak.png`, `_ekstruder.png`, `_kesici.png`, pano `KZ_GRANUL_pano.jpg`. Kaynak: `kaynak/granul_tesisi.html?kare=kapak|ekstruder|kesici`.

Hat: 1 balya + besleme konveyörü → 2 kırıcı → 3 yüzdürme-batırma havuzu → 4 sürtünmeli yıkama → 5 santrifüj kurutucu → (pnömatik boru) → 6 ekstrüder → 7 eriyik filtresi + kalıp → 8 su banyosu → 9 granül kesici → 10 big bag.

Senaryo taslağı (~75 sn):
| Sn | Pafta | Dış ses |
|---|---|---|
| 0–5 | FIG. 01, kamera hattın üstünden süzülür | Çöpe attığın plastik şişe, on makineden geçip pirinç tanesi kadar granüle döner. |
| 5–14 | 1–2 vurgulanır | Önce balyalar açılır, kırıcı şişeleri tırnak büyüklüğünde pullara parçalar. |
| 14–28 | 3 havuz: yeşil pullar dibe, turuncu kapaklar yüzeye | İşin garip tarafı burada. Şişenin gövdesi suda batar, kapağı yüzer. Çünkü ikisi farklı plastik. Tesis onları suyla ayırır. |
| 28–36 | 4–5 | Pullar sürtünerek yıkanır, sonra dakikada binlerce devirle dönen kurutucuda suyu atılır. |
| 36–52 | FIG. 02 ekstrüder kesiti, vida döner, 3 bölge | Kalbi ekstrüder. Uzun bir vida pulları ileri iter, sıkıştırır, ezer. Isıtıcılar yalnız yardım eder; erimeyi asıl sürtünme yapar. |
| 52–58 | Elek vurgusu | Eriyik ince bir elekten süzülür. Kum, kâğıt, metal ne kaldıysa burada takılır. |
| 58–70 | FIG. 03 gece paftası: iplikler, su, bıçak | Kalıptan spagetti gibi iplikler çıkar, soğuk sudan geçip sertleşir. Dönen bıçaklı merdane onları milimetrelik granüllere doğrar. |
| 70–75 | Big bag dolar | Bu granül yeniden eritilip boru, kasa, lif olur. İşte böyle. |

Doğrulanacak: kurutucu devri, ekstrüder sıcaklık aralığı (PE/PP için yaklaşık 180–240 °C), PET yoğunluğu (~1,38 g/cm³) ve PE/PP'nin (<1 g/cm³) yüzmesi. Sayılar üretimden önce kaynaktan teyit edilecek. (testit3d'de tek makinelik "plastic granule machine" var; bizimki tüm tesis hattı.)

## Sıradaki büyük sistemler
| # | Tesis | Ters köşe başlık | 3 pafta (hat · kalp · detay) | Faz şeridi |
|---|---|---|---|---|
| 1 | Güneş enerjisi santrali (GES) | "Panel doğru akım üretir, şebeke alternatif ister. Arada her şeyi inverter çevirir." | Saha izometrik · inverter kesiti · trafo köşkü | Işık · DC · İnverter · Şebeke |
| 2 | Hidroelektrik santrali (baraj) | "Barajın gücü suyun miktarından değil, düştüğü yükseklikten gelir." | Baraj + cebri boru · türbin kesiti · jeneratör | Rezervuar · Düşüş · Türbin · Elektrik |
| 3 | Çimento fabrikası | "Çimento, 1400 dereceye kadar ısıtılan dönen dev bir fırından çıkar." | Hat · döner fırın kesiti · klinker soğutucu | Kırma · Öğütme · Pişirme · Paketleme |
| 4 | İçme suyu arıtma tesisi | "Musluğa gelen su önce bir çamur havuzunda dinlenir." | Hat · çökeltme havuzu · kum filtresi | Alma · Pıhtılaştırma · Süzme · Dezenfeksiyon |
| 5 | Atık su arıtma | "Pis suyu temizleyen asıl işçiler bakteriler." | Hat · havalandırma havuzu · çamur | Izgara · Çökeltme · Bakteri · Deşarj |
| 6 | Cam şişe fabrikası | "Cam şişe bir damla erimiş camın havayla şişirilmesiyle doğar." | Ergitme fırını · damla kesici · kalıp | Harman · Ergitme · Şekil · Tavlama |
| 7 | Rüzgâr santrali (tek türbin + saha) | "Kanat ucu saatte yüzlerce kilometre hızla döner, göbek ise ağır." | Saha · nasel kesiti · kanat açısı | Rüzgâr · Kanat · Dişli · Şebeke |
| 8 | Ark ocaklı çelik tesisi | "Hurda araba, elektrik arkıyla erir ve inşaat demirine döner." | Hat · ark ocağı · sürekli döküm | Hurda · Ark · Döküm · Haddeleme |
| 9 | Kâğıt fabrikası | "Kâğıdın yüzde 99'u başta sudur." | Hat · elek bölümü · kurutma silindirleri | Hamur · Elek · Pres · Kurutma |
| 10 | Un fabrikası | "Un tek seferde öğütülmez; buğday onlarca kez ezilip elenir." | Hat · valsli değirmen · elek | Temizleme · Kırma · Eleme · Paket |
| 11 | Süt/UHT tesisi | "Kutu süt birkaç saniyeliğine 140 dereceyi görür." | Hat · plakalı eşanjör · aseptik dolum | Kabul · Isıl işlem · Soğutma · Dolum |
| 12 | Doğalgaz kompresör istasyonu | "Gaz boruda kendi kendine akmaz; yol boyunca tekrar tekrar itilir." | Hat · kompresör · soğutucu | Giriş · Sıkıştırma · Soğutma · Çıkış |

Not: GES, rüzgâr ve hidroelektrik Ömer'in enerji alanına bağlanır; Türkiye verisi (kurulu güç vb.) kullanılacaksa kaynak şart. Sayısal başlıklar (1400 °C, %99, 140 °C) üretimden önce doğrulanacak.

## Üretilenler (10.12.2026, tamamen kodla)
12 tesisin hepsi 3 pafta olarak üretildi. Kaynak `kaynak/<sayfa>.html` (ortak çekirdek `lib/pafta.js`), çıktı `kareler/<ÖNEK>_<kare>.png` + `<ÖNEK>_pano.jpg`. Yeniden üretmek için: `bash kaynak/uret.sh <sayfa> <ÖNEK> k1 k2 k3`.

| # | Sayfa | Önek | Kareler |
|---|---|---|---|
| 1 | ges | KZ_GES | kapak · inverter · trafo |
| 2 | hes | KZ_HES | kapak · turbin · jenerator |
| 3 | cimento | KZ_CIMENTO | kapak · firin · siklon |
| 4 | su_aritma | KZ_SUARITMA | kapak · cokeltme · filtre |
| 5 | atiksu | KZ_ATIKSU | kapak · havuz · curutucu |
| 6 | cam | KZ_CAM | kapak · kalip · firin |
| 7 | ruzgar | KZ_RUZGAR | kapak · nasel · kanat |
| 8 | celik | KZ_CELIK | kapak · ark · dokum |
| 9 | kagit | KZ_KAGIT | kapak · elek · kurutma |
| 10 | un | KZ_UN | kapak · vals · elek |
| 11 | sut | KZ_SUT | kapak · esanjor · dolum |
| 12 | dogalgaz | KZ_DOGALGAZ | kapak · kompresor · sogutucu |

Doğrulanacak sayılar (yayından önce kaynakla): rüzgâr 12 / 1500 dev/dk, kule ≈100 m; ark ≈3000 °C+, çelik ≈1600 °C, döküm ≈1 m/dk; kâğıt %1 lif, kurutma ≈150 °C; un tavlama %16 nem 24 sa, vals hız oranı 2,5:1, plansifter "yirmi kat"; UHT 135–140 °C 2–4 s; kompresör 50→75 bar, 5000–10000 dev/dk, soğutucu 60→40 °C; cam ≈1100/1500 °C.
