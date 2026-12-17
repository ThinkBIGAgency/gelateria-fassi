/* Gelateria Fassi — home (esplorazione): il nastro del logo come vero nastro di raso, in 3D (three.js).
   Il nastro scende per la pagina avvolgendola come un pacco regalo: un'elica attorno ai contenuti.
   Davanti alla pagina (z > 0) lo disegna il canvas sopra i contenuti, dietro (z < 0) quello sotto:
   così passa davvero davanti e dietro a titoli, foto e card. Ha GELATERIA FASSI stampato sul diritto.
   Si muove solo con lo scorrimento: «nasce» e avanza mentre si scorre (niente mouse, niente animazioni a tempo).

   data-avvolgi="f .5" | "b .5": l'elemento è un incrocio del nastro, davanti (f) o dietro (b),
   all'altezza indicata (frazione dell'elemento, o «60px» dal bordo alto). Gli incroci vanno alternati f/b;
   se due di fila sono uguali, a metà fra i due se ne aggiunge uno dell'altro tipo.
   Richiede three.js (r158, variabile globale THREE) caricato prima di questo script. */
(function () {
  'use strict';
  var d = document, w = window, THREE = w.THREE;
  var calmo = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TESTO = 'GELATERIA FASSI';
  /* data-nastro="fisso" sul body: il nastro è già tutto disteso, scorre con la pagina ma non avanza */
  var FISSO = d.body ? d.body.getAttribute('data-nastro') === 'fisso' : false;
  /* i testi: il nastro non ci passa mai sotto. Quelli dentro una card col fondo pieno sono già coperti dalla card */
  var TESTI = 'h1,h2,h3,h4,p,li,figcaption,dl,table,label,.lab,.anni', PIENE = '.altro,.passo,.vuoto,.pers li,.card,.ordine,.top';
  var cx = parseFloat(d.body && d.body.getAttribute('data-nastro-centro')) || 0, ca = parseFloat(d.body && d.body.getAttribute('data-nastro-ampiezza')) || 0;
  var ARANCIO = 0xEC6608, INCHIOSTRO = '#3a1a06';

  if (!THREE || !d.querySelector('[data-avvolgi]')) return;

  var W, H, L, D, PAD = 0, HC = 0, TOP0 = 0, FOV = 30, rd = [], env = [], scena, cam, nastro, geo, luce, ombra, mat, tex, texCanvas;
  var CXX = 0, FOTO = [], PX = [], PY = [], PZ = [], AX = 1, AZZ = 1, NV = 0, lento = null, mostra = -1, sporco = true, testo = TESTO;

  function alto(v, h) { return /px$/.test(v) ? parseFloat(v) : h * parseFloat(v); }
  function rett(el) { var r = el.getBoundingClientRect(), y = w.scrollY; return { l: r.left, r: r.right, t: r.top + y, h: r.height }; }

  /* ---------------------------------------------------------------- scena */
  function prepara() {
    var main = d.getElementById('content');
    for (var k = 0; k < 2; k++) {
      var r = new THREE.WebGLRenderer({ alpha: true, antialias: true });
      r.setClearColor(0x000000, 0);
      r.outputColorSpace = THREE.SRGBColorSpace;
      r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = .95;
      r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
      r.domElement.className = 'nastro ' + (k ? 'nastro--davanti' : 'nastro--dietro');
      r.domElement.setAttribute('aria-hidden', 'true');
      /* il canvas di dietro tiene solo z < 0, quello davanti solo z > 0 */
      /* col nastro fisso quello di dietro è tutto il nastro: davanti esce solo sopra le foto (vedi disegna) */
      r.clippingPlanes = (FISSO && !k) ? [] : [new THREE.Plane(new THREE.Vector3(0, 0, k ? 1 : -1), 0)];
      rd.push(r);
      env.push(new THREE.PMREMGenerator(r).fromScene(stanza(), .04).texture);
    }
    main.insertBefore(rd[0].domElement, main.firstChild); main.appendChild(rd[1].domElement);

    scena = new THREE.Scene();
    /* camera ortografica: il nastro scorre esattamente come la pagina, senza parallasse */
    cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 10, 20000);
    luce = new THREE.DirectionalLight(0xfff3e4, 2.4);
    luce.castShadow = true; luce.shadow.mapSize.set(2048, 2048); luce.shadow.radius = 6; luce.shadow.bias = -.0004;
    scena.add(luce); scena.add(luce.target);
    scena.add(new THREE.HemisphereLight(0xfff4e6, 0x6a3a18, .35));

    /* foglio che riceve l'ombra del nastro sulla pagina (solo nel canvas davanti) */
    ombra = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShadowMaterial({ opacity: FISSO ? .06 : .13 }));
    ombra.receiveShadow = true; scena.add(ombra);

    texCanvas = d.createElement('canvas'); texCanvas.width = 3072; texCanvas.height = 256;
    tex = new THREE.CanvasTexture(texCanvas);
    tex.wrapS = THREE.RepeatWrapping; tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    stampa();

    mat = new THREE.MeshPhysicalMaterial({
      color: ARANCIO, map: tex, roughness: .6, metalness: 0,
      sheen: .4, sheenRoughness: .6, sheenColor: new THREE.Color(0xff9a4a),
      clearcoat: .12, clearcoatRoughness: .45, anisotropy: .45, side: THREE.DoubleSide
    });
    /* la scritta solo sul diritto: sul rovescio il raso è liscio e un po' più scuro */
    mat.onBeforeCompile = function (s) {
      s.fragmentShader = s.fragmentShader.replace('#include <map_fragment>',
        '#ifdef USE_MAP\n vec4 sampledDiffuseColor = texture2D( map, vMapUv );\n if ( gl_FrontFacing ) diffuseColor *= sampledDiffuseColor;\n else diffuseColor.rgb *= vec3(.95, .9, .86);\n#endif');
    };
    geo = new THREE.BufferGeometry();
    nastro = new THREE.Mesh(geo, mat); nastro.castShadow = true; nastro.frustumCulled = false;
    scena.add(nastro);
  }

  /* una stanza con pannelli luminosi, per i riflessi del raso (versione ridotta di RoomEnvironment di three.js) */
  function stanza() {
    var s = new THREE.Scene(), g = new THREE.BoxGeometry();
    var room = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ side: THREE.BackSide, color: 0x5a5048 }));
    room.scale.set(30, 28, 28); room.position.y = 10; s.add(room);
    var pl = new THREE.PointLight(0xffffff, 6, 30, 2); pl.position.set(0, 16, 0); s.add(pl);
    [[-14, 14, 8, .1, 3, 4, 22], [-14, 18, -8, .1, 3, 3, 16], [14, 12, -2, .15, 4, 6, 10], [0, 9, 14, 3, 3, .1, 9], [0, 20, 0, 6, .1, 2, 40]].forEach(function (a) {
      var m = new THREE.MeshBasicMaterial(); m.color.setScalar(a[6]);
      var p = new THREE.Mesh(g, m); p.position.set(a[0], a[1], a[2]); p.scale.set(a[3], a[4], a[5]); s.add(p);
    });
    return s;
  }

  /* la stampa: GELATERIA FASSI ripetuto, con le cimosse ai bordi */
  function stampa() {
    var c = texCanvas.getContext('2d'), Wt = texCanvas.width, Ht = texCanvas.height;
    c.fillStyle = '#fff'; c.fillRect(0, 0, Wt, Ht);
    c.fillStyle = 'rgba(0,0,0,.10)'; c.fillRect(0, 10, Wt, 3); c.fillRect(0, Ht - 13, Wt, 3);
    c.fillStyle = INCHIOSTRO; c.textAlign = 'center'; c.textBaseline = 'middle';
    var parole = testo.split('\n'), fs = Ht * .5;
    var nP = Math.min(2, parole.length);   /* di norma una scritta sola; con la storia del cartoncino, due */
    for (var i = 0; i < nP; i++) {
      /* corpo pieno, ridotto solo quanto basta perché la scritta stia nella sua metà */
      var p = parole[i % parole.length], f = fs, lw = Math.min(1024, Wt / nP) - 90;
      for (var t = 0; t < 6; t++) {
        c.font = '400 ' + f + 'px "Libre Caslon Display","Libre Caslon Text",Georgia,serif';
        if ('letterSpacing' in c) c.letterSpacing = (f * .14) + 'px';
        var mw = c.measureText(p).width; if (mw <= lw) break; f *= lw / mw;
      }
      c.fillText(p, Wt * (i + .5) / nP, Ht * .54, Wt / nP - 60);
    }
    if (tex) tex.needsUpdate = true;
  }

  /* ---------------------------------------------------------------- percorso */
  function costruisci() {
    W = d.documentElement.clientWidth; H = w.innerHeight;
    var stretto = W < 700;
    L = stretto ? Math.max(54, W * .15) : Math.max(76, Math.min(158, W * .095));
    /* sul telefono le curve stanno fuori dallo schermo: nella colonna stretta si vedono solo i passaggi */
    var A = W * (ca ? (stretto ? Math.max(ca, .68) : ca) : (stretto ? .58 : .47)), AZ = Math.min(360, W * .3), CX = stretto ? 0 : W * cx;
    AX = A; AZZ = AZ; CXX = CX;
    /* incroci: y nella pagina e tipo, ordinati e alternati */
    var X = [];
    d.querySelectorAll('[data-avvolgi]').forEach(function (el) {
      var r = rett(el), a = el.getAttribute('data-avvolgi').trim().split(/\s+/);
      var y = a.length > 2 ? r.t + (alto(a[1], r.h) + alto(a[2], r.h)) / 2 : r.t + alto(a[1] || '.5', r.h);
      X.push({ y: y, f: a[0][0] === 'f' });
    });
    X.sort(function (p, q) { return p.y - q.y; });
    FOTO = [].filter.call(d.querySelectorAll('[data-avvolgi]'), function (el) { return /^f/.test(el.getAttribute('data-avvolgi').trim()); });
    var inc = [X[0]], i;
    for (i = 1; i < X.length; i++) {
      var u = inc[inc.length - 1];
      if (X[i].f === u.f) inc.push({ y: (u.y + X[i].y) / 2, f: !u.f });
      inc.push(X[i]);
    }
    /* fase dell'elica: incrocio davanti = 2πk, dietro = 2πk + π; si parte di lato */
    var fasi = [];
    inc.forEach(function (c, k) { fasi.push(k ? fasi[k - 1] + Math.PI : (c.f ? 0 : Math.PI)); });
    var y0 = inc[0].y - (FISSO ? Math.min(H * .45, 380) : inc.length > 1 ? (inc[1].y - inc[0].y) * .8 : 400), f0 = fasi[0] - Math.PI / 2;
    var piede = d.querySelector('.foot'), yf = piede ? rett(piede).t - L : d.documentElement.scrollHeight;
    var ultimo = inc[inc.length - 1], yEnd = Math.max(ultimo.y + 200, yf), fEnd = fasi[fasi.length - 1] + Math.PI / 2;
    var Ys = [y0].concat(inc.map(function (c) { return c.y; })).concat([yEnd]);
    var Fs = [f0].concat(fasi).concat([fEnd]);

    PX = []; PY = []; PZ = [];
    for (i = 0; i < Ys.length - 1; i++) {
      var n = Math.max(24, Math.round((Fs[i + 1] - Fs[i]) / Math.PI * 160));
      for (var j = 0; j < n; j++) {
        var f = j / n, ph = Fs[i] + (Fs[i + 1] - Fs[i]) * f;
        /* davanti il nastro resta quasi in piano e occupa poca altezza; la discesa la fa dietro ai contenuti */
        /* nastro fisso: piatto agli incroci (fasce orizzontali negli spazi fra le sezioni), la discesa la fa ai lati, fuori dai testi */
        var g = FISSO ? Math.pow(f, 3) / (Math.pow(f, 3) + Math.pow(1 - f, 3)) : Math.cos(Fs[i]) > .99 ? Math.pow(f, 1.9) : (Math.cos(Fs[i + 1]) > .99 ? 1 - Math.pow(1 - f, 1.9) : f);
        var yy = Ys[i] + (Ys[i + 1] - Ys[i]) * g;
        /* il primo tratto entra da fuori schermo, con un arco largo: il nastro non parte tagliato */
        var ap = i === 0 ? A * (1 + 1.1 * Math.pow(1 - f, 2)) : A;
        PX.push(CX + ap * Math.sin(ph) + W * .015 * Math.sin(yy / 900)); PY.push(-yy); PZ.push(AZ * Math.cos(ph));
      }
    }
    PX.push(CX + A * Math.sin(fEnd)); PY.push(-yEnd); PZ.push(AZ * Math.cos(fEnd));
    nastro3d();
    misura(); if (FISSO) maschera(); sporco = true;
  }

  /* striscia: per ogni punto due vertici, larghi L lungo «su» tolta la componente lungo il nastro */
  function nastro3d() {
    var n = PX.length, pos = new Float32Array(n * 6), uv = new Float32Array(n * 4), idx = [], s = 0;
    var UP = new THREE.Vector3(.12, 1, .18).normalize(), T = new THREE.Vector3(), Wv = new THREE.Vector3(), Wp = new THREE.Vector3(0, 1, 0);
    for (var i = 0; i < n; i++) {
      var a = Math.max(0, i - 1), b = Math.min(n - 1, i + 1);
      T.set(PX[b] - PX[a], PY[b] - PY[a], PZ[b] - PZ[a]).normalize();
      if (i) s += Math.hypot(PX[i] - PX[i - 1], PY[i] - PY[i - 1], PZ[i] - PZ[i - 1]);
      /* il raso aderisce al pacco: la faccia guarda verso chi legge, piegata quanto basta verso l'esterno dell'elica.
         Così il nastro non si mette mai di taglio (niente strozzature) e si torce appena, come uno vero */
      /* «su» senza la componente lungo il nastro, poi ruotato piano attorno al nastro: il raso si torce come uno vero
         (le parti dove andrebbe di taglio, ai lati, col nastro fisso stanno fuori dallo schermo) */
      Wv.copy(UP).addScaledVector(T, -UP.dot(T));
      if (Wv.lengthSq() < 1e-6) Wv.copy(Wp); Wv.normalize(); Wp.copy(Wv);
      Wv.applyAxisAngle(T, .6 * Math.sin(s / 620 + 1) + .25 * Math.sin(s / 260)).multiplyScalar(L / 2);
      pos.set([PX[i] + Wv.x, PY[i] + Wv.y, PZ[i] + Wv.z, PX[i] - Wv.x, PY[i] - Wv.y, PZ[i] - Wv.z], i * 6);
      var u = s / (L * 12);   /* la tessera è lunga 12 volte la larghezza: una scritta sola per tessera */
      uv.set([u, 1, u, 0], i * 4);
      if (i < n - 1) { var k = i * 2; idx.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); }
    }
    geo.dispose(); geo = new THREE.BufferGeometry(); nastro.geometry = geo;
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    geo.setIndex(idx); geo.computeVertexNormals();
    NV = n; ORIG = pos.slice(); capo = -1;
  }

  function misura() {
    var dpr = Math.min(w.devicePixelRatio || 1, 2);
    /* il canvas sta nella pagina (non fisso) ed è più alto dello schermo: scorre insieme al contenuto
       anche fra un disegno e l'altro, quindi non resta mai indietro rispetto agli strati sopra */
    PAD = Math.round(H * .3); HC = H + 2 * PAD;
    var main = d.getElementById('content');
    TOP0 = main.getBoundingClientRect().top + w.scrollY;
    rd.forEach(function (r) { r.setPixelRatio(dpr); r.setSize(W, HC); });
    D = (H / 2) / Math.tan(FOV * Math.PI / 360);
    cam.left = -W / 2; cam.right = W / 2; cam.top = HC / 2; cam.bottom = -HC / 2; cam.updateProjectionMatrix();
  }

  /* maschera: i blocchi di testo (uniti quando sono vicini, così non restano fettine di nastro fra un paragrafo e l'altro)
     sono buchi nel nastro. È un SVG grande quanto la pagina, spostato col canvas */
  var MH = 0;
  function maschera() {
    var main = d.getElementById('content'), R = [], P = 10, G = 90;
    main.querySelectorAll(TESTI).forEach(function (el) {
      if (el.closest(PIENE) || !el.offsetParent) return;
      /* l'ingombro vero delle righe di testo, non del blocco (un titolo centrato non occupa tutta la larghezza) */
      var rg = d.createRange(); rg.selectNodeContents(el);
      var q = rg.getBoundingClientRect(), b = { l: q.left, r: q.right, t: q.top + w.scrollY, h: q.height };
      if (b.h < 2 || b.r - b.l < 2) return;
      R.push([b.l - P, b.t - P - TOP0, b.r + P, b.t + b.h + P - TOP0]);
    });
    for (var cambi = true; cambi;) {
      cambi = false;
      for (var i = 0; i < R.length && !cambi; i++) for (var j = i + 1; j < R.length; j++) {
        var a = R[i], b = R[j];
        if (a[0] < b[2] && b[0] < a[2] && a[1] < b[3] + G && b[1] < a[3] + G) {
          R[i] = [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[2], b[2]), Math.max(a[3], b[3])]; R.splice(j, 1); cambi = true; break;
        }
      }
    }
    MH = main.offsetHeight;
    var svg = '<svg xmlns="http://www.w3.org/2000/svg" width="' + W + '" height="' + MH + '"><filter id="m"><feGaussianBlur stdDeviation="7"/></filter><path filter="url(#m)" fill-rule="evenodd" fill="#fff" d="M-40 -40H' + (W + 40) + 'V' + (MH + 40) + 'H-40Z' +
      R.map(function (r) { return 'M' + Math.round(r[0]) + ' ' + Math.round(r[1]) + 'H' + Math.round(r[2]) + 'V' + Math.round(r[3]) + 'H' + Math.round(r[0]) + 'Z'; }).join('') + '"/></svg>';
    var u = 'url("data:image/svg+xml,' + encodeURIComponent(svg) + '")';
    rd.forEach(function (r) { var st = r.domElement.style; st.webkitMaskImage = st.maskImage = u; st.webkitMaskSize = st.maskSize = W + 'px ' + MH + 'px'; });
  }

  /* il capo cresce in modo continuo (fra un punto e l'altro) ed è tagliato in diagonale, come un nastro vero */
  var ORIG = null, capo = -1;
  function taglia(m) {
    var P = geo.attributes.position, a = P.array, k = Math.floor(m), fr = m - k, j;
    if (capo >= 0) for (j = 0; j < 6; j++) a[capo * 6 + j] = ORIG[capo * 6 + j];
    capo = k + 1;
    if (capo < NV) {
      var o = k * 6, q = capo * 6, tx = ORIG[q] - ORIG[o], ty = ORIG[q + 1] - ORIG[o + 1], tz = ORIG[q + 2] - ORIG[o + 2];
      var tl = Math.hypot(tx, ty, tz) || 1, c = L * .5;
      for (j = 0; j < 6; j++) a[q + j] = ORIG[o + j] + (ORIG[q + j] - ORIG[o + j]) * fr;
      a[q] += tx / tl * c; a[q + 1] += ty / tl * c; a[q + 2] += tz / tl * c;
    } else capo = -1;
    P.needsUpdate = true;
    geo.setDrawRange(0, (k + 1) * 6);
  }

  /* ---------------------------------------------------------------- disegno */
  function disegna(dt) {
    if (!NV) return;
    var sy = w.scrollY;
    /* il capo segue lo scroll alla lettera: nessun ritardo, così il nastro non «oscilla» su e giù */
    lento = sy;
    /* il nastro nasce mentre si scorre: il capo avanza fino a poco sotto la metà dello schermo */
    /* all'apertura il nastro è già disteso nella hero, con il capo che si arriccia sotto il payoff, e avanza subito con lo scroll */
    var lim = -(lento + H * .8), lo = 0, hi = NV - 1;
    while (lo < hi) { var k = (lo + hi) >> 1; if (PY[k] > lim) lo = k + 1; else hi = k; }
    var meta = (calmo || FISSO) ? NV - 1 : lo;
    mostra = meta;
    taglia(Math.min(NV - 1.001, Math.max(1, mostra)));

    /* il canvas copre da sy-PAD a sy+H+PAD nella pagina, senza uscire dal contenuto */
    var main = d.getElementById('content'), maxT = TOP0 + main.offsetHeight - HC;
    var top = Math.max(TOP0, Math.min(sy - PAD, maxT));
    rd.forEach(function (r) {
      var st = r.domElement.style; st.transform = 'translate3d(0,' + (top - TOP0) + 'px,0)';
      if (FISSO) st.webkitMaskPosition = st.maskPosition = '0 ' + (TOP0 - top) + 'px';
    });
    var cy = -(top + HC / 2);
    cam.position.set(0, cy, D); cam.lookAt(0, cy, 0);
    luce.position.set(-W * .25, cy + H * (FISSO ? .15 : .5), 2600); luce.target.position.set(0, cy, 0);
    var sc = luce.shadow.camera, m = Math.max(W, HC) * .8;
    sc.left = -m; sc.right = m; sc.top = m; sc.bottom = -m; sc.near = 10; sc.far = 5000; sc.updateProjectionMatrix();
    ombra.position.set(0, cy, 1.5); ombra.scale.set(W * 1.4, HC * 1.4, 1);

    ombra.visible = false; scena.environment = env[0]; rd[0].render(scena, cam);
    ombra.visible = true; scena.environment = env[1];
    if (!FISSO) { rd[1].render(scena, cam); return; }
    /* nastro fisso: davanti passa solo sopra le foto degli incroci «f»; altrove resta dietro e i testi si leggono sempre */
    var r1 = rd[1]; r1.autoClear = false; r1.setScissorTest(false); r1.clear();
    FOTO.forEach(function (el) {
      var b = el.getBoundingClientRect(), y = b.top + sy - top;
      if (y > HC || y + b.height < 0) return;
      r1.setScissorTest(true); r1.setScissor(b.left, HC - y - b.height, b.width, b.height);
      r1.render(scena, cam);
    });
    r1.setScissorTest(false);
  }

  /* ---------------------------------------------------------------- avvio */
  function via() {
    try { prepara(); } catch (e) { return; }
    costruisci();
    /* sul telefono la barra del browser cambia l'altezza mentre si scorre: si ricostruisce solo se cambia la larghezza
       o l'altezza cambia davvero, altrimenti il nastro salterebbe su e giù */
    var rz, w0 = W, h0 = H;
    w.addEventListener('resize', function () {
      clearTimeout(rz);
      rz = setTimeout(function () {
        var nw = d.documentElement.clientWidth, nh = w.innerHeight;
        if (nw !== w0 || Math.abs(nh - h0) > h0 * .25) { w0 = nw; h0 = nh; costruisci(); }
      }, 120);
    });
    w.addEventListener('load', costruisci);
    if (d.fonts && d.fonts.load) d.fonts.load('400 100px "Libre Caslon Display"').then(function () { stampa(); sporco = true; });
    var prima = performance.now(), lastY = NaN, ult = -9;
    function giro(ora) {
      var dt = Math.min(.05, Math.max(0, (ora - prima) / 1000)); prima = ora;
      var y = w.scrollY;
      /* si ridisegna solo se la pagina si è mossa o il nastro sta ancora finendo di avanzare */
      if (sporco || y !== lastY || Math.abs(mostra - ult) > .5 || Math.abs(lento - y) > .3) { sporco = false; disegna(dt); ult = mostra; }
      lastY = y; w.requestAnimationFrame(giro);
    }
    w.requestAnimationFrame(giro);
    w.__nastro = { ridisegna: function () { disegna(0); }, costruisci: costruisci, testo: function (s) { testo = s; stampa(); sporco = true; } };
    cartoncino();
  }

  /* cartoncino «La mia storia con Fassi»: quello che si scrive viene stampato sul nastro */
  function cartoncino() {
    var f = d.querySelector('[data-cartoncino]'); if (!f) return;
    var campi = f.querySelectorAll('input');
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = {}; campi.forEach(function (c) { v[c.name] = c.value.trim(); });
      var pezzi = [];
      if (v.dal) pezzi.push('dal ' + v.dal);
      if (v.chi) pezzi.push('con ' + v.chi);
      if (v.solito) pezzi.push(v.solito);
      if (v.a) pezzi.push('oggi con ' + v.a);
      testo = pezzi.length ? TESTO + '\n' + pezzi.join(' · ') : TESTO;
      stampa(); sporco = true;
      var t2 = d.querySelector('.toast'); if (!t2) return;
      t2.textContent = 'La tua storia ora è stampata sul nastro. Prova grafica: sul sito vero il cartoncino si condivide o si stampa.';
      t2.classList.add('on'); setTimeout(function () { t2.classList.remove('on'); }, 3800);
    });
  }

  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', via); else via();
})();
