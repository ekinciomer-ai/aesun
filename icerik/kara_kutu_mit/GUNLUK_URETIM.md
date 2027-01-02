# Kara Kutu · "Mit mi Gerçek mi?" — Günlük Üretim (her gün 3 bölüm)

Bu dosya zamanlanmış görevin talimatıdır. Görev her gün bu klasörü kullanarak **3 yeni bölüm** üretir ve Yükleme Yöneticisi'ne **teslim + planla** yapar. Yayın onayı yalnız Ömer'dedir: `onay`, `yonlendir` ve yt_kuyruk adımları **asla** çalıştırılmaz.

Ayrıntılı kurallar: `URETIM_REHBERI.md`. Konu listesi: `KONU_HAVUZU.md`. Yapılanlar: `uretilenler.json`.

## Değişmez kurallar
- Günde EN AZ 3 video teslim edilir (Ömer, 25.11.2026). Kota yüzünden kalan bölüm aynı gün kota yenilenince (11:00) tamamlanır; ertesi güne kalan bölüm o günün 3'üne sayılmaz.
- Senaryoda söylenen yer/yol tipi sahnede birebir görünmeli ("virajlı" dendiyse viraj sahnesi: S[11]). Ömer, 25.11.2026.
- Kesinleşmiş karar (Yargıtay/Danıştay `onama`) ve sonu net (beraat / mahkûmiyet + ceza / tazminat tutarı ya da oranı). Sonu belirsiz dava kullanılmaz.
- Videoda kişi adı, plaka, şehir adı, esas/karar numarası, daire, tarih yok (bunlar yalnız teslim kartındaki `kaynaklar`da).
- Sıradan araçlar (lüks değil), yüzsüz mankenler, geniş açı. Ölüm/yaralanma anı gösterilmez: siyah ekran + yazı.
- Tek ses: Gemini `gemini-3.1-flash-tts-preview`, Charon, `model_kilit: true`. Kota dolarsa eksik parçalar ayrı iş (`KOD_B`) ile aynı modelde okutulur; başka model/ses ASLA karıştırılmaz.
- Karar metninde olmayan bilgi uydurulmaz. Güncel ceza tutarı söylenecekse `madde_oku` + web ile doğrulanır.
- Aynı mit iki kez yapılmaz (`uretilenler.json`).

## Kurulum (her oturumda bir kez)
```bash
cd <aesun>/icerik/kara_kutu_mit && npm install --silent      # three 0.170
pkill -f "http.server 8765"; (nohup python3 -m http.server 8765 >/tmp/http.log 2>&1 &)
export AESUN=<aesun klasörü>
```
Playwright `/opt/npm-tools`, Chrome `/usr/bin/google-chrome` ortamda hazırdır.

## Önce bekleyenler (06.12 eklendi)
- `bekleyen_kart/` içinde kartı olan ama `sunucu/havuz/teslim/`'de olmayan bölüm varsa önce onu bitir: sahnesi ve `bolumler_*.json` hazırdır, eksik olan genelde sestir. Sesi yeni iş koduyla (`KK_MIT_NN_B`, `_C`…; aynı Gemini/Charon, model kilitli) gönder, çıktıları `KK_MIT_NN__V*.mp3` adına kopyala, sonra `gen_gunluk.py` → test kareleri → `bitir.sh`.
- Aynı anda iki seslendirme push'u yapma: ikinci iş kuyruktaki ilk işi de yeniden okur, kotayı boşa harcar. Bir iş bitince (commit gelince) diğerini gönder.
- Render'lar bu ortamda tek tek daha güvenli (aynı anda iki Chrome "Target crashed" verebiliyor; `bitir.sh` kaldığı kareden devam eder).

## Bir bölümün adımları
1. **Konu:** `KONU_HAVUZU.md`'den yapılmamış, en ilgi çekici miti seç (aynı gün 3 farklı tür: ceza / tazminat / idare karışık olsun).
2. **Karar:** Lexara `ictihat_ara` (`hukum: onama`) → `karar_oku` ile tam metni oku. Sonuç net değilse sıradaki adaya geç.
3. **Senaryo:** 7 parça (V1 kanca · V2 olay · V3 kaza anı · V4 oylama · V5 geri sarma/3 ipucu · V6 karar+gerekçe+"Yargıtay/Danıştay onadı" · V7 ders + "Sen hangi şıkkı seçtin?"). Sayılar yazıyla. 3 şık, biri doğru.
4. **Ses:** `sunucu/tts_kuyruk/KK_MIT_NN.json` yaz, push et (tts_kuyruk iş akışı ~5 dk). Çıktı: `sunucu/tts_kuyruk/cikti/KK_MIT_NN__V1..V7.mp3`. `gunluk.txt`'de 7 parçanın da `gemini-3.1-flash-tts-preview` ile okunduğunu kontrol et.
5. **Sahne:** `scene.html`'deki hazır sahnelerden uygun olanı kullan, gerekirse yeni `upd` fonksiyonu/sahne ekle (mevcutları bozmadan):
   - `S[0]` ışıklı kavşak (gündüz) — `upd`, `upd2` (kırmızı→yeşil, sağdan sola kıran), `upd3` (yeşilde hızlı araç + kırmızıda yaya)
   - `S[1]` gece yağmur, yaya geçidi · `S[2]` köy yolu, motosiklet · `S[3]` 3 şeritli çevre yolu (ani fren)
   - `S[4]` şehir, refüjden çıkan yaya · `S[5]` şehir, ayna çarpıp kaçma · `S[6]` köy yolu, uyarısız kazı çukurları
   - `S[7]` gece karlı devlet yolu, otobüs + kar temizleme aracı · `S[8]` köy yolu, yola çıkan büyükbaş
   - Modeller: `makeCar`, `makeTruck`, `makeBus`, `makePlow`, `makeCow`, `makePed` (yüzsüz manken)
6. **Zaman çizelgesi:** `mk_tl.py` içindeki `build()` ile `tl/mit<N>_tl.json` üret (ses sürelerinden otomatik), sonra çarpma anı, ipucu, gerekçe, `hukum`, `onay`, `next` saniyelerini sese göre elle düzelt; uzun altyazıyı iki satıra böl.
7. **Bölüm fonksiyonu:** `mk_ep.py` içindeki `mk()` ile `window.renderMit<N>` üret (kanca, şıklar, gerekçe başlığı, sonuç, ders kartı, kamera, çip, siyah ekran yazısı, etiketler). Danıştay kararıysa `src='Danıştay'`, `stamp="'DANIŞTAY<br>ONADI'"`.
8. **Test kareleri:** `RF=renderMit<N> node render.mjs 540 960 30 0 0 test<N> 3,12,…` ile 10 kare çek, birleştirip **gözle bak**: araçlar görünüyor mu, kaza geniş açıdan net mi, yazılar çakışıyor mu, şerit yönü doğru mu (sağdan trafik). Sorun varsa düzelt, tekrar bak.
9. **Üret:** `./bitir.sh <N> KK_MIT_NN KK_MIT_NN_KONU` (~30–45 dk). Çıkan önizlemeden 9 kare alıp son kontrol yap.
10. **Teslim kartı:** `sunucu/havuz/teslim/<HAVUZ_KOD>.json` — önceki kartı (ör. `KK_MIT_09_HAYVAN.json`) şablon al; `kod, sira, konu, amac, baslik, aciklama (uyarı notu dahil), etiketler, kaynaklar, kaynak_dosya` güncelle.
11. Üç bölüm bitince tek işlem dosyası `sunucu/islem_havuz_kk_gunluk_<YYYYMMDD>.sh` (yalnız `teslim` + `planla`, şablon: `sunucu/islem_havuz_kk_mit89.sh`) yaz, video + kart + işlemi tek commit ile push et, `sunucu_islem.yml`'i REST ile tetikle:
   `gh api -X POST repos/ekinciomer-ai/aesun/actions/workflows/sunucu_islem.yml/dispatches -f ref=main -f 'inputs[islem]=havuz_kk_gunluk_<YYYYMMDD>'`
   Video 100 MB'ı geçmemeli (crf 24, maxrate 6M zaten sağlar).
12. **Kayıt:** `uretilenler.json`'a ekle, `KONU_HAVUZU.md`'de konuyu "yapıldı" olarak işaretle; aynı commit'te `scene.html`, `tl/`, `mk_*` değişikliklerini de kaydet (bir sonraki gün bunları kullanır).

## Sıra ve süre
- Seslendirmeyi 3 bölüm için en başta toplu gönder (kota sabah 11:00'de yenilenir).
- Render'ları sırayla çalıştır (aynı anda en fazla 2 render süreci; 4 süreç her şeyi yavaşlatır).
- Bir bölüm herhangi bir adımda düzelmiyorsa onu bırak, havuzdan başka konuyla devam et; gün sonunda kaç bölüm teslim edildiğini ve nedenini raporla.

## Gün sonu raporu (SendUserMessage ile, kısa)
- Teslim edilen bölümler: kod · başlık · tek cümle sonuç
- Atlanan konu varsa nedeni
- "Yayın için panelden onay bekliyor" hatırlatması

## Notlar
- 21.12: `bolumler_*.json`'da isteğe bağlı `v3pre` alanı: V3 başlangıcı ile çarpma arasındaki sahne saniyesi (varsayılan 2). Sahnesi uzun süren kazalarda (yaya geçişi vb.) artırılır. `camRest` içinde `T<N>._starts[2]` ile V2/V3 arasında kamera kesmesi yapılabilir.
- 21.12: Seslendirme işi "başarılı" bitip hiç mp3 üretmezse sunucu diski dolu olabilir (`sunucu_tani.yml`, bolum=1). İş dosyasını `tamam/`'dan `tts_kuyruk/`'a geri taşıyıp yeniden gönder.
- 22.12: Bu ortamda tek Chrome render süreci ~4-5 GB bellek kullanıyor; iki süreç (ya da render + test karesi) OOM ile öldürülüyor, uzun tek parça render da takılıyor. Render'ı `./render_parca.sh <N> <END>` ile 6 sn'lik parçalarla (her parça yeni tarayıcı, eksik kareden devam) yap; ses/miks `bitir.sh`'in ilk kısmıyla, mp4'ler aynı ffmpeg komutlarıyla. Render sırasında test karesi çekme.
- 24.12: `./bitir_parca.sh <N> <TTS_KOD> <HAVUZ_KOD>` = `bitir.sh` ile aynı, ama render `render_parca.sh` ile (6 sn parçalar). Yeni sahneler: S[47] gece aydınlatmasız bölünmüş yol kavşağı + orta ada (farsız araç), S[48] gündüz şehir içi cadde + ara sokak (otobüs), S[49] gündüz bölünmüş yol + yaya üst geçidi (yükseklik çarpması). Sahne kamerası denemesi: `__testCam(si,"upd",lt,[P],[L],f)`.
- 26.12: Yeni sahne varyantları: `S[0].upd11` (yaya yeşilde başlar, ortada ışık döner, araç hızlı yaklaşır; `st.pg` yaya ışığı), `S[38].upd2` (aynı kavşak sinyalizasyonsuz/levhasız köy kavşağı). `trafficLight()` artık `{g,set}` döndürür (`g.visible` ile gizlenebilir). Takip kamerası örneği: `{const z=Math.min(st.A.position.z,-8);P=...(z-16);L=...(z+16)}`. Yerel `main` dalı eski kalabiliyor: `git fetch origin main` + `git rebase origin/main` kullan (`git pull` sığ klonda çok yavaş).
- 28.12: Yeni sahne S[53] (buildS54): gündüz yoğun sis, gizli buzlanmalı tek yönlü 2 şeritli yol (yön okları), sağda kaldırım + boş arazi, 50 + okul geçidi levhası; önce beyaz otomobil kayıp takla atar, 3 kişi yardıma koşar, yolcu minibüsü kayıp savrulur (st.A, st.B, st.PD). `S[11].upd7`: virajın dış kenarı 16 m beton istinat duvarı (korkuluk yok, tek viraj levhası), sedan duvardan düşer; `st.nok` = korkuluk yok etiketi noktası; duvar dışarıdan görünür kamera: P(46,8,58) L(27,-6,22). `bolumler_*.json`'da `kararRest: true` → karar bölümünde sahne kazayı yavaş çekimde yeniden oynatmaz, son (dinlenme) hâlinde durur (gen_gunluk.py uygular).
- 29.12: Yeni sahneler (ayrı builder, mevcutlara dokunmaz): S[54] (buildS55) gündüz tek yönlü 2 şeritli cadde (+z, yön okları, GİRİLMEZ/TEK YÖN levhası) + soldan sokak; otobüs ters yönde, sokaktan sağa dönen otomobil (st.B, st.C, st.SGI). S[55] (buildS56) bulutlu gündüz ıslak 2+2 orta refüjlü yol; yaya refüjden iner, koşar, sağ şeritte motosiklet (st.P, st.MO). S[56] (buildS57) mahalle sokağı, MUHTARLIK binası, kaldırım bitiminde asfaltta park engeli zinciri, yaya (st.P, st.CH). Bellek: sayfa artık ~6,4 GB'a çıkıyor (7,8 GB sınır); yeni sahnelerde `building()` yerine malzeme önbellekli `bldC()` kullan, bina sayısını az tut. `bolumler_*.json`'da isteğe bağlı `capFix: [[eski,yeni]]` → altyazıda DISP'in yanlış çevirdiği ifadeyi düzeltir (ör. "1 kişi bu" → "Bir kişi bu").
- 02.01: Bellek: `render.mjs` artık `ONLY` ortam değişkenini `?only=` olarak geçer; `scene.html?only=59,60,61` yalnız bu sahneleri kurar, diğerleri boş taslak olur (sayfa ~6,5 GB → ~2,8 GB; iki render aynı anda güvenle çalışır, ~10 dk/bölüm). Kullanım: `ONLY=<sc> ./bitir_parca.sh ...`; `only` verilmezse eski davranış. Yeni bağımsız sahneler: S[59] (buildS60) gündüz alt geçit tünel girişi + enine atık su mazgalı, yerinden çıkmış parça (st.G, st.GP); S[60] (buildS61) gündüz dar eğimli sağa dönen virajlı köy yolu, solda uçurum + vadi, römorksuz traktör (st.T), çamurluklarda oturan 2 manken + sürücü (`_sitBot`: Xbot bacak kemikleri bükülerek oturtulur); S[61] (buildS62) gündüz kırsal yol + soldan tarla yolu, ambulans (st.A) + traktör (st.T). Yardımcılar: `_ribbon` (vRep<0 → dünya koordinatlı UV), `_gTex` (tekrarlı çim), `_asph/_conc` (doku paylaşımlı malzeme).
