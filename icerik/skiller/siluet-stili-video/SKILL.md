---
name: "siluet-stili-video"
description: "Silüet çöp adam 'Ya … olsaydı?' (What If) filmi: ölçülmüş stil, bant, renk, kamera, geçiş, ses, hook kalıbı, motor komutları. 'silüet stili', 'siluet', 'what if videosu', 'çöp adam film' dendiğinde."
---

# Silüet stili: "Ya … olsaydı?" filmi

Siyah silüet çöp adamlar + sıcak kenar ışığı, düz boyalı setler, güçlü alan derinliği, kapanıp açılan sinema bandı, parlayan başlık kartı. Görüntü three.js + Canvas 2D ile kodla kurulur, kare kare yakalanır. Yapay zekâ video modeli yok, kredi yok.

## Kaynak ve kurallar

- Depo: GitHub `kodlaciz/siluet-stili` (MIT, Kodla Çiz, Kasım 2026). Bağımlılık yalnız `three` 0.170 + `puppeteer-core` (yerel Chrome kullanır). Dışarı veri gönderen kod yok (26.11.2026 incelendi). Yıldız sayısı yeni depo olduğu için düşük.
- Önce sunucuda **tampon/** klasöründe denenir (`git clone --depth 1`), kontak sayfası tutarsa sisteme alınır. Ömer'in bilgisayarına hiçbir şey kurulmaz.
- Referans kanal yalnız ölçüm içindir: karesi, sesi, başlığı birebir kopyalanmaz, adı videoda geçmez. Hikâye, karakter, ses bizim (telif / yayın yasağı riskine karşı).
- Depo içi: `SKILL.md` (motor, kurallar), `STIL_KITABI.md` (ölçülmüş sayılar), `analiz/` (görüntü, script, kanal-konu-başlık, yorum, taklitçi raporları + `veri/` JSON), `engine/` (render.mjs, src/post.js, bars.js, stick.js, layer.js, camera.js, audio/mix.py), `stories/uykusuz/` (örnek 40 sn hook), `ornek/uykusuz.mp4`.
- Bu skill, kardeşi `yumurta-stili-analiz` ile aynı yöntemi izler (aynı yazar, aynı motor ailesi). Kare kare ölçüm betikleri (olc.py, ozet2.py, ses.py) oradan kullanılır.

## VIDEO_FORMATLARI kataloğu kaydı

| Alan | Değer |
|---|---|
| Kod / ad | SİLÜET — "Ya … olsaydı?" silüet filmi |
| En-boy | 16:9, 1920×1080, 24 fps (uzun video). Shorts için 9:16 uyarlaması aşağıda |
| Süre | Hook 35–50 sn; tam film 6–9 dk (referans ortancası 8:34) |
| Üretim | Kodla (three.js + Canvas 2D + puppeteer + ffmpeg), sunucuda, ücretsiz |
| Ses | Gemini TTS (AI Studio, ücretsiz) ya da edge-tts; müzik/efekt numpy sentezi |
| Uygun kanal | Yeni "Ya Sen…" kanalı (TR/EN/ES); Kozmos Lab (bilim What-If); Ömür Dediğin ("Ya 1975'te doğsaydın") |
| Skill | siluet-stili-video |

## 1. Kare

- **Sinema bandı her karede:** açık 62 px (görüntü ~2:1), dar 128 px (~2,35:1). Görüntü büyümez; bant üstüne kayar.
- **Alan derinliği:** karenin yalnız %28–38'i keskin. Karakter net; arka plan ve kameraya yakın ön plan (dal, direk, saksı) bulanık.
- **Vinyet güçlü:** köşeler merkezin ~%30'u parlaklıkta.
- **Siyahlar kaldırılmış:** en koyu %5 = luma 0,04–0,06. Görüntüde saf siyah yok (silüet dahil).
- **Hafif hareketli film greni.**
- **Dış çekim düzeni:** göz hizası, cepheye karşıdan; dikey çizgiler dik. Üç bina yan yana, ortadaki alçak, üstünde gökyüzü bandı (ay/güneş/başlık buraya). Işıklı pencerelerde insanlar, zeminde sıcak ışıklı dükkân, önde katman katman çit-bank-lamba-ağaç.

## 2. Renk ve ışık

- Sakin renk: ortanca kroma 7–12, en parlak renkler 17–30.
- **Sıcak ışık, soğuk set:** pencere, lamba, güneş turuncu-krem; duvar ve gök mor-mavi-gri. Sıcak pay %2–22, mor pay en fazla %36.
- Parlama (bloom): güneş, lamba, başlık yazısı çevresinde geniş hale.
- **Dar bantta soğuk renk:** sıcak pay ~0'a iner, ~%25 mor, ~%33 mavi, görüntü ~%10 koyulaşır. Silüetler siyah kalır. HUD ve yazılar da aynı dönüşüme girer (`tightColor(hex, look.tight)`). Matris `bars.js` içinde `TIGHT_GRADE`.
- Gece tonu: mor duvara mor gece tonu verme (kare %59 mor oldu). Griye yakın gece tonu + duvarda sıcak ışık havuzu.
- Tonu sete ver, karaktere verme; karakterin kendi açık tonu olsun yoksa kenar ışığı ölür.

## 3. Karakter (`engine/src/stick.js`)

- Büyük siyah kafa, ince siyah boyun, çubuk bacak + ayakkabı, boy ~4–5 kafa.
- Tek renk kapüşonlu: ince siyah dış çizgi, dar gövde, kalın tüp kollar, manşet + başparmaklı siyah el. Kapüşon ensede sarkar, yakada iki beyaz bağcık. Şapka seçenekleri: bere, kep, aşçı şapkası; önlük.
- **Kenar ışığı:** silüetin ışığa doğru kaydırılmış krem-turuncu kopyası.
- **Yüz yalnız beyaz işaret:** smile, grin, happy, smug, tired, yawn, surprised, o. Şaşkınlık = yuvarlak göz + "O" ağız.
- **Eşya eli belirler:** kolu açıyla oynatma; eşyanın yerini ver, `armTo` çözsün. Hazır pozlar `props.js`: `mugPose`, `readPose`, `guitarPose`, `carryPose`.
- **Yudum:** 0,5 sn kalkış, 0,5 sn dudakta (kupa eğilir, göz kapalı), 0,5 sn iniş.
- Oturma: sandalye oturanın birkaç cm arkasında (`CHAIR.seat`, `CHAIR.hip`).
- Figüranlar da tam Stick olur ve her birinin küçük bir işi olur (çay içen, telefona bakan, perde çeken). Boyalı büst kullanma.
- Seri karakter: tekrar eden kapüşon renkleri (ör. kırmızı/mavi) evren kurar; yorumlarda devam isteği getiriyor.

## 4. Kamera (`engine/src/camera.js`)

- Zamanın %23–45'i sabit, %29–54'ü yavaş itme (~%1,2/sn fov), %15–25'i geri çekilme.
- Anahtar kare: `{t, pos, look, fov, move:'glide'|'cut', dur, push, drift}`; süzülme smootherstep.
- `kick(t, amp)`: çarpma sarsıntısı, 8 karede söner (ör. kitap kulesi yıkılması).
- Kameraya dalışta netlik her karede karaktere göre hesaplanır, aralık daralır.
- Kameraya yakın ön plan nesnesi kamera uzayında sabit ofsetle konur.
- Her kamerayı setin kenarına karşı kontrol et (zemin kartının sonu, siluet arkasında kalan güneş).

## 5. Kurgu ve geçişler

- Hook'ta 10 sn'de 2,4–4,8 kesme/geçiş (40–50 sn'de 12–20). Her 2–3 sn'de bir.
- Geçiş türleri: **sert kesme**, **beyaz flaş** (`look.flash`, ör. 0,55'e 0,35 sn rampa ya da 0,08 sn Gauss tepe), **glitch**, **pencereye dalış** (kamera ışıklı pencereye girer + flaş → iç mekân), **kararma** (`look.fade`, son 0,5 sn).
- Yakın ve geniş sırayla: eşya yakın planı (fincan, telefon, saat, kitap yığını) geniş setlerin arasına girer.
- Ağır çekim + şok dalgası halkaları dar bant anlarında (gözle).

### Dar bant (stilin imzası, `engine/src/bars.js`)

- **Ne zaman:** yalnız kahramanın gücü iş başındayken ("Sen hariç.", gücün yakın planları). Tanık, sayı ve başlık planlarında bant açık.
- **Nasıl:** kapanma 4 kare (2–10), açılma 5 kare (3–6), smoothstep. 28 kapanmanın 18'i kesmeyle birlikte; gerisi plan içinde vurgulu kelimede.
- **Süre:** bir kapanış 0,6–34 sn (ortanca 0,8–4,2). Hook'ta toplam %0–22.
- `TIGHT = [[t0, t1], …]` → `tightAt(t, spans)` = `look.tight`; `barCues(spans)` ses ipuçlarını üretir (`dar`, `ac`).
- HUD bantla birlikte iner: `dy = (BARS.tight - BARS.rest) * look.tight`. Her dar planın bir karesini kontrol et.

## 6. Ekran yazıları

- **HUD:** kronometre, "0.025 s" gibi parlayan turuncu sayılar.
- **Başlık kartı:** iki satır; üst küçük krem, alt büyük turuncu, ikisi de parlıyor; gökyüzü bandında.
- **Bilgi kartı:** koyu lacivert zemin, hız çizgileri, küçük figürlerden grafik (ör. 80 figür = 80 yıl, 27'si uyuyor, sayaç). Etiketler figür sıralarının dışında.
- Yazı tipi (sunucu Linux): Türkçe harfli kalın yazı tipi kur (ör. Montserrat Black + Barlow; `ğ ş ı İ` kontrolü). Windows'taki Segoe UI Black / Bahnschrift sunucuda yok; `story.js` içinde değiştir.

## 7. Ses (`engine/audio/mix.py`, tamamen numpy)

- **Seslendirme:** sakin, alçak, sıcak gece anlatıcısı; ~2 kelime/sn, cümle 6–7 kelime, hook'un üçte biri sözsüz. Her satır ayrı dosya `voice/satir/L01.wav…`; baştaki boşluk 0,08 sn, sondaki 0,25 sn'ye kırpılır. Gemini TTS stil notu: "natural conversational pace" ("unhurried" yazınca satır sığmadı).
- **Anlatıcı + konuşan karakterler:** ilk 50 sn'de en az bir konuşan karakter. Espriyi karakter yapar.
- **Müzik:** yumuşak sinematik pad + çan/piyano; iş montajında hızlanan arpej; sayı kartında alçak drone + nabız, vuruştan önce sessizlik; başlıkta sıcak kabarma. Fiziksel şakada müzik durur.
- **Efekt ipuçları:** `whoosh` `whoosh2` `cut` `hit` `boom` `sting` `shimmer` `crash` `door` `pop` `klik` `tick` `ticks` `strum` `yawn` `room` `kana`; bant için `dar` (alçak kabarma, ses +5–7,5 dB, <150 Hz) ve `ac` (hafif hava).
- Başlıkta "boom", anlatım dönerken "sting".
- **Düzey:** -15 LUFS, tepe -1,5 dBTP.
- Miks adımını boru (`| tail`) ile zincirleme; başarısız miks eski sesle render ettirir. Dosya saatini kontrol et.

## 8. Senaryo kalıbı

**Hook (35–50 sn), 4 adım:**
1. **Güç iş başında** — ilk cümle bir sahne, ikinci şahıs ("Gece üçü kırk yedi. Bütün şehir uyuyor. Sen hariç.")
2. **Tanık şaşırıyor** — konuşan karakter + fiziksel şaka (kitap kulesi yıkılır).
3. **Sayı karşılaştırması** — ekranda da ("80 yılın 27'si uykuda. Senin için? Sıfır.").
4. **Başlık sorusu** — "Peki ya …?" + başlık kartı.
5. Geçiş: "Bak, olay şöyle."

**Gövde:** Kural (gücün sınırı, bilim itirazını önceden kapatır) → gündelik anlar (düşen telefon, kuyruk, "itin" kapısı — en çok yorum alan) → bedel (güç lanete döner) → büyük ahlaki seçim.
**Son:** devam bölümüne gizem kancası (siyah araba) ya da izleyiciye soru ("Sen hangisini seçerdin? Yorumlara yaz.").
**Açıklama:** kısa bilim kaynak notları.

**Konu seçimi:** kafanın/bedenin içindeki tek ölçülebilir güç (tepki, IQ, uykusuzluk, hafıza, zaman algısı). Dış dünya senaryoları ~3 kat az izleniyor.
**Başlık:** "Ya + sen + tek yetenek + sayı" ("Ya Tepki Süren 10 Kat Hızlı Olsaydı?"). Sayılı başlık ortancası sayısızın ~6 katı. 500 IQ ve tepki süresi konuları tükendi; tekrarlama.
**Dizi:** 2. bölüm 1.'nin %15–38'ini, 3. bölüm %8–17'sini alır.

## 9. Üretim hattı (sunucuda)

```bash
# tampon/ içinde
git clone --depth 1 https://github.com/kodlaciz/siluet-stili.git && cd siluet-stili/engine
npm install && pip install --break-system-packages -r ../requirements.txt
export CHROME_PATH=$(which chromium || which google-chrome)
cp -r ../stories/uykusuz ../stories/<hikaye>        # yeni hikâye iskeleti
node render.mjs <hikaye> --stills=2,8,17,26,33 --scale=0.5   # 1) KONTAK SAYFASI, her zaman önce
node render.mjs <hikaye> --cues=1                            # 2) audio/cues.json
python3 audio/mix.py ../stories/<hikaye>                     # 3) mix.wav, -15 LUFS
node render.mjs <hikaye> --name=<hikaye>_v1                  # 4) 1920x1080 24 fps (~3 dk / 40 sn)
# parça: --from=10 --to=20 ; taslak: --scale=0.5
```

Hikâye dosyaları: `story.js` (setler, planlar, `LINES` satır başlangıçları, `TIGHT` bant aralıkları), `voice/satirlar.json` (kim konuşuyor), `voice/satir/Lxx.wav`, `SCRIPT.md` (metin tablosu + plan tablosu + olgu/dayanak tablosu).
Çıktı → Yükleme Yöneticisi veri havuzuna teslim.

## 10. Kontrol listesi (ölçüm + göz)

Ölçümle (yumurta-stili-analiz betikleri):
- [ ] Bant 62/128 px, dar kare payı %0–22
- [ ] p5 luma 0,04–0,06; çok karanlık piksel %8–18
- [ ] Mor pay ≤%36; sıcak pay %2–22; dar bantta sıcak ~0
- [ ] Net alan %28–38; vinyet köşe ~%30
- [ ] Kamera sabit %23–45; kesme 10 sn'de 2,4–4,8
- [ ] -15 LUFS, -1,5 dBTP

Gözle (sayılar her şeyi görmez; kendi karenle referansın aynı tür planını yan yana koy, gerekirse ikinci bir ajana karşılaştırt):
- [ ] Sokak zengin mi (alçak orta bina + gök bandı, ışıklı pencerede insan, sıcak dükkân, katmanlı ön plan)?
- [ ] Cepheler yeterince koyu, ışık duvara taşıyor, gözün gideceği tek pencere var mı?
- [ ] Şeffaf kartlarda `renderOrder` doğru mu (karakter duvarın arkasında kaybolmasın)?
- [ ] Pencere camı alpha <0,5; oda kartı duvarın ~1,2 m, insanlar ~0,7 m arkasında; kafa cam bölmesinde, kayıt çubuğunda değil
- [ ] Eşya elde, kupa dudakta (alında değil), sandalye kalçanın altında
- [ ] Yakın planda doku çözünürlüğü yeterli (Stick `px`)
- [ ] HUD ve kenardaki her şey dar bantta görünüyor

## 11. Dikey (Shorts) uyarlaması — bizim kanallar için

Referansta büyüme uzun videodan geliyor; Shorts tanıtım. Dikey sürüm için:
- 1080×1920; bant korunur ama yatayın oranı değil: açık ~90 px, dar ~180 px (aynı oran mantığı, kontak sayfasıyla doğrula).
- Hook 4 adımı 20–30 sn'ye sıkıştır; kesme ~1,5–2 sn.
- Dış çekimde tek bina + gök bandı, karakter alt üçte birde; altyazı alanını bant + güvenli bölgeye göre yerleştir.
- Uzun filmin hook'u ayrıca Shorts olarak kesilip uzun videoya yönlendirir.

## 12. Farklılaşma (niş kalabalık)

Çıkışından 6 hafta içinde 37+ kopya kanal açıldı; birebir konu/başlık kopyası işe yaramıyor. Bizi ayıracaklar:
- Türkçe + TR/EN/ES yerelleştirilmiş satırlar (seslendirme ve başlık kartı dil başına).
- Kendi karakter evrenimiz (sabit kapüşon renkleri, tekrar eden yan karakter).
- Yerel gündelik anlar (dolmuş, çay, bayram, sınav) — yorum getiren kısım bu.
- "Claude ile kodla nasıl yaptık" yan içeriği (referansın en beğenilen yorumlarından biri bu merak).