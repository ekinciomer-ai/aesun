# Müzik Üret (ACE Music V1 Flash · ücretsiz · telifsiz)

Komut: Claude'a **"müzik üret: …"** yazılır. Claude buraya bir iş dosyası koyar, GitHub'ın ayrı makinesi müziği üretir, mp3 `cikti/` klasörüne düşer.

İş dosyası `sunucu/muzik_kuyruk/<ad>.json`:
```json
{"ad": "kozmos_fon_1", "aciklama": "Cinematic documentary background, soft piano and strings, calm, instrumental", "sure": 60}
```
- `aciklama`: müziğin tarifi (İngilizce en iyi sonuç). Sözsüz için sonuna "instrumental".
- `soz` (isteğe bağlı): şarkı sözü; bölüm etiketleri `[verse]`, `[chorus]`. Dil tarifte söylenir ("sung in Turkish").
- `sure`: saniye, en fazla 180. `seed` (isteğe bağlı): aynı sonucu tekrar almak için.

Hız: işlemcide 30 sn müzik ≈ 20 dk (müziğin süresinin ~40 katı). Sunucuya yük binmez.
Lisans: kod Apache-2.0; model ağırlıkları ACE Music v1 Flash Community License — kendi kanallarımızda ticari kullanım serbest; müzik üretimini **başkalarına hizmet olarak** sunmak ayrı lisans ister (CutkodA/Sosyal Stüdyo müşterileri için kullanılmaz).

## Kayıp önleme (27.12.2026)
`calistir.sh` her parçayı biter bitmez depoya yazar, her seferinde kuyruğun güncel hâlini okur ve biten parçayı yeniden üretmez. Parça yazılamaz ya da üretilemezse iş kırmızı biter.
