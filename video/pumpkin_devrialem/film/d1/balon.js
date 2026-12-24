import {THREE,hs,gurultu,doku,gok} from './ortak.js';
export function kur(R){
  const S=new THREE.Scene(),sun=new THREE.Vector3(-.7,.6,.5);S.environment=gok([252,206,160],[150,188,226],[60,110,186],sun);S.environmentIntensity=.75;
  const L=new THREE.DirectionalLight(0xffdcae,3.4);L.position.copy(sun).multiplyScalar(40);L.castShadow=true;L.shadow.mapSize.set(2048,2048);Object.assign(L.shadow.camera,{left:-14,right:14,top:26,bottom:-4,near:1,far:90});L.shadow.bias=-.0006;L.shadow.normalBias=.03;S.add(L,L.target);L.target.position.set(0,8,0);
  const n1=gurultu(512,5,3,4),n2=gurultu(512,5,4,24),N=(a,x,y)=>a[((y&511)<<9)+(x&511)];
  // hasir
  const h=(rep)=>{const f=(x,y)=>{const c=Math.floor(x/32),r=Math.floor(y/16),k=(c+r)%2,u=(x%32)/32,v=(y%16)/16;const p=k?Math.sin(v*Math.PI)*(.55+.45*Math.sin(u*Math.PI)):.35+.4*Math.sin(u*Math.PI);return p;};
    return new THREE.MeshStandardMaterial({map:doku(512,(x,y)=>{const p=f(x,y),q=(.42+.62*p)*(.82+.36*N(n1,x,y))*(.9+.2*N(n2,x,y));return[206*q,146*q,82*q];},{rep}),bumpMap:doku(512,(x,y)=>{const q=f(x,y)*255;return[q,q,q];},{rep,srgb:false}),bumpScale:5,roughness:.85});};
  const has=h([3,2]),deri=new THREE.MeshStandardMaterial({color:0x5e3018,roughness:.55,bumpMap:doku(256,(x,y)=>{const q=120+110*N(n2,x*2,y*2);return[q,q,q];},{rep:[6,1],srgb:false}),bumpScale:1}),ip=new THREE.MeshStandardMaterial({color:0xcbb287,roughness:.95}),cel=new THREE.MeshStandardMaterial({color:0xc9ced6,metalness:1,roughness:.25});
  const M=(g,m,x,y,z,p)=>{const o=new THREE.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;p.add(o);return o;};
  const cub=(a,b,r,m,p)=>{const d=b.clone().sub(a),o=M(new THREE.CylinderGeometry(r,r,d.length(),10),m,0,0,0,p);o.position.copy(a).add(b).multiplyScalar(.5);o.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),d.normalize());return o;};
  const V=(x,y,z)=>new THREE.Vector3(x,y,z);
  const arka=new THREE.Group(),on=new THREE.Group(),kub=new THREE.Group();S.add(arka,on,kub);
  const W=1.7,D=1.05,H=1.05;// sepet: on yuz +z
  M(new THREE.BoxGeometry(W*2,H,.12),has,0,H/2,-D,arka);for(const s of[1,-1]){M(new THREE.BoxGeometry(.12,H,D*2),has,s*W,H/2,0,arka);cub(V(s*W,H+.05,-D),V(s*W,H+.05,D),.085,deri,arka);cub(V(s*W,H,-D),V(s*.75,4.6,-.45),.035,ip,arka);}cub(V(-W-.03,H+.05,-D),V(W+.03,H+.05,-D),.085,deri,arka);M(new THREE.BoxGeometry(W*2,.08,D*2),has,0,.04,0,arka);
  M(new THREE.BoxGeometry(W*2+.1,H,.14),h([3,2]),0,H/2,D,on);cub(V(-W-.05,H+.05,D),V(W+.05,H+.05,D),.1,deri,on);M(new THREE.BoxGeometry(W*2+.16,.14,.2),deri,0,.07,D,on);for(const x of[-W,W])M(new THREE.CylinderGeometry(.075,.075,H,12),deri,x,H/2,D+.05,on);for(const s of[1,-1])cub(V(s*W,H,D),V(s*.75,4.6,.45),.035,ip,on);
  for(const x of[-1.05,1.05]){const kt=M(new THREE.SphereGeometry(.24,20,16),new THREE.MeshStandardMaterial({color:0xb99a68,roughness:1,bumpMap:doku(256,(x,y)=>{const q=(x%8<4)^(y%8<4)?220:110;return[q,q,q];},{rep:[3,3],srgb:false}),bumpScale:2}),x,.42,D+.24,on);kt.scale.set(1,1.35,.85);cub(V(x,.7,D+.2),V(x,H+.05,D+.05),.022,ip,on);}
  // ocak
  const oc=new THREE.Group();S.add(oc);for(const s of[1,-1]){cub(V(s*.75,4.6,-.45),V(s*.75,4.6,.45),.05,cel,oc);cub(V(-.75,4.6,s*.45),V(.75,4.6,s*.45),.05,cel,oc);}M(new THREE.CylinderGeometry(.34,.26,.5,20,1,true),cel,0,4.75,0,oc).material.side=2;
  const alev=new THREE.Group();S.add(alev);for(const[r,hh,c]of[[.26,2.2,0xff8a1e],[.17,1.7,0xffd23a],[.09,1.1,0xfff6d8]]){const o=new THREE.Mesh(new THREE.SphereGeometry(r,16,16),new THREE.MeshBasicMaterial({color:c,transparent:true,opacity:.75,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false}));o.scale.y=hh/r/2;o.position.y=5+hh/2;alev.add(o);}
  // kubbe (balon zarfi)
  const pr=[];for(let i=0;i<=60;i++){const u=i/60,a=u*Math.PI;let r=7.2*Math.sin(a*.5+0)*1;const y=u;r=7.4*Math.pow(Math.sin(Math.PI*Math.pow(1-y,.78)*.985+.0),.86);if(y<.02)r=1.05;r=Math.max(r,y>.99?0.02:.95+0*(1));pr.push(new THREE.Vector2(y>=1?.01:r,6.3+y*16.2));}
  const g=new THREE.LatheGeometry(pr,192),p=g.attributes.position,co=[],K=24,cl=['#e8443a','#ffd23a','#2fb3a8','#fff4df'].map(c=>new THREE.Color(c));for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),a=Math.atan2(x,z)/(2*Math.PI)*K+K,f=a-Math.floor(a),b=1+.035*Math.sin(f*Math.PI);p.setX(i,x*b);p.setZ(i,z*b);}g.computeVertexNormals();
  const zar=new THREE.MeshStandardMaterial({side:2,roughness:.62,map:doku(1024,(x,y)=>{const d=x/1024*K,k=Math.floor(d),f=d-k,v=1-y/1024;const C=[[226,62,52],[255,206,60],[42,170,160],[255,242,220]];let q=C[(k+(v>.47&&v<.62?2:0))%4];if(v>.455&&v<.47||v>.62&&v<.635)q=[60,34,60];if(v<.05)q=[90,40,40];const s=(f<.035||f>.965)?.72:1,pn=(y%64)<1.5?.9:1,w=(.9+.18*N(n1,x>>1,y>>1))*s*pn;return q.map(z=>Math.min(255,z*w));}),bumpMap:doku(512,(x,y)=>{const q=N(n1,x*2,y)*150+60;return[q,q,q];},{rep:[4,2],srgb:false}),bumpScale:2.5,emissive:0xff7a2a,emissiveIntensity:.035});
  const z0=new THREE.Mesh(g,zar);z0.castShadow=z0.receiveShadow=true;kub.add(z0);for(let i=0;i<12;i++){const a=i/12*6.283;cub(V(Math.sign(Math.sin(a))*.75,4.6,Math.sign(Math.cos(a))*.45),V(Math.sin(a)*1.02,6.35,Math.cos(a)*1.02),.016,ip,kub);}
  const KM=new THREE.PerspectiveCamera(30,1,.1,300);
  return{kare(R,a){const m=a.kat;arka.visible=m!=='on';on.visible=m!=='arka';kub.visible=m==='tam';oc.visible=m!=='on';alev.visible=m==='tam'?!!a.ates:!!a.ates&&m==='arka';
    if(m==='tam'){KM.fov=24;KM.position.set(0,a.y??9,62);KM.lookAt(0,11.3,0);S.rotation.y=a.don||0;}else{KM.fov=30;KM.position.set(0,a.ky??2.5,a.kz??11.2);KM.lookAt(0,a.kb??2.32,0);S.rotation.y=0;}
    const[w,h]=a.boy;KM.aspect=w/h;KM.updateProjectionMatrix();R.setClearColor(0,0);R.render(S,KM);return null;}};
}
