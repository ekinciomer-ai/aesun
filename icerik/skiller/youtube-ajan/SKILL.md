---
name: "youtube-ajan"
description: "YouTube/Shorts işi: senaryo+kanca puanı, başlık-küçük resim, kurgu listesi, izlenme analizi, Shorts çıkarma, bölümler, SEO, yorum yanıtı, haftalık plan, kanal denetimi, niş viral tarama."
---

# YouTube ajanı

Kaynak: github.com/Jakeschincariol/youtube-agent-skill (MIT, ~3,7k yıldız). 30 Eki 2026'da incelendi: ağa bağlanmıyor, anahtar istemiyor, Python araçları yalnız standart kütüphane; gizli talimat yok. Hiçbir şey yayınlamaz, yalnız yazar.

## Kullanım (her seferinde)
1. `git clone --depth 1 https://github.com/Jakeschincariol/youtube-agent-skill /tmp/yta` (zaten varsa atla).
2. İşe uyan alt skill'in `skills/<ad>/SKILL.md` dosyasını oku ve uygula. Klasör adları:
   - yt-script: fikirden senaryo; 21 kanca formülü, `hookscore.py --hook "..."` ile kanca puanı
   - yt-package: başlık + küçük resim birlikte; `title.py --title "..." --thumb "..."`
   - yt-edit: transkriptten kurgu karar listesi; `deadair.py dosya.srt` (sessizlik, dolgu, tekrar)
   - yt-retention: YouTube Studio izlenme dışa aktarımı; `retention.py dosya.csv`
   - yt-shorts: uzun videonun içindeki Shorts'lar + her birine yeni ilk cümle
   - yt-chapters: `chapters.py dosya.srt` (YouTube kurallarına göre doğrulanmış bölümler)
   - yt-seo, yt-comment, yt-plan, yt-audit (tek ana düzeltme), yt-viral (`swipe.py veri.json --min 2.0`: kanalın kendi ortancasına göre kat)
3. Python araçları: `python3 -I /tmp/yta/skills/<ad>/<araç>.py ...` (bağımlılık yok).

## Bizim kurallar
- Dil Türkçe; alt skill'ler İngilizce örnek verir, çıktıyı Türkçe ve kanalın sesine uyarla. Türkçe metinde araçların İngilizce kelime listeleri (belirsiz kelime vb.) eksik kalır; puanı yol gösterici say.
- Ses dosyası: alt skill'ler `~/.claude/youtube/voice.md` ister. Yoksa kanal için kısa bir ses notu çıkar (Antik Stüdyo: modern teknolojiyle anlatılan tarih mizahı, yüzsüz kanal, TR + global; CutkodA: sosyal medya kullanıcısının kendi sesi) ve oturumda kullan.
- CutkodA metinlerinde "müşteri" değil "sosyal medya kullanıcısı"; "Kes" kelimesi kullanılmaz; süre/fiyat/garanti vaadi yok.
- Hiçbir şey otomatik yayınlanmaz; çıktı onaya sunulur.
- Rakam uydurma: izlenme/izleyici verisi yoksa iste ya da boş bırak.
- Görsel/video istemi gerekiyorsa gorsel-video-istem skill'ini birlikte kullan.