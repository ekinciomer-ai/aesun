import json
C=[
("[gizem]","Termosifonunun içinde kendini feda eden bir çubuk var."),
("[vurgu]","O bitince tankın çürümeye başlar."),
("[heyecan]","İşte nasıl."),
("[anlatici]","Soğuk su tankın dibinden girer."),
("[anlatici]","Alttaki rezistans onu ısıtır."),
("[anlatici]","Isınan su hafifler ve yukarı çıkar."),
("[anlatici]","Musluğu açtığında sıcak su hep tepeden alınır."),
("[sakin]","Bu yüzden sıcak su bir anda soğumaz, yavaş yavaş biter."),
("[anlatici]","Tank çelikten yapılır ve içi cam gibi bir kaplamayla kaplanır."),
("[vurgu]","Ama kaplamada mutlaka minicik çatlaklar olur."),
("[anlatici]","Sıcak su çeliği oradan paslandırmak ister."),
("[gizem]","İşte magnezyum çubuk burada devreye girer."),
("[anlatici]","Magnezyum çelikten çok daha kolay aşınır."),
("[anlatici]","Su, çeliğe dokunmadan önce onu yer."),
("[vurgu]","Tank yerine o erir."),
("[gizem]","İşin garip tarafı şu."),
("[anlatici]","Bu çubuğun bir ömrü var."),
("[anlatici]","Suyun sertliğine göre birkaç yılda tükenir."),
("[ciddi]","Tükendiğinde sıra tanka gelir."),
("[gizem]","En tuhafı, ısınırken emniyet ventilinden su damlaması normaldir."),
("[anlatici]","Su ısınınca genleşir, fazlası oradan çıkar."),
("[ciddi]","O ventili asla tıkama."),
("[anlatici]","Kireç de rezistansı bir battaniye gibi sarar ve daha çok elektrik yakar."),
("[sakin]","Yılda bir, bir ustaya anot çubuğunu ve kireci kontrol ettir."),
("[anlatici]","Tankını koruyan şey, kendini eriten bir çubuk."),
("[vurgu]","İşte böyle."),
]
json.dump(C,open('cumleler.json','w'),ensure_ascii=False)
parca=[];plan=[]
for i,(t,m) in enumerate(C):
  for k in range(2): parca.append(f"{t} {m}"); plan.append(i)
json.dump(plan,open('vox_plan.json','w'))
j={"ad":"kozmos_termosifon_tr","ses":"cb_charon","hiz":1.0,"oto_ton":False,"dil":"tr","metin":" [dur 1.4] ".join(parca)}
json.dump(j,open('/home/claude/aesun/sunucu/vox_kuyruk/kozmos_termosifon_tr.json','w'),ensure_ascii=False,indent=1)
print(len(plan), sum(len(m) for _,m in C))
