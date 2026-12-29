# Nasıl Yapıldı · Makinenin İçinde — format ve üretim tarifi
Ömer 22.12.2026: "Bu formatı kaydet, böyle devam et, içerik üret ve yayınla, günde 2 video." Ücretli kredi hiç kullanılmaz.
Format: dikey 1080×1920, 24 kare/sn, 65–70 sn, 13 bölüm. Gerçekçi Blender 3D + parçalarına ayırma + kesit; üstüne kodla çizim stilleri, canlı göstergeler, kelime vurgulu altyazı. Örnek bölümler: `kriko/`, `kemer/`, `asansor/`, `pompa/`, `koltuk/`, `dikis/`, `cam/`, `sayac_su/`, `vites/`, `sabunluk/`, `kapi/`, `gaz/`, `cakmak/`, `silecek/`, `debriyaj/`, `sifreli/`, `tarti/`.

## Bölüm iskeleti (K00–K12)
0 kanca (ilk 2 saniyede olay + patlama yazısı) · 1 yanlış bilineni çürüt · 2 "içini açalım" (ASCII tarama) · 3 parça adları (mavi kopya) · 4–8 çalışma adım adım, her adım ayrı stil · 9 şaşırtan sayı ya da tarih · 10 günlük hayattaki karşılığı · 11 güvenlik uyarısı · 12 "Sırada hangi makineyi açalım? Yorumlara yaz!" (stil geçidi + Fourier soru işareti; ses hazır: `ortak_kapanis.mp3`).
**Önce günlük hayattaki hâli (Ömer, 22.12.2026):** Ömer kemer bölümünde "kemer deyince ne olduğunu anlamadım, araba içinde gösterilseydi" dedi. İlk 2 bölüm (K00–K01) nesneyi kullanıldığı yerde, kullanan kişiyle gösterir (araba içi, mutfak, şantiye…); parça ancak ondan sonra açılır. Ortada bir kez daha günlük sahneye dönülür. Örnek: `kemer_arac/` + `ek.py`. Konu adı ilk karede yazıyla da görünür.
Kurallar: her çizim stilinin bir görevi olur; kilitlenme/çarpma gibi asıl olay 3D'de ya da neonda net görünür. Sayılar kaynaktan doğrulanır, kaynağı karta yazılır. Marka, logo, gerçek kişi yüzü yok. Altyazı bandı y≈1460–1640: etiket koyma.

## Adımlar (yeni konu = `icerik/makine/<konu>/`)
1. Konu `KONULAR.md`'den. Sayıları web'den doğrula. 12 satır metin (her satır 1–2 kısa cümle, sayılar yazıyla).
2. `icerik/dugum/ses_kuyruk/NY_MAKINE_<KONU>.json` → push → `dugum_ses.yml` (iki iş ≈35–40 dk). Çıktı `icerik/dugum/ses_cikti/`; `gunluk.txt` dinleme metnini verir.
3. Spektrum resmi çıkar; Chatterbox'ın eklediği düz "uğultu" çizgilerini `kes.py` ile kes. Kapanış K12 = `ortak_kapanis.mp3`.
4. `is.json` (13 satır) + `rakam.json` (yazıyla sayı → rakam). `altyazi.py <ses>/ is.json 1.06 dur.json alt.json an.wav rakam.json`; anlatımı `anlatim.m4a` yap.
5. Sahne `<konu>.py`: `from ortak3b import *`; `ham(t)` tek girdiyle her şeyi sürer, `KAM` kamera, `ANK` etiket noktaları, `stilli(d)` çizimle kaplanan kareleri küçük render ettirir. Önce `KARELER=…` ile 15–18 kare küçük boy bak, düzelt. Olay anlarını cümle zamanına oturt (altyazi.py çıktısındaki sınırlar).
   **Yüzey (Ömer onayı, 24.12.2026; bölüm 8'den itibaren her bölümde):** başa `from yuzey import *`, bütün nesneler kurulduktan sonra, `calistir(...)`'dan hemen önce bir kez `yuzey_uygula()`. Pahlı kenar, net metal yansıması ve parçanın kendi renginde kesit yüzü verir; çizim süresi ≈%40 artar. `ekst`/`kutu` ile elle çizilen kesitte `KESIT` yerine `kesit_malz(MALZEME)` kullan. Eski bölümler (1–7) yeniden çizilirse çağrılmaz.
6. `python3 <konu>.py dur.json nokta nokta.json`; `kat.py` (hibrit + katman) ve `efekt.py`; `deneme_ust.py` ile test karelerinde etiketleri gör.
7. Commit + push; `makine_render.yml` (konu=<konu>). 20 parça, boş kuyrukta ≈1–2 saat, yoğunken 6 saate kadar.
8. `son.sh <konu> <iş> <müzik> <KOD>` → kontak sayfasına bak (her bölümden 2 kare + geçişler) → `yayin_dali.sh`.
9. Havuz kartı `sunucu/havuz/teslim/<KOD>.json`, karar `sunucu/havuz/karar/<KOD>.json` (evet + yayin_zamani) → push → `sunucu_islem.yml` islem=makine_yayin. Kalite kapısından geçmeyen yayınlanmaz.
10. İş günlüğündeki `===KARTLAR===…===SON===` arasındaki kartları `sunucu/yt_kuyruk/<KOD>.json` yap, push → `yt_kuyruk.yml` yükler ve saatine planlar. `docs/yayin/yayin.json`'da "Planlı" görmeden bitti deme.
Müzik: `ny_makine_teknik_fon.mp3` (bölüm 1–5), `ny_makine_teknik_fon_2.mp3` (bölüm 6–11), `ny_makine_teknik_fon_3.mp3` (bölüm 12'den itibaren, 75 sn) (Müzik Üret); 5–6 bölümde bir yeni müzik üret.
Yayın saatleri 13:00 ve 19:00. Depo herkese açık: e-posta, hesap/kanal kimliği, şirket bilgisi yazma.

## Araçlar
`ortak3b.py` 3B motor (malzeme, torna, ekst, boru, ışık, kamera, render) · `cizim.py` 12 stil + yumurta adam + Fourier · `ust.py` ASCII, etiket, altyazı · `miks.py` efekt + müzik + anlatım −14 LUFS · `altyazi.py` · `kes.py` · `deneme_ust.py`.
`yuzey.py` malzeme/kenar/ışık kuralları (bölüm 8+) · `sayac_su/`: kesitli gövde, mıknatıslı kavrama, dönen rakam silindirleri, mutfak seti · `vites/`: teğet hesaplı zincir yolu (baklalar dişliye oturur), küçük bisiklet ve sürücüsü, dış mekân.
`gunluk3b.py` günlük hayat eşyaları: yumurta adam (ayakta/oturan), kol, arabanın arkası (bagaj kapağı açılır), kesitli yarım boru, akış yolu, gruba bağlı ışık. Örnek: `pompa/`, `koltuk/`.
Yükleme hakkı: kanal başına günde 8 (İstanbul günü). Hak doluysa kart sırada kalır, gece yarısından sonra kendiliğinden yüklenir; yayın saati yakın olan önce gider.
Chatterbox telaffuzu: "elle" kelimesi "elli" gibi duyuluyor; sayı geçen cümlede "elde" yaz. Sesler gelmeden sahneyi geçici `dur.json` ile kurup denemek zaman kazandırır.
Kare üstü üst yazılar için `sayac_su/kat.py` ve `vites/kat.py` içindeki `damga()` yazıyı panele kendiliğinden sığdırır. Neon stili parlak metal yığınını (zincir, dişli takımı) beyaza boğar; asıl olay 3D'de kalsın. Ateş gibi ışıyan malzemede ışıma 1'in altında kalmalı, yoksa rengi solar. "vites" ve "pil" sözcükleri Chatterbox'ta yanlış duyulabiliyor; iki farklı cümle seslendirip iyisini seç.
`sabunluk/`: kesitli şişe, sıkışan yay (her karede yeniden kurulan yarım halkalar), iki bilyeli kapak, damla · `kapi/`: yatay piston-kremayer kesiti, menteşeli gerçek kapı ve iki parçalı kol, açıyı canlı gösteren üstten kapı paneli (`kapigos`), yan yana iki oda.
`r=0` ile yapılan dolu yarım `torna` parçasının normali ters çıkabilir (koyu, içi boş görünür): `bmesh` ile düzelt. Aynı düzleme (y=0) denk gelen kesitleri 0,03–0,06 birim öne al. Chatterbox "sızdıran" ve "takoz" sözcüklerinde zorlanıyor; riskli cümlenin iki farklı yazımını ilk turda gönder.
`makine_yayin` işi "ön yedek alınamadı" diye durursa yedeği atlatma, işi yeniden başlat (26.12.2026'da ikinci denemede geçti).
`gaz/`: her karede biçim değiştiren zar ve gaz hacmi (`Donel`), iki körük + sürgülü kapak + kol zinciri, ocaklı/kombili mutfak, pencere · `cakmak/`: dişli çark, kıvılcım (`kivilcim`), alev, kristalli ocak çakmağı, pasta masası, araba içi.
Bir cümle tek denemede temiz çıkmazsa iki denemenin temiz yarıları birleştirilebilir (27.12.2026: iki bölümde K09/K11 böyle yapıldı). Parlak metal suluboya ve kâğıt stilinde beyaza patlar; çizimle kaplanacak metalin rengini koyu seç. Sığ klonda `git pull --rebase` çok uzun sürebiliyor: `git fetch origin main` + `git reset --keep origin/main` kullan.
`silecek/`: krank + çubuk + sallanan kol hesabı (`bag`), camda silinip yeniden oluşan damlalar (`_boy`), yağmur, donmuş cam, tramvay · `debriyaj/`: yarım kesit ve tam dönen takım aynı işlevden (`parcalar`), eğimi değişen parmaklı yay (`Diyafram`), hidrolik pedal, araba kesiti.
Etiket anlarını elle oran yazmak yerine `kat.py` içindeki `KE(bölüm, 'kelime')` ile alt.json'dan al (`silecek/`, `debriyaj/`); sayı `rakam.json` ile rakama çevrildiyse rakamı ara. Cümlesi 3 denemede de bozuk çıkan ses için en hızlı çözüm bozuk cümleyi kesmek (28.12.2026, debriyaj K11).
`makine_yayin` günlüğünde "video indirilemedi: 503" geçici GitHub hatasıdır; işi yeniden başlat. Dönüş oku çizerken yönü kontrol et: sahnede açı saat yönünün tersine artar, ekranda (cairo) saat yönünde.
`tarti/`: S biçiminde bükülen delikli çubuk ve üstündeki teller (`Cubuk`, `esle`), canlı LCD ekran (yazı nesnesinin metni karede değişir), köprü devresi paneli (`kopru`), mutfak ve un dökme · `sifreli/`: her karede çentiği dönen yarım disk (`YarimDisk`), rakamlı halkalar, canlı şifre paneli (`sifre`), dolap, bavul-bisiklet, eski mezar.
Sahne de anları alt.json'dan alabilir: konu betiğindeki `Q(bölüm, 'kelime')` bölüm içi oranı verir; ses değişince sahne kendiliğinden yeniden oturur. Ses gelmeden önce cümle uzunluğundan geçici dur.json + alt.json üretip denemek zaman kazandırır.
Neon stili krom kilidi de beyaza boğdu; onun yerine hologram kullan (kırmızı parçalar görünür kalır). Render parçası GitHub'da takılırsa (29.12.2026: bir parça 5 saat sonra zaman aşımına uğradı) `rerun-failed-jobs` yalnız o parçayı yeniden çizer, diğerleri korunur.
