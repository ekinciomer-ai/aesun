# Kahraman mı, Hain mi? · hibrit biçim (kâğıt eskiz + yumurta kafa + sinematik), tamamı kod, ücretsiz
Ömer 26.12.2026: "hepsini dene, hibrit olsun, ücretsiz araçlarla". Bölüm 1 bu klasörde. Yayın yalnız Ömer onayıyla.
- `yumurta.js`: karakter kütüphanesi (kafa, adam, at; ETHEM, ESKIYA, ASKER, SUBAY, KOYLU kartları). Yeni bölümde yeniden kullan.
- `film.js`: 10 sahne + altyazı + yanan kâğıt geçişi. 1440x2560, 30 kare/sn. `efekt.py`: nal, tren, kâğıt, damga, rüzgâr (vışh ve din-don yok).
- Yazı tipleri `icerik/cibali1633` (M700, M900, f/). Müzik: `medeniyet_evleri/motor_hibrit/muzik_saz.py`.
Akış: senaryo.md → `sunucu/tts_kuyruk` (Charon; metni 3 parçaya böl, tek büyük parça 40 dk sınırına takıldı) → parçaları birleştir → `ses_hizala.yml` → `zaman.py kel2.json <süre>` → `python3 -m http.server 8130` → `bak.py` → `cek.py` → `miks.py nokta.json ses.wav muzik.wav mix.wav efekt.py`.
Kural: Mustafa Kemal karakter olarak çizilmez; adı geçerken ekrandaki kişi etiketlenir. "Hain" yalnız soru ya da görüş olarak. Uydurma alıntı tırnak içinde verilmez.
Sıra: Ethem, Timur, Vahdettin, Voyvoda, Enver, Kolomb, Abdülhamid, Napolyon, Bedreddin, Che.

## Seri açılışı (Ömer 26.12.2026: "tüm kahramanların portrelerini içeren ilk açılış sayfası")
- `portre.js`: 10 kahramanın portresi. `acilis.js`: portre duvarı, ışık altın/mavi değişir, kamera bölüm kişisine girer ve bölünmüş yüze bağlanır.
- Yeni bölümde: `acilis.js` içinde hedef portre (YER[0]) o bölümün kişisi olacak şekilde `SIRA` değiştirilir; açılış sesi `sunucu/tts_kuyruk/tamam/KH_ACILIS_01.json` metni + "İkinci dosya: ..." diye okutulur.
- `acek.py` açılışı çizer (o1, o2), film ile birleştirilir; `miks.py nokta2.json ses muzik cikti efekt2.py`.
- Müzik: Müzik Üret aracı, dönem çalgıları (ney, kemençe, yaylı tanbur, kudüm, kös). İş dosyası: `kahraman_hain_tarihi_1`. Ömer kodla yapılan sazı beğenmedi, tarihî tını istedi.

**Ad kuralı (Ömer 27.12.2026):** kişi her yerde (ses, altyazı, etiket, belge, başlık) "Çerkez Ethem" diye geçer, yalnız "Ethem" denmez.

**Ses kuralı (Ömer 27.12.2026):** fon müziği dinî/tasavvufî tınlamasın (ney, koro, ilahi havası yok), tarihî ve destansı olsun. Efektlerde "tıs" hışırtısı yok: gürültüyle üretilen rüzgâr, kâğıt, buhar, sönen mum, kılıç sesi kullanılmaz. Geçerli dosyalar: `efekt3.py`, `miks2.py`, `bitir.sh <muzik>`.

## Bölüm 1 son müzik (27.12.2026)
`kahraman_hain_destan_1.mp3`. Tizi fazla olduğu için mikse girmeden kısıldı: `ffmpeg -i destan.mp3 -af "highshelf=f=4500:g=-12:t=q:w=0.7,lowpass=f=7500:p=2" destan_y.wav`, sonra `bash bitir.sh destan_y.wav`.
