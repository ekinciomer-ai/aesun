/* ============================================================================
 * BUILDERS A — Episodes 02..11 (10 Bespoke 3D Cutaway Mechanisms with Real-World Context)
 *  02 ballpoint_pen   | 03 speaker       | 04 soda_machine | 05 microwave | 06 zipper
 *  07 toilet_cistern  | 08 refrigerator  | 09 disc_brake   | 10 seatbelt  | 11 airbag
 * ============================================================================ */
(function () {
  const B = window.STH_BUILDERS;

  // Shared helper: standard 6-badge timing layout mapped to the 9-beat arc
  function makeStandardCallouts(st, badges, anchors) {
    const S = st.S;
    const fw = st.fadeWindow;
    const windows = [
      [S.explode_parts.start + 0.25, S.core_mech_1.start + 0.15],
      [S.explode_parts.start + 0.90, S.core_mech_1.start + 0.15],
      [S.explode_parts.start + 1.55, S.core_mech_1.start + 0.15],
      [S.core_mech_1.start + 0.6, S.core_mech_2.end - 0.1],
      [S.contrast_fail.start + 0.4, S.contrast_fail.end + 0.1],
      [S.aha_action.start + 0.5, S.twist_fact.end]
    ];
    const styles = ["", "gold", "cyan", "cyan", "red", "green"];
    const lineCols = ["rgba(255,255,255,0.88)", "#F5C518", "#38BDF8", "#38BDF8", "#EF4444", "#22C55E"];
    const out = [];
    for (let i = 0; i < Math.min(badges.length, anchors.length, windows.length); i++) {
      const a = anchors[i];
      out.push({
        id: `b_${i}`,
        text: badges[i],
        worldPos: a.pos.clone(),
        dx: a.dx, dy: a.dy,
        style: a.style || styles[i],
        lineColor: a.col || lineCols[i],
        dotColor: a.col || lineCols[i],
        alpha: fw(windows[i][0], windows[i][1])
      });
    }
    return out;
  }

  // --------------------------------------------------------------------------
  // 02. BALLPOINT PEN (Tükenmez Kalem — Desk Notebook + Ratchet Cam + Spring + Tungsten Ball)
  // --------------------------------------------------------------------------
  B.ballpoint_pen = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["DIŞ GÖVDE", "KAM DİŞLİSİ", "İTİCİ BORU", "GERİ İTME YAYI", "KİLİT ÇENTİĞİ", "TUNGSTEN BİLYE"];

    // Real-world context: wooden desk + white open notebook page underneath the sleek pen!
    const ctxGrp = new THREE.Group();
    const deskMat = M.wood(0x6d4c35);
    const desk = new THREE.Mesh(new THREE.BoxGeometry(16, 0.5, 10), deskMat);
    desk.position.set(0, -2.85, -1.0); desk.receiveShadow = true; ctxGrp.add(desk);
    const nbMat = M.ceramic(0xf8fafc);
    const notebook = new THREE.Mesh(new THREE.BoxGeometry(8.5, 0.16, 6.2), nbMat);
    notebook.position.set(0.5, -2.52, -0.5); notebook.receiveShadow = true; ctxGrp.add(notebook);
    // Blue ruled ink line on notebook
    const inkLine = new THREE.Mesh(new THREE.BoxGeometry(4.8, 0.02, 0.08), M.glow(0x2563eb, 0.85));
    inkLine.position.set(0.5, -2.42, 0.4); ctxGrp.add(inkLine);
    root.add(ctxGrp);

    // Pen assembly centered horizontally (slightly tilted upright for vertical 9:16 drama!)
    const penGrp = new THREE.Group();
    penGrp.position.set(0, 0.65, 0);
    penGrp.rotation.z = -0.18;
    root.add(penGrp);

    // Outer barrel shell (front half fades translucent on cutaway!)
    const barrelMat = M.paint(0x1e3a8a);
    const barrelBack = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.58, 6.6, 36, 1, false, Math.PI, Math.PI), barrelMat);
    barrelBack.castShadow = true; penGrp.add(barrelBack);
    const barrelFrontMat = M.paint(0x1e3a8a);
    const barrelFront = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.58, 6.6, 36, 1, false, 0, Math.PI), barrelFrontMat);
    penGrp.add(barrelFront);

    // Chrome pocket clip on upper barrel
    const clip = new THREE.Mesh(new THREE.BoxGeometry(0.16, 2.3, 0.24), M.chrome());
    clip.position.set(0.68, 1.7, 0); penGrp.add(clip);

    // Conical chrome nose cone (bottom tip housing)
    const noseMat = M.chrome();
    noseMat.transparent = true;
    const nose = new THREE.Mesh(new THREE.CylinderGeometry(0.56, 0.16, 1.35, 36), noseMat);
    nose.position.y = -3.95; penGrp.add(nose);

    // Click Plunger Button (top)
    const plunger = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 1.3, 32), M.chrome());
    plunger.position.y = 3.75; penGrp.add(plunger);

    // Ratchet Cam Gear (rotates 45° on each click!)
    const camGrp = new THREE.Group();
    camGrp.position.y = 2.15;
    const camGear = new THREE.Mesh(G.makeGear(0.46, 8, 0.72, 0.14), M.gold());
    camGear.rotation.x = Math.PI / 2;
    camGrp.add(camGear);
    penGrp.add(camGrp);

    // Thrust Tube + Blue Ink Cartridge + Brass Tip + Tungsten Rolling Ball
    const inkGrp = new THREE.Group();
    const inkTube = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 5.2, 24), M.water(0x2563eb, 0.88));
    inkTube.position.y = -0.55; inkGrp.add(inkTube);
    const tipBrass = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.06, 0.95, 24), M.gold());
    tipBrass.position.y = -3.55; inkGrp.add(tipBrass);
    const ball = new THREE.Mesh(new THREE.SphereGeometry(0.085, 24, 24), M.chrome());
    ball.position.y = -4.06; inkGrp.add(ball);
    penGrp.add(inkGrp);

    // Return Helical Steel Spring at bottom
    const spring = new THREE.Mesh(G.makeHelix(0.24, 1.65, 8, 0.032), M.chrome());
    spring.position.y = -2.85;
    penGrp.add(spring);

    // Glowing lock-notch indicator ring
    const lockRing = new THREE.Mesh(new THREE.TorusGeometry(0.54, 0.035, 10, 32), M.glow(0x22c55e, 0));
    lockRing.rotation.x = Math.PI / 2; lockRing.position.y = 1.65;
    penGrp.add(lockRing);

    const beacon = G.makeBeacon(0.95);
    beacon.position.set(0, 2.2, 0.5);
    penGrp.add(beacon);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, twistP, contextSolid } = st;
        barrelFrontMat.opacity = U.clamp(1.0 - cutP * 0.92);
        barrelFront.position.z = cutP * 1.4;
        noseMat.opacity = U.lerp(1.0, 0.25, cutP);
        deskMat.opacity = U.lerp(0.18, 1.0, contextSolid);
        nbMat.opacity = U.lerp(0.15, 1.0, contextSolid);
        beacon.userData.mat.opacity = (1 - cutP) * (0.65 + 0.35 * Math.sin(t * 7));

        // Exploded separation
        plunger.position.y = 3.75 + explodeP * 1.35;
        camGrp.position.y = 2.15 + explodeP * 0.55;
        spring.position.y = -2.85 - explodeP * 0.95;

        // Click depression & 45° cam lock cycle!
        const click1 = Math.sin(U.clamp(mech1P * 1.4) * Math.PI);
        const locked = U.smoothstep(0.15, 0.65, mech2P) * (1 - U.smoothstep(0.2, 0.8, failP));
        const click2 = Math.sin(U.clamp(failP * 1.3) * Math.PI);
        const pushDown = Math.max(click1 * 0.65, locked * 0.42, click2 * 0.68);

        plunger.position.y -= pushDown;
        camGrp.rotation.y = mech1P * (Math.PI / 4) + failP * (Math.PI / 4) + ahaP * 0.5;
        inkGrp.position.y = -pushDown * 0.85;
        spring.scale.y = 1.0 - pushDown * 0.36;
        ball.rotation.x = t * (ahaP > 0.1 ? 8.0 : 1.0);

        lockRing.material.opacity = locked * 0.92 + failP * 0.85;
        lockRing.material.color.setHex(failP > 0.2 ? 0xef4444 : 0x22c55e);

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(0.55, 2.2, 0), dx: 135, dy: -80 },
            { pos: new THREE.Vector3(0.0, 2.7 + explodeP * 0.5, 0), dx: -145, dy: -65 },
            { pos: new THREE.Vector3(0.0, 0.1, 0), dx: 145, dy: 20 },
            { pos: new THREE.Vector3(0.1, -2.5, 0), dx: -140, dy: 65 },
            { pos: new THREE.Vector3(0.0, 1.9, 0.4), dx: 140, dy: -90 },
            { pos: new THREE.Vector3(0.6, -3.1, 0), dx: 135, dy: 85 }
          ])
        };
      }
    };
  };

  // --------------------------------------------------------------------------
  // 03. SPEAKER (Hoparlör — Studio Cabinet + Paper Cone + Copper Voice Coil + Ferrite Donut + Sound Waves)
  // --------------------------------------------------------------------------
  B.speaker = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["KAĞIT KONİ", "BAKIR BOBİN", "SABİT MIKNATIS", "MANYETİK ALAN", "SES DALGASI", "AKUSTİK KUTU"];

    // Context: Wooden studio bookshelf speaker enclosure!
    const cabMat = M.matteDark(0x1b2333);
    const cab = new THREE.Mesh(new THREE.BoxGeometry(5.6, 4.6, 4.8), cabMat);
    cab.position.set(0, -0.7, -0.2); cab.castShadow = true; root.add(cab);
    const woodShelf = new THREE.Mesh(new THREE.BoxGeometry(14, 0.45, 7), M.wood(0x7c5438));
    woodShelf.position.set(0, -3.0, -0.2); woodShelf.receiveShadow = true; root.add(woodShelf);

    // Speaker driver oriented upright (cone facing UP like @so.thats.how speaker_magnet.mp4!)
    const drv = new THREE.Group();
    drv.position.set(0, 0.9, 0);
    root.add(drv);

    // Ferrite Magnet Donut (bottom)
    const magGrp = new THREE.Group();
    const magRing = new THREE.Mesh(new THREE.CylinderGeometry(1.55, 1.55, 0.95, 48), M.darkSteel());
    const topPlate = new THREE.Mesh(new THREE.CylinderGeometry(1.58, 1.58, 0.22, 48), M.steel());
    topPlate.position.y = 0.56;
    const botPlate = new THREE.Mesh(new THREE.CylinderGeometry(1.58, 1.58, 0.22, 48), M.steel());
    botPlate.position.y = -0.56;
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 1.35, 32), M.chrome());
    magGrp.add(magRing, topPlate, botPlate, pole);
    drv.add(magGrp);

    // Copper Voice Coil (bobs up and down inside magnet gap!)
    const coilGrp = new THREE.Group();
    const coilMesh = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.62, 1.05, 40, 1, true), M.copper());
    const coilWire = new THREE.Mesh(G.makeHelix(0.64, 0.85, 11, 0.024), M.copper());
    coilGrp.add(coilMesh, coilWire);
    coilGrp.position.y = 0.72;
    drv.add(coilGrp);

    // Paper Cone + Rubber Surround Ring
    const coneGrp = new THREE.Group();
    const cone = new THREE.Mesh(new THREE.CylinderGeometry(2.35, 0.64, 1.25, 48, 1, true), M.rubber(0x232936));
    cone.material.side = THREE.DoubleSide;
    const dustCap = new THREE.Mesh(new THREE.SphereGeometry(0.62, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), M.rubber(0x1a1f2a));
    dustCap.position.y = -0.52;
    const surround = new THREE.Mesh(new THREE.TorusGeometry(2.38, 0.20, 16, 48), M.rubber(0x11151d));
    surround.rotation.x = Math.PI / 2; surround.position.y = 0.62;
    coneGrp.add(cone, dustCap, surround);
    coneGrp.position.y = 1.65;
    drv.add(coneGrp);

    // Expanding Acoustic Sound Waves (blue arcs rising upward + opposing orange back waves)
    const waves = [];
    for (let i = 0; i < 4; i++) {
      const w = new THREE.Mesh(new THREE.TorusGeometry(1.4 + i * 0.7, 0.035, 10, 48), M.glow(0x38bdf8, 0));
      w.rotation.x = Math.PI / 2;
      w.position.y = 2.4 + i * 0.65;
      drv.add(w); waves.push(w);
    }
    const fieldRing = new THREE.Mesh(new THREE.TorusGeometry(0.95, 0.045, 10, 36), M.glow(0xf59e0b, 0));
    fieldRing.rotation.x = Math.PI / 2; fieldRing.position.y = 0.75;
    drv.add(fieldRing);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        cabMat.opacity = U.lerp(0.14, 1.0, contextSolid);
        cab.visible = true;

        // Vertical Exploded View (exact @so.thats.how speaker move!)
        coneGrp.position.y = 1.65 + explodeP * 1.95;
        coilGrp.position.y = 0.72 + explodeP * 0.85;
        magGrp.position.y = 0.0 - explodeP * 0.95;

        // Musical oscillation of coil + cone!
        const amp = (mech2P > 0.05 || ahaP > 0.05) ? 0.28 : (mech1P * 0.14);
        const osc = Math.sin(t * 18.0) * amp * (1 - explodeP);
        coilGrp.position.y += osc;
        coneGrp.position.y += osc;

        fieldRing.material.opacity = U.clamp(mech1P + mech2P) * 0.85;
        fieldRing.material.color.setHex(Math.sin(t * 12) > 0 ? 0x38bdf8 : 0xf97316);

        waves.forEach((w, i) => {
          const phase = ((t * 1.4 + i * 0.25) % 1.0);
          w.position.y = 2.3 + phase * 3.1;
          w.scale.setScalar(0.85 + phase * 0.9);
          const vis = (ahaP > 0.05 || mech2P > 0.1 || failP > 0.1) ? 1.0 : 0.0;
          w.material.opacity = vis * (1 - phase) * 0.82;
          w.material.color.setHex(failP > 0.2 ? 0xef4444 : 0x38bdf8);
        });

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(0, 2.8 + explodeP * 1.8, 0), dx: 135, dy: -75 },
            { pos: new THREE.Vector3(0.6, 1.6 + explodeP * 0.8, 0), dx: -145, dy: -20 },
            { pos: new THREE.Vector3(1.2, 0.5 - explodeP * 0.8, 0), dx: 145, dy: 90 },
            { pos: new THREE.Vector3(0.9, 1.6, 0.3), dx: -135, dy: -85 },
            { pos: new THREE.Vector3(0, 3.6, 0), dx: 130, dy: -90 },
            { pos: new THREE.Vector3(2.2, -0.5, 0.5), dx: 120, dy: 80 }
          ])
        };
      }
    };
  };

  // --------------------------------------------------------------------------
  // 04. SODA MACHINE (Kola Makinesi — Counter + Red Cup + Syrup Bag + CO2 Tank + Ice Chiller + Dual Stream!)
  // --------------------------------------------------------------------------
  B.soda_machine = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["ŞURUP POŞETİ", "CO2 TÜPÜ", "KARBONATÖR TANKI", "BUZ BLOĞU", "ÇİFT AKIŞ MUSLUĞU", "1:5 ORANI"];

    // Context: Fast-food counter + stainless dispenser housing + iconic RED CUP!
    const counter = new THREE.Mesh(new THREE.BoxGeometry(16, 0.5, 8), M.matteDark(0x27272a));
    counter.position.set(0, -2.95, 0); counter.receiveShadow = true; root.add(counter);

    const shellMat = M.shell(0xb91c1c);
    const machineShell = new THREE.Mesh(new THREE.BoxGeometry(5.6, 5.2, 3.6), shellMat);
    machineShell.position.set(0, 0.25, -0.2); machineShell.castShadow = true; root.add(machineShell);

    // Red Soda Cup on drip tray
    const cupGrp = new THREE.Group();
    const cup = new THREE.Mesh(new THREE.CylinderGeometry(0.68, 0.48, 1.45, 32), M.paint(0xdc2626));
    const cupRim = new THREE.Mesh(new THREE.TorusGeometry(0.68, 0.04, 10, 32), M.ceramic(0xffffff));
    cupRim.rotation.x = Math.PI / 2; cupRim.position.y = 0.72;
    const colaFill = new THREE.Mesh(new THREE.CylinderGeometry(0.62, 0.47, 1.15, 28), M.matteDark(0x2b1208));
    colaFill.position.y = -0.1;
    cupGrp.add(cup, cupRim, colaFill);
    cupGrp.position.set(1.35, -1.95, 0.9);
    root.add(cupGrp);

    // 1. Cardboard Bag-in-Box Syrup Pouch (left)
    const syrupGrp = new THREE.Group();
    const box = new THREE.Mesh(new THREE.BoxGeometry(1.5, 1.5, 1.2), M.wood(0xb58958));
    box.material.transparent = true; box.material.opacity = 0.42;
    const bag = new THREE.Mesh(new THREE.SphereGeometry(0.62, 24, 18), M.matteDark(0x3a1808));
    bag.scale.set(1.0, 0.95, 0.75);
    syrupGrp.add(box, bag);
    syrupGrp.position.set(-2.1, -0.85, 0);
    root.add(syrupGrp);

    // 2. CO2 Pressure Cylinder (center-left)
    const co2Grp = new THREE.Group();
    const tank = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.45, 2.3, 32), M.steel());
    const valve = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.22, 0.45, 20), M.gold());
    valve.position.y = 1.32;
    co2Grp.add(tank, valve);
    co2Grp.position.set(-0.55, -0.65, -0.35);
    root.add(co2Grp);

    // 3. Glass Carbonator Tank + Fizz Bubbles (center)
    const carbGrp = new THREE.Group();
    const cTank = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 1.6, 32), M.glass(0x93c5fd, 0.34));
    const bubbles = [];
    for (let i = 0; i < 12; i++) {
      const b = new THREE.Mesh(new THREE.SphereGeometry(0.055, 10, 10), M.glow(0xe0f2fe, 0.85));
      b.position.set((Math.sin(i * 2.1)) * 0.3, -0.6 + (i / 12) * 1.2, Math.cos(i * 1.7) * 0.25);
      carbGrp.add(b); bubbles.push(b);
    }
    carbGrp.add(cTank);
    carbGrp.position.set(0.65, -0.45, -0.1);
    root.add(carbGrp);

    // 4. Ice Chiller Coils (top)
    const iceGrp = new THREE.Group();
    const iceBlock = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.95, 1.6), M.glass(0xbae6fd, 0.42));
    const coil1 = new THREE.Mesh(G.makePipe([[-1.1, 0, 0.2], [-0.4, 0, -0.4], [0.4, 0, 0.4], [1.1, 0, -0.2]], 0.065), M.copper());
    const coil2 = new THREE.Mesh(G.makePipe([[-1.1, -0.18, 0.2], [-0.4, -0.18, -0.4], [0.4, -0.18, 0.4], [1.1, -0.18, -0.2]], 0.065), M.chrome());
    iceGrp.add(iceBlock, coil1, coil2);
    iceGrp.position.set(0.15, 1.55, 0.0);
    root.add(iceGrp);

    // 5. Nozzle & Dual Pouring Stream (white fizzy soda wrapping dark syrup!)
    const nozzle = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.16, 0.65, 24), M.matteDark(0x1f2937));
    nozzle.position.set(1.35, -0.15, 0.9);
    root.add(nozzle);
    const streamOuter = new THREE.Mesh(new THREE.CylinderGeometry(0.11, 0.11, 1.55, 20), M.glow(0xf8fafc, 0.82));
    streamOuter.position.set(1.35, -1.1, 0.9); root.add(streamOuter);
    const streamInner = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 1.55, 16), M.matteDark(0x2e1206));
    streamInner.position.set(1.35, -1.1, 0.9); root.add(streamInner);

    return {
      update(st) {
        const { t, cutP, explodeP, failP, ahaP, contextSolid } = st;
        shellMat.opacity = U.lerp(0.10, 0.96, contextSolid);
        syrupGrp.position.x = -2.1 - explodeP * 0.95;
        co2Grp.position.y = -0.65 - explodeP * 0.45;
        iceGrp.position.y = 1.55 + explodeP * 1.15;

        // Rising CO2 bubbles
        bubbles.forEach((b, i) => { b.position.y = -0.65 + (((t * 0.85 + i * 0.13) % 1.0) * 1.3); });
        // Bag flattening slightly when failP (empty box!)
        bag.scale.y = U.lerp(0.95, 0.18, failP);
        streamInner.visible = failP < 0.45;
        streamOuter.scale.x = streamOuter.scale.z = 1.0 + 0.12 * Math.sin(t * 24);
        colaFill.scale.y = 0.35 + 0.65 * U.clamp(ahaP + (1 - cutP) * 0.5);

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(-2.1 - explodeP * 0.8, -0.7, 0), dx: -70, dy: -115 },
            { pos: new THREE.Vector3(-0.55, 0.2, 0), dx: -20, dy: -145 },
            { pos: new THREE.Vector3(0.65, 0.1, 0), dx: 115, dy: -100 },
            { pos: new THREE.Vector3(0.15, 1.8 + explodeP * 1.0, 0), dx: 95, dy: -110 },
            { pos: new THREE.Vector3(1.35, -1.0, 0.9), dx: 95, dy: -75 },
            { pos: new THREE.Vector3(1.35, -1.8, 0.9), dx: -110, dy: 90 }
          ])
        };
      }
    };
  };

  // --------------------------------------------------------------------------
  // 05. MICROWAVE (Mikrodalga — Counter Oven + Magnetron + Waveguide + Spinning H2O Polar Molecules!)
  // --------------------------------------------------------------------------
  B.microwave = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["MAGNETRON", "DALGA KILAVUZU", "MİKRODALGA IŞINI", "SU MOLEKÜLLERİ", "DÖNER TABLA", "METAL KAFES"];

    const counter = new THREE.Mesh(new THREE.BoxGeometry(16, 0.5, 8), M.ceramic(0xd6dce5));
    counter.position.set(0, -2.95, 0); counter.receiveShadow = true; root.add(counter);

    const bodyMat = M.shell(0x1f2937);
    const body = new THREE.Mesh(new THREE.BoxGeometry(6.8, 4.0, 4.2), bodyMat);
    body.position.set(0, -0.5, -0.2); body.castShadow = true; root.add(body);

    // Front glass door with mesh frame
    const doorGlass = new THREE.Mesh(new THREE.BoxGeometry(4.2, 2.8, 0.15), M.glass(0x111827, 0.45));
    doorGlass.position.set(-0.7, -0.5, 1.92); root.add(doorGlass);

    // 1. Magnetron copper core (right compartment)
    const magGrp = new THREE.Group();
    const magCore = new THREE.Mesh(new THREE.CylinderGeometry(0.58, 0.58, 1.35, 32), M.copper());
    const fins = new THREE.Mesh(new THREE.BoxGeometry(1.45, 0.95, 1.3), M.steel());
    magGrp.add(magCore, fins);
    magGrp.position.set(2.35, -0.35, 0);
    root.add(magGrp);

    // 2. Metal Waveguide channel feeding top of cavity
    const guide = new THREE.Mesh(new THREE.BoxGeometry(2.6, 0.42, 0.75), M.chrome());
    guide.position.set(1.2, 1.15, 0);
    root.add(guide);

    // 3. Rotating Glass Turntable + White Soup Bowl + Polar Water Molecules (H2O dipoles!)
    const turnGrp = new THREE.Group();
    turnGrp.position.set(-0.75, -1.95, 0);
    const plate = new THREE.Mesh(new THREE.CylinderGeometry(1.55, 1.55, 0.12, 40), M.glass(0xe0f2fe, 0.55));
    const bowl = new THREE.Mesh(new THREE.CylinderGeometry(0.95, 0.62, 0.78, 36), M.ceramic(0xf8fafc));
    bowl.position.y = 0.45;
    const soupMat = new THREE.MeshStandardMaterial({ color: 0xea580c, emissive: 0x000000, emissiveIntensity: 0, roughness: 0.3 });
    const soup = new THREE.Mesh(new THREE.CylinderGeometry(0.86, 0.86, 0.12, 32), soupMat);
    soup.position.y = 0.78;
    turnGrp.add(plate, bowl, soup);
    root.add(turnGrp);

    // 10 visible 3D H2O molecules hovering/flipping inside soup!
    const mols = [];
    for (let i = 0; i < 10; i++) {
      const m = new THREE.Group();
      const ox = new THREE.Mesh(new THREE.SphereGeometry(0.14, 16, 16), M.paint(0xef4444));
      const h1 = new THREE.Mesh(new THREE.SphereGeometry(0.085, 12, 12), M.ceramic(0xffffff));
      const h2 = new THREE.Mesh(new THREE.SphereGeometry(0.085, 12, 12), M.ceramic(0xffffff));
      h1.position.set(0.13, 0.11, 0); h2.position.set(-0.13, 0.11, 0);
      m.add(ox, h1, h2);
      const ang = (i / 10) * Math.PI * 2;
      const rad = 0.32 + (i % 2) * 0.35;
      m.position.set(-0.75 + Math.cos(ang) * rad, -0.75 + (i % 3) * 0.22, Math.sin(ang) * rad);
      root.add(m); mols.push(m);
    }

    // Bouncing Cyan Microwave Sine Beams
    const beamMat = M.glow(0x38bdf8, 0);
    const waveTube = new THREE.Mesh(
      G.makePipe([[2.1, 0.9, 0], [0.9, 1.0, 0], [-0.4, -0.6, 0], [-1.8, 0.8, 0], [-0.8, -1.0, 0]], 0.055),
      beamMat
    );
    root.add(waveTube);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        bodyMat.opacity = U.lerp(0.12, 0.96, contextSolid);
        doorGlass.material.opacity = U.lerp(0.06, 0.48, contextSolid);

        magGrp.position.x = 2.35 + explodeP * 1.1;
        guide.position.y = 1.15 + explodeP * 1.05;
        turnGrp.position.y = -1.95 - explodeP * 0.55;

        // Spin turntable unless failP (cold spots when stopped!)
        if (failP < 0.25) turnGrp.rotation.y = t * 1.1;

        const waveOn = U.clamp(mech1P + mech2P + ahaP);
        beamMat.opacity = waveOn * (0.65 + 0.35 * Math.sin(t * 14));
        beamMat.color.setHex(failP > 0.25 ? 0xef4444 : 0x38bdf8);

        // Rapid H2O dipole flipping = heat glow!
        const flipSpeed = mech2P > 0.05 || ahaP > 0.05 ? 24.0 : 3.0;
        mols.forEach((m, i) => {
          m.rotation.z = Math.sin(t * flipSpeed + i) * 1.5;
          m.rotation.x = Math.cos(t * flipSpeed * 0.8 + i) * 1.2;
        });
        soupMat.emissive.setHex(0xdc2626);
        soupMat.emissiveIntensity = U.clamp(mech2P * 0.6 + ahaP * 0.7);

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(2.35 + explodeP * 1.0, -0.2, 0), dx: 60, dy: -140 },
            { pos: new THREE.Vector3(1.2, 1.3 + explodeP * 0.9, 0), dx: 40, dy: -130 },
            { pos: new THREE.Vector3(0.0, 0.4, 0), dx: -80, dy: -135 },
            { pos: new THREE.Vector3(-0.75, -0.5, 0.3), dx: -110, dy: -115 },
            { pos: new THREE.Vector3(-0.75, -1.8, 0.8), dx: 110, dy: 90 },
            { pos: new THREE.Vector3(-1.8, -0.4, 1.6), dx: -85, dy: 95 }
          ])
        };
      }
    };
  };

  // --------------------------------------------------------------------------
  // 06. ZIPPER (Fermuar — Jacket Fabric + Y-Wedge Slider + Interlocking Gold Hook/Hollow Teeth!)
  // --------------------------------------------------------------------------
  B.zipper = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["Y KAMA SÜRGÜSÜ", "KANCALI DİŞLER", "ÇUKUR YUVASI", "KİLİT DİLİ", "AÇILI GEÇİŞ", "SAĞLAM KENET"];

    // Jacket fabric panels left & right
    const fabLMat = M.matteDark(0x1e3a5f);
    const fabRMat = M.matteDark(0x1e3a5f);
    const fabL = new THREE.Mesh(new THREE.BoxGeometry(3.2, 7.6, 0.16), fabLMat);
    fabL.position.set(-2.3, 0.4, -0.12); root.add(fabL);
    const fabR = new THREE.Mesh(new THREE.BoxGeometry(3.2, 7.6, 0.16), fabRMat);
    fabR.position.set(2.3, 0.4, -0.12); root.add(fabR);

    // 14 pairs of brass interlocking teeth!
    const teethL = [], teethR = [];
    const N = 14;
    for (let i = 0; i < N; i++) {
      const y = -2.4 + i * 0.44;
      const tL = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.24, 0.26), M.gold());
      const hook = new THREE.Mesh(new THREE.SphereGeometry(0.11, 12, 12), M.gold());
      hook.position.set(0.26, 0.10, 0); tL.add(hook);
      tL.position.set(-0.34, y, 0); root.add(tL); teethL.push(tL);

      const tR = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.24, 0.26), M.copper());
      const hookR = new THREE.Mesh(new THREE.SphereGeometry(0.11, 12, 12), M.copper());
      hookR.position.set(-0.26, 0.10, 0); tR.add(hookR);
      tR.position.set(0.34, y + 0.22, 0); root.add(tR); teethR.push(tR);
    }

    // Y-shaped Metal Slider Body + Central Wedge + Pull Tab
    const sliderGrp = new THREE.Group();
    const wedge = new THREE.Mesh(new THREE.ConeGeometry(0.42, 0.95, 3), M.steel());
    wedge.rotation.z = Math.PI; wedge.position.set(0, 0.35, 0);
    const sideL = new THREE.Mesh(new THREE.BoxGeometry(0.16, 1.45, 0.46), M.chrome());
    sideL.position.set(-0.78, 0, 0);
    const sideR = new THREE.Mesh(new THREE.BoxGeometry(0.16, 1.45, 0.46), M.chrome());
    sideR.position.set(0.78, 0, 0);
    const coverMat = M.chrome(); coverMat.transparent = true;
    const cover = new THREE.Mesh(new THREE.BoxGeometry(1.7, 1.5, 0.14), coverMat);
    cover.position.set(0, 0, 0.28);
    const pullTab = new THREE.Mesh(new THREE.BoxGeometry(0.45, 1.15, 0.12), M.chrome());
    pullTab.position.set(0, -0.7, 0.48); pullTab.rotation.x = 0.25;
    sliderGrp.add(wedge, sideL, sideR, cover, pullTab);
    root.add(sliderGrp);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        coverMat.opacity = U.clamp(1.0 - cutP * 0.92);
        cover.position.z = 0.28 + cutP * 1.1;
        fabLMat.opacity = fabRMat.opacity = U.lerp(0.28, 1.0, contextSolid);

        // Slider height drives real interlocking geometry!
        let sy = -0.2;
        if (mech1P > 0 || mech2P > 0) sy = U.lerp(-1.5, 2.2, U.clamp(mech1P * 0.55 + mech2P * 0.45));
        if (failP > 0.05) sy = 0.4 + Math.sin(t * 45) * 0.06 * failP;
        if (ahaP > 0.05) sy = U.lerp(2.2, -1.6, ahaP);
        sliderGrp.position.y = sy;
        sliderGrp.position.z = explodeP * 0.95;

        for (let i = 0; i < N; i++) {
          const yL = -2.4 + i * 0.44;
          const openAmt = U.smoothstep(sy - 0.15, sy + 1.25, yL);
          const sep = 0.28 + openAmt * 1.05 + explodeP * 0.65;
          teethL[i].position.x = -sep;
          teethL[i].rotation.z = -openAmt * 0.32;
          teethR[i].position.x = sep;
          teethR[i].rotation.z = openAmt * 0.32 + (failP > 0.2 && i === 6 ? 0.55 : 0);
        }

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(0, sy + 0.3, 0.4), dx: 135, dy: -90 },
            { pos: new THREE.Vector3(-0.6, sy + 0.9, 0), dx: -135, dy: -60 },
            { pos: new THREE.Vector3(0.6, sy - 0.6, 0), dx: 135, dy: 75 },
            { pos: new THREE.Vector3(0, sy - 0.7, 0.5), dx: -135, dy: 90 },
            { pos: new THREE.Vector3(0.4, 0.4, 0), dx: 130, dy: -85 },
            { pos: new THREE.Vector3(0, sy - 0.9, 0), dx: -125, dy: 80 }
          ])
        };
      }
    };
  };

  // --------------------------------------------------------------------------
  // 07. TOILET CISTERN (Sifon Rezervuarı — Ceramic Tank + Rising Water + Float Ball Lever + Rubber Flapper!)
  // --------------------------------------------------------------------------
  B.toilet_cistern = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["ŞAMANDIRA TOPU", "DOLUM VANASI", "TAHLİYE KLAPESİ", "TAŞMA BORUSU", "SU SEVİYESİ", "BASINÇ DENGESİ"];

    // Ceramic Tank Back + Front Cutaway Wall
    const tankBack = new THREE.Mesh(new THREE.BoxGeometry(5.6, 4.4, 2.2), M.ceramic(0xf1f5f9));
    tankBack.position.set(0, 0.2, -1.2); tankBack.castShadow = true; root.add(tankBack);
    const frontMat = M.ceramic(0xf8fafc);
    const tankFront = new THREE.Mesh(new THREE.BoxGeometry(5.6, 4.4, 0.25), frontMat);
    tankFront.position.set(0, 0.2, 1.0); root.add(tankFront);
    const lid = new THREE.Mesh(new THREE.BoxGeometry(6.0, 0.36, 2.8), M.ceramic(0xffffff));
    lid.position.set(0, 2.55, -0.1); root.add(lid);
    const flushBtn = new THREE.Mesh(new THREE.CylinderGeometry(0.42, 0.42, 0.22, 28), M.chrome());
    flushBtn.position.set(0, 2.82, -0.1); root.add(flushBtn);

    // Rising/Falling Translucent Blue Water Volume
    const waterMesh = new THREE.Mesh(new THREE.BoxGeometry(5.1, 3.2, 1.85), M.water(0x38bdf8, 0.58));
    waterMesh.position.set(0, -0.2, -0.05); root.add(waterMesh);

    // Fill Valve Pillar (left) + Pivoting Float Arm & Orange Buoyant Float Ball!
    const fillPipe = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.18, 3.6, 20), M.steel());
    fillPipe.position.set(-1.95, 0.0, 0); root.add(fillPipe);
    const floatPivot = new THREE.Group();
    floatPivot.position.set(-1.85, 1.55, 0.1);
    const arm = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 2.4, 12), M.gold());
    arm.rotation.z = Math.PI / 2; arm.position.x = 1.2;
    const floatBall = new THREE.Mesh(new THREE.SphereGeometry(0.55, 28, 20), M.paint(0xf97316));
    floatBall.position.x = 2.4;
    floatPivot.add(arm, floatBall);
    root.add(floatPivot);

    // Overflow Pipe + Rubber Flapper Valve (bottom center-right)
    const overflow = new THREE.Mesh(new THREE.CylinderGeometry(0.22, 0.22, 3.1, 20), M.ceramic(0xe2e8f0));
    overflow.position.set(1.15, -0.35, -0.2); root.add(overflow);
    const flapper = new THREE.Mesh(new THREE.CylinderGeometry(0.56, 0.62, 0.18, 28), M.paint(0xef4444));
    flapper.position.set(0.25, -1.78, 0.15); root.add(flapper);

    return {
      update(st) {
        const { cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        frontMat.opacity = U.clamp(1.0 - cutP * 0.92);
        tankFront.position.z = 1.0 + cutP * 1.4;
        lid.position.y = 2.55 + explodeP * 1.35 + cutP * 0.45;
        flushBtn.position.y = lid.position.y + 0.27;

        // Water level physics: drops on mech1 (flush!), rises on mech2 & aha, overflows near tube on failP!
        let level = 0.85;
        if (mech1P > 0 && mech2P === 0) level = U.lerp(0.85, 0.15, mech1P);
        else if (mech2P > 0 && ahaP === 0) level = U.lerp(0.15, 0.85, mech2P);
        if (failP > 0.1) level = U.lerp(0.85, 1.08, failP);
        if (ahaP > 0.1) level = U.lerp(0.5, 0.88, ahaP);

        waterMesh.scale.y = Math.max(0.08, level);
        waterMesh.position.y = -1.85 + (3.2 * Math.max(0.08, level)) / 2;

        // Float arm angles directly with water surface!
        floatPivot.rotation.z = U.lerp(-0.68, 0.08, U.clamp(level));
        // Flapper lifts during flush!
        flapper.rotation.z = mech1P > 0.05 && mech1P < 0.8 ? 0.85 : 0.0;
        flapper.position.y = -1.78 + (mech1P > 0.05 && mech1P < 0.8 ? 0.55 : 0.0);

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(0.55, 1.4, 0.2), dx: 115, dy: -110 },
            { pos: new THREE.Vector3(-1.95, 1.5, 0.1), dx: -75, dy: -120 },
            { pos: new THREE.Vector3(0.25, -1.5, 0.2), dx: -115, dy: 85 },
            { pos: new THREE.Vector3(1.15, 0.9, 0), dx: 120, dy: -85 },
            { pos: new THREE.Vector3(0, waterMesh.position.y + 0.6, 0.5), dx: -120, dy: -90 },
            { pos: new THREE.Vector3(0.55, 1.5, 0.2), dx: 110, dy: -100 }
          ])
        };
      }
    };
  };

  // --------------------------------------------------------------------------
  // 08. REFRIGERATOR (Buzdolabı — Kitchen Fridge + Compressor + Hot Red Rear Condenser + Cold Blue Evaporator!)
  // --------------------------------------------------------------------------
  B.refrigerator = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["KOMPRESÖR", "ARKA KONDENSER", "GENLEŞME VALFİ", "İÇ EVAPORATÖR", "SICAK GAZ", "SOĞUK SIVI"];

    const bodyMat = M.shell(0xdbe4ee);
    const body = new THREE.Mesh(new THREE.BoxGeometry(4.4, 6.4, 3.2), bodyMat);
    body.position.set(0, 0.2, 0); body.castShadow = true; root.add(body);
    const handle = new THREE.Mesh(new THREE.BoxGeometry(0.14, 2.2, 0.22), M.chrome());
    handle.position.set(-1.75, 0.8, 1.72); root.add(handle);

    // Compressor (bottom right)
    const comp = new THREE.Mesh(new THREE.CylinderGeometry(0.65, 0.68, 1.1, 32), M.matteDark(0x111827));
    comp.position.set(1.25, -2.15, -0.5); root.add(comp);

    // Hot Red Rear Condenser Coils (right/back)
    const hotCoil = new THREE.Mesh(
      G.makePipe([[1.5, -1.6, -1.3], [1.9, -0.6, -1.3], [1.9, 0.4, -1.3], [1.9, 1.4, -1.3], [1.9, 2.3, -1.3], [0.8, 2.4, -1.1]], 0.11),
      M.paint(0xef4444)
    );
    root.add(hotCoil);

    // Narrow Brass Expansion Valve (top center)
    const valve = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.28, 0.65, 20), M.gold());
    valve.rotation.z = Math.PI / 2; valve.position.set(0.0, 2.4, -0.5); root.add(valve);

    // Cold Icy-Blue Evaporator Coils inside cabinet (left)
    const coldCoil = new THREE.Mesh(
      G.makePipe([[-0.5, 2.4, -0.3], [-1.5, 1.8, -0.3], [-0.4, 1.1, -0.3], [-1.5, 0.4, -0.3], [-0.4, -0.4, -0.3], [-1.5, -1.2, -0.3], [0.6, -2.1, -0.4]], 0.11),
      M.paint(0x38bdf8)
    );
    root.add(coldCoil);

    // Flowing refrigerant thermal beads along loop!
    const beads = [];
    for (let i = 0; i < 8; i++) {
      const b = new THREE.Mesh(new THREE.SphereGeometry(0.16, 14, 14), M.glow(i < 4 ? 0xf97316 : 0x38bdf8, 0.92));
      root.add(b); beads.push(b);
    }

    return {
      update(st) {
        const { t, cutP, explodeP, failP, contextSolid } = st;
        bodyMat.opacity = U.lerp(0.12, 0.96, contextSolid);
        handle.visible = contextSolid > 0.35;
        hotCoil.position.x = explodeP * 0.95;
        coldCoil.position.x = -explodeP * 0.95;
        comp.position.y = -2.15 - explodeP * 0.45 + Math.sin(t * 32) * 0.02;

        beads.forEach((b, i) => {
          const p = (t * 0.35 + i / 8) % 1.0;
          if (p < 0.5) {
            const f = p * 2;
            b.position.set(1.9 + explodeP * 0.95, U.lerp(-1.6, 2.3, f), -1.1);
            b.material.color.setHex(failP > 0.2 ? 0xdc2626 : 0xf97316);
          } else {
            const f = (p - 0.5) * 2;
            b.position.set(-1.1 - explodeP * 0.95 + Math.sin(f * 14) * 0.45, U.lerp(2.2, -1.8, f), -0.2);
            b.material.color.setHex(0x38bdf8);
          }
        });

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(1.25, -2.1, -0.3), dx: 110, dy: 90 },
            { pos: new THREE.Vector3(1.9 + explodeP * 0.8, 0.8, -1.0), dx: 100, dy: -90 },
            { pos: new THREE.Vector3(0.0, 2.5, -0.3), dx: 0, dy: -120 },
            { pos: new THREE.Vector3(-1.1 - explodeP * 0.8, 0.8, 0), dx: -115, dy: -85 },
            { pos: new THREE.Vector3(1.9, 1.5, -0.8), dx: 95, dy: -95 },
            { pos: new THREE.Vector3(-1.1, -0.5, 0), dx: -115, dy: 75 }
          ])
        };
      }
    };
  };

  // --------------------------------------------------------------------------
  // 09. DISC BRAKE (Disk Fren — Car Tire/Wheel Rim + Ventilated Steel Rotor + Red Hydraulic Caliper + Glowing Pads!)
  // --------------------------------------------------------------------------
  B.disc_brake = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["ÇELİK FREN DİSKİ", "FREN KALİPERİ", "HİDROLİK PİSTON", "BALATALAR", "FREN HİDROLİĞİ", "ISI ENERJİSİ"];

    // Context: Outer Car Tire + Alloy Spokes (fades X-Ray during fly-in!)
    const tireMat = M.rubber(0x161922); tireMat.transparent = true;
    const tire = new THREE.Mesh(new THREE.TorusGeometry(3.25, 0.72, 24, 48), tireMat);
    tire.position.set(0, 0.6, 0); root.add(tire);

    // Ventilated Cast-Iron Brake Rotor
    const rotorGrp = new THREE.Group();
    rotorGrp.position.set(0, 0.6, 0);
    const rotorMat = new THREE.MeshStandardMaterial({ color: 0xb4bec9, metalness: 0.88, roughness: 0.25, emissive: 0x000000, emissiveIntensity: 0 });
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(2.15, 2.15, 0.28, 48), rotorMat);
    disc.rotation.x = Math.PI / 2;
    const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.75, 0.82, 0.55, 32), M.darkSteel());
    hub.rotation.x = Math.PI / 2;
    rotorGrp.add(disc, hub);
    // Drilled cooling holes around rotor face
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      const hole = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 0.32, 12), M.matteDark(0x0f172a));
      hole.rotation.x = Math.PI / 2;
      hole.position.set(Math.cos(a) * 1.55, Math.sin(a) * 1.55, 0);
      rotorGrp.add(hole);
    }
    root.add(rotorGrp);

    // Red Performance Caliper + Dual Hydraulic Pistons + Friction Pads (right side of rotor)
    const calGrp = new THREE.Group();
    calGrp.position.set(1.85, 0.6, 0);
    const calMat = M.paint(0xdc2626);
    const calBody = new THREE.Mesh(new THREE.BoxGeometry(1.15, 2.1, 1.35), calMat);
    calGrp.add(calBody);
    const padF = new THREE.Mesh(new THREE.BoxGeometry(0.85, 1.5, 0.22), M.gold());
    const padB = new THREE.Mesh(new THREE.BoxGeometry(0.85, 1.5, 0.22), M.gold());
    const pistonF = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.45, 24), M.chrome());
    pistonF.rotation.x = Math.PI / 2;
    calGrp.add(padF, padB, pistonF);
    root.add(calGrp);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, twistP, contextSolid } = st;
        tireMat.opacity = U.lerp(0.14, 1.0, contextSolid);
        calMat.opacity = U.lerp(0.22, 0.98, 1 - cutP * 0.78);
        calGrp.position.x = 1.85 + explodeP * 1.25;

        // Braking clamp: pads squeeze tight during mech2 & aha, rotor decelerates & glows orange-hot!
        const clampAmt = U.clamp((mech2P + ahaP) * (1 - failP));
        padF.position.z = U.lerp(0.38, 0.19, clampAmt) + explodeP * 0.45;
        padB.position.z = U.lerp(-0.38, -0.19, clampAmt) - explodeP * 0.45;
        pistonF.position.z = padF.position.z + 0.34;

        const spinSpeed = U.lerp(4.8, 0.15, U.clamp(ahaP * 1.2));
        rotorGrp.rotation.z = -t * spinSpeed;
        tire.rotation.z = -t * spinSpeed;

        // Heat glow on disc!
        rotorMat.emissive.setHex(0xf97316);
        rotorMat.emissiveIntensity = U.clamp(ahaP * 0.65 + twistP * 0.85);

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(-1.3, 1.5, 0), dx: -85, dy: -110 },
            { pos: new THREE.Vector3(2.0 + explodeP * 1.1, 1.5, 0.4), dx: 75, dy: -115 },
            { pos: new THREE.Vector3(1.8, 0.6, 0.7), dx: 110, dy: 45 },
            { pos: new THREE.Vector3(1.7, 0.1, 0.4), dx: -115, dy: 95 },
            { pos: new THREE.Vector3(2.1, -0.4, 0.5), dx: 95, dy: 95 },
            { pos: new THREE.Vector3(0.2, 1.6, 0.2), dx: -65, dy: -125 }
          ])
        };
      }
    };
  };

  // --------------------------------------------------------------------------
  // 10. SEATBELT RETRACTOR (Emniyet Kemeri — Car B-Pillar + Ratchet Spool + Weighted Steel Pendulum + Pawl!)
  // --------------------------------------------------------------------------
  B.seatbelt = function (root, ep, U) {
    const M = U.mats, G = U.geo;
    const badges = ep.badges || ["SARIM MAKARASI", "DİŞLİ ÇARK", "AĞIRLIKLI SARKAÇ", "KİLİT MANDALI", "SERBEST DÖNÜŞ", "KİLİTLİ"];

    // Context: Car B-Pillar trim housing + diagonal black webbing strap!
    const pillarMat = M.matteDark(0x1f2633);
    const pillar = new THREE.Mesh(new THREE.BoxGeometry(3.2, 7.2, 2.2), pillarMat);
    pillar.position.set(0, 0.4, -0.9); root.add(pillar);
    const strap = new THREE.Mesh(new THREE.BoxGeometry(0.92, 5.2, 0.08), M.rubber(0x11151d));
    strap.position.set(-1.35, 2.6, 0.2); strap.rotation.z = 0.22; root.add(strap);

    // Main Spool + Ratchet Gear Wheel
    const spoolGrp = new THREE.Group();
    spoolGrp.position.set(0, 0.85, 0.25);
    const spoolDrum = new THREE.Mesh(new THREE.CylinderGeometry(1.15, 1.15, 0.85, 36), M.darkSteel());
    spoolDrum.rotation.x = Math.PI / 2;
    const ratchet = new THREE.Mesh(G.makeGear(1.55, 16, 0.34, 0.45), M.steel());
    ratchet.position.z = 0.55;
    spoolGrp.add(spoolDrum, ratchet);
    root.add(spoolGrp);

    // Weighted Brass Pendulum hanging right below spool!
    const pendPivot = new THREE.Group();
    pendPivot.position.set(0, -1.15, 0.55);
    const pendRod = new THREE.Mesh(new THREE.CylinderGeometry(0.08, 0.08, 1.1, 16), M.chrome());
    pendRod.position.y = -0.55;
    const pendWeight = new THREE.Mesh(new THREE.SphereGeometry(0.46, 24, 20), M.gold());
    pendWeight.position.y = -1.15;
    pendPivot.add(pendRod, pendWeight);
    root.add(pendPivot);

    // Steel Locking Pawl pivoting up into ratchet teeth!
    const pawlPivot = new THREE.Group();
    pawlPivot.position.set(1.25, -0.75, 0.58);
    const pawlMat = M.paint(0xef4444);
    const pawlArm = new THREE.Mesh(new THREE.BoxGeometry(1.45, 0.28, 0.28), pawlMat);
    pawlArm.position.x = -0.65;
    pawlPivot.add(pawlArm);
    root.add(pawlPivot);

    return {
      update(st) {
        const { t, cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        pillarMat.opacity = U.lerp(0.14, 0.96, contextSolid);
        spoolGrp.position.y = 0.85 + explodeP * 0.95;
        pendPivot.position.y = -1.15 - explodeP * 0.65;

        // Smooth free spin on mech1 -> Sudden crash tilt on mech2/fail/aha locking pawl into teeth!
        const crashTilt = U.clamp(mech2P * 0.85 + failP + ahaP);
        pendPivot.rotation.z = U.lerp(0.0, 0.62, crashTilt);
        pawlPivot.rotation.z = U.lerp(0.12, -0.58, U.smoothstep(0.25, 0.8, crashTilt));
        pawlMat.color.setHex(crashTilt > 0.45 ? 0xef4444 : 0x22c55e);

        // Spool turns smoothly when unlocked, locks DEAD when crashTilt > 0.5!
        if (crashTilt < 0.45) {
          spoolGrp.rotation.z = -t * 1.8;
          strap.position.y = 2.6 + Math.sin(t * 2.5) * 0.35;
        } else {
          spoolGrp.rotation.z = -1.2 + Math.sin(t * 50) * 0.03 * failP;
        }

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(-0.8, 1.5 + explodeP * 0.8, 0.4), dx: -100, dy: -110 },
            { pos: new THREE.Vector3(1.1, 1.4 + explodeP * 0.8, 0.6), dx: 110, dy: -105 },
            { pos: new THREE.Vector3(0, -2.0 - explodeP * 0.5, 0.6), dx: -115, dy: 80 },
            { pos: new THREE.Vector3(0.7, -0.6, 0.6), dx: 120, dy: 70 },
            { pos: new THREE.Vector3(0.4, -0.1, 0.6), dx: 115, dy: -90 },
            { pos: new THREE.Vector3(0.4, 0.0, 0.6), dx: 115, dy: -115 }
          ])
        };
      }
    };
  };

  // --------------------------------------------------------------------------
  // 11. AIRBAG (Hava Yastığı — Steering Wheel Hub + Accelerometer Ball + Igniter Spark + 30ms Inflating Nylon Bag!)
  // --------------------------------------------------------------------------
  B.airbag = function (root, ep, U) {
    const M = U.mats;
    const badges = ep.badges || ["İVME SENSÖRÜ", "ATEŞLEYİCİ", "KATI KİMYASAL", "AZOT GAZI", "NAYLON YASTIK", "TAHLİYE DELİKLERİ"];

    // Context: Car Steering Wheel Rim + Spokes
    const wheelGrp = new THREE.Group();
    wheelGrp.position.set(0, 0.4, -0.8);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(2.75, 0.24, 18, 48), M.rubber(0x181c26));
    const spokeL = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.42, 0.25), M.matteDark(0x273042));
    spokeL.position.x = -1.4;
    const spokeR = new THREE.Mesh(new THREE.BoxGeometry(2.2, 0.42, 0.25), M.matteDark(0x273042));
    spokeR.position.x = 1.4;
    const hubMat = M.matteDark(0x1f2735);
    const hubCover = new THREE.Mesh(new THREE.CylinderGeometry(1.25, 1.35, 0.55, 36), hubMat);
    hubCover.rotation.x = Math.PI / 2; hubCover.position.z = 0.35;
    wheelGrp.add(rim, spokeL, spokeR, hubCover);
    root.add(wheelGrp);

    // Accelerometer Tube + Steel Ball (bottom)
    const sensGrp = new THREE.Group();
    sensGrp.position.set(0, -1.55, 0.3);
    const sensTube = new THREE.Mesh(new THREE.CylinderGeometry(0.24, 0.24, 1.6, 20), M.glass(0x93c5fd, 0.38));
    sensTube.rotation.z = Math.PI / 2;
    const sensBall = new THREE.Mesh(new THREE.SphereGeometry(0.20, 20, 20), M.chrome());
    sensGrp.add(sensTube, sensBall);
    root.add(sensGrp);

    // Inflator Canister + Solid Pellets + Igniter Spark
    const canGrp = new THREE.Group();
    canGrp.position.set(0, 0.4, -0.35);
    const canister = new THREE.Mesh(new THREE.CylinderGeometry(0.82, 0.82, 0.55, 32), M.steel());
    canister.rotation.x = Math.PI / 2;
    const sparkMat = M.glow(0xfacc15, 0);
    const spark = new THREE.Mesh(new THREE.SphereGeometry(0.55, 16, 16), sparkMat);
    canGrp.add(canister, spark);
    root.add(canGrp);

    // Inflating White Nylon Airbag Cushion + Rear Venting Gas Cloud
    const bagMat = M.ceramic(0xf8fafc);
    const airbag = new THREE.Mesh(new THREE.SphereGeometry(2.05, 32, 24), bagMat);
    airbag.position.set(0, 0.4, 0.8);
    airbag.scale.set(0.12, 0.12, 0.08);
    root.add(airbag);

    return {
      update(st) {
        const { cutP, explodeP, mech1P, mech2P, failP, ahaP, contextSolid } = st;
        hubMat.opacity = U.lerp(0.14, 1.0, contextSolid);
        hubCover.position.z = 0.35 + cutP * 0.95;

        sensGrp.position.y = -1.55 - explodeP * 0.65;
        canGrp.position.z = -0.35 + explodeP * 0.85;

        // Impact ball snaps right -> spark ignites -> airbag explodes open in 30ms -> vents smoothly on ahaP!
        sensBall.position.x = U.lerp(-0.55, 0.55, U.easeOutCubic(mech1P));
        sparkMat.opacity = Math.sin(U.clamp(mech2P * 2.5) * Math.PI) * 0.95;

        const inflate = U.easeOutBack(U.clamp(mech2P * 1.4));
        const vent = ahaP * 0.28;
        const sc = U.lerp(0.14, 1.08 - vent, Math.max(inflate, failP, ahaP));
        airbag.scale.set(sc, sc * 0.92, sc * 0.72);
        airbag.position.z = U.lerp(0.35, 1.65, sc);
        bagMat.opacity = U.lerp(0.95, 0.72, cutP * 0.4);

        return {
          callouts: makeStandardCallouts(st, badges, [
            { pos: new THREE.Vector3(0, -1.55 - explodeP * 0.5, 0.3), dx: -115, dy: 95 },
            { pos: new THREE.Vector3(0, 0.4, 0.1), dx: 120, dy: -115 },
            { pos: new THREE.Vector3(-0.7, 0.6, 0.0), dx: -120, dy: -110 },
            { pos: new THREE.Vector3(0, 0.5, 1.4), dx: 110, dy: -90 },
            { pos: new THREE.Vector3(0, 1.4, 1.8), dx: -105, dy: -110 },
            { pos: new THREE.Vector3(1.5, 0.3, 0.8), dx: 115, dy: 75 }
          ])
        };
      }
    };
  };
})();
