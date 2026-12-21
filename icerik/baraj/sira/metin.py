"""Sıralama serisi metinleri. python3 metin.py kuyruk <seri>"""
import json, os, sys
KOK = os.path.dirname(os.path.abspath(__file__))
SERI = {
 'yuksek': dict(kod='NY_SIRA_YUKSEK', baslik='DÜNYANIN EN YÜKSEK 5 BARAJI', olcu='m', ref=('Atatürk Barajı', 169),
  telaffuz={},
  ekran={'Şiaovan': 'Xiaowan', 'Liyang Hı Kou': 'Lianghekou', 'Cinping Bir': 'Jinping-I', 'Şuangciangkou': 'Shuangjiangkou'},
  liste=[  # S5 → S1 sırasıyla
   dict(k='xiaowan', ad='Xiaowan Barajı', yer='Çin · Lancang (Mekong) Nehri', d=292, tip='Çift eğrilikli beton kemer', yil=2010),
   dict(k='lianghekou', ad='Lianghekou Barajı', yer='Çin · Yalong Nehri', d=295, tip='Kil çekirdekli taş dolgu', yil=2021),
   dict(k='nurek', ad='Nurek Barajı', yer='Tacikistan · Vahş Nehri', d=300, tip='Toprak dolgu', yil=1980),
   dict(k='jinping', ad='Jinping-I Barajı', yer='Çin · Yalong Nehri', d=305, tip='En yüksek kemer baraj', yil=2014),
   dict(k='shuangjiangkou', ad='Shuangjiangkou Barajı', yer='Çin · Dadu Nehri', d=315, tip='Çekirdekli taş dolgu', yil=2026),
  ],
  kapanis=dict(baslik='BİRİNCİ ≈ ATATÜRK BARAJI x1,9', cta='Sence bu listede kim olmalıydı?'),
  parcalar=[
   ('G', 'heyecan', "Dünyanın en yüksek beş barajı. Ölçü olarak Türkiye'nin en büyüğünü alalım: Atatürk Barajı, yüz altmış dokuz metre. Şimdi bunu çok aşanlara bakalım."),
   ('S5', 'anlatici', "Beşinci sırada Çin'deki Şiaovan Barajı. İki yüz doksan iki metre. Mekong Nehri'nin yukarı kesiminde, çift eğrilikli ince bir beton kemer. İki bin on yılında tamamlandı."),
   ('S4', 'anlatici', "Dördüncü sırada yine Çin'den Liyang Hı Kou Barajı. İki yüz doksan beş metre. Yalong Nehri'ni kil çekirdekli taş dolguyla kesiyor ve üç bin megavat güç üretiyor."),
   ('S3', 'gizem', "Üçüncü sırada Tacikistan'daki Nurek Barajı. Tam üç yüz metre. Bin dokuz yüz sekseninde bitti ve otuz yılı aşkın süre dünyanın en yüksek barajı olarak kaldı."),
   ('S2', 'anlatici', "İkinci sırada Cinping Bir Barajı. Üç yüz beş metre. Dünyanın en yüksek kemer barajı. Daracık kanyonun iki duvarına yaslanarak suyu tutuyor."),
   ('S1', 'vurgu', "Ve birinci sırada Şuangciangkou Barajı. Üç yüz on beş metre. Dadu Nehri üzerinde, Aralık iki bin yirmi altıda tam kapasiteyle çalışmaya başladı. Dünyanın yeni en yüksek barajı."),
   ('K', 'heyecan', "Birincinin boyu, Atatürk Barajı'nın neredeyse iki katı. Sence bu listede kim olmalıydı? Yorumlara yaz!"),
  ]),
}
def kuyruk(s, parca=None):
    b = SERI[s]
    kod = b['kod'] + ('_FIX' if parca else '')
    j = dict(kod=kod, ref="icerik/dugum/ses_ref/puck_ref.wav", max_deneme=6, telaffuz=b['telaffuz'],
             parcalar=[dict(ad=a, ton=t, metin=m) for a, t, m in b['parcalar'] if not parca or a in parca.split(',')])
    json.dump(j, open(os.path.join(KOK, '..', '..', 'dugum', 'ses_kuyruk', kod + '.json'), 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    {'kuyruk': kuyruk}[sys.argv[1]](*sys.argv[2:])
