/* Gelateria Fassi — scheda prodotto: galleria, varianti, quantità, totale. Nessuna libreria.
   Le varianti seguono le regole di WooCommerce: un valore vuoto nella variante vale «qualsiasi». */
(function () {
  var d = document, w = window, root = d.querySelector('[data-pd]');
  if (!root) return;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var two = function (n) { return (n < 10 ? '0' : '') + n; };
  var euro = function (n) { return n.toFixed(2).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ' €'; };

  /* ---- galleria ---- */
  $$('[data-zoom]', root).forEach(function (b) { b.disabled = false; });   /* nel codice della pagina sono spenti: senza script non farebbero nulla */
  var frame =$('.pd__frame', root), slides = $$('.pd__slide', root), thumbs = $$('.pd__thumb', root), count = $('.pd__count', root);
  var nGal = slides.filter(function (s) { return !s.hasAttribute('data-var'); }).length, cur = 0;
  function show(i) {
    if (i === cur || !slides[i]) return;
    slides[cur].classList.remove('is-on'); slides[i].classList.add('is-on'); cur = i;
    thumbs.forEach(function (t, k) { t.setAttribute('aria-current', k === i ? 'true' : 'false'); });
    if (count) count.textContent = i < nGal ? two(i + 1) + ' / ' + two(nGal) : '';
  }
  function step(dir) { if (nGal > 1) show(cur >= nGal ? 0 : (cur + dir + nGal) % nGal); }
  thumbs.forEach(function (t, k) { t.addEventListener('click', function () { show(k); }); });
  if (frame) {
    frame.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { step(1); e.preventDefault(); } else if (e.key === 'ArrowLeft') { step(-1); e.preventDefault(); }
    });
    var sx = null, sy = 0;
    frame.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') { sx = e.clientX; sy = e.clientY; } });
    frame.addEventListener('pointerup', function (e) {
      if (sx === null) return;
      var dx = e.clientX - sx, dy = e.clientY - sy; sx = null;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.3) {
        step(dx < 0 ? 1 : -1);
        $$('[data-zoom]', frame).forEach(function (b) { b.setAttribute('data-moved', '1'); setTimeout(function () { b.setAttribute('data-moved', '0'); }, 80); });
      }
    });
    frame.addEventListener('pointercancel', function () { sx = null; });
  }

  /* ---- acquisto (avviso e carrello finti stanno in script.js: w.FassiProva) ---- */
  var form = $('form.pd__buy', root), raw = $('#pd-data');
  if (!form || !raw) return;
  var data = JSON.parse(raw.textContent), attrs = data.attrs, vars = data.vars;
  var price = $('[data-price]', form), total = $('[data-total]', form), msg = $('.pd__msg', form), vdesc = $('.pd__vdesc', form);
  var btn = $('button[type="submit"]', form), reset = $('.pd__reset', form), qty = $('input[name="quantity"]', form), bar = $('.buybar'), barPrice = bar && $('p', bar);
  var base = price.innerHTML, found = null, state = 'ok', last = -2;
  var QMAX = 99;   /* tetto solo di questa prova, perché il carrello è finto: sul sito vero la quantità la controlla il negozio */

  function selected() {
    var s = {};
    attrs.forEach(function (n) { var r = form.querySelector('input[name="' + n + '"]:checked'); s[n] = r ? r.value : ''; });
    return s;
  }
  function fits(v, s, skip) {
    return attrs.every(function (n) { return n === skip || !s[n] || v.a[n] === '' || v.a[n] === s[n]; });
  }
  /* quantità valida: un intero fra il minimo e il tetto, qualunque cosa ci sia scritta nel campo */
  function howMany() { var min = parseInt(qty.min, 10) || 1, q = parseInt(qty.value, 10); return Math.min(QMAX, Math.max(min, isNaN(q) ? min : q)); }
  function update() {
    var s = selected(), all = attrs.every(function (n) { return s[n]; }), any = attrs.some(function (n) { return s[n]; });
    /* una scelta resta attiva solo se porta a una variante che esiste, date le altre scelte */
    attrs.forEach(function (n) {
      $$('input[name="' + n + '"]', form).forEach(function (r) {
        var ok = vars.some(function (v) { return (v.a[n] === '' || v.a[n] === r.value) && fits(v, s, n); });
        r.disabled = !ok && !r.checked;
      });
    });
    found = attrs.length && all ? (vars.filter(function (v) { return fits(v, s); })[0] || null) : null;
    var unit = data.simple ? data.price : (found ? found.p : null);
    if (found) {
      price.innerHTML = found.r > found.p
        ? '<del><span class="vh">Prezzo originale: </span>' + euro(found.r) + '</del><ins><span class="vh">Prezzo attuale: </span>' + euro(found.p) + '</ins>'
        : euro(found.p);
    } else price.innerHTML = base;
    if (barPrice) barPrice.innerHTML = price.innerHTML;
    state = data.simple ? 'ok' : !all ? 'choose' : !found ? 'none' : !found.s ? 'out' : 'ok';
    msg.textContent = state === 'none' ? data.t.none : state === 'out' ? (found.d || data.t.out) : '';
    if (vdesc) { vdesc.textContent = found && found.t ? found.t : ''; vdesc.hidden = !(found && found.t); }
    total.textContent = unit === null ? '–' : euro(unit * howMany());
    btn.setAttribute('aria-disabled', state === 'none' || state === 'out' ? 'true' : 'false');   /* finché manca una scelta il bottone resta pieno: al clic dice cosa manca */
    if (reset) reset.hidden = !any;
    /* la foto segue la foto della variante, come fa WooCommerce: quando cambia (un'altra variante con un'altra foto, una variante
       senza foto sua, nessuna variante dopo «Svuota») si va alla nuova o si torna alla prima; se resta la stessa (cambio di quantità,
       due varianti con la stessa foto) non si tocca quella che la persona sta guardando.  -2 = nessuna variante, -1 = foto principale */
    var img = found ? found.i : -2;
    if (img !== last) { show(img >= 0 ? img : 0); last = img; }
  }
  qty.addEventListener('change', function () { qty.value = howMany(); });   /* a campo lasciato, quello che si legge è quello che si compra */
  form.addEventListener('change', update);
  form.addEventListener('reset', function () { w.setTimeout(update, 0); });
  $$('.qty button', form).forEach(function (b) {
    b.addEventListener('click', function () {
      qty.value = howMany() + (b.hasAttribute('data-plus') ? 1 : -1); qty.value = howMany(); update();
    });
  });
  qty.addEventListener('input', update);
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (state !== 'ok') { msg.textContent = state === 'choose' ? data.t.choose : state === 'none' ? data.t.none : (found && found.d) || data.t.out; msg.focus(); return; }
    qty.value = howMany(); update();
    if (w.FassiProva) w.FassiProva.add(howMany(), data.simple ? data.price : found.p);
  });
  update();

  /* ---- barra d'acquisto del telefono: compare quando il bottone esce dallo schermo ---- */
  if (bar && 'IntersectionObserver' in w) {
    var away = false, barState = function () { bar.classList.toggle('on', away && w.scrollY > 200); };
    new IntersectionObserver(function (es) {
      es.forEach(function (e) { away = !e.isIntersecting; }); barState();
    }, { threshold: 0 }).observe(btn);
    w.addEventListener('scroll', barState, { passive: true });
  }
})();
