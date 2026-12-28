# house-catalog
> <a href="https://elwinmage.github.io/elwintech/es/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Forma parte de [**ElwinTech**](https://elwinmage.github.io/elwintech/es/) — toda la casa en Home Assistant, con su vista 3D animada: edificio, agua, acuario, mantenimiento e infraestructura.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/house-catalog.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/house-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/house-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/blob/main/LICENSE.md)

**Idiomas disponibles:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](README.es.md)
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

Catálogo de datos de la [vista de la casa](https://github.com/Elwinmage/ha-house-view-component)
para Home Assistant: los árboles y los objetos que dibuja alrededor y dentro de la casa,
los peces de sus estanques, de qué están hechos y con qué se rematan sus caminos, sus
terrazas y sus muretes, sus tipos de vallas, los aspersores de sus circuitos de riego y las siluetas
de los coches aparcados delante.
Añadir una especie de árbol, un mueble, un pez, un tipo de camino, un revestimiento de
terraza, un paramento de muro, una albardilla, una valla, un modelo de aspersor o una silueta de coche es una
pull request aquí, no una nueva versión de la integración ni de la tarjeta.

| Sección | Contenido | Descargada por | Mostrada por |
|---|---|---|---|
| `trees` | árboles, arbustos y plantas acuáticas (nenúfar, loto): una forma sencilla y hasta cuatro representaciones, una por estación | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `objects` | muebles, electrodomésticos (frigoríficos y congeladores cuya puerta se abre) y objetos de exterior, y las cámaras con su ángulo de visión, hechos de unos pocos sólidos sencillos | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `pond_fish` | peces de estanque: un cuerpo, sus aletas y sus variedades de color | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `paths` | de qué está hecho un acceso para vehículos o un camino de jardín: una superficie, o módulos colocados uno tras otro | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `terraces` | con qué se cubre una terraza, un patio o una tarima: tablas, baldosas, piedra, hormigón | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `walls` | el paramento de un murete o de un muro de contención: enlucido, piedra, ladrillo, y su albardilla | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `copings` | lo que remata un murete, sea cual sea su paramento: losas de piedra, ladrillos a sardinel, tejas, una chapa plegada | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `fences` | tipos de vallas: altura, grosor, postes, caladas o macizas, setos | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `sprinklers` | modelos de aspersores de césped: qué lanzan, hasta dónde llegan, el arco que cubren | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `vehicles` | siluetas de coches: unas pocas longitudes y el reparto de la carrocería entre capó, lunas, techo y maletero | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `materials` | con qué se pueden cubrir las partes de un mueble colocado: maderas, tejidos, cueros, piedras, metales, pintados a partir de unos pocos números | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |

El catálogo sigue las convenciones de
[reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog): una carpeta por
entrada, esquemas JSON, una release por sección y el mismo formato de release, de modo
que el [editor de catálogos](https://github.com/Elwinmage/catalog-editor) y el cliente
de catálogos tratan sus secciones como cualquier otra, una vez declaradas. Véase
[doc/consumers.md](../../doc/consumers.md).

Las entradas son **solo datos**: ni modelo 3D ni textura. Un árbol son unos pocos
números y colores; un objeto, una lista de cajas, cilindros, esferas y conos; la tarjeta
los dibuja ella misma, con su propio estilo, y una sección entera pesa unos pocos
kilobytes. Véase [doc/format.md](../../doc/format.md).

## Estructura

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

El nombre de una carpeta es el identificador de la entrada. Los identificadores son
**estables**: las vistas de casa hacen referencia a ellos, así que una entrada nunca se
renombra, solo se elimina.

## Árboles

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

- `shape`: `round` (una copa de matas de hojas: roble, abedul, frutales, un arbusto),
  `conical` (conos apilados, que se estrechan hasta abajo: pícea, abeto), `columnar`
  (una columna de follaje hasta el suelo, redondeada en la punta: tejo, ciprés, tuya),
  `weeping` (una cúpula baja de la que cuelgan cortinas de ramas: sauce llorón) o `palm`
  (un tronco desnudo y un penacho de palmas: palmera datilera, cocotero).
- Las medidas están en metros, para un árbol de la altura (`height`) por defecto; la
  tarjeta escala todo el árbol a la altura elegida al colocarlo, entre `min` y `max`.
- `seasons`: hasta cuatro representaciones. `summer` es obligatoria; una estación que
  falta se dibuja como el verano (suficiente para la mayoría de los perennes). Cada una
  da el color del follaje (`foliage`), su densidad (`density`: 1 llena la copa, 0 deja
  las ramas desnudas) y, opcionalmente, flores (`flowers`), frutos (`fruits`) y hojas o
  pétalos caídos (`fallen`), cada uno con un color y una cantidad. La tarjeta funde una
  estación con la siguiente.
- `varieties`: los colores en que existe un árbol, elegidos al plantarlo: cada una tiene
  un `id`, un `name` y el color de sus flores (`flowers`) y/o de sus frutos (`fruits`)
  (una manzana roja, amarilla o verde). Sin elección, se aplican los colores de
  `seasons`.
- `evergreen`: conserva el follaje en invierno. Un árbol caducifolio debería dar sus
  cuatro estaciones.
- `keywords`: palabras que nombran el árbol en un plano de Sweet Home 3D, para que una
  planta del plano se dibuje con él.

## Objetos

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

- Un objeto descansa en el suelo, **centrado en su huella**, con el frente hacia +z; x
  es la anchura, y la altura, z la profundidad, en metros.
- `parts`: `box`, `cylinder`, `sphere` o `cone`, cada una con sus tres medidas, la
  posición de su centro (`x`, `z`), la elevación (`elevation`) de su base y rotaciones
  opcionales (`yaw`, `pitch`, `roll`, en grados).
- `tint`: la pieza toma el color elegido para el objeto al colocarlo (el color de un
  mueble del plano, por ejemplo).
- El tamaño de un objeto es el de sus piezas; no se escribe dos veces.

## Peces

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

- La tarjeta dibuja el pez ella misma, visto sobre todo desde arriba: las medidas de
  `body` son fracciones de la longitud `length` (en metros, del hocico a la cola).
- `varieties`: el color del cuerpo (`base`), opcionalmente de los flancos (`belly`) y de
  las aletas, escamas metálicas (`metallic`) y manchas (`patches`: color, parte del
  dorso cubierta, tamaño, lugar). Cada pez de un estanque recibe una librea propia a
  partir de su variedad; un estanque también puede dar sus propios colores.
- `swim`: velocidad de crucero, profundidad que mantiene en agua templada, nado en
  banco.

## Caminos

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

- Un camino se tiende a lo largo de un eje y mide `width` metros de ancho; `draft` es el
  color con el que se traza en la capa superpuesta del editor.
- `kind: surface` es una banda continua. Su textura se pinta solo a partir de números --
  color de base, `grain`, `speckles` (granos de color; `stretch` convierte un guijarro
  en una astilla de corteza o una lasca de pizarra), `joints` (las piezas de una
  superficie colocada: adoquines, losas, tablas) y `wheels` (dos rodadas marcadas en un
  camino de hierba) --, de modo que una superficie añadida aquí no necesita ni una línea
  de código en la tarjeta.
- `kind: module` coloca elementos uno tras otro, dejando ver el suelo entre ellos:
  `shapes` (`round`, `half-moon`, `slab`, `oval`, `stone`), `size` a lo largo y luego a
  lo ancho, `thickness`, `gap` y los colores `colors` de los que se toman. `vary` indica
  cuánto difieren entre sí, para que no haya dos del todo iguales.
- Las pasaderas, las traviesas de jardín y las rodajas de tronco son la misma familia
  `module` con otros números: una traviesa es una `slab` larga; una rodaja de tronco, un
  `round` grueso.

## Terrazas, muros, albardillas y vallas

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

Estas secciones comparten una misma `surface`: la textura pintada de la `surface` de un
camino, sin las rodadas, y con `vary` en sus `joints` para piezas de longitud desigual
(las piedras de un muro de mampostería concertada). Con `"pattern": "irregular"` las
juntas ya no tienen hiladas: piedras de formas y tamaños desiguales encajadas unas en
otras, algunas en otros tonos (`tints`), cada una abombada según su `relief` (un muro de
piedras tal como vienen, un pavimento irregular). `draft` es el color de la entrada en
la capa superpuesta del editor.

- Una **terraza** (`terraces`) se tiende plana sobre el contorno que dibuja el usuario,
  con el suelo nivelado debajo: `thickness` es cuánto sobresale de ese suelo, y las
  hiladas de la `surface` corren a través de la dirección de colocación que le da el
  usuario, de modo que las tablas de una tarima siguen esa dirección.
- Un **muro** (`walls`) es el paramento de un murete o de un muro de contención. La
  `surface` se ve en sus caras verticales, y cada fila es una hilada: `cell` da primero
  la altura de una piedra y luego su longitud. `coping` lo remata (`color`, `height`,
  `overhang`).
- Una **albardilla** (`copings`) es aquello con lo que el usuario remata un muro en
  lugar del remate de su paramento, o sobre un paramento que no lo tiene: `surface`,
  `height` por encima de la coronación del muro, `overhang` a cada lado y `drop`, cuánto
  bajan sus bordes sobre las caras (una chapa plegada). Una fila de su `surface` corre a
  lo largo del muro: `cell` da primero el fondo de una fila a través del muro -- mayor
  que la anchura de la albardilla para una sola pieza a lo ancho, un ladrillo a sardinel
  o una losa -- y luego la longitud de una pieza a lo largo del muro. No tiene `draft`:
  no se traza en la capa superpuesta.
- Una **valla** (`fences`) es un tipo de valla, uno por lado de una propiedad: `height`
  (la habitual y los límites ofrecidos), `thickness` (0 para una lámina), `surface` y
  `posts` (`color`, `spacing`, `size`). `open` la hace calada -- `pattern` `mesh` (malla
  de alambre en rombos), `grid` (panel soldado) o `bars` (barrotes entre dos
  travesaños), `pitch` entre dos alambres y `fill`, la parte de la lámina que cubren --
  y `foliage` la convierte en un seto, de coronación irregular. Los colores `draft` de
  las vallas son todos distintos: distinguen los lados de una valla mientras se edita.

## Imágenes

`scripts/render_previews.py` dibuja `image.webp` y `thumb.webp` a partir del descriptor,
con la misma lectura del formato que la tarjeta: la imagen de un árbol muestra sus
cuatro estaciones (primavera, verano / otoño, invierno), la de un pez todas sus
variedades, vistas desde arriba, y la de un camino un tramo visto en vertical, a su
escala real. Una terraza es un cuadrado visto desde arriba, un muro un tramo visto de
frente con su albardilla, y una valla un tramo a su altura habitual, con sus postes.
Una foto o un dibujo propio puede sustituirlas.

## Contenido del catálogo

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Árboles</b> (114)</summary>

|  | Árbol | Nombre botánico | Forma | Follaje | Altura | Estaciones |
|---|---|---|---|---|---|---|
| <img src="../../trees/items/actinidia-arguta/thumb.webp" width="48" alt=""> | Hardy kiwi<br>`actinidia-arguta` | <i>Actinidia arguta 'Issai'</i> | redondeado | caduco | 5 m (2.25-8) | 4 estaciones |
| <img src="../../trees/items/agapanthus-columba/thumb.webp" width="48" alt=""> | Blue agapanthus<br>`agapanthus-columba` | <i>Agapanthus 'Columba'</i> | columnar | caduco | 0.7 m (0.32-1.12) | 4 estaciones |
| <img src="../../trees/items/agapanthus-glacier-stream/thumb.webp" width="48" alt=""> | White agapanthus<br>`agapanthus-glacier-stream` | <i>Agapanthus 'Glacier Stream'</i> | columnar | caduco | 0.9 m (0.41-1.44) | 4 estaciones |
| <img src="../../trees/items/allium-neapolitanum/thumb.webp" width="48" alt=""> | Naples garlic<br>`allium-neapolitanum` | <i>Allium neapolitanum</i> | redondeado | caduco | 0.4 m (0.18-0.64) | 4 estaciones |
| <img src="../../trees/items/allium-schoenoprasum-corsican-white/thumb.webp" width="48" alt=""> | Chives 'Corsican White'<br>`allium-schoenoprasum-corsican-white` | <i>Allium schoenoprasum 'Corsican White'</i> | redondeado | caduco | 0.3 m (0.14-0.48) | 4 estaciones |
| <img src="../../trees/items/althaea-officinalis/thumb.webp" width="48" alt=""> | Marshmallow<br>`althaea-officinalis` | <i>Althaea officinalis</i> | redondeado | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/amelanchier-ovalis/thumb.webp" width="48" alt=""> | Snowy mespilus<br>`amelanchier-ovalis` | <i>Amelanchier ovalis</i> | redondeado | caduco | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/apple-tree/thumb.webp" width="48" alt=""> | Manzano<br>`apple-tree` | <i>Malus domestica</i> | redondeado | caduco | 5 m (2.5-9) | 4 estaciones |
| <img src="../../trees/items/apricot-tree/thumb.webp" width="48" alt=""> | Albaricoquero<br>`apricot-tree` | <i>Prunus armeniaca</i> | redondeado | caduco | 4.5 m (2-8) | 4 estaciones |
| <img src="../../trees/items/artemisia-abrotanum/thumb.webp" width="48" alt=""> | Southernwood<br>`artemisia-abrotanum` | <i>Artemisia abrotanum</i> | redondeado | perenne | 1 m (0.45-1.6) | 4 estaciones |
| <img src="../../trees/items/aubrieta-mesange-bleue/thumb.webp" width="48" alt=""> | Aubretia 'Mésange Bleue'<br>`aubrieta-mesange-bleue` | <i>Aubrieta 'Mésange Bleue'</i> | redondeado | perenne | 0.15 m (0.1-0.24) | 4 estaciones |
| <img src="../../trees/items/ballota-pseudodictamnus/thumb.webp" width="48" alt=""> | False dittany<br>`ballota-pseudodictamnus` | <i>Ballota pseudodictamnus</i> | redondeado | perenne | 0.6 m (0.27-0.96) | 4 estaciones |
| <img src="../../trees/items/brassica-oleracea-daubenton/thumb.webp" width="48" alt=""> | Perennial kale<br>`brassica-oleracea-daubenton` | <i>Brassica oleracea var. ramosa</i> | columnar | perenne | 0.9 m (0.41-1.44) | 4 estaciones |
| <img src="../../trees/items/buddleja-davidii-nanho-blue/thumb.webp" width="48" alt=""> | Butterfly bush 'Nanho Blue'<br>`buddleja-davidii-nanho-blue` | <i>Buddleja davidii 'Nanho Blue'</i> | redondeado | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/buddleja-lochinch/thumb.webp" width="48" alt=""> | Butterfly bush 'Lochinch'<br>`buddleja-lochinch` | <i>Buddleja x fallowiana 'Lochinch'</i> | redondeado | caduco | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/campanula-portenschlagiana/thumb.webp" width="48" alt=""> | Dalmatian bellflower<br>`campanula-portenschlagiana` | <i>Campanula portenschlagiana</i> | redondeado | caduco | 0.15 m (0.1-0.24) | 4 estaciones |
| <img src="../../trees/items/canary-palm/thumb.webp" width="48" alt=""> | Palmera canaria<br>`canary-palm` | <i>Phoenix canariensis</i> | palmera | perenne | 9 m (3-20) | 4 estaciones |
| <img src="../../trees/items/cephalaria-gigantea/thumb.webp" width="48" alt=""> | Giant scabious<br>`cephalaria-gigantea` | <i>Cephalaria gigantea</i> | columnar | caduco | 2 m (0.9-3.2) | 4 estaciones |
| <img src="../../trees/items/cerastium-tomentosum/thumb.webp" width="48" alt=""> | Snow-in-summer<br>`cerastium-tomentosum` | <i>Cerastium tomentosum</i> | redondeado | perenne | 0.15 m (0.1-0.24) | 4 estaciones |
| <img src="../../trees/items/cherry-tree/thumb.webp" width="48" alt=""> | Cerezo<br>`cherry-tree` | <i>Prunus avium</i> | redondeado | caduco | 7 m (3-15) | 4 estaciones |
| <img src="../../trees/items/chimonanthus-praecox/thumb.webp" width="48" alt=""> | Wintersweet<br>`chimonanthus-praecox` | <i>Chimonanthus praecox</i> | redondeado | caduco | 2.5 m (1.12-4) | 4 estaciones |
| <img src="../../trees/items/coconut-palm/thumb.webp" width="48" alt=""> | Cocotero<br>`coconut-palm` | <i>Cocos nucifera</i> | palmera | perenne | 13 m (4-28) | 4 estaciones |
| <img src="../../trees/items/corylus-maxima-purpurea/thumb.webp" width="48" alt=""> | Purple filbert<br>`corylus-maxima-purpurea` | <i>Corylus maxima 'Purpurea'</i> | columnar | caduco | 5 m (2.25-8) | 4 estaciones |
| <img src="../../trees/items/cotoneaster-lacteus/thumb.webp" width="48" alt=""> | Milkflower cotoneaster<br>`cotoneaster-lacteus` | <i>Cotoneaster lacteus</i> | redondeado | perenne | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/cynara-scolymus/thumb.webp" width="48" alt=""> | Globe artichoke<br>`cynara-scolymus` | <i>Cynara scolymus</i> | redondeado | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/date-palm/thumb.webp" width="48" alt=""> | Palmera datilera<br>`date-palm` | <i>Phoenix dactylifera</i> | palmera | perenne | 12 m (4-25) | 4 estaciones |
| <img src="../../trees/items/diospyros-kaki/thumb.webp" width="48" alt=""> | Persimmon<br>`diospyros-kaki` | <i>Diospyros kaki 'Nikita's Gift'</i> | redondeado | caduco | 5 m (2.25-8) | 4 estaciones |
| <img src="../../trees/items/dryopteris-filix-mas/thumb.webp" width="48" alt=""> | Male fern<br>`dryopteris-filix-mas` | <i>Dryopteris filix-mas</i> | columnar | caduco | 1 m (0.45-1.6) | 4 estaciones |
| <img src="../../trees/items/elaeagnus-ebbingei/thumb.webp" width="48" alt=""> | Ebbing's silverberry<br>`elaeagnus-ebbingei` | <i>Elaeagnus x ebbingei</i> | redondeado | perenne | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/elder/thumb.webp" width="48" alt=""> | Saúco negro<br>`elder` | <i>Sambucus nigra</i> | redondeado | caduco | 4 m (2-7) | 4 estaciones |
| <img src="../../trees/items/erigeron-karvinskianus/thumb.webp" width="48" alt=""> | Mexican fleabane<br>`erigeron-karvinskianus` | <i>Erigeron karvinskianus</i> | redondeado | caduco | 0.2 m (0.1-0.32) | 4 estaciones |
| <img src="../../trees/items/erysimum-bowles-mauve/thumb.webp" width="48" alt=""> | Perennial wallflower 'Bowles Mauve'<br>`erysimum-bowles-mauve` | <i>Erysimum 'Bowles Mauve'</i> | redondeado | perenne | 0.9 m (0.41-1.44) | 4 estaciones |
| <img src="../../trees/items/eucalyptus/thumb.webp" width="48" alt=""> | Eucalipto<br>`eucalyptus` | <i>Eucalyptus globulus</i> | redondeado | perenne | 14 m (6-30) | verano |
| <img src="../../trees/items/foeniculum-vulgare/thumb.webp" width="48" alt=""> | Fennel<br>`foeniculum-vulgare` | <i>Foeniculum vulgare</i> | columnar | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/fuchsia-regia-reitzii/thumb.webp" width="48" alt=""> | Hardy climbing fuchsia<br>`fuchsia-regia-reitzii` | <i>Fuchsia regia subsp. reitzii</i> | redondeado | caduco | 1.25 m (0.56-2) | 4 estaciones |
| <img src="../../trees/items/gaura-lindheimeri-blanche/thumb.webp" width="48" alt=""> | White gaura 'Blanche'<br>`gaura-lindheimeri-blanche` | <i>Gaura lindheimeri 'Blanche'</i> | columnar | caduco | 1.2 m (0.54-1.92) | 4 estaciones |
| <img src="../../trees/items/gaura-lindheimeri-brise-fraiche/thumb.webp" width="48" alt=""> | White gaura 'Brise Fraîche'<br>`gaura-lindheimeri-brise-fraiche` | <i>Gaura lindheimeri 'Brise Fraîche'</i> | columnar | caduco | 0.9 m (0.41-1.44) | 4 estaciones |
| <img src="../../trees/items/geranium-macrorrhizum-spessart/thumb.webp" width="48" alt=""> | Bigroot geranium 'Spessart'<br>`geranium-macrorrhizum-spessart` | <i>Geranium macrorrhizum 'Spessart'</i> | redondeado | perenne | 0.3 m (0.14-0.48) | 4 estaciones |
| <img src="../../trees/items/helichrysum-italicum/thumb.webp" width="48" alt=""> | Curry plant<br>`helichrysum-italicum` | <i>Helichrysum italicum 'Miel & Curry'</i> | redondeado | perenne | 0.5 m (0.23-0.8) | 4 estaciones |
| <img src="../../trees/items/helleborus-foetidus/thumb.webp" width="48" alt=""> | Stinking hellebore<br>`helleborus-foetidus` | <i>Helleborus foetidus</i> | columnar | perenne | 0.8 m (0.36-1.28) | 4 estaciones |
| <img src="../../trees/items/hemerocallis-citrina/thumb.webp" width="48" alt=""> | Citron daylily<br>`hemerocallis-citrina` | <i>Hemerocallis citrina</i> | redondeado | caduco | 0.9 m (0.41-1.44) | 4 estaciones |
| <img src="../../trees/items/hemerocallis-gentle-shepherd/thumb.webp" width="48" alt=""> | Daylily 'Gentle Shepherd'<br>`hemerocallis-gentle-shepherd` | <i>Hemerocallis 'Gentle Shepherd'</i> | columnar | caduco | 0.8 m (0.36-1.28) | 4 estaciones |
| <img src="../../trees/items/hemerocallis-white-temptation/thumb.webp" width="48" alt=""> | Daylily 'White Temptation'<br>`hemerocallis-white-temptation` | <i>Hemerocallis 'White Temptation'</i> | columnar | caduco | 0.8 m (0.36-1.28) | 4 estaciones |
| <img src="../../trees/items/hyssopus-officinalis/thumb.webp" width="48" alt=""> | Hyssop<br>`hyssopus-officinalis` | <i>Hyssopus officinalis</i> | redondeado | caduco | 0.6 m (0.27-0.96) | 4 estaciones |
| <img src="../../trees/items/japanese-cherry/thumb.webp" width="48" alt=""> | Cerezo japonés<br>`japanese-cherry` | <i>Prunus serrulata</i> | redondeado | caduco | 6 m (3-10) | 4 estaciones |
| <img src="../../trees/items/judas-tree/thumb.webp" width="48" alt=""> | Árbol del amor<br>`judas-tree` | <i>Cercis siliquastrum</i> | redondeado | caduco | 6 m (3-10) | 4 estaciones |
| <img src="../../trees/items/knautia-macedonica-mars-midget/thumb.webp" width="48" alt=""> | Macedonian scabious<br>`knautia-macedonica-mars-midget` | <i>Knautia macedonica 'Mars Midget'</i> | columnar | perenne | 0.7 m (0.32-1.12) | 4 estaciones |
| <img src="../../trees/items/levisticum-officinale/thumb.webp" width="48" alt=""> | Lovage<br>`levisticum-officinale` | <i>Levisticum officinale</i> | columnar | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/leycesteria-formosa/thumb.webp" width="48" alt=""> | Pheasant berry<br>`leycesteria-formosa` | <i>Leycesteria formosa</i> | redondeado | caduco | 2 m (0.9-3.2) | 4 estaciones |
| <img src="../../trees/items/ligustrum-obtusifolium-ilvomassi/thumb.webp" width="48" alt=""> | Border privet 'Ilvomassi'<br>`ligustrum-obtusifolium-ilvomassi` | <i>Ligustrum obtusifolium 'Ilvomassi'</i> | redondeado | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/ligustrum-vulgare/thumb.webp" width="48" alt=""> | Wild privet<br>`ligustrum-vulgare` | <i>Ligustrum vulgare</i> | redondeado | caduco | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/lonicera-fragrantissima/thumb.webp" width="48" alt=""> | Winter honeysuckle<br>`lonicera-fragrantissima` | <i>Lonicera fragrantissima</i> | redondeado | caduco | 2.5 m (1.12-4) | 4 estaciones |
| <img src="../../trees/items/lonicera-kamtschatica/thumb.webp" width="48" alt=""> | Honeyberry<br>`lonicera-kamtschatica` | <i>Lonicera kamtschatica</i> | redondeado | caduco | 1.3 m (0.59-2.08) | 4 estaciones |
| <img src="../../trees/items/lotus/thumb.webp" width="48" alt=""> | Loto<br>`lotus` | <i>Nelumbo nucifera</i> | emergente | caduco | 1.1 m (0.5-2) | 4 estaciones |
| <img src="../../trees/items/melissa-officinalis/thumb.webp" width="48" alt=""> | Lemon balm<br>`melissa-officinalis` | <i>Melissa officinalis</i> | redondeado | caduco | 0.8 m (0.36-1.28) | 4 estaciones |
| <img src="../../trees/items/miscanthus-sinensis-zebrinus/thumb.webp" width="48" alt=""> | Zebra grass<br>`miscanthus-sinensis-zebrinus` | <i>Miscanthus sinensis 'Zebrinus'</i> | columnar | caduco | 1.6 m (0.72-2.56) | 4 estaciones |
| <img src="../../trees/items/monarda-beauty-of-cobham/thumb.webp" width="48" alt=""> | Bergamot 'Beauty of Cobham'<br>`monarda-beauty-of-cobham` | <i>Monarda fistulosa 'Beauty of Cobham'</i> | columnar | caduco | 0.9 m (0.41-1.44) | 4 estaciones |
| <img src="../../trees/items/monarda-gardenview-scarlet/thumb.webp" width="48" alt=""> | Bergamot 'Gardenview Scarlet'<br>`monarda-gardenview-scarlet` | <i>Monarda fistulosa 'Gardenview Scarlet'</i> | redondeado | caduco | 0.8 m (0.36-1.28) | 4 estaciones |
| <img src="../../trees/items/musa-basjoo/thumb.webp" width="48" alt=""> | Japanese banana<br>`musa-basjoo` | <i>Musa basjoo 'Dajiao'</i> | palmera | perenne | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/myrtus-communis/thumb.webp" width="48" alt=""> | Common myrtle<br>`myrtus-communis` | <i>Myrtus communis</i> | redondeado | perenne | 2 m (0.9-3.2) | 4 estaciones |
| <img src="../../trees/items/myrtus-communis-variegata/thumb.webp" width="48" alt=""> | Variegated myrtle<br>`myrtus-communis-variegata` | <i>Myrtus communis 'Variegata'</i> | redondeado | perenne | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/nepeta-subsessilis/thumb.webp" width="48" alt=""> | Japanese catmint<br>`nepeta-subsessilis` | <i>Nepeta subsessilis</i> | columnar | caduco | 1.2 m (0.54-1.92) | 4 estaciones |
| <img src="../../trees/items/norway-spruce/thumb.webp" width="48" alt=""> | Pícea<br>`norway-spruce` | <i>Picea abies</i> | cónico | perenne | 14 m (4-35) | 4 estaciones |
| <img src="../../trees/items/oak/thumb.webp" width="48" alt=""> | Roble<br>`oak` | <i>Quercus robur</i> | redondeado | caduco | 9 m (4-25) | 4 estaciones |
| <img src="../../trees/items/oleander/thumb.webp" width="48" alt=""> | Adelfa<br>`oleander` | <i>Nerium oleander</i> | redondeado | perenne | 3 m (1-6) | 4 estaciones |
| <img src="../../trees/items/olive/thumb.webp" width="48" alt=""> | Olivo<br>`olive` | <i>Olea europaea</i> | redondeado | perenne | 5 m (2-12) | 4 estaciones |
| <img src="../../trees/items/origanum-vulgare/thumb.webp" width="48" alt=""> | Oregano<br>`origanum-vulgare` | <i>Origanum vulgare</i> | redondeado | caduco | 0.4 m (0.18-0.64) | 4 estaciones |
| <img src="../../trees/items/osmanthus-burkwoodii/thumb.webp" width="48" alt=""> | Burkwood osmanthus<br>`osmanthus-burkwoodii` | <i>Osmanthus x burkwoodii</i> | redondeado | perenne | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/panicum-virgatum-cloud-nine/thumb.webp" width="48" alt=""> | Switch grass 'Cloud Nine'<br>`panicum-virgatum-cloud-nine` | <i>Panicum virgatum 'Cloud Nine'</i> | columnar | caduco | 2 m (0.9-3.2) | 4 estaciones |
| <img src="../../trees/items/panicum-virgatum-dallas-blues/thumb.webp" width="48" alt=""> | Switch grass 'Dallas Blues'<br>`panicum-virgatum-dallas-blues` | <i>Panicum virgatum 'Dallas Blues'</i> | columnar | caduco | 1.7 m (0.77-2.72) | 4 estaciones |
| <img src="../../trees/items/pear-tree/thumb.webp" width="48" alt=""> | Peral<br>`pear-tree` | <i>Pyrus communis</i> | redondeado | caduco | 6 m (3-12) | 4 estaciones |
| <img src="../../trees/items/philadelphus-coronarius/thumb.webp" width="48" alt=""> | Sweet mock orange<br>`philadelphus-coronarius` | <i>Philadelphus coronarius</i> | redondeado | caduco | 2.5 m (1.12-4) | 4 estaciones |
| <img src="../../trees/items/philadelphus-pearls-of-perfume/thumb.webp" width="48" alt=""> | Mock orange 'Pearls of Perfume'<br>`philadelphus-pearls-of-perfume` | <i>Philadelphus 'Pearls of Perfume'</i> | columnar | caduco | 1.2 m (0.54-1.92) | 4 estaciones |
| <img src="../../trees/items/phlomis-russeliana/thumb.webp" width="48" alt=""> | Turkish sage<br>`phlomis-russeliana` | <i>Phlomis russeliana</i> | redondeado | caduco | 0.9 m (0.41-1.44) | 4 estaciones |
| <img src="../../trees/items/pine/thumb.webp" width="48" alt=""> | Pino silvestre<br>`pine` | <i>Pinus sylvestris</i> | redondeado | perenne | 10 m (3-25) | 4 estaciones |
| <img src="../../trees/items/pistacia-lentiscus/thumb.webp" width="48" alt=""> | Mastic tree<br>`pistacia-lentiscus` | <i>Pistacia lentiscus</i> | redondeado | perenne | 2 m (0.9-3.2) | 4 estaciones |
| <img src="../../trees/items/pittosporum-heterophyllum/thumb.webp" width="48" alt=""> | Chinese pittosporum<br>`pittosporum-heterophyllum` | <i>Pittosporum heterophyllum</i> | redondeado | perenne | 2.5 m (1.12-4) | 4 estaciones |
| <img src="../../trees/items/prunus-cerasifera-pissardii/thumb.webp" width="48" alt=""> | Purple-leaf plum<br>`prunus-cerasifera-pissardii` | <i>Prunus cerasifera 'Pissardii'</i> | redondeado | caduco | 7 m (3.15-11.2) | 4 estaciones |
| <img src="../../trees/items/prunus-domestica-mirabelle/thumb.webp" width="48" alt=""> | Mirabelle plum<br>`prunus-domestica-mirabelle` | <i>Prunus domestica 'Mirabelle de Nancy'</i> | redondeado | caduco | 6 m (2.7-9.6) | 4 estaciones |
| <img src="../../trees/items/prunus-laurocerasus-otto-luyken/thumb.webp" width="48" alt=""> | Cherry laurel 'Otto Luyken'<br>`prunus-laurocerasus-otto-luyken` | <i>Prunus laurocerasus 'Otto Luyken'</i> | redondeado | perenne | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/rheum-rhabarbarum-victoria/thumb.webp" width="48" alt=""> | Rhubarb 'Victoria'<br>`rheum-rhabarbarum-victoria` | <i>Rheum rhabarbarum 'Victoria'</i> | redondeado | caduco | 0.6 m (0.27-0.96) | 4 estaciones |
| <img src="../../trees/items/ribes-nigrum/thumb.webp" width="48" alt=""> | Blackcurrant<br>`ribes-nigrum` | <i>Ribes nigrum</i> | redondeado | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/ribes-rubrum/thumb.webp" width="48" alt=""> | Redcurrant<br>`ribes-rubrum` | <i>Ribes rubrum</i> | redondeado | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/ribes-uva-crispa/thumb.webp" width="48" alt=""> | Gooseberry<br>`ribes-uva-crispa` | <i>Ribes uva-crispa</i> | redondeado | caduco | 1 m (0.45-1.6) | 4 estaciones |
| <img src="../../trees/items/rosa-canina/thumb.webp" width="48" alt=""> | Dog rose<br>`rosa-canina` | <i>Rosa canina</i> | redondeado | caduco | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/rosa-damascena-trigintipetala/thumb.webp" width="48" alt=""> | Damask rose<br>`rosa-damascena-trigintipetala` | <i>Rosa x damascena 'Trigintipetala'</i> | redondeado | caduco | 1.8 m (0.81-2.88) | 4 estaciones |
| <img src="../../trees/items/rosa-rugosa-roseraie-de-lhay/thumb.webp" width="48" alt=""> | Rugosa rose 'Roseraie de l'Hay'<br>`rosa-rugosa-roseraie-de-lhay` | <i>Rosa rugosa 'Roseraie de l'Hay'</i> | redondeado | caduco | 2 m (0.9-3.2) | 4 estaciones |
| <img src="../../trees/items/rosmarinus-prostratus/thumb.webp" width="48" alt=""> | Creeping rosemary<br>`rosmarinus-prostratus` | <i>Rosmarinus officinalis 'Prostratus'</i> | redondeado | perenne | 0.6 m (0.27-0.96) | 4 estaciones |
| <img src="../../trees/items/rumex-acetosa/thumb.webp" width="48" alt=""> | Common sorrel<br>`rumex-acetosa` | <i>Rumex acetosa</i> | redondeado | caduco | 0.3 m (0.14-0.48) | 4 estaciones |
| <img src="../../trees/items/rumex-sanguineus/thumb.webp" width="48" alt=""> | Bloody dock<br>`rumex-sanguineus` | <i>Rumex sanguineus</i> | redondeado | caduco | 0.4 m (0.18-0.64) | 4 estaciones |
| <img src="../../trees/items/salvia-amethyst-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Amethyst Lips'<br>`salvia-amethyst-lips` | <i>Salvia microphylla 'Amethyst Lips'</i> | redondeado | caduco | 0.9 m (0.41-1.44) | 4 estaciones |
| <img src="../../trees/items/salvia-bordeaux/thumb.webp" width="48" alt=""> | Shrubby sage 'Bordeaux'<br>`salvia-bordeaux` | <i>Salvia microphylla 'Bordeaux'</i> | columnar | caduco | 1 m (0.45-1.6) | 4 estaciones |
| <img src="../../trees/items/salvia-hot-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Hot Lips'<br>`salvia-hot-lips` | <i>Salvia microphylla 'Hot Lips'</i> | redondeado | caduco | 0.9 m (0.41-1.44) | 4 estaciones |
| <img src="../../trees/items/salvia-la-siesta/thumb.webp" width="48" alt=""> | Shrubby sage 'La Siesta'<br>`salvia-la-siesta` | <i>Salvia microphylla 'La Siesta'</i> | redondeado | caduco | 0.7 m (0.32-1.12) | 4 estaciones |
| <img src="../../trees/items/salvia-officinalis-purpurascens/thumb.webp" width="48" alt=""> | Purple sage<br>`salvia-officinalis-purpurascens` | <i>Salvia officinalis 'Purpurascens'</i> | redondeado | perenne | 0.5 m (0.23-0.8) | 4 estaciones |
| <img src="../../trees/items/salvia-sclarea/thumb.webp" width="48" alt=""> | Clary sage<br>`salvia-sclarea` | <i>Salvia sclarea</i> | columnar | caduco | 1 m (0.45-1.6) | 4 estaciones |
| <img src="../../trees/items/salvia-spathacea/thumb.webp" width="48" alt=""> | Hummingbird sage<br>`salvia-spathacea` | <i>Salvia spathacea</i> | redondeado | caduco | 0.7 m (0.32-1.12) | 4 estaciones |
| <img src="../../trees/items/sambucus-nigra-black-lace/thumb.webp" width="48" alt=""> | Black elder 'Black Lace'<br>`sambucus-nigra-black-lace` | <i>Sambucus nigra 'Black Lace'</i> | redondeado | caduco | 2.5 m (1.12-4) | 4 estaciones |
| <img src="../../trees/items/silver-fir/thumb.webp" width="48" alt=""> | Abeto blanco<br>`silver-fir` | <i>Abies alba</i> | cónico | perenne | 16 m (4-40) | 4 estaciones |
| <img src="../../trees/items/stipa-gigantea/thumb.webp" width="48" alt=""> | Giant feather grass<br>`stipa-gigantea` | <i>Stipa gigantea</i> | columnar | perenne | 2 m (0.9-3.2) | 4 estaciones |
| <img src="../../trees/items/stone-pine/thumb.webp" width="48" alt=""> | Pino piñonero<br>`stone-pine` | <i>Pinus pinea</i> | redondeado | perenne | 12 m (4-25) | 4 estaciones |
| <img src="../../trees/items/syringa-microphylla-superba/thumb.webp" width="48" alt=""> | Littleleaf lilac<br>`syringa-microphylla-superba` | <i>Syringa microphylla 'Superba'</i> | redondeado | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/syringa-vulgaris/thumb.webp" width="48" alt=""> | Common lilac<br>`syringa-vulgaris` | <i>Syringa vulgaris</i> | redondeado | caduco | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/verbascum-olympicum/thumb.webp" width="48" alt=""> | Olympian mullein<br>`verbascum-olympicum` | <i>Verbascum olympicum</i> | columnar | perenne | 1.8 m (0.81-2.88) | 4 estaciones |
| <img src="../../trees/items/verbascum-phlomoides-spica/thumb.webp" width="48" alt=""> | Orange mullein 'Spica'<br>`verbascum-phlomoides-spica` | <i>Verbascum phlomoides 'Spica'</i> | columnar | caduco | 1.5 m (0.68-2.4) | 4 estaciones |
| <img src="../../trees/items/viburnum-rhytidophyllum/thumb.webp" width="48" alt=""> | Leatherleaf viburnum<br>`viburnum-rhytidophyllum` | <i>Viburnum rhytidophyllum</i> | redondeado | perenne | 3.5 m (1.57-5.6) | 4 estaciones |
| <img src="../../trees/items/viburnum-tinus/thumb.webp" width="48" alt=""> | Laurustinus<br>`viburnum-tinus` | <i>Viburnum tinus</i> | redondeado | perenne | 2.5 m (1.12-4) | 4 estaciones |
| <img src="../../trees/items/vinca-major/thumb.webp" width="48" alt=""> | Greater periwinkle<br>`vinca-major` | <i>Vinca major</i> | redondeado | perenne | 0.3 m (0.14-0.48) | 4 estaciones |
| <img src="../../trees/items/vinca-minor/thumb.webp" width="48" alt=""> | Lesser periwinkle<br>`vinca-minor` | <i>Vinca minor</i> | redondeado | perenne | 0.25 m (0.11-0.4) | 4 estaciones |
| <img src="../../trees/items/vitex-agnus-castus/thumb.webp" width="48" alt=""> | Chaste tree<br>`vitex-agnus-castus` | <i>Vitex agnus-castus</i> | redondeado | caduco | 3 m (1.35-4.8) | 4 estaciones |
| <img src="../../trees/items/vitis-vinifera/thumb.webp" width="48" alt=""> | Grapevine<br>`vitis-vinifera` | <i>Vitis vinifera</i> | columnar | caduco | 5 m (2.25-8) | 4 estaciones |
| <img src="../../trees/items/water-lily/thumb.webp" width="48" alt=""> | Nenúfar<br>`water-lily` | <i>Nymphaea</i> | flotante | caduco | 0.15 m (0.08-0.3) | 4 estaciones |
| <img src="../../trees/items/weeping-willow/thumb.webp" width="48" alt=""> | Sauce llorón<br>`weeping-willow` | <i>Salix babylonica</i> | llorón | caduco | 10 m (5-18) | 4 estaciones |
| <img src="../../trees/items/yew/thumb.webp" width="48" alt=""> | Tejo<br>`yew` | <i>Taxus baccata</i> | columnar | perenne | 6 m (1.5-15) | 4 estaciones |

</details>

<details>
<summary><b>Objetos</b> (114)</summary>

|  | Id | Objeto | Categoría | Anchura x profundidad x altura | Piezas |
|---|---|---|---|---|---|
| <img src="../../objects/items/sideboard/thumb.webp" width="48" alt=""> | `sideboard` | Aparador | almacenaje | 1.6 x 0.48 x 0.8 m | 13 |
| <img src="../../objects/items/wardrobe/thumb.webp" width="48" alt=""> | `wardrobe` | Armario | almacenaje | 1.2 x 0.6 x 2.1 m | 5 |
| <img src="../../objects/items/kitchen-tall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-tall-cabinet` | Columna de cocina | almacenaje | 0.6 x 0.61 x 2.15 m | 6 |
| <img src="../../objects/items/chest-of-drawers/thumb.webp" width="48" alt=""> | `chest-of-drawers` | Cómoda | almacenaje | 0.9 x 0.48 x 0.85 m | 11 |
| <img src="../../objects/items/wall-shelf/thumb.webp" width="48" alt=""> | `wall-shelf` | Estante de pared | almacenaje | 1 x 0.25 x 1.8 m | 6 |
| <img src="../../objects/items/kitchen-island/thumb.webp" width="48" alt=""> | `kitchen-island` | Isla de cocina | almacenaje | 2 x 1 x 0.94 m | 9 |
| <img src="../../objects/items/bookcase/thumb.webp" width="48" alt=""> | `bookcase` | Librería | almacenaje | 0.8 x 0.32 x 2 m | 18 |
| <img src="../../objects/items/bedside-table/thumb.webp" width="48" alt=""> | `bedside-table` | Mesita de noche | almacenaje | 0.45 x 0.43 x 0.54 m | 9 |
| <img src="../../objects/items/kitchen-wall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-wall-cabinet` | Mueble alto de cocina | almacenaje | 0.6 x 0.38 x 2.15 m | 5 |
| <img src="../../objects/items/kitchen-base-cabinet/thumb.webp" width="48" alt=""> | `kitchen-base-cabinet` | Mueble bajo de cocina | almacenaje | 0.6 x 0.62 x 0.9 m | 9 |
| <img src="../../objects/items/tv-stand/thumb.webp" width="48" alt=""> | `tv-stand` | Mueble de TV | almacenaje | 1.6 x 0.41 x 0.46 m | 4 |
| <img src="../../objects/items/kitchen-sink-unit/thumb.webp" width="48" alt=""> | `kitchen-sink-unit` | Mueble fregadero | almacenaje | 1.2 x 0.62 x 1.16 m | 11 |
| <img src="../../objects/items/bench/thumb.webp" width="48" alt=""> | `bench` | Banco corrido | asiento | 1.4 x 0.36 x 0.47 m | 5 |
| <img src="../../objects/items/stool/thumb.webp" width="48" alt=""> | `stool` | Banqueta | asiento | 0.34 x 0.34 x 0.46 m | 5 |
| <img src="../../objects/items/chair/thumb.webp" width="48" alt=""> | `chair` | Silla | asiento | 0.42 x 0.42 x 0.9 m | 7 |
| <img src="../../objects/items/office-chair/thumb.webp" width="48" alt=""> | `office-chair` | Silla de oficina | asiento | 0.64 x 0.64 x 1.1 m | 13 |
| <img src="../../objects/items/gaming-chair/thumb.webp" width="48" alt=""> | `gaming-chair` | Silla gaming | asiento | 0.68 x 0.71 x 1.34 m | 18 |
| <img src="../../objects/items/armchair/thumb.webp" width="48" alt=""> | `armchair` | Sillón | asiento | 0.84 x 0.84 x 0.6 m | 5 |
| <img src="../../objects/items/sofa-2-seats/thumb.webp" width="48" alt=""> | `sofa-2-seats` | Sofá de 2 plazas | asiento | 1.5 x 0.9 x 0.58 m | 7 |
| <img src="../../objects/items/sofa-3-seats/thumb.webp" width="48" alt=""> | `sofa-3-seats` | Sofá de 3 plazas | asiento | 2.1 x 0.9 x 0.58 m | 8 |
| <img src="../../objects/items/bar-stool/thumb.webp" width="48" alt=""> | `bar-stool` | Taburete de bar | asiento | 0.42 x 0.42 x 0.76 m | 4 |
| <img src="../../objects/items/double-bed/thumb.webp" width="48" alt=""> | `double-bed` | Cama doble | cama | 1.66 x 2.1 x 0.9 m | 6 |
| <img src="../../objects/items/single-bed/thumb.webp" width="48" alt=""> | `single-bed` | Cama individual | cama | 0.96 x 2.1 x 0.9 m | 5 |
| <img src="../../objects/items/blink-outdoor-4/thumb.webp" width="48" alt=""> | `blink-outdoor-4` | Blink Outdoor 4 | cámara | 0.07 x 0.09 x 0.07 m | 4 |
| <img src="../../objects/items/camera-bullet/thumb.webp" width="48" alt=""> | `camera-bullet` | Cámara bala | cámara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/camera-dome/thumb.webp" width="48" alt=""> | `camera-dome` | Cámara domo | cámara | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/camera-pan-tilt/thumb.webp" width="48" alt=""> | `camera-pan-tilt` | Cámara motorizada de interior | cámara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/camera-fisheye/thumb.webp" width="48" alt=""> | `camera-fisheye` | Cámara ojo de pez de techo | cámara | 0.12 x 0.12 x 0.05 m | 2 |
| <img src="../../objects/items/camera-turret/thumb.webp" width="48" alt=""> | `camera-turret` | Cámara torreta | cámara | 0.12 x 0.13 x 0.12 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-e340/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-e340` | eufy Video Doorbell E340 | cámara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-s330/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-s330` | eufy Video Doorbell S330 | cámara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufycam-3-s330/thumb.webp" width="48" alt=""> | `eufycam-3-s330` | eufyCam 3 (S330) | cámara | 0.09 x 0.09 x 0.1 m | 4 |
| <img src="../../objects/items/ezviz-c8c/thumb.webp" width="48" alt=""> | `ezviz-c8c` | EZVIZ C8c | cámara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/ezviz-h8c/thumb.webp" width="48" alt=""> | `ezviz-h8c` | EZVIZ H8c | cámara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/nest-cam-battery/thumb.webp" width="48" alt=""> | `nest-cam-battery` | Google Nest Cam (batería) | cámara | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/nest-cam-indoor-wired/thumb.webp" width="48" alt=""> | `nest-cam-indoor-wired` | Google Nest Cam Indoor (wired, 3rd gen) | cámara | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/reolink-duo-2/thumb.webp" width="48" alt=""> | `reolink-duo-2` | Reolink Duo 2 (WiFi / batería) | cámara | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2-poe` | Reolink Duo 2 PoE | cámara | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2v-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2v-poe` | Reolink Duo 2V PoE | cámara | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-poe/thumb.webp" width="48" alt=""> | `reolink-duo-poe` | Reolink Duo PoE | cámara | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-rlc-510a/thumb.webp" width="48" alt=""> | `reolink-rlc-510a` | Reolink RLC-510A | cámara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-rlc-520a/thumb.webp" width="48" alt=""> | `reolink-rlc-520a` | Reolink RLC-520A | cámara | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/reolink-rlc-810a/thumb.webp" width="48" alt=""> | `reolink-rlc-810a` | Reolink RLC-810A | cámara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-video-doorbell-battery/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-battery` | Reolink Video Doorbell Battery | cámara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/reolink-video-doorbell-poe/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-poe` | Reolink Video Doorbell PoE | cámara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-battery-doorbell-pro/thumb.webp" width="48" alt=""> | `ring-battery-doorbell-pro` | Ring Battery Doorbell Pro | cámara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-outdoor-cam/thumb.webp" width="48" alt=""> | `ring-outdoor-cam` | Ring Outdoor Cam (Stick Up Cam) | cámara | 0.07 x 0.09 x 0.08 m | 4 |
| <img src="../../objects/items/ring-spotlight-cam-plus/thumb.webp" width="48" alt=""> | `ring-spotlight-cam-plus` | Ring Spotlight Cam Plus | cámara | 0.11 x 0.09 x 0.11 m | 5 |
| <img src="../../objects/items/tapo-c200/thumb.webp" width="48" alt=""> | `tapo-c200` | Tapo C200 | cámara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/tapo-c500/thumb.webp" width="48" alt=""> | `tapo-c500` | Tapo C500 | cámara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/unifi-g4-bullet/thumb.webp" width="48" alt=""> | `unifi-g4-bullet` | UniFi G4 Bullet | cámara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g4-doorbell-pro/thumb.webp" width="48" alt=""> | `unifi-g4-doorbell-pro` | UniFi G4 Doorbell Pro | cámara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/unifi-g4-pro/thumb.webp" width="48" alt=""> | `unifi-g4-pro` | UniFi G4 Pro | cámara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g5-bullet/thumb.webp" width="48" alt=""> | `unifi-g5-bullet` | UniFi G5 Bullet | cámara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/video-doorbell/thumb.webp" width="48" alt=""> | `video-doorbell` | Videoportero | cámara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/rug/thumb.webp" width="48" alt=""> | `rug` | Alfombra | decoración | 2 x 1.4 x 0.01 m | 2 |
| <img src="../../objects/items/jack-o-lantern/thumb.webp" width="48" alt=""> | `jack-o-lantern` | Calabaza de Halloween | decoración | 0.5 x 0.51 x 0.5 m | 13 |
| <img src="../../objects/items/easter-basket/thumb.webp" width="48" alt=""> | `easter-basket` | Cesta de huevos de Pascua | decoración | 0.52 x 0.5 x 0.52 m | 20 |
| <img src="../../objects/items/mirror/thumb.webp" width="48" alt=""> | `mirror` | Espejo de pie | decoración | 0.6 x 0.67 x 1.69 m | 3 |
| <img src="../../objects/items/table-lamp/thumb.webp" width="48" alt=""> | `table-lamp` | Lámpara de mesa | decoración | 0.28 x 0.28 x 0.5 m | 4 |
| <img src="../../objects/items/floor-lamp/thumb.webp" width="48" alt=""> | `floor-lamp` | Lámpara de pie | decoración | 0.4 x 0.4 x 1.68 m | 3 |
| <img src="../../objects/items/snowman/thumb.webp" width="48" alt=""> | `snowman` | Muñeco de nieve | decoración | 1.45 x 0.86 x 1.77 m | 15 |
| <img src="../../objects/items/piano/thumb.webp" width="48" alt=""> | `piano` | Piano vertical | decoración | 1.5 x 0.6 x 1.25 m | 5 |
| <img src="../../objects/items/plant-pot/thumb.webp" width="48" alt=""> | `plant-pot` | Planta en maceta | decoración | 0.62 x 0.62 x 1.18 m | 3 |
| <img src="../../objects/items/christmas-presents/thumb.webp" width="48" alt=""> | `christmas-presents` | Regalos de Navidad | decoración | 0.93 x 0.72 x 0.49 m | 12 |
| <img src="../../objects/items/light-reindeer/thumb.webp" width="48" alt=""> | `light-reindeer` | Reno luminoso | decoración | 0.71 x 1.32 x 1.83 m | 15 |
| <img src="../../objects/items/christmas-tree/thumb.webp" width="48" alt=""> | `christmas-tree` | Árbol de Navidad | decoración | 1.54 x 1.5 x 2.32 m | 35 |
| <img src="../../objects/items/chest-freezer-large/thumb.webp" width="48" alt=""> | `chest-freezer-large` | Arcón congelador (grande) | electrodoméstico | 1.4 x 0.71 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-medium/thumb.webp" width="48" alt=""> | `chest-freezer-medium` | Arcón congelador (mediano) | electrodoméstico | 0.95 x 0.61 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-small/thumb.webp" width="48" alt=""> | `chest-freezer-small` | Arcón congelador (pequeño) | electrodoméstico | 0.55 x 0.58 x 0.85 m | 5 |
| <img src="../../objects/items/extractor-hood/thumb.webp" width="48" alt=""> | `extractor-hood` | Campana extractora | electrodoméstico | 0.6 x 0.5 x 2.43 m | 3 |
| <img src="../../objects/items/cooker/thumb.webp" width="48" alt=""> | `cooker` | Cocina | electrodoméstico | 0.6 x 0.64 x 0.95 m | 15 |
| <img src="../../objects/items/upright-freezer/thumb.webp" width="48" alt=""> | `upright-freezer` | Congelador vertical | electrodoméstico | 0.6 x 0.67 x 1.85 m | 9 |
| <img src="../../objects/items/fridge/thumb.webp" width="48" alt=""> | `fridge` | Frigorífico | electrodoméstico | 0.6 x 0.67 x 1.85 m | 10 |
| <img src="../../objects/items/american-fridge/thumb.webp" width="48" alt=""> | `american-fridge` | Frigorífico americano | electrodoméstico | 0.91 x 0.75 x 1.78 m | 10 |
| <img src="../../objects/items/oven/thumb.webp" width="48" alt=""> | `oven` | Horno | electrodoméstico | 0.6 x 0.6 x 0.6 m | 4 |
| <img src="../../objects/items/washing-machine/thumb.webp" width="48" alt=""> | `washing-machine` | Lavadora | electrodoméstico | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/dishwasher/thumb.webp" width="48" alt=""> | `dishwasher` | Lavavajillas | electrodoméstico | 0.6 x 0.64 x 0.85 m | 3 |
| <img src="../../objects/items/microwave/thumb.webp" width="48" alt=""> | `microwave` | Microondas | electrodoméstico | 0.48 x 0.37 x 0.28 m | 3 |
| <img src="../../objects/items/monitor/thumb.webp" width="48" alt=""> | `monitor` | Monitor | electrodoméstico | 0.62 x 0.18 x 0.49 m | 4 |
| <img src="../../objects/items/nintendo-switch/thumb.webp" width="48" alt=""> | `nintendo-switch` | Nintendo Switch | electrodoméstico | 0.21 x 0.06 x 0.16 m | 6 |
| <img src="../../objects/items/nintendo-switch-2/thumb.webp" width="48" alt=""> | `nintendo-switch-2` | Nintendo Switch 2 | electrodoméstico | 0.25 x 0.07 x 0.17 m | 8 |
| <img src="../../objects/items/nintendo-wii/thumb.webp" width="48" alt=""> | `nintendo-wii` | Nintendo Wii | electrodoméstico | 0.09 x 0.21 x 0.18 m | 3 |
| <img src="../../objects/items/nintendo-wii-u/thumb.webp" width="48" alt=""> | `nintendo-wii-u` | Nintendo Wii U | electrodoméstico | 0.27 x 0.17 x 0.05 m | 3 |
| <img src="../../objects/items/computer/thumb.webp" width="48" alt=""> | `computer` | Ordenador | electrodoméstico | 0.91 x 0.44 x 0.49 m | 9 |
| <img src="../../objects/items/cooktop/thumb.webp" width="48" alt=""> | `cooktop` | Placa de cocina | electrodoméstico | 0.6 x 0.52 x 0.01 m | 5 |
| <img src="../../objects/items/playstation-4/thumb.webp" width="48" alt=""> | `playstation-4` | PlayStation 4 | electrodoméstico | 0.28 x 0.3 x 0.06 m | 3 |
| <img src="../../objects/items/playstation-5/thumb.webp" width="48" alt=""> | `playstation-5` | PlayStation 5 | electrodoméstico | 0.16 x 0.26 x 0.41 m | 5 |
| <img src="../../objects/items/laptop/thumb.webp" width="48" alt=""> | `laptop` | Portátil | electrodoméstico | 0.34 x 0.29 x 0.23 m | 4 |
| <img src="../../objects/items/mouse/thumb.webp" width="48" alt=""> | `mouse` | Ratón | electrodoméstico | 0.06 x 0.1 x 0.04 m | 2 |
| <img src="../../objects/items/tumble-dryer/thumb.webp" width="48" alt=""> | `tumble-dryer` | Secadora | electrodoméstico | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/keyboard/thumb.webp" width="48" alt=""> | `keyboard` | Teclado | electrodoméstico | 0.44 x 0.14 x 0.03 m | 2 |
| <img src="../../objects/items/television/thumb.webp" width="48" alt=""> | `television` | Televisor | electrodoméstico | 1.24 x 0.22 x 0.82 m | 4 |
| <img src="../../objects/items/pc-tower/thumb.webp" width="48" alt=""> | `pc-tower` | Torre de PC | electrodoméstico | 0.2 x 0.44 x 0.45 m | 3 |
| <img src="../../objects/items/wall-tv/thumb.webp" width="48" alt=""> | `wall-tv` | TV de pared | electrodoméstico | 1.44 x 0.09 x 1.72 m | 3 |
| <img src="../../objects/items/wine-cooler/thumb.webp" width="48" alt=""> | `wine-cooler` | Vinoteca | electrodoméstico | 0.6 x 0.6 x 0.85 m | 8 |
| <img src="../../objects/items/xbox-series-s/thumb.webp" width="48" alt=""> | `xbox-series-s` | Xbox Series S | electrodoméstico | 0.07 x 0.15 x 0.28 m | 3 |
| <img src="../../objects/items/xbox-series-x/thumb.webp" width="48" alt=""> | `xbox-series-x` | Xbox Series X | electrodoméstico | 0.15 x 0.15 x 0.31 m | 4 |
| <img src="../../objects/items/barbecue/thumb.webp" width="48" alt=""> | `barbecue` | Barbacoa | jardín | 0.91 x 0.5 x 1.17 m | 9 |
| <img src="../../objects/items/planter/thumb.webp" width="48" alt=""> | `planter` | Jardinera | jardín | 1 x 0.4 x 0.68 m | 6 |
| <img src="../../objects/items/garden-table/thumb.webp" width="48" alt=""> | `garden-table` | Mesa de jardín | jardín | 1.5 x 0.9 x 0.74 m | 5 |
| <img src="../../objects/items/garden-chair/thumb.webp" width="48" alt=""> | `garden-chair` | Silla de jardín | jardín | 0.5 x 0.5 x 0.89 m | 8 |
| <img src="../../objects/items/parasol/thumb.webp" width="48" alt=""> | `parasol` | Sombrilla | jardín | 2.6 x 2.6 x 2.45 m | 3 |
| <img src="../../objects/items/sun-lounger/thumb.webp" width="48" alt=""> | `sun-lounger` | Tumbona | jardín | 0.66 x 1.86 x 0.72 m | 6 |
| <img src="../../objects/items/desk/thumb.webp" width="48" alt=""> | `desk` | Escritorio | mesa | 1.4 x 0.74 x 0.75 m | 10 |
| <img src="../../objects/items/side-table/thumb.webp" width="48" alt=""> | `side-table` | Mesa auxiliar | mesa | 0.45 x 0.45 x 0.55 m | 3 |
| <img src="../../objects/items/coffee-table/thumb.webp" width="48" alt=""> | `coffee-table` | Mesa de centro | mesa | 1.1 x 0.6 x 0.42 m | 6 |
| <img src="../../objects/items/dining-table/thumb.webp" width="48" alt=""> | `dining-table` | Mesa de comedor | mesa | 1.6 x 0.9 x 0.76 m | 5 |
| <img src="../../objects/items/round-table/thumb.webp" width="48" alt=""> | `round-table` | Mesa redonda | mesa | 1.1 x 1.1 x 0.77 m | 3 |
| <img src="../../objects/items/bathtub/thumb.webp" width="48" alt=""> | `bathtub` | Bañera | sanitario | 0.75 x 1.7 x 0.75 m | 4 |
| <img src="../../objects/items/shower/thumb.webp" width="48" alt=""> | `shower` | Ducha | sanitario | 0.9 x 0.9 x 2.2 m | 6 |
| <img src="../../objects/items/toilet/thumb.webp" width="48" alt=""> | `toilet` | Inodoro | sanitario | 0.36 x 0.58 x 0.82 m | 4 |
| <img src="../../objects/items/washbasin/thumb.webp" width="48" alt=""> | `washbasin` | Lavabo de pie | sanitario | 0.56 x 0.44 x 1.04 m | 5 |
| <img src="../../objects/items/vanity-unit/thumb.webp" width="48" alt=""> | `vanity-unit` | Mueble de lavabo | sanitario | 0.8 x 0.5 x 2.1 m | 10 |

</details>

<details>
<summary><b>Peces</b> (3)</summary>

|  | Id | Pez | Nombre científico | Longitud | Variedades |
|---|---|---|---|---|---|
| <img src="../../pond_fish/items/comet/thumb.webp" width="48" alt=""> | `comet` | Carpín cometa | <i>Carassius auratus 'Comet'</i> | 0.18 m (0.07-0.3) | orange, sarasa, yellow, white, shubunkin |
| <img src="../../pond_fish/items/goldfish/thumb.webp" width="48" alt=""> | `goldfish` | Carpín dorado común | <i>Carassius auratus</i> | 0.25 m (0.08-0.4) | orange, sarasa, yellow, white, red-cap, black |
| <img src="../../pond_fish/items/koi/thumb.webp" width="48" alt=""> | `koi` | Carpa koi | <i>Cyprinus rubrofuscus</i> | 0.5 m (0.15-0.9) | kohaku, sanke, showa, tancho, benigoi, yamabuki-ogon, platinum-ogon, kigoi, chagoi, asagi, karasugoi |

</details>

<details>
<summary><b>Caminos</b> (19)</summary>

|  | Camino | Tipo | Hecho de | Anchura |
|---|---|---|---|---|
| <img src="../../paths/items/stone-slabs/thumb.webp" width="48" alt=""> | Losas espaciadas<br>`stone-slabs` | módulo | losa, piedra | 0.6 m (0.4-2.5) |
| <img src="../../paths/items/stepping-stones/thumb.webp" width="48" alt=""> | Pasaderas<br>`stepping-stones` | módulo | redondo, media luna | 0.5 m (0.3-1.2) |
| <img src="../../paths/items/log-rounds/thumb.webp" width="48" alt=""> | Rodajas de madera<br>`log-rounds` | módulo | redondo | 0.7 m (0.3-2) |
| <img src="../../paths/items/sleepers/thumb.webp" width="48" alt=""> | Traviesas paisajísticas<br>`sleepers` | módulo | losa | 1.2 m (0.5-3) |
| <img src="../../paths/items/cobbles/thumb.webp" width="48" alt=""> | Adoquinado antiguo<br>`cobbles` | superficie | piezas colocadas | 2.5 m (0.6-10) |
| <img src="../../paths/items/pavers/thumb.webp" width="48" alt=""> | Adoquines<br>`pavers` | superficie | piezas colocadas | 3 m (0.6-12) |
| <img src="../../paths/items/asphalt/thumb.webp" width="48" alt=""> | Asfalto<br>`asphalt` | superficie | continuo | 3 m (0.8-12) |
| <img src="../../paths/items/tracks/thumb.webp" width="48" alt=""> | Camino enherbado<br>`tracks` | superficie | rodadas | 3 m (1.2-10) |
| <img src="../../paths/items/pebbles/thumb.webp" width="48" alt=""> | Canto rodado<br>`pebbles` | superficie | continuo | 1.2 m (0.4-6) |
| <img src="../../paths/items/bark/thumb.webp" width="48" alt=""> | Corteza triturada<br>`bark` | superficie | continuo | 1.2 m (0.4-5) |
| <img src="../../paths/items/exotic-decking/thumb.webp" width="48" alt=""> | Entarimado de madera tropical<br>`exotic-decking` | superficie | piezas colocadas | 1.4 m (0.6-6) |
| <img src="../../paths/items/decking/thumb.webp" width="48" alt=""> | Entarimado de madera<br>`decking` | superficie | piezas colocadas | 1.4 m (0.6-6) |
| <img src="../../paths/items/gravel/thumb.webp" width="48" alt=""> | Grava<br>`gravel` | superficie | continuo | 3 m (0.5-12) |
| <img src="../../paths/items/concrete/thumb.webp" width="48" alt=""> | Hormigón<br>`concrete` | superficie | piezas colocadas | 3 m (0.6-12) |
| <img src="../../paths/items/slabs/thumb.webp" width="48" alt=""> | Losas de gran formato<br>`slabs` | superficie | piezas colocadas | 1.4 m (0.6-8) |
| <img src="../../paths/items/brick/thumb.webp" width="48" alt=""> | Pavimento de ladrillo<br>`brick` | superficie | piezas colocadas | 1.6 m (0.5-8) |
| <img src="../../paths/items/slate/thumb.webp" width="48" alt=""> | Pizarra triturada<br>`slate` | superficie | continuo | 1.2 m (0.4-6) |
| <img src="../../paths/items/dirt/thumb.webp" width="48" alt=""> | Tierra batida<br>`dirt` | superficie | continuo | 3 m (0.6-12) |
| <img src="../../paths/items/hoggin/thumb.webp" width="48" alt=""> | Zahorra compactada<br>`hoggin` | superficie | continuo | 2 m (0.6-10) |

</details>

<details>
<summary><b>Terrazas</b> (12)</summary>

|  | Terraza | Hecho de | Grosor |
|---|---|---|---|
| <img src="../../terraces/items/beige-tiles/thumb.webp" width="48" alt=""> | Baldosas beige<br>`beige-tiles` | piezas de 0.45 x 0.45 m | 0.03 m |
| <img src="../../terraces/items/block-paving/thumb.webp" width="48" alt=""> | Adoquines<br>`block-paving` | piezas de 0.2 x 0.1 m | 0.06 m |
| <img src="../../terraces/items/composite-decking/thumb.webp" width="48" alt=""> | Tarima de composite<br>`composite-decking` | piezas de 2.4 x 0.15 m | 0.1 m |
| <img src="../../terraces/items/concrete-slab/thumb.webp" width="48" alt=""> | Losa de hormigón<br>`concrete-slab` | piezas de 3 x 3 m | 0.05 m |
| <img src="../../terraces/items/crazy-paving/thumb.webp" width="48" alt=""> | Losas irregulares<br>`crazy-paving` | piezas de 0.55 x 0.45 m, desiguales | 0.05 m |
| <img src="../../terraces/items/exotic-decking/thumb.webp" width="48" alt=""> | Tarima de madera tropical<br>`exotic-decking` | piezas de 2.4 x 0.12 m | 0.12 m |
| <img src="../../terraces/items/painted/thumb.webp" width="48" alt=""> | Color liso<br>`painted` | continuo | 0.04 m |
| <img src="../../terraces/items/porcelain-tiles/thumb.webp" width="48" alt=""> | Baldosas de gres porcelánico<br>`porcelain-tiles` | piezas de 0.6 x 0.6 m | 0.03 m |
| <img src="../../terraces/items/slate-tiles/thumb.webp" width="48" alt=""> | Pavimento de pizarra<br>`slate-tiles` | piezas de 0.8 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/terracotta-tiles/thumb.webp" width="48" alt=""> | Baldosas de barro cocido<br>`terracotta-tiles` | piezas de 0.2 x 0.2 m | 0.03 m |
| <img src="../../terraces/items/travertine/thumb.webp" width="48" alt=""> | Pavimento de travertino<br>`travertine` | piezas de 0.6 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/wood-decking/thumb.webp" width="48" alt=""> | Tarima de madera<br>`wood-decking` | piezas de 2.4 x 0.15 m | 0.12 m |

</details>

<details>
<summary><b>Muros</b> (13)</summary>

|  | Muro | Hecho de | Albardilla |
|---|---|---|---|
| <img src="../../walls/items/brick/thumb.webp" width="48" alt=""> | Ladrillo<br>`brick` | piezas de 0.22 x 0.07 m | sí |
| <img src="../../walls/items/concrete-block/thumb.webp" width="48" alt=""> | Bloques de hormigón<br>`concrete-block` | piezas de 0.5 x 0.2 m |  |
| <img src="../../walls/items/corten/thumb.webp" width="48" alt=""> | Acero corten<br>`corten` | continuo |  |
| <img src="../../walls/items/cut-stone/thumb.webp" width="48" alt=""> | Sillería<br>`cut-stone` | piezas de 0.6 x 0.3 m | sí |
| <img src="../../walls/items/dry-stone/thumb.webp" width="48" alt=""> | Piedra seca<br>`dry-stone` | piezas de 0.34 x 0.14 m, desiguales |  |
| <img src="../../walls/items/gabion/thumb.webp" width="48" alt=""> | Gaviones<br>`gabion` | piezas de 0.16 x 0.12 m, desiguales |  |
| <img src="../../walls/items/irregular-stone/thumb.webp" width="48" alt=""> | Piedra seca irregular<br>`irregular-stone` | piedras irregulares, de unos 0.3 x 0.2 m |  |
| <img src="../../walls/items/irregular-stone-mortar/thumb.webp" width="48" alt=""> | Piedra irregular rejuntada<br>`irregular-stone-mortar` | piedras irregulares, de unos 0.3 x 0.2 m | sí |
| <img src="../../walls/items/render/thumb.webp" width="48" alt=""> | Enlucido liso<br>`render` | continuo | sí |
| <img src="../../walls/items/roughcast/thumb.webp" width="48" alt=""> | Revoco rugoso<br>`roughcast` | continuo | sí |
| <img src="../../walls/items/rubble-stone/thumb.webp" width="48" alt=""> | Mampostería<br>`rubble-stone` | piezas de 0.3 x 0.2 m, desiguales | sí |
| <img src="../../walls/items/shuttered-concrete/thumb.webp" width="48" alt=""> | Hormigón encofrado<br>`shuttered-concrete` | piezas de 2.4 x 0.6 m |  |
| <img src="../../walls/items/timber-sleepers/thumb.webp" width="48" alt=""> | Traviesas de madera<br>`timber-sleepers` | piezas de 2.4 x 0.2 m |  |

</details>

<details>
<summary><b>Albardillas</b> (9)</summary>

|  | Albardilla | Hecho de | Altura | Vuelo | Bordes plegados |
|---|---|---|---|---|---|
| <img src="../../copings/items/aluminium/thumb.webp" width="48" alt=""> | Albardilla de aluminio<br>`aluminium` | continuo | 0.01 m | 0.03 m | 0.05 m |
| <img src="../../copings/items/brick/thumb.webp" width="48" alt=""> | Ladrillos a sardinel<br>`brick` | piezas de 0.07 x 0.6 m | 0.07 m | 0.01 m |  |
| <img src="../../copings/items/concrete/thumb.webp" width="48" alt=""> | Albardilla de hormigón<br>`concrete` | piezas de 1 x 1 m | 0.06 m | 0.04 m |  |
| <img src="../../copings/items/corten/thumb.webp" width="48" alt=""> | Albardilla de acero corten<br>`corten` | continuo | 0.01 m | 0.02 m | 0.05 m |
| <img src="../../copings/items/flat-stone/thumb.webp" width="48" alt=""> | Losas de piedra<br>`flat-stone` | piezas de 0.6 x 0.6 m | 0.05 m | 0.03 m |  |
| <img src="../../copings/items/slate/thumb.webp" width="48" alt=""> | Pizarra<br>`slate` | piezas de 0.4 x 0.6 m | 0.02 m | 0.03 m |  |
| <img src="../../copings/items/terracotta/thumb.webp" width="48" alt=""> | Tejas de barro cocido<br>`terracotta` | piezas de 0.2 x 0.6 m | 0.04 m | 0.05 m |  |
| <img src="../../copings/items/timber/thumb.webp" width="48" alt=""> | Tabla de madera<br>`timber` | piezas de 2.4 x 0.6 m | 0.04 m | 0.02 m |  |
| <img src="../../copings/items/zinc/thumb.webp" width="48" alt=""> | Albardilla de zinc<br>`zinc` | continuo | 0.01 m | 0.02 m | 0.04 m |

</details>

<details>
<summary><b>Vallas</b> (21)</summary>

|  | Valla | Familia | Altura | Grosor | Postes | Albardilla |
|---|---|---|---|---|---|---|
| <img src="../../fences/items/iron/thumb.webp" width="48" alt=""> | Hierro forjado<br>`iron` | calada (barrotes) | 1.5 m (0.5-3) | 0 m | sí |  |
| <img src="../../fences/items/picket/thumb.webp" width="48" alt=""> | Valla de listones<br>`picket` | calada (barrotes) | 1 m (0.4-2) | 0 m | sí |  |
| <img src="../../fences/items/mesh/thumb.webp" width="48" alt=""> | Malla metálica<br>`mesh` | calada (malla) | 1.5 m (0.5-3) | 0 m | sí |  |
| <img src="../../fences/items/panel/thumb.webp" width="48" alt=""> | Paneles rígidos<br>`panel` | calada (rejilla) | 1.2 m (0.5-3) | 0 m | sí |  |
| <img src="../../fences/items/reed/thumb.webp" width="48" alt=""> | Cañizo<br>`reed` | maciza | 1.5 m (0.5-3) | 0.02 m | sí |  |
| <img src="../../fences/items/gabion/thumb.webp" width="48" alt=""> | Gaviones<br>`gabion` | maciza | 1 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/composite/thumb.webp" width="48" alt=""> | Lamas compuestas<br>`composite` | maciza | 1.8 m (0.5-3) | 0.04 m | sí |  |
| <img src="../../fences/items/wood/thumb.webp" width="48" alt=""> | Madera<br>`wood` | maciza | 1.8 m (0.5-3) | 0.04 m | sí |  |
| <img src="../../fences/items/wall_brick/thumb.webp" width="48" alt=""> | Muro de ladrillo<br>`wall_brick` | maciza | 1.2 m (0.3-3) | 0.22 m |  | sí |
| <img src="../../fences/items/wall_stone/thumb.webp" width="48" alt=""> | Muro de piedra<br>`wall_stone` | maciza | 1.2 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/wall/thumb.webp" width="48" alt=""> | Muro<br>`wall` | maciza | 1.2 m (0.3-3) | 0.2 m |  | sí |
| <img src="../../fences/items/hedge_wild/thumb.webp" width="48" alt=""> | Seto campestre mixto<br>`hedge_wild` | seto | 1.6 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_bamboo/thumb.webp" width="48" alt=""> | Seto de bambú<br>`hedge_bamboo` | seto | 2.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_box/thumb.webp" width="48" alt=""> | Seto de boj<br>`hedge_box` | seto | 0.6 m (0.3-4) | 0.4 m |  |  |
| <img src="../../fences/items/hedge_hornbeam/thumb.webp" width="48" alt=""> | Seto de carpe<br>`hedge_hornbeam` | seto | 1.8 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_leyland/thumb.webp" width="48" alt=""> | Seto de ciprés de Leyland<br>`hedge_leyland` | seto | 2.5 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_photinia/thumb.webp" width="48" alt=""> | Seto de fotinia<br>`hedge_photinia` | seto | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_laurel/thumb.webp" width="48" alt=""> | Seto de laurel cerezo<br>`hedge_laurel` | seto | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_privet/thumb.webp" width="48" alt=""> | Seto de ligustro<br>`hedge_privet` | seto | 1.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_thuja/thumb.webp" width="48" alt=""> | Seto de tuyas<br>`hedge_thuja` | seto | 2 m (0.3-4) | 0.8 m |  |  |
| <img src="../../fences/items/hedge/thumb.webp" width="48" alt=""> | Seto<br>`hedge` | seto | 1.8 m (0.3-4) | 0.6 m |  |  |

</details>

<details>
<summary><b>Aspersores</b> (11)</summary>

| Aspersor | Marca | Chorro | Alcance | Arco |
|---|---|---|---|---|
| Pro-Spray PSU-04-10A<br>`hunter-psu-04-10a` | Hunter | difusor | 3 m (2.3-3) | 1-360° |
| Pro-Spray PSU-04-12A<br>`hunter-psu-04-12a` | Hunter | difusor | 3.7 m (2.8-3.7) | 1-360° |
| Pro-Spray PSU-04-15A<br>`hunter-psu-04-15a` | Hunter | difusor | 4.6 m (3.4-4.6) | 1-360° |
| Pro-Spray PSU-04-17A<br>`hunter-psu-04-17a` | Hunter | difusor | 5.2 m (3.9-5.2) | 1-360° |
| Pro-Spray PSU-04-8A<br>`hunter-psu-04-8a` | Hunter | difusor | 2.4 m (1.8-2.4) | 1-360° |
| MP Rotator MP1000<br>`hunter-mp1000` | Hunter | rotativo | 4 m (2.5-4.5) | 90-360° |
| MP Rotator MP2000<br>`hunter-mp2000` | Hunter | rotativo | 5.5 m (4-6.4) | 90-360° |
| MP Rotator MP3000<br>`hunter-mp3000` | Hunter | rotativo | 8.5 m (6.7-9.1) | 90-360° |
| PGJ-04<br>`hunter-pgj-04` | Hunter | turbina | 9 m (4.3-11.6) | 40-360° |
| PGP Ultra<br>`hunter-pgp-ultra` | Hunter | turbina | 11 m (4.9-14) | 50-360° |
| SRM-04<br>`hunter-srm-04` | Hunter | turbina | 8.5 m (4-10.7) | 40-360° |

</details>

<details>
<summary><b>Luminarias</b> (8)</summary>

| Luminaria | Marca | Tipo | Altura | Cabezal | Haz |
|---|---|---|---|---|---|
| Wall light<br>`wall` |  | aplique | 0.14 m | 0.12 m | hacia arriba |
| Bollard<br>`bollard` |  | baliza | 0.7 m | 0.12 m | hacia abajo |
| Recessed spot<br>`recessed` |  | empotrado | 0.02 m | 0.12 m | hacia arriba |
| Lamp post<br>`lamppost` |  | farola | 3 m | 0.26 m | hacia abajo |
| Spot<br>`spot` |  | foco | 0.1 m | 0.1 m | hacia arriba |
| Spike spot<br>`stake` |  | pica | 0.35 m | 0.09 m | hacia arriba |
| Hue Calla<br>`hue-calla` | Philips Hue | baliza | 0.77 m | 0.11 m | hacia abajo |
| Hue Lily<br>`hue-lily` | Philips Hue | pica | 0.4 m | 0.08 m | hacia arriba |

</details>

<details>
<summary><b>Paneles solares</b> (8)</summary>

| Módulo | Marca | Dimensiones | Potencia | Rendimiento |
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
<summary><b>Vehículos</b> (7)</summary>

| Silueta | Dimensiones | Batalla | Techo |
|---|---|---|---|
| Berlina<br>`sedan` | 4.75 × 1.83 × 1.44 m | 2.85 m | rígido |
| Compacto<br>`hatchback` | 4.32 × 1.8 × 1.45 m | 2.67 m | rígido |
| Cupé<br>`coupe` | 4.7 × 1.85 × 1.38 m | 2.85 m | rígido |
| Descapotable<br>`convertible` | 4.7 × 1.85 × 1.38 m | 2.85 m | capota |
| Familiar<br>`estate` | 4.75 × 1.83 × 1.46 m | 2.85 m | rígido |
| SUV<br>`suv` | 4.72 × 1.89 × 1.68 m | 2.86 m | rígido |
| Utilitario urbano<br>`city-car` | 3.85 × 1.73 × 1.5 m | 2.5 m | rígido |

</details>

<details>
<summary><b>Materiales</b> (20)</summary>

|  | Material | Familia | Acabado |
|---|---|---|---|
| <img src="../../materials/items/white-ceramic/thumb.webp" width="48" alt=""> | Cerámica blanca<br>`white-ceramic` | cerámica | brillante |
| <img src="../../materials/items/cognac-leather/thumb.webp" width="48" alt=""> | Cuero coñac<br>`cognac-leather` | cuero | satinado |
| <img src="../../materials/items/black-leather/thumb.webp" width="48" alt=""> | Cuero negro<br>`black-leather` | cuero | satinado |
| <img src="../../materials/items/walnut/thumb.webp" width="48" alt=""> | Nogal<br>`walnut` | madera | mate |
| <img src="../../materials/items/pine/thumb.webp" width="48" alt=""> | Pino<br>`pine` | madera | mate |
| <img src="../../materials/items/rattan/thumb.webp" width="48" alt=""> | Ratán<br>`rattan` | madera | mate |
| <img src="../../materials/items/light-oak/thumb.webp" width="48" alt=""> | Roble claro<br>`light-oak` | madera | mate |
| <img src="../../materials/items/oak-boards/thumb.webp" width="48" alt=""> | Tablas de roble<br>`oak-boards` | madera | mate |
| <img src="../../materials/items/brushed-steel/thumb.webp" width="48" alt=""> | Acero cepillado<br>`brushed-steel` | metal | satinado, metálico |
| <img src="../../materials/items/brass/thumb.webp" width="48" alt=""> | Latón<br>`brass` | metal | brillante, metálico |
| <img src="../../materials/items/black-metal/thumb.webp" width="48" alt=""> | Metal negro mate<br>`black-metal` | metal | mate, metálico |
| <img src="../../materials/items/black-granite/thumb.webp" width="48" alt=""> | Granito negro<br>`black-granite` | piedra | brillante |
| <img src="../../materials/items/white-marble/thumb.webp" width="48" alt=""> | Mármol blanco<br>`white-marble` | piedra | brillante |
| <img src="../../materials/items/white-lacquer/thumb.webp" width="48" alt=""> | Lacado blanco<br>`white-lacquer` | pintura | brillante |
| <img src="../../materials/items/black-lacquer/thumb.webp" width="48" alt=""> | Lacado negro<br>`black-lacquer` | pintura | brillante |
| <img src="../../materials/items/white-plastic/thumb.webp" width="48" alt=""> | Plástico blanco<br>`white-plastic` | plástico | satinado |
| <img src="../../materials/items/beige-linen/thumb.webp" width="48" alt=""> | Lino beige<br>`beige-linen` | tejido | mate |
| <img src="../../materials/items/grey-fabric/thumb.webp" width="48" alt=""> | Tejido gris<br>`grey-fabric` | tejido | mate |
| <img src="../../materials/items/blue-velvet/thumb.webp" width="48" alt=""> | Terciopelo azul<br>`blue-velvet` | tejido | mate |
| <img src="../../materials/items/green-velvet/thumb.webp" width="48" alt=""> | Terciopelo verde<br>`green-velvet` | tejido | mate |

</details>

<!-- catalog:end -->

## Desarrollo

```
pip install -r requirements.txt
pre-commit install                       # same checks as the CI, before each commit
python scripts/validate.py               # schemas and rules
python scripts/render_previews.py        # pictures of the entries that have none
pytest --cov=scripts --cov=client --cov-fail-under=100
```

## Licencia

Datos e imágenes del catálogo: CC BY 4.0. Scripts y esquemas: MIT. Véase
[LICENSE.md](../../LICENSE.md).
