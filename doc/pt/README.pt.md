# house-catalog
> <a href="https://elwinmage.github.io/elwintech/pt/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Faz parte do [**ElwinTech**](https://elwinmage.github.io/elwintech/pt/) — toda a casa no Home Assistant, com a sua vista 3D animada: edifício, água, aquário, manutenção e infraestrutura.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/house-catalog.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/house-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/house-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/blob/main/LICENSE.md)

**Idiomas disponíveis:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](../it/README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](../nl/README.nl.md)

<p align="center">
<img src="../../trees/items/cherry-tree/image.webp" width="150" alt="">
<img src="../../pond_fish/items/koi/image.webp" width="150" alt="">
<img src="../../paths/items/stepping-stones/image.webp" width="150" alt="">
<img src="../../walls/items/dry-stone/image.webp" width="150" alt="">
<img src="../../fences/items/hedge/image.webp" width="150" alt="">
</p>

Catálogo de dados da [vista da casa](https://github.com/Elwinmage/ha-house-view-component)
para o Home Assistant: as árvores e os objetos que ela desenha à volta e dentro da casa,
os peixes dos seus lagos, aquilo de que são feitos e com que são rematados os seus
caminhos, os seus terraços e os seus muretes, os seus tipos de vedação, os aspersores
dos seus circuitos de rega e as silhuetas dos carros estacionados à frente. Acrescentar uma espécie de árvore, um móvel, um peixe, um
tipo de caminho, um revestimento de terraço, um paramento de muro, um capeamento, uma
vedação, um modelo de aspersor ou uma silhueta de automóvel é um pull request aqui, não uma nova versão da
integração ou do cartão.

| Secção | Conteúdo | Descarregada por | Mostrada por |
|---|---|---|---|
| `trees` | árvores, arbustos e plantas aquáticas (nenúfar, lótus): uma forma simples e até quatro representações, uma por estação | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `objects` | mobiliário, eletrodomésticos (frigoríficos e congeladores cuja porta abre) e objetos de exterior, e as câmaras com o seu ângulo de visão, feitos de alguns sólidos simples | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `pond_fish` | peixes de lago: um corpo, as suas barbatanas e as suas variedades de cor | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `paths` | aquilo de que é feito um acesso de viaturas ou um caminho de jardim: uma superfície, ou módulos colocados uns a seguir aos outros | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `terraces` | aquilo com que se cobre um terraço, um pátio ou um deck: ripas, ladrilhos, pedra, betão | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `walls` | o paramento de um murete ou de um muro de suporte: reboco, pedra, tijolo, e o seu capeamento | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `copings` | o que remata um murete, seja qual for o seu paramento: lajes de pedra, tijolos ao cutelo, telhas, uma chapa dobrada | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `fences` | tipos de vedação: altura, espessura, postes, vazadas ou cheias, sebes | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `sprinklers` | modelos de aspersores de relvado: o que lançam, até onde chegam, o arco que cobrem | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `vehicles` | silhuetas de automóveis: alguns comprimentos e a repartição da carroçaria entre capô, vidros, tejadilho e bagageira | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `materials` | com que se podem revestir as partes de um móvel colocado: madeiras, tecidos, couros, pedras, metais, pintados a partir de poucos números | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |

O catálogo segue as convenções do
[reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog): uma pasta por
entrada, esquemas JSON, uma release por secção e o mesmo formato de release, de modo que
o [editor de catálogos](https://github.com/Elwinmage/catalog-editor) e o cliente de
catálogo tratam as suas secções como quaisquer outras, depois de lhes serem declaradas.
Consulte [doc/consumers.md](../../doc/consumers.md).

As entradas são **apenas dados**: nem modelo 3D, nem textura. Uma árvore são alguns
números e cores, um objeto uma lista de caixas, cilindros, esferas e cones; o cartão
desenha-os ele próprio, no seu estilo, e uma secção inteira pesa alguns kilobytes.
Consulte [doc/format.md](../../doc/format.md).

## Estrutura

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

O nome de uma pasta é o identificador da entrada. Os identificadores são **estáveis**:
as vistas de casa referem-se a eles, pelo que uma entrada nunca é renomeada, apenas
removida.

## Árvores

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

- `shape`: `round` (uma copa de tufos de folhas: carvalho, bétula, árvores de fruto, um
  arbusto), `conical` (cones empilhados, que afunilam até abaixo: espruce, abeto),
  `columnar` (uma coluna de folhagem até ao chão, arredondada no topo: teixo, cipreste,
  tuia), `weeping` (uma cúpula baixa da qual pendem cortinas de ramos:
  salgueiro-chorão) ou `palm` (um tronco nu e um tufo de palmas: tamareira, coqueiro).
- As dimensões estão em metros, para uma árvore com a altura (`height`) predefinida; o
  cartão redimensiona toda a árvore para a altura escolhida ao colocá-la, entre `min` e
  `max`.
- `seasons`: até quatro representações. `summer` é obrigatória; uma estação em falta é
  desenhada como o verão (suficiente para a maioria das perenes). Cada uma indica a cor
  da folhagem (`foliage`), a sua densidade (`density`: 1 preenche a copa, 0 deixa os
  ramos nus) e, opcionalmente, flores (`flowers`), frutos (`fruits`) e folhas ou pétalas
  caídas (`fallen`), cada um com uma cor e uma quantidade. O cartão faz a transição de
  uma estação para a seguinte.
- `varieties`: as cores em que uma árvore existe, escolhidas ao plantá-la: cada uma tem
  um `id`, um `name` e a cor das suas flores (`flowers`) e/ou dos seus frutos (`fruits`)
  (uma maçã vermelha, amarela ou verde). Sem escolha, aplicam-se as cores de `seasons`.
- `evergreen`: mantém a folhagem no inverno. Uma árvore de folha caduca deve indicar as
  suas quatro estações.
- `keywords`: palavras que designam a árvore num projeto do Sweet Home 3D, para que uma
  planta do projeto seja desenhada com ela.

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

- Um objeto assenta no chão, **centrado na sua área de implantação**, com a frente
  virada para +z; x é a largura, y a altura, z a profundidade, em metros.
- `parts`: `box`, `cylinder`, `sphere` ou `cone`, cada uma com as suas três dimensões, a
  posição do seu centro (`x`, `z`), a elevação (`elevation`) da sua base e rotações
  opcionais (`yaw`, `pitch`, `roll`, em graus).
- `tint`: a peça toma a cor escolhida para o objeto ao colocá-lo (a cor de um móvel do
  projeto, por exemplo).
- O tamanho de um objeto é o das suas peças; não é escrito duas vezes.

## Peixes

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

- O cartão desenha ele próprio o peixe, visto sobretudo de cima: as dimensões de `body`
  são frações do comprimento `length` (em metros, do focinho à cauda).
- `varieties`: a cor do corpo (`base`), opcionalmente dos flancos (`belly`) e das
  barbatanas, escamas metálicas (`metallic`) e manchas (`patches`: cor, parte do dorso
  coberta, tamanho, local). Cada peixe de um lago recebe um padrão próprio a partir da
  sua variedade; um lago também pode indicar cores próprias.
- `swim`: velocidade de cruzeiro, profundidade mantida em água quente, natação em
  cardume.

## Caminhos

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

- Um caminho é assente ao longo de um eixo e tem `width` metros de largura; `draft` é a
  cor com que é traçado na camada sobreposta do editor.
- `kind: surface` é uma faixa contínua. A sua textura é pintada apenas a partir de
  números -- cor de base, `grain`, `speckles` (grãos coloridos; `stretch` transforma um
  seixo numa lasca de casca ou num fragmento de ardósia), `joints` (as peças de uma
  superfície assente: blocos de pavimento, lajes, ripas) e `wheels` (dois sulcos
  marcados num caminho de erva) --, de modo que uma superfície acrescentada aqui não
  precisa de uma única linha de código no cartão.
- `kind: module` coloca elementos uns a seguir aos outros, deixando ver o chão entre
  eles: `shapes` (`round`, `half-moon`, `slab`, `oval`, `stone`), `size` ao comprido e
  depois de través, `thickness`, `gap` e as cores `colors` de onde são tirados. `vary`
  indica quanto diferem uns dos outros, para que não haja dois exatamente iguais.
- Pedras de passagem, travessas de jardim e rodelas de tronco são a mesma família
  `module` com outros números: uma travessa é uma `slab` comprida, uma rodela de tronco
  um `round` espesso.

## Terraços, muros, capeamentos e vedações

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

Estas secções partilham uma mesma `surface`: a textura pintada da `surface` de um
caminho, sem os sulcos das rodas, e com `vary` nos seus `joints` para peças de
comprimento desigual (as pedras de um muro de alvenaria de pedra em fiadas). Com
`"pattern": "irregular"` as juntas deixam de ter fiadas: pedras de formas e tamanhos
desiguais encaixadas umas nas outras, algumas noutros tons (`tints`), cada uma abaulada
segundo o seu `relief` (um muro de pedras tal como vêm, um pavimento irregular). `draft`
é a cor da entrada na camada sobreposta do editor.

- Um **terraço** (`terraces`) é assente em plano sobre o contorno que o utilizador
  desenha, com o terreno nivelado por baixo: `thickness` é quanto sobressai desse
  terreno, e as fiadas da `surface` correm de través em relação ao sentido de
  assentamento que o utilizador lhe dá, pelo que as ripas de um deck seguem esse
  sentido.
- Um **muro** (`walls`) é o paramento de um murete ou de um muro de suporte. A `surface`
  vê-se nas suas faces verticais, sendo cada fila uma fiada: `cell` indica primeiro a
  altura de uma pedra e depois o seu comprimento. `coping` remata-o (`color`, `height`,
  `overhang`).
- Um **capeamento** (`copings`) é aquilo com que o utilizador remata um muro em vez do
  remate do seu paramento, ou sobre um paramento que não o tem: `surface`, `height`
  acima do topo do muro, `overhang` de cada lado e `drop`, quanto as suas abas descem
  sobre as faces (uma chapa dobrada). Uma fila da sua `surface` corre ao longo do muro:
  `cell` indica primeiro a profundidade de uma fila de través ao muro -- maior do que a
  largura do capeamento para uma única peça de través, um tijolo ao cutelo ou uma laje
  --, depois o comprimento de uma peça ao longo do muro. Não tem `draft`: não é traçado
  na camada sobreposta.
- Uma **vedação** (`fences`) é um tipo de vedação, um por lado de uma propriedade:
  `height` (a habitual e os limites propostos), `thickness` (0 para uma lâmina),
  `surface` e `posts` (`color`, `spacing`, `size`). `open` torna-a vazada -- `pattern`
  `mesh` (rede de arame em losangos), `grid` (painel eletrossoldado) ou `bars` (barras
  entre duas travessas), `pitch` entre dois arames e `fill`, a parte da lâmina que
  cobrem -- e `foliage` faz dela uma sebe, de topo irregular. As cores `draft` das
  vedações são todas diferentes: distinguem os lados de uma vedação enquanto é editada.

## Imagens

`scripts/render_previews.py` desenha `image.webp` e `thumb.webp` a partir do descritor,
com a mesma leitura do formato que o cartão: a imagem de uma árvore mostra as suas
quatro estações (primavera, verão / outono, inverno), a de um peixe todas as variedades,
vistas de cima, e a de um caminho um troço visto na vertical, à sua escala real. Um
terraço é um quadrado visto de cima, um muro um troço visto de frente com o seu
capeamento, e uma vedação um troço à sua altura habitual, com os seus postes. Uma
fotografia ou um desenho seu pode substituí-las.

## Conteúdo do catálogo

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Árvores</b> (114)</summary>

|  | Árvore | Nome botânico | Forma | Folhagem | Altura | Estações |
|---|---|---|---|---|---|---|
| <img src="../../trees/items/actinidia-arguta/thumb.webp" width="48" alt=""> | Hardy kiwi<br>`actinidia-arguta` | <i>Actinidia arguta 'Issai'</i> | arredondada | caduca | 5 m (2.25-8) | 4 estações |
| <img src="../../trees/items/agapanthus-columba/thumb.webp" width="48" alt=""> | Blue agapanthus<br>`agapanthus-columba` | <i>Agapanthus 'Columba'</i> | colunar | caduca | 0.7 m (0.32-1.12) | 4 estações |
| <img src="../../trees/items/agapanthus-glacier-stream/thumb.webp" width="48" alt=""> | White agapanthus<br>`agapanthus-glacier-stream` | <i>Agapanthus 'Glacier Stream'</i> | colunar | caduca | 0.9 m (0.41-1.44) | 4 estações |
| <img src="../../trees/items/allium-neapolitanum/thumb.webp" width="48" alt=""> | Naples garlic<br>`allium-neapolitanum` | <i>Allium neapolitanum</i> | arredondada | caduca | 0.4 m (0.18-0.64) | 4 estações |
| <img src="../../trees/items/allium-schoenoprasum-corsican-white/thumb.webp" width="48" alt=""> | Chives 'Corsican White'<br>`allium-schoenoprasum-corsican-white` | <i>Allium schoenoprasum 'Corsican White'</i> | arredondada | caduca | 0.3 m (0.14-0.48) | 4 estações |
| <img src="../../trees/items/althaea-officinalis/thumb.webp" width="48" alt=""> | Marshmallow<br>`althaea-officinalis` | <i>Althaea officinalis</i> | arredondada | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/amelanchier-ovalis/thumb.webp" width="48" alt=""> | Snowy mespilus<br>`amelanchier-ovalis` | <i>Amelanchier ovalis</i> | arredondada | caduca | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/apple-tree/thumb.webp" width="48" alt=""> | Macieira<br>`apple-tree` | <i>Malus domestica</i> | arredondada | caduca | 5 m (2.5-9) | 4 estações |
| <img src="../../trees/items/apricot-tree/thumb.webp" width="48" alt=""> | Damasqueiro<br>`apricot-tree` | <i>Prunus armeniaca</i> | arredondada | caduca | 4.5 m (2-8) | 4 estações |
| <img src="../../trees/items/artemisia-abrotanum/thumb.webp" width="48" alt=""> | Southernwood<br>`artemisia-abrotanum` | <i>Artemisia abrotanum</i> | arredondada | perene | 1 m (0.45-1.6) | 4 estações |
| <img src="../../trees/items/aubrieta-mesange-bleue/thumb.webp" width="48" alt=""> | Aubretia 'Mésange Bleue'<br>`aubrieta-mesange-bleue` | <i>Aubrieta 'Mésange Bleue'</i> | arredondada | perene | 0.15 m (0.1-0.24) | 4 estações |
| <img src="../../trees/items/ballota-pseudodictamnus/thumb.webp" width="48" alt=""> | False dittany<br>`ballota-pseudodictamnus` | <i>Ballota pseudodictamnus</i> | arredondada | perene | 0.6 m (0.27-0.96) | 4 estações |
| <img src="../../trees/items/brassica-oleracea-daubenton/thumb.webp" width="48" alt=""> | Perennial kale<br>`brassica-oleracea-daubenton` | <i>Brassica oleracea var. ramosa</i> | colunar | perene | 0.9 m (0.41-1.44) | 4 estações |
| <img src="../../trees/items/buddleja-davidii-nanho-blue/thumb.webp" width="48" alt=""> | Butterfly bush 'Nanho Blue'<br>`buddleja-davidii-nanho-blue` | <i>Buddleja davidii 'Nanho Blue'</i> | arredondada | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/buddleja-lochinch/thumb.webp" width="48" alt=""> | Butterfly bush 'Lochinch'<br>`buddleja-lochinch` | <i>Buddleja x fallowiana 'Lochinch'</i> | arredondada | caduca | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/campanula-portenschlagiana/thumb.webp" width="48" alt=""> | Dalmatian bellflower<br>`campanula-portenschlagiana` | <i>Campanula portenschlagiana</i> | arredondada | caduca | 0.15 m (0.1-0.24) | 4 estações |
| <img src="../../trees/items/canary-palm/thumb.webp" width="48" alt=""> | Palmeira-das-canárias<br>`canary-palm` | <i>Phoenix canariensis</i> | palmeira | perene | 9 m (3-20) | 4 estações |
| <img src="../../trees/items/cephalaria-gigantea/thumb.webp" width="48" alt=""> | Giant scabious<br>`cephalaria-gigantea` | <i>Cephalaria gigantea</i> | colunar | caduca | 2 m (0.9-3.2) | 4 estações |
| <img src="../../trees/items/cerastium-tomentosum/thumb.webp" width="48" alt=""> | Snow-in-summer<br>`cerastium-tomentosum` | <i>Cerastium tomentosum</i> | arredondada | perene | 0.15 m (0.1-0.24) | 4 estações |
| <img src="../../trees/items/cherry-tree/thumb.webp" width="48" alt=""> | Cerejeira<br>`cherry-tree` | <i>Prunus avium</i> | arredondada | caduca | 7 m (3-15) | 4 estações |
| <img src="../../trees/items/chimonanthus-praecox/thumb.webp" width="48" alt=""> | Wintersweet<br>`chimonanthus-praecox` | <i>Chimonanthus praecox</i> | arredondada | caduca | 2.5 m (1.12-4) | 4 estações |
| <img src="../../trees/items/coconut-palm/thumb.webp" width="48" alt=""> | Coqueiro<br>`coconut-palm` | <i>Cocos nucifera</i> | palmeira | perene | 13 m (4-28) | 4 estações |
| <img src="../../trees/items/corylus-maxima-purpurea/thumb.webp" width="48" alt=""> | Purple filbert<br>`corylus-maxima-purpurea` | <i>Corylus maxima 'Purpurea'</i> | colunar | caduca | 5 m (2.25-8) | 4 estações |
| <img src="../../trees/items/cotoneaster-lacteus/thumb.webp" width="48" alt=""> | Milkflower cotoneaster<br>`cotoneaster-lacteus` | <i>Cotoneaster lacteus</i> | arredondada | perene | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/cynara-scolymus/thumb.webp" width="48" alt=""> | Globe artichoke<br>`cynara-scolymus` | <i>Cynara scolymus</i> | arredondada | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/date-palm/thumb.webp" width="48" alt=""> | Tamareira<br>`date-palm` | <i>Phoenix dactylifera</i> | palmeira | perene | 12 m (4-25) | 4 estações |
| <img src="../../trees/items/diospyros-kaki/thumb.webp" width="48" alt=""> | Persimmon<br>`diospyros-kaki` | <i>Diospyros kaki 'Nikita's Gift'</i> | arredondada | caduca | 5 m (2.25-8) | 4 estações |
| <img src="../../trees/items/dryopteris-filix-mas/thumb.webp" width="48" alt=""> | Male fern<br>`dryopteris-filix-mas` | <i>Dryopteris filix-mas</i> | colunar | caduca | 1 m (0.45-1.6) | 4 estações |
| <img src="../../trees/items/elaeagnus-ebbingei/thumb.webp" width="48" alt=""> | Ebbing's silverberry<br>`elaeagnus-ebbingei` | <i>Elaeagnus x ebbingei</i> | arredondada | perene | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/elder/thumb.webp" width="48" alt=""> | Sabugueiro-negro<br>`elder` | <i>Sambucus nigra</i> | arredondada | caduca | 4 m (2-7) | 4 estações |
| <img src="../../trees/items/erigeron-karvinskianus/thumb.webp" width="48" alt=""> | Mexican fleabane<br>`erigeron-karvinskianus` | <i>Erigeron karvinskianus</i> | arredondada | caduca | 0.2 m (0.1-0.32) | 4 estações |
| <img src="../../trees/items/erysimum-bowles-mauve/thumb.webp" width="48" alt=""> | Perennial wallflower 'Bowles Mauve'<br>`erysimum-bowles-mauve` | <i>Erysimum 'Bowles Mauve'</i> | arredondada | perene | 0.9 m (0.41-1.44) | 4 estações |
| <img src="../../trees/items/eucalyptus/thumb.webp" width="48" alt=""> | Eucalipto<br>`eucalyptus` | <i>Eucalyptus globulus</i> | arredondada | perene | 14 m (6-30) | verão |
| <img src="../../trees/items/foeniculum-vulgare/thumb.webp" width="48" alt=""> | Fennel<br>`foeniculum-vulgare` | <i>Foeniculum vulgare</i> | colunar | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/fuchsia-regia-reitzii/thumb.webp" width="48" alt=""> | Hardy climbing fuchsia<br>`fuchsia-regia-reitzii` | <i>Fuchsia regia subsp. reitzii</i> | arredondada | caduca | 1.25 m (0.56-2) | 4 estações |
| <img src="../../trees/items/gaura-lindheimeri-blanche/thumb.webp" width="48" alt=""> | White gaura 'Blanche'<br>`gaura-lindheimeri-blanche` | <i>Gaura lindheimeri 'Blanche'</i> | colunar | caduca | 1.2 m (0.54-1.92) | 4 estações |
| <img src="../../trees/items/gaura-lindheimeri-brise-fraiche/thumb.webp" width="48" alt=""> | White gaura 'Brise Fraîche'<br>`gaura-lindheimeri-brise-fraiche` | <i>Gaura lindheimeri 'Brise Fraîche'</i> | colunar | caduca | 0.9 m (0.41-1.44) | 4 estações |
| <img src="../../trees/items/geranium-macrorrhizum-spessart/thumb.webp" width="48" alt=""> | Bigroot geranium 'Spessart'<br>`geranium-macrorrhizum-spessart` | <i>Geranium macrorrhizum 'Spessart'</i> | arredondada | perene | 0.3 m (0.14-0.48) | 4 estações |
| <img src="../../trees/items/helichrysum-italicum/thumb.webp" width="48" alt=""> | Curry plant<br>`helichrysum-italicum` | <i>Helichrysum italicum 'Miel & Curry'</i> | arredondada | perene | 0.5 m (0.23-0.8) | 4 estações |
| <img src="../../trees/items/helleborus-foetidus/thumb.webp" width="48" alt=""> | Stinking hellebore<br>`helleborus-foetidus` | <i>Helleborus foetidus</i> | colunar | perene | 0.8 m (0.36-1.28) | 4 estações |
| <img src="../../trees/items/hemerocallis-citrina/thumb.webp" width="48" alt=""> | Citron daylily<br>`hemerocallis-citrina` | <i>Hemerocallis citrina</i> | arredondada | caduca | 0.9 m (0.41-1.44) | 4 estações |
| <img src="../../trees/items/hemerocallis-gentle-shepherd/thumb.webp" width="48" alt=""> | Daylily 'Gentle Shepherd'<br>`hemerocallis-gentle-shepherd` | <i>Hemerocallis 'Gentle Shepherd'</i> | colunar | caduca | 0.8 m (0.36-1.28) | 4 estações |
| <img src="../../trees/items/hemerocallis-white-temptation/thumb.webp" width="48" alt=""> | Daylily 'White Temptation'<br>`hemerocallis-white-temptation` | <i>Hemerocallis 'White Temptation'</i> | colunar | caduca | 0.8 m (0.36-1.28) | 4 estações |
| <img src="../../trees/items/hyssopus-officinalis/thumb.webp" width="48" alt=""> | Hyssop<br>`hyssopus-officinalis` | <i>Hyssopus officinalis</i> | arredondada | caduca | 0.6 m (0.27-0.96) | 4 estações |
| <img src="../../trees/items/japanese-cherry/thumb.webp" width="48" alt=""> | Cerejeira-do-japão<br>`japanese-cherry` | <i>Prunus serrulata</i> | arredondada | caduca | 6 m (3-10) | 4 estações |
| <img src="../../trees/items/judas-tree/thumb.webp" width="48" alt=""> | Olaia<br>`judas-tree` | <i>Cercis siliquastrum</i> | arredondada | caduca | 6 m (3-10) | 4 estações |
| <img src="../../trees/items/knautia-macedonica-mars-midget/thumb.webp" width="48" alt=""> | Macedonian scabious<br>`knautia-macedonica-mars-midget` | <i>Knautia macedonica 'Mars Midget'</i> | colunar | perene | 0.7 m (0.32-1.12) | 4 estações |
| <img src="../../trees/items/levisticum-officinale/thumb.webp" width="48" alt=""> | Lovage<br>`levisticum-officinale` | <i>Levisticum officinale</i> | colunar | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/leycesteria-formosa/thumb.webp" width="48" alt=""> | Pheasant berry<br>`leycesteria-formosa` | <i>Leycesteria formosa</i> | arredondada | caduca | 2 m (0.9-3.2) | 4 estações |
| <img src="../../trees/items/ligustrum-obtusifolium-ilvomassi/thumb.webp" width="48" alt=""> | Border privet 'Ilvomassi'<br>`ligustrum-obtusifolium-ilvomassi` | <i>Ligustrum obtusifolium 'Ilvomassi'</i> | arredondada | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/ligustrum-vulgare/thumb.webp" width="48" alt=""> | Wild privet<br>`ligustrum-vulgare` | <i>Ligustrum vulgare</i> | arredondada | caduca | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/lonicera-fragrantissima/thumb.webp" width="48" alt=""> | Winter honeysuckle<br>`lonicera-fragrantissima` | <i>Lonicera fragrantissima</i> | arredondada | caduca | 2.5 m (1.12-4) | 4 estações |
| <img src="../../trees/items/lonicera-kamtschatica/thumb.webp" width="48" alt=""> | Honeyberry<br>`lonicera-kamtschatica` | <i>Lonicera kamtschatica</i> | arredondada | caduca | 1.3 m (0.59-2.08) | 4 estações |
| <img src="../../trees/items/lotus/thumb.webp" width="48" alt=""> | Lótus<br>`lotus` | <i>Nelumbo nucifera</i> | emergente | caduca | 1.1 m (0.5-2) | 4 estações |
| <img src="../../trees/items/melissa-officinalis/thumb.webp" width="48" alt=""> | Lemon balm<br>`melissa-officinalis` | <i>Melissa officinalis</i> | arredondada | caduca | 0.8 m (0.36-1.28) | 4 estações |
| <img src="../../trees/items/miscanthus-sinensis-zebrinus/thumb.webp" width="48" alt=""> | Zebra grass<br>`miscanthus-sinensis-zebrinus` | <i>Miscanthus sinensis 'Zebrinus'</i> | colunar | caduca | 1.6 m (0.72-2.56) | 4 estações |
| <img src="../../trees/items/monarda-beauty-of-cobham/thumb.webp" width="48" alt=""> | Bergamot 'Beauty of Cobham'<br>`monarda-beauty-of-cobham` | <i>Monarda fistulosa 'Beauty of Cobham'</i> | colunar | caduca | 0.9 m (0.41-1.44) | 4 estações |
| <img src="../../trees/items/monarda-gardenview-scarlet/thumb.webp" width="48" alt=""> | Bergamot 'Gardenview Scarlet'<br>`monarda-gardenview-scarlet` | <i>Monarda fistulosa 'Gardenview Scarlet'</i> | arredondada | caduca | 0.8 m (0.36-1.28) | 4 estações |
| <img src="../../trees/items/musa-basjoo/thumb.webp" width="48" alt=""> | Japanese banana<br>`musa-basjoo` | <i>Musa basjoo 'Dajiao'</i> | palmeira | perene | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/myrtus-communis/thumb.webp" width="48" alt=""> | Common myrtle<br>`myrtus-communis` | <i>Myrtus communis</i> | arredondada | perene | 2 m (0.9-3.2) | 4 estações |
| <img src="../../trees/items/myrtus-communis-variegata/thumb.webp" width="48" alt=""> | Variegated myrtle<br>`myrtus-communis-variegata` | <i>Myrtus communis 'Variegata'</i> | arredondada | perene | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/nepeta-subsessilis/thumb.webp" width="48" alt=""> | Japanese catmint<br>`nepeta-subsessilis` | <i>Nepeta subsessilis</i> | colunar | caduca | 1.2 m (0.54-1.92) | 4 estações |
| <img src="../../trees/items/norway-spruce/thumb.webp" width="48" alt=""> | Espruce<br>`norway-spruce` | <i>Picea abies</i> | cónica | perene | 14 m (4-35) | 4 estações |
| <img src="../../trees/items/oak/thumb.webp" width="48" alt=""> | Carvalho<br>`oak` | <i>Quercus robur</i> | arredondada | caduca | 9 m (4-25) | 4 estações |
| <img src="../../trees/items/oleander/thumb.webp" width="48" alt=""> | Loendro<br>`oleander` | <i>Nerium oleander</i> | arredondada | perene | 3 m (1-6) | 4 estações |
| <img src="../../trees/items/olive/thumb.webp" width="48" alt=""> | Oliveira<br>`olive` | <i>Olea europaea</i> | arredondada | perene | 5 m (2-12) | 4 estações |
| <img src="../../trees/items/origanum-vulgare/thumb.webp" width="48" alt=""> | Oregano<br>`origanum-vulgare` | <i>Origanum vulgare</i> | arredondada | caduca | 0.4 m (0.18-0.64) | 4 estações |
| <img src="../../trees/items/osmanthus-burkwoodii/thumb.webp" width="48" alt=""> | Burkwood osmanthus<br>`osmanthus-burkwoodii` | <i>Osmanthus x burkwoodii</i> | arredondada | perene | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/panicum-virgatum-cloud-nine/thumb.webp" width="48" alt=""> | Switch grass 'Cloud Nine'<br>`panicum-virgatum-cloud-nine` | <i>Panicum virgatum 'Cloud Nine'</i> | colunar | caduca | 2 m (0.9-3.2) | 4 estações |
| <img src="../../trees/items/panicum-virgatum-dallas-blues/thumb.webp" width="48" alt=""> | Switch grass 'Dallas Blues'<br>`panicum-virgatum-dallas-blues` | <i>Panicum virgatum 'Dallas Blues'</i> | colunar | caduca | 1.7 m (0.77-2.72) | 4 estações |
| <img src="../../trees/items/pear-tree/thumb.webp" width="48" alt=""> | Pereira<br>`pear-tree` | <i>Pyrus communis</i> | arredondada | caduca | 6 m (3-12) | 4 estações |
| <img src="../../trees/items/philadelphus-coronarius/thumb.webp" width="48" alt=""> | Sweet mock orange<br>`philadelphus-coronarius` | <i>Philadelphus coronarius</i> | arredondada | caduca | 2.5 m (1.12-4) | 4 estações |
| <img src="../../trees/items/philadelphus-pearls-of-perfume/thumb.webp" width="48" alt=""> | Mock orange 'Pearls of Perfume'<br>`philadelphus-pearls-of-perfume` | <i>Philadelphus 'Pearls of Perfume'</i> | colunar | caduca | 1.2 m (0.54-1.92) | 4 estações |
| <img src="../../trees/items/phlomis-russeliana/thumb.webp" width="48" alt=""> | Turkish sage<br>`phlomis-russeliana` | <i>Phlomis russeliana</i> | arredondada | caduca | 0.9 m (0.41-1.44) | 4 estações |
| <img src="../../trees/items/pine/thumb.webp" width="48" alt=""> | Pinheiro silvestre<br>`pine` | <i>Pinus sylvestris</i> | arredondada | perene | 10 m (3-25) | 4 estações |
| <img src="../../trees/items/pistacia-lentiscus/thumb.webp" width="48" alt=""> | Mastic tree<br>`pistacia-lentiscus` | <i>Pistacia lentiscus</i> | arredondada | perene | 2 m (0.9-3.2) | 4 estações |
| <img src="../../trees/items/pittosporum-heterophyllum/thumb.webp" width="48" alt=""> | Chinese pittosporum<br>`pittosporum-heterophyllum` | <i>Pittosporum heterophyllum</i> | arredondada | perene | 2.5 m (1.12-4) | 4 estações |
| <img src="../../trees/items/prunus-cerasifera-pissardii/thumb.webp" width="48" alt=""> | Purple-leaf plum<br>`prunus-cerasifera-pissardii` | <i>Prunus cerasifera 'Pissardii'</i> | arredondada | caduca | 7 m (3.15-11.2) | 4 estações |
| <img src="../../trees/items/prunus-domestica-mirabelle/thumb.webp" width="48" alt=""> | Mirabelle plum<br>`prunus-domestica-mirabelle` | <i>Prunus domestica 'Mirabelle de Nancy'</i> | arredondada | caduca | 6 m (2.7-9.6) | 4 estações |
| <img src="../../trees/items/prunus-laurocerasus-otto-luyken/thumb.webp" width="48" alt=""> | Cherry laurel 'Otto Luyken'<br>`prunus-laurocerasus-otto-luyken` | <i>Prunus laurocerasus 'Otto Luyken'</i> | arredondada | perene | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/rheum-rhabarbarum-victoria/thumb.webp" width="48" alt=""> | Rhubarb 'Victoria'<br>`rheum-rhabarbarum-victoria` | <i>Rheum rhabarbarum 'Victoria'</i> | arredondada | caduca | 0.6 m (0.27-0.96) | 4 estações |
| <img src="../../trees/items/ribes-nigrum/thumb.webp" width="48" alt=""> | Blackcurrant<br>`ribes-nigrum` | <i>Ribes nigrum</i> | arredondada | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/ribes-rubrum/thumb.webp" width="48" alt=""> | Redcurrant<br>`ribes-rubrum` | <i>Ribes rubrum</i> | arredondada | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/ribes-uva-crispa/thumb.webp" width="48" alt=""> | Gooseberry<br>`ribes-uva-crispa` | <i>Ribes uva-crispa</i> | arredondada | caduca | 1 m (0.45-1.6) | 4 estações |
| <img src="../../trees/items/rosa-canina/thumb.webp" width="48" alt=""> | Dog rose<br>`rosa-canina` | <i>Rosa canina</i> | arredondada | caduca | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/rosa-damascena-trigintipetala/thumb.webp" width="48" alt=""> | Damask rose<br>`rosa-damascena-trigintipetala` | <i>Rosa x damascena 'Trigintipetala'</i> | arredondada | caduca | 1.8 m (0.81-2.88) | 4 estações |
| <img src="../../trees/items/rosa-rugosa-roseraie-de-lhay/thumb.webp" width="48" alt=""> | Rugosa rose 'Roseraie de l'Hay'<br>`rosa-rugosa-roseraie-de-lhay` | <i>Rosa rugosa 'Roseraie de l'Hay'</i> | arredondada | caduca | 2 m (0.9-3.2) | 4 estações |
| <img src="../../trees/items/rosmarinus-prostratus/thumb.webp" width="48" alt=""> | Creeping rosemary<br>`rosmarinus-prostratus` | <i>Rosmarinus officinalis 'Prostratus'</i> | arredondada | perene | 0.6 m (0.27-0.96) | 4 estações |
| <img src="../../trees/items/rumex-acetosa/thumb.webp" width="48" alt=""> | Common sorrel<br>`rumex-acetosa` | <i>Rumex acetosa</i> | arredondada | caduca | 0.3 m (0.14-0.48) | 4 estações |
| <img src="../../trees/items/rumex-sanguineus/thumb.webp" width="48" alt=""> | Bloody dock<br>`rumex-sanguineus` | <i>Rumex sanguineus</i> | arredondada | caduca | 0.4 m (0.18-0.64) | 4 estações |
| <img src="../../trees/items/salvia-amethyst-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Amethyst Lips'<br>`salvia-amethyst-lips` | <i>Salvia microphylla 'Amethyst Lips'</i> | arredondada | caduca | 0.9 m (0.41-1.44) | 4 estações |
| <img src="../../trees/items/salvia-bordeaux/thumb.webp" width="48" alt=""> | Shrubby sage 'Bordeaux'<br>`salvia-bordeaux` | <i>Salvia microphylla 'Bordeaux'</i> | colunar | caduca | 1 m (0.45-1.6) | 4 estações |
| <img src="../../trees/items/salvia-hot-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Hot Lips'<br>`salvia-hot-lips` | <i>Salvia microphylla 'Hot Lips'</i> | arredondada | caduca | 0.9 m (0.41-1.44) | 4 estações |
| <img src="../../trees/items/salvia-la-siesta/thumb.webp" width="48" alt=""> | Shrubby sage 'La Siesta'<br>`salvia-la-siesta` | <i>Salvia microphylla 'La Siesta'</i> | arredondada | caduca | 0.7 m (0.32-1.12) | 4 estações |
| <img src="../../trees/items/salvia-officinalis-purpurascens/thumb.webp" width="48" alt=""> | Purple sage<br>`salvia-officinalis-purpurascens` | <i>Salvia officinalis 'Purpurascens'</i> | arredondada | perene | 0.5 m (0.23-0.8) | 4 estações |
| <img src="../../trees/items/salvia-sclarea/thumb.webp" width="48" alt=""> | Clary sage<br>`salvia-sclarea` | <i>Salvia sclarea</i> | colunar | caduca | 1 m (0.45-1.6) | 4 estações |
| <img src="../../trees/items/salvia-spathacea/thumb.webp" width="48" alt=""> | Hummingbird sage<br>`salvia-spathacea` | <i>Salvia spathacea</i> | arredondada | caduca | 0.7 m (0.32-1.12) | 4 estações |
| <img src="../../trees/items/sambucus-nigra-black-lace/thumb.webp" width="48" alt=""> | Black elder 'Black Lace'<br>`sambucus-nigra-black-lace` | <i>Sambucus nigra 'Black Lace'</i> | arredondada | caduca | 2.5 m (1.12-4) | 4 estações |
| <img src="../../trees/items/silver-fir/thumb.webp" width="48" alt=""> | Abeto-prateado<br>`silver-fir` | <i>Abies alba</i> | cónica | perene | 16 m (4-40) | 4 estações |
| <img src="../../trees/items/stipa-gigantea/thumb.webp" width="48" alt=""> | Giant feather grass<br>`stipa-gigantea` | <i>Stipa gigantea</i> | colunar | perene | 2 m (0.9-3.2) | 4 estações |
| <img src="../../trees/items/stone-pine/thumb.webp" width="48" alt=""> | Pinheiro-manso<br>`stone-pine` | <i>Pinus pinea</i> | arredondada | perene | 12 m (4-25) | 4 estações |
| <img src="../../trees/items/syringa-microphylla-superba/thumb.webp" width="48" alt=""> | Littleleaf lilac<br>`syringa-microphylla-superba` | <i>Syringa microphylla 'Superba'</i> | arredondada | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/syringa-vulgaris/thumb.webp" width="48" alt=""> | Common lilac<br>`syringa-vulgaris` | <i>Syringa vulgaris</i> | arredondada | caduca | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/verbascum-olympicum/thumb.webp" width="48" alt=""> | Olympian mullein<br>`verbascum-olympicum` | <i>Verbascum olympicum</i> | colunar | perene | 1.8 m (0.81-2.88) | 4 estações |
| <img src="../../trees/items/verbascum-phlomoides-spica/thumb.webp" width="48" alt=""> | Orange mullein 'Spica'<br>`verbascum-phlomoides-spica` | <i>Verbascum phlomoides 'Spica'</i> | colunar | caduca | 1.5 m (0.68-2.4) | 4 estações |
| <img src="../../trees/items/viburnum-rhytidophyllum/thumb.webp" width="48" alt=""> | Leatherleaf viburnum<br>`viburnum-rhytidophyllum` | <i>Viburnum rhytidophyllum</i> | arredondada | perene | 3.5 m (1.57-5.6) | 4 estações |
| <img src="../../trees/items/viburnum-tinus/thumb.webp" width="48" alt=""> | Laurustinus<br>`viburnum-tinus` | <i>Viburnum tinus</i> | arredondada | perene | 2.5 m (1.12-4) | 4 estações |
| <img src="../../trees/items/vinca-major/thumb.webp" width="48" alt=""> | Greater periwinkle<br>`vinca-major` | <i>Vinca major</i> | arredondada | perene | 0.3 m (0.14-0.48) | 4 estações |
| <img src="../../trees/items/vinca-minor/thumb.webp" width="48" alt=""> | Lesser periwinkle<br>`vinca-minor` | <i>Vinca minor</i> | arredondada | perene | 0.25 m (0.11-0.4) | 4 estações |
| <img src="../../trees/items/vitex-agnus-castus/thumb.webp" width="48" alt=""> | Chaste tree<br>`vitex-agnus-castus` | <i>Vitex agnus-castus</i> | arredondada | caduca | 3 m (1.35-4.8) | 4 estações |
| <img src="../../trees/items/vitis-vinifera/thumb.webp" width="48" alt=""> | Grapevine<br>`vitis-vinifera` | <i>Vitis vinifera</i> | colunar | caduca | 5 m (2.25-8) | 4 estações |
| <img src="../../trees/items/water-lily/thumb.webp" width="48" alt=""> | Nenúfar<br>`water-lily` | <i>Nymphaea</i> | flutuante | caduca | 0.15 m (0.08-0.3) | 4 estações |
| <img src="../../trees/items/weeping-willow/thumb.webp" width="48" alt=""> | Salgueiro-chorão<br>`weeping-willow` | <i>Salix babylonica</i> | chorão | caduca | 10 m (5-18) | 4 estações |
| <img src="../../trees/items/yew/thumb.webp" width="48" alt=""> | Teixo<br>`yew` | <i>Taxus baccata</i> | colunar | perene | 6 m (1.5-15) | 4 estações |

</details>

<details>
<summary><b>Objetos</b> (114)</summary>

|  | Id | Objeto | Categoria | Largura x profundidade x altura | Peças |
|---|---|---|---|---|---|
| <img src="../../objects/items/sideboard/thumb.webp" width="48" alt=""> | `sideboard` | Aparador baixo | arrumação | 1.6 x 0.48 x 0.8 m | 13 |
| <img src="../../objects/items/kitchen-tall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-tall-cabinet` | Coluna de cozinha | arrumação | 0.6 x 0.61 x 2.15 m | 6 |
| <img src="../../objects/items/chest-of-drawers/thumb.webp" width="48" alt=""> | `chest-of-drawers` | Cómoda de gavetas | arrumação | 0.9 x 0.48 x 0.85 m | 11 |
| <img src="../../objects/items/bookcase/thumb.webp" width="48" alt=""> | `bookcase` | Estante de livros | arrumação | 0.8 x 0.32 x 2 m | 18 |
| <img src="../../objects/items/kitchen-island/thumb.webp" width="48" alt=""> | `kitchen-island` | Ilha de cozinha | arrumação | 2 x 1 x 0.94 m | 9 |
| <img src="../../objects/items/bedside-table/thumb.webp" width="48" alt=""> | `bedside-table` | Mesa de cabeceira | arrumação | 0.45 x 0.43 x 0.54 m | 9 |
| <img src="../../objects/items/kitchen-wall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-wall-cabinet` | Móvel alto de cozinha | arrumação | 0.6 x 0.38 x 2.15 m | 5 |
| <img src="../../objects/items/kitchen-base-cabinet/thumb.webp" width="48" alt=""> | `kitchen-base-cabinet` | Móvel baixo de cozinha | arrumação | 0.6 x 0.62 x 0.9 m | 9 |
| <img src="../../objects/items/tv-stand/thumb.webp" width="48" alt=""> | `tv-stand` | Móvel de TV | arrumação | 1.6 x 0.41 x 0.46 m | 4 |
| <img src="../../objects/items/kitchen-sink-unit/thumb.webp" width="48" alt=""> | `kitchen-sink-unit` | Móvel lava-loiça | arrumação | 1.2 x 0.62 x 1.16 m | 11 |
| <img src="../../objects/items/wall-shelf/thumb.webp" width="48" alt=""> | `wall-shelf` | Prateleira de parede | arrumação | 1 x 0.25 x 1.8 m | 6 |
| <img src="../../objects/items/wardrobe/thumb.webp" width="48" alt=""> | `wardrobe` | Roupeiro | arrumação | 1.2 x 0.6 x 2.1 m | 5 |
| <img src="../../objects/items/stool/thumb.webp" width="48" alt=""> | `stool` | Banco | assento | 0.34 x 0.34 x 0.46 m | 5 |
| <img src="../../objects/items/bench/thumb.webp" width="48" alt=""> | `bench` | Banco corrido | assento | 1.4 x 0.36 x 0.47 m | 5 |
| <img src="../../objects/items/bar-stool/thumb.webp" width="48" alt=""> | `bar-stool` | Banco de bar | assento | 0.42 x 0.42 x 0.76 m | 4 |
| <img src="../../objects/items/chair/thumb.webp" width="48" alt=""> | `chair` | Cadeira | assento | 0.42 x 0.42 x 0.9 m | 7 |
| <img src="../../objects/items/office-chair/thumb.webp" width="48" alt=""> | `office-chair` | Cadeira de escritório | assento | 0.64 x 0.64 x 1.1 m | 13 |
| <img src="../../objects/items/gaming-chair/thumb.webp" width="48" alt=""> | `gaming-chair` | Cadeira gamer | assento | 0.68 x 0.71 x 1.34 m | 18 |
| <img src="../../objects/items/armchair/thumb.webp" width="48" alt=""> | `armchair` | Poltrona | assento | 0.84 x 0.84 x 0.6 m | 5 |
| <img src="../../objects/items/sofa-2-seats/thumb.webp" width="48" alt=""> | `sofa-2-seats` | Sofá de 2 lugares | assento | 1.5 x 0.9 x 0.58 m | 7 |
| <img src="../../objects/items/sofa-3-seats/thumb.webp" width="48" alt=""> | `sofa-3-seats` | Sofá de 3 lugares | assento | 2.1 x 0.9 x 0.58 m | 8 |
| <img src="../../objects/items/double-bed/thumb.webp" width="48" alt=""> | `double-bed` | Cama de casal | cama | 1.66 x 2.1 x 0.9 m | 6 |
| <img src="../../objects/items/single-bed/thumb.webp" width="48" alt=""> | `single-bed` | Cama de solteiro | cama | 0.96 x 2.1 x 0.9 m | 5 |
| <img src="../../objects/items/blink-outdoor-4/thumb.webp" width="48" alt=""> | `blink-outdoor-4` | Blink Outdoor 4 | câmara | 0.07 x 0.09 x 0.07 m | 4 |
| <img src="../../objects/items/video-doorbell/thumb.webp" width="48" alt=""> | `video-doorbell` | Campainha com vídeo | câmara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/camera-bullet/thumb.webp" width="48" alt=""> | `camera-bullet` | Câmara bullet | câmara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/camera-dome/thumb.webp" width="48" alt=""> | `camera-dome` | Câmara dome | câmara | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/camera-pan-tilt/thumb.webp" width="48" alt=""> | `camera-pan-tilt` | Câmara motorizada de interior | câmara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/camera-fisheye/thumb.webp" width="48" alt=""> | `camera-fisheye` | Câmara olho de peixe de teto | câmara | 0.12 x 0.12 x 0.05 m | 2 |
| <img src="../../objects/items/camera-turret/thumb.webp" width="48" alt=""> | `camera-turret` | Câmara torre | câmara | 0.12 x 0.13 x 0.12 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-e340/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-e340` | eufy Video Doorbell E340 | câmara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-s330/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-s330` | eufy Video Doorbell S330 | câmara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufycam-3-s330/thumb.webp" width="48" alt=""> | `eufycam-3-s330` | eufyCam 3 (S330) | câmara | 0.09 x 0.09 x 0.1 m | 4 |
| <img src="../../objects/items/ezviz-c8c/thumb.webp" width="48" alt=""> | `ezviz-c8c` | EZVIZ C8c | câmara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/ezviz-h8c/thumb.webp" width="48" alt=""> | `ezviz-h8c` | EZVIZ H8c | câmara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/nest-cam-battery/thumb.webp" width="48" alt=""> | `nest-cam-battery` | Google Nest Cam (bateria) | câmara | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/nest-cam-indoor-wired/thumb.webp" width="48" alt=""> | `nest-cam-indoor-wired` | Google Nest Cam Indoor (wired, 3rd gen) | câmara | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/reolink-duo-2/thumb.webp" width="48" alt=""> | `reolink-duo-2` | Reolink Duo 2 (WiFi / bateria) | câmara | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2-poe` | Reolink Duo 2 PoE | câmara | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2v-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2v-poe` | Reolink Duo 2V PoE | câmara | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-poe/thumb.webp" width="48" alt=""> | `reolink-duo-poe` | Reolink Duo PoE | câmara | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-rlc-510a/thumb.webp" width="48" alt=""> | `reolink-rlc-510a` | Reolink RLC-510A | câmara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-rlc-520a/thumb.webp" width="48" alt=""> | `reolink-rlc-520a` | Reolink RLC-520A | câmara | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/reolink-rlc-810a/thumb.webp" width="48" alt=""> | `reolink-rlc-810a` | Reolink RLC-810A | câmara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-video-doorbell-battery/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-battery` | Reolink Video Doorbell Battery | câmara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/reolink-video-doorbell-poe/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-poe` | Reolink Video Doorbell PoE | câmara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-battery-doorbell-pro/thumb.webp" width="48" alt=""> | `ring-battery-doorbell-pro` | Ring Battery Doorbell Pro | câmara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-outdoor-cam/thumb.webp" width="48" alt=""> | `ring-outdoor-cam` | Ring Outdoor Cam (Stick Up Cam) | câmara | 0.07 x 0.09 x 0.08 m | 4 |
| <img src="../../objects/items/ring-spotlight-cam-plus/thumb.webp" width="48" alt=""> | `ring-spotlight-cam-plus` | Ring Spotlight Cam Plus | câmara | 0.11 x 0.09 x 0.11 m | 5 |
| <img src="../../objects/items/tapo-c200/thumb.webp" width="48" alt=""> | `tapo-c200` | Tapo C200 | câmara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/tapo-c500/thumb.webp" width="48" alt=""> | `tapo-c500` | Tapo C500 | câmara | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/unifi-g4-bullet/thumb.webp" width="48" alt=""> | `unifi-g4-bullet` | UniFi G4 Bullet | câmara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g4-doorbell-pro/thumb.webp" width="48" alt=""> | `unifi-g4-doorbell-pro` | UniFi G4 Doorbell Pro | câmara | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/unifi-g4-pro/thumb.webp" width="48" alt=""> | `unifi-g4-pro` | UniFi G4 Pro | câmara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g5-bullet/thumb.webp" width="48" alt=""> | `unifi-g5-bullet` | UniFi G5 Bullet | câmara | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/jack-o-lantern/thumb.webp" width="48" alt=""> | `jack-o-lantern` | Abóbora de Halloween | decoração | 0.5 x 0.51 x 0.5 m | 13 |
| <img src="../../objects/items/snowman/thumb.webp" width="48" alt=""> | `snowman` | Boneco de neve | decoração | 1.45 x 0.86 x 1.77 m | 15 |
| <img src="../../objects/items/table-lamp/thumb.webp" width="48" alt=""> | `table-lamp` | Candeeiro de mesa | decoração | 0.28 x 0.28 x 0.5 m | 4 |
| <img src="../../objects/items/floor-lamp/thumb.webp" width="48" alt=""> | `floor-lamp` | Candeeiro de pé | decoração | 0.4 x 0.4 x 1.68 m | 3 |
| <img src="../../objects/items/easter-basket/thumb.webp" width="48" alt=""> | `easter-basket` | Cesto de ovos da Páscoa | decoração | 0.52 x 0.5 x 0.52 m | 20 |
| <img src="../../objects/items/mirror/thumb.webp" width="48" alt=""> | `mirror` | Espelho de pé | decoração | 0.6 x 0.67 x 1.69 m | 3 |
| <img src="../../objects/items/piano/thumb.webp" width="48" alt=""> | `piano` | Piano vertical de parede | decoração | 1.5 x 0.6 x 1.25 m | 5 |
| <img src="../../objects/items/plant-pot/thumb.webp" width="48" alt=""> | `plant-pot` | Planta em vaso | decoração | 0.62 x 0.62 x 1.18 m | 3 |
| <img src="../../objects/items/christmas-presents/thumb.webp" width="48" alt=""> | `christmas-presents` | Presentes de Natal | decoração | 0.93 x 0.72 x 0.49 m | 12 |
| <img src="../../objects/items/light-reindeer/thumb.webp" width="48" alt=""> | `light-reindeer` | Rena luminosa | decoração | 0.71 x 1.32 x 1.83 m | 15 |
| <img src="../../objects/items/rug/thumb.webp" width="48" alt=""> | `rug` | Tapete | decoração | 2 x 1.4 x 0.01 m | 2 |
| <img src="../../objects/items/christmas-tree/thumb.webp" width="48" alt=""> | `christmas-tree` | Árvore de Natal | decoração | 1.54 x 1.5 x 2.32 m | 35 |
| <img src="../../objects/items/chest-freezer-large/thumb.webp" width="48" alt=""> | `chest-freezer-large` | Arca congeladora (grande) | eletrodoméstico | 1.4 x 0.71 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-medium/thumb.webp" width="48" alt=""> | `chest-freezer-medium` | Arca congeladora (média) | eletrodoméstico | 0.95 x 0.61 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-small/thumb.webp" width="48" alt=""> | `chest-freezer-small` | Arca congeladora (pequena) | eletrodoméstico | 0.55 x 0.58 x 0.85 m | 5 |
| <img src="../../objects/items/computer/thumb.webp" width="48" alt=""> | `computer` | Computador | eletrodoméstico | 0.91 x 0.44 x 0.49 m | 9 |
| <img src="../../objects/items/upright-freezer/thumb.webp" width="48" alt=""> | `upright-freezer` | Congelador vertical | eletrodoméstico | 0.6 x 0.67 x 1.85 m | 9 |
| <img src="../../objects/items/extractor-hood/thumb.webp" width="48" alt=""> | `extractor-hood` | Exaustor | eletrodoméstico | 0.6 x 0.5 x 2.43 m | 3 |
| <img src="../../objects/items/cooker/thumb.webp" width="48" alt=""> | `cooker` | Fogão | eletrodoméstico | 0.6 x 0.64 x 0.95 m | 15 |
| <img src="../../objects/items/oven/thumb.webp" width="48" alt=""> | `oven` | Forno encastrável | eletrodoméstico | 0.6 x 0.6 x 0.6 m | 4 |
| <img src="../../objects/items/american-fridge/thumb.webp" width="48" alt=""> | `american-fridge` | Frigorífico americano duplo | eletrodoméstico | 0.91 x 0.75 x 1.78 m | 10 |
| <img src="../../objects/items/fridge/thumb.webp" width="48" alt=""> | `fridge` | Frigorífico combinado | eletrodoméstico | 0.6 x 0.67 x 1.85 m | 10 |
| <img src="../../objects/items/wine-cooler/thumb.webp" width="48" alt=""> | `wine-cooler` | Garrafeira refrigerada | eletrodoméstico | 0.6 x 0.6 x 0.85 m | 8 |
| <img src="../../objects/items/microwave/thumb.webp" width="48" alt=""> | `microwave` | Micro-ondas | eletrodoméstico | 0.48 x 0.37 x 0.28 m | 3 |
| <img src="../../objects/items/monitor/thumb.webp" width="48" alt=""> | `monitor` | Monitor | eletrodoméstico | 0.62 x 0.18 x 0.49 m | 4 |
| <img src="../../objects/items/dishwasher/thumb.webp" width="48" alt=""> | `dishwasher` | Máquina de lavar loiça | eletrodoméstico | 0.6 x 0.64 x 0.85 m | 3 |
| <img src="../../objects/items/washing-machine/thumb.webp" width="48" alt=""> | `washing-machine` | Máquina de lavar roupa | eletrodoméstico | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/tumble-dryer/thumb.webp" width="48" alt=""> | `tumble-dryer` | Máquina de secar | eletrodoméstico | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/nintendo-switch/thumb.webp" width="48" alt=""> | `nintendo-switch` | Nintendo Switch | eletrodoméstico | 0.21 x 0.06 x 0.16 m | 6 |
| <img src="../../objects/items/nintendo-switch-2/thumb.webp" width="48" alt=""> | `nintendo-switch-2` | Nintendo Switch 2 | eletrodoméstico | 0.25 x 0.07 x 0.17 m | 8 |
| <img src="../../objects/items/nintendo-wii/thumb.webp" width="48" alt=""> | `nintendo-wii` | Nintendo Wii | eletrodoméstico | 0.09 x 0.21 x 0.18 m | 3 |
| <img src="../../objects/items/nintendo-wii-u/thumb.webp" width="48" alt=""> | `nintendo-wii-u` | Nintendo Wii U | eletrodoméstico | 0.27 x 0.17 x 0.05 m | 3 |
| <img src="../../objects/items/cooktop/thumb.webp" width="48" alt=""> | `cooktop` | Placa | eletrodoméstico | 0.6 x 0.52 x 0.01 m | 5 |
| <img src="../../objects/items/playstation-4/thumb.webp" width="48" alt=""> | `playstation-4` | PlayStation 4 | eletrodoméstico | 0.28 x 0.3 x 0.06 m | 3 |
| <img src="../../objects/items/playstation-5/thumb.webp" width="48" alt=""> | `playstation-5` | PlayStation 5 | eletrodoméstico | 0.16 x 0.26 x 0.41 m | 5 |
| <img src="../../objects/items/laptop/thumb.webp" width="48" alt=""> | `laptop` | Portátil | eletrodoméstico | 0.34 x 0.29 x 0.23 m | 4 |
| <img src="../../objects/items/mouse/thumb.webp" width="48" alt=""> | `mouse` | Rato | eletrodoméstico | 0.06 x 0.1 x 0.04 m | 2 |
| <img src="../../objects/items/keyboard/thumb.webp" width="48" alt=""> | `keyboard` | Teclado de computador | eletrodoméstico | 0.44 x 0.14 x 0.03 m | 2 |
| <img src="../../objects/items/television/thumb.webp" width="48" alt=""> | `television` | Televisão | eletrodoméstico | 1.24 x 0.22 x 0.82 m | 4 |
| <img src="../../objects/items/pc-tower/thumb.webp" width="48" alt=""> | `pc-tower` | Torre de PC | eletrodoméstico | 0.2 x 0.44 x 0.45 m | 3 |
| <img src="../../objects/items/wall-tv/thumb.webp" width="48" alt=""> | `wall-tv` | TV de parede | eletrodoméstico | 1.44 x 0.09 x 1.72 m | 3 |
| <img src="../../objects/items/xbox-series-s/thumb.webp" width="48" alt=""> | `xbox-series-s` | Xbox Series S | eletrodoméstico | 0.07 x 0.15 x 0.28 m | 3 |
| <img src="../../objects/items/xbox-series-x/thumb.webp" width="48" alt=""> | `xbox-series-x` | Xbox Series X | eletrodoméstico | 0.15 x 0.15 x 0.31 m | 4 |
| <img src="../../objects/items/garden-chair/thumb.webp" width="48" alt=""> | `garden-chair` | Cadeira de jardim | jardim | 0.5 x 0.5 x 0.89 m | 8 |
| <img src="../../objects/items/barbecue/thumb.webp" width="48" alt=""> | `barbecue` | Churrasqueira | jardim | 0.91 x 0.5 x 1.17 m | 9 |
| <img src="../../objects/items/sun-lounger/thumb.webp" width="48" alt=""> | `sun-lounger` | Espreguiçadeira | jardim | 0.66 x 1.86 x 0.72 m | 6 |
| <img src="../../objects/items/planter/thumb.webp" width="48" alt=""> | `planter` | Floreira | jardim | 1 x 0.4 x 0.68 m | 6 |
| <img src="../../objects/items/parasol/thumb.webp" width="48" alt=""> | `parasol` | Guarda-sol | jardim | 2.6 x 2.6 x 2.45 m | 3 |
| <img src="../../objects/items/garden-table/thumb.webp" width="48" alt=""> | `garden-table` | Mesa de jardim | jardim | 1.5 x 0.9 x 0.74 m | 5 |
| <img src="../../objects/items/side-table/thumb.webp" width="48" alt=""> | `side-table` | Mesa de apoio | mesa | 0.45 x 0.45 x 0.55 m | 3 |
| <img src="../../objects/items/coffee-table/thumb.webp" width="48" alt=""> | `coffee-table` | Mesa de centro baixa | mesa | 1.1 x 0.6 x 0.42 m | 6 |
| <img src="../../objects/items/dining-table/thumb.webp" width="48" alt=""> | `dining-table` | Mesa de jantar | mesa | 1.6 x 0.9 x 0.76 m | 5 |
| <img src="../../objects/items/round-table/thumb.webp" width="48" alt=""> | `round-table` | Mesa redonda | mesa | 1.1 x 1.1 x 0.77 m | 3 |
| <img src="../../objects/items/desk/thumb.webp" width="48" alt=""> | `desk` | Secretária | mesa | 1.4 x 0.74 x 0.75 m | 10 |
| <img src="../../objects/items/bathtub/thumb.webp" width="48" alt=""> | `bathtub` | Banheira | sanitário | 0.75 x 1.7 x 0.75 m | 4 |
| <img src="../../objects/items/shower/thumb.webp" width="48" alt=""> | `shower` | Duche | sanitário | 0.9 x 0.9 x 2.2 m | 6 |
| <img src="../../objects/items/washbasin/thumb.webp" width="48" alt=""> | `washbasin` | Lavatório | sanitário | 0.56 x 0.44 x 1.04 m | 5 |
| <img src="../../objects/items/vanity-unit/thumb.webp" width="48" alt=""> | `vanity-unit` | Móvel de lavatório | sanitário | 0.8 x 0.5 x 2.1 m | 10 |
| <img src="../../objects/items/toilet/thumb.webp" width="48" alt=""> | `toilet` | Sanita | sanitário | 0.36 x 0.58 x 0.82 m | 4 |

</details>

<details>
<summary><b>Peixes</b> (3)</summary>

|  | Id | Peixe | Nome científico | Comprimento | Variedades |
|---|---|---|---|---|---|
| <img src="../../pond_fish/items/comet/thumb.webp" width="48" alt=""> | `comet` | Peixe-vermelho cometa | <i>Carassius auratus 'Comet'</i> | 0.18 m (0.07-0.3) | orange, sarasa, yellow, white, shubunkin |
| <img src="../../pond_fish/items/goldfish/thumb.webp" width="48" alt=""> | `goldfish` | Peixe-vermelho comum | <i>Carassius auratus</i> | 0.25 m (0.08-0.4) | orange, sarasa, yellow, white, red-cap, black |
| <img src="../../pond_fish/items/koi/thumb.webp" width="48" alt=""> | `koi` | Carpa koi | <i>Cyprinus rubrofuscus</i> | 0.5 m (0.15-0.9) | kohaku, sanke, showa, tancho, benigoi, yamabuki-ogon, platinum-ogon, kigoi, chagoi, asagi, karasugoi |

</details>

<details>
<summary><b>Caminhos</b> (19)</summary>

|  | Caminho | Tipo | Constituição | Largura |
|---|---|---|---|---|
| <img src="../../paths/items/stone-slabs/thumb.webp" width="48" alt=""> | Lajes espaçadas<br>`stone-slabs` | módulo | laje, pedra | 0.6 m (0.4-2.5) |
| <img src="../../paths/items/stepping-stones/thumb.webp" width="48" alt=""> | Pedras de passagem<br>`stepping-stones` | módulo | redondo, meia-lua | 0.5 m (0.3-1.2) |
| <img src="../../paths/items/log-rounds/thumb.webp" width="48" alt=""> | Rodelas de madeira<br>`log-rounds` | módulo | redondo | 0.7 m (0.3-2) |
| <img src="../../paths/items/sleepers/thumb.webp" width="48" alt=""> | Travessas paisagísticas<br>`sleepers` | módulo | laje | 1.2 m (0.5-3) |
| <img src="../../paths/items/slate/thumb.webp" width="48" alt=""> | Ardósia britada<br>`slate` | superfície | contínuo | 1.2 m (0.4-6) |
| <img src="../../paths/items/asphalt/thumb.webp" width="48" alt=""> | Asfalto<br>`asphalt` | superfície | contínuo | 3 m (0.8-12) |
| <img src="../../paths/items/concrete/thumb.webp" width="48" alt=""> | Betão<br>`concrete` | superfície | peças assentes | 3 m (0.6-12) |
| <img src="../../paths/items/cobbles/thumb.webp" width="48" alt=""> | Calçada antiga<br>`cobbles` | superfície | peças assentes | 2.5 m (0.6-10) |
| <img src="../../paths/items/tracks/thumb.webp" width="48" alt=""> | Caminho de erva<br>`tracks` | superfície | faixas de rodagem | 3 m (1.2-10) |
| <img src="../../paths/items/bark/thumb.webp" width="48" alt=""> | Casca triturada<br>`bark` | superfície | contínuo | 1.2 m (0.4-5) |
| <img src="../../paths/items/exotic-decking/thumb.webp" width="48" alt=""> | Deck de madeira exótica<br>`exotic-decking` | superfície | peças assentes | 1.4 m (0.6-6) |
| <img src="../../paths/items/decking/thumb.webp" width="48" alt=""> | Deck de madeira<br>`decking` | superfície | peças assentes | 1.4 m (0.6-6) |
| <img src="../../paths/items/gravel/thumb.webp" width="48" alt=""> | Gravilha<br>`gravel` | superfície | contínuo | 3 m (0.5-12) |
| <img src="../../paths/items/slabs/thumb.webp" width="48" alt=""> | Lajes de grande formato<br>`slabs` | superfície | peças assentes | 1.4 m (0.6-8) |
| <img src="../../paths/items/brick/thumb.webp" width="48" alt=""> | Pavimento de tijolo<br>`brick` | superfície | peças assentes | 1.6 m (0.5-8) |
| <img src="../../paths/items/pavers/thumb.webp" width="48" alt=""> | Pavê<br>`pavers` | superfície | peças assentes | 3 m (0.6-12) |
| <img src="../../paths/items/hoggin/thumb.webp" width="48" alt=""> | Saibro compactado<br>`hoggin` | superfície | contínuo | 2 m (0.6-10) |
| <img src="../../paths/items/pebbles/thumb.webp" width="48" alt=""> | Seixo rolado<br>`pebbles` | superfície | contínuo | 1.2 m (0.4-6) |
| <img src="../../paths/items/dirt/thumb.webp" width="48" alt=""> | Terra batida<br>`dirt` | superfície | contínuo | 3 m (0.6-12) |

</details>

<details>
<summary><b>Terraços</b> (12)</summary>

|  | Terraço | Constituição | Espessura |
|---|---|---|---|
| <img src="../../terraces/items/beige-tiles/thumb.webp" width="48" alt=""> | Ladrilhos bege<br>`beige-tiles` | peças de 0.45 x 0.45 m | 0.03 m |
| <img src="../../terraces/items/block-paving/thumb.webp" width="48" alt=""> | Pavê de betão<br>`block-paving` | peças de 0.2 x 0.1 m | 0.06 m |
| <img src="../../terraces/items/composite-decking/thumb.webp" width="48" alt=""> | Deck compósito<br>`composite-decking` | peças de 2.4 x 0.15 m | 0.1 m |
| <img src="../../terraces/items/concrete-slab/thumb.webp" width="48" alt=""> | Laje de betão<br>`concrete-slab` | peças de 3 x 3 m | 0.05 m |
| <img src="../../terraces/items/crazy-paving/thumb.webp" width="48" alt=""> | Calçada irregular<br>`crazy-paving` | peças de 0.55 x 0.45 m, desiguais | 0.05 m |
| <img src="../../terraces/items/exotic-decking/thumb.webp" width="48" alt=""> | Deck de madeira exótica<br>`exotic-decking` | peças de 2.4 x 0.12 m | 0.12 m |
| <img src="../../terraces/items/painted/thumb.webp" width="48" alt=""> | Cor lisa<br>`painted` | contínuo | 0.04 m |
| <img src="../../terraces/items/porcelain-tiles/thumb.webp" width="48" alt=""> | Ladrilhos de grés porcelânico<br>`porcelain-tiles` | peças de 0.6 x 0.6 m | 0.03 m |
| <img src="../../terraces/items/slate-tiles/thumb.webp" width="48" alt=""> | Pavimento de ardósia<br>`slate-tiles` | peças de 0.8 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/terracotta-tiles/thumb.webp" width="48" alt=""> | Ladrilhos de terracota<br>`terracotta-tiles` | peças de 0.2 x 0.2 m | 0.03 m |
| <img src="../../terraces/items/travertine/thumb.webp" width="48" alt=""> | Pavimento de travertino<br>`travertine` | peças de 0.6 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/wood-decking/thumb.webp" width="48" alt=""> | Deck de madeira<br>`wood-decking` | peças de 2.4 x 0.15 m | 0.12 m |

</details>

<details>
<summary><b>Muros</b> (13)</summary>

|  | Muro | Constituição | Capeamento |
|---|---|---|---|
| <img src="../../walls/items/brick/thumb.webp" width="48" alt=""> | Tijolo<br>`brick` | peças de 0.22 x 0.07 m | sim |
| <img src="../../walls/items/concrete-block/thumb.webp" width="48" alt=""> | Blocos de betão<br>`concrete-block` | peças de 0.5 x 0.2 m |  |
| <img src="../../walls/items/corten/thumb.webp" width="48" alt=""> | Aço corten<br>`corten` | contínuo |  |
| <img src="../../walls/items/cut-stone/thumb.webp" width="48" alt=""> | Cantaria<br>`cut-stone` | peças de 0.6 x 0.3 m | sim |
| <img src="../../walls/items/dry-stone/thumb.webp" width="48" alt=""> | Pedra seca<br>`dry-stone` | peças de 0.34 x 0.14 m, desiguais |  |
| <img src="../../walls/items/gabion/thumb.webp" width="48" alt=""> | Gabiões<br>`gabion` | peças de 0.16 x 0.12 m, desiguais |  |
| <img src="../../walls/items/irregular-stone/thumb.webp" width="48" alt=""> | Pedra seca irregular<br>`irregular-stone` | pedras irregulares, cerca de 0.3 x 0.2 m |  |
| <img src="../../walls/items/irregular-stone-mortar/thumb.webp" width="48" alt=""> | Pedra irregular rejuntada<br>`irregular-stone-mortar` | pedras irregulares, cerca de 0.3 x 0.2 m | sim |
| <img src="../../walls/items/render/thumb.webp" width="48" alt=""> | Reboco liso<br>`render` | contínuo | sim |
| <img src="../../walls/items/roughcast/thumb.webp" width="48" alt=""> | Reboco rugoso<br>`roughcast` | contínuo | sim |
| <img src="../../walls/items/rubble-stone/thumb.webp" width="48" alt=""> | Alvenaria de pedra<br>`rubble-stone` | peças de 0.3 x 0.2 m, desiguais | sim |
| <img src="../../walls/items/shuttered-concrete/thumb.webp" width="48" alt=""> | Betão à vista<br>`shuttered-concrete` | peças de 2.4 x 0.6 m |  |
| <img src="../../walls/items/timber-sleepers/thumb.webp" width="48" alt=""> | Travessas de madeira<br>`timber-sleepers` | peças de 2.4 x 0.2 m |  |

</details>

<details>
<summary><b>Capeamentos</b> (9)</summary>

|  | Capeamento | Constituição | Altura | Balanço | Abas dobradas |
|---|---|---|---|---|---|
| <img src="../../copings/items/aluminium/thumb.webp" width="48" alt=""> | Capeamento de alumínio<br>`aluminium` | contínuo | 0.01 m | 0.03 m | 0.05 m |
| <img src="../../copings/items/brick/thumb.webp" width="48" alt=""> | Tijolos ao cutelo<br>`brick` | peças de 0.07 x 0.6 m | 0.07 m | 0.01 m |  |
| <img src="../../copings/items/concrete/thumb.webp" width="48" alt=""> | Capeamento de betão<br>`concrete` | peças de 1 x 1 m | 0.06 m | 0.04 m |  |
| <img src="../../copings/items/corten/thumb.webp" width="48" alt=""> | Capeamento de aço corten<br>`corten` | contínuo | 0.01 m | 0.02 m | 0.05 m |
| <img src="../../copings/items/flat-stone/thumb.webp" width="48" alt=""> | Lajes de pedra<br>`flat-stone` | peças de 0.6 x 0.6 m | 0.05 m | 0.03 m |  |
| <img src="../../copings/items/slate/thumb.webp" width="48" alt=""> | Ardósia<br>`slate` | peças de 0.4 x 0.6 m | 0.02 m | 0.03 m |  |
| <img src="../../copings/items/terracotta/thumb.webp" width="48" alt=""> | Telhas de barro<br>`terracotta` | peças de 0.2 x 0.6 m | 0.04 m | 0.05 m |  |
| <img src="../../copings/items/timber/thumb.webp" width="48" alt=""> | Tábua de madeira<br>`timber` | peças de 2.4 x 0.6 m | 0.04 m | 0.02 m |  |
| <img src="../../copings/items/zinc/thumb.webp" width="48" alt=""> | Capeamento de zinco<br>`zinc` | contínuo | 0.01 m | 0.02 m | 0.04 m |

</details>

<details>
<summary><b>Vedações</b> (21)</summary>

|  | Vedação | Família | Altura | Espessura | Postes | Capeamento |
|---|---|---|---|---|---|---|
| <img src="../../fences/items/reed/thumb.webp" width="48" alt=""> | Caniço<br>`reed` | cheia | 1.5 m (0.5-3) | 0.02 m | sim |  |
| <img src="../../fences/items/gabion/thumb.webp" width="48" alt=""> | Gabiões<br>`gabion` | cheia | 1 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/wood/thumb.webp" width="48" alt=""> | Madeira<br>`wood` | cheia | 1.8 m (0.5-3) | 0.04 m | sim |  |
| <img src="../../fences/items/wall_stone/thumb.webp" width="48" alt=""> | Muro de pedra<br>`wall_stone` | cheia | 1.2 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/wall_brick/thumb.webp" width="48" alt=""> | Muro de tijolo<br>`wall_brick` | cheia | 1.2 m (0.3-3) | 0.22 m |  | sim |
| <img src="../../fences/items/wall/thumb.webp" width="48" alt=""> | Muro<br>`wall` | cheia | 1.2 m (0.3-3) | 0.2 m |  | sim |
| <img src="../../fences/items/composite/thumb.webp" width="48" alt=""> | Réguas compósitas<br>`composite` | cheia | 1.8 m (0.5-3) | 0.04 m | sim |  |
| <img src="../../fences/items/hedge_wild/thumb.webp" width="48" alt=""> | Sebe campestre mista<br>`hedge_wild` | sebe | 1.6 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_privet/thumb.webp" width="48" alt=""> | Sebe de alfeneiro<br>`hedge_privet` | sebe | 1.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_bamboo/thumb.webp" width="48" alt=""> | Sebe de bambu<br>`hedge_bamboo` | sebe | 2.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_box/thumb.webp" width="48" alt=""> | Sebe de buxo<br>`hedge_box` | sebe | 0.6 m (0.3-4) | 0.4 m |  |  |
| <img src="../../fences/items/hedge_hornbeam/thumb.webp" width="48" alt=""> | Sebe de carpino<br>`hedge_hornbeam` | sebe | 1.8 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_leyland/thumb.webp" width="48" alt=""> | Sebe de cipreste-de-Leyland<br>`hedge_leyland` | sebe | 2.5 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_photinia/thumb.webp" width="48" alt=""> | Sebe de fotínia<br>`hedge_photinia` | sebe | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_laurel/thumb.webp" width="48" alt=""> | Sebe de louro-cerejo<br>`hedge_laurel` | sebe | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_thuja/thumb.webp" width="48" alt=""> | Sebe de tuias<br>`hedge_thuja` | sebe | 2 m (0.3-4) | 0.8 m |  |  |
| <img src="../../fences/items/hedge/thumb.webp" width="48" alt=""> | Sebe<br>`hedge` | sebe | 1.8 m (0.3-4) | 0.6 m |  |  |
| <img src="../../fences/items/picket/thumb.webp" width="48" alt=""> | Cerca de ripas<br>`picket` | vazada (barras) | 1 m (0.4-2) | 0 m | sim |  |
| <img src="../../fences/items/iron/thumb.webp" width="48" alt=""> | Ferro forjado<br>`iron` | vazada (barras) | 1.5 m (0.5-3) | 0 m | sim |  |
| <img src="../../fences/items/panel/thumb.webp" width="48" alt=""> | Painéis rígidos<br>`panel` | vazada (grelha) | 1.2 m (0.5-3) | 0 m | sim |  |
| <img src="../../fences/items/mesh/thumb.webp" width="48" alt=""> | Rede metálica<br>`mesh` | vazada (rede) | 1.5 m (0.5-3) | 0 m | sim |  |

</details>

<details>
<summary><b>Aspersores</b> (11)</summary>

| Aspersor | Marca | Jato | Alcance | Arco |
|---|---|---|---|---|
| Pro-Spray PSU-04-10A<br>`hunter-psu-04-10a` | Hunter | pulverizador | 3 m (2.3-3) | 1-360° |
| Pro-Spray PSU-04-12A<br>`hunter-psu-04-12a` | Hunter | pulverizador | 3.7 m (2.8-3.7) | 1-360° |
| Pro-Spray PSU-04-15A<br>`hunter-psu-04-15a` | Hunter | pulverizador | 4.6 m (3.4-4.6) | 1-360° |
| Pro-Spray PSU-04-17A<br>`hunter-psu-04-17a` | Hunter | pulverizador | 5.2 m (3.9-5.2) | 1-360° |
| Pro-Spray PSU-04-8A<br>`hunter-psu-04-8a` | Hunter | pulverizador | 2.4 m (1.8-2.4) | 1-360° |
| MP Rotator MP1000<br>`hunter-mp1000` | Hunter | rotativo | 4 m (2.5-4.5) | 90-360° |
| MP Rotator MP2000<br>`hunter-mp2000` | Hunter | rotativo | 5.5 m (4-6.4) | 90-360° |
| MP Rotator MP3000<br>`hunter-mp3000` | Hunter | rotativo | 8.5 m (6.7-9.1) | 90-360° |
| PGJ-04<br>`hunter-pgj-04` | Hunter | turbina | 9 m (4.3-11.6) | 40-360° |
| PGP Ultra<br>`hunter-pgp-ultra` | Hunter | turbina | 11 m (4.9-14) | 50-360° |
| SRM-04<br>`hunter-srm-04` | Hunter | turbina | 8.5 m (4-10.7) | 40-360° |

</details>

<details>
<summary><b>Luminárias</b> (8)</summary>

| Luminária | Marca | Tipo | Altura | Cabeça | Feixe |
|---|---|---|---|---|---|
| Wall light<br>`wall` |  | aplique | 0.14 m | 0.12 m | para cima |
| Bollard<br>`bollard` |  | balizador | 0.7 m | 0.12 m | para baixo |
| Lamp post<br>`lamppost` |  | candeeiro de poste | 3 m | 0.26 m | para baixo |
| Spike spot<br>`stake` |  | de espeto | 0.35 m | 0.09 m | para cima |
| Recessed spot<br>`recessed` |  | encastrada | 0.02 m | 0.12 m | para cima |
| Spot<br>`spot` |  | foco | 0.1 m | 0.1 m | para cima |
| Hue Calla<br>`hue-calla` | Philips Hue | balizador | 0.77 m | 0.11 m | para baixo |
| Hue Lily<br>`hue-lily` | Philips Hue | de espeto | 0.4 m | 0.08 m | para cima |

</details>

<details>
<summary><b>Painéis solares</b> (8)</summary>

| Módulo | Marca | Dimensões | Potência | Rendimento |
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
<summary><b>Veículos</b> (7)</summary>

| Silhueta | Dimensões | Distância entre eixos | Tejadilho |
|---|---|---|---|
| Berlina<br>`sedan` | 4.75 × 1.83 × 1.44 m | 2.85 m | rígido |
| Carrinha<br>`estate` | 4.75 × 1.83 × 1.46 m | 2.85 m | rígido |
| Citadino<br>`city-car` | 3.85 × 1.73 × 1.5 m | 2.5 m | rígido |
| Compacto<br>`hatchback` | 4.32 × 1.8 × 1.45 m | 2.67 m | rígido |
| Coupé<br>`coupe` | 4.7 × 1.85 × 1.38 m | 2.85 m | rígido |
| Descapotável<br>`convertible` | 4.7 × 1.85 × 1.38 m | 2.85 m | capota |
| SUV<br>`suv` | 4.72 × 1.89 × 1.68 m | 2.86 m | rígido |

</details>

<details>
<summary><b>Materiais</b> (20)</summary>

|  | Material | Família | Acabamento |
|---|---|---|---|
| <img src="../../materials/items/white-ceramic/thumb.webp" width="48" alt=""> | Cerâmica branca<br>`white-ceramic` | cerâmica | brilhante |
| <img src="../../materials/items/cognac-leather/thumb.webp" width="48" alt=""> | Couro conhaque<br>`cognac-leather` | couro | acetinado |
| <img src="../../materials/items/black-leather/thumb.webp" width="48" alt=""> | Couro preto<br>`black-leather` | couro | acetinado |
| <img src="../../materials/items/light-oak/thumb.webp" width="48" alt=""> | Carvalho claro<br>`light-oak` | madeira | mate |
| <img src="../../materials/items/walnut/thumb.webp" width="48" alt=""> | Nogueira<br>`walnut` | madeira | mate |
| <img src="../../materials/items/pine/thumb.webp" width="48" alt=""> | Pinho<br>`pine` | madeira | mate |
| <img src="../../materials/items/oak-boards/thumb.webp" width="48" alt=""> | Tábuas de carvalho<br>`oak-boards` | madeira | mate |
| <img src="../../materials/items/rattan/thumb.webp" width="48" alt=""> | Vime<br>`rattan` | madeira | mate |
| <img src="../../materials/items/brushed-steel/thumb.webp" width="48" alt=""> | Aço escovado<br>`brushed-steel` | metal | acetinado, metálico |
| <img src="../../materials/items/brass/thumb.webp" width="48" alt=""> | Latão<br>`brass` | metal | brilhante, metálico |
| <img src="../../materials/items/black-metal/thumb.webp" width="48" alt=""> | Metal preto mate<br>`black-metal` | metal | mate, metálico |
| <img src="../../materials/items/black-granite/thumb.webp" width="48" alt=""> | Granito preto<br>`black-granite` | pedra | brilhante |
| <img src="../../materials/items/white-marble/thumb.webp" width="48" alt=""> | Mármore branco<br>`white-marble` | pedra | brilhante |
| <img src="../../materials/items/white-lacquer/thumb.webp" width="48" alt=""> | Lacado branco<br>`white-lacquer` | pintura | brilhante |
| <img src="../../materials/items/black-lacquer/thumb.webp" width="48" alt=""> | Lacado preto<br>`black-lacquer` | pintura | brilhante |
| <img src="../../materials/items/white-plastic/thumb.webp" width="48" alt=""> | Plástico branco<br>`white-plastic` | plástico | acetinado |
| <img src="../../materials/items/beige-linen/thumb.webp" width="48" alt=""> | Linho bege<br>`beige-linen` | tecido | mate |
| <img src="../../materials/items/grey-fabric/thumb.webp" width="48" alt=""> | Tecido cinzento<br>`grey-fabric` | tecido | mate |
| <img src="../../materials/items/blue-velvet/thumb.webp" width="48" alt=""> | Veludo azul<br>`blue-velvet` | tecido | mate |
| <img src="../../materials/items/green-velvet/thumb.webp" width="48" alt=""> | Veludo verde<br>`green-velvet` | tecido | mate |

</details>

<!-- catalog:end -->

## Desenvolvimento

```
pip install -r requirements.txt
pre-commit install                       # same checks as the CI, before each commit
python scripts/validate.py               # schemas and rules
python scripts/render_previews.py        # pictures of the entries that have none
pytest --cov=scripts --cov=client --cov-fail-under=100
```

## Licença

Dados e imagens do catálogo: CC BY 4.0. Scripts e esquemas: MIT. Consulte
[LICENSE.md](../../LICENSE.md).
