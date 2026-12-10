/* ============================================================================
 * BUILDERS C — Episodes 22..31 (10 Bespoke 3D Cutaway Mechanisms with Real-World Context)
 *  22 metal_detector     | 23 car_engine_4stroke | 24 turbocharger     | 25 shock_absorber | 26 differential_gear
 *  27 elevator           | 28 escalator          | 29 washing_machine  | 30 air_conditioner | 31 espresso_machine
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

  // 22. METAL DETECTOR (Metal Dedektör — Beach Sand Cross-Section + Buried Gold Coin + TX/RX Coils + Magnetic Echo!)
  B.metal_detector = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["VERİCİ BOBİN", "MANYETİK DALGA", "GÖMÜLÜ ALTIN", "GİRDAP AKIMI", "ALICI BOBİN", "HEDEF SİNYALİ"];
    const sandMat = M.wood(0xc8a46e);
    const sand = new THREE.Mesh(new THREE.BoxGeometry(12, 2.4, 7), sandMat);
    sand.position.set(0, -1.8, 0); root.add(sand);

    // Buried Gleaming Gold Coin underground!
    const coin = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.62, 0.14, 32), M.gold());
    coin.position.set(0, -1.75, 0); root.add(coin);

    // Search Head Sweeping Above Sand + TX Outer Coil + RX Inner Coil
    const headGrp = new THREE.Group();
    headGrp.position.set(0, 0.45, 0);
    const headShellMat = M.matteDark(0x1f2937);
    const headShell = new THREE.Mesh(new THREE.CylinderGeometry(2.1, 2.1, 0.36, 44), headShellMat);
    const txCoil = new THREE.Mesh(new THREE.TorusGeometry(1.75, 0.11, 12, 44), M.copper());
    txCoil.rotation.x = Math.PI / 2;
    const rxCoil = new THREE.Mesh(new THREE.TorusGeometry(0.85, 0.09, 12, 36), M.gold());
    rxCoil.rotation.x = Math.PI / 2;
    const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 3.6, 16), M.chrome());
    shaft.position.set(-0.95, 1.7, 0); shaft.rotation.z = 0.42;
    headGrp.add(headShell, txCoil, rxCoil, shaft);
    root.add(headGrp);

    // TX Blue Downward Waves + RX Golden Return Echo Rings!
    const txWave = new THREE.Mesh(new THREE.TorusGeometry(1.35, 0.045, 10, 40), M.glow(0x38bdf8, 0));
    txWave.rotation.x = Math.PI / 2; root.add(txWave);
    const echoWave = new THREE.Mesh(new THREE.TorusGeometry(0.75, 0.05, 10, 36), M.glow(0xfacc15, 0));
    echoWave.rotation.x = Math.PI / 2; root.add(echoWave);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        headShellMat.opacity = U.lerp(0.14, 0.96, contextSolid);
        sandMat.opacity = U.lerp(0.28, 0.98, contextSolid);
        txCoil.position.y = explodeP * 0.85;
        rxCoil.position.y = -explodeP * 0.55;
        headGrp.position.x = Math.sin(t * 1.4) * (1 - cutP) * 1.25;

        const p1 = (t * 1.3) % 1.0;
        txWave.position.set(headGrp.position.x, U.lerp(0.3, -1.8, p1), 0);
        txWave.material.opacity = U.clamp(mech1P + mech2P + ahaP) * (1 - p1) * 0.9;
        const p2 = (t * 1.3 + 0.5) % 1.0;
        echoWave.position.set(0, U.lerp(-1.7, 0.45, p2), 0);
        echoWave.scale.setScalar(0.8 + p2 * 0.9);
        echoWave.material.opacity = U.clamp(mech2P + ahaP) * (1 - p2) * 0.95;
        echoWave.material.color.setHex(failP > 0.25 ? 0xef4444 : 0xfacc15);

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(1.75, 0.55 + explodeP * 0.7, 0), dx: 85, dy: -105 },
            { pos: new THREE.Vector3(1.2, -0.7, 0), dx: 110, dy: -50 },
            { pos: new THREE.Vector3(0, -1.75, 0.3), dx: -115, dy: 80 },
            { pos: new THREE.Vector3(0.6, -1.1, 0), dx: 115, dy: -30 },
            { pos: new THREE.Vector3(-0.85, 0.4 - explodeP * 0.4, 0), dx: -105, dy: -100 },
            { pos: new THREE.Vector3(0, 0.6, 0), dx: 0, dy: -135 }
          ])
        };
      }
    };
  };

  // 23. 4-STROKE CAR ENGINE (4 Zamanlı Motor — Engine Block + Intake/Exhaust Valves + Spark + Piston + Crankshaft!)
  B.car_engine_4stroke = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["EMME SÜBABI", "BUJİ KIVILCIMI", "ÇELİK PİSTON", "BİYEL KOLU", "KRANK MİLİ", "EGZOZ ÇIKIŞI"];

    const blockMat = M.shell(0x334155);
    const block = new THREE.Mesh(new THREE.BoxGeometry(3.8, 4.6, 2.8), blockMat);
    block.position.set(0, 0.6, -0.35); root.add(block);

    // Valves (Intake left, Exhaust right) + Spark Plug center
    const vIn = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.42, 1.1, 20), M.chrome());
    vIn.position.set(-0.75, 2.35, 0); root.add(vIn);
    const vEx = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.42, 1.1, 20), M.chrome());
    vEx.position.set(0.75, 2.35, 0); root.add(vEx);
    const sparkMesh = new THREE.Mesh(new THREE.SphereGeometry(0.42, 16, 16), M.glow(0xfacc15, 0));
    sparkMesh.position.set(0, 1.95, 0.1); root.add(sparkMesh);

    // Combustion Chamber Glow Volume
    const gasMat = M.glow(0x38bdf8, 0.35);
    const gas = new THREE.Mesh(new THREE.CylinderGeometry(1.12, 1.12, 1.8, 32), gasMat);
    gas.position.set(0, 1.2, 0); root.add(gas);

    // Piston + Connecting Rod + Rotating Crankshaft!
    const piston = new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.15, 1.05, 36), M.steel());
    root.add(piston);
    const rod = new THREE.Mesh(new THREE.BoxGeometry(0.26, 2.25, 0.28), M.darkSteel());
    root.add(rod);
    const crankGrp = new THREE.Group();
    crankGrp.position.set(0, -2.05, 0);
    const crankDisc = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.95, 0.55, 32), M.gold());
    crankDisc.rotation.x = Math.PI / 2;
    const crankPin = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 0.85, 20), M.chrome());
    crankPin.rotation.x = Math.PI / 2; crankPin.position.y = 0.65;
    crankGrp.add(crankDisc, crankPin);
    root.add(crankGrp);

    return {
      update(st) {
        const { t, explodeP, failP, contextSolid } = st;
        blockMat.opacity = U.lerp(0.14, 0.96, contextSolid);
        crankGrp.position.y = -2.05 - explodeP * 0.75;

        // Real 4-stroke cycle (0..4π: Intake -> Compression -> Power Flash -> Exhaust!)
        const ang = t * 3.4;
        const cycle = (ang % (Math.PI * 4)) / (Math.PI * 4); // 0..1
        crankGrp.rotation.z = -ang;
        const pinX = Math.sin(ang) * 0.65;
        const pinY = -2.05 + Math.cos(ang) * 0.65;
        const pisY = 0.25 + Math.cos(ang) * 0.68 + explodeP * 0.55;
        piston.position.y = pisY;

        rod.position.set(pinX * 0.5, (pisY + pinY) * 0.5, 0);
        rod.rotation.z = Math.atan2(pinX, pisY - pinY);

        // Valve lifts & gas color by stroke!
        vIn.position.y = 2.35 - (cycle < 0.25 ? Math.sin(cycle * 4 * Math.PI) * 0.35 : 0);
        vEx.position.y = 2.35 - (cycle > 0.75 ? Math.sin((cycle - 0.75) * 4 * Math.PI) * 0.35 : 0);
        const isPower = cycle >= 0.50 && cycle < 0.75;
        sparkMesh.material.opacity = (cycle >= 0.48 && cycle <= 0.56) ? 1.0 : 0.0;
        gasMat.color.setHex(cycle < 0.25 ? 0x38bdf8 : (cycle < 0.50 ? 0xf59e0b : (isPower ? 0xef4444 : 0x94a3b8)));
        if (failP > 0.25) gasMat.color.setHex(0xdc2626);
        const topY = 2.15;
        const h = Math.max(0.25, topY - (pisY + 0.52));
        gas.scale.y = h / 1.8;
        gas.position.y = topY - h / 2;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-0.75, 2.3, 0.2), dx: -105, dy: -95 },
            { pos: new THREE.Vector3(0, 2.1, 0.2), dx: 95, dy: -115 },
            { pos: new THREE.Vector3(1.1, pisY, 0.2), dx: 110, dy: -30 },
            { pos: new THREE.Vector3(0, -1.0, 0.2), dx: -115, dy: 25 },
            { pos: new THREE.Vector3(0, -2.05, 0.4), dx: 115, dy: 90 },
            { pos: new THREE.Vector3(0.75, 2.3, 0.2), dx: 105, dy: -95 }
          ])
        };
      }
    };
  };

  // 24. TURBOCHARGER (Turboşarj — Twin Snail Housings + Hot Orange Turbine + Shared Shaft + Cold Blue Compressor!)
  B.turbocharger = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["SICAK EGZOZ", "TÜRBİN ÇARKI", "ORTAK ÇELİK MİL", "KOMPRESÖR ÇARKI", "SIKIŞMIŞ HAVA", "ARA SOĞUTUCU"];

    // Left Hot Exhaust Snail Housing + Right Cold Compressor Snail Housing
    const hotShellMat = M.shell(0x9a3412);
    const hotShell = new THREE.Mesh(new THREE.TorusGeometry(1.45, 0.62, 20, 40), hotShellMat);
    hotShell.rotation.y = Math.PI / 2; hotShell.position.set(-1.65, 0.6, 0); root.add(hotShell);

    const coldShellMat = M.shell(0x0284c7);
    const coldShell = new THREE.Mesh(new THREE.TorusGeometry(1.45, 0.62, 20, 40), coldShellMat);
    coldShell.rotation.y = Math.PI / 2; coldShell.position.set(1.65, 0.6, 0); root.add(coldShell);

    // Rotating Shared Steel Shaft + Twin Impeller Wheels!
    const rotorGrp = new THREE.Group();
    rotorGrp.position.set(0, 0.6, 0);
    const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.24, 4.1, 24), M.chrome());
    shaft.rotation.z = Math.PI / 2; rotorGrp.add(shaft);

    const makeWheel = (x, mat) => {
      const w = new THREE.Group(); w.position.x = x;
      w.add(new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 0.65, 24), mat).rotateZ(Math.PI / 2));
      for (let i = 0; i < 8; i++) {
        const b = new THREE.Mesh(new THREE.BoxGeometry(0.55, 1.15, 0.12), mat);
        b.rotation.x = (i / 8) * Math.PI * 2;
        b.position.set(0, Math.sin(b.rotation.x) * 0.55, Math.cos(b.rotation.x) * 0.55);
        w.add(b);
      }
      return w;
    };
    const hotWheel = makeWheel(-1.65, M.copper());
    const coldWheel = makeWheel(1.65, M.chrome());
    rotorGrp.add(hotWheel, coldWheel);
    root.add(rotorGrp);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        hotShellMat.opacity = coldShellMat.opacity = U.lerp(0.18, 0.96, contextSolid);
        hotShell.position.x = -1.65 - explodeP * 1.15;
        coldShell.position.x = 1.65 + explodeP * 1.15;

        const rpm = failP > 0.25 ? 2.5 : U.lerp(4.0, 22.0, U.clamp(mech1P + mech2P + ahaP));
        rotorGrp.rotation.x = t * rpm;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-2.1 - explodeP * 0.9, 1.5, 0), dx: -75, dy: -110 },
            { pos: new THREE.Vector3(-1.65, 0.7, 0.6), dx: -95, dy: 90 },
            { pos: new THREE.Vector3(0, 0.6, 0.25), dx: 0, dy: -125 },
            { pos: new THREE.Vector3(1.65, 0.7, 0.6), dx: 95, dy: 90 },
            { pos: new THREE.Vector3(2.1 + explodeP * 0.9, 1.5, 0), dx: 75, dy: -110 },
            { pos: new THREE.Vector3(1.65, -0.7, 0), dx: 95, dy: 95 }
          ])
        };
      }
    };
  };

  // 25. SHOCK ABSORBER (Amortisör — Car Coil Spring + Hydraulic Oil Tube + Perforated Piston Damping!)
  B.shock_absorber = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["HELEZON YAY", "HİDROLİK YAĞ", "DELİKLİ PİSTON", "VALF KANALLARI", "GAZ ODASI", "SÖNÜMLEME"];
    const road = new THREE.Mesh(new THREE.BoxGeometry(14, 0.45, 7), M.rubber(0x1f2430));
    road.position.set(0, -2.95, 0); root.add(road);

    // Outer Red Heavy Coil Spring
    const coilMat = M.paint(0xdc2626);
    const spring = new THREE.Mesh(G.makeHelix(1.45, 4.6, 7, 0.14), coilMat);
    spring.position.set(0, 0.45, 0); root.add(spring);

    // Central Hydraulic Damper Cylinder + Thick Amber Oil + Perforated Piston
    const tubeMat = M.glass(0x93c5fd, 0.34);
    const tube = new THREE.Mesh(new THREE.CylinderGeometry(0.75, 0.75, 4.2, 36), tubeMat);
    tube.position.set(0, 0.25, 0); root.add(tube);
    const oil = new THREE.Mesh(new THREE.CylinderGeometry(0.68, 0.68, 3.6, 32), M.water(0xf59e0b, 0.68));
    oil.position.set(0, 0.15, 0); root.add(oil);

    const rodGrp = new THREE.Group();
    const rod = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.18, 3.4, 24), M.chrome());
    rod.position.y = 1.6;
    const piston = new THREE.Mesh(new THREE.CylinderGeometry(0.65, 0.65, 0.42, 32), M.gold());
    rodGrp.add(rod, piston);
    root.add(rodGrp);

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        spring.position.x = -explodeP * 1.85;
        // Bouncy undamped oscillation during failP vs smooth damped single glide during ahaP!
        const bounce = failP > 0.2 ? Math.sin(t * 14) * 0.95 : Math.sin(t * 3.2) * (ahaP > 0.2 ? 0.25 : 0.65);
        rodGrp.position.y = 0.2 + bounce;
        spring.scale.y = 1.0 + bounce * 0.14;
        oil.material.opacity = failP > 0.25 ? 0.08 : 0.68;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-1.45 - explodeP * 1.5, 1.3, 0), dx: -85, dy: -95 },
            { pos: new THREE.Vector3(0.65, -0.7, 0.2), dx: 115, dy: 65 },
            { pos: new THREE.Vector3(0.55, rodGrp.position.y, 0.2), dx: 115, dy: -45 },
            { pos: new THREE.Vector3(0, rodGrp.position.y, 0.6), dx: -115, dy: -55 },
            { pos: new THREE.Vector3(0, -1.65, 0.2), dx: 115, dy: 85 },
            { pos: new THREE.Vector3(0, 1.9, 0), dx: 105, dy: -95 }
          ])
        };
      }
    };
  };

  // 26. DIFFERENTIAL GEAR (Diferansiyel — Pinion + Ring Gear + Spider Bevel Gears + Dual Axles turning at Different Speeds!)
  B.differential_gear = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["ŞAFT PİNYONU", "AYNA DİŞLİ", "İSTAVROZ DİŞLİLERİ", "SAĞ AKS", "SOL AKS", "HIZ FARKI"];

    const houseMat = M.shell(0x334155);
    const house = new THREE.Mesh(new THREE.SphereGeometry(2.15, 32, 24), houseMat);
    house.position.set(0, 0.5, 0); root.add(house);

    // Ring Gear + Carrier
    const ring = new THREE.Mesh(G.makeGear(1.85, 22, 0.36, 0.95), M.steel());
    ring.rotation.y = Math.PI / 2; ring.position.set(-0.65, 0.5, 0); root.add(ring);
    const pinion = new THREE.Mesh(G.makeGear(0.65, 10, 0.45, 0.16), M.copper());
    pinion.position.set(-0.65, 0.5, 1.85); root.add(pinion);

    // Spider Bevel Gears + Left/Right Axles + Wheels
    const spiderTop = new THREE.Mesh(G.makeGear(0.58, 10, 0.26, 0.14), M.gold());
    spiderTop.rotation.x = Math.PI / 2; spiderTop.position.set(0.25, 1.15, 0); root.add(spiderTop);
    const spiderBot = new THREE.Mesh(G.makeGear(0.58, 10, 0.26, 0.14), M.gold());
    spiderBot.rotation.x = Math.PI / 2; spiderBot.position.set(0.25, -0.15, 0); root.add(spiderBot);

    const axleL = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 3.2, 24), M.chrome());
    axleL.rotation.z = Math.PI / 2; axleL.position.set(-2.2, 0.5, 0); root.add(axleL);
    const axleR = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 3.2, 24), M.chrome());
    axleR.rotation.z = Math.PI / 2; axleR.position.set(2.2, 0.5, 0); root.add(axleR);

    const wheelL = new THREE.Mesh(new THREE.TorusGeometry(1.15, 0.32, 16, 32), M.rubber(0x181c26));
    wheelL.rotation.y = Math.PI / 2; wheelL.position.set(-3.6, 0.5, 0); root.add(wheelL);
    const wheelR = new THREE.Mesh(new THREE.TorusGeometry(1.15, 0.32, 16, 32), M.rubber(0x181c26));
    wheelR.rotation.y = Math.PI / 2; wheelR.position.set(3.6, 0.5, 0); root.add(wheelR);

    return {
      update(st) {
        const { t, explodeP, mech2P, ahaP, contextSolid } = st;
        houseMat.opacity = U.lerp(0.10, 0.92, contextSolid);
        axleL.position.x = -2.2 - explodeP * 0.9; wheelL.position.x = -3.6 - explodeP * 0.9;
        axleR.position.x = 2.2 + explodeP * 0.9; wheelR.position.x = 3.6 + explodeP * 0.9;

        const turning = U.clamp(mech2P + ahaP);
        pinion.rotation.z = t * 5.0;
        ring.rotation.x = t * 2.2;
        wheelL.rotation.x = t * U.lerp(2.2, 1.0, turning);
        wheelR.rotation.x = t * U.lerp(2.2, 3.8, turning);
        spiderTop.rotation.z = t * 4.5 * turning;
        spiderBot.rotation.z = -t * 4.5 * turning;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-0.65, 0.5, 1.9), dx: -85, dy: 95 },
            { pos: new THREE.Vector3(-0.65, 1.9, 0), dx: -85, dy: -100 },
            { pos: new THREE.Vector3(0.25, 1.15, 0.2), dx: 105, dy: -95 },
            { pos: new THREE.Vector3(2.4, 0.6, 0), dx: 85, dy: 85 },
            { pos: new THREE.Vector3(-2.4, 0.6, 0), dx: -85, dy: 85 },
            { pos: new THREE.Vector3(3.4, 1.3, 0), dx: 45, dy: -115 }
          ])
        };
      }
    };
  };

  // 27. ELEVATOR SAFETY BRAKE (Asansör Freni — Glass Shaft + Cabin + Steel Rails + Governor Wheel + Wedge Safety Jaws!)
  B.elevator = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["ÇELİK HALATLAR", "HIZ REGÜLATÖRÜ", "KILAVUZ RAYLAR", "KAMA FREN ÇENESİ", "AŞIRI HIZ TETİĞİ", "KİLİTLİ"];

    // Twin Tall Vertical Steel Guide Rails
    const railL = new THREE.Mesh(new THREE.BoxGeometry(0.28, 9.2, 0.36), M.steel());
    railL.position.set(-2.15, 0.6, 0); root.add(railL);
    const railR = new THREE.Mesh(new THREE.BoxGeometry(0.28, 9.2, 0.36), M.steel());
    railR.position.set(2.15, 0.6, 0); root.add(railR);

    // Overspeed Governor Pulley at top!
    const gov = new THREE.Mesh(G.makeGear(0.75, 12, 0.26, 0.18), M.gold());
    gov.position.set(2.35, 3.65, 0.2); root.add(gov);

    // Elevator Cabin + Under-Cabin Steel Wedge Jaws!
    const cabGrp = new THREE.Group();
    const cabGlass = new THREE.Mesh(new THREE.BoxGeometry(3.5, 3.4, 2.4), M.glass(0x93c5fd, 0.28));
    const cabFloor = new THREE.Mesh(new THREE.BoxGeometry(3.7, 0.35, 2.6), M.darkSteel());
    cabFloor.position.y = -1.7;
    const cabRoof = new THREE.Mesh(new THREE.BoxGeometry(3.7, 0.35, 2.6), M.darkSteel());
    cabRoof.position.y = 1.7;
    const jawL = new THREE.Mesh(new THREE.ConeGeometry(0.36, 0.85, 4), M.paint(0xef4444));
    jawL.position.set(-1.65, -2.05, 0);
    const jawR = new THREE.Mesh(new THREE.ConeGeometry(0.36, 0.85, 4), M.paint(0xef4444));
    jawR.position.set(1.65, -2.05, 0);
    cabGrp.add(cabGlass, cabFloor, cabRoof, jawL, jawR);
    root.add(cabGrp);

    // Main Hoist Cable (snaps on mech2!)
    const cable = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 3.6, 12), M.chrome());
    cable.position.set(0, 3.8, 0); root.add(cable);

    return {
      update(st) {
        const { t, explodeP, mech1P, mech2P, ahaP } = st;
        const drop = U.smoothstep(0.1, 0.55, mech2P);
        const clamped = U.smoothstep(0.45, 0.85, mech2P) + ahaP;
        cable.visible = mech2P < 0.12;
        cabGrp.position.y = U.lerp(0.8, -0.55, drop) + Math.sin(t * 2) * 0.08 * (1 - drop);
        gov.rotation.z = clamped > 0.5 ? -3.2 : -t * (mech2P > 0.05 ? 14 : 3.2);

        // Wedge jaws slam outward directly onto vertical steel guide rails!
        const clampX = U.lerp(1.55, 1.98, U.clamp(clamped));
        jawL.position.x = -clampX - explodeP * 0.35;
        jawR.position.x = clampX + explodeP * 0.35;
        jawL.material.color.setHex(clamped > 0.5 ? 0x22c55e : 0xef4444);
        jawR.material.color.setHex(clamped > 0.5 ? 0x22c55e : 0xef4444);

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(0, 3.2, 0), dx: -105, dy: -70 },
            { pos: new THREE.Vector3(2.35, 3.65, 0.2), dx: 45, dy: -85 },
            { pos: new THREE.Vector3(-2.15, 0.8, 0), dx: -95, dy: -75 },
            { pos: new THREE.Vector3(1.9, cabGrp.position.y - 2.0, 0), dx: 95, dy: 85 },
            { pos: new THREE.Vector3(2.3, 3.4, 0.2), dx: 45, dy: -75 },
            { pos: new THREE.Vector3(-1.9, cabGrp.position.y - 2.0, 0), dx: -95, dy: 85 }
          ])
        };
      }
    };
  };

  // 28. ESCALATOR (Yürüyen Merdiven — Dual Offset Guide Tracks Flattening Horizontal Steps at Top & Bottom!)
  B.escalator = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["ANA ZİNCİR RAYI", "ARKA TEKERLEK RAYI", "BASAMAK BLOĞU", "TARAK PLAKASI", "ALT DÖNÜŞ HATTI", "SENKRON EL BANTI"];

    // Glass Side Balustrade + Black Moving Handrail
    const glassSide = new THREE.Mesh(new THREE.BoxGeometry(6.8, 1.5, 0.12), M.glass(0x93c5fd, 0.24));
    glassSide.position.set(0, 1.35, 1.05); glassSide.rotation.z = 0.42; root.add(glassSide);

    // Dual Parallel Steel Guide Tracks (Cyan main + Gold trailer!)
    const track1 = new THREE.Mesh(G.makePipe([[-3.4, -1.2, 0], [-2.0, -1.2, 0], [1.8, 1.35, 0], [3.4, 1.35, 0]], 0.08), M.glow(0x38bdf8, 0.85));
    const track2 = new THREE.Mesh(G.makePipe([[-3.4, -1.2, -0.4], [-1.8, -1.55, -0.4], [1.9, 0.95, -0.4], [3.4, 1.35, -0.4]], 0.08), M.glow(0xf5c518, 0.85));
    root.add(track1, track2);

    // 10 Individual Escalator Steps moving continuously along the track and flattening smoothly at ends!
    const steps = [];
    for (let i = 0; i < 10; i++) {
      const s = new THREE.Mesh(new THREE.BoxGeometry(0.68, 0.34, 1.65), M.steel());
      root.add(s); steps.push(s);
    }

    return {
      update(st) {
        const { t, explodeP, contextSolid } = st;
        glassSide.material.opacity = U.lerp(0.08, 0.36, contextSolid);
        track2.position.z = -0.4 - explodeP * 0.75;

        steps.forEach((s, i) => {
          const p = (t * 0.18 + i / 10) % 1.0;
          if (p < 0.72) {
            const f = p / 0.72;
            const x = U.lerp(-3.2, 3.2, f);
            const rise = U.smoothstep(0.18, 0.82, f);
            s.position.set(x, U.lerp(-1.1, 1.45, rise), 0);
            s.rotation.z = 0; // ALWAYS flat horizontal!
          } else {
            // Return loop underneath!
            const f = (p - 0.72) / 0.28;
            s.position.set(U.lerp(3.2, -3.2, f), U.lerp(0.55, -1.95, f), 0);
            s.rotation.z = Math.PI;
          }
        });

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-0.6, 0.2, 0.2), dx: -110, dy: -115 },
            { pos: new THREE.Vector3(0.4, -0.2, -0.4), dx: 115, dy: 95 },
            { pos: new THREE.Vector3(0.0, 0.4, 0.5), dx: -95, dy: -105 },
            { pos: new THREE.Vector3(2.9, 1.5, 0.2), dx: 45, dy: -115 },
            { pos: new THREE.Vector3(0, -1.0, 0), dx: 105, dy: 95 },
            { pos: new THREE.Vector3(0, 2.0, 1.0), dx: -85, dy: -90 }
          ])
        };
      }
    };
  };

  // 29. WASHING MACHINE (Çamaşır Makinesi — White Cabinet + Perforated Spinning Drum + Concrete Counterweights + Springs & Dampers!)
  B.washing_machine = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["DELİKLİ TAMBUR", "BETON BLOKLAR", "ÜST ASKI YAYLARI", "ALT AMORTİSÖRLER", "MERKEZKAÇ SUYU", "DENGE SENSÖRÜ"];
    const cabMat = M.ceramic(0xf1f5f9);
    const cab = new THREE.Mesh(new THREE.BoxGeometry(5.2, 6.0, 4.2), cabMat);
    cab.position.set(0, 0.1, -0.2); root.add(cab);

    // Suspended Tub Group (vibrates gently on springs!)
    const tubGrp = new THREE.Group();
    tubGrp.position.set(0, 0.25, 0);
    const drum = new THREE.Mesh(new THREE.CylinderGeometry(1.65, 1.65, 2.2, 40), M.steel());
    drum.rotation.x = Math.PI / 2;
    // Heavy Concrete Counterweight Blocks bolted top & bottom!
    const concTop = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.72, 1.35), M.matteDark(0x64748b));
    concTop.position.set(0, 1.85, 0.45);
    const concBot = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.72, 1.35), M.matteDark(0x64748b));
    concBot.position.set(0, -1.85, 0.45);
    tubGrp.add(drum, concTop, concBot);
    root.add(tubGrp);

    // Top Suspension Springs & Bottom Hydraulic Dampers
    const spL = new THREE.Mesh(G.makeHelix(0.24, 1.35, 6, 0.045), M.chrome());
    spL.position.set(-1.75, 2.15, 0); root.add(spL);
    const spR = new THREE.Mesh(G.makeHelix(0.24, 1.35, 6, 0.045), M.chrome());
    spR.position.set(1.75, 2.15, 0); root.add(spR);
    const dmpL = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.18, 1.5, 16), M.darkSteel());
    dmpL.position.set(-1.65, -1.95, 0); dmpL.rotation.z = -0.22; root.add(dmpL);
    const dmpR = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.18, 1.5, 16), M.darkSteel());
    dmpR.position.set(1.65, -1.95, 0); dmpR.rotation.z = 0.22; root.add(dmpR);

    return {
      update(st) {
        const { t, explodeP, failP, ahaP, contextSolid } = st;
        cabMat.opacity = U.lerp(0.12, 0.96, contextSolid);
        concTop.position.y = 1.85 + explodeP * 0.95;
        concBot.position.y = -1.85 - explodeP * 0.75;

        drum.rotation.y = t * 14.0;
        const vib = failP > 0.25 ? 0.34 : 0.055;
        tubGrp.position.x = Math.sin(t * 28) * vib;
        tubGrp.position.y = 0.25 + Math.cos(t * 28) * vib;

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(0, 0.25, 1.1), dx: -115, dy: -60 },
            { pos: new THREE.Vector3(0, 2.1 + explodeP * 0.8, 0.5), dx: 110, dy: -85 },
            { pos: new THREE.Vector3(-1.75, 2.2, 0), dx: -95, dy: -90 },
            { pos: new THREE.Vector3(1.65, -1.95, 0), dx: 100, dy: 90 },
            { pos: new THREE.Vector3(1.4, 0.3, 0.8), dx: 115, dy: -20 },
            { pos: new THREE.Vector3(0, -1.7, 0.6), dx: -110, dy: 90 }
          ])
        };
      }
    };
  };

  // 30. AIR CONDITIONER (Klima — Indoor Split Unit + Wall + Copper Refrigerant Pipes + Outdoor Condenser Fan!)
  B.air_conditioner = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["İÇ EVAPORATÖR", "BAKIR BORU HATTI", "DIŞ KOMPRESÖR", "DIŞ KONDENSER", "SICAKLIK TAŞIMA", "DRENAJ SUYU"];

    // Separating House Wall in Center
    const wallMat = M.ceramic(0xcbd5e1);
    const wall = new THREE.Mesh(new THREE.BoxGeometry(0.45, 6.6, 5.0), wallMat);
    wall.position.set(0, 0.3, -0.3); root.add(wall);

    // Indoor Cold Unit (left)
    const inShellMat = M.ceramic(0xffffff);
    const inUnit = new THREE.Mesh(new THREE.BoxGeometry(2.6, 1.45, 1.65), inShellMat);
    inUnit.position.set(-2.0, 1.65, 0); root.add(inUnit);
    const inCoil = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.85, 1.1), M.paint(0x38bdf8));
    inCoil.position.set(-2.0, 1.65, 0); root.add(inCoil);

    // Outdoor Hot Condenser Unit + Spinning Fan (right)
    const outShellMat = M.shell(0xdbe4ee);
    const outUnit = new THREE.Mesh(new THREE.BoxGeometry(2.6, 2.6, 1.85), outShellMat);
    outUnit.position.set(2.15, -0.65, 0); root.add(outUnit);
    const fanGrp = new THREE.Group(); fanGrp.position.set(2.15, -0.65, 0.95);
    for (let i = 0; i < 4; i++) {
      const b = new THREE.Mesh(new THREE.BoxGeometry(1.75, 0.28, 0.08), M.darkSteel());
      b.rotation.z = (i / 4) * Math.PI; fanGrp.add(b);
    }
    root.add(fanGrp);

    // Twin Copper Pipes Linking Indoor & Outdoor Through Wall!
    const pipeCold = new THREE.Mesh(G.makePipe([[-1.8, 1.4, 0], [0, 1.0, 0], [1.8, 0.1, 0]], 0.12), M.paint(0x38bdf8));
    const pipeHot = new THREE.Mesh(G.makePipe([[-1.8, 1.05, 0.25], [0, 0.65, 0.25], [1.8, -0.35, 0.25]], 0.12), M.paint(0xef4444));
    root.add(pipeCold, pipeHot);

    return {
      update(st) {
        const { t, explodeP, ahaP, contextSolid } = st;
        wallMat.opacity = U.lerp(0.22, 0.96, contextSolid);
        inShellMat.opacity = outShellMat.opacity = U.lerp(0.14, 0.96, contextSolid);
        inUnit.position.x = inCoil.position.x = -2.0 - explodeP * 0.75;
        outUnit.position.x = fanGrp.position.x = 2.15 + explodeP * 0.75;
        fanGrp.rotation.z = -t * 10.0;
        // Reverse colors on ahaP (heat pump mode!)
        inCoil.material.color.setHex(ahaP > 0.35 ? 0xf97316 : 0x38bdf8);

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-2.0 - explodeP * 0.6, 2.2, 0), dx: -65, dy: -105 },
            { pos: new THREE.Vector3(0, 1.0, 0.2), dx: 0, dy: -125 },
            { pos: new THREE.Vector3(2.15 + explodeP * 0.6, -1.6, 0), dx: 65, dy: 95 },
            { pos: new THREE.Vector3(2.15, 0.4, 0.6), dx: 75, dy: -105 },
            { pos: new THREE.Vector3(0, 0.7, 0.3), dx: -85, dy: 90 },
            { pos: new THREE.Vector3(-1.8, 0.8, 0), dx: -95, dy: 95 }
          ])
        };
      }
    };
  };

  // 31. ESPRESSO MACHINE (Espresso Makinesi — Chrome Bar Machine + 93°C Boiler + 9-Bar Pump + Portafilter + Golden Crema!)
  B.espresso_machine = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["TİTREŞİM POMPASI", "93°C KAZAN", "9 BAR BASINÇ", "KAHVE PUCK'I", "MİKRO FİLTRE", "ALTIN KREMA"];
    const bodyMat = M.chrome(); bodyMat.transparent = true;
    const body = new THREE.Mesh(new THREE.BoxGeometry(5.2, 5.4, 3.8), bodyMat);
    body.position.set(0, 0.2, -0.4); root.add(body);

    // Brass Thermoblock Boiler + Pump
    const boiler = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.95, 1.85, 36), M.copper());
    boiler.position.set(-1.1, 1.1, 0); root.add(boiler);
    const pump = new THREE.Mesh(new THREE.BoxGeometry(1.1, 1.1, 1.1), M.paint(0xef4444));
    pump.position.set(-1.2, -1.1, 0); root.add(pump);

    // Portafilter Group Head + Compacted Dark Coffee Puck + Glass Espresso Cup!
    const pfGrp = new THREE.Group(); pfGrp.position.set(1.2, 0.15, 0.55);
    const basket = new THREE.Mesh(new THREE.CylinderGeometry(0.82, 0.72, 0.78, 32), M.chrome());
    const puck = new THREE.Mesh(new THREE.CylinderGeometry(0.76, 0.76, 0.45, 32), M.matteDark(0x3b1d0a));
    puck.position.y = 0.08;
    const pfHandle = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.16, 2.2, 16), M.rubber(0x11151d));
    pfHandle.rotation.z = Math.PI / 2; pfHandle.position.set(1.5, -0.1, 0);
    pfGrp.add(basket, puck, pfHandle);
    root.add(pfGrp);

    const stream = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.07, 1.4, 16), M.glow(0xd97706, 0.9));
    stream.position.set(1.2, -0.95, 0.55); root.add(stream);
    const cup = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.48, 0.95, 28), M.glass(0xfef3c7, 0.42));
    cup.position.set(1.2, -1.95, 0.55); root.add(cup);
    const crema = new THREE.Mesh(new THREE.CylinderGeometry(0.56, 0.56, 0.22, 28), M.gold());
    crema.position.set(1.2, -1.75, 0.55); root.add(crema);

    return {
      update(st) {
        const { t, explodeP, mech2P, failP, ahaP, contextSolid } = st;
        bodyMat.opacity = U.lerp(0.12, 0.96, contextSolid);
        boiler.position.y = 1.1 + explodeP * 0.95;
        pfGrp.position.y = 0.15 - explodeP * 0.35;
        const pouring = U.clamp(mech2P + ahaP) * (1 - failP);
        stream.visible = pouring > 0.08;
        stream.scale.x = stream.scale.z = 0.7 + 0.3 * Math.sin(t * 22);
        crema.position.y = U.lerp(-2.2, -1.65, U.clamp(ahaP + mech2P * 0.5));

        return {
          callouts: stdCallouts(st, badges, [
            { pos: new THREE.Vector3(-1.2, -1.1, 0.2), dx: -85, dy: 90 },
            { pos: new THREE.Vector3(-1.1, 1.3 + explodeP * 0.8, 0), dx: -95, dy: -105 },
            { pos: new THREE.Vector3(0.2, 0.9, 0.4), dx: 0, dy: -125 },
            { pos: new THREE.Vector3(1.2, 0.25, 0.6), dx: 95, dy: -90 },
            { pos: new THREE.Vector3(1.2, -0.35, 0.6), dx: -115, dy: 30 },
            { pos: new THREE.Vector3(1.2, -1.65, 0.6), dx: 95, dy: 90 }
          ])
        };
      }
    };
  };
})();
