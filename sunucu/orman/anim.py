# Kozmos Lab · hareketli veri grafikleri (PIL kare kare -> şeffaf qtrle .mov)
# Kullanım: anim.py <tur> <json param> <sure> <cikti.mov>   ya da kurgu.py içinden uret(...)
import json, os, sys, math, subprocess
from PIL import Image, ImageDraw, ImageFont
FPS=30
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),"font")
_fc={}
def F(s,w="ExtraBold"):
    k=(s,w)
    if k not in _fc: _fc[k]=ImageFont.truetype(f"{FD}/Inter-{w}.otf",int(s))
    return _fc[k]
YES=(74,222,128); NANE=(134,239,172); ALT=(250,204,21); KIR=(239,68,68); TUR=(249,115,22); BEY=(248,250,252); GRI=(170,185,200); SIS=(148,163,184)
PAL={"yes":YES,"nane":NANE,"alt":ALT,"kir":KIR,"tur":TUR,"gri":SIS,"bey":BEY,"mavi":(56,189,248),"acik":(253,230,138),"turuncu":(253,186,116)}
def renk(r): return PAL[r] if isinstance(r,str) else tuple(r)
def cl(x,a=0.0,b=1.0): return max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**3            # ease-out cubic
def eio(x): x=cl(x); return 4*x*x*x if x<0.5 else 1-(-2*x+2)**3/2
def geri(x): x=cl(x); c=1.70158; return 1+(c+1)*(x-1)**3+c*(x-1)**2  # hafif taşma
def tr(v,ond=0):
    s=f"{v:,.{ond}f}"; return s.replace(",","X").replace(".",",").replace("X",".")
class Kare:
    def __init__(s,W,H): s.im=Image.new("RGBA",(W,H),(0,0,0,0)); s.d=ImageDraw.Draw(s.im); s.W=W; s.H=H
    def panel(s,a):  # cam panel
        if a<=0: return
        s.d.rounded_rectangle((0,0,s.W-1,s.H-1),34,fill=(7,22,15,int(228*a)),outline=(190,255,210,int(60*a)),width=2)
        s.d.rounded_rectangle((0,0,s.W-1,8),4,fill=(74,222,128,int(255*a)))
    def yazi(s,xy,t,fn,rk,a=1.0,anchor="la"):
        if a<=0.01: return
        s.d.text(xy,t,font=fn,fill=renk(rk)[:3]+(int(255*cl(a)),),anchor=anchor)
    def etiket(s,xy,t,a=1.0,sz=26):  # küçük başlık, harf aralıklı
        x,y=xy
        for ch in t.upper().replace("i","İ"):
            s.yazi((x,y),ch,F(sz,"Bold"),YES,a); x+=s.d.textlength(ch,font=F(sz,"Bold"))+sz*0.12
    def cubuk(s,box,oran,rk,a=1.0,r=None,zemin=True):
        x0,y0,x1,y1=box; r=r if r is not None else (y1-y0)//2
        if zemin: s.d.rounded_rectangle(box,r,fill=(255,255,255,int(28*a)))
        L=(x1-x0)*cl(oran)
        if L>=2*r or L>2: s.d.rounded_rectangle((x0,y0,x0+max(L,2*r if L>2*r else L),y1),r,fill=renk(rk)+(int(240*a),))
    def yay(s,box,b0,b1,rk,gen,a=1.0):
        if b1-b0<0.2: return
        s.d.arc(box,b0-90,b1-90,fill=renk(rk)+(int(255*a),),width=gen)
def giris(t,gecikme=0.0,d=0.45): return eo((t-gecikme)/d)
# ---------------- grafik türleri ----------------
def sayac(p,t,T):
    """Büyük sayaç + alt metin. p: deger, ond, on, son, alt, kaynak, renk, bas(baslik), W,H, ikinci:[deger,ond,son,alt]"""
    k=Kare(p["W"],p["H"]); a=giris(t); k.panel(a); W,H=k.W,k.H; dy=(1-a)*30
    k.etiket((48,40+dy),p.get("bas",""),a)
    v=p["deger"]*eo((t-0.2)/1.6); s=p.get("on","")+tr(v,p.get("ond",0))+p.get("son","")
    sz=p.get("sz",112); k.yazi((48,90+dy),s,F(sz),p.get("renk","yes"),a)
    y=90+sz*1.18+dy
    for i,sat in enumerate(p.get("alt","").split("\n")):
        k.yazi((50,y+i*50),sat,F(38,"Bold"),BEY,giris(t,0.5+0.15*i))
    if p.get("cubuk"):  # oran çubuğu (ör. ülke yüzölçümünün %30'u)
        o,et=p["cubuk"]; yb=H-150
        k.cubuk((50,yb,W-50,yb+26),o*eo((t-0.5)/1.6),p.get("renk","yes"),a); k.yazi((50,yb+38),et,F(26,"Medium"),GRI,giris(t,0.8))
    k.yazi((50,H-48),p.get("kaynak",""),F(24,"Medium"),GRI,giris(t,0.9)); return k.im
def halka(p,t,T):
    """Halka grafik: oran (0-1), merkezde sayaç. p: oran, merkez, alt, kaynak, renk, bas"""
    k=Kare(p["W"],p["H"]); a=giris(t); k.panel(a); W,H=k.W,k.H
    k.etiket((48,40),p.get("bas",""),a)
    R=p.get("R",170); cx=p.get("cx",48+R+20); cy=p.get("cy",H//2+30); g=p.get("gen",38)
    box=(cx-R,cy-R,cx+R,cy+R)
    k.d.ellipse(box,outline=(255,255,255,int(30*a)),width=g)
    o=p["oran"]*eo((t-0.2)/1.8); k.yay(box,0,360*o,p.get("renk","yes"),g,a)
    k.yazi((cx,cy),f"%{tr(o*100,p.get('ond',0))}",F(p.get("msz",96)),BEY,a,"mm")
    tx=p.get("tx",cx+R+60); ty=p.get("ty",cy-110)
    for i,(sat,sz,rk) in enumerate(p.get("satirlar",[])):
        k.yazi((tx,ty+sum(x[1]*1.35 for x in p["satirlar"][:i])),sat,F(sz,"ExtraBold" if i==0 else "Bold"),rk,giris(t,0.5+0.2*i))
    k.yazi((48,H-48),p.get("kaynak",""),F(24,"Medium"),GRI,giris(t,0.9)); return k.im
def cubuklar(p,t,T):
    """Yatay çubuk grafik, sırayla büyür. p: satirlar[[etiket,deger,yazi,renk]], maks, bas, kaynak, sol, sh(satır yüksekliği)"""
    k=Kare(p["W"],p["H"]); a=giris(t); k.panel(a); W,H=k.W,k.H
    k.etiket((48,40),p.get("bas",""),a); sol=p.get("sol",300); sag=p.get("sag",200); sh=p.get("sh",70); y0=p.get("y0",100)
    n=len(p["satirlar"]); ad=p.get("adim",min(0.18,1.2/max(n,1)))
    for i,(et,v,yz,rk) in enumerate(p["satirlar"]):
        y=y0+i*sh; ai=giris(t,0.25+ad*i,0.4); bh=int(sh*0.58)
        k.yazi((48+(1-ai)*-20,y+bh/2),et,F(p.get("esz",32),"Bold"),BEY,ai,"lm")
        o=v/p["maks"]*eo((t-0.3-ad*i)/1.1); x1=sol+(W-sol-sag)*o
        k.cubuk((sol,y,W-sag,y+bh),v/p["maks"]*eo((t-0.3-ad*i)/1.1),rk,ai,r=bh//2,zemin=True)
        k.yazi((x1+16,y+bh/2),yz,F(p.get("ysz",30)),rk,giris(t,0.6+ad*i,0.4),"lm")
    k.yazi((48,H-46),p.get("kaynak",""),F(24,"Medium"),GRI,giris(t,1.0)); return k.im
def yigin(p,t,T):
    """Yığılmış yüzde çubukları. p: gruplar[[baslik,[[etiket,oran,renk],...]]], bas, kaynak"""
    k=Kare(p["W"],p["H"]); a=giris(t); k.panel(a); W,H=k.W,k.H
    k.etiket((48,40),p.get("bas",""),a); y=110
    for gi,(gb,par) in enumerate(p["gruplar"]):
        ga=giris(t,0.2+gi*0.9); k.yazi((48,y),gb,F(34,"Bold"),BEY,ga); y+=56; x=48; L=W-96; bh=64
        k.d.rounded_rectangle((48,y,48+L,y+bh),bh//2,fill=(255,255,255,int(25*a)))
        e=eo((t-0.4-gi*0.9)/1.3); acc=0
        for j,(et,o,rk) in enumerate(par):
            w=L*o*e
            if w>2: k.d.rounded_rectangle((x+acc,y,x+acc+w,y+bh),bh//2 if (j==0 or j==len(par)-1) else 6,fill=renk(rk)+(int(240*ga),))
            if o>0.12: k.yazi((x+acc+w/2,y+bh/2),f"%{tr(o*100,1)}",F(32),(6,24,15),giris(t,1.2+gi*0.9),"mm")
            k.yazi((x+acc+(L*o)/2,y+bh+30) if o>0.12 else (x+L,y+bh+30),et if o>0.12 else f"{et} %{tr(o*100,1)}",F(26,"Bold"),renk(rk),giris(t,1.2+gi*0.9),"mm" if o>0.12 else "rm")
            acc+=L*o
        y+=bh+80
    k.yazi((48,H-46),p.get("kaynak",""),F(24,"Medium"),GRI,giris(t,1.0)); return k.im
def karsi(p,t,T):
    """İki dikey sütun karşılaştırma + rozet. p: sol/sag:[etiket,deger,yazi,renk], rozet, bas, kaynak"""
    k=Kare(p["W"],p["H"]); a=giris(t); k.panel(a); W,H=k.W,k.H
    k.etiket((48,40),p.get("bas",""),a); taban=H-120; tep=150; mx=max(p["sol"][1],p["sag"][1])
    cw=p.get("cw",180); xs=[W*0.3-cw/2,W*0.62-cw/2]
    for i,(et,v,yz,rk) in enumerate([p["sol"],p["sag"]]):
        e=eo((t-0.3-0.5*i)/1.2); h=(taban-tep)*v/mx*e; x=xs[i]
        k.d.rounded_rectangle((x,taban-max(h,4),x+cw,taban),18,fill=renk(rk)+(int(240*a),))
        k.yazi((x+cw/2,taban-h-34),yz if e>0.98 else tr(v*e),F(40),rk,giris(t,0.4+0.5*i),"mm")
        k.yazi((x+cw/2,taban+36),et,F(32,"Bold"),BEY,a,"mm")
    if p.get("rozet"):
        rs=geri((t-1.6)/0.5);
        if rs>0:
            cx,cy,R=W*0.86,H*0.42,int(78*rs); k.d.ellipse((cx-R,cy-R,cx+R,cy+R),fill=renk(p.get("rrenk","kir"))+(235,))
            k.yazi((cx,cy),p["rozet"],F(int(64*rs)+1),BEY,1,"mm")
    k.yazi((48,H-46),p.get("kaynak",""),F(24,"Medium"),GRI,giris(t,1.0)); return k.im
def izgara(p,t,T):
    """Waffle: n kare dolar. p: n, sutun, birim, buyuk, alt, kaynak, renk"""
    k=Kare(p["W"],p["H"]); a=giris(t); k.panel(a); W,H=k.W,k.H
    k.etiket((48,40),p.get("bas",""),a)
    n=p["n"]; sut=p.get("sutun",19); s=p.get("kare",30); bos=p.get("bosluk",8); x0=p.get("gx",48); y0=p.get("gy",110)
    dol=int(n*eio((t-0.3)/2.2))
    for i in range(p.get("toplam",n)):
        r,c=divmod(i,sut); x=x0+c*(s+bos); y=y0+r*(s+bos)
        k.d.rounded_rectangle((x,y,x+s,y+s),6,fill=(renk(p.get("renk","alt"))+(235,)) if i<dol else (255,255,255,int(22*a)))
    v=p["deger"]*eo((t-0.3)/2.2); tx=p.get("tx",x0+sut*(s+bos)+40); ty=p.get("ty",120)
    k.yazi((tx,ty),"≈ "+tr(v),F(p.get("sz",96)),p.get("renk","alt"),a)
    for i,sat in enumerate(p.get("alt","").split("\n")): k.yazi((tx,ty+p.get("sz",96)*1.25+i*48),sat,F(36,"Bold"),BEY,giris(t,0.6+0.15*i))
    k.yazi((tx,ty+p.get("sz",96)*1.25+len(p.get("alt","").split("\n"))*48+20),p.get("birim",""),F(28,"Medium"),GRI,giris(t,1.0))
    k.yazi((48,H-46),p.get("kaynak",""),F(24,"Medium"),GRI,giris(t,1.0)); return k.im
def dilim(p,t,T):
    """Çok dilimli halka (donut) + açıklama. p: dilimler[[etiket,deger,yazi,renk]], bas, kaynak, merkez"""
    k=Kare(p["W"],p["H"]); a=giris(t); k.panel(a); W,H=k.W,k.H
    k.etiket((48,40),p.get("bas",""),a)
    R=p.get("R",190); cx=p.get("cx",48+R+30); cy=p.get("cy",H//2+20); g=p.get("gen",64); box=(cx-R,cy-R,cx+R,cy+R)
    top=sum(x[1] for x in p["dilimler"]); e=eio((t-0.3)/1.8); acc=0
    k.d.ellipse(box,outline=(255,255,255,int(25*a)),width=g)
    for i,(et,v,yz,rk) in enumerate(p["dilimler"]):
        b0=acc/top*360; b1=(acc+v)/top*360; acc+=v
        b1e=min(b1,360*e)
        if b1e>b0: k.yay(box,b0+0.6,b1e-0.6,rk,g,a)
    mz=p.get("merkez")
    if mz: k.yazi((cx,cy-22),mz[0],F(58),BEY,giris(t,1.2),"mm"); k.yazi((cx,cy+34),mz[1],F(26,"Bold"),GRI,giris(t,1.3),"mm")
    lx=p.get("lx",cx+R+70); ly=p.get("ly",cy-len(p["dilimler"])*p.get("lh",80)/2+10)
    for i,(et,v,yz,rk) in enumerate(p["dilimler"]):
        ai=giris(t,0.6+0.25*i); kol=p.get("kolon",1); y=ly+(i//kol)*p.get("lh",80); lx=p.get("lx",cx+R+70)+(i%kol)*p.get("kg",420)
        k.d.rounded_rectangle((lx,y+4,lx+26,y+30),7,fill=renk(rk)+(int(255*ai),))
        k.yazi((lx+44,y),et,F(p.get("esz",34),"Bold"),BEY,ai); k.yazi((lx+44,y+42),yz,F(p.get("ysz",28),"Medium"),renk(rk),ai)
    k.yazi((48,H-46),p.get("kaynak",""),F(24,"Medium"),GRI,giris(t,1.0)); return k.im
def sira(p,t,T):
    """İl sıralama kartı (dikey). p: no, il, oran(0-100)"""
    k=Kare(p["W"],p["H"]); a=giris(t,0,0.3); k.panel(a); W,H=k.W,k.H
    s=geri(t/0.45); k.yazi((60,40+(1-s)*40),f"#{p['no']}",F(110),ALT,a)
    k.yazi((W-60,92),f"%{tr(p['oran']*eo((t-0.15)/0.9))}",F(92),YES,a,"rm")
    il=p["il"].replace("i","İ").replace("ı","I").upper(); k.yazi((60,190),il,F(p.get("isz",88)),BEY,giris(t,0.1,0.35))
    k.yazi((62,300),"orman oranı",F(32,"Bold"),GRI,giris(t,0.2))
    k.cubuk((60,H-80,W-60,H-46),p["oran"]/100*eo((t-0.15)/0.9),YES,a); return k.im
def zaman(p,t,T):
    """Yaş ekseni: kırmızı bölge 0-esik. p: esik, maks, buyuk, alt, kaynak"""
    k=Kare(p["W"],p["H"]); a=giris(t); k.panel(a); W,H=k.W,k.H
    k.yazi((W//2,130),p["buyuk"],F(110),ALT,a,"mm")
    for i,sat in enumerate(p["alt"].split("\n")): k.yazi((W//2,235+i*54),sat,F(40,"Bold"),BEY,giris(t,0.3+0.15*i),"mm")
    x0,x1,y=60,W-60,H-170; e=eo((t-0.5)/1.5)
    k.d.rounded_rectangle((x0,y,x1,y+36),18,fill=(255,255,255,int(28*a)))
    xe=x0+(x1-x0)*p["esik"]/p["maks"]
    k.d.rounded_rectangle((x0,y,x0+max(36,(xe-x0)*e),y+36),18,fill=KIR+(int(235*a),))
    eg=eo((t-2.0)/1.2)
    if eg>0.02: k.d.rounded_rectangle((xe+6,y,xe+6+max(36,(x1-xe-6)*eg),y+36),18,fill=YES+(int(235*a),))
    k.yazi((x0+(xe-x0)/2,y-34),"geri gelemeyebilir",F(26,"Bold"),KIR,giris(t,1.6),"mm")
    k.yazi((xe+(x1-xe)/2,y-34),"tohum bankası hazır",F(26,"Bold"),YES,giris(t,2.6),"mm")
    for v in range(0,p["maks"]+1,5):
        x=x0+(x1-x0)*v/p["maks"]; k.yazi((x,y+66),str(v),F(26,"Bold"),GRI,a,"mm")
    k.yazi((x0,y+100),"ormanın yaşı (yıl)",F(26,"Medium"),GRI,a); k.yazi((x1,y+100),p.get("kaynak",""),F(22,"Medium"),GRI,a,"ra"); return k.im
def nabiz(p,t,T):
    """112 gibi çağrı kartı, nabız halkası."""
    k=Kare(p["W"],p["H"]); a=giris(t); k.panel(a); W,H=k.W,k.H; cx,cy=W//2,H//2-30
    for j in range(2):
        ph=((t*0.9+j*0.5)%1.0); R=90+ph*120; k.d.ellipse((cx-R,cy-R,cx+R,cy+R),outline=KIR+(int(200*(1-ph)*a),),width=6)
    k.d.ellipse((cx-95,cy-95,cx+95,cy+95),fill=KIR+(int(240*a),)); k.yazi((cx,cy),p["buyuk"],F(92),BEY,a,"mm")
    k.yazi((cx,H-70),p["alt"],F(44,"Bold"),BEY,giris(t,0.3),"mm"); return k.im
def bant(p,t,T):
    """Alt bant: sola kayarak girer."""
    k=Kare(p["W"],p["H"]); a=giris(t,0,0.4); W,H=k.W,k.H; dx=(1-a)*-60
    w=int(max(k.d.textlength(p["ust"],font=F(58)),k.d.textlength(p["alt"],font=F(42,"Bold")))+90)
    k.d.rounded_rectangle((dx,10,dx+w,H-10),22,fill=(7,22,15,int(228*a))); k.d.rectangle((dx,10,dx+12,H-10),fill=YES+(int(255*a),))
    k.yazi((dx+44,30),p["ust"],F(58),BEY,a); k.yazi((dx+44,108),p["alt"],F(42,"Bold"),YES,giris(t,0.2)); return k.im
def kanca(p,t,T):
    """Açılış kancası: büyük yazı zıplayarak gelir."""
    k=Kare(p["W"],p["H"]); W,H=k.W,k.H; s=geri(t/0.5)
    if s>0:
        fn=F(max(1,int(150*min(1.15,s)))) if len(p["ust"])<10 else F(max(1,int(104*min(1.15,s))))
        k.d.text((W//2+4,120+6),p["ust"],font=fn,fill=(0,0,0,150),anchor="mm"); k.yazi((W//2,120),p["ust"],fn,ALT,1,"mm")
    for i,sat in enumerate(p["alt"].split("\n")):
        a=giris(t,0.35+0.15*i); k.d.text((W//2+3,250+i*66+4),sat,font=F(56),fill=(0,0,0,int(150*a)),anchor="mm"); k.yazi((W//2,250+i*66),sat,F(56),BEY,a,"mm")
    return k.im
TURLER={"bant":bant,"kanca":kanca,"sayac":sayac,"halka":halka,"cubuklar":cubuklar,"yigin":yigin,"karsi":karsi,"izgara":izgara,"dilim":dilim,"sira":sira,"zaman":zaman,"nabiz":nabiz}
def uret(tur,p,sure,out):
    W,H=p["W"],p["H"]; n=int(round(sure*FPS))
    pr=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","qtrle","-pix_fmt","argb",out],stdin=subprocess.PIPE)
    for i in range(n): pr.stdin.write(TURLER[tur](p,i/FPS,sure).tobytes())
    pr.stdin.close(); pr.wait()
    if pr.returncode: raise SystemExit("anim hata "+tur)
if __name__=="__main__":
    tur,p,s,o=sys.argv[1],json.loads(sys.argv[2]),float(sys.argv[3]),sys.argv[4]
    if o.endswith(".png"): TURLER[tur](p,s,s).save(o)
    else: uret(tur,p,s,o)
