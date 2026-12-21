"""Sıralama serisi metinleri. python3 metin.py kuyruk <seri>"""
import json, os, sys
KOK = os.path.dirname(os.path.abspath(__file__))
SERI = {
 'yuksek': dict(kod='NY_SIRA_YUKSEK2', baslik='DÜNYANIN EN YÜKSEK 5 BARAJI', olcu='m', ref=('Yusufeli Barajı', 275),
  refe=dict(k='yusufeli', ad='Yusufeli Barajı', yer='Türkiye · Çoruh Nehri', d=275, tip='Çift eğrilikli ince kemer', yil=2022),
  fark="Yusufeli'den +{f} m", gelecek=('Rogun (yapımda)', 335),
  kapanis=dict(baslik="#1, Yusufeli'den 40 m yüksek", cta='Sence bu listede kim olmalıydı?'),
  motor='gemini', ses='charon', anahtar='gemini_api_anahtar_nasilyapildi',
  telaffuz={}, ekran={},
  liste=[  # S5 → S1 sırasıyla
   dict(k='xiaowan', ad='Xiaowan Barajı', yer='Çin · Lancang (Mekong) Nehri', d=292, tip='Çift eğrilikli beton kemer', yil=2010),
   dict(k='lianghekou', ad='Lianghekou Barajı', yer='Çin · Yalong Nehri', d=295, tip='Kil çekirdekli taş dolgu', yil=2021),
   dict(k='nurek', ad='Nurek Barajı', yer='Tacikistan · Vahş Nehri', d=300, tip='Toprak dolgu', yil=1980),
   dict(k='jinping', ad='Jinping-I Barajı', yer='Çin · Yalong Nehri', d=305, tip='En yüksek kemer baraj', yil=2014),
   dict(k='shuangjiangkou', ad='Shuangjiangkou Barajı', yer='Çin · Dadu Nehri', d=315, tip='Çekirdekli taş dolgu', yil=2026),
  ],
  parcalar=[
   ('G', 'heyecan', "Dünyanın en yüksek beş barajı. Ama önce bizden başlayalım."),
   ('Y', 'anlatici', "Türkiye'nin en yüksek barajı, Artvin'deki Yusufeli. Çoruh Nehri üzerinde, temelden 275 metre. Çift eğrilikli, ince bir beton kemer. Peki dünyada bunu aşan barajlar hangileri?"),
   ('S5', 'anlatici', "Beşinci sırada Çin'deki Xiaowan Barajı: 292 metre. Mekong Nehri'nin yukarı kesiminde, Yusufeli gibi çift eğrilikli bir kemer. 2010 yılında tamamlandı."),
   ('S4', 'anlatici', "Dördüncü sırada yine Çin'den Lianghekou Barajı: 295 metre. Yalong Nehri'ni kil çekirdekli taş dolguyla kesiyor ve 3 bin megavat güç üretiyor."),
   ('S3', 'gizem', "Üçüncü sırada Tacikistan'daki Nurek Barajı: tam 300 metre. 1980'de bitti ve otuz yılı aşkın süre dünyanın en yüksek barajı olarak kaldı."),
   ('S2', 'anlatici', "İkinci sırada Jinping-1 Barajı: 305 metre. Dünyanın en yüksek kemer barajı. Daracık bir kanyonun iki duvarına yaslanarak suyu tutuyor."),
   ('S1', 'vurgu', "Ve birinci sırada Shuangjiangkou Barajı: 315 metre. Dadu Nehri üzerinde, Aralık 2026'da tam kapasiteyle çalışmaya başladı. Dünyanın yeni en yüksek barajı."),
   ('K', 'heyecan', "Birincinin boyu Yusufeli'den 40 metre fazla. Ama bu rekor da kalıcı değil: Tacikistan'daki Rogun Barajı bitince 335 metreye ulaşacak. Sence bu listede kim olmalıydı? Yorumlara yaz!"),
  ]),
}
def kuyruk_gemini(s, parca=None):
    """sunucu tonlu seslendirme (Gemini Charon): sunucu/tts_kuyruk/<kod>.json → sunucu/tts_kuyruk/cikti/<kod>__<ad>.mp3"""
    b = SERI[s]; kod = b['kod'] + ('_FIX' if parca else '')
    j = dict(kod=kod, motor='gemini', ses=b.get('ses', 'charon'), model_tercih="gemini-3.1-flash-tts-preview", anahtar=b.get('anahtar'),
             parcalar=[dict(ad=a, ses=b.get('ses', 'charon'), tek_istek=True, ton=t, metin=m) for a, t, m in b['parcalar'] if not parca or a in parca.split(',')])
    json.dump(j, open(os.path.join(KOK, '..', '..', '..', 'sunucu', 'tts_kuyruk', kod + '.json'), 'w'), ensure_ascii=False, indent=1)
def kuyruk(s, parca=None):
    b = SERI[s]
    kod = b['kod'] + ('_FIX' if parca else '')
    j = dict(kod=kod, ref="icerik/dugum/ses_ref/puck_ref.wav", max_deneme=6, telaffuz=b['telaffuz'],
             parcalar=[dict(ad=a, ton=t, metin=m) for a, t, m in b['parcalar'] if not parca or a in parca.split(',')])
    json.dump(j, open(os.path.join(KOK, '..', '..', 'dugum', 'ses_kuyruk', kod + '.json'), 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    {'kuyruk': kuyruk, 'gemini': kuyruk_gemini}[sys.argv[1]](*sys.argv[2:])
