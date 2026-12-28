# house-catalog
> <a href="https://elwinmage.github.io/elwintech/de/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Teil von [**ElwinTech**](https://elwinmage.github.io/elwintech/de/) — das ganze Haus in Home Assistant, mit seiner animierten 3D-Ansicht: Gebäude, Wasser, Aquarium, Wartung und Infrastruktur.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/house-catalog.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/house-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/house-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/blob/main/LICENSE.md)

**Verfügbare Sprachen:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](../pt/README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](../it/README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](../nl/README.nl.md)

<p align="center">
<img src="../../trees/items/cherry-tree/image.webp" width="150" alt="">
<img src="../../pond_fish/items/koi/image.webp" width="150" alt="">
<img src="../../paths/items/stepping-stones/image.webp" width="150" alt="">
<img src="../../walls/items/dry-stone/image.webp" width="150" alt="">
<img src="../../fences/items/hedge/image.webp" width="150" alt="">
</p>

Datenkatalog der [Hausansicht](https://github.com/Elwinmage/ha-house-view-component)
für Home Assistant: die Bäume und Objekte, die sie um das Haus herum und im Haus
zeichnet, die Fische ihrer Teiche, woraus ihre Wege, Terrassen und niedrigen Mauern
bestehen und womit sie abgedeckt sind, ihre Zaunarten, die Regner ihrer
Bewässerungskreise und die Silhouetten der davor geparkten Autos. Eine Baumart, ein Möbelstück, ein Fisch, eine Wegart, ein
Terrassenbelag, eine Mauerverblendung, eine Mauerabdeckung, ein Zaun, ein
Regnermodell oder eine Autosilhouette kommt per Pull Request hier hinzu, nicht mit einer neuen Version der
Integration oder der Karte.

| Abschnitt | Inhalt | Heruntergeladen von | Angezeigt von |
|---|---|---|---|
| `trees` | Bäume, Sträucher und Wasserpflanzen (Seerose, Lotos): eine einfache Form und bis zu vier Darstellungen, eine je Jahreszeit | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `objects` | Möbel, Haushaltsgeräte (Kühl- und Gefriergeräte, deren Tür sich öffnet) und Objekte für draußen sowie die Kameras mit ihrem Bildwinkel, aus wenigen einfachen Körpern | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `pond_fish` | Teichfische: ein Körper, seine Flossen und seine Farbvarianten | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `paths` | woraus eine Zufahrt oder ein Gartenweg besteht: eine Fläche oder nacheinander gesetzte Module | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `terraces` | womit eine Terrasse, ein Innenhof oder ein Holzdeck belegt ist: Dielen, Fliesen, Stein, Beton | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `walls` | womit eine niedrige Mauer oder eine Stützmauer verblendet ist: Putz, Stein, Ziegel, und ihre Abdeckung | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `copings` | was eine niedrige Mauer abdeckt, unabhängig von ihrer Verblendung: Steinplatten, hochkant gestellte Ziegel, Dachziegel, ein gekantetes Blech | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `fences` | Zaunarten: Höhe, Dicke, Pfosten, durchsichtig oder blickdicht, Hecken | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `sprinklers` | Modelle von Rasenregnern: was sie ausbringen, wie weit sie reichen, welchen Sektor sie abdecken | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `vehicles` | Silhouetten von Autos: ein paar Längen und die Aufteilung der Karosserie in Motorhaube, Scheiben, Dach und Heck | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `materials` | womit die Teile eines platzierten Möbels überzogen werden können: Hölzer, Stoffe, Leder, Steine, Metalle, aus wenigen Zahlen gemalt | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |

Der Katalog folgt den Konventionen von
[reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog): ein Ordner je
Eintrag, JSON-Schemas, ein Release je Abschnitt und dasselbe Release-Format, sodass der
[Katalog-Editor](https://github.com/Elwinmage/catalog-editor) und der Katalog-Client
seine Abschnitte wie alle anderen behandeln, sobald sie ihnen bekannt gemacht wurden.
Siehe [doc/consumers.md](../../doc/consumers.md).

Einträge sind **reine Daten**: kein 3D-Modell, keine Textur. Ein Baum besteht aus ein
paar Zahlen und Farben, ein Objekt aus einer Liste von Quadern, Zylindern, Kugeln und
Kegeln; die Karte zeichnet sie selbst, in ihrem eigenen Stil, und ein ganzer Abschnitt
ist nur wenige Kilobyte groß. Siehe [doc/format.md](../../doc/format.md).

## Aufbau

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

Der Name eines Ordners ist die ID des Eintrags. IDs sind **stabil**: Hausansichten
verweisen auf sie, ein Eintrag wird daher nie umbenannt, nur entfernt.

## Bäume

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

- `shape`: `round` (eine Krone aus Laubbüscheln: Eiche, Birke, Obstbäume, ein Strauch),
  `conical` (gestapelte Kegel, bis ganz nach unten verjüngt: Fichte, Tanne), `columnar`
  (eine Laubsäule bis zum Boden, oben abgerundet: Eibe, Zypresse, Thuja), `weeping`
  (eine niedrige Kuppel, von der Vorhänge aus Zweigen herabhängen: Trauerweide) oder
  `palm` (ein kahler Stamm und ein Schopf aus Wedeln: Dattelpalme, Kokospalme).
- Maße sind in Metern angegeben, für einen Baum mit der Standardhöhe (`height`); die
  Karte skaliert den ganzen Baum auf die beim Setzen gewählte Höhe, zwischen `min` und
  `max`.
- `seasons`: bis zu vier Darstellungen. `summer` ist Pflicht; eine fehlende Jahreszeit
  wird wie der Sommer gezeichnet (für die meisten Immergrünen ausreichend). Jede gibt
  die Farbe des Laubs (`foliage`) an, seine Dichte (`density`: 1 füllt die Krone, 0
  lässt kahle Äste) und optional Blüten (`flowers`), Früchte (`fruits`) und gefallene
  Blätter oder Blütenblätter (`fallen`), jeweils mit einer Farbe und einer Menge. Die
  Karte blendet von einer Jahreszeit zur nächsten über.
- `varieties`: Farben, in denen es einen Baum gibt, beim Pflanzen gewählt: Jede hat
  eine `id`, einen `name` und die Farbe ihrer Blüten (`flowers`) und/oder Früchte
  (`fruits`) (ein roter, gelber oder grüner Apfel). Ohne Auswahl gelten die Farben von
  `seasons`.
- `evergreen`: behält sein Laub im Winter. Ein laubabwerfender Baum sollte seine vier
  Jahreszeiten angeben.
- `keywords`: Wörter, die den Baum in einem Sweet-Home-3D-Plan benennen, damit eine
  Pflanze des Plans mit ihm gezeichnet wird.

## Objekte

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

- Ein Objekt steht auf dem Boden, **mittig auf seiner Grundfläche**, mit der Vorderseite
  nach +z; x ist die Breite, y die Höhe, z die Tiefe, in Metern.
- `parts`: `box`, `cylinder`, `sphere` oder `cone`, jeweils mit seinen drei Maßen, der
  Position seines Mittelpunkts (`x`, `z`), der Höhe seiner Unterseite (`elevation`) und
  optionalen Drehungen (`yaw`, `pitch`, `roll`, in Grad).
- `tint`: Das Teil übernimmt die Farbe, die beim Platzieren für das Objekt gewählt
  wurde (zum Beispiel die Farbe eines Möbelstücks aus dem Plan).
- Die Größe eines Objekts ergibt sich aus seinen Teilen; sie wird nicht doppelt
  angegeben.

## Fische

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

- Die Karte zeichnet den Fisch selbst, meist von oben gesehen: Die Maße in `body` sind
  Anteile der Länge `length` (in Metern, von der Schnauze bis zum Schwanz).
- `varieties`: die Farbe des Körpers (`base`), optional der Flanken (`belly`) und der
  Flossen, metallische Schuppen (`metallic`) und Flecken (`patches`: Farbe, bedeckter
  Anteil des Rückens, Größe, Lage). Jeder Fisch eines Teichs erhält aus seiner Variante
  ein eigenes Farbkleid; ein Teich kann auch eigene Farben vorgeben.
- `swim`: Reisegeschwindigkeit, die in warmem Wasser gehaltene Tiefe, Schwarmverhalten.

## Wege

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

- Ein Weg wird entlang einer Mittellinie verlegt und ist `width` Meter breit; `draft`
  ist die Farbe, in der er auf dem Overlay des Editors gezeichnet wird.
- `kind: surface` ist ein durchgehender Streifen. Seine Textur wird allein aus Zahlen
  gemalt -- Grundfarbe, `grain`, `speckles` (farbige Körner; `stretch` macht aus einem
  Kiesel ein Rindenstück oder einen Schiefersplitter), `joints` (die Elemente einer
  verlegten Fläche: Pflastersteine, Platten, Dielen) und `wheels` (zwei ausgefahrene
  Spuren in einem Grasweg) --, sodass eine hier hinzugefügte Fläche keine einzige
  Codezeile in der Karte braucht.
- `kind: module` setzt Elemente nacheinander, dazwischen ist der Boden zu sehen:
  `shapes` (`round`, `half-moon`, `slab`, `oval`, `stone`), `size` längs und dann quer,
  `thickness`, `gap` und die Farben `colors`, aus denen sie gewählt werden. `vary` gibt
  an, wie stark sie sich voneinander unterscheiden, damit keine zwei ganz gleich sind.
- Trittsteine, Gartenschwellen und Holzscheiben sind dieselbe `module`-Familie mit
  anderen Zahlen: Eine Schwelle ist eine lange `slab`, eine Holzscheibe ein dickes
  `round`.

## Terrassen, Mauern, Mauerabdeckungen und Zäune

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

Diese Abschnitte teilen sich eine `surface`: die gemalte Textur der `surface` eines
Wegs, ohne die Fahrspuren, und mit `vary` in ihren `joints` für Elemente ungleicher
Länge (die Steine eines lagerhaften Bruchsteinmauerwerks). Mit `"pattern": "irregular"`
haben die Fugen gar keine Reihen mehr: Steine ungleicher Form und Größe, ineinandergefügt,
einige davon in anderen Farbtönen (`tints`), jeder um sein `relief` gewölbt (eine Mauer
aus Steinen, wie sie anfallen, ein Polygonalpflaster). `draft` ist die Farbe des
Eintrags auf dem Overlay des Editors.

- Eine **Terrasse** (`terraces`) wird flach über den Umriss gelegt, den der Benutzer
  zeichnet, der Boden darunter wird eingeebnet: `thickness` gibt an, wie weit sie über
  diesen Boden hinausragt, und die Reihen der `surface` verlaufen quer zur
  Verlegerichtung, die der Benutzer ihr gibt, sodass die Dielen eines Decks dieser
  Richtung folgen.
- Eine **Mauer** (`walls`) ist die Verblendung einer niedrigen Mauer oder einer
  Stützmauer. Die `surface` ist auf ihren senkrechten Flächen zu sehen, eine Reihe ist
  eine Steinlage: `cell` gibt zuerst die Höhe eines Steins an, dann seine Länge.
  `coping` deckt sie ab (`color`, `height`, `overhang`).
- Eine **Mauerabdeckung** (`copings`) ist das, womit der Benutzer eine Mauer anstelle
  der Abdeckung ihrer Verblendung abdeckt, oder auf einer Verblendung, die keine hat:
  `surface`, `height` über der Mauerkrone, `overhang` auf jeder Seite und `drop`, wie
  weit ihre Ränder über die Flächen herabreichen (ein gekantetes Blech). Eine Reihe
  ihrer `surface` verläuft entlang der Mauer: `cell` gibt zuerst die Tiefe einer Reihe
  quer zur Mauer an -- tiefer als die Abdeckung breit ist, wenn ein einziges Element
  quer liegt, ein hochkant gestellter Ziegel oder eine Platte --, dann die Länge eines
  Elements entlang der Mauer. Sie hat kein `draft`: Sie wird nicht auf dem Overlay
  gezeichnet.
- Ein **Zaun** (`fences`) ist eine Zaunart, eine je Seite eines Grundstücks: `height`
  (die übliche Höhe und die angebotenen Grenzen), `thickness` (0 für eine Fläche ohne
  Dicke), `surface` und `posts` (`color`, `spacing`, `size`). `open` macht ihn
  durchsichtig -- `pattern` `mesh` (Maschendraht in Rauten), `grid` (geschweißte
  Gittermatte) oder `bars` (Stäbe zwischen zwei Riegeln), `pitch` zwischen zwei Drähten
  und `fill`, der Anteil der Fläche, den sie bedecken -- und `foliage` macht ihn zu
  einer Hecke mit unregelmäßiger Oberkante. Die `draft`-Farben der Zäune sind alle
  verschieden: Sie unterscheiden die Seiten eines Zauns, während er bearbeitet wird.

## Bilder

`scripts/render_previews.py` zeichnet `image.webp` und `thumb.webp` aus dem Deskriptor,
mit derselben Lesart des Formats wie die Karte: Das Bild eines Baums zeigt seine vier
Jahreszeiten (Frühling, Sommer / Herbst, Winter), das eines Fischs jede Variante, von
oben gesehen, und das eines Wegs ein Stück davon senkrecht von oben, in seinem
tatsächlichen Maßstab. Eine Terrasse ist ein Quadrat davon von oben gesehen, eine Mauer
ein Stück von vorn mit ihrer Abdeckung, und ein Zaun ein Abschnitt in seiner üblichen
Höhe, mit seinen Pfosten. Ein eigenes Foto oder eine eigene Zeichnung kann sie ersetzen.

## Kataloginhalt

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Bäume</b> (114)</summary>

|  | Baum | Botanischer Name | Form | Laub | Höhe | Jahreszeiten |
|---|---|---|---|---|---|---|
| <img src="../../trees/items/actinidia-arguta/thumb.webp" width="48" alt=""> | Hardy kiwi<br>`actinidia-arguta` | <i>Actinidia arguta 'Issai'</i> | rund | laubabwerfend | 5 m (2.25-8) | 4 Jahreszeiten |
| <img src="../../trees/items/agapanthus-columba/thumb.webp" width="48" alt=""> | Blue agapanthus<br>`agapanthus-columba` | <i>Agapanthus 'Columba'</i> | säulenförmig | laubabwerfend | 0.7 m (0.32-1.12) | 4 Jahreszeiten |
| <img src="../../trees/items/agapanthus-glacier-stream/thumb.webp" width="48" alt=""> | White agapanthus<br>`agapanthus-glacier-stream` | <i>Agapanthus 'Glacier Stream'</i> | säulenförmig | laubabwerfend | 0.9 m (0.41-1.44) | 4 Jahreszeiten |
| <img src="../../trees/items/allium-neapolitanum/thumb.webp" width="48" alt=""> | Naples garlic<br>`allium-neapolitanum` | <i>Allium neapolitanum</i> | rund | laubabwerfend | 0.4 m (0.18-0.64) | 4 Jahreszeiten |
| <img src="../../trees/items/allium-schoenoprasum-corsican-white/thumb.webp" width="48" alt=""> | Chives 'Corsican White'<br>`allium-schoenoprasum-corsican-white` | <i>Allium schoenoprasum 'Corsican White'</i> | rund | laubabwerfend | 0.3 m (0.14-0.48) | 4 Jahreszeiten |
| <img src="../../trees/items/althaea-officinalis/thumb.webp" width="48" alt=""> | Marshmallow<br>`althaea-officinalis` | <i>Althaea officinalis</i> | rund | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/amelanchier-ovalis/thumb.webp" width="48" alt=""> | Snowy mespilus<br>`amelanchier-ovalis` | <i>Amelanchier ovalis</i> | rund | laubabwerfend | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/apple-tree/thumb.webp" width="48" alt=""> | Apfelbaum<br>`apple-tree` | <i>Malus domestica</i> | rund | laubabwerfend | 5 m (2.5-9) | 4 Jahreszeiten |
| <img src="../../trees/items/apricot-tree/thumb.webp" width="48" alt=""> | Aprikosenbaum<br>`apricot-tree` | <i>Prunus armeniaca</i> | rund | laubabwerfend | 4.5 m (2-8) | 4 Jahreszeiten |
| <img src="../../trees/items/artemisia-abrotanum/thumb.webp" width="48" alt=""> | Southernwood<br>`artemisia-abrotanum` | <i>Artemisia abrotanum</i> | rund | immergrün | 1 m (0.45-1.6) | 4 Jahreszeiten |
| <img src="../../trees/items/aubrieta-mesange-bleue/thumb.webp" width="48" alt=""> | Aubretia 'Mésange Bleue'<br>`aubrieta-mesange-bleue` | <i>Aubrieta 'Mésange Bleue'</i> | rund | immergrün | 0.15 m (0.1-0.24) | 4 Jahreszeiten |
| <img src="../../trees/items/ballota-pseudodictamnus/thumb.webp" width="48" alt=""> | False dittany<br>`ballota-pseudodictamnus` | <i>Ballota pseudodictamnus</i> | rund | immergrün | 0.6 m (0.27-0.96) | 4 Jahreszeiten |
| <img src="../../trees/items/brassica-oleracea-daubenton/thumb.webp" width="48" alt=""> | Perennial kale<br>`brassica-oleracea-daubenton` | <i>Brassica oleracea var. ramosa</i> | säulenförmig | immergrün | 0.9 m (0.41-1.44) | 4 Jahreszeiten |
| <img src="../../trees/items/buddleja-davidii-nanho-blue/thumb.webp" width="48" alt=""> | Butterfly bush 'Nanho Blue'<br>`buddleja-davidii-nanho-blue` | <i>Buddleja davidii 'Nanho Blue'</i> | rund | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/buddleja-lochinch/thumb.webp" width="48" alt=""> | Butterfly bush 'Lochinch'<br>`buddleja-lochinch` | <i>Buddleja x fallowiana 'Lochinch'</i> | rund | laubabwerfend | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/campanula-portenschlagiana/thumb.webp" width="48" alt=""> | Dalmatian bellflower<br>`campanula-portenschlagiana` | <i>Campanula portenschlagiana</i> | rund | laubabwerfend | 0.15 m (0.1-0.24) | 4 Jahreszeiten |
| <img src="../../trees/items/canary-palm/thumb.webp" width="48" alt=""> | Kanarische Dattelpalme<br>`canary-palm` | <i>Phoenix canariensis</i> | Palme | immergrün | 9 m (3-20) | 4 Jahreszeiten |
| <img src="../../trees/items/cephalaria-gigantea/thumb.webp" width="48" alt=""> | Giant scabious<br>`cephalaria-gigantea` | <i>Cephalaria gigantea</i> | säulenförmig | laubabwerfend | 2 m (0.9-3.2) | 4 Jahreszeiten |
| <img src="../../trees/items/cerastium-tomentosum/thumb.webp" width="48" alt=""> | Snow-in-summer<br>`cerastium-tomentosum` | <i>Cerastium tomentosum</i> | rund | immergrün | 0.15 m (0.1-0.24) | 4 Jahreszeiten |
| <img src="../../trees/items/cherry-tree/thumb.webp" width="48" alt=""> | Kirschbaum<br>`cherry-tree` | <i>Prunus avium</i> | rund | laubabwerfend | 7 m (3-15) | 4 Jahreszeiten |
| <img src="../../trees/items/chimonanthus-praecox/thumb.webp" width="48" alt=""> | Wintersweet<br>`chimonanthus-praecox` | <i>Chimonanthus praecox</i> | rund | laubabwerfend | 2.5 m (1.12-4) | 4 Jahreszeiten |
| <img src="../../trees/items/coconut-palm/thumb.webp" width="48" alt=""> | Kokospalme<br>`coconut-palm` | <i>Cocos nucifera</i> | Palme | immergrün | 13 m (4-28) | 4 Jahreszeiten |
| <img src="../../trees/items/corylus-maxima-purpurea/thumb.webp" width="48" alt=""> | Purple filbert<br>`corylus-maxima-purpurea` | <i>Corylus maxima 'Purpurea'</i> | säulenförmig | laubabwerfend | 5 m (2.25-8) | 4 Jahreszeiten |
| <img src="../../trees/items/cotoneaster-lacteus/thumb.webp" width="48" alt=""> | Milkflower cotoneaster<br>`cotoneaster-lacteus` | <i>Cotoneaster lacteus</i> | rund | immergrün | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/cynara-scolymus/thumb.webp" width="48" alt=""> | Globe artichoke<br>`cynara-scolymus` | <i>Cynara scolymus</i> | rund | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/date-palm/thumb.webp" width="48" alt=""> | Echte Dattelpalme<br>`date-palm` | <i>Phoenix dactylifera</i> | Palme | immergrün | 12 m (4-25) | 4 Jahreszeiten |
| <img src="../../trees/items/diospyros-kaki/thumb.webp" width="48" alt=""> | Persimmon<br>`diospyros-kaki` | <i>Diospyros kaki 'Nikita's Gift'</i> | rund | laubabwerfend | 5 m (2.25-8) | 4 Jahreszeiten |
| <img src="../../trees/items/dryopteris-filix-mas/thumb.webp" width="48" alt=""> | Male fern<br>`dryopteris-filix-mas` | <i>Dryopteris filix-mas</i> | säulenförmig | laubabwerfend | 1 m (0.45-1.6) | 4 Jahreszeiten |
| <img src="../../trees/items/elaeagnus-ebbingei/thumb.webp" width="48" alt=""> | Ebbing's silverberry<br>`elaeagnus-ebbingei` | <i>Elaeagnus x ebbingei</i> | rund | immergrün | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/elder/thumb.webp" width="48" alt=""> | Schwarzer Holunder<br>`elder` | <i>Sambucus nigra</i> | rund | laubabwerfend | 4 m (2-7) | 4 Jahreszeiten |
| <img src="../../trees/items/erigeron-karvinskianus/thumb.webp" width="48" alt=""> | Mexican fleabane<br>`erigeron-karvinskianus` | <i>Erigeron karvinskianus</i> | rund | laubabwerfend | 0.2 m (0.1-0.32) | 4 Jahreszeiten |
| <img src="../../trees/items/erysimum-bowles-mauve/thumb.webp" width="48" alt=""> | Perennial wallflower 'Bowles Mauve'<br>`erysimum-bowles-mauve` | <i>Erysimum 'Bowles Mauve'</i> | rund | immergrün | 0.9 m (0.41-1.44) | 4 Jahreszeiten |
| <img src="../../trees/items/eucalyptus/thumb.webp" width="48" alt=""> | Eukalyptus<br>`eucalyptus` | <i>Eucalyptus globulus</i> | rund | immergrün | 14 m (6-30) | Sommer |
| <img src="../../trees/items/foeniculum-vulgare/thumb.webp" width="48" alt=""> | Fennel<br>`foeniculum-vulgare` | <i>Foeniculum vulgare</i> | säulenförmig | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/fuchsia-regia-reitzii/thumb.webp" width="48" alt=""> | Hardy climbing fuchsia<br>`fuchsia-regia-reitzii` | <i>Fuchsia regia subsp. reitzii</i> | rund | laubabwerfend | 1.25 m (0.56-2) | 4 Jahreszeiten |
| <img src="../../trees/items/gaura-lindheimeri-blanche/thumb.webp" width="48" alt=""> | White gaura 'Blanche'<br>`gaura-lindheimeri-blanche` | <i>Gaura lindheimeri 'Blanche'</i> | säulenförmig | laubabwerfend | 1.2 m (0.54-1.92) | 4 Jahreszeiten |
| <img src="../../trees/items/gaura-lindheimeri-brise-fraiche/thumb.webp" width="48" alt=""> | White gaura 'Brise Fraîche'<br>`gaura-lindheimeri-brise-fraiche` | <i>Gaura lindheimeri 'Brise Fraîche'</i> | säulenförmig | laubabwerfend | 0.9 m (0.41-1.44) | 4 Jahreszeiten |
| <img src="../../trees/items/geranium-macrorrhizum-spessart/thumb.webp" width="48" alt=""> | Bigroot geranium 'Spessart'<br>`geranium-macrorrhizum-spessart` | <i>Geranium macrorrhizum 'Spessart'</i> | rund | immergrün | 0.3 m (0.14-0.48) | 4 Jahreszeiten |
| <img src="../../trees/items/helichrysum-italicum/thumb.webp" width="48" alt=""> | Curry plant<br>`helichrysum-italicum` | <i>Helichrysum italicum 'Miel & Curry'</i> | rund | immergrün | 0.5 m (0.23-0.8) | 4 Jahreszeiten |
| <img src="../../trees/items/helleborus-foetidus/thumb.webp" width="48" alt=""> | Stinking hellebore<br>`helleborus-foetidus` | <i>Helleborus foetidus</i> | säulenförmig | immergrün | 0.8 m (0.36-1.28) | 4 Jahreszeiten |
| <img src="../../trees/items/hemerocallis-citrina/thumb.webp" width="48" alt=""> | Citron daylily<br>`hemerocallis-citrina` | <i>Hemerocallis citrina</i> | rund | laubabwerfend | 0.9 m (0.41-1.44) | 4 Jahreszeiten |
| <img src="../../trees/items/hemerocallis-gentle-shepherd/thumb.webp" width="48" alt=""> | Daylily 'Gentle Shepherd'<br>`hemerocallis-gentle-shepherd` | <i>Hemerocallis 'Gentle Shepherd'</i> | säulenförmig | laubabwerfend | 0.8 m (0.36-1.28) | 4 Jahreszeiten |
| <img src="../../trees/items/hemerocallis-white-temptation/thumb.webp" width="48" alt=""> | Daylily 'White Temptation'<br>`hemerocallis-white-temptation` | <i>Hemerocallis 'White Temptation'</i> | säulenförmig | laubabwerfend | 0.8 m (0.36-1.28) | 4 Jahreszeiten |
| <img src="../../trees/items/hyssopus-officinalis/thumb.webp" width="48" alt=""> | Hyssop<br>`hyssopus-officinalis` | <i>Hyssopus officinalis</i> | rund | laubabwerfend | 0.6 m (0.27-0.96) | 4 Jahreszeiten |
| <img src="../../trees/items/japanese-cherry/thumb.webp" width="48" alt=""> | Japanische Blütenkirsche<br>`japanese-cherry` | <i>Prunus serrulata</i> | rund | laubabwerfend | 6 m (3-10) | 4 Jahreszeiten |
| <img src="../../trees/items/judas-tree/thumb.webp" width="48" alt=""> | Judasbaum<br>`judas-tree` | <i>Cercis siliquastrum</i> | rund | laubabwerfend | 6 m (3-10) | 4 Jahreszeiten |
| <img src="../../trees/items/knautia-macedonica-mars-midget/thumb.webp" width="48" alt=""> | Macedonian scabious<br>`knautia-macedonica-mars-midget` | <i>Knautia macedonica 'Mars Midget'</i> | säulenförmig | immergrün | 0.7 m (0.32-1.12) | 4 Jahreszeiten |
| <img src="../../trees/items/levisticum-officinale/thumb.webp" width="48" alt=""> | Lovage<br>`levisticum-officinale` | <i>Levisticum officinale</i> | säulenförmig | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/leycesteria-formosa/thumb.webp" width="48" alt=""> | Pheasant berry<br>`leycesteria-formosa` | <i>Leycesteria formosa</i> | rund | laubabwerfend | 2 m (0.9-3.2) | 4 Jahreszeiten |
| <img src="../../trees/items/ligustrum-obtusifolium-ilvomassi/thumb.webp" width="48" alt=""> | Border privet 'Ilvomassi'<br>`ligustrum-obtusifolium-ilvomassi` | <i>Ligustrum obtusifolium 'Ilvomassi'</i> | rund | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/ligustrum-vulgare/thumb.webp" width="48" alt=""> | Wild privet<br>`ligustrum-vulgare` | <i>Ligustrum vulgare</i> | rund | laubabwerfend | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/lonicera-fragrantissima/thumb.webp" width="48" alt=""> | Winter honeysuckle<br>`lonicera-fragrantissima` | <i>Lonicera fragrantissima</i> | rund | laubabwerfend | 2.5 m (1.12-4) | 4 Jahreszeiten |
| <img src="../../trees/items/lonicera-kamtschatica/thumb.webp" width="48" alt=""> | Honeyberry<br>`lonicera-kamtschatica` | <i>Lonicera kamtschatica</i> | rund | laubabwerfend | 1.3 m (0.59-2.08) | 4 Jahreszeiten |
| <img src="../../trees/items/lotus/thumb.webp" width="48" alt=""> | Lotosblume<br>`lotus` | <i>Nelumbo nucifera</i> | aufragend | laubabwerfend | 1.1 m (0.5-2) | 4 Jahreszeiten |
| <img src="../../trees/items/melissa-officinalis/thumb.webp" width="48" alt=""> | Lemon balm<br>`melissa-officinalis` | <i>Melissa officinalis</i> | rund | laubabwerfend | 0.8 m (0.36-1.28) | 4 Jahreszeiten |
| <img src="../../trees/items/miscanthus-sinensis-zebrinus/thumb.webp" width="48" alt=""> | Zebra grass<br>`miscanthus-sinensis-zebrinus` | <i>Miscanthus sinensis 'Zebrinus'</i> | säulenförmig | laubabwerfend | 1.6 m (0.72-2.56) | 4 Jahreszeiten |
| <img src="../../trees/items/monarda-beauty-of-cobham/thumb.webp" width="48" alt=""> | Bergamot 'Beauty of Cobham'<br>`monarda-beauty-of-cobham` | <i>Monarda fistulosa 'Beauty of Cobham'</i> | säulenförmig | laubabwerfend | 0.9 m (0.41-1.44) | 4 Jahreszeiten |
| <img src="../../trees/items/monarda-gardenview-scarlet/thumb.webp" width="48" alt=""> | Bergamot 'Gardenview Scarlet'<br>`monarda-gardenview-scarlet` | <i>Monarda fistulosa 'Gardenview Scarlet'</i> | rund | laubabwerfend | 0.8 m (0.36-1.28) | 4 Jahreszeiten |
| <img src="../../trees/items/musa-basjoo/thumb.webp" width="48" alt=""> | Japanese banana<br>`musa-basjoo` | <i>Musa basjoo 'Dajiao'</i> | Palme | immergrün | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/myrtus-communis/thumb.webp" width="48" alt=""> | Common myrtle<br>`myrtus-communis` | <i>Myrtus communis</i> | rund | immergrün | 2 m (0.9-3.2) | 4 Jahreszeiten |
| <img src="../../trees/items/myrtus-communis-variegata/thumb.webp" width="48" alt=""> | Variegated myrtle<br>`myrtus-communis-variegata` | <i>Myrtus communis 'Variegata'</i> | rund | immergrün | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/nepeta-subsessilis/thumb.webp" width="48" alt=""> | Japanese catmint<br>`nepeta-subsessilis` | <i>Nepeta subsessilis</i> | säulenförmig | laubabwerfend | 1.2 m (0.54-1.92) | 4 Jahreszeiten |
| <img src="../../trees/items/norway-spruce/thumb.webp" width="48" alt=""> | Fichte<br>`norway-spruce` | <i>Picea abies</i> | kegelförmig | immergrün | 14 m (4-35) | 4 Jahreszeiten |
| <img src="../../trees/items/oak/thumb.webp" width="48" alt=""> | Eiche<br>`oak` | <i>Quercus robur</i> | rund | laubabwerfend | 9 m (4-25) | 4 Jahreszeiten |
| <img src="../../trees/items/oleander/thumb.webp" width="48" alt=""> | Oleander<br>`oleander` | <i>Nerium oleander</i> | rund | immergrün | 3 m (1-6) | 4 Jahreszeiten |
| <img src="../../trees/items/olive/thumb.webp" width="48" alt=""> | Olivenbaum<br>`olive` | <i>Olea europaea</i> | rund | immergrün | 5 m (2-12) | 4 Jahreszeiten |
| <img src="../../trees/items/origanum-vulgare/thumb.webp" width="48" alt=""> | Oregano<br>`origanum-vulgare` | <i>Origanum vulgare</i> | rund | laubabwerfend | 0.4 m (0.18-0.64) | 4 Jahreszeiten |
| <img src="../../trees/items/osmanthus-burkwoodii/thumb.webp" width="48" alt=""> | Burkwood osmanthus<br>`osmanthus-burkwoodii` | <i>Osmanthus x burkwoodii</i> | rund | immergrün | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/panicum-virgatum-cloud-nine/thumb.webp" width="48" alt=""> | Switch grass 'Cloud Nine'<br>`panicum-virgatum-cloud-nine` | <i>Panicum virgatum 'Cloud Nine'</i> | säulenförmig | laubabwerfend | 2 m (0.9-3.2) | 4 Jahreszeiten |
| <img src="../../trees/items/panicum-virgatum-dallas-blues/thumb.webp" width="48" alt=""> | Switch grass 'Dallas Blues'<br>`panicum-virgatum-dallas-blues` | <i>Panicum virgatum 'Dallas Blues'</i> | säulenförmig | laubabwerfend | 1.7 m (0.77-2.72) | 4 Jahreszeiten |
| <img src="../../trees/items/pear-tree/thumb.webp" width="48" alt=""> | Birnbaum<br>`pear-tree` | <i>Pyrus communis</i> | rund | laubabwerfend | 6 m (3-12) | 4 Jahreszeiten |
| <img src="../../trees/items/philadelphus-coronarius/thumb.webp" width="48" alt=""> | Sweet mock orange<br>`philadelphus-coronarius` | <i>Philadelphus coronarius</i> | rund | laubabwerfend | 2.5 m (1.12-4) | 4 Jahreszeiten |
| <img src="../../trees/items/philadelphus-pearls-of-perfume/thumb.webp" width="48" alt=""> | Mock orange 'Pearls of Perfume'<br>`philadelphus-pearls-of-perfume` | <i>Philadelphus 'Pearls of Perfume'</i> | säulenförmig | laubabwerfend | 1.2 m (0.54-1.92) | 4 Jahreszeiten |
| <img src="../../trees/items/phlomis-russeliana/thumb.webp" width="48" alt=""> | Turkish sage<br>`phlomis-russeliana` | <i>Phlomis russeliana</i> | rund | laubabwerfend | 0.9 m (0.41-1.44) | 4 Jahreszeiten |
| <img src="../../trees/items/pine/thumb.webp" width="48" alt=""> | Waldkiefer<br>`pine` | <i>Pinus sylvestris</i> | rund | immergrün | 10 m (3-25) | 4 Jahreszeiten |
| <img src="../../trees/items/pistacia-lentiscus/thumb.webp" width="48" alt=""> | Mastic tree<br>`pistacia-lentiscus` | <i>Pistacia lentiscus</i> | rund | immergrün | 2 m (0.9-3.2) | 4 Jahreszeiten |
| <img src="../../trees/items/pittosporum-heterophyllum/thumb.webp" width="48" alt=""> | Chinese pittosporum<br>`pittosporum-heterophyllum` | <i>Pittosporum heterophyllum</i> | rund | immergrün | 2.5 m (1.12-4) | 4 Jahreszeiten |
| <img src="../../trees/items/prunus-cerasifera-pissardii/thumb.webp" width="48" alt=""> | Purple-leaf plum<br>`prunus-cerasifera-pissardii` | <i>Prunus cerasifera 'Pissardii'</i> | rund | laubabwerfend | 7 m (3.15-11.2) | 4 Jahreszeiten |
| <img src="../../trees/items/prunus-domestica-mirabelle/thumb.webp" width="48" alt=""> | Mirabelle plum<br>`prunus-domestica-mirabelle` | <i>Prunus domestica 'Mirabelle de Nancy'</i> | rund | laubabwerfend | 6 m (2.7-9.6) | 4 Jahreszeiten |
| <img src="../../trees/items/prunus-laurocerasus-otto-luyken/thumb.webp" width="48" alt=""> | Cherry laurel 'Otto Luyken'<br>`prunus-laurocerasus-otto-luyken` | <i>Prunus laurocerasus 'Otto Luyken'</i> | rund | immergrün | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/rheum-rhabarbarum-victoria/thumb.webp" width="48" alt=""> | Rhubarb 'Victoria'<br>`rheum-rhabarbarum-victoria` | <i>Rheum rhabarbarum 'Victoria'</i> | rund | laubabwerfend | 0.6 m (0.27-0.96) | 4 Jahreszeiten |
| <img src="../../trees/items/ribes-nigrum/thumb.webp" width="48" alt=""> | Blackcurrant<br>`ribes-nigrum` | <i>Ribes nigrum</i> | rund | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/ribes-rubrum/thumb.webp" width="48" alt=""> | Redcurrant<br>`ribes-rubrum` | <i>Ribes rubrum</i> | rund | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/ribes-uva-crispa/thumb.webp" width="48" alt=""> | Gooseberry<br>`ribes-uva-crispa` | <i>Ribes uva-crispa</i> | rund | laubabwerfend | 1 m (0.45-1.6) | 4 Jahreszeiten |
| <img src="../../trees/items/rosa-canina/thumb.webp" width="48" alt=""> | Dog rose<br>`rosa-canina` | <i>Rosa canina</i> | rund | laubabwerfend | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/rosa-damascena-trigintipetala/thumb.webp" width="48" alt=""> | Damask rose<br>`rosa-damascena-trigintipetala` | <i>Rosa x damascena 'Trigintipetala'</i> | rund | laubabwerfend | 1.8 m (0.81-2.88) | 4 Jahreszeiten |
| <img src="../../trees/items/rosa-rugosa-roseraie-de-lhay/thumb.webp" width="48" alt=""> | Rugosa rose 'Roseraie de l'Hay'<br>`rosa-rugosa-roseraie-de-lhay` | <i>Rosa rugosa 'Roseraie de l'Hay'</i> | rund | laubabwerfend | 2 m (0.9-3.2) | 4 Jahreszeiten |
| <img src="../../trees/items/rosmarinus-prostratus/thumb.webp" width="48" alt=""> | Creeping rosemary<br>`rosmarinus-prostratus` | <i>Rosmarinus officinalis 'Prostratus'</i> | rund | immergrün | 0.6 m (0.27-0.96) | 4 Jahreszeiten |
| <img src="../../trees/items/rumex-acetosa/thumb.webp" width="48" alt=""> | Common sorrel<br>`rumex-acetosa` | <i>Rumex acetosa</i> | rund | laubabwerfend | 0.3 m (0.14-0.48) | 4 Jahreszeiten |
| <img src="../../trees/items/rumex-sanguineus/thumb.webp" width="48" alt=""> | Bloody dock<br>`rumex-sanguineus` | <i>Rumex sanguineus</i> | rund | laubabwerfend | 0.4 m (0.18-0.64) | 4 Jahreszeiten |
| <img src="../../trees/items/salvia-amethyst-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Amethyst Lips'<br>`salvia-amethyst-lips` | <i>Salvia microphylla 'Amethyst Lips'</i> | rund | laubabwerfend | 0.9 m (0.41-1.44) | 4 Jahreszeiten |
| <img src="../../trees/items/salvia-bordeaux/thumb.webp" width="48" alt=""> | Shrubby sage 'Bordeaux'<br>`salvia-bordeaux` | <i>Salvia microphylla 'Bordeaux'</i> | säulenförmig | laubabwerfend | 1 m (0.45-1.6) | 4 Jahreszeiten |
| <img src="../../trees/items/salvia-hot-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Hot Lips'<br>`salvia-hot-lips` | <i>Salvia microphylla 'Hot Lips'</i> | rund | laubabwerfend | 0.9 m (0.41-1.44) | 4 Jahreszeiten |
| <img src="../../trees/items/salvia-la-siesta/thumb.webp" width="48" alt=""> | Shrubby sage 'La Siesta'<br>`salvia-la-siesta` | <i>Salvia microphylla 'La Siesta'</i> | rund | laubabwerfend | 0.7 m (0.32-1.12) | 4 Jahreszeiten |
| <img src="../../trees/items/salvia-officinalis-purpurascens/thumb.webp" width="48" alt=""> | Purple sage<br>`salvia-officinalis-purpurascens` | <i>Salvia officinalis 'Purpurascens'</i> | rund | immergrün | 0.5 m (0.23-0.8) | 4 Jahreszeiten |
| <img src="../../trees/items/salvia-sclarea/thumb.webp" width="48" alt=""> | Clary sage<br>`salvia-sclarea` | <i>Salvia sclarea</i> | säulenförmig | laubabwerfend | 1 m (0.45-1.6) | 4 Jahreszeiten |
| <img src="../../trees/items/salvia-spathacea/thumb.webp" width="48" alt=""> | Hummingbird sage<br>`salvia-spathacea` | <i>Salvia spathacea</i> | rund | laubabwerfend | 0.7 m (0.32-1.12) | 4 Jahreszeiten |
| <img src="../../trees/items/sambucus-nigra-black-lace/thumb.webp" width="48" alt=""> | Black elder 'Black Lace'<br>`sambucus-nigra-black-lace` | <i>Sambucus nigra 'Black Lace'</i> | rund | laubabwerfend | 2.5 m (1.12-4) | 4 Jahreszeiten |
| <img src="../../trees/items/silver-fir/thumb.webp" width="48" alt=""> | Weißtanne<br>`silver-fir` | <i>Abies alba</i> | kegelförmig | immergrün | 16 m (4-40) | 4 Jahreszeiten |
| <img src="../../trees/items/stipa-gigantea/thumb.webp" width="48" alt=""> | Giant feather grass<br>`stipa-gigantea` | <i>Stipa gigantea</i> | säulenförmig | immergrün | 2 m (0.9-3.2) | 4 Jahreszeiten |
| <img src="../../trees/items/stone-pine/thumb.webp" width="48" alt=""> | Pinie<br>`stone-pine` | <i>Pinus pinea</i> | rund | immergrün | 12 m (4-25) | 4 Jahreszeiten |
| <img src="../../trees/items/syringa-microphylla-superba/thumb.webp" width="48" alt=""> | Littleleaf lilac<br>`syringa-microphylla-superba` | <i>Syringa microphylla 'Superba'</i> | rund | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/syringa-vulgaris/thumb.webp" width="48" alt=""> | Common lilac<br>`syringa-vulgaris` | <i>Syringa vulgaris</i> | rund | laubabwerfend | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/verbascum-olympicum/thumb.webp" width="48" alt=""> | Olympian mullein<br>`verbascum-olympicum` | <i>Verbascum olympicum</i> | säulenförmig | immergrün | 1.8 m (0.81-2.88) | 4 Jahreszeiten |
| <img src="../../trees/items/verbascum-phlomoides-spica/thumb.webp" width="48" alt=""> | Orange mullein 'Spica'<br>`verbascum-phlomoides-spica` | <i>Verbascum phlomoides 'Spica'</i> | säulenförmig | laubabwerfend | 1.5 m (0.68-2.4) | 4 Jahreszeiten |
| <img src="../../trees/items/viburnum-rhytidophyllum/thumb.webp" width="48" alt=""> | Leatherleaf viburnum<br>`viburnum-rhytidophyllum` | <i>Viburnum rhytidophyllum</i> | rund | immergrün | 3.5 m (1.57-5.6) | 4 Jahreszeiten |
| <img src="../../trees/items/viburnum-tinus/thumb.webp" width="48" alt=""> | Laurustinus<br>`viburnum-tinus` | <i>Viburnum tinus</i> | rund | immergrün | 2.5 m (1.12-4) | 4 Jahreszeiten |
| <img src="../../trees/items/vinca-major/thumb.webp" width="48" alt=""> | Greater periwinkle<br>`vinca-major` | <i>Vinca major</i> | rund | immergrün | 0.3 m (0.14-0.48) | 4 Jahreszeiten |
| <img src="../../trees/items/vinca-minor/thumb.webp" width="48" alt=""> | Lesser periwinkle<br>`vinca-minor` | <i>Vinca minor</i> | rund | immergrün | 0.25 m (0.11-0.4) | 4 Jahreszeiten |
| <img src="../../trees/items/vitex-agnus-castus/thumb.webp" width="48" alt=""> | Chaste tree<br>`vitex-agnus-castus` | <i>Vitex agnus-castus</i> | rund | laubabwerfend | 3 m (1.35-4.8) | 4 Jahreszeiten |
| <img src="../../trees/items/vitis-vinifera/thumb.webp" width="48" alt=""> | Grapevine<br>`vitis-vinifera` | <i>Vitis vinifera</i> | säulenförmig | laubabwerfend | 5 m (2.25-8) | 4 Jahreszeiten |
| <img src="../../trees/items/water-lily/thumb.webp" width="48" alt=""> | Seerose<br>`water-lily` | <i>Nymphaea</i> | schwimmend | laubabwerfend | 0.15 m (0.08-0.3) | 4 Jahreszeiten |
| <img src="../../trees/items/weeping-willow/thumb.webp" width="48" alt=""> | Trauerweide<br>`weeping-willow` | <i>Salix babylonica</i> | hängend | laubabwerfend | 10 m (5-18) | 4 Jahreszeiten |
| <img src="../../trees/items/yew/thumb.webp" width="48" alt=""> | Eibe<br>`yew` | <i>Taxus baccata</i> | säulenförmig | immergrün | 6 m (1.5-15) | 4 Jahreszeiten |

</details>

<details>
<summary><b>Objekte</b> (114)</summary>

|  | ID | Objekt | Kategorie | Breite x Tiefe x Höhe | Teile |
|---|---|---|---|---|---|
| <img src="../../objects/items/double-bed/thumb.webp" width="48" alt=""> | `double-bed` | Doppelbett | Bett | 1.66 x 2.1 x 0.9 m | 6 |
| <img src="../../objects/items/single-bed/thumb.webp" width="48" alt=""> | `single-bed` | Einzelbett | Bett | 0.96 x 2.1 x 0.9 m | 5 |
| <img src="../../objects/items/jack-o-lantern/thumb.webp" width="48" alt=""> | `jack-o-lantern` | Halloween-Kürbis | Dekoration | 0.5 x 0.51 x 0.5 m | 13 |
| <img src="../../objects/items/piano/thumb.webp" width="48" alt=""> | `piano` | Klavier | Dekoration | 1.5 x 0.6 x 1.25 m | 5 |
| <img src="../../objects/items/light-reindeer/thumb.webp" width="48" alt=""> | `light-reindeer` | Leuchtrentier | Dekoration | 0.71 x 1.32 x 1.83 m | 15 |
| <img src="../../objects/items/easter-basket/thumb.webp" width="48" alt=""> | `easter-basket` | Osterkorb | Dekoration | 0.52 x 0.5 x 0.52 m | 20 |
| <img src="../../objects/items/snowman/thumb.webp" width="48" alt=""> | `snowman` | Schneemann | Dekoration | 1.45 x 0.86 x 1.77 m | 15 |
| <img src="../../objects/items/mirror/thumb.webp" width="48" alt=""> | `mirror` | Standspiegel | Dekoration | 0.6 x 0.67 x 1.69 m | 3 |
| <img src="../../objects/items/floor-lamp/thumb.webp" width="48" alt=""> | `floor-lamp` | Stehlampe | Dekoration | 0.4 x 0.4 x 1.68 m | 3 |
| <img src="../../objects/items/rug/thumb.webp" width="48" alt=""> | `rug` | Teppich | Dekoration | 2 x 1.4 x 0.01 m | 2 |
| <img src="../../objects/items/table-lamp/thumb.webp" width="48" alt=""> | `table-lamp` | Tischlampe | Dekoration | 0.28 x 0.28 x 0.5 m | 4 |
| <img src="../../objects/items/plant-pot/thumb.webp" width="48" alt=""> | `plant-pot` | Topfpflanze | Dekoration | 0.62 x 0.62 x 1.18 m | 3 |
| <img src="../../objects/items/christmas-tree/thumb.webp" width="48" alt=""> | `christmas-tree` | Weihnachtsbaum | Dekoration | 1.54 x 1.5 x 2.32 m | 35 |
| <img src="../../objects/items/christmas-presents/thumb.webp" width="48" alt=""> | `christmas-presents` | Weihnachtsgeschenke | Dekoration | 0.93 x 0.72 x 0.49 m | 12 |
| <img src="../../objects/items/garden-chair/thumb.webp" width="48" alt=""> | `garden-chair` | Gartenstuhl | Garten | 0.5 x 0.5 x 0.89 m | 8 |
| <img src="../../objects/items/garden-table/thumb.webp" width="48" alt=""> | `garden-table` | Gartentisch | Garten | 1.5 x 0.9 x 0.74 m | 5 |
| <img src="../../objects/items/barbecue/thumb.webp" width="48" alt=""> | `barbecue` | Grill | Garten | 0.91 x 0.5 x 1.17 m | 9 |
| <img src="../../objects/items/planter/thumb.webp" width="48" alt=""> | `planter` | Pflanzkübel | Garten | 1 x 0.4 x 0.68 m | 6 |
| <img src="../../objects/items/sun-lounger/thumb.webp" width="48" alt=""> | `sun-lounger` | Sonnenliege | Garten | 0.66 x 1.86 x 0.72 m | 6 |
| <img src="../../objects/items/parasol/thumb.webp" width="48" alt=""> | `parasol` | Sonnenschirm | Garten | 2.6 x 2.6 x 2.45 m | 3 |
| <img src="../../objects/items/computer/thumb.webp" width="48" alt=""> | `computer` | Computer | Haushaltsgerät | 0.91 x 0.44 x 0.49 m | 9 |
| <img src="../../objects/items/extractor-hood/thumb.webp" width="48" alt=""> | `extractor-hood` | Dunstabzugshaube | Haushaltsgerät | 0.6 x 0.5 x 2.43 m | 3 |
| <img src="../../objects/items/oven/thumb.webp" width="48" alt=""> | `oven` | Einbaubackofen | Haushaltsgerät | 0.6 x 0.6 x 0.6 m | 4 |
| <img src="../../objects/items/television/thumb.webp" width="48" alt=""> | `television` | Fernseher | Haushaltsgerät | 1.24 x 0.22 x 0.82 m | 4 |
| <img src="../../objects/items/upright-freezer/thumb.webp" width="48" alt=""> | `upright-freezer` | Gefrierschrank | Haushaltsgerät | 0.6 x 0.67 x 1.85 m | 9 |
| <img src="../../objects/items/chest-freezer-large/thumb.webp" width="48" alt=""> | `chest-freezer-large` | Gefriertruhe (groß) | Haushaltsgerät | 1.4 x 0.71 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-small/thumb.webp" width="48" alt=""> | `chest-freezer-small` | Gefriertruhe (klein) | Haushaltsgerät | 0.55 x 0.58 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-medium/thumb.webp" width="48" alt=""> | `chest-freezer-medium` | Gefriertruhe (mittel) | Haushaltsgerät | 0.95 x 0.61 x 0.85 m | 5 |
| <img src="../../objects/items/dishwasher/thumb.webp" width="48" alt=""> | `dishwasher` | Geschirrspüler | Haushaltsgerät | 0.6 x 0.64 x 0.85 m | 3 |
| <img src="../../objects/items/cooker/thumb.webp" width="48" alt=""> | `cooker` | Herd | Haushaltsgerät | 0.6 x 0.64 x 0.95 m | 15 |
| <img src="../../objects/items/cooktop/thumb.webp" width="48" alt=""> | `cooktop` | Kochfeld | Haushaltsgerät | 0.6 x 0.52 x 0.01 m | 5 |
| <img src="../../objects/items/fridge/thumb.webp" width="48" alt=""> | `fridge` | Kühlschrank | Haushaltsgerät | 0.6 x 0.67 x 1.85 m | 10 |
| <img src="../../objects/items/laptop/thumb.webp" width="48" alt=""> | `laptop` | Laptop | Haushaltsgerät | 0.34 x 0.29 x 0.23 m | 4 |
| <img src="../../objects/items/mouse/thumb.webp" width="48" alt=""> | `mouse` | Maus | Haushaltsgerät | 0.06 x 0.1 x 0.04 m | 2 |
| <img src="../../objects/items/microwave/thumb.webp" width="48" alt=""> | `microwave` | Mikrowelle | Haushaltsgerät | 0.48 x 0.37 x 0.28 m | 3 |
| <img src="../../objects/items/monitor/thumb.webp" width="48" alt=""> | `monitor` | Monitor | Haushaltsgerät | 0.62 x 0.18 x 0.49 m | 4 |
| <img src="../../objects/items/nintendo-switch/thumb.webp" width="48" alt=""> | `nintendo-switch` | Nintendo Switch | Haushaltsgerät | 0.21 x 0.06 x 0.16 m | 6 |
| <img src="../../objects/items/nintendo-switch-2/thumb.webp" width="48" alt=""> | `nintendo-switch-2` | Nintendo Switch 2 | Haushaltsgerät | 0.25 x 0.07 x 0.17 m | 8 |
| <img src="../../objects/items/nintendo-wii/thumb.webp" width="48" alt=""> | `nintendo-wii` | Nintendo Wii | Haushaltsgerät | 0.09 x 0.21 x 0.18 m | 3 |
| <img src="../../objects/items/nintendo-wii-u/thumb.webp" width="48" alt=""> | `nintendo-wii-u` | Nintendo Wii U | Haushaltsgerät | 0.27 x 0.17 x 0.05 m | 3 |
| <img src="../../objects/items/pc-tower/thumb.webp" width="48" alt=""> | `pc-tower` | PC-Gehäuse | Haushaltsgerät | 0.2 x 0.44 x 0.45 m | 3 |
| <img src="../../objects/items/playstation-4/thumb.webp" width="48" alt=""> | `playstation-4` | PlayStation 4 | Haushaltsgerät | 0.28 x 0.3 x 0.06 m | 3 |
| <img src="../../objects/items/playstation-5/thumb.webp" width="48" alt=""> | `playstation-5` | PlayStation 5 | Haushaltsgerät | 0.16 x 0.26 x 0.41 m | 5 |
| <img src="../../objects/items/american-fridge/thumb.webp" width="48" alt=""> | `american-fridge` | Side-by-Side-Kühlschrank | Haushaltsgerät | 0.91 x 0.75 x 1.78 m | 10 |
| <img src="../../objects/items/keyboard/thumb.webp" width="48" alt=""> | `keyboard` | Tastatur | Haushaltsgerät | 0.44 x 0.14 x 0.03 m | 2 |
| <img src="../../objects/items/wall-tv/thumb.webp" width="48" alt=""> | `wall-tv` | Wand-TV | Haushaltsgerät | 1.44 x 0.09 x 1.72 m | 3 |
| <img src="../../objects/items/washing-machine/thumb.webp" width="48" alt=""> | `washing-machine` | Waschmaschine | Haushaltsgerät | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/wine-cooler/thumb.webp" width="48" alt=""> | `wine-cooler` | Weinkühlschrank | Haushaltsgerät | 0.6 x 0.6 x 0.85 m | 8 |
| <img src="../../objects/items/tumble-dryer/thumb.webp" width="48" alt=""> | `tumble-dryer` | Wäschetrockner | Haushaltsgerät | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/xbox-series-s/thumb.webp" width="48" alt=""> | `xbox-series-s` | Xbox Series S | Haushaltsgerät | 0.07 x 0.15 x 0.28 m | 3 |
| <img src="../../objects/items/xbox-series-x/thumb.webp" width="48" alt=""> | `xbox-series-x` | Xbox Series X | Haushaltsgerät | 0.15 x 0.15 x 0.31 m | 4 |
| <img src="../../objects/items/blink-outdoor-4/thumb.webp" width="48" alt=""> | `blink-outdoor-4` | Blink Outdoor 4 | Kamera | 0.07 x 0.09 x 0.07 m | 4 |
| <img src="../../objects/items/camera-bullet/thumb.webp" width="48" alt=""> | `camera-bullet` | Bullet-Kamera | Kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/camera-dome/thumb.webp" width="48" alt=""> | `camera-dome` | Dome-Kamera | Kamera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/eufy-video-doorbell-e340/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-e340` | eufy Video Doorbell E340 | Kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-s330/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-s330` | eufy Video Doorbell S330 | Kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufycam-3-s330/thumb.webp" width="48" alt=""> | `eufycam-3-s330` | eufyCam 3 (S330) | Kamera | 0.09 x 0.09 x 0.1 m | 4 |
| <img src="../../objects/items/ezviz-c8c/thumb.webp" width="48" alt=""> | `ezviz-c8c` | EZVIZ C8c | Kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/ezviz-h8c/thumb.webp" width="48" alt=""> | `ezviz-h8c` | EZVIZ H8c | Kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/camera-fisheye/thumb.webp" width="48" alt=""> | `camera-fisheye` | Fisheye-Deckenkamera | Kamera | 0.12 x 0.12 x 0.05 m | 2 |
| <img src="../../objects/items/nest-cam-battery/thumb.webp" width="48" alt=""> | `nest-cam-battery` | Google Nest Cam (Akku) | Kamera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/nest-cam-indoor-wired/thumb.webp" width="48" alt=""> | `nest-cam-indoor-wired` | Google Nest Cam Indoor (kabelgebunden, 3. Gen.) | Kamera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/reolink-duo-2/thumb.webp" width="48" alt=""> | `reolink-duo-2` | Reolink Duo 2 (WiFi / Akku) | Kamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2-poe` | Reolink Duo 2 PoE | Kamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2v-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2v-poe` | Reolink Duo 2V PoE | Kamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-poe/thumb.webp" width="48" alt=""> | `reolink-duo-poe` | Reolink Duo PoE | Kamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-rlc-510a/thumb.webp" width="48" alt=""> | `reolink-rlc-510a` | Reolink RLC-510A | Kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-rlc-520a/thumb.webp" width="48" alt=""> | `reolink-rlc-520a` | Reolink RLC-520A | Kamera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/reolink-rlc-810a/thumb.webp" width="48" alt=""> | `reolink-rlc-810a` | Reolink RLC-810A | Kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-video-doorbell-battery/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-battery` | Reolink Video Doorbell Battery | Kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/reolink-video-doorbell-poe/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-poe` | Reolink Video Doorbell PoE | Kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-battery-doorbell-pro/thumb.webp" width="48" alt=""> | `ring-battery-doorbell-pro` | Ring Battery Doorbell Pro | Kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-outdoor-cam/thumb.webp" width="48" alt=""> | `ring-outdoor-cam` | Ring Outdoor Cam (Stick Up Cam) | Kamera | 0.07 x 0.09 x 0.08 m | 4 |
| <img src="../../objects/items/ring-spotlight-cam-plus/thumb.webp" width="48" alt=""> | `ring-spotlight-cam-plus` | Ring Spotlight Cam Plus | Kamera | 0.11 x 0.09 x 0.11 m | 5 |
| <img src="../../objects/items/camera-pan-tilt/thumb.webp" width="48" alt=""> | `camera-pan-tilt` | Schwenk-Neige-Innenkamera | Kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/tapo-c200/thumb.webp" width="48" alt=""> | `tapo-c200` | Tapo C200 | Kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/tapo-c500/thumb.webp" width="48" alt=""> | `tapo-c500` | Tapo C500 | Kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/camera-turret/thumb.webp" width="48" alt=""> | `camera-turret` | Turret-Kamera | Kamera | 0.12 x 0.13 x 0.12 m | 3 |
| <img src="../../objects/items/unifi-g4-bullet/thumb.webp" width="48" alt=""> | `unifi-g4-bullet` | UniFi G4 Bullet | Kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g4-doorbell-pro/thumb.webp" width="48" alt=""> | `unifi-g4-doorbell-pro` | UniFi G4 Doorbell Pro | Kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/unifi-g4-pro/thumb.webp" width="48" alt=""> | `unifi-g4-pro` | UniFi G4 Pro | Kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g5-bullet/thumb.webp" width="48" alt=""> | `unifi-g5-bullet` | UniFi G5 Bullet | Kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/video-doorbell/thumb.webp" width="48" alt=""> | `video-doorbell` | Videotürklingel | Kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/bathtub/thumb.webp" width="48" alt=""> | `bathtub` | Badewanne | Sanitär | 0.75 x 1.7 x 0.75 m | 4 |
| <img src="../../objects/items/shower/thumb.webp" width="48" alt=""> | `shower` | Dusche | Sanitär | 0.9 x 0.9 x 2.2 m | 6 |
| <img src="../../objects/items/toilet/thumb.webp" width="48" alt=""> | `toilet` | Toilette | Sanitär | 0.36 x 0.58 x 0.82 m | 4 |
| <img src="../../objects/items/washbasin/thumb.webp" width="48" alt=""> | `washbasin` | Waschbecken | Sanitär | 0.56 x 0.44 x 1.04 m | 5 |
| <img src="../../objects/items/vanity-unit/thumb.webp" width="48" alt=""> | `vanity-unit` | Waschtischunterschrank | Sanitär | 0.8 x 0.5 x 2.1 m | 10 |
| <img src="../../objects/items/bench/thumb.webp" width="48" alt=""> | `bench` | Bank | Sitzmöbel | 1.4 x 0.36 x 0.47 m | 5 |
| <img src="../../objects/items/bar-stool/thumb.webp" width="48" alt=""> | `bar-stool` | Barhocker | Sitzmöbel | 0.42 x 0.42 x 0.76 m | 4 |
| <img src="../../objects/items/office-chair/thumb.webp" width="48" alt=""> | `office-chair` | Bürostuhl | Sitzmöbel | 0.64 x 0.64 x 1.1 m | 13 |
| <img src="../../objects/items/sofa-3-seats/thumb.webp" width="48" alt=""> | `sofa-3-seats` | Dreisitzer-Sofa | Sitzmöbel | 2.1 x 0.9 x 0.58 m | 8 |
| <img src="../../objects/items/gaming-chair/thumb.webp" width="48" alt=""> | `gaming-chair` | Gaming-Stuhl | Sitzmöbel | 0.68 x 0.71 x 1.34 m | 18 |
| <img src="../../objects/items/stool/thumb.webp" width="48" alt=""> | `stool` | Hocker | Sitzmöbel | 0.34 x 0.34 x 0.46 m | 5 |
| <img src="../../objects/items/armchair/thumb.webp" width="48" alt=""> | `armchair` | Sessel | Sitzmöbel | 0.84 x 0.84 x 0.6 m | 5 |
| <img src="../../objects/items/chair/thumb.webp" width="48" alt=""> | `chair` | Stuhl | Sitzmöbel | 0.42 x 0.42 x 0.9 m | 7 |
| <img src="../../objects/items/sofa-2-seats/thumb.webp" width="48" alt=""> | `sofa-2-seats` | Zweisitzer-Sofa | Sitzmöbel | 1.5 x 0.9 x 0.58 m | 7 |
| <img src="../../objects/items/bookcase/thumb.webp" width="48" alt=""> | `bookcase` | Bücherregal | Stauraum | 0.8 x 0.32 x 2 m | 18 |
| <img src="../../objects/items/wardrobe/thumb.webp" width="48" alt=""> | `wardrobe` | Kleiderschrank | Stauraum | 1.2 x 0.6 x 2.1 m | 5 |
| <img src="../../objects/items/chest-of-drawers/thumb.webp" width="48" alt=""> | `chest-of-drawers` | Kommode | Stauraum | 0.9 x 0.48 x 0.85 m | 11 |
| <img src="../../objects/items/kitchen-tall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-tall-cabinet` | Küchenhochschrank | Stauraum | 0.6 x 0.61 x 2.15 m | 6 |
| <img src="../../objects/items/kitchen-wall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-wall-cabinet` | Küchenhängeschrank | Stauraum | 0.6 x 0.38 x 2.15 m | 5 |
| <img src="../../objects/items/kitchen-island/thumb.webp" width="48" alt=""> | `kitchen-island` | Kücheninsel | Stauraum | 2 x 1 x 0.94 m | 9 |
| <img src="../../objects/items/kitchen-base-cabinet/thumb.webp" width="48" alt=""> | `kitchen-base-cabinet` | Küchenunterschrank | Stauraum | 0.6 x 0.62 x 0.9 m | 9 |
| <img src="../../objects/items/bedside-table/thumb.webp" width="48" alt=""> | `bedside-table` | Nachttisch | Stauraum | 0.45 x 0.43 x 0.54 m | 9 |
| <img src="../../objects/items/sideboard/thumb.webp" width="48" alt=""> | `sideboard` | Sideboard | Stauraum | 1.6 x 0.48 x 0.8 m | 13 |
| <img src="../../objects/items/kitchen-sink-unit/thumb.webp" width="48" alt=""> | `kitchen-sink-unit` | Spülenschrank | Stauraum | 1.2 x 0.62 x 1.16 m | 11 |
| <img src="../../objects/items/tv-stand/thumb.webp" width="48" alt=""> | `tv-stand` | TV-Möbel | Stauraum | 1.6 x 0.41 x 0.46 m | 4 |
| <img src="../../objects/items/wall-shelf/thumb.webp" width="48" alt=""> | `wall-shelf` | Wandregal | Stauraum | 1 x 0.25 x 1.8 m | 6 |
| <img src="../../objects/items/side-table/thumb.webp" width="48" alt=""> | `side-table` | Beistelltisch | Tisch | 0.45 x 0.45 x 0.55 m | 3 |
| <img src="../../objects/items/coffee-table/thumb.webp" width="48" alt=""> | `coffee-table` | Couchtisch | Tisch | 1.1 x 0.6 x 0.42 m | 6 |
| <img src="../../objects/items/dining-table/thumb.webp" width="48" alt=""> | `dining-table` | Esstisch | Tisch | 1.6 x 0.9 x 0.76 m | 5 |
| <img src="../../objects/items/round-table/thumb.webp" width="48" alt=""> | `round-table` | Runder Tisch | Tisch | 1.1 x 1.1 x 0.77 m | 3 |
| <img src="../../objects/items/desk/thumb.webp" width="48" alt=""> | `desk` | Schreibtisch | Tisch | 1.4 x 0.74 x 0.75 m | 10 |

</details>

<details>
<summary><b>Fische</b> (3)</summary>

|  | ID | Fisch | Wissenschaftlicher Name | Länge | Varianten |
|---|---|---|---|---|---|
| <img src="../../pond_fish/items/comet/thumb.webp" width="48" alt=""> | `comet` | Kometenschweif-Goldfisch | <i>Carassius auratus 'Comet'</i> | 0.18 m (0.07-0.3) | orange, sarasa, yellow, white, shubunkin |
| <img src="../../pond_fish/items/goldfish/thumb.webp" width="48" alt=""> | `goldfish` | Gewöhnlicher Goldfisch | <i>Carassius auratus</i> | 0.25 m (0.08-0.4) | orange, sarasa, yellow, white, red-cap, black |
| <img src="../../pond_fish/items/koi/thumb.webp" width="48" alt=""> | `koi` | Koi-Karpfen | <i>Cyprinus rubrofuscus</i> | 0.5 m (0.15-0.9) | kohaku, sanke, showa, tancho, benigoi, yamabuki-ogon, platinum-ogon, kigoi, chagoi, asagi, karasugoi |

</details>

<details>
<summary><b>Wege</b> (19)</summary>

|  | Weg | Art | Aufbau | Breite |
|---|---|---|---|---|
| <img src="../../paths/items/cobbles/thumb.webp" width="48" alt=""> | Altes Kopfsteinpflaster<br>`cobbles` | Fläche | verlegte Elemente | 2.5 m (0.6-10) |
| <img src="../../paths/items/asphalt/thumb.webp" width="48" alt=""> | Asphalt<br>`asphalt` | Fläche | durchgehend | 3 m (0.8-12) |
| <img src="../../paths/items/concrete/thumb.webp" width="48" alt=""> | Beton<br>`concrete` | Fläche | verlegte Elemente | 3 m (0.6-12) |
| <img src="../../paths/items/dirt/thumb.webp" width="48" alt=""> | Erdweg<br>`dirt` | Fläche | durchgehend | 3 m (0.6-12) |
| <img src="../../paths/items/tracks/thumb.webp" width="48" alt=""> | Grasweg<br>`tracks` | Fläche | Fahrspuren | 3 m (1.2-10) |
| <img src="../../paths/items/slabs/thumb.webp" width="48" alt=""> | Großformatplatten<br>`slabs` | Fläche | verlegte Elemente | 1.4 m (0.6-8) |
| <img src="../../paths/items/decking/thumb.webp" width="48" alt=""> | Holzdeck<br>`decking` | Fläche | verlegte Elemente | 1.4 m (0.6-6) |
| <img src="../../paths/items/gravel/thumb.webp" width="48" alt=""> | Kies<br>`gravel` | Fläche | durchgehend | 3 m (0.5-12) |
| <img src="../../paths/items/brick/thumb.webp" width="48" alt=""> | Klinkerpflaster<br>`brick` | Fläche | verlegte Elemente | 1.6 m (0.5-8) |
| <img src="../../paths/items/pavers/thumb.webp" width="48" alt=""> | Pflastersteine<br>`pavers` | Fläche | verlegte Elemente | 3 m (0.6-12) |
| <img src="../../paths/items/bark/thumb.webp" width="48" alt=""> | Rindenmulch<br>`bark` | Fläche | durchgehend | 1.2 m (0.4-5) |
| <img src="../../paths/items/pebbles/thumb.webp" width="48" alt=""> | Rollkies<br>`pebbles` | Fläche | durchgehend | 1.2 m (0.4-6) |
| <img src="../../paths/items/hoggin/thumb.webp" width="48" alt=""> | Sandgebundene Decke<br>`hoggin` | Fläche | durchgehend | 2 m (0.6-10) |
| <img src="../../paths/items/slate/thumb.webp" width="48" alt=""> | Schieferbruch<br>`slate` | Fläche | durchgehend | 1.2 m (0.4-6) |
| <img src="../../paths/items/exotic-decking/thumb.webp" width="48" alt=""> | Tropenholzdeck<br>`exotic-decking` | Fläche | verlegte Elemente | 1.4 m (0.6-6) |
| <img src="../../paths/items/log-rounds/thumb.webp" width="48" alt=""> | Holzscheiben<br>`log-rounds` | Modul | rund | 0.7 m (0.3-2) |
| <img src="../../paths/items/sleepers/thumb.webp" width="48" alt=""> | Landschaftsschwellen<br>`sleepers` | Modul | Platte | 1.2 m (0.5-3) |
| <img src="../../paths/items/stepping-stones/thumb.webp" width="48" alt=""> | Trittsteine<br>`stepping-stones` | Modul | rund, Halbmond | 0.5 m (0.3-1.2) |
| <img src="../../paths/items/stone-slabs/thumb.webp" width="48" alt=""> | Versetzte Platten<br>`stone-slabs` | Modul | Platte, Stein | 0.6 m (0.4-2.5) |

</details>

<details>
<summary><b>Terrassen</b> (12)</summary>

|  | Terrasse | Aufbau | Dicke |
|---|---|---|---|
| <img src="../../terraces/items/beige-tiles/thumb.webp" width="48" alt=""> | Beige Fliesen<br>`beige-tiles` | Elemente 0.45 x 0.45 m | 0.03 m |
| <img src="../../terraces/items/block-paving/thumb.webp" width="48" alt=""> | Betonpflaster<br>`block-paving` | Elemente 0.2 x 0.1 m | 0.06 m |
| <img src="../../terraces/items/composite-decking/thumb.webp" width="48" alt=""> | WPC-Dielen<br>`composite-decking` | Elemente 2.4 x 0.15 m | 0.1 m |
| <img src="../../terraces/items/concrete-slab/thumb.webp" width="48" alt=""> | Betonplatte<br>`concrete-slab` | Elemente 3 x 3 m | 0.05 m |
| <img src="../../terraces/items/crazy-paving/thumb.webp" width="48" alt=""> | Polygonalplatten<br>`crazy-paving` | Elemente 0.55 x 0.45 m, ungleichmäßig | 0.05 m |
| <img src="../../terraces/items/exotic-decking/thumb.webp" width="48" alt=""> | Tropenholzdielen<br>`exotic-decking` | Elemente 2.4 x 0.12 m | 0.12 m |
| <img src="../../terraces/items/painted/thumb.webp" width="48" alt=""> | Einfarbig<br>`painted` | durchgehend | 0.04 m |
| <img src="../../terraces/items/porcelain-tiles/thumb.webp" width="48" alt=""> | Feinsteinzeugfliesen<br>`porcelain-tiles` | Elemente 0.6 x 0.6 m | 0.03 m |
| <img src="../../terraces/items/slate-tiles/thumb.webp" width="48" alt=""> | Schieferplatten<br>`slate-tiles` | Elemente 0.8 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/terracotta-tiles/thumb.webp" width="48" alt=""> | Terrakottafliesen<br>`terracotta-tiles` | Elemente 0.2 x 0.2 m | 0.03 m |
| <img src="../../terraces/items/travertine/thumb.webp" width="48" alt=""> | Travertinplatten<br>`travertine` | Elemente 0.6 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/wood-decking/thumb.webp" width="48" alt=""> | Holzdielen<br>`wood-decking` | Elemente 2.4 x 0.15 m | 0.12 m |

</details>

<details>
<summary><b>Mauern</b> (13)</summary>

|  | Mauer | Aufbau | Abdeckung |
|---|---|---|---|
| <img src="../../walls/items/brick/thumb.webp" width="48" alt=""> | Ziegel<br>`brick` | Elemente 0.22 x 0.07 m | ja |
| <img src="../../walls/items/concrete-block/thumb.webp" width="48" alt=""> | Betonsteine<br>`concrete-block` | Elemente 0.5 x 0.2 m |  |
| <img src="../../walls/items/corten/thumb.webp" width="48" alt=""> | Cortenstahl<br>`corten` | durchgehend |  |
| <img src="../../walls/items/cut-stone/thumb.webp" width="48" alt=""> | Werkstein<br>`cut-stone` | Elemente 0.6 x 0.3 m | ja |
| <img src="../../walls/items/dry-stone/thumb.webp" width="48" alt=""> | Trockenmauer<br>`dry-stone` | Elemente 0.34 x 0.14 m, ungleichmäßig |  |
| <img src="../../walls/items/gabion/thumb.webp" width="48" alt=""> | Gabionen<br>`gabion` | Elemente 0.16 x 0.12 m, ungleichmäßig |  |
| <img src="../../walls/items/irregular-stone/thumb.webp" width="48" alt=""> | Unregelmäßige Trockenmauer<br>`irregular-stone` | unregelmäßige Steine, etwa 0.3 x 0.2 m |  |
| <img src="../../walls/items/irregular-stone-mortar/thumb.webp" width="48" alt=""> | Unregelmäßiger Bruchstein, verfugt<br>`irregular-stone-mortar` | unregelmäßige Steine, etwa 0.3 x 0.2 m | ja |
| <img src="../../walls/items/render/thumb.webp" width="48" alt=""> | Glattputz<br>`render` | durchgehend | ja |
| <img src="../../walls/items/roughcast/thumb.webp" width="48" alt=""> | Rauputz<br>`roughcast` | durchgehend | ja |
| <img src="../../walls/items/rubble-stone/thumb.webp" width="48" alt=""> | Bruchstein<br>`rubble-stone` | Elemente 0.3 x 0.2 m, ungleichmäßig | ja |
| <img src="../../walls/items/shuttered-concrete/thumb.webp" width="48" alt=""> | Schalbeton<br>`shuttered-concrete` | Elemente 2.4 x 0.6 m |  |
| <img src="../../walls/items/timber-sleepers/thumb.webp" width="48" alt=""> | Holzschwellen<br>`timber-sleepers` | Elemente 2.4 x 0.2 m |  |

</details>

<details>
<summary><b>Mauerabdeckungen</b> (9)</summary>

|  | Abdeckung | Aufbau | Höhe | Überstand | Abgekantete Ränder |
|---|---|---|---|---|---|
| <img src="../../copings/items/aluminium/thumb.webp" width="48" alt=""> | Aluminium-Mauerabdeckung<br>`aluminium` | durchgehend | 0.01 m | 0.03 m | 0.05 m |
| <img src="../../copings/items/brick/thumb.webp" width="48" alt=""> | Ziegel-Rollschicht<br>`brick` | Elemente 0.07 x 0.6 m | 0.07 m | 0.01 m |  |
| <img src="../../copings/items/concrete/thumb.webp" width="48" alt=""> | Betonabdeckung<br>`concrete` | Elemente 1 x 1 m | 0.06 m | 0.04 m |  |
| <img src="../../copings/items/corten/thumb.webp" width="48" alt=""> | Cortenstahl-Abdeckung<br>`corten` | durchgehend | 0.01 m | 0.02 m | 0.05 m |
| <img src="../../copings/items/flat-stone/thumb.webp" width="48" alt=""> | Steinplatten<br>`flat-stone` | Elemente 0.6 x 0.6 m | 0.05 m | 0.03 m |  |
| <img src="../../copings/items/slate/thumb.webp" width="48" alt=""> | Schiefer<br>`slate` | Elemente 0.4 x 0.6 m | 0.02 m | 0.03 m |  |
| <img src="../../copings/items/terracotta/thumb.webp" width="48" alt=""> | Terrakottaziegel<br>`terracotta` | Elemente 0.2 x 0.6 m | 0.04 m | 0.05 m |  |
| <img src="../../copings/items/timber/thumb.webp" width="48" alt=""> | Holzbohle<br>`timber` | Elemente 2.4 x 0.6 m | 0.04 m | 0.02 m |  |
| <img src="../../copings/items/zinc/thumb.webp" width="48" alt=""> | Zink-Mauerabdeckung<br>`zinc` | durchgehend | 0.01 m | 0.02 m | 0.04 m |

</details>

<details>
<summary><b>Zäune</b> (21)</summary>

|  | Zaun | Familie | Höhe | Dicke | Pfosten | Abdeckung |
|---|---|---|---|---|---|---|
| <img src="../../fences/items/hedge_bamboo/thumb.webp" width="48" alt=""> | Bambushecke<br>`hedge_bamboo` | Hecke | 2.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_box/thumb.webp" width="48" alt=""> | Buchsbaumhecke<br>`hedge_box` | Hecke | 0.6 m (0.3-4) | 0.4 m |  |  |
| <img src="../../fences/items/hedge_wild/thumb.webp" width="48" alt=""> | Gemischte Wildhecke<br>`hedge_wild` | Hecke | 1.6 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_photinia/thumb.webp" width="48" alt=""> | Glanzmispelhecke<br>`hedge_photinia` | Hecke | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_hornbeam/thumb.webp" width="48" alt=""> | Hainbuchenhecke<br>`hedge_hornbeam` | Hecke | 1.8 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge/thumb.webp" width="48" alt=""> | Hecke<br>`hedge` | Hecke | 1.8 m (0.3-4) | 0.6 m |  |  |
| <img src="../../fences/items/hedge_laurel/thumb.webp" width="48" alt=""> | Kirschlorbeerhecke<br>`hedge_laurel` | Hecke | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_leyland/thumb.webp" width="48" alt=""> | Leyland-Zypressenhecke<br>`hedge_leyland` | Hecke | 2.5 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_privet/thumb.webp" width="48" alt=""> | Ligusterhecke<br>`hedge_privet` | Hecke | 1.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_thuja/thumb.webp" width="48" alt=""> | Thujahecke<br>`hedge_thuja` | Hecke | 2 m (0.3-4) | 0.8 m |  |  |
| <img src="../../fences/items/gabion/thumb.webp" width="48" alt=""> | Gabionen<br>`gabion` | blickdicht | 1 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/wood/thumb.webp" width="48" alt=""> | Holz<br>`wood` | blickdicht | 1.8 m (0.5-3) | 0.04 m | ja |  |
| <img src="../../fences/items/wall/thumb.webp" width="48" alt=""> | Mauer<br>`wall` | blickdicht | 1.2 m (0.3-3) | 0.2 m |  | ja |
| <img src="../../fences/items/reed/thumb.webp" width="48" alt=""> | Schilfmatten<br>`reed` | blickdicht | 1.5 m (0.5-3) | 0.02 m | ja |  |
| <img src="../../fences/items/wall_stone/thumb.webp" width="48" alt=""> | Steinmauer<br>`wall_stone` | blickdicht | 1.2 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/composite/thumb.webp" width="48" alt=""> | WPC-Latten<br>`composite` | blickdicht | 1.8 m (0.5-3) | 0.04 m | ja |  |
| <img src="../../fences/items/wall_brick/thumb.webp" width="48" alt=""> | Ziegelmauer<br>`wall_brick` | blickdicht | 1.2 m (0.3-3) | 0.22 m |  | ja |
| <img src="../../fences/items/panel/thumb.webp" width="48" alt=""> | Doppelstabmatten<br>`panel` | durchsichtig (Gitter) | 1.2 m (0.5-3) | 0 m | ja |  |
| <img src="../../fences/items/mesh/thumb.webp" width="48" alt=""> | Maschendraht<br>`mesh` | durchsichtig (Maschendraht) | 1.5 m (0.5-3) | 0 m | ja |  |
| <img src="../../fences/items/picket/thumb.webp" width="48" alt=""> | Lattenzaun<br>`picket` | durchsichtig (Stäbe) | 1 m (0.4-2) | 0 m | ja |  |
| <img src="../../fences/items/iron/thumb.webp" width="48" alt=""> | Schmiedeeisen<br>`iron` | durchsichtig (Stäbe) | 1.5 m (0.5-3) | 0 m | ja |  |

</details>

<details>
<summary><b>Regner</b> (11)</summary>

| Regner | Marke | Strahl | Reichweite | Sektor |
|---|---|---|---|---|
| PGJ-04<br>`hunter-pgj-04` | Hunter | Getrieberegner | 9 m (4.3-11.6) | 40-360° |
| PGP Ultra<br>`hunter-pgp-ultra` | Hunter | Getrieberegner | 11 m (4.9-14) | 50-360° |
| SRM-04<br>`hunter-srm-04` | Hunter | Getrieberegner | 8.5 m (4-10.7) | 40-360° |
| MP Rotator MP1000<br>`hunter-mp1000` | Hunter | Rotationsdüse | 4 m (2.5-4.5) | 90-360° |
| MP Rotator MP2000<br>`hunter-mp2000` | Hunter | Rotationsdüse | 5.5 m (4-6.4) | 90-360° |
| MP Rotator MP3000<br>`hunter-mp3000` | Hunter | Rotationsdüse | 8.5 m (6.7-9.1) | 90-360° |
| Pro-Spray PSU-04-10A<br>`hunter-psu-04-10a` | Hunter | Sprühdüse | 3 m (2.3-3) | 1-360° |
| Pro-Spray PSU-04-12A<br>`hunter-psu-04-12a` | Hunter | Sprühdüse | 3.7 m (2.8-3.7) | 1-360° |
| Pro-Spray PSU-04-15A<br>`hunter-psu-04-15a` | Hunter | Sprühdüse | 4.6 m (3.4-4.6) | 1-360° |
| Pro-Spray PSU-04-17A<br>`hunter-psu-04-17a` | Hunter | Sprühdüse | 5.2 m (3.9-5.2) | 1-360° |
| Pro-Spray PSU-04-8A<br>`hunter-psu-04-8a` | Hunter | Sprühdüse | 2.4 m (1.8-2.4) | 1-360° |

</details>

<details>
<summary><b>Leuchten</b> (8)</summary>

| Leuchte | Marke | Art | Höhe | Kopf | Lichtkegel |
|---|---|---|---|---|---|
| Recessed spot<br>`recessed` |  | Einbauleuchte | 0.02 m | 0.12 m | nach oben |
| Spike spot<br>`stake` |  | Erdspieß | 0.35 m | 0.09 m | nach oben |
| Lamp post<br>`lamppost` |  | Mastleuchte | 3 m | 0.26 m | nach unten |
| Bollard<br>`bollard` |  | Poller | 0.7 m | 0.12 m | nach unten |
| Spot<br>`spot` |  | Strahler | 0.1 m | 0.1 m | nach oben |
| Wall light<br>`wall` |  | Wandleuchte | 0.14 m | 0.12 m | nach oben |
| Hue Lily<br>`hue-lily` | Philips Hue | Erdspieß | 0.4 m | 0.08 m | nach oben |
| Hue Calla<br>`hue-calla` | Philips Hue | Poller | 0.77 m | 0.11 m | nach unten |

</details>

<details>
<summary><b>Solarmodule</b> (8)</summary>

| Modul | Marke | Abmessungen | Leistung | Wirkungsgrad |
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
<summary><b>Fahrzeuge</b> (7)</summary>

| Silhouette | Abmessungen | Radstand | Dach |
|---|---|---|---|
| Cabrio<br>`convertible` | 4.7 × 1.85 × 1.38 m | 2.85 m | Stoffverdeck |
| Coupé<br>`coupe` | 4.7 × 1.85 × 1.38 m | 2.85 m | fest |
| Kleinwagen<br>`city-car` | 3.85 × 1.73 × 1.5 m | 2.5 m | fest |
| Kombi<br>`estate` | 4.75 × 1.83 × 1.46 m | 2.85 m | fest |
| Kompaktwagen<br>`hatchback` | 4.32 × 1.8 × 1.45 m | 2.67 m | fest |
| Limousine<br>`sedan` | 4.75 × 1.83 × 1.44 m | 2.85 m | fest |
| SUV<br>`suv` | 4.72 × 1.89 × 1.68 m | 2.86 m | fest |

</details>

<details>
<summary><b>Materialien</b> (20)</summary>

|  | Material | Familie | Oberfläche |
|---|---|---|---|
| <img src="../../materials/items/oak-boards/thumb.webp" width="48" alt=""> | Eichendielen<br>`oak-boards` | Holz | matt |
| <img src="../../materials/items/light-oak/thumb.webp" width="48" alt=""> | Helle Eiche<br>`light-oak` | Holz | matt |
| <img src="../../materials/items/pine/thumb.webp" width="48" alt=""> | Kiefer<br>`pine` | Holz | matt |
| <img src="../../materials/items/walnut/thumb.webp" width="48" alt=""> | Nussbaum<br>`walnut` | Holz | matt |
| <img src="../../materials/items/rattan/thumb.webp" width="48" alt=""> | Rattan<br>`rattan` | Holz | matt |
| <img src="../../materials/items/white-ceramic/thumb.webp" width="48" alt=""> | Weiße Keramik<br>`white-ceramic` | Keramik | glänzend |
| <img src="../../materials/items/white-plastic/thumb.webp" width="48" alt=""> | Weißer Kunststoff<br>`white-plastic` | Kunststoff | seidenmatt |
| <img src="../../materials/items/black-lacquer/thumb.webp" width="48" alt=""> | Schwarzlack<br>`black-lacquer` | Lack | glänzend |
| <img src="../../materials/items/white-lacquer/thumb.webp" width="48" alt=""> | Weißlack<br>`white-lacquer` | Lack | glänzend |
| <img src="../../materials/items/cognac-leather/thumb.webp" width="48" alt=""> | Cognacfarbenes Leder<br>`cognac-leather` | Leder | seidenmatt |
| <img src="../../materials/items/black-leather/thumb.webp" width="48" alt=""> | Schwarzes Leder<br>`black-leather` | Leder | seidenmatt |
| <img src="../../materials/items/brushed-steel/thumb.webp" width="48" alt=""> | Gebürsteter Edelstahl<br>`brushed-steel` | Metall | seidenmatt, metallisch |
| <img src="../../materials/items/black-metal/thumb.webp" width="48" alt=""> | Mattschwarzes Metall<br>`black-metal` | Metall | matt, metallisch |
| <img src="../../materials/items/brass/thumb.webp" width="48" alt=""> | Messing<br>`brass` | Metall | glänzend, metallisch |
| <img src="../../materials/items/black-granite/thumb.webp" width="48" alt=""> | Schwarzer Granit<br>`black-granite` | Stein | glänzend |
| <img src="../../materials/items/white-marble/thumb.webp" width="48" alt=""> | Weißer Marmor<br>`white-marble` | Stein | glänzend |
| <img src="../../materials/items/beige-linen/thumb.webp" width="48" alt=""> | Beiges Leinen<br>`beige-linen` | Stoff | matt |
| <img src="../../materials/items/blue-velvet/thumb.webp" width="48" alt=""> | Blauer Samt<br>`blue-velvet` | Stoff | matt |
| <img src="../../materials/items/grey-fabric/thumb.webp" width="48" alt=""> | Grauer Stoff<br>`grey-fabric` | Stoff | matt |
| <img src="../../materials/items/green-velvet/thumb.webp" width="48" alt=""> | Grüner Samt<br>`green-velvet` | Stoff | matt |

</details>

<!-- catalog:end -->

## Entwicklung

```
pip install -r requirements.txt
pre-commit install                       # same checks as the CI, before each commit
python scripts/validate.py               # schemas and rules
python scripts/render_previews.py        # pictures of the entries that have none
pytest --cov=scripts --cov=client --cov-fail-under=100
```

## Lizenz

Katalogdaten und Bilder: CC BY 4.0. Skripte und Schemas: MIT. Siehe
[LICENSE.md](../../LICENSE.md).
