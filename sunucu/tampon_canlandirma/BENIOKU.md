# Tampon bölge – kodla karakter canlandırma denemesi
Ömer'in onayı (30.11.2026): YouTube aile dava hikâyesi için karakterleri kodla canlandırma.
- **LivePortrait** (KwaiVGI, MIT): tek portreyi canlandırır (göz, baş, ağız). Not: varsayılan InsightFace yüz bulucusu ticari kullanıma kapalı; bu deneme yalnız değerlendirmedir. Üretimde MediaPipe (Apache-2.0) yüz bulucusuna geçilecek.
- **AnimatedDrawings** (Meta, MIT): tek karakter görselini iskelete bağlar, hareket ettirir.
GitHub'ın ayrı makinesinde çalışır, sunucuya yük binmez. Çıktılar `tampon-ham` dalına (`canlandirma/`) yazılır, ana dal şişmez.
Girdi: `istek.json` (yalnız api.topview.ai/s/ bağlantıları).
