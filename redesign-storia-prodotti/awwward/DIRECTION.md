# Gelateria Fassi — direzione di design per Storia e Prodotti

Scelta di Andrea del 14/12/2026: Caffè Gilli e Lucciano's, più una hero con la foto del Palazzo del Freddo.

## Da dove viene ogni scelta

| Cosa | Preso da | Come diventa Fassi |
|---|---|---|
| Hero: foto a tutto schermo che scorrendo si stringe in un riquadro centrale, col testo ai lati | Gilli, apertura di «Casa Gilli» | La facciata del Palazzo del Freddo. Il titolo «La Storia» resta fermo e cambia colore dove esce dalla foto |
| Titoli in serif sottile, tutto maiuscolo, su due o tre righe | Gilli | Bodoni Moda, che Fassi usa già |
| Pannello scuro pieno accanto a una foto | Gilli, «The oldest historical café» | Pannello bordeaux con il disegno del Palazzo, per il blocco che porta a `/palazzo-del-freddo` |
| Striscia orizzontale da trascinare, con cursore tondo | Gilli | Le dieci pubblicità d'epoca del Telegelato e del Palazzo del Freddo, sul fondo scuro del 1928 |
| Bottone a pillola col bordo sottile, link maiuscolo sottolineato con freccia | Gilli | Bordeaux Fassi |
| Prodotti fotografati su carta colorata | Gilli, home e shop | Le foto di oggi (fondo bianco) fuse su tre toni di carta, senza rifarle |
| Colonna a sinistra con l'anno grande e l'indice degli anni, ferma mentre si scorre | Lucciano's, Storia | 1880, 1900, 1928, 1946, Oggi |
| Anni enormi sullo sfondo, che si muovono più piano del testo | Lucciano's, Storia | Stessi cinque anni, in Bodoni |
| Didascalie con punto, linea e scritta in maiuscoletto | Lucciano's | Sotto ogni foto e ogni pubblicità |
| Parola gigante dietro al titolo dei prodotti, categorie come etichette di testo con la linea sopra | Lucciano's, Prodotti | «Dal 1880» dietro a «Prodotti»; Tutti, Gelateria, Telegelato Giuseppina, Promo, Gadget |

Non si prende: i caratteri dei due siti, i loro colori (blu Gilli, nero Lucciano's), le loro foto.

## Colori

- Fondo pagina `#FEFFF6` (quello di oggi), fondo della linea del tempo `#F5F2E6`.
- Testo `#212121`, scuro del logo `#2F2B24` per il capitolo del 1928 e il piede.
- Bordeaux `#900042` per bottoni, bollino sconto, note di ritiro e pannello del Palazzo.
- Crema `#F3EBDD` per i testi sullo scuro.
- Carte dei prodotti: avorio `#EFE7D8`, cipria `#EBD9CD`, salvia `#E2E3D3`.
- Arancio del logo `#EC6608`: resta solo nel logo.

## Caratteri

Bodoni Moda (titoli, anni, citazioni, nomi dei prodotti) e Jost (testi, etichette, bottoni). Titoli maiuscoli a peso 400; anni a peso 500–600; testi a 17 px con interlinea 1,7.

## Pagina Storia, sezione per sezione

1. Testata sottile sempre visibile: menu, pillola «Prodotti», logo al centro, lingua, account, carrello. Il menu completo si apre a tutto schermo.
2. Hero con il Palazzo del Freddo (vedi sopra). Sul telefono: titolo, foto, testo, senza blocco dello scroll.
3. Linea del tempo in cinque tappe. I quattro capitoli sono aperti, non più a fisarmonica. «Tra le due guerre» ha due paragrafi e diventa due tappe: 1928 (fondo scuro, con le pubblicità) e 1946. La tappa 1946 racconta la guerra e il dopoguerra, e «Tra le due guerre» lì sarebbe sbagliato: la sua etichetta è «La ripresa postbellica», parole prese dal sottotitolo che il sito ha già («…alla ripresa postbellica»). È l'unica etichetta nuova della pagina e va confermata.
4. Chiusura del racconto in grande, al centro.
5. Blocco «Palazzo del Freddo» con il bottone «Scopri il Palazzo e il Team».
6. Piede con i contenuti di oggi.

## Pagina Prodotti

1. Titolo «Prodotti» con «Dal 1880» gigante dietro, categorie, conteggio e ordinamento.
2. Griglia a tre colonne. Quattro prodotti che compaiono nel racconto (Sanpietrini, Caterinetta, Ninetto, Cassata) occupano due colonne e portano una frase presa dalla pagina Storia. Stanno al primo, quarto, undicesimo e quattordicesimo posto: così le righe sono piene a tre e a due colonne e l'ordine a schermo è lo stesso del codice. Quando si sceglie una categoria o un ordine per prezzo i prodotti tornano tutti della stessa misura.
3. I venti prodotti stanno in una pagina sola. Il sito di oggi li divide in due pagine (sedici e quattro): sul sito vero resta da decidere se tenere la paginazione.
4. Fascia finale che rimanda alla Storia.

Nella prova funzionano l'ordine predefinito e i due ordini per prezzo. Popolarità, valutazione e «più recente» dipendono da dati che ha solo il negozio: se si scelgono, compare un avviso e la tendina torna com'era.

## Scheda prodotto (20 pagine, una per prodotto)

Riferimento: la scheda di Caffè Gilli, che ha la stessa composizione dello stato finale della hero della Storia (titolo a sinistra, immagine al centro, testo a destra). Da Lucciano's la parola grande dietro al prodotto.

1. Briciole come oggi: «Home - Prodotti - nome» su 18 schede, «Home - Gadget - nome» sui due gadget.
2. Tre colonne su computer. A sinistra categoria, nome in maiuscolo (la parte dopo il trattino, per esempio «ritiro via Piave 65», va su una riga piccola sotto), descrizione del sito e riga della disponibilità. Al centro la foto su un pannello verticale color carta, con la parola del prodotto in grande dietro, le miniature e il contatore; resta ferma mentre le colonne scorrono. A destra prezzo, scelte, quantità, totale e bottone.
3. Le scelte (formato, gusto, sede di ritiro) sono pulsanti a pillola al posto dei menu a tendina, con gli stessi nomi e valori di WooCommerce. Il prezzo si aggiorna con la variante, compaiono il prezzo barrato se è in sconto, la nota della variante (per esempio gli ingredienti del Passetto) e «Esaurito» quando non è disponibile. Le combinazioni che non esistono si spengono.
4. I prodotti che oggi non si comprano online (cono/coppetta, Frulletto, Micione, Ninetto, Tramezzino) mostrano prezzo, disponibilità e la frase del sito «Il prodotto è acquistabile solo in sede.»
5. Riquadro «Acquista e ritira in negozio», solo sui prodotti acquistabili, col testo di oggi e il suo grassetto («saltando la fila»).
6. Per Sanpietrini, Caterinetta, Ninetto e Cassata, la frase presa dalla Storia con il link alla tappa.
7. «Prodotti Correlati» su un pannello pieno, sempre quattro: quelli che il sito mostra oggi. Quando il sito ne propone uno fuori dai venti (succede sui due gadget, col portachiavi), il posto va a un altro della stessa categoria e, se non ce ne sono, al primo della griglia.
8. Sul telefono: titolo, foto da sfogliare col dito, prezzo, scelte, bottone, descrizione; una barra in basso con prezzo e «Acquista» compare quando il bottone esce dallo schermo.

La foto segue la variante come su WooCommerce: se la variante scelta ha una foto sua si va a quella, altrimenti si torna alla prima, anche quando prima si era scelta una miniatura a mano. «Svuota» riporta alla prima foto. Cambiare la quantità non sposta la foto.

Su tablet (fra 600 e 999 px di larghezza) la foto è alta al massimo poco più di metà schermo, così a 768×1024 e a 820×1180 il prezzo si vede senza scorrere su tutte e venti le schede. Fuori da quelle due misure non è garantito: a 600×900 e 600×960 su tre-sei schede il prezzo resta qualche pixel sotto il bordo, e a 999×768 (tablet piccolo in orizzontale) su tredici.

L'ingrandimento delle foto, mentre sfuma via (0,4 s), continua a prendere i clic: un doppio tocco sulla X non finisce su quello che sta sotto, che sul telefono è il carrello. Il rovescio è che per quei 0,4 s un nuovo clic sulla foto non lo riapre.

Le offerte a tempo che il sito scrive in rosso («OFFERTA valida fino al 20 dicembre», «ritirarlo quando vuoi (anche sotto Natale)») restano in evidenza, nel bordeaux del marchio al posto del rosso puro.

Il prezzo «Da 2,20 €» del Cono/coppetta non sta nella sua scheda, che oggi non mostra un prezzo: viene dall'elenco Prodotti.

La tabella «Valori nutrizionali» oggi è vuota su tutte e venti le schede: nella prova compare solo se ha dei valori.

Nella prova nessun bottone manda qualcosa al sito vero: «Aggiungi al carrello» mostra un avviso e fa salire contatore e importo in testata. Nel codice restano i nomi dei campi di WooCommerce e l'indirizzo vero in `data-action`. La quantità è sempre un numero intero fra 1 e 99: il tetto di 99 esiste solo nella prova, perché il carrello è finto; sul sito vero la quantità la controlla il negozio.

## Regola sulla foto del Palazzo

Il piano terra con gli archi si deve vedere sempre (richiesta di Andrea del 14/12/2026). La foto è ancorata in basso in ogni riquadro: nella hero a tutto schermo, mentre si stringe, nei pannelli a metà pagina e sul telefono. Sotto i 1000 px l'altezza della foto è limitata allo spazio che resta sotto il titolo, così il fondo cade dentro il primo schermo. Anche l'ingresso della foto all'apertura (parte ingrandita e si assesta) si allarga verso l'alto, così il fondo non esce dal riquadro nemmeno nel primo secondo. Su schermi larghi e bassi (fino a 880 px di altezza) il pannello «Palazzo del Freddo» ha meno aria e sta in uno schermo; misurato da 720 a 1080 px di altezza. Sotto i 720 px di altezza resta più alto dello schermo di una decina di pixel. Su questi schermi bassi il link del pannello («Scopri il Palazzo e il Team», «Leggi la storia») sta quasi sul bordo inferiore e compare dopo altri 30-40 px di scorrimento, perché le comparse partono quando un elemento è entrato un po' nello schermo.

La regola vale anche per il titolo. Nella prima versione «La Storia» stava in basso a sinistra sopra la foto e copriva il portone e il primo dei cinque archi, dall'apertura fino a metà della corsa. Dal 14/12/2026 sta in alto a sinistra, sopra le finestre, e gli archi restano tutti liberi; sugli schermi larghi e bassi il titolo si rimpicciolisce per non scendere sulla fascia del piano terra. È una scelta mia per rispettare la regola alla lettera: il confronto fra le due versioni è in `awwward/confronto-titolo-hero.jpg`, e per tornare alla prima basta una riga di `stile.css` (`bottom` al posto di `top` nel titolo della hero). Anche il velo scuro che fa leggere il titolo si ferma sopra il marcapiano: il piano terra ha i colori della foto. Sopra la fascia resta solo la parola «Scorri», in basso a destra sul portone verde, finché non si comincia a scorrere.

La hero prende la forma a tutto schermo da una riga di script messa subito dopo la sua apertura, prima del primo disegno: senza quella riga la pagina si apriva per un decimo di secondo nella forma ferma e poi saltava. Se lo script grande non parte entro tre secondi, la hero torna alla forma ferma insieme al resto.

## Movimento (tre momenti per pagina, il resto fermo)

Storia: la hero che si stringe; l'anno che cambia nella colonna e gli anni sullo sfondo; la striscia delle pubblicità da trascinare.
Prodotti: la parola gigante che scorre di lato; i prodotti che si sollevano al passaggio del mouse; il cambio di categoria.
Scheda prodotto: la foto che sfuma quando si cambia miniatura o variante; il bottone che si riempie al passaggio; nient'altro.
Senza JavaScript o con «riduci movimento» attivo tutto il contenuto è visibile e fermo.

## Tecnica

HTML, CSS e JavaScript senza librerie, così il codice si incolla in Elementor o nel tema senza dipendenze. Blocchi fermi con `position: sticky`, comparse con `IntersectionObserver`.

## Tastiera, senza script, stampa

- Il contorno del fuoco è bordeaux sui fondi chiari e crema sui fondi scuri (menu, piede, tappa 1928, pannello del Palazzo, ingrandimento).
- A menu aperto il tasto Tab gira fra la testata e le voci del menu, la pagina dietro non scorre e la testata non si sposta. Nell'ingrandimento delle foto il fuoco resta sul bottone di chiusura. Esc chiude e riporta il fuoco dov'era.
- Senza JavaScript il menu si apre lo stesso (è un link a `#menu`, con «Chiudi»), i comandi che non potrebbero funzionare (categorie, ordinamento, miniature, più e meno della quantità, totale) non compaiono e il modulo d'acquisto resta. Se lo script non si carica entro tre secondi, la pagina torna da sola alla versione senza script.
- In stampa tutti i blocchi sono visibili, senza menu né avvisi.
- Non provato: Safari su iPhone e Mac, Firefox, telefoni veri, lettori di schermo. Le prove sono fatte con Chromium a varie misure.

## Da produrre o decidere

- Foto del Palazzo ad alta risoluzione (oggi 1.284 px di larghezza: su schermi molto grandi è morbida). Quella usata è stata scattata a dicembre: sotto gli archi si vedono l'albero di Natale e le luminarie. Per una hero che resta tutto l'anno serve uno scatto senza addobbi, sempre con il piano terra in vista.
- Nomi e ordine delle categorie, ordine dei prodotti, frasi sui quattro prodotti in evidenza. I nomi «Gelateria» e «Telegelato Giuseppina» sono ricavati dagli indirizzi delle categorie, perché le copie delle pagine non li riportano per esteso: da confrontare con quelli del negozio.
- Etichetta «La ripresa postbellica» sulla tappa 1946 (vedi Pagina Storia, punto 3).
- Due sottotitoli della Storia hanno l'iniziale maiuscola rispetto al sito; sei foto della Storia vengono da altre pagine del sito Fassi.
- Menu, eventi e piede sono trascritti a mano dal sito del 14/12/2026: gli eventi del 12 e 13 dicembre sono già passati e sul sito vero li gestisce il tema.
- Nella prova i prodotti puntano alle schede locali; sul sito vero i link tornano agli indirizzi di oggi.
- Testata: quella della prova è una proposta; le due pagine funzionano anche con la testata di oggi.
- Scheda prodotto: la riga «Totale» (prezzo per quantità) e il link «Contatti» sotto «acquistabile solo in sede» sono aggiunte della prova; la parola grande dietro al prodotto è presa dal nome.
- Valori nutrizionali: se servono vanno compilati, oggi la tabella è vuota ovunque.
- Ninetto risulta esaurito nei dati del sito ma la pagina non lo dice: da decidere se mostrarlo.
