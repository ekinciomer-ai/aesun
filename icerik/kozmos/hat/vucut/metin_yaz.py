import json
def B(no,ad,tr,en,**k):
    d={"no":no,"ad":ad,"sahneler":{f"v{i+1}":{"tr":a,"en":b} for i,(a,b) in enumerate(zip(tr,en))},**k};json.dump(d,open(f'bolum/{no}_{ad}.json','w'),ensure_ascii=False,indent=1)
B("01","sopa",[
["Sopa tek.","Ama deride bıraktığı iz, iki çizgi."],
["Sopa deriye değdiği an, altındaki kan yanlara itilir.","Tam ortadaki damarlar boşalır, ama çoğu sağlam kalır."],
["Asıl hasar kenarda olur.","Orada damarlar aniden gerilir ve yırtılır."],
["Sopa kalkınca kan geri döner.","Ortada damarın içinde akar. İki yanda ise dokuya sızar. İki çizgi böyle doğar."],
["Sonra temizlik ekibi gelir.","Makrofaj denen hücreler, dökülen alyuvarları tek tek yutar."],
["Kan parçalandıkça iz renk değiştirir.","Önce kırmızı ve mor. Sonra yeşil, ardından sarı. En son, demirden kalan kahverengi."],
["Birkaç hafta içinde iz tamamen silinir.","Ama şişlik büyüyorsa ya da ağrı artıyorsa, bekleme, doktora git."]],[
["One stick.","But it leaves two lines."],
["The moment it lands, blood under the stick is squeezed sideways.","The vessels in the middle empty out, but most of them survive."],
["The real damage is at the edges.","There, vessels stretch in an instant, and tear."],
["When the stick lifts, the blood rushes back.","In the middle it stays inside the vessels. On both sides, it leaks out. That's your two lines."],
["Then the cleanup crew arrives.","Cells called macrophages swallow the spilled red blood cells, one by one."],
["As the blood breaks down, the bruise changes color.","Red and purple first. Then green, then yellow. And finally brown, from leftover iron."],
["Within a few weeks, the mark is gone.","But if the swelling grows, or the pain gets worse, don't wait. See a doctor."]])
B("02","gunes",[
["Güneş kremi bir duvar değil.","Işığı yakalayan bir tuzak."],
["Güneşten iki tür morötesi ışın gelir.","U V B üst deride durur. U V A ise çok daha derine iner."],
["U V B hücrenin içindeki D N A'ya çarpar.","Yan yana iki basamak birbirine yapışır. Yanlış onarılırsa, hata kalıcı olur."],
["Krem sürdüğünde, derinin üstünde ince bir film oluşur.","Filtre molekülleri ışını yutar ve onu zararsız ısıya çevirir."],
["Peki beyaz, mineral kremler?","Onlar da ayna gibi çalışmaz. Çinko oksit de ışının çoğunu yutar."],
["Otuz faktör, U V B'nin yüzde doksan yedisini tutar.","Ama ince sürersen, bu koruma hızla düşer."],
["Ter ve havlu bu filmi bozar.","O yüzden iki saatte bir yenile."]],[
["Sunscreen isn't a wall.","It's a trap for light."],
["The sun sends two kinds of ultraviolet light through the air.","UVB stops near the surface. UVA goes much deeper."],
["UVB hits the DNA inside your cells.","Two neighboring steps get stuck together. If the repair goes wrong, the mistake stays."],
["Put on sunscreen, and a thin film forms on top.","Filter molecules swallow the light, and turn it into harmless heat."],
["What about white, mineral sunscreen?","It doesn't work like a mirror either. Zinc oxide absorbs most of the light too."],
["SPF thirty stops ninety-seven percent of UVB.","But spread it thin, and that protection drops fast."],
["Sweat and towels break the film.","So put it on again every two hours."]])
B("03","kursun",[
["Kurşun dokuya girince, sadece kendi genişliğinde bir delik açmaz.","Asıl olay bir göz kırpmasından çok daha kısa sürer."],
["Kurşun, önündeki dokuyu ezerek ilerler.","Geride kalan bu dar yola kalıcı boşluk denir."],
["Aynı anda doku yanlara savrulur.","Birkaç milisaniye için, kurşundan kat kat geniş bir boşluk açılır. Sonra geri kapanır."],
["Kas ve akciğer esnektir.","Lastik gibi gerilir ve çoğunlukla geri döner."],
["Karaciğer ise esneyemez.","Aynı gerilme onu çatlatır. Yani sonucu, kurşunun nereye geldiği belirler."],
["Kurşun yan dönerse, daha çok dokuya çarpar.","Enerjisini daha hızlı bırakır ve yol genişler."],
["En büyük tehlike kan kaybıdır.","Yaraya sıkıca bastır ve hemen yüz on ikiyi ara."]],[
["A bullet doesn't just punch a hole its own size.","The real event is over far faster than a blink."],
["As it moves, the bullet crushes the tissue in front of it.","The narrow path it leaves is called the permanent cavity."],
["At the same time, tissue is thrown outward.","For a few milliseconds, a space many times wider than the bullet opens. Then it snaps shut."],
["Muscle and lung are elastic.","They stretch like rubber, and mostly spring back."],
["The liver can't stretch.","The same push cracks it. So where a bullet lands decides what happens."],
["If the bullet turns sideways, it hits more tissue.","It dumps its energy faster, and the path gets wider."],
["The biggest danger is blood loss.","Press hard on the wound, and call emergency services right away."]])
B("04","kemik",[
["Kırılan kemik, yara izi bırakmadan iyileşebilir.","Çünkü vücut onu yapıştırmaz, yeniden inşa eder."],
["Kırılma anında kemiğin damarları da kopar.","Kan boşluğa dolar ve pıhtılaşır. Bu pıhtı, inşaatın ilk iskelesidir."],
["Savunma hücreleri kırıntıları temizler.","Yeni damarlar pıhtının içine doğru uzanır."],
["Sonra kıkırdaktan yumuşak bir köprü kurulur.","İki ucu tutar, ama henüz yük taşıyamaz."],
["Kemik yapan hücreler köprüye mineral döker.","Kıkırdak yavaş yavaş sert kemiğe dönüşür."],
["Bu yeni kemik kalın ve kabadır.","Kemik yiyen hücreler fazlayı kazır, diğerleri düzgünce yeniden örer."],
["Bu son düzeltme aylar, hatta yıllar sürer.","Alçının işi de bu: kemik kendini onarırken uçları kıpırdatmamak."]],[
["A broken bone can heal without a scar.","Because your body doesn't glue it. It rebuilds it."],
["When a bone snaps, its blood vessels snap too.","Blood fills the gap and clots. That clot is the first scaffold."],
["Defense cells clear away the debris.","New blood vessels grow into the clot."],
["Then a soft bridge of cartilage forms.","It holds the two ends, but it can't carry weight yet."],
["Bone-building cells pour minerals into the bridge.","Slowly, the cartilage turns into hard bone."],
["This new bone is thick and rough.","Bone-eating cells carve away the extra, while others rebuild it neatly."],
["That final polish takes months, even years.","And that's what a cast is for: keeping the ends still while the bone repairs itself."]])
