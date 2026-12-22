M={'bas':('ML_BASKENT_00',[
('heyecan',"Türk devletlerinin başkentleri! Ötüken'den Ankara'ya, 13 başkent, tek yolculuk."),
('anlatici',"Orhun Vadisi, Moğolistan. Bugün bozkırda toprak bir sur. 744'te ise Uygurların başkenti, Ordu-Balık! 420 metrelik surlar, sıkıştırılmış topraktan yapıldı."),
('anlatici',"Karahanlıların başkenti Balasagun, bugün Kırgızistan'da. Burana Minaresi 45 metreydi, depremle 25 metreye indi. İslamî dönem Türk mimarisinin ilk örneklerinden."),
('anlatici',"Gazne, Afganistan. İki kulenin gövdesi, sekiz köşeli yıldız! 44 metreye çıkıyordu. Üst yarıları 1902 depreminde yıkıldı."),
('anlatici',"Büyük Selçuklu önce Nişabur'u, sonra Rey'i seçti. Tuğrul Kulesi 20 metre. Köşelerine düşen gölge, saati gösterir. Külahı depremde çöktü."),
('heyecan',"İsfahan, Melikşah'ın başkenti! Cuma Camii'nde dört eyvanlı avlu, iki tuğla kubbe. 1088 tarihli kubbe, oranlarıyla başyapıt sayılır."),
('anlatici',"Sultan Sencer başkenti Merv'e taşıdı, bugünkü Türkmenistan. Türbesi 27 metrelik dev bir küp. Kubbesi turkuaz tuğla kaplıydı."),
('heyecan',"1075, İznik! Anadolu'daki ilk Türk başkenti."),
('anlatici',"1097'de sıra Konya'da. İnce Minareli Medrese'nin minaresi iki şerefeliydi. 1901'de yıldırım düştü, üstü yıkıldı."),
('anlatici',"Bursa, Osmanlı'nın ilk büyük başkenti. Ulu Cami, tam 20 kubbe! Çok kubbeli anıtsal camilerin ilk örneği."),
('anlatici',"Sonra Edirne. Selimiye'de 20 kubbe gitti, tek kubbe geldi. Çapı 31 metre. Mimar Sinan'ın ustalık eseri."),
('heyecan',"1453, İstanbul! Süleymaniye'nin kubbesi 53 metreye yükselir. Onu, dört fil ayağı taşır."),
('anlatici',"13 Ekim 1923, Ankara. Anıtkabir 1944'te başladı, 9 yılda bitti. Eski anıtların dili, modern taşla yazıldı."),
('soru',"Topraktan tuğlaya, tuğladan taşa. Sence en güzel eser hangisi? İlk hangi başkenti gezelim?")])}
if __name__=='__main__':
    import json
    R=(('13 başkent','on üç başkent'),("744'te","yedi yüz kırk dörtte"),('420 metrelik','dört yüz yirmi metrelik'),('45 metreydi','kırk beş metreydi'),('25 metreye','yirmi beş metreye'),('44 metreye','kırk dört metreye'),('1902','bin dokuz yüz iki'),('20 metre','yirmi metre'),('1088','bin seksen sekiz'),('27 metrelik','yirmi yedi metrelik'),('1075','Bin yetmiş beş'),("1097'de","Bin doksan yedide"),("1901'de","Bin dokuz yüz birde"),('20 kubbe','yirmi kubbe'),('31 metre','otuz bir metre'),('1453','Bin dört yüz elli üç'),('53 metreye','elli üç metreye'),('13 Ekim 1923','On üç Ekim bin dokuz yüz yirmi üç'),("1944'te","bin dokuz yüz kırk dörtte"),('9 yılda','dokuz yılda'))
    k,S=M['bas'];P=[]
    for i,(t,m) in enumerate(S):
        for a,b in R:m=m.replace(a,b)
        P.append({'ad':f's{i+1:02d}','metin':f'[{t}] {m}'})
    json.dump({'kod':k,'parcalar':P},open(f'/home/claude/aesun/sunucu/tts_kuyruk/{k}.json','w'),ensure_ascii=False,indent=1);print(sum(len(p['metin']) for p in P));print([p['metin'] for p in P if any(c.isdigit() for c in p['metin'])])
