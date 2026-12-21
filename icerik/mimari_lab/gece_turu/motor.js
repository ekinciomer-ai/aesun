// Mimari Lab şehir motoru: konturlu 3D çizim (tek malzeme, doku kodla, gölge, AO, mürekkep kontur, gece ışıması)
import * as T from 'three';
export {T};
const q=new URLSearchParams(location.search);
export const SS=+(q.get('ss')||1.5),W=+(q.get('w')||1080),H=+(q.get('h')||1920),RW=Math.round(W*SS),RH=Math.round(H*SS);
const cv=document.createElement('canvas');
const R=new T.WebGLRenderer({canvas:cv,antialias:false,preserveDrawingBuffer:true});R.setSize(RW,RH,false);R.autoClear=true;
export const sahne=new T.Scene(),kamera=new T.PerspectiveCamera(26,W/H,15,900);
const SM=+(q.get('sm')||3072);
const U={gunes:{value:new T.Vector3(.55,.9,.62).normalize()},SMx:{value:new T.Matrix4()},sm:{value:null},t:{value:0},gece:{value:0},yolR:{value:999},sokak:{value:1},farP:{value:new T.Vector4(0,-99,0,0)},farD:{value:new T.Vector3(0,0,-1)},k:{value:9},uzo:{value:1},lamba:{value:[]},smp:{value:1/SM},gozu:{value:new T.Vector3()},sis:{value:new T.Color()}};
export const ortam=U;
const NL=20;for(let i=0;i<NL;i++)U.lamba.value.push(new T.Vector4(0,-99,0,0));
const BUY=`in vec4 bz;uniform float k;vec3 buyu(vec3 p){if(k>8.)return p;float u=clamp((k-bz.w)/.22,0.,1.);float c=1.5,e=u<=0.?0.:1.+(c+1.)*pow(u-1.,3.)+c*pow(u-1.,2.);p.y=bz.y+(p.y-bz.y)*e;float x=min(1.,u*3.);p.xz=bz.xz+(p.xz-bz.xz)*x;return p;}`;
const VS=`in vec3 col,loc,nl;in vec2 pi;uniform mat4 SMx;out vec3 vW,vL,vN,vNL,vC;out vec4 vS;flat out vec2 vP;${BUY}
void main(){vL=loc;vNL=nl;vC=col;vP=pi;vec4 w=modelMatrix*vec4(buyu(position),1.);vW=w.xyz;vN=mat3(modelMatrix)*normal;vS=SMx*vec4(w.xyz+normalize(vN)*.12,1.);gl_Position=projectionMatrix*viewMatrix*w;}`;
const FS=`precision highp float;layout(location=0) out vec4 o0;layout(location=1) out vec4 o1;
in vec3 vW,vL,vN,vNL,vC;in vec4 vS;flat in vec2 vP;uniform sampler2D sm;uniform vec3 gunes,gozu,sis;uniform float t,gece,smp,yolR,uzo,sokak;uniform vec4 farP;uniform vec3 farD;uniform vec4 lamba[${NL}];
float h1(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return ns(p)*.5+ns(p*2.1)*.3+ns(p*4.3)*.2;}
vec3 vor(vec2 p){vec2 n=floor(p),f=fract(p);float a=9.,b=9.;vec2 id=vec2(0);for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec2 g=vec2(i,j),o=vec2(h1(n+g),h1(n+g+7.7));float d=length(g+o-f);if(d<a){b=a;a=d;id=n+g;}else if(d<b)b=d;}return vec3(b-a,h1(id+3.),a);}
float cz(float x,float w){float a=fwidth(x)*.75;return 1.-smoothstep(w-a,w+a,abs(x));}   // çizgi
float ag(vec2 u,vec2 s,float w){vec2 g=abs(fract(u/s-.5)-.5)*s;return max(cz(g.x,w),cz(g.y,w));}
float golge(){vec3 p=vS.xyz/vS.w*.5+.5;if(p.x<0.||p.x>1.||p.y<0.||p.y>1.)return 1.;float s=0.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){s+=step(p.z-.0009,texture(sm,p.xy+vec2(i,j)*smp*.9).r);}return s/9.;}
vec3 LS;float LX;vec3 vv,nn;
void lam(vec3 p,float w){vec3 d=p-vW;float r2=dot(d,d);vec3 q=d*inversesqrt(r2);float dn=max(0.,dot(nn,q)*.75+.25);LS+=w*vec3(1.,.70,.34)*dn*(1.-smoothstep(150.,560.,r2))*4.7/(3.4+r2*.085);
 if(nn.y>.7){vec3 hh=normalize(q+vv);LX+=w*pow(max(0.,hh.y),90.)*(1.-smoothstep(200.,860.,r2))*smoothstep(-.1,.5,dot(-vv,farD));}}
void hat(float yan,float boy,float merkez,bool xy){ // yan: yola dik uzaklık, boy: yol boyu
 float b0=floor(boy/84.)*84.,u=boy-b0;float k=floor((u-19.5)/15.);
 for(int i=-1;i<3;i++){float kk=k+float(i),c=b0;if(kk<0.){kk+=4.;c-=84.;}else if(kk>3.){kk-=4.;c+=84.;}float s=mod(kk,2.)<.5?1.:-1.;float L=c+19.5+kk*15.,Y=merkez+s*3.7;lam(xy?vec3(Y,6.9,L):vec3(L,6.9,Y),1.);}}
void main(){
 vec3 N=normalize(vN),n=abs(vNL),c=vC;vec2 u=n.y>.7?vL.xz:(n.x>n.z?vL.zy:vL.xy);bool ust=vNL.y>.7;int P=int(vP.x+.5);if(P==18){if(length(vW.xz)>yolR)discard;P=3;}float em=0.,id=vP.y;
 float br=fb(u*.55)*.10-.05;                              // fırça dokusu
 float uz=length(fwidth(u));float ince=1.-smoothstep(.05,.22,uz);
 if(P==1){vec2 b=u/vec2(.6,.24);b.x+=.5*mod(floor(b.y),2.);float hh=h1(floor(b));vec2 f=fract(b);float m=max(cz(abs(f.x-.5)-.5,.045),cz(abs(f.y-.5)-.5,.10));c*=1.+(hh-.5)*.24*ince;c=mix(c,c*.72,m*.75*ince);}
 else if(P==2){if(ust||n.y>.4){float a=fb(vW.xz*.09),b=ns(vW.xz*vec2(3.2,1.1));c*=.93+.16*a;c=mix(c,c*.90,smoothstep(.74,.80,b)*.55*ince);c=mix(c,c*1.09,smoothstep(.78,.86,ns(vW.xz*vec2(1.3,3.7)+9.))*.6*ince);}
   else{float y=vL.y+.35*sin(vL.x*.35+vL.z*.31)+.2*ns(u*1.2);c=y>-.55?vec3(.36,.25,.17):y>-2.3?vec3(.62,.44,.28):y>-4.2?vec3(.72,.55,.37):vec3(.55,.45,.37);vec3 v=vor(u*.9);c=mix(c,vec3(.80,.74,.64)*(.8+.3*v.y),step(.72,v.y)*step(v.z,.34));c*=.93+.12*ns(u*3.);}}
 else if(P==3){float a=ns(u*9.);c*=.94+.10*fb(u*.6);c+=(step(.80,a)*.07-step(a,.16)*.05)*ince;}
 else if(P==4){vec2 b=floor(u/1.);c*=1.+(h1(b)-.5)*.10;c=mix(c,c*.78,ag(u,vec2(1.),.035)*.8);}
 else if(P==5){float k=n.y>.7?u.y:u.y;vec2 b=vec2(u.x/2.4+h1(vec2(floor(k/.28),3.))*3.,k/.28);c*=1.+(h1(floor(b))-.5)*.20;c=mix(c,c*.70,cz(abs(fract(b.y)-.5)-.5,.07)*.8);c*=.95+.08*ns(vec2(u.x*1.2,k*14.));}
 else if(P==6){float r=dot(normalize(vW-gozu),vec3(.4,.2,.1));float s=fract((u.x*.55+u.y*.8)*.33+.2*r*6.);c=mix(c,vec3(.93,.98,1.),smoothstep(.62,.64,s)*(1.-smoothstep(.76,.78,s))*.55+smoothstep(.82,.83,s)*(1.-smoothstep(.87,.88,s))*.45);c*=.86+.2*clamp(vL.y*.03+.5,0.,1.);float w=h1(floor(vec2(vL.x+vL.z,vL.y)/3.1)+id*31.);if(w<.72){em=gece*.92;c=mix(c,mix(vec3(1.,.80,.42),vec3(1.,.90,.66),h1(vec2(w,2.))),gece);}else c*=1.-.45*gece;}
 else if(P==7){c=mix(vec3(.07,.13,.30),vec3(.16,.30,.58),clamp(fract((u.x+u.y)*.21),0.,1.)*.6);c=mix(c,vec3(.62,.72,.86),ag(u,vec2(.33,.33),.012)*.55*ince);c=mix(c,vec3(.93),ag(u+vec2(0.,0.),vec2(1.,1.98),.04));}
 else if(P==8){float a=sin(vW.x*1.1+t*1.7+3.*ns(vW.xz*.6+t*.25))*sin(vW.z*1.4-t*1.2+2.*ns(vW.zx*.5));c*=.94+.10*fb(vW.xz*.4+t*.1);c=mix(c,vec3(.90,.98,1.),smoothstep(.72,.80,a)*.75);}
 else if(P==9){c*=1.+(h1(floor(u/.5))-.5)*.07;c=mix(c,c*.74,ag(u,vec2(.5),.022)*.8*ince);}
 else if(P==10){c*=.95+.10*fb(u*.8);c=mix(c,c*.80,ag(u,vec2(3.,1.6),.03)*.7);}
 else if(P==11||P==17){float k=P==11?1.7:3.6;vec3 v=vor(u*k);c*=.74+.46*v.y;c=mix(c*.42,c,smoothstep(.03,.12,v.x));}
 else if(P==12){vec3 v=vor(u*.8);c=mix(c,c*1.3,step(.8,v.y)*step(v.z,.3));c*=.92+.16*fb(u*1.4);}
 else if(P==13){c*=.95+.08*ns(u*7.)+.06*fb(u*.4);}
 else if(P==14){float a=fb(u*1.5+vNL.xz);vec3 v=vor(u*2.3+vNL.xz*2.);c*=.84+.30*a;c=mix(c,c*1.20,step(.62,v.y)*step(v.z,.42)*ince);c=mix(c,c*.78,step(v.y,.22)*step(v.z,.40)*ince);}
 else if(P==15){em=mix(.12,1.,gece);c=mix(c,c*1.1,gece);}
 else if(P==16){float s=fract(vL.z*.22-t*.9);c=mix(c,c*1.35+.10,smoothstep(.0,.04,s)*(1.-smoothstep(.30,.34,s)));}
 else if(P==22){float a=abs(fract(u.x/1.6)-.5)*2.;c=mix(c*.70,c*1.10,smoothstep(.25,.6,a));c*=.9+.2*ns(u*vec2(.6,2.4));}
 else if(P==20||P==21){ // cephe: pencere ızgarası
   vec2 g=vec2(P==20?3.:1.6,3.2);vec2 b=floor(vec2(u.x/g.x+50.,u.y/g.y));vec2 f=(fract(vec2(u.x/g.x+50.,u.y/g.y))-.5)*g;vec2 hs=P==20?vec2(.98,.88):vec2(.70,1.32);
   if(!ust&&n.y<.7){float d=max(abs(f.x)-hs.x,abs(f.y-.05)-hs.y),a=max(fwidth(u.x),fwidth(u.y))*.8;float ic=1.-smoothstep(-a,a,d);
    float w=h1(b+id*17.+n.x*5.);vec3 cam=mix(vec3(.30,.47,.60),vec3(.55,.74,.84),clamp(f.y/2.6+.5,0.,1.));float s=f.x*.7+f.y;cam=mix(cam,vec3(.86,.95,.98),smoothstep(.15,.2,s)*(1.-smoothstep(.45,.5,s))*.6);if(w>.66)cam=mix(cam,vec3(.93,.88,.78),step(P==20?-.05:-9.,f.x)*step(.0,1.)*.75);
    float yan=step(h1(b+id*9.+3.),.60);cam=mix(cam,yan>.5?mix(vec3(1.,.76,.36),vec3(1.,.90,.64),w):cam*.35,gece);
    c=mix(c*(1.+br),cam,ic);em=ic*yan*gece*.85;float cer=(1.-smoothstep(.05,.05+a*1.5,abs(d)))+(P==20?ic*cz(f.x,.035):0.);c=mix(c,vec3(.14,.15,.19),clamp(cer,0.,1.)*.85);
    if(P==20){float den=step(abs(f.x),1.12)*step(abs(f.y+.93),.07);c=mix(c,vec3(.93,.92,.88),den);}}}
 if(P!=20&&P!=21&&P!=15)c*=1.+br;
 float nl=dot(N,gunes),g=smoothstep(.02,.09,nl);if(g>0.)g*=golge();
 vec3 isik=mix(vec3(.60,.66,.86),vec3(1.10,1.05,.94),g);isik*=.93+.09*N.y;isik=mix(isik,isik*vec3(.92,.95,1.02),step(abs(N.y),.5)*(1.-g)*.6);
 vec3 gi=mix(vec3(.17,.21,.40),vec3(.30,.36,.58),g)*(1.+.12*N.y);
 if(gece>.01){vec3 L=vec3(0);for(int i=0;i<${NL};i++){vec3 d=lamba[i].xyz-vW;float r2=dot(d,d);L+=lamba[i].w*vec3(1.,.72,.38)*max(0.,dot(N,normalize(d))*.7+.3)/(1.+r2*.045);}gi+=L*1.15;
  if(sokak>.01){LS=vec3(0);LX=0.;nn=N;vv=normalize(gozu-vW);float a=clamp(floor(vW.x/84.+.5),-2.,2.)*84.,b=clamp(floor(vW.z/84.+.5),-2.,0.)*84.;
   if(vW.z>-250.&&(vW.z<72.||a==0.))hat(vW.x,vW.z,a,true);if(abs(vW.x)<336.)hat(vW.z,vW.x,b,false);
   if(abs(a)+abs(b)>1.)lam(vec3(a+4.2,7.4,b+4.2),1.);else{lam(vec3(0.,9.,0.),1.6);}
   gi+=LS*sokak;if(P==3)gi+=LX*vec3(1.,.74,.40)*2.6*sokak*(.55+.9*fb(vW.xz*.35));}
  if(farP.w>0.){vec3 d=vW-farP.xyz;float r=length(d);d/=r;float a2=dot(d,farD);float yu=1.-smoothstep(-.01,.10,d.y);float g2=smoothstep(.72,.96,a2)*(.12+.88*yu)*farP.w*(1.-smoothstep(45.,120.,r))*smoothstep(1.5,9.,r)*2.25/(1.+r*r*.0032);gi+=vec3(1.,.95,.82)*g2*(max(0.,dot(N,-d))*.6+.42);}
 }
 vec3 s=c*mix(isik,gi,gece);s=mix(s,c*mix(1.,1.12,gece),clamp(em,0.,1.));
 float uzak=smoothstep(520.,1150.,length(vW-gozu)/uzo);s=mix(s,sis,uzak*mix(.75,1.,gece));
 o0=vec4(s,em*gece);o1=vec4(N*.5+.5,fract(id*.137+vC.r*3.1+vC.g*5.7+vC.b*7.3+vP.x*.071));}`;
export const MAT=new T.ShaderMaterial({glslVersion:T.GLSL3,vertexShader:VS,fragmentShader:FS,uniforms:U,side:T.DoubleSide});
const DM=new T.ShaderMaterial({glslVersion:T.GLSL3,uniforms:{k:{value:9}},vertexShader:BUY+`void main(){gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(buyu(position),1.);}`,fragmentShader:`precision highp float;out vec4 o;void main(){o=vec4(1);}`,side:T.DoubleSide});
const rt=(w,h,o={})=>new T.WebGLRenderTarget(w,h,{minFilter:T.LinearFilter,magFilter:T.LinearFilter,generateMipmaps:false,...o});
const gb=rt(RW,RH,{count:2});gb.textures[1].minFilter=gb.textures[1].magFilter=T.NearestFilter;gb.depthTexture=new T.DepthTexture(RW,RH,T.FloatType);
const st=rt(SM,SM);st.depthTexture=new T.DepthTexture(SM,SM,T.FloatType);U.sm.value=st.depthTexture;
const b1=rt(RW>>2,RH>>2),b2=rt(RW>>2,RH>>2);
const gk=new T.OrthographicCamera(-1,1,1,-1,1,1300);
const fsS=new T.Scene(),fsC=new T.OrthographicCamera(-1,1,1,-1,0,1),fsQ=new T.Mesh(new T.PlaneGeometry(2,2));fsQ.frustumCulled=false;fsS.add(fsQ);
const fv=`out vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`;
const BL=new T.ShaderMaterial({glslVersion:T.GLSL3,vertexShader:fv,uniforms:{a:{value:null},d:{value:new T.Vector2()},ilk:{value:0}},fragmentShader:`precision highp float;in vec2 v;out vec4 o;uniform sampler2D a;uniform vec2 d;uniform float ilk;void main(){vec3 s=vec3(0);float w=0.;for(int i=-7;i<=7;i++){float g=exp(-float(i*i)/18.);vec4 c=texture(a,v+d*float(i));s+=(ilk>.5?c.rgb*c.a:c.rgb)*g;w+=g;}o=vec4(s/w,1.);}`,depthTest:false});
const PS=new T.ShaderMaterial({glslVersion:T.GLSL3,vertexShader:fv,depthTest:false,uniforms:{c:{value:gb.textures[0]},n:{value:gb.textures[1]},z:{value:gb.depthTexture},b:{value:b1.texture},px:{value:new T.Vector2(1/RW,1/RH)},nf:{value:new T.Vector2(kamera.near,kamera.far)},gece:U.gece,e:{value:Math.max(.75,SS*.95*Math.min(W,H)/1080)},fp:{value:1},asp:{value:W/H},uzo:U.uzo,gok:{value:0},cr:{value:new T.Vector3()},cu:{value:new T.Vector3()},cf:{value:new T.Vector3()},ay:{value:new T.Vector3(-.35,.42,-.84).normalize()}},
fragmentShader:`precision highp float;in vec2 v;out vec4 o;uniform sampler2D c,n,z,b;uniform vec2 px,nf;uniform float gece,e,fp,asp,uzo,gok;uniform vec3 cr,cu,cf,ay;
float L(vec2 u){float d=texture(z,u).r;return nf.x*nf.y/(nf.y-d*(nf.y-nf.x));}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec4 k=texture(c,v);float d=L(v);vec4 m=texture(n,v);float ed=0.,ei=0.;vec3 N=m.xyz*2.-1.;
 for(int i=0;i<4;i++){vec2 q=(i==0?vec2(1,0):i==1?vec2(0,1):i==2?vec2(.7,.7):vec2(.7,-.7))*px*e;float a=L(v+q),g=L(v-q);ed=max(ed,smoothstep(.0011,.0030,abs(a+g-2.*d)/d));
  vec4 A=texture(n,v+q),B=texture(n,v-q);ed=max(ed,.80*smoothstep(.25,.55,length(A.xyz-B.xyz)));ei=max(ei,step(.004,abs(A.w-B.w)));}
 float ao=0.;float r=min(fp/d,.045);float a0=h(gl_FragCoord.xy)*6.28;for(int i=0;i<10;i++){float f=(float(i)+.5)/10.,an=a0+float(i)*2.4;vec2 q=vec2(cos(an),sin(an)*asp)*r*f*2.1;float s=2.*d-L(v+q)-L(v-q);ao+=smoothstep(.10,.75,s)*(1.-smoothstep(2.6,5.5,s));}
 ao=1.-ao/10.*.80;vec3 s=k.rgb;s*=mix(vec3(ao*.92+.02,ao*.94+.02,ao*.96+.04),vec3(1.),min(1.,k.a+gece*.35));
 float uz=(1.-smoothstep(260.,620.,d/uzo)*.6)*mix(1.,.62,smoothstep(1.,2.2,uzo));float cz=max(ed,ei*.62)*uz;if(d>nf.y*.97)cz=0.;
 s=mix(s,mix(vec3(.11,.10,.15),vec3(.03,.04,.10),gece),cz*.88);
 if(gok>.5&&d>nf.y*.97){vec3 q=normalize(cf+cr*(v.x*2.-1.)+cu*(v.y*2.-1.));float y=max(0.,q.y);s=mix(vec3(.17,.19,.36),vec3(.025,.04,.13),smoothstep(0.,.45,y));s+=vec3(.30,.17,.07)*exp(-y*13.);
  vec2 g=vec2(atan(q.x,q.z)*38.,q.y*44.);vec2 c0=floor(g);float hs=h(c0);vec2 o2=fract(g)-.5-.3*vec2(h(c0+3.)-.5,h(c0+9.)-.5);if(hs>.80)s+=vec3(.9,.95,1.)*(1.-smoothstep(.03,.085,length(o2)))*(hs-.8)*5.*smoothstep(.06,.25,y);
  float m2=dot(q,ay);s=mix(s,vec3(1.,.97,.86)*(.90+.1*h(floor(q.xy*60.))),smoothstep(.99905,.99925,m2));s+=vec3(.35,.38,.5)*exp((m2-1.)*180.)*.6;}
 s+=texture(b,v).rgb*gece*.95;
 float lu=dot(s,vec3(.3,.59,.11));s=mix(vec3(lu),s,1.10);s=(s-.5)*1.045+.5;
 s*=1.-.16*pow(length((v-.5)*vec2(.9,1.)),2.4)*2.;o=vec4(s,1.);}`});
window.PSnf=(a,b)=>PS.uniforms.nf.value.set(a,b);
const cik=document.createElement('canvas');cik.width=W;cik.height=H;const cx=cik.getContext('2d',{alpha:false});cx.imageSmoothingQuality='high';
export function gokyuzu(){const p=PS.uniforms,e=kamera.matrixWorld.elements,t=Math.tan(kamera.fov*Math.PI/360);p.gok.value=1;p.cr.value.set(e[0],e[1],e[2]).multiplyScalar(t*kamera.aspect);p.cu.value.set(e[4],e[5],e[6]).multiplyScalar(t);p.cf.value.set(-e[8],-e[9],-e[10]);}
export function ciz(hedef,yari){
 kamera.updateMatrixWorld();gokyuzu();U.gozu.value.copy(kamera.position);
 const g=U.gunes.value;gk.position.copy(hedef).addScaledVector(g,600);gk.up.set(0,1,0);gk.lookAt(hedef);gk.left=-yari;gk.right=yari;gk.top=yari;gk.bottom=-yari;gk.near=60;gk.far=1200;gk.updateProjectionMatrix();gk.updateMatrixWorld();
 U.SMx.value.multiplyMatrices(gk.projectionMatrix,gk.matrixWorldInverse);
 const bg=sahne.background;sahne.background=null;sahne.overrideMaterial=DM;R.setRenderTarget(st);R.clear();R.render(sahne,gk);sahne.overrideMaterial=null;sahne.background=bg;
 R.setClearColor(U.sis.value,0);R.setRenderTarget(gb);R.clear();R.render(sahne,kamera);
 if(U.gece.value>.01){fsQ.material=BL;const x=BL.uniforms;x.a.value=gb.textures[0];x.ilk.value=1;x.d.value.set(5/RW,0);R.setRenderTarget(b2);R.render(fsS,fsC);x.a.value=b2.texture;x.ilk.value=0;x.d.value.set(0,5/RH);R.setRenderTarget(b1);R.render(fsS,fsC);}
 PS.uniforms.fp.value=1/(2*Math.tan(kamera.fov*Math.PI/360))/ (W/H);
 fsQ.material=PS;R.setRenderTarget(null);R.render(fsS,fsC);cx.drawImage(cv,0,0,W,H);return cik;}
// --- geometri kurucu
const m4=new T.Matrix4(),v3=new T.Vector3(),KB=new T.BoxGeometry(1,1,1),col=new T.Color();
const rgb=h=>[(h>>16&255)/255,(h>>8&255)/255,(h&255)/255];
const OB=function(r,sc,c,g,m){m.uniforms.k.value=this.k;m.uniformsNeedUpdate=true;};
export class Parca{constructor(){this.p=[];this.n=[];this.c=[];this.i=[];this.l=[];this.nl=[];this.b=[];this.x=[];this.k=0;this.no=Math.random();this.K=new T.Matrix4();this.Kn=new T.Matrix3();this.bz=[0,0,0,0];}
 kok(x=0,y=0,z=0,ry=0,s=1){this.K.compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(0,ry,0)),new T.Vector3(s,s,s));this.Kn.getNormalMatrix(this.K);this.no=Math.random();return this;}
 nes(x,z,g=0,y=0){this.bz=[x,y,z,g];return this;}
 ekle(g,M,renk,pat=0){const P=g.attributes.position,N=g.attributes.normal,ix=g.index,nm=new T.Matrix3().getNormalMatrix(M),c=rgb(renk);for(let i=0;i<P.count;i++){v3.fromBufferAttribute(P,i).applyMatrix4(M);this.l.push(v3.x,v3.y,v3.z);v3.applyMatrix4(this.K);this.p.push(v3.x,v3.y,v3.z);v3.fromBufferAttribute(N,i).applyMatrix3(nm).normalize();this.nl.push(v3.x,v3.y,v3.z);v3.applyMatrix3(this.Kn).normalize();this.n.push(v3.x,v3.y,v3.z);this.c.push(...c);this.i.push(pat,this.no);this.b.push(...this.bz);}
  if(ix)for(let i=0;i<ix.count;i++)this.x.push(this.k+ix.getX(i));else for(let i=0;i<P.count;i++)this.x.push(this.k+i);this.k+=P.count;return this;}
 k3(w,h,d,x,y,z,renk,pat=0,o={}){m4.compose(new T.Vector3(x,y+h/2,z),new T.Quaternion().setFromEuler(new T.Euler(o.rx||0,o.ry||0,o.rz||0,'YXZ')),new T.Vector3(w,h,d));return this.ekle(KB,m4,renk,pat);}
 sil(r1,r2,h,x,y,z,renk,pat=0,o={}){const g=new T.CylinderGeometry(r1,r2,h,o.s||20);m4.compose(new T.Vector3(x,y+(o.yat?0:h/2),z),new T.Quaternion().setFromEuler(new T.Euler(o.rx||0,o.ry||0,o.rz||0)),new T.Vector3(1,1,1));return this.ekle(g,m4,renk,pat);}
 top(r,x,y,z,renk,pat=0,o={}){const g=new T.IcosahedronGeometry(r,o.d??2);if(o.sm!==0){const P=g.attributes.position,N=g.attributes.normal;for(let i=0;i<P.count;i++){v3.fromBufferAttribute(P,i).normalize();N.setXYZ(i,v3.x,v3.y,v3.z);}}m4.compose(new T.Vector3(x,y,z),new T.Quaternion(),new T.Vector3(1,o.sy||1,1));return this.ekle(g,m4,renk,pat);}
 sekil(pts,h,x,y,z,renk,pat=0,o={}){const s=new T.Shape(pts.map(p=>new T.Vector2(p[0],p[1])));const g=new T.ExtrudeGeometry(s,{depth:h,bevelEnabled:false,curveSegments:24});m4.compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(o.rx??0,o.ry||0,0,'YXZ')),new T.Vector3(1,1,1));return this.ekle(g,m4,renk,pat);}
 halka(r0,r1,h,x,y,z,renk,pat=0){const s=new T.Shape();s.absarc(0,0,r1,0,Math.PI*2,false);if(r0>0){const k=new T.Path();k.absarc(0,0,r0,0,Math.PI*2,true);s.holes.push(k);}const g=new T.ExtrudeGeometry(s,{depth:h,bevelEnabled:false,curveSegments:64});m4.compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(-Math.PI/2,0,0)),new T.Vector3(1,1,1));return this.ekle(g,m4,renk,pat);}
 geo(){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(this.p,3));g.setAttribute('normal',new T.Float32BufferAttribute(this.n,3));g.setAttribute('col',new T.Float32BufferAttribute(this.c,3));g.setAttribute('pi',new T.Float32BufferAttribute(this.i,2));g.setAttribute('loc',new T.Float32BufferAttribute(this.l,3));g.setAttribute('nl',new T.Float32BufferAttribute(this.nl,3));g.setAttribute('bz',new T.Float32BufferAttribute(this.b,4));g.setIndex(this.x);return g;}
 ag(x=0,y=0,z=0,ust=sahne){const m=new T.Mesh(this.geo(),MAT);m.k=9;m.onBeforeRender=OB;m.position.set(x,y,z);m.frustumCulled=false;ust.add(m);return m;}}
export const klon=(g,x,y,z,ry=0,s=1)=>{const m=new T.Mesh(g,MAT);m.k=9;m.onBeforeRender=OB;m.position.set(x,y,z);m.rotation.y=ry;m.scale.setScalar(s);m.userData.s=s;m.frustumCulled=false;sahne.add(m);return m;};
export const uzat=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),yum=x=>{x=uzat(x);return x*x*(3-2*x);},zip=x=>{x=uzat(x);const c=1.55;return 1+(c+1)*(x-1)**3+c*(x-1)**2;},kar=(a,b,u)=>a+(b-a)*u;
let to=7;export const rs=()=>(to=(to*16807)%2147483647)/2147483647;
