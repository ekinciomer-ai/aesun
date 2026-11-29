# Ses ve Video Skill Kütüphanesi (Claude · Antigravity · GPT ortak)

Ömer'in bütün ses ve görüntü üretim yetenekleri burada. Her yapay zekâ aynı dosyaları kullanır; kural ve reçeteler tek yerde.
Portal: **Özel Alan → 🎙️ Ses ve Video Üretim Atölyesi** (`portal.aksarayenerji.net/ses-atolyesi/`) bu kataloğu gösterir.

## Dosyalar
- `katalog.json`: Bütün skill'ler + `icerik/VIDEO_FORMATLARI.md` formatları + biten video analizleri (otomatik üretilir, elle düzenleme).
- `<skill>/SKILL.md`: Skill'in kendisi (adımlar, reçete, araçlar, kurallar).
- `../VIDEO_FORMATLARI.md`: Format kataloğu. "Video içerik hazırla" dendiğinde önce bu formatlar gösterilir, Ömer seçer.
- `../analiz/kuyruk/<kod>.json`: Portaldan gelen video analiz istekleri. `../analiz/sonuc/<kod>.md`: biten analiz (DNA kartı).

## Nasıl kullanılır (her yapay zekâ için)
1. İstek gelince `katalog.json`'da uygun skill/formatı bul (`ad`, `aciklama`, `tetik`). Emin değilsen 2–3 seçeneği Ömer'e göster.
2. Seçilen `SKILL.md`'yi baştan sona oku ve adımları uygula. Ortak kurallar her işte geçerli:
   - Önce güvenlik: veri kaybı yok, telif/yayın yasağı riski yok (izinsiz müzik, ünlü ses klonu, telifli karakter yok).
   - Sonra kalite, sonra en düşük maliyet: ücretsiz yol varsa o seçilir.
   - Bütün iş sunucuda/bulutta; Ömer'in bilgisayarına program kurulmaz.
   - Bir videoda tek ses: anlatıcı sesi video boyunca değişmez.
3. Seslendirme: varsayılan Gemini (Charon/Puck/Kore). Kota biterse ya da başka ses gerekirse `ses-atolyesi/SKILL.md` (VoxCPM2, ücretsiz).

## Video analizi → yeni skill
1. Kuyruğu al: `icerik/analiz/AL` dosyasının içeriğini değiştirip push et (ya da her sabah kendiliğinden alınır). İstekler `icerik/analiz/kuyruk/` altına düşer.
2. Videoyu `video-dna-cikar/SKILL.md` (genel) ya da `yumurta-stili-analiz/SKILL.md` (kare kare) yöntemiyle çöz: kanca, kurgu ritmi, geçişler, görsel dil, ses, metin, metrik, bizim kanala uyarlama, ücretsiz üretim yolu.
3. Sonucu `icerik/analiz/sonuc/<kod>.md` olarak yaz (ilk satır `# Başlık`). İşlenen kuyruk dosyasını sil.
4. İstekte `skill_yap: true` ise ve yeni bir stil/yöntem çıktıysa: `icerik/skiller/<yeni-ad>/SKILL.md` yaz (ön bilgi: `name`, `description`) ve `VIDEO_FORMATLARI.md`'ye satır ekle.
   Claude ayrıca skill'i Ömer'in Claude hesabına kaydetmek için öneri kartı çıkarır.
5. Push edince `katalog.yml` kataloğu yeniler, portal sonucu gösterir, sunucuda istek "tamam" olur.

## Yeni skill eklerken
- Klasör adı küçük harf ve tire: `icerik/skiller/ornek-stil/SKILL.md`.
- Ön bilgi zorunlu:
  ```
  ---
  name: ornek-stil
  description: "Ne yapar; hangi sözlerle çağrılır ('örnek stil', 'şu tarz video')."
  ---
  ```
- Şifre, anahtar, kişisel veri yazma (depo açık).
