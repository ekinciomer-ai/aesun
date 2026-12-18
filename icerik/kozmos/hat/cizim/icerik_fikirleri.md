# Kozmos Lab · Çizim Seti: Teknoloji — içerik fikirleri

Tarz: testit3d teknik çizim paftası (bkz. `dna_karti.md`). Tamamen kodla (three.js + Playwright + ffmpeg), ücretsiz. Kullanıcı kararı (10.12.2026): ev aleti değil, **teknolojik** konular.

testit3d'de zaten olanlar (yapma): SMPS güç kaynağı, pick-and-place, amfi, akıllı TV, laptop soğutma, telefon, HDD, SSD, GPU, anakart, RAM, CPU, kablolar, fiber, Wi-Fi modem, jet motoru, EV scooter, robot kol eklemi, nükleer santral.

## Hazır örnek: Fırçasız drone motoru (KZ-DM-001)
Kareler (2160x3840): `kareler/KZ_DRONE_kapak.png`, `_adim.png`, `_karanlik.png`, pano `KZ_DRONE_pano.jpg`. Kaynak: `kaynak/drone_motor.html?kare=kapak|adim|karanlik`.

Senaryo taslağı (~60 sn):
| Sn | Pafta | Dış ses |
|---|---|---|
| 0–4 | FIG. 01, pervane döner, kesit açılır | Drone motorunda dönen kısım dışarıda. Bobinler yerinden hiç kıpırdamaz. |
| 4–14 | Hayalet çan kalkar, 14 mıknatıs görünür | Dıştaki çanın içine sırayla kuzey ve güney mıknatıslar dizili. Pervane bu çana bağlı. |
| 14–30 | Faz şeridi 6 adım akar, A/B/C dişleri sırayla yanar, mavi oklar | Sürücü kart bobinlere sırayla elektrik verir. Mıknatıslar açılan dişe çekilir; tam yetiştikleri an akım bir sonrakine geçer. Altı adım, bir elektrik turu. |
| 30–42 | İşin garip tarafı: 12 diş / 14 mıknatıs etiketi, çan küçük açıyla döner | İşin garip tarafı: bir elektrik turunda çan tam tur atmaz, sadece yedide bir döner. Bu yüzden bu motorlar yavaş ama güçlü döner, dişli kutusu gerekmez. |
| 42–54 | Patlatılmış görünüm (gece paftası) | Fırça yok, kıvılcım yok. Dönen parçaya kablo gitmez. Aşınan tek parça rulman. |
| 54–60 | Kapanış | Dönen dışarıda, duran içeride. İşte böyle. |

Doğrulanacak: 12 diş / 14 mıknatıslı sargıda elektrik turu ile mekanik tur oranı (7 kutup çifti → 1/7) kaynaktan teyit edilecek.

## Diğer teknoloji paftaları
| # | Pafta | Ters köşe başlık | Faz şeridi |
|---|---|---|---|
| 1 | Lityum-iyon pil hücresi (18650 kesit) | "Pil elektrik depolamaz; lityumu bir taraftan öbürüne taşır." | Şarj · Dolu · Deşarj · Boş |
| 2 | Güneş paneli hücresi | "Panel ışığı değil, ışığın kopardığı elektronu toplar." | Foton · Kopma · Ayrışma · Akım |
| 3 | MEMS ivmeölçer (telefon döndürme) | "Telefonun ekranı çevirmek için içinde saçtan ince yaylı bir tarak taşıyor." | Dik · Eğim · Kapasite farkı · Döndür |
| 4 | Kablosuz şarj (Qi) | "Telefona kablo yok, ama iki bobin arasında görünmez bir trafo var." | Alan · İndükleme · Doğrultma · Şarj |
| 5 | CMOS kamera sensörü | "Telefon kameran renk görmez; her pikselin önünde renkli bir filtre var." | Işık · Filtre · Elektron · Sayı |
| 6 | Mekanik klavye anahtarı | "Tuş dibe inmeden harf yazılıyor: temas yolun yarısında." | Boşta · Basış · Temas · Dönüş |
| 7 | Optik mouse | "Mouse'un altında saniyede binlerce fotoğraf çeken küçük bir kamera var." | Işık · Görüntü · Kıyas · İmleç |
| 8 | LiDAR | "Robot süpürge odanı ışığın gidip gelme süresiyle ölçüyor." | Atım · Yansıma · Süre · Nokta bulutu |
| 9 | 3D yazıcı ekstrüderi | "Yazıcı plastiği eritip ince bir şerit gibi kat kat diziyor." | Besleme · Erime · Yığma · Soğuma |
| 10 | Elektrikli araç motoru + rejeneratif fren | "Frene bastığında motor jeneratöre dönüşüp aküyü dolduruyor." | Çekiş · Seyir · Fren · Şarj |
| 11 | Rüzgâr türbini nasel kesiti | "Kanatlar dakikada birkaç tur döner, jeneratör ise çok daha hızlı." | Rüzgâr · Kanat · Dişli · Elektrik |
| 12 | Quadcopter dengesi (4 motor) | "Drone dönmek için bir motoru hızlandırmaz, çaprazdaki ikisini yavaşlatır." | Askı · Yükseliş · Dönüş · İleri |
| 13 | Gürültü engelleyen kulaklık | "Kulaklık sessizliği gürültünün tersini çalarak yaratıyor." | Mikrofon · Ters dalga · Toplama · Sessizlik |
| 14 | Akıllı saat nabız sensörü | "Saat nabzını bileğindeki kanın ışığı ne kadar yuttuğuna bakarak sayıyor." | Işık · Emilim · Dalga · Nabız |

Sayısal iddialar (saniyedeki kare sayısı, devir oranları vb.) üretimden önce kaynaktan doğrulanacak.

## Hareketli sürüm (sonraki adım)
Aynı HTML'e `?t=` zaman parametresi eklenir, 30 fps kare kare render, ffmpeg ile birleştirilir; ses ücretsiz Chatterbox/VoxCPM. Faz şeridinde imleç akar, dişler sırayla yanar.

## Arşiv
Rezervuar paftası (`kareler/KZ_REZERVUAR_*`) kullanıcı tarafından reddedildi: konu fazla günlük, teknolojik değil.
