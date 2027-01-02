/* Kozmos Lab · Merak — sahne kütüphanesi. Her sahne: S.ad = () => ({sc, c, bl:[güç,yarıçap,eşik], exp, kur(o)})
   o: {t, u (blok 0-1), bt, dur, pi (bloktaki parça), pu (parça 0-1), pt, pd, p (parça ayarı), pp, pb, ev (parçadaki ekran olay zamanları)}
   Yeni sahne eklerken: kur() yalnız o'ya bakarak kareyi çizer (geri dönülebilir, kare kare kayıt). */
const S={};
(function(){
const {halka,dyazi,L,V3,cl,sm,lerp,eio,eo,eob,rnd,std,emi,bas,cam,orb,spr,pts,isik,uzay,yazi,cizgi,serit,olcu,gunes,dunya,jupiter,telefon,ekranTex,panel,izgara}=M;
const PI=Math.PI;

/* ---------- GÜNEŞ: açılış (söner) / kapanış (tutulma halkası) ---------- */
S.gunes=()=>{const sc=new THREE.Scene();const c=cam(46);const U=uzay(sc);const g=gunes(3);sc.add(g);
  const hl=halka(3);sc.add(hl);const sok=spr("#ffd9a0",4,0);sc.add(sok);
  const kv=new THREE.Mesh(new THREE.TorusGeometry(1,.012,8,160),bas("#6FE3FF",{transparent:true,opacity:0}));sc.add(kv);
  return{sc,c,bl:[.75,.55,.82],exp:.8,kur(o){const p=o.p,mod=p.mod||"son";
    if(mod==="son"){const an=p.an!==undefined?p.an:.62;const ts=o.pd*an;const k=1-sm(ts,ts+.6,o.pt);g.ayar(o.t,k);hl.ayar(o.t,0);
      const d=o.pt-ts;sok.material.opacity=d>0?Math.max(0,1-d/.45)*1.0:0;sok.scale.setScalar(5+Math.max(0,d)*26);
      kv.material.opacity=d>0?Math.max(0,1-d/1.4)*.9:0;kv.scale.setScalar(3.1+Math.max(0,d)*14);
      U.m.uniforms.k.value=lerp(.55,1.2,1-k);
      orb(c,V3(0,2.6,0),lerp(M.T.acik?24:17,M.T.acik?19:13,eio(o.pu)),lerp(1.35,1.6,o.pu),lerp(.06,.02,o.pu));kv.lookAt(c.position);hl.lookAt(c.position)}
    else{g.ayar(o.t,0);hl.ayar(o.t,sm(0,.25,o.pu));sok.material.opacity=0;kv.material.opacity=0;U.m.uniforms.k.value=1.2;
      orb(c,V3(0,M.T.acik?-1.2:2.6,0),lerp(M.T.acik?26:19,M.T.acik?22:16,eio(o.pu)),1.57,lerp(.02,.06,o.pu));hl.lookAt(c.position)}}}};

/* ---------- IŞIK YOLU: Güneş → Dünya (hız, mesafe, süre, son ışık) ---------- */
S.isik=()=>{const sc=new THREE.Scene();const c=cam(50);const U=uzay(sc);const SY=7.5,EY=-7.5;
  const g=gunes(1.9);g.position.y=SY;sc.add(g);const e=dunya(.75);e.position.y=EY;sc.add(e);
  const dl=new THREE.DirectionalLight(L("#fff3e0"),2.2);dl.position.set(0,SY,1);dl.target=e;sc.add(dl,dl.target);sc.add(new THREE.AmbientLight(L("#1a2440"),.25));
  const yol=cizgi([V3(0,SY-2.1,0),V3(0,EY+.95,0)],"#6FE3FF",.55,.25);sc.add(yol);
  const olc=olcu(V3(1.9,SY,0),V3(1.9,EY,0),"149,6 MİLYON KM","#F2C46B",{boy:.55,yer:V3(-.25,0,0),cent:.3});olc.children[3].center.set(1,.5);sc.add(olc);
  const ft=spr("#e9fbff",1.3,0);sc.add(ft);const iz=[];for(let i=0;i<14;i++){const s=spr("#6FE3FF",1-i*.05,0);sc.add(s);iz.push(s)}
  const sa=dyazi({boy:.75,renk:"#F2C46B",sol:true,gen:6});sc.add(sa);
  const N=900,ps=pts(N,.07);sc.add(ps);const P=ps.geometry.attributes.position.array,C=ps.geometry.attributes.color.array;const D=[];for(let i=0;i<N;i++){const u=rnd()*2-1,a=rnd()*6.283,s=Math.sqrt(1-u*u);D.push([Math.cos(a)*s,u,Math.sin(a)*s,rnd()])}
  const kab=new THREE.Mesh(new THREE.SphereGeometry(1,64,48),new THREE.ShaderMaterial({transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,uniforms:{k:{value:0}},
    vertexShader:"varying vec3 vN,vV;void main(){vN=normalize(normalMatrix*normal);vec4 mv=modelViewMatrix*vec4(position,1.);vV=normalize(-mv.xyz);gl_Position=projectionMatrix*mv;}",
    fragmentShader:"uniform float k;varying vec3 vN,vV;void main(){float f=pow(1.-abs(dot(vN,vV)),3.);gl_FragColor=vec4(vec3(1.,.85,.55)*f*2.2*k,f*k);}"}));kab.position.y=SY;sc.add(kab);
  return{sc,c,bl:[1.0,.55,.6],kur(o){const mod=o.p.mod||"hiz";const t=o.t;e.ayar(t,{rot:2.2});
    let foton=-1,k=1,kabR=0;
    if(mod==="hiz"){foton=eio(sm(.25,1,o.pu))*.18;
      for(let i=0;i<N;i++){const[x,y,z,ph]=D[i];const r=2+((t*1.6+ph*12)%12);P.set([x*r,SY+y*r,z*r],i*3);const f=(1-(r-2)/12)*.8;C.set([f,f*.9,f*.7],i*3)}ps.visible=true;
      orb(c,V3(0,SY-1.5,0),lerp(9,11,o.pu),1.1+o.pu*.3,.05);olc.ilerle(0)}
    else if(mod==="mesafe"){ps.visible=false;foton=.18;olc.ilerle(sm(.05,.75,o.pu));orb(c,V3(0,0.6,0),lerp(17,24,eio(sm(0,.6,o.pu))),1.45,.06)}
    else if(mod==="sure"){ps.visible=false;olc.ilerle(1);foton=lerp(.18,1,eio(sm(.05,.92,o.pu)));const fy=lerp(SY-2.1,EY+.95,foton);
      orb(c,V3(0,fy-2.6,0),lerp(11,13,o.pu),1.25,.08)}
    else{// son: güneş söndü, son ışık kabuğu hâlâ yolda
      ps.visible=false;olc.ilerle(1);k=1-sm(0,.12,o.pu);kabR=lerp(2.2,(SY-EY)+1.5,sm(.08,.9,o.pu));orb(c,V3(0,.6,0),lerp(24,22,o.pu),1.45+o.pu*.1,.06)}
    g.ayar(t,k);kab.scale.setScalar(Math.max(.01,kabR));kab.material.uniforms.k.value=kabR>0?.9:0;
    const gecti=kabR>(SY-EY)-.7;dl.intensity=mod==="son"?(gecti?lerp(2.2,0,sm(0,.06,o.pu-.88)):2.2):2.2;
    if(foton>=0&&mod!=="son"){const fy=lerp(SY-2.1,EY+.95,foton);ft.position.set(0,fy,0);ft.material.opacity=1;ft.scale.setScalar(1.1+Math.sin(t*20)*.15);
      iz.forEach((s,i)=>{s.position.set(0,fy+i*.12,0);s.material.opacity=(1-i/14)*.7});
      sa.visible=mod==="sure";const sn=Math.round(499*sm(.18,1,foton));sa.set(String(Math.floor(sn/60)).padStart(2,"0")+":"+String(sn%60).padStart(2,"0"));sa.position.set(.6,fy,0)}
    else{ft.material.opacity=0;iz.forEach(s=>s.material.opacity=0);sa.visible=false}
    yol.material.opacity=mod==="son"?.25:.55}}};

/* ---------- YÖRÜNGE: kütleçekim ışık hızında, sonra Dünya teğetten fırlar ---------- */
S.yorunge=()=>{const sc=new THREE.Scene();const c=cam(50);uzay(sc);const R=7;
  const g=gunes(1.4);sc.add(g);const e=dunya(.55);sc.add(e);sc.add(new THREE.AmbientLight(L("#3a4a70"),.6));const dl=new THREE.PointLight(L("#9fc4ff"),.8,0,0);dl.position.set(0,6,8);sc.add(dl);
  const yr=[];for(let i=0;i<=200;i++){const a=i/200*6.283;yr.push(V3(Math.cos(a)*R,0,Math.sin(a)*R))}const yol=cizgi(yr,"#6FE3FF",.35,.18);sc.add(yol);
  const iz=izgara(sc,40,40,"#6FE3FF",.07);iz.position.y=-.6;
  const dal=new THREE.Mesh(new THREE.TorusGeometry(1,.035,8,200),bas("#9fe9ff",{transparent:true,opacity:0,blending:THREE.AdditiveBlending}));dal.rotation.x=PI/2;sc.add(dal);
  const dal2=new THREE.Mesh(new THREE.RingGeometry(.97,1,200),bas("#6FE3FF",{transparent:true,opacity:0,side:THREE.DoubleSide,blending:THREE.AdditiveBlending}));dal2.rotation.x=-PI/2;sc.add(dal2);
  const ok=new THREE.Group();const okc=serit(V3(0,0,0),V3(1,0,0),.035,emi("#F2C46B",2.5));const okb=new THREE.Mesh(new THREE.ConeGeometry(.14,.4,16),emi("#F2C46B",2.5));okb.rotation.z=-PI/2;okb.position.x=1.1;ok.add(okc,okb);sc.add(ok);
  const hiz=new THREE.Object3D();hiz.material={opacity:0};
  const izN=60,izp=pts(izN,.18);sc.add(izp);
  const w=.32,a0=-.4;
  return{sc,c,bl:[.9,.5,.62],kur(o){const t=o.t;g.ayar(t,0);e.ayar(t,{rot:1});
    const p0=o.pb[1]!==undefined?o.pb[1]:o.dur; // kaçış başlangıcı (blok zamanı)
    const ang=a0+w*Math.min(o.bt,p0);const P0=V3(Math.cos(ang)*R,0,Math.sin(ang)*R);const T=V3(-Math.sin(ang),0,Math.cos(ang));
    let pos=P0.clone();if(o.bt>p0)pos.addScaledVector(T,(o.bt-p0)*w*R);e.position.copy(pos);
    // kütleçekim dalgası: ilk parça boyunca merkezden Dünya'ya ulaşır
    const dk=o.pi===0?sm(.05,.95,o.pu):1;const dr=Math.max(.01,dk*R);dal.scale.setScalar(dr);dal2.scale.setScalar(dr);
    dal.material.opacity=o.pi===0?.95*(1-sm(.93,1,o.pu)):0;dal2.material.opacity=o.pi===0?.25:0;
    const kac=o.bt>p0;ok.visible=hiz.visible=kac||o.pi===1;ok.position.copy(pos).addScaledVector(V3(0,1,0),.0);ok.rotation.y=-Math.atan2(T.z,T.x);const ol=eo(cl((o.bt-p0)/.6))*1.6;ok.scale.set(Math.max(.01,ol),1,1);
    hiz.position.copy(pos).add(V3(0,1.05,0));hiz.material.opacity=sm(.2,.6,o.bt-p0);
    const IP=izp.geometry.attributes.position.array,IC=izp.geometry.attributes.color.array;for(let i=0;i<izN;i++){const tb=o.bt-i*.12;let q;const aa=a0+w*Math.min(tb,p0);q=V3(Math.cos(aa)*R,0,Math.sin(aa)*R);if(tb>p0)q.addScaledVector(T,(tb-p0)*w*R);IP.set([q.x,q.y,q.z],i*3);const f=(1-i/izN)*.6*(tb>0?1:0);IC.set([f*.5,f*.9,f],i*3)}
    izp.geometry.attributes.position.needsUpdate=izp.geometry.attributes.color.needsUpdate=true;
    const hedef=o.pi===0?V3(0,0,1.2):pos.clone().multiplyScalar(.85);const d=o.pi===0?lerp(21,19,o.pu):lerp(15,17,o.pu);orb(c,hedef,d,1.35+o.bt*.02,lerp(1.0,.85,o.u))}}};

/* ---------- JÜPİTER: son ışığı en geç bırakan (dikey yerleşim: Jüpiter üstte, Güneş ortada, Dünya altta) ---------- */
S.jupiter=()=>{const sc=new THREE.Scene();const c=cam(50);uzay(sc);const g=gunes(1.0);g.position.set(-1.2,0,0);sc.add(g);
  const SJ=V3(1.4,4.6,-3),SE=V3(-.6,-3.4,2.5);const e=dunya(.5);e.position.copy(SE);sc.add(e);const j=jupiter(1.5);j.position.copy(SJ);sc.add(j);
  sc.add(new THREE.AmbientLight(L("#2a3550"),.3));const dl=new THREE.DirectionalLight(L("#fff1d6"),2.6);dl.position.copy(g.position);dl.target=j;sc.add(dl,dl.target);
  const G=g.position;const y1=cizgi([G.clone().lerp(SJ,.12),G.clone().lerp(SJ,.84)],"#F2C46B",.85,.2),y2=cizgi([SJ.clone().lerp(SE,.15),SE.clone().lerp(SJ,.07)],"#6FE3FF",.9,.2);sc.add(y1,y2);
  const f=spr("#ffffff",.7,0);sc.add(f);const fj=spr("#ffe7b0",5.5,0);fj.position.copy(SJ);sc.add(fj);
  const l1=yazi("43 DK",{boy:.62,renk:"#F2C46B"});l1.position.copy(G.clone().lerp(SJ,.5)).add(V3(-1.1,0,0));sc.add(l1);
  const l2=yazi("33+ DK",{boy:.62,renk:"#6FE3FF"});l2.position.copy(SJ.clone().lerp(SE,.55)).add(V3(1.35,0,0));sc.add(l2);
  const ej=yazi("JÜPİTER",{boy:.5});ej.position.copy(SJ).add(V3(0,2.1,0));sc.add(ej);const ed=yazi("DÜNYA",{boy:.42});ed.position.copy(SE).add(V3(0,-1.0,0));sc.add(ed);
  return{sc,c,bl:[.9,.55,.65],kur(o){const t=o.t;g.ayar(t,0);e.ayar(t,{rot:3,atm:.5});j.ayar(t,.05);
    const a=sm(.05,.42,o.pu),b=sm(.42,.82,o.pu);y1.ilerle(a);y2.ilerle(b);l1.material.opacity=sm(.25,.4,o.pu);l2.material.opacity=sm(.65,.8,o.pu);
    const fp=o.pu<.42?G.clone().lerp(SJ,a):SJ.clone().lerp(SE,b);f.position.copy(fp);f.material.opacity=o.pu<.84?1:0;f.scale.setScalar(.6+Math.sin(t*18)*.1);
    fj.material.opacity=.3+.08*Math.sin(t*2);
    orb(c,V3(0,.9,0),lerp(21,18.5,eio(o.pu)),lerp(1.38,1.62,o.pu),lerp(.16,.08,o.pu))}}};

/* ---------- DONMA: Dünya buz tutar ---------- */
S.donma=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const e=dunya(1.7);sc.add(e);
  const dl=new THREE.DirectionalLight(L("#bcd4ff"),.9);dl.position.set(-5,3,4);sc.add(dl);sc.add(new THREE.AmbientLight(L("#1a2a48"),.45));
  const N=420,ps=pts(N,.05);sc.add(ps);const P=ps.geometry.attributes.position.array,C=ps.geometry.attributes.color.array;const D=[];for(let i=0;i<N;i++){const u=rnd()*2-1,a=rnd()*6.283,s=Math.sqrt(1-u*u);D.push([Math.cos(a)*s,u,Math.sin(a)*s,rnd()])}
  return{sc,c,bl:[.7,.5,.72],exp:.78,kur(o){const k=sm(.05,.9,o.pu);e.ayar(o.t,{rot:1.3,buz:k*.8,atm:1-k*.75});dl.intensity=lerp(1.1,.55,k);dl.color=L("#ffffff").lerp(L("#9cc0ff"),k);
    for(let i=0;i<N;i++){const[x,y,z,ph]=D[i];const r=1.74;const tw=Math.max(0,Math.sin(o.t*3+ph*30))*k;P.set([x*r,y*r,z*r],i*3);C.set([tw*.6,tw*.85,tw],i*3)}ps.rotation.y=o.t*.08+1.3;ps.geometry.attributes.position.needsUpdate=ps.geometry.attributes.color.needsUpdate=true;
    orb(c,V3(0,.9,0),lerp(9.2,8.2,eio(o.pu)),1.5+o.pu*.25,lerp(.2,.1,o.pu))}}};

/* ================= ENERJİ SAHNELERİ (panel, gün, enerji, telefon, ızgara, santral) ================= */
function studyo(sc,ust="#0b1a33",alt="#02040a"){const m=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{u:{value:L(ust)},a:{value:L(alt)}},
  vertexShader:"varying vec3 v;void main(){v=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
  fragmentShader:"uniform vec3 u,a;varying vec3 v;void main(){float h=clamp(v.y*.5+.5,0.,1.);gl_FragColor=vec4(mix(a,u,pow(h,1.6)),1.);}"});sc.add(new THREE.Mesh(new THREE.SphereGeometry(600,32,16),m));
  const A=M.T.acik;const z=new THREE.Mesh(new THREE.CircleGeometry(60,64),A?new THREE.MeshLambertMaterial({color:L("#efeee9")}):std("#070b14",.5,.6,{envMapIntensity:.25}));z.rotation.x=-PI/2;sc.add(z);z.userData.kabuk=1;const g=izgara(sc,60,60,A?"#9aa3b5":"#6FE3FF",A?.35:.09);g.position.y=.002;if(!A)sc.fog=new THREE.FogExp2(L(alt),.035);return m}
const POZ={soru:{p:[0,1.7,0],r:[.25,0,.0],cam:[8.4,1.55,.14,2.75]},olcu:{p:[0,1.75,0],r:[0,0,0],cam:[9.6,1.57,.04,1.05]},isin:{p:[0,1.3,0],r:[-.75,0,0],cam:[7.4,1.2,.3,.55]},sonuc:{p:[0,1.7,0],r:[.25,0,0],cam:[8.4,1.55,.14,.9]}};
S.panel=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.4,"#6FE3FF",1.6);const pn=panel();sc.add(pn);
  const tel=[];for(let i=0;i<10;i++){const t=telefon();t.scale.setScalar(.42);sc.add(t);t.ekran.ciz(.15+.08*i,"");tel.push(t)}
  const w=yazi("1,13 m",{boy:.32,renk:"#F2C46B"}),hh=yazi("2,28 m",{boy:.32,renk:"#F2C46B"});
  const oW=olcu(V3(-.565,-1.3,0),V3(.565,-1.3,0),"",{},{}),oH=olcu(V3(.8,-1.14,0),V3(.8,1.14,0),"","#F2C46B",{});pn.add(oW,oH,w,hh);w.position.set(0,-1.52,0);hh.position.set(1.12,0,0);
  [oW,oH].forEach(o=>o.children[3].visible=false);
  const sun=spr("#ffe2a8",6,0);sun.position.set(-6,8,4);sc.add(sun);const sun2=spr("#ffffff",1.6,0);sun2.position.copy(sun.position);sc.add(sun2);
  const NI=700,ip=pts(NI,.07);sc.add(ip);const IP=ip.geometry.attributes.position.array,IC=ip.geometry.attributes.color.array;const ID=[];for(let i=0;i<NI;i++)ID.push([rnd(),rnd(),rnd(),rnd()<.21]);
  const kab=cizgi([V3(0,.95,-.06),V3(0,.6,-.4),V3(.2,-.4,-.7),V3(.6,-1.3,-.6)].map(v=>v),"#6FE3FF",.0);
  let onceki=null;
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod0=o.p.mod||"soru",mod=o.p.son?"sonuc":mod0;const P=POZ[mod];const pm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Q=POZ[pm];const k=o.pi>0?eio(cl(o.pt/.9)):1;
    const lp=(a,b)=>a.map((x,i)=>lerp(x,b[i],k));const pp=lp(Q.p,P.p),pr=lp(Q.r,P.r),pc=lp(Q.cam,P.cam);
    pn.position.set(pp[0],pp[1]+Math.sin(t*1.2)*.03,pp[2]);pn.rotation.set(pr[0],pr[1]+(mod==="soru"?Math.sin(t*.5)*.5:0),pr[2]);
    // telefon halkası
    const ts=(mod==="soru"||mod==="sonuc")?1:1-k;tel.forEach((ph,i)=>{const a=i/10*6.283+t*.35;ph.position.set(Math.cos(a)*2.3,1.7+Math.sin(a*2+t)*.35,Math.sin(a)*2.3);ph.rotation.set(0,-a+PI/2,Math.sin(t+i)*.15);ph.visible=ts>.02;ph.scale.setScalar(.42*ts)});
    // ölçüler
    const ok=mod==="olcu"?sm(.15,.7,o.pu):mod==="isin"?1-k:0;oW.ilerle(ok);oH.ilerle(ok);w.material.opacity=hh.material.opacity=sm(.6,1,ok);
    // ışınlar
    const ik=mod==="isin"?k:0;sun.material.opacity=.9*ik;sun2.material.opacity=ik;ip.visible=ik>0;
    if(ik>0){const n=V3(0,0,1).applyEuler(pn.rotation);const up=V3(0,1,0).applyEuler(pn.rotation),rt=V3(1,0,0).applyEuler(pn.rotation);
      for(let i=0;i<NI;i++){const[a,b,ph,el]=ID[i];const q=(t*.55+ph)%1;const hit=pn.position.clone().addScaledVector(rt,(a-.5)*1.0).addScaledVector(up,(b-.5)*2.1);let x;
        if(q<.5){x=sun.position.clone().lerp(hit,q/.5);const f=.9*ik;IC.set([f,f*.85,f*.55],i*3)}
        else{const r=(q-.5)/.5;if(el){x=hit.clone().lerp(pn.position.clone().addScaledVector(up,.95).addScaledVector(n,-.08),r);x.addScaledVector(n,-.05);IC.set([.25*ik,.9*ik,1.2*ik],i*3)}
          else{x=hit.clone().addScaledVector(n,r*1.6).add(V3((a-.5)*r,r*1.2,0));const f=(1-r)*ik;IC.set([1.1*f,.42*f,.12*f],i*3)}}
        IP.set([x.x,x.y,x.z],i*3)}ip.geometry.attributes.position.needsUpdate=ip.geometry.attributes.color.needsUpdate=true}
    orb(c,V3(0,pc[3],0),pc[0],pc[1]+(mod==="soru"?Math.sin(t*.2)*.15:0),pc[2])}}};

/* gün boyu güneş: 1 m²'ye düşen enerji */
S.gun=()=>{const sc=new THREE.Scene();const c=cam(46);const gk=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{h:{value:0}},
   vertexShader:"varying vec3 v;void main(){v=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
   fragmentShader:"uniform float h;varying vec3 v;void main(){float y=clamp(v.y,0.,1.);vec3 gece=vec3(.01,.02,.06),gun=mix(vec3(.30,.55,.95),vec3(.05,.18,.48),pow(y,.6)),saf=mix(vec3(1.,.48,.18),vec3(.12,.12,.35),pow(y,.5));float d=smoothstep(0.,.35,h);vec3 c=mix(saf,gun,d);c=mix(gece,c,smoothstep(-.1,.08,h));gl_FragColor=vec4(c*.75,1.);}"});
  sc.add(new THREE.Mesh(new THREE.SphereGeometry(500,32,16),gk));const z=new THREE.Mesh(new THREE.CircleGeometry(40,64),std("#24301f",0,.95,{envMapIntensity:.1}));z.rotation.x=-PI/2;sc.add(z);
  const ic=new THREE.Mesh(new THREE.BoxGeometry(1,.04,1),std("#0f1830",.3,.35));ic.position.y=.02;sc.add(ic);const cv=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1,.06,1)),new THREE.LineBasicMaterial({color:L("#6FE3FF")}));cv.position.y=.03;sc.add(cv);
  const m2=yazi("1 m²",{boy:.32,renk:"#6FE3FF"});m2.position.set(0,.35,.8);sc.add(m2);
  const sun=spr("#fff0c8",4,1);sc.add(sun);const sc2=spr("#ffffff",.9,1);sc.add(sc2);const dl=new THREE.DirectionalLight(L("#fff1dc"),2);sc.add(dl);sc.add(new THREE.AmbientLight(L("#304060"),.35));
  const bar=new THREE.Mesh(new THREE.CylinderGeometry(.22,.22,1,40),emi("#F2C46B",1.6));sc.add(bar);const cam_=new THREE.Mesh(new THREE.CylinderGeometry(.26,.26,2.6,40,1,true),new THREE.MeshPhysicalMaterial({color:L("#cfe9ff"),roughness:.1,transmission:.9,transparent:true,opacity:.35,envMap:M.ENV,side:THREE.DoubleSide}));cam_.position.set(1.4,1.3,0);sc.add(cam_);
  const sa=M.dyazi({boy:.36,renk:"#F3F5FA",gen:6});sa.position.set(-1.25,1.6,0);sc.add(sa);
  const yay=[];for(let i=0;i<=80;i++){const a=i/80*PI;yay.push(V3(-Math.cos(a)*5.5,Math.sin(a)*4.2,-2.5))}const yc=cizgi(yay,"#F2C46B",.35,.12);sc.add(yc);
  const ray=[];for(let i=0;i<14;i++){const l=cizgi([V3(0,0,0),V3(0,0,0)],"#ffe3a0",.0);sc.add(l);ray.push(l)}
  return{sc,c,bl:[.8,.5,.8],exp:.85,kur(o){const d=sm(.04,.96,o.pu);const a=d*PI;const sp=V3(-Math.cos(a)*5.5,Math.sin(a)*4.2,-2.5);sun.position.copy(sp);sc2.position.copy(sp);
    const hgt=Math.sin(a);gk.uniforms.h.value=hgt*.9-.02;dl.position.copy(sp);dl.intensity=2.4*sm(0,.2,hgt);sun.material.opacity=sm(-.05,.1,hgt);sc2.material.opacity=sun.material.opacity;
    // enerji: sin eğrisi integrali → 4,2
    const e=(1-Math.cos(a))/2;bar.scale.y=Math.max(.001,e*2.4);bar.position.set(1.4,.05+bar.scale.y/2,0);
    const saat=6+d*12;sa.set(String(Math.floor(saat)).padStart(2,"0")+":"+String(Math.floor((saat%1)*60)).padStart(2,"0"));
    ray.forEach((l,i)=>{const q=V3((i%4-1.5)*.25,0.06,(Math.floor(i/4)-1.5)*.25);const fr=(o.t*.9+i*.37)%1;const p0=sp.clone().lerp(q,fr*.85);const p1=sp.clone().lerp(q,Math.min(1,fr*.85+.12));l.geometry.setFromPoints([p0,p1]);l.material.opacity=.8*sm(0,.25,hgt)});
    orb(c,V3(.2,-.3,0),lerp(9.6,8.6,eio(o.pu)),1.3+o.pu*.25,lerp(.34,.28,o.pu))}}};

/* enerji bataryası: 2.310 Wh → kayıplar → ~2.000 Wh */
S.enerji=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc,"#0c1a30");isik(sc,"#ffffff",2,"#6FE3FF",1.4);
  const gm=new THREE.MeshPhysicalMaterial({color:L("#d8f0ff"),roughness:.06,transmission:.92,transparent:true,opacity:.4,envMap:M.ENV,envMapIntensity:1.2,side:THREE.DoubleSide});
  const H=3.2;const tup=new THREE.Mesh(new THREE.CylinderGeometry(.9,.9,H,64,1,true),gm);tup.position.y=H/2+.1;sc.add(tup);
  const kap=new THREE.Mesh(new THREE.CylinderGeometry(.92,.92,.14,64),std("#b9c0ca",.9,.3));kap.position.y=H+.17;sc.add(kap);const tab=new THREE.Mesh(new THREE.CylinderGeometry(.3,.3,.16,32),std("#d8dde4",.9,.25));tab.position.y=H+.32;sc.add(tab);
  const alt=kap.clone();alt.position.y=.05;sc.add(alt);
  const sv=new THREE.Mesh(new THREE.CylinderGeometry(.86,.86,1,64),emi("#2fd3ff",1.25,{transparent:true,opacity:.9}));sc.add(sv);
  const parcalar=[["KABLO","#FF6A4D"],["ISI","#FF9A3A"],["İNVERTER","#F2C46B"]].map(([ad,h],i)=>{const g=new THREE.Group();const m=new THREE.Mesh(new THREE.CylinderGeometry(.86,.86,.14,64,1,false,i*2.094,2.094),emi(h,1.4,{transparent:true}));g.add(m);
    const y=yazi(ad,{boy:.3,renk:h});y.position.set(Math.cos(-(i*2.094+1.047)+PI/2)*1.5,0,Math.sin(-(i*2.094+1.047)+PI/2)*1.5);g.add(y);sc.add(g);g.m=m;g.y=y;return g});
  const ust=M.dyazi({boy:.42,renk:"#F3F5FA",gen:9});sc.add(ust);
  const N=300,ps=pts(N,.06);sc.add(ps);const P=ps.geometry.attributes.position.array,C=ps.geometry.attributes.color.array;const D=[];for(let i=0;i<N;i++)D.push([rnd()*6.283,rnd(),rnd()]);
  return{sc,c,bl:[.85,.5,.75],kur(o){const t=o.t;const f1=eio(sm(.02,.42,o.pu));const kop=sm(.5,.85,o.pu);const sev=2310*f1-310*kop;const hy=(sev/2400)*H;
    sv.scale.y=Math.max(.001,hy);sv.position.y=.12+hy/2;
    parcalar.forEach((g,i)=>{const d=cl((kop*1.25)-i*.12);g.position.set(Math.cos(i*2.094+1)*d*1.2,.12+(2310/2400)*H+.07+d*1.4-d*d*3.5,Math.sin(i*2.094+1)*d*1.2);g.rotation.set(d*1.2,d*2,0);g.visible=o.pu>.42&&d<.98;g.m.material.opacity=1-sm(.6,1,d);g.y.material.opacity=sm(.0,.15,d)*(1-sm(.7,1,d))});
    ust.visible=false;ust.position.set(0,H+.8,0);
    for(let i=0;i<N;i++){const[a,ph,r]=D[i];const q=(t*.3+ph)%1;const yy=.15+q*hy;P.set([Math.cos(a+t)*.75*r,yy,Math.sin(a+t)*.75*r],i*3);const f=Math.sin(q*PI)*.9;C.set([f*.4,f*.9,f*1.1],i*3)}ps.geometry.attributes.position.needsUpdate=ps.geometry.attributes.color.needsUpdate=true;
    orb(c,V3(0,1.75,0),lerp(12,11,eio(o.pu)),1.1+o.pu*.5,lerp(.3,.22,o.pu))}}};

/* telefon: 0 → %100 dolum */
S.telefon=()=>{const sc=new THREE.Scene();const c=cam(42);studyo(sc,"#0c1730");isik(sc,"#ffffff",2.2,"#6FE3FF",1.8);const ph=telefon();ph.scale.setScalar(1.12);sc.add(ph);
  const l1=yazi("5.000 mAh",{boy:.34,renk:"#6FE3FF"}),l2=yazi("3,85 V",{boy:.34,renk:"#F2C46B"}),l3=yazi("19 Wh",{boy:.42,renk:"#F3F5FA"});
  const kb=serit(V3(0,-1.6,0),V3(0,-6,0),.03,std("#e8eaee",.1,.5));sc.add(kb);
  const N=160,ps=pts(N,.07);sc.add(ps);const P=ps.geometry.attributes.position.array,C=ps.geometry.attributes.color.array;
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t;const k=eio(sm(.05,.95,o.pu));ph.position.set(0,2.05+Math.sin(t*1.1)*.05,0);ph.rotation.set(-.08,Math.sin(t*.45)*.45,0);ph.ekran.ciz(k);
    kb.scale.y=4.4;kb.position.y=2.05-.86-2.2;
    l3.material.opacity=sm(.35,.45,o.pu);
    for(let i=0;i<N;i++){const q=(t*.8+i/N)%1;P.set([Math.sin(i*7.1)*.03,-2.2+q*3.4,Math.cos(i*3.3)*.03],i*3);const f=Math.sin(q*PI)*1.0*(1-sm(.95,1,o.pu));C.set([f*.3,f,f*.6],i*3)}ps.geometry.attributes.position.needsUpdate=ps.geometry.attributes.color.needsUpdate=true;
    orb(c,V3(0,1.55,0),lerp(8.2,7.6,eio(o.pu)),1.57+Math.sin(o.t*.3)*.12,lerp(.12,.06,o.pu))}}};

/* 85 telefon ızgarası */
S.izgara=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc,"#0b1630");isik(sc,"#ffffff",2.2,"#6FE3FF",1.5);
  const N=85,KOL=9;const gov=new THREE.InstancedMesh(M.yuvarlakKutu(.72,1.5,.06,.1),std("#1d2129",.85,.32,{envMapIntensity:1.1}),N);const ek=new THREE.InstancedMesh(new THREE.PlaneGeometry(.66,1.42),new THREE.MeshBasicMaterial({color:0xffffff,toneMapped:false}),N);
  sc.add(gov,ek);gov.frustumCulled=ek.frustumCulled=false;const m4=new THREE.Matrix4();const POS=[];
  for(let i=0;i<N;i++){const r=Math.floor(i/KOL),cc=i%KOL;const x=(cc-(KOL-1)/2)*.95,y=0,z=r*1.7;POS.push(V3(x,.02,z-4.5))}
  const pn=panel();pn.scale.setScalar(1.25);sc.add(pn);
  const sayac=M.dyazi({boy:.6,renk:"#4dffa0",gen:4});sc.add(sayac);
  const N2=260,ps=pts(N2,.07);sc.add(ps);const P=ps.geometry.attributes.position.array,C=ps.geometry.attributes.color.array;
  return{sc,c,bl:[.9,.5,.75],kur(o){const t=o.t;const t0=(o.ev[1]!==undefined?o.ev[1]:o.pd*.4);const sure=2.2;const say=Math.round(N*eo(cl((o.pt-t0)/sure)));
    const q=new THREE.Quaternion().setFromEuler(new THREE.Euler(-PI/2,0,0));const col=new THREE.Color();
    for(let i=0;i<N;i++){const p=POS[i];const ap=eob(cl((o.pt-.05-i*.012)/.4));m4.compose(p.clone().setY(.03+(1-ap)*.6),q,V3(ap,ap,ap));gov.setMatrixAt(i,m4);m4.compose(p.clone().setY(.072+(1-ap)*.6),q,V3(ap,ap,ap));ek.setMatrixAt(i,m4);
      const on=i<say;col.copy(on?L("#3dff9a"):L("#0d1a33"));if(on)col.multiplyScalar(1.4);ek.setColorAt(i,col)}
    gov.instanceMatrix.needsUpdate=ek.instanceMatrix.needsUpdate=true;ek.instanceColor.needsUpdate=true;
    pn.position.set(0,2.2,-7.4);pn.rotation.set(-.5,0,0);sayac.set(String(say));sayac.position.set(0,4.3,-7.4);sayac.material.opacity=sm(t0-.2,t0,o.pt);
    for(let i=0;i<N2;i++){const tgt=POS[i%N];const q=(t*.7+i/N2)%1;const a=V3(0,2.2,-7.0),b=tgt;const x=a.clone().lerp(b,q);x.y+=Math.sin(q*PI)*2.2;P.set([x.x,x.y,x.z],i*3);const f=Math.sin(q*PI)*.9*((i%N)<say||o.pt<t0?1:.25);C.set([f*.3,f,f*.6],i*3)}ps.geometry.attributes.position.needsUpdate=ps.geometry.attributes.color.needsUpdate=true;
    orb(c,V3(0,0,lerp(-1,1.6,eio(o.pu))),lerp(10,19,eio(o.pu)),1.57,lerp(.75,1.05,eio(o.pu)))}}};

/* 1 MW güneş santrali: ~1.818 panel */
S.santral=()=>{const sc=new THREE.Scene();const c=cam(46);const gk=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,vertexShader:"varying vec3 v;void main(){v=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
   fragmentShader:"varying vec3 v;void main(){float y=clamp(v.y,0.,1.);vec3 c=mix(vec3(1.,.62,.32),vec3(.08,.14,.32),pow(y,.45));gl_FragColor=vec4(c*.8,1.);}"});sc.add(new THREE.Mesh(new THREE.SphereGeometry(800,32,16),gk));
  sc.fog=new THREE.Fog(L("#a9b4c6"),90,340);const z=new THREE.Mesh(new THREE.PlaneGeometry(600,600),std("#4a4a34",0,.95,{envMapIntensity:.1}));z.rotation.x=-PI/2;sc.add(z);
  const dl=new THREE.DirectionalLight(L("#ffd7a8"),2.6);dl.position.set(-30,22,-40);sc.add(dl);sc.add(new THREE.HemisphereLight(L("#9fb7e0"),L("#3a3020"),.7));
  const sun=spr("#ffd59a",40,.9);sun.position.set(-160,60,-240);sc.add(sun);
  const SIRA=18,KOL=101,N=SIRA*KOL;const g=new THREE.BoxGeometry(1.13,.035,2.28);const ptx=M.panel().children[0].material[4].map;
  const mats=[std("#b8bec8",.9,.3),std("#b8bec8",.9,.3),new THREE.MeshPhysicalMaterial({map:ptx,roughness:.2,metalness:.15,clearcoat:1,clearcoatRoughness:.08,envMap:M.ENV,envMapIntensity:1.1}),std("#cfd3d8",0,.8),std("#b8bec8",.9,.3),std("#b8bec8",.9,.3)];
  const im=new THREE.InstancedMesh(g,mats,N);im.frustumCulled=false;sc.add(im);const m4=new THREE.Matrix4();const q=new THREE.Quaternion().setFromEuler(new THREE.Euler(.45,0,0));
  for(let r=0;r<SIRA;r++)for(let k=0;k<KOL;k++){const i=r*KOL+k;m4.compose(V3((k-(KOL-1)/2)*1.16,1.25,(r-(SIRA-1)/2)*5.2),q,V3(1,1,1));im.setMatrixAt(i,m4)}
  const ayak=new THREE.InstancedMesh(new THREE.BoxGeometry(.06,1.3,.06),std("#8d939c",.8,.4),SIRA*26);ayak.frustumCulled=false;sc.add(ayak);let ai=0;for(let r=0;r<SIRA;r++)for(let k=0;k<26;k++){m4.compose(V3((k*4-50)*1.16,.62,(r-(SIRA-1)/2)*5.2),new THREE.Quaternion(),V3(1,1,1));ayak.setMatrixAt(ai++,m4)}
  const kosk=new THREE.Mesh(new THREE.BoxGeometry(4,2.6,2.4),std("#e9ecef",.1,.6));kosk.position.set(0,1.3,(SIRA/2)*5.2+6);sc.add(kosk);
  return{sc,c,bl:[.55,.5,.85],exp:.9,kur(o){const k=eio(o.pu);c.position.set(lerp(-26,6,k),lerp(10,58,k),lerp(62,78,k));c.lookAt(lerp(-6,0,k),0,lerp(26,-4,k))}}};

/* ================= AY'A ARABAYLA (araba, ölçü, takvim, roket, ışık) ================= */
function ayTex(){const c=document.createElement("canvas");c.width=512;c.height=256;const x=c.getContext("2d");x.fillStyle="#c9c7c1";x.fillRect(0,0,512,256);
  for(let i=0;i<9;i++){x.fillStyle="rgba(120,118,112,.45)";x.beginPath();x.ellipse(rnd()*512,40+rnd()*176,30+rnd()*50,20+rnd()*30,0,0,6.283);x.fill()}
  for(let i=0;i<70;i++){const X=rnd()*512,Y=rnd()*256,r=2+rnd()*9;x.strokeStyle="rgba(80,78,74,.55)";x.lineWidth=1.2;x.beginPath();x.arc(X,Y,r,0,6.283);x.stroke();x.fillStyle="rgba(95,93,88,.25)";x.fill()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
function araba(){const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.BoxGeometry(1.6,.38,.78),std("#e0452a",.2,.45));gv.position.y=.34;g.add(gv);
  const kb=new THREE.Mesh(new THREE.BoxGeometry(.86,.32,.7),std("#f3f5fa",.1,.4));kb.position.set(-.1,.68,0);g.add(kb);
  const cm=new THREE.Mesh(new THREE.BoxGeometry(.06,.24,.62),std("#1580bd",.3,.2));cm.position.set(.34,.68,0);g.add(cm);
  const far=new THREE.Mesh(new THREE.BoxGeometry(.04,.1,.16),bas("#f2c46b"));far.position.set(.81,.38,.24);g.add(far);const far2=far.clone();far2.position.z=-.24;g.add(far2);
  g.teker=[];[[.5,.4],[-.5,.4],[.5,-.4],[-.5,-.4]].forEach(([x,z])=>{const w=new THREE.Mesh(new THREE.CylinderGeometry(.19,.19,.14,20),std("#1b2233",.3,.6));w.rotation.x=PI/2;w.position.set(x,.19,z);g.add(w);g.teker.push(w)});return g}
const AYLAR=["OCAK","ŞUBAT","MART","NİSAN","MAYIS","HAZİRAN","TEMMUZ","AĞUSTOS","EYLÜL","EKİM","KASIM","ARALIK"];const AYG=[31,28,31,30,31,30,31,31,30,31,30,31];
function ayAdi(g){let d=Math.floor(g);for(let i=0;i<12;i++){if(d<AYG[i])return AYLAR[i];d-=AYG[i]}return "OCAK"}
S.ay=()=>{const sc=new THREE.Scene();const c=cam(50);uzay(sc);const EY=-5,AY=5.5,ER=2,MR=.78;
  const e=dunya(ER);e.position.y=EY;sc.add(e);
  const ay=new THREE.Mesh(new THREE.SphereGeometry(MR,64,48),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.95,metalness:0}));ay.position.y=AY;sc.add(ay);
  const dl=new THREE.DirectionalLight(L("#ffffff"),1.6);dl.position.set(4,3,6);sc.add(dl);sc.add(new THREE.AmbientLight(L("#40506a"),.5));
  const Y0=EY+ER+.02,Y1=AY-MR-.02;const yol=cizgi([V3(0,Y0,0),V3(0,Y1,0)],"#1580bd",.6,.22);sc.add(yol);
  const olc=olcu(V3(2.3,EY,0),V3(2.3,AY,0),"384.400 KM","#F2C46B",{boy:1.3,yer:V3(.25,0,0),cent:.3});olc.children[3].center.set(0,.5);sc.add(olc);
  const ar=araba();ar.scale.setScalar(.8);sc.add(ar);
  const sa=dyazi({boy:1.15,renk:"#F2C46B",sol:true,gen:16});sc.add(sa);
  const hz=yazi("100 KM/SA",{boy:.5,renk:"#e0452a"});sc.add(hz);
  const zz=yazi("Z z z",{boy:1.0,renk:"#1580bd"});sc.add(zz);
  const rk=new THREE.Group();const g1=new THREE.Mesh(new THREE.CylinderGeometry(.16,.16,.8,20),std("#f3f5fa",.2,.4));const g2=new THREE.Mesh(new THREE.ConeGeometry(.16,.36,20),std("#e0452a",.2,.4));g2.position.y=.58;
  const g3=new THREE.Mesh(new THREE.ConeGeometry(.26,.3,4),std("#1580bd",.2,.4));g3.position.y=-.32;rk.add(g1,g2,g3);const alev=spr("#ff9a3a",.7,1);alev.position.y=-.7;rk.add(alev);sc.add(rk);
  const rl=yazi("≈ 3 GÜN",{boy:1.2,renk:"#1580bd"});sc.add(rl);
  const ft=spr("#f2c46b",.9,0);sc.add(ft);const iz=[];for(let i=0;i<12;i++){const s=spr("#f2c46b",.6-i*.03,0);sc.add(s);iz.push(s)}
  const fl=yazi("1,3 SANİYE",{boy:1.2,renk:"#de8400"});sc.add(fl);
  const bay=new THREE.Group();const dir=new THREE.Mesh(new THREE.CylinderGeometry(.015,.015,.6,8),std("#1b2233"));dir.position.y=.3;const bz=new THREE.Mesh(new THREE.BoxGeometry(.34,.2,.01),std("#e0452a"));bz.position.set(.17,.5,0);bay.add(dir,bz);sc.add(bay);
  const yer=f=>lerp(Y0+.05,Y1-.05,f);
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru";e.ayar(t,{rot:2.4});ay.rotation.y=.6;
    const YC=(EY-ER+AY+MR)/2,DT=40.5,YK=EY+ER+.6,DK=21;let f=0,gor=true,yaz="",kamY=YC,kamD=DT,dur=false,hzv=0,zv=0,rv=false,fv=false;
    if(mod==="soru"){f=0;const k=eio(sm(.15,1,o.pu));kamY=lerp(YK,YC,k);kamD=lerp(DK,DT,k);olc.ilerle(0)}
    else if(mod==="mesafe"){olc.ilerle(sm(.05,.7,o.pu));f=0}
    else if(mod==="hiz"){f=.025*eio(sm(.1,1,o.pu));hzv=sm(.1,.3,o.pu);olc.ilerle(1-sm(0,.3,o.pu));kamY=YK+.5*o.pu;kamD=DK;const h=Math.round(f*3844);yaz=h+" SAAT"}
    else if(mod==="saat"){f=lerp(.025,.35,sm(.05,.95,o.pu));const k=eio(sm(0,.4,o.pu));kamY=lerp(YK+.5,YC,k);kamD=lerp(DK,DT,k);yaz=Math.round(f*3844).toLocaleString("tr-TR")+" SAAT"}
    else if(mod==="takvim"){f=lerp(.35,1,eio(sm(.05,.9,o.pu)));const g=f*160.2;yaz="GÜN "+Math.round(g)+" · "+ayAdi(g)}
    else if(mod==="uyku"){const gs=480.5;const q=sm(.05,.92,o.pu)*gs;const gun=Math.floor(q),fr=q-gun;f=(gun+Math.min(1,fr*3))/gs;dur=fr>1/3;zv=dur?1:0;yaz="GÜN "+Math.round(q)}
    else if(mod==="roket"){gor=false;rv=true;f=0}
    else if(mod==="isik"){gor=false;fv=true}
    else{f=1;const k=eio(sm(0,.6,o.pu));kamY=lerp(YC,AY+.6,k);kamD=lerp(DT,13,k)}
    if(mod!=="soru"&&mod!=="mesafe"&&mod!=="hiz")olc.ilerle(0);
    const y=yer(f);ar.visible=gor;ar.position.set(-.05,y,.0);ar.rotation.set(0,0,PI/2);ar.teker.forEach(w=>w.rotation.y=-(f*900+(mod==="soru"?0:0)));
    if(mod==="son"){ar.position.y=AY+MR-.02;ar.rotation.set(0,-.4,0);ar.position.x=-.25}
    sa.visible=!!yaz&&gor;sa.set(yaz);sa.position.set(.8,y+.25,0);
    hz.visible=false;zz.position.set(-2,y+1.3+Math.sin(t*3)*.08,0);zz.material.opacity=zv*(mod==="uyku"?1:0);
    // roket: Dünya → Ay
    rk.visible=rv;rl.material.opacity=rv?sm(.45,.6,o.pu):0;if(rv){const rf=eio(sm(.1,.75,o.pu));rk.position.set(-.6,yer(rf),0);rl.position.set(-3.6,yer(rf),0);alev.scale.setScalar(.6+Math.sin(t*40)*.15)}
    // ışık: çok hızlı
    if(fv){const ff=sm(.25,.42,o.pu);const fy=yer(ff);ft.position.set(.4,fy,0);ft.material.opacity=ff>0&&ff<1?1:0;iz.forEach((s,i)=>{s.position.set(.4,fy-i*.35,0);s.material.opacity=ff>0&&ff<1?(1-i/12)*.8:0});fl.material.opacity=sm(.4,.5,o.pu);fl.position.set(3.6,0,0)}
    else{ft.material.opacity=0;iz.forEach(s=>s.material.opacity=0);fl.material.opacity=0}
    bay.visible=mod==="son";bay.position.set(.5,AY+MR-.05,0);bay.rotation.z=-.15;
    const of=mod==="soru"?lerp(.06,.1166,eio(sm(.15,1,o.pu))):.1166;orb(c,V3(0,kamY-of*kamD,0),kamD,1.57+Math.sin(t*.2)*.08,mod==="son"?.18:.05)}}};

/* ================= RÜZGÂR TÜRBİNİ (5 MW, 126 m rotor, 12,1 dev/dk) ================= */
S.turbin=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const HH=9,RR=6.3,W=12.1*2*PI/60;
  const kule=new THREE.Mesh(new THREE.CylinderGeometry(.19,.32,HH,28),std("#f3f5fa",.2,.5));kule.position.y=HH/2;sc.add(kule);
  const nac=new THREE.Mesh(new THREE.BoxGeometry(.5,.5,1.3),std("#e9ecf0",.2,.5));nac.position.set(0,HH+.1,-.2);sc.add(nac);
  const rot=new THREE.Group();rot.position.set(0,HH+.1,.55);sc.add(rot);const gb=new THREE.Mesh(new THREE.SphereGeometry(.3,32,24),std("#f3f5fa",.2,.4));gb.scale.z=1.3;rot.add(gb);
  const kanatlar=[];for(let i=0;i<3;i++){const k=new THREE.Group();const b=new THREE.Mesh(new THREE.CylinderGeometry(.03,.2,RR-.2,10),std("#f6f7f9",.1,.45));b.scale.set(1.5,1,.35);b.position.y=(RR-.2)/2+.2;k.add(b);
    const uc=new THREE.Mesh(new THREE.BoxGeometry(.09,.5,.04),bas("#e0452a"));uc.position.y=RR-.3;k.add(uc);k.rotation.z=i*2.094;rot.add(k);kanatlar.push(k)}
  const yayN=120,yp=[];for(let i=0;i<=yayN;i++){const a=PI/2+i/yayN*6.283;yp.push(V3(Math.cos(a)*RR,Math.sin(a)*RR,0))}const yay=cizgi(yp,"#de8400",1);yay.position.copy(rot.position).add(V3(0,0,.2));sc.add(yay);
  const olc=olcu(V3(-RR,HH+.1,.6),V3(RR,HH+.1,.6),"126 METRE","#F2C46B",{boy:1.5,yer:V3(0,-1.4,0),cent:.4});sc.add(olc);
  const sa=dyazi({boy:1.9,renk:"#de8400",gen:9});sc.add(sa);
  const hzy=yazi("≈ 287 KM/SA",{boy:1.7,renk:"#e0452a"});sc.add(hzy);
  const izN=40,izp=pts(izN,.35);sc.add(izp);
  // batarya
  const H=4.2;const bat=new THREE.Group();bat.position.set(7.4,3.2,1);bat.scale.setScalar(1.25);sc.add(bat);
  const tup=new THREE.Mesh(new THREE.CylinderGeometry(1,1,H,48,1,true),new THREE.MeshStandardMaterial({color:L("#cfe4f2"),transparent:true,opacity:.25,side:THREE.DoubleSide}));tup.position.y=H/2+.1;bat.add(tup);
  const tc=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.CylinderGeometry(1,1,H,24)),new THREE.LineBasicMaterial({color:L("#1b2233")}));tc.position.y=H/2+.1;tc.userData.kabuk=1;bat.add(tc);
  const kp=new THREE.Mesh(new THREE.CylinderGeometry(.35,.35,.25,24),std("#b8bec8",.6,.3));kp.position.y=H+.22;bat.add(kp);
  const sv=new THREE.Mesh(new THREE.CylinderGeometry(.94,.94,1,48),std("#19c46c",0,.5));bat.add(sv);
  const by=dyazi({boy:1.5,renk:"#13a35a",gen:8});by.position.set(0,H+1.1,0);bat.add(by);
  // 300 telefon
  const N=300,KOL=30;const gov=new THREE.InstancedMesh(M.yuvarlakKutu(.72,1.5,.06,.1),std("#1d2129",.6,.4),N);const ek=new THREE.InstancedMesh(new THREE.PlaneGeometry(.64,1.38),new THREE.MeshBasicMaterial({color:0xffffff}),N);
  gov.frustumCulled=ek.frustumCulled=false;sc.add(gov,ek);const POS=[];for(let i=0;i<N;i++){const r=Math.floor(i/KOL),cc=i%KOL;POS.push(V3((cc-(KOL-1)/2)*.62,1.2+r*1.45,-4))}
  const m4=new THREE.Matrix4(),qq=new THREE.Quaternion(),col=new THREE.Color();
  const sy=dyazi({boy:1.3,renk:"#13a35a",gen:4});sc.add(sy);
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru";let aci=t*W;
    let tY=5.4,tD=54,yw=1.57+Math.sin(t*.15)*.12,pt=.1,ol=0,yk=0,sav="",hz=0,bk=-1,tel=0,say=0;
    if(mod==="soru"){const k=eio(o.pu);tD=lerp(46,54,k);tY=lerp(HH+3,5.4,k);yw=lerp(1.0,1.5,k)}
    else if(mod==="olcu"){ol=sm(.1,.7,o.pu)}
    else if(mod==="tur"){const t0=o.pd*.15,tt=cl((o.pt-t0)/(60/12.1));aci=tt*6.283;yk=tt;sav=(tt*60/12.1).toFixed(2).replace(".",",")+" SN"}
    else if(mod==="uc"){hz=sm(.2,.4,o.pu);tD=lerp(54,46,eio(o.pu));tY=lerp(5.4,6.6,eio(o.pu))}
    else if(mod==="enerji"){const t0=o.pd*.1,tt=cl((o.pt-t0)/(60/12.1));aci=tt*6.283;yk=tt;bk=tt;yw=lerp(1.57,1.35,eio(sm(0,.3,o.pu)));tY=5.4}
    else if(mod==="telefon"||mod==="son"){tel=1;const t0=mod==="son"?-9:(o.ev[1]!==undefined?o.ev[1]:o.pd*.4);say=Math.round(N*eo(cl((o.pt-t0)/2.2)));tD=54;tY=5.4;yw=1.57}
    rot.rotation.z=-aci;olc.ilerle(ol);olc.visible=ol>0;
    yay.ilerle(yk);yay.visible=yk>0;yay.rotation.z=0;
    sa.visible=!!sav;sa.set(sav);sa.position.set(0,HH+RR+1.6,0);
    hzy.material.opacity=hz;hzy.position.set(0,HH+RR+1.6,0);
    const IP=izp.geometry.attributes.position.array,IC=izp.geometry.attributes.color.array;for(let i=0;i<izN;i++){const a=PI/2-aci+i*.035;IP.set([Math.cos(a)*RR,HH+.1+Math.sin(a)*RR,.75],i*3);const f=(1-i/izN)*hz;IC.set([f*.9,f*.3,f*.2],i*3)}izp.geometry.attributes.position.needsUpdate=izp.geometry.attributes.color.needsUpdate=true;izp.visible=hz>0;
    bat.visible=bk>=0;if(bk>=0){const h=Math.max(.001,eio(bk)*(H-.1));sv.scale.y=h;sv.position.y=.1+h/2;by.set((bk*6.9).toFixed(1).replace(".",",")+" kWh")}
    gov.visible=ek.visible=tel>0;sy.visible=false;
    if(tel>0){for(let i=0;i<N;i++){const p=POS[i];const ap=mod==="son"?1:eob(cl((o.pt-.05-i*.004)/.4));const sc_=.72*ap;m4.compose(p.clone().setZ(-4-(1-ap)*2),qq,V3(sc_,sc_,sc_));gov.setMatrixAt(i,m4);m4.compose(p.clone().setZ(-4+.05*sc_-(1-ap)*2),qq,V3(sc_,sc_,sc_));ek.setMatrixAt(i,m4);col.copy(i<say?L("#19c46c"):L("#2a3348"));ek.setColorAt(i,col)}
      gov.instanceMatrix.needsUpdate=ek.instanceMatrix.needsUpdate=true;ek.instanceColor.needsUpdate=true;sy.set(String(say));sy.position.set(0,HH+RR+1.8,0)}
    orb(c,V3(0,tY,0),tD,yw,pt)}}};


/* ================= UZAY İSTASYONU (irtifa, hız, Türkiye geçişi, 90 dk tur, gün doğumları) ================= */
function iss(){const g=new THREE.Group();const kr=new THREE.Mesh(new THREE.BoxGeometry(5.4,.16,.16),std("#b8bec8",.6,.4));g.add(kr);
  [[-.2,0,0],[.5,0,0]].forEach(([x])=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.22,.22,1.4,20),std("#f3f5fa",.3,.4));m.rotation.x=PI/2;m.position.set(x,-.05,0);g.add(m)});
  const mm=new THREE.Mesh(new THREE.CylinderGeometry(.2,.2,1.1,20),std("#e9ecf0",.3,.4));mm.rotation.z=PI/2;mm.position.set(.15,-.05,.9);g.add(mm);
  [-2.5,-1.6,1.6,2.5].forEach(x=>[1,-1].forEach(sg=>{const k=new THREE.Mesh(new THREE.BoxGeometry(.5,.02,1.9),std("#de8400",.4,.35));k.position.set(x,0,sg*1.1);g.add(k)}));
  const rd=new THREE.Mesh(new THREE.BoxGeometry(.9,.02,.5),std("#f3f5fa",.1,.6));rd.position.set(.4,.35,0);rd.rotation.x=PI/2;g.add(rd);return g}
S.iss=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const ER=6;const e=dunya(ER);sc.add(e);
  const dl=new THREE.DirectionalLight(L("#ffffff"),1.7);dl.position.set(-6,4,8);sc.add(dl);sc.add(new THREE.AmbientLight(L("#40506a"),.5));
  const st=iss();st.scale.setScalar(.22);sc.add(st);
  const yr=[];for(let i=0;i<=240;i++){const a=i/240*6.283;yr.push(V3(Math.cos(a)*ER*1.063,Math.sin(a)*ER*1.063,0))}const yor=cizgi(yr,"#1580bd",.8,.12);sc.add(yor);
  const olc=olcu(V3(.0,ER,0),V3(0,ER*1.063,0),"",{},{});olc.children[3].visible=false;sc.add(olc);const ol=yazi("400 KM",{boy:.5,renk:"#de8400",sol:true});sc.add(ol);
  const izN=50,izp=pts(izN,.3);sc.add(izp);
  // düz harita şeridi
  const hr=new THREE.Group();sc.add(hr);const zm=new THREE.Mesh(new THREE.BoxGeometry(16,.6,4),std("#e9c98f",0,.9));hr.add(zm);
  const tb=olcu(V3(-8,.3,1.7),V3(8,.3,1.7),"TÜRKİYE ≈ 1.600 KM","#de8400",{boy:1.7,yer:V3(0,-.0,1.2),cent:.5});hr.add(tb);
  const st2=iss();st2.scale.setScalar(.5);hr.add(st2);const sa=dyazi({boy:1.1,renk:"#e0452a",gen:8});hr.add(sa);
  const ucak=new THREE.Group();const uv=new THREE.Mesh(new THREE.CylinderGeometry(.08,.08,1,12),std("#f3f5fa"));uv.rotation.z=PI/2;const uk=new THREE.Mesh(new THREE.BoxGeometry(.3,.02,1),std("#1580bd"));ucak.add(uv,uk);ucak.scale.setScalar(.6);sc.add(ucak);
  const sat=dyazi({boy:.32,renk:"#1580bd",gen:18});sc.add(sat);
  const gd=[];for(let i=0;i<16;i++){const s=spr("#f2c46b",.9,0);sc.add(s);gd.push(s)}
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru";e.ayar(t,{rot:1.2});
    let A=PI/2+.4-t*.05,hv=false,iz=0,yk=1,ok=0,uv_=false,gdv=0,tY=-5,tD=46,tX=0,yw=1.57,pt=.05,stv=true;
    if(mod==="soru"){const k=eio(o.pu);tD=46;tX=0;tY=lerp(0,-5,k)}
    else if(mod==="irtifa"){A=PI/2;ok=sm(.1,.6,o.pu);tD=lerp(10,9,o.pu);tY=ER-.3;yk=0}
    else if(mod==="hiz"){A=PI/2+.1-o.pu*.35;iz=1;uv_=true;tD=10;tY=ER-.3;yk=0}
    else if(mod==="harita"){hv=true;stv=false}
    else if(mod==="tur"){A=PI/2-eio(sm(.05,.95,o.pu))*6.283;}
    else if(mod==="gun"){gdv=1;A=PI/2-o.pu*6.283*2}
    else{tD=46;tY=-5}
    e.visible=!hv;yor.visible=!hv&&yk>0;st.visible=stv&&!hv;
    const r=ER*1.063;st.position.set(Math.cos(A)*r,Math.sin(A)*r,0);st.rotation.set(.5,0,A-PI/2);
    olc.ilerle(ok);olc.visible=ok>0;ol.material.opacity=sm(.5,.8,ok);ol.position.set(.4,ER*1.03,0);
    const IP=izp.geometry.attributes.position.array,IC=izp.geometry.attributes.color.array;for(let i=0;i<izN;i++){const a=A+i*.004;IP.set([Math.cos(a)*r,Math.sin(a)*r,0],i*3);const f=(1-i/izN)*iz;IC.set([f*.9,f*.3,f*.2],i*3)}izp.geometry.attributes.position.needsUpdate=izp.geometry.attributes.color.needsUpdate=true;izp.visible=iz>0;
    ucak.visible=uv_;sat.visible=uv_;if(uv_){const ua=PI/2+.1-o.pu*.012;ucak.position.set(Math.cos(ua)*(ER+.08),Math.sin(ua)*(ER+.08),.5);sat.set("UÇAK ≈ 900 KM/SA");sat.position.set(ucak.position.x,ucak.position.y-.45,.5)}
    hr.visible=hv;if(hv){hr.position.set(0,-30,0);hr.scale.setScalar(.55);const k=o.p.gec?sm(.08,.92,o.pu):0;sa.visible=!!o.p.gec;st2.position.set(lerp(-7,7,k),3.2,.0);st2.rotation.set(.3,0,0);tb.ilerle(sm(0,.15,o.pu));sa.set(String(Math.round(k*205))+" SN");sa.position.set(st2.position.x,5,0)}
    gd.forEach((s,i)=>{const a=PI/2-(i/16)*6.283*2;const on=gdv&&(i/16)<o.pu;s.material.opacity=on?1:0;const b=PI/2-i/16*6.283;s.position.set(Math.cos(b)*ER*1.28,Math.sin(b)*ER*1.28,0)});
    if(hv)orb(c,V3(0,-31.6,0),20,1.57,.35);else orb(c,V3(tX,tY,0),tD,yw,pt)}}};

/* ================= ELEKTRİKLİ ARABA: 1 kWh kaç km? ================= */
S.ev=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const yol=new THREE.Mesh(new THREE.BoxGeometry(2.6,.02,60),std("#3a4152",0,.9));yol.position.set(0,.01,-24);sc.add(yol);
  const ser=[];for(let i=0;i<30;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.12,.03,.9),bas("#ffffff"));m.position.set(0,.03,6-i*2.2);sc.add(m);ser.push(m)}
  const ar=araba();ar.rotation.y=PI/2;sc.add(ar);
  const pil=new THREE.Group();pil.scale.setScalar(.7);sc.add(pil);const pk=new THREE.Mesh(new THREE.BoxGeometry(1.4,2.2,1),new THREE.MeshStandardMaterial({color:L("#cfe4f2"),transparent:true,opacity:.25}));pil.add(pk);
  const pkc=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1.4,2.2,1)),new THREE.LineBasicMaterial({color:L("#1b2233")}));pkc.userData.kabuk=1;pil.add(pkc);
  const ucb=new THREE.Mesh(new THREE.BoxGeometry(.5,.2,.4),std("#b8bec8",.6,.3));ucb.position.y=1.2;pil.add(ucb);
  const dol=new THREE.Mesh(new THREE.BoxGeometry(1.26,1,.86),std("#19c46c",0,.5));pil.add(dol);const pl=dyazi({boy:.75,renk:"#13a35a",gen:7});pl.position.y=1.9;pil.add(pl);
  const km=[];for(let i=0;i<=5;i++){const g=new THREE.Group();const d=new THREE.Mesh(new THREE.BoxGeometry(.06,1,.06),std("#1b2233"));d.position.y=.5;const lv=yazi(i+" KM",{boy:.9,renk:i===5?"#e0452a":"#16213a"});lv.position.set(0,1.35,0);g.add(d,lv);g.position.set(1.8,0,-i*5);sc.add(g);km.push(g)}
  const yuru=new THREE.Group();yuru.scale.setScalar(1.4);const gv=new THREE.Mesh(new THREE.CylinderGeometry(.12,.14,.7,12),std("#1580bd"));gv.position.y=.95;const bs=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),std("#f2c46b"));bs.position.y=1.45;
  const b1=new THREE.Mesh(new THREE.CylinderGeometry(.05,.05,.6,8),std("#1b2233"));b1.position.set(.08,.3,0);const b2=b1.clone();b2.position.x=-.08;yuru.add(gv,bs,b1,b2);yuru.b=[b1,b2];sc.add(yuru);
  const sat=dyazi({boy:.38,renk:"#1580bd",gen:18});sc.add(sat);
  const kb=[["ELEKTRİK","#19c46c",1],["BENZİN","#e06a10",2.7]].map(([ad,h,v],i)=>{const g=new THREE.Group();const m=new THREE.Mesh(new THREE.BoxGeometry(1.2,1,1.2),std(h,0,.5));g.add(m);const y=yazi(ad,{boy:.5,renk:h});y.position.y=-.5;g.add(y);const n=yazi((""+v).replace(".",",")+" kWh",{boy:.6,renk:"#16213a"});g.add(n);g.m=m;g.n=n;g.v=v;sc.add(g);return g});
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru";let z=2,pv=false,pf=1,kmv=false,yv=false,kbv=0,tY=0,tD=9,tZ=2,yw=1.0,pt=.3,sv="";
    if(mod==="soru"){tD=lerp(8,10,eio(o.pu));yw=lerp(.7,1.1,o.pu)}
    else if(mod==="kwh"){pv=true;pf=1;tD=8;tZ=2;tY=.6;yw=1.57;pt=.15}
    else if(mod==="test"){const k=sm(.05,.95,o.pu);z=2-k*30;pv=false;tZ=z-1;tD=10;yw=.9;sv=Math.round(k*100)+" KM · "+(k*19.7).toFixed(1).replace(".",",")+" kWh"}
    else if(mod==="km"||mod==="son"){kmv=true;pv=true;const k=mod==="son"?1:eio(sm(.1,.9,o.pu));z=2-k*25.5;pf=1-k;tZ=-8;tD=40;yw=1.57;pt=1.0;tY=0}
    else if(mod==="yuru"){kmv=true;yv=true;z=-23.5;pf=0;tZ=-8;tD=40;yw=1.57;pt=1.0;tY=0}
    else if(mod==="benzin"){kbv=1;tZ=0;tD=16;yw=1.57;pt=.1;tY=.2;z=8}
    ar.position.set(0,0,z);ar.visible=z<7;ar.teker.forEach(w=>w.rotation.y=z*1.6);
    pil.visible=pv;if(mod==="test")pil.position.set(-2.2,1.4,z);else if(mod==="km"||mod==="son"){pil.position.set(-3.2,1.3,z);pil.scale.setScalar(1.4)}else{pil.position.set(0,1.1+2.3,z);pil.scale.setScalar(.7)}
    const h=Math.max(.001,pf*2);dol.scale.y=h;dol.position.y=-1.08+h/2*1.0+.0;dol.material.color=pf<.25?L("#e0452a"):L("#19c46c");pl.set(mod==="test"?"":(pf*1).toFixed(1).replace(".",",")+" kWh");
    km.forEach(g=>g.visible=kmv);yuru.visible=yv;if(yv){const k=sm(.05,.95,o.pu);yuru.position.set(-1.9,0,2-k*25);yuru.b[0].rotation.x=Math.sin(t*8)*.5;yuru.b[1].rotation.x=-Math.sin(t*8)*.5}
    sat.visible=!!sv;sat.set(sv);sat.position.set(0,2.0,z);
    kb.forEach((g,i)=>{g.visible=kbv>0;const k=eio(sm(.1+i*.25,.5+i*.25,o.pu));const hh=Math.max(.01,g.v*1.3*k);g.m.scale.y=hh;g.m.position.y=hh/2;g.position.set(i?1.3:-1.3,0,0);g.n.position.y=hh+.45;g.n.material.opacity=sm(.8,1,k)});
    yol.visible=ser[0].visible=kbv===0;ser.forEach(m=>m.visible=kbv===0);
    orb(c,V3(0,tY,tZ),tD,yw,pt)}}};


/* ---------- ortak: ok (oklu çubuk, +x yönünde, boy ayarlı) ---------- */
function okM(h,r=.07){const g=new THREE.Group();const m=std(h,0,.5);const s=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,12),m);s.rotation.z=-PI/2;const u=new THREE.Mesh(new THREE.ConeGeometry(r*2.6,r*6,16),m);u.rotation.z=-PI/2;g.add(s,u);
  g.boy=b=>{b=Math.max(.001,b);s.scale.y=b;s.position.x=b/2;u.position.x=b+r*3;u.visible=b>.02;s.visible=b>.02};g.boy(1);return g}
function segAyar(m,a,b){const d=b.clone().sub(a);m.position.copy(a).addScaledVector(d,.5);m.quaternion.setFromUnitVectors(V3(0,1,0),d.clone().normalize());m.scale.y=d.length()}

/* ================= DÜNYA DURSA: dönüş hızı ================= */
S.donus=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const ER=3;
  const dl=new THREE.DirectionalLight(L("#ffffff"),1.6);dl.position.set(4,3,10);sc.add(dl);const amb=new THREE.AmbientLight(L("#40506a"),.6);sc.add(amb);
  const e=dunya(ER);sc.add(e);e.ayar(0,{rot:0});
  const LAT=41*PI/180,LON=29*PI/180;const yon=(la,lo,r)=>V3(Math.cos(la)*Math.cos(lo)*r,Math.sin(la)*r,-Math.cos(la)*Math.sin(lo)*r);
  const eq=[];for(let i=0;i<=240;i++){const a=PI/2+i/240*2*PI;eq.push(V3(Math.cos(a)*ER*1.03,0,Math.sin(a)*ER*1.03))}const eql=cizgi(eq,"#de8400",1);sc.add(eql);
  const rL=ER*1.03*Math.cos(LAT),yL=ER*1.03*Math.sin(LAT);const en=[];for(let i=0;i<=240;i++){const a=PI/2+i/240*2*PI;en.push(V3(Math.cos(a)*rL,yL,Math.sin(a)*rL))}const enl=cizgi(en,"#e0452a",1);sc.add(enl);
  const ist=new THREE.Mesh(new THREE.SphereGeometry(.13,16,12),bas("#e0452a"));ist.position.copy(yon(LAT,LON,ER*1.01));e.add(ist);
  const ekm=new THREE.Mesh(new THREE.SphereGeometry(.11,16,12),bas("#de8400"));ekm.position.copy(yon(0,LON,ER*1.01));e.add(ekm);
  const isy=yazi("İSTANBUL",{boy:.42,renk:"#e0452a"});sc.add(isy);
  const okE=okM("#de8400"),okI=okM("#e0452a"),okS=okM("#1580bd");sc.add(okE,okI,okS);
  const yE=dyazi({boy:.46,renk:"#de8400",gen:12}),yI=dyazi({boy:.46,renk:"#e0452a",gen:12}),yS=dyazi({boy:.46,renk:"#1580bd",gen:12});sc.add(yE,yI,yS);
  const yc=yazi("≈ 40.075 KM",{boy:.5,renk:"#de8400"});sc.add(yc);
  const ark=[];for(let i=0;i<=40;i++){const la=i/40*LAT;ark.push(V3(0,Math.sin(la)*ER*1.25,Math.cos(la)*ER*1.25))}const arl=cizgi(ark,"#16213a",1);sc.add(arl);const ary=yazi("41°",{boy:.5,renk:"#16213a"});ary.position.set(.15,Math.sin(LAT/2)*ER*1.42,Math.cos(LAT/2)*ER*1.42);sc.add(ary);
  // güneş (gün/gece için)
  const gn=gunes(.9);sc.add(gn);const RS=11;const yor=[];for(let i=0;i<=200;i++){const a=i/200*2*PI;yor.push(V3(Math.cos(a)*RS,0,Math.sin(a)*RS))}const yol=cizgi(yor,"#de8400",.7,.25);sc.add(yol);
  const gy=dyazi({boy:.62,renk:"#16213a",gen:16});sc.add(gy);const dg=dyazi({boy:.55,renk:"#e0452a",gen:16});sc.add(dg);
  const wp=new THREE.Vector3();let hemi=null;
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru";if(!hemi)sc.traverse(x=>{if(x.isHemisphereLight)hemi=x});
    const A0=-PI/2-LON;let A=A0,eqk=0,enk=0,ve=0,vi=0,vs=0,ark_=0,cy=0,gv=false,tY=-2.3,tD=22,tX=0,yw=PI/2,pt=.08;
    if(mod==="soru"){A=A0-(1-eo(o.pu*1.15))*PI*3;tD=lerp(28,22,eio(o.pu))}
    else if(mod==="cevre"){eqk=sm(.05,.75,o.pu);cy=sm(.6,.9,o.pu);pt=lerp(.08,.35,eio(o.pu))}
    else if(mod==="hiz"){eqk=1;ve=eo(sm(.1,.5,o.pu));pt=.18}
    else if(mod==="enlem"){eqk=1;enk=sm(.1,.7,o.pu);ve=1;ark_=sm(.05,.5,o.pu);vi=eo(sm(.55,.95,o.pu));pt=.18}
    else if(mod==="sonuc"){enk=1;vi=1;ve=1-sm(0,.4,o.pu);eqk=1-sm(0,.4,o.pu);pt=.18}
    else if(mod==="ses"){enk=1;vi=1;vs=eo(sm(.15,.6,o.pu));tX=lerp(0,.9,eio(sm(0,.6,o.pu)));pt=.12}
    else if(mod==="hisset"){A=A0+eio(o.pu)*2*PI;enk=1;vi=1}
    else if(mod==="gun"){gv=true;tD=34;tY=-2.6;pt=.36}
    else{enk=1;vi=1}
    e.rotation.y=A;e.updateMatrixWorld(true);
    eql.ilerle(eqk);eql.visible=eqk>0;enl.ilerle(enk);enl.visible=enk>0;arl.ilerle(ark_);arl.visible=ark_>0;ary.material.opacity=ark_;ary.visible=ark_>0;
    yc.visible=cy>0;yc.material.opacity=cy;yc.position.set(0,-.75,ER*1.05);
    // oklar: işaretin dünya konumundan doğuya (teğet)
    const yerle=(okk,yy,mesh,boy,v,metin,dy=0,ly=.42)=>{mesh.getWorldPosition(wp);const d=V3(wp.z,0,-wp.x).normalize();okk.position.copy(wp).add(V3(0,dy,0));okk.quaternion.setFromUnitVectors(V3(1,0,0),d);okk.boy(boy*v);okk.visible=v>0&&!gv;
      yy.visible=v>.6&&!gv;yy.set(metin);yy.position.copy(wp).addScaledVector(d,boy*.72).add(V3(0,dy+ly,0));yy.material.opacity=sm(.6,1,v)};
    yerle(okE,yE,ekm,3.0,ve,"1.670 KM/SA");yerle(okI,yI,ist,2.26,vi,"1.260 KM/SA");yerle(okS,yS,ist,2.2,vs,"SES 1.225",-.5,-.42);
    ist.getWorldPosition(wp);isy.position.copy(wp).add(V3(-1.25,.3,.2));isy.visible=!gv&&(mod!=="cevre"&&mod!=="hiz");
    // gün/gece: güneş Dünya'nın çevresinde bir yılda bir tur (Dünya dönmüyor)
    gn.visible=yol.visible=gy.visible=dg.visible=gv;e.position.set(0,0,0);
    if(gv){const k=sm(.05,.95,o.pu);const th=PI/2+k*2*PI;gn.position.set(Math.cos(th)*RS,0,Math.sin(th)*RS);gn.ayar(t,1);dl.position.copy(gn.position);amb.intensity=.12;if(hemi)hemi.intensity=.18;
      gy.set("GÜN "+Math.round(k*365));gy.position.set(0,ER+1.5,0);const acik=Math.cos(th-PI/2)>0;dg.set(acik?"İSTANBUL: GÜNDÜZ":"İSTANBUL: GECE");dg.position.set(0,ER+.8,0)}
    else{dl.position.set(4,3,10);amb.intensity=.6;if(hemi)hemi.intensity=.85}
    orb(c,V3(tX,tY,0),tD,yw,pt)}}};

/* ================= PEDAL → AMPUL ================= */
S.pedal=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const g=new THREE.Group();g.position.x=-.6;sc.add(g);const kad=std("#1580bd",.3,.4),siy=std("#1b2233",.2,.6);
  const RW=V3(-1.3,.52,0),FW=V3(.55,.52,0),CR=V3(-.45,.5,0),SE=V3(-.78,1.32,0),HB=V3(.32,1.38,0);
  [RW,FW].forEach(p=>{const w=new THREE.Mesh(new THREE.TorusGeometry(.48,.045,10,48),siy);w.position.copy(p);g.add(w)});
  const sg=(a,b,r,m)=>{const x=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,10),m);segAyar(x,a,b);g.add(x);return x};
  sg(RW,CR,.04,kad);sg(CR,SE,.045,kad);sg(SE.clone().add(V3(.05,-.1,0)),HB.clone().add(V3(-.1,-.1,0)),.045,kad);sg(HB.clone().add(V3(-.1,-.1,0)),FW,.04,kad);sg(RW,SE.clone().add(V3(0,-.08,0)),.035,kad);
  const sele=new THREE.Mesh(new THREE.BoxGeometry(.32,.06,.14),siy);sele.position.copy(SE).add(V3(0,.04,0));g.add(sele);
  const gid=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.5,8),siy);gid.rotation.x=PI/2;gid.position.copy(HB);g.add(gid);
  // sehpa + jeneratör
  sg(RW.clone().add(V3(-.35,-.52,0)),RW,.03,siy);sg(RW.clone().add(V3(.35,-.52,0)),RW,.03,siy);
  const jen=new THREE.Mesh(new THREE.BoxGeometry(.34,.26,.3),std("#e0452a",.2,.5));jen.position.set(-1.3,.1,.28);g.add(jen);
  const zinc=new THREE.Mesh(new THREE.TorusGeometry(.17,.025,8,32),siy);zinc.position.copy(CR).add(V3(0,0,.06));g.add(zinc);
  const kol1=new THREE.Mesh(new THREE.BoxGeometry(.04,.2,.03),siy),kol2=kol1.clone();g.add(kol1,kol2);
  // sürücü
  const ten=std("#f2c46b",0,.6),giy=std("#19c46c",0,.6),pan=std("#3a4152",0,.7);
  const HIP=V3(-.8,1.42,0),OMZ=V3(-.3,2.08,0);const gov=sg(HIP,OMZ,.13,giy);
  const bas_=new THREE.Mesh(new THREE.SphereGeometry(.17,20,14),ten);bas_.position.set(-.16,2.36,0);g.add(bas_);
  sg(OMZ,HB.clone().add(V3(-.02,.04,.12)),.05,ten);
  const bac=[0,1].map(i=>{const z=i?-.1:.1;return{u:sg(HIP,HIP.clone().add(V3(.3,-.5,0)),.07,pan),a:sg(HIP,HIP.clone().add(V3(.3,-.5,0)),.055,pan),z}});
  // kablo
  const kb=cizgi([V3(-1.9,.1,.28),V3(-1.5,.02,.6),V3(.5,.02,.7),V3(2.0,.02,.4),V3(2.5,.05,0)],"#1b2233",1);sc.add(kb);
  // ampul + direk
  const AX=2.1;const dir=new THREE.Mesh(new THREE.CylinderGeometry(.04,.06,1.25,10),siy);dir.position.set(AX,.62,0);sc.add(dir);
  const duy=new THREE.Mesh(new THREE.CylinderGeometry(.12,.12,.22,16),std("#b8bec8",.7,.3));duy.position.set(AX,1.34,0);sc.add(duy);
  const cam_=new THREE.Mesh(new THREE.SphereGeometry(.36,32,24),new THREE.MeshBasicMaterial({color:L("#e3e6ec")}));cam_.position.set(AX,1.78,0);sc.add(cam_);
  const tel=new THREE.Mesh(new THREE.TorusGeometry(.1,.012,6,24,PI),bas("#1b2233"));tel.position.set(AX,1.72,0);sc.add(tel);
  const ledb=new THREE.Mesh(new THREE.CylinderGeometry(.12,.2,.2,20),std("#f3f5fa",0,.5));ledb.position.set(AX,1.52,0);sc.add(ledb);
  const par=spr("#ffe3a0",2.2,0);par.position.copy(cam_.position);sc.add(par);
  const isn=[];for(let i=0;i<10;i++){const a=i/10*2*PI;const m=new THREE.Mesh(new THREE.BoxGeometry(.24,.05,.05),bas("#f0a020"));m.position.set(AX+Math.cos(a)*.62,1.78+Math.sin(a)*.62,0);m.rotation.z=a;sc.add(m);isn.push(m)}
  const aY=dyazi({boy:.3,renk:"#16213a",gen:17});aY.position.set(AX,-.32,.3);sc.add(aY);
  const wY=dyazi({boy:.55,renk:"#13a35a",gen:8});wY.position.set(-.9,2.95,0);sc.add(wY);
  // saat kadranı (60 dk)
  const SX=AX,SY=3.2,SR=.72;const kad_=new THREE.Mesh(new THREE.CircleGeometry(SR,64),bas("#ffffff"));kad_.position.set(SX,SY,-.02);sc.add(kad_);
  const cer=new THREE.Mesh(new THREE.TorusGeometry(SR,.03,8,64),siy);cer.position.set(SX,SY,0);sc.add(cer);
  for(let i=0;i<12;i++){const a=PI/2-i/12*2*PI;const m=new THREE.Mesh(new THREE.BoxGeometry(i%3?.06:.14,.03,.02),siy);m.position.set(SX+Math.cos(a)*(SR-.08),SY+Math.sin(a)*(SR-.08),.01);m.rotation.z=a;sc.add(m)}
  let dol=null,dolK=-1,dolR="";const dolM={o:bas("#f0a020"),g:bas("#19c46c")};
  const dolAyar=(k,r)=>{k=cl(k);if(Math.abs(k-dolK)<1e-4&&r===dolR)return;dolK=k;dolR=r;if(dol){sc.remove(dol);dol.geometry.dispose()}if(k<.002){dol=null;return}
    dol=new THREE.Mesh(new THREE.RingGeometry(.1,SR-.18,64,1,PI/2-k*2*PI,k*2*PI),dolM[r]);dol.position.set(SX,SY,.0);dol.userData.kabuk=1;sc.add(dol)};
  const iy=new THREE.Mesh(new THREE.BoxGeometry(.05,.3,.02),bas("#e0452a"));sc.add(iy);const iyY=yazi("İLK YARI 45 DK",{boy:.26,renk:"#e0452a"});sc.add(iyY);
  const sY=dyazi({boy:.5,renk:"#16213a",gen:7});sY.position.set(SX-1.75,SY+.3,0);sc.add(sY);
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru";const hiz=mod==="son"?3:6;const ac=t*hiz;
    // pedal + bacak
    kol1.position.copy(CR).add(V3(Math.cos(ac)*.1,Math.sin(ac)*.1,.1));kol1.rotation.z=ac+PI/2;kol2.position.copy(CR).add(V3(-Math.cos(ac)*.1,-Math.sin(ac)*.1,-.1));kol2.rotation.z=ac+PI/2;
    bac.forEach((b,i)=>{const aa=ac+i*PI;const F=CR.clone().add(V3(Math.cos(aa)*.19,Math.sin(aa)*.19,b.z));const H=HIP.clone().add(V3(0,0,b.z));const d=F.clone().sub(H);const L2=d.length();const a=.66;const h=Math.sqrt(Math.max(0,a*a-L2*L2/4));const n=V3(-d.y,d.x,0).normalize();if(n.x<0)n.negate();
      const K=H.clone().addScaledVector(d,.5).addScaledVector(n,h);segAyar(b.u,H,K);segAyar(b.a,K,F)});
    let yan=0,led=false,dk=0,dr="o",wv="",av="ESKİ AMPUL · 60 W",iyv=false,sv="",tD=14,tY=.56,tX=.3,yw=PI/2,pt=.12;
    if(mod==="soru"){yan=.5+.5*Math.sin(t*9)*Math.sin(t*2.3);tD=lerp(12,14,eio(o.pu));yw=lerp(1.25,PI/2,eio(o.pu));av=""}
    else if(mod==="guc"){yan=0;const k=eo(sm(.1,.6,o.pu));wv=Math.round(k*60)+" W";av=""}
    else if(mod==="eski"){yan=sm(0,.3,o.pu);wv="60 W"}
    else if(mod==="sure"){yan=1;wv="60 W";dk=sm(.1,.9,o.pu);sv=Math.round(dk*60)+" DK"}
    else if(mod==="mac"){yan=1;wv="";dk=1;sv="60 DK";iyv=true}
    else if(mod==="led"){yan=sm(.2,.5,o.pu);led=true;av="LED · 8,8 W";wv="60 W"}
    else if(mod==="ledsure"){yan=1;led=true;av="LED · 8,8 W";wv="60 W";dr="g";dk=sm(.1,.7,o.pu)*9/60;sv=Math.round(dk*60)+" DK"}
    else if(mod==="sarki"){yan=1;led=true;av="LED · 8,8 W";wv="60 W";dr="g";dk=9/60;sv="9 DK"}
    else{yan=1;led=true;av="";wv="60 W";dr="g";dk=9/60;sv="≈ 9 DK"}
    cam_.scale.setScalar(led?.82:1);ledb.visible=led;tel.visible=!led;cam_.position.y=led?1.82:1.78;
    cam_.material.color=L("#e3e6ec").lerp(L(led?"#ffe066":"#ffc23a"),yan);par.material.opacity=yan*.9;par.position.copy(cam_.position);
    isn.forEach((m,i)=>{m.visible=yan>.4;m.scale.x=.7+.3*yan+Math.sin(t*4+i)*.1});
    aY.visible=!!av;aY.set(av);wY.visible=!!wv;wY.set(wv?"⚡ "+wv:"");
    const sk=dk>0||mod==="sure"||mod==="ledsure";kad_.visible=cer.visible=sk;sc.children.forEach(x=>{});dolAyar(sk?dk:0,dr);if(dol)dol.visible=sk;sY.visible=sk;sY.set(sv);
    iy.visible=iyY.visible=iyv;if(iyv){const a=PI/2-.75*2*PI;iy.position.set(SX+Math.cos(a)*(SR+.12),SY+Math.sin(a)*(SR+.12),.02);iy.rotation.z=a+PI/2;iyY.position.set(SX-1.75,SY-.25,0)}
    orb(c,V3(tX,tY,0),tD,yw,pt)}}};


/* ================= MARS: gün (sol) ve yıl ================= */
function marsTex(){const c=document.createElement("canvas");c.width=1024;c.height=512;const x=c.getContext("2d");x.fillStyle="#c8562a";x.fillRect(0,0,1024,512);
  let s=11;const r=()=>(s=(s*16807)%2147483647)/2147483647;
  for(let i=0;i<260;i++){const px=r()*1024,py=60+r()*392,rr=10+r()*70;x.fillStyle=r()<.55?`rgba(120,40,18,${.18+r()*.3})`:`rgba(232,140,90,${.15+r()*.25})`;x.beginPath();x.ellipse(px,py,rr*1.6,rr*.7,0,0,6.283);x.fill()}
  x.strokeStyle="rgba(95,30,14,.5)";x.lineWidth=7;x.beginPath();x.moveTo(200,262);x.bezierCurveTo(320,250,420,272,600,256);x.stroke();
  x.fillStyle="#f6f1ea";x.fillRect(0,0,1024,34);x.fillRect(0,486,1024,26);for(let i=0;i<40;i++){x.beginPath();x.arc(i*26,34,14,0,PI);x.fill();x.beginPath();x.arc(i*26+13,486,10,PI,2*PI);x.fill()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=8;return t}
function kaydir(c,s){c.updateMatrixWorld();const up=V3(0,1,0).applyQuaternion(c.quaternion);c.position.addScaledVector(up,-s)}
S.mars=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  const dl=new THREE.DirectionalLight(L("#ffffff"),1.6);dl.position.set(4,3,10);sc.add(dl);const amb=new THREE.AmbientLight(L("#40506a"),.6);sc.add(amb);
  const ma=new THREE.Mesh(new THREE.SphereGeometry(1,96,64),new THREE.MeshStandardMaterial({map:marsTex(),roughness:.95,metalness:0}));sc.add(ma);
  const e=dunya(1);sc.add(e);
  const pin=(h)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(.06,16,12),bas(h));return m};const pM=pin("#1580bd"),pE=pin("#e0452a");pM.position.set(0,0,1.02);pE.position.set(0,0,1.02);ma.add(pM);e.add(pE);
  const yE=dyazi({boy:.36,renk:"#1580bd",gen:10}),yM=dyazi({boy:.36,renk:"#e0452a",gen:10}),yU=dyazi({boy:.62,renk:"#16213a",gen:28});sc.add(yE,yM,yU);
  const yE2=dyazi({boy:.36,renk:"#16213a",gen:12}),yM2=dyazi({boy:.36,renk:"#16213a",gen:12});sc.add(yE2,yM2);
  const gn=gunes(.85);sc.add(gn);const RE=3.6,RM=RE*1.52;
  const hl=r=>{const a=[];for(let i=0;i<=200;i++){const q=i/200*2*PI;a.push(V3(Math.cos(q)*r,0,Math.sin(q)*r))}return a};
  const oE=cizgi(hl(RE),"#1580bd",.8,.18),oM=cizgi(hl(RM),"#e0452a",.8,.22);sc.add(oE,oM);
  const lE=olcu(V3(0,0,0),V3(RE,0,0),"1×","#1580bd",{boy:.55,n:V3(0,1,0),yer:V3(0,0,-.45)}),lM=olcu(V3(0,0,0),V3(-RM,0,0),"1,5×","#e0452a",{boy:.55,n:V3(0,1,0),yer:V3(0,0,-.45)});sc.add(lE,lM);
  const izE=cizgi(hl(RE*1.0),"#1580bd",1),izM=cizgi(hl(RM),"#e0452a",1);sc.add(izE,izM);
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru";
    pM.visible=pE.visible=(mod==="gun"||mod==="fark");let yakin=true,tY=0,tD=7.5,yw=PI/2,pt=.12,cs=0;let mx=0,ex=0,mr=1.9,er=1.9,ev=false,mv=true;
    yE.visible=yM.visible=yU.visible=yE2.visible=yM2.visible=false;yU.scale.set(.62*yU.material.map.image.width/yU.material.map.image.height,.62,1);lE.visible=lM.visible=false;
    const gunAci=(saat,per)=>saat/per*2*PI;
    if(mod==="soru"){mr=1.35;tD=lerp(11,9.4,eio(o.pu));ma.rotation.y=t*.25}
    else if(mod==="gun"||mod==="fark"){ev=true;mr=er=.88;mx=1.2;ex=-1.2;tD=9.4;
      // Dünya 24 sa'de, Mars 24,62 sa'de bir tur: aynı saatte Mars geride kalır
      const kk=mod==="gun"?sm(.1,.95,o.pu):1;const gun=mod==="fark"?1+Math.floor(sm(.05,.9,o.pu)*6.999):kk;const saat=kk*24;
      e.rotation.y=gunAci(saat,24);ma.rotation.y=gunAci(saat,24.617);
      yE.visible=yM.visible=yE2.visible=yM2.visible=true;yE.set("DÜNYA");yM.set("MARS");yE2.set("24 SA");yM2.set("24 SA 37 DK");yE.position.set(ex,-1.2,0);yM.position.set(mx,-1.2,0);yE2.position.set(ex,-1.6,0);yM2.position.set(mx,-1.6,0);
      if(mod==="fark"){yU.visible=true;const g=1+Math.floor(sm(.05,.9,o.pu)*6.999);const dk=g*37;yU.set("GÜN "+g+" · +"+(dk>=60?Math.floor(dk/60)+" SA "+(dk%60)+" DK":dk+" DK"));yU.position.set(0,1.45,0);ma.rotation.y=-gunAci(g*37/60,24.617)*1.0+t*.0}}
    else if(mod==="yas"){ev=true;mr=er=.88;mx=1.2;ex=-1.2;tD=9.4;e.rotation.y=t*.3;ma.rotation.y=t*.3;
      yE.visible=yM.visible=true;yE.set("DÜNYA");yM.set("MARS");yE.position.set(ex,-1.2,0);yM.position.set(mx,-1.2,0);
      yE2.visible=yM2.visible=true;const k=sm(.1,.5,o.pu);yE2.set(Math.round(10*k)+" YAŞ");yM2.set((5.3*k).toFixed(1).replace(".",",")+" YAŞ");yE2.position.set(ex,-1.6,0);yM2.position.set(mx,-1.6,0)}
    else if(mod==="son"){mr=1.2;tD=9.4;ma.rotation.y=t*.25}
    else{yakin=false}
    gn.visible=oE.visible=oM.visible=!yakin;izE.visible=izM.visible=!yakin;
    if(yakin){ma.position.set(mx,0,0);ma.scale.setScalar(mr);e.visible=ev;e.position.set(ex,0,0);e.scale.setScalar(er);dl.position.set(4,3,10);amb.intensity=.6;
      orb(c,V3(0,tY,0),tD,yw,pt);kaydir(c,tD*.11)}
    else{// yörünge görünümü (üstten eğik)
      e.visible=true;ma.scale.setScalar(.42);e.scale.setScalar(.38);gn.ayar(t,1);dl.position.set(0,6,0);amb.intensity=.75;
      let fm=0;const A0=PI*.5;
      if(mod==="uzak"){lE.visible=lM.visible=true;lE.ilerle(sm(.05,.45,o.pu));lM.ilerle(sm(.4,.85,o.pu));fm=0;izE.ilerle(0);izM.ilerle(0)}
      else{fm=sm(.08,.92,o.pu);}
      const aM=A0-fm*2*PI,aE=A0-fm*2*PI*(687/365.25);
      ma.position.set(Math.cos(aM)*RM,0,Math.sin(aM)*RM);e.position.set(Math.cos(aE)*RE,0,Math.sin(aE)*RE);ma.rotation.y=t*.5;e.rotation.y=t*.5;
      if(mod!=="uzak"){izM.ilerle(fm);izE.ilerle(Math.min(1,fm*(687/365.25)));izM.rotation.y=-A0+A0;izE.rotation.y=0}
      // iz çizgileri başlangıç açısından (A0) saat yönünün tersine çizilir: döndür
      izE.rotation.y=izM.rotation.y=0;izE.scale.set(1,1,-1);izM.scale.set(1,1,-1);izE.rotation.y=izM.rotation.y=PI;
      yU.visible=mod!=="uzak";yU.position.set(0,0,2.1);yU.scale.multiplyScalar(1.15);
      if(mod==="yil")yU.set("GÜN "+Math.round(fm*687));
      else if(mod==="iki")yU.set("TUR: DÜNYA "+(fm*1.881).toFixed(2).replace(".",",")+" · MARS "+fm.toFixed(2).replace(".",","));
      else if(mod==="sol")yU.set("SOL "+Math.round(fm*669));
      orb(c,V3(0,0,0),26,PI/2,1.0);kaydir(c,26*.085)}
  }}};

/* ================= TOZLU PANEL: kirlenme kaybı ================= */
function tozTex(){const c=document.createElement("canvas");c.width=256;c.height=512;const x=c.getContext("2d");x.fillStyle="rgba(170,135,95,.42)";x.fillRect(0,0,256,512);
  let q=7;const r=()=>(q=(q*16807)%2147483647)/2147483647;for(let i=0;i<2600;i++){x.fillStyle=`rgba(${90+r()*60},${60+r()*40},${30+r()*30},${.3+r()*.5})`;const z=1+r()*3;x.fillRect(r()*256,r()*512,z,z)}
  for(let i=0;i<9;i++){x.fillStyle="rgba(250,248,240,.9)";x.beginPath();x.ellipse(r()*256,r()*512,4+r()*6,3+r()*5,r()*3,0,6.283);x.fill()}
  for(let i=0;i<30;i++){x.fillStyle="rgba(230,200,60,.6)";x.beginPath();x.arc(r()*256,r()*512,2,0,6.283);x.fill()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.toz=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.4,"#6FE3FF",1.6);const pn=panel();sc.add(pn);
  const zar=new THREE.Mesh(new THREE.PlaneGeometry(1.1,2.25),new THREE.MeshBasicMaterial({map:tozTex(),transparent:true,opacity:0,depthWrite:false}));zar.position.z=.03;zar.userData.kabuk=1;pn.add(zar);
  const sun=spr("#ffe2a8",6,0);sun.position.set(-6,8,4);sc.add(sun);
  const NI=500,ip=pts(NI,.07);sc.add(ip);const IP=ip.geometry.attributes.position.array,IC=ip.geometry.attributes.color.array;const ID=[];for(let i=0;i<NI;i++)ID.push([rnd(),rnd(),rnd(),rnd()<.12]);
  const tel=[];for(let i=0;i<4;i++){const t=telefon();t.scale.setScalar(.5);sc.add(t);tel.push(t)}
  const tk=new THREE.Group();sc.add(tk);const kare=[];const kG=new THREE.PlaneGeometry(.11,.11);for(let i=0;i<365;i++){const m=new THREE.Mesh(kG,new THREE.MeshBasicMaterial({color:L("#f0a020")}));m.userData.kabuk=1;m.position.set((i%19)*.13-1.17,1.25-Math.floor(i/19)*.13,0);tk.add(m);kare.push(m)}
  const rb=new THREE.Group();const rg=new THREE.Mesh(new THREE.BoxGeometry(1.3,.12,.14),std("#e0452a",.2,.5));const fr=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,1.25,12),std("#1580bd",.1,.6));fr.rotation.z=PI/2;fr.position.set(0,-.1,.06);rb.add(rg,fr);pn.add(rb);
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru";
    let tozk=0,ik=0,tv=0,tkv=0,rbv=false,rbk=0,pY=1.75,rx=0,ry=0,cD=8.4,cY=1.0,yaw=1.57,pit=.1;
    if(mod==="soru"){ry=Math.sin(t*.5)*.5;tozk=sm(.3,.9,o.pu)*.6;cD=lerp(9.5,8.4,eio(o.pu))}
    else if(mod==="uret"){tozk=0;ik=1;rx=-.5;tv=sm(.3,.7,o.pu)}
    else if(mod==="toz"){tozk=sm(.05,.85,o.pu);ry=.15;rx=-.15}
    else if(mod==="isin"){tozk=1;ik=1;rx=-.5}
    else if(mod==="takvim"){tozk=1;tkv=1;pY=-5}
    else if(mod==="telefon"){tozk=1;tv=1;rx=0}
    else if(mod==="yil"){tozk=1;tv=1;rx=0}
    else if(mod==="robot"){rbv=true;rbk=sm(.15,.85,o.pu);tozk=1;rx=0}
    else{tozk=0;rx=0;ry=Math.sin(t*.5)*.4}
    pn.position.set(0,pY+Math.sin(t*1.2)*.03,0);pn.rotation.set(rx,ry,0);pn.visible=!tkv;
    // toz örtüsü: robot yukarıdan aşağı temizler (örtü yalnız robotun altında kalır)
    const sY=1.125-rbk*2.25;const hz=rbv?Math.max(.001,sY+1.125):2.25;zar.scale.y=hz/2.25;zar.position.y=rbv?(sY-1.125)/2:0;
    zar.material.map.repeat.set(1,hz/2.25);zar.material.map.offset.set(0,0);zar.material.opacity=tozk*.85;zar.visible=tozk>0.01&&hz>.01;
    rb.visible=rbv;rb.position.set(0,sY,.06);fr.rotation.x=t*12;
    // ışınlar: bir kısmı tozda durur
    sun.material.opacity=.9*ik;ip.visible=ik>0;
    if(ik>0){pn.updateMatrixWorld(true);const n=V3(0,0,1).applyEuler(pn.rotation),up=V3(0,1,0).applyEuler(pn.rotation),rt=V3(1,0,0).applyEuler(pn.rotation);
      for(let i=0;i<NI;i++){const[a,b,ph,dur]=ID[i];const q=(t*.55+ph)%1;const hit=pn.position.clone().addScaledVector(rt,(a-.5)*1.0).addScaledVector(up,(b-.5)*2.1).addScaledVector(n,.06);let x;const durdu=dur&&tozk>.5;
        if(q<.5){x=sun.position.clone().lerp(hit,q/.5);IC.set([.9,.76,.5],i*3)}
        else if(durdu){x=hit.clone().addScaledVector(n,.02);const f=1-(q-.5)*2;IC.set([.7*f,.45*f,.2*f],i*3)}
        else{x=hit.clone().addScaledVector(n,-.06);IC.set([0,0,0],i*3)}
        IP.set([x.x,x.y,x.z],i*3)}ip.geometry.attributes.position.needsUpdate=ip.geometry.attributes.color.needsUpdate=true}
    // telefonlar: panelin iki yanında
    tel.forEach((ph,i)=>{ph.visible=tv>0;const sag=i>=2;const j=i%2;ph.position.set((sag?1.25:-1.25),pY+.55-j*1.1+.06*Math.sin(t*1.5+i),.3);ph.rotation.set(0,sag?-.35:.35,0);ph.scale.setScalar(.42*eo(tv));
      const dolu=mod==="uret";ph.ekran.ciz(dolu?.9:.12,dolu?"":"TOZ")});
    // takvim: 11–18 gün gri
    tk.visible=tkv>0;tk.position.set(0,1.6,0);tk.scale.setScalar(.78);if(tkv){const g=Math.round(lerp(0,18,sm(.2,.8,o.pu)));kare.forEach((m,i)=>{m.material.color=L(i>=365-g?(i>=365-11?"#5a5f6b":"#9aa0ad"):"#f0a020")})}
    if(tkv){cD=7.6;cY=.6;pit=.04}
    orb(c,V3(0,cY,0),cD,yaw,pit);kaydir(c,cD*.0)}}};


/* ================= GÜNEŞ'E UÇAKLA: 150 milyon km ÷ 900 km/sa ≈ 19 yıl; Parker sondası ≈ 9 gün ================= */
function ucakM(){const g=new THREE.Group();const b=std("#eef1f6",.1,.4),m=std("#1580bd",.2,.4);
  const gv=new THREE.Mesh(new THREE.CylinderGeometry(.13,.13,1.3,16),b);g.add(gv);
  const bu=new THREE.Mesh(new THREE.ConeGeometry(.13,.36,16),b);bu.position.y=.83;g.add(bu);
  const kn=new THREE.Mesh(new THREE.BoxGeometry(1.6,.3,.04),m);kn.position.y=.08;g.add(kn);
  const ku=new THREE.Mesh(new THREE.BoxGeometry(.62,.15,.03),m);ku.position.y=-.55;g.add(ku);
  const dk=new THREE.Mesh(new THREE.BoxGeometry(.03,.26,.3),m);dk.position.set(0,-.52,-.15);g.add(dk);return g}
function sondaM(){const g=new THREE.Group();const k=new THREE.Mesh(new THREE.CylinderGeometry(.46,.46,.07,32),std("#eef1f6",.1,.5));k.position.y=.4;g.add(k);
  const gv=new THREE.Mesh(new THREE.BoxGeometry(.34,.5,.34),std("#d9ab30",.6,.35));g.add(gv);
  const pn=new THREE.Mesh(new THREE.BoxGeometry(1.0,.12,.02),std("#16264f",.3,.3));pn.position.y=-.05;g.add(pn);return g}
S.ucak=()=>{const sc=new THREE.Scene();const c=cam(50);uzay(sc);const SY=6.2,EY=-6,GR=1.5,ER=.7;
  const g=gunes(GR);g.position.y=SY;sc.add(g);const e=dunya(ER);e.position.y=EY;sc.add(e);
  const ay=new THREE.Mesh(new THREE.SphereGeometry(.2,32,24),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.95,metalness:0}));ay.position.set(1.2,EY+.3,0);sc.add(ay);
  const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(2,8,6);sc.add(dl);sc.add(new THREE.AmbientLight(L("#40506a"),.55));
  const Y0=EY+ER+.15,Y1=SY-GR-.25;const yer=f=>lerp(Y0,Y1,f);
  const yol=cizgi([V3(0,Y0,0),V3(0,Y1,0)],"#1580bd",.6,.22);sc.add(yol);
  const olc=olcu(V3(2.1,EY,0),V3(2.1,SY,0),"150 MİLYON KM","#F2C46B",{boy:1.0,yer:V3(.3,0,0),cent:.3});olc.children[3].center.set(0,.5);sc.add(olc);
  const ayY=yazi("≈ 390 × AY YOLU",{boy:.6,renk:"#1580bd"});ayY.position.set(-2.6,.2,0);sc.add(ayY);
  const ayE=yazi("AY",{boy:.42,renk:"#16213a"});ayE.position.set(1.75,EY+.3,0);sc.add(ayE);
  const uc=ucakM();uc.scale.setScalar(1.25);sc.add(uc);
  const sa=dyazi({boy:1.6,renk:"#e0452a",sol:true,gen:14});sc.add(sa);
  const hz=dyazi({boy:.6,renk:"#1580bd",gen:12});sc.add(hz);
  const atm=new THREE.Mesh(new THREE.TorusGeometry(ER*2.2,.03,8,96),bas("#1580bd",{transparent:true,opacity:0}));atm.position.y=EY;sc.add(atm);
  const hy=yazi("HAVA YOK!",{boy:.75,renk:"#e0452a"});sc.add(hy);const at=yazi("ATMOSFER",{boy:.35,renk:"#1580bd"});at.position.set(-1.9,EY+1.25,0);sc.add(at);
  const so=sondaM();so.scale.setScalar(1.1);so.rotation.x=.45;sc.add(so);const SX=-1.1;
  const iz=[];for(let i=0;i<14;i++){const s=spr("#f2c46b",.55-i*.025,0);sc.add(s);iz.push(s)}
  const sy=dyazi({boy:1.4,renk:"#de8400",gen:14});const sp=dyazi({boy:.6,renk:"#de8400",gen:14});sc.add(sp);sc.add(sy);
  const P={tam:{x:0,y:-5.4,d:47,w:1.57,p:.05},bas:{x:0,y:-6.6,d:58,w:1.57,p:.05},yakin:{x:0,y:-7.1,d:13,w:1.57,p:.08},ucak:{x:0,y:-6.4,d:11,w:1.57,p:.06}};
  const poz=m=>m==="soru"?P.tam:(m==="hiz"||m==="hava")?P.yakin:m==="parker"?P.ucak:P.tam;
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru";e.ayar(t,{rot:2.4});ay.rotation.y=.6;
    let f=0,yaz="",hzt="",hav=false,sv=false,sf=0,syz="",ok=0,ayv=0;
    if(mod==="soru"){f=0}
    else if(mod==="mesafe"){ok=sm(.05,.6,o.pu);ayv=sm(.55,.75,o.pu)}
    else if(mod==="hiz"){f=.012*eio(sm(.1,1,o.pu));hzt="900 KM/SA"}
    else if(mod==="saat"){f=lerp(.012,.3,sm(.05,.95,o.pu));yaz=Math.round(f*166667).toLocaleString("tr-TR")+" SAAT"}
    else if(mod==="gun"){f=lerp(.3,.6,sm(.05,.95,o.pu));yaz="GÜN "+Math.round(f*6944).toLocaleString("tr-TR")}
    else if(mod==="yil"){f=lerp(.6,.97,eio(sm(.05,.9,o.pu)));yaz="YIL "+(f*19.0).toFixed(1).replace(".",",")}
    else if(mod==="hava"){hav=true}
    else if(mod==="parker"){f=0;sv=true;sf=0;syz="692.000 KM/SA"}
    else if(mod==="hizli"){f=.03;sv=true;sf=eio(sm(.1,.8,o.pu));syz="GÜN "+Math.round(sf*9)}
    else{f=.5;yaz="≈ 19 YIL";sv=true;sf=1;syz="≈ 9 GÜN"}
    olc.ilerle(mod==="mesafe"?ok:(mod==="son"?1:0));olc.visible=mod==="mesafe";ayY.material.opacity=ayv;ayE.material.opacity=mod==="mesafe"?1:0;
    // uçak
    const y=yer(f);uc.position.set(0,y,0);uc.rotation.set(0,0,0);uc.visible=mod!=="parker";
    if(hav){const k=sm(.15,.9,o.pu);uc.position.set(lerp(.2,1.6,k),Y0+lerp(.5,1.0,k),0);uc.rotation.z=-k*3.6;uc.rotation.y=k*1.2;uc.scale.setScalar(.8)}else uc.scale.setScalar(1.25);
    sa.visible=!!yaz;sa.set(yaz);sa.position.set(.9,y+.1,0);
    hz.visible=!!hzt;hz.set(hzt);hz.position.set(0,y+1.45,0);
    atm.material.opacity=hav?.7:0;atm.scale.setScalar(1);at.material.opacity=hav?1:0;hy.material.opacity=hav?sm(.3,.45,o.pu):0;hy.position.set(-.6,Y0+1.2,0);
    // sonda
    so.visible=sv;const sy_=yer(sf);so.position.set(SX,sy_,0);so.rotation.z=mod==="parker"?Math.sin(t*30)*.03:0;
    const iza=mod==="parker"?.8:(mod==="hizli"&&sf>.01&&sf<.99?1:0);iz.forEach((s,i)=>{s.position.set(SX,sy_-.5-i*(mod==="parker"?.12:.35),0);s.material.opacity=iza*(1-i/14)});
    const pk=mod==="parker";sp.visible=false;sp.set(syz);sp.position.set(-.3,Y0+2.05,0);if(pk){so.position.set(-1.5,Y0+.9,0);iz.forEach((s,i)=>s.position.set(-1.5,Y0+.4-i*.1,0))}
    sy.visible=sv&&!pk;sy.set(syz);sy.position.set(mod==="son"?-3.6:SX-3.0,mod==="son"?sy_-1.8:sy_+.2,0);
    // kamera: önceki parçanın pozundan akar
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):"soru";let A=poz(on),B=poz(mod);if(mod==="soru"){A=P.bas;B=P.tam}
    const k=mod==="soru"?eio(sm(.25,1,o.pu)):eio(sm(0,.3,o.pu));const dd=lerp(A.d,B.d,k);
    [sa,sy].forEach(x=>{if(!x.userData.s0)x.userData.s0=x.scale.clone();x.scale.set(x.userData.s0.x*dd/47,x.userData.s0.y*dd/47,1)});
    orb(c,V3(lerp(A.x,B.x,k),lerp(A.y,B.y,k),0),dd,lerp(A.w,B.w,k)+Math.sin(t*.2)*.05,lerp(A.p,B.p,k))}}};

/* ================= TRAFO UĞULTUSU: demir çekirdek her turda 2 kez uzar → 50 Hz × 2 = 100 Hz ================= */
S.trafo=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const W=3.0,H=3.0,T=.45,D=.7,NL=6,CY=1.85;const cek=new THREE.Group();cek.position.y=CY;sc.add(cek);const sac=std("#8a93a3",.6,.45);
  const pe=(w,h,x,y)=>{for(let i=0;i<NL;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,D/NL*.86),sac);m.position.set(x,y,-D/2+(i+.5)*D/NL);cek.add(m)}};
  pe(T,H-2*T,-W/2+T/2,0);pe(T,H-2*T,W/2-T/2,0);pe(W,T,0,H/2-T/2);pe(W,T,0,-H/2+T/2);
  const bak=std("#c8742a",.55,.35,{transparent:true,opacity:1});const bob=[];
  [-1,1].forEach(s=>{const b=new THREE.Group();const cy=new THREE.Mesh(new THREE.CylinderGeometry(.6,.6,1.6,32,1,true),bak);b.add(cy);
    for(let i=0;i<7;i++){const r=new THREE.Mesh(new THREE.TorusGeometry(.61,.018,6,40),bas("#7a3e12",{transparent:true,opacity:1}));r.rotation.x=PI/2;r.position.y=-.7+i*.233;b.add(r)}
    b.position.set(s*(W/2-T/2),CY,0);sc.add(b);bob.push(b)});
  const taban=new THREE.Mesh(new THREE.BoxGeometry(W+.9,.25,D+.8),std("#3a4152",.3,.6));taban.position.y=.125;sc.add(taban);
  const halk=[];for(let i=0;i<4;i++){const r=new THREE.Mesh(new THREE.TorusGeometry(1,.025,8,120),bas("#de8400",{transparent:true,opacity:0}));r.position.set(0,CY,.5);sc.add(r);halk.push(r)}
  const e1=yazi("DEMİR ÇEKİRDEK",{boy:.38,renk:"#16213a"});e1.position.set(0,CY+H/2+.45,0);sc.add(e1);
  const e2=yazi("BOBİN",{boy:.34,renk:"#de8400"});e2.position.set(-W/2-.95,CY+.95,0);sc.add(e2);
  const ab=yazi("abartılı gösterim",{boy:.36,renk:"#5a6170"});ab.position.set(0,CY+H/2+.95,0);sc.add(ab);
  const hzY=dyazi({boy:.75,renk:"#e0452a",gen:9});hzY.position.set(0,CY+H/2+.35,0);sc.add(hzY);
  // yan alan (GX): grafik / saç / piyano
  const GX=14,GY=1.9;
  const gr=new THREE.Group();gr.position.set(GX,GY,0);sc.add(gr);const N=240,X0=-2.3,X1=2.3;
  const ak=[],by=[];for(let i=0;i<=N;i++){const u=i/N;const x=lerp(X0,X1,u);const s=Math.sin(u*2*PI*2);ak.push(V3(x,1.3+.55*s,0));by.push(V3(x,-.5+.9*s*s,0))}
  const akL=cizgi(ak,"#1580bd",1);const byL=cizgi(by,"#e0452a",1);gr.add(akL,byL);
  gr.add(cizgi([V3(X0,1.3,0),V3(X1,1.3,0)],"#9aa0ad",1),cizgi([V3(X0,-.5,0),V3(X1,-.5,0)],"#9aa0ad",1));
  const gA=yazi("AKIM",{boy:.36,renk:"#1580bd"});gA.position.set(X0-.15,2.1,0);gA.center.set(0,.5);gr.add(gA);
  const gB=yazi("ÇEKİRDEĞİN BOYU",{boy:.36,renk:"#e0452a"});gB.position.set(X0-.15,.6,0);gB.center.set(0,.5);gr.add(gB);
  const t1=yazi("1 TUR",{boy:.32,renk:"#16213a"});t1.position.set(lerp(X0,X1,.25),2.1,0);gr.add(t1);
  const tep=[];for(let i=0;i<4;i++){const u=(i*2+1)/8;const s=spr("#e0452a",.5,0);s.position.set(lerp(X0,X1,u),.4,0);gr.add(s);const k=cizgi([V3(lerp(X0,X1,u),1.85,0),V3(lerp(X0,X1,u),.4,0)],"#e0452a",.6,.08);k.material.opacity=0;gr.add(k);tep.push([s,k,u])}
  const m1=spr("#1580bd",.45,0),m2=spr("#e0452a",.45,0);gr.add(m1,m2);
  const sac_=new THREE.Group();sac_.position.set(GX,GY+.35,0);sc.add(sac_);
  const kil=new THREE.Mesh(new THREE.CylinderGeometry(.85,.85,4.2,40),std("#6b4a2b",0,.7));kil.rotation.z=PI/2;kil.position.y=.5;sac_.add(kil);
  const mik=new THREE.Mesh(new THREE.BoxGeometry(4.2,.1,.1),bas("#e0452a"));mik.position.y=-.75;sac_.add(mik);
  const sY1=yazi("SAÇ TELİ ≥ 17 µm",{boy:.38,renk:"#6b4a2b"});sY1.position.set(0,1.75,0);sac_.add(sY1);
  const sY2=yazi("1 µm · DEMİRİN UZAMASI (1 m'de)",{boy:.3,renk:"#e0452a"});sY2.position.set(0,-1.15,0);sac_.add(sY2);
  const pi_=new THREE.Group();pi_.position.set(GX,GY+.3,0);sc.add(pi_);const tus=[];
  for(let i=0;i<8;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.54,2.2,.3),std(i===4?"#f0a020":"#fbfbf8",0,.5));m.position.set((i-3.5)*.58,0,0);pi_.add(m);tus.push(m)}
  [0,1,3,4,5].forEach(i=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.32,1.3,.36),std("#1b2233",0,.5));m.position.set((i-3.5)*.58+.29,.45,.1);pi_.add(m)});
  const pY=yazi("SOL ≈ 98 Hz",{boy:.45,renk:"#de8400"});pY.position.set(.0,1.65,0);pi_.add(pY);
  const P={cek:{x:0,y:CY-1.45,d:16.5,w:1.3,p:.12},yan:{x:GX,y:GY-.63,d:11.5,w:1.57,p:.04}};
  const YAN={frekans:1,olcu:1,iki:1,nota:1};const poz=m=>YAN[m]?P.yan:P.cek;
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru";
    // çekirdek titreşimi (boy ∝ sin²): yavaş modda görünür, uğultu modunda hızlı
    let fv=0,amp=0,ses=0,hz="",bobOp=1,e1v=0,e2v=0,abv=0;
    if(mod==="soru"){fv=9;amp=.012;ses=.7}
    else if(mod==="cekirdek"){bobOp=lerp(1,.18,sm(.1,.5,o.pu));e1v=sm(.3,.5,o.pu);e2v=sm(.05,.25,o.pu)}
    else if(mod==="uzama"){bobOp=.18;fv=.55;amp=.05;e1v=1;abv=sm(.2,.4,o.pu)}
    else if(mod==="hesap"){fv=9;amp=.012;ses=1;hz="100 Hz"}
    else if(mod==="abd"){fv=11;amp=.012;ses=1;hz="120 Hz"}
    else if(mod==="son"){fv=9;amp=.012;ses=1;hz="100 Hz"}
    const s=Math.sin(t*2*PI*fv/2);const uz=1+amp*s*s;cek.scale.set(uz,uz,1);
    bak.opacity=bobOp;bob.forEach(b=>b.children.forEach((x,i)=>{if(i)x.material.opacity=bobOp}));
    e1.material.opacity=e1v;e2.material.opacity=e2v;ab.material.opacity=abv;hzY.visible=!!hz;hzY.set(hz);
    halk.forEach((r,i)=>{const ph=((t*(mod==="abd"?.75:.6))+i/4)%1;r.scale.setScalar(2.3+ph*1.9);r.material.opacity=ses*(1-ph)*.6});
    // yan alan
    gr.visible=mod==="frekans"||mod==="iki";sac_.visible=mod==="olcu";pi_.visible=mod==="nota";
    if(gr.visible){const ik=mod==="iki";const dr=ik?1:sm(.1,.85,o.pu);akL.ilerle(dr);byL.ilerle(ik?sm(.1,.8,o.pu):0);byL.visible=gB.visible=ik;t1.material.opacity=ik?0:sm(.5,.7,o.pu);
      const u=ik?sm(.1,.8,o.pu):dr;const x=lerp(X0,X1,u),sn=Math.sin(u*2*PI*2);m1.position.set(x,1.3+.55*sn,0);m1.material.opacity=1;m2.position.set(x,-.5+.9*sn*sn,0);m2.material.opacity=ik?1:0;
      tep.forEach(([sp,k,uu])=>{const on=ik&&u>=uu;sp.material.opacity=on?1:0;k.material.opacity=on?.6:0})}
    if(sac_.visible){mik.scale.x=sm(.3,.6,o.pu)+.001;sY2.material.opacity=sm(.45,.65,o.pu)}
    if(pi_.visible){tus[4].position.z=-.08*sm(.2,.35,o.pu)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):"soru";const A=poz(on),B=poz(mod);const k=A.x!==B.x?1:eio(sm(0,.3,o.pu));
    const yw=lerp(A.w,B.w,k)+(B===P.cek?Math.sin(t*.25)*.08:0);
    orb(c,V3(lerp(A.x,B.x,k),lerp(A.y,B.y,k),0),lerp(A.d,B.d,k),yw,lerp(A.p,B.p,k))}}};


/* ---------- KİLİT: Ay neden hep aynı yüzünü gösterir (kütleçekim kilidi) ---------- */
S.kilit=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const R=6.2,ER=1.7,MR=.95;
  const e=dunya(ER);sc.add(e);const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(6,5,9);sc.add(dl);sc.add(new THREE.AmbientLight(L("#5a6a88"),.75));
  const yr=[];for(let i=0;i<=240;i++){const a=i/240*2*PI;yr.push(V3(Math.cos(a)*R,0,Math.sin(a)*R))}const yol=cizgi(yr,"#1580bd",.55,.25);sc.add(yol);
  const yol2=cizgi(yr,"#e0452a",1);sc.add(yol2);
  const aym=new THREE.MeshStandardMaterial({map:ayTex(),roughness:.95,metalness:0});const sg=new THREE.SphereGeometry(MR,64,48);
  const yuzM=bas("#e0452a");const isaretli=()=>{const m=new THREE.Mesh(sg,aym);const y=new THREE.Mesh(new THREE.CylinderGeometry(.34,.34,.08,32),yuzM);y.rotation.z=-PI/2;y.position.x=MR*.97;m.add(y);
    const k=new THREE.Mesh(new THREE.ConeGeometry(.16,.42,16),yuzM);k.rotation.z=-PI/2;k.position.x=MR+.32;m.add(k);return m};
  const ayG=new THREE.Group();sc.add(ayG);const sek=new THREE.Group();ayG.add(sek);const ay=isaretli();sek.add(ay);
  const bak=new THREE.Mesh(new THREE.CylinderGeometry(.035,.035,1,8),bas("#e0452a",{transparent:true,opacity:.6}));sc.add(bak);
  const eks=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,3.4,8),bas("#16213a"));ayG.add(eks);
  const don=new THREE.Mesh(new THREE.TorusGeometry(MR*1.45,.045,8,80,PI*1.6),bas("#de8400",{transparent:true,opacity:0}));don.rotation.x=PI/2;ayG.add(don);
  const donU=new THREE.Mesh(new THREE.ConeGeometry(.16,.4,16),bas("#de8400",{transparent:true,opacity:0}));don.add(donU);donU.position.set(Math.cos(PI*1.6)*MR*1.45,Math.sin(PI*1.6)*MR*1.45,0);donU.rotation.z=PI*1.6;
  const hay=[];for(let i=0;i<3;i++){const m=isaretli();m.traverse(x=>{if(x.material){x.material=x.material.clone();x.material.transparent=true;x.material.opacity=0}});m.scale.setScalar(.7);sc.add(m);hay.push(m)}
  const sa=dyazi({boy:.85,renk:"#e0452a",gen:10});sc.add(sa);
  const etk={};const ety=(k,t,r)=>{const y=yazi(t,{boy:.55,renk:r||"#16213a"});y.material.opacity=0;sc.add(y);etk[k]=y};
  ety("eks","KENDİ EKSENİ","#de8400");ety("abr","abartılı gösterim","#5a6170");etk.abr.scale.multiplyScalar(.8);ety("fren","FREN","#e0452a");ety("kilit","KİLİTLİ ✓","#1580bd");ety("tur","1 TUR = 1 DÖNÜŞ","#16213a");ety("dun","DÜNYA","#1580bd");
  // pizza: 10 dilim, 5 mavi + 1 turuncu (yalpalama payı)
  const piz=new THREE.Group();sc.add(piz);const dil=[];for(let i=0;i<10;i++){const m=new THREE.Mesh(new THREE.CircleGeometry(1,24,PI/2-i*PI/5-PI/5*.96,PI/5*.92),bas("#c9ccd3",{transparent:true,opacity:0}));piz.add(m);dil.push(m)}
  
  const DEL={tur:2*PI,eksen:PI*.5};const GEN={soru:1,tur:1,masa:1,kilit:1,son:1};
  const teta=o=>{let s=0;for(let i=0;i<o.pi;i++){const m=o.pp[i].mod;s+=DEL[m]||0}const m=o.p.mod;const f=m==="tur"?eio(sm(.08,.9,o.pu)):m==="eksen"?eio(sm(.15,.85,o.pu)):0;return [-.4+o.bt*.05+s+(DEL[m]||0)*f,-.4+(o.bt-o.pt)*.05+s]};
  const tq=cam(46);const yanY=(mp,yw)=>{const r=V3(-Math.sin(yw),0,Math.cos(yw));const ed=mp.clone().multiplyScalar(-1);return ed.dot(r)>0?-1:1};
  const poz=(mod,mp,th0,ru)=>{let tg,d,yw,pt,ky=.115;
    if(GEN[mod]){tg=V3(0,0,0);d=31;yw=.9+ru*.15;pt=.82;ky=mod==="soru"?.04:.085}
    else if(mod==="yuzde"){d=11.5;yw=Math.atan2(-mp.z,-mp.x)+1.0;pt=.22;const r=V3(-Math.sin(yw),0,Math.cos(yw));tg=mp.clone().addScaledVector(r,1.1*yanY(mp,yw))}
    else if(mod==="eksen"){tg=mp.clone();d=12;yw=th0+1.0;pt=.42}
    else{tg=mp.clone();d=12.5;yw=Math.atan2(mp.z,mp.x)+1.15;pt=.38}
    return{tg,d,yw,pt,ky}};
  return{sc,c,bl:[.7,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru";e.ayar(t,{rot:1});
    const [th,th0]=teta(o);const mp=V3(Math.cos(th)*R,0,Math.sin(th)*R);ayG.position.copy(mp);
    let spin=0,sis=1,ofs=0;
    if(mod==="siskin")sis=lerp(1,1.32,eio(sm(.2,.7,o.pu)));
    if(mod==="fren"){sis=1.32;spin=6*PI*(1-Math.pow(1-o.pu,2));ofs=.45*(1-sm(.1,.95,o.pu))}
    if(mod==="kilit")sis=lerp(1.32,1,eio(sm(0,.5,o.pu)));
    if(mod==="yuzde")ofs=.15*Math.sin(t*2.4);
    sek.rotation.y=PI-th+ofs;sek.scale.set(sis,1/Math.sqrt(sis),1/Math.sqrt(sis));ay.rotation.y=spin-ofs*(mod==="fren"?1:0);
    // bakış çizgisi
    const yz=V3(1,0,0).applyQuaternion(ay.getWorldQuaternion(new THREE.Quaternion()));const a0=mp.clone().addScaledVector(yz,MR+.6);const b0=mp.clone().multiplyScalar(ER/R*1.15);
    segAyar(bak,a0,b0);bak.visible=GEN[mod]||mod==="kilit";bak.material.opacity=mod==="soru"?.35+.25*Math.sin(t*3):.6;
    yol.material.opacity=GEN[mod]?.55:.25;yol2.visible=mod==="tur";if(mod==="tur"){const f=eio(sm(.08,.9,o.pu));yol2.ilerle(1);const n=240,st=Math.floor((((th0%(2*PI))+2*PI)%(2*PI))/(2*PI)*n);
      const P=[];for(let i=0;i<=Math.ceil(n*f);i++){const a=th0+i/n*2*PI;P.push(V3(Math.cos(a)*R,.02,Math.sin(a)*R))}yol2.geometry.setFromPoints(P.length>1?P:[mp,mp]);
      sa.visible=true;sa.set("GÜN "+(27.3*f).toFixed(1).replace(".",","));sa.position.copy(mp).add(V3(0,2.0,0))}else sa.visible=false;
    eks.visible=mod==="eksen";const dv=mod==="eksen"?sm(.05,.25,o.pu):0;don.material.opacity=dv;donU.material.opacity=dv;don.rotation.z=th*.5;
    // hayalet konumlar (masa)
    hay.forEach((m,i)=>{const a=th+i*PI/2+PI/2;const v=mod==="masa"?sm(.1+i*.17,.22+i*.17,o.pu):0;m.position.set(Math.cos(a)*R,0,Math.sin(a)*R);m.rotation.y=PI-a;m.traverse(x=>{if(x.material)x.material.opacity=v*.85});m.visible=v>.01});
    const g=(k,v,p)=>{etk[k].material.opacity=v;if(p)etk[k].position.copy(p)};
    g("eks",0);g("abr",mod==="siskin"?sm(.3,.5,o.pu):0,mp.clone().add(V3(0,-1.7,0)));g("fren",0);
    g("kilit",mod==="kilit"?sm(.3,.5,o.pu):0,mp.clone().add(V3(0,2.1,0)));g("tur",mod==="masa"?sm(.75,.9,o.pu):0,V3(0,3.4,0));g("dun",GEN[mod]?.9:0,V3(0,-ER-.9,0));
    // pizza
    const pv=mod==="yuzde";piz.visible=pv;
    // kamera
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,mp,th0,0),B=poz(mod,mp,th0,o.pu);const k=eio(sm(0,.3,o.pu));
    let dy=B.yw-A.yw;dy=Math.atan2(Math.sin(dy),Math.cos(dy));const D=lerp(A.d,B.d,k);orb(c,A.tg.clone().lerp(B.tg,k),D,A.yw+dy*k,lerp(A.pt,B.pt,k));kaydir(c,D*lerp(A.ky,B.ky,k));
    if(pv){c.updateMatrixWorld();const r=V3(1,0,0).applyQuaternion(c.quaternion);piz.position.copy(mp).addScaledVector(r,-2.3*yanY(mp,B.yw));piz.quaternion.copy(c.quaternion);
      dil.forEach((m,i)=>{const on=i<5?sm(.15+i*.04,.2+i*.04,o.pu):i===5?sm(.5,.6,o.pu):sm(.1,.2,o.pu);m.material.color=L(i<5?"#1580bd":i===5?"#de8400":"#c9ccd3");m.material.opacity=i<6?on:on*.9})}}}};

/* ---------- BARAJ: tek türbinden saniyede kaç ton su (Atatürk HES, şematik kesit) ---------- */
S.baraj=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.2,"#6FE3FF",1.2);const ZF=2.7,HW=7.55;
  const su=std("#3d8fd1",.1,.3,{transparent:true,opacity:.6});
  const hz=new THREE.Mesh(new THREE.BoxGeometry(3.2,HW,5),su);hz.position.set(-4.6,HW/2,0);sc.add(hz);
  const sh=new THREE.Shape();sh.moveTo(-3,0);sh.lineTo(3.2,0);sh.lineTo(-1.6,8.1);sh.lineTo(-3,8.1);sh.lineTo(-3,0);
  const gv=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:5,bevelEnabled:false}),std("#bdb6a8",0,.85));gv.position.z=-2.5;sc.add(gv);
  const ks=new THREE.Mesh(new THREE.ShapeGeometry(sh),bas("#d9d3c6"));ks.position.z=2.52;sc.add(ks);
  const egri=new THREE.CatmullRomCurve3([V3(-3.2,4.4,ZF),V3(-1.4,3.2,ZF),V3(1.4,1.35,ZF),V3(3.6,1.0,ZF)]);
  const boru=new THREE.Mesh(new THREE.TubeGeometry(egri,64,.36,16),std("#8a93a3",.4,.5,{transparent:true,opacity:.45}));sc.add(boru);
  const sant=new THREE.Mesh(new THREE.BoxGeometry(2.6,2.8,5),std("#eef1f6",0,.7));sant.position.set(4.6,1.4,0);sc.add(sant);
  const tr=new THREE.Group();tr.position.set(4.3,1.0,ZF+.05);sc.add(tr);const tm=std("#de8400",.4,.4);
  tr.add(new THREE.Mesh(new THREE.TorusGeometry(.95,.08,8,48),std("#5a6170",.4,.5)));const kanat=new THREE.Group();tr.add(kanat);
  kanat.add(new THREE.Mesh(new THREE.CylinderGeometry(.22,.22,.3,20).rotateX(PI/2),tm));for(let i=0;i<9;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(.66,.13,.12),tm);b.position.set(Math.cos(i/9*2*PI)*.5,Math.sin(i/9*2*PI)*.5,0);b.rotation.z=i/9*2*PI+.5;kanat.add(b)}
  const nehir=new THREE.Mesh(new THREE.BoxGeometry(2.6,.3,5),su);nehir.position.set(7.2,.15,0);sc.add(nehir);
  const N=420,ps=pts(N,.75);sc.add(ps);const PP=ps.geometry.attributes.position.array,PC=ps.geometry.attributes.color.array;const ph=[];for(let i=0;i<N;i++)ph.push([rnd(),rnd()-.5,rnd()-.5]);
  const sv=cizgi([V3(-3,HW,ZF),V3(7.4,HW,ZF)],"#1580bd",.8,.2);sc.add(sv);
  const olc=olcu(V3(7.4,0,ZF),V3(7.4,HW,ZF),"151 M","#e0452a",{boy:.9,yer:V3(.35,0,0),cent:.3});olc.children[3].center.set(0,.5);sc.add(olc);
  const bina=new THREE.Group();sc.add(bina);const bm=std("#9fb4cc",.2,.5);const bb=new THREE.Mesh(new THREE.BoxGeometry(1.4,HW,1.4),bm);bb.position.y=HW/2;bina.add(bb);
  for(let i=1;i<9;i++){const l=new THREE.Mesh(new THREE.BoxGeometry(1.42,.04,1.42),bas("#7d8da3"));l.position.y=i*HW/9;bina.add(l)}bina.position.set(12.2,0,0);
  const bY=yazi("≈ 45 KAT",{boy:.75,renk:"#16213a"});bY.position.set(12.2,HW+.8,0);sc.add(bY);
  const tY=yazi("TÜRBİN",{boy:.6,renk:"#de8400"});tY.position.set(4.3,3.4,ZF);sc.add(tY);
  const aY=yazi("ATATÜRK BARAJI · şematik",{boy:.6,renk:"#5a6170"});aY.position.set(.9,9.4,0);sc.add(aY);
  const dY=dyazi({boy:.9,renk:"#1580bd",gen:12});dY.position.set(-.4,-1.0,ZF);sc.add(dY);
  // yan alan 1: 8 ünite
  const UX=30;const un=[];for(let i=0;i<8;i++){const g=new THREE.Group();g.position.set(UX+(i-3.5)*1.55,0,0);sc.add(g);
    const gen=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,1.0,28),std("#1580bd",.3,.4));gen.position.y=2.1;g.add(gen);
    const mil=new THREE.Mesh(new THREE.CylinderGeometry(.08,.08,1,10),std("#5a6170",.5,.4));mil.position.y=1.15;g.add(mil);
    const sal=new THREE.Mesh(new THREE.TorusGeometry(.5,.16,10,32),std("#8a93a3",.4,.5));sal.rotation.x=PI/2;sal.position.y=.6;g.add(sal);
    const ck=new THREE.Group();ck.position.y=.6;g.add(ck);for(let j=0;j<6;j++){const b=new THREE.Mesh(new THREE.BoxGeometry(.5,.08,.12),tm);b.rotation.y=j/6*PI;ck.add(b)}
    const no=yazi(String(i+1),{boy:.55,renk:"#16213a"});no.position.y=3.0;g.add(no);un.push({g,ck,no,gen})}
  const uY=yazi("8 × 300 MW",{boy:.9,renk:"#1580bd"});uY.position.set(UX,4.0,0);sc.add(uY);
  const sY=dyazi({boy:.85,renk:"#e0452a",gen:14});sY.position.set(UX,-1.0,0);sc.add(sY);
  // yan alan 2: 241 küp
  const KX=54;const kup=[];const kg=new THREE.BoxGeometry(.42,.42,.42),km=std("#3d8fd1",.1,.35);for(let i=0;i<241;i++){const m=new THREE.Mesh(kg,km);const cx=i%16,cy=Math.floor(i/16);m.position.set(KX+(cx-7.5)*.5,.3+cy*.5,0);sc.add(m);kup.push(m)}
  const bk=new THREE.Mesh(new THREE.BoxGeometry(2.4,2.4,2.4),km);bk.position.set(KX,2.2,0);sc.add(bk);
  const kY=yazi("1 m³ SU = 1 TON",{boy:.75,renk:"#16213a"});kY.position.set(KX,4.4,0);sc.add(kY);const kS=dyazi({boy:.9,renk:"#1580bd",gen:10});kS.position.set(KX,8.8,0);sc.add(kS);
  // yan alan 3: olimpik havuz (derinlik abartılı)
  const HX=-34;const hv=new THREE.Group();hv.position.set(HX,0,0);sc.add(hv);const dm=std("#eef1f6",0,.6);
  [[10.4,1.6,.2,0,.8,2.6],[10.4,1.6,.2,0,.8,-2.6],[.2,1.6,5.4,5.2,.8,0],[.2,1.6,5.4,-5.2,.8,0],[10.4,.1,5.4,0,.05,0]].forEach(([a,b,cc,x,y,z])=>{const m=new THREE.Mesh(new THREE.BoxGeometry(a,b,cc),dm);m.position.set(x,y,z);hv.add(m)});
  for(let i=1;i<10;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(10,.02,.06),bas("#e0452a"));m.position.set(0,.12,-2.5+i*.5);hv.add(m)}
  const hsu=new THREE.Mesh(new THREE.BoxGeometry(10,1.4,5),su);hv.add(hsu);
  const hY=yazi("OLİMPİK HAVUZ · 2.500 TON",{boy:.6,renk:"#16213a"});hY.position.set(HX,3.2,0);sc.add(hY);const hS=dyazi({boy:1.0,renk:"#e0452a",gen:10});hS.position.set(HX,-1.6,2.6);sc.add(hS);
  const P={ana:{t:V3(1.8,4,0),d:42,w:1.57,p:.1},yuk:{t:V3(3.4,3.8,0),d:50,w:1.54,p:.12},boru:{t:V3(1.2,2.4,0),d:21,w:1.45,p:.14},
    un:{t:V3(UX,1.8,0),d:27,w:1.5,p:.2},kup:{t:V3(KX,4.7,0),d:29,w:1.57,p:.12},hav:{t:V3(HX,.4,0),d:29,w:1.5,p:.72}};
  const MP={soru:"ana",turbin:"un",yukseklik:"yuk",debi:"boru",ton:"kup",havuz:"hav",sekiz:"un",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.06,A.p);tq.updateMatrixWorld();const up=V3(0,1,0).applyQuaternion(tq.quaternion);tq.position.addScaledVector(up,-A.d*.115);return{p:tq.position.clone(),q:tq.quaternion.clone(),k:MP[m]||"ana"}};
  return{sc,c,bl:[.7,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru";
    let hiz=mod==="debi"?1.6:1;kanat.rotation.z=-t*4*hiz;
    for(let i=0;i<N;i++){const[f,a,b]=ph[i];const u=(f+t*.22*hiz)%1;let q;if(u<.6){q=egri.getPointAt(u/.6);q.y+=a*.4;q.z+=b*.3}else{const v=(u-.6)/.4;q=V3(lerp(4.3,8.5,v),lerp(.8,.3,Math.min(1,v*3))+a*.15,ZF+b*.6)}
      PP.set([q.x,q.y,q.z],i*3);const s=mod==="debi"?1:.8;PC.set([.2*s,.5*s,.9*s],i*3)}ps.geometry.attributes.position.needsUpdate=ps.geometry.attributes.color.needsUpdate=true;
    const yk=mod==="yukseklik";olc.visible=sv.visible=yk||mod==="son";olc.ilerle(yk?sm(.05,.4,o.pu):1);sv.ilerle(yk?sm(.0,.3,o.pu):1);
    bina.visible=bY.visible=yk;bina.scale.y=Math.max(.001,yk?eio(sm(.5,.8,o.pu)):0);bY.material.opacity=yk?sm(.75,.85,o.pu):0;
    tY.material.opacity=mod==="soru"||mod==="debi"?1:0;aY.material.opacity=mod==="soru"||mod==="son"?1:0;
    dY.visible=false;if(dY.visible)dY.set("≈ "+Math.round(241*sm(.2,.75,o.pu))+" m³/sn");
    // üniteler
    const sek=mod==="sekiz";un.forEach((u,i)=>{const on=mod==="turbin"?sm(.08+i*.07,.14+i*.07,o.pu):sek?1:.25;u.g.scale.setScalar(.6+.4*on);u.ck.rotation.y=t*(sek?6:mod==="turbin"&&on>.9?3:0);u.no.material.opacity=on});
    uY.material.opacity=mod==="turbin"?sm(.65,.8,o.pu):0;sY.visible=sek;if(sek)sY.set("≈ "+(Math.round(1928*eio(sm(.25,.8,o.pu)))).toLocaleString("tr-TR")+" TON/SN");
    // küpler
    const tn=mod==="ton";const kf=tn?sm(.4,.9,o.pu):0;bk.visible=tn&&o.pu<.42;bk.scale.setScalar(tn?1-sm(.36,.42,o.pu)*.9:1);kY.material.opacity=tn?1-sm(.36,.42,o.pu):0;
    kup.forEach((m,i)=>{m.visible=tn&&i<Math.round(241*kf)});kS.visible=false;kS.set(Math.round(241*kf)+" TON");
    // havuz
    const hb=mod==="havuz";const hk=hb?sm(.35,.95,o.pu):0;hsu.scale.y=Math.max(.01,1-hk);hsu.position.y=.1+.7*(1-hk);hY.material.opacity=hb?1:0;hS.visible=hb;hS.set((10.4*hk).toFixed(1).replace(".",",")+" SN");
    // kamera
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,o.pu);const k=A.k!==B.k&&(P[A.k].t.x!==P[B.k].t.x)?1:eio(sm(0,.3,o.pu));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- BOYUT: Jüpiter'e kaç Dünya sığar (çap 11×, hacim 1.321×, kütle 318×) ---------- */
S.boyut=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const RJ=4.4,RE=RJ/10.97;
  const dl=new THREE.DirectionalLight(L("#ffffff"),1.4);dl.position.set(6,5,9);sc.add(dl);sc.add(new THREE.AmbientLight(L("#5a6a88"),.8));
  const J=jupiter(RJ);sc.add(J);const jtx=J.children[0].material.map;
  // hayalet Jüpiter (içi görünsün diye): ince dolgu + kamera yönlü çember
  const hay=new THREE.Mesh(new THREE.SphereGeometry(RJ,64,48),new THREE.MeshBasicMaterial({map:jtx,transparent:true,opacity:.22,depthWrite:false}));hay.userData.kabuk=1;sc.add(hay);
  const cp=[];for(let i=0;i<=128;i++){const a=i/128*2*PI;cp.push(V3(Math.cos(a)*RJ*1.01,Math.sin(a)*RJ*1.01,0))}const cem=cizgi(cp,"#16213a",1);cem.userData.bb=1;sc.add(cem);
  const E=dunya(RE);sc.add(E);
  const oJ=olcu(V3(-RJ,0,RJ+.4),V3(RJ,0,RJ+.4),"≈ 11 × ÇAP","#e0452a",{boy:.85,yer:V3(0,.75,0),cent:.35});sc.add(oJ);
  const dY=yazi("DÜNYA",{boy:.55,renk:"#1580bd"});sc.add(dY);const jY=yazi("JÜPİTER",{boy:.8,renk:"#de8400"});jY.position.set(0,-RJ-1.0,0);sc.add(jY);
  // 11 Dünya dizisi
  const dz=[];for(let i=0;i<11;i++){const e=dunya(RE*.97);e.position.set(-RJ+RE+i*2*RE,0,RJ+.55);sc.add(e);dz.push(e)}
  const dS=dyazi({boy:1.0,renk:"#1580bd",gen:8});dS.position.set(0,1.3,RJ+.6);sc.add(dS);
  // iç dolgu: hacim payı (Dünyalar eritilmiş gibi), 1.321 küçük küre
  let s=.7;const ic=[];const icAl=sp=>{const a=[];const n=Math.ceil(RJ/sp);for(let x=-n;x<=n;x++)for(let y=-n;y<=n;y++)for(let z=-n;z<=n;z++){const p=V3(x*sp+(y%2?sp/2:0),y*sp,z*sp);if(p.length()<RJ-.2)a.push(p)}return a};
  for(let k=0;k<30;k++){const a=icAl(s);if(Math.abs(a.length-1321)<25){ic.push(...a);break}s*=Math.pow(a.length/1321,1/3)}if(!ic.length)ic.push(...icAl(s));
  ic.sort((a,b)=>a.y-b.y||a.x-b.x);const icM=new THREE.InstancedMesh(new THREE.SphereGeometry(s*.47,12,8),std("#3d8fd1",.1,.45),ic.length);
  const dm=new THREE.Object3D();ic.forEach((p,i)=>{dm.position.copy(p);dm.updateMatrix();icM.setMatrixAt(i,dm.matrix)});icM.count=0;sc.add(icM);
  const iS=dyazi({boy:1.3,renk:"#e0452a",gen:10});iS.position.set(0,0,RJ+.8);sc.add(iS);const yS=dyazi({boy:1.3,renk:"#e0452a",gen:10});yS.position.set(0,0,RJ+.8);sc.add(yS);
  // yan alan 1: golf topu → 47 cm Jüpiter, 2 basketbol topu (1 birim = 10 cm)
  const TX=60;const golf=new THREE.Mesh(new THREE.SphereGeometry(.213,24,16),std("#ffffff",0,.5));golf.position.set(TX-3.6,2.6,0);sc.add(golf);
  const gY=yazi("DÜNYA",{boy:.4,renk:"#1580bd"});gY.position.set(TX-3.6,3.2,0);sc.add(gY);const gY2=yazi("GOLF TOPU",{boy:.32,renk:"#16213a"});gY2.position.set(TX-3.6,2.0,0);sc.add(gY2);
  const tJ=new THREE.Mesh(new THREE.SphereGeometry(2.34,64,48),new THREE.MeshStandardMaterial({map:jtx,roughness:.9}));tJ.position.set(TX,2.6,0);sc.add(tJ);
  const bk=[];[-1,1].forEach(sg=>{const g=new THREE.Group();g.position.set(TX+sg*1.21,-.55,0);sc.add(g);g.add(new THREE.Mesh(new THREE.SphereGeometry(1.2,48,32),std("#e06a10",0,.7)));
    [[0,0,0],[PI/2,0,0],[0,PI/2,0]].forEach(r=>{const t=new THREE.Mesh(new THREE.TorusGeometry(1.205,.03,6,64),bas("#16213a"));t.rotation.set(...r);g.add(t)});bk.push(g)});
  const o47=olcu(V3(TX-2.34,2.6,2.5),V3(TX+2.34,2.6,2.5),"47 cm","#e0452a",{boy:.6,yer:V3(0,.5,0),cent:.25});sc.add(o47);
  const o48=olcu(V3(TX-2.42,-.55,1.5),V3(TX+2.42,-.55,1.5),"24 + 24 cm","#16213a",{boy:.5,yer:V3(0,-.5,0),cent:.25});sc.add(o48);
  // yan alan 2: 11 × 11 × 11 küp
  const KX=-60,ks=.4;const kup=new THREE.InstancedMesh(new THREE.SphereGeometry(.17,10,8),std("#3d8fd1",.1,.45),1331);let ki=0;
  for(let z=0;z<11;z++)for(let y=0;y<11;y++)for(let x=0;x<11;x++){dm.position.set(KX+(x-5)*ks,.5+y*ks,(z-5)*ks);dm.updateMatrix();kup.setMatrixAt(ki++,dm.matrix)}kup.count=0;sc.add(kup);
  const kS=dyazi({boy:1.1,renk:"#e0452a",gen:10});kS.position.set(KX,5.4,0);sc.add(kS);
  // yan alan 3: terazi (kütle)
  const TZ=120,PY=4.6,KL=3.2;const tm=std("#5a6170",.4,.5);const dir=new THREE.Mesh(new THREE.CylinderGeometry(.12,.2,PY,12),tm);dir.position.set(TZ,PY/2,0);sc.add(dir);
  const kol=new THREE.Mesh(new THREE.BoxGeometry(2*KL+.4,.16,.22),tm);kol.position.set(TZ,PY,0);sc.add(kol);
  const kefe=[0,1].map(()=>{const g=new THREE.Group();sc.add(g);const k=new THREE.Mesh(new THREE.CylinderGeometry(1.5,1.2,.18,32),std("#b8bec8",.6,.35));g.add(k);
    const ip=[0,1].map(()=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,1,6),bas("#16213a"));sc.add(m);return m});return{g,ip}});
  const kJ=new THREE.Mesh(new THREE.SphereGeometry(1.25,48,32),new THREE.MeshStandardMaterial({map:jtx,roughness:.9}));kefe[0].g.add(kJ);kJ.position.y=1.34;
  const yp=[];(()=>{let n=0;for(let l=0;n<318&&l<12;l++){const r=1.2-l*.1;const m=Math.max(1,Math.floor(PI*r*r/(.28*.28)));for(let i=0;i<m&&n<318;i++){const a=i*2.39996,rr=Math.sqrt(i/m)*r;yp.push(V3(Math.cos(a)*rr,.22+l*.24,Math.sin(a)*rr));n++}}})();
  const tY=new THREE.InstancedMesh(new THREE.SphereGeometry(.13,10,8),std("#3d8fd1",.1,.45),yp.length);yp.forEach((p,i)=>{dm.position.copy(p);dm.updateMatrix();tY.setMatrixAt(i,dm.matrix)});tY.count=0;kefe[1].g.add(tY);
  const tS=dyazi({boy:.9,renk:"#1580bd",gen:12});tS.position.set(TZ+KL,-.6,0);sc.add(tS);const tJY=yazi("JÜPİTER",{boy:.6,renk:"#de8400"});tJY.position.set(TZ-KL,-.6,0);sc.add(tJY);
  const P={ana:{t:V3(0,0,0),d:30,w:PI/2+.28,p:.1,ky:.115},yak:{t:V3(0,.2,RJ*.4),d:25,w:PI/2+.08,p:.05,ky:.11},top:{t:V3(TX-.6,2.2,0),d:25,w:PI/2+.12,p:.12,ky:.135},
    kup:{t:V3(KX,2.6,0),d:21,w:PI/2+.55,p:.38,ky:.07},ter:{t:V3(TZ,2.5,0),d:23,w:PI/2+.1,p:.1,ky:.115}};
  const MP={soru:"ana",cap:"ana",dizi:"yak",top:"top",kup:"kup",hesap:"ana",gun:"ana",kutle:"ter",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.7,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;J.ayar(t);hay.rotation.y=J.children[0].rotation.y;E.ayar(t);
    const ici=mod==="hesap"||mod==="gun";J.visible=!ici;hay.visible=cem.visible=ici;
    // Dünya: soruda uzakta, çapta yanına gelir
    const ep=mod==="soru"?V3(RJ+1.3,RJ*.8,1.2):V3(RJ+RE+1.0,0,.0);E.position.copy(ep);E.visible=mod==="soru"||mod==="cap"||mod==="son";dY.position.copy(ep).add(V3(0,RE+.6,0));dY.material.opacity=E.visible?1:0;
    jY.material.opacity=mod==="soru"||mod==="cap"?1:0;
    oJ.visible=mod==="cap";if(oJ.visible)oJ.ilerle(sm(.15,.6,u));
    const dk=mod==="dizi";const nd=dk?Math.min(11,Math.floor(sm(.08,.8,u)*11.99)):0;dz.forEach((e,i)=>{e.visible=i<nd;e.ayar(t+i)});dS.visible=dk;dS.set(nd+" DÜNYA");
    // iç dolgu
    let n=0;if(mod==="hesap")n=Math.round(ic.length*eio(sm(.05,.7,u)));if(mod==="gun")n=Math.round(ic.length*sm(.08,.92,u));icM.count=n;
    iS.visible=mod==="hesap";iS.set(Math.round(1321*n/ic.length).toLocaleString("tr-TR"));yS.visible=mod==="gun";yS.set("YIL "+(3.62*n/ic.length).toFixed(1).replace(".",","));
    // golf/basket
    o47.ilerle(mod==="top"?sm(.3,.6,u):0);o48.ilerle(mod==="top"?sm(.65,.9,u):0);bk.forEach((g,i)=>g.scale.setScalar(mod==="top"?.001+eob(sm(.6+i*.06,.72+i*.06,u)):1));tJ.rotation.y=t*.15;
    // küp
    if(mod==="kup"){const a=sm(.08,.3,u),b=sm(.35,.6,u),cc=sm(.65,.92,u);const cnt=cc>0?Math.round(121+1210*cc):b>0?Math.round(11+110*b):Math.round(11*a);
      kup.count=cc>0?Math.round(121*(1+10*cc)):b>0?Math.round(11*(1+10*b)):Math.max(0,Math.round(11*a));kS.set(cnt.toLocaleString("tr-TR"))}else kup.count=0;kS.visible=mod==="kup";
    // terazi
    const tk=mod==="kutle"?sm(.15,.75,u):0;tY.count=Math.round(yp.length*tk);const th=lerp(.32,0,eio(tk))+Math.sin(t*2)*.01*(1-tk);kol.rotation.z=th;
    kefe.forEach((k,i)=>{const sx=i?1:-1;const uc=V3(TZ+sx*KL*Math.cos(th),PY+sx*KL*Math.sin(th),0);k.g.position.copy(uc).add(V3(0,-2.6,0));segAyar(k.ip[0],uc,k.g.position.clone().add(V3(-1.3,.05,0)));segAyar(k.ip[1],uc,k.g.position.clone().add(V3(1.3,.05,0)))});
    tS.set(Math.round(318*tk)+" DÜNYA");
    // kamera
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.k!==B.k&&(P[A.k].t.x!==P[B.k].t.x)?1:eio(sm(0,.3,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- KABLO: akım 2 kat → ısı 4 kat (I²R) ---------- */
S.kablo=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.2,"#6FE3FF",1.2);
  const kabM=std("#d9dce2",0,.6);const yol=new THREE.CatmullRomCurve3([V3(-14,.12,1.6),V3(-6,.12,1.7),V3(-2,.12,1.4),V3(-2.4,.14,.8),V3(-1.9,.16,.45)]);
  const kab=new THREE.Mesh(new THREE.TubeGeometry(yol,96,.12,12),kabM);sc.add(kab);
  // çoklu priz
  const pr=new THREE.Mesh(new THREE.BoxGeometry(2.6,.32,.8),std("#eef1f6",0,.6));pr.position.set(-.4,.16,.45);sc.add(pr);
  for(let i=0;i<3;i++){const d=new THREE.Mesh(new THREE.CylinderGeometry(.24,.24,.04,24),std("#c9ccd3",0,.6));d.position.set(-1.1+i*.7,.34,.45);sc.add(d)}
  const lmb=new THREE.Mesh(new THREE.BoxGeometry(.16,.06,.16),bas("#e0452a"));lmb.position.set(.75,.34,.77);sc.add(lmb);
  // ısıtıcılar
  const isit=[0,1].map(i=>{const g=new THREE.Group();g.position.set(-1.1+i*1.9,0,-1.5);sc.add(g);const gv=new THREE.Mesh(new THREE.BoxGeometry(1.5,1.9,.55),std("#eef1f6",0,.55));gv.position.y=1.05;g.add(gv);
    const iz=new THREE.Mesh(new THREE.PlaneGeometry(1.2,1.2),new THREE.MeshBasicMaterial({color:L("#c9ccd3")}));iz.position.set(0,1.15,.28);g.add(iz);
    for(let j=0;j<6;j++){const b=new THREE.Mesh(new THREE.BoxGeometry(1.2,.05,.03),bas("#5a6170"));b.position.set(0,.65+j*.2,.3);g.add(b)}
    [-.5,.5].forEach(x=>{const a=new THREE.Mesh(new THREE.BoxGeometry(.2,.1,.5),std("#5a6170"));a.position.set(x,.05,0);g.add(a)});
    const hx=-1.1+i*1.9,sx=-1.1+i*.7;const k=cizgi([V3(hx+.55,.25,-1.2),V3(hx+.55,.04,-.6),V3(sx,.04,-.1),V3(sx,.36,.45)],"#16213a",1);sc.add(k);
    const no=yazi(i?"2. ISITICI":"1. ISITICI",{boy:.38,renk:"#16213a"});no.position.set(0,2.3,0);g.add(no);return{g,iz,no,k}});
  // büyütülmüş kesit: kılıf + iki bakır damar
  const KX=0,KY=3.6,KU=4.0;const kes=new THREE.Group();kes.position.set(KX,KY,0);sc.add(kes);
  const klf=new THREE.Mesh(new THREE.CylinderGeometry(.95,.95,KU,40,1,true),new THREE.MeshStandardMaterial({color:L("#c9ccd3"),transparent:true,opacity:.3,side:THREE.DoubleSide,depthWrite:false}));klf.rotation.z=PI/2;kes.add(klf);klf.userData.kabuk=1;
  const kc=[[1,0],[-1,0]].map(([sx])=>{const cc=[];for(let i=0;i<=64;i++){const a=i/64*2*PI;cc.push(V3(sx*KU/2,Math.cos(a)*.95,Math.sin(a)*.95))}const l=cizgi(cc,"#16213a",1);kes.add(l);return l});
  [-1,1].forEach(sy=>{const l=cizgi([V3(-KU/2,sy*.95,0),V3(KU/2,sy*.95,0)],"#16213a",.9);kes.add(l)});
  const bakM=[0,1].map(()=>std("#c8742a",.6,.35));const dam=[.36,-.36].map((y,i)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.27,.27,KU+.3,24),bakM[i]);m.rotation.z=PI/2;m.position.y=y;kes.add(m);
    const iz=new THREE.Mesh(new THREE.CylinderGeometry(.33,.33,KU+.1,24),std(i?"#1580bd":"#8a5a2a",0,.6,{transparent:true,opacity:.35}));iz.rotation.z=PI/2;iz.position.y=y;kes.add(iz);iz.userData.kabuk=1;return m});
  const N=70,dp=pts(N*2,.32,false);kes.add(dp);const DP=dp.geometry.attributes.position.array,DC=dp.geometry.attributes.color.array;const ph=[];for(let i=0;i<N*2;i++)ph.push([rnd(),rnd()*6.283,rnd()]);
  const yon=[yazi("GİDİŞ →",{boy:.42,renk:"#16213a"}),yazi("← DÖNÜŞ",{boy:.42,renk:"#1580bd"})];yon[0].position.set(0,.36,1.05);yon[1].position.set(0,-.36,1.05);kes.add(...yon);
  const iY=[yazi("I →",{boy:.55,renk:"#e0452a"}),yazi("I →",{boy:.55,renk:"#e0452a"})];iY[0].position.set(-1.0,1.4,0);iY[1].position.set(1.0,1.4,0);kes.add(...iY);
  const xY=yazi("×",{boy:.55,renk:"#16213a"});xY.position.set(0,1.4,0);kes.add(xY);
  const mmY=yazi("1,5 mm² BAKIR",{boy:.4,renk:"#de8400"});mmY.position.set(-KU/2-.2,-1.45,0);kes.add(mmY);const oY=yazi("≈ 0,27 Ω",{boy:.6,renk:"#e0452a"});oY.position.set(.4,-1.5,0);kes.add(oY);
  const lup=cizgi([V3(KX-KU/2,KY-.95,0),V3(-4.6,.2,1.7)],"#5a6170",.6,.12),lup2=cizgi([V3(KX+KU/2,KY-.95,0),V3(-3.6,.2,1.65)],"#5a6170",.7,.12);sc.add(lup,lup2);
  const tel=olcu(V3(KX-KU/2,KY+1.55,0),V3(KX+KU/2,KY+1.55,0),"20 m TEL","#e0452a",{boy:.5,yer:V3(0,.45,0),cent:.2});sc.add(tel);
  const aY=dyazi({boy:.75,renk:"#e0452a",gen:8});aY.position.set(KX,KY+1.55,0);sc.add(aY);
  // ısı dalgaları
  const dal=[];for(let i=0;i<7;i++){const l=cizgi(Array.from({length:30},()=>V3(0,0,0)),"#e0452a",.0);sc.add(l);dal.push(l)}
  // ısı sütunu (W)
  const BX=3.3,BY=2.2,KW=.04;const cer=new THREE.Mesh(new THREE.BoxGeometry(.7,80*KW+.2,.5),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.5,depthWrite:false}));cer.position.set(BX,BY+40*KW,0);sc.add(cer);
  const sut=new THREE.Mesh(new THREE.BoxGeometry(.56,1,.4),std("#e0452a",0,.5));sc.add(sut);const sY=dyazi({boy:.6,renk:"#e0452a",gen:6});sc.add(sY);
  const cz=[20,80].map(w=>{const l=cizgi([V3(BX-.5,BY+w*KW,0),V3(BX+.5,BY+w*KW,0)],"#16213a",1);sc.add(l);return l});
  const hY=yazi("ISI",{boy:.45,renk:"#16213a"});hY.position.set(BX,BY-.4,0);sc.add(hY);
  // akkor ampul (60 W)
  const amp=new THREE.Group();amp.position.set(BX+1.15,BY+60*KW,0);sc.add(amp);const ac=new THREE.Mesh(new THREE.SphereGeometry(.34,24,16),std("#ffd27a",0,.4,{emissive:L("#ffb02a"),emissiveIntensity:.5}));amp.add(ac);
  const ad=new THREE.Mesh(new THREE.CylinderGeometry(.14,.14,.25,16),std("#b8bec8",.6,.3));ad.position.y=-.38;amp.add(ad);const ay=yazi("60 W",{boy:.4,renk:"#de8400"});ay.position.y=.65;amp.add(ay);
  const cz60=cizgi([V3(BX-.5,BY+60*KW,0),V3(BX+.9,BY+60*KW,0)],"#de8400",1,.06);sc.add(cz60);
  
  const P={gen:{t:V3(.3,2.4,0),d:17,w:PI/2-.3,p:.3,ky:.08},tel:{t:V3(0,KY+.2,0),d:12.5,w:PI/2-.12,p:.08,ky:.1},dir:{t:V3(-1.0,KY-.2,0),d:11,w:PI/2-.55,p:.12,ky:.1},
    isi:{t:V3(1.0,3.3,0),d:17,w:PI/2-.08,p:.12,ky:.1},son:{t:V3(.8,2.6,0),d:19,w:PI/2-.22,p:.22,ky:.095}};
  const MP={soru:"gen",tel:"tel",direnc:"dir",akim:"gen",formul:"tel",bir:"isi",iki:"isi",seksen:"isi",son:"son"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"gen",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const SIRA=["soru","tel","direnc","akim","formul","bir","iki","seksen","son"];
  return{sc,c,bl:[.7,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu,si=SIRA.indexOf(mod);
    // durum: ısıtıcı sayısı, akım, ısı (W)
    const i2=mod==="iki"?eio(sm(.05,.3,u)):si>6?1:0;const i1=mod==="akim"?sm(.1,.3,u):si>3?1:mod==="soru"?1:0;const amp_=i1*(1+i2);
    let W=0;if(mod==="bir")W=20*eo(sm(.05,.5,u));else if(mod==="iki")W=20+60*eio(sm(.3,.85,u));else if(si>6)W=80;else if(mod==="formul"||mod==="akim")W=20*i1*.0;const hz=W/80;
    isit[0].iz.material.color=L("#c9ccd3").lerp(L("#ff6a3a"),i1);isit[1].iz.material.color=L("#c9ccd3").lerp(L("#ff6a3a"),i2);
    const v2=mod==="soru"?1:i2;isit[1].g.scale.setScalar(.001+eob(cl(v2)));isit[1].g.visible=isit[1].k.visible=v2>0;const nv=mod==="akim"?1:0;isit[1].no.material.opacity=nv;isit[0].no.material.opacity=nv;
    lmb.material.color=L(i1>.5?"#e0452a":"#5a6170");
    kabM.color=L("#d9dce2").lerp(L("#ff7a4a"),hz*.8);
    const kv=si>0;kes.visible=lup.visible=lup2.visible=kv;kes.scale.setScalar(mod==="tel"?eob(sm(0,.3,u))*.999+.001:1);
    bakM.forEach(m=>{m.color=L("#c8742a").lerp(L("#ff4a1a"),hz);m.emissive=L("#ff3a10");m.emissiveIntensity=hz*.6});klf.material.color=L("#c9ccd3").lerp(L("#ff9a6a"),hz);
    // elektron noktaları
    const hiz=(mod==="tel"||mod==="direnc"?.6:.0)+amp_*.7;const tit=mod==="direnc"?.08:.03+hz*.05;
    for(let i=0;i<N*2;i++){const[f,a,r]=ph[i];const ust=i<N;const s=ust?1:-1;let x=((f+t*.18*hiz*s)%1+1)%1;x=(x-.5)*KU;const rr=r*.22;
      DP.set([x+Math.sin(t*40+i)*tit,(ust?.36:-.36)+Math.cos(a)*rr+Math.sin(t*33+i*2)*tit,Math.sin(a)*rr],i*3);const v=.7;DC.set(ust?[.1,.35,.85]:[.1,.35,.85],i*3)}
    dp.geometry.attributes.position.needsUpdate=dp.geometry.attributes.color.needsUpdate=true;dp.visible=kv;
    yon.forEach(y=>y.material.opacity=mod==="tel"?sm(.4,.6,u):0);tel.visible=mod==="tel";tel.ilerle(sm(.35,.75,u));
    const fm=mod==="formul";iY[0].material.opacity=fm?sm(.35,.5,u):0;iY[1].material.opacity=fm?sm(.5,.65,u):0;xY.material.opacity=fm?sm(.5,.65,u):0;
    mmY.material.opacity=mod==="direnc"?sm(.4,.55,u):0;oY.material.opacity=mod==="direnc"?sm(.7,.85,u):0;
    aY.visible=mod==="akim"||mod==="iki";aY.set(((mod==="iki"?8.7*(1+i2):8.7*i1)).toFixed(1).replace(".",",")+" A");if(mod==="akim")aY.position.set(KX,KY+1.55,0);
    // ısı dalgaları
    dal.forEach((l,j)=>{const x0=KX-KU/2+.4+j*(KU-.8)/6;const ps=[];const yuk=.4+hz*.9;for(let q=0;q<30;q++){const v=q/29;ps.push(V3(x0+Math.sin(v*9-t*3+j)*.12*(.3+hz),KY+1.05+v*yuk,0))}l.geometry.setFromPoints(ps);l.material.opacity=kv?hz*(.6+.3*Math.sin(t*2+j)):0});
    // sütun
    const bv=si>=5;cer.visible=sut.visible=hY.visible=bv;sY.visible=bv;const hh=Math.max(.001,W*KW);sut.scale.y=hh;sut.position.set(BX,BY+hh/2,0);sY.set(Math.round(W)+" W");sY.position.set(BX,BY+hh+.45,0);
    cz[0].visible=bv;cz[1].visible=bv&&si>=6;const av=mod==="seksen"?sm(.45,.6,u):mod==="son"?1:0;amp.visible=cz60.visible=av>0;amp.scale.setScalar(.001+av);
    
    // kamera
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- YILDIZ: ışık hızıyla Proxima Centauri'ye (4,2 ışık yılı) ---------- */
S.yildiz=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const SY=-5.2,PY=5.6,GR=1.0,PR=.55;
  const g=gunes(GR);g.position.y=SY;sc.add(g);const gY=yazi("GÜNEŞ",{boy:.7,renk:"#de8400"});gY.position.set(2.4,SY,0);sc.add(gY);
  const px=new THREE.Mesh(new THREE.SphereGeometry(PR,48,32),std("#e0452a",0,.6,{emissive:L("#e0452a"),emissiveIntensity:.25}));px.position.y=PY;sc.add(px);const pg=spr("#ff6a4d",3,.5);pg.position.y=PY;sc.add(pg);
  const pY=yazi("PROXIMA CENTAURI",{boy:.7,renk:"#e0452a"});pY.position.set(0,PY+1.15,0);sc.add(pY);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.8));const dl=new THREE.DirectionalLight(L("#ffffff"),1.2);dl.position.set(3,4,8);sc.add(dl);
  const Y0=SY+GR+.3,Y1=PY-PR-.3;const yer=f=>lerp(Y0,Y1,f);
  const yol=cizgi([V3(0,Y0,0),V3(0,Y1,0)],"#1580bd",.6,.25);sc.add(yol);
  // ışık yılı çentikleri (4,24 ly)
  const LY=4.24;const cen=[];const sinif=["9. SINIF","10. SINIF","11. SINIF","12. SINIF"];for(let i=1;i<=4;i++){const y=yer(i/LY);const l=cizgi([V3(-.5,y,0),V3(.5,y,0)],"#16213a",1);sc.add(l);
    const t=yazi(i+" IŞIK YILI",{boy:.75,renk:"#16213a",sol:true});t.position.set(.75,y,0);sc.add(t);const s_=yazi(sinif[i-1],{boy:.75,renk:"#1580bd",sol:true});s_.position.set(-5.4,y-(yer(1/LY)-Y0)/2,0);sc.add(s_);cen.push({l,t,s:s_})}
  const olc=olcu(V3(-1.3,Y0,0),V3(-1.3,Y1,0),"4,2 IŞIK YILI","#e0452a",{boy:.85,yer:V3(-.4,0,0),cent:.3});olc.children[3].center.set(1,.5);sc.add(olc);
  // ışık atımı
  const at=new THREE.Mesh(new THREE.SphereGeometry(.28,24,16),bas("#f0a020"));sc.add(at);const iz=[];for(let i=0;i<10;i++){const s_=spr("#f2c46b",.9-i*.06,0);sc.add(s_);iz.push(s_)}
  const aS=dyazi({boy:1.25,renk:"#de8400",sol:true,gen:12});sc.add(aS);
  // sonda
  const so=sondaM();so.scale.setScalar(1.2);sc.add(so);const sS=dyazi({boy:1.25,renk:"#1580bd",sol:true,gen:14});sc.add(sS);const vS=dyazi({boy:.8,renk:"#1580bd",gen:10});sc.add(vS);
  // yan alan 1: Dünya çevresinde ışık (7,5 tur)
  const HX=40;const e=dunya(2.2);e.position.set(HX,0,0);sc.add(e);const cv=[];for(let i=0;i<=160;i++){const a=i/160*2*PI;cv.push(V3(HX+Math.cos(a)*2.5,0,Math.sin(a)*2.5))}const ek=cizgi(cv,"#de8400",.7);sc.add(ek);
  const hn=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),bas("#f0a020"));sc.add(hn);const hz=[];for(let i=0;i<12;i++){const s_=spr("#f2c46b",.5-i*.03,0);sc.add(s_);hz.push(s_)}
  const tS=dyazi({boy:1.1,renk:"#de8400",gen:10});tS.position.set(HX,2.9,0);sc.add(tS);
  // yan alan 2: Göbeklitepe vs yolculuk (yıl sütunları, 1 birim = 10.000 yıl)
  const GX=-40,BK=1.0;const gs=new THREE.Mesh(new THREE.BoxGeometry(1.4,1,1),std("#bdb6a8",0,.85));sc.add(gs);const ys=new THREE.Mesh(new THREE.BoxGeometry(1.4,1,1),std("#1580bd",.1,.5));sc.add(ys);
  const tp=new THREE.Group();const tm=std("#d9cdb4",0,.9);const t1=new THREE.Mesh(new THREE.BoxGeometry(.3,1.1,.25),tm);t1.position.y=.55;const t2=new THREE.Mesh(new THREE.BoxGeometry(.9,.3,.3),tm);t2.position.y=1.2;tp.add(t1,t2);sc.add(tp);
  const gL=yazi("GÖBEKLİTEPE",{boy:.5,renk:"#16213a"});sc.add(gL);const yL=yazi("YOLCULUK",{boy:.5,renk:"#1580bd"});sc.add(yL);
  const gS=dyazi({boy:.75,renk:"#16213a",gen:10});sc.add(gS);const yS2=dyazi({boy:.75,renk:"#1580bd",gen:10});sc.add(yS2);
  const P={tam:{t:V3(0,.25,0),d:50,w:PI/2,p:.04,ky:.12},gun:{t:V3(-.8,SY+2.6,0),d:22,w:PI/2+.1,p:.06,ky:.1},
    dun:{t:V3(HX,.4,0),d:21,w:PI/2,p:.42,ky:.1},gob:{t:V3(GX,3.6,0),d:25,w:PI/2+.12,p:.08,ky:.1}};
  const MP={soru:"tam",hiz:"dun",yil:"tam",mesafe:"tam",lise:"tam",voyager:"gun",sure:"tam",gobekli:"gob",son:"tam"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"tam",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;g.ayar(t,1);e.ayar(t);pg.material.opacity=.45+.1*Math.sin(t*3);
    // ışık atımı konumu (oran 0..1)
    let f=-1,yaz="";
    if(mod==="yil"){f=eio(sm(.1,.85,u))/LY;yaz="YIL "+(f*LY).toFixed(1).replace(".",",")}
    else if(mod==="lise"){f=sm(.05,.95,u);yaz="YIL "+(f*LY).toFixed(1).replace(".",",")}
    else if(mod==="son"){f=1;yaz="≈ 4,2 YIL"}
    at.visible=f>=0;aS.visible=f>=0&&!!yaz;if(f>=0){const y=yer(f);at.position.set(0,y,0);aS.set(yaz);aS.position.set(.9,y+.9,0);iz.forEach((s_,i)=>{s_.position.set(0,y-.35-i*.32,0);s_.material.opacity=(f>0&&f<1?1:0)*(1-i/10)})}else iz.forEach(s_=>s_.material.opacity=0);
    // çentikler
    cen.forEach((c_,i)=>{const v=mod==="yil"?(i===0?sm(.8,.95,u):0):(mod==="mesafe"?sm(.1+i*.15,.2+i*.15,u):(mod==="lise"?1:mod==="son"?1:0));c_.l.visible=v>.01;c_.t.material.opacity=mod==="lise"?.35:v;c_.s.material.opacity=mod==="lise"?sm(.05+i*.22,.12+i*.22,u):0});
    olc.visible=mod==="mesafe"||mod==="son";olc.ilerle(mod==="mesafe"?sm(.55,.95,u):1);
    // sonda
    let sf=-1,sy="";if(mod==="voyager"){sf=.004+.004*u;sy="17 KM/SN"}else if(mod==="sure"){sf=eio(sm(.05,.95,u));sy=Math.round(73000*sf).toLocaleString("tr-TR")+" YIL"}else if(mod==="son"){sf=.06;sy="> 73.000 YIL"}
    const vg=mod==="voyager";so.visible=sf>=0;sS.visible=sf>=0&&!vg;vS.visible=vg;if(sf>=0){const y=yer(sf)+(vg?1.2*u+.3:0);so.position.set(vg?-2.0:-.9,y,0);so.rotation.set(.4,t*.3,0);sS.set(sy);sS.position.set(-.9+(mod==="son"?-6.6:-6.8),y,0);vS.set(sy);vS.position.set(-2.0,y+1.5,0)}
    // Dünya turu
    const hv=mod==="hiz";hn.visible=ek.visible=hv;tS.visible=hv;if(hv){const k=eio(sm(.1,.9,u))*7.5;const a=k*2*PI;hn.position.set(HX+Math.cos(a)*2.5,0,Math.sin(a)*2.5);hz.forEach((s_,i)=>{const b=a-(i+1)*.12;s_.position.set(HX+Math.cos(b)*2.5,0,Math.sin(b)*2.5);s_.material.opacity=(k>0&&k<7.5?1:0)*(1-i/12)});tS.set("TUR "+k.toFixed(1).replace(".",","))}else hz.forEach(s_=>s_.material.opacity=0);
    // sütunlar
    const gb=mod==="gobekli";const gh=Math.max(.001,.945*sm(.05,.3,u)),yh=Math.max(.001,6.0*eio(sm(.55,.95,u)));
    gs.scale.y=gh;gs.position.set(GX-1.3,gh/2,0);ys.scale.y=yh;ys.position.set(GX+1.3,yh/2,0);tp.position.set(GX-1.3,gh,0);tp.scale.setScalar(gb?sm(.2,.35,u)+.001:1);
    gL.position.set(GX-1.3,gh+2.55,0);yL.position.set(GX+1.3,yh+1.25,0);gS.set(Math.round(11500*sm(.05,.3,u)).toLocaleString("tr-TR"));gS.position.set(GX-1.3,gh+1.9,0);yS2.set(Math.round(73000*eio(sm(.55,.95,u))).toLocaleString("tr-TR"));yS2.position.set(GX+1.3,yh+.6,0);
    [gs,ys,tp,gL,yL,gS,yS2].forEach(x=>x.visible=gb);
    // kamera
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.k!==B.k&&Math.abs(P[A.k].t.x-P[B.k].t.x)>5?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- SICAK: panel sıcakta mı soğukta mı çok üretir (−%0,29/°C) ---------- */
S.sicak=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const pn=panel();pn.position.set(0,1.75,0);pn.rotation.x=-.45;sc.add(pn);
  const ayak=[-.4,.4].map(x=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,1.2,8),std("#5a6170",.4,.5));m.position.set(x,.6,-.35);sc.add(m);return m});
  const ort=new THREE.Mesh(new THREE.PlaneGeometry(1.12,2.27),new THREE.MeshBasicMaterial({color:L("#ff6a3a"),transparent:true,opacity:0,depthWrite:false}));ort.position.z=.025;ort.userData.kabuk=1;pn.add(ort);
  // termometre
  const TX=1.45,TB=.6,TH=2.3;const cam_=new THREE.Mesh(new THREE.CylinderGeometry(.1,.1,TH,20),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.6,depthWrite:false}));cam_.position.set(TX,TB+TH/2,.4);sc.add(cam_);
  const tk=new THREE.Mesh(new THREE.SphereGeometry(.2,20,14),bas("#e0452a"));tk.position.set(TX,TB,.4);sc.add(tk);
  const sv=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,1,12),bas("#e0452a"));sc.add(sv);const tS=dyazi({boy:.42,renk:"#e0452a",gen:7});sc.add(tS);
  const T2Y=T=>TB+.25+(T+10)/80*(TH-.4);[0,25,65].forEach(T=>{const l=cizgi([V3(TX-.17,T2Y(T),.4),V3(TX-.1,T2Y(T),.4)],"#16213a",1);sc.add(l);const y=yazi(T+"°",{boy:.22,renk:"#16213a"});y.position.set(TX-.38,T2Y(T),.4);sc.add(y)});
  // güç sütunu
  const GX=-1.45,GB=.3,G100=2.2;const gc=new THREE.Mesh(new THREE.BoxGeometry(.42,G100*1.12,.3),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.55,depthWrite:false}));gc.position.set(GX,GB+G100*.56,.4);sc.add(gc);
  const gf=new THREE.Mesh(new THREE.BoxGeometry(.34,1,.24),std("#19c46c",0,.5));sc.add(gf);const gS=dyazi({boy:.42,renk:"#16213a",gen:7});sc.add(gS);const gL=dyazi({boy:.26,renk:"#16213a",gen:8});gL.position.set(GX,GB-.2,.4);sc.add(gL);
  const c100=cizgi([V3(GX-.3,GB+G100,.4),V3(GX+.3,GB+G100,.4)],"#16213a",1,.04);sc.add(c100);const y100=yazi("%100",{boy:.2,renk:"#16213a"});y100.position.set(GX-.48,GB+G100,.4);sc.add(y100);
  // güneş + yaylar
  const gun=spr("#ffe2a8",1.4,0);sc.add(gun);const gk=new THREE.Mesh(new THREE.SphereGeometry(.2,20,14),bas("#f0a020"));sc.add(gk);
  const yay=(h,a0,a1,r)=>{const p=[];for(let i=0;i<=60;i++){const a=lerp(a0,a1,i/60);p.push(V3(Math.cos(a)*r,1.2+Math.sin(a)*h,-1.2))}const l=cizgi(p,"#de8400",.8,.08);sc.add(l);return{l,p}};
  const yz=yay(2.6,PI*.95,PI*.05,2.6),ks=yay(1.4,PI*.8,PI*.2,2.6);const yzY=yazi("YAZ",{boy:.3,renk:"#de8400"});yzY.position.set(0,4.1,-1.2);sc.add(yzY);const ksY=yazi("KIŞ",{boy:.3,renk:"#1580bd"});ksY.position.set(0,2.95,-1.2);sc.add(ksY);
  const gY=yazi("",{boy:.1});
  // ısı dalgaları + kar
  const dal=[];for(let i=0;i<5;i++){const l=cizgi(Array.from({length:24},()=>V3(0,0,0)),"#e0452a",0);sc.add(l);dal.push(l)}
  const NK=160,kar=pts(NK,.15,false);sc.add(kar);const KP=kar.geometry.attributes.position.array,KC=kar.geometry.attributes.color.array;const kd=[];for(let i=0;i<NK;i++)kd.push([rnd()*5-2.5,rnd(),rnd()*3-1.5]);
  // elektron/voltaj ok
  const vY=yazi("VOLTAJ ↓",{boy:.38,renk:"#e0452a"});vY.position.set(0,1.9,.7);sc.add(vY);
  const SC={soru:[25,100],stc:[25,100],katsayi:[35,97.1],yaz:[65,88.4],kayip:[65,88.4],kis:[0,107.3],neden:[65,88.4],gun:[25,100],son:[0,107.3]};
  const P={ana:{t:V3(0,1.8,0),d:11.5,w:PI/2,p:.12,ky:.1},yak:{t:V3(0,1.9,0),d:10,w:PI/2-.2,p:.18,ky:.1},gun:{t:V3(0,2.2,0),d:13,w:PI/2+.15,p:.16,ky:.1}};
  const MP={soru:"ana",stc:"ana",katsayi:"ana",yaz:"yak",kayip:"ana",kis:"yak",neden:"yak",gun:"gun",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.06,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const a=SC[on],b=SC[mod];const kk=mod==="soru"?0:eio(sm(.15,.75,u));
    let T=lerp(a[0],b[0],kk),G=lerp(a[1],b[1],kk);if(mod==="soru"){T=25+40*Math.max(0,Math.sin(t*.9))*0;G=100}
    // termometre
    const ty=T2Y(T);sv.scale.y=ty-TB;sv.position.set(TX,TB+(ty-TB)/2,.4);sv.material.color=L(T<10?"#1580bd":T>45?"#e0452a":"#de8400");tk.material.color=sv.material.color;tS.set(Math.round(T)+" °C");tS.position.set(TX,TB+TH+.3,.4);
    // güç
    const gh=G/100*G100;gf.scale.y=gh;gf.position.set(GX,GB+gh/2,.4);gf.material.color=L(G>100.5?"#1580bd":G<99.5?"#e0452a":"#19c46c");gS.set("%"+G.toFixed(G%1&&Math.abs(G-Math.round(G))>.05?1:0).replace(".",","));gS.position.set(GX,GB+G100*1.12+.3,.4);gL.set(mod==="neden"?"VOLTAJ":"GÜÇ");
    // sıcak / soğuk
    const hz=cl((T-30)/35);ort.material.opacity=hz*.35;const kz=cl((10-T)/10);
    dal.forEach((l,j)=>{const x0=-.45+j*.22;const ps=[];for(let q=0;q<24;q++){const v=q/23;ps.push(V3(x0+Math.sin(v*8-t*3+j)*.06,2.75+v*(.4+hz*.5),.3))}l.geometry.setFromPoints(ps);l.material.opacity=hz*(.6+.3*Math.sin(t*2+j))});
    for(let i=0;i<NK;i++){const[x,f,z]=kd[i];const y=4.6-((f+t*.12)%1)*4.6;KP.set([x+Math.sin(t+i)*.1,y,z],i*3);KC.set([.08,.35,.75],i*3)}kar.geometry.attributes.position.needsUpdate=kar.geometry.attributes.color.needsUpdate=true;kar.visible=kz>.05;kar.material.opacity=kz;kar.material.transparent=true;
    vY.material.opacity=mod==="neden"?sm(.4,.55,u)*(.7+.3*Math.sin(t*5)):0;
    // güneş
    const gv=mod==="gun";yz.l.visible=ks.l.visible=gv;yzY.material.opacity=ksY.material.opacity=gv?1:0;
    let sp=V3(-1.7,3.3,-1.0);if(gv){const ph=(u*2)%1;const arc=u<.5?yz:ks;const n=Math.floor(ph*60);sp=arc.p[n].clone();yz.l.ilerle(u<.5?ph:1);ks.l.ilerle(u<.5?0:ph)}
    gun.position.copy(sp);gk.position.copy(sp);gun.material.opacity=gv?.7:0;gk.visible=gv;
    // kamera
    const A=poz(on,0),B=poz(mod,u);const k=eio(sm(0,.35,u));c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- SATURN: Satürn suda yüzer mi (0,69 g/cm³) ---------- */
function saturnTex(){const c=document.createElement("canvas");c.width=512;c.height=256;const x=c.getContext("2d");const r=["#e8d3a6","#d9bb85","#efdcb4","#cfa86e","#e3c995","#f0e0bd","#c99d62","#e6cf9f"];
  for(let i=0;i<32;i++){x.fillStyle=r[i%r.length];x.fillRect(0,i*8,512,8+((i*37)%5))}const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
function halkaTex(){const c=document.createElement("canvas");c.width=256;c.height=8;const x=c.getContext("2d");for(let i=0;i<256;i++){const a=(i<20||i>236)?.15:(i>150&&i<165)?.05:.55+.35*Math.sin(i*.31)*Math.sin(i*.07);x.fillStyle=`rgba(${200+i%40},${170+i%30},${120+i%25},${Math.max(0,a)})`;x.fillRect(i,0,1,8)}const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.saturn=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const R=3;
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.85));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(5,7,9);sc.add(dl);
  const sat=new THREE.Group();sc.add(sat);const gov=new THREE.Mesh(new THREE.SphereGeometry(R,64,48),new THREE.MeshStandardMaterial({map:saturnTex(),roughness:.85}));sat.add(gov);
  const hg=new THREE.RingGeometry(R*1.25,R*2.2,128,1);const uv=hg.attributes.uv,ps=hg.attributes.position;for(let i=0;i<uv.count;i++){const r=Math.hypot(ps.getX(i),ps.getY(i));uv.setXY(i,(r-R*1.25)/(R*.95),.5)}
  const hl=new THREE.Mesh(hg,new THREE.MeshBasicMaterial({map:halkaTex(),transparent:true,side:THREE.DoubleSide,depthWrite:false}));hl.userData.kabuk=1;hl.rotation.x=PI/2-.42;sat.add(hl);sat.rotation.z=.18;
  const hay=new THREE.Mesh(new THREE.SphereGeometry(R,48,32),new THREE.MeshBasicMaterial({map:gov.material.map,transparent:true,opacity:.2,depthWrite:false}));hay.userData.kabuk=1;sat.add(hay);
  const cp=[];for(let i=0;i<=128;i++){const a=i/128*2*PI;cp.push(V3(Math.cos(a)*R*1.01,Math.sin(a)*R*1.01,0))}const cem=cizgi(cp,"#16213a",1);cem.userData.bb=1;sat.add(cem);
  // iç dolgu: 766 küçük Dünya (hacim)
  let sp=.55;const ic=[];const al=s_=>{const a=[];const n=Math.ceil(R/s_);for(let x=-n;x<=n;x++)for(let y=-n;y<=n;y++)for(let z=-n;z<=n;z++){const p=V3(x*s_+(y%2?s_/2:0),y*s_,z*s_);if(p.length()<R-.15)a.push(p)}return a};
  for(let k=0;k<30;k++){const a=al(sp);if(Math.abs(a.length-766)<15){ic.push(...a);break}sp*=Math.pow(a.length/766,1/3)}if(!ic.length)ic.push(...al(sp));ic.sort((a,b)=>a.y-b.y||a.x-b.x);
  const icM=new THREE.InstancedMesh(new THREE.SphereGeometry(sp*.46,10,8),new THREE.MeshStandardMaterial({color:0xffffff,roughness:.5}),ic.length);const dm=new THREE.Object3D();
  const cB=L("#3d8fd1"),cT=L("#c9ccd3"),cK=L("#de8400");ic.forEach((p,i)=>{dm.position.copy(p);dm.updateMatrix();icM.setMatrixAt(i,dm.matrix);icM.setColorAt(i,cB)});icM.count=0;sat.add(icM);
  const agir=new Set();for(let i=0;i<95;i++)agir.add(Math.floor(i*ic.length/95));
  const iS=dyazi({boy:1.1,renk:"#e0452a",gen:10});sc.add(iS);
  // okyanus
  const OW=70,OD=14;const yuz=new THREE.Mesh(new THREE.PlaneGeometry(600,300),new THREE.MeshBasicMaterial({color:L("#6fb6e8"),transparent:true,opacity:.45,depthWrite:false,side:THREE.DoubleSide}));yuz.rotation.x=-PI/2;yuz.userData.kabuk=1;sc.add(yuz);
  const kes=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({color:L("#3d8fd1"),transparent:true,opacity:.42,depthWrite:false}));kes.position.set(0,-OD/2,12);kes.userData.kabuk=1;sc.add(kes);
  const dal=cizgi(Array.from({length:200},(_,i)=>V3(-OW/2+i*OW/199,0,12)),"#1580bd",1);sc.add(dal);
  const okY=yazi("DEV OKYANUS",{boy:.9,renk:"#1580bd"});okY.position.set(-9,-2.4,12.2);sc.add(okY);
  // buzdağı
  const bd=new THREE.Mesh(new THREE.IcosahedronGeometry(1.4,0),std("#eaf6ff",0,.4));bd.scale.set(1,1.5,1);sc.add(bd);const bdY=yazi("BUZDAĞI %90",{boy:.7,renk:"#1580bd"});sc.add(bdY);const stY=yazi("SATÜRN %70",{boy:.9,renk:"#de8400"});sc.add(stY);
  const gzY=yazi("H₂ + He",{boy:1.3,renk:"#1580bd"});sc.add(gzY);const okk=yazi("yüzer ✓",{boy:1.1,renk:"#13a35a"});sc.add(okk);
  // yan alan: su tankı + 1 cm³ küpler
  const TX=50;const tank=new THREE.Mesh(new THREE.BoxGeometry(4.4,2.4,2),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.25,depthWrite:false}));tank.position.set(TX,1.2,0);sc.add(tank);
  const tsu=new THREE.Mesh(new THREE.BoxGeometry(4.3,1.6,1.9),new THREE.MeshBasicMaterial({color:L("#6fb6e8"),transparent:true,opacity:.5,depthWrite:false}));tsu.userData.kabuk=1;sc.add(tsu);
  const mas=new THREE.Mesh(new THREE.BoxGeometry(7,.2,3),std("#c9ccd3",0,.7));mas.position.set(TX,-.1,0);sc.add(mas);
  const kS=new THREE.Mesh(new THREE.BoxGeometry(.8,.8,.8),new THREE.MeshStandardMaterial({map:saturnTex(),roughness:.8}));sc.add(kS);const kB=new THREE.Mesh(new THREE.BoxGeometry(.8,.8,.8),std("#d9f0ff",0,.25,{transparent:true,opacity:.85}));sc.add(kB);
  const kSY=yazi("SATÜRN 0,69 g",{boy:.32,renk:"#de8400"});sc.add(kSY);const kBY=yazi("BUZ",{boy:.32,renk:"#1580bd"});sc.add(kBY);const sY=yazi("SU · 1 g/cm³",{boy:.36,renk:"#1580bd"});sY.position.set(TX-1.0,2.15,1.1);sc.add(sY);
  const P={ana:{t:V3(0,3.8,0),d:36,w:PI/2+.18,p:.16,ky:.1},bat:{t:V3(-.8,1.2,0),d:37,w:PI/2+.1,p:.1,ky:.1},tank:{t:V3(TX,1.6,0),d:13,w:PI/2+.1,p:.2,ky:.12}};
  const MP={soru:"ana",hacim:"ana",kutle:"ana",yogun:"tank",su:"tank",buz:"tank",bat:"bat",gaz:"bat",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const FY=-.27*R;
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;gov.rotation.y=t*.12;
    // konum
    let y=6.2;if(mod==="bat"){const k=sm(.08,.6,u);y=lerp(6.2,FY,eio(k))+(k>=1?Math.sin(t*2)*.08:0)+(k>.95?Math.sin((u-.6)*30)*.25*Math.max(0,1-(u-.6)*4):0)}else if(mod==="gaz"||mod==="son")y=FY+Math.sin(t*1.6)*.08;sat.position.set(0,y,0);
    const ici=mod==="hacim"||mod==="kutle";hay.visible=cem.visible=ici;gov.visible=!ici;hl.visible=true;
    icM.count=mod==="hacim"?Math.round(ic.length*eio(sm(.05,.6,u))):mod==="kutle"?ic.length:0;
    if(mod==="kutle"){const k=sm(.15,.5,u);ic.forEach((p,i)=>icM.setColorAt(i,agir.has(i)?cK:cB.clone().lerp(cT,k)));icM.instanceColor.needsUpdate=true}else if(mod==="hacim"&&!icM._s){ic.forEach((p,i)=>icM.setColorAt(i,cB));icM.instanceColor.needsUpdate=true}
    iS.visible=ici;iS.set(mod==="hacim"?Math.round(766*icM.count/ic.length)+" DÜNYA":"95 / 766");iS.position.set(0,y,R+.6);
    // okyanus
    const okv=mod!=="yogun"&&mod!=="su"&&mod!=="buz";yuz.visible=dal.visible=okv;kes.visible=false;okY.material.opacity=0;
    dal.geometry.setFromPoints(Array.from({length:200},(_,i)=>{const x=-OW/2+i*OW/199;return V3(x,Math.sin(x*.9+t*2)*.08,12)}));
    bd.visible=bdY.visible=mod==="bat"||mod==="son";bd.position.set(-6.2,.25,6);bd.scale.set(.6,.9,.6);bd.rotation.y=t*.1;bdY.position.set(-6.2,2.2,6);bdY.material.opacity=mod==="bat"?sm(.7,.85,u):1;
    stY.material.opacity=mod==="bat"?sm(.62,.75,u):0;stY.position.set(0,R+1.4+y,0);gzY.material.opacity=mod==="gaz"?sm(.4,.55,u):0;gzY.position.set(0,R+1.8+y,0);okk.material.opacity=mod==="son"?sm(.2,.4,u):0;okk.position.set(0,R+1.6+y,0);
    // tank
    const tv=mod==="yogun"||mod==="su"||mod==="buz";[tank,tsu,mas,kS,kB,kSY,kBY,sY].forEach(x=>x.visible=tv);
    const suV=mod==="yogun"?0:mod==="su"?eio(sm(.1,.6,u)):1;tsu.scale.y=Math.max(.001,suV);tsu.position.set(TX,.05+.8*suV,0);sY.material.opacity=mod==="su"?sm(.5,.7,u):mod==="buz"?1:0;
    const SL=.05+1.6;// su seviyesi
    let sx=TX+1.1,syy=2.6,bx=TX-1.1,by=3.4;if(mod==="yogun"){syy=1.3+.4;by=9}
    if(mod==="su"){syy=lerp(1.7,2.6,eio(sm(.0,.15,u)));by=9}
    if(mod==="buz"){const k1=eio(sm(.05,.35,u)),k2=eio(sm(.5,.8,u));by=lerp(3.4,SL-.8*.9+.4,k1)+(k1>=1?Math.sin(t*2)*.02:0);syy=lerp(2.6,SL-.8*.69+.4,k2)+(k2>=1?Math.sin(t*2.2)*.02:0);kB.visible=true}else kB.visible=false;
    kS.position.set(sx,syy,0);kB.position.set(bx,by,0);kSY.position.set(sx,syy+.8,0);kBY.position.set(bx,by+.8,0);kBY.material.opacity=mod==="buz"?1:0;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.k!==B.k&&Math.abs(P[A.k].t.x-P[B.k].t.x)>5?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- MADEN: bitcoin madencilik cihazı günde kaç kWh (3,5 kW × 24 sa) ---------- */
function makineM(){const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.BoxGeometry(2.0,1.45,.98),std("#b8bec8",.6,.35));gv.position.y=.73;g.add(gv);
  const fan=[];[-1,1].forEach(s_=>{const f=new THREE.Group();f.position.set(s_*1.01,.73,0);f.rotation.z=PI/2;g.add(f);const hl=new THREE.Mesh(new THREE.TorusGeometry(.42,.05,8,40),std("#1b2233",.3,.5));hl.rotation.x=PI/2;f.add(hl);
    for(let i=0;i<7;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(.36,.02,.12),std("#1b2233",.2,.6));b.position.set(Math.cos(i/7*2*PI)*.2,0,Math.sin(i/7*2*PI)*.2);b.rotation.y=-i/7*2*PI+.5;f.add(b)}fan.push(f)});
  for(let i=0;i<8;i++){const l=new THREE.Mesh(new THREE.BoxGeometry(1.6,.03,.02),bas("#5a6170"));l.position.set(0,.3+i*.12,.5);g.add(l)}
  const led=new THREE.Mesh(new THREE.BoxGeometry(.08,.08,.02),bas("#19c46c"));led.position.set(.8,1.3,.5);g.add(led);g.fan=fan;g.led=led;return g}
function caydanlik(){const g=new THREE.Group();const m=std("#eef1f6",.3,.4);const b=new THREE.Mesh(new THREE.CylinderGeometry(.32,.4,.8,24),m);b.position.y=.4;g.add(b);
  const k=new THREE.Mesh(new THREE.TorusGeometry(.22,.05,8,20,PI),std("#1b2233"));k.position.set(-.42,.5,0);k.rotation.z=PI/2;g.add(k);const a=new THREE.Mesh(new THREE.CylinderGeometry(.42,.42,.08,24),std("#1b2233"));a.position.y=.02;g.add(a);return g}
S.maden=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const mk=makineM();sc.add(mk);const mY=yazi("MADENCİLİK CİHAZI",{boy:.32,renk:"#16213a"});mY.position.set(0,1.85,0);sc.add(mY);
  const kb=cizgi([V3(1.0,.2,0),V3(1.4,.02,.3),V3(1.9,.02,.3),V3(2.1,.6,0)],"#16213a",1);sc.add(kb);
  const sayac=new THREE.Mesh(new THREE.BoxGeometry(1.0,1.2,.3),std("#eef1f6",0,.6));sayac.position.set(2.3,1.0,0);sc.add(sayac);const ek=new THREE.Mesh(new THREE.PlaneGeometry(.8,.4),bas("#16213a"));ek.position.set(2.3,1.2,.16);sc.add(ek);
  const wS=dyazi({boy:.32,renk:"#19c46c",gen:8});wS.position.set(2.3,1.2,.2);sc.add(wS);
  const cy=[0,1].map(i=>{const k=caydanlik();k.position.set(-1.3-i*.95,0,1.4);sc.add(k);return k});const cyY=yazi("2 × SU ISITICISI",{boy:.3,renk:"#de8400"});cyY.position.set(-1.8,1.25,1.4);sc.add(cyY);
  // ısı dalgaları
  const dal=[];for(let i=0;i<4;i++){const l=cizgi(Array.from({length:20},()=>V3(0,0,0)),"#e0452a",.6);sc.add(l);dal.push(l)}
  // saat kadranı (24 sa)
  const sa=new THREE.Group();sa.position.set(0,3.1,0);sc.add(sa);const kad=new THREE.Mesh(new THREE.CircleGeometry(1.0,64),bas("#ffffff"));sa.add(kad);
  const kc=[];for(let i=0;i<=96;i++){const a=i/96*2*PI;kc.push(V3(Math.cos(a)*1.0,Math.sin(a)*1.0,.01))}sa.add(cizgi(kc,"#16213a",1));
  for(let i=0;i<24;i++){const a=PI/2-i/24*2*PI;const l=cizgi([V3(Math.cos(a)*.86,Math.sin(a)*.86,.02),V3(Math.cos(a)*(i%6?.94:.8),Math.sin(a)*(i%6?.94:.8),.02)],"#16213a",1);sa.add(l)}
  const dol=new THREE.Mesh(new THREE.CircleGeometry(.84,64,PI/2,0.001),bas("#f0a020",{transparent:true,opacity:.7}));dol.position.z=.015;sa.add(dol);
  const ib=new THREE.Mesh(new THREE.BoxGeometry(.05,.8,.02),bas("#e0452a"));ib.geometry.translate(0,.4,0);ib.position.z=.03;sa.add(ib);const saS=dyazi({boy:.45,renk:"#e0452a",gen:8});saS.position.set(0,0,.06);sa.add(saS);
  // enerji sütunu (84 kWh)
  const EX=-2.8,EH=3.2;const ec=new THREE.Mesh(new THREE.BoxGeometry(.8,EH+.1,.6),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.5,depthWrite:false}));ec.position.set(EX,EH/2+.05,0);sc.add(ec);
  const ed=new THREE.Mesh(new THREE.BoxGeometry(.7,1,.5),std("#19c46c",0,.5));sc.add(ed);const eS=dyazi({boy:.42,renk:"#13a35a",gen:9});sc.add(eS);
  // yan alan: yol (İstanbul → Ankara)
  const YX=22;const yol=new THREE.Mesh(new THREE.PlaneGeometry(6.4,.9),bas("#9aa3b5"));yol.rotation.x=-PI/2;yol.position.set(YX,.01,0);sc.add(yol);yol.userData.kabuk=1;
  const syol=cizgi([V3(YX-3.2,.03,0),V3(YX+3.2,.03,0)],"#ffffff",1,.3);sc.add(syol);const ar=araba();ar.scale.setScalar(.55);sc.add(ar);
  const iY=yazi("İSTANBUL",{boy:.32,renk:"#16213a"});iY.position.set(YX-2.5,.9,.6);sc.add(iY);const aY=yazi("ANKARA",{boy:.32,renk:"#16213a"});aY.position.set(YX+2.6,.9,.6);sc.add(aY);
  const kmS=dyazi({boy:.75,renk:"#e0452a",gen:8});kmS.position.set(YX,1.9,0);sc.add(kmS);
  // yan alan: çamaşır makineleri (84)
  const CX=-22;const cm=new THREE.InstancedMesh(new THREE.BoxGeometry(.5,.55,.45),std("#eef1f6",0,.5),84);const cd=new THREE.InstancedMesh(new THREE.CircleGeometry(.16,20),bas("#1580bd"),84);const dm=new THREE.Object3D();
  for(let i=0;i<84;i++){const x=CX+(i%14-6.5)*.6,y=.3+Math.floor(i/14)*.62;dm.position.set(x,y,0);dm.rotation.set(0,0,0);dm.updateMatrix();cm.setMatrixAt(i,dm.matrix);dm.position.set(x,y,.231);dm.updateMatrix();cd.setMatrixAt(i,dm.matrix)}cm.count=cd.count=0;sc.add(cm,cd);
  const cS=dyazi({boy:.75,renk:"#1580bd",gen:8});cS.position.set(CX,4.3,0);sc.add(cS);
  // yan alan: telefonlar (3.650)
  const TX=-44;const tl=new THREE.InstancedMesh(new THREE.BoxGeometry(.06,.12,.02),std("#1d2129",.6,.4),3650);for(let i=0;i<3650;i++){dm.position.set(TX+(i%73-36)*.08,.12+Math.floor(i/73)*.15,0);dm.updateMatrix();tl.setMatrixAt(i,dm.matrix)}tl.count=0;sc.add(tl);
  const tS=dyazi({boy:.9,renk:"#13a35a",gen:8});tS.position.set(TX,13.6,0);sc.add(tS);
  // yan alan: yıl (365 gün × 84)
  const GX=44;const gk=new THREE.InstancedMesh(new THREE.PlaneGeometry(.28,.28),bas("#f0a020"),365);for(let i=0;i<365;i++){dm.position.set(GX+(i%19-9)*.33,.3+(19-Math.floor(i/19))*.33,0);dm.updateMatrix();gk.setMatrixAt(i,dm.matrix)}gk.count=0;sc.add(gk);
  const gS=dyazi({boy:.75,renk:"#13a35a",gen:12});gS.position.set(GX,7.6,0);sc.add(gS);
  const P={ana:{t:V3(.4,1.3,0),d:12,w:PI/2-.3,p:.18,ky:.1},guc:{t:V3(.1,1.0,0),d:16.5,w:PI/2-.1,p:.18,ky:.1},saat:{t:V3(-.6,2.3,0),d:12,w:PI/2-.1,p:.08,ky:.1},
    yol:{t:V3(YX,.6,0),d:14,w:PI/2,p:.3,ky:.1},cam:{t:V3(CX,2.0,0),d:19,w:PI/2,p:.08,ky:.1},tel:{t:V3(TX,3.9,0),d:25,w:PI/2,p:.04,ky:.1},yil:{t:V3(GX,3.6,0),d:22,w:PI/2,p:.04,ky:.1}};
  const MP={soru:"ana",guc:"guc",saat:"saat",gun:"saat",araba:"yol",camasir:"cam",telefon:"tel",yil:"yil",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;mk.fan.forEach(f=>f.rotation.y=t*18);mk.led.visible=Math.sin(t*6)>0;
    dal.forEach((l,j)=>{const x0=-.6+j*.4;const ps=[];for(let q=0;q<20;q++){const v=q/19;ps.push(V3(x0+Math.sin(v*8-t*3+j)*.05,1.55+v*.6,0))}l.geometry.setFromPoints(ps)});
    wS.set(mod==="soru"?"···· W":Math.round(mod==="guc"?3500*eo(sm(.1,.4,u)):3500)+" W");
    const cv=mod==="guc"?sm(.55,.7,u):0;cy.forEach((k,i)=>{k.visible=cv>0;k.scale.setScalar(.001+eob(cl(cv*1.2-i*.2)))});cyY.material.opacity=cv;
    // saat
    const sv=mod==="saat"||mod==="gun";sa.visible=sv;const sk=mod==="saat"?eio(sm(.1,.85,u)):1;ib.rotation.z=-sk*2*PI;dol.geometry.dispose();dol.geometry=new THREE.CircleGeometry(.84,64,PI/2-sk*2*PI,Math.max(.001,sk*2*PI));saS.set(Math.round(24*sk)+" SAAT");
    const evv=mod==="gun";ec.visible=ed.visible=eS.visible=evv;const ek_=evv?eio(sm(.1,.7,u)):0;ed.scale.y=Math.max(.001,EH*ek_);ed.position.set(EX,.05+EH*ek_/2,0);eS.set(Math.round(84*ek_)+" kWh");eS.position.set(EX,EH+.5,0);
    // araba
    const ak=mod==="araba"?eio(sm(.08,.8,u)):0;ar.position.set(YX-2.8+5.6*ak*420/450,0,0);ar.teker.forEach(w=>w.rotation.y=t*8);kmS.set(Math.round(420*ak)+" km");
    // çamaşır
    const cn=mod==="camasir"?Math.round(84*eio(sm(.08,.7,u))):0;cm.count=cd.count=cn;cS.visible=false;
    const tn=mod==="telefon"?Math.round(3650*eio(sm(.1,.85,u))):0;tl.count=tn;tS.visible=false;tS.set(tn.toLocaleString("tr-TR"));
    const gn=mod==="yil"?Math.round(365*eio(sm(.08,.8,u))):0;gk.count=gn;gS.visible=false;gS.set((gn*84).toLocaleString("tr-TR")+" kWh");
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.k!==B.k&&Math.abs(P[A.k].t.x-P[B.k].t.x)>5?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ================= ZIPLA: Ay'da zıplama (1/6 g) ================= */
function kisiM(o={}){const g=new THREE.Group();const ten=std("#f2c46b",0,.6),giy=std(o.giy||"#1580bd",0,.6),pan=std(o.pan||"#3a4152",0,.7);
  const gv=new THREE.Mesh(new THREE.CylinderGeometry(.17,.15,.62,14),giy);gv.position.y=1.17;g.add(gv);
  const bs=new THREE.Mesh(new THREE.SphereGeometry(.15,20,14),ten);bs.position.y=1.66;g.add(bs);
  const kol=[-1,1].map(s=>{const p=new THREE.Group();p.position.set(s*.22,1.42,0);const k=new THREE.Mesh(new THREE.CylinderGeometry(.05,.05,.58,10),ten);k.position.y=-.29;p.add(k);g.add(p);return p});
  const bac=[-1,1].map(s=>{const p=new THREE.Group();p.position.set(s*.09,.86,0);const k=new THREE.Mesh(new THREE.CylinderGeometry(.07,.06,.84,10),pan);k.position.y=-.42;p.add(k);const ay=new THREE.Mesh(new THREE.BoxGeometry(.12,.07,.24),std("#1b2233"));ay.position.set(0,-.84,.05);p.add(ay);g.add(p);return p});
  // astronot ekleri
  const kask=new THREE.Mesh(new THREE.SphereGeometry(.24,24,16),new THREE.MeshLambertMaterial({color:L("#eef1f6")}));kask.position.y=1.68;g.add(kask);
  const vizor=new THREE.Mesh(new THREE.BoxGeometry(.3,.16,.06),std("#de8400",.6,.2));vizor.position.set(0,1.7,.2);g.add(vizor);
  const canta=new THREE.Mesh(new THREE.BoxGeometry(.46,.62,.26),std("#eef1f6",0,.55));canta.position.set(0,1.22,-.28);g.add(canta);
  const kg=yazi("84 KG",{boy:.2,renk:"#e0452a"});kg.position.set(0,1.98,-.3);g.add(kg);
  g.astro=v=>{kask.visible=vizor.visible=canta.visible=kg.visible=v;bs.visible=!v;giy.color=L(v?"#eef1f6":(o.giy||"#1580bd"));pan.color=L(v?"#d9dde5":(o.pan||"#3a4152"))};g.astro(false);
  g.poz=(c,h)=>{// c: çömelme 0-1, h: kol kaldırma 0-1
    gv.position.y=1.17-c*.25;bs.position.y=1.66-c*.25;kask.position.y=1.68-c*.25;vizor.position.y=1.7-c*.25;canta.position.y=1.22-c*.25;kol.forEach((p,i)=>{p.position.y=1.42-c*.25;p.rotation.z=(i?1:-1)*(.15+h*2.6)});
    bac.forEach((p,i)=>{p.position.y=.86-c*.25;p.rotation.x=c*.5;p.scale.y=1-c*.05})};return g}
function potaM(){const g=new THREE.Group();const siy=std("#1b2233",.3,.5);const dir=new THREE.Mesh(new THREE.CylinderGeometry(.07,.09,3.55,12),siy);dir.position.set(0,1.775,-.9);g.add(dir);
  const kol=new THREE.Mesh(new THREE.BoxGeometry(.08,.08,.72),siy);kol.position.set(0,3.3,-.55);g.add(kol);
  const pano=new THREE.Mesh(new THREE.BoxGeometry(1.8,1.05,.04),std("#ffffff",0,.4));pano.position.set(0,3.35,-.2);g.add(pano);
  const ic=new THREE.Mesh(new THREE.BoxGeometry(.59,.45,.045),std("#e0452a",0,.5));ic.position.set(0,3.2,-.2);g.add(ic);const ic2=new THREE.Mesh(new THREE.BoxGeometry(.5,.36,.05),std("#ffffff",0,.4));ic2.position.set(0,3.2,-.2);g.add(ic2);
  const cem=new THREE.Mesh(new THREE.TorusGeometry(.23,.02,8,32),std("#e06a10",.3,.4));cem.rotation.x=PI/2;cem.position.set(0,3.05,.07);g.add(cem);
  const fil=[];for(let i=0;i<10;i++){const a=i/10*2*PI;fil.push(cizgi([V3(Math.cos(a)*.23,3.05,.07+Math.sin(a)*.23),V3(Math.cos(a)*.15,2.65,.07+Math.sin(a)*.15)],"#16213a",.7))}fil.forEach(f=>g.add(f));return g}
S.zipla=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc,3000);isik(sc,"#ffffff",2.3,"#6FE3FF",1.2);
  const zem=new THREE.Mesh(new THREE.CircleGeometry(60,64),new THREE.MeshLambertMaterial({color:L("#d3d5db")}));zem.rotation.x=-PI/2;sc.add(zem);zem.userData.kabuk=1;
  let s_=5;const r=()=>(s_=(s_*16807)%2147483647)/2147483647;
  for(let i=0;i<70;i++){const R=.25+r()*1.6;const x=(r()-.5)*40,z=-r()*30+4;if(Math.abs(x)<2.2&&z>-2)continue;const k=new THREE.Mesh(new THREE.RingGeometry(R*.82,R,40),new THREE.MeshBasicMaterial({color:L("#a9adb7")}));k.rotation.x=-PI/2;k.position.set(x,.005,z);k.scale.y=1;sc.add(k);
    const ic=new THREE.Mesh(new THREE.CircleGeometry(R*.82,32),new THREE.MeshBasicMaterial({color:L("#c3c6ce")}));ic.rotation.x=-PI/2;ic.position.set(x,.004,z);sc.add(ic)}
  const dn=dunya(1.1);dn.position.set(-8,5.2,-24);sc.add(dn);
  const ks=kisiM();sc.add(ks);
  // gölge
  const gol=new THREE.Mesh(new THREE.CircleGeometry(.32,24),new THREE.MeshBasicMaterial({color:L("#8d929e"),transparent:true,opacity:.6}));gol.rotation.x=-PI/2;gol.position.y=.008;sc.add(gol);
  // ölçü cetveli (sağda)
  const RX=1.25;const cet=cizgi([V3(RX,0,0),V3(RX,3.6,0)],"#16213a",1);sc.add(cet);const cent=[];for(let i=0;i<=7;i++){const l=cizgi([V3(RX-.08,i*.5,0),V3(RX+(i%2?.08:.2),i*.5,0)],"#16213a",1);sc.add(l);cent.push(l)}
  const cetY=[];for(let i=1;i<=3;i++){const y=yazi(i+" m",{boy:.3,renk:"#16213a",sol:true});y.position.set(RX+.26,i,0);sc.add(y);cetY.push(y)}
  const ib=new THREE.Mesh(new THREE.BoxGeometry(.5,.045,.045),bas("#e0452a"));sc.add(ib);const hS=dyazi({boy:.46,renk:"#e0452a",gen:8,sol:true});sc.add(hS);
  const pota=potaM();pota.position.set(-1.25,0,-.4);sc.add(pota);
  // çekim okları
  const okD=okM("#e0452a",.09),okA=okM("#1580bd",.09);okD.rotation.z=-PI/2;okA.rotation.z=-PI/2;okD.position.set(-1.5,3.1,0);okA.position.set(1.5,3.1,0);sc.add(okD,okA);
  const okDY=yazi("DÜNYA 9,8",{boy:.3,renk:"#e0452a"}),okAY=yazi("AY 1,62",{boy:.3,renk:"#1580bd"});okDY.position.set(-1.5,3.45,0);okAY.position.set(1.5,3.45,0);sc.add(okDY,okAY);
  // tartı + damacana
  const tar=new THREE.Group();sc.add(tar);const tg=new THREE.Mesh(new THREE.BoxGeometry(.8,.08,.7),std("#eef1f6",0,.5));tg.position.y=.04;tar.add(tg);
  const te=new THREE.Mesh(new THREE.PlaneGeometry(.36,.14),bas("#16213a"));te.rotation.x=-PI/2;te.position.set(0,.085,.26);tar.add(te);
  const tS=dyazi({boy:.42,renk:"#13a35a",gen:7});tS.position.set(-1.2,1.5,0);sc.add(tS);
  const dam=new THREE.Group();dam.position.set(-.95,0,.7);sc.add(dam);const dg=new THREE.Mesh(new THREE.CylinderGeometry(.16,.16,.42,20),new THREE.MeshStandardMaterial({color:L("#7ec3ea"),transparent:true,opacity:.7,roughness:.2}));dg.position.y=.21;dam.add(dg);
  const dbo=new THREE.Mesh(new THREE.CylinderGeometry(.06,.14,.12,20),dg.material);dbo.position.y=.48;dam.add(dbo);const dk=new THREE.Mesh(new THREE.CylinderGeometry(.05,.05,.04,16),std("#1580bd"));dk.position.y=.56;dam.add(dk);
  const damY=yazi("19 KG",{boy:.2,renk:"#1580bd"});damY.position.set(0,.8,0);dam.add(damY);
  const yerY=dyazi({boy:.34,renk:"#16213a",gen:9});yerY.position.set(-1.7,.35,1.2);sc.add(yerY);
  const zS=dyazi({boy:.45,renk:"#1580bd",gen:8});zS.position.set(-1.7,1.1,.6);sc.add(zS);
  const P={ana:{t:V3(0,1.0,0),d:8.5,w:PI/2-.25,p:.08,ky:.1},cek:{t:V3(0,1.7,0),d:11.5,w:PI/2,p:.04,ky:.1},tar:{t:V3(0,.95,0),d:7.2,w:PI/2-.35,p:.1,ky:.1},yuk:{t:V3(0,2.35,0),d:16.5,w:PI/2-.12,p:.05,ky:.1},
    pota:{t:V3(-.2,2.35,0),d:16.5,w:PI/2+.22,p:.06,ky:.1},giy:{t:V3(0,1.45,0),d:10,w:PI/2-.45,p:.08,ky:.1}};
  const MP={soru:"ana",cekim:"cek",tarti:"tar",dunya:"yuk",hesap:"yuk",pota:"pota",sure:"yuk",giysi:"giy",son:"pota"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.06,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  // zıplama: f (0-1 döngü), H tepe
  const zip=(f,H,ucus)=>{const a=(1-ucus)/2;if(f<a){const c=Math.sin(f/a*PI)*.8;return{y:0,c,h:0}}if(f>1-a){const c=Math.sin((f-1+a)/a*PI)*.6;return{y:0,c,h:0}}const q=(f-a)/ucus;return{y:H*4*q*(1-q),c:0,h:Math.sin(q*PI)}};
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;dn.ayar(t);dn.visible=mod!=="tarti"&&mod!=="giysi";
    let H=0,f=0,ucus=.75,cetv=false,potav=false,okv=false,tarv=false,astro=false,hv="",yer="",zv="";
    if(mod==="soru"){H=.9;f=(t/1.6)%1}
    else if(mod==="cekim"){okv=true;H=0;f=0}
    else if(mod==="tarti"){tarv=true;H=0}
    else if(mod==="dunya"){cetv=true;H=.5;f=(t/1.0)%1;ucus=.64;yer="DÜNYA'DA"}
    else if(mod==="hesap"){cetv=true;H=3.03;f=sm(.08,.98,u);ucus=.86;yer="AY'DA"}
    else if(mod==="pota"){cetv=true;potav=true;H=3.03;f=sm(.04,.96,u);ucus=.86;yer="AY'DA"}
    else if(mod==="sure"){cetv=true;H=3.03;f=sm(.04,.98,u);ucus=.9;yer="AY'DA"}
    else if(mod==="giysi"){astro=true;H=.8;f=(t/2.4)%1;ucus=.8}
    else{potav=true;cetv=true;H=3.03;f=(t/4.2)%1;ucus=.86}
    const z=zip(f,H,ucus);ks.position.set(0,z.y,0);ks.poz(z.c,z.h);ks.astro(astro);gol.scale.setScalar(1/(1+z.y*.5));
    // cetvel
    [cet,...cent,...cetY].forEach(x=>x.visible=cetv);ib.visible=hS.visible=cetv;
    if(cetv){const top=z.y;ib.position.set(RX-.05,top,0);hS.position.set(RX+.78,top+.02,0);hS.set(top.toFixed(1).replace(".",",")+" m")}
    pota.visible=potav;[okD,okA,okDY,okAY].forEach(x=>x.visible=okv);if(okv){const k=eo(sm(.05,.5,u));okD.boy(2.6*k);okA.boy(2.6*.165*eo(sm(.3,.75,u)));okAY.material.opacity=sm(.3,.6,u)}
    tar.visible=tS.visible=tarv;dam.visible=tarv&&o.pu>.55;if(tarv){const k=eo(sm(.15,.5,u));tS.set(Math.round(lerp(80,13,k))+" kg");ks.position.y=.08;dam.scale.setScalar(.001+eob(sm(.55,.7,u)))}
    yerY.visible=!!yer;yerY.set(yer);
    if(mod==="sure"){const a=(1-ucus)/2;const q=cl((f-a)/ucus);zv=(q*3.9).toFixed(1).replace(".",",")+" sn"}zS.visible=!!zv;zS.set(zv);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.k===B.k?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= ALAN: Türkiye'nin elektriği için panel alanı ================= */
const TR_SINIR=[[26.6,41.9],[28.0,41.98],[29.1,41.25],[31.2,41.1],[33.3,42.0],[35.1,42.02],[36.2,41.6],[37.5,41.1],[39.7,41.0],[41.5,41.5],[42.8,41.55],[43.5,41.05],[43.7,40.1],[44.8,39.7],[44.4,39.0],[44.2,37.3],[42.4,37.1],[41.0,37.1],[39.0,36.7],[38.0,36.85],[36.6,36.8],[36.1,35.9],[35.9,36.6],[34.6,36.8],[32.8,36.05],[31.0,36.85],[30.4,36.3],[29.2,36.6],[27.4,36.7],[27.2,37.9],[26.4,38.3],[26.8,39.0],[26.1,39.5],[26.4,40.1],[26.8,40.6],[26.0,40.65],[26.5,41.3]];
const trXY=(lo,la)=>[(lo-35)*.777,la-39];
function gesTex(){const c=document.createElement("canvas");c.width=c.height=256;const x=c.getContext("2d");x.fillStyle="#1a2c5c";x.fillRect(0,0,256,256);x.strokeStyle="#b9c2d0";x.lineWidth=2;for(let i=0;i<=16;i++){x.beginPath();x.moveTo(0,i*16);x.lineTo(256,i*16);x.stroke()}for(let i=0;i<=8;i++){x.beginPath();x.moveTo(i*32,0);x.lineTo(i*32,256);x.stroke()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=8;return t}
S.alan=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.3);
  // harita
  const sh=new THREE.Shape();TR_SINIR.forEach(([lo,la],i)=>{const [x,y]=trXY(lo,la);i?sh.lineTo(x,y):sh.moveTo(x,y)});
  const hm=std("#a9d39a",0,.8);const har=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:.12,bevelEnabled:false}),hm);har.rotation.x=-PI/2;sc.add(har);
  const hY=yazi("TÜRKİYE · 783.562 km²",{boy:.6,renk:"#16213a"});hY.position.set(0,.2,-4.6);sc.add(hY);
  // GES karesi (1.316 km² → kenar 0,327 birim; 1 birim = 111 km)
  const GX=-1.94,GZ=-1.1,GK=Math.sqrt(1316/12321);
  const ges=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({map:gesTex()}));ges.rotation.x=-PI/2;ges.position.set(GX,.13,GZ);sc.add(ges);ges.userData.kabuk=1;
  const gc=cizgi([V3(-.5,0,-.5),V3(.5,0,-.5),V3(.5,0,.5),V3(-.5,0,.5),V3(-.5,0,-.5)],"#16213a",1);gc.position.set(GX,.135,GZ);sc.add(gc);
  const hal=new THREE.Mesh(new THREE.RingGeometry(.55,.68,48),new THREE.MeshBasicMaterial({color:L("#e0452a"),transparent:true}));hal.rotation.x=-PI/2;hal.position.set(GX,.14,GZ);sc.add(hal);
  const gY=yazi("≈ 1.300 km² PANEL",{boy:.42,renk:"#e0452a"});sc.add(gY);
  // İstanbul karesi (5.712 km² → kenar .681)
  const IK=Math.sqrt(5712/12321);
  const ist=new THREE.Group();ist.position.set(GX+GK/2+.08+IK/2,.14,GZ+GK/2-IK/2);sc.add(ist);
  const ik=new THREE.Mesh(new THREE.PlaneGeometry(IK,IK),new THREE.MeshBasicMaterial({color:L("#9fd0ee"),transparent:true,opacity:.75}));ik.rotation.x=-PI/2;ist.add(ik);ik.userData.kabuk=1;
  const h2=IK/2;const ic_=cizgi([V3(-h2,.01,-h2),V3(h2,.01,-h2),V3(h2,.01,h2),V3(-h2,.01,h2),V3(-h2,.01,-h2)],"#1580bd",1);ic_.position.copy(ik.position);ist.add(ic_);
  const q1=cizgi([V3(0,.012,-h2),V3(0,.012,h2)],"#1580bd",1,.03),q2=cizgi([V3(-h2,.012,0),V3(h2,.012,0)],"#1580bd",1,.03);q1.position.copy(ik.position);q2.position.copy(ik.position);ist.add(q1,q2);
  const iY=yazi("İSTANBUL İLİ",{boy:.11,renk:"#1580bd"});iY.position.set(0,.05,-h2-.08);ist.add(iY);
  // yan alan: takvim (365 gün)
  const KX=30;const dm=new THREE.Object3D();const gk=new THREE.InstancedMesh(new THREE.PlaneGeometry(.28,.28),bas("#f0a020"),365);
  for(let i=0;i<365;i++){dm.position.set(KX+(i%19-9)*.33,.3+(19-Math.floor(i/19))*.33,0);dm.updateMatrix();gk.setMatrixAt(i,dm.matrix)}gk.count=0;sc.add(gk);
  const kY=yazi("1 KARE = 1 GÜN ≈ 1 MİLYAR kWh",{boy:.36,renk:"#16213a"});kY.position.set(KX,7.3,0);sc.add(kY);
  const kS=dyazi({boy:.6,renk:"#de8400",gen:8});kS.position.set(KX,8.1,0);sc.add(kS);
  // yan alan: 1 m² panel + güneş + sütunlar
  const PX=-30;const p1=new THREE.Group();p1.position.set(PX-1.2,.6,0);p1.rotation.x=-.5;sc.add(p1);
  const pm=new THREE.Mesh(new THREE.BoxGeometry(1.2,1.2,.05),[std("#b8bec8"),std("#b8bec8"),std("#b8bec8"),std("#b8bec8"),new THREE.MeshBasicMaterial({map:gesTex()}),std("#e9ecf0")]);p1.add(pm);
  const ay1=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.7,8),std("#1b2233"));ay1.position.set(PX-1.2,.3,-.2);sc.add(ay1);
  const p1Y=yazi("1 m²",{boy:.3,renk:"#16213a"});p1Y.position.set(PX-1.2,1.55,.3);sc.add(p1Y);
  const gn=gunes(.4);gn.position.set(PX-1.2,2.75,-.5);sc.add(gn);
  const isn=[];for(let i=0;i<5;i++){const l=cizgi([V3(PX-1.7+i*.25,2.2,-.3),V3(PX-1.7+i*.25,1.0,.1)],"#f0a020",1,.08);sc.add(l);isn.push(l)}
  const SH=2.3,SX1=PX+.6,SX2=PX+1.6;
  const s1=new THREE.Mesh(new THREE.BoxGeometry(.7,1,.5),std("#f0a020",0,.5));sc.add(s1);const s1Y=dyazi({boy:.32,renk:"#de8400",gen:10});sc.add(s1Y);
  const s2=new THREE.Mesh(new THREE.BoxGeometry(.7,1,.5),std("#19c46c",0,.5));sc.add(s2);const s2Y=dyazi({boy:.32,renk:"#13a35a",gen:10});sc.add(s2Y);
  const s3=new THREE.Mesh(new THREE.BoxGeometry(.72,1,.52),new THREE.MeshBasicMaterial({color:L("#e0452a"),transparent:true,opacity:.35,depthWrite:false}));sc.add(s3);
  const isiY=yazi("ISI %77",{boy:.26,renk:"#e06a10"});sc.add(isiY);
  // gece: ay + batarya
  const ayS=new THREE.Mesh(new THREE.SphereGeometry(.45,24,16),std("#e3e6ec",0,.8));sc.add(ayS);
  const bat=new THREE.Group();bat.position.set(GX+1.3,.13,GZ+.1);sc.add(bat);const bg=new THREE.Mesh(new THREE.BoxGeometry(.5,.8,.3),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.6,depthWrite:false}));bg.position.y=.4;bat.add(bg);
  const bu=new THREE.Mesh(new THREE.BoxGeometry(.2,.08,.15),std("#1b2233"));bu.position.y=.84;bat.add(bu);const bd=new THREE.Mesh(new THREE.BoxGeometry(.42,1,.24),std("#19c46c",0,.5));bat.add(bd);
  const P={ana:{t:V3(.2,0,-.1),d:29,w:PI/2,p:1.2,ky:.07},yakin:{t:V3(GX+.1,.1,GZ),d:5,w:PI/2,p:1.1,ky:.09},ist:{t:V3(GX+.5,.1,GZ-.12),d:3.3,w:PI/2,p:1.15,ky:.05},
    kat:{t:V3(KX,3.7,0),d:22,w:PI/2,p:.05,ky:.03},pan:{t:V3(PX,1.4,0),d:9.5,w:PI/2-.2,p:.1,ky:.065},gece:{t:V3(GX+.8,.4,GZ-.3),d:8,w:PI/2,p:.85,ky:.1}};
  const MP={soru:"ana",tuketim:"kat",isin:"pan",verim:"pan",kayip:"pan",hesap:"yakin",istanbul:"ist",turkiye:"ana",gece:"gece",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;gn.ayar(t,1);
    // GES karesi
    let gk_=1;if(mod==="soru")gk_=.35+.15*Math.sin(t*3);else if(mod==="hesap")gk_=eob(sm(.1,.6,u));
    ges.scale.set(GK*Math.max(.001,gk_),GK*Math.max(.001,gk_),1);gc.scale.set(GK*gk_,1,GK*gk_);
    const genis=["soru","turkiye","son"].includes(mod);const gir=mod==="soru"||u>.38;hal.visible=(genis&&gir)||mod==="gece";hal.scale.setScalar(genis?1+.15*Math.sin(t*4):.6);hal.material.opacity=.8;
    gY.visible=mod!=="soru"&&mod!=="istanbul"&&(!genis||gir);const gb=genis?.55:mod==="hesap"?.2:.3;gY.scale.set(gY.scale.x/gY.scale.y*gb,gb,1);gY.position.set(GX,genis?.6:mod==="hesap"?.45:.6,GZ+(genis?-1.0:-.35));gY.material.opacity=mod==="hesap"?sm(.45,.65,u):mod==="son"?sm(.4,.6,u):1;hY.visible=genis&&(mod!=="son"||u>.4);
    ist.visible=mod==="istanbul";if(ist.visible){const k=eob(sm(.05,.4,u));ist.scale.set(1,1,1);ik.material.opacity=.75*k;ic_.ilerle(sm(.05,.4,u));q1.visible=q2.visible=u>.45}
    // takvim
    const kv=mod==="tuketim";gk.count=kv?Math.round(365*eio(sm(.08,.85,u))):0;kY.visible=kS.visible=kv;kS.set(gk.count+" GÜN");
    // panel yan alan
    const pv=["isin","verim","kayip"].includes(mod);isn.forEach((l,i)=>{l.visible=pv;l.material.dashOffset=-t*.4});
    const h1=mod==="isin"?SH*eo(sm(.2,.7,u)):SH;s1.visible=s1Y.visible=pv;s1.scale.y=Math.max(.001,h1);s1.position.set(SX1,h1/2,0);s1Y.position.set(SX1,h1+.3,0);s1Y.set(Math.round(1527*h1/SH).toLocaleString("tr-TR")+" kWh");
    const ev=mod==="verim"?eo(sm(.2,.6,u)):mod==="kayip"?1:0;const ef=.227*SH*ev*(mod==="kayip"?lerp(1,.8,eo(sm(.15,.5,u))):1);
    s2.visible=s2Y.visible=pv&&ev>0;s2.scale.y=Math.max(.001,ef);s2.position.set(SX2,ef/2,0);s2Y.position.set(SX2,.227*SH+.3,0);s2Y.set(mod==="kayip"&&u>.5?"277 kWh":Math.round(1527*ef/SH)+" kWh");
    s3.visible=mod==="kayip";const kh=.227*SH*.2*eo(sm(.15,.5,u));s3.scale.y=Math.max(.001,kh);s3.position.set(SX2,ef+kh/2,0);
    isiY.visible=mod==="verim";isiY.position.set(SX1,SH*.5,.5);isiY.material.opacity=sm(.5,.7,u);
    // gece
    const gv=mod==="gece";const gk2=gv?eio(sm(.05,.5,u)):0;ayS.visible=gv;ayS.position.set(GX+2.3,lerp(-1,.9,gk2),GZ-.6);
    bat.visible=gv&&u>.45;const bk=sm(.5,.9,u);bd.scale.y=Math.max(.001,.7*bk);bd.position.y=.06+.35*bk;bat.scale.setScalar(.001+eob(sm(.45,.6,u)));
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.k===B.k?1:(Math.abs(P[A.k].t.x-P[B.k].t.x)>12?1:eio(sm(0,.4,u)));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= NOTRON: nötron yıldızından bir şeker küpü kaç ton (≈ 1 milyar ton) ================= */
function sekerTex(){const c=document.createElement("canvas");c.width=c.height=128;const x=c.getContext("2d");x.fillStyle="#fbfbf8";x.fillRect(0,0,128,128);
  for(let i=0;i<700;i++){const v=200+Math.floor(rnd()*55);x.fillStyle=`rgb(${v},${v},${v-6})`;x.fillRect(rnd()*128,rnd()*128,2+rnd()*3,2+rnd()*3)}const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.notron=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.85));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(5,7,9);sc.add(dl);
  const NR=2.2;const nMat=()=>std("#9fd0ff",0,.35,{emissive:L("#3d8fd1"),emissiveIntensity:.3});
  // ana nötron yıldızı (dönme ekseni y; ışın ekseni eğik)
  const ns=new THREE.Group();sc.add(ns);const don=new THREE.Group();ns.add(don);don.add(new THREE.Mesh(new THREE.SphereGeometry(NR,64,48),nMat()));
  for(let i=0;i<6;i++){const a=i/6*PI;const ps=[];for(let j=0;j<=72;j++){const b=j/72*2*PI;ps.push(V3(Math.cos(b)*Math.cos(a)*NR*1.006,Math.sin(b)*NR*1.006,Math.cos(b)*Math.sin(a)*NR*1.006))}don.add(cizgi(ps,"#1580bd",.55))}
  const isn=new THREE.Group();isn.rotation.z=.42;don.add(isn);const isM=new THREE.MeshBasicMaterial({color:L("#f0a020"),transparent:true,opacity:.45,depthWrite:false,side:THREE.DoubleSide});
  [-1,1].forEach(s_=>{const k=new THREE.Mesh(new THREE.ConeGeometry(.6,2.6,24,1,true),isM);k.geometry.translate(0,-1.3,0);k.position.y=s_*(NR+.05);k.rotation.z=s_>0?PI:0;k.userData.kabuk=1;isn.add(k)});
  const nsY=yazi("NÖTRON YILDIZI",{boy:.62,renk:"#1580bd"});sc.add(nsY);
  // şeker küpü
  const kup=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshStandardMaterial({map:sekerTex(),roughness:.8}));sc.add(kup);
  const kY=dyazi({boy:.5,renk:"#e0452a",gen:20});sc.add(kY);
  // ölçü (20 km) + şehir silueti
  const ol=olcu(V3(-NR,-NR-.55,0),V3(NR,-NR-.55,0),"≈ 20 km","#de8400",{boy:.55,yer:V3(0,-.45,0)});sc.add(ol);
  const seh=new THREE.Group();sc.add(seh);for(let i=0;i<16;i++){const h=.35+rnd()*1.1;const b=new THREE.Mesh(new THREE.BoxGeometry(.24,h,.3),std(i%3?"#c9ccd3":"#9aa3b5",0,.6));b.position.set(-NR+.14+i*(2*NR-.28)/15,h/2,0);seh.add(b)}
  const sY=yazi("BİR ŞEHİR KADAR",{boy:.5,renk:"#16213a"});sc.add(sY);
  // Güneş (sıkışma)
  const gn=gunes(1);sc.add(gn);const gY=yazi("GÜNEŞ",{boy:.6,renk:"#de8400"});sc.add(gY);
  // terazi
  const tz=new THREE.Group();tz.position.set(0,-1.2,0);sc.add(tz);const ay_=new THREE.Mesh(new THREE.ConeGeometry(.55,2.0,4),std("#c9ccd3",.2,.6));ay_.position.y=-1.0;tz.add(ay_);
  const kol=new THREE.Group();tz.add(kol);kol.add(new THREE.Mesh(new THREE.BoxGeometry(6.8,.12,.3),std("#1b2233",.3,.5)));
  const tb=[-1,1].map(s_=>{const d=new THREE.Mesh(new THREE.CylinderGeometry(.75,.75,.08,28),std("#9aa3b5",.4,.4));d.position.set(s_*3.1,.1,0);kol.add(d);return d});
  const miniN=new THREE.Mesh(new THREE.SphereGeometry(.32,32,24),nMat());sc.add(miniN);const gn2=gunes(1.15);sc.add(gn2);
  const dag=new THREE.Group();sc.add(dag);const dg=new THREE.Mesh(new THREE.ConeGeometry(1.25,1.9,7),std("#8a7f72",0,.8));dg.position.y=.95;dag.add(dg);const kar=new THREE.Mesh(new THREE.ConeGeometry(.5,.76,7),std("#ffffff",0,.6));kar.position.y=1.52;dag.add(kar);
  const kal=new THREE.Group();sc.add(kal);const kM=std("#1580bd",0,.6);const dm=new THREE.Object3D();const kis=new THREE.InstancedMesh(new THREE.CylinderGeometry(.05,.05,.24,8),kM,64);
  const kb=new THREE.InstancedMesh(new THREE.SphereGeometry(.055,10,8),std("#f2c46b",0,.6),64);for(let i=0;i<64;i++){const x=(i%8-3.5)*.17,z=(Math.floor(i/8)-3.5)*.17,y=Math.floor(i/16)*.0;dm.position.set(x,.13+y,z);dm.updateMatrix();kis.setMatrixAt(i,dm.matrix);dm.position.set(x,.32+y,z);dm.updateMatrix();kb.setMatrixAt(i,dm.matrix)}kal.add(kis,kb);
  const lY=dyazi({boy:.42,renk:"#16213a",gen:14}),rY=dyazi({boy:.42,renk:"#16213a",gen:14});sc.add(lY,rY);
  // atom (içi boş) vs nötron yığını (boşluksuz)
  const atom=new THREE.Group();atom.position.set(-2.25,0,0);sc.add(atom);atom.add(new THREE.Mesh(new THREE.SphereGeometry(.13,16,12),std("#e0452a",0,.5)));
  const el=[];for(let i=0;i<3;i++){const r=new THREE.Group();r.rotation.set(i*1.05,i*.6,0);atom.add(r);const ps=[];for(let j=0;j<=64;j++){const b=j/64*2*PI;ps.push(V3(Math.cos(b)*1.15,Math.sin(b)*.45,0))}r.add(cizgi(ps,"#1580bd",.8));const e=new THREE.Mesh(new THREE.SphereGeometry(.07,10,8),std("#1580bd",0,.5));r.add(e);el.push(e)}
  const aY=yazi("ATOM: İÇİ BOŞ",{boy:.4,renk:"#16213a"});aY.position.set(-2.25,1.75,0);sc.add(aY);
  const yp=[];const sp=.25;for(let x=-5;x<=5;x++)for(let y=-5;y<=5;y++)for(let z=-5;z<=5;z++){const p=V3(x*sp,y*sp,z*sp);if(p.length()<1.15)yp.push(p)}yp.sort((a,b)=>a.y-b.y);
  const yg=new THREE.InstancedMesh(new THREE.SphereGeometry(.13,10,8),std("#9fd0ff",0,.4),yp.length);yp.forEach((p,i)=>{dm.position.copy(p).add(V3(2.25,0,0));dm.updateMatrix();yg.setMatrixAt(i,dm.matrix)});yg.count=0;sc.add(yg);
  const nY=yazi("NÖTRONLAR: BOŞLUK YOK",{boy:.4,renk:"#1580bd"});nY.position.set(2.25,1.75,0);sc.add(nY);
  const P={ana:{t:V3(0,0,0),d:16,w:PI/2,p:.1,ky:.1},cap:{t:V3(0,-.9,0),d:17.5,w:PI/2,p:.08,ky:.1},tz:{t:V3(0,-.4,0),d:19.5,w:PI/2,p:.12,ky:.1},atom:{t:V3(0,.1,0),d:16.5,w:PI/2,p:.1,ky:.1},kup:{t:V3(0,.4,0),d:14.5,w:PI/2,p:.1,ky:.1}};
  const MP={soru:"ana",kutle:"tz",cap:"cap",sikis:"ana",atom:"atom",kup:"kup",dag:"tz",insan:"tz",donus:"ana",son:"kup"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.06,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const ton=k=>Math.round(1e9*k).toLocaleString("tr-TR")+" TON";
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):"";const gir=on===mod?1:eob(sm(0,.3,u));
    // ana yıldız
    const nsv=mod==="soru"||mod==="cap"||mod==="sikis"||mod==="donus"||mod==="kup"||mod==="son";ns.visible=nsv;
    let nsS=1,nsP=V3(0,0,0);if(mod==="sikis")nsS=eob(sm(.55,.85,u));if(mod==="kup"||mod==="son"){nsS=.42;nsP=V3(-2.3,2.5,-2.5)}
    ns.scale.setScalar(Math.max(.001,nsS));ns.position.copy(nsP);don.rotation.y=mod==="donus"?t*lerp(.6,9,sm(.05,.4,u)):t*.35;isn.visible=mod==="donus";isM.opacity=.45*sm(.05,.3,u);
    nsY.visible=nsv&&(mod==="soru"||mod==="cap");nsY.position.set(nsP.x,nsP.y+(NR+.75)*nsS,nsP.z);nsY.scale.set(nsY.scale.x/nsY.scale.y*.62*(mod==="kup"||mod==="son"?.8:1),.62*(mod==="kup"||mod==="son"?.8:1),1);
    // şeker küpü
    const kv=mod==="soru"||mod==="kup"||mod==="son";kup.visible=kY.visible=kv;
    if(mod==="soru"){kup.position.set(2.6,-2.6,1.2);kup.scale.setScalar(.7*eob(sm(.3,.55,u)));kY.set("? TON");kY.position.set(2.6,-1.75,1.2)}
    else if(kv){const k=mod==="kup"?eio(sm(.05,.4,u)):1;kup.position.lerpVectors(nsP,V3(0,-.2,0),k);kup.scale.setScalar(lerp(.2,1.5,k));kY.position.set(.6,1.35,.5);kY.set(mod==="kup"?ton(eo(sm(.35,.9,u))):"≈ 1 MİLYAR TON")}
    kup.rotation.set(.35,t*.4+.6,.12);
    // ölçü + şehir
    const cv=mod==="cap";ol.visible=seh.visible=sY.visible=cv;ol.ilerle(cv?sm(.05,.5,u):0);seh.position.set(0,-NR-3.15,0);seh.scale.y=Math.max(.001,cv?eob(sm(.4,.7,u)):0);sY.position.set(0,-NR-3.65,.4);sY.material.opacity=cv?sm(.6,.75,u):0;
    // Güneş sıkışır
    const gv=mod==="sikis";gn.visible=gY.visible=gv;if(gv){const k=eio(sm(.08,.6,u));gn.scale.setScalar(lerp(2.3,.01,k));gn.ayar(t,1);gY.position.set(0,lerp(2.3*1.55,.2,k),0);gY.material.opacity=1-sm(.3,.5,u)}
    // terazi
    const tv=mod==="kutle"||mod==="dag"||mod==="insan";tz.visible=lY.visible=rY.visible=tv;tz.scale.setScalar(Math.max(.001,on&&MP[on]==="tz"?1:gir));
    const egim=mod==="kutle"?-.16*eio(sm(.3,.7,u)):(mod==="dag"||mod==="insan")?.12*Math.sin(t*3)*Math.max(0,1-sm(.1,.6,u)):0;kol.rotation.z=egim;
    const uc=s_=>{const x=s_*3.1;return V3(x*Math.cos(egim),-1.2+x*Math.sin(egim)+.16,0)};const L_=uc(-1),R_=uc(1);
    gn2.visible=miniN.visible=mod==="kutle";dag.visible=mod==="dag";kal.visible=mod==="insan";kup.visible=kup.visible||mod==="dag"||mod==="insan";
    if(mod==="kutle"){gn2.position.copy(L_).add(V3(0,1.15,0));gn2.ayar(t,1);miniN.position.copy(R_).add(V3(0,.32,0));lY.set("GÜNEŞ");rY.set("NÖTRON Y.");lY.position.copy(L_).add(V3(0,2.85,0));rY.position.copy(R_).add(V3(0,1.1,0))}
    if(mod==="dag"||mod==="insan"){kup.position.copy(L_).add(V3(0,.3,0));kup.scale.setScalar(.55);kY.visible=false;lY.set("ŞEKER KÜPÜ");lY.position.copy(L_).add(V3(0,1.1,0));
      if(mod==="dag"){dag.position.copy(R_);dag.scale.setScalar(Math.max(.001,eob(sm(.1,.35,u))));rY.set("BİR DAĞ")}else{kal.position.copy(R_);kal.scale.setScalar(Math.max(.001,eob(sm(.1,.35,u))));rY.set("TÜM İNSANLAR")}rY.position.copy(R_).add(V3(0,2.4,0))}
    // atom vs yığın
    const av=mod==="atom";atom.visible=aY.visible=nY.visible=av;el.forEach((e,i)=>{const b=t*2.2+i*2.1;e.position.set(Math.cos(b)*1.15,Math.sin(b)*.45,0)});atom.scale.setScalar(Math.max(.001,av?gir:0));
    yg.count=av?Math.round(yp.length*eio(sm(.35,.85,u))):0;nY.material.opacity=av?sm(.35,.5,u):0;
    const A=poz(on||mod,0),B=poz(mod,u);const k=eio(sm(0,.35,u));c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= KAYNAT: 1 litre suyu kaynatmak kaç Wh, kaç telefon ================= */
S.kaynat=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  // cam su ısıtıcısı
  const ks=new THREE.Group();sc.add(ks);const KR=.62,KH=1.55;
  const tab=new THREE.Mesh(new THREE.CylinderGeometry(KR+.12,KR+.16,.18,32),std("#1b2233",.3,.5));tab.position.y=.09;ks.add(tab);
  const alt_=new THREE.Mesh(new THREE.CylinderGeometry(KR+.02,KR+.05,.16,32),std("#eef1f6",.3,.4));alt_.position.y=.26;ks.add(alt_);
  const cm=new THREE.Mesh(new THREE.CylinderGeometry(KR*.92,KR,KH,32,1,true),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.22,depthWrite:false,side:THREE.DoubleSide}));cm.position.y=.34+KH/2;ks.add(cm);
  const kp=new THREE.Mesh(new THREE.CylinderGeometry(KR*.95,KR*.92,.14,32),std("#eef1f6",.3,.4));kp.position.y=.34+KH+.07;ks.add(kp);const tut=new THREE.Mesh(new THREE.SphereGeometry(.09,12,8),std("#1b2233"));tut.position.y=.34+KH+.18;ks.add(tut);
  const sap=new THREE.Mesh(new THREE.TorusGeometry(.5,.07,10,24,PI),std("#1b2233",.2,.5));sap.position.set(-KR-.05,.34+KH/2+.05,0);sap.rotation.z=PI/2;ks.add(sap);
  const ag=new THREE.Mesh(new THREE.ConeGeometry(.16,.4,16,1,true),std("#eef1f6",.3,.4,{side:THREE.DoubleSide}));ag.position.set(KR+.08,.34+KH-.12,0);ag.rotation.z=-PI/2-.5;ks.add(ag);
  const suM=new THREE.MeshBasicMaterial({color:L("#6fb6e8"),transparent:true,opacity:.62,depthWrite:false});const su=new THREE.Mesh(new THREE.CylinderGeometry(KR*.9,KR*.97,1,32),suM);su.userData.kabuk=1;ks.add(su);
  const sut=cizgi(Array.from({length:49},(_,i)=>{const a=i/48*2*PI;return V3(Math.cos(a)*KR*.93,0,Math.sin(a)*KR*.93)}),"#1580bd",1);ks.add(sut);
  const kab=[];for(let i=0;i<24;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.035+rnd()*.03,8,6),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.9,depthWrite:false}));b.userData.kabuk=1;b.userData.f=[rnd()*2*PI,rnd()*.45,rnd()];ks.add(b);kab.push(b)}
  const buh=[];for(let i=0;i<10;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.14,12,8),new THREE.MeshBasicMaterial({color:L("#c9ccd3"),transparent:true,opacity:.5,depthWrite:false}));b.userData.kabuk=1;sc.add(b);buh.push(b)}
  const lY=yazi("1 LİTRE SU",{boy:.3,renk:"#1580bd"});lY.position.set(0,2.3,0);sc.add(lY);
  // termometre
  const TX=-1.45,TH=2.2;const tc=new THREE.Mesh(new THREE.CylinderGeometry(.12,.12,TH,16),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.5,depthWrite:false}));tc.position.set(TX,.35+TH/2,0);sc.add(tc);
  const tk=new THREE.Mesh(new THREE.SphereGeometry(.2,16,12),std("#e0452a",0,.5));tk.position.set(TX,.25,0);sc.add(tk);
  const td=new THREE.Mesh(new THREE.CylinderGeometry(.075,.075,1,12),std("#e0452a",0,.5));sc.add(td);const tS=dyazi({boy:.34,renk:"#e0452a",gen:7});tS.position.set(TX,.35+TH+.35,0);sc.add(tS);
  [15,100].forEach(v=>{const y=.35+TH*v/105;const l=cizgi([V3(TX+.14,y,0),V3(TX+.3,y,0)],"#16213a",1);sc.add(l)});
  // enerji sayacı + Wh sütunu
  const jS=dyazi({boy:.36,renk:"#de8400",gen:14});jS.position.set(0,3.05,0);sc.add(jS);
  const WX=1.45,WH=2.2;const wc=new THREE.Mesh(new THREE.BoxGeometry(.55,WH+.06,.4),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.5,depthWrite:false}));wc.position.set(WX,.35+WH/2,0);sc.add(wc);
  const wd=new THREE.Mesh(new THREE.BoxGeometry(.47,1,.32),std("#19c46c",0,.5));sc.add(wd);const wS=dyazi({boy:.34,renk:"#13a35a",gen:7});wS.position.set(WX,.35+WH+.35,0);sc.add(wS);
  // ısı kaybı dalgaları
  const dal=[];for(let i=0;i<6;i++){const l=cizgi(Array.from({length:20},()=>V3(0,0,0)),"#e0452a",.8);sc.add(l);dal.push(l)}
  // yan alan: 5 telefon (x=12)
  const PX=12;const tel=[];for(let i=0;i<5;i++){const et=ekranTex();const p=telefon({tex:et});p.position.set(PX+(i-2)*.95,1.2,0);sc.add(p);tel.push(p)}
  const pY=dyazi({boy:.42,renk:"#13a35a",gen:10});pY.position.set(PX,2.45,0);sc.add(pY);
  // yan alan: kronometre (x=-12)
  const CX=-12;const kr=new THREE.Group();kr.position.set(CX,1.5,0);sc.add(kr);kr.add(new THREE.Mesh(new THREE.CircleGeometry(1.0,64),bas("#ffffff")));
  const kc=[];for(let i=0;i<=96;i++){const a=i/96*2*PI;kc.push(V3(Math.cos(a),Math.sin(a),.01))}kr.add(cizgi(kc,"#16213a",1));
  for(let i=0;i<4;i++){const a=PI/2-i/4*2*PI;kr.add(cizgi([V3(Math.cos(a)*.8,Math.sin(a)*.8,.02),V3(Math.cos(a)*.95,Math.sin(a)*.95,.02)],"#16213a",1))}
  const kdol=new THREE.Mesh(new THREE.CircleGeometry(.84,64,PI/2,.001),bas("#f0a020",{transparent:true,opacity:.7}));kdol.position.z=.015;kr.add(kdol);
  const kib=new THREE.Mesh(new THREE.BoxGeometry(.05,.8,.02),bas("#e0452a"));kib.geometry.translate(0,.4,0);kib.position.z=.03;kr.add(kib);const kbt=new THREE.Mesh(new THREE.BoxGeometry(.24,.18,.1),std("#1b2233"));kbt.position.set(0,1.1,0);kr.add(kbt);
  const krS=dyazi({boy:.42,renk:"#e0452a",gen:8});krS.position.set(CX,.05,.2);sc.add(krS);const krY=yazi("4 DAKİKALIK KADRAN",{boy:.22,renk:"#16213a"});krY.position.set(CX,-.45,.2);sc.add(krY);
  const P={ana:{t:V3(0,1.45,0),d:11,w:PI/2-.08,p:.14,ky:.1},yak:{t:V3(0,1.3,0),d:9.8,w:PI/2-.2,p:.18,ky:.1},tel:{t:V3(PX,1.35,0),d:12,w:PI/2,p:.08,ky:.1},kr:{t:V3(CX,1.2,0),d:8.4,w:PI/2,p:.06,ky:.1}};
  const MP={soru:"ana",isi:"yak",fark:"ana",hesap:"ana",wh:"ana",telefon:"tel",sure:"kr",kayip:"yak",ipucu:"ana",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const f0=v=>v.toLocaleString("tr-TR");
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // sıcaklık (°C)
    let T=15;if(mod==="fark")T=lerp(15,100,eio(sm(.3,.85,u)));else if(["hesap","wh","kayip","son","telefon","sure"].includes(mod))T=100;else if(mod==="ipucu")T=lerp(15,100,eio(sm(.45,.9,u)));
    const kay=T>=99;td.scale.y=Math.max(.001,TH*T/105);td.position.set(TX,.35+TH*T/105/2,0);tS.set(Math.round(T)+" °C");
    // su seviyesi (1 L → ipucunda ½ L)
    const sv=mod==="ipucu"?lerp(1,.5,eio(sm(.05,.4,u))):1;const sh_=KH*.78*sv;su.scale.y=sh_;su.position.y=.36+sh_/2;sut.position.y=.36+sh_+.002;
    suM.color=L("#6fb6e8").lerp(L("#f0a020"),.35*(T-15)/85);lY.material.opacity=mod==="ipucu"?0:1;
    kab.forEach(b=>{const[a,r,f]=b.userData.f;const y=((t*.9+f)%1);b.visible=kay;b.position.set(Math.cos(a)*r,.4+y*sh_,Math.sin(a)*r)});
    buh.forEach((b,i)=>{const q=((t*.35+i/buh.length)%1);b.visible=kay;b.position.set(KR+.3+q*.9+Math.sin(t+i)*.1,.34+KH-.1+q*1.4,0);b.scale.setScalar(.6+q*1.6);b.material.opacity=.5*(1-q)});
    // jul sayacı
    const jv=false;jS.visible=jv;if(mod==="isi")jS.set(f0(Math.round(4184*eo(sm(.15,.5,u))))+" J / °C");if(mod==="hesap")jS.set(f0(Math.round(355640*eo(sm(.2,.75,u))))+" J");
    // Wh sütunu
    const wv=mod==="wh"||mod==="ipucu"||mod==="son";wc.visible=wd.visible=wS.visible=wv;let wk=mod==="wh"?eio(sm(.15,.7,u)):1;let wh=99*wk;if(mod==="ipucu"){wh=lerp(99,49.5,eio(sm(.05,.4,u)));wk=wh/99}
    wd.scale.y=Math.max(.001,WH*wk);wd.position.set(WX,.35+WH*wk/2,0);wS.set(Math.round(wh)+" Wh");
    // kayıp dalgaları
    const dv=mod==="kayip";dal.forEach((l,j)=>{l.visible=dv;if(!dv)return;const s_=j%2?1:-1,y0=.6+Math.floor(j/2)*.45;const ps=[];for(let q=0;q<20;q++){const v=q/19;ps.push(V3(s_*(KR+.15+v*.9),y0+Math.sin(v*9-t*4+j)*.06,0))}l.geometry.setFromPoints(ps);l.material.opacity=.8*sm(.1,.35,u)});
    // telefonlar
    const tk_=mod==="telefon"?eio(sm(.1,.85,u))*5:5;tel.forEach((p,i)=>{p.rotation.y=Math.sin(t*.6+i)*.15;p.ekran.ciz(cl(tk_-i),undefined)});pY.set(Math.min(5,Math.floor(tk_+.001))+" TELEFON");
    // kronometre (178 sn)
    const kk=mod==="sure"?eio(sm(.1,.8,u)):1;const fr=178*kk/240;kib.rotation.z=-fr*2*PI;kdol.geometry.dispose();kdol.geometry=new THREE.CircleGeometry(.84,64,PI/2-fr*2*PI,Math.max(.001,fr*2*PI));krS.set(Math.round(178*kk)+" SN");
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.k!==B.k&&Math.abs(P[A.k].t.x-P[B.k].t.x)>5?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= KAÇIŞ: kara delikten kaçmak için ne kadar hız ================= */
function roket(){const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.CylinderGeometry(.13,.13,.62,20),std("#eef1f6",.2,.4));g.add(gv);
  const bur=new THREE.Mesh(new THREE.ConeGeometry(.13,.3,20),std("#e0452a",0,.5));bur.position.y=.46;g.add(bur);
  const pen=new THREE.Mesh(new THREE.CircleGeometry(.055,16),bas("#1580bd"));pen.position.set(0,.12,.131);g.add(pen);
  for(let i=0;i<3;i++){const k=new THREE.Mesh(new THREE.BoxGeometry(.02,.2,.16),std("#1b2233",.2,.5));const a=i/3*2*PI;k.position.set(Math.cos(a)*.15,-.24,Math.sin(a)*.15);k.rotation.y=-a;g.add(k)}
  const al=new THREE.Mesh(new THREE.ConeGeometry(.1,.42,16),new THREE.MeshBasicMaterial({color:L("#f0a020"),transparent:true,opacity:.9,depthWrite:false}));al.rotation.z=PI;al.position.y=-.52;al.userData.kabuk=1;g.add(al);g.alev=al;return g}
function diskTex(){const c=document.createElement("canvas");c.width=c.height=256;const x=c.getContext("2d");const g=x.createRadialGradient(128,128,40,128,128,128);
  g.addColorStop(0,"rgba(255,240,180,1)");g.addColorStop(.45,"rgba(255,180,60,1)");g.addColorStop(.75,"rgba(230,110,30,.75)");g.addColorStop(1,"rgba(200,80,20,0)");x.fillStyle=g;x.fillRect(0,0,256,256);
  x.globalCompositeOperation="destination-out";for(let i=0;i<14;i++){x.beginPath();x.arc(128,128,50+i*5.5,i*.9,i*.9+2.2);x.lineWidth=1.4;x.strokeStyle="rgba(0,0,0,.45)";x.stroke()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.kacis=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.4);dl.position.set(5,7,9);sc.add(dl);
  const EX=16,SX=-16,KX=32;
  // kara delik
  const kd=new THREE.Group();sc.add(kd);const KR=1.25;kd.add(new THREE.Mesh(new THREE.SphereGeometry(KR,64,48),new THREE.MeshBasicMaterial({color:L("#0b0d12")})));
  const dg=new THREE.Group();dg.rotation.x=PI/2-.32;kd.add(dg);const dk=new THREE.Mesh(new THREE.RingGeometry(KR*1.35,KR*3.1,128,2),new THREE.MeshBasicMaterial({map:diskTex(),transparent:true,depthWrite:false,side:THREE.DoubleSide}));dg.add(dk);
  const uf=new THREE.Group();uf.userData.bb=1;kd.add(uf);const up=[];for(let i=0;i<=128;i++){const a=i/128*2*PI;up.push(V3(Math.cos(a)*KR*1.12,Math.sin(a)*KR*1.12,0))}const ufc=cizgi(up,"#e0452a",1,.12);uf.add(ufc);
  const ufY=yazi("OLAY UFKU",{boy:.42,renk:"#e0452a"});sc.add(ufY);
  const kdY=yazi("KARA DELİK",{boy:.5,renk:"#16213a"});sc.add(kdY);
  // ışık parçacıkları (ufuk)
  const fo=[];for(let i=0;i<12;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.07,10,8),bas(i<8?"#de8400":"#13a35a"));s.userData.f=[i/12*2*PI+rnd()*.3,rnd()];sc.add(s);fo.push(s)}
  // roket
  const rk=roket();sc.add(rk);const iz=cizgi(Array.from({length:60},()=>V3(0,0,0)),"#1580bd",.8,.08);sc.add(iz);
  const hS=dyazi({boy:.5,renk:"#e0452a",gen:12});sc.add(hS);
  // Dünya
  const e=dunya(1.2);e.position.set(EX,0,0);sc.add(e);const eY=yazi("DÜNYA",{boy:.45,renk:"#1580bd"});sc.add(eY);
  const mis=new THREE.Group();sc.add(mis);mis.add(new THREE.Mesh(new THREE.SphereGeometry(.3,32,24),new THREE.MeshBasicMaterial({color:L("#9fd8ff"),transparent:true,opacity:.55,depthWrite:false})));
  const mic=new THREE.Mesh(new THREE.TorusGeometry(.13,.05,8,24),bas("#e0452a"));mic.rotation.x=.8;mis.add(mic);const misY=yazi("MİSKET",{boy:.3,renk:"#16213a"});sc.add(misY);
  const kE=new THREE.Mesh(new THREE.SphereGeometry(.3,32,24),new THREE.MeshBasicMaterial({color:L("#0b0d12")}));sc.add(kE);const kEY=dyazi({boy:.3,renk:"#16213a",gen:14});sc.add(kEY);
  // ışık turu
  const tp=[];for(let i=0;i<=128;i++){const a=i/128*2*PI;tp.push(V3(EX+Math.cos(a)*1.55,0,Math.sin(a)*1.55))}const tc=cizgi(tp,"#de8400",.7,.1);sc.add(tc);
  const ft=new THREE.Mesh(new THREE.SphereGeometry(.12,12,8),bas("#f0a020"));sc.add(ft);const fiz=[];for(let i=0;i<10;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.1-i*.008,8,6),new THREE.MeshBasicMaterial({color:L("#f0a020"),transparent:true,opacity:.6-i*.05,depthWrite:false}));s.userData.kabuk=1;sc.add(s);fiz.push(s)}
  const tS=dyazi({boy:.48,renk:"#de8400",gen:12});sc.add(tS);
  // Güneş
  const gn=gunes(2);gn.position.set(SX,0,0);sc.add(gn);const gY=yazi("GÜNEŞ",{boy:.5,renk:"#de8400"});sc.add(gY);
  const kS=new THREE.Mesh(new THREE.SphereGeometry(.22,32,24),new THREE.MeshBasicMaterial({color:L("#0b0d12")}));kS.position.set(SX,0,0);sc.add(kS);const rS=dyazi({boy:.45,renk:"#16213a",gen:16});sc.add(rS);
  // kat: sütunlar
  const CH=2.4;const s1=new THREE.Mesh(new THREE.BoxGeometry(.7,1,.4),std("#1580bd",0,.5));const s2=new THREE.Mesh(new THREE.BoxGeometry(.7,1,.4),std("#f0a020",0,.5));sc.add(s1,s2);
  const zm=new THREE.Mesh(new THREE.BoxGeometry(3.6,.05,.6),std("#1b2233",.2,.5));zm.position.set(KX,-1.62,0);sc.add(zm);
  const c1=yazi("DÜNYA'DAN KAÇIŞ",{boy:.26,renk:"#1580bd"}),c2=yazi("IŞIK HIZI",{boy:.3,renk:"#de8400"});sc.add(c1,c2);const v1=yazi("11,2 km/s",{boy:.3,renk:"#1580bd"}),v2=dyazi({boy:.36,renk:"#de8400",gen:12});sc.add(v1,v2);
  const P={kd:{t:V3(0,.2,0),d:15,w:PI/2,p:.2,ky:.11},kdy:{t:V3(0,.2,0),d:14,w:PI/2-.1,p:.28,ky:.11},e:{t:V3(EX,.3,0),d:12.5,w:PI/2,p:.1,ky:.1},ey:{t:V3(EX,.2,0),d:6.5,w:PI/2,p:.2,ky:.1},ei:{t:V3(EX,.3,0),d:12.5,w:PI/2,p:.25,ky:.11},
    s:{t:V3(SX,.2,0),d:19,w:PI/2,p:.1,ky:.1},k:{t:V3(KX,-.4,0),d:11.5,w:PI/2,p:.06,ky:.11}};
  const MP={soru:"kd",dunya:"e",gunes:"s",sikis:"s",misket:"ey",isik:"ei",ufuk:"kdy",kat:"k",son:"kd"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"kd",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.06,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const izYol=(f,n)=>{const ps=[];for(let i=0;i<60;i++)ps.push(f(i/59*n));iz.geometry.setFromPoints(ps)};
  const rkYon=(p,q)=>{const d=q.clone().sub(p);if(d.lengthSq()<1e-6)return;rk.quaternion.setFromUnitVectors(V3(0,1,0),d.normalize())};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const kdv=mod==="soru"||mod==="ufuk"||mod==="son";kd.visible=kdv;dk.rotation.z=-t*.35;kdY.visible=false;kdY.position.set(0,KR*3.05,0);
    uf.visible=ufY.visible=mod==="ufuk"||mod==="son";ufc.material.opacity=mod==="ufuk"?sm(.05,.3,u):.8;ufY.position.set(0,-KR-.75,1.2);ufY.material.opacity=mod==="ufuk"?sm(.15,.35,u):1;
    fo.forEach((s,i)=>{s.visible=mod==="ufuk";if(!s.visible)return;const[a,ph]=s.userData.f;const q=(t*.35+ph)%1;if(i<8){const r=lerp(3.6,KR*.6,q);const b=a+q*2.2;s.position.set(Math.cos(b)*r,Math.sin(b)*r*.8,.6);s.scale.setScalar(r<KR?.001:1)}else{const r=lerp(KR*1.3,4.2,q);s.position.set(Math.cos(a)*r,Math.sin(a)*r*.8,.6);s.scale.setScalar(1-q*.5)}});
    // roket
    rk.visible=iz.visible=hS.visible=mod==="soru"||mod==="dunya"||mod==="gunes"||mod==="son";rk.alev.scale.setScalar(.8+Math.sin(t*40)*.2);
    if(mod==="soru"){const p0=V3(2.2,1.9,.8);rk.position.copy(p0).add(V3(Math.sin(t*1.3)*.05,Math.sin(t*2)*.08,0));rk.quaternion.setFromUnitVectors(V3(0,1,0),V3(.55,.83,0).normalize());rk.scale.setScalar(1.2);iz.visible=false;hS.visible=false}
    else if(mod==="dunya"){const f=q=>{const a=lerp(.0,.95,q);const r=1.25+q*q*2.9;return V3(EX+Math.sin(a)*r,Math.cos(a)*r,0)};const k=eio(sm(.08,.9,u));rk.position.copy(f(k));rkYon(f(Math.max(0,k-.01)),f(k+.01));rk.scale.setScalar(.9);izYol(f,k);
      hS.set((11.2*eo(sm(.08,.75,u))).toLocaleString("tr-TR",{minimumFractionDigits:1,maximumFractionDigits:1})+" km/s");hS.position.set(EX-1.4,2.0,0)}
    else if(mod==="gunes"){const f=q=>{const a=lerp(-.25,.6,q);const r=2.2+q*q*2.0;return V3(SX+Math.sin(a)*r,Math.cos(a)*r,0)};const k=eio(sm(.08,.9,u));rk.position.copy(f(k));rkYon(f(Math.max(0,k-.01)),f(k+.01));rk.scale.setScalar(1.1);izYol(f,k);
      hS.set(Math.round(617*eo(sm(.08,.75,u)))+" km/s");hS.position.set(SX-3.2,3.0,0)}
    else if(mod==="son"){const k=eio(sm(.1,.95,u));const p=V3(lerp(2.4,KR*.8,k),lerp(2.0,.3,k),.8);rk.position.copy(p);rk.quaternion.setFromUnitVectors(V3(0,1,0),V3(.55,.83,0).normalize());rk.scale.setScalar(Math.max(.001,lerp(1.2,.2,sm(.5,1,u))));iz.visible=false;hS.set("> 299.792 km/s");hS.position.set(0,2.0,.5);}
    iz.material.opacity=.8;
    // Dünya
    const ev=mod==="dunya"||mod==="misket"||mod==="isik";e.visible=ev;e.ayar(t,{rot:1.2});let es=1;if(mod==="misket")es=lerp(1,.25,eio(sm(.08,.45,u)));e.scale.setScalar(es);e.visible=ev&&!(mod==="misket"&&u>.45);
    eY.visible=mod==="dunya";eY.position.set(EX-1.9,-.9,0);
    const mv=mod==="misket";mis.visible=misY.visible=kE.visible=kEY.visible=mv;if(mv){const k=sm(.45,.6,u);kE.position.set(EX-.55,0,0);kE.scale.setScalar(Math.max(.001,eob(k)));mis.position.set(EX+.55,0,0);mis.scale.setScalar(Math.max(.001,eob(sm(.55,.75,u))));mic.rotation.y=t*.8;
      misY.position.set(EX+.55,-.65,0);misY.material.opacity=sm(.6,.75,u);kEY.position.set(EX,.85,0);kEY.set(u<.45?"":"DÜNYA: 9 mm");kEY.material.opacity=k}
    const iv=mod==="isik";tc.visible=ft.visible=tS.visible=iv;fiz.forEach(s=>s.visible=iv);if(iv){const tur=7.5*eio(sm(.08,.9,u));const a=tur*2*PI;ft.position.set(EX+Math.cos(a)*1.55,0,Math.sin(a)*1.55);
      fiz.forEach((s,i)=>{const b=a-(i+1)*.12;s.position.set(EX+Math.cos(b)*1.55,0,Math.sin(b)*1.55)});tS.set(tur.toLocaleString("tr-TR",{minimumFractionDigits:1,maximumFractionDigits:1})+" TUR");tS.position.set(EX,1.8,0)}
    // Güneş
    const gv=mod==="gunes"||mod==="sikis";gn.visible=gY.visible=gv;let gs=1;if(mod==="sikis")gs=Math.max(.001,1-eio(sm(.1,.6,u)));gn.scale.setScalar(gs);gn.ayar(t,1);gY.position.set(SX+3.2,2.6,0);gY.material.opacity=mod==="sikis"?1-sm(.4,.55,u):1;
    kS.visible=rS.visible=mod==="sikis";if(mod==="sikis"){kS.scale.setScalar(Math.max(.001,eob(sm(.55,.72,u))));const k=eio(sm(.1,.6,u));const r=Math.exp(lerp(Math.log(695700),Math.log(3),k));rS.set("YARIÇAP: "+Math.round(r).toLocaleString("tr-TR")+" km");rS.position.set(SX,2.4,0)}
    // kat
    const kv=mod==="kat";[s1,s2,zm,c1,c2,v1,v2].forEach(x=>x.visible=kv);if(kv){const k=eio(sm(.1,.7,u));const h2=Math.max(.001,CH*k),h1=.03;s1.scale.y=h1;s1.position.set(KX-1,-1.6+h1/2,0);s2.scale.y=h2;s2.position.set(KX+1,-1.6+h2/2,0);
      c1.position.set(KX-1,-2.05,0);c2.position.set(KX+1,-2.05,0);v1.position.set(KX-1,-1.2,0);v2.set(Math.round(299792*k).toLocaleString("tr-TR")+" km/s");v2.position.set(KX+1,-1.6+h2+.4,0)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.p.distanceTo(B.p)>12?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= BUZDOLABI: günde kaç kWh ================= */
function etiketTex(){const c=document.createElement("canvas");c.width=256;c.height=420;const x=c.getContext("2d");x.fillStyle="#ffffff";x.fillRect(0,0,256,420);x.strokeStyle="#16213a";x.lineWidth=6;x.strokeRect(3,3,250,414);
  const R=["#13a35a","#55b848","#b8d23a","#f2e630","#f2b52a","#e8722a","#e0452a"];"ABCDEFG".split("").forEach((h,i)=>{const w=90+i*18,y=30+i*36;x.fillStyle=R[i];x.beginPath();x.moveTo(16,y);x.lineTo(16+w,y);x.lineTo(16+w+14,y+15);x.lineTo(16+w,y+30);x.lineTo(16,y+30);x.fill();x.fillStyle="#ffffff";x.font='700 24px "Space Mono"';x.fillText(h,24,y+24)});
  x.fillStyle="#16213a";x.beginPath();x.moveTo(250,30+3*36);x.lineTo(212,30+3*36);x.lineTo(198,45+3*36);x.lineTo(212,60+3*36);x.lineTo(250,60+3*36);x.fill();
  x.fillStyle="#16213a";x.font='700 38px "Space Mono"';x.textAlign="center";x.fillText("181",128,325);x.font='700 26px "Space Mono"';x.fillText("kWh / yıl",128,362);const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=8;return t}
function ampul(){const g=new THREE.Group();const cm=new THREE.MeshBasicMaterial({color:L("#ffd45a"),transparent:true,opacity:.95});const k=new THREE.Mesh(new THREE.SphereGeometry(.28,24,16),cm);k.position.y=.42;g.add(k);
  const b=new THREE.Mesh(new THREE.CylinderGeometry(.13,.11,.24,16),std("#9aa3b5",.6,.4));b.position.y=.1;g.add(b);g.cam=cm;return g}
S.buzdolabi=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const FW=1.5,FH=3.6,FD=1.3,PX=14,CX=-14;
  const bd=new THREE.Group();sc.add(bd);const gov=new THREE.Mesh(new THREE.BoxGeometry(FW,FH,FD),std("#eef1f6",.2,.45));gov.position.y=FH/2+.05;bd.add(gov);
  const kap1=new THREE.Mesh(new THREE.BoxGeometry(FW-.04,FH*.6,.08),std("#f7f8fa",.2,.4));kap1.position.set(0,FH*.69+.05,FD/2+.05);bd.add(kap1);
  const kap2=new THREE.Mesh(new THREE.BoxGeometry(FW-.04,FH*.37,.08),std("#f7f8fa",.2,.4));kap2.position.set(0,FH*.2+.05,FD/2+.05);bd.add(kap2);
  [[FH*.55,.9],[FH*.33,.55]].forEach(([y,h])=>{const t=new THREE.Mesh(new THREE.BoxGeometry(.07,h,.08),std("#9aa3b5",.7,.3));t.position.set(-FW/2+.18,y+.05,FD/2+.14);bd.add(t)});
  const et=new THREE.Mesh(new THREE.PlaneGeometry(.62,1.02),new THREE.MeshBasicMaterial({map:etiketTex()}));et.position.set(.25,FH*.72+.05,FD/2+.095);bd.add(et);
  const kmp=new THREE.Mesh(new THREE.BoxGeometry(.5,.38,.45),std("#1b2233",.4,.5));kmp.position.set(FW/2+.4,.2,-.1);bd.add(kmp);const kmY=yazi("MOTOR",{boy:.24,renk:"#16213a"});kmY.position.set(FW/2+.4,.7,-.1);sc.add(kmY);
  const bob=new THREE.Group();bd.add(bob);for(let i=0;i<9;i++){const l=cizgi([V3(-.6,.8+i*.27,-FD/2-.08),V3(.6,.8+i*.27,-FD/2-.08)],"#16213a",1);bob.add(l)}
  const tit=[];for(let i=0;i<4;i++){const l=cizgi(Array.from({length:14},()=>V3(0,0,0)),"#e0452a",.8);sc.add(l);tit.push(l)}
  
  // kWh sütunları
  const KH=2.6/477;const k1=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.5),std("#19c46c",0,.5)),k0=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.5),std("#5d6679",0,.6));sc.add(k1,k0);
  const k1S=dyazi({boy:.32,renk:"#13a35a",gen:10}),k0S=dyazi({boy:.32,renk:"#16213a",gen:10});sc.add(k1S,k0S);const y1=yazi("2020",{boy:.3,renk:"#13a35a"}),y0=yazi("1990",{boy:.3,renk:"#16213a"});sc.add(y1,y0);
  const dil=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.5),std("#f0a020",0,.5));sc.add(dil);const dS=dyazi({boy:.32,renk:"#de8400",gen:14});sc.add(dS);
  // LED ampuller
  const am=[0,1,2].map(i=>{const a=ampul();a.position.set(1.7+i*.75,.0,1.2);sc.add(a);return a});const aS=dyazi({boy:.4,renk:"#de8400",gen:10});aS.position.set(2.45,1.35,1.2);sc.add(aS);
  // aç-kapa grafiği
  const gr=cizgi(Array.from({length:200},()=>V3(0,0,0)),"#1580bd",1);sc.add(gr);const gA=yazi("AÇIK",{boy:.24,renk:"#13a35a"}),gK=yazi("KAPALI",{boy:.24,renk:"#16213a"});sc.add(gA,gK);const gE=cizgi([V3(1.9,2.05,.4),V3(4.5,2.05,.4)],"#16213a",.4);sc.add(gE);
  // telefonlar
  const tel=[];for(let i=0;i<26;i++){const p=telefon({tex:ekranTex()});const r=Math.floor(i/9),cI=i%9;p.position.set(PX+(cI-4)*.5,2.2-r*.92,0);p.scale.setScalar(.5);sc.add(p);tel.push(p)}
  const pS=dyazi({boy:.45,renk:"#13a35a",gen:12});pS.position.set(PX,3.2,0);sc.add(pS);
  // su ısıtıcıları
  const cy=[0,1,2,3,4].map(i=>{const k=caydanlik();k.position.set(CX+(i-2)*1.15,0,0);sc.add(k);return k});const cyS=dyazi({boy:.42,renk:"#de8400",gen:12});cyS.position.set(CX,2.0,0);sc.add(cyS);
  const buh=[];for(let i=0;i<15;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.1,10,8),new THREE.MeshBasicMaterial({color:L("#c9ccd3"),transparent:true,opacity:.5,depthWrite:false}));b.userData.kabuk=1;sc.add(b);buh.push(b)}
  const P={ana:{t:V3(.6,2.1,0),d:14.5,w:PI/2-.35,p:.14,ky:.09},yan:{t:V3(1.5,1.9,0),d:14.5,w:PI/2-.25,p:.12,ky:.09},arka:{t:V3(1.6,1.9,0),d:13.5,w:PI/2-.15,p:.12,ky:.09},tel:{t:V3(PX,1.5,0),d:12.5,w:PI/2,p:.06,ky:.1},cy:{t:V3(CX,.9,0),d:16.5,w:PI/2,p:.16,ky:.1}};
  const MP={soru:"ana",etiket:"ana",yil:"yan",gun:"yan",telefon:"tel",guc:"yan",motor:"arka",eski:"yan",kaynat:"cy",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const f1=v=>v.toLocaleString("tr-TR",{minimumFractionDigits:1,maximumFractionDigits:1});
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    et.scale.setScalar(mod==="etiket"?lerp(1,1.35,eob(sm(.1,.4,u))):1);
    // motor: aç/kapa (periyot 2,4 sn, %40 açık)
    const calis=mod==="motor"?((t%2.4)<1.0):(mod==="soru");kmY.visible=mod==="motor";kmp.position.x=calis?Math.sin(t*90)*.012:0;
    tit.forEach((l,j)=>{l.visible=calis;if(!calis)return;const ps=[];for(let q=0;q<14;q++){const v=q/13;ps.push(V3(FW/2+.15+j*.17+Math.sin(v*10-t*8+j)*.04,.45+v*.5,.2))}l.geometry.setFromPoints(ps)});
    const gv=mod==="motor";gr.visible=gA.visible=gK.visible=gE.visible=gv;if(gv){const ps=[];const n=200,sh=sm(.05,.85,u);for(let i=0;i<n;i++){const v=i/(n-1);const tt=v*7.2;const on_=(tt%2.4)<1.0;ps.push(V3(1.9+v*2.6*sh,on_?2.75:2.15,.4))}gr.geometry.setFromPoints(ps);gA.position.set(1.95,3.05,.4);gK.position.set(2.15,1.85,.4)}
    // sütunlar
    const kv=mod==="yil"||mod==="gun"||mod==="eski";k1.visible=k1S.visible=y1.visible=kv;let v1=181;if(mod==="yil")v1=181*eio(sm(.1,.6,u));const h1=Math.max(.001,v1*KH);k1.scale.y=h1;k1.position.set(1.8,h1/2,.2);k1S.set(Math.round(v1)+" kWh");k1S.position.set(1.8,h1+.35,.2);y1.position.set(1.8,-.28,.6);
    const ev=mod==="eski";k0.visible=k0S.visible=y0.visible=ev;if(ev){const v0=477*eio(sm(.1,.6,u));const h0=Math.max(.001,v0*KH);k0.scale.y=h0;k0.position.set(2.8,h0/2,.2);k0S.set(Math.round(v0)+" kWh");k0S.position.set(2.8,h0+.35,.2);y0.position.set(2.8,-.28,.6)}
    const dv=mod==="gun";dil.visible=dS.visible=dv;if(dv){const k=eio(sm(.15,.6,u));const s=lerp(.004,.6,k);dil.scale.set(lerp(1,1,k),s/.6*.6/1,lerp(1,1,k));dil.scale.y=Math.max(.004,s);dil.position.set(lerp(1.8,3.2,k),lerp(h1,1.7,k),lerp(.2,.4,k));dS.set(k>.6?"≈ 0,5 kWh / GÜN":"");dS.position.set(3.2,2.4,.4)}
    // ampuller
    const av=mod==="guc";am.forEach((a,i)=>{a.visible=av;a.scale.setScalar(Math.max(.001,eob(sm(.1+i*.1,.35+i*.1,u))));a.cam.opacity=i<2?.95:.35;a.cam.color=L(i<2?"#ffd45a":"#e8e4d0")});aS.visible=av;aS.set("≈ 21 W");
    // telefonlar
    const tk=mod==="telefon"?eio(sm(.08,.85,u))*26:26;tel.forEach((p,i)=>{p.rotation.y=Math.sin(t*.6+i)*.12;p.ekran.ciz(cl(tk-i),"")});pS.set(Math.min(26,Math.floor(tk+.001))+" TELEFON");
    // ısıtıcılar
    const ck=mod==="kaynat"?eio(sm(.08,.85,u))*5:5;buh.forEach((b,i)=>{const j=i%5;const on_=ck>j+.95;b.visible=on_;const q=((t*.4+i/15)%1);b.position.set(CX+(j-2)*1.15+.3+q*.3,1.0+q*1.0,0);b.scale.setScalar(.6+q*1.4);b.material.opacity=.5*(1-q)});cyS.set(Math.min(5,Math.floor(ck+.05))+" × 1 L SU");
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.p.distanceTo(B.p)>10?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ================= VENÜS: gün mü uzun, yıl mı? ================= */
function venusTex(){const c=document.createElement("canvas");c.width=1024;c.height=512;const x=c.getContext("2d");x.fillStyle="#ecd39a";x.fillRect(0,0,1024,512);
  let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;
  for(let i=0;i<150;i++){const py=r()*512,px=r()*1024,w=120+r()*380,h=8+r()*26;x.fillStyle=r()<.5?`rgba(205,150,70,${.25+r()*.3})`:`rgba(250,236,200,${.3+r()*.3})`;x.beginPath();x.ellipse(px,py,w,h,(r()-.5)*.25,0,6.283);x.fill()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;t.anisotropy=8;return t}
// y ekseni çevresinde yay + ok ucu (a0→a1 yönünde)
function yayOk(r,a0,a1,h,y=0,k=.035){const g=new THREE.Group();const ps=[];for(let i=0;i<=48;i++){const a=lerp(a0,a1,i/48);ps.push(V3(Math.cos(a)*r,y,-Math.sin(a)*r))}
  const tb=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(ps),64,r*k,8,false),bas(h));tb.userData.kabuk=1;g.add(tb);
  const d=Math.sign(a1-a0),a=a1;const u=new THREE.Mesh(new THREE.ConeGeometry(r*k*3.2,r*k*8,16),bas(h));u.userData.kabuk=1;u.position.set(Math.cos(a)*r,y,-Math.sin(a)*r);u.quaternion.setFromUnitVectors(V3(0,1,0),V3(-Math.sin(a)*d,0,-Math.cos(a)*d));g.add(u);return g}
S.venus=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(4,3,10);sc.add(dl);sc.add(new THREE.AmbientLight(L("#40506a"),.7));
  const VT=venusTex();const OX=40,CX=-40,OR=4.6,V0=PI/2;
  // yakın Venüs (eksen grubu: yürüyüşte eksen kameraya döner)
  const ax=new THREE.Group();sc.add(ax);const vb=new THREE.Mesh(new THREE.SphereGeometry(1.6,96,64),new THREE.MeshStandardMaterial({map:VT,roughness:.95,metalness:0}));ax.add(vb);
  const cb=new THREE.Mesh(new THREE.CylinderGeometry(.045,.045,.6,10),bas("#e0452a"));cb.rotation.z=-PI/2;cb.position.set(1.9,0,0);vb.add(cb);const cbU=new THREE.Mesh(new THREE.SphereGeometry(.11,14,10),bas("#e0452a"));cbU.position.set(2.2,0,0);vb.add(cbU);
  const vOk=yayOk(2.05,.5,-2.1,"#e0452a",.0,.022);ax.add(vOk);
  const turI=cizgi(Array.from({length:121},(_,i)=>{const a=-i/120*2*PI;return V3(Math.cos(a)*2.45,0,-Math.sin(a)*2.45)}),"#e0452a",.9);ax.add(turI);
  const gS=dyazi({boy:.55,renk:"#16213a",gen:16});sc.add(gS);const g2=dyazi({boy:.55,renk:"#e0452a",gen:18});sc.add(g2);
  // yürüyen kişi
  const ks=kisiM({giy:"#13a35a"});ks.scale.setScalar(.42);sc.add(ks);const hz=dyazi({boy:.42,renk:"#13a35a",gen:12});sc.add(hz);
  // Dünya (ters dönüş kıyası)
  const e=dunya(1.05);sc.add(e);const eOk=yayOk(1.4,-.5,2.1,"#1580bd",0,.04);sc.add(eOk);const eY=yazi("DÜNYA",{boy:.38,renk:"#1580bd"}),vY=yazi("VENÜS",{boy:.38,renk:"#e0452a"});sc.add(eY,vY);
  // yörünge görünümü
  const gn=gunes(.9);gn.position.set(OX,0,0);sc.add(gn);
  const yr=cizgi(Array.from({length:201},(_,i)=>{const a=i/200*2*PI;return V3(OX+Math.cos(a)*OR,0,-Math.sin(a)*OR)}),"#16213a",.5,.18);sc.add(yr);
  const iz=cizgi(Array.from({length:201},(_,i)=>{const a=V0+i/200*2*PI;return V3(OX+Math.cos(a)*OR,0,-Math.sin(a)*OR)}),"#de8400",1);sc.add(iz);
  const vk=new THREE.Mesh(new THREE.SphereGeometry(.8,64,48),new THREE.MeshStandardMaterial({map:VT,roughness:.95,metalness:0}));sc.add(vk);
  const kb=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,.55,10),bas("#e0452a"));kb.rotation.z=-PI/2;kb.position.set(1.05,0,0);vk.add(kb);const kbU=new THREE.Mesh(new THREE.SphereGeometry(.12,14,10),bas("#e0452a"));kbU.position.set(1.32,0,0);vk.add(kbU);
  const gc=cizgi([V3(0,0,0),V3(1,0,0)],"#de8400",.9,.15);sc.add(gc);
  // takvim
  const DG=.028,AYL=[["EYL",30],["EKİ",31],["KAS",30],["ARA",31],["OCA",31]];const T0=CX-153*DG/2;const tk=new THREE.Group();sc.add(tk);let acc=0;
  AYL.forEach(([n,d],i)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(d*DG-.06,.5,.3),std(i%2?"#dfe3ea":"#eef1f6",0,.6));b.position.set(T0+(acc+d/2)*DG,0,0);tk.add(b);const y=yazi(n,{boy:.3,renk:"#16213a"});y.position.set(T0+(acc+d/2)*DG,-.6,0);tk.add(y);acc+=d});
  const bar=new THREE.Mesh(new THREE.BoxGeometry(1,.22,.34),std("#f0a020",0,.5));sc.add(bar);const s1=gunes(.28),s2=gunes(.28);sc.add(s1,s2);const tS=dyazi({boy:.5,renk:"#de8400",gen:12});sc.add(tS);
  const P={yak:{t:V3(0,0,0),d:13,w:PI/2,p:.18,ky:.1},yuru:{t:V3(0,1.1,0),d:10.5,w:PI/2,p:.05,ky:.15},ters:{t:V3(0,0,0),d:11.5,w:PI/2,p:.2,ky:.1},orb:{t:V3(OX,0,0),d:27,w:PI/2,p:1.1,ky:.13},tak:{t:V3(CX,.6,0),d:10.5,w:PI/2,p:.12,ky:.1}};
  const MP={soru:"yak",tur:"yak",yuru:"yuru",ters:"ters",son:"yak",yil:"orb",kiyas:"orb",gunes:"orb",takvim:"tak"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"yak",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const tr=v=>v.toLocaleString("tr-TR",{minimumFractionDigits:1,maximumFractionDigits:1});
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const yak=MP[mod]==="yak"||mod==="yuru"||mod==="ters";ax.visible=yak;gS.visible=g2.visible=false;
    ax.rotation.set(0,0,0);ax.position.set(0,0,0);ax.scale.setScalar(1);vOk.visible=mod==="soru"||mod==="son"||mod==="ters";turI.visible=mod==="tur";cb.visible=cbU.visible=mod!=="soru";
    vb.rotation.y=-t*.12;
    if(mod==="tur"){const k=eio(sm(.08,.9,u));vb.rotation.y=-k*2*PI;turI.ilerle(k);gS.visible=true;gS.set("GÜN "+Math.round(k*243));gS.position.set(0,2.6,0)}
    if(mod==="yuru"){ax.rotation.x=PI/2;ax.scale.setScalar(.8);vb.rotation.y=t*.35}
    ks.visible=mod==="yuru";hz.visible=false;if(ks.visible){ks.position.set(0,1.28,0);ks.rotation.y=-PI/2;const w=Math.sin(t*7);ks.children.forEach(()=>{});ks.poz(0,0);
      // bacak ve kol salınımı
      const g=ks.children;g.filter(x=>x.isGroup).forEach((p,i)=>{p.rotation.x=(i%2?1:-1)*w*.5});hz.set("6,5 km/sa");hz.position.set(0,2.35,0)}
    const tv=mod==="ters";e.visible=eOk.visible=eY.visible=vY.visible=tv;if(tv){ax.position.set(1.25,0,0);ax.scale.setScalar(.62);vb.rotation.y=-t*.5;e.position.set(-1.35,0,0);e.ayar(0,{rot:t*.5});eOk.position.set(-1.35,0,0);eY.position.set(-1.35,-1.55,0);vY.position.set(1.25,-1.55,0)}
    // yörünge
    const ov=MP[mod]==="orb";gn.visible=yr.visible=iz.visible=vk.visible=ov;gc.visible=ov&&mod==="gunes";
    if(ov){gn.ayar(t,1);let d=0;if(mod==="yil"||mod==="kiyas")d=224.7*eio(sm(.08,.88,u));else d=116.75*eio(sm(.08,.88,u));
      const a=V0+d/224.7*2*PI;vk.position.set(OX+Math.cos(a)*OR,0,-Math.sin(a)*OR);vk.rotation.y=(V0+PI)-d/243*2*PI;iz.ilerle(d/224.7);
      gS.visible=true;gS.set("GÜN "+Math.round(d));gS.position.set(OX,0,-1.7);
      if(mod==="kiyas"){g2.visible=true;g2.set("TUR: %"+Math.round(d/243*100));g2.position.set(OX,0,1.7)}
      if(mod==="gunes"){gc.geometry.setFromPoints([V3(OX,0,0),vk.position.clone()]);gc.computeLineDistances();if(u>.9){g2.visible=true;g2.set("1 GÜNEŞ GÜNÜ");g2.position.set(OX,0,1.7)}}}
    // takvim
    const tv2=mod==="takvim";tk.visible=bar.visible=s1.visible=s2.visible=tS.visible=tv2;if(tv2){const k=eio(sm(.1,.8,u));const L0=T0+9*DG,w=Math.max(.001,117*DG*k);bar.scale.x=w;bar.position.set(L0+w/2,.42,.05);
      s1.position.set(L0,1.0,0);s1.ayar(t,1);s2.position.set(L0+117*DG,1.0,0);s2.ayar(t,1);s2.scale.setScalar(Math.max(.001,eob(sm(.8,.95,u))));tS.set(Math.round(117*k)+" GÜN");tS.position.set(CX,1.9,0)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.p.distanceTo(B.p)>12?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= YÜKSEK GERİLİM: neden 380 bin volt? ================= */
function trafoM(s=1){const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.BoxGeometry(1.1,1.0,.8),std("#8f9bb0",.4,.45));gv.position.y=.55;g.add(gv);
  for(let i=0;i<5;i++){const f=new THREE.Mesh(new THREE.BoxGeometry(.04,.8,.95),std("#6c778c",.4,.5));f.position.set(-.4+i*.2,.55,0);g.add(f)}
  for(let i=0;i<3;i++){const b=new THREE.Mesh(new THREE.CylinderGeometry(.05,.07,.45,10),std("#c9772a",.1,.5));b.position.set(-.3+i*.3,1.28,0);g.add(b)}g.scale.setScalar(s);return g}
function direkM(h=4.2){const g=new THREE.Group();const m=std("#5d6679",.6,.4);const sg=(a,b,r=.035)=>{const x=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,6),m);segAyar(x,a,b);g.add(x)};
  const C=[[1,1],[1,-1],[-1,-1],[-1,1]];const at=(y)=>{const w=lerp(.55,.14,y/h);return C.map(([a,b])=>V3(a*w,y,b*w))};
  const lv=[0,h*.3,h*.55,h*.78,h];for(let j=0;j<lv.length-1;j++){const A=at(lv[j]),B=at(lv[j+1]);for(let i=0;i<4;i++){sg(A[i],B[i],.045);sg(A[i],B[(i+1)%4],.02);sg(A[(i+1)%4],B[i],.02)}}
  const k1=h*.78,k2=h*.95;sg(V3(0,k1,-1.25),V3(0,k1,1.25),.05);sg(V3(0,k2,-.8),V3(0,k2,.8),.045);
  const uc=[];[[k1,-1.15],[k1,1.15],[k2,-.7],[k2,.7]].forEach(([y,z])=>{const iz=new THREE.Mesh(new THREE.CylinderGeometry(.05,.05,.32,8),std("#9fd8ff",.1,.3));iz.position.set(0,y-.18,z);g.add(iz);uc.push(V3(0,y-.36,z))});g.uc=uc;return g}
function evM(){const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.BoxGeometry(1.6,1.1,1.3),std("#eef1f6",0,.6));gv.position.y=.55;g.add(gv);
  const ct=new THREE.Mesh(new THREE.ConeGeometry(1.25,.75,4),std("#e0452a",0,.6));ct.rotation.y=PI/4;ct.position.y=1.47;g.add(ct);
  const kp=new THREE.Mesh(new THREE.BoxGeometry(.32,.6,.04),std("#8a5a2b",0,.6));kp.position.set(0,.3,.66);g.add(kp);
  [-1,1].forEach(s=>{const p=new THREE.Mesh(new THREE.BoxGeometry(.3,.3,.04),bas("#ffd45a"));p.position.set(s*.5,.68,.66);g.add(p)});return g}
function prizM(){const g=new THREE.Group();const p=new THREE.Mesh(new THREE.BoxGeometry(.7,.7,.12),std("#f7f8fa",0,.4));g.add(p);const d=new THREE.Mesh(new THREE.CylinderGeometry(.24,.24,.04,32),std("#e3e6ec",0,.5));d.rotation.x=PI/2;d.position.z=.07;g.add(d);
  [-1,1].forEach(s=>{const h=new THREE.Mesh(new THREE.CylinderGeometry(.045,.045,.05,12),bas("#1b2233"));h.rotation.x=PI/2;h.position.set(s*.1,0,.09);g.add(h)});return g}
S.gerilim=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.3);
  const DX=[-4.6,0,4.6],DH=4.2,KX=34,GX=-34;
  // zincir: santral → yükseltici trafo → direkler → indirici → orta gerilim direği → ev
  const sn=new THREE.Group();sc.add(sn);const bina=new THREE.Mesh(new THREE.BoxGeometry(2.2,1.6,1.8),std("#b8bec8",.3,.5));bina.position.set(-10.6,.8,0);sn.add(bina);
  const bc=new THREE.Mesh(new THREE.CylinderGeometry(.22,.28,2.6,16),std("#9aa3b5",.3,.5));bc.position.set(-11.2,2.2,-.3);sn.add(bc);
  const t1=trafoM(1.1);t1.position.set(-8.3,0,0);sc.add(t1);const t2=trafoM(1.0);t2.position.set(7.6,0,0);sc.add(t2);
  const dr=DX.map(x=>{const d=direkM(DH);d.position.set(x,0,0);sc.add(d);return d});
  const ad=new THREE.Mesh(new THREE.CylinderGeometry(.07,.09,2.8,10),std("#8a5a2b",0,.7));ad.position.set(10.2,1.4,0);sc.add(ad);const adk=new THREE.Mesh(new THREE.BoxGeometry(.06,.06,1.2),std("#5d6679"));adk.position.set(10.2,2.6,0);sc.add(adk);
  const t3=trafoM(.45);t3.position.set(10.45,1.6,0);sc.add(t3);const ev=evM();ev.position.set(12.6,0,.2);sc.add(ev);
  // teller (sarkık)
  const yol=z=>{const A=[V3(-8.3,1.55,z*.35)];dr.forEach(d=>A.push(V3(d.position.x,DH*.78-.36,z*1.15)));A.push(V3(7.6,1.45,z*.3));const ps=[];
    for(let i=0;i<A.length-1;i++){const a=A[i],b=A[i+1];const sag=.45*a.distanceTo(b)/4.6;for(let j=0;j<24;j++){const f=j/24;const p=a.clone().lerp(b,f);p.y-=sag*4*f*(1-f);ps.push(p)}}ps.push(A[A.length-1]);return ps};
  const YL=[yol(-1),yol(1)];YL.forEach(ps=>sc.add(cizgi(ps,"#1b2233",1)));
  const yol2=[V3(7.6,1.45,0),V3(10.2,2.62,0),V3(10.45,2.1,0),V3(12.6,1.2,.2)];sc.add(cizgi(yol2,"#1b2233",1));
  const ak=[];for(let i=0;i<28;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.07,10,8),bas("#1580bd"));sc.add(s);ak.push(s)}
  const ypt=(ps,f)=>{const x=f*(ps.length-1),i=Math.min(ps.length-2,Math.floor(x));return ps[i].clone().lerp(ps[i+1],x-i)};
  // etiketler
  const eS=yazi("SANTRAL",{boy:.38,renk:"#16213a"});eS.position.set(-10.6,2.1,0);sc.add(eS);
  const lb=[["380 kV",-8.3,2.4,"#e0452a"],["154 kV",7.6,2.3,"#de8400"],["34,5 kV",10.2,3.35,"#1580bd"],["230 V",12.6,2.6,"#13a35a"]].map(([s,x,y,h])=>{const z=yazi(s,{boy:.5,renk:h});z.position.set(x,y,0);sc.add(z);return z});
  const vS=dyazi({boy:.7,renk:"#e0452a",gen:12});sc.add(vS);const pr=prizM();pr.position.set(1.7,.9,2.2);sc.add(pr);const pS=yazi("230 V",{boy:.42,renk:"#13a35a"});pS.position.set(1.7,1.6,2.2);sc.add(pS);
  // 1 MW = 500 su ısıtıcısı
  const ki=new THREE.InstancedMesh(new THREE.CylinderGeometry(.16,.19,.4,14),std("#9aa3b5",.3,.45),500);const mt=new THREE.Matrix4();for(let i=0;i<500;i++){const r=Math.floor(i/25),q=i%25;mt.makeTranslation(GX+(q-12)*.44,.2,(r-10)*.44);ki.setMatrixAt(i,mt)}sc.add(ki);
  const kS=dyazi({boy:.62,renk:"#de8400",gen:16});kS.position.set(GX,2.6,-1);sc.add(kS);
  // kablo yakın planı: kalın (230 V) ve ince (380 kV)
  const kL=new THREE.Mesh(new THREE.CylinderGeometry(.42,.42,6.4,32,1,true),new THREE.MeshStandardMaterial({color:L("#c98a3a"),metalness:.4,roughness:.4,transparent:true,opacity:.35,side:THREE.DoubleSide,depthWrite:false}));kL.rotation.z=PI/2;kL.position.set(KX,2.6,0);kL.userData.kabuk=1;sc.add(kL);
  const kLc=[-1,1].map(s=>cizgi([V3(KX-3.2,2.6+s*.42,0),V3(KX+3.2,2.6+s*.42,0)],"#1b2233",1));kLc.forEach(x=>sc.add(x));
  const kH=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,6.4,12),std("#c98a3a",.5,.35));kH.rotation.z=PI/2;kH.position.set(KX,.7,0);sc.add(kH);
  const eL=[];for(let i=0;i<130;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.06,8,6),bas("#1580bd"));s.userData.f=[rnd(),rnd()*.34,rnd()*2*PI];sc.add(s);eL.push(s)}
  const eH=[];for(let i=0;i<3;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.08,10,8),bas("#1580bd"));sc.add(s);eH.push(s)}
  const lL=dyazi({boy:.42,renk:"#16213a",gen:20}),lH=dyazi({boy:.42,renk:"#16213a",gen:20});sc.add(lL,lH);
  const isD=[];for(let i=0;i<6;i++){const l=cizgi(Array.from({length:16},()=>V3(0,0,0)),"#e0452a",.8);sc.add(l);isD.push(l)}
  const cy=caydanlik();cy.position.set(KX+1.3,0,1.6);cy.scale.setScalar(.7);sc.add(cy);const cyS=yazi("SU ISITICISI: 8,7 A",{boy:.24,renk:"#de8400"});cyS.position.set(KX+1.3,-.3,1.6);sc.add(cyS);
  // saat kadranları
  const kad=[-1,1].map(s=>{const g=new THREE.Group();g.position.set(KX+s*1.6,3.9,0);sc.add(g);const hl=new THREE.Mesh(new THREE.TorusGeometry(.8,.05,8,48),std("#1b2233",.3,.5));g.add(hl);
    const yz=new THREE.Mesh(new THREE.CircleGeometry(.78,48),bas("#ffffff"));yz.position.z=-.01;g.add(yz);const ib=new THREE.Mesh(new THREE.BoxGeometry(.05,.62,.03),bas(s<0?"#e0452a":"#13a35a"));ib.geometry.translate(0,.31,0);g.add(ib);g.ib=ib;return g});
  const sL=yazi("230 V: 1 SAAT",{boy:.32,renk:"#e0452a"}),sH=dyazi({boy:.32,renk:"#13a35a",gen:18});sc.add(sL,sH);
  const P={ana:{t:V3(.3,1.8,0),d:21,w:PI/2-.42,p:.2,ky:.07},dir:{t:V3(0,2.6,0),d:15,w:PI/2-.3,p:.12,ky:.14},kt:{t:V3(GX,.3,0),d:14,w:PI/2,p:.75,ky:.06},kb:{t:V3(KX,1.9,0),d:11,w:PI/2,p:.05,ky:.1},kb2:{t:V3(KX,2.7,0),d:12.5,w:PI/2,p:.05,ky:.1},kb3:{t:V3(KX,1.3,0),d:11,w:PI/2,p:.08,ky:.1},
    bas:{t:V3(0,1.9,0),d:12,w:PI/2-.3,p:.16,ky:.08},ev:{t:V3(11.3,1.6,0),d:10.5,w:PI/2-.25,p:.12,ky:.1}};
  const MP={soru:"ana",gerilim:"dir",guc:"kt",dusuk:"kb",yuksek:"kb3",kayip:"kb",saat:"kb2",basamak:"bas",ev:"ev",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];const tt=A.t.clone();if(m==="basamak")tt.x=lerp(-8.3,9.6,eio(sm(.05,.95,u||0)));orb(tq,tt,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // akım parçacıkları zincirde
    ak.forEach((s,i)=>{const ps=YL[i%2];const f=((i/28)+t*.06)%1;s.position.copy(ypt(ps,f))});
    lb.forEach((z,i)=>{z.visible=(mod==="basamak"&&i<3)||(mod==="ev"&&i>=2)});
    const gv=mod==="gerilim";pr.visible=pS.visible=gv;vS.visible=false;if(gv){const k=eo(sm(.1,.55,u));vS.set(Math.round(380000*k).toLocaleString("tr-TR")+" V");vS.position.set(0,DH+.5,0);pr.position.set(1.4,1.2,1.6);pS.position.set(1.4,1.95,1.6);pS.material.opacity=sm(.55,.7,u);pr.scale.setScalar(Math.max(.001,eob(sm(.5,.68,u))))}
    const kv=mod==="guc";ki.visible=kS.visible=kv;if(kv){const n=Math.round(500*eio(sm(.08,.8,u)));ki.count=Math.max(1,n);kS.set(n+" SU ISITICISI")}
    // kablolar
    const kb=MP[mod]==="kb"||MP[mod]==="kb3";const lo=kb&&mod!=="yuksek",hi=kb&&mod!=="dusuk";kL.visible=lo;kLc.forEach(x=>x.visible=lo);eL.forEach(s=>s.visible=lo);kH.visible=hi;eH.forEach(s=>s.visible=hi);lL.visible=lo;lH.visible=hi;cy.visible=mod==="yuksek";cyS.visible=false;
    const sic=mod==="kayip"?sm(.1,.5,u):mod==="dusuk"?sm(.5,.95,u)*.6:0;kL.material.color=L("#c98a3a").lerp(L("#e0452a"),sic);kL.material.opacity=.35+sic*.3;
    eL.forEach((s,i)=>{const[f,r,a]=s.userData.f;const x=((f+t*.18)%1)*6.2-3.1;s.position.set(KX+x,2.6+Math.cos(a+t*.3)*r,Math.sin(a+t*.3)*r)});
    eH.forEach((s,i)=>{const x=((i/3+t*.18)%1)*6.2-3.1;s.position.set(KX+x,.7,0)});
    if(lo){const k=mod==="dusuk"?eo(sm(.1,.6,u)):1;lL.set("230 V · "+Math.round(4348*k).toLocaleString("tr-TR")+" A");lL.position.set(KX,3.55,0)}
    if(hi){lH.set("380.000 V · 2,6 A");lH.position.set(KX,1.25,0)}
    isD.forEach((l,j)=>{l.visible=lo&&sic>.05;if(!l.visible)return;const ps=[];for(let q=0;q<16;q++){const v=q/15;ps.push(V3(KX-2.5+j,3.1+v*1.1*sic,0+Math.sin(v*9-t*6+j)*.08))}l.geometry.setFromPoints(ps)});
    if(mod==="kayip"&&u>.45){lH.set("KAYIP ÷ 2,7 MİLYON")}
    // saat
    const sv=mod==="saat";kad.forEach(g=>g.visible=sv);sL.visible=sH.visible=sv;if(sv){const k=eio(sm(.08,.85,u));kad[0].ib.rotation.z=-k*2*PI;kad[1].ib.rotation.z=-t*9;sL.position.set(KX-1.6,2.75,0);sH.set("380 kV: "+Math.round(311*k)+" YIL");sH.position.set(KX+1.6,2.75,0)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.p.distanceTo(B.p)>14?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ================= HIZ: Dünya Güneş çevresinde saniyede 29,78 km ================= */
S.hiz=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const R=7,ER=.62,RX=24,AX=-24;
  const g=gunes(1.5);sc.add(g);const dl=new THREE.PointLight(L("#ffffff"),1.6,0,0);sc.add(dl);sc.add(new THREE.AmbientLight(L("#40506a"),.6));
  const yp=[];for(let i=0;i<=200;i++){const a=i/200*2*PI;yp.push(V3(Math.cos(a)*R,0,-Math.sin(a)*R))}const yor=cizgi(yp,"#1580bd",.45,.25);sc.add(yor);
  const e=dunya(ER);sc.add(e);
  const iz=new THREE.Line(new THREE.BufferGeometry().setFromPoints(Array.from({length:240},()=>V3(0,0,0))),new THREE.LineBasicMaterial({color:L("#e06a10"),transparent:true,opacity:.95}));iz.frustumCulled=false;sc.add(iz);
  const izT=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V3(0,0,0),V3(1,0,0)]),8,.05,6,false),bas("#e06a10"));izT.userData.kabuk=1;sc.add(izT);
  const ok=okM("#e0452a",.09);sc.add(ok);
  const km=dyazi({boy:.9,renk:"#e0452a",gen:14});sc.add(km);const hzY=dyazi({boy:.62,renk:"#1580bd",gen:16});sc.add(hzY);
  const gY=yazi("GÜNEŞ",{boy:.5,renk:"#de8400"});gY.position.set(0,2.1,0);sc.add(gY);
  // Ocak / Temmuz işaretleri
  const oc=yazi("OCAK",{boy:.85,renk:"#e0452a"}),tm=yazi("TEMMUZ",{boy:.85,renk:"#1580bd"}),oc2=yazi("30,3 KM/S",{boy:.7,renk:"#e0452a"}),tm2=yazi("29,3 KM/S",{boy:.7,renk:"#1580bd"});sc.add(oc,tm,oc2,tm2);
  const ocN=new THREE.Mesh(new THREE.SphereGeometry(.22,16,12),bas("#e0452a")),tmN=new THREE.Mesh(new THREE.SphereGeometry(.22,16,12),bas("#1580bd"));ocN.userData.kabuk=tmN.userData.kabuk=1;sc.add(ocN,tmN);
  // kişi (hissetme)
  const ks=kisiM({giy:"#e0452a"});ks.scale.setScalar(.34);sc.add(ks);
  // hız sütunları (uçak vs Dünya)
  const BH=4.2;const bU=new THREE.Mesh(new THREE.BoxGeometry(1.1,1,.8),std("#5d6679",0,.6)),bD=new THREE.Mesh(new THREE.BoxGeometry(1.1,1,.8),std("#1580bd",0,.5));sc.add(bU,bD);
  const uc=ucakM();uc.scale.setScalar(.8);uc.rotation.z=-PI/2;sc.add(uc);const de=dunya(.45);sc.add(de);
  const bUY=dyazi({boy:.45,renk:"#16213a",gen:12}),bDY=dyazi({boy:.45,renk:"#1580bd",gen:16});sc.add(bUY,bDY);
  const kat=dyazi({boy:.85,renk:"#e0452a",gen:10});sc.add(kat);
  // İstanbul–Ankara yolu (4 tekrar)
  const YL=6.6,YX0=AX-YL/2;const yol=new THREE.Mesh(new THREE.BoxGeometry(YL,.06,.9),std("#3a4152",0,.8));yol.position.set(AX,-.05,0);sc.add(yol);
  const cent=[];for(let i=0;i<=4;i++){const x=YX0+i*YL/4;const m=new THREE.Mesh(new THREE.BoxGeometry(.08,.5,.95),bas(i%2?"#de8400":"#1580bd"));m.position.set(x,.2,0);m.userData.kabuk=1;sc.add(m);cent.push(m);
    const y=yazi(i%2?"ANK":"İST",{boy:.42,renk:i%2?"#de8400":"#1580bd"});y.position.set(x,.95,0);sc.add(y);cent.push(y)}
  const yolT=cizgi([V3(YX0,.04,0),V3(YX0+YL,.04,0)],"#e06a10",1);sc.add(yolT);const yolK=dyazi({boy:.8,renk:"#e0452a",gen:14});yolK.position.set(AX,2.4,0);sc.add(yolK);
  const ye=dunya(.32);sc.add(ye);
  const th0=.35,W0=.10;const aci=(mod,u,t)=>{if(mod==="dakika")return th0+.5*eio(sm(.05,.9,u));if(mod==="yil")return th0+.85+2*PI*eio(sm(.05,.92,u));if(mod==="ocak")return PI-.55+.65*eio(sm(.05,.8,u));if(mod==="son")return PI+.1+t*W0*.3;return th0+t*W0*.35};
  const P={tam:{t:V3(0,0,0),d:36,w:PI/2,p:1.0},yakin:{t:null,d:7.5,w:PI/2,p:.3},ucak:{t:V3(RX,2.3,0),d:18,w:PI/2,p:.06},yol:{t:V3(AX,1.5,0),d:15,w:PI/2,p:.12},kisi:{t:null,d:7,w:PI/2,p:.2}};
  const MP={soru:"tam",hiz:"yakin",ucak:"ucak",dakika:"tam",ankara:"yol",hisset:"kisi",yil:"tam",ocak:"tam",son:"tam"};
  const tq=cam(46);const f0=v=>Math.round(v).toLocaleString("tr-TR");
  const poz=(m,th)=>{const A=P[MP[m]||"tam"];const ep=V3(Math.cos(th)*R,0,-Math.sin(th)*R);let tt=A.t||ep.clone();if(MP[m]==="kisi")tt=ep.clone().add(V3(0,.19,0));const ww=A.t?A.w:-th+.35;orb(tq,tt,A.d,ww,A.p);kaydir(tq,A.d*(MP[m]==="tam"?.13:MP[m]==="ucak"?.1:.085));return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const th=aci(mod,u,t);const ep=V3(Math.cos(th)*R,0,-Math.sin(th)*R);e.position.copy(ep);g.visible=!(mod==="hiz"||mod==="hisset");e.ayar(t,{rot:1.2});
    const tg=V3(-Math.sin(th),0,-Math.cos(th));// teğet (ileri)
    // iz
    let a0=th0+t*W0*.35-.001;if(mod==="dakika")a0=th0;if(mod==="yil")a0=th0+.85;if(mod==="ocak"||mod==="son")a0=th-2*PI+.01;if(mod==="dakika"||mod==="yil"||mod==="son"||mod==="ocak"){}
    const izv=mod==="dakika"||mod==="yil"||mod==="son"||mod==="ocak";iz.visible=izv;izT.visible=false;
    if(izv){const ps=[];for(let i=0;i<240;i++){const a=lerp(a0,th,i/239);ps.push(V3(Math.cos(a)*R,.02,-Math.sin(a)*R))}iz.geometry.setFromPoints(ps);if(th-a0>.02){izT.geometry.dispose();izT.geometry=new THREE.TubeGeometry(new THREE.CatmullRomCurve3(ps),160,.09,6,false);izT.visible=true}}
    // ok
    const okv=mod==="hiz"||mod==="hisset"||mod==="soru";ok.visible=okv;if(okv){const b=mod==="hiz"?lerp(.01,2.2,eob(sm(.05,.4,u))):(mod==="hisset"?1.6:1.2);ok.boy(b);ok.position.copy(ep).addScaledVector(tg,ER+.1);ok.quaternion.setFromUnitVectors(V3(1,0,0),tg)}
    // sayaç
    km.visible=mod==="dakika"||mod==="yil";if(mod==="dakika"){km.set(f0(1787*eio(sm(.05,.9,u)))+" KM")}if(mod==="yil"){km.set(f0(940*eio(sm(.05,.92,u)))+" MİLYON KM")}
    km.position.copy(ep).add(V3(0,1.6,0));if(mod==="yil")km.position.set(0,.3,2.9);
    hzY.visible=false;hzY.set(mod==="hisset"?"HIZ SABİT → HİSSETMEZSİN":"≈ 30 KM / SANİYE");hzY.position.copy(ep).add(V3(0,mod==="hisset"?1.75:1.55,0));
    gY.visible=mod==="soru"||mod==="dakika"||mod==="ocak"||mod==="son";
    const ov=mod==="ocak"||mod==="son";[oc,tm,oc2,tm2,ocN,tmN].forEach(x=>x.visible=ov);const ko=mod==="ocak"?sm(.1,.4,u):1;
    ocN.position.set(-R,.05,0);tmN.position.set(R,.05,0);oc.position.set(-R+2.2,.1,-2.6);oc2.position.set(-R+2.2,.1,-1.5);tm.position.set(R-2.4,.1,-2.6);tm2.position.set(R-2.4,.1,-1.5);[oc,tm,oc2,tm2].forEach(x=>x.material.opacity=ko);
    ks.visible=mod==="hisset";if(ks.visible){ks.position.copy(ep).add(V3(0,ER*.92,0));ks.rotation.y=-th}
    // hız sütunları
    const bv=mod==="ucak";[bU,bD,uc,de,bUY,bDY,kat].forEach(x=>x.visible=bv);if(bv){const k=eio(sm(.08,.6,u));const hD=Math.max(.001,BH*k),hU=Math.max(.001,BH/119*k);
      bU.scale.y=hU;bU.position.set(RX-1.4,hU/2,0);bD.scale.y=hD;bD.position.set(RX+1.4,hD/2,0);uc.position.set(RX-1.4,hU+.75,0);de.position.set(RX+1.4,hD+.75,0);de.ayar(t,{rot:1.2});
      bUY.set(f0(900*k)+" KM/SA");bUY.position.set(RX-1.4,-.45,.5);bDY.set(f0(107208*k)+" KM/SA");bDY.position.set(RX+1.4,-.45,.5);kat.set(u>.62?"≈ 120 ×":"");kat.position.set(RX-1.4,4.2,0)}
    // yol
    const yv=mod==="ankara";[yol,yolT,yolK,ye,...cent].forEach(x=>x.visible=yv);if(yv){const k=eio(sm(.05,.88,u));const x=YX0+YL*.993*k;yolT.ilerle(k);ye.position.set(x,.38,0);ye.ayar(t,{rot:1.2});yolK.set((k*3.97).toFixed(1).replace(".",",")+" × YOL")}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const tA=aci(on,1,t);const A=poz(on,tA),B=poz(mod,th);const k=A.p.distanceTo(B.p)>14?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= ŞARJ: prizde unutulan boş şarj aleti (≤ 0,10 W) ================= */
function sarjM(){const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.BoxGeometry(.5,.5,.42),std("#f7f8fa",0,.35));gv.position.z=.27;g.add(gv);
  const u=new THREE.Mesh(new THREE.BoxGeometry(.18,.08,.04),bas("#1b2233"));u.position.set(0,-.05,.49);g.add(u);
  const ld=new THREE.Mesh(new THREE.CircleGeometry(.03,16),bas("#19c46c"));ld.position.set(.15,.16,.485);g.add(ld);g.ld=ld;return g}
S.sarj=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const PX=13,CX=-13,PY=3.1;
  const dv=new THREE.Mesh(new THREE.BoxGeometry(9,7,.2),std("#dfe3ea",0,.85));dv.position.set(.5,3.4,-.15);sc.add(dv);
  const pr=prizM();pr.position.set(0,PY,0);sc.add(pr);const sj=sarjM();sc.add(sj);
  const kb=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3([V3(0,PY-.1,.62),V3(0,PY-.45,.75),V3(.12,PY-.85,.7),V3(.45,PY-1.0,.55),V3(.7,PY-.92,.45)]),40,.035,8,false),std("#f7f8fa",0,.5));sc.add(kb);
  const uc=new THREE.Mesh(new THREE.BoxGeometry(.14,.22,.09),std("#c9ced8",.3,.4));uc.position.set(.76,PY-.9,.45);uc.rotation.z=-1.2;sc.add(uc);
  // güç ölçer (prizin üstünde)
  const ol=new THREE.Group();const ok_=new THREE.Mesh(new THREE.BoxGeometry(1.7,.7,.12),std("#1b2233",.3,.5));ol.add(ok_);const olY=dyazi({boy:.46,renk:"#19c46c",gen:9});olY.position.z=.08;ol.add(olY);ol.position.set(0,4.25,0);sc.add(ol);
  const olE=new THREE.Group();
  const ab=yazi("AB SINIRI · 2020",{boy:.26,renk:"#1580bd"});ab.position.set(0,3.7,.1);sc.add(ab);
  const el=[];for(let i=0;i<3;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.045,8,6),bas("#de8400"));s.userData.kabuk=1;sc.add(s);el.push(s)}
  // telefon (yavaş dolum)
  const tf=telefon({tex:ekranTex()});tf.scale.setScalar(.7);tf.position.set(1.5,2.75,.5);tf.rotation.y=-.25;sc.add(tf);const tfY=dyazi({boy:.36,renk:"#de8400",gen:10});tfY.position.set(1.5,3.6,.5);sc.add(tfY);
  // takvim: 12 ay
  const ay=[];for(let i=0;i<12;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.42,.36,.06),std("#c9ced8",0,.6));m.position.set(1.35+(i%4)*.48,3.45-Math.floor(i/4)*.44,0);sc.add(m);ay.push(m)}
  const sY=dyazi({boy:.34,renk:"#1580bd",gen:12});sY.position.set(2.07,3.95,0);sc.add(sY);
  // Wh sütunu
  const KS=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.5),std("#f0a020",0,.5));sc.add(KS);const KY=dyazi({boy:.36,renk:"#de8400",gen:10});sc.add(KY);
  // 45 telefon
  const tel=[];for(let i=0;i<45;i++){const p=telefon({tex:ekranTex()});const r=Math.floor(i/9),cI=i%9;p.position.set(PX+(cI-4)*.5,3.6-r*.8,0);p.scale.setScalar(.42);sc.add(p);tel.push(p)}
  const pS=dyazi({boy:.42,renk:"#13a35a",gen:12});pS.position.set(PX,4.4,0);sc.add(pS);
  // 9 su ısıtıcısı
  const cy=[];for(let i=0;i<9;i++){const k=caydanlik();k.position.set(CX+((i%3)-1)*1.2,2.6-Math.floor(i/3)*1.25,0);k.scale.setScalar(.85);sc.add(k);cy.push(k)}
  const cyS=dyazi({boy:.42,renk:"#de8400",gen:12});cyS.position.set(CX,4.1,0);sc.add(cyS);
  const buh=[];for(let i=0;i<18;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.07,10,8),new THREE.MeshBasicMaterial({color:L("#c9ccd3"),transparent:true,opacity:.5,depthWrite:false}));b.userData.kabuk=1;sc.add(b);buh.push(b)}
  const P={ana:{t:V3(0,2.4,0),d:8.7,w:PI/2,p:.04},olc:{t:V3(0,2.55,0),d:8,w:PI/2+.04,p:.04},yan:{t:V3(1.05,2.3,0),d:9.2,w:PI/2-.05,p:.04},tel:{t:V3(PX,.7,0),d:14.5,w:PI/2,p:.03},cy:{t:V3(CX,.55,0),d:14,w:PI/2,p:.05}};
  const MP={soru:"ana",kural:"olc",gun:"yan",yil:"yan",hesap:"yan",telefon:"tel",kaynat:"cy",sinir:"ana",son:"ana"};
  const tq=cam(46);const poz=m=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w,A.p);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const ck=mod==="son"?1:(mod==="sinir"?eio(sm(.55,.85,u)):0);sj.position.set(0,PY,ck*.9);kb.position.set(0,0,ck*.9);uc.position.set(.76,PY-.9,.45+ck*.9);
    sj.ld.material.color=L(ck>.5?"#5d6679":"#19c46c");
    olY.set(mod==="soru"?"? W":(ck>.5?"0,00 W":"0,10 W"));ab.visible=mod==="kural";
    // seyrek elektron (kabloda)
    el.forEach((s,i)=>{s.visible=ck<.5&&MP[mod]!=="tel"&&MP[mod]!=="cy";const q=((t*.18+i/3)%1);s.position.set(lerp(0,.45,q),PY-.1-q*.9,.75-q*.2)});
    const tv=mod==="gun";tf.visible=tfY.visible=tv;if(tv){const k=sm(.1,.9,u);tf.ekran.ciz(k*.999,"");tfY.set("GÜN "+Math.floor(k*8))}
    const yv=mod==="yil";ay.forEach((m,i)=>{m.visible=yv;const k=sm(.05,.85,u)*12;m.material.color=L(k>i+.5?"#1580bd":"#c9ced8")});sY.visible=yv;sY.set(Math.round(sm(.05,.85,u)*8760).toLocaleString("tr-TR")+" SAAT");
    const kv=mod==="hesap";KS.visible=KY.visible=kv;if(kv){const k=eio(sm(.15,.75,u));const h=Math.max(.001,1.9*k);KS.scale.y=h;KS.position.set(1.9,2.05+h/2,.2);KY.set(Math.round(876*k)+" Wh");KY.position.set(1.9,2.05+h+.3,.2)}
    const tk=mod==="telefon"?eio(sm(.08,.85,u))*45:45;tel.forEach((p,i)=>{p.rotation.y=Math.sin(t*.6+i)*.12;p.ekran.ciz(cl(tk-i),"")});pS.set(Math.min(45,Math.floor(tk+.001))+" TELEFON");
    const kk=mod==="kaynat"?eio(sm(.08,.85,u))*9:9;buh.forEach((b,i)=>{const j=i%9;b.visible=kk>j+.95;const q=((t*.4+i/18)%1);const cp=cy[j].position;b.position.set(cp.x+.3+q*.25,cp.y+.75+q*.4,0);b.scale.setScalar(.6+q*1.1);b.material.opacity=.5*(1-q)});cyS.set(Math.min(9,Math.floor(kk+.05))+" × 1 L SU");
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.p.distanceTo(B.p)>10?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= UZAK: Ay her yıl ≈ 3,8 cm uzaklaşıyor (lazer ayna, tırnak, kapı, gelgit) ================= */
function kadranM(h="#1580bd"){const g=new THREE.Group();const y=new THREE.Mesh(new THREE.CylinderGeometry(1,1,.08,48),std("#f7f8fa",0,.5));y.rotation.x=PI/2;g.add(y);
  const ck=[];for(let i=0;i<12;i++){const a=i/12*2*PI;const m=new THREE.Mesh(new THREE.BoxGeometry(.05,.16,.03),bas("#1b2233"));m.position.set(Math.sin(a)*.82,Math.cos(a)*.82,.06);m.rotation.z=-a;g.add(m);ck.push(m)}
  const ib=new THREE.Group();ib.position.z=.07;const ig=new THREE.Mesh(new THREE.BoxGeometry(.06,.75,.03),bas(h));ig.position.y=.34;ib.add(ig);g.add(ib);
  const mr=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.05,16),bas("#1b2233"));mr.rotation.x=PI/2;mr.position.z=.08;g.add(mr);g.ibre=a=>{ib.rotation.z=-a};return g}
S.uzak=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const EY=-3.2,AY0=3.4,ER=1.6,MR=.65,FX=30,KX=-30,SZ=-30,GX=60;
  const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(5,4,8);sc.add(dl);sc.add(new THREE.AmbientLight(L("#5a6a88"),.7));
  const e=dunya(ER);e.position.y=EY;sc.add(e);
  const ay=new THREE.Mesh(new THREE.SphereGeometry(MR,64,48),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.95,metalness:0}));sc.add(ay);
  const yol=cizgi([V3(0,EY+ER+.05,0),V3(0,AY0-MR-.05,0)],"#1580bd",.55,.22);sc.add(yol);
  const olc=olcu(V3(2.0,EY,0),V3(2.0,AY0,0),"385.000 KM","#F2C46B",{boy:.75,yer:V3(.2,0,0),cent:.25});olc.children[3].center.set(0,.5);sc.add(olc);
  const dz=[];const NZ=30,ZY0=EY+ER+.15,ZY1=AY0-MR-.15;for(let i=0;i<NZ;i++){const m=new THREE.Mesh(new THREE.SphereGeometry((ZY1-ZY0)/NZ*.5,16,12),bas("#1580bd"));m.position.set(-1.4,ZY0+(i+.5)*(ZY1-ZY0)/NZ,0);sc.add(m);dz.push(m)}
  const dzY=dyazi({boy:.85,renk:"#1580bd",gen:12});dzY.position.set(-3.0,0,0);sc.add(dzY);
  const soruY=yazi("?",{boy:1.4,renk:"#e0452a"});sc.add(soruY);
  // ayna (Apollo 11)
  const ayna=new THREE.Group();const ac=new THREE.Mesh(new THREE.BoxGeometry(.42,.06,.3),std("#d9dde5",.6,.3));ayna.add(ac);
  for(let i=0;i<3;i++)for(let j=0;j<2;j++){const h=new THREE.Mesh(new THREE.BoxGeometry(.11,.02,.11),std("#5fb4ff",.8,.15));h.position.set(-.13+i*.13,.04,-.06+j*.13);ayna.add(h)}
  ayna.rotation.x=PI/2-.15;ayna.scale.setScalar(1.3);sc.add(ayna);const aY=yazi("APOLLO 11 · 1969",{boy:.24,renk:"#de8400"});sc.add(aY);
  // lazer
  const lz=cizgi([V3(.12,EY+ER,0),V3(.12,AY0,0)],"#19c46c",1);sc.add(lz);const lp=new THREE.Mesh(new THREE.SphereGeometry(.12,14,10),bas("#19c46c"));lp.userData.kabuk=1;sc.add(lp);
  // cm cetveli (Ay yanında)
  const cet=new THREE.Group();const cb=new THREE.Mesh(new THREE.BoxGeometry(.3,1.6,.05),std("#f0c060",0,.6));cet.add(cb);
  for(let i=0;i<=5;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(i%5?.12:.22,.025,.02),bas("#1b2233"));m.position.set(-.08,-.8+i*.32,.04);cet.add(m)}
  sc.add(cet);const cmY=dyazi({boy:.42,renk:"#e0452a",gen:12});sc.add(cmY);const ok=okM("#e0452a",.05);ok.rotation.z=PI/2;sc.add(ok);
  // tırnak (parmak + uzayan tırnak + mm cetveli)
  const pm=std("#f2c46b",0,.6);const pr=new THREE.Mesh(new THREE.CylinderGeometry(.45,.45,3,24),pm);pr.rotation.z=PI/2;pr.position.set(FX-1.2,0,0);sc.add(pr);
  const pu=new THREE.Mesh(new THREE.SphereGeometry(.45,24,16),pm);pu.position.set(FX+.3,0,0);sc.add(pu);
  const tr=new THREE.Mesh(new THREE.BoxGeometry(1,.06,.62),std("#f6dcd4",0,.35));sc.add(tr);
  const mc=new THREE.Group();const mb=new THREE.Mesh(new THREE.BoxGeometry(3,.3,.05),std("#f0c060",0,.6));mc.add(mb);for(let i=0;i<=10;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.025,i%5?.1:.2,.02),bas("#1b2233"));m.position.set(-1.5+i*.3,.08,.04);mc.add(m)}
  mc.position.set(FX+.75+.0,-.9,0);sc.add(mc);const tY=dyazi({boy:.42,renk:"#e0452a",gen:12});tY.position.set(FX+.7,1.25,0);sc.add(tY);const tY2=dyazi({boy:.34,renk:"#1580bd",gen:10});tY2.position.set(FX+.7,.85,0);sc.add(tY2);
  // kapı + kişi
  const kp=new THREE.Group();const km_=std("#b57a45",0,.7);[[-.5,1.085,.1,2.17],[.5,1.085,.1,2.17],[0,2.2,1.1,.1]].forEach(([x,y,w,h])=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,.18),km_);m.position.set(x,y,0);kp.add(m)});
  const kn=new THREE.Mesh(new THREE.BoxGeometry(.9,2.1,.05),std("#e9c89a",0,.7));kn.position.set(0,1.05,-.05);kp.add(kn);kp.position.set(KX,0,0);sc.add(kp);
  const zem=new THREE.Mesh(new THREE.BoxGeometry(6,.06,2),std("#c9ced8",0,.8));zem.position.set(KX,-.03,0);sc.add(zem);
  const ks=kisiM({giy:"#e0452a"});ks.position.set(KX+1.3,0,.2);sc.add(ks);
  const kO=olcu(V3(KX-.95,0,0),V3(KX-.95,2.17,0),"","#e0452a",{cent:.12});sc.add(kO);const kY=dyazi({boy:.36,renk:"#e0452a",gen:9,sol:true});kY.position.set(KX-2.1,1.1,0);sc.add(kY);
  const yY=dyazi({boy:.4,renk:"#1580bd",gen:12});yY.position.set(KX+1.3,2.45,0);sc.add(yY);
  // gelgit şişkinliği + dönüş oku
  const sis=new THREE.Mesh(new THREE.SphereGeometry(ER,48,32),new THREE.MeshBasicMaterial({color:L("#5fb4ff"),transparent:true,opacity:.35,depthWrite:false}));sis.userData.kabuk=1;sis.position.y=EY;sc.add(sis);
  const dn=new THREE.Mesh(new THREE.TorusGeometry(ER+.45,.05,8,48,PI*1.3),std("#de8400",0,.5));dn.position.y=EY;dn.rotation.x=PI/2;sc.add(dn);const dnU=new THREE.Mesh(new THREE.ConeGeometry(.15,.4,14),std("#de8400",0,.5));sc.add(dnU);
  const sp=[];for(let i=0;i<=120;i++){const a=i/120*PI*.9;const r=AY0-EY+i/120*.9;sp.push(V3(Math.sin(a-.45)*r*.0,0,0))}
  const nY=dyazi({boy:.4,renk:"#de8400",gen:16});sc.add(nY);
  // gün kadranı
  const kd=kadranM("#e0452a");kd.position.set(GX,0,0);kd.scale.setScalar(1.5);sc.add(kd);const gY=dyazi({boy:.3,renk:"#e0452a",gen:18});gY.position.set(GX,.55,.3);sc.add(gY);const gY2=dyazi({boy:.26,renk:"#1580bd",gen:16});gY2.position.set(GX,-.6,.3);sc.add(gY2);
  const P={tam:{t:V3(0,-.4,0),d:28,w:PI/2,p:.04,k:3.0},ay:{t:V3(.3,AY0,0),d:7,w:PI/2-.2,p:.12,k:.85},tir:{t:V3(FX+.1,.3,0),d:10,w:PI/2-.2,p:.32,k:1.25},kapi:{t:V3(KX,1.3,0),d:10.5,w:PI/2,p:.06,k:1.3},sis:{t:V3(0,EY,0),d:15,w:PI/2,p:.6,k:.7},gun:{t:V3(GX,0,0),d:11,w:PI/2,p:0,k:1.4}};
  const MP={soru:"tam",mesafe:"tam",ayna:"ay",lazer:"tam",hiz:"ay",tirnak:"tir",kapi:"kapi",neden:"sis",gun:"gun",son:"tam"};
  const tq=cam(46);const poz=m=>{const A=P[MP[m]||"tam"];orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.k);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const AY=AY0+(mod==="son"?.25:0)+(mod==="neden"?.35*eio(sm(.3,.95,u)):0);ay.position.set(0,AY,0);ay.rotation.y=-PI/2+.3;e.ayar(t,{rot:1.5});
    soruY.visible=mod==="soru";soruY.position.set(1.4,AY+.9,0);
    const mv=mod==="mesafe";olc.visible=mv||mod==="son";olc.ilerle(mv?sm(.05,.6,u):1);const nz=mv?Math.floor(eio(sm(.35,.9,u))*NZ+.001):0;dz.forEach((m,i)=>m.visible=i<nz);dzY.visible=mv&&nz>0;dzY.set(nz+" DÜNYA");
    ayna.visible=aY.visible=mod==="ayna"||mod==="lazer";ayna.position.set(-.1,AY-.15,MR*.96);aY.visible=false;
    const lv=mod==="lazer";lz.visible=lp.visible=lv;if(lv){lz.ilerle(sm(.0,.25,u));const q=(u*2.2)%1;const yy=q<.5?lerp(EY+ER,AY-MR,q*2):lerp(AY-MR,EY+ER,(q-.5)*2);lp.position.set(.12,yy,0);lp.visible=u>.25}
    const hv=mod==="hiz";cet.visible=cmY.visible=ok.visible=hv;if(hv){const k=eio(sm(.15,.8,u));cet.position.set(1.2,AY,0);ay.position.y=AY+k*.25;dz.forEach(m=>m.visible=false);cmY.set((3.8*k).toFixed(1).replace(".",",")+" CM / YIL");cmY.position.set(0,AY-1.05,0);ok.position.set(-.95,AY-.2,0);ok.boy(lerp(.05,.7,k))}
    // tırnak
    const tv=mod==="tirnak";const tk=tv?eio(sm(.1,.85,u)):1;tr.scale.x=1;tr.position.set(FX+.15+tk*.42*0+.0,.47,0);tr.scale.x=1+tk*.42*1.25;tr.position.x=FX+.15+tk*.26;
    tY.set(Math.round(tk*12)+" AY");tY2.set("+"+(tk*4.2).toFixed(1).replace(".",",")+" CM");
    // kapı
    const kv=mod==="kapi";const kk=kv?eio(sm(.1,.85,u)):1;kO.ilerle(kk);kY.set((2.17*kk).toFixed(2).replace(".",",")+" M");yY.set(String(Math.round(1969+57*kk)));
    // gelgit
    const nv=mod==="neden";sis.visible=dn.visible=dnU.visible=nY.visible=nv;if(nv){const kb=sm(.05,.35,u);sis.scale.set(1+.04*kb,1+.16*kb,1+.04*kb);sis.rotation.z=-.35*kb;const ra=t*1.2;dn.rotation.z=ra;const ua=ra+PI*1.3;dnU.position.set(Math.cos(ua)*(ER+.45),EY,-Math.sin(ua)*(ER+.45));dnU.rotation.set(0,ua,0);dnU.rotation.x=PI/2;dnU.lookAt(V3(Math.cos(ua+.3)*(ER+.45),EY,-Math.sin(ua+.3)*(ER+.45)));dnU.rotateX(PI/2);
      nY.visible=false}
    // gün kadranı
    const gk=mod==="gun"?eio(sm(.1,.85,u)):1;kd.ibre(gk*2*PI*3);gY.set("+"+(gk*0.002).toFixed(3).replace(".",",")+" SN");gY2.set(Math.round(gk*100)+" YIL");if(mod==="gun"&&u>.88){gY.set("+1 SN");gY2.set("50.000 YIL")}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.p.distanceTo(B.p)>18?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= MERDİVEN: bir kat çıkmanın kaldırma enerjisi (m·g·h) ================= */
S.merdiven=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const NS=10,SH=.3,SD=.32,X0=-1.6,TX=22,CX=-16;
  const tm=std("#d9dde5",0,.7);for(let i=0;i<NS;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(SD,SH*(i+1),1.4),tm);m.position.set(X0+i*SD+SD/2,SH*(i+1)/2,0);sc.add(m)}
  const ust=new THREE.Mesh(new THREE.BoxGeometry(3,.25,1.4),std("#c9ced8",0,.7));ust.position.set(X0+NS*SD+1.5,3-.125,0);sc.add(ust);
  const alt=new THREE.Mesh(new THREE.BoxGeometry(9,.06,1.6),std("#c9ced8",0,.8));alt.position.set(0,-.03,0);sc.add(alt);
  const ks=kisiM({giy:"#1580bd"});sc.add(ks);const kg=yazi("80 KG",{boy:.32,renk:"#e0452a"});sc.add(kg);
  const hO=olcu(V3(X0-.6,0,.75),V3(X0-.6,3,.75),"","#e0452a",{cent:.14});sc.add(hO);const hY=yazi("3 M",{boy:.4,renk:"#e0452a"});hY.position.set(X0-1.25,1.5,.75);sc.add(hY);
  const gO=okM("#e0452a",.06);gO.rotation.z=-PI/2;sc.add(gO);const gY=yazi("g = 9,81",{boy:.3,renk:"#e0452a"});sc.add(gY);
  // enerji sütunu
  const ES=new THREE.Mesh(new THREE.BoxGeometry(.7,1,.6),std("#f0a020",0,.5));sc.add(ES);const EY_=dyazi({boy:.4,renk:"#de8400",gen:10});sc.add(EY_);
  // telefon
  const tf=telefon({tex:ekranTex()});tf.scale.setScalar(.85);sc.add(tf);
  // su ısıtıcısı + kronometre
  const cy=caydanlik();cy.position.set(CX-.7,0,0);cy.scale.setScalar(1.6);sc.add(cy);const kr=kadranM("#e0452a");kr.scale.setScalar(.8);kr.position.set(CX+1.9,1.1,0);sc.add(kr);const krY=dyazi({boy:.45,renk:"#e0452a",gen:9});krY.position.set(CX+1.9,2.3,0);sc.add(krY);
  const buh=[];for(let i=0;i<8;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.1,10,8),new THREE.MeshBasicMaterial({color:L("#c9ccd3"),transparent:true,opacity:.5,depthWrite:false}));b.userData.kabuk=1;sc.add(b);buh.push(b)}
  // 30 katlı kule
  const kat=[];for(let i=0;i<30;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(1.6,.18,1.2),std(i%2?"#dfe3ea":"#c9ced8",0,.7));m.position.set(TX,i*.2+.09,0);sc.add(m);kat.push(m)}
  const kn=new THREE.Mesh(new THREE.SphereGeometry(.16,14,10),bas("#e0452a"));kn.userData.kabuk=1;sc.add(kn);const ktY=dyazi({boy:.5,renk:"#e0452a",gen:9});sc.add(ktY);const ktT=telefon({tex:ekranTex()});ktT.scale.setScalar(.8);sc.add(ktT);
  // ısı dalgaları
  const isi=[];for(let i=0;i<4;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(.4,.025,6,32),new THREE.MeshBasicMaterial({color:L("#e06a10"),transparent:true,opacity:.6,depthWrite:false}));m.userData.kabuk=1;sc.add(m);isi.push(m)}
  const XT=X0+NS*SD+.9;// üst kat duruş yeri
  const kpoz=k=>{// 0: alt, 1: üst
    const xs=X0-.15,xe=XT;const x=lerp(xs,xe,k);const sx=cl((x-X0)/SD,0,NS);const y=x<X0?0:(x>X0+NS*SD?3:Math.ceil(sx)*SH);return V3(x,y,0)};
  const P={ana:{t:V3(1.3,2.45,0),d:16,w:PI/2-.12,p:.1},yak:{t:V3(1.4,2.45,0),d:15,w:PI/2-.18,p:.1},ust:{t:V3(XT+.3,3.9,0),d:8,w:PI/2-.12,p:.1},cy:{t:V3(CX+.2,1.3,0),d:12,w:PI/2,p:.06},kule:{t:V3(TX,3.2,0),d:21,w:PI/2-.15,p:.06}};
  const MP={soru:"ana",kutle:"yak",formul:"ana",hesap:"ana",wh:"ana",telefon:"yak",kaynat:"cy",otuz:"kule",isi:"yak",son:"ana"};
  const tq=cam(46);const poz=m=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.d*.105);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    let kk={soru:sm(.1,.95,u)*.35,kutle:.0,formul:sm(.05,.9,u),hesap:1,wh:1,telefon:1,kaynat:1,otuz:1,isi:sm(.05,.9,u),son:1}[mod];if(mod==="isi")kk=sm(.05,.9,u);
    const kp=kpoz(kk);ks.position.copy(kp);ks.rotation.y=PI/2;const yur=(mod==="soru"||mod==="formul"||mod==="isi")&&kk<.999&&kk>0;const sw=yur?Math.sin(t*9)*.45:0;ks.poz(0,0);ks.children.forEach(()=>{});
    kg.visible=mod==="kutle"||mod==="formul";kg.position.copy(kp).add(V3(0,2.25,0));
    hO.visible=hY.visible=mod==="kutle"||mod==="formul"||mod==="hesap";hO.ilerle(mod==="kutle"?sm(.3,.8,u):1);
    gO.visible=gY.visible=mod==="formul"||mod==="kutle";gO.position.copy(kp).add(V3(.55,1.6,0));gO.boy(.9);gY.position.copy(kp).add(V3(1.35,1.1,0));
    const ev=mod==="hesap"||mod==="wh";ES.visible=EY_.visible=ev;if(ev){const k=mod==="hesap"?eio(sm(.15,.8,u)):1;const h=Math.max(.001,1.6*k);ES.scale.y=h;ES.position.set(XT+.95,3+h/2,-.2);EY_.set(mod==="wh"?(u>.35?"0,65 Wh":"2.354 J"):Math.round(2354*k).toLocaleString("tr-TR")+" J");EY_.position.set(XT+.7,3+h+.35,-.2)}
    const tv=mod==="telefon"||mod==="son";tf.visible=tv;if(tv){tf.position.set(XT+.75,4.3,.2);tf.rotation.y=-.3;const k=mod==="telefon"?eio(sm(.2,.8,u)):1;tf.ekran.ciz(.034*k,"%"+(3.4*k).toFixed(1).replace(".",","))}
    const cv=mod==="kaynat";const ck=cv?sm(.15,.75,u):0;kr.ibre(ck*1.18/60*2*PI*8);krY.set((1.18*ck).toFixed(1).replace(".",",")+" SN");buh.forEach((b,i)=>{const q=((t*.5+i/8)%1);b.position.set(CX+.05+q*.5,2.0+q*1.0,0);b.scale.setScalar(.6+q*1.4);b.material.opacity=cv?.5*(1-q)*cl(ck*3):0});
    const ov=mod==="otuz";const okk=ov?eio(sm(.08,.85,u)):0;const nk=Math.floor(okk*29.4+.001);kat.forEach((m,i)=>m.material.color=L(i<nk?"#5fb4ff":(i%2?"#dfe3ea":"#c9ced8")));kn.position.set(TX+1.05,okk*29.4*.2+.15,.65);kn.visible=ov;ktY.visible=ktT.visible=ov;ktY.set(nk+" KAT");ktY.position.set(TX-2.3,okk*29.4*.2+.4,0);
    ktT.position.set(TX+2.1,okk*29.4*.2+.6,.3);ktT.ekran.ciz(okk*.999,"");
    const iv=mod==="isi";isi.forEach((m,i)=>{m.visible=iv;const q=((t*.6+i/4)%1);m.position.copy(kp).add(V3(0,1.2+q*1.2,0));m.rotation.x=PI/2;m.scale.setScalar(.8+q*1.6);m.material.opacity=.6*(1-q)});
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.p.distanceTo(B.p)>14?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ---------- VOYAGER: Voyager 1 bir ışık günü uzakta (25,9 milyar km) ---------- */
S.voyager=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const EY=-5.4,VY=5.6,ER=1.0;
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.8));const dl=new THREE.DirectionalLight(L("#ffffff"),1.2);dl.position.set(3,4,8);sc.add(dl);
  const e=dunya(ER);e.position.y=EY;sc.add(e);const eY=yazi("DÜNYA",{boy:.7,renk:"#1580bd"});eY.position.set(2.3,EY,0);sc.add(eY);
  const Y0=EY+ER+.3,Y1=VY-.8;const yer=f=>lerp(Y0,Y1,f);
  const yol=cizgi([V3(0,Y0,0),V3(0,Y1,0)],"#1580bd",.6,.25);sc.add(yol);
  const so=sondaM();so.scale.setScalar(1.5);sc.add(so);const sY=yazi("VOYAGER 1",{boy:.75,renk:"#16213a"});sc.add(sY);const yS=dyazi({boy:1.1,renk:"#1580bd",sol:true,gen:10});sc.add(yS);
  // ışık / mesaj atımı
  const at=new THREE.Mesh(new THREE.SphereGeometry(.3,24,16),bas("#f0a020"));sc.add(at);const iz=[];for(let i=0;i<10;i++){const s_=spr("#f2c46b",.9-i*.06,0);sc.add(s_);iz.push(s_)}
  const aS=dyazi({boy:1.1,renk:"#de8400",sol:true,gen:12});sc.add(aS);
  const olc=olcu(V3(-1.6,Y0,0),V3(-1.6,Y1,0),"25,9 MİLYAR KM","#e0452a",{boy:.85,yer:V3(-.4,0,0),cent:.3});olc.children[3].center.set(1,.5);sc.add(olc);
  // 173 çentik (Güneş–Dünya birimi)
  const NT=173,cen=[];for(let i=1;i<=NT;i++){const y=yer(i/NT);const l=cizgi([V3(-.35,y,0),V3(.35,y,0)],i%10===0?"#de8400":"#9aa3b5",1);sc.add(l);cen.push(l)}
  const g=gunes(.45);g.position.set(-2.4,EY,0);sc.add(g);const gY=yazi("GÜNEŞ",{boy:.55,renk:"#de8400"});gY.position.set(-2.4,EY-1.15,0);sc.add(gY);
  const cS=dyazi({boy:1.1,renk:"#de8400",sol:true,gen:10});sc.add(cS);
  // yan alan 1: Dünya çevresinde ışık (7,5 tur)
  const HX=40;const e2=dunya(2.2);e2.position.set(HX,0,0);sc.add(e2);const cv=[];for(let i=0;i<=160;i++){const a=i/160*2*PI;cv.push(V3(HX+Math.cos(a)*2.5,0,Math.sin(a)*2.5))}const ek=cizgi(cv,"#de8400",.7);sc.add(ek);
  const hn=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),bas("#f0a020"));sc.add(hn);const hz=[];for(let i=0;i<12;i++){const s_=spr("#f2c46b",.5-i*.03,0);sc.add(s_);hz.push(s_)}
  const tS=dyazi({boy:1.1,renk:"#de8400",gen:18});tS.position.set(HX,2.9,0);sc.add(tS);
  // yan alan 2: 24 saat kadranı
  const KX=-40;const kd=kadranM("#e0452a");kd.scale.setScalar(2.2);kd.position.set(KX,0,0);sc.add(kd);const kS=dyazi({boy:1.0,renk:"#e0452a",gen:12});kS.position.set(KX,-3.1,0);sc.add(kS);const kS2=dyazi({boy:.75,renk:"#16213a",gen:12});kS2.position.set(KX,-4.2,0);sc.add(kS2);
  // yan alan 3: İstanbul–Ankara (450 km), sonda geçer
  const YX=80,YL=8;const iY=yazi("İSTANBUL",{boy:.6,renk:"#16213a"});iY.position.set(YX-YL/2,-1.0,0);sc.add(iY);const anY=yazi("ANKARA",{boy:.6,renk:"#16213a"});anY.position.set(YX+YL/2,-1.0,0);sc.add(anY);
  const iyol=cizgi([V3(YX-YL/2,0,0),V3(YX+YL/2,0,0)],"#16213a",.8,.2);sc.add(iyol);[YX-YL/2,YX+YL/2].forEach(x=>{const p=new THREE.Mesh(new THREE.SphereGeometry(.18,16,12),bas("#e0452a"));p.position.set(x,0,0);sc.add(p)});
  const so2=sondaM();so2.scale.setScalar(.9);sc.add(so2);const zS=dyazi({boy:.9,renk:"#1580bd",gen:10});zS.position.set(YX,1.9,0);sc.add(zS);const iz2=cizgi([V3(0,0,0),V3(1,0,0)],"#1580bd",.8);sc.add(iz2);
  const P={tam:{t:V3(0,.2,0),d:47,w:PI/2,p:.04,ky:.123},dun:{t:V3(HX,.4,0),d:21,w:PI/2,p:.42,ky:.1},saat:{t:V3(KX,0,0),d:21,w:PI/2,p:.04,ky:.15},yol:{t:V3(YX,.3,0),d:22,w:PI/2,p:.12,ky:.1}};
  const MP={soru:"tam",yil:"tam",isik:"dun",gun:"saat",mesafe:"tam",gunes:"tam",hiz:"yol",komut:"tam",son:"tam"};
  const tq=cam(46);const poz=(m)=>{const k=MP[m]||"tam",A=P[k];orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;e.ayar(t);e2.ayar(t);g.ayar(t,1);
    // sonda konumu
    let sf=1,syaz="";if(mod==="yil"){sf=eio(sm(.08,.9,u));syaz=String(Math.round(1977+49*sf))}
    so.position.set(0,yer(sf)+.55,0);so.rotation.set(.35,t*.3,0);sY.position.set(0,yer(sf)+1.75,0);yS.visible=mod==="yil";yS.set(syaz);yS.position.set(1.4,yer(sf)+.5,0);
    // atım
    let f=-1,ay="";
    if(mod==="soru"){f=sm(.1,.95,u);ay=""}
    else if(mod==="mesafe"){f=sm(.05,.9,u);ay="SAAT "+Math.round(24*f)}
    else if(mod==="komut"){const k=sm(.05,.92,u);f=k<.5?k*2:2-k*2;ay="SAAT "+Math.round(48*k)}
    at.visible=f>=0;aS.visible=f>=0&&!!ay;if(f>=0){const y=yer(f);const dn=mod==="komut"&&sm(.05,.92,u)>=.5;at.position.set(0,y,0);aS.set(ay);aS.position.set(.8,y,0);iz.forEach((s_,i)=>{s_.position.set(0,y+(dn?1:-1)*(.35+i*.3),0);s_.material.opacity=(f>.005&&f<.995?1:0)*(1-i/10)})}else iz.forEach(s_=>s_.material.opacity=0);
    olc.visible=mod==="mesafe"||mod==="son";olc.ilerle(mod==="mesafe"?sm(.05,.9,u):1);
    const gv=mod==="gunes";const nc=gv?Math.round(NT*eio(sm(.15,.8,u))):0;cen.forEach((l,i)=>l.visible=i<nc);g.visible=gY.visible=gv;cS.visible=gv;cS.set(nc+" ×");cS.position.set(.7,yer(nc/NT)+.2,0);
    // ışık turu
    const hv=mod==="isik";hn.visible=ek.visible=tS.visible=hv;if(hv){const k=eio(sm(.1,.9,u))*7.5;const a=k*2*PI;hn.position.set(HX+Math.cos(a)*2.5,0,Math.sin(a)*2.5);hz.forEach((s_,i)=>{const b=a-(i+1)*.12;s_.position.set(HX+Math.cos(b)*2.5,0,Math.sin(b)*2.5);s_.material.opacity=(k>0&&k<7.5?1:0)*(1-i/12)});tS.set("1 SN · TUR "+k.toFixed(1).replace(".",","))}else hz.forEach(s_=>s_.material.opacity=0);
    // saat
    const kk=mod==="gun"?eio(sm(.1,.85,u)):0;kd.ibre(kk*4*PI);kS.set(Math.round(86400*kk).toLocaleString("tr-TR")+" SN");kS2.set(Math.round(24*kk)+" SAAT");
    // İstanbul–Ankara
    const zk=mod==="hiz"?sm(.25,.85,u):0;const zx=YX-YL/2+YL*zk;so2.position.set(zx,.6,0);so2.rotation.set(.35,t*.4,0);zS.set((26.5*zk).toFixed(1).replace(".",",")+" SN");iz2.position.set(YX-YL/2,.6,0);iz2.scale.x=Math.max(.001,YL*zk);iz2.visible=zk>.01;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.k!==B.k?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- RÜZGÂR: rüzgâr 2 kat → güç 8 kat (P = ½ ρ A v³) ---------- */
S.ruzgar=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const HH=9,RR=6.3,W=12.1*2*PI/60,RZ=.55;
  const kule=new THREE.Mesh(new THREE.CylinderGeometry(.19,.32,HH,28),std("#f3f5fa",.2,.5));kule.position.y=HH/2;sc.add(kule);
  const nac=new THREE.Mesh(new THREE.BoxGeometry(.5,.5,1.3),std("#e9ecf0",.2,.5));nac.position.set(0,HH+.1,-.2);sc.add(nac);
  const rot=new THREE.Group();rot.position.set(0,HH+.1,RZ);sc.add(rot);const gb=new THREE.Mesh(new THREE.SphereGeometry(.3,32,24),std("#f3f5fa",.2,.4));gb.scale.z=1.3;rot.add(gb);
  for(let i=0;i<3;i++){const k=new THREE.Group();const b=new THREE.Mesh(new THREE.CylinderGeometry(.03,.2,RR-.2,10),std("#f6f7f9",.1,.45));b.scale.set(1.5,1,.35);b.position.y=(RR-.2)/2+.2;k.add(b);
    const uc=new THREE.Mesh(new THREE.BoxGeometry(.09,.5,.04),bas("#e0452a"));uc.position.y=RR-.3;k.add(uc);k.rotation.z=i*2.094;rot.add(k)}
  // süpürülen daire
  const dsk=new THREE.Mesh(new THREE.CircleGeometry(RR,64),new THREE.MeshBasicMaterial({color:L("#5fb4ff"),transparent:true,opacity:.28,side:THREE.DoubleSide,depthWrite:false}));dsk.position.set(0,HH+.1,RZ+.25);dsk.userData.kabuk=1;sc.add(dsk);
  const dc=[];for(let i=0;i<=96;i++){const a=i/96*2*PI;dc.push(V3(Math.cos(a)*RR,HH+.1+Math.sin(a)*RR,RZ+.26))}const dcz=cizgi(dc,"#1580bd",1);sc.add(dcz);
  const olc=olcu(V3(-RR,HH+.1,RZ+.4),V3(RR,HH+.1,RZ+.4),"126 M","#e0452a",{boy:1.1,yer:V3(0,-1.0,0),cent:.4});sc.add(olc);
  const aY=dyazi({boy:1.3,renk:"#1580bd",gen:12});sc.add(aY);
  // rüzgâr parçacıkları (+z'den −z'ye)
  const NP=700,ZB=16,ZL=26;const wp=pts(NP,.55,false);sc.add(wp);const PR=[];for(let i=0;i<NP;i++)PR.push([Math.sqrt(rnd())*RR*1.05,rnd()*2*PI,rnd()]);
  // 1 saniyelik hava dilimi
  const dil=new THREE.Mesh(new THREE.CylinderGeometry(RR,RR,1,64,1,true),new THREE.MeshBasicMaterial({color:L("#1580bd"),transparent:true,opacity:.22,side:THREE.DoubleSide,depthWrite:false}));dil.rotation.x=PI/2;dil.userData.kabuk=1;sc.add(dil);
  const dk1=new THREE.Mesh(new THREE.CircleGeometry(RR,64),new THREE.MeshBasicMaterial({color:L("#1580bd"),transparent:true,opacity:.18,side:THREE.DoubleSide,depthWrite:false}));dk1.userData.kabuk=1;sc.add(dk1);const dk2=dk1.clone();sc.add(dk2);
  const tY=dyazi({boy:1.3,renk:"#1580bd",gen:12});sc.add(tY);const vY=dyazi({boy:1.1,renk:"#16213a",gen:12});sc.add(vY);
  // yan alan: küpler (v³) + güç sütunları + fren mesafesi
  const CX=22;const kup=(h,s)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(s,s,s),std(h,0,.5));return m};
  const k1=kup("#f0a020",1.6);sc.add(k1);const k8=[];for(let i=0;i<8;i++){const m=kup("#1580bd",1.55);sc.add(m);k8.push(m)}
  const kY1=yazi("RÜZGÂR v",{boy:.6,renk:"#de8400"});sc.add(kY1);const kY2=yazi("RÜZGÂR 2v",{boy:.6,renk:"#1580bd"});sc.add(kY2);const kS=dyazi({boy:1.3,renk:"#1580bd",gen:6});sc.add(kS);
  const s1=new THREE.Mesh(new THREE.BoxGeometry(1.6,1,1),std("#f0a020",0,.5)),s2=new THREE.Mesh(new THREE.BoxGeometry(1.6,1,1),std("#1580bd",0,.5));sc.add(s1,s2);
  const gS1=dyazi({boy:.7,renk:"#de8400",gen:12}),gS2=dyazi({boy:.7,renk:"#1580bd",gen:12});sc.add(gS1,gS2);const gL1=yazi("5 M/SN",{boy:.55,renk:"#16213a"}),gL2=yazi("10 M/SN",{boy:.55,renk:"#16213a"});sc.add(gL1,gL2);
  const FX=-20;const a1=araba(),a2=araba();sc.add(a1,a2);const f1=new THREE.Mesh(new THREE.BoxGeometry(1,.04,.5),bas("#f0a020")),f2=new THREE.Mesh(new THREE.BoxGeometry(1,.04,.5),bas("#e0452a"));sc.add(f1,f2);
  const fY1=dyazi({boy:.6,renk:"#de8400",gen:10}),fY2=dyazi({boy:.6,renk:"#e0452a",gen:10});sc.add(fY1,fY2);const fL1=yazi("32 KM/SA",{boy:.45,renk:"#16213a",sol:true}),fL2=yazi("64 KM/SA",{boy:.45,renk:"#16213a",sol:true});sc.add(fL1,fL2);
  const P={ana:{t:V3(0,7.7,0),d:52,w:PI/2-.62,p:.08,ky:.12},on:{t:V3(0,HH,0),d:44,w:PI/2-.2,p:.04,ky:.12},kup:{t:V3(CX-.4,2.2,0),d:22,w:PI/2-.35,p:.22,ky:.06},guc:{t:V3(CX,1.8,0),d:18,w:PI/2,p:.08,ky:.12},fren:{t:V3(FX+1.2,.8,0),d:17,w:PI/2-.1,p:.3,ky:.1},son:{t:V3(4,7.7,0),d:54,w:PI/2-.55,p:.08,ky:.12}};
  const MP={soru:"ana",alan:"on",hava:"ana",iki:"ana",kare:"fren",sekiz:"kup",guc:"guc",yari:"ana",son:"son"};
  const tq=cam(46);const poz=m=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;rot.rotation.z=-t*W;
    const v={soru:6,alan:5,hava:5,iki:10,kare:10,sekiz:10,guc:10,yari:5,son:10}[mod]||5;
    // parçacıklar
    const WP=wp.geometry.attributes.position.array,WC=wp.geometry.attributes.color.array;const vs=v*.1;const ac=L("#1580bd");
    for(let i=0;i<NP;i++){const [r,a,ph]=PR[i];const q=((ph+t*vs/ZL*1.6)%1);const z=ZB-q*ZL;const yv=Math.sin(a)*r,xv=Math.cos(a)*r;const sp=z<RZ?1+(RZ-z)*.015:1;WP.set([xv*sp,HH+.1+yv*sp,z],i*3);const fa=Math.min(1,q*6,(1-q)*6);WC.set([ac.r*fa,ac.g*fa,ac.b*fa],i*3)}
    wp.geometry.attributes.position.needsUpdate=wp.geometry.attributes.color.needsUpdate=true;const turv=MP[mod]==="ana"||MP[mod]==="on"||mod==="son";wp.visible=turv;
    // alan
    const av=mod==="alan";dsk.visible=av||mod==="hava"||mod==="iki";dsk.material.opacity=av?.2*sm(.1,.45,u):.12;dcz.visible=dsk.visible;olc.visible=av;olc.ilerle(sm(.05,.4,u));aY.visible=av;aY.set(Math.round(12469*eo(sm(.45,.8,u))).toLocaleString("tr-TR")+" M²");aY.position.set(0,HH+RR+1.5,RZ);
    // hava dilimi
    const hv=mod==="hava"||mod==="iki";[dil,dk1,dk2,tY,vY].forEach(x=>x.visible=hv);if(hv){const L_=v/10;const k=mod==="iki"?eio(sm(.05,.45,u)):0;const Lk=lerp(.5,L_,k);const z0=RZ+.3+Lk;dil.scale.y=Lk;dil.position.set(0,HH+.1,RZ+.3+Lk/2);dk1.position.set(0,HH+.1,RZ+.3);dk2.position.set(0,HH+.1,z0);
      tY.set(Math.round(lerp(76,153,k))+" TON / SN");tY.position.set(0,HH+RR+1.6,RZ);vY.set((lerp(5,10,k)).toFixed(0)+" M/SN RÜZGÂR");vY.position.set(0,HH-RR-1.3,RZ+2)}
    // fren mesafesi (hız ×2 → mesafe ×4)
    const fv=mod==="kare";[a1,a2,f1,f2,fY1,fY2,fL1,fL2].forEach(x=>x.visible=fv);if(fv){const k1_=eio(sm(.1,.4,u)),k2_=eio(sm(.4,.85,u));const U=1.1;
      a1.position.set(FX-1.2+U*k1_,0,1.3);a2.position.set(FX-1.2+4*U*k2_,0,-1.3);f1.scale.x=Math.max(.001,U*k1_);f1.position.set(FX-.4+U*k1_/2,.03,1.3);f2.scale.x=Math.max(.001,4*U*k2_);f2.position.set(FX-.4+4*U*k2_/2,.03,-1.3);
      fY1.set("6 M");fY1.position.set(FX+U+.8,.9,1.3);fY1.visible=k1_>.95;fY2.set("24 M");fY2.position.set(FX+4*U+.8,.9,-1.3);fY2.visible=k2_>.95;fL1.position.set(FX-1.9,1.25,1.3);fL2.position.set(FX-1.9,1.25,-1.3)}
    // küpler
    const kv=mod==="sekiz"||mod==="yari"||mod==="son";k1.visible=kY1.visible=kv;kY2.visible=kS.visible=kv;
    let bx=CX,by=0,bz=0,sk=1;if(mod==="yari"||mod==="son"){bx=6.2;by=0;bz=3;sk=.8}
    k1.scale.setScalar(sk);k1.position.set(bx-3.2*sk,by+.8*sk,bz);kY1.position.set(bx-3.2*sk,by+2.3*sk,bz);
    let nk=8;if(mod==="sekiz")nk=Math.round(8*sm(.15,.75,u));else if(mod==="yari")nk=Math.max(1,8-Math.round(7*sm(.3,.8,u)));
    k8.forEach((m,i)=>{const ix=i%2,iy=Math.floor(i/4),iz=Math.floor(i/2)%2;const ap=mod==="sekiz"?eob(cl((u-.15-i*.075)/.12)):(i<nk?1:Math.max(.001,1-sm(.3+(7-i)*.07,.38+(7-i)*.07,u)));m.visible=kv&&ap>.002;m.scale.setScalar(sk*Math.max(.001,ap));m.position.set(bx+(.8+ix*1.6)*sk,by+(.8+iy*1.6)*sk,bz+(iz-.5)*1.6*sk)});
    kY2.position.set(bx+1.6*sk,by+3.7*sk,bz);kS.set("×"+(mod==="yari"?(nk===1?"1":String(nk)):String(nk)));kS.position.set(bx+1.6*sk,by+4.7*sk,bz);kS.visible=kv&&mod!=="son"?true:kv;if(mod==="yari"&&u>.8)kS.set("1/8");
    // güç sütunları
    const gv=mod==="guc";[s1,s2,gS1,gS2,gL1,gL2].forEach(x=>x.visible=gv);if(gv){const h1=Math.max(.001,.45*.95*eio(sm(.05,.35,u))),h2=Math.max(.001,.45*7.6*eio(sm(.4,.85,u)));s1.scale.y=h1;s1.position.set(CX-1.8,h1/2,0);s2.scale.y=h2;s2.position.set(CX+1.8,h2/2,0);
      gS1.set("≈ "+(.95*eio(sm(.05,.35,u))).toFixed(2).replace(".",",")+" MW");gS1.position.set(CX-1.8,h1+.6,0);gS2.set("≈ "+(7.6*eio(sm(.4,.85,u))).toFixed(1).replace(".",",")+" MW");gS2.position.set(CX+1.8,h2+.6,0);gL1.position.set(CX-1.8,-.6,1);gL2.position.set(CX+1.8,-.6,1)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.k!==B.k&&A.p.distanceTo(B.p)>20?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- MARS YOLU: neden 7 ay, neden 26 ayda bir (Hohmann yarım elips) ---------- */
S.marsyol=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const RE=5,RM=7.6,TT=259,A0=-PI/2,AM0=A0+44*PI/180;
  const g=gunes(.65);sc.add(g);sc.add(new THREE.AmbientLight(L("#40506a"),.7));const dl=new THREE.PointLight(L("#ffffff"),1.5,0,0);sc.add(dl);
  const P=(a,r,y=0)=>V3(Math.cos(a)*r,y,-Math.sin(a)*r);
  const yo=r=>{const p=[];for(let i=0;i<=200;i++)p.push(P(i/200*2*PI,r));return p};
  const yE=cizgi(yo(RE),"#1580bd",.5,.25),yM=cizgi(yo(RM),"#e0452a",.5,.25);sc.add(yE,yM);
  const e=dunya(.5);sc.add(e);const ma=new THREE.Mesh(new THREE.SphereGeometry(.42,64,48),new THREE.MeshStandardMaterial({map:marsTex(),roughness:.95,metalness:0}));sc.add(ma);
  const eY=yazi("DÜNYA",{boy:.62,renk:"#1580bd"}),mY=yazi("MARS",{boy:.62,renk:"#e0452a"}),gY=yazi("GÜNEŞ",{boy:.5,renk:"#de8400"});gY.position.set(0,0,1.9);sc.add(eY,mY,gY);
  // Hohmann yarım elips
  const aa=(RE+RM)/2,ee=(RM-RE)/(RM+RE);const rN=nu=>aa*(1-ee*ee)/(1+ee*Math.cos(nu));
  const nuF=f=>{const Mm=PI*f;let E=Mm;for(let i=0;i<8;i++)E=E-(E-ee*Math.sin(E)-Mm)/(1-ee*Math.cos(E));return 2*Math.atan(Math.sqrt((1+ee)/(1-ee))*Math.tan(E/2))};
  const hp=[];for(let i=0;i<=120;i++){const nu=i/120*PI;hp.push(P(A0+nu,rN(nu),.02))}
  const hk=cizgi(hp,"#13a35a",.9,.22);sc.add(hk);const hz=cizgi(hp,"#de8400",1);sc.add(hz);
  const hT=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(hp),160,.08,8,false),bas("#de8400"));hT.userData.kabuk=1;sc.add(hT);
  const so=sondaM();so.scale.setScalar(.55);sc.add(so);
  const gS=dyazi({boy:.85,renk:"#e0452a",gen:9,sol:true});sc.add(gS);
  const t1=yazi("30.07.2020",{boy:.55,renk:"#16213a"}),t2=yazi("18.02.2021",{boy:.55,renk:"#16213a"});sc.add(t1,t2);
  const kmY=yazi("472 MİLYON KM",{boy:.6,renk:"#de8400"});sc.add(kmY);
  // 3 × Dünya–Güneş cetveli
  const CZ=RM+2.2;const cet=[0,1,2].map(i=>{const l=new THREE.Mesh(new THREE.BoxGeometry(RE-.1,.08,.22),bas(i%2?"#1580bd":"#de8400"));l.position.set(-1.5*RE+RE/2+i*RE,0,CZ);l.userData.kabuk=1;sc.add(l);return l});
  const cY=dyazi({boy:.75,renk:"#16213a",gen:22});cY.position.set(0,0,CZ+1.1);sc.add(cY);
  // düz yol
  const dz=cizgi([V3(0,0,0),V3(1,0,0)],"#e0452a",.95,.25);sc.add(dz);const hy=sondaM();hy.scale.setScalar(.45);sc.add(hy);
  const xx=new THREE.Group();[1,-1].forEach(s=>{const b=new THREE.Mesh(new THREE.BoxGeometry(1.1,.06,.18),bas("#e0452a"));b.rotation.y=s*PI/4;b.userData.kabuk=1;xx.add(b)});sc.add(xx);
  const vY=dyazi({boy:.7,renk:"#e0452a",gen:10,sol:true});sc.add(vY);
  // açı
  const r1=cizgi([V3(0,0,0),V3(1,0,0)],"#1580bd",.9),r2=cizgi([V3(0,0,0),V3(1,0,0)],"#e0452a",.9);sc.add(r1,r2);
  const ay=new THREE.Line(new THREE.BufferGeometry().setFromPoints(Array.from({length:41},()=>V3(0,0,0))),new THREE.LineBasicMaterial({color:L("#16213a")}));ay.frustumCulled=false;sc.add(ay);
  const aY=dyazi({boy:.9,renk:"#16213a",gen:5});sc.add(aY);const mS=dyazi({boy:1.1,renk:"#16213a",gen:8});mS.position.set(0,0,-2.7);sc.add(mS);
  // hızlı yol (çok yakıt)
  const a2=(RE+12)/2,e2=(12-RE)/(12+RE);const fp=[];for(let i=0;i<=80;i++){const nu=i/80*1.5;const r=a2*(1-e2*e2)/(1+e2*Math.cos(nu));if(r>RM)break;fp.push(P(A0+nu,r,.02))}
  const fz=cizgi(fp,"#e0452a",1);sc.add(fz);const fT=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(fp),80,.07,8,false),bas("#e0452a"));fT.userData.kabuk=1;sc.add(fT);
  const yk1=yazi("EN AZ YAKIT",{boy:.6,renk:"#13a35a"}),yk2=yazi("ÇOK YAKIT",{boy:.6,renk:"#e0452a"});sc.add(yk1,yk2);
  const P_={ana:{t:V3(0,0,-.2),d:44,w:PI/2,p:.92,ky:.085},yak:{t:V3(0,0,.4),d:42,w:PI/2,p:.9,ky:.085},son:{t:V3(0,0,-.2),d:46,w:PI/2-.15,p:.95,ky:.085}};
  const MP={duz:"yak",aci:"yak",yakit:"yak",son:"son"};
  const tq=cam(46);const poz=m=>{const k=MP[m]||"ana",A=P_[k];orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;g.ayar(t,1);e.ayar(t);ma.rotation.y=t*.2;
    let f=0,D=0,hv=false,hzv=false;
    if(mod==="yolculuk"||mod==="yay"){f=mod==="yay"?eio(sm(.4,.95,u)):eio(sm(.05,.9,u));hv=true}
    else if(mod==="mesafe"||mod==="son"){f=1;hv=true}
    else if(mod==="pencere"){D=780*eio(sm(.05,.9,u))}
    else if(mod==="duz"){D=0}
    const gun=f*TT+D;const aE=A0+2*PI*gun/365.25;let aM=AM0+2*PI*gun/687;if(mod==="duz")aM+=sm(.25,.9,u)*.75;
    e.position.copy(P(aE,RE));ma.position.copy(P(aM,RM));eY.position.copy(e.position).add(V3(0,0,1.15));mY.position.copy(ma.position).add(V3(0,0,-1.05));
    // sonda
    const nu=nuF(f);const sp=P(A0+nu,rN(nu),.0);so.visible=mod!=="pencere";so.position.copy(f>0?sp:e.position.clone().add(V3(.7,0,0)));so.rotation.set(-1.1,0,t*.4);
    gS.visible=mod==="yolculuk";gS.set(Math.round(203*f)+" GÜN");gS.position.copy(sp).add(V3(.8,0,.4));
    t1.visible=mod==="yolculuk";t1.position.copy(P(A0,RE)).add(V3(2.4,0,.3));t2.visible=mod==="yolculuk"&&f>.97;t2.position.copy(P(A0+PI,RM)).add(V3(0,0,-1.9));
    // elips çizgileri
    const hkv=mod==="yay"||mod==="aci"||mod==="yakit"||mod==="son"||mod==="mesafe";hk.visible=hkv;hk.ilerle(mod==="yay"?sm(.05,.4,u):1);
    const ik=mod==="mesafe"||mod==="son"?1:(hv?f:0);hz.visible=ik>0;hz.ilerle(ik);hT.visible=mod==="mesafe";
    kmY.visible=mod==="mesafe"||mod==="son";kmY.position.set(2.9,0,.9);kmY.material.opacity=mod==="mesafe"?sm(.1,.3,u):1;
    // cetvel
    const cv=mod==="mesafe";const nc=cv?Math.min(3,Math.floor(sm(.35,.85,u)*3.2)):0;cet.forEach((l,i)=>l.visible=i<nc);cY.visible=cv&&nc>0;cY.set(nc+" × DÜNYA–GÜNEŞ");
    // düz yol
    const dv=mod==="duz";dz.visible=hy.visible=xx.visible=vY.visible=dv;if(dv){const A=e.position.clone(),B=P(AM0,RM);const d_=B.clone().sub(A);dz.position.copy(A);dz.scale.set(d_.length(),1,1);dz.rotation.y=-Math.atan2(d_.z,d_.x);
      const k=eio(sm(.25,.9,u));hy.position.copy(A).addScaledVector(d_,k);hy.rotation.set(-1.1,0,t*.4);xx.position.copy(B);xx.visible=u>.88;vY.set("24 KM/SN");vY.position.copy(ma.position).add(V3(-3.4,0,-1.0))}
    // açı
    const av=mod==="aci"||mod==="pencere";[r1,r2,ay,aY].forEach(x=>x.visible=av);if(av){const k=mod==="aci"?sm(.05,.4,u):1;
      r1.scale.set(RE*k,1,1);r1.rotation.y=aE;r2.scale.set(RM*k,1,1);r2.rotation.y=aM;
      let df=((aM-aE)%(2*PI)+2*PI)%(2*PI);const AP=ay.geometry.attributes.position.array;for(let i=0;i<=40;i++){const q=P(aE+df*i/40,2.6);AP.set([q.x,.03,q.z],i*3)}ay.geometry.attributes.position.needsUpdate=true;
      aY.set(Math.round(df*180/PI)+"°");aY.position.copy(P(aE+df/2,3.6));aY.material.opacity=k}
    mS.visible=mod==="pencere";mS.set("AY "+Math.round(26*D/780));
    // yakıt
    const yv=mod==="yakit";fz.visible=fT.visible=yk1.visible=yk2.visible=yv;if(yv){fz.ilerle(sm(.3,.7,u));fT.visible=u>.7;yk1.position.copy(P(A0+PI*.75,rN(PI*.75))).add(V3(1.6,0,0));yk2.position.copy(fp[fp.length-1]).add(V3(1.9,0,.6));yk2.material.opacity=sm(.55,.75,u)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- KUŞ: elektrik telinde kuş neden çarpılmaz (iki ayak arası gerilim farkı) ---------- */
function kusM(h="#5d6679"){const g=new THREE.Group();const m=std(h,0,.6),bm=std("#f7f8fa",0,.6);
  const gv=new THREE.Mesh(new THREE.SphereGeometry(.2,20,14),m);gv.scale.set(1.35,1,1);gv.position.y=.27;g.add(gv);
  const gs=new THREE.Mesh(new THREE.SphereGeometry(.15,20,14),bm);gs.scale.set(1.1,.9,.9);gs.position.set(.1,.22,0);g.add(gs);
  const bs=new THREE.Mesh(new THREE.SphereGeometry(.12,20,14),m);bs.position.set(.27,.48,0);g.add(bs);
  const ga=new THREE.Mesh(new THREE.SphereGeometry(.025,10,8),bas("#1b2233"));ga.position.set(.34,.52,.09);g.add(ga);const ga2=ga.clone();ga2.position.z=-.09;g.add(ga2);
  const ga3=new THREE.Mesh(new THREE.ConeGeometry(.045,.14,10),std("#f0a020",0,.5));ga3.rotation.z=-PI/2;ga3.position.set(.44,.46,0);g.add(ga3);
  const ku=new THREE.Mesh(new THREE.BoxGeometry(.32,.04,.14),m);ku.position.set(-.36,.27,0);ku.rotation.z=.25;g.add(ku);
  const kn=new THREE.Group();kn.position.set(0,.33,0);g.add(kn);const kn1=new THREE.Mesh(new THREE.BoxGeometry(.38,.03,.2),std("#3a4152",0,.6));kn1.position.set(-.06,0,.15);kn.add(kn1);const kn2=kn1.clone();kn2.position.z=-.15;kn.add(kn2);
  const ay=[-.05,.05].map((x,i)=>{const b=new THREE.Mesh(new THREE.CylinderGeometry(.012,.012,.16,6),std("#f0a020",0,.5));b.position.set(.02,.08,(i?1:-1)*.05);g.add(b);return b});
  g.kanat=(a,s=1)=>{kn1.rotation.x=-a;kn2.rotation.x=a;kn1.scale.x=kn2.scale.x=s;kn1.position.z=.15+(s-1)*0;};return g}
S.kus=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const TX=6.5,SK=2;
  const d1=direkM(4.2),d2=direkM(4.2);d1.scale.setScalar(SK);d2.scale.setScalar(SK);d1.position.x=-TX;d2.position.x=TX;sc.add(d1,d2);
  const SAG=.9;const UC=d1.uc.map(p=>p.clone().multiplyScalar(SK));
  const telY=(x,u)=>u.y-SAG*(1-Math.pow(x/TX,2));
  const teller=UC.map(u=>{const ps=[];for(let i=0;i<=80;i++){const x=-TX+i/80*2*TX;ps.push(V3(x,telY(x,u),u.z))}const tb=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(ps),120,.045,8,false),std("#3a4152",.5,.4));tb.userData.kabuk=1;sc.add(tb);return tb});
  const TU=UC[3];const BX=0,BY=telY(BX,TU),BZ=TU.z;// kuşun teli: üst ön
  const ks=kusM();ks.position.set(BX,BY+.04,BZ);sc.add(ks);
  // elektronlar (kuşun teli boyunca)
  const NE=90,ep=pts(NE,.2,false);sc.add(ep);
  const vS=dyazi({boy:.3,renk:"#e0452a",gen:12});sc.add(vS);const pr=prizM();pr.scale.setScalar(.45);sc.add(pr);const pS=yazi("PRİZ 230 V",{boy:.2,renk:"#16213a"});sc.add(pS);
  // direnç cetveli
  const rS=yazi("1 KM TEL ≈ 0,07 Ω",{boy:.26,renk:"#1580bd"});sc.add(rS);const rS2=yazi("KESİT ≈ 400 MM²",{boy:.2,renk:"#16213a"});sc.add(rS2);
  // ayak arası ölçü
  const ol=olcu(V3(BX-.05+.02,BY+.02,BZ+.25),V3(BX+.05+.02,BY+.02,BZ+.25),"5 CM","#e0452a",{boy:.12,yer:V3(.28,.14,0),cent:.03});sc.add(ol);
  const fS=dyazi({boy:.13,renk:"#e0452a",gen:14});sc.add(fS);const iS=dyazi({boy:.1,renk:"#1580bd",gen:14});sc.add(iS);
  // kalem pil
  const pil=new THREE.Group();const pg=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.5,24),std("#16213a",.3,.4));pil.add(pg);const pb=new THREE.Mesh(new THREE.CylinderGeometry(.071,.071,.16,24),std("#f0a020",.3,.4));pb.position.y=.17;pil.add(pb);const pu_=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,.03,12),std("#c9ccd4",.8,.3));pu_.position.y=.265;pil.add(pu_);sc.add(pil);
  const plS=yazi("KALEM PİL 1,5 V",{boy:.1,renk:"#16213a"});sc.add(plS);
  // tehlike: direğe yakın ikinci kuş, kanat direğe değer
  const k2=kusM("#8a5a2b");k2.scale.setScalar(1.6);const XB=-TX+1.5;k2.position.set(XB,telY(XB,TU)+.06,TU.z);sc.add(k2);const kv=new THREE.Mesh(new THREE.BoxGeometry(1,.05,.3),std("#5a3a1a",0,.6));sc.add(kv);const KO=V3(XB,telY(XB,TU)+.06+.55,TU.z),KU=V3(-TX+.05,UC[3].y+.72,TU.z-.2);
  const kv2=new THREE.Mesh(new THREE.SphereGeometry(.18,16,12),bas("#e0452a",{transparent:true}));kv2.userData.kabuk=1;sc.add(kv2);const sp=spr("#ff6a4d",1.6,0);sc.add(sp);const uY=yazi("⚠ DEVRE TAMAM",{boy:.26,renk:"#e0452a"});sc.add(uY);
  const P={ana:{t:V3(0,5.6,0),d:32,w:PI/2-.12,p:.1,ky:.05},tel:{t:V3(0,BY+.35,BZ),d:7,w:PI/2-.3,p:.12,ky:.03},yakin:{t:V3(BX,BY+.15,BZ),d:4.2,w:PI/2-.15,p:.1,ky:.0},pil:{t:V3(BX+.35,BY+.15,BZ),d:4.4,w:PI/2-.1,p:.1,ky:.0},direk:{t:V3(XB-.6,telY(XB,TU)+.1,TU.z),d:7.5,w:PI/2+.05,p:.06,ky:.0}};
  const MP={soru:"ana",gerilim:"tel",akim:"tel",direnc:"tel",ayak:"yakin",hesap:"yakin",kiyas:"pil",tehlike:"direk",son:"ana"};
  const tq=cam(46);const poz=m=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // kuş iner (soru), sonra oturur
    if(mod==="soru"){const k=eio(sm(.05,.55,u));ks.position.set(BX-2.5*(1-k),BY+.04+3*(1-k),BZ);ks.kanat(k<1?Math.sin(t*22)*.9:0)}else{ks.position.set(BX,BY+.04,BZ);ks.kanat(0)}
    // elektronlar
    const EP=ep.geometry.attributes.position.array,EC=ep.geometry.attributes.color.array;const ac=L("#1580bd");const ev=mod!=="soru";ep.visible=ev;
    for(let i=0;i<NE;i++){const q=((i/NE+t*.06)%1);const x=-TX+q*2*TX;EP.set([x,telY(x,TU)+.0,BZ+.075],i*3);const fa=Math.min(1,q*8,(1-q)*8);EC.set([ac.r*fa,ac.g*fa,ac.b*fa],i*3)}ep.geometry.attributes.position.needsUpdate=ep.geometry.attributes.color.needsUpdate=true;
    // gerilim
    const gv=mod==="gerilim";vS.visible=pr.visible=pS.visible=gv;if(gv){vS.set(Math.round(380000*eo(sm(.05,.4,u))).toLocaleString("tr-TR")+" V");vS.position.set(BX-.9,BY+1.05,BZ);pr.position.set(BX+1.15,BY+1.1,BZ);pS.position.set(BX+1.15,BY+.7,BZ);pr.visible=pS.visible=u>.45}
    rS.visible=rS2.visible=mod==="direnc";rS.position.set(BX,BY+1.15,BZ);rS2.position.set(BX,BY+.9,BZ);rS.material.opacity=rS2.material.opacity=sm(.1,.3,u);
    // ayak
    const av=mod==="ayak"||mod==="hesap";ol.visible=av;ol.ilerle(mod==="ayak"?sm(.15,.6,u):1);
    fS.visible=mod==="hesap";fS.set("FARK ≈ "+(3.5*eo(sm(.3,.7,u))).toFixed(1).replace(".",",")+" mV");fS.position.set(BX,BY+1.0,BZ+.1);
    iS.visible=mod==="hesap";iS.set("1.000 A →");iS.position.set(BX-.6,BY+.55,BZ+.1);
    // pil
    const pv=mod==="kiyas";pil.visible=plS.visible=pv;if(pv){const k=eob(sm(.05,.3,u));pil.scale.setScalar(Math.max(.001,k));pil.position.set(BX+.8,BY+.3,BZ+.05);plS.position.set(BX+.8,BY+.68,BZ+.05)}
    // tehlike
    const tv=mod==="tehlike";k2.visible=kv.visible=tv;const ac_=sm(.2,.55,u);k2.kanat(0);const KD=KU.clone().sub(KO);const KL=KD.length()*lerp(.35,1,ac_);KD.normalize();kv.position.copy(KO).addScaledVector(KD,KL/2);kv.quaternion.setFromUnitVectors(V3(1,0,0),KD);kv.scale.x=KL;
    const temas=tv&&u>.55;kv2.visible=temas;kv2.position.copy(KU);kv2.scale.setScalar(1+Math.sin(t*30)*.3);sp.material.opacity=temas?.8+Math.sin(t*25)*.2:0;sp.position.copy(kv2.position);uY.visible=temas;uY.position.set(XB-.3,telY(XB,TU)+1.55,TU.z);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=eio(sm(0,.4,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- HAFİF: Güneş saniyede kaç ton hafifler (E = m·c²) ---------- */
S.hafif=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.8));const dl=new THREE.DirectionalLight(L("#ffffff"),1.2);dl.position.set(3,4,8);sc.add(dl);
  const R=3;const g=gunes(R);sc.add(g);
  // ışık kabukları (kameraya dönük halkalar) + dışa giden ışık parçacıkları
  const hp=[];for(let i=0;i<=128;i++){const a=i/128*2*PI;hp.push(V3(Math.cos(a),Math.sin(a),0))}
  const kab=[0,1,2].map(()=>{const l=cizgi(hp,"#f0a020",1);l.userData.bb=1;sc.add(l);return l});
  const NF=36,fo=[];for(let i=0;i<NF;i++){const s_=spr("#f2c46b",.45,0);sc.add(s_);fo.push(s_)}
  // kütle parçaları (kütle → ışık)
  const NK=14,kp=[];for(let i=0;i<NK;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.42,.42,.42),std("#8a6a4a",.1,.6));sc.add(m);kp.push(m)}
  const fl=spr("#ffe3a0",2.4,0);sc.add(fl);
  const eY=yazi("E = m · c²",{boy:1.0,renk:"#16213a"});sc.add(eY);const tY=yazi("KÜTLE → IŞIK",{boy:.6,renk:"#de8400"});sc.add(tY);
  // yan alan 1: zaman çizgisi (4,6 milyar yıl)
  const YX=-40,YL=6;const zc=cizgi([V3(YX-YL/2,0,0),V3(YX+YL/2,0,0)],"#16213a",1);sc.add(zc);
  for(let i=0;i<=4;i++){const x=YX-YL/2+YL*i/4.6;const l=cizgi([V3(x,-.18,0),V3(x,.18,0)],"#16213a",1);sc.add(l);const y_=yazi(String(i),{boy:.42,renk:"#16213a"});y_.position.set(x,-.6,0);sc.add(y_)}
  const bY=yazi("MİLYAR YIL",{boy:.4,renk:"#16213a"});bY.position.set(YX,-1.25,0);sc.add(bY);
  const g2=gunes(.55);sc.add(g2);const yS=dyazi({boy:.75,renk:"#de8400",gen:10});sc.add(yS);const iz=cizgi([V3(0,0,0),V3(1,0,0)],"#f0a020",1);sc.add(iz);
  // yan alan 2: 100 Dünya
  const DX=40;const dm=new THREE.InstancedMesh(new THREE.SphereGeometry(.21,18,12),std("#2f86c9",0,.5),100);const dum=new THREE.Object3D();
  for(let i=0;i<100;i++){dum.position.set(DX+(i%10-4.5)*.52,(4.5-Math.floor(i/10))*.52,0);dum.updateMatrix();dm.setMatrixAt(i,dum.matrix)}sc.add(dm);
  const dS=dyazi({boy:.8,renk:"#1580bd",gen:10});dS.position.set(DX,3.35,0);sc.add(dS);
  // yan alan 3: 1.700 olimpik havuz
  const HX=80,HC=34,HN=1700,HA=.2;const hm=new THREE.InstancedMesh(new THREE.BoxGeometry(.16,.16,.04),std("#1f9ad6",0,.4),HN);
  for(let i=0;i<HN;i++){dum.position.set(HX+(i%HC-(HC-1)/2)*HA,((HN/HC-1)/2-Math.floor(i/HC))*HA,0);dum.updateMatrix();hm.setMatrixAt(i,dum.matrix)}sc.add(hm);
  const hS=dyazi({boy:1.0,renk:"#1580bd",gen:12});hS.position.set(HX,6.0,0);sc.add(hS);const h1=yazi("1 SANİYE",{boy:.7,renk:"#16213a"});h1.position.set(HX,7.2,0);sc.add(h1);
  // yan alan 4: Güneş'in kütlesi (kare) ve kaybı (köşedeki minik kare)
  const KX=120,KS=8,ks=KS*Math.sqrt(100/332900);
  const kare=new THREE.Mesh(new THREE.BoxGeometry(KS,KS,.05),std("#ffc23a",0,.6));kare.position.set(KX,0,0);sc.add(kare);
  const kirm=new THREE.Mesh(new THREE.BoxGeometry(ks,ks,.08),bas("#e0452a"));kirm.position.set(KX+KS/2-ks/2,KS/2-ks/2,.04);sc.add(kirm);
  const cp=[];for(let i=0;i<=96;i++){const a=i/96*2*PI;cp.push(V3(Math.cos(a),Math.sin(a),0))}const hal=cizgi(cp,"#e0452a",1);hal.position.copy(kirm.position);hal.position.z=.1;sc.add(hal);
  const kY=yazi("GÜNEŞ = 332.900 DÜNYA",{boy:.62,renk:"#16213a"});kY.position.set(KX,-KS/2-.7,0);kY.visible=false;sc.add(kY);
  const kY2=yazi("KAYIP ≈ 100 DÜNYA",{boy:.32,renk:"#e0452a"});kY2.center.set(1,.5);kY2.position.set(KX+KS/2-.15,KS/2-.75,.1);sc.add(kY2);
  const P={tam:{t:V3(0,0,0),d:28,ky:.11},yas:{t:V3(YX,.4,0),d:19,ky:.1},dunya:{t:V3(DX,.0,0),d:20,ky:.1},havuz:{t:V3(HX,0,0),d:36,ky:.11},kutle:{t:V3(KX,0,0),d:27,ky:.11},oran:{t:V3(KX+2.4,2.9,0),d:10,ky:.1}};
  const MP={soru:"tam",guc:"tam",formul:"tam",hesap:"tam",havuz:"havuz",yas:"yas",dunya:"dunya",kutle:"kutle",oran:"oran",son:"tam"};const GR={kutle:"k",oran:"k"};
  const tq=cam(46);const poz=m=>{const k=MP[m]||"tam",A=P[k];orb(tq,A.t,A.d,PI/2,0);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k,gr:GR[k]||k}};
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;g.ayar(t,1);g2.ayar(t,1);
    const ana=MP[mod]==="tam";
    // ışık kabukları ve parçacıklar
    kab.forEach((l,i)=>{const f=((t*.35+i/3)%1);l.visible=ana;l.scale.setScalar(R*1.08+f*7.5);l.material.opacity=(1-f)*.8});
    fo.forEach((s_,i)=>{const a=i/NF*2*PI+.13*i;const f=((t*.3+i*.37)%1);const r=R*1.05+f*8;s_.position.set(Math.cos(a)*r,Math.sin(a)*r,.5);s_.material.opacity=ana?(1-f)*.9:0});
    // kütle → ışık
    const fv=mod==="formul"||mod==="hesap";let fk=0;
    kp.forEach((m,i)=>{let v=false;if(mod==="formul"&&i===0){const k=sm(.25,.75,u);fk=k;const a=PI*.25;const r=R+.4+k*1.5;m.position.set(Math.cos(a)*r,Math.sin(a)*r,1);m.scale.setScalar(Math.max(.001,1-sm(.55,.75,u)));m.rotation.set(t,t*.7,0);v=u>.2}
      else if(mod==="hesap"){const a=i/NK*2*PI+.4;const f=((t*.45+i*.29)%1);const r=R+.3+f*5;m.position.set(Math.cos(a)*r,Math.sin(a)*r,1);m.scale.setScalar(Math.max(.001,1-f));m.rotation.set(t+i,t*.7,0);v=true}
      m.visible=v});
    fl.material.opacity=mod==="formul"?sm(.6,.72,u)*(1-sm(.75,.95,u)):0;fl.position.set(Math.cos(PI*.25)*(R+1.9),Math.sin(PI*.25)*(R+1.9),1.1);fl.scale.setScalar(2.4+sm(.6,.9,u)*3);
    eY.visible=tY.visible=false;eY.position.set(0,R+1.7,1);tY.position.set(0,-R-1.0,1);eY.material.opacity=tY.material.opacity=mod==="formul"?sm(.05,.25,u):1;
    // zaman çizgisi
    const yk=mod==="yas"?eio(sm(.08,.85,u)):0;const yx=YX-YL/2+YL*yk;g2.position.set(yx,.95,0);yS.set((4.6*yk).toFixed(1).replace(".",",")+" MİLYAR");yS.position.set(yx,2.0,0);iz.position.set(YX-YL/2,0,0);iz.scale.x=Math.max(.001,YL*yk);
    // 100 Dünya
    const dn=mod==="dunya"?Math.round(100*eio(sm(.1,.8,u))):100;dm.count=dn;dS.visible=false;
    // havuzlar
    const hn=mod==="havuz"?Math.round(HN*eio(sm(.05,.75,u))):HN;hm.count=Math.max(1,hn);hS.visible=h1.visible=false;
    // kütle karesi
    const kv=mod==="kutle"||mod==="oran";hal.visible=kv;const hr=mod==="oran"?.16+Math.sin(t*5)*.015:lerp(2.2,.5,sm(.3,.9,u));hal.scale.setScalar(hr);kY2.visible=mod==="oran"||u>.6;
    kirm.scale.setScalar(1);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.gr!==B.gr?1:eio(sm(0,.45,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- DEVİR: 50 Hz için jeneratör dakikada kaç tur döner ---------- */
S.devir=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const GY=4.2,WY=1.45,WL=3;
  // jeneratör: stator halkası + bobinler + dönen iki kutuplu mıknatıs
  const gen=new THREE.Group();gen.position.set(0,GY,0);sc.add(gen);
  const st=new THREE.Mesh(new THREE.CylinderGeometry(2.45,2.45,1.3,56,1,true),std("#9aa3b5",.5,.45,{side:THREE.DoubleSide}));st.rotation.x=PI/2;gen.add(st);
  const st2=new THREE.Mesh(new THREE.CylinderGeometry(2.12,2.12,1.3,56,1,true),std("#c9ccd4",.4,.5,{side:THREE.DoubleSide}));st2.rotation.x=PI/2;gen.add(st2);
  const on_=new THREE.Mesh(new THREE.RingGeometry(2.12,2.45,64),std("#7d8799",.5,.45,{side:THREE.DoubleSide}));on_.position.z=.65;gen.add(on_);
  for(let i=0;i<6;i++){const a=i/6*2*PI+PI/6;const b=new THREE.Mesh(new THREE.BoxGeometry(.32,.5,1.1),std("#c9772a",.3,.45));b.position.set(Math.cos(a)*1.9,Math.sin(a)*1.9,0);b.rotation.z=a;gen.add(b)}
  const rot=new THREE.Group();gen.add(rot);
  const nK=new THREE.Mesh(new THREE.BoxGeometry(1.55,.62,.9),std("#e0452a",.1,.5));nK.position.x=.8;rot.add(nK);
  const sK=new THREE.Mesh(new THREE.BoxGeometry(1.55,.62,.9),std("#1580bd",.1,.5));sK.position.x=-.8;rot.add(sK);
  const nY=yazi("N",{boy:.5,renk:"#ffffff"});nY.position.set(1.05,0,.5);rot.add(nY);const sY=yazi("S",{boy:.5,renk:"#ffffff"});sY.position.set(-1.05,0,.5);rot.add(sY);
  const mil=new THREE.Mesh(new THREE.CylinderGeometry(.18,.18,3.2,20),std("#5d6679",.7,.3));mil.rotation.x=PI/2;mil.position.z=-1.2;gen.add(mil);
  const ayak=new THREE.Mesh(new THREE.BoxGeometry(.7,GY-2.45,.7),std("#5d6679",.4,.5));ayak.position.set(0,(GY-2.45)/2,-1.6);sc.add(ayak);
  // dalga grafiği (jeneratörün önünde, altta)
  const NW=240;const wp=[];for(let i=0;i<NW;i++)wp.push(V3(0,0,0));const dals=[0,1,2,3].map(j=>{const l=cizgi(wp,"#e0452a",1);l.position.set(0,(j%2)*.018,1.6+(j>>1)*.018);sc.add(l);return l});const dal=dals[0];dals.forEach(l=>{l.material.depthTest=false;l.renderOrder=5});
  const eks=cizgi([V3(-WL,WY,1.6),V3(WL,WY,1.6)],"#16213a",.6);sc.add(eks);
  const nok=new THREE.Mesh(new THREE.SphereGeometry(.1,14,10),bas("#e0452a"));sc.add(nok);
  const ycY=yazi("yavaş çekim",{boy:.32,renk:"#16213a"});ycY.position.set(-WL+.9,WY+.85,1.6);sc.add(ycY);
  const wS=dyazi({boy:.45,renk:"#e0452a",gen:12});wS.position.set(WL-1.1,WY+.85,1.6);sc.add(wS);
  const dalga=(N,faz,ilk=1)=>{const P_=dal.geometry.attributes.position.array;for(let i=0;i<NW;i++){const f=i/(NW-1);P_[i*3]=-WL+2*WL*f;P_[i*3+1]=WY+.5*Math.sin(2*PI*N*f-faz);P_[i*3+2]=0}dal.geometry.attributes.position.needsUpdate=true;dal.ilerle(ilk);dals.forEach((l,j)=>{if(j){l.geometry.attributes.position.array.set(P_);l.geometry.attributes.position.needsUpdate=true;l.ilerle(ilk)}})};
  // yan alan 1: çamaşır makinesi + hız sütunları
  const CX=30;const cm=new THREE.Group();cm.position.set(CX-1.9,0,0);sc.add(cm);
  const gv=new THREE.Mesh(new THREE.BoxGeometry(2.2,2.6,1.9),std("#f7f8fa",0,.45));gv.position.y=1.3;cm.add(gv);
  const pan=new THREE.Mesh(new THREE.BoxGeometry(2.2,.35,.05),std("#c9ccd4",0,.5));pan.position.set(0,2.4,.97);cm.add(pan);
  const kap=new THREE.Mesh(new THREE.TorusGeometry(.72,.1,12,40),std("#9aa3b5",.6,.3));kap.position.set(0,1.15,.98);cm.add(kap);
  const cam_=new THREE.Mesh(new THREE.CircleGeometry(.7,40),std("#bfe3f5",0,.2,{transparent:true,opacity:.55}));cam_.position.set(0,1.15,.99);cm.add(cam_);
  const tam=new THREE.Group();tam.position.set(0,1.15,.9);cm.add(tam);for(let i=0;i<3;i++){const k=new THREE.Mesh(new THREE.BoxGeometry(.12,.55,.05),std("#5d6679",.5,.4));const a=i/3*2*PI;k.position.set(Math.cos(a)*.35,Math.sin(a)*.35,0);k.rotation.z=a+PI/2;tam.add(k)}
  const cl1=new THREE.Mesh(new THREE.BoxGeometry(.8,1,.8),std("#1580bd",0,.5));sc.add(cl1);const cl2=new THREE.Mesh(new THREE.BoxGeometry(.8,1,.8),std("#e0452a",0,.5));sc.add(cl2);
  const H1=3.4*1400/3000,H2=3.4;const c1Y=dyazi({boy:.42,renk:"#1580bd",gen:8});sc.add(c1Y);const c2Y=dyazi({boy:.42,renk:"#e0452a",gen:8});sc.add(c2Y);
  const a1Y=yazi("ÇAMAŞIR",{boy:.32,renk:"#16213a"});a1Y.position.set(CX+.75,-.35,.6);sc.add(a1Y);const a2Y=yazi("JENERATÖR",{boy:.32,renk:"#16213a"});a2Y.position.set(CX+2.25,-.35,.6);sc.add(a2Y);
  // yan alan 2: frekans göstergesi + evler
  const FX=-30;const kd=kadranM("#e0452a");kd.scale.setScalar(1.5);kd.position.set(FX,4.1,0);sc.add(kd);
  const f50=yazi("50",{boy:.5,renk:"#13a35a"});f50.position.set(FX,4.1+1.9,.2);sc.add(f50);const f49=yazi("49",{boy:.5,renk:"#e0452a"});f49.position.set(FX-1.7,4.1+1.0,.2);sc.add(f49);
  const fS=dyazi({boy:.55,renk:"#16213a",gen:10});fS.position.set(FX,4.1-.6,.3);sc.add(fS);
  const evler=[0,1,2,3].map(i=>{const e=evM();e.scale.setScalar(.6);e.position.set(FX-2.25+i*1.5,.9,1.2);sc.add(e);return e});
  const uY=yazi("⚠ YÜK ATMA",{boy:.5,renk:"#e0452a"});uY.position.set(FX,2.45,1.2);sc.add(uY);
  // yan alan 3: 40 kutuplu baraj jeneratörü
  const BX=60;const bj=new THREE.Group();bj.position.set(BX,GY,0);sc.add(bj);
  const bs=new THREE.Mesh(new THREE.CylinderGeometry(3.25,3.25,1,64,1,true),std("#9aa3b5",.5,.45,{side:THREE.DoubleSide}));bs.rotation.x=PI/2;bj.add(bs);
  const br=new THREE.Group();bj.add(br);const bd=new THREE.Mesh(new THREE.CylinderGeometry(2.55,2.55,.6,64),std("#c9ccd4",.4,.5));bd.rotation.x=PI/2;br.add(bd);
  for(let i=0;i<40;i++){const a=i/40*2*PI;const k=new THREE.Mesh(new THREE.BoxGeometry(.42,.32,.8),std(i%2?"#1580bd":"#e0452a",.1,.5));k.position.set(Math.cos(a)*2.78,Math.sin(a)*2.78,0);k.rotation.z=a;br.add(k)}
  const bY=yazi("40 KUTUP",{boy:.55,renk:"#16213a"});bY.position.set(0,0,.5);bj.add(bY);
  const bA=new THREE.Mesh(new THREE.BoxGeometry(4,GY-3.25,1.2),std("#5d6679",.4,.5));bA.position.set(BX,(GY-3.25)/2,-.8);sc.add(bA);
  const P={ana:{t:V3(0,3.6,0),d:21,w:PI/2-.22,p:.1,ky:.08},yakin:{t:V3(0,3.6,0),d:18,w:PI/2-.12,p:.06,ky:.07},cam:{t:V3(CX,2.2,0),d:17,w:PI/2-.2,p:.12,ky:.09},fr:{t:V3(FX,3.5,0),d:17,w:PI/2,p:.08,ky:.08},bar:{t:V3(BX,3.6,0),d:26,w:PI/2-.2,p:.08,ky:.09}};
  const MP={soru:"ana",frekans:"ana",miknatis:"yakin",saniye:"ana",dakika:"ana",camasir:"cam",sabit:"fr",baraj:"bar",son:"ana"};const GR={ana:"a",yakin:"a"};
  const tq=cam(46);const poz=m=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k,gr:GR[k]||k}};
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // rotor açısı ve dalga
    let ang=t*2.2,N=2,faz=t*2.2,ilk=1,ws="",nv=false;
    if(mod==="miknatis"){const k=eio(sm(.15,.85,u));ang=k*2*PI;N=1;faz=0;ilk=k;nv=true;ws="1 TUR"}
    else if(mod==="frekans"){N=5;faz=t*4;ws="50 Hz"}
    else if(mod==="saniye"){const k=sm(.1,.8,u);N=lerp(1,10,k);faz=t*6;ang=t*lerp(2.2,9,k);ws=Math.round(lerp(1,50,k))+" TUR/SN"}
    else if(mod==="dakika"){N=10;faz=t*6;ang=t*9;ws="3.000 TUR/DK"}
    else if(mod==="son"){N=4;faz=t*4;ang=t*4;ws="50 Hz"}
    rot.rotation.z=ang;dalga(N,faz,ilk);wS.set(ws);wS.visible=!!ws;
    nok.visible=nv;if(nv){const f=eio(sm(.15,.85,u));nok.position.set(-WL+2*WL*f,WY+.5*Math.sin(2*PI*f),1.6)}
    // çamaşır makinesi
    tam.rotation.z=-t*6;const ck=mod==="camasir"?eo(sm(.1,.6,u)):1;
    cl1.scale.y=Math.max(.001,H1*ck);cl1.position.set(CX+.75,H1*ck/2,.6);cl2.scale.y=Math.max(.001,H2*ck);cl2.position.set(CX+2.25,H2*ck/2,.6);
    c1Y.set(Math.round(1400*ck).toLocaleString("tr-TR"));c1Y.position.set(CX+.75,H1*ck+.4,.6);c2Y.set(Math.round(3000*ck).toLocaleString("tr-TR"));c2Y.position.set(CX+2.25,H2*ck+.4,.6);a1Y.position.set(CX+.75,H1*ck+.9,.6);a2Y.position.set(CX+2.25,H2*ck+.9,.6);
    // frekans göstergesi
    const fk=mod==="sabit"?eio(sm(.15,.55,u)):0;kd.ibre(-fk*PI/3+Math.sin(t*7)*.02*(1-fk));fS.set((50-fk).toFixed(1).replace(".",",")+" Hz");
    const kar=mod==="sabit"?sm(.6,.8,u):0;evler.forEach((e,i)=>{const sn=i%2===1&&kar>.5;[e.children[3],e.children[4]].forEach(w=>w.material.color=L(sn?"#3a4152":"#ffd45a"))});uY.visible=kar>.5;
    // baraj jeneratörü (yavaş)
    br.rotation.z=t*.35;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.gr!==B.gr?1:eio(sm(0,.45,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- GALAKSİ: Güneş Samanyolu çevresinde bir turu kaç yılda atar ---------- */
function dinoM(){const g=new THREE.Group();const m=std("#13a35a",0,.6);
  const gv=new THREE.Mesh(new THREE.SphereGeometry(1,24,16),m);gv.scale.set(1.5,.8,.75);gv.position.y=1.9;g.add(gv);
  const bo=new THREE.Mesh(new THREE.CylinderGeometry(.22,.38,2.2,14),m);bo.position.set(1.75,3.0,0);bo.rotation.z=-.62;g.add(bo);
  const ba=new THREE.Mesh(new THREE.SphereGeometry(.36,16,12),m);ba.scale.set(1.4,.85,.9);ba.position.set(2.5,4.0,0);g.add(ba);
  const go=new THREE.Mesh(new THREE.SphereGeometry(.07,8,6),bas("#16213a"));go.position.set(2.75,4.12,.26);g.add(go);
  const ku=new THREE.Mesh(new THREE.ConeGeometry(.45,2.8,14),m);ku.rotation.z=PI/2+.25;ku.position.set(-2.6,1.55,0);g.add(ku);
  [[.8,.38],[.8,-.38],[-.8,.38],[-.8,-.38]].forEach(([x,z])=>{const b=new THREE.Mesh(new THREE.CylinderGeometry(.2,.24,1.4,10),m);b.position.set(x,.7,z);g.add(b)});return g}
S.galaksi=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(3,6,8);sc.add(dl);
  const GRd=9,RS=5.2,A0=PI/2;
  // spiral galaksi (noktalar): 2 kol + disk + şişkinlik
  const gal=new THREE.Group();sc.add(gal);const N=7000;const gp=pts(N,.2,true);const P_=gp.geometry.attributes.position.array,C_=gp.geometry.attributes.color.array;
  for(let i=0;i<N;i++){let x,y,z,cr;const r_=rnd();
    if(i<N*.62){const kol=i%2;const s=Math.pow(rnd(),.8);const r=.8+s*GRd;const a=kol*PI+Math.log(r/.8)/.32+(rnd()-.5)*.55;const sp=(rnd()-.5)*(.35+s*.9);x=Math.cos(a)*r+sp;z=Math.sin(a)*r+(rnd()-.5)*(.35+s*.9);y=(rnd()-.5)*.25;cr=[.35,.45,1]}
    else if(i<N*.85){const r=Math.sqrt(rnd())*GRd;const a=rnd()*2*PI;x=Math.cos(a)*r;z=Math.sin(a)*r;y=(rnd()-.5)*.3;cr=[.55,.5,.9]}
    else{const r=Math.pow(rnd(),1.6)*2.2;const a=rnd()*2*PI;const u=rnd()*2-1;x=Math.cos(a)*r*Math.sqrt(1-u*u);z=Math.sin(a)*r*Math.sqrt(1-u*u);y=u*r*.45;cr=[1,.62,.2]}
    P_.set([x,y,z],i*3);C_.set(cr,i*3)}
  gal.add(gp);const bulge=spr("#ffd9a0",4.2,.9);gal.add(bulge);
  const mY=yazi("MERKEZ",{boy:.6,renk:"#16213a"});mY.position.set(0,1.4,0);sc.add(mY);mY.userData.gal=1;
  // yörünge, iz, Güneş, hız oku
  const yp=[];for(let i=0;i<=240;i++){const a=A0+i/240*2*PI;yp.push(V3(Math.cos(a)*RS,0,Math.sin(a)*RS))}const yor=cizgi(yp,"#16213a",.55,.18);sc.add(yor);
  const izl=cizgi(yp,"#e06a10",1);sc.add(izl);
  const gn=new THREE.Mesh(new THREE.SphereGeometry(.34,24,16),bas("#f0a020"));sc.add(gn);const gs=spr("#ffd9a0",1.6,.9);sc.add(gs);
  const gY=yazi("GÜNEŞ",{boy:.5,renk:"#de8400"});sc.add(gY);
  const ok=okM("#e0452a",.06);sc.add(ok);const sY=dyazi({boy:.55,renk:"#e0452a",gen:14});sc.add(sY);
  const tS=dyazi({boy:.8,renk:"#16213a",gen:16});sc.add(tS);
  // yan alan 1: İstanbul–Ankara
  const AX=-60,AL=5.4;const yolL=cizgi([V3(AX-AL/2,0,0),V3(AX+AL/2,0,0)],"#16213a",1);sc.add(yolL);
  [[-1,"İSTANBUL"],[1,"ANKARA"]].forEach(([s,t])=>{const n=new THREE.Mesh(new THREE.SphereGeometry(.16,14,10),bas("#16213a"));n.position.set(AX+s*AL/2,0,0);sc.add(n);const y=yazi(t,{boy:.45,renk:"#16213a"});y.position.set(AX+s*AL/2,-.75,0);sc.add(y)});
  const ao=olcu(V3(AX-AL/2,1.6,0),V3(AX+AL/2,1.6,0),"≈ 450 KM","#1580bd",{boy:.45,yer:V3(0,.45,0)});sc.add(ao);
  const ag=new THREE.Mesh(new THREE.SphereGeometry(.32,20,14),bas("#f0a020"));sc.add(ag);const agiz=cizgi([V3(0,0,0),V3(1,0,0)],"#e06a10",1);sc.add(agiz);
  const aS=dyazi({boy:.75,renk:"#e0452a",gen:9});aS.position.set(AX,-2.2,0);sc.add(aS);
  // yan alan 2: 42 × Dünya–Güneş
  const YX=60,NC=6,NR=7,DX=1.2,DY=.4;const gsI=new THREE.InstancedMesh(new THREE.SphereGeometry(.15,12,8),bas("#f0a020"),42),dnI=new THREE.InstancedMesh(new THREE.SphereGeometry(.09,12,8),bas("#1580bd"),42);
  const cubI=new THREE.InstancedMesh(new THREE.BoxGeometry(1,.025,.025),bas("#16213a"),42);const dum=new THREE.Object3D();
  for(let i=0;i<42;i++){const cx=YX+(i%NC-(NC-1)/2)*DX,cy=1.9-Math.floor(i/NC)*DY;dum.position.set(cx-.5,cy,0);dum.scale.set(1,1,1);dum.updateMatrix();gsI.setMatrixAt(i,dum.matrix);dum.position.set(cx+.5,cy,0);dum.updateMatrix();dnI.setMatrixAt(i,dum.matrix);dum.position.set(cx,cy,0);dum.scale.set(.8,1,1);dum.updateMatrix();cubI.setMatrixAt(i,dum.matrix)}
  sc.add(gsI,dnI,cubI);const yS=dyazi({boy:.75,renk:"#16213a",gen:8});yS.position.set(YX,3.55,0);sc.add(yS);
  const yA=yazi("GÜNEŞ — DÜNYA = 149,6 MİLYON KM",{boy:.32,renk:"#16213a"});yA.position.set(YX,2.75,0);sc.add(yA);
  // yan alan 3: dinozor
  const DZ=120;const zem=new THREE.Mesh(new THREE.BoxGeometry(11,.3,3),std("#d9cfa8",0,.8));zem.position.set(DZ,-.15,0);sc.add(zem);
  const dn=dinoM();dn.position.set(DZ-.4,0,0);sc.add(dn);
  [[-3.6,.6],[3.6,-.3],[4.4,.7],[-4.4,-.5]].forEach(([x,z])=>{const e=new THREE.Mesh(new THREE.ConeGeometry(.45,1.4,7),std("#2f7a3a",0,.7));e.position.set(DZ+x,.7,z);sc.add(e)});
  const dY=yazi("≈ 230 MİLYON YIL ÖNCE",{boy:.6,renk:"#16213a"});dY.position.set(DZ,5.4,0);sc.add(dY);
  const P={ust:{t:V3(0,0,0),d:40,w:PI/2,p:.82,ky:.14},yak:{t:V3(0,0,RS),d:13,w:PI/2+.75,p:.32,ky:.09},ank:{t:V3(AX,0,0),d:17,w:PI/2,p:.05,ky:.04},yil:{t:V3(YX,1.4,0),d:19,w:PI/2,p:0,ky:.07},din:{t:V3(DZ,2.4,0),d:19,w:PI/2-.12,p:.08,ky:.1}};
  const MP={soru:"ust",hiz:"yak",ankara:"ank",yil:"yil",tur:"ust",dinozor:"din",yas:"ust",son:"ust"};const GR={ust:"a",yak:"a"};
  const tq=cam(46);const poz=m=>{const k=MP[m]||"ust",A=P[k];orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k,gr:GR[k]||k}};
  const gunesAt=a=>{const p=V3(Math.cos(a)*RS,0,Math.sin(a)*RS);gn.position.copy(p);gs.position.copy(p);gY.position.set(p.x+1.05,p.y+.1,p.z);return p};
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;gal.rotation.y=-t*.012;
    // Güneş açısı ve iz
    let a=A0+t*.01,iz=0,ts="";
    if(mod==="tur"){const k=eio(sm(.12,.88,u));a=A0+k*2*PI;iz=k;ts="≈ "+Math.round(230*k)+" MİLYON YIL"}
    else if(mod==="yas"){const k=eio(sm(.1,.9,u));a=A0+k*20*2*PI;iz=k>.05?1:0;ts=Math.round(20*k)+" TUR"}
    else if(mod==="son"){a=A0+t*.06;iz=1;ts="≈ 230 MİLYON YIL"}
    else if(mod==="dinozor"){a=A0;iz=1}
    const p=gunesAt(a);mY.visible=mod!=="hiz";izl.ilerle(iz);izl.visible=iz>0;tS.set(ts);tS.visible=!!ts;tS.position.set(p.x,p.y+1.5,p.z);
    gs.scale.setScalar(1.6+Math.sin(t*4)*.12);
    // hız oku (teğet)
    const hv=mod==="hiz";ok.visible=sY.visible=hv;if(hv){const k=eo(sm(.1,.5,u));ok.position.copy(p);ok.rotation.set(0,-(a+PI/2),0);ok.boy(2.2*k);sY.set(Math.round(720000*k).toLocaleString("tr-TR")+" KM/SA");sY.position.set(p.x+.2,p.y-1.15,p.z)}
    // İstanbul–Ankara: gerçek zamanlı 2,25 sn
    const at=mod==="ankara"?cl((o.pt-o.pd*.18)/2.25):0;ao.ilerle(mod==="ankara"?sm(0,.15,u):1);
    const ax=AX-AL/2+AL*at;ag.position.set(ax,0,0);agiz.position.set(AX-AL/2,0,0);agiz.scale.x=Math.max(.001,AL*at);aS.set((2.25*at).toFixed(2).replace(".",",")+" SN");
    // 42 kat
    const yn=mod==="yil"?Math.round(42*eio(sm(.08,.8,u))):42;gsI.count=dnI.count=cubI.count=Math.max(1,yn);yS.set("× "+yn);
    // dinozor
    dn.rotation.y=Math.sin(t*.6)*.12;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.gr!==B.gr?1:eio(sm(0,.45,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- ELEKTRON: kablodaki elektron saniyede kaç mm gider (sürüklenme hızı) ---------- */
S.elektron=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const Y0=3.2,WL=3.6,WR=.85;
  // yarı saydam bakır tel
  const tel=new THREE.Mesh(new THREE.CylinderGeometry(WR,WR,WL*2,40,1,true),std("#c9772a",.3,.4,{transparent:true,opacity:.22,side:THREE.DoubleSide,depthWrite:false}));tel.rotation.z=PI/2;tel.position.y=Y0;sc.add(tel);
  [-1,1].forEach(s=>{const h=new THREE.Mesh(new THREE.TorusGeometry(WR,.05,8,40),std("#c9772a",.4,.4));h.rotation.y=PI/2;h.position.set(s*WL,Y0,0);sc.add(h)});
  // atomlar + serbest elektronlar
  const AT=[];for(let x=-WL+.3;x<=WL-.29;x+=.45)for(let y=-.5;y<=.51;y+=.5)for(let z=-.5;z<=.51;z+=.5){if(y*y+z*z<=.56)AT.push([x,y,z])}
  const NA=AT.length;const atI=new THREE.InstancedMesh(new THREE.SphereGeometry(.13,12,8),std("#c9772a",.3,.5),NA);const dum=new THREE.Object3D();
  AT.forEach(([x,y,z],i)=>{dum.position.set(x,Y0+y,z);dum.updateMatrix();atI.setMatrixAt(i,dum.matrix)});sc.add(atI);
  const elI=new THREE.InstancedMesh(new THREE.SphereGeometry(.075,10,8),bas("#1580bd"),NA);sc.add(elI);const EF=AT.map(()=>[rnd()*6.28,rnd()*6.28,rnd()*6.28,rnd()*.9]);
  const sec=new THREE.Mesh(new THREE.SphereGeometry(.12,14,10),bas("#f0a020"));sc.add(sec);const secH=spr("#ffd9a0",.7,.8);sc.add(secH);
  // anahtar (sol) + ampul (sağ) + bağlantı telleri
  const an=new THREE.Group();an.position.set(-WL-1.2,Y0-1.6,0);sc.add(an);const ab=new THREE.Mesh(new THREE.BoxGeometry(.9,.25,.6),std("#3a4152",.2,.5));an.add(ab);
  const kol=new THREE.Mesh(new THREE.BoxGeometry(.1,.7,.1),std("#e0452a",.2,.4));kol.geometry.translate(0,.35,0);kol.position.y=.12;an.add(kol);
  const am=ampul();am.scale.setScalar(2.2);am.position.set(WL+1.2,Y0-1.6,0);sc.add(am);const amH=spr("#ffe3a0",3,0);amH.position.set(WL+1.2,Y0-.68,0);sc.add(amH);
  sc.add(cizgi([V3(-WL,Y0,0),V3(-WL-1.2,Y0,0),V3(-WL-1.2,Y0-1.45,0)],"#c9772a",1));sc.add(cizgi([V3(WL,Y0,0),V3(WL+1.2,Y0,0),V3(WL+1.2,Y0-1.4,0)],"#c9772a",1));
  const etY=yazi("ELEKTRONLAR →",{boy:.42,renk:"#1580bd"});etY.position.set(0,Y0+1.35,0);sc.add(etY);
  const akY=yazi("20 A",{boy:.6,renk:"#e0452a"});akY.position.set(0,Y0-1.35,0);sc.add(akY);
  const d1Y=yazi("ATOM",{boy:.3,renk:"#de8400"}),d2Y=yazi("SERBEST ELEKTRON",{boy:.26,renk:"#1580bd"});sc.add(d1Y,d2Y);
  // itme dalgası
  const dal=spr("#6FE3FF",1.6,0);sc.add(dal);
  // mm cetveli (hesap)
  const cet=new THREE.Group();cet.position.set(0,Y0-1.25,1.0);sc.add(cet);const MM=.9;
  cet.add(cizgi([V3(-2.5*MM,0,0),V3(2.5*MM,0,0)],"#16213a",1));for(let i=0;i<=5;i++){cet.add(cizgi([V3((i-2.5)*MM,0,0),V3((i-2.5)*MM,.22,0)],"#16213a",1));const y=yazi(String(i),{boy:.28,renk:"#16213a"});y.position.set((i-2.5)*MM,-.3,0);cet.add(y)}
  const cmY=yazi("MM",{boy:.28,renk:"#16213a"});cmY.position.set(2.5*MM+.5,-.3,0);cet.add(cmY);const hS=dyazi({boy:.5,renk:"#de8400",gen:10});hS.position.set(0,-.85,0);cet.add(hS);
  // hortum (neden)
  const hY=Y0-2.3;const hk=new THREE.CatmullRomCurve3([V3(-WL-.6,hY,0),V3(-1,hY-.15,0),V3(1.5,hY+.1,0),V3(WL+.3,hY,0)]);
  const hor=new THREE.Mesh(new THREE.TubeGeometry(hk,60,.22,12),std("#13a35a",0,.5));sc.add(hor);const mus=new THREE.Mesh(new THREE.BoxGeometry(.5,.7,.5),std("#9aa3b5",.6,.4));mus.position.set(-WL-.8,hY,0);sc.add(mus);
  const su=[];for(let i=0;i<14;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.09,10,8),bas("#1f9ad6"));sc.add(s);su.push(s)}
  // yan alan 1: 1 metre
  const MX=40,ML=8;const mt=new THREE.Group();mt.position.set(MX,1.2,0);sc.add(mt);const mtb=new THREE.Mesh(new THREE.BoxGeometry(ML,.5,.08),std("#f2d48a",0,.6));mt.add(mtb);
  for(let i=0;i<=10;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.04,i%5?.18:.3,.02),bas("#16213a"));m.position.set(-ML/2+ML*i/10,.25-(i%5?.09:.15),.05);mt.add(m)}
  const m0=yazi("0",{boy:.3,renk:"#16213a"});m0.position.set(-ML/2,-.5,0);mt.add(m0);const m1=yazi("1 M",{boy:.3,renk:"#16213a"});m1.position.set(ML/2,-.5,0);mt.add(m1);
  const me=new THREE.Mesh(new THREE.SphereGeometry(.16,14,10),bas("#1580bd"));sc.add(me);const kd=kadranM("#e0452a");kd.scale.setScalar(1.3);kd.position.set(MX,4.4,0);sc.add(kd);const mS=dyazi({boy:.6,renk:"#16213a",gen:8});mS.position.set(MX,2.55,0);sc.add(mS);
  // yan alan 2: direk → ev (30 m)
  const EX=80;const dr=direkM(4.2);dr.scale.setScalar(.9);dr.position.set(EX-4.5,0,0);sc.add(dr);const ev=evM();ev.scale.setScalar(1.3);ev.position.set(EX+4.3,0,0);sc.add(ev);
  const kab=[];for(let i=0;i<=40;i++){const f=i/40;kab.push(V3(EX-4.5+f*8.2,lerp(3.35,1.9,f)-Math.sin(f*PI)*.5,0))}const kc=new THREE.CatmullRomCurve3(kab);sc.add(cizgi(kab,"#3a4152",1));
  const ee=new THREE.Mesh(new THREE.SphereGeometry(.16,14,10),bas("#1580bd"));sc.add(ee);const eo_=olcu(V3(EX-4.5,-.5,.5),V3(EX+3.7,-.5,.5),"30 M","#1580bd",{boy:.42,yer:V3(0,-.4,0)});sc.add(eo_);
  const eS=dyazi({boy:.7,renk:"#16213a",gen:10});eS.position.set(EX,4.7,0);sc.add(eS);
  const P={ana:{t:V3(0,Y0-.4,0),d:25,w:PI/2-.12,p:.12,ky:.06},yak:{t:V3(-.4,Y0-.2,0),d:9.5,w:PI/2-.3,p:.18,ky:.05},het:{t:V3(0,Y0-.7,0),d:11.5,w:PI/2-.1,p:.1,ky:.05},hor:{t:V3(0,Y0-1.1,0),d:25,w:PI/2-.12,p:.1,ky:.05},met:{t:V3(MX,2.6,0),d:19.5,w:PI/2,p:.05,ky:.05},ev:{t:V3(EX,2.2,0),d:25,w:PI/2-.12,p:.08,ky:.09}};
  const MP={soru:"ana",deniz:"yak",akim:"ana",hesap:"het",metre:"met",ev:"ev",neden:"hor",titre:"yak",son:"ana"};const GR={ana:"a",yak:"a",het:"a",hor:"a"};
  const tq=cam(46);const poz=m=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k,gr:GR[k]||k}};
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // anahtar ve ampul
    let acik=true,dalX=-99,itme=0;
    if(mod==="soru"){acik=u>.35}
    else if(mod==="neden"){const k=sm(.18,.3,u);acik=u>.18;dalX=lerp(-WL,WL,k);itme=u>.18&&u<.34?1:0}
    kol.rotation.z=acik?-.6:.6;am.cam.color=L(acik?"#ffd45a":"#c9ccd4");amH.material.opacity=acik?.9:0;
    dal.material.opacity=itme;dal.position.set(dalX,Y0,0);
    // elektronlar: termal titreşim + yavaş sürüklenme (titre: yerinde ileri-geri)
    const dr_=mod==="titre"?Math.sin(t*9)*.22:((t*.05)%.45);
    AT.forEach(([x,y,z],i)=>{const f=EF[i];let ex=x+.22+dr_+Math.sin(t*7+f[0])*.05,ey=y+Math.sin(t*6.3+f[1])*.05,ez=z+.18+Math.sin(t*5.7+f[2])*.05;
      if(itme){const d=Math.abs(x-dalX);ex+=Math.max(0,.15-d*.2)}if(ex>WL-.05)ex-=WL*2-.1;dum.position.set(ex,Y0+ey,ez);dum.updateMatrix();elI.setMatrixAt(i,dum.matrix)});elI.instanceMatrix.needsUpdate=true;
    etY.visible=mod==="akim"||mod==="son";akY.visible=mod==="akim";
    const dv=mod==="deniz";d1Y.visible=d2Y.visible=dv;if(dv){const[x,y,z]=AT[Math.floor(NA/2)];d1Y.position.set(x-1.1,Y0+1.2,.4);d2Y.position.set(x+.9,Y0+1.2,.4)}
    // hesap: seçili elektron cetvelde gerçek hızla
    const hv=mod==="hesap";cet.visible=hv;sec.visible=secH.visible=hv||dv;
    if(hv){const s=Math.max(0,o.pt-o.pd*.15);const x=-2.5*MM+Math.min(5,s*.45)*MM;sec.position.set(x,Y0-1.25+.45,1.0);hS.set("")}
    else if(dv){const[x,y,z]=AT[Math.floor(NA/2)];sec.position.set(x+.22+dr_,Y0+y,z+.18)}
    secH.position.copy(sec.position);
    // hortum
    hor.visible=mus.visible=mod==="neden";const hn=mod==="neden"&&acik;su.forEach((s,i)=>{const f=((t*1.6+i/14)%1);s.visible=hn;s.position.set(WL+.45+f*1.2,hY-f*f*1.6,0)});
    // 1 metre
    const mk=mod==="metre"?eio(sm(.1,.85,u)):1;me.position.set(MX-ML/2+ML*mk,1.2+.5,.1);kd.ibre(mk*37/60*2*PI);mS.set(Math.round(37*mk)+" DK");
    // 30 metre
    const ek=mod==="ev"?eio(sm(.1,.85,u)):1;ee.position.copy(kc.getPoint(ek));eS.set(Math.round(18*ek)+" SAAT");eo_.ilerle(mod==="ev"?sm(0,.2,u):1);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.gr!==B.gr?1:eio(sm(0,.45,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= EN SICAK: Merkür mü Venüs mü? (NASA: 430 / −180 / 464 °C) ================= */
S.ensicak=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  const dl=new THREE.DirectionalLight(L("#ffffff"),1.7);dl.position.set(-10,2,3);sc.add(dl);const amb=new THREE.AmbientLight(L("#40506a"),.55);sc.add(amb);
  const MT=ayTex(),VT=venusTex();
  // yol görünümü (x: Güneş solda)
  const GX=-4.3,DK=.062;const gn=gunes(1.15);gn.position.set(GX,0,0);sc.add(gn);
  const mY=new THREE.Mesh(new THREE.SphereGeometry(.42,48,32),new THREE.MeshStandardMaterial({map:MT,roughness:.95}));mY.position.set(GX+57*DK,0,0);sc.add(mY);
  const vY=new THREE.Mesh(new THREE.SphereGeometry(.72,64,48),new THREE.MeshStandardMaterial({map:VT,roughness:.95}));vY.position.set(GX+108*DK,0,0);sc.add(vY);
  const o1=olcu(V3(GX,-1.25,0),V3(GX+57*DK,-1.25,0),"57 MİLYON KM","#1580bd",{boy:.34,yer:V3(.5,-.32,0)}),o2=olcu(V3(GX,-2.15,0),V3(GX+108*DK,-2.15,0),"108 MİLYON KM","#de8400",{boy:.34,yer:V3(1.4,-.32,0)});sc.add(o1,o2);
  const n1=yazi("MERKÜR",{boy:.32,renk:"#16213a"}),n2=yazi("VENÜS",{boy:.32,renk:"#16213a"});n1.position.set(GX+57*DK,.85,0);n2.position.set(GX+108*DK,1.15,0);sc.add(n1,n2);
  const q1=yazi("?",{boy:.8,renk:"#e0452a"}),q2=yazi("?",{boy:.8,renk:"#e0452a"});q1.position.set(GX+57*DK,1.6,0);q2.position.set(GX+108*DK,1.9,0);sc.add(q1,q2);
  // kıyas görünümü (x=40)
  const KX=40;const mK=new THREE.Mesh(new THREE.SphereGeometry(1.05,64,48),new THREE.MeshStandardMaterial({map:MT,roughness:.95}));mK.position.set(KX-1.75,0,0);sc.add(mK);
  const vK=new THREE.Mesh(new THREE.SphereGeometry(1.3,64,48),new THREE.MeshStandardMaterial({map:VT,roughness:.95}));vK.position.set(KX+1.75,0,0);sc.add(vK);
  const buz=new THREE.Mesh(new THREE.SphereGeometry(1.08,48,32),new THREE.MeshBasicMaterial({color:L("#6fb8e8"),transparent:true,opacity:0,depthWrite:false}));buz.userData.kabuk=1;mK.add(buz);
  const kor=new THREE.Mesh(new THREE.SphereGeometry(1.1,48,32),new THREE.MeshBasicMaterial({color:L("#ff6a3a"),transparent:true,opacity:0,depthWrite:false}));kor.userData.kabuk=1;mK.add(kor);
  const vh=new THREE.Mesh(new THREE.SphereGeometry(1.5,48,32),new THREE.MeshBasicMaterial({color:L("#f0a020"),transparent:true,opacity:0,depthWrite:false}));vh.userData.kabuk=1;vK.add(vh);
  const kd1=yazi("MERKÜR",{boy:.36,renk:"#16213a"}),kd2=yazi("VENÜS",{boy:.36,renk:"#16213a"});kd1.position.set(KX-1.75,-1.55,0);kd2.position.set(KX+1.75,-1.8,0);sc.add(kd1,kd2);
  const t1=dyazi({boy:.55,renk:"#e0452a",gen:8}),t2=dyazi({boy:.55,renk:"#e0452a",gen:8});t1.position.set(KX-1.75,1.6,0);t2.position.set(KX+1.75,1.85,0);sc.add(t1,t2);
  const ay1=yazi("☀ GÜNDÜZ",{boy:.3,renk:"#de8400"}),ay2=yazi("☾ GECE",{boy:.3,renk:"#1580bd"});ay1.position.set(KX-1.75,2.25,0);ay2.position.set(KX-1.75,2.25,0);sc.add(ay1,ay2);
  const fk=yazi("+34 °C",{boy:.5,renk:"#e0452a"});fk.position.set(KX+1.75,2.5,0);sc.add(fk);const ek=yazi("EN SICAK",{boy:.42,renk:"#e0452a"});ek.position.set(KX+1.75,2.5,0);sc.add(ek);
  const kl=new THREE.DirectionalLight(L("#ffffff"),0);sc.add(kl,kl.target);kl.target.position.set(KX-1.75,0,0);
  // yakın Venüs: kalın atmosfer + sera (x=80)
  const VX=80,VR=1.6,AR=2.35;const vB=new THREE.Mesh(new THREE.SphereGeometry(VR,64,48),new THREE.MeshStandardMaterial({map:VT,roughness:.95}));vB.position.set(VX,0,0);sc.add(vB);
  const atm=new THREE.Mesh(new THREE.SphereGeometry(AR,64,48),new THREE.MeshBasicMaterial({color:L("#f0c070"),transparent:true,opacity:.28,depthWrite:false}));atm.userData.kabuk=1;atm.position.set(VX,0,0);sc.add(atm);
  const atmK=new THREE.Mesh(new THREE.TorusGeometry(AR,.025,8,120),bas("#de8400"));atmK.position.set(VX,0,0);sc.add(atmK);
  const gS=gunes(.7);gS.position.set(VX-3.9,3.6,0);sc.add(gS);
  const co=[];for(let i=0;i<9;i++){const a=i/9*2*PI+.3;const y=yazi("CO2",{boy:.28,renk:"#16213a"});const r=(VR+AR)/2;y.position.set(VX+Math.cos(a)*r,Math.sin(a)*r,.3);sc.add(y);co.push(y)}
  const NR=6,isn=[],isi=[];for(let i=0;i<NR;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.15,12,8),bas("#f0a020"));sc.add(s);isn.push(s);const h=new THREE.Mesh(new THREE.SphereGeometry(.1,12,8),bas("#e0452a"));sc.add(h);isi.push(h)}
  const isL=[];for(let i=0;i<NR;i++){const l=cizgi(Array.from({length:30},()=>V3(0,0,0)),"#e0452a",.9);sc.add(l);isL.push(l)}
  const giY=yazi("IŞIK GİRER ✓",{boy:.3,renk:"#de8400"}),kaY=yazi("ISI KAÇAMAZ ✗",{boy:.3,renk:"#e0452a"});giY.position.set(VX-2.3,2.85,0);kaY.position.set(VX+2.3,2.85,0);sc.add(giY,kaY);
  const P={yol:{t:V3(-.6,0,0),d:18,w:PI/2,p:.06,ky:.1},kiy:{t:V3(KX,.2,0),d:16.5,w:PI/2,p:.08,ky:.1},yak:{t:V3(VX,.3,0),d:19.5,w:PI/2,p:.06,ky:.1}};
  const MP={soru:"yol",mesafe:"yol",gunduz:"kiy",gece:"kiy",venus:"kiy",hava:"yak",sera:"yak",fark:"kiy",son:"kiy"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"yol",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const der=v=>Math.round(v)+" °C";
  return{sc,c,bl:[.8,.5,.8],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    gn.ayar(t,1);gS.ayar(t,1);mY.rotation.y=t*.2;vY.rotation.y=-t*.05;vB.rotation.y=-t*.04;
    q1.visible=q2.visible=mod==="soru";q1.material.opacity=q2.material.opacity=.6+.4*Math.sin(t*4);
    o1.ilerle(mod==="mesafe"?sm(.05,.4,u):(mod==="soru"?0:1));o2.ilerle(mod==="mesafe"?sm(.35,.75,u):(mod==="soru"?0:1));
    // kıyas
    let T1=430,T2=464,gece=0,kk=0;
    if(mod==="gunduz"){T1=430*eo(sm(.1,.55,u));kk=sm(.1,.5,u)}
    else if(mod==="gece"){gece=eio(sm(.05,.45,u));T1=lerp(430,-180,eo(sm(.1,.7,u)));kk=1-gece}
    else{kk=1}
    if(mod==="venus"){T2=464*eo(sm(.1,.6,u))}
    t1.set(der(T1));t2.set(der(T2));t1.material.color=L(T1<0?"#1580bd":"#ffffff");
    const v2=mod==="venus"||mod==="fark"||mod==="son";t2.visible=v2;vh.material.opacity=v2?.22+.08*Math.sin(t*3):0;
    kor.material.opacity=mod==="gece"?0:(mod==="gunduz"?.25*kk:.12);buz.material.opacity=gece*.45;
    ay1.visible=mod==="gunduz";ay2.visible=mod==="gece";
    dl.intensity=lerp(1.7,.12,gece);kl.intensity=0;mK.rotation.y=t*.06+gece*PI;vK.rotation.y=-t*.03;
    fk.visible=mod==="fark"&&u>.35;fk.material.opacity=sm(.35,.5,u);ek.visible=mod==="son";
    const vs=mod==="son"?1+.08*eob(sm(.05,.3,u)):1;vK.scale.setScalar(vs);
    // sera
    const yv=MP[mod]==="yak";const sr=mod==="sera";co.forEach((y,i)=>{y.visible=mod==="hava";y.material.opacity=sm(.1+i*.06,.25+i*.06,u)});
    giY.visible=sr&&u>.12;kaY.visible=sr&&u>.4;atm.material.opacity=mod==="hava"?.2+.12*sm(.1,.5,u):.3;
    for(let i=0;i<NR;i++){const a=PI*.62+(i-(NR-1)/2)*.17;const nx=Math.cos(a),ny=Math.sin(a);const ph=((t*.45+i/NR)%1);
      // ışık: dışarıdan yüzeye
      const rI=lerp(5.2,VR,cl(ph*2));isn[i].visible=yv;isn[i].position.set(VX+nx*rI,ny*rI,.2);isn[i].scale.setScalar(ph<.5?1:.001);
      // ısı: yüzeyden kabuğa, oradan geri (sera)
      const b=(ph-.5)*2;const a2=a-.9-(i*.12);const mx=Math.cos(a2),my=Math.sin(a2);let rH=VR;if(b>0){rH=b<.5?lerp(VR,AR-.05,b*2):lerp(AR-.05,VR,(b-.5)*2)}
      isi[i].visible=yv&&b>0&&(sr||mod==="hava");isi[i].position.set(VX+mx*rH,my*rH,.2);
      const l=isL[i];l.visible=sr&&b>0;if(l.visible){const ps=[];for(let q=0;q<30;q++){const v=q/29;const r=lerp(VR,AR,v);const w=Math.sin(v*14-t*6)*.06;ps.push(V3(VX+mx*r-my*w,my*r+mx*w,.15))}l.geometry.setFromPoints(ps);l.material.opacity=.35}}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.k!==B.k?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= ISI POMPASI: 1 kWh elektrik → ≈ 3 kWh ısı (DOE) ================= */
function kupM(h,s=.42){const m=new THREE.Mesh(new THREE.BoxGeometry(s,s,s),std(h,0,.5));return m}
function disUniteM(){const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.BoxGeometry(1.3,1.0,.5),std("#eef1f6",.2,.45));gv.position.y=.62;g.add(gv);
  const iz=new THREE.Mesh(new THREE.TorusGeometry(.36,.035,8,40),std("#3a4152",.3,.5));iz.position.set(-.2,.62,.26);g.add(iz);
  const fan=new THREE.Group();fan.position.set(-.2,.62,.27);for(let i=0;i<3;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(.1,.6,.02),std("#5d6679",.3,.5));b.rotation.z=i/3*2*PI;b.geometry.translate(0,.15,0);fan.add(b)}g.add(fan);
  const kp=new THREE.Mesh(new THREE.CylinderGeometry(.13,.13,.42,16),std("#1b2233",.4,.5));kp.position.set(.4,.52,.1);g.add(kp);
  [-1,1].forEach(s=>{const a=new THREE.Mesh(new THREE.BoxGeometry(.08,.12,.4),std("#3a4152"));a.position.set(s*.5,.06,0);g.add(a)});g.fan=fan;g.kp=kp;return g}
S.isipompa=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const UX=-2.1,HX=1.7;const un=disUniteM();un.position.set(UX,0,0);sc.add(un);
  const ev=evM();ev.scale.setScalar(1.55);ev.position.set(HX,0,0);sc.add(ev);
  // iç ünite (evin önünde, duvarda)
  const ic=new THREE.Mesh(new THREE.BoxGeometry(.9,.26,.2),std("#f7f8fa",.1,.4));ic.position.set(HX,1.35,1.12);sc.add(ic);
  // borular
  const b1=[V3(UX+.65,.45,0),V3(UX+1.4,.45,0),V3(UX+1.4,.45,1.15),V3(HX-.45,1.35,1.15)],b2=[V3(UX+.65,.3,0),V3(UX+1.55,.3,0),V3(UX+1.55,.3,1.05),V3(HX-.45,1.22,1.05)];
  const p1=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(b1,false,"catmullrom",.1),60,.045,8),bas("#e0452a"));p1.userData.kabuk=1;sc.add(p1);
  const p2=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(b2,false,"catmullrom",.1),60,.045,8),bas("#1580bd"));p2.userData.kabuk=1;sc.add(p2);const c1=new THREE.CatmullRomCurve3(b1,false,"catmullrom",.1);
  const sic=[];for(let i=0;i<8;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.07,10,8),bas("#f0a020"));sc.add(s);sic.push(s)}
  // dış hava ısı parçacıkları (soldan üniteye akar)
  const NH=26,hv=[];for(let i=0;i<NH;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.06,8,6),bas("#e06a10"));sc.add(s);hv.push([s,rnd(),rnd()*1.6-.2,rnd()*1.2-.6])}
  // ev içi ısı dalgaları
  const dal=[];for(let i=0;i<4;i++){const l=cizgi(Array.from({length:20},()=>V3(0,0,0)),"#e0452a",.8);sc.add(l);dal.push(l)}
  // kar
  const NK=220,kar=pts(NK,.24,false);sc.add(kar);const KP=kar.geometry.attributes.position.array,KC=kar.geometry.attributes.color.array;const kd=[];for(let i=0;i<NK;i++)kd.push([rnd()*10-5,rnd(),rnd()*3-1.2]);
  const tS=dyazi({boy:.5,renk:"#1580bd",gen:8});tS.position.set(UX,1.75,0);sc.add(tS);
  // elektrik kablosu + akım
  const kab=[V3(UX+.5,.9,-.1),V3(UX+.9,2.4,-.6),V3(UX+1.6,2.55,-.6)];const kc=new THREE.CatmullRomCurve3(kab);const kM=new THREE.Mesh(new THREE.TubeGeometry(kc,30,.03,6),bas("#3a4152"));kM.userData.kabuk=1;sc.add(kM);
  const ele=[];for(let i=0;i<5;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.07,10,8),bas("#f0c020"));sc.add(s);ele.push(s)}
  const kpY=yazi("KOMPRESÖR + FAN ⚡",{boy:.3,renk:"#de8400"});kpY.position.set(UX,1.65,.3);sc.add(kpY);
  const disY=yazi("DIŞ HAVA",{boy:.32,renk:"#1580bd"});disY.position.set(UX-.2,-.35,.4);sc.add(disY);const evY=yazi("EV",{boy:.32,renk:"#16213a"});evY.position.set(HX,-.35,1.2);sc.add(evY);
  // kWh küpleri (denklem)
  const KY=2.95,ke=kupM("#f0c020"),kb1=kupM("#1f9ad6"),kb2=kupM("#1f9ad6");const ko=[0,1,2].map(()=>kupM("#e0452a"));[ke,kb1,kb2,...ko].forEach(m=>sc.add(m));
  const art=yazi("+",{boy:.5,renk:"#16213a"}),esit=yazi("→",{boy:.5,renk:"#16213a"});sc.add(art,esit);
  const kE=yazi("ELEKTRİK",{boy:.2,renk:"#de8400"}),kH=yazi("DIŞ HAVA",{boy:.2,renk:"#1580bd"}),kI=yazi("ISI",{boy:.2,renk:"#e0452a"});sc.add(kE,kH,kI);
  // yan alan 1: dirençli ısıtıcı (x=-30)
  const IX=-30;const isi=new THREE.Group();isi.position.set(IX,0,0);sc.add(isi);const ig=new THREE.Mesh(new THREE.BoxGeometry(1.8,1.1,.35),std("#eef1f6",.2,.45));ig.position.y=.75;isi.add(ig);
  const tel=[];for(let i=0;i<6;i++){const f=new THREE.Mesh(new THREE.BoxGeometry(.08,.8,.06),std("#5d6679",.3,.5));f.position.set(-.65+i*.26,.75,.2);isi.add(f);tel.push(f)}
  const ie=kupM("#f0c020",.55),io=kupM("#e0452a",.55);sc.add(ie,io);const iA=yazi("→",{boy:.55,renk:"#16213a"});iA.position.set(IX,2.35,0);sc.add(iA);
  const iD=[];for(let i=0;i<4;i++){const l=cizgi(Array.from({length:18},()=>V3(0,0,0)),"#e0452a",.8);sc.add(l);iD.push(l)}
  // yan alan 2: buzdolabı (x=30)
  const BX=30;const bz=new THREE.Group();bz.position.set(BX,0,0);bz.rotation.y=-.6;sc.add(bz);const bg=new THREE.Mesh(new THREE.BoxGeometry(1.2,2.6,1.0),std("#eef1f6",.2,.45));bg.position.y=1.32;bz.add(bg);
  const bk=new THREE.Mesh(new THREE.BoxGeometry(1.16,1.6,.06),std("#f7f8fa",.2,.4));bk.position.set(0,1.75,.53);bz.add(bk);const bt=new THREE.Mesh(new THREE.BoxGeometry(.06,.6,.06),std("#9aa3b5",.7,.3));bt.position.set(-.45,1.75,.6);bz.add(bt);
  const bkar=new THREE.Mesh(new THREE.BoxGeometry(.8,.9,.05),new THREE.MeshBasicMaterial({color:L("#9fd3f2"),transparent:true,opacity:.6}));bkar.position.set(0,1.75,.57);bkar.userData.kabuk=1;bz.add(bkar);
  const bD=[];for(let i=0;i<4;i++){const l=cizgi(Array.from({length:18},()=>V3(0,0,0)),"#e0452a",.8);sc.add(l);bD.push(l)}const bY1=yazi("İÇ: SOĞUK ❄",{boy:.3,renk:"#1580bd"}),bY2=yazi("ARKA: ILIK ♨",{boy:.3,renk:"#e0452a"});bY1.position.set(BX-.9,3.05,0);bY2.position.set(BX+1.4,3.05,0);sc.add(bY1,bY2);
  // yan alan 3: tasarruf (x=60)
  const TX=60;const tA=[0,1,2,3].map(i=>{const m=kupM("#f0c020",.52);m.position.set(TX-1.3,.28+i*.56,0);sc.add(m);return m});const tB=kupM("#f0c020",.52);tB.position.set(TX+1.3,.28,0);sc.add(tB);
  const tY1=yazi("ISITICI",{boy:.3,renk:"#16213a"}),tY2=yazi("ISI POMPASI",{boy:.3,renk:"#13a35a"});tY1.position.set(TX-1.3,-.3,.4);tY2.position.set(TX+1.3,-.3,.4);sc.add(tY1,tY2);
  const tY3=yazi("AYNI ISI 🔥",{boy:.34,renk:"#e0452a"});tY3.position.set(TX,2.85,0);sc.add(tY3);const tX=[0,1,2].map(i=>{const y=yazi("✗",{boy:.5,renk:"#e0452a"});y.position.set(TX-1.3,.28+(i+1)*.56,.4);sc.add(y);return y});
  const P={ana:{t:V3(.05,1.5,0),d:15,w:PI/2-.07,p:.12,ky:.1},yak:{t:V3(UX+.3,1.1,0),d:8.5,w:PI/2-.3,p:.12,ky:.08},isi:{t:V3(IX,1.4,0),d:9.5,w:PI/2,p:.1,ky:.1},bz:{t:V3(BX+.2,1.6,0),d:10.5,w:PI/2,p:.08,ky:.08},tas:{t:V3(TX,1.6,0),d:12,w:PI/2,p:.08,ky:.08}};
  const MP={soru:"ana",isitici:"isi",buzdolabi:"bz",tasir:"ana",elektrik:"yak",kat:"ana",tasarruf:"tas",soguk:"ana",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const dalga=(L_,x0,y0,z,t,j,h,op)=>{const ps=[];for(let q=0;q<L_.geometry.attributes.position.count;q++){const v=q/(L_.geometry.attributes.position.count-1);ps.push(V3(x0+Math.sin(v*8-t*3+j)*.07,y0+v*h,z))}L_.geometry.setFromPoints(ps);L_.material.opacity=op};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const calis=mod!=="isitici";const hz=mod==="soguk"?.55:1;un.fan.rotation.z=-t*9*hz;un.kp.position.x=.4+(calis?Math.sin(t*70)*.006:0);
    // ısı akışı
    const akis=mod==="soru"||mod==="tasir"||mod==="kat"||mod==="soguk"||mod==="son"||mod==="elektrik";
    sic.forEach((s,i)=>{s.visible=akis;s.position.copy(c1.getPoint(((t*.35*hz+i/8)%1)))});
    hv.forEach(([s,f,y,z],i)=>{const ph=(f+t*.25*hz)%1;s.visible=akis;s.position.set(lerp(UX-3.2,UX-.55,ph),lerp(y,.62,ph*ph),lerp(z,0,ph));s.scale.setScalar(mod==="tasir"?1.3:1)});
    dal.forEach((l,j)=>{l.visible=akis;if(akis)dalga(l,HX-.3+j*.2,1.15,1.25,t,j,-.0-.6,.6)});
    // kar + sıcaklık
    const kz=mod==="soguk"?sm(.05,.3,u):0;for(let i=0;i<NK;i++){const[x,f,z]=kd[i];const y=4.2-((f+t*.1)%1)*4.2;KP.set([x,y,z],i*3);KC.set([.08,.35,.75],i*3)}kar.geometry.attributes.position.needsUpdate=kar.geometry.attributes.color.needsUpdate=true;kar.visible=kz>.02;kar.material.transparent=true;kar.material.opacity=kz;
    tS.visible=mod==="soguk";tS.set(Math.round(lerp(10,-15,eo(sm(.1,.6,u))))+" °C");
    // elektrik
    const ev_=mod==="elektrik";kpY.visible=ev_;ele.forEach((s,i)=>{s.visible=ev_||mod==="kat";s.position.copy(kc.getPoint(1-((t*.5+i/5)%1)))});
    disY.visible=evY.visible=mod==="tasir"||mod==="soru";
    // küpler
    const kv=mod==="kat"||mod==="son";[ke,kb1,kb2,...ko,art,esit,kE,kH,kI].forEach(m=>m.visible=kv);
    if(kv){const g=x=>mod==="son"?1:x;const s1=eob(g(sm(.05,.2,u))),s2=eob(g(sm(.25,.4,u))),s3=eob(g(sm(.45,.6,u))),s4=eob(g(sm(.62,.75,u))),s5=eob(g(sm(.75,.88,u)));
      const X0=-2.4;ke.position.set(X0,KY,0);ke.scale.setScalar(s1+.001);art.position.set(X0+.6,KY,0);art.visible=s2>.1;kb1.position.set(X0+1.2,KY,0);kb2.position.set(X0+1.7,KY,0);kb1.scale.setScalar(s2+.001);kb2.scale.setScalar(s2+.001);
      esit.position.set(X0+2.4,KY,0);esit.visible=s3>.1;[s3,s4,s5].forEach((s,i)=>{ko[i].position.set(X0+3.1+i*.5,KY,0);ko[i].scale.setScalar(s+.001)});
      kE.position.set(X0,KY+.45,0);kH.position.set(X0+1.45,KY+.45,0);kI.position.set(X0+3.6,KY+.45,0);kH.visible=s2>.1;kI.visible=s3>.1}
    // ısıtıcı
    const iv=mod==="isitici";const kz2=iv?sm(.25,.5,u):0;tel.forEach(f=>f.material.color=L("#5d6679").lerp(L("#e0452a"),kz2));
    ie.position.set(IX-.9,2.35,0);ie.scale.setScalar(iv?eob(sm(.05,.25,u))+.001:1);io.position.set(IX+.9,2.35,0);io.scale.setScalar(iv?eob(sm(.4,.6,u))+.001:1);
    iD.forEach((l,j)=>{l.visible=kz2>.05;if(l.visible)dalga(l,IX-.6+j*.4,1.4,.2,t,j,.7,kz2*.8)});
    // buzdolabı
    const bv=mod==="buzdolabi";bD.forEach((l,j)=>{l.visible=bv;if(bv)dalga(l,BX+.55+j*.2,1.0,-.9,t,j,1.8,.7)});bY1.visible=bv&&u>.2;bY2.visible=bv&&u>.45;
    // tasarruf
    const tv=mod==="tasarruf";tX.forEach((y,i)=>{y.visible=tv&&u>.45+i*.08;y.material.opacity=sm(.45+i*.08,.55+i*.08,u)});tA.forEach((m,i)=>m.scale.setScalar(tv?eob(sm(.05+i*.06,.18+i*.06,u))+.001:1));tB.scale.setScalar(tv?eob(sm(.35,.45,u))+.001:1);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.p.distanceTo(B.p)>12?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ================= İÇERİK: günde 200 milyar Shorts izlenmesi · kişi başı ≈ 24 · 50 milyon üretici · %4 profesyonel · WEF 170/92 milyon ================= */
function shortsTex(){const c=document.createElement("canvas");c.width=256;c.height=512;const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;
  t.ciz=(ust,alt,k)=>{const x=c.getContext("2d");const g=x.createLinearGradient(0,0,0,512);g.addColorStop(0,"#2b3956");g.addColorStop(1,"#0d1322");x.fillStyle=g;x.fillRect(0,0,256,512);
    x.fillStyle="#de8400";x.beginPath();x.arc(128,200,56,0,7);x.fill();x.fillStyle="#ffffff";x.beginPath();x.moveTo(110,170);x.lineTo(110,230);x.lineTo(162,200);x.closePath();x.fill();
    x.fillStyle="rgba(255,255,255,.5)";x.fillRect(18,430,150,12);x.fillRect(18,452,100,10);
    x.fillStyle="rgba(255,255,255,.25)";x.fillRect(16,484,224,6);x.fillStyle="#de8400";x.fillRect(16,484,224*cl(k||0),6);
    x.fillStyle="#ffffff";x.textAlign="center";x.font='700 33px "Space Mono"';x.fillText(ust||"",128,318);x.font='700 24px "Space Mono"';x.fillText(alt||"",128,356);t.needsUpdate=true};
  t.ciz("","",0);return t}
S.icerik=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const BX=7.5,KX=17,YX=-16,DX=-7;
  // ana telefon
  const st=shortsTex();const tf=telefon({tex:st});tf.scale.setScalar(2);tf.position.set(0,3.7,0);sc.add(tf);let stK="";
  const iz=[];for(let i=0;i<46;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.07,10,8),bas(i%3?"#de8400":"#e0452a"));s.userData.kabuk=1;s.userData.a=rnd()*2*PI;s.userData.f=rnd();sc.add(s);iz.push(s)}
  // Dünya
  const e=dunya(1.4);e.position.set(DX,3.4,0);sc.add(e);const eY=dyazi({boy:.42,renk:"#1580bd",gen:16});eY.position.set(DX,5.15,0);
  const nk=[];for(let i=0;i<30;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.05,8,6),bas("#de8400"));s.userData.kabuk=1;s.userData.a=rnd()*2*PI;s.userData.b=(rnd()-.5)*2.4;sc.add(s);nk.push(s)}
  // 24 saatlik kadran + 24 telefon
  const kd=kadranM("#de8400");kd.scale.setScalar(.72);kd.position.set(BX,3.1,0);sc.add(kd);
  const mt=[];for(let i=0;i<24;i++){const x=shortsTex();x.ciz("","",1);const p=telefon({tex:x});p.scale.setScalar(.3);const a=PI/2-i/24*2*PI;p.position.set(BX+Math.cos(a)*1.45,3.1+Math.sin(a)*1.45,0);sc.add(p);mt.push(p)}
  const bY=dyazi({boy:.36,renk:"#1580bd",gen:14});bY.position.set(BX,4.85,0);
  // 50 üretici (1 figür = 1 milyon)
  const kis=[];for(let i=0;i<50;i++){const k=kisiM({giy:"#1580bd"});const cI=i%10,r=Math.floor(i/10);k.position.set(KX+(cI-4.5)*.44,0,-r*.5);k.scale.setScalar(.5);k.rotation.y=(rnd()-.5)*.3;sc.add(k);kis.push(k)}
  const kY=dyazi({boy:.34,renk:"#1580bd",gen:18});kY.position.set(KX,3.05,-1);
  const ks=new THREE.Mesh(new THREE.SphereGeometry(.05,8,6),bas("#de8400"));const ak=[];for(let i=0;i<60;i++){const s=ks.clone();s.material=bas("#de8400");s.userData.kabuk=1;s.userData.j=i%50;s.userData.f=rnd();sc.add(s);ak.push(s)}
  const kt=telefon({tex:(()=>{const x=shortsTex();x.ciz("","",1);return x})()});kt.scale.setScalar(.6);kt.position.set(KX,1.75,-1);sc.add(kt);
  const pY=dyazi({boy:.3,renk:"#13a35a",gen:8});sc.add(pY);
  // WEF sütunları
  const tb=new THREE.Mesh(new THREE.BoxGeometry(3.4,.18,1),std("#c9ced8",0,.7));tb.position.set(YX,1.3,0);sc.add(tb);
  const cA=new THREE.Mesh(new THREE.BoxGeometry(.95,1,.6),std("#19c46c",0,.5)),cB=new THREE.Mesh(new THREE.BoxGeometry(.95,1,.6),std("#9aa3b5",0,.6));sc.add(cA,cB);
  const aY=dyazi({boy:.36,renk:"#13a35a",gen:8}),bY2=dyazi({boy:.36,renk:"#5d6679",gen:8});sc.add(aY,bY2);
  const aE=yazi("YENİ",{boy:.26,renk:"#13a35a"}),bE=yazi("KAYBOLAN",{boy:.26,renk:"#5d6679"});aE.position.set(YX-.85,1.0,.4);bE.position.set(YX+.85,1.0,.4);sc.add(aE,bE);
  const nY=dyazi({boy:.4,renk:"#1580bd",gen:16});nY.position.set(YX,5.3,0);
  const P={ana:{t:V3(0,2.17,0),d:13.5,w:PI/2,p:.04},dun:{t:V3(DX,1.81,0),d:14,w:PI/2,p:.04},bol:{t:V3(BX,1.35,0),d:15.5,w:PI/2,p:.04},kal:{t:V3(KX,-.9,-1),d:12.5,w:PI/2,p:.3},yen:{t:V3(YX,1.06,0),d:14,w:PI/2,p:.04}};
  const MP={soru:"ana",izlenme:"ana",nufus:"dun",bol:"bol",uretici:"kal",dagit:"kal",yuzde:"kal",yeni:"yen",son:"ana"};
  const tq=cam(46);const poz=m=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w,A.p);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // telefon ekranı
    let su="?",sa="İZLENME / GÜN",sk=(t*.22)%1;
    if(mod==="izlenme"){const k=eo(sm(.15,.75,u));su=Math.round(200*k)+" MİLYAR";sa="İZLENME / GÜN"}else if(mod!=="soru"){su="200 MİLYAR";sa="İZLENME / GÜN"}
    st.ciz(su,sa,sk);tf.rotation.y=Math.sin(t*.5)*.08;
    const iv=mod==="izlenme"||mod==="son";iz.forEach(s=>{s.visible=iv;const q=(t*.35+s.userData.f)%1;const a=s.userData.a;const r=1.9+q*1.5;s.position.set(Math.cos(a)*r,3.7+Math.sin(a)*r*.9,-.2);s.scale.setScalar(1.2*(1-q)+.2)});
    // Dünya
    e.ayar(t);const nv=mod==="nufus";eY.set(nv?(Math.min(8.2,8.2*eo(sm(.1,.7,u)))).toLocaleString("tr-TR",{minimumFractionDigits:1,maximumFractionDigits:1})+" MİLYAR İNSAN":"8,2 MİLYAR İNSAN");
    nk.forEach(s=>{const a=s.userData.a+t*.25;s.position.set(DX+Math.cos(a)*1.9,3.4+s.userData.b*.8,Math.sin(a)*1.9);s.visible=nv&&u>.3});
    // kadran
    const bk=mod==="bol"?eio(sm(.08,.85,u))*24:24;kd.ibre(bk/24*2*PI);mt.forEach((p,i)=>{const on=bk>i+.02;p.ekranMesh.material.color=L(on?"#ffffff":"#3a4152");p.scale.setScalar(.3*(on?1+.25*Math.max(0,1-(bk-i)*1.5):.85))});
    bY.set(Math.min(24,Math.floor(bk+.02))+" SAAT · "+Math.min(24,Math.floor(bk+.02))+" SHORTS");
    // üreticiler
    const kv=MP[mod]==="kal";const pk=mod==="uretici"?eo(sm(.1,.85,u))*50:50;const yz=mod==="yuzde"?sm(.15,.4,u):(mod==="son"?1:0);
    kis.forEach((k,i)=>{const s=cl(pk-i);k.scale.setScalar(.5*eob(s)+.0001);const pro=i===24||i===37;const gov=k.children[0].material;
      gov.color=L(yz>.5?(pro?"#de8400":"#9aa3b5"):"#1580bd");k.scale.multiplyScalar(pro&&yz>.5?1.25:1);k.poz(0,pro&&yz>.5?eob(sm(.4,.6,u))*.9:0);k.position.y=pro&&yz>.5?Math.abs(Math.sin(t*4))*.12:0});
    kY.set(mod==="uretici"?Math.round(pk)+" MİLYON ÜRETİCİ":(mod==="yuzde"?"%4 · YILDA 100.000 $ +":"1 FİGÜR = 1 MİLYON"));
    kt.visible=mod==="dagit";ak.forEach(s=>{const dv=mod==="dagit";s.visible=dv;if(!dv)return;const q=(t*.6+s.userData.f)%1;const hk=kis[s.userData.j].position;s.position.set(lerp(KX,hk.x,q),lerp(1.75,.6,q)+Math.sin(q*PI)*.5,lerp(-1,hk.z,q))});
    pY.visible=false;pY.set("4.000 / GÜN");pY.position.set(kis[44].position.x,1.1,kis[44].position.z);
    // WEF
    const yv=mod==="yeni";const ka=yv?eio(sm(.1,.6,u)):1,kb2=yv?eio(sm(.3,.75,u)):1;const hA=2.6*ka+.001,hB=1.41*kb2+.001;
    cA.scale.y=hA;cA.position.set(YX-.85,1.39+hA/2,0);cB.scale.y=hB;cB.position.set(YX+.85,1.39+hB/2,0);
    aY.set("+"+Math.round(170*ka)+" M");aY.position.set(YX-.85,1.39+hA+.32,0);bY2.set("−"+Math.round(92*kb2)+" M");bY2.position.set(YX+.85,1.39+hB+.32,0);
    nY.set(yv&&u<.7?"2025 → 2030":"NET +78 MİLYON İŞ");
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on),B=poz(mod);const k=A.p.distanceTo(B.p)>10?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ---------- HALKALAR: Satürn'ün halkaları ne kadar kalın? (282.000 km uzanım, ≈ 10 m kalınlık, 28 milyon kat) ---------- */
function binaM(kat=3,h="#c9ccd3"){const g=new THREE.Group();for(let i=0;i<kat;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(1.6,.96,1.2),std(h,0,.7));b.position.y=.5+i;g.add(b);
    for(let j=0;j<3;j++){const w=new THREE.Mesh(new THREE.PlaneGeometry(.3,.4),bas("#1580bd"));w.position.set(-.5+j*.5,.52+i,.605);g.add(w)}}
  const ct=new THREE.Mesh(new THREE.BoxGeometry(1.75,.08,1.3),std("#5a6170",0,.7));ct.position.y=kat+.04;g.add(ct);return g}
function evM(h="#e3c995"){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(1,.7,.8),std(h,0,.7));b.position.y=.35;g.add(b);
  const r=new THREE.Mesh(new THREE.ConeGeometry(.78,.5,4),std("#e0452a",0,.7));r.rotation.y=PI/4;r.position.y=.95;r.scale.z=.85;g.add(r);return g}
S.halkalar=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);const R=3;
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.85));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(5,7,9);sc.add(dl);
  const sat=new THREE.Group();sc.add(sat);const gov=new THREE.Mesh(new THREE.SphereGeometry(R,64,48),new THREE.MeshStandardMaterial({map:saturnTex(),roughness:.85}));sat.add(gov);
  const hg=new THREE.RingGeometry(R*1.25,R*2.27,160,1);const uv=hg.attributes.uv,ps=hg.attributes.position;for(let i=0;i<uv.count;i++){const r=Math.hypot(ps.getX(i),ps.getY(i));uv.setXY(i,(r-R*1.25)/(R*1.02),.5)}
  const hl=new THREE.Mesh(hg,new THREE.MeshBasicMaterial({map:halkaTex(),transparent:true,side:THREE.DoubleSide,depthWrite:false}));hl.userData.kabuk=1;hl.rotation.x=-PI/2;sat.add(hl);
  const RD=R*282000/60250;// halka sisteminin uzanımı (gezegen yarıçapı 60.250 km)
  const dis=new THREE.Mesh(new THREE.RingGeometry(R*2.3,RD,160,1),new THREE.MeshBasicMaterial({color:L("#c9a76e"),transparent:true,opacity:0,side:THREE.DoubleSide,depthWrite:false}));dis.renderOrder=-1;dis.userData.kabuk=1;dis.rotation.x=-PI/2;sat.add(dis);
  const dk=[];for(let i=0;i<=160;i++){const a=i/160*2*PI;dk.push(V3(Math.cos(a)*RD,0,Math.sin(a)*RD))}const disK=cizgi(dk,"#de8400",.8,.4);sat.add(disK);
  sat.rotation.z=.0;
  // çap: 9 Dünya dizisi + ölçü
  const er=R/9.45;const dz=[];for(let i=0;i<9;i++){const e=dunya(er);e.position.set(-R+er*1.05+i*(2*R-er*2.1)/8,0,R+er+.4);sc.add(e);dz.push(e)}
  const oC=olcu(V3(-R,R+.9,0),V3(R,R+.9,0),"120.500 KM","#de8400",{boy:.7,yer:V3(0,.6,0),cent:.3});sc.add(oC);
  const dY=yazi("9 DÜNYA",{boy:.6,renk:"#1580bd"});dY.position.set(0,-.75,R+er+.6);sc.add(dY);
  const oU=olcu(V3(0,.05,0),V3(RD,.05,0),"282.000 KM","#de8400",{boy:1.6,yer:V3(0,1.3,0),n:V3(0,1,0),cent:.6});sc.add(oU);
  // Dünya–Ay
  const AX=90;const e2=dunya(.9);e2.position.set(AX-5.5,0,0);sc.add(e2);const ay=new THREE.Mesh(new THREE.SphereGeometry(.42,32,24),std("#b9bcc4",0,.9));ay.position.set(AX+5.5,0,0);sc.add(ay);
  const oA=olcu(V3(AX-5.5,2.1,0),V3(AX+5.5,2.1,0),"384.400 KM","#1580bd",{boy:.62,yer:V3(0,.55,0),cent:.3});sc.add(oA);
  const bar=new THREE.Mesh(new THREE.BoxGeometry(1,.34,.34),std("#de8400",0,.6));sc.add(bar);const bY=dyazi({boy:.62,renk:"#de8400",gen:12});sc.add(bY);
  const aY=yazi("AY",{boy:.5});aY.position.set(AX+5.5,-1.0,0);sc.add(aY);const eY=yazi("DÜNYA",{boy:.5});eY.position.set(AX-5.5,-1.6,0);sc.add(eY);
  // halka içi: buz/kaya parçaları (yan alan)
  const PX=-90,TH=3;const NP=420,pa=[];for(let i=0;i<NP;i++){const s=Math.pow(rnd(),3.2)*.95+.05;pa.push({p:V3(PX+(rnd()-.5)*26,(rnd()-.5)*(TH-s),(rnd()-.5)*14),s,r:rnd()*6})}
  const pM=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(.5,0),std("#ffffff",0,.55),NP);const dm=new THREE.Object3D();
  pa.forEach((q,i)=>{dm.position.copy(q.p);dm.scale.setScalar(q.s);dm.rotation.set(q.r,q.r*2,q.r*.5);dm.updateMatrix();pM.setMatrixAt(i,dm.matrix);pM.setColorAt(i,L(i%3===0?"#b9bcc4":i%3===1?"#dfe9f2":"#c9b99a"))});sc.add(pM);
  const ev=evM();ev.scale.setScalar(1.4);ev.position.set(PX+1,-.5,3);sc.add(ev);const evY=yazi("EV BOYU",{boy:.45,renk:"#e0452a"});evY.position.set(PX+1,1.6,3);sc.add(evY);
  const toY=yazi("TOZ TANESİ",{boy:.45,renk:"#1580bd"});toY.position.set(PX-3,1.2,4);sc.add(toY);
  const bn=binaM(3);bn.position.set(PX+4,-TH/2,5);sc.add(bn);const bnY=yazi("3 KATLI BİNA",{boy:.45});bnY.position.set(PX+4,TH/2+.7,5);sc.add(bnY);
  const oK=olcu(V3(PX+2.6,-TH/2,5),V3(PX+2.6,TH/2,5),"≈ 10 M","#de8400",{boy:.55,yer:V3(-1.0,0,0),cent:.25});sc.add(oK);
  const kat=[];[-1,1].forEach(s_=>{const p=new THREE.Mesh(new THREE.PlaneGeometry(26,14),new THREE.MeshBasicMaterial({color:L("#de8400"),transparent:true,opacity:0,side:THREE.DoubleSide,depthWrite:false}));p.userData.kabuk=1;p.rotation.x=-PI/2;p.position.set(PX,s_*TH/2,0);sc.add(p);kat.push(p)});
  // kâğıt: 28 milyon kat ölçeğinde 3 km genişlik
  const KX=0,KY=-70;const kg=new THREE.Mesh(new THREE.BoxGeometry(18,.08,12.7),bas("#cfe2f7"));kg.position.set(KX,KY+2.2,0);sc.add(kg);
  const evs=[];for(let i=0;i<70;i++){const e=evM(i%4?"#e3c995":"#c9ccd3");e.scale.setScalar(.32+rnd()*.12);e.position.set(KX+(rnd()-.5)*22,KY,(rnd()-.5)*16);e.rotation.y=rnd()*PI;sc.add(e);evs.push(e)}
  const yer=new THREE.Mesh(new THREE.PlaneGeometry(140,140),std("#cfe3c0",0,.95));yer.rotation.x=-PI/2;yer.position.set(KX,KY-.01,0);yer.userData.kabuk=1;sc.add(yer);
  const oP=olcu(V3(KX-9,KY+2.6,6.6),V3(KX+9,KY+2.6,6.6),"≈ 3 KM","#de8400",{boy:.9,yer:V3(0,.8,0),cent:.4});sc.add(oP);
  const kY=yazi("KALINLIK 0,1 MM",{boy:.6,renk:"#1580bd"});kY.position.set(KX,KY+2.6,9);sc.add(kY);
  const sY=yazi("≈ 10 M",{boy:.9,renk:"#de8400"});sc.add(sY);
  const P={ana:{t:V3(0,.2,0),d:27,w:PI/2+.35,p:.42,ky:.1},cap:{t:V3(0,0,0),d:25,w:PI/2,p:.08,ky:.06},uzan:{t:V3(RD*.45,0,0),d:42,w:PI/2+.25,p:.62,ky:.08},
    ay:{t:V3(AX,.4,0),d:30,w:PI/2,p:.12,ky:.06},parca:{t:V3(PX,0,0),d:19,w:PI/2+.25,p:.32,ky:.08},kalin:{t:V3(PX+2.5,0,2),d:17,w:PI/2+.12,p:.02,ky:.04},
    oran:{t:V3(0,0,0),d:26,w:PI/2+.5,p:.0,ky:.05},kagit:{t:V3(KX,KY+1.2,2),d:30,w:PI/2+.3,p:.55,ky:.08},son:{t:V3(0,0,0),d:26,w:PI/2+.5,p:.0,ky:.06}};
  const MP={soru:"ana",cap:"cap",uzan:"uzan",ay:"ay",parca:"parca",kalin:"kalin",oran:"oran",kagit:"kagit",son:"son"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];const pp=k==="son"?lerp(0,.4,eio(sm(.2,.8,u||0))):A.p;orb(tq,A.t,A.d,A.w+(u||0)*.06,pp);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;gov.rotation.y=t*.1;hl.rotation.z=t*.02;
    const capV=mod==="cap";dz.forEach((e,i)=>{e.visible=capV;e.ayar(t,{rot:i});e.scale.setScalar(capV?eob(sm(.1+i*.05,.3+i*.05,u))+.001:1)});oC.visible=dY.visible=capV;if(capV){oC.ilerle(sm(.05,.6,u));dY.material.opacity=sm(.55,.75,u)}
    const uz=mod==="uzan"?sm(.05,.7,u):(mod==="ay"?1:0);dis.material.opacity=.13*uz;disK.visible=uz>0;disK.ilerle(uz);oU.visible=mod==="uzan";oU.ilerle(uz);
    // Dünya–Ay
    e2.ayar(t,{rot:1});const ak=mod==="ay"?eio(sm(.25,.75,u)):0;oA.ilerle(mod==="ay"?sm(0,.4,u):0);const bl=11*.734*ak+.001;bar.scale.x=bl;bar.position.set(AX-5.5+bl/2,1.35,0);bY.set(ak>0?"282.000 KM · ¾":"");bY.position.set(AX-5.5+bl/2,.75,0);bY.material.opacity=sm(.6,.8,u);
    // parçalar
    const pv=mod==="parca"||mod==="kalin";pM.visible=pv;ev.visible=evY.visible=toY.visible=mod==="parca";evY.material.opacity=toY.material.opacity=sm(.35,.55,u);ev.rotation.y=t*.2;
    pM.rotation.y=0;bn.visible=bnY.visible=mod==="kalin";bn.scale.y=mod==="kalin"?eob(sm(.3,.6,u))+.001:1;oK.visible=mod==="kalin";oK.ilerle(sm(.05,.4,u));kat.forEach(p=>p.material.opacity=mod==="kalin"?.18*sm(.05,.3,u):0);bnY.material.opacity=sm(.55,.7,u);
    // kâğıt
    const kv=mod==="kagit";kg.visible=yer.visible=oP.visible=kY.visible=kv;evs.forEach(e=>e.visible=kv);kg.scale.set(kv?eio(sm(.05,.45,u))+.001:1,1,kv?eio(sm(.05,.45,u))+.001:1);oP.ilerle(kv?sm(.4,.8,u):0);kY.material.opacity=kv?sm(.7,.85,u):0;
    sY.visible=mod==="kalin"||mod==="oran"||mod==="son";sY.position.set(R*1.75,1.3,0);if(mod==="kalin")sY.visible=false;sY.material.opacity=mod==="son"?sm(.1,.3,u):mod==="oran"?sm(.4,.6,u):0;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>40?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- GERİ: güneş paneli üretim enerjisini kaç yılda geri öder? (Fraunhofer ISE: Kuzey Avrupa ≈ 1,1 yıl, güney ≈ 0,9 yıl, 20 yılda ≈ 20 kat) ---------- */
function fabrikaM(){const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.BoxGeometry(3.4,1.6,2),std("#c9ccd3",0,.7));gv.position.y=.8;g.add(gv);
  for(let i=0;i<3;i++){const r=new THREE.Mesh(new THREE.CylinderGeometry(.62,.62,2,3,1,false),std("#9aa3b5",0,.7));r.rotation.z=PI/2;r.rotation.x=PI;r.position.set(-1.1+i*1.1,1.75,0);r.scale.set(1,1,.6);g.add(r)}
  const bc=new THREE.Mesh(new THREE.CylinderGeometry(.22,.28,2.2,16),std("#5a6170",0,.7));bc.position.set(1.25,2.5,-.5);g.add(bc);
  const kp=new THREE.Mesh(new THREE.BoxGeometry(.7,.9,.05),std("#1580bd",0,.6));kp.position.set(-.6,.45,1.02);g.add(kp);return g}
S.geri=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const pn=panel(1.6,3.2);pn.position.set(.5,2.2,0);pn.rotation.x=-.55;sc.add(pn);
  const ay1=new THREE.Mesh(new THREE.BoxGeometry(.08,1.9,.08),std("#9aa3b5",.6,.4));ay1.position.set(.5,.95,-.6);sc.add(ay1);
  const fb=fabrikaM();fb.position.set(-4.2,0,-1);sc.add(fb);const fY=yazi("ÜRETİM",{boy:.5});fY.position.set(-4.2,3.4,-1);sc.add(fY);
  const NK=16,kup=[];for(let i=0;i<NK;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.36,.36,.36),std("#e0452a",0,.6));sc.add(m);kup.push(m)}
  // borç sütunu
  const BX=3.0,BH=2.6;const kab=new THREE.Mesh(new THREE.BoxGeometry(.9,BH,.9),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.25,depthWrite:false}));kab.position.set(BX,BH/2,0);sc.add(kab);
  const bor=new THREE.Mesh(new THREE.BoxGeometry(.8,1,.8),std("#e0452a",0,.6));sc.add(bor);const kaz=new THREE.Mesh(new THREE.BoxGeometry(.8,1,.8),std("#13a35a",0,.6));sc.add(kaz);
  const bY=dyazi({boy:.5,renk:"#e0452a",gen:10});sc.add(bY);const sY=dyazi({boy:.62,renk:"#16213a",gen:12});sc.add(sY);
  // güneş + ışınlar
  const sun=spr("#ffe2a8",5,0);sun.position.set(-4,9,3);sc.add(sun);const NI=300,ip=pts(NI,.12);sc.add(ip);const IP=ip.geometry.attributes.position.array,IC=ip.geometry.attributes.color.array;const ID=[];for(let i=0;i<NI;i++)ID.push([rnd(),rnd(),rnd()]);
  // takvim: bu yaz → seneye yaz
  const TX=-16;const gs=[];[0,1].forEach(i=>{const g=new THREE.Mesh(new THREE.SphereGeometry(.9,32,24),std("#ffc23a",0,.5));g.position.set(TX-3.5+i*7,3.2,0);sc.add(g);gs.push(g)});
  const t1=yazi("BU YAZ",{boy:.55}),t2=yazi("SENEYE YAZ",{boy:.55});t1.position.set(TX-3.5,1.7,0);t2.position.set(TX+3.5,1.7,0);sc.add(t1,t2);
  const yp=[];for(let i=0;i<=80;i++){const a=i/80;yp.push(V3(TX-3.5+7*a,3.2+Math.sin(a*PI)*1.6,0))}const yay=cizgi(yp,"#13a35a",1);sc.add(yay);const ayY=dyazi({boy:.55,renk:"#13a35a",gen:12});sc.add(ayY);
  const pn2=panel(.7,1.4);pn2.rotation.x=-.5;sc.add(pn2);
  // 20 yıl şeridi
  const YZ=3.2,yb=[];for(let i=0;i<20;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.38,.38,.38),std("#c9ccd3",0,.6));m.position.set(.5-4.275+i*.45,4.8,0);sc.add(m);yb.push(m)}
  const yY=dyazi({boy:.38,renk:"#16213a",gen:26});yY.position.set(.5,5.55,0);sc.add(yY);
  // 1 → 20
  const KX=16;const k1=new THREE.Mesh(new THREE.BoxGeometry(.55,.55,.55),std("#e0452a",0,.6));k1.position.set(KX-2.6,.3,0);sc.add(k1);
  const k20=[];for(let i=0;i<20;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.55,.55,.55),std("#13a35a",0,.6));m.position.set(KX-.6+(i%5)*.6,.3+Math.floor(i/5)*.6,0);sc.add(m);k20.push(m)}
  const k1Y=yazi("HARCANAN",{boy:.42,renk:"#e0452a"});k1Y.position.set(KX-2.6,.95,0);sc.add(k1Y);const kY=dyazi({boy:.55,renk:"#13a35a",gen:10});kY.position.set(KX+.6,3.1,0);sc.add(kY);
  const P={ana:{t:V3(-1.6,1.8,0),d:24,w:PI/2+.25,p:.25,ky:.1},borc:{t:V3(1.8,1.8,0),d:18,w:PI/2+.2,p:.18,ky:.1},yil:{t:V3(.5,3.4,0),d:20,w:PI/2+.12,p:.12,ky:.1},
    tak:{t:V3(TX,3.0,0),d:20,w:PI/2,p:.08,ky:.1},kat:{t:V3(KX,1.5,0),d:16,w:PI/2+.12,p:.15,ky:.1}};
  const MP={soru:"ana",uretim:"ana",borc:"borc",kuzey:"borc",guney:"borc",kiyas:"tak",omur:"yil",kat:"kat",son:"yil"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // kırmızı enerji küpleri: fabrikadan panele
    const ur=mod==="uretim";kup.forEach((m,i)=>{const q=((u*2.2)+i/NK)%1;m.visible=ur&&u>.08;const a=V3(-4.2,2.2,-1),b=V3(.5,2.2,0);m.position.lerpVectors(a,b,q);m.position.y+=Math.sin(q*PI)*1.6;m.rotation.set(t+i,t*.7,0)});
    // borç oranı (1 = tam borç)
    let br=1,ay=0;if(mod==="soru")br=0;else if(mod==="uretim")br=sm(.2,.9,u);else if(mod==="borc")br=1;
    else if(mod==="kuzey"){const k=eio(sm(.1,.85,u));br=1-k;ay=13.2*k}else if(mod==="guney"){const k=eio(sm(.1,.8,u));br=1-k;ay=10.8*k}else br=0;
    const hb=BH*br+.001;bor.scale.y=hb;bor.position.set(BX,hb/2,0);const hk=BH*(1-br)*(mod==="kuzey"||mod==="guney"?1:0)+.001;kaz.scale.y=hk;kaz.position.set(BX,hb+hk/2,0);
    const bv=mod!=="soru"&&MP[mod]!=="tak"&&MP[mod]!=="kat";[kab,bor,kaz,bY,sY].forEach(x=>x.visible=bv&&mod!=="omur"&&mod!=="son");
    bY.set(br>.02?"BORÇ":"ÖDENDİ ✓");bY.position.set(BX,BH+.5,0);sY.set(ay>0?Math.round(ay)+" AY":"");sY.position.set(BX,BH+1.15,0);
    // güneş ışınları
    const gk=mod==="kuzey"?.55:mod==="guney"||mod==="omur"||mod==="son"?1:mod==="soru"?.6:0;sun.material.opacity=.9*gk;ip.visible=gk>0;
    if(gk>0){for(let i=0;i<NI;i++){const[a,b,ph]=ID[i];const q=(t*.5+ph)%1;const hit=V3(.5+(a-.5)*1.4,2.2+(b-.5)*1.6,(b-.5)*1.4);const x=sun.position.clone().lerp(hit,q);IP.set([x.x,x.y,x.z],i*3);const f=i/NI<gk?.95:0;IC.set([f,f*.8,f*.4],i*3)}
      ip.geometry.attributes.position.needsUpdate=ip.geometry.attributes.color.needsUpdate=true}
    // takvim
    fY.visible=mod==="soru"||mod==="uretim";const tv=mod==="kiyas";yay.ilerle(tv?sm(.1,.75,u):0);ayY.set(tv?Math.round(11*sm(.1,.75,u))+" AY":"");ayY.position.set(TX,5.4,0);gs.forEach(g=>g.rotation.y=t);gs[1].scale.setScalar(tv?eob(sm(.6,.8,u))+.001:1);t2.material.opacity=tv?sm(.65,.8,u):1;
    const pa=tv?sm(.1,.75,u):0;pn2.position.set(TX-3.5+7*pa,3.2+Math.sin(pa*PI)*1.6+.2,0);
    // 20 yıl
    const yv=mod==="omur"||mod==="son";const nY=mod==="omur"?Math.round(20*sm(.15,.8,u)):20;yb.forEach((m,i)=>{m.visible=yv;m.material.color=L(i>=nY?"#c9ccd3":i===0?"#e0452a":"#13a35a");m.position.y=4.8+(i<nY&&i===nY-1&&mod==="omur"?Math.abs(Math.sin(t*6))*.1:0)});
    yY.visible=yv;yY.set(mod==="omur"?nY+" / 20 YIL":"1 YIL BORÇ · 19 YIL KÂR");
    // 1 → 20
    const kv=mod==="kat";k1.visible=k1Y.visible=kv;const n20=kv?Math.round(20*sm(.15,.7,u)):0;k20.forEach((m,i)=>{m.visible=kv&&i<n20;m.scale.setScalar(i===n20-1?eob(cl((20*sm(.15,.7,u))-i)):1)});kY.visible=kv;kY.set(n20+" KAT");
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>14?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- PLÜTON: keşfinden beri kaç tur? (NASA: 1930, ort. 5,9 milyar km = 39 AU, ışık 5,5 sa, yıl 248 yıl → 96/248 ≈ %39, ilk tur ≈ 2178) ---------- */
function plutonTex(){const c=document.createElement("canvas");c.width=512;c.height=256;const x=c.getContext("2d");x.fillStyle="#dcbf9f";x.fillRect(0,0,512,256);
  let s=7;const r=()=>(s=(s*16807)%2147483647)/2147483647;
  for(let i=0;i<80;i++){x.fillStyle=`rgba(${(110+r()*40)|0},${(62+r()*30)|0},${(45+r()*20)|0},${.25+r()*.35})`;x.beginPath();x.ellipse(r()*512,140+r()*110,10+r()*42,5+r()*16,r()*3,0,6.283);x.fill()}
  for(let i=0;i<40;i++){x.fillStyle=`rgba(255,248,238,${.15+r()*.2})`;x.beginPath();x.ellipse(r()*512,r()*120,8+r()*30,4+r()*10,r()*3,0,6.283);x.fill()}
  x.fillStyle="#f7f1e8";const hx=300,hy=118;x.beginPath();x.moveTo(hx,hy+42);x.bezierCurveTo(hx-75,hy-4,hx-42,hy-58,hx,hy-22);x.bezierCurveTo(hx+42,hy-58,hx+75,hy-4,hx,hy+42);x.fill();
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
function tup(ps,r,h){const cv=new THREE.CatmullRomCurve3(ps);const N=ps.length*2,RS=8;const g=new THREE.TubeGeometry(cv,N,r,RS,false);const m=new THREE.Mesh(g,std(h,0,.6));m.userData.kabuk=1;
  m.ilerle=k=>{g.setDrawRange(0,Math.floor(N*cl(k))*RS*6)};m.ilerle(1);return m}
function bsc(s,k){if(!s.userData.s0)s.userData.s0=s.scale.clone();s.scale.set(s.userData.s0.x*k,s.userData.s0.y*k,1)}
S.pluton=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.85));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(5,9,7);sc.add(dl);
  const A=39.5,E=.25,B=A*Math.sqrt(1-E*E),PR=3,PZ=400;
  const kep=yil=>{const Mn=2*PI*(yil-1989)/248;let Ek=Mn;for(let i=0;i<10;i++)Ek=Ek-(Ek-E*Math.sin(Ek)-Mn)/(1-E*Math.cos(Ek));return V3(A*(Math.cos(Ek)-E),0,-B*Math.sin(Ek))};
  const P26=kep(2026),P30=kep(1930),D=P26.length(),dir=P26.clone().normalize();
  const sun=gunes(1.1);sc.add(sun);const sY=yazi("GÜNEŞ",{boy:3.2,renk:"#de8400"});sY.position.set(0,-4.2,4);sc.add(sY);
  // yörünge (ince kesik) + ilerleyen tüpler
  const yr=[];for(let i=0;i<=240;i++){const a=i/240*2*PI;yr.push(V3(A*Math.cos(a)-A*E,0,B*Math.sin(a)))}const yol=cizgi(yr,"#1580bd",.55,1.2);sc.add(yol);
  const arc=(y0,y1,n)=>{const p=[];for(let i=0;i<=n;i++)p.push(kep(lerp(y0,y1,i/n)));return p};
  const tO=tup(arc(1930,2026,80),.45,"#de8400");sc.add(tO);const tG=tup(arc(2026,2178,120),.3,"#9aa3b5");sc.add(tG);const tY=tup(arc(2026,2274,200),.4,"#de8400");sc.add(tY);
  const pl=new THREE.Mesh(new THREE.SphereGeometry(PR,48,32),new THREE.MeshStandardMaterial({map:plutonTex(),roughness:.9}));sc.add(pl);
  const hal=new THREE.Mesh(new THREE.RingGeometry(PR*1.6,PR*1.85,48),bas("#e0452a",{transparent:true,opacity:.9,side:THREE.DoubleSide}));hal.rotation.x=-PI/2;hal.userData.kabuk=1;sc.add(hal);
  const pY=yazi("PLÜTON",{boy:3.6,renk:"#16213a"});sc.add(pY);const yY=dyazi({boy:4.8,renk:"#de8400",gen:12});sc.add(yY);
  const k30=yazi("1930",{boy:3.2,renk:"#1580bd"});k30.position.copy(P30).add(V3(0,0,5.5));sc.add(k30);
  const m30=new THREE.Mesh(new THREE.SphereGeometry(.7,16,12),bas("#1580bd"));m30.position.copy(P30);sc.add(m30);
  // mesafe: Güneş → Plüton ölçüsü + 39 çentik, Dünya yörüngesi
  const oM=olcu(V3(0,.1,0),P26.clone().setY(.1),"≈ 5,9 MİLYAR KM","#de8400",{boy:3,yer:V3(0,0,-4.5),n:V3(0,1,0),cent:1.2});sc.add(oM);
  const cent=[];const RE=D/39;for(let i=1;i<=39;i++){const p=dir.clone().multiplyScalar(RE*i);const m=new THREE.Mesh(new THREE.BoxGeometry(.25,.25,1.6),bas(i===1?"#1580bd":"#de8400"));m.position.copy(p);m.lookAt(0,0,0);sc.add(m);cent.push(m)}
  const ey=[];for(let i=0;i<=80;i++){const a=i/80*2*PI;ey.push(V3(Math.cos(a)*RE,0,Math.sin(a)*RE))}const eYol=cizgi(ey,"#1580bd",.9);sc.add(eYol);
  const dn=dunya(.32);dn.position.copy(dir.clone().multiplyScalar(RE));sc.add(dn);const dY=yazi("DÜNYA",{boy:.7,renk:"#1580bd"});dY.position.copy(dn.position).add(V3(0,0,1.1));sc.add(dY);
  const x39=yazi("39 × DÜNYA–GÜNEŞ",{boy:3,renk:"#1580bd"});x39.position.copy(P26).multiplyScalar(.5).add(V3(0,0,5));sc.add(x39);
  // ışık atımı
  const fo=new THREE.Mesh(new THREE.SphereGeometry(1.2,16,12),bas("#f0a020"));sc.add(fo);const fiz=tup([V3(0,0,0),P26.clone().multiplyScalar(.5),P26.clone()],.35,"#f0a020");sc.add(fiz);
  const fY=dyazi({boy:4.6,renk:"#de8400",gen:12});sc.add(fY);
  // pizza (10 dilim, 4 turuncu)
  const pz=[];for(let i=0;i<10;i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(3,3,.35,24,1,false,i*2*PI/10+.015,2*PI/10-.03),std(i<4?"#de8400":"#e3c995",0,.7));m.position.set(PZ,0,0);sc.add(m);pz.push(m)}
  const pzY=dyazi({boy:.9,renk:"#de8400",gen:14});pzY.position.set(PZ,1.2,-4);sc.add(pzY);
  const buy=yazi("%39",{boy:9,renk:"#de8400"});buy.position.set(-A*E,0,10);sc.add(buy);
  const ust={t:V3(-A*E,0,-2),d:240,w:PI/2,p:.95,ky:.12};
  const tq=cam(46);const poz=(m,u)=>{let T,d,w=PI/2,p,ky=.1;u=u||0;
    if(m==="soru"){T=P26;d=lerp(24,21,u);w=PI/2+.3+u*.2;p=.25;ky=.13}
    else if(m==="pizza"){T=V3(PZ,0,0);d=24;p=1.0;ky=.14}
    else{T=ust.t;d=ust.d;p=ust.p;w=ust.w+(m==="isik"?0:u*.04);ky=ust.ky}
    orb(tq,T,d,w,p);kaydir(tq,d*ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  const isq=u=>Math.pow(sm(.04,.92,u),2.4);
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;sun.ayar(t,1);
    let yil=2026;if(mod==="kesif")yil=1930;else if(mod==="yil")yil=2026+248*eio(sm(.08,.92,u));else if(mod==="hesap")yil=lerp(1930,2026,eio(sm(.1,.8,u)));else if(mod==="bitis")yil=lerp(2026,2178,eio(sm(.05,.75,u)));
    const pp=kep(yil);pl.position.copy(pp);pl.rotation.y=t*.3;hal.position.copy(pp);hal.visible=mod!=="soru"&&mod!=="pizza"&&mod!=="isik";
    pY.position.copy(pp).add(V3(0,0,6));pY.visible=mod!=="pizza"&&mod!=="soru";
    const uz=mod!=="soru"&&mod!=="pizza";yol.visible=uz||mod==="soru";yol.ilerle(mod==="kesif"?sm(.05,.6,u):1);
    yY.visible=["kesif","yil","hesap","bitis"].includes(mod);yY.position.copy(pp).add(V3(0,0,-6.5));
    yY.set(mod==="yil"?Math.round(248*eio(sm(.08,.92,u)))+" YIL":String(Math.round(yil)));
    k30.visible=m30.visible=["kesif","hesap","bitis","son"].includes(mod);k30.material.opacity=mod==="kesif"?sm(.4,.6,u):1;
    tO.visible=["hesap","bitis","son"].includes(mod);tO.ilerle(mod==="hesap"?eio(sm(.1,.8,u)):1);
    tG.visible=mod==="bitis"||mod==="son";tG.ilerle(mod==="bitis"?eio(sm(.05,.75,u)):(mod==="son"?1:0));
    tY.visible=mod==="yil";tY.ilerle(eio(sm(.08,.92,u)));
    const mv=mod==="mesafe";oM.visible=mv;oM.ilerle(mv?sm(.05,.5,u):0);const nc=mv?Math.round(39*sm(.5,.85,u)):(mod==="isik"?39:0);cent.forEach((m,i)=>m.visible=i<nc);x39.visible=mv;x39.material.opacity=sm(.7,.85,u);
    const iv=mod==="isik";eYol.visible=dn.visible=dY.visible=false;dn.ayar(t,{rot:1});
    fo.visible=fiz.visible=fY.visible=iv;if(iv){const q=isq(u);const f=dir.clone().multiplyScalar(D*q);fo.position.copy(f);fiz.ilerle(q);const mn=q*5.5*60;
      fY.set(mn<60?Math.max(0,Math.round(mn))+" DK":Math.floor(mn/60)+" SA "+String(Math.round(mn%60)).padStart(2,"0")+" DK");fY.position.copy(f).add(V3(9,0,3));}
    pz.forEach((m,i)=>{m.visible=mod==="pizza";m.position.y=i<4?eob(sm(.15+i*.12,.3+i*.12,u))*.4:0});pzY.visible=false;pzY.set("4 / 10 DİLİM");pzY.material.opacity=sm(.6,.75,u);
    buy.visible=mod==="son";buy.material.opacity=sm(.15,.35,u);sY.visible=uz&&!iv;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Aa=poz(on,1),Bb=poz(mod,u);const k=Aa.p.distanceTo(Bb.p)>60?1:eio(sm(0,.35,u));
    c.position.lerpVectors(Aa.p,Bb.p,k);c.quaternion.slerpQuaternions(Aa.q,Bb.q,k)}}};

/* ---------- LED: ampul kaç yıl dayanır? (ENERGY STAR: akkor 1.000 sa, LED 15.000 sa; DOE: akkorda %90 ısı; NRCan: 800 lm = 60 W / 9 W; fark 765 kWh ≈ 4 yıl buzdolabı) ---------- */
function akkorM(){const g=new THREE.Group();const cm=new THREE.MeshBasicMaterial({color:L("#ffd45a"),transparent:true,opacity:.55,depthWrite:false});
  const k=new THREE.Mesh(new THREE.SphereGeometry(.5,32,24),cm);k.position.y=.72;k.userData.kabuk=1;g.add(k);const bo=new THREE.Mesh(new THREE.CylinderGeometry(.2,.32,.3,24,1,true),cm);bo.position.y=.32;bo.userData.kabuk=1;g.add(bo);
  const kh=new THREE.Mesh(new THREE.TorusGeometry(.5,.012,6,64),bas("#1b2233"));kh.position.y=.72;kh.userData.bb=1;kh.userData.kabuk=1;g.add(kh);
  const fm=bas("#e06a10");const fp=[];for(let i=0;i<=60;i++){const a=i/60;fp.push(V3(-.18+.36*a,.72+Math.sin(a*PI*10)*.04,Math.cos(a*PI*10)*.04))}const fl=new THREE.Line(new THREE.BufferGeometry().setFromPoints(fp),new THREE.LineBasicMaterial({color:L("#e06a10")}));g.add(fl);
  [-1,1].forEach(s=>{const t=new THREE.Mesh(new THREE.CylinderGeometry(.012,.012,.55,6),fm);t.position.set(s*.18,.45,0);g.add(t)});
  for(let i=0;i<4;i++){const r=new THREE.Mesh(new THREE.CylinderGeometry(.2,.2,.05,20),std("#b8bec8",.8,.3));r.position.y=.14-i*.06;g.add(r)}const uc=new THREE.Mesh(new THREE.CylinderGeometry(.08,.08,.06,12),std("#1b2233"));uc.position.y=-.1;g.add(uc);
  g.cam=cm;g.fil=fl;return g}
function ledM(){const g=new THREE.Group();const cm=new THREE.MeshBasicMaterial({color:L("#fff4c8")});
  const k=new THREE.Mesh(new THREE.SphereGeometry(.5,32,24,0,2*PI,0,PI*.62),cm);k.position.y=.78;g.add(k);
  const gv=new THREE.Mesh(new THREE.CylinderGeometry(.42,.22,.42,24),std("#f7f8fa",0,.5));gv.position.y=.42;g.add(gv);
  for(let i=0;i<8;i++){const a=i/8*2*PI;const r=new THREE.Mesh(new THREE.BoxGeometry(.03,.38,.06),std("#dfe3ea",0,.5));r.position.set(Math.cos(a)*.33,.42,Math.sin(a)*.33);r.rotation.y=-a;r.rotation.z=.4*Math.cos(0);g.add(r)}
  for(let i=0;i<4;i++){const r=new THREE.Mesh(new THREE.CylinderGeometry(.2,.2,.05,20),std("#b8bec8",.8,.3));r.position.y=.14-i*.06;g.add(r)}const uc=new THREE.Mesh(new THREE.CylinderGeometry(.08,.08,.06,12),std("#1b2233"));uc.position.y=-.1;g.add(uc);
  g.cam=cm;return g}
function dolapM(){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(.8,1.8,.7),std("#eef1f6",.2,.45));b.position.y=.9;g.add(b);
  const k=new THREE.Mesh(new THREE.BoxGeometry(.76,.04,.02),bas("#1b2233"));k.position.set(0,1.25,.36);g.add(k);const h=new THREE.Mesh(new THREE.BoxGeometry(.05,.4,.05),std("#9aa3b5",.6,.3));h.position.set(.3,1.5,.38);g.add(h);return g}
S.led=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const AX=-1.7,LX=1.7,BY=1.75,SC=1.9;
  const ayak=x=>{const g=new THREE.Group();const t=new THREE.Mesh(new THREE.CylinderGeometry(.6,.7,.15,32),std("#3a4152",0,.6));t.position.y=.08;g.add(t);const s=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,BY-.2,12),std("#9aa3b5",.6,.4));s.position.y=(BY-.2)/2+.1;g.add(s);
    const y=new THREE.Mesh(new THREE.CylinderGeometry(.32,.26,.4,20),std("#1b2233",0,.6));y.position.y=BY-.15;g.add(y);g.position.x=x;sc.add(g);return g};ayak(AX);ayak(LX);
  const ak=akkorM();ak.scale.setScalar(SC);ak.position.set(AX,BY+.2,0);sc.add(ak);const ld=ledM();ld.scale.setScalar(SC);ld.position.set(LX,BY+.2,0);sc.add(ld);
  const gA=spr("#ffd45a",3.2,0);gA.position.set(AX,BY+1.6,0);sc.add(gA);const gL=spr("#ffd45a",3.2,0);gL.position.set(LX,BY+1.7,0);sc.add(gL);
  const aY=yazi("AKKOR",{boy:.42,renk:"#16213a"}),lY=yazi("LED",{boy:.42,renk:"#16213a"});aY.position.set(AX,.7,1);lY.position.set(LX,.7,1);sc.add(aY,lY);
  const sA=dyazi({boy:.5,renk:"#e0452a",gen:12}),sL=dyazi({boy:.5,renk:"#13a35a",gen:12});sA.position.set(AX,4.05,0);sL.position.set(LX,4.05,0);sc.add(sA,sL);
  const xA=yazi("✕",{boy:.9,renk:"#e0452a"});xA.position.set(AX,BY+1.6,.8);sc.add(xA);
  // ısı dalgaları
  const dal=[];for(let i=0;i<4;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(1,.035,8,64),bas("#e0452a",{transparent:true,opacity:0}));m.userData.kabuk=1;m.position.set(AX,BY+1.55,0);sc.add(m);dal.push(m)}
  // %90 ısı / %10 ışık küpleri
  const QX=AX-2.6,ku=[];for(let i=0;i<10;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.42,.42,.42),std(i<9?"#e0452a":"#ffc23a",0,.6));m.position.set(QX,.25+i*.46,0);sc.add(m);ku.push(m)}
  const qI=yazi("ISI %90",{boy:.36,renk:"#e0452a"}),qL=yazi("IŞIK %10",{boy:.36,renk:"#de8400"});qI.position.set(QX-1.15,2.1,0);qL.position.set(QX-1.15,4.4,0);sc.add(qI,qL);
  // yıl şeritleri: üstte akkor (≈ 0,9), LED (13,7)
  const YY=4.45,CW=.42,N=14,X0=-(N*CW)/2+CW/2;const sat=(y,h)=>{const a=[];for(let i=0;i<N;i++){const k=new THREE.Mesh(new THREE.BoxGeometry(CW*.9,CW*.9,.2),std("#e3e6ec",0,.6));k.position.set(X0+i*CW,y,0);sc.add(k);
    const d=new THREE.Mesh(new THREE.BoxGeometry(CW*.9,CW*.9,.22),std(h,0,.6));d.position.set(X0+i*CW,y,0);sc.add(d);a.push([k,d])}return a};
  const rA=sat(YY+.55,"#e0452a"),rL=sat(YY,"#13a35a");const rAY=yazi("AKKOR",{boy:.3,renk:"#e0452a",sol:true}),rLY=yazi("LED",{boy:.3,renk:"#13a35a",sol:true});rAY.center.set(1,.5);rLY.center.set(1,.5);rAY.position.set(X0-.35,YY+.55,0);rLY.position.set(X0-.35,YY,0);sc.add(rAY,rLY);
  const rT=dyazi({boy:.42,renk:"#16213a",gen:16});rT.position.set(0,YY+1.2,0);sc.add(rT);
  const dol=(r,v)=>r.forEach(([k,d],i)=>{const f=cl(v-i);d.scale.x=f+.001;d.position.x=X0+i*CW-CW*.45*(1-f)});
  // ay şeridi (akkor: 11/12 ay)
  const MY=4.55,mc=[];for(let i=0;i<12;i++){const k=new THREE.Mesh(new THREE.BoxGeometry(.38,.38,.15),std("#e3e6ec",0,.6));k.position.set(AX-2.2+i*.4,MY,0);sc.add(k);mc.push(k)}const mY=dyazi({boy:.42,renk:"#e0452a",gen:10});mY.position.set(AX,MY+.6,0);sc.add(mY);
  // çocuk → genç
  const KX=-14;const ks=kisiM({giy:"#13a35a"});ks.position.set(KX,0,0);sc.add(ks);const kl=ledM();kl.scale.setScalar(1.1);kl.position.set(KX+1.6,2.4,0);kl.rotation.x=PI;sc.add(kl);const kg=spr("#ffd45a",2,0);kg.position.set(KX+1.6,1.5,0);sc.add(kg);
  const kip=new THREE.Mesh(new THREE.CylinderGeometry(.02,.02,.6,6),bas("#1b2233"));kip.position.set(KX+1.6,3.25,0);sc.add(kip);
  const yasY=dyazi({boy:.48,renk:"#16213a",gen:14});yasY.position.set(KX,3.3,0);sc.add(yasY);
  // güç sütunları
  const GX=14;const gs=[60,9].map((w,i)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),std(i?"#13a35a":"#e0452a",0,.6));sc.add(m);const y=yazi(w+" W",{boy:.5,renk:i?"#13a35a":"#e0452a"});sc.add(y);const b=i?ledM():akkorM();b.scale.setScalar(.8);sc.add(b);return{m,y,b,h:w*.042,x:GX-1.2+i*2.4}});
  const gY=yazi("AYNI IŞIK · 800 LÜMEN",{boy:.36,renk:"#16213a"});gY.position.set(GX,4.6,0);sc.add(gY);
  // tasarruf: kWh sütunları + buzdolapları
  const TX=30;const ts=[[900,"#e0452a","900 kWh"],[135,"#13a35a","135 kWh"]].map(([v,h,s],i)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),std(h,0,.6));sc.add(m);const y=yazi(s,{boy:.42,renk:h});sc.add(y);return{m,y,h:v*.003,x:TX-3.2+i*1.5}});
  const fark=new THREE.Mesh(new THREE.BoxGeometry(.25,1,.25),bas("#de8400"));sc.add(fark);const fY=yazi("765 kWh",{boy:.42,renk:"#de8400"});sc.add(fY);
  const dl4=[];for(let i=0;i<4;i++){const d=dolapM();d.position.set(TX+.3+i*1.05,0,0);sc.add(d);dl4.push(d)}const dlY=yazi("≈ 4 YIL BUZDOLABI",{boy:.38,renk:"#1580bd"});dlY.position.set(TX+1.9,2.4,0);sc.add(dlY);
  const P={ana:{t:V3(0,2.6,0),d:17.9,w:PI/2+.18,p:.16},sol:{t:V3(AX-.2,2.8,0),d:14.6,w:PI/2+.15,p:.14},isi:{t:V3(AX-1.4,2.5,0),d:15.7,w:PI/2+.2,p:.14},sag:{t:V3(LX,2.6,0),d:14,w:PI/2-.15,p:.14},
    yil:{t:V3(0,3.2,0),d:19,w:PI/2+.1,p:.14},cocuk:{t:V3(KX+.5,1.9,0),d:13.4,w:PI/2+.2,p:.12},guc:{t:V3(GX,2.4,0),d:14.6,w:PI/2+.15,p:.14},tas:{t:V3(TX-.9,1.8,0),d:17.9,w:PI/2+.12,p:.14}};
  const MP={soru:"ana",eski:"sol",isi:"isi",led:"sag",hesap:"yil",kiyas:"cocuk",guc:"guc",tasarruf:"tas",son:"yil"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*.085);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // akkor durumu
    let aOn=1,aSaat=0,olu=false;if(mod==="eski"){aSaat=1000*eio(sm(.05,.45,u));if(u>.5){olu=u>.62;aOn=olu?0:(Math.sin(t*60)>0?1:.15)}}else if(mod==="led"||mod==="hesap"||mod==="son")olu=true,aOn=0;
    ak.cam.color=L(aOn?"#ffd45a":"#c9ccd3");ak.cam.opacity=aOn?.55:.35;ak.fil.material.color=L(aOn?"#e06a10":"#5a6170");gA.material.opacity=aOn*.9*(1+Math.sin(t*9)*.05);xA.visible=olu&&mod!=="eski"||(mod==="eski"&&u>.62);
    const lOn=mod==="eski"||mod==="isi"?0:1;ld.cam.color=L(lOn?"#fff4c8":"#e3e6ec");gL.material.opacity=lOn*.9;
    sA.visible=mod==="eski";sA.set(Math.round(aSaat).toLocaleString("tr-TR")+" SA");sL.visible=mod==="led";sL.set(Math.round(15000*eio(sm(.05,.6,u))).toLocaleString("tr-TR")+" SA");
    const ev=mod==="eski";mc.forEach((k,i)=>{k.visible=ev;const f=ev?11*sm(.55,.92,u):0;k.material.color=L(i<Math.floor(f)?"#e0452a":"#e3e6ec")});mY.visible=ev&&u>.55;mY.set(Math.floor(11*sm(.55,.92,u))+" AY");
    const iv=mod==="isi";dal.forEach((m,i)=>{const q=(t*.6+i/4)%1;m.visible=iv;m.scale.setScalar(.7+q*1.5);m.material.opacity=iv?(1-q)*.8:0;m.lookAt(c.position)});
    const nk=iv?10*sm(.1,.6,u):0;ku.forEach((m,i)=>{m.visible=iv&&i<nk;m.scale.setScalar(eob(cl(nk-i)))});qI.visible=qL.visible=iv;qI.material.opacity=sm(.35,.5,u);qL.material.opacity=sm(.55,.65,u);
    const yv=mod==="hesap"||mod==="son";[...rA,...rL].forEach(([k,d])=>{k.visible=d.visible=yv});rAY.visible=rLY.visible=rT.visible=yv;
    if(yv){const vL=mod==="hesap"?13.7*eio(sm(.1,.85,u)):13.7;dol(rL,vL);dol(rA,Math.min(.91,vL));rT.set(mod==="hesap"?vL.toFixed(1).replace(".",",")+" YIL":"1 KARE = 1 YIL")}
    // çocuk
    const kv=mod==="kiyas";ks.visible=kl.visible=kg.visible=kip.visible=yasY.visible=kv;const yas=6+13*eio(sm(.15,.85,u));ks.scale.setScalar(lerp(.62,1.05,(yas-6)/13));kg.material.opacity=kv?.85:0;yasY.set(Math.round(yas)+" YAŞ");yasY.position.y=lerp(1.6,2.4,(yas-6)/13)+.6;
    // güç
    const gv=mod==="guc";gs.forEach((g,i)=>{const e=gv?eio(sm(.15+i*.35,.45+i*.35,u)):0;const h=g.h*e+.001;g.m.visible=g.y.visible=g.b.visible=gv;g.m.scale.set(1,h,1);g.m.position.set(g.x,h/2,0);g.y.position.set(g.x,h+.4,.6);g.y.material.opacity=sm(.5,.9,e);g.b.position.set(g.x,h+.9,0);g.b.children[0].material.color=L("#fff0b0")});gY.visible=gv;gY.material.opacity=sm(.75,.9,u);
    // tasarruf
    const tv=mod==="tasarruf";ts.forEach((g,i)=>{const e=tv?eio(sm(.05,.35,u)):0;const h=g.h*e+.001;g.m.visible=g.y.visible=tv;g.m.scale.set(1,h,1);g.m.position.set(g.x,h/2,0);g.y.position.set(g.x,h+.35,.6)});
    const fe=tv?sm(.35,.55,u):0;const fh=(900-135)*.003*fe+.001;fark.visible=fY.visible=tv&&fe>0;fark.scale.y=fh;fark.position.set(TX-2.45,135*.003+fh/2,0);fY.position.set(TX-1.3,135*.003+fh*.6,.6);
    dl4.forEach((d,i)=>{d.visible=tv;d.scale.setScalar(tv?eob(sm(.62+i*.06,.75+i*.06,u))+.001:1)});dlY.visible=tv;dlY.material.opacity=sm(.85,.95,u);
    aY.visible=lY.visible=!kv&&!gv&&!tv;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>12?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- GÖKTAŞI: Dünya'ya her gün kaç ton düşer? (NASA: ≈ 44.000 kg/gün; 0,5 kg/sn; yılda ≈ 16.060 t ≈ 2,2 Eyfel iskeleti 7.300 t) ---------- */
function eyfelM(h=6,col="#b06a2a"){const g=new THREE.Group();const m=std(col,.3,.55);const b=h*.24;const w=y=>{const q=y/h;return b*Math.pow(1-q,1.9)+h*.012};
  const sg=(a,c,r)=>{const x=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,6),m);segAyar(x,a,c);g.add(x)};
  const N=14;for(const[sx,sz]of[[1,1],[1,-1],[-1,1],[-1,-1]])for(let i=0;i<N;i++){const y0=i/N*h*.93,y1=(i+1)/N*h*.93;sg(V3(sx*w(y0),y0,sz*w(y0)),V3(sx*w(y1),y1,sz*w(y1)),.045*(1-i/N)+.012)}
  [[.2,.1],[.4,.07],[.72,.045]].forEach(([q,t])=>{const y=q*h,s=w(y)*2.3;const p=new THREE.Mesh(new THREE.BoxGeometry(s,t*1.4,s),m);p.position.y=y;g.add(p)});
  const ay=new THREE.Mesh(new THREE.CylinderGeometry(.02,.05,h*.1,6),m);ay.position.y=h*.98;g.add(ay);
  const kem=new THREE.Mesh(new THREE.TorusGeometry(b*.55,.04,6,24,PI),m);kem.position.set(0,0,b*.92);g.add(kem);return g}
function siseM(){const g=new THREE.Group();const cm=new THREE.MeshStandardMaterial({color:L("#7cc6ef"),transparent:true,opacity:.6,roughness:.2});
  const b=new THREE.Mesh(new THREE.CylinderGeometry(.34,.34,1.1,24),cm);b.position.y=.55;g.add(b);const o=new THREE.Mesh(new THREE.CylinderGeometry(.13,.34,.32,24),cm);o.position.y=1.26;g.add(o);
  const k=new THREE.Mesh(new THREE.CylinderGeometry(.14,.14,.14,16),std("#1580bd",0,.5));k.position.y=1.48;g.add(k);
  const e=new THREE.Mesh(new THREE.CylinderGeometry(.345,.345,.34,24,1,true),std("#1580bd",0,.6));e.position.y=.6;g.add(e);
  const su=new THREE.Mesh(new THREE.CylinderGeometry(.31,.31,.95,24),std("#1580bd",0,.3,{transparent:true,opacity:.35}));su.position.y=.5;g.add(su);return g}
function kayaM(r,h="#6b5d50"){const g=new THREE.IcosahedronGeometry(r,0);const p=g.attributes.position;for(let i=0;i<p.count;i++){const f=.75+rnd()*.45;p.setXYZ(i,p.getX(i)*f,p.getY(i)*f,p.getZ(i)*f)}g.computeVertexNormals();return new THREE.Mesh(g,std(h,0,.9))}
S.goktasi=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.8));const dl=new THREE.DirectionalLight(L("#ffffff"),1.6);dl.position.set(6,8,9);sc.add(dl);
  const ER=3;const e=dunya(ER);sc.add(e);
  const NM=12,MT=[];const yon=V3(.55,.75,.35).normalize();
  for(let i=0;i<NM;i++){const tg=V3(rnd()*2-1,rnd()*1.6-.5,1.1+rnd()*.6).normalize().multiplyScalar(ER*1.04);const st=tg.clone().addScaledVector(yon,8+rnd()*4);
    const k=kayaM(.13+rnd()*.12);sc.add(k);const iz=serit(V3(0,0,0),V3(0,1,0),.05,bas("#f0a020",{transparent:true,opacity:0}));iz.userData.kabuk=1;sc.add(iz);
    const gl=spr("#ffb04a",.9,0);sc.add(gl);MT.push({tg,st,k,iz,gl,ph:i/NM+rnd()*.05})}
  const ND=1800,dp=pts(ND,.22,false);sc.add(dp);const DP=dp.geometry.attributes.position.array,DC=dp.geometry.attributes.color.array;const DD=[];for(let i=0;i<ND;i++){const u=rnd()*2-1,a=rnd()*6.283,s=Math.sqrt(1-u*u);DD.push([Math.cos(a)*s,u,Math.sin(a)*s,rnd()]);DC.set([.45,.3,.18],i*3)}
  const aY=yazi("ATMOSFER",{boy:.55,renk:"#1580bd"});aY.position.set(2.3,3.5,1);sc.add(aY);
  // 1 gün: 44 küp
  const GX=60,KS=.62,gk=[];for(let i=0;i<44;i++){const m=kayaM(.27,i%3?"#7a6a5a":"#6b5d50");m.scale.setScalar(1.15);const cx=i%11,cy=Math.floor(i/11);m.position.set(GX-3.1+cx*KS,.33+cy*KS,0);sc.add(m);gk.push(m)}
  const gY=dyazi({boy:.62,renk:"#de8400",gen:10});gY.position.set(GX,3.35,0);sc.add(gY);const g1=yazi("1 KAYA = 1 TON",{boy:.36,renk:"#16213a"});g1.position.set(GX,-.45,.5);sc.add(g1);
  const gz=new THREE.Mesh(new THREE.BoxGeometry(7.6,.1,2),std("#c9ccd3",0,.8));gz.position.set(GX,-.05,0);sc.add(gz);
  // 1 saniye: kadran = şişe
  const SX=120;const kd=kadranM("#e0452a");kd.scale.setScalar(1.1);kd.position.set(SX-1.7,1.9,0);sc.add(kd);const es=yazi("=",{boy:1,renk:"#16213a"});es.position.set(SX,1.9,0);sc.add(es);
  const si=siseM();si.scale.setScalar(1.5);si.position.set(SX+1.7,.4,0);sc.add(si);const sY=dyazi({boy:.5,renk:"#e0452a",gen:6});sY.position.set(SX-1.7,3.45,0);sc.add(sY);const s2=yazi("0,5 KG",{boy:.5,renk:"#1580bd"});s2.position.set(SX+1.7,3.45,0);sc.add(s2);
  const tk=kayaM(.3);tk.position.set(SX+1.7,3,0);sc.add(tk);
  // 1 yıl: 365 gün takvimi
  const YX=180,yk=[];for(let i=0;i<365;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.24,.24,.08),std("#e3e6ec",0,.6));m.position.set(YX-3.375+(i%26)*.27,.2+Math.floor(i/26)*.27,0);sc.add(m);yk.push(m)}
  const yY=dyazi({boy:.62,renk:"#de8400",gen:12});yY.position.set(YX,4.6,0);sc.add(yY);const y1=yazi("1 KARE = 1 GÜN · 44 TON",{boy:.32,renk:"#16213a"});y1.position.set(YX,-.2,.3);sc.add(y1);
  // Eyfel
  const TX=240,ey=[0,1].map(i=>{const t=eyfelM(5.4);t.position.set(TX-1.9+i*3.8,0,0);sc.add(t);const y=yazi("7.300 TON",{boy:.4,renk:"#b06a2a"});y.position.set(TX-1.9+i*3.8,-.45,.8);sc.add(y);return{t,y}});
  const e3=eyfelM(5.4,"#c9ccd3");e3.position.set(TX+3.3,0,-3);e3.scale.setScalar(.55);sc.add(e3);const e3y=yazi("+0,2",{boy:.4,renk:"#9aa3b5"});e3y.position.set(TX+3.3,3.6,-3);sc.add(e3y);
  const eG=new THREE.Mesh(new THREE.BoxGeometry(10,.1,4),std("#c9ccd3",0,.8));eG.position.set(TX,-.05,-.6);sc.add(eG);
  const P={dunya:{t:V3(0,0,0),d:24,w:PI/2,p:.12,ky:.105},yakin:{t:V3(.3,.3,0),d:21,w:PI/2+.12,p:.16,ky:.105},gun:{t:V3(GX,1.8,0),d:16.5,w:PI/2+.1,p:.14,ky:.105},
    san:{t:V3(SX,2.0,0),d:12.5,w:PI/2+.1,p:.1,ky:.105},yil:{t:V3(YX,2.3,0),d:16.5,w:PI/2+.08,p:.1,ky:.105},eyf:{t:V3(TX+.3,2.5,0),d:20,w:PI/2+.14,p:.12,ky:.105}};
  const MP={soru:"dunya",ne:"yakin",gun:"gun",saniye:"san",yil:"yil",eyfel:"eyf",neden:"yakin",son:"dunya"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"dunya"];orb(tq,A.t,A.d,A.w+(u||0)*.06,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;e.ayar(t,{rot:3.6});
    const mv=["soru","ne","son","neden"].includes(mod);const hz=mod==="neden"?.12:.3;
    MT.forEach(m=>{const ph=(t*hz+m.ph)%1;const v=mv&&mod!=="neden";const p=m.st.clone().lerp(m.tg,ph);m.k.position.copy(p);m.k.rotation.set(t*2+m.ph*9,t*1.3,0);
      const yan=sm(.55,.85,ph)*(1-sm(.94,1,ph));m.k.visible=v;m.k.scale.setScalar(Math.max(.01,1-sm(.8,1,ph)));
      const ln=.3+2.6*sm(.45,.85,ph);segAyar(m.iz,p,p.clone().addScaledVector(yon,ln));m.iz.visible=v;m.iz.material.opacity=v?(.25+.7*yan):0;
      m.gl.position.copy(p);m.gl.visible=v;m.gl.material.opacity=yan*.9;m.gl.scale.setScalar(.5+yan*.8)});
    const dv=mod==="neden";dp.visible=dv;if(dv)for(let i=0;i<ND;i++){const[x,y,z,ph]=DD[i];const r=ER*(1.02+.5*(1-((t*.18+ph)%1)));DP.set([x*r,y*r,z*r],i*3)}dp.geometry.attributes.position.needsUpdate=true;
    aY.visible=mod==="ne";aY.material.opacity=sm(.3,.5,u);
    const gv=mod==="gun";const ng=gv?44*sm(.1,.6,u):0;gk.forEach((m,i)=>{m.visible=gv&&i<ng;const f=cl(ng-i);m.position.y=.33+Math.floor(i/11)*KS+(1-eo(f))*2.5});gY.visible=g1.visible=gz.visible=gv;gY.set(Math.round(ng)+" TON");
    const sv=mod==="saniye";kd.visible=es.visible=si.visible=sY.visible=s2.visible=tk.visible=sv;kd.ibre(2*PI*cl(u*1.25)/60*60);sY.set(cl(u*1.25)>=1?"1 SN":"0 SN");tk.position.y=lerp(4.2,1.6,eio(sm(.1,.75,u)));tk.visible=sv&&u<.78;s2.material.opacity=sm(.75,.85,u);
    const yv=mod==="yil";const ny=yv?365*sm(.1,.8,u):0;yk.forEach((m,i)=>{m.visible=yv;m.material.color=L(i<ny?"#de8400":"#e3e6ec")});yY.visible=y1.visible=yv;yY.set(Math.round(44*ny).toLocaleString("tr-TR")+" TON");
    const fv=mod==="eyfel";ey.forEach((x,i)=>{const f=fv?eob(sm(.12+i*.25,.35+i*.25,u)):0;x.t.visible=x.y.visible=fv;x.t.scale.set(1,Math.max(.01,f),1);x.y.material.opacity=sm(.7,1,f)});e3.visible=e3y.visible=eG.visible=fv;e3.scale.setScalar(.55*eob(sm(.7,.85,u))+.001);e3y.material.opacity=sm(.8,.9,u);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>12?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- PELET: tek nükleer yakıt peleti kaç kilo kömür? (DOE: 0,3" × 0,5" pelet = 1 ton kömür; EIA 2022: 1,14 lb/kWh → ≈ 1.934 kWh; ≈ 10,7 yıl buzdolabı; ≈ 100.000 telefon; 12 ft yakıt çubuğu) ---------- */
function peletM(){const g=new THREE.Group();const m=std("#3a4152",.35,.45);const b=new THREE.Mesh(new THREE.CylinderGeometry(.38,.38,1.27,32),m);b.position.y=.635;g.add(b);return g}
function parmakM(){const g=new THREE.Group();const m=std("#f2c46b",0,.6);const b=new THREE.Mesh(new THREE.CylinderGeometry(.8,.85,4.4,24),m);b.position.y=2.2;g.add(b);const u=new THREE.Mesh(new THREE.SphereGeometry(.8,24,16,0,2*PI,0,PI/2),m);u.position.y=4.4;g.add(u);
  const t=new THREE.Mesh(new THREE.BoxGeometry(1.1,.9,.1),std("#f7d9a8",0,.5));t.position.set(0,4.1,.78);g.add(t);return g}
S.pelet=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const pe=peletM();pe.position.set(.8,0,0);sc.add(pe);
  const ma=new THREE.Mesh(new THREE.BoxGeometry(5,.12,3),std("#e3e6ec",0,.7));ma.position.set(0,-.06,0);sc.add(ma);
  const oC=olcu(V3(.42,1.45,0),V3(1.18,1.45,0),"≈ 8 MM","#de8400",{boy:.3,yer:V3(0,.28,0),cent:.12});sc.add(oC);
  const oB=olcu(V3(1.55,0,0),V3(1.55,1.27,0),"≈ 1,3 CM","#1580bd",{boy:.3,yer:V3(.75,0,0),n:V3(0,0,1),cent:.12});sc.add(oB);
  const pY=yazi("URANYUM PELETİ",{boy:.32,renk:"#16213a"});pY.position.set(.8,1.55,0);sc.add(pY);
  // 1 ton kömür yığını
  const KX=40,kk=[];for(let i=0;i<420;i++){const r=Math.sqrt(rnd())*2.7,a=rnd()*2*PI;const hmax=2.3*(1-r/2.8);const y=rnd()*Math.max(.1,hmax);const m=kayaM(.2+rnd()*.12,rnd()<.5?"#1b1d22":"#2c2f36");m.position.set(KX+1.2+Math.cos(a)*r,y+.1,Math.sin(a)*r*.7);sc.add(m);kk.push([m,y])}
  kk.sort((a,b)=>a[1]-b[1]);
  const kp=peletM();kp.scale.setScalar(.9);kp.position.set(KX-2.6,0,1);sc.add(kp);const kE=yazi("=",{boy:1,renk:"#16213a"});kE.position.set(KX-1.7,1.0,1);sc.add(kE);
  const kY=yazi("1 TON KÖMÜR",{boy:.5,renk:"#16213a"});kY.position.set(KX+1.2,3.1,0);sc.add(kY);const k1=yazi("1 PELET",{boy:.38,renk:"#de8400"});k1.position.set(KX-2.6,1.7,1);sc.add(k1);
  const kG=new THREE.Mesh(new THREE.BoxGeometry(10,.1,6),std("#c9ccd3",0,.8));kG.position.set(KX,-.05,0);sc.add(kG);
  // 1 kWh: yarım kilo kömür → ampul ; sütun
  const WX=80;const wk=kayaM(.55,"#1b1d22");wk.position.set(WX-2.2,1.6,0);sc.add(wk);const wO=okM("#de8400",.07);wO.position.set(WX-1.4,1.6,0);sc.add(wO);
  const wA=ampul();wA.scale.setScalar(2);wA.position.set(WX+.9,.6,0);sc.add(wA);const wY=yazi("≈ 0,5 KG",{boy:.4,renk:"#16213a"});wY.position.set(WX-2.2,2.6,0);sc.add(wY);const wY2=yazi("1 kWh",{boy:.45,renk:"#de8400"});wY2.position.set(WX+.9,2.6,0);sc.add(wY2);
  const hs=new THREE.Mesh(new THREE.BoxGeometry(1.1,1,1.1),std("#de8400",0,.6));sc.add(hs);const hY=dyazi({boy:.55,renk:"#de8400",gen:12});sc.add(hY);const hp=peletM();hp.scale.setScalar(.7);hp.position.set(WX-1.8,0,0);sc.add(hp);
  // buzdolabı + 10,7 yıl
  const DX=120;const dz=dolapM();dz.scale.setScalar(1.2);dz.position.set(DX-2.2,0,0);sc.add(dz);const dk=[];for(let i=0;i<11;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(.36,.36,.2),std("#e3e6ec",0,.6));b.position.set(DX-.6+(i%4)*.42,.3+Math.floor(i/4)*.42,0);sc.add(b);
    const f=new THREE.Mesh(new THREE.BoxGeometry(.36,.36,.22),std("#1580bd",0,.6));f.position.copy(b.position);sc.add(f);dk.push([b,f])}
  const dY=dyazi({boy:.5,renk:"#1580bd",gen:10});dY.position.set(DX+.03,1.9,0);sc.add(dY);const d1=yazi("1 KARE = 1 YIL",{boy:.28,renk:"#16213a"});d1.position.set(DX+.03,-.3,.3);sc.add(d1);
  // telefonlar: 100 × 1.000
  const FX=160,tf=[];for(let i=0;i<100;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.3,.56,.05),std("#1d2129",.6,.4));m.position.set(FX-2.25+(i%10)*.5,.4+Math.floor(i/10)*.68,0);sc.add(m);
    const s=new THREE.Mesh(new THREE.PlaneGeometry(.24,.48),bas("#e3e6ec"));s.position.set(0,0,.03);m.add(s);tf.push([m,s])}
  const fY=dyazi({boy:.55,renk:"#13a35a",gen:12});fY.position.set(FX,7.35,0);sc.add(fY);const f1=yazi("1 TELEFON = 1.000 ŞARJ",{boy:.3,renk:"#16213a"});f1.position.set(FX,7.35,.3);sc.add(f1);
  // yakıt çubuğu 3,66 m + insan
  const CX=200,RL=3.66;const cb=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,RL,16,1,true),new THREE.MeshStandardMaterial({color:L("#b8bec8"),transparent:true,opacity:.35,metalness:.5,roughness:.3}));cb.position.set(CX+.4,RL/2+.02,0);sc.add(cb);
  const cp=new THREE.Mesh(new THREE.CylinderGeometry(.05,.05,1,12),std("#3a4152",.35,.45));sc.add(cp);
  const cs=[];for(let i=0;i<28;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.13,.004,.13),bas("#9aa3b5"));m.position.set(CX+.4,(i+1)*RL/29,0);sc.add(m);cs.push(m)}
  const ks=kisiM({giy:"#1580bd"});ks.position.set(CX-.6,0,0);sc.add(ks);const oR=olcu(V3(CX+.9,0,0),V3(CX+.9,RL,0),"≈ 3,7 M","#de8400",{boy:.28,yer:V3(.55,0,0),cent:.1});sc.add(oR);
  const cY=yazi("YAKIT ÇUBUĞU",{boy:.26,renk:"#16213a"});cY.position.set(CX+.4,RL+.35,0);sc.add(cY);const cG=new THREE.Mesh(new THREE.BoxGeometry(4,.08,2),std("#c9ccd3",0,.8));cG.position.set(CX,-.04,0);sc.add(cG);
  const P={yakin:{t:V3(.8,.6,0),d:6.4,w:PI/2+.15,p:.2,ky:.105},olcu:{t:V3(.9,.85,0),d:7.6,w:PI/2+.12,p:.2,ky:.105},komur:{t:V3(KX+.3,1.4,0),d:16.5,w:PI/2+.1,p:.18,ky:.105},
    kwh:{t:V3(WX-.6,1.6,0),d:12,w:PI/2+.06,p:.12,ky:.105},dolap:{t:V3(DX-.9,1.4,0),d:12,w:PI/2+.12,p:.12,ky:.105},tel:{t:V3(FX,3.6,0),d:25,w:PI/2+.08,p:.1,ky:.105},cub:{t:V3(CX+.1,1.95,0),d:15,w:PI/2+.15,p:.12,ky:.105}};
  const MP={soru:"yakin",olcu:"olcu",komur:"komur",kwh:"kwh",hesap:"kwh",dolap:"dolap",telefon:"tel",cubuk:"cub",son:"komur"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"yakin"];orb(tq,A.t,A.d,A.w+(u||0)*.06,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const av=mod==="soru"||mod==="olcu";pe.visible=ma.visible=pY.visible=av;pe.rotation.y=t*.4;pY.visible=mod==="soru";pY.material.opacity=sm(.3,.5,u);
    oC.visible=oB.visible=mod==="olcu";oC.ilerle(mod==="olcu"?sm(.15,.5,u):0);oB.ilerle(mod==="olcu"?sm(.5,.85,u):0);
    const kv=mod==="komur"||mod==="son";const nk=mod==="komur"?420*eio(sm(.15,.75,u)):(mod==="son"?420:0);kk.forEach(([m],i)=>{m.visible=kv&&i<nk});kp.visible=kE.visible=kY.visible=k1.visible=kG.visible=kv;kY.material.opacity=mod==="komur"?sm(.7,.85,u):1;kp.rotation.y=t*.4;
    const wv=mod==="kwh";wk.visible=wO.visible=wA.visible=wY.visible=wY2.visible=wv;wO.boy(1.6*eio(sm(.3,.6,u)));wY2.material.opacity=sm(.55,.7,u);wA.children[0].material.opacity=wv?.3+.65*sm(.55,.7,u):.95;
    const hv=mod==="hesap";const he=hv?eio(sm(.15,.85,u)):0;const hh=1934*.0014*he+.001;hs.visible=hY.visible=hp.visible=hv;hs.scale.set(1,hh,1);hs.position.set(WX+.4,hh/2,0);hY.position.set(WX+.4,hh+.45,0);hY.set(Math.round(1934*he).toLocaleString("tr-TR")+" kWh");
    const dv=mod==="dolap";const nd=dv?10.7*sm(.15,.85,u):0;dz.visible=dY.visible=d1.visible=dv;dk.forEach(([b,f],i)=>{b.visible=f.visible=dv;const q=cl(nd-i);f.scale.set(q+.001,1,1);f.position.x=b.position.x-.18*(1-q)});dY.set(nd.toFixed(1).replace(".",",")+" YIL");
    const fv=mod==="telefon";const nf=fv?100*sm(.1,.7,u):0;tf.forEach(([m,s],i)=>{m.visible=fv;s.material.color=L(i<nf?"#4dffa0":"#e3e6ec")});fY.visible=false;f1.visible=fv;fY.set((Math.round(nf)*1000).toLocaleString("tr-TR")+" ŞARJ");
    const cv=mod==="cubuk";const nc=cv?eio(sm(.1,.75,u)):0;cb.visible=cp.visible=ks.visible=oR.visible=cY.visible=cG.visible=cv;cs.forEach((m,i)=>m.visible=cv&&(i+1)/29<nc);const ch=RL*nc+.001;cp.scale.y=ch;cp.position.set(CX+.4,ch/2+.02,0);oR.ilerle(cv?sm(.6,.95,u):0);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>12?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ---------- OLİMPOS: Mars'taki Olimpos Dağı kaç Everest? (NASA NSSDC: 25 km yüksek, ≈ 550 km geniş; JPL: yamaç 2°–5°; Everest 8.848,86 m; maraton 42,195 km; İstanbul–Ankara ≈ 450 km) ---------- */
function volkanGeo(R,H){const ps=[];const cR=R*.1;ps.push(new THREE.Vector2(0.001,H*.9));ps.push(new THREE.Vector2(cR,H*.9));ps.push(new THREE.Vector2(cR*1.25,H));
  for(let i=1;i<=16;i++){const f=i/16;const r=lerp(cR*1.25,R*.93,f);ps.push(new THREE.Vector2(r,H*(1-.85*Math.pow(f,1.15))))}ps.push(new THREE.Vector2(R,0));
  return new THREE.LatheGeometry(ps,72)}
function volkanY(R,H,r){const cR=R*.1;if(r<cR*1.25)return H*.9;if(r>R*.93)return lerp(H*.15,0,cl((r-R*.93)/(R*.07)));return H*(1-.85*Math.pow((r-cR*1.25)/(R*.93-cR*1.25),1.15))}
function everestM(h){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.ConeGeometry(h*.55,h,5),std("#8d8f99",0,.85));b.position.y=h/2;g.add(b);
  const k=new THREE.Mesh(new THREE.ConeGeometry(h*.55*.32,h*.32,5),std("#f7f8fa",0,.6));k.position.y=h-h*.16+.005;g.add(k);return g}
S.olimpos=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.7));const dl=new THREE.DirectionalLight(L("#ffffff"),1.7);dl.position.set(-6,9,8);sc.add(dl);
  const MR="#a8401c",ZM="#ead2bd";
  // A: dağ
  const R=6,H=2.2;const vk=new THREE.Mesh(volkanGeo(R,H),std(MR,0,.95,{side:THREE.DoubleSide}));vk.userData.kabuk=1;sc.add(vk);
  [.25,.5,.75].forEach(f=>{const r=lerp(R*.125,R*.93,f);const ps=[];for(let i=0;i<=96;i++){const a=i/96*2*PI;ps.push(V3(Math.cos(a)*r,volkanY(R,H,r)+.03,Math.sin(a)*r))}const l=cizgi(ps,"#6b2410",.55);vk.add(l)});
  {const ps=[];for(let i=0;i<=64;i++){const a=i/64*2*PI;ps.push(V3(Math.cos(a)*R*.1,H*.9+.02,Math.sin(a)*R*.1))}vk.add(cizgi(ps,"#3a1408",.9))}
  const zA=new THREE.Mesh(new THREE.CircleGeometry(9,64),std(ZM,0,.95));zA.rotation.x=-PI/2;zA.position.y=-.01;sc.add(zA);
  const mY=yazi("MARS",{boy:.5,renk:"#e0452a"});mY.position.set(-3.8,H+1.6,0);sc.add(mY);const oY=yazi("OLİMPOS DAĞI",{boy:.5,renk:"#16213a"});oY.position.set(0,H+1.1,0);sc.add(oY);
  const oH=olcu(V3(R+.4,0,0),V3(R+.4,H,0),"≈ 25 KM","#de8400",{boy:.8,yer:V3(-.2,H*.5+.9,0),cent:.3});sc.add(oH);const kH=cizgi([V3(.8,H,0),V3(R+.4,H,0)],"#de8400",.8,.15);sc.add(kH);
  const NL=260,lp=pts(NL,.32,false);sc.add(lp);const LP=lp.geometry.attributes.position.array,LC=lp.geometry.attributes.color.array;const LD=[];for(let i=0;i<NL;i++){LD.push([rnd()*2*PI,rnd()]);LC.set([.95,.38,.08],i*3)}
  const sN=spr("#ff6a1a",3,0);sN.position.set(0,H*.9+.2,0);sc.add(sN);
  const kY=yazi("KABUK SABİT",{boy:.42,renk:"#16213a"});kY.position.set(-3.6,.4,6.5);sc.add(kY);const sY=yazi("AYNI SICAK NOKTA",{boy:.42,renk:"#e0452a"});sY.position.set(2.6,H+.9,2.5);sc.add(sY);
  const gOk=okM("#1580bd",.07);gOk.rotation.z=-PI/2;gOk.position.set(4.6,H+2.4,1.5);sc.add(gOk);const gY=yazi("ZAYIF ÇEKİM",{boy:.38,renk:"#1580bd"});gY.position.set(4.6,H+2.9,1.5);sc.add(gY);
  // B: Everest kıyası (dağ yüksekliği 6 birim = 25 km)
  const BX=40,BH=6,EH=BH*8.849/25;const vB=new THREE.Mesh(volkanGeo(4.2,BH),std(MR,0,.95,{side:THREE.DoubleSide}));vB.userData.kabuk=1;vB.position.set(BX+3,0,-1.5);sc.add(vB);
  const zB=new THREE.Mesh(new THREE.BoxGeometry(18,.1,7),std("#c9ccd3",0,.8));zB.position.set(BX+1,-.05,0);sc.add(zB);
  const ev=[0,1,2].map(i=>{const m=everestM(EH);m.position.set(BX-2.2,i*EH,0);sc.add(m);return m});
  const eY=[0,1,2].map(i=>{const y=yazi("8.849 M",{boy:.5,renk:"#16213a"});y.position.set(BX-4.2,i*EH+EH*.5,.5);sc.add(y);return y});
  const vY=yazi("25 KM",{boy:.5,renk:"#de8400"});vY.position.set(BX+3,BH+.7,-1.5);sc.add(vY);const hB=cizgi([V3(BX-3.6,BH,0),V3(BX+3,BH,-1.5)],"#de8400",.9,.2);sc.add(hB);
  const evY=yazi("EVEREST",{boy:.4,renk:"#5d6679"});evY.position.set(BX-2.2,-.55,1);sc.add(evY);
  // C: maraton (1 km = 0,16 birim)
  const CX=80,KM=.16,ML=42.2*KM;const yol=new THREE.Mesh(new THREE.BoxGeometry(1,.06,.7),std("#5d6679",0,.8));sc.add(yol);
  const zC=new THREE.Mesh(new THREE.BoxGeometry(10,.08,4),std("#e3e6ec",0,.8));zC.position.set(CX,-.05,0);sc.add(zC);
  const ks=kisiM({giy:"#e0452a"});ks.scale.setScalar(.55);sc.add(ks);const mY2=yazi("MARATON 42,2 KM",{boy:.36,renk:"#16213a"});mY2.position.set(CX,-.55,1);sc.add(mY2);
  const ks2=new THREE.Mesh(new THREE.BoxGeometry(.5,1,.5),std("#c8562a",0,.8));sc.add(ks2);const k2Y=yazi("25 KM",{boy:.4,renk:"#de8400"});sc.add(k2Y);
  // D: genişlik (1 km = 0,01 birim), üstten
  const DX=120;const vD=new THREE.Mesh(volkanGeo(2.75,.35),std(MR,0,.95,{side:THREE.DoubleSide}));vD.userData.kabuk=1;vD.position.set(DX,0,-1.2);sc.add(vD);
  const zD=new THREE.Mesh(new THREE.BoxGeometry(9,.08,8),std(ZM,0,.95));zD.position.set(DX,-.05,0);sc.add(zD);
  const oD=olcu(V3(DX-2.75,.45,-1.2),V3(DX+2.75,.45,-1.2),"≈ 550 KM","#de8400",{boy:.6,yer:V3(0,.55,-.6),n:V3(0,1,0),cent:.2});sc.add(oD);
  const yD=new THREE.Mesh(new THREE.BoxGeometry(4.5,.05,.3),std("#5d6679",0,.8));yD.position.set(DX-.5,.03,2.4);sc.add(yD);const ar=araba();ar.scale.setScalar(.45);sc.add(ar);
  const yDY=yazi("İSTANBUL–ANKARA ≈ 450 KM",{boy:.34,renk:"#16213a"});yDY.position.set(DX-.5,.1,3.3);sc.add(yDY);
  // E: eğim 5°
  const EX=160,EA=5*PI/180,EL=10;const ym=new THREE.Mesh(new THREE.BoxGeometry(EL,.3,3),std(MR,0,.95));ym.position.set(EX,EL/2*Math.sin(EA)-.15,0);ym.rotation.z=EA;sc.add(ym);
  const zE=new THREE.Mesh(new THREE.BoxGeometry(14,.08,4),std(ZM,0,.95));zE.position.set(EX,-.36,0);sc.add(zE);
  const yat=cizgi([V3(EX-EL/2,0,1.6),V3(EX+EL/2,0,1.6)],"#1580bd",.9,.2);sc.add(yat);const ay=yayOk(3.2,0,EA*1.0,"#de8400");ay.rotation.x=PI/2;ay.position.set(EX-EL/2,0,1.6);sc.add(ay);
  const aY=yazi("≈ 5°",{boy:.55,renk:"#de8400"});aY.position.set(EX-EL/2+4.1,.45,1.6);sc.add(aY);const ke=kisiM({giy:"#1580bd"});ke.scale.setScalar(.7);sc.add(ke);
  const P={dag:{t:V3(0,1.2,0),d:31,w:PI/2+.25,p:.3,ky:.105},olc:{t:V3(1.2,1.4,0),d:30,w:PI/2+.1,p:.2,ky:.105},yak:{t:V3(0,1.2,0),d:28,w:PI/2+.35,p:.5,ky:.105},
    kiy:{t:V3(BX+.6,3.2,0),d:25,w:PI/2+.05,p:.08,ky:.105},mar:{t:V3(CX,1.4,0),d:17,w:PI/2+.08,p:.16,ky:.105},gen:{t:V3(DX,0,.6),d:21,w:PI/2,p:1.05,ky:.105},egim:{t:V3(EX,1,0),d:23,w:PI/2+.06,p:.12,ky:.105}};
  const MP={soru:"dag",yukseklik:"olc",everest:"kiy",hesap:"kiy",maraton:"mar",genislik:"gen",egim:"egim",neden:"yak",son:"dag"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"dag"];orb(tq,A.t,A.d,A.w+(u||0)*.06,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const av=["soru","yukseklik","neden","son"].includes(mod);vk.visible=zA.visible=mY.visible=oY.visible=av;oY.material.opacity=mod==="soru"?sm(.3,.55,u):1;
    oH.visible=kH.visible=mod==="yukseklik"||mod==="son";oH.ilerle(mod==="yukseklik"?sm(.2,.7,u):(mod==="son"?1:0));kH.material.opacity=sm(.1,.3,mod==="son"?1:u)*.8;
    const nv=mod==="neden";lp.visible=sN.visible=kY.visible=sY.visible=gOk.visible=gY.visible=nv;oY.visible=av&&!nv;
    if(nv){for(let i=0;i<NL;i++){const[a,ph]=LD[i];const f=(t*.12+ph)%1;const r=lerp(R*.13,R*.96,f);LP.set([Math.cos(a)*r,volkanY(R,H,r)+.08,Math.sin(a)*r],i*3);const k=1-f*.6;LC.set([.95*k,.38*k,.08],i*3)}lp.geometry.attributes.position.needsUpdate=lp.geometry.attributes.color.needsUpdate=true;
      sN.material.opacity=.6+.3*Math.sin(t*4);sY.material.opacity=sm(.1,.3,u);kY.material.opacity=sm(.15,.35,u);gOk.boy(1.3*eio(sm(.6,.8,u)));gY.material.opacity=sm(.6,.8,u)}
    const bv=mod==="everest"||mod==="hesap";vB.visible=zB.visible=vY.visible=hB.visible=evY.visible=bv;
    ev.forEach((m,i)=>{let f=0;if(mod==="everest")f=i===0?eob(sm(.15,.45,u)):0;else if(mod==="hesap")f=i===0?1:eob(sm(.15+(i-1)*.25,.35+(i-1)*.25,u));m.visible=bv&&f>0;m.scale.set(1,Math.max(.01,f),1);eY[i].visible=m.visible;eY[i].material.opacity=sm(.6,1,f)});
    hB.material.opacity=mod==="hesap"?.9*sm(.6,.8,u):0;
    const cv=mod==="maraton";yol.visible=zC.visible=ks.visible=mY2.visible=ks2.visible=k2Y.visible=cv;const yl=ML*eio(sm(.05,.45,u))+.01;yol.scale.x=yl;yol.position.set(CX-ML/2+yl/2,.03,.9);
    ks.position.set(CX-ML/2+yl,.06,.9);ks.rotation.y=PI/2;const kh=25*KM*eio(sm(.45,.8,u))+.01;ks2.scale.y=kh;ks2.position.set(CX-ML/2+.3,kh/2,-.6);k2Y.position.set(CX-ML/2+1.5,kh+.3,-.6);k2Y.material.opacity=sm(.7,.85,u);mY2.material.opacity=sm(.3,.45,u);
    const dv=mod==="genislik";vD.visible=zD.visible=oD.visible=yD.visible=ar.visible=yDY.visible=dv;oD.ilerle(dv?sm(.1,.5,u):0);ar.position.set(DX-2.75+4.5*eio(sm(.5,.95,u)),.03,2.4);yDY.material.opacity=sm(.55,.7,u);
    const ev2=mod==="egim";ym.visible=zE.visible=yat.visible=ay.visible=aY.visible=ke.visible=ev2;aY.material.opacity=sm(.25,.45,u);
    const kx=lerp(-EL/2+1,EL/2-1.5,(t*.06)%1);ke.position.set(EX+kx*Math.cos(EA),(kx+EL/2)*Math.sin(EA),0);ke.rotation.set(0,PI/2,0);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>12?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- MİKRO: mikrodalga fırınla ışık hızı (OpenLearn / Arizona OSC: 2.450 MHz, eriyen noktalar ≈ 6 cm = λ/2 → λ ≈ 12 cm → ≈ 294.000 km/sn; NIST c = 299.792.458 m/s; FDA: su molekülleri titrer) ---------- */
function firinM(){const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.BoxGeometry(3.2,1.9,2.2),std("#e9ecf0",.2,.45));gv.position.y=.95;g.add(gv);
  const ic=new THREE.Mesh(new THREE.BoxGeometry(2.1,1.45,.02),new THREE.MeshBasicMaterial({color:L("#ffe7a0")}));ic.position.set(-.45,.95,1.1);ic.userData.kabuk=1;g.add(ic);
  const cam1=new THREE.Mesh(new THREE.BoxGeometry(2.1,1.45,.04),new THREE.MeshStandardMaterial({color:L("#1b2233"),transparent:true,opacity:.35,roughness:.1}));cam1.position.set(-.45,.95,1.13);g.add(cam1);
  const pn=new THREE.Mesh(new THREE.BoxGeometry(.7,1.7,.05),std("#c9ccd3",.3,.5));pn.position.set(1.2,.95,1.12);g.add(pn);
  const ek=new THREE.Mesh(new THREE.BoxGeometry(.5,.22,.02),bas("#1b2233"));ek.position.set(1.2,1.55,1.15);g.add(ek);
  for(let i=0;i<6;i++){const b=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.04,12),std("#5d6679",.2,.5));b.rotation.x=PI/2;b.position.set(1.08+(i%2)*.24,1.2-Math.floor(i/2)*.25,1.15);g.add(b)}
  const tb=new THREE.Mesh(new THREE.CylinderGeometry(.75,.75,.05,40),new THREE.MeshStandardMaterial({color:L("#cfe3ef"),transparent:true,opacity:.8,roughness:.1}));tb.position.set(-.45,.3,.2);g.add(tb);
  const ta=new THREE.Mesh(new THREE.BoxGeometry(.4,.25,.4),std("#de8400",0,.6));ta.position.set(-.45,.45,.2);g.add(ta);g.tabla=tb;g.yemek=ta;g.ic=ic;return g}
function suM(){const g=new THREE.Group();const o=new THREE.Mesh(new THREE.SphereGeometry(.26,20,14),std("#e0452a",0,.5));g.add(o);
  const a=104.5/2*PI/180;[-1,1].forEach(s=>{const h=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),std("#f7f8fa",0,.5));h.position.set(Math.sin(a)*s*.34,-Math.cos(a)*.34,0);g.add(h)});return g}
S.mikro=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  // A: fırın + dalga
  const tz=new THREE.Mesh(new THREE.BoxGeometry(5,.2,3),std("#c9ccd3",0,.7));tz.position.set(0,.9,0);sc.add(tz);const tA=new THREE.Mesh(new THREE.BoxGeometry(4.6,.8,2.6),std("#e3e6ec",0,.7));tA.position.set(0,.4,0);sc.add(tA);
  const fr=firinM();fr.position.set(0,1,0);sc.add(fr);const fY=yazi("2.450 MHz",{boy:.32,renk:"#de8400"});fY.position.set(1.5,3.25,1.2);sc.add(fY);
  const NW=90,WB=[];for(let i=0;i<NW;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.055,8,6),bas("#1580bd"));m.userData.kabuk=1;sc.add(m);WB.push(m)}
  // B: su molekülleri
  const BX=40,mol=[];for(let i=0;i<12;i++){const m=suM();m.position.set(BX-2.2+(i%4)*1.45,.9+Math.floor(i/4)*1.15,(i%2)*.4);sc.add(m);mol.push([m,rnd()*6])}
  const bY=yazi("SU MOLEKÜLLERİ",{boy:.4,renk:"#16213a"});bY.position.set(BX,-.55,1);sc.add(bY);const isY=yazi("ISI",{boy:.55,renk:"#e0452a"});isY.position.set(BX+3.4,3.3,0);sc.add(isY);
  const ih=[0,1,2,3].map(i=>{const r=new THREE.Mesh(new THREE.TorusGeometry(.5,.04,6,40),bas("#e06a10",{transparent:true,opacity:0}));r.userData.kabuk=1;r.rotation.x=PI/2;sc.add(r);return r});
  const fOk=okM("#1580bd",.06);fOk.position.set(BX,.0,1.4);sc.add(fOk);
  // C: fırın içi (yakın), çikolata; 1 birim = 3 cm
  const CX=80;const zm=new THREE.Mesh(new THREE.BoxGeometry(9,.1,4.4),std("#d9dde5",.1,.6));zm.position.set(CX,-.05,0);sc.add(zm);
  const ar=new THREE.Mesh(new THREE.BoxGeometry(9,3.6,.1),std("#e9ecf0",.1,.6));ar.position.set(CX,1.75,-2.2);sc.add(ar);
  const tC=new THREE.Mesh(new THREE.CylinderGeometry(1.9,1.9,.08,48),new THREE.MeshStandardMaterial({color:L("#cfe3ef"),transparent:true,opacity:.8,roughness:.1}));sc.add(tC);
  const ck=new THREE.Group();const cg=new THREE.Mesh(new THREE.BoxGeometry(7.6,.22,2.2),std("#5a3520",0,.6));cg.position.y=.11;ck.add(cg);
  for(let i=1;i<8;i++){const l=new THREE.Mesh(new THREE.BoxGeometry(.04,.03,2.2),bas("#3e2414"));l.position.set(-3.8+i*.95,.235,0);l.userData.kabuk=1;ck.add(l)}sc.add(ck);
  const SX=[-3,-1,1,3];const sp=SX.map(x=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.42,.42,.04,28),bas("#e8b070"));m.userData.kabuk=1;m.position.set(CX+x,.25,0);sc.add(m);return m});
  const o6=olcu(V3(CX-1,.3,1.5),V3(CX+1,.3,1.5),"≈ 6 CM","#de8400",{boy:.42,yer:V3(0,.45,0),n:V3(0,1,0),cent:.2});sc.add(o6);
  const o12=olcu(V3(CX-3,2.6,0),V3(CX+1,2.6,0),"12 CM","#1580bd",{boy:.42,yer:V3(0,.45,0),cent:.2});sc.add(o12);
  const NS=120,SB=[];for(let i=0;i<NS;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.05,8,6),bas("#1580bd"));m.userData.kabuk=1;sc.add(m);SB.push(m)}
  const fC=yazi("c = λ × f",{boy:.5,renk:"#16213a"});fC.position.set(CX,-.6,2);sc.add(fC);
  // D: hız sütunları (1 birim = 50.000 km/sn)
  const DX=120;const sB=[[294000,"#de8400","MUTFAK"],[299792,"#1580bd","GERÇEK"]].map(([v,h,ad],i)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1.2,1,1.2),std(h,0,.6));sc.add(m);const y=yazi(ad,{boy:.38,renk:"#16213a"});y.position.set(DX-1+i*2,-.45,.9);sc.add(y);
    const d=dyazi({boy:.42,renk:h,gen:9});sc.add(d);return{m,y,d,v,x:DX-1+i*2}});
  const zD=new THREE.Mesh(new THREE.BoxGeometry(6,.08,3),std("#c9ccd3",0,.8));zD.position.set(DX,-.04,0);sc.add(zD);const fD=yazi("FARK ≈ %2",{boy:.45,renk:"#e0452a"});fD.position.set(DX,4.4,0);sc.add(fD);
  const P={firin:{t:V3(0,2,0),d:13,w:PI/2+.3,p:.18,ky:.105},dalga:{t:V3(0,2.5,0),d:15,w:PI/2+.12,p:.12,ky:.105},su:{t:V3(BX+.4,1.9,0),d:16,w:PI/2+.1,p:.12,ky:.105},
    ic:{t:V3(CX,.4,0),d:19,w:PI/2,p:.6,ky:.105},ic2:{t:V3(CX,1.1,0),d:19,w:PI/2+.05,p:.3,ky:.105},hiz:{t:V3(DX,2.3,0),d:19,w:PI/2+.1,p:.12,ky:.105}};
  const MP={soru:"firin",frekans:"dalga",su:"su",deney:"ic",nokta:"ic",dalga:"ic2",hesap:"ic2",gercek:"hiz",son:"firin"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"firin"];orb(tq,A.t,A.d,A.w+(u||0)*.06,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const av=mod==="soru"||mod==="frekans"||mod==="son";fr.visible=tz.visible=tA.visible=fY.visible=av;fr.tabla.rotation.y=t*.8;fr.yemek.rotation.y=t*.8;fY.material.opacity=mod==="frekans"?sm(.1,.3,u):(mod==="son"?1:0);
    const wv=mod==="frekans";WB.forEach((m,i)=>{const x=-3+i/(NW-1)*6;m.visible=wv;m.position.set(x,3.9+.4*Math.sin(x*2.6-t*9),1.3);m.scale.setScalar(wv?sm(0,.2,u-i/NW*.2):1)});
    const bv=mod==="su";bY.visible=isY.visible=fOk.visible=bv;mol.forEach(([m,ph],i)=>{m.visible=bv;const s=Math.sin(t*14+ph);m.rotation.set(.3,ph,s*.7);m.position.y=.9+Math.floor(i/4)*1.15+Math.sin(t*23+ph)*.04});
    fOk.scale.x=Math.sin(t*14)>0?1:-1;fOk.boy(1.4);fOk.position.x=BX-.7*fOk.scale.x;isY.material.opacity=sm(.4,.6,u);
    ih.forEach((r,i)=>{r.visible=bv;const f=(t*.5+i/4)%1;r.position.set(BX+3.4,1+f*2,0);r.scale.setScalar(.6+f);r.material.opacity=bv?(1-f)*.8*sm(.3,.5,u):0});
    const cvv=["deney","nokta","dalga","hesap"].includes(mod);zm.visible=ar.visible=cvv;
    const tbK=mod==="deney"?eio(sm(.05,.45,u)):1;tC.visible=cvv&&tbK<.99;tC.position.set(CX,.04+tbK*3,tbK*3);
    const ckK=mod==="deney"?eio(sm(.5,.9,u)):1;ck.visible=cvv&&ckK>0;ck.position.set(CX,0,lerp(4,0,ckK));
    sp.forEach((m,i)=>{const f=mod==="nokta"?eob(sm(.1+i*.08,.35+i*.08,u)):(mod==="dalga"||mod==="hesap"?1:0);m.visible=cvv&&f>0;m.scale.set(Math.max(.01,f),1,Math.max(.01,f)*.9)});
    o6.visible=mod==="nokta";o6.ilerle(mod==="nokta"?sm(.3,.6,u):0);o12.visible=mod==="dalga";o12.ilerle(mod==="dalga"?sm(.3,.6,u):0);
    const sv=mod==="dalga"||mod==="hesap";SB.forEach((m,i)=>{const x=-3.8+i/(NS-1)*7.6;m.visible=sv;const y=mod==="dalga"?Math.abs(Math.sin((x+3)*PI/2+PI/2))*Math.abs(Math.cos(t*5))*1.0*sm(.05,.3,u):.7*Math.sin((x+3)*PI/2-t*6)*sm(0,.2,u);
      m.position.set(CX+x,1.3+(mod==="dalga"?Math.sin((x+3)*PI/2+PI/2)*Math.cos(t*5)*sm(.05,.3,u):y),0)});fC.visible=mod==="hesap";fC.material.opacity=sm(.2,.4,u);
    const dv=mod==="gercek";zD.visible=fD.visible=dv;sB.forEach((b,i)=>{const f=dv?eio(sm(.05+i*.2,.45+i*.2,u)):0;const h=b.v/100000*f+.01;b.m.visible=b.y.visible=b.d.visible=dv;b.m.scale.y=h;b.m.position.set(b.x,h/2,0);b.d.position.set(b.x,h+.45,0);b.y.position.set(b.x,h+1.05,0);b.d.set(Math.round(b.v*f).toLocaleString("tr-TR"))});fD.material.opacity=sm(.75,.9,u);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>12?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- URANÜS: bir kış kaç yıl sürer? (NASA: eğiklik 97,77°, yıl ≈ 84 Dünya yılı = 30.687 gün, gün ≈ 17 sa, 21 yıllık karanlık kış) ---------- */
function uranusM(r){const g=new THREE.Group();const tilt=new THREE.Group();g.add(tilt);tilt.rotation.z=-97.77*PI/180;
  const spin=new THREE.Group();tilt.add(spin);
  const s=new THREE.Mesh(new THREE.SphereGeometry(r,48,32),std("#8fd8e3",0,.75));spin.add(s);
  [-.5,0,.5].forEach(la=>{const m=new THREE.Mesh(new THREE.TorusGeometry(r*Math.cos(la)*1.004,r*.014,6,72),bas("#5aaebe"));m.rotation.x=PI/2;m.position.y=r*Math.sin(la);m.userData.kabuk=1;spin.add(m)});
  const lek=new THREE.Mesh(new THREE.SphereGeometry(r*.13,16,12),bas("#1580bd"));lek.position.set(r*.97,r*.22,0);lek.userData.kabuk=1;spin.add(lek);
  const ax=new THREE.Mesh(new THREE.CylinderGeometry(r*.035,r*.035,r*2.9,10),bas("#16213a"));ax.userData.kabuk=1;tilt.add(ax);
  const np=new THREE.Mesh(new THREE.SphereGeometry(r*.14,16,12),bas("#e0452a"));np.position.y=r*1.45;np.userData.kabuk=1;tilt.add(np);
  const hk=new THREE.Mesh(new THREE.RingGeometry(r*1.42,r*1.5,96),bas("#7a8699",{side:THREE.DoubleSide,transparent:true,opacity:.85}));hk.rotation.x=PI/2;hk.userData.kabuk=1;tilt.add(hk);
  const ge=new THREE.Mesh(new THREE.SphereGeometry(r*1.012,48,24,0,2*PI,0,PI/2),new THREE.MeshBasicMaterial({color:L("#1b2233"),transparent:true,opacity:.62,depthWrite:false}));ge.userData.kabuk=1;ge.visible=false;g.add(ge);
  g.ayar=(t,hz)=>{spin.rotation.y=t*hz};g.gece=d=>{ge.visible=!!d;if(d)ge.quaternion.setFromUnitVectors(V3(0,1,0),d.clone().normalize())};g.R=r;return g}
function yayCiz(r,a0,a1,h,n=40){const ps=[];for(let i=0;i<=n;i++){const a=lerp(a0,a1,i/n);ps.push(V3(Math.sin(a)*r,Math.cos(a)*r,0))}return cizgi(ps,h,1)}
S.uranus=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.75));const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(6,5,9);sc.add(dl);
  const UR=2.4,U=uranusM(UR);sc.add(U);
  const uY=yazi("URANÜS",{boy:.62,renk:"#1580bd"});uY.position.set(0,-UR-1.6,1);sc.add(uY);
  // eğiklik: Dünya 23° / Uranüs 98°
  const EX=-6.5,ER=1.2;const eG=new THREE.Group();eG.position.x=EX;sc.add(eG);const eT=new THREE.Group();eT.rotation.z=-23.4*PI/180;eG.add(eT);const e=dunya(ER);eT.add(e);
  const eAx=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,ER*2.9,10),bas("#16213a"));eAx.userData.kabuk=1;eT.add(eAx);const eNp=new THREE.Mesh(new THREE.SphereGeometry(.16,12,10),bas("#e0452a"));eNp.position.y=ER*1.45;eNp.userData.kabuk=1;eT.add(eNp);
  const eY=yazi("DÜNYA",{boy:.55,renk:"#1580bd"});eY.position.set(EX,-UR-1.6,1);sc.add(eY);
  const dik=[EX,0].map((x,i)=>{const l=cizgi([V3(x,-(i?UR:ER)*1.75,0),V3(x,(i?UR:ER)*1.75,0)],"#9aa3b5",1,.18);sc.add(l);return l});
  const yE=yayCiz(ER*1.25,0,23.4*PI/180,"#de8400");yE.position.set(EX,0,.2);sc.add(yE);const yU=yayCiz(UR*1.2,0,97.77*PI/180,"#e0452a");yU.position.set(0,0,.2);sc.add(yU);
  const dE=yazi("23°",{boy:.75,renk:"#de8400"});dE.position.set(EX+.9,ER*1.95,1);sc.add(dE);const dU=yazi("98°",{boy:.95,renk:"#e0452a"});dU.position.set(UR*1.0,UR*1.35,1);sc.add(dU);
  // üstten yörünge
  const OX=200,RO=10;const sn=gunes(1.3);sn.position.set(OX,0,0);sc.add(sn);const gY=yazi("GÜNEŞ",{boy:1.1,renk:"#de8400"});gY.position.set(OX,0,2.8);sc.add(gY);
  const yr=[];for(let i=0;i<=160;i++){const a=i/160*2*PI;yr.push(V3(OX+Math.cos(a)*RO,0,-Math.sin(a)*RO))}const yol=cizgi(yr,"#1580bd",.6,.5);sc.add(yol);
  const pos=a=>V3(OX+Math.cos(a)*RO,0,-Math.sin(a)*RO);const A0=PI;const aY=y=>A0+2*PI*y/84;
  const arcP=(y0,y1,n)=>{const p=[];for(let i=0;i<=n;i++)p.push(pos(aY(lerp(y0,y1,i/n))));return p};
  const iz=tup(arcP(0,84,120),.16,"#de8400");sc.add(iz);
  const MV=[["YAZ","#de8400"],["SONBAHAR","#b06a2a"],["KIŞ","#1580bd"],["İLKBAHAR","#13a35a"]].map(([ad,h],i)=>{const tb=tup(arcP(i*21+.6,(i+1)*21-.6,40),.32,h);sc.add(tb);
    const m=pos(aY(i*21+10.5)).sub(V3(OX,0,0)).multiplyScalar(.6).add(V3(OX,0,0));const y1=yazi(ad,{boy:1.15,renk:h});y1.position.copy(m).add(V3(0,0,-.55));sc.add(y1);const y2=yazi("21 YIL",{boy:1.15,renk:"#16213a"});y2.position.copy(m).add(V3(0,0,.85));sc.add(y2);return{tb,y1,y2}});
  const UO=uranusM(.9);sc.add(UO);const yilY=dyazi({boy:1.9,renk:"#de8400",gen:10});yilY.position.set(OX,0,-RO-2.6);sc.add(yilY);
  const isn=[];for(let i=0;i<5;i++){const l=serit(V3(0,0,0),V3(0,1,0),.04,bas("#f0a020",{transparent:true,opacity:.9}));l.userData.kabuk=1;sc.add(l);isn.push(l)}
  const kG=yazi("☀ 21 YIL GÜNDÜZ",{boy:.27,renk:"#de8400"});sc.add(kG);const kK=yazi("21 YIL KIŞ ☾",{boy:.27,renk:"#1580bd"});sc.add(kK);
  // bebek / yaş
  const BX=-200;const ks=kisiM({giy:"#1580bd"});ks.position.set(BX-.6,0,0);sc.add(ks);const zm=new THREE.Mesh(new THREE.BoxGeometry(5,.1,2.4),std("#c9ccd3",0,.8));zm.position.set(BX,-.05,0);
  const yasY=dyazi({boy:.62,renk:"#de8400",gen:10});yasY.position.set(BX+.3,2.55,0);sc.add(yasY);
  const pas=new THREE.Group();const p1=new THREE.Mesh(new THREE.CylinderGeometry(.45,.45,.38,32),std("#f2c46b",0,.6));p1.position.y=.19;pas.add(p1);const p2=new THREE.Mesh(new THREE.CylinderGeometry(.47,.47,.07,32),std("#ffffff",0,.6));p2.position.y=.38;pas.add(p2);
  const mum=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,.28,8),bas("#e0452a"));mum.position.y=.55;pas.add(mum);const al=spr("#ffb04a",.3,.9);al.position.y=.75;pas.add(al);pas.position.set(BX+1.1,0,.3);sc.add(pas);
  const mY=new THREE.Group();mY.position.set(BX+1.1,1.4,0);sc.add(mY);const mR=.62;const mo=[];for(let i=0;i<=64;i++){const a=i/64*2*PI;mo.push(V3(Math.cos(a)*mR,Math.sin(a)*mR,0))}mY.add(cizgi(mo,"#9aa3b5",1,.06));
  const mS=new THREE.Mesh(new THREE.SphereGeometry(.13,16,12),bas("#e0452a"));mS.userData.kabuk=1;mY.add(mS);const mU=new THREE.Mesh(new THREE.SphereGeometry(.12,16,12),std("#8fd8e3",0,.7));mY.add(mU);
  const mI=[];for(let i=0;i<=40;i++)mI.push(V3(0,0,0));const mT=cizgi(mI,"#de8400",1);mY.add(mT);
  const etB=yazi("1 URANÜS YILI",{boy:.26,renk:"#16213a"});etB.position.set(BX+1.1,.5,0);sc.add(etB);const etK=yazi("KIŞ → İLK BAHAR",{boy:.26,renk:"#1580bd"});etK.position.set(BX+1.1,.5,0);sc.add(etK);
  // gün: 17 saat
  const kd=kadranM("#e0452a");kd.scale.setScalar(1.3);kd.position.set(5.6,.2,0);sc.add(kd);const sY=dyazi({boy:.75,renk:"#e0452a",gen:8});sY.position.set(5.6,2.05,0);sc.add(sY);
  const P={yakin:{t:V3(0,.1,0),d:20,w:PI/2+.38,p:.16,ky:.105},uzak:{t:V3(0,.1,0),d:24,w:PI/2+.38,p:.16,ky:.1},egim:{t:V3(-2.6,.2,0),d:24,w:PI/2,p:.06,ky:.105},ust:{t:V3(OX,0,0),d:50,w:PI/2,p:.78,ky:.09},
    kis:{t:V3(OX-RO,0,0),d:9,w:PI/2+.12,p:.22,ky:.105},bebek:{t:V3(BX+.3,1.25,0),d:10.5,w:PI/2,p:.12,ky:.105},gun:{t:V3(2.3,.1,0),d:22,w:PI/2+.12,p:.1,ky:.105}};
  const MP={soru:"yakin",egim:"egim",yil:"ust",bebek:"bebek",mevsim:"ust",kis:"kis",kiyas:"bebek",gun:"gun",son:"uzak"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"yakin"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;sn.ayar(t,1);
    U.ayar(t,mod==="gun"?2.2:.35);e.ayar(t,{rot:2});eT.rotation.y=0;
    const ev=mod==="egim";[eG,eY,yE,dE].forEach(x=>x.visible=ev);dik.forEach(l=>{l.visible=ev});yU.visible=dU.visible=ev;
    yE.ilerle(ev?sm(.15,.4,u):0);yU.ilerle(ev?sm(.55,.85,u):0);dE.material.opacity=sm(.3,.42,u);dU.material.opacity=sm(.75,.88,u);
    uY.visible=mod==="soru"||ev;
    // yörünge
    let yil=0;if(mod==="yil")yil=84*eio(sm(.08,.9,u));else if(mod==="mevsim")yil=84*sm(.15,.95,u);
    const ov=["yil","mevsim","kis"].includes(mod);UO.visible=ov;UO.ayar(t,.6);const up=pos(aY(yil));UO.position.copy(up);UO.gece(mod==="kis"?V3(-1,0,0):null);
    iz.visible=mod==="yil";iz.ilerle(yil/84);yilY.visible=mod==="yil";yilY.set(Math.round(yil)+" YIL");
    MV.forEach((m,i)=>{const f=mod==="mevsim"?sm(.15+i*.2,.3+i*.2,u):0;m.tb.visible=m.y1.visible=m.y2.visible=f>0;m.tb.ilerle(f);m.y1.material.opacity=m.y2.material.opacity=f});
    const kv=mod==="kis";isn.forEach((l,i)=>{l.visible=kv;const y=(i-2)*.38;const x0=up.x+1.15;const L0=lerp(0,3.2,eo(sm(.0+i*.05,.35+i*.05,u)));segAyar(l,V3(x0+3.4-L0,y,.2),V3(x0+3.4,y,.2))});
    kG.visible=kK.visible=kv;kG.position.copy(up).add(V3(.75,1.2,0));kK.position.copy(up).add(V3(-.75,-1.2,0));kG.material.opacity=sm(.08,.2,u);kK.material.opacity=sm(.5,.62,u);
    // bebek / kıyas
    const bv=mod==="bebek"||mod==="kiyas";[ks,yasY,mY].forEach(x=>x.visible=bv);pas.visible=mod==="bebek"&&u>.72;etB.visible=mod==="bebek";etK.visible=mod==="kiyas";
    const yas=mod==="bebek"?84*eio(sm(.08,.75,u)):(mod==="kiyas"?21*eio(sm(.1,.75,u)):0);ks.scale.setScalar(lerp(.32,1,eo(cl(yas/21))));ks.poz(0,mod==="bebek"&&u>.75?.6:0);
    yasY.set(Math.round(yas)+" YAŞ");const fr=yas/84;const ma=PI/2-2*PI*fr;mU.position.set(Math.cos(ma)*mR,Math.sin(ma)*mR,0);
    const mp=mT.geometry.attributes.position.array;for(let i=0;i<=40;i++){const a=PI/2-2*PI*fr*i/40;mp[i*3]=Math.cos(a)*mR;mp[i*3+1]=Math.sin(a)*mR;mp[i*3+2]=0}mT.geometry.attributes.position.needsUpdate=true;
    mT.material.color=L(mod==="kiyas"?"#1580bd":"#de8400");mS.position.set(mR+.0,0,0);mS.visible=false;
    // gün
    const gv=mod==="gun";kd.visible=sY.visible=gv;const sa=gv?17*eio(sm(.1,.7,u)):0;kd.ibre(2*PI*sa/12);sY.set(Math.round(sa)+" SA");
    U.visible=!ov&&!bv;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>30?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- WATT: sen kaç vatlık bir makinesin? (FDA: 2.000 kcal/gün genel ölçü; USGS: 1 kcal = 4.184 J → ≈ 97 W ≈ 2,3 kWh/gün ≈ 120 telefon; 50 kişi ≈ 4.850 W > 2 su ısıtıcısı) ---------- */
function besinEtiketM(){const c=document.createElement("canvas");c.width=512;c.height=720;const x=c.getContext("2d");x.fillStyle="#ffffff";x.fillRect(0,0,512,720);x.strokeStyle="#1b2233";x.lineWidth=10;x.strokeRect(14,14,484,692);
  x.fillStyle="#1b2233";x.font='700 50px "Space Mono"';x.fillText("BESİN",40,100);x.fillText("DEĞERLERİ",40,158);x.fillRect(40,186,432,14);
  x.font='700 38px "Space Mono"';x.fillText("ENERJİ",40,262);x.fillStyle="#de8400";x.font='700 96px "Space Mono"';x.fillText("2.000",40,372);x.font='700 44px "Space Mono"';x.fillText("kcal / GÜN",40,436);
  x.fillStyle="#1b2233";x.fillRect(40,476,432,6);x.font='400 32px "Space Mono"';["Yağ","Karbonhidrat","Protein"].forEach((s,i)=>{x.fillText(s,40,540+i*54);x.fillRect(330,530+i*54,140,4)});
  const tx=new THREE.CanvasTexture(c);tx.encoding=THREE.sRGBEncoding;const w=std("#ffffff",0,.6);return new THREE.Mesh(new THREE.BoxGeometry(1.6,2.25,.05),[w,w,w,w,new THREE.MeshBasicMaterial({map:tx}),w])}
S.watt=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const ks=kisiM({giy:"#1580bd"});ks.scale.setScalar(1.5);sc.add(ks);
  const HR=[];for(let i=0;i<3;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(1,.025,6,64),bas("#e06a10",{transparent:true,opacity:0}));m.rotation.x=PI/2;m.userData.kabuk=1;sc.add(m);HR.push(m)}
  const qY=yazi("? W",{boy:.9,renk:"#e0452a"});qY.position.set(1.15,3.0,.5);sc.add(qY);
  const wY=dyazi({boy:.8,renk:"#de8400",gen:8});wY.position.set(1.15,3.05,.5);sc.add(wY);
  // ampul (direk üstünde)
  const BXp=2.3,BY=1.1;const dr=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,BY,10),std("#9aa3b5",.6,.4));dr.position.set(BXp,BY/2,0);sc.add(dr);const ta=new THREE.Mesh(new THREE.CylinderGeometry(.45,.5,.1,24),std("#3a4152",0,.6));ta.position.set(BXp,.05,0);sc.add(ta);
  const am=akkorM();am.scale.setScalar(1.3);am.position.set(BXp,BY+.13,0);sc.add(am);const pa=spr("#ffd45a",2.4,0);pa.position.set(BXp,BY+.13+.72*1.3,0);sc.add(pa);
  const aY=yazi("100 W",{boy:.42,renk:"#de8400"});aY.position.set(BXp+.2,2.85,.4);sc.add(aY);
  // sol: etiket / J sütunu / kadran / kWh sütunu
  const SX=-2.1;const et=besinEtiketM();et.position.set(SX,1.45,0);sc.add(et);
  const jS=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.9),std("#de8400",0,.5));sc.add(jS);const jY=dyazi({boy:.42,renk:"#de8400",gen:14});sc.add(jY);
  const kS=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.9),std("#13a35a",0,.5));sc.add(kS);const kY=dyazi({boy:.48,renk:"#13a35a",gen:10});sc.add(kY);
  const kd=kadranM("#e0452a");kd.scale.setScalar(.85);kd.position.set(SX,1.75,0);sc.add(kd);const kdY=yazi("86.400 SN",{boy:.34,renk:"#16213a"});kdY.position.set(SX,.55,.3);sc.add(kdY);
  // telefonlar
  const TX=40,tB=ekranTex(),tD=ekranTex();tB.ciz(.04,"");tD.ciz(1,"");const TEL=[];for(let i=0;i<120;i++){const p=telefon({tex:tB});p.scale.setScalar(.3);const cI=i%15,r=Math.floor(i/15);p.position.set(TX+(cI-7)*.3,3.9-r*.5,0);sc.add(p);TEL.push(p)}
  const tY=dyazi({boy:.48,renk:"#13a35a",gen:12});tY.position.set(TX,4.55,0);sc.add(tY);
  // sınıf: 50 kişi + 2 su ısıtıcısı
  const CX=80,KL=[];for(let i=0;i<50;i++){const k=kisiM({giy:["#1580bd","#de8400","#13a35a","#e0452a","#5d6679"][i%5]});k.scale.setScalar(.5);k.position.set(CX-2.25+(i%10)*.5,0,-1.4+Math.floor(i/10)*.62);sc.add(k);KL.push(k)}
  const HC=[];for(let i=0;i<3;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(1,.03,6,64),bas("#e06a10",{transparent:true,opacity:0}));m.rotation.x=PI/2;m.userData.kabuk=1;sc.add(m);HC.push(m)}
  const ma=new THREE.Mesh(new THREE.BoxGeometry(2.0,.8,1),std("#c9ccd3",0,.7));ma.position.set(CX+3.25,.4,.6);sc.add(ma);
  const CY=[0,1].map(i=>{const k=caydanlik();k.scale.setScalar(.9);k.position.set(CX+2.8+i*.9,.8,.6);sc.add(k);return k});
  const cyY=yazi("2 × 2.000 W",{boy:.32,renk:"#16213a"});cyY.position.set(CX+3.25,2.0,.6);sc.add(cyY);const buy=yazi(">",{boy:.8,renk:"#e0452a"});buy.position.set(CX+2.2,1.3,.9);sc.add(buy);
  const sY=dyazi({boy:.62,renk:"#de8400",gen:10});sY.position.set(CX,2.75,0);sc.add(sY);
  const P={ana:{t:V3(1.15,1.35,0),d:12,w:PI/2+.06,p:.1,ky:.105},sol:{t:V3(-1.0,1.35,0),d:12,w:PI/2-.06,p:.1,ky:.105},
    tel:{t:V3(TX,2.15,0),d:15.5,w:PI/2,p:.06,ky:.105},sinif:{t:V3(CX+.8,1.0,0),d:16.5,w:PI/2+.06,p:.42,ky:.105}};
  const MP={soru:"ana",kalori:"sol",jul:"sol",watt:"sol",ampul:"ana",gun:"sol",telefon:"tel",sinif:"sinif",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const isi=["watt","ampul","son"].includes(mod);HR.forEach((m,i)=>{const ph=(t*.45+i/3)%1;m.visible=isi;m.scale.setScalar(.35+ph*.75);m.position.set(0,.9+ph*1.7,0);m.material.opacity=(1-ph)*.85*sm(0,.15,u)});
    qY.visible=mod==="soru";qY.material.opacity=sm(.1,.3,u);wY.visible=isi;wY.set(mod==="watt"?Math.round(97*eo(sm(.55,.85,u)))+" W":"≈ 97 W");
    if(mod==="watt")wY.position.set(-1.0,2.85,.5);else wY.position.set(.1,2.85,.5);
    const bv=["soru","ampul","son"].includes(mod);[dr,ta,am].forEach(x=>x.visible=bv);aY.visible=mod==="ampul"||mod==="son";aY.material.opacity=mod==="ampul"?sm(.2,.35,u):1;
    const yk=mod==="soru"?.25+.15*Math.sin(t*3):1;pa.visible=bv;pa.material.opacity=bv?yk*.9:0;am.cam.opacity=bv?.35+.4*yk:.3;
    et.visible=mod==="kalori";et.position.y=1.45+(1-eob(sm(.05,.35,u)))*-2.2;et.scale.setScalar(Math.max(.01,eob(sm(.05,.35,u))));
    const jv=mod==="jul";const jh=jv?2.6*eio(sm(.45,.85,u))+.02:0;jS.visible=jY.visible=jv;jS.scale.y=jh;jS.position.set(SX,jh/2,0);jY.position.set(SX,jh+.4,0);jY.set((8.4*eio(sm(.45,.85,u))).toLocaleString("tr-TR",{minimumFractionDigits:1,maximumFractionDigits:1})+" MİLYON J");
    const wv=mod==="watt";kd.visible=kdY.visible=wv;kd.ibre(t*2*PI*1.6);
    const gv=mod==="gun";const gh=gv?2.3*eio(sm(.25,.75,u))+.02:0;kS.visible=kY.visible=gv;kS.scale.y=gh;kS.position.set(SX,gh/2,0);kY.position.set(SX,gh+.4,0);kY.set((2.3*eio(sm(.25,.75,u))).toLocaleString("tr-TR",{minimumFractionDigits:1,maximumFractionDigits:1})+" kWh");
    const tv=mod==="telefon";const nt=tv?120*eio(sm(.15,.8,u)):0;TEL.forEach((p,i)=>{p.visible=tv;p.ekranMesh.material.map=i<nt?tD:tB});tY.visible=false;tY.set(Math.round(nt)+" TELEFON");
    const cv=mod==="sinif";const nk=cv?50*sm(.05,.4,u):0;KL.forEach((k,i)=>{k.visible=cv&&i<nk});HC.forEach((m,i)=>{const ph=(t*.4+i/3)%1;m.visible=cv;m.scale.setScalar(1.2+ph*1.3);m.position.set(CX,.9+ph*1.4,-.2);m.material.opacity=(1-ph)*.8*sm(.3,.45,u)});
    ma.visible=cv;CY.forEach((k,i)=>{k.visible=cv&&u>.55+i*.06});cyY.visible=buy.visible=cv&&u>.62;sY.visible=cv;sY.set(Math.round(4850*eo(sm(.2,.55,u))).toLocaleString("tr-TR")+" W");
    ks.visible=!tv&&!cv;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>12?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ---------- HALLEY: dönünce kaç yaşında olacaksın? (NASA: 76 yıl, 1986 → 2061; günöte 35,25 AU = 5,27 milyar km (1948), 0,91 km/sn; günberi 0,587 AU, 54,55 km/sn; çekirdek 15 × 8 km, albedo 0,03; Eta Akuarid / Orionid) ---------- */
function kuyrukluM(){const g=new THREE.Group();const geo=new THREE.SphereGeometry(1,40,28);const P=geo.attributes.position;
  for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);const n=1+.13*Math.sin(x*4.1+y*2.3)*Math.cos(z*3.7-x)+.07*Math.sin(y*7.3+z*5.1);P.setXYZ(i,x*n*1.6,y*n,z*n*.95)}geo.computeVertexNormals();
  const ck=new THREE.Mesh(geo,std("#4a443e",0,.95));g.add(ck);
  const ko1=new THREE.Mesh(new THREE.SphereGeometry(2.6,32,24),new THREE.MeshBasicMaterial({color:L("#9fd8f5"),transparent:true,opacity:.22,depthWrite:false}));ko1.userData.kabuk=1;g.add(ko1);
  const ko2=new THREE.Mesh(new THREE.SphereGeometry(4.2,32,24),new THREE.MeshBasicMaterial({color:L("#cdeaf8"),transparent:true,opacity:.14,depthWrite:false}));ko2.userData.kabuk=1;g.add(ko2);
  g.ck=ck;g.ko=[ko1,ko2];return g}
S.halley=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.85));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(-5,-2,7);sc.add(dl);
  const A=17.918,E=.96724,B=A*Math.sqrt(1-E*E),T0=1986.11,PER=76;
  const kep=y=>{const Mn=2*PI*(y-T0)/PER;let Ek=E>.8?PI:Mn;const m=((Mn%(2*PI))+2*PI)%(2*PI);Ek=PI;for(let i=0;i<30;i++)Ek=Ek-(Ek-E*Math.sin(Ek)-m)/(1-E*Math.cos(Ek));return V3(B*Math.sin(Ek),0,A*(Math.cos(Ek)-E))};
  // UZAK GÖRÜNÜM: Güneş, yörünge, Neptün ve Dünya yörüngeleri
  const sun=gunes(.9);sc.add(sun);const sY=yazi("GÜNEŞ",{boy:2.6,renk:"#de8400"});sY.position.set(4.5,0,1.5);sc.add(sY);
  const yr=[];for(let i=0;i<=360;i++){const a=i/360*2*PI;yr.push(V3(B*Math.sin(a),0,A*(Math.cos(a)-E)))}const yol=cizgi(yr,"#1580bd",.6,.9);sc.add(yol);
  const np=[];for(let i=0;i<=200;i++){const a=i/200*2*PI;np.push(V3(Math.cos(a)*30.07,0,Math.sin(a)*30.07))}const nep=cizgi(np,"#13a35a",.8,1.4);sc.add(nep);
  const nY=yazi("NEPTÜN",{boy:2.6,renk:"#13a35a"});nY.position.set(-14.5,0,-24.5);sc.add(nY);
  const ep=[];for(let i=0;i<=80;i++){const a=i/80*2*PI;ep.push(V3(Math.cos(a),0,Math.sin(a)))}const eYol=cizgi(ep,"#1580bd",.9);sc.add(eYol);
  const dn=dunya(.09);sc.add(dn);const dY=yazi("DÜNYA",{boy:.17,renk:"#1580bd"});sc.add(dY);
  const kz=new THREE.Mesh(new THREE.SphereGeometry(1,20,14),bas("#3d4a66"));sc.add(kz);
  const kq=new THREE.Mesh(new THREE.ConeGeometry(1,1,20,1,true),new THREE.MeshBasicMaterial({color:L("#6cb8e0"),transparent:true,opacity:.55,side:THREE.DoubleSide,depthWrite:false}));kq.userData.kabuk=1;sc.add(kq);
  const kY=yazi("HALLEY",{boy:2.4,renk:"#16213a"});sc.add(kY);const yY=dyazi({boy:3.6,renk:"#de8400",gen:10});sc.add(yY);
  const hY=dyazi({boy:1,renk:"#e0452a",gen:12});sc.add(hY);
  const arc=(y0,y1,n)=>{const p=[];for(let i=0;i<=n;i++)p.push(kep(lerp(y0,y1,i/n)));return p};
  const tTur=tup(arc(1986.11,2062.11,300),.32,"#de8400");sc.add(tTur);const tHes=tup(arc(2026,2061.5,200),.32,"#de8400");sc.add(tHes);
  const tHz=tup(arc(1985.93,1986.35,80),.035,"#e0452a");sc.add(tHz);const tYv=tup(arc(1946,1950,40),.25,"#1580bd");sc.add(tYv);
  const AP=kep(1948.2);const oM=olcu(V3(.12,.1,0),V3(.12,.1,AP.z),"≈ 5,3 MİLYAR KM","#de8400",{boy:2.4,yer:V3(-5.6,0,0),n:V3(0,1,0),cent:.9});sc.add(oM);
  const cent=[];for(let i=1;i<=35;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(1.3,.2,.2),bas(i===1?"#1580bd":"#de8400"));m.position.set(1.6,0,-i);sc.add(m);cent.push(m)}
  const x35=yazi("35 × DÜNYA–GÜNEŞ",{boy:2.2,renk:"#1580bd"});x35.position.set(8.5,0,-20);sc.add(x35);
  const y61=yazi("2061",{boy:2.6,renk:"#e0452a"});y61.position.set(-3.5,0,2.2);sc.add(y61);
  // YAKIN GÖRÜNÜM: dev çekirdek + koma + kuyruk (Güneş solda aşağıda, kuyruk sağa yukarı)
  const YX=300;const NK=V3(YX,0,0);const AW=V3(.78,.5,-.45).normalize();
  const km=kuyrukluM();km.position.copy(NK);sc.add(km);
  const NT=2600,tp=pts(NT,.34,true);sc.add(tp);const TP=tp.geometry.attributes.position.array,TC=tp.geometry.attributes.color.array;const TD=[];for(let i=0;i<NT;i++)TD.push([rnd(),rnd()*2*PI,rnd(),rnd()<.35]);
  const yan1=V3(0,0,1).cross(AW).normalize(),yan2=AW.clone().cross(yan1).normalize();
  const ion=tup([NK.clone(),NK.clone().addScaledVector(AW,6),NK.clone().addScaledVector(AW,13)],.035,"#6cb8e0");sc.add(ion);
  const gok=spr("#ffd45a",3,.0);gok.position.copy(NK).addScaledVector(AW,-9);sc.add(gok);
  const sYk=yazi("← GÜNEŞ",{boy:.6,renk:"#de8400"});sYk.position.copy(NK).add(V3(-3.2,-3.4,0));sc.add(sYk);
  const dk=dunya(.55);dk.position.copy(NK).add(V3(-1.7,2.1,1.5));sc.add(dk);const y86=yazi("1986",{boy:1.6,renk:"#de8400"});y86.position.copy(NK).add(V3(2.6,-2.2,1));sc.add(y86);
  const ob=olcu(V3(YX-1.6,1.5,1.2),V3(YX+1.6,1.5,1.2),"≈ 15 KM","#de8400",{boy:.5,yer:V3(0,.45,0)});sc.add(ob);
  const kara=yazi("KÖMÜRDEN KARA",{boy:.36,renk:"#16213a"});kara.position.copy(NK).add(V3(0,1.5,1.2));sc.add(kara);
  const b61=yazi("2061",{boy:1.3,renk:"#e0452a"});b61.position.copy(NK).add(V3(-.6,-2.3,2.2));sc.add(b61);
  // TOZ: Dünya + Halley tozu + kayan yıldızlar
  const TX=YX+80;const dt=dunya(2.2);dt.position.set(TX,0,0);sc.add(dt);
  const NTZ=900,tz=pts(NTZ,.22,true);sc.add(tz);const ZP=tz.geometry.attributes.position.array,ZC=tz.geometry.attributes.color.array;const ZD=[];for(let i=0;i<NTZ;i++)ZD.push([rnd(),rnd()*2-1,rnd()*2-1]);
  const MT=[];for(let i=0;i<7;i++){const a=-.9+i*.3;const p0=V3(TX+Math.cos(a)*2.45,Math.sin(a)*2.45+.4,1.2);const d=V3(-.75,-.35,0).normalize();const l=cizgi([p0.clone().addScaledVector(d,-1.4),p0],"#e06a10",1);sc.add(l);MT.push([l,i/7])}
  const mY=yazi("MAYIS · EKİM",{boy:.62,renk:"#de8400"});mY.position.set(TX,3.4,0);sc.add(mY);
  const tq=cam(46);const poz=(m,u)=>{u=u||0;let T,d,w=PI/2,p,ky=.12;
    if(m==="soru"||m==="son86"||m==="son"){T=NK.clone().addScaledVector(AW,1.2);d=lerp(19,17.5,u);w=PI/2+(m==="soru"?.25-u*.15:.06);p=.12;ky=.16}
    else if(m==="cekirdek"){T=NK.clone().add(V3(0,.5,0));d=14;w=PI/2;p=.25;ky=.13}
    else if(m==="toz"){T=V3(TX,0,0);d=21;w=PI/2;p=.12;ky=.155}
    else if(m==="yavas"){T=V3(0,0,-33.5);d=26;w=PI/2;p=1.15;ky=.11}
    else if(m==="hizli"){T=V3(0,0,.1);d=6;w=PI/2;p=1.2;ky=.145}
    else{T=V3(0,0,-17.3);d=lerp(128,124,u);w=PI/2;p=1.32;ky=.1}
    orb(tq,T,d,w,p);kaydir(tq,d*ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),d}};
  return{sc,c,bl:[.8,.5,.75],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;sun.ayar(t,1);
    const uzak=["tur","uzak","yavas","hizli","hesap"].includes(mod);
    let yil=1948.2;if(mod==="tur")yil=1986.11+76*eio(sm(.06,.9,u));else if(mod==="yavas")yil=lerp(1946,1950,sm(.05,.95,u));else if(mod==="hizli")yil=lerp(1985.93,1986.35,eio(sm(.05,.9,u)));else if(mod==="hesap")yil=lerp(2026,2061.5,eio(sm(.08,.85,u)));
    const kp=kep(yil);const cd=mod==="hizli"?6:mod==="yavas"?26:116;const r=cd*.011;kz.position.copy(kp);kz.scale.setScalar(r);
    const rs=Math.max(.3,kp.length());const aw=kp.clone().normalize();const tl=Math.min(cd*.09,cd*.028/(rs*rs)*2.2)+(mod==="hizli"?0:0);kq.visible=uzak&&tl>r*1.5;
    if(kq.visible){kq.scale.set(tl*.28,tl,tl*.28);kq.position.copy(kp).addScaledVector(aw,tl/2);kq.quaternion.setFromUnitVectors(V3(0,1,0),aw.clone().negate())}
    [sun,yol,nep,kz,sY].forEach(x=>x.visible=uzak);sun.scale.setScalar(mod==="hizli"?.13:1);nY.visible=uzak&&mod!=="hizli";sY.visible=uzak&&mod!=="hizli"&&mod!=="yavas";
    eYol.visible=dn.visible=dY.visible=mod==="hizli";dn.position.set(Math.cos(.35+o.pt*.12),0,Math.sin(.35+o.pt*.12));dn.ayar(t,{rot:1});dY.position.copy(dn.position).add(V3(.38,0,.12));
    kY.visible=uzak&&mod!=="hizli";kY.position.copy(kp).add(V3(-r*3-4.5*cd/116,0,0));bsc(kY,cd/116);
    yY.visible=mod==="tur"||mod==="hesap";yY.position.set(11,0,-14);yY.set(mod==="tur"?Math.round(76*eio(sm(.06,.9,u)))+" YIL":String(Math.floor(yil)));
    hY.visible=mod==="yavas";hY.set(mod==="yavas"?"0,9 KM/SN":"≈ 55 KM/SN");bsc(hY,cd/26);if(mod==="yavas")hY.position.copy(kp).add(V3(0,0,3.2));else{hY.position.set(-.2,0,1.05);hY.material.opacity=sm(.35,.5,u)}
    tTur.visible=mod==="tur";tTur.ilerle(eio(sm(.06,.9,u)));tHes.visible=mod==="hesap";tHes.ilerle(eio(sm(.08,.85,u)));tHz.visible=mod==="hizli";tHz.ilerle(eio(sm(.05,.9,u)));tYv.visible=mod==="yavas";tYv.ilerle(sm(.05,.95,u));
    const uv=mod==="uzak";oM.visible=uv;oM.ilerle(uv?sm(.05,.45,u):0);const nc=uv?Math.round(35*sm(.55,.85,u)):0;cent.forEach((m,i)=>m.visible=i<nc);x35.visible=uv&&u>.6;x35.material.opacity=sm(.6,.75,u);
    y61.visible=mod==="hesap"&&u>.8;
    // yakın
    const yk=["soru","son86","cekirdek","son"].includes(mod);km.visible=ion.visible=tp.visible=sYk.visible=yk;km.ck.rotation.set(t*.07,t*.12,0);km.ko.forEach((m,i)=>m.scale.setScalar(1+.04*Math.sin(t*1.3+i)));
    sYk.visible=false;
    if(yk){for(let i=0;i<NT;i++){const[ph,an,sp,toz]=TD[i];const s=(ph+t*.09)%1;const L1=toz?11:14;const along=s*L1;const w=(.25+s*2.6*(toz?1.3:.8))*sp;
      const x=NK.clone().addScaledVector(AW,along+.6).addScaledVector(yan1,Math.cos(an)*w+(toz?s*s*3.2:0)).addScaledVector(yan2,Math.sin(an)*w);TP.set([x.x,x.y,x.z],i*3);const f=Math.pow(1-s,.7)*(toz?1:.95);
      if(toz)TC.set([f,f*.72,f*.4],i*3);else TC.set([f*.45,f*.78,f],i*3)}tp.geometry.attributes.position.needsUpdate=tp.geometry.attributes.color.needsUpdate=true}
    dk.visible=mod==="son86";y86.visible=false;dk.ayar(t,{rot:2});y86.material.opacity=sm(.15,.35,u);
    ob.visible=mod==="cekirdek";kara.visible=false;ob.ilerle(mod==="cekirdek"?sm(.1,.5,u):0);kara.material.opacity=sm(.6,.8,u);
    b61.visible=mod==="son";b61.material.opacity=sm(.1,.3,u);
    // toz
    const tv=mod==="toz";dt.visible=tz.visible=tv;mY.visible=false;dt.ayar(t,{rot:1.6});
    if(tv){for(let i=0;i<NTZ;i++){const[ph,a,b]=ZD[i];const s=(ph+t*.05)%1;ZP.set([TX-8+s*16,b*2.8+a*.5+1.2,-3+a*2],i*3);const f=.7*Math.sin(s*PI);ZC.set([f,f*.7,f*.4],i*3)}tz.geometry.attributes.position.needsUpdate=tz.geometry.attributes.color.needsUpdate=true}
    MT.forEach(([l,ph])=>{const q=(t*.7+ph)%1;l.visible=tv&&q<.45;l.ilerle(q/.45);l.material.opacity=1-q/.45*.6});
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Aa=poz(on,1),Bb=poz(mod,u);const k=Aa.p.distanceTo(Bb.p)>15?1:eio(sm(0,.35,u));
    c.position.lerpVectors(Aa.p,Bb.p,k);c.quaternion.slerpQuaternions(Aa.q,Bb.q,k)}}};

/* ---------- OCAK: ısının yüzde kaçı tencereye gider? (ENERGY STAR: gaz ≈ %32, rezistans %75–80, indüksiyon ≈ %85, ≈ 3 kat; indüksiyonda su ≈ yarı sürede kaynar; 1 L su 20→100 °C ≈ 93 Wh; gazda ≈ 290 Wh) ---------- */
function tencereM(){const g=new THREE.Group();const m=std("#c3c8d0",.8,.3);const gv=new THREE.Mesh(new THREE.CylinderGeometry(.55,.52,.62,40,1,true),m);gv.position.y=.31;g.add(gv);
  const tb=new THREE.Mesh(new THREE.CylinderGeometry(.52,.52,.04,40),std("#8a919c",.8,.35));tb.position.y=.02;g.add(tb);
  const su=new THREE.Mesh(new THREE.CylinderGeometry(.53,.53,.02,40),bas("#6cb8e0"));su.position.y=.48;g.add(su);
  [-1,1].forEach(s=>{const k=new THREE.Mesh(new THREE.BoxGeometry(.22,.06,.1),std("#1b2233"));k.position.set(s*.64,.5,0);g.add(k)});
  const ta=new THREE.Mesh(new THREE.CylinderGeometry(.5,.5,.03,40),bas("#e06a10",{transparent:true,opacity:0}));ta.position.y=.045;g.add(ta);g.su=su;g.taban=ta;return g}
function tezgahM(tip){const g=new THREE.Group();const tz=new THREE.Mesh(new THREE.BoxGeometry(2.4,.9,1.8),std("#e3e6ec",0,.7));tz.position.y=.45;g.add(tz);
  const ust=new THREE.Mesh(new THREE.BoxGeometry(2.0,.06,1.5),std(tip==="gaz"?"#9aa3b5":"#22262e",.3,.25));ust.position.y=.93;g.add(ust);g.alev=[];g.bobin=null;g.kor=null;
  if(tip==="gaz"){const br=new THREE.Mesh(new THREE.CylinderGeometry(.3,.34,.08,28),std("#3a4152",.5,.5));br.position.y=1.0;g.add(br);
    for(let i=0;i<4;i++){const a=i/4*PI;const b=new THREE.Mesh(new THREE.BoxGeometry(1.3,.05,.06),std("#1b2233",.4,.6));b.position.y=1.12;b.rotation.y=a;g.add(b)}
    for(let i=0;i<16;i++){const a=i/16*2*PI;const f=new THREE.Mesh(new THREE.ConeGeometry(.045,.16,8),bas("#1580bd"));f.position.set(Math.cos(a)*.3,1.1,Math.sin(a)*.3);g.add(f);g.alev.push(f)}}
  else if(tip==="rez"){const kor=new THREE.Group();for(let i=0;i<3;i++){const t=new THREE.Mesh(new THREE.TorusGeometry(.14+i*.12,.025,8,48),bas("#e0452a"));t.rotation.x=PI/2;kor.add(t)}kor.position.y=.97;g.add(kor);g.kor=kor}
  else{const hl=new THREE.Mesh(new THREE.RingGeometry(.5,.53,48),bas("#f7f8fa",{side:THREE.DoubleSide}));hl.rotation.x=-PI/2;hl.position.y=.965;g.add(hl);
    const bp=[];for(let i=0;i<=260;i++){const a=i/260*2*PI*7;const r=.06+.055*a/(2*PI);bp.push(V3(Math.cos(a)*r,0,Math.sin(a)*r))}const bb=new THREE.Line(new THREE.BufferGeometry().setFromPoints(bp),new THREE.LineBasicMaterial({color:L("#de8400")}));bb.position.y=.968;g.add(bb);g.bobin=bb}
  return g}
S.ocak=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const ST={gaz:0,rez:5,ind:10};const TZ={},TN={};Object.entries(ST).forEach(([k,x])=>{const t=tezgahM(k);t.position.x=x;sc.add(t);TZ[k]=t;const p=tencereM();p.position.set(x,k==="gaz"?1.15:.96,0);sc.add(p);TN[k]=p});
  const yY={};[["gaz","GAZ"],["rez","ELEKTRİKLİ"],["ind","İNDÜKSİYON"]].forEach(([k,n])=>{const y=yazi(n,{boy:.3,renk:"#16213a"});y.position.set(ST[k],.5,.95);sc.add(y);yY[k]=y});
  const qY=yazi("? %",{boy:.7,renk:"#e0452a"});qY.position.set(0,2.3,0);sc.add(qY);
  // enerji parçacıkları
  const NP=500,ep=pts(NP,.09,false);sc.add(ep);const EP=ep.geometry.attributes.position.array,EC=ep.geometry.attributes.color.array;const ED=[];for(let i=0;i<NP;i++)ED.push([rnd(),rnd()*2*PI,rnd(),rnd()]);
  const HR=[];for(let i=0;i<3;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(1,.022,6,64),bas("#e0452a",{transparent:true,opacity:0}));m.rotation.x=PI/2;m.userData.kabuk=1;sc.add(m);HR.push(m)}
  // indüksiyon alan çizgileri
  const AL=[];for(let i=0;i<6;i++){const r=.12+i*.06;const ps=[];for(let j=0;j<=40;j++){const a=j/40*PI;ps.push(V3(Math.cos(a)*r*1.6,Math.sin(a)*.32,0))}const l=cizgi(ps,"#1580bd",.9);l.position.set(ST.ind,.97,0);l.rotation.y=i*PI/6;sc.add(l);AL.push(l)}
  // çubuk grafik
  const BX=18;const BR=[["GAZ",32,"#e0452a"],["ELEKTRİKLİ",78,"#de8400"],["İNDÜKSİYON",85,"#13a35a"]].map(([n,v,h],i)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.7,1,.7),std(h,0,.5));m.position.x=BX+(i-1)*1.1;sc.add(m);
    const y=yazi(n,{boy:.2,renk:"#16213a"});y.position.set(BX+(i-1)*1.1,-.18,.5);sc.add(y);const d=dyazi({boy:.32,renk:h,gen:8});sc.add(d);return{m,y,d,v,i}});
  const k3=yazi("≈ 3×",{boy:.6,renk:"#13a35a"});k3.position.set(BX,2.85,0);sc.add(k3);const ok3=cizgi([V3(BX-1.1,1.0,0),V3(BX-1.1,2.55,0),V3(BX+1.1,2.55,0)],"#13a35a",1);sc.add(ok3);
  // su + Wh sütunu + telefonlar
  const SX=26;const sp=tencereM();sp.position.set(SX-1.75,0,0);sp.scale.setScalar(1.1);sc.add(sp);
  const wS=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.6),std("#de8400",0,.5));sc.add(wS);const wY=dyazi({boy:.36,renk:"#de8400",gen:9});sc.add(wY);
  const tB=ekranTex(),tD=ekranTex();tB.ciz(.04,"");tD.ciz(1,"");const TEL=[];for(let i=0;i<15;i++){const p=telefon({tex:tB});p.scale.setScalar(.36);p.position.set(SX-.95+(i%5)*.48,2.75-Math.floor(i/5)*.62,0);sc.add(p);TEL.push(p)}
  const hY=yazi("HAVAYA",{boy:.3,renk:"#e0452a"});hY.position.set(SX,3.75,0);sc.add(hY);
  // yarı süre: iki tencere + kadranlar
  const YX=34;const YP=[["gaz",-1.25],["ind",1.25]].map(([k,dx])=>{const t=tezgahM(k);t.position.x=YX+dx;sc.add(t);const p=tencereM();p.position.set(YX+dx,k==="gaz"?1.15:.96,0);sc.add(p);
    const kd=kadranM(k==="gaz"?"#e0452a":"#13a35a");kd.scale.setScalar(.36);kd.position.set(YX+dx,2.05,0);sc.add(kd);const n=yazi(k==="gaz"?"GAZ":"İNDÜKSİYON",{boy:.26,renk:"#16213a"});n.position.set(YX+dx,.5,.95);sc.add(n);
    const pc=dyazi({boy:.45,renk:k==="gaz"?"#e0452a":"#13a35a",gen:6});pc.position.set(YX+dx,2.3,0);sc.add(pc);return{k,t,p,kd,n,pc,dx}});
  const NB=160,bp=pts(NB,.07,false);sc.add(bp);const BP=bp.geometry.attributes.position.array,BC=bp.geometry.attributes.color.array;const BD=[];for(let i=0;i<NB;i++)BD.push([rnd(),rnd()*2*PI,rnd(),rnd()<.5]);
  const P={gaz:{t:V3(0,1.35,0),d:8.6},rez:{t:V3(5,1.35,0),d:8.6},ind:{t:V3(10,1.35,0),d:8.6},kat:{t:V3(BX,1.3,0),d:8.8},su:{t:V3(SX,1.3,0),d:9.4},yari:{t:V3(YX,1.35,0),d:10.2}};
  const MP={soru:"gaz",gaz:"gaz",kayip:"gaz",rezistans:"rez",induksiyon:"ind",kat:"kat",su:"su",fark:"su",yari:"yari",son:"yari"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"gaz"];orb(tq,A.t,A.d+(m==="soru"?.6-u*.6:0),PI/2+(u||0)*.04+(m==="soru"?.2:0),.32);kaydir(tq,A.d*.15);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const fl=k=>.85+.25*Math.sin(t*14+k*2.1)*Math.sin(t*9+k);
    [TZ.gaz,YP[0].t].forEach(z=>z.alev.forEach((f,i)=>f.scale.set(1,fl(i),1)));TZ.rez.kor.children.forEach((r,i)=>r.material.color=L("#e0452a").lerp(L("#f0a020"),.3+.3*Math.sin(t*3+i)));
    // aktif istasyon ve oran
    let st=null,f=0;if(["soru","gaz","kayip"].includes(mod)){st="gaz";f=.32}else if(mod==="rezistans"){st="rez";f=.78}else if(mod==="induksiyon"){st="ind";f=.85}
    qY.visible=mod==="soru";qY.material.opacity=sm(.1,.3,u);Object.values(yY).forEach(y=>y.visible=mod!=="soru");
    ep.visible=!!st&&mod!=="soru"||mod==="soru";if(ep.visible){const X=ST[st||"gaz"];const ind=st==="ind";const y0=ind?TN.ind.position.y+.05:(st==="gaz"?1.12:.99);const vurgu=mod==="kayip";
      for(let i=0;i<NP;i++){const[ph,an,r0,sec]=ED[i];const q=(ph+t*.45)%1;const ic=sec<f;let x,y,z;const r=(ind?.42:.3)*(.4+.6*r0);
        if(ic){const k=q;x=X+Math.cos(an)*r*(1-k*.6);z=Math.sin(an)*r*(1-k*.6);y=y0+(ind?k*.35:k*.32)+(ind?0:0);const a=sm(0,.15,q)*(1-sm(.8,1,q));const s=vurgu?.35:1;EC.set([.95*a*s,.55*a*s,.1*a*s],i*3)}
        else{const R=.62+q*.9;x=X+Math.cos(an)*R;z=Math.sin(an)*R*.8;y=y0+q*1.6;const a=sm(0,.12,q)*(1-sm(.7,1,q));const s=vurgu?1.3:1;EC.set([.9*a*s,.12*a*s,.08*a*s],i*3)}
        EP.set([x,y,z],i*3)}ep.geometry.attributes.position.needsUpdate=ep.geometry.attributes.color.needsUpdate=true}
    HR.forEach((m,i)=>{const ph=(t*.4+i/3)%1;m.visible=mod==="kayip";m.scale.setScalar(.5+ph*.9);m.position.set(0,1.7+ph*.6,0);m.material.opacity=(1-ph)*.8*sm(.05,.25,u)});
    const iv=mod==="induksiyon";AL.forEach((l,i)=>{l.visible=iv;l.material.opacity=.4+.5*Math.max(0,Math.sin(t*6-i))});TN.ind.position.y=iv?.96+.55*sm(.05,.3,u)*(1-sm(.6,.85,u)):.96;
    TN.ind.taban.material.opacity=iv?.9*sm(.5,.8,u):0;TZ.ind.bobin.material.color=L(iv&&u>.3?"#e06a10":"#de8400");
    // çubuklar
    const kv=mod==="kat";BR.forEach(b=>{const h=kv?2.4*b.v/100*eio(sm(.05+b.i*.12,.45+b.i*.12,u))+.01:0;b.m.visible=b.y.visible=b.d.visible=kv;b.m.scale.y=h;b.m.position.y=h/2;b.d.position.set(b.m.position.x,h+.25,.3);b.d.set(b.i===1?"%75–80":"%"+b.v)});
    k3.visible=ok3.visible=kv&&u>.6;ok3.ilerle(sm(.6,.8,u));k3.material.opacity=sm(.7,.85,u);
    // su / fark
    const sv=mod==="su",fv=mod==="fark";sp.visible=sv||fv;sp.su.position.y=.48;const wh=sv?93:fv?290:0;const hh=(sv?eio(sm(.1,.5,u)):fv?lerp(.93/2.9,1,eio(sm(.1,.5,u))):0)*2.9*wh/290*(fv?1:2.9/.93*.93/2.9)+.01;
    const H=sv?.72*eio(sm(.1,.5,u)):fv?lerp(.72,1.75,eio(sm(.1,.5,u))):0;wS.visible=wY.visible=sv||fv;wS.scale.y=H+.01;wS.position.set(SX-.55,H/2,0);wY.position.set(SX-.55,H+.3,.3);
    wY.set(Math.round(sv?93*eio(sm(.1,.5,u)):lerp(93,290,eio(sm(.1,.5,u))))+" Wh");if(fv)wS.material.color=L("#e0452a");else wS.material.color=L("#de8400");
    TEL.forEach((p,i)=>{p.visible=(sv&&i<5)||fv;p.ekranMesh.material.map=i<5?(sv?(i<5*sm(.55,.9,u)?tD:tB):tD):tB;const yuk=fv&&i>=5?sm(.55,1,u)*1.2:0;p.position.x=SX+.95+((i%5)-2)*.36;p.position.y=.45+Math.floor(i/5)*.58+yuk;p.scale.setScalar(.28*(1-yuk*.3))});
    hY.visible=fv&&u>.6;hY.position.set(SX+.95,2.75,0);
    // yarı süre + son
    const yv=mod==="yari"||mod==="son";YP.forEach(y=>{[y.t,y.p,y.kd,y.n].forEach(x=>x.visible=yv);y.kd.ibre(mod==="yari"?2*PI*sm(.05,.95,u)*(y.k==="gaz"?1:.5)*.98:0);y.kd.visible=mod==="yari";y.n.visible=mod==="yari";y.pc.visible=mod==="son";y.pc.set(y.k==="gaz"?"%32":"%85");y.pc.material.opacity=sm(.1,.3,u)});
    bp.visible=mod==="yari";if(bp.visible){for(let i=0;i<NB;i++){const[ph,an,r0,yan]=BD[i];const P0=YP[yan?1:0];const bas_=yan?.45:.9;const on=sm(bas_,bas_+.05,u);const q=(ph+t*.8)%1;const r=.45*r0;
      BP.set([P0.p.position.x+Math.cos(an)*r,P0.p.position.y+.3+q*.5+(q>.75?(q-.75)*2:0),Math.sin(an)*r],i*3);const a=on*(1-sm(.7,1,q));BC.set([.6*a,.8*a,.95*a],i*3)}bp.geometry.attributes.position.needsUpdate=bp.geometry.attributes.color.needsUpdate=true}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>4?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};
/* ---------- FOBOS: Mars'ın uydusu ne zaman çakılacak? (NASA: 27 × 22 × 18 km; yüzeyden 6.000 km; günde 3 tur; 100 yılda 1,8 m yaklaşır; 50 milyon yılda çarpar ya da halka olur; Ay yılda 3,8 cm uzaklaşır) ---------- */
function fobosM(){const geo=new THREE.SphereGeometry(1,40,28);const P=geo.attributes.position;
  for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);const n=1+.1*Math.sin(x*3.3+y*2.1)*Math.cos(z*2.9-x)+.06*Math.sin(y*6.1+z*4.7);P.setXYZ(i,x*n*1.35,y*n*.82,z*n*1.1)}geo.computeVertexNormals();
  const g=new THREE.Group();const m=new THREE.Mesh(geo,std("#5e5245",0,.95));g.add(m);
  // Stickney krateri + oluklar
  const kr=new THREE.Mesh(new THREE.TorusGeometry(.32,.06,8,24),std("#6e6152",0,.95));kr.position.set(1.15,.1,.35);kr.rotation.y=PI/2.3;g.add(kr);
  for(let i=0;i<5;i++){const o=new THREE.Mesh(new THREE.TorusGeometry(1.02,.012,4,40,1.6),bas("#5d5246"));o.rotation.set(PI/2+i*.07,0,-.4+i*.18);o.scale.set(1.3,1.05,.85);o.userData.kabuk=1;g.add(o)}
  return g}
S.fobos=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.8));const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(6,4,9);sc.add(dl);
  const MR=3,FR=8.3;const ma=new THREE.Mesh(new THREE.SphereGeometry(MR,96,64),new THREE.MeshStandardMaterial({map:marsTex(),roughness:.95,metalness:0}));sc.add(ma);
  const mY=yazi("MARS",{boy:.75,renk:"#e0452a"});mY.position.set(0,-MR-1.1,1);sc.add(mY);
  const bay=new THREE.Mesh(new THREE.ConeGeometry(.12,.5,10),bas("#1580bd"));bay.userData.kabuk=1;ma.add(bay);bay.position.set(0,0,MR+.2);bay.rotation.x=PI/2;
  const yo=[];for(let i=0;i<=160;i++){const a=i/160*2*PI;yo.push(V3(Math.cos(a)*FR,0,-Math.sin(a)*FR))}const yol=cizgi(yo,"#1580bd",.7,.35);sc.add(yol);
  const fo=fobosM();fo.scale.setScalar(.42);sc.add(fo);const fY=yazi("FOBOS",{boy:.55,renk:"#16213a"});sc.add(fY);
  const qY=yazi("?",{boy:1.6,renk:"#e0452a"});sc.add(qY);
  const okI=okM("#e0452a",.09);sc.add(okI);
  const hO=olcu(V3(MR,0,0),V3(FR-.45,0,0),"6.000 KM","#de8400",{boy:.6,yer:V3(0,.55,0),n:V3(0,0,1)});sc.add(hO);
  const tY=dyazi({boy:.9,renk:"#de8400",gen:8});tY.position.set(0,-MR-2.3,0);sc.add(tY);
  const mtY=yazi("MARS: 1 DÖNÜŞ",{boy:.45,renk:"#1580bd"});mtY.position.set(0,-MR-1.1,1);sc.add(mtY);
  // gelgit: şişkinlik + içe sarmal
  const sis=new THREE.Mesh(new THREE.SphereGeometry(MR,48,32),new THREE.MeshBasicMaterial({color:L("#de8400"),transparent:true,opacity:.18,depthWrite:false}));sis.userData.kabuk=1;sis.scale.set(1.14,.96,.96);sc.add(sis);
  const sp=[];for(let i=0;i<=200;i++){const a=i/200*2*PI*2.2;const r=lerp(FR,MR+.25,i/200);sp.push(V3(Math.cos(a)*r,0,-Math.sin(a)*r))}const sar=tup(sp,.06,"#e0452a");sc.add(sar);
  const gY=yazi("GELGİT",{boy:.6,renk:"#de8400"});gY.position.set(0,MR+1.4,0);sc.add(gY);
  // halka
  const NR=2200,rp=pts(NR,.2,false);sc.add(rp);const RP=rp.geometry.attributes.position.array,RC=rp.geometry.attributes.color.array;const RD=[];for(let i=0;i<NR;i++)RD.push([rnd()*2*PI,rnd(),rnd()]);
  const yilY=dyazi({boy:.8,renk:"#de8400",gen:14});yilY.position.set(0,MR+2.3,0);sc.add(yilY);
  const cY=yazi("ÇARPMA ?",{boy:.8,renk:"#e0452a"});sc.add(cY);const hY=yazi("HALKA ?",{boy:.8,renk:"#1580bd"});sc.add(hY);
  // YAKIN: dev Fobos + 27 km
  const YX=200;const fb=fobosM();fb.scale.setScalar(2.2);fb.position.set(YX,0,0);sc.add(fb);
  const bO=olcu(V3(YX-2.97,-2.6,1),V3(YX+2.97,-2.6,1),"27 KM","#de8400",{boy:.7,yer:V3(0,-.6,0)});sc.add(bO);
  // İNSAN: 1,8 m / 100 yıl
  const BX=-200;const ks=kisiM({giy:"#1580bd"});ks.scale.setScalar(1.05);ks.position.set(BX,0,0);sc.add(ks);
  const zm=new THREE.Mesh(new THREE.BoxGeometry(5,.08,2.4),std("#c9ccd3",0,.8));zm.position.set(BX,-.04,0);sc.add(zm);
  const iO=olcu(V3(BX+.75,0,0),V3(BX+.75,1.9,0),"1,8 M","#de8400",{boy:.32,yer:V3(.55,0,0)});sc.add(iO);
  const kd=kadranM("#e0452a");kd.scale.setScalar(.6);kd.position.set(BX-1.35,1.3,0);sc.add(kd);const kdY=dyazi({boy:.36,renk:"#e0452a",gen:8});kdY.position.set(BX-1.35,2.2,0);sc.add(kdY);
  const iOk=okM("#e0452a",.05);iOk.position.set(BX+1.35,1.5,0);iOk.rotation.z=-PI/2;iOk.scale.setScalar(1);sc.add(iOk);
  // KARŞILAŞTIRMA: Dünya + Ay (uzaklaşır) / Mars + Fobos (yaklaşır)
  const KX=400;const e=dunya(1.1);e.position.set(KX-3.2,0,0);sc.add(e);const ay=new THREE.Mesh(new THREE.SphereGeometry(.32,32,24),std("#c9ccd3",0,.9));sc.add(ay);
  const m2=new THREE.Mesh(new THREE.SphereGeometry(1.0,48,32),new THREE.MeshStandardMaterial({map:marsTex(),roughness:.95,metalness:0}));m2.position.set(KX+3.2,0,0);sc.add(m2);
  const f2=fobosM();f2.scale.setScalar(.2);sc.add(f2);
  const okA=okM("#13a35a",.06);sc.add(okA);const okF=okM("#e0452a",.06);sc.add(okF);
  const aY=yazi("AY ↑ UZAKLAŞIR",{boy:.36,renk:"#13a35a"});aY.position.set(KX-3.2,-2.2,0);sc.add(aY);const fY2=yazi("FOBOS ↓ YAKLAŞIR",{boy:.36,renk:"#e0452a"});fY2.position.set(KX+3.2,-2.2,0);sc.add(fY2);
  const P={ana:{t:V3(0,0,0),d:38,w:PI/2,p:.42,ky:.1},soru:{t:V3(0,0,0),d:30,w:PI/2+.2,p:.32,ky:.1},yan:{t:V3(3.6,0,0),d:34,w:PI/2,p:.18,ky:.1},
    boy:{t:V3(YX,-.5,0),d:21,w:PI/2+.1,p:.15,ky:.1},kisi:{t:V3(BX,1.1,0),d:10.5,w:PI/2,p:.08,ky:.105},kiyas:{t:V3(KX,0,0),d:21,w:PI/2,p:.12,ky:.08},halka:{t:V3(0,0,0),d:34,w:PI/2,p:.5,ky:.1}};
  const MP={soru:"soru",boy:"boy",yakin:"yan",tur:"ana",gelgit:"ana",yaklas:"kisi",ay:"kiyas",halka:"halka",son:"halka"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const anaV=["soru","yakin","tur","gelgit","halka","son"].includes(mod);
    // Mars dönüşü ve Fobos açısı
    let mRot=t*.05,fA=t*.15+.6;
    if(mod==="tur"){const k=eio(sm(.08,.92,u));mRot=k*2*PI;fA=.6+k*2*PI*3}
    ma.rotation.y=mRot;[ma,mY,yol].forEach(x=>x.visible=anaV);bay.visible=mod==="tur";
    let fr=FR,fv=anaV;
    if(mod==="halka"){const k=eio(sm(.05,.55,u));fr=lerp(FR,MR*1.55,k);fA=.6+k*2*PI*2.2;fv=u<.6}
    if(mod==="son")fv=false;
    if(mod==="yakin")fA=0;
    fo.visible=fv;fo.position.set(Math.cos(fA)*fr,0,-Math.sin(fA)*fr);fo.rotation.y=fA+PI/2;fY.visible=fv&&mod!=="halka";fY.position.copy(fo.position).add(V3(0,.9,0));
    qY.visible=mod==="soru";qY.position.copy(fo.position).add(V3(0,1.9,0));qY.material.opacity=sm(.2,.4,u);
    const ov=mod==="soru"||mod==="gelgit";okI.visible=ov;if(ov){const d=fo.position.clone().normalize();okI.position.copy(fo.position).addScaledVector(d,-.55-.25*Math.sin(t*4));okI.quaternion.setFromUnitVectors(V3(1,0,0),d.clone().negate());okI.scale.set(1.3,1,1)}
    hO.visible=mod==="yakin";hO.ilerle(mod==="yakin"?sm(.1,.5,u):0);
    tY.visible=mod==="tur";const nt=mod==="tur"?Math.min(3,Math.floor(3*eio(sm(.08,.92,u))+.02)):0;tY.set(nt+" TUR");mtY.visible=mod==="tur";
    sis.visible=mod==="gelgit";sis.rotation.y=-fA*.0+mRot*0+(-fA+.25);gY.visible=mod==="gelgit";gY.material.opacity=sm(.1,.3,u);
    sar.visible=mod==="gelgit";sar.ilerle(mod==="gelgit"?eio(sm(.3,.9,u)):0);mY.visible=anaV&&!["tur","gelgit","yakin","son"].includes(mod);
    // halka
    const hv=mod==="halka"||mod==="son";rp.visible=hv;if(hv){const hk=mod==="son"?1:sm(.55,.85,u);for(let i=0;i<NR;i++){const[a0,r0,y0]=RD[i];const a=a0+t*.12*(1.2-r0*.4);const r=MR*1.45+r0*MR*.75;
      const kx=Math.cos(fA)*fr,kz=-Math.sin(fA)*fr;const x=lerp(kx,Math.cos(a)*r,hk),z=lerp(kz,-Math.sin(a)*r,hk),y=lerp(0,(y0-.5)*.08,hk);RP.set([x,y,z],i*3);const f=.8+.2*r0;RC.set([f,f*.55,f*.3],i*3)}
      rp.geometry.attributes.position.needsUpdate=rp.geometry.attributes.color.needsUpdate=true}
    yilY.visible=mod==="halka";yilY.set(Math.round(50*eio(sm(.05,.6,u)))+" MİLYON YIL");
    cY.visible=hY.visible=mod==="son";cY.position.set(-3.6,MR+1.5,0);hY.position.set(3.6,MR+1.5,0);cY.material.opacity=sm(.15,.3,u);hY.material.opacity=sm(.3,.45,u);
    // yakın Fobos
    const bv=mod==="boy";fb.visible=bO.visible=bv;fb.rotation.y=t*.1;bO.ilerle(bv?sm(.2,.6,u):0);
    // insan
    const kv=mod==="yaklas";[ks,zm,iO,kd,kdY,iOk].forEach(x=>x.visible=kv);iO.ilerle(kv?sm(.35,.75,u):0);kd.ibre(kv?2*PI*eio(sm(.05,.8,u)):0);kdY.set(Math.round(100*eio(sm(.05,.8,u)))+" YIL");
    iOk.position.y=1.9-1.5*eio(sm(.3,.8,u));
    // kıyas
    const av=mod==="ay";[e,ay,m2,f2,okA,okF,aY,fY2].forEach(x=>x.visible=av);if(av){e.ayar(t,{rot:1.5});m2.rotation.y=t*.1;
      const ra=lerp(1.9,2.4,sm(.1,.7,u)),aa=t*.4;ay.position.set(KX-3.2+Math.cos(aa)*ra,Math.sin(aa)*ra*.25,-Math.sin(aa)*ra*.6+0);
      const rf=lerp(1.75,1.35,sm(.1,.7,u)),af=t*1.1+1;f2.position.set(KX+3.2+Math.cos(af)*rf,Math.sin(af)*rf*.25,-Math.sin(af)*rf*.6);
      okA.position.set(KX-3.2,1.7,0);okA.rotation.z=PI/2;okA.scale.setScalar(lerp(.6,1,sm(.1,.4,u)));okF.position.set(KX+3.2,2.6,0);okF.rotation.z=-PI/2;okF.scale.setScalar(lerp(.6,1,sm(.4,.7,u)));
      aY.material.opacity=sm(.1,.3,u);fY2.material.opacity=sm(.4,.6,u)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>40?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- HİDROJEN: sudan 1 kg hidrojen kaç kWh? (DOE: PEM elektroliz sistemi 2022 durumu 55 kWh/kg = %61 LHV; AFDC: 1 kg H2 ≈ 1 galon benzin enerjisi, araçlarda 10.000 psi; EIA: kütlece benzinin ≈ 3 katı) ---------- */
function tupH2(){const g=new THREE.Group();const m=std("#eef1f6",.4,.35);const gv=new THREE.Mesh(new THREE.CylinderGeometry(.42,.42,1.5,32),m);gv.position.y=.95;g.add(gv);
  const u1=new THREE.Mesh(new THREE.SphereGeometry(.42,32,16,0,2*PI,0,PI/2),m);u1.position.y=1.7;g.add(u1);const u2=new THREE.Mesh(new THREE.SphereGeometry(.42,32,16,0,2*PI,PI/2,PI/2),m);u2.position.y=.2;g.add(u2);
  const bd=new THREE.Mesh(new THREE.CylinderGeometry(.425,.425,.28,32),std("#1580bd",0,.5));bd.position.y=1.0;g.add(bd);
  const vn=new THREE.Mesh(new THREE.CylinderGeometry(.08,.08,.25,12),std("#9aa3b5",.7,.3));vn.position.y=2.2;g.add(vn);
  const y=yazi("H₂",{boy:.36,renk:"#ffffff",font:'700 64px "Space Mono"'});y.position.set(0,1.0,.5);g.add(y);return g}
function bidonM(){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(.8,1.0,.4),std("#e0452a",0,.5));b.position.y=.5;g.add(b);
  const ag=new THREE.Mesh(new THREE.CylinderGeometry(.08,.1,.2,12),std("#1b2233",0,.5));ag.position.set(.25,1.1,0);g.add(ag);const tu=new THREE.Mesh(new THREE.BoxGeometry(.35,.08,.12),std("#1b2233",0,.5));tu.position.set(-.12,1.08,0);g.add(tu);return g}
S.hidrojen=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  // ELEKTROLİZ (x=0): su kabı, iki elektrot, kablo, güç kutusu, kabarcıklar, tüp
  const kap=new THREE.Mesh(new THREE.BoxGeometry(2.4,1.4,1.2),new THREE.MeshStandardMaterial({color:L("#9fd8f5"),transparent:true,opacity:.35,roughness:.2,depthWrite:false}));kap.position.set(0,.7,0);sc.add(kap);
  const suY=new THREE.Mesh(new THREE.BoxGeometry(2.36,1.1,1.16),new THREE.MeshBasicMaterial({color:L("#6cb8e0"),transparent:true,opacity:.35,depthWrite:false}));suY.position.set(0,.57,0);suY.userData.kabuk=1;sc.add(suY);
  const el=[-.55,.55].map((x,i)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.12,1.3,.5),std(i?"#e0452a":"#1b2233",.6,.4));m.position.set(x,.95,0);sc.add(m);return m});
  const gk=new THREE.Mesh(new THREE.BoxGeometry(1.0,.6,.6),std("#f2c46b",0,.5));gk.position.set(0,2.6,0);sc.add(gk);const gkY=yazi("⚡ ELEKTRİK",{boy:.2,renk:"#16213a"});gk.add(gkY);gkY.position.set(0,0,.33);
  const kb=[cizgi([V3(-.55,1.6,0),V3(-.55,2.6,0),V3(-.5,2.6,0)],"#1b2233",1),cizgi([V3(.55,1.6,0),V3(.55,2.6,0),V3(.5,2.6,0)],"#e0452a",1)];kb.forEach(l=>sc.add(l));
  const NB=180,bb=pts(NB,.09,false);sc.add(bb);const BP=bb.geometry.attributes.position.array,BC=bb.geometry.attributes.color.array;const BD=[];for(let i=0;i<NB;i++)BD.push([rnd(),rnd()<2/3,rnd()*2-1,rnd()*2-1]);
  const hY=yazi("H₂",{boy:.4,renk:"#1580bd"});hY.position.set(-.55,1.75,.6);sc.add(hY);const oY=yazi("O₂",{boy:.4,renk:"#e0452a"});oY.position.set(.55,1.75,.6);sc.add(oY);
  const tp=tupH2();tp.position.set(2.2,0,0);sc.add(tp);const kgY=yazi("1 KG",{boy:.32,renk:"#1580bd"});kgY.position.set(2.2,2.6,0);sc.add(kgY);
  const qY=yazi("? kWh",{boy:.55,renk:"#e0452a"});qY.position.set(-.6,1.85,.7);sc.add(qY);
  // molekül (ayir)
  const mol=new THREE.Group();mol.position.set(-1.45,2.15,.6);sc.add(mol);const Oa=new THREE.Mesh(new THREE.SphereGeometry(.3,24,16),std("#e0452a",0,.5));mol.add(Oa);
  const Ha=[0,1].map(i=>{const h=new THREE.Mesh(new THREE.SphereGeometry(.19,20,14),std("#f7f8fa",0,.5));mol.add(h);return h});
  // SÜTUNLAR (x=20): H2 / benzin / kWh / harcanan
  const SX=20;const sut=(h)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.9),std(h,0,.5));sc.add(m);const d=dyazi({boy:.36,renk:h,gen:10});sc.add(d);return{m,d}};
  const sH=sut("#1580bd"),sB=sut("#e0452a"),sE=sut("#13a35a"),sG=sut("#de8400"),sK=sut("#e0452a");
  const tp2=tupH2();tp2.scale.setScalar(.7);sc.add(tp2);const bd=bidonM();sc.add(bd);
  const tY1=yazi("1 KG H₂",{boy:.26,renk:"#16213a"}),tY2=yazi("1 KG BENZİN",{boy:.26,renk:"#16213a"});sc.add(tY1,tY2);
  const x3=yazi("≈ 3×",{boy:.6,renk:"#1580bd"});sc.add(x3);
  const dl=dolapM();sc.add(dl);const gnY=dyazi({boy:.4,renk:"#16213a",gen:10});sc.add(gnY);
  const pY=dyazi({boy:.75,renk:"#13a35a",gen:6});sc.add(pY);
  const HR=[];for(let i=0;i<3;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(.6,.025,6,48),bas("#e0452a",{transparent:true,opacity:0}));m.rotation.x=PI/2;m.userData.kabuk=1;sc.add(m);HR.push(m)}
  const cy=caydanlik();sc.add(cy);const kd=kadranM("#e0452a");kd.scale.setScalar(.55);sc.add(kd);const kdY=dyazi({boy:.36,renk:"#e0452a",gen:6});sc.add(kdY);
  // BASINÇ (x=40): tüp + manometre + su sütunu 7 km
  const BX=40;const tp3=tupH2();tp3.scale.setScalar(.9);tp3.position.set(BX-1.6,0,0);sc.add(tp3);
  const mn=kadranM("#e0452a");mn.scale.setScalar(.5);mn.position.set(BX-.3,1.4,.3);sc.add(mn);const mnY=dyazi({boy:.38,renk:"#e0452a",gen:9});mnY.position.set(BX-.3,2.15,.3);sc.add(mnY);
  const okn=new THREE.Mesh(new THREE.BoxGeometry(2.0,.5,.8),std("#1580bd",0,.6));sc.add(okn);const okH=3.0;
  const su2=new THREE.Mesh(new THREE.BoxGeometry(1.4,okH,.8),new THREE.MeshStandardMaterial({color:L("#6cb8e0"),transparent:true,opacity:.55,roughness:.3}));su2.position.set(BX+1.6,okH/2,0);sc.add(su2);
  const dO=olcu(V3(BX+2.6,okH,0),V3(BX+2.6,.05,0),"≈ 7 KM","#1580bd",{boy:.36,yer:V3(.62,0,0)});sc.add(dO);
  const dY=yazi("OKYANUS DERİNLİĞİ",{boy:.24,renk:"#1580bd"});dY.position.set(BX+1.6,okH+.35,0);sc.add(dY);okn.visible=false;
  const P={lab:{t:V3(0,1.3,0),d:11.5,w:PI/2+.12,p:.18},sut:{t:V3(SX+.5,1.2,0),d:12.5,w:PI/2,p:.12},bas:{t:V3(BX+.5,1.6,0),d:14,w:PI/2+.06,p:.1}};
  const MP={soru:"lab",ayir:"lab",enerji:"sut",kwh:"sut",harca:"sut",hesap:"sut",kayip:"sut",basinc:"bas",son:"sut"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"lab"];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*.12);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  const kol=(s,x,h,yz,on=true)=>{s.m.visible=s.d.visible=on&&h>0;s.m.scale.y=Math.max(.01,h);s.m.position.set(x,h/2,0);s.d.position.set(x,h+.35,.3);if(yz!==undefined)s.d.set(yz)};
  const fmt=v=>Math.round(v).toLocaleString("tr-TR");
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // laboratuvar
    const lv=mod==="soru"||mod==="ayir";qY.visible=mod==="soru";qY.material.opacity=sm(.1,.3,u);hY.visible=oY.visible=mod==="ayir";hY.material.opacity=oY.material.opacity=sm(.45,.6,u);
    bb.visible=lv;if(lv){for(let i=0;i<NB;i++){const[ph,h2,a,b]=BD[i];const q=(ph+t*.5)%1;const x=(h2?-.55:.55)+a*.14+(h2?.12:-.12);BP.set([x,.15+q*1.0,b*.35],i*3);const f=1-sm(.85,1,q);if(h2)BC.set([.55*f,.8*f,.98*f],i*3);else BC.set([.95*f,.45*f,.35*f],i*3)}bb.geometry.attributes.position.needsUpdate=bb.geometry.attributes.color.needsUpdate=true}
    mol.visible=mod==="ayir";const ay=eio(sm(.2,.6,u));Oa.position.set(lerp(0,.5,ay),0,0);Ha.forEach((h,i)=>h.position.set(lerp(i?.24:-.24,-.45,ay),lerp(.24,i?-.17:.17,ay),0));
    kgY.material.opacity=1;
    // sütunlar
    const ev=mod==="enerji";tp2.visible=bd.visible=tY1.visible=tY2.visible=ev;tp2.position.set(SX-1.3,0,1.1);bd.position.set(SX+1.3,0,1.1);tY1.position.set(SX-1.3,-.25,1.6);tY2.position.set(SX+1.3,-.25,1.6);
    const ek=eio(sm(.15,.6,u));kol(sH,SX-1.3,ev?2.4*ek:0,"");kol(sB,SX+1.3,ev?.8*ek:0,"");sH.d.visible=sB.d.visible=false;sH.m.position.z=sB.m.position.z=-.6;
    x3.visible=ev&&u>.6;x3.position.set(SX,2.3,0);x3.material.opacity=sm(.6,.75,u);
    const sc33=2.2/55;// 55 kWh → 2,9 birim
    const kw=mod==="kwh",ha=mod==="harca",he=mod==="hesap",ka=mod==="kayip",so=mod==="son";
    let hE=0,hG=0,hK=0,vE="",vG="",vK="";
    if(kw){hE=33*sc33*eio(sm(.1,.5,u));vE=fmt(33*eio(sm(.1,.5,u)))+" kWh"}
    if(ha){hE=33*sc33;vE="33 kWh";hG=55*sc33*eio(sm(.15,.55,u));vG=fmt(55*eio(sm(.15,.55,u)))+" kWh"}
    if(he||so){hE=33*sc33;vE="33 kWh";hG=55*sc33;vG="55 kWh"}
    if(ka){hE=33*sc33;vE="33 kWh";hK=22*sc33*(1-.5*sm(.5,.9,u));vK="22 kWh"}
    kol(sE,SX-1.0,hE,vE,kw||ha||he||ka||so);kol(sG,SX+.2,hG,vG,ha||he||so);kol(sK,SX+1.4,hK,vK,ka);sE.m.position.z=sG.m.position.z=sK.m.position.z=0;
    if(ka){sE.d.visible=false;sK.m.position.y=hE+hK/2;sK.m.position.x=SX-1.0;sK.d.position.set(SX+.05,hE+hK*.5,.3);sK.d.center=sK.d.center}
    dl.visible=gnY.visible=kw||ha;dl.position.set(SX+1.9,0,0);gnY.position.set(SX+1.9,2.2,0);gnY.set(kw?fmt(66*eio(sm(.5,.85,u)))+" GÜN":fmt(110*eio(sm(.5,.85,u)))+" GÜN");if(ha)dl.position.x=SX+1.6;
    pY.visible=he||so;pY.position.set(SX+1.9,1.4,0);pY.set("%"+fmt(61*eio(sm(he?.45:0,he?.8:.2,u))));if(he||so){sE.m.position.z=.0}
    HR.forEach((m,i)=>{const ph=(t*.45+i/3)%1;m.visible=ka;m.scale.setScalar(.6+ph*1.1);m.position.set(SX-1.0,hE+hK+.1+ph*.6,0);m.scale.multiplyScalar(.8);m.material.opacity=(1-ph)*.85*sm(.1,.3,u)});
    cy.visible=kd.visible=kdY.visible=ka&&u>.45;cy.position.set(SX+1.6,0,0);kd.position.set(SX+1.6,1.75,0);kdY.position.set(SX+1.6,2.55,0);kd.ibre(ka?2*PI*11/12*eio(sm(.5,.9,u)):0);kdY.set(fmt(11*eio(sm(.5,.9,u)))+" SA");
    // basınç
    const bv=mod==="basinc";[tp3,mn,mnY,su2,dO,dY].forEach(x=>x.visible=bv);const bk=eio(sm(.1,.55,u));mn.ibre(bv?bk*1.7*PI:0);mnY.set(fmt(700*bk)+" BAR");
    su2.scale.y=Math.max(.01,bv?sm(.55,.85,u):0);su2.position.y=okH*su2.scale.y/2;dO.ilerle(bv?sm(.6,.95,u):0);dY.material.opacity=sm(.6,.75,u);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>6?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};
/* ---------- NEPTÜN: rüzgâr ne kadar hızlı? (NASA Neptune Facts: >2.000 km/sa, ort. 4,5 milyar km = 30 AU, ışık 4 sa, 1989 Büyük Karanlık Leke Dünya'yı içine alır; Cool Cosmos: Dünya'da en sert ≈ 400 km/sa) ---------- */
function neptunTex(){const c=document.createElement("canvas");c.width=512;c.height=256;const x=c.getContext("2d");
  const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,"#3a68c8");g.addColorStop(.5,"#4f86e6");g.addColorStop(1,"#3762c0");x.fillStyle=g;x.fillRect(0,0,512,256);
  [[28,"#5d94ee"],[66,"#3f72d6"],[104,"#6aa0f2"],[150,"#4479dc"],[192,"#5a8fe8"],[228,"#3a69c9"]].forEach(([y,h])=>{x.fillStyle=h;x.fillRect(0,y-7,512,14)});
  x.fillStyle="rgba(255,255,255,.8)";for(let i=0;i<16;i++){x.beginPath();x.ellipse(rnd()*512,36+rnd()*180,18+rnd()*34,3,0,0,7);x.fill()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.neptun=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#5a6a88"),.8));const dl=new THREE.DirectionalLight(L("#ffffff"),1.4);dl.position.set(6,4,9);sc.add(dl);
  const NT=neptunTex();const R=3;
  const np=new THREE.Mesh(new THREE.SphereGeometry(R,96,64),new THREE.MeshStandardMaterial({map:NT,roughness:.9,metalness:0}));sc.add(np);
  const nY=yazi("NEPTÜN",{boy:.75,renk:"#1580bd"});nY.position.set(0,-R-1.1,1);sc.add(nY);
  const qY=yazi("?",{boy:1.6,renk:"#e0452a"});qY.position.set(1.8,R+.6,0);sc.add(qY);
  const uc0=ucakM();uc0.scale.setScalar(.9);uc0.rotation.z=-PI/2;uc0.position.set(-1.6,R+.45,1);sc.add(uc0);
  // rüzgâr: yüzeye yakın akan parçacıklar + kıvrık oklar
  const NW=900,wp=pts(NW,.16,false);sc.add(wp);const WP=wp.geometry.attributes.position.array,WC=wp.geometry.attributes.color.array;const WD=[];for(let i=0;i<NW;i++)WD.push([rnd()*2*PI,(rnd()*2-1)*1.25,rnd()]);
  const oklar=[-.75,0,.75].map(la=>{const g=yayOk(R*Math.cos(la)*1.12,PI*.15,PI*.85,"#e0452a",0,.03);g.position.y=R*Math.sin(la)*1.05;sc.add(g);return g});
  const hzY=dyazi({boy:.95,renk:"#e0452a",gen:12});hzY.position.set(0,R+1.5,0);sc.add(hzY);
  // Büyük Karanlık Leke + içine sığan Dünya
  const lk=new THREE.Mesh(new THREE.SphereGeometry(1,32,24),bas("#1d3a7a"));lk.scale.set(R*.36,R*.2,.12);lk.position.set(0,-R*.38,R*.92);lk.userData.kabuk=1;sc.add(lk);
  const e0=dunya(R*.17);e0.position.set(0,-R*.38,R*1.08);sc.add(e0);
  const vg=sondaM();vg.scale.setScalar(.8);sc.add(vg);const lyY=yazi("1989 · VOYAGER 2",{boy:.55,renk:"#16213a"});lyY.position.set(0,R+1.5,0);sc.add(lyY);
  // MESAFE (x=-60): Güneş ↓ — Neptün ↑, 30 çentik, ışık atımı
  const MX=-60,SY=-5.2,NYY=5.2;const gs=gunes(.8);gs.position.set(MX,SY,0);sc.add(gs);
  const n2=new THREE.Mesh(new THREE.SphereGeometry(.6,48,32),new THREE.MeshStandardMaterial({map:NT,roughness:.9}));n2.position.set(MX,NYY,0);sc.add(n2);
  const n2Y=yazi("NEPTÜN",{boy:.45,renk:"#1580bd"});n2Y.position.set(MX,NYY+1.0,0);sc.add(n2Y);
  const yolM=cizgi([V3(MX,SY+.8,0),V3(MX,NYY-.6,0)],"#de8400",.9,.18);sc.add(yolM);
  const cent=[];for(let i=1;i<=30;i++){const y=lerp(SY,NYY,i/30);const m=new THREE.Mesh(new THREE.BoxGeometry(.36,.04,.02),bas("#1580bd"));m.position.set(MX,y,0);m.userData.kabuk=1;sc.add(m);cent.push(m)}
  const e1=new THREE.Mesh(new THREE.SphereGeometry(.16,20,14),bas("#13a35a"));e1.position.set(MX+.45,lerp(SY,NYY,1/30),0);e1.userData.kabuk=1;sc.add(e1);
  const e1Y=yazi("DÜNYA",{boy:.32,renk:"#13a35a"});e1Y.position.set(MX+1.3,lerp(SY,NYY,1/30)+.05,0);sc.add(e1Y);
  const ol=olcu(V3(MX-1.1,SY,0),V3(MX-1.1,NYY,0),"",{},{});sc.add(ol);
  const xY=dyazi({boy:.6,renk:"#1580bd",gen:8});xY.position.set(MX+1.7,0,0);sc.add(xY);
  const ism=spr("#f2a52a",1.0,1);sc.add(ism);const saY=dyazi({boy:.62,renk:"#de8400",gen:8});sc.add(saY);
  // SÜTUNLAR (x=40): uçak / Dünya rüzgârı / Neptün rüzgârı
  const SX=40,KS=3.6/2000;const sut=(h)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1.0,1,.9),std(h,0,.5));sc.add(m);const d=dyazi({boy:.36,renk:h,gen:12});sc.add(d);return{m,d}};
  const sU=sut("#1580bd"),sD=sut("#13a35a"),sN=sut("#e0452a");
  const uc1=ucakM();uc1.scale.setScalar(.6);uc1.rotation.z=-PI/2;sc.add(uc1);
  const kas=new THREE.Group();for(let i=0;i<3;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(.18+i*.12,.03,6,40,PI*1.5),bas("#13a35a"));m.rotation.z=i*1.3;m.userData.kabuk=1;kas.add(m)}sc.add(kas);
  const nmini=new THREE.Mesh(new THREE.SphereGeometry(.32,32,24),new THREE.MeshStandardMaterial({map:NT,roughness:.9}));sc.add(nmini);
  const tU=yazi("UÇAK",{boy:.3,renk:"#16213a"}),tD=yazi("DÜNYA RÜZGÂRI",{boy:.26,renk:"#16213a"}),tN=yazi("NEPTÜN",{boy:.3,renk:"#16213a"});sc.add(tU,tD,tN);
  const katY=dyazi({boy:.75,renk:"#e0452a",gen:8});sc.add(katY);
  const blk=[];for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.9,400*KS*.96,.8),std("#13a35a",0,.5));m.visible=false;sc.add(m);blk.push(m)}
  // İSTANBUL–ANKARA (x=80): üstten yol + rüzgâr bulutu + dakika kadranı
  const AX=80,YA=-3.4,YB=3.4;const yolA=tup([V3(AX-1.2,YA,0),V3(AX-.6,YA+1.6,0),V3(AX+.6,YA+2.9,0),V3(AX+.3,YB-1.7,0),V3(AX+1.0,YB,0)],.06,"#5a6170");sc.add(yolA);
  const yolE=new THREE.CatmullRomCurve3([V3(AX-1.2,YA,0),V3(AX-.6,YA+1.6,0),V3(AX+.6,YA+2.9,0),V3(AX+.3,YB-1.7,0),V3(AX+1.0,YB,0)]);
  const ist=new THREE.Mesh(new THREE.SphereGeometry(.2,16,12),bas("#1580bd"));ist.position.set(AX-1.2,YA,0);ist.userData.kabuk=1;sc.add(ist);const ank=ist.clone();ank.position.set(AX+1.0,YB,0);sc.add(ank);
  const iY=yazi("İSTANBUL",{boy:.4,renk:"#1580bd"});iY.position.set(AX-1.2,YA-.6,0);sc.add(iY);const aY=yazi("ANKARA",{boy:.4,renk:"#1580bd"});aY.position.set(AX+1.0,YB+.6,0);sc.add(aY);
  const kmY=yazi("450 KM",{boy:.4,renk:"#de8400"});kmY.position.set(AX-1.6,.4,0);sc.add(kmY);
  const NB=120,bp=pts(NB,.22,false);sc.add(bp);const BP=bp.geometry.attributes.position.array,BC=bp.geometry.attributes.color.array;const BD=[];for(let i=0;i<NB;i++)BD.push([rnd(),rnd()*2-1,rnd()*2-1]);
  const kd=kadranM("#e0452a");kd.scale.setScalar(.75);kd.position.set(AX+2.0,-1.2,0);sc.add(kd);const dkY=dyazi({boy:.45,renk:"#e0452a",gen:8});dkY.position.set(AX+2.0,-.15,0);sc.add(dkY);
  const P={ana:{t:V3(0,0,0),d:23,w:PI/2,p:.12,ky:.12},yakin:{t:V3(0,-R*.3,R*.5),d:21,w:PI/2,p:.05,ky:.12},mes:{t:V3(MX,0,0),d:44,w:PI/2,p:.04,ky:.13},
    sut:{t:V3(SX,2.0,0),d:16,w:PI/2,p:.1,ky:.13},yol:{t:V3(AX+.4,0,0),d:27,w:PI/2,p:.02,ky:.12}};
  const MP={soru:"ana",mesafe:"mes",isik:"mes",ruzgar:"ana",ucak:"sut",dunya:"sut",ankara:"yol",leke:"yakin",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  const fmt=v=>Math.round(v).toLocaleString("tr-TR");
  const kol=(s,x,v,yz,on)=>{const h=v*KS;s.m.visible=s.d.visible=on&&h>.01;s.m.scale.y=Math.max(.01,h);s.m.position.set(x,h/2,0);s.d.position.set(x,h+.4,.3);s.d.set(yz)};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    np.rotation.y=t*.06;
    const ana=["soru","ruzgar","leke","son"].includes(mod);[np,nY].forEach(x=>x.visible=ana);nY.visible=mod==="soru";
    qY.visible=uc0.visible=mod==="soru";qY.material.opacity=sm(.15,.35,u);uc0.position.x=-1.6+Math.sin(t*1.2)*.15;
    const wv=["soru","ruzgar","son","leke"].includes(mod);wp.visible=wv;
    if(wv){const hz=mod==="soru"?.25:1;for(let i=0;i<NW;i++){const[a0,la,r0]=WD[i];const sp=(.6+.5*Math.cos(la*1.6))*hz;const a=a0+t*sp*1.4;const rr=R*(1.03+r0*.05);
      WP.set([Math.cos(a)*Math.cos(la)*rr,Math.sin(la)*rr,Math.sin(a)*Math.cos(la)*rr],i*3);const f=.9;WC.set([f,f,f],i*3)}
      wp.geometry.attributes.position.needsUpdate=wp.geometry.attributes.color.needsUpdate=true}
    oklar.forEach((g,i)=>{g.visible=mod==="ruzgar"||mod==="son";g.rotation.y=-(t*.9+i*.7)%(2*PI)});
    hzY.visible=false;hzY.set("> "+fmt(2000*eio(sm(.15,.6,u)))+" KM/SA");
    const lv=mod==="leke";lk.visible=e0.visible=vg.visible=lv;lyY.visible=false;if(lv){np.rotation.y=0;e0.ayar(t,{rot:1.2});e0.scale.setScalar(sm(.35,.6,u)+.001);vg.position.set(R*.95+u*.3,-R*.15,R*.9);vg.rotation.z=.4;lyY.material.opacity=sm(.05,.25,u)}
    // mesafe
    const mv=mod==="mesafe"||mod==="isik";[gs,n2,n2Y,yolM,e1,e1Y,ol,xY].forEach(x=>x.visible=mv);if(mv){gs.ayar(t,1);n2.rotation.y=t*.1}
    const ck=mod==="mesafe"?sm(.1,.7,u):1;cent.forEach((m,i)=>m.visible=mv&&i/30<ck);ol.ilerle(mv?(mod==="mesafe"?sm(.1,.6,u):1):0);
    xY.set(Math.round(30*ck)+" ×");xY.visible=mod==="mesafe";
    const iv=mod==="isik";ism.visible=saY.visible=iv;if(iv){const k=sm(.1,.75,u);ism.position.set(MX,lerp(SY+.8,NYY-.6,k),.2);saY.position.set(MX+1.6,lerp(SY+.8,NYY-.6,k),0);saY.set((4*k).toFixed(1).replace(".",",")+" SA")}
    // sütunlar
    const uv=mod==="ucak",dv=mod==="dunya";const k1=eio(sm(.1,.45,u)),k2=eio(sm(.45,.8,u));
    kol(sU,SX-1.3,uv?900*k1:0,fmt(900*k1)+" KM/SA",uv);kol(sD,SX-1.3,dv?400*k1:0,fmt(400*k1)+" KM/SA",dv);kol(sN,SX+1.3,(uv||dv)?2000*k2:0,fmt(2000*k2)+" KM/SA",uv||dv);
    uc1.visible=tU.visible=uv;uc1.position.set(SX-1.3,900*KS*k1+1.0,0);tU.position.set(SX-1.3,-.3,.8);
    kas.visible=tD.visible=dv;kas.position.set(SX-1.3,400*KS*k1+1.0,0);kas.rotation.z=-t*3;tD.position.set(SX-1.3,-.3,.8);
    nmini.visible=false;tN.visible=uv||dv;nmini.position.set(SX+1.3,2000*KS*k2+1.05,0);tN.position.set(SX+1.3,-.3,.8);
    katY.visible=(uv||dv)&&u>.8;katY.position.set(SX,4.6,0);katY.set(uv?"≈ 2,2 ×":"5 ×");
    blk.forEach((m,i)=>{const bk=sm(.82+i*.03,.86+i*.03,u);m.visible=dv&&bk>0;m.position.set(SX+.1,400*KS*(i+.5),0);m.scale.setScalar(Math.max(.01,bk))});
    // Ankara
    const av=mod==="ankara";[yolA,ist,ank,iY,aY,kmY,bp,kd,dkY].forEach(x=>x.visible=av);if(av){const k=sm(.1,.85,u);
      for(let i=0;i<NB;i++){const[ph,a,b]=BD[i];const q=cl(k-ph*.08);const p=yolE.getPoint(q);BP.set([p.x+a*.35,p.y+b*.35,.2],i*3);const f=.7+.3*ph;BC.set([f*.4,f*.6,f],i*3)}
      bp.geometry.attributes.position.needsUpdate=bp.geometry.attributes.color.needsUpdate=true;kd.ibre(2*PI*13.5/60*k);dkY.set((13.5*k).toFixed(1).replace(".",",")+" DK")}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>30?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- JEOTERMAL: yerin altına inince kaç derece? (BGS: İngiltere ort. ≈ 27 °C/km; 1 / 3 / 5 km ≈ 40 / 90 / 140 °C; sığ yeraltı 10–25 °C; granitlerde 5 km'de 200 °C'ye kadar; ≈ 5 km'de elektrik üretimine yeter) ---------- */
function katmanTex(){const c=document.createElement("canvas");c.width=64;c.height=512;const x=c.getContext("2d");
  const g=x.createLinearGradient(0,0,0,512);g.addColorStop(0,"#8fbf8a");g.addColorStop(.06,"#d8c49a");g.addColorStop(.35,"#e2a96a");g.addColorStop(.7,"#e0763f");g.addColorStop(1,"#d24a2c");x.fillStyle=g;x.fillRect(0,0,64,512);
  for(let i=0;i<500;i++){x.fillStyle=`rgba(60,40,20,${rnd()*.12})`;x.fillRect(rnd()*64,rnd()*512,2,2)}const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.jeotermal=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const KM=1.0,W=5,DZ=2,DEP=5*KM;
  const blok=new THREE.Mesh(new THREE.BoxGeometry(W,DEP,DZ),[std("#c98a55",0,.9),std("#c98a55",0,.9),std("#8fbf8a",0,.9),std("#c98a55",0,.9),new THREE.MeshStandardMaterial({map:katmanTex(),roughness:.95}),std("#c98a55",0,.9)]);
  blok.position.set(0,-DEP/2,0);sc.add(blok);
  const cizK=[];for(let i=1;i<=5;i++){const y=-i*KM;const l=cizgi([V3(-W/2,y,DZ/2+.01),V3(W/2,y,DZ/2+.01)],"#1b2233",.35,.12);sc.add(l);const ty=yazi(i+" KM",{boy:.32,renk:"#16213a"});ty.position.set(-W/2-.55,y,DZ/2);sc.add(ty);cizK.push(l,ty)}
  const ev=evM();ev.scale.setScalar(1.1);ev.position.set(-1.4,0,0);sc.add(ev);const ks=kisiM({giy:"#1580bd"});ks.scale.setScalar(.6);ks.position.set(-.3,0,.4);sc.add(ks);
  const kuyu=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,DEP,10),std("#5a6170",.5,.5));kuyu.position.set(.9,-DEP/2,DZ/2+.08);sc.add(kuyu);
  const kule=new THREE.Group();[[-.3,-.3],[.3,-.3],[-.3,.3],[.3,.3]].forEach(([a,b])=>{const m=serit(V3(.9+a,0,DZ/2+.08+b*.5),V3(.9,1.3,DZ/2+.08),.03,std("#de8400",.3,.5));kule.add(m)});sc.add(kule);
  const sonda=new THREE.Mesh(new THREE.CylinderGeometry(.16,.16,.42,16),std("#e0452a",.3,.4));sc.add(sonda);
  const tY=dyazi({boy:.62,renk:"#e0452a",gen:8});sc.add(tY);
  const qY=yazi("? °C",{boy:.7,renk:"#e0452a"});qY.position.set(2.1,-KM,DZ/2+.2);sc.add(qY);
  const sig=new THREE.Mesh(new THREE.BoxGeometry(W+.02,.5*KM,DZ+.02),new THREE.MeshBasicMaterial({color:L("#1580bd"),transparent:true,opacity:.28,depthWrite:false}));sig.position.set(0,-.25*KM,0);sig.userData.kabuk=1;sc.add(sig);
  const sigY=yazi("10–25 °C",{boy:.55,renk:"#1580bd"});sigY.position.set(1.9,-.3*KM,DZ/2+.3);sc.add(sigY);
  const grY=yazi("+27 °C / KM",{boy:.5,renk:"#de8400"});sc.add(grY);
  const okA=okM("#e0452a",.05);okA.rotation.z=-PI/2;sc.add(okA);
  const gra=new THREE.Mesh(new THREE.SphereGeometry(1,32,20),bas("#b8322a",{transparent:true,opacity:.55}));gra.scale.set(1.6,.5,.6);gra.position.set(-1.0,-DEP+.45,DZ/2-.3);gra.userData.kabuk=1;sc.add(gra);
  const graY=yazi("GRANİT ≈ 200 °C",{boy:.4,renk:"#b8322a"});graY.position.set(-1.0,-DEP-.35,DZ/2+.3);sc.add(graY);
  const cy=caydanlik();cy.scale.setScalar(.8);sc.add(cy);const cyY=yazi("100 °C",{boy:.34,renk:"#1580bd"});sc.add(cyY);
  // elektrik: santral + sıcak su yukarı + buhar + ışıklı ev
  const fb=fabrikaM();fb.scale.setScalar(.45);fb.position.set(1.6,0,-.2);sc.add(fb);
  const NS=70,su=pts(NS,.18,false);sc.add(su);const SP=su.geometry.attributes.position.array,SC2=su.geometry.attributes.color.array;
  const bh=[0,1,2,3].map(i=>{const s=spr("#ffffff",.6,.6);sc.add(s);return s});
  const am=ampul();am.scale.setScalar(.9);am.position.set(-1.4,1.45,0);sc.add(am);const sY=yazi("⚡ ELEKTRİK",{boy:.4,renk:"#de8400"});sY.position.set(0,2.6,0);sc.add(sY);
  // KAT (x=30): 12 katlı bina + 37 m + 1 °C
  const KX=30;const bn=binaM(12,"#c9ccd3");bn.scale.setScalar(.5);bn.position.set(KX,0,0);sc.add(bn);
  const bO=olcu(V3(KX+.75,0,0),V3(KX+.75,6.04,0),"≈ 37 M","#de8400",{boy:.42,yer:V3(.85,0,0)});sc.add(bO);
  const bY=dyazi({boy:.6,renk:"#e0452a",gen:8});bY.position.set(KX,6.8,0);sc.add(bY);
  // derinlik → sıcaklık (BGS: 1 km 40, 3 km 90, 5 km 140)
  const TK=[[0,12],[1,40],[3,90],[5,140]];const sic=d=>{for(let i=1;i<TK.length;i++)if(d<=TK[i][0]){const[a,ta]=TK[i-1],[b,tb]=TK[i];return lerp(ta,tb,(d-a)/(b-a))}return 140};
  const der=(m,u)=>{switch(m){case"derin":return eio(sm(.1,.75,u));case"bir":case"son":return 1;case"uc":return lerp(1,3,eio(sm(.1,.75,u)));case"bes":return lerp(3,5,eio(sm(.1,.6,u)));case"yuzey":return .3;default:return 0}};
  const P={tum:{t:V3(0,-2.0,0),d:21,w:PI/2+.08,p:.1,ky:.1},kat:{t:V3(KX,3.2,0),d:19,w:PI/2,p:.05,ky:.1},yuz:{t:V3(0,-1.8,0),d:19,w:PI/2+.1,p:.06,ky:.12}};
  const takip=[];
  const tq=cam(46);const poz=(m,u)=>{if(takip.includes(m)){const y=-der(m,u)*KM;orb(tq,V3(.3,y+.3,0),15.5,PI/2+.06,.06);kaydir(tq,1.7)}else{const A=P[m==="kat"?"kat":"tum"];orb(tq,A.t,A.d,A.w+(u||0)*.03,A.p);kaydir(tq,A.d*A.ky)}return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const d=der(mod,u),sv=["yuzey","derin","bir","uc","bes","son"].includes(mod);
    sonda.visible=tY.visible=sv;sonda.position.set(.9,-d*KM,DZ/2+.08);tY.position.set(2.05,-d*KM+.05,DZ/2+.3);tY.set(Math.round(sic(d))+" °C");
    qY.visible=mod==="soru";qY.material.opacity=sm(.15,.35,u);
    sig.visible=sigY.visible=mod==="yuzey";sig.material.opacity=.28*sm(.1,.3,u);if(mod==="yuzey"){tY.visible=false}
    grY.visible=okA.visible=mod==="derin";grY.position.set(-1.25,-d*KM+.9,DZ/2+.3);okA.position.set(.45,-d*KM+.6,DZ/2+.2);okA.boy(.6);
    gra.visible=mod==="bes"&&u>.55;graY.visible=false;gra.material.opacity=.55*sm(.55,.7,u);
    cy.visible=cyY.visible=mod==="uc"&&u>.6;cy.position.set(-1.3,-d*KM-.35,DZ/2+.45);cyY.position.set(-1.3,-d*KM+.75,DZ/2+.45);
    const ev2=mod==="elektrik";fb.visible=su.visible=am.visible=ev2;sY.visible=false;bh.forEach((s,i)=>{s.visible=ev2;const ph=(t*.35+i/4)%1;s.position.set(1.6+.56,1.6+ph*.9,-.4);s.scale.setScalar(.4+ph*.8);s.material.opacity=(1-ph)*.7});
    if(ev2){for(let i=0;i<NS;i++){const ph=(i/NS+t*.25)%1;SP.set([.9,-DEP*(1-ph),DZ/2+.25],i*3);const f=1;SC2.set([f,.35+.4*ph,.2],i*3)}su.geometry.attributes.position.needsUpdate=su.geometry.attributes.color.needsUpdate=true;am.cam.opacity=.4+.55*sm(.4,.6,u);sY.material.opacity=sm(.3,.5,u)}
    ev.visible=ks.visible=mod!=="elektrik"||true;am.visible=ev2;
    const kv=mod==="kat";bO.ilerle(kv?sm(.15,.6,u):0);bY.visible=kv;bY.set("+"+(sm(.55,.75,u)>.5?"1":"0")+" °C");
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ---------- EUROPA: Ay'dan küçük uyduda 2 kat su (NASA Europa Facts / Clipper FAQ: çap 3.100 km ≈ Ay'ın %90'ı; buz 15–25 km; okyanus 60–150 km; ≈ 2 × Dünya okyanusları; 50–140 K; Jüpiter'e 671.000 km, 3,5 gün; Clipper 14.10.2024 → 2030 | NOAA: ort. okyanus derinliği 3.682 m) ---------- */
function europaTex(){const c=document.createElement("canvas");c.width=1024;c.height=512;const x=c.getContext("2d");x.fillStyle="#ece3d2";x.fillRect(0,0,1024,512);
  for(let i=0;i<60;i++){x.fillStyle=`rgba(${190+rnd()*30|0},${150+rnd()*30|0},${110+rnd()*20|0},${.12+rnd()*.2})`;x.beginPath();x.ellipse(rnd()*1024,rnd()*512,20+rnd()*90,10+rnd()*40,rnd()*3,0,7);x.fill()}
  for(let i=0;i<70;i++){x.strokeStyle=`rgba(${140+rnd()*30|0},${70+rnd()*25|0},${40},${.45+rnd()*.4})`;x.lineWidth=1+rnd()*3;x.beginPath();let px=rnd()*1024,py=rnd()*512;x.moveTo(px,py);const a=rnd()*6.283;
    for(let k=0;k<6;k++){px+=Math.cos(a+k*.15*(rnd()-.5))*60;py+=Math.sin(a+k*.15*(rnd()-.5))*30;x.lineTo(px,py)}x.stroke()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.europa=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.8));const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(6,5,9);sc.add(dl);
  const ET=europaTex(),R=3;const eu=new THREE.Group();sc.add(eu);
  const em=new THREE.MeshStandardMaterial({map:ET,roughness:.85});
  const arka=new THREE.Mesh(new THREE.SphereGeometry(R,96,64,PI,PI),em);eu.add(arka);
  const on=new THREE.Mesh(new THREE.SphereGeometry(R,96,64,0,PI),em);eu.add(on);
  // kesit yüzü (z=0): buz / okyanus / kaya (ölçek abartılı)
  const kes=new THREE.Group();eu.add(kes);const RB=.86*R,RO=.6*R;
  const kBuz=new THREE.Mesh(new THREE.RingGeometry(RB,R,96),bas("#eef6fb",{side:THREE.DoubleSide}));
  const kOk=new THREE.Mesh(new THREE.RingGeometry(RO,RB,96),bas("#2f7fd0",{side:THREE.DoubleSide}));
  const kKa=new THREE.Mesh(new THREE.CircleGeometry(RO,96),bas("#a77a52",{side:THREE.DoubleSide}));
  const kCe=new THREE.Mesh(new THREE.CircleGeometry(RO*.45,64),bas("#7d5238",{side:THREE.DoubleSide}));[kBuz,kOk,kKa,kCe].forEach((m,i)=>{m.position.z=.004*(i+1);kes.add(m)});
  const kc=cizgi(Array.from({length:97},(_,i)=>V3(Math.cos(i/96*2*PI)*R,Math.sin(i/96*2*PI)*R,.03)),"#1b2233",1);kes.add(kc);
  const NW=420,wp=pts(NW,.14,false);kes.add(wp);const WP=wp.geometry.attributes.position.array,WC=wp.geometry.attributes.color.array;const WD=[];for(let i=0;i<NW;i++)WD.push([rnd()*2*PI,RO+.08+rnd()*(RB-RO-.16),.4+rnd()*.6]);
  const buzY=yazi("BUZ · 15–25 KM",{boy:.5,renk:"#1580bd"});buzY.position.set(0,-R-.75,.3);sc.add(buzY);
  const okY=yazi("OKYANUS · 60–150 KM",{boy:.5,renk:"#1580bd"});okY.position.set(0,-R-1.45,.3);sc.add(okY);
  const ok1=okM("#e0452a",.04);ok1.rotation.z=-PI*.62;ok1.position.set(-2.1,R+.45,.3);ok1.boy(.45);sc.add(ok1);
  const tY=dyazi({boy:.85,renk:"#1580bd",gen:9});tY.position.set(0,-R-.9,.5);sc.add(tY);
  const euY=yazi("EUROPA",{boy:.6,renk:"#16213a"});euY.position.set(0,-R-.75,1);sc.add(euY);
  // soru: Jüpiter + yörünge
  const jp=jupiter(4);jp.position.set(-7,1,-6);sc.add(jp);
  const qY=yazi("?",{boy:1.6,renk:"#e0452a"});qY.position.set(2.4,3.4,0);sc.add(qY);
  // çap: Ay yanında
  const ay=new THREE.Mesh(new THREE.SphereGeometry(R/.89,64,48),std("#b9bcc4",0,.9));ay.position.set(4.3,0,0);sc.add(ay);
  const ayY=yazi("AY",{boy:.55,renk:"#16213a"});sc.add(ayY);
  const oE=olcu(V3(-R,-R-.5,0),V3(R,-R-.5,0),"3.100 KM","#de8400",{boy:.45,yer:V3(0,-.45,0)});sc.add(oE);
  const oA=olcu(V3(4.3-R/.89,-R-.5,0),V3(4.3+R/.89,-R-.5,0),"3.474 KM","#5a6170",{boy:.45,yer:V3(0,-.45,0)});sc.add(oA);
  // soğuk: dondurucu
  const dp=dolapM();dp.scale.setScalar(1.3);sc.add(dp);const dpY=yazi("−18 °C",{boy:.5,renk:"#1580bd"});sc.add(dpY);
  // EVEREST (x=40): buz sütunu 25 km vs üst üste Everest (1 km = .2)
  const XE=40,KK=.2;const bz=new THREE.Mesh(new THREE.BoxGeometry(1.3,1,1.0),std("#dfeef8",0,.4));sc.add(bz);
  const b15=cizgi([V3(XE-1.6-.8,15*KK,.6),V3(XE-1.6+.8,15*KK,.6)],"#1580bd",1,.1);sc.add(b15);const b15Y=yazi("15 KM",{boy:.32,renk:"#1580bd"});b15Y.position.set(XE-3.0,15*KK,.6);sc.add(b15Y);
  const b25Y=yazi("25 KM",{boy:.32,renk:"#1580bd"});b25Y.position.set(XE-3.0,25*KK,.6);sc.add(b25Y);
  const evs=[0,1,2].map(i=>{const m=everestM(8.849*KK);m.position.set(XE+1.2,i*8.849*KK,0);sc.add(m);return m});
  const evY=dyazi({boy:.55,renk:"#5a6170",gen:12});evY.position.set(XE+1.2,-.6,0);sc.add(evY);const bzY=yazi("BUZ",{boy:.4,renk:"#1580bd"});bzY.position.set(XE-1.6,-.6,0);sc.add(bzY);
  // DERİNLİK (x=80): Dünya ort. 3,7 km vs Europa ≈ 100 km (1 km = .06)
  const XD=80,KD=.036;const sut=(h)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1.3,1,1.0),std(h,0,.5));sc.add(m);const d=dyazi({boy:.42,renk:h,gen:10});sc.add(d);return{m,d}};
  const sDn=sut("#13a35a"),sEu=sut("#1580bd");const dmini=dunya(.55);dmini.position.set(XD-1.6,-1.1,0);sc.add(dmini);
  const emini=new THREE.Mesh(new THREE.SphereGeometry(.55,48,32),new THREE.MeshStandardMaterial({map:ET,roughness:.85}));emini.position.set(XD+1.6,-1.1,0);sc.add(emini);
  const katY=dyazi({boy:.8,renk:"#e0452a",gen:8});katY.position.set(XD-1.6,2.0,0);sc.add(katY);
  // SU (x=120): Dünya + okyanus suyu küresi vs Europa + 2 kat su küresi
  const XS=120;const dW=dunya(1.6);dW.position.set(XS-3.2,0,0);sc.add(dW);const eW=new THREE.Mesh(new THREE.SphereGeometry(.42*1.6,48,32),new THREE.MeshStandardMaterial({map:ET,roughness:.85}));eW.position.set(XS+3.2,0,0);sc.add(eW);
  const su1=new THREE.Mesh(new THREE.SphereGeometry(.45,32,24),std("#2f7fd0",0,.3));sc.add(su1);const su2=new THREE.Mesh(new THREE.SphereGeometry(.45*1.26,32,24),std("#2f7fd0",0,.3));sc.add(su2);
  const s1Y=yazi("DÜNYA OKYANUSLARI",{boy:.36,renk:"#16213a"});s1Y.position.set(XS-3.2,-2.4,0);sc.add(s1Y);const s2Y=yazi("EUROPA",{boy:.36,renk:"#16213a"});s2Y.position.set(XS+3.2,-2.4,0);sc.add(s2Y);
  const s2K=dyazi({boy:.75,renk:"#e0452a",gen:8});s2K.position.set(XS+3.2,4.6,0);sc.add(s2K);
  // CLIPPER: sonda Europa'ya yaklaşır
  const sd=sondaM();sd.scale.setScalar(.9);sc.add(sd);const yilY=dyazi({boy:.6,renk:"#de8400",gen:6});sc.add(yilY);const clY=yazi("EUROPA CLIPPER",{boy:.42,renk:"#16213a"});sc.add(clY);
  const P={ana:{t:V3(0,0,0),d:25,w:PI/2,p:.08,ky:.15},soru:{t:V3(-3.5,.5,-2.5),d:34,w:PI/2+.2,p:.1,ky:.15},cap:{t:V3(.7,0,0),d:33,w:PI/2,p:.04,ky:.15},
    kes:{t:V3(0,0,0),d:26,w:PI/2+.32,p:.06,ky:.15},buz:{t:V3(XE,2.8,0),d:17,w:PI/2,p:.06,ky:.14},der:{t:V3(XD,1.6,0),d:15,w:PI/2,p:.05,ky:.16},su:{t:V3(XS,.6,0),d:25,w:PI/2,p:.05,ky:.15}};
  const MP={soru:"soru",cap:"cap",buz:"buz",soguk:"ana",okyanus:"kes",dunya:"der",hesap:"der",su:"su",clipper:"ana",son:"kes"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  const fmt=v=>Math.round(v).toLocaleString("tr-TR");
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const ana=["soru","cap","soguk","okyanus","clipper","son"].includes(mod);eu.visible=ana;
    const kv=mod==="okyanus"||mod==="son";kes.visible=kv;on.visible=!kv;arka.rotation.y=on.rotation.y=kv?0:t*.05;
    if(kv){for(let i=0;i<NW;i++){const[a0,r,s]=WD[i];const a=a0+t*.25*s;WP.set([Math.cos(a)*r,Math.sin(a)*r,.05],i*3);WC.set([.85,.95,1],i*3)}wp.geometry.attributes.position.needsUpdate=wp.geometry.attributes.color.needsUpdate=true}
    buzY.visible=mod==="okyanus";ok1.visible=false;buzY.material.opacity=sm(.0,.2,u);okY.visible=mod==="okyanus";okY.material.opacity=sm(.3,.5,u);
    euY.visible=mod==="cap";jp.visible=mod==="soru";jp.ayar(t,0);
    qY.visible=mod==="soru";qY.material.opacity=sm(.15,.35,u);
    if(mod==="soru"){const a=.35+u*.35;eu.position.set(-7+Math.cos(a)*9,1,-6+Math.sin(a)*9);eu.scale.setScalar(.4)}else{eu.position.set(0,0,0);eu.scale.setScalar(1)}
    const cv=mod==="cap";ay.visible=ayY.visible=cv;oE.ilerle(cv?sm(.1,.5,u):0);oA.ilerle(cv?sm(.45,.85,u):0);oE.visible=oA.visible=cv;ayY.position.set(4.0,R/.89+.6,0);if(cv){eu.position.x=-2.6;ay.position.x=4.0}
    if(cv){oE.position.x=-2.6;oA.position.x=-.3}
    const sg=mod==="soguk";dp.visible=dpY.visible=sg;dp.position.set(5.2,-2.4,0);dpY.position.set(5.2,0.4,.5);dpY.material.opacity=sm(.5,.7,u);
    tY.visible=sg;tY.set(sg?("−"+fmt(220*eio(sm(.05,.5,u)))+" °C"):"");
    // Everest
    const bv=mod==="buz";[bz,b15,b15Y,b25Y,evY,bzY].forEach(x=>x.visible=bv);const bk=eio(sm(.05,.4,u));bz.scale.y=Math.max(.01,25*KK*bk);bz.position.set(XE-1.6,25*KK*bk/2,0);
    let n=0;evs.forEach((m,i)=>{const k=sm(.4+i*.15,.5+i*.15,u);m.visible=bv&&k>0;m.scale.setScalar(Math.max(.01,k));if(k>.5)n=i+1});evY.set(n+" × EVEREST");
    // derinlik
    const dv=mod==="dunya"||mod==="hesap";[sDn.m,sDn.d,dmini,emini].forEach(x=>x.visible=dv);sEu.m.visible=sEu.d.visible=emini.visible=mod==="hesap";dmini.ayar(t,{rot:1});emini.rotation.y=t*.1;
    const k1=mod==="dunya"?eio(sm(.1,.5,u)):1,k2=mod==="hesap"?eio(sm(.1,.6,u)):0;
    const h1=3.682*KD*k1;sDn.m.scale.y=Math.max(.01,h1);sDn.m.position.set(XD-1.6,-.3+h1/2,0);sDn.d.position.set(XD-1.6,-.3+h1+.45,.5);sDn.d.set((3.7*k1).toFixed(1).replace(".",",")+" KM");
    const h2=100*KD*k2;sEu.m.scale.y=Math.max(.01,h2);sEu.m.position.set(XD+1.6,-.3+h2/2,0);sEu.d.position.set(XD+1.6,-.3+h2+.45,.5);sEu.d.set(fmt(100*k2)+" KM");
    dmini.position.y=emini.position.y=-1.15;katY.visible=mod==="hesap"&&u>.6;katY.set("≈ 27 ×");
    // su
    const sv=mod==="su";[dW,eW,su1,su2,s1Y,s2Y,s2K].forEach(x=>x.visible=sv);if(sv){dW.ayar(t,{rot:1});eW.rotation.y=t*.1;const a=sm(.1,.5,u),b=sm(.45,.85,u);
      su1.position.set(XS-3.2,lerp(0,3.0,a),0);su1.scale.setScalar(Math.max(.01,a));su2.position.set(XS+3.2,lerp(0,3.0,b),0);su2.scale.setScalar(Math.max(.01,b));s2K.visible=u>.8;s2K.set("≈ 2 ×")}
    // clipper
    const clv=mod==="clipper";sd.visible=yilY.visible=clY.visible=clv;if(clv){const k=eio(sm(.05,.85,u));sd.position.set(lerp(-6,-4.2,k),lerp(3.2,.9,k),lerp(4,2,k));sd.rotation.set(.3,t*.3,.5);
      yilY.position.set(sd.position.x,sd.position.y+1.0,sd.position.z);yilY.set(String(Math.round(lerp(2024,2030,k))));clY.position.set(sd.position.x,sd.position.y-1.0,sd.position.z)}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- FREN: durunca hız enerjisi nereye gider? (E = ½mv²: 1.500 kg, 50 km/sa = 13,9 m/sn → ≈ 145.000 J ≈ 40 Wh ≈ 2 telefon (19 Wh); 100 km/sa → 4× ≈ 161 Wh ≈ 8 telefon; DOE/fueleconomy.gov: frende ısı, EV'de rejeneratif fren, şehir içinde net ≈ %32 geri) ---------- */
S.fren=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const yol=new THREE.Mesh(new THREE.BoxGeometry(44,.1,3.2),std("#8a8f9a",0,.9));yol.position.set(0,-.05,0);sc.add(yol);
  for(let i=-10;i<=10;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(1.0,.02,.12),bas("#f7f8fa"));m.position.set(i*2,.01,0);m.userData.kabuk=1;sc.add(m)}
  const ar=araba();ar.scale.setScalar(2);ar.position.z=.75;sc.add(ar);
  const hzY=dyazi({boy:.62,renk:"#de8400",gen:12});sc.add(hzY);const kgY=yazi("1.500 KG",{boy:.55,renk:"#16213a"});sc.add(kgY);
  const vOk=okM("#e0452a",.07);sc.add(vOk);const vY=yazi("v",{boy:.7,renk:"#e0452a",font:'italic 700 64px "Space Mono"'});sc.add(vY);
  const qY=yazi("?",{boy:1.4,renk:"#e0452a"});sc.add(qY);
  const izF=[0,1].map(i=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1,.015,.16),bas("#2a2f3a",{transparent:true,opacity:.7}));m.userData.kabuk=1;sc.add(m);return m});
  // enerji sütunu + telefonlar
  const KS=.03,SX=4.2;const sut=new THREE.Mesh(new THREE.BoxGeometry(1.1,1,1.0),std("#f0a020",0,.5));sc.add(sut);const sY=dyazi({boy:.5,renk:"#de8400",gen:12});sc.add(sY);
  const tels=[];for(let i=0;i<8;i++){const p=telefon();p.scale.setScalar(.62);sc.add(p);tels.push(p)}
  const kat4=dyazi({boy:.7,renk:"#e0452a",gen:6});sc.add(kat4);
  // DİSK (x=40): fren diski + kaliper, ısınma
  const DX=40;const dg=new THREE.Group();dg.position.set(DX,2.2,0);sc.add(dg);
  const dm=std("#9aa3b5",.6,.35);const ds=new THREE.Mesh(new THREE.CylinderGeometry(1.8,1.8,.18,64),dm);ds.rotation.x=PI/2;dg.add(ds);
  const delik=[];for(let i=0;i<10;i++){const a=i/10*2*PI;const h=new THREE.Mesh(new THREE.CylinderGeometry(.1,.1,.2,12),bas("#3a4152"));h.rotation.x=PI/2;h.position.set(Math.cos(a)*1.2,Math.sin(a)*1.2,.01);h.userData.kabuk=1;ds.add(h);delik.push(h)}
  const gob=new THREE.Mesh(new THREE.CylinderGeometry(.6,.6,.3,32),std("#5a6170",.5,.4));gob.rotation.x=PI/2;dg.add(gob);
  const kal=new THREE.Mesh(new THREE.BoxGeometry(.9,1.3,.6),std("#e0452a",.2,.5));kal.position.set(1.55,.2,0);dg.add(kal);
  const hal=[0,1,2,3].map(i=>{const m=new THREE.Mesh(new THREE.TorusGeometry(1,.035,8,64),bas("#e0452a",{transparent:true,opacity:0}));m.userData.kabuk=1;dg.add(m);return m});
  const isY=dyazi({boy:.55,renk:"#e0452a",gen:10});isY.position.set(DX,-.7,0);sc.add(isY);
  // REGEN (x=80): araba + akü, yeşil enerji akışı; % çubuğu
  const RX=80;const ar2=araba();ar2.scale.setScalar(2);ar2.position.set(RX-1.5,0,.75);sc.add(ar2);
  const aku=new THREE.Group();aku.position.set(RX-1.5,2.8,0);sc.add(aku);const akB=new THREE.Mesh(new THREE.BoxGeometry(1.8,.8,.6),std("#eef1f6",.1,.5));aku.add(akB);
  const akU=new THREE.Mesh(new THREE.BoxGeometry(.2,.3,.3),std("#5a6170",.3,.5));akU.position.x=1.0;aku.add(akU);
  const akD=new THREE.Mesh(new THREE.BoxGeometry(1,.62,.62),std("#13a35a",0,.5));aku.add(akD);
  const NP=60,ep=pts(NP,.28,false);sc.add(ep);const EP=ep.geometry.attributes.position.array,EC=ep.geometry.attributes.color.array;
  const jY=yazi("MOTOR → JENERATÖR",{boy:.4,renk:"#13a35a"});jY.position.set(RX-1.5,-.7,1);sc.add(jY);
  const bar0=new THREE.Mesh(new THREE.BoxGeometry(6,.6,.5),std("#d9dce3",0,.6));bar0.position.set(RX,1.4,0);sc.add(bar0);
  const bar1=new THREE.Mesh(new THREE.BoxGeometry(1,.64,.54),std("#13a35a",0,.5));sc.add(bar1);const pY=dyazi({boy:.7,renk:"#13a35a",gen:8});pY.position.set(RX,2.5,0);sc.add(pY);
  const sehY=yazi("ŞEHİR İÇİ",{boy:.36,renk:"#16213a"});sehY.position.set(RX,.5,0);sc.add(sehY);
  const P={yol:{t:V3(2.3,1.3,0),d:20,w:PI/2+.15,p:.08,ky:.15},soru:{t:V3(0,1.2,0),d:19,w:PI/2+.2,p:.08,ky:.15},disk:{t:V3(DX,1.8,0),d:21,w:PI/2+.12,p:.05,ky:.13},reg:{t:V3(RX,1.6,0),d:21,w:PI/2+.1,p:.08,ky:.09}};
  const MP={soru:"soru",kutle:"yol",formul:"yol",hesap:"yol",telefon:"yol",hiz:"yol",isi:"disk",regen:"reg",yuzde:"reg",son:"yol"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"yol"];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  const fmt=v=>Math.round(v).toLocaleString("tr-TR");
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // araba hareketi: soru'da durana kadar fren; kutle/formul'da sabit hızla geçiş
    let x=0,v=0;if(mod==="soru"){const k=sm(.1,.85,u);x=lerp(-6,0,1-Math.pow(1-k,2));v=50*(1-k)}else if(mod==="kutle"||mod==="formul"){x=lerp(-.6,.6,u);v=50}else if(mod==="hiz"){x=lerp(-.6,.6,u);v=100}
    ar.position.x=x;ar.teker.forEach(w=>w.rotation.y=0);ar.teker.forEach(w=>{w.rotation.z=0});ar.teker.forEach(w=>w.rotateY(-(x*2.6)));
    hzY.visible=["soru","kutle","formul","hiz"].includes(mod);hzY.position.set(x,2.55,0);hzY.set(mod==="kutle"&&u>.5?"≈ 13,9 M/SN":fmt(v)+" KM/SA");
    kgY.visible=mod==="kutle"||mod==="formul";kgY.position.set(x,3.3,0);kgY.material.opacity=sm(.05,.25,u);
    vOk.visible=vY.visible=mod==="formul";vOk.position.set(x+1.8,.8,.75);vOk.boy(.8+.25*Math.sin(t*4));vY.position.set(x+2.4,1.5,.75);
    qY.visible=mod==="soru";qY.position.set(1.6,3.2,0);qY.material.opacity=sm(.75,.9,u);
    izF.forEach((m,i)=>{const b=mod==="soru"?sm(.45,.85,u):0;m.visible=b>0;const L0=Math.max(.01,b*3);m.scale.x=L0;m.position.set(x-1.6-L0/2,.012,.75+(i?-.8:.8)*.75*1.0)});
    // sütun + telefonlar
    const yv=["hesap","telefon","hiz","son"].includes(mod);const wh=mod==="hiz"?lerp(40.2,160.8,eio(sm(.15,.6,u))):(mod==="hesap"?40.2*eio(sm(.1,.6,u)):40.2);
    sut.visible=sY.visible=yv;sut.scale.y=Math.max(.01,wh*KS);sut.position.set(SX,wh*KS/2,0);sY.position.set(SX,wh*KS+.45,.6);
    sY.set(mod==="hesap"&&u<.35?fmt(145000*eio(sm(.1,.6,u)))+" J":fmt(wh)+" WH");
    const nT=mod==="hiz"?8:((mod==="telefon"||mod==="son")?2:0);
    tels.forEach((p,i)=>{p.visible=i<nT;if(i>=nT)return;const col=i%4,row=Math.floor(i/4);p.position.set(SX+1.1+col*.62,1.05+row*1.05,0);
      const k=mod==="hiz"?sm(.55+i*.05,.62+i*.05,u):(mod==="telefon"?sm(.2+i*.3,.45+i*.3,u):1);p.ekran.ciz(i===1&&mod!=="hiz"?Math.min(k,1)*1.0:k)});
    kat4.visible=mod==="hiz"&&u>.55;kat4.position.set(SX,5.6,0);kat4.set("4 ×");
    // disk
    const dv=mod==="isi";dg.visible=isY.visible=dv;if(dv){const sp=1-sm(.1,.7,u);ds.rotation.y=0;ds.rotation.z=0;ds.rotateY(-(t*6*sp+u*3));const h=sm(.15,.75,u);
      dm.color=L("#9aa3b5").lerp(L("#ff5a22"),h);dm.emissive=L("#ff3a10");dm.emissiveIntensity=h*.5;
      hal.forEach((m,i)=>{const ph=(t*.5+i/4)%1;m.scale.setScalar(1.9+ph*1.0);m.material.opacity=h*(1-ph)*.8});isY.set(h>.3?"ISI 🔥":"")}
    // regen / yüzde
    const rv=mod==="regen"||mod==="yuzde";[ar2,aku,jY,ep].forEach(x=>x.visible=mod==="regen");const dol=sm(.2,.9,u);akD.scale.x=Math.max(.01,dol*1.6);akD.position.x=-.8+dol*.8;
    jY.material.opacity=mod==="regen"?sm(.1,.3,u):1;
    if(mod==="regen"){for(let i=0;i<NP;i++){const ph=(i/NP+t*.6)%1;const w=i%2?.8:-.8;const a=V3(RX-1.5+w*1.0,.4,.75),b=V3(RX-1.5,2.8,0);const p=a.clone().lerp(b,ph);EP.set([p.x,p.y,p.z+.4],i*3);EC.set([.1,.8,.4],i*3)}ep.geometry.attributes.position.needsUpdate=ep.geometry.attributes.color.needsUpdate=true}
    const yz=mod==="yuzde";[bar0,bar1,pY,sehY].forEach(x=>x.visible=yz);const pk=eio(sm(.15,.6,u))*.32;bar1.scale.x=Math.max(.01,6*pk);bar1.position.set(RX-3+3*pk,1.4,0);pY.set("% "+Math.round(pk*100));
    ar2.position.x=RX-1.5;
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- TİTAN: kanatla uçabilir misin? (NASA: r 2.575 km, Ay'dan %50 geniş, −179 °C, basınç +%60 ≈ denizde 15 m; JPL GM → g ≈ 1,35 m/s² ≈ 1/7; ρ ≈ 5,3 kg/m³ ≈ 4,4 × Dünya; kaldırma/ağırlık ≈ 30×; Planetary Society: kanatla uçmanın en kolay yeri) ---------- */
function titanTex(){const c=document.createElement("canvas");c.width=1024;c.height=512;const x=c.getContext("2d");x.fillStyle="#dba24f";x.fillRect(0,0,1024,512);
  const r=["#e2ad5e","#d3953f","#e8b96f","#cf8d38","#e0a654"];for(let i=0;i<16;i++){x.fillStyle=r[i%5];x.globalAlpha=.55;x.fillRect(0,i*32+rnd()*10,1024,18+rnd()*20)}x.globalAlpha=1;
  for(let i=0;i<40;i++){x.fillStyle=`rgba(${150+rnd()*30|0},${95+rnd()*25|0},${45},${.15+rnd()*.2})`;x.beginPath();x.ellipse(rnd()*1024,120+rnd()*280,20+rnd()*80,8+rnd()*25,0,0,7);x.fill()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
function kanatM(){const g=new THREE.Group();const sh=new THREE.Shape();sh.moveTo(0,0);sh.lineTo(1.25,.18);sh.lineTo(1.5,-.05);sh.lineTo(1.1,-.3);sh.lineTo(.6,-.42);sh.lineTo(0,-.32);sh.lineTo(0,0);
  const m=new THREE.MeshStandardMaterial({color:L("#f6f2e8"),roughness:.6,side:THREE.DoubleSide});const w=[1,-1].map(s=>{const p=new THREE.Group();const k=new THREE.Mesh(new THREE.ShapeGeometry(sh),m);k.scale.x=s;p.add(k);
    for(let i=1;i<4;i++){const l=cizgi([V3(0,-.08*i,.01),V3(s*(1.4-i*.25),-.05-i*.08,.01)],"#c9b89a",1);p.add(l)}p.position.set(s*.2,1.42,-.05);g.add(p);return p});
  g.cirp=a=>{w[0].rotation.z=a;w[1].rotation.z=-a};return g}
S.titan=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.8));const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(6,5,9);sc.add(dl);
  const R=3;const ti=new THREE.Group();sc.add(ti);const tg=new THREE.Mesh(new THREE.SphereGeometry(R,96,64),new THREE.MeshStandardMaterial({map:titanTex(),roughness:.9}));ti.add(tg);
  const pus=new THREE.Mesh(new THREE.SphereGeometry(R*1.07,64,48),new THREE.MeshBasicMaterial({color:L("#f3c77e"),transparent:true,opacity:.28,depthWrite:false}));pus.userData.kabuk=1;ti.add(pus);
  const tiY=yazi("TİTAN",{boy:.6,renk:"#16213a"});sc.add(tiY);
  // Satürn (soru)
  const sat=new THREE.Group();sc.add(sat);const RS=5;const sg=new THREE.Mesh(new THREE.SphereGeometry(RS,64,48),new THREE.MeshStandardMaterial({map:saturnTex(),roughness:.85}));sat.add(sg);
  const hg=new THREE.RingGeometry(RS*1.25,RS*2.2,128,1);const uv=hg.attributes.uv,ps=hg.attributes.position;for(let i=0;i<uv.count;i++){const r=Math.hypot(ps.getX(i),ps.getY(i));uv.setXY(i,(r-RS*1.25)/(RS*.95),.5)}
  const hl=new THREE.Mesh(hg,new THREE.MeshBasicMaterial({map:halkaTex(),transparent:true,side:THREE.DoubleSide,depthWrite:false}));hl.userData.kabuk=1;hl.rotation.x=PI/2-.35;sat.add(hl);sat.rotation.z=.2;sat.position.set(-15,6,-26);
  const qY=yazi("?",{boy:1.6,renk:"#e0452a"});qY.position.set(2.6,3.4,0);sc.add(qY);
  // Ay (boyut)
  const RA=R*3474/5150;const ay=new THREE.Mesh(new THREE.SphereGeometry(RA,64,48),std("#b9bcc4",0,.9));sc.add(ay);const ayY=yazi("AY",{boy:.55,renk:"#16213a"});sc.add(ayY);
  const oT=olcu(V3(-R,-R-.5,0),V3(R,-R-.5,0),"5.150 KM","#de8400",{boy:.7,yer:V3(0,-.45,0)});sc.add(oT);
  const oA=olcu(V3(-RA,-R-.5,0),V3(RA,-R-.5,0),"3.474 KM","#5a6170",{boy:.7,yer:V3(0,-.45,0)});sc.add(oA);
  // YÜZEY (x=80)
  const XS=80;const zem=new THREE.Mesh(new THREE.CircleGeometry(26,64),new THREE.MeshLambertMaterial({color:L("#c99a5c")}));zem.rotation.x=-PI/2;zem.position.set(XS,0,0);zem.userData.kabuk=1;sc.add(zem);
  const gol=new THREE.Mesh(new THREE.CircleGeometry(1,48),new THREE.MeshBasicMaterial({color:L("#3d5f80")}));gol.rotation.x=-PI/2;gol.scale.set(5,2.2,1);gol.position.set(XS+4,.01,-7);sc.add(gol);
  const golY=yazi("METAN GÖLÜ",{boy:.34,renk:"#1580bd"});golY.position.set(XS+4,.6,-7);sc.add(golY);
  let s_=11;const r_=()=>(s_=(s_*16807)%2147483647)/2147483647;for(let i=0;i<26;i++){const x=(r_()-.5)*30,z=-r_()*16+3;if(Math.abs(x)<3&&z>-3)continue;const k=kayaM(.12+r_()*.35,"#9a7246");k.position.set(XS+x,.08,z);sc.add(k)}
  const kub=new THREE.Mesh(new THREE.SphereGeometry(24,48,24,0,2*PI,0,PI/2),new THREE.MeshBasicMaterial({color:L("#f1cf92"),transparent:true,opacity:.22,side:THREE.BackSide,depthWrite:false}));kub.userData.kabuk=1;kub.position.set(XS,0,0);sc.add(kub);
  const ks=kisiM();ks.position.set(XS,0,0);sc.add(ks);ks.astro(true);ks.children.filter(x=>x.isSprite).forEach(x=>x.visible=false);
  const kn=kanatM();ks.add(kn);const golg=new THREE.Mesh(new THREE.CircleGeometry(.4,24),new THREE.MeshBasicMaterial({color:L("#8d6c44"),transparent:true,opacity:.55}));golg.rotation.x=-PI/2;golg.userData.kabuk=1;sc.add(golg);
  // çekim okları
  const okD=okM("#e0452a",.09),okT=okM("#1580bd",.09);okD.rotation.z=-PI/2;okT.rotation.z=-PI/2;sc.add(okD,okT);
  const okDY=yazi("DÜNYA 9,8",{boy:.3,renk:"#e0452a"}),okTY=yazi("TİTAN 1,35",{boy:.3,renk:"#1580bd"});sc.add(okDY,okTY);
  // tartı
  const tar=new THREE.Group();sc.add(tar);const tb=new THREE.Mesh(new THREE.BoxGeometry(.8,.08,.7),std("#eef1f6",0,.5));tb.position.y=.04;tar.add(tb);
  const te=new THREE.Mesh(new THREE.PlaneGeometry(.36,.14),bas("#16213a"));te.rotation.x=-PI/2;te.position.set(0,.085,.26);tar.add(te);tar.position.set(XS,0,0);
  const tS=dyazi({boy:.5,renk:"#13a35a",gen:7});tS.position.set(XS-1.3,1.6,0);sc.add(tS);
  // kaldırma / ağırlık okları
  const okK=okM("#13a35a",.09),okA=okM("#e0452a",.09);okK.rotation.z=PI/2;okA.rotation.z=-PI/2;sc.add(okK,okA);
  const okKY=yazi("KALDIRMA",{boy:.3,renk:"#13a35a"}),okAY=yazi("AĞIRLIK",{boy:.3,renk:"#e0452a"});sc.add(okKY,okAY);const otY=dyazi({boy:.7,renk:"#e0452a",gen:7});sc.add(otY);
  // soğuk: termometre yazısı + dondurucu
  const dp=dolapM();dp.position.set(XS+1.6,0,-.2);sc.add(dp);const dpY=yazi("−18 °C",{boy:.36,renk:"#1580bd"});dpY.position.set(XS+1.6,2.2,0);sc.add(dpY);
  const sgY=dyazi({boy:.62,renk:"#1580bd",gen:9});sgY.position.set(XS-1.4,2.3,0);sc.add(sgY);
  // DENİZ (x=140): 15 m su sütunu + dalgıç
  const XD=140,KD=.3;const su=new THREE.Mesh(new THREE.BoxGeometry(2.4,15*KD,1.4),new THREE.MeshStandardMaterial({color:L("#7ec3ea"),transparent:true,opacity:.45,roughness:.2,depthWrite:false}));su.position.set(XD,15*KD/2,0);sc.add(su);
  const yuz=cizgi(Array.from({length:41},(_,i)=>V3(XD-1.2+i*.06,15*KD,.71)),"#1580bd",1);sc.add(yuz);
  const dal=kisiM({giy:"#1b2233",pan:"#1b2233"});dal.position.set(XD,0,0);sc.add(dal);
  const oD=olcu(V3(XD+1.6,0,0),V3(XD+1.6,15*KD,0),"15 M","#1580bd",{boy:.42,yer:V3(.7,0,0),n:V3(0,0,1)});sc.add(oD);
  const kab=[];for(let i=0;i<30;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.05+rnd()*.05,10,8),bas("#ffffff"));b.userData.kabuk=1;b.userData.f=rnd();sc.add(b);kab.push(b)}
  const pY=dyazi({boy:.55,renk:"#de8400",gen:15});pY.position.set(XD,15*KD+.8,0);sc.add(pY);
  // HAVA KÜPLERİ (x=200): 1 m³ Dünya vs Titan
  const XH=200;const kup=(x)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(2.4,2.4,2.4),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.2,depthWrite:false}));m.position.set(x,1.2,0);sc.add(m);return m};
  const kD=kup(XH-1.8),kT=kup(XH+1.8);const NA=60,ap=pts(NA,.6,false);sc.add(ap);const AP=ap.geometry.attributes.position.array,AC=ap.geometry.attributes.color.array;const AD=[];for(let i=0;i<NA;i++)AD.push([rnd()*2-1,rnd()*2-1,rnd()*2-1,rnd()*6.28]);
  const hD=yazi("DÜNYA · 1,2 KG",{boy:.36,renk:"#13a35a"});hD.position.set(XH-1.8,-.45,0);sc.add(hD);const hT=dyazi({boy:.36,renk:"#de8400",gen:15});hT.position.set(XH+1.8,-.45,0);sc.add(hT);
  const m3Y=yazi("1 M³",{boy:.4,renk:"#16213a"});m3Y.position.set(XH,2.9,0);sc.add(m3Y);const x4Y=dyazi({boy:.75,renk:"#e0452a",gen:6});x4Y.position.set(XH+1.8,3.3,0);sc.add(x4Y);
  const P={soru:{t:V3(-2.5,.5,-3),d:32,w:PI/2+.12,p:.1,ky:.15},boy:{t:V3(.6,-.6,0),d:31,w:PI/2,p:.04,ky:.04},ana:{t:V3(0,0,0),d:24,w:PI/2,p:.08,ky:.15},
    yuz:{t:V3(XS,1.2,0),d:8.5,w:PI/2-.25,p:.1,ky:.1},yuz2:{t:V3(XS+.4,1.7,0),d:13,w:PI/2-.1,p:.06,ky:.1},ucus:{t:V3(XS,2.2,0),d:16,w:PI/2-.2,p:.1,ky:.06},
    su:{t:V3(XD,2.0,0),d:17,w:PI/2-.12,p:.06,ky:.03},hava:{t:V3(XH,1.4,0),d:15.5,w:PI/2-.12,p:.15,ky:.1}};
  const MP={soru:"soru",boyut:"boy",cekim:"yuz2",tarti:"yuz",basinc:"su",yogun:"hava",hesap:"yuz2",kanat:"ucus",soguk:"yuz",son:"ucus2"};
  P.ucus2={t:V3(XS+3,2.2,0),d:16,w:PI/2-.2,p:.1,ky:.06};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  const fmt=v=>Math.round(v).toLocaleString("tr-TR");
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    tg.rotation.y=t*.05;
    const uz=mod==="soru"||mod==="boyut";ti.visible=sat.visible=uz;sat.visible=mod==="soru";qY.visible=mod==="soru";qY.material.opacity=sm(.2,.4,u);
    if(mod==="soru"){ti.position.set(0,0,0)}
    const bv=mod==="boyut";ay.visible=ayY.visible=oT.visible=oA.visible=bv;tiY.visible=bv;
    if(bv){ti.position.set(-2.4,0,0);ay.position.set(4.3,R-RA,0);ayY.position.set(4.3,R*2-RA+.6-R+.1,0);ayY.position.set(4.3,(R-RA)+RA+.6,0);tiY.position.set(-2.4,R+.7,0);oT.position.x=-2.4;oA.position.x=4.3;oT.ilerle(sm(.05,.45,u));oA.ilerle(sm(.4,.8,u))}
    // yüzey kişisi
    let kx=0,ky=0,cirp=.15+.08*Math.sin(t*2),koş=0;
    if(mod==="kanat"){const k1=sm(.05,.4,u),k2=sm(.4,1,u);kx=lerp(-3,0,k1)+lerp(0,3,k2);ky=2.4*eio(k2);cirp=k2>0?.55*Math.sin(t*7):.3*Math.sin(t*4);koş=k1<1?1:0}
    else if(mod==="son"){kx=3+Math.sin(t*.6)*.8;ky=2.4+Math.sin(t*1.3)*.3;cirp=.55*Math.sin(t*6)}
    else if(mod==="hesap"){cirp=.5+.1*Math.sin(t*3);ky=0}
    ks.position.set(XS+kx,ky,0);kn.cirp(cirp);ks.rotation.y=0;
    ks.poz(0,mod==="kanat"||mod==="son"||mod==="hesap"?.55:0);if(koş){ks.children.forEach(()=>{})}
    golg.position.set(ks.position.x,.012,ks.position.z);golg.scale.setScalar(1/(1+ky*.4));
    ks.children.filter(x=>x.isSprite).forEach(x=>x.visible=false);
    const cv=mod==="cekim";[okD,okT,okDY,okTY].forEach(x=>x.visible=cv);if(cv){okD.position.set(XS-1.5,3.2,0);okT.position.set(XS+1.5,3.2,0);okD.boy(2.6*eo(sm(.05,.45,u)));okT.boy(2.6*.138*eo(sm(.35,.7,u)));
      okDY.position.set(XS-1.5,3.55,0);okTY.position.set(XS+1.5,3.55,0);okTY.material.opacity=sm(.35,.6,u)}
    const tv=mod==="tarti";tar.visible=tS.visible=tv;if(tv){ks.position.y=.08;tS.set(Math.round(lerp(80,11,eo(sm(.15,.6,u))))+" KG")}
    const hv=mod==="hesap";[okK,okA,okKY,okAY,otY].forEach(x=>x.visible=hv);if(hv){okK.position.set(XS+1.3,.9,0);okK.boy(2.2*eo(sm(.1,.55,u)));okA.position.set(XS+2.0,3.3,0);okA.boy(2.2*.09*eo(sm(.1,.4,u)));
      okKY.position.set(XS+1.3,.55,0);okAY.position.set(XS+2.0,3.65,0);otY.position.set(XS-1.5,3.0,0);otY.set(u>.55?"≈ 30 ×":"")}
    const sv=mod==="soguk";dp.visible=dpY.visible=sgY.visible=sv;if(sv){sgY.set("−"+fmt(179*eio(sm(.05,.45,u)))+" °C");dpY.material.opacity=sm(.5,.7,u)}
    // deniz
    const dv=mod==="basinc";[su,yuz,dal,oD,pY].forEach(x=>x.visible=dv);kab.forEach((b,i)=>{b.visible=dv;if(dv){const f=(b.userData.f+t*.15)%1;b.position.set(XD+Math.sin(i*1.7+t)*.25,1.7+f*(15*KD-1.8),.2+Math.cos(i)*.3);b.material.opacity=1}});
    if(dv){oD.ilerle(sm(.05,.4,u));pY.set("≈ 1,6 × BASINÇ");dal.poz(0,.2+.1*Math.sin(t*2))}
    // hava küpleri
    const av=mod==="yogun";[kD,kT,ap,hD,hT,m3Y,x4Y].forEach(x=>x.visible=av);if(av){const nT=Math.round(lerp(0,48,sm(.15,.65,u)));
      for(let i=0;i<NA;i++){const[a,b,cc,ph]=AD[i];const onT=i>=12;const vis=onT?(i-12)<nT:true;const s=onT?.55:1.0;const cx=onT?XH+1.8:XH-1.8;
        AP.set(vis?[cx+(a+Math.sin(t*s+ph)*.12)*1.0,1.2+(b+Math.cos(t*s*1.3+ph)*.12)*1.0,(cc)*1.0]:[0,-999,0],i*3);AC.set(onT?[.95,.6,.15]:[.15,.75,.4],i*3)}
      ap.geometry.attributes.position.needsUpdate=ap.geometry.attributes.color.needsUpdate=true;hT.set("TİTAN · ≈ "+(5.3*sm(.15,.65,u)).toFixed(1).replace(".",",")+" KG");x4Y.set(u>.7?"≈ 4 ×":"")}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- KÖPRÜ: çelik köprü yazın kaç cm uzar? (OpenStax Örnek 1.2: Golden Gate 1.275 m, −15→40 °C, çelik α 12×10⁻⁶ → 0,84 m; derzler; alüminyum α 25×10⁻⁶: 1 km × 40 °C ≈ 1 m, tel sarkar) ---------- */
S.kopru=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const kir=std("#c4472b",.2,.5),gri=std("#9aa3b5",.3,.5);
  const su=new THREE.Mesh(new THREE.PlaneGeometry(60,30),new THREE.MeshLambertMaterial({color:L("#a9d2ea")}));su.rotation.x=-PI/2;su.userData.kabuk=1;sc.add(su);
  const DL=14,X0=-7,DY=1.6;const deck=new THREE.Mesh(new THREE.BoxGeometry(1,.3,1.2),kir);sc.add(deck);
  const ayakS=new THREE.Mesh(new THREE.BoxGeometry(1.2,DY,1.6),std("#c9ccd3",0,.7));ayakS.position.set(X0-.6,DY/2,0);sc.add(ayakS);
  const GAP=1.0,XA=X0+DL+GAP;const ayakD=new THREE.Mesh(new THREE.BoxGeometry(1.2,DY+.15,1.6),std("#c9ccd3",0,.7));ayakD.position.set(XA+.6,(DY+.15)/2,0);sc.add(ayakD);
  [-4,4].forEach(x=>{[-.55,.55].forEach(z=>{const l=new THREE.Mesh(new THREE.BoxGeometry(.28,5.6,.28),kir);l.position.set(x,2.8,z);sc.add(l)});[2.4,4.2,5.4].forEach(y=>{const b=new THREE.Mesh(new THREE.BoxGeometry(.24,.24,1.38),kir);b.position.set(x,y,0);sc.add(b)})});
  const kab=(z)=>{const ps=[];const f=(x)=>{if(x<-4)return lerp(2.0,5.5,(x+7)/3);if(x>4)return lerp(5.5,2.0,(x-4)/3);return 2.05+3.45*Math.pow(x/4,2)};for(let i=0;i<=140;i++){const x=-7+i*.1;ps.push(V3(x,f(x),z))}sc.add(cizgi(ps,"#c4472b",1));
    for(let x=-6.5;x<=6.5;x+=.5){if(Math.abs(Math.abs(x)-4)<.2)continue;sc.add(cizgi([V3(x,f(x),z),V3(x,DY+.15,z)],"#c4472b",.8))}};kab(-.55);kab(.55);
  // derz dişleri: güverte ucunda + sağ ayakta
  const dis=new THREE.Group();sc.add(dis);for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.7,.08,.12),gri);m.position.set(.35,0,-.48+i*.24);dis.add(m)}
  const dis2=new THREE.Group();dis2.position.set(XA,DY+.11,0);sc.add(dis2);for(let i=0;i<4;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.7,.08,.12),gri);m.position.set(-.35,0,-.36+i*.24);dis2.add(m)}
  const olc=olcu(V3(X0,.75,.9),V3(X0+DL,.75,.9),"1.275 M","#de8400",{boy:.55,yer:V3(0,-.5,0)});sc.add(olc);
  const uzk=new THREE.Mesh(new THREE.BoxGeometry(1,.34,1.24),bas("#e0452a"));sc.add(uzk);const uzY=dyazi({boy:.62,renk:"#e0452a",gen:9});sc.add(uzY);
  // cetvel 1 m (=1 birim)
  const cet=new THREE.Group();sc.add(cet);const cg=new THREE.Mesh(new THREE.BoxGeometry(1,.14,.04),std("#f0d27a",0,.6));cg.position.x=.5;cet.add(cg);for(let i=0;i<=10;i++){cet.add(cizgi([V3(i*.1,.07,.03),V3(i*.1,i%5?.0:-.04,.03)],"#16213a",1))}
  const cr=new THREE.Mesh(new THREE.BoxGeometry(.84,.06,.05),bas("#e0452a"));cr.position.set(.42,-.04,.02);cet.add(cr);const cY=yazi("1 M CETVEL",{boy:.22,renk:"#16213a"});cY.position.set(.5,.32,0);cet.add(cY);
  // termometre
  const TX=-8.2,TB=.8,TH=4;const tc=new THREE.Mesh(new THREE.CylinderGeometry(.14,.14,TH,20),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.6,depthWrite:false}));tc.position.set(TX,TB+TH/2,0);sc.add(tc);
  const tk=new THREE.Mesh(new THREE.SphereGeometry(.3,20,14),bas("#e0452a"));tk.position.set(TX,TB,0);sc.add(tk);const tv=new THREE.Mesh(new THREE.CylinderGeometry(.08,.08,1,12),bas("#e0452a"));sc.add(tv);
  const tS=dyazi({boy:.55,renk:"#e0452a",gen:7});tS.position.set(TX,TB+TH+.6,0);sc.add(tS);const T2Y=T=>TB+.4+(T+20)/65*(TH-.6);
  [-15,0,40].forEach(T=>{const l=cizgi([V3(TX+.16,T2Y(T),0),V3(TX+.32,T2Y(T),0)],"#16213a",1);sc.add(l);const y=yazi(T+"°",{boy:.3,renk:"#16213a"});y.position.set(TX+.75,T2Y(T),0);sc.add(y)});
  const gn=gunes(.6);gn.position.set(5,4.6,-8);sc.add(gn);const NK=160,kar=pts(NK,.16,false);sc.add(kar);const KP=kar.geometry.attributes.position.array,KC=kar.geometry.attributes.color.array;const KD=[];for(let i=0;i<NK;i++)KD.push([rnd()*22-11,rnd()*8,rnd()*6-3,rnd()]);
  const fY=dyazi({boy:.6,renk:"#16213a",gen:9});fY.position.set(TX,TB+TH+1.3,0);sc.add(fY);
  // ATOM KAFESİ (x=50)
  const XK=50;const at=[];for(let i=0;i<6;i++)for(let j=0;j<4;j++){const m=new THREE.Mesh(new THREE.SphereGeometry(.26,20,14),std("#1580bd",.2,.5));sc.add(m);at.push([m,i,j,rnd()*6.28])}
  const kbY=dyazi({boy:.55,renk:"#16213a",gen:8});kbY.position.set(XK,-.3,0);sc.add(kbY);
  // ÇELİK ÇUBUK (x=90)
  const XC=90;const cub=new THREE.Mesh(new THREE.BoxGeometry(6,.4,.4),std("#9aa3b5",.6,.35));cub.position.set(XC,1.6,0);sc.add(cub);
  const ek=new THREE.Mesh(new THREE.BoxGeometry(1,.42,.42),bas("#e0452a"));sc.add(ek);const olc1=olcu(V3(XC-3,.9,0),V3(XC+3,.9,0),"1 M","#16213a",{boy:.45,yer:V3(0,-.45,0)});sc.add(olc1);
  const ekY=yazi("+0,012 MM",{boy:.42,renk:"#e0452a"});ekY.position.set(XC+3.4,2.4,0);sc.add(ekY);const d1Y=yazi("+1 °C",{boy:.5,renk:"#e0452a"});d1Y.position.set(XC,2.9,0);sc.add(d1Y);
  const buyY=yazi("(büyütülmüş)",{boy:.26,renk:"#5a6170",font:'italic 700 64px "Space Mono"'});buyY.position.set(XC+3.4,1.95,0);sc.add(buyY);
  // TEL (x=130): iki direk arası sarkan alüminyum tel
  const XT=130;const d1=direkM(4.2),d2=direkM(4.2);d1.position.set(XT-4.5,0,0);d2.position.set(XT+4.5,0,0);d1.rotation.y=d2.rotation.y=PI/2;sc.add(d1,d2);
  const zT=new THREE.Mesh(new THREE.PlaneGeometry(20,8),new THREE.MeshLambertMaterial({color:L("#d9dccf")}));zT.rotation.x=-PI/2;zT.position.set(XT,.01,0);zT.userData.kabuk=1;sc.add(zT);
  const NTL=60;const telG=new THREE.BufferGeometry().setFromPoints(Array.from({length:NTL+1},()=>V3(0,0,0)));const telK=new THREE.Line(telG,new THREE.LineBasicMaterial({color:L("#16213a")}));telK.frustumCulled=false;sc.add(telK);
  const telY=new THREE.Line(telG.clone(),new THREE.LineBasicMaterial({color:L("#e0452a")}));telY.frustumCulled=false;sc.add(telY);
  const kisY=yazi("KIŞ",{boy:.4,renk:"#1580bd"});sc.add(kisY);const yazY=yazi("YAZ",{boy:.4,renk:"#e0452a"});sc.add(yazY);const t1Y=dyazi({boy:.55,renk:"#e0452a",gen:10});t1Y.position.set(XT,.9,0);sc.add(t1Y);
  const telAyar=(ln,sag)=>{const a=V3(XT-4.5,3.3,0),b=V3(XT+4.5,3.3,0);const P_=ln.geometry.attributes.position;for(let i=0;i<=NTL;i++){const q=i/NTL;P_.setXYZ(i,lerp(a.x,b.x,q),a.y-sag*4*q*(1-q),0)}P_.needsUpdate=true};
  const P={ana:{t:V3(0,3.2,0),d:21,w:PI/2+.25,p:.12,ky:.12},soru:{t:V3(0,3.4,0),d:22,w:PI/2+.35,p:.14,ky:.12},uc:{t:V3(7.3,2.0,0),d:7.5,w:PI/2-.75,p:.28,ky:.06},
    derz:{t:V3(XA-.2,1.7,0),d:4.8,w:PI/2-.5,p:.55,ky:.06},kafes:{t:V3(XK,1.0,0),d:17,w:PI/2,p:.05,ky:.12},cubuk:{t:V3(XC+.4,1.6,0),d:16,w:PI/2,p:.1,ky:.1},tel:{t:V3(XT,2.2,0),d:18,w:PI/2,p:.08,ky:.02},
    term:{t:V3(-4.2,3.0,0),d:22,w:PI/2+.2,p:.1,ky:.1}};
  const MP={soru:"soru",kural:"kafes",katsayi:"cubuk",uzunluk:"ana",sicaklik:"term",hesap:"uc",derz:"derz",tel:"tel",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // ısı h: 0 kış (−15) → 1 yaz (40)
    let h=0;if(mod==="soru")h=.5+.5*Math.sin(t*1.4-1.2);else if(mod==="sicaklik")h=eio(sm(.1,.7,u));else if(mod==="hesap"||mod==="son")h=mod==="hesap"?eio(sm(.15,.7,u)):1;else if(mod==="derz")h=.5+.5*Math.sin(u*2*PI*1.5-PI/2);else if(mod==="uzunluk")h=0;
    const E=.84*h;deck.scale.x=DL+E;deck.position.set(X0+(DL+E)/2,DY,0);dis.position.set(X0+DL+E-.0,DY+.11,0);
    uzk.visible=uzY.visible=mod==="hesap"||mod==="son";uzk.scale.x=Math.max(.01,E);uzk.position.set(X0+DL+E/2,DY,0);uzY.position.set(X0+DL+.4,DY+1.1,.6);uzY.set("+"+Math.round(84*h)+" CM");
    cet.visible=mod==="hesap";cet.position.set(X0+DL-.1,DY+.45,1.0);cr.visible=u>.7;
    olc.visible=mod==="uzunluk"||mod==="son";olc.ilerle(mod==="uzunluk"?sm(.05,.55,u):1);
    const T=lerp(-15,40,h);const tvis=["soru","sicaklik","son","uzunluk"].includes(mod);[tc,tk,tv,tS].forEach(x=>x.visible=tvis);const yT=T2Y(T);tv.scale.y=Math.max(.01,yT-TB);tv.position.set(TX,TB+(yT-TB)/2,0);tS.set(Math.round(T)+" °C");
    fY.visible=mod==="sicaklik"&&u>.65;fY.set("Δ 55 °C");
    gn.visible=h>.55&&mod!=="hesap";gn.ayar(t,1);gn.scale.setScalar(Math.max(.01,sm(.55,.85,h)));
    const kv=h<.45&&tvis;kar.visible=kv;if(kv){for(let i=0;i<NK;i++){const[x,y0,z,f]=KD[i];const y=8-((y0+t*(.6+f*.4))%8);KP.set([x,y,z],i*3);KC.set([.75,.82,.95],i*3)}kar.geometry.attributes.position.needsUpdate=kar.geometry.attributes.color.needsUpdate=true}
    // kafes
    const kfv=mod==="kural";kbY.visible=kfv;const hk=sm(.2,.75,u);at.forEach(([m,i,j,ph])=>{m.visible=kfv;if(!kfv)return;const d=.9*(1+.18*hk),a=.04+.16*hk;m.position.set(XK+(i-2.5)*d+Math.sin(t*9+ph)*a,1.4+(j-1.5)*d+Math.cos(t*8+ph*1.3)*a,Math.sin(t*7+ph)*a);
      m.material.color=L("#1580bd").lerp(L("#e0452a"),hk)});kbY.set(hk>.5?"SICAK":"SOĞUK");
    // çubuk
    const cv=mod==="katsayi";[cub,ek,olc1,ekY,d1Y,buyY].forEach(x=>x.visible=cv);if(cv){olc1.ilerle(sm(.05,.4,u));const e=.7*eio(sm(.35,.75,u));ek.scale.x=Math.max(.01,e);ek.position.set(XC+3+e/2,1.6,0);ekY.material.opacity=sm(.6,.8,u);d1Y.material.opacity=sm(.25,.4,u);buyY.material.opacity=sm(.6,.8,u)}
    // tel
    const tl=mod==="tel";[d1,d2,zT,telK,telY,kisY,yazY,t1Y].forEach(x=>x.visible=tl);if(tl){const k=eio(sm(.3,.75,u));telAyar(telK,.6);telAyar(telY,lerp(.6,1.6,k));telY.visible=u>.3;
      kisY.position.set(XT+2.2,3.3-.6*4*.25*.75+.45,0);yazY.position.set(XT,3.3-lerp(.6,1.6,k)-.45,0);yazY.visible=u>.45;t1Y.set(u>.6?"+1 M / KM":"")}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- GANİMED: uydu gezegenden büyük olabilir mi? (NASA NSSDC: Ganimed 5.262 km, 1,48 × 10²³ kg, 1.940 kg/m³; Merkür 4.879 km, 3,30 × 10²³ kg, 5.429 kg/m³, çekirdek yarıçapın %85'i; Ay 3.475 km; NASA: 150 km buz kabuk altında 100 km okyanus, 10 × Dünya; tek manyetik uydu; 7,155 günde tur) ---------- */
function ganimedTex(){const c=document.createElement("canvas");c.width=1024;c.height=512;const x=c.getContext("2d");x.fillStyle="#9c9385";x.fillRect(0,0,1024,512);
  for(let i=0;i<26;i++){x.fillStyle=`rgba(${70+rnd()*25|0},${60+rnd()*20|0},${50+rnd()*15|0},${.7+rnd()*.25})`;x.beginPath();x.ellipse(rnd()*1024,60+rnd()*392,50+rnd()*120,30+rnd()*70,rnd()*3,0,7);x.fill()}
  for(let i=0;i<120;i++){x.strokeStyle=`rgba(${215+rnd()*30|0},${210+rnd()*30|0},${200+rnd()*30|0},${.35+rnd()*.35})`;x.lineWidth=1+rnd()*2;x.beginPath();const px=rnd()*1024,py=rnd()*512,a=rnd()*3;x.moveTo(px,py);x.lineTo(px+Math.cos(a)*80,py+Math.sin(a)*40);x.stroke()}
  for(let i=0;i<90;i++){const r=2+rnd()*7;x.fillStyle="rgba(240,236,228,.7)";x.beginPath();x.arc(rnd()*1024,rnd()*512,r,0,7);x.fill()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
function merkurTex(){const c=document.createElement("canvas");c.width=1024;c.height=512;const x=c.getContext("2d");x.fillStyle="#8e8a86";x.fillRect(0,0,1024,512);
  for(let i=0;i<260;i++){const r=3+Math.pow(rnd(),3)*40,px=rnd()*1024,py=rnd()*512;x.fillStyle=`rgba(60,58,56,${.25+rnd()*.3})`;x.beginPath();x.arc(px,py,r,0,7);x.fill();x.strokeStyle="rgba(200,196,190,.45)";x.lineWidth=1.5;x.beginPath();x.arc(px-r*.15,py-r*.15,r,0,7);x.stroke()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.ganimed=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.85));const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(6,5,9);sc.add(dl);
  const GT_=ganimedTex(),MT=merkurTex(),R=2.6,RM=R*4879/5262,RA=R*3475/5262;
  const gm=new THREE.MeshStandardMaterial({map:GT_,roughness:.85}),mm=new THREE.MeshStandardMaterial({map:MT,roughness:.9});
  // Ganimed: ön/arka yarım küre + kesit
  const ga=new THREE.Group();sc.add(ga);const gArka=new THREE.Mesh(new THREE.SphereGeometry(R,96,64,PI,PI),gm),gOn=new THREE.Mesh(new THREE.SphereGeometry(R,96,64,0,PI),gm);ga.add(gArka,gOn);
  const gKes=new THREE.Group();ga.add(gKes);
  const kat=(g,r0,r1,h,z)=>{const m=new THREE.Mesh(r0>0?new THREE.RingGeometry(r0,r1,96):new THREE.CircleGeometry(r1,96),bas(h,{side:THREE.DoubleSide}));m.position.z=z;g.add(m);return m};
  const gBuz=kat(gKes,R*.74,R,"#eef6fb",.004),gOk=kat(gKes,R*.70,R*.74,"#2f7fd0",.006),gKa=kat(gKes,R*.36,R*.70,"#a77a52",.008),gCe=kat(gKes,0,R*.36,"#7b7f8a",.01);
  gKes.add(cizgi(Array.from({length:97},(_,i)=>V3(Math.cos(i/96*2*PI)*R,Math.sin(i/96*2*PI)*R,.03)),"#1b2233",1));
  // Merkür
  const me=new THREE.Group();sc.add(me);const mArka=new THREE.Mesh(new THREE.SphereGeometry(RM,96,64,PI,PI),mm),mOn=new THREE.Mesh(new THREE.SphereGeometry(RM,96,64,0,PI),mm);me.add(mArka,mOn);
  const mKes=new THREE.Group();me.add(mKes);kat(mKes,RM*.85,RM,"#8e8a86",.004);kat(mKes,0,RM*.85,"#c98b3a",.008);
  mKes.add(cizgi(Array.from({length:97},(_,i)=>V3(Math.cos(i/96*2*PI)*RM,Math.sin(i/96*2*PI)*RM,.03)),"#1b2233",1));
  const ay=new THREE.Mesh(new THREE.SphereGeometry(RA,64,48),new THREE.MeshStandardMaterial({map:MT,color:L("#e6e8ee"),roughness:.9}));sc.add(ay);
  const gY=yazi("GANİMED",{boy:.55,renk:"#16213a"}),mY=yazi("MERKÜR",{boy:.55,renk:"#16213a"}),aY=yazi("AY",{boy:.55,renk:"#16213a"});sc.add(gY,mY,aY);
  const oG=olcu(V3(-R,0,0),V3(R,0,0),"5.262 KM","#de8400",{boy:.42,yer:V3(0,-.45,0)});sc.add(oG);
  const oM=olcu(V3(-RM,0,0),V3(RM,0,0),"4.879 KM","#5a6170",{boy:.42,yer:V3(0,-.45,0)});sc.add(oM);
  const oA=olcu(V3(-RA,0,0),V3(RA,0,0),"3.475 KM","#5a6170",{boy:.42,yer:V3(0,-.45,0)});sc.add(oA);
  const fark=new THREE.Mesh(new THREE.RingGeometry(RM,R,96),bas("#e0452a",{side:THREE.DoubleSide,transparent:true,opacity:.75}));sc.add(fark);
  const fY=dyazi({boy:.75,renk:"#e0452a",gen:8});sc.add(fY);
  const ciY=yazi("ÇEKİRDEK %85",{boy:.42,renk:"#c98b3a"}),buY=yazi("BUZ KABUK",{boy:.42,renk:"#1580bd"});sc.add(ciY,buY);
  // soru: Jüpiter + yörünge
  const jp=jupiter(4.2);jp.position.set(-7,1,-7);sc.add(jp);const qY=yazi("?",{boy:1.6,renk:"#e0452a"});qY.position.set(3,3.6,0);sc.add(qY);
  const yorG=cizgi(Array.from({length:129},(_,i)=>V3(-7+Math.cos(i/128*2*PI)*9,1,-7+Math.sin(i/128*2*PI)*9)),"#5a6170",.6,.25);sc.add(yorG);
  const gunY=dyazi({boy:.7,renk:"#de8400",gen:8});sc.add(gunY);
  // manyetik alan halkaları
  const mag=new THREE.Group();sc.add(mag);[1.35,1.7,2.1,2.6].forEach(k=>{[1,-1].forEach(s=>{const ps=[];for(let i=0;i<=80;i++){const th=.12+i/80*(PI-.24);const r=R*k*Math.pow(Math.sin(th),2);ps.push(V3(s*r*Math.sin(th),r*Math.cos(th),0))}mag.add(cizgi(ps,"#1580bd",.85))})});
  const nY=yazi("N",{boy:.5,renk:"#e0452a"}),sY=yazi("S",{boy:.5,renk:"#1580bd"});mag.add(nY,sY);nY.position.set(0,R+.45,.3);sY.position.set(0,-R-.45,.3);
  // TERAZİ (x=60)
  const TZ=60,PY=4.4,KL=3.2;const tm=std("#5a6170",.4,.5);const dir=new THREE.Mesh(new THREE.CylinderGeometry(.12,.2,PY,12),tm);dir.position.set(TZ,PY/2,0);sc.add(dir);
  const kol=new THREE.Mesh(new THREE.BoxGeometry(2*KL+.4,.16,.22),tm);kol.position.set(TZ,PY,0);sc.add(kol);
  const kefe=[0,1].map(()=>{const g=new THREE.Group();sc.add(g);const k=new THREE.Mesh(new THREE.CylinderGeometry(1.5,1.2,.18,32),std("#b8bec8",.6,.35));g.add(k);
    const ip=[0,1].map(()=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,1,6),bas("#16213a"));sc.add(m);return m});return{g,ip}});
  const kG=new THREE.Mesh(new THREE.SphereGeometry(1.15,48,32),gm),kM=new THREE.Mesh(new THREE.SphereGeometry(1.15*4879/5262,48,32),mm);kefe[0].g.add(kG);kefe[1].g.add(kM);kG.position.y=1.24;kM.position.y=1.16;
  const tGY=yazi("GANİMED",{boy:.5,renk:"#de8400"}),tMY=yazi("MERKÜR",{boy:.5,renk:"#5a6170"});sc.add(tGY,tMY);
  const tGk=dyazi({boy:.55,renk:"#de8400",gen:10}),tMk=dyazi({boy:.55,renk:"#5a6170",gen:10});sc.add(tGk,tMk);
  // ŞİŞE (x=100)
  const XS=100;const sise=(h,x)=>{const g=siseM();g.scale.setScalar(2.2);g.position.set(x,0,0);sc.add(g);const d=new THREE.Mesh(new THREE.CylinderGeometry(.35*2.2,.35*2.2,1,24),std(h,.3,.6));sc.add(d);const y=dyazi({boy:.62,renk:h,gen:8});sc.add(y);return{g,d,y}};
  const sG=sise("#8f8a80",XS-2.2),sM=sise("#c98b3a",XS+2.2);
  const lY=yazi("1 LİTRE",{boy:.42,renk:"#16213a"});lY.position.set(XS,-1.25,0);sc.add(lY);const sGY=yazi("GANİMED",{boy:.42,renk:"#16213a"}),sMY=yazi("MERKÜR",{boy:.42,renk:"#16213a"});sGY.position.set(XS-2.2,-.55,0);sMY.position.set(XS+2.2,-.55,0);sc.add(sGY,sMY);
  // DERİNLİK (x=140): Dünya okyanusu (≈ 10 km) vs Ganimed 100 km + 11 Everest (1 km = .07)
  const XD=140,KD=.038;const sut=(h)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1.3,1,1.0),std(h,0,.5));sc.add(m);const d=dyazi({boy:.48,renk:h,gen:14});sc.add(d);return{m,d}};
  const sDn=sut("#13a35a"),sGa=sut("#1580bd");const evs=[];for(let i=0;i<11;i++){const m=everestM(8.849*KD);m.position.set(XD+2.2,i*8.849*KD,0);sc.add(m);evs.push(m)}
  const evY=dyazi({boy:.55,renk:"#5a6170",gen:12});evY.position.set(XD+2.2,4.6,0);sc.add(evY);const dnY=yazi("DÜNYA",{boy:.36,renk:"#13a35a"}),gaY=yazi("GANİMED",{boy:.36,renk:"#1580bd"});dnY.position.set(XD-2.6,-.55,0);gaY.position.set(XD,-.55,0);sc.add(dnY,gaY);
  const P={ana:{t:V3(0,0,0),d:22,w:PI/2,p:.08,ky:.15},soru:{t:V3(-3,.5,-3),d:30,w:PI/2+.2,p:.1,ky:.15},iki:{t:V3(0,0,0),d:24,w:PI/2,p:.04,ky:.15},
    kes:{t:V3(0,0,0),d:25,w:PI/2,p:.03,ky:.15},ter:{t:V3(TZ,2.6,0),d:19,w:PI/2,p:.08,ky:.13},sis:{t:V3(XS,1.8,0),d:15,w:PI/2,p:.08,ky:.12},der:{t:V3(XD+.5,.3,0),d:18,w:PI/2,p:.04,ky:0},alan:{t:V3(0,0,0),d:26,w:PI/2,p:.06,ky:.15}};
  const MP={soru:"soru",cap:"iki",merkur:"iki",kutle:"ter",ic:"kes",sise:"sis",okyanus:"der",alan:"alan",son:"iki"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const kesV=mod==="ic"||mod==="okyanus_";gKes.visible=mKes.visible=kesV;gOn.visible=mOn.visible=!kesV;
    const rotY=kesV?0:t*.08;gArka.rotation.y=gOn.rotation.y=rotY;mArka.rotation.y=mOn.rotation.y=rotY*1.3;
    const gaV=["soru","cap","merkur","ic","alan","son"].includes(mod);ga.visible=gaV;const meV=["merkur","ic","son"].includes(mod);me.visible=meV;
    ay.visible=aY.visible=oA.visible=mod==="cap";oG.visible=mod==="cap"||mod==="merkur";oM.visible=mod==="merkur";fark.visible=fY.visible=false;
    gY.visible=["cap","merkur","ic","alan","son"].includes(mod);mY.visible=meV;ciY.visible=buY.visible=mod==="ic";
    jp.visible=yorG.visible=mod==="soru";jp.ayar(t,0);qY.visible=mod==="soru";qY.material.opacity=sm(.15,.35,u);gunY.visible=mod==="alan";mag.visible=mod==="alan";
    ga.scale.setScalar(1);me.scale.setScalar(1);ga.position.set(0,0,0);me.position.set(0,0,0);
    if(mod==="soru"){const a=.4+u*.5;ga.position.set(-7+Math.cos(a)*9,1,-7+Math.sin(a)*9);ga.scale.setScalar(.35)}
    else if(mod==="cap"){ga.position.set(-2.4,0,0);ay.position.set(3.6,0,0);ay.rotation.y=t*.1;oG.position.set(-2.4,-R-.5,0);oA.position.set(3.6,-R-.5,0);oG.ilerle(sm(.05,.45,u));oA.ilerle(sm(.5,.85,u));
      gY.position.set(-2.4,-R-1.4,0);aY.position.set(3.6,-R-1.4,0)}
    else if(mod==="merkur"){const k=eio(sm(.55,.85,u));ga.position.set(lerp(-2.9,0,k),0,-.02);me.position.set(lerp(2.9,0,k),0,lerp(0,.4,k));oG.position.set(lerp(-2.9,0,k),-R-.5,0);oM.position.set(2.9,-R-1.4,0);oG.ilerle(1);oM.ilerle(sm(.05,.45,u));oM.visible=k<.5;
      fark.visible=k>.9;fark.position.set(0,0,.5);fY.visible=k>.9;fY.position.set(0,R+1.2,.5);fY.set("+%8");gY.position.set(ga.position.x,-R-1.4,0);mY.position.set(2.9,-R-2.3,0);mY.visible=k<.5}
    else if(mod==="ic"){ga.position.set(-2.9,0,0);me.position.set(2.9,0,0);const a=sm(.1,.4,u),b=sm(.55,.85,u);gKes.scale.setScalar(Math.max(.01,1));gKes.children.forEach(m=>{if(m.material&&m.material.opacity!==undefined){m.material.transparent=true;m.material.opacity=a}});
      mKes.children.forEach(m=>{if(m.material){m.material.transparent=true;m.material.opacity=b}});gArka.visible=true;mArka.visible=true;
      gY.position.set(-2.9,-R-1.3,0);mY.position.set(2.9,-R-1.3,0);buY.position.set(-2.9,-R-.6,.3);ciY.position.set(2.9,-R-.6,.3);buY.material.opacity=a;ciY.material.opacity=b}
    else if(mod==="alan"){ga.position.set(0,0,0);gY.visible=false;const k=sm(.45,.95,u);gunY.position.set(0,-R-1.3,0);gunY.set(fmt(7.155*k,1).replace(/,0$/,"")+" GÜN");
      mag.children.forEach((l,i)=>{if(l.ilerle)l.ilerle(sm(.0,.4,u))});mag.rotation.z=Math.sin(t*.5)*.05}
    else if(mod==="son"){ga.position.set(-2.9,0,0);me.position.set(2.9,0,0);gY.position.set(-2.9,-R-1.4,0);mY.position.set(2.9,-R-1.4,0);oG.visible=oM.visible=true;oG.position.set(-2.9,-R-.5,0);oM.position.set(2.9,-R-.5,0);oG.ilerle(1);oM.ilerle(1)}
    // terazi: Ganimed %45 → Merkür ağır basar
    const tv=mod==="kutle";[dir,kol,tGY,tMY,tGk,tMk].forEach(x=>x.visible=tv);kefe.forEach(k=>{k.g.visible=tv;k.ip.forEach(m=>m.visible=tv)});
    if(tv){const tk=eio(sm(.15,.6,u));const th=lerp(0,-.32,tk)+Math.sin(t*2)*.01;kol.rotation.z=th;kG.rotation.y=kM.rotation.y=t*.2;
      kefe.forEach((k,i)=>{const sx=i?1:-1;const uc=V3(TZ+sx*KL*Math.cos(th),PY+sx*KL*Math.sin(th),0);k.g.position.copy(uc).add(V3(0,-2.6,0));segAyar(k.ip[0],uc,k.g.position.clone().add(V3(-1.3,.05,0)));segAyar(k.ip[1],uc,k.g.position.clone().add(V3(1.3,.05,0)))});
      tGY.position.copy(kefe[0].g.position).add(V3(0,-.7,0));tMY.position.copy(kefe[1].g.position).add(V3(0,-.7,0));const kk=sm(.35,.75,u);tGk.position.copy(kefe[0].g.position).add(V3(0,3.2,0));tMk.position.copy(kefe[1].g.position).add(V3(0,3.0,0));
      tGk.set(fmt(1.48*kk,2));tMk.set(fmt(3.30*kk,2));tGk.visible=tMk.visible=kk>0}
    // şişe
    const sv=mod==="sise";[sG,sM].forEach((s,i)=>{s.g.visible=s.d.visible=s.y.visible=sv;if(!sv)return;const k=eio(sm(.1+i*.35,.4+i*.35,u));s.d.scale.y=Math.max(.01,2.1*k);s.d.position.set(s.g.position.x,2.1*k/2+.05,0);
      s.y.position.set(s.g.position.x,3.75,0);s.y.set(fmt((i?5.43:1.94)*k,1)+" KG")});[lY,sGY,sMY].forEach(x=>x.visible=sv);
    // derinlik
    const dv=mod==="okyanus";[sDn.m,sDn.d,sGa.m,sGa.d,evY,dnY].forEach(x=>x.visible=dv);gaY.visible=false;
    if(dv){const k1=eio(sm(.05,.3,u)),k2=eio(sm(.25,.6,u));const h1=10*KD*k1;sDn.m.scale.y=Math.max(.01,h1);sDn.m.position.set(XD-2.6,h1/2,0);sDn.d.position.set(XD-2.6,h1+.45,.5);sDn.d.set("");dnY.position.set(XD-2.6,h1+.6,0);
      const h2=100*KD*k2;sGa.m.scale.y=Math.max(.01,h2);sGa.m.position.set(XD,h2/2,0);sGa.d.position.set(XD-.6,h2+.45,.5);sGa.d.set(k2>.98?"10 × · 100 KM":fmt(100*k2)+" KM");
      let n=0;evs.forEach((m,i)=>{const k=sm(.35+i*.03,.39+i*.03,u);m.visible=k>0;m.scale.setScalar(Math.max(.01,k));if(k>.5)n=i+1});evY.set(n?n+" × EVEREST":"")}else evs.forEach(m=>m.visible=false);
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- VERİM: kömür santralinde yakılan enerjinin yüzde kaçı elektrik olur? (EIA Tablo 8.1, 2025: kömür 10.647 Btu/kWh → 3.412 ÷ 10.647 ≈ %32, gaz 7.781 → %44, nükleer 10.443 → %33; kalan ısı soğutma kulesinde buharlaşmayla atılır; fueleconomy.gov benzinli %12–30; DOE elektrikli %87–91) ---------- */
function kuleM(){const ps=[];for(let i=0;i<=24;i++){const y=i/24*6;const r=1.25+.9*Math.pow((y-4.2)/4.2,2);ps.push(new THREE.Vector2(r,y))}
  const g=new THREE.Group();const m=new THREE.Mesh(new THREE.LatheGeometry(ps,48),std("#d9dce2",0,.8,{side:THREE.DoubleSide}));g.add(m);
  const b=new THREE.Mesh(new THREE.TorusGeometry(1.3,.06,8,48),std("#9aa3b5",0,.7));b.rotation.x=PI/2;b.position.y=6;g.add(b);return g}
function ekmekM(){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.SphereGeometry(.5,32,20),std("#d08a3c",0,.7));b.scale.set(1.8,.8,.95);b.position.y=.38;g.add(b);
  for(let i=0;i<3;i++){const c=new THREE.Mesh(new THREE.BoxGeometry(.06,.05,.5),std("#f3d29a",0,.7));c.position.set(-.4+i*.4,.78,0);c.rotation.y=.5;g.add(c)}return g}
S.verim=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const zem=new THREE.Mesh(new THREE.PlaneGeometry(400,40),new THREE.MeshLambertMaterial({color:L("#dfe3d6")}));zem.rotation.x=-PI/2;zem.position.x=90;zem.userData.kabuk=1;sc.add(zem);
  // SANTRAL
  const koY=[];for(let i=0;i<14;i++){const k=kayaM(.35+rnd()*.25,"#2b2d33");k.position.set(-7.2+rnd()*1.8,.2+rnd()*.5*(i>8?1.5:1),-.8+rnd()*1.6);sc.add(k)}
  const kazan=new THREE.Mesh(new THREE.BoxGeometry(2.4,4,2.2),std("#c9ccd3",0,.7));kazan.position.set(-3.6,2,0);sc.add(kazan);
  const baca=new THREE.Mesh(new THREE.CylinderGeometry(.28,.4,7,16),std("#9aa3b5",0,.7));baca.position.set(-4.4,3.5,-1.6);sc.add(baca);
  const alev=spr("#ff7a1a",2.2,0);alev.position.set(-3.6,1.0,1.3);sc.add(alev);
  const turb=new THREE.Group();turb.position.set(.3,1.0,0);sc.add(turb);const tg=new THREE.Mesh(new THREE.CylinderGeometry(.55,.85,2.4,24),std("#5d6679",.5,.4));tg.rotation.z=PI/2;turb.add(tg);
  const kan=new THREE.Group();turb.add(kan);for(let i=0;i<8;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(.06,1.5,.22),std("#f2c46b",.4,.4));b.rotation.x=i/8*PI;b.position.x=1.25;kan.add(b)}
  const jen=new THREE.Mesh(new THREE.BoxGeometry(1.5,1.4,1.4),std("#1580bd",.2,.5));jen.position.set(2.8,.9,0);sc.add(jen);
  const kule=kuleM();kule.position.set(-10.5,0,-2.5);sc.add(kule);
  const dk=direkM(4.2);dk.position.set(6.2,0,0);dk.rotation.y=PI/2;sc.add(dk);const ev=evM();ev.scale.setScalar(1.8);ev.position.set(9.4,0,0);sc.add(ev);
  const tel=cizgi(Array.from({length:31},(_,i)=>{const q=i/30;return V3(lerp(3.5,6.2,q),lerp(1.2,3.9,q)-.3*Math.sin(q*PI),0)}),"#16213a",1);sc.add(tel);
  const tel2=cizgi(Array.from({length:31},(_,i)=>{const q=i/30;return V3(lerp(6.2,9.0,q),lerp(3.9,1.8,q)-.3*Math.sin(q*PI),0)}),"#16213a",1);sc.add(tel2);
  const etk=[["KÖMÜR",-6.4,2.0],["KAZAN",-3.6,4.6],["TÜRBİN",.3,2.4],["JENERATÖR",2.8,2.2]].map(([s,x,y])=>{const m=yazi(s,{boy:.42,renk:"#16213a"});m.position.set(x,y,1.2);sc.add(m);return m});
  const qY=yazi("?",{boy:1.4,renk:"#e0452a"});qY.position.set(9.4,3.4,0);sc.add(qY);
  // enerji parçacıkları: 100 adet
  const NP=100,pe=pts(NP,.32,false);sc.add(pe);const PP=pe.geometry.attributes.position.array,PC=pe.geometry.attributes.color.array;const PD=[];for(let i=0;i<NP;i++)PD.push([rnd(),rnd()*.6-.3,rnd()*.6-.3,i<32]);
  const yol=(f,el)=>{// f:0-1 yol üzerindeki konum
    const A=V3(-6.4,.8,0),B=V3(-3.6,2.0,0),C=V3(.3,1.0,0),D=V3(2.8,.9,0);if(f<.25)return A.clone().lerp(B,f/.25);if(f<.5)return B.clone().lerp(C,(f-.25)/.25);
    if(el){if(f<.6)return C.clone().lerp(D,(f-.5)/.1);const q=(f-.6)/.4;if(q<.5)return V3(lerp(3.5,6.2,q*2),lerp(1.2,3.9,q*2),0);return V3(lerp(6.2,9.0,q*2-1),lerp(3.9,1.8,q*2-1),0)}
    const q=(f-.5)/.5;return V3(lerp(.3,-10.5,Math.min(1,q*1.6)),lerp(1.0,2.0,Math.min(1,q*1.6))+Math.max(0,q-.62)*2.6*6,lerp(0,-2.5,Math.min(1,q*1.6)))};
  const NB=90,buh=pts(NB,1.1,false);sc.add(buh);const BP=buh.geometry.attributes.position.array,BC=buh.geometry.attributes.color.array;const BD=[];for(let i=0;i<NB;i++)BD.push([rnd(),rnd()*2-1,rnd()*2-1]);
  const kY=dyazi({boy:.75,renk:"#e0452a",gen:9});sc.add(kY);
  // ORAN + YÜZ KÜP (x=50)
  const XO=50;const kE=kupM("#f2c46b",1.1);kE.position.set(XO-2.4,.55,0);sc.add(kE);const kI=[0,1,2,3].map(i=>{const m=kupM("#e0452a",1.1);m.position.set(XO+1.6,.55+i*1.15,0);sc.add(m);return m});
  const oEY=yazi("1 KWH ELEKTRİK",{boy:.4,renk:"#de8400"}),oIY=yazi("YAKILAN ISI",{boy:.4,renk:"#e0452a"});oEY.position.set(XO-2.4,-.55,0);oIY.position.set(XO+1.6,-.55,0);sc.add(oEY,oIY);const oK=dyazi({boy:.8,renk:"#e0452a",gen:8});oK.position.set(XO+1.6,6.3,0);sc.add(oK);
  const kg=new THREE.InstancedMesh(new THREE.BoxGeometry(.48,.48,.48),std("#ffffff",0,.5),100);const dm=new THREE.Object3D();for(let i=0;i<100;i++){dm.position.set(XO-2.7+(i%10)*.6,.3+Math.floor(i/10)*.6,0);dm.updateMatrix();kg.setMatrixAt(i,dm.matrix);kg.setColorAt(i,L("#e0452a"))}sc.add(kg);
  const hY=dyazi({boy:.9,renk:"#de8400",gen:6});hY.position.set(XO,-1.0,0);sc.add(hY);
  // EKMEK (x=90)
  const XE=90;const ek=[0,1,2].map(i=>{const m=ekmekM();m.position.set(XE-2.6+i*2.0,0,0);sc.add(m);return m});
  const kova=new THREE.Mesh(new THREE.CylinderGeometry(1.1,.9,1.6,24,1,true),std("#5a6170",.3,.6,{side:THREE.DoubleSide}));kova.position.set(XE+3.6,.8,0);sc.add(kova);
  const kv2=new THREE.Mesh(new THREE.CircleGeometry(.9,24),std("#3a4152",0,.7));kv2.rotation.x=-PI/2;kv2.position.set(XE+3.6,.02,0);sc.add(kv2);
  const ekY=dyazi({boy:.75,renk:"#de8400",gen:10});ekY.position.set(XE-2.6,1.6,0);sc.add(ekY);
  // ÇUBUKLAR (x=130): 1% = .065
  const XB=130,KB=.042;const bars=[["KÖMÜR",32,"#3a4152"],["DOĞAL GAZ",44,"#1580bd"],["NÜKLEER",33,"#13a35a"],["BENZİNLİ",30,"#e0452a",12],["ELEKTRİKLİ",91,"#de8400",87]].map(([ad,v,h,a],i)=>{
    const x=XB-4+i*2.0;const m=new THREE.Mesh(new THREE.BoxGeometry(1.5,1,1.2),std(h,0,.5));sc.add(m);const y=yazi(ad,{boy:.36,renk:"#16213a"});y.position.set(x,i%2?-1.0:-.45,.8);sc.add(y);const d=dyazi({boy:.55,renk:h,gen:8});sc.add(d);
    let r=null;if(a){r=new THREE.Mesh(new THREE.BoxGeometry(1.52,1,1.22),std(h,0,.5,{transparent:true,opacity:.35}));sc.add(r)}return{x,v,a,m,y,d,r}});
  const ar1=araba(),ar2=araba();ar1.position.set(XB-4+3*2.0,0,1.6);ar2.position.set(XB-4+4*2.0,0,1.6);ar1.rotation.y=ar2.rotation.y=-PI/2;sc.add(ar1,ar2);const ak=new THREE.Mesh(new THREE.BoxGeometry(.5,.3,.3),bas("#13a35a"));ak.position.set(0,.75,0);ar2.add(ak);
  const P={ana:{t:V3(-1,2.4,-1),d:34,w:PI/2+.25,p:.2,ky:.13},soru:{t:V3(-1,2.4,-1),d:36,w:PI/2+.3,p:.22,ky:-.02},zin:{t:V3(-1.6,1.8,0),d:25,w:PI/2+.12,p:.16,ky:.12},
    kule:{t:V3(-10.5,5,-2.5),d:29,w:PI/2+.55,p:.12,ky:.12},oran:{t:V3(XO,2.2,0),d:19,w:PI/2,p:.08,ky:.17},hes:{t:V3(XO,3.0,0),d:28,w:PI/2,p:.06,ky:.15},ekm:{t:V3(XE+.6,.9,0),d:18,w:PI/2,p:.1,ky:.1},bar:{t:V3(XB,2.0,0),d:24,w:PI/2,p:.08,ky:.14}};
  const MP={soru:"soru",zincir:"zin",oran:"oran",hesap:"hes",kayip:"kule",ekmek:"ekm",gaz:"bar",araba:"bar",elektrikli:"bar",son:"bar"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const sv=["soru","zincir","kayip"].includes(mod);
    // zincir aşamaları
    const z=mod==="zincir"?u:1;const fA=sm(.05,.2,z),fB=sm(.25,.4,z),fC=sm(.45,.6,z),fD=sm(.65,.8,z);
    alev.material.opacity=sv?fA*(.75+.25*Math.sin(t*13)):0;kan.rotation.x=sv?t*9*fC:0;jen.material.emissive=L("#f2c46b");jen.material.emissiveIntensity=sv?.35*fD*(.6+.4*Math.sin(t*6)):0;
    etk.forEach((m,i)=>{m.visible=mod==="zincir";m.material.opacity=[fA,fB,fC,fD][i]});qY.visible=mod==="soru";qY.material.opacity=sm(.2,.4,u);
    pe.visible=sv&&mod!=="zincir"||(mod==="zincir"&&z>.8);if(pe.visible){for(let i=0;i<NP;i++){const[f0,dy,dz,el]=PD[i];const f=(f0+t*.12)%1;const p=yol(f,el);PP.set([p.x,p.y+dy*.6,p.z+dz*.6],i*3);
        const col=f<.5?L("#e08a2a"):el?L("#f2c46b"):L("#e0452a");PC.set([col.r,col.g,col.b],i*3)}pe.geometry.attributes.position.needsUpdate=pe.geometry.attributes.color.needsUpdate=true}
    const bv=sv&&fB>0;buh.visible=bv;if(bv){for(let i=0;i<NB;i++){const[f0,a,b]=BD[i];const f=(f0+t*.08)%1;const r=1.0+f*2.6;BP.set([-10.5+a*r,6+f*4.5,-2.5+b*r*.6],i*3);const w=1-.3*f;BC.set([w,w,w],i*3)}buh.geometry.attributes.position.needsUpdate=buh.geometry.attributes.color.needsUpdate=true}
    kY.visible=false;kY.position.set(-10.5,-1.2,0);kY.set("%"+Math.round(68*sm(.15,.55,u))+" ISI");
    // oran
    const ov=mod==="oran";[kE,oEY,oIY,oK].forEach(x=>x.visible=ov);kI.forEach((m,i)=>{const k=sm(.3+i*.12,.42+i*.12,u);m.visible=ov&&k>0;const s=i===3?.11:1;m.scale.set(Math.max(.01,k),Math.max(.01,k*s),Math.max(.01,k));m.position.y=i<3?.55+i*1.15:3*1.15+.06});
    oK.visible=false;
    // hesap
    const hv=mod==="hesap";kg.visible=hv;hY.visible=false;if(hv){const n=Math.round(32*sm(.3,.75,u));for(let i=0;i<100;i++)kg.setColorAt(i,L(i<n?"#f2c46b":"#e0452a"));kg.instanceColor.needsUpdate=true;hY.set("%"+n)}
    // ekmek
    const ev_=mod==="ekmek";[kova,kv2,ekY].forEach(x=>x.visible=ev_);ek.forEach((m,i)=>{m.visible=ev_;if(!ev_)return;if(i===0){m.position.set(XE-2.6,0,0);m.rotation.z=0;m.scale.setScalar(1.25);return}const k=eio(sm(.3+(i-1)*.2,.55+(i-1)*.2,u));
      m.position.set(lerp(XE-2.6+i*2.0,XE+3.6,k),lerp(0,1.9,Math.sin(k*PI))+lerp(0,.6,k),0);m.rotation.z=-k*2.4;m.scale.setScalar(lerp(1.25,1.0,k))});ekY.set(u>.75?"1 / 3":"");
    // çubuklar
    const barV=["gaz","araba","elektrikli","son"].includes(mod);const goster={gaz:3,araba:4,elektrikli:5,son:5}[mod]||0;
    bars.forEach((b,i)=>{const vis=barV&&i<goster;[b.m,b.y,b.d].forEach(x=>x.visible=vis);if(b.r)b.r.visible=vis;if(!vis)return;
      const yeni=(mod==="gaz"&&i>=1)||(mod==="araba"&&i===3)||(mod==="elektrikli"&&i===4);const k=yeni?eio(sm(i===2?.5:.1,i===2?.8:.5,u)):1;
      const lo=b.a||b.v;const h=lo*KB*k;b.m.scale.y=Math.max(.01,h);b.m.position.set(b.x,h/2,0);
      if(b.r){const hr=(b.v-b.a)*KB*k;b.r.scale.y=Math.max(.01,hr);b.r.position.set(b.x,h+hr/2,0)}
      b.d.position.set(b.x,b.v*KB*k+.5,.6);b.d.set(b.a?("%"+Math.round(b.a*k)+"–"+Math.round(b.v*k)):("%"+Math.round(b.v*k)));
      b.m.material.emissive=L("#f2c46b");b.m.material.emissiveIntensity=mod==="son"&&i===0?.25+.15*Math.sin(t*4):0});
    ar1.visible=barV&&goster>=4;ar2.visible=barV&&goster>=5;[ar1,ar2].forEach(a=>a.teker.forEach(w=>w.rotation.y=t*4));
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};


/* ---------- KUŞAK: asteroit kuşağının tamamı Ay'dan büyük mü? (NASA Asteroids Lithograph: Mars–Jüpiter arası, > 1 km 1,1–1,9 milyon, Ceres ≈ 950 km, toplam kütle Ay'dan az, Jüpiter'in çekimi gezegen oluşumunu durdurdu; Pitjeva & Pitjev 2018: kuşak 4,008 × 10⁻⁴ Dünya kütlesi; NSSDC: Ay 0,0123 Dünya, çap 3.474 km → ≈ %3,3) ---------- */
S.kusak=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(6,8,9);sc.add(dl);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  const hl=(r,y=0)=>{const a=[];for(let i=0;i<=200;i++){const q=i/200*2*PI;a.push(V3(Math.cos(q)*r,y,Math.sin(q)*r))}return a};
  // ANA: Güneş, Mars, kuşak, Jüpiter (üstten eğik)
  const gn=gunes(1.3);sc.add(gn);const RMa=4.6,RJ=11;
  const oMa=cizgi(hl(RMa),"#e0452a",.7,.2),oJ=cizgi(hl(RJ),"#de8400",.7,.3);sc.add(oMa,oJ);
  const ma=new THREE.Mesh(new THREE.SphereGeometry(.45,48,32),new THREE.MeshStandardMaterial({map:marsTex(),roughness:.95}));sc.add(ma);
  const jp=jupiter(1.25);sc.add(jp);
  const mY=yazi("MARS",{boy:.55,renk:"#e0452a"}),jY=yazi("JÜPİTER",{boy:.6,renk:"#de8400"}),kY=yazi("ASTEROİT KUŞAĞI",{boy:.6,renk:"#16213a"});sc.add(mY,jY,kY);
  const NB=2600,bp=pts(NB,.42,false);sc.add(bp);const BP=bp.geometry.attributes.position.array,BC=bp.geometry.attributes.color.array;const BD=[];
  for(let i=0;i<NB;i++){const r=6.2+Math.pow(rnd(),.8)*2.8;BD.push([rnd()*2*PI,r,(rnd()-.5)*.6,.35+rnd()*.25]);const g=BD[i][3];BC.set([g*.95,g*.78,g*.6],i*3)}
  const qY=yazi("?",{boy:1.6,renk:"#e0452a"});qY.position.set(0,2.2,0);sc.add(qY);
  // yakın plan kayalar
  const NK=160,kg=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1,0),std("#7a6f63",0,.9),NK);const KD=[];for(let i=0;i<NK;i++)KD.push([(rnd()-.5)*9,(rnd()-.5)*1.4,(rnd()-.5)*6,.05+Math.pow(rnd(),3)*.45,rnd()*6,rnd()*6]);sc.add(kg);const dm=new THREE.Object3D();
  const say=dyazi({boy:.9,renk:"#de8400",gen:12});sc.add(say);const sayAlt=yazi("> 1 KM",{boy:.5,renk:"#16213a"});sc.add(sayAlt);
  // CERES + AY (x=60)
  const XC=60,RC=1,RA=RC*3474/950;
  const ce=new THREE.Mesh(new THREE.SphereGeometry(RC,64,48),new THREE.MeshStandardMaterial({map:ayTex(),color:L("#a9a49b"),roughness:.95}));sc.add(ce);
  const ay=new THREE.Mesh(new THREE.SphereGeometry(RA,64,48),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.9}));sc.add(ay);
  const cY=yazi("CERES",{boy:.5,renk:"#16213a"}),aY=yazi("AY",{boy:.6,renk:"#16213a"});sc.add(cY,aY);
  const oC=olcu(V3(-RC,0,0),V3(RC,0,0),"≈ 950 KM","#de8400",{boy:.4,yer:V3(0,-.4,0)});sc.add(oC);
  const oA=olcu(V3(-RA,0,0),V3(RA,0,0),"3.474 KM","#5a6170",{boy:.45,yer:V3(0,-.45,0)});sc.add(oA);
  const yol=new THREE.Group();sc.add(yol);const yw=2*RC*450/950;
  yol.add(new THREE.Mesh(new THREE.BoxGeometry(2*yw,.08,.02),bas("#5a6170")));for(let i=0;i<=2;i++){const n=new THREE.Mesh(new THREE.SphereGeometry(.09,16,12),bas(i===1?"#e0452a":"#1580bd"));n.position.x=-yw+i*yw;yol.add(n)}
  const yY=yazi("İST – ANK – İST",{boy:.34,renk:"#16213a"});yY.position.y=-.4;yol.add(yY);const car=araba();car.scale.setScalar(.22);car.rotation.y=0;yol.add(car);
  // TOPLA (x=110): kuşak tek topa toplanır, yanında Ay
  const XT=110,RAT=1.5,RT=RAT*Math.cbrt(.0326);
  const NT=700,tp=pts(NT,.14,false);sc.add(tp);const TP=tp.geometry.attributes.position.array,TC=tp.geometry.attributes.color.array;const TD=[];
  for(let i=0;i<NT;i++){const a=rnd()*2*PI,r=4+rnd()*2.5;const u=rnd()*2-1,b=rnd()*2*PI,s=Math.sqrt(1-u*u),q=Math.cbrt(rnd())*RT*.95;TD.push([Math.cos(a)*r,(rnd()-.5)*.8,Math.sin(a)*r,Math.cos(b)*s*q,u*q,Math.sin(b)*s*q,rnd()*.4]);const g=.6+rnd()*.3;TC.set([g*.9,g*.82,g*.72],i*3)}
  const top=new THREE.Mesh(new THREE.SphereGeometry(RT,32,24),std("#7a6f63",0,.9));sc.add(top);
  const ayT=new THREE.Mesh(new THREE.SphereGeometry(RAT,64,48),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.9}));ayT.position.set(XT+3.4,RAT,0);sc.add(ayT);
  const tY=yazi("BÜTÜN KUŞAK",{boy:.42,renk:"#de8400"}),atY=yazi("AY",{boy:.5,renk:"#16213a"});sc.add(tY,atY);atY.position.set(XT+3.4,-.45,0);
  const tK=dyazi({boy:.4,renk:"#de8400",gen:14}),aK=dyazi({boy:.4,renk:"#5a6170",gen:14});sc.add(tK,aK);
  // DİLİM (x=160): Ay 30 dilim
  const XD=160,RD=2.6;const dil=new THREE.Group();dil.position.set(XD,RD+.3,0);sc.add(dil);const dl30=[];
  for(let i=0;i<30;i++){const a0=PI/2-(i+1)/30*2*PI;const m=new THREE.Mesh(new THREE.CircleGeometry(RD,4,a0,2*PI/30),bas(i===0?"#de8400":"#b9bcc4",{side:THREE.DoubleSide}));dil.add(m);dl30.push(m);
    const e=cizgi([V3(0,0,.01),V3(Math.cos(a0)*RD,Math.sin(a0)*RD,.01)],"#ffffff",1);dil.add(e)}
  dil.add(cizgi(Array.from({length:121},(_,i)=>V3(Math.cos(i/120*2*PI)*RD,Math.sin(i/120*2*PI)*RD,.02)),"#5a6170",1));
  const dY=yazi("AY ÷ 30",{boy:.5,renk:"#16213a"}),d1Y=yazi("1 DİLİM ≈ %3,3",{boy:.42,renk:"#de8400"}),dkY=yazi("KUŞAK ≈ %3,26",{boy:.42,renk:"#e0452a"});sc.add(dY,d1Y,dkY);
  dY.position.set(XD,-.45,0);
  // Jüpiter çekimi okları
  const oklar=[];for(let i=0;i<6;i++){const g=new THREE.Group();const s1=serit(V3(0,0,0),V3(1,0,0),.05,bas("#de8400"));const h=new THREE.Mesh(new THREE.ConeGeometry(.16,.4,12),bas("#de8400"));h.rotation.z=-PI/2;h.position.x=1.15;g.add(s1,h);sc.add(g);oklar.push(g)}
  const cekY=yazi("JÜPİTER'İN ÇEKİMİ",{boy:.55,renk:"#de8400"});sc.add(cekY);const sonY=yazi("KUŞAK ≈ AY'IN %3'Ü",{boy:.62,renk:"#e0452a"});sc.add(sonY);
  const P={ana:{t:V3(0,0,0),d:56,w:PI/2,p:1.0,ky:.11},soru:{t:V3(0,0,0),d:58,w:PI/2+.2,p:.95,ky:.11},yak:{t:V3(8.2,0,0),d:9,w:PI/2-.2,p:.22,ky:.12},
    cer:{t:V3(XC,.3,0),d:13,w:PI/2,p:.06,ky:.117},cey:{t:V3(XC+4.0,2.8,0),d:27,w:PI/2,p:.06,ky:.07},top:{t:V3(XT+1.8,1.5,0),d:17,w:PI/2,p:.1,ky:.15},dil:{t:V3(XD,3.2,0),d:23,w:PI/2,p:.03,ky:.1},jup:{t:V3(-2,0,2),d:54,w:PI/2,p:1.0,ky:.11}};
  const MP={soru:"soru",sayi:"yak",ceres:"cer",ceyrek:"cey",olc:"top",hesap:"top",dilim:"dil",jupiter:"jup",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const anaV=["soru","sayi","jupiter","son"].includes(mod);[gn,oMa,oJ,ma,jp,bp].forEach(x=>x.visible=anaV);gn.ayar(t,1);jp.ayar(t,0);
    const aM=.6+t*.06,aJ=3.4+t*.004;ma.position.set(Math.cos(aM)*RMa,0,Math.sin(aM)*RMa);jp.position.set(Math.cos(aJ)*RJ,0,Math.sin(aJ)*RJ);
    mY.visible=jY.visible=kY.visible=mod==="soru"||mod==="son";mY.position.copy(ma.position).add(V3(0,1.1,0));jY.position.copy(jp.position).add(V3(0,2.1,0));kY.position.set(0,.9,8.4);
    const jv=mod==="jupiter",jk=jv?sm(.3,.8,u):0;
    if(anaV){for(let i=0;i<NB;i++){const[a0,r,y]=BD[i];const a=a0+t*.9/Math.pow(r,1.5);const rr=r+jk*Math.sin(a0*7+t*3)*.5;BP.set([Math.cos(a)*rr,y,Math.sin(a)*rr],i*3)}bp.geometry.attributes.position.needsUpdate=true}
    qY.visible=mod==="soru";qY.material.opacity=sm(.4,.6,u);
    oklar.forEach((g,i)=>{g.visible=jv&&jk>0;if(!g.visible)return;const a=i/6*2*PI;const from=jp.position.clone();const dir=V3(Math.cos(a),0,Math.sin(a));const p0=V3(Math.cos(aJ+(i-2.5)*.18)*9.5,0,Math.sin(aJ+(i-2.5)*.18)*9.5);
      const d=from.clone().sub(p0).normalize();g.position.copy(p0);g.quaternion.setFromUnitVectors(V3(1,0,0),d);g.scale.set(lerp(.2,2.2,jk),1,1)});
    cekY.visible=false;cekY.material.opacity=jk;cekY.position.copy(jp.position).add(V3(0,-2.2,0));sonY.visible=false;sonY.position.set(0,4.2,-4);sonY.material.opacity=sm(.1,.3,u);
    // yakın plan
    const yv=mod==="sayi";kg.visible=yv;say.visible=sayAlt.visible=false;if(yv){for(let i=0;i<NK;i++){const[x,y,z,s,r1,r2]=KD[i];dm.position.set(8.2+x+Math.sin(t*.2+i)*.1,y,z-t*.15);dm.rotation.set(r1+t*.3,r2+t*.2,0);dm.scale.setScalar(s);dm.updateMatrix();kg.setMatrixAt(i,dm.matrix)}kg.instanceMatrix.needsUpdate=true;
      const k=eio(sm(.35,.85,u));say.set(k<.999?fmt(1.9*k,1)+" MİLYON":"1,1–1,9 MİLYON");say.position.set(8.2,2.5,0);sayAlt.position.set(8.2,1.7,0)}
    // Ceres / Ay
    const cv=mod==="ceres"||mod==="ceyrek";[ce,cY,oC].forEach(x=>x.visible=cv);ay.visible=aY.visible=oA.visible=mod==="ceyrek";yol.visible=mod==="ceres";
    ce.rotation.y=ay.rotation.y=t*.15;if(cv){const k=mod==="ceyrek"?eio(sm(.05,.4,u)):0;ce.position.set(XC,RC,0);ay.position.set(XC+RC+.8+RA,RA,0);cY.position.set(XC,-1.1,0);cY.visible=mod==="ceyrek";oC.position.set(XC,-.35,0);oC.ilerle(mod==="ceres"?sm(.05,.45,u):1);
      aY.position.set(ay.position.x,-1.1,0);oA.position.set(ay.position.x,-.35,0);oA.ilerle(sm(.2,.6,u));ay.scale.setScalar(Math.max(.01,k));
      yol.position.set(XC,-1.45,0);const q=sm(.5,.95,u);car.position.set(lerp(-yw,yw,q),.14,.1);yol.children.forEach(m=>{if(m.material){m.material.transparent=true;m.material.opacity=sm(.45,.6,u)}})}
    // topla / hesap
    const tv=mod==="olc"||mod==="hesap";tp.visible=tv;[top,ayT,tY,atY,tK,aK].forEach(x=>x.visible=tv);ayT.rotation.y=t*.1;
    if(tv){const g=mod==="olc"?eio(sm(.15,.75,u)):1;for(let i=0;i<NT;i++){const[x,y,z,a,b,cc,dd]=TD[i];const k=cl((g-dd*(1-g))/1);const ang=t*.25;const cx=x*Math.cos(ang)-z*Math.sin(ang),cz=x*Math.sin(ang)+z*Math.cos(ang);
        TP.set([XT+lerp(cx,a,k),RT+.3+lerp(y,b,k),lerp(cz,cc,k)],i*3)}tp.geometry.attributes.position.needsUpdate=true;
      top.position.set(XT,RT+.3,0);top.scale.setScalar(Math.max(.01,sm(.85,1,g)));tp.visible=g<.999;tY.position.set(XT,-.45,0);
      tK.position.set(XT,-1.0,0);aK.position.set(XT+3.4,-1.0,0);
      if(mod==="olc"){tK.set(g>.8?"≈ 0,0004 DÜNYA":"");aK.set("")}else{const k=sm(.1,.4,u),k2=sm(.5,.85,u);aK.set(k>0?fmt(.0123*k,4)+" DÜNYA":"");tK.set(k2>0?"≈ %"+Math.round(3*k2)+" AY":"≈ 0,0004 DÜNYA")}}
    // dilim
    const dv=mod==="dilim";dil.visible=dY.visible=dv;d1Y.visible=dkY.visible=false;if(dv){const k=eio(sm(.2,.55,u));const a=PI/2-PI/30;dl30[0].position.set(Math.cos(a)*k*.9,Math.sin(a)*k*.9,.05);
      d1Y.position.set(XD,2*RD+1.4,0);d1Y.material.opacity=sm(.3,.5,u);dkY.position.set(XD,2*RD+.85,0);dkY.material.opacity=sm(.6,.8,u)}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- ÇAMAŞIR: makinenin elektriğinin yüzde kaçı suyu ısıtır? (ENERGY STAR: 'Water heating consumes about 90% of the energy'; sıcak → ılık 'cut energy use in half'; fizik: 15 → 30 °C = 15 °C, 15 → 60 °C = 45 °C → 3 kat; 1 L × 4.184 J × 45 ≈ 52 Wh ≈ 2,7 telefon) ---------- */
function camasirM(){const g=new THREE.Group();const beyaz=std("#eef1f6",.1,.45);
  const gv=new THREE.Mesh(new THREE.BoxGeometry(2.2,2.5,1.9),beyaz);gv.position.y=1.25;g.add(gv);
  const pn=new THREE.Mesh(new THREE.BoxGeometry(2.2,.36,.06),std("#d5dae2",0,.5));pn.position.set(0,2.32,.96);g.add(pn);
  const dg=new THREE.Mesh(new THREE.CylinderGeometry(.16,.16,.06,24),std("#5a6170",.4,.4));dg.rotation.x=PI/2;dg.position.set(.7,2.32,1.0);g.add(dg);
  const ek=new THREE.Mesh(new THREE.PlaneGeometry(.5,.16),bas("#16213a"));ek.position.set(-.35,2.32,1.0);g.add(ek);
  const hal=new THREE.Mesh(new THREE.TorusGeometry(.72,.09,16,64),std("#b8bec8",.6,.3));hal.position.set(0,1.05,.98);g.add(hal);
  const ic=new THREE.Mesh(new THREE.CircleGeometry(.7,64),bas("#c9d3e0"));ic.position.set(0,1.05,.955);g.add(ic);
  const tam=new THREE.Group();tam.position.set(0,1.05,.96);g.add(tam);
  const ren=["#e0452a","#1580bd","#13a35a","#de8400","#7b5cc4"];for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.2,20,14),std(ren[i],0,.8));const a=i/5*2*PI;m.position.set(Math.cos(a)*.38,Math.sin(a)*.38,0);m.scale.set(1.3,.8,.3);tam.add(m)}
  for(let i=0;i<12;i++){const a=i/12*2*PI;const d=new THREE.Mesh(new THREE.CircleGeometry(.03,10),bas("#9aa3b5"));d.position.set(Math.cos(a)*.6,Math.sin(a)*.6,.005);tam.add(d)}
  const sh=new THREE.Shape();const th=Math.acos(.15/.7);sh.absarc(0,0,.7,-PI/2-th,-PI/2+th,false);sh.lineTo(Math.cos(-PI/2-th)*.7,Math.sin(-PI/2-th)*.7);
  const su=new THREE.Mesh(new THREE.ShapeGeometry(sh,48),bas("#4aa8e8",{transparent:true,opacity:.55}));su.position.set(0,1.05,.99);g.add(su);
  const cam_=new THREE.Mesh(new THREE.CircleGeometry(.7,64),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.12}));cam_.position.set(0,1.05,1.0);g.add(cam_);
  const ayak=[[-.9,.9],[.9,.9],[-.9,-.9],[.9,-.9]].forEach(([x,z])=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,.08,10),bas("#3a4152"));m.position.set(x,-.02,z*.9);g.add(m)});
  g.tambur=tam;g.su=su;return g}
function termoM(){const g=new THREE.Group();const cm=new THREE.MeshStandardMaterial({color:L("#ffffff"),transparent:true,opacity:.35,roughness:.1});
  const tb=new THREE.Mesh(new THREE.CylinderGeometry(.2,.2,4,24,1,true),cm);tb.position.y=2.25;g.add(tb);const ku=new THREE.Mesh(new THREE.SphereGeometry(.38,24,16),std("#e0452a",0,.4));ku.position.y=.1;g.add(ku);
  g.add(cizgi(Array.from({length:2},(_,i)=>V3(-.2,.25+i*4,0)),"#5a6170",1));g.add(cizgi(Array.from({length:2},(_,i)=>V3(.2,.25+i*4,0)),"#5a6170",1));
  for(let c=0;c<=70;c+=10){const y=.35+c/70*3.7;g.add(cizgi([V3(.22,y,0),V3(.42,y,0)],"#5a6170",1));const t=yazi(String(c),{boy:.24,renk:"#5a6170"});t.position.set(.72,y,0);g.add(t)}
  const mavi=new THREE.Mesh(new THREE.CylinderGeometry(.15,.15,1,16),std("#1580bd",0,.4));g.add(mavi);const kir=new THREE.Mesh(new THREE.CylinderGeometry(.15,.15,1,16),std("#e0452a",0,.4));g.add(kir);
  g.ayar=(c0,c1)=>{const y0=.35,y1=.35+c0/70*3.7,y2=.35+c1/70*3.7;mavi.scale.y=Math.max(.01,y1-y0+.2);mavi.position.y=(y0-.2+y1)/2;kir.visible=c1>c0+.05;kir.scale.y=Math.max(.01,y2-y1);kir.position.y=(y1+y2)/2;return y2};return g}
S.camasir=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const zem=new THREE.Mesh(new THREE.PlaneGeometry(300,40),new THREE.MeshLambertMaterial({color:L("#efeee9")}));zem.rotation.x=-PI/2;zem.position.set(90,-.001,0);zem.userData.kabuk=1;sc.add(zem);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  const mk=camasirM();sc.add(mk);
  // rezistans (önde şematik) + motor (yanda)
  const rz=new THREE.Group();rz.position.set(0,.32,1.0);mk.add(rz);const rzp=[];for(let i=0;i<=80;i++){const q=i/80;rzp.push(V3(lerp(-.6,.6,q),Math.sin(q*PI*8)*.07,0))}const rzL=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(rzp),120,.03,8),std("#5a6170",.5,.4));rz.add(rzL);
  const mo=new THREE.Mesh(new THREE.CylinderGeometry(.28,.28,.5,24),std("#5a6170",.6,.35));mo.rotation.z=PI/2;mo.position.set(1.45,.45,.3);sc.add(mo);const moK=new THREE.Mesh(new THREE.BoxGeometry(.06,.4,.06),bas("#1580bd"));moK.position.set(1.72,.45,.3);sc.add(moK);
  const rY=yazi("REZİSTANS",{boy:.28,renk:"#e0452a"}),moY=yazi("MOTOR",{boy:.28,renk:"#1580bd"});rY.position.set(0,.02,1.1);moY.position.set(1.5,-.05,.6);sc.add(rY,moY);
  const isi=[];for(let i=0;i<3;i++){const m=new THREE.Mesh(new THREE.TorusGeometry(1,.02,8,64),bas("#e0452a",{transparent:true,opacity:0}));m.position.set(0,1.05,1.02);sc.add(m);isi.push(m)}
  const pr=prizM();pr.scale.setScalar(.8);pr.position.set(-3.2,.9,0);pr.rotation.y=PI/2;sc.add(pr);
  const kab=cizgi([V3(-3.15,.9,0),V3(-2.6,.4,0),V3(-1.6,.15,.3),V3(-1.1,.5,.3)],"#16213a",1);sc.add(kab);
  // 10 enerji topu
  const NE=10,et=[];for(let i=0;i<NE;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.13,16,12),bas("#f2c46b"));sc.add(m);et.push(m)}
  const yolE=(f,mot)=>{const A=V3(-3.1,.9,0),B=V3(-1.1,.6,.6);if(f<.5)return A.clone().lerp(B,f/.5);const q=(f-.5)/.5;const C=mot?V3(1.45,.45,.75):V3(lerp(-.55,.55,(f*7)%1),.32,1.15);return B.clone().lerp(C,Math.min(1,q*1.4))};
  const qY=yazi("?",{boy:1.1,renk:"#e0452a"});qY.position.set(0,3.2,0);sc.add(qY);
  // TERMOMETRE (x=40)
  const XT=40;const tA=termoM(),tB=termoM();tA.position.set(XT-1.8,0,0);tB.position.set(XT+1.8,0,0);sc.add(tA,tB);
  const tAY=dyazi({boy:.5,renk:"#de8400",gen:8}),tBY=dyazi({boy:.5,renk:"#e0452a",gen:8});sc.add(tAY,tBY);const mY=yazi("MUSLUK 15 °C",{boy:.34,renk:"#1580bd"});mY.position.set(XT,-.6,0);sc.add(mY);
  const fA=dyazi({boy:.42,renk:"#de8400",gen:6}),fB=dyazi({boy:.42,renk:"#e0452a",gen:6});sc.add(fA,fB);const x3=dyazi({boy:.8,renk:"#e0452a",gen:5});x3.position.set(XT,4.9,0);sc.add(x3);
  // LİTRE (x=80)
  const XL=80;const si=siseM();si.scale.setScalar(1.6);si.position.set(XL-2.6,0,0);sc.add(si);const lY=yazi("1 LİTRE",{boy:.34,renk:"#1580bd"});lY.position.set(XL-2.6,-.45,0);sc.add(lY);
  const whS=new THREE.Mesh(new THREE.BoxGeometry(1.0,1,1.0),std("#de8400",0,.5));sc.add(whS);const whY=dyazi({boy:.5,renk:"#de8400",gen:8});sc.add(whY);const whA=yazi("+45 °C",{boy:.3,renk:"#e0452a"});whA.position.set(XL-.8,-.45,0);sc.add(whA);
  const tel=[0,1,2].map(i=>{const p=telefon({tex:ekranTex()});p.scale.setScalar(.85);p.position.set(XL+1.2+i*.85,1.0,0);sc.add(p);return p});const telY=dyazi({boy:.42,renk:"#13a35a",gen:12});telY.position.set(XL+2.05,-.2,0);sc.add(telY);
  // ILIK (x=120)
  const XI=120,KI=3.2;const ib=[["SICAK","#e0452a",1,"1"],["ILIK","#de8400",.5,"½"],["SOĞUK","#1580bd",.22,"DAHA AZ"]].map(([ad,h,v,et_],i)=>{const x=XI-2.4+i*2.4;const m=new THREE.Mesh(new THREE.BoxGeometry(1.5,1,1.1),std(h,0,.5));sc.add(m);
    const y=yazi(ad,{boy:.36,renk:"#16213a"});y.position.set(x,-.45,.6);sc.add(y);const d=yazi(et_,{boy:i===2?.32:.5,renk:h});sc.add(d);return{x,v,m,y,d}});
  const P={ana:{t:V3(-.3,1.3,0),d:12,w:PI/2-.12,p:.12,ky:.1},soru:{t:V3(0,1.4,0),d:11,w:PI/2-.25,p:.14,ky:.1},en:{t:V3(-.8,1.0,.4),d:12.5,w:PI/2-.05,p:.12,ky:.11},
    ter:{t:V3(XT,2.3,0),d:17,w:PI/2,p:.05,ky:.12},lit:{t:V3(XL-.3,1.3,0),d:14.5,w:PI/2,p:.08,ky:.06},ili:{t:V3(XI,1.6,0),d:16,w:PI/2,p:.08,ky:.12}};
  const MP={soru:"soru",iki:"ana",doksan:"en",onda:"en",musluk:"ter",hesap:"ter",litre:"lit",ilik:"ili",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const anaV=["soru","iki","doksan","onda","son"].includes(mod);mk.tambur.rotation.z=-t*(anaV?2.4:0);
    const sic=mod==="soru"?0:mod==="iki"?sm(.4,.8,u):1;rzL.material.emissive=L("#e0452a");rzL.material.emissiveIntensity=sic*(.7+.2*Math.sin(t*6));rzL.material.color=L(sic>.3?"#e0452a":"#5a6170");
    isi.forEach((m,i)=>{const f=((t*.5+i/3)%1);m.scale.setScalar(.75+f*1.1);m.material.opacity=anaV&&sic>.3?(1-f)*.6*sic:0});
    moK.rotation.x=t*8;rY.visible=moY.visible=mod!=="soru";[rY,moY].forEach(y=>y.material.opacity=mod==="iki"?sm(.2,.4,u):1);
    qY.visible=mod==="soru";qY.material.opacity=sm(.4,.6,u);
    const ev=mod==="doksan"||mod==="onda"||mod==="son";et.forEach((m,i)=>{m.visible=ev;if(!ev)return;const mot=i===4;const f=(i/NE+t*.18)%1;m.position.copy(yolE(f,mot));m.material.color=L(f<.5?"#f2c46b":mot?"#1580bd":"#e0452a");m.scale.setScalar(mod==="onda"&&mot?1.6:1)});
    // termometre
    const tv=mod==="musluk"||mod==="hesap";[tA,tB,tAY,tBY,mY,fA,fB,x3].forEach(x=>x.visible=tv);
    if(tv){const k1=mod==="musluk"?sm(.4,.7,u):1;const kA=mod==="hesap"?eio(sm(.05,.35,u)):0,kB=mod==="hesap"?eio(sm(.3,.7,u)):0;
      const yA=tA.ayar(15*k1,15+15*kA),yB=tB.ayar(15*k1,15+45*kB);tAY.position.set(XT-1.8,4.6,0);tBY.position.set(XT+1.8,4.6,0);tAY.set(mod==="hesap"?"30 °C":"");tBY.set(mod==="hesap"?"60 °C":"");
      fA.position.set(XT-.9,yA-.4,0);fB.position.set(XT+.9,yB-1.4,0);fA.set(kA>.5?"+15":"");fB.set(kB>.5?"+45":"");x3.set(mod==="hesap"&&u>.75?"3 ×":"");x3.visible=false;mY.material.opacity=k1}
    // litre
    const lv=mod==="litre";[si,lY,whS,whY,whA,telY].forEach(x=>x.visible=lv);tel.forEach(p=>p.visible=lv);
    if(lv){const k=eio(sm(.15,.5,u));const h=52*.045*k;whS.scale.y=Math.max(.01,h);whS.position.set(XL-.8,h/2,0);whY.position.set(XL-.8,h+.45,0);whY.set(fmt(52*k)+" WH");
      const tk=eio(sm(.55,.9,u))*2.7;tel.forEach((p,i)=>{p.ekran.ciz(cl(tk-i),undefined);p.rotation.y=Math.sin(t*.6+i)*.15});telY.set(tk>0?"≈ "+fmt(tk,1)+" TELEFON":"")}
    // ılık
    const iv=mod==="ilik";ib.forEach((b,i)=>{[b.m,b.y,b.d].forEach(x=>x.visible=iv);if(!iv)return;const k=i===0?1:eio(sm(.15+(i-1)*.35,.45+(i-1)*.35,u));const h=Math.max(.01,b.v*KI*k);b.m.scale.y=h;b.m.position.set(b.x,h/2,0);b.d.position.set(b.x,h+.45,.6);b.d.material.opacity=k});
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};
/* ---------- GÜNEŞ DÖNÜŞÜ: Güneş bir turu kaç günde atar? (NASA NSSDC: ω(L) = 14,37 − 2,33 sin²L − 1,56 sin⁴L °/gün → ekvator ≈ 25 gün, kutup ≈ 34 gün; NASA Marshall: ekvator hızlı, kutup yavaş; r 695.700 km → çevre ≈ 4,37 milyon km ≈ 109 Dünya; ≈ 7.270 km/sa ≈ 8 × uçak; İstanbul–Ankara ≈ 3 dk 43 sn) ---------- */
S.gunesdon=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(6,8,9);sc.add(dl);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  const RS=3,om=L=>{const s=Math.sin(L)**2;return 14.37-2.33*s-1.56*s*s};// derece/gün
  const gn=new THREE.Mesh(new THREE.SphereGeometry(RS,96,64),new THREE.MeshStandardMaterial({color:L("#ffc23a"),emissive:L("#ff9a1a"),emissiveIntensity:.35,roughness:.8}));sc.add(gn);
  // ışın halkası (sabit, billboard)
  const ig=new THREE.Group();ig.userData.bb=1;sc.add(ig);for(let i=0;i<20;i++){const a=i/20*2*PI;const m=new THREE.Mesh(new THREE.PlaneGeometry(.16,.7),bas("#f0a020"));m.position.set(Math.cos(a)*(RS+.75),Math.sin(a)*(RS+.75),0);m.rotation.z=a-PI/2;ig.add(m)}
  // eksen + dönüş oku
  const ek=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,RS*2+2.4,8),bas("#16213a"));sc.add(ek);
  const okG=new THREE.Group();okG.position.y=RS+.9;sc.add(okG);const okY=new THREE.Mesh(new THREE.TorusGeometry(.6,.05,8,48,PI*1.4),bas("#e0452a"));okY.rotation.x=PI/2;okG.add(okY);
  const okU=new THREE.Mesh(new THREE.ConeGeometry(.14,.34,12),bas("#e0452a"));okU.position.set(Math.cos(PI*1.4)*.6,0,-Math.sin(PI*1.4)*.6);okU.rotation.set(0,0,0);okU.rotation.x=PI/2;okU.rotation.z=PI*1.4;okG.add(okU);
  // leke sütunu: enlem -75..75
  const LAT=[];for(let d=-75;d<=75;d+=15)LAT.push(d*PI/180);
  const lek=LAT.map(la=>{const vurgu=la===0?"#de8400":Math.abs(la-75*PI/180)<1e-3?"#1580bd":"#5a3a10";const r=la===0||Math.abs(la-75*PI/180)<1e-3?.26:.17;
    const m=new THREE.Mesh(new THREE.SphereGeometry(r,20,14),bas(vurgu));m.scale.z=.35;sc.add(m);return{la,m}});
  const lekPos=(la,lo)=>V3(Math.cos(la)*Math.sin(lo)*RS*1.005,Math.sin(la)*RS*1.005,Math.cos(la)*Math.cos(lo)*RS*1.005);
  const hl=(r,y,n=160)=>Array.from({length:n+1},(_,i)=>{const q=i/n*2*PI;return V3(Math.sin(q)*r,y,Math.cos(q)*r)});
  const ekv=new THREE.Mesh(new THREE.TorusGeometry(RS*1.01,.045,8,160),bas("#de8400"));ekv.rotation.x=PI/2;sc.add(ekv);
  const LK=75*PI/180;const kut=new THREE.Mesh(new THREE.TorusGeometry(RS*Math.cos(LK)*1.01,.04,8,80),bas("#1580bd"));kut.rotation.x=PI/2;kut.position.y=RS*Math.sin(LK);sc.add(kut);
  const ekvY=yazi("EKVATOR",{boy:.62,renk:"#de8400"}),kutY=yazi("KUTUP",{boy:.62,renk:"#1580bd"});sc.add(ekvY,kutY);
  const gunY=dyazi({boy:.9,renk:"#16213a",gen:12});sc.add(gunY);const e1=dyazi({boy:.62,renk:"#de8400",gen:11,sol:true}),k1=dyazi({boy:.62,renk:"#1580bd",gen:11,sol:true});sc.add(e1,k1);
  const qY=yazi("?",{boy:1.4,renk:"#e0452a"});qY.position.set(RS+1.6,RS+.4,0);sc.add(qY);
  const gazY=yazi("GAZ",{boy:.6,renk:"#e06a10"});gazY.position.set(-RS-1.4,RS+.2,0);sc.add(gazY);
  // çevre: iz + Dünya noktası
  const iz=cizgi(hl(RS*1.03,0,240),"#e0452a",1);sc.add(iz);const izTop=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),bas("#e0452a"));sc.add(izTop);
  const dn=dunya(RS/109);dn.position.set(RS+1.4,-.2,1.2);sc.add(dn);const dnH=new THREE.Mesh(new THREE.TorusGeometry(.22,.02,8,40),bas("#1580bd"));dnH.position.copy(dn.position);sc.add(dnH);
  const dnY=yazi("DÜNYA",{boy:.5,renk:"#1580bd"});dnY.position.copy(dn.position).add(V3(0,-.5,0));sc.add(dnY);
  const cvY=dyazi({boy:.55,renk:"#e0452a",gen:14});sc.add(cvY);
  // hız oku (önde, ekvatorda teğet)
  const hok=new THREE.Group();const hs=serit(V3(0,0,0),V3(1,0,0),.06,bas("#e0452a"));const hh=new THREE.Mesh(new THREE.ConeGeometry(.2,.5,12),bas("#e0452a"));hh.rotation.z=-PI/2;hh.position.x=1.2;hok.add(hs,hh);hok.position.set(0,0,RS*1.06);sc.add(hok);
  const hzY=dyazi({boy:.6,renk:"#e0452a",gen:12});sc.add(hzY);
  // UÇAK (x=40)
  const XU=40,SK=.9;const ucG=ucakM();ucG.rotation.z=-PI/2;ucG.scale.setScalar(.8);ucG.position.set(XU-4.8,1.6,0);sc.add(ucG);
  const mg=new THREE.Mesh(new THREE.SphereGeometry(.45,32,24),std("#ffc23a",0,.7,{emissive:L("#ff9a1a"),emissiveIntensity:.35}));mg.position.set(XU-4.8,-.4,0);sc.add(mg);
  const bU=new THREE.Mesh(new THREE.BoxGeometry(1,.5,.4),std("#1580bd",0,.5)),bG=new THREE.Mesh(new THREE.BoxGeometry(1,.5,.4),std("#de8400",0,.5));sc.add(bU,bG);
  const bUY=dyazi({boy:.55,renk:"#1580bd",gen:12}),bGY=dyazi({boy:.55,renk:"#de8400",gen:12});sc.add(bUY,bGY);const x8=dyazi({boy:.8,renk:"#e0452a",gen:5});x8.position.set(XU,3.2,0);sc.add(x8);
  // ANKARA (x=80)
  const XA=80,YW=4.5;const yol=new THREE.Mesh(new THREE.BoxGeometry(YW*2,.12,.3),bas("#5a6170"));yol.position.set(XA,0,0);sc.add(yol);
  const nI=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),bas("#1580bd")),nA=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),bas("#e0452a"));nI.position.set(XA-YW,0,0);nA.position.set(XA+YW,0,0);sc.add(nI,nA);
  const iY=yazi("İSTANBUL",{boy:.48,renk:"#16213a"}),aY=yazi("ANKARA",{boy:.48,renk:"#16213a"});iY.position.set(XA-YW,-.5,0);aY.position.set(XA+YW,-.5,0);sc.add(iY,aY);
  const kmY=yazi("≈ 450 KM",{boy:.5,renk:"#5a6170"});kmY.position.set(XA,.45,0);sc.add(kmY);
  const top=new THREE.Mesh(new THREE.SphereGeometry(.3,24,16),std("#ffc23a",0,.7,{emissive:L("#ff9a1a"),emissiveIntensity:.4}));sc.add(top);const tiz=new THREE.Mesh(new THREE.BoxGeometry(1,.1,.1),bas("#de8400"));sc.add(tiz);
  const kd=kadranM("#e0452a");kd.scale.setScalar(1.1);kd.position.set(XA,2.4,0);sc.add(kd);const kdY=dyazi({boy:.7,renk:"#e0452a",gen:9});kdY.position.set(XA,3.9,0);sc.add(kdY);
  const P={ana:{t:V3(0,0,0),d:28,w:PI/2-.35,p:.22,ky:.1},soru:{t:V3(0,0,0),d:32,w:PI/2-.25,p:.2,ky:.1},ekv:{t:V3(0,0,0),d:28,w:PI/2-.45,p:.28,ky:.1},kut:{t:V3(0,.6,0),d:28,w:PI/2-.3,p:.5,ky:.1},
    cev:{t:V3(.6,0,0),d:28,w:PI/2-.15,p:.45,ky:.1},hiz:{t:V3(.5,0,.5),d:29,w:PI/2-.05,p:.18,ky:.1},uc:{t:V3(XU-.6,.6,0),d:21,w:PI/2,p:.04,ky:.1},ank:{t:V3(XA,1.4,0),d:24,w:PI/2,p:.06,ky:.1}};
  const MP={soru:"soru",gaz:"ana",ekvator:"ekv",kutup:"kut",cevre:"cev",hiz:"hiz",ucak:"uc",ankara:"ank",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const gv=!["ucak","ankara"].includes(mod);[gn,ig,ek,okG].forEach(x=>x.visible=gv);lek.forEach(l=>l.m.visible=gv);
    // simülasyon günü
    let D=0,giris=1;
    if(mod==="soru")D=u*3;else if(mod==="gaz")D=eio(sm(.1,.95,u))*14;else if(mod==="ekvator")D=25.05*eio(sm(.12,.9,u));else if(mod==="kutup")D=34.35*eio(sm(.12,.9,u));
    else if(mod==="cevre")D=0;else if(mod==="hiz")D=u*6;else if(mod==="son")D=25.05;
    if(["ekvator","kutup"].includes(mod))giris=sm(0,.1,u);
    const lo0=-.55;lek.forEach(l=>{const lo=lo0+om(l.la)*D*PI/180;l.m.position.copy(lekPos(l.la,lo));l.m.lookAt(V3(0,0,0));l.m.scale.setScalar(giris);l.m.scale.z=.35*giris});
    okG.rotation.y=-t*.5;
    ekv.visible=gv&&mod!=="soru";kut.visible=gv&&["kutup","son"].includes(mod);ekvY.visible=["ekvator","kutup","son"].includes(mod);kutY.visible=["kutup","son"].includes(mod);
    ekvY.position.set(-RS-1.8,-.7,0);kutY.position.set(-RS*Math.cos(LK)-1.6,RS*Math.sin(LK)+.55,0);
    gunY.visible=["gaz","ekvator","kutup"].includes(mod);gunY.position.set(0,-RS-.9,0);gunY.set(fmt(D,1)+" GÜN");
    e1.visible=["ekvator","kutup","son"].includes(mod);k1.visible=["kutup","son"].includes(mod);
    e1.position.set(RS+.35,-.7,0);k1.position.set(RS*Math.cos(LK)+.9,RS*Math.sin(LK)+.55,0);
    e1.set(mod==="son"||D>=25?"≈ 25 GÜN ✓":"");k1.set(mod==="son"||D>=34.3?"≈ 34 GÜN ✓":"");
    qY.visible=mod==="soru";qY.material.opacity=sm(.4,.6,u);gazY.visible=mod==="gaz";gazY.material.opacity=sm(.1,.3,u);
    const cv=mod==="cevre";iz.visible=izTop.visible=cv;cvY.visible=false;[dn,dnH,dnY].forEach(x=>x.visible=cv&&u>.55);
    if(cv){const k=eio(sm(.05,.6,u));iz.ilerle(k);const q=k*2*PI;izTop.position.set(Math.sin(q)*RS*1.03,0,Math.cos(q)*RS*1.03);cvY.position.set(0,-RS-1.1,0);cvY.set(fmt(Math.round(4370000*k/1000)*1000)+" KM");dn.ayar(t,{rot:1})}
    const hv=mod==="hiz";hok.visible=hv;hzY.visible=false;if(hv){const k=eio(sm(.2,.7,u));hok.scale.set(lerp(.1,1.6,k),1,1);hzY.position.set(1.2,-.75,RS*1.06);hzY.set(fmt(Math.round(7300*k/10)*10)+" KM/SA")}
    // uçak
    const uv=mod==="ucak";[ucG,mg,bU,bG,bUY,bGY,x8].forEach(x=>x.visible=uv);
    if(uv){const k1_=eio(sm(.05,.3,u)),k2=eio(sm(.3,.8,u));const L1=SK*k1_,L2=SK*8.1*k2;bU.scale.x=Math.max(.01,L1);bU.position.set(XU-4.1+L1/2,1.6,0);bG.scale.x=Math.max(.01,L2);bG.position.set(XU-4.1+L2/2,-.4,0);
      bUY.position.set(XU-4.1+L1+1.5,1.6,0);bUY.set("900 KM/SA");bGY.position.set(XU-4.1+Math.max(L2-1.6,1.6),-1.1,0);bGY.set(k2>0?fmt(Math.round(7300*k2/10)*10)+" KM/SA":"");x8.set(u>.82?"≈ 8 ×":"")}
    // ankara
    const av=mod==="ankara";[yol,nI,nA,iY,aY,kmY,top,tiz,kd,kdY].forEach(x=>x.visible=av);
    if(av){const k=sm(.1,.85,u);const x=XA-YW+2*YW*k;top.position.set(x,.35,0);tiz.scale.x=Math.max(.01,2*YW*k);tiz.position.set(XA-YW+YW*k,.35,0);const sn=Math.round(223*k);kd.ibre(sn/60/4*2*PI);kdY.set(Math.floor(sn/60)+" DK "+String(sn%60).padStart(2,"0")+" SN")}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- AY IŞIĞI: güneş paneli dolunayda kaç vat üretir? (DOE/NREL: STC 1.000 W/m²; NASA NSSDC: Güneş −26,74, dolunay −12,74 kadir → 14 kadir ≈ 2,512¹⁴ ≈ 400.000; 400 W ÷ 400.000 = 1 mW; 19 Wh telefon → 19.000 sa ≈ 2,2 yıl) ---------- */
S.ayisigi=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  const zem=new THREE.Mesh(new THREE.PlaneGeometry(300,300),new THREE.MeshLambertMaterial({color:L("#efeee9")}));zem.rotation.x=-PI/2;zem.position.set(60,-.001,-130);zem.userData.kabuk=1;sc.add(zem);
  // panel + ayak
  const pg=new THREE.Group();sc.add(pg);const pn=panel(1.6,2.6);pn.rotation.x=-PI/2+.62;pn.position.set(0,1.15,0);pg.add(pn);
  [[-.65,.55],[.65,.55],[-.65,-.7],[.65,-.7]].forEach(([x,z])=>{const h=z>0?.55:1.75;const m=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,h,8),std("#8a909c",.6,.4));m.position.set(x,h/2,z*.8);pg.add(m)});
  // gökyüzü kaynakları
  const SP=V3(-2.7,4.7,-1.5);const ay=new THREE.Mesh(new THREE.SphereGeometry(1.1,48,32),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.9,emissive:L("#ffffff"),emissiveIntensity:.15}));ay.position.copy(SP);sc.add(ay);
  const gs=new THREE.Mesh(new THREE.SphereGeometry(1.1,48,32),std("#ffc23a",0,.7,{emissive:L("#ff9a1a"),emissiveIntensity:.45}));gs.position.copy(SP);sc.add(gs);
  const ayY=yazi("DOLUNAY",{boy:.4,renk:"#5a6170"});ayY.position.copy(SP).add(V3(0,-1.6,0));sc.add(ayY);
  const isn=[];for(let i=0;i<9;i++){const q=V3((i%3-1)*.55,0,(Math.floor(i/3)-1)*.6);const a=SP.clone().add(V3((i%3-1)*.3,(Math.floor(i/3)-1)*.3,0)),b=V3(0,1.25,0).add(q);const l=cizgi([a,b],"#de8400",1,.18);sc.add(l);isn.push(l)}
  const wY=dyazi({boy:1.0,renk:"#16213a",gen:12});wY.position.set(1.0,3.3,0);sc.add(wY);const wA=yazi("1.000 W/m²",{boy:.36,renk:"#de8400"});wA.position.set(-3.0,2.9,0);sc.add(wA);
  const qY=yazi("?",{boy:1.1,renk:"#e0452a"});qY.position.set(2.6,4.4,0);sc.add(qY);
  // telefon + kablo
  const tel=telefon({tex:ekranTex()});tel.scale.setScalar(.9);tel.position.set(2.4,.75,.6);sc.add(tel);const kab=cizgi([V3(.5,1.4,-.3),V3(1.2,.15,.2),V3(2.1,.1,.6),V3(2.4,.05,.6)],"#16213a",1);sc.add(kab);
  const saY=dyazi({boy:.5,renk:"#1580bd",gen:14});saY.position.set(2.4,2.1,.6);sc.add(saY);
  // KADİR (x=40): sayı doğrusu
  const XK=40,KX=v=>XK+(v+19.5)*.45;const ln=new THREE.Mesh(new THREE.BoxGeometry(20*.45,.08,.08),bas("#16213a"));ln.position.set(KX(-19.5),1,0);sc.add(ln);const kG=[ln];
  for(let v=-28;v<=-10;v+=2){const etk=v%4===0;const m=new THREE.Mesh(new THREE.BoxGeometry(.04,.3,.04),bas("#16213a"));m.position.set(KX(v),1,0);sc.add(m);kG.push(m);if(etk){const y=yazi(String(v).replace("-","−"),{boy:.5,renk:"#5a6170"});y.position.set(KX(v),.45,0);sc.add(y);kG.push(y)}}
  const kGs=new THREE.Mesh(new THREE.SphereGeometry(.38,32,24),std("#ffc23a",0,.7,{emissive:L("#ff9a1a"),emissiveIntensity:.45}));kGs.position.set(KX(-26.74),1.9,0);sc.add(kGs);
  const kAy=new THREE.Mesh(new THREE.SphereGeometry(.38,32,24),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.9}));kAy.position.set(KX(-12.74),1.9,0);sc.add(kAy);
  const kGY=yazi("−26,74",{boy:.6,renk:"#de8400"}),kAY=yazi("−12,74",{boy:.6,renk:"#5a6170"});kGY.position.set(KX(-26.74),2.65,0);kAY.position.set(KX(-12.74),2.65,0);sc.add(kGY,kAY);
  const br=cizgi([V3(KX(-26.74),3.2,0),V3(KX(-26.74),3.45,0),V3(KX(-12.74),3.45,0),V3(KX(-12.74),3.2,0)],"#e0452a",1);sc.add(br);const brY=yazi("14 KADİR",{boy:.65,renk:"#e0452a"});brY.position.set(KX(-19.74),3.95,0);sc.add(brY);
  const parY=yazi("PARLAK ←",{boy:.5,renk:"#de8400"}),sonukY=yazi("→ SÖNÜK",{boy:.5,renk:"#5a6170"});parY.position.set(KX(-26.5),-.1,0);sonukY.position.set(KX(-12),-.1,0);sc.add(parY,sonukY);kG.push(parY,sonukY);
  // KAT (x=40, merdiven 14 basamak)
  const bas14=[];for(let i=0;i<14;i++){const h=.31*(i+1);const m=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.6),std(i===13?"#de8400":"#f2c46b",0,.6));sc.add(m);bas14.push({m,h,x:XK-4.2+i*.65})}
  const katY=dyazi({boy:.9,renk:"#de8400",gen:14});katY.position.set(XK-1.6,4.6,0);sc.add(katY);const katA=dyazi({boy:.5,renk:"#5a6170",gen:12});katA.position.set(XK-1.6,3.85,0);sc.add(katA);
  // PARLAK (x=80): 1 sn kadran vs 4,6 gün
  const XP=80;const kd=kadranM("#de8400");kd.scale.setScalar(1.2);kd.position.set(XP-2.6,2.0,0);sc.add(kd);const kdS=new THREE.Mesh(new THREE.SphereGeometry(.4,32,24),std("#ffc23a",0,.7,{emissive:L("#ff9a1a"),emissiveIntensity:.45}));kdS.position.set(XP-2.6,3.8,0);sc.add(kdS);
  const kdY=yazi("1 SN",{boy:.7,renk:"#de8400"});kdY.position.set(XP-2.6,.35,0);sc.add(kdY);const esY=yazi("=",{boy:.9,renk:"#16213a"});esY.position.set(XP-.3,2.0,0);sc.add(esY);
  const gunK=[];for(let i=0;i<5;i++){const fr=new THREE.Mesh(new THREE.BoxGeometry(.75,.75,.1),std("#e3e6ec",0,.6));fr.position.set(XP+1.0+(i%3)*.85,2.45-Math.floor(i/3)*.9,0);sc.add(fr);const f=new THREE.Mesh(new THREE.BoxGeometry(.75,.75,.12),std("#9aa3b5",0,.6));f.position.copy(fr.position);sc.add(f);gunK.push({fr,f})}
  const gAy=new THREE.Mesh(new THREE.SphereGeometry(.4,32,24),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.9}));gAy.position.set(XP+1.85,3.8,0);sc.add(gAy);const gY=dyazi({boy:.7,renk:"#5a6170",gen:9});gY.position.set(XP+1.85,.35,0);sc.add(gY);
  // YIL (x=120): 2 yıllık takvim (24 ay) + 3. yıl
  const XY=120;const ayK=[];for(let i=0;i<36;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.5,.5,.1),std("#e3e6ec",0,.6));m.position.set(XY-3.0+(i%12)*.55,3.2-Math.floor(i/12)*.65,0);sc.add(m);ayK.push(m)}
  const yY=dyazi({boy:.6,renk:"#1580bd",gen:10});yY.position.set(XY+1.0,4.3,0);sc.add(yY);const yAy=new THREE.Mesh(new THREE.SphereGeometry(.45,32,24),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.9}));yAy.position.set(XY-2.2,4.3,0);sc.add(yAy);
  const yYl=["1. YIL","2. YIL","3. YIL"].map((s,i)=>{const y=yazi(s,{boy:.3,renk:"#5a6170"});y.position.set(XY-3.75,3.2-i*.65,0);sc.add(y);return y});
  const P={ana:{t:V3(-.6,2.6,0),d:21,w:PI/2-.3,p:.18,ky:.1},soru:{t:V3(-.6,2.8,0),d:22,w:PI/2-.25,p:.16,ky:.1},tel:{t:V3(.9,1.8,0),d:15,w:PI/2-.25,p:.2,ky:.1},
    kad:{t:V3(XK,1.9,0),d:23,w:PI/2,p:.05,ky:.1},kat:{t:V3(XK,2.2,0),d:22,w:PI/2,p:.08,ky:.1},par:{t:V3(XP,2.1,0),d:18,w:PI/2,p:.05,ky:.1},yil:{t:V3(XY,2.6,0),d:18,w:PI/2,p:.05,ky:.1}};
  const MP={soru:"soru",stc:"ana",kadir:"kad",kat:"kat",parlak:"par",bol:"ana",telefon:"tel",yil:"yil",son:"soru"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const anaV=["soru","stc","bol","telefon","son"].includes(mod);[pg,ay,gs,ayY,wY,tel,kab].forEach(x=>x.visible=anaV);
    const gunes_=mod==="stc";gs.visible=anaV&&gunes_;ay.visible=anaV&&!gunes_&&mod!=="telefon";ayY.visible=anaV&&!gunes_&&mod!=="telefon";ay.rotation.y=t*.05;
    isn.forEach((l,i)=>{l.visible=anaV;l.material.color=L(gunes_?"#de8400":"#9aa3b5");l.material.opacity=gunes_?1:(i%3===1?.55:0);const f=((t*.6+i*.13)%1);l.ilerle(gunes_?1:.15+.85*f)});
    wA.visible=gunes_;wA.material.opacity=sm(.05,.3,u);qY.visible=mod==="soru";qY.material.opacity=sm(.4,.6,u);
    let w="";if(mod==="stc")w=fmt(Math.round(400*eio(sm(.4,.8,u))))+" W";else if(mod==="bol"){const k=eio(sm(.1,.8,u));const v=400*Math.pow(1/400000,k);w=(v>=1?fmt(Math.round(v)):fmt(v,v<.01?3:2))+" W"}else if(mod==="telefon"||mod==="son")w="0,001 W";else if(mod==="soru")w="? W";
    wY.set(w);wY.material.color=L(mod==="stc"?"#de8400":"#1580bd");
    // telefon
    const tv=mod==="telefon";saY.visible=tv;tel.visible=anaV&&(tv||mod==="son");kab.visible=tel.visible;if(tel.visible){const k=tv?eio(sm(.3,.9,u)):1;tel.ekran.ciz(tv?.02+.0*k:.02,tv?"%"+fmt(k*0.1,1):"%0");saY.set(fmt(Math.round(19000*k/100)*100)+" SAAT")}
    // kadir
    const kv=mod==="kadir"||mod==="kat";kG.forEach(x=>x.visible=mod==="kadir");[kGs,kAy,kGY,kAY].forEach(x=>x.visible=mod==="kadir");br.visible=brY.visible=mod==="kadir";
    if(mod==="kadir"){const k1=sm(.25,.45,u),k2=sm(.55,.75,u);kGs.scale.setScalar(Math.max(.01,k1));kGY.material.opacity=k1;kAy.scale.setScalar(Math.max(.01,k2));kAY.material.opacity=k2;br.ilerle(sm(.8,.95,u));brY.material.opacity=sm(.85,1,u)}
    bas14.forEach((b,i)=>{b.m.visible=mod==="kat";});katY.visible=katA.visible=mod==="kat";
    if(mod==="kat"){const k=sm(.35,.95,u)*14;bas14.forEach((b,i)=>{const g=cl(k-i);b.m.scale.y=Math.max(.01,b.h*g);b.m.position.set(b.x,b.h*g/2,0)});const n=Math.floor(k);const v=Math.pow(2.512,k);katY.set(k<.05?"":"≈ "+(v<100?fmt(v,1):fmt(Math.round(v/(v>10000?1000:1))*(v>10000?1000:1)))+" ×");katA.set(k<.05?"":"× 2,512 · "+Math.min(14,n)+" KEZ")}
    // parlak
    const pv=mod==="parlak";[kd,kdS,kdY,esY,gAy,gY].forEach(x=>x.visible=pv);gunK.forEach(g=>{g.fr.visible=g.f.visible=pv});
    if(pv){const k1=sm(.1,.35,u);kd.ibre(k1*2*PI);const k2=eio(sm(.5,.92,u))*4.63;gunK.forEach((g,i)=>{const f=cl(k2-i);g.f.scale.x=Math.max(.01,f);g.f.position.x=g.fr.position.x-.375*(1-f);g.f.material.color=L(f>0?"#5a6170":"#9aa3b5")});gY.set(k2>0?fmt(k2,1)+" GÜN":"");esY.material.opacity=sm(.4,.5,u)}
    // yıl
    const yv=mod==="yil";ayK.forEach(m=>m.visible=yv);[yY,yAy].forEach(x=>x.visible=yv);yYl.forEach(y=>y.visible=yv);
    if(yv){const k=eio(sm(.1,.7,u))*26.4;ayK.forEach((m,i)=>{const f=cl(k-i);m.material.color=L(f>.5?"#1580bd":"#e3e6ec");m.scale.setScalar(f>0&&f<1?1+.15*f:1)});yY.set(fmt(k/12,1)+" YIL")}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- TUTULMA: küçük Ay koca Güneş'i nasıl tam örter? (NASA: Güneş ≈ 400 kat büyük, ≈ 400 kat uzak; NSSDC çaplar 1.392.700 / 3.475 km; Space Place: Ay 3,8 cm/yıl uzaklaşır → ≈ 600 milyon yıl sonra tam tutulma biter) ---------- */
S.tutulma=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(6,8,9);sc.add(dl);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  const gM=()=>new THREE.MeshStandardMaterial({color:L("#ffc23a"),emissive:L("#ff9a1a"),emissiveIntensity:.35,roughness:.8});
  const ayM=()=>new THREE.MeshStandardMaterial({map:ayTex(),roughness:.9});
  // GÖK (x=0): Güneş r=3, önünde (kameraya göre) Ay; gece fonu
  const RS=3;const gece=new THREE.Mesh(new THREE.PlaneGeometry(90,90),bas("#16213a",{transparent:true,opacity:0}));gece.position.z=-9;sc.add(gece);
  const gn=new THREE.Mesh(new THREE.SphereGeometry(RS,64,48),gM());sc.add(gn);
  const ig=new THREE.Group();ig.userData.bb=1;sc.add(ig);for(let i=0;i<24;i++){const a=i/24*2*PI;const m=new THREE.Mesh(new THREE.PlaneGeometry(.16,.8),bas("#f0a020"));m.position.set(Math.cos(a)*(RS+.8),Math.sin(a)*(RS+.8),0);m.rotation.z=a-PI/2;ig.add(m)}
  const kor=new THREE.Group();kor.userData.bb=1;sc.add(kor);for(let i=0;i<40;i++){const a=i/40*2*PI;const h=1.0+((i*7)%5)*.4;const m=new THREE.Mesh(new THREE.PlaneGeometry(.07,h),bas("#f6d58a"));m.position.set(Math.cos(a)*(RS+h/2+.03),Math.sin(a)*(RS+h/2+.03),0);m.rotation.z=a-PI/2;kor.add(m)}
  const ay=new THREE.Mesh(new THREE.SphereGeometry(1,48,32),new THREE.MeshStandardMaterial({color:L("#2a3142"),roughness:.95}));sc.add(ay);
  const qY=yazi("?",{boy:1.6,renk:"#e0452a"});qY.position.set(RS+1.8,RS+.6,0);sc.add(qY);
  const yilY=dyazi({boy:.85,renk:"#ffc23a",gen:16});yilY.position.set(0,-RS-1.7,0);sc.add(yilY);const cmY=yazi("+3,8 CM / YIL",{boy:.6,renk:"#9fc4ff"});cmY.position.set(0,RS+2.2,0);sc.add(cmY);
  const s1=yazi("400 × BÜYÜK",{boy:.75,renk:"#ffc23a"}),s2=yazi("400 × UZAK",{boy:.75,renk:"#9fc4ff"});s1.position.set(0,RS+2.7,0);s2.position.set(0,-RS-1.9,0);sc.add(s1,s2);
  // ÇAP / ORAN (x=40)
  const XC=40,RC=4;const cG=new THREE.Mesh(new THREE.SphereGeometry(RC,64,48),gM());cG.position.set(XC,0,0);sc.add(cG);
  const cA=new THREE.Mesh(new THREE.SphereGeometry(RC/400*2.5,20,14),ayM());cA.position.set(XC+5.3,0,0);sc.add(cA);
  const cH=new THREE.Mesh(new THREE.TorusGeometry(.38,.035,8,40),bas("#e0452a"));cH.position.copy(cA.position);sc.add(cH);
  const cGY=yazi("GÜNEŞ",{boy:.6,renk:"#de8400"}),cAY=yazi("AY",{boy:.6,renk:"#5a6170"});cGY.position.set(XC,RC+.8,0);cGY.userData.gizli=1;cAY.position.set(XC+5.3,.9,0);sc.add(cGY,cAY);
  const cO=olcu(V3(XC-RC,-RC-.7,0),V3(XC+RC,-RC-.7,0),"1.392.700 KM","#de8400",{boy:.55,yer:V3(0,-.55,0),cent:.25});sc.add(cO);
  const cAk=yazi("3.475 KM",{boy:.45,renk:"#5a6170"});cAk.position.set(XC+5.3,-.8,0);sc.add(cAk);
  const dizi=new THREE.Mesh(new THREE.BoxGeometry(1,.07,.07),bas("#2a3142"));sc.add(dizi);const dzY=dyazi({boy:.75,renk:"#16213a",gen:10});dzY.position.set(XC,.75,RC+.2);sc.add(dzY);
  // MESAFE (x=80)
  const XM=80;const mE=dunya(.5);mE.position.set(XM-5.6,0,0);sc.add(mE);const mG=new THREE.Mesh(new THREE.SphereGeometry(1,40,28),gM());mG.position.set(XM+5.6,0,0);sc.add(mG);
  const mY=cizgi([V3(XM-5.1,0,0),V3(XM+4.6,0,0)],"#9aa3b5",1,.15);sc.add(mY);
  const mA=new THREE.Mesh(new THREE.SphereGeometry(.16,20,14),ayM());mA.position.set(XM-5.6,1.3,0);sc.add(mA);const mAl=cizgi([V3(XM-5.57,.5,0),V3(XM-5.6,1.12,0)],"#5a6170",1);sc.add(mAl);
  const mAY=yazi("AY · 384.400 KM",{boy:.42,renk:"#5a6170",sol:true});mAY.position.set(XM-5.3,1.3,0);sc.add(mAY);
  const mO=olcu(V3(XM-5.6,-1.4,0),V3(XM+5.6,-1.4,0),"150 MİLYON KM","#de8400",{boy:.5,yer:V3(0,-.5,0),cent:.2});sc.add(mO);
  const cent=[];for(let i=1;i<=39;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.05,.35,.05),bas("#1580bd"));m.position.set(XM-5.6+11.2*i/39,0,0);sc.add(m);cent.push(m)}
  const mSY=dyazi({boy:.7,renk:"#1580bd",gen:14});mSY.position.set(XM,1.9,0);sc.add(mSY);
  // MİSKET (x=120): Ay = 1,5 cm misket, 1,66 m ötede; Güneş = 6 m top, 650 m ötede
  const XB=120;const zem=new THREE.Mesh(new THREE.BoxGeometry(14,.08,3),std("#d9dbe0",0,.8));zem.position.set(XB,-.04,0);sc.add(zem);
  const kisi=kisiM({giy:"#1580bd"});kisi.position.set(XB-4.5,0,0);kisi.rotation.y=PI/2;sc.add(kisi);
  const st=new THREE.Mesh(new THREE.CylinderGeometry(.015,.015,1.6,8),std("#8a909c",.5,.4));st.position.set(XB-2.84,.8,0);sc.add(st);
  const mis=new THREE.Mesh(new THREE.SphereGeometry(.0075*1.6,20,14),ayM());mis.position.set(XB-2.84,1.61,0);sc.add(mis);
  const misH=new THREE.Mesh(new THREE.TorusGeometry(.09,.008,8,32),bas("#1580bd"));misH.position.copy(mis.position);sc.add(misH);
  const misY=yazi("AY = 1,5 CM MİSKET",{boy:.13,renk:"#1580bd"});misY.position.set(XB-2.84,1.82,0);sc.add(misY);
  const misO=olcu(V3(XB-4.5,1.66,0),V3(XB-2.86,1.66,0),"1,66 M","#5a6170",{boy:.12,yer:V3(0,.12,0),cent:.04});sc.add(misO);
  const top=new THREE.Mesh(new THREE.SphereGeometry(3,48,32),gM());top.position.set(XB+3.2,3,0);sc.add(top);
  const topO=olcu(V3(XB+6.6,0,0),V3(XB+6.6,6,0),"6 M","#de8400",{boy:.5,yer:V3(.7,0,0),cent:.2});sc.add(topO);
  const topY=yazi("GÜNEŞ = 6 M TOP",{boy:.55,renk:"#de8400"});topY.position.set(XB+3.2,6.8,0);sc.add(topY);const uzY=yazi("650 M UZAKTA",{boy:.5,renk:"#16213a"});uzY.position.set(XB+3.2,6.1,0);sc.add(uzY);
  // AÇI (x=160): göz → boncuk / Ay / Güneş aynı koni
  const XA=160,GX=XA-6;const goz=new THREE.Mesh(new THREE.SphereGeometry(.22,24,16),std("#ffffff",0,.5));goz.position.set(GX,0,0);sc.add(goz);const gb=new THREE.Mesh(new THREE.SphereGeometry(.1,16,12),bas("#16213a"));gb.position.set(GX+.16,0,.0);sc.add(gb);
  const T_=.15;const kon=[1,-1].map(s=>{const l=cizgi([V3(GX,0,0),V3(XA+4.5,s*T_*10.5,0)],"#9aa3b5",1,.12);sc.add(l);return l});
  const aB=new THREE.Mesh(new THREE.SphereGeometry(T_*.8,20,14),std("#e0452a",0,.5));aB.position.set(GX+.8,0,0);sc.add(aB);
  const aA=new THREE.Mesh(new THREE.SphereGeometry(T_*2.4,24,16),ayM());aA.position.set(GX+2.4,0,0);sc.add(aA);
  const aG=new THREE.Mesh(new THREE.SphereGeometry(T_*10,48,32),gM());aG.position.set(GX+10,0,0);sc.add(aG);
  const aBY=yazi("BONCUK",{boy:.38,renk:"#e0452a"}),aAY=yazi("AY",{boy:.45,renk:"#5a6170"}),aGY=yazi("GÜNEŞ",{boy:.6,renk:"#de8400"});aBY.position.set(GX+.8,-.75,0);aAY.position.set(GX+2.4,-.95,0);aGY.position.set(GX+10,-2.2,0);sc.add(aBY,aAY,aGY);
  const arc=[];for(let i=0;i<=20;i++){const a=lerp(-.15,.15,i/20);arc.push(V3(GX+Math.cos(a)*1.4,Math.sin(a)*1.4,0))}const ark=cizgi(arc,"#e0452a",1);sc.add(ark);
  const arY=yazi("0,5°",{boy:.6,renk:"#e0452a"});arY.position.set(GX+1.3,1.15,0);sc.add(arY);
  const P={gok:{t:V3(0,0,0),d:28,w:PI/2,p:0,ky:.1},soru:{t:V3(0,0,0),d:31,w:PI/2,p:0,ky:.1},cap:{t:V3(XC+.9,-.6,0),d:29,w:PI/2,p:.05,ky:.16},mes:{t:V3(XM,.2,0),d:28,w:PI/2,p:.05,ky:.1},
    mis1:{t:V3(XB-3.6,1.6,0),d:3.4,w:PI/2-.15,p:.08,ky:.05},mis2:{t:V3(XB+1.1,3.0,0),d:28,w:PI/2,p:.06,ky:.1},aci:{t:V3(XA-.6,.2,0),d:27,w:PI/2,p:.04,ky:.1}};
  const MP={soru:"soru",cap:"cap",oran:"cap",mesafe:"mes",misket:"mis",aci:"aci",tam:"gok",gelecek:"gok",son:"gok"};
  const tq=cam(46);const poz=(m,u)=>{let A=P[MP[m]||"gok"];if(MP[m]==="mis"){const k=eio(sm(.3,.75,u||0)),a=P.mis1,b=P.mis2;A={t:a.t.clone().lerp(b.t,k),d:lerp(a.d,b.d,k),w:lerp(a.w,b.w,k),p:lerp(a.p,b.p,k),ky:lerp(a.ky,b.ky,k)}}
    orb(tq,A.t,A.d,A.w,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const gok=["soru","tam","gelecek","son"].includes(mod);[gn,ig,kor,ay,gece].forEach(x=>x.visible=gok);
    // Ay konumu: x (Güneş düzleminde, Güneş yarıçapı birimi), görünür oran f
    let ox=0,f=1.03,ge=0,kk=0;
    if(mod==="soru"){ox=lerp(-3.4,-1.15,eio(sm(.05,.75,u)));}
    else if(mod==="tam"){ox=lerp(-2.2,0,eio(sm(.0,.4,u)));const cov=sm(.3,.42,u);ge=.93*sm(.32,.5,u);kk=cov}
    else if(mod==="gelecek"){const k=eio(sm(.2,.8,u));f=lerp(1.03,.86,k);ge=lerp(.93,.45,k);kk=1-sm(.15,.4,u)}
    else if(mod==="son"){ge=.93;kk=1}
    gece.material.opacity=ge;ig.visible=gok&&kk<.5;kor.visible=gok&&kk>0;kor.scale.setScalar(Math.max(.01,kk));
    qY.visible=mod==="soru";qY.material.opacity=sm(.5,.7,u);
    yilY.visible=cmY.visible=false;if(mod==="gelecek"){const k=eio(sm(.2,.8,u));yilY.set(fmt(Math.round(600*k))+" MİLYON YIL");cmY.material.opacity=sm(.05,.2,u)}
    s1.visible=s2.visible=mod==="son";s1.material.opacity=sm(.1,.3,u);s2.material.opacity=sm(.35,.55,u);
    // çap / oran
    const cv=mod==="cap"||mod==="oran";[cG,cA,cH,cAY,cO,cAk].forEach(x=>x.visible=cv);cGY.visible=false;dizi.visible=dzY.visible=mod==="oran";
    if(mod==="cap"){cO.ilerle(sm(.05,.5,u));cAY.material.opacity=cAk.material.opacity=sm(.5,.7,u);cA.visible=cH.visible=u>.45;cH.scale.setScalar(1+.15*Math.sin(t*5))}
    if(mod==="oran"){cO.ilerle(1);const k=eio(sm(.1,.8,u));const Lx=2*RC*k;dizi.scale.x=Math.max(.01,Lx);dizi.position.set(XC-RC+Lx/2,0,RC+.1);dzY.set(fmt(Math.round(400*k))+" AY")}
    // mesafe
    const mv=mod==="mesafe";[mE,mG,mY,mA,mAl,mAY,mO,mSY].forEach(x=>x.visible=mv);cent.forEach(m=>m.visible=false);
    if(mv){mE.ayar(t,{rot:1});mO.ilerle(sm(.05,.4,u));mAY.material.opacity=sm(.0,.2,u);const k=eio(sm(.4,.92,u));const n=Math.round(389*k);cent.forEach((m,i)=>m.visible=(i+1)*10<=n+5);mSY.set(k>0?"≈ "+fmt(n)+" × AY YOLU":"")}
    // misket
    const bv=mod==="misket";[zem,kisi,st,mis,misH,misY,misO,top,topO,topY,uzY].forEach(x=>x.visible=bv);
    if(bv){misO.ilerle(sm(.05,.3,u));const k=sm(.45,.7,u);top.scale.setScalar(Math.max(.01,eob(k)));topO.ilerle(sm(.6,.85,u));topY.material.opacity=sm(.6,.75,u);uzY.material.opacity=sm(.75,.9,u)}
    // açı
    const av=mod==="aci";[goz,gb,aB,aA,aG,aBY,aAY,aGY,ark,arY,...kon].forEach(x=>x.visible=av);
    if(av){kon.forEach(l=>l.ilerle(eio(sm(.0,.3,u))));const a1=sm(.3,.45,u),a2=sm(.15,.3,u),a3=sm(.05,.2,u);aB.scale.setScalar(Math.max(.01,a1));aBY.material.opacity=a1;aA.scale.setScalar(Math.max(.01,a2));aAY.material.opacity=a2;aG.scale.setScalar(Math.max(.01,a3));aGY.material.opacity=a3;ark.ilerle(sm(.5,.65,u));arY.material.opacity=sm(.55,.7,u)}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k);
    if(gok){c.updateMatrixWorld();const cp=c.position.clone();const D=cp.length();const dm=D*.25;const fw=cp.clone().multiplyScalar(-1).normalize();const rg=V3(1,0,0).applyQuaternion(c.quaternion);
      ay.position.copy(cp).addScaledVector(fw,dm).addScaledVector(rg,ox*RS*dm/D);ay.scale.setScalar(RS*(dm/D)*f)}}}};

/* ---------- GÜNEŞ SAATİ: Güneş insanlığın bir yıllık enerjisini kaç dakikada gönderir? (NASA GSFC: 1.361 W/m²; r 6.371 km → πr² ≈ 1,275 × 10¹⁴ m² → ≈ 1,735 × 10¹⁷ W; Energy Institute 2026: 2025'te ≈ 600 EJ → ≈ 3.457 sn ≈ 58 dk; NASA Earth Observatory: %29 yansır, %23 atmosfer, %48 yüzey → ≈ 2 sa) ---------- */
S.gunessaat=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.4);dl.position.set(4,9,9);sc.add(dl);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  const gM=()=>new THREE.MeshStandardMaterial({color:L("#ffc23a"),emissive:L("#ff9a1a"),emissiveIntensity:.35,roughness:.8});
  // ANA (x=0): Güneş üstte, Dünya altta, paralel ışınlar
  const SY=4.2,RG=1.2,EY=-1.7,RE=1.6;const gn=new THREE.Mesh(new THREE.SphereGeometry(RG,48,32),gM());gn.position.y=SY;sc.add(gn);
  const ig=new THREE.Group();ig.userData.bb=1;ig.position.y=SY;sc.add(ig);for(let i=0;i<16;i++){const a=i/16*2*PI;const m=new THREE.Mesh(new THREE.PlaneGeometry(.11,.45),bas("#f0a020"));m.position.set(Math.cos(a)*(RG+.45),Math.sin(a)*(RG+.45),0);m.rotation.z=a-PI/2;ig.add(m)}
  const e=dunya(RE);e.position.y=EY;sc.add(e);
  const atm=new THREE.Group();atm.userData.bb=1;atm.position.y=EY;sc.add(atm);const atmR=new THREE.Mesh(new THREE.RingGeometry(RE+.32,RE+.4,96),bas("#7fb6e0",{transparent:true,opacity:.9,side:THREE.DoubleSide}));atm.add(atmR);
  const NR=10,XS=Array.from({length:NR},(_,i)=>lerp(-1.35,1.35,i/(NR-1)));const yS=SY-RG-.15,yA=x=>EY+Math.sqrt((RE+.36)**2-x*x),yE=x=>EY+Math.sqrt(RE*RE-x*x);
  const isn=XS.map(x=>{const l=cizgi([V3(x,yS,0),V3(x,yE(x),0)],"#f0a020",.5,.12);sc.add(l);return l});
  const TIP=["y","y","s","a","s","s","a","y","s","s"];// y=yansır(3) a=atmosfer(2) s=yüzey(5)
  const fot=[];XS.forEach((x,i)=>{for(let j=0;j<3;j++){const m=new THREE.Mesh(new THREE.SphereGeometry(.09,12,8),bas("#de8400"));m.position.z=.25;sc.add(m);fot.push({m,x,i,j})}});
  const kes=new THREE.Mesh(new THREE.CircleGeometry(RE,64),bas("#de8400",{transparent:true,opacity:.0,side:THREE.DoubleSide}));kes.rotation.x=-PI/2;kes.position.y=EY+RE+.55;sc.add(kes);
  const kesC=cizgi(Array.from({length:97},(_,i)=>{const a=i/96*2*PI;return V3(Math.cos(a)*RE,EY+RE+.55,Math.sin(a)*RE)}),"#e0452a",1);sc.add(kesC);
  const pY=yazi("π r²",{boy:.6,renk:"#e0452a"});pY.position.set(RE+1.1,EY+RE+.6,0);sc.add(pY);const kmY=dyazi({boy:.55,renk:"#e0452a",gen:16});kmY.position.set(0,EY-RE-.8,0);sc.add(kmY);
  const rO=olcu(V3(0,EY,RE+.05),V3(RE,EY,RE+.05),"6.371 KM","#16213a",{boy:.36,yer:V3(0,-.35,0),cent:.12});sc.add(rO);
  const qY=yazi("? DK",{boy:1.0,renk:"#e0452a"});qY.position.set(2.6,SY,0);sc.add(qY);
  const y29=yazi("%29 UZAYA",{boy:.42,renk:"#1580bd"}),y23=yazi("%23 HAVA",{boy:.42,renk:"#5a6170"}),y48=yazi("%48 YÜZEY",{boy:.42,renk:"#de8400"});y29.position.set(-2.7,1.9,0);y23.position.set(2.75,1.2,0);y48.position.set(0,EY-RE-.7,0);sc.add(y29,y23,y48);
  const saY=dyazi({boy:.75,renk:"#16213a",gen:10});saY.position.set(2.6,SY,0);sc.add(saY);
  // IŞIK (x=40): 1 m² + 14 ampul
  const XI=40;const kare=new THREE.Mesh(new THREE.BoxGeometry(2.4,2.4,.06),std("#1580bd",0,.6,{transparent:true,opacity:.35}));kare.position.set(XI,.0,0);sc.add(kare);
  const kareC=cizgi([V3(XI-1.2,-1.2,.05),V3(XI+1.2,-1.2,.05),V3(XI+1.2,1.2,.05),V3(XI-1.2,1.2,.05),V3(XI-1.2,-1.2,.05)],"#1580bd",1);sc.add(kareC);
  const kY=yazi("1 M² · UZAYDA",{boy:.42,renk:"#1580bd"});kY.position.set(XI,-1.65,0);sc.add(kY);
  const amp=[];for(let i=0;i<14;i++){const a=ampul();a.scale.setScalar(.8);a.position.set(XI-2.4+(i%7)*.8,2.0+Math.floor(i/7)*.85,0);sc.add(a);amp.push(a)}
  const iY=dyazi({boy:.8,renk:"#de8400",gen:10});iY.position.set(XI,4.6,0);sc.add(iY);const iA=yazi("100 W AMPUL × 13,6",{boy:.38,renk:"#5a6170"});iA.position.set(XI,3.95,0);sc.add(iA);
  const iIs=[-.8,0,.8].map(x=>{const l=cizgi([V3(XI+x-1.6,4.0,-.6),V3(XI+x,.4,.05)],"#f0a020",1,.12);sc.add(l);return l});
  // GÜÇ (x=80): 10×10 su ısıtıcısı
  const XG=80;const cay=[];for(let i=0;i<50;i++){const k=caydanlik();k.scale.setScalar(.42);k.position.set(XG-2.7+(i%10)*.6,-.6+Math.floor(i/10)*.62,0);sc.add(k);cay.push(k)}
  const gY=dyazi({boy:.8,renk:"#de8400",gen:16});gY.position.set(XG,4.4,0);sc.add(gY);const gA=yazi("≈ 87 TRİLYON SU ISITICISI",{boy:.4,renk:"#5a6170"});gA.position.set(XG,3.6,0);sc.add(gA);
  // İNSANLIK (x=120): 2025 → 600 EJ
  const XN=120;const nE=dunya(1.1);nE.position.set(XN-1.8,.6,0);sc.add(nE);const nB=new THREE.Mesh(new THREE.BoxGeometry(1.2,1,1.2),std("#e0452a",0,.5));sc.add(nB);
  const nY=dyazi({boy:.75,renk:"#e0452a",gen:10});sc.add(nY);const nA=yazi("2025 · İNSANLIK",{boy:.4,renk:"#5a6170"});nA.position.set(XN-1.8,-1.1,0);sc.add(nA);
  // SAAT (x=160): kadran + 60 video karesi
  const XH=160;const kd=kadranM("#e0452a");kd.scale.setScalar(1.35);kd.position.set(XH,2.0,0);sc.add(kd);const kdG=new THREE.Mesh(new THREE.SphereGeometry(.35,24,16),gM());kdG.position.set(XH+1.75,3.2,0);sc.add(kdG);
  const kdY=dyazi({boy:.75,renk:"#e0452a",gen:12});kdY.position.set(XH,.4,0);sc.add(kdY);
  const vid=[];for(let i=0;i<60;i++){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(.36,.5,.04),std("#e3e6ec",0,.6));g.add(b);const tr=new THREE.Mesh(new THREE.CircleGeometry(.1,3),bas("#9aa3b5"));tr.position.z=.03;g.add(tr);g.position.set(XH-2.7+(i%12)*.49,-.1-Math.floor(i/12)*.58,0);sc.add(g);vid.push({g,b,tr})}
  const vY=dyazi({boy:.55,renk:"#de8400",gen:14});vY.position.set(XH,-3.6,0);sc.add(vY);
  const P={ana:{t:V3(0,1.0,0),d:30,w:PI/2,p:.08,ky:.1},soru:{t:V3(0,1.0,0),d:31,w:PI/2,p:.08,ky:.1},kes:{t:V3(0,1.3,0),d:24,w:PI/2-.15,p:.26,ky:.1},
    isik:{t:V3(XI,.8,0),d:17,w:PI/2,p:.05,ky:.1},guc:{t:V3(XG,.7,0),d:18,w:PI/2,p:.05,ky:.1},ins:{t:V3(XN,1.0,0),d:16,w:PI/2,p:.05,ky:.1},saat:{t:V3(XH,.4,0),d:21,w:PI/2,p:.04,ky:.1}};
  const MP={soru:"soru",isik:"isik",kesit:"kes",guc:"guc",insanlik:"ins",hesap:"saat",dakika:"saat",yuzey:"ana",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const av=["soru","kesit","yuzey","son"].includes(mod);[gn,ig,e,atm,...isn].forEach(x=>x.visible=av);e.ayar(t,{rot:1.2});
    atm.visible=av&&mod==="yuzey";const yz=mod==="yuzey";
    fot.forEach(F=>{const{m,x,i,j}=F;m.visible=av;if(!av)return;const ph=((t*.45+i*.137+j/3)%1);let y,col="#de8400";
      if(yz){const tp=TIP[i];if(tp==="y"){const ya=yA(x);if(ph<.55)y=lerp(yS,ya,ph/.55);else y=lerp(ya,yS,(ph-.55)/.45);col=ph<.55?"#de8400":"#1580bd"}
        else if(tp==="a"){const ya=yA(x);y=lerp(yS,ya,Math.min(1,ph/.55));col=ph<.55?"#de8400":"#9aa3b5";m.visible=ph<.8}
        else{y=lerp(yS,yE(x),ph);}}
      else y=lerp(yS,yE(x),ph);m.position.set(x,y,.25);m.material.color=L(col)});
    isn.forEach((l,i)=>{l.material.opacity=yz?.35:.5});
    qY.visible=mod==="soru";qY.material.opacity=sm(.4,.6,u);
    const kv=mod==="kesit";kes.visible=kesC.visible=pY.visible=rO.visible=kv;kmY.visible=false;
    if(kv){rO.ilerle(sm(.05,.3,u));const k=eio(sm(.3,.75,u));kes.material.opacity=.45*k;kesC.ilerle(k);pY.material.opacity=sm(.35,.5,u);kmY.set(k>0?fmt(Math.round(127.5*k*10)/10,1)+" MİLYON KM²":"")}
    [y29,y23,y48].forEach((y,i)=>{y.visible=yz;y.material.opacity=sm(.15+i*.18,.3+i*.18,u)});
    saY.visible=mod==="yuzey"||mod==="son";saY.set(mod==="son"?"≈ 1 SAAT":(u>.7?"≈ 2 SA":""));saY.material.color=L(mod==="son"?"#e0452a":"#16213a");
    // ışık
    const iv=mod==="isik";[kare,kareC,...iIs].forEach(x=>x.visible=iv);[kY,iY,iA].forEach(x=>x.visible=false);amp.forEach(a=>a.visible=iv);
    if(iv){iIs.forEach(l=>l.ilerle(eio(sm(.0,.25,u))));const k=eio(sm(.25,.85,u));const n=13.61*k;amp.forEach((a,i)=>{const f=cl(n-i);a.cam.color=L(f>.5?"#ffd45a":"#c9ccd4");a.scale.setScalar(.8*(f>0&&f<1?1+.15*f:1))});iY.set(fmt(Math.round(1361*k))+" W");iA.material.opacity=sm(.6,.8,u)}
    // güç
    const gv=mod==="guc";cay.forEach(k=>k.visible=gv);gY.visible=gA.visible=false;
    if(gv){const k=sm(.1,.75,u)*50;cay.forEach((c_,i)=>{const f=eob(cl(k-i));c_.scale.setScalar(Math.max(.01,.42*f))});gY.set("≈ 1,7 × 10¹⁷ W");gY.material.opacity=sm(0,.15,u);gA.material.opacity=sm(.55,.75,u)}
    // insanlık
    const nv=mod==="insanlik";[nE,nB].forEach(x=>x.visible=nv);nY.visible=nA.visible=false;
    if(nv){nE.ayar(t,{rot:2});const k=eio(sm(.15,.8,u));const h=Math.max(.01,3.0*k);nB.scale.y=h;nB.position.set(XN+1.6,h/2-.6,0);nY.position.set(XN+1.6,h-.6+.6,0);nY.set(fmt(Math.round(600*k))+" EJ");nA.material.opacity=sm(.0,.2,u)}
    // saat
    const hv=mod==="hesap"||mod==="dakika";[kd,kdG].forEach(x=>x.visible=hv);kdY.visible=false;vid.forEach(v=>v.g.visible=mod==="dakika");vY.visible=false;
    if(mod==="hesap"){const k=eio(sm(.15,.85,u));const sn=Math.round(3457*k);kd.ibre(sn/3600*2*PI);kdY.set(fmt(sn)+" SN")}
    if(mod==="dakika"){kd.ibre(3457/3600*2*PI);kdY.set("≈ 58 DK");const k=sm(.35,.9,u)*60;vid.forEach((v,i)=>{const on=k>i;v.b.material.color=L(on?"#1580bd":"#e3e6ec");v.tr.material.color=L(on?"#ffffff":"#9aa3b5")});vY.set(k>0?fmt(Math.min(60,Math.ceil(k)))+" × BU VİDEO":"")}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- LEKE: Jüpiter'in Büyük Kırmızı Leke'sine kaç Dünya sığar? (NASA/Hubble 2014: 1800'lerin sonu 25.500 mil ≈ 41.000 km, 1979 Voyager 14.500 mil ≈ 23.300 km, 2014 10.250 mil ≈ 16.500 km, 2012'den beri yılda ≈ 580 mil ≈ 930 km; NSSDC: Dünya çapı 12.756 km) ---------- */
S.leke=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(6,8,9);sc.add(dl);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  const KM=4000,RE=12756/2/KM,DE=2*RE;
  const elips=(n=96)=>Array.from({length:n+1},(_,i)=>{const a=i/n*2*PI;return V3(Math.cos(a)*.5,Math.sin(a)*.5,0)});
  // ANA (x=0): Jüpiter + işaretli leke
  const RJ=3.2;const J=jupiter(RJ);sc.add(J);
  const n0=V3(.32,-.36,1).normalize();const lk=new THREE.Group();lk.position.copy(n0).multiplyScalar(RJ*1.004);lk.lookAt(n0.clone().multiplyScalar(10));sc.add(lk);
  const lkW=16500/139820*2*RJ*1.15;const lkD=new THREE.Mesh(new THREE.CircleGeometry(.5,48),bas("#c8502a"));lkD.scale.set(lkW,lkW*.6,1);lk.add(lkD);
  const lkH=cizgi(elips(),"#e0452a",1);lkH.position.z=.02;lk.add(lkH);
  const qY=yazi("?",{boy:1.3,renk:"#e0452a"});qY.position.copy(lk.position).add(V3(1.5,.9,.5));sc.add(qY);
  const jY=new THREE.Group();
  const sY=dyazi({boy:.75,renk:"#e0452a",gen:18});sY.position.set(0,-RJ-1.1,0);sc.add(sY);
  // ÇAP (x=40): Dünya + 28 İstanbul–Ankara parçası
  const XC=40;const cE=dunya(RE);cE.position.set(XC,0,0);sc.add(cE);
  const cO=olcu(V3(XC-RE,RE+.45,0),V3(XC+RE,RE+.45,0),"12.756 KM","#1580bd",{boy:.42,yer:V3(0,.38,0),cent:.12});sc.add(cO);
  const par=[];for(let i=0;i<28;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(450/KM*.86,.16,.12),std(i%2?"#de8400":"#e0452a",0,.6));m.position.set(XC-RE+(i+.5)*450/KM,-RE-.45,0);sc.add(m);par.push(m)}
  const pY=dyazi({boy:.48,renk:"#de8400",gen:22});
  // LEKE (x=80): bulut bantları + leke elipsi + Dünyalar
  const XL=80;const bt=(()=>{const cv=document.createElement("canvas");cv.width=64;cv.height=512;const x=cv.getContext("2d");const R=["#efe2cc","#e6cfae","#f3e8d6","#dcbf98","#eedcc0","#e2c7a2","#f1e4d0","#d8b88f"];
    for(let i=0;i<32;i++){x.fillStyle=R[i%R.length];x.fillRect(0,i*16,64,16)}const t=new THREE.CanvasTexture(cv);t.encoding=THREE.sRGBEncoding;return t})();
  const fon=new THREE.Mesh(new THREE.PlaneGeometry(18,30),new THREE.MeshBasicMaterial({map:bt}));fon.position.set(XL,0,-.6);sc.add(fon);
  const eD=new THREE.Mesh(new THREE.CircleGeometry(.5,72),bas("#c8502a"));eD.position.set(XL,0,-.3);sc.add(eD);
  const eH=cizgi(elips(),"#16213a",1);eH.position.set(XL,0,-.28);sc.add(eH);const eG=cizgi(elips(),"#e0452a",1,.12);eG.position.set(XL,0,-.27);sc.add(eG);
  const dz=[0,1,2].map(()=>{const e=dunya(RE*.97);sc.add(e);return e});
  const yY=dyazi({boy:.75,renk:"#16213a",gen:12});sc.add(yY);const kY=dyazi({boy:.6,renk:"#e0452a",gen:14});sc.add(kY);
  const nY=dyazi({boy:.75,renk:"#1580bd",gen:12});sc.add(nY);
  const ust=cizgi([V3(-.5,0,0),V3(.5,0,0)],"#e0452a",1);sc.add(ust);
  const neden=yazi("NEDEN? ARAŞTIRILIYOR",{boy:.45,renk:"#e0452a"});sc.add(neden);
  // küçülme (yakın): 2 × İstanbul–Ankara
  const kucP=[0,1].map(i=>{const m=new THREE.Mesh(new THREE.BoxGeometry(450/KM*.9,.035,.04),std(i?"#de8400":"#e0452a",0,.6));sc.add(m);return m});
  const kucY=yazi("−930 KM / YIL",{boy:.13,renk:"#e0452a"});sc.add(kucY);const kucA=yazi("≈ 2 × İSTANBUL–ANKARA",{boy:.09,renk:"#5a6170"});sc.add(kucA);
  const W=km=>km/KM,H=w=>Math.max(w*.5,DE*1.13);
  const P={soru:{t:V3(0,0,0),d:19,w:PI/2,p:.04,ky:.1},cap:{t:V3(XC,0,0),d:17.5,w:PI/2,p:.04,ky:.1},genis:{t:V3(XL,0,0),d:27,w:PI/2,p:.03,ky:.1},
    dar:{t:V3(XL,0,0),d:17,w:PI/2,p:.03,ky:.1},yakin:{t:V3(XL+W(16500)/2,0,0),d:3.2,w:PI/2,p:.03,ky:.09}};
  const MP={soru:"soru",cap:"cap",eski:"genis",hesap:"genis",voyager:"genis",yeni:"dar",hiz:"dar",hala:"dar",son:"soru"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"soru"];orb(tq,A.t,A.d,A.w+(u||0)*.03,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const av=mod==="soru"||mod==="son";[J,lk,jY].forEach(x=>x.visible=av);J.ayar(1.2+t*.02,0);qY.visible=mod==="soru";qY.material.opacity=sm(.4,.6,u);
    lkH.scale.set(lkW*1.25*(1+.06*Math.sin(t*4)),lkW*.6*1.25*(1+.06*Math.sin(t*4)),1);
    sY.visible=false;sY.set("1800: 3 · 2014: 1,3 DÜNYA");sY.material.opacity=sm(.1,.3,u);
    // çap
    const cv=mod==="cap";[cE,cO,pY].forEach(x=>x.visible=cv);par.forEach(m=>m.visible=cv);
    if(cv){cE.ayar(t,{rot:1});cO.ilerle(sm(.05,.35,u));const k=sm(.45,.9,u)*28;par.forEach((m,i)=>{const f=eob(cl(k-i));m.scale.set(Math.max(.01,f),Math.max(.01,f),1)});pY.set(k>.1?"≈ "+Math.min(28,Math.ceil(k))+" × İSTANBUL–ANKARA":"")}
    // leke
    const lv=["eski","hesap","voyager","yeni","hiz","hala"].includes(mod);[fon,eD,eH].forEach(x=>x.visible=lv);[yY,kY,nY,ust,neden].forEach(x=>x.visible=false);eG.visible=mod==="hiz";dz.forEach(e=>e.visible=false);kucP.forEach(m=>m.visible=false);kucY.visible=kucA.visible=false;
    if(lv){let km=16500,yil="2014",n=[0,0,0],x=[0,0,0];
      if(mod==="eski"){km=41000*eio(sm(.1,.7,u));yil="1800'LER"}
      else if(mod==="hesap"){km=41000;yil="1800'LER";const k=sm(.25,.85,u)*3;n=[0,1,2].map(i=>eob(cl(k-i)));x=[-DE,0,DE]}
      else if(mod==="voyager"){const k=eio(sm(.1,.6,u));km=lerp(41000,23334,k);yil="1979";n=[1,1,1-sm(0,.3,u)];x=[lerp(-DE,-DE/2,k),lerp(0,DE/2,k),DE]}
      else if(mod==="yeni"){const k=eio(sm(.1,.6,u));km=lerp(23334,16500,k);yil="2014";n=[1,1-sm(0,.3,u),0];x=[lerp(-DE/2,0,k),DE/2,0]}
      else if(mod==="hiz"){km=lerp(16500+2*933,16500,eio(sm(.15,.75,u)));yil="2014";n=[1,0,0];const gw=W(16500+2*933);eG.scale.set(gw,H(gw),1)}
      else{km=16500*(1-.02*u);yil="2014";n=[1,0,0]}
      const w=Math.max(.01,W(km)),h=H(w);eD.scale.set(w,h,1);eH.scale.set(w,h,1);
      dz.forEach((e,i)=>{e.visible=n[i]>.01;e.scale.setScalar(Math.max(.01,n[i]));e.position.set(XL+x[i],0,.4);e.ayar(t,{rot:1+i})});
      ust.scale.set(w,1,1);ust.position.set(XL,h/2+.45,0);kY.position.set(XL,h/2+1.05,0);kY.set(km>50?fmt(Math.round(km/100)*100)+" KM":"");
      yY.position.set(XL,h/2+2.1,0);yY.set(yil);nY.position.set(XL,-h/2-1.0,0);
      const nn=mod==="hesap"?Math.min(3,Math.ceil(sm(.25,.85,u)*3)):km/12756;nY.set(mod==="eski"?"":(mod==="hesap"?(nn>0?nn+" DÜNYA":""):"≈ "+fmt(nn,1)+" DÜNYA"));
      neden.position.set(XL,-h/2-1.9,0);neden.material.opacity=sm(.3,.5,u);
      if(false){const xe=XL+w/2;kucP.forEach((m,i)=>{m.visible=true;m.position.set(xe+(i+.5)*450/KM*.98,-.55,.5);m.scale.x=Math.max(.01,sm(.45+i*.12,.6+i*.12,u))});
        kucY.visible=kucA.visible=true;kucY.position.set(xe+.2,-.8,.5);kucA.position.set(xe+.2,-.98,.5);kucY.material.opacity=sm(.5,.65,u);kucA.material.opacity=sm(.7,.85,u);
        nY.visible=false;yY.visible=false}}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>45?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- YAYIN: 1 saat video izlemek kaç Wh? (IEA 2020, G. Kamiya: 2019'da 1 saat Netflix ≈ 0,077 kWh; cihaz %72, iletim ağı %23, veri merkezi %5; 50 inç TV telefonun 100 katı) ---------- */
S.yayin=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  // ANA (x=0): veri merkezi → anten → TV
  const rack=new THREE.Group();rack.position.set(-2.7,0,0);sc.add(rack);const rb=new THREE.Mesh(new THREE.BoxGeometry(1.2,2.6,1),std("#3a4152",.3,.5));rb.position.y=1.3;rack.add(rb);
  const led=[];for(let i=0;i<7;i++){const s=new THREE.Mesh(new THREE.BoxGeometry(1.0,.22,.04),std("#5a6170",.3,.5));s.position.set(0,.35+i*.33,.52);rack.add(s);const l=new THREE.Mesh(new THREE.SphereGeometry(.045,10,8),bas("#19c46c"));l.position.set(.38,.35+i*.33,.56);rack.add(l);led.push(l)}
  const ant=new THREE.Group();ant.position.set(0,0,0);sc.add(ant);const mast=new THREE.Mesh(new THREE.CylinderGeometry(.06,.1,3.2,10),std("#8a909c",.6,.4));mast.position.y=1.6;ant.add(mast);
  [.9,1.6,2.3].forEach(y=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.7,.05,.05),std("#8a909c",.6,.4));m.position.y=y;ant.add(m)});const tep=new THREE.Mesh(new THREE.SphereGeometry(.14,16,12),bas("#e0452a"));tep.position.y=3.25;ant.add(tep);
  const dal=[1,2,3].map(i=>{const m=new THREE.Mesh(new THREE.TorusGeometry(.3*i,.025,6,40,PI*.6),bas("#1580bd",{transparent:true,opacity:.8}));m.position.y=3.25;m.rotation.z=PI*.2;ant.add(m);return m});
  const tv=new THREE.Group();tv.position.set(2.7,0,0);sc.add(tv);const tvG=new THREE.Mesh(new THREE.BoxGeometry(2.2,1.32,.1),std("#1b2233",.3,.4));tvG.position.y=1.55;tv.add(tvG);
  const tvT=(()=>{const cv=document.createElement("canvas");cv.width=256;cv.height=150;const x=cv.getContext("2d");const g=x.createLinearGradient(0,0,0,150);g.addColorStop(0,"#1580bd");g.addColorStop(1,"#0b2a4a");x.fillStyle=g;x.fillRect(0,0,256,150);
    x.fillStyle="#ffffff";x.beginPath();x.moveTo(108,45);x.lineTo(108,105);x.lineTo(158,75);x.closePath();x.fill();x.fillStyle="#e0452a";x.fillRect(16,130,150,6);x.fillStyle="#9aa3b5";x.fillRect(166,130,74,6);const t=new THREE.CanvasTexture(cv);t.encoding=THREE.sRGBEncoding;return t})();
  const tvE=new THREE.Mesh(new THREE.PlaneGeometry(2.06,1.2),new THREE.MeshBasicMaterial({map:tvT}));tvE.position.set(0,1.55,.056);tv.add(tvE);
  const ay1=new THREE.Mesh(new THREE.BoxGeometry(.1,.9,.1),std("#5a6170",.4,.5));ay1.position.y=.45;tv.add(ay1);const ay2=new THREE.Mesh(new THREE.BoxGeometry(.9,.06,.5),std("#5a6170",.4,.5));ay2.position.y=.03;tv.add(ay2);
  const yol=[V3(-2.1,2.4,0),V3(0,3.25,0),V3(1.6,2.2,0)];const kab=cizgi([V3(-2.1,2.4,0),V3(0,3.25,0)],"#9aa3b5",1,.1),kab2=cizgi([V3(0,3.25,0),V3(1.6,2.2,0)],"#9aa3b5",1,.1);sc.add(kab,kab2);
  const pak=[];for(let i=0;i<8;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.14,.14,.14),bas("#de8400"));sc.add(m);pak.push(m)}
  const etk=[["VERİ MERKEZİ",-2.7],["İNTERNET AĞI",0],["EKRAN",2.7]].map(([s,x])=>{const y=yazi(s,{boy:.36,renk:"#16213a"});y.position.set(x,-.45,.6);sc.add(y);return y});
  const qY=dyazi({boy:.9,renk:"#e0452a",gen:8});qY.position.set(0,4.4,0);sc.add(qY);
  // pay şeridi
  const PAY=[[.05,"#1580bd","%5 · 3,9 Wh"],[.23,"#de8400","%23 · 17,7 Wh"],[.72,"#e0452a","%72 · 55,4 Wh"]];const SW=6.6,SX=-3.3,SY=5.3;
  const cer=new THREE.Mesh(new THREE.BoxGeometry(SW+.08,.58,.08),std("#e3e6ec",0,.6));cer.position.set(0,SY,-.06);sc.add(cer);
  let acc=0;const seg=PAY.map(([f,h,s],i)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1,.5,.12),std(h,0,.5));const x0=SX+acc*SW;acc+=f;sc.add(m);const y=yazi(s,{boy:.36,renk:h});y.position.set(i===0?SX+.2:x0+f*SW/2,SY+(i===0?.62:-.62),.1);if(i===0)y.center.set(0,.5);sc.add(y);return{m,f,x0,y}});
  const pE=[["%5",-2.7,3.1,"#1580bd"],["%23",-1.0,3.3,"#de8400"],["%72",2.7,2.65,"#e0452a"]].map(([t_,x,y,h])=>{const z=yazi(t_,{boy:.75,renk:h});z.position.set(x,y,.4);sc.add(z);return z});
  const tvY=yazi("TV ≈ 100 × TELEFON",{boy:.4,renk:"#e0452a"});tvY.position.set(2.7,2.75,.3);sc.add(tvY);
  // TOPLAM (x=40): Wh sütunu + 4 telefon
  const XT=40;const sut=new THREE.Mesh(new THREE.BoxGeometry(1.2,1,1.2),std("#de8400",0,.5));sc.add(sut);const sutY=dyazi({boy:.8,renk:"#de8400",gen:10});sc.add(sutY);
  const sutA=yazi("1 SAAT VİDEO · 2019",{boy:.36,renk:"#5a6170"});sutA.position.set(XT-1.6,-.45,.6);sc.add(sutA);
  const tels=[0,1,2,3].map(i=>{const p=telefon({tex:ekranTex()});p.scale.setScalar(.95);p.position.set(XT+.6+(i%2)*.9,.95+Math.floor(i/2)*1.6,0);sc.add(p);return p});
  const telY=dyazi({boy:.6,renk:"#13a35a",gen:12});telY.position.set(XT+1.05,3.5,0);sc.add(telY);
  // DAKİKA (x=80): 60 dk / 1 dk sütunları
  const XD=80;const s60=new THREE.Mesh(new THREE.BoxGeometry(1.1,1,1.1),std("#de8400",0,.5));sc.add(s60);const s1=new THREE.Mesh(new THREE.BoxGeometry(1.1,1,1.1),std("#e0452a",0,.5));sc.add(s1);
  const d60=yazi("60 DK",{boy:.42,renk:"#5a6170"}),d1=yazi("1 DK",{boy:.42,renk:"#5a6170"});d60.position.set(XD-1.2,-.45,.6);d1.position.set(XD+1.2,-.45,.6);sc.add(d60,d1);
  const v60=yazi("77 Wh",{boy:.55,renk:"#de8400"});v60.position.set(XD-1.2,3.05,0);sc.add(v60);const v1=dyazi({boy:.6,renk:"#e0452a",gen:9});v1.position.set(XD+1.2,1.0,0);sc.add(v1);
  const bol=yazi("÷ 60",{boy:.6,renk:"#16213a"});bol.position.set(XD,2.4,0);sc.add(bol);
  // KAYNAT (x=120): su ısıtıcısı + kronometre
  const XK=120;const cay=caydanlik();cay.scale.setScalar(2.0);cay.position.set(XK-1.3,0,0);sc.add(cay);const cyH=new THREE.Mesh(new THREE.TorusGeometry(.85,.05,8,40),bas("#e0452a"));cyH.rotation.x=PI/2;cyH.position.set(XK-1.3,.12,0);sc.add(cyH);
  const buh=[];for(let i=0;i<6;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.12,12,8),bas("#c9ccd4",{transparent:true,opacity:.8}));sc.add(s);buh.push(s)}
  const kd=kadranM("#e0452a");kd.scale.setScalar(.95);kd.position.set(XK+1.25,1.3,0);sc.add(kd);const kdY=dyazi({boy:.42,renk:"#e0452a",gen:12});kdY.position.set(XK+1.25,.0,.3);sc.add(kdY);
  const kwY=yazi("2.000 W",{boy:.45,renk:"#5a6170"});kwY.position.set(XK-1.3,-.45,.6);sc.add(kwY);
  const P={ana:{t:V3(0,2.1,0),d:17.5,w:PI/2,p:.12,ky:.1},soru:{t:V3(0,2.0,0),d:16.5,w:PI/2,p:.12,ky:.1},top:{t:V3(XT,1.6,0),d:13.5,w:PI/2,p:.1,ky:.1},
    dak:{t:V3(XD,1.4,0),d:12,w:PI/2,p:.08,ky:.1},kay:{t:V3(XK,1.3,0),d:13.5,w:PI/2,p:.1,ky:.1}};
  const MP={soru:"soru",zincir:"ana",toplam:"top",telefon:"top",merkez:"ana",ag:"ana",ekran:"ana",dakika:"dak",kaynat:"kay",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const av=["soru","zincir","merkez","ag","ekran","son"].includes(mod);[rack,ant,tv,kab,kab2,qY].forEach(x=>x.visible=av);
    led.forEach((l,i)=>{l.material.color=L(Math.sin(t*6+i*1.7)>0?"#19c46c":"#9aa3b5")});dal.forEach((d,i)=>{d.material.opacity=.25+.6*Math.max(0,Math.sin(t*4-i))});
    pak.forEach((m,i)=>{m.visible=av;if(!av)return;const f=(t*.35+i/8)%1;const p=f<.5?yol[0].clone().lerp(yol[1],f*2):yol[1].clone().lerp(yol[2],(f-.5)*2);m.position.copy(p);m.position.z=.15;m.rotation.set(t,t*1.3,0)});
    // vurgu
    const vur=mod==="merkez"?0:mod==="ag"?1:mod==="ekran"?2:mod==="zincir"?Math.floor(cl(u*3.3-.3,0,2.99)):-1;
    [rack,ant,tv].forEach((g,i)=>{const on=vur===i;g.scale.setScalar(on?1+.06*Math.abs(Math.sin(t*5)):1)});
    etk.forEach((y,i)=>{y.visible=av;y.material.opacity=mod==="zincir"?sm(.12+i*.27,.25+i*.27,u):1;y.material.color=L(vur===i?"#e0452a":"#16213a")});
    qY.set(mod==="soru"?"? Wh":"");qY.material.opacity=mod==="soru"?sm(.4,.6,u):1;
    // pay şeridi
    const sv=["merkez","ag","ekran","son"].includes(mod);cer.visible=false;const ns=mod==="merkez"?0:mod==="ag"?1:2;
    seg.forEach((s,i)=>{s.m.visible=false;const vis=false&&sv&&i<=ns;s.y.visible=false;s.m.visible=s.y.visible=vis;if(!vis)return;const g=(i===ns&&mod!=="son")?eio(sm(.15,.6,u)):1;const w=Math.max(.01,s.f*SW*g);s.m.scale.x=w;s.m.position.set(s.x0+w/2,SY,0);s.y.material.opacity=(i===ns&&mod!=="son")?sm(.5,.7,u):1});
    tvY.visible=false;pE.forEach((z,i)=>{z.visible=sv&&i<=ns;z.material.opacity=(i===ns&&mod!=="son")?sm(.3,.5,u):1});tvY.material.opacity=sm(.6,.8,u);
    // toplam + telefon
    const tv_=mod==="toplam"||mod==="telefon";[sut,sutY].forEach(x=>x.visible=tv_);sutA.visible=false;tels.forEach(p=>p.visible=mod==="telefon");telY.visible=mod==="telefon";
    if(tv_){const k=mod==="toplam"?eio(sm(.2,.8,u)):1;const h=Math.max(.01,2.6*k);sut.scale.y=h;sut.position.set(XT-1.6,h/2,0);sutY.position.set(XT-1.6,h+.55,0);sutY.set(fmt(Math.round(77*k))+" Wh");sutA.material.opacity=sm(0,.2,u)}
    if(mod==="telefon"){const k=sm(.2,.85,u)*4.05;tels.forEach((p,i)=>{const f=cl(k-i);p.ekran.ciz(f,"%"+Math.round(f*100))});telY.set(fmt(k,1)+" TELEFON")}
    // dakika
    const dv=mod==="dakika";[s60,s1,d60,d1,v60,v1,bol].forEach(x=>x.visible=dv);
    if(dv){s60.scale.y=2.6;s60.position.set(XD-1.2,1.3,0);const k=eio(sm(.3,.8,u));const h=Math.max(.01,lerp(2.6,2.6/60,k));s1.scale.y=h;s1.position.set(XD+1.2,h/2,0);v1.position.set(XD+1.2,h+.55,0);v1.set(fmt(lerp(77,1.28,k),1)+" Wh");bol.material.opacity=sm(.2,.35,u);d1.material.opacity=sm(.25,.4,u)}
    // kaynat
    const kv=mod==="kaynat";[cay,cyH,kd,kdY,kwY].forEach(x=>x.visible=kv);buh.forEach(b=>b.visible=kv);
    if(kv){const k=eio(sm(.15,.85,u));const sn=Math.round(139*k);kd.ibre(sn/60*2*PI);kdY.set(Math.floor(sn/60)+" DK "+String(sn%60).padStart(2,"0")+" SN");cyH.material.color=L(k>0&&k<1?"#e0452a":"#9aa3b5");
      buh.forEach((b,i)=>{const f=(t*.5+i/6)%1;b.position.set(XK-1.3+.9+Math.sin(f*6+i)*.15,1.9+f*.9,0);b.scale.setScalar((.6+f)*(k>.05?1:0)+.001);b.material.opacity=.8*(1-f)})}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- WEBB: James Webb ne kadar uzakta? (NASA: Dünya'dan ≈ 1,5 milyon km, Güneş'in ters yönü; ayna 6,5 m / 18 altıgen; kalkan 21,2 × 14,2 m, 5 kat; 85 / −233 °C) ---------- */
function webbAyna(r=.75){const g=new THREE.Group();const seg=[];const al=std("#e0a81e",.75,.28);
  for(let q=-2;q<=2;q++)for(let rr=-2;rr<=2;rr++){const s=-q-rr;if(Math.max(Math.abs(q),Math.abs(rr),Math.abs(s))>2||(q===0&&rr===0))continue;
    const m=new THREE.Mesh(new THREE.CylinderGeometry(r*.95,r*.95,.12,6),al);m.rotation.x=PI/2;m.position.set(r*Math.sqrt(3)*(q+rr/2),r*1.5*rr,0);g.add(m);seg.push(m)}
  seg.sort((a,b)=>Math.atan2(a.position.y,a.position.x)-Math.atan2(b.position.y,b.position.x)+(a.position.length()-b.position.length())*10);g.seg=seg;return g}
function webbM(){const g=new THREE.Group();
  const sh=new THREE.Shape();[[-10.6,0],[-5.2,7.1],[5.2,7.1],[10.6,0],[5.2,-7.1],[-5.2,-7.1]].forEach(([x,y],i)=>i?sh.lineTo(x,y):sh.moveTo(x,y));sh.closePath();
  const kat=[];for(let i=0;i<5;i++){const m=new THREE.Mesh(new THREE.ShapeGeometry(sh),std("#cdbfe6",.5,.4,{side:THREE.DoubleSide}));m.rotation.x=-PI/2;const s=1-i*.04;m.scale.set(s,s,1);m.position.y=i*.4;g.add(m);kat.push(m)}
  const bus=new THREE.Mesh(new THREE.BoxGeometry(3,1.2,3),std("#3a4152",.3,.5));bus.position.y=-.9;g.add(bus);
  const gp=new THREE.Mesh(new THREE.BoxGeometry(6,.08,2),std("#1b2a55",.3,.4));gp.position.set(0,-1.6,0);g.add(gp);
  const ku=new THREE.Mesh(new THREE.CylinderGeometry(.25,.25,2.6,12),std("#8a909c",.5,.4));ku.position.y=2.6;g.add(ku);
  const mg=webbAyna();mg.position.set(0,5.4,0);mg.rotation.x=-.12;g.add(mg);
  const ar=new THREE.Mesh(new THREE.BoxGeometry(2.2,2.2,1.4),std("#2b3242",.3,.5));ar.position.set(0,5.2,-1.2);g.add(ar);
  const sec=new THREE.Mesh(new THREE.CylinderGeometry(.37,.37,.1,24),std("#e0a81e",.75,.3));sec.rotation.x=PI/2;sec.position.set(0,6.2,6.6);g.add(sec);
  [[-2.4,3.6],[2.4,3.6],[0,8.4]].forEach(([x,y])=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,1,8),std("#5a6170",.4,.5));segAyar(m,V3(x,y,.3),V3(0,6.2,6.5));g.add(m)});
  g.kat=kat;g.mg=mg;return g}
function kortTex(){const c=document.createElement("canvas");c.width=512;c.height=236;const x=c.getContext("2d");x.fillStyle="#3f9a55";x.fillRect(0,0,512,236);x.strokeStyle="#ffffff";x.lineWidth=5;
  x.strokeRect(4,4,504,228);x.strokeRect(4,30,504,176);x.beginPath();x.moveTo(256,0);x.lineTo(256,236);x.moveTo(118,30);x.lineTo(118,206);x.moveTo(394,30);x.lineTo(394,206);x.moveTo(118,118);x.lineTo(394,118);x.stroke();
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.webb=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.4);dl.position.set(6,9,10);sc.add(dl);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  // ANA (x=0): teleskop
  const WS=.36;const W=webbM();W.scale.setScalar(WS);W.rotation.y=-.35;sc.add(W);
  const qY=yazi("?",{boy:1.4,renk:"#e0452a"});qY.position.set(3.2,3.6,0);sc.add(qY);
  const kort=new THREE.Mesh(new THREE.PlaneGeometry(23.77,10.97),new THREE.MeshBasicMaterial({map:kortTex(),transparent:true,opacity:0,depthWrite:false}));kort.rotation.x=-PI/2;kort.position.y=1.75;W.add(kort);
  const kY=dyazi({boy:.5,renk:"#3f9a55",gen:16});kY.visible=false;
  const gn=gunes(.55);gn.position.set(-3.3,-1.0,0);sc.add(gn);
  const isn=[];for(let i=0;i<7;i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(.03,.03,1,6),bas("#f2a52a",{transparent:true,opacity:.8}));sc.add(m);isn.push(m)}
  const sY=dyazi({boy:.55,renk:"#de8400",gen:8});sY.position.set(2.4,-1.3,0);sc.add(sY);const cY=dyazi({boy:.55,renk:"#1580bd",gen:9});cY.position.set(2.2,2.1,0);sc.add(cY);
  const dp=dolapM();dp.scale.setScalar(1.0);dp.position.set(3.7,-1.0,1.4);sc.add(dp);const dpY=yazi("−18 °C",{boy:.45,renk:"#1580bd"});dpY.position.set(3.7,1.15,1.4);sc.add(dpY);
  const fY=dyazi({boy:.5,renk:"#1580bd",gen:16});fY.position.set(0,4.4,0);sc.add(fY);
  // YOL (x=40): Dünya ↓ – Webb ↑, Güneş en altta
  const XY=40,EY=-3.2,WY=3.2,U=(WY-EY)/1.5e6;const RM=384400*U;
  const e=dunya(.55);e.position.set(XY,EY,0);sc.add(e);
  const ay=new THREE.Mesh(new THREE.SphereGeometry(.2,32,24),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.95,metalness:0}));sc.add(ay);
  const ayY=[];for(let i=0;i<=96;i++){const a=i/96*2*PI;ayY.push(V3(XY+Math.cos(a)*RM,EY+Math.sin(a)*RM,0))}const ayO=cizgi(ayY,"#9aa3b5",.8,.12);sc.add(ayO);
  const wk=webbM();wk.scale.setScalar(.04);wk.position.set(XY,WY,0);wk.rotation.set(.5,-.4,0);sc.add(wk);
  const yG=gunes(.3);yG.position.set(XY-2.2,EY-.6,0);sc.add(yG);const gY=yazi("↓ GÜNEŞ",{boy:.3,renk:"#de8400"});gY.position.set(XY-2.2,EY+.05,0);sc.add(gY);
  const yol=cizgi([V3(XY,EY+.6,0),V3(XY,WY-.5,0)],"#1580bd",.7,.2);sc.add(yol);
  const oM=olcu(V3(XY+1.4,EY,0),V3(XY+1.4,WY,0),"1,5 MİLYON KM","#e0452a",{boy:.36,yer:V3(.3,0,0),cent:.15});oM.children[3].center.set(0,.5);sc.add(oM);
  const seg=[0,1,2,3].map(i=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.22,1,.1),std(i%2?"#9aa3b5":"#5a6170",0,.6));sc.add(m);return m});
  const aY=dyazi({boy:.42,renk:"#5a6170",gen:12,sol:true});aY.position.set(XY-3.6,WY,0);sc.add(aY);
  const ft=new THREE.Mesh(new THREE.SphereGeometry(.16,16,12),bas("#f2a52a"));sc.add(ft);const ftY=dyazi({boy:.5,renk:"#de8400",gen:8,sol:true});sc.add(ftY);
  const car=araba();car.scale.setScalar(.32);car.rotation.z=PI/2;sc.add(car);const carY=dyazi({boy:.42,renk:"#e0452a",gen:20,sol:true});sc.add(carY);
  // AYNA (x=80): 6,5 m ayna dikey + basketbol potası
  const XA=80;const AM=webbAyna();AM.rotation.z=PI/2;AM.position.set(XA-1.6,3.25,0);sc.add(AM);
  const zem=new THREE.Mesh(new THREE.BoxGeometry(12,.1,3),std("#c9ccd3",0,.7));zem.position.set(XA,-.05,0);sc.add(zem);
  const pota=potaM();pota.position.set(XA+3.4,0,0);sc.add(pota);const ks=kisiM();ks.position.set(XA+2.2,0,.6);sc.add(ks);
  const oA=olcu(V3(XA-5.1,0,0),V3(XA-5.1,6.5,0),"6,5 M","#de8400",{boy:.45,yer:V3(-.55,0,0)});sc.add(oA);
  const oP=olcu(V3(XA+4.9,0,0),V3(XA+4.9,3.05,0),"3,05 M","#5a6170",{boy:.4,yer:V3(.75,0,0)});sc.add(oP);
  const pY=dyazi({boy:.5,renk:"#de8400",gen:10});pY.position.set(XA+3.4,4.6,0);sc.add(pY);
  const P={ana:{t:V3(0,1.2,0),d:17,w:PI/2-.15,p:.38,ky:.1},soru:{t:V3(0,1.2,0),d:17,w:PI/2-.1,p:.3,ky:-.04},kal:{t:V3(0,.6,0),d:16.5,w:PI/2,p:.75,ky:.08},
    sic:{t:V3(0,1.1,0),d:19,w:PI/2,p:.15,ky:.11},don:{t:V3(.4,1.1,0),d:19,w:PI/2,p:.15,ky:.11},yol:{t:V3(XY,.35,0),d:24,w:PI/2,p:.02,ky:.1},ayn:{t:V3(XA,3.3,0),d:26,w:PI/2,p:.05,ky:.1}};
  const MP={soru:"soru",mesafe:"yol",ay:"yol",ankara:"yol",isik:"yol",ayna:"ayn",kalkan:"kal",sicak:"sic",dondurucu:"don",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const av=["soru","kalkan","sicak","dondurucu","son"].includes(mod);W.visible=av;qY.visible=mod==="soru";qY.material.opacity=sm(.4,.6,u);
    W.rotation.y=-.35+(mod==="son"?u*.4:mod==="soru"?u*.15:0);
    // kalkan: katmanlar açılır + tenis kortu
    const kv=mod==="kalkan";const ac=kv?eio(sm(.05,.45,u)):1;W.kat.forEach((m,i)=>{m.position.y=i*.4*ac});
    kort.material.opacity=kv?.75*sm(.45,.65,u):0;
    // sıcak / soğuk
    const sv=mod==="sicak"||mod==="dondurucu";gn.visible=sv;isn.forEach(m=>m.visible=sv);sY.visible=cY.visible=sv;
    const tk=mod==="sicak"?sm(.1,.6,u):sv?1:0;W.kat.forEach((m,i)=>{m.material.color=L("#cdbfe6").lerp(L(i===0?"#f09a3a":i===4?"#7fb6e6":i<2?"#e8b98a":"#b4c8ea"),tk)});
    if(sv){gn.ayar(t,1);isn.forEach((m,i)=>{const x=(i-3)*.9,f=(t*.8+i*.37)%1;segAyar(m,V3(-3.3+.2*x,-1.0+.15*x,0).lerp(V3(x*.6,-.3,0),f*.5),V3(-3.3+.2*x,-1.0+.15*x,0).lerp(V3(x*.6,-.3,0),.35+f*.65));m.material.opacity=.8*(1-f)});
      sY.set(mod==="sicak"&&u<.3?"":"85 °C");cY.set(mod==="sicak"&&u<.55?"":"−233 °C")}
    const dv=mod==="dondurucu";dp.visible=dpY.visible=dv;fY.visible=false;fY.set("215 °C DAHA SOĞUK");fY.material.opacity=sm(.35,.55,u);
    // yol
    const yv=["mesafe","ay","ankara","isik"].includes(mod);[e,ay,ayO,wk,yG,gY,yol,oM].forEach(x=>x.visible=yv);
    seg.forEach(m=>m.visible=mod==="ay");aY.visible=mod==="ay";ft.visible=ftY.visible=mod==="isik";car.visible=carY.visible=mod==="ankara";
    if(yv){e.ayar(t,{rot:1});yG.ayar(t,1);const aa=1.2+t*.25;ay.position.set(XY+Math.cos(aa)*RM,EY+Math.sin(aa)*RM,0);wk.rotation.y=-.4+t*.1;
      oM.ilerle(mod==="mesafe"?sm(.1,.7,u):1);wk.scale.setScalar(.04*(mod==="mesafe"?eob(sm(0,.25,u)):1));
      if(mod==="ay"){const k=sm(.15,.85,u)*3.9;seg.forEach((m,i)=>{const f=cl(k-i);const h=Math.max(.01,f*RM);m.scale.y=h;m.position.set(XY-1.1,EY+i*RM+h/2,0);m.visible=f>0});aY.position.set(XY-3.9,EY+k*RM+.5,0);aY.set(k>.05?"≈ "+fmt(k,1)+" × AY":"")}
      if(mod==="isik"){const k=sm(.1,.85,u);const y=lerp(EY+.6,WY-.5,k);ft.position.set(XY,y,.2);ftY.position.set(XY+.35,y,.2);ftY.set(fmt(5*k,1)+" SN")}
      if(mod==="ankara"){const k=sm(.05,.9,u);const y=lerp(EY+.7,WY-.7,k);car.position.set(XY-.45,y,.3);carY.position.set(XY-3.9,y+.45,.3);carY.set(fmt(Math.round(3333*k))+" × İST–ANK")}}
    // ayna
    const nv=mod==="ayna";[AM,zem,pota,ks,oA,oP,pY].forEach(x=>x.visible=nv);
    if(nv){const k=sm(.1,.6,u)*18;AM.seg.forEach((m,i)=>{const f=eob(cl(k-i));m.scale.setScalar(Math.max(.01,f))});oA.ilerle(sm(.05,.35,u));oP.ilerle(sm(.55,.8,u));pY.set(Math.min(18,Math.ceil(k))+" PARÇA")}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>25?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- YILDIRIM: Güneş'ten sıcak mı? (NWS: ≈ 300 milyon V, ≈ 30.000 A, hava ≈ 28.000 °C = Güneş yüzeyinin ≈ 5 katı, < 0,5 sn, gök gürültüsü ses patlaması ≈ 16 km; NASA: fotosfer ≈ 5.500 °C) ---------- */
function bulutM(){const g=new THREE.Group();const m=std("#8f97a8",0,.9);[[0,0,0,1.5],[1.6,-.2,.2,1.2],[-1.6,-.25,.1,1.25],[.8,.7,-.2,1.1],[-.9,.6,-.1,1.0],[2.9,-.4,0,.9],[-2.9,-.4,0,.95]].forEach(([x,y,z,r])=>{const s=new THREE.Mesh(new THREE.SphereGeometry(r,20,14),m);s.position.set(x,y,z);g.add(s)});return g}
function simsekYol(seed,y0,y1,n=11,gen=1){let s=seed;const r=()=>((s=(s*16807)%2147483647)/2147483647);const P=[];for(let i=0;i<=n;i++){const f=i/n;P.push(V3(i===0||i===n?0:(r()-.5)*gen*1.2,lerp(y0,y1,f),0))}return P}
S.yildirim=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const fmt=(v,d=0)=>v.toLocaleString("tr-TR",{minimumFractionDigits:d,maximumFractionDigits:d});
  // ANA (x=0): bulut + şimşek + ev
  const BY=4.9;const bl=bulutM();bl.scale.setScalar(.72);bl.position.set(0,BY,-.3);sc.add(bl);
  const ev=evM();ev.scale.setScalar(1.3);ev.position.set(2.6,0,.4);sc.add(ev);
  const ag=new THREE.Group();ag.position.set(-1.1,0,0);const gv=new THREE.Mesh(new THREE.CylinderGeometry(.09,.12,1.6,10),std("#8a5a2b",0,.7));gv.position.y=.8;const yp=new THREE.Mesh(new THREE.SphereGeometry(.55,16,12),std("#3f9a55",0,.7));yp.position.y=1.9;ag.add(gv,yp);sc.add(ag);
  const sP=simsekYol(7,BY-.8,.0,10,1.1);const sim=new THREE.Group();sim.position.set(.4,0,.3);sc.add(sim);
  const sp=[];for(let i=0;i<sP.length-1;i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(.075,.075,1,8),bas("#ffc61a"));segAyar(m,sP[i],sP[i+1]);sim.add(m);sp.push(m)}
  const kol=simsekYol(19,0,-1.6,4,.8).map(p=>p.add(V3(.6,2.9,0)));for(let i=0;i<kol.length-1;i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,1,6),bas("#ffc61a"));segAyar(m,kol[i],kol[i+1]);sim.add(m)}
  const par=spr("#ffd84a",3.2,0);par.position.set(.4,BY-2,.4);sc.add(par);
  const el=pts(40,.16,false);sc.add(el);const EP=el.geometry.attributes.position.array,EC=el.geometry.attributes.color.array;
  const qY=yazi("?",{boy:1.0,renk:"#e0452a"});qY.position.set(-2.3,2.0,.5);sc.add(qY);const sGn=gunes(.6);sGn.position.set(-2.9,3.4,-.5);sc.add(sGn);
  const vY=dyazi({boy:.5,renk:"#de8400",gen:14});vY.position.set(-1.6,3.0,.6);sc.add(vY);
  const pz=prizM();pz.scale.setScalar(.8);pz.position.set(2.6,2.2,1.4);sc.add(pz);const pzY=yazi("230 V",{boy:.4,renk:"#5a6170"});pzY.position.set(2.6,2.85,1.4);sc.add(pzY);
  const cy=caydanlik();cy.scale.setScalar(1.3);cy.position.set(2.6,0,2.2);sc.add(cy);const cyY=yazi("≈ 8,7 A",{boy:.4,renk:"#5a6170"});cyY.position.set(2.6,1.55,2.2);sc.add(cyY);
  const kd=kadranM("#e0452a");kd.scale.setScalar(.9);kd.position.set(-2.4,2.4,.5);sc.add(kd);const kdY=dyazi({boy:.45,renk:"#e0452a",gen:8});kdY.position.set(-2.4,1.2,.6);sc.add(kdY);
  const hal=[0,1,2].map(()=>{const m=new THREE.Mesh(new THREE.TorusGeometry(1,.04,8,64),bas("#e0452a",{transparent:true,opacity:0}));m.position.set(.4,2.3,.3);m.visible=false;sc.add(m);return m});
  const bumY=yazi("GÜM!",{boy:.7,renk:"#e0452a"});bumY.position.set(-2.4,3.6,.5);sc.add(bumY);const kmY=yazi("≈ 16 KM'DEN DUYULUR",{boy:.4,renk:"#5a6170"});kmY.position.set(0,-.7,1.2);sc.add(kmY);
  // TERMO (x=30): sıcaklık sütunları (28.000 °C = 4,5 birim)
  const XT=30,HS=4.5/28000;const sut=(h,x)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1.0,1,1.0),std(h,0,.5));m.position.x=x;sc.add(m);return m};
  const sY_=sut("#ffc61a",XT-1.7),sK=sut("#1580bd",XT),sG=sut("#de8400",XT+1.7);
  const blk=[0,1,2,3,4].map(i=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.9,5500*HS*.96,.9),std("#de8400",0,.5));sc.add(m);return m});
  const yY=dyazi({boy:.42,renk:"#c79300",gen:10}),kY=dyazi({boy:.42,renk:"#1580bd",gen:8}),gY=dyazi({boy:.42,renk:"#de8400",gen:9});sc.add(yY,kY,gY);
  const ikS=[];for(let i=0;i<4;i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,1,6),bas("#ffc61a"));sc.add(m);ikS.push(m)}
  const iP=simsekYol(3,.75,0,4,.5);ikS.forEach((m,i)=>segAyar(m,iP[i].clone().add(V3(XT-1.7,4.6,0)),iP[i+1].clone().add(V3(XT-1.7,4.6,0))));
  const tc=caydanlik();tc.scale.setScalar(.8);tc.position.set(XT,0,1.0);sc.add(tc);const tg=gunes(.35);sc.add(tg);
  const eY=[["YILDIRIM",XT-1.7],["KAYNAR SU",XT],["GÜNEŞ",XT+1.7]].map(([s,x])=>{const z=yazi(s,{boy:.27,renk:"#16213a"});z.position.set(x,-.35,.8);sc.add(z);return z});
  const cY=dyazi({boy:.55,renk:"#e0452a",gen:12});cY.position.set(XT+1.7,5.4,0);sc.add(cY);
  const P={ana:{t:V3(0,2.9,0),d:23,w:PI/2,p:.1,ky:.1},soru:{t:V3(0,2.9,0),d:23,w:PI/2-.12,p:.1,ky:.1},yak:{t:V3(0,2.8,0),d:22,w:PI/2+.1,p:.12,ky:.1},
    ter:{t:V3(XT,2.6,0),d:21,w:PI/2,p:.06,ky:.1}};
  const MP={soru:"soru",gerilim:"yak",akim:"yak",sure:"yak",isi:"ter",kaynar:"ter",gunes:"ter",hesap:"ter",gok:"ana",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.04,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    const av=["soru","gerilim","akim","sure","gok","son"].includes(mod);[bl,ev,ag,sim,par].forEach(x=>x.visible=av);
    // şimşek yanıp söner (sure: tek çakış, yarım saniye)
    let on;if(mod==="sure"){const tt=u*o.pd;on=(tt>.4&&tt<.9)?1:0}else{const f=(t*1.3)%1;on=f<.42?1:(f<.5?.0:(f<.56?1:0))}
    if(mod==="son")on=1;sim.visible=av&&on>0;par.material.opacity=av?on*.9:0;
    el.visible=mod==="akim";if(mod==="akim"){for(let i=0;i<40;i++){const f=(t*.9+i/40)%1;const n=sP.length-1,j=Math.min(n-1,Math.floor(f*n)),g=f*n-j;const p=sP[j].clone().lerp(sP[j+1],g);EP.set([p.x+.4,p.y,p.z+.45],i*3);EC.set([.1,.5,.9],i*3)}el.geometry.attributes.position.needsUpdate=el.geometry.attributes.color.needsUpdate=true}
    qY.visible=mod==="soru";sGn.visible=mod==="soru"||mod==="son";qY.material.opacity=mod==="soru"?sm(.4,.6,u):1;sGn.ayar(t,1);qY.material.map&&0;
    vY.visible=mod==="gerilim"||mod==="akim";pz.visible=pzY.visible=mod==="gerilim";cy.visible=cyY.visible=mod==="akim";
    if(mod==="gerilim")vY.set(fmt(Math.round(300*eio(sm(.1,.5,u))))+" MİLYON V");if(mod==="akim")vY.set(fmt(Math.round(30000*eio(sm(.1,.5,u))/100)*100)+" A");
    kd.visible=kdY.visible=mod==="sure";if(mod==="sure"){const tt=cl((u*o.pd-.4)/.5);kd.ibre(tt*PI);kdY.set(fmt(.5*tt,1)+" SN")}
    const gv_=mod==="gok";bumY.visible=gv_;kmY.visible=false;hal.forEach((m,i)=>{m.visible=gv_;const f=gv_?((u*1.6+i/3)%1):0;m.material.opacity=gv_?.8*(1-f):0;m.scale.setScalar(.3+f*2.8)});
    bumY.material.opacity=gv_?sm(.1,.25,u):0;kmY.material.opacity=gv_?sm(.55,.7,u):0;
    // termo
    const tv=["isi","kaynar","gunes","hesap"].includes(mod);[sY_,yY,eY[0]].forEach(x=>x.visible=tv);ikS.forEach(m=>m.visible=tv);
    const kv=tv&&mod!=="isi";[sK,kY,tc,eY[1]].forEach(x=>x.visible=kv);const gv2=tv&&(mod==="gunes"||mod==="hesap");[sG,gY,tg,eY[2]].forEach(x=>x.visible=gv2);
    blk.forEach(m=>m.visible=mod==="hesap");cY.visible=mod==="hesap";
    if(tv){const kk=mod==="isi"?eio(sm(.15,.85,u)):1;const T_=lerp(20,28000,kk);const h=Math.max(.01,T_*HS);sY_.scale.y=h;sY_.position.y=h/2;yY.position.set(XT-1.7,h+.4,0);yY.set(fmt(Math.round(T_/100)*100)+" °C");
      ikS.forEach((m,i)=>{const a=iP[i].clone().add(V3(XT-1.7,h+.8,0)),b=iP[i+1].clone().add(V3(XT-1.7,h+.8,0));segAyar(m,a,b)});
      if(kv){const hk=Math.max(.01,100*HS);sK.scale.y=hk;sK.position.y=hk/2;kY.position.set(XT,1.45,0);kY.set("100 °C")}
      if(gv2){const kg=mod==="gunes"?eio(sm(.15,.7,u)):1;const hg=Math.max(.01,5500*HS*kg);sG.scale.y=hg;sG.position.y=hg/2;gY.position.set(XT+1.7,hg+.4+(mod==="hesap"?0:.55),0);gY.set(fmt(Math.round(5500*kg/100)*100)+" °C");tg.position.set(XT+1.7,hg+(mod==="hesap"?-10:.45),0);tg.visible=mod==="gunes";tg.ayar(t,1)}
      if(mod==="hesap"){sG.visible=false;gY.visible=false;const k=sm(.15,.8,u)*5;const bh=5500*HS;blk.forEach((m,i)=>{const f=eob(cl(k-i));m.scale.setScalar(Math.max(.01,f));m.position.set(XT+1.7,bh*(i+.5),0)});cY.position.set(XT+1.7,Math.min(5,Math.ceil(k))*bh+.5,0);cY.set(k>.05?Math.min(5,Math.ceil(k))+" × GÜNEŞ":"")}}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>20?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ---------- DİZİ: Dünya–Ay arasına 7 gezegen sığar mı? (NASA NSSDC çapları: 4.879 / 12.104 / 6.792 / 142.984 / 120.536 / 51.118 / 49.528 = 387.941 km; Ay ort. 384.400, en uzak ort. 405.500 km; yüzeyden yüzeye 376.292 / 397.392 km) — gerçek ölçek ---------- */
S.dizi=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.2);dl.position.set(5,7,9);sc.add(dl);
  const fmt=v=>Math.round(v).toLocaleString("tr-TR");const U=7/384400,RE=6371*U,RM=1737*U,AO=7,AU_=405500*U;
  const e=dunya(RE);sc.add(e);const am=()=>new THREE.MeshStandardMaterial({map:ayTex(),roughness:.95,metalness:0});
  const ay=new THREE.Mesh(new THREE.SphereGeometry(RM,32,24),am());sc.add(ay);
  const hlk=(r,h)=>{const p=[];for(let i=0;i<=64;i++){const a=i/64*2*PI;p.push(V3(Math.cos(a)*r,Math.sin(a)*r,0))}const l=cizgi(p,h,1);sc.add(l);return l};
  const hE=hlk(.24,"#1580bd"),hM=hlk(.16,"#e0452a");
  const eY=yazi("DÜNYA",{boy:.42,renk:"#1580bd"}),aY=yazi("AY",{boy:.42,renk:"#5a6170"});eY.position.set(1.05,-.1,0);sc.add(eY,aY);
  // büyütülmüş Dünya ve Ay (solda)
  const bE=dunya(.95);bE.position.set(-2.7,.35,0);sc.add(bE);const bA=new THREE.Mesh(new THREE.SphereGeometry(.95*.2727,40,28),am());bA.position.set(-2.7,7,0);sc.add(bA);
  const b1=cizgi([V3(-1.65,.25,0),V3(-.28,.02,0)],"#9aa3b5",.9,.1),b2=cizgi([V3(-2.35,7,0),V3(-.2,7,0)],"#9aa3b5",.9,.1);sc.add(b1,b2);
  const bY=yazi("GERÇEK ÖLÇEK →",{boy:.36,renk:"#5a6170"});bY.position.set(-2.4,3.6,0);sc.add(bY);
  const oM=olcu(V3(.75,0,0),V3(.75,AO,0),"384.400 KM","#e0452a",{boy:.46,yer:V3(.2,0,0),cent:.16});oM.children[3].center.set(0,.5);sc.add(oM);
  const oB=olcu(V3(.75,RE,0),V3(.75,AO-RM,0),"≈ 376.000 KM","#de8400",{boy:.46,yer:V3(.2,0,0),cent:.16});oB.children[3].center.set(0,.5);sc.add(oB);
  const yol=cizgi([V3(0,RE+.05,0),V3(0,AO-RM-.05,0)],"#1580bd",.7,.16);sc.add(yol);
  const car=araba();car.scale.setScalar(.36);car.rotation.z=PI/2;sc.add(car);
  // gezegenler (Dünya'dan yukarı): çap km
  const G=[["MERKÜR",4879],["VENÜS",12104],["MARS",6792],["NEPTÜN",49528],["URANÜS",51118],["SATÜRN",120536],["JÜPİTER",142984]];
  const dok=[merkurTex,venusTex,marsTex,neptunTex,null,saturnTex,null];let y=RE,km=0;
  const gz=G.map(([ad,D],i)=>{const r=D/2*U;let m;if(i===6)m=jupiter(r);else{m=new THREE.Group();const mt=i===4?std("#9fdde0",0,.7):new THREE.MeshStandardMaterial({map:dok[i](),roughness:.9,metalness:0});m.add(new THREE.Mesh(new THREE.SphereGeometry(r,64,48),mt))}
    if(i===5){const hg=new THREE.RingGeometry(r*1.25,r*2.2,128,1);const uv=hg.attributes.uv,ps=hg.attributes.position;for(let j=0;j<uv.count;j++){const q=Math.hypot(ps.getX(j),ps.getY(j));uv.setXY(j,(q-r*1.25)/(r*.95),.5)}
      const hl=new THREE.Mesh(hg,new THREE.MeshBasicMaterial({map:halkaTex(),transparent:true,side:THREE.DoubleSide,depthWrite:false}));hl.userData.kabuk=1;hl.rotation.x=PI/2-.16;m.add(hl)}
    sc.add(m);const by=i<3?.075:i<5?.22:.42;const l=yazi(ad,{boy:by,renk:i<3?"#16213a":i<5?"#1580bd":"#de8400"});l.center.set(1,.5);sc.add(l);
    const o={m,l,r,y:y+r,k0:km,k1:km+D};y+=2*r;km+=D;return o});const TEPE=y;
  const dag=[[-1.0,.35],[-1.5,1.15],[1.2,.6],[2.3,1.55],[-2.5,2.5],[2.75,4.0],[-2.5,5.35]];
  const qY=yazi("?",{boy:1.7,renk:"#e0452a"});qY.position.set(.15,3.5,1.6);sc.add(qY);
  const tF=dyazi({boy:.6,renk:"#e0452a",gen:12}),tFy=yazi("TOPLAM",{boy:.42,renk:"#e0452a"});sc.add(tF,tFy);tF.position.set(3.2,1.35,0);tFy.position.set(3.2,1.9,0);
  // yakın planda Jüpiter'in altı kâğıda karışır (kart ve altyazı okunsun)
  const pk=document.createElement("canvas");pk.width=8;pk.height=256;{const x=pk.getContext("2d");const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,"rgba(246,245,241,0)");g.addColorStop(.09,"rgba(246,245,241,1)");g.addColorStop(1,"rgba(246,245,241,1)");x.fillStyle=g;x.fillRect(0,0,8,256)}
  const pt=new THREE.CanvasTexture(pk);pt.encoding=THREE.sRGBEncoding;const per=new THREE.Mesh(new THREE.PlaneGeometry(8,4),new THREE.MeshBasicMaterial({map:pt,transparent:true,depthWrite:false}));per.userData.kabuk=1;per.position.set(0,6.84-2,1.45);per.renderOrder=5;sc.add(per);
  // tepe yakın plan: kesik çizgiler + taşma
  const cz=h=>{const l=cizgi([V3(-1.05,0,0),V3(1.1,0,0)],h,1,.05);sc.add(l);return l};const cT=cz("#e0452a"),cA=cz("#1580bd");
  const tT=yazi("GEZEGEN DİZİSİ",{boy:.12,bg:"#f6f5f1",renk:"#e0452a"}),tA=yazi("AY'IN YÜZEYİ",{boy:.12,bg:"#f6f5f1",renk:"#1580bd"});sc.add(tT,tA);
  const srt=new THREE.Mesh(new THREE.BoxGeometry(.05,1,.02),bas("#e0452a"));sc.add(srt);const srtA=new THREE.Mesh(new THREE.BoxGeometry(.05,1,.02),bas("#19a35a"));sc.add(srtA);
  const sT=yazi("+12.000 KM",{boy:.17,renk:"#e0452a"}),sA=yazi("9.000 KM BOŞ",{boy:.17,renk:"#13a35a"});sc.add(sT,sA);
    const uY=yazi("AY EN UZAKTA",{boy:.42,renk:"#13a35a"});uY.position.set(2.0,AU_+.05,0);sc.add(uY);const tk=yazi("✓",{boy:1.1,renk:"#13a35a",font:'700 64px "DejaVu Sans",sans-serif'});tk.position.set(3.0,4.6,0);sc.add(tk);
  const P={tam:{t:V3(0,3.6,0),d:26.5,ky:.1},kuc:{t:V3(-.03,.24,0),d:2.9,ky:.1},buz:{t:V3(-.1,1.2,0),d:9.6,ky:.1},tep:{t:V3(0,7.12,0),d:5,ky:.09}};
  const MP={kucuk:"kuc",buz:"buz",uzak:"tep",sigar:"tep"};const tq=cam(46);
  const pz=(n,u)=>{const A=P[n];orb(tq,A.t,A.d*(1-.03*u),PI/2,.02);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  const ka=(A,B,k)=>({p:A.p.clone().lerp(B.p,k),q:A.q.clone().slerp(B.q,k)});
  const poz=(m,u)=>m==="toplam"?ka(pz("tam",0),pz("tep",u),eio(sm(.3,.6,u))):pz(MP[m]||"tam",u);
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const I=x=>x.includes(mod);
    e.ayar(t,{rot:1});bE.ayar(t,{rot:1});
    const n=mod==="kucuk"?sm(.08,.75,u)*3:mod==="buz"?3+sm(.12,.7,u)*2:mod==="dev"?5+sm(.1,.7,u)*2:7;
    const dz=!I(["mesafe","bosluk"]),sv=mod==="soru";let top=0;
    gz.forEach((g,i)=>{const f=sv?1:eob(cl(n-i));g.m.visible=dz&&f>.01;g.m.scale.setScalar(Math.max(.01,f));
      if(sv){g.m.position.set(dag[i][0],dag[i][1]+Math.sin(t*1.3+i)*.08,0)}else g.m.position.set(0,g.y,0);
      if(g.m.ayar){g.m.ayar(t,0);g.m.children[0].rotation.y=-1.7+t*.02}else g.m.children[0].rotation.y=t*.2;
      g.l.visible=dz&&!sv&&f>.5&&(mod==="kucuk"?i<3:mod==="buz"?i>2&&i<5:I(["dev","son"])||(mod==="toplam"&&u<.35)?i>4:false);g.l.position.set(-g.r*(i===5?1:1)-(i<3?.02:.1),g.y+(i===5?g.r*.72:0),.1);
      top=Math.max(top,lerp(g.k0,g.k1,cl(n-i))*(n>i?1:0))});
    // Ay'ın yeri
    let ax=0,ayy=AO;if(mod==="toplam")ax=.8*eio(sm(.35,.55,u));if(mod==="uzak"){const k=eio(sm(.15,.75,u));ayy=lerp(AO,AU_,k);ax=.8}if(mod==="sigar"){ayy=AU_;ax=.8*(1-eio(sm(.05,.3,u)))}if(mod==="son")ayy=AU_;if(mod==="dev"){ax=0}
    ay.position.set(ax,ayy,0);const tepe=I(["uzak","sigar"])||(mod==="toplam"&&u>.42);
    const tam=!I(["kucuk","buz"])&&!tepe;hE.visible=hM.visible=eY.visible=aY.visible=tam;hM.position.set(ax,ayy,0);hM.scale.setScalar(1+.12*Math.sin(t*4));hE.scale.setScalar(1+.08*Math.sin(t*4));aY.position.set(ax-.55,ayy+.12,0);if(mod==="dev"||mod==="toplam")aY.position.x-=.75;if(sv||mod==="mesafe"||mod==="bosluk")aY.position.set(.55,ayy+.35,0);
    const mv=I(["mesafe","bosluk"]);[bE,bA,b1,b2,bY].forEach(x=>x.visible=mv);yol.visible=mv||sv;
    oM.visible=mod==="mesafe";oB.visible=mod==="bosluk";oM.ilerle(sm(.05,.6,u));oB.ilerle(sm(.05,.45,u));if(mod!=="mesafe")oM.children.forEach(x=>x.visible=false);else oM.children.forEach((x,i)=>{if(i===0||i===3)x.visible=true});
    car.visible=mod==="bosluk";car.position.set(-.02,lerp(.45,6.6,(u*1.5)%1),.2);
    qY.visible=sv;qY.material.opacity=sm(.25,.45,u);
    tF.visible=tFy.visible=mod==="dev"||(mod==="toplam"&&u<.33);if(tF.visible)tF.set(fmt(Math.round(top/1000)*1000)+" KM");
    const po=mod==="toplam"?sm(.48,.62,u):mod==="son"?1-sm(0,.1,u):I(["uzak","sigar"])?1:0;per.visible=po>.01;per.material.opacity=po;
    // tepe çizgileri
    [cT,cA,tT,tA].forEach(x=>x.visible=tepe);cT.position.y=TEPE;cA.position.y=ayy-RM;const ust=ayy-RM>TEPE;
    tT.position.set(-.72,TEPE+(ust?-.1:.1),.1);tA.position.set(-.72,ayy-RM+(ust?.1:-.1),.1);
    if(!ust){tA.position.y=ayy-RM-.1}
    const dy=Math.abs(ayy-RM-TEPE);const st=mod==="toplam"&&u>.42,sa=mod==="sigar";srt.visible=sT.visible=st;srtA.visible=sA.visible=sa;
    srt.scale.y=srtA.scale.y=Math.max(.001,dy*(st?sm(.55,.75,u):sm(.3,.55,u)));srt.position.set(.45,(TEPE+ayy-RM)/2,.1);srtA.position.copy(srt.position);
    sT.position.set(.5,TEPE+.2,.1);sA.position.set(.5,ayy+.16,.1);sT.material.opacity=sm(.65,.8,u);sA.material.opacity=sm(.4,.6,u);
    uY.visible=tk.visible=mod==="son";tk.material.opacity=sm(.35,.5,u);
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Q=ka(poz(onm,1),poz(mod,u),eio(sm(0,.35,u)));c.position.copy(Q.p);c.quaternion.copy(Q.q)}}};

/* ---------- DAMLA: damlayan musluk yılda kaç litre? (EPA WaterSense: saniyede 1 damla → yılda > 3.000 galon ≈ 11.350 L, > 180 duş; 86.400 damla/gün; 19 L damacana ≈ 600; 40 °C ısıtma ≈ 528 kWh ≈ 3 buzdolabı) ---------- */
function muslukM(){const g=new THREE.Group();const k=std("#b8c0cc",.75,.25);const cy=(r,a,b)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,24),k);segAyar(m,a,b);g.add(m)};
  const fl=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,.16,32),k);fl.rotation.z=PI/2;fl.position.set(-2.6,0,0);g.add(fl);cy(.26,V3(-2.6,0,0),V3(-.45,0,0));
  const dr=new THREE.Mesh(new THREE.TorusGeometry(.45,.26,16,20,PI/2),k);dr.position.set(-.45,-.45,0);g.add(dr);cy(.26,V3(0,-.45,0),V3(0,-.85,0));const ag=new THREE.Mesh(new THREE.CylinderGeometry(.32,.32,.2,28),k);ag.position.y=-.9;g.add(ag);
  cy(.3,V3(-1.35,.1,0),V3(-1.35,.6,0));cy(.1,V3(-1.35,.6,0),V3(-1.35,1.0,0));const kol=new THREE.Group();kol.position.set(-1.35,1.05,0);[0,1].forEach(i=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.09,.09,1.3,14),std("#e0452a",.1,.4));m.rotation.z=PI/2;m.rotation.y=i*PI/2;const h=new THREE.Group();h.add(m);h.rotation.y=i*PI/2;m.rotation.y=0;kol.add(h)});g.add(kol);g.kol=kol;return g}
function damlaGeo(r=.17){const ps=[];for(let i=0;i<=20;i++){const a=i/20*PI;const y=-Math.cos(a);ps.push(new THREE.Vector2(Math.max(.0001,Math.sin(a)*r*(y>0?Math.pow(1-y,.35):1)),y*r*(y>0?1.9:1)))}return new THREE.LatheGeometry(ps,24)}
function kapM(r,h,renk="#3d9be0"){const g=new THREE.Group();const cm=new THREE.MeshStandardMaterial({color:L("#cfe4f2"),transparent:true,opacity:.28,side:THREE.DoubleSide,depthWrite:false});const d=new THREE.Mesh(new THREE.CylinderGeometry(r,r,h,40,1,true),cm);d.position.y=h/2;g.add(d);
  const su=new THREE.Mesh(new THREE.CylinderGeometry(r*.95,r*.95,1,40),std(renk,0,.4));g.add(su);g.dol=k=>{const y=Math.max(.01,k*h*.96);su.scale.y=y;su.position.y=y/2+.02;su.visible=k>.005};g.h=h;g.dol(0);return g}
S.damla=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const fmt=v=>Math.round(v).toLocaleString("tr-TR");const mavi=()=>std("#3d9be0",0,.35);const zemin=(x,w=9,d=4)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,.1,d),std("#d5d9e0",0,.7));m.position.set(x,-.05,0);sc.add(m);return m};
  // ANA (x=0): musluk + damla + kap
  const zA=zemin(0,8,3);const duv=new THREE.Mesh(new THREE.BoxGeometry(.2,6.2,3),std("#dfe6ee",0,.8));duv.position.set(-2.85,3.05,0);sc.add(duv);
  const mu=muslukM();mu.position.set(.1,5.0,0);sc.add(mu);const dm=new THREE.Mesh(damlaGeo(),mavi());sc.add(dm);
  const kova=kapM(1.0,1.5);kova.position.set(.1,0,0);sc.add(kova);
  const dA=kapM(.62,1.75),dB=kapM(.62,1.75);const bg=x=>{const g=new THREE.Group();const b=new THREE.Mesh(new THREE.CylinderGeometry(.2,.62,.3,32,1,true),new THREE.MeshStandardMaterial({color:L("#cfe4f2"),transparent:true,opacity:.35,side:THREE.DoubleSide}));b.position.y=1.9;const n=new THREE.Mesh(new THREE.CylinderGeometry(.2,.2,.22,24),std("#1580bd",0,.5));n.position.y=2.14;g.add(b,n);x.add(g)};bg(dA);bg(dB);dA.position.set(.1,0,0);dB.position.set(1.65,0,0);sc.add(dA,dB);
  const dY=yazi("19 L",{boy:.4,renk:"#1580bd"});dY.position.set(.1,.9,.8);const dY2=yazi("+ 12 L",{boy:.4,renk:"#1580bd"});dY2.position.set(1.65,.9,.8);sc.add(dY,dY2);
  const hal=[0,1].map(()=>{const p=[];for(let i=0;i<=48;i++){const a=i/48*2*PI;p.push(V3(Math.cos(a),0,Math.sin(a)))}const l=cizgi(p,"#1580bd",1);sc.add(l);return l});
  const qY=yazi("? L",{boy:1.2,renk:"#e0452a"});qY.position.set(2.5,3.3,0);sc.add(qY);const sY=dyazi({boy:.62,renk:"#1580bd",gen:9});sc.add(sY);const sY2=yazi("DAMLA",{boy:.42,renk:"#1580bd"});sc.add(sY2);
  const kd=kadranM("#de8400");kd.scale.setScalar(.85);kd.position.set(2.5,4.5,0);sc.add(kd);const kdY=yazi("24 SAAT",{boy:.36,renk:"#de8400"});kdY.position.set(2.5,5.65,0);sc.add(kdY);
  const nY=yazi("> 11.000 L",{boy:.72,renk:"#e0452a"});nY.position.set(2.0,3.0,.5);sc.add(nY);
  // KÜP (x=30): 11 × 1 m³ + kişi
  const XK=30;const zK=zemin(XK,9,5);const kup=[];const yer=[];for(let k=0;k<3;k++)for(let i=0;i<4;i++)yer.push([i,k]);for(let i=0;i<11;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.96,.96,.96),new THREE.MeshStandardMaterial({color:L("#5fb3ea"),roughness:.4}));m.position.set(XK-2.3+yer[i][0]*1.0,.5+yer[i][1],0);sc.add(m);kup.push(m)}
  const ks=kisiM();ks.position.set(XK+2.6,0,.4);sc.add(ks);const kY=dyazi({boy:.75,renk:"#1580bd",gen:10});kY.position.set(XK-.8,3.75,0);sc.add(kY);
  const oK=olcu(V3(XK-3.0,0,.5),V3(XK-3.0,1,.5),"1 M","#e0452a",{boy:.42,yer:V3(-.5,0,0),cent:.12});sc.add(oK);
  // DAMACANA (x=60): 20 × 10 × 3 = 600
  const XD=60;const zD=zemin(XD,9,4);const N=600;const gD=new THREE.InstancedMesh(new THREE.CylinderGeometry(.115,.115,.36,14),std("#6bbcf0",0,.4),N),gB=new THREE.InstancedMesh(new THREE.CylinderGeometry(.045,.1,.1,12),std("#1580bd",0,.5),N);gD.frustumCulled=gB.frustumCulled=false;const ob=new THREE.Object3D();
  for(let i=0;i<N;i++){const r=Math.floor(i/60),z=Math.floor((i%60)/20),x=i%20;ob.position.set(XD-3.1+x*.27,.19+r*.48,.27*(1-z));ob.updateMatrix();gD.setMatrixAt(i,ob.matrix);ob.position.y+=.23;ob.updateMatrix();gB.setMatrixAt(i,ob.matrix)}sc.add(gD,gB);
  const kD=kisiM({giy:"#e0452a"});kD.position.set(XD+3.0,0,.5);sc.add(kD);const DY=dyazi({boy:.75,renk:"#1580bd",gen:12});DY.position.set(XD-.4,5.45,0);sc.add(DY);
  // DUŞ (x=90): 6 ay × 30 gün
  const XS=90;const zS=zemin(XS,9,3);const kS=kisiM({giy:"#f2c46b",pan:"#1580bd"});kS.scale.setScalar(1.6);kS.position.set(XS-2.3,0,0);sc.add(kS);
  const bor=std("#9aa3b5",.6,.3);[[V3(XS-3.5,0,-.3),V3(XS-3.5,4.3,-.3)],[V3(XS-3.5,4.3,-.3),V3(XS-2.3,4.3,0)]].forEach(([a,b])=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.07,.07,1,12),bor);segAyar(m,a,b);sc.add(m)});const bas_=new THREE.Mesh(new THREE.CylinderGeometry(.12,.5,.25,28),bor);bas_.position.set(XS-2.3,4.15,0);sc.add(bas_);
  const NS=70;const sSu=new THREE.InstancedMesh(new THREE.CylinderGeometry(.018,.018,.22,6),bas("#1580bd"),NS);sSu.frustumCulled=false;sc.add(sSu);
  const gr=(h,z)=>{const m=new THREE.InstancedMesh(new THREE.BoxGeometry(.17,.12,.04),std(h,0,.6),180);m.frustumCulled=false;for(let i=0;i<180;i++){const a=Math.floor(i/30),g=i%30;ob.rotation.set(0,0,0);ob.position.set(XS-.35+a*.62+(g%2)*.2,4.2-Math.floor(g/2)*.24,z);ob.updateMatrix();m.setMatrixAt(i,ob.matrix)}sc.add(m);return m};
  gr("#d5d9e0",0);const gM=gr("#1580bd",.05);const aYs=[1,2,3,4,5,6].map(i=>{const m=yazi(i+". AY",{boy:.24,renk:"#5a6170"});m.position.set(XS-.25+(i-1)*.62,.45,0);sc.add(m);return m});const SY=dyazi({boy:.72,renk:"#1580bd",gen:9});SY.position.set(XS+1.35,4.9,0);sc.add(SY);
  // SICAK (x=120): 3 buzdolabı
  const XB=120;const zB=zemin(XB,9,3);const bd=[0,1,2].map(i=>{const d=dolapM();d.position.set(XB-.7+i*1.55,0,0);sc.add(d);return d});const sd=new THREE.Mesh(damlaGeo(.75),std("#e0452a",0,.35));sd.position.set(XB-2.8,1.3,0);sc.add(sd);
  const bh=[0,1,2].map(i=>{const ps=[];for(let j=0;j<=20;j++)ps.push(V3(Math.sin(j*.45)*.12,j*.06,0));const l=cizgi(ps,"#e0452a",1);l.position.set(XB-3.2+i*.4,3.0,0);sc.add(l);return l});const EY=dyazi({boy:.85,renk:"#de8400",gen:11});EY.position.set(XB+.8,4.4,0);sc.add(EY);const eT=yazi("=",{boy:.8,renk:"#16213a"});eT.position.set(XB-1.65,1.6,0);sc.add(eT);
  // CONTA (x=150): açılmış musluk
  const XC=150;const mt=std("#b8c0cc",.75,.25);const gv=new THREE.Mesh(new THREE.CylinderGeometry(.85,.85,1.5,40),mt);gv.position.set(XC,.85,0);sc.add(gv);const yat=[-1,1].map(s=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.42,.42,1.5,28),mt);m.rotation.z=PI/2;m.position.set(XC+s*1.4,.7,0);sc.add(m);return m});
  const con=new THREE.Mesh(new THREE.TorusGeometry(.5,.19,18,48),std("#3a4152",0,.8));con.rotation.x=PI/2;sc.add(con);const mil=new THREE.Group();const a1=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,.5,32),mt),a2=new THREE.Mesh(new THREE.CylinderGeometry(.16,.16,1.0,20),mt),a3=new THREE.Mesh(new THREE.CylinderGeometry(.13,.13,2.2,16),std("#e0452a",.1,.4));a2.position.y=.7;a3.position.y=1.25;a3.rotation.z=PI/2;mil.add(a1,a2,a3);sc.add(mil);
  const cY=yazi("← CONTA",{boy:.55,renk:"#e0452a"});sc.add(cY);
  const P={ana:{t:V3(.35,2.9,0),d:21,w:PI/2-.12,p:.1,ky:.1},kup:{t:V3(XK,1.8,0),d:19,w:PI/2-.25,p:.14,ky:.1},dam:{t:V3(XD,2.8,0),d:20.5,w:PI/2-.22,p:.12,ky:.1},dus:{t:V3(XS,2.6,0),d:20,w:PI/2,p:.06,ky:.1},buz:{t:V3(XB,2.3,0),d:19,w:PI/2-.1,p:.08,ky:.1},con:{t:V3(XC,2.2,0),d:18.5,w:PI/2-.15,p:.42,ky:.1}};
  const MP={yil:"kup",kup:"kup",damacana:"dam",dus:"dus",sicak:"buz",conta:"con"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.08,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ana=["soru","gun","litre","son"].includes(mod);
    const lt=mod==="litre";[zA,duv,mu,dm].forEach(x=>x.visible=ana);kova.visible=ana&&!lt;dA.visible=dB.visible=dY.visible=dY2.visible=lt;
    const sev=mod==="soru"?.12+.1*u:mod==="gun"?.22+.5*u:1;kova.dol(sev);if(lt){const k=sm(.1,.75,u)*1.63;dA.dol(cl(k));dB.dol(cl(k-1));dY.material.opacity=sm(.4,.55,u);dY2.material.opacity=sm(.7,.85,u)}
    const yu=lt?Math.max(.1,cl(sm(.1,.75,u)*1.63)*1.68):sev*1.44;const f=t%1;const y0=3.9;if(f<.45){dm.scale.setScalar(.25+.75*f/.45);dm.position.set(.1,y0-.1*f/.45,0)}else{const q=(f-.45)/.4;dm.scale.setScalar(1);dm.position.set(.1,lerp(y0-.1,(lt?2.3:yu+.1),cl(q)*cl(q)),0);if(q>1)dm.visible=false}
    hal.forEach((l,i)=>{const h=((t+.15-i*.12)%1);const v=ana&&!lt&&h>0&&h<.6;l.visible=v;l.position.set(.1,yu+.05,0);l.scale.setScalar(.1+h*1.3);l.material.opacity=1-h/.6});
    qY.visible=mod==="soru";qY.material.opacity=sm(.35,.55,u);const gv_=mod==="gun";kd.visible=kdY.visible=sY.visible=sY2.visible=gv_;if(gv_){const k=sm(.08,.8,u);kd.ibre(k*2*PI);sY.position.set(2.5,2.9,0);sY2.position.set(2.5,2.3,0);sY.set(fmt(86400*k))}nY.visible=mod==="son";nY.material.opacity=sm(.1,.25,u);
    // küp
    const kv=mod==="yil"||mod==="kup";[zK,ks,kY].forEach(x=>x.visible=kv);oK.visible=mod==="kup";oK.ilerle(sm(.1,.4,u));const kk=mod==="yil"?sm(.08,.75,u)*11:11;kup.forEach((m,i)=>{const g=eob(cl(kk-i));m.visible=kv&&g>.01;m.scale.setScalar(Math.max(.01,g))});kY.set(mod==="yil"?fmt(kk*1000)+" L":"11 × 1 M³");
    // damacana
    const dv=mod==="damacana";[zD,gD,gB,kD,DY].forEach(x=>x.visible=dv);if(dv){const n=Math.round(600*sm(.05,.75,u));gD.count=gB.count=n;DY.set("≈ "+fmt(n)+" ADET")}
    // duş
    const sv=mod==="dus";sSu.visible=sv;if(sv){for(let i=0;i<NS;i++){const a=i*2.4,r=.42*Math.sqrt((i+.5)/NS),q=(t*1.6+i*.618)%1;ob.rotation.set(0,0,0);ob.position.set(XS-2.3+Math.cos(a)*r,lerp(3.95,.15,q),.1+Math.sin(a)*r);ob.updateMatrix();sSu.setMatrixAt(i,ob.matrix)}sSu.instanceMatrix.needsUpdate=true;const n=Math.round(180*sm(.08,.7,u));gM.count=n;SY.set("> "+n+" DUŞ");kS.rotation.y=Math.sin(t)*.3}
    // sıcak
    const bv=mod==="sicak";if(bv){const k=sm(.08,.5,u);EY.set("≈ "+fmt(Math.round(530*k/10)*10)+" kWh");bd.forEach((m,i)=>{const g=eob(sm(.5+i*.12,.62+i*.12,u));m.visible=g>.01;m.scale.setScalar(Math.max(.01,1.35*g))});eT.visible=u>.48;bh.forEach((l,i)=>{l.position.y=3.0+((t*.6+i/3)%1)*.5;l.material.opacity=1-((t*.6+i/3)%1)});sd.scale.setScalar(1+.04*Math.sin(t*5))}
    // conta
    const cv=mod==="conta";mil.visible=con.visible=cY.visible=gv.visible=cv;yat.forEach(m=>m.visible=cv);if(cv){const k=eio(sm(.1,.5,u));mil.position.set(XC,1.7+k*1.75,0);con.position.set(XC,1.5+k*.85,0);con.material.color=L(u>.5?"#e0452a":"#3a4152");cY.position.set(XC+2.1,2.35,.3);cY.material.opacity=sm(.45,.6,u)}
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>20?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= MARSPANEL: aynı güneş paneli Mars'ta kaç vat üretir ================= */
function landerM(){const g=new THREE.Group();const alt=std("#d9a441",.4,.45),gri=std("#c9ced8",.3,.5);
  const gv=new THREE.Mesh(new THREE.CylinderGeometry(.85,.85,.38,6),alt);gv.position.y=.95;g.add(gv);const ust=new THREE.Mesh(new THREE.CylinderGeometry(.8,.8,.06,6),gri);ust.position.y=1.17;g.add(ust);
  [0,1,2].forEach(i=>{const a=i/3*2*PI+PI/6;const b=new THREE.Mesh(new THREE.CylinderGeometry(.05,.05,1,8),gri);segAyar(b,V3(Math.cos(a)*.55,.85,Math.sin(a)*.55),V3(Math.cos(a)*.95,.05,Math.sin(a)*.95));g.add(b);
    const ay=new THREE.Mesh(new THREE.CylinderGeometry(.14,.16,.06,12),gri);ay.position.set(Math.cos(a)*.95,.03,Math.sin(a)*.95);g.add(ay)});
  const kub=new THREE.Mesh(new THREE.SphereGeometry(.28,20,12,0,2*PI,0,PI/2),std("#eef1f6",.2,.4));kub.position.set(0,1.2,.35);g.add(kub);
  const kol=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,1,8),gri);segAyar(kol,V3(.2,1.2,.4),V3(.45,1.7,.95));g.add(kol);
  const pan=[],toz=[];[-1,1].forEach(s=>{const p=new THREE.Group();p.position.set(s*1.95,1.02,0);g.add(p);const d=new THREE.Mesh(new THREE.CylinderGeometry(1.1,1.1,.05,10),std("#1a2c5c",.3,.35));p.add(d);
    for(let i=0;i<10;i++){const a=i/10*2*PI;p.add(cizgi([V3(0,.03,0),V3(Math.cos(a)*1.06,.03,Math.sin(a)*1.06)],"#b9c2d0",1))}
    const tz=new THREE.Mesh(new THREE.CylinderGeometry(1.1,1.1,.01,10),new THREE.MeshLambertMaterial({color:L("#c98a55"),transparent:true,opacity:0,depthWrite:false}));tz.position.y=.035;tz.userData.kabuk=1;p.add(tz);
    const bag=new THREE.Mesh(new THREE.BoxGeometry(.5,.06,.12),gri);bag.position.x=-s*1.05;p.add(bag);pan.push(d);toz.push(tz)});
  g.pan=pan;g.toz=toz;return g}
function blenderM(){const g=new THREE.Group();const ta=new THREE.Mesh(new THREE.BoxGeometry(.7,.45,.6),std("#e0452a",0,.5));ta.position.y=.23;g.add(ta);
  const kv=new THREE.Mesh(new THREE.CylinderGeometry(.34,.24,1.0,16,1,true),new THREE.MeshStandardMaterial({color:L("#ffffff"),transparent:true,opacity:.35,side:THREE.DoubleSide,depthWrite:false}));kv.position.y=.95;g.add(kv);
  const ic=new THREE.Mesh(new THREE.CylinderGeometry(.3,.22,.55,16),std("#f2c46b",0,.6));ic.position.y=.75;ic.userData.kabuk=1;g.add(ic);const kp=new THREE.Mesh(new THREE.CylinderGeometry(.36,.36,.08,16),std("#1b2233"));kp.position.y=1.48;g.add(kp);
  const bt=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,.04,12),std("#1b2233"));bt.rotation.x=PI/2;bt.position.set(0,.25,.31);g.add(bt);g.ic=ic;return g}
S.marspanel=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);isik(sc,"#ffffff",2.2,"#6FE3FF",1.2);
  const f0=v=>Math.round(v).toLocaleString("tr-TR");const mTex=marsTex();const marsK=r=>new THREE.Mesh(new THREE.SphereGeometry(r,48,32),new THREE.MeshStandardMaterial({map:mTex,roughness:.95,metalness:0}));
  const minip=()=>{const p=new THREE.Group();const y=new THREE.Mesh(new THREE.BoxGeometry(.62,.42,.04),std("#1a2c5c",.3,.35));p.add(y);for(let i=1;i<4;i++)p.add(cizgi([V3(-.31+i*.155,-.21,.025),V3(-.31+i*.155,.21,.025)],"#b9c2d0",1));const ay=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,.35,8),std("#9aa3b5"));ay.position.y=-.36;p.add(ay);return p};
  // ANA (x=0): Güneş altta, Dünya ve Mars yukarıda (ölçeksiz)
  const GA=new THREE.Group();sc.add(GA);const DY=2.6,MY=DY*1.52;const gn=gunes(.7);GA.add(gn);
  const yay=(r,h)=>{const ps=[];for(let i=0;i<=60;i++){const a=PI/2-.42+i/60*.84;ps.push(V3(Math.cos(a)*r,Math.sin(a)*r,0))}return cizgi(ps,h,.7,.12)};GA.add(yay(DY,"#1580bd"),yay(MY,"#e0452a"));
  const dn=dunya(.32);dn.position.set(0,DY,0);GA.add(dn);const ma=marsK(.27);ma.position.set(0,MY,0);GA.add(ma);
  const pD=minip();pD.scale.setScalar(.75);pD.position.set(.75,DY,0);GA.add(pD);const pM=minip();pM.scale.setScalar(.75);pM.position.set(.75,MY,0);GA.add(pM);
  const dT=yazi("1.800 W",{boy:.34,renk:"#1580bd"});dT.position.set(1.75,DY,0);GA.add(dT);const mT=yazi("? W",{boy:.5,renk:"#e0452a"});mT.position.set(1.55,MY,0);GA.add(mT);
  const dA=yazi("DÜNYA",{boy:.3,renk:"#1580bd"});dA.position.set(-.85,DY,0);GA.add(dA);const mA=yazi("MARS",{boy:.3,renk:"#e0452a"});mA.position.set(-.75,MY,0);GA.add(mA);
  const o1=olcu(V3(-1.7,0,0),V3(-1.7,DY,0),"1",  "#1580bd",{boy:.36,yer:V3(-.3,0,0)});const o2=olcu(V3(-2.4,0,0),V3(-2.4,MY,0),"1,52","#e0452a",{boy:.36,yer:V3(-.5,0,0)});GA.add(o1,o2);
  const NI=90;const isk=pts(NI,.16,false);GA.add(isk);const IP=isk.geometry.attributes.position.array,IC=isk.geometry.attributes.color.array;const ic0=new THREE.Color("#f0a020");for(let i=0;i<NI;i++)IC.set([ic0.r,ic0.g,ic0.b],i*3);
  // KARE (x=30): ters kare kuralı, aynı ışık daha geniş alana
  const XK=30;const GK=new THREE.Group();sc.add(GK);const gk=gunes(.45);gk.position.set(XK,0,0);GK.add(gk);const K1=2.4,K2=K1*1.52,S1=1.2,S2=S1*1.52;
  const kare=(y,s,h)=>{const g=new THREE.Group();g.position.set(XK,y,0);const m=new THREE.Mesh(new THREE.BoxGeometry(s,.03,s),new THREE.MeshLambertMaterial({color:L(h),transparent:true,opacity:.55,depthWrite:false}));g.add(m);
    const ps=[V3(-s/2,0,-s/2),V3(s/2,0,-s/2),V3(s/2,0,s/2),V3(-s/2,0,s/2),V3(-s/2,0,-s/2)];g.add(cizgi(ps,"#16213a",1));GK.add(g);return g};
  const q1=kare(K1,S1,"#7fc3f0"),q2=kare(K2,S2,"#f3a58f");const ic2=[];for(let i=1;i<3;i++){const a=-S2/2+i*S2/3;ic2.push(cizgi([V3(a,.02,-S2/2),V3(a,.02,S2/2)],"#e0452a",.8),cizgi([V3(-S2/2,.02,a),V3(S2/2,.02,a)],"#e0452a",.8))}ic2.forEach(l=>q2.add(l));
  const fr=[[-1,-1],[1,-1],[1,1],[-1,1]].map(([a,b])=>{const l=cizgi([V3(XK,0,0),V3(XK+a*S2/2,K2,b*S2/2)],"#f0a020",.8,.08);GK.add(l);return l});
  const kn=[];for(let i=0;i<9;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.07,10,8),bas("#f0a020"));GK.add(m);kn.push(m)}
  const k1Y=yazi("DÜNYA · 1 ×",{boy:.32,renk:"#1580bd"});k1Y.position.set(XK+1.55,K1,0);const k2Y=yazi("MARS · 2,3 ×",{boy:.32,renk:"#e0452a"});k2Y.position.set(XK+1.9,K2+.1,0);GK.add(k1Y,k2Y);
  // SÜTUN (x=60): W/m² — Dünya 1.361 / Mars 586, su ısıtıcısı çizgisi 2.000 W
  const XS=60;const GS=new THREE.Group();sc.add(GS);const SK=2.5/2000;const taban=cizgi([V3(XS-2.2,0,0),V3(XS+2.2,0,0)],"#16213a",1);GS.add(taban);
  const sut=(x,h)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1.0,1,.6),std(h,0,.5));m.position.x=x;GS.add(m);return m};const sD=sut(XS-.8,"#f0a020"),sM=sut(XS+.8,"#e0452a");
  const sDy=dyazi({boy:.4,renk:"#de8400",gen:8}),sMy=dyazi({boy:.4,renk:"#e0452a",gen:8});GS.add(sDy,sMy);
  const dn2=dunya(.36);dn2.position.set(XS-.8,.4,.75);const ma2=marsK(.3);ma2.position.set(XS+.8,.35,.75);GS.add(dn2,ma2);
  const ks=cizgi([V3(XS-2.0,2000*SK,0),V3(XS+2.0,2000*SK,0)],"#1580bd",1,.1);GS.add(ks);const ksY=yazi("SU ISITICISI · 2.000 W",{boy:.3,renk:"#1580bd"});ksY.position.set(XS,2000*SK+.28,0);GS.add(ksY);
  const yzY=yazi("%43",{boy:.75,renk:"#e0452a"});yzY.position.set(XS+.8,1.85,0);GS.add(yzY);
  // INSIGHT (x=90): Mars yüzeyinde iniş aracı
  const XI=90;const GI=new THREE.Group();sc.add(GI);const zem=new THREE.Mesh(new THREE.CylinderGeometry(6,6,.1,48),std("#b85a30",0,.95));zem.position.set(XI,-.05,0);zem.userData.kabuk=1;GI.add(zem);
  for(let i=0;i<14;i++){const r=.15+rnd()*.35;const k=new THREE.Mesh(new THREE.DodecahedronGeometry(r,0),std("#a8522c",0,.9));k.position.set(XI+(rnd()-.5)*9,r*.4,-1.5-rnd()*3);k.rotation.set(rnd()*3,rnd()*3,0);GI.add(k)}
  const ld=landerM();ld.position.set(XI,0,0);GI.add(ld);const bl=blenderM();bl.scale.setScalar(.8);bl.position.set(XI+2.3,0,2.3);GI.add(bl);const blY=yazi("BLENDER",{boy:.26,renk:"#e0452a"});blY.position.set(XI+2.3,1.55,2.3);GI.add(blY);
  const gs=gunes(.45);GI.add(gs);const wY=dyazi({boy:.62,renk:"#de8400",gen:11});wY.position.set(XI,2.85,0);GI.add(wY);const w2Y=dyazi({boy:.36,renk:"#5a6170",gen:16});w2Y.position.set(XI,2.4,0);GI.add(w2Y);
  const NT=160;const tz=pts(NT,.09,false);GI.add(tz);const TP=tz.geometry.attributes.position.array,TC=tz.geometry.attributes.color.array;const tc0=new THREE.Color("#b5651d");for(let i=0;i<NT;i++)TC.set([tc0.r,tc0.g,tc0.b],i*3);
  const A={ana:{t:V3(.1,1.7,0),d:17.5,w:PI/2,p:.05,ky:.1},kare:{t:V3(XK,1.9,0),d:13,w:PI/2-.35,p:.42,ky:.1},sut:{t:V3(XS,1.55,0),d:11.5,w:PI/2,p:.08,ky:.1},ins:{t:V3(XI,2.0,0),d:16,w:PI/2-.12,p:.22,ky:.1}};
  const MP={soru:"ana",uzak:"ana",kare:"kare",dunya:"sut",mars:"sut",insight:"ins",gun:"ins",toz:"ins",son:"ins"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.06,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ana";GA.visible=ar==="ana";GK.visible=ar==="kare";GS.visible=ar==="sut";GI.visible=ar==="ins";
    // ana
    if(GA.visible){gn.ayar(t,1);dn.ayar(t);ma.rotation.y=t*.1;mT.material.opacity=mod==="soru"?sm(.3,.5,u):0;dT.material.opacity=mod==="soru"?sm(.1,.3,u):0;
      const ov=mod==="uzak";o1.visible=o2.visible=ov;o1.ilerle(ov?sm(.05,.4,u):0);o2.ilerle(ov?sm(.25,.65,u):0);
      for(let i=0;i<NI;i++){const a=PI/2-.4+(i*.618%1)*.8,q=(t*.35+i*.137)%1,r=.7+q*(MY+.3);IP.set([Math.cos(a)*r,Math.sin(a)*r,0],i*3)}isk.geometry.attributes.position.needsUpdate=true}
    // kare
    if(GK.visible){gk.ayar(t,1);const fk=sm(.0,.3,u);fr.forEach(l=>l.ilerle(fk));const k2=sm(.45,.8,u);kn.forEach((m,i)=>{const gx=(i%3-1)/3,gz=(Math.floor(i/3)-1)/3;const a=V3(XK+gx*S1,K1+.04,gz*S1),b=V3(XK+gx*S2,K2+.04,gz*S2);const q=((t*.5+i*.11)%1);
        m.position.copy(k2>0?a.clone().lerp(b,k2):V3(XK,0,0).lerp(a,eo(sm(.1,.4,u))))});k1Y.material.opacity=sm(.3,.45,u);k2Y.material.opacity=sm(.6,.8,u);ic2.forEach(l=>l.material.opacity=.8*sm(.6,.8,u))}
    // sütun
    if(GS.visible){dn2.ayar(t);ma2.rotation.y=t*.1;const dk=mod==="dunya"?eio(sm(.1,.6,u)):1,mk=mod==="mars"?eio(sm(.05,.5,u)):0;
      const hD=Math.max(.001,1361*SK*dk),hM=Math.max(.001,586*SK*mk);sD.scale.y=hD;sD.position.y=hD/2;sM.scale.y=hM;sM.position.y=hM/2;sM.visible=mod==="mars";sMy.visible=mod==="mars";
      sDy.set(f0(1361*dk)+" W");sDy.position.set(XS-.8,hD+.35,0);sMy.set(f0(586*mk)+" W");sMy.position.set(XS+.8,hM+.35,0);ks.material.opacity=ksY.material.opacity=mod==="dunya"?sm(.6,.75,u):.35;yzY.visible=mod==="mars";yzY.material.opacity=sm(.6,.75,u)}
    // insight
    if(GI.visible){const gu=mod==="gun"?sm(.05,.85,u):.16;const ga=PI*(.12+.76*gu);gs.position.set(XI-Math.cos(ga)*4.6,.8+Math.sin(ga)*2.2,-7);gs.ayar(t,1);
      const tk=mod==="toz"?eio(sm(.1,.7,u)):0;ld.toz.forEach(m=>m.material.opacity=.85*tk);bl.ic.rotation.y=t*8;bl.visible=blY.visible=mod==="insight"||mod==="son";
      tz.visible=mod==="toz";if(tz.visible){for(let i=0;i<NT;i++){const s=i%2?1:-1,q=(t*.45+i*.093)%1;IPt(i,XI+s*1.95+Math.cos(i*2.4)*(.2+.85*((i*.37)%1)),1.07+(1-q)*3.2,Math.sin(i*2.4)*(.2+.85*((i*.53)%1)))}tz.geometry.attributes.position.needsUpdate=true}
      if(mod==="insight"){wY.set("600–700 W");w2Y.set("DÜNYADA 1.800 W");wY.material.opacity=sm(.25,.4,u)}
      else if(mod==="gun"){wY.set("≈ "+f0(Math.round(5000*eo(sm(.05,.85,u))/10)*10)+" Wh");w2Y.set("1 MARS GÜNÜ");wY.material.opacity=1}
      else if(mod==="toz"){wY.set("≈ "+f0(Math.round(lerp(5000,500,eio(sm(.15,.75,u)))/10)*10)+" Wh");w2Y.set("TOZLU · ÷ 10");wY.material.opacity=1}
      else{wY.set("≈ ⅓ · 600–700 W");w2Y.set("DÜNYADA 1.800 W");wY.material.opacity=sm(.05,.2,u)}}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}};
  function IPt(i,x,y,z){TP[i*3]=x;TP[i*3+1]=y;TP[i*3+2]=z}};

/* ================= BUHAR: su ısıtıcısı kapanmasa 1 L suyu kaç dakikada buhar yapar ================= */
S.buhar=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");
  // ANA (x=0): cam su ısıtıcısı
  const ks=new THREE.Group();sc.add(ks);const KR=.62,KH=1.55;
  const tab=new THREE.Mesh(new THREE.CylinderGeometry(KR+.12,KR+.16,.18,32),std("#1b2233",.3,.5));tab.position.y=.09;ks.add(tab);
  const alt_=new THREE.Mesh(new THREE.CylinderGeometry(KR+.02,KR+.05,.16,32),std("#eef1f6",.3,.4));alt_.position.y=.26;ks.add(alt_);
  const cm=new THREE.Mesh(new THREE.CylinderGeometry(KR*.92,KR,KH,32,1,true),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.22,depthWrite:false,side:THREE.DoubleSide}));cm.position.y=.34+KH/2;ks.add(cm);
  const kp=new THREE.Mesh(new THREE.CylinderGeometry(KR*.95,KR*.92,.14,32),std("#eef1f6",.3,.4));kp.position.y=.34+KH+.07;ks.add(kp);const tut=new THREE.Mesh(new THREE.SphereGeometry(.09,12,8),std("#1b2233"));tut.position.y=.34+KH+.18;ks.add(tut);
  const sap=new THREE.Mesh(new THREE.TorusGeometry(.5,.07,10,24,PI),std("#1b2233",.2,.5));sap.position.set(-KR-.05,.34+KH/2+.05,0);sap.rotation.z=PI/2;ks.add(sap);
  const ag=new THREE.Mesh(new THREE.ConeGeometry(.16,.4,16,1,true),std("#eef1f6",.3,.4,{side:THREE.DoubleSide}));ag.position.set(KR+.08,.34+KH-.12,0);ag.rotation.z=-PI/2-.5;ks.add(ag);
  const suM=new THREE.MeshBasicMaterial({color:L("#6fb6e8"),transparent:true,opacity:.62,depthWrite:false});const su=new THREE.Mesh(new THREE.CylinderGeometry(KR*.9,KR*.97,1,32),suM);su.userData.kabuk=1;ks.add(su);
  const sut=cizgi(Array.from({length:49},(_,i)=>{const a=i/48*2*PI;return V3(Math.cos(a)*KR*.93,0,Math.sin(a)*KR*.93)}),"#1580bd",1);ks.add(sut);
  const kab=[];for(let i=0;i<30;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.035+rnd()*.03,8,6),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.9,depthWrite:false}));b.userData.kabuk=1;b.userData.f=[rnd()*2*PI,rnd()*.45,rnd()];ks.add(b);kab.push(b)}
  const buh=[];for(let i=0;i<18;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.14,12,8),new THREE.MeshBasicMaterial({color:L("#c9ccd3"),transparent:true,opacity:.5,depthWrite:false}));b.userData.kabuk=1;sc.add(b);buh.push(b)}
  // su molekülleri (H₂O): buharla ayrılıp yükselir
  const mol=[];for(let i=0;i<10;i++){const g=new THREE.Group();const O=new THREE.Mesh(new THREE.SphereGeometry(.1,12,8),std("#e0452a",0,.5));g.add(O);[-1,1].forEach(s=>{const h=new THREE.Mesh(new THREE.SphereGeometry(.065,10,8),std("#f7f8fa",0,.5));h.position.set(s*.1,.07,0);g.add(h)});sc.add(g);mol.push(g)}
  const lY=yazi("1 LİTRE SU",{boy:.3,renk:"#1580bd"});lY.position.set(0,2.45,0);sc.add(lY);const qY=yazi("? DK",{boy:.75,renk:"#e0452a"});qY.position.set(1.75,2.75,0);sc.add(qY);
  // termometre
  const TX=-1.45,TH=2.2;const tc=new THREE.Mesh(new THREE.CylinderGeometry(.12,.12,TH,16),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.5,depthWrite:false}));tc.position.set(TX,.35+TH/2,0);sc.add(tc);
  const tk=new THREE.Mesh(new THREE.SphereGeometry(.2,16,12),std("#e0452a",0,.5));tk.position.set(TX,.25,0);sc.add(tk);
  const td=new THREE.Mesh(new THREE.CylinderGeometry(.075,.075,1,12),std("#e0452a",0,.5));sc.add(td);const tS=dyazi({boy:.36,renk:"#e0452a",gen:7});tS.position.set(TX,.35+TH+.35,0);sc.add(tS);
  [20,100].forEach(v=>{const y=.35+TH*v/105;sc.add(cizgi([V3(TX+.14,y,0),V3(TX+.3,y,0)],"#16213a",1))});
  const th=[];for(let i=0;i<2;i++){const ps=[];for(let j=0;j<=40;j++){const a=j/40*2*PI;ps.push(V3(TX+Math.cos(a)*.42,.35+TH*100/105+Math.sin(a)*.42,.05))}const l=cizgi(ps,"#e0452a",1);sc.add(l);th.push(l)}
  // Wh sütunları (93 / 627)
  const SK=2.6/627,WX1=1.45,WX2=2.25;const sut_=(x,h)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.4),std(h,0,.5));m.position.x=x;sc.add(m);return m};const w1=sut_(WX1,"#f0a020"),w2=sut_(WX2,"#e0452a");
  const w1Y=dyazi({boy:.3,renk:"#de8400",gen:7}),w2Y=dyazi({boy:.3,renk:"#e0452a",gen:7});sc.add(w1Y,w2Y);const katY=yazi("≈ 6,7 ×",{boy:.5,renk:"#e0452a"});katY.position.set(WX1-.05,1.35,.3);sc.add(katY);
  const jS=dyazi({boy:.4,renk:"#de8400",gen:12});jS.position.set(0,3.25,0);sc.add(jS);
  // KADRAN (x=-12): 20 dakikalık
  const CX=-12;const kr=new THREE.Group();kr.position.set(CX,1.6,0);sc.add(kr);kr.add(new THREE.Mesh(new THREE.CircleGeometry(1.1,64),bas("#ffffff")));
  const kc=[];for(let i=0;i<=96;i++){const a=i/96*2*PI;kc.push(V3(Math.cos(a)*1.1,Math.sin(a)*1.1,.01))}kr.add(cizgi(kc,"#16213a",1));
  for(let i=0;i<4;i++){const a=PI/2-i/4*2*PI;kr.add(cizgi([V3(Math.cos(a)*.88,Math.sin(a)*.88,.02),V3(Math.cos(a)*1.05,Math.sin(a)*1.05,.02)],"#16213a",1));const n=yazi(String(i?i*5:20),{boy:.22,renk:"#5a6170"});n.position.set(Math.cos(a)*.7,Math.sin(a)*.7,.03);kr.add(n)}
  const kd1=new THREE.Mesh(new THREE.CircleGeometry(.9,64,PI/2,.001),bas("#1580bd",{transparent:true,opacity:.75})),kd2=new THREE.Mesh(new THREE.CircleGeometry(.9,64,PI/2,.001),bas("#f0a020",{transparent:true,opacity:.7}));kd1.position.z=.016;kd2.position.z=.015;kr.add(kd1,kd2);
  const kib=new THREE.Mesh(new THREE.BoxGeometry(.05,.85,.02),bas("#e0452a"));kib.geometry.translate(0,.42,0);kib.position.z=.03;kr.add(kib);const kbt=new THREE.Mesh(new THREE.BoxGeometry(.26,.2,.1),std("#1b2233"));kbt.position.set(0,1.21,0);kr.add(kbt);
  const krS=dyazi({boy:.46,renk:"#e0452a",gen:10});krS.position.set(CX,.1,.2);sc.add(krS);
  const lg1=yazi("■ KAYNATMA",{boy:.22,renk:"#1580bd"}),lg2=yazi("■ BUHAR",{boy:.22,renk:"#de8400"});lg1.position.set(CX-1.25,2.95,.2);lg2.position.set(CX+1.25,2.95,.2);sc.add(lg1,lg2);
  const fanM=(m,a0,a1)=>{m.geometry.dispose();m.geometry=new THREE.CircleGeometry(.9,64,PI/2-a1*2*PI,Math.max(.001,(a1-a0)*2*PI))};
  // TELEFON (x=12): 33 telefon
  const PX=12;const tel=[];for(let i=0;i<33;i++){const et=ekranTex();const p=telefon({tex:et});p.scale.setScalar(.55);p.position.set(PX+(i%11-5)*.5,.55+(2-Math.floor(i/11))*.95,0);sc.add(p);p._k=-1;tel.push(p)}
  const pY=dyazi({boy:.46,renk:"#13a35a",gen:11});pY.position.set(PX,3.35,0);sc.add(pY);
  // BUZ (x=-24): buz küpü erir = su 0 → 80 °C
  const XB=-24;const buz=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshStandardMaterial({color:L("#bfe3f7"),transparent:true,opacity:.8,roughness:.15}));sc.add(buz);
  const bir=new THREE.Mesh(new THREE.CylinderGeometry(1,1,.03,32),new THREE.MeshBasicMaterial({color:L("#6fb6e8"),transparent:true,opacity:.6,depthWrite:false}));bir.userData.kabuk=1;bir.position.set(XB-1.5,.02,0);sc.add(bir);
  const bk=new THREE.Mesh(new THREE.CylinderGeometry(.55,.5,1.3,28,1,true),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.25,depthWrite:false,side:THREE.DoubleSide}));bk.position.set(XB+1.5,.65,0);sc.add(bk);
  const bsM=new THREE.MeshBasicMaterial({color:L("#6fb6e8"),transparent:true,opacity:.7,depthWrite:false});const bs=new THREE.Mesh(new THREE.CylinderGeometry(.5,.48,1.0,28),bsM);bs.userData.kabuk=1;bs.position.set(XB+1.5,.52,0);sc.add(bs);
  const eT=yazi("=",{boy:.8,renk:"#16213a"});eT.position.set(XB,.7,0);sc.add(eT);const b1Y=yazi("BUZU ERİT",{boy:.28,renk:"#1580bd"}),b2Y=dyazi({boy:.32,renk:"#e0452a",gen:9});b1Y.position.set(XB-1.5,2.0,0);b2Y.position.set(XB+1.5,2.0,0);sc.add(b1Y,b2Y);
  const b3Y=yazi("334 kJ",{boy:.36,renk:"#de8400"}),b4Y=yazi("334 kJ",{boy:.36,renk:"#de8400"});b3Y.position.set(XB-1.5,2.55,0);b4Y.position.set(XB+1.5,2.55,0);sc.add(b3Y,b4Y);const kgY=yazi("1 KG",{boy:.26,renk:"#5a6170"});kgY.position.set(XB,-.35,.4);sc.add(kgY);
  const P={ana:{t:V3(.4,1.5,0),d:14.5,w:PI/2-.08,p:.14,ky:.1},kat:{t:V3(1.0,1.55,0),d:13.5,w:PI/2-.12,p:.1,ky:.1},sab:{t:V3(-.5,1.6,0),d:11.5,w:PI/2+.1,p:.1,ky:.1},kad:{t:V3(CX,1.6,0),d:11.5,w:PI/2,p:.05,ky:.1},tel:{t:V3(PX,1.55,0),d:14,w:PI/2,p:.08,ky:.1},buz:{t:V3(XB,1.1,0),d:11.5,w:PI/2-.1,p:.18,ky:.1}};
  const MP={soru:"ana",isit:"ana",sure:"kad",buhar:"ana",telefon:"tel",kat:"kat",sabit:"sab",buz:"buz",son:"kad"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",A=P[k];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    let T=100;if(mod==="isit")T=lerp(20,100,eio(sm(.15,.8,u)));const kay=T>=99&&mod!=="isit";
    td.scale.y=Math.max(.001,TH*T/105);td.position.set(TX,.35+TH*T/105/2,0);tS.set(Math.round(T)+" °C");th.forEach((l,i)=>{l.visible=mod==="sabit";const q=(t*.8+i*.5)%1;l.scale.setScalar(.6+q*.8);l.position.set(TX*(1-(.6+q*.8)),(.35+TH*100/105)*(1-(.6+q*.8)),0);l.material.opacity=(1-q)*sm(.05,.2,u)});
    // su seviyesi
    let sv=1;if(mod==="buhar")sv=lerp(1,.5,eio(sm(.1,.95,u)));else if(mod==="kat")sv=lerp(.5,.4,u);else if(mod==="sabit")sv=lerp(.4,.2,u);
    const sh_=KH*.78*sv;su.scale.y=sh_;su.position.y=.36+sh_/2;sut.position.y=.36+sh_+.002;suM.color=L("#6fb6e8").lerp(L("#f0a020"),.35*(T-20)/80);
    const yog=mod==="buhar"||mod==="sabit"?1:.6;kab.forEach(b=>{const[a,r,f]=b.userData.f;const y=((t*.9+f)%1);b.visible=kay;b.position.set(Math.cos(a)*r,.4+y*sh_,Math.sin(a)*r)});
    buh.forEach((b,i)=>{const q=((t*.4+i/buh.length)%1);b.visible=kay&&i<buh.length*yog;b.position.set(KR*.2+q*.8+Math.sin(t+i)*.15,.34+KH+.25+q*1.1,Math.cos(i*2.1)*.2);b.scale.setScalar(.6+q*1.5);b.material.opacity=.5*(1-q)});
    const mv=mod==="sabit"||mod==="buhar";mol.forEach((g,i)=>{g.visible=mv;if(!mv)return;const q=((t*.3+i/mol.length)%1);g.position.set(Math.cos(i*2.4)*.35+q*Math.cos(i*1.7)*.6,.36+sh_+q*1.5,Math.sin(i*2.4)*.3);g.rotation.set(t+i,t*.7+i,0)});
    lY.material.opacity=mod==="soru"||mod==="isit"?1:0;qY.visible=mod==="soru";qY.material.opacity=sm(.35,.55,u);
    // sütunlar
    const sv1=["isit","buhar","kat","sabit"].includes(mod),sv2=["buhar","kat","sabit"].includes(mod);const k1=mod==="isit"?eio(sm(.4,.9,u)):1,k2=mod==="buhar"?eio(sm(.4,.95,u)):1;
    w1.visible=w1Y.visible=sv1;w2.visible=w2Y.visible=sv2;const h1=Math.max(.001,93*SK*k1),h2=Math.max(.001,627*SK*k2);w1.scale.y=h1;w1.position.y=h1/2;w2.scale.y=h2;w2.position.y=h2/2;
    w1Y.set(Math.round(93*k1)+" Wh");w1Y.position.set(WX1,h1+.3,0);w2Y.set(Math.round(627*k2)+" Wh");w2Y.position.set(WX2,h2+.3,0);katY.visible=mod==="kat";katY.material.opacity=sm(.3,.5,u);
    jS.visible=mod==="buhar";if(jS.visible)jS.set(f0(2256*eo(sm(.25,.7,u)))+" kJ");
    // kadran
    const kv=mod==="sure"||mod==="son";if(kv){const a1=mod==="sure"?167/1200*eio(sm(.1,.75,u)):167/1200,a2=mod==="son"?lerp(167,1295,eio(sm(.05,.6,u)))/1200:167/1200;fanM(kd1,0,a1);fanM(kd2,a1,Math.max(a1,a2));kd2.visible=mod==="son";kib.rotation.z=-(mod==="son"?a2:a1)*2*PI;
      const sn=Math.round((mod==="son"?a2:a1)*1200);krS.set(mod==="son"?(sn>=1120?"≈ 19 DK":Math.floor(sn/60)+" DK "+(sn%60)+" SN"):Math.floor(sn/60)+" DK "+(sn%60)+" SN");lg2.visible=mod==="son"}
    // telefonlar
    if(mod==="telefon"){const n=33*eio(sm(.1,.85,u));tel.forEach((p,i)=>{const k=Math.round(cl(n-i)*20)/20;if(p._k!==k){p._k=k;p.ekran.ciz(k)}p.rotation.y=Math.sin(t*.6+i)*.12});pY.set(Math.min(33,Math.floor(n+.001))+" TELEFON")}
    // buz
    if(mod==="buz"){const k=eio(sm(.15,.8,u));buz.scale.set(1-.25*k,Math.max(.02,1-k),1-.25*k);buz.position.set(XB-1.5,(1-k)/2+.03,0);bir.scale.setScalar(.35+k*.9);const C=80*k;b2Y.set("0 → "+Math.round(C)+" °C");bsM.color=L("#6fb6e8").lerp(L("#f0a020"),.6*k);b3Y.material.opacity=b4Y.material.opacity=sm(.6,.8,u)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(on,0),B=poz(mod,u);const k=A.k!==B.k&&Math.abs(P[A.k].t.x-P[B.k].t.x)>5?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= GUNRUZ: Güneş rüzgârı Dünya'ya kaç günde gelir ================= */
S.gunruz=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);isik(sc,"#ffffff",2.2,"#6FE3FF",1.2);const f0=v=>Math.round(v).toLocaleString("tr-TR");
  // ANA (x=0): Güneş altta, Dünya üstte (ölçeksiz), arada akan rüzgâr parçacıkları
  const GA=new THREE.Group();sc.add(GA);const Y0=1.15,EY=5.2;const gn=gunes(1.0);GA.add(gn);const dn=dunya(.42);dn.position.set(0,EY,0);GA.add(dn);
  const dA=yazi("DÜNYA",{boy:.3,renk:"#1580bd"});dA.position.set(1.15,EY,0);GA.add(dA);const gA=yazi("GÜNEŞ",{boy:.3,renk:"#de8400"});gA.position.set(1.95,-.2,0);GA.add(gA);
  const olc=olcu(V3(-1.75,0,0),V3(-1.75,EY,0),"150 MİLYON KM","#de8400",{boy:.32,yer:V3(-.15,0,0)});olc.children[3].center.set(1,.5);GA.add(olc);
  const bow=[];for(let i=0;i<=40;i++){const a=PI*(1.08+i/40*.84);bow.push(V3(Math.cos(a)*.95,EY+Math.sin(a)*.8,0))}const bw=cizgi(bow,"#1580bd",.8);GA.add(bw);
  const NW=240;const rz=pts(NW,.24,false);GA.add(rz);const RP=rz.geometry.attributes.position.array,RC=rz.geometry.attributes.color.array;const W=[];for(let i=0;i<NW;i++)W.push([rnd(),rnd()*2-1,rnd()]);
  const isk=spr("#fff1a0",.7,0);GA.add(isk);const qY=yazi("? GÜN",{boy:.62,renk:"#e0452a"});qY.position.set(1.45,EY-.55,0);GA.add(qY);
  const fr1=cizgi(Array.from({length:21},(_,i)=>V3(-1.2+i*.12,0,0)),"#e06a10",1);GA.add(fr1);const fr2=cizgi(Array.from({length:21},(_,i)=>V3(-1.2+i*.12,0,0)),"#e0452a",1);GA.add(fr2);
  const sY=dyazi({boy:.42,renk:"#e06a10",gen:11,sol:true}),s2Y=dyazi({boy:.42,renk:"#e0452a",gen:11,sol:true});GA.add(sY,s2Y);
  const cvY=yazi("≈ 4,3 GÜN",{boy:.7,renk:"#e0452a"});cvY.position.set(0,EY-1.45,0);GA.add(cvY);const ikY=yazi("IŞIK: 8 DK 20 SN",{boy:.3,renk:"#1580bd"});ikY.position.set(0,EY-2.1,0);GA.add(ikY);
  // HIZ (x=30): yatay akış + km/sn sayacı
  const XH=30;const GH=new THREE.Group();sc.add(GH);const gh=gunes(.6);gh.position.set(XH-2.0,1.5,0);GH.add(gh);const NH=160;const hz=pts(NH,.22,false);GH.add(hz);const HP=hz.geometry.attributes.position.array,HC=hz.geometry.attributes.color.array;
  const hY=dyazi({boy:.85,renk:"#e06a10",gen:10});hY.position.set(XH+.6,3.15,0);GH.add(hY);const h2Y=yazi("PROTON + ELEKTRON",{boy:.3,renk:"#5a6170"});h2Y.position.set(XH+.6,.1,0);GH.add(h2Y);
  // ANKARA (x=60): İstanbul–Ankara yolu, rüzgâr ≈ 1,1 sn'de geçer
  const XA=60;const GR=new THREE.Group();sc.add(GR);const yo=new THREE.Mesh(new THREE.BoxGeometry(5,.06,.5),std("#3a4152",0,.8));yo.position.set(XA,1.2,0);GR.add(yo);
  GR.add(cizgi(Array.from({length:2},(_,i)=>V3(XA-2.5+i*5,1.24,0)),"#ffffff",.9,.15));
  const iY=yazi("İSTANBUL",{boy:.3,renk:"#16213a"}),aY=yazi("ANKARA",{boy:.3,renk:"#16213a"});iY.position.set(XA-1.9,.7,0);aY.position.set(XA+2.0,.7,0);GR.add(iY,aY);
  const kmY=yazi("450 KM",{boy:.32,renk:"#5a6170"});kmY.position.set(XA,1.75,0);GR.add(kmY);const top=spr("#f0a020",.9,1);GR.add(top);const iz=[];for(let i=0;i<10;i++){const s=spr("#f0a020",.6-i*.04,0);GR.add(s);iz.push(s)}
  const snY=dyazi({boy:.75,renk:"#e06a10",gen:8});snY.position.set(XA,2.6,0);GR.add(snY);
  // UÇAK (x=90): 1 uçak vs 1.600 uçak ızgarası
  const XU=90;const GU=new THREE.Group();sc.add(GU);const ucak=()=>{const g=new THREE.Group();const gv=new THREE.Mesh(new THREE.CylinderGeometry(.09,.07,1.1,12),std("#eef1f6",.2,.4));gv.rotation.z=PI/2;g.add(gv);
    const kn=new THREE.Mesh(new THREE.BoxGeometry(.3,.03,1.1),std("#1580bd",.2,.5));g.add(kn);const ku=new THREE.Mesh(new THREE.BoxGeometry(.18,.3,.03),std("#1580bd",.2,.5));ku.position.set(-.48,.15,0);g.add(ku);return g};
  const uc=ucak();uc.position.set(XU-2.3,2.2,0);uc.scale.setScalar(.85);GU.add(uc);const ucY=yazi("UÇAK · 900 KM/SA",{boy:.26,renk:"#1580bd"});ucY.position.set(XU-2.3,1.5,0);GU.add(ucY);
  const NG=1600;const gr=pts(NG,.11,false);GU.add(gr);const GP=gr.geometry.attributes.position.array,GC=gr.geometry.attributes.color.array;for(let i=0;i<NG;i++){GP.set([XU-1.0+(i%40)*.07,.6+Math.floor(i/40)*.07,0],i*3)}gr.geometry.attributes.position.needsUpdate=true;
  const grY=dyazi({boy:.55,renk:"#e06a10",gen:9});grY.position.set(XU+.4,3.9,0);GU.add(grY);const g2Y=dyazi({boy:.32,renk:"#5a6170",gen:16});g2Y.position.set(XU+.4,.2,0);GU.add(g2Y);
  // KALKAN (x=120): Dünya + manyetik alan çizgileri, saptırılan parçacıklar
  const XK=120;const GK=new THREE.Group();sc.add(GK);const dk=dunya(.9);dk.position.set(XK,2,0);GK.add(dk);const KAL=[];
  [1.7,2.4,3.2].forEach(Lv=>{[1,-1].forEach(s=>{const ps=[];for(let i=0;i<=50;i++){const la=-PI/2+.25+i/50*(PI-.5);const r=Lv*Math.cos(la)**2;ps.push(V3(Math.max(.9,r)*Math.cos(la),r*Math.sin(la),0))}
    const l=cizgi(ps,"#1580bd",.7);l.position.set(XK,2,0);l.userData.s=s;GK.add(l);KAL.push(l)})});
  const NK=200;const kz=pts(NK,.15,false);GK.add(kz);const KP=kz.geometry.attributes.position.array,KC=kz.geometry.attributes.color.array;const KD=[];for(let i=0;i<NK;i++)KD.push([rnd(),(rnd()*2-1)*3.4]);
  const fY=yazi("MANYETİK FIRTINA ⚠",{boy:.36,renk:"#e0452a"});fY.position.set(XK,4.0,0);GK.add(fY);const kaY=yazi("MANYETİK KALKAN",{boy:.32,renk:"#1580bd"});kaY.position.set(XK,.25,0);GK.add(kaY);
  const oc=new THREE.Color("#f0a020"),kc=new THREE.Color("#e0452a");
  const A={ana:{t:V3(0,2.4,0),d:24,w:PI/2,p:.05,ky:.1},hiz:{t:V3(XH,1.8,0),d:13,w:PI/2,p:.05,ky:.1},ank:{t:V3(XA,1.6,0),d:12,w:PI/2-.08,p:.2,ky:.1},ucak:{t:V3(XU,2.3,0),d:14,w:PI/2,p:.04,ky:.1},kal:{t:V3(XK,2.2,0),d:14,w:PI/2,p:.05,ky:.1}};
  const MP={soru:"ana",hiz:"hiz",ankara:"ank",ucak:"ucak",mesafe:"ana",hesap:"ana",hizli:"ana",kalkan:"kal",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ana";GA.visible=ar==="ana";GH.visible=ar==="hiz";GR.visible=ar==="ank";GU.visible=ar==="ucak";GK.visible=ar==="kal";
    if(GA.visible){gn.ayar(t,1);dn.ayar(t);
      let fa=1,fb=-1;if(mod==="hesap")fa=eio(sm(.08,.88,u));else if(mod==="hizli"){fb=eio(sm(.08,.8,u));fa=fb*.5}
      const ya=lerp(Y0,EY-.85,fa),yb=fb>=0?lerp(Y0,EY-.85,fb):-9,yMax=Math.max(ya,yb);const on=mod==="hesap"||mod==="hizli";
      for(let i=0;i<NW;i++){const[ph,xs,sp]=W[i];const hiz=(mod==="hizli"&&i%2)?.32:.16;const q=(t*hiz*(1+sp*.3)+ph)%1;let y=Y0+q*(EY-.9-Y0);const lim=on?((mod==="hizli"&&i%2)?yb:ya):99;
        const gor=y<lim;const x=xs*(.35+q*.7);RP.set([gor?x:0,gor?y:-50,Math.cos(i)*.2],i*3);const cc=(mod==="hizli"&&i%2)?kc:oc;RC.set([cc.r,cc.g,cc.b],i*3)}rz.geometry.attributes.position.needsUpdate=true;rz.geometry.attributes.color.needsUpdate=true;
      fr1.visible=sY.visible=on;fr1.position.y=ya;sY.position.set(1.0,ya,0);fr2.visible=s2Y.visible=mod==="hizli";fr2.position.y=yb;s2Y.position.set(1.0,yb,0);
      if(mod==="hesap"){const sn=375000*fa;sY.set(fa>.995?"≈ 4,3 GÜN":f0(Math.round(sn/1000)*1000)+" SN")}
      if(mod==="hizli"){sY.set("400 KM/SN");s2Y.set(fb>.995?"800 · ≈ 2,2 GÜN":"800 KM/SN")}
      const ip=mod==="soru"||mod==="son";isk.material.opacity=ip?1:0;if(ip){const q=(t*.9)%1;isk.position.set(0,lerp(Y0,EY-.45,q),0);isk.scale.setScalar(.7*(1-q*.4))}
      qY.visible=mod==="soru";qY.material.opacity=sm(.3,.5,u);const ov=mod==="mesafe"||mod==="hesap"||mod==="hizli";olc.visible=ov||mod==="son";olc.ilerle(mod==="mesafe"?sm(.05,.7,u):1);
      bw.material.opacity=.8;cvY.visible=ikY.visible=mod==="son";cvY.material.opacity=sm(.05,.25,u);ikY.material.opacity=sm(.35,.55,u)}
    if(GH.visible){gh.ayar(t,1);for(let i=0;i<NH;i++){const q=(t*.7+i*.618)%1;HP.set([XH-2.1+q*5.6,1.5+Math.sin(i*2.3)*(.25+q*.9),Math.cos(i*1.7)*.4],i*3);HC.set([oc.r,oc.g,oc.b],i*3)}hz.geometry.attributes.position.needsUpdate=true;hz.geometry.attributes.color.needsUpdate=true;
      hY.set(f0(400*eo(sm(.15,.6,u)))+" KM/SN");h2Y.material.opacity=sm(.55,.75,u)}
    if(GR.visible){const per=2.0,q=((o.pt)%per)/per,k=cl(q/.55);const x=XA-2.5+5*k;top.position.set(x,1.55,0);iz.forEach((s,i)=>{s.position.set(x-i*.18,1.55,0);s.material.opacity=k<1&&k>0?(1-i/10)*.7:0});snY.set((1.1*k).toFixed(1).replace(".",",")+" SN")}
    if(GU.visible){const n=NG*eio(sm(.25,.85,u));for(let i=0;i<NG;i++){const on=i<n;const cc=on?oc:new THREE.Color("#d4d8e0");GC.set([cc.r,cc.g,cc.b],i*3)}gr.geometry.attributes.color.needsUpdate=true;
      grY.set(f0(Math.min(1600,Math.round(n)))+" UÇAK");g2Y.set(f0(Math.round(900*n/10000)*10000)+" KM/SA");uc.position.y=2.2+Math.sin(t*1.5)*.06}
    if(GK.visible){dk.ayar(t);const sk=mod==="kalkan"?sm(.5,.8,u):0;KAL.forEach(l=>{l.scale.set(l.userData.s*(l.userData.s<0?1-.32*sk:1+.25*sk),1,1)});const rB=2.9*(1-.3*sk);
      for(let i=0;i<NK;i++){const[ph,y0]=KD[i];const hiz=.18*(1+sk*1.2);const q=(t*hiz+ph)%1;const x=-6+q*12;const ay=Math.abs(y0);const itm=Math.max(0,rB-ay)*sm(-rB-1.6,-rB+.3,x);const y=y0+Math.sign(y0||1)*itm*1.05;
        KP.set([XK+x,2+y,0],i*3);const cc=sk>.3?kc:oc;KC.set([cc.r,cc.g,cc.b],i*3)}kz.geometry.attributes.position.needsUpdate=true;kz.geometry.attributes.color.needsUpdate=true;
      fY.visible=sk>.05;fY.material.opacity=sk;kaY.visible=false}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ================= DEPO: 1 kWh için kaç ton su 100 m yukarı (pompaj depolamalı santral) ================= */
S.depo=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");
  const suM=()=>new THREE.MeshStandardMaterial({color:L("#3a9ae0"),transparent:true,opacity:.8,roughness:.2});
  // ANA (x=0): alt göl, tepe + üst göl, cebri boru, santral binası
  const GA=new THREE.Group();sc.add(GA);const H=3.0;
  const sh=new THREE.Shape();sh.moveTo(-.2,0);sh.lineTo(2.9,0);sh.lineTo(2.6,H-.1);sh.lineTo(.6,H-.1);sh.lineTo(-.2,0);const tp=new THREE.Mesh(new THREE.ExtrudeGeometry(sh,{depth:2.2,bevelEnabled:false}),std("#8fbf6a",0,.9));tp.position.z=-1.1;GA.add(tp);
  const ag=new THREE.Mesh(new THREE.BoxGeometry(1.8,.3,2.0),suM());ag.position.set(-1.7,.2,0);GA.add(ag);const agk=new THREE.Mesh(new THREE.BoxGeometry(2.0,.08,2.2),std("#a99f8a",0,.9));agk.position.set(-1.7,.04,0);GA.add(agk);
  const ug=new THREE.Mesh(new THREE.BoxGeometry(1.7,1,1.8),suM());GA.add(ug);const ugk=new THREE.Mesh(new THREE.BoxGeometry(1.9,.1,2.0),std("#a99f8a",0,.9));ugk.position.set(1.6,H-.05,0);GA.add(ugk);
  const bina=new THREE.Mesh(new THREE.BoxGeometry(.9,.75,.9),std("#eef1f6",.2,.5));bina.position.set(-.55,.38,.6);GA.add(bina);const cat=new THREE.Mesh(new THREE.BoxGeometry(1.0,.08,1.0),std("#e0452a",0,.6));cat.position.set(-.55,.79,.6);GA.add(cat);
  const P1=V3(-.1,.45,1.25),P2=V3(.75,H+.05,1.25);const bor=serit(P1,P2,.1,std("#7a8396",.6,.4));GA.add(bor);
  const NB=36;const bp=pts(NB,.3,false);GA.add(bp);const BP=bp.geometry.attributes.position.array,BC=bp.geometry.attributes.color.array;
  const dY=dyazi({boy:.32,renk:"#16213a",gen:26});dY.position.set(0,H+1.35,0);GA.add(dY);
  const olc=olcu(V3(-3.0,0,0),V3(-3.0,H+.25,0),"100 M","#e0452a",{boy:.34,yer:V3(0,H/2+.45,0)});GA.add(olc);
  const kup=new THREE.Mesh(new THREE.BoxGeometry(.55,.55,.55),new THREE.MeshStandardMaterial({color:L("#3a8fd0"),transparent:true,opacity:.85,roughness:.3}));GA.add(kup);const kY=yazi("1 TON",{boy:.24,renk:"#1580bd"});GA.add(kY);
  const jY=dyazi({boy:.42,renk:"#de8400",gen:10});GA.add(jY);const qY=yazi("? TON",{boy:.62,renk:"#e0452a"});qY.position.set(-1.6,H+.2,0);GA.add(qY);const kwY=yazi("1 kWh",{boy:.4,renk:"#de8400"});kwY.position.set(-1.6,H-.5,0);GA.add(kwY);
  const yig=[];for(let i=0;i<4;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.55,.55,.55),new THREE.MeshStandardMaterial({color:L("#3a8fd0"),transparent:true,opacity:.85,roughness:.3}));GA.add(m);yig.push(m)}
  const yY=dyazi({boy:.5,renk:"#1580bd",gen:10});yY.position.set(4.35,H+1.6,0);GA.add(yY);
  // TELEFON (x=16): 52 telefon
  const XT=16;const GT_=new THREE.Group();sc.add(GT_);const tel=[];for(let i=0;i<52;i++){const p=telefon({tex:ekranTex()});p.scale.setScalar(.45);p.position.set(XT+(i%13-6)*.4,.9+(3-Math.floor(i/13))*.7,0);GT_.add(p);p._k=-1;tel.push(p)}
  const tY=dyazi({boy:.5,renk:"#13a35a",gen:11});tY.position.set(XT,3.85,0);GT_.add(tY);
  // DAMACANA (x=-16): 193 damacana
  const XD=-16;const GD=new THREE.Group();sc.add(GD);const dmM=new THREE.MeshStandardMaterial({color:L("#7fc3f0"),transparent:true,opacity:.8,roughness:.2});const dmG=new THREE.CylinderGeometry(.13,.13,.3,12),bgG=new THREE.CylinderGeometry(.045,.07,.1,10);
  const dam=[];for(let i=0;i<193;i++){const g=new THREE.Group();const a=new THREE.Mesh(dmG,dmM);a.position.y=.15;const b=new THREE.Mesh(bgG,std("#1580bd",0,.5));b.position.y=.35;g.add(a,b);const cI=i%16,rI=Math.floor(i/16);g.position.set(XD+(cI-7.5)*.32,.02+rI*.42,0);GD.add(g);dam.push(g)}
  const dmY=dyazi({boy:.5,renk:"#1580bd",gen:13});dmY.position.set(XD,5.85,0);GD.add(dmY);const dm2=yazi("1 DAMACANA = 19 L",{boy:.26,renk:"#5a6170"});dm2.position.set(XD,-.4,.4);GD.add(dm2);
  // HAVUZ (x=32): olimpik havuz 100 m yukarı → ≈ 680 kWh ≈ 3,8 yıl buzdolabı
  const XH=32;const GH=new THREE.Group();sc.add(GH);const hv=new THREE.Group();GH.add(hv);const hk=new THREE.Mesh(new THREE.BoxGeometry(3.0,.4,1.5),std("#eef1f6",.1,.6));hk.position.y=.2;hv.add(hk);
  const hs=new THREE.Mesh(new THREE.BoxGeometry(2.85,.36,1.36),suM());hs.position.y=.24;hv.add(hs);for(let i=1;i<8;i++)hv.add(cizgi([V3(-1.42,.43,-.68+i*.17),V3(1.42,.43,-.68+i*.17)],"#ffffff",.8));
  const hO=olcu(V3(XH-2.3,0,0),V3(XH-2.3,2.6,0),"100 M","#e0452a",{boy:.32,yer:V3(-.5,0,0)});GH.add(hO);const hvY=yazi("OLİMPİK HAVUZ · 2.500 TON",{boy:.24,renk:"#1580bd"});GH.add(hvY);
  const bz=new THREE.Group();const bzg=new THREE.Mesh(new THREE.BoxGeometry(.75,1.5,.7),std("#f4f6f9",.1,.5));bzg.position.y=.75;bz.add(bzg);bz.add(cizgi([V3(-.37,1.0,.36),V3(.37,1.0,.36)],"#16213a",1));const bzt=new THREE.Mesh(new THREE.BoxGeometry(.05,.3,.05),std("#7a8396"));bzt.position.set(.28,1.25,.38);bz.add(bzt);
  bz.position.set(XH+2.4,0,.4);GH.add(bz);const hkY=dyazi({boy:.55,renk:"#de8400",gen:10});hkY.position.set(XH,4.6,0);GH.add(hkY);const byY=dyazi({boy:.36,renk:"#13a35a",gen:12});byY.position.set(XH+2.4,1.95,.4);GH.add(byY);
  // VERİM (x=-32): 10 enerji küpü yukarı, 8'i geri
  const XV=-32;const GV=new THREE.Group();sc.add(GV);const raf=new THREE.Mesh(new THREE.BoxGeometry(4.2,.08,.8),std("#c9ced8",.2,.5));raf.position.set(XV,2.6,0);GV.add(raf);
  const vk=[];for(let i=0;i<10;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.32,.32,.32),new THREE.MeshStandardMaterial({color:L("#f0a020"),transparent:true,opacity:1,roughness:.4}));GV.add(m);vk.push(m)}
  const vh=[];for(let i=0;i<2;i++){const ps=[];for(let j=0;j<=32;j++){const a=j/32*2*PI;ps.push(V3(Math.cos(a)*.35,Math.sin(a)*.35,0))}const l=cizgi(ps,"#e0452a",1);GV.add(l);vh.push(l)}
  const vY=dyazi({boy:.55,renk:"#13a35a",gen:12});vY.position.set(XV,4.1,0);GV.add(vY);const vuY=yazi("↑ POMPA",{boy:.3,renk:"#1580bd"}),vdY=yazi("↓ TÜRBİN",{boy:.3,renk:"#de8400"});vuY.position.set(XV-1.0,1.7,0);vdY.position.set(XV+1.0,1.7,0);GV.add(vuY,vdY);
  // PAY (x=48): 100 karelik ızgara, 88'i mavi
  const XP=48;const GP=new THREE.Group();sc.add(GP);const pk=[];for(let i=0;i<100;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.27,.27,.06),new THREE.MeshStandardMaterial({color:L("#d4d8e0"),roughness:.6}));m.position.set(XP+(i%10-4.5)*.32,.45+Math.floor(i/10)*.32,0);GP.add(m);pk.push(m)}
  const pY=dyazi({boy:.75,renk:"#1580bd",gen:6});pY.position.set(XP,4.15,0);GP.add(pY);const p2=yazi("ABD · BÜYÜK ÖLÇEKLİ DEPOLAMA",{boy:.26,renk:"#5a6170"});p2.position.set(XP,-.05,.3);GP.add(p2);
  const mavi=new THREE.Color("#3a8fd0").convertSRGBToLinear(),gri=new THREE.Color("#d4d8e0").convertSRGBToLinear(),sari=new THREE.Color("#f0a020").convertSRGBToLinear(),kir=new THREE.Color("#e0452a").convertSRGBToLinear(),yes=new THREE.Color("#13a35a").convertSRGBToLinear();
  const bm=new THREE.Color("#1580bd"),bs=new THREE.Color("#f0a020");
  const A={ana:{t:V3(0,2.0,0),d:15,w:PI/2-.12,p:.14,ky:.1},tel:{t:V3(XT,2.4,0),d:12.5,w:PI/2,p:.05,ky:.1},dam:{t:V3(XD,2.75,0),d:18.5,w:PI/2,p:.06,ky:.1},hav:{t:V3(XH+.2,2.0,0),d:14,w:PI/2-.15,p:.16,ky:.1},ver:{t:V3(XV,2.0,0),d:13,w:PI/2,p:.08,ky:.1},pay:{t:V3(XP,2.05,0),d:11,w:PI/2,p:.05,ky:.1}};
  const MP={soru:"ana",sistem:"ana",kwh:"tel",formul:"ana",hesap:"ana",damacana:"dam",havuz:"hav",verim:"ver",pay:"pay",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ana";GA.visible=ar==="ana";GT_.visible=ar==="tel";GD.visible=ar==="dam";GH.visible=ar==="hav";GV.visible=ar==="ver";GP.visible=ar==="pay";
    if(GA.visible){// akış yönü: sistem'de önce yukarı (pompa) sonra aşağı (türbin)
      let yon=0,lv=.55;if(mod==="sistem"){yon=u<.5?1:-1;lv=u<.5?lerp(.25,.85,eio(sm(.05,.48,u))):lerp(.85,.35,eio(sm(.55,.95,u)))}else if(mod==="soru"){yon=1;lv=.5}
      ug.scale.y=lv*.9;ug.position.set(1.6,H+lv*.45,0);bp.visible=yon!==0;
      if(yon){const cc=yon>0?bm:bs;for(let i=0;i<NB;i++){let q=(t*.5+i/NB)%1;if(yon<0)q=1-q;const p=P1.clone().lerp(P2,q);BP.set([p.x,p.y+.02,p.z+.2],i*3);BC.set([cc.r,cc.g,cc.b],i*3)}bp.geometry.attributes.position.needsUpdate=true;bp.geometry.attributes.color.needsUpdate=true}
      dY.visible=false;dY.set(u<.5?"ELEKTRİK UCUZ → ↑ POMPALA":"ELEKTRİK LAZIM → ↓ TÜRBİN ⚡");
      qY.visible=kwY.visible=mod==="soru";qY.material.opacity=sm(.35,.55,u);kwY.material.opacity=sm(.1,.3,u);
      const fv=mod==="formul";kup.visible=kY.visible=jY.visible=fv;olc.visible=fv||mod==="hesap"||mod==="son"||mod==="soru";olc.ilerle(mod==="soru"?sm(.4,.8,u):1);
      if(fv){const k=eio(sm(.15,.8,u));const y=lerp(.5,H+.3,k);kup.position.set(-2.4,y,0);kY.position.set(-2.4,y-.5,.4);jY.position.set(-1.1,y,0);jY.set(f0(981*k)+" kJ")}
      const yv=mod==="hesap"||mod==="son";yig.forEach((m,i)=>{m.visible=yv;const kk=mod==="hesap"?sm(.15+i*.15,.3+i*.15,u):1;const sx=i===3?.7:1;m.scale.set(sx*Math.max(.01,kk),Math.max(.01,kk),Math.max(.01,kk));m.position.set(-2.5+i*.6-(i===3?.08:0),1.9,0)});
      yY.visible=yv;yY.set(mod==="hesap"?(u>.75?"≈ 3,7 TON":f0(3.67*sm(.15,.75,u)*10/10*1000)+" KG"):"≈ 3,7 TON");yY.position.set(-1.6,2.65,0)}
    if(GT_.visible){const n=52*eio(sm(.15,.8,u));tel.forEach((p,i)=>{const k=Math.round(cl(n-i)*20)/20;if(p._k!==k){p._k=k;p.ekran.ciz(k)}});tY.set(Math.min(52,Math.floor(n+.001))+" TELEFON")}
    if(GD.visible){const n=193*eio(sm(.1,.8,u));dam.forEach((g,i)=>{const k=cl(n-i);g.visible=k>0;g.scale.setScalar(Math.max(.01,eo(k)))});dmY.visible=dm2.visible=false;dmY.set(Math.min(193,Math.floor(n+.001))+" DAMACANA")}
    if(GH.visible){const k=eio(sm(.08,.6,u));hv.position.set(XH,k*2.6,0);hvY.position.set(XH,k*2.6+.75,0);hkY.visible=false;hO.ilerle(sm(.05,.4,u));hkY.set("≈ "+f0(680*k)+" kWh");const yb=sm(.62,.95,u);byY.visible=yb>0;byY.set("≈ "+(3.8*yb).toFixed(1).replace(".",",")+" YIL")}
    if(GV.visible){const up=eio(sm(.05,.4,u)),dn=eio(sm(.5,.85,u));vk.forEach((m,i)=>{const x=XV-1.5+(i%5)*.75,z=i<5?-.2:.2;const kay=i>=8;let y=lerp(.2,2.82,up);if(dn>0)y=kay?2.82+dn*.6:lerp(2.82,.2,dn);m.position.set(x+(dn>0?.0:0),y,z);
        m.material.color.copy(dn>0?(kay?kir:sari.clone().lerp(yes,dn)):sari);m.material.opacity=kay?1-dn*.85:1});
      vh.forEach((l,i)=>{const q=(t*.8+i*.5)%1;l.visible=dn>.05;l.position.set(XV+1.5+(i?.75:0),3.2+q*.4,.2);l.scale.setScalar(.5+q*.8);l.material.opacity=(1-q)*dn});vY.set(dn>.9?"10 → 8 · %80":(dn>0?"10 → "+Math.round(lerp(10,8,dn)):"10 kWh ↑"));vY.visible=false;vuY.material.opacity=1-dn*.5;vdY.material.opacity=sm(.45,.55,u)}
    if(GP.visible){const n=88*eio(sm(.1,.75,u));pk.forEach((m,i)=>{m.material.color.copy(i<n?mavi:gri)});pY.visible=p2.visible=false;pY.set("%"+Math.round(n))}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ================= AYBATIM: Ay'ın ekvatorunda gün batımından koşarak kaçılır mı? ================= */
S.aybatim=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);sc.add(new THREE.AmbientLight(L("#9aa6c0"),.08));const f0=v=>Math.round(v).toLocaleString("tr-TR");
  const f1=v=>v.toFixed(1).replace(".",",");
  // ANA (x=0): ekseni kameraya dönük Ay (kenar çemberi = ekvator), solda Güneş, tepede terminatörde koşan astronot
  const GA=new THREE.Group();sc.add(GA);const R=2.2,AY=2.3;
  const piv=new THREE.Group();piv.position.set(0,AY,0);GA.add(piv);
  const ay=new THREE.Mesh(new THREE.SphereGeometry(R,72,48),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.95,metalness:0}));ay.rotation.x=PI/2;piv.add(ay);
  const gece=new THREE.Mesh(new THREE.SphereGeometry(R+.015,64,48,PI/2,PI),bas("#1b2440",{transparent:true,opacity:.6,depthWrite:false}));gece.position.set(0,AY,0);GA.add(gece);
  const gn=gunes(.6);gn.position.set(-4.6,AY+2.9,-1.5);GA.add(gn);
  const dl=new THREE.DirectionalLight(L("#fff4e2"),3.0);dl.position.set(-30,AY,-1);dl.target=piv;GA.add(dl);
  const ekv=[];for(let i=0;i<=160;i++){const a=PI/2+i/160*2*PI;ekv.push(V3(Math.cos(a)*(R+.06),AY+Math.sin(a)*(R+.06),0))}const ek=cizgi(ekv,"#e06a10",1);GA.add(ek);
  const ekY=yazi("EKVATOR",{boy:.3,renk:"#e06a10"});ekY.position.set(R+.75,AY-1.75,0);GA.add(ekY);
  const olc=olcu(V3(-R,AY-R-.55,0),V3(R,AY-R-.55,0),"3.476 KM","#1580bd",{boy:.34,yer:V3(0,-.38,0)});GA.add(olc);
  const ter=[];for(let i=0;i<=40;i++){const a=-PI/2+i/40*PI;ter.push(V3(0,AY+Math.sin(a)*R,Math.cos(a)*R+.02))}const tl=cizgi(ter,"#e0452a",.9,.12);GA.add(tl);
  const kisi=kisiM({giy:"#1580bd"});kisi.astro(true);kisi.scale.setScalar(.62);kisi.rotation.y=-PI/2;GA.add(kisi);const KC=kisi.children;
  const isr=spr("#ffd45a",.55,0);GA.add(isr);
  const qY=yazi("?",{boy:.9,renk:"#e0452a"});qY.position.set(1.0,AY+R+.6,0);GA.add(qY);
  const gY=yazi("☀ GÜNDÜZ",{boy:.34,renk:"#de8400"}),nY=yazi("GECE 🌙",{boy:.34,renk:"#dbe8ff"});gY.position.set(-1.25,AY,R+.1);nY.position.set(1.25,AY,R+.1);GA.add(gY,nY);
  const okY=yazi("← KOŞ",{boy:.3,renk:"#13a35a"});GA.add(okY);
  const hzY=dyazi({boy:.42,renk:"#e0452a",gen:12});GA.add(hzY);
  // TAKVİM (x=30): 30 gün kutusu (29,5 dolar), gündüz/gece renkleri, saat sayacı
  const XT=30;const GT_=new THREE.Group();sc.add(GT_);const kut=[];
  for(let i=0;i<30;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.62,.62,.08),new THREE.MeshStandardMaterial({color:L("#d4d8e0"),roughness:.6}));m.position.set(XT+(i%6-2.5)*.74,3.6-Math.floor(i/6)*.74,0);GT_.add(m);kut.push(m)}
  const ust=new THREE.Mesh(new THREE.BoxGeometry(4.5,.32,.1),std("#e0452a",0,.6));ust.position.set(XT,4.2,0);GT_.add(ust);
  const tkY=dyazi({boy:.48,renk:"#16213a",gen:12});tkY.position.set(XT,-.35,0);GT_.add(tkY);
  // HIZ (x=60): Ay 15,4 / Dünya 1.670 km/sa sütunları
  const XH=60;const GH=new THREE.Group();sc.add(GH);
  const s1=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.4),std("#9aa0aa",0,.6)),s2=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.4),std("#1580bd",0,.5));GH.add(s1,s2);
  const ma=new THREE.Mesh(new THREE.SphereGeometry(.38,32,24),new THREE.MeshStandardMaterial({map:ayTex(),roughness:.95}));ma.position.set(XH-1.2,.35,0);GH.add(ma);
  const md=dunya(.38);md.position.set(XH+1.2,.35,0);GH.add(md);
  const h1Y=yazi("15,4",{boy:.36,renk:"#5a6170"}),h2Y=dyazi({boy:.42,renk:"#1580bd",gen:8});GH.add(h1Y,h2Y);const kmY=yazi("KM/SA",{boy:.26,renk:"#5a6170"});kmY.visible=false;GH.add(kmY);
  // YARIŞ (x=90): aydınlık/karanlık zemin, sola kayan terminatör, daha hızlı koşan astronot
  const XY=90;const GY=new THREE.Group();sc.add(GY);
  const zA=new THREE.Mesh(new THREE.BoxGeometry(1,.3,1.6),std("#d9d6ce",0,.95)),zK=new THREE.Mesh(new THREE.BoxGeometry(1,.3,1.6),std("#2a3142",0,.95));GY.add(zA,zK);
  const kis2=kisiM({giy:"#1580bd"});kis2.astro(true);kis2.scale.setScalar(.75);kis2.rotation.y=-PI/2;GY.add(kis2);const K2=kis2.children;
  const gy=gunes(.5);gy.position.set(XY-4.2,3.6,-1);GY.add(gy);
  const tY=dyazi({boy:.34,renk:"#e0452a",gen:12}),rY=dyazi({boy:.34,renk:"#13a35a",gen:12});GY.add(tY,rY);
  const zl=cizgi([V3(0,0,0),V3(0,2.4,0)],"#e0452a",.9,.1);GY.add(zl);
  // SOĞUK (x=120): termometre 121 → −133 °C + derin dondurucu (−18 °C)
  const XS=120;const GS=new THREE.Group();sc.add(GS);
  const tup=new THREE.Mesh(new THREE.CylinderGeometry(.26,.26,4.4,24,1,true),new THREE.MeshStandardMaterial({color:L("#ffffff"),transparent:true,opacity:.35,roughness:.1}));tup.position.set(XS-1,2.6,0);GS.add(tup);
  const hzn=new THREE.Mesh(new THREE.SphereGeometry(.45,24,16),std("#e0452a",0,.4));hzn.position.set(XS-1,.25,0);GS.add(hzn);
  const sv=new THREE.Mesh(new THREE.CylinderGeometry(.16,.16,1,16),std("#e0452a",0,.4));GS.add(sv);
  const TMIN=-150,TMAX=130,ty=v=>.6+(v-TMIN)/(TMAX-TMIN)*4.2;
  [121,0,-18,-133].forEach(v=>{const l=cizgi([V3(XS-.7,ty(v),0),V3(XS-.45,ty(v),0)],"#16213a",1);GS.add(l)});
  const tsY=dyazi({boy:.5,renk:"#1580bd",gen:9,sol:true});GS.add(tsY);
  const dd=new THREE.Group();const db=new THREE.Mesh(new THREE.BoxGeometry(1.3,1.5,1),std("#f4f6f9",.1,.5));db.position.y=.75;dd.add(db);dd.add(cizgi([V3(-.62,1.15,.51),V3(.62,1.15,.51)],"#16213a",1));
  const dY=yazi("−18 °C",{boy:.3,renk:"#1580bd"});dY.position.set(0,1.85,.5);dd.add(dY);dd.position.set(XS+2.0,0,0);GS.add(dd);
  const sari=new THREE.Color("#f0c040").convertSRGBToLinear(),lac=new THREE.Color("#2a3a66").convertSRGBToLinear(),gri=new THREE.Color("#d4d8e0").convertSRGBToLinear(),kir=new THREE.Color("#e0452a").convertSRGBToLinear(),mav=new THREE.Color("#3a8fd0").convertSRGBToLinear();
  const kos=(K,t,h)=>{const s=Math.sin(t*h);K[4].rotation.x=s*.7;K[5].rotation.x=-s*.7;K[2].rotation.x=-s*.6;K[3].rotation.x=s*.6};
  const A={ana:{t:V3(0,2.9,0),d:21,w:PI/2,p:.08,ky:.1},tak:{t:V3(XT,2.5,0),d:15.5,w:PI/2,p:.04,ky:.1},hiz:{t:V3(XH,2.2,0),d:15,w:PI/2,p:.05,ky:.1},yar:{t:V3(XY,1.4,0),d:11,w:PI/2-.12,p:.12,ky:.1},sog:{t:V3(XS+.3,2.6,0),d:16,w:PI/2,p:.05,ky:.1}};
  const MP={soru:"ana",gun:"ana",gunduz:"tak",cevre:"ana",saat:"tak",hesap:"ana",dunya:"hiz",kosucu:"yar",soguk:"sog",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ana";GA.visible=ar==="ana";GT_.visible=ar==="tak";GH.visible=ar==="hiz";GY.visible=ar==="yar";GS.visible=ar==="sog";
    if(GA.visible){gn.ayar(t,1);let rot=-t*.08;if(mod==="gun")rot=-2*PI*eio(sm(.08,.92,u));piv.rotation.z=rot;
      kisi.position.set(0,AY+R-.02,0);kos(KC,t,9);kisi.position.y+=Math.abs(Math.sin(t*9))*.05;
      isr.material.opacity=mod==="gun"?1:0;if(mod==="gun"){const a=PI/2+rot;isr.position.set(Math.cos(a)*(R+.12),AY+Math.sin(a)*(R+.12),.3)}
      qY.visible=mod==="soru";qY.material.opacity=sm(.3,.5,u);gY.visible=nY.visible=mod==="soru"||mod==="son";
      const ce=mod==="cevre";ek.visible=ce||mod==="hesap"||mod==="son"||mod==="gun";ek.ilerle(ce?eio(sm(.1,.75,u)):1);ekY.visible=ce;ekY.material.opacity=sm(.6,.8,u);olc.visible=false;olc.ilerle(sm(.05,.5,u));
      tl.visible=mod!=="gun";okY.visible=mod==="soru"||mod==="hesap"||mod==="son";okY.position.set(-1.3,AY+R+.55,0);
      hzY.visible=mod==="hesap";hzY.position.set(2.1,AY+R+.25,0);hzY.set(f1(15.4*eo(sm(.3,.85,u)))+" KM/SA")}
    if(GT_.visible){const sa=mod==="saat";const n=sa?29.5*eio(sm(.1,.8,u)):29.5;kut.forEach((m,i)=>{const k=cl(n-i);const sc_=i===29?.5:1;m.scale.set(Math.max(.02,k>0?sc_:1),1,1);
        if(mod==="gunduz"){const g=i<15;const kk=sm(.08+i*.02,.18+i*.02,u);m.material.color.copy(gri).lerp(g?sari:lac,kk)}else m.material.color.copy(k>0?(i<15?sari:lac):gri)});
      tkY.set(sa?f0(708.7*cl(n/29.5))+" SAAT":"☀ 14,8 · 🌙 14,8 GÜN")}
    if(GH.visible){md.ayar(t);const k=eio(sm(.1,.7,u));const h2=3.2*k,h1=Math.max(.04,3.2*15.4/1670);s1.scale.y=h1;s1.position.set(XH-1.2,.85+h1/2,0);s2.scale.y=Math.max(.01,h2);s2.position.set(XH+1.2,.85+h2/2,0);
      h1Y.position.set(XH-1.2,1.25,0);h2Y.position.set(XH+1.2,.85+h2+.4,0);h2Y.set(f0(1670*k))}
    if(GY.visible){gy.ayar(t,1);const W=12,x0=XY+3.0;const sp=.55;const tx=x0-sp*o.pt*15.4/21.2,kx=x0-.2-sp*o.pt;// terminatör ve koşucu sola gider
      const L0=XY-6,R0=XY+6;const tx_=Math.max(L0,tx),kx_=Math.max(L0+.5,kx);zA.scale.x=Math.max(.01,tx_-L0);zA.position.set((L0+tx_)/2,0,0);zK.scale.x=Math.max(.01,R0-tx_);zK.position.set((tx_+R0)/2,0,0);
      zl.position.set(tx_,.15,.85);kis2.position.set(kx_,.15,0);kos(K2,t,11);kis2.position.y+=Math.abs(Math.sin(t*11))*.05;
      tY.position.set(tx_+.2,2.75,0);tY.set("☾ 15,4 KM/SA");rY.position.set(kx_,1.95+.0,0);rY.set("21,2 KM/SA");rY.visible=u>.15;tY.visible=u>.05}
    if(GS.visible){const k=eio(sm(.12,.8,u));const v=lerp(121,-133,k);const top=ty(v),bot=.4;sv.scale.y=Math.max(.01,top-bot);sv.position.set(XS-1,(top+bot)/2,0);
      const cc=kir.clone().lerp(mav,sm(.3,.7,k));sv.material.color.copy(cc);hzn.material.color.copy(cc);tsY.position.set(XS-.35,top,0);tsY.set(f0(v)+" °C");
      dd.visible=k>.6;dd.scale.setScalar(Math.max(.01,eo(sm(.6,.75,k))))}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ================= FIBER: İstanbul → New York mesajı göz kırpmadan varır mı? ================= */
S.fiber=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");
  // ANA (x=0): iki şehir arası cam lif kablo, içinde zikzak ışık atımı
  const GA=new THREE.Group();sc.add(GA);const XL=-2.4,XR=2.4,CY=1.8;
  const kil=new THREE.Mesh(new THREE.CylinderGeometry(.42,.42,XR-XL,40,1,true),new THREE.MeshStandardMaterial({color:L("#9fd3f0"),transparent:true,opacity:.28,roughness:.1,side:THREE.DoubleSide,depthWrite:false}));kil.rotation.z=PI/2;kil.position.set(0,CY,0);GA.add(kil);
  const cek=new THREE.Mesh(new THREE.CylinderGeometry(.2,.2,XR-XL,24,1,true),new THREE.MeshStandardMaterial({color:L("#6fc0ff"),transparent:true,opacity:.35,roughness:.1,depthWrite:false}));cek.rotation.z=PI/2;cek.position.set(0,CY,0);GA.add(cek);
  const bina=(x,h,renk)=>{const g=new THREE.Group();[[-.45,h*.7],[0,h],[.45,h*.55]].forEach(([dx,hh])=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.38,hh,.38),std(renk,.1,.6));m.position.set(dx,hh/2,0);g.add(m)});g.position.set(x,0,0);return g};
  GA.add(bina(XL-.75,1.9,"#de8400"),bina(XR+.75,2.3,"#1580bd"));
  const iY=yazi("İSTANBUL",{boy:.32,renk:"#de8400"}),nY=yazi("NEW YORK",{boy:.32,renk:"#1580bd"});iY.position.set(XL-.75,-.4,.5);nY.position.set(XR+.75,-.4,.5);GA.add(iY,nY);
  const olc=olcu(V3(XL,CY+1.0,0),V3(XR,CY+1.0,0),"≈ 8.070 KM","#e0452a",{boy:.36,yer:V3(0,.38,0)});GA.add(olc);
  const zz=(q)=>{const x=lerp(XL,XR,q);const f=(q*9)%1;const y=CY+(f<.5?lerp(-.16,.16,f*2):lerp(.16,-.16,(f-.5)*2));return V3(x,y,0)};
  const ft=spr("#ffe27a",.45,1);GA.add(ft);const iz=[];for(let i=0;i<16;i++){const s=spr("#ffe27a",.34-i*.015,0);GA.add(s);iz.push(s)}
  const ms=dyazi({boy:.48,renk:"#e0452a",gen:10});ms.position.set(0,CY-1.1,0);GA.add(ms);
  const qY=yazi("👁 ?",{boy:.6,renk:"#e0452a"});qY.position.set(0,CY+1.55,0);GA.add(qY);
  // KESİT (x=30): kablonun kesiti, 125 µm kılıf + çekirdek, içte yansıyan ışın
  const XK=30;const GK=new THREE.Group();sc.add(GK);
  const kl=new THREE.Mesh(new THREE.CylinderGeometry(1.6,1.6,4.5,48,1,true),new THREE.MeshStandardMaterial({color:L("#9fd3f0"),transparent:true,opacity:.3,roughness:.1,side:THREE.DoubleSide,depthWrite:false}));kl.rotation.z=PI/2;kl.position.set(XK,2.2,0);GK.add(kl);
  const ky=new THREE.Mesh(new THREE.CircleGeometry(1.6,48),bas("#cfe9f8",{transparent:true,opacity:.85}));ky.position.set(XK+2.25,2.2,0);ky.rotation.y=PI/2;GK.add(ky);
  const kc=new THREE.Mesh(new THREE.CircleGeometry(.45,32),bas("#6fc0ff"));kc.position.set(XK+2.26,2.2,0);kc.rotation.y=PI/2;GK.add(kc);
  const kO=olcu(V3(XK+2.3,.6,0),V3(XK+2.3,3.8,0),"125 µm","#e0452a",{boy:.34,yer:V3(0,0,1.1),n:V3(1,0,0)});GK.add(kO);
  const kz=[];for(let i=0;i<=24;i++){const x=XK-2.25+i*4.5/24;kz.push(V3(x,2.2+(i%2?.42:-.42),0))}const kzl=cizgi(kz,"#f0a020",1);GK.add(kzl);
  const kY=yazi("SAÇ TELİ KADAR İNCE CAM",{boy:.28,renk:"#5a6170"});kY.visible=false;GK.add(kY);
  // HIZ (x=60): vakum vs cam yarışı
  const XH=60;const GH=new THREE.Group();sc.add(GH);
  const r1=new THREE.Mesh(new THREE.BoxGeometry(4.8,.08,.3),std("#c9ced8",.2,.5)),r2=new THREE.Mesh(new THREE.BoxGeometry(4.8,.3,.3),new THREE.MeshStandardMaterial({color:L("#9fd3f0"),transparent:true,opacity:.6,roughness:.1}));r1.position.set(XH,3.2,0);r2.position.set(XH,1.6,0);GH.add(r1,r2);
  const d1=spr("#ffe27a",.5,1),d2=spr("#ffe27a",.5,1);GH.add(d1,d2);
  const v1Y=yazi("BOŞLUK · 299.792",{boy:.3,renk:"#5a6170"}),v2Y=dyazi({boy:.34,renk:"#1580bd",gen:16});v1Y.position.set(XH,3.75,0);v2Y.position.set(XH,2.15,0);GH.add(v1Y,v2Y);
  const kmY=yazi("KM/SN",{boy:.26,renk:"#5a6170"});kmY.position.set(XH,.95,0);GH.add(kmY);
  // TUR (x=90): Dünya çevresinde ışık turu (1 sn ≈ 5 tur)
  const XT=90;const GT_=new THREE.Group();sc.add(GT_);const dn=dunya(1.5);dn.position.set(XT,2.3,0);GT_.add(dn);
  const yr=[];for(let i=0;i<=120;i++){const a=i/120*2*PI;yr.push(V3(XT+Math.cos(a)*1.75,2.3+Math.sin(a)*1.75,.2))}GT_.add(cizgi(yr,"#f0a020",.6,.1));
  const tf=spr("#ffe27a",.55,1);GT_.add(tf);const trY=dyazi({boy:.5,renk:"#de8400",gen:10});trY.position.set(XT,4.75,0);trY.visible=false;GT_.add(trY);
  // GÖZ (x=120): göz kırpma + gidiş-dönüş
  const XG=120;const GG=new THREE.Group();sc.add(GG);
  const yuz=new THREE.Mesh(new THREE.CircleGeometry(2.1,48),bas("#f2c49a"));yuz.position.set(XG,2.6,-.05);GG.add(yuz);
  const ak=new THREE.Mesh(new THREE.CircleGeometry(1,48),bas("#ffffff"));ak.scale.set(1.6,.85,1);ak.position.set(XG,2.6,0);GG.add(ak);
  const ir=new THREE.Mesh(new THREE.CircleGeometry(.52,40),bas("#3a7bd0"));ir.position.set(XG,2.6,.01);GG.add(ir);const gb=new THREE.Mesh(new THREE.CircleGeometry(.24,32),bas("#16213a"));gb.position.set(XG,2.6,.02);GG.add(gb);
  const kap=new THREE.Mesh(new THREE.PlaneGeometry(3.4,1),bas("#f2c49a"));kap.position.z=.05;GG.add(kap);
  const kirp=new THREE.Mesh(new THREE.BoxGeometry(3.2,.06,.02),bas("#16213a"));kirp.position.z=.06;GG.add(kirp);
  const bar=new THREE.Mesh(new THREE.BoxGeometry(5,.14,.1),std("#c9ced8",.2,.5));bar.position.set(XG,-.05,0);GG.add(bar);const bd=spr("#f0a020",.5,1);GG.add(bd);
  const gIY=yazi("İST",{boy:.26,renk:"#de8400"}),gNY=yazi("NY",{boy:.26,renk:"#1580bd"});gIY.position.set(XG-2.5,-.45,0);gNY.position.set(XG+2.5,-.45,0);GG.add(gIY,gNY);
  const gmY=dyazi({boy:.42,renk:"#e0452a",gen:10});gmY.position.set(XG,.55,0);GG.add(gmY);
  // SES (x=150): ışık bir anda, ses saatlerce
  const XS=150;const GS=new THREE.Group();sc.add(GS);
  const y1=new THREE.Mesh(new THREE.BoxGeometry(4.8,.1,.3),std("#c9ced8",.2,.5)),y2=new THREE.Mesh(new THREE.BoxGeometry(4.8,.1,.3),std("#c9ced8",.2,.5));y1.position.set(XS,3.2,0);y2.position.set(XS,1.4,0);GS.add(y1,y2);
  const s1=spr("#ffe27a",.5,1);GS.add(s1);const s2=new THREE.Group();GS.add(s2);s2.add(spr("#3a8fd0",.5,1));const dal=[];for(let i=0;i<3;i++){const ps=[];for(let j=0;j<=20;j++){const a=-.8+j/20*1.6;ps.push(V3(Math.cos(a)*(.2+i*.15),Math.sin(a)*(.2+i*.15),0))}const l=cizgi(ps,"#1580bd",1);s2.add(l);dal.push(l)}
  const l1Y=yazi("IŞIK · 0,04 SN",{boy:.3,renk:"#de8400"}),l2Y=dyazi({boy:.36,renk:"#1580bd",gen:14});l1Y.position.set(XS,3.75,0);l2Y.position.set(XS,1.95,0);GS.add(l1Y,l2Y);
  const A={ana:{t:V3(0,1.6,0),d:19,w:PI/2-.12,p:.12,ky:.1},kes:{t:V3(XK+.6,2.6,0),d:15,w:PI/2-.55,p:.18,ky:.1},hiz:{t:V3(XH,2.3,0),d:11.5,w:PI/2,p:.35,ky:.1},tur:{t:V3(XT,2.6,0),d:13,w:PI/2,p:.05,ky:.1},goz:{t:V3(XG,1.9,0),d:16,w:PI/2,p:.03,ky:.1},ses:{t:V3(XS,2.3,0),d:11.5,w:PI/2,p:.05,ky:.1}};
  const MP={soru:"ana",mesafe:"ana",cam:"kes",indis:"hiz",hiz:"tur",hesap:"ana",goz:"goz",kiyas:"goz",ses:"ses",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ana";GA.visible=ar==="ana";GK.visible=ar==="kes";GH.visible=ar==="hiz";GT_.visible=ar==="tur";GG.visible=ar==="goz";GS.visible=ar==="ses";
    if(GA.visible){let q;if(mod==="hesap")q=eio(sm(.15,.8,u));else q=((t*.35)%1);const P=zz(q);ft.position.copy(P);iz.forEach((s,i)=>{const p=zz(Math.max(0,q-i*.006));s.position.copy(p);s.material.opacity=q-i*.006>0?(1-i/16)*.7:0});
      olc.visible=mod==="mesafe"||mod==="hesap"||mod==="son";olc.ilerle(mod==="mesafe"?sm(.05,.6,u):1);qY.visible=mod==="soru";qY.material.opacity=sm(.3,.5,u);
      ms.visible=mod==="hesap"||mod==="son";ms.set(mod==="hesap"?"≈ "+f0(39.5*q)+" MS":"≈ 40 MS")}
    if(GK.visible){kO.ilerle(sm(.1,.5,u));kzl.ilerle(((t*.5)%1.2))}
    if(GH.visible){const per=2.4,q=(o.pt%per)/per;d1.position.set(XH-2.4+4.8*cl(q*1.4681/1),3.2,.45);d2.position.set(XH-2.4+4.8*cl(q),1.6,.45);v2Y.set("CAM · "+f0(204190*eo(sm(.2,.7,u))))}
    if(GT_.visible){dn.ayar(t);const tur=5.1*eio(sm(.1,.85,u));const a=PI/2-tur*2*PI;tf.position.set(XT+Math.cos(a)*1.75,2.3+Math.sin(a)*1.75,.3);trY.set(tur.toFixed(1).replace(".",",")+" TUR")}
    if(GG.visible){// göz kırpma: kiyas'ta yavaş (100 ms ölçeği), goz'da gerçek hızda tekrar
      let kp,bq;if(mod==="goz"){const ph=(o.pt%1.6)/1.6;kp=ph<.12?Math.sin(ph/.12*PI):0;bq=-1}else{const k=sm(.15,.85,u);kp=Math.sin(k*PI);bq=k*100/79}
      const h=.85*2;const top=2.6+.85,cov=kp*h;kap.scale.y=Math.max(.001,cov);kap.position.set(XG,top-cov/2+.0,.05);kap.position.y=top-cov/2;kirp.position.set(XG,top-cov,.06);kirp.visible=kp>.02;
      bd.visible=bq>=0;if(bq>=0){const r=cl(bq);const x=r<.5?lerp(XG-2.5,XG+2.5,r*2):lerp(XG+2.5,XG-2.5,(r-.5)*2);bd.position.set(x,-.05,.1)}
      gmY.set(mod==="goz"?"100–400 MS":(bq>=1?"≈ 80 MS ✓":f0(100*sm(.15,.85,u))+" MS"))}
    if(GS.visible){const k=sm(.08,.2,u);s1.position.set(XS-2.4+4.8*k,3.2,.45);const ks=eio(sm(.15,.9,u));s2.position.set(XS-2.4+4.8*ks,1.4,.45);dal.forEach((l,i)=>{l.material.opacity=.5+.5*Math.sin(t*6-i)});
      l1Y.material.opacity=sm(.15,.25,u);l2Y.set("SES · "+(6.6*sm(.15,.9,u)).toFixed(1).replace(".",",")+" SAAT")}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ================= BASIK: Jüpiter neden basık? (hızlı dönüş → ekvator şişer; NSSDC: 71.492 / 66.854 km, 9,925 sa) ================= */
S.basik=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.3);dl.position.set(6,8,9);sc.add(dl);
  const f0=v=>Math.round(v).toLocaleString("tr-TR");const FL=1-.06487;
  const daire=(r,n=128,z=0)=>Array.from({length:n+1},(_,i)=>{const a=i/n*2*PI;return V3(Math.cos(a)*r,Math.sin(a)*r,z)});
  const dtYok=g=>g.traverse(x=>{if(x.material){x.material.depthTest=false;x.renderOrder=12}});
  // ANA (x=0): Jüpiter, kusursuz çember (kesik), ekvator izi, hız oku, ölçüler
  const RJ=3;const J=jupiter(RJ);sc.add(J);
  const kc=cizgi(daire(RJ),"#e0452a",1,.16);kc.material.depthTest=false;kc.renderOrder=12;sc.add(kc);
  const eq=cizgi(Array.from({length:161},(_,i)=>{const a=PI/2-i/160*2*PI;return V3(Math.cos(a)*RJ*1.012,0,Math.sin(a)*RJ*1.012)}),"#de8400",1);sc.add(eq);
  const eqT=new THREE.Mesh(new THREE.TorusGeometry(RJ*1.012,.05,8,160),bas("#f0a020"));eqT.rotation.x=PI/2;eqT.userData.kabuk=1;sc.add(eqT);
  const nk=spr("#e0452a",.9,1);sc.add(nk);const nkD=new THREE.Mesh(new THREE.SphereGeometry(.13,16,12),bas("#e0452a"));nkD.userData.kabuk=1;sc.add(nkD);
  const ok=new THREE.Group();const okc=serit(V3(0,0,0),V3(1.6,0,0),.06,bas("#e0452a"));const okb=new THREE.Mesh(new THREE.ConeGeometry(.2,.45,16),bas("#e0452a"));okb.rotation.z=-PI/2;okb.position.x=1.8;ok.add(okc,okb);ok.traverse(x=>x.userData.kabuk=1);sc.add(ok);
  const disO=[-1,1].map(s=>{const g=new THREE.Group();const a=serit(V3(0,0,0),V3(s*1.1,0,0),.07,bas("#e0452a"));const b=new THREE.Mesh(new THREE.ConeGeometry(.22,.45,16),bas("#e0452a"));b.rotation.z=-s*PI/2;b.position.x=s*1.3;g.add(a,b);g.traverse(x=>x.userData.kabuk=1);sc.add(g);return g});
  const oY=olcu(V3(-RJ,0,0),V3(RJ,0,0),"142.984 KM","#de8400",{boy:.55,yer:V3(-1.45,.38,0),cent:.22});dtYok(oY);sc.add(oY);
  const oD=olcu(V3(0,-RJ*FL,0),V3(0,RJ*FL,0),"133.708 KM","#1580bd",{boy:.55,yer:V3(1.2,1.0,0),cent:.22});dtYok(oD);sc.add(oD);
  const qY=yazi("?",{boy:1.4,renk:"#e0452a"});qY.position.set(RJ+.35,RJ*.8,0);sc.add(qY);
  const tamY=yazi("TAM ÇEMBER",{boy:.32,renk:"#e0452a"});tamY.position.set(-1.6,RJ+.45,0);sc.add(tamY);
  const hzY=dyazi({boy:.48,renk:"#e0452a",gen:14});sc.add(hzY);
  const fkY=yazi("FARK ≈ 9.300 KM",{boy:.46,renk:"#e0452a"});fkY.position.set(0,-RJ-.75,0);sc.add(fkY);
  // GÜN (x=30): 24 saatlik kadran, Jüpiter günü 9 sa 55 dk
  const XG=30;const GG=new THREE.Group();sc.add(GG);const KR=2.1;
  const kad=new THREE.Mesh(new THREE.CircleGeometry(KR,96),bas("#ffffff"));kad.position.set(XG,0,-.02);GG.add(kad);{const kl=cizgi(daire(KR,128),"#16213a",1);kl.position.set(XG,0,0);GG.add(kl)}
  for(let i=0;i<24;i++){const a=PI/2-i/24*2*PI;const r1=i%6?KR*.9:KR*.82;GG.add(cizgi([V3(XG+Math.cos(a)*r1,Math.sin(a)*r1,0),V3(XG+Math.cos(a)*KR,Math.sin(a)*KR,0)],"#16213a",1))}
  [["0",0],["6",6],["12",12],["18",18]].forEach(([s,h])=>{const a=PI/2-h/24*2*PI;const y=yazi(s,{boy:.32,renk:"#5a6170"});y.position.set(XG+Math.cos(a)*KR*.62,Math.sin(a)*KR*.62,0);GG.add(y)});
  const dil=new THREE.Mesh(new THREE.CircleGeometry(KR*.95,96,PI/2,.0001),bas("#f0a020",{transparent:true,opacity:.85,side:THREE.DoubleSide}));dil.position.set(XG,0,-.01);GG.add(dil);
  const ibre=serit(V3(XG,0,.02),V3(XG,KR*.85,.02),.05,bas("#e0452a"));GG.add(ibre);
  const gJ=jupiter(.5);gJ.position.set(XG+2.5,KR+.1,0);gJ.scale.set(1,FL,1);GG.add(gJ);
  const gjY=dyazi({boy:.44,renk:"#de8400",gen:22});gjY.position.set(XG,KR+.6,0);GG.add(gjY);
  const gdY=yazi("DÜNYA: 24 SA",{boy:.34,renk:"#1580bd"});gdY.position.set(XG,-KR-1.15,0);
  // ÇUBUK (x=60): uçak 900 · Dünya 1.674 · Jüpiter 45.260 km/sa
  const XB=60;const GB=new THREE.Group();sc.add(GB);const HM=5,VM=45260;const BW=1.1;
  const cub=(x,h)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(BW,1,.5),std(h,0,.6));m.position.set(x,0,0);GB.add(m);return m};
  const bU=cub(XB-2,"#1580bd"),bD=cub(XB,"#13a35a"),bJ=cub(XB+2,"#de8400");
  GB.add(cizgi([V3(XB-3.3,0,.3),V3(XB+3.3,0,.3)],"#16213a",1));
  const ad=(t,x,r)=>{const y=yazi(t,{boy:.32,renk:r});y.position.set(x,0,0);GB.add(y);return y};
  const aU=ad("UÇAK",XB-2,"#1580bd"),aD=ad("DÜNYA",XB,"#13a35a"),aJ=ad("JÜPİTER",XB+2,"#de8400");
  const vU=ad("900",XB-2,"#1580bd"),vD=ad("1.674",XB,"#13a35a");const vJ=dyazi({boy:.36,renk:"#de8400",gen:8});GB.add(vJ);
  const orY=dyazi({boy:.72,renk:"#e0452a",gen:8});orY.position.set(XB-1,4.1,0);GB.add(orY);const birY=yazi("KM/SA · EKVATOR",{boy:.28,renk:"#5a6170"});birY.position.set(XB-1,3.4,0);GB.add(birY);
  // TOP (x=90): 1 metrelik top Jüpiter gibi / Dünya gibi basık olsa
  const XT=90;const GT_=new THREE.Group();sc.add(GT_);const TR_=1.35;
  const tJ=jupiter(TR_);tJ.position.set(XT-1.7,0,0);tJ.scale.set(1,FL,1);GT_.add(tJ);const tD=dunya(TR_);tD.position.set(XT+1.7,0,0);tD.scale.set(1,1-.00335,1);GT_.add(tD);
  [XT-1.7,XT+1.7].forEach(x=>{const l=cizgi(daire(TR_,96),"#e0452a",1,.1);l.position.set(x,0,0);l.material.depthTest=false;l.renderOrder=12;GT_.add(l)});
  const t1=yazi("1 M TOP",{boy:.4,renk:"#16213a"});t1.position.set(XT,TR_+.95,0);GT_.add(t1);
  const tjY=yazi("−6,5 CM",{boy:.42,renk:"#de8400"}),tdY=yazi("−3 MM",{boy:.42,renk:"#1580bd"});tjY.position.set(XT-1.7,TR_+.35,0);tdY.position.set(XT+1.7,TR_+.35,0);GT_.add(tjY,tdY);
  const tjA=yazi("JÜPİTER GİBİ",{boy:.3,renk:"#5a6170"}),tdA=yazi("DÜNYA GİBİ",{boy:.3,renk:"#5a6170"});tjA.position.set(XT-1.7,-TR_-.4,0);tdA.position.set(XT+1.7,-TR_-.4,0);GT_.add(tjA,tdA);
  const A={ana:{t:V3(0,0,0),d:22,w:PI/2,p:.04,ky:.11},ust:{t:V3(0,0,0),d:21,w:PI/2,p:.38,ky:.1},hiz:{t:V3(0,0,0),d:20,w:PI/2,p:.22,ky:.1},
    gun:{t:V3(XG,.1,0),d:19,w:PI/2,p:.04,ky:.1},cub:{t:V3(XB,2.76,0),d:21,w:PI/2,p:.05,ky:.1},top:{t:V3(XT,.2,0),d:15,w:PI/2,p:.04,ky:.1}};
  const MP={soru:"ana",gun:"gun",cevre:"ust",hiz:"hiz",ucak:"cub",dunya:"cub",kac:"ana",oran:"top",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.04,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k:k==="ust"||k==="hiz"?"ana":k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ana";const ana=ar==="ana"||ar==="ust"||ar==="hiz";
    [J,kc,eq,eqT,nk,nkD,ok,oY,oD,qY,tamY,hzY,fkY,...disO].forEach(x=>x.visible=false);GG.visible=ar==="gun";GB.visible=ar==="cub";GT_.visible=ar==="top";
    if(ana){J.visible=true;let fl=FL;const hizli=mod==="hiz"||mod==="kac";J.ayar(hizli?t*4:t*1.2,0);
      if(mod==="soru"){kc.visible=qY.visible=tamY.visible=true;qY.material.opacity=sm(.35,.55,u);tamY.material.opacity=sm(.1,.3,u)}
      if(mod==="cevre"){eq.visible=true;eq.ilerle(eio(sm(.05,.85,u)));eqT.visible=u>.86;}
      if(mod==="hiz"){eqT.visible=true;const a=PI/2-t*2.2;nk.visible=nkD.visible=true;const P=V3(Math.cos(a)*RJ*1.03,0,Math.sin(a)*RJ*1.03);nk.position.copy(P);nkD.position.copy(P);
        ok.visible=true;ok.position.set(0,0,RJ*1.04);ok.scale.setScalar(sm(.1,.35,u));hzY.visible=false;hzY.position.set(0,RJ+.75,0);hzY.set(f0(Math.round(45260*eo(sm(.2,.75,u))/10)*10)+" KM/SA")}
      if(mod==="kac"){fl=lerp(1,FL,eio(sm(.08,.55,u)));kc.visible=true;disO.forEach((g,i)=>{g.visible=true;const s=i?1:-1;g.position.set(s*(RJ+.25+.25*Math.sin(t*5)),0,0);g.scale.setScalar(sm(.05,.25,u)*(1-.0*u))});
        oY.visible=oD.visible=true;oY.ilerle(sm(.5,.75,u));oD.ilerle(sm(.55,.8,u));fkY.visible=false;fkY.material.opacity=sm(.8,.95,u)}
      if(mod==="son"){kc.visible=true;oY.visible=oD.visible=true;oY.ilerle(1);oD.ilerle(1);eqT.visible=true;ok.visible=true;ok.position.set(0,0,RJ*1.04);ok.scale.setScalar(1)}
      J.scale.set(1,fl,1)}
    if(GG.visible){gJ.ayar(t*4,0);const k=eio(sm(.08,.7,u));const fr=9.925/24*k;dil.geometry.dispose();dil.geometry=new THREE.CircleGeometry(KR*.95,96,PI/2-fr*2*PI,Math.max(.0001,fr*2*PI));
      const a=PI/2-fr*2*PI;ibre.position.set(XG+Math.cos(a)*KR*.425,Math.sin(a)*KR*.425,.02);ibre.quaternion.setFromUnitVectors(V3(0,1,0),V3(Math.cos(a),Math.sin(a),0));
      const dk=Math.floor(9.925*60*k);gjY.set("JÜPİTER: "+Math.floor(dk/60)+" SA "+String(dk%60).padStart(2,"0")+" DK");gdY.material.opacity=sm(.6,.8,u)}
    if(GB.visible){const kJ=eio(sm(.1,.6,u)),kU=sm(0,.2,u),kD=mod==="dunya"?sm(.1,.4,u):0;
      const hh=v=>Math.max(.02,v/VM*HM);const set=(b,v,k,a,vl)=>{const h=hh(v)*k;b.scale.y=Math.max(.001,h);b.position.y=h/2;b.visible=k>.001;a.position.y=h+.55;vl.position.y=h+1.0;a.visible=vl.visible=k>.05};
      set(bU,900,kU,aU,vU);set(bD,1674,kD,aD,vD);const hJ=hh(45260)*kJ;bJ.scale.y=Math.max(.001,hJ);bJ.position.y=hJ/2;aJ.position.set(XB+2,hJ+.5,0);vJ.position.set(XB+2,hJ+.95,0);vJ.set(f0(Math.round(45260*kJ/10)*10));
      aJ.position.x=XB+2;vJ.visible=true;orY.set(mod==="dunya"?"≈ 27 ×":"≈ 50 ×");orY.material.opacity=sm(.55,.75,u);birY.material.opacity=sm(.2,.4,u);orY.position.set(XB-1.6,4.4,0);birY.position.set(XB-1.6,3.75,0)}
    if(GT_.visible){tJ.ayar(t,0);tD.ayar(t);tjY.material.opacity=sm(.2,.4,u);tdY.material.opacity=sm(.55,.75,u)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ================= ALUMINYUM: hat telleri neden bakır değil alüminyum? (%61 IACS, 2,70 / 8,96 g/cm³ → yarı ağırlık; ACSR çelik çekirdek) ================= */
S.aluminyum=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f1=v=>v.toFixed(1).replace(".",",");const f2=v=>v.toFixed(2).replace(".",",");
  const CU="#c8743a",AL="#aeb6c2",CE="#4a5262";
  // ANA (x=0): iki kafes direk + sarkık teller + akan elektronlar
  const TX=3.3,SK=1.15;const d1=direkM(4.2),d2=direkM(4.2);[d1,d2].forEach((d,i)=>{d.scale.setScalar(SK);d.position.x=i?TX:-TX;sc.add(d)});
  const UC=d1.uc.map(p=>p.clone().multiplyScalar(SK));const SAG=.55;const telY=(x,uc)=>uc.y-SAG*(1-Math.pow(x/TX,2));
  const telM=std(AL,.7,.35);const teller=UC.map(uc=>{const ps=[];for(let i=0;i<=60;i++){const x=-TX+i/60*2*TX;ps.push(V3(x,telY(x,uc),uc.z))}const tb=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(ps),90,.05,8,false),telM);tb.userData.kabuk=1;sc.add(tb);return tb});
  const NE=120,ep=pts(NE,.22,false);sc.add(ep);const EP=ep.geometry.attributes.position.array,EC=ep.geometry.attributes.color.array;
  const qA=yazi("BAKIR?",{boy:.42,renk:CU}),qB=yazi("ALÜMİNYUM?",{boy:.42,renk:"#5a6170"});qA.position.set(-1.6,UC[3].y+1.25,0);qB.position.set(1.4,UC[3].y+1.25,0);sc.add(qA,qB);
  const sonY=yazi("AYNI ELEKTRİK · YARI AĞIRLIK",{boy:.38,renk:"#13a35a"});sonY.position.set(0,UC[3].y+1.25,0);sc.add(sonY);
  // KESİT (x=30): bakır ve alüminyum tel kesiti + iletkenlik çubukları
  const XK=30;const GK=new THREE.Group();sc.add(GK);
  const disk=(x,h)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(1,1,.4,64),std(h,.7,.35));m.rotation.x=PI/2;m.position.set(x,1.3,0);GK.add(m);return m};
  const kC=disk(XK-1.7,CU),kA=disk(XK+1.7,AL);
  const kcY=yazi("BAKIR",{boy:.36,renk:CU}),kaY=yazi("ALÜMİNYUM",{boy:.36,renk:"#5a6170"});kcY.position.set(XK-1.7,-.15,0);kaY.position.set(XK+1.7,-.15,0);GK.add(kcY,kaY);
  const bar=(x,h)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1.1,1,.4),std(h,0,.6));m.position.set(x,0,0);GK.add(m);return m};const iC=bar(XK-1.7,CU),iA=bar(XK+1.7,"#1580bd");
  const icY=dyazi({boy:.48,renk:CU,gen:6}),iaY=dyazi({boy:.48,renk:"#1580bd",gen:8});GK.add(icY,iaY);
  const ilY=yazi("İLETKENLİK",{boy:.3,renk:"#5a6170"});ilY.position.set(XK,5.6,0);
  const kesY=yazi("1,6 × KESİT",{boy:.4,renk:"#e0452a"});kesY.position.set(XK+1.7,1.3,.5);GK.add(kesY);
  // TERAZİ (x=60): 1 L bakır vs 1 L alüminyum, sonra 1,64 L alüminyum
  const XT=60;const GT_=new THREE.Group();sc.add(GT_);const BY=2.2,BL=2.6;
  const ayak=new THREE.Mesh(new THREE.ConeGeometry(.6,BY,4),std("#5a6170",.3,.5));ayak.position.set(XT,BY/2,0);ayak.rotation.y=PI/4;GT_.add(ayak);
  const taban=new THREE.Mesh(new THREE.BoxGeometry(2.4,.15,1),std("#5a6170",.3,.5));taban.position.set(XT,.07,0);GT_.add(taban);
  const kol=new THREE.Mesh(new THREE.BoxGeometry(2*BL,.12,.2),std("#3a4152",.4,.5));GT_.add(kol);
  const kefe=()=>{const g=new THREE.Group();const p=new THREE.Mesh(new THREE.CylinderGeometry(.95,.8,.1,32),std("#8a93a3",.6,.4));g.add(p);
    const ip=[[-.8,0],[.8,0],[0,.5]].map(([x,z])=>{const l=cizgi([V3(x*.95,.05,z),V3(0,1.1,0)],"#3a4152",1);g.add(l);return l});GT_.add(g);return g};
  const kL=kefe(),kR=kefe();const S1=.8;
  const kup=h=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),std(h,.7,.35));GT_.add(m);return m};const cC=kup(CU),cA=kup(AL);
  const wC=dyazi({boy:.5,renk:CU,gen:9}),wA=dyazi({boy:.5,renk:"#5a6170",gen:9});GT_.add(wC,wA);
  const lt1=yazi("1 LİTRE",{boy:.3,renk:"#5a6170"});lt1.position.set(XT,4.6,0);GT_.add(lt1);
  const yarY=yazi("≈ YARI AĞIRLIK ✓",{boy:.44,renk:"#13a35a"});yarY.position.set(XT,4.6,0);GT_.add(yarY);
  // KABLO (x=90): 1 km · 400 mm² bakır 3,6 t · alüminyum 1,8 t · fark ≈ 95 damacana
  const XC=90;const GC=new THREE.Group();sc.add(GC);const LK=6;
  const kab=(y,r,h)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,32),std(h,.7,.35));m.rotation.z=PI/2;m.position.set(XC,y,0);GC.add(m);return m};
  const yC=3.5,yA=2.4;const kbC=kab(yC,.16,CU),kbA=kab(yA,.16*Math.sqrt(1.64),AL);
  const tC=dyazi({boy:.42,renk:CU,gen:18,sol:true}),tA=dyazi({boy:.42,renk:"#5a6170",gen:22,sol:true});tC.position.set(XC-3,yC+.5,0);tA.position.set(XC-3,yA+.52,0);GC.add(tC,tA);
  const kmY=yazi("1 KM · 400 MM²",{boy:.3,renk:"#5a6170"});kmY.position.set(XC+1.9,yC+.5,0);GC.add(kmY);
  const ND=95,dam=[];for(let i=0;i<ND;i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(.11,.11,.32,12),std("#5bb6f0",.1,.3,{transparent:true,opacity:.9}));m.position.set(XC-2.7+(i%19)*.3,.2+Math.floor(i/19)*.42,0);GC.add(m);dam.push(m)}
  const daY=dyazi({boy:.42,renk:"#1580bd",gen:18});daY.position.set(XC,-.45,0);GC.add(daY);
  // ACSR (x=120): çelik çekirdek + alüminyum teller
  const XA=120;const GA=new THREE.Group();sc.add(GA);const SR=.28;const tel=[];
  const strand=(x,y,h,kat)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(SR,SR,.5,24),std(h,.7,.35));m.rotation.x=PI/2;m.position.set(XA+x,1.8+y,0);m.userData.kat=kat;GA.add(m);tel.push(m)};
  strand(0,0,CE,0);for(let i=0;i<6;i++){const a=i/6*2*PI;strand(Math.cos(a)*SR*2,Math.sin(a)*SR*2,CE,0)}
  for(let i=0;i<12;i++){const a=i/12*2*PI+.13;strand(Math.cos(a)*SR*4,Math.sin(a)*SR*4,AL,1)}for(let i=0;i<18;i++){const a=i/18*2*PI;strand(Math.cos(a)*SR*6.05,Math.sin(a)*SR*6.05,AL,2)}
  const ceY=yazi("ÇELİK = DAYANIM",{boy:.36,renk:"#16213a"}),alY=yazi("ALÜMİNYUM = İLETİM",{boy:.36,renk:"#1580bd"});ceY.position.set(XA,4.25,0);alY.position.set(XA,-.45,0);GA.add(ceY,alY);
  const A={ana:{t:V3(0,3.4,0),d:21,w:PI/2-.25,p:.1,ky:.1},kes:{t:V3(XK,2.2,0),d:19,w:PI/2,p:.04,ky:.1},ter:{t:V3(XT,2.6,0),d:15,w:PI/2,p:.06,ky:.1},kab:{t:V3(XC,1.5,0),d:16,w:PI/2,p:.04,ky:.1},acsr:{t:V3(XA,1.95,0),d:15,w:PI/2,p:.04,ky:.1}};
  const MP={soru:"ana",iletken:"kes",kalin:"kes",yogun:"ter",hesap:"ter",km:"kab",fark:"kab",celik:"acsr",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.04,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const cuC=new THREE.Color("#e8a020");
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ana";
    const ana=ar==="ana";[d1,d2,...teller,ep,qA,qB,sonY].forEach(x=>x.visible=ana);GK.visible=ar==="kes";GT_.visible=ar==="ter";GC.visible=ar==="kab";GA.visible=ar==="acsr";
    if(ana){for(let i=0;i<NE;i++){const uc=UC[i%4];const q=((t*.12+i*.618)%1);const x=-TX+q*2*TX;EP.set([x,telY(x,uc)+.02,uc.z],i*3);EC.set([cuC.r,cuC.g,cuC.b],i*3)}ep.geometry.attributes.position.needsUpdate=true;ep.geometry.attributes.color.needsUpdate=true;
      qA.visible=qB.visible=mod==="soru";qA.material.opacity=sm(.3,.45,u);qB.material.opacity=sm(.45,.6,u);sonY.visible=mod==="son";sonY.material.opacity=sm(.4,.6,u)}
    if(GK.visible){const kk=mod==="kalin"?eio(sm(.1,.6,u)):0;const rA=lerp(1,Math.sqrt(1/.61),kk);kA.scale.set(rA,1,rA);
      const kb=mod==="iletken"?eio(sm(.1,.55,u)):1;const H=2.0;const hc=H*kb,ha=H*kb*lerp(.61,1,kk);iC.scale.y=Math.max(.001,hc);iC.position.y=2.75+hc/2;iA.scale.y=Math.max(.001,ha);iA.position.y=2.75+ha/2;
      icY.set(String(Math.round(100*kb)));icY.position.set(XK-1.7,2.75+hc+.4,0);iaY.set(kk>.97?"≈ 100 ✓":String(Math.round(lerp(61,100,kk)*kb)));iaY.position.set(XK+1.7,2.75+ha+.4,0);
      kaY.position.y=-.15-(rA-1);kesY.visible=mod==="kalin";kesY.material.opacity=sm(.4,.6,u);kesY.position.y=1.3}
    if(GT_.visible){const hs=mod==="hesap"?eio(sm(.1,.5,u)):0;const vA=lerp(1,1.64,hs);const mC=8.96,mA=2.70*vA;const kg=mod==="yogun"?sm(.15,.6,u):1;
      const th=-.32*(mC-mA)/(mC+mA)*kg;kol.position.set(XT,BY,0);kol.rotation.z=th;
      const uc=s=>V3(XT+s*BL*Math.cos(th),BY+s*BL*Math.sin(th),0);const pL=uc(-1),pR=uc(1);kL.position.set(pL.x,pL.y-1.1,0);kR.position.set(pR.x,pR.y-1.1,0);
      cC.scale.setScalar(S1);cC.position.set(pL.x,pL.y-1.1+.05+S1/2,0);cA.scale.set(S1*vA,S1,S1);cA.position.set(pR.x,pR.y-1.1+.05+S1/2,0);
      wC.set(f2(mC*kg)+" KG");wC.position.set(pL.x,pL.y-1.1+S1+.5,0);wA.set(f2(mA*kg)+" KG");wA.position.set(pR.x,pR.y-1.1+S1+.5,0);
      lt1.visible=mod==="yogun";yarY.visible=mod==="hesap";yarY.material.opacity=sm(.6,.8,u)}
    if(GC.visible){const kc_=mod==="km"?eio(sm(.05,.6,u)):1;kbC.scale.y=Math.max(.001,LK*kc_);kbC.position.x=XC-LK/2+LK*kc_/2;tC.set("BAKIR · "+f1(3.6*kc_)+" TON");
      const ka=mod==="fark"?eio(sm(.05,.45,u)):0;kbA.visible=tA.visible=mod==="fark";kbA.scale.y=Math.max(.001,LK*ka);kbA.position.x=XC-LK/2+LK*ka/2;tA.set("ALÜMİNYUM · "+f1(1.8*ka)+" TON");
      const nd=mod==="fark"?Math.round(ND*sm(.5,.9,u)):0;dam.forEach((m,i)=>m.visible=i<nd);daY.visible=mod==="fark";daY.set("FARK ≈ "+nd+" DAMACANA")}
    if(GA.visible){tel.forEach(m=>{const k=m.userData.kat;const s=k===0?eob(sm(.0,.25,u)):eob(sm(.25+k*.12,.45+k*.12,u));m.scale.setScalar(Math.max(.001,s))});GA.rotation.z=0;
      ceY.material.opacity=sm(.15,.3,u);alY.material.opacity=sm(.55,.7,u)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};


/* ================= MIRANDA: Verona uçurumundan düşüş (NASA APOD: ≈ 20 km, ≈ 12 dk, ≈ 200 km/sa; JPL GM 4,3 km³/s², r 235,8 km → g ≈ 0,077) ================= */
function mirandaTex(){const c=document.createElement("canvas");c.width=1024;c.height=512;const x=c.getContext("2d");x.fillStyle="#b9b6ae";x.fillRect(0,0,1024,512);
  for(let i=0;i<2600;i++){const v=150+Math.floor(rnd()*70);x.fillStyle=`rgba(${v},${v-3},${v-8},.35)`;x.fillRect(rnd()*1024,rnd()*512,3+rnd()*8,2+rnd()*5)}
  x.strokeStyle="rgba(70,70,78,.55)";x.lineWidth=5;for(let k=0;k<7;k++){x.beginPath();for(let i=0;i<=40;i++){const xx=300+i*10,yy=130+k*22+Math.sin(i*.5+k)*8+(i>20?(i-20)*5:(20-i)*5);i?x.lineTo(xx,yy):x.moveTo(xx,yy)}x.stroke()}
  for(let k=0;k<6;k++){x.strokeRect(640+k*14,150+k*14,240-k*28,200-k*28)}
  for(let i=0;i<40;i++){const r=4+rnd()*16;x.beginPath();x.arc(rnd()*1024,rnd()*512,r,0,7);x.strokeStyle="rgba(80,80,88,.5)";x.lineWidth=2;x.stroke()}
  const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;return t}
S.miranda=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);
  sc.add(new THREE.AmbientLight(L("#6a7088"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.4);dl.position.set(6,8,9);sc.add(dl);
  const f0=v=>Math.round(v).toLocaleString("tr-TR");const f2=v=>v.toFixed(2).replace(".",",");const KAYA="#a9a59c",KOYU="#7d7a73";
  // ANA (x=0): uçurum duvarı (üst plato → 10 birim aşağı zemin), düşen astronot, 20 KM ölçüsü, gökte Uranüs
  const HC=10;const duvar=new THREE.Mesh(new THREE.BoxGeometry(6,HC,3),std("#8f8b83",0,.9));duvar.position.set(-3,HC/2,0);sc.add(duvar);
  for(let i=1;i<9;i++){const s=new THREE.Mesh(new THREE.BoxGeometry(.06,.05,3.02),bas(KOYU));s.position.set(-.02,i*HC/9+Math.sin(i*2.1)*.25,0);s.scale.x=1;s.userData.kabuk=1;sc.add(s);
    const s2=new THREE.Mesh(new THREE.BoxGeometry(6.02,.05,.04),bas(KOYU));s2.position.set(-3,s.position.y,1.51);s2.userData.kabuk=1;sc.add(s2)}
  const zem=new THREE.Mesh(new THREE.BoxGeometry(12,.4,3),std(KAYA,0,.9));zem.position.set(1,-.2,0);sc.add(zem);
  const kar=new THREE.Mesh(new THREE.BoxGeometry(3,3.2,3),std(KAYA,0,.9));kar.position.set(5.6,1.6,0);sc.add(kar);
  const kayalar=[];for(let i=0;i<6;i++){const k=new THREE.Mesh(new THREE.IcosahedronGeometry(.18+rnd()*.2,0),std(KOYU,0,.9));k.position.set(1+rnd()*3.5,.1,rnd()*1.2-.6);sc.add(k);kayalar.push(k)}
  const ur=uranusM(1.1);ur.position.set(6.2,9.2,-4);sc.add(ur);const urY=yazi("URANÜS",{boy:.32,renk:"#1580bd"});urY.position.set(6.2,7.4,-4);sc.add(urY);
  const ki=kisiM();ki.scale.setScalar(1.8);ki.astro(true);ki.children.forEach(x=>{if(x.isSprite)x.visible=false});sc.add(ki);const KX=.55;
  const hy=new THREE.Mesh(new THREE.SphereGeometry(1.15,32,20),new THREE.MeshStandardMaterial({color:L("#f0a020"),transparent:true,opacity:.45,roughness:.4}));sc.add(hy);
  const oD=olcu(V3(2.3,HC,0),V3(2.3,0,0),"20 KM","#e0452a",{boy:1.4,yer:V3(.75,.6,0),cent:.25});sc.add(oD);
  const qY=yazi("?",{boy:1.5,renk:"#e0452a"});qY.position.set(2.4,HC+2.4,0);sc.add(qY);
  const tY=dyazi({boy:.95,renk:"#e0452a",gen:9}),vY=dyazi({boy:.8,renk:"#1580bd",gen:12});sc.add(tY,vY);
  const sonY=yazi("≈ 12 DAKİKA",{boy:.62,renk:"#e0452a"});sonY.position.set(4.3,3.3,1);sc.add(sonY);
  const izN=30,izp=pts(izN,.16,false);sc.add(izp);
  // EVEREST (x=30): 20 km uçurum sütunu vs üst üste Everest'ler (20 km = 8 birim)
  const XE=30;const GE=new THREE.Group();sc.add(GE);const SC_=8/20,HE=8.849*SC_;
  const vs=new THREE.Mesh(new THREE.BoxGeometry(1.6,8,1.2),std(KAYA,0,.9));vs.position.set(XE-2.4,4,0);GE.add(vs);
  const vsY=yazi("VERONA · 20 KM",{boy:.6,renk:"#e0452a"});vsY.position.set(XE-2.0,8.6,0);GE.add(vsY);
  const ev=[0,1,2].map(i=>{const e=everestM(HE);e.position.set(XE+1.2,i*HE,0);GE.add(e);return e});
  const cz=cizgi([V3(XE-3.4,8,.7),V3(XE+3.2,8,.7)],"#e0452a",1,.2);GE.add(cz);
  const evS=dyazi({boy:.9,renk:"#16213a",gen:12});evS.position.set(XE+1.2,9.4,0);GE.add(evS);
  const evA=yazi("EVEREST 8.849 M",{boy:.5,renk:"#5a6170"});evA.position.set(XE+3.6,HE*.5,0);GE.add(evA);
  // BOYUT (x=60): Miranda küresi + 500 km çap + İstanbul–Ankara yolu
  const XB=60;const GB=new THREE.Group();sc.add(GB);const RM=2.3;
  const mi=new THREE.Mesh(new THREE.SphereGeometry(RM,64,40),std("#ffffff",0,.9,{map:mirandaTex()}));mi.position.set(XB,2.6,0);GB.add(mi);
  const oB=olcu(V3(XB-RM,-.1,0),V3(XB+RM,-.1,0),"≈ 500 KM","#de8400",{boy:.75,yer:V3(0,-.55,0),cent:.2});GB.add(oB);
  const LY=2*RM*450/500;const yol=new THREE.Mesh(new THREE.BoxGeometry(LY,.08,.5),std("#3a4152",0,.8));yol.position.set(XB,-1.6,0);GB.add(yol);
  const ar=araba();ar.scale.setScalar(.7);GB.add(ar);const yY=yazi("İSTANBUL–ANKARA ≈ 450 KM",{boy:.5,renk:"#1580bd"});yY.position.set(XB,-2.3,0);GB.add(yY);
  const miY=yazi("MİRANDA",{boy:.6,renk:"#16213a"});miY.position.set(XB,5.4,0);GB.add(miY);
  // ÇEKİM (x=90): Dünya 9,81 / Miranda 0,077 okları; tartı 80 kg → 0,63 kg
  const XC=90;const GC=new THREE.Group();sc.add(GC);
  const dun=dunya(1);dun.position.set(XC-2,4.2,0);GC.add(dun);const mk=new THREE.Mesh(new THREE.SphereGeometry(1,40,28),std("#ffffff",0,.9,{map:mirandaTex()}));mk.position.set(XC+2,4.2,0);GC.add(mk);
  const okD=okM("#e0452a",.08),okMi=okM("#e0452a",.08);[okD,okMi].forEach(o=>{o.rotation.z=-PI/2;GC.add(o)});
  const cD=yazi("DÜNYA 9,81",{boy:.55,renk:"#13a35a"}),cM=yazi("MİRANDA 0,077",{boy:.55,renk:"#de8400"});cD.position.set(XC-2,5.75,0);cM.position.set(XC+2,5.75,0);GC.add(cD,cM);
  const orY=yazi("≈ 127 ×",{boy:.7,renk:"#e0452a"});orY.position.set(XC,6.8,0);GC.add(orY);
  const tar=new THREE.Group();tar.position.set(XC-.6,0,0);GC.add(tar);const tb=new THREE.Mesh(new THREE.BoxGeometry(1.4,.18,1),std("#eef1f6",.1,.4));tb.position.y=.09;tar.add(tb);
  const tk=kisiM();tk.scale.setScalar(1.3);tk.position.set(0,.18,0);tar.add(tk);tk.children.forEach(x=>{if(x.isSprite)x.visible=false});
  const tkg=dyazi({boy:.6,renk:"#e0452a",gen:9});tkg.position.set(XC-.6,3.1,0);GC.add(tkg);const sise=siseM();sise.position.set(XC+1.7,0,0);GC.add(sise);
  // SÜRE (x=120): saat kadranı (dakika) + 12 video karesi
  const XS=120;const GS=new THREE.Group();sc.add(GS);const kd=kadranM("#e0452a");kd.scale.setScalar(2);kd.position.set(XS,4.4,0);GS.add(kd);
  const dil=new THREE.Mesh(new THREE.CircleGeometry(1.9,96,PI/2,.0001),bas("#f0a020",{transparent:true,opacity:.7,side:THREE.DoubleSide}));dil.position.set(XS,4.4,.1);GS.add(dil);
  const sY=dyazi({boy:.62,renk:"#e0452a",gen:10});sY.position.set(XS,7.1,0);GS.add(sY);
  const vk=[];for(let i=0;i<12;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.5,.85,.06),std("#c9ccd3",0,.6));m.position.set(XS-2.75+(i%6)*1.1,1.1-Math.floor(i/6)*1.05,0);GS.add(m);
    const pl=new THREE.Mesh(new THREE.ConeGeometry(.13,.2,3),bas("#ffffff"));pl.rotation.z=-PI/2;pl.position.set(m.position.x,m.position.y,.05);pl.userData.kabuk=1;GS.add(pl);vk.push(m)}
  const A={ana:{t:V3(1.2,1.9,0),d:44,w:PI/2-.12,p:.0,ky:0},anaA:{t:V3(1.4,.5,0),d:20,w:PI/2-.12,p:.0,ky:0},ev:{t:V3(XE,1.35,0),d:34,w:PI/2,p:0,ky:0},boy:{t:V3(XB,-1,0),d:26,w:PI/2,p:0,ky:0},
    cek:{t:V3(XC,1.05,0),d:25,w:PI/2,p:0,ky:0},sure:{t:V3(XS,1.2,0),d:24,w:PI/2,p:0,ky:0}};
  const MP={soru:"ana",derin:"ana",everest:"ev",boyut:"boy",cekim:"cek",tarti:"cek",hesap:"sure",dakika:"sure",dus:"ana",son:"anaA"};const BL={anaA:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.04,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k:BL[k]||k}};
  const kisiYer=y=>{ki.position.set(KX,y,0)};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar_=MP[mod]||"ana";const ana=ar_==="ana"||ar_==="anaA";
    GE.visible=ar_==="ev";GB.visible=ar_==="boy";GC.visible=ar_==="cek";GS.visible=ar_==="sure";
    [duvar,zem,kar,ur,urY,ki,oD,qY,tY,vY,sonY,hy,izp].forEach(x=>x.visible=false);
    if(ana){[duvar,zem,kar,ur,urY,ki].forEach(x=>x.visible=true);if(mod==="son"){ur.visible=urY.visible=false}ur.ayar(t,.6);ki.rotation.y=0;ki.poz(0,0);
      if(mod==="soru"){kisiYer(HC);ki.position.x=lerp(-1.2,KX-.15,eio(sm(.05,.5,u)));ki.poz(0,sm(.55,.75,u)*.4);qY.visible=true;qY.material.opacity=sm(.45,.65,u)}
      if(mod==="derin"){kisiYer(HC);ki.position.x=KX-.15;oD.visible=true;oD.ilerle(sm(.05,.6,u))}
      if(mod==="dus"){oD.visible=true;oD.ilerle(1);const f=sm(.04,.92,u);const y=HC*(1-f*f)+.0;ki.position.set(KX+.25,Math.max(.05,y),0);ki.poz(0,.9);ki.rotation.z=Math.sin(t*2)*.1;
        tY.visible=vY.visible=true;const sn=Math.round(720*f);tY.set(Math.floor(sn/60)+":"+String(sn%60).padStart(2,"0")+" DK");tY.position.set(KX-2.6,ki.position.y+2.2,1.6);
        vY.set(f0(200*f)+" KM/SA");vY.position.set(KX-2.6,ki.position.y+1.2,1.6);
        izp.visible=true;const IP=izp.geometry.attributes.position.array,IC=izp.geometry.attributes.color.array;for(let i=0;i<izN;i++){const ff=Math.max(0,f-i*.012);IP.set([KX+.25,HC*(1-ff*ff)+1,0],i*3);const q=(1-i/izN)*(f>0.01?1:0);IC.set([.95*q,.45*q,.1*q],i*3)}izp.geometry.attributes.position.needsUpdate=izp.geometry.attributes.color.needsUpdate=true}
      if(mod==="son"){kisiYer(.05);ki.position.x=KX+.9;ki.poz(0,sm(.3,.5,u)*.9);hy.visible=true;hy.position.set(KX+.9,1.6,0);hy.scale.setScalar(lerp(.3,1.7,eob(sm(.0,.25,u))));hy.material.opacity=.45*(1-sm(.35,.55,u));
        sonY.visible=true;sonY.material.opacity=sm(.05,.25,u)}}
    if(GE.visible){const n=lerp(0,8/HE,eio(sm(.05,.75,u)));ev.forEach((e,i)=>{const k=cl(n-i);e.visible=k>0.001;e.scale.set(1,Math.max(.001,k),1);e.position.y=i*HE});evS.set("≈ "+n.toFixed(1).replace(".",",")+" EVEREST");cz.ilerle(sm(.0,.3,u))}
    if(GB.visible){mi.rotation.y=t*.15;oB.ilerle(sm(.1,.5,u));const k=sm(.5,.9,u);yol.scale.x=Math.max(.001,k);yol.position.x=XB-LY/2+LY*k/2;ar.position.set(XB-LY/2+LY*k,-1.45,0);yY.material.opacity=sm(.6,.8,u)}
    if(GC.visible){dun.ayar(t,{rot:1});mk.rotation.y=t*.2;const cek=mod==="cekim";[dun,mk,okD,okMi,cD,cM,orY].forEach(x=>x.visible=cek);tar.visible=tkg.visible=sise.visible=!cek;
      if(cek){const k=eio(sm(.05,.5,u));okD.boy(1.5*k);okD.position.set(XC-2,3.05,0);okMi.boy(Math.max(.03,1.5/127*k));okMi.position.set(XC+2,3.05,0);orY.material.opacity=sm(.55,.75,u)}
      else{const k=eio(sm(.15,.6,u));const kg=lerp(80,.63,k);tkg.set(kg<10?f2(kg)+" KG":f0(kg)+" KG");sise.visible=u>.62;tk.poz(0,sm(.6,.8,u)*.6)}}
    if(GS.visible){const hs=mod==="hesap";const k=hs?eio(sm(.15,.85,u)):1;const fr=12/60*k;dil.geometry.dispose();dil.geometry=new THREE.CircleGeometry(1.9,96,PI/2-fr*2*PI,Math.max(.0001,fr*2*PI));kd.ibre(fr*2*PI);
      const sn=Math.round(720*k);sY.set(hs?f0(sn)+" SN":"≈ 12 DK");const nv=hs?0:Math.round(12*sm(.35,.9,u));vk.forEach((m,i)=>{m.material.color=L(i<nv?"#f0a020":"#c9ccd3")})}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ================= POWERBANK: 10.000 mAh telefonu kaç kez doldurur? (veri sayfası: 37 Wh 3,7 V; 5 V'ta 5.500 mAh = 27,5 Wh → %74; telefon 19 Wh → ≈ 1,45) ================= */
S.powerbank=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");const f1=v=>v.toFixed(1).replace(".",",");
  const pbM=()=>{const g=new THREE.Group();const b=new THREE.Mesh(M.yuvarlakKutu(1.3,2.5,.42,.2),std("#3a4152",.3,.45));g.add(b);
    const l=yazi("10.000 mAh",{boy:.24,renk:"#ffffff"});l.position.set(0,.3,.35);g.add(l);
    const led=[0,1,2,3].map(i=>{const m=new THREE.Mesh(new THREE.BoxGeometry(.14,.06,.04),bas("#19c46c"));m.position.set(-.27+i*.18,-.85,.28);m.userData.kabuk=1;g.add(m);return m});g.led=led;return g};
  // ANA (x=0): powerbank → kablo → telefon
  const pb=pbM();pb.position.set(-1.7,2.6,0);sc.add(pb);const tf=telefon();tf.scale.setScalar(1.55);tf.position.set(1.6,2.6,0);sc.add(tf);
  const kp=[V3(-1.7,1.3,0),V3(-1.7,.5,.3),V3(0,.3,.5),V3(1.6,.5,.3),V3(1.6,1.4,0)];const kab=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(kp),60,.05,8,false),std("#16213a",0,.6));kab.userData.kabuk=1;sc.add(kab);
  const kcv=new THREE.CatmullRomCurve3(kp);const NE=24,ep=pts(NE,.2,false);sc.add(ep);
  const tfY=yazi("5.000 mAh",{boy:.3,renk:"#1580bd"});tfY.position.set(1.6,4.05,0);sc.add(tfY);
  const q2=yazi("2 KEZ?",{boy:.7,renk:"#e0452a"});q2.position.set(0,4.75,0);sc.add(q2);const sayY=dyazi({boy:.7,renk:"#13a35a",gen:8});sayY.position.set(0,4.75,0);sc.add(sayY);
  // FORMÜL (x=30): mAh × V = Wh, Wh sütunları, su ısıtıcısı
  const XF=16;const GF=new THREE.Group();sc.add(GF);
  const fA=yazi("mAh",{boy:.7,renk:"#1580bd"}),fX=yazi("×",{boy:.8,renk:"#16213a"}),fV=yazi("V",{boy:.8,renk:"#de8400"}),fE=yazi("=",{boy:.8,renk:"#16213a"}),fW=yazi("Wh",{boy:.8,renk:"#13a35a"});
  [fA,fX,fV,fE,fW].forEach((y,i)=>{y.position.set(XF-2.6+i*1.3,3.2,0);GF.add(y)});const fAlt=yazi("ENERJİ = KAPASİTE × GERİLİM",{boy:.3,renk:"#5a6170"});fAlt.position.set(XF,2.2,0);GF.add(fAlt);
  const HS=4.2/37;const sut=(x,h)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(1.1,1,.6),std(h,0,.55));m.position.set(x,0,0);GF.add(m);return m};
  const sP=sut(XF-1.4,"#de8400"),sT1=sut(XF+1.4,"#1580bd"),sT2=sut(XF+1.4,"#5bb6f0");
  const pbk=pbM();pbk.scale.setScalar(.45);pbk.position.set(XF-1.4,-.0,1.2);GF.add(pbk);
  const yP=dyazi({boy:.48,renk:"#de8400",gen:7}),yT=dyazi({boy:.48,renk:"#1580bd",gen:9});GF.add(yP,yT);
  const vP=yazi("3,7 V",{boy:.34,renk:"#5a6170"}),vT=yazi("3,85 V",{boy:.34,renk:"#5a6170"});vP.position.set(XF-1.4,-.45,0);vT.position.set(XF+1.4,-.45,0);GF.add(vP,vT);
  const tk=telefon();tk.scale.setScalar(.55);tk.position.set(XF+2.6,.45,.6);GF.add(tk);tk.ekran.ciz(1);
  const oran=yazi("≈ 1,9 ×",{boy:.6,renk:"#16213a"});oran.position.set(XF+.1,2.4,1);GF.add(oran);
  const cy=caydanlik();cy.scale.setScalar(1.5);cy.position.set(XF+2,0,0);GF.add(cy);const kr=kadranM("#e0452a");kr.scale.setScalar(.8);kr.position.set(XF+2.2,3.0,0);GF.add(kr);
  const krY=dyazi({boy:.42,renk:"#e0452a",gen:8});krY.position.set(XF+2.2,4.15,0);GF.add(krY);const cyY=yazi("2.000 W",{boy:.3,renk:"#5a6170"});cyY.position.set(XF+2,1.7,0);GF.add(cyY);
  // KAYIP (x=60): pil 3,7 V → dönüştürücü → USB 5 V; ısı kaybı
  const XK=32;const GK=new THREE.Group();sc.add(GK);
  const pil=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,1.9,32),std("#de8400",.2,.45));pil.rotation.z=PI/2;pil.scale.setScalar(.72);pil.position.set(XK-2.5,3,0);GK.add(pil);
  const cip=new THREE.Mesh(new THREE.BoxGeometry(1.3,1.3,.5),std("#16213a",.3,.4));cip.position.set(XK,3,0);GK.add(cip);
  for(let i=0;i<4;i++)[-1,1].forEach(s=>{const b=new THREE.Mesh(new THREE.BoxGeometry(.08,.25,.08),std("#b8bec8",.8,.3));b.position.set(XK-.45+i*.3,3+s*.77,0);GK.add(b)});
  const usb=new THREE.Mesh(new THREE.BoxGeometry(1.1,.5,.8),std("#b8bec8",.8,.3));usb.position.set(XK+2.4,3,0);GK.add(usb);const usbI=new THREE.Mesh(new THREE.BoxGeometry(.8,.22,.82),bas("#16213a"));usbI.position.copy(usb.position);usbI.userData.kabuk=1;GK.add(usbI);
  GK.add(cizgi([V3(XK-1.8,3,0),V3(XK-.65,3,0)],"#16213a",1),cizgi([V3(XK+.65,3,0),V3(XK+1.85,3,0)],"#16213a",1));
  const k1=yazi("PİL 3,7 V",{boy:.32,renk:"#de8400"}),k2=yazi("DÖNÜŞTÜRÜCÜ",{boy:.3,renk:"#16213a"}),k3=yazi("USB 5 V",{boy:.32,renk:"#1580bd"});k1.position.set(XK-2.5,2.1,0);k2.position.set(XK,1.9,0);k3.position.set(XK+2.4,2.1,0);GK.add(k1,k2,k3);
  const NP=40,pp=pts(NP,.26,false);GK.add(pp);const hal=[0,1,2].map(i=>{const m=new THREE.Mesh(new THREE.TorusGeometry(.5,.03,6,40),bas("#e0452a",{transparent:true,opacity:0}));m.rotation.x=PI/2;m.position.set(XK,3.9,0);m.userData.kabuk=1;GK.add(m);return m});
  const bW=new THREE.Mesh(new THREE.BoxGeometry(1.4,1,.6),std("#19c46c",0,.55)),bR=new THREE.Mesh(new THREE.BoxGeometry(1.4,1,.6),std("#e0452a",0,.55));GK.add(bW,bR);
  const bY=dyazi({boy:.46,renk:"#13a35a",gen:9}),rY=yazi("ISI ≈ %26",{boy:.38,renk:"#e0452a"}),tot=yazi("PİL 37 WH",{boy:.34,renk:"#5a6170"});GK.add(bY,rY,tot);
  // SONUÇ (x=90): 27,5 Wh → 1 dolu + 0,45 telefon
  const XS=48;const GS=new THREE.Group();sc.add(GS);const t1=telefon(),t2=telefon();[t1,t2].forEach((x,i)=>{x.scale.setScalar(1.5);x.position.set(XS-1.3+i*2.6,2.4,0);GS.add(x)});
  const sY=dyazi({boy:.7,renk:"#13a35a",gen:8});sY.position.set(XS,4.7,0);GS.add(sY);const sA=yazi("27,5 WH ÷ 19 WH",{boy:.32,renk:"#5a6170"});sA.position.set(XS,4.05,0);GS.add(sA);
  const A={ana:{t:V3(0,1.0,0),d:16,w:PI/2-.15,p:.05,ky:0},for:{t:V3(XF,.75,0),d:17.5,w:PI/2,p:.03,ky:0},kay:{t:V3(XK,.95,0),d:17,w:PI/2,p:.03,ky:0},son:{t:V3(XS,1.7,0),d:13,w:PI/2,p:.03,ky:0}};
  const MP={soru:"ana",mah:"for",pil:"for",kiyas:"for",tel:"for",kagit:"for",usb:"kay",cikis:"kay",hesap:"son",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.04,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const sari=new THREE.Color("#e8a020"),kir=new THREE.Color("#e0452a");
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ana";const ana=ar==="ana";
    [pb,tf,kab,ep,tfY,q2,sayY].forEach(x=>x.visible=ana);GF.visible=ar==="for";GK.visible=ar==="kay";GS.visible=ar==="son";
    if(ana){const EP=ep.geometry.attributes.position.array,EC=ep.geometry.attributes.color.array;for(let i=0;i<NE;i++){const p=kcv.getPoint((t*.35+i/NE)%1);EP.set([p.x,p.y,p.z],i*3);EC.set([sari.r,sari.g,sari.b],i*3)}ep.geometry.attributes.position.needsUpdate=ep.geometry.attributes.color.needsUpdate=true;
      if(mod==="soru"){const k=sm(.1,.7,u);tf.ekran.ciz(k);q2.visible=true;q2.material.opacity=sm(.55,.75,u);sayY.visible=false;pb.led.forEach((l,i)=>l.visible=i<4-Math.floor(k*2))}
      else{q2.visible=false;const a=sm(.0,.4,u),b=sm(.45,.8,u);const k=b>0?.45*b:a;tf.ekran.ciz(k);sayY.set(b>0?"≈ "+(1+.45*b).toFixed(2).replace(".",",")+" ×":"1 ×");sayY.visible=u>.05;pb.led.forEach((l,i)=>l.visible=b>=1?false:i<4-Math.floor(a*2+b*2))}}
    if(GF.visible){const m_=mod;[fA,fX,fV,fE,fW,fAlt].forEach((y,i)=>{y.visible=m_==="mah";y.material.opacity=sm(.08+i*.1,.2+i*.1,u)});
      const showP=m_!=="mah",showT=m_==="tel"||m_==="kagit";const kP=m_==="pil"?eio(sm(.3,.8,u)):1;const hP=37*HS*kP;[sP,pbk,yP,vP].forEach(x=>x.visible=showP);sP.scale.y=Math.max(.001,hP);sP.position.y=hP/2;yP.set(f0(37*kP)+" WH");yP.position.set(XF-1.4,hP+.45,0);vP.position.y=hP+.95;
      const kT=m_==="tel"?eio(sm(.3,.8,u)):1;const hT=19.25*HS*kT;[sT1,yT,vT,tk].forEach(x=>x.visible=showT);sT1.scale.y=Math.max(.001,hT);sT1.position.y=hT/2;yT.set("≈ "+f0(19*kT)+" WH");yT.position.set(XF+1.4,(m_==="kagit"?37*HS:hT)+.45,0);vT.position.y=(m_==="kagit"?37*HS:hT)+.95;
      const k2=m_==="kagit"?eio(sm(.15,.6,u)):0;sT2.visible=k2>0;sT2.scale.y=Math.max(.001,19.25*HS*.92*k2);sT2.position.y=hT+19.25*HS*.92*k2/2;oran.visible=m_==="kagit";oran.material.opacity=sm(.6,.8,u);if(m_==="kagit")yT.set("2 × 19 WH");
      const ky=m_==="kiyas";[cy,kr,krY,cyY].forEach(x=>x.visible=ky);if(ky){const s=60*eio(sm(.15,.85,u));kr.ibre(s/60*2*PI);krY.set("≈ "+Math.round(s)+" SN")}}
    if(GK.visible){const ck=mod==="cikis";const PP=pp.geometry.attributes.position.array,PC=pp.geometry.attributes.color.array;
      for(let i=0;i<NP;i++){const q=(t*.25+i/NP)%1;const isi=i%4===0;let x,y;if(q<.5||!isi){x=XK-1.8+q*4.2;y=3}else{x=XK+(q-.5)*.8;y=3+(q-.5)*5}const c_=isi&&q>=.5?kir:sari;PP.set([x,y,.35],i*3);PC.set([c_.r,c_.g,c_.b],i*3)}
      pp.geometry.attributes.position.needsUpdate=pp.geometry.attributes.color.needsUpdate=true;pp.visible=!ck;hal.forEach((h,i)=>{const f=(t*.6+i/3)%1;h.visible=!ck;h.scale.setScalar(.6+f*1.4);h.position.y=3.8+f*1.2;h.material.opacity=(1-f)*.8*sm(.2,.4,u)});
      [pil,cip,usb,usbI,k1,k2,k3].forEach(x=>x.visible=!ck);GK.children.forEach(x=>{if(x.isLine)x.visible=!ck});
      [bW,bR,bY,rY,tot].forEach(x=>x.visible=ck);if(ck){const H=3.6;const kw=eio(sm(.1,.5,u)),kr_=eio(sm(.5,.8,u));const hw=27.5/37*H*kw,hr=9.5/37*H*kr_;bW.scale.y=Math.max(.001,hw);bW.position.set(XK,.6+hw/2,0);
        bR.scale.y=Math.max(.001,hr);bR.position.set(XK,.6+27.5/37*H+hr/2,0);bR.visible=kr_>0;bY.set(f1(27.5*kw)+" WH");bY.position.set(XK+2.0,.6+hw/2,0);rY.position.set(XK+2.0,.6+27.5/37*H+hr/2,0);rY.material.opacity=sm(.55,.75,u);tot.position.set(XK,.6+H+.5,0);tot.material.opacity=sm(.6,.8,u)}}
    if(GS.visible){const a=sm(.1,.45,u),b=sm(.5,.85,u);t1.ekran.ciz(a);t2.ekran.ciz(.45*b);sY.set("≈ "+f1(Math.round((a+.45*b)*100)/100)+" ×");sY.set("≈ "+(a+.45*b).toFixed(2).replace(".",",")+" ×")}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- KÜTLE: Güneş Sistemi'nin kütlesinin yüzde kaçı Güneş? (terazi, 333.000 Dünya, 447 Dünya ızgarası, 1.000 ₺ jetonları) ---------- */
S.kutle=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);sc.add(new THREE.AmbientLight(L("#5a6a88"),.8));const dl=new THREE.DirectionalLight(L("#ffffff"),1.5);dl.position.set(6,8,10);sc.add(dl);
  const f0=v=>Math.round(v).toLocaleString("tr-TR");const dm=new THREE.Object3D();
  const GZ=[["#9a9a9a",.16],["#e3c27a",.26],["#3d8fd1",.27],["#c1440e",.2],["#d9a066",.62],["#e8cf8a",.52],["#9fe3e6",.36],["#3f62d6",.35]];
  // TERAZİ (x=0)
  const PY=4.4,KL=3.3;const tm=std("#5a6170",.4,.5);const dir=new THREE.Mesh(new THREE.CylinderGeometry(.12,.22,PY,12),tm);dir.position.set(0,PY/2,0);sc.add(dir);
  const ayak=new THREE.Mesh(new THREE.CylinderGeometry(1.1,1.3,.25,24),tm);ayak.position.y=.12;sc.add(ayak);
  const kol=new THREE.Mesh(new THREE.BoxGeometry(2*KL+.4,.16,.22),tm);kol.position.set(0,PY,0);sc.add(kol);
  const kefe=[0,1].map(()=>{const g=new THREE.Group();sc.add(g);g.add(new THREE.Mesh(new THREE.CylinderGeometry(1.5,1.2,.18,32),std("#b8bec8",.6,.35)));
    const ip=[0,1].map(()=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.025,.025,1,6),bas("#16213a"));sc.add(m);return m});return{g,ip}});
  const kG=new THREE.Mesh(new THREE.SphereGeometry(1.25,48,32),std("#ffc23a",0,.6));kG.position.y=1.34;kefe[0].g.add(kG);
  const kP=new THREE.Group();kP.position.y=.2;kefe[1].g.add(kP);let px=-1.15;GZ.forEach(([h,r],i)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(r*.55,24,16),std(h,0,.6));px+=r*.55;m.position.set(px,r*.55,i%2?.25:-.2);px+=r*.55+.02;kP.add(m)});
  const tGY=yazi("GÜNEŞ",{boy:.6,renk:"#de8400"}),tPY=yazi("8 GEZEGEN",{boy:.5,renk:"#1580bd"});sc.add(tGY,tPY);
  const q=yazi("?",{boy:1.6,renk:"#e0452a"});q.position.set(0,PY+1.6,0);sc.add(q);const yS=yazi("%99,8",{boy:1.1,renk:"#de8400"});yS.position.set(0,PY+1.2,0);sc.add(yS);
  // BOY (x=40): dev Güneş + minik Dünya
  const XB=40;const G=gunes(2.4);G.position.set(XB-.8,2.6,0);sc.add(G);const E=dunya(.06);E.position.set(XB+3.4,2.6,1.5);sc.add(E);
  const eh=new THREE.Mesh(new THREE.TorusGeometry(.32,.03,8,40),bas("#e0452a"));eh.position.copy(E.position);eh.userData.bb=1;eh.userData.kabuk=1;sc.add(eh);
  const eY=yazi("DÜNYA",{boy:.42,renk:"#1580bd"});eY.position.copy(E.position).add(V3(0,.75,0));sc.add(eY);
  // KIYAS (x=70): 1 g Dünya küpü vs 333 kg Güneş bloğu
  const XK=70;const kE=kupM("#3d8fd1",.3);kE.position.set(XK-2.6,.15,0);sc.add(kE);const kGs=kupM("#de8400",2.6);kGs.position.set(XK+1.2,1.3,0);sc.add(kGs);
  const kEY=yazi("DÜNYA · 1 G",{boy:.36,renk:"#1580bd"});kEY.position.set(XK-2.6,.85,0);sc.add(kEY);const kGY=yazi("GÜNEŞ · 333 KG",{boy:.42,renk:"#de8400"});kGY.position.set(XK+1.2,3.1,0);sc.add(kGY);
  const zK=new THREE.Mesh(new THREE.BoxGeometry(8,.12,3),std("#c9ccd3",0,.7));zK.position.set(XK,-.06,0);sc.add(zK);
  // GEZEGEN (x=110): 447 Dünya küpü (21 × 22)
  const XG=110,SP=.22,NC=21,NG=447;const gzM=new THREE.InstancedMesh(new THREE.BoxGeometry(SP*.82,SP*.82,SP*.82),std("#ffffff",0,.55),NG);
  const cB=L("#3d8fd1"),cJ=L("#de8400");for(let i=0;i<NG;i++){const x=i%NC,y=Math.floor(i/NC);dm.position.set(XG+(x-(NC-1)/2)*SP,.3+y*SP,0);dm.updateMatrix();gzM.setMatrixAt(i,dm.matrix);gzM.setColorAt(i,cB)}gzM.instanceColor.needsUpdate=true;gzM.count=0;sc.add(gzM);
  const gzS=dyazi({boy:.75,renk:"#1580bd",gen:12});gzS.position.set(XG,6.9,0);gzS.visible=false;sc.add(gzS);
  const pr=new THREE.Group();pr.position.set(XG,8.2,0);pr.visible=false;sc.add(pr);let qx=-2.4;GZ.forEach(([h,r])=>{const m=new THREE.Mesh(new THREE.SphereGeometry(r*.6,24,16),std(h,0,.6));qx+=r*.6;m.position.x=qx;qx+=r*.6+.1;pr.add(m)});
  const jY=yazi("JÜPİTER 318",{boy:.5,renk:"#de8400"}),dY=yazi("DİĞER 7: 129",{boy:.5,renk:"#1580bd"});jY.position.set(XG-1.4,-.35,0);dY.position.set(XG+1.5,-.35,0);sc.add(jY,dY);
  // HESAP (x=150): uzun çubuk + büyüteç; 1.000 jeton (x=190); 1 kuruş (x=230)
  const XH=150,BW=10;const cub=new THREE.Mesh(new THREE.BoxGeometry(1,1,.5),std("#de8400",0,.55));sc.add(cub);const cer=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(BW,1,.5)),new THREE.LineBasicMaterial({color:L("#16213a")}));cer.position.set(XH,3,0);sc.add(cer);
  const sl=new THREE.Mesh(new THREE.BoxGeometry(.06,1,.52),std("#1580bd",0,.5));sl.position.set(XH+BW/2-.03,3,0);sc.add(sl);
  const bz=new THREE.Mesh(new THREE.TorusGeometry(.8,.05,8,48),bas("#e0452a"));bz.position.set(XH+BW/2,3,.3);bz.userData.kabuk=1;sc.add(bz);
  const bzY=yazi("GEZEGENLER %0,13",{boy:.42,renk:"#1580bd"});bzY.position.set(XH+2.6,1.6,0);sc.add(bzY);const hS=dyazi({boy:.9,renk:"#de8400",gen:8});hS.position.set(XH,4.6,0);sc.add(hS);
  const hGY=yazi("GÜNEŞ",{boy:.5,renk:"#de8400"});hGY.position.set(XH-2,1.8,0);sc.add(hGY);
  const XP=190,PC=40,PR=25,PS=.25;const jt=new THREE.InstancedMesh(new THREE.CylinderGeometry(PS*.44,PS*.44,.05,20),std("#ffffff",.3,.45),PC*PR);
  const cO=L("#e8a020"),cM=L("#1580bd");for(let i=0;i<PC*PR;i++){const x=i%PC,y=Math.floor(i/PC);dm.position.set(XP+(x-(PC-1)/2)*PS,.5+(PR-1-y)*PS,0);dm.rotation.set(PI/2,0,0);dm.updateMatrix();jt.setMatrixAt(i,dm.matrix);jt.setColorAt(i,cO)}jt.instanceColor.needsUpdate=true;jt.count=0;sc.add(jt);
  const jS=dyazi({boy:.75,renk:"#de8400",gen:10});jS.position.set(XP,7.6,0);sc.add(jS);
  const jh=new THREE.Mesh(new THREE.TorusGeometry(.42,.04,8,40),bas("#e0452a"));jh.position.set(XP+(PC-1.5-(PC-1)/2)*PS,.5,.1);jh.userData.kabuk=1;sc.add(jh);
  const jhY=yazi("GEZEGENLER < 1,5 ₺",{boy:.4,renk:"#1580bd"});jhY.position.set(XP+2.6,-.3,0);sc.add(jhY);
  const XD=230;const kur=new THREE.Mesh(new THREE.CylinderGeometry(1.6,1.6,.16,64),std("#d4a24a",.6,.35));kur.rotation.x=PI/2;kur.position.set(XD,3,0);sc.add(kur);
  const dil=new THREE.Mesh(new THREE.CylinderGeometry(1.62,1.62,.18,48,1,false,0,.3*2*PI),std("#1580bd",0,.5));dil.rotation.x=PI/2;dil.position.set(XD,3,.01);sc.add(dil);
  const kY=yazi("1 KURUŞ",{boy:.55,renk:"#16213a"});kY.position.set(XD,5.0,0);sc.add(kY);const dlY=yazi("DÜNYA ≈ 0,3",{boy:.5,renk:"#1580bd"});dlY.position.set(XD,1.0,0);sc.add(dlY);
  const A={ter:{t:V3(0,2.4,0),d:25,w:PI/2,p:.08,ky:.11},boy:{t:V3(XB+.6,2.6,0),d:24,w:PI/2,p:.04,ky:.11},kiy:{t:V3(XK,1.4,0),d:21,w:PI/2,p:.25,ky:.11},
    gez:{t:V3(XG,2.6,0),d:21,w:PI/2,p:.03,ky:.11},hes:{t:V3(XH,3,0),d:22,w:PI/2,p:.03,ky:.11},par:{t:V3(XP,3.4,0),d:24,w:PI/2,p:.02,ky:.11},kur:{t:V3(XD,3,0),d:17,w:PI/2,p:.02,ky:.11}};
  const MP={soru:"ter",gunes:"boy",kiyas:"kiy",gezegen:"gez",jupiter:"gez",hesap:"hes",para:"par",dunya:"kur",son:"ter"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ter",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.04,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ter";
    // terazi
    const th=mod==="son"?lerp(0,.36,eob(sm(.05,.4,u))):Math.sin(t*1.6)*.12;kol.rotation.z=th;
    kefe.forEach((k,i)=>{const sx=i?1:-1;const uc=V3(sx*KL*Math.cos(th),PY+sx*KL*Math.sin(th),0);k.g.position.copy(uc).add(V3(0,-2.4,0));segAyar(k.ip[0],uc,k.g.position.clone().add(V3(-1.3,.05,0)));segAyar(k.ip[1],uc,k.g.position.clone().add(V3(1.3,.05,0)))});
    tGY.position.copy(kefe[0].g.position).add(V3(0,-.75,0));tPY.position.copy(kefe[1].g.position).add(V3(0,-.75,0));q.visible=mod==="soru";q.material.opacity=sm(.3,.5,u);yS.visible=mod==="son";yS.material.opacity=sm(.25,.45,u);
    // boy
    G.ayar(t,1);E.ayar(t);eh.scale.setScalar(1+.12*Math.sin(t*4));
    // kıyas
    const kk=mod==="kiyas"?eob(sm(.3,.6,u)):1;kGs.scale.setScalar(Math.max(.001,kk));kGs.position.y=1.3*kk;kGY.material.opacity=sm(.55,.7,u);
    // gezegen ızgarası
    pr.visible=false;if(mod==="gezegen"){const n=Math.round(NG*eio(sm(.15,.85,u)));gzM.count=n;gzS.set("≈ "+f0(n)+" DÜNYA");for(let i=0;i<NG;i++)gzM.setColorAt(i,cB);const f=1-sm(.12,.3,u);pr.visible=f>.01;pr.position.set(XG,2.6-(1-f)*2,1);pr.scale.setScalar(1.6*Math.max(.01,f))}
    else if(mod==="jupiter"){gzM.count=NG;const n=Math.round(318*eio(sm(.1,.6,u)));for(let i=0;i<NG;i++)gzM.setColorAt(i,i<n?cJ:cB);gzS.set("JÜPİTER "+f0(n))}
    gzM.instanceColor.needsUpdate=true;jY.visible=dY.visible=mod==="jupiter";jY.material.opacity=dY.material.opacity=sm(.55,.7,u);pr.children.forEach((m,i)=>m.rotation.y=t+i);
    // hesap
    const hk=eio(sm(.1,.75,u));const w=BW*.9987*hk;cub.scale.set(Math.max(.001,w),1,.5);cub.position.set(XH-BW/2+w/2,3,0);hS.set("%"+(99.8*hk).toFixed(1).replace(".",","));
    const bk=sm(.75,.9,u);bz.visible=bzY.visible=sl.visible=bk>0;bz.scale.setScalar(.3+bk*.7);bzY.material.opacity=bk;
    // jetonlar
    if(mod==="para"){const n=Math.round(1000*eio(sm(.05,.55,u)));jt.count=n;jS.set(f0(n)+" ₺");const b=sm(.62,.8,u);for(let i=0;i<1000;i++)jt.setColorAt(i,i>=998&&b>0?cO.clone().lerp(cM,i===999?b:b*.5):cO);jt.instanceColor.needsUpdate=true;jh.visible=jhY.visible=b>0;jhY.material.opacity=b;jh.scale.setScalar(.4+b*.6)}
    // kuruş
    dil.visible=mod==="dunya"&&u>.3;dlY.material.opacity=sm(.35,.55,u);kur.rotation.y=0;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- GEMİ: 1 ton çelik küp batar, aynı çelikten kutu yüzer (Arşimet) ---------- */
S.gemi=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");
  const celik=()=>std("#8a93a3",.7,.35);
  // ANA (x=0): su tankı (1 birim = 1 m), su yüzeyi y=WY
  const TW=6,TD=3.2,TH=3,WY=2.4;const tank=new THREE.Group();sc.add(tank);
  const camM=new THREE.MeshStandardMaterial({color:L("#cfe9ff"),transparent:true,opacity:.18,roughness:.1,depthWrite:false});const kab=new THREE.Mesh(new THREE.BoxGeometry(TW,TH,TD),camM);kab.position.y=TH/2;tank.add(kab);
  const suM_=new THREE.MeshStandardMaterial({color:L("#5bb6f0"),transparent:true,opacity:.42,roughness:.3,depthWrite:false});const su=new THREE.Mesh(new THREE.BoxGeometry(TW-.04,WY,TD-.04),suM_);su.position.y=WY/2;su.userData.kabuk=1;tank.add(su);
  const yuz=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.PlaneGeometry(TW-.04,TD-.04)),new THREE.LineBasicMaterial({color:L("#1580bd")}));yuz.rotation.x=-PI/2;yuz.position.y=WY;tank.add(yuz);
  const kup=new THREE.Mesh(new THREE.BoxGeometry(.5,.5,.5),celik());sc.add(kup);const kupY=yazi("1 TON ÇELİK",{boy:.32,renk:"#16213a"});sc.add(kupY);
  // açık kutu 2 × 2 × 1 (sac 4 cm gösterim)
  const kutuM=()=>{const g=new THREE.Group();const m=celik(),s=.05;const p=(w,h,d,x,y,z)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.position.set(x,y,z);g.add(b)};
    p(2,s,2,0,s/2,0);p(2,1,s,0,.5,1-s/2);p(2,1,s,0,.5,-1+s/2);p(s,1,2,1-s/2,.5,0);p(s,1,2,-1+s/2,.5,0);return g};
  const kutu=kutuM();sc.add(kutu);
  const hava=new THREE.Mesh(new THREE.BoxGeometry(1.88,.9,1.88),new THREE.MeshBasicMaterial({color:L("#ffffff"),transparent:true,opacity:.0,depthWrite:false}));hava.userData.kabuk=1;kutu.add(hava);hava.position.y=.52;
  const havaY=yazi("HAVA",{boy:.42,renk:"#1580bd"});kutu.add(havaY);havaY.position.set(0,.55,0);
  const yuk=[];for(let i=0;i<6;i++){const b=new THREE.Mesh(new THREE.BoxGeometry(.75,.42,.75),std("#c98a3a",0,.7));b.position.set(-.45+(i%2)*.9,.27+Math.floor(i/4)*.44,-.45+Math.floor((i%4)/2)*.9);kutu.add(b);yuk.push(b)}
  const okA=okM("#e0452a",.07),okY=okM("#1580bd",.07);okA.rotation.z=-PI/2;okY.rotation.z=PI/2;sc.add(okA,okY);
  const aY=dyazi({boy:.4,renk:"#e0452a",gen:9}),iY=dyazi({boy:.4,renk:"#1580bd",gen:9});sc.add(aY,iY);
  const hay=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshStandardMaterial({color:L("#1580bd"),transparent:true,opacity:.35,depthWrite:false}));sc.add(hay);
  const dS=dyazi({boy:.5,renk:"#1580bd",gen:8});sc.add(dS);const cet=olcu(V3(0,0,0),V3(0,1,0),"","#e0452a",{});sc.add(cet);
  const q=yazi("?",{boy:1.2,renk:"#e0452a"});q.position.set(0,4.6,0);sc.add(q);const bY=yazi("BATAR",{boy:.5,renk:"#e0452a"});sc.add(bY);const yY=yazi("YÜZER",{boy:.5,renk:"#13a35a"});sc.add(yY);
  // YOĞUNLUK (x=30): 1 L su küpü vs 1 L çelik küpü + sütunlar
  const XY=16;const GY=new THREE.Group();sc.add(GY);const kS=kupM("#5bb6f0",1),kC=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),celik());kS.position.set(XY-1.6,.5,0);kC.position.set(XY+1.6,.5,0);GY.add(kS,kC);
  const ys=yazi("1 L SU",{boy:.36,renk:"#1580bd"}),yc=yazi("1 L ÇELİK",{boy:.36,renk:"#16213a"});ys.position.set(XY-1.6,.5,.7);yc.position.set(XY+1.6,.5,.7);GY.add(ys,yc);
  const sS=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.5),std("#5bb6f0",0,.55)),sC=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.5),std("#5a6170",.4,.5));GY.add(sS,sC);
  const ysS=dyazi({boy:.42,renk:"#1580bd",gen:10}),ysC=dyazi({boy:.42,renk:"#16213a",gen:14});GY.add(ysS,ysC);
  // KÜP → KUTU (x=60)
  const XK=-16;const GK=new THREE.Group();sc.add(GK);const kk=new THREE.Mesh(new THREE.BoxGeometry(.5,.5,.5),celik());kk.position.set(XK-1.9,.25,0);GK.add(kk);
  const oK=olcu(V3(XK-2.15,-.02,.6),V3(XK-1.65,-.02,.6),"50 CM","#e0452a",{boy:.3,yer:V3(0,-.3,0),cent:.08});GK.add(oK);
  const kisi=kisiM();kisi.position.set(XK-3.1,0,0);GK.add(kisi);
  const kt=kutuM();kt.position.set(XK+1.2,0,0);GK.add(kt);const o2=olcu(V3(XK+.2,-.02,1.3),V3(XK+2.2,-.02,1.3),"2 M","#e0452a",{boy:.36,yer:V3(0,-.35,0),cent:.12});GK.add(o2);
  const o1=olcu(V3(XK+2.5,0,1),V3(XK+2.5,1,1),"1 M","#e0452a",{boy:.36,yer:V3(.5,0,0),cent:.12});GK.add(o1);const sacY=yazi("SAC ≈ 1 CM",{boy:.32,renk:"#16213a"});sacY.position.set(XK+1.2,1.6,0);GK.add(sacY);
  const A={ana:{t:V3(0,1.7,0),d:16.5,w:PI/2-.2,p:.24,ky:.1},yog:{t:V3(XY,1.8,0),d:13,w:PI/2,p:.16,ky:.12},kup:{t:V3(XK-2.3,.9,0),d:8.5,w:PI/2-.2,p:.15,ky:.16},kut:{t:V3(XK,.8,0),d:10.5,w:PI/2-.25,p:.28,ky:.15}};
  const MP={soru:"ana",yogun:"yog",kup:"kup",itme:"ana",hesap:"ana",kutu:"kut",su:"ana",yuk:"ana",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  const ok=(g,x,y,b)=>{g.position.set(x,y,0);g.boy(b)};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"ana";const ana=ar==="ana";
    [tank,kup,kupY,kutu,okA,okY,aY,iY,hay,dS,cet,q,bY,yY].forEach(x=>x.visible=ana);GY.visible=ar==="yog";GK.visible=ar==="kup"||ar==="kut";
    if(ana){const dal=Math.sin(t*1.5)*.02;
      // küp: soru'da düşüp batar; itme/hesap'ta su içinde
      let ky=.25;const kx=-1.6;if(mod==="soru"){const d=sm(.1,.55,u);ky=lerp(TH+1.2,.25,d*d)}else if(mod==="itme"){ky=1.2}else if(mod==="hesap"){ky=lerp(1.2,.25,eio(sm(.55,.85,u)))}
      kup.visible=mod==="soru"||mod==="itme"||mod==="hesap";kup.position.set(kx,ky,0);kupY.visible=kup.visible;kupY.position.set(kx,ky+.55,0);
      // kutu: yüzer; batma derinliği
      let dep=.25;if(mod==="soru")dep=.25;else if(mod==="su")dep=lerp(0,.25,eio(sm(.1,.6,u)));else if(mod==="yuk")dep=lerp(.25,.98,eio(sm(.25,.75,u)));else if(mod==="son")dep=.25;
      const kxB=mod==="soru"||mod==="son"?1.4:0.4;kutu.visible=mod==="soru"||mod==="su"||mod==="yuk"||mod==="son";kutu.position.set(kxB,WY-dep+dal,0);
      const ny=mod==="yuk"?Math.round(6*sm(.05,.3,u)):0;yuk.forEach((b,i)=>b.visible=i<ny);havaY.visible=mod==="son";havaY.material.opacity=sm(.3,.5,u);
      q.visible=mod==="soru";q.material.opacity=sm(.6,.8,u);bY.visible=mod==="soru"||mod==="hesap";bY.position.set(kx,mod==="hesap"?3.5:-.45,1.7);bY.material.opacity=mod==="hesap"?sm(.75,.9,u):sm(.5,.65,u);
      yY.visible=mod==="soru"||mod==="su";yY.position.set(kxB,WY+1.3,0);yY.material.opacity=mod==="su"?sm(.65,.8,u):sm(.5,.65,u);
      // oklar
      const okv=mod==="itme"||mod==="hesap";okA.visible=okY.visible=aY.visible=iY.visible=okv||mod==="su"||mod==="yuk";
      if(okv){const s=sm(.1,.4,u);ok(okA,kx-.12,ky-.28,1.9*s);ok(okY,kx+.12,ky+.28,.25*s);aY.set("1.000 KG");iY.set(mod==="hesap"?"127 KG":"İTME");aY.position.set(kx-1.0,ky-1.3,0);iY.position.set(kx+1.0,ky+.9,0)}
      else if(mod==="su"||mod==="yuk"){const W=mod==="yuk"?4:1,I=mod==="yuk"?lerp(1,4,eio(sm(.25,.75,u))):lerp(0,1,eio(sm(.1,.6,u)));const bx=kxB+1.35;const lw=(mod==="yuk"?1.0:.6)*sm(.05,.3,u),li=(mod==="yuk"?.33:.6)*I;ok(okA,bx,WY-dep+1.15+lw,lw);ok(okY,bx+.35,WY-dep-.15-li,li);
        aY.set(mod==="yuk"?"4 TON":"1 TON");iY.set(f0(I*(mod==="yuk"?1000:1000))+" KG");aY.position.set(bx-.1,WY-dep+1.5+lw,0);iY.position.set(bx+1.0,WY-dep-.5-li,0);aY.material.opacity=iY.material.opacity=sm(.1,.3,u)}
      // taşan su hayaleti
      hay.visible=mod==="itme"||mod==="hesap"||mod==="su";if(mod==="su"){const h=dep;hay.scale.set(2,Math.max(.001,h),2);hay.position.set(kxB,WY-h/2,0);hay.visible=h>.01}else if(hay.visible){hay.scale.set(.56,.56,.56);hay.position.set(kx,ky,0);hay.material.opacity=.35*sm(.2,.4,u)}
      dS.visible=mod==="su";dS.position.set(kxB-1.6,WY-.1,1.2);dS.set(f0(dep*100)+" CM");
      cet.visible=mod==="su";if(cet.visible){cet.position.set(kxB-1.1,WY-dep,1.05);cet.scale.set(1,Math.max(.001,dep),1);cet.ilerle(1)}}
    if(GY.visible){const k=eio(sm(.1,.6,u)),H=1.9/7.85;sS.scale.y=Math.max(.001,1*H*k);sS.position.set(XY-1.6,1+sS.scale.y/2+.05,0);const kc=eio(sm(.4,.9,u));sC.scale.y=Math.max(.001,7.85*H*kc);sC.position.set(XY+1.6,1+sC.scale.y/2+.05,0);
      ysS.set((k).toFixed(0)+" KG");ysS.position.set(XY-1.6,1.5+sS.scale.y,0);ysC.set((7.85*kc).toFixed(2).replace(".",",")+" KG");ysC.position.set(XY+1.6,1.5+sC.scale.y,0);ysC.visible=kc>.01}
    if(GK.visible){const kut=ar==="kut";kk.visible=oK.visible=kisi.visible=!kut||u<.3;oK.ilerle(ar==="kup"?sm(.2,.6,u):1);const g=kut?eob(sm(.25,.6,u)):0;kt.visible=g>0;kt.scale.setScalar(Math.max(.001,g));
      o2.visible=o1.visible=sacY.visible=kut;o2.ilerle(sm(.5,.75,u));o1.ilerle(sm(.6,.85,u));sacY.material.opacity=sm(.7,.85,u);if(kut)kk.scale.setScalar(Math.max(.001,1-sm(.1,.3,u)));else kk.scale.setScalar(1)}
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- MEVSİM: Dünya Güneş'e en yakınken neden kış? (NASA Space Place / USNO: günberi ocak ≈ 147,1, günöte temmuz ≈ 152,1 milyon km; eğiklik 23,4°; İstanbul öğle Güneşi 26° / 72°, gündüz 9 / 15 sa) ---------- */
S.mevsim=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);sc.add(new THREE.AmbientLight(L("#5a6a88"),.8));
  const f0=v=>Math.round(v).toLocaleString("tr-TR");const f1=v=>v.toFixed(1).replace(".",",");const TLT=23.4*PI/180;
  // YÖRÜNGE (x=0): Güneş merkezde, abartılı elips (sol = günberi / ocak, sağ = günöte / temmuz)
  const G=gunes(1.3);sc.add(G);const RP=4.8,RA=5.6,a_=(RP+RA)/2,ex=(RA-RP)/2,b_=Math.sqrt(RP*RA);
  const yp=th=>V3(Math.sin(th)*b_,0,-ex+Math.cos(th)*a_);// th=0 → günberi (z=+RP, ekranda alt), th=PI → günöte (z=−RA, üst)
  const yo=[];for(let i=0;i<=200;i++)yo.push(yp(i/200*2*PI));sc.add(cizgi(yo,"#1580bd",.5,.25));
  const dl=new THREE.PointLight(L("#ffffff"),1.6,0,0);sc.add(dl);
  const dunyaE=(r)=>{const g=new THREE.Group();const e=dunya(r);g.add(e);const ax=new THREE.Mesh(new THREE.CylinderGeometry(r*.05,r*.05,r*3.2,8),bas("#e0452a"));ax.userData.kabuk=1;g.add(ax);
    const np=new THREE.Mesh(new THREE.SphereGeometry(r*.12,10,8),bas("#e0452a"));np.position.y=r*1.6;np.userData.kabuk=1;g.add(np);g.rotation.x=TLT;g.e=e;return g};
  const E=dunyaE(.75);sc.add(E);const E2=dunyaE(.75);E2.position.copy(yp(PI));sc.add(E2);
  const oc=yazi("OCAK",{boy:.8,renk:"#e0452a"}),tm=yazi("TEMMUZ",{boy:.8,renk:"#1580bd"});oc.position.copy(yp(0)).add(V3(2.2,.3,0));tm.position.copy(yp(PI)).add(V3(2.6,.3,0));sc.add(oc,tm);
  const q=yazi("?",{boy:1.4,renk:"#e0452a"});q.position.set(0,2.8,0);sc.add(q);
  const oP=olcu(V3(-.9,.05,1.4),V3(-.9,.05,RP-.8),"147 MİLYON KM","#e0452a",{boy:.5,yer:V3(-2.4,0,0),n:V3(0,1,0),cent:.3});sc.add(oP);
  const oA=olcu(V3(-.9,.05,-1.4),V3(-.9,.05,-RA+.8),"152 MİLYON KM","#1580bd",{boy:.5,yer:V3(-2.4,0,0),n:V3(0,1,0),cent:.3});sc.add(oA);
  const nk=yazi("ÖLÇEKSİZ",{boy:.35,renk:"#5a6170"});nk.position.set(0,-.2,RP+1.6);sc.add(nk);
  const kY=yazi("KUZEY: KIŞ ❄",{boy:.55,renk:"#1580bd"}),gY=yazi("GÜNEY: YAZ ☀",{boy:.55,renk:"#de8400"});sc.add(kY,gY);
  // eksen açısı (Dünya yakın planı)
  const dik=cizgi([V3(0,-1.0,0),V3(0,1.0,0)],"#5a6170",1,.08);sc.add(dik);
  const ayP=[];for(let i=0;i<=30;i++){const a=i/30*TLT;ayP.push(V3(0,Math.cos(a)*.95,Math.sin(a)*.95))}const ayc=cizgi(ayP,"#de8400",1);sc.add(ayc);
  const eY=dyazi({boy:.42,renk:"#de8400",gen:7});sc.add(eY);const gOk=yazi("GÜNEŞ →",{boy:.38,renk:"#de8400"});sc.add(gOk);
  // FARK (x=60): Dünya + 13 Ay yolu
  const XF=60;const fE=dunya(.32);fE.position.set(XF-3.0,1.2,0);sc.add(fE);const aylar=[];for(let i=0;i<13;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.11,16,12),std("#b9bcc4",0,.8));m.position.set(XF-3.0+(i+1)*.44,1.2,0);sc.add(m);aylar.push(m);
    const l=cizgi([V3(XF-3.0+i*.44+.14,1.2,0),V3(XF-3.0+(i+1)*.44-.13,1.2,0)],"#5a6170",1,.04);sc.add(l);m.l=l}
  const fS=dyazi({boy:.8,renk:"#e0452a",gen:10});fS.position.set(XF,2.4,0);sc.add(fS);const fY=yazi("1 ARALIK = DÜNYA–AY YOLU",{boy:.28,renk:"#5a6170"});fY.position.set(XF,.4,0);sc.add(fY);
  // IŞIK (x=100): Güneş + iki sütun (107 / 100)
  const XI=100;const iG=gunes(.6);iG.position.set(XI,3.7,0);sc.add(iG);const BW=1.1,BH=1.8;
  const sO=new THREE.Mesh(new THREE.BoxGeometry(BW,1,.7),std("#de8400",0,.55)),sT=new THREE.Mesh(new THREE.BoxGeometry(BW,1,.7),std("#1580bd",0,.55));sc.add(sO,sT);
  const sOY=dyazi({boy:.5,renk:"#e0452a",gen:8}),sTY=dyazi({boy:.5,renk:"#1580bd",gen:8});sc.add(sOY,sTY);const sO2=yazi("OCAK",{boy:.45,renk:"#e0452a"}),sT2=yazi("TEMMUZ",{boy:.45,renk:"#1580bd"});sO2.position.set(XI-1.3,-.4,0);sT2.position.set(XI+1.3,-.4,0);sc.add(sO2,sT2);
  const isinlar=[];for(let i=0;i<10;i++){const l=cizgi([V3(0,0,0),V3(0,1,0)],"#f0a020",.8);sc.add(l);isinlar.push(l)}
  // AÇI (x=140): zemin + kişi + iki Güneş
  const XA=140;const zA=new THREE.Mesh(new THREE.BoxGeometry(12,.12,3),std("#c9ccd3",0,.8));zA.position.set(XA,-.06,0);sc.add(zA);const ks=kisiM({giy:"#e0452a"});ks.position.set(XA-1.5,0,0);sc.add(ks);
  const ist=yazi("İSTANBUL · 41° K",{boy:.38,renk:"#16213a"});ist.position.set(XA-.7,-.55,1.2);sc.add(ist);const RS=4.2;const P0=V3(XA-1.5,0,0);
  const gK=gunes(.45),gY_=gunes(.45);sc.add(gK,gY_);const aK=26*PI/180,aY=72*PI/180;gK.position.copy(P0).add(V3(Math.cos(aK)*RS,Math.sin(aK)*RS,0));gY_.position.copy(P0).add(V3(Math.cos(aY)*RS,Math.sin(aY)*RS,0));
  const rK=cizgi([gK.position.clone(),P0.clone().add(V3(0,.02,0))],"#1580bd",1,.15),rY=cizgi([gY_.position.clone(),P0.clone().add(V3(0,.02,0))],"#e06a10",1,.15);sc.add(rK,rY);
  const arc=(a,h)=>{const ps=[];for(let i=0;i<=30;i++){const t=i/30*a;ps.push(P0.clone().add(V3(Math.cos(t)*1.6,Math.sin(t)*1.6,0)))}return cizgi(ps,h,1)};const arK=arc(aK,"#1580bd"),arY=arc(aY,"#e06a10");arY.scale.set(1,1,1);sc.add(arK,arY);
  const tK=yazi("ARALIK 26°",{boy:.42,renk:"#1580bd"}),tY=yazi("HAZİRAN 72°",{boy:.42,renk:"#e06a10"});tK.position.copy(gK.position).add(V3(0,-.8,0));tY.position.copy(gY_.position).add(V3(1.9,.1,0));sc.add(tK,tY);
  // YAYILMA (x=180): iki ışık demeti, aynı kesit; kışın ayak izi 2,3 kat
  const XY=180;const zY=new THREE.Mesh(new THREE.BoxGeometry(12,.12,3),std("#c9ccd3",0,.8));zY.position.set(XY,-.06,0);sc.add(zY);
  const demet=(x,a,h)=>{const g=new THREE.Group();const H=3*Math.sin(a),w=1/Math.sin(a);const geo=new THREE.BoxGeometry(w,H,1);geo.translate(0,H/2,0);const P=geo.attributes.position;for(let i=0;i<P.count;i++)P.setX(i,P.getX(i)+P.getY(i)/Math.tan(a));geo.computeVertexNormals();
    const b=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({color:L(h),transparent:true,opacity:.22,depthWrite:false}));b.userData.kabuk=1;g.add(b);
    g.position.set(x,0,0);sc.add(g);const iz_=new THREE.Mesh(new THREE.BoxGeometry(w,.03,1),std(h,0,.6));iz_.position.set(x,.03,0);sc.add(iz_);g.iz=iz_;return g};
  const dY=demet(XY-1.6,aY,"#e06a10"),dK=demet(XY+.6,aK,"#1580bd");
  const dY2=yazi("HAZİRAN",{boy:.42,renk:"#e06a10"}),dK2=yazi("ARALIK",{boy:.42,renk:"#1580bd"});dY2.position.set(XY-1.1,3.3,0);dK2.position.set(XY+2.9,1.9,0);sc.add(dY2,dK2);
  const yS=dyazi({boy:.55,renk:"#1580bd",gen:12});yS.position.set(XY+1.6,.6,1.3);sc.add(yS);const fen=yazi("🔦",{boy:.9});fen.visible=false;
  // GÜN (x=220): iki 24 saatlik kadran (gündüz dilimi)
  const XG=220;const kd=(x,sa,h)=>{const g=new THREE.Group();g.position.set(x,2.4,0);sc.add(g);const z=new THREE.Mesh(new THREE.CircleGeometry(1.1,64),bas("#1b2a4a"));z.userData.kabuk=1;g.add(z);
    const d=new THREE.Mesh(new THREE.CircleGeometry(1.5,64,0,1),bas(h));d.position.z=.01;d.userData.kabuk=1;g.add(d);g.d=d;g.sa=sa;
    for(let i=0;i<24;i++){const a=i/24*2*PI;const m=new THREE.Mesh(new THREE.BoxGeometry(.04,i%6?.12:.25,.02),bas("#ffffff"));m.position.set(Math.sin(a)*1.0,Math.cos(a)*1.0,.03);m.rotation.z=-a;g.add(m)}
    const y=dyazi({boy:.55,renk:h,gen:8});y.position.set(0,-1.6,0);g.add(y);g.y=y;return g};
  const gA=kd(XG-1.35,9,"#ffc23a"),gH=kd(XG+1.35,15,"#ffc23a");const gA2=yazi("ARALIK",{boy:.45,renk:"#1580bd"}),gH2=yazi("HAZİRAN",{boy:.45,renk:"#e06a10"});gA2.position.set(XG-1.35,3.85,0);gH2.position.set(XG+1.35,3.85,0);sc.add(gA2,gH2);
  const A={top:{t:V3(0,0,-.4),d:35,w:PI/2,p:1.0,ky:.07},yak:{t:null,d:7,w:0,p:.06,ky:.08},fark:{t:V3(XF,-.15,0),d:14,w:PI/2,p:.05,ky:0},isik:{t:V3(XI,.45,0),d:15.3,w:PI/2,p:.04,ky:0},
    aci:{t:V3(XA+.9,.64,0),d:15,w:PI/2,p:.04,ky:0},yay:{t:V3(XY+1.15,.6,0),d:14.5,w:PI/2-.12,p:.22,ky:0},gun:{t:V3(XG,1.05,0),d:11.3,w:PI/2,p:.02,ky:0}};
  const MP={soru:"top",mesafe:"top",fark:"fark",isik:"isik",eksen:"yak",aci:"aci",yayil:"yay",gun:"gun",son:"top"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"top",P=A[k];const tt=P.t||yp(0);orb(tq,tt,P.d,P.w+(u||0)*.04,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;const ar=MP[mod]||"top";
    G.ayar(t,1);iG.ayar(t,1);gK.ayar(t,1);gY_.ayar(t,1);E.e.ayar(t,{rot:1});E2.e.ayar(t,{rot:1});fE.ayar(t);
    const th=mod==="soru"?lerp(-1.3,0,eio(sm(.05,.75,u))):(mod==="son"?Math.sin(t*.3)*.04:0);E.position.copy(yp(th));
    const top=ar==="top"||ar==="yak";E2.visible=mod==="mesafe"||mod==="son";tm.visible=E2.visible;oc.visible=mod!=="eksen";q.visible=mod==="soru";q.material.opacity=sm(.6,.8,u);
    oP.visible=mod==="mesafe"||mod==="son";oA.visible=mod==="mesafe"||mod==="son";oP.ilerle(mod==="mesafe"?sm(.05,.4,u):1);oA.ilerle(mod==="mesafe"?sm(.45,.85,u):1);
    kY.visible=gY.visible=mod==="son";kY.position.copy(E.position).add(V3(-2.6,.3,-.6));gY.position.copy(E.position).add(V3(-2.6,.3,.7));kY.material.opacity=sm(.3,.5,u);gY.material.opacity=sm(.45,.65,u);
    dik.visible=ayc.visible=eY.visible=gOk.visible=mod==="eksen";nk.visible=mod!=="eksen";if(mod==="eksen"){const p=E.position;dik.position.copy(p).add(V3(.8,0,0));ayc.position.copy(p).add(V3(.8,0,0));ayc.ilerle(sm(.2,.6,u));eY.set(f1(23.4*sm(.2,.6,u))+"°");eY.visible=false;gOk.visible=false}
    // fark
    const nA=mod==="fark"?Math.round(13*eio(sm(.15,.8,u))):13;aylar.forEach((m,i)=>{m.visible=i<nA;m.l.visible=i<nA});fS.set("× "+nA);
    // ışık
    const kI=mod==="isik"?eio(sm(.1,.6,u)):1;const hO=BH*1.07*kI,hT=BH*kI;sO.scale.y=Math.max(.001,hO);sT.scale.y=Math.max(.001,hT);sO.position.set(XI-1.3,hO/2,0);sT.position.set(XI+1.3,hT/2,0);
    sOY.set("%"+f0(107*kI));sTY.set("%"+f0(100*kI));sOY.position.set(XI-1.3,hO+.32,0);sTY.position.set(XI+1.3,hT+.32,0);
    isinlar.forEach((l,i)=>{const x=XI+(i-4.5)*.3,y=3.0-((t*1.5+i*.37)%1)*1.4;l.position.set(x,y,0);l.scale.set(1,.6,1)});
    // açı
    const ka=mod==="aci"?sm(.1,.45,u):1,ky=mod==="aci"?sm(.5,.85,u):1;rK.ilerle(ka);arK.ilerle(ka);rY.ilerle(ky);arY.ilerle(ky);tK.material.opacity=ka;tY.material.opacity=ky;gY_.visible=ky>.02;
    // yayılma
    const yk=mod==="yayil"?sm(.15,.55,u):1;dK.iz.scale.x=Math.max(.001,lerp(Math.sin(aK),1,yk));yS.set("1 M² → %"+f0(lerp(100,45,mod==="yayil"?sm(.55,.85,u):1)));
    // gün
    [gA,gH].forEach((g,i)=>{const k=mod==="gun"?eio(sm(i?.45:.1,i?.8:.45,u)):1;const s=g.sa*k;g.d.geometry.dispose();g.d.geometry=new THREE.CircleGeometry(1.1,64,PI/2-s/24*PI,Math.max(.001,s/24*2*PI));g.y.set(f0(s)+" SA")});
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- DOĞALGAZ: 1 m³ doğalgaz kaç kWh? (EIA: ≈ 1.036 Btu/ft³ → ≈ 38,6 MJ/m³ ≈ 10,7 kWh; 2 kW ısıtıcı 5 sa 21 dk, ≈ 560 telefon, ≈ 21 gün buzdolabı, ≈ 115 L kaynar su) ---------- */
S.dogalgaz=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");const f1=v=>v.toFixed(1).replace(".",",");
  // ANA (x=0): duvar, kombi, sayaç, sarı boru, 1 m³ kutu
  const duv=new THREE.Mesh(new THREE.BoxGeometry(4.2,3.8,.2),std("#e6e3dc",0,.9));duv.position.set(0,1.9,-1.1);sc.add(duv);
  const kb=new THREE.Mesh(new THREE.BoxGeometry(.9,1.2,.4),std("#f7f8fa",.1,.4));kb.position.set(.2,2.85,-.8);sc.add(kb);const kpen=new THREE.Mesh(new THREE.PlaneGeometry(.5,.38),bas("#1b2233"));kpen.position.set(.2,2.8,-.59);sc.add(kpen);
  const alev=[];for(let i=0;i<5;i++){const a=new THREE.Mesh(new THREE.ConeGeometry(.045,.22,10),bas(i%2?"#8fd0ff":"#2f7fe0"));a.userData.kabuk=1;a.position.set(.02+i*.09,2.7,-.57);sc.add(a);alev.push(a)}
  const kY=yazi("KOMBİ",{boy:.26,renk:"#16213a"});kY.position.set(.2,3.65,-.55);sc.add(kY);
  const say=new THREE.Mesh(new THREE.BoxGeometry(.7,.55,.3),std("#d9dde4",.2,.5));say.position.set(-1.3,1.9,-.85);sc.add(say);const spen=new THREE.Mesh(new THREE.PlaneGeometry(.58,.2),bas("#16213a"));spen.position.set(-1.3,1.98,-.69);sc.add(spen);
  const sS=dyazi({boy:.17,renk:"#ffd45a",gen:10});sS.position.set(-1.3,1.98,-.66);sc.add(sS);const sY=yazi("SAYAÇ",{boy:.22,renk:"#16213a"});sY.position.set(-1.3,1.45,-.6);sc.add(sY);
  const boruM=std("#f2c22a",.3,.5);const bor=(a,b)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.04,.04,1,10),boruM);segAyar(m,a,b);sc.add(m)};
  bor(V3(-2.1,1.9,-.9),V3(-1.65,1.9,-.9));bor(V3(-.95,1.9,-.9),V3(.2,1.9,-.9));bor(V3(.2,1.9,-.9),V3(.2,2.25,-.9));
  const KX=-.2;const kutu=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshStandardMaterial({color:L("#ffe7a0"),transparent:true,opacity:.28,depthWrite:false}));kutu.position.set(KX,.5,0);sc.add(kutu);
  const kE=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1,1,1)),new THREE.LineBasicMaterial({color:L("#de8400")}));kE.position.copy(kutu.position);sc.add(kE);
  const kOl=olcu(V3(KX-.5,0,.62),V3(KX+.5,0,.62),"1 M","#e0452a",{boy:.26,yer:V3(0,-.22,0),cent:.06});sc.add(kOl);const kOl2=olcu(V3(KX+.62,0,.5),V3(KX+.62,1,.5),"1 M","#e0452a",{boy:.26,yer:V3(.3,0,0),cent:.06});sc.add(kOl2);
  const NP=160,gp=pts(NP,.09,false);sc.add(gp);const GPp=gp.geometry.attributes.position.array,GPc=gp.geometry.attributes.color.array;const GD=[];for(let i=0;i<NP;i++)GD.push([rnd(),rnd(),rnd(),rnd()*6.28,.3+rnd()*.7]);
  const ks=kisiM();ks.position.set(KX-1.1,0,.2);sc.add(ks);
  const dm=new THREE.Object3D();const DN=53;const dam=new THREE.InstancedMesh(new THREE.CylinderGeometry(.085,.085,.3,12),std("#3d9be0",0,.3),DN);for(let i=0;i<DN;i++){const x=i%5,z=Math.floor(i/5)%4,y=Math.floor(i/20);dm.position.set(KX-.4+x*.2,.17+y*.33,-.375+z*.25);dm.updateMatrix();dam.setMatrixAt(i,dm.matrix)}dam.count=0;sc.add(dam);
  const dS=dyazi({boy:.35,renk:"#1580bd",gen:12});dS.position.set(KX,1.5,.3);sc.add(dS);
  const q=yazi("? KWH",{boy:.55,renk:"#e0452a"});q.position.set(.2,4.1,-.5);sc.add(q);
  const mS=dyazi({boy:.45,renk:"#e0452a",gen:12});mS.visible=false;
  // kWh sütunu
  const CX=KX+1.55,CH=2.2;const col=new THREE.Mesh(new THREE.BoxGeometry(.5,1,.4),std("#19c46c",0,.5));sc.add(col);const colE=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(.5,CH,.4)),new THREE.LineBasicMaterial({color:L("#16213a")}));colE.position.set(CX,CH/2,0);sc.add(colE);
  const cS=dyazi({boy:.36,renk:"#13a35a",gen:10});sc.add(cS);
  // ISITICI (x=30)
  const XI=30;const ct=caydanlik();ct.scale.setScalar(1.6);ct.position.set(XI,0,0);sc.add(ct);const ctY=yazi("2.000 W",{boy:.34,renk:"#16213a"});ctY.position.set(XI+1.3,.6,0);sc.add(ctY);
  const kd=kadranM("#e0452a");kd.scale.setScalar(.85);kd.position.set(XI,2.6,0);sc.add(kd);const kdS=dyazi({boy:.42,renk:"#e0452a",gen:12});kdS.visible=false;
  const buh=[];for(let i=0;i<6;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.12,10,8),new THREE.MeshBasicMaterial({color:L("#c9ccd3"),transparent:true,opacity:.5,depthWrite:false}));b.userData.kabuk=1;sc.add(b);buh.push(b)}
  // TELEFON (x=60): 560 telefon
  const XT=60,TN=560,TC=28;const tel=new THREE.InstancedMesh(new THREE.BoxGeometry(.12,.22,.03),std("#ffffff",.2,.4),TN);const cG=L("#c9ccd3"),cY=L("#19c46c");
  for(let i=0;i<TN;i++){const x=i%TC,y=Math.floor(i/TC);dm.position.set(XT+(x-(TC-1)/2)*.16,.3+y*.26,0);dm.updateMatrix();tel.setMatrixAt(i,dm.matrix);tel.setColorAt(i,cG)}tel.instanceColor.needsUpdate=true;sc.add(tel);
  const tS=dyazi({boy:.6,renk:"#13a35a",gen:10});tS.visible=false;
  // DOLAP (x=90): buzdolabı + 21 günlük takvim
  const XD=90;const bd=dolapM();bd.scale.setScalar(1.4);bd.position.set(XD-1.5,0,0);sc.add(bd);
  const gunK=[];for(let i=0;i<21;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.3,.3,.06),std("#e3e6ec",0,.6));m.position.set(XD-.4+(i%7)*.36,2.3-Math.floor(i/7)*.36,0);sc.add(m);gunK.push(m)}
  const hY=["1. HAFTA","2. HAFTA","3. HAFTA"].map((s,i)=>{const y=yazi(s,{boy:.22,renk:"#5a6170"});y.visible=false;return y});
  const gS=dyazi({boy:.5,renk:"#1580bd",gen:10});gS.visible=false;sc.add(gS);
  // SU (x=120): 6 damacana dolar
  const XS=120;const sise=[];for(let i=0;i<6;i++){const s=siseM();s.scale.setScalar(1.0);s.position.set(XS-1.6+(i%3)*1.6+(i>2?.8:0)-.4,0,i>2?-1.2:0);sc.add(s);sise.push(s);s.su=s.children[4]}
  const suS=dyazi({boy:.55,renk:"#1580bd",gen:10});suS.visible=false;sc.add(suS);
  const A={ana:{t:V3(0,.6,0),d:13,w:PI/2-.12,p:.12,ky:0},kup:{t:V3(.1,1.9,0),d:9.5,w:PI/2-.12,p:.15,ky:.12},isi:{t:V3(XI,.55,0),d:12.6,w:PI/2,p:.08,ky:0},tel:{t:V3(XT,1.07,0),d:18,w:PI/2,p:.03,ky:0},
    dol:{t:V3(XD-.1,.41,0),d:9.7,w:PI/2,p:.1,ky:0},su:{t:V3(XS,.47,-.5),d:11,w:PI/2,p:.25,ky:0}};
  const MP={soru:"ana",hacim:"ana",isil:"ana",kwh:"ana",isitici:"isi",telefon:"tel",dolap:"dol",su:"su",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    alev.forEach((a,i)=>{a.scale.y=.8+.35*Math.sin(t*14+i*1.7)});
    sS.set(f0(mod==="soru"?lerp(1234,1235,sm(.6,.7,u)):1235)+" M³");q.visible=mod==="soru";q.material.opacity=sm(.5,.7,u);
    // gaz parçacıkları: isil'de kombiye doğru akar
    const ak=mod==="isil"?sm(.1,.8,u):(mod==="kwh"||mod==="son"?1:0);
    for(let i=0;i<NP;i++){const[a,b,cc,ph,sp]=GD[i];let x=KX-.45+((a+t*.05*sp)%1)*.9,y=.05+((b+Math.sin(t*sp+ph)*.05+1)%1)*.9,z=-.45+cc*.9;const f=cl(ak*1.6-(i/NP)*.6);const ex=.2,ey=2.7,ez=-.6;
      x=lerp(x,ex,f);y=lerp(y,ey,f);z=lerp(z,ez,f);GPp.set([x,y,z],i*3);const vis=f<.97?1:0;GPc.set([.95*vis,.6*vis,.1*vis],i*3)}
    gp.geometry.attributes.position.needsUpdate=gp.geometry.attributes.color.needsUpdate=true;
    kutu.material.opacity=.28*(1-ak*.6);
    kOl.visible=kOl2.visible=mod==="hacim";kOl.ilerle(sm(.05,.35,u));kOl2.ilerle(sm(.15,.45,u));ks.visible=mod==="hacim";
    const nd=mod==="hacim"?Math.round(DN*eio(sm(.4,.9,u))):0;dam.count=nd;dS.visible=nd>0;dS.set(nd+" DAMACANA");
    
    const ck=mod==="kwh"?eio(sm(.3,.85,u)):(mod==="son"?1:0);col.visible=colE.visible=cS.visible=mod==="kwh"||mod==="son";const ch=CH*10.7/11*ck;col.scale.y=Math.max(.001,ch);col.position.set(CX,ch/2,0);cS.set(f1(10.7*ck)+" KWH");cS.position.set(CX,CH+.35,0);
    // ısıtıcı
    const ik=mod==="isitici"?eio(sm(.1,.9,u)):1;const dk=5.36*60*ik;kd.ibre(ik*5.36/12*2*PI);kdS.set(Math.floor(dk/60)+" SA "+String(Math.round(dk%60)).padStart(2,"0")+" DK");
    buh.forEach((b,i)=>{const f=(t*.5+i/6)%1;b.position.set(XI+.75+f*.4,1.2+f*.8,0);b.material.opacity=.5*(1-f);b.scale.setScalar(.6+f)});
    // telefon
    const nt=mod==="telefon"?Math.round(TN*eio(sm(.1,.85,u))):TN;for(let i=0;i<TN;i++)tel.setColorAt(i,i<nt?cY:cG);tel.instanceColor.needsUpdate=true;tS.set("≈ "+f0(nt)+" TELEFON");
    // dolap
    const ng=mod==="dolap"?Math.round(21*eio(sm(.1,.85,u))):21;gunK.forEach((m,i)=>m.material.color.copy(L(i<ng?"#1580bd":"#e3e6ec")));gS.set(ng+" GÜN");
    // su
    const sk=mod==="su"?eio(sm(.1,.85,u))*6:6;sise.forEach((s,i)=>{const f=cl(sk-i);s.su.scale.y=Math.max(.001,f);s.su.position.y=.5-(1-f)*.475});suS.set(f0(115*sk/6)+" LİTRE");
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- ZİRVE: merkezden en uzak nokta — Everest mi Chimborazo mu ---------- */
S.zirve=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);sc.add(new THREE.AmbientLight(L("#5a6a88"),.9));const dl=new THREE.DirectionalLight(L("#ffffff"),1.4);dl.position.set(3,5,10);sc.add(dl);
  const f1=v=>v.toFixed(1).replace(".",",");const ust=m=>{m.traverse(o=>{if(o.material){o.material.depthTest=false;o.renderOrder=12}})};
  // DÜNYA (x=0): abartılı basık Dünya, kenarda iki dağ
  const A_=3,B_=2.4;const E=dunya(A_);E.scale.set(1,B_/A_,1);sc.add(E);
  const rr=f=>A_*B_/Math.sqrt(Math.pow(B_*Math.cos(f),2)+Math.pow(A_*Math.sin(f),2));const yon=th=>V3(Math.cos(th),Math.sin(th),0);
  const dag=(h,r,renk)=>{const g=new THREE.Group();const m=new THREE.Mesh(new THREE.ConeGeometry(r,h,28),std(renk,0,.85));g.add(m);const k=new THREE.Mesh(new THREE.ConeGeometry(r*.3,h*.3,28),std("#ffffff",0,.6));k.position.y=h*.35;g.add(k);return g};
  const thE=PI-28*PI/180,thC=-1*PI/180,hE=.36,hC=.3;
  const dE=dag(hE,.2,"#8a6f55"),dC=dag(hC,.18,"#7a8a66");const koy=(m,th,h)=>{const n=yon(th);m.position.copy(n.clone().multiplyScalar(rr(th)+h/2-.04));m.quaternion.setFromUnitVectors(V3(0,1,0),n)};koy(dE,thE,hE);koy(dC,thC,hC);sc.add(dE,dC);
  const tipE=yon(thE).multiplyScalar(rr(thE)+hE-.04),tipC=yon(thC).multiplyScalar(rr(thC)+hC-.04),RE=tipE.length();
  const yE=yazi("EVEREST",{boy:.34,renk:"#e06a10"});yE.position.copy(tipE).add(V3(1.0,.45,0));sc.add(yE);
  const yC=yazi("CHIMBORAZO",{boy:.34,renk:"#1580bd"});yC.position.copy(tipC).add(V3(-1.5,.55,0));sc.add(yC);
  const q=yazi("UZAYA EN YAKIN?",{boy:.5,renk:"#e0452a"});q.position.set(0,3.75,0);sc.add(q);
  const abY=yazi("ÖLÇEK ABARTILI",{boy:.22,renk:"#5a6170"});abY.position.set(0,-2.85,0);sc.add(abY);
  const mrk=new THREE.Mesh(new THREE.SphereGeometry(.09,16,12),bas("#e0452a"));mrk.userData.kabuk=1;sc.add(mrk);ust(mrk);
  const lnE=serit(V3(0,0,0),tipE,.035,bas("#e06a10"));const lnC=serit(V3(0,0,0),tipC,.035,bas("#1580bd"));lnE.ilerle=k=>{lnE.scale.y=Math.max(.001,k*RE);lnE.position.copy(tipE).multiplyScalar(k/2)};lnC.ilerle=k=>{const L2=tipC.length();lnC.scale.y=Math.max(.001,k*L2);lnC.position.copy(tipC).multiplyScalar(k/2)};lnE.userData.kabuk=lnC.userData.kabuk=1;sc.add(lnE,lnC);ust(lnE);ust(lnC);
  const cE=[];for(let i=0;i<=240;i++){const a=i/240*2*PI;cE.push(V3(Math.cos(a)*RE,Math.sin(a)*RE,0))}const daire=cizgi(cE,"#e06a10",.8,.12);sc.add(daire);
  const fk=yazi("+2.072 M",{boy:.4,renk:"#e0452a"});fk.position.copy(tipC).add(V3(-1.15,-.6,0));sc.add(fk);
  const kure=[];for(let i=0;i<=240;i++){const a=i/240*2*PI;kure.push(V3(Math.cos(a)*A_,Math.sin(a)*A_,0))}const kD=cizgi(kure,"#5a6170",.7,.12);sc.add(kD);
  const oEk=olcu(V3(0,0,0),V3(-A_,0,0),"6.378 KM","#de8400",{boy:.42,yer:V3(0,.3,0),cent:.12});sc.add(oEk);ust(oEk);
  const oKt=olcu(V3(0,0,0),V3(0,B_,0),"6.357 KM","#1580bd",{boy:.42,yer:V3(1.2,0,0),cent:.12,n:V3(0,0,1)});sc.add(oKt);ust(oKt);
  const fY=yazi("21 KM",{boy:.32,renk:"#e0452a"});fY.position.set(.75,2.72,0);sc.add(fY);
  const ring=new THREE.Mesh(new THREE.TorusGeometry(A_*1.012,.03,8,160),bas("#de8400"));ring.rotation.x=PI/2;ring.userData.kabuk=1;sc.add(ring);
  const oklar=[];for(let i=0;i<8;i++){const a=i/8*2*PI+.2;const o=okM("#e0452a",.04);o.position.set(Math.cos(a)*A_*1.03,0,Math.sin(a)*A_*1.03);o.rotation.y=-a;sc.add(o);oklar.push(o)}
  const ekY=yazi("EKVATOR",{boy:.28,renk:"#de8400"});ekY.position.set(-2.1,-.45,2.4);sc.add(ekY);const gY=yazi("1° GÜNEY",{boy:.28,renk:"#1580bd"});gY.position.copy(tipC).add(V3(-.75,-.5,0));sc.add(gY);
  // KAT (x=30): 21 km sütunu vs üst üste Everest
  const XK=30,KM=.14;const zemK=new THREE.Mesh(new THREE.BoxGeometry(4,.1,1.6),std("#d9d4c7",0,.9));zemK.position.set(XK,-.05,0);sc.add(zemK);
  const kat=[0,1,2].map(i=>{const d=dag(8.848*KM,.62,"#8a6f55");d.position.set(XK-.75,8.848*KM*(i+.5),0);sc.add(d);return d});
  const col=new THREE.Mesh(new THREE.BoxGeometry(.55,1,.45),std("#e0452a",0,.5));sc.add(col);const colY=dyazi({boy:.32,renk:"#e0452a",gen:8});sc.add(colY);
  const katS=dyazi({boy:.4,renk:"#e06a10",gen:14});katS.visible=false;
  // DAĞ (x=60): deniz seviyesi, Everest + Chimborazo
  const XD=60,HM=.3;const deniz=new THREE.Mesh(new THREE.BoxGeometry(7,.12,2.4),std("#3d9be0",0,.4));deniz.position.set(XD,-.06,0);sc.add(deniz);
  const dY=yazi("DENİZ SEVİYESİ",{boy:.24,renk:"#1580bd"});dY.position.set(XD,-.4,1.2);sc.add(dY);
  const ev=dag(8.848*HM,1.25,"#8a6f55");ev.position.set(XD-1.35,8.848*HM/2,0);sc.add(ev);const ch=dag(6.268*HM,1.05,"#7a8a66");ch.position.set(XD+1.45,6.268*HM/2,0);sc.add(ch);
  const evY=yazi("EVEREST",{boy:.3,renk:"#e06a10"});evY.position.set(XD-1.35,8.848*HM+.35,0);sc.add(evY);const chY=yazi("CHIMBORAZO",{boy:.3,renk:"#1580bd"});chY.position.set(XD+1.45,6.268*HM+.35,0);sc.add(chY);
  const oEv=olcu(V3(XD-2.85,0,0),V3(XD-2.85,8.848*HM,0),"8.848 M","#e06a10",{boy:.28,yer:V3(0,.28,0),cent:.1});oEv.children[3].position.y=8.848*HM+.3;sc.add(oEv);
  const oCh=olcu(V3(XD+2.75,0,0),V3(XD+2.75,6.268*HM,0),"6.268 M","#1580bd",{boy:.28,yer:V3(0,.28,0),cent:.1});oCh.children[3].position.y=6.268*HM+.3;sc.add(oCh);
  const ust_=cizgi([V3(XD-2.6,8.848*HM,0),V3(XD+2.6,8.848*HM,0)],"#e06a10",.8,.1);sc.add(ust_);
  const fark=olcu(V3(XD+2.2,6.268*HM,0),V3(XD+2.2,8.848*HM,0),"−2.580 M","#e0452a",{boy:.26,yer:V3(-.05,0,0),cent:.08});fark.children[3].center.set(1,.5);fark.children[3].position.x=XD+1.95;sc.add(fark);
  // SAHA (x=90): 20 futbol sahası
  const XS=90,SN=20;const dm=new THREE.Object3D();const saha=new THREE.InstancedMesh(new THREE.BoxGeometry(.9,.04,.58),std("#ffffff",0,.8),SN);const cG=L("#9aa0a8"),cY=L("#19c46c");
  const sp=i=>{const r=Math.floor(i/5),k=i%5;const x=r%2?4-k:k;return V3(XS-2+x*.98,0,-1.05+r*.7)};
  for(let i=0;i<SN;i++){dm.position.copy(sp(i));dm.updateMatrix();saha.setMatrixAt(i,dm.matrix);saha.setColorAt(i,cG)}saha.instanceColor.needsUpdate=true;sc.add(saha);
  const cizS=[];for(let i=0;i<SN;i++){const p=sp(i);const l=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(.9,.045,.58)),new THREE.LineBasicMaterial({color:L("#ffffff")}));l.position.copy(p);sc.add(l);const m=cizgi([p.clone().add(V3(0,.03,-.29)),p.clone().add(V3(0,.03,.29))],"#ffffff");sc.add(m);cizS.push(l)}
  const sS=dyazi({boy:.42,renk:"#13a35a",gen:12});sS.position.set(XS,1.35,-.4);sc.add(sS);const s1=yazi("1 SAHA ≈ 105 M",{boy:.26,renk:"#16213a"});s1.position.set(XS,.95,-.4);sc.add(s1);
  const A={ana:{t:V3(0,.2,0),d:18.5,w:PI/2,p:.08,ky:.13},kat:{t:V3(XK,1.9,0),d:12.5,w:PI/2,p:.08,ky:.11},dag:{t:V3(XD,1.25,0),d:15,w:PI/2,p:.1,ky:.12},saha:{t:V3(XS,.3,-.2),d:11.5,w:PI/2,p:.62,ky:.12}};
  const MP={soru:"ana",everest:"dag",chimbo:"dag",basik:"ana",kat:"kat",donus:"ana",merkez:"ana",saha:"saha",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    E.ayar(t,{rot:mod==="donus"?t*1.6:0});
    q.visible=mod==="soru";q.material.opacity=sm(.3,.6,u);
    const dg=mod!=="soru"||u>.45;yE.visible=yC.visible=dg;
    const bs=mod==="basik";kD.visible=oEk.visible=oKt.visible=fY.visible=bs;oEk.ilerle(bs?sm(.05,.45,u):0);oKt.ilerle(bs?sm(.3,.7,u):0);fY.material.opacity=bs?sm(.7,.9,u):0;
    const dn=mod==="donus";ring.visible=ekY.visible=gY.visible=dn;oklar.forEach((a,i)=>{a.visible=dn;a.boy(.2+.15*sm(.1,.6,u)+.05*Math.sin(t*5+i))});
    const mk=mod==="merkez"?u:(mod==="son"?1:0);mrk.visible=lnE.visible=lnC.visible=mk>0;lnE.ilerle(sm(0,.3,mk));lnC.ilerle(sm(.15,.45,mk));daire.visible=mk>.5;daire.ilerle(sm(.5,.8,mk));fk.visible=mk>.75;fk.material.opacity=sm(.75,.9,mk);
    abY.visible=mod==="basik"||mod==="merkez"||mod==="donus";
    // kat
    const kk=mod==="kat"?eio(sm(.15,.85,u)):1;const kh=21*KM*kk;col.scale.y=Math.max(.001,kh);col.position.set(XK+.75,kh/2,0);colY.set(Math.round(21*kk)+" KM");colY.position.set(XK+.75,kh+.3,0);
    katS.set("≈ "+f1(kh/(8.848*KM))+" EVEREST");kat.forEach((d,i)=>{d.visible=kh>8.848*KM*i-.01});
    // dağ
    const de=mod==="everest";oEv.ilerle(de?sm(.1,.6,u):1);ch.visible=chY.visible=oCh.visible=mod!=="everest"||u>.95;const dc=mod==="chimbo";oCh.ilerle(dc?sm(.1,.5,u):1);ust_.visible=fark.visible=dc;ust_.ilerle(sm(.45,.7,u));fark.ilerle(sm(.55,.9,u));
    // saha
    const ns=mod==="saha"?Math.round(SN*eio(sm(.1,.85,u))):SN;for(let i=0;i<SN;i++)saha.setColorAt(i,i<ns?cY:cG);saha.instanceColor.needsUpdate=true;sS.set(ns+" SAHA");
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- ÇİKOLATA: 100 g bitter çikolatada kaç telefon şarjı ---------- */
S.cikolata=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");const f1=v=>v.toFixed(1).replace(".",",");
  const barM=()=>{const g=new THREE.Group();const amb=new THREE.Mesh(new THREE.BoxGeometry(1.56,2.24,.05),std("#c0392b",0,.6));amb.position.set(0,1.02,-.07);g.add(amb);
    const kare=[];for(let j=0;j<6;j++)for(let i=0;i<4;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.31,.31,.09),std("#6b3a1e",0,.45));m.position.set(-.51+i*.34,.17+j*.34,0);g.add(m);kare.push(m)}
    const y=yazi("100 G",{boy:.24,renk:"#ffffff"});y.position.set(0,-.02,.06);g.add(y);g.kare=kare;return g};
  const masa=(x,w)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,.16,1.8),std("#d9c7a8",0,.8));m.position.set(x,-.2,0);sc.add(m)};
  // ANA (x=0)
  masa(.5,5);const bar=barM();bar.position.set(-.3,0,0);sc.add(bar);
  const bY=yazi("BİTTER %70",{boy:.3,renk:"#6b3a1e"});bY.position.set(-.3,2.45,0);sc.add(bY);
  const q=yazi("? TELEFON",{boy:.55,renk:"#e0452a"});q.position.set(.5,2.95,0);sc.add(q);
  const kS=dyazi({boy:.42,renk:"#e06a10",gen:14});kS.position.set(.5,2.85,0);sc.add(kS);
  const isil=[];for(let i=0;i<10;i++){const s=spr("#ffb347",.5,0);sc.add(s);isil.push(s)}
  const CX=1.45,CH=2.3;const col=new THREE.Mesh(new THREE.BoxGeometry(.5,1,.4),std("#19c46c",0,.5));sc.add(col);const colE=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(.5,CH,.4)),new THREE.LineBasicMaterial({color:L("#16213a")}));colE.position.set(CX,CH/2,0);sc.add(colE);
  const cS=dyazi({boy:.32,renk:"#13a35a",gen:10});sc.add(cS);
  // TELEFON (x=30): 35 telefon
  const XT=30,TN=35;const dm=new THREE.Object3D();const tel=new THREE.InstancedMesh(new THREE.BoxGeometry(.26,.48,.04),std("#ffffff",.2,.4),TN);const cG=L("#c9ccd3"),cY=L("#19c46c");
  for(let i=0;i<TN;i++){const x=i%7,y=Math.floor(i/7);dm.position.set(XT+(x-3)*.34,.3+y*.56,0);dm.updateMatrix();tel.setMatrixAt(i,dm.matrix);tel.setColorAt(i,cG)}tel.instanceColor.needsUpdate=true;sc.add(tel);
  const tS=dyazi({boy:.42,renk:"#13a35a",gen:12});tS.position.set(XT,3.3,0);sc.add(tS);
  // POWERBANK (x=60): 18 powerbank
  const XP=60,PN=18;const pbk=new THREE.InstancedMesh(new THREE.BoxGeometry(.38,.7,.12),std("#3a4152",.3,.45),PN);const led=new THREE.InstancedMesh(new THREE.BoxGeometry(.22,.05,.02),bas("#19c46c"),PN);const cL=L("#19c46c"),cK=L("#5a6170");
  for(let i=0;i<PN;i++){const x=i%6,y=Math.floor(i/6);dm.position.set(XP+(x-2.5)*.5,.45+y*.9,0);dm.updateMatrix();pbk.setMatrixAt(i,dm.matrix);dm.position.y-=.25;dm.position.z=.07;dm.updateMatrix();led.setMatrixAt(i,dm.matrix);dm.position.z=0;led.setColorAt(i,cK)}led.instanceColor.needsUpdate=true;sc.add(pbk,led);
  const pS=dyazi({boy:.42,renk:"#1580bd",gen:14});pS.position.set(XP,3.25,0);sc.add(pS);const pY=yazi("1 = 37 WH",{boy:.26,renk:"#16213a"});pY.position.set(XP,2.8,0);sc.add(pY);
  // ISITICI (x=90): su ısıtıcısı + 60 dk kadran
  const XI=90;const ct=caydanlik();ct.scale.setScalar(1.6);ct.position.set(XI,0,0);sc.add(ct);const ctY=yazi("2.000 W",{boy:.34,renk:"#16213a"});ctY.position.set(XI+1.3,.6,0);sc.add(ctY);
  const kd=kadranM("#e0452a");kd.scale.setScalar(.85);kd.position.set(XI,2.6,0);sc.add(kd);const kdS=dyazi({boy:.36,renk:"#e0452a",gen:8});kdS.position.set(XI,3.75,0);sc.add(kdS);
  const buh=[];for(let i=0;i<6;i++){const b=new THREE.Mesh(new THREE.SphereGeometry(.12,10,8),new THREE.MeshBasicMaterial({color:L("#c9ccd3"),transparent:true,opacity:.5,depthWrite:false}));b.userData.kabuk=1;sc.add(b);buh.push(b)}
  // TNT (x=120): aynı ağırlıkta kıyas
  const XN=120;masa(XN,4.6);const b2=barM();b2.scale.setScalar(.75);b2.position.set(XN-1.45,0,0);sc.add(b2);
  const tnt=new THREE.Group();const tc=new THREE.Mesh(new THREE.CylinderGeometry(.2,.2,1.3,20),std("#e0452a",0,.5));tc.position.y=.65;tnt.add(tc);const fit=new THREE.Mesh(new THREE.CylinderGeometry(.015,.015,.3,6),std("#16213a"));fit.position.y=1.45;tnt.add(fit);
  const tY=yazi("TNT",{boy:.24,renk:"#ffffff"});tY.position.set(0,.7,.22);tnt.add(tY);tnt.position.set(XN+1.45,0,0);sc.add(tnt);const t100=yazi("100 G",{boy:.24,renk:"#16213a"});t100.position.set(XN+1.45,1.85,0);sc.add(t100);
  const KH=2.4;const cC=new THREE.Mesh(new THREE.BoxGeometry(.45,1,.4),std("#6b3a1e",0,.5));const cT=new THREE.Mesh(new THREE.BoxGeometry(.45,1,.4),std("#e0452a",0,.5));sc.add(cC,cT);
  const cCS=dyazi({boy:.28,renk:"#6b3a1e",gen:10}),cTS=dyazi({boy:.28,renk:"#e0452a",gen:10});sc.add(cCS,cTS);const katY=dyazi({boy:.45,renk:"#e0452a",gen:10});katY.position.set(XN,3.35,0);sc.add(katY);
  const pat=spr("#ffd45a",1,0);pat.position.set(XN+1.45,.9,.3);sc.add(pat);const anY=yazi("BİR ANDA",{boy:.3,renk:"#e0452a"}),yvY=yazi("YAVAŞ YAVAŞ",{boy:.3,renk:"#6b3a1e"});anY.position.set(XN+1.45,2.35,0);yvY.position.set(XN-1.45,2.35,0);sc.add(anY,yvY);
  const A={ana:{t:V3(.5,1.4,0),d:11.4,w:PI/2,p:.08,ky:.106},tel:{t:V3(XT,1.75,0),d:12.5,w:PI/2,p:.04,ky:.106},pb:{t:V3(XP,1.72,0),d:12.5,w:PI/2,p:.04,ky:.106},isi:{t:V3(XI,1.97,0),d:14,w:PI/2,p:.06,ky:.107},tnt:{t:V3(XN,1.6,0),d:12.5,w:PI/2,p:.08,ky:.106}};
  const MP={soru:"ana",enerji:"ana",wh:"ana",telefon:"tel",powerbank:"pb",isitici:"isi",tnt:"tnt",hiz:"tnt",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    q.visible=mod==="soru";q.material.opacity=sm(.4,.7,u);
    kS.visible=mod==="enerji"||mod==="son";kS.set(mod==="son"?"≈ 35 TELEFON":f0(578*eio(sm(.2,.8,u)))+" KCAL");
    const ik=mod==="enerji"?sm(.1,.4,u):0;isil.forEach((s,i)=>{const f=(t*.4+i/10)%1;const a=i/10*2*PI;s.position.set(-.3+Math.cos(a)*(.95+f*.5),1.0+Math.sin(a)*(1.25+f*.5),.2);s.material.opacity=ik*(1-f)*.9});
    const ck=mod==="wh"?eio(sm(.3,.85,u)):(mod==="son"?1:0);col.visible=colE.visible=ck>0||mod==="wh";cS.visible=mod==="wh";const chh=CH*ck;col.scale.y=Math.max(.001,chh);col.position.set(CX,chh/2,0);cS.set(f0(666*ck)+" WH");cS.position.set(CX,CH+.32,0);
    const nt=mod==="telefon"?Math.round(TN*eio(sm(.1,.85,u))):TN;for(let i=0;i<TN;i++)tel.setColorAt(i,i<nt?cY:cG);tel.instanceColor.needsUpdate=true;tS.set(nt+" TELEFON");
    const np=mod==="powerbank"?Math.round(PN*eio(sm(.1,.85,u))):PN;for(let i=0;i<PN;i++)led.setColorAt(i,i<np?cL:cK);led.instanceColor.needsUpdate=true;pS.set(np+" POWERBANK");
    const kk=mod==="isitici"?eio(sm(.1,.9,u)):1;kd.ibre(kk*20/60*2*PI);kdS.set(Math.round(20*kk)+" DK");
    buh.forEach((b,i)=>{const f=(t*.5+i/6)%1;b.position.set(XI+.75+f*.4,1.2+f*.8,0);b.material.opacity=.5*(1-f);b.scale.setScalar(.6+f)});
    const tk=mod==="tnt"?eio(sm(.15,.8,u)):1,ts=mod==="tnt"||mod==="son";cC.visible=cT.visible=cCS.visible=cTS.visible=katY.visible=mod!=="hiz";
    const hC=KH*tk,hT=KH*418/2396*tk;cC.scale.y=Math.max(.001,hC);cC.position.set(XN-.4,hC/2,0);cT.scale.y=Math.max(.001,hT);cT.position.set(XN+.4,hT/2,0);
    cCS.set(f0(2396*tk)+" KJ");cCS.position.set(XN-.4,hC+.3,0);cTS.set(f0(418*tk)+" KJ");cTS.position.set(XN+.4,hT+.3,0);katY.set("≈ "+f1(5.7*tk)+" ×");katY.material.opacity=mod==="tnt"?sm(.7,.9,u):1;
    const hz=mod==="hiz";anY.visible=yvY.visible=hz;anY.material.opacity=sm(.1,.2,u);yvY.material.opacity=sm(.3,.4,u);
    const pf=hz?cl((u-.1)/.12):0;pat.material.opacity=hz&&pf>0&&pf<1?(1-pf):0;pat.scale.setScalar(1+pf*4);tnt.visible=!(hz&&u>.12);
    const ye=hz?Math.round(24*sm(.25,1,u)):0;b2.kare.forEach((m,i)=>{m.visible=i<24-ye||!hz});
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- ENSELADUS: Satürn'ün uydusu saniyede kaç litre su fışkırtır? (ESA/Webb 2023: > 9.600 km bulut, ≈ 300 L/sn, çap 505 km, %30 E halkası; NASA: −201 °C, jet ≈ 400 m/sn, kaplan çizgileri) ---------- */
S.enseladus=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);sc.add(new THREE.AmbientLight(L("#5a6a88"),.85));const dl=new THREE.DirectionalLight(L("#ffffff"),1.4);dl.position.set(4,6,9);sc.add(dl);
  const f0=v=>Math.round(v).toLocaleString("tr-TR");const f1=v=>v.toFixed(1).replace(".",",");
  const enTex=()=>{const cv=document.createElement("canvas");cv.width=1024;cv.height=512;const x=cv.getContext("2d");x.fillStyle="#f3f6f9";x.fillRect(0,0,1024,512);
    for(let i=0;i<120;i++){const yy=160+rnd()*340;x.strokeStyle=`rgba(150,160,175,${.25+rnd()*.3})`;x.lineWidth=1+rnd()*2;x.beginPath();x.arc(rnd()*1024,yy,4+rnd()*18,0,7);x.stroke()}
    for(let i=0;i<30;i++){x.strokeStyle=`rgba(170,190,210,${.3+rnd()*.3})`;x.lineWidth=1.5;x.beginPath();let px=rnd()*1024,py=60+rnd()*200;x.moveTo(px,py);for(let k=0;k<5;k++){px+=rnd()*60-30;py+=rnd()*30-15;x.lineTo(px,py)}x.stroke()}
    const t=new THREE.CanvasTexture(cv);t.encoding=THREE.sRGBEncoding;return t};
  const TILT=.55;const yon=V3(0,Math.cos(TILT),Math.sin(TILT));
  // ANA (x=0): Enseladus, güney kutbu yukarıda, kaplan çizgileri + fıskiye
  const R=2;const EN=new THREE.Group();sc.add(EN);const ek=new THREE.Mesh(new THREE.SphereGeometry(R,64,48),new THREE.MeshStandardMaterial({map:enTex(),roughness:.8}));EN.add(ek);EN.rotation.x=TILT;
  const serM=[];for(let i=0;i<4;i++){const ps=[];const az=-.5+i*.33;for(let j=0;j<=24;j++){const th=.08+j/24*.42;const ph=az+Math.sin(j*.7+i)*.05+ (j/24-.5)*.9;ps.push(V3(Math.sin(th)*Math.cos(ph)*R*1.004,Math.cos(th)*R*1.004,Math.sin(th)*Math.sin(ph)*R*1.004))}
    const l=cizgi(ps,"#1580bd",1);EN.add(l);const tb=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(ps),24,.035,6,false),bas("#1580bd"));tb.userData.kabuk=1;EN.add(tb);serM.push(tb)}
  const kY=yazi("KAPLAN ÇİZGİLERİ",{boy:.32,renk:"#1580bd"});kY.position.set(-2.4,2.75,0);sc.add(kY);
  const gkY=yazi("GÜNEY KUTBU",{boy:.26,renk:"#5a6170"});gkY.position.set(2.5,2.3,0);sc.add(gkY);
  const PN=700;const pl=pts(PN,.16,false);sc.add(pl);const PP=pl.geometry.attributes.position.array,PC=pl.geometry.attributes.color.array;const PD=[];for(let i=0;i<PN;i++)PD.push([rnd(),rnd()*2-1,rnd()*2-1,rnd()]);
  const baz=yon.clone().multiplyScalar(R*.98);const yan1=V3(1,0,0),yan2=V3(0,-Math.sin(TILT),Math.cos(TILT));const pC=L("#3d9be0");
  const fis=(on,boy,hz,t,ox,oy,sk)=>{for(let i=0;i<PN;i++){const[ph,a,b,r]=PD[i];const s=(t*hz*(.6+r*.6)+ph)%1;const h=s*boy;const w=.35+s*boy*.28;
      const p=baz.clone().multiplyScalar(sk).addScaledVector(yon,h).addScaledVector(yan1,a*w).addScaledVector(yan2,b*w*.5);PP.set([p.x+ox,p.y+oy,p.z],i*3);const f=on?(1-s)*.95:0;PC.set([pC.r*f,pC.g*f,pC.b*f],i*3)}
    pl.geometry.attributes.position.needsUpdate=true;pl.geometry.attributes.color.needsUpdate=true};
  const oC=olcu(V3(-R*.97,.35,2.05),V3(R*.97,.35,2.05),"505 KM","#e06a10",{boy:.42,yer:V3(0,.38,0),cent:.12});sc.add(oC);
  const yol=new THREE.Mesh(new THREE.BoxGeometry(2*R*450/505,.12,.3),std("#5a6170",0,.8));yol.position.set(-R+R*450/505,-.45,2.1);sc.add(yol);
  const yolY=yazi("İSTANBUL–ANKARA ≈ 450 KM",{boy:.3,renk:"#16213a"});yolY.position.set(0,-.9,2.2);sc.add(yolY);
  const sY=dyazi({boy:.62,renk:"#1580bd",gen:9});sY.position.set(0,-R-.9,.4);sc.add(sY);const dzY=yazi("DONDURUCU: −18 °C",{boy:.26,renk:"#5a6170"});dzY.position.set(0,-R-1.6,.4);sc.add(dzY);
  const q=yazi("? LİTRE / SN",{boy:.5,renk:"#e0452a"});q.position.set(0,-.3,2.3);sc.add(q);const cvY=yazi("≈ 300 L / SN",{boy:.5,renk:"#1580bd"});cvY.position.set(0,-.3,2.3);sc.add(cvY);
  // hız sütunları (ana sağında)
  const HX=4.6;const cU=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.4),std("#9aa3b5",0,.5)),cF=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.4),std("#1580bd",0,.5));sc.add(cU,cF);
  const KS=.0022,BY=-R;const uc=ucakM();uc.scale.setScalar(.5);uc.rotation.z=-PI/2;sc.add(uc);const uS=dyazi({boy:.42,renk:"#5a6170",gen:9}),fS=dyazi({boy:.42,renk:"#1580bd",gen:9});sc.add(uS,fS);
  const dmla=new THREE.Mesh(new THREE.SphereGeometry(.17,16,12),std("#3d9be0",0,.3));dmla.scale.y=1.4;sc.add(dmla);
  // BULUT (x=60): Dünya çapı vs 9.600 km bulut (1 birim = 2.000 km)
  const XB=60,BK=1/2000;const DE=dunya(12756*BK/2);DE.position.set(XB-2.6,0,0);sc.add(DE);const yb=-12756*BK/2;
  const eM=new THREE.Mesh(new THREE.SphereGeometry(.14,16,12),std("#f3f6f9",0,.7));eM.position.set(XB+1.6,yb,0);sc.add(eM);
  const bl=new THREE.Mesh(new THREE.ConeGeometry(1.1,1,32,1,true),new THREE.MeshBasicMaterial({color:L("#7fc3f0"),transparent:true,opacity:.35,depthWrite:false,side:THREE.DoubleSide}));bl.rotation.x=PI;bl.userData.kabuk=1;sc.add(bl);
  const BH=9600*BK;const oB=olcu(V3(XB+3.1,yb,0),V3(XB+3.1,yb+BH,0),"9.600 KM","#1580bd",{boy:.62,yer:V3(.25,0,0),cent:.15});oB.children[3].position.set(XB+3.1,yb+BH+.45,0);sc.add(oB);
  const oD=olcu(V3(XB-6.2,yb,0),V3(XB-6.2,-yb,0),"12.756 KM","#e06a10",{boy:.62,yer:V3(-.25,0,0),cent:.15});oD.children[3].position.set(XB-6.2,-yb+.45,0);sc.add(oD);
  const ucY=yazi("≈ ¾ DÜNYA ÇAPI",{boy:.55,renk:"#e0452a"});ucY.position.set(XB+2.4,3.0,0);sc.add(ucY);const enY=yazi("ENSELADUS",{boy:.32,renk:"#16213a"});enY.position.set(XB+1.6,yb-.6,0);sc.add(enY);
  const kc=cizgi([V3(XB-6.4,yb+BH,0),V3(XB+3.4,yb+BH,0)],"#1580bd",.8,.15);sc.add(kc);
  // LİTRE (x=90): 1 saniyede 16 damacana
  const XL=90;const dmM=new THREE.MeshStandardMaterial({color:L("#d4e9f7"),transparent:true,opacity:.55,roughness:.2}),suMt=std("#3d9be0",0,.3);const dam=[];
  for(let i=0;i<16;i++){const g=new THREE.Group();const a=new THREE.Mesh(new THREE.CylinderGeometry(.36,.36,.8,16),dmM);a.position.y=.4;const b=new THREE.Mesh(new THREE.CylinderGeometry(.12,.2,.2,12),std("#1580bd",0,.5));b.position.y=.9;
    const s=new THREE.Mesh(new THREE.CylinderGeometry(.32,.32,1,16),suMt);s.userData.kabuk=1;g.add(a,b,s);g.su=s;g.scale.setScalar(.8);const cI=i%8,rI=Math.floor(i/8);g.position.set(XL+(cI-3.5)*.8,(1-rI)*1.0,0);sc.add(g);dam.push(g)}
  const dS=dyazi({boy:.36,renk:"#1580bd",gen:18});dS.position.set(XL+.7,2.45,0);sc.add(dS);const d19=yazi("1 DAMACANA = 19 L",{boy:.26,renk:"#5a6170"});d19.position.set(XL,-.45,.4);sc.add(d19);
  const kdL=kadranM("#e0452a");kdL.scale.setScalar(.42);kdL.position.set(XL-2.9,2.45,0);sc.add(kdL);
  // HAVUZ (x=120): olimpik havuz dolar
  const XH=120;const hk=new THREE.Mesh(new THREE.BoxGeometry(5,1,2.4),std("#eef1f6",.1,.6));hk.position.set(XH,.5,0);sc.add(hk);
  const hs=new THREE.Mesh(new THREE.BoxGeometry(4.8,1,2.2),suMt);hs.userData.kabuk=1;sc.add(hs);const hY=yazi("OLİMPİK HAVUZ · 2.500 M³",{boy:.3,renk:"#1580bd"});hY.position.set(XH,1.55,1.2);sc.add(hY);
  const akis=new THREE.Mesh(new THREE.CylinderGeometry(.12,.12,1,12),suMt);akis.userData.kabuk=1;sc.add(akis);const hsY=dyazi({boy:.62,renk:"#e0452a",gen:9});hsY.position.set(XH,2.75,0);sc.add(hsY);
  const hoY=yazi("HORTUMLA > 2 HAFTA",{boy:.3,renk:"#5a6170"});hoY.position.set(XH,2.15,0);sc.add(hoY);
  // HALKA (x=150): Satürn + E halkası, %30 halkada kalır, %70 sisteme
  const XS=150,SR=1.3;const sat=new THREE.Mesh(new THREE.SphereGeometry(SR,48,32),new THREE.MeshStandardMaterial({map:saturnTex(),roughness:.85}));sat.position.set(XS,0,0);sc.add(sat);
  const hg=new THREE.RingGeometry(SR*1.25,SR*2.2,96,1);const uv=hg.attributes.uv,hp=hg.attributes.position;for(let i=0;i<uv.count;i++){const r=Math.hypot(hp.getX(i),hp.getY(i));uv.setXY(i,(r-SR*1.25)/(SR*.95),.5)}
  const ana=new THREE.Mesh(hg,new THREE.MeshBasicMaterial({map:halkaTex(),transparent:true,side:THREE.DoubleSide,depthWrite:false}));ana.rotation.x=-PI/2;ana.position.set(XS,0,0);ana.userData.kabuk=1;sc.add(ana);
  const ER=4.2;const eh=new THREE.Mesh(new THREE.RingGeometry(ER-.7,ER+.7,128,1),new THREE.MeshBasicMaterial({color:L("#7fc3f0"),transparent:true,opacity:.28,side:THREE.DoubleSide,depthWrite:false}));eh.rotation.x=-PI/2;eh.position.set(XS,0,0);eh.userData.kabuk=1;sc.add(eh);
  const eo_=[];for(let i=0;i<=160;i++){const a=i/160*2*PI;eo_.push(V3(XS+Math.cos(a)*ER,0,Math.sin(a)*ER))}sc.add(cizgi(eo_,"#1580bd",.7,.12));
  const ed=new THREE.Mesh(new THREE.SphereGeometry(.18,16,12),std("#f3f6f9",0,.6));sc.add(ed);
  const pq=[];for(let i=0;i<10;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.1,10,8),bas(i<3?"#1580bd":"#e06a10"));m.userData.kabuk=1;sc.add(m);pq.push(m)}
  const h30=yazi("%30 E HALKASI",{boy:.36,renk:"#1580bd"}),h70=yazi("%70 SATÜRN SİSTEMİ",{boy:.3,renk:"#e06a10"});h30.position.set(XS,-1.7,4.6);h70.position.set(XS+2.2,.5,1.8);sc.add(h30,h70);
  const A={ana:{t:V3(0,.3,0),d:21,w:PI/2,p:.06,ky:.12},hiz:{t:V3(2.2,.3,0),d:21,w:PI/2,p:.06,ky:.12},bul:{t:V3(XB-1.5,.4,0),d:30,w:PI/2,p:.04,ky:.12},lit:{t:V3(XL,1.0,0),d:14,w:PI/2,p:.06,ky:.12},hav:{t:V3(XH,1.2,0),d:13,w:PI/2,p:.42,ky:.11},hal:{t:V3(XS,0,0),d:17,w:PI/2,p:.75,ky:.11}};
  const MP={soru:"ana",cap:"ana",soguk:"ana",hiz:"hiz",bulut:"bul",litre:"lit",havuz:"hav",halka:"hal",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    EN.rotation.y=t*.05;
    const pk=mod==="soru"?sm(.25,.6,u):1;const ak=MP[mod]==="ana"||mod==="hiz";fis(ak,(mod==="hiz"?3.0:2.2)*pk,mod==="hiz"?1.6:.55,t,0,0,1);pl.visible=ak;
    q.visible=mod==="soru";q.material.opacity=sm(.5,.8,u);cvY.visible=mod==="son";cvY.material.opacity=sm(.1,.4,u);
    const sg=mod==="soguk";kY.visible=gkY.visible=sg||mod==="son";serM.forEach((m,i)=>{m.scale.setScalar(1);m.material.color=sg?L(Math.sin(t*4+i)>0?"#e0452a":"#1580bd"):L("#1580bd")});
    const cp=mod==="cap";oC.visible=yol.visible=yolY.visible=cp;oC.ilerle(cp?sm(.05,.5,u):0);yol.scale.x=Math.max(.001,cp?eio(sm(.45,.8,u)):0);yol.position.x=-R*.97+R*.97*450/505*yol.scale.x;yolY.material.opacity=cp?sm(.6,.8,u):0;
    sY.visible=dzY.visible=false;sY.set(f0(-201*eio(sm(.05,.4,u)))+" °C");dzY.material.opacity=sm(.25,.4,u);
    const hz=mod==="hiz";[cU,cF,uc,uS,fS,dmla].forEach(m=>m.visible=hz);const hk2=hz?eio(sm(.1,.6,u)):0;const hu=900*KS*hk2,hf=1440*KS*hk2;
    cU.scale.y=Math.max(.001,hu);cU.position.set(HX,BY+hu/2,0);cF.scale.y=Math.max(.001,hf);cF.position.set(HX+.9,BY+hf/2,0);uS.set(f0(900*hk2));uS.position.set(HX,BY+hu+.3,0);fS.set(f0(1440*hk2));fS.position.set(HX+.9,BY+hf+.3,0);
    uc.position.set(HX,BY+hu+.85,0);dmla.position.set(HX+.9,BY+hf+.8,0);
    // bulut
    const bk=mod==="bulut"?eio(sm(.05,.6,u)):1;const bh=Math.max(.001,BH*bk);bl.scale.set(1,bh,1);bl.position.set(XB+1.6,yb+bh/2,0);oB.ilerle(mod==="bulut"?sm(.1,.65,u):1);oD.ilerle(mod==="bulut"?sm(.45,.85,u):1);ucY.material.opacity=mod==="bulut"?sm(.75,.9,u):1;kc.visible=bk>.95;DE.ayar(t,{rot:1.2});
    // litre
    const lr=mod==="litre";const fr=lr?((o.pt%1.6)/1.6):1;const nd=lr?Math.min(16,Math.floor(fr*17.5)):16;dam.forEach((g,i)=>{const lv=i<nd?1:(i===nd?(fr*17.5-nd):0);g.su.scale.y=Math.max(.001,.74*cl(lv));g.su.position.y=.04+.74*cl(lv)/2});
    dS.set((lr?nd:16)+" DAMACANA / 1 SN");kdL.ibre(fr*2*PI);
    // havuz
    const hv=mod==="havuz"?eio(sm(.05,.85,u)):1;hs.scale.y=Math.max(.001,.86*hv);hs.position.set(XH,.06+.86*hv/2,0);hsY.set(f1(2.3*hv)+" SA");akis.visible=mod==="havuz"&&hv<.99;akis.scale.y=3.2;akis.position.set(XH-1.6,2.2,0);hoY.material.opacity=mod==="havuz"?sm(.55,.75,u):1;
    // halka
    const ea=t*.25;ed.position.set(XS+Math.cos(ea)*ER,0,Math.sin(ea)*ER);sat.rotation.y=t*.2;
    pq.forEach((m,i)=>{const f=((t*.35+i*.1)%1);if(i<3){const a=ea-f*1.6-i*.15;m.position.set(XS+Math.cos(a)*ER,0,Math.sin(a)*ER)}else{const a=-PI/2+(i-6)*.4;const r=ER*.3+f*6;m.position.set(XS+Math.cos(a)*r,f*(i%2?.8:-.5),Math.sin(a)*r)}m.visible=mod==="halka"});
    h30.material.opacity=mod==="halka"?sm(.2,.35,u):0;h70.material.opacity=mod==="halka"?sm(.45,.6,u):0;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- USB: telefon kablosu kaç vat taşır? (Microchip: USB 2.0 5 V 500 mA = 2,5 W; USB-IF PD: 20 V × 5 A = 100 W, PD 3.1 48 V × 5 A = 240 W; ısı ∝ I²) ---------- */
S.usb=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");const f1=v=>v.toFixed(1).replace(".",",");
  // ANA (x=0): duvar prizi → şarj aleti → USB-C kablo → telefon
  const dv=new THREE.Mesh(new THREE.BoxGeometry(1.6,2.6,.2),std("#dfe3ea",0,.85));dv.position.set(-2.3,1.9,-.3);sc.add(dv);
  const pz=prizM();pz.position.set(-2.3,2.3,-.14);sc.add(pz);const sj=sarjM();sj.position.set(-2.3,2.3,-.14);sc.add(sj);
  const cv=new THREE.CatmullRomCurve3([V3(-2.3,2.21,.38),V3(-2.3,1.6,.45),V3(-1.9,.25,.4),V3(-.6,.08,.4),V3(.6,.1,.4),V3(1.5,.35,.35),V3(1.75,.62,.3)]);
  const kb=new THREE.Mesh(new THREE.TubeGeometry(cv,80,.055,8,false),std("#f7f8fa",0,.5));sc.add(kb);
  const tel=telefon({tex:ekranTex()});tel.scale.setScalar(1.25);tel.position.set(1.75,1.55,.3);sc.add(tel);
  const EN=40;const el=[];for(let i=0;i<EN;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.07,10,8),bas("#f0a020"));m.userData.kabuk=1;sc.add(m);el.push(m)}
  const wS=dyazi({boy:.62,renk:"#e0452a",gen:9});wS.position.set(-.2,2.75,0);sc.add(wS);const vS=dyazi({boy:.32,renk:"#16213a",gen:16});vS.position.set(-.2,2.2,0);sc.add(vS);
  const saS=dyazi({boy:.5,renk:"#1580bd",gen:9});saS.position.set(.35,1.5,.3);sc.add(saS);
  // ALAN (x=30): güç = gerilim × akım dikdörtgeni
  const XA=30,AX=.55,VY=.07,X0=XA-1.6;const eks=cizgi([V3(X0,3.75,0),V3(X0,0,0),V3(X0+3.3,0,0)],"#16213a",1);sc.add(eks);
  const rect=new THREE.Mesh(new THREE.BoxGeometry(1,1,.12),std("#19c46c",0,.5,{transparent:true,opacity:.85}));sc.add(rect);
  const aY=yazi("AKIM (A)",{boy:.26,renk:"#16213a"});aY.position.set(X0+2.9,-.35,0);sc.add(aY);const gY=yazi("GERİLİM (V)",{boy:.26,renk:"#16213a"});gY.visible=false;
  [5,20,48].forEach(v=>{const t=yazi(v+" V",{boy:.22,renk:"#5a6170"});t.position.set(X0-.4,v*VY,0);sc.add(t);sc.add(cizgi([V3(X0-.08,v*VY,0),V3(X0+.08,v*VY,0)],"#16213a"))});
  [["0,5",.5],["5",5]].forEach(([s,a])=>{const t=yazi(s+" A",{boy:.22,renk:"#5a6170"});t.position.set(X0+a*AX,-.3,0);sc.add(t)});
  const rS=dyazi({boy:.5,renk:"#13a35a",gen:8});sc.add(rS);const alY=yazi("GÜÇ = ALAN",{boy:.3,renk:"#13a35a"});alY.position.set(XA+2.4,2.7,0);sc.add(alY);
  // KAT (x=60): 96 kare + 4 ampul
  const XK=60;const KN=96;const dm=new THREE.Object3D();/*16×6*/const kare=new THREE.InstancedMesh(new THREE.BoxGeometry(.26,.26,.06),std("#ffffff",0,.6),KN);const cG=L("#c9ccd3"),cY=L("#19c46c");
  for(let i=0;i<KN;i++){const x=i%16,y=Math.floor(i/16);dm.position.set(XK+(x-7.5)*.31,.25+(5-y)*.31,0);dm.updateMatrix();kare.setMatrixAt(i,dm.matrix);kare.setColorAt(i,cG)}kare.instanceColor.needsUpdate=true;sc.add(kare);
  const k1=new THREE.Mesh(new THREE.BoxGeometry(.26,.26,.06),std("#e06a10",0,.5));k1.position.set(XK-2.3,-.3,0);sc.add(k1);const k1Y=yazi("2,5 W",{boy:.22,renk:"#e06a10"});k1Y.position.set(XK-1.7,-.3,0);sc.add(k1Y);
  const kS=dyazi({boy:.45,renk:"#13a35a",gen:8});kS.visible=false;
  const amp=[];for(let i=0;i<4;i++){const a=akkorM();a.scale.setScalar(.8);a.position.set(XK+(i-1.5)*1.1,2.35,0);sc.add(a);amp.push(a)}const aY2=yazi("4 × 60 W",{boy:.3,renk:"#16213a"});aY2.position.set(XK,3.75,0);sc.add(aY2);
  // NEDEN (x=90): 5 A vs 10 A kablo ısısı
  const XN=90;const kab=[];[[1,"5 A","1 × ISI",2.6],[2,"10 A","4 × ISI",.9]].forEach(([n,a,ii,y])=>{const g=new THREE.Group();g.position.set(XN,y,0);sc.add(g);
    const cyl=new THREE.Mesh(new THREE.CylinderGeometry(.22,.22,3.6,24,1,true),new THREE.MeshStandardMaterial({color:L("#f2b98a"),transparent:true,opacity:.45,side:THREE.DoubleSide}));cyl.rotation.z=PI/2;g.add(cyl);
    const cu=new THREE.Mesh(new THREE.CylinderGeometry(.12,.12,3.6,16),std(n===1?"#de8400":"#e0452a",.5,.4));cu.rotation.z=PI/2;g.add(cu);
    const e=[];for(let i=0;i<n*8;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.07,8,6),bas("#f0a020"));m.userData.kabuk=1;m.position.z=.25;g.add(m);e.push(m)}
    const hl=[];for(let i=0;i<n*n;i++){const r=new THREE.Mesh(new THREE.TorusGeometry(.4,.025,6,32),bas("#e0452a",{transparent:true,opacity:.7}));r.rotation.y=PI/2;r.userData.kabuk=1;g.add(r);hl.push(r)}
    const ay=yazi(a,{boy:.34,renk:"#16213a"});ay.position.set(-2.4,0,0);g.add(ay);const iy=yazi(ii,{boy:.34,renk:"#e0452a"});iy.position.set(0,.75,0);g.add(iy);kab.push({g,e,hl,iy,n})});
  // ISITICI (x=120): 2.000 W vs 240 W
  const XI=120;const ct=caydanlik();ct.scale.setScalar(1.6);ct.position.set(XI-1.1,0,0);sc.add(ct);
  const KH=2.6;const cK=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.4),std("#e0452a",0,.5)),cU2=new THREE.Mesh(new THREE.BoxGeometry(.6,1,.4),std("#19c46c",0,.5));sc.add(cK,cU2);
  const cKS=dyazi({boy:.3,renk:"#e0452a",gen:9}),cUS=dyazi({boy:.3,renk:"#13a35a",gen:9});sc.add(cKS,cUS);const katY=dyazi({boy:.5,renk:"#e0452a",gen:8});katY.position.set(XI+2.3,1.6,0);sc.add(katY);
  const kY1=yazi("SU ISITICISI",{boy:.24,renk:"#5a6170"}),kY2=yazi("USB-C",{boy:.24,renk:"#5a6170"});kY1.position.set(XI+.3,-.35,.3);kY2.position.set(XI+1.5,-.35,.3);sc.add(kY1,kY2);
  const A={ana:{t:V3(-.2,1.4,0),d:14.5,w:PI/2,p:.1,ky:.12},alan:{t:V3(XA,1.8,0),d:15,w:PI/2,p:.03,ky:.13},kat:{t:V3(XK,1.4,0),d:14,w:PI/2,p:.04,ky:.12},ned:{t:V3(XN,1.7,0),d:13,w:PI/2,p:.05,ky:.12},isi:{t:V3(XI+.5,1.4,0),d:13,w:PI/2,p:.06,ky:.12}};
  const MP={soru:"ana",eski:"ana",gece:"ana",formul:"alan",yuz:"alan",iki40:"alan",kat:"kat",neden:"ned",isitici:"isi",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // ana
    const W={soru:0,eski:2.5,gece:2.5,son:240}[mod];const nE=mod==="son"?40:(mod==="soru"?0:5);const hz=mod==="son"?.5:.12;
    el.forEach((m,i)=>{const f=(t*hz+i/EN)%1;m.position.copy(cv.getPointAt(f));m.position.z+=.0;m.visible=mod==="son"||(mod!=="soru"&&i%8===0)});
    wS.visible=MP[mod]==="ana";wS.set(mod==="soru"?"? W":(mod==="son"?"240 W":"2,5 W"));wS.material.opacity=mod==="soru"?sm(.3,.6,u):1;vS.visible=mod==="eski"||mod==="son";vS.set(mod==="son"?"48 V × 5 A":"5 V × 0,5 A");
    const gk=mod==="gece"?eio(sm(.15,.85,u)):(mod==="son"?1:0);tel.ekran.ciz(gk);saS.visible=mod==="gece";saS.set(f1(7.6*gk)+" SA");
    // alan
    let a0=.5,v0=5,a1=.5,v1=5;if(mod==="yuz"){a1=5;v1=20}else if(mod==="iki40"){a0=5;v0=20;a1=5;v1=48}const ak=(mod==="yuz"||mod==="iki40")?eio(sm(.15,.75,u)):1;
    const A_=lerp(a0,a1,ak),V_=lerp(v0,v1,ak);const rw=A_*AX,rh=V_*VY;rect.scale.set(Math.max(.001,rw),Math.max(.001,rh),1);rect.position.set(X0+rw/2,rh/2,0);
    const Wn=A_*V_;rS.set(Wn<10?f1(Wn)+" W":f0(Wn)+" W");rS.position.set(rw<1?X0+1.3:X0+rw/2,rh>1.2?rh/2:rh+.35,.2);alY.material.opacity=mod==="formul"?sm(.2,.4,u):1;
    // kat
    const nk=mod==="kat"?Math.round(KN*eio(sm(.1,.6,u))):KN;for(let i=0;i<KN;i++)kare.setColorAt(i,i<nk?cY:cG);kare.instanceColor.needsUpdate=true;
    const na=mod==="kat"?Math.floor(4.99*sm(.6,.9,u)):4;amp.forEach((a,i)=>{a.cam.opacity=i<na?.9:.15;a.cam.color=L(i<na?"#ffd45a":"#c9ccd3")});
    // neden
    kab.forEach(k=>{k.e.forEach((m,i)=>{const f=(t*.25*k.n+i/k.e.length)%1;m.position.x=-1.75+f*3.5;m.position.y=Math.sin(i*2.1+t*3)*.06});
      k.hl.forEach((r,i)=>{const f=(t*.4+i/k.hl.length)%1;r.position.x=-1.6+(i+.5)/k.hl.length*3.2;r.scale.setScalar(1+f*.8);r.material.opacity=(1-f)*.8*(mod==="neden"?sm(.35,.55,u):1)});k.iy.material.opacity=mod==="neden"?sm(.4+.2*(k.n-1),.55+.2*(k.n-1),u):1});
    // ısıtıcı
    const ik=mod==="isitici"?eio(sm(.1,.7,u)):1;const hK=KH*ik,hU=KH*240/2000*ik;cK.scale.y=Math.max(.001,hK);cK.position.set(XI+.3,hK/2,0);cU2.scale.y=Math.max(.001,hU);cU2.position.set(XI+1.5,hU/2,0);
    cKS.set(f0(2000*ik)+" W");cKS.position.set(XI+.3,hK+.3,0);cUS.set(f0(240*ik)+" W");cUS.position.set(XI+1.5,hU+.3,0);katY.set("≈ "+f1(8.3*ik)+" ×");katY.material.opacity=mod==="isitici"?sm(.7,.85,u):1;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- KARMAN: uzay kaç km yukarıda başlar — atmosfer sütunu + yukarı giden araba (1 birim = 10 km) ---------- */
S.karman=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");
  // katman bantları (arka duvar)
  const BW=3.4;const bant=(y0,y1,h,ad,op=1)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(BW,y1-y0,.06),std(h,0,.9,{transparent:op<1,opacity:op}));m.position.set(0,(y0+y1)/2,-.7);sc.add(m);
    const y=yazi(ad,{boy:.2,renk:"#5a6170",sol:true});y.position.set(-BW/2+.1,Math.min(y1-.25,y0+.3),-.6);sc.add(y);return m};
  bant(0,1.2,"#cfe6f6","TROPOSFER");bant(1.2,5,"#dce7f5","STRATOSFER");bant(5,8,"#e5e1f3","MEZOSFER");bant(8,44,"#eee9f1","TERMOSFER",.9);
  // cetvel (sağ)
  const RX=BW/2-.05;sc.add(cizgi([V3(RX,0,-.5),V3(RX,44,-.5)],"#16213a",1));
  for(let k=0;k<=400;k+=10){const y=k/10;if(k>100&&k%50)continue;sc.add(cizgi([V3(RX,y,-.5),V3(RX+(k%50?.12:.25),y,-.5)],"#16213a",1));
    if(k===0||k===50||k===100||(k>100&&k%100===0)){const t=yazi(k+" KM",{boy:.2,renk:"#16213a"});t.position.set(RX-.45,y+.18,-.5);sc.add(t)}}
  const t12=yazi("12 KM",{boy:.2,renk:"#16213a"});t12.position.set(RX-.45,1.38,-.5);sc.add(t12);const t80=yazi("80 KM",{boy:.2,renk:"#16213a"});t80.position.set(RX-.45,8.18,-.5);sc.add(t80);
  // Kármán çizgisi (100 km) ve ABD sınırı (80 km)
  const kc=new THREE.Mesh(new THREE.BoxGeometry(BW+.3,.06,.08),bas("#e0452a"));kc.position.set(0,10,-.55);sc.add(kc);const kY=yazi("KÁRMÁN ÇİZGİSİ",{boy:.26,renk:"#e0452a"});kY.position.set(-.45,10.28,-.4);sc.add(kY);
  const uzY=yazi("UZAY ↑",{boy:.26,renk:"#16213a"});uzY.position.set(-.45,10.75,-.4);sc.add(uzY);
  const ac=cizgi([V3(-BW/2,8,-.5),V3(BW/2,8,-.5)],"#1580bd",1,.18);sc.add(ac);const aY=yazi("ABD SINIRI",{boy:.22,renk:"#1580bd"});aY.position.set(-.75,8.22,-.4);sc.add(aY);
  const q=yazi("UZAY NEREDE? ↑",{boy:.36,renk:"#e0452a"});q.position.set(-.2,3.2,-.3);sc.add(q);
  // troposfer: Everest, bulutlar, uçak
  const ev=everestM(.885);ev.position.set(-1.1,0,-.25);sc.add(ev);const evY=yazi("EVEREST",{boy:.2,renk:"#5a6170"});evY.position.set(-1.1,1.05,-.2);sc.add(evY);
  const bl=[[.9,.45],[-.5,.7],[1.2,.9]].map(([x,y])=>{const b=bulutM();b.scale.setScalar(.09);b.position.set(x,y,-.3);sc.add(b);return b});
  const uc=ucakM();uc.scale.setScalar(.42);uc.rotation.z=-PI/2;uc.position.set(-.8,1.0,-.1);sc.add(uc);
  // göktaşları (mezosfer)
  const MN=6;const met=[];for(let i=0;i<MN;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.05,10,8),bas("#e06a10"));m.userData.kabuk=1;sc.add(m);const iz=cizgi([V3(0,0,0),V3(0,0,0)],"#f0a020",1);sc.add(iz);met.push([m,iz,i/MN,-2+i*.75])}
  // hava tanecikleri (ölçek yüksekliği ≈ 8 km)
  const HN=420,hp=pts(HN,.11,false);sc.add(hp);const HP=hp.geometry.attributes.position.array,HC=hp.geometry.attributes.color.array;
  for(let i=0;i<HN;i++){let y=-.8*Math.log(1-rnd()*.999);y=Math.min(y,9.6);HP.set([-BW/2+.15+rnd()*(BW-.3),y,-.45+rnd()*.3],i*3);HC.set([.08,.5,.75],i*3)}hp.geometry.attributes.position.needsUpdate=hp.geometry.attributes.color.needsUpdate=true;
  const hY=yazi("%99,99997 ↓",{boy:.4,renk:"#1580bd"});hY.position.set(0,8.9,-.3);sc.add(hY);
  // araba (burnu yukarı) + sayaçlar
  const ar=araba();ar.scale.setScalar(.5);ar.rotation.z=PI/2;sc.add(ar);const AX=.25;
  const izA=new THREE.Mesh(new THREE.BoxGeometry(.06,1,.06),bas("#de8400"));sc.add(izA);
  const kmS=dyazi({boy:.26,renk:"#16213a",gen:8});sc.add(kmS);const sS=dyazi({boy:.26,renk:"#e0452a",gen:10});sc.add(sS);
  const kd=kadranM("#e0452a");kd.scale.setScalar(.38);sc.add(kd);
  // Uzay İstasyonu (400 km)
  const st=iss();st.scale.setScalar(.22);st.position.set(-.5,40,-.2);st.rotation.x=.5;sc.add(st);const stY=yazi("UZAY İSTASYONU",{boy:.24,renk:"#16213a"});stY.position.set(-.3,40.9,-.2);sc.add(stY);
  // ELMA (x=30): 8 cm elma + 0,6 mm hava kabuğu, kredi kartı karşılaştırması
  const XE=30;const el=new THREE.Mesh(new THREE.SphereGeometry(1.0,48,32),std("#e0452a",0,.45));el.scale.y=.92;el.position.set(XE-1.0,1.15,0);sc.add(el);
  const sap=new THREE.Mesh(new THREE.CylinderGeometry(.04,.05,.4,8),std("#8a5a2b",0,.7));sap.position.set(XE-1.0,2.15,0);sap.rotation.z=.2;sc.add(sap);
  const yp=new THREE.Mesh(new THREE.SphereGeometry(.22,12,8),std("#19c46c",0,.6));yp.scale.set(1.4,.35,.7);yp.position.set(XE-.78,2.2,0);sc.add(yp);
  const kab=new THREE.Mesh(new THREE.SphereGeometry(1.0*1.016,48,32),new THREE.MeshBasicMaterial({color:L("#5fb4ff"),transparent:true,opacity:.45,depthWrite:false}));kab.userData.kabuk=1;kab.scale.y=.92;kab.position.copy(el.position);sc.add(kab);
  const eY=yazi("8 CM",{boy:.3,renk:"#16213a"});eY.position.set(XE-1.0,-.12,.9);sc.add(eY);const eO=olcu(V3(XE-2.0,.15,.9),V3(XE,.15,.9),"",{},{});eO.children[3].visible=false;sc.add(eO);
  const BX=XE+.75,MM=1.5;const bH=new THREE.Mesh(new THREE.BoxGeometry(.45,1,.3),std("#5fb4ff",0,.5));sc.add(bH);const bK=new THREE.Mesh(new THREE.BoxGeometry(.45,1,.3),std("#9aa3b5",.3,.4));sc.add(bK);
  const bHY=yazi("HAVA",{boy:.24,renk:"#1580bd"});bHY.position.set(BX,-.3,0);sc.add(bHY);const bKY=yazi("KART",{boy:.24,renk:"#5a6170"});bKY.position.set(BX+.8,-.3,0);sc.add(bKY);
  const bHS=dyazi({boy:.22,renk:"#1580bd",gen:8});sc.add(bHS);const bKS=dyazi({boy:.22,renk:"#5a6170",gen:8});sc.add(bKS);
  const kart=new THREE.Mesh(new THREE.BoxGeometry(1.1,.69,.03),std("#1580bd",.2,.4));kart.position.set(BX+.4,2.35,0);sc.add(kart);const cip=new THREE.Mesh(new THREE.BoxGeometry(.2,.16,.035),std("#f2c22a",.6,.3));cip.position.set(BX+.15,2.4,.005);sc.add(cip);
  const bY=yazi("× BÜYÜTÜLDÜ",{boy:.18,renk:"#5a6170"});bY.position.set(BX+.4,1.85,0);sc.add(bY);
  const A={yer:{t:V3(0,2.2,0),d:8.5,p:.05,ky:.1},ucak:{t:V3(0,.95,0),d:6.5,p:.06,ky:.12},met:{t:V3(0,6.8,0),d:8.5,p:.03,ky:.12},kar:{t:V3(0,10.2,0),d:8.5,p:.03,ky:.12},
    hava:{t:V3(0,8.2,0),d:14,p:.04,ky:0},elma:{t:V3(XE,1.3,0),d:9.5,p:.06,ky:.12},abd:{t:V3(0,7.7,0),d:8.5,p:.03,ky:.12},son:{t:V3(0,10.8,0),d:12,p:.04,ky:.1}};
  const MP={soru:"yer",ucak:"ucak",meteor:"met",karman:"kar",hesap:"takip",hava:"hava",elma:"elma",iss:"takip",abd:"abd",son:"son"};
  const arY=(mod,u)=>mod==="soru"?.55:mod==="ucak"||mod==="meteor"?.55:mod==="karman"?.55:mod==="hesap"?lerp(.55,10,eio(sm(.08,.9,u))):mod==="iss"?lerp(10,39.3,eio(sm(.05,.85,u))):mod==="abd"?8:mod==="elma"||mod==="hava"?.55:10;
  const tq=cam(46);const poz=(m,u)=>{let k=MP[m]||"yer",P;if(k==="takip"){P={t:V3(0,arY(m,u)+.5,0),d:8.5,p:.03,ky:.12}}else P=A[k];orb(tq,P.t,P.d,PI/2+(u||0)*.04,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k:k==="elma"?"elma":"sutun"}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    q.visible=mod==="soru";kc.visible=kY.visible=uzY.visible=mod!=="soru"&&mod!=="abd";
    const abdV=mod==="abd"||mod==="son";ac.visible=aY.visible=abdV;hY.visible=mod==="hava";
    // uçak ve bulutlar
    uc.position.x=-1.5+((t*.35)%3.0);bl.forEach((b,i)=>{b.position.x=[.9,-.5,1.2][i]+Math.sin(t*.3+i)*.15});
    // göktaşları: mezosferde yanar
    met.forEach(([m,iz,ph,x0])=>{const f=(t*.45+ph)%1;const x=x0*.6+f*1.0,y=9.0-f*3.6;m.position.set(x,y,-.2);const g=sm(.1,.3,f)*(1-sm(.75,.95,f));m.scale.setScalar(.4+g*.8);
      const mvz=mod==="meteor"||mod==="hava"||mod==="son";m.visible=mvz&&f<.95;const p=iz.geometry.attributes.position.array;p.set([x,y,-.2,x-.5*g,y+1.4*g,-.2]);iz.geometry.attributes.position.needsUpdate=true;iz.visible=mvz&&g>.05});
    // araba
    const y=arY(mod,u);ar.position.set(AX,y-.45,.1);ar.teker.forEach(w=>{w.rotation.y=t*8});
    izA.visible=y>.6;izA.scale.y=Math.max(.001,y-.6);izA.position.set(AX,.6+(y-.6)/2-.45,.1);
    kmS.set(f0(y*10)+" KM");kmS.visible=mod!=="abd";kmS.position.set(AX,y+.8,.3);
    let dk=null;if(mod==="hesap")dk=y*6;else if(mod==="iss")dk=60+(y-10)*6;else if(mod==="abd")dk=48;else if(mod==="son")dk=60;
    sS.visible=kd.visible=dk!==null;if(dk!==null){sS.set(dk>=60?(Math.floor(dk/60)+" SA "+(Math.round(dk%60)?Math.round(dk%60)+" DK":"")).trim():Math.round(dk)+" DK");sS.position.set(-.85,y-1.3,.3);
      kd.position.set(-.85,y-.7,.3);kd.ibre((dk%60)/60*2*PI+(dk>=60&&dk%60<.5?0:0))}
    stY.visible=st.visible=mod==="iss"||mod==="son";st.rotation.y=t*.2;
    // elma
    const ek=mod==="elma"?eio(sm(.25,.75,u)):1;kab.material.opacity=.45;eO.ilerle(mod==="elma"?sm(.0,.3,u):1);
    const hH=.63*MM*ek,kH=.76*MM*(mod==="elma"?eio(sm(.6,.9,u)):1);bH.scale.y=Math.max(.001,hH);bH.position.set(BX,hH/2,0);bK.scale.y=Math.max(.001,kH);bK.position.set(BX+.8,kH/2,0);
    bHS.set("≈ "+(.6*ek).toFixed(1).replace(".",",")+" MM");bHS.position.set(BX,hH+.3,0);bKS.set("0,76 MM");bKS.position.set(BX+.8,kH+.3,0);bKS.visible=kH>.05;
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ---------- LNG: doğalgaz sıvılaşınca 600 kat küçülür ---------- */
S.lng=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);const f0=v=>Math.round(v).toLocaleString("tr-TR");
  // ANA (x=0): 1 m³ küp (gaz → sıvı) + 600 m³ gaz küpü (kenar 8,43)
  const KX=-1.2;const kup=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshStandardMaterial({color:L("#ffe7a0"),transparent:true,opacity:.25,depthWrite:false}));kup.position.set(KX,.5,0);sc.add(kup);
  const kE=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1,1,1)),new THREE.LineBasicMaterial({color:L("#de8400")}));kE.position.copy(kup.position);sc.add(kE);
  const siv=new THREE.Mesh(new THREE.BoxGeometry(.98,1,.98),std("#7cc6ef",0,.2,{transparent:true,opacity:.75}));sc.add(siv);
  const kY=yazi("1 M³",{boy:.3,renk:"#16213a"});kY.position.set(KX,1.3,.5);sc.add(kY);
  const BK=Math.cbrt(600);const buy=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(1,1,1)),new THREE.LineBasicMaterial({color:L("#de8400")}));sc.add(buy);
  const buyY=dyazi({boy:.9,renk:"#de8400",gen:12});sc.add(buyY);
  const NP=220,gp=pts(NP,.1,false);sc.add(gp);const GP=gp.geometry.attributes.position.array,GC=gp.geometry.attributes.color.array;const GD=[];for(let i=0;i<NP;i++)GD.push([rnd(),rnd(),rnd(),rnd()*6.28,.4+rnd()*.6]);
  const ks=kisiM();ks.position.set(KX-1.1,0,.3);sc.add(ks);
  const q=yazi("? KAT",{boy:.6,renk:"#e0452a"});q.position.set(KX+.2,2.6,0);sc.add(q);
  // termometre + dondurucu
  const tm=termoM();tm.scale.setScalar(.6);tm.position.set(KX+1.6,0,0);sc.add(tm);tm.children.forEach(ch=>{if(ch.isSprite)ch.visible=false});
  const tmS=dyazi({boy:.36,renk:"#1580bd",gen:9});sc.add(tmS);const dl=dolapM();dl.position.set(KX-2.0,0,-.2);sc.add(dl);const dlY=yazi("−18 °C",{boy:.26,renk:"#1580bd"});dlY.position.set(KX-2.0,2.15,-.2);sc.add(dlY);
  const kar=[];for(let i=0;i<24;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.035,6,5),bas("#8fd0ff"));m.userData.kabuk=1;sc.add(m);kar.push(m)}
  // HAVUZ (x=30): olimpik havuz 50×25×2 m (1 birim = 5 m), ¼'ü dolar
  const XH=30,HL=10,HW=5,HD=.4;const hv=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(HL,HD,HW)),new THREE.LineBasicMaterial({color:L("#16213a")}));hv.position.set(XH,HD/2,0);sc.add(hv);
  const hz=new THREE.Mesh(new THREE.BoxGeometry(HL,.02,HW),std("#dfe8f0",0,.8));hz.position.set(XH,.01,0);sc.add(hz);
  for(let i=1;i<8;i++){const l=cizgi([V3(XH-HL/2,.03,-HW/2+i*HW/8),V3(XH+HL/2,.03,-HW/2+i*HW/8)],"#9aa3b5",1);sc.add(l)}
  const hs=new THREE.Mesh(new THREE.BoxGeometry(1,HD,HW),std("#3d9be0",0,.3,{transparent:true,opacity:.8}));sc.add(hs);
  const hO=olcu(V3(XH-HL/2,0,HW/2+.4),V3(XH+HL/2,0,HW/2+.4),"50 M","#e0452a",{boy:.4,yer:V3(0,-.4,0),n:V3(0,1,0)});sc.add(hO);
  const hS=dyazi({boy:.6,renk:"#1580bd",gen:10});hS.position.set(XH-HL/4,1.6,0);sc.add(hS);
  // ENERJİ (x=60): kWh sütunu + buzdolabı + 35 yıl
  const XK=60,CH=2.4;const col=new THREE.Mesh(new THREE.BoxGeometry(.7,1,.5),std("#19c46c",0,.5));sc.add(col);const colE=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(.7,CH,.5)),new THREE.LineBasicMaterial({color:L("#16213a")}));colE.position.set(XK-.85,CH/2,0);sc.add(colE);
  const cS=dyazi({boy:.42,renk:"#13a35a",gen:10});sc.add(cS);
  const bd=dolapM();bd.scale.setScalar(1.3);bd.position.set(XK+.35,0,0);sc.add(bd);
  const YN=35,yil=[];for(let i=0;i<YN;i++){const m=new THREE.Mesh(new THREE.BoxGeometry(.23,.23,.06),std("#e3e6ec",0,.6));m.position.set(XK+1.15+(i%7)*.28,2.6-Math.floor(i/7)*.32,0);sc.add(m);yil.push(m)}
  const yS=dyazi({boy:.42,renk:"#1580bd",gen:8});yS.position.set(XK+2.0,3.0,0);sc.add(yS);
  // GEMİ (x=90): sıvı gaz gemisi (4 küresel tank), deniz, gaz bulutu → evler
  const XG=90;const den=new THREE.Mesh(new THREE.BoxGeometry(16,.1,8),std("#3d9be0",0,.4));den.position.set(XG,.05,0);sc.add(den);
  const gm=new THREE.Group();const gv=new THREE.Mesh(new THREE.BoxGeometry(6,.7,1.2),std("#e0452a",0,.6));gv.position.y=.35;gm.add(gv);const gu=new THREE.Mesh(new THREE.BoxGeometry(6,.35,1.2),std("#16213a",0,.6));gu.position.y=.85;gm.add(gu);
  const pr=new THREE.Mesh(new THREE.ConeGeometry(.6,1,4),std("#16213a",0,.6));pr.rotation.z=-PI/2;pr.rotation.x=PI/4;pr.scale.set(1,1.2,.85);pr.position.set(3.4,.85,0);gm.add(pr);
  const kb=new THREE.Mesh(new THREE.BoxGeometry(.6,.9,1),std("#f7f8fa",0,.5));kb.position.set(-2.5,1.45,0);gm.add(kb);
  const tk=[];for(let i=0;i<4;i++){const s=new THREE.Mesh(new THREE.SphereGeometry(.55,24,16),std("#eef1f6",.2,.4));s.position.set(-1.4+i*1.25,1.3,0);gm.add(s);tk.push(s)}
  gm.position.set(XG-1,.15,0);sc.add(gm);const gY=dyazi({boy:.45,renk:"#16213a",gen:14});gY.position.set(XG-1,2.9,0);sc.add(gY);
  const BN=260,bp=pts(BN,.16,false);sc.add(bp);const BP=bp.geometry.attributes.position.array,BC=bp.geometry.attributes.color.array;const BD=[];for(let i=0;i<BN;i++)BD.push([rnd()*2-1,rnd(),rnd()*2-1,rnd()*6.28]);
  const ev=[];for(let i=0;i<10;i++){const e=evM();e.scale.setScalar(.45);e.position.set(XG+4.2+(i%5)*.85,.1,-1.2+Math.floor(i/5)*1.3);sc.add(e);ev.push(e)}
  const kd=kadranM("#e0452a");kd.scale.setScalar(.6);kd.position.set(XG+5.9,2.2,0);sc.add(kd);const kdY=yazi("1 GÜN",{boy:.3,renk:"#e0452a"});kdY.position.set(XG+5.9,1.3,0);sc.add(kdY);
  const A={ana:{t:V3(KX-.25,1.1,0),d:10.5,w:PI/2-.15,p:.14,ky:.12},buyuk:{t:V3(KX+BK/2-.5,BK/2,BK/2-.5),d:26,w:PI/2-.35,p:.22,ky:.1},hav:{t:V3(XH,0,0),d:24,w:PI/2-.12,p:.62,ky:.08},
    kwh:{t:V3(XK+.6,1.25,0),d:10.5,w:PI/2,p:.08,ky:.1},gemi:{t:V3(XG-.8,1,0),d:18,w:PI/2-.2,p:.2,ky:.1},ulke:{t:V3(XG+2.0,1,0),d:27,w:PI/2-.15,p:.2,ky:.1}};
  const MP={soru:"ana",soguk:"ana",sivi:"ana",kat:"buyuk",kup:"hav",kwh:"kwh",dolap:"kwh",gemi:"gemi",ulke:"ulke",son:"buyuk"};
  const tq=cam(46);const poz=(m,u)=>{const k=MP[m]||"ana",P=A[k];orb(tq,P.t,P.d,P.w+(u||0)*.05,P.p);kaydir(tq,P.d*P.ky);return{p:tq.position.clone(),q:tq.quaternion.clone(),k:k==="buyuk"?"ana":k==="ulke"?"gemi":k}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    q.visible=mod==="soru";
    // soğutma: termometre 15 → −162, kar taneleri
    const sk=mod==="soru"?0:mod==="soguk"?eio(sm(.1,.8,u)):1;const T=lerp(15,-162,sk);tmS.set(f0(T)+" °C");tmS.position.set(KX+1.6,2.75,0);
    const tl=tm.children.filter(ch=>ch.isMesh&&ch.geometry.type==="CylinderGeometry");const mv=tl[1],kr=tl[2];if(mv&&kr){const h=lerp(1.6,.15,sk);mv.scale.y=h;mv.position.y=.25+h/2;kr.visible=false}
    tm.visible=dl.visible=dlY.visible=tmS.visible=mod==="soguk"||mod==="sivi"||mod==="soru";
    kar.forEach((m,i)=>{const f=(t*.4+i/24)%1;m.position.set(KX-.5+((i*.37)%1),1.6-f*1.6,-.45+((i*.61)%1)*.9);m.visible=(mod==="soguk"&&u>.2)||mod==="sivi"});
    // sıvılaşma: gaz tanecikleri dibe çöker, sıvı yükselir
    const lq=mod==="soru"||mod==="soguk"?(mod==="soguk"?sm(.6,1,u)*.3:0):mod==="sivi"?lerp(.3,1,eio(sm(.05,.7,u))):1;
    const ex=mod==="kat"?eio(sm(.15,.75,u)):mod==="son"?1:0;
    const lv=1/600*1000;const sh=Math.max(.02,lerp(.02,1,lq))*(1-ex*0);siv.scale.y=lq>0?Math.max(.001,lerp(.0,.98,lq)):.001;siv.position.set(KX,siv.scale.y/2+.01,0);siv.visible=lq>0;
    kup.material.opacity=.25;
    const bk=lerp(1,BK,ex);buy.scale.setScalar(bk);buy.position.set(KX-.5+bk/2,bk/2,-.5+bk/2);buy.visible=ex>.01;buyY.visible=ex>.3;buyY.set(f0(Math.pow(bk,3))+" M³ GAZ");buyY.position.set(KX-.5+bk/2,bk*.62,-.5+bk+.2);
    for(let i=0;i<NP;i++){const[a,b,cc,ph,sp]=GD[i];const free=1-lq;let x=KX-.45+((a+t*.06*sp)%1)*.9,y=.05+((b+Math.sin(t*sp+ph)*.06+1)%1)*.9*Math.max(.05,free),z=-.45+cc*.9;
      if(ex>0){x=lerp(x,KX-.5+a*bk,ex);y=lerp(y,.05+b*bk,ex);z=lerp(z,-.5+cc*bk,ex)}GP.set([x,y,z],i*3);const on=(lq<.98||ex>0)?1:0;GC.set([.95*on,.6*on,.1*on],i*3)}
    gp.geometry.attributes.position.needsUpdate=gp.geometry.attributes.color.needsUpdate=true;
    // havuz: ¼ dolar
    const hk=mod==="kup"?eio(sm(.2,.8,u)):1;hs.scale.x=Math.max(.001,HL/4*hk);hs.position.set(XH-HL/2+HL/8*hk,HD/2,0);hO.ilerle(mod==="kup"?sm(0,.3,u):1);hS.set(f0(600*hk)+" M³");
    // enerji
    const ck=mod==="kwh"?eio(sm(.3,.85,u)):1;const chh=CH*ck*.95;col.scale.y=Math.max(.001,chh);col.position.set(XK-.85,chh/2,0);cS.set(f0(6420*ck)+" KWH");cS.position.set(XK-.6,chh+.4,0);
    const ny=mod==="dolap"?Math.round(YN*eio(sm(.2,.85,u))):mod==="kwh"?0:YN;yil.forEach((m,i)=>m.material.color.copy(L(i<ny?"#1580bd":"#e3e6ec")));yS.set(ny+" YIL");bd.visible=true;
    // gemi + gaz bulutu → evler
    gm.position.y=.15+Math.sin(t*1.2)*.04;gm.rotation.z=Math.sin(t*.9)*.01;gY.set(mod==="ulke"?"1 GEMİ":"≈ "+f0(165000*(mod==="gemi"?eio(sm(.05,.4,u)):1))+" M³");
    const bk2=mod==="gemi"?eio(sm(.45,.95,u)):mod==="ulke"?1:0;const uk=mod==="ulke"?eio(sm(.1,.8,u)):0;
    for(let i=0;i<BN;i++){const[a,b,cc,ph]=BD[i];const r=lerp(.3,3.2,bk2);let x=XG-1+a*r*1.6,y=1.4+b*r*1.1+Math.sin(t+ph)*.05,z=cc*r*.8;
      if(uk>0){const f=cl(uk*1.4-(i/BN)*.4);const tx=XG+4.2+(i%5)*.85,tz=-1.2+(Math.floor(i/5)%2)*1.3;x=lerp(x,tx,f);y=lerp(y,.6,f);z=lerp(z,tz,f)}
      BP.set([x,y,z],i*3);const v=bk2>0?1:0;BC.set([.95*v,.6*v,.1*v],i*3)}bp.geometry.attributes.position.needsUpdate=bp.geometry.attributes.color.needsUpdate=true;
    const ev1=mod==="ulke";ev.forEach((e,i)=>{e.visible=ev1;e.children[0].material.color.copy(L(uk>i/10?"#ffd45a":"#c9ccd3"))});
    kd.visible=kdY.visible=ev1;kd.ibre(uk*2*PI);
    const on=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const Pa=poz(on,1),Pb=poz(mod,u);const k=Pa.k!==Pb.k?1:eio(sm(0,.35,u));c.position.lerpVectors(Pa.p,Pb.p,k);c.quaternion.slerpQuaternions(Pa.q,Pb.q,k)}}};

/* ================= BOY: uzayda aylarca kalsan boyun kaç cm uzar ================= */
S.boy=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);sc.add(new THREE.AmbientLight(L("#5a6a88"),.95));const dl=new THREE.DirectionalLight(L("#ffffff"),1.4);dl.position.set(3,5,10);sc.add(dl);
  const f1=v=>v.toFixed(1).replace(".",",");const H0=1.81;
  // ANA (x=0): süzülen astronot (istasyon içi tulum) + boy cetveli
  const e=dunya(1.3);e.position.set(3.2,1.6,-6);sc.add(e);
  const gk=new THREE.Group();sc.add(gk);const ks=kisiM({giy:"#1580bd",pan:"#16213a"});gk.add(ks);
  const bay=new THREE.Mesh(new THREE.BoxGeometry(.16,.1,.02),bas("#e0452a"));bay.position.set(.08,1.32,.17);ks.add(bay);
  const RX=-.62,TK=[];const cet=new THREE.Mesh(new THREE.BoxGeometry(.14,2.1,.03),std("#f7f8fa",0,.6));cet.position.set(RX,1.05,0);sc.add(cet);
  for(let cm=0;cm<=200;cm+=1){const y=cm/100;if(cm%10&&(cm<165||cm>195))continue;const w=cm%50===0?.12:cm%10===0?.08:.035;const l=cizgi([V3(RX+.07-w,y,.02),V3(RX+.07,y,.02)],"#16213a",1);sc.add(l);TK.push(l);
    if(cm%50===0){const t=yazi(String(cm),{boy:.09,renk:"#16213a"});t.position.set(RX-.16,y,.02);sc.add(t)}}
  const cz0=cizgi([V3(RX,H0,.02),V3(.35,H0,.02)],"#5a6170",1,.03);sc.add(cz0);const cz1=cizgi([V3(RX,0,.03),V3(.35,0,.03)],"#e0452a",1);sc.add(cz1);
  const uz=new THREE.Mesh(new THREE.BoxGeometry(.05,1,.035),bas("#e0452a"));sc.add(uz);
  const lA=yazi("180 CM",{boy:.12,renk:"#5a6170"});lA.position.set(.72,H0-.26,0);sc.add(lA);const lB=dyazi({boy:.13,renk:"#e0452a",gen:10});sc.add(lB);
  const q=yazi("? CM",{boy:.3,renk:"#e0452a"});q.position.set(.75,2.05,0);sc.add(q);
  const kart=new THREE.Group();const kg=new THREE.Mesh(new THREE.BoxGeometry(.0856,.054,.003),std("#1580bd",.2,.4));kart.add(kg);const cip=new THREE.Mesh(new THREE.BoxGeometry(.012,.009,.001),std("#f2c46b",.7,.3));cip.position.set(-.025,.006,.002);kart.add(cip);
  const ks_=new THREE.Mesh(new THREE.BoxGeometry(.0856,.008,.001),bas("#16213a"));ks_.position.set(0,-.014,.002);kart.add(ks_);kart.position.set(RX+.02,H0+.027,.04);sc.add(kart);
  const kY=yazi("5,4 CM",{boy:.022,renk:"#1580bd"});kY.position.set(RX+.02,H0+.068,.04);sc.add(kY);
  // OMURGA (x=20): omurlar + diskler, yerçekimi oku
  const XO=20;const om=[],ds=[];const omM=std("#d9b98a",0,.6),dsM=std("#5fb3ea",0,.4);for(let i=0;i<7;i++){const m=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,.32,32),omM);sc.add(m);om.push(m);
    const cq=new THREE.Mesh(new THREE.BoxGeometry(.22,.26,.5),omM);cq.position.z=-.55;m.add(cq);if(i<6){const d=new THREE.Mesh(new THREE.CylinderGeometry(.47,.47,1,32),dsM);sc.add(d);ds.push(d)}}
  const gOk=okM("#e0452a",.08);gOk.rotation.z=-PI/2;sc.add(gOk);const gY=yazi("YERÇEKİMİ",{boy:.3,renk:"#e0452a"});sc.add(gY);const aY=yazi("AĞIRLIKSIZ",{boy:.3,renk:"#1580bd"});sc.add(aY);
  const oY=yazi("OMUR",{boy:.26,renk:"#8a6d3b"});sc.add(oY);const dY=yazi("DİSK",{boy:.26,renk:"#1580bd"});sc.add(dY);const oL=dyazi({boy:.32,renk:"#e0452a",gen:8});sc.add(oL);
  // GÜN (x=40): ilk günlerde hızlı uzama, sonra düz
  const XG=40,GX0=XG-2.4,GW=.45,GH=.8;const ax=cizgi([V3(GX0,2.9,0),V3(GX0,0,0),V3(GX0+4.9,0,0)],"#16213a",1);sc.add(ax);
  const gp=[];for(let i=0;i<=120;i++){const d=i/12;gp.push(V3(GX0+d*GW,3*GH*(1-Math.exp(-d/1.3)),0))}const eg=cizgi(gp,"#e0452a",1);sc.add(eg);
  const uc=new THREE.Mesh(new THREE.SphereGeometry(.12,16,12),bas("#e0452a"));sc.add(uc);const pl=cizgi([V3(GX0,3*GH,0),V3(GX0+4.9,3*GH,0)],"#1580bd",1,.12);sc.add(pl);
  for(let d=0;d<=10;d+=2){const t=yazi(String(d),{boy:.26,renk:"#5a6170"});t.position.set(GX0+d*GW,-.3,0);sc.add(t)}
  const gX=yazi("GÜN",{boy:.3,renk:"#16213a"});gX.position.set(GX0+4.6,-.6,0);sc.add(gX);const gYY=yazi("%3",{boy:.36,renk:"#1580bd"});gYY.position.set(GX0-.5,3*GH,0);sc.add(gYY);
  const gS=dyazi({boy:.42,renk:"#e0452a",gen:9});sc.add(gS);
  // KOLTUK (x=60): boy %3 / oturma boyu %6 sütunları + koltuk
  const XK=60;const s1=new THREE.Mesh(new THREE.BoxGeometry(.8,1,.5),std("#1580bd",0,.5)),s2=new THREE.Mesh(new THREE.BoxGeometry(.8,1,.5),std("#de8400",0,.5));sc.add(s1,s2);
  const s1Y=dyazi({boy:.38,renk:"#1580bd",gen:6}),s2Y=dyazi({boy:.38,renk:"#de8400",gen:6});sc.add(s1Y,s2Y);
  const s1A=yazi("BOY",{boy:.3,renk:"#16213a"});s1A.position.set(XK-1.6,-.3,.4);const s2A=yazi("OTURMA",{boy:.3,renk:"#16213a"});s2A.position.set(XK-.2,-.3,.4);sc.add(s1A,s2A);
  const kol=new THREE.Group();const km=std("#3a4152",0,.6);const ot=new THREE.Mesh(new THREE.BoxGeometry(1,.15,1),km);ot.position.y=.9;const sr=new THREE.Mesh(new THREE.BoxGeometry(1,1.5,.15),km);sr.position.set(0,1.6,-.45);const ay_=new THREE.Mesh(new THREE.BoxGeometry(.15,.85,.15),km);ay_.position.y=.42;kol.add(ot,sr,ay_);kol.position.set(XK+1.8,0,0);kol.rotation.y=-.5;sc.add(kol);
  const ko=kisiM({giy:"#1580bd",pan:"#16213a"});ko.poz(.0,0);ko.position.set(XK+1.85,.15,.35);ko.rotation.y=-.5;sc.add(ko);
  // İKİZ (x=80): aynı boydaki ikizler, biri uzaydan 5 cm uzun döner
  const XI=80;const i1=kisiM({giy:"#de8400",pan:"#16213a"}),i2=kisiM({giy:"#1580bd",pan:"#16213a"});i1.position.set(XI-.5,0,0);i2.position.set(XI+.5,0,0);sc.add(i1,i2);
  const iL1=cizgi([V3(XI-.9,H0,0),V3(XI+1.2,H0,0)],"#5a6170",1,.04),iL2=cizgi([V3(XI+.1,H0*1.028,0),V3(XI+1.2,H0*1.028,0)],"#e0452a",1);sc.add(iL1,iL2);
  const iY=yazi("+5 CM",{boy:.14,renk:"#e0452a"});iY.position.set(XI+1.5,H0+.03,0);sc.add(iY);const iA=yazi("DÜNYA'DA",{boy:.13,renk:"#de8400"}),iB=yazi("≈ 1 YIL UZAYDA",{boy:.13,renk:"#1580bd"});iA.position.set(XI-.5,-.18,.3);iB.position.set(XI+.5,-.18,.3);sc.add(iA,iB);
  const P={ana:{t:V3(.05,1.0,0),d:5.8,w:PI/2-.1,p:.08,ky:.07},kart:{t:V3(RX+.06,H0+.035,0),d:.42,w:PI/2,p:.02,ky:.12},omu:{t:V3(XO,1.6,0),d:10.5,w:PI/2-.35,p:.18,ky:.08},gun:{t:V3(XG,1.2,0),d:11,w:PI/2,p:.03,ky:.11},
    kol:{t:V3(XK+.3,1.2,0),d:10.5,w:PI/2-.12,p:.1,ky:.12},iki:{t:V3(XI+.3,1.0,0),d:6.2,w:PI/2-.08,p:.05,ky:.12}};
  const MP={soru:"ana",omur:"omu",gevse:"omu",yuzde:"ana",hesap:"ana",kart:"kart",gun:"gun",koltuk:"kol",ikiz:"iki",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;e.ayar(t,{rot:.6});
    // büyüme payı
    const gr=mod==="yuzde"?eio(sm(.15,.8,u)):["hesap","kart","son"].includes(mod)?1:0;const yuz=mod==="soru"||mod==="son";
    const fl=yuz?Math.sin(t*1.3)*.06:0;gk.position.set(0,fl,0);gk.rotation.z=yuz?Math.sin(t*.7)*.12:0;gk.scale.set(1,1+.03*gr,1);
    const cv=!yuz||mod==="son";[cet,cz0,lA].forEach(x=>x.visible=!yuz);TK.forEach(x=>x.visible=!yuz);cet.userData.l=cet.userData.l||sc.children.filter(ch=>ch.isSprite&&ch.position.x<RX-.1&&ch.position.x>RX-.3);cet.userData.l.forEach(x=>x.visible=!yuz&&mod!=="kart");lA.visible=!yuz&&mod!=="kart";cz1.visible=false;
    const top=H0*(1+.03*gr);uz.visible=!yuz&&gr>.01;uz.scale.y=Math.max(.001,top-H0);uz.position.set(RX+.1,(H0+top)/2,.02);
    lB.visible=!yuz&&gr>.01&&mod!=="kart";lB.set("+"+f1(180*.03*gr)+" CM");lB.position.set(.72,top-.08,0);q.visible=mod==="soru";q.material.opacity=sm(.3,.5,u);
    kart.visible=kY.visible=mod==="kart";if(mod==="kart"){const k=eob(sm(.1,.45,u));kart.scale.setScalar(Math.max(.01,k));kY.material.opacity=sm(.2,.35,u)}
    // omurga
    const gv=mod==="gevse"?eio(sm(.1,.7,u)):0;const dh=lerp(.07,.15,gv);let y=.1;for(let i=0;i<7;i++){om[i].position.set(XO,y+.16,0);y+=.32;if(i<6){ds[i].scale.set(1,dh,1);ds[i].position.set(XO,y+dh/2,0);y+=dh}}
    const okv=1-sm(0,.35,gv);gOk.position.set(XO-1.45,2.5,0);gOk.boy(.9);gOk.scale.setScalar(Math.max(.01,okv));gY.position.set(XO-1.45,1.15,0);gY.material.opacity=okv;aY.position.set(XO-1.5,1.6,0);aY.material.opacity=sm(.4,.7,gv);
    oY.position.set(XO+1.35,om[5].position.y,0);dY.position.set(XO+1.3,ds[1].position.y,0);oL.set("+"+Math.round(gv*100*(6*.08)/((7*.32+6*.07)))+" %");oL.visible=false;
    // gün grafiği
    const gk_=mod==="gun"?sm(.08,.85,u):1;eg.ilerle(gk_);const d=gk_*10;uc.position.set(GX0+d*GW,3*GH*(1-Math.exp(-d/1.3)),0);gS.set(Math.round(d)+". GÜN");gS.position.set(uc.position.x-.4,uc.position.y+.45,0);pl.visible=gYY.visible=mod!=="gun"||u>.5;
    // koltuk
    const kk=mod==="koltuk"?eio(sm(.1,.7,u)):1;const h1=1.35*kk,h2=2.7*kk;s1.scale.y=Math.max(.001,h1);s1.position.set(XK-1.6,h1/2,0);s2.scale.y=Math.max(.001,h2);s2.position.set(XK-.2,h2/2,0);
    s1Y.set("%"+Math.round(3*kk));s1Y.position.set(XK-1.6,h1+.35,0);s2Y.set("%"+Math.round(6*kk));s2Y.position.set(XK-.2,h2+.35,0);
    // ikizler
    const ik=mod==="ikiz"?eio(sm(.15,.7,u)):1;i2.scale.set(1,1+.028*ik,1);iL2.visible=iY.visible=ik>.05;iY.material.opacity=sm(.6,.9,ik);i1.rotation.y=Math.sin(t*.6)*.15;i2.rotation.y=-Math.sin(t*.6)*.15;
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>15?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= DUŞ: 10 dakikalık sıcak duş kaç telefon şarj eder ================= */
S.dus=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const f0=v=>Math.round(v).toLocaleString("tr-TR");const f1=v=>v.toFixed(1).replace(".",",");const ob=new THREE.Object3D();
  const zemin=(x,w=9,d=4)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,.1,d),std("#d5d9e0",0,.7));m.position.set(x,-.05,0);sc.add(m);return m};
  // ANA (x=0): duvar, ısıtıcı, boru, duş başlığı, akan su, kova + dakika kadranı
  zemin(0,8,3.5);const duv=new THREE.Mesh(new THREE.BoxGeometry(6,5.4,.2),std("#dfe6ee",0,.8));duv.position.set(0,2.7,-1.3);sc.add(duv);
  for(let i=0;i<6;i++)for(let j=0;j<5;j++){const l=cizgi([V3(-3+i,.0,-1.19),V3(-3+i,5.4,-1.19)],"#c3ccd8",1);if(j===0)sc.add(l)}for(let j=1;j<6;j++)sc.add(cizgi([V3(-3,j,-1.19),V3(3,j,-1.19)],"#c3ccd8",1));
  const bor=std("#9aa3b5",.6,.3);const bo=(a,b,r=.07,m=bor)=>{const x=new THREE.Mesh(new THREE.CylinderGeometry(r,r,1,12),m);segAyar(x,a,b);sc.add(x);return x};
  const SX=-.9,SY=4.2;bo(V3(-2.3,2.2,-1.1),V3(-2.3,4.5,-1.1));bo(V3(-2.3,4.5,-1.1),V3(SX,4.5,-1.1));bo(V3(SX,4.5,-1.1),V3(SX,4.5,-.2));bo(V3(SX,4.5,-.2),V3(SX,SY+.1,-.2));
  const bsl=new THREE.Mesh(new THREE.CylinderGeometry(.14,.55,.25,28),bor);bsl.position.set(SX,SY,-.2);sc.add(bsl);
  const isi=new THREE.Group();const ib=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,1.7,28),std("#f7f8fa",.1,.5));isi.add(ib);const ie=new THREE.Mesh(new THREE.BoxGeometry(.4,.2,.05),bas("#e0452a"));ie.position.set(0,.3,.56);isi.add(ie);isi.position.set(-2.3,1.3,-.6);sc.add(isi);
  const iY=yazi("ISITICI",{boy:.26,renk:"#16213a"});iY.position.set(-2.3,2.4,-.5);sc.add(iY);
  const NS=90;const sSu=new THREE.InstancedMesh(new THREE.CylinderGeometry(.018,.018,.24,6),bas("#3d9be0"),NS);sSu.frustumCulled=false;sc.add(sSu);
  const buh=[];for(let i=0;i<5;i++){const p=[];for(let j=0;j<=20;j++)p.push(V3(Math.sin(j*.5)*.1,j*.05,0));const l=cizgi(p,"#9aa3b5",1);sc.add(l);buh.push(l)}
  const kova=kapM(.62,1.1);kova.position.set(SX,0,-.2);sc.add(kova);const kd=kadranM("#de8400");kd.scale.setScalar(.55);kd.position.set(1.5,3.5,0);sc.add(kd);const kdY=yazi("1 DK",{boy:.3,renk:"#de8400"});kdY.position.set(1.5,2.75,0);sc.add(kdY);
  const kS=dyazi({boy:.42,renk:"#1580bd",gen:8});kS.position.set(1.5,2.2,0);sc.add(kS);const q=yazi("? TELEFON",{boy:.5,renk:"#e0452a"});q.position.set(1.45,2.9,0);sc.add(q);const sS=dyazi({boy:.42,renk:"#13a35a",gen:14});sS.position.set(1.45,2.9,0);sc.add(sS);
  // LİTRE (x=30): 5 damacana dolar
  const XL=30;zemin(XL,8,3);const dm=[];for(let i=0;i<5;i++){const d=kapM(.5,1.5);const b=new THREE.Mesh(new THREE.CylinderGeometry(.17,.5,.26,28,1,true),new THREE.MeshStandardMaterial({color:L("#cfe4f2"),transparent:true,opacity:.35,side:THREE.DoubleSide}));b.position.y=1.63;const n=new THREE.Mesh(new THREE.CylinderGeometry(.17,.17,.2,20),std("#1580bd",0,.5));n.position.y=1.85;d.add(b,n);d.position.set(XL-2.2+i*1.1,0,0);sc.add(d);dm.push(d)}
  const lS=dyazi({boy:.6,renk:"#1580bd",gen:8});lS.position.set(XL,2.45,0);sc.add(lS);
  // ISI (x=60): 15 °C → 40 °C termometreleri
  const XT=60;zemin(XT,8,3);const t1=termoM(),t2=termoM();t1.scale.setScalar(.7);t2.scale.setScalar(.7);t1.position.set(XT-1.3,0,0);t2.position.set(XT+1.0,0,0);sc.add(t1,t2);
  const tA=yazi("MUSLUK",{boy:.3,renk:"#1580bd"}),tB=yazi("DUŞ",{boy:.3,renk:"#e0452a"});tA.position.set(XT-1.3,3.3,.3);tB.position.set(XT+1.0,3.3,.3);sc.add(tA,tB);tA.visible=tB.visible=false;const tS=dyazi({boy:.5,renk:"#e0452a",gen:8});sc.add(tS);const t1S=dyazi({boy:.4,renk:"#1580bd",gen:6});sc.add(t1S);
  // KURAL + HESAP (x=90): 1 L şişe +1 °C, Wh sütunu
  const XH=90;zemin(XH,9,3);const se=siseM();se.position.set(XH-2.6,0,0);sc.add(se);const seY=yazi("1 L · +1 °C",{boy:.3,renk:"#16213a"});seY.position.set(XH-2.6,1.95,0);sc.add(seY);const seS=yazi("≈ 1,16 WH",{boy:.36,renk:"#de8400"});seS.position.set(XH-2.6,2.3,0);sc.add(seS);
  const CH=2.6;const col=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.6),std("#de8400",0,.5));sc.add(col);const colE=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(.9,CH,.6)),new THREE.LineBasicMaterial({color:L("#16213a")}));colE.position.set(XH+.6,CH/2,0);sc.add(colE);
  const cS=dyazi({boy:.45,renk:"#de8400",gen:10});sc.add(cS);const fY=yazi("95 L × 25 °C",{boy:.3,renk:"#16213a"});fY.position.set(XH-.9,1.4,0);sc.add(fY);
  // TELEFON (x=120): 145 telefon ızgarası
  const XP=120;const NP=145;const tg=new THREE.InstancedMesh(new THREE.BoxGeometry(.15,.28,.03),std("#1d2129",.6,.4),NP),te=new THREE.InstancedMesh(new THREE.PlaneGeometry(.12,.24),bas("#19c46c"),NP);tg.frustumCulled=te.frustumCulled=false;
  for(let i=0;i<NP;i++){const x=i%29,y=Math.floor(i/29);ob.position.set(XP-2.8+x*.2,.35+y*.38,0);ob.updateMatrix();tg.setMatrixAt(i,ob.matrix);if(i<NP){ob.position.z=.025;ob.updateMatrix();te.setMatrixAt(i,ob.matrix);ob.position.z=0}}sc.add(tg,te);
  const pS=dyazi({boy:.55,renk:"#13a35a",gen:12});pS.position.set(XP,2.55,0);sc.add(pS);
  // DOLAP (x=150): buzdolabı + 7 günlük takvim (5,5 gün)
  const XD=150;zemin(XD,8,3);const bd=dolapM();bd.scale.setScalar(1.3);bd.position.set(XD-1.6,0,0);sc.add(bd);const gn=[],gd=[];for(let i=0;i<7;i++){const a=new THREE.Mesh(new THREE.BoxGeometry(.42,.42,.05),std("#e3e6ec",0,.6));a.position.set(XD-.2+(i%4)*.52,1.9-Math.floor(i/4)*.55,0);sc.add(a);gn.push(a);
    const f=new THREE.Mesh(new THREE.BoxGeometry(.42,.42,.06),std("#1580bd",0,.5));f.position.copy(a.position);f.position.z=.01;sc.add(f);gd.push(f)}
  const dS=dyazi({boy:.5,renk:"#1580bd",gen:10});dS.position.set(XD+.6,2.45,0);sc.add(dS);
  // TASARRUF (x=180): 9,5 vs 7,6 L/dk → 2,8 vs 2,2 kWh
  const XS=180;zemin(XS,8,3);const b1=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.6),std("#e0452a",0,.5)),b2=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.6),std("#13a35a",0,.5));sc.add(b1,b2);
  const b1Y=dyazi({boy:.36,renk:"#e0452a",gen:9}),b2Y=dyazi({boy:.36,renk:"#13a35a",gen:9});sc.add(b1Y,b2Y);const bA=yazi("STANDART",{boy:.28,renk:"#16213a"}),bB=yazi("TASARRUFLU",{boy:.28,renk:"#16213a"});bA.position.set(XS-1,-.35,.3);bB.position.set(XS+1,-.35,.3);sc.add(bA,bB);
  const yY=yazi("−%20",{boy:.6,renk:"#13a35a"});yY.position.set(XS+1,2.75,0);sc.add(yY);
  const P={ana:{t:V3(.25,2.3,0),d:12,w:PI/2,p:.08,ky:.1},lit:{t:V3(XL,1.25,0),d:12.5,w:PI/2-.15,p:.14,ky:.1},isi:{t:V3(XT,1.5,0),d:9.5,w:PI/2-.1,p:.08,ky:.1},kur:{t:V3(XH-2.6,1.2,0),d:7,w:PI/2-.1,p:.1,ky:.04},
    hes:{t:V3(XH-1,1.3,0),d:11.5,w:PI/2-.1,p:.08,ky:.1},tel:{t:V3(XP,1.3,0),d:13,w:PI/2,p:.05,ky:.1},dol:{t:V3(XD-.2,1.4,0),d:9.5,w:PI/2-.1,p:.08,ky:.1},tas:{t:V3(XS,1.2,0),d:9.5,w:PI/2-.1,p:.08,ky:.16}};
  const MP={soru:"ana",debi:"ana",litre:"lit",isi:"isi",kural:"kur",hesap:"hes",telefon:"tel",dolap:"dol",tasarruf:"tas",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // su + buhar
    const db=mod==="debi";const dip=db?.02+kova.h*sm(.08,.9,u)*.96:.05;for(let i=0;i<NS;i++){const a=i*2.4,r=.45*Math.sqrt((i+.5)/NS),qq=(t*1.8+i*.618)%1;ob.position.set(SX+Math.cos(a)*r*(1+qq*.4),lerp(SY-.15,dip,qq),-.2+Math.sin(a)*r*(1+qq*.4));ob.updateMatrix();sSu.setMatrixAt(i,ob.matrix)}sSu.instanceMatrix.needsUpdate=true;
    buh.forEach((l,i)=>{const h=(t*.35+i/5)%1;l.position.set(SX-.6+i*.3,2.6+h*1.6,.1);l.material.opacity=(1-h)*.8});
    kova.visible=kd.visible=kdY.visible=kS.visible=db;if(db){const k=sm(.08,.9,u);kova.dol(k);kd.ibre(k*2*PI);kS.set(f1(9.5*k)+" L")}
    q.visible=mod==="soru";q.material.opacity=sm(.3,.5,u);sS.visible=mod==="son";sS.set("≈ 145 TELEFON");
    // litre
    const lk=mod==="litre"?sm(.08,.85,u)*5:5;dm.forEach((d,i)=>d.dol(cl(lk-i)));lS.set(f0(19*lk)+" L");
    // ısı
    const ik=mod==="isi"?eio(sm(.15,.75,u)):1;const yt=t2.ayar(15,lerp(15,40,ik));t1.ayar(15,15);tS.set("+"+f0(25*ik)+" °C");tS.position.set(XT+1.0,yt*.7+.6,0);tS.visible=mod!=="isi"||u>.15;t1S.set("15 °C");t1S.position.set(XT-1.3,1.6,0);
    // kural + hesap
    seS.visible=mod!=="kural"||u>.35;fY.visible=colE.visible=cS.visible=mod!=="kural";const hk=mod==="hesap"?eio(sm(.25,.85,u)):mod==="kural"?0:1;const hh=CH*hk*.95;col.scale.y=Math.max(.001,hh);col.position.set(XH+.6,hh/2,0);col.visible=hk>.003;cS.set(f0(2760*hk)+" WH");cS.position.set(XH+.6,hh+.4,0);
    // telefon
    const pk=mod==="telefon"?Math.round(NP*sm(.15,.85,u)):NP;te.count=pk;pS.set(f0(pk)+" TELEFON");
    // dolap
    const gk=mod==="dolap"?5.5*sm(.15,.85,u):5.5;gd.forEach((f,i)=>{const s=cl(gk-i);f.visible=s>.01;f.scale.set(Math.max(.01,s),1,1);f.position.x=gn[i].position.x-.21*(1-s)});dS.set("≈ "+f1(gk)+" GÜN");
    // tasarruf
    const tk=mod==="tasarruf"?eio(sm(.15,.7,u)):1;const h1=2.2*tk,h2=2.2*.8*tk;b1.scale.y=Math.max(.001,h1);b1.position.set(XS-1,h1/2,0);b2.scale.y=Math.max(.001,h2);b2.position.set(XS+1,h2/2,0);
    b1Y.set(f1(9.5*tk)+" L/DK");b1Y.position.set(XS-1,h1+.35,0);b2Y.set(f1(7.6*tk)+" L/DK");b2Y.position.set(XS+1,h2+.35,0);yY.visible=tk>.9;
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>15?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= ROVER: Mars gezgini Perseverance bir ampul kadar elektrikle nasıl çalışır ================= */
function roverM(){const g=new THREE.Group();const be=std("#eef1f6",.2,.45),ko=std("#3a4152",.4,.5),al=std("#b8bec8",.6,.35);
  const gv=new THREE.Mesh(new THREE.BoxGeometry(2.2,.55,1.5),be);gv.position.y=1.05;g.add(gv);
  const ust=new THREE.Mesh(new THREE.BoxGeometry(2.0,.08,1.4),std("#c9a86a",.5,.4));ust.position.y=1.36;g.add(ust);
  const tek=[];[-.95,0,.95].forEach(x=>[-1,1].forEach(s=>{const p=new THREE.Group();p.position.set(x,.3,s*.98);const w=new THREE.Mesh(new THREE.CylinderGeometry(.3,.3,.26,20),ko);w.rotation.x=PI/2;p.add(w);
    const ci=new THREE.Mesh(new THREE.BoxGeometry(.5,.07,.28),al);p.add(ci);g.add(p);tek.push(p)}));
  [-1,1].forEach(s=>{const k=new THREE.Mesh(new THREE.BoxGeometry(2.0,.07,.07),al);k.position.set(0,.66,s*.85);g.add(k);[-.95,0,.95].forEach(x=>{const d=new THREE.Mesh(new THREE.BoxGeometry(.06,.36,.06),al);d.position.set(x,.48,s*.85);g.add(d)})});
  const mst=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,1.15,12),al);mst.position.set(.8,1.95,.45);g.add(mst);
  const bas_=new THREE.Mesh(new THREE.BoxGeometry(.28,.24,.42),be);bas_.position.set(.85,2.6,.45);g.add(bas_);[-1,1].forEach(s=>{const e=new THREE.Mesh(new THREE.CylinderGeometry(.055,.055,.05,12),bas("#1b2233"));e.rotation.z=PI/2;e.position.set(1.0,2.6,.45+s*.1);g.add(e)});
  const kol=(a,b)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(.05,.05,1,10),al);segAyar(m,a,b);g.add(m)};kol(V3(1.1,1.05,-.3),V3(1.65,1.0,-.3));kol(V3(1.65,1.0,-.3),V3(1.8,.55,-.3));
  const tr=new THREE.Mesh(new THREE.BoxGeometry(.22,.22,.22),ko);tr.position.set(1.8,.5,-.3);g.add(tr);
  const an=new THREE.Mesh(new THREE.CylinderGeometry(.26,.26,.04,24),be);an.position.set(-.4,1.55,-.35);an.rotation.z=.3;g.add(an);
  const mm=new THREE.Group();mm.position.set(-1.35,1.35,0);mm.rotation.z=.9;const mc=new THREE.Mesh(new THREE.CylinderGeometry(.26,.26,.95,20),std("#2b2f38",.5,.45));mm.add(mc);
  for(let i=0;i<8;i++){const a=i/8*2*PI;const f=new THREE.Mesh(new THREE.BoxGeometry(.03,.9,.2),std("#3a4152",.5,.45));f.position.set(Math.cos(a)*.34,0,Math.sin(a)*.34);f.rotation.y=-a+PI/2;mm.add(f)}g.add(mm);
  g.tek=tek;g.mm=mm;return g}
S.rover=()=>{const sc=new THREE.Scene();const c=cam(46);uzay(sc);isik(sc,"#ffffff",2.2,"#6FE3FF",1.2);
  const f0=v=>Math.round(v).toLocaleString("tr-TR");const f1=v=>v.toFixed(1).replace(".",",");const ob=new THREE.Object3D();
  const zemin=(x,r=7)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(r,r,.1,48),std("#c0683a",0,.95));m.position.set(x,-.05,0);m.userData.kabuk=1;sc.add(m);
    for(let i=0;i<10;i++){const rr=.12+rnd()*.3;const k=new THREE.Mesh(new THREE.DodecahedronGeometry(rr,0),std("#a8522c",0,.9));k.position.set(x+(rnd()-.5)*10,rr*.4,-1.8-rnd()*3);k.rotation.set(rnd()*3,rnd()*3,0);sc.add(k)}return m};
  // ANA (x=0): Mars zemininde gezgin + yanda ampul
  zemin(0);const rv=roverM();sc.add(rv);const ak=akkorM();ak.scale.setScalar(1.3);ak.position.set(3.0,1.3,.4);sc.add(ak);
  const aD=new THREE.Mesh(new THREE.CylinderGeometry(.06,.06,1.3,10),std("#9aa3b5",.6,.4));aD.position.set(3.0,.65,.4);sc.add(aD);
  const wS=dyazi({boy:.5,renk:"#de8400",gen:8});wS.position.set(3.0,3.1,.4);sc.add(wS);const q=yazi("? W",{boy:.6,renk:"#e0452a"});q.position.set(0,3.35,0);sc.add(q);
  const mmY=yazi("NÜKLEER PİL",{boy:.24,renk:"#16213a"});mmY.position.set(-1.5,2.5,0);sc.add(mmY);
  const pY=yazi("4,8 KG PLÜTONYUM",{boy:.26,renk:"#e0452a"});pY.position.set(-2.2,2.75,0);sc.add(pY);const hS=dyazi({boy:.42,renk:"#e0452a",gen:12});hS.position.set(-2.6,2.2,0);sc.add(hS);
  const hal=[];for(let i=0;i<4;i++){const h=new THREE.Mesh(new THREE.TorusGeometry(1,.02,6,48),bas("#e0452a",{transparent:true,opacity:.8}));h.position.copy(rv.mm.position);h.rotation.x=PI/2;sc.add(h);hal.push(h)}
  const sS=dyazi({boy:.42,renk:"#13a35a",gen:16});sS.position.set(0,3.35,0);sc.add(sS);
  // VERİM (x=30): 100 küp, 6 sarı / 94 kırmızı
  const XV=30;const mG=std("#c9ccd3",0,.6),mY=std("#f0b400",0,.5),mR=std("#e0452a",0,.5);const kp=[];for(let i=0;i<100;i++){const k=new THREE.Mesh(new THREE.BoxGeometry(.2,.2,.2),mG);k.position.set(XV-1.08+(i%10)*.24,.3+Math.floor(i/10)*.24,0);sc.add(k);kp.push(k)}
  const vA=yazi("%6 ELEKTRİK",{boy:.3,renk:"#de8400"}),vB=yazi("%94 ISI → GEZGİNİ ISITIR",{boy:.26,renk:"#e0452a"});vA.position.set(XV,3.05,0);vB.position.set(XV,2.75,0);sc.add(vA,vB);
  // GÜN (x=60): 24 saat kadranı + Wh sütunu
  const XG=60;const kd=kadranM("#de8400");kd.scale.setScalar(.9);kd.position.set(XG-1.3,1.6,0);sc.add(kd);const kdY=yazi("24 SA",{boy:.32,renk:"#de8400"});kdY.position.set(XG-1.3,.45,0);sc.add(kdY);
  const CH=2.4;const col=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.6),std("#f0b400",0,.5));sc.add(col);const colE=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(.9,CH,.6)),new THREE.LineBasicMaterial({color:L("#16213a")}));colE.position.set(XG+1.2,CH/2,0);sc.add(colE);
  const cS=dyazi({boy:.42,renk:"#de8400",gen:10});sc.add(cS);
  // TELEFON (x=90): 139 telefon
  const XP=90,NP=139;const tg=new THREE.InstancedMesh(new THREE.BoxGeometry(.15,.28,.03),std("#1d2129",.6,.4),NP),te=new THREE.InstancedMesh(new THREE.PlaneGeometry(.12,.24),bas("#19c46c"),NP);tg.frustumCulled=te.frustumCulled=false;
  for(let i=0;i<NP;i++){const x=i%20,y=Math.floor(i/20);ob.position.set(XP-1.9+x*.2,.35+y*.38,0);ob.updateMatrix();tg.setMatrixAt(i,ob.matrix);ob.position.z=.025;ob.updateMatrix();te.setMatrixAt(i,ob.matrix);ob.position.z=0}sc.add(tg,te);
  const pS=dyazi({boy:.5,renk:"#13a35a",gen:12});pS.position.set(XP,3.15,0);sc.add(pS);
  // PİL (x=120): 110 W vs 900 W, fark 2 pilden
  const XB=120;const SK=1.9/900;const b1=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.6),std("#f0b400",0,.5)),b2=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.6),std("#e0452a",0,.5));sc.add(b1,b2);
  const b1Y=dyazi({boy:.34,renk:"#de8400",gen:7}),b2Y=dyazi({boy:.34,renk:"#e0452a",gen:7});sc.add(b1Y,b2Y);const bA=yazi("NÜKLEER PİL",{boy:.24,renk:"#16213a"}),bB=yazi("DENEY ANI",{boy:.24,renk:"#16213a"});bA.position.set(XB-1.9,-.3,.3);bB.position.set(XB-.6,-.3,.3);sc.add(bA,bB);
  const pil=[];for(let i=0;i<2;i++){const g=new THREE.Group();const k=new THREE.Mesh(new THREE.BoxGeometry(.7,1.1,.5),std("#1580bd",.2,.45));k.position.y=.55;g.add(k);const u=new THREE.Mesh(new THREE.BoxGeometry(.25,.12,.2),std("#b8bec8",.6,.3));u.position.y=1.16;g.add(u);
    const lv=new THREE.Mesh(new THREE.BoxGeometry(.5,.8,.02),bas("#19c46c"));lv.position.set(0,.55,.26);g.add(lv);g.lv=lv;g.position.set(XB+1.0+i*.9,0,0);sc.add(g);pil.push(g)}
  const pY2=yazi("2 PİL · 43 AH",{boy:.26,renk:"#1580bd"});pY2.position.set(XB+1.45,1.6,0);sc.add(pY2);const okB=okM("#1580bd",.05);okB.rotation.z=PI;sc.add(okB);
  // HIZ (x=150): futbol sahası + gezgin (1 birim = 10 m)
  const XH=150;const sa=new THREE.Mesh(new THREE.BoxGeometry(10.5,.06,6.8),std("#3f9a55",0,.8));sa.position.set(XH,0,0);sc.add(sa);
  const cz=ps=>{const l=cizgi(ps,"#ffffff",1);l.position.y=.04;sc.add(l)};cz([V3(XH-5.25,0,-3.4),V3(XH+5.25,0,-3.4),V3(XH+5.25,0,3.4),V3(XH-5.25,0,3.4),V3(XH-5.25,0,-3.4)]);cz([V3(XH,0,-3.4),V3(XH,0,3.4)]);
  cz(Array.from({length:41},(_,i)=>{const a=i/40*2*PI;return V3(XH+Math.cos(a)*.915,0,Math.sin(a)*.915)}));
  const rv2=roverM();rv2.scale.setScalar(.14);sc.add(rv2);const rh=new THREE.Mesh(new THREE.TorusGeometry(.42,.03,6,40),bas("#e0452a"));rh.rotation.x=PI/2;sc.add(rh);
  const izH=cizgi([V3(XH-5.25,.08,0),V3(XH+5.25,.08,0)],"#de8400",1);sc.add(izH);const hY=yazi("105 M",{boy:.4,renk:"#16213a"});hY.position.set(XH,.2,3.9);sc.add(hY);
  const kd2=kadranM("#e0452a");kd2.scale.setScalar(.75);kd2.position.set(XH,2.3,-3.6);sc.add(kd2);const dS=dyazi({boy:.5,renk:"#e0452a",gen:8});dS.position.set(XH+1.6,2.3,-3.6);sc.add(dS);
  // ÖMÜR (x=180): 14 yıllık şerit
  const XO=180;const yk=[],yd=[];for(let i=0;i<14;i++){const a=new THREE.Mesh(new THREE.BoxGeometry(.5,.5,.05),std("#e3e6ec",0,.6));a.position.set(XO-1.8+(i%7)*.6,2.0-Math.floor(i/7)*.65,0);sc.add(a);yk.push(a);
    const f=new THREE.Mesh(new THREE.BoxGeometry(.5,.5,.06),std("#de8400",0,.5));f.position.copy(a.position);f.position.z=.01;sc.add(f);yd.push(f)}
  const oS=dyazi({boy:.55,renk:"#de8400",gen:9});oS.position.set(XO,2.75,0);sc.add(oS);const ak2=akkorM();ak2.position.set(XO,0,0);ak2.scale.setScalar(1.1);sc.add(ak2);
  const P={ana:{t:V3(1.0,1.6,0),d:13.5,w:PI/2-.3,p:.12,ky:.1},isi:{t:V3(-.8,1.7,0),d:11,w:PI/2-.5,p:.12,ky:.18},ver:{t:V3(XV,1.6,0),d:10.5,w:PI/2,p:.06,ky:.15},gun:{t:V3(XG,1.4,0),d:10,w:PI/2,p:.06,ky:.12},
    tel:{t:V3(XP,1.6,0),d:11.5,w:PI/2,p:.05,ky:.14},pil:{t:V3(XB-.3,1.4,0),d:10.5,w:PI/2-.1,p:.08,ky:.16},hiz:{t:V3(XH,.6,0),d:15.5,w:PI/2,p:.45,ky:.16},omu:{t:V3(XO,1.8,0),d:9,w:PI/2,p:.06,ky:.1}};
  const MP={soru:"ana",guc:"ana",isi:"isi",verim:"ver",gun:"gun",telefon:"tel",pil:"pil",hiz:"hiz",omur:"omu",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // ana: gezgin yerinde hafif ilerler, tekerler döner
    const dx=(mod==="soru"||mod==="son")?Math.sin(t*.25)*.3:0;rv.position.x=dx;rv.tek.forEach(w=>w.rotation.z=-dx/.3);
    const yan=["guc","son"].includes(mod)?sm(.05,.3,mod==="son"?1:u):0;ak.cam.opacity=.2+.6*yan;wS.visible=yan>.05;wS.set(f0(110*(mod==="guc"?sm(.1,.5,u):1))+" W");q.visible=mod==="soru";q.material.opacity=sm(.3,.5,u);
    const hk=mod==="isi";pY.visible=false;hS.visible=hk;mmY.visible=mod==="guc";hS.set("≈ "+f0(2000*sm(.3,.8,u))+" W ISI");hal.forEach((h,i)=>{const f=(t*.5+i/4)%1;h.visible=hk;h.scale.setScalar(.4+f*1.4);h.material.opacity=(1-f)*.8});
    sS.visible=false;
    // verim
    const vk=mod==="verim"?sm(.15,.75,u):1;kp.forEach((k,i)=>{const j=(i*37)%100;k.material=j<6?(vk>j/6*.3?mY:mG):(vk>.3+(j-6)/94*.7?mR:mG)});vA.visible=vB.visible=false;
    // gün
    const gk=mod==="gun"?sm(.15,.85,u):1;kd.ibre(gk*2*PI);const hh=CH*.95*gk;col.scale.y=Math.max(.001,hh);col.position.set(XG+1.2,hh/2,0);col.visible=gk>.003;cS.set(f0(2640*gk)+" WH");cS.position.set(XG+1.2,hh+.4,0);
    // telefon
    const pk=mod==="telefon"?Math.round(NP*sm(.15,.85,u)):NP;te.count=pk;pS.visible=false;
    // pil
    const bk=mod==="pil"?eio(sm(.1,.6,u)):1;const h1=110*SK,h2=Math.max(h1,900*SK*bk);b1.scale.y=h1;b1.position.set(XB-1.9,h1/2,0);b2.scale.y=h2;b2.position.set(XB-.6,h2/2,0);
    b1Y.set("110 W");b1Y.position.set(XB-1.9,h1+.3,0);b2Y.set(f0(110+790*bk)+" W");b2Y.position.set(XB-.6,h2+.3,0);okB.position.set(XB+.65,1.5,0);okB.boy(.0+.35*bk);okB.visible=bk>.5;
    pil.forEach((g,i)=>{const lv=mod==="pil"?1-.35*sm(.5,.9,u)*((t*2+i)%1>.5?1:.9):1;g.lv.scale.y=lv;g.lv.position.y=.15+.4*lv});
    // hız
    const zk=mod==="hiz"?sm(.1,.9,u):1;const rx=XH-5.25+10.5*zk;rv2.position.set(rx,.03,0);rv2.tek.forEach(w=>w.rotation.z=-zk*40);rh.position.set(rx,.06,0);izH.ilerle(zk);kd2.visible=false;dS.set(f0(41*zk)+" DK");dS.position.set(rx,.5,-1.3);
    // ömür
    const ok_=mod==="omur"?14*sm(.15,.85,u):14;yd.forEach((f,i)=>{const s=cl(ok_-i);f.visible=s>.01;f.scale.set(Math.max(.01,s),1,1);f.position.x=yk[i].position.x-.25*(1-s)});oS.set(f0(Math.floor(ok_+.001))+" YIL");ak2.cam.opacity=.8;ak2.visible=false;
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>15?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

/* ================= BEYİN: beynin kaç vatla çalışır ================= */
function beyinM(){const g=new THREE.Group();const m=std("#f0a3a8",0,.65);const W=[];
  [-1,1].forEach(s=>{const geo=new THREE.SphereGeometry(1,48,32);const P=geo.attributes.position;for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);const n=1+.04*Math.sin(x*9+y*5)*Math.sin(z*8-y*6)+.025*Math.sin(y*14+z*11);P.setXYZ(i,x*n,y*n,z*n)}
    geo.computeVertexNormals();const h=new THREE.Mesh(geo,m);h.scale.set(.62,.78,1.15);h.position.x=s*.64;g.add(h);
    for(let j=0;j<8;j++){const b0=-1.35+j*.385;const ps=[];for(let i=0;i<=40;i++){const lx=-.15+i/40*1.05;const b=b0+.13*Math.sin(lx*13+j*1.7);const d=V3(lx,Math.cos(b),Math.sin(b)).normalize();ps.push(V3(s*.64+s*d.x*.62*1.04,d.y*.78*1.04,d.z*1.15*1.04))}
      const l=cizgi(ps,"#b8505c",1);g.add(l);W.push(ps)}});
  const bc=new THREE.Mesh(new THREE.SphereGeometry(.45,32,20),std("#e58a92",0,.7));bc.scale.set(1.5,.65,1);bc.position.set(0,-.55,-.8);g.add(bc);
  const sp=new THREE.Mesh(new THREE.CylinderGeometry(.17,.12,.7,16),std("#e58a92",0,.7));sp.position.set(0,-.9,-.35);sp.rotation.x=.35;g.add(sp);g.W=W;return g}
S.beyin=()=>{const sc=new THREE.Scene();const c=cam(46);studyo(sc);isik(sc,"#ffffff",2.3,"#6FE3FF",1.4);
  const f0=v=>Math.round(v).toLocaleString("tr-TR");const f1=v=>v.toFixed(1).replace(".",",");const ob=new THREE.Object3D();
  const zemin=(x,w=9,d=4)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,.1,d),std("#d5d9e0",0,.7));m.position.set(x,-.05,0);sc.add(m);return m};
  // ANA (x=0): büyük beyin + sinyal noktaları + 2 LED
  const BY=2.0;const bn=beyinM();bn.position.set(0,BY,0);sc.add(bn);const NS=40;const sn=[];for(let i=0;i<NS;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(.05,8,6),bas("#f0b400"));bn.add(m);sn.push(m)}
  const q=yazi("? W",{boy:.7,renk:"#e0452a"});q.position.set(1.9,3.5,0);sc.add(q);const wS=dyazi({boy:.6,renk:"#de8400",gen:7});wS.position.set(0,3.55,0);sc.add(wS);
  const ld=[];for(let i=0;i<2;i++){const l=ledM();l.scale.setScalar(.6);l.position.set(-1.45+i*2.9,.15,1.9);sc.add(l);ld.push(l)}const lY=yazi("≈ 2 LED AMPUL",{boy:.26,renk:"#16213a"});lY.position.set(0,.2,1.2);sc.add(lY);
  const sS=dyazi({boy:.42,renk:"#13a35a",gen:14});sS.position.set(0,3.55,0);sc.add(sS);
  // VÜCUT (x=30): kişi + kütle %2 / enerji %20 sütunları
  const XK=30;zemin(XK);const ks=kisiM({giy:"#1580bd",pan:"#3a4152"});ks.scale.setScalar(1.5);ks.position.set(XK-2.2,0,0);sc.add(ks);const kb=beyinM();kb.scale.setScalar(.2);kb.position.set(XK-2.2,2.58,0);sc.add(kb);
  const SKY=2.6/20;const k1=new THREE.Mesh(new THREE.BoxGeometry(.8,1,.5),std("#f0a3a8",0,.5)),k2=new THREE.Mesh(new THREE.BoxGeometry(.8,1,.5),std("#de8400",0,.5));sc.add(k1,k2);
  const k1Y=dyazi({boy:.36,renk:"#c0606a",gen:5}),k2Y=dyazi({boy:.36,renk:"#de8400",gen:5});sc.add(k1Y,k2Y);const kA=yazi("KÜTLE",{boy:.26,renk:"#16213a"}),kB=yazi("ENERJİ",{boy:.26,renk:"#16213a"});kA.position.set(XK-.2,-.3,.4);kB.position.set(XK+1.3,-.3,.4);sc.add(kA,kB);
  const kasY=yazi("GRAM BAŞINA 10 × KAS",{boy:.26,renk:"#e0452a"});kasY.position.set(XK+.6,3.0,0);sc.add(kasY);
  // KIYAS (x=60): vücut ≈ 100 W = 5 küp, 1'i beyin
  const XV=60;zemin(XV);const ks2=kisiM({giy:"#1580bd",pan:"#3a4152"});ks2.scale.setScalar(1.3);ks2.position.set(XV-2.4,0,0);sc.add(ks2);const kup=[];for(let i=0;i<5;i++){const k=new THREE.Mesh(new THREE.BoxGeometry(.6,.6,.6),std(i===0?"#f0a3a8":"#de8400",0,.5));sc.add(k);kup.push(k)}
  const vY=dyazi({boy:.42,renk:"#de8400",gen:10});vY.position.set(XV+.6,2.4,0);sc.add(vY);const vB=yazi("BEYİN",{boy:.26,renk:"#c0606a"});vB.position.set(XV-.6,-.3,.4);sc.add(vB);
  // GÜN (x=90): 24 saat kadranı + Wh sütunu
  const XG=90;const kd=kadranM("#de8400");kd.scale.setScalar(.9);kd.position.set(XG-1.3,1.6,0);sc.add(kd);const kdY=yazi("24 SA",{boy:.32,renk:"#de8400"});kdY.position.set(XG-1.3,.45,0);sc.add(kdY);
  const CH=2.8;const col=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.6),std("#de8400",0,.5));sc.add(col);const colE=new THREE.LineSegments(new THREE.EdgesGeometry(new THREE.BoxGeometry(.9,CH,.6)),new THREE.LineBasicMaterial({color:L("#16213a")}));colE.position.set(XG+1.2,CH/2,0);sc.add(colE);
  const cS=dyazi({boy:.42,renk:"#de8400",gen:10});sc.add(cS);
  // TELEFON (x=120): 25 telefon
  const XP=120,NP=25;const tel=[];for(let i=0;i<NP;i++){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(.26,.48,.05),std("#1d2129",.6,.4));g.add(b);const e=new THREE.Mesh(new THREE.PlaneGeometry(.21,.4),bas("#19c46c"));e.position.z=.035;g.add(e);g.e=e;g.position.set(XP-1.3+(i%5)*.65,.4+Math.floor(i/5)*.58,0);sc.add(g);tel.push(g)}
  const pS=dyazi({boy:.5,renk:"#13a35a",gen:12});pS.position.set(XP,3.3,0);sc.add(pS);
  // YIL (x=150): 175 kWh vs buzdolabı 181 kWh
  const XY=150;zemin(XY);const SKK=2.0/181;const y1=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.6),std("#f0a3a8",0,.5)),y2=new THREE.Mesh(new THREE.BoxGeometry(.9,1,.6),std("#1580bd",0,.5));sc.add(y1,y2);
  const y1Y=dyazi({boy:.34,renk:"#c0606a",gen:9}),y2Y=dyazi({boy:.34,renk:"#1580bd",gen:9});sc.add(y1Y,y2Y);const yb=beyinM();yb.scale.setScalar(.28);yb.position.set(XY-1.0,-.0,1.0);sc.add(yb);
  const bd=dolapM();bd.scale.setScalar(.75);bd.position.set(XY+2.2,0,.3);sc.add(bd);const yA=yazi("BEYİN · 1 YIL",{boy:.24,renk:"#16213a"}),yB=yazi("BUZDOLABI · 1 YIL",{boy:.24,renk:"#16213a"});sc.add(yA,yB);
  // SÜPER (x=180): süper bilgisayar salonu vs minik beyin
  const XS=180;zemin(XS,10,6);const rk=[];const rkM=std("#2b2f38",.4,.5);for(let i=0;i<24;i++){const g=new THREE.Group();const b=new THREE.Mesh(new THREE.BoxGeometry(.5,2.0,.8),rkM);b.position.y=1.0;g.add(b);const le=[];for(let j=0;j<6;j++){const l=new THREE.Mesh(new THREE.BoxGeometry(.06,.06,.02),bas("#19c46c"));l.position.set(-.12+(j%2)*.24,.4+j*.28,.41);g.add(l);le.push(l)}g.le=le;
    g.position.set(XS-1.2+(i%8)*.56,0,-2.2+Math.floor(i/8)*1.3);sc.add(g);rk.push(g)}
  const sb=beyinM();sb.scale.setScalar(.35);sb.position.set(XS-2.7,.6,1.8);sc.add(sb);const sbY=yazi("20 W",{boy:.34,renk:"#c0606a"});sbY.position.set(XS-2.7,1.35,1.8);sc.add(sbY);
  const smY=dyazi({boy:.5,renk:"#e0452a",gen:8});smY.position.set(XS+1.2,2.55,-1);sc.add(smY);const kat=dyazi({boy:.42,renk:"#16213a",gen:14});kat.position.set(XS+.2,3.7,-1);sc.add(kat);
  const P={ana:{t:V3(0,1.7,0),d:10,w:PI/2-.3,p:.1,ky:.1},vuc:{t:V3(XK-.5,1.5,0),d:11,w:PI/2-.08,p:.06,ky:.12},kiy:{t:V3(XV-.6,1.3,0),d:10,w:PI/2,p:.06,ky:.1},gun:{t:V3(XG,1.6,0),d:9,w:PI/2,p:.06,ky:.1},
    tel:{t:V3(XP,1.7,0),d:10,w:PI/2,p:.05,ky:.1},yil:{t:V3(XY+.6,1.5,0),d:10.5,w:PI/2-.06,p:.08,ky:.1},sup:{t:V3(XS-.9,1.1,0),d:12.5,w:PI/2-.35,p:.2,ky:.1}};
  const MP={soru:"ana",guc:"ana",kutle:"vuc",pay:"vuc",kiyas:"kiy",gun:"gun",telefon:"tel",yil:"yil",super:"sup",son:"ana"};
  const tq=cam(46);const poz=(m,u)=>{const A=P[MP[m]||"ana"];orb(tq,A.t,A.d,A.w+(u||0)*.05,A.p);kaydir(tq,A.d*A.ky);return{p:tq.position.clone(),q:tq.quaternion.clone()}};
  return{sc,c,bl:[.8,.5,.78],kur(o){const t=o.t,mod=o.p.mod||"soru",u=o.pu;
    // ana
    bn.rotation.y=-.5+Math.sin(t*.3)*.35;sn.forEach((m,i)=>{const W=bn.W[i%bn.W.length];const f=(t*.35+i*.173)%1;const j=Math.floor(f*(W.length-1));m.position.copy(W[j]);m.scale.setScalar(.6+.6*Math.sin(f*PI))});
    const yan=mod==="guc"?sm(.35,.6,u):mod==="son"?1:0;ld.forEach(l=>{l.visible=yan>.01||mod==="guc";l.cam.color=L(yan>.5?"#fff4c8":"#d9dde5")});lY.visible=false;
    q.visible=mod==="soru";q.material.opacity=sm(.3,.5,u);wS.visible=false;wS.set("≈ "+f0(20*sm(.05,.35,u))+" W");sS.visible=false;
    // vücut
    const kk=mod==="kutle"?eio(sm(.1,.6,u)):mod==="pay"?1:0,pk=mod==="pay"?eio(sm(.1,.55,u)):0;const h1=Math.max(.001,2*SKY*kk),h2=Math.max(.001,20*SKY*pk);
    k1.scale.y=h1;k1.position.set(XK-.2,h1/2,0);k2.scale.y=h2;k2.position.set(XK+1.3,h2/2,0);k2.visible=pk>.003;k1Y.set("%"+f0(2*kk));k1Y.position.set(XK-.2,h1+.3,0);k2Y.set("%"+f0(20*pk));k2Y.position.set(XK+1.3,h2+.3,0);k2Y.visible=pk>.01;
    kasY.visible=false;kasY.material.opacity=sm(.6,.8,u);kb.rotation.y=t*.4;
    // kıyas
    const vk=mod==="kiyas"?sm(.1,.8,u)*5:5;kup.forEach((k,i)=>{const s=cl(vk-i);k.visible=s>.01;k.scale.setScalar(Math.max(.01,s));k.position.set(XV-.6+i*.75,.3,0)});vY.set("≈ "+f0(20*vk)+" W VÜCUT");vB.visible=vk>.5;
    // gün
    const gk=mod==="gun"?sm(.15,.85,u):1;kd.ibre(gk*2*PI);const hh=CH*.95*gk;col.scale.y=Math.max(.001,hh);col.position.set(XG+1.2,hh/2,0);col.visible=gk>.003;cS.set(f0(480*gk)+" WH");cS.position.set(XG+1.2,hh+.4,0);
    // telefon
    const tk=mod==="telefon"?Math.round(NP*sm(.15,.85,u)):NP;tel.forEach((g,i)=>{g.e.visible=i<tk});pS.visible=false;
    // yıl
    const yk=mod==="yil"?eio(sm(.1,.7,u)):1;const a1=Math.max(.001,175*SKK*yk),a2=Math.max(.001,181*SKK*yk);y1.scale.y=a1;y1.position.set(XY-1.0,a1/2+.0,0);y2.scale.y=a2;y2.position.set(XY+1.0,a2/2,0);
    y1Y.set(f0(175*yk)+" KWH");y1Y.position.set(XY-1.0,a1+.3,0);y2Y.set(f0(181*yk)+" KWH");y2Y.position.set(XY+1.0,a2+.3,0);yb.position.set(XY-1.0,a1+.45,.2);yA.position.set(XY-1.0,a1+1.0,0);yB.position.set(XY+1.0,a2+.7,0);yb.rotation.y=t*.4;
    // süper
    const sk=mod==="super"?sm(.1,.75,u):1;rk.forEach((g,i)=>{const s=cl(sk*24-i);g.visible=s>.01;g.scale.set(1,Math.max(.01,s),1);g.le.forEach((l,j)=>l.visible=((t*3+i*.7+j*.37)%1)>.4)});
    smY.set(f0(20*sk)+" MW");kat.set("× "+f0(Math.round(1000000*sk/1000)*1000));kat.visible=false;
    const onm=o.pi>0?(o.pp[o.pi-1].mod||"soru"):mod;const A=poz(onm,1),B=poz(mod,u);const k=A.p.distanceTo(B.p)>15?1:eio(sm(0,.35,u));
    c.position.lerpVectors(A.p,B.p,k);c.quaternion.slerpQuaternions(A.q,B.q,k)}}};

})();
