# Nasıl Yapıldı · Makinenin İçinde (ilk bölüm: hidrolik kriko)
Hibrit üretim: Blender (Cycles) 3D + teardown patlatma + kesit + ASCII tarama geçişi + canlı göstergeler. Tamamen kod, ücretsiz.
1. `icerik/dugum/ses_kuyruk/NY_MAKINE_<KONU>.json` · Chatterbox seslendirme. Çıkan sesleri spektrumdan kontrol et; model araya/sona anlamsız ses ekleyebiliyor, kes.
2. `altyazi.py` · kırpma, bölüm süreleri (dur.json), kelime zamanlı altyazı.
3. `<konu>/<konu>.py` · sahne. Tek girdi (kol konumu) her şeyi sürer; ölçüler gerçek. `nokta` kipi etiket konumlarını verir.
4. Actions: "Makine render (Blender)" · 20 parça, 1080x1920, 16 örnek; sonuç `makine-<konu>` dalında ham.mp4.
5. `miks.py` · olaylara bağlı efekt + müzik + anlatım (-14 LUFS). `ust.py` · ASCII, etiket, gösterge, altyazı.
6. `cizim.py` · hibrit çizim: mavi kopya, suluboya, neon, hologram, piksel, kara tahta, sessiz film, kâğıt kesik, çizgi roman, risograf, ukiyo-e, vitray + ASCII + yumurta adam + Fourier çemberleri. Hepsi 3D karenin üstüne kodla çizilir; ücretli kredi yok. Her stilin bir görevi olur (ör. neon = yağın yolu), süs için kullanılmaz. `kriko/son.sh` son birleştirme.
