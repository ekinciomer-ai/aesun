/* EÇED + EPDK enerji projeleri katmanı (Kapasite Paneli eklentisi).
 * Ana sayfadan bağımsız çalışır: kendi düğmelerini ekler, kendi katmanını çizer.
 * Veri: eced_projeler.json (konum = ilçe merkezi, yaklaşık). Hata olursa sessizce devre dışı kalır. */
(function () {
  'use strict';
  var RENK = { GES: '#FACC15', RES: '#38BDF8', HES: '#3B82F6', Termik: '#6B7280', 'Biyokütle': '#84CC16', JES: '#F97316', Kojenerasyon: '#A855F7' };
  var VERI = null, KAT = null, ACIK = { eced: false, epdk: false }, yukleniyor = false;
  var FILTRE = { tur: '', min: 0, durum: 'hepsi' };

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function mw(v) { return v == null ? '—' : (Math.round(v * 100) / 100).toLocaleString('tr-TR') + ' MWe'; }
  function yaricap(v) { return v ? Math.min(18, 3 + Math.sqrt(v) * 0.9) : 3; }

  function harita() { return window.AE_KAPASITE_MAP || null; }

  function veriAl(cb) {
    if (VERI) return cb();
    if (yukleniyor) return;
    yukleniyor = true; durumYaz('Yükleniyor…');
    fetch('eced_projeler.json', { cache: 'no-store' }).then(function (r) { return r.ok ? r.json() : null; })
      .then(function (j) { yukleniyor = false; if (!j) { durumYaz('Veri alınamadı'); return; } VERI = j; turDoldur(); cb(); })
      .catch(function () { yukleniyor = false; durumYaz('Veri alınamadı'); });
  }

  function ciz() {
    var M = harita(); if (!M) return;
    if (!KAT) KAT = L.layerGroup().addTo(M);
    KAT.clearLayers();
    if (!VERI || (!ACIK.eced && !ACIK.epdk)) { durumYaz(''); return; }
    var n = 0, top = 0;
    if (ACIK.eced) VERI.eced.forEach(function (r) {
      // tur,mwe,mwh,il,ilce,proje,sahip,tarih,ced,lat,lon
      if (FILTRE.tur && r[0] !== FILTRE.tur) return;
      if (FILTRE.min && !(r[1] >= FILTRE.min)) return;
      var c = RENK[r[0]] || '#94A3B8';
      L.circleMarker([r[9], r[10]], { radius: yaricap(r[1]), color: '#111827', weight: 1, fillColor: c, fillOpacity: 0.85 })
        .bindTooltip(esc(r[0]) + ' · ' + mw(r[1]) + ' · ' + esc(r[3]) + '/' + esc(r[4]))
        .bindPopup('<b>' + esc(r[5]) + '</b><br>' + esc(r[0]) + ' · <b>' + mw(r[1]) + '</b>' + (r[2] ? ' · Depolama ' + esc(r[2]) + ' MWh' : '') +
          '<br>📍 ' + esc(r[3]) + ' / ' + esc(r[4]) + ' <small>(ilçe merkezi, yaklaşık)</small><br>Sahip: ' + esc(r[6]) +
          '<br>ÇED: ' + esc(r[7]) + ' · ' + esc(r[8]) + '<br><small>Kaynak: EÇED</small>', { maxWidth: 340 })
        .addTo(KAT);
      n++; top += r[1] || 0;
    });
    if (ACIK.epdk) VERI.epdk.forEach(function (r) {
      // tur,mwe,il,ilce,tesis,sirket,durum,no,bas,bit,lat,lon
      if (FILTRE.tur && r[0] !== FILTRE.tur) return;
      if (FILTRE.min && !(r[1] >= FILTRE.min)) return;
      var yur = r[6] === 'Yürürlükte';
      if (FILTRE.durum === 'yururlukte' && !yur) return;
      var c = RENK[r[0]] || '#94A3B8';
      L.circleMarker([r[10], r[11]], { radius: yaricap(r[1]), color: c, weight: 2, dashArray: yur ? null : '3,3', fillColor: c, fillOpacity: yur ? 0.6 : 0.12 })
        .bindTooltip('EPDK · ' + esc(r[0]) + ' · ' + mw(r[1]) + ' · ' + esc(r[6]))
        .bindPopup('<b>' + esc(r[4]) + '</b><br>' + esc(r[0]) + ' · <b>' + mw(r[1]) + '</b><br>📍 ' + esc(r[2]) + ' / ' + esc(r[3] || '—') +
          ' <small>(yaklaşık)</small><br>Şirket: ' + esc(r[5]) + '<br>Ön lisans: ' + esc(r[7]) + ' · ' + esc(r[6]) +
          '<br>' + esc(r[8]) + ' – ' + esc(r[9]) + '<br><small>Kaynak: EPDK ön lisans</small>', { maxWidth: 340 })
        .addTo(KAT);
      n++; top += r[1] || 0;
    });
    durumYaz(n.toLocaleString('tr-TR') + ' proje · ' + Math.round(top).toLocaleString('tr-TR') + ' MWe');
  }

  var KUTU = null;
  function durumYaz(t) { var s = document.getElementById('ecedKatDurum'); if (s) s.textContent = t; }
  function turDoldur() {
    var s = document.getElementById('ecedKatTur'); if (!s || !VERI) return;
    var say = {};
    VERI.eced.forEach(function (r) { say[r[0]] = (say[r[0]] || 0) + 1; });
    VERI.epdk.forEach(function (r) { say[r[0]] = (say[r[0]] || 0) + 1; });
    s.innerHTML = '<option value="">Tüm türler</option>' + Object.keys(say).sort().map(function (k) {
      return '<option value="' + esc(k) + '">' + esc(k) + ' (' + say[k] + ')</option>';
    }).join('');
  }
  function dugme(id, metin, pill) {
    var b = document.createElement('button');
    b.type = 'button'; b.id = id; b.className = 'k-btn shb-katman-btn'; b.setAttribute('aria-pressed', 'false');
    b.innerHTML = '<span class="k-dot"></span><span class="k-etiket-metin">' + metin + '</span><span class="k-kaynak-pill">' + pill + '</span>';
    return b;
  }
  function senkron() {
    ['eced', 'epdk'].forEach(function (k) {
      var b = document.getElementById(k === 'eced' ? 'btnEcedKat' : 'btnEpdkKat');
      if (b) { b.classList.toggle('on', ACIK[k]); b.setAttribute('aria-pressed', ACIK[k] ? 'true' : 'false'); }
    });
    if (KUTU) KUTU.hidden = !(ACIK.eced || ACIK.epdk);
  }
  function arayuz() {
    var ref = document.querySelector('button[data-kat="osmSantral"]');
    var liste = ref ? ref.parentNode : null;
    if (!liste) return false;
    var b1 = dugme('btnEcedKat', '📋 EÇED Enerji Projeleri', 'ÇED'), b2 = dugme('btnEpdkKat', '🏛️ EPDK Ön Lisanslar', 'EPDK');
    liste.appendChild(b1); liste.appendChild(b2);
    KUTU = document.createElement('div'); KUTU.hidden = true;
    KUTU.style.cssText = 'display:flex;flex-direction:column;gap:6px;padding:6px 2px;font-size:11.5px';
    KUTU.innerHTML = '<select id="ecedKatTur" style="padding:4px;border-radius:6px"><option value="">Tüm türler</option></select>' +
      '<label>En az <input id="ecedKatMin" type="number" min="0" step="1" value="0" style="width:70px;padding:3px;border-radius:6px"> MWe</label>' +
      '<select id="ecedKatDurumSec" style="padding:4px;border-radius:6px"><option value="hepsi">EPDK: tüm kayıtlar</option><option value="yururlukte">EPDK: yalnız yürürlükte</option></select>' +
      '<span id="ecedKatDurum" style="opacity:.8"></span>' +
      '<span style="opacity:.7">Dolu daire: EÇED / yürürlükte · Kesikli: sona ermiş ön lisans · Boyut: güç</span>';
    liste.appendChild(KUTU);
    function tik(k) { return function () { ACIK[k] = !ACIK[k]; senkron(); if (ACIK[k]) veriAl(ciz); else ciz(); }; }
    b1.addEventListener('click', tik('eced')); b2.addEventListener('click', tik('epdk'));
    document.getElementById('ecedKatTur').addEventListener('change', function (e) { FILTRE.tur = e.target.value; ciz(); });
    document.getElementById('ecedKatMin').addEventListener('input', function (e) { FILTRE.min = parseFloat(e.target.value) || 0; ciz(); });
    document.getElementById('ecedKatDurumSec').addEventListener('change', function (e) { FILTRE.durum = e.target.value; ciz(); });
    return true;
  }

  var deneme = 0;
  (function bekle() {
    try { if (window.L && harita() && arayuz()) return; } catch (e) { return; }
    if (++deneme < 60) setTimeout(bekle, 500);
  })();
})();
