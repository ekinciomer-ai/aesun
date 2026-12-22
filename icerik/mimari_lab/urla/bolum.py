import json,os,subprocess,sys
D=os.path.dirname(os.path.abspath(__file__));S=json.load(open(f'{D}/metin.json'))
SR=[246,185,59];K=[226,75,60];MV=[63,143,208];Y=[63,157,107];TR=[217,105,74];GR=[52,56,72];MR=[122,106,184]
E={0:[['URLA İSKELE',[-690,12,330],-60,230,K,'Urla',None],['KARANTİNA ADASI',[640,20,-450],-120,-200,Y,'evine',None]],
1:[['DENİZ 0 m',[-300,2,60],40,-210,MV,'Kıyıyı,',2.4],['173 m',[-2140,176,-60],140,-160,TR,'tepeleri',2.6],['75 m',[-1460,78,880],-40,-220,SR,'tepeleri',2.6],['2.903 GERÇEK BİNA',[-600,8,480],60,300,K,'binayı,',None]],
2:[['LİMANTEPE',[-265,8,575],-60,-260,TR,'limanda,',None],['MÖ 4000 · TEMSİLÎ ÇİZİM',[-215,4,480],120,210,GR,'6',None]],
3:[['ZEYTİNYAĞI İŞLİĞİ',None,-60,-300,Y,'zeytinyağı',None],['MÖ 6. YÜZYIL · TEMSİLÎ',None,60,300,GR,'Anadolu',None]],
4:[['KLAZOMENAİ',[-265,8,575],-60,260,TR,'halk',2.2],['ADA',[470,16,-262],40,-230,K,'adaya',None]],
5:[['ANTİK YOL',[200,3,216],140,230,TR,'anlatılır',None],['BUGÜNKÜ YOL',[250,3,157],-140,-240,GR,'bugün',None]],
6:[['KARANTİNA 1865',[680,22,-410],60,-260,K,'karantina',None],['GEMİLER BEKLER',[290,12,-405],-60,280,MV,'burada',None]],
7:[['BALIKÇI LİMANI',[-670,8,330],-40,-260,MV,'balıkçı',2.0],['KUM DENİZİ',[330,3,620],40,-250,SR,'kum',2.2],['ZEYTİNLİKLER',[-1150,40,900],60,-260,Y,'zeytinlikler',None]]}
KZ=json.loads(os.popen(f"cd {D} && node -e \"const s=require('fs').readFileSync('veri.js','utf8');const m=s.match(/\\\"klz\\\":(\\[\\[.*?\\]\\])/)[1];const P=JSON.parse(m);console.log(JSON.stringify([P.reduce((a,q)=>a+q[0],0)/P.length,P.reduce((a,q)=>a+q[1],0)/P.length]))\"").read())
E[3][0][1]=[KZ[0],16,KZ[1]-6];E[3][1][1]=[KZ[0]+26,10,KZ[1]+10]
json.dump({'sahne':[{'ad':f's{i+1:02d}','metin':m,'cekim':[{'g':str(i),'etiket':E[i]}]} for i,(_,m) in enumerate(S)]},open(f'{D}/bolum_urla.json','w'),ensure_ascii=False)
subprocess.check_call([sys.executable,f'{D}/zaman.py'],env={**os.environ,'AD':'urla'},stdout=subprocess.DEVNULL)
T=json.load(open(f'{D}/urla.json'));s=[c['b'] for c in T['cekim']]+[T['sure']]
def w(i,k):
    for g in T['altyazi']:
        for q in g['k']:
            if s[i]-.05<=q['b']<s[i+1] and q['k'].lower().startswith(k.lower()):return q['b']
    raise SystemExit((i,k))
e=s[-1]+1;a=s[1]-.15;g2=min(s[4]+3.8,s[5]-.3);b=w(1,'binayı')-.9;z=s[2]+w(2,'geri')*0+.2;z=w(2,'zamanı')-.1;g8=s[7]-.3
BUG={k:[[-9,a],[b+d,z],[g8+d*.5,0]] for k,d in dict(yol=-.9,kaldirim=-1,serit=-.4,bina=0,binaA=.2,liman=.5,semsiye=.8,tarla=-.4,agac=.4,zeytin=.4,kopru=-.7).items()}
kt=dict(BUG);kt['cam']=[[-9,a],[b+.3,s[4]-.4],[s[6]-.2,0]]
kt['binaA']=[[-9,a],[b+.2,z],[w(6,'karantina')-.4,0]]
kt['koy']=[[z+.7,w(3,'zeytinyağı')+30 if 0 else s[4]+2.2]];kt['mendirek']=[[w(2,'limanda')-.3,s[5]-.2]];kt['sur']=[[w(2,'limanda')+.6,s[4]+2.4]]
kt['islik']=[[s[3]-.1,s[4]+.6]];kt['zey']=[[s[3]-.5,s[5]-.3]];kt['adakent']=[[s[4]+1.2,s[6]-.1]];kt['eskiyol']=[[w(5,'bir')-.6,s[7]-.2]];kt['kopru']=[[-9,a],[b-.7,z],[w(5,'hatta')-.3,0]]
kx,kz=KZ;mid=w(1,'iki' if 0 else '2') if 0 else b
Z=dict(kat=kt,sure_=dict(bina=2.2,yol=2.0,kaldirim=2,serit=2,agac=1.6,zeytin=1.6,koy=1.8,adakent=2.2,eskiyol=2.4,cam=1.4),
 yuk=[[0,1],[a+.1,1],[a+.7,0],[w(1,'tepeleri')-.5,0],[w(1,'tepeleri')+1.0,1]],cizgi=[[0,.75],[a+.6,.75],[a+.7,1],[b-.4,1],[b+.6,.75]],bant=[[0,0],[a,0],[a+.6,1],[b-.2,1],[b+1.2,0]],
 goc=[s[4]+.5,g2,s[5]+1.2],vapur=[w(6,'karantina')-.9,s[7]-.1],yelken=[[-9,z+.2],[g8,e]],arac=[[-9,a],[b+1.6,z],[g8+1,e]],
 gA=[[0,40],[z,40],[z+1.6,-320],[z+1.61,40],[e,40]],gL=[[0,50],[z,50],[s[7],44],[e,30]],
 kam=[[0,-150,0,-60,7600,0,86],[1.1,-150,0,-60,7000,0,84],[s[1]-.5,-80,0,60,3300,14,52],[a+.6,-300,0,150,3700,10,56],[w(1,'tepeleri')-.5,-1000,20,350,3300,40,44],[w(1,'tepeleri')+1.0,-1500,50,520,2900,66,30],[b+1.6,-820,20,440,2300,34,38],[s[2]-.1,-700,10,420,1150,22,38],
  [z+1.5,-300,6,520,620,24,40],[s[3]-.2,-262,6,540,420,34,36],[s[3]+1.1,kx,8,kz,250,30,38],[s[4]-.6,kx,8,kz,190,16,40],[s[4]+.5,-215,6,365,560,14,38],[g2,330,8,-150,700,4,36],[s[5]-.1,420,10,-200,640,-4,38],
  [s[5]+1.2,210,4,200,1000,-34,36],[s[6]-.1,220,4,190,760,-44,34],[s[6]+1.3,450,10,-400,900,-20,36],[w(6,'Gemiyle')-.3,440,10,-400,820,-26,35],[s[7]-.4,350,10,-400,680,-32,34],[s[7]+1.0,-650,8,350,620,20,36],[w(7,'kum')-.2,-620,8,360,560,14,36],[w(7,'kum')+.9,330,4,600,700,24,34],[w(7,'zeytinlikler')-.2,350,4,620,640,18,34],[w(7,'zeytinlikler')+1,-1100,30,860,1300,50,30],[w(7,'Sıradaki'),-1000,30,820,1500,46,32],[s[-1]-.3,-150,0,0,5600,4,66],[e,-150,0,0,5900,0,68]])
Z['ef']=[[a+.7,5,.2],[b,12,.14],[z+.7,8,.15],[s[3],6,.14],[s[4]+1.2,10,.14],[w(5,'bir')-.5,14,.14],[w(6,'karantina')-.3,5,.14],[g8,10,.12]];Z['gum']=[w(1,'tepeleri')-.4,z]
KM=Z['kam']
for i in range(len(KM)-2,-1,-1):
    if KM[i][0]>KM[i+1][0]-.12:KM[i][0]=KM[i+1][0]-.12
T.update(Z=Z,yatay=0);json.dump(T,open(f'{D}/urla.json','w'),ensure_ascii=False,indent=1);print(T['sure'],[round(x,1) for x in s])
