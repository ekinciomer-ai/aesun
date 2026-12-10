/* ============================================================================
 * BUILDERS B — Episodes 12..21 (10 Bespoke 3D Cutaway Mechanisms with Real-World Context)
 *  12 thermos            | 13 toaster        | 14 dishwasher       | 15 vacuum_cleaner | 16 induction_cooktop
 *  17 faucet_cartridge   | 18 quartz_watch   | 19 touchscreen      | 20 wireless_charging | 21 noise_canceling
 * ============================================================================ */
(function () {
  const B = window.STH_BUILDERS;

  function stdCallouts(st, badges, anchors) {
    const S = st.S, fw = st.fadeWindow;
    const wins = [
      [S.explode_parts.start + 0.25, S.core_mech_1.start + 0.15],
      [S.explode_parts.start + 0.90, S.core_mech_1.start + 0.15],
      [S.explode_parts.start + 1.55, S.core_mech_1.start + 0.15],
      [S.core_mech_1.start + 0.6, S.core_mech_2.end - 0.1],
      [S.contrast_fail.start + 0.4, S.contrast_fail.end + 0.1],
      [S.aha_action.start + 0.5, S.twist_fact.end]
    ];
    const styles = ["", "gold", "cyan", "cyan", "red", "green"];
    const cols = ["rgba(255,255,255,0.88)", "#F5C518", "#38BDF8", "#38BDF8", "#EF4444", "#22C55E"];
    return anchors.slice(0, Math.min(badges.length, 6)).map((a, i) => ({
      id: `b_${i}`, text: badges[i], worldPos: a.pos.clone(),
      dx: a.dx, dy: a.dy, style: a.style || styles[i],
      lineColor: a.col || cols[i], dotColor: a.col || cols[i],
      alpha: fw(wins[i][0], wins[i][1])
    }));
  }

  // 12. THERMOS (Termos — Double Steel Walls + Vacuum Space + Mirror Inner Coat + Bouncing Heat Arrows!)
  B.thermos = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["ÇİFT ÇELİK DUVAR", "VAKUM BOŞLUĞU", "AYNALI İÇ KAPLAMA", "YALITIMLI KAPAK", "ISI KAÇAĞI YOK", "UZAY BOŞLUĞU"];
    const table = new THREE.Mesh(new THREE.BoxGeometry(14, 0.45, 8), M.wood(0x6e4b34));
    table.position.set(0, -2.95, 0); table.receiveShadow = true; root.add(table);

    const outerBack = new THREE.Mesh(new THREE.CylinderGeometry(1.55, 1.55, 5.2, 48, 1, false, Math.PI, Math.PI), M.steel());
    outerBack.position.y = 0.0; root.add(outerBack);
    const outerFrontMat = M.shell(0x334155);
    const outerFront = new THREE.Mesh(new THREE.CylinderGeometry(1.55, 1.55, 5.2, 48, 1, false, 0, Math.PI), outerFrontMat);
    outerFront.position.y = 0.0; root.add(outerFront);

    // Inner Mirror-Coated Chamber + Hot Tea Liquid
    const innerBack = new THREE.Mesh(new THREE.CylinderGeometry(1.12, 1.12, 4.45, 44, 1, false, Math.PI, Math.PI), M.chrome());
    innerBack.position.y = 0.0; root.add(innerBack);
    const tea = new THREE.Mesh(new THREE.CylinderGeometry(1.04, 1.04, 3.6, 36), M.water(0xd97706, 0.85));
    tea.position.y = -0.35; root.add(tea);

    // Insulated Screw Cap
    const cap = new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.15, 0.95, 36), M.matteDark(0x111827));
    cap.position.y = 2.85; root.add(cap);

    // Glowing Vacuum Gap Ring + Bouncing Infrared Heat Arrows
    const vacRing = new THREE.Mesh(new THREE.TorusGeometry(1.33, 0.05, 12, 44), M.glow(0x38bdf8, 0));
    vacRing.rotation.x = Math.PI / 2; vacRing.position.y = 0.6; root.add(vacRing);
    const heatArrows = [];
    for (let i = 0; i < 4; i++) {
      const a = G.makeArrow(0.85, 0xf97316);
      a.position.set(i % 2 === 0 ? 0.15 : -0.15, -0.8 + i * 0.75, 0.25);
      if (i % 2 === 1) a.rotation.y = Math.PI;
      root.add(a); heatArrows.push(a);
    }

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, contextSolid } = st;
        outerFrontMat.opacity = U.clamp(1.0 - cutP * 0.92);
        outerFront.position.z = cutP * 1.5;
        cap.position.y = 2.85 + explodeP * 1.35;
        innerBack.position.x = -explodeP * 0.75;
        tea.position.x = -explodeP * 0.75;
        vacRing.material.opacity = U.clamp(mech1P + mech2P) * 0.85;
        vacRing.material.color.setHex(failP > 0.25 ? 0xef4444 : 0x38bdf8);

        heatArrows.forEach((a, i) => {
          const bounce = Math.abs(Math.sin(t * 4.5 + i));
          a.position.x = (i % 2 === 0 ? 1 : -1) * U.lerp(0.25, failP > 0.25 ? 1.85 : 0.95, bounce);
          a.userData.mat.opacity = cutP * 0.88;
        });

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(1.55, 1.2, 0), dx: 100, dy: -100 },
            { pos: new THREE.Vector3(1.33, 0.5, 0.2), dx: 115, dy: -20 },
            { pos: new THREE.Vector3(-1.0 - explodeP * 0.6, 0.8, 0), dx: -115, dy: -85 },
            { pos: new THREE.Vector3(0, 2.9 + explodeP * 1.1, 0), dx: 100, dy: -90 },
            { pos: new THREE.Vector3(1.4, -0.5, 0.3), dx: 110, dy: 75 },
            { pos: new THREE.Vector3(0, 0.6, 0.5), dx: -115, dy: -90 }
          ])
        };
      }
    };
  };

  // 13. TOASTER (Ekmek Kızartma — Chrome Body + Red Nichrome Wires + Electromagnet Latch + Pop-Up Spring!)
  B.toaster = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["NİKROM TELLER", "ELEKTROMIKNATIS", "YAYLI KIZAK", "BİMETAL ŞERİT", "KIZARMA AYARI", "OTOMATİK FIRLATMA"];
    const counter = new THREE.Mesh(new THREE.BoxGeometry(15, 0.45, 8), M.ceramic(0xd6dce5));
    counter.position.set(0, -2.95, 0); counter.receiveShadow = true; root.add(counter);

    const shellMat = M.chrome(); shellMat.transparent = true;
    const body = new THREE.Mesh(new THREE.BoxGeometry(5.6, 3.6, 3.2), shellMat);
    body.position.set(0, -0.9, 0); root.add(body);

    // Toast Slice + Moving Carriage + Return Spring
    const breadMat = new THREE.MeshStandardMaterial({ color: 0xf4d59c, roughness: 0.82 });
    const bread = new THREE.Mesh(new THREE.BoxGeometry(3.1, 2.6, 0.45), breadMat);
    bread.position.set(0, 0.1, 0); root.add(bread);

    const spring = new THREE.Mesh(G.makeHelix(0.28, 2.2, 8, 0.04), M.steel());
    spring.position.set(-2.25, -1.2, 0.3); root.add(spring);

    // Glowing Red Nichrome Heating Coils
    const wireMat = new THREE.MeshStandardMaterial({ color: 0x64748b, emissive: 0x000000, emissiveIntensity: 0, metalness: 0.8 });
    const wires = [];
    for (let i = 0; i < 4; i++) {
      const w = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 3.3, 12), wireMat);
      w.rotation.z = Math.PI / 2; w.position.set(0, -1.8 + i * 0.65, 0.55);
      root.add(w); wires.push(w);
    }

    // Electromagnet Coil + Bimetal Strip (right bottom)
    const emag = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.95, 28), M.copper());
    emag.position.set(2.15, -2.1, 0.2); root.add(emag);
    const bimetal = new THREE.Mesh(new THREE.BoxGeometry(0.14, 1.45, 0.35), M.gold());
    bimetal.position.set(1.35, -1.65, 0.4); root.add(bimetal);

    return {
      update(st) {
        const { cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        shellMat.opacity = U.lerp(0.12, 0.98, contextSolid);
        emag.position.x = 2.15 + explodeP * 0.95;
        spring.position.x = -2.25 - explodeP * 0.85;

        // Bread lowers -> toasts golden brown while coils glow red -> POPS UP on ahaP/failP!
        const down = U.smoothstep(0.05, 0.35, mech1P) * (1 - U.smoothstep(0.15, 0.55, ahaP)) * (1 - failP * 0.85);
        bread.position.y = U.lerp(0.95, -0.75, down) + explodeP * 0.95;
        spring.scale.y = U.lerp(1.0, 0.42, down);

        const heat = U.clamp((mech1P + mech2P) * (1 - failP) * (1 - ahaP));
        wireMat.emissive.setHex(0xf97316); wireMat.emissiveIntensity = heat * 1.45;
        breadMat.color.setRGB(U.lerp(0.96, 0.68, U.clamp(mech2P + ahaP)), U.lerp(0.84, 0.42, U.clamp(mech2P + ahaP)), U.lerp(0.61, 0.18, U.clamp(mech2P + ahaP)));
        bimetal.rotation.z = U.lerp(0, 0.42, mech2P);

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(0, -0.4, 0.55), dx: -115, dy: -120 },
            { pos: new THREE.Vector3(2.15 + explodeP * 0.8, -2.0, 0.2), dx: 75, dy: 90 },
            { pos: new THREE.Vector3(-2.25 - explodeP * 0.7, -1.2, 0.3), dx: -75, dy: 90 },
            { pos: new THREE.Vector3(1.35, -1.3, 0.4), dx: 115, dy: -80 },
            { pos: new THREE.Vector3(2.1, -1.2, 0.5), dx: 95, dy: -90 },
            { pos: new THREE.Vector3(0, bread.position.y + 1.0, 0), dx: 0, dy: -110 }
          ])
        };
      }
    };
  };

  // 14. DISHWASHER (Bulaşık Makinesi — Kitchen Unit + Plate Rack + Angled Reaction Jet Spray Arm!)
  B.dishwasher = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["ISITICI REZİSTANS", "BASINÇ POMPASI", "AÇILI JET DELİKLERİ", "ETKİ-TEPKİ DÖNÜŞÜ", "FİLTRE HAVUZU", "SU TASARRUFU"];
    const cabMat = M.shell(0x334155);
    const cab = new THREE.Mesh(new THREE.BoxGeometry(5.6, 6.0, 4.6), cabMat);
    cab.position.set(0, 0.0, -0.2); root.add(cab);

    // Stacked White Ceramic Plates on Upper Rack
    const rackGrp = new THREE.Group();
    rackGrp.position.set(0, 1.05, 0);
    for (let i = -3; i <= 3; i++) {
      const p = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, 0.14, 32), M.ceramic(0xf8fafc));
      p.rotation.z = Math.PI / 2; p.position.x = i * 0.56;
      rackGrp.add(p);
    }
    root.add(rackGrp);

    // Motorless Reaction-Jet Rotating Spray Arm!
    const armGrp = new THREE.Group();
    armGrp.position.set(0, -0.95, 0);
    const bar = new THREE.Mesh(new THREE.BoxGeometry(4.4, 0.26, 0.42), M.chrome());
    armGrp.add(bar);
    // Water jet streams shooting upward & angled!
    const jets = [];
    for (let x of [-1.8, -0.9, 0.9, 1.8]) {
      const j = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.12, 2.2, 12), M.glow(0x38bdf8, 0.78));
      j.position.set(x, 1.15, x > 0 ? 0.25 : -0.25);
      j.rotation.x = x > 0 ? 0.28 : -0.28;
      armGrp.add(j); jets.push(j);
    }
    root.add(armGrp);

    // Sump Pump + Heating Element Ring at bottom
    const pump = new THREE.Mesh(new THREE.CylinderGeometry(0.65, 0.65, 0.9, 28), M.darkSteel());
    pump.position.set(0, -2.35, 0); root.add(pump);
    const heater = new THREE.Mesh(new THREE.TorusGeometry(1.85, 0.085, 12, 40), M.copper());
    heater.rotation.x = Math.PI / 2; heater.position.y = -1.85; root.add(heater);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        cabMat.opacity = U.lerp(0.10, 0.96, contextSolid);
        rackGrp.position.y = 1.05 + explodeP * 1.35;
        pump.position.y = -2.35 - explodeP * 0.65;

        const spinning = failP < 0.25 && (mech2P > 0.05 || ahaP > 0.05 || mech1P > 0.2);
        if (spinning) armGrp.rotation.y = t * 5.2;
        else if (failP > 0.25) armGrp.rotation.y = 0.5 + Math.sin(t * 40) * 0.05;

        jets.forEach((j, i) => {
          j.material.opacity = (mech1P + mech2P + ahaP > 0.1) ? (0.55 + 0.35 * Math.sin(t * 18 + i)) : 0.12;
          j.material.color.setHex(failP > 0.25 ? 0xef4444 : 0x38bdf8);
        });

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(1.8, -1.85, 0), dx: 85, dy: 85 },
            { pos: new THREE.Vector3(0, -2.35 - explodeP * 0.5, 0), dx: -110, dy: 90 },
            { pos: new THREE.Vector3(1.6, -0.8, 0.2), dx: 110, dy: -85 },
            { pos: new THREE.Vector3(0, -0.5, 0), dx: -115, dy: -115 },
            { pos: new THREE.Vector3(0, -1.9, 0.5), dx: 110, dy: 90 },
            { pos: new THREE.Vector3(0, 1.3, 0), dx: 0, dy: -120 }
          ])
        };
      }
    };
  };

  // 15. VACUUM CLEANER (Elektrikli Süpürge — Cyclone Cone + Swirling Dust + Impeller Fan + HEPA Filter!)
  B.vacuum_cleaner = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["EMİŞ FANI", "ALÇAK BASINÇ", "SİKLON HUNİSİ", "MERKEZKAÇ KUVVETİ", "TOZ HAZNESİ", "HEPA FİLTRE"];
    const floor = new THREE.Mesh(new THREE.BoxGeometry(15, 0.4, 8), M.wood(0x826043));
    floor.position.set(0, -2.95, 0); root.add(floor);

    // Clear Cyclone Bin + Inner Tapered Shroud Cone
    const binMat = M.glass(0x93c5fd, 0.28);
    const bin = new THREE.Mesh(new THREE.CylinderGeometry(1.55, 1.45, 3.8, 40), binMat);
    bin.position.set(0, 0.0, 0); root.add(bin);
    const cone = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.28, 2.8, 32), M.paint(0x7c3aed));
    cone.position.set(0, 0.2, 0); root.add(cone);

    // Top Impeller Motor Fan + HEPA Pleated Filter Disk
    const fanGrp = new THREE.Group();
    fanGrp.position.set(0, 2.45, 0);
    for (let i = 0; i < 6; i++) {
      const blade = new THREE.Mesh(new THREE.BoxGeometry(1.4, 0.14, 0.34), M.chrome());
      blade.rotation.y = (i / 6) * Math.PI; fanGrp.add(blade);
    }
    root.add(fanGrp);
    const hepa = new THREE.Mesh(new THREE.CylinderGeometry(1.35, 1.35, 0.42, 32), M.ceramic(0xf8fafc));
    hepa.position.set(0, 3.25, 0); root.add(hepa);

    // 18 Swirling Dust Particles spiraling outward to bin bottom!
    const dusts = [];
    for (let i = 0; i < 18; i++) {
      const d = new THREE.Mesh(new THREE.SphereGeometry(0.11, 10, 10), M.gold());
      root.add(d); dusts.push(d);
    }

    return {
      update(st) {
        const { t, explodeP, failP, contextSolid } = st;
        fanGrp.position.y = 2.45 + explodeP * 1.1;
        hepa.position.y = 3.25 + explodeP * 1.65;
        cone.position.x = -explodeP * 1.4;
        fanGrp.rotation.y = t * (failP > 0.25 ? 2.0 : 18.0);
        hepa.material.color.setHex(failP > 0.25 ? 0xef4444 : 0xf8fafc);

        dusts.forEach((d, i) => {
          const p = (t * 0.75 + i / 18) % 1.0;
          const ang = p * Math.PI * 8 + i;
          const rad = U.lerp(0.95, 1.38, p);
          d.position.set(Math.cos(ang) * rad, U.lerp(1.4, -1.65, p), Math.sin(ang) * rad);
        });

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(0.8, 2.45 + explodeP * 1.0, 0), dx: 110, dy: -85 },
            { pos: new THREE.Vector3(-1.5, 0.8, 0), dx: -100, dy: -95 },
            { pos: new THREE.Vector3(0, 0.3, 0.4), dx: -115, dy: -45 },
            { pos: new THREE.Vector3(1.3, -0.3, 0.4), dx: 110, dy: -20 },
            { pos: new THREE.Vector3(0, -1.5, 0.8), dx: 110, dy: 90 },
            { pos: new THREE.Vector3(0, 3.25 + explodeP * 1.5, 0), dx: -110, dy: -85 }
          ])
        };
      }
    };
  };

  // 16. INDUCTION COOKTOP (İndüksiyon Ocak — Glass Top + Flat Copper Spiral + Magnetic Loops + Glowing Steel Pan!)
  B.induction_cooktop = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["SERAMİK CAM", "BAKIR BOBİN", "MANYETİK ALAN", "GİRDAP AKIMI", "ÇELİK TENCERE", "SOĞUK YÜZEY"];
    const glassMat = M.matteDark(0x0f172a);
    const cooktop = new THREE.Mesh(new THREE.BoxGeometry(6.8, 0.28, 5.2), glassMat);
    cooktop.position.set(0, -0.45, 0); root.add(cooktop);

    // Flat Spiral Copper Coil underneath ceramic glass!
    const coilGrp = new THREE.Group();
    coilGrp.position.set(0, -1.15, 0);
    for (let r = 0.55; r <= 2.05; r += 0.30) {
      const ring = new THREE.Mesh(new THREE.TorusGeometry(r, 0.095, 12, 44), M.copper());
      ring.rotation.x = Math.PI / 2; coilGrp.add(ring);
    }
    root.add(coilGrp);

    // Stainless Steel Saucepan + Boiling Water + Glowing Ferromagnetic Base!
    const panGrp = new THREE.Group();
    panGrp.position.set(0, 0.85, 0);
    const panMat = new THREE.MeshStandardMaterial({ color: 0xcbd5e1, metalness: 0.9, roughness: 0.22, emissive: 0x000000, emissiveIntensity: 0 });
    const panBody = new THREE.Mesh(new THREE.CylinderGeometry(1.75, 1.65, 1.95, 44, 1, true), panMat);
    panBody.material.side = THREE.DoubleSide;
    const panBase = new THREE.Mesh(new THREE.CylinderGeometry(1.65, 1.65, 0.22, 44), panMat);
    panBase.position.y = -0.95;
    const handle = new THREE.Mesh(new THREE.CylinderGeometry(0.12, 0.14, 2.4, 16), M.rubber(0x181c24));
    handle.rotation.z = Math.PI / 2; handle.position.set(2.75, 0.45, 0);
    const water = new THREE.Mesh(new THREE.CylinderGeometry(1.62, 1.62, 1.25, 36), M.water(0x38bdf8, 0.65));
    water.position.y = -0.25;
    panGrp.add(panBody, panBase, handle, water);
    root.add(panGrp);

    // Pulsing Magnetic Field Flux Loops passing right through cool glass into pan bottom!
    const loops = [];
    for (let i = 0; i < 4; i++) {
      const lp = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.035, 10, 32), M.glow(0x38bdf8, 0));
      lp.rotation.y = (i / 4) * Math.PI;
      lp.position.set(0, -0.35, 0);
      root.add(lp); loops.push(lp);
    }

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        glassMat.opacity = U.lerp(0.28, 0.98, contextSolid);
        panGrp.position.y = 0.85 + explodeP * 1.45;
        coilGrp.position.y = -1.15 - explodeP * 0.95;

        const active = U.clamp(mech1P + mech2P + ahaP) * (1 - failP);
        loops.forEach((lp, i) => {
          lp.material.opacity = U.clamp(mech1P + mech2P + ahaP) * (0.55 + 0.4 * Math.sin(t * 14 + i));
          lp.material.color.setHex(failP > 0.25 ? 0xef4444 : 0x38bdf8);
          lp.scale.setScalar(0.92 + 0.15 * Math.sin(t * 10 + i));
        });
        panMat.emissive.setHex(0xea580c);
        panMat.emissiveIntensity = active * 0.68;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-2.4, -0.45, 0.4), dx: -65, dy: 90 },
            { pos: new THREE.Vector3(1.5, -1.15 - explodeP * 0.8, 0), dx: 95, dy: 95 },
            { pos: new THREE.Vector3(0.9, -0.35, 0), dx: 115, dy: -85 },
            { pos: new THREE.Vector3(0, -0.1 + explodeP * 1.2, 0.4), dx: -115, dy: -90 },
            { pos: new THREE.Vector3(0, 1.2 + explodeP * 1.2, 0), dx: 115, dy: -95 },
            { pos: new THREE.Vector3(-2.1, -0.35, 0.6), dx: -75, dy: 85 }
          ])
        };
      }
    };
  };

  // 17. FAUCET CARTRIDGE (Batarya Musluk — Chrome Sink Mixer + Twin Sliding White Ceramic Discs + Hot/Cold Mixing!)
  B.faucet_cartridge = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["KROM KOL", "ÜST SERAMİK DİSK", "ALT SABİT DİSK", "SICAK SU GİRİŞİ", "SOĞUK SU GİRİŞİ", "KARIŞIM ODASI"];
    const sink = new THREE.Mesh(new THREE.BoxGeometry(14, 0.5, 8), M.ceramic(0xe2e8f0));
    sink.position.set(0, -2.95, 0); root.add(sink);

    const bodyMat = M.chrome(); bodyMat.transparent = true;
    const body = new THREE.Mesh(new THREE.CylinderGeometry(1.25, 1.35, 4.2, 40), bodyMat);
    body.position.set(0, -0.6, 0); root.add(body);
    const spout = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.55, 0.68), bodyMat);
    spout.position.set(1.85, 0.35, 0); root.add(spout);

    // Chrome Lever pivoting on top
    const leverPivot = new THREE.Group();
    leverPivot.position.set(0, 1.75, 0);
    const lever = new THREE.Mesh(new THREE.BoxGeometry(2.4, 0.32, 0.58), M.chrome());
    lever.position.set(0.85, 0.25, 0); leverPivot.add(lever);
    root.add(leverPivot);

    // Twin Precision White Ceramic Discs (Lower fixed + Upper sliding/rotating!)
    const lowerDisc = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.95, 0.28, 36), M.ceramic(0xffffff));
    lowerDisc.position.set(0, -0.55, 0); root.add(lowerDisc);
    const upperDisc = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.95, 0.28, 36), M.ceramic(0xe2e8f0));
    upperDisc.position.set(0, -0.22, 0); root.add(upperDisc);

    // Hot (Red) & Cold (Blue) Inlet Pipes + Mixed Output Stream
    const hotPipe = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.24, 2.2, 20), M.paint(0xef4444));
    hotPipe.position.set(-0.48, -1.9, 0); root.add(hotPipe);
    const coldPipe = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.24, 2.2, 20), M.paint(0x3b82f6));
    coldPipe.position.set(0.48, -1.9, 0); root.add(coldPipe);
    const outWater = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.16, 2.7, 20), M.glow(0x38bdf8, 0.8));
    outWater.position.set(2.95, -1.15, 0); root.add(outWater);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        bodyMat.opacity = U.lerp(0.14, 0.98, contextSolid);
        upperDisc.position.y = -0.22 + explodeP * 0.95;
        lowerDisc.position.y = -0.55 - explodeP * 0.45;

        const open = U.clamp(mech2P + ahaP);
        leverPivot.rotation.z = open * 0.38;
        leverPivot.rotation.y = Math.sin(t * 2.2) * ahaP * 0.75;
        upperDisc.position.x = -open * 0.36;
        upperDisc.rotation.y = leverPivot.rotation.y;

        outWater.scale.x = outWater.scale.z = 0.2 + open * 0.95 + failP * 0.25;
        const mixHot = (Math.sin(t * 2.2) * 0.5 + 0.5) * ahaP;
        outWater.material.color.setRGB(U.lerp(0.22, 0.94, mixHot), U.lerp(0.74, 0.38, mixHot), U.lerp(0.97, 0.25, mixHot));

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(1.1, 2.0, 0), dx: 95, dy: -85 },
            { pos: new THREE.Vector3(0.6, -0.1 + explodeP * 0.8, 0), dx: 120, dy: -65 },
            { pos: new THREE.Vector3(-0.6, -0.6 - explodeP * 0.4, 0), dx: -115, dy: -55 },
            { pos: new THREE.Vector3(-0.48, -1.8, 0), dx: -110, dy: 80 },
            { pos: new THREE.Vector3(0.48, -1.8, 0), dx: 110, dy: 80 },
            { pos: new THREE.Vector3(2.95, -0.8, 0), dx: 65, dy: -90 }
          ])
        };
      }
    };
  };

  // 18. QUARTZ WATCH (Kuvars Saat — Wristwatch Case + 32,768Hz Tuning-Fork Crystal + Divider Chip + Stepping Gear!)
  B.quartz_watch = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["DÜĞME PİL", "KUVARS KRİSTALİ", "32.768 HZ TİTREŞİM", "MİKROÇİP BÖLÜCÜ", "ADIM MOTORU", "SANİYE DİŞLİSİ"];
    const caseRing = new THREE.Mesh(new THREE.TorusGeometry(2.65, 0.28, 20, 56), M.chrome());
    caseRing.position.set(0, 0.5, 0); root.add(caseRing);
    const dialMat = M.matteDark(0x0f172a);
    const dial = new THREE.Mesh(new THREE.CylinderGeometry(2.55, 2.55, 0.14, 48), dialMat);
    dial.rotation.x = Math.PI / 2; dial.position.set(0, 0.5, 0.32); root.add(dial);

    // Second Hand sweeping 1 tick per second!
    const secPivot = new THREE.Group();
    secPivot.position.set(0, 0.5, 0.45);
    const secHand = new THREE.Mesh(new THREE.BoxGeometry(0.08, 2.05, 0.05), M.paint(0xef4444));
    secHand.position.y = 0.85; secPivot.add(secHand);
    root.add(secPivot);

    // Internal Movement: Button Battery, Glowing Tuning-Fork Quartz Crystal, Divider Microchip, Stepping Gear!
    const battery = new THREE.Mesh(new THREE.CylinderGeometry(0.68, 0.68, 0.24, 32), M.chrome());
    battery.rotation.x = Math.PI / 2; battery.position.set(-1.15, 1.1, -0.2); root.add(battery);

    const crystalGrp = new THREE.Group();
    crystalGrp.position.set(1.15, 1.15, -0.1);
    const forkBase = new THREE.Mesh(new THREE.BoxGeometry(0.32, 0.45, 0.14), M.glow(0x38bdf8, 0.92));
    const tineL = new THREE.Mesh(new THREE.BoxGeometry(0.10, 0.85, 0.12), M.glow(0x38bdf8, 0.95));
    tineL.position.set(-0.12, 0.58, 0);
    const tineR = new THREE.Mesh(new THREE.BoxGeometry(0.10, 0.85, 0.12), M.glow(0x38bdf8, 0.95));
    tineR.position.set(0.12, 0.58, 0);
    crystalGrp.add(forkBase, tineL, tineR);
    root.add(crystalGrp);

    const chip = new THREE.Mesh(new THREE.BoxGeometry(0.95, 0.72, 0.20), M.matteDark(0x111827));
    chip.position.set(0.0, 0.1, -0.2); root.add(chip);
    const gear = new THREE.Mesh(G.makeGear(0.75, 12, 0.18, 0.16), M.gold());
    gear.position.set(0.0, -0.95, -0.15); root.add(gear);

    return {
      update(st) {
        const { t, cutP, explodeP, failP, contextSolid } = st;
        dialMat.opacity = U.lerp(0.12, 0.98, contextSolid);
        dial.position.z = 0.32 + cutP * 1.1;
        crystalGrp.position.z = -0.1 + explodeP * 1.25;
        battery.position.x = -1.15 - explodeP * 0.85;
        gear.position.y = -0.95 - explodeP * 0.65;

        // High-frequency quartz tuning-fork vibration!
        const vib = Math.sin(t * 55) * 0.055;
        tineL.position.x = -0.12 - vib;
        tineR.position.x = 0.12 + vib;
        forkBase.material.color.setHex(failP > 0.25 ? 0xef4444 : 0x38bdf8);

        // Crisp 1 Hz stepped ticking!
        const tick = Math.floor(t) + U.easeOutCubic(U.clamp((t % 1.0) * 5.0));
        secPivot.rotation.z = -tick * (Math.PI / 30);
        gear.rotation.z = tick * (Math.PI / 6);

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-1.15 - explodeP * 0.7, 1.2, 0), dx: -85, dy: -110 },
            { pos: new THREE.Vector3(1.15, 1.5, explodeP * 1.0), dx: 95, dy: -115 },
            { pos: new THREE.Vector3(1.15, 1.5, 0.2), dx: 95, dy: -90 },
            { pos: new THREE.Vector3(0, 0.1, 0), dx: -120, dy: 25 },
            { pos: new THREE.Vector3(0, -0.95, 0), dx: 115, dy: 85 },
            { pos: new THREE.Vector3(0, 1.5, 0.5), dx: -100, dy: -110 }
          ])
        };
      }
    };
  };

  // 19. TOUCHSCREEN (Dokunmatik Ekran — Smartphone + Transparent ITO Diamond Grid + Electric Field + Finger vs Plastic Pen!)
  B.touchscreen = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["KORUYUCU CAM", "ŞEFFAF ELEKTROT AĞI", "ELEKTRİK ALANI", "İNSAN PARMAĞI", "KOORDİNAT ÇİPİ", "YALITKAN PLASTİK"];
    const phoneBody = new THREE.Mesh(new THREE.BoxGeometry(3.8, 0.35, 6.4), M.matteDark(0x181c26));
    phoneBody.position.set(0, -1.25, 0); root.add(phoneBody);
    const oled = new THREE.Mesh(new THREE.BoxGeometry(3.5, 0.14, 6.0), M.paint(0x1d4ed8));
    oled.position.set(0, -0.95, 0); root.add(oled);

    // Criss-Cross Transparent ITO Electrode Grid Layer
    const gridGrp = new THREE.Group();
    gridGrp.position.set(0, -0.25, 0);
    for (let i = -2; i <= 2; i++) {
      const lx = new THREE.Mesh(new THREE.BoxGeometry(3.3, 0.04, 0.07), M.glow(0x38bdf8, 0.82));
      lx.position.z = i * 1.05; gridGrp.add(lx);
      const lz = new THREE.Mesh(new THREE.BoxGeometry(0.07, 0.04, 5.4), M.glow(0xf5c518, 0.82));
      lz.position.x = i * 0.65; gridGrp.add(lz);
    }
    root.add(gridGrp);

    // Top Protective Glass Layer
    const glass = new THREE.Mesh(new THREE.BoxGeometry(3.6, 0.16, 6.1), M.glass(0xe0f2fe, 0.32));
    glass.position.set(0, 0.45, 0); root.add(glass);

    // Glowing Active Capacitance Touch Node Ring
    const nodeRing = new THREE.Mesh(new THREE.TorusGeometry(0.45, 0.05, 12, 32), M.glow(0x22c55e, 0));
    nodeRing.rotation.x = Math.PI / 2; nodeRing.position.set(0.0, 0.55, 0.0); root.add(nodeRing);

    // Stylized Finger (warm peach) & Plastic Stylus (grey) for contrast!
    const finger = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.42, 2.4, 24), M.ceramic(0xf1c29b));
    finger.rotation.z = 0.25; finger.position.set(-0.4, 2.5, 0); root.add(finger);
    const plasticPen = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.06, 2.6, 20), M.matteDark(0x64748b));
    plasticPen.position.set(1.2, 3.4, 0); plasticPen.visible = false; root.add(plasticPen);

    return {
      update(st) {
        const { t, explodeP, mech2P, failP, ahaP } = st;
        glass.position.y = 0.45 + explodeP * 1.15;
        gridGrp.position.y = -0.25 + explodeP * 0.45;
        oled.position.y = -0.95 - explodeP * 0.45;

        const touching = U.clamp(mech2P + ahaP) * (1 - failP);
        finger.visible = failP < 0.2;
        finger.position.y = U.lerp(2.75, 1.55, touching);
        plasticPen.visible = failP >= 0.2;
        plasticPen.position.set(0.0, U.lerp(2.8, 1.65, failP), 0);

        nodeRing.material.opacity = touching * (0.75 + 0.25 * Math.sin(t * 14));
        nodeRing.scale.setScalar(0.85 + 0.35 * Math.sin(t * 8));

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(1.5, 0.5 + explodeP * 1.0, 0), dx: 85, dy: -105 },
            { pos: new THREE.Vector3(-1.3, -0.2 + explodeP * 0.4, 0), dx: -85, dy: -85 },
            { pos: new THREE.Vector3(0, 0.6, 0), dx: 115, dy: -95 },
            { pos: new THREE.Vector3(-0.3, 2.0, 0), dx: -115, dy: -85 },
            { pos: new THREE.Vector3(0, 1.6, 0), dx: 115, dy: -85 },
            { pos: new THREE.Vector3(0, -1.2, 1.5), dx: 110, dy: 90 }
          ])
        };
      }
    };
  };

  // 20. WIRELESS CHARGING (Kablosuz Şarj — Charging Pad + TX Copper Coil + Golden Flux + RX Coil + Battery Bar!)
  B.wireless_charging = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["VERİCİ BOBİN", "MANYETİK DALGA", "ALICI BOBİN", "DOĞRULTUCU ÇİP", "PİL HÜCRESİ", "HİZALAMA KAYBI"];
    const padMat = M.matteDark(0x1e293b);
    const pad = new THREE.Mesh(new THREE.CylinderGeometry(2.55, 2.75, 0.55, 48), padMat);
    pad.position.set(0, -1.55, 0); root.add(pad);

    const txGrp = new THREE.Group(); txGrp.position.set(0, -1.22, 0);
    const rxGrp = new THREE.Group(); rxGrp.position.set(0, 0.35, 0);
    for (let r = 0.5; r <= 1.55; r += 0.28) {
      const t1 = new THREE.Mesh(new THREE.TorusGeometry(r, 0.065, 10, 40), M.copper());
      t1.rotation.x = Math.PI / 2; txGrp.add(t1);
      const t2 = new THREE.Mesh(new THREE.TorusGeometry(r, 0.055, 10, 40), M.gold());
      t2.rotation.x = Math.PI / 2; rxGrp.add(t2);
    }
    root.add(txGrp, rxGrp);

    // Smartphone + Glowing Green Filling Battery Bar on Top!
    const phoneGrp = new THREE.Group();
    phoneGrp.position.set(0, 0.72, 0);
    const phoneMat = M.shell(0x334155);
    const phone = new THREE.Mesh(new THREE.BoxGeometry(3.4, 0.36, 5.6), phoneMat);
    const battFill = new THREE.Mesh(new THREE.BoxGeometry(1.15, 0.14, 2.2), M.glow(0x22c55e, 0.92));
    battFill.position.set(0, 0.22, 0);
    phoneGrp.add(phone, battFill);
    root.add(phoneGrp);

    // Oscillating Magnetic Flux Torus Waves bridging air gap
    const flux = [];
    for (let i = 0; i < 4; i++) {
      const fl = new THREE.Mesh(new THREE.TorusGeometry(1.15, 0.035, 10, 36), M.glow(0xf5c518, 0));
      fl.rotation.x = Math.PI / 2; root.add(fl); flux.push(fl);
    }

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        padMat.opacity = U.lerp(0.22, 0.98, contextSolid);
        phoneMat.opacity = U.lerp(0.18, 0.98, contextSolid);
        phoneGrp.position.y = 0.72 + explodeP * 1.45;
        rxGrp.position.y = 0.35 + explodeP * 0.85;
        txGrp.position.y = -1.22 - explodeP * 0.55;

        // Misalignment demonstration during failP!
        phoneGrp.position.x = failP * 1.65;
        rxGrp.position.x = failP * 1.65;

        const charging = U.clamp(mech1P + mech2P + ahaP) * (1 - failP * 0.85);
        flux.forEach((fl, i) => {
          const p = (t * 1.2 + i * 0.25) % 1.0;
          fl.position.y = U.lerp(-1.15, 0.45, p);
          fl.material.opacity = U.clamp(mech1P + mech2P + ahaP) * (1 - Math.abs(p - 0.5) * 1.8) * 0.9;
          fl.material.color.setHex(failP > 0.25 ? 0xef4444 : 0xf5c518);
        });
        battFill.scale.z = 0.25 + 0.75 * U.clamp(0.3 + charging * 0.7);
        battFill.material.color.setHex(failP > 0.25 ? 0xef4444 : 0x22c55e);

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(1.4, -1.2 - explodeP * 0.4, 0), dx: 95, dy: 90 },
            { pos: new THREE.Vector3(1.1, -0.4, 0), dx: 115, dy: -35 },
            { pos: new THREE.Vector3(-1.3, 0.4 + explodeP * 0.7, 0), dx: -95, dy: -85 },
            { pos: new THREE.Vector3(0, 1.0 + explodeP * 1.3, 0), dx: 115, dy: -105 },
            { pos: new THREE.Vector3(1.6, 0.7, 0), dx: 75, dy: -115 },
            { pos: new THREE.Vector3(0, 1.1, 0), dx: -115, dy: -100 }
          ])
        };
      }
    };
  };

  // 21. NOISE CANCELING HEADPHONES (Gürültü Engelleme — Earcup + Incoming Red Sine + Inverted Cyan Anti-Wave -> Flat Silence!)
  B.noise_canceling = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["DIŞ MİKROFON", "GÜRÜLTÜ DALGASI", "DSP İŞLEMCİ", "TERS ANTİ-DALGA", "İÇ HOPARLÖR", "SIFIR SESSİZLİK"];

    // Over-ear Headphone Cup Cutaway
    const cupMat = M.matteDark(0x1e293b);
    const cup = new THREE.Mesh(new THREE.CylinderGeometry(2.15, 2.35, 1.65, 44), cupMat);
    cup.rotation.z = Math.PI / 2; cup.position.set(0, 0.5, -0.4); root.add(cup);
    const cushion = new THREE.Mesh(new THREE.TorusGeometry(2.05, 0.42, 18, 44), M.rubber(0x11151d));
    cushion.rotation.y = Math.PI / 2; cushion.position.set(0.85, 0.5, -0.4); root.add(cushion);

    // Outer Mic (left) + DSP Chip (center) + Inner Speaker (right)
    const mic = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.35, 24), M.gold());
    mic.rotation.z = Math.PI / 2; mic.position.set(-1.15, 0.5, 0.2); root.add(mic);
    const dsp = new THREE.Mesh(new THREE.BoxGeometry(0.55, 0.95, 0.95), M.paint(0x10b981));
    dsp.position.set(-0.15, 0.5, 0.2); root.add(dsp);
    const spk = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.55, 0.55, 32), M.copper());
    spk.rotation.z = Math.PI / 2; spk.position.set(0.65, 0.5, 0.2); root.add(spk);

    // 3D Live Wave Visualizers: Red Noise (top), Cyan Anti-Wave (middle), Flat Green Result (bottom)!
    const nPts = 24;
    const redDots = [], cyanDots = [], resDots = [];
    for (let i = 0; i < nPts; i++) {
      const x = -3.4 + (i / (nPts - 1)) * 6.8;
      const r = new THREE.Mesh(new THREE.SphereGeometry(0.11, 10, 10), M.glow(0xef4444, 0.92));
      r.position.set(x, 2.55, 0.6); root.add(r); redDots.push(r);
      const c = new THREE.Mesh(new THREE.SphereGeometry(0.11, 10, 10), M.glow(0x38bdf8, 0.92));
      c.position.set(x, -1.65, 0.6); root.add(c); cyanDots.push(c);
      const g = new THREE.Mesh(new THREE.SphereGeometry(0.12, 10, 10), M.glow(0x22c55e, 0.92));
      g.position.set(x, -2.55, 0.6); root.add(g); resDots.push(g);
    }

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        cupMat.opacity = U.lerp(0.16, 0.96, contextSolid);
        mic.position.x = -1.15 - explodeP * 1.1;
        spk.position.x = 0.65 + explodeP * 1.1;

        const cancel = U.clamp(ahaP + mech2P * 0.6) * (1 - failP * 0.7);
        for (let i = 0; i < nPts; i++) {
          const ph = i * 0.52 - t * 6.5;
          const yNoise = Math.sin(ph) * 0.52;
          const yAnti = -Math.sin(ph) * 0.52 * U.clamp(mech1P + mech2P + ahaP);
          redDots[i].position.y = 2.55 + yNoise;
          cyanDots[i].position.y = -1.55 + yAnti;
          resDots[i].position.y = -2.45 + (yNoise * (1 - cancel));
          cyanDots[i].material.opacity = U.clamp(mech1P + mech2P + ahaP) * 0.9;
        }

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-1.2 - explodeP * 1.0, 0.6, 0.3), dx: -85, dy: -105 },
            { pos: new THREE.Vector3(-1.5, 2.7, 0.6), dx: -75, dy: -85 },
            { pos: new THREE.Vector3(-0.15, 0.7, 0.3), dx: 0, dy: -125 },
            { pos: new THREE.Vector3(1.2, -1.5, 0.6), dx: 95, dy: 85 },
            { pos: new THREE.Vector3(0.7 + explodeP * 1.0, 0.6, 0.3), dx: 95, dy: -85 },
            { pos: new THREE.Vector3(0, -2.45, 0.6), dx: 0, dy: 90 }
          ])
        };
      }
    };
  };
})();
