import json,sys,shutil
O='/home/claude/p7/site/d2/';M=json.load(open('/home/claude/aesun/video/pumpkin_devrialem/film/metin_tr.json'))
son={'B5','C6','D5','E5','F6','G2','H4','I6','J5','K7','L4','M5'}
for i,p in enumerate(M['parcalar']):
    k=M['sahne'][i]
    if k in son:p[2]=2.75
    elif k=='B2':p[2]=.9
    elif k=='A5':p[2]=.8
    elif k=='N10':p[2]=3.2
json.dump(M,open(O+'metin.json','w'),ensure_ascii=False);json.dump({"parcalar":M['parcalar']},open('/home/claude/p7/metin_film.json','w'),ensure_ascii=False)
if sys.argv[1]=='sahte':
    t=.35;W=[]
    for a,m,g in M['parcalar']:
        for w in m.split():
            d=.10+.045*len(w);W.append(dict(word=w,start=round(t,3),end=round(t+d,3),part=a));t+=d+(.22 if w[-1] in '.!?' else .02)
        t+=g
    D=dict(words=W,duration=t);json.dump([.6 if (i//4)%2 else .2 for i in range(int(t*30)+30)],open(O+'env.json','w'))
else: D=json.load(open('/home/claude/p7/ses2/voice/words.json'));shutil.copy('/home/claude/p7/ses2/voice/env.json',O+'env.json')
D['duration']=round(D['duration'],3);json.dump(D,open(O+'zaman.json','w'),ensure_ascii=False);print(D['duration'])
