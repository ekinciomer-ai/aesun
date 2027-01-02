# Günlük bölüm üreteci: bolumler_<..>.json → vm<N>/V*.wav kırpma, tl/mit<N>_tl.json, scene.html'e renderMit<N>
# Kullanım: AESUN=... python3 gen_gunluk.py bolumler_mit25_27.json [N ...]
import json,sys,os,re,subprocess
import mk_tl,mk_ep
AESUN=os.environ.get('AESUN','/home/claude/aesun')
mk_tl.DISP.update({'altı ay':'6 ay','on üç bin yedi yüz on iki lira':'13.712 lira','on bin altı yüz elli iki lira':'10.652 lira','On bin altı yüz elli iki lira':'10.652 lira','yirmi yedi bin beş yüz seksen iki lira':'27.582 lira','beş bin beş yüz on altı lira':'5.516 lira','sekiz bin dokuz yüz elli beş lirayı':'8.955 lirayı','yüzde yüz':'%100','on metre':'10 metre','on ay':'10 ay','üç ay':'3 ay','iki bin beş yüz lira':'2.500 lira','iki virgül altmış dört promil':'2,64 promil','bir yıl bir ay on gün':'1 yıl 1 ay 10 gün','altmış dokuz bin altı yüz on yedi lira':'69.617 lira','yedi bin beş yüz lira':'7.500 lira','on altı bin liralık':'16.000 liralık','yüzde yirmi beş':'%25','on iki bin lira':'12.000 lira','dört bin lira':'4.000 lira','Üç kişi':'3 kişi','on sekiz bin iki yüz lira':'18.200 lira','iki yıl altı ay':'2 yıl 6 ay','İki yıl altı ay':'2 yıl 6 ay','yüzde beş':'%5','yüzde yirmi':'%20','doksan sekiz bin seksen dokuz lira':'98.089 lira','sekiz yaşındaki':'8 yaşındaki','yüzde seksen':'%80','elli beş bin altı yüz kırk altı lira':'55.646 lira','elli bin lira':'50.000 lira','Yirmi iki buçuk metre':'22,5 metre','bir yıl 10 ay on beş gün':'1 yıl 10 ay 15 gün','on üç bin altı yüz lira':'13.600 lira','yüz on bin lirayı':'110.000 lirayı','on bir bin altı yüz doksan altı lira':'11.696 lira','on bin sekiz yüz kırk sekiz lira':'10.848 lira','yüz metre':'100 metre','on yedi bin liralık':'17.000 liralık','dokuz bin yüz lira':'9.100 lira','yedi bin dokuz yüz liralık':'7.900 liralık','Yedi bin dokuz yüz liralık':'7.900 liralık'})
mk_tl.DISP.update({'dört bin beş yüz lira':'4.500 lira','otuz beş günlük':'35 günlük','otuz beş gün':'35 gün','beş gün':'5 gün','altı yüz elli lira':'650 lira','yetmiş yedi bin yedi yüz yirmi iki lira':'77.722 lira','dört yıl beş ay on gün':'4 yıl 5 ay 10 gün'})
mk_tl.DISP.update({'bir yıl sekiz ay':'1 yıl 8 ay','Hız sınırı elli':'Hız sınırı 50','dört bisikletli':'4 bisikletli','üç yüz yirmi bin altı yüz yirmi dokuz lira':'320.629 lira','üç yüz yetmiş bir bin dört yüz doksan dört lira':'371.494 lira','otuz bin lira':'30.000 lira'})
mk_tl.DISP.update({'bir yıl dört ay':'1 yıl 4 ay','Ehliyeti de bir yıl':'Ehliyeti de 1 yıl','yirmi beş bin sekiz yüz üç lira':'25.803 lira','on bin dokuz yüz yetmiş yedi lirası':'10.977 lirası','on bin altı yüz seksen bir lirayı':'10.681 lirayı','on beş yirmi metre':'15-20 metre','iki yüz on altı bin sekiz yüz elli sekiz lira':'216.858 lira','yetmiş beş bin lira':'75.000 lira'})
mk_tl.DISP.update({'yirmi dört bin üç yüz lira':'24.300 lira','üç yıl':'3 yıl','yüzde elliyle':'%50 ile','yüzde otuz beş':'%35','yüzde on beş':'%15','kırk dokuz bin elli yedi lira':'49.057 lira','bin beş yüz lira':'1.500 lira','altı bin lira':'6.000 lira','Dört kişi':'4 kişi','dört kişinin':'4 kişinin','üç kişi':'3 kişi'})
mk_tl.DISP.update({'yirmi bir bin iki yüz lira':'21.200 lira','dört ay':'4 ay','üç virgül sıfır iki promil':'3,02 promil','dört kişi':'4 kişi','yüz elli bir bin lira':'151.000 lira','yüzde altmış':'%60','yüzde kırk':'%40','yirmi beşer bin lira':"25.000'er lira"})
mk_tl.DISP.update({'yüz iki bin yedi yüz otuz dokuz lira':'102.739 lira','yirmi bin lira':'20.000 lira','beş bin lira':'5.000 lira','yüzde yetmiş beş':'%75','dokuz bin altı yüz liralık':'9.600 liralık','yedi bin iki yüz lirasını':'7.200 lirasını'})
mk_tl.DISP.update({'Dokuz bin altı yüz liralık':'9.600 liralık','Sekiz bin altı yüz seksen üç lira':'8.683 lira','sekiz bin altı yüz seksen üç lira':'8.683 lira','bin lira manevi':'1.000 lira manevi','beş bin beş yüz altmış altı lira':'5.566 lira'})
mk_tl.DISP.update({'iki yıl':'2 yıl','on beş bin iki yüz lira':'15.200 lira','yirmi bir bin dört yüz yirmi yedi lira':'21.427 lira','yirmi dört bin dört yüz yirmi yedi lira':'24.427 lira','üç bin lira':'3.000 lira','yüzde yetmiş':'%70','yüzde otuz':'%30','yirmi iki bin beş yüz lira':'22.500 lira','on üç bin altı yüz elli lira':'13.650 lira'})
mk_tl.DISP.update({'On iki bin yüz lira':'12.100 lira','on iki bin yüz lira':'12.100 lira','üç bin üç yüz seksen yedi lirayı':'3.387 lirayı','dört yüz altmış dokuz bin lira':'469.000 lira','altmış bin lira':'60.000 lira'})
mk_tl.DISP.update({'Ehliyeti de bir yıl altı ay':'Ehliyeti de 1 yıl 6 ay','Beş yıl altı ay yirmi gün':'5 yıl 6 ay 20 gün','Dokuz bin beş yüz yirmi lirayı':'9.520 lirayı','Doksan bin üç yüz on beş lira':'90.315 lira','on beş bin lira':'15.000 lira','dokuz yaşında':'9 yaşında','on beş bin lira manevi':'15.000 lira manevi'})
mk_tl.DISP.update({'Yüz yetmiş bir bin iki yüz doksan yedi lira':'171.297 lira','On bir bin dokuz yüz altı lira':'11.906 lira','yüz kilometreyle':"100 km'yle",'yüz kilometre':'100 km','Dört yıl beş ay on gün':'4 yıl 5 ay 10 gün','yedi yıl dokuz ay on gün':'7 yıl 9 ay 10 gün','yüz yetmiş bir bin iki yüz doksan yedi lira':'171.297 lira','on bir bin dokuz yüz altı lira':'11.906 lira','yirmi beş bin lira':'25.000 lira','yüzde yetmiş beş':'%75'})
mk_tl.DISP.update({'ehliyeti üç ay':'ehliyeti 3 ay','İki kişi':'2 kişi','üç araç':'3 araç','On yedi bin altı yüz altmış üç liralık':'17.663 liralık','kırk altı bin lira':'46.000 lira','bir yıldan üç yıla':'1 yıldan 3 yıla','yirmi yedi bin sekiz yüz kırk beş liralık':'27.845 liralık','dört ayrı':'4 ayrı','yüzde yüz kusurlu':'%100 kusurlu'})
mk_tl.DISP.update({'altı bin yedi yüz lira':'6.700 lira','otuz gün':'30 gün','sıfır virgül doksan promil':'0,90 promil','yüz on iken':'110 iken','yüz otuzda':"130'da",'on bin beş yüz otuz iki lira':'10.532 lira','iki kişi':'2 kişi'})
mk_tl.DISP.update({'yirmi sekiz bin üç yüz lira':'28.300 lira','ehliyet bir yıl':'ehliyet 1 yıl','on bin yedi yüz otuz sekiz lira':'10.738 lira','on bir bin altı yüz doksan sekiz liranın':'11.698 liranın'})
mk_tl.DISP.update({'dört bin dokuz yüz yirmi beş lira':'4.925 lira','bin sekiz yüz doksan beş lira':'1.895 lira'})
mk_tl.DISP.update({'elli bin altı yüz üç lira':'50.603 lira','yüzde otuzdan':"%30'dan",'on beş bin üç yüz seksen lira':'15.380 lira'})
mk_tl.DISP.update({'altı bin lira':'6.000 lira','sıfır virgül doksan yedi promil':'0,97 promil','altmış yedi bin beş yüz seksen bir lira':'67.581 lira'})
mk_tl.DISP.update({'üç yıl dört ay':'3 yıl 4 ay','yirmi üç bin beş yüz yirmi beş lira':'23.525 lira','On yedi bin altı yüz kırk üç lira':'17.643 lira','otuz sekiz bin lira':'38.000 lira','kırk bin iki yüz doksan dokuz lira':'40.299 lira','üç şeritli':'3 şeritli','da bir yıl el':'da 1 yıl el'})
mk_tl.DISP.update({'altı yıl':'6 yıl','yüz on beş ile yüz yirmi kilometre':'115-120 km','iki kişiye':'2 kişiye','otuz iki bin dokuz yüz yetmiş iki lira':'32.972 lira','yüz elli altı bin dört yüz dört lira':'156.404 lira','üç bin yedi yüz on üç liralık':'3.713 liralık','beş bin lira manevi':'5.000 lira manevi'})
mk_tl.DISP.update({'beş yüz on bin lira':'510.000 lira','yetmiş bin lira':'70.000 lira','onar bin liradan':"10.000'er liradan",'Yedi aile':'7 aile'})
mk_tl.DISP.update({'altı yıl sekiz ay':'6 yıl 8 ay','On beş gün':'15 gün','on beş gün':'15 gün','bin iki yüz lira':'1.200 lira','on sekiz bin lira':'18.000 lira','altmış bir bin liranın':'61.000 liranın','sekizde üç':'sekizde üç (3/8)','yirmi üç bin yüz yirmi sekiz lira':'23.128 lira','sekiz parçaya':'8 parçaya'})
mk_tl.DISP.update({'beş yıl hapse':'5 yıl hapse','yirmi dakikadır':'20 dakikadır','dört bin altı yüz kırk üç lirayı':'4.643 lirayı','yirmi beş bin üç yüz altmış dört lira':'25.364 lira','Yirmi beş bin üç yüz altmış dört lira':'25.364 lira'})
mk_tl.DISP.update({'Yedi bin beş yüz lira':'7.500 lira','beş ay süreyle':'5 ay süreyle','yirmi altı bin sekiz yüz yirmi lira':'26.820 lira','Yirmi altı bin sekiz yüz yirmi lira':'26.820 lira','on dokuz bin dört yüz üç lirayı':'19.403 lirayı','On dokuz bin dört yüz üç liralık':'19.403 liralık'})
mk_tl.DISP.update({'iki virgül on promil':'2,10 promil','on ay hapis':'10 ay hapis','sekiz ay on gün':'8 ay 10 gün','altı aydan iki yıla':'6 aydan 2 yıla','saat dokuz':'saat 21.00','yirmi yedi bin elli sekiz lira':'27.058 lira','yirmi beş bin dört yüz sekiz lira':'25.408 lira','elli dokuz bin dokuz yüz seksen lira':'59.980 lira','Elli dokuz bin dokuz yüz seksen liranın':'59.980 liranın'})
mk_tl.DISP.update({'elli kilometre':'50 km','elliydi':"50'ydi",'dört tekerinden':'4 tekerinden','dört teker':'4 teker','ehliyeti bir yıl':'ehliyeti 1 yıl','Bir kişi':'1 kişi','beş bin':'5.000','on bin lira':'10.000 lira','on bin lira manevi':'10.000 lira manevi','yirmi beş bin lira manevi':'25.000 lira manevi','on beş, yirmi metre':'15-20 metre','elli bin,':'50.000,'})
mk_tl.DISP.update({'bir virgül yetmiş altı promil':'1,76 promil','doksan altı bin lira':'96.000 lira','yirmi dokuz bin iki yüz on bir lira':'29.211 lira','kırk dokuz bin iki yüz on bir lirayı':'49.211 lirayı','dört yüz elli bin lira':'450.000 lira','ehliyeti de iki yıl':'ehliyeti de 2 yıl','Yirmi dokuz bin iki yüz on bir lira':'29.211 lira'})
mk_tl.DISP.update({'iki yıl on bir ay':'2 yıl 11 ay','altı yıl üç ay':'6 yıl 3 ay','yirmi dokuz bin iki yüz seksen dört lira':'29.284 lira','otuz beş bin lira':'35.000 lira','sekiz bin yüz altmış dokuz lira':'8.169 lira','Sekiz bin yüz altmış dokuz liranın':'8.169 liranın','sekiz bin yüz altmış dokuz liranın':'8.169 liranın'})
mk_tl.DISP.update({'dört yıl sekiz ay':'4 yıl 8 ay','bir yıl altı ay':'1 yıl 6 ay','on sekiz yaşından':'18 yaşından','yüz on üç bin beş yüz on dokuz lira':'113.519 lira','iki yüz doksan altı lira':'296 lira','on yedi bin beş yüz doksan lira':'17.590 lira','on yedi bin lira':'17.000 lira','beş yüz doksan lira':'590 lira'})
mk_tl.DISP.update({'yedi metre':'7 metre','on iki bin yedi yüz doksan altı lira':'12.796 lira','sekiz bin lira':'8.000 lira','sekiz bin lira manevi':'8.000 lira manevi','iki yolcu':'2 yolcu'})
mk_tl.DISP.update({'on bir bin iki yüz on beş lira':'11.215 lira','on dört bin iki yüz on beş lira':'14.215 lira','dört yıl iki ay':'4 yıl 2 ay','bir milyon yüz seksen beş bin altı yüz elli dört lira':'1.185.654 lira','yüzde altmış iki':'%62','yüzde sekseni':"%80'i",'yüzde yirmisi':"%20'si",'İki yolcu':'2 yolcu','Bir milyon yüz seksen beş bin altı yüz elli dört lira':'1.185.654 lira'})
mk_tl.DISP=dict(sorted(mk_tl.DISP.items(),key=lambda kv:-len(kv[0])))
def disp(x):
  for a,b in mk_tl.DISP.items(): x=x.replace(a,b)
  return x
def find(caps,a,b,key):
  key=disp(key).lower()
  for i,(s0,s1,t) in enumerate(caps):
    tt=t.replace('<br>',' ').lower()
    if s0>=a-.01 and s0<b and key in tt: return i,s0+(s1-s0)*tt.index(key)/max(1,len(tt))
  raise SystemExit(f'anahtar yok: {key}')
E=json.load(open(sys.argv[1]));sel=[int(x) for x in sys.argv[2:]]
s=open('scene.html').read()
for e in E:
  N=e['N']
  if sel and N not in sel: continue
  os.makedirs(f'vm{N}',exist_ok=True)
  for i in range(1,8):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f"{AESUN}/sunucu/tts_kuyruk/cikti/{e['kod']}__V{i}.mp3",'-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','1',f'vm{N}/V{i}.wav'],check=True)
  tiL=e['tiL']
  def mapf(S,D,T):
    caps=mk_tl.caps_for([p['metin'] for p in json.load(open(f"{AESUN}/sunucu/tts_kuyruk/tamam/{e['kod']}.json"))['parcalar']],S,D)
    _,imp=find(caps,S[2],T['poll'],e['impKey'])
    rw=tiL-2.6
    return {'_imp':imp,'map':[[T['kaza'],1.8],[S[2],tiL-e.get('v3pre',2)],[imp,tiL],[T['poll'],tiL+1.4]],'rwTo':rw,'slowRate':(tiL-.2-rw)/(T['karar']-T['slow'])}
  out=f'tl/mit{N}_tl.json'
  T=mk_tl.build(e['kod'],f'vm{N}',out,mapf,[(1,'x')]*3,[(0,'x')]+[0,1.7])
  C=T['caps'];S=T['_starts']
  cl=[]
  for k,txt in e['clues']:
    i,_=find(C,S[4],T['karar'],k);s0,s1,tx=C[i];tt=tx.replace('<br>',' ');j=tt.lower().index(disp(k).lower())+len(k)+1
    tc=s0+(s1-s0)*j/len(tt) if len(tt)-j>6 else C[min(i+1,len(C)-1)][0]
    cl.append((round(tc+.15-S[4],2),txt))
  rs=[]
  for k,txt in e['reasons']:
    _,t0=find(C,S[5],T['ders'],k);rs.append((round(max(0,t0-S[5]),2),txt))
  _,th=find(C,S[5],T['ders'],e['hukumKey'])
  T=mk_tl.build(e['kod'],f'vm{N}',out,mapf,cl,rs+[round(th-S[5],2),1.7])
  # uzun altyazıyı (>50 karakter) ikiye böl
  NC=[]
  for a,b,tx in T['caps']:
    tt=tx.replace('<br>',' ')
    if len(tt)>50:
      w=tt.split();h=min(range(2,len(w)-1),key=lambda h:abs(len(' '.join(w[:h]))-len(' '.join(w[h:]))));p1,p2=' '.join(w[:h]),' '.join(w[h:]);m=a+(b-a)*len(p1)/len(tt)
      for q,(x0,x1) in [(p1,(a,m)),(p2,(m,b))]:
        ww=q.split();hh=min(range(1,len(ww)),key=lambda h:abs(len(' '.join(ww[:h]))-len(' '.join(ww[h:])))) if len(q)>24 and len(ww)>2 else len(ww)
        NC.append([round(x0,2),round(x1,2),' '.join(ww[:hh])+('<br>'+' '.join(ww[hh:]) if hh<len(ww) else '')])
    else: NC.append([a,b,tx])
  for a_,b_ in e.get('capFix',[]): NC=[[x0,x1,tx.replace(a_,b_)] for x0,x1,tx in NC]  # 29.12: bölüme özel altyazı düzeltmesi
  T['caps']=NC;json.dump(T,open(out,'w'),ensure_ascii=False)
  print(N,'end',round(T['end'],1),'imp',round(T['_imp'],2),'kaza',round(T['kaza'],2),'poll',round(T['poll'],2),'karar',round(T['karar'],2),'ders',round(T['ders'],2))
  # eski bloğu sil (yeniden üretim)
  a=s.find(f"const T{N}=await")
  if a>=0:
    b=s.index("tags.innerHTML=tg;return true};",s.index(f"window.renderMit{N}=",a))+len("tags.innerHTML=tg;return true};");s=s[:a].rstrip('\n')+'\n'+s[b:].lstrip('\n')
  ders=('<div id="card" style="top:20%;opacity:${o}"><div class="hd">MİT ÇÖKTÜ</div><div style="font-size:calc(var(--W)*0.047);font-weight:700;line-height:1.3">'+e['ders1']+
   '</div><div style="margin-top:.8em;padding:.6em .7em;border-radius:10px;background:rgba(52,199,89,.15);border:1px solid #34c759;opacity:${n};font-size:calc(var(--W)*0.042);font-weight:800">'+e['ders2']+'</div></div>')
  s=mk_ep.mk(s,str(N),e['sc'],e['upd'],e['hookNo'],e['hookMain'],'Peki mahkeme<br><span style="color:#ff453a">ne dedi?</span>',e['pollQ'],str(e['opts']),e.get('verdHd','MAHKEMENİN GEREKÇESİ'),e['sonuc'],e['dogru'],ders,'if(t<T'+str(N)+'.kaza){'+e['camKaza']+'}',e['camRest'],e['camKarar'],e.get('chips','').replace('TN','T'+str(N)),e['black'],e['tagsK'],e['tagsS'],src=e['src'],stamp=e.get('stamp'))
  if e.get('kararRest'):  # 28.12: karar bölümünde kaza yavaş çekimde yeniden oynamasın; sahne son (dinlenme) hâlinde dursun
    k0=s.index(f"function lt{N}(");k1=s.index(f"return l2+(t-T{N}.karar)*.15}}",k0)
    s=s[:k1]+f"return T{N}.map[T{N}.map.length-1][1]+3}}"+s[k1+len(f"return l2+(t-T{N}.karar)*.15}}"):]
open('scene.html','w').write(s);print('scene.html yazıldı')
