/* Gelateria Fassi — presentazione: il nastro della home (redesign-storia-prodotti/sorgenti/home.js), con il capo che avanza allo scorrimento.
   Un solo nastro scende per tutta la pagina e avvolge gli elementi segnati con data-avvolgi:
   passa davanti e dietro, in raso lucido arancio con FASSI stampato; dove si gira mostra il rovescio scuro, come nel logo.
   Due canvas fissi: uno sotto i contenuti, uno sopra. Si muove solo con lo scorrimento della pagina (niente mouse, niente animazioni a tempo):
   si srotola, ondeggia, gira i riflessi e fa scorrere la scritta in base a quanto si è scorso.
   data-avvolgi="f- .2 .5 | b .5 .85": passaggi, ognuno davanti/dietro (f/b; con «-» si vede il rovescio, con «!» niente scritta)
   e l'altezza d'ingresso e d'uscita, in frazioni dell'elemento o in px dal suo bordo alto. Con «riduci movimento» non ondeggia. */
(function () {
  'use strict';
  var d = document, w = window;
  var FRONTE = [236, 102, 8], RETRO = [123, 41, 0], INCHIOSTRO = '#2F2B24';
  var calmo = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TESTO = 'FASSI   \u2022   ';

  var dietro, davanti, cb, cf, W = 0, H = 0, DPR = 1, L = 60;
  var MU = [], X0 = [], Y0 = [], NX = [], NY = [], S = [], TH = [], Z = [], YMAX = [], n = 0;
  var t = 0, lento = null, sporco = true, mostra = -1, testo = TESTO, cacheW = {}, cacheF = '';

  function rettangolo(el) { var r = el.getBoundingClientRect(), y = w.scrollY; return { l: r.left, r: r.right, t: r.top + y, b: r.bottom + y, w: r.width, h: r.height }; }

  /* altezza di un passaggio: frazione dell'elemento («.4») o pixel dal suo bordo alto («60px») */
  function alto(v, h) { return /px$/.test(v) ? parseFloat(v) : h * parseFloat(v); }

  /* ---------------------------------------------------------------- percorso */
  function costruisci() {
    W = d.documentElement.clientWidth; H = w.innerHeight;
    L = Math.max(54, Math.min(112, W * .075));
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
        var faccia = a[0].indexOf('-') > 0 ? -1 : 1, muto = a[0].indexOf('!') > 0;
        var s0 = z === 'f' ? -1 : side;                 /* davanti si va sempre da sinistra a destra: la scritta resta dritta */
        pts.push({ x: xs(s0), y: y0, z: z, f: faccia, muto: muto });
        pts.push({ x: (r.l + r.r) / 2, y: (y0 + y1) / 2 + Math.min(r.h * .04, 18), z: z, f: faccia, muto: muto });
        pts.push({ x: xs(-s0), y: y1, z: 'b', f: 1 });
        side = -s0;
      });
    });
    var piede = d.querySelector('.foot'), yf = piede ? rettangolo(piede).t : d.documentElement.scrollHeight;
    pts.push({ x: W * (side < 0 ? .3 : .7), y: yf - L * 1.2, z: 'b', f: 1 });
    pts.push({ x: side < 0 ? W + L * 3 : -L * 3, y: yf - L * 2, z: 'b', f: 1 });

    /* curva morbida per i punti, campionata ogni ~7 px */
    X0 = []; Y0 = []; Z = []; MU = []; var F = [];
    for (var i = 0; i < pts.length - 1; i++) {
      var p0 = pts[Math.max(i - 1, 0)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(i + 2, pts.length - 1)];
      var k = Math.max(4, Math.ceil(Math.hypot(p2.x - p1.x, p2.y - p1.y) / 7));
      for (var j = 0; j < k; j++) {
        var f = j / k, f2 = f * f, f3 = f2 * f;
        X0.push(.5 * (2 * p1.x + (-p0.x + p2.x) * f + (2 * p0.x - 5 * p1.x + 4 * p2.x - p3.x) * f2 + (-p0.x + 3 * p1.x - 3 * p2.x + p3.x) * f3));
        Y0.push(.5 * (2 * p1.y + (-p0.y + p2.y) * f + (2 * p0.y - 5 * p1.y + 4 * p2.y - p3.y) * f2 + (-p0.y + 3 * p1.y - 3 * p2.y + p3.y) * f3));
        Z.push(p1.z); F.push(p1.f); MU.push(!!p1.muto);
      }
    }
    var ul = pts[pts.length - 1]; X0.push(ul.x); Y0.push(ul.y); Z.push(ul.z); F.push(ul.f); MU.push(false);
    liscia(F);
    n = X0.length; NX = []; NY = []; S = [0]; YMAX = [];
    for (i = 0; i < n; i++) {
      var a = Math.max(i - 1, 0), c = Math.min(i + 1, n - 1), tx = X0[c] - X0[a], ty = Y0[c] - Y0[a], mm = Math.hypot(tx, ty) || 1;
      NX[i] = -ty / mm; NY[i] = tx / mm;
      if (i) S[i] = S[i - 1] + Math.hypot(X0[i] - X0[i - 1], Y0[i] - Y0[i - 1]);
      YMAX[i] = Math.max(i ? YMAX[i - 1] : -1e9, Y0[i]);
    }
    /* torsione di base: 0 sul diritto, π sul rovescio, con un passaggio morbido (il nastro si gira e si assottiglia) */
    var R = 12; TH = [];
    for (i = 0; i < n; i++) {
      var sum = 0, cnt = 0;
      for (j = Math.max(0, i - R); j <= Math.min(n - 1, i + R); j++) { sum += F[j] < 0 ? Math.PI : 0; cnt++; }
      TH[i] = sum / cnt;
    }
    misura(); sporco = true;
  }

  /* ricampiona ogni 6 px e liscia la curva (media gaussiana ripetuta): niente spigoli, un'unica linea fluida */
  function liscia(F) {
    var cum = [0], i, k;
    for (i = 1; i < X0.length; i++) cum[i] = cum[i - 1] + Math.hypot(X0[i] - X0[i - 1], Y0[i] - Y0[i - 1]);
    var passo = 6, tot = cum[cum.length - 1], nx = [], ny = [], nz = [], nf = [], nm = [];
    for (var sx = 0, j = 0; sx <= tot; sx += passo) {
      while (j < cum.length - 2 && cum[j + 1] < sx) j++;
      var f = (sx - cum[j]) / ((cum[j + 1] - cum[j]) || 1);
      nx.push(X0[j] + (X0[j + 1] - X0[j]) * f); ny.push(Y0[j] + (Y0[j + 1] - Y0[j]) * f);
      nz.push(Z[j]); nf.push(F[j]); nm.push(MU[j]);
    }
    var rag = Math.round(L * 1.4 / passo), pesi = [], sp = 0;
    for (k = -rag; k <= rag; k++) { var g = Math.exp(-(k * k) / (2 * (rag / 2) * (rag / 2))); pesi.push(g); sp += g; }
    for (var giro = 0; giro < 3; giro++) {
      var ax = nx.slice(), ay = ny.slice();
      for (i = 0; i < nx.length; i++) {
        var sx2 = 0, sy2 = 0;
        for (k = -rag; k <= rag; k++) { var q = Math.min(nx.length - 1, Math.max(0, i + k)); sx2 += ax[q] * pesi[k + rag]; sy2 += ay[q] * pesi[k + rag]; }
        nx[i] = sx2 / sp; ny[i] = sy2 / sp;
      }
    }
    X0 = nx; Y0 = ny; Z = nz; MU = nm; F.length = 0; Array.prototype.push.apply(F, nf);
  }

  function misura() {
    DPR = Math.min(w.devicePixelRatio || 1, 2);
    [dietro, davanti].forEach(function (c) { c.width = Math.round(W * DPR); c.height = Math.round(H * DPR); c.style.width = W + 'px'; c.style.height = H + 'px'; });
    cb.setTransform(DPR, 0, 0, DPR, 0, 0); cf.setTransform(DPR, 0, 0, DPR, 0, 0); cacheF = '';
  }

  /* ---------------------------------------------------------------- disegno */
  var X = [], Y = [], T = [], R = [];
  function disegna(dt) {
    if (!n) return;
    /* niente tempo e niente mouse: tutto dipende solo da quanto si è scorso */
    var sy = w.scrollY;
    /* lo scorrimento «morbido»: insegue quello vero con un'inerzia, così onde, riflessi e scritta scivolano */
    lento = lento == null || calmo || !dt ? sy : lento + (sy - lento) * Math.min(1, dt * 5);
    t = calmo ? 0 : lento / 150;
    /* quanto nastro è srotolato: fino a poco sopra il fondo dello schermo */
    /* il nastro «nasce» mentre si scorre: il capo avanza poco sotto il centro dello schermo, mai prima */
    var lim = lento + H * .62, k = 0, lo = 0, hi = n - 1;
    while (lo < hi) { k = (lo + hi) >> 1; if (YMAX[k] < lim) lo = k + 1; else hi = k; }
    var meta = lo;
    mostra = mostra < 0 || calmo || !dt ? meta : mostra + (meta - mostra) * Math.min(1, dt * 8);
    var fine = Math.min(n - 1, Math.round(mostra));
    var amp = calmo ? 0 : 6, gir = calmo ? 0 : .14;

    cb.clearRect(0, 0, W, H); cf.clearRect(0, 0, W, H);
    var y0 = sy - L * 3, y1 = sy + H + L * 3;
    for (var i = 0; i <= fine; i++) {
      var s = S[i], o = amp * Math.sin(s / 320 - t * 1.1);
      X[i] = X0[i] + NX[i] * o; Y[i] = Y0[i] + NY[i] * o - sy;
      T[i] = TH[i] + gir * Math.sin(s / 520 + t * .8) * (TH[i] < .1 || TH[i] > 3.04 ? 1 : 0);
      /* inclinazione lungo il nastro: fa scorrere i riflessi quando si scorre la pagina */
      R[i] = calmo ? .25 * Math.sin(s / 260) : .4 * Math.sin(s / 260 - t * 2);
    }
    var vis = function (k) { return !((Y0[k] < y0 && Y0[k + 1] < y0) || (Y0[k] > y1 && Y0[k + 1] > y1)); };
    var quad = function (ctx, k) {
      var h0 = L / 2 * Math.cos(T[k]), h1 = L / 2 * Math.cos(T[k + 1]);
      ctx.moveTo(X[k] + NX[k] * h0, Y[k] + NY[k] * h0);
      ctx.lineTo(X[k + 1] + NX[k + 1] * h1, Y[k + 1] + NY[k + 1] * h1);
      ctx.lineTo(X[k + 1] - NX[k + 1] * h1, Y[k + 1] - NY[k + 1] * h1);
      ctx.lineTo(X[k] - NX[k] * h0, Y[k] - NY[k] * h0);
    };

    /* ombra morbida del nastro sulla pagina: più marcata quando passa davanti */
    [[cf, 'f', 'rgba(60,30,5,.30)', 26, 14], [cb, 'b', 'rgba(60,30,5,.16)', 14, 6]].forEach(function (o) {
      var ctx = o[0]; ctx.save(); ctx.beginPath();
      for (var k = 0; k < fine; k++) if (Z[k] === o[1] && vis(k)) quad(ctx, k);
      ctx.shadowColor = o[2]; ctx.shadowBlur = o[3]; ctx.shadowOffsetY = o[4]; ctx.fillStyle = 'rgb(200,90,10)'; ctx.fill(); ctx.restore();
    });

    /* corpo in raso lucido: per ogni tratto un gradiente di traverso con luce, lucentezza e cimosse */
    for (i = 0; i < fine; i++) {
      if (!vis(i)) continue;
      var ctx = Z[i] === 'f' ? cf : cb;
      var th = (T[i] + T[i + 1]) / 2, cm = Math.cos(th), col = cm >= 0 ? FRONTE : RETRO;
      var mx = (X[i] + X[i + 1]) / 2, my = (Y[i] + Y[i + 1]) / 2, nx = (NX[i] + NX[i + 1]) / 2, ny = (NY[i] + NY[i + 1]) / 2;
      var hw = L / 2 * cm, tx = ny, ty = -nx;
      if (Math.abs(hw) > .6) {
        var gr = ctx.createLinearGradient(mx + nx * hw, my + ny * hw, mx - nx * hw, my - ny * hw);
        for (var q = 0; q < RASO.length; q++) gr.addColorStop(RASO[q][0], luce(col, th + RASO[q][1], nx, ny, tx, ty, R[i], RASO[q][2]));
        ctx.fillStyle = ctx.strokeStyle = gr;
      } else { ctx.fillStyle = ctx.strokeStyle = luce(col, th, nx, ny, tx, ty, R[i], 0); }
      ctx.lineWidth = .8; ctx.beginPath(); quad(ctx, i); ctx.closePath(); ctx.fill(); ctx.stroke();
    }
    /* capo del nastro tagliato a coda di rondine, come le punte del logo */
    if (fine > 3 && fine < n - 1) {
      var e = fine, ce = Math.cos(T[e]), he = L / 2 * ce, ax = X[e] - X[e - 3], ay = Y[e] - Y[e - 3], am = Math.hypot(ax, ay) || 1;
      var g = Z[e] === 'f' ? cf : cb;
      g.fillStyle = luce(ce >= 0 ? FRONTE : RETRO, T[e] + .35, NX[e], NY[e], NY[e], -NX[e], 0, 0);
      g.beginPath();
      g.moveTo(X[e] + NX[e] * he, Y[e] + NY[e] * he);
      g.lineTo(X[e] + ax / am * L * .6 + NX[e] * he, Y[e] + ay / am * L * .6 + NY[e] * he);
      g.lineTo(X[e] + ax / am * L * .15, Y[e] + ay / am * L * .15);
      g.lineTo(X[e] + ax / am * L * .6 - NX[e] * he, Y[e] + ay / am * L * .6 - NY[e] * he);
      g.lineTo(X[e] - NX[e] * he, Y[e] - NY[e] * he);
      g.closePath(); g.fill();
    }

    /* FASSI stampato sul diritto: segue le pieghe del nastro e resta sempre leggibile */
    var fs = L * .46;
    var font = '700 ' + fs.toFixed(1) + 'px "Bodoni Moda","Bodoni MT",Didot,serif';
    if (font !== cacheF) { cacheF = font; cacheW = {}; }
    cb.font = cf.font = font;
    var sp = fs * .2;
    /* il motivo si divide in parole: ogni parola si scrive nel verso in cui si legge dritta */
    var par = testo.split(/(\s+)/).filter(Boolean), lw = par.map(function (p) { var x = 0; for (var c = 0; c < p.length; c++) x += cw(p[c]) + sp; return x; });
    var tot = lw.reduce(function (x, y) { return x + y; }, 0);
    var off = lento * .55, ss = -(((off % tot) + tot) % tot), j = 0, kq = 0, sFine = S[fine];
    cb.fillStyle = cf.fillStyle = INCHIOSTRO; cb.textAlign = cf.textAlign = 'center'; cb.textBaseline = cf.textBaseline = 'middle';
    var at = function (pos) { while (j < fine && S[j + 1] < pos) j++; while (j > 0 && S[j] > pos) j--; return j; };
    for (; ss < sFine; kq++) {
      var w0 = par[kq % par.length], wl = lw[kq % par.length];
      if (ss + wl > 0 && /\S/.test(w0)) {
        var jm = at(ss + wl / 2); if (jm >= fine) break;
        var rov = Math.cos(Math.atan2(Y[jm + 1] - Y[jm], X[jm + 1] - X[jm])) < 0;
        for (var c = 0, cs = ss; c < w0.length; c++) {
          var ch = rov ? w0[w0.length - 1 - c] : w0[c], wc = cw(ch), mid = cs + wc / 2; cs += wc + sp;
          if (mid <= 0) continue;
          var jj = at(mid); if (jj >= fine) break;
          if (MU[jj] || !(Y0[jj] > y0 && Y0[jj] < y1)) continue;
          var ff = (mid - S[jj]) / ((S[jj + 1] - S[jj]) || 1), xx = X[jj] + (X[jj + 1] - X[jj]) * ff, yy = Y[jj] + (Y[jj + 1] - Y[jj]) * ff;
          var cc = Math.cos(T[jj] + (T[jj + 1] - T[jj]) * ff), ang = Math.atan2(Y[jj + 1] - Y[jj], X[jj + 1] - X[jj]) + (rov ? Math.PI : 0);
          if (cc <= .15) continue;
          var cx = Z[jj] === 'f' ? cf : cb;
          cx.save(); cx.translate(xx, yy); cx.rotate(ang); cx.scale(1, cc);
          cx.globalAlpha = Math.min(.92, (cc - .15) * 3);
          cx.fillText(ch, 0, fs * .06); cx.restore();
        }
      }
      ss += wl;
    }
  }

  /* raso: [posizione di traverso, curvatura del nastro in radianti, cimossa] */
  var RASO = [[0, -.5, 0], [.045, -.46, 1], [.09, -.42, 0], [.3, -.2, 0], [.5, 0, 0], [.7, .2, 0], [.91, .42, 0], [.955, .46, 1], [1, .5, 0]];
  var LUCE = (function () { var l = [-.35, -.62, .7], m = Math.hypot(l[0], l[1], l[2]); return [l[0] / m, l[1] / m, l[2] / m]; })();
  var MEZZO = (function () { var h = [LUCE[0], LUCE[1], LUCE[2] + 1], m = Math.hypot(h[0], h[1], h[2]); return [h[0] / m, h[1] / m, h[2] / m]; })();
  /* colore di un punto del raso: normale ruotata dalla torsione th (attorno alla direzione del nastro) e dall'inclinazione r (lungo il nastro) */
  function luce(col, th, nx, ny, tx, ty, r, cim) {
    var c = Math.cos(th), sn = Math.sin(th);
    var vx = nx * sn + tx * r, vy = ny * sn + ty * r, vz = c;
    if (vz < 0) { vx = -vx; vy = -vy; vz = -vz; }
    var m = Math.hypot(vx, vy, vz); vx /= m; vy /= m; vz /= m;
    var dif = Math.max(0, vx * LUCE[0] + vy * LUCE[1] + vz * LUCE[2]);
    var nh = Math.max(0, vx * MEZZO[0] + vy * MEZZO[1] + vz * MEZZO[2]);
    var spec = Math.pow(nh, 60) * .62 + Math.pow(nh, 10) * .12;
    var k = .52 + .58 * dif + cim * .12;
    return 'rgb(' + Math.min(255, col[0] * k + 255 * spec | 0) + ',' + Math.min(255, col[1] * k + 200 * spec | 0) + ',' + Math.min(255, col[2] * k + 150 * spec | 0) + ')';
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
    costruisci();
    var rz; w.addEventListener('resize', function () { clearTimeout(rz); rz = setTimeout(function () { costruisci(); disegna(0); }, 100); });
    w.addEventListener('load', function () { costruisci(); });
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(function () { costruisci(); });
    var prima = performance.now(), lastY = NaN, ultimo = -9;
    function giro(ora) {
      var dt = Math.min(.05, Math.max(0, (ora - prima) / 1000)); prima = ora;
      /* si ridisegna solo se la pagina si è mossa o il nastro sta ancora finendo di srotolarsi */
      var y = w.scrollY; if (sporco || y !== lastY || Math.abs(mostra - ultimo) > .5 || Math.abs(lento - y) > .3) { sporco = false; disegna(dt); ultimo = mostra; } lastY = y;
      w.requestAnimationFrame(giro);
    }
    w.requestAnimationFrame(giro);
    /* solo per le prove: fermare il tempo e saltare l'apertura */
    w.__nastro = { ridisegna: function () { disegna(0); }, costruisci: costruisci, intro: function () {} };
  }

  /* cartoncino «La mia storia con Fassi»: quello che si scrive finisce sul nastro di tutta la pagina */
  function cartoncino() {
    var f = d.querySelector('[data-cartoncino]'); if (!f) return;
    var campi = f.querySelectorAll('input');
    function aggiorna() {
      var v = {}; campi.forEach(function (c) { v[c.name] = c.value.trim(); });
      var pezzi = [];
      if (v.dal) pezzi.push('dal ' + v.dal);
      if (v.chi) pezzi.push('con ' + v.chi);
      if (v.solito) pezzi.push(v.solito);
      if (v.a) pezzi.push('oggi con ' + v.a);
      testo = pezzi.length ? TESTO + (pezzi.join('   \u2022   ') + '   \u2022   ').toUpperCase() : TESTO;
    }
    campi.forEach(function (c) { c.addEventListener('input', aggiorna); });
    f.addEventListener('submit', function (e) {
      e.preventDefault(); aggiorna();
      var t2 = d.querySelector('.toast'); if (!t2) return;
      t2.textContent = 'La tua storia ora corre sul nastro, per tutta la pagina.';
      t2.classList.add('on'); setTimeout(function () { t2.classList.remove('on'); }, 3800);
    });
  }

  function via() { init(); cartoncino(); }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', via); else via();
})();
