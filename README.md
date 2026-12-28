# house-catalog
> <a href="https://elwinmage.github.io/elwintech/en/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Part of [**ElwinTech**](https://elwinmage.github.io/elwintech/en/) — the whole house in Home Assistant, with its animated 3D view: building, water, aquarium, maintenance and infrastructure.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/house-catalog.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/house-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/house-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/blob/main/LICENSE.md)

**Supported languages:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](doc/fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](doc/es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](doc/de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](doc/pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](doc/pt/README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](doc/it/README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](doc/nl/README.nl.md)

<p align="center">
<img src="trees/items/cherry-tree/image.webp" width="150" alt="">
<img src="pond_fish/items/koi/image.webp" width="150" alt="">
<img src="paths/items/stepping-stones/image.webp" width="150" alt="">
<img src="walls/items/dry-stone/image.webp" width="150" alt="">
<img src="fences/items/hedge/image.webp" width="150" alt="">
</p>

Data catalog of the [house view](https://github.com/Elwinmage/ha-house-view-component)
for Home Assistant: the trees and the objects it draws around and inside the
house, the fish of its ponds, what its paths, its terraces and its low walls
are made of and capped with, its kinds of fences, the sprinklers of its
watering circuits and the silhouettes of the cars parked in front of it. Adding
a tree species, a piece of furniture, a fish, a kind of path, a terrace
surface, a wall facing, a coping, a fence, a model of sprinkler or a silhouette
of car is a pull request here, not a new release of the integration or of the card.

| Section | Content | Downloaded by | Shown by |
|---|---|---|---|
| `trees` | trees, shrubs and plants of the water (water lily, lotus): a simple shape and up to four renderings, one per season | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `objects` | furniture, appliances (fridges and freezers whose door opens) and outdoor objects, and the cameras with their angle of view, made of a few simple solids | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `pond_fish` | pond fish: a body, its fins and its colour varieties | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `paths` | what a drive or a garden path is made of: a surface, or modules set one after another | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `terraces` | what a terrace, a patio or a deck is covered with: decking, tiles, stone, concrete | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `walls` | what a low wall or a retaining wall is faced with: render, stone, brick, and its coping | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `copings` | what caps a low wall, whatever it is faced with: stone slabs, bricks on edge, tiles, a folded metal sheet | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `fences` | kinds of fences: height, thickness, posts, see-through or solid, hedges | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `sprinklers` | models of lawn sprinkler: what they throw, how far they reach, the arc they cover | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `vehicles` | silhouettes of cars: a few lengths, and how the body is shared out between bonnet, windows, roof and boot | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `materials` | what the parts of a placed piece of furniture may be covered with: woods, fabrics, leathers, stones, metals, painted from a few numbers | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |

The catalog follows the conventions of
[reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog): one folder
per entry, JSON Schemas, one release per section, and the same release format,
so that the [catalog editor](https://github.com/Elwinmage/catalog-editor) and
the catalog client handle its sections like any other, once declared to them.
See [doc/consumers.md](doc/consumers.md).

Entries are **data only**: no 3D model, no texture. A tree is a few numbers
and colours, an object a list of boxes, cylinders, spheres and cones; the card
draws them itself, in its own style, and a whole section weighs a few
kilobytes. See [doc/format.md](doc/format.md).

## Layout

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

A folder name is the entry id. Ids are **stable**: house views refer to them,
so an entry is never renamed, only removed.

## Trees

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

- `shape`: `round` (a crown of leafy clumps: oak, birch, fruit trees, a
  shrub), `conical` (stacked cones, tapering all the way down: spruce, fir),
  `columnar` (a column of foliage down to the ground, rounded off at the top:
  yew, cypress, thuja), `weeping` (a low dome with curtains of branches hanging
  from it: weeping willow) or `palm` (a bare trunk and a tuft of fronds: date
  palm, coconut palm).
- Sizes are in metres, for a tree of the default `height`; the card scales
  the whole tree to the height chosen when it is placed, within `min` and `max`.
- `seasons`: up to four renderings. `summer` is mandatory; a missing season is
  drawn like summer (enough for most evergreens). Each one gives the colour of
  the `foliage`, its `density` (1 fills the crown, 0 leaves bare branches) and
  optional `flowers`, `fruits` and `fallen` leaves or petals, each with a
  colour and an amount. The card blends from one season to the next.
- `varieties`: colours a tree comes in, chosen when it is planted: each has an
  `id`, a `name` and the colour of its `flowers` and/or `fruits` (a red, a
  yellow or a green apple). Without a choice, the colours of `seasons` apply.
- `evergreen`: keeps its foliage in winter. A deciduous tree should give its
  four seasons.
- `keywords`: words naming the tree in a Sweet Home 3D plan, so that a plant of
  the plan is drawn with it.

## Objects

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

- An object stands on the ground, **centred on its footprint**, its front
  toward +z; x is the width, y the height, z the depth, in metres.
- `parts`: `box`, `cylinder`, `sphere` or `cone`, each with its three sizes,
  the position of its centre (`x`, `z`), the `elevation` of its bottom and
  optional rotations (`yaw`, `pitch`, `roll`, in degrees).
- `tint`: the part takes the colour chosen for the object when it is placed
  (the colour of a piece of furniture of the plan, for instance).
- The size of an object is the one of its parts; it is not written twice.

## Fish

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

- The card draws the fish itself, mostly seen from above: `body` sizes are
  shares of the `length` (metres, snout to tail).
- `varieties`: the colour of the body (`base`), optionally of the flanks
  (`belly`) and of the fins, `metallic` scales, and `patches` (colour, share
  of the back covered, size, place). Each fish of a pond gets a robe of its
  own from its variety; a pond can also give colours of its own.
- `swim`: cruising speed, the depth kept in warm water, schooling.

## Paths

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

- A path is laid along a centre line and is `width` metres wide; `draft` is
  the colour it is drawn in on the overlay of the editor.
- `kind: surface` is an unbroken strip. Its texture is painted from numbers
  alone -- base colour, `grain`, `speckles` (coloured grains, `stretch` turning
  a pebble into a chip of bark or a shard of slate), `joints` (the units of a
  laid surface: pavers, slabs, boards) and `wheels` (two ruts worn across a
  grass track) -- so a surface added here needs no line of code in the card.
- `kind: module` sets elements one after another, the ground showing between
  them: `shapes` (`round`, `half-moon`, `slab`, `oval`, `stone`), `size` along
  then across, `thickness`, `gap`, and the `colors` they are taken from.
  `vary` is how much they differ from one another, so no two are quite alike.
- Stepping stones, landscape sleepers and log rounds are the same `module`
  family under different numbers: a sleeper is a long `slab`, a log round a
  thick `round`.

## Terraces, walls, copings and fences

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

These sections share one `surface`: the painted texture of a path
`surface`, without the wheel ruts, and with `vary` in its `joints` for units
of uneven length (the stones of a coursed rubble wall). With
`"pattern": "irregular"` the joints have no rows at all: stones of uneven
shapes and sizes fitted into one another, some of them in other `tints`, each
one bulging by its `relief` (a wall of stones as they came, a crazy paving).
`draft` is the colour of the entry on the overlay of the editor.

- A **terrace** (`terraces`) is laid flat over the outline the user draws, the
  ground levelled under it: `thickness` is how far it stands over that ground,
  and the rows of the `surface` run across the laying direction the user gives
  it, so the boards of a deck follow that direction.
- A **wall** (`walls`) is the facing of a low wall or of a retaining wall. The
  `surface` is seen on its upright faces, a row being a course: `cell` gives
  the height of a stone first, then its length. `coping` caps it (`color`,
  `height`, `overhang`).
- A **coping** (`copings`) is what the user caps a wall with in place of the
  capping of its facing, or on a facing that has none: `surface`, `height`
  above the top of the wall, `overhang` on each side and `drop`, how far its
  edges come down over the faces (a folded metal sheet). A row of its
  `surface` runs along the wall: `cell` gives the depth of a row across the
  wall first -- deeper than the coping is wide for one unit across, a brick on
  edge or a slab --, then the length of a unit along the wall. It has no
  `draft`: it is not drawn on the overlay.
- A **fence** (`fences`) is a kind of fence, one per side of a property:
  `height` (the usual one and the bounds offered), `thickness` (0 for a
  sheet), `surface`, and `posts` (`color`, `spacing`, `size`). `open` makes it
  see-through -- `pattern` `mesh` (wire netting in diamonds), `grid` (welded
  panel) or `bars` (bars between two rails), `pitch` between two wires and
  `fill`, the share of the sheet they cover -- and `foliage` makes it a
  hedge, with an uneven top. The `draft` colours of the fences all differ:
  they tell the sides of a fence apart while it is edited.

## Pictures

`scripts/render_previews.py` draws `image.webp` and `thumb.webp` from the
descriptor, with the same reading of the format as the card: the picture of a
tree shows its four seasons (spring, summer / autumn, winter), the one of a
fish every variety, seen from above, and the one of a path a piece of it seen
from straight above, at its real scale. A terrace is a square of it seen from
above, a wall a piece of it seen from the front with its coping, and a fence a
run of it at its usual height, with its posts. A photo or a drawing of your
own may replace them.

## Catalog content

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Trees</b> (114)</summary>

|  | Tree | Botanical name | Shape | Foliage | Height | Seasons |
|---|---|---|---|---|---|---|
| <img src="trees/items/actinidia-arguta/thumb.webp" width="48" alt=""> | Hardy kiwi<br>`actinidia-arguta` | <i>Actinidia arguta 'Issai'</i> | round | deciduous | 5 m (2.25-8) | 4 seasons |
| <img src="trees/items/agapanthus-columba/thumb.webp" width="48" alt=""> | Blue agapanthus<br>`agapanthus-columba` | <i>Agapanthus 'Columba'</i> | columnar | deciduous | 0.7 m (0.32-1.12) | 4 seasons |
| <img src="trees/items/agapanthus-glacier-stream/thumb.webp" width="48" alt=""> | White agapanthus<br>`agapanthus-glacier-stream` | <i>Agapanthus 'Glacier Stream'</i> | columnar | deciduous | 0.9 m (0.41-1.44) | 4 seasons |
| <img src="trees/items/allium-neapolitanum/thumb.webp" width="48" alt=""> | Naples garlic<br>`allium-neapolitanum` | <i>Allium neapolitanum</i> | round | deciduous | 0.4 m (0.18-0.64) | 4 seasons |
| <img src="trees/items/allium-schoenoprasum-corsican-white/thumb.webp" width="48" alt=""> | Chives 'Corsican White'<br>`allium-schoenoprasum-corsican-white` | <i>Allium schoenoprasum 'Corsican White'</i> | round | deciduous | 0.3 m (0.14-0.48) | 4 seasons |
| <img src="trees/items/althaea-officinalis/thumb.webp" width="48" alt=""> | Marshmallow<br>`althaea-officinalis` | <i>Althaea officinalis</i> | round | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/amelanchier-ovalis/thumb.webp" width="48" alt=""> | Snowy mespilus<br>`amelanchier-ovalis` | <i>Amelanchier ovalis</i> | round | deciduous | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/apple-tree/thumb.webp" width="48" alt=""> | Apple tree<br>`apple-tree` | <i>Malus domestica</i> | round | deciduous | 5 m (2.5-9) | 4 seasons |
| <img src="trees/items/apricot-tree/thumb.webp" width="48" alt=""> | Apricot tree<br>`apricot-tree` | <i>Prunus armeniaca</i> | round | deciduous | 4.5 m (2-8) | 4 seasons |
| <img src="trees/items/artemisia-abrotanum/thumb.webp" width="48" alt=""> | Southernwood<br>`artemisia-abrotanum` | <i>Artemisia abrotanum</i> | round | evergreen | 1 m (0.45-1.6) | 4 seasons |
| <img src="trees/items/aubrieta-mesange-bleue/thumb.webp" width="48" alt=""> | Aubretia 'Mésange Bleue'<br>`aubrieta-mesange-bleue` | <i>Aubrieta 'Mésange Bleue'</i> | round | evergreen | 0.15 m (0.1-0.24) | 4 seasons |
| <img src="trees/items/ballota-pseudodictamnus/thumb.webp" width="48" alt=""> | False dittany<br>`ballota-pseudodictamnus` | <i>Ballota pseudodictamnus</i> | round | evergreen | 0.6 m (0.27-0.96) | 4 seasons |
| <img src="trees/items/brassica-oleracea-daubenton/thumb.webp" width="48" alt=""> | Perennial kale<br>`brassica-oleracea-daubenton` | <i>Brassica oleracea var. ramosa</i> | columnar | evergreen | 0.9 m (0.41-1.44) | 4 seasons |
| <img src="trees/items/buddleja-davidii-nanho-blue/thumb.webp" width="48" alt=""> | Butterfly bush 'Nanho Blue'<br>`buddleja-davidii-nanho-blue` | <i>Buddleja davidii 'Nanho Blue'</i> | round | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/buddleja-lochinch/thumb.webp" width="48" alt=""> | Butterfly bush 'Lochinch'<br>`buddleja-lochinch` | <i>Buddleja x fallowiana 'Lochinch'</i> | round | deciduous | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/campanula-portenschlagiana/thumb.webp" width="48" alt=""> | Dalmatian bellflower<br>`campanula-portenschlagiana` | <i>Campanula portenschlagiana</i> | round | deciduous | 0.15 m (0.1-0.24) | 4 seasons |
| <img src="trees/items/canary-palm/thumb.webp" width="48" alt=""> | Canary Island date palm<br>`canary-palm` | <i>Phoenix canariensis</i> | palm | evergreen | 9 m (3-20) | 4 seasons |
| <img src="trees/items/cephalaria-gigantea/thumb.webp" width="48" alt=""> | Giant scabious<br>`cephalaria-gigantea` | <i>Cephalaria gigantea</i> | columnar | deciduous | 2 m (0.9-3.2) | 4 seasons |
| <img src="trees/items/cerastium-tomentosum/thumb.webp" width="48" alt=""> | Snow-in-summer<br>`cerastium-tomentosum` | <i>Cerastium tomentosum</i> | round | evergreen | 0.15 m (0.1-0.24) | 4 seasons |
| <img src="trees/items/cherry-tree/thumb.webp" width="48" alt=""> | Cherry tree<br>`cherry-tree` | <i>Prunus avium</i> | round | deciduous | 7 m (3-15) | 4 seasons |
| <img src="trees/items/chimonanthus-praecox/thumb.webp" width="48" alt=""> | Wintersweet<br>`chimonanthus-praecox` | <i>Chimonanthus praecox</i> | round | deciduous | 2.5 m (1.12-4) | 4 seasons |
| <img src="trees/items/coconut-palm/thumb.webp" width="48" alt=""> | Coconut palm<br>`coconut-palm` | <i>Cocos nucifera</i> | palm | evergreen | 13 m (4-28) | 4 seasons |
| <img src="trees/items/corylus-maxima-purpurea/thumb.webp" width="48" alt=""> | Purple filbert<br>`corylus-maxima-purpurea` | <i>Corylus maxima 'Purpurea'</i> | columnar | deciduous | 5 m (2.25-8) | 4 seasons |
| <img src="trees/items/cotoneaster-lacteus/thumb.webp" width="48" alt=""> | Milkflower cotoneaster<br>`cotoneaster-lacteus` | <i>Cotoneaster lacteus</i> | round | evergreen | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/cynara-scolymus/thumb.webp" width="48" alt=""> | Globe artichoke<br>`cynara-scolymus` | <i>Cynara scolymus</i> | round | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/date-palm/thumb.webp" width="48" alt=""> | Date palm<br>`date-palm` | <i>Phoenix dactylifera</i> | palm | evergreen | 12 m (4-25) | 4 seasons |
| <img src="trees/items/diospyros-kaki/thumb.webp" width="48" alt=""> | Persimmon<br>`diospyros-kaki` | <i>Diospyros kaki 'Nikita's Gift'</i> | round | deciduous | 5 m (2.25-8) | 4 seasons |
| <img src="trees/items/dryopteris-filix-mas/thumb.webp" width="48" alt=""> | Male fern<br>`dryopteris-filix-mas` | <i>Dryopteris filix-mas</i> | columnar | deciduous | 1 m (0.45-1.6) | 4 seasons |
| <img src="trees/items/elaeagnus-ebbingei/thumb.webp" width="48" alt=""> | Ebbing's silverberry<br>`elaeagnus-ebbingei` | <i>Elaeagnus x ebbingei</i> | round | evergreen | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/elder/thumb.webp" width="48" alt=""> | Black elder<br>`elder` | <i>Sambucus nigra</i> | round | deciduous | 4 m (2-7) | 4 seasons |
| <img src="trees/items/erigeron-karvinskianus/thumb.webp" width="48" alt=""> | Mexican fleabane<br>`erigeron-karvinskianus` | <i>Erigeron karvinskianus</i> | round | deciduous | 0.2 m (0.1-0.32) | 4 seasons |
| <img src="trees/items/erysimum-bowles-mauve/thumb.webp" width="48" alt=""> | Perennial wallflower 'Bowles Mauve'<br>`erysimum-bowles-mauve` | <i>Erysimum 'Bowles Mauve'</i> | round | evergreen | 0.9 m (0.41-1.44) | 4 seasons |
| <img src="trees/items/eucalyptus/thumb.webp" width="48" alt=""> | Eucalyptus<br>`eucalyptus` | <i>Eucalyptus globulus</i> | round | evergreen | 14 m (6-30) | summer |
| <img src="trees/items/foeniculum-vulgare/thumb.webp" width="48" alt=""> | Fennel<br>`foeniculum-vulgare` | <i>Foeniculum vulgare</i> | columnar | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/fuchsia-regia-reitzii/thumb.webp" width="48" alt=""> | Hardy climbing fuchsia<br>`fuchsia-regia-reitzii` | <i>Fuchsia regia subsp. reitzii</i> | round | deciduous | 1.25 m (0.56-2) | 4 seasons |
| <img src="trees/items/gaura-lindheimeri-blanche/thumb.webp" width="48" alt=""> | White gaura 'Blanche'<br>`gaura-lindheimeri-blanche` | <i>Gaura lindheimeri 'Blanche'</i> | columnar | deciduous | 1.2 m (0.54-1.92) | 4 seasons |
| <img src="trees/items/gaura-lindheimeri-brise-fraiche/thumb.webp" width="48" alt=""> | White gaura 'Brise Fraîche'<br>`gaura-lindheimeri-brise-fraiche` | <i>Gaura lindheimeri 'Brise Fraîche'</i> | columnar | deciduous | 0.9 m (0.41-1.44) | 4 seasons |
| <img src="trees/items/geranium-macrorrhizum-spessart/thumb.webp" width="48" alt=""> | Bigroot geranium 'Spessart'<br>`geranium-macrorrhizum-spessart` | <i>Geranium macrorrhizum 'Spessart'</i> | round | evergreen | 0.3 m (0.14-0.48) | 4 seasons |
| <img src="trees/items/helichrysum-italicum/thumb.webp" width="48" alt=""> | Curry plant<br>`helichrysum-italicum` | <i>Helichrysum italicum 'Miel & Curry'</i> | round | evergreen | 0.5 m (0.23-0.8) | 4 seasons |
| <img src="trees/items/helleborus-foetidus/thumb.webp" width="48" alt=""> | Stinking hellebore<br>`helleborus-foetidus` | <i>Helleborus foetidus</i> | columnar | evergreen | 0.8 m (0.36-1.28) | 4 seasons |
| <img src="trees/items/hemerocallis-citrina/thumb.webp" width="48" alt=""> | Citron daylily<br>`hemerocallis-citrina` | <i>Hemerocallis citrina</i> | round | deciduous | 0.9 m (0.41-1.44) | 4 seasons |
| <img src="trees/items/hemerocallis-gentle-shepherd/thumb.webp" width="48" alt=""> | Daylily 'Gentle Shepherd'<br>`hemerocallis-gentle-shepherd` | <i>Hemerocallis 'Gentle Shepherd'</i> | columnar | deciduous | 0.8 m (0.36-1.28) | 4 seasons |
| <img src="trees/items/hemerocallis-white-temptation/thumb.webp" width="48" alt=""> | Daylily 'White Temptation'<br>`hemerocallis-white-temptation` | <i>Hemerocallis 'White Temptation'</i> | columnar | deciduous | 0.8 m (0.36-1.28) | 4 seasons |
| <img src="trees/items/hyssopus-officinalis/thumb.webp" width="48" alt=""> | Hyssop<br>`hyssopus-officinalis` | <i>Hyssopus officinalis</i> | round | deciduous | 0.6 m (0.27-0.96) | 4 seasons |
| <img src="trees/items/japanese-cherry/thumb.webp" width="48" alt=""> | Japanese flowering cherry<br>`japanese-cherry` | <i>Prunus serrulata</i> | round | deciduous | 6 m (3-10) | 4 seasons |
| <img src="trees/items/judas-tree/thumb.webp" width="48" alt=""> | Judas tree<br>`judas-tree` | <i>Cercis siliquastrum</i> | round | deciduous | 6 m (3-10) | 4 seasons |
| <img src="trees/items/knautia-macedonica-mars-midget/thumb.webp" width="48" alt=""> | Macedonian scabious<br>`knautia-macedonica-mars-midget` | <i>Knautia macedonica 'Mars Midget'</i> | columnar | evergreen | 0.7 m (0.32-1.12) | 4 seasons |
| <img src="trees/items/levisticum-officinale/thumb.webp" width="48" alt=""> | Lovage<br>`levisticum-officinale` | <i>Levisticum officinale</i> | columnar | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/leycesteria-formosa/thumb.webp" width="48" alt=""> | Pheasant berry<br>`leycesteria-formosa` | <i>Leycesteria formosa</i> | round | deciduous | 2 m (0.9-3.2) | 4 seasons |
| <img src="trees/items/ligustrum-obtusifolium-ilvomassi/thumb.webp" width="48" alt=""> | Border privet 'Ilvomassi'<br>`ligustrum-obtusifolium-ilvomassi` | <i>Ligustrum obtusifolium 'Ilvomassi'</i> | round | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/ligustrum-vulgare/thumb.webp" width="48" alt=""> | Wild privet<br>`ligustrum-vulgare` | <i>Ligustrum vulgare</i> | round | deciduous | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/lonicera-fragrantissima/thumb.webp" width="48" alt=""> | Winter honeysuckle<br>`lonicera-fragrantissima` | <i>Lonicera fragrantissima</i> | round | deciduous | 2.5 m (1.12-4) | 4 seasons |
| <img src="trees/items/lonicera-kamtschatica/thumb.webp" width="48" alt=""> | Honeyberry<br>`lonicera-kamtschatica` | <i>Lonicera kamtschatica</i> | round | deciduous | 1.3 m (0.59-2.08) | 4 seasons |
| <img src="trees/items/lotus/thumb.webp" width="48" alt=""> | Lotus<br>`lotus` | <i>Nelumbo nucifera</i> | emergent | deciduous | 1.1 m (0.5-2) | 4 seasons |
| <img src="trees/items/melissa-officinalis/thumb.webp" width="48" alt=""> | Lemon balm<br>`melissa-officinalis` | <i>Melissa officinalis</i> | round | deciduous | 0.8 m (0.36-1.28) | 4 seasons |
| <img src="trees/items/miscanthus-sinensis-zebrinus/thumb.webp" width="48" alt=""> | Zebra grass<br>`miscanthus-sinensis-zebrinus` | <i>Miscanthus sinensis 'Zebrinus'</i> | columnar | deciduous | 1.6 m (0.72-2.56) | 4 seasons |
| <img src="trees/items/monarda-beauty-of-cobham/thumb.webp" width="48" alt=""> | Bergamot 'Beauty of Cobham'<br>`monarda-beauty-of-cobham` | <i>Monarda fistulosa 'Beauty of Cobham'</i> | columnar | deciduous | 0.9 m (0.41-1.44) | 4 seasons |
| <img src="trees/items/monarda-gardenview-scarlet/thumb.webp" width="48" alt=""> | Bergamot 'Gardenview Scarlet'<br>`monarda-gardenview-scarlet` | <i>Monarda fistulosa 'Gardenview Scarlet'</i> | round | deciduous | 0.8 m (0.36-1.28) | 4 seasons |
| <img src="trees/items/musa-basjoo/thumb.webp" width="48" alt=""> | Japanese banana<br>`musa-basjoo` | <i>Musa basjoo 'Dajiao'</i> | palm | evergreen | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/myrtus-communis/thumb.webp" width="48" alt=""> | Common myrtle<br>`myrtus-communis` | <i>Myrtus communis</i> | round | evergreen | 2 m (0.9-3.2) | 4 seasons |
| <img src="trees/items/myrtus-communis-variegata/thumb.webp" width="48" alt=""> | Variegated myrtle<br>`myrtus-communis-variegata` | <i>Myrtus communis 'Variegata'</i> | round | evergreen | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/nepeta-subsessilis/thumb.webp" width="48" alt=""> | Japanese catmint<br>`nepeta-subsessilis` | <i>Nepeta subsessilis</i> | columnar | deciduous | 1.2 m (0.54-1.92) | 4 seasons |
| <img src="trees/items/norway-spruce/thumb.webp" width="48" alt=""> | Norway spruce<br>`norway-spruce` | <i>Picea abies</i> | conical | evergreen | 14 m (4-35) | 4 seasons |
| <img src="trees/items/oak/thumb.webp" width="48" alt=""> | Oak<br>`oak` | <i>Quercus robur</i> | round | deciduous | 9 m (4-25) | 4 seasons |
| <img src="trees/items/oleander/thumb.webp" width="48" alt=""> | Oleander<br>`oleander` | <i>Nerium oleander</i> | round | evergreen | 3 m (1-6) | 4 seasons |
| <img src="trees/items/olive/thumb.webp" width="48" alt=""> | Olive tree<br>`olive` | <i>Olea europaea</i> | round | evergreen | 5 m (2-12) | 4 seasons |
| <img src="trees/items/origanum-vulgare/thumb.webp" width="48" alt=""> | Oregano<br>`origanum-vulgare` | <i>Origanum vulgare</i> | round | deciduous | 0.4 m (0.18-0.64) | 4 seasons |
| <img src="trees/items/osmanthus-burkwoodii/thumb.webp" width="48" alt=""> | Burkwood osmanthus<br>`osmanthus-burkwoodii` | <i>Osmanthus x burkwoodii</i> | round | evergreen | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/panicum-virgatum-cloud-nine/thumb.webp" width="48" alt=""> | Switch grass 'Cloud Nine'<br>`panicum-virgatum-cloud-nine` | <i>Panicum virgatum 'Cloud Nine'</i> | columnar | deciduous | 2 m (0.9-3.2) | 4 seasons |
| <img src="trees/items/panicum-virgatum-dallas-blues/thumb.webp" width="48" alt=""> | Switch grass 'Dallas Blues'<br>`panicum-virgatum-dallas-blues` | <i>Panicum virgatum 'Dallas Blues'</i> | columnar | deciduous | 1.7 m (0.77-2.72) | 4 seasons |
| <img src="trees/items/pear-tree/thumb.webp" width="48" alt=""> | Pear tree<br>`pear-tree` | <i>Pyrus communis</i> | round | deciduous | 6 m (3-12) | 4 seasons |
| <img src="trees/items/philadelphus-coronarius/thumb.webp" width="48" alt=""> | Sweet mock orange<br>`philadelphus-coronarius` | <i>Philadelphus coronarius</i> | round | deciduous | 2.5 m (1.12-4) | 4 seasons |
| <img src="trees/items/philadelphus-pearls-of-perfume/thumb.webp" width="48" alt=""> | Mock orange 'Pearls of Perfume'<br>`philadelphus-pearls-of-perfume` | <i>Philadelphus 'Pearls of Perfume'</i> | columnar | deciduous | 1.2 m (0.54-1.92) | 4 seasons |
| <img src="trees/items/phlomis-russeliana/thumb.webp" width="48" alt=""> | Turkish sage<br>`phlomis-russeliana` | <i>Phlomis russeliana</i> | round | deciduous | 0.9 m (0.41-1.44) | 4 seasons |
| <img src="trees/items/pine/thumb.webp" width="48" alt=""> | Scots pine<br>`pine` | <i>Pinus sylvestris</i> | round | evergreen | 10 m (3-25) | 4 seasons |
| <img src="trees/items/pistacia-lentiscus/thumb.webp" width="48" alt=""> | Mastic tree<br>`pistacia-lentiscus` | <i>Pistacia lentiscus</i> | round | evergreen | 2 m (0.9-3.2) | 4 seasons |
| <img src="trees/items/pittosporum-heterophyllum/thumb.webp" width="48" alt=""> | Chinese pittosporum<br>`pittosporum-heterophyllum` | <i>Pittosporum heterophyllum</i> | round | evergreen | 2.5 m (1.12-4) | 4 seasons |
| <img src="trees/items/prunus-cerasifera-pissardii/thumb.webp" width="48" alt=""> | Purple-leaf plum<br>`prunus-cerasifera-pissardii` | <i>Prunus cerasifera 'Pissardii'</i> | round | deciduous | 7 m (3.15-11.2) | 4 seasons |
| <img src="trees/items/prunus-domestica-mirabelle/thumb.webp" width="48" alt=""> | Mirabelle plum<br>`prunus-domestica-mirabelle` | <i>Prunus domestica 'Mirabelle de Nancy'</i> | round | deciduous | 6 m (2.7-9.6) | 4 seasons |
| <img src="trees/items/prunus-laurocerasus-otto-luyken/thumb.webp" width="48" alt=""> | Cherry laurel 'Otto Luyken'<br>`prunus-laurocerasus-otto-luyken` | <i>Prunus laurocerasus 'Otto Luyken'</i> | round | evergreen | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/rheum-rhabarbarum-victoria/thumb.webp" width="48" alt=""> | Rhubarb 'Victoria'<br>`rheum-rhabarbarum-victoria` | <i>Rheum rhabarbarum 'Victoria'</i> | round | deciduous | 0.6 m (0.27-0.96) | 4 seasons |
| <img src="trees/items/ribes-nigrum/thumb.webp" width="48" alt=""> | Blackcurrant<br>`ribes-nigrum` | <i>Ribes nigrum</i> | round | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/ribes-rubrum/thumb.webp" width="48" alt=""> | Redcurrant<br>`ribes-rubrum` | <i>Ribes rubrum</i> | round | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/ribes-uva-crispa/thumb.webp" width="48" alt=""> | Gooseberry<br>`ribes-uva-crispa` | <i>Ribes uva-crispa</i> | round | deciduous | 1 m (0.45-1.6) | 4 seasons |
| <img src="trees/items/rosa-canina/thumb.webp" width="48" alt=""> | Dog rose<br>`rosa-canina` | <i>Rosa canina</i> | round | deciduous | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/rosa-damascena-trigintipetala/thumb.webp" width="48" alt=""> | Damask rose<br>`rosa-damascena-trigintipetala` | <i>Rosa x damascena 'Trigintipetala'</i> | round | deciduous | 1.8 m (0.81-2.88) | 4 seasons |
| <img src="trees/items/rosa-rugosa-roseraie-de-lhay/thumb.webp" width="48" alt=""> | Rugosa rose 'Roseraie de l'Hay'<br>`rosa-rugosa-roseraie-de-lhay` | <i>Rosa rugosa 'Roseraie de l'Hay'</i> | round | deciduous | 2 m (0.9-3.2) | 4 seasons |
| <img src="trees/items/rosmarinus-prostratus/thumb.webp" width="48" alt=""> | Creeping rosemary<br>`rosmarinus-prostratus` | <i>Rosmarinus officinalis 'Prostratus'</i> | round | evergreen | 0.6 m (0.27-0.96) | 4 seasons |
| <img src="trees/items/rumex-acetosa/thumb.webp" width="48" alt=""> | Common sorrel<br>`rumex-acetosa` | <i>Rumex acetosa</i> | round | deciduous | 0.3 m (0.14-0.48) | 4 seasons |
| <img src="trees/items/rumex-sanguineus/thumb.webp" width="48" alt=""> | Bloody dock<br>`rumex-sanguineus` | <i>Rumex sanguineus</i> | round | deciduous | 0.4 m (0.18-0.64) | 4 seasons |
| <img src="trees/items/salvia-amethyst-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Amethyst Lips'<br>`salvia-amethyst-lips` | <i>Salvia microphylla 'Amethyst Lips'</i> | round | deciduous | 0.9 m (0.41-1.44) | 4 seasons |
| <img src="trees/items/salvia-bordeaux/thumb.webp" width="48" alt=""> | Shrubby sage 'Bordeaux'<br>`salvia-bordeaux` | <i>Salvia microphylla 'Bordeaux'</i> | columnar | deciduous | 1 m (0.45-1.6) | 4 seasons |
| <img src="trees/items/salvia-hot-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Hot Lips'<br>`salvia-hot-lips` | <i>Salvia microphylla 'Hot Lips'</i> | round | deciduous | 0.9 m (0.41-1.44) | 4 seasons |
| <img src="trees/items/salvia-la-siesta/thumb.webp" width="48" alt=""> | Shrubby sage 'La Siesta'<br>`salvia-la-siesta` | <i>Salvia microphylla 'La Siesta'</i> | round | deciduous | 0.7 m (0.32-1.12) | 4 seasons |
| <img src="trees/items/salvia-officinalis-purpurascens/thumb.webp" width="48" alt=""> | Purple sage<br>`salvia-officinalis-purpurascens` | <i>Salvia officinalis 'Purpurascens'</i> | round | evergreen | 0.5 m (0.23-0.8) | 4 seasons |
| <img src="trees/items/salvia-sclarea/thumb.webp" width="48" alt=""> | Clary sage<br>`salvia-sclarea` | <i>Salvia sclarea</i> | columnar | deciduous | 1 m (0.45-1.6) | 4 seasons |
| <img src="trees/items/salvia-spathacea/thumb.webp" width="48" alt=""> | Hummingbird sage<br>`salvia-spathacea` | <i>Salvia spathacea</i> | round | deciduous | 0.7 m (0.32-1.12) | 4 seasons |
| <img src="trees/items/sambucus-nigra-black-lace/thumb.webp" width="48" alt=""> | Black elder 'Black Lace'<br>`sambucus-nigra-black-lace` | <i>Sambucus nigra 'Black Lace'</i> | round | deciduous | 2.5 m (1.12-4) | 4 seasons |
| <img src="trees/items/silver-fir/thumb.webp" width="48" alt=""> | Silver fir<br>`silver-fir` | <i>Abies alba</i> | conical | evergreen | 16 m (4-40) | 4 seasons |
| <img src="trees/items/stipa-gigantea/thumb.webp" width="48" alt=""> | Giant feather grass<br>`stipa-gigantea` | <i>Stipa gigantea</i> | columnar | evergreen | 2 m (0.9-3.2) | 4 seasons |
| <img src="trees/items/stone-pine/thumb.webp" width="48" alt=""> | Stone pine<br>`stone-pine` | <i>Pinus pinea</i> | round | evergreen | 12 m (4-25) | 4 seasons |
| <img src="trees/items/syringa-microphylla-superba/thumb.webp" width="48" alt=""> | Littleleaf lilac<br>`syringa-microphylla-superba` | <i>Syringa microphylla 'Superba'</i> | round | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/syringa-vulgaris/thumb.webp" width="48" alt=""> | Common lilac<br>`syringa-vulgaris` | <i>Syringa vulgaris</i> | round | deciduous | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/verbascum-olympicum/thumb.webp" width="48" alt=""> | Olympian mullein<br>`verbascum-olympicum` | <i>Verbascum olympicum</i> | columnar | evergreen | 1.8 m (0.81-2.88) | 4 seasons |
| <img src="trees/items/verbascum-phlomoides-spica/thumb.webp" width="48" alt=""> | Orange mullein 'Spica'<br>`verbascum-phlomoides-spica` | <i>Verbascum phlomoides 'Spica'</i> | columnar | deciduous | 1.5 m (0.68-2.4) | 4 seasons |
| <img src="trees/items/viburnum-rhytidophyllum/thumb.webp" width="48" alt=""> | Leatherleaf viburnum<br>`viburnum-rhytidophyllum` | <i>Viburnum rhytidophyllum</i> | round | evergreen | 3.5 m (1.57-5.6) | 4 seasons |
| <img src="trees/items/viburnum-tinus/thumb.webp" width="48" alt=""> | Laurustinus<br>`viburnum-tinus` | <i>Viburnum tinus</i> | round | evergreen | 2.5 m (1.12-4) | 4 seasons |
| <img src="trees/items/vinca-major/thumb.webp" width="48" alt=""> | Greater periwinkle<br>`vinca-major` | <i>Vinca major</i> | round | evergreen | 0.3 m (0.14-0.48) | 4 seasons |
| <img src="trees/items/vinca-minor/thumb.webp" width="48" alt=""> | Lesser periwinkle<br>`vinca-minor` | <i>Vinca minor</i> | round | evergreen | 0.25 m (0.11-0.4) | 4 seasons |
| <img src="trees/items/vitex-agnus-castus/thumb.webp" width="48" alt=""> | Chaste tree<br>`vitex-agnus-castus` | <i>Vitex agnus-castus</i> | round | deciduous | 3 m (1.35-4.8) | 4 seasons |
| <img src="trees/items/vitis-vinifera/thumb.webp" width="48" alt=""> | Grapevine<br>`vitis-vinifera` | <i>Vitis vinifera</i> | columnar | deciduous | 5 m (2.25-8) | 4 seasons |
| <img src="trees/items/water-lily/thumb.webp" width="48" alt=""> | Water lily<br>`water-lily` | <i>Nymphaea</i> | floating | deciduous | 0.15 m (0.08-0.3) | 4 seasons |
| <img src="trees/items/weeping-willow/thumb.webp" width="48" alt=""> | Weeping willow<br>`weeping-willow` | <i>Salix babylonica</i> | weeping | deciduous | 10 m (5-18) | 4 seasons |
| <img src="trees/items/yew/thumb.webp" width="48" alt=""> | Yew<br>`yew` | <i>Taxus baccata</i> | columnar | evergreen | 6 m (1.5-15) | 4 seasons |

</details>

<details>
<summary><b>Objects</b> (114)</summary>

|  | Id | Object | Category | Width x depth x height | Parts |
|---|---|---|---|---|---|
| <img src="objects/items/american-fridge/thumb.webp" width="48" alt=""> | `american-fridge` | American fridge | appliance | 0.91 x 0.75 x 1.78 m | 10 |
| <img src="objects/items/oven/thumb.webp" width="48" alt=""> | `oven` | Built-in oven | appliance | 0.6 x 0.6 x 0.6 m | 4 |
| <img src="objects/items/chest-freezer-large/thumb.webp" width="48" alt=""> | `chest-freezer-large` | Chest freezer (large) | appliance | 1.4 x 0.71 x 0.85 m | 5 |
| <img src="objects/items/chest-freezer-medium/thumb.webp" width="48" alt=""> | `chest-freezer-medium` | Chest freezer (medium) | appliance | 0.95 x 0.61 x 0.85 m | 5 |
| <img src="objects/items/chest-freezer-small/thumb.webp" width="48" alt=""> | `chest-freezer-small` | Chest freezer (small) | appliance | 0.55 x 0.58 x 0.85 m | 5 |
| <img src="objects/items/computer/thumb.webp" width="48" alt=""> | `computer` | Computer | appliance | 0.91 x 0.44 x 0.49 m | 9 |
| <img src="objects/items/cooker/thumb.webp" width="48" alt=""> | `cooker` | Cooker | appliance | 0.6 x 0.64 x 0.95 m | 15 |
| <img src="objects/items/dishwasher/thumb.webp" width="48" alt=""> | `dishwasher` | Dishwasher | appliance | 0.6 x 0.64 x 0.85 m | 3 |
| <img src="objects/items/extractor-hood/thumb.webp" width="48" alt=""> | `extractor-hood` | Extractor hood | appliance | 0.6 x 0.5 x 2.43 m | 3 |
| <img src="objects/items/fridge/thumb.webp" width="48" alt=""> | `fridge` | Fridge | appliance | 0.6 x 0.67 x 1.85 m | 10 |
| <img src="objects/items/cooktop/thumb.webp" width="48" alt=""> | `cooktop` | Hob | appliance | 0.6 x 0.52 x 0.01 m | 5 |
| <img src="objects/items/keyboard/thumb.webp" width="48" alt=""> | `keyboard` | Keyboard | appliance | 0.44 x 0.14 x 0.03 m | 2 |
| <img src="objects/items/laptop/thumb.webp" width="48" alt=""> | `laptop` | Laptop | appliance | 0.34 x 0.29 x 0.23 m | 4 |
| <img src="objects/items/microwave/thumb.webp" width="48" alt=""> | `microwave` | Microwave | appliance | 0.48 x 0.37 x 0.28 m | 3 |
| <img src="objects/items/monitor/thumb.webp" width="48" alt=""> | `monitor` | Monitor | appliance | 0.62 x 0.18 x 0.49 m | 4 |
| <img src="objects/items/mouse/thumb.webp" width="48" alt=""> | `mouse` | Mouse | appliance | 0.06 x 0.1 x 0.04 m | 2 |
| <img src="objects/items/nintendo-switch/thumb.webp" width="48" alt=""> | `nintendo-switch` | Nintendo Switch | appliance | 0.21 x 0.06 x 0.16 m | 6 |
| <img src="objects/items/nintendo-switch-2/thumb.webp" width="48" alt=""> | `nintendo-switch-2` | Nintendo Switch 2 | appliance | 0.25 x 0.07 x 0.17 m | 8 |
| <img src="objects/items/nintendo-wii/thumb.webp" width="48" alt=""> | `nintendo-wii` | Nintendo Wii | appliance | 0.09 x 0.21 x 0.18 m | 3 |
| <img src="objects/items/nintendo-wii-u/thumb.webp" width="48" alt=""> | `nintendo-wii-u` | Nintendo Wii U | appliance | 0.27 x 0.17 x 0.05 m | 3 |
| <img src="objects/items/pc-tower/thumb.webp" width="48" alt=""> | `pc-tower` | PC tower | appliance | 0.2 x 0.44 x 0.45 m | 3 |
| <img src="objects/items/playstation-4/thumb.webp" width="48" alt=""> | `playstation-4` | PlayStation 4 | appliance | 0.28 x 0.3 x 0.06 m | 3 |
| <img src="objects/items/playstation-5/thumb.webp" width="48" alt=""> | `playstation-5` | PlayStation 5 | appliance | 0.16 x 0.26 x 0.41 m | 5 |
| <img src="objects/items/television/thumb.webp" width="48" alt=""> | `television` | Television | appliance | 1.24 x 0.22 x 0.82 m | 4 |
| <img src="objects/items/tumble-dryer/thumb.webp" width="48" alt=""> | `tumble-dryer` | Tumble dryer | appliance | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="objects/items/upright-freezer/thumb.webp" width="48" alt=""> | `upright-freezer` | Upright freezer | appliance | 0.6 x 0.67 x 1.85 m | 9 |
| <img src="objects/items/wall-tv/thumb.webp" width="48" alt=""> | `wall-tv` | Wall-mounted TV | appliance | 1.44 x 0.09 x 1.72 m | 3 |
| <img src="objects/items/washing-machine/thumb.webp" width="48" alt=""> | `washing-machine` | Washing machine | appliance | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="objects/items/wine-cooler/thumb.webp" width="48" alt=""> | `wine-cooler` | Wine cooler | appliance | 0.6 x 0.6 x 0.85 m | 8 |
| <img src="objects/items/xbox-series-s/thumb.webp" width="48" alt=""> | `xbox-series-s` | Xbox Series S | appliance | 0.07 x 0.15 x 0.28 m | 3 |
| <img src="objects/items/xbox-series-x/thumb.webp" width="48" alt=""> | `xbox-series-x` | Xbox Series X | appliance | 0.15 x 0.15 x 0.31 m | 4 |
| <img src="objects/items/double-bed/thumb.webp" width="48" alt=""> | `double-bed` | Double bed | bed | 1.66 x 2.1 x 0.9 m | 6 |
| <img src="objects/items/single-bed/thumb.webp" width="48" alt=""> | `single-bed` | Single bed | bed | 0.96 x 2.1 x 0.9 m | 5 |
| <img src="objects/items/blink-outdoor-4/thumb.webp" width="48" alt=""> | `blink-outdoor-4` | Blink Outdoor 4 | camera | 0.07 x 0.09 x 0.07 m | 4 |
| <img src="objects/items/camera-bullet/thumb.webp" width="48" alt=""> | `camera-bullet` | Bullet camera | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="objects/items/camera-dome/thumb.webp" width="48" alt=""> | `camera-dome` | Dome camera | camera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="objects/items/eufy-video-doorbell-e340/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-e340` | eufy Video Doorbell E340 | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="objects/items/eufy-video-doorbell-s330/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-s330` | eufy Video Doorbell S330 | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="objects/items/eufycam-3-s330/thumb.webp" width="48" alt=""> | `eufycam-3-s330` | eufyCam 3 (S330) | camera | 0.09 x 0.09 x 0.1 m | 4 |
| <img src="objects/items/ezviz-c8c/thumb.webp" width="48" alt=""> | `ezviz-c8c` | EZVIZ C8c | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="objects/items/ezviz-h8c/thumb.webp" width="48" alt=""> | `ezviz-h8c` | EZVIZ H8c | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="objects/items/camera-fisheye/thumb.webp" width="48" alt=""> | `camera-fisheye` | Fisheye ceiling camera | camera | 0.12 x 0.12 x 0.05 m | 2 |
| <img src="objects/items/nest-cam-battery/thumb.webp" width="48" alt=""> | `nest-cam-battery` | Google Nest Cam (battery) | camera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="objects/items/nest-cam-indoor-wired/thumb.webp" width="48" alt=""> | `nest-cam-indoor-wired` | Google Nest Cam Indoor (wired, 3rd gen) | camera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="objects/items/camera-pan-tilt/thumb.webp" width="48" alt=""> | `camera-pan-tilt` | Indoor pan-tilt camera | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="objects/items/reolink-duo-2/thumb.webp" width="48" alt=""> | `reolink-duo-2` | Reolink Duo 2 (WiFi / battery) | camera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="objects/items/reolink-duo-2-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2-poe` | Reolink Duo 2 PoE | camera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="objects/items/reolink-duo-2v-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2v-poe` | Reolink Duo 2V PoE | camera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="objects/items/reolink-duo-poe/thumb.webp" width="48" alt=""> | `reolink-duo-poe` | Reolink Duo PoE | camera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="objects/items/reolink-rlc-510a/thumb.webp" width="48" alt=""> | `reolink-rlc-510a` | Reolink RLC-510A | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="objects/items/reolink-rlc-520a/thumb.webp" width="48" alt=""> | `reolink-rlc-520a` | Reolink RLC-520A | camera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="objects/items/reolink-rlc-810a/thumb.webp" width="48" alt=""> | `reolink-rlc-810a` | Reolink RLC-810A | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="objects/items/reolink-video-doorbell-battery/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-battery` | Reolink Video Doorbell Battery | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="objects/items/reolink-video-doorbell-poe/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-poe` | Reolink Video Doorbell PoE | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="objects/items/ring-battery-doorbell-pro/thumb.webp" width="48" alt=""> | `ring-battery-doorbell-pro` | Ring Battery Doorbell Pro | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="objects/items/ring-outdoor-cam/thumb.webp" width="48" alt=""> | `ring-outdoor-cam` | Ring Outdoor Cam (Stick Up Cam) | camera | 0.07 x 0.09 x 0.08 m | 4 |
| <img src="objects/items/ring-spotlight-cam-plus/thumb.webp" width="48" alt=""> | `ring-spotlight-cam-plus` | Ring Spotlight Cam Plus | camera | 0.11 x 0.09 x 0.11 m | 5 |
| <img src="objects/items/tapo-c200/thumb.webp" width="48" alt=""> | `tapo-c200` | Tapo C200 | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="objects/items/tapo-c500/thumb.webp" width="48" alt=""> | `tapo-c500` | Tapo C500 | camera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="objects/items/camera-turret/thumb.webp" width="48" alt=""> | `camera-turret` | Turret camera | camera | 0.12 x 0.13 x 0.12 m | 3 |
| <img src="objects/items/unifi-g4-bullet/thumb.webp" width="48" alt=""> | `unifi-g4-bullet` | UniFi G4 Bullet | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="objects/items/unifi-g4-doorbell-pro/thumb.webp" width="48" alt=""> | `unifi-g4-doorbell-pro` | UniFi G4 Doorbell Pro | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="objects/items/unifi-g4-pro/thumb.webp" width="48" alt=""> | `unifi-g4-pro` | UniFi G4 Pro | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="objects/items/unifi-g5-bullet/thumb.webp" width="48" alt=""> | `unifi-g5-bullet` | UniFi G5 Bullet | camera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="objects/items/video-doorbell/thumb.webp" width="48" alt=""> | `video-doorbell` | Video doorbell | camera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="objects/items/easter-basket/thumb.webp" width="48" alt=""> | `easter-basket` | Basket of Easter eggs | decoration | 0.52 x 0.5 x 0.52 m | 20 |
| <img src="objects/items/christmas-presents/thumb.webp" width="48" alt=""> | `christmas-presents` | Christmas presents | decoration | 0.93 x 0.72 x 0.49 m | 12 |
| <img src="objects/items/christmas-tree/thumb.webp" width="48" alt=""> | `christmas-tree` | Christmas tree | decoration | 1.54 x 1.5 x 2.32 m | 35 |
| <img src="objects/items/floor-lamp/thumb.webp" width="48" alt=""> | `floor-lamp` | Floor lamp | decoration | 0.4 x 0.4 x 1.68 m | 3 |
| <img src="objects/items/jack-o-lantern/thumb.webp" width="48" alt=""> | `jack-o-lantern` | Jack-o'-lantern | decoration | 0.5 x 0.51 x 0.5 m | 13 |
| <img src="objects/items/plant-pot/thumb.webp" width="48" alt=""> | `plant-pot` | Potted plant | decoration | 0.62 x 0.62 x 1.18 m | 3 |
| <img src="objects/items/light-reindeer/thumb.webp" width="48" alt=""> | `light-reindeer` | Reindeer of light | decoration | 0.71 x 1.32 x 1.83 m | 15 |
| <img src="objects/items/rug/thumb.webp" width="48" alt=""> | `rug` | Rug | decoration | 2 x 1.4 x 0.01 m | 2 |
| <img src="objects/items/snowman/thumb.webp" width="48" alt=""> | `snowman` | Snowman | decoration | 1.45 x 0.86 x 1.77 m | 15 |
| <img src="objects/items/mirror/thumb.webp" width="48" alt=""> | `mirror` | Standing mirror | decoration | 0.6 x 0.67 x 1.69 m | 3 |
| <img src="objects/items/table-lamp/thumb.webp" width="48" alt=""> | `table-lamp` | Table lamp | decoration | 0.28 x 0.28 x 0.5 m | 4 |
| <img src="objects/items/piano/thumb.webp" width="48" alt=""> | `piano` | Upright piano | decoration | 1.5 x 0.6 x 1.25 m | 5 |
| <img src="objects/items/barbecue/thumb.webp" width="48" alt=""> | `barbecue` | Barbecue | garden | 0.91 x 0.5 x 1.17 m | 9 |
| <img src="objects/items/garden-chair/thumb.webp" width="48" alt=""> | `garden-chair` | Garden chair | garden | 0.5 x 0.5 x 0.89 m | 8 |
| <img src="objects/items/garden-table/thumb.webp" width="48" alt=""> | `garden-table` | Garden table | garden | 1.5 x 0.9 x 0.74 m | 5 |
| <img src="objects/items/parasol/thumb.webp" width="48" alt=""> | `parasol` | Parasol | garden | 2.6 x 2.6 x 2.45 m | 3 |
| <img src="objects/items/planter/thumb.webp" width="48" alt=""> | `planter` | Planter | garden | 1 x 0.4 x 0.68 m | 6 |
| <img src="objects/items/sun-lounger/thumb.webp" width="48" alt=""> | `sun-lounger` | Sun lounger | garden | 0.66 x 1.86 x 0.72 m | 6 |
| <img src="objects/items/bathtub/thumb.webp" width="48" alt=""> | `bathtub` | Bathtub | sanitary | 0.75 x 1.7 x 0.75 m | 4 |
| <img src="objects/items/shower/thumb.webp" width="48" alt=""> | `shower` | Shower | sanitary | 0.9 x 0.9 x 2.2 m | 6 |
| <img src="objects/items/toilet/thumb.webp" width="48" alt=""> | `toilet` | Toilet | sanitary | 0.36 x 0.58 x 0.82 m | 4 |
| <img src="objects/items/vanity-unit/thumb.webp" width="48" alt=""> | `vanity-unit` | Vanity unit | sanitary | 0.8 x 0.5 x 2.1 m | 10 |
| <img src="objects/items/washbasin/thumb.webp" width="48" alt=""> | `washbasin` | Washbasin | sanitary | 0.56 x 0.44 x 1.04 m | 5 |
| <img src="objects/items/armchair/thumb.webp" width="48" alt=""> | `armchair` | Armchair | seating | 0.84 x 0.84 x 0.6 m | 5 |
| <img src="objects/items/bar-stool/thumb.webp" width="48" alt=""> | `bar-stool` | Bar stool | seating | 0.42 x 0.42 x 0.76 m | 4 |
| <img src="objects/items/bench/thumb.webp" width="48" alt=""> | `bench` | Bench | seating | 1.4 x 0.36 x 0.47 m | 5 |
| <img src="objects/items/chair/thumb.webp" width="48" alt=""> | `chair` | Chair | seating | 0.42 x 0.42 x 0.9 m | 7 |
| <img src="objects/items/gaming-chair/thumb.webp" width="48" alt=""> | `gaming-chair` | Gaming chair | seating | 0.68 x 0.71 x 1.34 m | 18 |
| <img src="objects/items/office-chair/thumb.webp" width="48" alt=""> | `office-chair` | Office chair | seating | 0.64 x 0.64 x 1.1 m | 13 |
| <img src="objects/items/stool/thumb.webp" width="48" alt=""> | `stool` | Stool | seating | 0.34 x 0.34 x 0.46 m | 5 |
| <img src="objects/items/sofa-3-seats/thumb.webp" width="48" alt=""> | `sofa-3-seats` | Three-seat sofa | seating | 2.1 x 0.9 x 0.58 m | 8 |
| <img src="objects/items/sofa-2-seats/thumb.webp" width="48" alt=""> | `sofa-2-seats` | Two-seat sofa | seating | 1.5 x 0.9 x 0.58 m | 7 |
| <img src="objects/items/bedside-table/thumb.webp" width="48" alt=""> | `bedside-table` | Bedside table | storage | 0.45 x 0.43 x 0.54 m | 9 |
| <img src="objects/items/bookcase/thumb.webp" width="48" alt=""> | `bookcase` | Bookcase | storage | 0.8 x 0.32 x 2 m | 18 |
| <img src="objects/items/chest-of-drawers/thumb.webp" width="48" alt=""> | `chest-of-drawers` | Chest of drawers | storage | 0.9 x 0.48 x 0.85 m | 11 |
| <img src="objects/items/kitchen-base-cabinet/thumb.webp" width="48" alt=""> | `kitchen-base-cabinet` | Kitchen base cabinet | storage | 0.6 x 0.62 x 0.9 m | 9 |
| <img src="objects/items/kitchen-island/thumb.webp" width="48" alt=""> | `kitchen-island` | Kitchen island | storage | 2 x 1 x 0.94 m | 9 |
| <img src="objects/items/kitchen-sink-unit/thumb.webp" width="48" alt=""> | `kitchen-sink-unit` | Kitchen sink unit | storage | 1.2 x 0.62 x 1.16 m | 11 |
| <img src="objects/items/kitchen-tall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-tall-cabinet` | Kitchen tall cabinet | storage | 0.6 x 0.61 x 2.15 m | 6 |
| <img src="objects/items/kitchen-wall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-wall-cabinet` | Kitchen wall cabinet | storage | 0.6 x 0.38 x 2.15 m | 5 |
| <img src="objects/items/sideboard/thumb.webp" width="48" alt=""> | `sideboard` | Sideboard | storage | 1.6 x 0.48 x 0.8 m | 13 |
| <img src="objects/items/tv-stand/thumb.webp" width="48" alt=""> | `tv-stand` | TV stand | storage | 1.6 x 0.41 x 0.46 m | 4 |
| <img src="objects/items/wall-shelf/thumb.webp" width="48" alt=""> | `wall-shelf` | Wall shelf | storage | 1 x 0.25 x 1.8 m | 6 |
| <img src="objects/items/wardrobe/thumb.webp" width="48" alt=""> | `wardrobe` | Wardrobe | storage | 1.2 x 0.6 x 2.1 m | 5 |
| <img src="objects/items/coffee-table/thumb.webp" width="48" alt=""> | `coffee-table` | Coffee table | table | 1.1 x 0.6 x 0.42 m | 6 |
| <img src="objects/items/desk/thumb.webp" width="48" alt=""> | `desk` | Desk | table | 1.4 x 0.74 x 0.75 m | 10 |
| <img src="objects/items/dining-table/thumb.webp" width="48" alt=""> | `dining-table` | Dining table | table | 1.6 x 0.9 x 0.76 m | 5 |
| <img src="objects/items/round-table/thumb.webp" width="48" alt=""> | `round-table` | Round table | table | 1.1 x 1.1 x 0.77 m | 3 |
| <img src="objects/items/side-table/thumb.webp" width="48" alt=""> | `side-table` | Side table | table | 0.45 x 0.45 x 0.55 m | 3 |

</details>

<details>
<summary><b>Fish</b> (3)</summary>

|  | Id | Fish | Scientific name | Length | Varieties |
|---|---|---|---|---|---|
| <img src="pond_fish/items/comet/thumb.webp" width="48" alt=""> | `comet` | Comet goldfish | <i>Carassius auratus 'Comet'</i> | 0.18 m (0.07-0.3) | orange, sarasa, yellow, white, shubunkin |
| <img src="pond_fish/items/goldfish/thumb.webp" width="48" alt=""> | `goldfish` | Common goldfish | <i>Carassius auratus</i> | 0.25 m (0.08-0.4) | orange, sarasa, yellow, white, red-cap, black |
| <img src="pond_fish/items/koi/thumb.webp" width="48" alt=""> | `koi` | Koi carp | <i>Cyprinus rubrofuscus</i> | 0.5 m (0.15-0.9) | kohaku, sanke, showa, tancho, benigoi, yamabuki-ogon, platinum-ogon, kigoi, chagoi, asagi, karasugoi |

</details>

<details>
<summary><b>Paths</b> (19)</summary>

|  | Path | Kind | Made of | Width |
|---|---|---|---|---|
| <img src="paths/items/sleepers/thumb.webp" width="48" alt=""> | Landscape sleepers<br>`sleepers` | module | slab | 1.2 m (0.5-3) |
| <img src="paths/items/log-rounds/thumb.webp" width="48" alt=""> | Log rounds<br>`log-rounds` | module | round | 0.7 m (0.3-2) |
| <img src="paths/items/stone-slabs/thumb.webp" width="48" alt=""> | Spaced slabs<br>`stone-slabs` | module | slab, stone | 0.6 m (0.4-2.5) |
| <img src="paths/items/stepping-stones/thumb.webp" width="48" alt=""> | Stepping stones<br>`stepping-stones` | module | round, half-moon | 0.5 m (0.3-1.2) |
| <img src="paths/items/asphalt/thumb.webp" width="48" alt=""> | Asphalt<br>`asphalt` | surface | unbroken | 3 m (0.8-12) |
| <img src="paths/items/bark/thumb.webp" width="48" alt=""> | Bark chippings<br>`bark` | surface | unbroken | 1.2 m (0.4-5) |
| <img src="paths/items/brick/thumb.webp" width="48" alt=""> | Brick paving<br>`brick` | surface | laid units | 1.6 m (0.5-8) |
| <img src="paths/items/concrete/thumb.webp" width="48" alt=""> | Concrete<br>`concrete` | surface | laid units | 3 m (0.6-12) |
| <img src="paths/items/slate/thumb.webp" width="48" alt=""> | Crushed slate<br>`slate` | surface | unbroken | 1.2 m (0.4-6) |
| <img src="paths/items/dirt/thumb.webp" width="48" alt=""> | Dirt track<br>`dirt` | surface | unbroken | 3 m (0.6-12) |
| <img src="paths/items/exotic-decking/thumb.webp" width="48" alt=""> | Exotic wood decking<br>`exotic-decking` | surface | laid units | 1.4 m (0.6-6) |
| <img src="paths/items/tracks/thumb.webp" width="48" alt=""> | Grass track<br>`tracks` | surface | wheel tracks | 3 m (1.2-10) |
| <img src="paths/items/gravel/thumb.webp" width="48" alt=""> | Gravel<br>`gravel` | surface | unbroken | 3 m (0.5-12) |
| <img src="paths/items/slabs/thumb.webp" width="48" alt=""> | Large-format slabs<br>`slabs` | surface | laid units | 1.4 m (0.6-8) |
| <img src="paths/items/cobbles/thumb.webp" width="48" alt=""> | Old cobbles<br>`cobbles` | surface | laid units | 2.5 m (0.6-10) |
| <img src="paths/items/pavers/thumb.webp" width="48" alt=""> | Pavers<br>`pavers` | surface | laid units | 3 m (0.6-12) |
| <img src="paths/items/pebbles/thumb.webp" width="48" alt=""> | Rolled pebbles<br>`pebbles` | surface | unbroken | 1.2 m (0.4-6) |
| <img src="paths/items/hoggin/thumb.webp" width="48" alt=""> | Self-binding gravel<br>`hoggin` | surface | unbroken | 2 m (0.6-10) |
| <img src="paths/items/decking/thumb.webp" width="48" alt=""> | Wooden decking<br>`decking` | surface | laid units | 1.4 m (0.6-6) |

</details>

<details>
<summary><b>Terraces</b> (12)</summary>

|  | Terrace | Made of | Thickness |
|---|---|---|---|
| <img src="terraces/items/beige-tiles/thumb.webp" width="48" alt=""> | Beige tiles<br>`beige-tiles` | units 0.45 x 0.45 m | 0.03 m |
| <img src="terraces/items/block-paving/thumb.webp" width="48" alt=""> | Block paving<br>`block-paving` | units 0.2 x 0.1 m | 0.06 m |
| <img src="terraces/items/composite-decking/thumb.webp" width="48" alt=""> | Composite decking<br>`composite-decking` | units 2.4 x 0.15 m | 0.1 m |
| <img src="terraces/items/concrete-slab/thumb.webp" width="48" alt=""> | Concrete slab<br>`concrete-slab` | units 3 x 3 m | 0.05 m |
| <img src="terraces/items/crazy-paving/thumb.webp" width="48" alt=""> | Crazy paving<br>`crazy-paving` | units 0.55 x 0.45 m, uneven | 0.05 m |
| <img src="terraces/items/exotic-decking/thumb.webp" width="48" alt=""> | Exotic wood decking<br>`exotic-decking` | units 2.4 x 0.12 m | 0.12 m |
| <img src="terraces/items/painted/thumb.webp" width="48" alt=""> | Plain colour<br>`painted` | unbroken | 0.04 m |
| <img src="terraces/items/porcelain-tiles/thumb.webp" width="48" alt=""> | Porcelain tiles<br>`porcelain-tiles` | units 0.6 x 0.6 m | 0.03 m |
| <img src="terraces/items/slate-tiles/thumb.webp" width="48" alt=""> | Slate paving<br>`slate-tiles` | units 0.8 x 0.4 m | 0.04 m |
| <img src="terraces/items/terracotta-tiles/thumb.webp" width="48" alt=""> | Terracotta tiles<br>`terracotta-tiles` | units 0.2 x 0.2 m | 0.03 m |
| <img src="terraces/items/travertine/thumb.webp" width="48" alt=""> | Travertine paving<br>`travertine` | units 0.6 x 0.4 m | 0.04 m |
| <img src="terraces/items/wood-decking/thumb.webp" width="48" alt=""> | Wooden decking<br>`wood-decking` | units 2.4 x 0.15 m | 0.12 m |

</details>

<details>
<summary><b>Walls</b> (13)</summary>

|  | Wall | Made of | Coping |
|---|---|---|---|
| <img src="walls/items/brick/thumb.webp" width="48" alt=""> | Brick<br>`brick` | units 0.22 x 0.07 m | yes |
| <img src="walls/items/concrete-block/thumb.webp" width="48" alt=""> | Concrete blocks<br>`concrete-block` | units 0.5 x 0.2 m |  |
| <img src="walls/items/corten/thumb.webp" width="48" alt=""> | Corten steel<br>`corten` | unbroken |  |
| <img src="walls/items/cut-stone/thumb.webp" width="48" alt=""> | Dressed stone<br>`cut-stone` | units 0.6 x 0.3 m | yes |
| <img src="walls/items/dry-stone/thumb.webp" width="48" alt=""> | Dry stone<br>`dry-stone` | units 0.34 x 0.14 m, uneven |  |
| <img src="walls/items/gabion/thumb.webp" width="48" alt=""> | Gabions<br>`gabion` | units 0.16 x 0.12 m, uneven |  |
| <img src="walls/items/irregular-stone/thumb.webp" width="48" alt=""> | Irregular dry stone<br>`irregular-stone` | irregular stones, about 0.3 x 0.2 m |  |
| <img src="walls/items/irregular-stone-mortar/thumb.webp" width="48" alt=""> | Irregular stone, pointed<br>`irregular-stone-mortar` | irregular stones, about 0.3 x 0.2 m | yes |
| <img src="walls/items/render/thumb.webp" width="48" alt=""> | Smooth render<br>`render` | unbroken | yes |
| <img src="walls/items/roughcast/thumb.webp" width="48" alt=""> | Roughcast render<br>`roughcast` | unbroken | yes |
| <img src="walls/items/rubble-stone/thumb.webp" width="48" alt=""> | Rubble stone<br>`rubble-stone` | units 0.3 x 0.2 m, uneven | yes |
| <img src="walls/items/shuttered-concrete/thumb.webp" width="48" alt=""> | Shuttered concrete<br>`shuttered-concrete` | units 2.4 x 0.6 m |  |
| <img src="walls/items/timber-sleepers/thumb.webp" width="48" alt=""> | Timber sleepers<br>`timber-sleepers` | units 2.4 x 0.2 m |  |

</details>

<details>
<summary><b>Copings</b> (9)</summary>

|  | Coping | Made of | Height | Overhang | Folded edges |
|---|---|---|---|---|---|
| <img src="copings/items/aluminium/thumb.webp" width="48" alt=""> | Aluminium coping<br>`aluminium` | unbroken | 0.01 m | 0.03 m | 0.05 m |
| <img src="copings/items/brick/thumb.webp" width="48" alt=""> | Bricks on edge<br>`brick` | units 0.07 x 0.6 m | 0.07 m | 0.01 m |  |
| <img src="copings/items/concrete/thumb.webp" width="48" alt=""> | Concrete capping<br>`concrete` | units 1 x 1 m | 0.06 m | 0.04 m |  |
| <img src="copings/items/corten/thumb.webp" width="48" alt=""> | Corten steel coping<br>`corten` | unbroken | 0.01 m | 0.02 m | 0.05 m |
| <img src="copings/items/flat-stone/thumb.webp" width="48" alt=""> | Flat stone slabs<br>`flat-stone` | units 0.6 x 0.6 m | 0.05 m | 0.03 m |  |
| <img src="copings/items/slate/thumb.webp" width="48" alt=""> | Slate<br>`slate` | units 0.4 x 0.6 m | 0.02 m | 0.03 m |  |
| <img src="copings/items/terracotta/thumb.webp" width="48" alt=""> | Terracotta tiles<br>`terracotta` | units 0.2 x 0.6 m | 0.04 m | 0.05 m |  |
| <img src="copings/items/timber/thumb.webp" width="48" alt=""> | Timber board<br>`timber` | units 2.4 x 0.6 m | 0.04 m | 0.02 m |  |
| <img src="copings/items/zinc/thumb.webp" width="48" alt=""> | Zinc coping<br>`zinc` | unbroken | 0.01 m | 0.02 m | 0.04 m |

</details>

<details>
<summary><b>Fences</b> (21)</summary>

|  | Fence | Family | Height | Thickness | Posts | Coping |
|---|---|---|---|---|---|---|
| <img src="fences/items/hedge_bamboo/thumb.webp" width="48" alt=""> | Bamboo hedge<br>`hedge_bamboo` | hedge | 2.5 m (0.3-4) | 0.5 m |  |  |
| <img src="fences/items/hedge_box/thumb.webp" width="48" alt=""> | Box hedge<br>`hedge_box` | hedge | 0.6 m (0.3-4) | 0.4 m |  |  |
| <img src="fences/items/hedge_laurel/thumb.webp" width="48" alt=""> | Cherry laurel hedge<br>`hedge_laurel` | hedge | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="fences/items/hedge/thumb.webp" width="48" alt=""> | Hedge<br>`hedge` | hedge | 1.8 m (0.3-4) | 0.6 m |  |  |
| <img src="fences/items/hedge_hornbeam/thumb.webp" width="48" alt=""> | Hornbeam hedge<br>`hedge_hornbeam` | hedge | 1.8 m (0.3-4) | 0.5 m |  |  |
| <img src="fences/items/hedge_leyland/thumb.webp" width="48" alt=""> | Leyland cypress hedge<br>`hedge_leyland` | hedge | 2.5 m (0.3-4) | 1 m |  |  |
| <img src="fences/items/hedge_wild/thumb.webp" width="48" alt=""> | Mixed country hedge<br>`hedge_wild` | hedge | 1.6 m (0.3-4) | 1 m |  |  |
| <img src="fences/items/hedge_photinia/thumb.webp" width="48" alt=""> | Photinia hedge<br>`hedge_photinia` | hedge | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="fences/items/hedge_privet/thumb.webp" width="48" alt=""> | Privet hedge<br>`hedge_privet` | hedge | 1.5 m (0.3-4) | 0.5 m |  |  |
| <img src="fences/items/hedge_thuja/thumb.webp" width="48" alt=""> | Thuja hedge<br>`hedge_thuja` | hedge | 2 m (0.3-4) | 0.8 m |  |  |
| <img src="fences/items/picket/thumb.webp" width="48" alt=""> | Picket fence<br>`picket` | see-through (bars) | 1 m (0.4-2) | 0 m | yes |  |
| <img src="fences/items/iron/thumb.webp" width="48" alt=""> | Wrought iron<br>`iron` | see-through (bars) | 1.5 m (0.5-3) | 0 m | yes |  |
| <img src="fences/items/panel/thumb.webp" width="48" alt=""> | Rigid panels<br>`panel` | see-through (grid) | 1.2 m (0.5-3) | 0 m | yes |  |
| <img src="fences/items/mesh/thumb.webp" width="48" alt=""> | Wire mesh<br>`mesh` | see-through (mesh) | 1.5 m (0.5-3) | 0 m | yes |  |
| <img src="fences/items/wall_brick/thumb.webp" width="48" alt=""> | Brick wall<br>`wall_brick` | solid | 1.2 m (0.3-3) | 0.22 m |  | yes |
| <img src="fences/items/composite/thumb.webp" width="48" alt=""> | Composite slats<br>`composite` | solid | 1.8 m (0.5-3) | 0.04 m | yes |  |
| <img src="fences/items/gabion/thumb.webp" width="48" alt=""> | Gabions<br>`gabion` | solid | 1 m (0.3-3) | 0.3 m |  |  |
| <img src="fences/items/reed/thumb.webp" width="48" alt=""> | Reed screen<br>`reed` | solid | 1.5 m (0.5-3) | 0.02 m | yes |  |
| <img src="fences/items/wall_stone/thumb.webp" width="48" alt=""> | Stone wall<br>`wall_stone` | solid | 1.2 m (0.3-3) | 0.3 m |  |  |
| <img src="fences/items/wall/thumb.webp" width="48" alt=""> | Wall<br>`wall` | solid | 1.2 m (0.3-3) | 0.2 m |  | yes |
| <img src="fences/items/wood/thumb.webp" width="48" alt=""> | Wood<br>`wood` | solid | 1.8 m (0.5-3) | 0.04 m | yes |  |

</details>

<details>
<summary><b>Sprinklers</b> (11)</summary>

| Sprinkler | Brand | Throw | Reach | Arc |
|---|---|---|---|---|
| MP Rotator MP1000<br>`hunter-mp1000` | Hunter | rotator | 4 m (2.5-4.5) | 90-360° |
| MP Rotator MP2000<br>`hunter-mp2000` | Hunter | rotator | 5.5 m (4-6.4) | 90-360° |
| MP Rotator MP3000<br>`hunter-mp3000` | Hunter | rotator | 8.5 m (6.7-9.1) | 90-360° |
| PGJ-04<br>`hunter-pgj-04` | Hunter | rotor | 9 m (4.3-11.6) | 40-360° |
| PGP Ultra<br>`hunter-pgp-ultra` | Hunter | rotor | 11 m (4.9-14) | 50-360° |
| SRM-04<br>`hunter-srm-04` | Hunter | rotor | 8.5 m (4-10.7) | 40-360° |
| Pro-Spray PSU-04-10A<br>`hunter-psu-04-10a` | Hunter | spray | 3 m (2.3-3) | 1-360° |
| Pro-Spray PSU-04-12A<br>`hunter-psu-04-12a` | Hunter | spray | 3.7 m (2.8-3.7) | 1-360° |
| Pro-Spray PSU-04-15A<br>`hunter-psu-04-15a` | Hunter | spray | 4.6 m (3.4-4.6) | 1-360° |
| Pro-Spray PSU-04-17A<br>`hunter-psu-04-17a` | Hunter | spray | 5.2 m (3.9-5.2) | 1-360° |
| Pro-Spray PSU-04-8A<br>`hunter-psu-04-8a` | Hunter | spray | 2.4 m (1.8-2.4) | 1-360° |

</details>

<details>
<summary><b>Light fittings</b> (8)</summary>

| Fitting | Brand | Kind | Height | Head | Beam |
|---|---|---|---|---|---|
| Bollard<br>`bollard` |  | bollard | 0.7 m | 0.12 m | down |
| Lamp post<br>`lamppost` |  | post | 3 m | 0.26 m | down |
| Recessed spot<br>`recessed` |  | recessed | 0.02 m | 0.12 m | up |
| Spot<br>`spot` |  | spot | 0.1 m | 0.1 m | up |
| Spike spot<br>`stake` |  | stake | 0.35 m | 0.09 m | up |
| Wall light<br>`wall` |  | wall | 0.14 m | 0.12 m | up |
| Hue Calla<br>`hue-calla` | Philips Hue | bollard | 0.77 m | 0.11 m | down |
| Hue Lily<br>`hue-lily` | Philips Hue | stake | 0.4 m | 0.08 m | up |

</details>

<details>
<summary><b>Solar panels</b> (8)</summary>

| Module | Brand | Size | Power | Efficiency |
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
<summary><b>Vehicles</b> (7)</summary>

| Silhouette | Size | Wheelbase | Roof |
|---|---|---|---|
| City car<br>`city-car` | 3.85 × 1.73 × 1.5 m | 2.5 m | hard |
| Convertible<br>`convertible` | 4.7 × 1.85 × 1.38 m | 2.85 m | soft top |
| Coupé<br>`coupe` | 4.7 × 1.85 × 1.38 m | 2.85 m | hard |
| Estate car<br>`estate` | 4.75 × 1.83 × 1.46 m | 2.85 m | hard |
| Hatchback<br>`hatchback` | 4.32 × 1.8 × 1.45 m | 2.67 m | hard |
| Saloon<br>`sedan` | 4.75 × 1.83 × 1.44 m | 2.85 m | hard |
| SUV<br>`suv` | 4.72 × 1.89 × 1.68 m | 2.86 m | hard |

</details>

<details>
<summary><b>Materials</b> (20)</summary>

|  | Material | Family | Finish |
|---|---|---|---|
| <img src="materials/items/white-ceramic/thumb.webp" width="48" alt=""> | White ceramic<br>`white-ceramic` | ceramic | glossy |
| <img src="materials/items/beige-linen/thumb.webp" width="48" alt=""> | Beige linen<br>`beige-linen` | fabric | matt |
| <img src="materials/items/blue-velvet/thumb.webp" width="48" alt=""> | Blue velvet<br>`blue-velvet` | fabric | matt |
| <img src="materials/items/green-velvet/thumb.webp" width="48" alt=""> | Green velvet<br>`green-velvet` | fabric | matt |
| <img src="materials/items/grey-fabric/thumb.webp" width="48" alt=""> | Grey fabric<br>`grey-fabric` | fabric | matt |
| <img src="materials/items/black-leather/thumb.webp" width="48" alt=""> | Black leather<br>`black-leather` | leather | satin |
| <img src="materials/items/cognac-leather/thumb.webp" width="48" alt=""> | Cognac leather<br>`cognac-leather` | leather | satin |
| <img src="materials/items/brass/thumb.webp" width="48" alt=""> | Brass<br>`brass` | metal | glossy, metallic |
| <img src="materials/items/brushed-steel/thumb.webp" width="48" alt=""> | Brushed steel<br>`brushed-steel` | metal | satin, metallic |
| <img src="materials/items/black-metal/thumb.webp" width="48" alt=""> | Matt black metal<br>`black-metal` | metal | matt, metallic |
| <img src="materials/items/black-lacquer/thumb.webp" width="48" alt=""> | Black lacquer<br>`black-lacquer` | paint | glossy |
| <img src="materials/items/white-lacquer/thumb.webp" width="48" alt=""> | White lacquer<br>`white-lacquer` | paint | glossy |
| <img src="materials/items/white-plastic/thumb.webp" width="48" alt=""> | White plastic<br>`white-plastic` | plastic | satin |
| <img src="materials/items/black-granite/thumb.webp" width="48" alt=""> | Black granite<br>`black-granite` | stone | glossy |
| <img src="materials/items/white-marble/thumb.webp" width="48" alt=""> | White marble<br>`white-marble` | stone | glossy |
| <img src="materials/items/light-oak/thumb.webp" width="48" alt=""> | Light oak<br>`light-oak` | wood | matt |
| <img src="materials/items/oak-boards/thumb.webp" width="48" alt=""> | Oak boards<br>`oak-boards` | wood | matt |
| <img src="materials/items/pine/thumb.webp" width="48" alt=""> | Pine<br>`pine` | wood | matt |
| <img src="materials/items/rattan/thumb.webp" width="48" alt=""> | Rattan<br>`rattan` | wood | matt |
| <img src="materials/items/walnut/thumb.webp" width="48" alt=""> | Walnut<br>`walnut` | wood | matt |

</details>

<!-- catalog:end -->

## Development

```
pip install -r requirements.txt
pre-commit install                       # same checks as the CI, before each commit
python scripts/validate.py               # schemas and rules
python scripts/render_previews.py        # pictures of the entries that have none
pytest --cov=scripts --cov=client --cov-fail-under=100
```

## License

Catalog data and pictures: CC BY 4.0. Scripts and schemas: MIT. See
[LICENSE.md](LICENSE.md).
