# testit3d.com — Çizim Netliği DNA Kartı

İnceleme: 10 Aralık 2026. Ana sayfa, motosiklet motoru 3D lab sayfası ve tavan vantilatörü sayfası tarayıcıda açıldı; renk, yazı, ızgara ve çizgi değerleri sayfanın kendi CSS'inden okundu (tahmin değil). Ekran görüntüleri: `referans/`.

## Kimlik
- Ücretsiz site: motor ve makinelerin tarayıcıda canlı çizilen 3D modelleri (80 model: 5 motor, 47 makine, 14 teknoloji...). Video değil, **kodla gerçek zamanlı çizim** (three.js r169, WebGL).
- Hedef kitle: 13–18 yaş öğrenci, öğretmen, araba/motor sahibi, meraklı yetişkin.
- Kontroller: oynat/durdur, adım adım faz, yavaş çekim (1/200, 1/60, 1/12), sürükle-döndür, katman aç/kapa (gövde, gaz akışı, etiket).

## Görsel dil: "teknik çizim paftası"
Her model bir mühendislik çizim sayfası gibi sunuluyor:
- **Pafta zemini:** açık mavi-gri kâğıt (#f4f7fb) üzerine iki katmanlı mavi ızgara. Küçük kare 24 px, büyük kare 96 px (oran 1:4). Çizgi 1 px; büyük ızgara rgba(37,99,235,.067), küçük ızgara rgba(37,99,235,.035). Sağ üstte çok hafif mavi radyal parıltı (%9).
- **Kenar bölgeleri:** pafta kenarında 1-2-3... ve A-B-C... bölge harfleri (Geist Mono 10 px, gri).
- **Antet (title block):** TITLE / DWG NO / SCALE (NTS) / SHEET (1/1) / REV / DRAWN / UPDATED kutusu. Etiket 10-11 px büyük harf gri, değer koyu.
- **FIG. 01 rozeti:** lacivert dolgu, beyaz mono yazı; yanında tek satır tanım "Single cylinder · four-stroke · air-cooled · cutaway" (orta nokta ile ayrılmış).
- **Kesit + hayalet gövde:** dış gövde yarı saydam, kenarları **kesik çizgi** (gizli çizgi geleneği). İç parçalar katı, gerçekçi metal/plastik malzeme.
- **Numaralı etiketler:** daire içinde numara (beyaz dolgu, koyu kontur), parçaya **1 px leader çizgisi** rgba(15,27,45,.62), parçanın üstünde küçük nokta. Etiket metni Geist 500, 11,5 px, arkasında %85 opak zemin rengi şerit (ızgara metni bozmasın diye). Etiketler modelin sol ve sağ kolonuna dizilmiş, çizgiler önce yatay sonra kırılarak parçaya iner.
- **Faz renkleri (tutarlı anlam):** emme/giriş #0ea5e9 (gök mavi), sıkıştırma #d97706 (amber), güç/yanma #e2482d (kırmızı), egzoz/çıkış #64748b (gri). Hem modelde hem çizelgede hem gösterge grafiğinde aynı renk.
- **Faz kartı:** büyük soluk numara (01, serif) + faz adı (serif kalın) + tırnak içinde tek kelimelik halk dili ("suck", "squeeze", "bang", "blow") + değer tablosu.
- **Faz şeridi:** 4 renkli yatay bant, derece/saniye ölçekli; aktif faz koyu, diğerleri soluk.
- **Koyu mod (önizleme kartı):** #060d18 lacivert zemin, camgöbeği ızgara, parlayan kesik alan çizgileri (manyetik alan gibi). Aynı çizim dili, gece paftası.

## Ölçülmüş tasarım değişkenleri
| Değişken | Değer |
|---|---|
| Zemin / yüzey | #f4f7fb / #ffffff |
| Çizgi (UI) | #dfe6ef, #c8d3e2 |
| Mürekkep (yazı, kontur) | #0f1b2d, ikincil #3d4b61, üçüncül #5f6e85 |
| Vurgu | #f08a1c (dolgu), #b45a06 (yazı) |
| Faz renkleri | #0ea5e9, #d97706, #e2482d, #64748b; ek mavi #2563eb |
| Koyu zemin | #060d18 |
| Başlık | Source Serif 4, 700, harf aralığı -0,02 em, satır 1,05 |
| Gövde/arayüz | Geist 400–600; sayı/etiket Geist Mono |
| Köşe yarıçapı | kart 16 px, küçük 10 px |
| Gölge | 0 1px 2px %5 + 0 12px 32px -14px %18 (lacivert tonlu) |
| Leader çizgisi | 1 px, rgba(15,27,45,.62) |

## Neden net görünüyor
1. Tek nesne, tek açı, bol boşluk: model ekranın ~%55'i, gerisi ızgara.
2. Her katı parçanın silueti ince koyu konturla çizilmiş: render + çizim karışımı. Bu, küçük ekranda bile parçaları ayırıyor.
3. Renk az: gri-metal gövde, tek turuncu vurgu, akışlar faz renginde. Bir karede en fazla 3 doygun renk.
4. Saydamlık katmanlı: dış gövde %10-20 opak + kesik kenar, içerik %100 katı. Göz önce içeriğe gidiyor.
5. Yazı hiyerarşisi sabit: serif başlık, sans gövde, mono ölçüler.

## Kozmos Lab'e uyarlama
- Seri adı: **"Kozmos Lab · Çizim Seti"**. Her bölüm bir "pafta": KZ-XX-001 çizim numarası.
- Dikey 1080x1920 (2x render: 2160x3840). Telefonda okunması için ölçüler ~2,6 kat: etiket 30 px, leader 2 px, ızgara 48/192 px, başlık 84 px.
- Logo ve marka bizim (Kozmos Lab yörünge işareti). testit3d'nin logosu, adı, model listesi, metinleri kullanılmaz; yalnız genel çizim dili alınır (teknik resim gelenekleri herkesindir).
- Onların konularını tekrar etme: motosiklet/araba/dizel motoru, düdüklü tencere, tavan vantilatörü, inverter, kalp, indüksiyon ocak, klima, Wi-Fi modem, fiber, CPU, RAM, jet motoru, buharlı lokomotif, nükleer santral, telefon, laptop vb.
