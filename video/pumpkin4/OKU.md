# Pumpkin 4: Kayıp Pasaport (yumurta kafa stili)

Onaylı metin: `icerik/senaryolar/pumpkin_4_kayip_pasaport_yumurta.md` (07.12.2026). Rehber: `icerik/rehber/ANIMASYON_KARAKTER_REHBERI.md`.

| Dosya | Ne |
|---|---|
| `story.js` | 4 set: HAVALİMANI (kalabalık salon, cam cephe + apron, kalkış tablosu, gişe, zikzak sıra bariyeri), OTEL çekmecesi ara planı (sepya, flaşla), ŞEHİR PLANI (kodla çizilen hayali şehir, rota ilerler, sıkışıklık), TRAFİK (yüksek binalı hayali cadde, 3 şerit dolu, otobüs, ışıklar, taksi içi). Ekranda geri sayım saati. |
| `mix.py` | Pumpkin 2-3 müziği + yeni efektler: traffic, horn, shout, hall, wheels, chime, zip, pop, grumble, drawer, steps, door, tick, meow, flash; `silence` (kırılma anında 0,9 sn sessizlik) |
| `motor/toon_kedi.patch` | Motor eki: `catEars`, `earIn`, `tabby`, `whiskers`; şapkalar `kasket`, `kep`. `engine/src` içinde `patch toon.js < toon_kedi.patch` |

Karakterler: Pumpkin (aynı), Pamuk (gri tekir kedi, beyaz kafa, turuncu tasma, kafeste oturur), gişe görevlisi (lacivert üniforma, kep), homurdanan adam (bıyıklı, iri), şoför (kasket, bıyık), 10 kişilik kalabalık + 5 yürüyen yolcu.

Teknik notlar (yakalanan hatalar):
- Taksi camı karakter kartlarını gizliyordu: kartlar katman 1'de çizilir, dünya derinliğine göre test edilir; şeffaf cam derinlik yazıyordu. Çözüm: açık taksinin camları katman 1'e alındı.
- Taksi içinde karakter: arka koltuk minderi önünde oturur (bacak minderin önünde sarkar), kafes minderin üstünde; şoför solda (soldan direksiyon).
- Kafes kapısı kameraya döndürülür (Pamuk ızgaranın ardından görünür).
Ses: Gemini Kore, tek model gemini-2.5-flash-preview-tts (TR ve EN). İşler: `sunucu/tts_kuyruk/PUMPKIN4_TR.json`, `PUMPKIN4_EN.json`.
