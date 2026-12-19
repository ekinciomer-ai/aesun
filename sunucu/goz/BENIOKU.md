# AE Göz · Görüntü İşleme

Bu araç fotoğraf ve videoda yazıyla istenen her şeyi bulur, sayar ve işaretler. Sunucuda, CPU ile ve ücretsiz çalışır.

| İş | Örnek | Nasıl |
|---|---|---|
| Fotoğrafta sayma | domates, erik, tavuk, koyun, güneş paneli | OWLv2 yazıyla arar; "Detaylı tarama" küçük ve çok sayıda nesne için görüntüyü parçalara bölerek tarar |
| Bölge işaretleme / sınır | bulut, gökyüzü, yeşil alan, su, duman | CLIPSeg bölgeyi boyar, sınırını çizer; kapladığı yüzdeyi ve parça sayısını verir |
| Videoda sayma | yoldan geçen araçlar, insanlar, hayvanlar | RT-DETR (hızlı) ya da OWLv2 nesneyi bulur, ByteTrack takip eder; aynı nesne bir kez sayılır |
| Çizgiden geçen sayımı | giriş / çıkış | Kullanıcı ilk karede iki noktaya dokunarak çizgi çizer; iki yön ayrı sayılır |
| Bitki takibi | sera sırası, fide, ağaç | Yeşillik ölçümü (ExG): yeşil alan, boy, en, sararma; tarihler arası grafik; isteğe bağlı meyve sayımı |

## Lisanslar
Yalnız serbest lisanslı parçalar kullanılır. YOLO/Ultralytics (AGPL) bilerek kullanılmadı.

- OWLv2 `google/owlv2-base-patch16-ensemble`: Apache-2.0
- RT-DETR `PekingU/rtdetr_r18vd_coco_o365`: Apache-2.0
- CLIPSeg `CIDAS/clipseg-rd64-refined`: Apache-2.0
- transformers: Apache-2.0
- supervision: MIT
- PyTorch: BSD

`indir.py`, imaj kurulurken her modelin lisansını denetler. Lisans izinli listede değilse kurulum durur.

## Dosyalar
- `motor.py`: analizler
- `app.py`: web servisi ve iş sırası. İşler tek tek çalışır, böylece sunucu yorulmaz.
- `arayuz.html`: telefon uyumlu Türkçe arayüz
- `sozluk.py`: Türkçe hedef sözlüğü (domates → tomato, bulut → alan…)
- `deneme.py`: örneklerle deneme

## Kurulum ve güncelleme
`sunucu/islem_goz_kur.sh` dosyası tampon bölgede (`/opt/tampon/goz`) kurar. Kapsayıcı 4 çekirdek ve 5 GB bellekle sınırlıdır. Erişim yalnız Portal Tek Giriş ile açılır.

Güncelleme sağlık kontrolünü geçmezse eski sürüm geri açılır.

Yerel deneme (model indirmeden):

```
GOZ_SAHTE=1 GOZ_SSO_KAPALI=1 GOZ_VERI=./veri GOZ_ISIT=0 uvicorn app:app
```
