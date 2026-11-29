---
name: ses-atolyesi
description: "Ses ve Video Üretim Atölyesi: bütün sesler (Vox ücretsiz, Gemini, ElevenLabs) tek kütüphanede; içerik sesi (⭐) seçimi, tek kuyruktan seslendirme, klon, ses tasarımı. Her seslendirmede, 'bu sesi kullan', 'ses atölyesi', 'Charon bitti' dendiğinde."
---

# Ses Üretim Atölyesi (VoxCPM2)

Ücretsiz, anahtarsız, ticari kullanıma açık (VoxCPM2 · Apache-2.0) Türkçe seslendirme. Üretim GitHub'ın ücretsiz ayrı makinesinde yapılır; sunucuya yük binmez. Portal: **Özel Alan → 🎙️ Ses ve Video Üretim Atölyesi** (`portal.aksarayenerji.net/ses-atolyesi/`).

## Hangi ses? (her seslendirmeden önce)
1. Ömer bir ses adı söylediyse (ör. "Seyfullah'ı kullan", "benim sesim") o sesin kütüphane id'sini kullan.
2. Söylemediyse **içerik sesi**: `sunucu/vox_kuyruk/VARSAYILAN.json` → `kanallar.<KANAL_KODU>` varsa o, yoksa `genel`. Bu dosya atölyede "⭐ İçerik sesi yap" ile güncellenir.
3. Bütün sesler ve id'leri aynı dosyanın `sesler` listesinde (id · ad · motor). Motorlar: `vox` (ücretsiz, GitHub makinesi), `gemini` (ücretsiz kota, sunucu), `elevenlabs` (ücretli, sunucu).
4. **ElevenLabs ücretlidir:** Ömer o işte açıkça istemedikçe kullanma; ElevenLabs sesi içerik sesi seçiliyse bile göndermeden önce bir kez onay al.
5. Gemini kotası biterse aynı videoyu baştan bir Vox sesiyle üret (videonun ortasında ses değişmez).

## Kurallar
- **Bir videoda tek ses:** Videonun ortasında ses değiştirme. Bir videonun bütün parçaları aynı `ses` ile üretilir. Charon'la başlayan videoyu Vox'la bitirme; ya hepsini yeniden üret ya da bekle.
- Klon: yalnız Ömer'in kendi sesi ya da açık izinli ses. Ünlü/izinsiz ses klonlanmaz (telif + yayın yasağı riski).
- Metinde rakamları yazıyla yaz ("beş bin yüz otuz yedi"); kısaltmaları aç.
- `sunucu/ses_kuyruk/` ElevenLabs (ücretli) kuyruğudur; Vox işleri oraya KONMAZ, yalnız `sunucu/vox_kuyruk/`.

## Sohbetten iş (Claude / Anti / GPT)
`ekinciomer-ai/aesun` deposuna `sunucu/vox_kuyruk/<ad>.json` push et (ad: küçük harf, rakam, `_`):
```json
{"ad": "Agri Shorts", "kanal": "NY", "ses": "", "hiz": 1.15, "stil": "", "oto_ton": true,
 "metin": "Türkiye'nin çatısı neresi? [gizem] Onuncu sıradan başlıyoruz… [heyecan] Ve birinci… Ağrı Dağı!"}
```
- `ses` boş bırakılırsa kanalın (yoksa genel) içerik sesi kullanılır. `kanal` yayın havuzundaki kanal kodudur (OD, NY, KZ…).
- Push, `ses_atolyesi.yml` işini başlatır. Gemini/ElevenLabs işleri sunucuda üretilir ve aynı yerden döner. Açılış ~4 dk; sonra 1 sn ses ≈ 7–50 sn (GitHub makinesine göre değişir, klonlu seste daha yavaş). 1 dk ses için 10–50 dk ayır.
- Çıktı: `sunucu/vox_kuyruk/cikti/<YYYYMMDD_HHMMSS>_<ad>.mp3` (aynı iş portalın İşler listesinde de görünür). İş bitince depoya commit edilir: `git pull` ile al.
- Bekleme: iş durumunu `https://api.github.com/repos/ekinciomer-ai/aesun/actions/workflows/ses_atolyesi.yml/runs?per_page=1` ile izle; `sleep` zinciri yerine döngüyle bak.
- İş dosyası işlendikten sonra `sunucu/vox_kuyruk/alindi/` altına taşınır.

## Ayarlar
| Alan | Aralık | Not |
|---|---|---|
| `ses` | kütüphane id | boş = içerik sesi. Örnek id'ler: Vox `erkek_belgesel` (hız 1.15), `eb2_*` (5 erkek), `kadin_enerjik`, `erkek_gizem`, `benim_sesim_vox`; Gemini `gm_charon`, `gm_puck`, `gm_kore`; ElevenLabs `el_benim2`, `el_umit_dogan`, `el_ugur`, `el_seyfullah`, `el_dogan`… (tam liste VARSAYILAN.json) |
| `hiz` | 0.6–1.6 | Tonu bozmadan hızlandırır |
| `ara` | 0–1.5 sn | Cümle arası boşluk (varsayılan 0.25) |
| `stil` | metin | Yalnız referanssız (tasarım) seste uygulanır. Klon/hazır seste parantezli tarif sesli okunur, bu yüzden isci.py artık göndermez; Türkçe metinde `stil` boş bırak, ton etiketi kullanma |
| `cfg` | 1–3.5 | Sese bağlılık (varsayılan 2) |
| `adim` | 4–30 | Kalite (varsayılan 10) |
| `oto_ton` | true/false | `?` merak, `!` heyecan, `…` gizem |

**Ton etiketleri** (Vox ve Gemini okur; ElevenLabs'te etiketler temizlenir) (bir sonraki etikete kadar geçerli): `[heyecan] [gizem] [gerilim] [soru] [vurgu] [sakin] [komik] [mutlu] [uzgun] [ciddi] [fisilti] [hizli] [yavas] [anlatici] [normal]`. Es: `[dur 0.8]`. Boş satır paragraf nefesi bırakır.

## Ses kütüphanesi
- Portal → Ses Atölyesi → **Klon ekle** (dosya ya da tarayıcıdan kayıt, 5–20 sn, izin kutusu zorunlu) / **Ses tasarla** (cinsiyet, yaş, renk → tarif).
- Tutarlılık: her iş, sesin referans kaydından klonlanır. Tasarım sesinde ilk işte örnek üretilip kaydedilir, sonra hep o kullanılır.
- Kütüphane sunucuda: `<aesun_veri>/ses/kutuphane.json` + `referans/`. Ses kaldırılınca dosyası `referans/arsiv/`'e gider.

## Video analizi (aynı atölye)
- Portal → Video ve Skiller → "Videoyu analiz et" istekleri sunucuda birikir. Ömer "analizleri işle" deyince: `icerik/analiz/AL` dosyasını değiştirip push et → `analiz_al.yml` istekleri `icerik/analiz/kuyruk/` altına alır (her sabah da kendiliğinden).
- `video-dna-cikar` yöntemiyle analiz et, `icerik/analiz/sonuc/<kod>.md` yaz (ilk satır `# Başlık`), kuyruk dosyasını sil. Yeni stilse `icerik/skiller/<ad>/SKILL.md` + `icerik/VIDEO_FORMATLARI.md` satırı ekle ve Ömer'e skill öneri kartı çıkar. Push → `katalog.yml` kataloğu ve portalı günceller.

## Teknik
- API: `sunucu/aesun/ses.py` (`/v1/ses/durum`, `/is`, `/kutuphane`, `/dosya/<kod>.mp3`, `/ornek/<id>`). Yetki: `yonetici`, `oz_ses`, `oz_ses_y`.
- İşçi: `sunucu/ses_atolyesi/isci.py`. Sunucu tarafı: `sunucu/ses_atolyesi/sunucu_ses.sh` (tetik zamanlayıcısı dakikada bir).
- Kurulum/güncelleme: `sunucu/islem_ses_kur.sh` push → `ses_kur.yml` (ön yedek + sağlık + geri alma).
- Metinler ve klon sesler depoya ve iş günlüğüne yazılmaz (portal işleri). Sohbetten gelen işlerin mp3'ü açık depoya yazılır.
- Ayrıntı: `sunucu/ses_atolyesi/BENIOKU.md`.
