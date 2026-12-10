/* ============================================================================
 * BUILDERS D — Episodes 32..40 (9 Bespoke 3D Cutaway Mechanisms with Real-World Context)
 *  32 velcro           | 33 stapler        | 34 nail_clipper  | 35 umbrella
 *  36 barcode_scanner  | 37 solar_panel    | 38 circuit_breaker
 *  39 traffic_light_sensor | 40 mechanical_watch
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

  // 32. VELCRO (Cırt Cırt — Sneaker Strap Context + 50x Macro J-Hooks + Soft Loops + Shear vs 90° Peel!)
  B.velcro = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["SERT NAYLON KANCA", "YUMUŞAK İLMEK", "YANAL ÇEKME", "90° SOYMA AÇISI", "PİTRAK İLHAMI", "BİN NOKTA YÜKÜ"];

    // Sneaker upper context base
    const shoeMat = M.matteDark(0x1e3a5f);
    const shoeBase = new THREE.Mesh(new THREE.BoxGeometry(7.2, 0.7, 4.2), shoeMat);
    shoeBase.position.set(0, -1.65, 0); root.add(shoeBase);
    const sole = new THREE.Mesh(new THREE.BoxGeometry(7.5, 0.45, 4.4), M.ceramic(0xf8fafc));
    sole.position.set(0, -2.18, 0); root.add(sole);

    // Bottom Strip (Soft Woven Loops)
    const botGrp = new THREE.Group();
    const botFabric = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.28, 2.5), M.matteDark(0x334155));
    botFabric.position.set(0, -0.85, 0); botGrp.add(botFabric);
    const loopMat = M.ceramic(0x93c5fd);
    const loops = [];
    for (let x = -2.2; x <= 2.2; x += 0.55) {
      for (let z = -0.7; z <= 0.7; z += 0.7) {
        const lp = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.045, 8, 20, Math.PI), loopMat);
        lp.position.set(x, -0.72, z);
        lp.rotation.y = (x + z) * 0.4;
        botGrp.add(lp); loops.push(lp);
      }
    }
    root.add(botGrp);

    // Top Strap (Rigid Nylon J-Hooks) — articulated left-to-right columns so it can peel at 90°!
    const topGrp = new THREE.Group();
    const topCols = [];
    const hookMat = M.gold();
    const lintMat = M.ceramic(0xe2e8f0);
    const lints = [];
    for (let i = 0; i < 9; i++) {
      const x = -2.2 + i * 0.55;
      const col = new THREE.Group();
      col.position.set(x, 0.75, 0);
      const seg = new THREE.Mesh(new THREE.BoxGeometry(0.54, 0.26, 2.5), M.paint(0x2563eb));
      col.add(seg);
      for (let z = -0.7; z <= 0.7; z += 0.7) {
        const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.055, 0.72, 10), hookMat);
        stem.position.set(0, -0.42, z);
        const curve = new THREE.Mesh(new THREE.TorusGeometry(0.16, 0.042, 8, 16, Math.PI * 1.15), hookMat);
        curve.position.set(0.14, -0.78, z);
        curve.rotation.z = Math.PI * 0.9;
        col.add(stem, curve);
      }
      topGrp.add(col); topCols.push(col);

      // Lint / fluff balls for contrast_fail
      const fluff = new THREE.Mesh(new THREE.DodecahedronGeometry(0.22, 0), lintMat);
      fluff.position.set(x, -0.45, (i % 2 ? 0.3 : -0.3));
      fluff.scale.setScalar(0.001);
      root.add(fluff); lints.push(fluff);
    }
    root.add(topGrp);

    const shearArr = U.geo.makeArrow(1.7, 0x38bdf8);
    shearArr.position.set(2.4, 0.55, 0); root.add(shearArr);
    const peelArr = U.geo.makeArrow(1.5, 0x22c55e);
    peelArr.rotation.z = Math.PI / 2;
    peelArr.position.set(-2.5, 1.35, 0); root.add(peelArr);

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        shoeMat.opacity = U.lerp(0.22, 0.98, contextSolid);
        const engage = U.clamp(mech1P + mech2P * 0.9 - explodeP * 0.8);
        const baseY = U.lerp(0.75, 0.16, engage) + explodeP * 1.15;
        const shearPull = mech2P > 0.1 && ahaP < 0.05 ? Math.sin(t * 7.0) * 0.12 * mech2P : 0;

        topCols.forEach((col, i) => {
          const peelFrac = U.clamp((ahaP * 1.35) - i * 0.10);
          col.position.y = baseY + peelFrac * (2.2 - i * 0.12);
          col.position.x = -2.2 + i * 0.55 + shearPull + peelFrac * 0.18;
          col.rotation.z = -peelFrac * 0.85;
        });

        lints.forEach((f, i) => {
          const s = failP > 0.05 ? U.lerp(0.001, 1.0, failP) : 0.001;
          f.scale.setScalar(s);
          f.rotation.y = t + i;
        });

        shearArr.userData.mat.opacity = U.clamp(mech2P * (1 - ahaP)) * 0.92;
        peelArr.userData.mat.opacity = ahaP * 0.95;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-0.6, baseY - 0.55, 0), dx: -115, dy: -110 },
            { pos: new THREE.Vector3(0.6, -0.55, 0), dx: 115, dy: 95 },
            { pos: new THREE.Vector3(2.4, 0.55, 0), dx: 95, dy: -80 },
            { pos: new THREE.Vector3(-2.1, baseY + 1.2, 0), dx: -110, dy: -90 },
            { pos: new THREE.Vector3(0, -0.42, 0), dx: 0, dy: 115 },
            { pos: new THREE.Vector3(0.5, 0.35, 0), dx: 105, dy: -115 }
          ])
        };
      }
    };
  };

  // 33. STAPLER (Zımba — Desk Paper Stack Context + Metal Magazine + Pusher Spring + Guillotine Blade + Curved Anvil!)
  B.stapler = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["İTİCİ YAY", "ZIMBA ŞERİDİ", "ÇELİK BIÇAK", "KAĞIT DESTESİ", "ÖRS OLUKLARI", "İÇE KIVRILMA"];

    // Desk & Paper Stack Context
    const deskMat = M.wood(0x7c5338);
    const desk = new THREE.Mesh(new THREE.BoxGeometry(11.0, 0.45, 6.0), deskMat);
    desk.position.set(0, -2.25, 0); root.add(desk);

    const paperStack = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.48, 3.8), M.ceramic(0xf8fafc));
    paperStack.position.set(-0.2, -1.78, 0); root.add(paperStack);

    // Stapler Base & Curved Steel Anvil Plate
    const baseBody = new THREE.Mesh(new THREE.BoxGeometry(5.8, 0.38, 1.35), M.matteDark(0x1f2937));
    baseBody.position.set(0.6, -1.32, 0); root.add(baseBody);
    const anvil = new THREE.Mesh(new THREE.BoxGeometry(1.15, 0.14, 1.05), M.chrome());
    anvil.position.set(-1.65, -1.08, 0); root.add(anvil);
    const grooveL = new THREE.Mesh(new THREE.TorusGeometry(0.24, 0.04, 8, 16, Math.PI), M.gold());
    grooveL.position.set(-1.65, -1.03, -0.22); grooveL.rotation.x = Math.PI; root.add(grooveL);
    const grooveR = grooveL.clone(); grooveR.position.z = 0.22; root.add(grooveR);

    // Hinged Magazine & Top Arm (Pivot at right x = 3.2)
    const magPivot = new THREE.Group();
    magPivot.position.set(3.2, -1.1, 0); root.add(magPivot);
    const magMat = M.steel();
    const magTray = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.46, 0.96), magMat);
    magTray.position.set(-2.6, 0.45, 0); magPivot.add(magTray);

    // Staple Strip inside Magazine + Pusher Spring
    const stripGrp = new THREE.Group();
    for (let i = 0; i < 12; i++) {
      const stp = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.36, 0.72), M.chrome());
      stp.position.set(-4.75 + i * 0.22, 0.48, 0);
      stripGrp.add(stp);
    }
    magPivot.add(stripGrp);
    const pushSpring = new THREE.Mesh(U.geo.makeHelix(0.14, 1.6, 7, 0.025), M.gold());
    pushSpring.rotation.z = Math.PI / 2;
    pushSpring.position.set(-1.1, 0.48, 0); magPivot.add(pushSpring);

    // Top Arm + Guillotine Driver Blade
    const topPivot = new THREE.Group();
    topPivot.position.set(3.2, -0.75, 0); root.add(topPivot);
    const topShellMat = M.paint(0xdc2626);
    const topShell = new THREE.Mesh(new THREE.BoxGeometry(5.6, 0.65, 1.25), topShellMat);
    topShell.position.set(-2.8, 0.85, 0); topPivot.add(topShell);
    const blade = new THREE.Mesh(new THREE.BoxGeometry(0.10, 0.95, 0.78), M.gold());
    blade.position.set(-4.85, 0.32, 0); topPivot.add(blade);

    // Active Driven Staple (Crown + 2 Bending Legs!)
    const activeStaple = new THREE.Group();
    activeStaple.position.set(-1.65, -0.45, 0);
    const crown = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.08, 0.74), M.chrome());
    const legL = new THREE.Group(); legL.position.set(0, 0, -0.35);
    const legLMesh = new THREE.Mesh(new THREE.BoxGeometry(0.10, 0.56, 0.07), M.chrome());
    legLMesh.position.y = -0.28; legL.add(legLMesh);
    const legR = new THREE.Group(); legR.position.set(0, 0, 0.35);
    const legRMesh = new THREE.Mesh(new THREE.BoxGeometry(0.10, 0.56, 0.07), M.chrome());
    legRMesh.position.y = -0.28; legR.add(legRMesh);
    activeStaple.add(crown, legL, legR);
    root.add(activeStaple);

    return {
      update(st) {
        const { explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        topShellMat.opacity = U.lerp(0.20, 0.98, contextSolid);
        deskMat.opacity = U.lerp(0.32, 0.98, contextSolid);
        const press = U.clamp(mech2P * 0.85 + ahaP * 1.0);
        topPivot.rotation.z = U.lerp(0.28, -0.06, press) + explodeP * 0.42;
        magPivot.rotation.z = U.lerp(0.10, -0.02, press) + explodeP * 0.16;
        pushSpring.scale.y = U.lerp(1.0, 0.72, mech1P);
        stripGrp.position.x = -mech1P * 0.22;

        // Staple drives straight through paper then curls inward along curved anvil grooves!
        activeStaple.position.y = U.lerp(-0.45, -1.42, press);
        const curl = U.smoothstep(0.55, 1.0, press);
        legL.rotation.x = failP > 0.2 ? -0.45 * failP : curl * 1.35;
        legR.rotation.x = failP > 0.2 ? 0.55 * failP : -curl * 1.35;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(2.0, -0.4 + explodeP * 0.7, 0), dx: 110, dy: -90 },
            { pos: new THREE.Vector3(-0.3, -0.4 + explodeP * 0.6, 0), dx: 0, dy: -120 },
            { pos: new THREE.Vector3(-1.65, 0.2 + explodeP * 1.3, 0), dx: -115, dy: -120 },
            { pos: new THREE.Vector3(-1.6, -1.78, 0.4), dx: -120, dy: 95 },
            { pos: new THREE.Vector3(-1.65, -1.08, 0), dx: 110, dy: 90 },
            { pos: new THREE.Vector3(-1.65, -1.52, 0), dx: 115, dy: 40 }
          ])
        };
      }
    };
  };

  // 34. NAIL CLIPPER (Tırnak Makası — Compound 2nd+3rd Class Lever + Fulcrum Pin + Spring Steel Jaws + Curved Blades!)
  B.nail_clipper = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["UZUN KALDIRAÇ", "DAYANAK PİMİ", "YAYLI ÇELİK GÖVDE", "KUVVET ÇARPANI", "KAVİSLİ AĞIZ", "TEMİZ KESİM"];

    // Spring-Steel Lower & Upper Jaw Bodies (welded at back right x = 2.6)
    const backRivet = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.18, 0.85, 20), M.gold());
    backRivet.position.set(2.6, 0.1, 0); root.add(backRivet);

    const botJaw = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.16, 1.05), M.chrome());
    botJaw.position.set(0.0, -0.25, 0); root.add(botJaw);
    const botBlade = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.36, 1.05), M.steel());
    botBlade.position.set(-2.55, -0.08, 0); root.add(botBlade);

    const topJawPivot = new THREE.Group();
    topJawPivot.position.set(2.6, 0.35, 0); root.add(topJawPivot);
    const topJaw = new THREE.Mesh(new THREE.BoxGeometry(5.2, 0.16, 1.05), M.chrome());
    topJaw.position.set(-2.6, 0.15, 0); topJawPivot.add(topJaw);
    const topBlade = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.36, 1.05), M.steel());
    topBlade.position.set(-5.15, -0.02, 0); topJawPivot.add(topBlade);

    // Vertical Fulcrum Pin (Through jaws at x = -1.75)
    const pin = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 1.65, 20), M.gold());
    pin.position.set(-1.75, 0.42, 0); root.add(pin);

    // Top Lever Handle (Pivots on Pin Top!)
    const leverPivot = new THREE.Group();
    leverPivot.position.set(-1.75, 1.12, 0); root.add(leverPivot);
    const leverMat = M.chrome();
    const lever = new THREE.Mesh(new THREE.BoxGeometry(4.8, 0.15, 0.92), leverMat);
    lever.position.set(2.1, 0.0, 0); leverPivot.add(lever);
    const camNose = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.92, 18), M.paint(0xea580c));
    camNose.rotation.x = Math.PI / 2;
    camNose.position.set(-0.35, -0.28, 0); leverPivot.add(camNose);

    // Nail plate sample between jaws
    const nail = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.12, 0.92), M.ceramic(0xfde68a));
    nail.position.set(-3.05, 0.08, 0); root.add(nail);

    const fingerArrow = U.geo.makeArrow(1.5, 0x38bdf8);
    fingerArrow.rotation.z = -Math.PI / 2;
    fingerArrow.position.set(2.1, 2.55, 0); root.add(fingerArrow);
    const biteArrow = U.geo.makeArrow(1.2, 0x22c55e);
    biteArrow.rotation.z = -Math.PI / 2;
    biteArrow.position.set(-2.55, 1.45, 0); root.add(biteArrow);

    return {
      update(st) {
        const { explodeP, mech1P, mech2P, failP, ahaP } = st;
        pin.position.y = 0.42 + explodeP * 0.95;
        leverPivot.position.y = 1.12 + explodeP * 1.45;
        const squeeze = U.clamp(mech2P * 0.85 + ahaP * 1.0 - failP * 0.5);
        leverPivot.rotation.z = U.lerp(0.24, -0.18, squeeze);
        topJawPivot.rotation.z = U.lerp(0.11, -0.025, squeeze) + explodeP * 0.15;
        nail.position.x = -3.05 - U.smoothstep(0.75, 1.0, ahaP) * 0.95;
        nail.rotation.z = U.smoothstep(0.75, 1.0, ahaP) * 0.65;
        fingerArrow.userData.mat.opacity = U.clamp(mech1P + mech2P) * 0.92;
        biteArrow.userData.mat.opacity = U.clamp(mech2P + ahaP) * 0.95;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(1.5, 1.3 + explodeP * 1.3, 0), dx: 95, dy: -110 },
            { pos: new THREE.Vector3(-1.75, 0.75 + explodeP * 0.9, 0), dx: -110, dy: -120 },
            { pos: new THREE.Vector3(0.4, 0.2, 0), dx: 100, dy: 95 },
            { pos: new THREE.Vector3(-2.1, 0.95, 0), dx: -110, dy: -80 },
            { pos: new THREE.Vector3(-2.6, 0.1, 0), dx: -115, dy: 90 },
            { pos: new THREE.Vector3(-3.0, 0.1, 0), dx: -95, dy: -105 }
          ])
        };
      }
    };
  };

  // 35. AUTOMATIC UMBRELLA (Otomatik Şemsiye — Canopy + Rain + Inner Telescopic Shaft + Compressed Main Spring + Release Catch + Rib Struts!)
  B.umbrella = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["SIKIŞMIŞ ANA YAY", "TETİK MANDALI", "TELESKOPİK MİL", "MAFSALLI TELLER", "GERGİN KUMAŞ", "ÇİFT YÖNLÜ YAY"];

    // Handle + Push Button
    const handle = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.46, 1.65, 24), M.rubber(0x1e293b));
    handle.position.set(0, -2.35, 0); root.add(handle);
    const btn = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.18, 0.25, 18), M.paint(0xef4444));
    btn.rotation.z = Math.PI / 2; btn.position.set(0.44, -1.9, 0); root.add(btn);

    // Outer Translucent Shaft + Inner Compressed Spring + Runner Ring
    const shaftMat = M.shell(0x475569);
    const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.24, 5.2, 24), shaftMat);
    shaft.position.set(0, 0.75, 0); root.add(shaft);

    const spring = new THREE.Mesh(U.geo.makeHelix(0.15, 3.2, 14, 0.032), M.gold());
    spring.position.set(0, 0.2, 0); root.add(spring);

    const runner = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.48, 24), M.chrome());
    root.add(runner);

    // 8 Articulated Ribs & Canopy Wedges!
    const canopyMat = M.paint(0x1d4ed8);
    const ribGroups = [];
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * Math.PI * 2;
      const rg = new THREE.Group();
      rg.position.set(0, 3.25, 0);
      rg.rotation.y = a;
      const rib = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 3.2, 10), M.steel());
      rib.position.set(0, -1.6, 0);
      const panel = new THREE.Mesh(new THREE.BoxGeometry(1.1, 3.05, 0.04), canopyMat);
      panel.position.set(0, -1.55, 0.08);
      rg.add(rib, panel);
      root.add(rg); ribGroups.push(rg);
    }

    // Rain Drops context!
    const drops = [];
    for (let i = 0; i < 16; i++) {
      const d = new THREE.Mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.48, 6), M.glow(0x7dd3fc, 0.7));
      d.position.set(((i % 4) - 1.5) * 1.9, 4.0 - (i * 0.45), (Math.floor(i / 4) - 1.5) * 1.4);
      root.add(d); drops.push(d);
    }

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        shaftMat.opacity = U.lerp(0.18, 0.96, contextSolid);
        canopyMat.opacity = U.lerp(0.28, 0.94, contextSolid);

        const openP = U.clamp(U.easeOutBack(ahaP * 1.4) + (1 - st.cutP) * 0.85 + mech2P * 0.35);
        const invertFail = failP > 0.2 ? failP * 0.55 : 0;
        runner.position.y = U.lerp(-1.2, 2.15, openP);
        spring.scale.y = U.lerp(0.42, 1.18, openP);
        spring.position.y = U.lerp(-0.9, 0.45, openP) + explodeP * 0.5;
        btn.position.x = 0.44 - U.smoothstep(0.0, 0.3, ahaP) * 0.14;

        ribGroups.forEach((rg, i) => {
          rg.rotation.x = U.lerp(0.12, 1.18 + invertFail, openP);
          rg.position.y = 3.25 + explodeP * 0.85;
        });
        drops.forEach((d, i) => {
          d.position.y = 4.5 - ((t * 5.2 + i * 0.6) % 7.5);
          d.material.opacity = U.lerp(0.25, 0.78, contextSolid);
        });

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(0, 0.2 + explodeP * 0.5, 0.25), dx: -115, dy: -30 },
            { pos: new THREE.Vector3(0.45, -1.9, 0), dx: 115, dy: 70 },
            { pos: new THREE.Vector3(0, 1.4, 0), dx: 115, dy: -80 },
            { pos: new THREE.Vector3(1.5, 2.3, 0), dx: 110, dy: -90 },
            { pos: new THREE.Vector3(-1.6, 2.6, 0), dx: -115, dy: -100 },
            { pos: new THREE.Vector3(0, 2.1, 0), dx: 0, dy: -130 }
          ])
        };
      }
    };
  };

  // 36. BARCODE SCANNER (Barkod Okuyucu — Checkout Milk Carton + Barcode Stripes + Laser Diode + Spinning Mirror + Photodiode Binary Signal!)
  B.barcode_scanner = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["LAZER DİYOT", "DÖNEN AYNA", "BEYAZ BOŞLUK", "SİYAH EMİLİM", "FOTODİYOT", "İKİLİ KOD (0-1)"];

    // Supermarket Milk Carton with Black/White Barcode on Front!
    const carton = new THREE.Mesh(new THREE.BoxGeometry(2.6, 3.8, 2.0), M.ceramic(0xe0f2fe));
    carton.position.set(2.3, 0.2, 0); root.add(carton);
    const labelBg = new THREE.Mesh(new THREE.BoxGeometry(0.08, 2.2, 1.55), M.ceramic(0xffffff));
    labelBg.position.set(0.98, 0.1, 0); root.add(labelBg);
    const widths = [0.08, 0.18, 0.06, 0.14, 0.08, 0.22, 0.06, 0.12];
    let zPos = -0.62;
    widths.forEach((w) => {
      const bar = new THREE.Mesh(new THREE.BoxGeometry(0.11, 1.85, w), M.rubber(0x09090b));
      bar.position.set(0.96, 0.1, zPos); root.add(bar);
      zPos += w + 0.085;
    });

    // Handheld Scanner Gun (Cutaway Left)
    const gunMat = M.matteDark(0x1e293b);
    const gunHead = new THREE.Mesh(new THREE.BoxGeometry(2.4, 1.35, 1.45), gunMat);
    gunHead.position.set(-2.35, 0.55, 0); root.add(gunHead);
    const gunGrip = new THREE.Mesh(new THREE.BoxGeometry(0.85, 2.2, 1.05), gunMat);
    gunGrip.position.set(-2.95, -0.95, 0); gunGrip.rotation.z = 0.22; root.add(gunGrip);

    // Internal Laser Diode + Oscillating Mirror + Photodiode Sensor
    const diode = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.72, 20), M.paint(0xdc2626));
    diode.rotation.z = Math.PI / 2; diode.position.set(-2.95, 0.65, 0); root.add(diode);
    const mirror = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.78, 0.78), M.chrome());
    mirror.position.set(-1.75, 0.62, 0); root.add(mirror);
    const photoSensor = new THREE.Mesh(new THREE.BoxGeometry(0.38, 0.42, 0.52), M.gold());
    photoSensor.position.set(-2.05, 0.12, 0); root.add(photoSensor);

    // Sweeping Red Laser Beam + Reflected Green/Cyan Pulse Return!
    const laserBeam = new THREE.Mesh(new THREE.BoxGeometry(2.8, 0.055, 0.055), M.glow(0xef4444, 0.95));
    laserBeam.position.set(-0.35, 0.4, 0); root.add(laserBeam);
    const returnBeam = new THREE.Mesh(new THREE.BoxGeometry(2.8, 0.06, 0.06), M.glow(0x38bdf8, 0.0));
    returnBeam.position.set(-0.35, 0.12, 0); root.add(returnBeam);

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        gunMat.opacity = U.lerp(0.16, 0.96, contextSolid);
        diode.position.y = 0.65 + explodeP * 0.85;
        mirror.position.y = 0.62 + explodeP * 0.45;
        photoSensor.position.y = 0.12 - explodeP * 0.65;

        const sweep = Math.sin(t * 9.5);
        mirror.rotation.y = sweep * 0.35;
        laserBeam.position.z = sweep * 0.55;
        laserBeam.rotation.y = -sweep * 0.18;
        const onWhite = Math.sin(t * 28.0) > 0 && failP < 0.35;
        returnBeam.position.z = sweep * 0.55;
        returnBeam.material.opacity = U.clamp(mech1P + mech2P + ahaP) * (onWhite ? 0.92 : 0.08);
        returnBeam.material.color.setHex(ahaP > 0.35 ? 0x22c55e : 0x38bdf8);

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-2.95, 0.75 + explodeP * 0.8, 0), dx: -100, dy: -115 },
            { pos: new THREE.Vector3(-1.75, 0.7 + explodeP * 0.4, 0), dx: -20, dy: -125 },
            { pos: new THREE.Vector3(0.95, 0.5, 0.2), dx: 115, dy: -90 },
            { pos: new THREE.Vector3(0.95, -0.3, -0.2), dx: 115, dy: 85 },
            { pos: new THREE.Vector3(-2.05, 0.0 - explodeP * 0.6, 0), dx: -115, dy: 95 },
            { pos: new THREE.Vector3(-0.35, 0.12, 0), dx: 0, dy: 115 }
          ])
        };
      }
    };
  };

  // 37. SOLAR PANEL (Güneş Paneli — Sloped House Roof + Tempered Glass + N-Type/P-Type Silicon Sandwich + Photons + Electron Flow!)
  B.solar_panel = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["GÜNEŞ FOTONU", "N-TİPİ SİLİKON", "P-TİPİ SİLİKON", "SERBEST ELEKTRON", "GÜMÜŞ İLETKEN", "DOĞRU AKIM"];

    // Roof context base
    const roofMat = M.wood(0x9a3412);
    const roof = new THREE.Mesh(new THREE.BoxGeometry(9.0, 0.55, 5.8), roofMat);
    roof.position.set(0, -1.95, 0); root.add(roof);

    // Layered Solar Panel Stack!
    const frameMat = M.chrome();
    const frame = new THREE.Mesh(new THREE.BoxGeometry(5.8, 0.25, 3.8), frameMat);
    frame.position.set(0, -1.25, 0); root.add(frame);

    const pSilicon = new THREE.Mesh(new THREE.BoxGeometry(5.3, 0.42, 3.3), M.paint(0x1d4ed8));
    pSilicon.position.set(0, -0.78, 0); root.add(pSilicon);

    const junction = new THREE.Mesh(new THREE.BoxGeometry(5.32, 0.08, 3.32), M.glow(0xfacc15, 0.65));
    junction.position.set(0, -0.42, 0); root.add(junction);

    const nSilicon = new THREE.Mesh(new THREE.BoxGeometry(5.3, 0.36, 3.3), M.paint(0x0284c7));
    nSilicon.position.set(0, -0.10, 0); root.add(nSilicon);

    const busbars = new THREE.Group();
    for (let x = -2.0; x <= 2.0; x += 1.0) {
      const bar = new THREE.Mesh(new THREE.BoxGeometry(0.10, 0.06, 3.25), M.chrome());
      bar.position.set(x, 0.14, 0); busbars.add(bar);
    }
    root.add(busbars);

    const topGlass = new THREE.Mesh(new THREE.BoxGeometry(5.5, 0.12, 3.5), M.glass(0xbae6fd, 0.30));
    topGlass.position.set(0, 0.42, 0); root.add(topGlass);

    // Falling Golden Sun Photons + Flowing Cyan Electrons!
    const photons = [];
    for (let i = 0; i < 8; i++) {
      const ph = new THREE.Mesh(new THREE.SphereGeometry(0.18, 12, 12), M.glow(0xfacc15, 0.95));
      root.add(ph); photons.push(ph);
    }
    const electrons = [];
    for (let i = 0; i < 12; i++) {
      const el = new THREE.Mesh(new THREE.SphereGeometry(0.13, 10, 10), M.glow(0x38bdf8, 0.95));
      root.add(el); electrons.push(el);
    }

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        roofMat.opacity = U.lerp(0.28, 0.98, contextSolid);
        topGlass.position.y = 0.42 + explodeP * 1.45;
        busbars.position.y = explodeP * 0.95;
        nSilicon.position.y = -0.10 + explodeP * 0.45;
        pSilicon.position.y = -0.78 - explodeP * 0.35;

        const sunIntensity = failP > 0.25 ? 0.25 : 1.0;
        photons.forEach((ph, i) => {
          const prog = (t * 0.95 + i * 0.125) % 1.0;
          ph.position.set(-2.0 + (i % 4) * 1.35 + (1 - prog) * 1.2, U.lerp(3.6, -0.1, prog), ((i < 4) ? -0.7 : 0.7));
          ph.material.opacity = sunIntensity * Math.sin(prog * Math.PI);
        });
        electrons.forEach((el, i) => {
          const prog = (t * (0.8 + ahaP * 1.4) + i * 0.083) % 1.0;
          el.position.set(U.lerp(-2.4, 2.4, prog), 0.18 + explodeP * 0.95, ((i % 3) - 1) * 0.95);
          el.material.opacity = U.clamp(mech1P + mech2P + ahaP) * sunIntensity;
        });

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(0.5, 2.2, 0), dx: 110, dy: -90 },
            { pos: new THREE.Vector3(-1.8, -0.1 + explodeP * 0.45, 0), dx: -115, dy: -85 },
            { pos: new THREE.Vector3(1.8, -0.78 - explodeP * 0.35, 0), dx: 115, dy: 90 },
            { pos: new THREE.Vector3(0, 0.2 + explodeP * 0.95, 0), dx: -105, dy: -115 },
            { pos: new THREE.Vector3(1.0, 0.18 + explodeP * 0.95, 0), dx: 110, dy: -100 },
            { pos: new THREE.Vector3(2.4, 0.2, 0), dx: 105, dy: 65 }
          ])
        };
      }
    };
  };

  // 38. CIRCUIT BREAKER (Otomatik Sigorta — Wall Breaker Box + Toggle Lever + Bimetal Strip + Electromagnet Coil + Spring Trip Latch!)
  B.circuit_breaker = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["SİGORTA MANDALI", "BİMETAL ŞERİT", "ELEKTROMIKNATIS", "TETİK YAYI", "KONTAK AYRIMI", "ANINDA KESME"];

    // Wall Breaker Box Context
    const wallMat = M.ceramic(0xe2e8f0);
    const wall = new THREE.Mesh(new THREE.BoxGeometry(8.6, 6.2, 0.45), wallMat);
    wall.position.set(0, 0.4, -1.25); root.add(wall);

    const caseMat = M.ceramic(0xf8fafc);
    const housing = new THREE.Mesh(new THREE.BoxGeometry(4.2, 4.8, 1.85), caseMat);
    housing.position.set(0, 0.4, -0.15); root.add(housing);

    // Front Toggle Switch
    const toggleGrp = new THREE.Group();
    toggleGrp.position.set(-1.6, 0.95, 0.45);
    const toggle = new THREE.Mesh(new THREE.BoxGeometry(1.1, 0.42, 0.72), M.paint(0x2563eb));
    toggle.position.x = -0.45; toggleGrp.add(toggle);
    root.add(toggleGrp);

    // Bimetal Thermal Strip (Curves on overload!)
    const bimetal = new THREE.Mesh(new THREE.BoxGeometry(0.16, 2.2, 0.55), M.gold());
    bimetal.position.set(1.15, -0.55, 0); root.add(bimetal);

    // Short-Circuit Electromagnet Solenoid Coil + Plunger
    const coil = new THREE.Mesh(U.geo.makeHelix(0.48, 1.55, 8, 0.085), M.copper());
    coil.position.set(0.35, 1.45, 0); root.add(coil);
    const plunger = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 1.35, 20), M.chrome());
    plunger.position.set(0.35, 1.45, 0); root.add(plunger);

    // Spring-Loaded Moving Contact Arm + Fixed Contact + Arc Spark!
    const contactPivot = new THREE.Group();
    contactPivot.position.set(-0.3, -0.95, 0); root.add(contactPivot);
    const contactArm = new THREE.Mesh(new THREE.BoxGeometry(0.18, 1.85, 0.52), M.copper());
    contactArm.position.set(0, 0.9, 0); contactPivot.add(contactArm);
    const fixedContact = new THREE.Mesh(new THREE.BoxGeometry(0.42, 0.42, 0.62), M.steel());
    fixedContact.position.set(-0.75, 0.85, 0); root.add(fixedContact);

    const tripSpring = new THREE.Mesh(U.geo.makeHelix(0.18, 1.15, 7, 0.03), M.steel());
    tripSpring.rotation.z = Math.PI / 2;
    tripSpring.position.set(-0.7, 0.0, 0); root.add(tripSpring);

    const arcSpark = new THREE.Mesh(new THREE.SphereGeometry(0.42, 14, 14), M.glow(0xfacc15, 0));
    arcSpark.position.set(-0.55, 0.85, 0.25); root.add(arcSpark);

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        caseMat.opacity = U.lerp(0.15, 0.96, contextSolid);
        wallMat.opacity = U.lerp(0.25, 0.96, contextSolid);

        coil.position.y = 1.45 + explodeP * 0.85;
        bimetal.position.x = 1.15 + explodeP * 0.75;

        const tripped = U.smoothstep(0.25, 0.55, ahaP);
        bimetal.rotation.z = U.lerp(0, 0.28, mech1P * (1 - tripped));
        plunger.position.y = 1.45 + explodeP * 0.85 - U.clamp(failP + ahaP) * 0.55;
        contactPivot.rotation.z = U.lerp(0.24, -0.58, tripped);
        toggleGrp.rotation.z = U.lerp(-0.42, 0.45, tripped);
        arcSpark.material.opacity = (ahaP > 0.2 && ahaP < 0.5) ? (0.65 + Math.sin(t * 50) * 0.35) : 0;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-2.1, 1.0, 0.4), dx: -95, dy: -105 },
            { pos: new THREE.Vector3(1.15 + explodeP * 0.7, -0.4, 0), dx: 115, dy: 70 },
            { pos: new THREE.Vector3(0.35, 1.55 + explodeP * 0.8, 0), dx: 110, dy: -115 },
            { pos: new THREE.Vector3(-0.7, 0.0, 0), dx: -115, dy: 80 },
            { pos: new THREE.Vector3(-0.6, 0.85, 0), dx: -110, dy: -50 },
            { pos: new THREE.Vector3(0, 0.85, 0), dx: 110, dy: -60 }
          ])
        };
      }
    };
  };

  // 39. TRAFFIC LIGHT SENSOR (Trafik Sensörü — Asphalt Road + Traffic Light Pole + Buried Copper Induction Loop + Arriving Car Chassis!)
  B.traffic_light_sensor = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["ASFALT KESİĞİ", "BAKIR İNDÜKSİYON HALKASI", "MANYETİK ALAN", "ARABA ŞASİSİ", "FREKANS KAYMASI", "YEŞİL IŞIK TETİĞİ"];

    // Asphalt Road Slab (Turns X-Ray to reveal buried copper loop!)
    const roadMat = M.rubber(0x1f2937);
    const road = new THREE.Mesh(new THREE.BoxGeometry(10.5, 0.85, 6.2), roadMat);
    road.position.set(0, -1.65, 0); root.add(road);
    const stopLine = new THREE.Mesh(new THREE.BoxGeometry(0.45, 0.06, 5.4), M.ceramic(0xf8fafc));
    stopLine.position.set(2.35, -1.21, 0); root.add(stopLine);

    // Buried Octagonal/Rectangular Copper Induction Loop inside Asphalt!
    const loopPipe = new THREE.Mesh(
      U.geo.makePipe([[-2.0, -1.52, -1.4], [1.6, -1.52, -1.4], [1.6, -1.52, 1.4], [-2.0, -1.52, 1.4], [-2.0, -1.52, -1.4]], 0.11, 64),
      M.copper()
    );
    root.add(loopPipe);

    // Magnetic Field Dome Rising from Loop!
    const fieldRings = [];
    for (let i = 0; i < 3; i++) {
      const fr = new THREE.Mesh(new THREE.TorusGeometry(1.1 + i * 0.45, 0.045, 10, 44), M.glow(0x38bdf8, 0.65));
      fr.rotation.x = Math.PI / 2;
      fr.position.set(-0.2, -1.0 + i * 0.42, 0);
      root.add(fr); fieldRings.push(fr);
    }

    // Steel Car Driving Up to Stop Line!
    const carGrp = new THREE.Group();
    const carPaint = M.paint(0x2563eb);
    const carBody = new THREE.Mesh(new THREE.BoxGeometry(3.5, 0.78, 1.85), carPaint);
    carBody.position.set(0, 0.0, 0);
    const carCabin = new THREE.Mesh(new THREE.BoxGeometry(1.85, 0.68, 1.62), M.glass(0x93c5fd, 0.55));
    carCabin.position.set(-0.15, 0.68, 0);
    const chassis = new THREE.Mesh(new THREE.BoxGeometry(3.2, 0.20, 1.65), M.steel());
    chassis.position.set(0, -0.42, 0);
    carGrp.add(carBody, carCabin, chassis);
    [[-1.05, -0.45, 0.92], [1.05, -0.45, 0.92], [-1.05, -0.45, -0.92], [1.05, -0.45, -0.92]].forEach(p => {
      const w = new THREE.Mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.24, 20), M.rubber(0x0f172a));
      w.rotation.x = Math.PI / 2; w.position.set(...p); carGrp.add(w);
    });
    root.add(carGrp);

    // Traffic Light Pole on Right!
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.16, 5.2, 16), M.darkSteel());
    pole.position.set(3.4, 1.0, -1.4); root.add(pole);
    const lightBox = new THREE.Mesh(new THREE.BoxGeometry(0.75, 2.0, 0.75), M.matteDark(0x0f172a));
    lightBox.position.set(3.4, 2.65, -1.4); root.add(lightBox);
    const redBulb = new THREE.Mesh(new THREE.SphereGeometry(0.24, 16, 16), M.glow(0xef4444, 0.95));
    redBulb.position.set(3.02, 3.15, -1.4); root.add(redBulb);
    const greenBulb = new THREE.Mesh(new THREE.SphereGeometry(0.24, 16, 16), M.glow(0x22c55e, 0.12));
    greenBulb.position.set(3.02, 2.15, -1.4); root.add(greenBulb);

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        roadMat.opacity = U.lerp(0.25, 0.98, contextSolid);
        carPaint.opacity = U.lerp(0.32, 0.98, contextSolid);
        loopPipe.position.y = explodeP * 0.85;

        const carArrive = U.clamp(mech2P * 1.15 + ahaP);
        carGrp.position.set(U.lerp(-4.6, -0.2, carArrive), -0.35 + explodeP * 0.75, 0);

        const greenOn = ahaP > 0.35;
        redBulb.material.opacity = greenOn ? 0.15 : 0.98;
        greenBulb.material.opacity = greenOn ? 0.98 : 0.12;

        fieldRings.forEach((fr, i) => {
          const shift = carArrive > 0.5 && failP < 0.3;
          fr.material.color.setHex(greenOn ? 0x22c55e : (shift ? 0xfacc15 : 0x38bdf8));
          fr.scale.setScalar(0.9 + Math.sin(t * (shift ? 14 : 5) + i) * 0.14);
          fr.material.opacity = U.clamp(mech1P + mech2P + ahaP) * 0.78;
        });

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-1.5, -1.35, 0), dx: -115, dy: 90 },
            { pos: new THREE.Vector3(0.4, -1.45 + explodeP * 0.8, 0.8), dx: 110, dy: 95 },
            { pos: new THREE.Vector3(-0.2, -0.4, 0), dx: -110, dy: -90 },
            { pos: new THREE.Vector3(carGrp.position.x, -0.5, 0), dx: -115, dy: -110 },
            { pos: new THREE.Vector3(0.6, 0.0, 0), dx: 90, dy: -95 },
            { pos: new THREE.Vector3(3.1, 2.3, -1.4), dx: -110, dy: -90 }
          ])
        };
      }
    };
  };

  // 40. MECHANICAL WATCH (Mekanik Saat — Luxury Steel Case + Leather Strap + Mainspring Barrel + Gear Train + Escape Wheel + Pallet Fork + Balance Wheel!)
  B.mechanical_watch = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["ZEMBEREK YAYI", "DİŞLİ TRENİ", "MAŞA (ANKER)", "EŞAPMAN ÇARKI", "BALANS ÇARKI", "SAATİN KALP ATIŞI"];

    // Full Wristwatch Context: Steel Bezel Case + Leather Straps + Sapphire Crystal + Hands!
    const caseMat = M.chrome();
    const watchCase = new THREE.Mesh(new THREE.TorusGeometry(2.65, 0.32, 20, 60), caseMat);
    root.add(watchCase);
    const dialMat = M.matteDark(0x0f172a);
    const dialBack = new THREE.Mesh(new THREE.CylinderGeometry(2.6, 2.6, 0.16, 48), dialMat);
    dialBack.rotation.x = Math.PI / 2; dialBack.position.z = -0.52; root.add(dialBack);

    const strapMat = M.wood(0x451a03);
    const strapTop = new THREE.Mesh(new THREE.BoxGeometry(2.2, 2.8, 0.28), strapMat);
    strapTop.position.set(0, 3.8, -0.15); root.add(strapTop);
    const strapBot = new THREE.Mesh(new THREE.BoxGeometry(2.2, 2.8, 0.28), strapMat);
    strapBot.position.set(0, -3.8, -0.15); root.add(strapBot);
    const crownKnob = new THREE.Mesh(new THREE.CylinderGeometry(0.32, 0.32, 0.42, 20), M.gold());
    crownKnob.rotation.z = Math.PI / 2; crownKnob.position.set(3.08, 0, 0); root.add(crownKnob);

    const crystal = new THREE.Mesh(new THREE.CylinderGeometry(2.55, 2.55, 0.08, 48), M.glass(0xe0f2fe, 0.28));
    crystal.rotation.x = Math.PI / 2; crystal.position.z = 0.65; root.add(crystal);

    // 1. Mainspring Barrel (Zemberek — bottom left)
    const barrel = new THREE.Mesh(U.geo.makeGear(1.05, 18, 0.24, 0.32), M.gold());
    barrel.position.set(-1.05, -0.95, -0.1); root.add(barrel);

    // 2. Center Gear Train (Center Wheel + Third Wheel)
    const centerGear = new THREE.Mesh(U.geo.makeGear(0.88, 16, 0.18, 0.22), M.chrome());
    centerGear.position.set(0.0, 0.0, 0.05); root.add(centerGear);
    const thirdGear = new THREE.Mesh(U.geo.makeGear(0.68, 14, 0.16, 0.18), M.gold());
    thirdGear.position.set(1.12, -0.68, 0.1); root.add(thirdGear);

    // 3. Escape Wheel (Eşapman Çarkı — top right)
    const escapeWheel = new THREE.Mesh(U.geo.makeGear(0.62, 15, 0.14, 0.20), M.copper());
    escapeWheel.position.set(1.15, 0.85, 0.18); root.add(escapeWheel);

    // 4. Pallet Fork (Anker Maşa — rocking tick-tock!)
    const forkGrp = new THREE.Group();
    forkGrp.position.set(0.35, 1.15, 0.22);
    const forkBody = new THREE.Mesh(new THREE.BoxGeometry(0.95, 0.12, 0.12), M.paint(0xe11d48));
    const jewelL = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.28, 0.14), M.glow(0xf43f5e, 0.95));
    jewelL.position.set(0.42, -0.14, 0);
    forkGrp.add(forkBody, jewelL);
    root.add(forkGrp);

    // 5. Balance Wheel + Hairspring (Balans Çarkı — top left, oscillating 8 beats/sec!)
    const balanceGrp = new THREE.Group();
    balanceGrp.position.set(-0.95, 1.05, 0.28);
    const balRim = new THREE.Mesh(new THREE.TorusGeometry(0.82, 0.075, 12, 40), M.gold());
    const balSpoke = new THREE.Mesh(new THREE.BoxGeometry(1.6, 0.09, 0.08), M.gold());
    const hairSpring = new THREE.Mesh(new THREE.TorusGeometry(0.35, 0.032, 8, 32), M.glow(0x38bdf8, 0.9));
    balanceGrp.add(balRim, balSpoke, hairSpring);
    root.add(balanceGrp);

    // Sweep Second & Minute Hands
    const secHand = new THREE.Mesh(new THREE.BoxGeometry(0.06, 2.05, 0.05), M.paint(0xef4444));
    secHand.position.set(0, 0.72, 0.48);
    const handPivot = new THREE.Group();
    handPivot.add(secHand); root.add(handPivot);

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        crystal.position.z = 0.65 + explodeP * 1.45;
        strapMat.opacity = U.lerp(0.28, 0.98, contextSolid);
        dialMat.opacity = U.lerp(0.35, 0.96, contextSolid);

        barrel.position.z = -0.1 - explodeP * 0.4;
        escapeWheel.position.z = 0.18 + explodeP * 0.55;
        balanceGrp.position.z = 0.28 + explodeP * 0.95;

        // Tick-tock discrete escapement impulse! (Or runaway spin during contrast_fail if escapement is removed!)
        if (failP > 0.25) {
          barrel.rotation.z -= 0.22;
          centerGear.rotation.z += 0.35;
          escapeWheel.rotation.z -= 0.75;
          handPivot.rotation.z -= 0.45;
          forkGrp.position.y = 1.15 + failP * 0.75;
        } else {
          forkGrp.position.y = 1.15;
          const beats = Math.floor(t * 5.0);
          const frac = (t * 5.0) % 1.0;
          const smoothStep = beats + U.easeOutCubic(Math.min(1, frac * 3.0));
          escapeWheel.rotation.z = -smoothStep * (Math.PI * 2 / 30);
          centerGear.rotation.z = smoothStep * 0.04;
          barrel.rotation.z = -smoothStep * 0.015;
          handPivot.rotation.z = -smoothStep * (Math.PI * 2 / 60);
          balanceGrp.rotation.z = Math.sin(t * 5.0 * Math.PI) * 1.45;
          forkGrp.rotation.z = Math.sin(t * 5.0 * Math.PI) * 0.28;
        }

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-1.05, -0.95, 0), dx: -115, dy: 95 },
            { pos: new THREE.Vector3(0.5, -0.4, 0.1), dx: 110, dy: 95 },
            { pos: new THREE.Vector3(0.35, 1.2, 0.25), dx: 10, dy: -135 },
            { pos: new THREE.Vector3(1.15, 0.85, 0.25 + explodeP * 0.5), dx: 115, dy: -90 },
            { pos: new THREE.Vector3(-0.95, 1.05, 0.3 + explodeP * 0.9), dx: -115, dy: -100 },
            { pos: new THREE.Vector3(0, 0.2, 0.45), dx: 110, dy: -45 }
          ])
        };
      }
    };
  };

  // Fallback alias so no episode can ever crash
  B.generic_mech = B.ballpoint_pen;
})();
