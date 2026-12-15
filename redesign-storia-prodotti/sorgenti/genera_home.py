# Genera home.html: esplorazione della home con il payoff «Il solito, dal 1880.» e il nastro del logo
# come filo che scorre per la pagina e avvolge gli elementi (passa davanti e dietro).
# Uso:  python genera_home.py        dalla cartella sorgenti/
# Riusa testata, piede, caratteri e stile di genera.py; il nastro sta in home.js, l'impaginazione in home.css.
# Testi: payoff, causa, gesto e campagna vengono da ../../strategia/ (proposta, da verificare con la gelateria);
# capitoli della storia, prodotti e prezzi dalle copie del sito in ../sito-attuale/.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import genera as G
E = G.E

def cormorant():
    """Cormorant Garamond per la hero (scelta del 15/12: il Bodoni della hero non convinceva)."""
    out = []
    for f, st, wt in (("cormorant-600.woff2", "normal", "600"), ("cormorant-500-i.woff2", "italic", "500")):
        out.append('@font-face{font-family:"Cormorant Garamond";font-style:%s;font-weight:%s;font-display:swap;src:url(%s) format("woff2")}' % (st, wt, G.uri(open(os.path.join(G.QUI, "fonts", f), "rb").read(), "font/woff2")))
    return "\n".join(out) + "\n"

def home():
    S = G.leggi_storia(); c = S["cap"]
    P = {p["pid"]: p for p in G.leggi_prodotti()[0]}

    hu, hw, hh = G.foto("palazzo/Palazzo_del_Freddo_05_01_2020.jpg", maxw=1300, q=80)
    casa = [("5775", "Ninetto", "Il più chiesto"), ("5636", "Caterinetta", ""), ("5752", "Sanpietrini", ""), ("5716", "Cassata", "")]
    carte = []
    for pid, nome, tag in casa:
        p = P[pid]; u, w, h = G.foto(p["file"], maxw=760, q=80, bianco=True)
        slug = p["link"].rstrip("/").split("/")[-1]
        carte.append(f'''<a class="pc" href="schede/{slug}.html" data-r style="--d:{len(carte) * .08:.2f}s">
  <div class="pc__img">{('<span class="pc__tag">%s</span>' % E(tag)) if tag else ""}<img src="{u}" alt="{E(p["titolo"])}" width="{w}" height="{h}" decoding="async"></div>
  <h3 class="pc__n">{E(nome)}</h3><p class="pc__p">{E(p["prezzo"])}</p>
</a>''')

    anni = ["1880", "1900", "1928", "Oggi"]; ancore = ["t-1880", "t-1900", "t-1928", "t-oggi"]
    righe = "".join(f'<li><a href="storia.html#{ancore[i]}"><b>{anni[i]}</b><span>{E(c[i]["titolo"])}<i>{E(c[i]["sotto"])}</i></span></a></li>' for i in range(4))
    tu, tw, th = G.foto("archivio/telegelato.jpeg", maxw=1300, q=80)
    pu, pw, ph = G.foto("palazzo/gelateria-fassi-palazzo-del-freddo-roma_02.jpg", maxw=1416, q=80)
    MAPPA = "https://www.google.com/maps/search/?api=1&query=Palazzo+del+Freddo+Giovanni+Fassi+Via+Principe+Eugenio+65+Roma"

    corpo = f'''<section class="hh">
  <p class="hh__kick cap" data-r>Palazzo del Freddo <i></i> Roma</p>
  <h1 data-r style="--d:.08s"><span class="w2">Gelateria</span><span class="w1" data-avvolgi="b .45">Fassi</span></h1>
  <p class="hh__pay" data-r style="--d:.18s">Il solito,<br>dal 1880.</p>
  <figure class="hh__pic" data-avvolgi="f .5"><img src="{hu}" alt="La facciata del Palazzo del Freddo Giovanni Fassi, a Roma" width="{hw}" height="{hh}" fetchpriority="high"></figure>
  <p class="hh__cue cap">Scorri</p>
  <p class="hh__side">A Roma, a pochi minuti da Termini, c'è un palazzo intero fatto per il gelato.</p>
</section>

<section class="causa">
  <p class="causa__q" data-r data-avvolgi="b .5">«Il solito» è il gelato che a Roma si fa allo stesso modo <em>dal 1880</em>.</p>
  <div class="tre" data-avvolgi="f 1.55">
    <article data-r><p class="lab">1880</p><h3>La stessa famiglia</h3><p>Giacomo e Giuseppina Fassi aprono a Roma la loro bottega. Oggi la gelateria è alla quinta generazione.</p></article>
    <article data-r style="--d:.08s"><p class="lab">Le ricette</p><h3>Le stesse ricette</h3><p>Ricette semplici e pochi ingredienti, senza inseguire le novità. Per noi il gelato non è moda, ma tradizione.</p></article>
    <article data-r style="--d:.16s"><p class="lab">1928</p><h3>Lo stesso palazzo</h3><p>Dal 1928 il Palazzo del Freddo all'Esquilino è la casa del gelato Fassi, con il laboratorio a vista.</p></article>
  </div>
</section>

<section class="casa">
  <div class="casa__head"><h2 data-r>I classici<br>della casa</h2><p data-r style="--d:.08s">Ninetto, Caterinetta, Sanpietrini: le ricette di casa, uguali da generazioni. <a class="link" href="prodotti.html">Tutti i prodotti{G.FRECCIA}</a></p></div>
  <div class="casa__grid" data-avvolgi="b .5">
{chr(10).join(carte)}
  </div>
</section>

<section class="breve" data-avvolgi="f .96">
  <div class="breve__img"><img src="{tu}" alt="Pubblicità d'epoca del Telegelato Giuseppina, Palazzo del Freddo" width="{tw}" height="{th}" decoding="async"></div>
  <div class="breve__txt">
    <p class="cap" data-r><i></i>{E(S["h1"])}</p>
    <h2 data-r>Dal 1880<br>le stesse cose,<br>fatte bene</h2>
    <ol class="anni" data-r style="--d:.1s">{righe}</ol>
    <a class="link" href="storia.html" data-r>Leggi la storia{G.FRECCIA}</a>
  </div>
</section>

<section class="solito">
  <div class="solito__in">
    <div>
      <h2 data-r>Da quando<em>conosci Fassi?</em></h2>
      <p data-r style="--d:.08s">Il gelato di Fassi passa di generazione in generazione: chi ci veniva da bambino oggi ci porta figli e nipoti. Scrivi la tua storia sul cartoncino: la vedi correre sul nastro, per tutta la pagina.</p>
      <p class="lab" data-r style="--d:.14s">Di generazione in generazione</p>
      <p data-r style="--d:.18s">Ogni storia si aggiunge a quella della casa, cominciata nel 1880.</p>
    </div>
    <form class="card" data-cartoncino data-r data-avvolgi="b .5">
      <h3>La mia storia con Fassi</h3>
      <div class="row">
        <label><span>Dal</span><input name="dal" placeholder="1974" inputmode="numeric" maxlength="4" autocomplete="off"></label>
        <label><span>Mi ci ha portato</span><input name="chi" placeholder="Mio padre, la domenica" autocomplete="off"></label>
      </div>
      <label><span>Il gusto di allora</span><input name="solito" placeholder="Crema e cioccolato, con la panna" autocomplete="off"></label>
      <label><span>Oggi ci porto</span><input name="a" placeholder="Mia nipote" autocomplete="off"></label>
      <button class="pill pill--b" type="submit"><span data-t="Mettila sul nastro">Mettila sul nastro</span></button>
      <small>Prova grafica: quello che scrivi resta su questa pagina e non viene inviato.</small>
    </form>
  </div>
</section>

<section class="porta">
  <div class="porta__img" data-avvolgi="f .9"><img src="{pu}" alt="Una coppetta di gelato Fassi con la scritta «dove il gelato è tradizione»" width="{pw}" height="{ph}" decoding="async"></div>
  <div class="porta__txt">
    <p class="cap" data-r><i></i>Via Principe Eugenio 65/67, Roma</p>
    <h2 data-r>Il Palazzo<br>del Freddo</h2>
    <p data-r style="--d:.08s">Un salone grande, i soffitti alti, il laboratorio a vista. Dal 1928 qui si fanno crema, cioccolato, zabaione e pistacchio con le ricette di sempre, a pochi minuti da Termini.</p>
    <div class="acts" data-r style="--d:.14s"><a class="pill" href="{MAPPA}" target="_blank" rel="noopener"><span data-t="Come arrivare">Come arrivare</span></a><a class="link" href="{G.SITE}/palazzo-del-freddo/">Scopri il Palazzo{G.FRECCIA}</a></div>
  </div>
</section>
<p class="nota-prova">Esplorazione di home per Gelateria Fassi: payoff e testi vengono dalla proposta di strategia e vanno verificati con la gelateria.</p>'''

    G.pagina("home.html", "Gelateria Fassi | Il solito, dal 1880.", "Gelateria Fassi a Roma, al Palazzo del Freddo. Il solito, dal 1880.",
             G.SITE + "/", corpo, css_extra=cormorant() + G.rd(G.QUI, "home.css"),
             js_extra=G.rd(G.QUI, "vendor", "three-r158.min.js") + "\n</script>\n<script>\n" + G.rd(G.QUI, "home.js"))
    # descrizione per la ricerca delle pagine pubblicate su claude.ai
    out = os.path.join(G.SU, "home.html"); doc = G.rd(out)
    cerca = ("Prova di home page per una gelateria storica di Roma, con il titolo Gelateria Fassi e la frase «Il solito, dal 1880.». "
             "Un nastro arancione preso dal logo scende per tutta la pagina mentre si scorre, passa davanti e dietro a foto, titoli e prodotti. "
             "Si può scrivere la propria storia con la gelateria su un cartoncino e vederla scorrere sul nastro. Toni crema, bordeaux e marrone scuro, titoli in Bodoni.")
    doc = doc.replace("</title>", '</title>\n<meta name="claude:search" content="%s">' % E(cerca), 1)
    open(out, "w", encoding="utf-8", newline="\n").write(doc)

if __name__ == "__main__":
    home()
    print("immagini:", G.PESO["n"], "per", G.PESO["kb"], "KB")
