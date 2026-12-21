# Antik Stüdyo günlük üretim — iş tarifi (otomatik görev bunu uygular)

Ömer'in kararı (29.11.2026): Antik Stüdyo'ya her gün otomatik **4 video**; Ömer konu verdiği günlerde **6**. Yayın yine Ömer'in onayıyla.
Bu dosya, her gün çalışan zamanlanmış görevin adım adım tarifidir. Örnek iki bölüm: `icerik/ciftbozan`, `icerik/kalpazan`, `video/ciftbozan_2d`, `video/kalpazan_eskiz`.

## Kurallar (değişmez)
- Odak dönemi (12 Aralık 2026'ya kadar): yalnız seri **Gündem + Tarih**, **Tablo Serisi**, **Tarihi Magazin**, **Spor + Tarih** (büyük maç haftası). Sonrası için Ömer'e sorulur.
- Formül: bugünün haberi/akımı → tarihteki net karşılığı → bugüne soru. Her videoda en az bir kaynaklı rakam/tarih.
- Her bilgi kaynak sayfası açılarak doğrulanır (arama özeti kaynak sayılmaz); doğrulanamayan cümle çıkarılır. Kaynaklar `icerik/<konu>/senaryo.md` tablosuna.
- Aynı konu 14 gün içinde tekrar edilmez (`sunucu/havuz/teslim/` ve `icerik/konu_kutusu.md` "Üretildi" listesine bak).
- Siyaset/soruşturma haberlerinde kişi, bakan, kurum suçlaması geçmez. 10 Kasım ve yas günlerinde mizah yok. Dört büyük kulüpte ağır yenilgi/skor vurgulanmaz.
- Gerçek fotoğraf, logo, basın görüntüsü, hazır müzik yok. Görsel kodla çizilir, müzik kodla sentezlenir.
- **Gizlilik (Ömer, 29.11.2026):** bu depo herkese açık. E-posta, hesap adı, kanal kimliği, şirket/müşteri bilgisi, tesisat numarası hiçbir dosyaya, commit mesajına ya da iş günlüğüne yazılmaz.
- Aynı görsel şablon art arda kullanılmaz: biçimler sırayla değişir — **2D vektör çizgi film** (`video/ciftbozan_2d/sahne.html` kalıbı, format 1) ve **kâğıt eskiz** (`video/kalpazan_eskiz/sahne.html` kalıbı, format 9). Eskizde renkler soluk uyarısı çıkıyor; canlı renk istendiğinde 2D tercih edilir.
- Yayın **onaysız yapılmaz**: görev videoları havuza teslim eder (onay_bekliyor), Ömer'e bildirim gönderir, onay gelince kuyruğa alır.

## Kaç video, hangi saat
- Normal gün: 4 video → 10:00, 13:00, 16:30, 19:30 (ertesi gün için üretilir).
- Konu kutusunda bekleyen konu varsa: önce onlar; toplam 6'ya kadar. Ek iki saat 07:30 ve 22:00; bu iki kartta `"toplam_sinir_istisna": "YYYY-MM-DD"` (tüm kanallar 8/gün sınırı için Ömer'in istisnası).
- Sunucu sınırı: `sunucu/islem_havuz_tr_sinir6.sh` (TR gunluk 6, iki yayın arası en az 2,5 saat).

## Adımlar (her video için)
1. **Konu:** `icerik/konu_kutusu.md` → bekleyen; yoksa bugünün TR gündemi (gazete manşetleri, gündem özetleri) ve akımlar WebSearch ile taranır. Her konu için tarihte net karşılık + kaynak (TDV İA, DergiPark, Belleten, belgeler.gov.tr gibi).
2. **Senaryo:** 90–120 kelime, ~40–50 sn. Kanca ilk cümlede; son cümle izleyiciye soru. Rakamlar yazıyla (TTS için). `icerik/<konu>/senaryo.md` (ilk kare yazısı, metin, olgu/kaynak tablosu).
3. **Ses:** `sunucu/ses_kuyruk/<KOD>_TR_SES.json` → push (ses_kuyruk.yml kendiliğinden çalışır). Ayar: voice "Umit Dogan" (`dDcfsSsiSzmphdMGCECb`), `eleven_multilingual_v2`, stability 0.5, similarity 0.85, style 0.35, speed 1.0, tek parça `short`. Çıktı: `sunucu/ses_kuyruk/cikti/<KOD>_TR_SES__short.mp3`.
4. **Hizalama:** `ses_hizala.yml` (onek `<KOD>_TR_SES`, klasor `icerik/<konu>`) → `icerik/<konu>/kelimeler/*.json`. Yazıya dökümü metinle karşılaştır; altyazı yazımlarını düzelt (akçe, özel adlar, birleşik kelimeler).
5. **Sahne sayfası:** kalıptan kopyala (`video/<konu>_2d` ya da `video/<konu>_eskiz`, fonts klasörüyle). 8–11 sahne; her sahne bir cümleye bağlı; sayaç/damga anları konuşulan kelimenin saniyesine göre ayarlanır.
6. **Kurgu:** `kurgu_tr.json` = {toplam, dil, sahneler[{ad,bas,son,etiket,b1,b2}], kelimeler, anahtar}. Sahne başları tetik kelimelerin zamanından (sıralı eşleme).
7. **Müzik:** numpy ile özgün sentez (`muzik.wav`, ~60 sn, sonda 3 sn kısılma). Her videoda farklı.
8. **Ön kontrol:** puppeteer/playwright ile 9–12 kare kontak sayfası; çakışma (damga–altyazı, yazı–çizim) düzeltilir.
9. **Render:** `video_render.yml` (dizin, kurgu_tr.json, 916, anlatim_tr.mp3, muzik.wav, ad `<KOD>_TR`, parca 8) → sunucuya `/opt/aesun/video_bekleyen/<KOD>_TR.mp4`, önizleme `video-onizleme` dalında. Ses -14/-15 LUFS kontrolü. Render öncesi `anlatim_tr.mp3` sonuna sessizlik eklenir (`ffmpeg -af apad=whole_dur=<toplam+0.1>`); yoksa video anlatımla birlikte biter ve kapanış kartı kesilir.
10. **Teslim:** `sunucu/havuz/teslim/AS_GT_<KOD>.json` (örnek: AS_GT_CIFTBOZAN.json; `ekran_yazisi: "tasarim"`, `sentetik: true`, `platformlar: ["youtube"]`, `onerilen_yayin`, açıklamada kaynaklar) + `sunucu/islem_<kod>_teslim.sh` → `sunucu_islem.yml`. Sonuç "onay_bekliyor" olmalı; engel çıkarsa düzelt.

## Gün sonu
- `icerik/konu_kutusu.md` güncellenir (üretilenler "Üretildi"ye).
- Ömer'e bildirim: üretilen videoların başlıkları, önerilen saatleri, önizleme dosyaları; "onayla" demesi istenir.
- Ömer onay verince: `sunucu/havuz/karar/<KOD>.json` ({kod, karar:"evet", not, yayin_zamani}) → `islem_havuz_onay` → çıktıdaki ===YONLENDIR=== kartlarından yalnız onaylananlar `sunucu/yt_kuyruk/<KOD>.json` olarak işlenir → yt_kuyruk.yml yükler ve planlar.
