"""Dünyanın en farklı 5 barajı · Nasıl Yapıldı serisi içerik kaynağı.
python3 icerik.py kuyruk   -> icerik/dugum/ses_kuyruk/NY_DUNYA_<KOD>.json
python3 icerik.py veri     -> icerik/baraj/<kod>/veri.js
Bölüm sırası: B00 kanca, H1-H3 harita (nehir hikâyesi), B01-B10 yapım."""
import json, os, sys
KOK = os.path.dirname(os.path.abspath(__file__))
TON = ['heyecan', 'anlatici', 'gizem', 'vurgu', 'anlatici', 'anlatici', 'anlatici', 'vurgu', 'anlatici', 'anlatici', 'heyecan', 'anlatici', 'vurgu', 'heyecan']
AD = ['B00', 'H1', 'H2', 'H3', 'B01', 'B02', 'B03', 'B04', 'B05', 'B06', 'B07', 'B08', 'B09', 'B10']

B = {}
B['ucbogaz'] = dict(
 ad="ÜÇ BOĞAZ BARAJI", yer="Hubei, Çin · Yangtze Nehri", yukseklik=181, tip="agirlik", wiki="Three_Gorges_Dam",
 boy=2335, turbin=32, telaffuz={"Yangtze": "Yangçe", "Yichang": "Yiçang"},
 sat=[
  ("Dünyanın en güçlü santrali. İki kilometrelik beton bir duvar. Üç Boğaz Barajı nasıl yapıldı?", "Dünyanın en güçlü santrali. 2 kilometrelik beton bir duvar. Üç Boğaz Barajı nasıl yapıldı?", None, None),
  ("Yangtze, Tibet'in dağlarından doğar. Altı bin üç yüz kilometre akıp Şanghay'da denize dökülür.", "Yangtze, Tibet'in dağlarından doğar. 6.300 km akıp Şanghay'da denize dökülür.", None, None),
  ("Ama bu dev nehir yüzyıllarca taştı. Kıyısındaki milyonlarca insan her yaz sel korkusuyla yaşadı.", "Ama bu dev nehir yüzyıllarca taştı. Kıyısındaki milyonlarca insan her yaz sel korkusuyla yaşadı.", ["SEL", "yüzyıllardır"], None),
  ("Çözüm: Üç dar boğazın çıkışında, Yichang yakınında dev bir beton duvar. Seli tutacak, elektrik üretecekti.", "Çözüm: Üç dar boğazın çıkışında, Yichang yakınında dev bir beton duvar. Seli tutacak, elektrik üretecekti.", ["ÜÇ BOĞAZ", "sel + enerji + ulaşım"], None),
  ("On dört Aralık bin dokuz yüz doksan dört. Yangtze'nin boğazlardan çıktığı geniş vadi.", "14 Aralık 1994. Yangtze'nin boğazlardan çıktığı geniş vadi.", None, [1994, 1994]),
  ("İlk iş, nehri yolundan çekmek. Kıyıya dev bir kanal açıldı ve Yangtze oraya çevrildi.", "İlk iş, nehri yolundan çekmek. Kıyıya dev bir kanal açıldı ve Yangtze oraya çevrildi.", ["DERİVASYON", "Yangtze kanala"], [1995, 1997]),
  ("Kuruyan yatakta temel kayaya kadar kazıldı. Sonra ilk beton bloklar döküldü.", "Kuruyan yatakta temel kayaya kadar kazıldı. Sonra ilk beton bloklar döküldü.", ["BETON AĞIRLIK", "kendi ağırlığıyla tutar"], [1998, 1998]),
  ("Beton, kat kat yükseldi. Toplam yirmi yedi milyon metreküp.", "Beton, kat kat yükseldi. Toplam 27 milyon m³.", ["27 MİLYON m³", "beton"], [1999, 2002]),
  ("Gövde yükseldi. Yüz seksen bir metre yükseklik, iki bin üç yüz otuz beş metre uzunluk.", "Gövde yükseldi. 181 metre yükseklik, 2.335 metre uzunluk.", ["181 m", "2.335 m uzunluk"], [2003, 2006]),
  ("Santrale otuz iki dev türbin yerleşti. Her biri yedi yüz megavat.", "Santrale 32 dev türbin yerleşti. Her biri 700 MW.", ["32 × 700 MW", "türbin-jeneratör"], [2003, 2012]),
  ("İki bin üçte su tutulmaya başlandı ve vadi dolmaya başladı.", "2003'te su tutulmaya başlandı ve vadi dolmaya başladı.", ["2003", "su tutma başladı"], [2003, 2003]),
  ("Arkasında altı yüz kilometre uzunluğunda bir göl oluştu.", "Arkasında 600 km uzunluğunda bir göl oluştu.", ["600 km", "baraj gölü"], [2010, 2010]),
  ("Toplam yirmi iki bin beş yüz megavat gücüyle dünyanın en güçlü santrali.", "Toplam 22.500 MW gücüyle dünyanın en güçlü santrali.", ["22.500 MW", "dünya rekoru"], [2012, 2012]),
  ("Sence bu kadar büyük bir baraj iyi bir fikir miydi? Yorumlara yaz!", "Sence bu kadar büyük bir baraj iyi bir fikir miydi? Yorumlara yaz!", None, None)],
 harita=dict(K=3, baraj=[111.004, 30.823], lat0=31, vurgu=["China"],
   nehir={"Yangtze": [[90.9, 33.4], [93.0, 33.9], [95.5, 33.2], [97.3, 32.9], [98.6, 31.0], [99.1, 29.3], [99.6, 27.6], [100.2, 26.4], [101.3, 26.5], [102.6, 26.3], [103.4, 27.4], [104.6, 28.8], [105.6, 28.9], [106.5, 29.6], [107.4, 29.9], [108.4, 30.8], [109.5, 31.0], [110.4, 31.0], [111.0, 30.82], [111.3, 30.7], [112.2, 30.3], [113.2, 29.6], [114.3, 30.6], [115.4, 29.9], [116.0, 29.7], [117.0, 30.5], [118.0, 31.3], [118.8, 32.06], [119.9, 32.2], [120.9, 31.9], [121.9, 31.4]]},
   sehir={"Şanghay": [121.47, 31.23], "Vuhan": [114.3, 30.59], "Çongçing": [106.55, 29.56], "Yichang": [111.29, 30.69], "Pekin": [116.4, 39.9], "Lhasa": [91.1, 29.65]},
   ulke={"ÇİN": [104.0, 35.5], "HİNDİSTAN": [80.0, 24.0], "MOĞOLİSTAN": [103.0, 46.5]},
   sahneler=[dict(gorus=[106.0, 31.5, 36], gorus2=[107.0, 31.0, 30], ciz=["Yangtze"], sehir=["Lhasa", "Çongçing", "Şanghay"]),
             dict(gorus=[113.5, 30.4, 10], gorus2=[113.0, 30.4, 8], tam=["Yangtze"], sehir=["Vuhan", "Çongçing"]),
             dict(gorus=[111.2, 30.8, 4.5], gorus2=[111.05, 30.8, 2.4], tam=["Yangtze"], pin=True, sehir=["Yichang"])]))

B['jinping'] = dict(
 ad="JİNPİNG-I BARAJI", yer="Sichuan, Çin · Yalong Nehri", yukseklik=305, tip="kemer", wiki="Jinping-I_Dam",
 boy=569, turbin=6, kalinlik=.22, telaffuz={"Jinping": "Cinping", "Sichuan": "Siçuan", "Yangtze": "Yangçe"},
 sat=[
  ("Eyfel Kulesi'nden bile yüksek. Dünyanın en yüksek barajı. Jinping bir nasıl yapıldı?", "Eyfel Kulesi'nden bile yüksek. Dünyanın en yüksek barajı. Jinping-I nasıl yapıldı?", None, None),
  ("Yalong Nehri, Tibet Platosu'ndan doğar. Derin kanyonlardan geçip Yangtze'ye katılır.", "Yalong Nehri, Tibet Platosu'ndan doğar. Derin kanyonlardan geçip Yangtze'ye katılır.", None, None),
  ("Jinping'de nehir dev bir dağın etrafında kıvrılır. Bu kısa yolda tam üç yüz on metre düşer.", "Jinping'de nehir dev bir dağın etrafında kıvrılır. Bu kısa yolda tam 310 metre düşer.", ["310 m", "düşü"], None),
  ("Plan: Kanyonun en dar yerine, ince ama çok yüksek bir kemer baraj.", "Plan: Kanyonun en dar yerine, ince ama çok yüksek bir kemer baraj.", ["KEMER BARAJ", "yükü yamaçlara verir"], None),
  ("İki bin beş. Sichuan'da, Yalong'un dik duvarlı kanyonu.", "2005. Sichuan'da, Yalong'un dik duvarlı kanyonu.", None, [2005, 2005]),
  ("İlk iş, nehri dağın içinden açılan tünellere çevirmek.", "İlk iş, nehri dağın içinden açılan tünellere çevirmek.", ["DERİVASYON", "Yalong tünellere"], [2006, 2006]),
  ("Kanyon tabanı kayaya kadar kazıldı. Kemerin ilk beton blokları döküldü.", "Kanyon tabanı kayaya kadar kazıldı. Kemerin ilk beton blokları döküldü.", ["ÇİFT EĞRİLİKLİ KEMER", "ince beton"], [2009, 2009]),
  ("Kemer, bloklar halinde yükseldi. Suyun bütün yükünü iki yamaca aktarıyor.", "Kemer, bloklar halinde yükseldi. Suyun bütün yükünü iki yamaca aktarıyor.", ["7,4 MİLYON m³", "beton"], [2010, 2012]),
  ("Gövde üç yüz beş metreye ulaştı. Tepede beş yüz altmış sekiz metre uzunluğunda.", "Gövde 305 metreye ulaştı. Tepede 568 metre uzunluğunda.", ["305 m", "dünyanın en yükseği"], [2013, 2013]),
  ("Santrale altı türbin yerleşti. Her biri altı yüz megavat.", "Santrale 6 türbin yerleşti. Her biri 600 MW.", ["6 × 600 MW", "türbin-jeneratör"], [2013, 2014]),
  ("İki bin on üçte kanyon doldu ve ilk türbin dönmeye başladı.", "2013'te kanyon doldu ve ilk türbin dönmeye başladı.", ["2013", "ilk elektrik"], [2013, 2013]),
  ("Arkasında yedi virgül yedi milyar metreküp su tutan bir göl oluştu.", "Arkasında 7,7 milyar m³ su tutan bir göl oluştu.", ["7,7 MİLYAR m³", "baraj gölü"], [2014, 2014]),
  ("Üç bin altı yüz megavat gücüyle, yılda on altı ila on sekiz milyar kilovatsaat elektrik üretiyor.", "3.600 MW gücüyle yılda 16–18 milyar kWh elektrik üretiyor.", ["3.600 MW", "kurulu güç"], [2014, 2014]),
  ("Sence daha yüksek bir baraj yapılabilir mi? Yorumlara yaz!", "Sence daha yüksek bir baraj yapılabilir mi? Yorumlara yaz!", None, None)],
 harita=dict(K=3, baraj=[101.631, 28.183], lat0=29, vurgu=["China"],
   nehir={"Yalong": [[97.6, 34.0], [98.8, 33.4], [99.7, 32.2], [100.3, 31.2], [100.7, 30.5], [101.0, 29.6], [101.35, 28.7], [101.63, 28.18], [101.95, 28.3], [101.85, 27.95], [101.75, 27.45], [101.78, 26.82], [101.75, 26.55]],
          "Yangtze": [[99.1, 29.3], [99.6, 27.6], [100.2, 26.4], [101.3, 26.5], [101.75, 26.55], [102.6, 26.3], [103.4, 27.4], [104.6, 28.8], [106.5, 29.6], [108.4, 30.8], [111.0, 30.82], [114.3, 30.6], [118.8, 32.06], [121.9, 31.4]]},
   sehir={"Chengdu": [104.07, 30.67], "Xichang": [102.27, 27.89], "Panzhihua": [101.72, 26.58], "Şanghay": [121.47, 31.23]},
   ulke={"ÇİN": [104.0, 35.5], "MYANMAR": [96.0, 21.5], "HİNDİSTAN": [80.0, 24.0]},
   sahneler=[dict(gorus=[102.0, 30.0, 14], gorus2=[101.8, 29.4, 11], ciz=["Yalong"], tam=["Yangtze"], sehir=["Chengdu", "Panzhihua"]),
             dict(gorus=[101.8, 28.1, 2.4], gorus2=[101.8, 28.1, 1.6], tam=["Yalong"], sehir=["Xichang"]),
             dict(gorus=[101.66, 28.18, 1.0], gorus2=[101.63, 28.18, .55], tam=["Yalong"], pin=True, sehir=[])]))

B['nurek'] = dict(
 ad="NUREK BARAJI", yer="Tacikistan · Vahş Nehri", yukseklik=300, tip="kil", wiki="Nurek_Dam",
 boy=704, turbin=9, telaffuz={},
 sat=[
  ("Üç yüz metre. Dünyanın en yüksek toprak dolgu barajı. Nurek Barajı nasıl yapıldı?", "300 metre. Dünyanın en yüksek toprak dolgu barajı. Nurek Barajı nasıl yapıldı?", None, None),
  ("Vahş Nehri, Kırgızistan'ın dağlarından doğar. Tacikistan'dan geçip Amu Derya'ya karışır.", "Vahş Nehri, Kırgızistan'ın dağlarından doğar. Tacikistan'dan geçip Amu Derya'ya karışır.", None, None),
  ("Dik vadilerden hızla akan bu nehir, Sovyetler Birliği için büyük bir enerji kaynağıydı.", "Dik vadilerden hızla akan bu nehir, Sovyetler Birliği için büyük bir enerji kaynağıydı.", ["DAĞ NEHRİ", "hızlı ve dik"], None),
  ("Yer: Duşanbe'nin yetmiş beş kilometre doğusunda, derin bir boğaz.", "Yer: Duşanbe'nin 75 km doğusunda, derin bir boğaz.", ["NUREK BOĞAZI", "Duşanbe'ye 75 km"], None),
  ("Bin dokuz yüz altmış bir. Nurek boğazı. Yakınına işçiler için bir kasaba kuruldu.", "1961. Nurek boğazı. Yakınına işçiler için bir kasaba kuruldu.", None, [1961, 1961]),
  ("İlk iş, nehri dağın içinden açılan tünellere çevirmek.", "İlk iş, nehri dağın içinden açılan tünellere çevirmek.", ["DERİVASYON", "Vahş tünellere"], [1962, 1964]),
  ("Kuruyan yatakta temel kazıldı. Gövdenin ortasına, suyu geçirmeyen bir çekirdek kondu.", "Kuruyan yatakta temel kazıldı. Gövdenin ortasına, suyu geçirmeyen bir çekirdek kondu.", ["ÇEKİRDEK", "su geçirmez"], [1966, 1966]),
  ("Etrafına kaya ve toprak serildi. Toplam elli dört milyon metreküp.", "Etrafına kaya ve toprak serildi. Toplam 54 milyon m³.", ["54 MİLYON m³", "kaya + toprak dolgu"], [1967, 1975]),
  ("Gövde yükseldi, yükseldi. Tam üç yüz metre.", "Gövde yükseldi, yükseldi. Tam 300 metre.", ["300 m", "en yüksek dolgu"], [1976, 1980]),
  ("Santrale dokuz türbin yerleşti. İlki bin dokuz yüz yetmiş ikide dönmeye başladı.", "Santrale 9 türbin yerleşti. İlki 1972'de dönmeye başladı.", ["9 TÜRBİN", "1972–1979"], [1972, 1979]),
  ("Bin dokuz yüz sekseninde son kat tamamlandı ve göl tam doldu.", "1980'de son kat tamamlandı ve göl tam doldu.", ["1980", "tamamlandı"], [1980, 1980]),
  ("Bugün üç bin on beş megavat gücüyle ülkenin elektriğinin büyük kısmını karşılıyor.", "Bugün 3.015 MW gücüyle ülkenin elektriğinin büyük kısmını karşılıyor.", ["3.015 MW", "kurulu güç"], [1980, 1980]),
  ("Ama rekoru tehlikede. Aynı nehirde yapılan Rogun Barajı onu geçecek.", "Ama rekoru tehlikede: Aynı nehirde yapılan Rogun Barajı onu geçecek.", ["ROGUN", "yapım sürüyor"], None),
  ("Sence toprakla mı yükselmek daha zor, betonla mı? Yorumlara yaz!", "Sence toprakla mı yükselmek daha zor, betonla mı? Yorumlara yaz!", None, None)],
 harita=dict(K=3, baraj=[69.348, 38.372], lat0=38, vurgu=["Tajikistan"],
   nehir={"Vahş": [[72.9, 39.35], [72.0, 39.2], [71.3, 39.15], [70.85, 39.1], [70.37, 39.03], [70.1, 38.9], [69.95, 38.78], [69.78, 38.69], [69.62, 38.6], [69.47, 38.48], [69.348, 38.372], [69.28, 38.25], [69.1, 38.05], [68.9, 37.9], [68.78, 37.75], [68.6, 37.45], [68.4, 37.2], [68.21, 37.02]],
          "Amu Derya": [[71.5, 37.2], [70.3, 37.6], [69.5, 37.4], [68.6, 37.12], [67.6, 37.25], [66.6, 37.4], [65.4, 37.9], [64.4, 38.6], [63.4, 39.2], [62.3, 40.2], [61.3, 41.3], [60.4, 42.3], [59.9, 43.0], [59.5, 43.7]]},
   sehir={"Duşanbe": [68.78, 38.56], "Nurek": [69.32, 38.39], "Bişkek": [74.59, 42.87], "Semerkant": [66.96, 39.65]},
   ulke={"TACİKİSTAN": [71.0, 38.9], "ÖZBEKİSTAN": [63.5, 41.5], "KIRGIZİSTAN": [74.5, 41.4], "AFGANİSTAN": [66.5, 34.5]},
   sahneler=[dict(gorus=[67.0, 39.5, 15], gorus2=[67.8, 39.2, 12], ciz=["Vahş", "Amu Derya"], sehir=["Duşanbe", "Semerkant"]),
             dict(gorus=[70.3, 38.6, 4.5], gorus2=[70.0, 38.6, 3.6], tam=["Vahş", "Amu Derya"], sehir=["Duşanbe"]),
             dict(gorus=[69.2, 38.45, 1.8], gorus2=[69.32, 38.4, 1.0], tam=["Vahş"], pin=True, sehir=["Duşanbe", "Nurek"])]))

B['itaipu'] = dict(
 ad="ITAIPU BARAJI", yer="Brezilya – Paraguay · Paraná Nehri", yukseklik=196, tip="agirlik", wiki="Itaipu_Dam",
 boy=1400, turbin=20, telaffuz={"Itaipu": "İtaypu", "Paraná": "Parana", "Foz do Iguaçu": "Foz du İguasu", "Guaíra": "Guayra"},
 sat=[
  ("İki ülke, tek baraj. Yıllarca dünyanın en çok elektrik üreten santrali. Itaipu nasıl yapıldı?", "İki ülke, tek baraj. Yıllarca dünyanın en çok elektrik üreten santrali. Itaipu nasıl yapıldı?", None, None),
  ("Paraná Nehri, Brezilya'nın iç kesimlerinde doğar. Arjantin'de okyanusa ulaşır.", "Paraná Nehri, Brezilya'nın iç kesimlerinde doğar. Arjantin'de okyanusa ulaşır.", None, None),
  ("Bir bölümü Brezilya ile Paraguay arasında sınır çizer. İki ülke de enerjiye ihtiyaç duyuyordu.", "Bir bölümü Brezilya ile Paraguay arasında sınır çizer. İki ülke de enerjiye ihtiyaç duyuyordu.", ["SINIR NEHRİ", "Brezilya | Paraguay"], None),
  ("Bin dokuz yüz yetmiş üçte anlaştılar: Sınırda ortak bir baraj yapılacak, sahipliği yarı yarıya olacaktı.", "1973'te anlaştılar: Sınırda ortak bir baraj yapılacak, sahipliği yarı yarıya olacaktı.", ["ITAIPU ANTLAŞMASI", "1973"], None),
  ("Bin dokuz yüz yetmiş beş. Foz do Iguaçu yakınında, Paraná'nın sınır vadisi.", "1975. Foz do Iguaçu yakınında, Paraná'nın sınır vadisi.", None, [1975, 1975]),
  ("İlk iş, nehri yolundan çekmek. Bin dokuz yüz yetmiş sekizde Paraná, kayaya oyulan dev bir kanala çevrildi.", "İlk iş, nehri yolundan çekmek. 1978'de Paraná, kayaya oyulan dev bir kanala çevrildi.", ["DERİVASYON", "2 km'lik kanal"], [1976, 1978]),
  ("Kuruyan yatakta temel kazıldı. İçi boş beton bloklar yükselmeye başladı.", "Kuruyan yatakta temel kazıldı. İçi boş beton bloklar yükselmeye başladı.", ["İÇİ BOŞ AĞIRLIK", "%30 daha az beton"], [1979, 1979]),
  ("Bu tasarım yüzde otuz daha az beton demekti. Yine de on iki milyon metreküp beton döküldü.", "Bu tasarım %30 daha az beton demekti. Yine de 12,3 milyon m³ beton döküldü.", ["12,3 MİLYON m³", "beton"], [1979, 1981]),
  ("Ana gövde yüz doksan altı metreye çıktı. Setlerle birlikte yedi virgül dokuz kilometre.", "Ana gövde 196 metreye çıktı. Setlerle birlikte 7,9 km.", ["196 m", "7,9 km toplam uzunluk"], [1982, 1982]),
  ("Santrale yirmi türbin yerleşti. Her biri yedi yüz megavat.", "Santrale 20 türbin yerleşti. Her biri 700 MW.", ["20 × 700 MW", "türbin-jeneratör"], [1984, 2007]),
  ("Bin dokuz yüz seksen ikide su tutuldu. Ünlü Guaíra Şelaleleri sular altında kaldı.", "1982'de su tutuldu. Ünlü Guaíra Şelaleleri sular altında kaldı.", ["1982", "su tutma"], [1982, 1982]),
  ("Bin dokuz yüz seksen dörtte ilk türbin döndü. Bugün on dört bin megavat güce sahip.", "1984'te ilk türbin döndü. Bugün 14.000 MW güce sahip.", ["14.000 MW", "kurulu güç"], [1984, 1984]),
  ("İki bin on altıda yüz üç milyar kilovatsaat üreterek dünya rekoru kırdı.", "2016'da 103 milyar kWh üreterek dünya rekoru kırdı.", ["103 MİLYAR kWh", "2016 dünya rekoru"], [2016, 2016]),
  ("Sence iki ülkenin ortak barajı iyi bir fikir mi? Yorumlara yaz!", "Sence iki ülkenin ortak barajı iyi bir fikir mi? Yorumlara yaz!", None, None)],
 harita=dict(K=3, baraj=[-54.589, -25.408], lat0=-25, vurgu=["Brazil", "Paraguay"],
   nehir={"Paraná": [[-51.0, -20.1], [-51.6, -21.4], [-52.4, -22.2], [-53.2, -22.9], [-53.9, -24.0], [-54.3, -24.6], [-54.589, -25.408], [-54.6, -25.6], [-55.2, -26.9], [-55.9, -27.35], [-56.9, -27.45], [-58.6, -27.3], [-59.2, -28.5], [-59.6, -29.6], [-60.5, -31.0], [-60.7, -31.7], [-60.6, -32.95], [-59.6, -33.6], [-58.5, -34.1], [-57.5, -34.8]]},
   sehir={"Foz do Iguaçu": [-54.58, -25.55], "Asunción": [-57.58, -25.28], "Buenos Aires": [-58.38, -34.6], "São Paulo": [-46.63, -23.55]},
   ulke={"BREZİLYA": [-50.0, -13.0], "PARAGUAY": [-58.4, -23.3], "ARJANTİN": [-64.0, -33.0], "BOLİVYA": [-64.5, -17.0]},
   sahneler=[dict(gorus=[-56.0, -27.0, 22], gorus2=[-55.6, -26.6, 17], ciz=["Paraná"], sehir=["São Paulo", "Buenos Aires"]),
             dict(gorus=[-55.2, -25.6, 7], gorus2=[-55.0, -25.5, 5.5], tam=["Paraná"], sehir=["Asunción", "Foz do Iguaçu"]),
             dict(gorus=[-54.7, -25.45, 1.6], gorus2=[-54.6, -25.42, .9], tam=["Paraná"], pin=True, sehir=["Foz do Iguaçu"])]))

B['hoover'] = dict(
 ad="HOOVER BARAJI", yer="Nevada – Arizona, ABD · Colorado Nehri", yukseklik=221, tip="kemer", wiki="Hoover_Dam",
 boy=379, turbin=17, kalinlik=.62, telaffuz={"Hoover": "Huvır", "Mead": "Mid", "Nevada": "Nevada"},
 sat=[
  ("Büyük Buhran'da çölün ortasında bir mucize. Hoover Barajı nasıl yapıldı?", "Büyük Buhran'da çölün ortasında bir mucize. Hoover Barajı nasıl yapıldı?", None, None),
  ("Colorado Nehri, Kayalık Dağlar'dan doğar. Büyük Kanyon'u oyar ve Kaliforniya Körfezi'ne akar.", "Colorado Nehri, Kayalık Dağlar'dan doğar. Büyük Kanyon'u oyar ve Kaliforniya Körfezi'ne akar.", None, None),
  ("Ama nehir kontrolsüzdü. İlkbaharda sel, yazın kuraklık. Çöldeki şehirler suya muhtaçtı.", "Ama nehir kontrolsüzdü: İlkbaharda sel, yazın kuraklık. Çöldeki şehirler suya muhtaçtı.", ["SEL + KURAKLIK", "kontrolsüz nehir"], None),
  ("Yer: Nevada ile Arizona sınırındaki dar Kara Kanyon.", "Yer: Nevada ile Arizona sınırındaki dar Kara Kanyon.", ["KARA KANYON", "Black Canyon"], None),
  ("Bin dokuz yüz otuz bir. Büyük Buhran yılları. Binlerce işçi kanyona geldi.", "1931. Büyük Buhran yılları. Binlerce işçi kanyona geldi.", None, [1931, 1931]),
  ("İlk iş, nehri yolundan çekmek. Kanyonun iki yanına dört dev tünel açıldı.", "İlk iş, nehri yolundan çekmek. Kanyonun iki yanına 4 dev tünel açıldı.", ["4 TÜNEL", "15 m çapında"], [1931, 1932]),
  ("Kuruyan yatakta temel kazıldı. Bin dokuz yüz otuz üçte ilk beton döküldü.", "Kuruyan yatakta temel kazıldı. 1933'te ilk beton döküldü.", ["KEMER-AĞIRLIK", "beton"], [1933, 1933]),
  ("Beton dev bloklar halinde döküldü. İçine soğutma boruları gömüldü.", "Beton dev bloklar halinde döküldü. İçine soğutma boruları gömüldü.", ["SOĞUTMA BORULARI", "beton hızla katılaştı"], [1933, 1935]),
  ("Gövde iki yüz yirmi bir metreye ulaştı. İki buçuk milyon metreküp beton.", "Gövde 221 metreye ulaştı. 2,5 milyon m³ beton.", ["221 m", "2,5 milyon m³ beton"], [1935, 1935]),
  ("Santrale dev türbinler yerleşti. İlki bin dokuz yüz otuz altıda elektrik üretti.", "Santrale dev türbinler yerleşti. İlki 1936'da elektrik üretti.", ["17 TÜRBİN", "ilki 1936"], [1936, 1936]),
  ("Tüneller kapandı ve arkasında Mead Gölü oluştu. Amerika'nın en büyük yapay gölü.", "Tüneller kapandı ve arkasında Mead Gölü oluştu. ABD'nin en büyük yapay gölü.", ["MEAD GÖLÜ", "ABD'nin en büyüğü"], [1935, 1935]),
  ("Planlanandan iki yıl önce, bin dokuz yüz otuz altıda tamamlandı.", "Planlanandan 2 yıl önce, 1936'da tamamlandı.", ["2 YIL ERKEN", "1936"], [1936, 1936]),
  ("Bugün iki bin seksen megavat gücüyle milyonlarca insana elektrik veriyor.", "Bugün 2.080 MW gücüyle milyonlarca insana elektrik veriyor.", ["2.080 MW", "kurulu güç"], [1936, 1936]),
  ("Sence doksan yıl önce bunu nasıl başardılar? Yorumlara yaz!", "Sence 90 yıl önce bunu nasıl başardılar? Yorumlara yaz!", None, None)],
 harita=dict(K=3, baraj=[-114.737, 36.016], lat0=36, vurgu=["United States of America"],
   nehir={"Colorado": [[-105.8, 40.3], [-106.6, 39.9], [-107.3, 39.55], [-108.5, 39.1], [-109.6, 38.6], [-110.1, 38.0], [-110.7, 37.4], [-111.49, 36.94], [-111.8, 36.4], [-112.3, 36.15], [-113.0, 36.05], [-113.9, 36.05], [-114.4, 36.1], [-114.737, 36.016], [-114.6, 35.2], [-114.45, 34.3], [-114.6, 33.4], [-114.6, 32.73], [-114.8, 32.1], [-114.85, 31.7]]},
   sehir={"Las Vegas": [-115.14, 36.17], "Los Angeles": [-118.24, 34.05], "Phoenix": [-112.07, 33.45], "Denver": [-104.99, 39.74]},
   ulke={"ABD": [-110.0, 41.5], "MEKSİKA": [-108.0, 28.0]},
   sahneler=[dict(gorus=[-111.5, 36.0, 14], gorus2=[-111.8, 36.2, 11], ciz=["Colorado"], sehir=["Denver", "Los Angeles", "Phoenix"]),
             dict(gorus=[-114.0, 35.6, 6], gorus2=[-114.3, 35.8, 4.5], tam=["Colorado"], sehir=["Las Vegas", "Los Angeles", "Phoenix"]),
             dict(gorus=[-114.85, 36.08, 1.2], gorus2=[-114.75, 36.03, .6], tam=["Colorado"], pin=True, sehir=["Las Vegas"])]))

KOD = {'ucbogaz': 'UCBOGAZ', 'jinping': 'JINPING', 'nurek': 'NUREK', 'itaipu': 'ITAIPU', 'hoover': 'HOOVER'}

def kuyruk():
    for k, b in B.items():
        par = [dict(ad=a, ton=t, metin=s[0]) for a, t, s in zip(AD, TON, b['sat'])]
        j = dict(kod=f"NY_DUNYA_{KOD[k]}", ref="icerik/dugum/ses_ref/puck_ref.wav", max_deneme=6, telaffuz=b['telaffuz'], parcalar=par)
        json.dump(j, open(os.path.join(KOK, '..', '..', 'dugum', 'ses_kuyruk', f"NY_DUNYA_{KOD[k]}.json"), 'w'), ensure_ascii=False, indent=1)

YIL_DUZELT = {  # türbin/göl yılları gövde yıllarıyla iç içe: yıl geri gitmesin diye bu bölümlerde yıl gizlenir (None)
 'ucbogaz': {'B05': [2003, 2006], 'B06': [2006, 2012], 'B07': None, 'B08': None},
 'itaipu': {'B06': None}, 'hoover': {'B06': None}, 'jinping': {'B06': None}, 'nurek': {'B06': None}}
def veri():
    for k, d in YIL_DUZELT.items():
        for ad, v in d.items():
            i = AD.index(ad); t = list(B[k]['sat'][i]); t[3] = v; B[k]['sat'][i] = tuple(t)
    ne = json.load(open(os.path.join(KOK, 'nehirler.json'))); ne['itaipu|Paraná'] = json.load(open(os.path.join(KOK, 'parana.json')))
    for k, b in B.items():
        for n in b['harita']['nehir']:
            if f'{k}|{n}' in ne: b['harita']['nehir'][n] = ne[f'{k}|{n}']
        d = os.path.join(KOK, '..', k); os.makedirs(d, exist_ok=True)
        cfg = dict(ad=b['ad'], yer=b['yer'], yukseklik=b['yukseklik'], cap=[s[1] for s in b['sat']], chip=[s[2] for s in b['sat']],
                   yil=[s[3] for s in b['sat']], harita=b['harita'])
        open(os.path.join(d, 'veri.js'), 'w').write('window.CFG = ' + json.dumps(cfg, ensure_ascii=False, indent=1) + ';\n')

if __name__ == '__main__':
    {'kuyruk': kuyruk, 'veri': veri}[sys.argv[1]]()
