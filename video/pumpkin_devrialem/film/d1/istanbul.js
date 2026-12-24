import {THREE,hs,rng,gurultu,doku,gok} from './ortak.js';
export function kur(R){
  const S=new THREE.Scene(),sun=new THREE.Vector3(-.62,.55,.62);
  const env=gok([250,214,176],[150,190,226],[52,104,176],sun);S.background=env;S.environment=env;S.environmentIntensity=.62;S.fog=new THREE.Fog(0xdcc9b8,380,2600);
  const L=new THREE.DirectionalLight(0xffe2b4,3.5);L.position.copy(sun).multiplyScalar(260);L.castShadow=true;L.shadow.mapSize.set(4096,4096);Object.assign(L.shadow.camera,{left:-125,right:125,top:110,bottom:-60,near:20,far:560});L.shadow.bias=-.0004;L.shadow.normalBias=.12;S.add(L,L.target);L.target.position.set(0,12,45);
  const n1=gurultu(512,6,1,4),n2=gurultu(512,6,2,16),N=(a,x,y)=>a[((y&511)<<9)+(x&511)];
  const tas=(c,b,rep,sira=16)=>doku(512,(x,y)=>{const r=Math.floor(y/sira),jx=(x+(r%2)*sira*1.1)%(sira*2.2|0),j=(y%sira<1.6||jx<1.6)?.80:1,t=.90+.16*hs(r,Math.floor((x+(r%2)*sira*1.1)/(sira*2.2)))-.05;const k=(.72+.55*N(n1,x,y))*(.86+.28*N(n2,x,y))*j*t;return c.map((q,i)=>(q*(1-b*N(n1,y,x))+b*N(n1,y,x)*[120,96,84][i])*k);},{rep});
  const bmp=(rep,sira=16)=>doku(512,(x,y)=>{const r=Math.floor(y/sira),jx=(x+(r%2)*sira*1.1)%(sira*2.2|0),j=(y%sira<2||jx<2)?60:150;const v=j+90*N(n2,x,y);return[v,v,v];},{rep,srgb:false});
  const mat=(c,b,rep,o={})=>new THREE.MeshStandardMaterial({map:tas(c,b,rep),bumpMap:bmp(rep),bumpScale:1.6,roughness:.93,...o});
  const dm=(c,b,o)=>{const m=mat(c,b,[1,1],o);m.userData.dunya=1;return m;},duv=dm([232,176,140],.22),duv2=dm([222,160,126],.28),kem=mat([238,196,160],.2,[.075,.075]),acik=mat([232,214,186],.25,[4,4]),beyaz=mat([238,230,214],.18,[4,9]),tugla=mat([190,104,78],.3,[4,12]);
  const kursun=(u,v)=>new THREE.MeshStandardMaterial({map:doku(512,(x,y)=>{const s=x%32<2.4?.62:1,h=y%64<1.6?.82:1,k=(.72+.5*N(n1,x,y))*s*h;return[134*k,150*k,160*k];},{rep:[u,v]}),bumpMap:doku(512,(x,y)=>{const q=x%32<3?230:120;return[q,q,q];},{rep:[u,v],srgb:false}),bumpScale:2,roughness:.55,metalness:.35});
  const k1=kursun(5,2),k2=kursun(3,1),altin=new THREE.MeshStandardMaterial({color:0xe8b23a,metalness:1,roughness:.28});
  const cam=new THREE.MeshStandardMaterial({color:0x2a3440,roughness:.25,metalness:.4});
  const A=new THREE.Group();S.add(A);
  const M=(g,m,x=0,y=0,z=0,p=A)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o;};
  const B=(w,h,d,m,x,y,z,p)=>{const g=new THREE.BoxGeometry(w,h,d),u=g.attributes.uv;if(m.userData.dunya)for(let i=0;i<24;i++){const f=i>>2;u.setXY(i,u.getX(i)*(f<2?d:w)/13+x*.03,u.getY(i)*(f===2||f===3?d:h)/13+y/13);}return M(g,m,x,y+h/2,z,p);};
  const kemer=(w,h)=>{const s=new THREE.Shape(),r=w/2;s.moveTo(-r,0);s.lineTo(r,0);s.lineTo(r,h-r);s.absarc(0,h-r,r,0,Math.PI);s.lineTo(-r,0);return s;};
  const pg={},pen=(x,y,z,w=1.8,h=3.6,ry=0,p=A)=>{const k=w+'_'+h;pg[k]||=[new THREE.ExtrudeGeometry(kemer(w,h),{depth:.25,bevelEnabled:false}),new THREE.ExtrudeGeometry(kemer(w*1.32,h+w*.16),{depth:.16,bevelEnabled:false})];const g=new THREE.Group();const a=new THREE.Mesh(pg[k][1],acik),b=new THREE.Mesh(pg[k][0],cam);b.position.z=.02;a.receiveShadow=b.receiveShadow=true;g.add(a,b);g.position.set(x,y,z);g.rotation.y=ry;p.add(g);};
  const kubbe=(r,h,m,x,y,z,p=A,ph=0,pl=Math.PI*2)=>{const g=new THREE.SphereGeometry(r,64,24,ph,pl,0,Math.PI/2);const o=M(g,m,x,y,z,p);o.scale.y=h/r;return o;};
  const alem=(x,y,z,s=1)=>{M(new THREE.SphereGeometry(.55*s,16,12),altin,x,y+.5*s,z);M(new THREE.SphereGeometry(.38*s,16,12),altin,x,y+1.4*s,z);M(new THREE.CylinderGeometry(.09*s,.14*s,3.4*s,8),altin,x,y+1.7*s,z);const t=M(new THREE.TorusGeometry(.55*s,.12*s,8,24,Math.PI*1.45),altin,x,y+3.9*s,z);t.rotation.z=Math.PI*.78;};
  // --- ana kutle (on cephe +z)
  B(76,13,70,duv,0,0,0);B(77,.9,71,acik,0,13,0);B(60,13,62,duv,0,13.5,0);B(61,.8,63,k2,0,26.4,0);B(40,15,40,duv2,0,26,0);
  B(41.4,1,41.4,acik,0,40.4,0);
  // on ve arka buyuk kemer + kalkan duvar
  for(const s of[1,-1]){const c=new THREE.ExtrudeGeometry((()=>{const q=kemer(34,24);q.holes.push(new THREE.Path().setFromPoints(kemer(29.5,21.6).getPoints(32)));return q;})(),{depth:3.2,bevelEnabled:false});const o=M(c,kem,0,18.6,s>0?20:-23.2);
    for(let i=-3;i<=3;i++)pen(i*3.7,20.6,20.1*s,1.9,4.2,s>0?0:Math.PI);for(let i=-2;i<=2;i++)pen(i*4,27.2,20.1*s,2,Math.abs(i)===2?4.2:5.8,s>0?0:Math.PI);pen(0,34.4,20.1*s,3,4.6,s>0?0:Math.PI);
    // dev payandalar
    for(const x of[-23.6,23.6]){B(9.6,33,17,duv,x,0,s*27.5);const cat=M(new THREE.CylinderGeometry(4.9,4.9,17.4,24,1,false,Math.PI/2,Math.PI),k2,x,33,s*27.5);cat.rotation.x=Math.PI/2;cat.rotation.y=0;cat.scale.set(1,1,.55);for(const h of[5,12,19,26])pen(x,h,s*36.05,1.5,3,s>0?0:Math.PI);}
  }
  // yarim kubbeler (sag/sol) + kucuk eksedralar
  for(const s of[1,-1]){M(new THREE.CylinderGeometry(16.6,16.6,11.8,48,1,false,s>0?0:Math.PI,Math.PI),mat([226,168,134],.26,[6,1]),s*20,31.9,0);kubbe(17.2,11,k1,s*20,37.7,0,A,s>0?Math.PI/2:-Math.PI/2,Math.PI);for(let i=-3;i<=3;i++){const a=i*.36;pen(s*(20+16.6*Math.cos(a)),32,16.6*Math.sin(a),1.7,3.8,s>0?Math.PI/2-a:-Math.PI/2+a);};for(const z of[-17,17]){M(new THREE.CylinderGeometry(8,8,7,32),mat([226,168,134],.26,[4,1]),s*27,29.4,z);kubbe(8.4,6,k2,s*27,32.9,z);}}
  // kasnak + ana kubbe
  M(new THREE.CylinderGeometry(17.6,18.6,5.6,80),duv,0,43.6,0);for(let i=0;i<40;i++){const a=i/40*Math.PI*2;const g=new THREE.Group();g.position.set(Math.sin(a)*17.9,41.2,Math.cos(a)*17.9);g.rotation.y=a;A.add(g);const p=new THREE.Mesh(new THREE.BoxGeometry(1.15,5.6,1.5),duv2);p.position.set(1.4,2.8,.2);p.castShadow=true;g.add(p);pen(0,.8,.18,1.25,3.6,0,g);}
  M(new THREE.CylinderGeometry(18.3,18.3,.8,80),k2,0,46.6,0);kubbe(17.4,12.6,k1,0,46.8,0);alem(0,59.2,0,1.25);
  // cephe pencereleri, giris, on turbeler
  for(let i=-8;i<=8;i++){if(Math.abs(Math.abs(i*4.3)-23.6)<6)continue;pen(i*4.3,4,35.1,1.9,5);if(Math.abs(i)<7)pen(i*4.3,16.5,31.1,1.8,4.4);}
  for(let i=-7;i<=7;i++)for(const s of[1,-1]){pen(s*38.05,4,i*4.4,1.9,5,s*Math.PI/2);if(Math.abs(i)<7)pen(s*30.05,16.5,i*4.3,1.8,4.4,s*Math.PI/2);}
  for(const [x,z,r] of[[-46,40,6.6],[-31,49,7.4],[33,48,7],[47,38,5.6]]){M(new THREE.CylinderGeometry(r,r,8,8),acik,x,4,z).rotation.y=Math.PI/8;M(new THREE.CylinderGeometry(r*1.06,r*1.06,.7,8),k2,x,8.2,z).rotation.y=Math.PI/8;kubbe(r*.93,r*.8,k2,x,8.5,z);alem(x,8.5+r*.8,z,.55);for(let i=0;i<8;i++){const a=i/8*Math.PI*2;pen(x+Math.sin(a)*r*.925,1.6,z+Math.cos(a)*r*.925,1.6,4.4,a);}}
  // minareler
  const min=(x,z,m,h,r)=>{B(r*3,14,r*3,m,x,0,z);M(new THREE.CylinderGeometry(r*1.05,r*2,5,16),m,x,16.4,z);M(new THREE.CylinderGeometry(r*.92,r,h-19,16),m,x,19+(h-19)/2,z);for(const q of[.58,.80]){const y=h*q;M(new THREE.CylinderGeometry(r*1.75,r*.95,2.2,24),acik,x,y,z);M(new THREE.CylinderGeometry(r*1.78,r*1.78,1.3,24,1,true),beyaz,x,y+1.7,z).material.side=2;}M(new THREE.CylinderGeometry(r*1.04,r*1.04,.6,20),acik,x,h,z);M(new THREE.ConeGeometry(r*1.12,h*.17,20),k2,x,h+h*.085,z);alem(x,h*1.165,z,.75);};
  min(-51,34,beyaz,66,2.2);min(51,34,tugla,62,2.5);min(-53,-38,beyaz,72,2.7);min(53,-38,beyaz,72,2.7);
  // --- meydan
  const kal=new THREE.MeshStandardMaterial({map:tas([196,186,172],.2,[60,60],32),bumpMap:bmp([60,60],32),bumpScale:1.2,roughness:.9});const z0=M(new THREE.PlaneGeometry(700,420),kal,0,.0,150,S);z0.rotation.x=-Math.PI/2;z0.castShadow=false;
  const cimT=doku(512,(x,y)=>{const k=.6+.8*N(n2,x*3,y*3)*(.7+.6*N(n1,x,y));return[92*k,128*k,48*k];},{rep:[14,14]});const cim=new THREE.MeshStandardMaterial({map:cimT,roughness:1});
  for(const s of[1,-1]){const o=B(62,.35,62,cim,s*44,0,96,S);o.castShadow=false;const k=B(63.6,.28,63.6,acik,s*44,0,96,S);k.castShadow=false;}
  // havuz
  M(new THREE.CylinderGeometry(9.6,10,1.1,48),acik,0,.55,96,S);M(new THREE.CylinderGeometry(8.9,8.9,.1,48),new THREE.MeshStandardMaterial({color:0x3f8fa6,roughness:.08,metalness:.2}),0,1.1,96,S);
  const damla=new THREE.InstancedMesh(new THREE.SphereGeometry(.09,5,4),new THREE.MeshStandardMaterial({color:0xffffff,roughness:.1,emissive:0x8899aa,emissiveIntensity:.5}),2600);S.add(damla);const m4=new THREE.Matrix4();
  // agaclar: yaprak kumesi
  const yap=new THREE.MeshStandardMaterial({map:doku(64,(x,y)=>{const d=Math.hypot((x-32)/15,(y-32)/27);const k=.75+.4*hs(x>>2,y>>2);return[92*k,132*k,52*k,d<1?255:0];}),alphaTest:.5,side:2,roughness:.9});const gov=new THREE.MeshStandardMaterial({color:0x5b4636,roughness:1});
  const T=[[-22,72,1],[-38,70,1.15],[-60,74,1.2],[-68,96,1.1],[-60,118,1.2],[24,72,1.05],[40,70,1.1],[62,76,1.25],[69,98,1.1],[58,120,1.15],[-84,60,1.3],[86,58,1.3],[-90,110,1.3],[92,108,1.3]];const NL=1500,yi=new THREE.InstancedMesh(new THREE.PlaneGeometry(.9,.9),yap,NL*T.length);yi.castShadow=yi.receiveShadow=true;const e=new THREE.Euler(),q=new THREE.Quaternion(),v=new THREE.Vector3(),sc=new THREE.Vector3(),col=new THREE.Color(),r=rng(5);let c=0;
  for(const[x,z,k]of T){M(new THREE.CylinderGeometry(.28*k,.5*k,7*k,8),gov,x,3.5*k,z,S);const kum=[...Array(9)].map(()=>[x+(r()-.5)*5.6*k,(6.4+r()*5)*k,z+(r()-.5)*5.6*k,(1.5+r()*1.3)*k]);for(let i=0;i<NL;i++){const u=kum[i%9],a=r()*6.283,b=Math.acos(2*r()-1),R0=u[3]*(.72+.3*r());v.set(u[0]+R0*Math.sin(b)*Math.cos(a),u[1]+R0*Math.cos(b)*.85,u[2]+R0*Math.sin(b)*Math.sin(a));e.set(r()*6,r()*6,r()*6);q.setFromEuler(e);sc.setScalar(.7+r()*.7);m4.compose(v,q,sc);yi.setMatrixAt(c,m4);col.setHSL(.24+.05*r(),.45,.42+.28*r()*(.5+Math.cos(b)*.5));yi.setColorAt(c++,col);}}S.add(yi);
  // cicek tarhi
  const ci=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(.24,0),new THREE.MeshStandardMaterial({roughness:.8}),2400);for(let i=0;i<2400;i++){const s=i%2?1:-1,x=s*(16+r()*3.4),z=68+r()*56;m4.makeTranslation(x,.5+r()*.25,z);ci.setMatrixAt(i,m4);col.set(['#e8413a','#ffcf3a','#f7f3ea','#e86aa0'][(z/7|0)%4]);ci.setColorAt(i,col);}ci.castShadow=true;S.add(ci);
  // sehir + deniz + karsi yaka
  const evT=doku(256,(x,y)=>{const wx=x%32,wy=y%32,p=wx>9&&wx<22&&wy>8&&wy<25;const k=.85+.3*N(n1,x*2,y*2);return p?[70,78,92]:[236*k,222*k,200*k];},{rep:[1,1]});const ev=new THREE.InstancedMesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshStandardMaterial({map:evT,roughness:.9}),2600),ca=new THREE.InstancedMesh(new THREE.ConeGeometry(.76,.32,4,1).rotateY(Math.PI/4),new THREE.MeshStandardMaterial({color:0xb5573a,roughness:.95}),2600);c=0;
  for(let i=0;i<9000&&c<2600;i++){const x=(r()-.5)*1500,z=-r()*520-62+(Math.abs(x)>120?r()*300:0);if(Math.abs(x)<105&&z>-62)continue;const kiyi=-330+90*Math.sin(x*.006)+40*Math.sin(x*.021);if(z<kiyi)continue;const w=9+r()*10,h=8+r()*13,y=-Math.max(0,(-60-z))*.075;m4.compose(v.set(x,y+h/2-6,z),q.setFromEuler(e.set(0,r()*.5,0)),sc.set(w,h+12,w*(.8+r()*.4)));ev.setMatrixAt(c,m4);col.setHSL(.07+.05*r(),.35,.62+.25*r());ev.setColorAt(c,col);m4.compose(v.set(x,y+h+w*.13,z),q,sc.set(w*.98,w*.85,w*.98));ca.setMatrixAt(c,m4);c++;}ev.receiveShadow=true;S.add(ev,ca);
  const yer=M(new THREE.PlaneGeometry(2400,900),new THREE.MeshStandardMaterial({color:0x8f8a68,roughness:1}),0,-.4,360,S);yer.rotation.x=-Math.PI/2;yer.castShadow=false;const yer2=M(new THREE.PlaneGeometry(1700,300),new THREE.MeshStandardMaterial({color:0x7f8a58,roughness:1}),0,-11,-200,S);yer2.rotation.x=-Math.PI/2+.075;yer2.castShadow=false;
  const dn=doku(512,(x,y)=>{const a=N(n2,x+3,y)-N(n2,x-3,y),b=N(n2,x,y+3)-N(n2,x,y-3);return[128+a*420,128+b*420,235];},{rep:[70,70],srgb:false});const den=M(new THREE.PlaneGeometry(6000,4200),new THREE.MeshStandardMaterial({color:0x1d5f86,roughness:.18,metalness:.25,normalMap:dn,normalScale:new THREE.Vector2(.3,.3)}),0,-24,-1500,S);den.rotation.x=-Math.PI/2;den.castShadow=false;
  const hilT=doku(512,(x,y)=>{const k=N(n2,x*2,y*3)>.52?1:.62,h=hs(x>>2,y>>2)>.965?1.9:1;return[210*k*h,215*k*h,190*k*h].map(q=>Math.min(255,q));},{rep:[26,4]});
  for(const[z,h,cl,sd]of[[-1250,95,0x6f8a5c,1],[-1700,170,0x7b8f86,7]]){const g=new THREE.PlaneGeometry(5200,700,220,24);g.rotateX(-Math.PI/2);const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),zz=p.getZ(i),k=Math.max(0,1-Math.abs(zz)/350);p.setY(i,k*h*(.45+.35*Math.sin(x*.0021+sd)+.25*Math.sin(x*.0067+sd*2)+.4*(N(n1,(x*.12+900)|0,(zz*.2+300)|0)-.5))-26*(1-k));}g.computeVertexNormals();const o=M(g,new THREE.MeshStandardMaterial({color:cl,roughness:1,map:hilT}),0,0,z,S);o.castShadow=false;}
  // vapurlar
  for(let i=0;i<5;i++){const x=-320+i*170,z=-560-70*(i%3);B(30,5,8,beyaz,x,-24,z,S);B(20,4,6,beyaz,x,-19,z,S);const f=M(new THREE.CylinderGeometry(1.4,1.4,6,10),new THREE.MeshStandardMaterial({color:0xc8402e}),x,-13,z,S);}
  // lambalar
  for(const s of[1,-1])for(let i=0;i<5;i++){const x=s*13.2,z=64+i*15;M(new THREE.CylinderGeometry(.07,.12,4.4,8),new THREE.MeshStandardMaterial({color:0x22302a,roughness:.5,metalness:.6}),x,2.2,z,S);M(new THREE.SphereGeometry(.34,12,10),new THREE.MeshStandardMaterial({color:0xfff2d0,emissive:0xffd890,emissiveIntensity:.5}),x,4.6,z,S);}
  const K=new THREE.PerspectiveCamera(58,9/16,.5,6000);
  const su=t=>{for(let i=0;i<2600;i++){const j=i%13,a=j/12*6.283,u=((t*.75+hs(i,3))%1),y=1.2+u*(j===12?13:7)-u*u*(j===12?13:7),d=j===12?u*1.1:3.2+(1-0)*u*-2.2;m4.makeTranslation(Math.cos(a)*(d+(hs(i,1)-.5)*.5),y+(hs(i,2)-.5)*.3,96+Math.sin(a)*(d+(hs(i,4)-.5)*.5));damla.setMatrixAt(i,m4);}damla.instanceMatrix.needsUpdate=true;};
  return{S,K,su};
}
