# Ses Üretim Atölyesi (VoxCPM2)

Portal → Özel Alan → 🎙️ Ses Üretim Atölyesi (`portal.aksarayenerji.net/ses-atolyesi/`).
Model: OpenBMB VoxCPM2 (Apache-2.0, ticari kullanım serbest). Ücretsiz, anahtarsız.

## Motorlar ve içerik sesi
- Kütüphanede bütün sesler: Vox (ücretsiz, GitHub makinesinde), Gemini (Charon/Puck/Kore, sunucuda `diger_motor.py` → `islem_tts_kuyruk.sh`), ElevenLabs (ücretli, sunucuda → `islem_ses_kuyruk.sh`; voice_id'ler gizli depoda `epias-ptf/ozel/ses_kutuphane_ozel.json`).
- İçerik sesi: atölyede ⭐ → sunucu `ses/varsayilan.json` → tetik `ses_varsayilan.yml`'i başlatır → depoda `sunucu/vox_kuyruk/VARSAYILAN.json`. Ses yazılmayan işler bunu kullanır (kanal bazında da).
- Gemini/ElevenLabs işleri tetik zamanlayıcısında doğrudan sunucuda üretilir; GitHub makinesi yalnız Vox için açılır.

## Akış
1. Portal sayfası → `aesun-api` (`sunucu/aesun/ses.py`, `/v1/ses/*`) → iş dosyası sunucuda `<aesun_veri>/ses/kuyruk/`.
2. Sunucudaki `aesun-ses-tetik.timer` (dakikada bir, `/opt/aesun/ses/sunucu_ses.sh tetik`) kuyruğu görür, GitHub'da `ses_atolyesi.yml`'i başlatır.
3. İş akışı GitHub'ın ayrı makinesinde (16 GB, ekran kartsız) modeli yükler, `isci.py` ile seslendirir. Her iş bitince mp3 hemen sunucuya döner.
4. Kuyruk boşalana kadar (en çok 6 tur) devam eder. Sunucuya yük binmez.

Metinler ve klon sesler GitHub'a ve iş günlüğüne yazılmaz; yalnız sunucuda durur.

## Sohbetten iş (Claude)
`sunucu/vox_kuyruk/<ad>.json` push et:
```json
{"ad": "Agri Shorts", "ses": "erkek_belgesel", "hiz": 1.15, "metin": "Türkiye'nin çatısı neresi? [gizem] Onuncu sıradan başlıyoruz…", "stil": "", "oto_ton": true}
```
mp3: `sunucu/vox_kuyruk/cikti/<kod>.mp3` (kod: `YYYYMMDD_HHMMSS_<ad>`). İş portalın İşler listesinde de görünür.

## Ayarlar
- `hiz` 0.6–1.6 (ses tonunu bozmadan hızlandırır), `ara` cümle arası boşluk (sn), `cfg` sese bağlılık 1–3.5, `adim` kalite 4–30.
- `stil`: bütün metne anlatım tarzı (İngilizce tarif daha iyi çalışır).
- Etiketler: `[heyecan] [gizem] [gerilim] [soru] [vurgu] [sakin] [komik] [mutlu] [uzgun] [ciddi] [fisilti] [hizli] [yavas] [anlatici] [normal]`, es: `[dur 0.8]`.
  `oto_ton`: `?` soru, `!` heyecan, `…` gizem.
- Ses tutarlılığı: her ses kütüphanedeki referans kaydından klonlanır; tasarım sesinde ilk işte örnek üretilip kaydedilir, sonra hep o kullanılır.

## Kütüphane
`<aesun_veri>/ses/kutuphane.json` + `referans/`. Tohum: `erkek_belgesel` (hız 1.15), `kadin_enerjik`, `erkek_gizem`.
Klon: yalnız kendi sesi ya da açık izinli ses (portal izin kutusu zorunlu). Silinen ses `referans/arsiv/`'e taşınır.

## Kurulum / güncelleme
`sunucu/islem_ses_kur.sh` push edilince `ses_kur.yml` çalışır (ön yedek + api güncelle + sağlık + geri alma).
Hız: 1 sn ses ≈ 7–50 sn üretim (makineye göre) + ~4 dk açılış. Günlük: `/var/log/aesun-ses.log`.
