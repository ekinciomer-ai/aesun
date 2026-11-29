---
name: "karakter-video-promptu"
description: "Tutarlı karakterli AI videoları için karakter kartı + referanslı, bölümlü video promptu (Character Builder yöntemi) hazırlar; Kling/Wan/Seedance sahne promptu yazılırken kullan."
---

# Karakter Kartı + Bölümlü Video Promptu

Kaynak: STORYBOARD (@storyboard.co.th) "Character Builder" yöntemi. Amaç: karakterin yüzü, kıyafeti ve oranları bütün sahnelerde bozulmasın.

## Adım 1 — Karakter kartı (bir kez, seri boyunca sabit)
Her karakter için tek paragraf, İngilizce:
- yaş / tip, malzeme-stil (örn. needle-felted wool doll, carved wooden figure)
- yüz: göz, kaş, yanak, saç / baş örtüsü
- kıyafet: renk + desen + parça parça (mevsime göre varyant ayrı yazılır)
- oran: boy, el-kol, kafa büyüklüğü
Kart, bütün görsel ve video promptlarına aynen eklenir.

## Adım 2 — Referans görseller
1. Önce karakterin tek görselini üret (karakter referansı).
2. Diğer sahne görsellerinde bu görseli "karakter referansı" olarak ver.
3. Gerekirse ek referanslar: boy/poz hedefi, sadece yüz detayı.

## Adım 3 — Sahne başına bölümlü video promptu
Bölümler bu sırayla, başlıklarıyla yazılır:

**STYLE** — görsel stil tek cümle (örn. "Needle-felted stop-motion, visible wool fibres, soft warm light, real-time").

**SCENE CONTEXT** — sahnenin tamamı tek paragraf: mekan, ışık, kim ne yapıyor, baştan sona hareket sırası, süre ("one continuous take, about 5 seconds").

**ACTIVE REFERENCES** — her görsel için rol:
- @Image 1: start frame, end frame and framing lock … 100% matches the reference.
- @Image 2: (varsa) size / pose target … 100% matches the reference.
- @Image N: face-detail reference only … framing always follows @Image 1.

**POSITIVE LOCKS** — değişmeyecekler: "Same woman, same face as @Image X, same clothes in every frame. Same background throughout. One continuous shot, slow push-in from 0–5s. Hands/feet stay inside frame."

**OUTPUT SETTINGS** — oran, fps, süre (örn. 9:16, 24 fps, 5.0s).

**AUDIO** — sadece efektler, tek tek ("SFX only: soft cloth rustle, wooden spoon tap, quiet room tone"). Konuşma ve müzik kurguda ayrıca eklenir.

## Stil ön ayarı — STICKMAN FILES (Ömer'in seçtiği, Kozmos Lab ve Piramit serileri)
Referans: TikTok @the.stickman.file3. Karakterler İLK ÖNCE bu stilde yapılır; başka stil denemesi yapılmaz, Ömer ayrıca isterse değişir. Karakter KOPYALANMAZ, yalnız çizim dili kullanılır.
- **Kafa:** büyük beyaz yuvarlak kafa, kalın siyah kontur (≈8 px / 1080 genişlik).
- **Yüz:** küçük beyaz oval gözler + siyah göz bebeği, kalın düz kaşlar (duygu kaşla verilir), tek kıvrım burun, ince çizgi ağız; konuşurken ağız açılır. Kırışık/sakal/bıyık gibi tek ayırt edici detay.
- **Saç:** düz siyah dolgu şekil (tepe + favori); kıvırcık = daireler; at kuyruğu = arkada oval.
- **Gövde:** düz renk yamuk gömlek (aşağı doğru hafif genişler), kalın kontur, üstünde tek amblem (yıldız, üçgen yaka, alet kemeri).
- **Uzuvlar:** ince siyah çubuk kollar ve uzun çubuk bacaklar; eller beyaz konturlu top, ayaklar kısa yatay çizgi.
- **İmza:** başın üstünde ince saydam halka (bizde cam kask halkası).
- **Fon:** gerçekçi/sinematik fon (gerçek NASA fotoğrafı ya da kodla kokpit); karakterler 2D düz kalır.
- **Altyazı:** kalın, büyük harf, beyaz + siyah kalın kontur, alt ortada, 2–3 kelime.
- **Hareket (kodla, ücretsiz):** hafif nefes/sallanma, göz kırpma, bakış kayması, konuşanda ağız; el sallama. Kod: `koz` motoru, `/home/claude/cizgi/k3.html` örneği (canvas, `renderAt(t)`), Playwright + ffmpeg ile kayıt.
- **Kozmos mürettebatı (özgün):** Kaptan Derin (siyah saç, gri favoriler, bıyık, lacivert gömlek + sarı yıldız + sarı şerit), Ela (koyu kahve at kuyruğu, kırmızı toka, beyaz gömlek + camgöbeği yaka, tablet), Tosun (kıvırcık kahve saç, gür sakal, turuncu iri gömlek, alet kemeri + anahtar), Piksel (beyaz top robot, tek camgöbeği göz, kırmızı ışıklı anten).
- **Maliyet kuralı:** karakter ve animasyon ücretsiz araçlarla (kod) yapılır; ücretli video modeli Ömer açıkça isterse kullanılır.

## Kurallar
- Aynı karakter kartı ve kilit cümleleri her sahnede kelimesi kelimesine tekrar edilir.
- Tek sahnede tek ana hareket; karmaşık hareket ikiye bölünür.
- Konuşan karakterlerde ağız hareketi istenmiyorsa POSITIVE LOCKS'a "mouths stay closed / gentle smile" eklenir.
- Üretim sonrası her klip karakter tutarlılığı için kontrol edilir; bozulan sahne yalnız o sahne yeniden üretilir.