/* Gelateria Fassi — presentazione: il nastro del logo come filo della pagina (copiato dalla home, redesign-storia-prodotti/sorgenti/home.js).
   Un solo nastro scende per tutta la pagina e avvolge gli elementi segnati con data-avvolgi:
   passa davanti (diritto arancio, con la scritta) e dietro (rovescio scuro, come nel logo).
   Due canvas fissi: uno sotto i contenuti, uno sopra. Il nastro si srotola mentre si scorre,
   la scritta scorre con la pagina, la velocità dello scorrimento lo fa ondeggiare e girare.
   data-avvolgi="f- .2 .5 | b .5 .85": passaggi, ognuno davanti/dietro (f/b, con «-» si vede il rovescio)
   e l'altezza d'ingresso e d'uscita, in frazioni dell'elemento o in px dal suo bordo alto. Con «riduci movimento» non ondeggia. */
(function () {
  'use strict';
  var d = document, w = window;
  var FRONTE = [236, 102, 8], RETRO = [123, 41, 0], INCHIOSTRO = '#2F2B24';
  var calmo = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TESTO = 'IL SOLITO, DAL 1880 · PALAZZO DEL FREDDO · ROMA · CINQUE GENERAZIONI · SANPIETRINO · TELEGELATO · ';

  var dietro, davanti, cb, cf, W = 0, H = 0, DPR = 1, L = 60;
  var X0 = [], Y0 = [], NX = [], NY = [], S = [], TH = [], Z = [], YMAX = [], n = 0;
  var t = 0, scrollV = 0, lastY = 0, mostra = 0, intro = calmo ? 1 : 0, testo = TESTO, cacheW = {}, cacheF = '';
  var px = -1e4, py = -1e4, pk = 0, pkT = 0;

  function rettangolo(el) { var r = el.getBoundingClientRect(), y = w.scrollY; return { l: r.left, r: r.right, t: r.top + y, b: r.bottom + y, w: r.width, h: r.height }; }

  /* altezza di un passaggio: frazione dell'elemento («.4») o pixel dal suo bordo alto («60px») */
  function alto(v, h) { return /px$/.test(v) ? parseFloat(v) : h * parseFloat(v); }

  /* ---------------------------------------------------------------- percorso */
  function costruisci() {
    W = d.documentElement.clientWidth; H = w.innerHeight;
    L = Math.max(40, Math.min(86, W * .055));
    var m = L * .8, pts = [];
    var els = d.querySelectorAll('[data-avvolgi]');
    /* -1 sinistra, 1 destra: se il primo passaggio è dietro, il nastro entra da destra, così il primo passaggio davanti parte da sinistra */
    var side = els[0].getAttribute('data-avvolgi').trim()[0] === 'b' ? 1 : -1;
    var r0 = rettangolo(els[0]);
    pts.push({ x: side < 0 ? -L * 3 : W + L * 3, y: r0.t + r0.h * .35, z: 'b', f: 1 });
    els.forEach(function (el) {
      var r = rettangolo(el), xs = function (s) { return s < 0 ? r.l - m : r.r + m; };
      el.getAttribute('data-avvolgi').split('|').forEach(function (p) {
        var a = p.trim().split(/\s+/), z = a[0][0], y0 = r.t + alto(a[1], r.h), y1 = r.t + alto(a[2], r.h);
        var faccia = a[0][1] === '-' ? -1 : 1;
        var s0 = z === 'f' ? -1 : side;                 /* davanti si va sempre da sinistra a destra: la scritta resta dritta */
        /* un punto d'appoggio prima e dopo, alla stessa altezza: il nastro attraversa quasi in orizzontale */
        pts.push({ x: xs(s0) + s0 * L * 1.6, y: y0 - L * .2, z: 'b', f: 1 });
        pts.push({ x: xs(s0), y: y0, z: z, f: faccia });
        pts.push({ x: (r.l + r.r) / 2, y: (y0 + y1) / 2 + Math.min(r.h * .04, 18), z: z, f: faccia });
        pts.push({ x: xs(-s0), y: y1, z: 'b', f: 1 });
        pts.push({ x: xs(-s0) - s0 * L * 1.6, y: y1 + L * .2, z: 'b', f: 1 });
        side = -s0;
      });
    });
    var piede = d.querySelector('.foot'), yf = piede ? rettangolo(piede).t : d.documentElement.scrollHeight;
    pts.push({ x: W * (side < 0 ? .3 : .7), y: yf - L * 1.2, z: 'b', f: 1 });
    pts.push({ x: side < 0 ? W + L * 3 : -L * 3, y: yf - L * 2, z: 'b', f: 1 });

    /* curva morbida per i punti, campionata ogni ~7 px */
    X0 = []; Y0 = []; Z = []; var F = [];
    for (var i = 0; i < pts.length - 1; i++) {
      var p0 = pts[Math.max(i - 1, 0)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(i + 2, pts.length - 1)];
      var k = Math.max(4, Math.ceil(Math.hypot(p2.x - p1.x, p2.y - p1.y) / 7));
      for (var j = 0; j < k; j++) {
        var f = j / k, f2 = f * f, f3 = f2 * f;
        X0.push(.5 * (2 * p1.x + (-p0.x + p2.x) * f + (2 * p0.x - 5 * p1.x + 4 * p2.x - p3.x) * f2 + (-p0.x + 3 * p1.x - 3 * p2.x + p3.x) * f3));
        Y0.push(.5 * (2 * p1.y + (-p0.y + p2.y) * f + (2 * p0.y - 5 * p1.y + 4 * p2.y - p3.y) * f2 + (-p0.y + 3 * p1.y - 3 * p2.y + p3.y) * f3));
        Z.push(p1.z); F.push(p1.f);
      }
    }
    var ul = pts[pts.length - 1]; X0.push(ul.x); Y0.push(ul.y); Z.push(ul.z); F.push(ul.f);
    n = X0.length; NX = []; NY = []; S = [0]; YMAX = [];
    for (i = 0; i < n; i++) {
      var a = Math.max(i - 1, 0), c = Math.min(i + 1, n - 1), tx = X0[c] - X0[a], ty = Y0[c] - Y0[a], mm = Math.hypot(tx, ty) || 1;
      NX[i] = -ty / mm; NY[i] = tx / mm;
      if (i) S[i] = S[i - 1] + Math.hypot(X0[i] - X0[i - 1], Y0[i] - Y0[i - 1]);
      YMAX[i] = Math.max(i ? YMAX[i - 1] : -1e9, Y0[i]);
    }
    /* torsione di base: 0 sul diritto, π sul rovescio, con un passaggio morbido (il nastro si gira e si assottiglia) */
    var R = 9; TH = [];
    for (i = 0; i < n; i++) {
      var sum = 0, cnt = 0;
      for (j = Math.max(0, i - R); j <= Math.min(n - 1, i + R); j++) { sum += F[j] < 0 ? Math.PI : 0; cnt++; }
      TH[i] = sum / cnt;
    }
    misura();
  }

  function misura() {
    DPR = Math.min(w.devicePixelRatio || 1, 2);
    [dietro, davanti].forEach(function (c) { c.width = Math.round(W * DPR); c.height = Math.round(H * DPR); c.style.width = W + 'px'; c.style.height = H + 'px'; });
    cb.setTransform(DPR, 0, 0, DPR, 0, 0); cf.setTransform(DPR, 0, 0, DPR, 0, 0); cacheF = '';
  }

  /* ---------------------------------------------------------------- disegno */
  var X = [], Y = [], T = [];
  function disegna(dt) {
    if (!n) return;
    var sy = w.scrollY, v = Math.max(-80, Math.min(80, scrollV));
    if (!calmo) t += dt;
    if (intro < 1) intro = Math.min(1, intro + dt / 2.2);
    pk += (pkT - pk) * Math.min(1, dt * 4);
    /* quanto nastro è srotolato: fino a poco sopra il fondo dello schermo */
    var lim = sy + H * .9, k = 0, lo = 0, hi = n - 1;
    while (lo < hi) { k = (lo + hi) >> 1; if (YMAX[k] < lim) lo = k + 1; else hi = k; }
    var meta = lo, ein = 1 - Math.pow(1 - intro, 3);
    if (intro < 1) meta = Math.round(meta * ein);
    mostra += (meta - mostra) * (calmo || !dt ? 1 : Math.min(1, dt * 6));
    var fine = Math.min(n - 1, Math.round(mostra));
    var amp = calmo ? 0 : 7 + Math.abs(v) * .35, gir = calmo ? 0 : .18 + Math.abs(v) * .012;

    cb.clearRect(0, 0, W, H); cf.clearRect(0, 0, W, H);
    var y0 = sy - L * 3, y1 = sy + H + L * 3;
    for (var i = 0; i <= fine; i++) {
      var s = S[i], o = amp * Math.sin(s / 210 - t * 1.3) + amp * .5 * Math.sin(s / 97 + t * .8);
      var dx = X0[i] - px, dy = Y0[i] - sy - py;
      o += pk * 30 * Math.exp(-(dx * dx + dy * dy) / 26000) * (dy > 0 ? 1 : -1);
      X[i] = X0[i] + NX[i] * o; Y[i] = Y0[i] + NY[i] * o - sy;
      T[i] = TH[i] + gir * Math.sin(s / 340 + t * .9) * (TH[i] < .1 || TH[i] > 3.04 ? 1 : 0);
    }
    for (i = 0; i < fine; i++) {
      if ((Y0[i] < y0 && Y0[i + 1] < y0) || (Y0[i] > y1 && Y0[i + 1] > y1)) continue;
      var ctx = Z[i] === 'f' ? cf : cb;
      var c0 = Math.cos(T[i]), c1 = Math.cos(T[i + 1]), h0 = L / 2 * c0, h1 = L / 2 * c1;
      var cm = (c0 + c1) / 2, col = cm >= 0 ? FRONTE : RETRO, luce = .7 + .3 * Math.abs(cm);
      var st = 'rgb(' + (col[0] * luce | 0) + ',' + (col[1] * luce | 0) + ',' + (col[2] * luce | 0) + ')';
      ctx.fillStyle = st; ctx.strokeStyle = st; ctx.lineWidth = .9;
      ctx.beginPath();
      ctx.moveTo(X[i] + NX[i] * h0, Y[i] + NY[i] * h0);
      ctx.lineTo(X[i + 1] + NX[i + 1] * h1, Y[i + 1] + NY[i + 1] * h1);
      ctx.lineTo(X[i + 1] - NX[i + 1] * h1, Y[i + 1] - NY[i + 1] * h1);
      ctx.lineTo(X[i] - NX[i] * h0, Y[i] - NY[i] * h0);
      ctx.closePath(); ctx.fill(); ctx.stroke();
    }
    /* capo del nastro tagliato a coda di rondine, come le punte del logo */
    if (fine > 3 && fine < n - 1) {
      var e = fine, ce = Math.cos(T[e]), he = L / 2 * ce, ax = X[e] - X[e - 3], ay = Y[e] - Y[e - 3], am = Math.hypot(ax, ay) || 1;
      var g = Z[e] === 'f' ? cf : cb, ccol = ce >= 0 ? FRONTE : RETRO, lu = .7 + .3 * Math.abs(ce);
      g.fillStyle = 'rgb(' + (ccol[0] * lu | 0) + ',' + (ccol[1] * lu | 0) + ',' + (ccol[2] * lu | 0) + ')';
      g.beginPath();
      g.moveTo(X[e] + NX[e] * he, Y[e] + NY[e] * he);
      g.lineTo(X[e] + ax / am * L * .55 + NX[e] * he, Y[e] + ay / am * L * .55 + NY[e] * he);
      g.lineTo(X[e] + ax / am * L * .12, Y[e] + ay / am * L * .12);
      g.lineTo(X[e] + ax / am * L * .55 - NX[e] * he, Y[e] + ay / am * L * .55 - NY[e] * he);
      g.lineTo(X[e] - NX[e] * he, Y[e] - NY[e] * he);
      g.closePath(); g.fill();
    }

    /* la scritta: scorre con la pagina, solo dove il nastro passa davanti, sul diritto e verso destra */
    var fs = L * .4;
    var font = '500 ' + fs.toFixed(1) + 'px "Bodoni Moda","Bodoni MT",Didot,serif';
    if (font !== cacheF) { cacheF = font; cacheW = {}; }
    cb.font = cf.font = font;
    var sp = fs * .16, tot = 0, q;
    for (q = 0; q < testo.length; q++) tot += cw(testo[q]) + sp;
    var off = sy * .55 + t * 26, sStart = -(((off % tot) + tot) % tot), j = 0, kq = 0;
    cb.fillStyle = cf.fillStyle = INCHIOSTRO; cb.textAlign = cf.textAlign = 'center'; cb.textBaseline = cf.textBaseline = 'middle';
    var sFine = S[fine];
    for (var ss = sStart; ss < sFine; ) {
      var ch = testo[kq % testo.length], wc = cw(ch), mid = ss + wc / 2;
      if (mid > 0 && ch !== ' ') {
        while (j < fine && S[j + 1] < mid) j++;
        if (j >= fine) break;
        if (Z[j] === 'f' && Y0[j] > y0 && Y0[j] < y1) {
          var ff = (mid - S[j]) / ((S[j + 1] - S[j]) || 1), xx = X[j] + (X[j + 1] - X[j]) * ff, yy = Y[j] + (Y[j + 1] - Y[j]) * ff;
          var cc = Math.cos(T[j] + (T[j + 1] - T[j]) * ff), ang = Math.atan2(Y[j + 1] - Y[j], X[j + 1] - X[j]);
          if (cc > .2 && Math.cos(ang) > .25) {
            var cx = cf;
            cx.save(); cx.translate(xx, yy); cx.rotate(ang); cx.scale(1, cc);
            cx.globalAlpha = Math.min(1, (cc - .2) * 3, (Math.cos(ang) - .25) * 4);
            cx.fillText(ch, 0, fs * .05); cx.restore();
          }
        }
      }
      ss += wc + sp; kq++;
    }
  }
  function cw(ch) { var c = cacheW[ch]; if (c == null) c = cacheW[ch] = cb.measureText(ch).width; return c; }

  /* ---------------------------------------------------------------- avvio */
  function init() {
    if (!d.querySelector('[data-avvolgi]')) return;
    dietro = d.createElement('canvas'); davanti = d.createElement('canvas');
    if (!dietro.getContext) return;
    dietro.className = 'nastro nastro--dietro'; davanti.className = 'nastro nastro--davanti';
    dietro.setAttribute('aria-hidden', 'true'); davanti.setAttribute('aria-hidden', 'true');
    var main = d.getElementById('content'); main.insertBefore(dietro, main.firstChild); main.appendChild(davanti);
    cb = dietro.getContext('2d'); cf = davanti.getContext('2d');
    lastY = w.scrollY;
    costruisci();
    var rz; w.addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(function () { costruisci(); disegna(0); }, 100); });
    w.addEventListener('load', function () { costruisci(); });
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(function () { costruisci(); });
    w.addEventListener('pointermove', function (e) { px = e.clientX; py = e.clientY; pkT = 1; }, { passive: true });
    d.documentElement.addEventListener('pointerleave', function () { pkT = 0; });
    var prima = performance.now();
    function giro(ora) {
      var dt = Math.min(.05, Math.max(0, (ora - prima) / 1000)); prima = ora;
      var y = w.scrollY; scrollV += ((y - lastY) - scrollV) * .18; lastY = y;
      disegna(dt);
      w.requestAnimationFrame(giro);
    }
    w.requestAnimationFrame(giro);
    /* solo per le prove: fermare il tempo e saltare l'apertura */
    w.__nastro = { ridisegna: function () { disegna(0); }, costruisci: costruisci, tempo: function (x) { t = x; }, intro: function () { intro = 1; } };
  }

  /* cartoncino «Il mio solito»: quello che si scrive finisce sul nastro di tutta la pagina */
  function cartoncino() {
    var f = d.querySelector('[data-cartoncino]'); if (!f) return;
    var campi = f.querySelectorAll('input');
    function aggiorna() {
      var v = {}; campi.forEach(function (c) { v[c.name] = c.value.trim(); });
      var pezzi = [];
      if (v.solito) pezzi.push(v.solito);
      if (v.dal) pezzi.push('dal ' + v.dal);
      if (v.chi) pezzi.push('me l’ha fatto assaggiare ' + v.chi);
      if (v.a) pezzi.push('oggi lo passo a ' + v.a);
      testo = pezzi.length ? (pezzi.join(' · ') + ' · ').toUpperCase() + TESTO : TESTO;
    }
    campi.forEach(function (c) { c.addEventListener('input', aggiorna); });
    f.addEventListener('submit', function (e) {
      e.preventDefault(); aggiorna();
      var t2 = d.querySelector('.toast'); if (!t2) return;
      t2.textContent = 'Il tuo solito ora corre sul nastro, per tutta la pagina.';
      t2.classList.add('on'); setTimeout(function () { t2.classList.remove('on'); }, 3800);
    });
  }

  function via() { init(); cartoncino(); }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', via); else via();
})();
