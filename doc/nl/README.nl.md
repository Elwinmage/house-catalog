# house-catalog
> <a href="https://elwinmage.github.io/elwintech/nl/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Onderdeel van [**ElwinTech**](https://elwinmage.github.io/elwintech/nl/) — het hele huis in Home Assistant, met zijn geanimeerde 3D-weergave: gebouw, water, aquarium, onderhoud en infrastructuur.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/house-catalog.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/house-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/house-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/blob/main/LICENSE.md)

**Beschikbare talen:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](../pt/README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](../it/README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](README.nl.md)

<p align="center">
<img src="../../trees/items/cherry-tree/image.webp" width="150" alt="">
<img src="../../pond_fish/items/koi/image.webp" width="150" alt="">
<img src="../../paths/items/stepping-stones/image.webp" width="150" alt="">
<img src="../../walls/items/dry-stone/image.webp" width="150" alt="">
<img src="../../fences/items/hedge/image.webp" width="150" alt="">
</p>

Gegevenscatalogus van de [huisweergave](https://github.com/Elwinmage/ha-house-view-component)
voor Home Assistant: de bomen en objecten die ze rond en in het huis tekent, de vissen
van haar vijvers, waar haar paden, terrassen en lage muren van gemaakt zijn en waarmee
ze zijn afgedekt, haar soorten omheiningen, de sproeiers van haar beregeningskringen en de
silhouetten van de auto's die ervoor geparkeerd staan.
Een boomsoort, een meubelstuk, een vis, een soort pad, een terrasbekleding, een
muurbekleding, een muurafdekking, een omheining, een sproeiermodel of een autosilhouet toevoegen is hier
een pull request, geen nieuwe release van de integratie of van de kaart.

| Sectie | Inhoud | Gedownload door | Getoond door |
|---|---|---|---|
| `trees` | bomen, struiken en waterplanten (waterlelie, lotus): een eenvoudige vorm en tot vier weergaven, één per seizoen | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `objects` | meubels, huishoudapparaten (koelkasten en vriezers waarvan de deur opengaat) en buitenobjecten, en de camera's met hun kijkhoek, opgebouwd uit enkele eenvoudige lichamen | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `pond_fish` | vijvervissen: een lichaam, de vinnen en de kleurvariëteiten | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `paths` | waar een oprit of een tuinpad van gemaakt is: een oppervlak, of modules die na elkaar worden gelegd | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `terraces` | waarmee een terras, een patio of een vlonder bedekt is: planken, tegels, steen, beton | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `walls` | waarmee een lage muur of een keermuur bekleed is: pleister, steen, baksteen, en de afdekking ervan | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `copings` | wat een lage muur afdekt, ongeacht de bekleding: stenen platen, bakstenen op hun kant, dakpannen, een gezette metalen plaat | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `fences` | soorten omheiningen: hoogte, dikte, palen, doorkijk of dicht, hagen | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `sprinklers` | modellen van gazonsproeiers: wat ze sproeien, hoe ver ze reiken, de sector die ze bestrijken | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `vehicles` | silhouetten van auto's: een paar lengtes en de verdeling van de carrosserie over motorkap, ruiten, dak en kofferbak | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `materials` | waarmee de delen van een geplaatst meubel bekleed kunnen worden: houtsoorten, stoffen, leer, steen, metaal, geschilderd uit een paar getallen | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |

De catalogus volgt de conventies van
[reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog): één map per item,
JSON-schema's, één release per sectie en hetzelfde releaseformaat, zodat de
[cataloguseditor](https://github.com/Elwinmage/catalog-editor) en de catalogusclient de
secties ervan behandelen zoals alle andere, zodra ze bij hen zijn aangemeld. Zie
[doc/consumers.md](../../doc/consumers.md).

Items zijn **alleen gegevens**: geen 3D-model, geen textuur. Een boom is een paar
getallen en kleuren, een object een lijst van blokken, cilinders, bollen en kegels; de
kaart tekent ze zelf, in haar eigen stijl, en een hele sectie weegt een paar kilobyte.
Zie [doc/format.md](../../doc/format.md).

## Indeling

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

De naam van een map is de id van het item. Id's zijn **stabiel**: huisweergaven
verwijzen ernaar, dus een item wordt nooit hernoemd, alleen verwijderd.

## Bomen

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

- `shape`: `round` (een kroon van bladerbossen: eik, berk, fruitbomen, een struik),
  `conical` (gestapelde kegels, tot helemaal onderaan toelopend: fijnspar, zilverspar),
  `columnar` (een zuil van loof tot op de grond, bovenaan afgerond: taxus, cipres,
  thuja), `weeping` (een lage koepel waar gordijnen van takken van afhangen: treurwilg)
  of `palm` (een kale stam en een pluim van palmbladeren: dadelpalm, kokospalm).
- Maten zijn in meters, voor een boom met de standaardhoogte (`height`); de kaart
  schaalt de hele boom naar de hoogte die bij het plaatsen is gekozen, tussen `min` en
  `max`.
- `seasons`: tot vier weergaven. `summer` is verplicht; een ontbrekend seizoen wordt
  getekend als de zomer (genoeg voor de meeste wintergroene soorten). Elk geeft de kleur
  van het loof (`foliage`), de dichtheid ervan (`density`: 1 vult de kroon, 0 laat kale
  takken) en optioneel bloemen (`flowers`), vruchten (`fruits`) en gevallen bladeren of
  bloemblaadjes (`fallen`), elk met een kleur en een hoeveelheid. De kaart laat het ene
  seizoen in het volgende overvloeien.
- `varieties`: kleuren waarin een boom bestaat, gekozen bij het planten: elk heeft een
  `id`, een `name` en de kleur van de bloemen (`flowers`) en/of de vruchten (`fruits`)
  (een rode, een gele of een groene appel). Zonder keuze gelden de kleuren van
  `seasons`.
- `evergreen`: behoudt zijn loof in de winter. Een bladverliezende boom hoort zijn vier
  seizoenen op te geven.
- `keywords`: woorden die de boom benoemen in een Sweet Home 3D-plan, zodat een plant
  uit het plan ermee wordt getekend.

## Objecten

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

- Een object staat op de grond, **gecentreerd op zijn grondvlak**, met de voorkant naar
  +z; x is de breedte, y de hoogte, z de diepte, in meters.
- `parts`: `box`, `cylinder`, `sphere` of `cone`, elk met zijn drie maten, de positie
  van zijn middelpunt (`x`, `z`), de hoogte (`elevation`) van zijn onderkant en
  optionele rotaties (`yaw`, `pitch`, `roll`, in graden).
- `tint`: het onderdeel neemt de kleur over die bij het plaatsen voor het object is
  gekozen (bijvoorbeeld de kleur van een meubelstuk uit het plan).
- De grootte van een object is die van zijn onderdelen; ze wordt niet twee keer
  opgeschreven.

## Vissen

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

- De kaart tekent de vis zelf, meestal van bovenaf gezien: de maten in `body` zijn delen
  van de lengte `length` (in meters, van snuit tot staart).
- `varieties`: de kleur van het lichaam (`base`), optioneel van de flanken (`belly`) en
  van de vinnen, metaalachtige schubben (`metallic`) en vlekken (`patches`: kleur,
  bedekt deel van de rug, grootte, plaats). Elke vis in een vijver krijgt op basis van
  zijn variëteit een eigen tekening; een vijver kan ook eigen kleuren opgeven.
- `swim`: kruissnelheid, de diepte die in warm water wordt aangehouden, schoolvorming.

## Paden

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

- Een pad wordt langs een hartlijn gelegd en is `width` meter breed; `draft` is de kleur
  waarin het op de overlay van de editor wordt getekend.
- `kind: surface` is een doorlopende strook. De textuur wordt uitsluitend uit getallen
  geschilderd -- basiskleur, `grain`, `speckles` (gekleurde korrels; `stretch` maakt van
  een kiezel een stukje schors of een scherf leisteen), `joints` (de elementen van een
  gelegd oppervlak: klinkers, tegels, planken) en `wheels` (twee uitgesleten sporen in
  een grasweg) --, zodat een oppervlak dat hier wordt toegevoegd geen regel code in de
  kaart vraagt.
- `kind: module` legt elementen na elkaar, met de grond ertussen zichtbaar: `shapes`
  (`round`, `half-moon`, `slab`, `oval`, `stone`), `size` in de lengte en dan in de
  breedte, `thickness`, `gap` en de kleuren `colors` waaruit ze worden gekozen. `vary`
  geeft aan hoeveel ze van elkaar verschillen, zodat er geen twee helemaal gelijk zijn.
- Stapstenen, tuinbielzen en boomschijven zijn dezelfde `module`-familie met andere
  getallen: een biels is een lange `slab`, een boomschijf een dikke `round`.

## Terrassen, muren, muurafdekkingen en omheiningen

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

Deze secties delen één `surface`: de geschilderde textuur van de `surface` van een pad,
zonder de wielsporen, en met `vary` in de `joints` voor elementen van ongelijke lengte
(de stenen van een muur van breuksteen in lagen). Met `"pattern": "irregular"` hebben de
voegen helemaal geen rijen meer: stenen van ongelijke vorm en grootte die in elkaar
passen, sommige in andere tinten (`tints`), elk bol volgens zijn `relief` (een muur van
stenen zoals ze komen, een bestrating van flagstones). `draft` is de kleur van het item
op de overlay van de editor.

- Een **terras** (`terraces`) wordt vlak gelegd over de omtrek die de gebruiker tekent,
  met de grond eronder geëgaliseerd: `thickness` is hoe ver het boven die grond
  uitsteekt, en de rijen van de `surface` lopen dwars op de legrichting die de gebruiker
  opgeeft, zodat de planken van een vlonder die richting volgen.
- Een **muur** (`walls`) is de bekleding van een lage muur of van een keermuur. De
  `surface` is te zien op de rechtopstaande vlakken, waarbij een rij een laag is: `cell`
  geeft eerst de hoogte van een steen, dan de lengte. `coping` dekt hem af (`color`,
  `height`, `overhang`).
- Een **muurafdekking** (`copings`) is waarmee de gebruiker een muur afdekt in plaats
  van de afdekking van de bekleding, of op een bekleding die er geen heeft: `surface`,
  `height` boven de bovenkant van de muur, `overhang` aan elke kant en `drop`, hoe ver
  de randen over de vlakken naar beneden komen (een gezette metalen plaat). Een rij van
  de `surface` loopt langs de muur: `cell` geeft eerst de diepte van een rij dwars op de
  muur -- dieper dan de afdekking breed is voor één element in de breedte, een baksteen
  op zijn kant of een plaat --, dan de lengte van een element langs de muur. Ze heeft
  geen `draft`: ze wordt niet op de overlay getekend.
- Een **omheining** (`fences`) is een soort omheining, één per zijde van een perceel:
  `height` (de gebruikelijke hoogte en de aangeboden grenzen), `thickness` (0 voor een
  vlak zonder dikte), `surface` en `posts` (`color`, `spacing`, `size`). `open` maakt ze
  doorkijkbaar -- `pattern` `mesh` (ruitvormig gaas), `grid` (gelast paneel) of `bars`
  (spijlen tussen twee liggers), `pitch` tussen twee draden en `fill`, het deel van het
  vlak dat ze bedekken -- en `foliage` maakt er een haag van, met een onregelmatige
  bovenkant. De `draft`-kleuren van de omheiningen verschillen allemaal: ze houden de
  zijden van een omheining uit elkaar terwijl ze wordt bewerkt.

## Afbeeldingen

`scripts/render_previews.py` tekent `image.webp` en `thumb.webp` op basis van de
descriptor, met dezelfde lezing van het formaat als de kaart: de afbeelding van een boom
toont zijn vier seizoenen (lente, zomer / herfst, winter), die van een vis elke
variëteit, van bovenaf gezien, en die van een pad een stuk ervan recht van boven gezien,
op ware schaal. Een terras is een vierkant ervan van bovenaf gezien, een muur een stuk
van voren gezien met zijn afdekking, en een omheining een stuk op de gebruikelijke
hoogte, met de palen. Een eigen foto of tekening mag ze vervangen.

## Inhoud van de catalogus

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Bomen</b> (114)</summary>

|  | Boom | Botanische naam | Vorm | Loof | Hoogte | Seizoenen |
|---|---|---|---|---|---|---|
| <img src="../../trees/items/actinidia-arguta/thumb.webp" width="48" alt=""> | Hardy kiwi<br>`actinidia-arguta` | <i>Actinidia arguta 'Issai'</i> | rond | bladverliezend | 5 m (2.25-8) | 4 seizoenen |
| <img src="../../trees/items/agapanthus-columba/thumb.webp" width="48" alt=""> | Blue agapanthus<br>`agapanthus-columba` | <i>Agapanthus 'Columba'</i> | zuilvormig | bladverliezend | 0.7 m (0.32-1.12) | 4 seizoenen |
| <img src="../../trees/items/agapanthus-glacier-stream/thumb.webp" width="48" alt=""> | White agapanthus<br>`agapanthus-glacier-stream` | <i>Agapanthus 'Glacier Stream'</i> | zuilvormig | bladverliezend | 0.9 m (0.41-1.44) | 4 seizoenen |
| <img src="../../trees/items/allium-neapolitanum/thumb.webp" width="48" alt=""> | Naples garlic<br>`allium-neapolitanum` | <i>Allium neapolitanum</i> | rond | bladverliezend | 0.4 m (0.18-0.64) | 4 seizoenen |
| <img src="../../trees/items/allium-schoenoprasum-corsican-white/thumb.webp" width="48" alt=""> | Chives 'Corsican White'<br>`allium-schoenoprasum-corsican-white` | <i>Allium schoenoprasum 'Corsican White'</i> | rond | bladverliezend | 0.3 m (0.14-0.48) | 4 seizoenen |
| <img src="../../trees/items/althaea-officinalis/thumb.webp" width="48" alt=""> | Marshmallow<br>`althaea-officinalis` | <i>Althaea officinalis</i> | rond | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/amelanchier-ovalis/thumb.webp" width="48" alt=""> | Snowy mespilus<br>`amelanchier-ovalis` | <i>Amelanchier ovalis</i> | rond | bladverliezend | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/apple-tree/thumb.webp" width="48" alt=""> | Appelboom<br>`apple-tree` | <i>Malus domestica</i> | rond | bladverliezend | 5 m (2.5-9) | 4 seizoenen |
| <img src="../../trees/items/apricot-tree/thumb.webp" width="48" alt=""> | Abrikozenboom<br>`apricot-tree` | <i>Prunus armeniaca</i> | rond | bladverliezend | 4.5 m (2-8) | 4 seizoenen |
| <img src="../../trees/items/artemisia-abrotanum/thumb.webp" width="48" alt=""> | Southernwood<br>`artemisia-abrotanum` | <i>Artemisia abrotanum</i> | rond | wintergroen | 1 m (0.45-1.6) | 4 seizoenen |
| <img src="../../trees/items/aubrieta-mesange-bleue/thumb.webp" width="48" alt=""> | Aubretia 'Mésange Bleue'<br>`aubrieta-mesange-bleue` | <i>Aubrieta 'Mésange Bleue'</i> | rond | wintergroen | 0.15 m (0.1-0.24) | 4 seizoenen |
| <img src="../../trees/items/ballota-pseudodictamnus/thumb.webp" width="48" alt=""> | False dittany<br>`ballota-pseudodictamnus` | <i>Ballota pseudodictamnus</i> | rond | wintergroen | 0.6 m (0.27-0.96) | 4 seizoenen |
| <img src="../../trees/items/brassica-oleracea-daubenton/thumb.webp" width="48" alt=""> | Perennial kale<br>`brassica-oleracea-daubenton` | <i>Brassica oleracea var. ramosa</i> | zuilvormig | wintergroen | 0.9 m (0.41-1.44) | 4 seizoenen |
| <img src="../../trees/items/buddleja-davidii-nanho-blue/thumb.webp" width="48" alt=""> | Butterfly bush 'Nanho Blue'<br>`buddleja-davidii-nanho-blue` | <i>Buddleja davidii 'Nanho Blue'</i> | rond | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/buddleja-lochinch/thumb.webp" width="48" alt=""> | Butterfly bush 'Lochinch'<br>`buddleja-lochinch` | <i>Buddleja x fallowiana 'Lochinch'</i> | rond | bladverliezend | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/campanula-portenschlagiana/thumb.webp" width="48" alt=""> | Dalmatian bellflower<br>`campanula-portenschlagiana` | <i>Campanula portenschlagiana</i> | rond | bladverliezend | 0.15 m (0.1-0.24) | 4 seizoenen |
| <img src="../../trees/items/canary-palm/thumb.webp" width="48" alt=""> | Canarische dadelpalm<br>`canary-palm` | <i>Phoenix canariensis</i> | palm | wintergroen | 9 m (3-20) | 4 seizoenen |
| <img src="../../trees/items/cephalaria-gigantea/thumb.webp" width="48" alt=""> | Giant scabious<br>`cephalaria-gigantea` | <i>Cephalaria gigantea</i> | zuilvormig | bladverliezend | 2 m (0.9-3.2) | 4 seizoenen |
| <img src="../../trees/items/cerastium-tomentosum/thumb.webp" width="48" alt=""> | Snow-in-summer<br>`cerastium-tomentosum` | <i>Cerastium tomentosum</i> | rond | wintergroen | 0.15 m (0.1-0.24) | 4 seizoenen |
| <img src="../../trees/items/cherry-tree/thumb.webp" width="48" alt=""> | Kersenboom<br>`cherry-tree` | <i>Prunus avium</i> | rond | bladverliezend | 7 m (3-15) | 4 seizoenen |
| <img src="../../trees/items/chimonanthus-praecox/thumb.webp" width="48" alt=""> | Wintersweet<br>`chimonanthus-praecox` | <i>Chimonanthus praecox</i> | rond | bladverliezend | 2.5 m (1.12-4) | 4 seizoenen |
| <img src="../../trees/items/coconut-palm/thumb.webp" width="48" alt=""> | Kokospalm<br>`coconut-palm` | <i>Cocos nucifera</i> | palm | wintergroen | 13 m (4-28) | 4 seizoenen |
| <img src="../../trees/items/corylus-maxima-purpurea/thumb.webp" width="48" alt=""> | Purple filbert<br>`corylus-maxima-purpurea` | <i>Corylus maxima 'Purpurea'</i> | zuilvormig | bladverliezend | 5 m (2.25-8) | 4 seizoenen |
| <img src="../../trees/items/cotoneaster-lacteus/thumb.webp" width="48" alt=""> | Milkflower cotoneaster<br>`cotoneaster-lacteus` | <i>Cotoneaster lacteus</i> | rond | wintergroen | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/cynara-scolymus/thumb.webp" width="48" alt=""> | Globe artichoke<br>`cynara-scolymus` | <i>Cynara scolymus</i> | rond | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/date-palm/thumb.webp" width="48" alt=""> | Echte dadelpalm<br>`date-palm` | <i>Phoenix dactylifera</i> | palm | wintergroen | 12 m (4-25) | 4 seizoenen |
| <img src="../../trees/items/diospyros-kaki/thumb.webp" width="48" alt=""> | Persimmon<br>`diospyros-kaki` | <i>Diospyros kaki 'Nikita's Gift'</i> | rond | bladverliezend | 5 m (2.25-8) | 4 seizoenen |
| <img src="../../trees/items/dryopteris-filix-mas/thumb.webp" width="48" alt=""> | Male fern<br>`dryopteris-filix-mas` | <i>Dryopteris filix-mas</i> | zuilvormig | bladverliezend | 1 m (0.45-1.6) | 4 seizoenen |
| <img src="../../trees/items/elaeagnus-ebbingei/thumb.webp" width="48" alt=""> | Ebbing's silverberry<br>`elaeagnus-ebbingei` | <i>Elaeagnus x ebbingei</i> | rond | wintergroen | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/elder/thumb.webp" width="48" alt=""> | Gewone vlier<br>`elder` | <i>Sambucus nigra</i> | rond | bladverliezend | 4 m (2-7) | 4 seizoenen |
| <img src="../../trees/items/erigeron-karvinskianus/thumb.webp" width="48" alt=""> | Mexican fleabane<br>`erigeron-karvinskianus` | <i>Erigeron karvinskianus</i> | rond | bladverliezend | 0.2 m (0.1-0.32) | 4 seizoenen |
| <img src="../../trees/items/erysimum-bowles-mauve/thumb.webp" width="48" alt=""> | Perennial wallflower 'Bowles Mauve'<br>`erysimum-bowles-mauve` | <i>Erysimum 'Bowles Mauve'</i> | rond | wintergroen | 0.9 m (0.41-1.44) | 4 seizoenen |
| <img src="../../trees/items/eucalyptus/thumb.webp" width="48" alt=""> | Eucalyptus<br>`eucalyptus` | <i>Eucalyptus globulus</i> | rond | wintergroen | 14 m (6-30) | zomer |
| <img src="../../trees/items/foeniculum-vulgare/thumb.webp" width="48" alt=""> | Fennel<br>`foeniculum-vulgare` | <i>Foeniculum vulgare</i> | zuilvormig | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/fuchsia-regia-reitzii/thumb.webp" width="48" alt=""> | Hardy climbing fuchsia<br>`fuchsia-regia-reitzii` | <i>Fuchsia regia subsp. reitzii</i> | rond | bladverliezend | 1.25 m (0.56-2) | 4 seizoenen |
| <img src="../../trees/items/gaura-lindheimeri-blanche/thumb.webp" width="48" alt=""> | White gaura 'Blanche'<br>`gaura-lindheimeri-blanche` | <i>Gaura lindheimeri 'Blanche'</i> | zuilvormig | bladverliezend | 1.2 m (0.54-1.92) | 4 seizoenen |
| <img src="../../trees/items/gaura-lindheimeri-brise-fraiche/thumb.webp" width="48" alt=""> | White gaura 'Brise Fraîche'<br>`gaura-lindheimeri-brise-fraiche` | <i>Gaura lindheimeri 'Brise Fraîche'</i> | zuilvormig | bladverliezend | 0.9 m (0.41-1.44) | 4 seizoenen |
| <img src="../../trees/items/geranium-macrorrhizum-spessart/thumb.webp" width="48" alt=""> | Bigroot geranium 'Spessart'<br>`geranium-macrorrhizum-spessart` | <i>Geranium macrorrhizum 'Spessart'</i> | rond | wintergroen | 0.3 m (0.14-0.48) | 4 seizoenen |
| <img src="../../trees/items/helichrysum-italicum/thumb.webp" width="48" alt=""> | Curry plant<br>`helichrysum-italicum` | <i>Helichrysum italicum 'Miel & Curry'</i> | rond | wintergroen | 0.5 m (0.23-0.8) | 4 seizoenen |
| <img src="../../trees/items/helleborus-foetidus/thumb.webp" width="48" alt=""> | Stinking hellebore<br>`helleborus-foetidus` | <i>Helleborus foetidus</i> | zuilvormig | wintergroen | 0.8 m (0.36-1.28) | 4 seizoenen |
| <img src="../../trees/items/hemerocallis-citrina/thumb.webp" width="48" alt=""> | Citron daylily<br>`hemerocallis-citrina` | <i>Hemerocallis citrina</i> | rond | bladverliezend | 0.9 m (0.41-1.44) | 4 seizoenen |
| <img src="../../trees/items/hemerocallis-gentle-shepherd/thumb.webp" width="48" alt=""> | Daylily 'Gentle Shepherd'<br>`hemerocallis-gentle-shepherd` | <i>Hemerocallis 'Gentle Shepherd'</i> | zuilvormig | bladverliezend | 0.8 m (0.36-1.28) | 4 seizoenen |
| <img src="../../trees/items/hemerocallis-white-temptation/thumb.webp" width="48" alt=""> | Daylily 'White Temptation'<br>`hemerocallis-white-temptation` | <i>Hemerocallis 'White Temptation'</i> | zuilvormig | bladverliezend | 0.8 m (0.36-1.28) | 4 seizoenen |
| <img src="../../trees/items/hyssopus-officinalis/thumb.webp" width="48" alt=""> | Hyssop<br>`hyssopus-officinalis` | <i>Hyssopus officinalis</i> | rond | bladverliezend | 0.6 m (0.27-0.96) | 4 seizoenen |
| <img src="../../trees/items/japanese-cherry/thumb.webp" width="48" alt=""> | Japanse sierkers<br>`japanese-cherry` | <i>Prunus serrulata</i> | rond | bladverliezend | 6 m (3-10) | 4 seizoenen |
| <img src="../../trees/items/judas-tree/thumb.webp" width="48" alt=""> | Judasboom<br>`judas-tree` | <i>Cercis siliquastrum</i> | rond | bladverliezend | 6 m (3-10) | 4 seizoenen |
| <img src="../../trees/items/knautia-macedonica-mars-midget/thumb.webp" width="48" alt=""> | Macedonian scabious<br>`knautia-macedonica-mars-midget` | <i>Knautia macedonica 'Mars Midget'</i> | zuilvormig | wintergroen | 0.7 m (0.32-1.12) | 4 seizoenen |
| <img src="../../trees/items/levisticum-officinale/thumb.webp" width="48" alt=""> | Lovage<br>`levisticum-officinale` | <i>Levisticum officinale</i> | zuilvormig | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/leycesteria-formosa/thumb.webp" width="48" alt=""> | Pheasant berry<br>`leycesteria-formosa` | <i>Leycesteria formosa</i> | rond | bladverliezend | 2 m (0.9-3.2) | 4 seizoenen |
| <img src="../../trees/items/ligustrum-obtusifolium-ilvomassi/thumb.webp" width="48" alt=""> | Border privet 'Ilvomassi'<br>`ligustrum-obtusifolium-ilvomassi` | <i>Ligustrum obtusifolium 'Ilvomassi'</i> | rond | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/ligustrum-vulgare/thumb.webp" width="48" alt=""> | Wild privet<br>`ligustrum-vulgare` | <i>Ligustrum vulgare</i> | rond | bladverliezend | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/lonicera-fragrantissima/thumb.webp" width="48" alt=""> | Winter honeysuckle<br>`lonicera-fragrantissima` | <i>Lonicera fragrantissima</i> | rond | bladverliezend | 2.5 m (1.12-4) | 4 seizoenen |
| <img src="../../trees/items/lonicera-kamtschatica/thumb.webp" width="48" alt=""> | Honeyberry<br>`lonicera-kamtschatica` | <i>Lonicera kamtschatica</i> | rond | bladverliezend | 1.3 m (0.59-2.08) | 4 seizoenen |
| <img src="../../trees/items/lotus/thumb.webp" width="48" alt=""> | Lotus<br>`lotus` | <i>Nelumbo nucifera</i> | boven water | bladverliezend | 1.1 m (0.5-2) | 4 seizoenen |
| <img src="../../trees/items/melissa-officinalis/thumb.webp" width="48" alt=""> | Lemon balm<br>`melissa-officinalis` | <i>Melissa officinalis</i> | rond | bladverliezend | 0.8 m (0.36-1.28) | 4 seizoenen |
| <img src="../../trees/items/miscanthus-sinensis-zebrinus/thumb.webp" width="48" alt=""> | Zebra grass<br>`miscanthus-sinensis-zebrinus` | <i>Miscanthus sinensis 'Zebrinus'</i> | zuilvormig | bladverliezend | 1.6 m (0.72-2.56) | 4 seizoenen |
| <img src="../../trees/items/monarda-beauty-of-cobham/thumb.webp" width="48" alt=""> | Bergamot 'Beauty of Cobham'<br>`monarda-beauty-of-cobham` | <i>Monarda fistulosa 'Beauty of Cobham'</i> | zuilvormig | bladverliezend | 0.9 m (0.41-1.44) | 4 seizoenen |
| <img src="../../trees/items/monarda-gardenview-scarlet/thumb.webp" width="48" alt=""> | Bergamot 'Gardenview Scarlet'<br>`monarda-gardenview-scarlet` | <i>Monarda fistulosa 'Gardenview Scarlet'</i> | rond | bladverliezend | 0.8 m (0.36-1.28) | 4 seizoenen |
| <img src="../../trees/items/musa-basjoo/thumb.webp" width="48" alt=""> | Japanese banana<br>`musa-basjoo` | <i>Musa basjoo 'Dajiao'</i> | palm | wintergroen | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/myrtus-communis/thumb.webp" width="48" alt=""> | Common myrtle<br>`myrtus-communis` | <i>Myrtus communis</i> | rond | wintergroen | 2 m (0.9-3.2) | 4 seizoenen |
| <img src="../../trees/items/myrtus-communis-variegata/thumb.webp" width="48" alt=""> | Variegated myrtle<br>`myrtus-communis-variegata` | <i>Myrtus communis 'Variegata'</i> | rond | wintergroen | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/nepeta-subsessilis/thumb.webp" width="48" alt=""> | Japanese catmint<br>`nepeta-subsessilis` | <i>Nepeta subsessilis</i> | zuilvormig | bladverliezend | 1.2 m (0.54-1.92) | 4 seizoenen |
| <img src="../../trees/items/norway-spruce/thumb.webp" width="48" alt=""> | Fijnspar<br>`norway-spruce` | <i>Picea abies</i> | kegelvormig | wintergroen | 14 m (4-35) | 4 seizoenen |
| <img src="../../trees/items/oak/thumb.webp" width="48" alt=""> | Eik<br>`oak` | <i>Quercus robur</i> | rond | bladverliezend | 9 m (4-25) | 4 seizoenen |
| <img src="../../trees/items/oleander/thumb.webp" width="48" alt=""> | Oleander<br>`oleander` | <i>Nerium oleander</i> | rond | wintergroen | 3 m (1-6) | 4 seizoenen |
| <img src="../../trees/items/olive/thumb.webp" width="48" alt=""> | Olijfboom<br>`olive` | <i>Olea europaea</i> | rond | wintergroen | 5 m (2-12) | 4 seizoenen |
| <img src="../../trees/items/origanum-vulgare/thumb.webp" width="48" alt=""> | Oregano<br>`origanum-vulgare` | <i>Origanum vulgare</i> | rond | bladverliezend | 0.4 m (0.18-0.64) | 4 seizoenen |
| <img src="../../trees/items/osmanthus-burkwoodii/thumb.webp" width="48" alt=""> | Burkwood osmanthus<br>`osmanthus-burkwoodii` | <i>Osmanthus x burkwoodii</i> | rond | wintergroen | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/panicum-virgatum-cloud-nine/thumb.webp" width="48" alt=""> | Switch grass 'Cloud Nine'<br>`panicum-virgatum-cloud-nine` | <i>Panicum virgatum 'Cloud Nine'</i> | zuilvormig | bladverliezend | 2 m (0.9-3.2) | 4 seizoenen |
| <img src="../../trees/items/panicum-virgatum-dallas-blues/thumb.webp" width="48" alt=""> | Switch grass 'Dallas Blues'<br>`panicum-virgatum-dallas-blues` | <i>Panicum virgatum 'Dallas Blues'</i> | zuilvormig | bladverliezend | 1.7 m (0.77-2.72) | 4 seizoenen |
| <img src="../../trees/items/pear-tree/thumb.webp" width="48" alt=""> | Perenboom<br>`pear-tree` | <i>Pyrus communis</i> | rond | bladverliezend | 6 m (3-12) | 4 seizoenen |
| <img src="../../trees/items/philadelphus-coronarius/thumb.webp" width="48" alt=""> | Sweet mock orange<br>`philadelphus-coronarius` | <i>Philadelphus coronarius</i> | rond | bladverliezend | 2.5 m (1.12-4) | 4 seizoenen |
| <img src="../../trees/items/philadelphus-pearls-of-perfume/thumb.webp" width="48" alt=""> | Mock orange 'Pearls of Perfume'<br>`philadelphus-pearls-of-perfume` | <i>Philadelphus 'Pearls of Perfume'</i> | zuilvormig | bladverliezend | 1.2 m (0.54-1.92) | 4 seizoenen |
| <img src="../../trees/items/phlomis-russeliana/thumb.webp" width="48" alt=""> | Turkish sage<br>`phlomis-russeliana` | <i>Phlomis russeliana</i> | rond | bladverliezend | 0.9 m (0.41-1.44) | 4 seizoenen |
| <img src="../../trees/items/pine/thumb.webp" width="48" alt=""> | Grove den<br>`pine` | <i>Pinus sylvestris</i> | rond | wintergroen | 10 m (3-25) | 4 seizoenen |
| <img src="../../trees/items/pistacia-lentiscus/thumb.webp" width="48" alt=""> | Mastic tree<br>`pistacia-lentiscus` | <i>Pistacia lentiscus</i> | rond | wintergroen | 2 m (0.9-3.2) | 4 seizoenen |
| <img src="../../trees/items/pittosporum-heterophyllum/thumb.webp" width="48" alt=""> | Chinese pittosporum<br>`pittosporum-heterophyllum` | <i>Pittosporum heterophyllum</i> | rond | wintergroen | 2.5 m (1.12-4) | 4 seizoenen |
| <img src="../../trees/items/prunus-cerasifera-pissardii/thumb.webp" width="48" alt=""> | Purple-leaf plum<br>`prunus-cerasifera-pissardii` | <i>Prunus cerasifera 'Pissardii'</i> | rond | bladverliezend | 7 m (3.15-11.2) | 4 seizoenen |
| <img src="../../trees/items/prunus-domestica-mirabelle/thumb.webp" width="48" alt=""> | Mirabelle plum<br>`prunus-domestica-mirabelle` | <i>Prunus domestica 'Mirabelle de Nancy'</i> | rond | bladverliezend | 6 m (2.7-9.6) | 4 seizoenen |
| <img src="../../trees/items/prunus-laurocerasus-otto-luyken/thumb.webp" width="48" alt=""> | Cherry laurel 'Otto Luyken'<br>`prunus-laurocerasus-otto-luyken` | <i>Prunus laurocerasus 'Otto Luyken'</i> | rond | wintergroen | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/rheum-rhabarbarum-victoria/thumb.webp" width="48" alt=""> | Rhubarb 'Victoria'<br>`rheum-rhabarbarum-victoria` | <i>Rheum rhabarbarum 'Victoria'</i> | rond | bladverliezend | 0.6 m (0.27-0.96) | 4 seizoenen |
| <img src="../../trees/items/ribes-nigrum/thumb.webp" width="48" alt=""> | Blackcurrant<br>`ribes-nigrum` | <i>Ribes nigrum</i> | rond | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/ribes-rubrum/thumb.webp" width="48" alt=""> | Redcurrant<br>`ribes-rubrum` | <i>Ribes rubrum</i> | rond | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/ribes-uva-crispa/thumb.webp" width="48" alt=""> | Gooseberry<br>`ribes-uva-crispa` | <i>Ribes uva-crispa</i> | rond | bladverliezend | 1 m (0.45-1.6) | 4 seizoenen |
| <img src="../../trees/items/rosa-canina/thumb.webp" width="48" alt=""> | Dog rose<br>`rosa-canina` | <i>Rosa canina</i> | rond | bladverliezend | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/rosa-damascena-trigintipetala/thumb.webp" width="48" alt=""> | Damask rose<br>`rosa-damascena-trigintipetala` | <i>Rosa x damascena 'Trigintipetala'</i> | rond | bladverliezend | 1.8 m (0.81-2.88) | 4 seizoenen |
| <img src="../../trees/items/rosa-rugosa-roseraie-de-lhay/thumb.webp" width="48" alt=""> | Rugosa rose 'Roseraie de l'Hay'<br>`rosa-rugosa-roseraie-de-lhay` | <i>Rosa rugosa 'Roseraie de l'Hay'</i> | rond | bladverliezend | 2 m (0.9-3.2) | 4 seizoenen |
| <img src="../../trees/items/rosmarinus-prostratus/thumb.webp" width="48" alt=""> | Creeping rosemary<br>`rosmarinus-prostratus` | <i>Rosmarinus officinalis 'Prostratus'</i> | rond | wintergroen | 0.6 m (0.27-0.96) | 4 seizoenen |
| <img src="../../trees/items/rumex-acetosa/thumb.webp" width="48" alt=""> | Common sorrel<br>`rumex-acetosa` | <i>Rumex acetosa</i> | rond | bladverliezend | 0.3 m (0.14-0.48) | 4 seizoenen |
| <img src="../../trees/items/rumex-sanguineus/thumb.webp" width="48" alt=""> | Bloody dock<br>`rumex-sanguineus` | <i>Rumex sanguineus</i> | rond | bladverliezend | 0.4 m (0.18-0.64) | 4 seizoenen |
| <img src="../../trees/items/salvia-amethyst-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Amethyst Lips'<br>`salvia-amethyst-lips` | <i>Salvia microphylla 'Amethyst Lips'</i> | rond | bladverliezend | 0.9 m (0.41-1.44) | 4 seizoenen |
| <img src="../../trees/items/salvia-bordeaux/thumb.webp" width="48" alt=""> | Shrubby sage 'Bordeaux'<br>`salvia-bordeaux` | <i>Salvia microphylla 'Bordeaux'</i> | zuilvormig | bladverliezend | 1 m (0.45-1.6) | 4 seizoenen |
| <img src="../../trees/items/salvia-hot-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Hot Lips'<br>`salvia-hot-lips` | <i>Salvia microphylla 'Hot Lips'</i> | rond | bladverliezend | 0.9 m (0.41-1.44) | 4 seizoenen |
| <img src="../../trees/items/salvia-la-siesta/thumb.webp" width="48" alt=""> | Shrubby sage 'La Siesta'<br>`salvia-la-siesta` | <i>Salvia microphylla 'La Siesta'</i> | rond | bladverliezend | 0.7 m (0.32-1.12) | 4 seizoenen |
| <img src="../../trees/items/salvia-officinalis-purpurascens/thumb.webp" width="48" alt=""> | Purple sage<br>`salvia-officinalis-purpurascens` | <i>Salvia officinalis 'Purpurascens'</i> | rond | wintergroen | 0.5 m (0.23-0.8) | 4 seizoenen |
| <img src="../../trees/items/salvia-sclarea/thumb.webp" width="48" alt=""> | Clary sage<br>`salvia-sclarea` | <i>Salvia sclarea</i> | zuilvormig | bladverliezend | 1 m (0.45-1.6) | 4 seizoenen |
| <img src="../../trees/items/salvia-spathacea/thumb.webp" width="48" alt=""> | Hummingbird sage<br>`salvia-spathacea` | <i>Salvia spathacea</i> | rond | bladverliezend | 0.7 m (0.32-1.12) | 4 seizoenen |
| <img src="../../trees/items/sambucus-nigra-black-lace/thumb.webp" width="48" alt=""> | Black elder 'Black Lace'<br>`sambucus-nigra-black-lace` | <i>Sambucus nigra 'Black Lace'</i> | rond | bladverliezend | 2.5 m (1.12-4) | 4 seizoenen |
| <img src="../../trees/items/silver-fir/thumb.webp" width="48" alt=""> | Zilverspar<br>`silver-fir` | <i>Abies alba</i> | kegelvormig | wintergroen | 16 m (4-40) | 4 seizoenen |
| <img src="../../trees/items/stipa-gigantea/thumb.webp" width="48" alt=""> | Giant feather grass<br>`stipa-gigantea` | <i>Stipa gigantea</i> | zuilvormig | wintergroen | 2 m (0.9-3.2) | 4 seizoenen |
| <img src="../../trees/items/stone-pine/thumb.webp" width="48" alt=""> | Parasolden<br>`stone-pine` | <i>Pinus pinea</i> | rond | wintergroen | 12 m (4-25) | 4 seizoenen |
| <img src="../../trees/items/syringa-microphylla-superba/thumb.webp" width="48" alt=""> | Littleleaf lilac<br>`syringa-microphylla-superba` | <i>Syringa microphylla 'Superba'</i> | rond | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/syringa-vulgaris/thumb.webp" width="48" alt=""> | Common lilac<br>`syringa-vulgaris` | <i>Syringa vulgaris</i> | rond | bladverliezend | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/verbascum-olympicum/thumb.webp" width="48" alt=""> | Olympian mullein<br>`verbascum-olympicum` | <i>Verbascum olympicum</i> | zuilvormig | wintergroen | 1.8 m (0.81-2.88) | 4 seizoenen |
| <img src="../../trees/items/verbascum-phlomoides-spica/thumb.webp" width="48" alt=""> | Orange mullein 'Spica'<br>`verbascum-phlomoides-spica` | <i>Verbascum phlomoides 'Spica'</i> | zuilvormig | bladverliezend | 1.5 m (0.68-2.4) | 4 seizoenen |
| <img src="../../trees/items/viburnum-rhytidophyllum/thumb.webp" width="48" alt=""> | Leatherleaf viburnum<br>`viburnum-rhytidophyllum` | <i>Viburnum rhytidophyllum</i> | rond | wintergroen | 3.5 m (1.57-5.6) | 4 seizoenen |
| <img src="../../trees/items/viburnum-tinus/thumb.webp" width="48" alt=""> | Laurustinus<br>`viburnum-tinus` | <i>Viburnum tinus</i> | rond | wintergroen | 2.5 m (1.12-4) | 4 seizoenen |
| <img src="../../trees/items/vinca-major/thumb.webp" width="48" alt=""> | Greater periwinkle<br>`vinca-major` | <i>Vinca major</i> | rond | wintergroen | 0.3 m (0.14-0.48) | 4 seizoenen |
| <img src="../../trees/items/vinca-minor/thumb.webp" width="48" alt=""> | Lesser periwinkle<br>`vinca-minor` | <i>Vinca minor</i> | rond | wintergroen | 0.25 m (0.11-0.4) | 4 seizoenen |
| <img src="../../trees/items/vitex-agnus-castus/thumb.webp" width="48" alt=""> | Chaste tree<br>`vitex-agnus-castus` | <i>Vitex agnus-castus</i> | rond | bladverliezend | 3 m (1.35-4.8) | 4 seizoenen |
| <img src="../../trees/items/vitis-vinifera/thumb.webp" width="48" alt=""> | Grapevine<br>`vitis-vinifera` | <i>Vitis vinifera</i> | zuilvormig | bladverliezend | 5 m (2.25-8) | 4 seizoenen |
| <img src="../../trees/items/water-lily/thumb.webp" width="48" alt=""> | Waterlelie<br>`water-lily` | <i>Nymphaea</i> | drijvend | bladverliezend | 0.15 m (0.08-0.3) | 4 seizoenen |
| <img src="../../trees/items/weeping-willow/thumb.webp" width="48" alt=""> | Treurwilg<br>`weeping-willow` | <i>Salix babylonica</i> | treurvorm | bladverliezend | 10 m (5-18) | 4 seizoenen |
| <img src="../../trees/items/yew/thumb.webp" width="48" alt=""> | Taxus<br>`yew` | <i>Taxus baccata</i> | zuilvormig | wintergroen | 6 m (1.5-15) | 4 seizoenen |

</details>

<details>
<summary><b>Objecten</b> (114)</summary>

|  | Id | Object | Categorie | Breedte x diepte x hoogte | Onderdelen |
|---|---|---|---|---|---|
| <img src="../../objects/items/single-bed/thumb.webp" width="48" alt=""> | `single-bed` | Eenpersoonsbed | bed | 0.96 x 2.1 x 0.9 m | 5 |
| <img src="../../objects/items/double-bed/thumb.webp" width="48" alt=""> | `double-bed` | Tweepersoonsbed | bed | 1.66 x 2.1 x 0.9 m | 6 |
| <img src="../../objects/items/blink-outdoor-4/thumb.webp" width="48" alt=""> | `blink-outdoor-4` | Blink Outdoor 4 | camera | 0.07 x 0.09 x 0.07 m | 4 |
| <img src="../../objects/items/camera-bullet/thumb.webp" width="48" alt=""> | `camera-bullet` | Bulletcamera | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/camera-dome/thumb.webp" width="48" alt=""> | `camera-dome` | Domecamera | camera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/camera-pan-tilt/thumb.webp" width="48" alt=""> | `camera-pan-tilt` | Draai-kantelcamera binnen | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-e340/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-e340` | eufy Video Doorbell E340 | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-s330/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-s330` | eufy Video Doorbell S330 | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufycam-3-s330/thumb.webp" width="48" alt=""> | `eufycam-3-s330` | eufyCam 3 (S330) | camera | 0.09 x 0.09 x 0.1 m | 4 |
| <img src="../../objects/items/ezviz-c8c/thumb.webp" width="48" alt=""> | `ezviz-c8c` | EZVIZ C8c | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/ezviz-h8c/thumb.webp" width="48" alt=""> | `ezviz-h8c` | EZVIZ H8c | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/camera-fisheye/thumb.webp" width="48" alt=""> | `camera-fisheye` | Fisheye-plafondcamera | camera | 0.12 x 0.12 x 0.05 m | 2 |
| <img src="../../objects/items/nest-cam-battery/thumb.webp" width="48" alt=""> | `nest-cam-battery` | Google Nest Cam (accu) | camera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/nest-cam-indoor-wired/thumb.webp" width="48" alt=""> | `nest-cam-indoor-wired` | Google Nest Cam Indoor (wired, 3rd gen) | camera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/reolink-duo-2/thumb.webp" width="48" alt=""> | `reolink-duo-2` | Reolink Duo 2 (WiFi / accu) | camera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2-poe` | Reolink Duo 2 PoE | camera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2v-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2v-poe` | Reolink Duo 2V PoE | camera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-poe/thumb.webp" width="48" alt=""> | `reolink-duo-poe` | Reolink Duo PoE | camera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-rlc-510a/thumb.webp" width="48" alt=""> | `reolink-rlc-510a` | Reolink RLC-510A | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-rlc-520a/thumb.webp" width="48" alt=""> | `reolink-rlc-520a` | Reolink RLC-520A | camera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/reolink-rlc-810a/thumb.webp" width="48" alt=""> | `reolink-rlc-810a` | Reolink RLC-810A | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-video-doorbell-battery/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-battery` | Reolink Video Doorbell Battery | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/reolink-video-doorbell-poe/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-poe` | Reolink Video Doorbell PoE | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-battery-doorbell-pro/thumb.webp" width="48" alt=""> | `ring-battery-doorbell-pro` | Ring Battery Doorbell Pro | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-outdoor-cam/thumb.webp" width="48" alt=""> | `ring-outdoor-cam` | Ring Outdoor Cam (Stick Up Cam) | camera | 0.07 x 0.09 x 0.08 m | 4 |
| <img src="../../objects/items/ring-spotlight-cam-plus/thumb.webp" width="48" alt=""> | `ring-spotlight-cam-plus` | Ring Spotlight Cam Plus | camera | 0.11 x 0.09 x 0.11 m | 5 |
| <img src="../../objects/items/tapo-c200/thumb.webp" width="48" alt=""> | `tapo-c200` | Tapo C200 | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/tapo-c500/thumb.webp" width="48" alt=""> | `tapo-c500` | Tapo C500 | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/camera-turret/thumb.webp" width="48" alt=""> | `camera-turret` | Turretcamera | camera | 0.12 x 0.13 x 0.12 m | 3 |
| <img src="../../objects/items/unifi-g4-bullet/thumb.webp" width="48" alt=""> | `unifi-g4-bullet` | UniFi G4 Bullet | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g4-doorbell-pro/thumb.webp" width="48" alt=""> | `unifi-g4-doorbell-pro` | UniFi G4 Doorbell Pro | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/unifi-g4-pro/thumb.webp" width="48" alt=""> | `unifi-g4-pro` | UniFi G4 Pro | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g5-bullet/thumb.webp" width="48" alt=""> | `unifi-g5-bullet` | UniFi G5 Bullet | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/video-doorbell/thumb.webp" width="48" alt=""> | `video-doorbell` | Videodeurbel | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/jack-o-lantern/thumb.webp" width="48" alt=""> | `jack-o-lantern` | Halloweenpompoen | decoratie | 0.5 x 0.51 x 0.5 m | 13 |
| <img src="../../objects/items/plant-pot/thumb.webp" width="48" alt=""> | `plant-pot` | Kamerplant | decoratie | 0.62 x 0.62 x 1.18 m | 3 |
| <img src="../../objects/items/christmas-tree/thumb.webp" width="48" alt=""> | `christmas-tree` | Kerstboom | decoratie | 1.54 x 1.5 x 2.32 m | 35 |
| <img src="../../objects/items/christmas-presents/thumb.webp" width="48" alt=""> | `christmas-presents` | Kerstcadeaus | decoratie | 0.93 x 0.72 x 0.49 m | 12 |
| <img src="../../objects/items/light-reindeer/thumb.webp" width="48" alt=""> | `light-reindeer` | Lichtgevend rendier | decoratie | 0.71 x 1.32 x 1.83 m | 15 |
| <img src="../../objects/items/easter-basket/thumb.webp" width="48" alt=""> | `easter-basket` | Mandje met paaseieren | decoratie | 0.52 x 0.5 x 0.52 m | 20 |
| <img src="../../objects/items/piano/thumb.webp" width="48" alt=""> | `piano` | Piano | decoratie | 1.5 x 0.6 x 1.25 m | 5 |
| <img src="../../objects/items/snowman/thumb.webp" width="48" alt=""> | `snowman` | Sneeuwpop | decoratie | 1.45 x 0.86 x 1.77 m | 15 |
| <img src="../../objects/items/floor-lamp/thumb.webp" width="48" alt=""> | `floor-lamp` | Staande lamp | decoratie | 0.4 x 0.4 x 1.68 m | 3 |
| <img src="../../objects/items/mirror/thumb.webp" width="48" alt=""> | `mirror` | Staande spiegel | decoratie | 0.6 x 0.67 x 1.69 m | 3 |
| <img src="../../objects/items/table-lamp/thumb.webp" width="48" alt=""> | `table-lamp` | Tafellamp | decoratie | 0.28 x 0.28 x 0.5 m | 4 |
| <img src="../../objects/items/rug/thumb.webp" width="48" alt=""> | `rug` | Vloerkleed | decoratie | 2 x 1.4 x 0.01 m | 2 |
| <img src="../../objects/items/extractor-hood/thumb.webp" width="48" alt=""> | `extractor-hood` | Afzuigkap | huishoudtoestel | 0.6 x 0.5 x 2.43 m | 3 |
| <img src="../../objects/items/american-fridge/thumb.webp" width="48" alt=""> | `american-fridge` | Amerikaanse koelkast | huishoudtoestel | 0.91 x 0.75 x 1.78 m | 10 |
| <img src="../../objects/items/monitor/thumb.webp" width="48" alt=""> | `monitor` | Beeldscherm | huishoudtoestel | 0.62 x 0.18 x 0.49 m | 4 |
| <img src="../../objects/items/computer/thumb.webp" width="48" alt=""> | `computer` | Computer | huishoudtoestel | 0.91 x 0.44 x 0.49 m | 9 |
| <img src="../../objects/items/upright-freezer/thumb.webp" width="48" alt=""> | `upright-freezer` | Diepvrieskast | huishoudtoestel | 0.6 x 0.67 x 1.85 m | 9 |
| <img src="../../objects/items/tumble-dryer/thumb.webp" width="48" alt=""> | `tumble-dryer` | Droger | huishoudtoestel | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/cooker/thumb.webp" width="48" alt=""> | `cooker` | Fornuis | huishoudtoestel | 0.6 x 0.64 x 0.95 m | 15 |
| <img src="../../objects/items/oven/thumb.webp" width="48" alt=""> | `oven` | Inbouwoven | huishoudtoestel | 0.6 x 0.6 x 0.6 m | 4 |
| <img src="../../objects/items/fridge/thumb.webp" width="48" alt=""> | `fridge` | Koelkast | huishoudtoestel | 0.6 x 0.67 x 1.85 m | 10 |
| <img src="../../objects/items/cooktop/thumb.webp" width="48" alt=""> | `cooktop` | Kookplaat | huishoudtoestel | 0.6 x 0.52 x 0.01 m | 5 |
| <img src="../../objects/items/laptop/thumb.webp" width="48" alt=""> | `laptop` | Laptop | huishoudtoestel | 0.34 x 0.29 x 0.23 m | 4 |
| <img src="../../objects/items/microwave/thumb.webp" width="48" alt=""> | `microwave` | Magnetron | huishoudtoestel | 0.48 x 0.37 x 0.28 m | 3 |
| <img src="../../objects/items/mouse/thumb.webp" width="48" alt=""> | `mouse` | Muis | huishoudtoestel | 0.06 x 0.1 x 0.04 m | 2 |
| <img src="../../objects/items/nintendo-switch/thumb.webp" width="48" alt=""> | `nintendo-switch` | Nintendo Switch | huishoudtoestel | 0.21 x 0.06 x 0.16 m | 6 |
| <img src="../../objects/items/nintendo-switch-2/thumb.webp" width="48" alt=""> | `nintendo-switch-2` | Nintendo Switch 2 | huishoudtoestel | 0.25 x 0.07 x 0.17 m | 8 |
| <img src="../../objects/items/nintendo-wii/thumb.webp" width="48" alt=""> | `nintendo-wii` | Nintendo Wii | huishoudtoestel | 0.09 x 0.21 x 0.18 m | 3 |
| <img src="../../objects/items/nintendo-wii-u/thumb.webp" width="48" alt=""> | `nintendo-wii-u` | Nintendo Wii U | huishoudtoestel | 0.27 x 0.17 x 0.05 m | 3 |
| <img src="../../objects/items/pc-tower/thumb.webp" width="48" alt=""> | `pc-tower` | Pc-kast | huishoudtoestel | 0.2 x 0.44 x 0.45 m | 3 |
| <img src="../../objects/items/playstation-4/thumb.webp" width="48" alt=""> | `playstation-4` | PlayStation 4 | huishoudtoestel | 0.28 x 0.3 x 0.06 m | 3 |
| <img src="../../objects/items/playstation-5/thumb.webp" width="48" alt=""> | `playstation-5` | PlayStation 5 | huishoudtoestel | 0.16 x 0.26 x 0.41 m | 5 |
| <img src="../../objects/items/television/thumb.webp" width="48" alt=""> | `television` | Televisie | huishoudtoestel | 1.24 x 0.22 x 0.82 m | 4 |
| <img src="../../objects/items/keyboard/thumb.webp" width="48" alt=""> | `keyboard` | Toetsenbord | huishoudtoestel | 0.44 x 0.14 x 0.03 m | 2 |
| <img src="../../objects/items/wall-tv/thumb.webp" width="48" alt=""> | `wall-tv` | Tv aan de muur | huishoudtoestel | 1.44 x 0.09 x 1.72 m | 3 |
| <img src="../../objects/items/dishwasher/thumb.webp" width="48" alt=""> | `dishwasher` | Vaatwasser | huishoudtoestel | 0.6 x 0.64 x 0.85 m | 3 |
| <img src="../../objects/items/chest-freezer-large/thumb.webp" width="48" alt=""> | `chest-freezer-large` | Vrieskist (groot) | huishoudtoestel | 1.4 x 0.71 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-small/thumb.webp" width="48" alt=""> | `chest-freezer-small` | Vrieskist (klein) | huishoudtoestel | 0.55 x 0.58 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-medium/thumb.webp" width="48" alt=""> | `chest-freezer-medium` | Vrieskist (middel) | huishoudtoestel | 0.95 x 0.61 x 0.85 m | 5 |
| <img src="../../objects/items/washing-machine/thumb.webp" width="48" alt=""> | `washing-machine` | Wasmachine | huishoudtoestel | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/wine-cooler/thumb.webp" width="48" alt=""> | `wine-cooler` | Wijnklimaatkast | huishoudtoestel | 0.6 x 0.6 x 0.85 m | 8 |
| <img src="../../objects/items/xbox-series-s/thumb.webp" width="48" alt=""> | `xbox-series-s` | Xbox Series S | huishoudtoestel | 0.07 x 0.15 x 0.28 m | 3 |
| <img src="../../objects/items/xbox-series-x/thumb.webp" width="48" alt=""> | `xbox-series-x` | Xbox Series X | huishoudtoestel | 0.15 x 0.15 x 0.31 m | 4 |
| <img src="../../objects/items/bookcase/thumb.webp" width="48" alt=""> | `bookcase` | Boekenkast | opbergruimte | 0.8 x 0.32 x 2 m | 18 |
| <img src="../../objects/items/sideboard/thumb.webp" width="48" alt=""> | `sideboard` | Dressoir | opbergruimte | 1.6 x 0.48 x 0.8 m | 13 |
| <img src="../../objects/items/kitchen-wall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-wall-cabinet` | Keukenbovenkast | opbergruimte | 0.6 x 0.38 x 2.15 m | 5 |
| <img src="../../objects/items/kitchen-tall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-tall-cabinet` | Keukenkolomkast | opbergruimte | 0.6 x 0.61 x 2.15 m | 6 |
| <img src="../../objects/items/kitchen-base-cabinet/thumb.webp" width="48" alt=""> | `kitchen-base-cabinet` | Keukenonderkast | opbergruimte | 0.6 x 0.62 x 0.9 m | 9 |
| <img src="../../objects/items/wardrobe/thumb.webp" width="48" alt=""> | `wardrobe` | Kledingkast | opbergruimte | 1.2 x 0.6 x 2.1 m | 5 |
| <img src="../../objects/items/kitchen-island/thumb.webp" width="48" alt=""> | `kitchen-island` | Kookeiland | opbergruimte | 2 x 1 x 0.94 m | 9 |
| <img src="../../objects/items/chest-of-drawers/thumb.webp" width="48" alt=""> | `chest-of-drawers` | Ladekast | opbergruimte | 0.9 x 0.48 x 0.85 m | 11 |
| <img src="../../objects/items/bedside-table/thumb.webp" width="48" alt=""> | `bedside-table` | Nachtkastje | opbergruimte | 0.45 x 0.43 x 0.54 m | 9 |
| <img src="../../objects/items/kitchen-sink-unit/thumb.webp" width="48" alt=""> | `kitchen-sink-unit` | Spoelkast | opbergruimte | 1.2 x 0.62 x 1.16 m | 11 |
| <img src="../../objects/items/tv-stand/thumb.webp" width="48" alt=""> | `tv-stand` | Tv-meubel | opbergruimte | 1.6 x 0.41 x 0.46 m | 4 |
| <img src="../../objects/items/wall-shelf/thumb.webp" width="48" alt=""> | `wall-shelf` | Wandplank | opbergruimte | 1 x 0.25 x 1.8 m | 6 |
| <img src="../../objects/items/vanity-unit/thumb.webp" width="48" alt=""> | `vanity-unit` | Badmeubel | sanitair | 0.8 x 0.5 x 2.1 m | 10 |
| <img src="../../objects/items/shower/thumb.webp" width="48" alt=""> | `shower` | Douche cabine | sanitair | 0.9 x 0.9 x 2.2 m | 6 |
| <img src="../../objects/items/bathtub/thumb.webp" width="48" alt=""> | `bathtub` | Ligbad | sanitair | 0.75 x 1.7 x 0.75 m | 4 |
| <img src="../../objects/items/toilet/thumb.webp" width="48" alt=""> | `toilet` | Toilet | sanitair | 0.36 x 0.58 x 0.82 m | 4 |
| <img src="../../objects/items/washbasin/thumb.webp" width="48" alt=""> | `washbasin` | Wastafel | sanitair | 0.56 x 0.44 x 1.04 m | 5 |
| <img src="../../objects/items/side-table/thumb.webp" width="48" alt=""> | `side-table` | Bijzettafel | tafel | 0.45 x 0.45 x 0.55 m | 3 |
| <img src="../../objects/items/desk/thumb.webp" width="48" alt=""> | `desk` | Bureau | tafel | 1.4 x 0.74 x 0.75 m | 10 |
| <img src="../../objects/items/dining-table/thumb.webp" width="48" alt=""> | `dining-table` | Eettafel | tafel | 1.6 x 0.9 x 0.76 m | 5 |
| <img src="../../objects/items/round-table/thumb.webp" width="48" alt=""> | `round-table` | Ronde tafel | tafel | 1.1 x 1.1 x 0.77 m | 3 |
| <img src="../../objects/items/coffee-table/thumb.webp" width="48" alt=""> | `coffee-table` | Salontafel | tafel | 1.1 x 0.6 x 0.42 m | 6 |
| <img src="../../objects/items/barbecue/thumb.webp" width="48" alt=""> | `barbecue` | Barbecue | tuin | 0.91 x 0.5 x 1.17 m | 9 |
| <img src="../../objects/items/sun-lounger/thumb.webp" width="48" alt=""> | `sun-lounger` | Ligbed | tuin | 0.66 x 1.86 x 0.72 m | 6 |
| <img src="../../objects/items/parasol/thumb.webp" width="48" alt=""> | `parasol` | Parasol | tuin | 2.6 x 2.6 x 2.45 m | 3 |
| <img src="../../objects/items/planter/thumb.webp" width="48" alt=""> | `planter` | Plantenbak | tuin | 1 x 0.4 x 0.68 m | 6 |
| <img src="../../objects/items/garden-chair/thumb.webp" width="48" alt=""> | `garden-chair` | Tuinstoel | tuin | 0.5 x 0.5 x 0.89 m | 8 |
| <img src="../../objects/items/garden-table/thumb.webp" width="48" alt=""> | `garden-table` | Tuintafel | tuin | 1.5 x 0.9 x 0.74 m | 5 |
| <img src="../../objects/items/bench/thumb.webp" width="48" alt=""> | `bench` | Bankje | zitmeubel | 1.4 x 0.36 x 0.47 m | 5 |
| <img src="../../objects/items/bar-stool/thumb.webp" width="48" alt=""> | `bar-stool` | Barkruk | zitmeubel | 0.42 x 0.42 x 0.76 m | 4 |
| <img src="../../objects/items/office-chair/thumb.webp" width="48" alt=""> | `office-chair` | Bureaustoel | zitmeubel | 0.64 x 0.64 x 1.1 m | 13 |
| <img src="../../objects/items/sofa-3-seats/thumb.webp" width="48" alt=""> | `sofa-3-seats` | Driezitsbank | zitmeubel | 2.1 x 0.9 x 0.58 m | 8 |
| <img src="../../objects/items/armchair/thumb.webp" width="48" alt=""> | `armchair` | Fauteuil | zitmeubel | 0.84 x 0.84 x 0.6 m | 5 |
| <img src="../../objects/items/gaming-chair/thumb.webp" width="48" alt=""> | `gaming-chair` | Gamestoel | zitmeubel | 0.68 x 0.71 x 1.34 m | 18 |
| <img src="../../objects/items/stool/thumb.webp" width="48" alt=""> | `stool` | Kruk | zitmeubel | 0.34 x 0.34 x 0.46 m | 5 |
| <img src="../../objects/items/chair/thumb.webp" width="48" alt=""> | `chair` | Stoel | zitmeubel | 0.42 x 0.42 x 0.9 m | 7 |
| <img src="../../objects/items/sofa-2-seats/thumb.webp" width="48" alt=""> | `sofa-2-seats` | Tweezitsbank | zitmeubel | 1.5 x 0.9 x 0.58 m | 7 |

</details>

<details>
<summary><b>Vissen</b> (3)</summary>

|  | Id | Vis | Wetenschappelijke naam | Lengte | Variëteiten |
|---|---|---|---|---|---|
| <img src="../../pond_fish/items/comet/thumb.webp" width="48" alt=""> | `comet` | Komeetgoudvis | <i>Carassius auratus 'Comet'</i> | 0.18 m (0.07-0.3) | orange, sarasa, yellow, white, shubunkin |
| <img src="../../pond_fish/items/goldfish/thumb.webp" width="48" alt=""> | `goldfish` | Gewone goudvis | <i>Carassius auratus</i> | 0.25 m (0.08-0.4) | orange, sarasa, yellow, white, red-cap, black |
| <img src="../../pond_fish/items/koi/thumb.webp" width="48" alt=""> | `koi` | Koikarper | <i>Cyprinus rubrofuscus</i> | 0.5 m (0.15-0.9) | kohaku, sanke, showa, tancho, benigoi, yamabuki-ogon, platinum-ogon, kigoi, chagoi, asagi, karasugoi |

</details>

<details>
<summary><b>Paden</b> (19)</summary>

|  | Pad | Soort | Opbouw | Breedte |
|---|---|---|---|---|
| <img src="../../paths/items/sleepers/thumb.webp" width="48" alt=""> | Bielzen<br>`sleepers` | module | tegel | 1.2 m (0.5-3) |
| <img src="../../paths/items/log-rounds/thumb.webp" width="48" alt=""> | Boomschijven<br>`log-rounds` | module | rond | 0.7 m (0.3-2) |
| <img src="../../paths/items/stone-slabs/thumb.webp" width="48" alt=""> | Losse tegels<br>`stone-slabs` | module | tegel, steen | 0.6 m (0.4-2.5) |
| <img src="../../paths/items/stepping-stones/thumb.webp" width="48" alt=""> | Stapstenen<br>`stepping-stones` | module | rond, halvemaan | 0.5 m (0.3-1.2) |
| <img src="../../paths/items/asphalt/thumb.webp" width="48" alt=""> | Asfalt<br>`asphalt` | oppervlak | doorlopend | 3 m (0.8-12) |
| <img src="../../paths/items/brick/thumb.webp" width="48" alt=""> | Baksteenbestrating<br>`brick` | oppervlak | gelegde elementen | 1.6 m (0.5-8) |
| <img src="../../paths/items/concrete/thumb.webp" width="48" alt=""> | Beton<br>`concrete` | oppervlak | gelegde elementen | 3 m (0.6-12) |
| <img src="../../paths/items/bark/thumb.webp" width="48" alt=""> | Boomschors<br>`bark` | oppervlak | doorlopend | 1.2 m (0.4-5) |
| <img src="../../paths/items/slate/thumb.webp" width="48" alt=""> | Gebroken leisteen<br>`slate` | oppervlak | doorlopend | 1.2 m (0.4-6) |
| <img src="../../paths/items/tracks/thumb.webp" width="48" alt=""> | Graspad<br>`tracks` | oppervlak | rijsporen | 3 m (1.2-10) |
| <img src="../../paths/items/gravel/thumb.webp" width="48" alt=""> | Grind<br>`gravel` | oppervlak | doorlopend | 3 m (0.5-12) |
| <img src="../../paths/items/slabs/thumb.webp" width="48" alt=""> | Grootformaat tegels<br>`slabs` | oppervlak | gelegde elementen | 1.4 m (0.6-8) |
| <img src="../../paths/items/hoggin/thumb.webp" width="48" alt=""> | Halfverharding<br>`hoggin` | oppervlak | doorlopend | 2 m (0.6-10) |
| <img src="../../paths/items/exotic-decking/thumb.webp" width="48" alt=""> | Hardhouten vlonder<br>`exotic-decking` | oppervlak | gelegde elementen | 1.4 m (0.6-6) |
| <img src="../../paths/items/decking/thumb.webp" width="48" alt=""> | Houten vlonder<br>`decking` | oppervlak | gelegde elementen | 1.4 m (0.6-6) |
| <img src="../../paths/items/pavers/thumb.webp" width="48" alt=""> | Klinkers<br>`pavers` | oppervlak | gelegde elementen | 3 m (0.6-12) |
| <img src="../../paths/items/dirt/thumb.webp" width="48" alt=""> | Onverhard pad<br>`dirt` | oppervlak | doorlopend | 3 m (0.6-12) |
| <img src="../../paths/items/cobbles/thumb.webp" width="48" alt=""> | Oude kasseien<br>`cobbles` | oppervlak | gelegde elementen | 2.5 m (0.6-10) |
| <img src="../../paths/items/pebbles/thumb.webp" width="48" alt=""> | Rolkeien<br>`pebbles` | oppervlak | doorlopend | 1.2 m (0.4-6) |

</details>

<details>
<summary><b>Terrassen</b> (12)</summary>

|  | Terras | Opbouw | Dikte |
|---|---|---|---|
| <img src="../../terraces/items/beige-tiles/thumb.webp" width="48" alt=""> | Beige tegels<br>`beige-tiles` | elementen van 0.45 x 0.45 m | 0.03 m |
| <img src="../../terraces/items/block-paving/thumb.webp" width="48" alt=""> | Betonklinkers<br>`block-paving` | elementen van 0.2 x 0.1 m | 0.06 m |
| <img src="../../terraces/items/composite-decking/thumb.webp" width="48" alt=""> | Composiet vlonderplanken<br>`composite-decking` | elementen van 2.4 x 0.15 m | 0.1 m |
| <img src="../../terraces/items/concrete-slab/thumb.webp" width="48" alt=""> | Betonplaat<br>`concrete-slab` | elementen van 3 x 3 m | 0.05 m |
| <img src="../../terraces/items/crazy-paving/thumb.webp" width="48" alt=""> | Flagstones<br>`crazy-paving` | elementen van 0.55 x 0.45 m, ongelijk | 0.05 m |
| <img src="../../terraces/items/exotic-decking/thumb.webp" width="48" alt=""> | Hardhouten vlonderplanken<br>`exotic-decking` | elementen van 2.4 x 0.12 m | 0.12 m |
| <img src="../../terraces/items/painted/thumb.webp" width="48" alt=""> | Effen kleur<br>`painted` | doorlopend | 0.04 m |
| <img src="../../terraces/items/porcelain-tiles/thumb.webp" width="48" alt=""> | Keramische tegels<br>`porcelain-tiles` | elementen van 0.6 x 0.6 m | 0.03 m |
| <img src="../../terraces/items/slate-tiles/thumb.webp" width="48" alt=""> | Leisteen tegels<br>`slate-tiles` | elementen van 0.8 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/terracotta-tiles/thumb.webp" width="48" alt=""> | Terracotta tegels<br>`terracotta-tiles` | elementen van 0.2 x 0.2 m | 0.03 m |
| <img src="../../terraces/items/travertine/thumb.webp" width="48" alt=""> | Travertin tegels<br>`travertine` | elementen van 0.6 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/wood-decking/thumb.webp" width="48" alt=""> | Houten vlonderplanken<br>`wood-decking` | elementen van 2.4 x 0.15 m | 0.12 m |

</details>

<details>
<summary><b>Muren</b> (13)</summary>

|  | Muur | Opbouw | Afdekking |
|---|---|---|---|
| <img src="../../walls/items/brick/thumb.webp" width="48" alt=""> | Baksteen<br>`brick` | elementen van 0.22 x 0.07 m | ja |
| <img src="../../walls/items/concrete-block/thumb.webp" width="48" alt=""> | Betonblokken<br>`concrete-block` | elementen van 0.5 x 0.2 m |  |
| <img src="../../walls/items/corten/thumb.webp" width="48" alt=""> | Cortenstaal<br>`corten` | doorlopend |  |
| <img src="../../walls/items/cut-stone/thumb.webp" width="48" alt=""> | Natuursteenblokken<br>`cut-stone` | elementen van 0.6 x 0.3 m | ja |
| <img src="../../walls/items/dry-stone/thumb.webp" width="48" alt=""> | Stapelmuur<br>`dry-stone` | elementen van 0.34 x 0.14 m, ongelijk |  |
| <img src="../../walls/items/gabion/thumb.webp" width="48" alt=""> | Schanskorven<br>`gabion` | elementen van 0.16 x 0.12 m, ongelijk |  |
| <img src="../../walls/items/irregular-stone/thumb.webp" width="48" alt=""> | Onregelmatige stapelmuur<br>`irregular-stone` | onregelmatige stenen, ongeveer 0.3 x 0.2 m |  |
| <img src="../../walls/items/irregular-stone-mortar/thumb.webp" width="48" alt=""> | Onregelmatige steen, gevoegd<br>`irregular-stone-mortar` | onregelmatige stenen, ongeveer 0.3 x 0.2 m | ja |
| <img src="../../walls/items/render/thumb.webp" width="48" alt=""> | Gladde pleister<br>`render` | doorlopend | ja |
| <img src="../../walls/items/roughcast/thumb.webp" width="48" alt=""> | Grove pleister<br>`roughcast` | doorlopend | ja |
| <img src="../../walls/items/rubble-stone/thumb.webp" width="48" alt=""> | Breuksteen<br>`rubble-stone` | elementen van 0.3 x 0.2 m, ongelijk | ja |
| <img src="../../walls/items/shuttered-concrete/thumb.webp" width="48" alt=""> | Bekistingsbeton<br>`shuttered-concrete` | elementen van 2.4 x 0.6 m |  |
| <img src="../../walls/items/timber-sleepers/thumb.webp" width="48" alt=""> | Houten bielzen<br>`timber-sleepers` | elementen van 2.4 x 0.2 m |  |

</details>

<details>
<summary><b>Muurafdekkingen</b> (9)</summary>

|  | Afdekking | Opbouw | Hoogte | Overstek | Omgezette randen |
|---|---|---|---|---|---|
| <img src="../../copings/items/aluminium/thumb.webp" width="48" alt=""> | Aluminium muurafdekker<br>`aluminium` | doorlopend | 0.01 m | 0.03 m | 0.05 m |
| <img src="../../copings/items/brick/thumb.webp" width="48" alt=""> | Baksteen rollaag<br>`brick` | elementen van 0.07 x 0.6 m | 0.07 m | 0.01 m |  |
| <img src="../../copings/items/concrete/thumb.webp" width="48" alt=""> | Betonnen muurafdekker<br>`concrete` | elementen van 1 x 1 m | 0.06 m | 0.04 m |  |
| <img src="../../copings/items/corten/thumb.webp" width="48" alt=""> | Cortenstalen muurafdekker<br>`corten` | doorlopend | 0.01 m | 0.02 m | 0.05 m |
| <img src="../../copings/items/flat-stone/thumb.webp" width="48" alt=""> | Natuursteenplaten<br>`flat-stone` | elementen van 0.6 x 0.6 m | 0.05 m | 0.03 m |  |
| <img src="../../copings/items/slate/thumb.webp" width="48" alt=""> | Leisteen<br>`slate` | elementen van 0.4 x 0.6 m | 0.02 m | 0.03 m |  |
| <img src="../../copings/items/terracotta/thumb.webp" width="48" alt=""> | Terracotta pannen<br>`terracotta` | elementen van 0.2 x 0.6 m | 0.04 m | 0.05 m |  |
| <img src="../../copings/items/timber/thumb.webp" width="48" alt=""> | Houten plank<br>`timber` | elementen van 2.4 x 0.6 m | 0.04 m | 0.02 m |  |
| <img src="../../copings/items/zinc/thumb.webp" width="48" alt=""> | Zinken muurafdekker<br>`zinc` | doorlopend | 0.01 m | 0.02 m | 0.04 m |

</details>

<details>
<summary><b>Omheiningen</b> (21)</summary>

|  | Omheining | Familie | Hoogte | Dikte | Palen | Afdekking |
|---|---|---|---|---|---|---|
| <img src="../../fences/items/wall_brick/thumb.webp" width="48" alt=""> | Bakstenen muur<br>`wall_brick` | dicht | 1.2 m (0.3-3) | 0.22 m |  | ja |
| <img src="../../fences/items/composite/thumb.webp" width="48" alt=""> | Composiet latten<br>`composite` | dicht | 1.8 m (0.5-3) | 0.04 m | ja |  |
| <img src="../../fences/items/gabion/thumb.webp" width="48" alt=""> | Gabions<br>`gabion` | dicht | 1 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/wood/thumb.webp" width="48" alt=""> | Hout<br>`wood` | dicht | 1.8 m (0.5-3) | 0.04 m | ja |  |
| <img src="../../fences/items/wall/thumb.webp" width="48" alt=""> | Muur<br>`wall` | dicht | 1.2 m (0.3-3) | 0.2 m |  | ja |
| <img src="../../fences/items/reed/thumb.webp" width="48" alt=""> | Rieten scherm<br>`reed` | dicht | 1.5 m (0.5-3) | 0.02 m | ja |  |
| <img src="../../fences/items/wall_stone/thumb.webp" width="48" alt=""> | Stenen muur<br>`wall_stone` | dicht | 1.2 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/mesh/thumb.webp" width="48" alt=""> | Gaas<br>`mesh` | doorkijk (gaas) | 1.5 m (0.5-3) | 0 m | ja |  |
| <img src="../../fences/items/panel/thumb.webp" width="48" alt=""> | Stijve panelen<br>`panel` | doorkijk (rooster) | 1.2 m (0.5-3) | 0 m | ja |  |
| <img src="../../fences/items/picket/thumb.webp" width="48" alt=""> | Lattenhek<br>`picket` | doorkijk (spijlen) | 1 m (0.4-2) | 0 m | ja |  |
| <img src="../../fences/items/iron/thumb.webp" width="48" alt=""> | Smeedijzer<br>`iron` | doorkijk (spijlen) | 1.5 m (0.5-3) | 0 m | ja |  |
| <img src="../../fences/items/hedge_bamboo/thumb.webp" width="48" alt=""> | Bamboehaag<br>`hedge_bamboo` | haag | 2.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_box/thumb.webp" width="48" alt=""> | Buxushaag<br>`hedge_box` | haag | 0.6 m (0.3-4) | 0.4 m |  |  |
| <img src="../../fences/items/hedge_wild/thumb.webp" width="48" alt=""> | Gemengde landschapshaag<br>`hedge_wild` | haag | 1.6 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge/thumb.webp" width="48" alt=""> | Haag<br>`hedge` | haag | 1.8 m (0.3-4) | 0.6 m |  |  |
| <img src="../../fences/items/hedge_hornbeam/thumb.webp" width="48" alt=""> | Haagbeukhaag<br>`hedge_hornbeam` | haag | 1.8 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_laurel/thumb.webp" width="48" alt=""> | Laurierhaag<br>`hedge_laurel` | haag | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_leyland/thumb.webp" width="48" alt=""> | Leylandcipres-haag<br>`hedge_leyland` | haag | 2.5 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_privet/thumb.webp" width="48" alt=""> | Liguster-haag<br>`hedge_privet` | haag | 1.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_photinia/thumb.webp" width="48" alt=""> | Photinia-haag<br>`hedge_photinia` | haag | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_thuja/thumb.webp" width="48" alt=""> | Thuja-haag<br>`hedge_thuja` | haag | 2 m (0.3-4) | 0.8 m |  |  |

</details>

<details>
<summary><b>Sproeiers</b> (11)</summary>

| Sproeier | Merk | Straal | Bereik | Sector |
|---|---|---|---|---|
| MP Rotator MP1000<br>`hunter-mp1000` | Hunter | rotator | 4 m (2.5-4.5) | 90-360° |
| MP Rotator MP2000<br>`hunter-mp2000` | Hunter | rotator | 5.5 m (4-6.4) | 90-360° |
| MP Rotator MP3000<br>`hunter-mp3000` | Hunter | rotator | 8.5 m (6.7-9.1) | 90-360° |
| Pro-Spray PSU-04-10A<br>`hunter-psu-04-10a` | Hunter | sproeikop | 3 m (2.3-3) | 1-360° |
| Pro-Spray PSU-04-12A<br>`hunter-psu-04-12a` | Hunter | sproeikop | 3.7 m (2.8-3.7) | 1-360° |
| Pro-Spray PSU-04-15A<br>`hunter-psu-04-15a` | Hunter | sproeikop | 4.6 m (3.4-4.6) | 1-360° |
| Pro-Spray PSU-04-17A<br>`hunter-psu-04-17a` | Hunter | sproeikop | 5.2 m (3.9-5.2) | 1-360° |
| Pro-Spray PSU-04-8A<br>`hunter-psu-04-8a` | Hunter | sproeikop | 2.4 m (1.8-2.4) | 1-360° |
| PGJ-04<br>`hunter-pgj-04` | Hunter | turbine | 9 m (4.3-11.6) | 40-360° |
| PGP Ultra<br>`hunter-pgp-ultra` | Hunter | turbine | 11 m (4.9-14) | 50-360° |
| SRM-04<br>`hunter-srm-04` | Hunter | turbine | 8.5 m (4-10.7) | 40-360° |

</details>

<details>
<summary><b>Armaturen</b> (8)</summary>

| Armatuur | Merk | Soort | Hoogte | Kop | Lichtbundel |
|---|---|---|---|---|---|
| Spike spot<br>`stake` |  | grondspies | 0.35 m | 0.09 m | omhoog |
| Recessed spot<br>`recessed` |  | inbouw | 0.02 m | 0.12 m | omhoog |
| Lamp post<br>`lamppost` |  | lantaarnpaal | 3 m | 0.26 m | omlaag |
| Bollard<br>`bollard` |  | poller | 0.7 m | 0.12 m | omlaag |
| Spot<br>`spot` |  | spot | 0.1 m | 0.1 m | omhoog |
| Wall light<br>`wall` |  | wandlamp | 0.14 m | 0.12 m | omhoog |
| Hue Lily<br>`hue-lily` | Philips Hue | grondspies | 0.4 m | 0.08 m | omhoog |
| Hue Calla<br>`hue-calla` | Philips Hue | poller | 0.77 m | 0.11 m | omlaag |

</details>

<details>
<summary><b>Zonnepanelen</b> (8)</summary>

| Module | Merk | Afmetingen | Vermogen | Rendement |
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
<summary><b>Voertuigen</b> (7)</summary>

| Silhouet | Afmetingen | Wielbasis | Dak |
|---|---|---|---|
| Cabriolet<br>`convertible` | 4.7 × 1.85 × 1.38 m | 2.85 m | softtop |
| Coupé<br>`coupe` | 4.7 × 1.85 × 1.38 m | 2.85 m | vast |
| Hatchback<br>`hatchback` | 4.32 × 1.8 × 1.45 m | 2.67 m | vast |
| Sedan<br>`sedan` | 4.75 × 1.83 × 1.44 m | 2.85 m | vast |
| Stadsauto<br>`city-car` | 3.85 × 1.73 × 1.5 m | 2.5 m | vast |
| Stationwagen<br>`estate` | 4.75 × 1.83 × 1.46 m | 2.85 m | vast |
| SUV<br>`suv` | 4.72 × 1.89 × 1.68 m | 2.86 m | vast |

</details>

<details>
<summary><b>Materialen</b> (20)</summary>

|  | Materiaal | Familie | Afwerking |
|---|---|---|---|
| <img src="../../materials/items/oak-boards/thumb.webp" width="48" alt=""> | Eiken planken<br>`oak-boards` | hout | mat |
| <img src="../../materials/items/pine/thumb.webp" width="48" alt=""> | Grenen<br>`pine` | hout | mat |
| <img src="../../materials/items/light-oak/thumb.webp" width="48" alt=""> | Licht eiken<br>`light-oak` | hout | mat |
| <img src="../../materials/items/walnut/thumb.webp" width="48" alt=""> | Notenhout<br>`walnut` | hout | mat |
| <img src="../../materials/items/rattan/thumb.webp" width="48" alt=""> | Rotan<br>`rattan` | hout | mat |
| <img src="../../materials/items/white-ceramic/thumb.webp" width="48" alt=""> | Wit keramiek<br>`white-ceramic` | keramiek | glanzend |
| <img src="../../materials/items/white-plastic/thumb.webp" width="48" alt=""> | Wit kunststof<br>`white-plastic` | kunststof | zijdeglans |
| <img src="../../materials/items/cognac-leather/thumb.webp" width="48" alt=""> | Cognac leer<br>`cognac-leather` | leer | zijdeglans |
| <img src="../../materials/items/black-leather/thumb.webp" width="48" alt=""> | Zwart leer<br>`black-leather` | leer | zijdeglans |
| <img src="../../materials/items/brushed-steel/thumb.webp" width="48" alt=""> | Geborsteld staal<br>`brushed-steel` | metaal | zijdeglans, metallic |
| <img src="../../materials/items/black-metal/thumb.webp" width="48" alt=""> | Mat zwart metaal<br>`black-metal` | metaal | mat, metallic |
| <img src="../../materials/items/brass/thumb.webp" width="48" alt=""> | Messing<br>`brass` | metaal | glanzend, metallic |
| <img src="../../materials/items/white-marble/thumb.webp" width="48" alt=""> | Wit marmer<br>`white-marble` | steen | glanzend |
| <img src="../../materials/items/black-granite/thumb.webp" width="48" alt=""> | Zwart graniet<br>`black-granite` | steen | glanzend |
| <img src="../../materials/items/beige-linen/thumb.webp" width="48" alt=""> | Beige linnen<br>`beige-linen` | stof | mat |
| <img src="../../materials/items/blue-velvet/thumb.webp" width="48" alt=""> | Blauw fluweel<br>`blue-velvet` | stof | mat |
| <img src="../../materials/items/grey-fabric/thumb.webp" width="48" alt=""> | Grijze stof<br>`grey-fabric` | stof | mat |
| <img src="../../materials/items/green-velvet/thumb.webp" width="48" alt=""> | Groen fluweel<br>`green-velvet` | stof | mat |
| <img src="../../materials/items/white-lacquer/thumb.webp" width="48" alt=""> | Wit gelakt<br>`white-lacquer` | verf | glanzend |
| <img src="../../materials/items/black-lacquer/thumb.webp" width="48" alt=""> | Zwart gelakt<br>`black-lacquer` | verf | glanzend |

</details>

<!-- catalog:end -->

## Ontwikkeling

```
pip install -r requirements.txt
pre-commit install                       # same checks as the CI, before each commit
python scripts/validate.py               # schemas and rules
python scripts/render_previews.py        # pictures of the entries that have none
pytest --cov=scripts --cov=client --cov-fail-under=100
```

## Licentie

Catalogusgegevens en afbeeldingen: CC BY 4.0. Scripts en schema's: MIT. Zie
[LICENSE.md](../../LICENSE.md).
