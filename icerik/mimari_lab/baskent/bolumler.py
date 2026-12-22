import json,os,subprocess,sys
from metin import M
ad='bas';D=os.path.dirname(os.path.abspath(__file__));S=M[ad][1]
SR=[246,185,59];K=[226,75,60];MV=[63,143,208];Y=[63,157,107];TR=[217,105,74];GR=[52,56,72];TQ=[47,140,155]
X=lambda i,a=0:i*620+a
E={0:[],1:[['ORDU-BALIK · 744',[X(1,-20),14,0],-60,-230,TR,'Uygurların',None],['420 METRE SUR',[X(1),14,170],60,220,GR,'420',None],['TEMSİLÎ CANLANDIRMA',[X(1,-60),2,60],-20,200,GR,'Uygurların',None],['KAĞAN OTAĞI',[X(1,165),26,128],-30,-240,SR,'sıkıştırılmış',None]],
2:[['BUGÜN 25 m',[X(2),24,0],150,60,GR,'Burana',2.2],['45 m',[X(2),45,0],150,-60,K,'45',None],['BALASAGUN',[X(2,26),8,8],20,260,TQ,'İslamî',None]],
3:[['8 KÖŞELİ YILDIZ',[X(3,-26),14,11],-20,300,TR,'sekiz',None],['44 m',[X(3,-26),44,6],140,-40,K,'44',2.6],['1902 DEPREMİ',[X(3,-26),22,6],170,-60,GR,'1902',None]],
4:[['20 m',[X(4,8),20,2],110,-120,K,'20',2.6],['GÖLGE SAATİ',[X(4,9),.4,13],40,130,SR,'gölge,',None],['KÜLAH YIKILDI',[X(4),28,0],-60,-190,GR,'Külahı',None]],
5:[['4 EYVANLI AVLU',[X(5),2,0],-60,300,TQ,'dört',None],['KUZEY KUBBE 1088',[X(5),24,62],60,240,K,'1088',None],['GÜNEY KUBBE',[X(5),32,-59],80,-180,TR,'tuğla',None]],
6:[['27 m',[X(6),1,13.6],-40,230,K,'27',None],['TURKUAZ KUBBE',[X(6),36,0],90,-170,TQ,'turkuaz',None]],
7:[['İZNİK · 1075',[X(7),13,3],-40,-260,K,'İznik',None]],
8:[['KONYA · 1097',[X(8,-1),12,12],-120,300,TQ,'Konya',2.8],['ORİJİNAL BOY',[X(8,15),50,6],-160,-60,K,'iki',None],['1901 YILDIRIM',[X(8,15),27,6],-170,40,GR,'yıldırım',None]],
9:[['BURSA',[X(9),17,29],-60,280,Y,'Bursa,',2.8],['20 KUBBE',[X(9),20,7],0,-240,K,'20',None]],
10:[['EDİRNE',[X(10),12,67],-60,240,Y,'Edirne',3.0],['TEK KUBBE 31 m',[X(10),45,0],110,-200,K,'tek',None],['MİMAR SİNAN',[X(10,31),50,24],40,150,GR,'Mimar',None]],
11:[['53 m',[X(11),48,-6],120,-170,K,'53',None],['4 FİL AYAĞI',[X(11,14.6),14,8.6],20,330,TR,'dört',None]],
12:[['ANKARA · 13 EKİM 1923',[X(12),20,-16],-40,-260,K,'Ankara',3.4],['ANITKABİR 1944-1953',[X(12),8,-10],40,330,GR,'Anıtkabir',None]],13:[]}
json.dump({'sahne':[{'ad':f's{i+1:02d}','metin':m,'cekim':[{'g':str(i),'etiket':E[i]}]} for i,(_,m) in enumerate(S)]},open(f'{D}/bolum_{ad}.json','w'),ensure_ascii=False)
subprocess.check_call([sys.executable,f'{D}/zaman.py'],env={**os.environ,'AD':ad},stdout=subprocess.DEVNULL)
T=json.load(open(f'{D}/{ad}.json'));s=[c['b'] for c in T['cekim']]+[T['sure']]
def w(i,k):
    for g in T['altyazi']:
        for q in g['k']:
            if s[i]-.05<=q['b']<s[i+1] and q['k'].lower().startswith(k.lower()):return q['b']
    raise SystemExit((i,k))
e=s[-1]+1;sil={};sr={f'g{i}':2.0 for i in range(1,13)};sr.update(d9=1.8,d10=1.2,d11=1.2,d12=1.6,g1=2.4,f11=1.2)
A=9e3
def gel(k,*L):sil[k]=[[-9 if L[0][0]>0 else A,L[0][0]]] if L[0][0]>0 else [];[sil[k].append([L[j-1][1],L[j][0]]) for j in range(1,len(L))];(L[-1][1]<A) and sil[k].append([L[-1][1],0])
h0=s[1]+1.2
B=s[1]-.6 # kanca sonu: hepsi ayakta
gel('g1',(w(1,'Uygurların')-.5,A));gel('g2',(w(2,'45')-.9,A));gel('g3',(w(3,'sekiz')-1.0,A) if 0 else (w(3,'44')-1.2,w(3,'Üst')-.1),(s[12],A));gel('g4',(w(4,'Tuğrul')+.3,w(4,'Külahı')+.3));gel('g5',(s[5]-.1,A));gel('g6',(w(6,'Kubbesi')-.4,A));sil['r6']=[[w(6,'Kubbesi')-.4,0]]
gel('g7',(s[7]+.2,A));gel('g8',(w(8,'iki')-1.0,w(8,'yıldırım')+.2));gel('g9',(s[9]-.1,A));gel('d9',(w(9,'Ulu')-.2,A));gel('g10',(s[10]-.1,A));gel('d10',(w(10,'tek')-.4,A));gel('g11',(s[11]-.1,w(11,'Onu')-.3),(s[12]-.1,A));gel('d11',(w(11,'kubbesi')-.3,w(11,'Onu')-.2),(s[12]-.1,A));gel('f11',(w(11,'Onu')+.1,s[12]-.2));gel('g12',(w(12,'Anıtkabir')-.9,A));gel('d12',(w(12,'Anıtkabir')+.5,A))
for k in('g10','d10','g11','d11','g6'):sil[k][0][0]=h0
sil['r6']=[[-9,h0],[w(6,'Kubbesi')-.4,0]]
kam=[]
def c(t,i,*a):kam.append([t,X(i,a[0]),*a[1:]])
def cift(i,q1,q2,q3=None,tm=None):
    c(s[i]+.55,i,*q1);
    if q3:c(tm,i,*q2);c(tm+1.3,i,*q3[0]);c(s[i+1]-.35,i,*q3[1])
    else:c(s[i+1]-.35,i,*q2)
# kanca: üç eser hızlı
h=s[1];c(0,10,0,30,16,330,44,24);c(h*.30,10,0,28,10,290,30,24);c(h*.38,6,0,14,0,120,40,22);c(h*.62,6,0,16,0,110,24,22);c(h*.70,11,0,26,10,330,40,22);c(h-.3,11,0,26,10,300,26,24)
cift(1,(20,0,30,820,40,30),(20,0,20,760,28,36),((110,8,70,560,18,30),(120,10,80,470,8,28)),w(1,'420')+.6)
cift(2,(0,11,0,96,34,20),(0,13,0,96,28,20),((2,20,0,165,18,20),(6,20,2,175,6,22)),w(2,'45')-1.0)
cift(3,(-24,10,4,86,34,22),(-24,11,4,82,28,22),((-20,20,0,165,26,20),(-14,20,-6,176,14,22)),w(3,'44')-1.3)
cift(4,(0,9,0,86,36,20),(0,12,0,100,26,20),((0,11,0,92,18,26),(0,13,0,98,8,22)),w(4,'Köşelerine')-.3)
cift(5,(0,6,0,400,38,44),(0,8,0,330,26,42),((0,14,40,190,16,30),(0,14,46,165,6,30)),w(5,'1088')-.6)
cift(6,(0,12,0,120,42,20),(0,12,0,118,30,20),((0,16,0,130,24,22),(0,17,-6,150,12,24)),w(6,'Kubbesi')-.5)
cift(7,(0,5,0,170,34,24),(0,6,0,130,22,20))
cift(8,(2,10,4,96,38,20),(2,14,4,105,30,18),((6,24,4,150,22,16),(4,22,0,150,10,20)),w(8,'iki')-1.2)
cift(9,(0,8,4,220,42,30),(0,10,2,200,22,36))
cift(10,(0,14,16,300,42,28),(0,26,8,270,22,24))
cift(11,(0,14,14,310,44,24),(0,24,8,280,30,24),((0,20,2,200,24,20),(0,20,0,180,12,18)),w(11,'Onu')-.3)
cift(12,(0,8,30,380,30,34),(0,8,20,330,20,32),((0,10,0,270,12,27),(0,14,-18,215,-6,24)),w(12,'Anıtkabir')+.6)
n=s[13];c(n+.35,1,60,8,40,700,20,34);c(n+(s[14]-n)/5-.54,1,60,8,40,640,16,34);u=(s[14]-n)/5
for j,(i,q) in enumerate(((3,(-18,20,0,170,20,20)),(9,(0,10,2,220,30,34)),(10,(0,26,8,290,20,24)),(12,(0,14,-20,230,-4,24)))):c(n+u*(j+1)-.49,i,*q);c(n+u*(j+2)-.54,i,q[0],q[1],q[2],q[3]*.93,q[4]-4,q[5])
kam.sort(key=lambda a:a[0]);c(e,12,0,14,-20,205,-16,22)
Z=dict(ev='bas',kat={},sure_=sr,sil=sil,kaldir={},golge={},gunes=[[0,35,44],[w(4,'gölge,')-1.6,62,30],[w(4,'Külahı')-.2,-40,34],[s[5],35,48],[s[12],35,44],[s[14]-3,40,30],[e,44,24]],gece=s[14]-2.6,kam=kam,tavan=999,ef=[],gum=[])
T.update(Z=Z,yatay=0);json.dump(T,open(f'{D}/{ad}.json','w'),ensure_ascii=False,indent=1);print(T['sure'],[round(x,1) for x in s])
