import json,sys,shutil
W0='/home/claude/p7/site/d1/'
if sys.argv[1]=='sahte':
    P=json.load(open('/home/claude/aesun/video/pumpkin_devrialem/b01/metin_tr.json'))['parcalar'];t=.12;W=[]
    for a,m,g in P:
        for w in m.split():
            d=.11+.05*len(w);W.append(dict(word=w,start=round(t,3),end=round(t+d,3),part=a));t+=d+(.25 if w[-1] in '.!?' else .02)
        t+=g
    D=dict(words=W,duration=t);json.dump([.6 if (i//4)%2 else .2 for i in range(int(t*30)+30)],open(W0+'env.json','w'))
else: D=json.load(open('/home/claude/p7/ses1/voice/words.json'));shutil.copy('/home/claude/p7/ses1/voice/env.json',W0+'env.json')
D['duration']=round(D['duration']+.1,3);json.dump(D,open(W0+'zaman.json','w'),ensure_ascii=False);print(D['duration'])
