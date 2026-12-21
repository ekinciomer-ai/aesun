# Kullanım: python3 bolumler.py <AD> ; metin, etiket, kurulum sırası ve kamera tek yerde
import json,os,sys,subprocess
AD=sys.argv[1];KIR,SAR,MAV,YES,KOY,MOR=(214,70,56),(214,146,22),(38,110,190),(46,140,88),(28,32,46),(108,88,178)
E=lambda y,p,dx,dy,r,b,s=None:[y,p,dx,dy,r,b,s]
S=lambda i,m,*et:{'ad':f's{i:02d}','metin':m,'cekim':[{'g':'0','etiket':list(et)}]}
HEP='yol cizgi kald sagac gobek kopru yaya tren apart ofis villa okul lise kultur hastane itfaiye meydan cami carsi park stad orman sanayi ges aritma istasyon ciftlik bag bahce tarla sera kagac ruzgar'.split()
SU={'yol':2.6,'villa':2.4,'apart':2.4,'bag':2.4,'bahce':2.4,'orman':2.0,'kagac':2.4,'sagac':2.0,'ges':2.2,'carsi':2.0}
def uzun():
    B=[
    S(1,'Bir şehir nasıl olmalı? Bugün, küçük bir şehri sıfırdan kuruyoruz. Yolları, köprüleri, okulları, hastanesi, çiftlikleri ve bağlarıyla. Bakalım sen bizim gibi mi düşünüyorsun?'),
    S(2,'Önce yer seçelim. Şehirlerin çoğu, suyun yanında doğar. Bizim şehrin ortasından da bir nehir geçiyor. Ama dikkat! Evleri nehrin dibine koymuyoruz. Kıyıyı yeşil bırakıyoruz. Nehir taşarsa, su salona değil, parka dolsun.',E('NEHİR',[-60,-1,104],0,-120,MAV,'nehir'),E('YEŞİL KIYI',[60,3,86],0,-130,YES,'yeşil')),
    S(3,'Şimdi yollar. Ana cadde, şehri boydan boya geçiyor. Ara sokaklar ona bağlanıyor. Sokaklar birbirine bağlı olunca, trafik tek yere yığılmaz. Bir yol kapansa, yandaki sokaktan dolaşırsın.',E('ANA CADDE',[0,0,-45],150,-90,KIR,'Ana'),E('ARA SOKAK',[-84,0,-45],-120,-100,MAV,'Ara')),
    S(4,'Karşıya geçmek için, iki köprü. Büyük olan, araçlar için. Küçük olan, yayalar ve bisikletler için. Neden iki tane? Çünkü tek köprü bozulursa, şehir ikiye bölünür.',E('ARAÇ KÖPRÜSÜ',[0,16,104],120,-60,KIR,'Büyük'),E('YAYA KÖPRÜSÜ',[-126,4,88],0,-120,YES,'Küçük')),
    S(5,'Merkeze yakın yerde, apartmanlar. Altlarında dükkânlar var. Kenara doğru, binalar alçalıyor. Bahçeli evler başlıyor. Böylece kimi işine yürüyerek gidiyor, kimi bahçesinde domates yetiştiriyor.',E('APARTMANLAR',[-26,27,-24],0,-70,KIR,'apartmanlar.'),E('DÜKKÂNLAR',[-54,3,-14],-60,130,SAR,'dükkânlar'),E('BAHÇELİ EVLER',[-126,10,-126],0,-90,YES,'Bahçeli')),
    S(6,'Okullar, mahallenin içinde. Türkiye’deki planlama kuralına göre, ilkokul en fazla 500 metre, ortaokul bin metre uzakta olmalı. Yani okul yolu, servis yolu değil, yürüyüş yolu olmalı.',E('İLKOKUL',[-126,8,20],0,-80,SAR,'Okullar,'),E('500 m',[-126,0,-58],0,-60,KIR,'500'),E('ORTAOKUL',[-210,8,-60],0,-80,MAV,'ortaokul')),
    S(7,'Hastane neden meydanın ortasında değil? Çünkü ambulans, kalabalığa takılmamalı. Onu geniş yolun üstüne koyuyoruz. Acil girişi ayrı. Çatısında helikopter pisti var. İtfaiye de hemen yanında.',E('HASTANE',[126,25,-38],0,-60,MAV,'Hastane'),E('ACİL GİRİŞ',[126,3,-26],60,150,KIR,'Acil'),E('HELİKOPTER PİSTİ',[126,24,-38],190,-70,SAR,'helikopter'),E('İTFAİYE',[196,10,-50],0,-90,KIR,'İtfaiye')),
    S(8,'Her şehrin bir kalbi olur. Bizimki, bu meydan. Belediye, kütüphane, çarşı, hepsi burada. Cami, birkaç sokak ötede. Arabalar dışarıda kalıyor. İnsanlar buluşuyor, çocuklar koşuyor.',E('BELEDİYE',[30,22,22],0,-50,KIR,'Belediye,'),E('KÜTÜPHANE',[64,12,26],90,-90,MAV,'kütüphane,'),E('ÇARŞI',[126,4,48],0,120,SAR,'çarşı,')),
    S(9,'Dünya Sağlık Örgütü öneriyor: Her evin 300 metre yakınında, en az yarım hektar yeşil alan olsun. Yarım hektar, bir futbol sahasının yaklaşık üçte ikisi. Bizde hem park var, hem koru, hem de stadyum.',E('PARK',[-42,2,40],0,-120,YES,'yeşil'),E('300 m',[-42,0,-26],0,-60,KIR,'300'),E('STADYUM',[42,12,-210],0,-80,KIR,'stadyum.'),E('KORU',[-42,8,-210],0,-80,YES,'koru,')),
    S(10,'Nehrin karşısı, üretim yeri. Hayvan çiftliği şehre yakın, ama evlerin dibinde değil. Rüzgârı da hesaba katıyoruz ki, koku evlere gelmesin. Süt sabah sağılıyor, öğlene çarşıda oluyor.',E('AHIR',[36,11,158],0,-80,KIR,'çiftliği'),E('SÜT İNEKLERİ',[70,2,192],0,140,KOY,'Süt'),E('YEM SİLOSU',[52,13,152],140,-60,MAV,'yakın,')),
    S(11,'Güneye bakan yamaç, bağların. Düzlükte meyve bahçeleri, tarlalar ve seralar var. Kuralımız basit: Kötü toprağa ev, iyi toprağa ekin. Çünkü beton dökülen tarla, kolay kolay geri gelmez.',E('BAĞ',[-205,10,180],0,-120,MOR,'bağların.'),E('MEYVE BAHÇESİ',[-75,4,176],0,-110,KIR,'meyve'),E('SERA',[290,5,170],0,-90,YES,'seralar'),E('TARLA',[200,1,178],0,-120,SAR,'tarlalar')),
    S(12,'Fabrikalar evlerden uzakta, tren yolunun yanında. Elektrik, güneş tarlasından ve rüzgâr türbinlerinden geliyor. Arıtma tesisi ise, nehrin aşağısında. Kirli su temizleniyor, sonra nehre dönüyor.',E('FABRİKA',[204,14,-134],0,-70,SAR,'Fabrikalar'),E('GÜNEŞ TARLASI',[126,2,-210],0,-90,MAV,'güneş'),E('ARITMA',[316,3,52],0,-100,YES,'Arıtma'),E('TREN',[262,1,-30],110,90,KOY,'tren')),
    S(13,'Ve akşam olunca, ışıklar yanıyor. İşte bizim küçük şehrimiz. Okulu yürüme mesafesinde, sofrası yakında, suyu temiz. Peki sence eksik olan ne? Yoruma yaz, bir sonraki bölümde onu da ekleyelim.')]
    def plan(w,b,son):
        k={a:-99 for a in HEP}
        # açılışta şehir tamam, 1.bölüm sonunda sıfırlanır (B ile)
        k.update(kagac=b(2)+.4,yol=b(3)+.2,cizgi=b(3)+2.0,kald=b(3)+3.2,gobek=b(3)+2.4,sagac=b(3)+4.2,kopru=w(4,'iki')-.2,yaya=w(4,'Küçük')-.4,apart=b(5)+.1,ofis=b(5)+1.0,villa=w(5,'Bahçeli')-.8,okul=b(6)-.1,lise=w(6,'ortaokul')-.5,kultur=w(6,'Yani'),hastane=b(7)-.1,itfaiye=w(7,'İtfaiye')-.5,meydan=b(8)-.1,carsi=w(8,'çarşı')-.7,cami=w(8,'Cami')-.6,
         park=b(2)+7.2,orman=w(9,'koru')-.7,stad=w(9,'stadyum')-.8,ciftlik=b(10)+.1,bag=b(11)-.1,bahce=w(11,'meyve')-.6,tarla=w(11,'tarlalar')-.5,sera=w(11,'seralar')-.6,sanayi=b(12)-.1,tren=w(12,'tren')-.5,istasyon=w(12,'tren')+.2,ges=w(12,'güneş')-.4,ruzgar=w(12,'rüzgâr')-.4,aritma=w(12,'Arıtma')-.5)
        kam=[[0,0,0,30,560,34,34],[b(2)-1.2,0,0,20,640,6,42],
         [b(2)+.6,0,0,95,470,4,34],[w(2,'dikkat'),-10,0,84,330,14,36],[b(3)-.4,-20,0,66,260,20,38],
         [b(3)+1.8,0,0,-40,560,10,52],[w(3,'Sokaklar'),-20,0,-50,430,4,56],[b(4)-.4,-30,0,-40,420,-6,54],
         [w(4,'Büyük')-.2,2,3,102,150,42,28],[w(4,'Küçük')-.3,-6,3,102,150,34,28],[w(4,'Küçük')+1.0,-124,2,104,140,24,30],[w(4,'Neden')+.3,-118,2,102,160,18,32],[b(5)-.4,-64,0,96,360,10,34],
         [b(5)+1.2,-36,8,-32,210,24,34],[w(5,'Kenara')-.2,-44,8,-36,220,16,34],[w(5,'Bahçeli')+.4,-160,4,-150,290,18,40],[b(6)-.4,-150,3,-150,250,10,42],
         [b(6)+1.2,-126,3,24,180,24,38],[w(6,'500')+.4,-126,0,0,330,16,50],[w(6,'ortaokul')+.3,-170,2,-10,300,10,44],[b(7)-.4,-160,2,0,280,4,42],
         [b(7)+1.3,126,8,-34,190,30,33],[w(7,'Acil')+.5,126,8,-30,130,16,30],[w(7,'helikopter')+.6,126,16,-38,120,8,44],[w(7,'İtfaiye')+.4,184,4,-40,170,20,36],[b(8)-.4,180,4,-40,165,14,36],
         [b(8)+1.2,44,5,34,160,28,34],[w(8,'çarşı')+.5,84,3,36,230,20,38],[w(8,'Cami')+.5,-30,6,-112,190,22,36],[w(8,'Arabalar')+.5,44,2,46,120,12,34],[b(9)-.4,44,2,46,108,4,34],
         [b(9)+1.3,-42,2,36,180,14,42],[w(9,'Yarım')+.2,-40,0,0,350,10,48],[w(9,'koru')+.2,-4,3,-200,260,14,40],[b(10)-.4,0,3,-196,240,8,38],
         [b(10)+1.4,66,3,172,200,18,36],[w(10,'Süt')+.3,78,2,186,110,8,34],[b(11)-.4,78,2,188,100,0,34],
         [b(11)+1.3,-196,6,184,190,16,32],[w(11,'meyve')+.7,-84,2,176,180,12,38],[w(11,'tarlalar')+.7,232,1,170,270,8,40],[w(11,'Kuralımız')+.4,220,1,170,280,2,42],[b(12)-.4,60,0,170,470,4,40],
         [b(12)+1.2,214,4,-150,260,26,36],[w(12,'güneş')+.4,130,2,-205,190,16,36],[w(12,'rüzgâr')+.8,60,18,-290,330,6,26],[w(12,'Arıtma')+.6,312,1,54,170,-10,36],[b(13)-.4,306,1,56,176,-18,36],
         [b(13)+2.4,30,2,10,330,18,34],[w(13,'Peki'),0,0,24,520,26,36],[son,0,0,28,600,34,38]]
        T0=b(2)-1.0
        return dict(kat=k,kam=kam,gece=w(13,'ışıklar')-.5,sifir=T0,trn=0,hal=[[w(6,'500')-.1,-126,40,125,2.6],[w(9,'300')-.1,-42,40,100,2.6]],amb=b(7)+2.2,
          ef=[[b(3)+.2,8,.12],[w(4,'iki'),3,.1],[w(4,'Küçük')-.4,4,.1],[b(5)+.1,14,.1],[w(5,'Bahçeli')-.8,12,.1],[b(6),6,.1],[w(6,'ortaokul')-.5,5,.1],[b(7),7,.1],[b(8),7,.1],[w(8,'çarşı')-.7,10,.08],[w(9,'koru')-.7,10,.07],[b(10),8,.1],[b(11),10,.09],[w(11,'meyve')-.6,10,.08],[b(12),6,.1],[w(12,'güneş')-.4,12,.06],[w(12,'rüzgâr')-.4,6,.12],[w(12,'Arıtma')-.5,4,.12]],gum=[T0])
    return 1,B,plan
def nehir():
    B=[S(1,'Nehir kenarında ev... Kulağa ne güzel geliyor, değil mi?',E('NEHİR',[-70,-1,104],60,120,MAV,'Nehir')),
    S(2,'Ama bir gün, çok yağmur yağar. Nehir yükselir. Ve taşar! Su, gidecek yer arar.',E('TAŞKIN',[-42,1,60],0,-150,KIR,'taşar!')),
    S(3,'O yer, senin salonun olmasın! Bu yüzden kıyıya ev değil, park koyuyoruz.',E('TAŞKIN PARKI',[-42,2,44],0,-190,YES,'park')),
    S(4,'Normal günlerde, çocuklar burada oynar. Taşkında ise park suyu tutar, evler kuru kalır. Su çekilince, hayat kaldığı yerden devam eder.',E('EVLER KURU',[-26,24,-24],0,-80,MAV,'evler')),
    S(5,'Arsa alırken manzaraya değil, önce suyun yoluna bak. Sen nehir kenarında yaşar mıydın?')]
    def plan(w,b,son):
        t=w(2,'Nehir')-.1
        return dict(kat={'park':-99},tas=[[t,t+3.2,b(4)-1.7],[w(4,'Taşkında')-1.0,w(4,'Taşkında')+.9,w(4,'çekilince,')-.9]],kam=[[0,-40,0,96,250,30,30],[b(2)-.2,-44,0,86,220,22,30],[w(2,'taşar!')+.4,-42,0,62,200,12,34],[b(3)-.2,-42,0,56,190,6,36],[w(3,'park')+.6,-42,0,44,230,2,44],[b(4)+.2,-42,1,40,210,10,40],[w(4,'evler')+.3,-40,5,10,300,16,40],[b(5)-.3,-40,2,30,260,22,40],[son,-20,2,40,400,30,36]],gum=[t,w(4,'Taşkında')-1],ef=[[w(3,'park')-.2,5,.09]])
    return 0,B,plan
def hastane():
    B=[S(1,'Hastane, neden şehrin tam ortasında olmamalı?',E('HASTANE',[126,25,-38],0,-90,MAV,'Hastane,')),
    S(2,'Çünkü meydan kalabalık. Pazar kurulur, trafik durur. Ambulans için, her dakika önemli.',E('MEYDAN',[42,2,48],0,-150,SAR,'meydan')),
    S(3,'O yüzden hastaneyi, geniş yolun üstüne koyuyoruz. Ambulans hiç meydana girmeden, doğrudan acile varıyor.',E('GENİŞ YOL',[70,0,0],-60,190,KIR,'geniş'),E('ACİL',[126,3,-26],60,190,KIR,'acile')),
    S(4,'Çatıda helikopter pisti. Yanında itfaiye. Etrafında da ağaçlar var, çünkü hastaya sessizlik lazım.',E('HELİKOPTER PİSTİ',[126,24,-38],0,-150,SAR,'helikopter'),E('İTFAİYE',[196,10,-50],0,-120,KIR,'itfaiye.'),E('AĞAÇ PERDESİ',[100,5,-26],0,220,YES,'ağaçlar')),
    S(5,'Senin evine en yakın hastane, kaç dakika uzakta?')]
    def plan(w,b,son):
        return dict(kat={'hastane':-99,'itfaiye':w(4,'itfaiye')-.7},amb=w(3,'Ambulans')-1.2,kam=[[0,126,8,-34,260,34,32],[b(2)-.3,122,8,-30,230,24,34],[b(2)+.9,60,2,44,250,16,42],[b(3)-.4,64,2,40,240,8,42],[w(3,'Ambulans'),74,1,-2,250,14,44],[w(3,'acile')+.3,120,6,-26,230,22,36],[w(4,'pisti')+.1,126,16,-38,190,12,46],[w(4,'itfaiye')+.4,184,4,-40,260,18,40],[w(4,'ağaçlar')+.2,124,6,-30,240,28,38],[son,110,2,-30,420,36,38]],ef=[[w(4,'itfaiye')-.7,5,.1]])
    return 0,B,plan
def ciftlik():
    B=[S(1,'Sabah içtiğin süt, nereden geliyor? Gel, şehrin karşı kıyısına geçelim.',E('ŞEHİR',[0,30,-40],0,-60,KIR,'şehrin')),
    S(2,'Burası hayvan çiftliği. İnekler ve koyunlar burada. Silolarda yem, balyalarda saman var.',E('AHIR',[36,11,158],-40,-110,KIR,'hayvan'),E('İNEKLER',[70,2,192],-60,190,KOY,'İnekler'),E('YEM SİLOSU',[52,13,152],90,-120,MAV,'Silolarda')),
    S(3,'Yamaçta bağlar. Güneye bakıyor, çünkü üzüm güneş ister. Basamaklar ise, yağmurda toprağın kaymasını önler.',E('BAĞ',[-205,10,180],0,-190,MOR,'bağlar.'),E('TERAS',[-180,4,203],60,190,SAR,'Basamaklar')),
    S(4,'Aşağıda elma ve portakal. İlerideyse tarlalar ve seralar.',E('MEYVE BAHÇESİ',[-75,4,176],0,-200,KIR,'elma'),E('TARLA',[200,1,178],-60,-190,SAR,'tarlalar'),E('SERA',[290,5,170],0,-150,YES,'seralar.')),
    S(5,'Köprüyü geç, beş dakikada çarşıdasın. İyi şehir, sofrasını yakınında kurar. Sen şehirde mi yaşardın, çiftlikte mi?',E('ÇARŞI',[126,4,48],0,-150,SAR,'çarşıdasın.'))]
    def plan(w,b,son):
        return dict(kat={},kam=[[0,20,2,40,420,24,36],[b(2)-.5,30,2,130,330,18,34],[b(2)+.8,62,3,172,230,20,36],[b(3)-.4,66,2,184,170,8,38],[b(3)+1.2,-200,6,184,240,18,34],[b(4)-.4,-196,6,186,200,10,34],[b(4)+1.0,-78,2,176,220,12,42],[w(4,'tarlalar')+.7,230,1,172,300,8,42],[b(5)-.3,226,1,172,300,2,42],[w(5,'çarşıdasın.')-.1,110,2,60,260,16,40],[w(5,'Sen')-.2,40,2,100,360,22,36],[son,20,2,90,460,30,34]],ef=[])
    return 0,B,plan
yat,B,plan={'uzun':uzun,'nehir':nehir,'hastane':hastane,'ciftlik':ciftlik}[AD]()
if len(sys.argv)>2: # seslendirme işi
    ton=['heyecan','anlatici','vurgu','anlatici','soru'];sy={'500':'beş yüz','300':'üç yüz'}
    P=[]
    for i,s in enumerate(B):
        m=s['metin']
        for a,c in sy.items():m=m.replace(a,c)
        t='heyecan' if i==0 else 'sakin' if i==len(B)-1 else 'anlatici'
        P.append({'ad':s['ad'],'metin':f'[{t}] '+m})
    json.dump({'kod':sys.argv[2],'parcalar':P},open(f'{sys.argv[2]}.json','w'),ensure_ascii=False,indent=1);raise SystemExit
json.dump({'yer':'','sahne':B},open(f'bolum_{AD}.json','w'),ensure_ascii=False)
subprocess.check_call([sys.executable,'zaman.py'],env={**os.environ,'AD':AD},stdout=subprocess.DEVNULL)
T=json.load(open(f'{AD}.json'));s0=[c['b'] for c in T['cekim']]+[T['sure']];K=[w for g in T['altyazi'] for w in g['k']]
def w(i,k):
    for x in K:
        if s0[i-1]-.05<=x['b']<s0[i]+.05 and x['k'].lower().replace('i̇','i').startswith(k.lower().replace('i̇','i')):return x['b']
    raise SystemExit(('yok',i,k))
Z=plan(w,lambda i:s0[i-1],T['sure']);Z['sure_']=SU
kam=Z['kam']
for a,b in zip(kam,kam[1:]):assert b[0]>a[0]+.02,('kamera sırası',a,b)
T['Z']=Z;T['yatay']=yat;json.dump(T,open(f'{AD}.json','w'),ensure_ascii=False,indent=1);print(AD,round(T['sure'],1),[round(x,1) for x in s0])
