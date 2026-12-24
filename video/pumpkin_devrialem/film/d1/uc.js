import {THREE,cizici} from './ortak.js';
const X={};let R=null,boy='';
window.al=async(ad,a)=>{const [w,h]=a.boy||[1080,1920],alfa=!!a.alfa;if(boy!==w+'x'+h+alfa+ad){R?.dispose();R?.forceContextLoss?.();R=cizici(w,h,alfa);boy=w+'x'+h+alfa+ad;delete X[ad];}
  X[ad]||=(await import('./'+ad+'.js')).kur(R);const s=X[ad];if(s.kare){const o=s.kare(R,a);if(o)return{veri:R.domElement.toDataURL(alfa?'image/png':'image/jpeg',.95),ek:o};}
  else{s.su?.(a.t||0,a);R.shadowMap.autoUpdate=!a.gsabit;s.K.aspect=w/h;s.K.fov=a.fov||58;s.K.position.set(...a.pos);s.K.up.set(Math.sin(a.yat||0),Math.cos(a.yat||0),0);s.K.lookAt(...a.bak);s.K.updateProjectionMatrix();R.toneMappingExposure=a.poz||1;R.render(s.S,s.K);}
  return{veri:R.domElement.toDataURL(alfa?'image/png':'image/jpeg',.95)};};
window.yer=(ad,a)=>{const s=X[ad],r=new THREE.Raycaster(),o=[];s.S.updateMatrixWorld(true);const hd=[];s.S.traverseVisible(m=>{if(m.isMesh&&m.geometry.type==='PlaneGeometry'&&m.geometry.attributes.position.count>1500&&m.castShadow)hd.push(m);});for(const[x,z]of a){r.set(new THREE.Vector3(x,5000,z),new THREE.Vector3(0,-1,0));const h=r.intersectObjects(hd,false)[0];o.push(h?+h.point.y.toFixed(3):0);}return o;};
window.__ready=true;
