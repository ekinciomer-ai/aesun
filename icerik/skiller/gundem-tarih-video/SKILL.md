---
name: "gundem-tarih-video"
description: "Gündem + tarih hayat hikâyesi videosu (Antik Stüdyo / Ancient Studio): araştırma, metin, klon ses, uydu harita + animasyonlu illüstrasyon kurgu, Shorts, kapak, yayın metni."
---

# Gündem + Tarih Video Üretimi

Gündemdeki bir olayı, onunla bağlantılı tarihi bir kişinin hayat hikâyesiyle anlatan videolar. Kanallar: Antik Stüdyo (TR, @antikstudyo, arabas400.mrc hesabı) ve Ancient Studio (EN, @ancientstudiotv). Kullanıcı yazılımcı değil: teknik işi Claude yapar, sonucu sade Türkçe anlatır, uzun işlerde kısa ara durum mesajı verir. Her kanal kendi hesabında; hiçbir kanal/servis ekinci.omer hesabına bağlanmaz.

## Kanal düzeni ve iş bölümü
- Antik Stüdyo'da iki aktif seri: "Hayat Hikâyeleri" (bu skill; tarih Short'u her gün 19:00) ve "Tablo Yorumu" Short'ları (ünlü tablolar, her gün 20:00, dosyalar AntikStudyo_Claude\tablo\). Üçüncü seri "Tarih bugün yaşansaydı" henüz başlamadı.
- Ortak durum dosyası: `AntikStudyo_Claude\KANAL_RAPORU_VE_YAYIN_AKISI.md` (bilgisayarda) + "Antik Stüdyo Kanal Raporu" (Claude doc). Her yükleme/planlamadan sonra ikisi de güncellenir. Başka bir araçtan (Antigravity) gelen rapor önce dosyalar ve YouTube Studio ile karşılaştırılır; eskimiş satırlar düzeltilir.
- İş bölümü: Antigravity (bilgisayarda çalışır) → uzun video render, büyük dosyaları bilgisayardaki Chrome'dan yükleme, yerel arşiv. Claude → araştırma, metin, ses, görsel, karma kurgu, 10 MB altı yükleme + planlama (Chrome eklentisi), raporlar, skill. Kullanıcı → onay, şifre, son Yayınla/Planla tıklaması, kanal/hesap açma.

## Çıktılar (her bölüm, TR + EN)
- Shorts/Reels/TikTok 1080x1920, 30–60 sn — ANA FORMAT: KARMA (aşağıda)
- Kısa ana video ~3 dk, 1920x1080, 25 fps
- Uzun ana video ~8 dk (aynı yapı, daha derin)
- Kapak 1280x720
- YAYIN_METINLERI_<bölüm>.txt: başlık, açıklama, bölümler (0:00 ile başlar, en az 3), etiketler, kaynaklar, Shorts açıklamaları, yayın sırası, YZ notu

## Hikâye kuralları (zorunlu)
1. İlk 3–10 sn kanca: bugünkü gündem haberi + rakam, sonra "AMA ASIL ŞOK... X yıl önce".
2. Kişi ana konu, gündem olayı kanca. Bağlantı açıkça kurulur.
3. Uç açık kalmaz: kim gönderdi, neden oraya gitti, ne oldu, sonuç, neden öldü/idam edildi.
4. Dün/bugün kıyası rakamla (resmi kaynak, örn. ABD EIA). Vurucu kapanış ("Kapı aynı... kavga aynı!"). Shorts sonu "Tamamı kanalda"; ana video sonu tek cümle özet + "Yorumlarda yazın".
5. Yalnız doğrulanmış veri. Tartışmalı konular "kaynaklar şunu söylüyor" diye; efsaneler anılır ve çürütülür. Varsayım/teori yok.
6. Yayın öncesi her tarih ve rakam ikinci kez kontrol edilir (örnek hata: Hürmüz "1507'den beri" yanlış, doğrusu 1507 saldırı / 1515 kalıcı).
7. Şiddet gösterilmez (idam → mekân + sırtı dönük figür, ima ile).
8. Gerçek veri bölümlerinde (harita, uydu, rakam) gerçek kaynak: NASA Blue Marble, Natural Earth, OSM tarzı harita, Commons arşiv görseli. YZ görseli yalnız tarih sahnelerinde "temsili illüstrasyon" olarak ve ekranda etiketli; YZ ile sahte belge/fotoğraf yok.
9. Her görselin kaynağı ve lisansı ekranda (sağ alt).
10. YZ görsellerinde dönem hatası kontrolü (örnek: 1929 sahnesinde fes — 1925'te yasaklandı → yeniden üret).

## KARMA format (Kasım 2026'dan itibaren varsayılan, kullanıcı onaylı)
Üç bölüm, tek dikey video:
1. GÜNDEM — uydu haritası (Wascemal tarzı): NASA Blue Marble zemin (renk 1.25, kontrast 1.12), Natural Earth beyaz sınır çizgileri, ilgili ülke yarı saydam renkli dolgu; bayrak renkli yuvarlak hareketli rozetler (savaşın tarafları, etiketli), tanker/varil ikonları, nabız halkaları, kesik çizgili animasyonlu sefer rotası (rozet rota ucunda ilerler), kamera yakınlaşma/kayma, "AMA ASIL ŞOK..." için kararma. Başlık: Inter Black, siyah kontur, beyaz + KIRMIZI/SARI anahtar kelime, üstte. Sağ alt: "Uydu: NASA Blue Marble · Sınırlar: Natural Earth".
2. TARİH — animasyonlu illüstrasyon (Perde Tarih tarzı): her cümle grubuna bir sahne. Vintage poster / gouache illüstrasyon, sıcak gökyüzü, üst 1/3 başlık için boş. Hareketler: yavaş yakınlaşma/uzaklaşma (sahneden sahneye yön değişir), hafif pan, suda satır kaydırmalı dalga + ışıltı (yalnız su bandı; topçu/kara bölgesi hariç), kayan sis/bulut, uçan kuşlar (açık deniz sahneleri), top ateşi parlaması (kuşatma), vinyet, üstte koyulaşma. Başlık 3 katlı: küçük altın Cinzel 700 ("1552 · SÜVEYŞ"), büyük beyaz Alfa Slab One ("25 KADIRGA"), büyük altın Cinzel 900 ("HEDEF: HÜRMÜZ"); sırayla aşağıdan süzülerek gelir; bir sahnede başlık anlatıma göre değişebilir ("KALE TOPA TUTULDU" → "BARUT BİTTİ!" → "HİÇ GELMEDİ"). Geçiş: 0.2 sn krem beyaz flaş. Sağ alt: "Temsili illüstrasyon (yapay zekâ)". Başka hesabın logosu/amblemi kullanılmaz.
3. KAPANIŞ — tekrar uydu: bugünkü boğaz, hareket eden tankerler, "BUGÜN / PETROL" → "KAPI AYNI / KAVGA AYNI!" → kararma + "TAMAMI / KANALDA ▶".
Altyazı her bölümde: sarı, kalın, siyah konturlu BÜYÜK HARF, 3 kelimelik gruplar, y≈1480, genişliğe sığmazsa küçültülür. Türkçe büyük harf (İ/I) doğru. En altta "ANTİK STÜDYO".

### SIRADAKİ ANLATIMLARDA UYGULANACAK (kullanıcı isteği, Piri Reis'te uygulanmadı)
- Görselde duman/sis/ateş/toz/bayrak/su varsa O ÖĞE ayrıca hareketlendirilir: duman yükselir-genişler-dağılır (duman bölgesini maskele, yukarı kayan bulanık katmanlar + gürültü), ateş titrer, bayrak dalgalanır (yerel dalga kaydırma), su dalgalanır.
- Görsel üretirken bu öğelerin yerini not et; mümkünse öğeyi ayrı katman üret (arka plan + öğe, arka plan kaldırma ile) ki parallax ve hareket temiz olsun.
- Hareket kuralları (rossark-motion-skill yöntemi, MIT; tampon testi 07.11 geçti; yalnız yöntem alındı, kodu kullanılmaz):
  - Işınlanma yok: her şey ara karelerle akar (alev eğilir, bayrak dalgalanır, duman yükselir); hiçbir şey bir karede zıplamaz.
  - Küçük genlik: emin değilsen yarıya indir. Bayrak/kumaş 4–10°, duman yavaş genişler, su satır kayması birkaç piksel.
  - Eklem etrafında dönme: bayrak direk ucundan, dal kökünden, fener kancasından döner; düz kayma mekanik görünür.
  - Faz gecikmeli takip: zincirdeki her parça aynı dalgayı biraz gecikmeyle alır (bayrağın ucu gövdeden sonra ve daha çok hareket eder).
  - Sahne başına TEK ana hareket (anlatılan olay) + 2–3 sakin döngü (sis, kuş, su). Tekrarlanan öğelere (kuş, kıvılcım, yağmur) sabit tohumla ayrı faz/hız ver; her karede rastgele sayı kullanma, hepsini senkron oynatma.
  - Opaklık yalnız belirip kaybolma için (duman, kıvılcım); yarı soluklaştırma için kullanılmaz.
  - Kısa hareket en az 3–4 kare sürsün (30 fps'te 100 ms altı titrer).

## Kodla animasyon görünümleri (lemo-opuscar, MIT — tampon testi 07.11 geçti)
TARİH bölümünde YZ illüstrasyonun yanında ya da yerine, görsel üretim kredisi harcamadan, tamamen kodla çizilen film görünümleri. Kaynak: github.com/lemomo-ai/lemo-opuscar (66 görünüm, her biri STYLE.md + örnek film).
- Tarih için önerilen görünümler: `woodcut` (ağaç baskı), `engraving` (gravür), `silent-film` (sessiz film), `newsreel` (eski haber filmi), `ukiyoe` (Japon konuları), `ink-wash` (Çin konuları), `shadow-puppet` (gölge oyunu; Karagöz anlatımına uygun), `transit-map` (sefer/rota anlatımı), `satellite-briefing` (GÜNDEM uydu bölümü için ölçüm çizgili uydu görünümü). 07.11 testinde woodcut, silent-film ve engraving kareleri sorunsuz çıktı.
- Kurulum (yalnız sunucuda; kullanıcının bilgisayarına kurulmaz): `git clone --depth 1 https://github.com/lemomo-ai/lemo-opuscar` → `LEMO_OPUSCAR_HOME=<klasör> sh plugin/skills/lemo-opuscar/scripts/setup.sh deps` (Node paketleri, başsız tarayıcı, Python). ffmpeg 7+ gerekir (Ubuntu 24.04'teki 6.1 sesi kesik sanıyor) → statik ffmpeg 7 kullan.
- Örnek filmlerin yazı tipleri depoda YOK (sayfa "network error" verip durur): her örneğin CREDITS dosyasındaki Google Fonts (OFL) dosyalarını `https://raw.githubusercontent.com/google/fonts/main/ofl/<aile>/` adresinden beklenen adlarla `fonts/` klasörüne indir. Hazır betik: aesun deposunda `tampon/ornek/video-opuscar/font_al.sh`.
- Kullanım: önce seçilen görünümün `STYLE.md` dosyasını oku; sahne kodu `render(t)` işlevli bir sayfadır. Kare kontrolü: `node core/render/still.mjs <klasör> 2 8 16 --size 960x540 --out <dir>`; video: `node core/render/video.mjs <klasör> --fps 24 --workers 4 --size 1080x1920 --out <dosya>`.
- Ekran kartı yok: kare başı ~1,4 sn; 1 dk video birkaç on dakika sürebilir. Render'ı arka planda tek iş olarak çalıştır, temas sayfasıyla kontrol et.
- Bizim kurallarımız geçerli: Türkçe/İngilizce altyazı (bizim altyazı stilimiz), Ses D anlatımı (ElevenLabs), "ANTİK STÜDYO" filigranı, sağ altta kaynak notu ("Kodla üretilmiş animasyon"). Kütüphanenin Çince seslendirmesi (edge-tts) metni Microsoft'a gönderir → KULLANMA. Görünümler başka eserleri kopyalamaz; yine de başka kanalın logosu, karakteri, sahnesi taklit edilmez.
- Sıradaki aday (henüz test edilmedi): claude-animated-shorts (MIT; three.js + Remotion ile 3D dünyada 2D karakterli hikâye Short'u). Tamponda tam render testi geçmeden kullanılmaz. Deposundaki `references/` klasörü başka bir kanalın videolarından alınmış karelerdir: hiçbir yere kopyalanmaz, yüklenmez, taklit edilmez.

## Yayın öncesi ses kontrolü (earshot, MIT — tampon testi 07.11 geçti)
Her Short ve ana video yüklenmeden önce son dosyanın sesi denetlenir (sunucuda; ffmpeg + `pip install` ile kurulur, deposu github.com/Leonxlnx/earshot).
- Komut: `earshot critique <final.mp4>` (resimle senkron için `--video <final.mp4>`). Çıktıdaki "FIX FIRST" listesi okunur.
- YAYINI DURDURAN hatalar (düzeltilmeden yükleme yok): toplam ses −9 LUFS'tan yüksek (ezilir; hedef −14/−16 LUFS), true peak 0 dBTP üstü (cızırtı/patlama; limiter tavanı −1 dBTP), video içinde 1,9 sn'den uzun beklenmedik sessizlik, sonda 2 sn'den uzun ölü boşluk.
- Tarz uyarıları (bilgi): "müzik yok", "mono", "az bas" uyarıları tanıtım filmi ölçütüne göredir; anlatım Short'unda zorunlu değil, ama müzik yatağı ve 1–3 kHz netliği önerisi dikkate alınır.
- Sonuç YAYIN_METINLERI dosyasına tek satır not olarak yazılır (ör. "Ses kontrolü: −14,2 LUFS, peak −1,5, kritik hata yok").

## Ses (Ses D — onaylı)
- ElevenLabs (kullanıcının hesabı, bilgisayardaki bağlantı; bilgisayar açık olmalı). Klon `benim_denemem2` (voice_id u2ZPme1hNaHzZRbw9S82), model **eleven_v4**, stability 0.3, similarity_boost 0.85, speed 1.05, language tr (EN: en).
- Metin başına `[dramatic news announcer, punchy]`. Kısa, vurucu cümleler; "..." ile gerilim, "!" ile vurgu (örn. "Petrolün varili... 110 doları aştı!"). Eski donuk ayar (eleven_v3, `[serious, deep documentary narration]`) reddedildi.
- Uzun metin ~2500 karakterlik parçalara bölünür. TTS çıktısı OneDrive Masaüstü altına yazılabilir; speech_to_text ise yalnız C:\Users\ekinc\Desktop altını okur → hizalama GitHub akışıyla yapılır.
- Klon ses oluşturma sohbetten çalışmıyor (voice_clone hata): kullanıcı ElevenLabs sitesinde yapar. Kütüphane sesleri API'den önce sitede hesaba eklenmeli.

## Görsel üretimi (illüstrasyon)
- Topview `topview_generate_image`, model "GPT Image 2.5 Flare", resolution 1K, quality medium, aspectRatio 9:16. Önce `topview_get_mcp_free_quota` (ücretsiz havuz), bitince Topview kredisi (~0.2 kredi/görsel). Aynı anda en fazla 4 görev; fazlası "active task limit" → sırayla gönder. Sonuç `topview_query_task` ile.
- İstem kalıbı: "Vertical 9:16 vintage travel-poster style illustration, flat painterly gouache texture, <gökyüzü/ışık>, like a mid-century history book plate. Scene: <yıl, yer, olay>. Scene in lower two thirds; upper third empty sky for a title added later. Layered depth for parallax. No text, no letters, no logos, no watermark." Yazıyı modele yazdırma; başlıkları kod ekler.
- Bulut sunucusu Topview CloudFront adresine erişemez → GitHub köprüsü: `bash al.sh ad.png "URL" [ad2.png "URL2" ...]` (cutkoda/cutkoda deposunda `medya_al.yml` görseli `medya` dalına işler; sonra git clone ile alınır). Dosya adı: küçük harf, rakam, _ . -
- Görselleri temas sayfasıyla gözden geçir (su bandı oranlarını not et).

## Kelime zamanlama (sahne + altyazı senkronu)
- Ses dosyası `medya` dalına konur, `hizala.yml` akışı (faster-whisper medium, av==13.1.0) kelime zamanlarını `<ad>.json` olarak yazar → karma/kelimeler.json.
- karma.py metin kelimelerini difflib ile hizalar (Piri Reis'te 94/99), eksikleri araya oransal koyar. Sahne geçişleri tz("cümle başı") ile kelimeye bağlı. JSON yoksa silencedetect oransal yönteme düşer (kaba, sahne kayar).
- GitHub Actions günlükleri buluttan okunamaz; hatalar `::error::` ile check-runs annotations API'sinden okunur.

## Araçlar
- Kod: `C:\Users\ekinc\OneDrive\Desktop\AntikStudyo_Claude\_arac\src\arac\` (açık hali) ve `_arac\AntikStudyo_uretim_araci.zip` → bilgisayardan buluta al (device_stage_files), BENIOKU.txt (pillow, geopandas, shapely, numpy, ffmpeg). İçinde: harita/, ornek_tr/ ornek_en/ (video.py, altyazı), uzun/ (sahne.py, video_tr.py, video_en.py), shorts/, kapak/, ek.py, geo/ (Natural Earth), stil/test.py, perde/ (anim.py + Cinzel/Alfa Slab fontları), karma/ (karma.py, al.sh, medya_al.yml, hizala.yml).
- Uydu zemin: `AntikStudyo_Claude\nasa_bolge_28_66E_0_45N.jpg` (NASA Blue Marble topo-bathy C1 kırpımı, 240 px/derece, kamu malı) → stil/nasa_bolge.jpg. Başka bölge gerekirse NASA Visible Earth karosu tarayıcıda açılır, kullanıcı kaydeder (bulut ağı ve tarayıcı blob indirmesi çalışmıyor).
- Wikipedia / Wikimedia bulut tarafından erişilemiyor: yerleşik tarayıcıyla okunur (get_page_text).
- Bulut çalışma alanı geçicidir: her kod iyileştirmesinden sonra zip ve `_arac\src\arac\` güncellenip bilgisayara yazılır.
- **Her Short'un üretim dosyaları kalıcı arşivlenir** (Piri Reis'te İdam/Harita'nın kodu ve görselleri kayboldu): `<n>.<Kişi>\karma\<short_adı>\` altına `s1..sN.png`, `metin.txt`, `kelimeler.json`, `karma_<ad>.py` yazılır; zip'te de olur.
- Bilgisayara yazma sınırı 30 MB; device_commit_files stagedPath ile 400 verirse önce SendUserFile, sonra fileUuid ile yaz.
- **Büyük dosya kuralı:** Uzun video (~100 MB) bulutta render alınırsa bilgisayara yazılamaz (30 MB) ve Chrome eklentisiyle yüklenemez (10 MB). Uzun videolar bilgisayarda (Antigravity) `uzun/video_tr.py` + `<n>.<Kişi>\uzun_ses\` ile render alınır ve bilgisayardaki Chrome'dan tam kalite yüklenir. Render alınmadan "hazır" yazılmaz; rapordaki "hazır" ifadesi diskte .mp4 görülerek doğrulanır.
- Paralel render yok (aynı dosyaya yazınca bozulur); tek render arka planda, ilerleme logu; bekleme döngüsünde pgrep kullanma (kendini bulur).

## Üretim hattı — karma Short
1. Konu: bu haftanın gündemi + bağlantılı tarihi kişi; araştırma (Wikipedia + akademik kaynak + resmi veri).
2. Metin: ~45–55 sn, 25–30 kısa cümle → karma/metin.txt (etiketsiz).
3. Ses D → device_stage_files → karma/ses.mp3 → medya dalına → hizala.yml → kelimeler.json.
4. Sahne görselleri (5–7) Topview → al.sh → s1..sN.png → dönem kontrolü.
5. karma.py P listesi: (anahtar kelime, görsel, su bandı/yön/pan, [başlıklar]); uydu anahtarları ("İran,", "Petrolün", "Ama asıl", "474") ve kapanış ("Bugün o", "Kapı aynı", "Tamamı") konuya göre değiştirilir.
6. `KURU=1 python3 karma.py` → zamanları kontrol; tam render (~5 dk / 52 sn) → 14 karelik temas sayfası: yazı taşması, rozet/etiket çakışması, tanker-etiket üst üste binmesi → düzelt.
6b. Ses kontrolü: `earshot critique` → yayını durduran hata varsa düzelt ve yeniden render al (bkz. "Yayın öncesi ses kontrolü").
7. Çift çıktı: tam kalite `TR_short_<ad>_karma.mp4` (CRF 20) + 2 geçişli x264 ~9 MB `yt_TR_short_<ad>_v2.mp4`. SendUserFile + `AntikStudyo_Claude\<n>.<Kişi>\YAYINA_HAZIR\` klasörüne yaz. Üretim dosyalarını `karma\<short_adı>\` altına arşivle.

## Üretim hattı — klasik yatay video (ana video)
1. Metin (metin.txt): paragraf başına bir satır, sayılar rakamla, "II." okunuşla ("İkinci"). Kısa ~370, uzun ~1000 kelime. EN metin birebir çeviri.
2. Ses → `ffmpeg -af loudnorm=I=-16:TP=-1.5 -ar 44100` → ses.mp3. Düzeltmede yalnız ilgili paragraf ek.py ile değiştirilir.
3. Görseller: Commons kamu malı / CC BY-SA, `gorseller\KAYNAKLAR.txt`.
4. Haritalar: harita.taban(lon0,lat0,lon1,lat1), Web Mercator, deniz #aad3df, kara #f2efe9; EN için HARITA_DIL=en; taban haritalar render'dan ÖNCE bir kez.
5. Sahneler: SAHNE listesi, al.tz("cümle başı"); harita ve arşiv (Ken Burns) dönüşümlü; sol üst başlık, sağ üst kanal adı, sağ alt kaynak.
6. Altyazı ~7 kelime; render `SES=ses.mp3 python3 video.py`; Shorts için `KARE=kare_ns NOSUB=1`; libx264 CRF 20, yuv420p, aac 192k.
7. Kapak: arşiv görseli + harita ekçiği + kırmızı etiket + büyük soru cümlesi.
8. Sonraki bölümlerde ana video da karma stile (uydu + illüstrasyon) taşınabilir; kullanıcıya sor.

## Yayınlama
- YouTube Studio, Chrome eklentisiyle (arabas hesabı): file_upload yalnız /mnt/user-data/uploads altından ve ≤10 MB → `yt_*_v2.mp4` sürümünü stage et, yükle. Akış: Create → Upload videos → file input'a file_upload. Alanlar JS ile: `ytcp-uploads-dialog #textbox` (0 başlık, 1 açıklama; focus + execCommand selectAll + insertText), radyo `name`: VIDEO_MADE_FOR_KIDS_NOT_MFK, ("Show more" = #toggle-button) VIDEO_PAID_PRODUCT_PLACEMENT_NO, VIDEO_HAS_ALTERED_CONTENT_YES; #next-button x3 → Visibility → Schedule bölümünü aç → tarih kutusuna "Nov 2, 2026" yaz + Enter, saat kutusuna "7:00 PM" yaz + Enter; saat dilimi GMT+0300 olmalı. Schedule tıklaması için kullanıcı onayı gerekir. Sonra Shorts sekmesinde ytcp-video-row ile "Scheduled" doğrula.
- Büyük dosyalar (uzun video) bilgisayardaki Chrome'dan, sınırsız.
- API (panel.cutkoda.com, OAuth "Antik Stüdyo", üretimde) ile yüklemeler YouTube denetimi geçene kadar private kalır.
- Shorts erken tarihli planlanır (ana videodan önce/aynı günlerde), her gün 19:00 — kullanıcı tercihi. 20:00 tablo Short'larına ayrılmıştır.
- **Yeni sürüm kuralı:** Bir Short'un yeni sürümü yayına çıkınca aynı başlıklı eski sürüm Özel'e alınır (silinmez; kalıcı silme kullanıcının kararı). Yayın günü sonrası için zamanlanmış hatırlatma kurulur.

## Platform kuralları
- YouTube: "altered or synthetic content" = EVET (klon ses + YZ illüstrasyon). Açıklamaya klon ses ve temsili YZ illüstrasyon notu.
- Özgün metin + araştırma + kurgu şart (inauthentic/tekrarlayan içerik kuralı).
- Instagram/TikTok: YZ etiketi açık. Shorts/Reels en fazla 3 dk.

## Klasör düzeni
`AntikStudyo_Claude\<n>.<Kişi>\YAYINA_HAZIR\` → videolar (tam kalite + yt_*), kapaklar, YAYIN_METINLERI; `<n>.<Kişi>\karma\<short_adı>\` → üretim arşivi; `<n>.<Kişi>\uzun_ses\`; `gorseller\`; `ses_denemeleri\`; `tablo\`; araç: `_arac\`; durum: `KANAL_RAPORU_VE_YAYIN_AKISI.md`.

## Eksik/öğrenilen bilgiler
Yeni bir kısıt ya da çözüm öğrenildiğinde bu skill'e eklenmesini öner.