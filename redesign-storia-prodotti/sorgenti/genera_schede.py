# Genera le 20 schede prodotto in ../schede/<slug>.html (file unici, immagini e caratteri dentro).
# Uso:  python -I genera_schede.py [slug ...]      dalla cartella sorgenti/  (senza slug le fa tutte)
# Legge i contenuti dalle copie delle schede vere in ../sito-attuale/schede/ : testi, prezzi, varianti e
# disponibilità restano quelli del sito. Le foto delle gallerie stanno in img/schede/<id prodotto>/.
import sys, os, re, html, json
from html.parser import HTMLParser
QUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, QUI)
import genera as G
from genera import E, cl, rd, foto, FRECCIA, SITE, SU
from PIL import Image

# parola grande dietro al prodotto (presa dal nome del prodotto)
GHOST = {"5800": "Gelato", "13858": "Fassi", "13855": "Fassi", "13793": "Passetto", "5752": "Sanpietrini", "12434": "Sanpietrini", "5636": "Caterinetta",
         "5786": "Panna", "5716": "Cassata", "5796": "Gelato", "5789": "Frulletto", "5758": "Pezzo duro", "5748": "Gianduiotto", "13326": "Micione",
         "5775": "Ninetto", "11479": "Pandoro", "5741": "Tartufone", "5793": "Torta", "5792": "Tramezzino", "5728": "Tronchetto"}
CAT = dict(G.CATEGORIE)
# messaggi del modulo: i primi tre sono quelli standard di WooCommerce in italiano, l'ultimo esiste solo in questa prova
MSG = {"choose": "Seleziona le opzioni del prodotto prima di aggiungere questo prodotto al carrello.",
       "none": "Siamo spiacenti, questo prodotto non è disponibile. Scegli un'altra combinazione.",
       "out": "Esaurito",
       "added": "Prova grafica: sul sito vero il prodotto va nel carrello."}
ICO_BORSA = '<svg viewBox="0 0 26 26" aria-hidden="true"><path d="M5 9h16l-1.2 13H6.2z" fill="none" stroke="currentColor" stroke-width="1.2"/><path d="M9.5 11.5V7.6a3.5 3.5 0 0 1 7 0v3.9" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'
ICO_SEDE = '<svg viewBox="0 0 26 26" aria-hidden="true"><path d="M4 11.5 13 4l9 7.5M6.5 10v12h13V10M10.5 22v-6.5h5V22" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'

def blocco(b, start_pat, tag="div"):
    """HTML interno del primo <tag …> che combacia con start_pat, bilanciando le chiusure"""
    m = re.search(start_pat, b)
    if not m: return None
    i = m.end(); depth = 1
    for t in re.finditer(r"<(/?)%s\b[^>]*>" % tag, b[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0: return b[i:i + t.start()]
    return b[i:]

class Pulisci(HTMLParser):
    """Tiene paragrafi, elenchi, grassetti, corsivi, a capo e link; butta contenitori e attributi del tema."""
    def __init__(self):
        super().__init__(convert_charrefs=True); self.out = []; self.buf = ""; self.dentro = None; self.span = []
    def _vuoto(self, s): return not re.sub(r"<[^>]+>|\s+", "", s)
    def _aperte(self): return self.buf.count('<span class="ev">') - self.buf.count("</span>")
    def _chiudi(self, tag="p"):
        self.buf += "</span>" * max(0, self._aperte())
        # gli spazi non separabili dentro al testo restano (\s li toglie solo in testa e in coda)
        s = re.sub(r"^(?:\s|<br>)+|(?:\s|<br>)+$", "", re.sub(r"[ \t\r\n]+", " ", self.buf))
        if not self._vuoto(s): self.out.append("<%s>%s</%s>" % (tag, s, tag))
        self.buf = ""
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "p": self._chiudi(); self.dentro = "p"
        elif tag in ("ul", "ol"): self._chiudi(); self.out.append("<ul>"); self.dentro = None
        elif tag == "li": self.buf = ""; self.dentro = "li"
        elif tag == "div":
            if self.dentro is None: self._chiudi()
        elif tag in ("strong", "b"): self.buf += "<strong>"
        elif tag in ("em", "i"): self.buf += "<em>"
        elif tag == "br": self.buf += "<br>"
        elif tag == "a" and a.get("href"): self.buf += '<a href="%s">' % E(a["href"])
        elif tag == "span":
            # il sito mette in rosso (#ff0000) le offerte a tempo: l'evidenza resta, col colore del marchio (classe «ev»)
            ev = bool(re.search(r"color:\s*(#ff0000|#f00\b|red\b)", a.get("style") or "", re.I)); self.span.append(ev)
            if ev: self.buf += '<span class="ev">'
    def handle_endtag(self, tag):
        if tag == "span":
            if self.span and self.span.pop() and self._aperte() > 0: self.buf += "</span>"
            return
        if tag == "p": self._chiudi(); self.dentro = None
        elif tag == "li": self._chiudi("li"); self.dentro = None
        elif tag in ("ul", "ol"): self.out.append("</ul>")
        elif tag == "div":
            if self.dentro is None: self._chiudi()
        elif tag in ("strong", "b"): self.buf += "</strong>"
        elif tag in ("em", "i"): self.buf += "</em>"
        elif tag == "a": self.buf += "</a>"
    def handle_data(self, data): self.buf += html.escape(data, quote=False)
    def fine(self):
        self._chiudi(); s = "".join(self.out)
        s = re.sub(r'<strong>\s*</strong>|<em>\s*</em>|<span class="ev">\s*</span>', "", s)
        return re.sub(r"<ul>((?:<li>.*?</li>){7,})</ul>", r'<ul class="is-long">\1</ul>', s)   # elenchi lunghi su due colonne
def pulisci(h):
    p = Pulisci(); p.feed(h or ""); p.close(); return p.fine()

def fondo_bianco(path):
    im = Image.open(path).convert("RGBA"); bg = Image.new("RGBA", im.size, (255, 255, 255, 255)); bg.alpha_composite(im)
    g = bg.convert("L").resize((64, 64)); px = g.load()
    bordo = [px[x, y] for x in range(64) for y in (0, 1, 62, 63)] + [px[x, y] for y in range(64) for x in (0, 1, 62, 63)]
    return sum(1 for v in bordo if v >= 243) / len(bordo) >= 0.9

def leggi_scheda(slug):
    r = rd(SU, "sito-attuale", "schede", slug + ".html"); d = {"slug": slug}
    d["title"] = html.unescape(re.search(r"<title>(.*?)</title>", r, re.S).group(1)).strip()
    m = re.search(r'<meta name="description" content="([^"]*)"', r); d["desc"] = html.unescape(m.group(1)) if m else ""
    m = re.search(r'<link rel="canonical" href="([^"]+)"', r); d["canonical"] = m.group(1) if m else "%s/prodotto/%s/" % (SITE, slug)
    main = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", "", r[r.find("<main"):r.find("<footer")], flags=re.S)
    i = main.find('<section class="related'); corpo, rel = (main[:i], main[i:]) if i > 0 else (main, "")
    d["pid"] = re.search(r'<div id="product-(\d+)"', corpo).group(1)
    d["h1"] = cl(re.search(r"<h1[^>]*>(.*?)</h1>", corpo, re.S).group(1))
    desk = blocco(corpo, r'<div class="product-image only-desk"[^>]*>') or ""
    m = re.search(r'<span class="onsale">(.*?)</span>', desk, re.S); d["saldo"] = cl(m.group(1)) if m else ""
    d["galleria"] = []
    for it in re.split(r'<div[^>]*class="[^"]*woocommerce-product-gallery__image[^"]*"[^>]*>', desk)[1:]:
        alts = [html.unescape(a).strip() for a in re.findall(r'\balt="([^"]*)"', it) if a.strip()]
        d["galleria"].append({"file": re.search(r'<a href="([^"]+)"', it).group(1).split("/")[-1], "alt": alts[0] if alts else ""})
    summ = corpo[corpo.find('class="summary entry-summary"'):]
    j = summ.find('class="product-accordion"'); testa, acc = (summ[:j], summ[j:]) if j > 0 else (summ, "")
    d["breve"] = pulisci(blocco(testa, r'<div class="woocommerce-product-details__short-description"[^>]*>'))
    m = re.search(r'<div class="disponibilita-text"[^>]*>(.*?)</div>', testa, re.S); d["disp"] = cl(m.group(1)) if m else ""
    m = re.search(r'<div class="shop-text"[^>]*>(.*?)</div>', testa, re.S); d["solo_sede"] = cl(m.group(1)) if m else ""
    m = re.search(r'<p class="price">(.*?)</p>', testa, re.S); prezzo = G.clnb(m.group(1)) if m else ""
    assert "originale" not in prezzo, slug      # un prezzo scontato su prodotto semplice andrebbe impaginato con <del>/<ins>
    if not prezzo: prezzo = G.clnb(blocco(testa, r'<span class="price-value"[^>]*>', "span") or "")
    d["prezzo"] = prezzo
    d["sub"] = G.inline(blocco(testa, r'<span class="subprice"[^>]*>', "span") or "")     # HTML: tiene il grassetto del prezzo al chilo
    # briciole: la voce di mezzo è la categoria che il sito mostra oggi («Prodotti» quasi ovunque, «Gadget» sui due gadget)
    m = re.search(r'<nav[^>]*rank-math-breadcrumb[^>]*>.*?</nav>', r, re.S); voci = re.findall(r'<a href="([^"]+)">(.*?)</a>', m.group(0), re.S) if m else []
    assert len(voci) == 2, (slug, voci)
    d["crumb"] = (cl(voci[1][1]), voci[1][0])
    d["acquistabile"] = bool(re.search(r'<form class="[^"]*\bcart\b', testa))
    d["attributi"], d["varianti"] = [], []
    if d["acquistabile"]:
        form = testa[testa.find("<form"):]
        tab = blocco(form, r'<table class="variations"[^>]*>', "table") or ""
        for lab, nome, sel in re.findall(r'<label for="[^"]*">(.*?)</label>.*?<select[^>]*name="([^"]+)"[^>]*>(.*?)</select>', tab, re.S):
            ops = [(html.unescape(v), cl(t)) for v, t in re.findall(r'<option value="([^"]*)"[^>]*>(.*?)</option>', sel, re.S) if v]
            d["attributi"].append({"label": cl(lab), "name": nome, "opzioni": ops})
        m = re.search(r'data-product_variations="([^"]*)"', form)
        if m:
            V = json.loads(html.unescape(m.group(1))); assert V, slug + ": varianti caricate via ajax, non presenti nella pagina"
            for v in V:
                d["varianti"].append({"a": v["attributes"], "p": v["display_price"], "r": v["display_regular_price"], "s": bool(v["is_in_stock"]),
                                      "t": cl(v.get("variation_description") or ""), "d": cl(v.get("availability_html") or ""), "img": ((v.get("image") or {}).get("full_src") or "").split("/")[-1]})
        q = re.search(r'<input[^>]*class="[^"]*\bqty\b[^"]*"[^>]*>', form).group(0)
        d["qmin"] = (re.search(r'\bmin="(\d+)"', q) or [0, "1"])[1]; d["qstep"] = (re.search(r'\bstep="(\d+)"', q) or [0, "1"])[1]
        d["bottone"] = cl(re.search(r'<button[^>]*single_add_to_cart_button[^>]*>(.*?)</button>', form, re.S).group(1))
        m = re.search(r'<a class="reset_variations"[^>]*>(.*?)</a>', form, re.S); d["svuota"] = cl(m.group(1)) if m else "Svuota"
    sk = blocco(testa, r'<div class="skip-queue"[^>]*>')
    d["ritiro"] = None
    if sk:
        t = re.search(r'<span class="title">(.*?)</span>', sk, re.S); ds = blocco(sk, r'<span class="desc"[^>]*>', "span")
        ds = re.sub(r"<(/?)(?:b|strong)\b[^>]*>", r"<\1strong>", ds)      # il sito mette in grassetto «saltando la fila»
        d["ritiro"] = (cl(t.group(1)), re.sub(r"[ \t\r\n]+", " ", re.sub(r"<(?!/?strong>)[^>]+>", "", ds)).strip())
    d["accordion"] = []
    for part in re.split(r'<div class="accordion"[^>]*>', acc)[1:]:
        t = re.search(r"<h3[^>]*>(.*?)</h3>", part, re.S); c = blocco(part, r'<div class="content-accordion"[^>]*>') or ""
        righe = [[cl(x) for x in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)] for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", c, re.S)]
        pieno = any(re.search(r"\d", x) for riga in righe[1:] for x in riga[1:])     # c'è almeno un valore oltre alle intestazioni?
        d["accordion"].append({"titolo": cl(t.group(1)) if t else "", "righe": righe, "pieno": pieno})
    m = re.search(r"<h2[^>]*>(.*?)</h2>", rel, re.S); d["rel_titolo"] = cl(m.group(1)) if m else "Prodotti Correlati"
    d["rel"] = re.findall(r'<li class="[^"]*\bpost-(\d+)\b', rel)
    return d

def carta(pid): return "k%d" % (G.ORDINE.index(pid) % 3)
def nome_dove(titolo):
    nome, _, dove = titolo.partition(" – ")
    return nome, dove

def scheda(p, d, per, slug_di):
    pid, slug = p["pid"], d["slug"]
    assert d["h1"] == p["titolo"], (d["h1"], p["titolo"])
    nome, dove = nome_dove(d["h1"])
    parole = max(len(x) for x in re.split(r"[\s/]+", nome))
    taglia = "" if len(nome) <= 12 else " pd--m" if len(nome) <= 28 else " pd--l"
    cat = next((CAT[c] for c in ("gelateria", "telegelato-giuseppina", "gadget") if c in p["cat"]), "Prodotti")
    ghost = GHOST[pid]
    # --- galleria
    gal = d["galleria"]; files = [g["file"] for g in gal]
    extra = []
    for v in d["varianti"]:
        if v["img"] and v["img"] not in files and v["img"] not in extra: extra.append(v["img"])
    slides, thumbs = [], []
    for k, f in enumerate(files + extra):
        rel = "schede/%s/%s" % (pid, f); bianco = fondo_bianco(os.path.join(QUI, "img", rel)); var = k >= len(files)
        alt = (gal[k]["alt"] if not var else "") or nome
        u, w, h = foto(rel, maxw=1100, maxh=1400, q=80 if bianco else 76, bianco=bianco)
        cls = "pd__slide" + (" pd__slide--art" if pid in G.ARTE else "" if bianco else " pd__slide--photo") + (" is-on" if k == 0 else "")
        etichetta = ("Foto %d di %d" % (k + 1, len(files))) if not var else "Foto della variante scelta"
        slides.append('<div class="%s" role="group" aria-label="%s" data-ghost="%s" style="--n:%d"%s><button type="button" data-zoom disabled data-cap="%s" aria-label="Ingrandisci la foto: %s"><img src="%s" alt="%s" width="%d" height="%d"%s decoding="async" draggable="false"></button></div>'
                      % (cls, etichetta, E(ghost), len(ghost), " data-var" if var else "", E(d["h1"]), E(alt), u, E(alt), w, h, ' fetchpriority="high"' if k == 0 else ""))
        if not var and len(files) > 1:
            tu, tw, th = foto(rel, maxw=150, maxh=150, q=72, bianco=bianco)
            thumbs.append('<button type="button" class="pd__thumb%s" aria-label="Mostra la foto %d di %d" aria-current="%s"><img src="%s" alt="" width="%d" height="%d"></button>'
                          % ("" if bianco else " pd__thumb--photo", k + 1, len(files), "true" if k == 0 else "false", tu, tw, th))
    nav = ('<div class="pd__nav"><div class="pd__thumbs">%s</div><p class="pd__count" aria-hidden="true">01 / %02d</p></div>' % ("".join(thumbs), len(files))) if thumbs else ""
    badge = ('<span class="p__badge">%s</span>' % E(d["saldo"])) if d["saldo"] else ""
    stage = '<div class="pd__stage"><div class="pd__frame" tabindex="0" role="group" aria-roledescription="galleria" aria-label="Foto di %s">%s%s</div>%s</div>' % (E(nome), badge, "".join(slides), nav)
    # --- prezzo
    prezzo = d["prezzo"] or (p["prezzo"][0].upper() + p["prezzo"][1:])       # il cono non ha prezzo in scheda: uso quello dell'elenco
    sub = ('<span class="pd__sub">%s</span>' % d["sub"]) if d["sub"] else ""
    # --- acquisto
    if d["acquistabile"]:
        tutte = files + extra
        gruppi = ""
        for a in d["attributi"]:
            chips = "".join('<label class="chip"><input type="radio" name="%s" value="%s"><span>%s</span></label>' % (E(a["name"]), E(v), E(t)) for v, t in a["opzioni"])
            gruppi += '<fieldset class="opt"><legend>%s</legend><div class="opt__list">%s</div></fieldset>' % (E(a["label"]), chips)
        semplice = not d["attributi"]
        dati = {"simple": semplice, "price": p["num"] if semplice else None, "attrs": [a["name"] for a in d["attributi"]], "t": MSG,
                "vars": [{"a": v["a"], "p": v["p"], "r": v["r"], "s": v["s"], "t": v["t"], "d": v["d"], "i": (tutte.index(v["img"]) if v["img"] in tutte and tutte.index(v["img"]) > 0 else -1)} for v in d["varianti"]]}
        for v in dati["vars"]: assert set(v["a"]) == set(dati["attrs"]), slug
        rit = d["ritiro"]
        nota = ('<div class="pd__note">%s<p><b>%s</b> %s</p></div>' % (ICO_BORSA, E(rit[0]), rit[1])) if rit else ""
        buy = f'''<form class="pd__buy" id="acquisto" action="#acquisto" data-action="{d["canonical"]}" data-method="post" novalidate>
      <p class="pd__price"><span data-price>{E(prezzo)}</span>{sub}</p>
      {gruppi}
      <p class="pd__vdesc" aria-live="polite" hidden></p>
      <div class="pd__row">
        <div><label class="qty__lab" for="quantita">Quantità</label><div class="qty"><button type="button" aria-label="Diminuisci la quantità">−</button><input id="quantita" type="number" name="quantity" value="{d["qmin"]}" min="{d["qmin"]}" step="{d["qstep"]}" inputmode="numeric"><button type="button" data-plus aria-label="Aumenta la quantità">+</button></div></div>
        <p class="pd__total"><span>Totale</span><b data-total aria-live="polite">{E(prezzo) if semplice else "–"}</b></p>
      </div>
      <p class="pd__msg" role="status" tabindex="-1"></p>
      <button class="pill pill--fill" type="submit"><span data-t="{E(d["bottone"])}">{E(d["bottone"])}</span></button>
      {('<button class="pd__reset" type="reset" hidden>%s</button>' % E(d["svuota"])) if gruppi else ""}
      <input type="hidden" name="add-to-cart" value="{pid}"><input type="hidden" name="product_id" value="{pid}">
      {nota}
      <script type="application/json" id="pd-data">{json.dumps(dati, ensure_ascii=False).replace("</", "<\\/")}</script>
    </form>'''
        barra = f'<div class="buybar"><p>{E(prezzo)}</p><a class="pill" href="#acquisto"><span data-t="Acquista">Acquista</span></a></div>'
    else:
        solo = ('<div class="pd__note">%s<p>%s</p></div>' % (ICO_SEDE, E(d["solo_sede"]))) if d["solo_sede"] else ""
        buy = f'''<div class="pd__buy">
      <p class="pd__price">{E(prezzo)}{sub}</p>
      {solo}
      <a class="link" href="{SITE}/contatti/" style="justify-self:start">Contatti{FRECCIA}</a>
    </div>'''
        barra = ""
    # --- testi
    disp = ('<p class="cap pd__avail"><i></i><span>%s</span></p>' % E(d["disp"])) if d["disp"] else ""
    acc = ""
    for a in d["accordion"]:
        if a["pieno"]:
            righe = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % E(x) for x in riga) for riga in a["righe"])
            acc += '<details class="acc"><summary>%s</summary><table>%s</table></details>' % (E(a["titolo"]), righe)
    dove_h = ('<span class="pd__where"><span class="vh"> – </span>%s</span>' % E(dove)) if dove else ""
    # la categoria «Prodotti» porta alla pagina della prova; le altre (Gadget) all'indirizzo di oggi, come le voci del menu
    c_nome, c_url = d["crumb"]; c_href = "prodotti.html" if c_url.rstrip("/").endswith("/categoria-prodotto/prodotti") else E(c_url)
    corpo = f'''<article class="pd {carta(pid)}{taglia}" data-pd>
  <p class="crumbs"><a href="{SITE}/">Home</a> - <a href="{c_href}">{E(c_nome)}</a> - {E(d["h1"])}</p>
  <div class="pd__grid">
    <header class="pd__head" style="container-type:inline-size">
      <p class="lab pd__kick">{E(cat)}</p>
      <h1 style="--w:{parole}">{E(nome).replace("/", "/<wbr>")}{dove_h}</h1>
    </header>
    {stage}
    {buy}
    <div class="pd__desc"><div class="pd__text">{d["breve"]}</div>{disp}{acc}</div>
  </div>
</article>'''
    if pid in G.RACCONTO:
        frase, tappa = G.RACCONTO[pid]
        corpo += f'''
<section class="pd-story">
  <p class="lab" data-r>Dalla storia</p>
  <q data-r style="--d:.06s">{E(frase)}</q>
  <a class="link" href="storia.html#{tappa}" data-r style="--d:.12s">Leggi la storia{FRECCIA}</a>
</section>'''
    # --- correlati: quelli della pagina vera che sono fra i 20, poi altri della stessa categoria e, se non bastano
    #     (i due gadget), i primi della griglia: sempre quattro, come sul sito
    ids = [x for x in d["rel"] if x in per and x != pid]
    for stessa in (True, False):
        for x in G.ORDINE:
            if len(ids) >= 4: break
            if x != pid and x not in ids and (not stessa or set(per[x]["cat"]) & set(p["cat"])): ids.append(x)
    assert len(ids) >= 4, slug
    carte = ""
    for k, x in enumerate(ids[:4]):
        q = per[x]; n2, d2 = nome_dove(q["titolo"]); arte = x in G.ARTE
        u, w, h = foto(q["file"], maxw=460, q=78, bianco=not arte)
        carte += f'''<li class="p{" p--art" if arte else ""}" data-r style="--d:{k * .07:.2f}s">
      <div class="p__media">{('<span class="p__badge">%s</span>' % E(q["saldo"])) if q["saldo"] else ""}<a href="{slug_di[x]}.html" tabindex="-1" aria-hidden="true"><img src="{u}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></a></div>
      <div class="p__info"><h3 class="p__name"><a href="{slug_di[x]}.html">{E(n2)}{('<span class="p__where"><span class="vh"> – </span>%s</span>' % E(d2)) if d2 else ""}</a></h3><p class="p__price">{E(q["prezzo"])}{(' <span class="p__sub">%s</span>' % E(q["sub"])) if q["sub"] else ""}</p></div>
    </li>'''
    corpo += f'''
<section class="rel">
  <h2 data-r>{E(d["rel_titolo"])}</h2>
  <ul class="rel__grid">{carte}</ul>
</section>'''
    coda = barra + G.AVVISO
    return G.pagina(slug + ".html", d["title"], d["desc"], d["canonical"], corpo, sub="schede", css_extra="\n" + rd(QUI, "scheda.css"), js_extra=rd(QUI, "scheda.js"), coda=coda)

def tutte(solo=None):
    P, _, _, _, _ = G.leggi_prodotti(); per = {p["pid"]: p for p in P}
    slug_di = {p["pid"]: p["link"].rstrip("/").split("/")[-1] for p in P}
    kb = 0; fatte = 0
    for pid in G.ORDINE:
        slug = slug_di[pid]
        if solo and slug not in solo: continue
        d = leggi_scheda(slug); assert d["pid"] == pid, slug
        kb += scheda(per[pid], d, per, slug_di) // 1024; fatte += 1
    print("schede scritte:", fatte, "in ../schede/ per", round(kb / 1024, 1), "MB")
    return slug_di

if __name__ == "__main__":
    tutte(set(sys.argv[1:]) or None)
