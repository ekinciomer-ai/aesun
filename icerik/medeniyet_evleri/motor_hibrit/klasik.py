"""Klasik (Yunan/Roma) yapı parçaları: Korint sütun (kor), kiriş, döşeme, devrik sütun, insan rengi, oyma yüz (render019'dan ayrıldı)"""
from ortak import *
import numpy as np
for a,c in dict(mer18=(.90,.86,.78),mer2=(.80,.75,.66),tas=(.76,.69,.57),tas2=(.66,.58,.46),kesme=(.86,.79,.66),krem=(.90,.83,.68),yesil=(.35,.46,.28),mavi=(.22,.38,.52),mor=(.45,.20,.36),bronz=(.66,.44,.16),yazi=(.30,.20,.14),frizz=(.62,.50,.38),kopuk=(.93,.95,.94)).items():M[a]=mat(a,c,.9,o=.7)
M['beyaz']=mat('beyaz',(.93,.94,.93),.5,o=.05);M['su']=mat('su',(.10,.40,.52),.35,o=.05);M['su2']=mat('su2',(.20,.55,.62),.35,o=.08);M['palm']=mat('palm',(.20,.36,.12),.95,o=2)
def yap(t,x,y,z,h,r,det=1):   # Korint başlık yaprakları
    for k,(n,hh,c) in enumerate(((8,.46,.30),(8,.74,.36))):
        for i in range(n):a=2*pi*(i+.5*k)/n;yaprak(t,x+cos(a)*r*.82,y+sin(a)*r*.82,z,a,h*hh,r*.26,r*c)
def kor(t,x,y,z,h,r,k=20,det=0):
    t.kutu(x-r*1.45,x+r*1.45,y-r*1.45,y+r*1.45,z,z+r*.32);t.torna([(r*1.40,z+r*.32),(r*1.44,z+r*.5),(r*1.15,z+r*.62),(r*1.25,z+r*.78),(r*1.04,z+r*.92)],x,y,max(10,k//2 if k>24 else k))
    ch=r*2.25;zt=z+h-ch;t.torna([(r,z+r*.92),(r*.97,z+h*.5),(r*.86,zt)],x,y,k*(3 if det else 1),(lambda a,q:1-.06*abs(sin(12*a))) if det else None)
    t.torna([(r*.84,zt),(r*.92,zt+.06),(r*.88,zt+ch*.45),(r*1.0,zt+ch*.75),(r*1.30,zt+ch*.88)],x,y,max(10,k),None if det else (lambda a,q:1+.07*sin(8*a+9*q)));g=r*1.5;t.kutu(x-g,x+g,y-g,y+g,zt+ch*.88,zt+ch)
    if det:
        yap(t,x,y,zt+.04,ch,r)
        for i in range(4):
            a=pi/4+i*pi/2;P=[(x+cos(a)*r*(1.0+.12*q)+.0,y+sin(a)*r*(1.0+.12*q),zt+ch*(.50+.08*q)) for q in range(5)];tel(t,P,.05,.06,7);kapsul(t,(x+cos(a)*r*1.52-sin(a)*.08,y+sin(a)*r*1.52+cos(a)*.08,zt+ch*.78),(x+cos(a)*r*1.52+sin(a)*.08,y+sin(a)*r*1.52-cos(a)*.08,zt+ch*.78),r*.24,r*.24,12)
def doseme(r,x0,x1,y0,y1,eksik=0,m='yer',z=0.):
    t=T();y=y0
    while y<y1:
        g=r.uniform(1.1,1.6);x=x0+r.random()*.3
        while x<x1:
            w=r.uniform(1.3,2.3)
            if r.random()>=eksik:t.kutu(x+.03,min(x1,x+w-.03),y+.03,y+g-.03,z-.5,z+.05+.03*r.random())
            x+=w
        y+=g
    t.ob(m,1)
def tambur(t,r,x,y,z,s=.5):   # devrik sütun parçası
    a=r.random()*6.3;h=r.uniform(.9,2.6);kapsul(t,(x,y,z+s),(x+h*cos(a),y+h*sin(a),z+s),s,s*.95,16)
def kisi(x,y,z,g,i,kol=None):insan(x,y,z,g,('krem','k2','mavi','k4','mor','yesil','k1')[i%7],90+i%6,kol or (((.5,.15),(.1,-.5)),((.1,-.5),(.1,-.5)),((.55,.3),(.55,.3)))[i%3],1.60+.03*(i%5),0,.09,.95)
Gs=lambda u,q:math.exp(-(u/q)**2)
def yuz(x,y,z,s,g,m,pid,sakal=0,gul=0):   # oyma insan yüzü; g: dönüş, 0 = -Y'ye bakar; s: yarım baş boyu
    c,q0=cos(g),sin(g);J=lambda a,b,e:(x+(a*c+b*q0)*s,y+(a*q0-b*c)*s,z+e*s)
    def yz(X,Z,cp):
        r0=min(1/math.sqrt((X/.80)**2+(Z/1.08)**2+cp**2/1.0+1e-6),1.2);on=max(0,cp)**.5;r1=r0+on*(.21*Gs(X,.11+.05*(Z<0))*Gs(Z+.10,.20)+.10*Gs(X,.10)*Gs(Z-.14,.18))
        for q in(-1,1):r1+=on*(-.13*Gs(X-q*.31,.17)*Gs(Z-.13,.10)+.09*Gs(X-q*.31,.22)*Gs(Z-.32-.05*q*X,.07)+.06*Gs(X-q*.40,.19)*Gs(Z+.20,.18)+.03*Gs(X-q*.12,.07)*Gs(Z+.19,.06))
        zz=Z-.20*gul*X*X*2;return r1+on*(.08*Gs(X,.21)*Gs(zz+.40,.05)-.12*Gs(X,.23)*Gs(zz+.475,.032)+.08*Gs(X,.16)*Gs(zz+.55,.055)+.12*Gs(X,.2)*Gs(Z+.80,.14)+sakal*.16*Gs(X,.45)*Gs(Z+.85,.22)*(1+.25*sin(X*22)))
    t=T();NA,NB=120,90
    for j in range(NB+1):
        ph=.001+(pi*.66)*j/NB
        for k in range(NA):th=2*pi*k/NA;X,Z=sin(ph)*cos(th),sin(ph)*sin(th);q=yz(X,Z,cos(ph));t.v.append(J(q*X,q*cos(ph)*.9,q*Z))
    t.f=[(j*NA+k,j*NA+(k+1)%NA,(j+1)*NA+(k+1)%NA,(j+1)*NA+k) for j in range(NB) for k in range(NA)];t.ob(m,pid,False)
    w=T();[kapsul(w,J(q*.31,.80,.12),J(q*.31,.85,.12),.10*s,.09*s,12) for q in(-1,1)];w.ob(m,pid,False);w=T();[kapsul(w,J(q*.31,.945,.115),J(q*.31,.958,.115),.035*s,.03*s,8) for q in(-1,1)];w.ob('yazi',pid,False);return J
