# house-catalog
> <a href="https://elwinmage.github.io/elwintech/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Fait partie d'[**ElwinTech**](https://elwinmage.github.io/elwintech/) — toute la maison dans Home Assistant, avec sa vue 3D animée : bâtiment, eau, aquarium, entretien et infrastructure.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/house-catalog.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/house-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/house-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/blob/main/LICENSE.md)

**Langues disponibles :**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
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

Catalogue de données de la [vue de la maison](https://github.com/Elwinmage/ha-house-view-component)
pour Home Assistant : les arbres et les objets qu'elle dessine autour de la maison et à
l'intérieur, les poissons de ses bassins, ce dont sont faits et coiffés ses allées, ses
terrasses et ses murets, ses types de clôtures, les arroseurs de ses circuits
d'arrosage et les silhouettes des voitures garées devant. Ajouter une essence d'arbre, un meuble, un poisson, un type d'allée, un
revêtement de terrasse, un parement de mur, une couvertine, une clôture, un modèle
d'arroseur ou une silhouette de voiture se fait par une pull request ici, pas par une nouvelle version de
l'intégration ou de la carte.

| Section | Contenu | Téléchargée par | Affichée par |
|---|---|---|---|
| `trees` | arbres, arbustes et plantes aquatiques (nénuphar, lotus) : une forme simple et jusqu'à quatre rendus, un par saison | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `objects` | mobilier, électroménager (réfrigérateurs et congélateurs dont la porte s'ouvre) et objets d'extérieur, et les caméras avec leur angle de vision, faits de quelques solides simples | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `pond_fish` | poissons de bassin : un corps, ses nageoires et ses variétés de couleur | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `paths` | ce dont est faite une allée carrossable ou une allée de jardin : une surface, ou des modules posés l'un après l'autre | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `terraces` | ce qui recouvre une terrasse, un patio ou un deck : lames, carrelage, pierre, béton | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `walls` | le parement d'un muret ou d'un mur de soutènement : enduit, pierre, brique, et sa couvertine | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `copings` | ce qui coiffe un muret, quel que soit son parement : dalles de pierre, briques sur chant, tuiles, tôle pliée | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `fences` | types de clôtures : hauteur, épaisseur, poteaux, ajourée ou pleine, haies | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `sprinklers` | modèles d'arroseurs de pelouse : ce qu'ils projettent, leur portée, l'arc qu'ils couvrent | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `vehicles` | silhouettes de voitures : quelques longueurs, et la répartition de la caisse entre capot, vitres, toit et coffre | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `materials` | ce dont on peut revêtir les parties d’un meuble posé : bois, tissus, cuirs, pierres, métaux, peints à partir de quelques nombres | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |

Le catalogue suit les conventions de
[reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog) : un dossier par
entrée, des schémas JSON, une release par section et le même format de release, de
sorte que l'[éditeur de catalogue](https://github.com/Elwinmage/catalog-editor) et le
client de catalogue traitent ses sections comme les autres, une fois qu'elles leur sont
déclarées. Voir [doc/consumers.md](../../doc/consumers.md).

Les entrées ne contiennent **que des données** : ni modèle 3D, ni texture. Un arbre, ce
sont quelques nombres et couleurs ; un objet, une liste de boîtes, de cylindres, de
sphères et de cônes ; la carte les dessine elle-même, dans son propre style, et une
section entière pèse quelques kilooctets. Voir [doc/format.md](../../doc/format.md).

## Organisation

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

Le nom d'un dossier est l'identifiant de l'entrée. Les identifiants sont **stables** :
les vues de maison y font référence ; une entrée n'est donc jamais renommée, seulement
supprimée.

## Arbres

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

- `shape` : `round` (une couronne de touffes de feuillage : chêne, bouleau, fruitiers,
  arbuste), `conical` (des cônes empilés, effilés jusqu'en bas : épicéa, sapin),
  `columnar` (une colonne de feuillage jusqu'au sol, arrondie au sommet : if, cyprès,
  thuya), `weeping` (un dôme bas d'où pendent des rideaux de branches : saule pleureur)
  ou `palm` (un tronc nu et un bouquet de palmes : palmier dattier, cocotier).
- Les dimensions sont en mètres, pour un arbre de la hauteur (`height`) par défaut ; la
  carte met tout l'arbre à l'échelle de la hauteur choisie à la pose, entre `min` et
  `max`.
- `seasons` : jusqu'à quatre rendus. `summer` est obligatoire ; une saison absente est
  dessinée comme l'été (suffisant pour la plupart des persistants). Chacun donne la
  couleur du feuillage (`foliage`), sa densité (`density` : 1 remplit la couronne, 0
  laisse les branches nues) et, en option, des fleurs (`flowers`), des fruits (`fruits`)
  et des feuilles ou pétales tombés (`fallen`), chacun avec une couleur et une quantité.
  La carte fond d'une saison à la suivante.
- `varieties` : les couleurs dans lesquelles un arbre existe, choisies à la plantation :
  chacune a un `id`, un `name` et la couleur de ses fleurs (`flowers`) et/ou de ses
  fruits (`fruits`) (une pomme rouge, jaune ou verte). Sans choix, les couleurs de
  `seasons` s'appliquent.
- `evergreen` : garde son feuillage en hiver. Un arbre caduc devrait donner ses quatre
  saisons.
- `keywords` : mots qui nomment l'arbre dans un plan Sweet Home 3D, afin qu'une plante
  du plan soit dessinée avec lui.

## Objets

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

- Un objet repose sur le sol, **centré sur son emprise**, sa face avant vers +z ; x est
  la largeur, y la hauteur, z la profondeur, en mètres.
- `parts` : `box`, `cylinder`, `sphere` ou `cone`, chacun avec ses trois dimensions, la
  position de son centre (`x`, `z`), l'élévation (`elevation`) de sa base et des
  rotations facultatives (`yaw`, `pitch`, `roll`, en degrés).
- `tint` : la pièce prend la couleur choisie pour l'objet à la pose (celle d'un meuble
  du plan, par exemple).
- La taille d'un objet est celle de ses pièces ; elle n'est pas écrite deux fois.

## Poissons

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

- La carte dessine elle-même le poisson, vu surtout de dessus : les dimensions de `body`
  sont des fractions de la longueur `length` (en mètres, du museau à la queue).
- `varieties` : la couleur du corps (`base`), éventuellement des flancs (`belly`) et des
  nageoires, des écailles métalliques (`metallic`) et des taches (`patches` : couleur,
  part du dos couverte, taille, emplacement). Chaque poisson d'un bassin reçoit une robe
  qui lui est propre, tirée de sa variété ; un bassin peut aussi donner ses propres
  couleurs.
- `swim` : vitesse de croisière, profondeur tenue en eau chaude, nage en banc.

## Allées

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

- Une allée est posée le long d'un axe et fait `width` mètres de large ; `draft` est la
  couleur dans laquelle elle est tracée sur le calque de l'éditeur.
- `kind: surface` est une bande d'un seul tenant. Sa texture est peinte à partir de
  nombres seulement -- couleur de base, `grain`, `speckles` (grains colorés, `stretch`
  changeant un gravier en éclat d'écorce ou en paillette d'ardoise), `joints` (les
  éléments d'une surface posée : pavés, dalles, lames) et `wheels` (deux ornières
  creusées dans un chemin enherbé) --, de sorte qu'une surface ajoutée ici ne demande
  aucune ligne de code dans la carte.
- `kind: module` pose des éléments l'un après l'autre, le sol apparaissant entre eux :
  `shapes` (`round`, `half-moon`, `slab`, `oval`, `stone`), `size` dans le sens de
  l'allée puis en travers, `thickness`, `gap`, et les couleurs `colors` parmi lesquelles
  ils sont tirés. `vary` dit à quel point ils diffèrent les uns des autres, pour qu'il
  n'y en ait pas deux tout à fait pareils.
- Pas japonais, traverses paysagères et rondins de bois sont la même famille `module`
  avec d'autres nombres : une traverse est une `slab` longue, un rondin un `round` épais.

## Terrasses, murs, couvertines et clôtures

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

Ces sections partagent une même `surface` : la texture peinte d'une `surface` d'allée,
sans les ornières, et avec `vary` dans ses `joints` pour des éléments de longueur
inégale (les pierres d'un mur en moellons assisés). Avec `"pattern": "irregular"`, les
joints n'ont plus de rangs du tout : des pierres de formes et de tailles inégales
imbriquées les unes dans les autres, certaines dans d'autres teintes (`tints`), chacune
bombée de son `relief` (un mur de pierres tout-venant, un opus incertum). `draft` est la
couleur de l'entrée sur le calque de l'éditeur.

- Une **terrasse** (`terraces`) est posée à plat sur le contour que l'utilisateur
  dessine, le sol étant nivelé dessous : `thickness` est la hauteur dont elle dépasse de
  ce sol, et les rangs de la `surface` courent en travers du sens de pose que
  l'utilisateur lui donne, de sorte que les lames d'un deck suivent ce sens.
- Un **mur** (`walls`) est le parement d'un muret ou d'un mur de soutènement. La
  `surface` se voit sur ses faces verticales, un rang étant une assise : `cell` donne
  d'abord la hauteur d'une pierre, puis sa longueur. `coping` le coiffe (`color`,
  `height`, `overhang`).
- Une **couvertine** (`copings`) est ce dont l'utilisateur coiffe un mur à la place du
  couronnement de son parement, ou sur un parement qui n'en a pas : `surface`, `height`
  au-dessus du sommet du mur, `overhang` de chaque côté et `drop`, la hauteur dont ses
  bords retombent sur les faces (une tôle pliée). Un rang de sa `surface` court le long
  du mur : `cell` donne d'abord la profondeur d'un rang en travers du mur -- plus
  profonde que la largeur de la couvertine pour un seul élément en travers, une brique
  sur chant ou une dalle --, puis la longueur d'un élément le long du mur. Elle n'a pas
  de `draft` : elle n'est pas tracée sur le calque.
- Une **clôture** (`fences`) est un type de clôture, un par côté d'une propriété :
  `height` (la hauteur usuelle et les bornes proposées), `thickness` (0 pour une simple
  nappe), `surface` et `posts` (`color`, `spacing`, `size`). `open` la rend ajourée --
  `pattern` `mesh` (grillage à mailles en losange), `grid` (panneau soudé) ou `bars`
  (barreaux entre deux lisses), `pitch` entre deux fils et `fill`, la part de la nappe
  qu'ils couvrent -- et `foliage` en fait une haie, au sommet irrégulier. Les couleurs
  `draft` des clôtures sont toutes différentes : elles distinguent les côtés d'une
  clôture pendant qu'on l'édite.

## Images

`scripts/render_previews.py` dessine `image.webp` et `thumb.webp` à partir du
descripteur, avec la même lecture du format que la carte : l'image d'un arbre montre ses
quatre saisons (printemps, été / automne, hiver), celle d'un poisson toutes ses
variétés, vues de dessus, et celle d'une allée un morceau vu à la verticale, à son
échelle réelle. Une terrasse est un carré vu de dessus, un mur un morceau vu de face
avec sa couvertine, et une clôture un tronçon à sa hauteur usuelle, avec ses poteaux.
Une photo ou un dessin de votre main peut les remplacer.

## Contenu du catalogue

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Arbres</b> (114)</summary>

|  | Arbre | Nom botanique | Forme | Feuillage | Hauteur | Saisons |
|---|---|---|---|---|---|---|
| <img src="../../trees/items/actinidia-arguta/thumb.webp" width="48" alt=""> | Kiwaï<br>`actinidia-arguta` | <i>Actinidia arguta 'Issai'</i> | arrondi | caduc | 5 m (2.25-8) | 4 saisons |
| <img src="../../trees/items/agapanthus-columba/thumb.webp" width="48" alt=""> | Agapanthe bleue<br>`agapanthus-columba` | <i>Agapanthus 'Columba'</i> | colonnaire | caduc | 0.7 m (0.32-1.12) | 4 saisons |
| <img src="../../trees/items/agapanthus-glacier-stream/thumb.webp" width="48" alt=""> | Agapanthe blanche<br>`agapanthus-glacier-stream` | <i>Agapanthus 'Glacier Stream'</i> | colonnaire | caduc | 0.9 m (0.41-1.44) | 4 saisons |
| <img src="../../trees/items/allium-neapolitanum/thumb.webp" width="48" alt=""> | Ail de Naples<br>`allium-neapolitanum` | <i>Allium neapolitanum</i> | arrondi | caduc | 0.4 m (0.18-0.64) | 4 saisons |
| <img src="../../trees/items/allium-schoenoprasum-corsican-white/thumb.webp" width="48" alt=""> | Ciboulette blanche<br>`allium-schoenoprasum-corsican-white` | <i>Allium schoenoprasum 'Corsican White'</i> | arrondi | caduc | 0.3 m (0.14-0.48) | 4 saisons |
| <img src="../../trees/items/althaea-officinalis/thumb.webp" width="48" alt=""> | Guimauve officinale<br>`althaea-officinalis` | <i>Althaea officinalis</i> | arrondi | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/amelanchier-ovalis/thumb.webp" width="48" alt=""> | Amélanchier commun<br>`amelanchier-ovalis` | <i>Amelanchier ovalis</i> | arrondi | caduc | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/apple-tree/thumb.webp" width="48" alt=""> | Pommier<br>`apple-tree` | <i>Malus domestica</i> | arrondi | caduc | 5 m (2.5-9) | 4 saisons |
| <img src="../../trees/items/apricot-tree/thumb.webp" width="48" alt=""> | Abricotier<br>`apricot-tree` | <i>Prunus armeniaca</i> | arrondi | caduc | 4.5 m (2-8) | 4 saisons |
| <img src="../../trees/items/artemisia-abrotanum/thumb.webp" width="48" alt=""> | Aurone<br>`artemisia-abrotanum` | <i>Artemisia abrotanum</i> | arrondi | persistant | 1 m (0.45-1.6) | 4 saisons |
| <img src="../../trees/items/aubrieta-mesange-bleue/thumb.webp" width="48" alt=""> | Aubriète 'Mésange Bleue'<br>`aubrieta-mesange-bleue` | <i>Aubrieta 'Mésange Bleue'</i> | arrondi | persistant | 0.15 m (0.1-0.24) | 4 saisons |
| <img src="../../trees/items/ballota-pseudodictamnus/thumb.webp" width="48" alt=""> | Ballote faux dictamne<br>`ballota-pseudodictamnus` | <i>Ballota pseudodictamnus</i> | arrondi | persistant | 0.6 m (0.27-0.96) | 4 saisons |
| <img src="../../trees/items/brassica-oleracea-daubenton/thumb.webp" width="48" alt=""> | Chou perpétuel Daubenton<br>`brassica-oleracea-daubenton` | <i>Brassica oleracea var. ramosa</i> | colonnaire | persistant | 0.9 m (0.41-1.44) | 4 saisons |
| <img src="../../trees/items/buddleja-davidii-nanho-blue/thumb.webp" width="48" alt=""> | Arbre aux papillons 'Nanho Blue'<br>`buddleja-davidii-nanho-blue` | <i>Buddleja davidii 'Nanho Blue'</i> | arrondi | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/buddleja-lochinch/thumb.webp" width="48" alt=""> | Arbre aux papillons 'Lochinch'<br>`buddleja-lochinch` | <i>Buddleja x fallowiana 'Lochinch'</i> | arrondi | caduc | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/campanula-portenschlagiana/thumb.webp" width="48" alt=""> | Campanule des murs<br>`campanula-portenschlagiana` | <i>Campanula portenschlagiana</i> | arrondi | caduc | 0.15 m (0.1-0.24) | 4 saisons |
| <img src="../../trees/items/canary-palm/thumb.webp" width="48" alt=""> | Palmier des Canaries<br>`canary-palm` | <i>Phoenix canariensis</i> | palmier | persistant | 9 m (3-20) | 4 saisons |
| <img src="../../trees/items/cephalaria-gigantea/thumb.webp" width="48" alt=""> | Scabieuse géante<br>`cephalaria-gigantea` | <i>Cephalaria gigantea</i> | colonnaire | caduc | 2 m (0.9-3.2) | 4 saisons |
| <img src="../../trees/items/cerastium-tomentosum/thumb.webp" width="48" alt=""> | Oreille de souris<br>`cerastium-tomentosum` | <i>Cerastium tomentosum</i> | arrondi | persistant | 0.15 m (0.1-0.24) | 4 saisons |
| <img src="../../trees/items/cherry-tree/thumb.webp" width="48" alt=""> | Cerisier<br>`cherry-tree` | <i>Prunus avium</i> | arrondi | caduc | 7 m (3-15) | 4 saisons |
| <img src="../../trees/items/chimonanthus-praecox/thumb.webp" width="48" alt=""> | Chimonanthe précoce<br>`chimonanthus-praecox` | <i>Chimonanthus praecox</i> | arrondi | caduc | 2.5 m (1.12-4) | 4 saisons |
| <img src="../../trees/items/coconut-palm/thumb.webp" width="48" alt=""> | Cocotier<br>`coconut-palm` | <i>Cocos nucifera</i> | palmier | persistant | 13 m (4-28) | 4 saisons |
| <img src="../../trees/items/corylus-maxima-purpurea/thumb.webp" width="48" alt=""> | Noisetier pourpre<br>`corylus-maxima-purpurea` | <i>Corylus maxima 'Purpurea'</i> | colonnaire | caduc | 5 m (2.25-8) | 4 saisons |
| <img src="../../trees/items/cotoneaster-lacteus/thumb.webp" width="48" alt=""> | Cotonéaster laiteux<br>`cotoneaster-lacteus` | <i>Cotoneaster lacteus</i> | arrondi | persistant | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/cynara-scolymus/thumb.webp" width="48" alt=""> | Artichaut<br>`cynara-scolymus` | <i>Cynara scolymus</i> | arrondi | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/date-palm/thumb.webp" width="48" alt=""> | Palmier dattier<br>`date-palm` | <i>Phoenix dactylifera</i> | palmier | persistant | 12 m (4-25) | 4 saisons |
| <img src="../../trees/items/diospyros-kaki/thumb.webp" width="48" alt=""> | Plaqueminier<br>`diospyros-kaki` | <i>Diospyros kaki 'Nikita's Gift'</i> | arrondi | caduc | 5 m (2.25-8) | 4 saisons |
| <img src="../../trees/items/dryopteris-filix-mas/thumb.webp" width="48" alt=""> | Fougère mâle<br>`dryopteris-filix-mas` | <i>Dryopteris filix-mas</i> | colonnaire | caduc | 1 m (0.45-1.6) | 4 saisons |
| <img src="../../trees/items/elaeagnus-ebbingei/thumb.webp" width="48" alt=""> | Chalef de Ebbing<br>`elaeagnus-ebbingei` | <i>Elaeagnus x ebbingei</i> | arrondi | persistant | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/elder/thumb.webp" width="48" alt=""> | Sureau noir<br>`elder` | <i>Sambucus nigra</i> | arrondi | caduc | 4 m (2-7) | 4 saisons |
| <img src="../../trees/items/erigeron-karvinskianus/thumb.webp" width="48" alt=""> | Vergerette de Karvinski<br>`erigeron-karvinskianus` | <i>Erigeron karvinskianus</i> | arrondi | caduc | 0.2 m (0.1-0.32) | 4 saisons |
| <img src="../../trees/items/erysimum-bowles-mauve/thumb.webp" width="48" alt=""> | Giroflée arbustive 'Bowles Mauve'<br>`erysimum-bowles-mauve` | <i>Erysimum 'Bowles Mauve'</i> | arrondi | persistant | 0.9 m (0.41-1.44) | 4 saisons |
| <img src="../../trees/items/eucalyptus/thumb.webp" width="48" alt=""> | Eucalyptus<br>`eucalyptus` | <i>Eucalyptus globulus</i> | arrondi | persistant | 14 m (6-30) | été |
| <img src="../../trees/items/foeniculum-vulgare/thumb.webp" width="48" alt=""> | Fenouil commun<br>`foeniculum-vulgare` | <i>Foeniculum vulgare</i> | colonnaire | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/fuchsia-regia-reitzii/thumb.webp" width="48" alt=""> | Fuchsia royal<br>`fuchsia-regia-reitzii` | <i>Fuchsia regia subsp. reitzii</i> | arrondi | caduc | 1.25 m (0.56-2) | 4 saisons |
| <img src="../../trees/items/gaura-lindheimeri-blanche/thumb.webp" width="48" alt=""> | Gaura de Lindheimer 'Blanche'<br>`gaura-lindheimeri-blanche` | <i>Gaura lindheimeri 'Blanche'</i> | colonnaire | caduc | 1.2 m (0.54-1.92) | 4 saisons |
| <img src="../../trees/items/gaura-lindheimeri-brise-fraiche/thumb.webp" width="48" alt=""> | Gaura blanc pur<br>`gaura-lindheimeri-brise-fraiche` | <i>Gaura lindheimeri 'Brise Fraîche'</i> | colonnaire | caduc | 0.9 m (0.41-1.44) | 4 saisons |
| <img src="../../trees/items/geranium-macrorrhizum-spessart/thumb.webp" width="48" alt=""> | Géranium vivace 'Spessart'<br>`geranium-macrorrhizum-spessart` | <i>Geranium macrorrhizum 'Spessart'</i> | arrondi | persistant | 0.3 m (0.14-0.48) | 4 saisons |
| <img src="../../trees/items/helichrysum-italicum/thumb.webp" width="48" alt=""> | Immortelle d'Italie<br>`helichrysum-italicum` | <i>Helichrysum italicum 'Miel & Curry'</i> | arrondi | persistant | 0.5 m (0.23-0.8) | 4 saisons |
| <img src="../../trees/items/helleborus-foetidus/thumb.webp" width="48" alt=""> | Hellébore fétide<br>`helleborus-foetidus` | <i>Helleborus foetidus</i> | colonnaire | persistant | 0.8 m (0.36-1.28) | 4 saisons |
| <img src="../../trees/items/hemerocallis-citrina/thumb.webp" width="48" alt=""> | Lis d'un jour citron<br>`hemerocallis-citrina` | <i>Hemerocallis citrina</i> | arrondi | caduc | 0.9 m (0.41-1.44) | 4 saisons |
| <img src="../../trees/items/hemerocallis-gentle-shepherd/thumb.webp" width="48" alt=""> | Lis d'un jour 'Gentle Shepherd'<br>`hemerocallis-gentle-shepherd` | <i>Hemerocallis 'Gentle Shepherd'</i> | colonnaire | caduc | 0.8 m (0.36-1.28) | 4 saisons |
| <img src="../../trees/items/hemerocallis-white-temptation/thumb.webp" width="48" alt=""> | Lis d'un jour 'White Temptation'<br>`hemerocallis-white-temptation` | <i>Hemerocallis 'White Temptation'</i> | colonnaire | caduc | 0.8 m (0.36-1.28) | 4 saisons |
| <img src="../../trees/items/hyssopus-officinalis/thumb.webp" width="48" alt=""> | Hysope officinale<br>`hyssopus-officinalis` | <i>Hyssopus officinalis</i> | arrondi | caduc | 0.6 m (0.27-0.96) | 4 saisons |
| <img src="../../trees/items/japanese-cherry/thumb.webp" width="48" alt=""> | Cerisier du Japon<br>`japanese-cherry` | <i>Prunus serrulata</i> | arrondi | caduc | 6 m (3-10) | 4 saisons |
| <img src="../../trees/items/judas-tree/thumb.webp" width="48" alt=""> | Arbre de Judée<br>`judas-tree` | <i>Cercis siliquastrum</i> | arrondi | caduc | 6 m (3-10) | 4 saisons |
| <img src="../../trees/items/knautia-macedonica-mars-midget/thumb.webp" width="48" alt=""> | Petite scabieuse<br>`knautia-macedonica-mars-midget` | <i>Knautia macedonica 'Mars Midget'</i> | colonnaire | persistant | 0.7 m (0.32-1.12) | 4 saisons |
| <img src="../../trees/items/levisticum-officinale/thumb.webp" width="48" alt=""> | Livèche<br>`levisticum-officinale` | <i>Levisticum officinale</i> | colonnaire | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/leycesteria-formosa/thumb.webp" width="48" alt=""> | Arbre aux faisans<br>`leycesteria-formosa` | <i>Leycesteria formosa</i> | arrondi | caduc | 2 m (0.9-3.2) | 4 saisons |
| <img src="../../trees/items/ligustrum-obtusifolium-ilvomassi/thumb.webp" width="48" alt=""> | Troène 'Ilvomassi'<br>`ligustrum-obtusifolium-ilvomassi` | <i>Ligustrum obtusifolium 'Ilvomassi'</i> | arrondi | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/ligustrum-vulgare/thumb.webp" width="48" alt=""> | Troène d'Europe<br>`ligustrum-vulgare` | <i>Ligustrum vulgare</i> | arrondi | caduc | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/lonicera-fragrantissima/thumb.webp" width="48" alt=""> | Chèvrefeuille d'hiver<br>`lonicera-fragrantissima` | <i>Lonicera fragrantissima</i> | arrondi | caduc | 2.5 m (1.12-4) | 4 saisons |
| <img src="../../trees/items/lonicera-kamtschatica/thumb.webp" width="48" alt=""> | Baie de mai<br>`lonicera-kamtschatica` | <i>Lonicera kamtschatica</i> | arrondi | caduc | 1.3 m (0.59-2.08) | 4 saisons |
| <img src="../../trees/items/lotus/thumb.webp" width="48" alt=""> | Lotus<br>`lotus` | <i>Nelumbo nucifera</i> | émergé | caduc | 1.1 m (0.5-2) | 4 saisons |
| <img src="../../trees/items/melissa-officinalis/thumb.webp" width="48" alt=""> | Mélisse officinale<br>`melissa-officinalis` | <i>Melissa officinalis</i> | arrondi | caduc | 0.8 m (0.36-1.28) | 4 saisons |
| <img src="../../trees/items/miscanthus-sinensis-zebrinus/thumb.webp" width="48" alt=""> | Eulalie 'Zebrinus'<br>`miscanthus-sinensis-zebrinus` | <i>Miscanthus sinensis 'Zebrinus'</i> | colonnaire | caduc | 1.6 m (0.72-2.56) | 4 saisons |
| <img src="../../trees/items/monarda-beauty-of-cobham/thumb.webp" width="48" alt=""> | Bergamote rose<br>`monarda-beauty-of-cobham` | <i>Monarda fistulosa 'Beauty of Cobham'</i> | colonnaire | caduc | 0.9 m (0.41-1.44) | 4 saisons |
| <img src="../../trees/items/monarda-gardenview-scarlet/thumb.webp" width="48" alt=""> | Bergamote rouge<br>`monarda-gardenview-scarlet` | <i>Monarda fistulosa 'Gardenview Scarlet'</i> | arrondi | caduc | 0.8 m (0.36-1.28) | 4 saisons |
| <img src="../../trees/items/musa-basjoo/thumb.webp" width="48" alt=""> | Bananier du Japon<br>`musa-basjoo` | <i>Musa basjoo 'Dajiao'</i> | palmier | persistant | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/myrtus-communis/thumb.webp" width="48" alt=""> | Myrte commun<br>`myrtus-communis` | <i>Myrtus communis</i> | arrondi | persistant | 2 m (0.9-3.2) | 4 saisons |
| <img src="../../trees/items/myrtus-communis-variegata/thumb.webp" width="48" alt=""> | Myrte panaché<br>`myrtus-communis-variegata` | <i>Myrtus communis 'Variegata'</i> | arrondi | persistant | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/nepeta-subsessilis/thumb.webp" width="48" alt=""> | Chataire du Japon<br>`nepeta-subsessilis` | <i>Nepeta subsessilis</i> | colonnaire | caduc | 1.2 m (0.54-1.92) | 4 saisons |
| <img src="../../trees/items/norway-spruce/thumb.webp" width="48" alt=""> | Épicéa<br>`norway-spruce` | <i>Picea abies</i> | conique | persistant | 14 m (4-35) | 4 saisons |
| <img src="../../trees/items/oak/thumb.webp" width="48" alt=""> | Chêne<br>`oak` | <i>Quercus robur</i> | arrondi | caduc | 9 m (4-25) | 4 saisons |
| <img src="../../trees/items/oleander/thumb.webp" width="48" alt=""> | Laurier-rose<br>`oleander` | <i>Nerium oleander</i> | arrondi | persistant | 3 m (1-6) | 4 saisons |
| <img src="../../trees/items/olive/thumb.webp" width="48" alt=""> | Olivier<br>`olive` | <i>Olea europaea</i> | arrondi | persistant | 5 m (2-12) | 4 saisons |
| <img src="../../trees/items/origanum-vulgare/thumb.webp" width="48" alt=""> | Origan<br>`origanum-vulgare` | <i>Origanum vulgare</i> | arrondi | caduc | 0.4 m (0.18-0.64) | 4 saisons |
| <img src="../../trees/items/osmanthus-burkwoodii/thumb.webp" width="48" alt=""> | Osmanthe de Burkwood<br>`osmanthus-burkwoodii` | <i>Osmanthus x burkwoodii</i> | arrondi | persistant | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/panicum-virgatum-cloud-nine/thumb.webp" width="48" alt=""> | Panic érigé 'Cloud Nine'<br>`panicum-virgatum-cloud-nine` | <i>Panicum virgatum 'Cloud Nine'</i> | colonnaire | caduc | 2 m (0.9-3.2) | 4 saisons |
| <img src="../../trees/items/panicum-virgatum-dallas-blues/thumb.webp" width="48" alt=""> | Panic érigé 'Dallas Blues'<br>`panicum-virgatum-dallas-blues` | <i>Panicum virgatum 'Dallas Blues'</i> | colonnaire | caduc | 1.7 m (0.77-2.72) | 4 saisons |
| <img src="../../trees/items/pear-tree/thumb.webp" width="48" alt=""> | Poirier<br>`pear-tree` | <i>Pyrus communis</i> | arrondi | caduc | 6 m (3-12) | 4 saisons |
| <img src="../../trees/items/philadelphus-coronarius/thumb.webp" width="48" alt=""> | Jasmin des poètes<br>`philadelphus-coronarius` | <i>Philadelphus coronarius</i> | arrondi | caduc | 2.5 m (1.12-4) | 4 saisons |
| <img src="../../trees/items/philadelphus-pearls-of-perfume/thumb.webp" width="48" alt=""> | Seringat 'Pearls of Perfume'<br>`philadelphus-pearls-of-perfume` | <i>Philadelphus 'Pearls of Perfume'</i> | colonnaire | caduc | 1.2 m (0.54-1.92) | 4 saisons |
| <img src="../../trees/items/phlomis-russeliana/thumb.webp" width="48" alt=""> | Phlomis de Russell<br>`phlomis-russeliana` | <i>Phlomis russeliana</i> | arrondi | caduc | 0.9 m (0.41-1.44) | 4 saisons |
| <img src="../../trees/items/pine/thumb.webp" width="48" alt=""> | Pin sylvestre<br>`pine` | <i>Pinus sylvestris</i> | arrondi | persistant | 10 m (3-25) | 4 saisons |
| <img src="../../trees/items/pistacia-lentiscus/thumb.webp" width="48" alt=""> | Pistachier lentisque<br>`pistacia-lentiscus` | <i>Pistacia lentiscus</i> | arrondi | persistant | 2 m (0.9-3.2) | 4 saisons |
| <img src="../../trees/items/pittosporum-heterophyllum/thumb.webp" width="48" alt=""> | Oranger de Chine<br>`pittosporum-heterophyllum` | <i>Pittosporum heterophyllum</i> | arrondi | persistant | 2.5 m (1.12-4) | 4 saisons |
| <img src="../../trees/items/prunus-cerasifera-pissardii/thumb.webp" width="48" alt=""> | Prunier myrobolan pourpre<br>`prunus-cerasifera-pissardii` | <i>Prunus cerasifera 'Pissardii'</i> | arrondi | caduc | 7 m (3.15-11.2) | 4 saisons |
| <img src="../../trees/items/prunus-domestica-mirabelle/thumb.webp" width="48" alt=""> | Prunier mirabelle<br>`prunus-domestica-mirabelle` | <i>Prunus domestica 'Mirabelle de Nancy'</i> | arrondi | caduc | 6 m (2.7-9.6) | 4 saisons |
| <img src="../../trees/items/prunus-laurocerasus-otto-luyken/thumb.webp" width="48" alt=""> | Laurier-cerise 'Otto Luyken'<br>`prunus-laurocerasus-otto-luyken` | <i>Prunus laurocerasus 'Otto Luyken'</i> | arrondi | persistant | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/rheum-rhabarbarum-victoria/thumb.webp" width="48" alt=""> | Rhubarbe 'Victoria'<br>`rheum-rhabarbarum-victoria` | <i>Rheum rhabarbarum 'Victoria'</i> | arrondi | caduc | 0.6 m (0.27-0.96) | 4 saisons |
| <img src="../../trees/items/ribes-nigrum/thumb.webp" width="48" alt=""> | Cassissier<br>`ribes-nigrum` | <i>Ribes nigrum</i> | arrondi | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/ribes-rubrum/thumb.webp" width="48" alt=""> | Groseillier à grappes<br>`ribes-rubrum` | <i>Ribes rubrum</i> | arrondi | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/ribes-uva-crispa/thumb.webp" width="48" alt=""> | Groseillier à maquereaux<br>`ribes-uva-crispa` | <i>Ribes uva-crispa</i> | arrondi | caduc | 1 m (0.45-1.6) | 4 saisons |
| <img src="../../trees/items/rosa-canina/thumb.webp" width="48" alt=""> | Églantier<br>`rosa-canina` | <i>Rosa canina</i> | arrondi | caduc | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/rosa-damascena-trigintipetala/thumb.webp" width="48" alt=""> | Rosier de Damas<br>`rosa-damascena-trigintipetala` | <i>Rosa x damascena 'Trigintipetala'</i> | arrondi | caduc | 1.8 m (0.81-2.88) | 4 saisons |
| <img src="../../trees/items/rosa-rugosa-roseraie-de-lhay/thumb.webp" width="48" alt=""> | Rosier rugueux 'Roseraie de l'Hay'<br>`rosa-rugosa-roseraie-de-lhay` | <i>Rosa rugosa 'Roseraie de l'Hay'</i> | arrondi | caduc | 2 m (0.9-3.2) | 4 saisons |
| <img src="../../trees/items/rosmarinus-prostratus/thumb.webp" width="48" alt=""> | Romarin rampant<br>`rosmarinus-prostratus` | <i>Rosmarinus officinalis 'Prostratus'</i> | arrondi | persistant | 0.6 m (0.27-0.96) | 4 saisons |
| <img src="../../trees/items/rumex-acetosa/thumb.webp" width="48" alt=""> | Oseille sauvage<br>`rumex-acetosa` | <i>Rumex acetosa</i> | arrondi | caduc | 0.3 m (0.14-0.48) | 4 saisons |
| <img src="../../trees/items/rumex-sanguineus/thumb.webp" width="48" alt=""> | Oseille sanguine<br>`rumex-sanguineus` | <i>Rumex sanguineus</i> | arrondi | caduc | 0.4 m (0.18-0.64) | 4 saisons |
| <img src="../../trees/items/salvia-amethyst-lips/thumb.webp" width="48" alt=""> | Sauge arbustive 'Amethyst Lips'<br>`salvia-amethyst-lips` | <i>Salvia microphylla 'Amethyst Lips'</i> | arrondi | caduc | 0.9 m (0.41-1.44) | 4 saisons |
| <img src="../../trees/items/salvia-bordeaux/thumb.webp" width="48" alt=""> | Sauge arbustive 'Bordeaux'<br>`salvia-bordeaux` | <i>Salvia microphylla 'Bordeaux'</i> | colonnaire | caduc | 1 m (0.45-1.6) | 4 saisons |
| <img src="../../trees/items/salvia-hot-lips/thumb.webp" width="48" alt=""> | Sauge arbustive 'Hot Lips'<br>`salvia-hot-lips` | <i>Salvia microphylla 'Hot Lips'</i> | arrondi | caduc | 0.9 m (0.41-1.44) | 4 saisons |
| <img src="../../trees/items/salvia-la-siesta/thumb.webp" width="48" alt=""> | Sauge arbustive 'La Siesta'<br>`salvia-la-siesta` | <i>Salvia microphylla 'La Siesta'</i> | arrondi | caduc | 0.7 m (0.32-1.12) | 4 saisons |
| <img src="../../trees/items/salvia-officinalis-purpurascens/thumb.webp" width="48" alt=""> | Sauge officinale pourpre<br>`salvia-officinalis-purpurascens` | <i>Salvia officinalis 'Purpurascens'</i> | arrondi | persistant | 0.5 m (0.23-0.8) | 4 saisons |
| <img src="../../trees/items/salvia-sclarea/thumb.webp" width="48" alt=""> | Sauge sclarée<br>`salvia-sclarea` | <i>Salvia sclarea</i> | colonnaire | caduc | 1 m (0.45-1.6) | 4 saisons |
| <img src="../../trees/items/salvia-spathacea/thumb.webp" width="48" alt=""> | Sauge colibri<br>`salvia-spathacea` | <i>Salvia spathacea</i> | arrondi | caduc | 0.7 m (0.32-1.12) | 4 saisons |
| <img src="../../trees/items/sambucus-nigra-black-lace/thumb.webp" width="48" alt=""> | Sureau noir 'Black Lace'<br>`sambucus-nigra-black-lace` | <i>Sambucus nigra 'Black Lace'</i> | arrondi | caduc | 2.5 m (1.12-4) | 4 saisons |
| <img src="../../trees/items/silver-fir/thumb.webp" width="48" alt=""> | Sapin pectiné<br>`silver-fir` | <i>Abies alba</i> | conique | persistant | 16 m (4-40) | 4 saisons |
| <img src="../../trees/items/stipa-gigantea/thumb.webp" width="48" alt=""> | Stipe géante<br>`stipa-gigantea` | <i>Stipa gigantea</i> | colonnaire | persistant | 2 m (0.9-3.2) | 4 saisons |
| <img src="../../trees/items/stone-pine/thumb.webp" width="48" alt=""> | Pin parasol<br>`stone-pine` | <i>Pinus pinea</i> | arrondi | persistant | 12 m (4-25) | 4 saisons |
| <img src="../../trees/items/syringa-microphylla-superba/thumb.webp" width="48" alt=""> | Lilas de Chine<br>`syringa-microphylla-superba` | <i>Syringa microphylla 'Superba'</i> | arrondi | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/syringa-vulgaris/thumb.webp" width="48" alt=""> | Lilas commun<br>`syringa-vulgaris` | <i>Syringa vulgaris</i> | arrondi | caduc | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/verbascum-olympicum/thumb.webp" width="48" alt=""> | Molène de l'Olympe<br>`verbascum-olympicum` | <i>Verbascum olympicum</i> | colonnaire | persistant | 1.8 m (0.81-2.88) | 4 saisons |
| <img src="../../trees/items/verbascum-phlomoides-spica/thumb.webp" width="48" alt=""> | Molène blanche<br>`verbascum-phlomoides-spica` | <i>Verbascum phlomoides 'Spica'</i> | colonnaire | caduc | 1.5 m (0.68-2.4) | 4 saisons |
| <img src="../../trees/items/viburnum-rhytidophyllum/thumb.webp" width="48" alt=""> | Viorne à feuilles ridées<br>`viburnum-rhytidophyllum` | <i>Viburnum rhytidophyllum</i> | arrondi | persistant | 3.5 m (1.57-5.6) | 4 saisons |
| <img src="../../trees/items/viburnum-tinus/thumb.webp" width="48" alt=""> | Viorne tin<br>`viburnum-tinus` | <i>Viburnum tinus</i> | arrondi | persistant | 2.5 m (1.12-4) | 4 saisons |
| <img src="../../trees/items/vinca-major/thumb.webp" width="48" alt=""> | Grande pervenche<br>`vinca-major` | <i>Vinca major</i> | arrondi | persistant | 0.3 m (0.14-0.48) | 4 saisons |
| <img src="../../trees/items/vinca-minor/thumb.webp" width="48" alt=""> | Petite pervenche<br>`vinca-minor` | <i>Vinca minor</i> | arrondi | persistant | 0.25 m (0.11-0.4) | 4 saisons |
| <img src="../../trees/items/vitex-agnus-castus/thumb.webp" width="48" alt=""> | Poivre des moines<br>`vitex-agnus-castus` | <i>Vitex agnus-castus</i> | arrondi | caduc | 3 m (1.35-4.8) | 4 saisons |
| <img src="../../trees/items/vitis-vinifera/thumb.webp" width="48" alt=""> | Vigne<br>`vitis-vinifera` | <i>Vitis vinifera</i> | colonnaire | caduc | 5 m (2.25-8) | 4 saisons |
| <img src="../../trees/items/water-lily/thumb.webp" width="48" alt=""> | Nénuphar<br>`water-lily` | <i>Nymphaea</i> | flottant | caduc | 0.15 m (0.08-0.3) | 4 saisons |
| <img src="../../trees/items/weeping-willow/thumb.webp" width="48" alt=""> | Saule pleureur<br>`weeping-willow` | <i>Salix babylonica</i> | pleureur | caduc | 10 m (5-18) | 4 saisons |
| <img src="../../trees/items/yew/thumb.webp" width="48" alt=""> | If<br>`yew` | <i>Taxus baccata</i> | colonnaire | persistant | 6 m (1.5-15) | 4 saisons |

</details>

<details>
<summary><b>Objets</b> (114)</summary>

|  | Id | Objet | Catégorie | Largeur x profondeur x hauteur | Pièces |
|---|---|---|---|---|---|
| <img src="../../objects/items/bench/thumb.webp" width="48" alt=""> | `bench` | Banc | assise | 1.4 x 0.36 x 0.47 m | 5 |
| <img src="../../objects/items/sofa-2-seats/thumb.webp" width="48" alt=""> | `sofa-2-seats` | Canapé 2 places | assise | 1.5 x 0.9 x 0.58 m | 7 |
| <img src="../../objects/items/sofa-3-seats/thumb.webp" width="48" alt=""> | `sofa-3-seats` | Canapé 3 places | assise | 2.1 x 0.9 x 0.58 m | 8 |
| <img src="../../objects/items/chair/thumb.webp" width="48" alt=""> | `chair` | Chaise | assise | 0.42 x 0.42 x 0.9 m | 7 |
| <img src="../../objects/items/office-chair/thumb.webp" width="48" alt=""> | `office-chair` | Chaise de bureau | assise | 0.64 x 0.64 x 1.1 m | 13 |
| <img src="../../objects/items/armchair/thumb.webp" width="48" alt=""> | `armchair` | Fauteuil | assise | 0.84 x 0.84 x 0.6 m | 5 |
| <img src="../../objects/items/gaming-chair/thumb.webp" width="48" alt=""> | `gaming-chair` | Fauteuil gaming | assise | 0.68 x 0.71 x 1.34 m | 18 |
| <img src="../../objects/items/stool/thumb.webp" width="48" alt=""> | `stool` | Tabouret | assise | 0.34 x 0.34 x 0.46 m | 5 |
| <img src="../../objects/items/bar-stool/thumb.webp" width="48" alt=""> | `bar-stool` | Tabouret de bar | assise | 0.42 x 0.42 x 0.76 m | 4 |
| <img src="../../objects/items/blink-outdoor-4/thumb.webp" width="48" alt=""> | `blink-outdoor-4` | Blink Outdoor 4 | caméra | 0.07 x 0.09 x 0.07 m | 4 |
| <img src="../../objects/items/camera-dome/thumb.webp" width="48" alt=""> | `camera-dome` | Caméra dôme | caméra | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/camera-fisheye/thumb.webp" width="48" alt=""> | `camera-fisheye` | Caméra fisheye de plafond | caméra | 0.12 x 0.12 x 0.05 m | 2 |
| <img src="../../objects/items/camera-pan-tilt/thumb.webp" width="48" alt=""> | `camera-pan-tilt` | Caméra motorisée d’intérieur | caméra | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/camera-turret/thumb.webp" width="48" alt=""> | `camera-turret` | Caméra tourelle | caméra | 0.12 x 0.13 x 0.12 m | 3 |
| <img src="../../objects/items/camera-bullet/thumb.webp" width="48" alt=""> | `camera-bullet` | Caméra tube | caméra | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/eufy-video-doorbell-e340/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-e340` | eufy Video Doorbell E340 | caméra | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-s330/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-s330` | eufy Video Doorbell S330 | caméra | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufycam-3-s330/thumb.webp" width="48" alt=""> | `eufycam-3-s330` | eufyCam 3 (S330) | caméra | 0.09 x 0.09 x 0.1 m | 4 |
| <img src="../../objects/items/ezviz-c8c/thumb.webp" width="48" alt=""> | `ezviz-c8c` | EZVIZ C8c | caméra | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/ezviz-h8c/thumb.webp" width="48" alt=""> | `ezviz-h8c` | EZVIZ H8c | caméra | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/nest-cam-battery/thumb.webp" width="48" alt=""> | `nest-cam-battery` | Google Nest Cam (batterie) | caméra | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/nest-cam-indoor-wired/thumb.webp" width="48" alt=""> | `nest-cam-indoor-wired` | Google Nest Cam Indoor (filaire, 3e gén.) | caméra | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/reolink-duo-2/thumb.webp" width="48" alt=""> | `reolink-duo-2` | Reolink Duo 2 (WiFi / batterie) | caméra | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2-poe` | Reolink Duo 2 PoE | caméra | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2v-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2v-poe` | Reolink Duo 2V PoE | caméra | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-poe/thumb.webp" width="48" alt=""> | `reolink-duo-poe` | Reolink Duo PoE | caméra | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-rlc-510a/thumb.webp" width="48" alt=""> | `reolink-rlc-510a` | Reolink RLC-510A | caméra | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-rlc-520a/thumb.webp" width="48" alt=""> | `reolink-rlc-520a` | Reolink RLC-520A | caméra | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/reolink-rlc-810a/thumb.webp" width="48" alt=""> | `reolink-rlc-810a` | Reolink RLC-810A | caméra | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-video-doorbell-battery/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-battery` | Reolink Video Doorbell Battery | caméra | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/reolink-video-doorbell-poe/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-poe` | Reolink Video Doorbell PoE | caméra | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-battery-doorbell-pro/thumb.webp" width="48" alt=""> | `ring-battery-doorbell-pro` | Ring Battery Doorbell Pro | caméra | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-outdoor-cam/thumb.webp" width="48" alt=""> | `ring-outdoor-cam` | Ring Outdoor Cam (Stick Up Cam) | caméra | 0.07 x 0.09 x 0.08 m | 4 |
| <img src="../../objects/items/ring-spotlight-cam-plus/thumb.webp" width="48" alt=""> | `ring-spotlight-cam-plus` | Ring Spotlight Cam Plus | caméra | 0.11 x 0.09 x 0.11 m | 5 |
| <img src="../../objects/items/video-doorbell/thumb.webp" width="48" alt=""> | `video-doorbell` | Sonnette vidéo | caméra | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/tapo-c200/thumb.webp" width="48" alt=""> | `tapo-c200` | Tapo C200 | caméra | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/tapo-c500/thumb.webp" width="48" alt=""> | `tapo-c500` | Tapo C500 | caméra | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/unifi-g4-bullet/thumb.webp" width="48" alt=""> | `unifi-g4-bullet` | UniFi G4 Bullet | caméra | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g4-doorbell-pro/thumb.webp" width="48" alt=""> | `unifi-g4-doorbell-pro` | UniFi G4 Doorbell Pro | caméra | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/unifi-g4-pro/thumb.webp" width="48" alt=""> | `unifi-g4-pro` | UniFi G4 Pro | caméra | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g5-bullet/thumb.webp" width="48" alt=""> | `unifi-g5-bullet` | UniFi G5 Bullet | caméra | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/snowman/thumb.webp" width="48" alt=""> | `snowman` | Bonhomme de neige | décoration | 1.45 x 0.86 x 1.77 m | 15 |
| <img src="../../objects/items/christmas-presents/thumb.webp" width="48" alt=""> | `christmas-presents` | Cadeaux de Noël | décoration | 0.93 x 0.72 x 0.49 m | 12 |
| <img src="../../objects/items/jack-o-lantern/thumb.webp" width="48" alt=""> | `jack-o-lantern` | Citrouille d’Halloween | décoration | 0.5 x 0.51 x 0.5 m | 13 |
| <img src="../../objects/items/floor-lamp/thumb.webp" width="48" alt=""> | `floor-lamp` | Lampadaire | décoration | 0.4 x 0.4 x 1.68 m | 3 |
| <img src="../../objects/items/table-lamp/thumb.webp" width="48" alt=""> | `table-lamp` | Lampe de chevet | décoration | 0.28 x 0.28 x 0.5 m | 4 |
| <img src="../../objects/items/mirror/thumb.webp" width="48" alt=""> | `mirror` | Miroir sur pied | décoration | 0.6 x 0.67 x 1.69 m | 3 |
| <img src="../../objects/items/easter-basket/thumb.webp" width="48" alt=""> | `easter-basket` | Panier d’œufs de Pâques | décoration | 0.52 x 0.5 x 0.52 m | 20 |
| <img src="../../objects/items/piano/thumb.webp" width="48" alt=""> | `piano` | Piano droit | décoration | 1.5 x 0.6 x 1.25 m | 5 |
| <img src="../../objects/items/plant-pot/thumb.webp" width="48" alt=""> | `plant-pot` | Plante en pot | décoration | 0.62 x 0.62 x 1.18 m | 3 |
| <img src="../../objects/items/light-reindeer/thumb.webp" width="48" alt=""> | `light-reindeer` | Renne lumineux | décoration | 0.71 x 1.32 x 1.83 m | 15 |
| <img src="../../objects/items/christmas-tree/thumb.webp" width="48" alt=""> | `christmas-tree` | Sapin de Noël | décoration | 1.54 x 1.5 x 2.32 m | 35 |
| <img src="../../objects/items/rug/thumb.webp" width="48" alt=""> | `rug` | Tapis | décoration | 2 x 1.4 x 0.01 m | 2 |
| <img src="../../objects/items/sun-lounger/thumb.webp" width="48" alt=""> | `sun-lounger` | Bain de soleil | jardin | 0.66 x 1.86 x 0.72 m | 6 |
| <img src="../../objects/items/barbecue/thumb.webp" width="48" alt=""> | `barbecue` | Barbecue | jardin | 0.91 x 0.5 x 1.17 m | 9 |
| <img src="../../objects/items/garden-chair/thumb.webp" width="48" alt=""> | `garden-chair` | Chaise de jardin | jardin | 0.5 x 0.5 x 0.89 m | 8 |
| <img src="../../objects/items/planter/thumb.webp" width="48" alt=""> | `planter` | Jardinière | jardin | 1 x 0.4 x 0.68 m | 6 |
| <img src="../../objects/items/parasol/thumb.webp" width="48" alt=""> | `parasol` | Parasol | jardin | 2.6 x 2.6 x 2.45 m | 3 |
| <img src="../../objects/items/garden-table/thumb.webp" width="48" alt=""> | `garden-table` | Table de jardin | jardin | 1.5 x 0.9 x 0.74 m | 5 |
| <img src="../../objects/items/double-bed/thumb.webp" width="48" alt=""> | `double-bed` | Lit double | lit | 1.66 x 2.1 x 0.9 m | 6 |
| <img src="../../objects/items/single-bed/thumb.webp" width="48" alt=""> | `single-bed` | Lit simple | lit | 0.96 x 2.1 x 0.9 m | 5 |
| <img src="../../objects/items/wardrobe/thumb.webp" width="48" alt=""> | `wardrobe` | Armoire | rangement | 1.2 x 0.6 x 2.1 m | 5 |
| <img src="../../objects/items/bookcase/thumb.webp" width="48" alt=""> | `bookcase` | Bibliothèque | rangement | 0.8 x 0.32 x 2 m | 18 |
| <img src="../../objects/items/sideboard/thumb.webp" width="48" alt=""> | `sideboard` | Buffet | rangement | 1.6 x 0.48 x 0.8 m | 13 |
| <img src="../../objects/items/kitchen-tall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-tall-cabinet` | Colonne de cuisine | rangement | 0.6 x 0.61 x 2.15 m | 6 |
| <img src="../../objects/items/chest-of-drawers/thumb.webp" width="48" alt=""> | `chest-of-drawers` | Commode | rangement | 0.9 x 0.48 x 0.85 m | 11 |
| <img src="../../objects/items/kitchen-base-cabinet/thumb.webp" width="48" alt=""> | `kitchen-base-cabinet` | Meuble bas de cuisine | rangement | 0.6 x 0.62 x 0.9 m | 9 |
| <img src="../../objects/items/kitchen-wall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-wall-cabinet` | Meuble haut de cuisine | rangement | 0.6 x 0.38 x 2.15 m | 5 |
| <img src="../../objects/items/tv-stand/thumb.webp" width="48" alt=""> | `tv-stand` | Meuble TV | rangement | 1.6 x 0.41 x 0.46 m | 4 |
| <img src="../../objects/items/kitchen-sink-unit/thumb.webp" width="48" alt=""> | `kitchen-sink-unit` | Meuble évier | rangement | 1.2 x 0.62 x 1.16 m | 11 |
| <img src="../../objects/items/bedside-table/thumb.webp" width="48" alt=""> | `bedside-table` | Table de chevet | rangement | 0.45 x 0.43 x 0.54 m | 9 |
| <img src="../../objects/items/wall-shelf/thumb.webp" width="48" alt=""> | `wall-shelf` | Étagère murale | rangement | 1 x 0.25 x 1.8 m | 6 |
| <img src="../../objects/items/kitchen-island/thumb.webp" width="48" alt=""> | `kitchen-island` | Îlot de cuisine | rangement | 2 x 1 x 0.94 m | 9 |
| <img src="../../objects/items/bathtub/thumb.webp" width="48" alt=""> | `bathtub` | Baignoire | sanitaire | 0.75 x 1.7 x 0.75 m | 4 |
| <img src="../../objects/items/shower/thumb.webp" width="48" alt=""> | `shower` | Douche | sanitaire | 0.9 x 0.9 x 2.2 m | 6 |
| <img src="../../objects/items/washbasin/thumb.webp" width="48" alt=""> | `washbasin` | Lavabo | sanitaire | 0.56 x 0.44 x 1.04 m | 5 |
| <img src="../../objects/items/vanity-unit/thumb.webp" width="48" alt=""> | `vanity-unit` | Meuble vasque | sanitaire | 0.8 x 0.5 x 2.1 m | 10 |
| <img src="../../objects/items/toilet/thumb.webp" width="48" alt=""> | `toilet` | WC | sanitaire | 0.36 x 0.58 x 0.82 m | 4 |
| <img src="../../objects/items/side-table/thumb.webp" width="48" alt=""> | `side-table` | Bout de canapé | table | 0.45 x 0.45 x 0.55 m | 3 |
| <img src="../../objects/items/desk/thumb.webp" width="48" alt=""> | `desk` | Bureau | table | 1.4 x 0.74 x 0.75 m | 10 |
| <img src="../../objects/items/coffee-table/thumb.webp" width="48" alt=""> | `coffee-table` | Table basse | table | 1.1 x 0.6 x 0.42 m | 6 |
| <img src="../../objects/items/dining-table/thumb.webp" width="48" alt=""> | `dining-table` | Table de salle à manger | table | 1.6 x 0.9 x 0.76 m | 5 |
| <img src="../../objects/items/round-table/thumb.webp" width="48" alt=""> | `round-table` | Table ronde | table | 1.1 x 1.1 x 0.77 m | 3 |
| <img src="../../objects/items/wine-cooler/thumb.webp" width="48" alt=""> | `wine-cooler` | Cave à vin | électroménager | 0.6 x 0.6 x 0.85 m | 8 |
| <img src="../../objects/items/keyboard/thumb.webp" width="48" alt=""> | `keyboard` | Clavier | électroménager | 0.44 x 0.14 x 0.03 m | 2 |
| <img src="../../objects/items/upright-freezer/thumb.webp" width="48" alt=""> | `upright-freezer` | Congélateur armoire | électroménager | 0.6 x 0.67 x 1.85 m | 9 |
| <img src="../../objects/items/chest-freezer-large/thumb.webp" width="48" alt=""> | `chest-freezer-large` | Congélateur coffre (grand) | électroménager | 1.4 x 0.71 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-medium/thumb.webp" width="48" alt=""> | `chest-freezer-medium` | Congélateur coffre (moyen) | électroménager | 0.95 x 0.61 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-small/thumb.webp" width="48" alt=""> | `chest-freezer-small` | Congélateur coffre (petit) | électroménager | 0.55 x 0.58 x 0.85 m | 5 |
| <img src="../../objects/items/cooker/thumb.webp" width="48" alt=""> | `cooker` | Cuisinière | électroménager | 0.6 x 0.64 x 0.95 m | 15 |
| <img src="../../objects/items/oven/thumb.webp" width="48" alt=""> | `oven` | Four encastrable | électroménager | 0.6 x 0.6 x 0.6 m | 4 |
| <img src="../../objects/items/extractor-hood/thumb.webp" width="48" alt=""> | `extractor-hood` | Hotte | électroménager | 0.6 x 0.5 x 2.43 m | 3 |
| <img src="../../objects/items/washing-machine/thumb.webp" width="48" alt=""> | `washing-machine` | Lave-linge | électroménager | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/dishwasher/thumb.webp" width="48" alt=""> | `dishwasher` | Lave-vaisselle | électroménager | 0.6 x 0.64 x 0.85 m | 3 |
| <img src="../../objects/items/microwave/thumb.webp" width="48" alt=""> | `microwave` | Micro-ondes | électroménager | 0.48 x 0.37 x 0.28 m | 3 |
| <img src="../../objects/items/nintendo-switch/thumb.webp" width="48" alt=""> | `nintendo-switch` | Nintendo Switch | électroménager | 0.21 x 0.06 x 0.16 m | 6 |
| <img src="../../objects/items/nintendo-switch-2/thumb.webp" width="48" alt=""> | `nintendo-switch-2` | Nintendo Switch 2 | électroménager | 0.25 x 0.07 x 0.17 m | 8 |
| <img src="../../objects/items/nintendo-wii/thumb.webp" width="48" alt=""> | `nintendo-wii` | Nintendo Wii | électroménager | 0.09 x 0.21 x 0.18 m | 3 |
| <img src="../../objects/items/nintendo-wii-u/thumb.webp" width="48" alt=""> | `nintendo-wii-u` | Nintendo Wii U | électroménager | 0.27 x 0.17 x 0.05 m | 3 |
| <img src="../../objects/items/computer/thumb.webp" width="48" alt=""> | `computer` | Ordinateur | électroménager | 0.91 x 0.44 x 0.49 m | 9 |
| <img src="../../objects/items/laptop/thumb.webp" width="48" alt=""> | `laptop` | Ordinateur portable | électroménager | 0.34 x 0.29 x 0.23 m | 4 |
| <img src="../../objects/items/cooktop/thumb.webp" width="48" alt=""> | `cooktop` | Plaque de cuisson | électroménager | 0.6 x 0.52 x 0.01 m | 5 |
| <img src="../../objects/items/playstation-4/thumb.webp" width="48" alt=""> | `playstation-4` | PlayStation 4 | électroménager | 0.28 x 0.3 x 0.06 m | 3 |
| <img src="../../objects/items/playstation-5/thumb.webp" width="48" alt=""> | `playstation-5` | PlayStation 5 | électroménager | 0.16 x 0.26 x 0.41 m | 5 |
| <img src="../../objects/items/fridge/thumb.webp" width="48" alt=""> | `fridge` | Réfrigérateur | électroménager | 0.6 x 0.67 x 1.85 m | 10 |
| <img src="../../objects/items/american-fridge/thumb.webp" width="48" alt=""> | `american-fridge` | Réfrigérateur américain | électroménager | 0.91 x 0.75 x 1.78 m | 10 |
| <img src="../../objects/items/mouse/thumb.webp" width="48" alt=""> | `mouse` | Souris | électroménager | 0.06 x 0.1 x 0.04 m | 2 |
| <img src="../../objects/items/tumble-dryer/thumb.webp" width="48" alt=""> | `tumble-dryer` | Sèche-linge | électroménager | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/pc-tower/thumb.webp" width="48" alt=""> | `pc-tower` | Tour de PC | électroménager | 0.2 x 0.44 x 0.45 m | 3 |
| <img src="../../objects/items/wall-tv/thumb.webp" width="48" alt=""> | `wall-tv` | TV murale | électroménager | 1.44 x 0.09 x 1.72 m | 3 |
| <img src="../../objects/items/television/thumb.webp" width="48" alt=""> | `television` | Télévision | électroménager | 1.24 x 0.22 x 0.82 m | 4 |
| <img src="../../objects/items/xbox-series-s/thumb.webp" width="48" alt=""> | `xbox-series-s` | Xbox Series S | électroménager | 0.07 x 0.15 x 0.28 m | 3 |
| <img src="../../objects/items/xbox-series-x/thumb.webp" width="48" alt=""> | `xbox-series-x` | Xbox Series X | électroménager | 0.15 x 0.15 x 0.31 m | 4 |
| <img src="../../objects/items/monitor/thumb.webp" width="48" alt=""> | `monitor` | Écran d'ordinateur | électroménager | 0.62 x 0.18 x 0.49 m | 4 |

</details>

<details>
<summary><b>Poissons</b> (3)</summary>

|  | Id | Poisson | Nom scientifique | Longueur | Variétés |
|---|---|---|---|---|---|
| <img src="../../pond_fish/items/comet/thumb.webp" width="48" alt=""> | `comet` | Poisson rouge comète | <i>Carassius auratus 'Comet'</i> | 0.18 m (0.07-0.3) | orange, sarasa, yellow, white, shubunkin |
| <img src="../../pond_fish/items/goldfish/thumb.webp" width="48" alt=""> | `goldfish` | Poisson rouge commun | <i>Carassius auratus</i> | 0.25 m (0.08-0.4) | orange, sarasa, yellow, white, red-cap, black |
| <img src="../../pond_fish/items/koi/thumb.webp" width="48" alt=""> | `koi` | Carpe koï | <i>Cyprinus rubrofuscus</i> | 0.5 m (0.15-0.9) | kohaku, sanke, showa, tancho, benigoi, yamabuki-ogon, platinum-ogon, kigoi, chagoi, asagi, karasugoi |

</details>

<details>
<summary><b>Allées</b> (19)</summary>

|  | Allée | Type | Constitution | Largeur |
|---|---|---|---|---|
| <img src="../../paths/items/stone-slabs/thumb.webp" width="48" alt=""> | Dalles espacées<br>`stone-slabs` | module | dalle, pierre | 0.6 m (0.4-2.5) |
| <img src="../../paths/items/stepping-stones/thumb.webp" width="48" alt=""> | Pas japonais<br>`stepping-stones` | module | rond, demi-lune | 0.5 m (0.3-1.2) |
| <img src="../../paths/items/log-rounds/thumb.webp" width="48" alt=""> | Rondins de bois<br>`log-rounds` | module | rond | 0.7 m (0.3-2) |
| <img src="../../paths/items/sleepers/thumb.webp" width="48" alt=""> | Traverses paysagères<br>`sleepers` | module | dalle | 1.2 m (0.5-3) |
| <img src="../../paths/items/slate/thumb.webp" width="48" alt=""> | Ardoise concassée<br>`slate` | surface | d'un seul tenant | 1.2 m (0.4-6) |
| <img src="../../paths/items/concrete/thumb.webp" width="48" alt=""> | Béton<br>`concrete` | surface | éléments posés | 3 m (0.6-12) |
| <img src="../../paths/items/tracks/thumb.webp" width="48" alt=""> | Chemin enherbé<br>`tracks` | surface | bandes de roulement | 3 m (1.2-10) |
| <img src="../../paths/items/bark/thumb.webp" width="48" alt=""> | Copeaux d'écorce<br>`bark` | surface | d'un seul tenant | 1.2 m (0.4-5) |
| <img src="../../paths/items/slabs/thumb.webp" width="48" alt=""> | Dallage grand format<br>`slabs` | surface | éléments posés | 1.4 m (0.6-8) |
| <img src="../../paths/items/asphalt/thumb.webp" width="48" alt=""> | Enrobé<br>`asphalt` | surface | d'un seul tenant | 3 m (0.8-12) |
| <img src="../../paths/items/pebbles/thumb.webp" width="48" alt=""> | Galets roulés<br>`pebbles` | surface | d'un seul tenant | 1.2 m (0.4-6) |
| <img src="../../paths/items/gravel/thumb.webp" width="48" alt=""> | Gravier<br>`gravel` | surface | d'un seul tenant | 3 m (0.5-12) |
| <img src="../../paths/items/cobbles/thumb.webp" width="48" alt=""> | Pavé ancien<br>`cobbles` | surface | éléments posés | 2.5 m (0.6-10) |
| <img src="../../paths/items/brick/thumb.webp" width="48" alt=""> | Pavé de brique<br>`brick` | surface | éléments posés | 1.6 m (0.5-8) |
| <img src="../../paths/items/pavers/thumb.webp" width="48" alt=""> | Pavés<br>`pavers` | surface | éléments posés | 3 m (0.6-12) |
| <img src="../../paths/items/exotic-decking/thumb.webp" width="48" alt=""> | Platelage bois exotique<br>`exotic-decking` | surface | éléments posés | 1.4 m (0.6-6) |
| <img src="../../paths/items/decking/thumb.webp" width="48" alt=""> | Platelage bois<br>`decking` | surface | éléments posés | 1.4 m (0.6-6) |
| <img src="../../paths/items/hoggin/thumb.webp" width="48" alt=""> | Stabilisé sablé<br>`hoggin` | surface | d'un seul tenant | 2 m (0.6-10) |
| <img src="../../paths/items/dirt/thumb.webp" width="48" alt=""> | Terre battue<br>`dirt` | surface | d'un seul tenant | 3 m (0.6-12) |

</details>

<details>
<summary><b>Terrasses</b> (12)</summary>

|  | Terrasse | Constitution | Épaisseur |
|---|---|---|---|
| <img src="../../terraces/items/beige-tiles/thumb.webp" width="48" alt=""> | Carrelage beige<br>`beige-tiles` | éléments de 0.45 x 0.45 m | 0.03 m |
| <img src="../../terraces/items/block-paving/thumb.webp" width="48" alt=""> | Pavés autobloquants<br>`block-paving` | éléments de 0.2 x 0.1 m | 0.06 m |
| <img src="../../terraces/items/composite-decking/thumb.webp" width="48" alt=""> | Lames composites<br>`composite-decking` | éléments de 2.4 x 0.15 m | 0.1 m |
| <img src="../../terraces/items/concrete-slab/thumb.webp" width="48" alt=""> | Dalle béton<br>`concrete-slab` | éléments de 3 x 3 m | 0.05 m |
| <img src="../../terraces/items/crazy-paving/thumb.webp" width="48" alt=""> | Opus incertum<br>`crazy-paving` | éléments de 0.55 x 0.45 m, irréguliers | 0.05 m |
| <img src="../../terraces/items/exotic-decking/thumb.webp" width="48" alt=""> | Lames de bois exotique<br>`exotic-decking` | éléments de 2.4 x 0.12 m | 0.12 m |
| <img src="../../terraces/items/painted/thumb.webp" width="48" alt=""> | Couleur unie<br>`painted` | d'un seul tenant | 0.04 m |
| <img src="../../terraces/items/porcelain-tiles/thumb.webp" width="48" alt=""> | Carrelage grès cérame<br>`porcelain-tiles` | éléments de 0.6 x 0.6 m | 0.03 m |
| <img src="../../terraces/items/slate-tiles/thumb.webp" width="48" alt=""> | Dallage en ardoise<br>`slate-tiles` | éléments de 0.8 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/terracotta-tiles/thumb.webp" width="48" alt=""> | Carreaux de terre cuite<br>`terracotta-tiles` | éléments de 0.2 x 0.2 m | 0.03 m |
| <img src="../../terraces/items/travertine/thumb.webp" width="48" alt=""> | Dallage en travertin<br>`travertine` | éléments de 0.6 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/wood-decking/thumb.webp" width="48" alt=""> | Lames de bois<br>`wood-decking` | éléments de 2.4 x 0.15 m | 0.12 m |

</details>

<details>
<summary><b>Murs</b> (13)</summary>

|  | Mur | Constitution | Couvertine |
|---|---|---|---|
| <img src="../../walls/items/brick/thumb.webp" width="48" alt=""> | Brique<br>`brick` | éléments de 0.22 x 0.07 m | oui |
| <img src="../../walls/items/concrete-block/thumb.webp" width="48" alt=""> | Parpaings<br>`concrete-block` | éléments de 0.5 x 0.2 m |  |
| <img src="../../walls/items/corten/thumb.webp" width="48" alt=""> | Acier Corten<br>`corten` | d'un seul tenant |  |
| <img src="../../walls/items/cut-stone/thumb.webp" width="48" alt=""> | Pierre de taille<br>`cut-stone` | éléments de 0.6 x 0.3 m | oui |
| <img src="../../walls/items/dry-stone/thumb.webp" width="48" alt=""> | Pierre sèche<br>`dry-stone` | éléments de 0.34 x 0.14 m, irréguliers |  |
| <img src="../../walls/items/gabion/thumb.webp" width="48" alt=""> | Gabions<br>`gabion` | éléments de 0.16 x 0.12 m, irréguliers |  |
| <img src="../../walls/items/irregular-stone/thumb.webp" width="48" alt=""> | Pierres sèches irrégulières<br>`irregular-stone` | pierres irrégulières, environ 0.3 x 0.2 m |  |
| <img src="../../walls/items/irregular-stone-mortar/thumb.webp" width="48" alt=""> | Pierres irrégulières jointoyées<br>`irregular-stone-mortar` | pierres irrégulières, environ 0.3 x 0.2 m | oui |
| <img src="../../walls/items/render/thumb.webp" width="48" alt=""> | Enduit lissé<br>`render` | d'un seul tenant | oui |
| <img src="../../walls/items/roughcast/thumb.webp" width="48" alt=""> | Crépi<br>`roughcast` | d'un seul tenant | oui |
| <img src="../../walls/items/rubble-stone/thumb.webp" width="48" alt=""> | Moellons<br>`rubble-stone` | éléments de 0.3 x 0.2 m, irréguliers | oui |
| <img src="../../walls/items/shuttered-concrete/thumb.webp" width="48" alt=""> | Béton banché<br>`shuttered-concrete` | éléments de 2.4 x 0.6 m |  |
| <img src="../../walls/items/timber-sleepers/thumb.webp" width="48" alt=""> | Traverses en bois<br>`timber-sleepers` | éléments de 2.4 x 0.2 m |  |

</details>

<details>
<summary><b>Couvertines</b> (9)</summary>

|  | Couvertine | Constitution | Hauteur | Débord | Retombées |
|---|---|---|---|---|---|
| <img src="../../copings/items/aluminium/thumb.webp" width="48" alt=""> | Couvertine aluminium<br>`aluminium` | d'un seul tenant | 0.01 m | 0.03 m | 0.05 m |
| <img src="../../copings/items/brick/thumb.webp" width="48" alt=""> | Briques posées de chant<br>`brick` | éléments de 0.07 x 0.6 m | 0.07 m | 0.01 m |  |
| <img src="../../copings/items/concrete/thumb.webp" width="48" alt=""> | Chaperon béton<br>`concrete` | éléments de 1 x 1 m | 0.06 m | 0.04 m |  |
| <img src="../../copings/items/corten/thumb.webp" width="48" alt=""> | Couvertine acier Corten<br>`corten` | d'un seul tenant | 0.01 m | 0.02 m | 0.05 m |
| <img src="../../copings/items/flat-stone/thumb.webp" width="48" alt=""> | Dalles de pierre<br>`flat-stone` | éléments de 0.6 x 0.6 m | 0.05 m | 0.03 m |  |
| <img src="../../copings/items/slate/thumb.webp" width="48" alt=""> | Ardoise<br>`slate` | éléments de 0.4 x 0.6 m | 0.02 m | 0.03 m |  |
| <img src="../../copings/items/terracotta/thumb.webp" width="48" alt=""> | Tuiles de terre cuite<br>`terracotta` | éléments de 0.2 x 0.6 m | 0.04 m | 0.05 m |  |
| <img src="../../copings/items/timber/thumb.webp" width="48" alt=""> | Planche de bois<br>`timber` | éléments de 2.4 x 0.6 m | 0.04 m | 0.02 m |  |
| <img src="../../copings/items/zinc/thumb.webp" width="48" alt=""> | Couvertine zinc<br>`zinc` | d'un seul tenant | 0.01 m | 0.02 m | 0.04 m |

</details>

<details>
<summary><b>Clôtures</b> (21)</summary>

|  | Clôture | Famille | Hauteur | Épaisseur | Poteaux | Couvertine |
|---|---|---|---|---|---|---|
| <img src="../../fences/items/iron/thumb.webp" width="48" alt=""> | Fer forgé<br>`iron` | ajourée (barreaux) | 1.5 m (0.5-3) | 0 m | oui |  |
| <img src="../../fences/items/picket/thumb.webp" width="48" alt=""> | Palissade ajourée<br>`picket` | ajourée (barreaux) | 1 m (0.4-2) | 0 m | oui |  |
| <img src="../../fences/items/mesh/thumb.webp" width="48" alt=""> | Grillage<br>`mesh` | ajourée (grillage) | 1.5 m (0.5-3) | 0 m | oui |  |
| <img src="../../fences/items/panel/thumb.webp" width="48" alt=""> | Panneaux rigides<br>`panel` | ajourée (treillis) | 1.2 m (0.5-3) | 0 m | oui |  |
| <img src="../../fences/items/hedge_hornbeam/thumb.webp" width="48" alt=""> | Charmille<br>`hedge_hornbeam` | haie | 1.8 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_wild/thumb.webp" width="48" alt=""> | Haie champêtre<br>`hedge_wild` | haie | 1.6 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_bamboo/thumb.webp" width="48" alt=""> | Haie de bambous<br>`hedge_bamboo` | haie | 2.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_box/thumb.webp" width="48" alt=""> | Haie de buis<br>`hedge_box` | haie | 0.6 m (0.3-4) | 0.4 m |  |  |
| <img src="../../fences/items/hedge_leyland/thumb.webp" width="48" alt=""> | Haie de cyprès de Leyland<br>`hedge_leyland` | haie | 2.5 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_laurel/thumb.webp" width="48" alt=""> | Haie de laurier-palme<br>`hedge_laurel` | haie | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_photinia/thumb.webp" width="48" alt=""> | Haie de photinia<br>`hedge_photinia` | haie | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_thuja/thumb.webp" width="48" alt=""> | Haie de thuyas<br>`hedge_thuja` | haie | 2 m (0.3-4) | 0.8 m |  |  |
| <img src="../../fences/items/hedge_privet/thumb.webp" width="48" alt=""> | Haie de troène<br>`hedge_privet` | haie | 1.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge/thumb.webp" width="48" alt=""> | Haie<br>`hedge` | haie | 1.8 m (0.3-4) | 0.6 m |  |  |
| <img src="../../fences/items/wood/thumb.webp" width="48" alt=""> | Bois<br>`wood` | pleine | 1.8 m (0.5-3) | 0.04 m | oui |  |
| <img src="../../fences/items/reed/thumb.webp" width="48" alt=""> | Canisse<br>`reed` | pleine | 1.5 m (0.5-3) | 0.02 m | oui |  |
| <img src="../../fences/items/gabion/thumb.webp" width="48" alt=""> | Gabions<br>`gabion` | pleine | 1 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/composite/thumb.webp" width="48" alt=""> | Lames composites<br>`composite` | pleine | 1.8 m (0.5-3) | 0.04 m | oui |  |
| <img src="../../fences/items/wall_brick/thumb.webp" width="48" alt=""> | Mur en briques<br>`wall_brick` | pleine | 1.2 m (0.3-3) | 0.22 m |  | oui |
| <img src="../../fences/items/wall_stone/thumb.webp" width="48" alt=""> | Mur en pierre<br>`wall_stone` | pleine | 1.2 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/wall/thumb.webp" width="48" alt=""> | Mur<br>`wall` | pleine | 1.2 m (0.3-3) | 0.2 m |  | oui |

</details>

<details>
<summary><b>Arroseurs</b> (11)</summary>

| Arroseur | Marque | Jet | Portée | Arc |
|---|---|---|---|---|
| MP Rotator MP1000<br>`hunter-mp1000` | Hunter | rotative | 4 m (2.5-4.5) | 90-360° |
| MP Rotator MP2000<br>`hunter-mp2000` | Hunter | rotative | 5.5 m (4-6.4) | 90-360° |
| MP Rotator MP3000<br>`hunter-mp3000` | Hunter | rotative | 8.5 m (6.7-9.1) | 90-360° |
| PGJ-04<br>`hunter-pgj-04` | Hunter | turbine | 9 m (4.3-11.6) | 40-360° |
| PGP Ultra<br>`hunter-pgp-ultra` | Hunter | turbine | 11 m (4.9-14) | 50-360° |
| SRM-04<br>`hunter-srm-04` | Hunter | turbine | 8.5 m (4-10.7) | 40-360° |
| Pro-Spray PSU-04-10A<br>`hunter-psu-04-10a` | Hunter | tuyère | 3 m (2.3-3) | 1-360° |
| Pro-Spray PSU-04-12A<br>`hunter-psu-04-12a` | Hunter | tuyère | 3.7 m (2.8-3.7) | 1-360° |
| Pro-Spray PSU-04-15A<br>`hunter-psu-04-15a` | Hunter | tuyère | 4.6 m (3.4-4.6) | 1-360° |
| Pro-Spray PSU-04-17A<br>`hunter-psu-04-17a` | Hunter | tuyère | 5.2 m (3.9-5.2) | 1-360° |
| Pro-Spray PSU-04-8A<br>`hunter-psu-04-8a` | Hunter | tuyère | 2.4 m (1.8-2.4) | 1-360° |

</details>

<details>
<summary><b>Luminaires</b> (8)</summary>

| Luminaire | Marque | Type | Hauteur | Tête | Faisceau |
|---|---|---|---|---|---|
| Wall light<br>`wall` |  | applique | 0.14 m | 0.12 m | vers le haut |
| Bollard<br>`bollard` |  | borne | 0.7 m | 0.12 m | vers le bas |
| Recessed spot<br>`recessed` |  | encastré | 0.02 m | 0.12 m | vers le haut |
| Lamp post<br>`lamppost` |  | lampadaire | 3 m | 0.26 m | vers le bas |
| Spike spot<br>`stake` |  | piquet | 0.35 m | 0.09 m | vers le haut |
| Spot<br>`spot` |  | spot | 0.1 m | 0.1 m | vers le haut |
| Hue Calla<br>`hue-calla` | Philips Hue | borne | 0.77 m | 0.11 m | vers le bas |
| Hue Lily<br>`hue-lily` | Philips Hue | piquet | 0.4 m | 0.08 m | vers le haut |

</details>

<details>
<summary><b>Panneaux solaires</b> (8)</summary>

| Module | Marque | Dimensions | Puissance | Rendement |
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
<summary><b>Véhicules</b> (7)</summary>

| Silhouette | Dimensions | Empattement | Toit |
|---|---|---|---|
| Berline<br>`sedan` | 4.75 × 1.83 × 1.44 m | 2.85 m | rigide |
| Break<br>`estate` | 4.75 × 1.83 × 1.46 m | 2.85 m | rigide |
| Cabriolet<br>`convertible` | 4.7 × 1.85 × 1.38 m | 2.85 m | capote |
| Citadine<br>`city-car` | 3.85 × 1.73 × 1.5 m | 2.5 m | rigide |
| Compacte<br>`hatchback` | 4.32 × 1.8 × 1.45 m | 2.67 m | rigide |
| Coupé<br>`coupe` | 4.7 × 1.85 × 1.38 m | 2.85 m | rigide |
| SUV<br>`suv` | 4.72 × 1.89 × 1.68 m | 2.86 m | rigide |

</details>

<details>
<summary><b>Matières</b> (20)</summary>

|  | Matière | Famille | Fini |
|---|---|---|---|
| <img src="../../materials/items/light-oak/thumb.webp" width="48" alt=""> | Chêne clair<br>`light-oak` | bois | mat |
| <img src="../../materials/items/oak-boards/thumb.webp" width="48" alt=""> | Lames de chêne<br>`oak-boards` | bois | mat |
| <img src="../../materials/items/walnut/thumb.webp" width="48" alt=""> | Noyer<br>`walnut` | bois | mat |
| <img src="../../materials/items/pine/thumb.webp" width="48" alt=""> | Pin<br>`pine` | bois | mat |
| <img src="../../materials/items/rattan/thumb.webp" width="48" alt=""> | Rotin<br>`rattan` | bois | mat |
| <img src="../../materials/items/cognac-leather/thumb.webp" width="48" alt=""> | Cuir cognac<br>`cognac-leather` | cuir | satiné |
| <img src="../../materials/items/black-leather/thumb.webp" width="48" alt=""> | Cuir noir<br>`black-leather` | cuir | satiné |
| <img src="../../materials/items/white-ceramic/thumb.webp" width="48" alt=""> | Céramique blanche<br>`white-ceramic` | céramique | brillant |
| <img src="../../materials/items/brushed-steel/thumb.webp" width="48" alt=""> | Inox brossé<br>`brushed-steel` | métal | satiné, métallique |
| <img src="../../materials/items/brass/thumb.webp" width="48" alt=""> | Laiton<br>`brass` | métal | brillant, métallique |
| <img src="../../materials/items/black-metal/thumb.webp" width="48" alt=""> | Métal noir mat<br>`black-metal` | métal | mat, métallique |
| <img src="../../materials/items/white-lacquer/thumb.webp" width="48" alt=""> | Laqué blanc<br>`white-lacquer` | peinture | brillant |
| <img src="../../materials/items/black-lacquer/thumb.webp" width="48" alt=""> | Laqué noir<br>`black-lacquer` | peinture | brillant |
| <img src="../../materials/items/black-granite/thumb.webp" width="48" alt=""> | Granit noir<br>`black-granite` | pierre | brillant |
| <img src="../../materials/items/white-marble/thumb.webp" width="48" alt=""> | Marbre blanc<br>`white-marble` | pierre | brillant |
| <img src="../../materials/items/white-plastic/thumb.webp" width="48" alt=""> | Plastique blanc<br>`white-plastic` | plastique | satiné |
| <img src="../../materials/items/beige-linen/thumb.webp" width="48" alt=""> | Lin beige<br>`beige-linen` | tissu | mat |
| <img src="../../materials/items/grey-fabric/thumb.webp" width="48" alt=""> | Tissu gris<br>`grey-fabric` | tissu | mat |
| <img src="../../materials/items/blue-velvet/thumb.webp" width="48" alt=""> | Velours bleu<br>`blue-velvet` | tissu | mat |
| <img src="../../materials/items/green-velvet/thumb.webp" width="48" alt=""> | Velours vert<br>`green-velvet` | tissu | mat |

</details>

<!-- catalog:end -->

## Développement

```
pip install -r requirements.txt
pre-commit install                       # same checks as the CI, before each commit
python scripts/validate.py               # schemas and rules
python scripts/render_previews.py        # pictures of the entries that have none
pytest --cov=scripts --cov=client --cov-fail-under=100
```

## Licence

Données et images du catalogue : CC BY 4.0. Scripts et schémas : MIT. Voir
[LICENSE.md](../../LICENSE.md).
