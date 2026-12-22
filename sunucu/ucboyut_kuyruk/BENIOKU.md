# 3D Üret (TripoSR, MIT)
Tek görselden arka plan eşyası / uzak obje için 3D model (GLB). Yakın çekim ana karakter için uygun değildir.
- Girdi: `sunucu/ucboyut_kuyruk/<ad>.png|jpg|webp`, tek obje, tamamı görünür; arka plan kendiliğinden silinir. Ad: küçük harf, rakam, tire.
- Push edilince `ucboyut_uret.yml` GitHub'ın ayrı makinesinde üretir; sunucuya dokunmaz.
- Çıktı: `cikti/<ad>.glb` + `cikti/<ad>.jpg` (ön, sağ, arka, sol). Girdi `tamam/` altına taşınır. Üretilemezse girdi kuyrukta kalmaz, `tamam/` altında durur ve iş kırmızı biter.
- Depo AÇIKTIR: müşteri, şirket, kişi ya da gizli tasarım görseli konmaz. Telifli karakter ve marka görseli konmaz.
- Sunucuya kurulmadı: çalışırken yaklaşık 3,7 GB bellek ister (22 Ara 2026 ölçümü).
