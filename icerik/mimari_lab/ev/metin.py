# (etiket tonu, metin) — S07 avlulu ev, S08 dar arsa, S09 tekerlekli ev
M={
'avlu':('ML_S07_AVLULU_EV',[
('gizem','Bu evin ortası boş. Ve en güzel yeri de, tam o boşluk!'),
('anlatici','Önce planı çiziyoruz. Evi arsanın ortasına değil, boşluğun çevresine yerleştiriyoruz.'),
('anlatici','Duvarlar yükseliyor. Sokağa az pencere, avluya kocaman cam. Sokak seni görmez, sen gökyüzünü görürsün.'),
('heyecan','Çatıyı kaldıralım! Solda salon, 41 metrekare. Arkasında, salona açılan mutfak.'),
('anlatici','Sağda yatak odası, kendi banyosuyla. Çocuk odası, hemen yanında.'),
('sakin','Avluya bir ağaç. Yazın yaprakları gölge yapar. Kışın yaprak dökülür, güneş salona kadar girer.'),
('anlatici','Salon, mutfak, iki yatak odası. Hepsi iki yönden ışık alıyor.'),
('soru','Toplam 155 metrekare. Tek kat, merdiven yok. Sen bu boşluğa ne koyardın? Havuz mu, ağaç mı?')]),
'dar':('ML_S08_DAR_ARSA',[
('soru','Arsa sadece 6 metre geniş. Buraya ev sığar mı?'),
('anlatici','Yanlara değil, yukarı büyüyoruz. 3 kat, üstüne bir de teras.'),
('gerilim','Ama bir sorun var. İki yan duvar kapalı. Evin ortası karanlık kalır!'),
('heyecan','Çözüm, tam ortaya bir ışık boşluğu. Güneş çatıdan girip, zemin kata kadar iniyor.'),
('anlatici','Şimdi katları ayıralım! Altta garaj ve çalışma odası. Ortada salon ve mutfak. En üstte, iki yatak odası.'),
('sakin','Merdiven, ışığın tam içinde. Gündüz lamba yakmazsın. Yazın sıcak hava da, yukarıdan çıkar gider.'),
('anlatici','Terasta sebze kasaları, güneş paneli ve akşam çayı.'),
('soru','Dar olan arsa, ev değil! Sen bu evde, en çok hangi katta otururdun?')]),
'mini':('ML_S09_TEKERLEKLI_EV',[
('heyecan','Bu ev, bir belediye otobüsünden küçük. Ama içinde her şey var!'),
('anlatici','Genişlik 2 buçuk metre, uzunluk 7 metre. Tekerlekli bir şasinin üstüne kuruyoruz.'),
('anlatici','Önce ahşap iskelet. Araları yalıtımla doluyor. Çünkü küçük ev, çabuk ısınır, çabuk soğur.'),
('heyecan','Çatıyı kaldıralım! Girişte koltuk var. Altı sandık, açılınca misafir yatağı.'),
('anlatici','Mutfak ortada. Merdivenin her basamağı, aslında bir çekmece.'),
('gizem','Banyo en sonda. Peki üstünde ne var? Yatak odası!'),
('anlatici','Çatıda güneş paneli, arkada su deposu, önde katlanan bir teras.'),
('soru','Az eşya, az temizlik, çok manzara. Sen burada kaç gün yaşardın?')])}
if __name__=='__main__':
    import json,re
    for a,(kod,S) in M.items():
        P=[]
        for i,(t,m) in enumerate(S):
            for x,y in(('155','yüz elli beş'),('41','kırk bir'),('6 metre','altı metre'),('3 kat','üç kat'),('2 buçuk','iki buçuk'),('7 metre','yedi metre')):m=m.replace(x,y)
            P.append({'ad':f's{i+1:02d}','metin':f'[{t}] {m}'})
        json.dump({'kod':kod,'parcalar':P},open(f'/home/claude/aesun/sunucu/tts_kuyruk/{kod}.json','w'),ensure_ascii=False,indent=1)
