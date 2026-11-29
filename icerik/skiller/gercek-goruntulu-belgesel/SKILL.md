---
name: "gercek-goruntulu-belgesel"
description: "Antik Stüdyo için gerçek drone/stok görüntülü belgesel videosu üret: senaryo, klon ses, elle seçilmiş Pixabay klipleri, uydu haritası, altyazı, kapak, YouTube yayını (sunucuda)."
---

# Gerçek Görüntülü Belgesel (Antik Stüdyo)

Örnek format: Horizon Türkiye tarzı. Gerçek 4K drone/doğa görüntüleri, 4–5 sn kesmeler, animasyonlu uydu haritası, belgesel anlatıcı sesi, sesle eşleşen altyazı. İlk örnek: Tuna belgeseli (3 dk 40 sn).

## Değişmez kurallar
- Her iş sunucuda (Cutkoda VPS) yapılır. Kullanıcının bilgisayarına bir şey kurulmaz, ondan dosya yüklemesi istenmez.
- Antik Stüdyo ayrı bir markadır. CutkodA ve Aksaray Enerji ile karıştırılmaz. Yayın arabas400 hesabındaki Antik Stüdyo kanalından yapılır (kanal kimliği UC77LyY3gqWmBNAKp2lbsGBg).
- Telif:
  - Yalnız ticari kullanıma açık görüntüler kullanılır (Pixabay Lisansı, CC0, kamu malı).
  - Başka içerik üreticisinin görüntüsü ve sesi, maç görüntüsü, kulüp logosu kullanılmaz.
  - Eski plak kayıtları kullanılmaz (Content ID riski). Kamu malı bir ezgi gerekiyorsa kendi düzenlememiz yapılır.
- Gerçek kişilerin web'den bulunan fotoğrafları videoya konmaz. Kişi anlatılırken mekân, harita ve dönem atmosferi gösterilir.
- YouTube yükleme robotunun sentetik içerik işareti, iş dosyasındaki `sentetik: true` alanıyla açılır.
- Yayın ve planlama yalnız kullanıcı onayıyla yapılır.
- Sırlar (API anahtarları) hiçbir çıktıya yazılmaz.

## Dosya düzeni
- Senaryo: `cutkoda/cutkoda` deposunda `sunucu/islem/belgesel/<ad>/sahneler.json`.
  - Her sahnede `id`, `yer`, `alt`, `metin` ve `q` alanları bulunur.
  - `yer`: null, `harita` ya da şehir anahtarı.
  - `alt`: alt bant metni, "BAŞLIK · alt bilgi" biçiminde.
  - `q`: İngilizce stok arama sözcükleri.
- Sunucudaki çalışma klasörü: `/opt/cutkoda/antik_medya/belgesel/<ad>/`. Alt klasörleri: `ses/`, `klip/` (içinde `kaynaklar.json`), `harita/` (`zemin.jpg`, `cizgi.json`), `is/` (sahne önbelleği), `cikti/`, `yayin/`.
- Sunucu işleri `islem.yml` ile çalıştırılır: `gh api -X POST repos/cutkoda/cutkoda/actions/workflows/islem.yml/dispatches -f ref=main -f 'inputs[islem]=<betik>'`. Çıktılar rapor dalında `<betik>/` altına düşer.

## Adımlar

1. **Araştırma ve senaryo**
   - Senaryo 12–14 sahne, yaklaşık 430–450 kelimedir (3,5 dk). Her rakam, tarih ve alıntı web'den doğrulanır. Jülyen ve Gregoryen takvim farkına dikkat edilir.
   - İlk sahne bir kancadır (soru ya da şaşırtıcı bilgi). 2. sahne ve son sahne harita sahnesidir.
   - Şehir sahnelerine `alt` bandı yazılır.
   - Metin humanizer kurallarıyla yazılır: yapay "X değil Y" kalıpları ve slogan cümleleri kullanılmaz.
2. **Malzeme (`belgesel_malzeme.sh`)**
   - Seslendirme: ElevenLabs Ses D (voice u2ZPme1hNaHzZRbw9S82), eleven_v4, gerekirse v3'e düşer. Etiket `[captivating documentary narrator, calm and deep, building intrigue]`, stability 0.45, speed 1.0.
   - Harita zemini NASA GIBS WMS'ten alınır (BlueMarble_ShadedRelief_Bathymetry, 3 parça). NASA'nın büyük dosya adresi sunucudan erişilemiyor. Nehir ve sınır çizgileri Natural Earth 10m geojson'dan gelir (onarım betiği: `belgesel_onar.sh`).
3. **Klip seçimi (en önemli adım)**
   - Otomatik arama yanlış görüntü getirir. Örnek: "Kanuni bu kaleyi aldı" cümlesine gökdelen geldi.
   - `belgesel_aday.sh`, sahne başına birden çok Pixabay sorgusu çalıştırır ve küçük resim panoları üretir (`aday_sXX.jpg`). Yalnız belirli sahneleri aramak için `sunucu/islem/belgesel/<ad>/aday_sorgu.json` kullanılır.
   - Panolar tek tek incelenir ve sahneye uyan klipler seçilir. Modern, alakasız ya da başka şehre ait görüntü (otoyol, stadyum, gökdelen) seçilmez. Tarihî anlatıma eski yapı, kale, kalıntı ya da doğa görüntüsü gelir.
   - Seçilen kimlikler `secim.json` dosyasına yazılır. Ardından `belgesel_secim.sh` bu klipleri indirir ve `kaynaklar.json` dosyasını günceller.
4. **Altyazı zamanlaması**
   - `belgesel_anlatim.sh`, sahne seslerini 0,5 sn aralarla birleştirir. Dosya rapor dalından medya dalına kopyalanır.
   - `hizala.yml` (faster-whisper, tr) kelime zamanlarını çıkarır. Çıkan JSON, `sunucu/islem/belgesel/<ad>/whisper.json` olarak depoya konur.
   - Ekranda senaryonun metni gösterilir, zamanlar whisper'dan alınır.
   - Sunucudaki ElevenLabs anahtarının forced-alignment izni yok.
5. **Kurgu (`belgesel_kurgu.sh` + `belgesel/kurgu.py`)**
   - Çıktı 1920x1080, 30 fps.
   - Klipler 4–5 sn'lik parçalara bölünür. Kısa klipler en çok 1,6 kat yavaşlatılır. Renk ayarı uygulanır.
   - Alt bant y=H-330'da 5 sn görünür. Sağ üstte konumu kırmızı noktayla gösteren mini harita bulunur.
   - Harita sahnelerinde nehir altın çizgiyle akar, şehirler işaretlenir.
   - Altyazı alt ortada, yarı saydam bantta Inter ExtraBold 54 ile yazılır. Satırlar cümleler dengeli bölünerek oluşturulur (en çok 42 harf).
   - Filigran "ANTİK STÜDYO" sol üsttedir.
   - Müzik sesin altında sidechain ile kısılır. Anlatımın ses düzeyi -16 LUFS'tır.
   - BELLEK: sunucuda boş bellek yaklaşık 2,5 GB.
     - Altyazı ve filigran, sahne sahne ayrı basılır. Tüm videoya tek seferde basılırsa ffmpeg OOM ile ölür.
     - Sahneler en son kopyalanarak birleştirilir. Bu adımda yeniden kodlama yapılmaz.
   - Sahne önbelleği `is/` klasöründedir. `kaynaklar.json` değişirse sahneler yeniden kurulur. Harita sahneleri korunur.
   - Çıktılar: `<ad>_tr.mp4`, 720p `onizleme.mp4`, `kare0-6.jpg`, `<ad>_tr.srt`, `kaynakca.txt`.
6. **Kontrol**
   - Ön izlemeden 10 kare alınır ve altyazının, bandın ve görüntünün anlatıya uyup uymadığına bakılır.
   - Ses kontrolü (earshot, MIT, tampon testi 07.11 geçti; sunucuda `pip install` ile kurulur, depo github.com/Leonxlnx/earshot): `earshot critique <ad>_tr.mp4 --video <ad>_tr.mp4`. Yayını durduran hatalar: toplam ses −9 LUFS'tan yüksek (hedef −16), true peak 0 dBTP üstü, 1,9 sn'den uzun beklenmedik sessizlik, sonda 2 sn'den uzun ölü boşluk, sesle görüntü kesmesi uyumsuzluğu. Bunlar düzeltilmeden yayına geçilmez. "Müzik yok/mono" gibi tarz uyarıları bilgi amaçlıdır.
   - Ön izleme kullanıcıya gönderilir.
7. **Müzik**
   - Önce Openverse'te CC0 ya da CC BY ve en az 120 sn uzunluğunda müzik aranır. Bulunamazsa sunucuda kendi ambient sentezimiz yapılır (akor pedi).
   - Konuya ait kamu malı bir ezgi (ör. marş) istenirse yalnız kendi düzenlememiz kullanılır, eski kayıt kullanılmaz.
8. **Yayın (`belgesel_yayin.sh`)**
   - Kapak: konudan güçlü bir kare. Solda koyu degrade, iki satır büyük başlık (beyaz ve altın) ve alt bilgi şeridi bulunur.
   - Açıklama:
     - Kanca cümlesi ve özet.
     - Bölümler: 0:00'dan başlar, her biri en az 10 sn.
     - Kaynaklar: Pixabay yazarları, NASA ve Natural Earth, müzik.
     - Yapay zekâ ses notu.
     - Hashtag'ler.
   - Video ve kapak ck-tarayici kapsayıcısında `/is/video/` klasörüne konur. İş dosyası `/is/kuyruk/` klasörüne yazılır. Alanları: `kanal`, `kanal_adi: "Antik Stüdyo"`, `video`, `kapak`, `baslik`, `aciklama`, `gorunurluk`, `cocuk: false`, `sentetik: true`, `zaman` (ISO, +03:00).
   - Sonuç `/is/bitti` ve `/is/sonuc` klasörlerinde ekran görüntüleriyle bulunur.
   - Yayın saatleri GMT+3: belgesel ve gündem+tarih 19:00.
9. **Short**
   - Aynı malzemeden 9:16 dikey sürüm çıkarılır: kanca, en çarpıcı 3–4 sahne ve harita, 45–60 sn.

## Kodla çizilen ara sahneler (lemo-opuscar, MIT — tampon testi 07.11 geçti)
Stok görüntünün olmadığı ya da yanlış olacağı yerlerde (eski olay, harita, rota, belge) gerçek görüntünün arasına kodla çizilen sahne konur. Kaynak: github.com/lemomo-ai/lemo-opuscar.
- Uygun görünümler: `satellite-briefing` (gerçek uydu görüntüsü üzerinde ölçüm çizgileri, yörüngeden yere tek yakınlaşma; NASA görüntüsüyle uyumlu, harita sahnelerine), `transit-map` (nehir/sefer/ticaret rotası), `newsreel` ve `silent-film` (eski dönem atmosferi), `archive-lighttable` ve `kino-montage` (kamu malı arşiv belgesi/fotoğrafla kurgu), `engraving`/`woodcut` (görüntüsü olmayan tarihî an).
- Kurulum ve kullanım (sunucuda): `git clone --depth 1 https://github.com/lemomo-ai/lemo-opuscar` → `LEMO_OPUSCAR_HOME=<klasör> sh plugin/skills/lemo-opuscar/scripts/setup.sh deps`; ffmpeg 7+ gerekir. Önce görünümün `STYLE.md` dosyası okunur. Örnek filmlerin yazı tipleri depoda yoktur; CREDITS'teki Google Fonts (OFL) dosyaları indirilir (aesun `tampon/ornek/video-opuscar/font_al.sh`). Bazı görünümler (satellite-briefing, archive, kino-montage) büyük varlık indirir: `sh tools/fetch.sh ...`; sunucu belleği (~2,5 GB boş) ve disk kontrol edilir.
- Sahne 1920x1080, 30 fps üretilir ve mevcut kurgu hattına (`belgesel_kurgu.sh`) normal bir sahne klibi gibi girer; altyazı ve filigran bizim hattımızda basılır. Ekran kartı olmadığı için render yavaştır (kare başı ~1,4 sn): sahneler tek tek ve önbellekli üretilir.
- Telif: görünümler kodla çizilir, başka eser kopyalanmaz. Arşiv belgesi/fotoğraf kullanılırsa yalnız kamu malı/CC0 ve kaynakçaya yazılır. Kütüphanenin edge-tts seslendirmesi metni Microsoft'a gönderir → kullanılmaz; anlatım Ses D'dir.

## Bilinen engeller
- Sunucudan YouTube'dan video indirilemez (bot kontrolü). Bu kontrol aşılmaya çalışılmaz.
- Pexels anahtarı panelde kayıtlı değil, Pixabay kullanılır. Şu an CutkodA panelindeki Pixabay anahtarı kullanılıyor; arabas400 hesabına ayrı bir Pixabay hesabı açılması önerilir.
- Pixabay'de Viyana ve Bratislava gibi bazı şehirlerin görüntüsü az. Bu durumda başka şehrin simgesi gösterilmez; ülkeye ve döneme uygun atmosfer görüntüsü seçilir.