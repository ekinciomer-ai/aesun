"""İnsan ve hayvan yardımcıları (render023'ten ayrıldı): sac_ac (yüzü açan saç), yuzc (yüz çizgileri), esek (g=0: +x'e bakar)"""
from ortak import *
import random
for a,c in dict(esek=(.50,.45,.40),esek2=(.40,.32,.26),yele=(.16,.12,.10),agiz=(.86,.82,.74),hasir=(.86,.70,.40),ahs2=(.35,.21,.12),kirmizi=(.70,.18,.12),lacivert=(.14,.25,.46),sari=(.88,.66,.22),keten=(.93,.89,.78)).items():M[a]=mat(a,c,.9,o=.8)
def sac_ac(x,y,z,g,b,n0):
    import bmesh
    for o in OB[n0:]:
        if o.data.materials[0]!=M['sac']:continue
        bm=bmesh.new();bm.from_mesh(o.data);c,s=cos(g),sin(g);bmesh.ops.delete(bm,geom=[v for v in bm.verts if -(v.co.x-x)*s+(v.co.y-y)*c<b*.020 and v.co.z-z<b*.950],context='VERTS');bm.to_mesh(o.data);bm.free()
def yuzc(x,y,z,g,b):
    t=L();[t.torna([(.001,-.011),(.011,0),(.001,.011)],s*b*.0185,-b*.0525,8) for s in(-1,1)];t.v=[(X,Y,Z+b*.922) for X,Y,Z in t.v]
    for s in(-1,1):t.kutu(*sorted((s*b*.008,s*b*.032)),-b*.0555,-b*.046,b*.9345,b*.9385)
    t.kutu(-b*.011,b*.011,-b*.0545,-b*.045,b*.8885,b*.8915);t.tasi(x,y,z,g).ob('sac',98);t=L();kapsul(t,(0,-b*.052,b*.925),(0,-b*.063,b*.904),.007,.013,7);t.tasi(x,y,z,g).ob('ten',98,False)
def esek(x,y,z,g,i=0,yuk=True,ad_=0):   # g=0: +x'e bakar
    J=lambda a,b,c:(a,b,c);t=L();u=.10*(1 if ad_%2 else -1)
    tel(t,[J(-.52,0,.86),J(-.2,0,.82),J(.2,0,.80),J(.50,0,.88)],.235,.215,16);tel(t,[J(.46,0,.92),J(.66,0,1.10),J(.80,0,1.28)],.17,.105,14);tel(t,[J(.76,0,1.31),J(.92,0,1.20),J(1.10,0,1.04)],.115,.066,14)
    for s in(-1,1):
        kapsul(t,J(.76,s*.055,1.36),J(.70,s*.13,1.62),.042,.026,9)
        for a,d in((.44,u*s),(-.50,-u*s)):tel(t,[J(a,s*.115,.80),J(a+d*.5,s*.12,.42),J(a+d,s*.12,.05)],.092 if a>0 else .115,.042,10);kapsul(t,J(a+d,s*.12,.05),J(a+d+.03,s*.12,.0),.05,.055,9)
    n0=len(OB);t.tasi(x,y,z,g);yontu(t,('esek','esek2')[i%2],50+i%8,.024);t=L();kapsul(t,J(1.04,0,1.09),J(1.13,0,1.01),.074,.066,12);t.tasi(x,y,z,g).ob('agiz',50+i%8,False)
    t=L();tel(t,[J(.50,0,1.12),J(.62,0,1.25),J(.72,0,1.40)],.05,.045,8);tel(t,[J(-.72,0,.98),J(-.82,0,.75),J(-.82,0,.42)],.028,.045,8);[kapsul(t,J(.90,s*.092,1.25),J(.905,s*.102,1.25),.016,.013,8) for s in(-1,1)];t.tasi(x,y,z,g).ob('yele',50+i%8,False)
    if yuk:
        r=random.Random(i+3)
        for s,m in((-1,('kirmizi','keten','lacivert')[i%3]),(1,('sari','kirmizi','keten')[i%3])):t=L();[kapsul(t,J(-.38,s*(.36+.02*k),.66+.21*k),J(.32,s*(.36+.02*k),.66+.21*k),.135,.135,12) for k in range(2)];t.tasi(x,y,z,g).ob(m,60+i%8,False)
        t=L();kapsul(t,J(-.30,0,1.20),J(.24,0,1.20),.17,.17,12);t.tasi(x,y,z,g).ob('hasir',60+i%8,False);t=L()
        for a in(-.22,.16):P=[J(a,b_,c_) for b_,c_ in((-.44,.58),(-.53,.72),(-.53,.88),(-.44,1.02),(-.20,1.28),(0,1.385),(.20,1.28),(.44,1.02),(.53,.88),(.53,.72),(.44,.58))];tel(t,P,.016,.016,6)
        t.tasi(x,y,z,g).ob('ahs2',60+i%8,False)
    t=L();tel(t,[J(.98,0,1.12),J(.90,.09,1.30),J(.86,0,1.37),J(.90,-.09,1.30),J(.98,0,1.12)],.012,.012,6);t.tasi(x,y,z,g).ob('kirmizi',60+i%8,False)
