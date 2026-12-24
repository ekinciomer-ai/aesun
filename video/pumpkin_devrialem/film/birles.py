import json,os
a={};b={}
for i in (0,1):
    for f,d in((f'/home/claude/p7/kam_{i}.json',a),(f'/home/claude/p7/nok_{i}.json',b)):
        if os.path.exists(f):d.update(json.load(open(f)))
json.dump(a,open('/home/claude/p7/site/d2/kamera.json','w'));json.dump(b,open('/home/claude/p7/site/d2/dunek.json','w'));print(len(a),len(b))
