# Her blok cümlesi ayrı Vox işi: kozmos_cizim2_NN_<konu>_bKK_tr.json (KK=99 son kart)
import json,sys
sys.path.insert(0,'/mnt/project-files/testit3d/video/ses'); from metin_uret import temiz,SIRA
HEDEF='/home/claude/aesun/sunucu/vox_kuyruk'
sec=sys.argv[1:]  # isteğe bağlı: yalnız şu adlar (ör. 04_su_aritma_b07)
n=0
for i,f in enumerate(SIRA,1):
    B=json.load(open(f'/mnt/project-files/testit3d/video/{f}.json'))
    parca=[(f'b{k:02d}',temiz(b['yazi'])) for k,b in enumerate(B['bloklar'])]+[('b99',' '.join(B['son']))]
    for kod,t in parca:
        ad=f'kozmos_cizim2_{i:02d}_{f}_{kod}_tr'
        if sec and not any(s in ad for s in sec): continue
        json.dump({"ad":f"Kozmos Cizim {i:02d} {f} {kod}","ses":"cb_charon","hiz":1.0,"oto_ton":False,"dil":"tr",
                   "metin":"[anlatici] "+t},open(f'{HEDEF}/{ad}.json','w'),ensure_ascii=False,indent=1); n+=1
print(n)
