#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define CW 10
#define CH 16
#define W 1280
#define H 720
typedef struct{float x,y,z;}V;
static V v(float x,float y,float z){V a={x,y,z};return a;}
static V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);}
static V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static V mul(V a,float s){return v(a.x*s,a.y*s,a.z*s);}
static V had(V a,V b){return v(a.x*b.x,a.y*b.y,a.z*b.z);}
static V mix(V a,V b,float t){return add(mul(a,1-t),mul(b,t));}
static float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static V nrm(V a){return mul(a,1/sqrtf(dot(a,a)+1e-12f));}
static float cl(float x){return x<0?0:x>1?1:x;}
static float ss(float a,float b,float x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static float hs(int x,int y){unsigned n=x*374761393u+y*668265263u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffff)/65535.f;}
static float ns(float x,float y){int i=floorf(x),j=floorf(y);x-=i;y-=j;x=x*x*(3-2*x);y=y*y*(3-2*y);
 float a=hs(i,j),b=hs(i+1,j),c=hs(i,j+1),d=hs(i+1,j+1);return a+(b-a)*x+(c-a)*y+(a-b-c+d)*x*y;}
static float fb(float x,float y){return .5f*ns(x,y)+.25f*ns(2*x+7,2*y)+.13f*ns(4*x,4*y+3)+.07f*ns(8*x,8*y);}
static float rx(float z){return 5.5f*sinf(z*.075f+.3f)+2*sinf(z*.17f);}
#define HN 1700
static float hm[HN][HN];
#define CX (rx(8)*.55f)
static float DK=1;
static float hgen0(float x,float z){float d=fabsf(x-rx(z));
 float h=-1.0f+1.6f*ss(2.2f,4.4f,d)+.5f*ss(4,9,d)+(fb(x*.35f,z*.35f)-.45f)*1.1f*ss(3,8,d);
 float e=d+7*(fb(x*.09f+9,z*.09f)-.45f);
 float c=ss(14,18,e)*7+ss(19,23,e)*5+ss(26,33,e)*6;
 c+=ss(13,18,e)*1.6f*(fb(x*.5f,z*.5f)-.4f);return h+c;}
static float hgen(float x,float z){float h=hgen0(x,z);float d=hypotf(x-CX,(z-3)*.95f);float n=(fb(x*.9f,z*.9f)-.45f)*.35f;
 return h;}
static float ht(float x,float z){float a=(x+95)*(HN/190.f),b=(z+5)*(HN/230.f);
 if(a<0)a=0;if(a>HN-2)a=HN-2;if(b<0)b=0;if(b>HN-2)b=HN-2;int i=a,j=b;a-=i;b-=j;
 return (hm[j][i]*(1-a)+hm[j][i+1]*a)*(1-b)+(hm[j+1][i]*(1-a)+hm[j+1][i+1]*a)*b;}
/* nesneler: 0 peri bacasi,1 kavak,2 balon */
typedef struct{int k;float x,y,z,r,h,s;}O;
static O ob[420];static int no,nb;
static float sdo(const O*o,V p){float dx=p.x-o->x,dy=p.y-o->y,dz=p.z-o->z,q=sqrtf(dx*dx+dz*dz);
 if(o->k==0){if(q>o->r*1.6f)return (q-o->r*1.2f)*.85f;float t=cl(dy/o->h);float a=atan2f(dz,dx);
  float r=o->r*(1-.62f*powf(t,.8f))*(1+.07f*sinf(a*5+o->s+dy)+.05f*sinf(dy*2.3f+o->s));
  float d1=(dy>o->h?hypotf(dy-o->h,fmaxf(q-r,0)):q-r)*.8f;
  float cy=dy-o->h-.15f*o->r;float cr=o->r*.62f,chh=o->r*.62f;
  float k=sqrtf((q/cr)*(q/cr)+(cy/chh)*(cy/chh)*(cy<0?3.5f:1));float d2=(k-1)*cr*.55f;return d1<d2?d1:d2;}
 if(o->k==1){if(q>o->r*2+.14f)return q-o->r*1.4f;float t=(dy-o->h*.55f)/(o->h*.5f);float k=sqrtf(q*q/(o->r*o->r)+t*t);
  return (k-1)*o->r*.8f+.30f*(ns(p.x*3.1f+o->s,p.y*3.1f+p.z*2.3f)-.5f)+.14f*(ns(p.x*8+p.z*6,p.y*8)-.5f);}
 if(o->k==4){float r=o->r;if(q>r*2+.14f)return q-r*1.4f;float a=atan2f(dz,dx);float y=dy-r*.72f;float rr=r*(1+.09f*fabsf(cosf(a*4+o->s))-.05f);
  float d=(sqrtf(q*q+y*y*1.9f)-rr)*.7f;float st=fmaxf(hypotf(dx-.12f*r*(dy/r-1.2f),dz)-.13f*r,fabsf(dy-1.5f*r)-.28f*r);return d<st?d:st*.8f;}
 if(o->k==6){float y=fmaxf(dy,0);float w=.35f*(ns(p.x*.8f,p.z*.8f)-.5f);return (sqrtf(q*q/(o->r*o->r)+y*y/(o->h*o->h))-1)*fminf(o->r,o->h)*.75f+w;}
 if(o->k==5){float r=o->r;float ax=fabsf(dx)/r,az=fabsf(dz)/r,y=dy/r;float b=fmaxf(fmaxf(ax-1.5f,az-1.15f),fmaxf(y-2.f,-y-1));
  float rf=fmaxf(fmaxf((ax*.62f+(y-3.25f)*.78f),az-1.4f),1.78f-y);float cn=fmaxf(fmaxf(fabsf(dx/r-.8f)-.2f,fabsf(dz/r)-.2f),fmaxf(y-3.5f,1.5f-y));
  float m=b<rf?b:rf;if(cn<m)m=cn;return m*r*.9f;}
 float r=o->r,yy=dy<0?dy*.78f:dy;float d=sqrtf(q*q+yy*yy)-r;
 float bx=fmaxf(fmaxf(fabsf(dx)-.22f*r,fabsf(dz)-.22f*r),fabsf(dy+1.75f*r)-.17f*r);return .85f*(d<bx?d:bx);}
static int cull(V o,V d,float far,int*l){int n=0;float q=d.x*d.x+d.z*d.z;for(int i=0;i<no+nb;i++){O*b=ob+i;float dx=b->x-o.x,dz=b->z-o.z;float t=(dx*d.x+dz*d.z)/q;
 float R=b->r*(b->k==5?2.3f:1.25f)+.3f;if(dx*dx+dz*dz<R*R)t=0;else if(t<0)continue;float ex=dx-d.x*t,ez=dz-d.z*t;if(ex*ex+ez*ez<R*R&&t<far+R)l[n++]=i;}return n;}
static float march(V o,V d,float far,int st,int*id){int l[420],n=cull(o,d,far,l);float t=.05f;*id=-1;
 for(int i=0;i<st&&t<far;i++){V p=add(o,mul(d,t));float m=(p.y-ht(p.x,p.z))*.55f;int k=-1;
  if(p.y>22&&d.y>0&&n==0)return 1e9;
  for(int j=0;j<n;j++){float s=sdo(ob+l[j],p);if(s<m){m=s;k=l[j];}}
  if(m<.004f*t*.5f+.004f){*id=k;return t;}t+=m>.02f?m:.02f;}
 return 1e9;}
static V nor0(V p,int id);static V nor(V p,int id){V n=nor0(p,id);if(id>=0&&ob[id].k==2)return n;float a=(id>=0&&ob[id].k==1)?1.1f:.34f;float f=(id>=0&&ob[id].k==1)?7:3.4f;n.x+=a*(fb(p.x*f+p.y*2,p.z*f)-.47f);n.z+=a*(fb(p.x*f+40,p.z*f+p.y*2)-.47f);n.y+=a*.5f*(fb(p.x*f+80,p.z*f+p.y)-.47f);return nrm(n);}
static V nor0(V p,int id){float e=.05f;if(id<0){e=.1f;return nrm(v(ht(p.x-e,p.z)-ht(p.x+e,p.z),2*e,ht(p.x,p.z-e)-ht(p.x,p.z+e)));}
 O*b=ob+id;return nrm(v(sdo(b,v(p.x+e,p.y,p.z))-sdo(b,v(p.x-e,p.y,p.z)),sdo(b,v(p.x,p.y+e,p.z))-sdo(b,v(p.x,p.y-e,p.z)),sdo(b,v(p.x,p.y,p.z+e))-sdo(b,v(p.x,p.y,p.z-e))));}
static V SUN;static float T;
static V sky(V d){float y=d.y;V c=mix(v(1.0f,.62f,.36f),v(.42f,.45f,.72f),ss(.0f,.32f,y));c=mix(c,v(.10f,.16f,.42f),ss(.28f,.8f,y));
 float s=fmaxf(dot(d,nrm(v(-.42f,.13f,1))),0);c=add(c,mul(v(1,.6f,.25f),.55f*powf(s,18)+1.4f*powf(s,900)));
 float a=d.x/d.z;/* Hasan Dagi silueti */
 float m=.26f*expf(-fabsf(a-.13f)*4.2f)+.17f*expf(-fabsf(a+.12f)*5.5f)+.02f+.02f*fb(a*14,1);
 float cn=fb(a*3+T*.012f,y*13);c=mix(c,v(1,.78f,.68f),.75f*ss(.5f,.72f,cn)*ss(.12f,.3f,y));
 if(y<m){float sn=ss(.55f,.8f,y/m+.25f*(fb(a*30,y*30)-.5f))*ss(.12f,.2f,m);c=mix(mix(v(.42f,.33f,.50f),v(.75f,.52f,.5f),1-y/m),v(1,.88f,.84f),sn);}return c;}
static V alb(V p,V n,int id,float*em){*em=0;if(id<0){float d=fabsf(p.x-rx(p.z));float st=.5f+.5f*sinf(p.y*3.1f+2*fb(p.x*.2f,p.z*.2f)*3);
  V rk=mix(v(.95f,.76f,.58f),v(.80f,.50f,.38f),st*.6f);rk=mul(rk,.86f+.28f*fb(p.x*3.1f+p.y,p.z*3.1f+p.y*2));V gr=mix(v(.30f,.46f,.17f),v(.62f,.58f,.24f),ss(.3f,.6f,fb(p.x*.6f,p.z*.6f)));
  gr=mul(gr,.62f+.8f*ns(p.x*4,p.z*3));rk=mul(rk,.75f+.5f*ns(p.x*2+p.z*2,p.y*4));float g=ss(.72f,.88f,n.y)*(1-ss(3.5f,7,p.y)*.6f);V c=mix(rk,gr,g);return mix(v(.74f,.62f,.45f),c,fmaxf(ss(3.2f,4.4f,d),ss(.9f,1.5f,p.y)));}
 O*b=ob+id;if(b->k==0){float y=p.y-b->y;if(y>b->h*.97f)return v(.42f,.30f,.27f);V c=mix(v(.98f,.84f,.68f),v(.88f,.64f,.50f),.5f+.5f*sinf(y*2.6f+b->s+2*ns(p.x*2,p.z*2)));c=mul(c,.78f+.4f*fb(p.x*4+y*1.3f,p.z*4+y*2.2f));
   float a=atan2f(p.z-b->z,p.x-b->x)*b->r*.8f+b->s;float fy=y/1.45f;int r=floorf(fy);float u=a/1.15f+r*.5f;int q=floorf(u);u-=q;fy-=r;
   if(y>1.2f&&y<b->h*.8f&&hs(q+(int)(b->s*9),r+77)>.42f){float w=fabsf(u-.5f);if(w<.24f&&fy>.2f&&fy<.55f+.28f*sqrtf(fmaxf(0,1-w*w*16))){*em=.55f+.45f*hs(q,r);return v(.16f,.09f,.08f);}}return c;}
 if(b->k==1)return mix(v(.20f,.42f,.14f),v(.82f,.66f,.16f),fmodf(b->s*.37f,1));
 if(b->k==4){float y=p.y-b->y;if(y>1.32f*b->r)return v(.30f,.46f,.14f);float a=atan2f(p.z-b->z,p.x-b->x);return mix(v(1.0f,.50f,.08f),v(.72f,.26f,.05f),powf(1-fabsf(cosf(a*4+b->s)),2));}
 if(b->k==6){V gr=mix(v(.30f,.50f,.17f),v(.66f,.62f,.24f),ss(.3f,.6f,fb(p.x*.6f,p.z*.6f)));return mul(gr,.62f+.8f*ns(p.x*4,p.z*3));}
 if(b->k==5){float r=b->r,X=(p.x-b->x)/r,Y=(p.y-b->y)/r,Zz=(p.z-b->z)/r;if(Y>1.95f&&fabsf(Zz)>1.1f&&fabsf(X)*.62f+(Y-3.25f)*.78f<-.16f)return v(1.3f,1.12f,.82f);
  if(Y>1.8f){if(fabsf(X-.8f)<.24f&&fabsf(Zz)<.24f)return v(.55f,.32f,.26f);float k=sinf(Y*16);return k>.3f?v(1.05f,.32f,.24f):v(.75f,.20f,.17f);}
  if(Zz<-1.1f){if(fabsf(X+.7f)<.38f&&Y<1.35f)return v(.34f,.20f,.12f);if(fabsf(X-.55f)<.5f&&fabsf(Y-1.05f)<.42f){if(fabsf(X-.55f)<.05f||fabsf(Y-1.05f)<.05f)return v(.34f,.20f,.12f);*em=1.0f;return v(.3f,.2f,.1f);}}
  return v(1.3f,1.12f,.82f);}
 float dy=p.y-b->y;if(dy<-1.4f*b->r)return v(.45f,.27f,.13f);int g=floorf((atan2f(p.z-b->z,p.x-b->x)+3.1416f)/6.2832f*10);
 static const float P[5][6]={{.92,.18,.14,1,.85,.3},{.12,.45,.8,1,1,.95},{.95,.5,.1,.6,.1,.25},{.15,.62,.5,1,.9,.45},{.65,.2,.6,1,.7,.25}};const float*q=P[(int)b->s%5]+(g&1)*3;*em=.12f;return v(q[0],q[1],q[2]);}
typedef struct{V n,a,p;float t,sh,em;int m,tr;V d,rf;}G;static G gb[H][W];
static V shade(G*g,int s){ /* 1 taslak 2 hacim 3 renk 4 isik 5 su 6 pencere 7 canli */
 if(s==2){if(g->m==0)return mul(v(.5f,.55f,.7f),.16f);float l=.12f+.75f*cl(.35f+.65f*dot(g->n,nrm(v(-.6f,.7f,-.4f))));l*=1-.75f*cl(g->t/95);if(g->m==2)l=.10f;return mul(v(.86f,.92f,1),l+.05f);}
 V sk=sky(g->d);
 if(s==3){if(g->m==0)return mix(v(.72f,.62f,.66f),v(.3f,.36f,.6f),cl(g->d.y*2));if(g->m==2)return v(.13f,.40f,.45f);return mul(g->a,.62f+.12f*g->n.y);}
 sk=had(sk,mix(v(.30f,.36f,.62f),v(1,1,1),DK));if(g->m==0)return sk;if(s==8)return v(.012f,.02f,.03f);V c;
 if(g->m==2){if(s==4)c=mul(v(.16f,.42f,.46f),.8f);else c=had(g->rf,mix(v(.40f,.48f,.75f),v(1,1,1),DK));}
 else{float df=fmaxf(dot(g->n,SUN),0)*g->sh*(s>=6?.62f:1);float bn=.5f+.5f*g->n.y;c=had(g->a,add(mul(v(1.75f,1.18f,.72f),df),add(mul(v(.30f,.36f,.58f),bn*1.1f),mul(v(.35f,.2f,.13f),.45f))));
  if(g->em>0){V e=s>=6?mul(v(2.6f,1.75f,.55f),g->em):v(0,0,0);c=add(had(c,mix(v(.34f,.42f,.72f),v(1,1,1),DK)),e);return c;}c=had(c,mix(v(.34f,.42f,.72f),v(1,1,1),DK));}
 float f=1-expf(-powf(g->t/125,1.8f));return mix(c,had(v(.93f,.66f,.55f),mix(v(.30f,.36f,.62f),v(1,1,1),DK)),f*.8f);}
int main(int c,char**a){int f0=atoi(a[1]),f1=atoi(a[2]);static float ln[1700];
 for(int j=0;j<HN;j++)for(int i=0;i<HN;i++)hm[j][i]=hgen(i*190.f/HN-95,j*230.f/HN-5);
 float cs[][4]={{-9.5,24,2.1,9.5},{-12.5,29,1.7,7},{9.5,33,2.3,11},{13,28,1.6,6.5},{-7,43,2.0,9},{-15,38,2.2,12},{16.5,41,2.2,10},{7,52,2,10},{-12,56,2.4,12},{14,60,2.3,12},{-3,66,2,9},{-19,50,2,9},{10.5,19,1.3,4.6},{3,76,2.4,11}};
 for(int i=0;i<14;i++){float x=cs[i][0]+rx(cs[i][1])*.6f,z=cs[i][1];ob[no++]=(O){0,x,ht(x,z)-.4f,z,cs[i][2],cs[i][3],i*2.17f+1};}
 for(int i=0;i<70&&no<74;i++){float z=22+hs(i,3)*52,sd=hs(i,5)>.5f?1:-1,x=rx(z)+sd*(4.6f+hs(i,8)*6);int bad=0;for(int k=0;k<14;k++)if(hypotf(ob[k].x-x,ob[k].z-z)<ob[k].r+1.1f)bad=1;if(hypotf(x-CX+2.6f,z-19.5f)<6.5f)bad=1;if(bad)continue;ob[no++]=(O){1,x,ht(x,z)-.2f,z,.55f+.3f*hs(i,9),2.6f+2.6f*hs(i,11),i*1.7f};}
 for(int i=0;i<150&&no<260;i++){float x=-85+170*hs(i,21),z=40+165*hs(i,22);if(fabsf(x-rx(z))<8)continue;int bad=0;float r=1.4f+1.7f*hs(i,23);for(int k=0;k<no;k++)if(ob[k].k==0&&hypotf(ob[k].x-x,ob[k].z-z)<(ob[k].r+r)*.8f)bad=1;if(bad)continue;ob[no++]=(O){0,x,ht(x,z)-.6f,z,r,r*(3.4f+2.6f*hs(i,24)),i*1.31f};}
 int nt=no;static const float bp[][5]={{-16,62,4.2f,31,0},{14,54,3.4f,20,1},{3,96,4.4f,39,2},{-30,110,4,27,3},{33,88,4.3f,33,4},{-6,140,4.4f,29,1},{22,150,4.5f,45,0},{-48,150,4.4f,41,2},{-13,36,3.2f,13,4},{46,140,4.2f,24,3}};
 SUN=nrm(v(-.72f,.46f,-.30f));DK=1;static unsigned char out[H][W][3];static V im[H][W];
 FILE*sf=fopen(a[3],"r");static float st[3000][8];int nst=0;while(nst<3000&&fscanf(sf,"%f %f %f %f %f %f %f %f",st[nst],st[nst]+1,st[nst]+2,st[nst]+3,st[nst]+4,st[nst]+5,st[nst]+6,st[nst]+7)==8)nst++;
 for(int f=f0;f<f1&&f<nst;f++){float*q=st[f];T=q[0];no=nt;nb=0;for(int i=0;i<10;i++)ob[no+nb++]=(O){2,bp[i][0]+.8f*sinf(T*.2f+i),bp[i][3]+.5f*sinf(T*.45f+i*2)+T*.12f,bp[i][1],bp[i][2],0,bp[i][4]+.1f};
  V ro=v(q[1],q[2],q[3]),ta=v(q[4],q[5],q[6]);float fv=q[7];V fw=nrm(sub(ta,ro)),rt=nrm(v(fw.z,0,-fw.x)),up=v(fw.y*rt.z-fw.z*rt.y,fw.z*rt.x-fw.x*rt.z,fw.x*rt.y-fw.y*rt.x);
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){G*g=&gb[y][x];float u=(x+.5f)/W*2-1,w=1-(y+.5f)/H*2;V d=nrm(add(fw,add(mul(rt,u*fv*16/9),mul(up,w*fv))));g->d=d;int id;float t=march(ro,d,205,230,&id);float tw=d.y<0?-(ro.y+.0f)/d.y:1e9;
   g->em=0;g->sh=1;if(tw<t&&tw<205){V p=add(ro,mul(d,tw));float z=p.z+T*1.2f,wv=1/(1+tw*.04f);V n=nrm(v((ns(p.x*2.2f,z*1.1f)-.5f)*.16f*wv,1,(ns(p.x*2.2f+31,z*1.4f)-.5f)*.2f*wv));V r=sub(d,mul(n,2*dot(d,n)));if(r.y<.02f)r.y=.02f;r=nrm(r);int i2;float t2=march(add(p,v(0,.05f,0)),r,50,40,&i2);V rc;if(t2>1e8)rc=sky(r);else{V pp=add(p,mul(r,t2)),nn=nor(pp,i2);float e;V al=alb(pp,nn,i2,&e);rc=mul(had(al,add(mul(v(1.6f,1.1f,.7f),fmaxf(dot(nn,SUN),0)*.8f),v(.3f,.33f,.42f))),.9f);}g->m=2;g->t=tw;g->rf=mix(v(.07f,.30f,.33f),rc,.30f+.6f*powf(1-fmaxf(-d.y,0),4));}
   else if(t>1e8){g->m=0;g->t=400;}
   else{g->m=1;g->t=t;V p=add(ro,mul(d,t));g->n=nor(p,id);g->a=alb(p,g->n,id,&g->em);int i2;V o2=add(p,mul(nor0(p,id),id<0?.45f:.14f));/* yumusak golge: 2 isin */float sh=0;for(int k=0;k<2;k++){V L=nrm(add(SUN,v((hs(x*3+k,y*5+f)-.5f)*.07f,(hs(x*5+k,y*3+f)-.5f)*.07f,(hs(x+k*9,y+f*7)-.5f)*.07f)));sh+=march(o2,L,46,44,&i2)>1e8?.5f:0;}g->sh=sh*.85f+.12f;
     /* ortam kapanmasi */float ao=0,sc=1;V nn=nor0(p,id);for(int k=1;k<=4;k++){float h=.22f*k*k*.6f;V e=add(p,mul(nn,h));float m=(e.y-ht(e.x,e.z))*.8f;for(int b=0;b<nt;b++)if(fabsf(ob[b].x-e.x)<ob[b].r*2+1&&fabsf(ob[b].z-e.z)<ob[b].r*2+1){float s=sdo(ob+b,e);if(s<m)m=s;}ao+=(h-m>0?h-m:0)*sc;sc*=.6f;}ao=cl(1-.55f*ao);g->a=mul(g->a,.35f+.65f*ao);}
   im[y][x]=shade(g,5);}
  for(int y=0;y<H;y++)for(int x=0;x<W;x++){V q=im[y][x];q=mul(q,1.06f);/* yumusak ton */float k[3]={q.x,q.y,q.z};for(int i=0;i<3;i++){float z=k[i];z=z<0?0:z;z=z*(1+z*.10f)/(1+z*.30f)*1.13f;out[y][x][i]=255*cl(z);}}
  fwrite(out,1,sizeof out,stdout);fflush(stdout);}
}
