"""Sıralama serisi metinleri. python3 metin.py kuyruk <seri>"""
import json, os, sys
KOK = os.path.dirname(os.path.abspath(__file__))
SERI = {
 'yuksek': dict(kod='NY_SIRA_YUKSEK', baslik='DÜNYANIN EN YÜKSEK 5 BARAJI', olcu='m', ref=('Atatürk Barajı', 169),
  telaffuz={},
  parcalar=[
   ('G', 'heyecan', "Dünyanın en yüksek beş barajı. Ölçü olarak Türkiye'nin en büyüğünü alalım: Atatürk Barajı, yüz altmış dokuz metre. Şimdi bunu çok aşanlara bakalım."),
   ('S5', 'anlatici', "Beşinci sırada Çin'deki Şiaovan Barajı. İki yüz doksan iki metre. Mekong Nehri'nin yukarı kesiminde, çift eğrilikli ince bir beton kemer. İki bin on yılında tamamlandı."),
   ('S4', 'anlatici', "Dördüncü sırada yine Çin'den Liyanghıkou Barajı. İki yüz doksan beş metre. Yalong Nehri'ni kil çekirdekli taş dolguyla kesiyor ve üç bin megavat güç üretiyor."),
   ('S3', 'gizem', "Üçüncü sırada Tacikistan'daki Nurek Barajı. Tam üç yüz metre. Bin dokuz yüz sekseninde bitti ve otuz yılı aşkın süre dünyanın en yüksek barajı olarak kaldı."),
   ('S2', 'anlatici', "İkinci sırada Cinping Bir Barajı. Üç yüz beş metre. Dünyanın en yüksek kemer barajı. Dar kanyonun iki duvarına yaslanarak suyu tutuyor."),
   ('S1', 'vurgu', "Ve birinci sırada Şuangciangkou Barajı. Üç yüz on beş metre. Dadu Nehri üzerinde, Aralık iki bin yirmi altıda tam kapasiteyle çalışmaya başladı. Dünyanın yeni en yüksek barajı."),
   ('K', 'heyecan', "Birincinin boyu, Atatürk Barajı'nın neredeyse iki katı. Sence bu listede kim olmalıydı? Yorumlara yaz!"),
  ]),
}
def kuyruk(s):
    b = SERI[s]
    j = dict(kod=b['kod'], ref="icerik/dugum/ses_ref/puck_ref.wav", max_deneme=6, telaffuz=b['telaffuz'],
             parcalar=[dict(ad=a, ton=t, metin=m) for a, t, m in b['parcalar']])
    json.dump(j, open(os.path.join(KOK, '..', '..', 'dugum', 'ses_kuyruk', b['kod'] + '.json'), 'w'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    {'kuyruk': kuyruk}[sys.argv[1]](sys.argv[2])
