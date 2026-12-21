import subprocess,numpy as np,json,re,wave,sys,os,cv2,math
from PIL import Image,ImageDraw,ImageFont
SR=48000;FPS=25;W,H=int(sys.argv[1]),int(sys.argv[1])*9//16;K=W/1920;OUT=sys.argv[2]
F='/home/claude/fistik/Montserrat.ttf'
_f={}
def fn(b,w=800):
    k=(b,w)
    if k not in _f:
        f=ImageFont.truetype(F,max(6,int(b*K)));f.set_variation_by_axes([w]);_f[k]=f
    return _f[k]
# metin: {ekranda|okunan}
B=[('s01_kanca',"{2025 Nisan'ının|iki bin yirmi beş nisanının} iki gecesinde, Türkiye'de {36 ilin|otuz altı ilin} meyve bahçeleri dondu. O yıl kirazın {%70'i,|yüzde yetmişi,} elmanın neredeyse yarısı kayboldu. Bir yıl sonra ise tarihin en yüksek bitkisel üretimi bekleniyor. İki yıl arasında ne değişti? Bu videoda rakamlarla anlatıyoruz."),
('s02_giris',"Tarım Lab'a hoş geldin. Burada makineyi, yöntemi ve rakamı birlikte anlatıyoruz."),
('s03_don',"{11 ve 12 Nisan 2025|on bir ve on iki nisan iki bin yirmi beş} gecesi. Ağaçlar çiçekte, yani en hassas dönemde. Sıcaklık Malatya merkezde {−6, −7 dereceye|eksi altı, yedi dereceye} kadar düştü. Tarım ve Orman Bakanı bunu {2014'ten|iki bin on dörtten} sonraki en büyük don olayı olarak tanımladı. Kayısı, kiraz, elma, fındık, ceviz, üzüm. Peki neden çiçek dönemi bu kadar kritik? Çünkü meyve, çiçeğin içindeki dişi organdan oluşur. Çiçek açıkken {−2 derece|eksi iki derece} bile bu dokuyu öldürmeye yetebilir. Ağaç yaşar ama o yıl ürün vermez."),
('s04_fatura',"TÜİK'in {2025|iki bin yirmi beş} verileri kayıpları netleştirdi. Meyve, içecek ve baharat bitkileri {%30,9|yüzde otuz virgül dokuz} düşüşle {19,6 milyon|on dokuz virgül altı milyon} tona indi. Ürün bazında bakınca tablo daha sert. Kiraz {%70,6,|yüzde yetmiş virgül altı,} elma {%48,3,|yüzde kırk sekiz virgül üç,} fındık {%38,5,|yüzde otuz sekiz virgül beş,} zeytin {%34,7,|yüzde otuz dört virgül yedi,} üzüm {%27,5|yüzde yirmi yedi virgül beş} azaldı. Sorun yalnızca meyvede değildi. Kuraklık tarlayı da vurdu. Tahıl üretimi {%12,3|yüzde on iki virgül üç} düşüşle {34,2 milyon|otuz dört virgül iki milyon} tona geriledi. Buğday {17,9 milyon|on yedi virgül dokuz milyon} ton, arpa ise {%26'ya|yüzde yirmi altıya} yakın kayıpla {6 milyon|altı milyon} ton oldu. Tek istisna mısırdı. Sulu tarımla yetiştirildiği için {%4,9|yüzde dört virgül dokuz} arttı."),
('s05_misir',"Buğday ve arpa çoğunlukla kuru tarımla, yani yalnızca yağmura bağlı yetişir. Mısır ise büyük oranda sulanır. Yağmur azaldığında, sulamanın olduğu yerde verim korunur. Suyu kontrol eden, verimi de kontrol eder."),
('s06_rekor',"{2026'ya|iki bin yirmi altıya} gelince tablo tersine döndü. TÜİK'in ikinci tahminine göre tahıl üretimi {%30,9|yüzde otuz virgül dokuz} artışla {44,8 milyon|kırk dört virgül sekiz milyon} tona çıkıyor. Buğday {%37,9|yüzde otuz yedi virgül dokuz} artışla {24,8 milyon|yirmi dört virgül sekiz milyon} ton, arpa {%66,7|yüzde altmış altı virgül yedi} artışla {10 milyon|on milyon} ton. Meyvede sıçrama daha büyük. {%60,8|yüzde altmış virgül sekiz} artışla {31,5 milyon|otuz bir virgül beş milyon} ton. Kiraz neredeyse dört katına çıkıyor, elma iki katına yaklaşıyor, fındık {%62,6|yüzde altmış iki virgül altı} artıyor. Bunun ana nedeni basit. Don olmadı ve yağış normale döndü. Bir de alternans etkisi var. Bir yıl ürün vermeyen ağaç enerjisini biriktirir ve ertesi yıl daha fazla meyve bağlar. Yani {2026|iki bin yirmi altı} rekoru bir mucizeden çok, kötü bir yılın ardından gelen doğal bir toparlanma."),
('s07_teknoloji',"Asıl soru şu. Bir sonraki don geldiğinde ne yapacağız? Dünyada ve Türkiye'de kullanılan dört yöntem var. {1.|Bir.} Rüzgâr makineleri. Don gecesi soğuk hava yere çöker, yaklaşık {10–15 metre|on, on beş metre} yukarıda ise daha sıcak bir katman kalır. Dev pervaneler bu sıcak havayı aşağı indirerek bahçeyi birkaç derece ısıtır. {2.|İki.} Üstten yağmurlama. Ağaca sürekli su püskürtülür. Su donarken ısı açığa çıkarır ve buzun içindeki çiçek sıfır derece civarında kalır. {3.|Üç.} Sensör ve erken uyarı. Bahçedeki sıcaklık ve nem sensörleri, kritik eşik geldiğinde telefona alarm gönderir. Önlem için saatler kazanılır. {4.|Dört.} Sigorta. TARSİM kapsamındaki don sigortası, teknolojinin yetmediği yerde geliri korur. Bu teknolojilerin bir kısmı, Kırsal Kalkınma Yatırımlarının Desteklenmesi programında {%50 ile %70|yüzde elli ile yetmiş} arası hibe kapsamında. Hangi şartlarda başvurulabileceğini ayrı bir videoda anlatacağız."),
('s08_cevap',"Özetleyelim. {2025'teki|iki bin yirmi beşteki} kayıp iki şeyden geldi. Çiçek dönemine denk gelen don ve kuraklık. {2026'daki|iki bin yirmi altıdaki} rekor ise büyük ölçüde hava koşullarının normale dönmesi ve ağaçların toparlanmasından geliyor. Yani rekor yıl, riskin geçtiği anlamına gelmiyor. Meyve bahçen varsa öncelik sırası şöyle."),
('s08b_cevap_son',"Önce sıcaklık sensörü ve sigorta. Sonra bahçenin büyüklüğüne göre rüzgâr makinesi ya da yağmurlama."),
('s09_kapanis',"Bir sonraki videoda biçerdöverin içine giriyoruz. Başak bıçağa değdikten sonra içeride neler oluyor? Üç boyutlu olarak parça parça göstereceğiz. Kaçırmamak için abone ol. Hangi makineyi ya da ürünü anlatmamızı istersin? Yorumlara yaz.")]
# Vox'un cümle aralarına ürettiği uğultu/cızırtı: (başla, bitir) sn; yerine kısa es konur
KES=dict(s01_kanca=[(14.95,23.13)],s03_don=[(7.30,8.46),(11.73,15.29,.05),(25.52,42.84),(54.49,56.15)],s04_fatura=[(26.40,27.52),(31.2,38.12)],s05_misir=[(11.37,15.98),(18.83,99)],
 s07_teknoloji=[(16.70,28.28),(33.15,35.05),(71.36,75.03)],s08_cevap=[(3.84,5.86),(8.12,8.45)],s09_kapanis=[(5.66,14.28),(21.76,99)])
ES=.42
import difflib
def temizle(a,ks):
    P=[];p=0;f=int(.02*SR)
    for x,y,*es in ks:
        es=es[0] if es else ES;b=a[int(p*SR):int(x*SR)].copy();b[-f:]*=np.linspace(1,0,f)
        if p:b[:f]*=np.linspace(0,1,f)
        P+=[b,np.zeros(int(es*SR) if y<99 else 1)];p=y
    b=a[int(p*SR):].copy()
    if len(b)>f and p:b[:f]*=np.linspace(0,1,f)
    return np.concatenate(P+[b]) if ks else a
def ugultu(a):
    # sessizlikler arasında kalan, 700 Hz üstü hiç olmayan mırıltı adalarını sustur
    h=480;e=np.sqrt(np.convolve(a**2,np.ones(h)/h,'same'))[::h];on=e>.005;i=0;a=a.copy();f=int(.02*SR)
    while i<len(on):
        if not on[i]:i+=1;continue
        j=i
        while j<len(on) and on[j:j+6].any():j+=1
        p,q=max(0,i-4)*h,min(len(a),(j+4)*h);F=np.abs(np.fft.rfft(a[p:q]))**2;fr=np.fft.rfftfreq(q-p,1/SR)
        if j-i>=8 and F[(fr>700)].sum()/F[fr>60].sum()<.006 and e[i:j].max()<.05:print('uğultu silindi',round(p/SR,2),round(q/SR,2));a[p:q]=0
        i=j
    return a
def tasi(z,ks):
    d=0
    for x,y,*es in ks:
        if z>=y:d+=y-x-(es[0] if es else ES)
        elif z>x:return x-d
    return z-d
def oku(f,ex=''):
    return np.frombuffer(subprocess.run(f'ffmpeg -v error -i {f} {ex} -ac 1 -ar {SR} -f f32le -',shell=True,capture_output=True).stdout,np.float32).copy()
YENI=os.path.exists('ses/tl01_s02_giris.mp3') and os.path.exists('ses/tl01_s09_kapanis.mp3')
t=.4;SEC=[];V=[]
for ad,m in B:
    f=f'ses/tt01b_{ad}.mp3'
    if YENI and ad[:3] in('s02','s09'):f=f'ses/tl01_{ad}.mp3'
    kj=f"/home/claude/aesun/icerik/tarim_teknik/kelimeler/{f[4:-4]}.json";KJ=json.load(open(kj)) if os.path.exists(kj) else []
    a=temizle(oku(f),KES.get(ad,[]))
    from scipy.signal import butter,sosfilt
    a=ugultu(sosfilt(butter(2,65,'high',fs=SR,output='sos'),a));e=np.sqrt(np.convolve(a**2,np.ones(4800)/4800,'same'));a=a*(.115/np.sqrt(np.mean(a[e>.15*np.percentile(e,95)]**2)));a=np.where(np.abs(a)>.6,np.sign(a)*(.6+.35*np.tanh((np.abs(a)-.6)/.35)),a);n=480
    e=np.sqrt(np.convolve(a**2,np.ones(n)/n,'same'))[::n];s=e>.011;ix=np.where(s)[0];i0,i1=max(0,ix[0]-5),ix[-1]+12;a=a[i0*n:i1*n];s=s[i0:i1].copy()
    k=0
    while k<len(s):
        if not s[k]:
            j=k
            while j<len(s) and not s[j]:j+=1
            if j-k<9:s[k:j]=True
            k=j
        else:k+=1
    cs=np.cumsum(s)/s.sum();tok=[]
    for g in re.findall(r'\{[^}]*\}|\S+',m):
        if g[0]=='{':d,o=g[1:-1].split('|')
        else:d=o=g
        tok.append((d,len(o)+1.5+(4 if o[-1] in '.?!' else 2 if o[-1]==',' else 0)*.0))
    ag=np.array([x[1] for x in tok]);c=np.r_[0,np.cumsum(ag)/ag.sum()];q=lambda v:np.searchsorted(cs,min(v,1))*n/SR
    ws=[dict(k=tok[i][0],a=t+q(c[i]+1e-4),b=t+q(c[i+1]-1e-4)) for i in range(len(tok))]
    if KJ:
        nz=lambda x:re.sub(r'[^0-9a-zçğıöşü]','',x.replace('İ','i').replace('I','ı').lower());A=[nz(x[0]) for x in tok];Z=[nz(x['k']) for x in KJ]
        an={}
        for i,j,L in difflib.SequenceMatcher(None,A,Z,autojunk=False).get_matching_blocks():
            for q2 in range(L):an[i+q2]=j+q2
        for x in list(an):
            if len(A[x])<3 and not(x-1 in an or x+1 in an):del an[x]
        z=[None]*(len(tok)+1)
        for i,j in an.items():z[i]=max(0,tasi(KJ[j]['b'],KES.get(ad,[]))-i0*n/SR)
        if z[0] is None:z[0]=0.
        z[-1]=len(a)/SR-.1;ii=[i for i,x in enumerate(z) if x is not None]
        for p1,p2 in zip(ii,ii[1:]):
            for q2 in range(p1+1,p2):z[q2]=z[p1]+(z[p2]-z[p1])*(c[q2]-c[p1])/(c[p2]-c[p1])
        z=np.maximum.accumulate(z);print(ad,'eşleşen',len(an),'/',len(tok));ws=[dict(k=tok[i][0],a=t+z[i],b=t+z[i+1]) for i in range(len(tok))]
    f0=int(.01*SR);a[:f0]*=np.linspace(0,1,f0);a[-f0:]*=np.linspace(1,0,f0)
    V.append((t,a));SEC.append(dict(ad=ad[:4].rstrip('_'),a=t,b=t+len(a)/SR,w=ws));t+=len(a)/SR+(.12 if ad=='s08_cevap' else .5)
SURE=t+2.2;S={x['ad']:x for x in SEC}
def T(s,kel,n=0):
    r=[w['a'] for w in S[s]['w'] if w['k'].lower().startswith(kel.lower())];assert r,(s,kel);return r[min(n,len(r)-1)]
cl=lambda x:min(1.,max(0.,x));sm=lambda x:(lambda k:k*k*(3-2*k))(cl(x));ot=lambda x:1-(1-cl(x))**3
# --- çekim listesi: (başlangıç, klip, klip içi başlangıç, bulanık mı)
C=[];ek=lambda t,k,o=0,b=0:C.append([t,k,o,b])
a=S['s01'];ek(0,'k01_10');ek(T('s01','Türkiye'),'k03_7');ek(T('s01','O',0) if 0 else T('s01','kirazın')-.4,'k03_4');ek(T('s01','elmanın'),'k03_12');ek(T('s01','Bir'),'k07_4');ek(T('s01','tarihin')+1.2,'k05_2');ek(T('s01','Bu'),'k13_10')
ek(S['s02']['a']-.25,'k13_1')
ek(S['s03']['a']-.25,'k01_0');ek(T('s03','Ağaçlar'),'k01_6');ek(T('s03','Sıcaklık'),'k02_3',0,1);ek(T('s03','Tarım'),'k02_4');ek(T('s03','Kayısı,'),'k08_12');ek(T('s03','elma'),'k08_2');ek(T('s03','fındık'),'k09_0');ek(T('s03','Çünkü'),'k01_6',3.5);ek(T('s03','Çiçek',2),'k01_10',.2);ek(T('s03','Ağaç',1),'k01_0',4)
ek(S['s04']['a']-.25,'k08_10');ek(T('s04','Meyve,'),'k02_3',2);ek(T('s04','Ürün'),'k08_12',3,1);ek(T('s04','Sorun'),'k04_3');ek(T('s04','Tahıl'),'k04_1');ek(T('s04','Buğday'),'k05_8');ek(T('s04','arpa'),'k05_2',3);ek(T('s04','Tek'),'k06_1')
ek(S['s05']['a']-.25,'k12_9');ek(T('s05','Mısır'),'k06_1',4);ek(T('s05','Yağmur'),'k06_9');ek(T('s05','Suyu'),'k10_1')
ek(S['s06']['a']-.25,'k07_2');ek(T('s06',"TÜİK'in"),'k05_8',4,1);ek(T('s06','Meyvede'),'k08_2',3,1);ek(T('s06','Bunun'),'k13_10',3);ek(T('s06','Bir',0),'k02_4',3);ek(T('s06','ertesi'),'k03_12',4);ek(T('s06','Yani'),'k07_4',3)
ek(S['s07']['a']-.25,'k13_1',3);ek(T('s07','Dünyada'),'k02_3',4);ek(T('s07','1.'),'RUZ');ek(T('s07','2.'),'k10_1',2);ek(T('s07','Su',1),'BUZ');ek(T('s07','3.'),'SEN');ek(T('s07','Önlem'),'k11_2');ek(T('s07','4.'),'k08_10',4);ek(T('s07','Bu',9),'k12_6',0,1)
ek(S['s08']['a']-.2,'k04_1',4);ek(T('s08',"2026'daki"),'k07_2',4);ek(T('s08','Yani'),'k01_0',2);ek(T('s08','Meyve'),'k03_7',1,1)
ek(S['s09']['a']-.25,'k07_2',1);ek(T('s09','Kaçırmamak'),'k13_1',1,1);C.sort(key=lambda x:x[0]);C.append([SURE,None,0,0])
# --- çizim yardımcıları
def kutu(d,x,y,w,h,r=22,f=(16,28,14,222)):d.rounded_rectangle([x*K,y*K,(x+w)*K,(y+h)*K],r*K,fill=f)
def yz(d,x,y,m,b,f=(255,255,255,255),w=800,an='la',s=0):d.text((x*K,y*K),m,font=fn(b,w),fill=f,anchor=an,stroke_width=int(s*K),stroke_fill=(16,14,8,235))
SARI=(255,210,58,255);KIR=(255,92,70,255);YES=(124,220,96,255);MAV=(110,205,255,255)
def tr(v,o=1):return f'{v:.{o}f}'.replace('.',',').replace('-','−')
def rozet(d,t,t0,t1,x,y,ust,alt,renk):
    k=ot((t-t0)/.35)*(1-sm((t-t1)/.25))
    if k<=0:return
    w=max(d.textlength(ust,font=fn(92,900)),d.textlength(alt,font=fn(38,700)))/K+90;y+=(1-k)*40;kutu(d,x,y,w,196);d.rectangle([x*K,(y+24)*K,(x+9)*K,(y+172)*K],fill=renk);yz(d,x+44,y+22,ust,92,renk,900);yz(d,x+44,y+130,alt,38,w=700)
def cubuk(d,t,bas,son,baslik,sat,mx,alt,fmt,renk):
    if not bas-.3<t<son:return
    k0=ot((t-bas+.3)/.4);kutu(d,210,110,1500,720,30,(14,24,12,int(228*k0)));yz(d,270,150,baslik,54,SARI,900)
    n=len(sat);dy=560/n
    for i,(ad,v,ti) in enumerate(sat):
        y=245+i*dy;k=ot((t-ti)/.9);yz(d,270,y+dy*.34,ad,46,(255,255,255,255) if t>=ti-.2 else (150,160,145,255),an='lm')
        d.rounded_rectangle([600*K,(y+dy*.1)*K,1440*K,(y+dy*.58)*K],10*K,fill=(255,255,255,28))
        if k>.01:d.rounded_rectangle([600*K,(y+dy*.1)*K,(600+max(20,840*v/mx*k))*K,(y+dy*.58)*K],10*K,fill=renk);yz(d,1470,y+dy*.34,fmt(v*k),50,renk,900,'lm')
    yz(d,270,790,alt,26,(200,210,195,255),600)
def karsi(d,t,bas,son,baslik,sat,mx):
    if not bas-.3<t<son:return
    k0=ot((t-bas+.3)/.4);kutu(d,210,110,1500,720,30,(14,24,12,int(228*k0)));yz(d,270,150,baslik,54,SARI,900)
    d.rectangle([1230*K,168*K,1262*K,200*K],fill=(170,176,165,255));yz(d,1275,184,'2025',34,an='lm');d.rectangle([1420*K,168*K,1452*K,200*K],fill=YES);yz(d,1465,184,'2026',34,an='lm')
    n=len(sat);dy=530/n
    for i,(ad,a1,b1,pc,ti) in enumerate(sat):
        y=250+i*dy;h=min(58,dy*.3);k=ot((t-ti)/.9);yz(d,270,y+h+6,ad,46,an='lm')
        d.rounded_rectangle([520*K,y*K,(520+780*a1/mx)*K,(y+h)*K],8*K,fill=(170,176,165,255));yz(d,535+780*a1/mx,y+h/2,tr(a1),34,(215,220,210,255),700,'lm')
        if k>.01:d.rounded_rectangle([520*K,(y+h+12)*K,(520+780*lerp(a1,b1,k)/mx)*K,(y+2*h+12)*K],8*K,fill=YES);yz(d,535+780*lerp(a1,b1,k)/mx,y+1.5*h+12,tr(lerp(a1,b1,k)),40,YES,900,'lm')
        if k>.5:yz(d,1640,y+h+6,pc,50,SARI,900,'rm')
    yz(d,270,790,'Milyon ton · TÜİK 2026 ikinci tahmini',26,(200,210,195,255),600)
lerp=lambda a,b,k:a+(b-a)*k
def grad(c0,c1):
    k=np.linspace(0,1,H)[:,None,None];return np.repeat((np.array(c0)*(1-k)+np.array(c1)*k),W,1).astype(np.uint8)
GECE=grad((12,18,44),(40,62,104))
def agac(d,x,y,s,cic=True,buz=0):
    d.polygon([((x-12*s)*K,y*K),((x+12*s)*K,y*K),((x+6*s)*K,(y-120*s)*K),((x-6*s)*K,(y-120*s)*K)],fill=(74,52,38,255))
    rg=np.random.default_rng(int(x))
    for q in range(16):
        a=rg.uniform(0,6.28);r=rg.uniform(0,78)*s;cx=x+math.cos(a)*r*1.1;cy=y-170*s+math.sin(a)*r*.8;R=rg.uniform(28,44)*s;c=rg.integers(0,22);d.ellipse([(cx-R)*K,(cy-R)*K,(cx+R)*K,(cy+R)*K],fill=(46+c,88+c,52+c,255))
    for q in range(26):
        a=rg.uniform(0,6.28);r=rg.uniform(0,95)*s;cx=x+math.cos(a)*r*1.1;cy=y-170*s+math.sin(a)*r*.8;R=7*s;d.ellipse([(cx-R)*K,(cy-R)*K,(cx+R)*K,(cy+R)*K],fill=(255,214+int(20*(q%2)),228,255))
def ruz(t,u):
    im=Image.fromarray(GECE).convert('RGBA');ov=Image.new('RGBA',(W,H));d=ImageDraw.Draw(ov);acik=T('s07','Dev');ac=sm((t-acik)/1.2);tt=t
    y0=300;kk=sm((t-T('s07','yukarıda')+1.4)/1);
    for i in range(7):
        y=y0-70+i*24;pts=[(x*K,(y+10*math.sin(x/130+tt*.8+i))*K) for x in range(0,1960,40)];d.line(pts,fill=(255,150,70,int(110*kk)),width=int(16*K))
    sg=sm((t-T('s07','soğuk'))/1)
    for i in range(8):
        y=700+i*26;pts=[(x*K,(y+7*math.sin(x/110-tt*.5+i*2))*K) for x in range(0,1960,40)];d.line(pts,fill=(90,170,255,int(120*sg*(1-.75*ac))),width=int(16*K))
    d.rectangle([0,905*K,W,H],fill=(44,38,30,255))
    for x,s in[(180,.95),(430,1.05),(700,1),(1240,1),(1500,1.05),(1760,.95)]:agac(d,x,912,s)
    d.polygon([(955*K,912*K),(985*K,912*K),(976*K,345*K),(964*K,345*K)],fill=(206,212,218,255));d.rounded_rectangle([925*K,322*K,1015*K,362*K],14*K,fill=(232,236,240,255))
    a=tt*(2+16*ac);c=math.cos(a);L=215*abs(c)+14
    for sgn in(-1,1):d.polygon([(970*K,330*K),((970+sgn*L)*K,(318-20*sgn*math.copysign(1,c))*K),((970+sgn*L)*K,(346-20*sgn*math.copysign(1,c))*K)],fill=(245,247,250,235))
    if ac>0:
        for i in range(10):
            p=((tt*.45+i/10)%1);sd=-1 if i%2 else 1;x=970+sd*(150+520*p);y=360+430*p**.8;al=int(230*ac*math.sin(math.pi*p));d.line([(x*K,y*K),((x+sd*60)*K,(y+62)*K)],fill=(255,170,80,al),width=int(11*K));d.polygon([((x+sd*78)*K,(y+80)*K),((x+sd*34)*K,(y+66)*K),((x+sd*70)*K,(y+34)*K)],fill=(255,170,80,al))
    if kk>0:kutu(d,70,170,440,84);yz(d,100,212,'SICAK KATMAN',42,(255,176,96,255),900,'lm')
    if kk>0:
        d.line([(1130*K,905*K),(1130*K,340*K)],fill=(255,255,255,int(230*kk)),width=int(5*K));[d.line([(1112*K,y*K),(1148*K,y*K)],fill=(255,255,255,int(230*kk)),width=int(5*K)) for y in(340,905)];yz(d,1165,520,'10–15 m',56,SARI,900,'lm',s=6)
    if sg>0:kutu(d,70,640,360,84);yz(d,100,682,'SOĞUK HAVA' if ac<.6 else 'ISINIYOR',42,MAV if ac<.6 else (255,176,96,255),900,'lm')
    im.alpha_composite(ov);return np.array(im.convert('RGB'))
def buz(t,u):
    im=Image.fromarray(grad((16,32,64),(70,120,160))).convert('RGBA');ov=Image.new('RGBA',(W,H));d=ImageDraw.Draw(ov);cx,cy=960,440;k=sm(u/2.2)
    dd=ImageDraw.Draw(im)
    dd.line([(960*K,520*K),(930*K,1080*K)],fill=(96,74,52,255),width=int(30*K))
    for i in range(5):
        a=i*6.283/5-1.57;x=cx+math.cos(a)*92;y=cy+math.sin(a)*92;dd.ellipse([(x-74)*K,(y-74)*K,(x+74)*K,(y+74)*K],fill=(255,216,230,255))
    dd.ellipse([(cx-44)*K,(cy-44)*K,(cx+44)*K,(cy+44)*K],fill=(255,205,70,255))
    R=235*k+10;d.ellipse([(cx-R*1.05)*K,(cy-R)*K,(cx+R*1.05)*K,(cy+R)*K],fill=(200,236,255,int(92*k)),outline=(235,250,255,int(230*k)),width=int(9*K))
    d.arc([(cx-R*.8)*K,(cy-R*.78)*K,(cx+R*.8)*K,(cy+R*.78)*K],200,250,fill=(255,255,255,int(230*k)),width=int(14*K))
    rg=np.random.default_rng(5)
    for i in range(46):
        x0=rg.uniform(0,1920);p=(rg.uniform()+t*1.1)%1;y=p*1100;d.line([(x0*K,y*K),((x0-8)*K,(y+34)*K)],fill=(190,228,255,170),width=int(5*K))
    ik=sm((t-T('s07','ısı'))/.6)
    for i in range(10):
        a=i*.628+.2;p=(t*.7+i*.13)%1;r1=70+150*p;d.line([((cx+math.cos(a)*r1)*K,(cy+math.sin(a)*r1)*K),((cx+math.cos(a)*(r1+40))*K,(cy+math.sin(a)*(r1+40))*K)],fill=(255,140,60,int(240*ik*math.sin(3.14*p))),width=int(11*K))
    if ik>0:kutu(d,1260,330,520,96);yz(d,1520,378,'ISI AÇIĞA ÇIKAR',46,(255,176,96,255),900,'mm')
    z=ot((t-T('s07','buzun'))/.4)
    if z>0:kutu(d,130,330,470,170);yz(d,365,392,'≈ 0 °C',84,SARI,900,'mm');yz(d,365,464,'buzun içi',36,w=700,an='mm')
    im.alpha_composite(ov);return np.array(im.convert('RGB'))
def sen(t,u):
    im=Image.fromarray(GECE).convert('RGBA');ov=Image.new('RGBA',(W,H));d=ImageDraw.Draw(ov);d.rectangle([0,905*K,W,H],fill=(44,38,30,255))
    for x,s in[(120,1),(620,1.1),(870,1)]:agac(d,x,912,s)
    d.rectangle([372*K,470*K,386*K,910*K],fill=(200,206,212,255));d.rounded_rectangle([320*K,400*K,438*K,540*K],16*K,fill=(240,243,246,255))
    t0,t1=S['s07']['a'],T('s07','telefona');v=lerp(4.2,-1.2,sm((t-T('s07','3.'))/(t1-T('s07','3.'))));al=t>t1;d.ellipse([355*K,430*K,403*K,478*K],fill=(255,70,50,255) if al and int(t*5)%2 else (90,220,110,255));yz(d,379,512,tr(v)+'°',30,(20,30,40,255),900,'mm')
    for i in range(3):
        p=(t*.8+i/3)%1;r=70+170*p;d.arc([(379-r)*K,(400-r)*K,(379+r)*K,(400+r)*K],-60,-5,fill=(255,210,58,int(230*(1-p))),width=int(8*K))
    d.rounded_rectangle([1250*K,130*K,1650*K,860*K],52*K,fill=(18,20,24,255));d.rounded_rectangle([1272*K,156*K,1628*K,834*K],36*K,fill=(150,28,20,255) if al and int(t*3)%2 else (26,40,60,255));yz(d,1450,250,'BAHÇE',40,(200,215,230,255),800,'mm');yz(d,1450,385,tr(v)+' °C',84,(255,255,255,255),900,'mm')
    pts=[((1300+i*7.6)*K,(620-math.sin(i/9)*12-lerp(70,-40,cl(i/40))+0)*K) for i in range(int(40*cl(u/6))+2)];d.line(pts,fill=SARI,width=int(8*K));d.line([(1300*K,640*K),(1600*K,640*K)],fill=(255,90,70,255),width=int(4*K));yz(d,1450,676,'kritik eşik',28,(255,150,130,255),700,'mm')
    if al:yz(d,1450,760,'DON ALARMI',46,(255,255,255,255),900,'mm')
    im.alpha_composite(ov);return np.array(im.convert('RGB'))
OZ=dict(RUZ=ruz,BUZ=buz,SEN=sen)
def katman(d,t):
    r=rozet;Z=T
    r(d,t,Z('s01','36'),Z('s01','kirazın')-.4,110,110,'36 İL','don vurdu',MAV);r(d,t,Z('s01',"%70"),Z('s01','elmanın'),110,110,'−%70,6','kiraz',KIR);r(d,t,Z('s01','elmanın')+.3,Z('s01','Bir')-.1,110,110,'−%48,3','elma',KIR);r(d,t,Z('s01','tarihin'),Z('s01','İki',0)-.1 if Z('s01','İki',0)>Z('s01','tarihin') else Z('s01','ne'),110,110,'2026','rekor tahmini',YES)
    x=S['s02'];k=ot((t-x['a'])/.4)*(1-sm((t-x['b']-.1)/.3))
    if k>0:d.rectangle([0,0,W,H],fill=(8,14,6,int(110*k)));yz(d,960,430+30*(1-k),'TARIM LAB',190,(255,210,58,int(255*k)),900,'mm',8);yz(d,960,570,'Makine · Yöntem · Rakam',58,(255,255,255,int(255*k)),700,'mm',5)
    r(d,t,Z('s03','11'),Z('s03','Ağaçlar')-.1,110,110,'11–12 NİSAN','2025, gece',MAV)
    b,e=Z('s03','Sıcaklık'),Z('s03','Tarım')-.05
    if b<t<e:
        for i,(ad,v,ti) in enumerate([('Malatya merkez','−6/−7°',Z('s03','−6'))]):
            k=ot((t-ti)/.4)
            if k>0:kutu(d,710+i*530,300+40*(1-k),500,300,26,(14,26,48,int(230*k)));yz(d,960+i*530,420+40*(1-k),v,112,MAV,900,'mm');yz(d,960+i*530,535+40*(1-k),ad,42,w=700,an='mm')
    r(d,t,Z('s03','−2'),Z('s03','Ağaç',1)-.1,110,110,'−2 °C','çiçek için kritik eşik',MAV)
    r(d,t,Z('s04','%30'),Z('s04','Ürün')-.15,110,110,'−%30,9','meyve, içecek, baharat',KIR)
    cubuk(d,t,Z('s04','Ürün'),Z('s04','Sorun')-.1,'2025 ÜRETİM KAYBI',[(n,v,Z('s04',q)) for n,v,q in[('Kiraz',70.6,'%70'),('Elma',48.3,'%48'),('Fındık',38.5,'%38'),('Zeytin',34.7,'%34'),('Üzüm',27.5,'%27')]],75,'Kaynak: TÜİK, bir önceki yıla göre',lambda v:'−%'+tr(v),KIR)
    r(d,t,Z('s04','%12'),Z('s04','Buğday')-.1,110,110,'34,2 M ton','tahıl · −%12,3',KIR);r(d,t,Z('s04','17,9'),Z('s04','arpa')-.1,110,110,'17,9 M ton','buğday',KIR);r(d,t,Z('s04',"%26"),Z('s04','Tek')-.1,110,110,'6 M ton','arpa · yaklaşık −%26',KIR);r(d,t,Z('s04','%4,9'),S['s04']['b']+.2,110,110,'+%4,9','mısır, sulu tarım',YES)
    r(d,t,Z('s05','kuru'),Z('s05','Mısır')-.1,110,110,'KURU TARIM','yalnızca yağmur',SARI);r(d,t,Z('s05','sulanır'),S['s05']['b']-.1,110,110,'SULU TARIM','verim korunur',MAV)
    k=ot((t-Z('s05','Suyu'))/.4)*(1-sm((t-S['s05']['b']-.1)/.3))
    if k>0:d.rectangle([0,0,W,H],fill=(6,14,24,int(120*k)));yz(d,960,400,'SUYU KONTROL EDEN',104,(255,255,255,int(255*k)),900,'mm',7);
    if k>0 and t>Z('s05','verimi'):yz(d,960,540,'VERİMİ KONTROL EDER',104,SARI,900,'mm',7)
    karsi(d,t,Z('s06',"TÜİK'in"),Z('s06','Meyvede')-.1,'TARLA GERİ DÖNDÜ',[('Tahıl',34.2,44.8,'+%30,9',Z('s06','44,8')),('Buğday',17.95,24.8,'+%37,9',Z('s06','24,8')),('Arpa',6.0,10.0,'+%66,7',Z('s06','10'))],50)
    karsi(d,t,Z('s06','Meyvede'),Z('s06','Kiraz')-.1,'MEYVEDE SIÇRAMA',[('Meyve*',19.6,31.5,'+%60,8',Z('s06','31,5'))],36)
    cubuk(d,t,Z('s06','Kiraz'),Z('s06','Bunun')-.1,'2026 ARTIŞ TAHMİNİ',[('Kiraz',289.7,Z('s06','Kiraz')),('Elma',97.4,Z('s06','elma')),('Fındık',62.6,Z('s06','fındık'))],300,'Kaynak: TÜİK 2026 ikinci tahmini, 2025\'e göre',lambda v:'+%'+tr(v),YES)
    r(d,t,Z('s06','alternans'),Z('s06','Yani')-.1,110,110,'ALTERNANS','bir yıl az, bir yıl çok',SARI)
    for q,(ad,e2) in {'1.':('RÜZGÂR MAKİNESİ','Don'),'2.':('ÜSTTEN YAĞMURLAMA','Su'),'3.':('SENSÖR','Bahçedeki'),'4.':('DON SİGORTASI','Bu')}.items():
        t0=Z('s07',q);k=ot((t-t0)/.35)*(1-sm((t-t0-3.2)/.3))
        if k>0:w=d.textlength(ad,font=fn(66,900))/K;kutu(d,960-(w+200)/2,(60 if q!='4.' else 110),w+200,130);yz(d,960-(w+200)/2+64,(125 if q!='4.' else 175),q[0],84,SARI,900,'mm');yz(d,960-(w+200)/2+130,(125 if q!='4.' else 175),ad,66,w=900,an='lm')
    b,e=Z('s07','Bu',9),S['s07']['b']+.2;k=ot((t-Z('s07','%50'))/.4)*(1-sm((t-e)/.2))
    if k>0:kutu(d,510,270,900,330,30);yz(d,960,390,'%50 – %70 HİBE',100,SARI,900,'mm');yz(d,960,505,'Kırsal Kalkınma Yatırım Programı 2026',38,w=700,an='mm')
    r(d,t,Z('s08','don'),Z('s08',"2026'daki")-.1,110,110,'DON + KURAKLIK','2025 kaybının nedeni',KIR);r(d,t,Z('s08','normale'),Z('s08','Yani')-.1,110,110,'HAVA + TOPARLANMA','2026 rekorunun nedeni',YES)
    b,e=Z('s08','Meyve'),S['s08b']['b']+.35
    if b<t<e:
        kutu(d,320,150,1290,600,30);yz(d,960,225,'BAHÇEN İÇİN SIRA',56,SARI,900,'mm')
        for i,(ad,ti) in enumerate([('Sıcaklık sensörü',Z('s08b','sıcaklık')),('Don sigortası',Z('s08b','sigorta')),('Rüzgâr makinesi ya da yağmurlama',Z('s08b','rüzgâr'))]):
            k=ot((t-ti)/.4);y=360+i*135
            if k>0:d.ellipse([430*K,(y-42)*K,514*K,(y+42)*K],fill=SARI);yz(d,472,y,str(i+1),52,(20,24,12,255),900,'mm');yz(d,550+30*(1-k),y,ad,52,an='lm')
    if t>Z('s09','Kaçırmamak'):
        k=ot((t-Z('s09','Kaçırmamak'))/.4);yz(d,960,380,'TARIM LAB',170,(255,210,58,int(255*k)),900,'mm',8);yz(d,960,520,'Sıradaki: Biçerdöverin içi',56,(255,255,255,int(255*k)),800,'mm',5)
GR=[]
for x in SEC:
    c=[]
    for w in x['w']:
        c.append(w);n=len(' '.join(q['k'] for q in c))
        if w['k'][-1] in '.?!' and len(w['k'])>2 or n>40 or (w['k'][-1]==',' and n>24):GR.append(c);c=[]
    if c:GR.append(c)
def altyazi(d,t):
    c=None
    for g in GR:
        if t>=g[0]['a']-.08:c=g
    if not c or t>c[-1]['b']+.35:return
    f=fn(56,800);bo=d.textlength(' ',font=f)+4*K;gn=[d.textlength(w['k'],font=f) for w in c];top=sum(gn)+bo*(len(c)-1);x=(W-top)/2;y=945*K
    d.rounded_rectangle([x-30*K,y-50*K,x+top+30*K,y+50*K],18*K,fill=(10,14,8,190))
    for w,g in zip(c,gn):
        d.text((x,y),w['k'],font=f,fill=SARI if w['a']<=t<w['b'] else (255,255,255,255),anchor='lm');x+=g+bo
# --- ses
def ses():
    N=int(SURE*SR);v=np.zeros(N)
    for t0,a in V:i=int(t0*SR);v[i:i+len(a)]+=a[:N-i]
    m=oku('../fistik/fon.mp3');xf=SR*3;u=m[:-xf].copy();u[:xf]=u[:xf]*np.linspace(0,1,xf)+m[-xf:]*np.linspace(1,0,xf);m=np.resize(u,N);m*=.075/np.sqrt(np.mean(m**2));g=np.sqrt(np.convolve(v**2,np.ones(9600)/9600,'same'));dk=np.convolve(1-.6*np.clip(g/.06,0,1),np.ones(12000)/12000,'same');fd=np.ones(N);fd[-2*SR:]=np.linspace(1,0,2*SR)
    r=np.random.default_rng(1);fx=np.zeros(N)
    def bant(x,lo,hi):Fq=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(Fq*(f>lo)*(f<hi),len(x))
    n=int(.5*SR);wh=sum(bant(r.standard_normal(n),250+k*330,700+k*520)*np.exp(-((np.arange(n)/n-(k+.8)/6)/.16)**2) for k in range(6));wh/=np.abs(wh).max();uu=np.arange(int(.14*SR))/SR;po=np.sin(2*np.pi*(600*uu+900*uu*uu))*np.exp(-uu*34)
    def koy(t,x,g):i=int(max(0,t)*SR);x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g
    for x in SEC[1:]:koy(x['a']-.4,wh,.26)
    for s,k in[('s01','36'),('s01','%70'),('s01','elmanın'),('s01','tarihin'),('s03','−6'),('s03','−2'),('s04','%30'),('s04','%70'),('s04','%48'),('s04','%38'),('s04','%34'),('s04','%27'),('s04','%12'),('s04','17,9'),('s04','%26'),('s04','%4,9'),('s05','kuru'),('s05','sulanır'),('s06','44,8'),('s06','24,8'),('s06','10'),('s06','31,5'),('s06','alternans'),('s07','1.'),('s07','2.'),('s07','3.'),('s07','4.'),('s07','%50'),('s08b','sıcaklık'),('s08b','sigorta'),('s08b','rüzgâr')]:koy(T(s,k),po,.3)
    n=int((T('s07','2.')-T('s07','Dev'))*SR);uz=np.arange(n)/SR;w=bant(r.standard_normal(n),60,900);w*=(.6+.4*np.sin(2*np.pi*3.2*uz))*np.minimum(1,uz/1.5)*np.minimum(1,(n/SR-uz)/.6);koy(T('s07','Dev'),w/np.abs(w).max(),.22)
    n=int((T('s07','3.')-T('s07','2.'))*SR);w=bant(r.standard_normal(n),2200,9000);w*=np.minimum(1,np.minimum(np.linspace(0,14,n),np.linspace(14,0,n)));koy(T('s07','2.'),w/np.abs(w).max(),.09)
    for i in range(6):q=np.arange(int(.16*SR))/SR;koy(T('s07','telefona')+i*.3,np.sin(2*np.pi*(1250 if i%2 else 980)*q)*np.minimum(1,(.16-q)*40),.13)
    mx=np.tanh(v+m*dk*fd+fx*.8)
    with wave.open('ham.wav','wb') as f:f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes((mx*32000).astype(np.int16).tobytes())
    subprocess.run('ffmpeg -y -v error -i ham.wav -af loudnorm=I=-15:TP=-1.5:LRA=8 -ar 48000 -ac 2 son.wav',shell=True)
class Klip:
    def __init__(s,k,o):s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(o),'-stream_loop','2','-i',f'klip/{k}.mp4','-vf',f'scale={int(W*1.08)//2*2}:-2,fps={FPS}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE);s.w=int(W*1.08)//2*2;s.h=round(s.w*9/16/2)*2;s.son=None
    def al(s):
        b=s.p.stdout.read(s.w*s.h*3)
        if len(b)==s.w*s.h*3:s.son=np.frombuffer(b,np.uint8).reshape(s.h,s.w,3)
        return s.son
    def kapa(s):s.p.kill();s.p.stdout.close();s.p.wait()
def kare(i,t,c,kl):
    u=t-c[0];L=C[i+1][0]-c[0]
    if c[1] in OZ:im=OZ[c[1]](t,u)
    else:
        a=kl.al();z=1.08-.07*(u/L if i%2 else 1-u/L);w,h=int(W*z),int(H*z);w=min(w,a.shape[1]);h=min(h,a.shape[0]);x0=(a.shape[1]-w)//2;y0=(a.shape[0]-h)//2;im=cv2.resize(a[y0:y0+h,x0:x0+w],(W,H),interpolation=cv2.INTER_AREA)
        if c[3]:im=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4)),(0,0),4*K+1),(W,H));im=(im*.62).astype(np.uint8)
    ov=Image.new('RGBA',(W,H));d=ImageDraw.Draw(ov);katman(d,t);altyazi(d,t);yz(d,1850,40,'TARIM LAB',30,(255,255,255,190),800,'ra',3)
    o=np.asarray(ov);al=o[...,3:].astype(np.uint16);im=((im.astype(np.uint16)*(255-al)+o[...,:3].astype(np.uint16)*al)//255).astype(np.uint8)
    f=min(t/.5,(SURE-t)/.8,1);return im if f>=1 else (im*max(f,0)).astype(np.uint8)
print('sure',round(SURE,1),'yeni ses',YENI)
if OUT=='test':
    os.makedirs('tk',exist_ok=True)
    for ts in map(float,sys.argv[3:]):
        i=max(j for j in range(len(C)-1) if C[j][0]<=ts);c=C[i];kl=None if c[1] in OZ else Klip(c[1],c[2]);
        if kl:
            [kl.al() for _ in range(3)]
        Image.fromarray(kare(i,ts,c,kl)).save(f'tk/{ts:06.1f}.jpg')
        if kl:kl.kapa()
elif OUT=='zaman':
    for x in SEC:print(x['ad'],round(x['a'],1),round(x['b'],1))
else:
    ses();p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','son.wav','-c:v','libx264','-preset','veryfast','-crf','23','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',OUT],stdin=subprocess.PIPE)
    i=-1;kl=None
    for n in range(int(SURE*FPS)):
        t=n/FPS
        while t>=C[i+1][0] and i+1<len(C)-1:
            i+=1
            if kl:kl.kapa()
            kl=None if C[i][1] in OZ else Klip(C[i][1],C[i][2])
        p.stdin.write(kare(i,t,C[i],kl).tobytes())
        if n%1000==0:print(n,flush=True)
    p.stdin.close();p.wait()
