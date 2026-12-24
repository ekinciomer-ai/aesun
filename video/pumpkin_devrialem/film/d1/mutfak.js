import {THREE,hs,rng,sahne,M,kutu,std,puruz,tas,doku,N,G1,G2,kemerS,levha,kam} from './kit.js';
export function kur(R){
  const {S,L}=sahne({alt:[255,214,160],orta:[240,190,140],ust:[190,130,100],gunes:[-.7,.62,.55],isik:0xffd49a,guc:3.2,sis:null,golge:9,hedef:[0,2,-1],cevre:.55,bulut:0});S.background=new THREE.Color(0x2a1810);
  const cini=std({roughness:.35,map:doku(512,(x,y)=>{const u=x%128,v=y%128,X=u-64,Y=v-64,r=Math.hypot(X,Y),a=Math.atan2(Y,X),d=u<3||v<3;const f=r<44*(.55+.45*Math.abs(Math.cos(a*4))),g=r<14;return d?[206,190,166]:g?[232,150,50]:f?[36,122,136]:[246,238,220];},{rep:[7,2.4]})}),siva=puruz([232,176,112],{rep:[3,2],b:1.5,k:.3}),ahs=puruz([130,80,46],{rep:[4,1],b:2.5}),bak=std({color:0xc8703a,metalness:1,roughness:.28}),cel=std({color:0xcfd4da,metalness:1,roughness:.26}),dos=std({roughness:.6,map:doku(512,(x,y)=>{const k=((x>>7)+(y>>7))%2,q=.9+.2*N(G1,x,y),d=x%128<2||y%128<2?.7:1;return(k?[186,92,62]:[214,130,88]).map(z=>z*q*d);},{rep:[5,4]})});
  const Z=M(S,new THREE.PlaneGeometry(16,12),dos,0,0,1);Z.rotation.x=-Math.PI/2;kutu(S,16,6,.2,siva,0,0,-3.1);M(S,new THREE.PlaneGeometry(16,2.1),cini,0,2.1,-2.98);
  // pencere
  const pn=std({color:0xffe6b4,emissive:0xffd58a,emissiveIntensity:1.1});M(S,levha(kemerS(2.2,2.7,.12),.06),ahs,-1.2,2.35,-3.0).scale.set(1.1,1.06,1);M(S,levha(kemerS(2.2,2.7,.12),.08),pn,-1.2,2.42,-3.0);for(const x of[-1.75,-1.2,-.65])kutu(S,.06,2.7,.08,ahs,x,2.42,-2.88);kutu(S,2.2,.06,.08,ahs,-1.2,3.6,-2.88);
  // tezgah + evye
  kutu(S,12,.95,1.15,ahs,0,0,-2.4);kutu(S,12.2,.12,1.3,std({color:0xe8dcc8,roughness:.4}),0,.95,-2.35);for(let i=-5;i<=5;i++)kutu(S,.9,.7,.05,puruz([150,92,52],{b:2}),i*1.05,.12,-1.8);
  kutu(S,2.6,.5,.95,cel,1.6,.98,-2.2);kutu(S,2.4,.06,.8,std({color:0xbfe4ee,roughness:.1}),1.6,1.44,-2.2);const mus=M(S,new THREE.TorusGeometry(.32,.045,12,24,Math.PI),bak,1.6,2.15,-2.62);M(S,new THREE.CylinderGeometry(.045,.045,.9,12),bak,1.28,1.72,-2.62);
  // raf + baharat kavanozlari
  const cb=[0xe04a1e,0xf2b01e,0xa8361e,0x7a9a3a,0xe87a1e,0x8a4a2a,0xf2d24a];for(const[y,x0,x1]of[[3.35,1.2,6.2],[4.25,1.2,6.2]]){kutu(S,x1-x0,.09,.5,ahs,(x0+x1)/2,y,-2.72);for(let i=0;i<9;i++){const x=x0+.3+i*.55,h=.42+.18*hs(i,y);M(S,new THREE.CylinderGeometry(.17,.19,h,20),std({color:cb[(i*3+(y|0))%7],roughness:.4}),x,y+.09+h/2,-2.7);M(S,new THREE.CylinderGeometry(.18,.18,.08,20),bak,x,y+.13+h,-2.7);}}
  // asili tavalar
  M(S,new THREE.CylinderGeometry(.03,.03,4.2,8),cel,-5,4.5,-2.5).rotation.z=Math.PI/2;for(let i=0;i<5;i++){const x=-6.6+i*.82,r=.24+.06*(i%3);M(S,new THREE.CylinderGeometry(r,r*.82,.18,28),bak,x,3.6-r,-2.55).rotation.x=Math.PI/2;kutu(S,.05,.72,.03,cel,x,3.62,-2.55);}
  // tabak daglari
  const tb=std({color:0xfaf6ee,roughness:.22}),tk=std({color:0x2f7f96,roughness:.3}),r=rng(4),kul=(x,z,n,y0)=>{let X=x,Zz=z;for(let i=0;i<n;i++){X+=(r()-.5)*.05;Zz+=(r()-.5)*.03;const R0=.34+.03*(r()-.5);M(S,new THREE.CylinderGeometry(R0,R0*.6,.055,30),tb,X,y0+i*.058,Zz).rotation.set((r()-.5)*.06,0,(r()-.5)*.08);if(i%5===2)M(S,new THREE.TorusGeometry(R0*.97,.014,8,30),tk,X,y0+i*.058+.03,Zz).rotation.x=Math.PI/2;}};
  for(const[x,z,n]of[[-3.6,-2.3,34],[-2.85,-2.2,22],[-4.4,-2.35,46],[-5.2,-2.3,27],[3.4,-2.3,40],[4.15,-2.25,25],[4.9,-2.3,49],[-.1,-2.5,12]])kul(x,z,n,1.1);for(const[x,z,n]of[[-6.1,-.4,58],[-5.3,-.2,40],[-6.7,.4,70],[6.0,-.3,62],[6.7,.3,48],[5.4,.1,30]])kul(x,z,n,.03);
  // lamba
  for(const x of[-3,3]){M(S,new THREE.CylinderGeometry(.015,.015,1.4,6),ahs,x,5.3,-1);M(S,new THREE.SphereGeometry(.26,20,16),std({color:0xffd98a,emissive:0xffb84a,emissiveIntensity:2}),x,4.5,-1);const l=new THREE.PointLight(0xffb45a,16,9,1.6);l.position.set(x,4.2,-.4);S.add(l);}
  return{S,K:kam()};
}
