---
name: animasyon-karakter-rehberi
description: Animasyon karakteri, sahne, duygu, kamera, ışık, ses, doku ve şehir tasarlarken kullanılacak rehber (Higgsfield Passport Rush + karakter tutarlılığı videolarından ve Pumpkin 3 denetiminden). Karakter oluştururken, sahne promptu yazarken, video kontrol ederken kullan.
---

# Animasyon ve Karakter Rehberi

Kaynaklar (Aralık 2026):
- Higgsfield Animation, "Master AI Animation in 3 Steps" (Passport Rush tam döküm, 47 dk, YouTube qqX2U9uk4Pg)
- Higgsfield Animation, "The Only Industry-Level Pipeline for AI Animated Characters" (24 dk, YouTube _m7oNOKvm_w)
- Pumpkin 3 (Karlı Balon) kare kare öz denetim

İki üretim yolu için geçerli:
- **AI yolu** (Higgsfield MCP: SOUL 2.0 görsel + Seedance 2.5 video). Kredi harcar, her üretimden önce fiyat sorulur.
- **Kod yolu** (yumurta-stili motoru, three.js). Ücretsiz. Bu rehberin "fizik, temas, ışık, ses" kuralları buraya da uygulanır.

---

## 1. Temel ilke: önce varlık, sonra sahne ("asset-first")

- Filmin kalitesini giriş görselleri belirler. Bulanık ya da tutarsız referans, filmin her karesini bozar.
- Karakteri **asla sadece yazıyla** tarif edip sahneye geçme. Aynı tarifle ikinci sahnede göz şekli ve kıyafet değişir (videoda kahvaltı sahnesi testi).
- Sıra: hikâye ve storyboard → varlık listesi (karakter, nesne, mekân) → her varlığa referans → karmaşık sahnelere ön çekim (previs) → sahne üretimi → seçme ve kurgu.
- Proje düzeni: proje > sahne klasörü > `varliklar/` alt klasörü. Her şeyin adı ve sırası baştan belli.
- "Varlık sorumlusu" rolü: referansların tutarlılığını denetleyen kişi. Bizde bu kontrolü Claude yapar ve listeyi tutar.
- Seçim gerekçesi "güzel görünüyor" olmamalı. Görsel hikâyeye ve dünyaya uymalı.

## 2. Karakter tasarımı

### 2.1 Karakter kartı (her karakter için doldur)

| Alan | Örnek |
|---|---|
| Ad, yaş, rol | Pumpkin, ~7, anlatıcı ve kahraman |
| Kişilik (3 sıfat) | meraklı, sabırlı, küçük şakacı |
| Mizaç ve tik | konuşurken başını yana eğer; heyecanlanınca parmak ucunda yükselir |
| Ses | parlak, doğal; hızlı başlar, cümle sonunda yavaşlar |
| Silüet ve şekil dili | yuvarlak = dost, köşeli = sert, ince-uzun = çevik, alt ağır = sağlam ya da komik |
| Oranlar | baş/boy oranı, omuz, bacak uzunluğu (sayıyla yaz) |
| Ayırt edici işaretler | saç rengi, atkı, aksesuar: her sahnede görünmeli, arkadan bakışta da |
| Renk paleti | 3-4 ana renk + 1 vurgu rengi; kalabalıkta ayırt edilecek renk |
| Malzeme ve doku | cilt (mat, boyalı), saç (tutam, fırça izi), kumaş (örgü, kat yeri) |
| Hareket ağırlığı | hafif-zıplayan / ağır-yavaş; yürüme temposu |
| Duygu sınırı | en büyük tepkisi ne kadar büyük olabilir (göz büyümesi ölçüsü) |
| Durum sürümleri | temiz, dağınık, yorgun, ıslak, karlı, hasta... her biri ayrı referans |

Videolardan kurallar:
- **Kıyafeti adıyla değil tarifiyle yaz.** "Pijama" değil: "sarı gülen yüz baskılı beyaz tişört, açık gri pantolon, gri çorap".
- **Kardeş ve aile:** yeni karakteri mevcut karakterin sayfası referans verilerek üret (Passport Rush'ta kardeş kızın sayfasından türetildi; benzemedi, saç rengi kızılla eşitlendi).
- **İkili karakterler:** zıt silüet kullan (Gordo kısa-geniş, Flaco uzun-ince). Kovalamacada hangisinin hangisi olduğu silüetten anlaşılmalı.
- **Kalabalıkta ayırt etme:** gelin beyaz, damat siyah, kalabalık kırmızı. Bir figürü öne çıkarmak gerekirse ön çekimde farklı renk (ör. kılıçlı ninja mor), finalde kalabalık rengi.
- **Kişiliği yüz yapısında koru:** Passport Rush kızında alçak "kafatası tepesi" karakterin kimliğiydi. Görsel modeller bunu yükseltip "sıradan AI kızı" yaptı. Kimliği taşıyan 2-3 yüz oranını kartta açıkça yaz ve her üretimde kontrol et.
- Figüran kalabalığı tek sayfada: 2 sıra, önde çocuklar, arkada uzunlar, grup fotoğrafı gibi iç içe, bavullar önde. Her figüranı ayrı tasarlama.
- Ünlü karaktere benzeyen tasarım yok, gerçek marka ve logo yok (telif kuralı).

### 2.2 Karakter sayfası (görsel referans)

Düzen: beyaz ya da düz gri zemin; tam boy önden + arkadan + ayrı büyük yüz portresi. 4:3. Ek olarak ifade ızgarası.

Prompt kalıbı (SOUL 2.0):
> Karakter sayfası: [yaş, beden, ten, saç], [kıyafet tarifi], [aksesuar]. Tam boy önden görünüş, arkadan görünüş ve büyük yakın portre; düz beyaz zemin. Stil: [stil], dolu üç boyutlu formlar, boyalı fırça dokusu, hafif renk oynaması, yönlü ışık. Fotoğraf cilt dokusu yok, düz grafik ya da cel-shading yok.

Model karşılaştırması (videodaki test):

| Model | Güçlü | Zayıf |
|---|---|---|
| Nano Banana 2 | ön-arka tutarlı, temiz | düz, hacimsiz, "çıkartma" gibi |
| GPT Image 2.5 | prompta en sadık, hacimli | plastik, parlak "oyuncak bebek", fırça izi yok |
| Seedream 5.0 Pro | çekici yüz, en "animasyon" | genç ve ince yapar; arkada bilekliği kaybetti |
| **SOUL 2.0 (seçilen)** | fırça izi, düzlemlerle boyanmış ışık-gölge, doğru oranlar, soğuk ışık + sıcak gölge | mevcut görseli düzenleyemez |

Sayfayı kontrol listesi: hacim var mı, doku boyalı mı, oranlar tarife uyuyor mu, ön ve arka aynı mı (aksesuarlar dahil), renkler sahneye uyuyor mu.

### 2.3 Video karakter kartı (en iyi yöntem)

Görsel modelle düzenleme (makyaj silme, dağınık saç) stili ve oranı bozar, plastik doku ve "AI izi" getirir. Çözüm: **düzenlemeyi video modeli yapar.**

- **360° dönüş videosu:** karakter dönen platformda nötr duruyor, kamera bir tam tur. 10 sn, 3:4, 1080p, sessiz. İstenen değişiklik (makyajı kaldır) aynı videoda yapılır.
- **Gelişmiş kart ("oyuncu seçme kaydı"):** önce yarım boy, karakter konuşur ("Oh, hi! How are you?") ve el kaldırır (biraz geç: kişilik). 4. saniyede tam boy 360° tura kesme. Eller cepte, ayak üstünde sallanır, durur, adım atmadan ağırlığını sağa sola verir. "Animasyonu duraklı tut, kamera akıcı dönsün. Müzik ve altyazı yok." 12 sn, kare.
- Kart; görünüş + ses + mizaç + hareket ağırlığını birlikte taşır. Sahnede görsel yerine bu video verilince oyunculuk ve ses tutarlı olur.
- Sahne promptunda yaz: "Görünüşü ve sesi videodan al; stüdyoyu, dönen platformu, sessizliği ve ayakta duruşu alma."
- **Durum sürümleri ("yaşat, tarif etme"):** Dağınık görünüm için "dağınık yap" deme. Karakteri o duruma soktur: "Soldan bir rüzgâr yalnız saçını ve kıyafetini dağıtır, sonra durur; poz, yüz ve kamera sabit. Dağınık hali tut." Videodan bir kare al, yeni referans o olsun.
- **Yaş ve hastalık sürümleri:** tek videoda 3 sürüm, her biri 3 sn, düz kesme, aynı çerçeve ve ışık: (1) asıl, (2) genç: koyu saç, sıcak renkli giysi, (3) hasta: solgun yorgun yüz, örgü bere, hastane önlüğü.
- **Yaratık:** önce tasarım (SOUL 2.0 + elle rötuş), sonra "oyuncu seçme kaydı": tur + nefes + bir şey fark eder + gövdeyi genişletir + uzun hırıltı, ağız ve gövde birlikte. Yaratığın kendi beden dili kuralları yazılır (omurga kalkar, karın ışır, gözler kısılır, dokunaçlar fırlar ve uçları yanar).

## 3. Duygu ve oyunculuk

### 3.1 Kurallar
- **Sırayı yaz:** duygu değişimini adım adım ver. "Sırt çantasını açar → içine bakar → endişelendikçe hızlanır → hatırlayınca donar." Sıra verilmezse model büyük tepkiyi baştan verir.
- **Ölçü ver:** "Gözler normal boyut ve şekilde kalsın, tepki küçük olsun." "Kızarsın" yazınca suratı kıpkırmızı oldu; kaldırıldı.
- **Donma anı:** "Donar; başı sabit, yalnız gözleri kediye kayar." Komedinin yerleşmesi için duraklama bırak.
- **Küçük hareketler düşünceyi gösterir:** dönmeden önce kısa bakış = bir şey fark etti; duraklama = kararsız; ağırlık aktarma = huzursuz.
- **Ses gerekçesi:** sesin bir tepkiye yol açtığı sahnede sesi görüntü kadar dikkatle yönet (yaratık bağırır → kız kulaklarını kapatır).
- **Sakin dramatik oyunculuk** en zor olandır. Görsel referans yerine ses ve mizaç taşıyan video kartla yapılır (hastane sahnesi: baş dönüşü, fısıltı, gözü dolan hafif gülümseme).
- Figüranlar tepki verir: "Sıradakiler onu birer birer fark eder, sırada kalırlar ama izlerler." Memur: "dik oturur, başını kaldırır, kısa profesyonel gülümseme, elini uzatır, bekler." "Yorgun" yazınca eve gitmek isteyen biri çıktı; niyet açık yazılmalı.

### 3.2 Duygu geçiş sözlüğü (prompta ve kod ifadesine çevir)

| Duygu | Yüz | Beden | Ses ve zaman |
|---|---|---|---|
| Merak | kaşlar hafif yukarı, baş yana eğik, göz hedefte | öne eğilir | kısa sessizlik |
| Şaşkınlık | gözler açılır, ağız "o", kaşlar yukarı | geri sıçrama, eller havada | nefes çekme; 0,3-0,5 sn donma |
| Heyecan | geniş gülüş, parlak göz | parmak ucunda yükselme, zıplama, el çırpma | hızlanan konuşma |
| Korku | göz beyazı görünür, kaşlar yukarı ve içe | omuzlar kalkar, büzülür, geri adım, titreme | kesik nefes, fısıltı |
| Endişe | kaş ortası yukarı, dudak ısırma | elleri ovuşturur, sağa sola bakar, ağırlık aktarır | duraklamalı cümle |
| Panik | göz kaçışı, ağız açık | aranma hızlanır, nesneler düşer | hızlı nefes |
| Yorgunluk | göz kapakları yarı, ağız gevşek | omuzlar düşük, yavaş, sürüklenen adım, nefes nefese | uzun nefes, yavaş konuşma |
| Rahatlama | gözler kapanır, uzun nefes | omuzlar düşer, masaya yaslanır | iç çekiş |
| Utanç | bakış aşağı, hafif kızarma (abartma) | elleriyle kapatır, küçülür | kısa gülüş |
| Mutluluk | göz kenarı kırışır, yanak yukarı | açık beden, zıplama | kahkaha, yükselen ton |
| Üzüntü | kaş ortası yukarı, dudak aşağı, göz dolması | baş eğik, yavaş | fısıltı, titreyen ses |
| Şefkat | hafif gülümseme, yumuşak bakış | başı yana çevirir, yaklaşır | yumuşak, yorgun ses |
| Kararlılık | kaşlar aşağı, çene ileri | dik duruş, hızlı adım | net, kısa cümle |
| Soğuk / üşüme | yanak ve burun kızarık, dudak titrer | kollar gövdeye sarılı, ayak değiştirme, titreme | ağızdan buhar çıkar |

Geçişler tek karede değil 3 adımda olur: **fark etme → işleme → tepki.** Örnek korku → merak → sevinç: göz kapalı büzülme → bir göz aralanır (kaçamak bakış) → iki göz açılır, ağız "o" → yavaş gülümseme → ayağa kalkış.

## 4. Kamera ve çekim planı

- **Storyboard güdümlü** çalış (az diyaloglu filmde). Şakaların ve aksiyonun yerleşimi çizimle planlanır.
- Storyboard çizimini video modeline referans verme: model çizimi sahneye nesne olarak koydu. Kamera açılarını yazıyla anlat.
- **Ön çekim (previs) ne zaman:** kamera karakteri takip ediyorsa, açı kesinse, olayların sırası ve konumları önemliyse ya da 15'ten fazla deneme bekleniyorsa. Basit çekimler doğrudan üretilir.
- Previs'te basit şekil (blok) kullan. Detaylı model, modelin kamera görüşünü bozar. Balonu "pembe blok" yapınca güzergâh ve boyut doğru çıktı. Promptta yaz: "Bloklar yer tutucudur; hareketi, yolu ve boyutu bloktan, görünüşü referans görselden al."
- Ölçek sayfası: dev nesnenin yanında küçük karakterler (balon ve kız).
- Yerleşim çizimi: kim nereye tutunuyor, renkle (pembe balon, beyaz gelin solda, turuncu kız ortada, siyah damat sağda).
- **Yön sürekliliği:** üç çekimlik bir uçuşta yön karıştı (karakter ters yöne uçuyor gibi). Çözüm: çekim sayısını azalt (3 → 2), aynı hareketi tek çekimde tut.
- Bir üretimin içindeki çekimleri ayrı ayrı seç. Bir üretimden açılış, başka birinden tepki alınır.
- Kareden yeni referans: beğenilen çekimden kamera açısı, telefon yakın planı ve karakter önden görünüşü kare olarak alınıp yeni üretime verilir.
- Netlik geçişi (rack focus): önce nesne yakında ve net (pasaport), kapı bulanık; karakter girince netlik ona geçer.
- Alçak açı (masanın arkasından yukarı bakış) rahatlama anına yakınlık verir.
- Kahraman uçarken açılar değişse bile hareket sürmeli; montaj tek uçuş gibi okunur.
- Kalabalık doldurma: seçilen videonun üstüne, ana tepkiden dikkat dağıtmayan yavaş yürüyen figüranlar eklenir.

## 5. Işık, zaman akışı, renk

- **Işık yönü çekimler arasında aynı kalır:** "ılık gün batımı, ışık iki çekimde de aynı taraftan." Bulutlu gün ışığı gün batımına çevrildi.
- Komşu sahnelerin ışığını taşı (düğün sahnesi çevresindeki gün batımını korudu).
- Günün saati hikâyeyle ilerler: sabah (umut) → öğle (koşuşturma) → gün batımı (doruk) → akşam (çözülme). Her geçişte gölge boyu ve rengi değişir.
- Soğuk ışık + sıcak gölge (veya tersi) boyalı stile derinlik verir.
- Renkçi, çekimleri arka arkaya izleyip sahneden sahneye renk sıçramasını engeller.
- Karakter sayfası aydınlık ve düz zeminde olmalı. Karanlık, parlamalı sayfa sonraki her çekimi bozar.

## 6. Ses ve nesne uyumu

- Ses ve efekt üretimden gelir, sonra elle ince ayar yapılır. AI sesleri yapay duyulabilir; bu yüzden ses ayrıca yönetilir (ses modeli ya da kendi TTS'imiz).
- **Her görünür olaya sesi:** bavul tekerleği karo üstünde, fermuar, korna, lastik sürtmesi, kumaş yırtılması, dokunma ve düşme sesi.
- Ortam katmanı: uzak konuşmalar, anons zili, yankı. Sessiz sahne bile oda sesi taşır (klavye tıkı, fare tıkı).
- Ses tepkiyi doğurur; zamanlama: önce ses, 0,2-0,4 sn sonra tepki.
- Yaratığın sesi kimliğinin parçasıdır, insan karakterin sesi gibi.

## 7. Nesneler, doku ve fizik

- Nesne sayfası ön ve arka görünüşle hazırlanır. Yine de model nesnenin yönünü karıştırabilir (balon önü-arkası). Yönü promptta tekrar yaz.
- **Malzemeyi göster:** şişme balon = görünür dikiş ve kıvrımlar, gergin kumaş, kol-gövde birleşiminde gerginlik, alttan bakış (devlik).
- Model ince detayları atlar (balon ipleri): elle eklenir ya da ayrıca istenir.
- Konum ve boyutu sayıyla ver: "kutu sırt çantasından 30 cm dışarı taşar, oyuncak kutunun içinde."
- **Fizik tarifi:** "Ön aşağı iner, arka kalkar; araba durunca Flaco ileri gitmeye devam eder. Lastikler yuvarlak kalır, araba sekebilir ama tekerler basık görünmez."
- Rüzgârla kıyafet: önce karakteri tek başına rüzgâr testine sok, sonucu sahneye referans ver.
- Rötuş: SOUL çıktısının üstüne fırça darbeleri boyanır; çizim dokusu artar.
- Doku dozu: arka plandaki aşırı gren ve koyu boya detayları gizler. "Daha az doku, daha açık gök" düzeltmesi yapıldı.

## 8. Mekân ve şehir

- **Derinlik katmanları:** ön planda büyük nesne (yakın uçak, çatı), orta planda yapılar, arkada küçülen tekrarlar (terminal, kule). Perspektif, ışık ve gölgeyle derinlik.
- İç mekânda öncü çizgiler: koltuk sıraları, pencere ve tavan çizgileri derinliğe götürür; gün ışığı bir yandan, servis masaları karanlık yanda.
- Şehir: yukarıdan görünüş, kameraya yakın çatı, binalar arasında uzun cadde; üst üste binen binalar yakın-uzak ayrımı verir. Çatıda su deposu, klima üniteleri, havai teller gibi yaşanmışlık detayları.
- Tek şehir görseli palet, ışık ve malzemeyi verir ama yerleşimi vermez. Çatıdan çatıya atlamada boşluk her çekimde aynı olmalı: basit 3D yerleşim (previs) kurulur.
- "Yaşanmış mekân": ad ver (ahşap dolap, kupalar, bitki, buzdolabında fotoğraf, dağınık yatak, gitar, ip lamba).
- Mekân görseli karakterle aynı stilde üretilir.

## 9. Prompt yazım kalıpları

**Sahne promptu sırası:**
1. Model, süre, oran, çözünürlük, ses ("Seedance 2.5, 10 sn, 21:9, 480p, sesli").
2. Referans listesi numarayla ("Görsel 1: karakter kartı, Görsel 2: kırmızı şamandıra...") ve **referansları aynı sırada yükle**.
3. Olayın sırası, duygu adımları (bkz. 3).
4. Kamera: konum, hareket, ne zaman durur ("su seviyesinde hafif kamera, şamandıraya varınca yerleşir").
5. Işık ve zaman.
6. Ses: efektler, müzik var/yok, diyalog satırları.
7. Neyi referanstan almayacağı ("stüdyoyu ve platformu alma").

**Değişiklik turu:** "Aynı sahneyi tekrar üret, her şey aynı, yalnız bir şeyi değiştir: ..." Tek değişken, net karşılaştırma.

**Maliyet:** taslak 480p, final yüksek çözünürlük. Toplu (batch) üret, en iyi çekimi seç. Passport Rush: 9 kişi, 3-4 hafta, ~15.000 üretim, ~30.000 $ kredi (geleneksel: ~1 yıl, 300-750 bin $).

---

## 10. Gerçekçilik ve süreklilik denetimi (her videoda kare kare)

Bu liste Pumpkin 3'te yakalanan hatalardan çıktı; her üretimde (kod ya da AI) uygulanır.

### 10.1 Temas ve yerçekimi
- [ ] Ayaklar zemine, sepete, koltuğa basıyor mu? Hiçbir uzuv zeminin, sepetin, duvarın içinden ya da altından **görünmemeli**. (Pumpkin 3: balon havadayken Limon'un ayakları sepetin altından sarkıyordu; Pumpkin görünmez bir kutunun üstünde duruyordu.)
- [ ] Oturma, çömelme, büzülme gerçek pozla yapılır (diz bükük, gövde kısalır); karakteri aşağı kaydırarak değil.
- [ ] Taşınan nesnenin boyu ve yeri her karede aynı.
- [ ] Rüzgâr varsa saç, atkı, yele, ip ve kumaş aynı yöne hareket eder.

### 10.2 Hikâye ve görüntü uyumu
- [ ] Anlatıcı ne diyorsa o an ekranda görünüyor mu? (Pumpkin 3: "Limon sepetin dibine büzülmüştü" derken Limon hiç görünmüyordu.)
- [ ] Her duygu cümlesinin bir tepki çekimi var mı? (Ateş gürlediğinde Limon'un irkilmesi gösterilmedi.)
- [ ] "Yer küçüldü" gibi ölçek cümlelerinde ön planda referans (sepet kenarı, karakterin eli) olmalı; tek başına zemin yükselme hissi vermez.
- [ ] Duygu geçişi adımlı mı (gözler birden açılmaz; önce tek göz aralanır).

### 10.3 Perspektif ve dünya mantığı
- [ ] Kamera yüksekteyse ufuk çizgisi ve uzak nesneler aşağıda kalır. (Pumpkin 3: balon yüksekteyken arka planda peribacaları göz hizasında görünüyordu.)
- [ ] Hava durumu her yüzeyde: kar yağıyorsa balonun üstünde, sepet kenarında, omuzlarda birikir; soğukta ağızdan buhar, yanak ve burun kızarır, titreme.
- [ ] Boş beyaz gök olmaz: kar sahnesinde bile bulut katmanları, uzak balonlar, ışık huzmesi ile derinlik.
- [ ] Gerçek yerler gerçek gibi: Kapadokya'da peribacaları kümeli ve farklı boylarda, vadiler, bağlar, kaya oyma evler, güvercinlikler; aynı tip kopyalar yan yana dizilmez.

### 10.4 Malzeme ve doku
- [ ] Malzeme ilk bakışta okunuyor mu? (Pumpkin 3: hasır sepet tuğla duvar gibi görünüyordu. Hasır = ince çapraz örgü, düzensiz ton, açık kenar, deri kenar şeridi.)
- [ ] Balon zarfı: kumaş dilim dikişleri, hafif kırışık, alt ağız çevresinde koruyucu bant, tepe valfi; brülör yanınca zarfın içi turuncu parlar.
- [ ] Nesne ölçeği karaktere göre doğru (sepet kenarı çocuğun göğüs hizası; çocuğu tamamen saklamaz).

### 10.5 Ses
- [ ] Görünen her olayın sesi var mı: brülör, ip ve sepet gıcırtısı, rüzgâr, karın sessizliği (müzik inceltilir).
- [ ] Ses ve tepki sırası doğru (ses önce, tepki sonra).

### 10.6 Işık
- [ ] Güneşin yönü tüm sahne boyunca aynı; hava değişince (kar) gölgeler yumuşar, renk soğur.
- [ ] Ateş ve lamba gibi yakın ışık kaynakları karakterin yüzünü renklendiriyor mu?

---

## 11. Kod yolu (yumurta-stili) için uyarlama

- Karakter kartlarında `drop`, `height`, dizi oturuş pozları (`body:'sit'`) kullanılır; içeride duran karakter sepet tabanına basacak biçimde `y` hesaplanır: `y = taban yüksekliği`. Büzülme için `sit` pozu, aşağı kaydırma yok.
- Sepet ya da masa gibi önündeki nesnenin içinden bacak görünmesini önlemek için geniş planlarda karakterin alt yarısı nesnenin içinde kalmalı ya da karakter oturur pozda olmalı.
- Yükseklik hissi: kamera sepet kenarının arkasından, kenar ve el ön planda, zemin aşağıda küçülürken.
- Panorama gökleri kamera yüksekliğine göre seçilir (yer seviyesi ufku yalnız yerdeki setlerde).
- Kar sahnesinde: nesnelerin üstüne kar şapkası, ağız buharı parçacığı, yanak kızarıklığı, hafif titreme.
- Her yeni setten sonra 10. bölümdeki denetim listesi kareler üzerinde uygulanır.

## 12. Bizim kanallara uygulama

- **The Wrong Door (Higgsfield):** her karakter için SOUL 2.0 sayfası → Seedance 2.5 gelişmiş video kartı (tur + ses + mizaç) → sahnelerde görsel yerine video kart. Önce fiyat, sonra onay.
- **Pumpkin ve yumurta kafa serileri (kod):** 2, 3, 4, 10 ve 11. bölümler.
- **Yeraltı, Nasıl Yapıldı:** mekân ve derinlik (8), previs mantığı (4).
- **Kanal içerik fikri:** "Nasıl yaptık" dökümleri izleniyor (Passport Rush dökümü 270 bin izlenme). Kendi üretim sürecimizin kısa dökümleri ayrı içerik olabilir.
