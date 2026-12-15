/* Gelateria Fassi — prova di redesign. Nessuna libreria. */
(function () {
  var d = document, w = window;
  var RM = w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var clamp = function (v, a, b) { return Math.min(b, Math.max(a, v)); };
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  w.__fassi = true;   /* lo script è partito: le comparse possono restare attive (vedi il controllo in <head>) */

  /* ---- avviso e carrello della prova: niente parte davvero verso il sito ---- */
  var toast = $('.toast'), toastT = 0, cartN = 0, cartSum = 0;
  var euro = function (n) {
    var p = n.toFixed(2).split('.'), i = p[0], out = '';
    while (i.length > 3) { out = '.' + i.slice(-3) + out; i = i.slice(0, -3); }
    return i + out + ',' + p[1] + ' €';
  };
  function say(t) {
    if (!toast || !t) return;
    toast.textContent = t; toast.classList.add('on'); w.clearTimeout(toastT);
    toastT = w.setTimeout(function () { toast.classList.remove('on'); }, 3600);
  }
  function addToCart(qty, unit) {
    var c = $('.cart'); cartN += qty; cartSum += qty * (unit || 0);
    if (c) {
      $('b', c).textContent = cartN; var t = $('.txt', c); if (t) t.textContent = euro(cartSum);
      c.setAttribute('aria-label', 'Carrello: ' + cartN + (cartN === 1 ? ' prodotto, ' : ' prodotti, ') + euro(cartSum));
    }
    say(toast && toast.getAttribute('data-added'));
  }
  w.FassiProva = { say: say, add: addToCart, euro: euro };
  var cartLink = $('.cart');
  if (cartLink) cartLink.addEventListener('click', function (e) { e.preventDefault(); say(toast && toast.getAttribute('data-cart')); });
  $$('a[data-cart]').forEach(function (a) {
    a.addEventListener('click', function (e) { e.preventDefault(); var li = a.closest('[data-price]'); addToCart(1, li ? parseFloat(li.getAttribute('data-price')) : 0); });
  });

  /* ---- pannelli aperti (menu, ingrandimento): la pagina dietro resta ferma e il Tab gira dentro ---- */
  function lock(cls, on) {
    if (on) d.documentElement.style.setProperty('--sbw', (w.innerWidth - d.documentElement.clientWidth) + 'px');
    d.body.classList.toggle(cls, on);
  }
  function cycle(e, els) {
    if (e.key !== 'Tab' || !els.length) return;
    var first = els[0], last = els[els.length - 1], a = d.activeElement;
    if (els.indexOf(a) < 0) { e.preventDefault(); first.focus(); }
    else if (e.shiftKey && a === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && a === last) { e.preventDefault(); first.focus(); }
  }

  /* ---- testata e menu ---- */
  var top = $('.top'), burger = $('.burger'), menu = $('#menu');
  function setMenu(on) {
    menu.classList.toggle('on', on); lock('menu-on', on);
    burger.setAttribute('aria-expanded', on ? 'true' : 'false');
    burger.querySelector('b').textContent = on ? 'Chiudi' : 'Menu';
    if (on) { var a = $('.menu__big a', menu); if (a) a.focus({ preventScroll: true }); } else burger.focus({ preventScroll: true });
  }
  if (burger && menu) {
    burger.addEventListener('click', function (e) { e.preventDefault(); setMenu(!menu.classList.contains('on')); });
    burger.addEventListener('keydown', function (e) { if (e.key === ' ') { e.preventDefault(); setMenu(!menu.classList.contains('on')); } });   /* è un link che fa da bottone */
    d.addEventListener('keydown', function (e) {
      if (!menu.classList.contains('on')) return;
      if (e.key === 'Escape') setMenu(false);
      /* a menu aperto restano raggiungibili la testata (che resta visibile sopra) e le voci del menu; dall'ultima voce si torna alla prima */
      else cycle(e, $$('a[href],button', top).concat($$('a[href]', menu)).filter(function (a) { return a.offsetParent !== null; }));
    });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  }

  /* ---- comparse allo scroll ---- */
  if ('IntersectionObserver' in w && !RM) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px', threshold: 0.01 });
    $$('[data-r]').forEach(function (el) { io.observe(el); });
  } else $$('[data-r]').forEach(function (el) { el.classList.add('in'); });

  /* ---- ingrandimento delle immagini ---- */
  var lb = $('.lb'), lbImg = lb && $('img', lb), lbCap = lb && $('.cap span', lb), lbBack = null;
  function openLb(btn) {
    var i = $('img', btn); lbImg.src = i.currentSrc || i.src; lbImg.alt = i.alt; lbCap.textContent = btn.getAttribute('data-cap') || i.alt;
    lbBack = btn; lb.classList.add('on'); lb.setAttribute('aria-hidden', 'false'); lock('lb-on', true); $('.lb__x', lb).focus();
  }
  function closeLb() { if (!lb.classList.contains('on')) return; lb.classList.remove('on'); lb.setAttribute('aria-hidden', 'true'); lock('lb-on', false); if (lbBack) lbBack.focus({ preventScroll: true }); }
  if (lb) {
    lb.addEventListener('click', closeLb);
    d.addEventListener('keydown', function (e) { if (!lb.classList.contains('on')) return; if (e.key === 'Escape') closeLb(); else cycle(e, [$('.lb__x', lb)]); });
    $$('[data-zoom]').forEach(function (b) { b.addEventListener('click', function () { if (b.getAttribute('data-moved') === '1') return; openLb(b); }); });
  }

  /* ---- hero: la foto a tutto schermo si stringe in un riquadro ---- */
  var hero = $('[data-hero]'), heroFn = null;
  if (hero && !RM) {
    var stage = $('.hero__stage', hero), frame = $('.hero__frame', hero), over = $('.hero__over', hero), shade = $('.hero__shade', hero), pic = $('img', frame);
    var txt = $('.hero__txt', hero), tl = 0, realA = $('.hero__stage > .hero__ttl a', hero), overA = $('a', over);
    if (realA && overA) {   /* a inizio pagina il link vero sta sotto la foto: il contorno del fuoco lo porta la sua copia chiara */
      realA.addEventListener('focus', function () { overA.classList.add('is-focus'); });
      realA.addEventListener('blur', function () { overA.classList.remove('is-focus'); });
    }
    var mq = w.matchMedia('(min-width:1000px) and (min-height:560px)');
    var sw = 0, sh = 0, cur = 0, tgt = 0, live = false;
    var ease = function (t) { return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
    var measure = function () {
      live = mq.matches; hero.classList.toggle('is-live', live);
      if (!live) { frame.style.cssText = ''; over.style.cssText = ''; shade.style.cssText = ''; pic.style.objectPosition = ''; if (txt) txt.style.opacity = ''; return; }
      sw = stage.clientWidth; sh = stage.clientHeight; over.style.width = sw + 'px'; over.style.height = sh + 'px'; tl = txt ? txt.offsetLeft : sw; draw();
    };
    var draw = function () {
      var e = ease(cur), cw = clamp(sw * 0.3, 300, 620), ch = Math.min(sh * 0.78, cw * 1.36);
      var W = sw + (cw - sw) * e, H = sh + (ch - sh) * e, X = (sw - W) / 2, Y = (sh - H) / 2;
      frame.style.width = W.toFixed(1) + 'px'; frame.style.height = H.toFixed(1) + 'px';
      frame.style.transform = 'translate3d(' + X.toFixed(1) + 'px,' + Y.toFixed(1) + 'px,0)';
      over.style.transform = 'translate3d(' + (-X).toFixed(1) + 'px,' + (-Y).toFixed(1) + 'px,0)';
      shade.style.opacity = (1 - 0.9 * clamp((e - 0.84) / 0.16, 0, 1)).toFixed(3);   /* il velo scuro resta finché il titolo è sopra la foto */
      if (txt) txt.style.opacity = clamp((tl - 14 - (X + W)) / 70, 0, 1).toFixed(3);   /* niente frase tagliata a metà dalla foto */
      hero.classList.toggle('is-moving', cur > 0.04);
    };
    heroFn = function () {
      if (!live) return false;
      var r = hero.getBoundingClientRect(), hh = top ? top.offsetHeight : 0, total = hero.offsetHeight - stage.offsetHeight;
      tgt = clamp((hh - r.top) / (total * 0.86), 0, 1);
      if (Math.abs(tgt - cur) < 0.0004) { if (cur !== tgt) { cur = tgt; draw(); } return false; }
      cur += (tgt - cur) * 0.14; draw(); return true;
    };
    measure(); w.addEventListener('resize', measure);
  }

  /* ---- linea del tempo: anno nella colonna, anni giganti sullo sfondo ---- */
  var stops = $$('.stop'), ghosts = $$('.ghost'), yearBox = $('.rail__year'), capBox = $('.rail__cap'), idx = $$('.rail__idx a'), act = -1;
  function setStop(i) {
    if (i === act || i < 0) return;
    var dir = i > act ? 1 : -1, s = stops[i]; act = i;
    idx.forEach(function (a, k) { if (k === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
    if (capBox) capBox.textContent = s.getAttribute('data-cap');
    if (!yearBox) return;
    var old = $$('.ry', yearBox), nu = d.createElement('span');
    nu.className = 'ry is-in'; nu.textContent = s.getAttribute('data-year'); nu.style.setProperty('--from', (dir * 70) + '%');
    yearBox.appendChild(nu); void nu.offsetWidth; nu.className = 'ry';
    old.forEach(function (o) { o.style.setProperty('--to', (-dir * 70) + '%'); o.className = 'ry is-out'; setTimeout(function () { if (o.parentNode) o.parentNode.removeChild(o); }, 950); });
  }
  function trackStops() {
    if (!stops.length) return;
    var mid = w.innerHeight * 0.5, i = 0;
    stops.forEach(function (s, k) { if (s.getBoundingClientRect().top <= mid) i = k; });
    setStop(i);
    if (RM) return;
    ghosts.forEach(function (g) {
      var r = g.parentNode.getBoundingClientRect();
      if (r.bottom < -200 || r.top > w.innerHeight + 200) return;
      /* lo spostamento segue la posizione del numero e non lo porta mai oltre il bordo alto del capitolo, dove verrebbe tagliato */
      var p = (r.top + g.offsetTop + g.offsetHeight * 0.5 - w.innerHeight * 0.5) / w.innerHeight;
      g.style.transform = 'translate3d(0,' + Math.max(p * -90, -g.offsetTop).toFixed(1) + 'px,0)';
    });
  }

  /* ---- Prodotti: parola gigante che scorre di lato ---- */
  var gw = $('.ghostword');
  function trackWord() { if (gw && !RM) gw.style.transform = 'translate3d(' + (-w.scrollY * 0.22).toFixed(1) + 'px,0,0)'; }

  /* ---- un solo ciclo per tutto ciò che segue lo scroll ---- */
  var ticking = false;
  function frameLoop() {
    ticking = false;
    if (top) top.classList.toggle('is-stuck', w.scrollY > 8);
    trackStops(); trackWord();
    if (heroFn && heroFn()) requestTick();
  }
  function requestTick() { if (!ticking) { ticking = true; w.requestAnimationFrame(frameLoop); } }
  w.addEventListener('scroll', requestTick, { passive: true });
  w.addEventListener('resize', requestTick);
  requestTick();

  /* ---- striscia delle pubblicità: trascinamento, cursore, avanzamento ---- */
  $$('.arch').forEach(function (arch) {
    var track = $('.arch__track', arch), bar = $('.arch__bar i', arch), num = $('.arch__n', arch), cur = $('.arch__cur', arch), items = $$('.arch__item', arch);
    var down = false, sx = 0, sl = 0, moved = 0, vel = 0, lastX = 0, glide = 0;
    function progress() {
      var max = track.scrollWidth - track.clientWidth, p = max > 0 ? track.scrollLeft / max : 0, bw = bar.parentNode.clientWidth;
      bar.style.transform = 'translate3d(' + (p * (bw - bar.offsetWidth)).toFixed(1) + 'px,0,0)';
      var n = Math.round(p * (items.length - 1)) + 1;
      num.textContent = (n < 10 ? '0' : '') + n + ' / ' + (items.length < 10 ? '0' : '') + items.length;
    }
    track.addEventListener('scroll', progress, { passive: true }); w.addEventListener('resize', progress); progress();
    track.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0) return;
      down = true; moved = 0; sx = lastX = e.clientX; sl = track.scrollLeft; vel = 0; w.cancelAnimationFrame(glide);
      items.forEach(function (it) { $('button', it).setAttribute('data-moved', '0'); });
      if (cur) cur.classList.add('dn');
    });
    w.addEventListener('pointermove', function (e) {
      if (cur && e.pointerType === 'mouse') { cur.style.setProperty('--x', e.clientX + 'px'); cur.style.setProperty('--y', e.clientY + 'px'); }
      if (!down) return;
      var dx = e.clientX - sx; moved = Math.max(moved, Math.abs(dx)); vel = e.clientX - lastX; lastX = e.clientX;
      if (moved > 5) { track.classList.add('is-drag'); track.scrollLeft = sl - dx; e.preventDefault(); }
    });
    w.addEventListener('pointerup', function () {
      if (!down) return; down = false; track.classList.remove('is-drag'); if (cur) cur.classList.remove('dn');
      if (moved > 5) {
        items.forEach(function (it) { $('button', it).setAttribute('data-moved', '1'); });
        setTimeout(function () { items.forEach(function (it) { $('button', it).setAttribute('data-moved', '0'); }); }, 60);
        var v = vel; (function g() { if (Math.abs(v) < 0.4) return; track.scrollLeft -= v; v *= 0.93; glide = w.requestAnimationFrame(g); })();
      }
    });
    track.addEventListener('dragstart', function (e) { e.preventDefault(); });
    if (cur) {
      track.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') cur.classList.add('on'); });
      track.addEventListener('pointerleave', function () { cur.classList.remove('on'); });
    }
  });

  /* ---- Prodotti: categorie e ordinamento ---- */
  var grid = $('.grid'), tabs = $$('.tab'), sel = $('#ordina'), count = $('#conta');
  if (grid) {
    var cards = $$('.p', grid), cat = 'tutti', busy = 0, lastMode = sel ? sel.value : '';
    var CAN = { menu_order: 1, price: 1, 'price-desc': 1 };   /* gli altri ordini dipendono dai dati del negozio: nella prova non si possono mostrare */
    var apply = function () {
      var list = cards.slice(), mode = sel ? sel.value : 'menu_order', n = 0;
      if (mode === 'price') list.sort(function (a, b) { return a.dataset.price - b.dataset.price; });
      else if (mode === 'price-desc') list.sort(function (a, b) { return b.dataset.price - a.dataset.price; });
      else list.sort(function (a, b) { return a.dataset.i - b.dataset.i; });
      var flat = mode === 'price' || mode === 'price-desc' || cat !== 'tutti';   /* le schede grandi stanno solo nella vista di partenza: altrove la griglia è uniforme */
      list.forEach(function (c) {
        var ok = cat === 'tutti' || (' ' + c.dataset.cat + ' ').indexOf(' ' + cat + ' ') > -1;
        c.hidden = !ok; if (ok) n++; c.classList.toggle('p--feat', c.dataset.feat === '1' && !flat); grid.appendChild(c);
      });
      if (count) count.textContent = n + (n === 1 ? ' prodotto' : ' prodotti');
    };
    var change = function () {
      w.clearTimeout(busy);
      if (RM) { apply(); return; }
      grid.classList.add('is-out');
      busy = w.setTimeout(function () { apply(); cards.forEach(function (c) { c.classList.add('in'); }); grid.classList.remove('is-out'); }, 290);
    };
    tabs.forEach(function (t) {
      t.addEventListener('click', function () {
        cat = t.dataset.cat; tabs.forEach(function (x) { x.setAttribute('aria-pressed', x === t ? 'true' : 'false'); }); change();
      });
    });
    if (sel) sel.addEventListener('change', function () {
      if (!CAN[sel.value]) { sel.value = lastMode; say(toast && toast.getAttribute('data-sort')); return; }
      lastMode = sel.value; change();
    });
  }
})();
