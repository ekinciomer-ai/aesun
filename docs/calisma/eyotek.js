/* Ders Çalışma · Eyotek aktarıcı.
   Eyotek veli sayfasında (viafen.eyotek.com) çalışır: giriş yapılmış oturumla okulun kendi sayfalarını okur,
   sınav sonuçlarını, soru konularını, ödev, etüt ve yoklama özetini toplar; "Portala gönder" ile
   Ders Çalışma sayfasına (portal.aksarayenerji.net) aktarır. Portal veriyi şifreleyip sunucuya kaydeder.
   Hiçbir şey değiştirmez, mesaj açmaz, şifre ya da anahtar içermez. */
(function () {
  'use strict';
  if (window.__aeEyotek) { window.__aeEyotek.goster(); return; }
  var PORTAL = 'https://portal.aksarayenerji.net', HEDEF = PORTAL + '/calisma/#eyotek-al', B = '/v1/Pages/Student/';
  var kutu = document.createElement('div');
  kutu.id = 'aeEyotek';
  kutu.setAttribute('style', 'position:fixed;z-index:2147483647;right:16px;bottom:16px;width:340px;max-width:calc(100vw - 32px);background:#1b2a6b;color:#fff;font:15px/1.45 system-ui,sans-serif;border-radius:16px;box-shadow:0 10px 40px rgba(0,0,0,.35);padding:16px');
  kutu.innerHTML = '<b style="font-size:17px">📚 Ders Çalışma · Eyotek aktarımı</b><div id="aeDurum" style="margin:10px 0;max-height:220px;overflow:auto"></div>' +
    '<button id="aeGonder" type="button" disabled style="width:100%;padding:12px;border:0;border-radius:12px;background:#e4572e;color:#fff;font:600 16px system-ui;cursor:pointer;opacity:.5">Toplanıyor…</button>' +
    '<div id="aeCanli" style="margin-top:8px;font-size:13px;opacity:.85">● Oturum açık tutuluyor. Bu sekmeyi kapatma.</div>' +
    '<button id="aeKapat" type="button" style="margin-top:8px;width:100%;padding:8px;border:0;border-radius:10px;background:#ffffff22;color:#fff;cursor:pointer">Kapat</button>';
  document.body.appendChild(kutu);
  var durum = kutu.querySelector('#aeDurum'), btn = kutu.querySelector('#aeGonder');
  // Oturumu açık tut: bu sekme açık kaldıkça okulun kendi sayfası 8 dakikada bir yenilenir, Eyotek oturumu kapanmaz
  var canli = setInterval(function () {
    fetch(B + 'parent', { credentials: 'same-origin', cache: 'no-store' }).then(function (r) { return r.text(); })
      .then(function (t) { var s = kutu.querySelector('#aeCanli'); if (s) s.textContent = /TxtPassword/.test(t) ? '⚠ Eyotek oturumu kapandı; yeniden giriş gerekli.' : '● Oturum açık tutuluyor (son kontrol ' + new Date().toLocaleTimeString('tr', { hour: '2-digit', minute: '2-digit' }) + '). Bu sekmeyi kapatma.'; })
      .catch(function () { });
  }, 8 * 60 * 1000);
  kutu.querySelector('#aeKapat').onclick = function () { clearInterval(canli); kutu.remove(); window.__aeEyotek = null; };
  window.__aeEyotek = { goster: function () { document.body.appendChild(kutu); } };
  function yaz(s) { var p = document.createElement('div'); p.textContent = s; durum.appendChild(p); durum.scrollTop = 1e6; }

  if (location.hostname !== 'viafen.eyotek.com' || !/\/v1\/Pages\/Student\//.test(location.pathname)) {
    yaz('Önce Eyotek veli sayfasına giriş yap, sonra bu düğmeye tekrar bas.'); btn.textContent = 'Eyotek açık değil'; return;
  }
  var txt = function (e) { return e ? e.textContent.replace(/\s+/g, ' ').trim() : ''; };
  var sayi = function (s) { var n = parseFloat(String(s || '').replace(/\./g, '').replace(',', '.')); return isNaN(n) ? null : n; };
  var bekle = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };
  async function al(s) {
    var r = await fetch(B + s, { credentials: 'same-origin', cache: 'no-store' });
    if (!r.ok) throw new Error(s + ' açılamadı (' + r.status + ')');
    var d = new DOMParser().parseFromString(await r.text(), 'text/html');
    if (d.getElementById('TxtPassword')) throw new Error('Eyotek oturumu kapanmış; yeniden giriş yap');
    return d;
  }
  async function geriGonder(s, d, hedef) {   // ASP.NET düğmesi: sayfanın kendi formu ile aynı istek
    var fd = new URLSearchParams(new FormData(d.forms[0]));
    fd.set('__EVENTTARGET', hedef); fd.set('__EVENTARGUMENT', '');
    var r = await fetch(B + s, { method: 'POST', body: fd, credentials: 'same-origin', headers: { 'Content-Type': 'application/x-www-form-urlencoded' } });
    return new DOMParser().parseFromString(await r.text(), 'text/html');
  }
  function satirlar(d, id) {
    var t = d.getElementById(id); if (!t) return [];
    return Array.prototype.filter.call(t.rows, function (r) { return !r.querySelector('th') && !r.querySelector('table') && r.cells.length > 2; })
      .map(function (r) { return Array.prototype.map.call(r.cells, txt); })
      .filter(function (c) { return !/Kayıt bulunamadı/i.test(c.join(' ')); });
  }
  function detayOku(d, s) {
    var dersler = [], gor = {};
    satirlar(d, 'ComponentTestDetail1_GridView1').forEach(function (c) {
      var ad = c[0].replace(/^(TYT|AYT|YKS|LGS)_/, '');
      if (gor[ad]) return; gor[ad] = 1;
      dersler.push({ ders: ad, soru: sayi(c[1]), d: sayi(c[2]), y: sayi(c[3]), b: sayi(c[4]), net: sayi(c[5]) });
    });
    var ort = {};
    satirlar(d, 'ComponentTestDetail1_GridView2').forEach(function (c) { var ad = c[0].replace(/^(TYT|AYT|YKS|LGS)_/, ''); if (c[c.length - 1]) ort[ad] = sayi(c[c.length - 1]); });
    dersler.forEach(function (x) { if (ort[x.ders] != null) x.sinifOrt = ort[x.ders]; });
    var T = txt(d.body), m;
    var top = dersler.filter(function (x) { return /^Toplam$/i.test(x.ders); })[0] || null;
    s.dersler = dersler.filter(function (x) { return !/^Toplam$/i.test(x.ders); });
    if (top) { s.net = top.net; s.yanlis = top.y; s.bos = top.b; s.dogru = top.d; }
    if ((m = T.match(/(TYT|AYT|YKS|LGS)\s*:\s*([\d.,]+)/))) s.puan = sayi(m[2]);
    if ((m = T.match(/Genel Ortalama\s*:\s*([\d.,]+)/))) s.genelOrt = sayi(m[1]);
    if ((m = T.match(/Yüzdelik Dilim\s*:\s*%?\s*([\d.,]+)/))) s.dilim = sayi(m[1]);
    if ((m = T.match(/Sınıf Sıra\s*(\d+)/))) s.sinifSira = +m[1];
    if ((m = T.match(/Katılan Öğrenci Sayısı.*?Sınıf\s*(\d+)/))) s.sinifKisi = +m[1];
    var yk = {}, sorular = [];
    Array.prototype.forEach.call(d.querySelectorAll('table[id*="RptQuestionAnalysis_GrdQuestions"]'), function (t) {
      var pn = t.closest('.panel'), ders = txt(pn && pn.querySelector('.panel-heading'));
      ders = ders.replace(/^(TYT|AYT|YKS|LGS)_/, '') || 'Ders';
      Array.prototype.forEach.call(t.rows, function (r) {
        if (r.querySelector('th') || r.cells.length < 4) return;
        var c = Array.prototype.map.call(r.cells, txt), anah = c[2], cev = c[3];
        if (!anah || anah === cev) return;
        var drm = cev ? 'Y' : 'B', konu = c[1] || '(konu yazılmamış)';
        sorular.push({ ders: ders, no: +c[0] || c[0], konu: c[1] || '', durum: drm });
        var k = ders + '|' + konu; yk[k] = yk[k] || { ders: ders, konu: konu, adet: 0, y: 0, b: 0 }; yk[k].adet++; yk[k][drm === 'Y' ? 'y' : 'b']++;
      });
    });
    s.sorular = sorular;
    s.yanlisKonular = Object.keys(yk).map(function (k) { return yk[k]; }).sort(function (a, b) { return b.adet - a.adet; });
    return s;
  }
  var V = { kaynak: 'eyotek', surum: 1 };
  window.__aeEyotek.V = V;
  (async function () {
    try {
      V.ogrAd = txt(document.querySelector('.profile-usertitle-name')) || txt(document.querySelector('.username'));
      yaz('Öğrenci: ' + (V.ogrAd || '?'));
      // sınavlar
      var sd = await al('parent-test'), liste = [];
      var t = sd.getElementById('ComponentTest1_GridView2');
      if (t) Array.prototype.forEach.call(t.rows, function (r) {
        var a = r.querySelector('a[href*="__doPostBack"]'); if (!a || r.cells.length < 4) return;
        var h = (a.getAttribute('href') || '').match(/__doPostBack\('([^']+)'/); if (!h) return;
        liste.push({ kod: txt(r.cells[0]), tur: txt(r.cells[1]), ad: txt(r.cells[2]), tarih: txt(r.cells[3]), _h: h[1] });
      });
      yaz(liste.length + ' sınav bulundu, sonuçlar okunuyor…');
      V.denemeler = [];
      for (var i = 0; i < liste.length; i++) {
        var s = liste[i], dd;
        try { dd = await geriGonder('parent-test', await al('parent-test'), s._h); delete s._h; V.denemeler.push(detayOku(dd, s)); }
        catch (e) { delete s._h; s.hata = String(e.message || e); V.denemeler.push(s); }
        btn.textContent = 'Toplanıyor… ' + (i + 1) + '/' + liste.length;
        await bekle(400);
      }
      V.denemeler.sort(function (a, b) { var f = function (x) { var p = (x.tarih || '').split('.'); return p[2] + p[1] + p[0]; }; return f(a) < f(b) ? -1 : 1; });
      // ödevler (aktif + yapılmayanlar)
      var od = await al('parent-homework'), od1 = satirlar(od, 'GridView1').concat(satirlar(od, 'GridView3')), go = {};
      V.odevler = od1.filter(function (c) { var k = c.join('|'); if (go[k]) return false; go[k] = 1; return true; })
        .map(function (c) { return { tur: c[0], ders: c[1], konu: c[2], aciklama: c[3], tarih: c[4], kontrolTarihi: c[5], durum: c[7] }; });
      yaz(V.odevler.length + ' aktif ödev');
      // etüt
      var et = await al('parent-individual-lesson');
      V.etut = satirlar(et, 'GrdYapildi').map(function (c) { return { tarih: c[0], saat: c[1], ders: c[4], konu: c[5], durum: c[8] || 'Yapıldı' }; })
        .concat(satirlar(et, 'GrdOgrenciGelmedi').map(function (c) { return { tarih: c[0], saat: c[1], ders: c[4], konu: c[5], durum: 'Öğrenci gelmedi' }; }))
        .concat(satirlar(et, 'GrdAktif').map(function (c) { return { tarih: c[0], saat: c[1], ders: c[4], konu: c[5], durum: 'Aktif' }; }));
      yaz(V.etut.length + ' etüt kaydı');
      // yoklama: okulun kendi özeti (ders saati) + son kayıtlar
      var yo = await al('parent-attendance'), oz = [];
      try { oz = JSON.parse((yo.getElementById('hddnChart') || {}).value || '[]'); } catch (e) { }
      var sec = function (k) { var x = oz.filter(function (o) { return o.Status === k; })[0]; return x ? +x.Count : 0; };
      V.devamsizlik = { gelmediSaat: sec('Gelmedi'), izinliSaat: sec('İzinli'), raporluSaat: sec('Raporlu'), gecSaat: sec('Geç Kaldı'),
        son: satirlar(yo, 'GrdGelmedi').map(function (c) { return { tarih: c[0], saat: c[2], ders: c[3], durum: c[4] }; }) };
      yaz('Devamsızlık: ' + V.devamsizlik.gelmediSaat + ' ders saati gelmedi, ' + V.devamsizlik.izinliSaat + ' izinli');
      V.toplandi = Date.now();
      btn.disabled = false; btn.style.opacity = 1; btn.textContent = 'Portala gönder';
      yaz('Hazır. "Portala gönder"e bas.');
    } catch (e) { yaz('Hata: ' + (e.message || e)); btn.textContent = 'Toplanamadı'; }
  })();
  btn.onclick = function () {
    if (!V.toplandi) return;
    var w = window.open(HEDEF, 'aeDersCalisma');
    if (!w) { yaz('Açılır pencere engellendi; tarayıcının adres çubuğundan izin ver ve tekrar bas.'); return; }
    btn.disabled = true; btn.textContent = 'Gönderiliyor…'; yaz('Ders Çalışma açılıyor…');
    var bitti = false;
    function dinle(ev) {
      if (ev.origin !== PORTAL || !ev.data) return;
      if (ev.data.tip === 'portal-hazir') w.postMessage({ tip: 'eyotek-veri', veri: V }, PORTAL);
      if (ev.data.tip === 'eyotek-tamam') { bitti = true; yaz('✓ Kaydedildi: ' + ev.data.ad + ' (' + ev.data.ozet + ')'); btn.textContent = 'Kaydedildi ✓'; window.removeEventListener('message', dinle); }
      if (ev.data.tip === 'eyotek-hata') { bitti = true; yaz('Kaydedilemedi: ' + ev.data.hata); btn.disabled = false; btn.textContent = 'Tekrar dene'; window.removeEventListener('message', dinle); }
    }
    window.addEventListener('message', dinle);
    setTimeout(function () { if (!bitti) { yaz('Portal henüz yanıt vermedi (sunucu yavaş olabilir); bekliyorum…'); btn.disabled = false; btn.textContent = 'Tekrar dene (bekliyor)'; } }, 180000);
  };
})();
