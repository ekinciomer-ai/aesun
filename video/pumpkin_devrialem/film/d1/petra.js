import {THREE,hs,rng,sahne,M,kutu,std,puruz,arazi,ince,nz,G1,G2,ss,kemerS,levha,kam,doku,N} from './kit.js';
export function kur(R){
  const {S}=sahne({alt:[250,220,184],orta:[150,192,228],ust:[54,112,190],gunes:[-.45,.75,.62],guc:4,sis:[0xe2a98a,120,520],golge:42,hedef:[0,16,-6],cevre:.72});
  const katman=(rep,c=1)=>{const m=std({map:doku(512,(x,y)=>{const w=y+26*N(G1,x,y>>1)+9*N(G2,x*2,y),s=.5+.5*Math.sin(w*.16),t=.5+.5*Math.sin(w*.052+1),k=(.8+.36*N(G2,x*2,y*2))*c;const A=[222,144,112],B=[238,176,140],C=[178,88,74];return A.map((a,i)=>Math.min(255,(a*(1-s)+B[i]*s)*(1-.28*t)*k+C[i]*.28*t*k));},{rep}),bumpMap:doku(512,(x,y)=>{const v=110*N(G2,x*2,y*2)+90*(.5+.5*Math.sin((y+26*N(G1,x,y>>1))*.16));return[v,v,v];},{rep,srgb:false}),bumpScale:4,roughness:.95});return m;};
  const kay=katman([2,2]),oy=puruz([246,186,152],{b:1.4,k:.34});oy.userData.olcek=26;const ko=std({color:0x3a1c18,roughness:1});
  arazi(S,120,120,120,120,0,30,(x,z)=>.25*nz(G1,x*3,z*3)-.15,(x,z)=>{const k=.85+.3*nz(G2,x*6,z*6);return[230*k,172*k,128*k];},{doku:ince([24,24],.3,2)});
  // kanyon duvarlari (yer degistirmeli)
  const duvar=(w,h,x,y,z,ry,sd,oyuk)=>{const g=new THREE.PlaneGeometry(w,h,220,160),q=g.attributes.position;for(let i=0;i<q.count;i++){const X=q.getX(i),Y=q.getY(i);let d=9*(nz(G1,X*.8+sd*40+60,Y*.35+60)-.5)+4*(nz(G1,X*2.2+sd*17+60,Y*.9+60)-.5)+1.2*(nz(G2,X*5+90,Y*3+90)-.5);if(oyuk){const e=Math.max(Math.abs(X)-15.5,Y-(-h/2+45));d=d*ss(0,7,e)-(e<0?0:0)+2.2*ss(0,6,e);if(e<0)d=-3.4;}q.setZ(i,d);}g.computeVertexNormals();const o=M(S,g,kay,x,y,z);o.rotation.y=ry;};
  duvar(110,96,0,46,-14,0,1,1);duvar(90,96,-36,46,24,Math.PI/2-.16,2);duvar(90,96,36,46,24,-Math.PI/2+.16,3);
  const F=new THREE.Group();F.position.set(0,0,-14);S.add(F);const B=(w,h,d,x,y,z)=>kutu(F,w,h,d,oy,x,y,z);
  const sut=(x,y,z,r,h)=>{M(F,new THREE.CylinderGeometry(r*.86,r,h,28),oy,x,y+h/2,z);B(r*2.7,.5,r*2.7,x,y-.1,z);M(F,new THREE.CylinderGeometry(r*1.5,r*.9,1.15,16),oy,x,y+h+.3,z);B(r*3,.36,r*3,x,y+h+.85,z);for(let i=0;i<8;i++){const a=i/8*6.28,o=M(F,new THREE.SphereGeometry(.3,8,6),oy,x+Math.cos(a)*r*1.15,y+h+.35,z+Math.sin(a)*r*1.15);o.scale.y=1.6;}};
  B(31,45,2,0,0,-4.6);B(29,1.2,6,0,0,-1.6);
  for(const x of[-12.4,-7.6,-2.9,2.9,7.6,12.4])sut(x,1.2,Math.abs(x)>10?-2.9:-.4,1.05,14);
  B(28,2,3,0,17.2,-2.6);B(19,2,4.2,0,17.2,-1.4);B(28.6,.6,3.4,0,19.2,-2.6);B(19.8,.6,4.8,0,19.2,-1.4);
  const al=(w,h,d,x,y,z)=>{const s=new THREE.Shape();s.moveTo(-w/2,0);s.lineTo(w/2,0);s.lineTo(0,h);s.closePath();M(F,levha(s,d),oy,x,y,z);const u=new THREE.Shape();u.moveTo(-w/2-.4,0);u.lineTo(-w/2-.4,.4);u.lineTo(0,h+.6);u.lineTo(w/2+.4,.4);u.lineTo(w/2+.4,0);u.lineTo(0,h);u.closePath();M(F,levha(u,d+.7),oy,x,y,z);};
  al(18.6,3.6,3.4,0,19.8,-2.9);
  // ust kat: yan kirik alinliklar + yuvarlak tholos
  for(const s of[1,-1]){B(8,1.2,4.4,s*9.8,23,-2.6);for(const x of[6.6,12.9])sut(s*x,24.2,-1.5,.78,9);B(8,8,1,s*9.8,24.4,-3.9);B(8.4,1.6,4.6,s*9.8,34.8,-2.4);const p=new THREE.Shape();p.moveTo(0,0);p.lineTo(-s*8.4,0);p.lineTo(0,0);p.lineTo(s*0,0);const q=new THREE.Shape();q.moveTo(s*14,0);q.lineTo(s*5.6,0);q.lineTo(s*5.6,3.8);q.closePath();M(F,levha(q,4),oy,0,36.4,-4.3);M(F,levha(kemerS(2.6,5.4),.3),std({color:0xb8705a,roughness:1}),s*9.8,25,-3.5);}
  M(F,new THREE.CylinderGeometry(3.2,3.2,9.6,40),oy,0,29,-2.6);for(let i=0;i<7;i++){const a=(i/6-.5)*2.7;sut(Math.sin(a)*4,24.2,-2.6+Math.cos(a)*4,.62,9);}B(9.4,1.2,7,0,23,-2.6);M(F,new THREE.CylinderGeometry(5,5,1.7,48),oy,0,35.6,-2.6);const cat=M(F,new THREE.ConeGeometry(5.2,3.6,48),oy,0,38.2,-2.6);M(F,new THREE.CylinderGeometry(.9,.6,1,20),oy,0,40.3,-2.6);const urn=M(F,new THREE.SphereGeometry(1.35,28,20),oy,0,41.9,-2.6);urn.scale.y=1.15;M(F,new THREE.CylinderGeometry(.3,.6,.9,14),oy,0,43.7,-2.6);
  // kapi
  B(5.6,9.6,.6,0,1.2,-3.5);kutu(F,4,8.4,.3,ko,0,1.2,-3.3);for(const s of[1,-1]){kutu(F,2.6,6,.3,std({color:0x8a4a3c,roughness:1}),s*10,2.4,-3.5);}for(let i=0;i<4;i++)B(8+i*1.6,.32,1+i*.9,0,.9-i*.3,2+i*.5);
  const r=rng(5),tl=new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1,1),kay,120),m=new THREE.Matrix4();for(let i=0;i<120;i++){const s=r()<.5?-1:1,z=-8+r()*52,x=s*(13+r()*12),k=.2+r()*r()*1.8;m.compose(new THREE.Vector3(x,.1,z),new THREE.Quaternion().setFromEuler(new THREE.Euler(r()*3,r()*3,0)),new THREE.Vector3(k,k*.75,k));tl.setMatrixAt(i,m);}tl.castShadow=tl.receiveShadow=true;S.add(tl);
  return{S,K:kam()};
}
