# Kozmos Lab · Günlük üretim (günde 5 video, TR + EN)

Ömer 18.12.2026: "Günde 5 video yap, EN versiyonunu da aynı şekilde yap."
Her gün 5 yeni video üretilir. Her videonun Türkçesi **Kozmos Lab TR** (`KZ_TR`), İngilizcesi **Kozmos Lab** (`KZ_EN`) kanalına gider.
Yani günde 10 yükleme. Bu dosya günlük görevin iş tarifidir; harfiyen uygula.

## Değişmez kurallar
- **Ücretli araç YOK.** Higgsfield, Topview, vidIQ üretimi, ElevenLabs, ücretli görsel/video modeli kullanılmaz. Her şey kodla ve ücretsiz araçlarla.
- **Her seri kendi tarzında.** Bir serinin konusunu başka seriye taşıma. Konu tekrarı yok (aşağıdaki "yapılanlar" listeleri + `docs/yayin/yayin.json`).
- **Seslendirme şart.** Ses: Chatterbox `cb_charon` (ücretsiz, Ses Atölyesi). TR işinde `"dil":"tr"`, EN işinde `"dil":"en"`. Aynı videoda tek ses.
- **Ses yayından önce konuşma tanımayla denetlenir** (`ses_hizala.yml`, faster-whisper). Anlamsız ses, kesik kelime, tekrar varsa o cümle yeniden okutulur. Altyazı kelime zamanlarına bağlıdır.
- **Elle iş bırakma.** Yükleme dahil her şey otomatik: video sunucuya, kart `sunucu/yt_kuyruk/`'a.
- Ömer'in bilgisayarında hiçbir şey çalıştırma. Depo herkese açık: e-posta, hesap, kanal kimliği, şifre yazma.
- EN sürüm TR'nin birebir çevirisi değil, doğal İngilizce anlatımdır; bilgi ve sahne sırası aynı kalır. Sayılar seslendirme metninde yazıyla.

## Günlük dağılım (5 video)
| # | Seri | Tarz | Kaynak (bu depoda) |
|---|---|---|---|
| 1-2 | Çizim Seti · Büyük Sistemler | testit3d teknik pafta, three.js | `hat/cizim/` |
| 3 | ASCII Sistem Turu | ASCII SDF raymarch, açık tema, 1440×2560 | `hat/ascii/` |
| 4 | Devre Atölyesi | how-its-wired 3B devre dersi | `hat/devre/` |
| 5 | Aslında Nasıl Çalışır? | Blender (bpy) gerçekçi kesit, so.thats.how | `hat/nasil/` |

### Konu dağılımı (Ömer onayladı, 22.12.2026; 23.12.2026 partisinden itibaren)
Seriler, tarzlar ve günlük 5 video aynı kalır; yalnız konu türü haftanın gününe göre seçilir (İstanbul günü). "Dijital" = internet, yazılım, yapay zekâ.

| Gün | Çizim 1 | Çizim 2 | ASCII | Devre | Nasıl |
|---|---|---|---|---|---|
| Pzt | tesis | dijital | algoritma | elektrik | makine |
| Sal | tesis | dijital | mekanik | elektrik | dijital |
| Çar | tesis | dijital | mekanik | robot | makine |
| Per | tesis | dijital | mekanik | elektrik | dijital |
| Cum | tesis | dijital | algoritma | elektrik | makine |
| Cmt | tesis | dijital | mekanik | robot | dijital |
| Paz | tesis | dijital | mekanik | elektrik | makine |

Haftalık toplam 35: dijital 12 (7 Çizim, 3 Nasıl, 2 ASCII algoritma), makine/mekanik 9, tesis 7, elektrik 5, robot 2.
Hazırlığı başlamış ya da önceki videoda duyurulmuş konu önce biter; sonraki uygun günde tür dengelenir. Oyun tanıtımı, site listesi ve telefon ipucu konusu yapılmaz.
Başlangıç konuları (sırayla, rakamlar kaynaktan doğrulanır):
- Çizim, dijital: milyonlarca kişi aynı anda girince site neden çökmez (yük dağıtma); veri merkezi (güç + soğutma); denizaltı internet kablosu; videonun yakındaki sunucudan gelmesi (CDN); kartla ödemenin banka yolculuğu (08 temassız kart bölümünü tekrar etme).
- Nasıl, dijital: yapay zekâ sohbeti cümleyi nasıl kurar; tarayıcıdaki kilit simgesi ne söyler, ne söylemez (kriptografi videosu var, asal sayıları tekrar etme). Nasıl, makine: V8 motor; otomatik vites; hava yastığı.
- Devre, robot: servo motor; mesafe (park) sensörü. ASCII, algoritma: sıralama; ikili arama.
- **Hazır senaryolar (22.12):** `icerik/kozmos/gunluk/hazir/<konu>.json`, TR+EN metin, sahne/pafta planı, başlık ve kaynaklar. Çizim: `site_cokmez`, `veri_merkezi`, `denizalti_kablo`; Nasıl: `v8_motor` (makine), `yz_sohbet`; Devre: `servo_motor`; ASCII: `siralama`. Konu türü uygun günde önce bunları kullan; `NN` yerine sıradaki bölüm numarasını yaz, Çizim'de `cikti` alanını ekle. `isaret` numaraları `paftalar` planındaki etiketlerdir. Sayılar kaynaktan doğrulandı. Ses işleri 22.12'de push edildi, durum.json'da 23-26 Aralık tarihleriyle kayıtlı (`ses_bekliyor`): o günün 5'liğinden sayılır, metni yeniden gönderme. Ayrılan numaralar: Çizim 22, 24, 26 dijital (21, 23, 25 aynı günlerin tesisleri); Nasıl 09, 10; ASCII 10 (08, 09 mekanik); Devre 10 (07 sensörlü musluk, 08, 09 elektrik).
- Kanalda zaten var, yapma: navigasyonda en kısa yol, GPS, QR kod, Wi-Fi, HGS, kripto şifreleme.

DNA kartları: `hat/<seri>/dna_karti.md`. Konu listeleri: `hat/cizim/buyuk_sistemler.md`, `hat/cizim/icerik_fikirleri.md`, `hat/nasil/icerik_fikirleri.md`. Liste biterse aynı tarza uyan yeni konu bul (web araması, rakamları kaynaktan doğrula).

## İki aşamalı akış (ses kuyruğu saatler sürer)
Durum dosyası: `icerik/kozmos/gunluk/durum.json` → `{"KOD": {"seri", "konu", "asama", "tarih", "not"}}`.
Aşamalar: `senaryo` → `ses_bekliyor` → `ses_hazir` → `denetim` → `render` → `kuyrukta` (ya da `sorun`).
Her çalışmada:
1. `bash icerik/kozmos/hat/hazirla.sh` (araçlar + `/mnt/project-files/...` yolları depodaki kopyaya bağlanır).
2. **Önce bekleyenleri ilerlet:** `ses_bekliyor` olanların mp3'ü `sunucu/vox_kuyruk/cikti/` altına geldiyse denetle → render → kuyruğa koy.
3. **Sonra bugünün partisi:** bugün için durum dosyasında 5 kod yoksa 5 konu seç, TR+EN senaryo yaz, sahneyi/sayfayı kur, ses işlerini TEK commit'te push et (`ses_bekliyor`).
4. Durum dosyasını ve bu klasördeki "yapılanlar" listesini güncelle, commit + push.

## Seslendirme
- İş dosyası: `sunucu/vox_kuyruk/<ad>.json` → `{"ad","ses":"cb_charon","hiz","oto_ton":false,"dil":"tr|en","metin"}`. Push `ses_atolyesi.yml`'i başlatır. Çıktı `sunucu/vox_kuyruk/cikti/<YYYYMMDD_HHMMSS>_<ad>.mp3` (git pull ile gelir).
- Ad kalıbı: `kozmos_<seri>_<NN>_<konu>[_bKK]_<tr|en>`. Çizim Seti'nde **her blok ayrı iş** (`_b00…_b99`), diğerlerinde bölüm başına tek iş, sahneler arası `[dur 1.2]`.
- Denetim: mp3'ü `sunucu/ses_kuyruk/cikti/<ONEK>_TR_<parça>.mp3` ya da `<ONEK>_EN_<parça>.mp3` adıyla koy, `gh api -X POST repos/ekinciomer-ai/aesun/actions/workflows/ses_hizala.yml/dispatches -f ref=main -f 'inputs[onek]=<ONEK>' -f 'inputs[klasor]=<klasör>'`. `_TR_` / `_EN_` adı dili seçer. Kelime JSON'u gelince metinle karşılaştır (uyum < 0.8 ya da uydurma "Altyazı M.K." vb. = çöp ses → o cümleyi yeniden okut).
- GitHub sırası doluysa `ses_hizala` saatlerce bekleyebilir: aynı biçimde kelime zamanını yerelde `araclar/yerel_hizala.py` verir (proje dosyaları, kozmos-gunluk; omnilingual CTC modeli, ücretsiz). Metin JSON'u verilirse kelimeler metinden, zamanlar sesten gelir.
- Bilinen tuzaklar (TR): "conta" → "djonta" yaz; "ray/raya/jant" kelimelerinden kaçın; "rezistans" whisper'da "rezisten" çıkar (ses hatası değil). Chatterbox cümle sonuna anlamsız ses ekleyebilir: son kelimeden sonrasını kes.

## Seri ayrıntıları
### Çizim Seti (TR + EN)
- Sayfa: `hat/cizim/kaynak/<konu>.html` (ortak `lib/pafta.js`). 3 pafta: `kapak` + 2 kesit (biri `dark:true` gece paftası).
- EN: sayfa aynı kalır, `kaynak/ceviri/<konu>.en.json` sözlüğü (TR metin → EN). `pafta.js` `?dil=en` ile çevirir.
- Çekim: sunucu `cd hat/cizim/kaynak && setsid python3 -m http.server 8765 --bind 127.0.0.1 &`, sonra
  `SAYFA=<konu> ONEK=KZ_<AD> DIL=tr node render_dil.mjs /mnt/project-files/testit3d/kareler kapak k2 k3`
  ve `DIL=en ONEK=KZEN_<AD>` ile `/mnt/project-files/testit3d/kareler_en`. Çıkan `<ONEK>_eksik.json` boş olmalı (yalnız ölçek/FIG/sayı kalabilir).
- Metin: TR `hat/cizim/video/<konu>.json`, EN `hat/cizim/video/en/<konu>.json` (alanlar: `onek, cikti, son, bloklar[kare,sure,z,isaret,yazi,ses], kareler_dir, cikti_dir, marka`). EN `marka`: "Kozmos Lab · Drawing Set", imza "And that's how.".
- Kurgu: `python3 kurgu.py <json> --parcalar <blok mp3 klasörü>` (b00.mp3…b99.mp3 + kelime json'ları).
- Örnek: 12 tesis (GES…doğalgaz) TR+EN hazır; EN ses işleri `kozmos_cizimen_NN_<konu>_bKK_en`.
- 19.12: 13 jeotermal santral, 14 şeker fabrikası (sayfa + kareler + TR/EN metin). Sonra: 15 rafineri, 16 tuğla, 17 biyogaz, 18 lastik, 19 gübre/amonyak, 20 deniz suyu arıtma (22.12), 21 tuz fabrikası (23.12), 22 site neden çökmez (23.12), 24 veri merkezi, 26 denizaltı kablosu (23.12 öğleden sonra), 23 kahve kavurma tesisi (24.12, `kahve.html`), 25 zeytinyağı fabrikası (25.12, `zeytinyagi.html`), 27 çikolata fabrikası (26.12, `cikolata.html`), 28 videoyu yakındaki sunucudan alma (26.12, `yakin_sunucu.html`; EN 29.12), 29 atık ayrıştırma (27.12, `ayristirma.html`), 30 kartla ödemenin yolculuğu (27.12, `kart_odeme.html`; ikisi yalnız TR), 31 makarna fabrikası (28.12, `makarna.html`), 32 arama motoru (28.12, `arama_motoru.html`; ikisi yalnız TR), 33 çay fabrikası (29.12, `cay.html`), 34 site adresi/DNS (29.12, `site_adresi.html`), 35 salça fabrikası (30.12, `salca.html`), 36 doğrulama kodu (30.12, `dogrulama_kodu.html`; TR+EN), 37 içecek kutusu (31.12, `kutu.html`), 38 şifre izi (31.12, `sifre_izi.html`), 39 kurşun kalem (01.01, `kalem.html`), 40 bulanık video (01.01, `bulanik_video.html`), 41 dondurma (02.01, `dondurma.html`), 42 mesaj tikleri (02.01, `mesaj_tik.html`; sıradaki numara 43). Cam şişe 06 ve kâğıt 09 yapıldı. Dijital konular yukarıdaki dağılımda.

### ASCII Sistem Turu (TR + EN)
- `hat/ascii/<seri>/{engine,scenes_*,render_*,audio_*}.py`, ortak `hat/ascii/ortak/{dil,altyazi,duzelt}.py`.
- EN: `DIL=en` ortam değişkeni + `<seri>/ceviri_en.json` (başlıklar, HUD, etiketler). Yeni bölümde ekrana yazılan her metni `t("...")` ile sar.
- Ses → ASR → `ortak/duzelt.py vox.json ham.mp3 asr.json çıkış` → `SURELER`, `ALTYAZI` env ile render.
- Yapılan: dönme dolap, hız treni, atlıkarınca (EN ses işleri `kozmos_ascii_0N_*_en`), 19.12 salıncaklı kule (`salincak/`). Sonra: çarpışan otolar, gondol (korsan gemisi), düşme kulesi (22.12, `dusme/`), kule vinç (23.12, `vinc/`), 10 sıralama (`siralama/`, EN bitti), 09 teleferik (24.12, `teleferik/`; ses sahne başına ayrı iş). 11 su kaydırağı (26.12, `kaydirak/`), 12 yürüyen merdiven (27.12, `merdiven/`; 2B yol tablosu ile zincir), 13 ikili arama (28.12, `ikili/`; sahne oranları dile göre ayrı), 14 beton mikseri (29.12, `mikser/`), 15 açılır köprü (30.12, `kopru/`), 16 sarkaçlı saat (31.12, `saat/`), 17 boya kovası (01.01, `boya/`), 18 çöp kamyonu (02.01, `cop/`; sıradaki numara 19).
- Çöp ses aralığı: `ortak/kes.py in.mp3 in.json out.mp3 out.json a:b` aralığı hem sesten hem ASR kelimelerinden çıkarır, sonra duzelt.py.
- Tuzak: `labels(self, t)` içinde `t("...")` çeviri fonksiyonunu gölgeler (EN'de çöker). Sahnelerde `_t("...")` kullan (19.12'de dolap/tren/karusel düzeltildi).

### Devre Atölyesi (TR + EN)
- `hat/devre/<konu>.html` + `motor.js` + `stil.css`; kareler `kareler.mjs`; ses `ses_v3.py`; karışım `mix.py`.
- EN: sayfanın `<konu>_en.html` kopyası (metinler çevrilmiş), `altyazi_<konu>_en.json`, `zaman_<konu>_en.json`.
- Yeni konu karışımı: `devre_ses.py zaman_<konu>.json ses.wav çıkış.wav` (OLD zaman çizelgesi sayfadakiyle aynı olmalı).
- Yapılan: el feneri, saç kurutma (EN'leri de bitti ve yüklendi; eksik EN kalmadı, yalnız Çizim 27-32 bilerek TR), 19.12 telefon şarj aleti (metin + ses işi). Sonra: su ısıtıcısı, kablo makarası, kapı kilidi (22.12, `kapi_kilidi.html` + `kapi_ses.py`), sensörlü musluk (23.12, `sensorlu_musluk.html` + `musluk_ses.py`). 10 servo motor (`servo_motor.html` + `servo_ses.py`), 08 elektrikli araç şarj kablosu (24.12, `arac_sarj.html` + `arac_ses.py`; ses sahne başına ayrı iş), 09 prizde çocuk koruması (25.12, `priz_koruma.html` + `priz_ses.py`), 11 mikserin hız kademesi (27.12, `mikser.html` + `mikser_ses.py`), 12 fotoğraf flaşı (28.12, `flas.html` + `flas_ses.py`), 13 ekmek kızartma makinesi (29.12, `tost.html` + `tost_ses.py`), 14 park sensörü (30.12, `park.html`/`park_en.html`), 15 kapı zili (31.12, `kapi_zili.html` + `zil_ses.py`), 16 indüksiyon ocak (01.01, `induksiyon.html` + `ocak_ses.py`), 17 robot süpürge (02.01, `supurge.html`/`supurge_en.html` + `supurge_ses.py`; sıradaki numara 18). (kaçak akım ve merdiven otomatiği referans sitede var, yapma).

### Aslında Nasıl Çalışır? (TR + EN)
- Blender: `hat/nasil/<konu>/sahne.py` (bpy, Cycles CPU). Görüntüde yazı yok → **render bir kez**, iki dile aynı kareler.
- Yazı/altyazı kurguda eklenir (ASS). EN: aynı kurgu, EN ses + EN altyazı. İmza TR "İşte böyle." / EN "So that's how."
- Buhar/duman hacmi olan sahnede `sc.cycles.volume_biased = True` şart (Blender 5: kare 34 sn → 13 sn, görüntü aynı).
- Render yavaş (~3 sa): önce ses, sonra render (çekim süreleri cümlelere göre). Konteyner yeniden başlarsa `cek.py` kaldığı yerden devam eder.
- Yapılan: düdüklü tencere, yoğuşmalı kombi, termosifon (EN'leri de tamam), 19.12 termos (metin + ses işi). Sonra: 05 asansör, 06 gaz kokusu, 07 deprem izolatörü (başka sohbet), 08 temassız kart (22.12, `temassiz_kart/`), 10 yapay zekâ sohbeti (`yz_sohbet/`, sahneler bulutta: kozmos-yz-render → kozmos-yz-cikti), 09 V8 motor (23.12, `v8_motor/`), 11 otomatik vites (25.12, `otomatik_vites/`, dallar kozmos-vites-render → kozmos-vites-cikti), 12 kilit simgesi (26.12, `kilit_simgesi/`), 13 hava yastığı (27.12, `hava_yastigi/`, dallar kozmos-hava-render → kozmos-hava-cikti), 14 motoru duran helikopter (28.12, `helikopter/`, dallar kozmos-helikopter-render → kozmos-helikopter-cikti), 15 silinen dosya (29.12, `silinen_dosya/`, dallar kozmos-silinen-render → kozmos-silinen-cikti), 16 kırıcı delici (30.12, `kirici_delici/`, dallar kozmos-delici-render → kozmos-delici-cikti; `DON` = 6. sahnede "delmeden önce" cümlesinin başladığı oran), 17 ben robot değilim kutusu (31.12, `robot_degilim/`, dallar kozmos-robot-render → kozmos-robot-cikti; montaj sahneleri 4 koldan işler), 18 yangın fıskiyesi (01.01, `yangin_fiskiyesi/`, dallar kozmos-fiskiye-render → kozmos-fiskiye-cikti), 19 dokunmatik ekran (02.01, `dokunmatik/`, dal kozmos-dokunmatik-cikti; sıradaki numara 20). Blender'ı konteyner yerine bulutta çalıştır: `kozmos-v8-render` dalındaki `parca.py` + iş akışı 12 makineye böler, sonuç `kozmos-v8-cikti` dalına sahne başına mp4 düşer. Düdüklünün EN'i 22.12'de bitti (09.01 02:30); kombinin EN'i de bitti (09.01 21:30), basıncı düzeltilmiş TR kombi de kuyrukta, 31.12 19:30 (durum.json). İkisi `en_kur.py <duduklu|kombi> video` + `<bolum>/en.json` ile kurulur (cümle cümle ses, `yama` = yeniden okunan cümle, kartlar, montaj).
- Termos devam (19.12): `python3 termos/termos_ses.py tr|en` (iki okumadan iyisini seçer → /tmp/kz/termos/<dil>/ses.wav, altyazi.ass, plan.json), kareler bitince `python3 termos/termos_montaj.py tr KZ_NASIL_04_TERMOS` ve `en KZEN_NASIL_04_TERMOS`. Kareler: `KZ_KURGU=kurgu_r.json python3 cek.py $PWD/blender_shim.sh 32` (yarım kalanlar /mnt/project-files/so-thats-how/kodla_3d/termos_kareler yedeğinden kareler/ altına kopyalanır). Sıradaki: `hat/nasil/icerik_fikirleri.md` (4: doğalgaz kokusu …).

- Eski bölümlerin EN'i (20.12): ses işleri `kozmos_duduklu_en`, `kozmos_kombi_en`, `kozmos_termosifon_en` push edildi. Eski Blender kareleri yok, TR videolarda altyazı gömülü → kareler yeniden render edilir (~31 sn/kare, ornek 32). Termosifon başladı: `cd hat/nasil/termosifon && python3 cek.py $PWD/blender_shim.sh 32`; önce `/mnt/project-files/so-thats-how/kodla_3d/termosifon_kareler/` yedeğini `kareler/` altına kopyala (biten kareler atlanır). Kareler bitince montaj asansor/termos kalıbıyla (EN ses → ASR → sahne süreleri → `-framerate n/(D+0.6)` + EN ASS). Sonra düdüklü (`duduklu_sahne.py` + `kurgu_render.json`), kombi (`kombi/`).

## Yayın
1. Video ≥ 95 MB ise `split -b 95M` → `<KOD>.mp4.parcaNN` + `sha256.txt`, `tam/` klasöründe ayrı bir dala (ör. `kozmos-gunluk-YYYYMMDD`) push.
2. `gh api -X POST .../actions/workflows/orman_video.yml/dispatches -f ref=main -f 'inputs[adim]=sunucuya' -f 'inputs[planlar]=<dal>:<KOD> <dal>:<KOD2>'` → sunucuda `/opt/aesun/video_bekleyen/<KOD>.mp4`.
3. `sunucu/yt_kuyruk/<KOD>.json`: `kanal` KZ_TR / KZ_EN, `tur` Short, `kategori` 27, `seri`, `publishAt` (TR 12:30-21:30 arası boş saatler; EN 21:30/02:30 kitle saatleri), `baslik` (≤ 70 kr, #shorts), `aciklama` (kodla üretildi + seslendirme yapay zekâ sesidir beyanı), `etiketler`, `sentetik` true, `ureten` "Claude", `ust_bant_izinli` true, `muzik_lisans`, `sunucu_video`.
   Kodlar: TR `KZ_<SERI>_<NN>_<KONU>`, EN `KZEN_<SERI>_<NN>_<KONU>`.
4. Kanal günlük sınırı `islem_yt_kuyruk.sh` (`KANAL_GUNLUK`) ile; dolarsa yayın ertesi güne kayar, iş silinmez.
5. **Yüklendi ≠ yayınlanacak.** Kanal yönetimi (`yayin_yonet.yml`), `docs/yayin/analiz.json`'da DURDUR kararı alan serinin planlı videolarının planını kaldırır; video Gizli kalır, kart `tamam/`'da görünür. Her çalışmada `docs/yayin/yonetim_kaydi.json`'da Kozmos için yeni "planı kaldırıldı" kaydı ara; bulursan Ömer'e bildir. **Çizim Seti kararı (Ömer, 29.12.2026): iki dilde de sürüyor.** Seri `yayin/seri_muaf.json` ile otomatik durdurmadan muaf; gizli kalan 16 video `<KOD>_PLAN` kartlarıyla (`islem: planla`) 2-12 Ocak'a yeniden planlandı. Çizim yine TR + EN üretilir.

## Bildirim
Bitince Ömer'e en çok 5 satır: her video TR/EN başlık + yayın saati; ertelenen ve nedeni. Önizleme mp4'lerini (540p) ekle.
