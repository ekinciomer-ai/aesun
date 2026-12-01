"""PTD/ÇED metninden proje alanı WGS-84 coğrafi köşe koordinatlarını çıkarır.
Kullanım: python3 cikar.py <metin_dosyası> -> JSON {nokta, merkez, sayi, yontem}"""
import sys,json,re,math
def oku(p):
  t=open(p,encoding='utf-8').read()
  try: t=json.loads(t)['fileContent']
  except Exception: pass
  return t
def wgs_ciftleri(t):
  # 38,4201178 29,5106653  veya 38.4201178 29.5106653  (Türkiye sınırları)
  out=[]
  for m in re.finditer(r'(?<![\d,.])(3[5-9]|4[0-2])[,.](\d{4,9})\s*[\s:;|]\s*(2[5-9]|3\d|4[0-5])[,.](\d{4,9})(?![\d])',t):
    la=float(m.group(1)+'.'+m.group(2)); lo=float(m.group(3)+'.'+m.group(4))
    out.append((la,lo,m.start()))
  return out
def utm_ciftleri(t):
  out=[]
  for m in re.finditer(r'(?<![\d,.])([2-7]\d{5})[,.](\d{1,4})\s*[\s:;|]\s*(4[0-7]\d{5})[,.](\d{1,4})(?![\d])',t):
    out.append((float(m.group(1)+'.'+m.group(2)),float(m.group(3)+'.'+m.group(4)),m.start()))
  return out
def kume(pts):
  # en yoğun kümeyi al (alan dışı tekil değerleri at)
  if not pts: return []
  best=[]
  for la,lo,_ in pts:
    c=[p for p in pts if abs(p[0]-la)<0.15 and abs(p[1]-lo)<0.2]
    if len(c)>len(best): best=c
  return best
def isle(t):
  w=kume(wgs_ciftleri(t))
  if len(w)>=3:
    seen=[]; 
    for la,lo,_ in w:
      if (la,lo) not in seen: seen.append((la,lo))
    la=sum(a for a,b in seen)/len(seen); lo=sum(b for a,b in seen)/len(seen)
    return {'yontem':'wgs84','sayi':len(seen),'merkez':[round(la,6),round(lo,6)],'nokta':[[round(a,6),round(b,6)] for a,b in seen][:400]}
  u=utm_ciftleri(t)
  if len(u)>=3:
    return {'yontem':'utm_ham','sayi':len(u),'ham':[[a,b] for a,b,_ in u][:400]}
  return {'yontem':None}
if __name__=='__main__':
  print(json.dumps(isle(oku(sys.argv[1])),ensure_ascii=False)[:600])
