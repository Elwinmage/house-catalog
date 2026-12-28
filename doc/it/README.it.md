# house-catalog
> <a href="https://elwinmage.github.io/elwintech/it/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Fa parte di [**ElwinTech**](https://elwinmage.github.io/elwintech/it/) — tutta la casa in Home Assistant, con la sua vista 3D animata: edificio, acqua, acquario, manutenzione e infrastruttura.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/house-catalog.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/house-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/house-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/blob/main/LICENSE.md)

**Lingue disponibili:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](../pt/README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](../nl/README.nl.md)

<p align="center">
<img src="../../trees/items/cherry-tree/image.webp" width="150" alt="">
<img src="../../pond_fish/items/koi/image.webp" width="150" alt="">
<img src="../../paths/items/stepping-stones/image.webp" width="150" alt="">
<img src="../../walls/items/dry-stone/image.webp" width="150" alt="">
<img src="../../fences/items/hedge/image.webp" width="150" alt="">
</p>

Catalogo di dati della [vista della casa](https://github.com/Elwinmage/ha-house-view-component)
per Home Assistant: gli alberi e gli oggetti che disegna intorno alla casa e al suo
interno, i pesci dei suoi laghetti, di che cosa sono fatti e con che cosa sono coperti i
suoi vialetti, le sue terrazze e i suoi muretti, i suoi tipi di recinzione, gli
irrigatori dei suoi circuiti di irrigazione e le sagome delle auto parcheggiate davanti. Aggiungere una specie di albero, un mobile,
un pesce, un tipo di vialetto, una pavimentazione per terrazza, un rivestimento per
muro, una copertina, una recinzione, un modello di irrigatore o una sagoma di automobile è una pull request qui,
non una nuova versione dell'integrazione o della scheda.

| Sezione | Contenuto | Scaricata da | Mostrata da |
|---|---|---|---|
| `trees` | alberi, arbusti e piante acquatiche (ninfea, loto): una forma semplice e fino a quattro rappresentazioni, una per stagione | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `objects` | mobili, elettrodomestici (frigoriferi e congelatori la cui porta si apre) e oggetti da esterno, e le telecamere con il loro angolo di visione, fatti di pochi solidi semplici | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `pond_fish` | pesci da laghetto: un corpo, le sue pinne e le sue varietà di colore | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `paths` | di che cosa è fatto un viale carrabile o un vialetto da giardino: una superficie, oppure moduli posati uno dopo l'altro | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `terraces` | con che cosa è coperta una terrazza, un patio o un deck: doghe, piastrelle, pietra, calcestruzzo | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `walls` | il rivestimento di un muretto o di un muro di sostegno: intonaco, pietra, mattoni, e la sua copertina | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `copings` | ciò che copre un muretto, qualunque sia il suo rivestimento: lastre di pietra, mattoni di coltello, tegole, una lamiera piegata | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `fences` | tipi di recinzione: altezza, spessore, pali, traforate o piene, siepi | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `sprinklers` | modelli di irrigatori da prato: che cosa lanciano, fin dove arrivano, l'arco che coprono | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `vehicles` | sagome di automobili: poche lunghezze e la ripartizione della carrozzeria tra cofano, vetri, tetto e bagagliaio | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `materials` | ciò di cui si possono rivestire le parti di un mobile posato: legni, tessuti, pelli, pietre, metalli, dipinti da pochi numeri | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |

Il catalogo segue le convenzioni di
[reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog): una cartella per
voce, schemi JSON, una release per sezione e lo stesso formato di release, così che
l'[editor di cataloghi](https://github.com/Elwinmage/catalog-editor) e il client di
catalogo trattino le sue sezioni come tutte le altre, una volta dichiarate. Vedere
[doc/consumers.md](../../doc/consumers.md).

Le voci sono **solo dati**: nessun modello 3D, nessuna texture. Un albero è qualche
numero e qualche colore, un oggetto un elenco di parallelepipedi, cilindri, sfere e
coni; la scheda li disegna da sé, nel proprio stile, e un'intera sezione pesa pochi
kilobyte. Vedere [doc/format.md](../../doc/format.md).

## Struttura

```
schema/                         JSON schemas (2020-12)
trees/
  items/<tree_id>/
    tree.json                   name, shape, sizes, one rendering per season
    image.webp                  picture (optional): the four seasons
    thumb.webp                  small picture for lists (optional): summer
objects/
  items/<object_id>/
    object.json                 name, category, parts
    image.webp / thumb.webp     pictures (optional)
pond_fish/
  items/<fish_id>/
    pond_fish.json              name, sizes, swimming, colour varieties
    image.webp / thumb.webp     pictures (optional): every variety, the first one
paths/
  items/<path_id>/
    path.json                   name, kind, width, surface or modules
    image.webp / thumb.webp     pictures (optional): a piece of path from above
terraces/
  items/<terrace_id>/
    terrace.json                name, thickness, surface
    image.webp / thumb.webp     pictures (optional): a square of terrace from above
walls/
  items/<wall_id>/
    wall.json                   name, surface of the faces, coping
    image.webp / thumb.webp     pictures (optional): a piece of wall from the front
copings/
  items/<coping_id>/
    coping.json                 name, surface, height, overhang, folded edges
    image.webp / thumb.webp     pictures (optional): the capped top of a wall from the front
fences/
  items/<fence_id>/
    fence.json                  name, height, thickness, surface, wires, posts
    image.webp / thumb.webp     pictures (optional): a run of fence from the front
sprinklers/
  items/<sprinkler_id>/
    sprinkler.json              name, brand, what it throws, reach, arc
                                (no picture: a model is picked by name, under its icon)
lights/
  items/<light_id>/
    light.json                  name, brand, kind, height, head, beam
                                (no picture: a model is picked by name, under its icon)
solar/
  items/<solar_panel_id>/
    solar_panel.json            name, brand, size standing up, nominal power,
                                colours of the face and of the frame
                                (no picture: a model is picked by name, under its icon)
vehicles/
  items/<vehicle_id>/
    vehicle.json                name, size, wheelbase, wheels, shares of the length
                                (bonnet, windows, boot), belt line, roof
                                (no picture: a silhouette is picked by name, under its icon)
materials/
  items/<material_id>/
    material.json               name, family, metalness, painted surface
    image.webp, thumb.webp      a square of it (render_previews.py)
scripts/                        validate.py, make_release.py, render_previews.py,
                                readme_catalog.py, sync_client.py (description and
                                rules into the editor, description and built-in
                                snapshots into the house view)
client/                         what the tools using the catalog get a copy of: its
                                description (repository, sections) and its rules
```

Il nome di una cartella è l'identificativo della voce. Gli identificativi sono
**stabili**: le viste delle case vi fanno riferimento, quindi una voce non viene mai
rinominata, solo rimossa.

## Alberi

```json
{
  "name": { "en": "Cherry tree", "fr": "Cerisier" },
  "latin": "Prunus avium",
  "shape": "round",
  "evergreen": false,
  "height": { "default": 7, "min": 3, "max": 15 },
  "crown_radius": 3,
  "trunk": { "height": 2.2, "radius": 0.2, "color": "#5a3a30" },
  "seasons": {
    "spring": { "foliage": "#a9d47a", "density": 0.75, "flowers": { "color": "#fbf3f5", "amount": 0.85 } },
    "summer": { "foliage": "#3f8a3a", "fruits": { "color": "#c2182b", "amount": 0.35 } },
    "autumn": { "foliage": "#d9642b", "density": 0.75, "fallen": { "color": "#c9652e", "amount": 0.5 } },
    "winter": { "foliage": "#6b4a3c", "density": 0 }
  }
}
```

- `shape`: `round` (una chioma di ciuffi di foglie: quercia, betulla, alberi da frutto,
  un arbusto), `conical` (coni impilati, che si assottigliano fino in basso: abete
  rosso, abete), `columnar` (una colonna di fogliame fino a terra, arrotondata in cima:
  tasso, cipresso, tuia), `weeping` (una cupola bassa da cui pendono cortine di rami:
  salice piangente) o `palm` (un tronco nudo e un ciuffo di fronde: palma da datteri,
  palma da cocco).
- Le misure sono in metri, per un albero dell'altezza (`height`) predefinita; la scheda
  scala l'intero albero all'altezza scelta quando viene collocato, tra `min` e `max`.
- `seasons`: fino a quattro rappresentazioni. `summer` è obbligatoria; una stagione
  mancante viene disegnata come l'estate (sufficiente per la maggior parte dei
  sempreverdi). Ognuna indica il colore del fogliame (`foliage`), la sua densità
  (`density`: 1 riempie la chioma, 0 lascia i rami spogli) e, facoltativamente, fiori
  (`flowers`), frutti (`fruits`) e foglie o petali caduti (`fallen`), ciascuno con un
  colore e una quantità. La scheda sfuma da una stagione alla successiva.
- `varieties`: i colori in cui esiste un albero, scelti quando viene piantato: ognuna ha
  un `id`, un `name` e il colore dei suoi fiori (`flowers`) e/o dei suoi frutti
  (`fruits`) (una mela rossa, gialla o verde). Senza una scelta, valgono i colori di
  `seasons`.
- `evergreen`: mantiene il fogliame in inverno. Un albero a foglia caduca dovrebbe
  indicare le sue quattro stagioni.
- `keywords`: parole che indicano l'albero in un progetto di Sweet Home 3D, in modo che
  una pianta del progetto venga disegnata con esso.

## Oggetti

```json
{
  "name": { "en": "Chair", "fr": "Chaise" },
  "category": "seating",
  "parts": [
    { "shape": "box", "width": 0.04, "height": 0.9, "depth": 0.04, "x": -0.19, "z": -0.19, "color": "#8a6a45" },
    { "shape": "box", "width": 0.42, "height": 0.04, "depth": 0.42, "elevation": 0.41, "color": "#b8915f", "tint": true }
  ]
}
```

- Un oggetto poggia a terra, **centrato sulla propria impronta**, con il fronte verso
  +z; x è la larghezza, y l'altezza, z la profondità, in metri.
- `parts`: `box`, `cylinder`, `sphere` o `cone`, ciascuna con le sue tre misure, la
  posizione del suo centro (`x`, `z`), la quota (`elevation`) della sua base e rotazioni
  facoltative (`yaw`, `pitch`, `roll`, in gradi).
- `tint`: la parte prende il colore scelto per l'oggetto quando viene collocato (il
  colore di un mobile del progetto, per esempio).
- La dimensione di un oggetto è quella delle sue parti; non viene scritta due volte.

## Pesci

```json
{
  "name": { "en": "Koi carp", "fr": "Carpe koï" },
  "latin": "Cyprinus rubrofuscus",
  "length": { "default": 0.5, "min": 0.15, "max": 0.9 },
  "body": { "width": 0.2, "height": 0.22, "tail": 0.2, "fins": "short" },
  "swim": { "speed": 0.18, "depth": "middle", "school": false },
  "varieties": [
    { "id": "kohaku", "name": { "en": "Kohaku (red and white)" }, "base": "#f6f2ea",
      "patches": [{ "color": "#d3301f", "amount": 0.45, "size": "large", "where": "back" }] },
    { "id": "yamabuki-ogon", "name": { "en": "Yamabuki ogon (gold yellow)" }, "base": "#f0bf2c", "metallic": true }
  ]
}
```

- La scheda disegna il pesce da sé, visto per lo più dall'alto: le misure di `body` sono
  frazioni della lunghezza `length` (in metri, dal muso alla coda).
- `varieties`: il colore del corpo (`base`), facoltativamente dei fianchi (`belly`) e
  delle pinne, squame metalliche (`metallic`) e macchie (`patches`: colore, quota del
  dorso coperta, dimensione, posizione). Ogni pesce di un laghetto riceve una livrea
  propria a partire dalla sua varietà; un laghetto può anche indicare colori propri.
- `swim`: velocità di crociera, profondità mantenuta in acqua calda, nuoto in banco.

## Vialetti

```json
{
  "name": { "en": "Stepping stones", "fr": "Pas japonais" },
  "kind": "module",
  "draft": "#b5b0a6",
  "width": { "default": 0.5, "min": 0.3, "max": 1.2 },
  "module": {
    "shapes": ["round", "half-moon"],
    "size": [0.45, 0.45], "thickness": 0.05, "gap": 0.25,
    "colors": ["#8d8a84", "#a39a8c", "#6f7a72"],
    "vary": { "size": 0.25, "angle": 0.5, "side": 0.15, "shade": 0.12 }
  }
}
```

- Un vialetto è posato lungo un asse ed è largo `width` metri; `draft` è il colore con
  cui viene tracciato sul livello sovrapposto dell'editor.
- `kind: surface` è una striscia continua. La sua texture è dipinta a partire dai soli
  numeri -- colore di base, `grain`, `speckles` (granelli colorati; `stretch` trasforma
  un ciottolo in una scaglia di corteccia o in una scheggia di ardesia), `joints` (gli
  elementi di una superficie posata: masselli, lastre, doghe) e `wheels` (due solchi
  scavati in una carrareccia erbosa) --, così una superficie aggiunta qui non richiede
  nemmeno una riga di codice nella scheda.
- `kind: module` posa elementi uno dopo l'altro, lasciando vedere il terreno tra di
  essi: `shapes` (`round`, `half-moon`, `slab`, `oval`, `stone`), `size` nel senso della
  lunghezza e poi di traverso, `thickness`, `gap` e i colori `colors` da cui sono presi.
  `vary` indica quanto differiscono l'uno dall'altro, così che non ce ne siano due del
  tutto uguali.
- Passi giapponesi, traversine da giardino e rondelle di tronco sono la stessa famiglia
  `module` con numeri diversi: una traversina è una `slab` lunga, una rondella di tronco
  un `round` spesso.

## Terrazze, muri, copertine e recinzioni

```json
{
  "name": { "en": "Dry stone", "fr": "Pierre sèche" },
  "draft": "#c7b99b",
  "surface": {
    "color": "#9c9382", "roughness": 1, "tile": 2.24, "grain": 0.3,
    "joints": { "color": "#4d483f", "cell": [0.14, 0.34], "width": 0.012, "stagger": 0.5, "shade": 0.22, "vary": 0.5 }
  }
}
```

Queste sezioni condividono un'unica `surface`: la texture dipinta della `surface` di un
vialetto, senza i solchi delle ruote, e con `vary` nei suoi `joints` per elementi di
lunghezza irregolare (le pietre di un muro in pietrame a corsi). Con
`"pattern": "irregular"` i giunti non hanno più file: pietre di forme e dimensioni
irregolari incastrate l'una nell'altra, alcune in altre tinte (`tints`), ciascuna
bombata secondo il suo `relief` (un muro di pietre così come vengono, un opus incertum).
`draft` è il colore della voce sul livello sovrapposto dell'editor.

- Una **terrazza** (`terraces`) è posata in piano sul contorno disegnato dall'utente,
  con il terreno livellato sotto: `thickness` è di quanto sporge da quel terreno, e le
  file della `surface` corrono di traverso rispetto al senso di posa indicato
  dall'utente, così le doghe di un deck seguono quel senso.
- Un **muro** (`walls`) è il rivestimento di un muretto o di un muro di sostegno. La
  `surface` si vede sulle sue facce verticali, e una fila è un corso: `cell` indica
  prima l'altezza di una pietra, poi la sua lunghezza. `coping` lo copre (`color`,
  `height`, `overhang`).
- Una **copertina** (`copings`) è ciò con cui l'utente copre un muro al posto del
  coronamento del suo rivestimento, o su un rivestimento che non ne ha: `surface`,
  `height` sopra la sommità del muro, `overhang` su ogni lato e `drop`, di quanto i suoi
  bordi scendono sulle facce (una lamiera piegata). Una fila della sua `surface` corre
  lungo il muro: `cell` indica prima la profondità di una fila di traverso al muro --
  maggiore della larghezza della copertina per un solo elemento di traverso, un mattone
  di coltello o una lastra --, poi la lunghezza di un elemento lungo il muro. Non ha
  `draft`: non viene tracciata sul livello sovrapposto.
- Una **recinzione** (`fences`) è un tipo di recinzione, uno per lato di una proprietà:
  `height` (quella abituale e i limiti proposti), `thickness` (0 per una lamina),
  `surface` e `posts` (`color`, `spacing`, `size`). `open` la rende traforata --
  `pattern` `mesh` (rete metallica a rombi), `grid` (pannello elettrosaldato) o `bars`
  (sbarre tra due correnti), `pitch` tra due fili e `fill`, la quota della lamina che
  coprono -- e `foliage` ne fa una siepe, dalla sommità irregolare. I colori `draft`
  delle recinzioni sono tutti diversi: distinguono i lati di una recinzione mentre la si
  modifica.

## Immagini

`scripts/render_previews.py` disegna `image.webp` e `thumb.webp` a partire dal
descrittore, con la stessa lettura del formato della scheda: l'immagine di un albero
mostra le sue quattro stagioni (primavera, estate / autunno, inverno), quella di un
pesce tutte le varietà, viste dall'alto, e quella di un vialetto un tratto visto in
verticale dall'alto, nella sua scala reale. Una terrazza è un quadrato visto dall'alto,
un muro un tratto visto di fronte con la sua copertina, e una recinzione un tratto alla
sua altezza abituale, con i suoi pali. Una foto o un disegno proprio può sostituirle.

## Contenuto del catalogo

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Alberi</b> (114)</summary>

|  | Albero | Nome botanico | Forma | Fogliame | Altezza | Stagioni |
|---|---|---|---|---|---|---|
| <img src="../../trees/items/actinidia-arguta/thumb.webp" width="48" alt=""> | Hardy kiwi<br>`actinidia-arguta` | <i>Actinidia arguta 'Issai'</i> | tondeggiante | caducifoglio | 5 m (2.25-8) | 4 stagioni |
| <img src="../../trees/items/agapanthus-columba/thumb.webp" width="48" alt=""> | Blue agapanthus<br>`agapanthus-columba` | <i>Agapanthus 'Columba'</i> | colonnare | caducifoglio | 0.7 m (0.32-1.12) | 4 stagioni |
| <img src="../../trees/items/agapanthus-glacier-stream/thumb.webp" width="48" alt=""> | White agapanthus<br>`agapanthus-glacier-stream` | <i>Agapanthus 'Glacier Stream'</i> | colonnare | caducifoglio | 0.9 m (0.41-1.44) | 4 stagioni |
| <img src="../../trees/items/allium-neapolitanum/thumb.webp" width="48" alt=""> | Naples garlic<br>`allium-neapolitanum` | <i>Allium neapolitanum</i> | tondeggiante | caducifoglio | 0.4 m (0.18-0.64) | 4 stagioni |
| <img src="../../trees/items/allium-schoenoprasum-corsican-white/thumb.webp" width="48" alt=""> | Chives 'Corsican White'<br>`allium-schoenoprasum-corsican-white` | <i>Allium schoenoprasum 'Corsican White'</i> | tondeggiante | caducifoglio | 0.3 m (0.14-0.48) | 4 stagioni |
| <img src="../../trees/items/althaea-officinalis/thumb.webp" width="48" alt=""> | Marshmallow<br>`althaea-officinalis` | <i>Althaea officinalis</i> | tondeggiante | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/amelanchier-ovalis/thumb.webp" width="48" alt=""> | Snowy mespilus<br>`amelanchier-ovalis` | <i>Amelanchier ovalis</i> | tondeggiante | caducifoglio | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/apple-tree/thumb.webp" width="48" alt=""> | Melo<br>`apple-tree` | <i>Malus domestica</i> | tondeggiante | caducifoglio | 5 m (2.5-9) | 4 stagioni |
| <img src="../../trees/items/apricot-tree/thumb.webp" width="48" alt=""> | Albicocco<br>`apricot-tree` | <i>Prunus armeniaca</i> | tondeggiante | caducifoglio | 4.5 m (2-8) | 4 stagioni |
| <img src="../../trees/items/artemisia-abrotanum/thumb.webp" width="48" alt=""> | Southernwood<br>`artemisia-abrotanum` | <i>Artemisia abrotanum</i> | tondeggiante | sempreverde | 1 m (0.45-1.6) | 4 stagioni |
| <img src="../../trees/items/aubrieta-mesange-bleue/thumb.webp" width="48" alt=""> | Aubretia 'Mésange Bleue'<br>`aubrieta-mesange-bleue` | <i>Aubrieta 'Mésange Bleue'</i> | tondeggiante | sempreverde | 0.15 m (0.1-0.24) | 4 stagioni |
| <img src="../../trees/items/ballota-pseudodictamnus/thumb.webp" width="48" alt=""> | False dittany<br>`ballota-pseudodictamnus` | <i>Ballota pseudodictamnus</i> | tondeggiante | sempreverde | 0.6 m (0.27-0.96) | 4 stagioni |
| <img src="../../trees/items/brassica-oleracea-daubenton/thumb.webp" width="48" alt=""> | Perennial kale<br>`brassica-oleracea-daubenton` | <i>Brassica oleracea var. ramosa</i> | colonnare | sempreverde | 0.9 m (0.41-1.44) | 4 stagioni |
| <img src="../../trees/items/buddleja-davidii-nanho-blue/thumb.webp" width="48" alt=""> | Butterfly bush 'Nanho Blue'<br>`buddleja-davidii-nanho-blue` | <i>Buddleja davidii 'Nanho Blue'</i> | tondeggiante | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/buddleja-lochinch/thumb.webp" width="48" alt=""> | Butterfly bush 'Lochinch'<br>`buddleja-lochinch` | <i>Buddleja x fallowiana 'Lochinch'</i> | tondeggiante | caducifoglio | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/campanula-portenschlagiana/thumb.webp" width="48" alt=""> | Dalmatian bellflower<br>`campanula-portenschlagiana` | <i>Campanula portenschlagiana</i> | tondeggiante | caducifoglio | 0.15 m (0.1-0.24) | 4 stagioni |
| <img src="../../trees/items/canary-palm/thumb.webp" width="48" alt=""> | Palma delle Canarie<br>`canary-palm` | <i>Phoenix canariensis</i> | palma | sempreverde | 9 m (3-20) | 4 stagioni |
| <img src="../../trees/items/cephalaria-gigantea/thumb.webp" width="48" alt=""> | Giant scabious<br>`cephalaria-gigantea` | <i>Cephalaria gigantea</i> | colonnare | caducifoglio | 2 m (0.9-3.2) | 4 stagioni |
| <img src="../../trees/items/cerastium-tomentosum/thumb.webp" width="48" alt=""> | Snow-in-summer<br>`cerastium-tomentosum` | <i>Cerastium tomentosum</i> | tondeggiante | sempreverde | 0.15 m (0.1-0.24) | 4 stagioni |
| <img src="../../trees/items/cherry-tree/thumb.webp" width="48" alt=""> | Ciliegio<br>`cherry-tree` | <i>Prunus avium</i> | tondeggiante | caducifoglio | 7 m (3-15) | 4 stagioni |
| <img src="../../trees/items/chimonanthus-praecox/thumb.webp" width="48" alt=""> | Wintersweet<br>`chimonanthus-praecox` | <i>Chimonanthus praecox</i> | tondeggiante | caducifoglio | 2.5 m (1.12-4) | 4 stagioni |
| <img src="../../trees/items/coconut-palm/thumb.webp" width="48" alt=""> | Palma da cocco<br>`coconut-palm` | <i>Cocos nucifera</i> | palma | sempreverde | 13 m (4-28) | 4 stagioni |
| <img src="../../trees/items/corylus-maxima-purpurea/thumb.webp" width="48" alt=""> | Purple filbert<br>`corylus-maxima-purpurea` | <i>Corylus maxima 'Purpurea'</i> | colonnare | caducifoglio | 5 m (2.25-8) | 4 stagioni |
| <img src="../../trees/items/cotoneaster-lacteus/thumb.webp" width="48" alt=""> | Milkflower cotoneaster<br>`cotoneaster-lacteus` | <i>Cotoneaster lacteus</i> | tondeggiante | sempreverde | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/cynara-scolymus/thumb.webp" width="48" alt=""> | Globe artichoke<br>`cynara-scolymus` | <i>Cynara scolymus</i> | tondeggiante | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/date-palm/thumb.webp" width="48" alt=""> | Palma da dattero<br>`date-palm` | <i>Phoenix dactylifera</i> | palma | sempreverde | 12 m (4-25) | 4 stagioni |
| <img src="../../trees/items/diospyros-kaki/thumb.webp" width="48" alt=""> | Persimmon<br>`diospyros-kaki` | <i>Diospyros kaki 'Nikita's Gift'</i> | tondeggiante | caducifoglio | 5 m (2.25-8) | 4 stagioni |
| <img src="../../trees/items/dryopteris-filix-mas/thumb.webp" width="48" alt=""> | Male fern<br>`dryopteris-filix-mas` | <i>Dryopteris filix-mas</i> | colonnare | caducifoglio | 1 m (0.45-1.6) | 4 stagioni |
| <img src="../../trees/items/elaeagnus-ebbingei/thumb.webp" width="48" alt=""> | Ebbing's silverberry<br>`elaeagnus-ebbingei` | <i>Elaeagnus x ebbingei</i> | tondeggiante | sempreverde | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/elder/thumb.webp" width="48" alt=""> | Sambuco nero<br>`elder` | <i>Sambucus nigra</i> | tondeggiante | caducifoglio | 4 m (2-7) | 4 stagioni |
| <img src="../../trees/items/erigeron-karvinskianus/thumb.webp" width="48" alt=""> | Mexican fleabane<br>`erigeron-karvinskianus` | <i>Erigeron karvinskianus</i> | tondeggiante | caducifoglio | 0.2 m (0.1-0.32) | 4 stagioni |
| <img src="../../trees/items/erysimum-bowles-mauve/thumb.webp" width="48" alt=""> | Perennial wallflower 'Bowles Mauve'<br>`erysimum-bowles-mauve` | <i>Erysimum 'Bowles Mauve'</i> | tondeggiante | sempreverde | 0.9 m (0.41-1.44) | 4 stagioni |
| <img src="../../trees/items/eucalyptus/thumb.webp" width="48" alt=""> | Eucalipto<br>`eucalyptus` | <i>Eucalyptus globulus</i> | tondeggiante | sempreverde | 14 m (6-30) | estate |
| <img src="../../trees/items/foeniculum-vulgare/thumb.webp" width="48" alt=""> | Fennel<br>`foeniculum-vulgare` | <i>Foeniculum vulgare</i> | colonnare | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/fuchsia-regia-reitzii/thumb.webp" width="48" alt=""> | Hardy climbing fuchsia<br>`fuchsia-regia-reitzii` | <i>Fuchsia regia subsp. reitzii</i> | tondeggiante | caducifoglio | 1.25 m (0.56-2) | 4 stagioni |
| <img src="../../trees/items/gaura-lindheimeri-blanche/thumb.webp" width="48" alt=""> | White gaura 'Blanche'<br>`gaura-lindheimeri-blanche` | <i>Gaura lindheimeri 'Blanche'</i> | colonnare | caducifoglio | 1.2 m (0.54-1.92) | 4 stagioni |
| <img src="../../trees/items/gaura-lindheimeri-brise-fraiche/thumb.webp" width="48" alt=""> | White gaura 'Brise Fraîche'<br>`gaura-lindheimeri-brise-fraiche` | <i>Gaura lindheimeri 'Brise Fraîche'</i> | colonnare | caducifoglio | 0.9 m (0.41-1.44) | 4 stagioni |
| <img src="../../trees/items/geranium-macrorrhizum-spessart/thumb.webp" width="48" alt=""> | Bigroot geranium 'Spessart'<br>`geranium-macrorrhizum-spessart` | <i>Geranium macrorrhizum 'Spessart'</i> | tondeggiante | sempreverde | 0.3 m (0.14-0.48) | 4 stagioni |
| <img src="../../trees/items/helichrysum-italicum/thumb.webp" width="48" alt=""> | Curry plant<br>`helichrysum-italicum` | <i>Helichrysum italicum 'Miel & Curry'</i> | tondeggiante | sempreverde | 0.5 m (0.23-0.8) | 4 stagioni |
| <img src="../../trees/items/helleborus-foetidus/thumb.webp" width="48" alt=""> | Stinking hellebore<br>`helleborus-foetidus` | <i>Helleborus foetidus</i> | colonnare | sempreverde | 0.8 m (0.36-1.28) | 4 stagioni |
| <img src="../../trees/items/hemerocallis-citrina/thumb.webp" width="48" alt=""> | Citron daylily<br>`hemerocallis-citrina` | <i>Hemerocallis citrina</i> | tondeggiante | caducifoglio | 0.9 m (0.41-1.44) | 4 stagioni |
| <img src="../../trees/items/hemerocallis-gentle-shepherd/thumb.webp" width="48" alt=""> | Daylily 'Gentle Shepherd'<br>`hemerocallis-gentle-shepherd` | <i>Hemerocallis 'Gentle Shepherd'</i> | colonnare | caducifoglio | 0.8 m (0.36-1.28) | 4 stagioni |
| <img src="../../trees/items/hemerocallis-white-temptation/thumb.webp" width="48" alt=""> | Daylily 'White Temptation'<br>`hemerocallis-white-temptation` | <i>Hemerocallis 'White Temptation'</i> | colonnare | caducifoglio | 0.8 m (0.36-1.28) | 4 stagioni |
| <img src="../../trees/items/hyssopus-officinalis/thumb.webp" width="48" alt=""> | Hyssop<br>`hyssopus-officinalis` | <i>Hyssopus officinalis</i> | tondeggiante | caducifoglio | 0.6 m (0.27-0.96) | 4 stagioni |
| <img src="../../trees/items/japanese-cherry/thumb.webp" width="48" alt=""> | Ciliegio giapponese<br>`japanese-cherry` | <i>Prunus serrulata</i> | tondeggiante | caducifoglio | 6 m (3-10) | 4 stagioni |
| <img src="../../trees/items/judas-tree/thumb.webp" width="48" alt=""> | Albero di Giuda<br>`judas-tree` | <i>Cercis siliquastrum</i> | tondeggiante | caducifoglio | 6 m (3-10) | 4 stagioni |
| <img src="../../trees/items/knautia-macedonica-mars-midget/thumb.webp" width="48" alt=""> | Macedonian scabious<br>`knautia-macedonica-mars-midget` | <i>Knautia macedonica 'Mars Midget'</i> | colonnare | sempreverde | 0.7 m (0.32-1.12) | 4 stagioni |
| <img src="../../trees/items/levisticum-officinale/thumb.webp" width="48" alt=""> | Lovage<br>`levisticum-officinale` | <i>Levisticum officinale</i> | colonnare | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/leycesteria-formosa/thumb.webp" width="48" alt=""> | Pheasant berry<br>`leycesteria-formosa` | <i>Leycesteria formosa</i> | tondeggiante | caducifoglio | 2 m (0.9-3.2) | 4 stagioni |
| <img src="../../trees/items/ligustrum-obtusifolium-ilvomassi/thumb.webp" width="48" alt=""> | Border privet 'Ilvomassi'<br>`ligustrum-obtusifolium-ilvomassi` | <i>Ligustrum obtusifolium 'Ilvomassi'</i> | tondeggiante | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/ligustrum-vulgare/thumb.webp" width="48" alt=""> | Wild privet<br>`ligustrum-vulgare` | <i>Ligustrum vulgare</i> | tondeggiante | caducifoglio | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/lonicera-fragrantissima/thumb.webp" width="48" alt=""> | Winter honeysuckle<br>`lonicera-fragrantissima` | <i>Lonicera fragrantissima</i> | tondeggiante | caducifoglio | 2.5 m (1.12-4) | 4 stagioni |
| <img src="../../trees/items/lonicera-kamtschatica/thumb.webp" width="48" alt=""> | Honeyberry<br>`lonicera-kamtschatica` | <i>Lonicera kamtschatica</i> | tondeggiante | caducifoglio | 1.3 m (0.59-2.08) | 4 stagioni |
| <img src="../../trees/items/lotus/thumb.webp" width="48" alt=""> | Loto<br>`lotus` | <i>Nelumbo nucifera</i> | emergente | caducifoglio | 1.1 m (0.5-2) | 4 stagioni |
| <img src="../../trees/items/melissa-officinalis/thumb.webp" width="48" alt=""> | Lemon balm<br>`melissa-officinalis` | <i>Melissa officinalis</i> | tondeggiante | caducifoglio | 0.8 m (0.36-1.28) | 4 stagioni |
| <img src="../../trees/items/miscanthus-sinensis-zebrinus/thumb.webp" width="48" alt=""> | Zebra grass<br>`miscanthus-sinensis-zebrinus` | <i>Miscanthus sinensis 'Zebrinus'</i> | colonnare | caducifoglio | 1.6 m (0.72-2.56) | 4 stagioni |
| <img src="../../trees/items/monarda-beauty-of-cobham/thumb.webp" width="48" alt=""> | Bergamot 'Beauty of Cobham'<br>`monarda-beauty-of-cobham` | <i>Monarda fistulosa 'Beauty of Cobham'</i> | colonnare | caducifoglio | 0.9 m (0.41-1.44) | 4 stagioni |
| <img src="../../trees/items/monarda-gardenview-scarlet/thumb.webp" width="48" alt=""> | Bergamot 'Gardenview Scarlet'<br>`monarda-gardenview-scarlet` | <i>Monarda fistulosa 'Gardenview Scarlet'</i> | tondeggiante | caducifoglio | 0.8 m (0.36-1.28) | 4 stagioni |
| <img src="../../trees/items/musa-basjoo/thumb.webp" width="48" alt=""> | Japanese banana<br>`musa-basjoo` | <i>Musa basjoo 'Dajiao'</i> | palma | sempreverde | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/myrtus-communis/thumb.webp" width="48" alt=""> | Common myrtle<br>`myrtus-communis` | <i>Myrtus communis</i> | tondeggiante | sempreverde | 2 m (0.9-3.2) | 4 stagioni |
| <img src="../../trees/items/myrtus-communis-variegata/thumb.webp" width="48" alt=""> | Variegated myrtle<br>`myrtus-communis-variegata` | <i>Myrtus communis 'Variegata'</i> | tondeggiante | sempreverde | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/nepeta-subsessilis/thumb.webp" width="48" alt=""> | Japanese catmint<br>`nepeta-subsessilis` | <i>Nepeta subsessilis</i> | colonnare | caducifoglio | 1.2 m (0.54-1.92) | 4 stagioni |
| <img src="../../trees/items/norway-spruce/thumb.webp" width="48" alt=""> | Abete rosso<br>`norway-spruce` | <i>Picea abies</i> | conico | sempreverde | 14 m (4-35) | 4 stagioni |
| <img src="../../trees/items/oak/thumb.webp" width="48" alt=""> | Quercia<br>`oak` | <i>Quercus robur</i> | tondeggiante | caducifoglio | 9 m (4-25) | 4 stagioni |
| <img src="../../trees/items/oleander/thumb.webp" width="48" alt=""> | Oleandro<br>`oleander` | <i>Nerium oleander</i> | tondeggiante | sempreverde | 3 m (1-6) | 4 stagioni |
| <img src="../../trees/items/olive/thumb.webp" width="48" alt=""> | Olivo<br>`olive` | <i>Olea europaea</i> | tondeggiante | sempreverde | 5 m (2-12) | 4 stagioni |
| <img src="../../trees/items/origanum-vulgare/thumb.webp" width="48" alt=""> | Oregano<br>`origanum-vulgare` | <i>Origanum vulgare</i> | tondeggiante | caducifoglio | 0.4 m (0.18-0.64) | 4 stagioni |
| <img src="../../trees/items/osmanthus-burkwoodii/thumb.webp" width="48" alt=""> | Burkwood osmanthus<br>`osmanthus-burkwoodii` | <i>Osmanthus x burkwoodii</i> | tondeggiante | sempreverde | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/panicum-virgatum-cloud-nine/thumb.webp" width="48" alt=""> | Switch grass 'Cloud Nine'<br>`panicum-virgatum-cloud-nine` | <i>Panicum virgatum 'Cloud Nine'</i> | colonnare | caducifoglio | 2 m (0.9-3.2) | 4 stagioni |
| <img src="../../trees/items/panicum-virgatum-dallas-blues/thumb.webp" width="48" alt=""> | Switch grass 'Dallas Blues'<br>`panicum-virgatum-dallas-blues` | <i>Panicum virgatum 'Dallas Blues'</i> | colonnare | caducifoglio | 1.7 m (0.77-2.72) | 4 stagioni |
| <img src="../../trees/items/pear-tree/thumb.webp" width="48" alt=""> | Pero<br>`pear-tree` | <i>Pyrus communis</i> | tondeggiante | caducifoglio | 6 m (3-12) | 4 stagioni |
| <img src="../../trees/items/philadelphus-coronarius/thumb.webp" width="48" alt=""> | Sweet mock orange<br>`philadelphus-coronarius` | <i>Philadelphus coronarius</i> | tondeggiante | caducifoglio | 2.5 m (1.12-4) | 4 stagioni |
| <img src="../../trees/items/philadelphus-pearls-of-perfume/thumb.webp" width="48" alt=""> | Mock orange 'Pearls of Perfume'<br>`philadelphus-pearls-of-perfume` | <i>Philadelphus 'Pearls of Perfume'</i> | colonnare | caducifoglio | 1.2 m (0.54-1.92) | 4 stagioni |
| <img src="../../trees/items/phlomis-russeliana/thumb.webp" width="48" alt=""> | Turkish sage<br>`phlomis-russeliana` | <i>Phlomis russeliana</i> | tondeggiante | caducifoglio | 0.9 m (0.41-1.44) | 4 stagioni |
| <img src="../../trees/items/pine/thumb.webp" width="48" alt=""> | Pino silvestre<br>`pine` | <i>Pinus sylvestris</i> | tondeggiante | sempreverde | 10 m (3-25) | 4 stagioni |
| <img src="../../trees/items/pistacia-lentiscus/thumb.webp" width="48" alt=""> | Mastic tree<br>`pistacia-lentiscus` | <i>Pistacia lentiscus</i> | tondeggiante | sempreverde | 2 m (0.9-3.2) | 4 stagioni |
| <img src="../../trees/items/pittosporum-heterophyllum/thumb.webp" width="48" alt=""> | Chinese pittosporum<br>`pittosporum-heterophyllum` | <i>Pittosporum heterophyllum</i> | tondeggiante | sempreverde | 2.5 m (1.12-4) | 4 stagioni |
| <img src="../../trees/items/prunus-cerasifera-pissardii/thumb.webp" width="48" alt=""> | Purple-leaf plum<br>`prunus-cerasifera-pissardii` | <i>Prunus cerasifera 'Pissardii'</i> | tondeggiante | caducifoglio | 7 m (3.15-11.2) | 4 stagioni |
| <img src="../../trees/items/prunus-domestica-mirabelle/thumb.webp" width="48" alt=""> | Mirabelle plum<br>`prunus-domestica-mirabelle` | <i>Prunus domestica 'Mirabelle de Nancy'</i> | tondeggiante | caducifoglio | 6 m (2.7-9.6) | 4 stagioni |
| <img src="../../trees/items/prunus-laurocerasus-otto-luyken/thumb.webp" width="48" alt=""> | Cherry laurel 'Otto Luyken'<br>`prunus-laurocerasus-otto-luyken` | <i>Prunus laurocerasus 'Otto Luyken'</i> | tondeggiante | sempreverde | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/rheum-rhabarbarum-victoria/thumb.webp" width="48" alt=""> | Rhubarb 'Victoria'<br>`rheum-rhabarbarum-victoria` | <i>Rheum rhabarbarum 'Victoria'</i> | tondeggiante | caducifoglio | 0.6 m (0.27-0.96) | 4 stagioni |
| <img src="../../trees/items/ribes-nigrum/thumb.webp" width="48" alt=""> | Blackcurrant<br>`ribes-nigrum` | <i>Ribes nigrum</i> | tondeggiante | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/ribes-rubrum/thumb.webp" width="48" alt=""> | Redcurrant<br>`ribes-rubrum` | <i>Ribes rubrum</i> | tondeggiante | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/ribes-uva-crispa/thumb.webp" width="48" alt=""> | Gooseberry<br>`ribes-uva-crispa` | <i>Ribes uva-crispa</i> | tondeggiante | caducifoglio | 1 m (0.45-1.6) | 4 stagioni |
| <img src="../../trees/items/rosa-canina/thumb.webp" width="48" alt=""> | Dog rose<br>`rosa-canina` | <i>Rosa canina</i> | tondeggiante | caducifoglio | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/rosa-damascena-trigintipetala/thumb.webp" width="48" alt=""> | Damask rose<br>`rosa-damascena-trigintipetala` | <i>Rosa x damascena 'Trigintipetala'</i> | tondeggiante | caducifoglio | 1.8 m (0.81-2.88) | 4 stagioni |
| <img src="../../trees/items/rosa-rugosa-roseraie-de-lhay/thumb.webp" width="48" alt=""> | Rugosa rose 'Roseraie de l'Hay'<br>`rosa-rugosa-roseraie-de-lhay` | <i>Rosa rugosa 'Roseraie de l'Hay'</i> | tondeggiante | caducifoglio | 2 m (0.9-3.2) | 4 stagioni |
| <img src="../../trees/items/rosmarinus-prostratus/thumb.webp" width="48" alt=""> | Creeping rosemary<br>`rosmarinus-prostratus` | <i>Rosmarinus officinalis 'Prostratus'</i> | tondeggiante | sempreverde | 0.6 m (0.27-0.96) | 4 stagioni |
| <img src="../../trees/items/rumex-acetosa/thumb.webp" width="48" alt=""> | Common sorrel<br>`rumex-acetosa` | <i>Rumex acetosa</i> | tondeggiante | caducifoglio | 0.3 m (0.14-0.48) | 4 stagioni |
| <img src="../../trees/items/rumex-sanguineus/thumb.webp" width="48" alt=""> | Bloody dock<br>`rumex-sanguineus` | <i>Rumex sanguineus</i> | tondeggiante | caducifoglio | 0.4 m (0.18-0.64) | 4 stagioni |
| <img src="../../trees/items/salvia-amethyst-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Amethyst Lips'<br>`salvia-amethyst-lips` | <i>Salvia microphylla 'Amethyst Lips'</i> | tondeggiante | caducifoglio | 0.9 m (0.41-1.44) | 4 stagioni |
| <img src="../../trees/items/salvia-bordeaux/thumb.webp" width="48" alt=""> | Shrubby sage 'Bordeaux'<br>`salvia-bordeaux` | <i>Salvia microphylla 'Bordeaux'</i> | colonnare | caducifoglio | 1 m (0.45-1.6) | 4 stagioni |
| <img src="../../trees/items/salvia-hot-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Hot Lips'<br>`salvia-hot-lips` | <i>Salvia microphylla 'Hot Lips'</i> | tondeggiante | caducifoglio | 0.9 m (0.41-1.44) | 4 stagioni |
| <img src="../../trees/items/salvia-la-siesta/thumb.webp" width="48" alt=""> | Shrubby sage 'La Siesta'<br>`salvia-la-siesta` | <i>Salvia microphylla 'La Siesta'</i> | tondeggiante | caducifoglio | 0.7 m (0.32-1.12) | 4 stagioni |
| <img src="../../trees/items/salvia-officinalis-purpurascens/thumb.webp" width="48" alt=""> | Purple sage<br>`salvia-officinalis-purpurascens` | <i>Salvia officinalis 'Purpurascens'</i> | tondeggiante | sempreverde | 0.5 m (0.23-0.8) | 4 stagioni |
| <img src="../../trees/items/salvia-sclarea/thumb.webp" width="48" alt=""> | Clary sage<br>`salvia-sclarea` | <i>Salvia sclarea</i> | colonnare | caducifoglio | 1 m (0.45-1.6) | 4 stagioni |
| <img src="../../trees/items/salvia-spathacea/thumb.webp" width="48" alt=""> | Hummingbird sage<br>`salvia-spathacea` | <i>Salvia spathacea</i> | tondeggiante | caducifoglio | 0.7 m (0.32-1.12) | 4 stagioni |
| <img src="../../trees/items/sambucus-nigra-black-lace/thumb.webp" width="48" alt=""> | Black elder 'Black Lace'<br>`sambucus-nigra-black-lace` | <i>Sambucus nigra 'Black Lace'</i> | tondeggiante | caducifoglio | 2.5 m (1.12-4) | 4 stagioni |
| <img src="../../trees/items/silver-fir/thumb.webp" width="48" alt=""> | Abete bianco<br>`silver-fir` | <i>Abies alba</i> | conico | sempreverde | 16 m (4-40) | 4 stagioni |
| <img src="../../trees/items/stipa-gigantea/thumb.webp" width="48" alt=""> | Giant feather grass<br>`stipa-gigantea` | <i>Stipa gigantea</i> | colonnare | sempreverde | 2 m (0.9-3.2) | 4 stagioni |
| <img src="../../trees/items/stone-pine/thumb.webp" width="48" alt=""> | Pino domestico<br>`stone-pine` | <i>Pinus pinea</i> | tondeggiante | sempreverde | 12 m (4-25) | 4 stagioni |
| <img src="../../trees/items/syringa-microphylla-superba/thumb.webp" width="48" alt=""> | Littleleaf lilac<br>`syringa-microphylla-superba` | <i>Syringa microphylla 'Superba'</i> | tondeggiante | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/syringa-vulgaris/thumb.webp" width="48" alt=""> | Common lilac<br>`syringa-vulgaris` | <i>Syringa vulgaris</i> | tondeggiante | caducifoglio | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/verbascum-olympicum/thumb.webp" width="48" alt=""> | Olympian mullein<br>`verbascum-olympicum` | <i>Verbascum olympicum</i> | colonnare | sempreverde | 1.8 m (0.81-2.88) | 4 stagioni |
| <img src="../../trees/items/verbascum-phlomoides-spica/thumb.webp" width="48" alt=""> | Orange mullein 'Spica'<br>`verbascum-phlomoides-spica` | <i>Verbascum phlomoides 'Spica'</i> | colonnare | caducifoglio | 1.5 m (0.68-2.4) | 4 stagioni |
| <img src="../../trees/items/viburnum-rhytidophyllum/thumb.webp" width="48" alt=""> | Leatherleaf viburnum<br>`viburnum-rhytidophyllum` | <i>Viburnum rhytidophyllum</i> | tondeggiante | sempreverde | 3.5 m (1.57-5.6) | 4 stagioni |
| <img src="../../trees/items/viburnum-tinus/thumb.webp" width="48" alt=""> | Laurustinus<br>`viburnum-tinus` | <i>Viburnum tinus</i> | tondeggiante | sempreverde | 2.5 m (1.12-4) | 4 stagioni |
| <img src="../../trees/items/vinca-major/thumb.webp" width="48" alt=""> | Greater periwinkle<br>`vinca-major` | <i>Vinca major</i> | tondeggiante | sempreverde | 0.3 m (0.14-0.48) | 4 stagioni |
| <img src="../../trees/items/vinca-minor/thumb.webp" width="48" alt=""> | Lesser periwinkle<br>`vinca-minor` | <i>Vinca minor</i> | tondeggiante | sempreverde | 0.25 m (0.11-0.4) | 4 stagioni |
| <img src="../../trees/items/vitex-agnus-castus/thumb.webp" width="48" alt=""> | Chaste tree<br>`vitex-agnus-castus` | <i>Vitex agnus-castus</i> | tondeggiante | caducifoglio | 3 m (1.35-4.8) | 4 stagioni |
| <img src="../../trees/items/vitis-vinifera/thumb.webp" width="48" alt=""> | Grapevine<br>`vitis-vinifera` | <i>Vitis vinifera</i> | colonnare | caducifoglio | 5 m (2.25-8) | 4 stagioni |
| <img src="../../trees/items/water-lily/thumb.webp" width="48" alt=""> | Ninfea<br>`water-lily` | <i>Nymphaea</i> | galleggiante | caducifoglio | 0.15 m (0.08-0.3) | 4 stagioni |
| <img src="../../trees/items/weeping-willow/thumb.webp" width="48" alt=""> | Salice piangente<br>`weeping-willow` | <i>Salix babylonica</i> | piangente | caducifoglio | 10 m (5-18) | 4 stagioni |
| <img src="../../trees/items/yew/thumb.webp" width="48" alt=""> | Tasso<br>`yew` | <i>Taxus baccata</i> | colonnare | sempreverde | 6 m (1.5-15) | 4 stagioni |

</details>

<details>
<summary><b>Oggetti</b> (114)</summary>

|  | Id | Oggetto | Categoria | Larghezza x profondità x altezza | Parti |
|---|---|---|---|---|---|
| <img src="../../objects/items/wardrobe/thumb.webp" width="48" alt=""> | `wardrobe` | Armadio | contenitore | 1.2 x 0.6 x 2.1 m | 5 |
| <img src="../../objects/items/kitchen-base-cabinet/thumb.webp" width="48" alt=""> | `kitchen-base-cabinet` | Base da cucina | contenitore | 0.6 x 0.62 x 0.9 m | 9 |
| <img src="../../objects/items/chest-of-drawers/thumb.webp" width="48" alt=""> | `chest-of-drawers` | Cassettiera | contenitore | 0.9 x 0.48 x 0.85 m | 11 |
| <img src="../../objects/items/kitchen-tall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-tall-cabinet` | Colonna da cucina | contenitore | 0.6 x 0.61 x 2.15 m | 6 |
| <img src="../../objects/items/bedside-table/thumb.webp" width="48" alt=""> | `bedside-table` | Comodino | contenitore | 0.45 x 0.43 x 0.54 m | 9 |
| <img src="../../objects/items/sideboard/thumb.webp" width="48" alt=""> | `sideboard` | Credenza | contenitore | 1.6 x 0.48 x 0.8 m | 13 |
| <img src="../../objects/items/kitchen-island/thumb.webp" width="48" alt=""> | `kitchen-island` | Isola da cucina | contenitore | 2 x 1 x 0.94 m | 9 |
| <img src="../../objects/items/bookcase/thumb.webp" width="48" alt=""> | `bookcase` | Libreria | contenitore | 0.8 x 0.32 x 2 m | 18 |
| <img src="../../objects/items/wall-shelf/thumb.webp" width="48" alt=""> | `wall-shelf` | Mensola | contenitore | 1 x 0.25 x 1.8 m | 6 |
| <img src="../../objects/items/kitchen-sink-unit/thumb.webp" width="48" alt=""> | `kitchen-sink-unit` | Mobile lavello | contenitore | 1.2 x 0.62 x 1.16 m | 11 |
| <img src="../../objects/items/tv-stand/thumb.webp" width="48" alt=""> | `tv-stand` | Mobile TV | contenitore | 1.6 x 0.41 x 0.46 m | 4 |
| <img src="../../objects/items/kitchen-wall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-wall-cabinet` | Pensile da cucina | contenitore | 0.6 x 0.38 x 2.15 m | 5 |
| <img src="../../objects/items/christmas-tree/thumb.webp" width="48" alt=""> | `christmas-tree` | Albero di Natale | decorazione | 1.54 x 1.5 x 2.32 m | 35 |
| <img src="../../objects/items/easter-basket/thumb.webp" width="48" alt=""> | `easter-basket` | Cestino di uova di Pasqua | decorazione | 0.52 x 0.5 x 0.52 m | 20 |
| <img src="../../objects/items/table-lamp/thumb.webp" width="48" alt=""> | `table-lamp` | Lampada da tavolo | decorazione | 0.28 x 0.28 x 0.5 m | 4 |
| <img src="../../objects/items/floor-lamp/thumb.webp" width="48" alt=""> | `floor-lamp` | Lampada da terra | decorazione | 0.4 x 0.4 x 1.68 m | 3 |
| <img src="../../objects/items/piano/thumb.webp" width="48" alt=""> | `piano` | Pianoforte verticale | decorazione | 1.5 x 0.6 x 1.25 m | 5 |
| <img src="../../objects/items/plant-pot/thumb.webp" width="48" alt=""> | `plant-pot` | Pianta in vaso | decorazione | 0.62 x 0.62 x 1.18 m | 3 |
| <img src="../../objects/items/snowman/thumb.webp" width="48" alt=""> | `snowman` | Pupazzo di neve | decorazione | 1.45 x 0.86 x 1.77 m | 15 |
| <img src="../../objects/items/christmas-presents/thumb.webp" width="48" alt=""> | `christmas-presents` | Regali di Natale | decorazione | 0.93 x 0.72 x 0.49 m | 12 |
| <img src="../../objects/items/light-reindeer/thumb.webp" width="48" alt=""> | `light-reindeer` | Renna luminosa | decorazione | 0.71 x 1.32 x 1.83 m | 15 |
| <img src="../../objects/items/mirror/thumb.webp" width="48" alt=""> | `mirror` | Specchio da terra | decorazione | 0.6 x 0.67 x 1.69 m | 3 |
| <img src="../../objects/items/rug/thumb.webp" width="48" alt=""> | `rug` | Tappeto | decorazione | 2 x 1.4 x 0.01 m | 2 |
| <img src="../../objects/items/jack-o-lantern/thumb.webp" width="48" alt=""> | `jack-o-lantern` | Zucca di Halloween | decorazione | 0.5 x 0.51 x 0.5 m | 13 |
| <img src="../../objects/items/tumble-dryer/thumb.webp" width="48" alt=""> | `tumble-dryer` | Asciugatrice | elettrodomestico | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/wine-cooler/thumb.webp" width="48" alt=""> | `wine-cooler` | Cantinetta frigo | elettrodomestico | 0.6 x 0.6 x 0.85 m | 8 |
| <img src="../../objects/items/extractor-hood/thumb.webp" width="48" alt=""> | `extractor-hood` | Cappa | elettrodomestico | 0.6 x 0.5 x 2.43 m | 3 |
| <img src="../../objects/items/pc-tower/thumb.webp" width="48" alt=""> | `pc-tower` | Case PC | elettrodomestico | 0.2 x 0.44 x 0.45 m | 3 |
| <img src="../../objects/items/computer/thumb.webp" width="48" alt=""> | `computer` | Computer fisso | elettrodomestico | 0.91 x 0.44 x 0.49 m | 9 |
| <img src="../../objects/items/laptop/thumb.webp" width="48" alt=""> | `laptop` | Computer portatile | elettrodomestico | 0.34 x 0.29 x 0.23 m | 4 |
| <img src="../../objects/items/chest-freezer-large/thumb.webp" width="48" alt=""> | `chest-freezer-large` | Congelatore a pozzetto (grande) | elettrodomestico | 1.4 x 0.71 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-medium/thumb.webp" width="48" alt=""> | `chest-freezer-medium` | Congelatore a pozzetto (medio) | elettrodomestico | 0.95 x 0.61 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-small/thumb.webp" width="48" alt=""> | `chest-freezer-small` | Congelatore a pozzetto (piccolo) | elettrodomestico | 0.55 x 0.58 x 0.85 m | 5 |
| <img src="../../objects/items/upright-freezer/thumb.webp" width="48" alt=""> | `upright-freezer` | Congelatore verticale | elettrodomestico | 0.6 x 0.67 x 1.85 m | 9 |
| <img src="../../objects/items/cooker/thumb.webp" width="48" alt=""> | `cooker` | Cucina a gas | elettrodomestico | 0.6 x 0.64 x 0.95 m | 15 |
| <img src="../../objects/items/oven/thumb.webp" width="48" alt=""> | `oven` | Forno | elettrodomestico | 0.6 x 0.6 x 0.6 m | 4 |
| <img src="../../objects/items/fridge/thumb.webp" width="48" alt=""> | `fridge` | Frigorifero | elettrodomestico | 0.6 x 0.67 x 1.85 m | 10 |
| <img src="../../objects/items/american-fridge/thumb.webp" width="48" alt=""> | `american-fridge` | Frigorifero americano | elettrodomestico | 0.91 x 0.75 x 1.78 m | 10 |
| <img src="../../objects/items/dishwasher/thumb.webp" width="48" alt=""> | `dishwasher` | Lavastoviglie | elettrodomestico | 0.6 x 0.64 x 0.85 m | 3 |
| <img src="../../objects/items/washing-machine/thumb.webp" width="48" alt=""> | `washing-machine` | Lavatrice | elettrodomestico | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/microwave/thumb.webp" width="48" alt=""> | `microwave` | Microonde | elettrodomestico | 0.48 x 0.37 x 0.28 m | 3 |
| <img src="../../objects/items/monitor/thumb.webp" width="48" alt=""> | `monitor` | Monitor | elettrodomestico | 0.62 x 0.18 x 0.49 m | 4 |
| <img src="../../objects/items/mouse/thumb.webp" width="48" alt=""> | `mouse` | Mouse | elettrodomestico | 0.06 x 0.1 x 0.04 m | 2 |
| <img src="../../objects/items/nintendo-switch/thumb.webp" width="48" alt=""> | `nintendo-switch` | Nintendo Switch | elettrodomestico | 0.21 x 0.06 x 0.16 m | 6 |
| <img src="../../objects/items/nintendo-switch-2/thumb.webp" width="48" alt=""> | `nintendo-switch-2` | Nintendo Switch 2 | elettrodomestico | 0.25 x 0.07 x 0.17 m | 8 |
| <img src="../../objects/items/nintendo-wii/thumb.webp" width="48" alt=""> | `nintendo-wii` | Nintendo Wii | elettrodomestico | 0.09 x 0.21 x 0.18 m | 3 |
| <img src="../../objects/items/nintendo-wii-u/thumb.webp" width="48" alt=""> | `nintendo-wii-u` | Nintendo Wii U | elettrodomestico | 0.27 x 0.17 x 0.05 m | 3 |
| <img src="../../objects/items/cooktop/thumb.webp" width="48" alt=""> | `cooktop` | Piano cottura | elettrodomestico | 0.6 x 0.52 x 0.01 m | 5 |
| <img src="../../objects/items/playstation-4/thumb.webp" width="48" alt=""> | `playstation-4` | PlayStation 4 | elettrodomestico | 0.28 x 0.3 x 0.06 m | 3 |
| <img src="../../objects/items/playstation-5/thumb.webp" width="48" alt=""> | `playstation-5` | PlayStation 5 | elettrodomestico | 0.16 x 0.26 x 0.41 m | 5 |
| <img src="../../objects/items/keyboard/thumb.webp" width="48" alt=""> | `keyboard` | Tastiera | elettrodomestico | 0.44 x 0.14 x 0.03 m | 2 |
| <img src="../../objects/items/television/thumb.webp" width="48" alt=""> | `television` | Televisore | elettrodomestico | 1.24 x 0.22 x 0.82 m | 4 |
| <img src="../../objects/items/wall-tv/thumb.webp" width="48" alt=""> | `wall-tv` | TV a parete | elettrodomestico | 1.44 x 0.09 x 1.72 m | 3 |
| <img src="../../objects/items/xbox-series-s/thumb.webp" width="48" alt=""> | `xbox-series-s` | Xbox Series S | elettrodomestico | 0.07 x 0.15 x 0.28 m | 3 |
| <img src="../../objects/items/xbox-series-x/thumb.webp" width="48" alt=""> | `xbox-series-x` | Xbox Series X | elettrodomestico | 0.15 x 0.15 x 0.31 m | 4 |
| <img src="../../objects/items/barbecue/thumb.webp" width="48" alt=""> | `barbecue` | Barbecue a carbone | giardino | 0.91 x 0.5 x 1.17 m | 9 |
| <img src="../../objects/items/planter/thumb.webp" width="48" alt=""> | `planter` | Fioriera | giardino | 1 x 0.4 x 0.68 m | 6 |
| <img src="../../objects/items/sun-lounger/thumb.webp" width="48" alt=""> | `sun-lounger` | Lettino | giardino | 0.66 x 1.86 x 0.72 m | 6 |
| <img src="../../objects/items/parasol/thumb.webp" width="48" alt=""> | `parasol` | Ombrellone | giardino | 2.6 x 2.6 x 2.45 m | 3 |
| <img src="../../objects/items/garden-chair/thumb.webp" width="48" alt=""> | `garden-chair` | Sedia da giardino | giardino | 0.5 x 0.5 x 0.89 m | 8 |
| <img src="../../objects/items/garden-table/thumb.webp" width="48" alt=""> | `garden-table` | Tavolo da giardino | giardino | 1.5 x 0.9 x 0.74 m | 5 |
| <img src="../../objects/items/double-bed/thumb.webp" width="48" alt=""> | `double-bed` | Letto matrimoniale | letto | 1.66 x 2.1 x 0.9 m | 6 |
| <img src="../../objects/items/single-bed/thumb.webp" width="48" alt=""> | `single-bed` | Letto singolo | letto | 0.96 x 2.1 x 0.9 m | 5 |
| <img src="../../objects/items/shower/thumb.webp" width="48" alt=""> | `shower` | Doccia | sanitario | 0.9 x 0.9 x 2.2 m | 6 |
| <img src="../../objects/items/washbasin/thumb.webp" width="48" alt=""> | `washbasin` | Lavabo a colonna | sanitario | 0.56 x 0.44 x 1.04 m | 5 |
| <img src="../../objects/items/vanity-unit/thumb.webp" width="48" alt=""> | `vanity-unit` | Mobile bagno | sanitario | 0.8 x 0.5 x 2.1 m | 10 |
| <img src="../../objects/items/bathtub/thumb.webp" width="48" alt=""> | `bathtub` | Vasca da bagno | sanitario | 0.75 x 1.7 x 0.75 m | 4 |
| <img src="../../objects/items/toilet/thumb.webp" width="48" alt=""> | `toilet` | WC a pavimento | sanitario | 0.36 x 0.58 x 0.82 m | 4 |
| <img src="../../objects/items/sofa-2-seats/thumb.webp" width="48" alt=""> | `sofa-2-seats` | Divano 2 posti | seduta | 1.5 x 0.9 x 0.58 m | 7 |
| <img src="../../objects/items/sofa-3-seats/thumb.webp" width="48" alt=""> | `sofa-3-seats` | Divano 3 posti | seduta | 2.1 x 0.9 x 0.58 m | 8 |
| <img src="../../objects/items/bench/thumb.webp" width="48" alt=""> | `bench` | Panca | seduta | 1.4 x 0.36 x 0.47 m | 5 |
| <img src="../../objects/items/armchair/thumb.webp" width="48" alt=""> | `armchair` | Poltrona | seduta | 0.84 x 0.84 x 0.6 m | 5 |
| <img src="../../objects/items/chair/thumb.webp" width="48" alt=""> | `chair` | Sedia | seduta | 0.42 x 0.42 x 0.9 m | 7 |
| <img src="../../objects/items/office-chair/thumb.webp" width="48" alt=""> | `office-chair` | Sedia da ufficio | seduta | 0.64 x 0.64 x 1.1 m | 13 |
| <img src="../../objects/items/gaming-chair/thumb.webp" width="48" alt=""> | `gaming-chair` | Sedia gaming | seduta | 0.68 x 0.71 x 1.34 m | 18 |
| <img src="../../objects/items/stool/thumb.webp" width="48" alt=""> | `stool` | Sgabello basso | seduta | 0.34 x 0.34 x 0.46 m | 5 |
| <img src="../../objects/items/bar-stool/thumb.webp" width="48" alt=""> | `bar-stool` | Sgabello da bar | seduta | 0.42 x 0.42 x 0.76 m | 4 |
| <img src="../../objects/items/desk/thumb.webp" width="48" alt=""> | `desk` | Scrivania | tavolo | 1.4 x 0.74 x 0.75 m | 10 |
| <img src="../../objects/items/coffee-table/thumb.webp" width="48" alt=""> | `coffee-table` | Tavolino | tavolo | 1.1 x 0.6 x 0.42 m | 6 |
| <img src="../../objects/items/side-table/thumb.webp" width="48" alt=""> | `side-table` | Tavolino laterale | tavolo | 0.45 x 0.45 x 0.55 m | 3 |
| <img src="../../objects/items/dining-table/thumb.webp" width="48" alt=""> | `dining-table` | Tavolo da pranzo | tavolo | 1.6 x 0.9 x 0.76 m | 5 |
| <img src="../../objects/items/round-table/thumb.webp" width="48" alt=""> | `round-table` | Tavolo rotondo | tavolo | 1.1 x 1.1 x 0.77 m | 3 |
| <img src="../../objects/items/blink-outdoor-4/thumb.webp" width="48" alt=""> | `blink-outdoor-4` | Blink Outdoor 4 | telecamera | 0.07 x 0.09 x 0.07 m | 4 |
| <img src="../../objects/items/eufy-video-doorbell-e340/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-e340` | eufy Video Doorbell E340 | telecamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-s330/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-s330` | eufy Video Doorbell S330 | telecamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufycam-3-s330/thumb.webp" width="48" alt=""> | `eufycam-3-s330` | eufyCam 3 (S330) | telecamera | 0.09 x 0.09 x 0.1 m | 4 |
| <img src="../../objects/items/ezviz-c8c/thumb.webp" width="48" alt=""> | `ezviz-c8c` | EZVIZ C8c | telecamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/ezviz-h8c/thumb.webp" width="48" alt=""> | `ezviz-h8c` | EZVIZ H8c | telecamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/nest-cam-battery/thumb.webp" width="48" alt=""> | `nest-cam-battery` | Google Nest Cam (batteria) | telecamera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/nest-cam-indoor-wired/thumb.webp" width="48" alt=""> | `nest-cam-indoor-wired` | Google Nest Cam Indoor (wired, 3rd gen) | telecamera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/reolink-duo-2/thumb.webp" width="48" alt=""> | `reolink-duo-2` | Reolink Duo 2 (WiFi / batteria) | telecamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2-poe` | Reolink Duo 2 PoE | telecamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2v-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2v-poe` | Reolink Duo 2V PoE | telecamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-poe/thumb.webp" width="48" alt=""> | `reolink-duo-poe` | Reolink Duo PoE | telecamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-rlc-510a/thumb.webp" width="48" alt=""> | `reolink-rlc-510a` | Reolink RLC-510A | telecamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-rlc-520a/thumb.webp" width="48" alt=""> | `reolink-rlc-520a` | Reolink RLC-520A | telecamera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/reolink-rlc-810a/thumb.webp" width="48" alt=""> | `reolink-rlc-810a` | Reolink RLC-810A | telecamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-video-doorbell-battery/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-battery` | Reolink Video Doorbell Battery | telecamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/reolink-video-doorbell-poe/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-poe` | Reolink Video Doorbell PoE | telecamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-battery-doorbell-pro/thumb.webp" width="48" alt=""> | `ring-battery-doorbell-pro` | Ring Battery Doorbell Pro | telecamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-outdoor-cam/thumb.webp" width="48" alt=""> | `ring-outdoor-cam` | Ring Outdoor Cam (Stick Up Cam) | telecamera | 0.07 x 0.09 x 0.08 m | 4 |
| <img src="../../objects/items/ring-spotlight-cam-plus/thumb.webp" width="48" alt=""> | `ring-spotlight-cam-plus` | Ring Spotlight Cam Plus | telecamera | 0.11 x 0.09 x 0.11 m | 5 |
| <img src="../../objects/items/tapo-c200/thumb.webp" width="48" alt=""> | `tapo-c200` | Tapo C200 | telecamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/tapo-c500/thumb.webp" width="48" alt=""> | `tapo-c500` | Tapo C500 | telecamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/camera-bullet/thumb.webp" width="48" alt=""> | `camera-bullet` | Telecamera bullet | telecamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/camera-dome/thumb.webp" width="48" alt=""> | `camera-dome` | Telecamera dome | telecamera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/camera-fisheye/thumb.webp" width="48" alt=""> | `camera-fisheye` | Telecamera fisheye a soffitto | telecamera | 0.12 x 0.12 x 0.05 m | 2 |
| <img src="../../objects/items/camera-pan-tilt/thumb.webp" width="48" alt=""> | `camera-pan-tilt` | Telecamera motorizzata da interno | telecamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/camera-turret/thumb.webp" width="48" alt=""> | `camera-turret` | Telecamera turret | telecamera | 0.12 x 0.13 x 0.12 m | 3 |
| <img src="../../objects/items/unifi-g4-bullet/thumb.webp" width="48" alt=""> | `unifi-g4-bullet` | UniFi G4 Bullet | telecamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g4-doorbell-pro/thumb.webp" width="48" alt=""> | `unifi-g4-doorbell-pro` | UniFi G4 Doorbell Pro | telecamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/unifi-g4-pro/thumb.webp" width="48" alt=""> | `unifi-g4-pro` | UniFi G4 Pro | telecamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g5-bullet/thumb.webp" width="48" alt=""> | `unifi-g5-bullet` | UniFi G5 Bullet | telecamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/video-doorbell/thumb.webp" width="48" alt=""> | `video-doorbell` | Videocitofono | telecamera | 0.05 x 0.03 x 0.13 m | 3 |

</details>

<details>
<summary><b>Pesci</b> (3)</summary>

|  | Id | Pesce | Nome scientifico | Lunghezza | Varietà |
|---|---|---|---|---|---|
| <img src="../../pond_fish/items/comet/thumb.webp" width="48" alt=""> | `comet` | Pesce rosso cometa | <i>Carassius auratus 'Comet'</i> | 0.18 m (0.07-0.3) | orange, sarasa, yellow, white, shubunkin |
| <img src="../../pond_fish/items/goldfish/thumb.webp" width="48" alt=""> | `goldfish` | Pesce rosso comune | <i>Carassius auratus</i> | 0.25 m (0.08-0.4) | orange, sarasa, yellow, white, red-cap, black |
| <img src="../../pond_fish/items/koi/thumb.webp" width="48" alt=""> | `koi` | Carpa koi | <i>Cyprinus rubrofuscus</i> | 0.5 m (0.15-0.9) | kohaku, sanke, showa, tancho, benigoi, yamabuki-ogon, platinum-ogon, kigoi, chagoi, asagi, karasugoi |

</details>

<details>
<summary><b>Vialetti</b> (19)</summary>

|  | Vialetto | Tipo | Composizione | Larghezza |
|---|---|---|---|---|
| <img src="../../paths/items/stone-slabs/thumb.webp" width="48" alt=""> | Lastre distanziate<br>`stone-slabs` | modulo | lastra, pietra | 0.6 m (0.4-2.5) |
| <img src="../../paths/items/stepping-stones/thumb.webp" width="48" alt=""> | Passi giapponesi<br>`stepping-stones` | modulo | tondo, mezzaluna | 0.5 m (0.3-1.2) |
| <img src="../../paths/items/log-rounds/thumb.webp" width="48" alt=""> | Rondelle di legno<br>`log-rounds` | modulo | tondo | 0.7 m (0.3-2) |
| <img src="../../paths/items/sleepers/thumb.webp" width="48" alt=""> | Traversine paesaggistiche<br>`sleepers` | modulo | lastra | 1.2 m (0.5-3) |
| <img src="../../paths/items/cobbles/thumb.webp" width="48" alt=""> | Acciottolato antico<br>`cobbles` | superficie | elementi posati | 2.5 m (0.6-10) |
| <img src="../../paths/items/slate/thumb.webp" width="48" alt=""> | Ardesia frantumata<br>`slate` | superficie | continuo | 1.2 m (0.4-6) |
| <img src="../../paths/items/asphalt/thumb.webp" width="48" alt=""> | Asfalto<br>`asphalt` | superficie | continuo | 3 m (0.8-12) |
| <img src="../../paths/items/pavers/thumb.webp" width="48" alt=""> | Autobloccanti<br>`pavers` | superficie | elementi posati | 3 m (0.6-12) |
| <img src="../../paths/items/concrete/thumb.webp" width="48" alt=""> | Cemento<br>`concrete` | superficie | elementi posati | 3 m (0.6-12) |
| <img src="../../paths/items/pebbles/thumb.webp" width="48" alt=""> | Ciottoli di fiume<br>`pebbles` | superficie | continuo | 1.2 m (0.4-6) |
| <img src="../../paths/items/bark/thumb.webp" width="48" alt=""> | Corteccia triturata<br>`bark` | superficie | continuo | 1.2 m (0.4-5) |
| <img src="../../paths/items/gravel/thumb.webp" width="48" alt=""> | Ghiaia<br>`gravel` | superficie | continuo | 3 m (0.5-12) |
| <img src="../../paths/items/slabs/thumb.webp" width="48" alt=""> | Lastre di grande formato<br>`slabs` | superficie | elementi posati | 1.4 m (0.6-8) |
| <img src="../../paths/items/hoggin/thumb.webp" width="48" alt=""> | Misto granulare stabilizzato<br>`hoggin` | superficie | continuo | 2 m (0.6-10) |
| <img src="../../paths/items/brick/thumb.webp" width="48" alt=""> | Pavimentazione in mattoni<br>`brick` | superficie | elementi posati | 1.6 m (0.5-8) |
| <img src="../../paths/items/exotic-decking/thumb.webp" width="48" alt=""> | Pedana in legno esotico<br>`exotic-decking` | superficie | elementi posati | 1.4 m (0.6-6) |
| <img src="../../paths/items/decking/thumb.webp" width="48" alt=""> | Pedana in legno<br>`decking` | superficie | elementi posati | 1.4 m (0.6-6) |
| <img src="../../paths/items/tracks/thumb.webp" width="48" alt=""> | Strada inerbita<br>`tracks` | superficie | corsie per le ruote | 3 m (1.2-10) |
| <img src="../../paths/items/dirt/thumb.webp" width="48" alt=""> | Terra battuta<br>`dirt` | superficie | continuo | 3 m (0.6-12) |

</details>

<details>
<summary><b>Terrazze</b> (12)</summary>

|  | Terrazza | Composizione | Spessore |
|---|---|---|---|
| <img src="../../terraces/items/beige-tiles/thumb.webp" width="48" alt=""> | Piastrelle beige<br>`beige-tiles` | elementi da 0.45 x 0.45 m | 0.03 m |
| <img src="../../terraces/items/block-paving/thumb.webp" width="48" alt=""> | Autobloccanti<br>`block-paving` | elementi da 0.2 x 0.1 m | 0.06 m |
| <img src="../../terraces/items/composite-decking/thumb.webp" width="48" alt=""> | Doghe in composito<br>`composite-decking` | elementi da 2.4 x 0.15 m | 0.1 m |
| <img src="../../terraces/items/concrete-slab/thumb.webp" width="48" alt=""> | Soletta in calcestruzzo<br>`concrete-slab` | elementi da 3 x 3 m | 0.05 m |
| <img src="../../terraces/items/crazy-paving/thumb.webp" width="48" alt=""> | Opus incertum<br>`crazy-paving` | elementi da 0.55 x 0.45 m, irregolari | 0.05 m |
| <img src="../../terraces/items/exotic-decking/thumb.webp" width="48" alt=""> | Doghe in legno esotico<br>`exotic-decking` | elementi da 2.4 x 0.12 m | 0.12 m |
| <img src="../../terraces/items/painted/thumb.webp" width="48" alt=""> | Tinta unita<br>`painted` | continuo | 0.04 m |
| <img src="../../terraces/items/porcelain-tiles/thumb.webp" width="48" alt=""> | Piastrelle in gres porcellanato<br>`porcelain-tiles` | elementi da 0.6 x 0.6 m | 0.03 m |
| <img src="../../terraces/items/slate-tiles/thumb.webp" width="48" alt=""> | Pavimento in ardesia<br>`slate-tiles` | elementi da 0.8 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/terracotta-tiles/thumb.webp" width="48" alt=""> | Piastrelle in cotto<br>`terracotta-tiles` | elementi da 0.2 x 0.2 m | 0.03 m |
| <img src="../../terraces/items/travertine/thumb.webp" width="48" alt=""> | Pavimento in travertino<br>`travertine` | elementi da 0.6 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/wood-decking/thumb.webp" width="48" alt=""> | Doghe in legno<br>`wood-decking` | elementi da 2.4 x 0.15 m | 0.12 m |

</details>

<details>
<summary><b>Muri</b> (13)</summary>

|  | Muro | Composizione | Copertina |
|---|---|---|---|
| <img src="../../walls/items/brick/thumb.webp" width="48" alt=""> | Mattone<br>`brick` | elementi da 0.22 x 0.07 m | sì |
| <img src="../../walls/items/concrete-block/thumb.webp" width="48" alt=""> | Blocchi di calcestruzzo<br>`concrete-block` | elementi da 0.5 x 0.2 m |  |
| <img src="../../walls/items/corten/thumb.webp" width="48" alt=""> | Acciaio corten<br>`corten` | continuo |  |
| <img src="../../walls/items/cut-stone/thumb.webp" width="48" alt=""> | Pietra da taglio<br>`cut-stone` | elementi da 0.6 x 0.3 m | sì |
| <img src="../../walls/items/dry-stone/thumb.webp" width="48" alt=""> | Pietra a secco<br>`dry-stone` | elementi da 0.34 x 0.14 m, irregolari |  |
| <img src="../../walls/items/gabion/thumb.webp" width="48" alt=""> | Gabbioni<br>`gabion` | elementi da 0.16 x 0.12 m, irregolari |  |
| <img src="../../walls/items/irregular-stone/thumb.webp" width="48" alt=""> | Pietra a secco irregolare<br>`irregular-stone` | pietre irregolari, circa 0.3 x 0.2 m |  |
| <img src="../../walls/items/irregular-stone-mortar/thumb.webp" width="48" alt=""> | Pietra irregolare stuccata<br>`irregular-stone-mortar` | pietre irregolari, circa 0.3 x 0.2 m | sì |
| <img src="../../walls/items/render/thumb.webp" width="48" alt=""> | Intonaco liscio<br>`render` | continuo | sì |
| <img src="../../walls/items/roughcast/thumb.webp" width="48" alt=""> | Intonaco rustico<br>`roughcast` | continuo | sì |
| <img src="../../walls/items/rubble-stone/thumb.webp" width="48" alt=""> | Pietrame<br>`rubble-stone` | elementi da 0.3 x 0.2 m, irregolari | sì |
| <img src="../../walls/items/shuttered-concrete/thumb.webp" width="48" alt=""> | Calcestruzzo a vista<br>`shuttered-concrete` | elementi da 2.4 x 0.6 m |  |
| <img src="../../walls/items/timber-sleepers/thumb.webp" width="48" alt=""> | Traversine in legno<br>`timber-sleepers` | elementi da 2.4 x 0.2 m |  |

</details>

<details>
<summary><b>Copertine</b> (9)</summary>

|  | Copertina | Composizione | Altezza | Sporgenza | Bordi ripiegati |
|---|---|---|---|---|---|
| <img src="../../copings/items/aluminium/thumb.webp" width="48" alt=""> | Copertina in alluminio<br>`aluminium` | continuo | 0.01 m | 0.03 m | 0.05 m |
| <img src="../../copings/items/brick/thumb.webp" width="48" alt=""> | Mattoni di coltello<br>`brick` | elementi da 0.07 x 0.6 m | 0.07 m | 0.01 m |  |
| <img src="../../copings/items/concrete/thumb.webp" width="48" alt=""> | Copertina in calcestruzzo<br>`concrete` | elementi da 1 x 1 m | 0.06 m | 0.04 m |  |
| <img src="../../copings/items/corten/thumb.webp" width="48" alt=""> | Copertina in acciaio corten<br>`corten` | continuo | 0.01 m | 0.02 m | 0.05 m |
| <img src="../../copings/items/flat-stone/thumb.webp" width="48" alt=""> | Lastre di pietra<br>`flat-stone` | elementi da 0.6 x 0.6 m | 0.05 m | 0.03 m |  |
| <img src="../../copings/items/slate/thumb.webp" width="48" alt=""> | Ardesia<br>`slate` | elementi da 0.4 x 0.6 m | 0.02 m | 0.03 m |  |
| <img src="../../copings/items/terracotta/thumb.webp" width="48" alt=""> | Tegole in cotto<br>`terracotta` | elementi da 0.2 x 0.6 m | 0.04 m | 0.05 m |  |
| <img src="../../copings/items/timber/thumb.webp" width="48" alt=""> | Tavola di legno<br>`timber` | elementi da 2.4 x 0.6 m | 0.04 m | 0.02 m |  |
| <img src="../../copings/items/zinc/thumb.webp" width="48" alt=""> | Copertina in zinco<br>`zinc` | continuo | 0.01 m | 0.02 m | 0.04 m |

</details>

<details>
<summary><b>Recinzioni</b> (21)</summary>

|  | Recinzione | Famiglia | Altezza | Spessore | Pali | Copertina |
|---|---|---|---|---|---|---|
| <img src="../../fences/items/reed/thumb.webp" width="48" alt=""> | Arella<br>`reed` | piena | 1.5 m (0.5-3) | 0.02 m | sì |  |
| <img src="../../fences/items/composite/thumb.webp" width="48" alt=""> | Doghe in composito<br>`composite` | piena | 1.8 m (0.5-3) | 0.04 m | sì |  |
| <img src="../../fences/items/gabion/thumb.webp" width="48" alt=""> | Gabbioni<br>`gabion` | piena | 1 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/wood/thumb.webp" width="48" alt=""> | Legno<br>`wood` | piena | 1.8 m (0.5-3) | 0.04 m | sì |  |
| <img src="../../fences/items/wall_brick/thumb.webp" width="48" alt=""> | Muro in mattoni<br>`wall_brick` | piena | 1.2 m (0.3-3) | 0.22 m |  | sì |
| <img src="../../fences/items/wall_stone/thumb.webp" width="48" alt=""> | Muro in pietra<br>`wall_stone` | piena | 1.2 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/wall/thumb.webp" width="48" alt=""> | Muro<br>`wall` | piena | 1.2 m (0.3-3) | 0.2 m |  | sì |
| <img src="../../fences/items/hedge_wild/thumb.webp" width="48" alt=""> | Siepe campestre mista<br>`hedge_wild` | siepe | 1.6 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_bamboo/thumb.webp" width="48" alt=""> | Siepe di bambù<br>`hedge_bamboo` | siepe | 2.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_box/thumb.webp" width="48" alt=""> | Siepe di bosso<br>`hedge_box` | siepe | 0.6 m (0.3-4) | 0.4 m |  |  |
| <img src="../../fences/items/hedge_hornbeam/thumb.webp" width="48" alt=""> | Siepe di carpino<br>`hedge_hornbeam` | siepe | 1.8 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_leyland/thumb.webp" width="48" alt=""> | Siepe di cipresso di Leyland<br>`hedge_leyland` | siepe | 2.5 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_photinia/thumb.webp" width="48" alt=""> | Siepe di fotinia<br>`hedge_photinia` | siepe | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_laurel/thumb.webp" width="48" alt=""> | Siepe di lauroceraso<br>`hedge_laurel` | siepe | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_privet/thumb.webp" width="48" alt=""> | Siepe di ligustro<br>`hedge_privet` | siepe | 1.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_thuja/thumb.webp" width="48" alt=""> | Siepe di tuia<br>`hedge_thuja` | siepe | 2 m (0.3-4) | 0.8 m |  |  |
| <img src="../../fences/items/hedge/thumb.webp" width="48" alt=""> | Siepe<br>`hedge` | siepe | 1.8 m (0.3-4) | 0.6 m |  |  |
| <img src="../../fences/items/panel/thumb.webp" width="48" alt=""> | Pannelli rigidi<br>`panel` | traforata (griglia) | 1.2 m (0.5-3) | 0 m | sì |  |
| <img src="../../fences/items/mesh/thumb.webp" width="48" alt=""> | Rete metallica<br>`mesh` | traforata (rete) | 1.5 m (0.5-3) | 0 m | sì |  |
| <img src="../../fences/items/iron/thumb.webp" width="48" alt=""> | Ferro battuto<br>`iron` | traforata (sbarre) | 1.5 m (0.5-3) | 0 m | sì |  |
| <img src="../../fences/items/picket/thumb.webp" width="48" alt=""> | Staccionata<br>`picket` | traforata (sbarre) | 1 m (0.4-2) | 0 m | sì |  |

</details>

<details>
<summary><b>Irrigatori</b> (11)</summary>

| Irrigatore | Marca | Getto | Gittata | Arco |
|---|---|---|---|---|
| PGJ-04<br>`hunter-pgj-04` | Hunter | a turbina | 9 m (4.3-11.6) | 40-360° |
| PGP Ultra<br>`hunter-pgp-ultra` | Hunter | a turbina | 11 m (4.9-14) | 50-360° |
| SRM-04<br>`hunter-srm-04` | Hunter | a turbina | 8.5 m (4-10.7) | 40-360° |
| MP Rotator MP1000<br>`hunter-mp1000` | Hunter | rotativo | 4 m (2.5-4.5) | 90-360° |
| MP Rotator MP2000<br>`hunter-mp2000` | Hunter | rotativo | 5.5 m (4-6.4) | 90-360° |
| MP Rotator MP3000<br>`hunter-mp3000` | Hunter | rotativo | 8.5 m (6.7-9.1) | 90-360° |
| Pro-Spray PSU-04-10A<br>`hunter-psu-04-10a` | Hunter | statico | 3 m (2.3-3) | 1-360° |
| Pro-Spray PSU-04-12A<br>`hunter-psu-04-12a` | Hunter | statico | 3.7 m (2.8-3.7) | 1-360° |
| Pro-Spray PSU-04-15A<br>`hunter-psu-04-15a` | Hunter | statico | 4.6 m (3.4-4.6) | 1-360° |
| Pro-Spray PSU-04-17A<br>`hunter-psu-04-17a` | Hunter | statico | 5.2 m (3.9-5.2) | 1-360° |
| Pro-Spray PSU-04-8A<br>`hunter-psu-04-8a` | Hunter | statico | 2.4 m (1.8-2.4) | 1-360° |

</details>

<details>
<summary><b>Apparecchi di illuminazione</b> (8)</summary>

| Apparecchio | Marca | Tipo | Altezza | Testa | Fascio |
|---|---|---|---|---|---|
| Recessed spot<br>`recessed` |  | a incasso | 0.02 m | 0.12 m | verso l'alto |
| Spike spot<br>`stake` |  | a picchetto | 0.35 m | 0.09 m | verso l'alto |
| Wall light<br>`wall` |  | applique | 0.14 m | 0.12 m | verso l'alto |
| Spot<br>`spot` |  | faretto | 0.1 m | 0.1 m | verso l'alto |
| Lamp post<br>`lamppost` |  | lampione | 3 m | 0.26 m | verso il basso |
| Bollard<br>`bollard` |  | paletto | 0.7 m | 0.12 m | verso il basso |
| Hue Lily<br>`hue-lily` | Philips Hue | a picchetto | 0.4 m | 0.08 m | verso l'alto |
| Hue Calla<br>`hue-calla` | Philips Hue | paletto | 0.77 m | 0.11 m | verso il basso |

</details>

<details>
<summary><b>Pannelli solari</b> (8)</summary>

| Modulo | Marca | Dimensioni | Potenza | Rendimento |
|---|---|---|---|---|
| 108 half-cells (1.76 × 1.13 m)<br>`half-cells-108` |  | 1.13 × 1.76 m | 430 Wp | 22% |
| 108 half-cells, all black (1.76 × 1.13 m)<br>`half-cells-108-black` |  | 1.13 × 1.76 m | 420 Wp | 21% |
| 120 half-cells (1.77 × 1.04 m)<br>`half-cells-120` |  | 1.04 × 1.76 m | 400 Wp | 22% |
| 132 half-cells (1.72 × 1.13 m)<br>`half-cells-132` |  | 1.13 × 1.72 m | 415 Wp | 21% |
| 144 half-cells (2.38 × 1.10 m)<br>`half-cells-144` |  | 1.1 × 2.38 m | 545 Wp | 21% |
| 36 cells (1.20 × 0.54 m)<br>`cells-36` |  | 0.54 × 1.2 m | 100 Wp | 15% |
| 60 cells (1.65 × 0.99 m)<br>`cells-60` |  | 0.99 × 1.65 m | 320 Wp | 20% |
| 72 cells (1.96 × 0.99 m)<br>`cells-72` |  | 0.99 × 1.96 m | 390 Wp | 20% |

</details>

<details>
<summary><b>Veicoli</b> (7)</summary>

| Sagoma | Dimensioni | Passo | Tetto |
|---|---|---|---|
| Berlina<br>`sedan` | 4.75 × 1.83 × 1.44 m | 2.85 m | rigido |
| Cabriolet<br>`convertible` | 4.7 × 1.85 × 1.38 m | 2.85 m | capote |
| Compatta<br>`hatchback` | 4.32 × 1.8 × 1.45 m | 2.67 m | rigido |
| Coupé<br>`coupe` | 4.7 × 1.85 × 1.38 m | 2.85 m | rigido |
| Station wagon<br>`estate` | 4.75 × 1.83 × 1.46 m | 2.85 m | rigido |
| SUV<br>`suv` | 4.72 × 1.89 × 1.68 m | 2.86 m | rigido |
| Utilitaria<br>`city-car` | 3.85 × 1.73 × 1.5 m | 2.5 m | rigido |

</details>

<details>
<summary><b>Materiali</b> (20)</summary>

|  | Materiale | Famiglia | Finitura |
|---|---|---|---|
| <img src="../../materials/items/white-ceramic/thumb.webp" width="48" alt=""> | Ceramica bianca<br>`white-ceramic` | ceramica | lucido |
| <img src="../../materials/items/oak-boards/thumb.webp" width="48" alt=""> | Doghe di rovere<br>`oak-boards` | legno | opaco |
| <img src="../../materials/items/walnut/thumb.webp" width="48" alt=""> | Noce<br>`walnut` | legno | opaco |
| <img src="../../materials/items/pine/thumb.webp" width="48" alt=""> | Pino<br>`pine` | legno | opaco |
| <img src="../../materials/items/rattan/thumb.webp" width="48" alt=""> | Rattan<br>`rattan` | legno | opaco |
| <img src="../../materials/items/light-oak/thumb.webp" width="48" alt=""> | Rovere chiaro<br>`light-oak` | legno | opaco |
| <img src="../../materials/items/brushed-steel/thumb.webp" width="48" alt=""> | Acciaio spazzolato<br>`brushed-steel` | metallo | satinato, metallico |
| <img src="../../materials/items/black-metal/thumb.webp" width="48" alt=""> | Metallo nero opaco<br>`black-metal` | metallo | opaco, metallico |
| <img src="../../materials/items/brass/thumb.webp" width="48" alt=""> | Ottone<br>`brass` | metallo | lucido, metallico |
| <img src="../../materials/items/cognac-leather/thumb.webp" width="48" alt=""> | Pelle cognac<br>`cognac-leather` | pelle | satinato |
| <img src="../../materials/items/black-leather/thumb.webp" width="48" alt=""> | Pelle nera<br>`black-leather` | pelle | satinato |
| <img src="../../materials/items/black-granite/thumb.webp" width="48" alt=""> | Granito nero<br>`black-granite` | pietra | lucido |
| <img src="../../materials/items/white-marble/thumb.webp" width="48" alt=""> | Marmo bianco<br>`white-marble` | pietra | lucido |
| <img src="../../materials/items/white-plastic/thumb.webp" width="48" alt=""> | Plastica bianca<br>`white-plastic` | plastica | satinato |
| <img src="../../materials/items/beige-linen/thumb.webp" width="48" alt=""> | Lino beige<br>`beige-linen` | tessuto | opaco |
| <img src="../../materials/items/grey-fabric/thumb.webp" width="48" alt=""> | Tessuto grigio<br>`grey-fabric` | tessuto | opaco |
| <img src="../../materials/items/blue-velvet/thumb.webp" width="48" alt=""> | Velluto blu<br>`blue-velvet` | tessuto | opaco |
| <img src="../../materials/items/green-velvet/thumb.webp" width="48" alt=""> | Velluto verde<br>`green-velvet` | tessuto | opaco |
| <img src="../../materials/items/white-lacquer/thumb.webp" width="48" alt=""> | Laccato bianco<br>`white-lacquer` | vernice | lucido |
| <img src="../../materials/items/black-lacquer/thumb.webp" width="48" alt=""> | Laccato nero<br>`black-lacquer` | vernice | lucido |

</details>

<!-- catalog:end -->

## Sviluppo

```
pip install -r requirements.txt
pre-commit install                       # same checks as the CI, before each commit
python scripts/validate.py               # schemas and rules
python scripts/render_previews.py        # pictures of the entries that have none
pytest --cov=scripts --cov=client --cov-fail-under=100
```

## Licenza

Dati e immagini del catalogo: CC BY 4.0. Script e schemi: MIT. Vedere
[LICENSE.md](../../LICENSE.md).
