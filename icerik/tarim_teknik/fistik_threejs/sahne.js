import * as T from 'three';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||540),H=Math.round(W*16/9);
const Z=await (await fetch('/zaman.json')).json();
const METIN=["Bu bitki çiçeğini havada açar, ama meyvesini toprağın altına gömer!","Yer fıstığı bir kök değildir. Nohudun ve fasulyenin akrabası, yani bir baklagildir.","Sabah sarı bir çiçek açar, kendi kendini döller ve kısa sürede solar.","Sonra tuhaf bir şey olur. Solan çiçeğin dibinden iğne gibi bir sap uzar ve aşağıya, toprağa yönelir. Bilimdeki adı, ginofor.","Ucunda, döllenmiş tohum taslağını taşır. Toprağı deler ve iki ila sekiz santim derine iner.","Karanlıkta uzaması durur. Yana döner, şişer ve kabuğunu örer. İçinde fıstıklar büyür.","Toprağa ulaşamayan iğne ise kurur, fıstık vermez.","Üstelik kabuk, kalsiyumu kökten değil, doğrudan çevresindeki topraktan çeker. Kalsiyum azsa kabuğun içi boş kalır.","Bu yüzden çiftçi, çiçek başlarken toprağı çapalayıp gevşetir. İğnenin yolu açılır.","Yani yediğin her fıstık, bir zamanlar havada açan sarı bir çiçekti."];
const B=[],S=[];{let t=Z.bas;Z.parca.forEach((d,i)=>{B[i]=t;S[i]=t+d;t+=d+Z.ara})}
const SURE=S[9]+1.6;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lp=(a,b,k)=>a+(b-a)*k,sm=k=>{k=cl(k);return k*k*(3-2*k)};
const es=(t,a,b)=>sm((t-a)/(b-a));const out=k=>1-Math.pow(1-cl(k),3);
const sahne=t=>{let i=0;for(let k=0;k<10;k++)if(t>=B[k]-Z.ara/2)i=k;return i};
const kp=(t,i)=>cl((t-B[i])/(S[i]-B[i]));
// rastgele + gürültü
let sd=7;const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},rr=(a,b)=>a+(b-a)*R();
const P=new Uint8Array(512);for(let i=0;i<256;i++)P[i]=i;for(let i=255;i>0;i--){const j=R()*(i+1)|0;[P[i],P[j]]=[P[j],P[i]]}for(let i=0;i<256;i++)P[i+256]=P[i];
const vn=(x,y)=>{const X=Math.floor(x),Y=Math.floor(y),u=sm(x-X),v=sm(y-Y),h=(a,b)=>P[(P[a&255]+b)&255]/255;return lp(lp(h(X,Y),h(X+1,Y),u),lp(h(X,Y+1),h(X+1,Y+1),u),v)};
const fb=(x,y,o=5)=>{let s=0,a=.5;for(let i=0;i<o;i++){s+=a*vn(x,y);x*=2.03;y*=2.03;a*=.5}return s};
const gl=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});gl.setSize(W,H,false);
gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFSoftShadowMap;gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=1.02;
const sc=new T.Scene(),cam=new T.PerspectiveCamera(34,W/H,.05,80);
sc.fog=new T.Fog(0xcfe0d8,9,30);
function doku(n,m,f,srgb=true){const c=document.createElement('canvas');c.width=n;c.height=m;const x=c.getContext('2d'),d=x.createImageData(n,m);for(let j=0;j<m;j++)for(let i=0;i<n;i++){const q=f(i/n,j/m),k=(j*n+i)*4;d.data[k]=q[0];d.data[k+1]=q[1];d.data[k+2]=q[2];d.data[k+3]=255}x.putImageData(d,0,0);const t=new T.CanvasTexture(c);t.colorSpace=srgb?T.SRGBColorSpace:T.NoColorSpace;t.anisotropy=8;t.wrapS=t.wrapT=T.RepeatWrapping;return t}
// gökyüzü + ortam ışığı
const gok=doku(8,256,(u,v)=>{const k=Math.pow(v,1.1);return[lp(92,236,k),lp(160,232,k),lp(205,205,k)]});gok.wrapT=T.ClampToEdgeWrapping;
const kub=new T.Mesh(new T.SphereGeometry(40,24,16),new T.MeshBasicMaterial({map:gok,side:T.BackSide,fog:false}));sc.add(kub);
{const pm=new T.PMREMGenerator(gl),s2=new T.Scene();s2.add(new T.Mesh(new T.SphereGeometry(10,24,16),new T.MeshBasicMaterial({map:gok,side:T.BackSide})));const y=new T.Mesh(new T.CircleGeometry(12,20),new T.MeshBasicMaterial({color:0x5b4026}));y.rotation.x=-Math.PI/2;y.position.y=-1;s2.add(y);sc.environment=pm.fromScene(s2).texture;sc.environmentIntensity=.55}
const gun=new T.DirectionalLight(0xffe2b4,3.1);gun.position.set(-3.2,6,5.2);gun.castShadow=true;gun.shadow.mapSize.set(2048,2048);Object.assign(gun.shadow.camera,{left:-4,right:4,top:4.5,bottom:-3,near:1,far:18});gun.shadow.bias=-.0006;gun.shadow.normalBias=.02;gun.shadow.radius=5;sc.add(gun);
const arka=new T.DirectionalLight(0xbfe0ff,.9);arka.position.set(4,3,-5);sc.add(arka);
const alt=new T.PointLight(0xffc27a,0,5,1.6);alt.position.set(.9,-.55,1.5);sc.add(alt);
// TOPRAK kesiti
const TW=9,TD=3.2;
const yuz=(u,v)=>{const x=u*TW,y=v*TD;let k=fb(x*2.1,y*2.4+3)*.6+fb(x*9,y*9)*.4;const kat=sm((y-.25+fb(x*1.2,7)*.5)/.9);let r=lp(104,150,kat),g=lp(68,98,kat),b=lp(43,58,kat);const m=.52+k*.95;return[k,kat,r*m,g*m,b*m]};
const taslar=[];for(let i=0;i<170;i++)taslar.push([R(),Math.pow(R(),.8),rr(.0025,.008),rr(.55,.9),R()]);
const tN=2048,tM=Math.round(tN*TD/TW);
function yuzDoku(mod){const c=document.createElement('canvas');c.width=tN;c.height=tM;const x=c.getContext('2d'),d=x.createImageData(tN,tM);for(let j=0;j<tM;j++)for(let i=0;i<tN;i++){const q=yuz(i/tN,j/tM),k=(j*tN+i)*4,g=fb(i*.11,j*.11,3);if(mod){const h=(q[0]*.55+g*.45)*255;d.data[k]=d.data[k+1]=d.data[k+2]=h}else{const m=.8+g*.4;d.data[k]=q[2]*m;d.data[k+1]=q[3]*m;d.data[k+2]=q[4]*m}d.data[k+3]=255}x.putImageData(d,0,0);
 for(const s of taslar){const X=s[0]*tN,Y=s[1]*tM+8,r=s[2]*tN*.6;x.save();x.translate(X,Y);x.rotate(s[4]*3);const g=x.createLinearGradient(-r*.5,-r,r*.5,r);if(mod){g.addColorStop(0,'#fff');g.addColorStop(1,'#777')}else{const l=110+s[4]*70;g.addColorStop(0,`rgb(${l+35},${l+22},${l+5})`);g.addColorStop(1,`rgb(${l*.6},${l*.5},${l*.4})`)}x.fillStyle=g;x.beginPath();for(let q=0;q<9;q++){const a=q/9*6.283,e=r*(.8+.3*vn(q*1.7+s[4]*50,s[0]*90));x.lineTo(Math.cos(a)*e,Math.sin(a)*e*s[3])}x.closePath();if(!mod){x.shadowColor='rgba(20,10,4,.7)';x.shadowBlur=6;x.shadowOffsetY=4}x.fill();x.restore()}
 const t=new T.CanvasTexture(c);t.colorSpace=mod?T.NoColorSpace:T.SRGBColorSpace;t.anisotropy=8;return t}
const on=new T.Mesh(new T.PlaneGeometry(TW,TD,260,90),new T.MeshStandardMaterial({map:yuzDoku(0),bumpMap:yuzDoku(1),bumpScale:5,roughness:.96,envMapIntensity:.7}));
{const p=on.geometry.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i);p.setZ(i,(fb(x*3+9,y*3+9)-.5)*.13*cl((TD/2-y)/.12));if(y>TD/2-.001)p.setY(i,y+(fb(x*2.2,1)-.5)*.13)}on.geometry.computeVertexNormals()}
on.position.set(0,-TD/2,0);on.receiveShadow=true;sc.add(on);
const ustMap=doku(512,512,(u,v)=>{const k=fb(u*16,v*16),g=fb(u*70,v*70,3),m=.5+k*.7+g*.35;return[128*m,88*m,56*m]});ustMap.repeat.set(5,5);
const ustB=doku(512,512,(u,v)=>{const h=(fb(u*20,v*20)*.6+fb(u*80,v*80,3)*.4)*255;return[h,h,h]},false);ustB.repeat.set(5,5);
const ust=new T.Mesh(new T.PlaneGeometry(26,24,240,220),new T.MeshStandardMaterial({map:ustMap,bumpMap:ustB,bumpScale:6,roughness:1}));ust.rotation.x=-Math.PI/2;ust.position.z=-12;
{const p=ust.geometry.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=-12-y;const kenar=(fb(x*2.2,1)-.5)*.13;const uz=cl(-z/.6);if(z>-.001)p.setY(i,y-.045);p.setZ(i,z>-.001?kenar-.03:lp(kenar,(fb(x*1.7,y*1.7)-.5)*.28+.10*Math.cos((z+.35)*2.4)-.05,uz))}ust.geometry.computeVertexNormals()}ust.receiveShadow=true;sc.add(ust);
// kesekler
{const g=new T.IcosahedronGeometry(1,1);const p=g.attributes.position;for(let i=0;i<p.count;i++){const v=new T.Vector3().fromBufferAttribute(p,i),k=.75+.5*vn(v.x*2+5,v.y*2+v.z*3+5);p.setXYZ(i,v.x*k,v.y*k*.8,v.z*k)}g.computeVertexNormals();
const m=new T.InstancedMesh(g,new T.MeshStandardMaterial({color:0x8a5f3d,roughness:1,bumpMap:ustB,bumpScale:3}),420),o=new T.Object3D(),c=new T.Color();for(let i=0;i<420;i++){const z=-Math.pow(R(),2)*8-.02;o.position.set(rr(-5,5),rr(-.02,.03),z);o.scale.setScalar(rr(.015,.075));o.rotation.set(R()*6,R()*6,R()*6);o.updateMatrix();m.setMatrixAt(i,o.matrix);m.setColorAt(i,c.setHSL(.075,.38,rr(.24,.42)))}m.castShadow=m.receiveShadow=true;sc.add(m)}
// YAPRAK
const yMap=doku(256,256,(u,v)=>{const x=Math.abs(u-.5)*2,dm=Math.exp(-Math.pow(x*16,2)),yan=Math.pow(Math.abs(Math.sin((v*9-x*2.4)*Math.PI)),18)*.55*(1-dm),n=fb(u*12,v*12);const a=Math.max(dm,yan);return[lp(58+n*46,150,a*.75),lp(112+n*52,186,a*.7),lp(34+n*18,92,a*.7)]});yMap.wrapS=yMap.wrapT=T.ClampToEdgeWrapping;
const yMat=new T.MeshPhysicalMaterial({map:yMap,side:T.DoubleSide,roughness:.52,sheen:.3,sheenColor:new T.Color(0xbfe58a),emissive:0x2c4a0c,emissiveIntensity:.28});
function yaprakcik(L=.42,G=.2){const n=10,m=6,pos=[],uv=[],ix=[];for(let j=0;j<=n;j++)for(let i=0;i<=m;i++){const v=j/n,s=i/m*2-1,w=G*Math.pow(Math.sin(Math.PI*Math.pow(v,.78)),.72)*(v<1?1:0);pos.push(s*w,v*L,-.18*L*v*v+.32*w*Math.abs(s)*Math.abs(s)+.012*Math.sin(v*14+s*3));uv.push(i/m,v)}for(let j=0;j<n;j++)for(let i=0;i<m;i++){const a=j*(m+1)+i;ix.push(a,a+1,a+m+1,a+1,a+m+2,a+m+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();return g}
const yG=yaprakcik(),sapMat=new T.MeshStandardMaterial({color:0x7fa04a,roughness:.6}),sapMor=new T.MeshStandardMaterial({color:0x93903f,roughness:.6});
const tup=(pts,r0,r1,m,seg=40,yn=9)=>{const c=new T.CatmullRomCurve3(pts),g=new T.TubeGeometry(c,seg,1,yn,false),p=g.attributes.position,q=new T.Vector3();for(let i=0;i<=seg;i++){c.getPointAt(i/seg,q);const r=lp(r0,r1,i/seg);for(let j=0;j<=yn;j++){const k=i*(yn+1)+j;p.setXYZ(k,q.x+(p.getX(k)-q.x)*r,q.y+(p.getY(k)-q.y)*r,q.z+(p.getZ(k)-q.z)*r)}}g.computeVertexNormals();const o=new T.Mesh(g,m);o.castShadow=true;o.receiveShadow=true;o.egri=c;return o};
const salla=[];
function bilesik(o){const g=new T.Group(),L=.42*o;g.add(tup([new T.Vector3(),new T.Vector3(0,L*.5,.04),new T.Vector3(0,L,0)],.012,.008,sapMat,10,6));for(const[a,y,s]of[[-.62,L,.95],[.62,L,.95],[-1.05,L*.62,.8],[1.05,L*.62,.8]]){const m=new T.Mesh(yG,yMat);m.position.y=y;m.rotation.set(.18+R()*.25,a*.4,-a);m.scale.setScalar(o*s);m.castShadow=m.receiveShadow=true;g.add(m)}return g}
function bitki(hero){const g=new T.Group();const N=hero?9:6;for(let i=0;i<N;i++){const a=i/N*Math.PI*2+rr(-.2,.2),yat=i===0?.15:rr(.55,1.05),L=rr(1.5,2.1)*(i===0?1.1:1),ex=Math.cos(a)*yat*L*.75,ez=Math.sin(a)*yat*L*.55-.1;const pts=[new T.Vector3(0,-.05,0),new T.Vector3(ex*.3,L*.36,ez*.3),new T.Vector3(ex*.72,L*.68,ez*.72),new T.Vector3(ex,L*(.98-.28*yat),ez)];if(hero&&pts[3].z>.35){pts[3].z*=.45;pts[2].z*=.5}const s=tup(pts,.045,.018,R()>.5?sapMat:sapMor,26,8);g.add(s);const K=hero?8:6;for(let k=1;k<=K;k++){const f=.24+.76*k/K,p=s.egri.getPointAt(Math.min(f,1)),b=bilesik(rr(.8,1.12)*(k===K?.8:1));b.position.copy(p);const yon=k%2?1:-1;b.rotation.set(rr(-.5,.3),a*-1+yon*1.2+rr(-.4,.4),yon*rr(.5,.95)*(k===K?.3:1));g.add(b);salla.push([b,b.rotation.x,b.rotation.z,R()*6])}}return g}
const ana=bitki(true);ana.position.set(0,0,-.35);sc.add(ana);
// arka sıralar (uzak, sade)
{sd=99;const mod=[bitki(false),bitki(false)];for(let r=0;r<4;r++)for(let i=-5;i<=5;i++){if(r===0&&Math.abs(i)<1)continue;const m=mod[(i+r+9)%2].clone();m.position.set(i*1.75+(r%2)*.6,0,-.45-r*2.62);if(r===0&&Math.abs(i)<2)m.position.x*=1.45;m.rotation.y=R()*6;m.scale.setScalar(rr(.85,1.05));m.traverse(o=>{if(r>0)o.castShadow=false});sc.add(m)}}
// kökler
{sd=31;const km=new T.MeshStandardMaterial({color:0xcdb083,roughness:.85});const kok=(x,y,a,L,r,d)=>{const p=[];let X=x,Y=y;for(let i=0;i<=6;i++){p.push(new T.Vector3(X,Y,.05+rr(-.015,.03)));a+=rr(-.28,.28);X+=Math.sin(a)*L/6;Y=Math.min(Y-Math.cos(a)*L/6,-.04)}sc.add(tup(p,r,r*.25,km,26,6));if(d>0)for(let i=1;i<6;i++){const q=p[i];kok(q.x,q.y,a+(i%2?1:-1)*rr(.7,1.2),L*rr(.3,.5),r*.42,d-1);if(R()>.5){const n=new T.Mesh(new T.SphereGeometry(rr(.02,.034),10,8),new T.MeshStandardMaterial({color:0xd9a38c,roughness:.7}));n.position.set(q.x+.03,q.y,.09);sc.add(n)}}};kok(0,.02,.02,2.3,.055,2);for(const a of[-.9,.75,-.45])kok(0,-.12,a,1.3,.026,1)}
// ÇİÇEK
const cMat=new T.MeshPhysicalMaterial({color:0xffc414,side:T.DoubleSide,roughness:.5,emissive:0xff9d00,emissiveIntensity:.2,sheen:.6,sheenColor:new T.Color(0xfff0a0),vertexColors:true});
function petal(w,h,kiv,cz){const n=18,m=16,pos=[],col=[],ix=[];for(let j=0;j<=n;j++)for(let i=0;i<=m;i++){const v=j/n,s=i/m*2-1,ww=w*Math.pow(Math.sin(Math.PI*Math.pow(v*.94+.03,.72)),.6);const x=s*ww,y=v*h*(1-.10*Math.exp(-s*s*30)*v),z=kiv*(v*v)*h+.35*ww*s*s+.004*Math.sin(s*5+v*4);pos.push(x,y,z);const k=cz?Math.pow(Math.max(0,Math.cos(s*24)),6)*Math.max(0,1-v*1.35):0;col.push(1,lp(1,.42,k),lp(1,.15,k))}for(let j=0;j<n;j++)for(let i=0;i<m;i++){const a=j*(m+1)+i;ix.push(a,a+1,a+m+1,a+1,a+m+2,a+m+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('color',new T.Float32BufferAttribute(col,3));g.setIndex(ix);g.computeVertexNormals();const o=new T.Mesh(g,cMat);o.castShadow=true;return o}
function cicek(){const g=new T.Group(),b=petal(.17,.27,-.25,true),l=petal(.075,.17,.1),r=petal(.075,.17,.1),k=petal(.035,.12,.3);l.position.set(-.035,0,.03);r.position.set(.035,0,.03);k.position.z=.05;g.add(b,l,r,k);g.p=[b,l,r,k];g.ac=(a,sol=0)=>{b.rotation.x=lp(.95,-.22,a)+sol*1.1;l.rotation.set(lp(.7,.75,a)+sol*.5,0,lp(0,.42,a));r.rotation.set(lp(.7,.75,a)+sol*.5,0,-lp(0,.42,a));k.rotation.x=.9;b.scale.set(lp(.25,1,a)*(1-sol*.55),lp(.6,1,a)*(1-sol*.3),1);l.scale.setScalar(lp(.4,1,a)*(1-sol*.5));r.scale.setScalar(lp(.4,1,a)*(1-sol*.5))};return g}
const HC=new T.Vector3(.62,.86,.42);const dal=tup([new T.Vector3(0,.12,-.3),new T.Vector3(.24,.42,.02),new T.Vector3(.48,.62,.28),new T.Vector3(.72,.72,.4),new T.Vector3(1.05,.88,.36)],.034,.02,sapMat,30,9);sc.add(dal);
for(const[f,o,ry,rz]of[[1,.75,.5,-.5],[.93,.6,-1,.7],[.42,.62,2.4,.9]]){const b=bilesik(o);b.position.copy(dal.egri.getPointAt(f));b.rotation.set(-.2,ry,rz);sc.add(b);salla.push([b,-.2,rz,1])}
const hC=cicek();const cS=tup([new T.Vector3(.62,.69,.36),new T.Vector3(.625,.78,.41),HC],.013,.016,sapMat,10,7);sc.add(cS);hC.position.copy(HC);hC.scale.setScalar(1.25);hC.rotation.set(.12,.05,.06);sc.add(hC);
const yan=[];for(const[x,y,z,s,ry]of[[-.42,.62,.3,.8,-.4],[-.85,.95,.12,.75,-.6],[.15,1.05,.3,.72,.2],[1.18,1.2,.0,.7,.5]]){const c=cicek();c.position.set(x,y,z);c.scale.setScalar(s);c.rotation.y=ry;c.ac(1);sc.add(c);yan.push(c)}
// GİNOFOR (iğne)
const iMat=()=>new T.MeshStandardMaterial({color:0xa8a24e,roughness:.55});
const kesik=o=>(k)=>{const g=o.geometry,n=g.index.count,per=n/o.seg;g.setDrawRange(0,Math.floor(cl(k)*o.seg)*per)};
function igne(pts,seg=110,r=.0135){const o=tup(pts,r*1.1,r,iMat(),seg,10);o.seg=seg;o.kes=kesik(o);const u=new T.Mesh(new T.ConeGeometry(r*1.02,r*4.2,12),new T.MeshStandardMaterial({color:0x7c4f3a,roughness:.5}));u.castShadow=true;o.uc=u;sc.add(o,u);const up=new T.Vector3(0,1,0),d=new T.Vector3();o.koy=k=>{k=cl(k);o.visible=u.visible=k>.012;o.kes(k);const kk=Math.floor(k*seg)/seg;o.egri.getPointAt(kk,u.position);o.egri.getTangentAt(kk,d);u.quaternion.setFromUnitVectors(up,d);u.position.addScaledVector(d,r*1.9)};return o}
const hI=igne([new T.Vector3(.62,.70,.37),new T.Vector3(.72,.69,.47),new T.Vector3(.84,.5,.45),new T.Vector3(.88,.2,.32),new T.Vector3(.885,-.02,.17),new T.Vector3(.89,-.25,.13),new T.Vector3(.89,-.50,.12)]);
const YK=.66; // yüzeye varış oranı (yaklaşık)
// KABUK
const kMap=doku(512,256,(u,v)=>{const a=Math.abs(Math.sin(u*Math.PI*11+Math.sin(v*22)*.25)),b=Math.abs(Math.sin(v*Math.PI*9+Math.sin(u*30)*.4)),k=Math.max(Math.pow(1-a,3),Math.pow(1-b,4)*.8),n=fb(u*30,v*18);const m=.78+n*.4;return[lp(196,232,k)*m,lp(150,192,k)*m,lp(92,132,k)*m]});
const kB=doku(512,256,(u,v)=>{const a=Math.abs(Math.sin(u*Math.PI*11+Math.sin(v*22)*.25)),b=Math.abs(Math.sin(v*Math.PI*9+Math.sin(u*30)*.4)),h=(.25+.75*Math.max(Math.pow(1-a,2.2),Math.pow(1-b,3)*.8))*230+fb(u*40,v*24)*25;return[h,h,h]},false);
const pr=v=>{const y=v*2-1;return .5*Math.sqrt(Math.max(0,1-Math.pow(Math.abs(y),2.6)))*(1-.24*Math.exp(-Math.pow((y-.04)*3.6,2)))};
function kabukG(ph0=0,ph=Math.PI*2,ic=1){const n=56,m=48,pos=[],uv=[],ix=[];for(let j=0;j<=n;j++)for(let i=0;i<=m;i++){const v=j/n,a=ph0+ph*i/m,r=pr(v)*.42*ic*(1+(ic===1?.05*Math.pow(1-Math.abs(Math.sin(a*5.5+Math.sin(v*22)*.25)),2):0));pos.push(Math.cos(a)*r,(v-.5)*(ic===1?1:.95),Math.sin(a)*r);uv.push(a/6.283,v)}for(let j=0;j<n;j++)for(let i=0;i<m;i++){const a=j*(m+1)+i;ix.push(a,a+m+1,a+1,a+1,a+m+1,a+m+2)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();return g}
const kMat=new T.MeshStandardMaterial({map:kMap,bumpMap:kB,bumpScale:9,roughness:.86,side:T.DoubleSide});const icMat=new T.MeshStandardMaterial({color:0xf0ddb8,roughness:.8,side:T.DoubleSide});
const tMat=new T.MeshPhysicalMaterial({color:0xb56a4e,roughness:.55,clearcoat:.15,bumpMap:ustB,bumpScale:.8});
const gTam=kabukG(),gAr=kabukG(Math.PI,Math.PI),gIc=kabukG(Math.PI,Math.PI,.9),gOn=kabukG(0,Math.PI);
function fistik(){const g=new T.Group(),ar=new T.Mesh(gAr,kMat),ic=new T.Mesh(gIc,icMat),o=new T.Mesh(gOn,kMat);const men=new T.Group();o.position.x=0;men.add(o);const t=[];for(const y of[.235,-.225]){const s=new T.Mesh(new T.SphereGeometry(.165,28,22),tMat);s.scale.set(.93,1.18,.93);s.position.set(0,y,.02);s.castShadow=true;g.add(s);t.push(s)}g.add(ar,ic,men);g.traverse(m=>{if(m.isMesh)m.castShadow=m.receiveShadow=true});g.men=men;g.t=t;g.on=o;
 g.ac=k=>{men.position.set(-.62*sm(k),.0,.28*Math.sin(cl(k)*3.14)+.03*k);men.rotation.y=-1.0*sm(k)};return g}
const hF=fistik();sc.add(hF);const UC=new T.Vector3(.89,-.53,.13);
const boS=fistik();sc.add(boS);boS.position.set(1.62,-.62,.2);boS.rotation.set(0,0,1.35);
// diğer iğne+fıstıklar
const dg=[];for(const[x0,y0,z0,x1,d,bas]of[[-.42,.55,.28,-.62,-.45,.1],[-.85,.7,.1,-1.15,-.62,.0],[.15,.6,.25,.28,-.68,.25],[-.2,.45,.2,-.2,-.88,.4],[1.0,.85,.2,1.55,-.42,.5]]){const i=igne([new T.Vector3(x0,y0,z0),new T.Vector3(lp(x0,x1,.5),y0*.93,z0+.12),new T.Vector3(x1,y0*.4,.3),new T.Vector3(x1,-.03,.13),new T.Vector3(x1+.01,d,.1)],70,.0115);const f=fistik();f.position.set(x1+.02,d-.05,.1);f.rotation.set(rr(-.2,.2),0,rr(.9,1.5)*(x1>0?1:-1));sc.add(f);dg.push({i,f,bas,x1})}
// başarısız iğne
const kI=igne([new T.Vector3(-.62,1.02,.3),new T.Vector3(-.72,1.02,.42),new T.Vector3(-.80,.86,.47),new T.Vector3(-.81,.66,.47),new T.Vector3(-.80,.5,.46)],60,.0135);kI.material=kI.material.clone();
const kD=tup([new T.Vector3(-.1,.5,-.2),new T.Vector3(-.38,.85,.14),new T.Vector3(-.62,1.02,.3),new T.Vector3(-1.0,1.16,.25)],.028,.018,sapMat,24,8);sc.add(kD);{const b=bilesik(.7);b.position.set(-1,1.16,.25);b.rotation.set(-.2,.4,.6);sc.add(b);salla.push([b,-.2,.6,3])}
// kalsiyum
const caN=90,ca=new T.InstancedMesh(new T.SphereGeometry(1,12,10),new T.MeshStandardMaterial({color:0xbff4ff,emissive:0x39c9ff,emissiveIntensity:1.5,roughness:.3}),caN);ca.frustumCulled=false;sc.add(ca);const caV=[];for(let i=0;i<caN;i++){const a=R()*6.28,r=rr(.45,.95);caV.push([Math.cos(a)*r*1.15,Math.sin(a)*r*.75,rr(.1,.24),R(),rr(.007,.013)])}
// çapa
const cap=new T.Group();{const cel=new T.MeshStandardMaterial({color:0x9aa3a8,metalness:.85,roughness:.36}),ah=new T.MeshStandardMaterial({color:0xa8733f,roughness:.7,bumpMap:ustB,bumpScale:.6});const s=new T.Shape();s.moveTo(-.2,0);s.lineTo(.2,0);s.quadraticCurveTo(.24,-.28,.17,-.46);s.lineTo(-.17,-.46);s.quadraticCurveTo(-.24,-.28,-.2,0);const b=new T.Mesh(new T.ExtrudeGeometry(s,{depth:.022,bevelEnabled:true,bevelSize:.008,bevelThickness:.006,bevelSegments:2}),cel);b.rotation.x=-.45;const h=new T.Mesh(new T.CylinderGeometry(.042,.042,.16,16),cel);h.rotation.x=1.2;h.position.set(0,.03,-.02);const sp=new T.Mesh(new T.CylinderGeometry(.03,.036,3.4,14),ah);sp.position.set(0,.65,1.58);sp.rotation.x=1.18;cap.add(b,h,sp);cap.traverse(o=>o.castShadow=true)}sc.add(cap);
const kN=70,kir=new T.InstancedMesh(new T.IcosahedronGeometry(1,0),new T.MeshStandardMaterial({color:0x7d5535,roughness:1,flatShading:true}),kN);kir.frustumCulled=false;kir.castShadow=true;sc.add(kir);const kV=[];for(let i=0;i<kN;i++)kV.push([rr(-.25,.25),rr(1.2,2.6),rr(.2,1.0)*(R()>.3?1:-.4),rr(-1,1),rr(.012,.05),R()*6]);
// KAMERA: [zaman, konum, bakış, fov]
const V=(...a)=>new T.Vector3(...a);
const K=()=>[
[0,V(1.05,1.08,2.35),V(.62,.86,.35),32],[B[0]+Z.parca[0]*.42,V(1.0,1.02,2.5),V(.62,.82,.35),32],[S[0],V(.7,.05,5.0),V(.3,-.2,0),39],
[B[1],V(.45,.15,5.2),V(.15,-.08,0),39],[S[1],V(-.5,.4,5.0),V(0,0,0),39],
[B[2],V(.15,1.2,2.5),V(.6,.88,.38),32],[S[2],V(1.2,1.2,2.2),V(.64,.86,.4),32],
[B[3],V(1.45,.9,2.3),V(.7,.66,.4),32],[S[3],V(1.75,.45,2.9),V(.82,.34,.35),33],
[B[4],V(1.45,.2,2.7),V(.95,.0,.15),32],[S[4],V(1.0,-.15,3.0),V(1.0,-.28,.1),33],
[B[5],V(.7,-.4,2.6),V(.95,-.5,.1),31],[S[5],V(1.2,-.42,2.55),V(1.02,-.55,.1),31],
[B[6],V(-.2,.8,2.7),V(-.72,.70,.4),32],[S[6],V(-1.0,.6,2.3),V(-.79,.62,.4),32],
[B[7],V(1.0,-.4,3.0),V(1.02,-.56,.1),32],[B[7]+Z.parca[7]*.62,V(1.15,-.45,2.9),V(1.05,-.58,.1),32],[S[7],V(1.75,-.5,3.05),V(1.52,-.6,.1),33],
[B[8],V(-.9,1.0,4.6),V(.1,.12,.2),35],[S[8],V(.3,.75,4.0),V(.4,-.02,.2),35],
[B[9],V(1.1,-.5,3.0),V(1.0,-.48,.1),32],[B[9]+Z.parca[9]*.6,V(1.15,.6,2.7),V(.66,.62,.3),33],[SURE,V(.25,.45,5.8),V(.1,.2,0),38]];
const KK=K();const kes=new Set([3,5,7,9,11,13,15,18,20]);
const gr=[[]];KK.forEach((k,i)=>{if(kes.has(i))gr.push([]);gr[gr.length-1].push(k)});
const kamera=t=>{let g=gr[0];for(const q of gr)if(t>=q[0][0]-Z.ara/2)g=q;let i=0;while(i<g.length-2&&t>g[i+1][0])i++;const a=g[i],b=g[i+1]||a,k=es(t,a[0],b[0]);const e=.012;cam.position.lerpVectors(a[1],b[1],k).add(V(Math.sin(t*.9)*e,Math.sin(t*1.3)*e,0));const l=new T.Vector3().lerpVectors(a[2],b[2],k);cam.fov=lp(a[3],b[3],k);cam.updateProjectionMatrix();cam.lookAt(l);cam.isik=l};
const O=new T.Object3D(),iP=new T.Vector3(),c1=new T.Color(0xa8a24e),c2=new T.Color(0x4a3524);
function dunya(t){const s=sahne(t);kamera(t);
 for(const[b,x,z,f]of salla){b.rotation.x=x+.05*Math.sin(t*1.5+f);b.rotation.z=z+.045*Math.sin(t*1.1+f*2)}
 // ana çiçek
 let ac=1,sol=0;if(s===2){ac=es(t,B[2]+.1,B[2]+1.9);sol=es(t,B[2]+Z.parca[2]*.66,S[2]+.2)}else if(s>=3&&s<9){sol=1}
 hC.ac(ac,sol);hC.rotation.x=.12+sol*1.25;hC.visible=!(s>=4&&s<9);cMat.color.set(0xffc414).lerp(new T.Color(0x9b6a2a),(s===2||s===3)?sol*.85:0);cMat.emissiveIntensity=.2*(1-((s===2||s===3)?sol:0));yan.forEach(c=>c.visible=s!==3&&s!==2);
 // ana iğne
 let ig=0;if(s===0)ig=es(t,B[0]+1.4,B[0]+3.2);else if(s===1||s>=5)ig=1;else if(s===3)ig=es(t,B[3]+Z.parca[3]*.2,S[3])*.58;else if(s===4)ig=.58+.42*es(t,B[4]+Z.parca[4]*.12,S[4]-.4);if(s===8)ig=.95*es(t,B[8]+Z.parca[8]*.76,S[8]+.1);hI.koy(ig);
 // ana fıstık
 let bu=0,ap=0;if(s===5){bu=es(t,B[5]+Z.parca[5]*.22,B[5]+Z.parca[5]*.72);ap=es(t,B[5]+Z.parca[5]*.70,B[5]+Z.parca[5]*.9)}else if(s===0){bu=out((t-B[0]-Z.parca[0]*.62)/1.2)}else if(s===1||(s>=6&&s!==8))bu=1;
 if(s===7)ap=1;if(s===9)ap=1-es(t,B[9]+.6,B[9]+1.8);
 hF.visible=bu>.01;hI.uc.visible=hI.uc.visible&&bu<.35;const o=lp(.07,.56,bu);hF.scale.set(o*lp(.8,1,bu),o*lp(.9,1,bu),o);hF.rotation.set(0,lp(0,.12,bu),lp(0,1.28,es(bu,0,.75)));const an=hF.rotation.z;hF.position.set(UC.x+Math.sin(an)*o*.44,UC.y-Math.cos(an)*o*.44-.0,UC.z+.03);hF.ac(ap);hF.t.forEach((q,i)=>{const b=lp(.35,1,es(bu,.35,1));q.scale.set(.93*b,1.18*b,.93*b)});
 // diğerleri
 const gm=(s===0||s===2||s===3||s===8)?0:s===4?.25:s===5?.45:1;dg.forEach((d,i)=>{const g0=s===0?out((t-B[0]-1.9-d.bas)/1.4):s===8?0:s===1||s>=6?1:cl(gm+.25-d.bas*.5);d.i.koy(g0);const f=s===0?out((t-B[0]-2.9-d.bas)/1.1):s===8?0:s===1||s>=6?1:cl(g0*2-1)*.7;d.f.visible=f>.02;d.f.scale.setScalar(.48*Math.max(f,.01));d.f.ac(0)});
 if(s===7&&dg[4]){dg[4].f.visible=false;dg[4].i.koy(0)}
 // kuruyan iğne
 const ku=s===6;kI.koy(ku?lp(.25,1,es(t,B[6]-.2,B[6]+1.6)):(s>=1&&s<9&&s!==2&&s!==3)?.5:0);const kq=ku?es(t,B[6]+Z.parca[6]*.45,S[6]):0;kI.material.color.copy(c1).lerp(c2,kq);kI.material.roughness=.55+.4*kq;kI.uc.material.color.set(0x7c4f3a).lerp(c2,kq);kI.uc.scale.setScalar(1-.45*kq);
 // kalsiyum
 const cz=s===7?(t-B[7]):-1;ca.visible=cz>=0;if(cz>=0){hF.getWorldPosition(iP);const az=es(t,B[7]+Z.parca[7]*.6,B[7]+Z.parca[7]*.72);for(let i=0;i<caN;i++){const v=caV[i],f=((cz*.34+v[3])%1),k=f*f,r=1-k*.86;O.position.set(iP.x+v[0]*r,iP.y+v[1]*r,iP.z+v[2]+.12*k);const a=Math.sin(Math.min(f*6,1)*1.57)*cl((1-f)*6);O.scale.setScalar(v[4]*a*(1+.25*Math.sin(t*6+i)));O.updateMatrix();ca.setMatrixAt(i,O.matrix)}ca.instanceMatrix.needsUpdate=true}
 boS.visible=s===7;boS.scale.setScalar(.54);boS.ac(1);boS.t.forEach((q,i)=>{q.scale.setScalar(i?.16:.22);q.position.y=i?-.2:.2;q.position.z=-.07});
 // çapa
 cap.visible=kir.visible=s===8;if(s===8){const p=Z.parca[8],vur=[B[8]+p*.3,B[8]+p*.52,B[8]+p*.74];let n=0;for(let i=0;i<3;i++)if(t>vur[i]-.55)n=i;const q=(t-(vur[n]-.55))/.55;const ini=q<1?q*q*q:1,cek=q>1?es(q,1.25,2.2):0;const x=[-.35,.4,1.08][n];cap.position.set(x,lp(1.25,.36,ini)+cek*.75,lp(.75,.2,ini)+cek*.35);cap.rotation.x=lp(-1.15,.12,ini)-cek*.9;for(let i=0;i<kN;i++){const v=kV[i],u=t-vur[n];if(u<0||u>1.1){O.scale.setScalar(0)}else{O.position.set(x+v[0]+v[3]*u*.8,.05+v[1]*u-4.4*u*u,.22+v[2]*u);O.scale.setScalar(O.position.y<-.0&&O.position.z<.1?0:v[4]);O.rotation.set(v[5]+u*7,u*5,v[5])}O.updateMatrix();kir.setMatrixAt(i,O.matrix)}kir.instanceMatrix.needsUpdate=true}
 const yer=cam.position.y<.1;alt.intensity=(s===5||s===7||s===4||s===9)?1.3:.35;gun.intensity=3.1;gl.render(sc,cam)}
// ÜST KATMAN
const cv=document.createElement('canvas');cv.width=W;cv.height=H;document.body.append(cv);const x=cv.getContext('2d');const u=W/1080;
const yz=(m,px,py,b,r,o={})=>{x.save();x.font=`${o.a||900} ${b*u}px M`;x.textAlign=o.h||'center';x.textBaseline='middle';if(o.k!==0){x.lineJoin='round';x.lineWidth=(o.k||b*.2)*u;x.strokeStyle=o.kr||'rgba(20,14,6,.92)';x.strokeText(m,px*u,py*u)}x.fillStyle=r;x.fillText(m,px*u,py*u);x.restore()};
const pk=(X,Y,Z0)=>{const v=V(X,Y,Z0).project(cam);return[(v.x+1)*540,(1-v.y)*960]};
const kut=(m,cx,cy,b,k)=>{if(k<=0)return;x.save();x.globalAlpha=cl(k);x.font=`800 ${b*u}px M`;const w=x.measureText(m).width/u+46,h=b*1.75;x.fillStyle='rgba(22,34,16,.88)';x.beginPath();x.roundRect((cx-w/2)*u,(cy-h/2)*u,w*u,h*u,18*u);x.fill();x.fillStyle='#ffd23a';x.fillRect((cx-w/2+0)*u,(cy-h/2+14)*u,7*u,(h-28)*u);x.restore();x.save();x.globalAlpha=cl(k);yz(m,cx+4,cy+2,b,'#fff',{k:0,a:800});x.restore()};
const ok=(m,hx,hy,nx,ny,k)=>{if(k<=0)return;x.save();x.globalAlpha=cl(k);x.strokeStyle='#ffd23a';x.lineWidth=5*u;x.beginPath();x.moveTo(nx*u,ny*u);x.lineTo(lp(nx,hx,out(k))*u,lp(ny,hy,out(k))*u);x.stroke();x.fillStyle='#ffd23a';x.beginPath();x.arc(hx*u,hy*u,9*u*out(k),0,7);x.fill();x.restore();kut(m,nx,ny,40,k)};
const VUR=/^(havada|toprağın|altına|kök|baklagildir|sarı|solar|iğne|ginofor|iki|sekiz|santim|fıstıklar|kurur|kalsiyumu|boş|gevşetir|fıstık|çiçekti)/i;
// altyazı: 2-4 kelimelik gruplar
const GR=METIN.map((m,i)=>{const w=m.split(' '),ag=w.map(q=>q.length+2+(/[.,!?]$/.test(q)?5:0)),top=ag.reduce((a,b)=>a+b);let t=B[i];const kz=w.map((q,j)=>{const a=t;t+=Z.parca[i]*ag[j]/top;return{q,a,b:t}});const kel=(Z.kelime&&Z.kelime[i])||kz;const g=[];let c=[];for(const k of kel){c.push(k);const n=c.map(z=>z.q).join(' ').length;if(/[.,!?]$/.test(k.q)||n>17||c.length>3){g.push(c);c=[]}}if(c.length)g.push(c);return g});
function yazi(t){const s=sahne(t);const e=(i,a)=>out((t-(B[i]+Z.parca[i]*a))/.35)*(1-es(t,S[i]-.02,S[i]+.12));
 // vinyet
 const g=x.createRadialGradient(W/2,H*.48,H*.3,W/2,H*.5,H*.72);g.addColorStop(0,'rgba(0,0,0,0)');g.addColorStop(1,'rgba(12,8,2,.42)');x.fillStyle=g;x.fillRect(0,0,W,H);
 if(s===0){const k=out((t-.05)/.35);x.save();x.translate(540*u,330*u);x.scale(lp(1.25,1,k),lp(1.25,1,k));x.translate(-540*u,-330*u);yz('ÇİÇEĞİ HAVADA',540,275,96,'#fff');if(t>B[0]+Z.parca[0]*.45){const q=out((t-B[0]-Z.parca[0]*.45)/.3);x.globalAlpha=q;yz('MEYVESİ TOPRAKTA',540,392,86,'#ffd23a')}x.restore()}
 if(s===1){kut('KÖK DEĞİL',540,300,62,e(1,.12));kut('BAKLAGİL',540,425,62,e(1,.72))}
 if(s===2){const saat=lp(6,15.2,kp(t,2)),h=saat|0;kut(`${String(h).padStart(2,'0')}:${String(((saat-h)*6|0)*10).padStart(2,'0')}`,540,300,76,e(2,0))}
 if(s===3){const p=pk(...hI.egri.getPointAt(.4).toArray());ok('GİNOFOR',p[0],p[1],300,560,e(3,.8))}
 if(s===4){ // cetvel
  const k=e(4,.45);if(k>0){x.save();x.globalAlpha=k;x.strokeStyle='#fff';x.fillStyle='#fff';x.lineWidth=4*u;const X=1.26,a=pk(X,0,.12),b=pk(X,-.8,.12);x.beginPath();x.moveTo(a[0]*u,a[1]*u);x.lineTo(b[0]*u,b[1]*u);x.stroke();for(let c=0;c<=8;c+=1){const q=pk(X,-c/10,.12),L=c%2?16:30;x.beginPath();x.moveTo(q[0]*u,q[1]*u);x.lineTo((q[0]+L)*u,q[1]*u);x.stroke();if(c%2===0)yz(c+' cm',q[0]+44,q[1],30,(c===2||c===8)?'#ffd23a':'#fff',{h:'left',a:800,k:7})}x.restore()}
  if(e(4,.55)>0)kut('2 – 8 cm',540,300,76,e(4,.55))}
 if(s===5){if(t>B[5]+Z.parca[5]*.74){hF.updateMatrixWorld(true);const q=V(0,.235,.18).applyMatrix4(hF.matrixWorld),p=pk(q.x,q.y,q.z);ok('FISTIK',p[0],p[1],800,560,e(5,.78))}}
 if(s===6){const k=e(6,.5);if(k>0){x.save();x.globalAlpha=k;x.strokeStyle='#ff4a36';x.lineWidth=22*u;x.lineCap='round';const c=pk(-.80,.62,.46),r=78*out(k);x.beginPath();x.moveTo((c[0]-r)*u,(c[1]-r)*u);x.lineTo((c[0]+r)*u,(c[1]+r)*u);x.moveTo((c[0]+r)*u,(c[1]-r)*u);x.lineTo((c[0]-r)*u,(c[1]+r)*u);x.stroke();x.restore();kut('FISTIK YOK',540,300,66,k)}}
 if(s===7){const g2=t>B[7]+Z.parca[7]*.64;if(!g2)kut('KALSİYUM · Ca',540,300,64,out((t-B[7]-Z.parca[7]*.16)/.35));else{const k=e(7,.66),a=pk(1.62,-.62,.3);kut('İÇİ BOŞ KABUK',540,300,64,k);ok('',a[0],a[1],a[0],a[1],0)}}
 if(s===8)kut('TOPRAĞI GEVŞET',540,300,64,e(8,.42));
 if(s===9){const k=out((t-S[9]-.1)/.45);if(k>0){x.save();x.globalAlpha=k;yz('TARIM LAB',540,330,120,'#ffd23a');yz('Makine · Yöntem · Rakam',540,440,44,'#fff',{a:700,k:9});x.restore()}}
 // altyazı
 const G=GR[s];let c=null;for(const q of G)if(t>=q[0].a-.05)c=q;if(c&&t<S[s]+.12){const sat=[];let L=[];for(const k of c){L.push(k)}sat.push(L);x.font=`900 ${74*u}px M`;const bo=x.measureText(' ').width/u*1.25+8,gen=L.map(k=>x.measureText(k.q.toLocaleUpperCase('tr')).width/u),top=gen.reduce((a,b)=>a+b)+bo*(L.length-1),ol=Math.min(1,900/top);let X=540-top*ol/2;const Y=1490;const p=out((t-c[0].a+.05)/.16);L.forEach((k,i)=>{const ak=t>=k.a&&t<k.b,m=k.q.toLocaleUpperCase('tr'),cx=X+gen[i]*ol/2;yz(m,cx,Y+(1-p)*18,74*ol*(ak?1.06:1),VUR.test(k.q)?'#ffd23a':(t>=k.a?'#fff':'#e9e2d2'));X+=(gen[i]+bo)*ol})}
 yz('TARIM LAB',540,1840,30,'rgba(255,255,255,.75)',{a:800,k:5})}
window.kare=(t,q=.93)=>{dunya(t);x.drawImage(gl.domElement,0,0);yazi(t);return cv.toDataURL('image/jpeg',q)};
await document.fonts.load('900 40px M');await document.fonts.load('800 40px M');
window.bilgi={SURE,B,S};window.hazir=1;
