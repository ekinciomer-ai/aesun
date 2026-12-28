import json,re
ALT={'en':["Is snow a blanket for wheat,|or an enemy?|The answer is|under the soil.","Outside, the air is|−17 degrees.|Even the top of the snow|is −15.","But under half a meter|of snow,|the soil surface is only|−1.6 degrees.","That is because snow is|full of trapped air.|The air keeps the heat|of the soil inside.","The life of a wheat plant|is in its crown,|just below|the soil surface.|If the crown survives,|the plant can grow back,|even when its leaves|are burned by frost.","One study in Montana|found that about|7 centimeters of snow|may be enough|to protect wheat|that is used to the cold.","So when does snow|become an enemy?|When it stays|on unfrozen soil|for about 100 days.|Then, snow mold|can grow.","And then there is ice.|If melting snow|turns into a sheet of ice,|the soil cannot breathe.|After 3 or 4 weeks,|the wheat can suffocate.","So, snow is a blanket,|and ice is the enemy.|And when the snow melts,|it leaves water|in the field.","How deep is the snow|in your field this winter?|Tell us in the comments."],
'es':["¿La nieve es una manta|para el trigo,|o una enemiga?|La respuesta está|bajo la tierra.","Afuera, el aire está|a −17 grados.|Incluso la superficie|de la nieve|está a −15.","Pero bajo medio metro|de nieve,|la superficie del suelo|está solo a|−1,6 grados.","Porque entre los copos|de nieve hay aire.|Ese aire guarda dentro|el calor del suelo.","La vida del trigo|está en su corona,|justo debajo|de la superficie.|Si la corona sobrevive,|la planta puede|volver a brotar,|aunque la helada|queme sus hojas.","Según un estudio|en Montana,|unos 7 centímetros|de nieve pueden bastar|para proteger al trigo|que ya está|acostumbrado al frío.","¿Y cuándo se vuelve|enemiga la nieve?|Cuando cubre|un suelo sin congelar|durante unos 100 días.|Entonces puede aparecer|el moho de la nieve.","Y también está el hielo.|Si la nieve derretida|se convierte|en una capa de hielo,|el suelo|no puede respirar.|En 3 o 4 semanas,|el trigo puede asfixiarse.","Así que la nieve|es la manta,|y el hielo|es el enemigo.|Además, al derretirse,|la nieve deja agua|en el campo.","¿Cuántos centímetros|de nieve hay|en tu campo este invierno?|Escríbelo|en los comentarios."]}
# (TR öbek no 'n' ya da TR oranı, bu dildeki öbek no)
ES={'en':[[('n',1,1),('n',2,2)],[('n',1,1),('n',2,2)],[('n',2,2),('n',3,3)],[('n',1,1),('n',2,2),('n',3,3)],[('n',1,1),('u',.6,4),('u',.83,5)],[('u',.62,2)],[('n',2,2),('n',5,5)],[('n',i,i) for i in range(1,6)],[('n',1,1),('n',2,2),('n',3,3)],[('n',2,2)]],
'es':[[('n',1,2),('n',2,3)],[('n',1,1),('n',2,2)],[('n',2,2),('n',3,4)],[('n',1,1),('n',2,2),('n',3,3)],[('n',1,1),('u',.6,4),('u',.83,5)],[('u',.62,2)],[('n',2,2),('n',5,5)],[('n',1,1),('n',2,2),('n',3,4),('n',4,6),('n',5,7)],[('n',1,2),('n',2,4),('n',3,5)],[('n',2,3)]]}
SAY={'en':"{'−17':4,'−15':4,'7':2,'100':2.5,'−1.6':5,'3':1,'4':1}",'es':"{'−17':6,'−15':4,'7':2,'100':1.5,'−1,6':6,'3':1,'4':2}"}
tr=json.load(open('/home/claude/kar/plan.json')); tra=json.load(open('/home/claude/kar/alt.json'))
B=[0]
for d in tr['D']:B.append(B[-1]+d)
k=0;TU=[]
for i,m in enumerate(tra):
    n=len(m.split('|'));TU.append([max(0,(tr['ALT'][k+j][0]-B[i])/tr['D'][i]) for j in range(n)]);k+=n
for d in('en','es'):
    W=f'/home/claude/kar_{d}/'; json.dump(ALT[d],open(W+'alt.json','w'),ensure_ascii=False,indent=1)
    s=open('/home/claude/kar/ses.py').read()
    s=re.sub(r"^SAY=.*$",'SAY='+SAY[d],s,flags=re.M).replace("ELLE={1:[1.33,2.66]}","ELLE={}")
    s=re.sub(r"^hece=.*$",'hece=lambda w:max(1,len(re.findall(r"[aeiouyáéíóú]+",re.sub(r"(?<=[^aeiou])e(?=[.,?]?$)","",w.lower()) if %r=="en" else w.lower())))'%d,s,flags=re.M)
    C=[[[TU[i][a] if t=='n' else a,b] for t,a,b in L] for i,L in enumerate(ES[d])]
    a="json.dump({'D':D,'ALT':alt}"; assert a in s
    s=s.replace(a,f"CAPA={C!r};k=0;WARP=[]\nfor i,m in enumerate(ALT):\n    q=[max(0,(alt[k+j][0]-T0[i])/D[i]) for j in range(len(m.split('|')))];k+=len(q);WARP.append([[0,0]]+[[x,float(q[y])] for x,y in CAPA[i]]+[[1,1]])\nwarp=lambda i,u:float(np.interp(u,[p[0] for p in WARP[i]],[p[1] for p in WARP[i]])) if 0<=u<=1 else u\njson.dump({{'DIL':'{d}','D':D,'ALT':alt,'WARP':WARP}}")
    b="a=int(max(0,T0[s]+u*D[s])*SR)"; assert b in s; s=s.replace(b,"a=int(max(0,T0[s]+warp(s,u)*D[s])*SR)"); open(W+'ses.py','w').write(s)
    j=open('/home/claude/kar/sahne.js').read()
    def r(x,y):
        global j; assert x in j,x; j=j.replace(x,y)
    r("const c01=","const ara=(L,u,p,q)=>{if(u<=0||u>=1)return u;let i=1;while(L[i][p]<u)i++;const a=L[i-1],b=L[i];return a[q]+(b[q]-a[q])*(u-a[p])/Math.max(1e-4,b[p]-a[p])},wr=(i,u)=>P.WARP?ara(P.WARP[i],u,0,1):u,uw=(i,u)=>P.WARP?ara(P.WARP[i],u,1,0):u;const c01=")
    r("const u=(t-B[s])/D[s],at=(i,q)=>B[i]+q*D[i];","const u=uw(s,(t-B[s])/D[s]),at=(i,q)=>B[i]+wr(i,q)*D[i];")
    r("[B[s]+u*D[s],new","[B[s]+wr(s,u)*D[s],new"); r("const u0=(p[0]-B[sn])/D[sn]","const u0=uw(sn,(p[0]-B[sn])/D[sn]+.01)"); open(W+'sahne.js','w').write(j)
    # test betiği
    t=open('/home/claude/kar/t.sh').read().replace('/home/claude/kar;',W[:-1]+';'); open(W+'t.sh','w').write(t)
