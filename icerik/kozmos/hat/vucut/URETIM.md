# Vücut serisi üretim tarifi

20 gün x 2 bölüm (takvim.json, 01–40), TR + EN, 1440x2560, ~90-105 sn, 12-13 sahne (3'ü organ sahnesi). Tamamı ücretsiz ve kodla; ücretli/kredili araç KULLANMA.
Depo herkese açık: e-posta, hesap, kanal kimliği, şifre yazma.

## Kalıp v2 (kullanıcı 26.12.2026: "daha detaylı ve akışı hızlı anlatan içerikler") — BÜTÜN bölümlerde geçerli
- **Daha çok ayrıntı:** 7 temel sahneye 2-3 ayrıntı sahnesi eklenir (v8, v9, v10; anlatım sırası JSON'daki sıradır, v7 hep sonda). Her sahne yeni bir "nasıl/neden" söyler: mekanizma, sayı, hücre ya da molekül adı. Boş cümle, tekrar yok.
- **Hızlı akış:** TR toplam ~800-900 harf, EN ~150-175 kelime. Sahne 4-8 sn. Okuma TR x1,15 (`tr_ses.py` HIZ), EN Kokoro 1,15; sahne geçişi 0,22 sn, boşluklar kısa (kurgu.py ve kare.py bunu kendisi yapar).
- **Yakın plan kesmesi:** kurgu.py son cümle grubunda kendiliğinden x1,22 yakına keser. Ayar: sahneye `"yakin": false` ya da `["çapa", 1.35, 0.5]`. Kadraj dışında önemli şey kalıyorsa kapat.
- **Ekranda bilgi:** her sahnede en az bir etiket ya da sayaç; mümkünse doğrulanmış bir sayı.
- Eski kalıpla (7 sahne) hazırlanmış ama yayınlanmamış bölüm önce bu kalıba tamamlanır. Render'ı bitmiş sahneler yeniden render edilmez; yalnız yeni sahneler `gonder_ek.sh` ile gönderilir.

## Organ sahneleri (kullanıcı 26.12.2026: "diğer organlar, beyin, kalp, ciğerler, böbrek ne yapar, ne salgılanır, geniş bakış açısıyla göster") — HER bölümde zorunlu
- Her bölüme 3 organ sahnesi girer (v10-v13; anlatımda olayın mantıklı yerine konur, v7 hep son). Beyin, kalp, akciğer, karaciğer, böbrek ve salgılanan hormonlar o olaya özgü anlatılır; ilgisi olmayan organ zorla eklenmez. Her cümle kaynaklı.
- Üç sahnede üç iş: (1) haber beyne nasıl gider, beyin ne yapar; (2) hangi bez ne salar, kalp ve akciğer ne yapar; (3) karaciğer, böbrek, bağırsak ne yapar.
- `govde.py` hazır saydam beden verir. Bölümde, kit.py satırından sonra: `exec(open(os.path.join(_d,'govde.py')).read())`, sahne `def v11(): return govde_sahne(kam,...)`. Bütün seçenekler `govde_sahne` açıklamasında; örnekler 01-04'ün v10-v13 sahneleri.
  - `kam` [(u,'tam'|'govde'|'ust'|'beyin'|'boyun'|'gogus'|'kalp'|'karin'|'karaciger'|'bobrek'(arkadan)|'bobrek_on'|'bacak'|'kol'|'el')]; `yara` yer adı; `sinyal` [('parmak',u0,u1)] yaradan beyne, ('beyin>adrenal',u0,u1) beyinden organa; `akis` [(organ,organ,renk,u0,u1,adet)] kandaki hormon; `parla` {'kalp':[(u,k)]}; `nabiz`,`nefes` (f0,f1,u0,u1); `damar` {'ten_damar'|'atar':[(u,k)]} daralma/genişleme; `ten` ısınma/solma rengi; `gizle` böbrek önden görünsün diye ('mide','bagirsak','karaciger','safra').
  - Etiket çapaları hazır: beyin hipotalamus hipofiz omurilik kalp akciger karaciger mide bagirsak bobrek adrenal paratiroid ilik el parmak kol omuz bacak diz kaval ayak gogus karin sirt yuz karotis (2'liler: bobrek2, kol2...).
  - Bu sahnelerde kamera zaten gezer: JSON'da `"yakin": false`.
- Süre 90-105 sn'ye çıkabilir; akış yine hızlı.

## Durum
`takvim.json` tek doğru kaynak. `durum`: planli → uretimde → ses_bekliyor → render → hazir → sirada. Her adımda güncelle ve push et.
`kanal` boşsa kullanıcı kanalı onaylamamıştır: `sunucu/yt_kuyruk` kartı YAZMA; videoyu üret, Drive önizlemesini ver.

`sahip: sohbet` olan bölümleri (01-04) proje sohbeti bitirir; günlük görev onlara dokunmaz.

## Kurulum (yeni makine, ~5 dk)
- Klon: `git clone --depth 1 --filter=blob:none --no-checkout`, sonra sparse: `/icerik/kozmos/hat/vucut/`, `/sunucu/vox_kuyruk/cikti/*kozmos_vucut*`, `/sunucu/yt_kuyruk/`. Sparse dışına yazarken `git add --sparse`.
- `/home/user/v/venv` (Python 3.13): bpy numpy scipy scikit-image opencv-python-headless pillow soundfile kokoro-onnx sherpa-onnx. Kokoro modeli ve sherpa-onnx whisper-small GitHub releases'tan (`/home/user/v/tts`, `/home/user/v/asr`). Inter fontu: apt fonts-inter.

## Bir bölümün adımları
1. **Kaynak:** her iddiayı açılmış bir sayfadan doğrula (StatPearls, NHS, AAD, NIH vb.). Doğrulanmayan cümle yazılmaz. Kaynak adını `aciklama`ya koy.
2. **Metin:** `bolum/NN_ad.json`, v1..v7 + v8, v9(, v10), sahne başına TR ve EN iki cümle grubu. Kısa, düz cümle; v1 şaşırtan gerçek, v7 (son sahne) pratik uyarı. TR ~800-900 harf, EN ~150-175 kelime. Kısaltmalar okunduğu gibi (U V B), ekranda KIS sözlüğü düzeltir.
3. **Ses:** EN Kokoro am_michael, yerel (`araclar/ses_en.py NN_ad`): `$SES/NN_ad/vK_en_i.wav`. TR: `sunucu/vox_kuyruk/kozmos_vucut_NN_ad_vK_tr.json` (`cb_charon`, gruplar arası `[dur 0.6]`; örnek: `vox_kuyruk/alindi/kozmos_vucut_01_*`). 1-3 saat sürer, beklerken sahneleri kur.
4. **Sahne:** `bolum/NN_ad.py`; kit.py üstünde `vK()` → `kare(u,t)`, keyframe yok, `anc(ad,(x,y,z))` etiket çapası. Işıklar ve malzeme kit'te: `Blok` (deri kesiti), `vet`, `et`, `mat(camsi)`, `tupler`, `ALY`, `Isin`, `Film`. Zemin koyu kırmızı, doku ıslak ve damarlı.
   Hazır yardımcılar: `isi_ekle/isi_yaz` (kor gibi ısı), `Yarik`+`Dolgu` (kesik ve pıhtı), `yuz_sil`; 05'te `Kabarcik`, `sinir`; 06'da `akyuvar`, `bakteri`, `trombosit`, `dip` (yakın plan arka doku).
5. **Deneme:** `./dene.sh NN_ad CIKTI .35 4 v1:20/200 v1:199/200 ...`; her sahnenin baş, orta ve SON karesine bak (`araclar/pano.py CIKTI.jpg 640 kareler...` tek panoda birleştirir).
6. **Etiket/efekt:** JSON'a `etiket` [çapa,tr,en,u0,u1,dx,dy], `sayac`, `efekt` (vurus tik isik yirt patla kir islak), `baslik`, `aciklama`, `etiketler`, `ton`.
7. **Render:** `$SES/NN_ad/kareler.json` = sahne başına uzun olan dilin karesi (TR harf/14,4 sn + 0,80 sn; son sahneye +0,95). `araclar/kare.py NN_ad` bunu yazar. `./gonder_render.sh NN_ad` → 14 makine; dal `kozmos-vucut-cikti-NN`. Aynı anda en çok 1 koşan + 1 bekleyen gönder. Birkaç bölümün tek tek sahneleri: `./gonder_ek.sh ETIKET 01_sopa:v8:240 02_gunes:v8:230 ...` → `kozmos-vucut-cikti-ek-ETIKET` dalında `01_sopa-v8.mp4` ve `etiket.json` (anahtar `01_sopa-v8`).
   Süre sınırı: 12 sahneli bölümde yavaş makine 5,5 saate sığmayabilir. `render.yml` artık 4 sa 50 dk'da durur ve kalan kareleri ikinci turda 13 makineye dağıtır. Eski düzenle iptal olan koşu: `./gonder_tamam.sh NN_ad KOŞU_NO` yalnız eksik kareleri yapar (kareler 2 gün saklanır).
8. **TR ses denetimi:** (yenilenen cümle: iş adı `..._vKyMa_tr` / `b`, JSON'da `"yeniden":{"M":"a"}`; örnek 03) `tr_ses.py NN_ad` (puan ≤0,86 = bozuk). Bozuk cümleyi SÖZÜNÜ DEĞİŞTİREREK yeniden okut; aynı metin aynı sesi verir. 0,8 sn'den uzun ses düşüşü de bozuktur. Puan temizken de gizli gürültü kalabilir: `araclar/sure.py NN_ad 13` (harf/sn düşük cümleleri parça parça dinler), `araclar/parca.py NN_ad v8_tr_0:0-2.6:3.74-5.1` (kesimi dener), kesim JSON'da `"kirp":{"0":[[0,2.6],[3.74,5.1]]}`; `araclar/ab.py` a/b okumalarını karşılaştırır.
9. **Kurgu:** `kurgu.py NN_ad tr|en KAYNAK CIKTI 1440`. Kareler dile göre yayılır, render yenilemek gerekmez. Bitmiş dosyada: altyazı, etiket taşması, ses (whisper), süre.
10. **Teslim:** `araclar/teslim.sh VUCUT_NN_AD NN` (kopya, 540p, whisper dökümü, kare panosu). `/mnt/project-files/vucut-serisi/`; Drive klasörü "Kozmos Lab - Vücut Serisi önizleme"ye 540p faststart önizleme (<7 MB, dosya /home/user altında). Kullanıcı sohbetteki mp4'ü telefonda açamıyor, Drive bağlantısı ver.
11. **Sıra (yalnız `kanal` doluysa):** video dalı `tam/` parçaları → `orman_video.yml adim=sunucuya` → `sunucu/yt_kuyruk/<KOD>.json`. Örnek kart: proje dosyalarında `5to3-hucre/kaynak/KZEN_5TO3_06_KALP.json`. Dalı ve aktarmayı `araclar/yayina.sh NN VUCUT_NN_AD` tek seferde yapar. Kartları `python3 araclar/kart.py NN` yazar (takvimde durum `hazir` olmalı, sonra `sirada` yapar); kartı video sunucuya ulaştıktan SONRA push et. Video dalı adı `kozmos-vucut-yayin-NN`, dosya adları `KZ_VUCUT_NN_AD.mp4` ve `KZEN_VUCUT_NN_AD.mp4`, parçalar 95 MB. Saatler takvimdeki `tr` ve `en`. Kanal başına günde 8 yükleme.

## Ortak parçalar
`ortak.py` (kit ve govde'den sonra yükle; 09_donma.py ve 10_kas.py örnek): `Toplu` (çok sayıda tanecik), `boru`/`tek`/`uclu` (keskin dönüşte boğulmayan boru), `akim_*` (parlayan yol), `El`, `Simsek`, `Kabarcik`, `kristal`, `DamarDar`, `renk_yaz`, `yon`. Kol modeli `Kol` ve kas demeti `cubuk`/`serit` 10_kas.py'de. Kısaltmaların ekrandaki yazımı kurgu.py `KIS` sözlüğünde (em tor → mTOR).
`Ayak` (kemikli, bağlı, kaslı saydam ayak bileği; dönme, şişlik, morluk, `boya` ile deri lekesi) ve `Bag` (tek tek kopan lifli bağ) da ortak.py'de; örnek 13_burkulma.py. `Kabarcik(sev=.5)` yarığı kök katın üstünde, üst derinin ortasında açar. 14_nasir.py'den alınabilir: `Taban` (ayakkabı içi takozu), `ayakkabi(Y)` (ayağa oturan kesit ayakkabı), `makas`/`topla` (katman kaydırma), `mikrop`, `kutu_kure` + köprü (dikensi hücreler), `ter_ayak` (beyinden organa giden emir).
Başka bölümlerden alınabilir: `11_ari.py` (`Ari`, `Igne`, `Damla`, `kab`/`kizar`, zarda gözenek), `12_curuk.py` (`Dis` kesitli ya da bütün, `Prizma`, `kup`, `zincir`; `YER['agiz']` ile ağızdan beyne sinir ve kana yol). Biçimi değişen doku (çukur) için SDF her karede yeniden örülür: `Dis.oy(k)`.

`15_darbe.py`: `Kafa` (yandan kesit baş; beyin gecikmesi, burulma, `kesik=True` renkli kesit), `Zar` (lipit zarı, delik açılır), `Noron`. `16_dovme.py`: `Mak` (içi tanecik dolu makrofaj), `dov`/`desen` (deri üstüne desen), `makine` (iğne demeti), `lenf`, `ter_dov`. `17_yilan.py`: `yilan_bas` (ağzı açık engerek), `dis`, `ymesh` (antikor), `damar_` (saydam damar), `ag_kur` (kolajen ağı), `pihti`, `leke` (biriken kan). `18_asi.py`: `mikrop` (dikenli), `Nob` (dallı nöbetçi hücre), `hucre` (T/B hücresi), `kutu_`, `topla`, `lenf` (düğüm içi hücreler), `ilik_`. `parla_mat` gücü 1'i geçerse içindeki nesneyi örter; hücre çevresinde .3-.7 kullan. Not: `dene.sh` var olan kareyi atlar, yeniden denemeden önce eski jpg'yi sil.

`19_biber.py`: `biber` (bütün biber), `Dil` (papillalı dil), `beyin_` (tek başına beyin), `Kapi` (zarda dört parçalı iyon kapısı), `kapsa` molekülü, `Kus`, termometre (v8), göz ve kirpikli göz kapağı (v7), `Tel` (ateşlenen sinir ağı). `20_beyaz.py`: `Kok` (kesit saç kökü), `Sac` (pullu, rengi değişen tel), `melanosit`, `h2o2`, `saclar` (kafada saç + sempatik sinir), `makas`. Yakın planda yüz görünsün istenirse `G.ten` CAM inputs[3] yükselt (19 v12). `parla_mat` topu nesnenin önünü kapatır: hale isteniyorsa nesnenin ARKASINA koy.
`21_vurgun.py`: `Dalgic` (saydam ya da dolu dalgıç; elbise, tüp, palet), `Deniz` (su yüzeyi, ışık huzmesi, akan toz), `soluk` (nefes kabarcığı), `kab_mat` (kabarcık malzemesi), `Cok`/`molekul` (yönlü çoklu kopya), `mesane`, `gecit` (toplardamar → kalp → akciğer kabarcıkları), `ucak`. `22_citlatma.py`: `Eklem` (kesit parmak eklemi: aralık `g`, gaz boşluğu, şişlik `sis`, kızarıklık `kir`; süngerimsi kemik yüzü `yuz_`), `Halka` (ses halkaları), `okcuk`, `karbon` (CO2), `onkol` (ön kol kasları ve kirişler), `kulak` (salyangoz ve tüylü hücreler), MR halkası (v4), kalabalık (v6). `Akis` yolları tam 160 nokta olmalı.

Ses JSON'unda `"tut":[[a,b],...]`: ham mp3'ün yalnız bu aralıkları kullanılır, cümle bölmeden önce uygulanır (örnek 17 v7).
- **ortak.py'ye taşınanlar (23'ten beri):** `koy`, `bos`, `Cok` (n kopya tek mesh, R ile döner), `don`, `Halka` (ses/dalga halkası), `LZar` (hücre zarı, `kare(t,gerilme,[(x,yarıçap)])`), `beyin_`, `Tel` (parlayan sinir yolu), `isikli`, `Noron`. Eski bölümler kendi kopyasını kullanır.
- **23_gurultu:** `KulakK` (kesitli kulak: kanal, zar, üç kemikçik, salyangoz), `Salyangoz` (renkli hücre sıralı), `Tuylu` (tüylü hücreler: eğilme, kopma, ölüm), `Cayir` (tüy tarlası), `Hoparlor`. **24_kafein:** `Mol` (adenozin/kafein molekülü), `Almac` (7 sarmallı algılayıcı), `Kupa`, `Buhar`, `Ay`, `donel` (profil döndürme).
- **25_krizi:** `Kalp` (atan kalp + ışıklanan koronerler, `lad(g)` ön damar noktası, `boya` ile solgun bölge), `Koroner` (boydan kesik damar: plak yüksekliği H, yırtık g, `kan`, `trom`, `pihti`), `hucre_kas`, `troponin`, `telefon`, `Kume` (tek sahnede iki dünya: birini gizle, ötekini göster). **26_ates:** `Termostat` (kadran, rakam dahil), `Bey` (saydam beyin + hipotalamus), `Bagla`, `yazi3` (3B rakam), `molk` (prostaglandin), `titre` (kamera titremesi), `kaslar` (titreyen kas + beyin emri), `demir` (idrar kesesi). Etiket çapa taraması: her sahneyi .05 ölçek, 1 örnekle 24 karede üret, etiket.json'dan bak (dakikalar sürer).
- **27_sigara:** `Duman`/`duman_mat` (yarı saydam duman; açık renk + op .55 koyu zeminde görünür), `Tuy` (titrek tüy tarlası, `fn` ile boru içine sarılır), `Kesit` (solunum örtüsü kesiti + `mukus`), `Hb` (koltuklu alyuvar, O2/CO yer değiştirir), petek kesecik duvar yıkımı (v5), `mesane`; sahne3.py'den alveol `a4`,`a5`
- **28_alkol:** `mol_` (alkol, asetaldehit, asetat, CO2), `Enzim` + `Hat` (ısıran enzim, molekül hattı), `kc_boya` (gövdedeki karaciğer: yağ, siroz, zehir rengi), `Yagli` (yağ damlalı hücreler), `Kadeh`, bütün gövdeyi döndürme (v7)
- **29_bogulma:** `Bogaz` (baş-boyun yandan kesiti: gırtlak yükselir, kapakçık eğilir, yüz morarır), `GirtUst` (ses telleri üstten), `Hava` (yol boyu soluk), `lokma_`, `Diy` (diyafram), `SoluKol` (akciğerden ağza hava), `eller` + `mat3` (saydam eller, eksenle yön), `vurus_` (vuruş zarfı), `bebek`, `telefon` (ahize). Kamerayı yatırmak: kare sonunda `cam.rotation_quaternion@Euler((0,0,r))`. **30_bobrektasi:** `BobK` (kesilmiş böbrek + idrar kanalı, gerilme k, idrar doluluğu), `tas` (dikenli kristal taş), `Kanal` (boydan kesik kanal, kas halkaları), `Idrar`, `mesane(G)` (kanallar + mesane, M.Y yolları), `oksalat`, `Bardak` (su dolar). İki dünyalı sahnede `Kume.bitti()` artık govde'nin `gizle` ettiği organı geri açmaz (eski bölümlerdeki `Kume` açar).
- **Yardımcı betikler:** `araclar/vox_is.py NN_ad [yeniden]` Türkçe ses işlerini yazar; `araclar/capa.sh NN_ad [v1 ...]` etiketler kadrajda mı denetler (~1 dk)
- Etiket çapası denetimi: her etiketin orta anını `dene.sh ... .2 1` ile çek, json'da x,y 0,1–0,9 içinde mi bak (saniyeler sürer).

- 41_suluk.py (takvim dışı ek bölüm, ayrı istek; takvime/kuyruğa koyma): `Parmak` (opak parmak, kesit penceresi, tırnak, dikiş, `mor`/`sis` ile morarma ve şişme), `Ic` (kemik, tel, atar/toplardamar, kılcal), `Suluk` + `tutun`/`yuzen`, `ortam` (petrol yeşili ameliyathane, örtü, bulanık ışıklar), `gazli`, cam kavanoz (v5), ağız ve üç çene (v6), hirudin/trombin (v9).

## Kurallar
- Kan ve yara stilize; gerçek yaralanma görüntüsü, kendine zarar tarifi yok. Sağlık sonu: "doktora git / 112".
- YouTube açıklamasında yapay zekâ seslendirmesi ve kodla çizim belirtilir.
- Yarım kalan bölüm varsa önce onu bitir, sonra yenisine başla.
