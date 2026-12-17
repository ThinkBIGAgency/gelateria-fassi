# Genera ../presentazione.html: la presentazione-preventivo di Think BIG per Gelateria Fassi.
# Uso:  python genera_presentazione.py   (dalla cartella presentazione/sorgenti/)
# Contenuti: dall'analisi «Gelateria Fassi: analisi digitale, competitor e SWOT» (dati al 15 dicembre 2026)
# e dal payoff «Il solito, dal 1880.» della home (redesign-storia-prodotti, PR #1).
# Carattere: Libre Caslon Text e Display (fonts/). Logo e foto del Palazzo vengono da ../../redesign-storia-prodotti/sorgenti/ (genera.py);
# le home dei competitor sono le schermate dell'analisi, in img/. Il nastro è nastro.js (copia di home.js della home, in 3D con three.js r158 in vendor/).
import os, sys, io
from PIL import Image
QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(QUI, "..", "..", "redesign-storia-prodotti", "sorgenti"))
import genera as G
E = G.E

def rd(*p): return open(os.path.join(QUI, *p), encoding="utf-8").read()

def schermata(nome, maxw=1100, q=78):
    im = Image.open(os.path.join(QUI, "img", nome)).convert("RGB")
    w, h = im.size; k = min(1, maxw / w)
    if k < 1: im = im.resize((round(w * k), round(h * k)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=q, progressive=True)
    return G.uri(b.getvalue(), "image/jpeg"), im.size[0], im.size[1]

def cormorant():
    """Libre Caslon (Text per il corrente e i corsivi, Display per i titoli grandi): un Caslon da tipografia,
    meno visto del Cormorant (Andrea, 17/12). Sottoinsieme latino, OFL (fonts/caslon-OFL.txt)."""
    out = []
    for fam, f, st, wt in (("Libre Caslon Text", "caslon-text.woff2", "normal", "400"), ("Libre Caslon Text", "caslon-text-bold.woff2", "normal", "700"),
                           ("Libre Caslon Text", "caslon-text-italic.woff2", "italic", "400"), ("Libre Caslon Display", "caslon-display.woff2", "normal", "400")):
        out.append('@font-face{font-family:"%s";font-style:%s;font-weight:%s;font-display:swap;src:url(%s) format("woff2")}' % (fam, st, wt, G.uri(open(os.path.join(QUI, "fonts", f), "rb").read(), "font/woff2")))
    return "\n".join(out)

def img(u_w_h, alt, extra=""):
    u, w, h = u_w_h
    return '<img src="%s" alt="%s" width="%d" height="%d" decoding="async"%s>' % (u, E(alt), w, h, extra)

SEZ = [("punto", "Il punto"), ("altri", "Gli altri"), ("differenza", "La differenza"), ("posizionamento", "Posizionamento"),
       ("payoff", "Il payoff"), ("percorso", "Il percorso"), ("proposta", "La proposta")]

# fondazioni (dall'analisi): anni di attività al 2026
ANNI = [("Venchi", "Torino · nasce come cioccolato", 1878), ("Gelateria Fassi", "Roma", 1880), ("Pepino", "Torino", 1884),
        ("Giolitti", "Roma", 1890), ("Vivoli", "Firenze", 1929), ("La Romana", "Rimini", 1947)]

FRENI = [("1", "lingua", "Il sito è solo in italiano, anche se il Palazzo è a cinque minuti a piedi da Termini. Una versione inglese non c'è."),
         ("0", "ingredienti", "Le schede prodotto non dicono ingredienti, allergeni e provenienza. Quella dei Sanpietrini ha la tabella nutrizionale vuota."),
         ("19.500", "follower", "Giolitti racconta su Instagram una storia romana molto simile, ma a 70.900 persone: quasi quattro volte tanto."),
         ("3", "payoff", "Oggi convivono «Dal 1880 il gelato più amato di Roma», «Dal 1880 il gelato di Roma» e «Dove il gelato è tradizione». Manca una voce sola.")]

ALTRI = [
    ("Venchi", "Torino, 1878", "Nel 1998, dopo un fallimento, il marchio passa a nuovi soci. Puntano sulla fascia alta e su un prodotto simbolo, la Nougatine del 1922, e più avanti aggiungono il gelato fresco nei negozi. Oggi Venchi è a Londra, New York, Shanghai, Tokyo, Parigi e Dubai.",
     "negozi disegnati da architetti, ognuno diverso ma sempre riconoscibile, confezioni fatte con artisti e un accordo con i produttori di nocciola.", True),
    ("La Romana", "Rimini, 1947", "Era una gelateria di quartiere ed è diventata un format, con interni disegnati da un architetto, il personale formato e i social seguiti negozio per negozio.",
     "lo stesso metodo ripetuto in più di 50 punti vendita, in Italia e all'estero, in franchising dal 2010.", False),
    ("Giolitti", "Roma, 1890", "Era una latteria che riforniva la Casa Reale. Ha legato il suo nome al locale e agli ospiti famosi, e organizza visite dietro le quinte.",
     "raccontare il luogo. Dal 1960 ha un negozio all'Eur e oggi ha franchising a Seoul, Tokyo e Kuwait City.", False),
    ("Pepino", "Torino, 1884", "Ha costruito quasi tutto su un prodotto con un nome e una data, il Pinguino del 1938, brevettato e poi rinnovato con gusti speciali.",
     "il prodotto simbolo. Dal 2024 l'81% è del gruppo Eurofood, che lo porta nella distribuzione e all'estero.", False),
]

VETRINE = [("hero-venchi.jpg", "Venchi", "Vende subito: regali di Natale, spedizione gratuita con scadenza, pulsante per acquistare."),
           ("hero-giolitti.jpg", "Giolitti", "Mette in scena il locale e «Dal 1900». È l'unico che mostra il suo negozio."),
           ("hero-pepino.jpg", "Pepino", "Tutto sul Pinguino, il prodotto simbolo. Nessun invito all'azione."),
           ("hero-vivoli.jpg", "Vivoli", "Una sola foto, l'affogato nella tazza a marchio. Il titolo arriva sotto."),
           ("hero-la-romana.jpg", "La Romana", "Prodotto gourmet e logo al centro, otto lingue. Nessuna frase sulla foto."),
           ("hero-teatro.jpg", "Gelateria del Teatro", "L'orario in italiano e inglese. La qualità degli ingredienti non si vede."),
           ("hero-fassi.jpg", "Fassi oggi", "Un prodotto alla volta. Mancano il Palazzo, il tour e l'inglese.")]

FORTI = [("Un palazzo intero, dal 1928", "700 m² in una ex scuderia all'Esquilino, con il laboratorio a vista e i macchinari d'epoca. Nessuno dei competitor mostra il proprio laboratorio."),
         ("Una famiglia con un volto", "Cinque generazioni, e Andrea Fassi che ci mette la faccia con ironia romana. Nei commenti la gente parla di infanzia e di affetto."),
         ("Prodotti con nome e storia", "Sanpietrino, Caterinetta, Ninetto, il Telegelato del 1927: simboli che ci sono già, come il Pinguino per Pepino."),
         ("Un prezzo onesto e un pubblico che lo dice", "4,5 su 12.017 recensioni Google, primo nelle classifiche di Time Out e National Geographic.")]

PERS = [("Il pubblico principale", "Il viaggiatore", "Cerca qualcosa da raccontare al ritorno. Ha paura della trappola per turisti e della fila."),
        ("Il pubblico del cuore", "Il romano che torna", "Vuole ritrovare un pezzo della sua storia e farlo vedere a qualcuno. Ha paura che non sia più come una volta."),
        ("Il pubblico di tutti i giorni", "Chi porta il dolce", "Vuole fare bella figura a cena. Si preoccupa che si sciolga, della fila e del parcheggio.")]

CINQUE = [("Il freddo", "Mestiere", "Le macchine d'epoca in sala e il banco di marmo: il gelato fatto come dal 1880, sotto gli occhi di chi entra."),
          ("Il palazzo", "Storicità", "Gli archi del logo tornano in cornici, insegne, menù e ingressi."),
          ("Il laboratorio", "Qualità", "Un punto da cui guardare i maestri al lavoro, con il loro nome."),
          ("Le strade di Roma", "Italianità", "Il sanpietrino su espositori e tavoli: un tratto di strada romana."),
          ("La famiglia", "Legame", "Documenti, foto e cinque generazioni, in italiano e in inglese.")]

PASSI = [("1", "Mettere le basi", ["Prima il gusto: assaggio alla cieca e verifica di ricette e fornitori con il laboratorio",
                                    "Una sola storia verificata, con una risposta chiara sulla proprietà",
                                    "Manuale di marca: payoff, valori e tono, in italiano e inglese",
                                    "Sito in inglese, nuova home con il Palazzo, schede con ingredienti e origine",
                                    "Una pagina tour con calendario, prezzo unico e pagamento"], "Si parte da ciò che oggi fa perdere clienti e credibilità"),
         ("2", "Costruire l'esperienza", ["Design concept che nasce dal Palazzo e arriva in via Piave",
                                          "Percorso in sala in cinque tappe, dal banco al laboratorio",
                                          "Il cartoncino con la storia in ogni scatola di Sanpietrini",
                                          "Degustazione mensile con Andrea; omaggi al posto degli sconti",
                                          "Tre rubriche social: un oggetto dell'archivio, un prodotto in laboratorio, Andrea risponde"], "È la parte che rende Fassi riconoscibile ovunque"),
         ("3", "Crescere", ["Una scatola regalo «Telegelato», prima a Roma",
                            "Spedizioni in Italia solo dopo un test su costi e temperature",
                            "Nuovi punti vendita quando il concept funziona nelle due sedi",
                            "Il 2030: 150 anni di Fassi, quattro anni per costruire l'evento"], "È la parte che porta Fassi fuori da Roma")]

PROP = [("Fase 1", "Le basi", ["Verifica di storia, documenti e primati con la famiglia", "Manuale di marca e payoff", "Sito: home, storia, schede e tour, in italiano e inglese"],
         "Un marchio con una voce sola", "Fassi si presenta allo stesso modo ovunque, anche agli stranieri."),
        ("Fase 2", "L'esperienza", ["Design concept e manuale per le due sedi", "Cartoncino e confezioni", "Piano editoriale e rubriche social"],
         "Un format replicabile", "Ogni nuovo punto vendita parte da un kit già pronto."),
        ("Fase 3", "La crescita", ["Scatola regalo e test del Telegelato", "Campagne per sede, in italiano e inglese", "Controllo mensile di vendite, tour e recensioni"],
         "Crescita misurata", "Si apre solo quando una cosa ha già dimostrato di funzionare.")]

def pagina():
    fac = G.foto("palazzo/Palazzo_del_Freddo_05_01_2020.jpg", maxw=1300, q=80)
    imp = G.foto("palazzo/la-vecchia-impastatrice.jpg", maxw=1100, q=80)
    tele = G.foto("archivio/telegelato.jpeg", maxw=1000, q=80)
    copp = G.foto("palazzo/gelateria-fassi-palazzo-del-freddo-roma_02.jpg", maxw=1300, q=80)

    nav = "".join('<a href="#%s">%s</a>' % (a, E(t)) for a, t in SEZ)
    anni = "".join('<li class="%s"><span class="n">%s<small>%s</small></span><span class="b"><i style="--w:%.1f%%"></i></span><span class="a">%d</span></li>'
                   % ("fassi" if n.endswith("Fassi") else "", E(n), E(c), (2026 - y) / 150 * 100, y) for n, c, y in ANNI)
    freni = "".join('<li data-r style="--d:%.2fs"><b>%s <small>%s</small></b><p>%s</p></li>' % (i * .08, E(a), E(b), E(c)) for i, (a, b, c) in enumerate(FRENI))
    altri = []
    for i, (n, d, t, l, ven) in enumerate(ALTRI):
        extra = ('<div class="venchi" aria-label="Ricavi Venchi: circa 1,5 milioni nel 1998, 280 milioni nel 2025">'
                 '<div><span>1998</span><span><i style="--w:.54%"></i> circa 1,5 milioni €</span></div>'
                 '<div><span>2025</span><span><i style="--w:100%"></i></span></div><div><span></span><span>280 milioni €, oltre 220 negozi</span></div></div>') if ven else ""
        altri.append('<article class="altro" data-r style="--d:%.2fs"><h3>%s</h3><p class="chi">%s</p>%s<p>%s</p><p class="leva"><span>Cosa ha funzionato:</span> %s</p></article>'
                     % (i % 2 * .1, E(n), E(d), extra, E(t), E(l)))
    vetrine = "".join('<figure>%s<figcaption><b>%s.</b> %s</figcaption></figure>' % (img(schermata(f), "La home di " + n), E(n), E(c)) for f, n, c in VETRINE)
    forti = "".join('<li data-r><div><h3>%s</h3><p>%s</p></div></li>' % (E(a), E(b)) for a, b in FORTI)
    pers = "".join('<li data-r style="--d:%.2fs"><span class="tag">%s</span><b>%s</b><span>%s</span></li>' % (i * .08, E(a), E(b), E(c)) for i, (a, b, c) in enumerate(PERS))
    cinque = "".join('<li><b>%s</b><i>%s</i><span>%s</span></li>' % (E(a), E(b), E(c)) for a, b, c in CINQUE)
    passi = "".join('<article class="passo" data-r style="--d:%.2fs"><span class="num">%s</span><h3>%s</h3><ul>%s</ul><p class="quando">%s</p></article>'
                    % (i * .1, n, E(t), "".join("<li>%s</li>" % E(x) for x in li), E(q)) for i, (n, t, li, q) in enumerate(PASSI))
    prop = "".join('<li data-r><div><p class="fase">%s</p><h3>%s</h3></div><ul>%s</ul><p class="esito"><b>%s</b>%s</p><p class="eur">Investimento: da definire</p></li>'
                   % (E(f), E(t), "".join("<li>%s</li>" % E(x) for x in li), E(r), E(s)) for f, t, li, r, s in PROP)

    corpo = f'''<header class="top"><img src="{G.LOGO}" alt="Gelateria Fassi, dal 1880" width="62" height="40"><b>Think BIG per Gelateria Fassi</b><nav aria-label="Sezioni">{nav}</nav></header>
<main id="content">

<section class="ap">
  <p class="lab" data-r>Una proposta di Think BIG per Andrea Fassi</p>
  <h1 data-r style="--d:.08s"><span class="w2">Gelateria</span><span>Fassi</span></h1>
  <p class="ap__pay" data-r style="--d:.18s">Il solito,<br>dal 1880.</p>
  <figure class="ap__pic" data-avvolgi="b .5">{img(fac, "La facciata del Palazzo del Freddo Giovanni Fassi, a Roma", ' fetchpriority="high"')}</figure>
  <p class="ap__sub" data-r>Come far crescere un marchio che ha già quello che non si può copiare.</p>
  <p class="ap__chi">Dicembre 2026</p>
</section>

<section class="sez" id="punto" data-avvolgi="f 0px">
  <div class="in">
    <p class="lab" data-r>Il punto</p>
    <h2 data-r>Fassi ha la storia più lunga, <em>ma la racconta poco.</em></h2>
    <p class="lead" data-r>Fra le gelaterie storiche italiane Fassi è la più antica: ha aperto nel 1880, prima di Pepino, Giolitti, Vivoli e La Romana. Gli altri però hanno fatto della loro storia un marchio. Fassi non ancora.</p>
    <ol class="anni" data-r aria-label="Anni di attività al 2026">{anni}</ol>
    <ul class="freni">{freni}</ul>
    <p class="nota">Dati al 15 dicembre 2026, da sito, Google, Instagram e Libreria inserzioni di Meta.</p>
  </div>
</section>

<section class="sez scuro" id="altri" data-avvolgi="b 0px">
  <div class="in">
    <p class="lab" data-r>Come sono cresciuti gli altri</p>
    <h2 data-r>Sono partiti tutti da una bottega. <em>Poi hanno trovato un metodo.</em></h2>
    <p class="lead" data-r>Venchi, La Romana, Giolitti e Pepino nascono, come Fassi, da una bottega storica. Hanno cominciato a crescere quando hanno curato anche il marchio, con un prodotto simbolo, negozi progettati e un modo di lavorare che si ripete uguale.</p>
    <div class="altri">{"".join(altri)}</div>
    <div class="vetrine">
      <div class="vetrine__top"><h3 data-r>E i loro siti? Eccoli.</h3><div class="frecce"><button type="button" data-v="-1" aria-label="Precedente">&larr;</button><button type="button" data-v="1" aria-label="Successivo">&rarr;</button></div></div>
      <div class="rullo" tabindex="0" aria-label="Le home dei competitor">{vetrine}</div>
      <p class="verdetto" data-r>Siti esteticamente nella media. Non è la vetrina che li ha fatti crescere, è il metodo.</p>
    </div>
  </div>
</section>

<section class="sez chiaro" id="differenza" data-avvolgi="f 40px">
  <div class="in diff">
    <figure class="diff__pic" data-r>{img(imp, "La vecchia impastatrice esposta nel salone del Palazzo del Freddo")}<figcaption>La vecchia impastatrice, nel salone del Palazzo del Freddo.</figcaption></figure>
    <div>
      <p class="lab" data-r>La differenza di Fassi</p>
      <h2 data-r>Cosa ha Fassi <em>che gli altri non hanno</em></h2>
      <p class="lead" data-r>Non serve copiare nessuno. Fassi ha già quattro cose che gli altri non possono comprare né imitare.</p>
      <ul class="forti">{forti}</ul>
    </div>
  </div>
  <div class="in vuoto" data-r>
    <h3>Lo spazio libero</h3>
    <p style="margin-top:8px;color:var(--ink2)">Cose che non abbiamo trovato in nessuno dei competitor:</p>
    <ul><li>un tour del laboratorio con museo e degustazione, prenotabile online in più lingue;</li><li>gelato e semifreddi storici spediti a casa dal proprio sito;</li><li>un archivio digitale di manifesti, macchinari e ricette d'epoca.</li></ul>
    <div class="vuoto__dove">
      <h4>Dove ci porta</h4>
      <p>Sono tre strade per crescere fuori dal Palazzo senza perdere il Palazzo.</p>
      <ol>
        <li><strong>Il tour</strong> Fa del Palazzo la casa madre: lo si visita, se ne parla al ritorno. Così ogni nuovo negozio, a Roma o fuori, rimanda a un posto vero, cosa che Venchi e La Romana non hanno.</li>
        <li><strong>La spedizione</strong> Porta il gelato dove Fassi ancora non c'è. Gli ordini dicono in quali città aprire, prima di firmare un affitto.</li>
        <li><strong>L'archivio</strong> È la materia del manuale: ogni sede nuova nasce già con la sua storia, i suoi manifesti e le sue ricette.</li>
      </ol>
      <p class="vuoto__fine">Per crescere Fassi non deve diventare una catena come le altre. Può allargarsi mettendo il Palazzo al centro, perché lì c'è quello che gli altri non possono copiare.</p>
    </div>
  </div>
</section>

<section class="sez" id="posizionamento" data-avvolgi="b 0px">
  <div class="in">
    <p class="lab" data-r>Il posizionamento</p>
    <p class="pos__frase" data-r>Non la gelateria più antica. <em>Quella dove si torna.</em></p>
    <p class="lead" data-r>Sui primati c'è sempre qualcuno che li contesta, e non conviene inseguirli. Conviene essere il posto dove si torna, e dove si porta qualcuno per la prima volta.</p>
    <div class="sedi">
      <article data-r><h3>Il Palazzo del Freddo</h3><p class="chi">Via Principe Eugenio, vicino a Termini</p><p>Qui il gelato si vive: il salone, il laboratorio, il tour. Anche chi entra solo per un cono si porta via un pezzo di storia.</p></article>
      <article data-r style="--d:.1s"><h3>Via Piave</h3><p class="chi">Angolo Piazza Fiume</p><p>Qui il gelato si porta a casa, con la sua storia. In questa via Giovanni aprì la «Grande gelateria elettrica siciliana», e il negozio di oggi ne è l'erede.</p></article>
    </div>
    <div class="pubblico"><h3 data-r>A chi parliamo</h3><ul class="pers">{pers}</ul></div>
    <div class="kit">
      <figure class="kit__pic" data-r>{img(tele, "Manifesto d'epoca del Telegelato Giuseppina, Palazzo del Freddo")}</figure>
      <div>
        <p class="lab" data-r>Perché è replicabile</p>
        <h2 data-r>Cinque elementi <em>che si portano ovunque</em></h2>
        <p class="lead" data-r>Il Palazzo è già un concept, basta il nome per vederlo. Da lì ricaviamo cinque elementi, ognuno legato a un valore, e li mettiamo in un manuale unico con materiali, colori, luci, divise e confezioni. Lo proviamo prima in via Piave; poi ogni nuovo punto vendita parte da quel manuale, come succede da Venchi e da La Romana.</p>
        <ul class="cinque" data-r>{cinque}</ul>
      </div>
    </div>
  </div>
</section>

<section class="sez bord pay" id="payoff" data-avvolgi="f 0px">
  <p class="lab" data-r>Il payoff</p>
  <p class="pay__big" data-r><span>Il solito,</span><span>dal 1880.</span></p>
  <p class="pay__spiega" data-r>«Il solito» è la tradizione: le stesse ricette, gli stessi gesti, lo stesso palazzo, da cinque generazioni.</p>
  <p data-r>Mentre gli altri inseguono la novità, Fassi tiene il filo: Sanpietrino, Caterinetta e Telegelato si fanno ancora come allora. «Dal 1880» dice da quanto tempo, senza bisogno di primati, ed è una frase che può firmare solo Fassi. Sostituisce i tre payoff usati oggi.</p>
  <div class="tre">
    <article data-r><p class="lab">Contro</p><h3>Il gusto del momento</h3><p>Dura una stagione e a chi lo ha mangiato lascia poco. Per Fassi il gelato non è moda, ma tradizione.</p></article>
    <article data-r style="--d:.08s"><p class="lab">Per</p><h3>Un gusto che passa di mano</h3><p>Quasi nessuno ha scelto da solo il suo gusto di sempre: c'è stato un padre, una nonna, un'amica.</p></article>
    <article data-r style="--d:.16s"><p class="lab">Il gesto</p><h3>Passa il tuo solito</h3><p>Porta al Palazzo del Freddo qualcuno che non c'è mai stato e fagli assaggiare quello che prendi tu da sempre.</p></article>
  </div>
  <div class="ovunque">
    <figure data-r>{img(copp, "Una coppetta di gelato Fassi con la scritta «dove il gelato è tradizione»")}</figure>
    <div>
      <h3 data-r>La tradizione viaggia</h3>
      <p data-r style="margin-top:12px">Ogni nuovo negozio si porta dietro le stesse ricette e la stessa storia. Per questo la frase funziona anche quando Fassi cresce: che apra a Roma o lontano, quello che arriva è il solito, dal 1880.</p>
      <form class="card" data-cartoncino data-r>
        <h3>La tua storia con Fassi</h3>
        <label><span>Dal</span><input name="dal" placeholder="1974" inputmode="numeric" maxlength="4" autocomplete="off"></label>
        <label><span>Mi ci ha portato</span><input name="chi" placeholder="Mio padre, la domenica" autocomplete="off"></label>
        <label><span>Il gusto di allora</span><input name="solito" placeholder="Crema e cioccolato, con la panna" autocomplete="off"></label>
        <button type="submit">Mettila sul nastro</button>
      </form>
    </div>
  </div>
</section>

<section class="sez chiaro" id="percorso" data-avvolgi="b 0px">
  <div class="in">
    <p class="lab" data-r>Come lo faremmo noi</p>
    <h2 data-r>Tre passi, <em>in quest'ordine.</em></h2>
    <p class="lead" data-r>Non si tratta di copiare Venchi. Famiglia, ricette e prezzo onesto non si toccano; quello che costruiamo intorno sono l'esperienza, il design e i processi.</p>
    <div class="passi">{passi}</div>
    <p class="ordine" data-r><b>L'ordine conta.</b> Prima si sistema il gusto, poi l'esperienza nelle sedi, e solo alla fine si fa pubblicità. Se il gelato delude, una campagna sulla qualità porta soltanto altre recensioni negative.</p>
  </div>
</section>

<section class="sez" id="proposta" data-avvolgi="f 0px">
  <div class="in">
    <p class="lab" data-r>La proposta</p>
    <h2 data-r>Cosa facciamo, <em>fase per fase.</em></h2>
    <ul class="prop">{prop}</ul>
    <p class="nota">Tempi e investimento si definiscono dopo un sopralluogo nelle due sedi.</p>
  </div>
</section>

<section class="fine scuro" data-avvolgi="b 0px">
  <p class="f1" data-r>Il solito, <em>dal 1880.</em></p>
  <p class="f2" data-r>Il prossimo capitolo lo scriviamo insieme.</p>
</section>
<footer class="foot"><span>Think BIG Agency per Gelateria Fassi · Dicembre 2026</span><span>Fonti: sito e profili di Fassi e dei competitor, Google, TripAdvisor, Libreria inserzioni di Meta. Dati al 15 dicembre 2026.</span></footer>
</main>
<div class="toast" role="status" aria-live="polite"></div>'''

    cerca = ("Presentazione e preventivo di un'agenzia per una gelateria storica di Roma, aperta dal payoff «Il solito, dal 1880.». "
             "Si scorre una sola pagina: il punto, come sono cresciuti i marchi concorrenti con le loro home a confronto, i punti di forza, il posizionamento, il payoff, il percorso in tre passi e la proposta. "
             "Un nastro arancione preso dal logo attraversa la pagina passando davanti e dietro a foto e titoli; si può scrivere il proprio gusto preferito e vederlo scorrere sul nastro. Toni crema, bordeaux e marrone scuro, titoli in Bodoni.")
    js = '''(function(){var d=document;d.documentElement.classList.add("js");
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("vis");io.unobserve(e.target);}});},{rootMargin:"0px 0px -8% 0px"});
d.querySelectorAll("[data-r]").forEach(function(el){io.observe(el);});
setTimeout(function(){d.querySelectorAll("[data-r]:not(.vis)").forEach(function(el){var r=el.getBoundingClientRect();if(r.top<innerHeight)el.classList.add("vis");});},2500);
var rullo=d.querySelector(".rullo");function va(k){var f=rullo.querySelector("figure");rullo.scrollBy({left:k*(f.offsetWidth+20),behavior:"smooth"});}
d.querySelectorAll("[data-v]").forEach(function(b){b.addEventListener("click",function(){va(+b.dataset.v);});});
rullo.addEventListener("keydown",function(e){if(e.key==="ArrowRight"){e.preventDefault();va(1);}if(e.key==="ArrowLeft"){e.preventDefault();va(-1);}});
var link=d.querySelectorAll(".top nav a"),so=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)link.forEach(function(a){a.classList.toggle("on",a.getAttribute("href")==="#"+e.target.id);});});},{rootMargin:"-45% 0px -50% 0px"});
d.querySelectorAll("main section[id]").forEach(function(s){so.observe(s);});})();'''
    doc = f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gelateria Fassi | Il solito, dal 1880. Proposta Think BIG</title>
<meta name="claude:search" content="{E(cerca)}">
<meta name="robots" content="noindex">
<style>
{cormorant()}
{rd("presentazione.css")}
</style>
</head>
<body data-nastro="fisso" data-nastro-ampiezza=".57">
{corpo}
<script>{js}</script>
<script>{rd("vendor", "three-r158.min.js")}</script>
<script>{rd("nastro.js")}</script>
</body>
</html>
'''
    out = os.path.join(QUI, "..", "presentazione.html")
    open(out, "w", encoding="utf-8", newline="\n").write(doc)
    print(out, len(doc) // 1024, "KB")

if __name__ == "__main__":
    pagina()
