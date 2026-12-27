# zaman.py [kelime.json] : sahne süreleri + altyazı grupları. kelime.json yoksa 2.45 kelime/sn taslak
import json,re,sys
t=open('/tmp/wt3/icerik/voyvoda1462/senaryo.md').read().split('Charon)\n')[1].split('\n\n##')[0]
W=[w for w in t.split()]
if len(sys.argv)>1:
    K=json.load(open(sys.argv[1]));assert len(K)==len(W),(len(K),len(W));Z=[{'k':w,'b':k['b'],'s':k['s']} for w,k in zip(W,K)];son=float(sys.argv[2])
else:
    x=0;Z=[]
    for w in W:
        d=.16+len(w)*.045;Z.append({'k':w,'b':round(x,2),'s':round(x+d,2)});x+=d+(.45 if w[-1] in'.?!' else .2 if w[-1]==',' else .02)
    son=x
bas=[('Adı',1),('Bin',1),('Bin',2),('Macar',1),('Fatih',1),('Ordu,',1),('Fatih,',1),('Vlad,',1),('Sence',1)]
T=[0]
for k,n in bas:
    c=0
    for z in Z:
        if z['k']==k and z['b']>=0:
            c+=1
            if c==n:T.append(max(0,z['b']-.18));break
S=son+1.5;D=[round((T[i+1] if i<9 else S)-T[i],3) for i in range(10)]
# altyazı: rakamla yaz
R=[('Bin dört yüz elli altıda','1456’da'),('Bin dört yüz altmış iki kışında','1462 kışında'),('Yirmi üç binden fazla','23 binden fazla'),('yirmi bin','20 bin'),('Dört yüz yıl','400 yıl'),('Altı yıl','6 yıl'),('On yıldan','10 yıldan')]
G=[];i=0;L=[]
while i<len(Z):
    for a,b in R:
        q=a.split()
        if [z['k'] for z in Z[i:i+len(q)]]==q:
            for j,w in enumerate(b.split()):
                s0=Z[i]['b'];s1=Z[i+len(q)-1]['s'];m=len(b.split());L.append({'t':w,'a':s0+(s1-s0)*j/m,'b':s0+(s1-s0)*(j+1)/m})
            i+=len(q);break
    else:L.append({'t':Z[i]['k'],'a':Z[i]['b'],'b':Z[i]['s']});i+=1
c=[]
for i,w in enumerate(L):
    c.append(w)
    if w['t'][-1] in '.?!,…' or len(c)>=4 or sum(len(x['t'])+1 for x in c)>21 or (i+1<len(L) and sum(len(x['t'])+1 for x in c)+len(L[i+1]['t'])>23):G.append(c);c=[]
if c:G.append(c)
# tek kısa kelimeyi öncekine kat
A=[];
for i,q in enumerate(G):A.append({'a':q[0]['a'],'b':min(q[-1]['b']+.35,G[i+1][0]['a'] if i+1<len(G) else 1e9),'w':q})
json.dump({'D':D,'K':Z,'A':A,'son':son},open('zaman.json','w'),ensure_ascii=False);print(D,round(sum(D),1));print(' | '.join(' '.join(w['t'] for w in a['w']) for a in A))
