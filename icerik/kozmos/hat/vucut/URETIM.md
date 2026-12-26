# Vücut serisi üretim tarifi

20 gün x 2 bölüm (takvim.json, 01–40), TR + EN, 1440x2560, ~55-60 sn, 7 sahne. Tamamı ücretsiz ve kodla; ücretli/kredili araç KULLANMA.
Depo herkese açık: e-posta, hesap, kanal kimliği, şifre yazma.

## Durum
`takvim.json` tek doğru kaynak. `durum`: planli → uretimde → ses_bekliyor → render → hazir → sirada. Her adımda güncelle ve push et.
`kanal` boşsa kullanıcı kanalı onaylamamıştır: `sunucu/yt_kuyruk` kartı YAZMA; videoyu üret, Drive önizlemesini ver.

`sahip: sohbet` olan bölümleri (01-04) proje sohbeti bitirir; günlük görev onlara dokunmaz.

## Kurulum (yeni makine, ~5 dk)
- Klon: `git clone --depth 1 --filter=blob:none --no-checkout`, sonra sparse: `/icerik/kozmos/hat/vucut/`, `/sunucu/vox_kuyruk/cikti/*kozmos_vucut*`, `/sunucu/yt_kuyruk/`. Sparse dışına yazarken `git add --sparse`.
- `/home/user/v/venv` (Python 3.13): bpy numpy scipy scikit-image opencv-python-headless pillow soundfile kokoro-onnx sherpa-onnx. Kokoro modeli ve sherpa-onnx whisper-small GitHub releases'tan (`/home/user/v/tts`, `/home/user/v/asr`). Inter fontu: apt fonts-inter.

## Bir bölümün adımları
1. **Kaynak:** her iddiayı açılmış bir sayfadan doğrula (StatPearls, NHS, AAD, NIH vb.). Doğrulanmayan cümle yazılmaz. Kaynak adını `aciklama`ya koy.
2. **Metin:** `bolum/NN_ad.json`, v1..v7, sahne başına TR ve EN iki cümle grubu. Kısa, düz cümle; v1 şaşırtan gerçek, v7 pratik uyarı. EN ~45 sn, TR ~650-700 harf. Kısaltmalar okunduğu gibi (U V B), ekranda KIS sözlüğü düzeltir.
3. **Ses:** EN Kokoro am_michael, yerel (`araclar/ses_en.py NN_ad`): `$SES/NN_ad/vK_en_i.wav`. TR: `sunucu/vox_kuyruk/kozmos_vucut_NN_ad_vK_tr.json` (`cb_charon`, gruplar arası `[dur 0.6]`; örnek: `vox_kuyruk/alindi/kozmos_vucut_01_*`). 1-3 saat sürer, beklerken sahneleri kur.
4. **Sahne:** `bolum/NN_ad.py`; kit.py üstünde `vK()` → `kare(u,t)`, keyframe yok, `anc(ad,(x,y,z))` etiket çapası. Işıklar ve malzeme kit'te: `Blok` (deri kesiti), `vet`, `et`, `mat(camsi)`, `tupler`, `ALY`, `Isin`, `Film`. Zemin koyu kırmızı, doku ıslak ve damarlı.
   Hazır yardımcılar: `isi_ekle/isi_yaz` (kor gibi ısı), `Yarik`+`Dolgu` (kesik ve pıhtı), `yuz_sil`; 05'te `Kabarcik`, `sinir`; 06'da `akyuvar`, `bakteri`, `trombosit`, `dip` (yakın plan arka doku).
5. **Deneme:** `./dene.sh NN_ad CIKTI .35 4 v1:20/200 v1:199/200 ...`; her sahnenin baş, orta ve SON karesine bak (`araclar/pano.py CIKTI.jpg 640 kareler...` tek panoda birleştirir).
6. **Etiket/efekt:** JSON'a `etiket` [çapa,tr,en,u0,u1,dx,dy], `sayac`, `efekt` (vurus tik isik yirt patla kir islak), `baslik`, `aciklama`, `etiketler`, `ton`.
7. **Render:** `$SES/NN_ad/kareler.json` = sahne başına uzun olan dilin karesi (TR harf/12,5 sn + 1,31 sn; v7'ye +0,95). `araclar/kare.py NN_ad` bunu yazar. `./gonder_render.sh NN_ad` → 14 makine; dal `kozmos-vucut-cikti-NN`. Aynı anda en çok 1 koşan + 1 bekleyen gönder.
8. **TR ses denetimi:** (yenilenen cümle: iş adı `..._vKyMa_tr` / `b`, JSON'da `"yeniden":{"M":"a"}`; örnek 03) `tr_ses.py NN_ad` (puan ≤0,86 = bozuk). Bozuk cümleyi SÖZÜNÜ DEĞİŞTİREREK yeniden okut; aynı metin aynı sesi verir. 0,8 sn'den uzun ses düşüşü de bozuktur.
9. **Kurgu:** `kurgu.py NN_ad tr|en KAYNAK CIKTI 1440`. Kareler dile göre yayılır, render yenilemek gerekmez. Bitmiş dosyada: altyazı, etiket taşması, ses (whisper), süre.
10. **Teslim:** `araclar/teslim.sh VUCUT_NN_AD NN` (kopya, 540p, whisper dökümü, kare panosu). `/mnt/project-files/vucut-serisi/`; Drive klasörü "Kozmos Lab - Vücut Serisi önizleme"ye 540p faststart önizleme (<7 MB, dosya /home/user altında). Kullanıcı sohbetteki mp4'ü telefonda açamıyor, Drive bağlantısı ver.
11. **Sıra (yalnız `kanal` doluysa):** video dalı `tam/` parçaları → `orman_video.yml adim=sunucuya` → `sunucu/yt_kuyruk/<KOD>.json`. Örnek kart: proje dosyalarında `5to3-hucre/kaynak/KZEN_5TO3_06_KALP.json`. Saatler takvimdeki `tr` ve `en`. Kanal başına günde 8 yükleme.

## Kurallar
- Kan ve yara stilize; gerçek yaralanma görüntüsü, kendine zarar tarifi yok. Sağlık sonu: "doktora git / 112".
- YouTube açıklamasında yapay zekâ seslendirmesi ve kodla çizim belirtilir.
- Yarım kalan bölüm varsa önce onu bitir, sonra yenisine başla.
