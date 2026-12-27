import * as T from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
// Dünya ölçüsü: 1 birim = 5 cm. y=0 toprak yüzü, z=0 kesit yüzü.
const P=window.PLAN, W=P.W, H=P.H, D=P.D, B=[0]; for(const d of D) B.push(B.at(-1)+d);
const c01=x=>Math.min(1,Math.max(0,x)), ez=x=>{x=c01(x);return x*x*(3-2*x)}, k=(t,a,b)=>ez((t-a)/(b-a)), mix=(a,b,q)=>a+(b-a)*q;
const pop=x=>{x=c01(x);return x>=1?1:1-Math.pow(2,-9*x)*Math.cos(x*9)};
let tohum=7; const rs=()=>{tohum=(tohum*16807)%2147483647;return tohum/2147483647}, ra=(a,b)=>a+rs()*(b-a);
const ns=(x,z)=>Math.sin(x*.9+z*.4)*.5+Math.sin(x*2.1-z*1.3+1)*.28+Math.sin(x*4.7+z*2.2+2)*.12;
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); R.setSize(W,H,false); R.shadowMap.enabled=true; R.shadowMap.type=T.PCFShadowMap; R.toneMapping=T.ACESFilmicToneMapping; R.toneMappingExposure=1.12;
const S=new T.Scene(), C=new T.PerspectiveCamera(32,W/H,.1,300); S.fog=new T.Fog(0xcfe3f2,30,120);
const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.85,...o});
const ekle=(g,m,p=S,gol=1)=>{const o=new T.Mesh(g,m);o.castShadow=!!gol;o.receiveShadow=true;p.add(o);return o};
// gök
const gok=new T.Mesh(new T.SphereGeometry(140,32,16),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:new T.Color()},b:{value:new T.Color()}},vertexShader:'varying float y;void main(){y=normalize(position).y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying float y;uniform vec3 a,b;void main(){gl_FragColor=vec4(mix(b,a,smoothstep(-.02,.45,y)),1.);\n#include <colorspace_fragment>\n}'})); S.add(gok);
const hemi=new T.HemisphereLight(0xdcecff,0x8a6a4c,1.5); S.add(hemi);
const gun=new T.DirectionalLight(0xfff0d8,3); gun.position.set(-9,17,14); gun.castShadow=true; gun.shadow.mapSize.set(2048,2048); Object.assign(gun.shadow.camera,{left:-14,right:14,top:16,bottom:-9,near:1,far:60}); gun.shadow.radius=5; gun.shadow.bias=-.0006; gun.shadow.normalBias=.03; S.add(gun,gun.target);
const dolgu=new T.PointLight(0xffb070,0,9,1.4); dolgu.position.set(0,-1.2,3); S.add(dolgu);
const tuval=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const x=new T.CanvasTexture(c);x.colorSpace=T.SRGBColorSpace;x.wrapS=x.wrapT=T.RepeatWrapping;x.anisotropy=8;return x};
// toprak kesiti
const topT=tuval(2048,1024,(g,w,h)=>{const q=g.createLinearGradient(0,0,0,h);q.addColorStop(0,'#5b3a22');q.addColorStop(.3,'#79502f');q.addColorStop(1,'#8d6238');g.fillStyle=q;g.fillRect(0,0,w,h);for(let i=0;i<5200;i++){const y=rs()*h,r=ra(2,13)*(1-.35*y/h);g.fillStyle=`rgba(${rs()<.5?'52,31,17':'168,122,78'},${ra(.05,.26)})`;g.beginPath();g.ellipse(rs()*w,y,r*ra(.8,1.7),r,rs()*3,0,7);g.fill()}for(let i=0;i<90;i++){g.strokeStyle=`rgba(226,200,160,${ra(.12,.3)})`;g.lineWidth=ra(1,2.4);g.beginPath();let x=rs()*w,y=ra(.05,.6)*h;g.moveTo(x,y);for(let j=0;j<6;j++){x+=ra(-20,20);y+=ra(6,26);g.lineTo(x,y)}g.stroke()}});
const toprakM=new T.MeshStandardMaterial({color:0xb9aca0,map:topT,bumpMap:topT,bumpScale:2.2,roughness:1});
const tg=new T.PlaneGeometry(60,24,1,1); const on=ekle(tg,toprakM,S,0); on.position.set(0,-12,0); topT.repeat.set(3,1.6);
const ust=new T.PlaneGeometry(60,60,150,90); ust.rotateX(-Math.PI/2); ust.translate(0,0,-30); {const p=ust.attributes.position;for(let i=0;i<p.count;i++){const z=p.getZ(i),x=p.getX(i);p.setY(i,z>-.01?0:ns(x*1.7,z*2)*.10+Math.sin(z*2.1)*.10*c01(-z))}ust.computeVertexNormals()}
const ustM=M(0x6b4629,{roughness:1}); ekle(ust,ustM,S,0);
{const g=new T.IcosahedronGeometry(1,1),n=150,im=new T.InstancedMesh(g,M(0xa58c70),n),o=new T.Object3D(),c=new T.Color();for(let i=0;i<n;i++){const r=ra(.05,.24),x=ra(-11,11),y=-ra(.3,9);if(Math.abs(x)<1.3&&y>-4.5){o.scale.setScalar(.001)}else o.scale.set(r*1.3,r,r*.7);o.position.set(x,y,.02);o.rotation.set(rs()*3,rs()*3,rs()*3);o.updateMatrix();im.setMatrixAt(i,o.matrix);im.setColorAt(i,c.setHSL(.08,ra(.1,.3),ra(.35,.62)))}im.castShadow=im.receiveShadow=true;S.add(im)}
// uzak: tepeler, ağaç, ev
const tepe=[]; for(const[x,z,r,h,c]of[[-34,-62,30,9,0xe6eef5],[20,-70,42,12,0xdbe7f1],[52,-60,28,8,0xe9f1f7]]){const m=ekle(new T.SphereGeometry(r,32,16),M(c),S,0);m.scale.y=h/r;m.position.set(x,-1.5,z);tepe.push(m)}
const agac=(x,z,s)=>{const g=new T.Group();for(let i=0;i<3;i++){const a=ekle(new T.ConeGeometry(1.5-.38*i,1.7,9),M(0x2f5d46),g);a.position.y=1.5+i*.95;const b=ekle(new T.ConeGeometry(1.12-.3*i,.95,9),M(0xf7fbff),g);b.position.y=1.92+i*.95}const d=ekle(new T.CylinderGeometry(.2,.26,1.2,7),M(0x5c4030),g);d.position.y=.4;g.position.set(x,0,z);g.scale.setScalar(s);S.add(g);return g};
const arka=[]; for(let i=0;i<15;i++) arka.push(agac(ra(-26,26),ra(-46,-32),ra(1.2,2.1)));
{const g=new T.Group();ekle(new T.BoxGeometry(5,3,4),M(0xb8553d),g).position.y=1.5;const c=ekle(new T.CylinderGeometry(0,3.9,2.2,4),M(0xf5f9ff),g);c.rotation.y=Math.PI/4;c.position.y=4.05;ekle(new T.BoxGeometry(1.1,1.8,.1),M(0xf3e4c8),g).position.set(0,.9,2.03);for(const x of[-1.6,1.6])ekle(new T.BoxGeometry(.8,.8,.1),M(0xffd98a,{emissive:0xffb54a,emissiveIntensity:.9}),g).position.set(x,1.9,2.03);g.position.set(9,0,-34);S.add(g);arka.push(g)}
// yaprak: kıvrılan yassı şerit
function yaprakG(boy,en,eg,n=16){const v=[],ix=[],uv=[];for(let i=0;i<=n;i++){const u=i/n,x=eg*u*u*boy*.62,y=boy*(u-.22*Math.abs(eg)*u*u),w=en*Math.sin(Math.PI*Math.min(1,.12+u*.88))**.7*(1-u*.25);v.push(x-w*.3,y,-w*.95,x+w*.10,y,0,x-w*.3,y,w*.95);uv.push(0,u,.5,u,1,u);if(i<n){const a=i*3;ix.push(a,a+3,a+1,a+1,a+3,a+4,a+1,a+4,a+2,a+2,a+4,a+5)}}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();return g}
const yapT=tuval(64,256,(g,w,h)=>{const q=g.createLinearGradient(0,h,0,0);q.addColorStop(0,'#cfe39a');q.addColorStop(.25,'#7fbf4a');q.addColorStop(1,'#4f9d3a');g.fillStyle=q;g.fillRect(0,0,w,h);g.strokeStyle='rgba(255,255,220,.35)';for(let x=6;x<w;x+=9){g.beginPath();g.moveTo(x,0);g.lineTo(x,h);g.stroke()}});
function yaprakM(){const m=new T.MeshStandardMaterial({map:yapT,side:T.DoubleSide,roughness:.6});m.userData.u={yan:{value:0},kuf:{value:0}};m.onBeforeCompile=s=>{Object.assign(s.uniforms,m.userData.u);s.fragmentShader=s.fragmentShader.replace('void main() {','uniform float yan,kuf;float hh(vec2 p){return fract(sin(dot(floor(p),vec2(12.9,78.2)))*43758.5);}\nvoid main() {').replace('#include <map_fragment>',`#include <map_fragment>
 float yy=smoothstep(1.02-yan*.9,1.12-yan*.9,vMapUv.y+.06*sin(vMapUv.x*9.));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.62,.42,.17),yy);
 float kk=smoothstep(1.-kuf,1.12-kuf,.55*sin(vMapUv.y*23.+vMapUv.x*7.)*sin(vMapUv.y*11.)+.5);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.72,.74),kk*.92);`)};return m}
// buğday karakteri: yüzü kök boğazında
function bugday(x,s,ana){const g=new T.Group();g.position.set(x,-.95,.34);g.scale.setScalar(s);S.add(g);const gv=new T.Group();g.add(gv);
 const ten=M(0xf0e2a6,{roughness:.55,vertexColors:true}),kapM=M(0xf0e2a6,{roughness:.55});const f=new T.SphereGeometry(.55,40,28);{const p=f.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i);p.setXYZ(i,p.getX(i)*(.86-.16*c01(y*1.7)),y*1.2,p.getZ(i)*.82)}f.computeVertexNormals();const cl=[],a=new T.Color(0xfff6d6),b=new T.Color(0xa9d36a),c=new T.Color();for(let i=0;i<p.count;i++){c.copy(a).lerp(b,ez((p.getY(i)-.12)/.5));cl.push(c.r,c.g,c.b)}f.setAttribute('color',new T.Float32BufferAttribute(cl,3))}const govde=ekle(f,ten,gv);
 const kil=M(0x9ccb5a,{roughness:.6});for(const[x0,ry,h,w]of[[0,0,1.25,.2],[-.24,.28,.95,.13],[.24,-.28,.95,.13]]){const q=ekle(new T.CylinderGeometry(w*.55,w*1.25,h,18),kil,gv);q.position.set(x0,.45+h*.38,-.02);q.rotation.z=ry}
 {const th=new T.SphereGeometry(.2,24,18);const p=th.attributes.position;for(let i=0;i<p.count;i++){const y=p.getY(i),z=p.getZ(i),x=p.getX(i);p.setXYZ(i,x*.8-(Math.abs(x)<.05&&z>0?0:0),y*1.75,z*.8-(z>0?.05*Math.exp(-x*x*260):0))}th.computeVertexNormals();const q=ekle(th,M(0xc98f3f,{roughness:.6}),gv);q.position.set(-.62,-1.05,.12);q.rotation.z=.7;ekle(new T.TubeGeometry(new T.CatmullRomCurve3([new T.Vector3(-.45,-.9,.08),new T.Vector3(-.3,-.72,.06),new T.Vector3(-.14,-.5,.02)]),10,.04,6),M(0xf3e8cd),gv)}
 const m=yaprakM(),yp=[];const tan=[[-.95,2.6,-.2,.2],[.85,2.8,.2,-.3],[-.4,3.3,-.06,.5],[.35,3.2,.06,-.6],[-1.3,1.9,-.3,.1],[1.25,2.0,.3,-.1]];
 for(const[e,b,x0,ry]of tan){const o=ekle(yaprakG(b,.17,e),m,gv);o.position.set(x0*1.1,.95,0);o.rotation.y=ry;yp.push(o)}
 const m2=yaprakM(),yeni=ekle(yaprakG(3.3,.2,.12),m2,gv);yeni.position.set(0,.95,.06);yeni.scale.setScalar(.001);
 for(let i=0;i<9;i++){const a=(i-4)*.17,p=[];let px=Math.sin(a)*.4,py=-.48;for(let j=0;j<7;j++){p.push(new T.Vector3(px,py,-.02+rs()*.05));px+=Math.sin(a)*.42+ra(-.13,.13);py-=ra(.3,.5)*(1-Math.abs(i-4)*.07)}ekle(new T.TubeGeometry(new T.CatmullRomCurve3(p),26,.035,6),M(0xf3e8cd),gv)}
 // yüz
 const yz=new T.Group();gv.add(yz);yz.position.z=.03;const goz=[],kas=[],kapak=[],kirp=[];for(const q of[-1,1]){const e=new T.Group();e.position.set(q*.2,.08,.40);const ak=ekle(new T.SphereGeometry(.135,24,18),M(0xffffff,{roughness:.25}),e,0);ak.scale.z=.6;const bb=ekle(new T.SphereGeometry(.078,20,14),M(0x3a2415,{roughness:.2}),e,0);bb.position.z=.062;bb.scale.z=.5;const pr=ekle(new T.SphereGeometry(.024,10,8),new T.MeshBasicMaterial({color:0xffffff}),e,0);pr.position.set(.025,.03,.105);const kp=ekle(new T.SphereGeometry(.146,24,12,0,7,0,Math.PI/2),kapM,e,0);kp.scale.z=.68;const kr=ekle(new T.TorusGeometry(.125,.016,8,20,Math.PI),M(0x4a3216),yz,0);kr.position.set(q*.2,.10,.50);kr.rotation.z=Math.PI;kirp.push(kr);yz.add(e);goz.push([e,bb,pr]);kapak.push(kp);const ks=ekle(new T.CapsuleGeometry(.022,.15,4,8),M(0x7a5a2a),yz,0);ks.position.set(q*.2,.29,.43);kas.push(ks)}
 for(const q of[-1,1]){const y=ekle(new T.CircleGeometry(.075,20),new T.MeshBasicMaterial({color:0xf29a86,transparent:true,opacity:.55}),yz,0);y.position.set(q*.32,-.09,.41);y.rotation.y=q*.55}
 const agz=ekle(new T.BufferGeometry(),M(0x7a2f22),yz,0);const o2=ekle(new T.SphereGeometry(.07,18,12),M(0x6a2418),yz,0);o2.scale.z=.3;o2.position.set(0,-.17,.465);
 return{g,gv,ten,kapM,kirp,goz,kapak,kas,agz,o2,m,m2,yp,yeni,s,faz:x*1.7}}
const agizG=gul=>{const p=[];for(let i=-4;i<=4;i++){const u=i/4;p.push(new T.Vector3(u*.13,-.17+gul*.075*(u*u-.5),.468-.03*u*u))}return new T.TubeGeometry(new T.CatmullRomCurve3(p),14,.019,6)};
const TEN=new T.Color(0xf0e2a6),SOGUK=new T.Color(0x9fc4e8),HASTA=new T.Color(0xc9c79a);
function oyna(b,t,d){ // d: gul(-1..1) sok(0..1) titre uyku soguk hasta yan kuf yeni bak[x,y]
 const f=b.faz,n=Math.sin(t*2.1+f);b.gv.position.x=Math.sin(t*47+f)*.022*d.titre;b.gv.scale.set(1+.018*n-.02*d.titre,1-.018*n,1);
 let kir=((t+f*.37+10)%3.3)<.14?1:0;kir=Math.max(kir,d.uyku);for(const q of b.kapak)q.rotation.x=mix(-.95,1.5,ez(kir))+.25*d.titre*(1-kir)+(d.gul<-.2&&kir<.5?.18:0);b.kirp.forEach(q=>q.visible=kir>.6);
 for(const[e,bb,pr]of b.goz){bb.position.x=d.bak[0]*.045;bb.position.y=d.bak[1]*.045;pr.position.x=.025+d.bak[0]*.045;pr.position.y=.03+d.bak[1]*.045;e.scale.setScalar(1+.18*d.sok)}
 b.kas.forEach((q,i)=>{const s=i?1:-1;q.rotation.z=Math.PI/2+s*(-.42*Math.max(0,-d.gul)-.16*Math.max(0,d.gul));q.position.y=.29+.06*d.sok+.02*Math.max(0,d.gul)});
 b.agz.geometry.dispose();b.agz.geometry=agizG(d.gul);b.agz.visible=d.sok<.5;b.o2.visible=d.sok>=.5;b.o2.scale.set(.8+.3*d.sok,1+.4*d.sok,.3);
 b.ten.color.copy(TEN).lerp(SOGUK,d.soguk).lerp(HASTA,d.hasta);b.kapM.color.copy(b.ten.color);for(const m of[b.m]){m.userData.u.yan.value=d.yan;m.userData.u.kuf.value=d.kuf}b.m2.userData.u.yan.value=0;
 b.yeni.scale.setScalar(Math.max(.001,d.yeni));b.yp.forEach((y,i)=>{y.rotation.z=Math.sin(t*1.3+i+f)*.018*(1-d.kar)-d.yan*.22*Math.sign(y.position.x||1);})}
const ana=bugday(0,1,1),yan=[bugday(-3.5,.86),bugday(3.6,.9),bugday(-7.2,.8),bugday(7.3,.84)];
// tarladaki sıralar
const sirM=M(0x5fa843,{side:T.DoubleSide});{const g=[];for(let i=0;i<5;i++){const a=yaprakG(1.7+rs(),.12,ra(-1.1,1.1),6);a.rotateY(rs()*6);g.push(a)}const q=mergeGeometries(g),n=620,im=new T.InstancedMesh(q,sirM,n),o=new T.Object3D();for(let i=0;i<n;i++){const s=Math.floor(i/62);o.position.set((i%62-31)*.75+ra(-.15,.15),-.1,-1.6-s*2.6+ra(-.12,.12));o.rotation.y=rs()*6;o.scale.setScalar(ra(.7,1.15));o.updateMatrix();im.setMatrixAt(i,o.matrix)}im.castShadow=im.receiveShadow=true;S.add(im)}
// kar gövdesi
const NX=120,NZ=34,kg=new T.PlaneGeometry(60,60,NX,NZ);kg.rotateX(-Math.PI/2);kg.translate(0,0,-30);{const p=kg.attributes.position;for(let i=0;i<p.count;i++){const v=-p.getZ(i)/60;p.setZ(i,.12-60*v*v*v-3*v)}}
const zilk=[...Array(kg.attributes.position.count).keys()].map(i=>kg.attributes.position.getZ(i));
const karT=tuval(1024,1024,(g,w,h)=>{g.fillStyle='#eef5fc';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){g.fillStyle=rs()<.5?`rgba(255,255,255,${ra(.2,.7)})`:`rgba(150,185,220,${ra(.06,.25)})`;g.beginPath();g.arc(rs()*w,rs()*h,ra(1,5),0,7);g.fill()}});karT.repeat.set(5,1);
const karM=new T.MeshStandardMaterial({color:0xffffff,roughness:.7,emissive:0xb9d6f5,emissiveIntensity:.22});const karU=ekle(kg,karM,S);
const kf=new T.PlaneGeometry(60,1,NX,6);kf.translate(0,.5,0);const karFM=new T.MeshStandardMaterial({map:karT,bumpMap:karT,bumpScale:1.5,roughness:.8,emissive:0xbcd9f8,emissiveIntensity:.42,transparent:true});const karF=ekle(kf,karFM,S,0);karF.position.z=.12;
function karYap(h,sol){const p=kg.attributes.position,q=kf.attributes.position;const yh=x=>{const a=sol?(x<sol[0]?sol[1]:sol[2]):h;return Math.max(0,a+ns(x*.55,0)*.30*Math.min(1,a/1.2))};
 for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),a=sol?(x<sol[0]?sol[1]:sol[2]):h;{const zz=zilk[i];if(zz>-.3)p.setZ(i,a<.02?-1:zz)}p.setY(i,a<.02?-.6:Math.max(-.02,a+ns(x*.55,z*.6)*.30*Math.min(1,a/1.2)-(z>.05?.09:0)))}p.needsUpdate=true;kg.computeVertexNormals();
 for(let j=0;j<=6;j++)for(let i=0;i<=NX;i++){const n=j*(NX+1)+i;q.setY(n,yh(q.getX(n))*(1-j/6)-.01)}q.needsUpdate=true;karU.visible=karF.visible=sol?true:h>.02;karT.repeat.y=.1*Math.max(1,h)}
// kar yüzü ve buz yüzü (kesit üstünde)
function yuz(renk,sert){const g=new T.Group();const g1=[],k1=[];for(const q of[-1,1]){const a=ekle(new T.SphereGeometry(.3,24,16),M(0xffffff,{roughness:.2}),g,0);a.position.set(q*.62,.1,0);a.scale.z=.45;const b=ekle(new T.SphereGeometry(.17,20,14),M(renk,{roughness:.15}),g,0);b.position.set(q*.62,.1,.10);b.scale.z=.45;const p=ekle(new T.SphereGeometry(.05,8,8),new T.MeshBasicMaterial({color:0xffffff}),g,0);p.position.set(q*.62+.06,.17,.19);g1.push([a,b,p]);const y=ekle(new T.TorusGeometry(.26,.045,8,20,Math.PI),M(renk),g,0);y.position.set(q*.62,.02,.05);y.rotation.z=Math.PI;const s=ekle(new T.CapsuleGeometry(sert?.075:.055,.42,4,8),M(renk),g,0);s.position.set(q*.62,.58,.08);k1.push([y,s])}
 const a=ekle(new T.BufferGeometry(),M(renk),g,0);const c=[];for(const q of[-1,1]){const y=ekle(new T.CircleGeometry(.19,20),new T.MeshBasicMaterial({color:0xf6b3ad,transparent:true,opacity:sert?0:.6}),g,0);y.position.set(q*1.05,-.28,.03);c.push(y)}S.add(g);
 return{g,ayar(gul,uyku,kas,bx=0,by=0){g1.forEach(([w,b,p],i)=>{w.visible=b.visible=p.visible=!uyku;const q=i?1:-1;b.position.set(q*.62+bx*.1,.1+by*.1,.10);p.position.set(q*.62+.06+bx*.1,.17+by*.1,.19)});k1.forEach(([y,s],i)=>{y.visible=!!uyku;s.visible=!uyku;s.rotation.z=Math.PI/2+(i?1:-1)*kas*.5;s.position.y=.58-.1*Math.max(0,kas)});const P=[];for(let i=-6;i<=6;i++){const u=i/6;P.push(new T.Vector3(u*.36,-.42+gul*.2*(u*u-.5),.06))}a.geometry.dispose();a.geometry=new T.TubeGeometry(new T.CatmullRomCurve3(P),20,.05,8)}}}
const karYz=yuz(0x4d6f96,0),buzYz=yuz(0x1f4f7c,1);
// buz levhası
const bg=new T.BoxGeometry(60,1,34,60,2,16);{const p=bg.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),y=p.getY(i);p.setY(i,y+(y>.4?.10*ns(x*2,z*2):0));p.setZ(i,z+.05*Math.sin(x*3.1+y*4))}bg.computeVertexNormals()}const buzM=new T.MeshPhysicalMaterial({color:0x8fd0f5,roughness:.08,transparent:true,opacity:.72,clearcoat:1,flatShading:true,emissive:0x2a7ab8,emissiveIntensity:.18});const buz=ekle(bg,buzM,S);
const cat=[];for(let i=0;i<14;i++){const p=[];let x=ra(-7,7),y=.05;for(let j=0;j<4;j++){p.push(new T.Vector3(x,y,.36));x+=ra(-.4,.4);y+=ra(.1,.28)}const m=ekle(new T.TubeGeometry(new T.CatmullRomCurve3(p),8,.016,5),new T.MeshBasicMaterial({color:0xf4fcff}),S,0);cat.push(m)}
// kar taneleri (yağış) ve kesitteki kristaller
function tane(r){const g=[];for(let i=0;i<6;i++){const a=new T.BoxGeometry(.07*r,r,.05*r);a.translate(0,r*.5,0);for(const q of[-1,1]){const b=new T.BoxGeometry(.055*r,.34*r,.05*r);b.translate(0,.17*r,0);b.rotateZ(q*.95);b.translate(0,r*.55,0);g.push(b.rotateZ(i*Math.PI/3))}g.push(a.rotateZ(i*Math.PI/3))}return mergeGeometries(g)}
const YN=420,yag=new T.InstancedMesh(new T.IcosahedronGeometry(.05,1),new T.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:.9}),YN),yv=[];for(let i=0;i<YN;i++)yv.push([ra(-12,12),ra(0,18),ra(-14,7),ra(.6,1.6),ra(0,9)]);S.add(yag);yag.frustumCulled=false;
const KN=190,kri=new T.InstancedMesh(tane(.24),M(0xf3faff,{roughness:.25,emissive:0x8fc0ee,emissiveIntensity:.35}),KN),kv=[];for(let i=0;i<KN;i++)kv.push([ra(-3.4,3.4),ra(.3,7),ra(.35,.8),rs()*6,ra(.6,1.25),ra(-.5,.5)]);S.add(kri);kri.frustumCulled=false;kri.castShadow=true;
const IN=70,isi=new T.InstancedMesh(new T.SphereGeometry(.085,16,12),new T.MeshStandardMaterial({color:0xff8a1f,emissive:0xff6a00,emissiveIntensity:.75,roughness:.3}),IN),iv=[];for(let i=0;i<IN;i++)iv.push([ra(-3,3),rs(),ra(.5,1),ra(1.2,3.4)]);S.add(isi);isi.frustumCulled=false;
const HN=46,hava=new T.InstancedMesh(new T.SphereGeometry(.085,16,12),new T.MeshPhysicalMaterial({color:0xc4ecff,transparent:true,opacity:.8,emissive:0x5fb4e8,emissiveIntensity:.25,roughness:.05,clearcoat:1}),HN),hv=[];for(let i=0;i<HN;i++)hv.push([ra(-3.2,3.2),rs(),ra(.5,1.1),ra(.6,1.3)]);S.add(hava);hava.frustumCulled=false;
const DN=90,dam=new T.InstancedMesh(new T.SphereGeometry(.09,12,10),new T.MeshPhysicalMaterial({color:0x4db2f2,roughness:.05,clearcoat:1}),DN),dv=[];for(let i=0;i<DN;i++)dv.push([ra(-5,5),rs(),ra(.35,.8),ra(.6,1.3)]);S.add(dam);dam.frustumCulled=false;
// küf iplikleri
const kufG=new T.Group();S.add(kufG);const kufM=new T.MeshStandardMaterial({color:0xf0d3d8,roughness:1,transparent:true});for(let i=0;i<190;i++){const a=ra(0,6.3),u0=ra(.08,.97),[e0,b0,x0]=[[-.95,2.6,-.2],[.85,2.8,.2],[-.4,3.3,-.06],[.35,3.2,.06],[-1.3,1.9,-.3],[1.25,2,.3]][i%6],y=b0*(u0-.22*Math.abs(e0)*u0*u0)+ra(-.05,.05),x=x0*1.1+e0*u0*u0*b0*.6+ra(-.09,.03),p=[];let X=x,Y=y;for(let j=0;j<5;j++){p.push(new T.Vector3(X,Y,.42+rs()*.12));X+=Math.cos(a+j*.7)*.075;Y+=Math.sin(a+j*.9)*.07}const m=ekle(new T.TubeGeometry(new T.CatmullRomCurve3(p),8,.009,4),kufM,kufG,0);m.userData.e=rs()}
// cetvel
const cet=new T.Group();S.add(cet);{const h=12;const c=tuval(128,2048,(g,w,hh)=>{g.fillStyle='#f7c531';g.fillRect(0,0,w,hh);g.fillStyle='#2b1c0c';for(let i=0;i<=60;i++){const y=hh-i*hh/60,b=i%10==0?64:i%5==0?44:24;g.fillRect(0,y-3,b,i%10==0?7:4)}g.font='700 46px Poppins';g.textAlign='right';for(let i=10;i<60;i+=10)g.fillText(i,122,hh-i*hh/60+17)});const m=ekle(new T.BoxGeometry(.75,h,.10),[M(0xd9a71e),M(0xd9a71e),M(0xd9a71e),M(0xd9a71e),new T.MeshStandardMaterial({map:c,roughness:.5}),M(0xd9a71e)],cet);m.position.y=h/2}
document.fonts.load('700 46px Poppins').then(()=>{const mt=cet.children[0].material[4].map;const c=mt.image,g=c.getContext('2d'),hh=2048;g.fillStyle='#f7c531';g.fillRect(66,0,62,hh);g.fillStyle='#2b1c0c';g.font='700 40px Poppins';g.textAlign='right';for(let i=5;i<60;i+=5)g.fillText(i,122,hh-i*hh/60+14);mt.needsUpdate=true});
const o=new T.Object3D(),gizle=(im,i)=>{o.position.set(0,-90,0);o.scale.setScalar(.001);o.updateMatrix();im.setMatrixAt(i,o.matrix)};
const yer=(im,i,x,y,z,s,r=0,ry=0)=>{if(s<.01)return gizle(im,i);o.position.set(x,y,z);o.scale.setScalar(s);o.rotation.set(0,ry,r);o.updateMatrix();im.setMatrixAt(i,o.matrix)};
// ---- kamera: [sahne, oran, konum, bakış]
const KM=[[0,0,[-8,12.5,33],[0,4.6,-2]],[0,.6,[-2.4,8.6,23],[0,3.9,0]],[0,1,[-.8,9.6,22],[0,5.2,0]],
[1,.22,[-3.2,14.5,17],[0,11.2,-1]],[1,1,[-1.8,13.2,15],[0,10.6,-.4]],
[2,.18,[0,8,15.5],[0,5.6,0]],[2,.62,[0,1.3,10.8],[0,-.1,0]],[2,1,[.2,1.0,9.8],[0,-.15,0]],
[3,.2,[1.0,4.6,8.4],[0,3.5,0]],[3,1,[-.9,3.8,8.8],[0,2.7,0]],
[4,.14,[.5,-.2,6.8],[0,-.95,0]],[4,.42,[.2,-.2,5.8],[0,-.95,0]],[4,.60,[-.0,-.2,5.8],[0,-.95,0]],[4,.80,[-.8,1.4,11.5],[0,.55,0]],[4,1,[-.5,1.1,10.6],[0,.5,0]],
[5,.2,[1.3,3.2,14.5],[.4,1.1,0]],[5,1,[.9,2.4,12.6],[.4,.85,0]],
[6,.16,[-2.6,6.5,20],[0,3.9,0]],[6,.55,[-1,3.2,12.5],[0,1.9,0]],[6,1,[0,1.9,9.2],[0,1.0,0]],
[7,.18,[2.4,4.2,15],[.5,.9,0]],[7,.6,[1.5,1.7,11.6],[.72,.2,0]],[7,1,[.9,1.0,10.4],[.7,-.1,0]],
[8,.14,[0,4.6,20],[0,1.9,0]],[8,.56,[0,4.2,18.6],[0,1.7,0]],[8,1,[-.7,2.6,14.5],[-.7,.2,0]],
[9,.25,[4.6,8.4,22],[.6,3.9,-1]],[9,1,[3.2,7.4,19.5],[.6,3.7,0]]].map(([s,u,p,l])=>[B[s]+u*D[s],new T.Vector3(...p),new T.Vector3(...l)]);
const ce=x=>x*x*x*(x*(x*6-15)+10);
function kamera(t){let i=0;while(i<KM.length-2&&t>KM[i+1][0])i++;const a=KM[i],b=KM[i+1],q=ce(c01((t-a[0])/(b[0]-a[0])));C.position.lerpVectors(a[1],b[1],q);const l=new T.Vector3().lerpVectors(a[2],b[2],q);C.position.x+=Math.sin(t*.5)*.10;C.position.y+=Math.sin(t*.37)*.06;C.lookAt(l);C.updateMatrixWorld()}
const ren=(a,b,q)=>new T.Color(a).lerp(new T.Color(b),q);
// ---- ana durum
const cv=document.getElementById('c');cv.width=W;cv.height=H;const X=cv.getContext('2d');let KNC={};
function dunya(t){let s=0;while(s<9&&t>=B[s+1])s++;const u=(t-B[s])/D[s],at=(i,q)=>B[i]+q*D[i];
 // kar kalınlığı (birim=5cm): 52 cm -> 10.4
 let h=mix(6.2,10.4,k(t,at(1,-.06),at(1,.2)));h=mix(h,1.4,k(t,at(5,.02),at(5,.42)));h=mix(h,8.4,k(t,at(6,.0),at(6,.24)));h=mix(h,0,k(t,at(7,.05),at(7,.32)));
 const kars=s==8?k(t,at(8,0),at(8,.10)):0;let ikili=null;if(s==8){const e=k(t,at(8,.55),at(8,.9));ikili=[0,mix(0,5,kars)*(1-e*.75),0]}if(s==9)h=mix(0,6.4,k(t,at(9,-.05),at(9,.22)));
 karYap(h,ikili);const mv=s==3?k(t,at(3,.02),at(3,.2))*(1-k(t,at(3,.93),at(3,1))):0;karFM.color=ren(0xffffff,0x5f9fdc,mv);karFM.emissive=ren(0xbcd9f8,0x3f7fc4,mv);
 const soguk=s==1?1:s==0?.35:s==2?1-k(t,at(2,0),at(2,.5)):s==7?.55:.3, ilik=s==4?k(t,at(4,.72),at(4,.95)):s>=8?.8:0;
 gok.material.uniforms.a.value=ren(ren(0x4f97d6,0x54708f,soguk),0x4aa3ea,ilik);gok.material.uniforms.b.value=ren(ren(0xdcecf7,0xaebfce,soguk),0xffe9c9,ilik);S.fog.color.copy(gok.material.uniforms.b.value);
 gun.intensity=mix(3.1,1.7,soguk)+ilik*.5;gun.color=ren(0xfff0d8,0xcfe0ff,soguk*.8);hemi.intensity=mix(1.55,1.75,soguk);hemi.color=ren(0xdcecff,0xb9d2f2,soguk);
 // buz
 const bz=s==7?k(t,at(7,.22),at(7,.42)):s==8?1:0;buz.visible=bz>.01;const kal=1.0*bz;buz.scale.y=Math.max(.01,kal);buz.position.set(s==8?30.1:0,kal*.5,-16.75);if(s==8)buz.position.x=30.1+mix(0,0,kars);cat.forEach((m,i)=>{m.visible=bz>.7&&(s!=8||m.geometry.boundingSphere?.center.x>.4||(m.geometry.computeBoundingSphere(),m.geometry.boundingSphere.center.x>.4))});
 // yüzler
 const kaf=s==0||s==2||(s==6)||(s==8)||s==9||s==1;karYz.g.visible=kaf&&s!=1;{let y=h*.56,x=0,g=.9,uy=0,ks=0,b=0,o1=1;if(s==0){y=3.9;const q=Math.sin(u*9);g=q>0?.9:-.7;ks=q>0?-.25:.8;b=Math.sin(u*4)*.8;o1=1.15}if(s==2){y=6.6;x=0;uy=1;g=.8}if(s==6){const q=k(t,at(6,.12),at(6,.3));y=4.75;o1=.95*(1-k(t,at(6,.27),at(6,.33)));g=mix(.8,-.8,q);ks=mix(-.2,.95,q)}if(s==8){x=-1.55;y=3.75;uy=0;g=1;ks=-.3;o1=.85*Math.min(1,kars)*(1-k(t,at(8,.53),at(8,.6)))}if(s==9){y=h*.6;g=1;ks=-.3;b=-.3}karYz.g.position.set(x,y,.22);karYz.g.scale.setScalar(Math.max(.01,o1));karYz.ayar(g,uy,ks,b,s==0?-.4:0)}
 buzYz.g.visible=bz>.5;buzYz.g.position.set(s==8?.78:1.52,.55,.5);buzYz.g.scale.setScalar((s==8?.42:.5)*pop((bz-.5)*2));buzYz.ayar(-.7,0,1,Math.sin(t*1.4)*.7,-.3);
 // buğday duyguları
 const N={gul:.8,sok:0,titre:0,uyku:0,soguk:0,hasta:0,yan:0,kuf:0,yeni:0,bak:[0,0],kar:h>1?1:0};const d={...N};
 if(s==0){d.gul=.1;d.bak=[Math.sin(u*5)*.5,.9]}
 if(s==1){d.titre=.7;d.soguk=.5}
 if(s==2){const q=k(t,at(2,.45),at(2,.75));d.gul=mix(-.4,1,q);d.titre=(1-q)*.8;d.soguk=(1-q)*.5;d.bak=[0,mix(.8,.1,q)];d.uyku=t>at(2,.86)?1:0}
 if(s==3){d.uyku=1;d.gul=.9}
 if(s==4){const y=k(t,at(4,.64),at(4,.76)),n=k(t,at(4,.82),at(4,1.0));d.yan=.95*y;d.yeni=n;d.gul=mix(mix(.9,-.3,y),1,n);d.sok=y>.3&&n<.1?.7:0;d.bak=[0,mix(.1,.95,y)]}
 if(s==5){d.gul=1;d.bak=[.8*k(t,at(5,.3),at(5,.5)),.5]}
 if(s==6){const q=k(t,at(6,.4),at(6,.95));d.kuf=q*.95;d.hasta=q;d.gul=mix(.4,-1,q);d.bak=[0,.8]}
 if(s==7){const q=k(t,at(7,.35),at(7,.95));d.kuf=.0;d.yan=.35*q;d.soguk=.85*q;d.gul=mix(.2,-1,q);d.sok=q>.25?.8:0;d.titre=q*.6;d.bak=[0,.9]}
 if(s==8){d.gul=.9;d.bak=[0,.3]}
 if(s==9){d.gul=1;d.bak=[.6,.6]}
 ana.g.visible=s!=8;if(s!=8)oyna(ana,t,d);yan[0].g.position.x=s==8?-1.75:-3.5;yan[1].g.position.x=s==8?1.95:3.6;yan.forEach((b,i)=>{const e={...d,bak:[0,.4],uyku:s==0||s==2||s==3?1:d.uyku};if(s==8){const sol=b.g.position.x<0;Object.assign(e,sol?{gul:1,uyku:t>at(8,.2)&&t<at(8,.6)?1:0,yan:0,yeni:0}:{gul:-.9,sok:.7,soguk:.8,titre:.6,yan:.4,bak:[-.6,.7]});}oyna(b,t+i*.7,e)});
 kufG.visible=s==6;kufM.opacity=.9;kufG.children.forEach(m=>m.visible=d.kuf>m.userData.e*.85+.08);
 dolgu.intensity=s==4||s==2||s==3?26:s==6||s==7?14:9;dolgu.color.set(s==7?0x9fd0ff:s==6?0xe8d6d0:0xffc48a);dolgu.position.set(0,s==3?1.5:-.6,3.4);
 // yağış
 const yo=s==1?1:s==0?.55:s==2?.6:s==9?.35:s==6?k(t,at(6,0),at(6,.2))*(1-k(t,at(6,.3),at(6,.4))):0,ru=s==1?5:1.2;for(let i=0;i<YN;i++){const v=yv[i];if(i>YN*yo){gizle(yag,i);continue}const y=((v[1]-t*v[3]*2.2)%16+16)%16+(h>0?Math.max(h,.2):0),x=((v[0]+t*ru*v[3]*.6+Math.sin(t+v[4])*.4+12)%24+24)%24-12;yer(yag,i,x,y,v[2],v[2]>.1||y>h?v[3]:0)}yag.instanceMatrix.needsUpdate=true;
 // kristal + ısı
 const kr=s==3?k(t,at(3,.02),at(3,.2))*(1-k(t,at(3,.94),at(3,1))):0;kri.visible=kr>.01;if(kr>.01){for(let i=0;i<KN;i++){const v=kv[i];yer(kri,i,v[0]*1.05,v[1],v[2],v[4]*kr,v[3]+t*v[5]*.25,v[5])}kri.instanceMatrix.needsUpdate=true}
 const is=s==3?k(t,at(3,.4),at(3,.55))*(1-k(t,at(3,.94),at(3,1))):0;isi.visible=is>.01;if(is>.01){for(let i=0;i<IN;i++){const v=iv[i],p=(v[1]+t*.3*v[2])%1,y=-.5+(v[3]+.6)*Math.sin(p*Math.PI);yer(isi,i,v[0]+Math.sin(p*7+i)*.18,y,.95,is*(.6+.5*Math.sin(p*Math.PI)))}isi.instanceMatrix.needsUpdate=true}
 const hb=s==7?k(t,at(7,.4),at(7,.55)):0;hava.visible=hb>.01;if(hb>.01){for(let i=0;i<HN;i++){const v=hv[i],p=(v[1]+t*.35*v[2])%1,y=p<.75?mix(-3.2,-.12,ez(p/.75)):-.12-.5*Math.abs(Math.sin((p-.75)*20))*(1-p)*3;yer(hava,i,v[0]+Math.sin(p*9+i)*.12,y,.55,hb*v[3]*(p<.06?p/.06:p>.94?(1-p)/.06:1))}hava.instanceMatrix.needsUpdate=true}
 const db=s==8?k(t,at(8,.58),at(8,.72)):0;dam.visible=db>.01;if(db>.01){for(let i=0;i<DN;i++){const v=dv[i],p=(v[1]+t*.42*v[2])%1;yer(dam,i,-Math.abs(v[0])-.35,.05-p*4.2,.5,db*v[3]*(1-p*.5))}dam.instanceMatrix.needsUpdate=true}
 const cg=s==5?pop((t-at(5,.2))/.9):s==9?pop((t-at(9,.35))/.9):0;cet.visible=cg>.02;cet.position.set(s==5?1.92:3.0,-.02,.6);cet.scale.set(1,Math.max(.01,cg),1);
 kamera(t);R.render(S,C);KNC={s,u,t,h,at,kars};}
// ---- yazılar
const pr=(x,y,z)=>{const v=new T.Vector3(x,y,z).project(C);return[(v.x+1)/2*W,(1-v.y)/2*H]};
const F=(n,a=800)=>`${a} ${n*W/1080}px Poppins`,q1=W/1080;
function yaz(s,x,y,n,renk='#fff',o={}){X.save();X.font=F(n,o.a||800);X.textAlign=o.h||'center';X.textBaseline='middle';X.globalAlpha=o.al??1;X.lineJoin='round';X.lineWidth=(o.k??n*.2)*q1;X.strokeStyle=o.kr||'rgba(16,28,44,.92)';if(o.k!==0)X.strokeText(s,x,y);X.fillStyle=renk;X.fillText(s,x,y);X.restore()}
function kutu(x,y,w,h,r,renk,al=1){X.save();X.globalAlpha=al;X.fillStyle=renk;X.shadowColor='rgba(0,0,0,.35)';X.shadowBlur=18*q1;X.shadowOffsetY=6*q1;X.beginPath();X.roundRect(x,y,w,h,r);X.fill();X.restore()}
function cip(s,x,y,n,zem,renk,a,ok){if(a<=.01)return;X.save();X.font=F(n);let w=X.measureText(s).width+56*q1;if(w>1000*q1){n*=1000*q1/w;w=1000*q1}const h=n*1.75*q1;if(ok){X.globalAlpha=Math.min(1,a);X.strokeStyle='#fff';X.lineWidth=5*q1;X.setLineDash([12*q1,9*q1]);X.beginPath();X.moveTo(x,y);X.lineTo(...ok);X.stroke();X.setLineDash([]);X.fillStyle='#fff';X.beginPath();X.arc(...ok,10*q1,0,7);X.fill()}X.translate(x,y);X.scale(a,a);kutu(-w/2,-h/2,w,h,h/2,zem);X.restore();X.save();X.translate(x,y);X.scale(a,a);yaz(s,0,n*.05*q1,n,renk,{k:0});X.restore()}
function baslik(a,b,t,t0,rb='#ffd54a'){const p=pop((t-t0)/.55);if(p<=0||t<t0)return;X.save();X.translate(W/2,285*q1);X.scale(p,p);X.font=F(78);const n=Math.min(78,78*960*q1/Math.max(X.measureText(a).width,X.measureText(b||'').width));yaz(a,0,b?-.58*n*q1:0,n,b?'#fff':rb);b&&yaz(b,0,.62*n*q1,n,rb);X.restore()}
function altyazi(t){for(const p of P.ALT){if(t<p[0]||t>=p[1])continue;let sn=0;while(sn<9&&p[0]+.05>=B[sn+1])sn++;const u0=(p[0]-B[sn])/D[sn],w=p[2],y=({2:1490,4:u0>.5?1185:1395,5:1185,7:1490,8:1010}[sn]||1395)*q1;X.font=F(62);const ar=X.measureText(' ').width,sat=[[]];let gen=0;for(const z of w){const g=X.measureText(z[0]).width;if(gen+g>880*q1&&sat.at(-1).length){sat.push([]);gen=0}sat.at(-1).push([...z,g]);gen+=g+ar}sat.forEach((st,i)=>{let top=st.reduce((a,z)=>a+z[3]+ar,-ar),x=W/2-top/2;for(const z of st){const ak=t>=z[1]&&t<z[2];yaz(z[0],x+z[3]/2,y+i*84*q1,62,ak?'#ffd54a':'#ffffff');x+=z[3]+ar}})}}
const vir=(x,n=1)=>x.toFixed(n).replace('.',',').replace('-','−');
const CEV={"KAR, BUĞDAYIN": ["IS SNOW A BLANKET", "¿LA NIEVE ES MANTA"], "HAVA  −17 °C": ["AIR  −17 °C (1 °F)", "AIRE  −17 °C"], "KARIN ÜSTÜ  −15 °C": ["TOP OF SNOW  −15 °C (5 °F)", "SOBRE LA NIEVE  −15 °C"], "52 CM KAR": ["52 CM (20 IN) OF SNOW", "52 CM DE NIEVE"], "KARIN İÇİ": ["SNOW IS", "LA NIEVE ESTÁ"], "HAVA DOLU": ["FULL OF AIR", "LLENA DE AIRE"], "ISI İÇERİDE KALIR": ["HEAT STAYS INSIDE", "EL CALOR SE QUEDA"], "KÖK BOĞAZI": ["THE CROWN", "LA CORONA"], "YAPRAK YANSA BİLE": ["EVEN IF LEAVES BURN", "AUNQUE SE QUEMEN LAS HOJAS"], "YENİDEN SÜRER": ["IT GROWS BACK", "VUELVE A BROTAR"], "YAKLAŞIK": ["ABOUT", "UNOS"], "7 CM YETEBİLİR": ["7 CM (3 IN) MAY DO", "7 CM PUEDEN BASTAR"], "NE ZAMAN": ["WHEN IS IT", "¿CUÁNDO ES"], "DÜŞMAN OLUR?": ["AN ENEMY?", "ENEMIGA?"], "KAR KÜFÜ": ["SNOW MOLD", "MOHO DE LA NIEVE"], "BUZ KABUĞU": ["AN ICE SHEET", "LA CAPA DE HIELO"], "HAVA GEÇİRMEZ": ["BLOCKS THE AIR", "NO DEJA PASAR AIRE"], "KAR: YORGAN": ["SNOW: BLANKET", "NIEVE: MANTA"], "BUZ: DÜŞMAN": ["ICE: ENEMY", "HIELO: ENEMIGO"], "100 günü aşarsa riskli": ["risky after 100 days", "riesgo tras 100 días"], "3–4 hafta sürerse boğar": ["suffocates in 3–4 weeks", "asfixia en 3–4 semanas"], "ERİYEN KAR": ["MELTING SNOW", "LA NIEVE DERRETIDA"], "TARLAYA SU OLUR": ["WATERS THE FIELD", "DEJA AGUA"], "SİZİN TARLADA": ["HOW DEEP IS THE SNOW", "¿CUÁNTA NIEVE HAY"], "KAÇ SANTİM KAR VAR?": ["IN YOUR FIELD?", "EN TU CAMPO?"], "YORGANI MI, DÜŞMANI MI?": ["OR AN ENEMY FOR WHEAT?", "O ENEMIGA DEL TRIGO?"]},Y=m=>P.DIL?CEV[m][P.DIL=='en'?0:1]:m,KY=m=>!P.DIL?m:m.replace('Kaynak',P.DIL=='en'?'Source':'Fuente').replace(' ve ',' & ').replace('Bahri Dağdaş Araştırma Enstitüsü dergisi','Bahri Dagdas Research Inst., Türkiye').replace('Nebraska Üniversitesi','Univ. of Nebraska');
function hud(){const{s,u,t,h,at}=KNC;
 if(s==0){baslik(Y('KAR, BUĞDAYIN'),Y('YORGANI MI, DÜŞMANI MI?'),t,-.3)}
 if(s==1){cip(Y('HAVA  −17 °C'),W*.5,310*q1,66,'#2f6fb5','#fff',pop((t-at(1,.12))/.5));const a=pr(1.2,h+.1,0);cip(Y('KARIN ÜSTÜ  −15 °C'),W*.5,a[1]+190*q1,56,'#eaf4ff','#1d4e86',pop((t-at(1,.5))/.5),a)}
 if(s==2){const a=pr(-1.35,.02,.2),p=pop((t-at(2,.52))/.5);const g=k(t,at(2,.5),at(2,.8));cip(P.DIL=='en'?`SOIL SURFACE  ${mix(-15,-1.6,g).toFixed(1).replace('-','−')} °C`:`${P.DIL=='es'?'SUELO':'TOPRAK YÜZÜ'}  ${vir(mix(-15,-1.6,g))} °C`,W*.5,310*q1,62,'#ff8a3c','#fff',p,p>.5?[a[0],a[1]]:null);const c=pr(-2.1,5.2,.2);cip(Y('52 CM KAR'),W*.5,760*q1,48,'#ffffff','#1d4e86',pop((t-at(2,.12))/.5)*(1-k(t,at(2,.44),at(2,.5))))}
 if(s==3){baslik(Y('KARIN İÇİ'),Y('HAVA DOLU'),t,at(3,.1),'#8fd4ff');cip(Y('ISI İÇERİDE KALIR'),W*.5,455*q1,50,'#ff8a3c','#fff',pop((t-at(3,.55))/.5))}
 if(s==4){const a=pr(.3,-.62,.75);if(u<.6)cip(Y('KÖK BOĞAZI'),W*.5,330*q1,66,'#ffd54a','#4a2c10',pop((t-at(4,.08))/.5),[a[0],a[1]]);if(u>=.68&&u<.83)baslik(Y('YAPRAK YANSA BİLE'),'',t,at(4,.69));if(u>=.83)baslik(Y('YENİDEN SÜRER'),'',t,at(4,.84),'#9be15d')}
 if(s==5){baslik(Y('YAKLAŞIK'),Y('7 CM YETEBİLİR'),t,at(5,.62));const p=pop((t-at(5,.64))/.4),a=pr(1.54,1.4,.7),b=pr(2.3,1.4,.7);if(p>0){X.save();X.strokeStyle='#e23b2e';X.lineWidth=11*q1;X.beginPath();X.moveTo(...a);X.lineTo(a[0]+(b[0]-a[0])*Math.min(1,p),b[1]);X.stroke();X.restore()}}
 if(s==6){const g=Math.round(100*k(t,at(6,.34),at(6,.68)));if(u<.31)baslik(Y('NE ZAMAN'),Y('DÜŞMAN OLUR?'),t,at(6,.03),'#ff7a6b');else{cip(P.DIL=='en'?`DAY ${g}`:P.DIL=='es'?`DÍA ${g}`:`${g}. GÜN`,W*.5,300*q1,84,g>85?'#d9483b':'#ffffff',g>85?'#fff':'#1d3556',pop((t-at(6,.31))/.4));if(u>.71)cip(Y('KAR KÜFÜ'),W*.5,450*q1,60,'#f3c3cc','#6a1f30',pop((t-at(6,.72))/.45))}}
 if(s==7){if(u<.5)baslik(Y('BUZ KABUĞU'),Y('HAVA GEÇİRMEZ'),t,at(7,.24),'#8fd4ff');else{const g=1+Math.min(3,Math.floor(4*c01((u-.55)/.33)));cip(P.DIL=='en'?`WEEK ${g}`:P.DIL=='es'?`SEMANA ${g}`:`${g}. HAFTA`,W*.5,300*q1,84,g>2?'#d9483b':'#ffffff',g>2?'#fff':'#1d3556',pop((t-at(7,.52))/.4))}}
 if(s==8){const e=1-k(t,at(8,.56),at(8,.62));cip(Y('KAR: YORGAN'),W*.27,330*q1,50,'#3fa34d','#fff',pop((t-at(8,.12))/.45)*e);cip(Y('BUZ: DÜŞMAN'),W*.74,330*q1,50,'#d9483b','#fff',pop((t-at(8,.33))/.45)*e);cip(Y('100 günü aşarsa riskli'),W*.27,425*q1,31,'#ffffff','#23622d',pop((t-at(8,.22))/.45)*e);cip(Y('3–4 hafta sürerse boğar'),W*.74,425*q1,31,'#ffffff','#8e2419',pop((t-at(8,.42))/.45)*e);if(u>.62)baslik(Y('ERİYEN KAR'),Y('TARLAYA SU OLUR'),t,at(8,.63),'#8fd4ff')}
 if(s==9){baslik(Y('SİZİN TARLADA'),Y('KAÇ SANTİM KAR VAR?'),t,at(9,.12))}
 const kay=[,'Kaynak: Bahri Dağdaş Araştırma Enstitüsü dergisi, 2005','Kaynak: Bahri Dağdaş Araştırma Enstitüsü dergisi, 2005',,'Kaynak: WSU Extension FS369E','Kaynak: Aase ve Siddoway, 1979','Kaynak: PNW Handbook · WSU','Kaynak: Nebraska Üniversitesi CropWatch'][s];if(kay)yaz(KY(kay),W/2,166*q1,25,'#fff',{a:600,k:6,al:.92});
 X.save();X.globalAlpha=.9;yaz(({en:'FARM LAB',es:'CAMPO LAB'})[P.DIL]||'TARIM LAB',W/2,118*q1,36,'#fff',{k:7});X.restore();altyazi(t)}
window.kare=(t,q=.93)=>{dunya(t);X.drawImage(R.domElement,0,0,W,H);hud();return cv.toDataURL('image/jpeg',q)};
document.fonts.load('800 60px Poppins').then(()=>document.fonts.load('600 60px Poppins')).then(()=>{window.hazir=1});
