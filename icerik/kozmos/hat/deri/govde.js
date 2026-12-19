// Kozmos Lab · Deri Atlası — kodla stilize insan gövdesi (manken) + üstündeki noktalar
import * as THREE from 'three';

export function govdeKur(){
  const G=new THREE.Group();
  const ten=new THREE.MeshPhysicalMaterial({color:'#e3a98a',roughness:.52,sheen:.6,sheenColor:new THREE.Color('#ffd2c0'),sheenRoughness:.5,clearcoat:.08});
  const koyu=new THREE.MeshStandardMaterial({color:'#2f3442',roughness:.8});
  const gozM=new THREE.MeshStandardMaterial({color:'#3a2418',roughness:.4});
  const kasM=new THREE.MeshStandardMaterial({color:'#5a3a28',roughness:.9});
  const parca=[];
  const ekle=(geo,m,pos,rot,scl)=>{ const o=new THREE.Mesh(geo,m); if(pos) o.position.set(...pos); if(rot) o.rotation.set(...rot); if(scl) o.scale.set(...scl); G.add(o); if(m===ten) parca.push(o); return o; };
  // kapsül iki nokta arası
  const uzuv=(a,b,r1,r2)=>{ const A=new THREE.Vector3(...a),B=new THREE.Vector3(...b); const L=A.distanceTo(B);
    const pts=[]; const n=24; for(let i=0;i<=n;i++){ const s=i/n; let r=r1+(r2-r1)*s; // uçlarda yuvarlat
      const y=s*L; pts.push(new THREE.Vector2(r,y)); }
    const g=new THREE.LatheGeometry(pts,40); const o=new THREE.Mesh(g,ten);
    o.position.copy(A); o.quaternion.setFromUnitVectors(new THREE.Vector3(0,1,0),B.clone().sub(A).normalize()); G.add(o); parca.push(o);
    ekle(new THREE.SphereGeometry(r1,32,20),ten,a); ekle(new THREE.SphereGeometry(r2,32,20),ten,b); return o; };
  // baş
  ekle(new THREE.SphereGeometry(1,64,48),ten,[0,16.15,0],null,[.82,1.08,.95]);
  ekle(new THREE.SphereGeometry(1,48,32),ten,[0,15.55,.18],null,[.66,.62,.75]); // çene
  // burun
  const burunG=new THREE.SphereGeometry(1,40,28); ekle(burunG,ten,[0,15.98,.86],[-.25,0,0],[.12,.3,.17]);
  ekle(new THREE.SphereGeometry(1,24,16),ten,[0,15.74,.9],null,[.16,.1,.12]);
  // gözler (kapalı badem) ve kaşlar
  for(const s of [-1,1]){ ekle(new THREE.SphereGeometry(1,24,16),new THREE.MeshStandardMaterial({color:'#f4efe9',roughness:.3}),[s*.31,16.27,.83],[0,s*.35,0],[.15,.07,.05]); ekle(new THREE.SphereGeometry(1,24,16),gozM,[s*.30,16.27,.865],null,[.055,.055,.02]); ekle(new THREE.SphereGeometry(1,24,16),ten,[s*.31,16.335,.84],[0,s*.35,0],[.165,.045,.06]);
    ekle(new THREE.SphereGeometry(1,24,16),kasM,[s*.33,16.5,.86],[0,s*.35,s*-.1],[.19,.025,.03]);
    ekle(new THREE.SphereGeometry(1,24,16),ten,[s*.82,16.1,0],null,[.12,.25,.16]); } // kulak
  ekle(new THREE.SphereGeometry(1,24,16),new THREE.MeshStandardMaterial({color:'#b86a62',roughness:.5}),[0,15.5,.83],null,[.2,.05,.08]); // dudak
  // boyun
  uzuv([0,14.4,-.05],[0,15.4,0],.46,.42);
  // gövde (göğüs-bel-kalça)
  { const prof=[[0,8.2],[1.25,8.3],[1.45,8.9],[1.4,9.6],[1.22,10.6],[1.2,11.4],[1.42,12.5],[1.62,13.5],[1.55,14.2],[1.05,14.55],[.45,14.7],[0,14.75]].map(([r,y])=>new THREE.Vector2(r,y));
    const g=new THREE.LatheGeometry(prof,64); const o=new THREE.Mesh(g,ten); o.scale.set(1,1,.62); G.add(o); parca.push(o);
    // şort
    const sp=[[1.27,8.25],[1.47,8.9],[1.42,9.6]].map(([r,y])=>new THREE.Vector2(r+.03,y)); const so=new THREE.Mesh(new THREE.LatheGeometry(sp,64),koyu); so.scale.set(1,1,.64); G.add(so); }
  // omuzlar ve kollar
  for(const s of [-1,1]){ ekle(new THREE.SphereGeometry(.58,32,24),ten,[s*1.72,13.95,0]);
    uzuv([s*1.92,13.8,0],[s*2.35,11.0,.05],.5,.4); uzuv([s*2.35,11.0,.05],[s*2.62,8.5,.25],.4,.3);
    ekle(new THREE.SphereGeometry(1,32,20),ten,[s*2.72,7.85,.32],[0,0,s*.08],[.3,.62,.16]); // el
    // bacaklar
    uzuv([s*.72,8.7,0],[s*.85,4.8,.05],.74,.5); uzuv([s*.85,4.8,.05],[s*.88,1.0,-.05],.5,.33);
    ekle(new THREE.SphereGeometry(1,32,20),ten,[s*.9,.32,.35],null,[.34,.22,.8]);
    const sb=new THREE.Mesh(new THREE.LatheGeometry([[.76,8.05],[.8,7.3]].map(([r,y])=>new THREE.Vector2(r,y)),40),koyu); sb.position.set(s*.74,0,0); G.add(sb); }
  // zemin gölgesi
  const gol=new THREE.Mesh(new THREE.CircleGeometry(3.2,48),new THREE.MeshBasicMaterial({color:'#000',transparent:true,opacity:.25})); gol.rotation.x=-Math.PI/2; gol.position.y=.02; G.add(gol);

  // ---- noktalar: dışarıdan gövdeye ışın atıp yüzeye yerleştir
  const ray=new THREE.Raycaster(); const NOK=[];
  G.updateMatrixWorld(true);
  function yerlestir(o,d,renk,r,tip,kabarik=0){
    ray.set(new THREE.Vector3(...o),new THREE.Vector3(...d).normalize()); const hit=ray.intersectObjects(parca,false)[0]; if(!hit) return null;
    const n=hit.face.normal.clone().transformDirection(hit.object.matrixWorld).normalize();
    const geo=kabarik? new THREE.SphereGeometry(r,20,12): new THREE.CircleGeometry(r,24);
    const m=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({color:renk,roughness:tip==='kirmizi'?.25:.6}));
    m.position.copy(hit.point).addScaledVector(n,kabarik?r*.15:.006); m.lookAt(hit.point.clone().add(n));
    if(kabarik) m.scale.set(1,1,kabarik);
    G.add(m); const k={tip,m,p:hit.point.clone(),n}; NOK.push(k); return k; }
  const F=[0,0,-1], B=[0,0,1];
  // siyah noktalar: burun
  for(const [x,y] of [[-.07,15.95],[.08,15.9],[-.12,15.78],[.13,15.76],[0,16.05],[-.04,15.84],[.05,16.12],[-.09,16.18]]) yerlestir([x,y,5],F,'#1d120d',.022,'siyah');
  // beyaz noktalar: alın ve çene
  for(const [x,y] of [[-.3,16.75],[.2,16.85],[.45,16.68],[-.05,16.95],[.1,15.3],[-.15,15.25]]) yerlestir([x,y,5],F,'#fff3e2',.035,'beyaz',.6);
  // milia: göz çevresi
  for(const [x,y] of [[-.45,16.17],[-.22,16.16],[.25,16.15],[.48,16.2],[-.52,16.32],[.55,16.35]]) yerlestir([x,y,5],F,'#ffffff',.025,'milia',.7);
  // benler: kol ve omuz, sırt
  for(const [o,d,r] of [[[-6,12.6,.3],[1,0,0],.07],[[-6,10.3,.2],[1,0,0],.05],[[6,12.1,0],[-1,0,0],.06],[[-1.85,13.2,5],F,.06],[[.6,12.4,-5],B,.08],[[-.4,11.2,-5],B,.06],[[.9,13.5,-5],B,.05]]) yerlestir(o,d,'#4a2616',r,'ben',.35);
  // et beni: boyun ve koltuk altı
  for(const [x,y,z] of [[-.3,14.9,5],[.25,14.75,5],[.38,15.05,5]]) yerlestir([x,y,z],F,'#d39577',.05,'et',1.2);
  for(const y of [13.0,12.7]) yerlestir([-6,y,.1],[1,0,0],'#d39577',.05,'et',1.2);
  // güneş lekesi: el üstü
  for(const [x,y,r] of [[-2.78,7.95,.06],[-2.66,7.7,.05],[-2.82,7.6,.04],[2.75,7.9,.055],[2.65,7.65,.045]]) yerlestir([x,y,5],F,'#8a5534',r,'leke');
  // kırmızı ben: göğüs ve sırt
  for(const [x,y,z,d] of [[-.6,13.0,5,F],[.4,12.6,5,F],[.1,13.4,5,F],[-.3,12.2,5,F],[.7,12.9,5,F],[-.5,12.9,-5,B],[.3,11.7,-5,B]]) yerlestir([x,y,z],d,'#d3192e',.045,'kirmizi',.7);
  return {G,NOK};
}
