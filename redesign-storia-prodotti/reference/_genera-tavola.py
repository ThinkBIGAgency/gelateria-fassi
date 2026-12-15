import sys, os, glob, base64
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
S, P = sys.argv[1], sys.argv[2]
def src(n):
    p = os.path.join(S, 'ref', 'clean', n + '.jpg')
    if os.path.exists(p): return p
    return sorted(glob.glob(os.path.join(S, 'ref', 'cand', n, '*.png')))[-1]
def img(n, h, out, w=900):
    im = Image.open(src(n)).convert('RGB'); W, H = im.size
    im = im.crop((0, 0, W, min(H, h))); im = im.resize((w, round(im.size[1] * w / W)), Image.LANCZOS)
    path = os.path.join(P, 'reference', out + '.jpg'); im.save(path, quality=74, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(open(path, 'rb').read()).decode(), im.size
for old in ['gilli-prodotti.jpg']:
    op = os.path.join(P, 'reference', old)
    if os.path.exists(op): os.remove(op)
I = {}
for key, n, h in [
    ('fassi-storia', 'fassi-storia', 2050), ('fassi-prodotti', 'fassi-prodotti', 2350),
    ('marchesi-storia', 'marchesi-storia', 2400), ('marchesi-linea-del-tempo', 'marchesi-tl-1', 1700), ('marchesi-prodotti', 'marchesi-prodotti', 3000), ('gilli-home', 'gilli-home', 3200),
    ('giacosa-storia', 'giacosa-storia', 2700), ('giacosa-shop', 'giacosa-shop', 2497), ('lucci-storia', 'lucci-storia', 2050),
    ('ducasse-gelato', 'ducasse-laglace', 2200), ('dandoy-storia', 'dandoy-storia', 3000), ('lucci-prodotti', 'lucci-prodotti2', 2950),
]:
    I[key] = img(n, h, key)
def card(key, nome, pagina, url, nota=''):
    d, (w, h) = I[key]
    return f'''<figure class="shot"><button class="zoom" type="button" aria-label="Ingrandisci {nome}, {pagina}"><img src="{d}" width="{w}" height="{h}" alt="Schermata di {nome}, {pagina}" loading="lazy"></button>
<figcaption><span class="nome">{nome}</span><span class="pag">{pagina}</span><a href="{url}" target="_blank" rel="noopener">{url.replace("https://","").replace("www.","")}</a>{f'<span class="nota">{nota}</span>' if nota else ''}</figcaption></figure>'''
def chips(cs):
    return '<div class="chips">' + ''.join(f'<span class="chip"><i style="background:{c}"></i>{n}<small>{c}</small></span>' for c, n in cs) + '</div>'
html = f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Gelateria Fassi: reference per Storia e Prodotti</title>
<style>
:root{{--bg:#f6f4ef;--ink:#1d1a17;--mute:#6f685f;--line:#dcd7cc;--card:#fff;--acc:#900042}}
*{{box-sizing:border-box}}html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Segoe UI",system-ui,-apple-system,Helvetica,Arial,sans-serif}}
.wrap{{max-width:1240px;margin:0 auto;padding:56px 28px 96px}}
h1,h2,h3{{font-family:Georgia,"Times New Roman",serif;font-weight:400;margin:0;letter-spacing:-.01em}}
h1{{font-size:clamp(34px,5vw,56px);line-height:1.05}}
.sub{{max-width:62ch;color:var(--mute);margin:18px 0 0;font-size:17px}}
.indice{{display:flex;flex-wrap:wrap;gap:8px;margin:28px 0 0;padding:0;list-style:none}}
.indice a{{display:block;padding:8px 14px;border:1px solid var(--line);border-radius:999px;color:var(--ink);text-decoration:none;font-size:14px;background:var(--card)}}
.indice a:hover{{border-color:var(--ink)}}
section{{margin-top:72px;padding-top:36px;border-top:1px solid var(--ink)}}
.testa{{display:grid;grid-template-columns:auto 1fr;gap:6px 22px;align-items:baseline}}
.lett{{font-family:Georgia,serif;font-size:64px;line-height:.9;color:var(--acc)}}
h2{{font-size:clamp(26px,3.4vw,38px);line-height:1.1}}
.da{{grid-column:2;color:var(--mute);font-size:15px}}
.due{{display:grid;grid-template-columns:1fr 1fr;gap:28px 48px;margin:28px 0 0}}
.due h3,.serve h3{{font:600 12px/1.2 "Segoe UI",system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);margin:0 0 10px}}
.due ul,.serve ul{{margin:0;padding-left:18px}}.due li,.serve li{{margin:0 0 9px}}.due p{{margin:0 0 10px}}
.serve{{margin-top:26px;max-width:86ch}}
.chips{{display:flex;flex-wrap:wrap;gap:8px 18px;margin:22px 0 0}}
.chip{{display:inline-flex;align-items:center;gap:8px;font-size:13px}}.chip i{{width:26px;height:26px;border-radius:50%;border:1px solid rgba(0,0,0,.14)}}.chip small{{color:var(--mute);font-family:Consolas,monospace;font-size:12px}}
.shots{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin:30px 0 0;align-items:start}}
.shots.c2{{grid-template-columns:repeat(2,1fr)}}.shots.c4{{grid-template-columns:repeat(4,1fr);gap:16px}}
.shot{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}}
.zoom{{display:block;width:100%;padding:0;border:0;background:none;cursor:zoom-in;max-height:760px;overflow:hidden;position:relative}}
.zoom::after{{content:"";position:absolute;left:0;right:0;bottom:0;height:70px;background:linear-gradient(transparent,rgba(255,255,255,.92));pointer-events:none}}
.zoom img{{display:block;width:100%;height:auto}}
figcaption{{display:grid;gap:2px;padding:14px 16px 16px;border-top:1px solid var(--line);font-size:14px}}
.nome{{font-family:Georgia,serif;font-size:19px}}.pag{{color:var(--mute)}}figcaption a{{color:var(--acc);text-decoration:none;word-break:break-all}}figcaption a:hover{{text-decoration:underline}}
.nota{{margin-top:6px;font-size:12.5px;color:var(--mute)}}
.oggi li{{margin-bottom:8px}}
.tab{{width:100%;border-collapse:collapse;margin-top:26px;font-size:15px}}
.tab th,.tab td{{text-align:left;vertical-align:top;padding:12px 14px 12px 0;border-bottom:1px solid var(--line)}}
.tab th{{font:600 12px/1.2 "Segoe UI",system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}}
.tab td:first-child{{font-family:Georgia,serif;font-size:18px;white-space:nowrap}}.tab td:nth-child(2){{white-space:nowrap;color:var(--mute)}}
.perche{{max-width:86ch;margin:20px 0 0}}
.box{{position:fixed;inset:0;background:rgba(20,16,14,.86);display:none;overflow:auto;padding:28px;z-index:9;cursor:zoom-out}}
.box.on{{display:block}}.box img{{display:block;max-width:min(1100px,100%);height:auto;margin:0 auto;border-radius:6px}}
.piede{{margin-top:72px;color:var(--mute);font-size:13.5px;max-width:86ch}}
@media (max-width:1000px){{.shots.c4{{grid-template-columns:repeat(2,1fr)}}}}
@media (max-width:900px){{.shots,.shots.c2{{grid-template-columns:1fr}}.due{{grid-template-columns:1fr}}.wrap{{padding:36px 18px 72px}}.zoom{{max-height:560px}}.tab td:first-child,.tab td:nth-child(2){{white-space:normal}}}}
@media (max-width:560px){{.shots.c4{{grid-template-columns:1fr}}}}
</style></head><body><div class="wrap">
<h1>Gelateria Fassi<br>reference per Storia e Prodotti</h1>
<p class="sub">Tre direzioni per rifare le due pagine, ognuna presa da siti veri fotografati oggi. Clicca o tocca una schermata per vederla intera. Dimmi quale seguo, o cosa mescolare.</p>
<ul class="indice"><li><a href="#oggi">Com'è oggi</a></li><li><a href="#a">A · Pasticceria storica</a></li><li><a href="#b">B · Archivio in scuro</a></li><li><a href="#c">C · Golosa</a></li><li><a href="#mix">Il mix che consiglio</a></li><li><a href="#serve">Cosa serve</a></li></ul>

<section id="oggi"><div class="testa"><span class="lett">0</span><h2>Com'è oggi</h2><p class="da">gelateriafassi.com, pagine Storia e Prodotti</p></div>
<div class="shots c2">{card('fassi-storia','Fassi','La Storia, oggi','https://www.gelateriafassi.com/storia/')}{card('fassi-prodotti','Fassi','Prodotti, oggi','https://www.gelateriafassi.com/categoria-prodotto/prodotti/')}</div>
<div class="due oggi"><div><h3>Storia</h3><ul><li>146 anni di storia stanno in quattro voci a fisarmonica, tutte chiuse: chi arriva vede quattro titoli con una riga ciascuno.</li><li>Le pubblicità d'epoca del Telegelato e del Palazzo del Freddo, che sono il materiale più bello della pagina, stanno in fondo, staccate dal racconto.</li><li>Le date si leggono solo dentro i testi: 1928 e 1946 compaiono soltanto aprendo il terzo capitolo.</li></ul></div>
<div><h3>Prodotti</h3><ul><li>È la griglia standard di WooCommerce, il programma del negozio online. Le foto sono tutte su fondo bianco, che sul crema della pagina disegna un riquadro, e ogni prodotto lo riempie in modo diverso. Sotto ogni scheda c'è un bottone bordeaux pieno.</li><li>Gelato, semifreddi e gadget (bicchiere, borsa) sono nella stessa griglia, senza filtri. Nel negozio le categorie esistono già (Gelateria, Promo, Gadget), ma la pagina non le mostra.</li><li>I prodotti che hanno una storia, cioè Sanpietrino, Caterinetta e Ninetto, sono presentati come tutti gli altri.</li></ul></div></div>
{chips([('#FEFFF6','fondo'),('#212121','testo'),('#900042','bordeaux dei bottoni'),('#EC6608','arancio del logo'),('#2F2B24','scuro del logo')])}
<p class="da" style="margin-top:14px">Caratteri attuali: Bodoni Moda per i titoli, Jost per i testi. Restano in tutte e tre le direzioni, come il logo.</p></section>

<section id="a"><div class="testa"><span class="lett">A</span><h2>Pasticceria storica</h2><p class="da">da Marchesi 1824 (Milano) e Caffè Gilli (Firenze, dal 1733)</p></div>
<div class="shots c4">{card('marchesi-storia','Marchesi 1824','Storia, apertura','https://www.marchesi1824.com/it-eu/pages/history')}{card('marchesi-linea-del-tempo','Marchesi 1824','Storia, linea del tempo','https://www.marchesi1824.com/it-eu/pages/history','A sinistra il titolo resta fermo, a destra scorrono le foto con l&#39;anno.')}{card('marchesi-prodotti','Marchesi 1824','pagina Cioccolato','https://www.marchesi1824.com/it-eu/collections/chocolate')}{card('gilli-home','Caffè Gilli','home','https://www.caffegilli.com/en','Honorable Mention su Awwwards (agosto 2026).')}</div>
<div class="due"><div><h3>Cosa prendo</h3><ul><li>Fondo chiaro, tanto spazio vuoto, titoli in serif sottile e centrati.</li><li>La storia si apre con una foto a tutta larghezza. Sotto c'è la linea del tempo: a sinistra il titolo resta fermo, a destra scorrono foto alte con l'anno e due righe di testo.</li><li>Griglia dei prodotti divisa da linee sottili, con un riquadro grande ogni tanto e le categorie in riga sopra.</li><li>Ogni prodotto sullo stesso fondo, un tono appena più scuro della pagina (Marchesi), oppure su carta colorata (Gilli). Nome e prezzo piccoli; il bottone compare al passaggio del mouse, sul telefono resta sempre visibile.</li></ul></div>
<div><h3>Come diventa Fassi</h3><p>Storia: apertura con la facciata del Palazzo del Freddo, i capitoli aperti e leggibili lungo la linea del tempo, ogni pubblicità d'epoca accanto al capitolo di cui parla.</p><p>Prodotti: categorie in riga (gelato, semifreddi, Sanpietrini, gadget: i nomi vanno decisi con Fassi), griglia ordinata sul crema di oggi, Sanpietrino, Caterinetta e Ninetto nei riquadri grandi.</p><p>È la più vicina al sito attuale: tiene i colori di oggi e cambia impaginazione e foto.</p></div></div>
{chips([('#FEFFF6','avorio di oggi'),('#ECEEE2','salvia chiara'),('#2F2B24','scuro del logo'),('#900042','bordeaux'),('#D9D8C8','linee')])}</section>

<section id="b"><div class="testa"><span class="lett">B</span><h2>Archivio in scuro</h2><p class="da">da Giacosa 1815 (Firenze) e, solo per gli anni, dalla storia di Lucciano's</p></div>
<div class="shots">{card('giacosa-storia','Giacosa 1815','home, racconto della storia','https://www.giacosafirenze.com/en','Candidato su Awwwards (agosto 2026), senza premi.')}{card('giacosa-shop','Giacosa 1815','Shop','https://www.giacosafirenze.com/en/shop')}{card('lucci-storia','Lucciano&#39;s','pagina Storia','https://luccianos.net/historia','Gelato premium argentino, che ha aperto gelaterie anche a Roma. Site of the Day su Awwwards nel 2020.')}</div>
<div class="due"><div><h3>Cosa prendo</h3><ul><li>Da Giacosa il fondo scuro pieno: il nome in serif color rame, titoli e testi chiari, foto d'epoca che staccano sul fondo.</li><li>Sempre da Giacosa, poco testo per schermata: una frase, poi il paragrafo.</li><li>Per i prodotti, lo shop di Giacosa: riquadri chiari su fondo scuro.</li><li>Da Lucciano's, che è su fondo chiaro, due sole soluzioni: gli anni enormi sullo sfondo e l'indice degli anni a lato, che su schermo grande resta fermo mentre si scorre.</li></ul></div>
<div><h3>Come diventa Fassi</h3><p>Storia: una linea del tempo in cinque tappe (1880, 1900, 1928, 1946, oggi), ognuna con la sua pubblicità d'epoca dove c'è. Il capitolo fra le due guerre si divide in due. Al posto del verde petrolio di Giacosa c'è lo scuro del logo; i titoli restano in Bodoni, in crema e oro spento.</p><p>Prodotti: fondo scuro, ogni prodotto nel suo riquadro chiaro. È la più scenografica e la più lontana dal sito di oggi.</p></div></div>
{chips([('#2F2B24','scuro del logo'),('#F3EBDD','crema'),('#C9A46A','oro spento'),('#900042','bordeaux'),('#EC6608','arancio del logo, poco')])}</section>

<section id="c"><div class="testa"><span class="lett">C</span><h2>Golosa</h2><p class="da">da La Glace di Alain Ducasse (Parigi), Maison Dandoy (Bruxelles, dal 1829) e dai prodotti di Lucciano's</p></div>
<div class="shots">{card('ducasse-gelato','La Glace Alain Ducasse','pagina del gelato','https://www.lechocolat-alainducasse.com/fr/laglace-alainducasse')}{card('dandoy-storia','Maison Dandoy','pagina About','https://maisondandoy.com/about')}{card('lucci-prodotti','Lucciano&#39;s','pagina Prodotti','https://luccianos.net/productos','Site of the Day su Awwwards nel 2020.')}</div>
<div class="due"><div><h3>Cosa prendo</h3><ul><li>Toni caldi da pasticceria (cipria, crema, cacao), presi da Ducasse.</li><li>Foto del gelato grandi e ravvicinate, in due riquadri affiancati (Ducasse).</li><li>La storia come album di famiglia: foto d'archivio alternate a citazioni in corsivo (Dandoy).</li><li>Prodotti ritagliati dallo sfondo, senza riquadri (Lucciano's).</li></ul></div>
<div><h3>Come diventa Fassi</h3><p>Storia: le frasi più forti del racconto diventano citazioni grandi (Giovanni che «preferì licenziarsi» per non tagliarsi i baffi, il no alla società da cui nacque l'Algida), fra una pubblicità d'epoca e l'altra. Sulla Storia è vicina ad A: in più ha le citazioni e il fondo cipria.</p><p>Prodotti: in alto due riquadri grandi con il gelato in primo piano, sotto i prodotti su fondo cipria. I caratteri restano quelli di Fassi.</p><p>È quella che fa più venire voglia di comprare. È anche la meno solenne delle tre, quindi la meno «di lusso».</p></div></div>
{chips([('#F6E6DC','cipria'),('#FBF4EA','crema'),('#4A2414','cacao'),('#900042','bordeaux'),('#EC6608','arancio del logo')])}</section>

<section id="mix"><div class="testa"><span class="lett">+</span><h2>Il mix che consiglio</h2><p class="da">base A, con gli anni grandi di B e le foto ravvicinate di C</p></div>
<table class="tab"><thead><tr><th>Pagina</th><th>Da dove</th><th>Cosa si vede</th></tr></thead><tbody>
<tr><td>Storia</td><td>A, con gli anni di B</td><td>Fondo crema di oggi. Apertura con la facciata del Palazzo del Freddo a tutta larghezza. Sotto, la linea del tempo come in Marchesi (titolo fermo a sinistra, immagini che scorrono a destra) in cinque tappe: 1880, 1900, 1928, 1946, oggi, con l'anno scritto grande. Il capitolo fra le due guerre si divide in due. Una sola tappa su fondo scuro, quella del Palazzo del Freddo (1928), perché è il punto più importante del racconto.</td></tr>
<tr><td>Prodotti</td><td>A, con le foto di C</td><td>Griglia a linee sottili con riquadri grandi per Sanpietrino, Caterinetta e Ninetto (Marchesi), categorie in riga, e in alto una fascia con il gelato fotografato da vicino (Ducasse).</td></tr>
</tbody></table>
<p class="perche">Lo consiglio perché Fassi ha già un fondo chiaro, un serif elegante e un colore scuro d'accento, cioè la stessa impostazione di Marchesi: si parte da lì senza cambiare identità. Sulla Storia oggi le date e le pubblicità d'epoca si vedono poco, e la linea del tempo le porta in primo piano. Sui Prodotti la griglia a riquadri dà spazio a Sanpietrino, Caterinetta e Ninetto.</p></section>

<section id="serve"><div class="testa"><span class="lett">!</span><h2>Cosa serve, qualunque direzione</h2><p class="da">foto dei prodotti e materiale d'archivio</p></div>
<div class="serve"><ul>
<li>Foto dei prodotti. Oggi sono tutte su fondo bianco. In A e nel mix il fondo va portato al tono della pagina; in C i prodotti vanno ritagliati dallo sfondo; in B, con i riquadri chiari, vanno bene quasi come sono.</li>
<li>Gelato da vicino (C e mix). Sul sito ci sono alcune foto ravvicinate di gelato e di lavorazione, larghe 1.200–1.400 pixel: bastano per la prova, per la versione finale è meglio scattarne di nuove.</li>
<li>Archivio. Nella pagina Storia ci sono 11 pubblicità d'epoca (larghe da 663 a 1.463 pixel) e nessuna fotografia: bastano accanto ai testi, non a tutta larghezza. Per l'apertura uso la facciata del Palazzo del Freddo com'è oggi, che sul sito c'è. Una foto d'epoca del Palazzo, se esiste, va chiesta a Fassi. Per il 1880 e il 1900 potrebbe non esserci nessuna immagine.</li>
<li>Lucciano's ha aperto gelaterie anche a Roma. Da loro prendo solo due soluzioni di impaginazione (gli anni grandi, i prodotti ritagliati), non l'aspetto. Se preferisci non averlo fra le reference, la linea del tempo di Marchesi basta da sola.</li>
</ul></div></section>

<p class="piede">Nota sulle fonti. Oggi la ricerca automatica su Awwwards non rispondeva, quindi i siti li ho presi dall'indice che ho in locale (3.250 siti) e i premi sono stati controllati sulle loro pagine pubbliche. Marchesi, Ducasse e Dandoy li ho aggiunti io: sono marchi storici di dolci con un sito curato e un negozio online. Gilli e Giacosa sono dello stesso gruppo e dello stesso studio grafico, quindi le reference indipendenti sono cinque. Venchi, Ladurée e FIX Dessert bloccano le catture automatiche: non li ho potuti fotografare. Nella schermata dei prodotti di Lucciano's un'immagine del loro sito non si carica. Le schermate sono materiale di studio, da non ripubblicare.</p>
</div>
<div class="box" id="box" role="dialog" aria-label="Schermata ingrandita"><img alt=""></div>
<script>
const box=document.getElementById('box'),bi=box.querySelector('img');
document.querySelectorAll('.zoom').forEach(b=>b.addEventListener('click',()=>{{const i=b.querySelector('img');bi.src=i.src;bi.alt=i.alt;box.classList.add('on');box.scrollTop=0;}}));
box.addEventListener('click',()=>box.classList.remove('on'));
document.addEventListener('keydown',e=>{{if(e.key==='Escape')box.classList.remove('on');}});
</script></body></html>'''
out = os.path.join(P, 'reference-fassi.html')
open(out, 'w', encoding='utf-8').write(html)
print('scritto', out, round(os.path.getsize(out) / 1e6, 2), 'MB')
