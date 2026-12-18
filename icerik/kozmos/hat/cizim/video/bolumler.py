import json
def b(k,s,y,i=None,z=1.9):
    d={"kare":k,"sure":s,"yazi":y,"z":1.0 if i is None else z}
    if i: d["isaret"]=i
    return d
E={}
E['hes']=("KZ_HES","KozmosLab_CizimSeti_02_Hidroelektrik",["Düşen sudan ışığa.","İşte böyle."],[
 b('kapak',4,"Barajın gücü suyun <miktarından> değil, <düştüğü yükseklikten> gelir."),
 b('kapak',4.4,"Göldeki su, su alma ağzından <cebri boruya> girer.",[2,4],2.0),
 b('kapak',4.2,"Yüzlerce metre aşağı düşerken <hızlanır>.",[4,5],2.0),
 b('turbin',3.4,"Aşağıda onu bir <türbin> bekler."),
 b('turbin',4.6,"Salyangoz gövde suyu çarkın <etrafına sarar>.",[2,3]),
 b('turbin',4.6,"Su kepçelere çarpar, çark ve mil <dönmeye başlar>.",[4,5]),
 b('jenerator',3.4,"Mil, yukarıdaki <jeneratöre> uzanır."),
 b('jenerator',4.8,"Rotor yavaş döner ama <40 kutbu> var.",[1,4]),
 b('jenerator',4.6,"Kutuplar statorun önünden geçtikçe sargılarda <akım doğar>.",[2,3]),
])
E['cimento']=("KZ_CIMENTO","KozmosLab_CizimSeti_03_Cimento",["Taştan duvara.","İşte böyle."],[
 b('kapak',4,"Çimento, kireç taşının <pişirilmesiyle> yapılır."),
 b('kapak',4.2,"Taş kırılır, kille karıştırılıp <un gibi> öğütülür.",[1,3],2.0),
 b('kapak',4.4,"Bu toz, kuleden inip <döner fırına> girer.",[4,5],2.0),
 b('siklon',3.4,"Kule, aslında dev bir <ısı değiştirici>."),
 b('siklon',4.6,"Toz <yukarıdan> iner, sıcak gaz <aşağıdan> çıkar.",[1,4]),
 b('siklon',4.6,"Fırına varmadan kireç taşının çoğu <ayrışmış> olur.",[5,6]),
 b('firin',3.4,"Sonra eğik ve yavaş dönen <fırın>."),
 b('firin',4.8,"Ucundaki alev malzemeyi <yaklaşık 1450 °C'ye> çıkarır.",[7,6]),
 b('firin',4.6,"Çıkan bilyeler <klinker>: öğütülünce çimento olur.",[8]),
])
E['su_aritma']=("KZ_SUARITMA","KozmosLab_CizimSeti_04_IcmeSuyu",["Gölden musluğa.","İşte böyle."],[
 b('kapak',4,"Musluğa gelen su önce bir <çamur havuzunda> dinlenir."),
 b('kapak',4.4,"Suya katılan kimyasal, kiri <küçük topaklara> çevirir.",[2,3],2.0),
 b('kapak',4.2,"Sonra su <kum filtrelerinden> geçer, klorlanır.",[5,6],2.0),
 b('cokeltme',3.4,"Önce <çökeltme havuzu>."),
 b('cokeltme',4.6,"Topaklar <kendi ağırlığıyla> dibe çöker.",[3,4]),
 b('cokeltme',4.6,"Üstteki berrak su <savak oluklarından> taşar.",[7,8]),
 b('filtre',3.4,"Son temizliği bir <kum yatağı> yapar."),
 b('filtre',4.8,"Su antrasit, kum ve çakıl katmanlarından <süzülür>.",[3,4,5]),
 b('filtre',4.6,"Filtre tıkanınca su <tersine> verilip yıkanır.",[8,2]),
])
E['atiksu']=("KZ_ATIKSU","KozmosLab_CizimSeti_05_AtikSu",["Kirden enerjiye.","İşte böyle."],[
 b('kapak',4,"Pis suyu temizleyen asıl işçiler <bakteriler>."),
 b('kapak',4.2,"Önce ızgara çöpü, kum tutucu <kumu> ayırır.",[2,3],2.0),
 b('kapak',4.4,"Sonra su <havalandırma havuzuna> gelir.",[5,6],2.0),
 b('havuz',3.4,"Burası bakterilerin <mutfağı>."),
 b('havuz',4.6,"Dipteki difüzörlerden <hava> üflenir.",[3,4]),
 b('havuz',4.6,"Oksijenle beslenen bakteriler <kiri yer>, flok olur.",[5,6]),
 b('curutucu',3.4,"Geriye kalan çamur ise <çürütücüye> gider."),
 b('curutucu',4.8,"Oksijensiz ortamda bakteriler <metan> üretir.",[2,4]),
 b('curutucu',4.6,"Bu biyogaz motorda yakılıp <elektriğe> dönüşür.",[6,7]),
])
E['cam']=("KZ_CAM","KozmosLab_CizimSeti_06_CamSise",["Kumdan şişeye.","İşte böyle."],[
 b('kapak',4,"Bir cam şişe; <kum, soda ve kireçtir>."),
 b('kapak',4.2,"Hammaddeler karışır ve <ergitme fırınına> girer.",[2,3],2.0),
 b('kapak',4.4,"Eriyik damlalara kesilir, <IS makinesinde> şekillenir.",[5,6],2.0),
 b('kalip',3.4,"Şişe <iki kalıpta> doğar."),
 b('kalip',4.6,"Kızgın bir <cam damlası> ilk kalıba düşer.",[3,4]),
 b('kalip',4.6,"Kol onu çevirir, <basınçlı hava> son şeklini verir.",[5,6]),
 b('firin',3.4,"Cam fırını yıllarca <hiç sönmez>."),
 b('firin',4.8,"Alevler eriyiğin üstünden geçer: <yaklaşık 1500 °C>.",[4,2]),
 b('firin',4.6,"Atık ısı <rejeneratör> tuğlalarında geri kazanılır.",[6,8]),
])
E['ruzgar']=("KZ_RUZGAR","KozmosLab_CizimSeti_07_Ruzgar",["Havadan akıma.","İşte böyle."],[
 b('kapak',4,"Rüzgâr santrali <havayı akıma> çevirir."),
 b('kapak',4.2,"Rüzgâr kanatları iter, <rotor döner>.",[1,2],2.0),
 b('kapak',4.4,"Akım kule dibindeki trafodan <yer altı kablolarına> geçer.",[5,6],2.0),
 b('nasel',3.4,"Asıl iş tepedeki <nasel> içinde."),
 b('nasel',4.6,"Rotor dakikada <10–15 tur> atar.",[1,4]),
 b('nasel',4.6,"Dişli kutusu bunu <yaklaşık yüz kat> hızlandırır.",[5,7]),
 b('kanat',3.4,"Fırtınada ise başka bir hile var."),
 b('kanat',4.8,"Pitch motoru kanadı <kendi ekseninde> çevirir.",[3,2]),
 b('kanat',4.6,"Kanat <bıçak gibi yan döner>, rotor yavaşlar.",[7,8]),
])
E['celik']=("KZ_CELIK","KozmosLab_CizimSeti_08_Celik",["Hurdadan inşaat demirine.","İşte böyle."],[
 b('kapak',4,"Hurda araba, <inşaat demiri> olarak geri döner."),
 b('kapak',4.2,"Hurda sepetle <ark ocağına> boşaltılır.",[2,3],2.0),
 b('kapak',4.4,"Sıvı çelik pota ocağında arıtılıp <döküme> gider.",[5,6],2.0),
 b('ark',3.4,"Üç karbon elektrot iner."),
 b('ark',4.6,"Aralarında <yıldırım gibi> bir ark oluşur.",[1,2]),
 b('ark',4.6,"Hurda bir saatten kısa sürede <sıvı çeliğe> döner.",[3,4]),
 b('dokum',3.4,"Sonra <hiç durmayan> döküm."),
 b('dokum',4.8,"Çelik bakır kalıpta dıştan <kabuklaşır>.",[3,4]),
 b('dokum',4.6,"Su spreyleri içini dondurur, hamlaç <kütüklere> keser.",[5,7]),
])
E['kagit']=("KZ_KAGIT","KozmosLab_CizimSeti_09_Kagit",["Ağaçtan bobine.","İşte böyle."],[
 b('kapak',4,"Bir kâğıt tabakası <yüzde 99 su> olarak başlar."),
 b('kapak',4.2,"Odun yongalanır, kimyasallarla <pişirilir>.",[3,4],2.0),
 b('kapak',4.4,"Lif hamuru dev <kâğıt makinesine> gelir.",[6,7],2.0),
 b('elek',3.4,"İlk durak: <elek>."),
 b('elek',4.6,"Hamur hareketli eleğe <püskürtülür>.",[2,3]),
 b('elek',4.6,"Su süzülür, <lifler üstte> kalıp tabaka olur.",[7,9]),
 b('kurutma',3.4,"Sonra <buharlı silindirler>."),
 b('kurutma',4.8,"Kâğıt silindirlerin üstünden ve altından <zikzak> geçer.",[2,3]),
 b('kurutma',4.6,"Kalan su <buhar olup> davlumbazdan çekilir.",[5,7]),
])
E['un']=("KZ_UN","KozmosLab_CizimSeti_10_Un",["Buğdaydan una.","İşte böyle."],[
 b('kapak',4,"Un, buğdayın <onlarca kez> kırılıp elenmesidir."),
 b('kapak',4.2,"Buğday temizlenir, nemlendirilip <dinlendirilir>.",[2,3],2.0),
 b('kapak',4.4,"Sonra <vals ve elek> arasında defalarca dolaşır.",[4,5],2.0),
 b('vals',3.4,"İşte bir <valsli değirmen>."),
 b('vals',4.6,"İki vals birbirine doğru <farklı hızda> döner.",[3,4]),
 b('vals',4.6,"Tane ezilmez, <makas gibi> açılır.",[6,7]),
 b('elek',3.4,"Sonra <plansifter> sallanır."),
 b('elek',4.8,"İri kepek <üstte kalır>, irmik ortada ayrılır.",[3,4]),
 b('elek',4.6,"En ince <un> en alttaki elekten geçer.",[6,8]),
])
E['sut']=("KZ_SUT","KozmosLab_CizimSeti_11_UHTSut",["Çiftlikten kutuya.","İşte böyle."],[
 b('kapak',4,"Kutu süt, <birkaç saniyelik> bir sıcaklıkla aylarca dayanır."),
 b('kapak',4.2,"Süt soğutulur, kreması <ayarlanır>.",[3,4],2.0),
 b('kapak',4.4,"Sonra <UHT ünitesine> girer.",[5,6],2.0),
 b('esanjor',3.4,"Isıtmayı <ince plakalar> yapar."),
 b('esanjor',4.6,"Süt ve sıcak su plakanın iki yanından <ters yönde> akar.",[5,6]),
 b('esanjor',4.6,"Tutma borusunda süt <135–140 °C'de> birkaç saniye kalır.",[8]),
 b('dolum',3.4,"Sonra <mikropsuz> dolum."),
 b('dolum',4.8,"Ambalaj <peroksit banyosundan> geçip tüp olur.",[1,2]),
 b('dolum',4.6,"Süt dolarken çeneler tüpü <mühürler ve keser>.",[5,7]),
])
E['dogalgaz']=("KZ_DOGALGAZ","KozmosLab_CizimSeti_12_DogalgazKompresor",["Basınç yeniden yolda.","İşte böyle."],[
 b('kapak',4,"Gaz boruda yol aldıkça <basıncını kaybeder>."),
 b('kapak',4.2,"İstasyon önce gazı <filtrelerde> temizler.",[1,3],2.0),
 b('kapak',4.4,"Sonra <gaz türbinli kompresörler> devreye girer.",[4,5],2.0),
 b('kompresor',3.4,"Burada bir <jet motoru> çalışır."),
 b('kompresor',4.6,"Türbin, hattaki gazın <küçük bir kısmını> yakar.",[2,3]),
 b('kompresor',4.6,"Çarklar gazı savurur, difüzörde hız <basınca> döner.",[8,9]),
 b('sogutucu',3.4,"Sıkışan gaz <ısınır>."),
 b('sogutucu',4.8,"Gaz <kanatlı borulardan> geçer.",[2,3]),
 b('sogutucu',4.6,"Alttaki fanlar havayı üfler, gaz <soğuyup> yola çıkar.",[5,8]),
])
for k,(on,ad,son,bl) in E.items():
    json.dump({"onek":on,"cikti":ad,"son":son,"bloklar":bl},open(f'{k}.json','w'),ensure_ascii=False,indent=1)
print(len(E))
