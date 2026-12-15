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
  <h1 data-r style="--d:.08s"><span class="w2">Gelateria</span><span class="w1" data-avvolgi="b! .5 .62">Fassi</span></h1>
  <p class="hh__pay" data-r style="--d:.18s">Il solito,<br>dal 1880.</p>
  <figure class="hh__pic" data-avvolgi="f .2 .4 | b- .4 .74"><img src="{hu}" alt="La facciata del Palazzo del Freddo Giovanni Fassi, a Roma" width="{hw}" height="{hh}" fetchpriority="high"></figure>
  <p class="hh__cue cap">Scorri</p>
  <p class="hh__side">A Roma, a pochi minuti da Termini, c'è un palazzo intero fatto per il gelato.</p>
</section>

<section class="causa">
  <p class="causa__q" data-r data-avvolgi="b! .45 .6">«Il solito» è quello che si dice al bancone quando un posto è diventato <em>tuo</em>.</p>
  <div class="tre">
    <article data-r><p class="lab">Contro</p><h3>Il gusto del momento</h3><p>Dura una stagione e a chi lo ha mangiato lascia poco. Per noi il gelato non è moda, ma tradizione.</p></article>
    <article data-r style="--d:.08s"><p class="lab">Per</p><h3>Un gusto che passa di mano</h3><p>Quasi nessuno ha scelto da solo il suo gusto di sempre: c'è stato un padre, una nonna, un'amica.</p></article>
    <article data-r style="--d:.16s"><p class="lab">Il gesto</p><h3>Passa il tuo solito</h3><p>Porta al Palazzo del Freddo qualcuno che non c'è mai stato e fagli assaggiare quello che prendi tu da sempre.</p></article>
  </div>
</section>

<section class="casa">
  <div class="casa__head"><h2 data-r>I soliti<br>della casa</h2><p data-r style="--d:.08s">Ninetto, Caterinetta, Sanpietrini: i prodotti che si chiedono da generazioni. <a class="link" href="prodotti.html">Tutti i prodotti{G.FRECCIA}</a></p></div>
  <div class="casa__grid" data-avvolgi="b .42 .58">
{chr(10).join(carte)}
  </div>
</section>

<section class="breve">
  <div class="breve__img" data-avvolgi="f .62 .5 | b- .5 .8"><img src="{tu}" alt="Pubblicità d'epoca del Telegelato Giuseppina, Palazzo del Freddo" width="{tw}" height="{th}" decoding="async"></div>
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
      <h2 data-r>Qual è<em>il tuo solito?</em></h2>
      <p data-r style="--d:.08s">Scrivilo sul cartoncino: i gusti, l'anno, chi te li ha fatti assaggiare e a chi li passi. Lo vedi correre sul nastro, per tutta la pagina.</p>
      <p class="lab" data-r style="--d:.14s">La domenica del solito</p>
      <p data-r style="--d:.18s">La prima domenica del mese si viene in due: chi ha un solito e chi al Palazzo del Freddo non è mai stato.</p>
    </div>
    <form class="card" data-cartoncino data-r data-avvolgi="f 58px 58px | b- 58px 150px">
      <h3>Il mio solito</h3>
      <label><span>Il mio solito</span><input name="solito" placeholder="Crema e cioccolato, con la panna" autocomplete="off"></label>
      <div class="row">
        <label><span>Dal</span><input name="dal" placeholder="1974" inputmode="numeric" maxlength="4" autocomplete="off"></label>
        <label><span>Me l'ha fatto assaggiare</span><input name="chi" placeholder="Mio padre, la domenica" autocomplete="off"></label>
      </div>
      <label><span>Oggi lo passo a</span><input name="a" placeholder="Mia nipote, alla sua prima volta" autocomplete="off"></label>
      <button class="pill pill--b" type="submit"><span data-t="Mettilo sul nastro">Mettilo sul nastro</span></button>
      <small>Prova grafica: quello che scrivi resta su questa pagina e non viene inviato.</small>
    </form>
  </div>
</section>

<section class="porta">
  <div class="porta__img" data-avvolgi="f .84 .9"><img src="{pu}" alt="Una coppetta di gelato Fassi con la scritta «dove il gelato è tradizione»" width="{pw}" height="{ph}" decoding="async"></div>
  <div class="porta__txt">
    <p class="cap" data-r><i></i>Via Principe Eugenio 65/67, Roma</p>
    <h2 data-r>Portaci<br>qualcuno.</h2>
    <p data-r style="--d:.08s">Un salone grande, i soffitti alti, il bancone di sempre. Crema, cioccolato, zabaione, pistacchio: i gusti che qualcuno ti ha fatto assaggiare da piccolo, pronti per la persona che porti tu.</p>
    <div class="acts" data-r style="--d:.14s"><a class="pill" href="{MAPPA}" target="_blank" rel="noopener"><span data-t="Come arrivare">Come arrivare</span></a><a class="link" href="{G.SITE}/palazzo-del-freddo/">Il Palazzo del Freddo{G.FRECCIA}</a></div>
  </div>
</section>
<p class="nota-prova">Esplorazione di home per Gelateria Fassi: payoff e testi vengono dalla proposta di strategia e vanno verificati con la gelateria.</p>'''

    G.pagina("home.html", "Gelateria Fassi | Il solito, dal 1880.", "Gelateria Fassi a Roma, al Palazzo del Freddo. Il solito, dal 1880.",
             G.SITE + "/", corpo, css_extra=G.rd(G.QUI, "home.css"), js_extra=G.rd(G.QUI, "home.js"))
    # descrizione per la ricerca delle pagine pubblicate su claude.ai
    out = os.path.join(G.SU, "home.html"); doc = G.rd(out)
    cerca = ("Prova di home page per una gelateria storica di Roma, con il titolo Gelateria Fassi e la frase «Il solito, dal 1880.». "
             "Un nastro arancione preso dal logo scende per tutta la pagina mentre si scorre, passa davanti e dietro a foto, titoli e prodotti. "
             "Si può scrivere il proprio gusto preferito su un cartoncino e vederlo scorrere sul nastro. Toni crema, bordeaux e marrone scuro, titoli in Bodoni.")
    doc = doc.replace("</title>", '</title>\n<meta name="claude:search" content="%s">' % E(cerca), 1)
    open(out, "w", encoding="utf-8", newline="\n").write(doc)

if __name__ == "__main__":
    home()
    print("immagini:", G.PESO["n"], "per", G.PESO["kb"], "KB")
