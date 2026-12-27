"""sayac.py : yükleme sayacı. Kuyruktaki her videonun yayın saatinden önce YouTube'a yüklenip yüklenmeyeceğini hesaplar → docs/yayin/sayac.json (Yayın Takibi sayfası gösterir).
Girdi: sunucu/yt_kuyruk/*.json (bekleyen kartlar), docs/yayin/kuyruk_son.json (son yükleme turunun sonucu; yt_kuyruk.yml yazar), docs/yayin/yayin.json (YouTube'daki durum).
Yalnız okur ve hesaplar; hiçbir yayını değiştirmez."""
import glob, json, os, re
from datetime import datetime, timedelta, timezone
IST = timezone(timedelta(hours=3)); LIMIT = 8   # islem_yt_kuyruk.sh HESAP_GUNLUK ile aynı
AD = {'TR': 'Antik Stüdyo', 'EN': 'Ancient Studio', 'ES': 'Estudio Antiguo', 'KZ_TR': 'Kozmos Lab TR', 'KZ_EN': 'Kozmos Lab', 'OD': 'Ömür Dediğin', 'NY': 'Nasıl Yapıldı', 'YR': 'Yolu Seç !', 'YR_EN': 'Wild Path',
      'YR_ES': 'Camino Salvaje', 'LM': 'LVL MAX', 'KK_TR': 'Kara Kutu Mayday', 'KK_EN': 'Black Box Files Mayday', 'KK_ES': 'Caja Negra'}
def oku(y, v):
    try: return json.load(open(y, encoding='utf-8'))
    except Exception: return v
def zaman(s):
    try: z = datetime.fromisoformat(s); return z if z.tzinfo else z.replace(tzinfo=IST)
    except Exception: return None
def hesapla(kartlar, son, kayitlar, simdi, canli=None):   # canli: {kanal adı: kanaldaki video kimlikleri} (analitik.json)
    bugun = simdi.strftime('%Y-%m-%d'); durum = son.get('durum', {}); gunluk = son.get('gunluk', {}).get(bugun, {}); eksik = set(son.get('video_yok', [])); sorun = []; bekletilen = 0; kn = {}
    for k in kartlar:
        kod, c = k['kod'], k.get('kanal', '?'); z = zaman(k.get('publishAt')); e = (k.get('en_erken_yukle') or '')[:10]
        if e >= '2090': bekletilen += 1; continue   # bilerek durdurulmuş kart
        s = lambda t, kod=kod, c=c, z=z, k=k: sorun.append({'kod': kod, 'kanal': AD.get(c, c), 'baslik': k.get('baslik', kod), 'yayin': z.astimezone(IST).isoformat(timespec='minutes') if z else None, 'neden': t})
        d = durum.get(kod, '')
        if z is None: s('Kartta yayın saati yok'); continue
        if kod in eksik: s('Video dosyası sunucuda bulunamadı')
        elif not d and k.get('_dosya') is False: s('Video dosyası kuyrukta yok')
        elif d.startswith(('HATA', 'kalite')): s('Son denemede yüklenemedi: ' + d)
        elif z < simdi: s('Yayın saati geçti, video hâlâ yüklenmedi')
        kn.setdefault(c, []).append((z, max(e, bugun), kod, k, s))
    kanallar = []
    for c in sorted(set(kn) | set(gunluk), key=lambda c: AD.get(c, c)):
        L = sorted(kn.get(c, []), key=lambda x: x[0]); yuk = gunluk.get(c, 0); dolu = yuk >= LIMIT or any(durum.get(x[2], '').startswith(('hesap sınırı', 'YouTube sınırı')) for x in L) and son.get('zaman', '')[:10] == bugun
        kalan = list(L); g = simdi.date(); hak = 0 if dolu else LIMIT - yuk; bitis = None; gec = 0
        for _ in range(400):   # gün gün: hakkı kadar, yayını en yakın olandan başlayarak
            if not kalan: break
            gs = g.isoformat(); uygun = [x for x in kalan if x[1] <= gs][:hak]
            for x in uygun:
                bitis = gs; yukleme = max(simdi, datetime(g.year, g.month, g.day, 4, 30, tzinfo=IST))   # günün ilk turu 03:17; pay bırakılır
                if yukleme > x[0] >= simdi: gec += 1; x[4]('Sıra yetişmiyor: yayın saatinden sonra yüklenecek')
            kalan = [x for x in kalan if x not in uygun]; g += timedelta(days=1); hak = LIMIT
        kanallar.append({'kod': c, 'ad': AD.get(c, c), 'sirada': len(L), 'bugun': yuk, 'limit': LIMIT, 'dolu': bool(dolu), 'ilk': L[0][0].astimezone(IST).isoformat(timespec='minutes') if L else None, 'bitis': bitis,
                         'sorun': len({x['kod'] for x in sorun if x['kanal'] == AD.get(c, c)})})
    hazir = 0
    for x in kayitlar:
        if x.get('platform') != 'YouTube' or x.get('durum') != 'Planlı' or not x.get('vid'): continue
        z = zaman(f"{x.get('tarih')}T{x.get('saat') or '00:00'}")
        if z and z < simdi - timedelta(hours=1): sorun.append({'kod': x['vid'], 'kanal': x.get('kanal'), 'baslik': x.get('baslik'), 'yayin': z.isoformat(timespec='minutes'), 'neden': 'Yüklenmişti ama kanalda artık yok (silinmiş görünüyor)' if (canli or {}).get(x.get('kanal')) and x['vid'] not in canli[x['kanal']] else 'Yüklendi ama yayın saatinde açılmadı'})
        else: hazir += 1
    sorun.sort(key=lambda s: s['yayin'] or '')
    return {'zaman': simdi.isoformat(timespec='minutes'), 'son_tur': son.get('zaman'), 'sirada': sum(k['sirada'] for k in kanallar), 'bugun': sum(gunluk.values()), 'hazir': hazir, 'bekletilen': bekletilen,
            'sorun_sayisi': len({s['kod'] for s in sorun}), 'bitis': max((k['bitis'] for k in kanallar if k['bitis']), default=None), 'kanallar': kanallar, 'sorunlar': sorun}
if __name__ == '__main__':
    K = []; kayit = oku('docs/yayin/yayin.json', {}).get('kayitlar', []); yuklu = {(x.get('kanal'), x.get('baslik')) for x in kayit if x.get('vid')}
    for f in sorted(glob.glob('sunucu/yt_kuyruk/*.json')):
        k = oku(f, None)
        if not isinstance(k, dict): K.append({'kod': os.path.basename(f)[:-5], 'baslik': 'Kart okunamadı', 'publishAt': None}); continue
        if k.get('islem'): continue   # başlık/tarih değiştirme gibi işler video değildir
        t = oku(f.replace('yt_kuyruk/', 'yt_kuyruk/tamam/'), None)   # yüklenmiş işin kartı kuyruğa geri konmuşsa sayma (27.12.2026)
        if isinstance(t, dict) and all(t.get(a) == k.get(a) for a in ('kanal', 'baslik', 'publishAt')) and (AD.get(k.get('kanal'), k.get('kanal')), k.get('baslik')) in yuklu: continue
        k['kod'] = os.path.basename(f)[:-5]; k['_dosya'] = os.path.exists(f[:-5] + '.mp4') or bool(k.get('sunucu_video')); K.append(k)
    an = oku('docs/yayin/analitik.json', {}); canli = {a: set(b.get('videolar', {})) for g in ('kanallar', 'salt_kanallar') for a, b in an.get(g, {}).items()}
    s = hesapla(K, oku('docs/yayin/kuyruk_son.json', {}), kayit, datetime.now(IST), canli)
    json.dump(s, open('docs/yayin/sayac.json.tmp', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.replace('docs/yayin/sayac.json.tmp', 'docs/yayin/sayac.json')
    print(f"sayaç: sırada {s['sirada']}, bugün yüklenen {s['bugun']}, hazır {s['hazir']}, sorun {s['sorun_sayisi']}, bitiş {s['bitis']}")
