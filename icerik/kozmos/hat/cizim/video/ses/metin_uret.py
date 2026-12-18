import json,re,sys
SIRA='ges hes cimento su_aritma atiksu cam ruzgar celik kagit un sut dogalgaz'.split()
DEG=[("50 kez","elli kez"),("0,8 kV'tan 34,5 kV'a","sıfır virgül sekiz kilovolttan otuz dört buçuk kilovolta"),
 ("40 kutbu","kırk kutbu"),("1450 °C'ye","bin dört yüz elli dereceye"),("IS makinesinde","İ Es makinesinde"),
 ("1500 °C","bin beş yüz derece"),("10–15 tur","on ile on beş tur"),("yüzde 99","yüzde doksan dokuz"),
 ("UHT ünitesine","U Ha Te ünitesine"),("135–140 °C'de","yüz otuz beş ile yüz kırk derecede")]
def temiz(y):
    y=re.sub('[<>]','',y)
    for a,b in DEG: y=y.replace(a,b)
    assert not re.search(r'[0-9°]',y),y
    return y
if __name__=='__main__':
 for i,f in enumerate(SIRA,1):
     d=json.load(open(f'/mnt/project-files/testit3d/video/{f}.json'))
     bl=d['bloklar']; parca=[]
     for j,b in enumerate(bl):
         ton='[gizem]' if j==0 else ('[vurgu]' if j==len(bl)-1 else '[anlatici]')
         parca.append(f"{ton} {temiz(b['yazi'])}")
     parca.append('[sakin] '+' '.join(d['son']))
     metin=' [dur 1.2] '.join(parca)
     ad=f"kozmos_cizim_{i:02d}_{f}_tr"
     json.dump({"ad":f"Kozmos Lab Cizim Seti {i:02d} {f} TR","ses":"cb_charon","hiz":1.05,"oto_ton":False,"dil":"tr","metin":metin},
               open(f'/home/claude/aesun/sunucu/vox_kuyruk/{ad}.json','w'),ensure_ascii=False,indent=1)
     print(ad, len(bl)+1)
