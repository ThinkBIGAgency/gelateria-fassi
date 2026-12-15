# Gelateria Fassi — stato di partenza delle due pagine

Rilevato il 14/12/2026 dalle pagine pubbliche. Copia dell'HTML in `../sito-attuale/`, schermate in `../reference/fassi-*.jpg`.

## Il sito

- WordPress con Elementor, tema `gelateriafassi` (figlio di Hello Elementor), WooCommerce, WPML (italiano e inglese), Rank Math Pro, LiteSpeed Cache.
- Nessun accesso al codice né al pannello: la nuova grafica nasce come pagine HTML di prova, da portare poi in Elementor o nel tema.
- Caratteri: Bodoni Moda (titoli) e Jost (testi).
- Colori misurati: fondo `#FEFFF6`, testo `#212121`, bordeaux di bottoni e bollino sconto `#900042`. Arancio del logo `#EC6608` (letto dal file SVG del logo).

## Pagina Storia — https://www.gelateriafassi.com/storia/

| Cosa | Com'è oggi |
|---|---|
| Title | Storia - Gelateria Fassi \| Dal 1880 la gelateria di Roma, Palazzo del Freddo |
| Description | Gli albori - una storia tutta italiana di intraprendenza e dedizione |
| H1 | La Storia |
| H2 | Fassi: da cinque generazioni tra i principali protagonisti dei successi nel mondo del gelato artigianale all'italiana. |
| Corpo | Quattro capitoli a fisarmonica, ognuno con titolo, una riga di riassunto e il testo lungo nascosto |
| Capitoli | Gli albori · A cavallo fra '800 e '900 · Tra le due guerre · Dal dopoguerra ad oggi |
| Blocco finale | «Palazzo del Freddo» con bottone «Scopri il Palazzo e il Team» → `/palazzo-del-freddo` |
| Galleria | 11 pubblicità e foto d'epoca (da 663 a 1.463 px di larghezza), in fondo alla pagina |
| Dati strutturati | Article, WebPage, BreadcrumbList, Organization, Person, WebSite |
| Lingue | hreflang `it` e `x-default` |

Da non perdere: tutto il testo dei quattro capitoli così com'è, l'ordine dei capitoli, le 11 immagini d'archivio, il link al Palazzo del Freddo, briciole di pane Home › Storia.

## Pagina Prodotti — https://www.gelateriafassi.com/categoria-prodotto/prodotti/

| Cosa | Com'è oggi |
|---|---|
| Title | Prodotti Archives - Gelateria Fassi \| Dal 1880 la gelateria di Roma, Palazzo del Freddo |
| H1 | Prodotti |
| Griglia | 3 colonne, 12 prodotti per pagina, 20 in tutto su 2 pagine |
| Scheda | foto, bollino sconto (−33%), nome (H2), prezzo («da …» se ha varianti), prezzo al kg dove c'è, nota di ritiro dove c'è, bottone «Acquista» |
| Ordinamento | menu a tendina di WooCommerce (predefinito, popolarità, valutazione, più recente, prezzo) |
| Paginazione | 1 · 2 · → |
| Categorie esistenti | `prodotti`, `prodotti/promo`, `gadget` |
| Dati strutturati | CollectionPage, BreadcrumbList, Organization, WebSite |

Prodotti in pagina 1: Vaschetta di gelato d'asporto, Bicchiere termico, Busta shopper, Passetto gelato vegano, Scatola di Sanpietrini (12 pezzi), Scatola Sanpietrini speciali (5 pezzi), Caterinetta, Vaschetta di panna, Cassata, Cono/coppetta, Frulletto, Gelato «pezzo duro».
In pagina 2: Gianduiotto, Micione, Ninetto, Pandoro Fassi ripieno, Tartufone nero, Torta gelato Fassi, Tramezzino semifreddo, Tronchetto.

Da non perdere: nomi e prezzi esatti, i link alle schede prodotto, il bottone d'acquisto su ogni scheda, il bollino sconto, le note di ritiro («ritiro via Piave 65», «ritiro via Principe Eugenio 65»), ordinamento e paginazione.

## Comune alle due pagine

- Testata: logo, indirizzo «Via Principe Eugenio 65/67, Roma», social (Instagram, Facebook, TripAdvisor), menu (Prodotti, Eventi con le date, Promo, Gadget, Palazzo del Freddo, La storia, Franchising, Tour, Contatti), lingua, account, carrello.
- Piede: «Dal 1880 il gelato di Roma», social (anche TikTok), menu, sedi di Roma e Seoul, telefono e fax, mail, Privacy, Cookie, Termini, riga societaria.
- Tracciamenti: Google Tag Manager `GTM-P7JHRXL`, pixel di Meta via PixelYourSite (eventi PageView e ViewCategory), banner dei cookie di iubenda.

## Foto disponibili sul sito, oltre a quelle delle due pagine

Palazzo del Freddo (`gelateria-fassi-palazzo-del-freddo-roma_02`, `_04`, `_06`, `_07`, `_17`, `Palazzo_del_Freddo_05_01_2020`, `Fassi_Ambientali_web-55`, `la-vecchia-impastatrice`), ritratti della famiglia e del team, foto di Caterinetta, Frulletto e gelato d'asporto con ghiaccio secco.

## Schede prodotto (20 pagine, lette il 14/12/2026)

Ogni scheda ha: briciole «Home - Prodotti - nome», galleria (da 1 a 5 foto, più le foto legate alle varianti), titolo, descrizione breve, riga della disponibilità (su 12 schede), prezzo, scelte (formato, gusto, sede di ritiro), quantità, «Aggiungi al carrello», riquadro «Acquista e ritira in negozio», fisarmonica «Valori nutrizionali», «Prodotti Correlati» (4).

- 12 prodotti con varianti, 3 semplici acquistabili (Bicchiere termico, Busta shopper, Pezzo duro), 5 non acquistabili online con la frase «Il prodotto è acquistabile solo in sede.» (Cono/coppetta, Frulletto, Micione, Ninetto, Tramezzino).
- Da non perdere: nomi dei campi e valori delle varianti di WooCommerce, prezzi per variante, varianti esaurite, descrizioni di variante (ingredienti del Passetto, numero di gusti della Vaschetta), bollino «- 33%» e «Prezzo al kg».

## Scoperte durante il lavoro

| Cosa | Dove | Cosa comporta |
|---|---|---|
| La tabella «Valori nutrizionali» ha solo le intestazioni, senza nessun valore | tutte e 20 le schede | oggi il cliente apre una fisarmonica vuota; nella prova compare solo se compilata |
| Il Ninetto è segnato esaurito nei dati della pagina, ma la pagina non lo scrive | scheda Ninetto | da decidere se mostrarlo |
| Fra i «Prodotti Correlati» compare «Portachiave Sanpietrino» (5,00 €), che non è nell'elenco Prodotti | i due gadget (Bicchiere termico, Busta shopper) | nella prova il quarto posto va alla Scatola di Sanpietrini da 12, il primo prodotto della griglia |
| Quattro schede portano nella descrizione un'offerta scritta in rosso «valida fino al 20 dicembre» | Bicchiere termico, Busta shopper, Cono/coppetta, Vaschetta di gelato | dal 21 dicembre il testo va tolto a mano dal negozio; nella prova l'evidenza resta, in bordeaux |
| La scheda della Torta scrive «Nella sede invia Piave» (manca uno spazio) | scheda Torta gelato | refuso del sito, lasciato com'è nella prova: da correggere nel negozio |
| Il Passetto elenca 4 gusti nel testo ma ha 5 varianti da scegliere | scheda Passetto | testo e varianti del negozio non coincidono: da allineare |
| Le briciole dei due gadget dicono «Home - Gadget», le altre 18 schede «Home - Prodotti» | i due gadget | nella prova restano come oggi |
| Il prezzo «Da 14,00 €» è scritto dal tema con uno spazio normale; i prezzi singoli usano lo spazio non separabile di WooCommerce | le 7 schede col prezzo «Da …» | su colonne strette cifra e «€» possono andare a capo; nella prova è lasciato com'è |
| Il Cono/coppetta non ha un prezzo nella scheda: i prezzi stanno solo nel testo | scheda Cono/coppetta | nella prova si usa «da 2,20 €» dell'elenco |
| La foto del Palazzo è larga 1.284 px | Storia, Prodotti | su schermi grandi è morbida: serve l'originale |
| Il link a TikTok nel piede porta parametri di tracciamento | piede | nella prova sono tolti |
| Chrome non carica le immagini «lazy» finché sono tagliate da un `clip-path` | tecnica delle comparse | le foto che si scoprono col taglio non usano il caricamento pigro |
