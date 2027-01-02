# Nasıl Yapıldı · konu havuzu (merak kancalı, 3'lü partiler)

Durum: [ ] bekliyor · [~] üretimde · [x] yayına teslim
Motorun bugün desteklediği tipler: nehir, dag, gol. Diğerleri için motora tip eklenir (nokta/çizgi/alan).

## Parti 1 — Türkiye'nin En'leri
- [x] NY_EN_01_NEHIR · En uzun 5 nehir — kanca: "Fırat 2.800 km ama en uzun değil"
- [x] NY_EN_02_DAG · En yüksek 5 dağ — kanca: "5 dağın 3'ü yanardağ"
- [x] NY_EN_03_GOL · En büyük 5 göl — kanca: "2. büyük gölün ortasında yürüyebilirsin"

## Parti 2 — Su (nehir/gol tipi)
- [ ] Türkiye'nin en büyük 5 baraj gölü — kanca: "Atatürk Barajı'nın suyu bir şehri ... kez doldurur" (kaynaklı sayı bul)
- [ ] Denize dökülmeyen nehirler (kapalı havza) — kanca: "Bu nehirler hiçbir denize ulaşmıyor"
- [ ] Sınır aşan nehirler — kanca: "Türkiye'de doğup başka ülkelerde biten 5 nehir"

## Parti 3 — Yer şekilleri (dag tipi + yeni tip)
- [ ] Türkiye'nin 5 yanardağı — kanca: "Kapadokya'yı bir yanardağ yaptı"
- [ ] En derin 5 kanyon — kanca: "Grand Canyon'dan derin bir kanyonumuz var mı?" (kaynakla doğrula)
- [ ] En büyük 5 ova — kanca: "Türkiye'nin ekmeği bu 5 düzlükten çıkıyor"

## Parti 4 — Yapılar (yeni tip: nokta/çizgi; kanal adına en uygun seri)
- [x] En uzun 5 köprü → NY_EN_04_KOPRU (2026-11-19)
- [ ] En uzun 5 tünel — kanca: "Dağın altından ... km"
- [ ] En büyük 5 havalimanı / baraj / GES

## Kural
Her parti: 3 konu kartı + 3 TTS metni + 3 önizleme isteği tek commit. Ömer önizlemeyi onaylamadan final yok.

## Parti 5 — Karışık formatlar (2026-11-18)
- [x] NY_SQ_01_MIRAS · Bilgi şıklı soru: Nemrut, Pamukkale, Göbeklitepe — kanca: "Sonuncusu çoğunu yanıltıyor"
- [x] NY_YM_02_ETLI · Bu yemek hangi ilin: Etliekmek, Ali Nazik, Perde Pilavı
- [x] NY_HF_02_RENK · Görsel hafıza: Kars, İzmir, Bolu (+Samsun, Kayseri)

## Parti 6 — Karışık formatlar (2026-11-19)
- [x] NY_EN_04_KOPRU · En uzun açıklıklı 5 asma köprü — kanca: "2.023 m aslında bir tarih"
- [x] NY_BL_02_HAVA · Hava rekorları: Rize yağış, Çaldıran −46,4, Sarıcakaya 49,5, Silopi 50,5 — kanca: "97 derece fark"
- [~] NY_YM_03_UNLU · Bu yemek hangi ilin: İskender (Bursa), Boyoz (İzmir), Künefe (Hatay) — final hazır; havuz 14 gün kuralıyla reddetti (NY_YM_02_ETLI), 02.12 sonrası yeniden teslim

## Parti 7 — Karışık formatlar (2026-11-20)
- [x] NY_SQ_02_YAPI · Bilgi şıklı soru "Bu yapı hangi ilde?": Sümela (Trabzon), Safranbolu (Karabük), İshak Paşa Sarayı (Ağrı)
- [x] NY_HF_03_HARITA · Görsel hafıza "5 saniyelik harita testi": Mardin, Muğla, Artvin (+Ankara, Konya)
- [x] NY_YM_04_TATLI · Bu tatlı hangi ilin: Katmer (Gaziantep), Pişmaniye (Kocaeli), Kemalpaşa (Bursa)
- Not: havuz "aynı konu" kontrolü `baslik_bant` ile yapılıyor; her videoda farklı bant kullan (YM_03 bu yüzden reddedildi).

## Parti 8 — Karışık formatlar (2026-11-21)
- [x] NY_EN_05_NUFUS · En kalabalık 5 il (TÜİK ADNKS 2025) — kanca: "Türkiye'nin üçte birinden fazlası sadece 5 ilde"
- [x] NY_BL_03_PLAKA · Plaka kodlarının sırrı: Zonguldak 67, Düzce 81, Kahramanmaraş 46, Mersin 33 (İçel) — kanca: "Mersin M ile başlıyor, neden 33?"
- [x] NY_SQ_03_GOL · Bilgi şıklı soru "Bu göl hangi ilde?": Uzungöl (Trabzon), Salda (Burdur), Nemrut Krater Gölü (Bitlis) — tuzak: Adıyaman
- Not: EN_05 (~43 sn) ve BL_03 (~41 sn) hedefin (45-60 sn) biraz altında; sonraki partilerde metni biraz uzat.

## Parti 9 — Karışık formatlar (2026-11-22)
- [x] NY_YM_05_LEZZET · Bu lezzet hangi ilin: Tokat kebabı (Tokat), Edirne tava ciğeri (Edirne), Kayseri mantısı (Kayseri) — kanca: "Bir kaşığa 40 tanesi sığmalı"
- [x] NY_HF_04_RENK · Görsel hafıza "Renkli iller testi": Diyarbakır, Çanakkale, Sinop (+Eskişehir, Adana)
- [x] NY_BL_04_UNESCO · UNESCO'nun ilk 3 Türk mirası (1985): İstanbul, Göreme-Kapadokya, Divriği — kanca: "Üçüncüsünde 800 yıllık hastane var"
- Not: Gemini YM_05 için ilk denemede 8 sn kısa ses döndürdü (hizalama hatası); metin hafif değiştirilip yeniden okutuldu. Süreler 64/73/79 sn — hedefin üstünde; sonraki partilerde metni kısalt.

## Parti 10 — Karışık formatlar (2026-11-23)
- [x] NY_EN_06_BARAJ · En büyük 3 baraj gölü: Ilısu 313, Keban 675, Atatürk 817 km² — kanca: "Türkiye'nin 3. büyük gölünü insanlar yaptı". Karakaya (268/298) ve Hirfanlı (263–280) kaynaklarda çelişkili olduğu için liste 3'le sınırlandı.
- [x] NY_SQ_04_SELALE · Bilgi şıklı soru "Bu şelale hangi ilde?": Muradiye (Van), Tortum (Erzurum), Kapuzbaşı (Kayseri) — tuzak: Niğde/Adana
- [x] NY_HF_05_OYUN · Görsel hafıza "Haritada hafıza oyunu": Hatay, Afyonkarahisar, Muş (+Sivas, Balıkesir) — turuncu/mor/mavi soruldu
- Not: Süreler 55/62/65 sn; havuza teslim, plan 17-19.12 13:00 (onay bekliyor). SQ_04 hedefin biraz üstünde.

## Parti 11 — Karışık formatlar (2026-11-24)
- [x] NY_YM_06_TAT · Bu tat hangi ilin: Leblebi (Çorum), Pastırma (Kayseri), Maraş dondurması (Kahramanmaraş) — kanca: "Sadece 3 malzeme". Cezerye: serbest lisanslı uygun fotoğraf yok, pastırmayla değiştirildi.
- [x] NY_SQ_05_ANTIK · Bilgi şıklı soru "Bu antik kent hangi ilde?": Efes (İzmir), Afrodisias (Aydın), Ani (Kars) — tuzak: Denizli
- [x] NY_BL_05_UNVAN · Unvanını Meclis'ten alan iller: Gazi (1921), Kahraman (1973), Şanlı (1984) — kanca: "En yenisi hangisi?"
- Not: Süreler 82/81/63 sn; havuza teslim, plan 20-22.12 13:00 (onay bekliyor). Gemini Puck yavaş okudu; YM/SQ hedefin çok üstünde — sonraki şıklı/yemek videolarında metni ~%30 kısalt. BL_05 ilk denemede 13 sn kısa ses (kanca metni değiştirilip yeniden okutuldu).

## Parti 12 — Karışık formatlar (2026-11-25)
- [x] NY_EN_07_TENHA · En az nüfuslu 5 il (TÜİK ADNKS 2025): Kilis, Gümüşhane, Ardahan, Tunceli, Bayburt — kanca: "Bir İstanbul ilçesine bu ilden 12 tane sığar" (Esenyurt 1.003.905 / Bayburt 82.836)
- [x] NY_HF_06_ILLER · Görsel hafıza "5 saniye bak, hatırla": Yalova, Zonguldak, Bilecik (+Tokat, Aydın) — kırmızı/mavi/yeşil soruldu
- [x] NY_BL_06_SINIR · Komşu ülkesi en çok olan il: Edirne, Hakkari, Şırnak, Ardahan (2 ülke) → Iğdır (3 ülke) — kanca: "Bir ilimiz tam 3 ülkeyle komşu"
- Not: Süreler 50/60/44 sn; havuza teslim, plan 23-25.12 13:00 (onay bekliyor). BL_06 ilk denemede Gemini 10,6 sn kısa ses döndürdü (kanca metni değiştirilip yeniden okutuldu); 44 sn ile hedefin biraz altında — 93 kelime ≈ 44 sn, bilgi videolarında ~105 kelime hedefle.

## Parti 13 — Karışık formatlar (2026-11-26)
- [x] NY_YM_07_KOFTE · Bu köfte hangi ilin: İnegöl (Bursa), Akçaabat (Trabzon), Tekirdağ (Tekirdağ) — kanca: "Porsiyonu tam 10 tane olmak zorunda" (TÜRKPATENT no 517)
- [x] NY_SQ_06_MAGARA · Bilgi şıklı soru "Bu mağara hangi ilde?": Karaca (Gümüşhane), Ballıca (Tokat), Damlataş (Antalya) — kanca: "Biri taş ocağı açılırken tesadüfen bulundu" (1948)
- [x] NY_HF_07_HAFIZA · Görsel hafıza "Renkleri aklında tut": Rize, Edirne, Gaziantep (+Kastamonu, Van) — turuncu/mavi/mor soruldu
- Not: Derinkuyu kat sayısı (12 / 18) ve Tekirdağ köftesi köken dönemi (≈1920'ler / 1950'ler) kaynaklarda çelişkili, kullanılmadı. HF'de Nevşehir sayaç dairesinin altında kaldığı için Gaziantep'le değiştirildi (sayaç haritanın ortasında; merkezdeki iller sorulmamalı).
- Not: "bin dokuz yüz kırk yedide" gibi ekli yıllar altyazıda "1.940 yedide" çıkıyor; yılı her zaman "... yılında" kalıbıyla yaz. HF_07 ve SQ_06 bu yüzden yeniden okutuldu.
- Not: Süreler 75/60/67 sn; havuza teslim, plan 26-28.12 13:00 (onay bekliyor). YM_07 hedefin üstünde (Puck yavaş); sonraki yemek videosunda metni ~%20 kısalt.

## Parti 14 — Karışık formatlar (2026-11-27)
- [x] NY_EN_08_TUNEL · En uzun 3 kara yolu tüneli: Eğribel 5.900 m, Ovit 14.346 m, Zigana 14.477 m — kanca: "Rekor 2023'te el değişti". Ilgaz tüp uzunlukları çelişkili (5.370–5.488 m), liste 3'le sınırlandı.
- [x] NY_BL_07_KOMSU · Komşu il sayısı: Konya/Erzurum/Erzincan 9, Yalova 2 → Kilis 1 (sadece Gaziantep) — kanca: "Bir ilimizin sadece 1 komşusu var"
- [x] NY_SQ_07_KALE · Bilgi şıklı soru "Bu kale hangi ilde?": Hoşap (Van), Mamure (Mersin), Harput (Elazığ) — kanca: "Birinin harcında süt var" (rivayet)
- Not: Hoşap yapım tarihi (16. yy / 1649) ve Harput fethi (1515/1516) çelişkili, kullanılmadı.
- Not: Süreler 63/44/64 sn; havuza teslim, plan 29-31.12 13:00 (onay bekliyor). BL_07 hedefin biraz altında (96 kelime ≈ 44 sn); bilgi videolarında ~110 kelime hedefle.

## Parti 15 — Karışık formatlar (2026-11-28)
- [x] NY_YM_08_KEBAP · Bu kebap hangi ilin: Adana kebabı (Adana), Urfa tepsi kebabı (Şanlıurfa), Beyti (İstanbul) — kanca: "Biri adını bir ustadan alıyor" (Beyti Güler, 1945)
- [x] NY_HF_08_BAK · Görsel hafıza "Haritaya 5 saniye bak": Bursa, Denizli, Şanlıurfa (+Ordu, Erzurum) — sarı/yeşil/turuncu soruldu; bilgiler UNESCO yılları (2014/1988/2018)
- [x] NY_SQ_08_ADA · Bilgi şıklı soru "Bu ada hangi ilde?": Marmara Adası (Balıkesir), Gökçeada (Çanakkale), Bozcaada (Çanakkale) — kanca: "Bu adada tek bir köy bile yok"
- Not: Kağıt kebabı (Hatay ve Malatya ayrı tescilli) ve büryan (Siirt/Bitlis tartışmalı) çelişkili olduğu için kullanılmadı. "Türkiye'nin en kuzey noktası" (Sinop İnceburun / Kırklareli Kofçaz) kaynaklarda çelişkili, bilgi videosu bu yüzden ada sorusuna çevrildi. Urfa soğan kebabının serbest lisanslı fotoğrafı yok.
- Not: Süreler 64/62/58 sn; havuza teslim, plan 01-03.01 13:00 (onay bekliyor).

## Parti 16 — Karışık formatlar (2026-11-29)
- [x] NY_EN_09_UCUS · En yoğun 3 havalimanı (DHMİ 2025): Antalya 39.160.491, Sabiha Gökçen 48.420.757, İstanbul 84.457.421 — kanca: "Trafiğin üçte birinden fazlası tek bir havalimanında". Esenboğa'nın 2025 yıllık rakamı bulunamadı (4. sıra belirsiz), liste 3'le sınırlandı.
- [x] NY_BL_08_SAAT · 76 dakikalık yerel saat farkı: en batı Çanakkale (Gökçeada, 26° D), 19 meridyen × 4 dk, tuzak Hakkari → en doğu Iğdır (45° D); 2016'dan beri tek saat — kanca: "En doğudaki il hangisi?"
- [x] NY_HF_09_GOZ · Görsel hafıza "Gözün ne kadar keskin?": Giresun, Malatya, Aydın (+Tekirdağ, Kahramanmaraş) — yeşil/turuncu/mor soruldu; bilgiler AB tescilli lezzetler (fındık, kayısı, incir)
- Not: "İki denize kıyısı olan iller" (Tekirdağ/Muğla kaynaklarda çelişkili) ve Isparta gül yağı AB tescili (net değil) kullanılmadı.
- Not: Süreler 59/58/60 sn (Gemini Charon/Puck); havuza teslim, plan 04-06.01 13:00 (onay bekliyor).

## Parti 17 — Karışık formatlar (2026-11-30)
- [x] NY_YM_09_PEYNIR · Bu peynir hangi ilin: Van otlu peyniri (Van), Erzincan tulum (Erzincan, AB 2025), Ezine (Çanakkale, AB'den tescil alan ilk Türk peyniri, 2023) — kanca: "Biri Avrupa'dan tescil alan ilk Türk peyniri"
- [x] NY_SQ_09_KANYON · Bilgi şıklı soru "Bu kanyon hangi ilde?": Köprülü (Antalya), Valla (Kastamonu), Ulubey (Uşak, cam teras 2015) — kanca: "Birinin tepesinde cam teras"
- [x] NY_BL_09_ILK · Türkiye'nin 3 ilki: Tünel 1875 (İstanbul, Londra'dan sonra en eski yeraltı hattı), Tarsus HES 1902 (Mersin), Yozgat Çamlığı 1958 (ilk milli park) — kanca: "İlk milli park hangi ilde?"
- Not: Kars gravyeri fotoğrafında ambalajda "Kars" yazdığı için (cevabı veriyor) Van otlu peyniriyle değiştirildi. Ezine olgunlaşma süresi (1 yıl / en az 8 ay), Ulubey cam teras yüksekliği (131/150 m), Valla derinliği ve Tünel uzunluğu (573/554,8 m) çelişkili, kullanılmadı.
- Not: Motora `bilgi` → `"yil": 1` eklendi (yıl 1.875 yerine 1875). BL_09 ilk okumada Gemini kapanışı atladı (sınır 5), kapanış metni değiştirilip yeniden okutuldu. YM_09 ilk sürüm 76 sn çıktı; metin kısaltılıp yeniden okutuldu → 59 sn (havuzdaki sürüm değiştirildi).
- Not: Süreler 59/59/53 sn; havuza teslim, plan 07-09.01 13:00 (onay bekliyor).

## Parti 18 — Karışık formatlar (2026-12-01)
- [x] NY_EN_10_ILCE · En kalabalık 5 ilçe (TÜİK ADNKS 2025): Şehitkamil 905.880, Keçiören 931.722, Çankaya 952.198, Şahinbey 957.792, Esenyurt 1.003.905 — kanca: "5 ilçeden sadece biri İstanbul'da"
- [x] NY_HF_10_PLAKA · Görsel hafıza "Rengi hatırla, plakayı öğren": Kırklareli, Manisa, Trabzon (+Ağrı, Hakkari) — mavi/turuncu/sarı soruldu; bilgiler plaka kodları (39/45/61)
- [x] NY_YM_10_ET · Bu et yemeği hangi ilin: Tantuni (Mersin), Cağ kebabı (Erzurum, Oltu), Testi kebabı (Nevşehir; tuzak Yozgat) — kanca: "Birinin kabı masada kırılıyor"
- Not: Baraj yükseklikleri (Yusufeli 250/275, Deriner 249/250, Ermenek 210/218) kaynaklarda çelişkili olduğu için sıralama konusu ilçe nüfusuna çevrildi. Cağ kebabı tescil tarihi (2009/2010) çelişkili, kullanılmadı. Testi kebabı fotoğrafı Hatay usulü yerine Göreme fotoğrafıyla değiştirildi.
- Not: EN_10 ilk okumada Gemini s02–s06'yı atladı (29 sn), ikinci denemede yalnız 7 sn döndü; kanca metni sadeleştirilip (iki nokta/ünlem kaldırıldı) üçüncü denemede tam okundu. Sıralama metinlerinde tekrar eden kalıplardan kaçın.
- Not: Süreler 63/58/55 sn; havuza teslim, plan 10-12.01 13:00 (onay bekliyor).

## Parti 19 — Karışık formatlar (2026-12-02)
- [x] NY_SQ_10_KOPRU · Bilgi şıklı soru "Bu köprü hangi ilde?": Çobandede (Erzurum), Uzunköprü (Edirne), On Gözlü/Dicle (Diyarbakır, 1065) — kanca: "Biri 960 yılı aşkın süredir ayakta"
- [x] NY_BL_10_BASKENT · Ankara'dan önceki başkentler: Ankara 1923, İstanbul 1453, Bursa 1326 → Edirne (arada) — kanca: "Üçüncüsünü çoğu kişi unutur"
- [x] NY_HF_11_RENK · Görsel hafıza "5 saniyelik renk testi": Amasya, Antalya, Elazığ (+Isparta, Bitlis) — mavi/turuncu/sarı soruldu
- Not: Çobandede yapım yılı (1289 / 1297-98) ve uzunluğu (130 / 220 m), Uzunköprü kemer sayısı (164/168/174), Edirne'nin başkent oluş yılı (1361–1369) ve il yüzölçümleri (Konya 38.260 / 40.813 / 40.838 km²; Yalova 798 / 850 km²) kaynaklarda çelişkili, kullanılmadı. HF'de Mersin sayaç dairesinin altında kaldığı için Antalya'yla değiştirildi.
- Not: Süreler 70/46/60 sn (Gemini Puck/Charon/Puck); havuza teslim, plan 13-15.01 13:00 (onay bekliyor). SQ_10 hedefin üstünde (Puck yavaş, 112 kelime); şıklı soruda ~95 kelime hedefle.

## Parti 20 — Karışık formatlar (2026-12-03)
- [x] NY_EN_11_TURIST · En çok yabancı ziyaretçinin giriş yaptığı 5 il (KTB 2025, geçici): İzmir 1.628.089, Muğla 3.492.746, Edirne 4.513.763, Antalya 16.007.580, İstanbul 18.972.699 — kanca: "3. sıradaki il çoğu kişiyi şaşırtıyor" (İstanbul+Antalya %66)
- [x] NY_YM_11_YORE · Bu yöresel tatlı hangi ilin: Kadayıf dolması (Erzurum), Hamsiköy sütlacı (Trabzon), Antep baklavası (Gaziantep, AB 2013) — kanca: "Biri AB'den tescil aldı"
- [x] NY_SQ_11_CAMI · Bilgi şıklı soru "Bu cami hangi ilde?": Selimiye (Edirne), 20 kubbeli Ulu Cami (Bursa), Eşrefoğlu (Konya, 42 ahşap direk, UNESCO 2023) — kanca: "42 direk"
- Not: Höşmerim (Balıkesir ve Konya ayrı tescilli) çelişkili olduğu için çıkarıldı; Bafra pidesi ve Safranbolu lokumu için uygun serbest fotoğraf yok. Kadayıf dolması tescil yılı (2011/2012), Selimiye yapım yılları ve Bursa Ulu Cami yapım yılları çelişkili, kullanılmadı. Turizm il tablosu tek kaynaktan (KTB verisi, Alo Maliye aktarımı) — oranlar sayılarla tutarlı.
- Not: Süreler 65/68/67 sn (Gemini Charon/Puck/Puck) — hedefin üstünde; EN'de ~110, SQ/YM'de ~85 kelime hedefle. Havuza teslim, plan 16-18.01 13:00 (onay bekliyor).

## Parti 21 — Karışık formatlar (2026-12-04)
- [x] NY_BL_11_MERKEZ · Merkezi kendi adını taşımayan 3 il: Kocaeli (İzmit, ad Akça Koca'dan), Sakarya (Adapazarı, 1954), Hatay (Antakya, 1939) — kanca: "81 ilden sadece 3'ü"
- [x] NY_HF_12_GOZ · Görsel hafıza "Hafızana güveniyor musun?": Kütahya, Çorum, Batman (+Erzincan, Düzce) — mavi/turuncu/yeşil soruldu; bilgiler Kütahya çinisi (mahreç 2005), Hattuşa, Hasankeyf
- [x] NY_YM_12_MESHUR · Bu meşhur lezzet hangi ilin: Islak hamburger (İstanbul), Beyran (Gaziantep, mahreç 2017), Ayvalık tostu (Balıkesir; tuzak İzmir) — kanca: "Sonuncusu çoğu kişiyi yanıltıyor"
- Not: Sakarya'nın ayrılış günü (17/22 Haziran 1954) ve Hatay'ın katılış günü (29 Haziran / 7 / 23 Temmuz 1939) çelişkili, yalnız yıl kullanıldı. Kumru (İzmir) ve Diyarbakır ciğeri için serbest lisanslı yemek fotoğrafı yok; Bursa kestane şekeri yalnız Fransız marron glacé fotoğrafı (kullanılmadı); çiğ köfte kökeni çelişkili. Ayvalık tostu tescil yılı/türü net değil, kullanılmadı.
- Not: Süreler 46/58/63 sn (Gemini Charon/Puck/Puck); havuza teslim, plan 19-21.01 13:00 (onay bekliyor). BL_11 hedefin biraz altında (101 kelime ≈ 46 sn); bilgi videolarında ~115 kelime hedefle.

## Parti 22 — Karışık formatlar (2026-12-05)
- [x] NY_EN_12_SAYI · En çok ilçesi olan 4 il: Ankara 25, İzmir 30, Konya 31, İstanbul 39 (Türkiye 973 ilçe) — kanca: "Başkentin 25 ilçesi var ama ilk 3'e giremiyor"
- [x] NY_SQ_12_PARK · Bilgi şıklı soru "Bu milli park hangi ilde?": Yedigöller (Bolu), Spil Dağı (Manisa), Kuşcenneti (Balıkesir; Avrupa Diploması 1976, 2031'e uzatıldı) — kanca: "Avrupa'dan diploma"
- [x] NY_HF_13_TEST · Görsel hafıza "5 saniyelik hafıza testi": Samsun, Burdur, Bartın (+Van, Adıyaman) — yeşil/mor/sarı soruldu; bilgiler 19 Mayıs 1919, Sagalassos, Amasra
- Not: Bayburt ilçe sayısı (2/3) ve Türkiye toplamı (922/973) kaynaklarda farklı; Bayburt kullanılmadı, 5. sıra eşit (Balıkesir/Erzurum 20) olduğu için liste 4'le sınırlandı. Spil Dağı ilan yılı doğrulanamadı.
- Not: Süreler 49/56/66 sn (Gemini Charon/Puck/Puck); havuza teslim, plan 22-24.01 13:00 (onay bekliyor). HF_13 hedefin üstünde (92 kelime, Puck yavaş); hafıza videolarında ~80 kelime hedefle.

## Parti 23 — Karışık formatlar (2026-12-06)
- [x] NY_BL_12_KITA · İki kıtada toprağı olan iller: Trakya'da tamamen Avrupa'da 3 il (Edirne, Kırklareli, Tekirdağ) → İstanbul → Çanakkale (Gelibolu, Eceabat, Gökçeada Avrupa'da) — kanca: "81 ilden sadece 2'si"
- [x] NY_SQ_13_HAN · Bilgi şıklı soru "Bu han hangi ilde?": Sultanhanı (Aksaray, 1229), Koza Han (Bursa, ipek kozası), Rüstem Paşa Kervansarayı (Edirne, Mimar Sinan 1561, bugün otel) — kanca: "Tarihi bir han bugün otel". Kayseri'deki Sultan Han karışmasın diye Kayseri şıklara konmadı.
- [x] NY_YM_13_BAHARAT · Hangi ilin lezzeti: İzmir köfte (İzmir), Mesir macunu (Manisa, 41 baharat, UNESCO 2012), Sinop mantısı (Sinop; tuzak Kayseri) — kanca: "41 baharat"
- Not: Sinop mantısı tescil yılı (2020 / 2022 haberi) net değil, kullanılmadı. Mesir macununda ilk Commons araması alakasız fotoğraf getirdi ("Mesir" = Mısır); anahtar "macun" + "sec": 2 ile düzeltildi. Yeni hazır fotoğraflar: kayseri_yaglama, pideli_kofte (kullanılmadı).
- Not: Süreler 52/61/61 sn (Gemini Charon/Puck/Puck); havuza teslim, plan 25-27.01 13:00 (onay bekliyor).

## Parti 24 — Karışık formatlar (2026-12-07)
- [x] NY_EN_13_YOGUN · Nüfus yoğunluğu en yüksek 3 il (TÜİK ADNKS 2025): Yalova 395, Kocaeli 633, İstanbul 2.943 kişi/km² — kanca: "Tunceli'de km²'ye 11 kişi, birincide 267 kat fazla" (Türkiye 112)
- [x] NY_HF_14_SANIYE · Görsel hafıza "5 saniyede 5 il": Uşak, Karabük, Iğdır (+Kocaeli, Siirt) — turuncu/yeşil/mor soruldu; bilgiler Karun Hazinesi, Safranbolu, 3 ülkeye komşu Iğdır
- [x] NY_BL_13_YENI · UNESCO'ya son 5 yılda giren 3 antik yer: Arslantepe (Malatya, 2021), Gordion (Ankara, 2023), Sardes ve Bin Tepe (Manisa, 2025) — kanca: "En yenisi hangi ilde?" (BL_04'ün devamı)
- Not: Yoğunlukta haberler yalnız ilk 3 ili sayıyla veriyor, liste 3'le sınırlandı. Türkiye'nin toplam UNESCO miras sayısı (haberlerde 22, UNESCO listesi kopyasında 20) farklı göründüğü için kullanılmadı. "En genç iller" konusu (Bartın 1991 … Düzce 1999) Ardahan/Iğdır/Yalova/Kilis/Osmaniye yıllarında kaynaklar çeliştiği için ertelendi.
- Not: Süreler 63/57/51 sn (Gemini Charon/Puck/Charon), sesler ilk denemede tam; havuza teslim, plan 28-30.01 13:00 (onay bekliyor).

## Parti 25 — Karışık formatlar (2026-12-08)
- [x] NY_SQ_14_DAG · Bilgi şıklı soru "Bu dağ hangi ilde?": Erciyes (Kayseri, yanardağ), Uludağ (Bursa, antik adı Olimpos), Nemrut Dağı (Adıyaman, UNESCO 1987; tuzak Bitlis/Malatya) — kanca: "Bir dağın zirvesinde dev taş başlar"
- [x] NY_YM_14_HAMUR · Hangi ilin yemeği: Cantık (Bursa, mahreç 2021), Kayseri yağlaması/şebit (Kayseri), Islama köfte (Sakarya) — kanca: "Bu köftenin ekmeği et suyuna batırılıyor"
- [x] NY_HF_15_SORU · Görsel hafıza "5 renk, 3 soru": Balıkesir, Ordu, Hakkari (+Sivas, Isparta) — mavi/yeşil/turuncu soruldu; bilgiler iki denize kıyı, fındık, Cilo vadi buzulu
- Not: Dağ yükseklikleri (Erciyes 3.864/3.916/3.917 m), ıslama köfte tescil yılı (2005/2013) ve Ordu'nun fındık payı (%25–35) çelişkili, kullanılmadı. Yeni fotoğraflar: islama_kofte, cantik, tire_kofte (2. aday doğru; kullanılmadı), vakfikebir_ekmegi (kullanılmadı).
- Not: Süreler 61/53/64 sn (Gemini Puck), sesler ilk denemede tam; havuza teslim, plan 31.01–02.02 13:00 (onay bekliyor). HF_15 hedefin biraz üstünde (88 kelime); hafıza videolarında ~80 kelime hedefle.

## Parti 26 — Karışık formatlar (2026-12-09)
- [x] NY_EN_14_YASLI · 65 yaş üstü oranı en yüksek 4 il (TÜİK 2025): Artvin %19,2, Giresun %20,0, Kastamonu %21,1, Sinop %21,7 (Türkiye %11,1, Şırnak %3,8) — kanca: "Bir ilimizde neredeyse her 5 kişiden 1'i 65 yaşın üstünde"
- [x] NY_BL_14_LEZZET · UNESCO gastronomi şehirleri: Gaziantep 2015, Hatay 2017, Afyonkarahisar 2019 (Trabzon 4. olmayı hedefliyor) — kanca: "Sonuncusu şaşırtıyor"
- [x] NY_SQ_15_MUZE · Bilgi şıklı soru "Bu müze hangi ilde?": Mevlâna (Konya, Yeşil Kubbe 1274), Troya (Çanakkale, Avrupa Yılın Müzesi Özel Ödülü), Zeugma Mozaik (Gaziantep, Çingene Kızı) — kanca: "Bir müzenin yıldızı bir portre"
- Not: 5. sırada Çankırı/Balıkesir eşit (18,2), liste 4'le sınırlandı; ortanca yaş tek kaynakta olduğu için kullanılmadı. Kayseri (2021) yalnız ulusal aday listesi, sayılmadı. Mevlâna Müzesi açılış yılı (1926/1927), Troya Müzesi açılışı (Ekim 2018 / Mart 2019), Zeugma alanı (1.700/30.000 m²) ve "en büyük mozaik müzesi" çelişkili, kullanılmadı.
- Not: Motora sıralama için `ondalik` ve `birim_on` eklendi (yüzdeli sıralamalar).
- Not: EN_14 ilk okumada Gemini 15,7 sn kısa ses döndürdü (kanca sonundaki soru s02'deki soruyla tekrar ediyordu); kanca sadeleştirilip yeniden okutuldu. BL_14'te Gemini s05'in sonuna 208 sn sessizlik/gürültü ekledi; parça 5,6 sn'ye kırpıldı, ilk render iptal edilip yeniden yapıldı.
- Not: Süreler 49/48/60 sn (Gemini Charon/Charon/Puck); havuza teslim, plan 03-05.02 13:00 (onay bekliyor).

## Parti 27 — Karışık formatlar (2026-12-10)
- [x] NY_YM_15_TESCIL · Bu tescilli lezzet hangi ilin: Tire köftesi (İzmir, mahreç 2021), Bursa pideli köfte (Bursa, mahreç 2021), Vakfıkebir ekmeği (Trabzon, mahreç 2018, AB başvurusu sürüyor) — kanca: "Bu ekmek AB yolunda"
- [x] NY_HF_16_SINAV · Görsel hafıza "5 saniyelik harita sınavı": Kastamonu, Eskişehir, Tunceli (+Afyonkarahisar, Van) — sarı/mor/mavi soruldu; bilgiler Taşköprü sarımsağı (AB tescilli), lületaşı "beyaz altın", Munzur Vadisi Milli Parkı
- [x] NY_SQ_16_KAYAK · Bilgi şıklı soru "Bu kayak merkezi hangi ilde?": Palandöken (Erzurum, 2011 Universiade), Sarıkamış (Kars, sarıçam + kristal kar), Saklıkent (Antalya, sabah kayak öğleden sonra deniz — KTB) — kanca: "Sabah kayak, öğleden sonra deniz"
- Not: Kartalkaya (Bolu) 2025 otel yangını nedeniyle seçilmedi. Vakfıkebir ekmeği ağırlığı/dayanma süresi, Tire köftesinin ateşi (odun/kömür), Palandöken zirve yüksekliği (3.176/3.271 m), Saklıkent'in Antalya'ya uzaklığı (45/50 km), Taşköprü AB tescil yılı çelişkili/belirsiz, kullanılmadı. "Yalnız Alpler ve Sarıkamış'ta kristal kar" yetkili beyanı olduğu için söylenmedi.
- Not: liste.json "sec" 0 tabanlı (sec 1 = 2. aday). Tire köftesi ve pideli köfte fotoğrafları 2. adayla değiştirildi. Kullanılmamış hazır fotoğraflar: sivas_kofte (balmumu heykel, uygun değil), civil_peynir (etikette "Erzurum" yazıyor, uygun değil), sobiyet, hamsi_tava.
- Not: Süreler 63/65/67 sn (Gemini Puck, ilk denemede tam) — hedefin üstünde; Puck'ta YM/SQ ~85, HF ~75 kelimeyi aşma. Havuza teslim, plan 10-12.02 13:00 (onay bekliyor).

## Parti 28 — Karışık formatlar (2026-12-11)
- [x] NY_EN_15_GENC · Ortanca yaşı en düşük 3 il (TÜİK ADNKS 2025): Siirt 25, Şırnak 23,3, Şanlıurfa 21,8 (Türkiye 34,9, Sinop 44) — kanca: "Bir ilimizde nüfusun yarısı 22 yaşından genç" (EN_14'ün tersi)
- [x] NY_BL_15_SANAYI · 3 sanayi durağı: Kayseri ilk uçak fabrikası 1926 (Junkers ortaklığı), Eskişehir Devrim 1961 (4 adet), Bursa Togg Gemlik fabrikası 2022 (29 Ekim; açılışta Devrim sergilendi) — kanca: "İlk yerli otomobil ilk gün neden durdu?" → benzini bitmişti
- [x] NY_HF_17_RENK · Görsel hafıza "5 saniye bak, 3 soruyu bil": Isparta, Sivas, Erzincan (+Ardahan, Çanakkale) — turuncu/yeşil/mor soruldu; bilgiler Eğirdir Gölü, Divriği Ulu Camii (UNESCO), Erzincan tulum peyniri (AB tescilli)
- Not: Ortanca yaşta haberler yalnız ilk 3 ili sayıyla veriyor, liste 3'le sınırlandı. Devrim'in yapım süresi (130 gün / 4,5 ay), mühendis sayısı, durmadan önce gittiği mesafe; TOMTAŞ'ın ürettiği uçak sayısı (18/100+/130/200), Vecihi Hürkuş'un ilk uçuş yeri ve İzmir–Aydın demiryolunun başlangıç yılı (1856/1858/1866) çelişkili, kullanılmadı. Eğirdir Gölü'nün büyüklük sırası (2./4.) farklı, verilmedi.
- Not: Süreler 51/45/59 sn (Gemini Charon/Charon/Puck), sesler ilk denemede tam; havuza teslim, plan 13-15.02 13:00 (onay bekliyor). BL_15 hedefin biraz altında (106 kelime ≈ 45 sn); bilgi videolarında ~115 kelime hedefle.

## Parti 29 — Karışık formatlar (2026-12-12)
- [x] NY_YM_16_SAAT · Bu yöre yemeği hangi ilin: Çibörek (Eskişehir, mahreç 2012), Yuvalama (Gaziantep), Ankara tava (Ankara, mahreç 2017; taş fırında 6 saat) — kanca: "Bu et taş fırında 6 saat"
- [x] NY_SQ_17_PLAJ · Bilgi şıklı soru "Bu plaj hangi ilde?": Kaputaş (Antalya, Kaş–Kalkan arası), Kızkalesi (Mersin), İztuzu (Muğla; caretta yuvalama döneminde 20.00–08.00 kapalı) — kanca: "Bu kumsala gece yasak"
- [x] NY_BL_16_TREN · Hızlı trenin 4 durağı (sondan başa): Sivas 2023, İstanbul 2014 (Pendik; Halkalı 2019), Konya 2011 → Eskişehir 13 Mart 2009 (ilk YHT); ~110 milyon yolcu — kanca: "Ankara'dan çıkan ilk hızlı tren hangi ile gitti?"
- Not: Manisa kebabı için tescil kaydı bulunamadı; Afyon sucuğu (AB 2025) için serbest lisanslı fotoğraf yok; arabaşı adayları (domates çorbası) yanlış — kullanılmadı. Çibörek ve Ankara tava fotoğrafları `sec` ile değiştirildi (1 / 3). Yeni hazır fotoğraflar: manisa_kebabi, afyon_kaymak, kaburga_dolmasi (kullanılmadı).
- Not: İztuzu yasağının bittiği ay (Eylül sonu / 31 Ekim), Kaputaş merdiven sayısı, Kızkalesi'nin kıyıya uzaklığı (200/550/800 m), YHT ağ uzunluğu (1.385 / 2.251 km) ve "Avrupa'da 6." sıralaması çelişkili ya da tek kaynaklı, kullanılmadı.
- Not: İlk okumada Gemini SQ_17 ve BL_16'da s02'yi atladı (0,7/0,8 sn); kanca ve s02 değiştirilip yeniden okutuldu. SQ_17 ikinci denemede 276 sn (gürültü/sessizlik) döndü, üçüncü denemede tam. İptal edilen ara render'lar yüzünden havuzdaki sürüm son render'la değiştirildi.
- Not: Süreler 62/60/53 sn (Gemini Puck/Puck/Charon); havuza teslim, plan 16-18.02 13:00 (onay bekliyor).

## Parti 30 — Karışık formatlar (2026-12-13)
- [x] NY_EN_16_DOGUM · Toplam doğurganlık hızı en yüksek 3 il (TÜİK Doğum İst. 2025): Mardin 2,23, Şırnak 2,53, Şanlıurfa 3,15 (Türkiye 1,42, Bartın 1,09, yenilenme 2,1) — kanca: "2017'de 10 il 3'ün üstündeydi, bugün tek il"
- [x] NY_SQ_18_VADI · Bilgi şıklı soru "Bu vadi hangi ilde?": Ihlara (Aksaray, Melendiz Çayı, 2025'te 510 bin ziyaretçi), Fırtına (Rize, taş kemer köprüler), Kelebekler (Muğla, Ölüdeniz'den tekneyle ~30 dk) — kanca: "Bu vadiye tekneyle gidiliyor"
- [x] NY_HF_18_DIKKAT · Görsel hafıza "5 il, 5 renk, 5 saniye": Van, Tokat, Bingöl (+Sakarya, Denizli) — mavi/turuncu/yeşil soruldu; bilgiler Van Gölü (adını ilden alıyor; göl Van–Bitlis sınırında), Ballıca Mağarası (UNESCO geçici liste 2019), Bingöl yüzen adalar (Tabiat Anıtı)
- Not: İl bazında 2025 nüfus artış hızı haberlerde yok (yalnız Türkiye binde 5), konu doğurganlığa çevrildi; 4./5. sıra (Diyarbakır, Siirt) tek kaynaklı, liste 3'le sınırlandı. Ihlara merdiven sayısı (392/394), uzunluk (14/18 km), derinlik ve kilise sayısı; Kelebekler'e karadan iniş; Ballıca'nın yaşı ve yüzen adalı gölün derinliği çelişkili/doğrulanamadı, kullanılmadı.
- Not: Altyazıya iki basamaklı ondalık eklendi ("üç virgül on beş" → 3,15). EN_16 ilk okumada Gemini 532 sn bozuk ses döndürdü (sınır 4 bulunamadı); kanca ve s04 sadeleştirilip yeniden okutuldu. Render'da bir HF parçası düştü, başarısız işler yeniden çalıştırıldı.
- Not: Süreler 44/66/57 sn (Gemini Charon/Puck/Puck); havuza teslim, plan 19-21.02 13:00 (onay bekliyor). SQ_18 hedefin üstünde (98 kelime, Puck yavaş) — şıklı soruda ~85 kelimeyi aşma; EN_16 hedefin biraz altında (~100 kelime), sıralamada ~110 kelime hedefle.

## Parti 31 — Karışık formatlar (2026-12-14)
- [x] NY_EN_17_IHRACAT · 2025'te ihracatını en çok artıran 3 il (Ticaret Bakanlığı, dolar bazında artış): Çorum +1,90, Ankara +1,98, Kocaeli +3,10 milyar $ (Bursa +1,73, İstanbul +0,81) — kanca: "Çorum ihracat artışında İstanbul'u geçti"
- [x] NY_BL_17_YOL · Samsun'dan Ankara'ya 222 gün: Samsun 19 Mayıs 1919 (Amasya Genelgesi), Erzurum Kongresi 23 Temmuz (65. gün), Sivas Kongresi 4 Eylül (108. gün), Ankara 27 Aralık (222. gün) — kanca: "Kaç gün sürdü?"
- [x] NY_YM_17_KAYMAK · Bu yöre lezzeti hangi ilin: Afyon kaymağı (Afyonkarahisar, manda sütü), Malatya kayısısı (Malatya, AB 2017), Bodrum çökertme kebabı (Muğla, mahreç 2025) — kanca: "Bu kebabın altında patates var"
- Not: İllerin 2025 yıllık toplam ihracat tutarları haberlerde yok (yalnız artış ve Aralık ayı), sıralama artışa göre yapıldı. Amasya Genelgesi günü (21/22 Haziran) farklı geçtiği için gün sayısı verilmedi. Afyon kaymağının AB başvurusu (Aralık 2025) tescil olarak doğrulanamadı, "AB tescilli" denmedi; çökertmenin TasteAtlas sıralaması tek kaynaklı, kullanılmadı.
- Not: Yeni fotoğraflar: cokertme_kebabi (sec 2), malatya_kayisi (arama "Dried apricot, Malatya 01" — Commons arama sırası her çalışmada değişebiliyor, sec yerine dosya adıyla ara).
- Not: Süreler 52/47/53 sn (Gemini Charon/Charon/Puck), sesler ilk denemede tam; havuza teslim, plan 22-24.02 13:00 (onay bekliyor).

## Parti 32 — Karışık formatlar (2026-12-15)
- [x] NY_SQ_19_KOY · Bilgi şıklı soru "Bu köy hangi ilde?": Şirince (İzmir, BM Turizm en iyi turizm köyü 2023), Cumalıkızık (Bursa, 700 yıllık, UNESCO 2014), Kayaköy (Muğla, mübadeleyle boşalan "hayalet köy") — kanca: "Bu köyde kimse yaşamıyor"
- [x] NY_HF_19_UC · Görsel hafıza "5 saniye, 3 renk": Konya, Mersin, Ardahan (+Çankırı, Denizli) — sarı/mavi/mor soruldu; bilgiler Çatalhöyük (UNESCO 2012), Akkuyu (ilk nükleer santral, kuruluyor), Çıldır Gölü atlı kızak
- [x] NY_BL_18_ILSAYI · İl sayısı 67'den 81'e: 1957'de 67 il (32 yıl değişmedi), 1989 Kırıkkale/Aksaray/Karaman/Bayburt, 1990 Batman/Şırnak, 1995 Karabük (78.), 1999 Düzce (81., en genç il) — kanca: "En genç ilimiz 27 yaşında"
- Not: Ardahan/Iğdır (1992/1994), Yalova (1994/1995), Kilis (6/10 Haziran 1995), Osmaniye (1996/1997) kuruluş tarihleri ve Kayaköy ev sayısı (400 ev / 500 hane) kaynaklarda çelişkili, kullanılmadı.
- Not: Süreler 67/64/43 sn (Gemini Puck/Puck/Charon), sesler ilk denemede tam; havuza teslim, plan 25-27.02 13:00 (onay bekliyor). SQ_19 (97 kelime) ve HF_19 hedefin üstünde, BL_18 (112 kelime) biraz altında.

## Parti 33 — Karışık formatlar (2026-12-16)
- [x] NY_EN_18_HANE · Hanehalkı en kalabalık 3 il (TÜİK İstatistiklerle Aile 2025): Batman 4,43, Şanlıurfa 4,63, Şırnak 4,84 (Türkiye 3,08; 2008'de 4; Tunceli 2,49) — kanca: "Bir ilde evler Tunceli'nin neredeyse 2 katı kalabalık"
- [x] NY_YM_18_HAVUC · Bu lezzet hangi ilden: Bafra pidesi (Samsun, TasteAtlas en iyi ekmekler 2024), Manisa kebabı (Manisa, kızgın tereyağı), Cezerye (Mersin, mahreç no 44, ana bileşeni havuç) — kanca: "Bu tatlının ana malzemesi havuç"
- [x] NY_HF_20_GOZ · Görsel hafıza "5 saniyelik göz testi": İstanbul, Bayburt, Osmaniye (+Muğla, Şırnak) — mavi/yeşil/mor soruldu; bilgiler Boğaz'da 3 köprü, Baksı Müzesi (Avrupa Konseyi Müze Ödülü 2014), Karatepe yazıtları (hiyeroglifin çözülmesi)
- Not: Hazır (kullanılmamış) fotoğraflar kullanıldı; yeni fotoğraf çekilmedi. Manisa kebabının yaşı (100/300 yıl), cezeryenin tescil yılı (2003/2008), Bafra pidesi tescil belgesi ve Karatepe yazıtlarının UNESCO Dünya Belleği yılı (2022/2025) çelişkili/bulunamadı, kullanılmadı. Hanehalkında haberler yalnız ilk 3 ili veriyor, liste 3'le sınırlandı.
- Not: HF_20 ilk okumada Gemini 655 sn bozuk ses döndürdü (sınır 7 bulunamadı); kanca, s04 ve s08 sadeleştirilip yeniden okutuldu. Render'da bir EN parçası düştü, başarısız iş yeniden çalıştırıldı.
- Not: Süreler 49/53/60 sn (Gemini Charon/Puck/Puck); havuza teslim, plan 22.01 19:30 · 23.01 13:00 · 23.01 19:30 (onay bekliyor). Yönetici planı artık günde 2 slot (13:00/19:30) kullanıyor.

## Parti 34 — Karışık formatlar (2026-12-17)
- [x] NY_EN_19_GELIR · Kişi başına geliri (GSYH) en yüksek 3 il (TÜİK İl Bazında GSYH 2025, 09.12.2026): Ankara 1,08, Kocaeli 1,09, İstanbul 1,14 milyon TL (Türkiye 714 bin, Şanlıurfa 265 bin TL; 11 il ortalamanın üstünde) — kanca: "Kişi başına gelirde 4,3 kat fark"
- [x] NY_SQ_20_KILISE · Bilgi şıklı soru "Bu kilise hangi ilde?": St. Pierre (Hatay, kayaya oyulmuş mağara kilise), Akdamar (Van, ~1100 yıllık, Van Gölü'nde adada), Noel Baba / Aziz Nikolaos (Antalya, Demre/Myra) — kanca: "Noel Baba'nın kilisesi Türkiye'de"
- [x] NY_BL_19_SEHIR · UNESCO Yaratıcı Şehirler: İstanbul tasarım 2017, Kütahya zanaat 2017, Kırşehir müzik 2019 (ilk müzik şehri) → Kahramanmaraş edebiyat 2025 (ilk edebiyat şehri; Türkiye ağda 9 şehir) — kanca: "Biri edebiyat şehri, hangisi?"
- Not: St. Pierre'in "ilk kilise" sayılması ve hac yeri ilan yılı (1963/1983), Akdamar restorasyon başlangıcı (2005/2013), Aziz Nikolaos kilisesinin yapım yüzyılı (5./6. yy) çelişkili, kullanılmadı. Bursa ve Şanlıurfa'nın yaratıcı şehir yılı/dalı bulunamadı, anılmadı. Kanca yazıları ilk denemede taştı ("EDEBİYAT"), "9 ŞEHİR" yapıldı; EN birimi "MN TL" (harita etiketiyle çakışmasın).
- Not: Süreler 47/62/41 sn (Gemini Charon/Puck/Charon), sesler ilk denemede tam; render'da bir BL parçası ortam hatasıyla (apt 403) düştü, yeniden çalıştırıldı. Havuza teslim, plan 25.01 19:30 · 26.01 13:00 · 26.01 19:30 (onay bekliyor). BL_19 hedefin altında (~100 kelime), SQ_20 biraz üstünde (~95 kelime).

## Parti 35 — Karışık formatlar (2026-12-18)
- [x] NY_YM_19_PEYNIRLI · Hangi ilin meşhuru: Kaburga dolması (Diyarbakır), Höşmerim (Balıkesir, mahreç no 187, tuzsuz peynir), Bursa kestane şekeri (AB coğrafi işaret 2025) — kanca: "Bu tatlının içinde peynir"
- [x] NY_HF_21_ODAK · Görsel hafıza "Rengi gör, ili bil": Kilis, Gümüşhane, Nevşehir (+Tekirdağ, Adıyaman) — turuncu/yeşil/mavi soruldu; bilgiler Kilis yüzölçümünde en küçük 2. il (1.412 km²), Gümüşhane adı gümüş madenlerinden, Derinkuyu 1963'te ev tadilatında bulundu
- [x] NY_SQ_21_MEDRESE · Bilgi şıklı soru "Bu medrese hangi ilde?": Gök Medrese (Sivas, mavi çiniler), Yakutiye (Erzurum, İlhanlı, çinili minare), İnce Minareli (Konya, minare 1901'de yıldırımla yıkıldı) — kanca: "Bu minareyi yıldırım yıktı"
- Not: Hazır fotoğraflar kullanıldı (kaburga_dolmasi, kestane_sekeri, hosmerim). Höşmerim ambalajındaki "Balıkesir" yazısı cevabı verdiği için `hosmerim_b.jpg` (yazı bulanık, lisans.json'da kayıtlı) üretildi. Kars gravyeri ve civil peyniri fotoğraflarında il adı yazılı — soru için uygun değil.
- Not: Kaburga dolması iç harcında badem ve tescil tarihi, Derinkuyu kat sayısı (8/18), İnce Minareli yapım yılı (1264–1279) çelişkili/tek kaynaklı, kullanılmadı. Tokat/Amasya'da da Gök Medrese olduğu için şıklara konmadı.
- Not: Süreler 60/62/64 sn (Gemini Puck ×3), sesler ilk denemede tam; havuza teslim, plan 29.01 13:00 (HF_21) · 29.01 19:30 (SQ_21) · 30.01 13:00 (YM_19) (onay bekliyor). Puck'ta ~85 kelime bile ~60 sn+ çıkıyor; şıklı/yemekte ~75-80 kelime hedefle.

## Parti 36 — Karışık formatlar (2026-12-19)
- [x] NY_EN_20_GOC · En çok göç alan 3 il (TÜİK İç Göç 2025): İzmir 106.083, Ankara 176.833, İstanbul 329.912 kişi; İstanbul'dan 371.258 kişi ayrıldı, net −41 bin (Türkiye'de 2,48 milyon kişi il değiştirdi) — kanca: "En çok göç alan il göçle nüfus kaybediyor"
- [x] NY_BL_20_TESCIL · AB'de tescilli 46 lezzet (TÜRKPATENT, Ekim 2026): Kayseri pastırması #46, Adana şalgamı #45, Aydın adını taşıyan 5 ürün → ilk: Antep baklavası 2013 (Türkiye AB dışı ülkelerde 3.) — kanca: "İlki hangisi?"
- [x] NY_HF_22_BAK · Görsel hafıza "5 saniye bak, 3 soru": Ağrı, Karaman, Çankırı (+Kocaeli, Yozgat) — mor/sarı/yeşil soruldu; bilgiler Ağrı Dağı (en yüksek dağ, ilin adını taşıyor), 13 Mayıs 1277 Türkçe fermanı, yerin 150 m altındaki tuz mağarası
- Not: İl bazında net göç hızı (binde) haberlerde yok; sıralama brüt göç alana göre. "Son 3 yılda tescil" sayısı 36/38 çelişkili, Ağrı Dağı yüksekliği (5.137/5.165) ve tuz mağarasının Hitit dönemi (bir kaynakta tahmin) kullanılmadı.
- Not: Yerel kontrolde "iki bin yirmi beşte" → "2.020 BEŞTE", "bin iki yüz yetmiş yedide" → "1.270 YEDİDE" altyazı hatası çıktı; yıllar "… yılında" kalıbıyla yazıldı.
- Not: Süreler 46/46/55 sn (Gemini Charon/Charon/Puck), sesler ilk denemede tam, render 38 işin hepsi başarılı; havuza teslim, plan 01.02 13:00 (BL_20) · 01.02 19:30 (EN_20) · 02.02 13:00 (HF_22) (onay bekliyor). EN_20 (113 kelime) ve BL_20 (104 kelime) ~46 sn çıktı; Charon'da 45-60 sn için ~120 kelime hedefle.

## Parti 37 — Karışık formatlar (2026-12-20)
- [x] NY_YM_20_PERDE · Hangi ilin yöresel yemeği: Etliekmek (Konya, odun ateşli kara fırında 4-5 dk), Tepsi kebabı (Hatay, coğrafi işaret 2026), Perde pilavı (Siirt, mahreç; tavuklu pilav hamurdan kubbede) — kanca: "Bu pilav bir perdenin içinde pişiyor"
- [x] NY_SQ_22_SAAT · Bilgi şıklı soru "Bu saat kulesi hangi ilde?": Büyük Saat (Adana, 1882, 32 m), Tophane (Bursa, 6 kat, balkonu yangın gözetleme), Konak (İzmir, 1901, saati II. Wilhelm'in hediyesi) — kanca: "Bu kulenin saati bir imparatorun hediyesi"
- [x] NY_EN_21_EVLILIK · Erkeklerde ilk evlenme yaşı en yüksek 3 il (TÜİK 2025): Muğla 29,7, Rize 29,9, Tunceli 32,4 (kadında da Tunceli 29,6; Türkiye 28,5/26; en erken Şanlıurfa 26,4) — kanca: "Bir ilde erkekler ortalama 32 yaşında evleniyor"
- Not: Kumru (Mannheim dükkân tabelası) ve ali nazik (yanlış yemek) hazır fotoğrafları uygun değil; Commons'ta "kumru sandwich" ve "Safranbolu lokum" için serbest lisanslı aday çıkmadı. Yeni fotoğraf: tepsi_kebabi. Not: ny_yemek_foto her çalışmada "sec"li öğeleri yeniden çekiyor (cokertme_kebabi.jpg değişti).
- Not: İl bazında yaşam süresi (dönem 2021-2023 / 2023-2025 karışık, Trabzon/Tunceli sıralaması çelişkili), "Türkiye'nin en yüksek saat kulesi" (Adana 32 m / Bursa 33 m), etli ekmeğin boyu (70-80 / 85-90 cm) ve perde pilavı tescil tarihi çelişkili, kullanılmadı.
- Not: EN_21 ilk okumada Gemini 8 sn döndü (sınır 1 yok); kanca sadeleştirilip yeniden okutuldu. YM_20 havuzda "14 gün içinde aynı konu" engeline takıldı (baslik_bant YM_19 ile aynıydı: "HANGİ İLİN MEŞHURU?"); bant değiştirilip yeniden render edildi. Bant başlıklarını 14 gün içinde tekrar etme.
- Not: Süreler 50/64/56 sn (Charon/Puck/Puck); havuza teslim, plan 03.02 13:00 (SQ_22) · 03.02 19:30 (EN_21) · 04.02 13:00 (YM_20) (onay bekliyor). SQ_22 (90 kelime) hedefin üstünde.

## Parti 38 — Karışık formatlar (2026-12-21)
- [x] NY_BL_21_AD · Adını hükümdardan alan 4 il: Bursa (Prusa, Kral Prusias), Antalya (Attaleia, II. Attalos), Edirne (Hadrianopolis, Hadrianus) → Kayseri (Kaisareia, Augustus'un anısına) — kanca: "Bir ilin adı Sezar'dan geliyor"
- [x] NY_SQ_23_BURUN · Bilgi şıklı soru "Bu burun hangi ilde?": İnceburun (Sinop, Anadolu'nun en kuzeyi), Anamur Burnu (Mersin, Anadolu Yarımadası'nın en güneyi), Baba Burnu (Çanakkale, Asya ana karasının en batısı) — kanca: "Asya'nın en batı ucu bizde"
- [x] NY_HF_23_YAKALA · Görsel hafıza "Renkleri yakala, ili bul": Siirt, Sakarya, Artvin (+Kastamonu, Kütahya) — mavi/mor/sarı soruldu; bilgiler Tillo ışık hadisesi, Acarlar Longozu, Yusufeli (en yüksek baraj)
- Not: Kayseri adını kimin, hangi yılda verdiği (Arkhelaos / Tiberius), Antalya'nın kuruluş yılı, "Türkiye'nin en kuzeyi/en güneyi" (Kırklareli / Hatay), Tillo düzeneğinin yaşı ve Yusufeli yüksekliği çelişkili, kullanılmadı. HF'de Adana sayaç dairesinin altında kaldığı için Artvin'le değiştirildi (doğrulanmış yedek bilgi: Varda Köprüsü, Skyfall sahnesi).
- Not: BL_21 ilk okumada Gemini 11 sn kısa ses döndürdü (sınır 1 yok); kanca sadeleştirilip yeniden okutuldu, ikinci denemede tam.
- Not: Süreler 51/58/61 sn (Gemini Charon/Puck/Puck); havuza teslim, plan 08.02 13:00 (HF_23) · 08.02 19:30 (SQ_23) · 09.02 13:00 (BL_21) (onay bekliyor).

## Parti 39 — Karışık formatlar (2026-12-22)
- [x] NY_EN_22_BOSANMA · Kaba boşanma hızı en yüksek 3 il (TÜİK Evlenme ve Boşanma 2025): Denizli 3,14, Antalya 3,21, İzmir 3,28 binde (Türkiye 2,26; en düşük Hakkari 0,51; boşanmaların %34'ü ilk 5 yılda) — kanca: "Bir ilde boşanma hızı Hakkari'nin 6 katı"
- [x] NY_HF_24_SANIYE · Görsel hafıza "5 saniyelik hafıza testi": Bolu, Amasya, Denizli (+Kars, Bingöl) — mavi/mor/yeşil soruldu; bilgiler Yedigöller (heyelanla oluşan 7 göl), Harşena Dağı'ndaki Pontus kral kaya mezarları, Pamukkale travertenleri
- [x] NY_YM_21_KUMRU · Hangi ilin lezzeti: Şöbiyet (Gaziantep, mahreç no 1062, 2022), Balık ekmek (İstanbul, Eminönü'nde teknede satılıyor), Kumru (İzmir, ekmeği kuş gövdesine benziyor, mahreç 2017) — kanca: "Bu sandviçin adı bir kuş"
- Not: "Boşanmış nüfus oranı" sıralaması (İzmir, Muğla, Antalya) kaba hızla karışmasın diye kullanılmadı. İki denize kıyısı olan iller (Tekirdağ/Muğla 5-6 il çelişkili) BL konusu olarak bırakıldı. Ihlara (Aksaray) yerelde sayaç dairesinin altında kaldı, Denizli/Pamukkale ile değiştirildi. Mezar sayısı (21/5), Amasya başkentlik yılı (MÖ 333/302), balık ekmeğin kökeni (İstanbul/Karadeniz), kumrunun Çeşme kökeni çelişkili/tek kaynaklı, kullanılmadı.
- Not: Commons aramaları ny_yemek_foto'da listenin sonunda sınıra takılıyor ("serbest lisanslı görsel yok"); yeni öğeleri listenin başına koymak çözdü. Yeni fotoğraflar: balik_ekmek, izmir_kumru (sec 1), kumpir (1. adayda "Aydın" yazılı tabela, kullanılmadı). Fırın kebabı, Antalya piyazı ve siron için uygun aday çıkmadı.
- Not: Süreler 52/61/55 sn (Gemini Charon/Puck/Puck), sesler ilk denemede tam, render 38 işin hepsi başarılı; havuza teslim, plan 11.02 19:30 (EN_22) · 12.02 13:00 (HF_24) · 12.02 19:30 (YM_21) (onay bekliyor). Yerel kontrolde "binde sıfır virgül elli bir" → "SIFIR VİRGÜL 51" çıktı, metin değiştirildi; EN'de iki ondalık için "ondalik": 2.

## Parti 40 — Karışık formatlar (2026-12-23)
- [x] NY_EN_23_TASIT · En çok taşıtı olan 5 il (TÜİK Motorlu Kara Taşıtları Eylül 2026): Bursa 1.391.832, Antalya 1.751.229, İzmir 2.185.457, Ankara 3.152.567, İstanbul 6.499.506 (Türkiye 35.065.235, Hakkari 12.439; Antalya nüfusu Bursa'dan az ama aracı çok) — kanca: "Araçların %18,5'i tek bir ilde"
- [x] NY_SQ_24_TIYATRO · Bilgi şıklı soru "Bu antik tiyatro hangi ilde?": Aspendos (Antalya, yıllık opera ve bale festivali, 2026'da 33.), Bergama (İzmir, antik çağın en dik tiyatrolarından), Milet (Aydın, Thales'in kenti, liman Büyük Menderes alüvyonuyla doldu) — kanca: "Antik tiyatroda hâlâ opera"
- [x] NY_BL_22_ESKIAD · Adı değişen 4 il: Kırklareli (Kırk Kilise, 1924), Elazığ (Elaziz, 1937, Atatürk'ün ziyareti sırasında), Batman (İluh köyü, 1957 ilçe) → Mersin (1933–2002 İçel, 4764 sayılı kanun) — kanca: "Bir ilin adı 24 yıl önce değişti"
- Not: İl bazında yalnız otomobil sayısı tek kaynakta (Mayıs 2026) olduğu için sıralama tüm taşıtlara göre yapıldı. Aspendos'un yaşı (MS 161-180 / "iki bin yıllık") ve kapasitesi, Milet tiyatrosu kapasitesi (15/19/25 bin), Bergama'nın tek başına "en dik" iddiası, Elazığ'da adın Atatürk'ün "emriyle" mi "ziyareti sırasında" mı değiştiği ve Batman belediye kuruluş günü kaynaklarda farklı; kullanılmadı ya da yumuşatıldı. Tunceli siyasi hassasiyet nedeniyle konuya alınmadı.
- Not: İlk renderda altyazı "Kırk Kilise'ydi" → "40 KİLİSE'YDİ", "bir milyon üç yüz doksan bin" → "BİR MİLYON 390.000" çıktı; metin "Kırkkilise" ve "bir virgül otuz dokuz milyon" kalıbıyla değiştirilip BL_22 ve EN_23 yeniden okutuldu. Render'da iki EN parçası apt-get adımında 20+ dk takıldı; iş iptal edilip yeniden çalıştırıldı.
- Not: Süreler 51/54/51 sn (Gemini Charon/Puck/Charon); havuza teslim, onay bekliyor. Yönetici raporu bugün plan saati vermedi ("PLAN None", HF_24 ve YM_21 dahil) — planı kontrol et.

## Parti 41 — Karışık formatlar (2026-12-24)
- [x] NY_HF_25_RENK · Görsel hafıza "Renkli iller testi": Tekirdağ, Erzurum, Bitlis (+Muğla, Sinop) — sarı/yeşil/turuncu soruldu; bilgiler Rákóczi'nin müze olan evi, Oltu taşı (tespih), Ahlat Selçuklu Meydan Mezarlığı (UNESCO geçici listesi)
- [x] NY_BL_23_SAKIN · Türkiye'nin sakin şehirleri (Cittaslow): Halfeti (Şanlıurfa) 2013, Akyaka (Muğla) 2011, Gökçeada (Çanakkale) 2011 → ilk: Seferihisar (İzmir) 2009 — kanca: "İlk sakin şehir hangi ilde?"
- [x] NY_YM_22_ELLE · Bu lezzet hangi ilin: Gemlik zeytini (Bursa, AB 2023, "siyah inci"), Kumpir (İstanbul, Ortaköy), Denizli kebabı (Denizli, elle yeniyor) — kanca: "Bu kebap çatal bıçaksız yeniyor"
- Not: Türkiye'deki sakin şehir sayısı (18/28), Gökçeada "ilk sakin ada" iddiası, Ahlat mezar taşı sayısı/alanı ve "en büyük" iddiası, Denizli kebabı tescil yılı (2008/~2020), pişme süresi ve odun türü, kumpirin kökeni çelişkili/tek kaynaklı, kullanılmadı.
- Not: Commons aramaları bugün çoğunlukla boş döndü (divle, harput, badem ezmesi, hardaliye, kerebiç, ceviz ezmesi, mihaliç, silifke, hünkâr beğendi vb.; tekrar denenebilir). Yeni fotoğraflar: denizli_kebabi, gemlik_zeytini (etiketlerde "Gemlik" yazdığı için gemlik_zeytini_b.jpg bulanık), amasya_elmasi (kullanılmadı); kumpir için ambalajda "Didim-Aydın" yazısı bulanıklaştırıldı (kumpir_b.jpg). orcik ve maras_tarhanasi adayları yanlış/uygun değil.
- Not: Süreler 59/53/65 sn (Gemini Puck/Charon/Puck), sesler ilk denemede tam, render 38 işin hepsi başarılı; havuza teslim, onay bekliyor. YM_22 hedefin biraz üstünde (87 kelime). Yönetici raporu yine plan saati vermedi ("PLAN None") — üç gündür aynı.

## Parti 42 — Karışık formatlar (2026-12-25)
- [x] NY_EN_24_PAY · GSYH'den en büyük payı alan 5 il (TÜİK İl Bazında GSYH 2025): Bursa %3,7, Kocaeli %3,8, İzmir %5,8, Ankara %10,2, İstanbul %29,2 (ilk 5 il %52,7; Bayburt %0,06) — kanca: "Ekonominin yarısından fazlası 5 ilde"
- [x] NY_SQ_25_ILCE · Bilgi şıklı soru "Bu ilçe hangi ilde?": Kuşadası (Aydın; Güvercinada'ya yolla bağlı), Avanos (Nevşehir; Kızılırmak kiliyle çömlek), Bodrum (Muğla; Halikarnas Mozolesi, 7 harikadan) — kanca: "7 harikadan biri bir ilçemizdeydi"
- [x] NY_HF_26_HATIRLA · Görsel hafıza "5 saniye bak, rengi hatırla": Kocaeli, Kahramanmaraş, Düzce (+Manisa, Trabzon) — mavi/mor/yeşil soruldu; bilgiler SEKA kağıt müzesi, Maraş dondurması (keçi sütü + salep), en genç il Düzce (1999)
- Not: Bal üretimi sıralaması (Ordu mu Muğla mı birinci) kaynaklarda çelişkili olduğu için kullanılmadı; SEKA için "ilk kağıt fabrikası" ifadesi doğrulanamadı; Kuşadası adının kökeni tek kaynakta, kullanılmadı.
- Not: ny_gtts ilk çalıştırmada sunucu adımında asılı kalıp 50 dk zaman aşımına uğradı; EN_24 için Gemini 8,6 sn kısa ses döndürmüştü. Kanca metni sadeleştirilip yeniden okutuldu (56,5 sn), SQ/HF önbellekten geldi.
- Not: Süreler 57/62/64 sn (Gemini Charon/Puck/Puck); havuza teslim, plan atanmadı (onay bekliyor). HF_26 hedefin biraz üstünde.

## Parti 43 — Karışık formatlar (2026-12-26)
- [x] NY_YM_23_SALGAM · Bu tat hangi ilin: Amasya misket elması (Amasya, coğrafi işaret 2019, mozaiklerde elma tasviri), İsot (Şanlıurfa, güneşte kurutulup torbada terletiliyor), Şalgam suyu (Adana, siyah havuç + şalgam, AB'de tescilli 45. ürün) — kanca: "Adı şalgam ama içinde siyah havuç var"
- [x] NY_BL_24_HAYVAN · Adını ilden alan 4 hayvan: Ankara keçisi (tiftik, coğrafi işaret 2021), Kangal çoban köpeği (Sivas, "bozkırın aslanı"), Denizli horozu (ilk yılında ~20 sn ötüş) → Van kedisi (iki ayrı renk göz, suyu seviyor) — kanca: "Gözleri iki ayrı renk"
- [x] NY_SQ_26_HOYUK · Bilgi şıklı soru "Bu ören yeri hangi ilde?": Çatalhöyük (Konya, sokaksız, evlere çatıdan giriş), Hattuşa (Çorum, Hitit başkenti, Aslanlı Kapı), Gordion (Ankara/Polatlı, Frig başkenti, Ankara'nın ilk dünya mirası) — kanca: "Kral Midas'ın başkenti bugün hangi ilimizde?"
- Not: Rize çayı için Commons'ta iki aramada da serbest lisanslı aday çıkmadı; tescil yılı da (2021/2022) çelişkili. Şalgam için ilk aday market rafıydı (etikette "Adana" yazısı), bardak fotoğrafı seçildi; Commons 429 sınırı yüzünden ny_yemek_foto iki kez "görsel yok" dedi, workflow_dispatch ile üçüncü denemede geldi. Yeni fotoğraflar: adana_salgam, urfa_isot (sec 1). Not: her çalışma "sec"li eski öğeleri yeniden çekiyor (malatya_kayisi, cokertme_kebabi vb. değişmiş olabilir).
- Not: Gordion büyük tümülüsünün sahibi (Midas/Gordios), tümülüs sayısı, tiftik keçisinin %75'inin Ankara'da olduğu, Van kedisinin "yüzmeyi seven tek kedi" olduğu, misket elmasının iki yılda bir ürün vermesi çelişkili/tek kaynaklı, kullanılmadı.
- Not: BL_24 ilk okumada s05 hizalaması bozuk çıktı (0,6 sn, render hazırla adımı ffprobe N/A ile düştü); s05 sadeleştirilip yeniden okutuldu, ikinci denemede tam. BL_24 başlığı 72 karakterdi, 64'e indirilip yeniden final istendi.
- Not: Süreler 58/50/59 sn (Gemini Puck/Charon/Puck), render 30 işin hepsi başarılı; havuza teslim, plan atanmadı ("PLAN None", onay bekliyor).

## Parti 44 — Karışık formatlar (2026-12-27)
- [x] NY_EN_25_KONUT · En çok konut satılan 3 il (TÜİK Konut Satış 2025): İzmir 96.998, Ankara 152.534, İstanbul 280.262 (Türkiye 1.688.910, Cumhuriyet tarihinin rekoru; en az Ardahan 727) — kanca: "2025'te satılan her 6 evden 1'i tek bir ilde"
- [x] NY_HF_27_AKIL · Görsel hafıza "Rengi aklında tut": Edirne, Adıyaman, Trabzon (+Kastamonu, Malatya) — mavi/turuncu/yeşil soruldu; bilgiler Kırkpınar (UNESCO 2010), Nemrut Dağı taş başları, Sümela Manastırı
- [x] NY_BL_25_KELIME · Dünyaya adını veren yerler: Truva atı → trojan (Çanakkale), parşömen ← Pergamon (İzmir/Bergama), menderes ← Büyük Menderes (Aydın) → mozole ← Mausolos'un mezarı (Muğla/Bodrum) — kanca: "'Mozole' kelimesi hangi ilimizden çıktı?"
- Not: Konutta 4./5. sıra (Antalya 86.730, Mersin 57.821) tek kaynakta, liste 3'le sınırlandı. Parşömenin icat tarihi ve papirüs rekabeti hikâyesi, Kırkpınar'ın başlangıç yılı, Sümela yüksekliği kullanılmadı. Angora (Ankara) BL_24 ile çakışmasın diye alınmadı. Yerel kontrolde EN birimi "KONUT" harita etiketiyle çakıştı, "EV" yapıldı.
- Not: BL_25 ilk okumada Gemini 9,9 sn kısa ses döndürdü (sınır 1 yok); kanca sadeleştirildi. İkinci okumada s06 sonuna ~56 sn gürültü eklendi, 6,9 sn'ye kırpılıp render elle başlatıldı (EN/HF aynı çalışmada yeniden render edildi, havuzda zaten olduğu için atlandı).
- Not: Süreler 52/56/61 sn (Gemini Charon/Puck/Charon); havuza teslim, plan atanmadı ("PLAN None", onay bekliyor).

## Parti 45 — Karışık formatlar (2026-12-28)
- [x] NY_SQ_27_GOLLER · Bilgi şıklı soru "Bu göl hangi ilde?": Abant (Bolu, deprem kuşağında tektonik göl), Hazar (Elazığ, "Doğu'nun gizli denizi"), Eğirdir (Isparta, Türkiye'nin dördüncü büyük gölü) — kanca: "Türkiye'nin 4. büyük gölü hangi ilde?"
- [x] NY_YM_24_SAFRAN · Tescilli lezzet hangi ilin: Kerebiç (Mersin, çöven kökünden köpük, mahreç 2019), Antep fıstığı (Gaziantep, menşe adı 2000; Antep baklavasında), Safran (Karabük, Safranbolu'ya adını veren bitki, AB 2024) — kanca: "Bu baharat bir ilçeye adını verdi"
- [x] NY_HF_28_HARITA · Görsel hafıza "5 saniye: renkli harita": Sivas, Eskişehir, Mardin (+Balıkesir, Van) — yeşil/mavi/turuncu soruldu; bilgiler Divriği Ulu Camii taş kapıları (UNESCO 1985), lületaşı (pipo), Mezopotamya Ovası'na bakan taş evler
- Not: Abant'ın heyelan set gölü olduğu (KÜRE) MTA ile çelişti, yalnız "tektonik" kullanıldı; Sapanca Sakarya-Kocaeli ortak olduğu için alınmadı. Eğirdir "2. büyük tatlı su gölü" ve yüzölçümü, Hazar derinlik sırası, lületaşı rezerv/"beyaz altın", Divriği "ilk mimari yapı" ve yapım yılı, Mardin taşının rengi, Antep fıstığının AB yılı çelişkili/tek kaynaklı, kullanılmadı.
- Not: Yeni fotoğraflar: antep_fistigi (CC0), safran (CC0, iplik). Safran Commons'ta "saffron threads"/"saffron spice" aramasında iki kez boş döndü, "Crocus sativus saffron" ile geldi. Koşucular kuyrukta beklediği için her fotoğraf turu ~10-15 dk sürdü.
- Not: Süreler 59/54/57 sn (Gemini Puck ×3), sesler ilk denemede tam; render'da iki YM parçası apt-get/checkout adımında takıldı, iş iptal edilip başarısızlar yeniden çalıştırıldı. Havuza teslim, plan atanmadı ("PLAN None", onay bekliyor).

## Parti 46 — Karışık formatlar (2026-12-29)
- [x] NY_EN_26_BUYUME · Nüfusu en hızlı artan 4 il (TÜİK ADNKS 2025, binde): Kocaeli 14,5, Muğla 16,2, Tekirdağ 17,8, Antalya 20,2 (Türkiye binde 5; 33 ilde nüfus azaldı; İstanbul en çok kişi kazanan ama ilk 4'te yok) — kanca: "Bir ilimiz Türkiye'den 4 kat hızlı büyüyor"
- [x] NY_BL_26_PETROL · Türkiye'nin sanayi ilkleri: İzmir (Anadolu'nun ilk demiryolu, İzmir–Aydın ~130 km), Karabük (ilk ağır sanayi, temel 3 Nisan 1937), Bursa (ilk OSB, 1961) → Batman (Raman'da 8 Mart 1948'de petrol üretimi, ilk rafineri) — kanca: "Petrol serüveni hangi ilde başladı?"
- [x] NY_SQ_28_CARSI · Bilgi şıklı soru "Bu çarşı hangi ilde?": Kapalıçarşı (İstanbul, Fatih dönemi Cevahir Bedesteni), Kemeraltı (İzmir, UNESCO geçici listesi 2020), Zincirli Bedesten (Gaziantep, 1718, yıllarca et hali) — kanca: "Bu tarihi çarşı yıllarca et hali oldu"
- Not: Raman keşif yılı (1940/1946), İzmir–Aydın yapım/açılış yılları (1856-57 / 1860-66), Kapalıçarşı sokak-dükkân sayıları, Gümüşhane düşüş hızı ve Tunceli nüfusu kaynaklarda çelişkili, kullanılmadı.
- Not: Süreler 56/49/64 sn (Gemini Charon/Charon/Puck). BL'de ilk turda Gemini İzmir parçasını okumadı (s02 0,3 sn, eşleşme 57/98); metin değiştirilip yeniden seslendirildi, havuzdaki video yeni sürümle değiştirildi. Havuza teslim, plan atanmadı ("PLAN None", onay bekliyor).
## Parti 47 — Karışık formatlar (2026-12-30)
- [x] NY_HF_29_IPUCU · Görsel hafıza "Haritaya 5 saniye bak": Kayseri, Yozgat, Aksaray (+Çanakkale, Ordu) — mavi/yeşil/turuncu soruldu; bilgiler Kültepe tabletleri (UNESCO Dünya Belleği 2015), Yozgat Çamlığı (1958'de milli park), Sultanhanı Kervansarayı (Alaeddin Keykubad, 1229)
- [x] NY_YM_25_HEYKEL · Bu ürün hangi ilin: Rize çayı (ilk çay fabrikası 1947), Aydın inciri (AB tescilli), Taşköprü sarımsağı (Kastamonu, ~4 bin aile; fotoğraf: sarımsak anıtı) — kanca: "Bu ilçe sarımsağa heykel dikti"
- [x] NY_BL_27_YAGMUR · 2025'in yağmur haritası (MGM 2025 Yağış Değerlendirmesi): Kilis 197,5 (en kurak, normalin %65,6 altı), Karaman 228,3 (İç Anadolu en az), Muğla 636,8 (Ege en çok) → Rize 1.445,2 kg/m² (Kilis'in 7 katı; Türkiye 414,9) — kanca: "Bir ile Kilis'in 7 katı yağmur yağdı"
- Not: EN serisi için fındık (TEPGE PDF robots engelli) ve il bazında yağış ilk 5'i (MGM'de yalnız grafik) doğrulanamadı; üçüncü video BL olarak yapıldı. Yozgat Çamlığı "ilk milli park" (Wikipedia/KÜRE farklı güçte), Kültepe tablet sayısı, Sultanhanı "en büyük kervansaray", Taşköprü AB tescil yılı (2021/2022) ve üretim miktarı, Aydın incirinin AB yılı, Türk çayının başlangıç yılı çelişkili/bulunamadı, kullanılmadı.
- Not: Commons aramaları bugün de çoğunlukla boş döndü (Aydın inciri, Beypazarı kurusu, Maraş biberi, Giresun fındığı, Isparta gülü); incir "intitle:DriedFigs1" dosya adıyla geldi. Yeni fotoğraflar: taskopru_sarimsak (anıt; tepedeki "Taşköprü" yazısı bulanık → _b), rize_cayi (çay bahçesi), aydin_inciri (kamu malı), aydin_inciri2 (CC0, kullanılmadı).
- Not: Süreler 58/50/43 sn (Gemini Puck/Puck/Charon), sesler ilk denemede tam; render kuyruğu paylaşılan koşucular yüzünden ~70 dk sürdü, 37 işin hepsi başarılı. BL_27 hedefin biraz altında (106 kelime → 43 sn). Havuza teslim, plan atanmadı ("PLAN None", onay bekliyor).
## Parti 48 — Karışık formatlar (2026-12-31)
- [x] NY_EN_27_LIMAN · En çok yük elleçlenen 3 liman (UAB Deniz Ticareti 2025): İskenderun 70,9, Kocaeli 83,9, Aliağa 89,5 milyon ton (Türkiye 553,3 milyon ton, Cumhuriyet rekoru; her 6 tondan 1'i Aliağa'da; Ambarlı ilk 3'te yok) — kanca: "En çok yük taşıyan liman İstanbul'da değil"
- [x] NY_SQ_29_YAYLA · Bilgi şıklı soru "Bu yayla hangi ilde?": Ayder (Rize, kaplıca, Kaçkar eteği), Kümbet (Giresun, temmuz şenlikleri), Sultan Murat (Trabzon, rivayete göre adı IV. Murad'ın 1635 seferindeki konaklamasından) — kanca: "Adını padişahtan alan yayla"
- [x] NY_HF_30_RENKLER · Görsel hafıza "5 saniye bak, rengi hatırla": Adana, Niğde, Kırşehir (+Ankara, Şırnak) — turuncu/mavi/yeşil soruldu; bilgiler Taşköprü (Roma dönemi), Gümüşler Manastırı ("gülümseyen Meryem" freski), Cacabey Medresesi (13. yy, Caca Bey)
- Not: YM yerine HF yapıldı: Commons API bu oturumda 429 (çok fazla istek) döndü; kullanılmamış hazır fotoğrafların çoğu etiketli/zayıf (kars_gravyer'de "Kars" yazısı, hardaliye'de "Edirne'den" yazısı). Liman 4./5. sıra yalnız grafikte yuvarlak değerle var; yayla rakımları, Taşköprü yaşı/"en eski köprü", Cacabey'in kesin yılı ve rasathane iddiası çelişkili, kullanılmadı.
- Not: Süreler 50/66/66 sn (Gemini Charon/Puck/Puck), sesler ilk denemede tam. Render'da birçok parça apt-get adımında 20+ dk takıldı; iş iptal edilip başarısızlar yeniden çalıştırıldı (37 işin hepsi başarılı). HF_30 ilk teslimde "14 gün içinde aynı konu: NY_HF_26_HATIRLA" engeline takıldı (aynı bant "5 SANİYE BAK, RENGİ HATIRLA"); bant "RENKLERİ HAFIZANA KAZI" ve başlık değiştirilip yeniden final alındı. Üçü havuzda onay bekliyor, plan atanmadı ("PLAN None").
## Parti 49 — Karışık formatlar (2027-01-01)
- [x] NY_YM_26_TUZ · Bu lezzet hangi ilin: Osmaniye yer fıstığı (AB'de tescilli ilk Türk yer fıstığı, 2024), Gümüşhane pestili ve kömesi (dut + ceviz, coğrafi işaretli), Sivas köftesi (tuzdan başka katkı yok, mahreç 2011; fotoğraf: Sivas Şehir Müzesi köfteci canlandırması) — kanca: "Bu köftede tuzdan başka hiçbir şey yok"
- [x] NY_SQ_30_DELTA · Bilgi şıklı soru "Bu delta hangi ilde?": Göksu (Mersin/Silifke, Ramsar 1994), Kızılırmak (Samsun/Bafra, UNESCO geçici listesi 2016), Gediz (İzmir, flamingoların Türkiye'de ürediği iki alandan biri) — kanca: "Binlerce flamingonun doğduğu delta"
- [x] NY_BL_28_DEV · Türkiye'nin dev yapıları: Çamlıca Kulesi 369 m (İstanbul), 1915 Çanakkale Köprüsü 2.023 m açıklık (Guinness), Karapınar GES 2.600 futbol sahası (Konya) → Yusufeli Barajı 275 m (Artvin, Türkiye'nin en yüksek barajı) — kanca: "En yüksek baraj hangi ilde?"
- Not: Yeni fotoğraflar: osmaniye_fistik (CC BY-SA), gumushane_pestili (sec 2; 0. aday "Pestil, John" adlı alakasız belge), zile_pekmezi (CC0, kullanılmadı). Bu oturumda web sayfası okuma kısıtlıydı, doğrulama Vikipedi/resmî/haber sayfalarından TinyFish ile yapıldı. Yusufeli dünya sıralaması (3./5./7.), Karapınar kurulu gücü ve panel sayısı, Çamlıca "Avrupa'nın en yükseği", delta kuş türü sayıları, Gümüşhane'nin pazar payı (%90) çelişkili/tek kaynaklı, kullanılmadı.
- Not: Süreler 62/67/46 sn (Gemini Puck/Puck/Charon), sesler ilk denemede tam; render 38 işin hepsi başarılı (paylaşılan koşucular yüzünden ~55 dk). SQ_30 hedefin biraz üstünde, BL_28 biraz altında. Havuza teslim, plan atanmadı ("PLAN None", onay bekliyor).

## Parti 50 — Karışık formatlar (2027-01-02)
- [x] NY_EN_28_MUZE · 2025'te en çok gezilen 5 tarihi yer (Kültür ve Turizm Bakanlığı, 02.01.2026): Galata Kulesi 951.338, Zelve–Paşabağlar 1.141.219, Göreme 1.184.285, Hierapolis 2.299.914, Efes 2.550.458 (Türkiye 33.129.106; ilk 5 her 4 ziyaretçiden 1'i) — kanca: "1 numara İstanbul'da değil"
- [x] NY_SQ_31_SARDES · Bilgi şıklı soru "Bu antik kent hangi ilde?": Sagalassos (Burdur/Ağlasun, Antoninler Çeşmesi), Assos (Çanakkale/Ayvacık, Aristoteles MÖ 348), Sardes (Manisa/Salihli, ilk madeni parayı basan Lidya'nın başkenti) — kanca: "Tarihte ilk madeni para hangi ilde basıldı?"
- [x] NY_HF_31_GOR · Görsel hafıza "5 saniye bak, aklında tut": Hatay, Zonguldak, Isparta (+Erzincan, Aydın) — mor/sarı/yeşil soruldu; bilgiler Titus Tüneli (limanı selden korumak için), Uzun Mehmet 1829 taş kömürü, 1 kg gül yağına 3-4 ton çiçek
