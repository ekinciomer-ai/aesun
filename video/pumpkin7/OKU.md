# Pumpkin 7: Harflerden Vadi (ASCII arka plan + yumurta kafa karakterler)

TR, 44 sn, 1080x1920, -14 LUFS. Tamamı kodla; ücretli üretim yok.

| Dosya | Ne |
|---|---|
| `bg.c`, `atlas.py`, `atlas.bin` | ASCII vadi motoru (C). 216x240 karakter, 4K. `./bg <ilk> <son> <adım> t.txt`. t.txt satırı: zaman, sahne A, sahne B, geçiş, kabak 0-1, yuva 0-1, ikinci ev 0-1, gündüz 0-1. Sahneler: 0 boş, 1 taslak, 8 yalnız dağ, 5 nehir, 6 pencereler. |
| `main.js`, `index.html` | Sahneler: Pumpkin, Limon, Pamuk (`Toon`), daktilo, uçan harfler, kamera, altyazı. Arka plan karelerini `p7/bg/` içinden okur. |
| `cek.mjs` | Kare ya da video alır: `node cek.mjs kare 1,2.5` / `node cek.mjs video 0 657 a.mp4` |
| `zaman.py` | Ses parçalarından t.txt ve zaman.json üretir |
| `mix.py` | Müzik ve efektler (sentez) |
| `metin_tr.json` | Metin ve sessizlikler |

Motor: `kodlaciz/yumurta-stili` + `pumpkin2/motor/toon_pumpkin.patch` + `pumpkin4/motor/toon_kedi.patch`. three.js sahnesi kullanılmaz, `Toon` yalnız 2B çizim için; bu yüzden 44 sn video ~7 dakikada birleşir, arka plan ~17 dakika sürer (2 çekirdek).
Ses: VoxCPM2 `kadin_enerjik`, hız 1.05, işler `p7tr_p01..p13`.
İngilizce sürüm yapılmadı: KAVAK/KABAK ve EV/YUVA kelime oyunları yeniden kurulmalı.
