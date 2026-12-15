# Genera storia.html e prodotti.html (file unici, con immagini e caratteri dentro).
# Uso:  python -I genera.py        dalla cartella sorgenti/
# Legge dalle copie delle pagine vere in ../sito-attuale/ i testi della Storia e nomi, prezzi e link dei prodotti:
# per aggiornarli basta riscaricare le tre pagine e rilanciare. Sono invece trascritti a mano qui sotto, dal sito
# del 14/12/2026, e vanno aggiornati a mano: voci di menu, eventi in testata, piede (indirizzi, social, riga societaria).
import sys, os, re, io, html, base64, json
from PIL import Image
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
Image.MAX_IMAGE_PIXELS = None
QUI = os.path.dirname(os.path.abspath(__file__))
SU = os.path.dirname(QUI)
SITE = "https://www.gelateriafassi.com"
E = lambda s: html.escape(s, quote=True)
rd = lambda *p: open(os.path.join(*p), encoding="utf-8", errors="replace").read()
cl = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
def clnb(s):
    """Come cl, ma conserva gli spazi non separabili: WooCommerce li mette fra la cifra e «€», così il prezzo non va a capo."""
    s = re.sub(r"[ \t\r\n\f\v]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s)))
    return re.sub(r" ?  ?", " ", s).strip(" ")

def inline(s):
    """Tiene solo <strong> ed <em>, normalizza gli spazi."""
    s = re.sub(r"<(/?)(strong|b)\b[^>]*>", r"<\1strong>", s); s = re.sub(r"<(/?)(em|i)\b[^>]*>", r"<\1em>", s)
    s = re.sub(r"<(?!/?(strong|em)>)[^>]+>", "", s); s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+</strong>", "</strong> ", s); s = re.sub(r"<strong>\s+", " <strong>", s); s = re.sub(r"</strong>\s*<strong>", " ", s)
    s = re.sub(r"\s+([,.;:])", r"\1", s); s = re.sub(r"\s+", " ", s).strip()
    return s.replace("&", "&amp;")

# ---------------------------------------------------------------- immagini
def uri(data, mime): return "data:%s;base64,%s" % (mime, base64.b64encode(data).decode())
PESO = {"n": 0, "kb": 0}
def foto(rel, maxw=None, maxh=None, q=80, bianco=False):
    im = Image.open(os.path.join(QUI, "img", rel))
    if im.mode in ("P", "LA", "RGBA") or "transparency" in im.info:
        im = im.convert("RGBA"); fondo = Image.new("RGBA", im.size, (255, 255, 255, 255)); fondo.alpha_composite(im); im = fondo
    im = im.convert("RGB")
    if bianco: im = im.point(lambda v: 255 if v >= 249 else round(v * 255 / 249))  # fondo quasi bianco -> bianco pieno
    w, h = im.size; k = min(1, (maxw or w) / w, (maxh or h) / h)
    if k < 1: im = im.resize((round(w * k), round(h * k)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True, progressive=True)
    PESO["n"] += 1; PESO["kb"] += len(b.getvalue()) // 1024
    return uri(b.getvalue(), "image/jpeg"), im.size[0], im.size[1]
def grezzo(rel, mime): return uri(open(os.path.join(QUI, "img", rel), "rb").read(), mime)
def img(rel, alt, cls="", **kw):
    u, w, h = foto(rel, **kw)
    return '<img src="%s" alt="%s" width="%d" height="%d" decoding="async"%s>' % (u, E(alt), w, h, (' class="%s"' % cls) if cls else "")

FRECCIA = '<svg viewBox="0 0 22 10" aria-hidden="true"><path d="M0 5h20M16 1l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'
LOGO = grezzo("palazzo/gelateira-fassi-logo.svg", "image/svg+xml")
EMBLEMA = grezzo("palazzo/palazzo-del-freddo.png", "image/png")

# ---------------------------------------------------------------- caratteri
_CAR = []
def caratteri():
    if _CAR: return _CAR[0]
    out = []
    for fam, f, st, wt in (("Cormorant Garamond", "cormorant.woff2", "normal", "300 700"), ("Cormorant Garamond", "cormorant-i.woff2", "italic", "300 700"), ("Jost", "jost.woff2", "normal", "300 800"), ("Jost", "jost-i.woff2", "italic", "300 800")):
        out.append('@font-face{font-family:"%s";font-style:%s;font-weight:%s;font-display:swap;src:url(%s) format("woff2")}' % (fam, st, wt, uri(open(os.path.join(QUI, "fonts", f), "rb").read(), "font/woff2")))
    _CAR.append("\n".join(out)); return _CAR[0]

# ---------------------------------------------------------------- contenuti della Storia
def leggi_storia():
    raw = rd(SU, "sito-attuale", "storia.html"); b = raw[raw.find("<h1"):]
    S = {"h1": cl(re.search(r"<h1[^>]*>(.*?)</h1>", b, re.S).group(1)), "h2": cl(re.search(r"<h2[^>]*>(.*?)</h2>", b, re.S).group(1))}
    S["title"] = cl(re.search(r"<title>(.*?)</title>", raw, re.S).group(1)); S["desc"] = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', raw).group(1))
    caps = []
    for it in re.split(r'<div class="elementor-toggle-item">', b)[1:5]:
        head = re.search(r"<a[^>]*elementor-toggle-title[^>]*>(.*?)</a>", it, re.S).group(1)
        riass = re.search(r'<p class="sottotitolo-storia">(.*?)</p>', head, re.S)
        parts = [cl(x) for x in re.split(r"<[^>]+>", head.replace(riass.group(0), "")) if cl(x)]
        ps = [inline(p) for p in re.findall(r'<p class="p1"[^>]*>(.*?)</p>', it, re.S)]
        caps.append({"titolo": parts[0], "sotto": re.sub(r"^[-–]\s*", "", " ".join(parts[1:])), "riassunto": inline(riass.group(1)), "p": [p for p in ps if p]})
    S["cap"] = caps
    gal = {}
    for a in re.findall(r'<a[^>]*class="[^"]*e-gallery-item[^"]*"[^>]*>', raw):
        gal[re.search(r'href="([^"]+)"', a).group(1).split("/")[-1]] = html.unescape(re.search(r'data-elementor-lightbox-title="([^"]*)"', a).group(1))
    S["gal"] = gal
    pb = b[b.find("Pattern palazzo"):]
    S["pdf_h3"] = cl(re.search(r"<h3[^>]*>(.*?)</h3>", pb, re.S).group(1)); S["pdf_h4"] = cl(re.search(r"<h4[^>]*>(.*?)</h4>", pb, re.S).group(1))
    bt = re.search(r'<a[^>]*href="([^"]+)"[^>]*>\s*(?:<span[^>]*>\s*)*<span class="elementor-button-text">(.*?)</span>', pb, re.S)
    S["pdf_link"], S["pdf_btn"] = bt.group(1), cl(bt.group(2))
    assert [len(c["p"]) for c in caps] == [1, 2, 2, 2], [len(c["p"]) for c in caps]
    assert len(gal) == 11, len(gal)
    return S

# ---------------------------------------------------------------- contenuti dei Prodotti
def leggi_prodotti():
    P = []
    for n in ("prodotti.html", "prodotti-pagina-2.html"):
        r = rd(SU, "sito-attuale", n)
        for cls, body in re.findall(r'<li[^>]*class="([^"]*\btype-product\b[^"]*)"[^>]*>(.*?)</li>', r, re.S):
            pid = re.search(r"\bpost-(\d+)\b", cls).group(1)
            tit = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"woocommerce-loop-product__title[^>]*>(.*?)</h2>", body, re.S).group(1))).strip()
            coda = body[body.find("</h2>") + 5:]
            prezzo = clnb(re.search(r'<span class="price">(.*?)</span>\s*</span>\s*(?:</span>)?', coda, re.S).group(0))
            sub = re.search(r'<span class="subprice">(.*?)</span>', coda, re.S)
            bt = re.search(r'<a href="([^"]+)"[^>]*class="button [^"]*"[^>]*aria-label="([^"]*)"[^>]*>(.*?)</a>', coda, re.S)
            nota = re.search(r'<p style="color:#900042[^"]*">(.*?)</p>', body, re.S)
            saldo = re.search(r'<span class="onsale">(.*?)</span>', body, re.S)
            f = [x for x in os.listdir(os.path.join(QUI, "img", "prodotti")) if x.startswith(pid + ".")][0]
            href = html.unescape(bt.group(1)); href = href if href.startswith("http") else SITE + href
            P.append({"pid": pid, "titolo": tit, "link": re.search(r'<a href="([^"]+)"', body).group(1), "prezzo": prezzo, "sub": clnb(sub.group(1)) if sub else "", "saldo": cl(saldo.group(1)) if saldo else "", "nota": cl(nota.group(1)) if nota else "", "cat": sorted(set(re.findall(r"product_cat-([a-z0-9-]+)", cls)) - {"prodotti"}), "href": href, "aria": html.unescape(bt.group(2)), "btn": cl(bt.group(3)), "file": "prodotti/" + f, "num": float(re.search(r"(\d+),(\d+)", prezzo).group(0).replace(",", "."))})
        if n == "prodotti.html":
            ordi = re.findall(r'<option value="([^"]*)"[^>]*>(.*?)</option>', re.search(r"<select[^>]*orderby.*?</select>", r, re.S).group(0), re.S)
            h1 = cl(re.search(r"<h1[^>]*>(.*?)</h1>", r, re.S).group(1)); title = cl(re.search(r"<title>(.*?)</title>", r, re.S).group(1))
            dm = re.search(r'<meta name="description" content="([^"]*)"', r)
    assert len(P) == 20, len(P)
    return P, [(v, cl(t)) for v, t in ordi], h1, title, (html.unescape(dm.group(1)) if dm else "")

# ---------------------------------------------------------------- pezzi comuni
MENU = [("Prodotti", "prodotti.html"), ("Promo", SITE + "/categoria-prodotto/prodotti/promo/"), ("Gadget", SITE + "/categoria-prodotto/gadget/"), ("Palazzo del Freddo", SITE + "/palazzo-del-freddo/"), ("La storia", "storia.html"), ("Franchising", SITE + "/franchising/"), ("Tour", SITE + "/fassi-tour-palazzo-del-freddo/"), ("Contatti", SITE + "/contatti/")]
EVENTI = [("12 dic – Degustazione Fischietto", SITE + "/prodotto/degustazione-fischietto/"), ("13 dic – Fassi Tour", SITE + "/prodotto/fassi-tour-degustazione/"), ("20 dic – Festa di Natale", SITE + "/prodotto/festa-natale-2026/")]
PIEDE_MENU = [("Home", SITE + "/"), ("I Prodotti", "prodotti.html"), ("La Storia", "storia.html"), ("Palazzo del Freddo", SITE + "/palazzo-del-freddo/"), ("Franchising", SITE + "/franchising/"), ("Tour e didattica", SITE + "/tour-e-didattica/"), ("Scuola di scrittura", "https://storygenius.it/"), ("Contatti", SITE + "/contatti/")]

NUOVA = ' target="_blank" rel="noopener"'   # i sette link che sul sito si aprono in una nuova scheda (social, Scuola di scrittura, Privacy e Cookie policy)

def testata(qui, url_it):
    cur = lambda u: ' aria-current="page"' if u == qui else ""
    big = "".join('<li style="--i:%d"><a href="%s"%s>%s</a></li>' % (i, u, cur(u), E(t)) for i, (t, u) in enumerate(MENU))
    ev = "".join('<li><a href="%s">%s</a></li>' % (u, E(t)) for t, u in EVENTI)
    return f'''<a class="skip" href="#content">Vai al contenuto</a>
<header class="top">
  <div class="top__l">
    <a class="burger" href="#menu" role="button" aria-expanded="false" aria-controls="menu"><i></i><b>Menu</b></a>
    <a class="pill pill--s" href="prodotti.html"{cur("prodotti.html")}><span data-t="Prodotti">Prodotti</span></a>
  </div>
  <a class="top__logo" href="{SITE}/"><img src="{LOGO}" alt="Logo Gelateria Fassi" width="127" height="160"></a>
  <div class="top__r">
    <a href="{url_it}" aria-label="Lingua: italiano">IT</a>
    <a href="{SITE}/mio-account" aria-label="Il mio account"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="6.5" r="3.6" fill="none" stroke="currentColor" stroke-width="1.2"/><path d="M2.6 18.4c.9-3.9 3.8-6 7.4-6s6.5 2.1 7.4 6" fill="none" stroke="currentColor" stroke-width="1.2"/></svg></a>
    <a class="cart" href="#" role="button" aria-label="Carrello: 0 prodotti, 0,00 €"><span class="txt">0,00 €</span><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3.5 6.5h13l-1 11h-11z" fill="none" stroke="currentColor" stroke-width="1.2"/><path d="M7 8.5V5.4a3 3 0 0 1 6 0v3.1" fill="none" stroke="currentColor" stroke-width="1.2"/></svg><b>0</b></a>
  </div>
</header>
<nav class="menu" id="menu" aria-label="Menu principale">
  <a class="menu__x link" href="#content">Chiudi</a>
  <ul class="menu__big">{big}</ul>
  <div class="menu__side">
    <div><p class="lab">Eventi</p><ul>{ev}</ul></div>
    <div><p class="lab">Dove siamo</p><p>Via Principe Eugenio 65/67, Roma</p></div>
    <div><p class="lab">Social</p><ul><li><a href="https://www.instagram.com/fassi_1880/"{NUOVA}>Instagram</a></li><li><a href="https://www.facebook.com/GFassi1880/"{NUOVA}>Facebook</a></li><li><a href="https://www.tripadvisor.it/Restaurant_Review-g187791-d1023845-Reviews-Palazzo_del_Freddo_Giovanni_Fassi-Rome_Lazio.html"{NUOVA}>TripAdvisor</a></li></ul></div>
  </div>
</nav>'''

def piede():
    m = "".join('<li><a href="%s"%s>%s</a></li>' % (u, NUOVA if "storygenius" in u else "", E(t)) for t, u in PIEDE_MENU)
    return f'''<footer class="foot">
  <p class="foot__claim" data-r>Dal 1880 il gelato di Roma</p>
  <div class="foot__cols">
    <div data-r><p class="lab">Menu</p><ul>{m}</ul></div>
    <div data-r style="--d:.08s"><p class="lab">Roma</p><p>Via Principe Eugenio 65/67, 00185 Roma</p><p><a href="tel:+39064464740">Tel +39 06 4464740</a></p><p><a href="tel:+390649383354">Fax +39 06 49383354</a></p><p><a href="mailto:fassicomunicazione@palazzodelfreddo.it">fassicomunicazione@palazzodelfreddo.it</a></p></div>
    <div data-r style="--d:.16s"><p class="lab">Seoul</p><p>Palazzo del Freddo Corea 2f, 131-1<br>Namyoung-Doung, Yongsan-Gu, Seoul 140-780, Korea.</p></div>
    <div data-r style="--d:.24s"><p class="lab">Social</p><ul><li><a href="https://www.instagram.com/fassi_1880/"{NUOVA}>@fassi_1880</a></li><li><a href="https://www.facebook.com/GFassi1880/"{NUOVA}>@GFassi1880</a></li><li><a href="https://www.tiktok.com/@gelateria_fassi"{NUOVA}>TikTok</a></li></ul></div>
  </div>
  <div class="foot__legal">
    <ul><li><a href="{SITE}/privacy-policy/"{NUOVA}>Privacy Policy</a></li><li><a href="{SITE}/cookie-policy/"{NUOVA}>Cookie policy</a></li><li><a href="{SITE}/termini-e-condizioni/">Termini e condizioni</a></li></ul>
    <p>© 2026 Palazzo del Freddo G. Fassi S.r.l. | Via Principe Eugenio 65/67, Roma | REA RM598313 Cap.Soc. 293.734,00 C.F. e n° iscrizione Reg. imp. 07158090584 P.IVA 01704331006 | Tutti i diritti riservati.</p>
  </div>
</footer>
<div class="lb" role="dialog" aria-modal="true" aria-label="Immagine ingrandita" aria-hidden="true"><button class="lb__x" type="button" aria-label="Chiudi">×</button><img src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" alt=""><p class="cap"><i></i><span></span></p></div>'''

# avviso che compare al posto dell'aggiunta vera al carrello: esiste solo in questa prova
AVVISO = ('<div class="toast" role="status" aria-live="polite" data-added="Prova grafica: sul sito vero il prodotto va nel carrello."'
          ' data-cart="Prova grafica: sul sito vero qui si apre il carrello." data-sort="Prova grafica: questo ordine funziona solo sul sito vero."></div>')

def pagina(nome, title, desc, canonical, corpo, sub="", css_extra="", js_extra="", coda=""):
    """sub = sottocartella in cui scrivere (i link alle due pagine principali vengono risaliti di un livello)"""
    css = caratteri() + "\n" + rd(QUI, "stile.css") + css_extra; js = rd(QUI, "script.js")
    if js_extra: js += "\n</script>\n<script>\n" + js_extra
    doc = f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>{(chr(10) + '<meta name="description" content="%s">' % E(desc)) if desc else ""}
<link rel="canonical" href="{canonical}">
<meta name="robots" content="noindex">
<!-- PROVA GRAFICA. Sul sito vero restano quelli del tema: Google Tag Manager GTM-P7JHRXL, pixel di Meta (PixelYourSite),
     banner cookie di iubenda, dati strutturati di Rank Math, hreflang di WPML. Qui non sono caricati per non sporcare i dati. -->
<script>/* le comparse nascondono i blocchi solo se lo script di fondo pagina parte davvero: se dopo 3 secondi non è partito (script ritardato o bloccato) tutto torna visibile */
document.documentElement.className += " js"; setTimeout(function () {{ if (!window.__fassi) {{ document.documentElement.className = document.documentElement.className.replace(" js", ""); var h = document.querySelector("[data-hero]"); if (h) h.className = h.className.replace(" is-live", ""); }} }}, 3000);</script>
<style>
{css}
</style>
</head>
<body>
{testata(nome, canonical)}
<main id="content">
{corpo}
</main>
{piede()}
{coda or AVVISO}
<script>
{js}
</script>
</body>
</html>
'''
    if sub: doc = doc.replace('href="prodotti.html', 'href="../prodotti.html').replace('href="storia.html', 'href="../storia.html')
    out = os.path.join(SU, sub, nome); os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8", newline="\n").write(doc)
    if not sub: print("scritto", nome, round(os.path.getsize(out) / 1e6, 2), "MB")
    return os.path.getsize(out)

# ---------------------------------------------------------------- STORIA
def fig(rel, alt, cap, cls, ratio, zoom=False, d=0, pos=None, **kw):
    kw.setdefault("maxw", 1300); kw.setdefault("q", 78)
    u, w, h = foto(rel, **kw); st = ' style="object-position:%s"' % pos if pos else ""
    im = '<img src="%s" alt="%s" width="%d" height="%d" decoding="async"%s>' % (u, E(alt), w, h, st)
    box = ('<button type="button" class="fig__img %s" data-r="img" data-zoom data-cap="%s" aria-label="Ingrandisci: %s" style="--d:%ss">%s</button>' % (ratio, E(cap), E(cap), d, im)) if zoom else ('<div class="fig__img %s" data-r="img" style="--d:%ss">%s</div>' % (ratio, d, im))
    return '<figure class="fig %s">%s<figcaption class="cap"><i></i><span>%s</span></figcaption></figure>' % (cls, box, E(cap))

def storia():
    S = leggi_storia(); c = S["cap"]
    # Il capitolo «Tra le due guerre» è diviso in due tappe (1928 e 1946). La seconda parla di guerra e dopoguerra:
    # la sua etichetta riprende le parole del sottotitolo del sito («…alla ripresa postbellica»). È una proposta da confermare.
    DOPO = "La ripresa postbellica"; assert "ripresa postbellica" in c[2]["sotto"], c[2]["sotto"]
    tappe = [("t-1880", "1880", c[0], c[0]["titolo"]), ("t-1900", "1900", c[1], c[1]["titolo"]), ("t-1928", "1928", c[2], c[2]["titolo"]), ("t-1946", "1946", c[2], DOPO), ("t-oggi", "Oggi", c[3], c[3]["titolo"])]
    testa = lambda k: '<header class="stop__head" data-r><h3>%s</h3><p class="stop__sub">%s</p></header>' % (E(k["titolo"]), E(k["sotto"][0].upper() + k["sotto"][1:]))
    apri = lambda i, extra="": '<article class="stop%s" id="%s" data-year="%s" data-cap="%s" aria-label="%s">\n<span class="ghost" aria-hidden="true">%s</span>\n<p class="stop__year" aria-hidden="true">%s</p>' % (extra, tappe[i][0], tappe[i][1], E(tappe[i][3]), tappe[i][1], tappe[i][1], tappe[i][1])
    hero_u, hw, hh = foto("palazzo/Palazzo_del_Freddo_05_01_2020.jpg", q=84)
    crumbs = lambda tab="": '<p class="crumbs"><a href="%s/"%s>Home</a> - Storia</p>' % (SITE, tab)
    h1 = "<h1><em>La</em> <span>Storia</span></h1>"
    assert S["h1"] == "La Storia", S["h1"]
    A = []
    # lo script subito dopo l'apertura mette la hero nella forma «viva» prima del primo disegno (stesse condizioni di script.js),
    # così la pagina non si apre per un attimo nella forma ferma per poi saltare
    A.append(f'''<section class="hero" data-hero><script>(function(h){{if(matchMedia("(min-width:1000px) and (min-height:560px)").matches&&!matchMedia("(prefers-reduced-motion: reduce)").matches)h.className+=" is-live"}})(document.currentScript.parentNode)</script>
  <div class="hero__stage">
    <div class="hero__ttl">{crumbs()}{h1}</div>
    <div class="hero__txt"><h2>{E(S["h2"])}</h2><p class="cap"><i></i><span>Palazzo del Freddo, via Principe Eugenio 65/67, Roma</span></p></div>
    <figure class="hero__frame">
      <img src="{hero_u}" alt="La facciata del Palazzo del Freddo Giovanni Fassi, a Roma" width="{hw}" height="{hh}" fetchpriority="high" decoding="async">
      <span class="hero__shade"></span>
      <div class="hero__over" aria-hidden="true"><div class="hero__ttl">{crumbs(' tabindex="-1"')}<p class="h1" role="presentation">{h1.replace("<h1>", "").replace("</h1>", "")}</p></div><span class="hero__cue"><i></i>Scorri</span></div>
    </figure>
  </div>
</section>''')
    # --- linea del tempo
    idx = "".join('<li><a href="#%s">%s</a></li>' % (t[0], t[1]) for t in tappe)
    ads = [("telegelato-giuseppina.jpeg", "con un aeroplano"), ("palazzo-del-freddo-frutta.jpeg", "con un ramo carico di frutta"), ("uova-marsala.jpeg", "con uova, gelato e una bottiglia di Marsala"), ("telegelato-spiaggia.jpeg", "con due bagnanti sotto l'ombrellone"), ("refrigerio.jpeg", "con una coppa di gelato e il contenitore del Telegelato"), ("telegelato-asporto.jpeg", "con viaggiatori accanto a un treno"), ("palazzo-del-freddo-bambini.jpeg", "con un bambino che mangia il gelato"), ("telegelato.jpeg", "con il Palazzo del Freddo e le città dove arriva"), ("palazzo-del-freddo-ferragosto.jpeg", "con una donna in abito da spiaggia"), ("palazzo-del-freddo-cassata-frutta-fresca.jpeg", "con un piatto di frutta")]
    strip = ""
    for f, come in ads:
        cap = S["gal"][f]; u, w, h = foto("archivio/" + f, maxh=1000, q=76)
        strip += '<li class="arch__item"><figure><button type="button" data-zoom data-cap="%s" aria-label="Ingrandisci: %s"><img src="%s" alt="Pubblicità d\'epoca «%s», %s" width="%d" height="%d" style="--ar:%.3f" loading="lazy" decoding="async" draggable="false"></button><figcaption class="cap"><i></i><span>%s</span></figcaption></figure></li>' % (E(cap), E(cap), u, E(cap), E(come), w, h, w / h, E(cap))
    T = []
    T.append(apri(0) + testa(c[0]) + f'''
<div class="stop__body"><p class="lead c1-8" data-r>{c[0]["riassunto"]}</p><div class="prose c4-11" data-r><p>{c[0]["p"][0]}</p></div></div>
</article>''')
    T.append(apri(1) + testa(c[1]) + f'''
<div class="stop__body">
<p class="lead c1-7" data-r>{c[1]["riassunto"]}</p>
{fig("archivio/giovanni-fassi-gelatiere-sovrano.jpeg", "Etichetta azzurra «Giovanni Fassi Gelatiere Sovrano», con una corona di gelati su un cuscino", S["gal"]["giovanni-fassi-gelatiere-sovrano.jpeg"], "c8-12 end", "r-wide", zoom=True, d=.1)}
<div class="prose c1-7" data-r><p>{c[1]["p"][0]}</p></div>
{fig("palazzo/la-vecchia-impastatrice.jpg", "Una vecchia impastatrice gialla esposta al Palazzo del Freddo", "La vecchia impastatrice", "c9-12 down", "r-45", pos="82% 50%")}
<div class="prose c4-11" data-r><p>{c[1]["p"][1]}</p></div>
</div>
</article>''')
    T.append(apri(2, " stop--dark") + testa(c[2]) + f'''
<div class="stop__body"><p class="lead c1-8" data-r>{c[2]["riassunto"]}</p><div class="prose c1-7" data-r><p>{c[2]["p"][0]}</p></div></div>
<div class="arch" data-r>
  <ul class="arch__track" tabindex="0" aria-label="Pubblicità d'epoca del Telegelato e del Palazzo del Freddo">{strip}</ul>
  <div class="arch__foot"><div class="arch__bar"><i></i></div><p class="arch__n" aria-hidden="true">01 / 10</p></div>
  <div class="arch__cur" aria-hidden="true"><svg viewBox="0 0 34 12"><path d="M5 1L1 6l4 5M1 6h32M29 1l4 5-4 5" fill="none" stroke="currentColor" stroke-width="1.2"/></svg></div>
</div>
</article>''')
    T.append(apri(3) + f'''
<h3 class="lab stop__kick" data-r>{E(DOPO)}</h3>
<div class="stop__body" style="margin-top:0"><div class="prose prose--cols c-all" data-r><p>{c[2]["p"][1]}</p></div></div>
</article>''')
    T.append(apri(4) + testa(c[3]) + f'''
<div class="stop__body">
<p class="lead c1-8" data-r>{c[3]["riassunto"]}</p>
<div class="prose c1-7" data-r><p>{c[3]["p"][0]}</p></div>
{fig("palazzo/gelateria-fassi-palazzo-del-freddo-roma_17.jpg", "Sanpietrini al cioccolato in una scatola, accanto a una carta «Giovanni Fassi Gelatiere Sovrano»", "I Sanpietrini", "c8-12", "r-45", pos="78% 50%")}
{fig("palazzo/Fassi_Ambientali_web-55.jpg", "Il gelato al cioccolato esce dalla macchina e viene raccolto con la spatola", "In laboratorio", "c1-6", "r-65", d=.05)}
{fig("palazzo/gelateria-fassi-palazzo-del-freddo-roma_02.jpg", "Una coppetta di gelato con la cialda; sul bicchiere la scritta «dove il gelato è tradizione»", "Dove il gelato è tradizione", "c8-12 down", "r-45", pos="66% 50%", d=.12)}
<p class="statement c-all" data-r>{c[3]["p"][1]}</p>
</div>
</article>''')
    A.append(f'''<section class="tl">
  <aside class="rail" aria-label="Indice degli anni">
    <div class="rail__in"><p class="rail__year" aria-hidden="true"><span class="ry">1880</span></p><p class="rail__cap" aria-hidden="true">{E(c[0]["titolo"])}</p><ol class="rail__idx">{idx}</ol></div>
  </aside>
  <div class="tl__main">
{chr(10).join(T)}
  </div>
</section>''')
    A.append(f'''<section class="duo">
  <div class="duo__panel">
    <img class="duo__emblem" src="{EMBLEMA}" alt="" width="176" height="167" data-r>
    <h3 data-r>{E(S["pdf_h3"])}</h3>
    <h4 data-r style="--d:.08s">{E(S["pdf_h4"])}</h4>
    <a class="link" href="{S["pdf_link"]}" data-r style="--d:.16s">{E(S["pdf_btn"])}{FRECCIA}</a>
  </div>
  <figure class="duo__img" data-r="img">{img("palazzo/gelateria-fassi-palazzo-del-freddo-roma_07.jpg", "Il Palazzo del Freddo visto dalla strada, di giorno", q=80)}</figure>
</section>''')
    pagina("storia.html", S["title"], S["desc"], SITE + "/storia/", "\n".join(A))
    return S

# ---------------------------------------------------------------- PRODOTTI
# Ordine di partenza della griglia (proposta). I quattro prodotti grandi (quelli di RACCONTO) stanno nelle posizioni
# 1, 4, 11 e 14: così le righe sono piene sia a tre colonne (grande+1, 1+grande, 3, 3) sia a due (grande da solo, poi coppie),
# senza buchi e senza che l'ordine a schermo sia diverso da quello del codice.
ORDINE = ["5752", "12434", "5800", "5636", "5796", "5786", "5789", "13793", "5758", "13326", "5775", "5792", "5793", "5716", "5748", "5741", "5728", "11479", "13858", "13855"]
RACCONTO = {  # frasi prese pari pari dalla pagina Storia (controllate sotto), con la tappa a cui rimandano
    "5752": ("un piccolo blocco quadrato di semifreddo glassato al cioccolato", "t-oggi"),
    "5636": ("semifreddi ispirati alle caterinette, ovvero le sarte torinesi emancipate e devote a Santa Caterina", "t-1900"),
    "5775": ("il primo gelato su stecco dedicato da Giuseppina al marito Giovanni", "t-1900"),
    "5716": ("prodotti tipici della gelateria come la “Caterinetta” e la “Cassata siciliana e Giuseppina”", "t-1900"),
}
CATEGORIE = [("gelateria", "Gelateria"), ("telegelato-giuseppina", "Telegelato Giuseppina"), ("promo", "Promo"), ("gadget", "Gadget")]
ARTE = {"11479"}  # foto che sono già una grafica completa: non si fondono sulla carta

def prodotti(S):
    P, ordi, h1, title, desc = leggi_prodotti()
    testo = " ".join(cl(p) for c in S["cap"] for p in c["p"])
    for pid, (frase, _) in RACCONTO.items(): assert frase in testo, ("frase non trovata nella Storia", pid)
    per = {p["pid"]: p for p in P}; assert sorted(ORDINE) == sorted(per), "ordine e prodotti non coincidono"
    L = []
    for i, pid in enumerate(ORDINE):
        p = per[pid]; feat = pid in RACCONTO; arte = pid in ARTE
        u, w, h = foto(p["file"], maxw=880 if feat else 760, q=80, bianco=not arte)
        nome, _, dove = p["titolo"].partition(" – ")
        nome_h = E(nome) + ('<span class="p__where"><span class="vh"> – </span>%s</span>' % E(dove) if dove else "")
        storia_h = ""
        # nella prova i prodotti aprono le schede nuove; i tre «Aggiungi al carrello» diretti non partono davvero
        # (l'indirizzo vero resta in data-href per chi porta la pagina sul sito)
        loc = "schede/%s.html" % p["link"].rstrip("/").split("/")[-1]
        diretto = "add-to-cart=" in p["href"]
        href = loc + "#acquisto" if diretto else loc
        extra = (' data-cart data-href="%s"' % E(p["href"])) if diretto else ""
        if feat:
            frase, tappa = RACCONTO[pid]
            storia_h = '<div class="p__story"><q>%s</q><a class="link" href="storia.html#%s" aria-label="Dalla storia: %s">Dalla storia%s</a></div>' % (E(frase), tappa, E(nome), FRECCIA)
        L.append(f'''<li class="p k{i % 3}{" p--feat" if feat else ""}{" p--art" if arte else ""}" data-i="{i}" data-feat="{1 if feat else 0}" data-cat="{" ".join(p["cat"])}" data-price="{p["num"]:.2f}" data-r style="--d:{(i % 3) * .07:.2f}s">
  <div class="p__media">{('<span class="p__badge">%s</span>' % E(p["saldo"])) if p["saldo"] else ""}<a href="{loc}" tabindex="-1" aria-hidden="true"><img src="{u}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></a>{storia_h}</div>
  <div class="p__info">
    {('<p class="p__note">%s</p>' % E(p["nota"])) if p["nota"] else ""}
    <h2 class="p__name"><a href="{loc}">{nome_h}</a></h2>
    <p class="p__price">{E(p["prezzo"])}{(' <span class="p__sub">%s</span>' % E(p["sub"])) if p["sub"] else ""}</p>
    <a class="pill pill--b" href="{href}"{extra} aria-label="{E(p["aria"])}"><span data-t="{E(p["btn"])}">{E(p["btn"])}</span></a>
  </div>
</li>''')
    tabs = '<button class="tab" type="button" data-cat="tutti" aria-pressed="true" aria-label="Tutti, %d prodotti">Tutti<sup>%d</sup></button>' % (len(P), len(P))
    for slug, nome in CATEGORIE:
        n = sum(1 for p in P if slug in p["cat"]); assert n, slug
        tabs += '<button class="tab" type="button" data-cat="%s" aria-pressed="false" aria-label="%s, %d prodotti">%s<sup>%d</sup></button>' % (slug, E(nome), n, E(nome), n)
    opts = "".join('<option value="%s">%s</option>' % (v, E(t)) for v, t in ordi)
    fu, fw, fh = foto("palazzo/Palazzo_del_Freddo_05_01_2020.jpg", q=82)
    assert h1 == "Prodotti", h1
    corpo = f'''<section class="phead">
  <span class="ghostword" aria-hidden="true">Dal 1880</span>
  <h1 data-r>{E(h1)}</h1>
  <div class="tabs" role="group" aria-label="Categorie" data-r style="--d:.1s">{tabs}</div>
  <div class="tools" data-r style="--d:.18s"><p id="conta" aria-live="polite">{len(P)} prodotti</p><label for="ordina"><span class="vh">Ordine negozio</span><select id="ordina" name="orderby">{opts}</select></label></div>
</section>
<ul class="grid">
{chr(10).join(L)}
</ul>
<section class="duo">
  <figure class="duo__img" data-r="img"><img src="{fu}" alt="La facciata del Palazzo del Freddo Giovanni Fassi, a Roma" width="{fw}" height="{fh}" decoding="async"></figure>
  <div class="duo__panel duo__panel--dark">
    <img class="duo__emblem" src="{EMBLEMA}" alt="" width="176" height="167" data-r>
    <h2 data-r>{E(S["h1"])}</h2>
    <p data-r style="--d:.08s">{E(S["h2"])}</p>
    <a class="link" href="storia.html" data-r style="--d:.16s">Leggi la storia{FRECCIA}</a>
  </div>
</section>'''
    pagina("prodotti.html", title, desc, SITE + "/categoria-prodotto/prodotti/", corpo, coda=AVVISO)

if __name__ == "__main__":
    S = storia(); prodotti(S)
    print("immagini:", PESO["n"], "per", PESO["kb"], "KB")
