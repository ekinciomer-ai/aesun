"""Bölümler arası ortak parçalar (render07'den ayrıldı): taş blok, karışık zemin, ağaç, ot, yontu kaynaştırma, dağ"""
from sahne import *
import bugun as bb
rad=math.radians
M['tuf']=mat('tuf',(.60,.50,.38),.9,o=.7);M['tuf2']=mat('tuf2',(.50,.41,.31),.9,o=.9);M['ot']=mat('ot',(.42,.48,.18),.95,o=.05);M['kaya']=mat('kaya',(.55,.47,.35),.95,o=.3);M['kir']=mat('kir',(.60,.46,.30),.95,o=.5);M['kor']=mat('kor',(.98,.42,.08),.6);M['altin']=mat('altin',(.90,.62,.16),.35);M['celik']=mat('celik',(.45,.48,.50),.4)
def karis(ad_,c1,c2,olcek):
    m=mat(ad_,c1,.95,o=1);n=m.node_tree.nodes
    for x in n:
        if x.type=='TEX_NOISE':x.inputs['Scale'].default_value=olcek;x.inputs['Detail'].default_value=5
        if x.type=='VALTORGB':e=x.color_ramp.elements;e[0].position=.44;e[1].position=.56;e[0].color=(*c1,1);e[1].color=(*c2,1)
    M[ad_]=m
def tirtik(t,x0,x1,y0,y1,z0,z1,r,e=.03):
    n=len(t.v);t.v+=[(x+r.uniform(-e,e),y+r.uniform(-e,e),z+r.uniform(-e,e)*.6) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)];t.f+=[tuple(n+i for i in q) for q in((0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5))]
def tel(t,P,r0,r1,K=9):
    for i,(p,q) in enumerate(zip(P,P[1:])):a=r0+(r1-r0)*i/(len(P)-1);b=r0+(r1-r0)*(i+1)/(len(P)-1);kapsul(t,p,q,a,b,K)
def yontu(t,m,pid,vx=.021):   # parçaları tek mermer yontuya kaynaştır
    o=t.ob(m,pid,False);q=o.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=vx;q.use_smooth_shade=True;q=o.modifiers.new('s','SMOOTH');q.factor=.5;q.iterations=5
def agac(P,m='selvi',pid=7):
    t=T()
    for x,y,z,h in P:
        ph=x*7
        for k in range(3):q0=h*.30;X=x+h*.16*cos(ph+k*2.1);Y=y+h*.16*sin(ph+k*2.1);Zz=z+h*(.55+.08*k);t.torna([(q0*.3,Zz-q0*.6),(q0*.9,Zz-q0*.3),(q0,Zz+q0*.1),(q0*.8,Zz+q0*.55),(q0*.3,Zz+q0*.85),(.01,Zz+q0*.92)],X,Y,10,lambda a,q:1+.12*sin(4*a+q*3+ph))
        t.torna([(h*.05,z-.3),(h*.04,z+h*.5)],x,y,6)
    t.ob(m,pid,False)
def otlar(P,r,h0=.5):
    t=T()
    for x,y,z in P:
        for q in range(5):g=r.random()*6.28;h=r.uniform(.5,1.2)*h0;j=len(t.v);t.v+=[(x-.04,y,z-.03),(x+.04,y,z-.03),(x+.3*h*cos(g),y+.3*h*sin(g),z+h)];t.f.append((j,j+1,j+2))
    t.ob('ot',35)
def daglar(z0=-60):
    v=[];f=[]
    for j,(yy,hh) in enumerate(((1500,150),(2300,300))):
        n=len(v)
        for i in range(190):x=-4900+i*52;q=max(0,noise.noise(Vector((i*.12,j*5.,7)))+.42)*hh;v+=[(x,yy,-400),(x,yy,z0+q)]
        for i in range(189):b=n+2*i;f.append((b,b+2,b+3,b+1))
    ob('dag',v,f,'tepe',9);ob('ova',[(-9000,120,z0-30),(9000,120,z0-30),(9000,2400,z0-20),(-9000,2400,z0-20)],[(0,1,2,3)],'ova',8)
