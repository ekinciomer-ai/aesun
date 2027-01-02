# Kısa Hikâyeler: günlük üretim tarifi (yeni oturum bunu baştan sona okur)
Ömer, 27.12.2026: "benzer özgün tarzda içerikler bul ve video üret, 30 seri olsun, her gün bir adet yayınlayalım." Kanal: Ömür Dediğin (OD). Bölüm NN yayını: 31 Aralık 2026 + (NN-2) gün, 10:30.

## 0. Hangi bölüm
`DURUM.md` tablosunda "Planlı" olmayan ilk bölüm. Aynı gün tek bölüm. 30 bitince seri biter: rapor ver, yeni bölüm uydurma.

## 1. Hazırlık
- Depo `/home/claude/aesun` altında olmalı. `sparse-checkout`: `video/kisa_hikayeler video/kapanmayan-hat video/kh_* icerik/aydin1899 icerik/cibali1633 sunucu/havuz/teslim sunucu/havuz/karar sunucu/yt_kuyruk sunucu/muzik_kuyruk docs/yayin` ve kökteki `sunucu/*.sh`. `sunucu/havuz/gelen` EKLEME (bütün videolar iner).
- Yumurta motorunun iki dosyası gerekir (three.js ve altyazı): `mkdir -p /home/claude/tampon && cd /home/claude/tampon && git clone --depth 1 https://github.com/kodlaciz/yumurta-stili && cd yumurta-stili/engine && npm install` (MIT).
- `/home/claude` kökünde `python3 -m http.server 8140` (motor/film.sh kendisi de açar).

## 2. Metin, ses, müzik (önceden sıraya ver)
- Metinler onaylı: `SENARYOLAR.md`. `python3 motor/metin.py NN` klasörü ve `metin_tr.json`'u yazar. Metni değiştirme; yalnız okuma hatası varsa yazımı seslendirmeye göre düzelt.
- Ses: `gh api -X POST repos/ekinciomer-ai/aesun/actions/workflows/hikaye_chatterbox.yml/dispatches -f ref=main -f "inputs[proje]=kh_NN_ad"` (gh workflow run çalışmaz). 4 okuma, sıra boşsa ~20 dk, doluyken saatler. **Her çalışmada sonraki 3 bölümün sesini ve müziğini de iste** (yoksa), böylece ertesi gün hazır olur. Aynı anda en çok 2 ses işi; başka serilerin sırasını doldurma.
- Müzik: `sunucu/muzik_kuyruk/kh_NN_ad.json` (`aciklama` = SENARYOLAR'daki muzik satırı + "slow, no drums, no vocals. instrumental", `sure` 80). Çıktı `sunucu/muzik_kuyruk/cikti/`. ~80 dk. Gecikirse önceki bölümlerden uygun bir parçayı kullan, yayını bekletme.
- `python3 motor/zaman.py kh_NN_ad` en temiz okumayı seçer; "KONTROL" yazan parçayı `ayar.json` `sec` ile değiştir. Dört okuma da bozuksa yalnız o parçayı yeniden iste. Perdeyi, hızı sonradan DEĞİŞTİRME. Ses gelmeden `--taslak` ile çizime başlanır.

## 3. Çizim (`kh_NN_ad/bolum.js`)
Örnek: `kh_02_golge/bolum.js` (önce bunu oku). `export default async M => [[başlangıç, (g,t,s)=>çiz], ...]`. Kareler 1080x1920, altyazı y=1344 (motor kendisi çizer).
- `M` içindekiler: `kisi` (kadro: anne baba babag ogul adam kadin teyze nine dede usta kiz cocuk; `kol:[{h:[x,y]},...]` el hedefi, `bacak:{}` tam boy, `boy:330` ile), stiller `DUZ` (çizgi roman) `BOYA` (suluboya) `KALEM` (ince kalem) `KESIK` (kâğıt kesik) `SIL(renk)` (siluet), `boya(g,t,s,ic)` suluboya süzgeci, `kare/balon/nokta` çizgi roman, `kt` kâğıt kesik gölgeli parça, `dal` kalemle çizilen yollar, `foto` çerçeveli resim, `halka`, `zum`, `WT(parça,kelime)` kelime anı, `S/E` parça başı/sonu.
- **Hibrit kural:** bölüm başına en az 6 ayrı stil, ardışık iki sahne aynı stilde olmaz. 14–18 sahne, ortalama 4 sn, 6 sn'yi geçen sahnede yeni bir olay başlar. Her bölümün kendi biçim fikri var (SENARYOLAR `gorsel` satırı). Bir öncekinin sahnesini kopyalama.
- Bölümün nesnesi (ayakkabı, saat, düğme...) her sahnede görünür. İlk kare tek başına merak uyandırır. Son sahne ilk sahneye bağlanır.
- Anlatılan şey anlatıldığı anda ekranda olur (`WT`). Konuşanın ağzı `ac: env(t)`.
- Ekran boş kalmasın: alt üçte bir de çizili. Tam boy kişilerde ayaklar yere basar, gövde havada bitmez. Ayak y = y + 594*s (yetişkin), y + 399*s (çocuk).

## 4. Ses karışımı
`kh_NN_ad/ses.json` (örnek kh_02), `muzik.mp3`, sonra `python3 motor/ses.py kh_NN_ad`. Hazır efektler dosyanın başında; yeni gereken efekt kodla eklenir. Yasak: vışh, din-don, tıs/hışırtı. Efektler duyulur olmalı. Hedef -14 LUFS.

## 5. Denetim (hepsi geçmeden yayın yok)
`python3 motor/cek.py kh_NN_ad t1 t2 ...` → `/tmp/k.jpg`. Her sahnenin başı, ortası, sonu ve her geçişten 0,15 sn sonrası gözle bakılır: el/kol doğru yerde · yüz ifadesi cümleyle uyumlu · kesik kafa yok · yazı çakışması yok · altyazı yüzü örtmüyor · boş alan yok · aynı kişi her sahnede aynı saç/kıyafet rengi · nesne doğru. Film: siyah kare yok, 1,2 sn'den uzun sessizlik yok, -14 ±0,5 LUFS, 1080x1920, 55–95 sn. Seste yanlış okunan kelime yok (rapor dökümü).

## 6. Film ve yayın
1. `bash motor/film.sh kh_NN_ad "/home/claude/<Başlık>.mp4"` (~6–8 dk), Ömer'e SendUserFile.
2. `kh_NN_ad/yayin.json` yaz; `python3 motor/teslim.py NN "<film>"`; yazdığı `git add -f` satırını çalıştır (`--sparse` gerekebilir), push.
3. `gh api -X POST .../workflows/sunucu_islem.yml/dispatches -f ref=main -f "inputs[islem]=havuz_od_hikaye_NN"`. Sıra dolu olabilir (30–80 dk); send_later ile bekle.
4. Günlükte `===YONLENDIR===` ile `===SON===` arasından YALNIZ kendi kartını al → `sunucu/yt_kuyruk/<KOD>.json` → push. Kapı "KİLİT/ENGEL" derse zorlama; saat çakışması ise önerdiği saati `yayin.json` `zaman` ile kullan.
5. Kart `sunucu/yt_kuyruk/tamam/` altına geçip `docs/yayin/yayin.json`'da görününce `DURUM.md` satırını "Planlı" yap.
Ömer "durdur" ya da bir düzeltme yazarsa o geçerlidir.

## 7. Kurallar
Ücretli araç yok, vidIQ yok, Ömer'in bilgisayarına bir şey kurulmaz. Depo HERKESE AÇIK: e-posta, hesap, kanal kimliği, şirket bilgisi yazma. Zorla push yok (`git pull --rebase --autostash` + yeniden dene). Başka serilere dokunma. Marka, gerçek kişi, tanınan karakter yok. ffmpeg'i arka planda `</dev/null` ile çalıştır.

## 8. Öğrenilenler
- 27.12: "Film hazır" yazan bölüm yeniden ÇİZİLMEZ: müziği gelince `muzik.mp3` + `ses.py` + `film.sh` + `teslim.py` yeter.
- 27.12: Yanlış okunan parça için `metin_ek.json` (yalnız o parçalar) + iş akışına `-f "inputs[metin]=metin_ek"`; `zaman.py` onları kendiliğinden kullanır (okuma no 5-8). Anlamı ters çeviren okumaya dikkat ("gelmesin" / "gelmesini"); olmuyorsa cümleyi SENARYOLAR'da sadeleştir. Döküm benzerliği yetmez, dökümü oku.
- 27.12: `esya.js` hazır eşyalar: saat, kadran, kolsaati, bardak, otobus, pencere, sandalye, piyano, supurge, nota. Yeni eşyayı buraya ekle. `stil.js`'i içe aktarma (kilitlenir).
- 27.12: El hedefi yüze ya da boyna çok yakınsa kol bozulur; eli yanağa koymak için `{h:[±112,-52],ka:1}`. `ses.json` `melodi` ile kodla piyano çalınır.
- 27.12: Yerel sunucu bazen kapanır ("CONNECTION_REFUSED"): `setsid nohup python3 -m http.server 8140` ile yeniden aç.
- 28.12: `esya.js`'e ayakkabi, ayakIzi (röntgen), adimla (yürüyen bacak+ayakkabı), gazete, tomar eklendi; `ses.py`'ye sap, patla. Ayakta duran kişide kol hedefi yetişkinde y≈392, çocukta y≈268 (daha kısası dirseği şişirir); üzgün kaş `uz` artı, kızgın eksi. Öndeki nesnenin üstünden geçen sağ kol için `yalnizKol:1`.

- 29.12: Dökümü 1.0 olan okumanın kelime arasında yüksek gürültü olabilir (06: P08 okuma 4, 3 sn uğultu). `zaman.py` çıktısında "süre" ötekilerden uzunsa ses dalgasına bak, temiz okumayı `sec` ile seç. `esya.js`'e boru, isik (boruda koşan ışık), petek, kasik eklendi; ince çizgide küçük kişi için `w` büyüt (s .3 → w 10).
- 29.12: `esya.js`'e tas (4 renk + dere taşı), kamyon, ev, agac, ayak eklendi; `ses.py`'ye koytas. Harita çizimi (enlem-boylam) kh_07 `s5`'te.
- 29.12: `esya.js`'e kurek, semaver, atki, lamba eklendi; `ses.py`'ye kurek. Bölüme `KD` kadro tablosu yaz (kh_08): aynı kişi her sahnede aynı kalır.
- 29.12: Hazır çizimler: çift sayfa gazete `yay`, isim listesi `sayfa`, kalem tutan el + `kolUz` (kol ekran dışına uzar) kh_09'da. Kabuk komutunda ffmpeg/python'a `</dev/null` ver, yoksa takılabilir.
- 30.12: `esya.js`'e koltuk (berber), oturak, makas, tarak, onluk, bacakOn, sise, avuc, baklava, dilim, direk; `ses.py`'ye makas, para eklendi. Yeni stil: riso baskı (`riso` + `RISO`, kh_10). Omuz-el arası 130 birimden kısaysa kol sivrilir: eli uzaklaştır ya da `ic:1`; arkadaki kişinin kolu öndekinin yüzünden geçmesin diye tam arkasına ortala.
- 30.12: Büyük depoda `git pull`/`fetch` takılabilir. Göndermek için hafif kopya: `git clone --filter=blob:none --no-checkout --single-branch --branch main <adres> yeni`, sonra yalnız gereken yollar için `sparse-checkout`. Müzik işi hata verirse kart yine de `tamam/`a taşınır: `cikti/`da mp3 var mı bak.
- 31.12: Hazır çizimler kh_11'de: ceket (`ceketOn` giyili, `aski` askıda), `dugme`, `igne`, `ipl` (yumuşak eğride iplik), `dikis` (sahne açılışında ekranı diken iğne), `ks` (kişi + giysi + kollar, giysi kolun altında kalır), `yumruk` + `kolc` (yüze yakın el, dudakta parmak), tebeşir stili `TE`. `ses.py`'ye iplik, kop, dus eklendi. Eşya sahneler arasında tutarlı kalsın: giyilen ceket aynı anda askıda durmaz.
- 31.12: Müzik motoru aynı kartta hep hata verirse tarifi sadeleştir (tek çalgı + yaylı) ve `seed` değiştir; kh_13 böyle çıktı.
- 01.01: Hazır çizimler kh_12'de: `ilm` (ilmek ilmek halı, yakınlaşır), `hali`, `kdg` (kırmızı düğüm), `dokuma` (sahneyi dokunmuş gösteren süzgeç), `TZ` (tezgâhın arkasından, çözgü ipleri arasından kişi), `araba`, `rulo`, `yumak`, `yol`/`ipYol`, `kar`. Tek kol çizerken `ks` değil `ki` + `yalnizKol` kullan (`ks` kolu siler).
- 01.01: Sunucu işlemi sıra beklerken "Connection reset / Broken pipe" ile düşerse kapı reddi değildir: aynı işlemi yeniden gönder (havuzda varsa atlar).
- 02.01: Hazır çizimler kh_13'te: `defter` (kapalı/açılan/arkadan, `ac` 0-1), `bos` (kesik çizgili çocuk yeri), `tahta` (karatahta), `gozluk` (burunda aşağı kayar), `tik`, `YK`+`ya` (on dört ak saçlı), `ks`'de `ara` (gövde ile kol arasına nesne). Yan yana duranlarda kalkan kolu herkes çizildikten sonra ayrıca çiz, yoksa komşunun arkasında kalır.
