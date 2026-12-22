---
name: 3d-model-uret
description: Tek görselden ücretsiz 3D model (GLB) üretir; arka plan eşyası, mobilya, araç, tarihi obje için. '3D üret', '3D model yap', 'görselden 3D' dendiğinde.
---
# 3D Üret: tek görselden 3D model

Ömer'in kendi ücretsiz aracı: TripoSR (MIT), `ekinciomer-ai/aesun` deposunda kuyrukla çalışır. Sunucuya dokunmaz, kredi harcamaz.

## Ne için uygun
- Uygun: videoda arka planda ya da uzakta duran mobilya, araç, tarihi obje, dekor.
- Uygun değil: yakın çekim ana karakter (yüz ve ince parçalar zayıf), ölçülü çizim, metraj, imalat. Bunu üretmeden önce söyle.

## Kurallar
- Depo herkese açıktır. Müşteri, şirket, kişi, çocuk ya da gizli tasarım görseli kuyruğa konmaz.
- Telifli karakter, marka ya da başkasının eserinin görseli konmaz. Kaynağı belirsizse sor.

## Adımlar
1. Görsel hazırla: tek obje, tamamı görünür, hafif çapraz açı, en az 512 piksel. Arka plan kendiliğinden silinir; saydam PNG daha iyi sonuç verir.
2. Depoyu yazma yetkisiyle ekle ve klonla. Görseli `sunucu/ucboyut_kuyruk/<ad>.png` (jpg, webp olur) olarak kaydet. Ad: küçük harf, rakam, tire.
3. Commit et, `git pull --rebase`, main'e push et. `ucboyut_uret.yml` kendiliğinden başlar.
4. Üretim birkaç dakikadır, ama GitHub sırası yoğunken saatler sürebilir. İş durumunu `gh api repos/ekinciomer-ai/aesun/actions/workflows/ucboyut_uret.yml/runs` ile izle; uzarsa kendine ileri saatli kontrol kur.
5. Sonuç: `sunucu/ucboyut_kuyruk/cikti/<ad>.glb` ve `<ad>.jpg` (ön, sağ, arka, sol). Önizlemeye bak; bozuksa Ömer'e olduğu gibi söyle, daha iyi açılı görselle yeniden dene.
6. Ömer'e önizleme resmini ve GLB dosyasını gönder.

## Notlar
- Çıktı yumuşatılmış ve yaklaşık 80 bin yüzeye indirilmiştir; Blender'da köşe rengi (vertex color) ile gelir, ayrı doku dosyası yoktur.
- Sunucuya kurulmaz: çalışırken yaklaşık 3,7 GB bellek ister.
- Yakın çekim ana karakter gerekiyorsa Tripo (ücretli) daha iyidir. Satın alma kararı Ömer'indir. Ücretsiz Tripo planında modeller herkese açık olur ve ticari hak belirsizdir.
