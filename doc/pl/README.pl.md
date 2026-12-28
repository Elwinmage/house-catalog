# house-catalog
> <a href="https://elwinmage.github.io/elwintech/pl/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Część [**ElwinTech**](https://elwinmage.github.io/elwintech/pl/) — cały dom w Home Assistant, z animowanym widokiem 3D: budynek, woda, akwarium, konserwacja i infrastruktura.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/house-catalog.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/house-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/house-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/house-catalog/blob/main/LICENSE.md)

**Dostępne języki:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](README.pl.md)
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

Katalog danych [widoku domu](https://github.com/Elwinmage/ha-house-view-component) dla
Home Assistant: drzewa i obiekty, które rysuje wokół domu i w jego wnętrzu, ryby w jego
oczkach wodnych, to, z czego są zrobione i czym są przykryte jego ścieżki, tarasy i
murki, rodzaje ogrodzeń, zraszacze jego obwodów nawadniania oraz sylwetki
zaparkowanych przed nim samochodów. Dodanie gatunku drzewa,
mebla, ryby, rodzaju ścieżki, nawierzchni tarasu, okładziny muru, daszka muru,
ogrodzenia, modelu zraszacza lub sylwetki samochodu to pull request tutaj, a nie nowe wydanie integracji
czy karty.

| Sekcja | Zawartość | Pobierana przez | Wyświetlana przez |
|---|---|---|---|
| `trees` | drzewa, krzewy i rośliny wodne (lilia wodna, lotos): prosty kształt i do czterech wyglądów, po jednym na porę roku | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `objects` | meble, AGD (lodówki i zamrażarki z otwieranymi drzwiami) i obiekty ogrodowe oraz kamery z kątem widzenia, zbudowane z kilku prostych brył | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `pond_fish` | ryby stawowe: ciało, płetwy i odmiany barwne | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `paths` | z czego zrobiony jest podjazd lub ścieżka ogrodowa: nawierzchnia albo moduły układane jeden za drugim | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `terraces` | czym pokryty jest taras, patio lub pomost: deski, płytki, kamień, beton | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `walls` | czym obłożony jest murek lub mur oporowy: tynk, kamień, cegła, oraz jego daszek | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `copings` | to, co przykrywa murek, niezależnie od okładziny: płyty kamienne, cegły na rąb, dachówki, gięta blacha | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `fences` | rodzaje ogrodzeń: wysokość, grubość, słupki, ażurowe lub pełne, żywopłoty | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `sprinklers` | modele zraszaczy trawnikowych: czym zraszają, jak daleko sięgają, jaki sektor obejmują | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `vehicles` | sylwetki samochodów: kilka długości i podział nadwozia na maskę, szyby, dach i bagażnik | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |
| `materials` | czym można pokryć części postawionego mebla: drewno, tkaniny, skóry, kamienie, metale, malowane z kilku liczb | [house_view](https://github.com/Elwinmage/ha-house-view-component) | house-view-card |

Katalog stosuje konwencje
[reeftech-catalog](https://github.com/Elwinmage/reeftech-catalog): jeden folder na wpis,
schematy JSON, jedno wydanie na sekcję i ten sam format wydania, dzięki czemu
[edytor katalogów](https://github.com/Elwinmage/catalog-editor) i klient katalogu
obsługują jego sekcje jak każde inne, gdy tylko zostaną im zgłoszone. Zobacz
[doc/consumers.md](../../doc/consumers.md).

Wpisy to **wyłącznie dane**: żadnego modelu 3D ani tekstury. Drzewo to kilka liczb i
kolorów, obiekt to lista prostopadłościanów, walców, kul i stożków; karta rysuje je
sama, we własnym stylu, a cała sekcja waży kilka kilobajtów. Zobacz
[doc/format.md](../../doc/format.md).

## Układ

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

Nazwa folderu jest identyfikatorem wpisu. Identyfikatory są **stałe**: widoki domów
odwołują się do nich, więc wpisu nigdy się nie przemianowuje, a jedynie usuwa.

## Drzewa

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

- `shape`: `round` (korona z kęp liści: dąb, brzoza, drzewa owocowe, krzew), `conical`
  (stożki ułożone jeden na drugim, zwężające się aż do dołu: świerk, jodła), `columnar`
  (kolumna listowia aż do ziemi, zaokrąglona u góry: cis, cyprys, tuja), `weeping`
  (niska kopuła, z której zwisają kurtyny gałęzi: wierzba płacząca) albo `palm` (nagi
  pień i pióropusz liści: daktylowiec, palma kokosowa).
- Wymiary podane są w metrach, dla drzewa o domyślnej wysokości (`height`); karta
  skaluje całe drzewo do wysokości wybranej przy jego ustawianiu, w granicach `min` i
  `max`.
- `seasons`: do czterech wyglądów. `summer` jest obowiązkowe; brakująca pora roku jest
  rysowana jak lato (wystarcza dla większości roślin zimozielonych). Każdy podaje kolor
  listowia (`foliage`), jego gęstość (`density`: 1 wypełnia koronę, 0 zostawia nagie
  gałęzie) oraz opcjonalnie kwiaty (`flowers`), owoce (`fruits`) i opadłe liście lub
  płatki (`fallen`), każde z kolorem i ilością. Karta płynnie przechodzi od jednej pory
  roku do następnej.
- `varieties`: kolory, w jakich występuje drzewo, wybierane przy sadzeniu: każda ma
  `id`, `name` oraz kolor kwiatów (`flowers`) i/lub owoców (`fruits`) (czerwone, żółte
  lub zielone jabłko). Bez wyboru obowiązują kolory z `seasons`.
- `evergreen`: zachowuje liście zimą. Drzewo zrzucające liście powinno podać swoje
  cztery pory roku.
- `keywords`: słowa nazywające drzewo w planie Sweet Home 3D, tak aby roślina z planu
  była nim rysowana.

## Obiekty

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

- Obiekt stoi na ziemi, **wyśrodkowany na swoim obrysie**, przodem w stronę +z; x to
  szerokość, y wysokość, z głębokość, w metrach.
- `parts`: `box`, `cylinder`, `sphere` lub `cone`, każda z trzema wymiarami, położeniem
  środka (`x`, `z`), wysokością spodu (`elevation`) i opcjonalnymi obrotami (`yaw`,
  `pitch`, `roll`, w stopniach).
- `tint`: część przyjmuje kolor wybrany dla obiektu przy jego ustawianiu (na przykład
  kolor mebla z planu).
- Rozmiar obiektu wynika z jego części; nie zapisuje się go dwa razy.

## Ryby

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

- Karta sama rysuje rybę, widzianą głównie z góry: wymiary w `body` to ułamki długości
  `length` (w metrach, od pyska do ogona).
- `varieties`: kolor ciała (`base`), opcjonalnie boków (`belly`) i płetw, metaliczne
  łuski (`metallic`) oraz plamy (`patches`: kolor, pokryta część grzbietu, wielkość,
  miejsce). Każda ryba w oczku dostaje własne ubarwienie na podstawie swojej odmiany;
  oczko może też podać własne kolory.
- `swim`: prędkość pływania, głębokość utrzymywana w ciepłej wodzie, pływanie w ławicy.

## Ścieżki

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

- Ścieżka jest układana wzdłuż osi i ma `width` metrów szerokości; `draft` to kolor,
  którym jest rysowana na nakładce edytora.
- `kind: surface` to jednolity pas. Jego tekstura jest malowana wyłącznie z liczb --
  kolor bazowy, `grain`, `speckles` (kolorowe ziarna; `stretch` zamienia kamyk w kawałek
  kory lub odłamek łupka), `joints` (elementy układanej nawierzchni: kostka, płyty,
  deski) i `wheels` (dwie koleiny wyjeżdżone w trawiastej drodze) --, więc nawierzchnia
  dodana tutaj nie wymaga ani jednej linii kodu w karcie.
- `kind: module` układa elementy jeden za drugim, a między nimi widać grunt: `shapes`
  (`round`, `half-moon`, `slab`, `oval`, `stone`), `size` wzdłuż, a potem w poprzek,
  `thickness`, `gap` oraz kolory `colors`, spośród których są wybierane. `vary` określa,
  jak bardzo różnią się od siebie, tak aby żadne dwa nie były zupełnie takie same.
- Kamienie do stąpania, podkłady ogrodowe i plastry drewna to ta sama rodzina `module` z
  innymi liczbami: podkład to długa `slab`, a plaster drewna to gruby `round`.

## Tarasy, mury, daszki murów i ogrodzenia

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

Te sekcje mają wspólną `surface`: malowaną teksturę `surface` ścieżki, bez kolein, z
`vary` w `joints` dla elementów o nierównej długości (kamienie muru z kamienia łamanego
układanego warstwami). Przy `"pattern": "irregular"` spoiny w ogóle nie mają rzędów:
kamienie o nierównych kształtach i rozmiarach dopasowane do siebie, niektóre w innych
odcieniach (`tints`), każdy wypukły zgodnie ze swoim `relief` (mur z kamieni takich,
jakie są, nawierzchnia z nieregularnych płyt). `draft` to kolor wpisu na nakładce
edytora.

- **Taras** (`terraces`) jest układany płasko na obrysie narysowanym przez użytkownika,
  a grunt pod nim jest wyrównywany: `thickness` określa, o ile wystaje ponad ten grunt,
  a rzędy `surface` biegną w poprzek kierunku układania podanego przez użytkownika, więc
  deski pomostu biegną zgodnie z tym kierunkiem.
- **Mur** (`walls`) to okładzina murka lub muru oporowego. `surface` widać na jego
  pionowych ścianach, a rząd to warstwa: `cell` podaje najpierw wysokość kamienia, potem
  jego długość. `coping` go przykrywa (`color`, `height`, `overhang`).
- **Daszek muru** (`copings`) to to, czym użytkownik przykrywa mur zamiast zwieńczenia
  jego okładziny albo na okładzinie, która go nie ma: `surface`, `height` ponad wierzch
  muru, `overhang` z każdej strony oraz `drop`, czyli jak daleko jego krawędzie schodzą
  na ściany (gięta blacha). Rząd jego `surface` biegnie wzdłuż muru: `cell` podaje
  najpierw głębokość rzędu w poprzek muru -- większą niż szerokość daszka w przypadku
  jednego elementu w poprzek, cegły na rąb lub płyty --, a potem długość elementu wzdłuż
  muru. Nie ma `draft`: nie jest rysowany na nakładce.
- **Ogrodzenie** (`fences`) to rodzaj ogrodzenia, jeden na każdy bok posesji: `height`
  (wysokość typowa i proponowane granice), `thickness` (0 dla płaszczyzny bez
  grubości), `surface` oraz `posts` (`color`, `spacing`, `size`). `open` czyni je
  ażurowym -- `pattern` `mesh` (siatka pleciona w romby), `grid` (panel zgrzewany) lub
  `bars` (pręty między dwoma ryglami), `pitch` między dwoma drutami i `fill`, czyli
  część płaszczyzny, którą zakrywają -- a `foliage` robi z niego żywopłot o nierównym
  wierzchu. Kolory `draft` ogrodzeń są wszystkie różne: pozwalają odróżnić boki
  ogrodzenia podczas edycji.

## Obrazy

`scripts/render_previews.py` rysuje `image.webp` i `thumb.webp` na podstawie
deskryptora, odczytując format tak samo jak karta: obraz drzewa pokazuje jego cztery
pory roku (wiosna, lato / jesień, zima), obraz ryby każdą odmianę widzianą z góry, a
obraz ścieżki jej fragment widziany prosto z góry, w rzeczywistej skali. Taras to jego
kwadrat widziany z góry, mur to fragment widziany z przodu wraz z daszkiem, a ogrodzenie
to odcinek o typowej wysokości, ze słupkami. Można je zastąpić własnym zdjęciem lub
rysunkiem.

## Zawartość katalogu

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Drzewa</b> (114)</summary>

|  | Drzewo | Nazwa botaniczna | Pokrój | Ulistnienie | Wysokość | Pory roku |
|---|---|---|---|---|---|---|
| <img src="../../trees/items/actinidia-arguta/thumb.webp" width="48" alt=""> | Hardy kiwi<br>`actinidia-arguta` | <i>Actinidia arguta 'Issai'</i> | kulisty | zrzucające liście | 5 m (2.25-8) | 4 pory roku |
| <img src="../../trees/items/agapanthus-columba/thumb.webp" width="48" alt=""> | Blue agapanthus<br>`agapanthus-columba` | <i>Agapanthus 'Columba'</i> | kolumnowy | zrzucające liście | 0.7 m (0.32-1.12) | 4 pory roku |
| <img src="../../trees/items/agapanthus-glacier-stream/thumb.webp" width="48" alt=""> | White agapanthus<br>`agapanthus-glacier-stream` | <i>Agapanthus 'Glacier Stream'</i> | kolumnowy | zrzucające liście | 0.9 m (0.41-1.44) | 4 pory roku |
| <img src="../../trees/items/allium-neapolitanum/thumb.webp" width="48" alt=""> | Naples garlic<br>`allium-neapolitanum` | <i>Allium neapolitanum</i> | kulisty | zrzucające liście | 0.4 m (0.18-0.64) | 4 pory roku |
| <img src="../../trees/items/allium-schoenoprasum-corsican-white/thumb.webp" width="48" alt=""> | Chives 'Corsican White'<br>`allium-schoenoprasum-corsican-white` | <i>Allium schoenoprasum 'Corsican White'</i> | kulisty | zrzucające liście | 0.3 m (0.14-0.48) | 4 pory roku |
| <img src="../../trees/items/althaea-officinalis/thumb.webp" width="48" alt=""> | Marshmallow<br>`althaea-officinalis` | <i>Althaea officinalis</i> | kulisty | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/amelanchier-ovalis/thumb.webp" width="48" alt=""> | Snowy mespilus<br>`amelanchier-ovalis` | <i>Amelanchier ovalis</i> | kulisty | zrzucające liście | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/apple-tree/thumb.webp" width="48" alt=""> | Jabłoń<br>`apple-tree` | <i>Malus domestica</i> | kulisty | zrzucające liście | 5 m (2.5-9) | 4 pory roku |
| <img src="../../trees/items/apricot-tree/thumb.webp" width="48" alt=""> | Morela<br>`apricot-tree` | <i>Prunus armeniaca</i> | kulisty | zrzucające liście | 4.5 m (2-8) | 4 pory roku |
| <img src="../../trees/items/artemisia-abrotanum/thumb.webp" width="48" alt=""> | Southernwood<br>`artemisia-abrotanum` | <i>Artemisia abrotanum</i> | kulisty | zimozielone | 1 m (0.45-1.6) | 4 pory roku |
| <img src="../../trees/items/aubrieta-mesange-bleue/thumb.webp" width="48" alt=""> | Aubretia 'Mésange Bleue'<br>`aubrieta-mesange-bleue` | <i>Aubrieta 'Mésange Bleue'</i> | kulisty | zimozielone | 0.15 m (0.1-0.24) | 4 pory roku |
| <img src="../../trees/items/ballota-pseudodictamnus/thumb.webp" width="48" alt=""> | False dittany<br>`ballota-pseudodictamnus` | <i>Ballota pseudodictamnus</i> | kulisty | zimozielone | 0.6 m (0.27-0.96) | 4 pory roku |
| <img src="../../trees/items/brassica-oleracea-daubenton/thumb.webp" width="48" alt=""> | Perennial kale<br>`brassica-oleracea-daubenton` | <i>Brassica oleracea var. ramosa</i> | kolumnowy | zimozielone | 0.9 m (0.41-1.44) | 4 pory roku |
| <img src="../../trees/items/buddleja-davidii-nanho-blue/thumb.webp" width="48" alt=""> | Butterfly bush 'Nanho Blue'<br>`buddleja-davidii-nanho-blue` | <i>Buddleja davidii 'Nanho Blue'</i> | kulisty | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/buddleja-lochinch/thumb.webp" width="48" alt=""> | Butterfly bush 'Lochinch'<br>`buddleja-lochinch` | <i>Buddleja x fallowiana 'Lochinch'</i> | kulisty | zrzucające liście | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/campanula-portenschlagiana/thumb.webp" width="48" alt=""> | Dalmatian bellflower<br>`campanula-portenschlagiana` | <i>Campanula portenschlagiana</i> | kulisty | zrzucające liście | 0.15 m (0.1-0.24) | 4 pory roku |
| <img src="../../trees/items/canary-palm/thumb.webp" width="48" alt=""> | Palma kanaryjska<br>`canary-palm` | <i>Phoenix canariensis</i> | palma | zimozielone | 9 m (3-20) | 4 pory roku |
| <img src="../../trees/items/cephalaria-gigantea/thumb.webp" width="48" alt=""> | Giant scabious<br>`cephalaria-gigantea` | <i>Cephalaria gigantea</i> | kolumnowy | zrzucające liście | 2 m (0.9-3.2) | 4 pory roku |
| <img src="../../trees/items/cerastium-tomentosum/thumb.webp" width="48" alt=""> | Snow-in-summer<br>`cerastium-tomentosum` | <i>Cerastium tomentosum</i> | kulisty | zimozielone | 0.15 m (0.1-0.24) | 4 pory roku |
| <img src="../../trees/items/cherry-tree/thumb.webp" width="48" alt=""> | Czereśnia<br>`cherry-tree` | <i>Prunus avium</i> | kulisty | zrzucające liście | 7 m (3-15) | 4 pory roku |
| <img src="../../trees/items/chimonanthus-praecox/thumb.webp" width="48" alt=""> | Wintersweet<br>`chimonanthus-praecox` | <i>Chimonanthus praecox</i> | kulisty | zrzucające liście | 2.5 m (1.12-4) | 4 pory roku |
| <img src="../../trees/items/coconut-palm/thumb.webp" width="48" alt=""> | Palma kokosowa<br>`coconut-palm` | <i>Cocos nucifera</i> | palma | zimozielone | 13 m (4-28) | 4 pory roku |
| <img src="../../trees/items/corylus-maxima-purpurea/thumb.webp" width="48" alt=""> | Purple filbert<br>`corylus-maxima-purpurea` | <i>Corylus maxima 'Purpurea'</i> | kolumnowy | zrzucające liście | 5 m (2.25-8) | 4 pory roku |
| <img src="../../trees/items/cotoneaster-lacteus/thumb.webp" width="48" alt=""> | Milkflower cotoneaster<br>`cotoneaster-lacteus` | <i>Cotoneaster lacteus</i> | kulisty | zimozielone | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/cynara-scolymus/thumb.webp" width="48" alt=""> | Globe artichoke<br>`cynara-scolymus` | <i>Cynara scolymus</i> | kulisty | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/date-palm/thumb.webp" width="48" alt=""> | Palma daktylowa<br>`date-palm` | <i>Phoenix dactylifera</i> | palma | zimozielone | 12 m (4-25) | 4 pory roku |
| <img src="../../trees/items/diospyros-kaki/thumb.webp" width="48" alt=""> | Persimmon<br>`diospyros-kaki` | <i>Diospyros kaki 'Nikita's Gift'</i> | kulisty | zrzucające liście | 5 m (2.25-8) | 4 pory roku |
| <img src="../../trees/items/dryopteris-filix-mas/thumb.webp" width="48" alt=""> | Male fern<br>`dryopteris-filix-mas` | <i>Dryopteris filix-mas</i> | kolumnowy | zrzucające liście | 1 m (0.45-1.6) | 4 pory roku |
| <img src="../../trees/items/elaeagnus-ebbingei/thumb.webp" width="48" alt=""> | Ebbing's silverberry<br>`elaeagnus-ebbingei` | <i>Elaeagnus x ebbingei</i> | kulisty | zimozielone | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/elder/thumb.webp" width="48" alt=""> | Bez czarny<br>`elder` | <i>Sambucus nigra</i> | kulisty | zrzucające liście | 4 m (2-7) | 4 pory roku |
| <img src="../../trees/items/erigeron-karvinskianus/thumb.webp" width="48" alt=""> | Mexican fleabane<br>`erigeron-karvinskianus` | <i>Erigeron karvinskianus</i> | kulisty | zrzucające liście | 0.2 m (0.1-0.32) | 4 pory roku |
| <img src="../../trees/items/erysimum-bowles-mauve/thumb.webp" width="48" alt=""> | Perennial wallflower 'Bowles Mauve'<br>`erysimum-bowles-mauve` | <i>Erysimum 'Bowles Mauve'</i> | kulisty | zimozielone | 0.9 m (0.41-1.44) | 4 pory roku |
| <img src="../../trees/items/eucalyptus/thumb.webp" width="48" alt=""> | Eukaliptus<br>`eucalyptus` | <i>Eucalyptus globulus</i> | kulisty | zimozielone | 14 m (6-30) | lato |
| <img src="../../trees/items/foeniculum-vulgare/thumb.webp" width="48" alt=""> | Fennel<br>`foeniculum-vulgare` | <i>Foeniculum vulgare</i> | kolumnowy | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/fuchsia-regia-reitzii/thumb.webp" width="48" alt=""> | Hardy climbing fuchsia<br>`fuchsia-regia-reitzii` | <i>Fuchsia regia subsp. reitzii</i> | kulisty | zrzucające liście | 1.25 m (0.56-2) | 4 pory roku |
| <img src="../../trees/items/gaura-lindheimeri-blanche/thumb.webp" width="48" alt=""> | White gaura 'Blanche'<br>`gaura-lindheimeri-blanche` | <i>Gaura lindheimeri 'Blanche'</i> | kolumnowy | zrzucające liście | 1.2 m (0.54-1.92) | 4 pory roku |
| <img src="../../trees/items/gaura-lindheimeri-brise-fraiche/thumb.webp" width="48" alt=""> | White gaura 'Brise Fraîche'<br>`gaura-lindheimeri-brise-fraiche` | <i>Gaura lindheimeri 'Brise Fraîche'</i> | kolumnowy | zrzucające liście | 0.9 m (0.41-1.44) | 4 pory roku |
| <img src="../../trees/items/geranium-macrorrhizum-spessart/thumb.webp" width="48" alt=""> | Bigroot geranium 'Spessart'<br>`geranium-macrorrhizum-spessart` | <i>Geranium macrorrhizum 'Spessart'</i> | kulisty | zimozielone | 0.3 m (0.14-0.48) | 4 pory roku |
| <img src="../../trees/items/helichrysum-italicum/thumb.webp" width="48" alt=""> | Curry plant<br>`helichrysum-italicum` | <i>Helichrysum italicum 'Miel & Curry'</i> | kulisty | zimozielone | 0.5 m (0.23-0.8) | 4 pory roku |
| <img src="../../trees/items/helleborus-foetidus/thumb.webp" width="48" alt=""> | Stinking hellebore<br>`helleborus-foetidus` | <i>Helleborus foetidus</i> | kolumnowy | zimozielone | 0.8 m (0.36-1.28) | 4 pory roku |
| <img src="../../trees/items/hemerocallis-citrina/thumb.webp" width="48" alt=""> | Citron daylily<br>`hemerocallis-citrina` | <i>Hemerocallis citrina</i> | kulisty | zrzucające liście | 0.9 m (0.41-1.44) | 4 pory roku |
| <img src="../../trees/items/hemerocallis-gentle-shepherd/thumb.webp" width="48" alt=""> | Daylily 'Gentle Shepherd'<br>`hemerocallis-gentle-shepherd` | <i>Hemerocallis 'Gentle Shepherd'</i> | kolumnowy | zrzucające liście | 0.8 m (0.36-1.28) | 4 pory roku |
| <img src="../../trees/items/hemerocallis-white-temptation/thumb.webp" width="48" alt=""> | Daylily 'White Temptation'<br>`hemerocallis-white-temptation` | <i>Hemerocallis 'White Temptation'</i> | kolumnowy | zrzucające liście | 0.8 m (0.36-1.28) | 4 pory roku |
| <img src="../../trees/items/hyssopus-officinalis/thumb.webp" width="48" alt=""> | Hyssop<br>`hyssopus-officinalis` | <i>Hyssopus officinalis</i> | kulisty | zrzucające liście | 0.6 m (0.27-0.96) | 4 pory roku |
| <img src="../../trees/items/japanese-cherry/thumb.webp" width="48" alt=""> | Wiśnia piłkowana<br>`japanese-cherry` | <i>Prunus serrulata</i> | kulisty | zrzucające liście | 6 m (3-10) | 4 pory roku |
| <img src="../../trees/items/judas-tree/thumb.webp" width="48" alt=""> | Judaszowiec południowy<br>`judas-tree` | <i>Cercis siliquastrum</i> | kulisty | zrzucające liście | 6 m (3-10) | 4 pory roku |
| <img src="../../trees/items/knautia-macedonica-mars-midget/thumb.webp" width="48" alt=""> | Macedonian scabious<br>`knautia-macedonica-mars-midget` | <i>Knautia macedonica 'Mars Midget'</i> | kolumnowy | zimozielone | 0.7 m (0.32-1.12) | 4 pory roku |
| <img src="../../trees/items/levisticum-officinale/thumb.webp" width="48" alt=""> | Lovage<br>`levisticum-officinale` | <i>Levisticum officinale</i> | kolumnowy | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/leycesteria-formosa/thumb.webp" width="48" alt=""> | Pheasant berry<br>`leycesteria-formosa` | <i>Leycesteria formosa</i> | kulisty | zrzucające liście | 2 m (0.9-3.2) | 4 pory roku |
| <img src="../../trees/items/ligustrum-obtusifolium-ilvomassi/thumb.webp" width="48" alt=""> | Border privet 'Ilvomassi'<br>`ligustrum-obtusifolium-ilvomassi` | <i>Ligustrum obtusifolium 'Ilvomassi'</i> | kulisty | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/ligustrum-vulgare/thumb.webp" width="48" alt=""> | Wild privet<br>`ligustrum-vulgare` | <i>Ligustrum vulgare</i> | kulisty | zrzucające liście | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/lonicera-fragrantissima/thumb.webp" width="48" alt=""> | Winter honeysuckle<br>`lonicera-fragrantissima` | <i>Lonicera fragrantissima</i> | kulisty | zrzucające liście | 2.5 m (1.12-4) | 4 pory roku |
| <img src="../../trees/items/lonicera-kamtschatica/thumb.webp" width="48" alt=""> | Honeyberry<br>`lonicera-kamtschatica` | <i>Lonicera kamtschatica</i> | kulisty | zrzucające liście | 1.3 m (0.59-2.08) | 4 pory roku |
| <img src="../../trees/items/lotus/thumb.webp" width="48" alt=""> | Lotos<br>`lotus` | <i>Nelumbo nucifera</i> | wynurzony | zrzucające liście | 1.1 m (0.5-2) | 4 pory roku |
| <img src="../../trees/items/melissa-officinalis/thumb.webp" width="48" alt=""> | Lemon balm<br>`melissa-officinalis` | <i>Melissa officinalis</i> | kulisty | zrzucające liście | 0.8 m (0.36-1.28) | 4 pory roku |
| <img src="../../trees/items/miscanthus-sinensis-zebrinus/thumb.webp" width="48" alt=""> | Zebra grass<br>`miscanthus-sinensis-zebrinus` | <i>Miscanthus sinensis 'Zebrinus'</i> | kolumnowy | zrzucające liście | 1.6 m (0.72-2.56) | 4 pory roku |
| <img src="../../trees/items/monarda-beauty-of-cobham/thumb.webp" width="48" alt=""> | Bergamot 'Beauty of Cobham'<br>`monarda-beauty-of-cobham` | <i>Monarda fistulosa 'Beauty of Cobham'</i> | kolumnowy | zrzucające liście | 0.9 m (0.41-1.44) | 4 pory roku |
| <img src="../../trees/items/monarda-gardenview-scarlet/thumb.webp" width="48" alt=""> | Bergamot 'Gardenview Scarlet'<br>`monarda-gardenview-scarlet` | <i>Monarda fistulosa 'Gardenview Scarlet'</i> | kulisty | zrzucające liście | 0.8 m (0.36-1.28) | 4 pory roku |
| <img src="../../trees/items/musa-basjoo/thumb.webp" width="48" alt=""> | Japanese banana<br>`musa-basjoo` | <i>Musa basjoo 'Dajiao'</i> | palma | zimozielone | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/myrtus-communis/thumb.webp" width="48" alt=""> | Common myrtle<br>`myrtus-communis` | <i>Myrtus communis</i> | kulisty | zimozielone | 2 m (0.9-3.2) | 4 pory roku |
| <img src="../../trees/items/myrtus-communis-variegata/thumb.webp" width="48" alt=""> | Variegated myrtle<br>`myrtus-communis-variegata` | <i>Myrtus communis 'Variegata'</i> | kulisty | zimozielone | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/nepeta-subsessilis/thumb.webp" width="48" alt=""> | Japanese catmint<br>`nepeta-subsessilis` | <i>Nepeta subsessilis</i> | kolumnowy | zrzucające liście | 1.2 m (0.54-1.92) | 4 pory roku |
| <img src="../../trees/items/norway-spruce/thumb.webp" width="48" alt=""> | Świerk pospolity<br>`norway-spruce` | <i>Picea abies</i> | stożkowy | zimozielone | 14 m (4-35) | 4 pory roku |
| <img src="../../trees/items/oak/thumb.webp" width="48" alt=""> | Dąb<br>`oak` | <i>Quercus robur</i> | kulisty | zrzucające liście | 9 m (4-25) | 4 pory roku |
| <img src="../../trees/items/oleander/thumb.webp" width="48" alt=""> | Oleander pospolity<br>`oleander` | <i>Nerium oleander</i> | kulisty | zimozielone | 3 m (1-6) | 4 pory roku |
| <img src="../../trees/items/olive/thumb.webp" width="48" alt=""> | Oliwka europejska<br>`olive` | <i>Olea europaea</i> | kulisty | zimozielone | 5 m (2-12) | 4 pory roku |
| <img src="../../trees/items/origanum-vulgare/thumb.webp" width="48" alt=""> | Oregano<br>`origanum-vulgare` | <i>Origanum vulgare</i> | kulisty | zrzucające liście | 0.4 m (0.18-0.64) | 4 pory roku |
| <img src="../../trees/items/osmanthus-burkwoodii/thumb.webp" width="48" alt=""> | Burkwood osmanthus<br>`osmanthus-burkwoodii` | <i>Osmanthus x burkwoodii</i> | kulisty | zimozielone | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/panicum-virgatum-cloud-nine/thumb.webp" width="48" alt=""> | Switch grass 'Cloud Nine'<br>`panicum-virgatum-cloud-nine` | <i>Panicum virgatum 'Cloud Nine'</i> | kolumnowy | zrzucające liście | 2 m (0.9-3.2) | 4 pory roku |
| <img src="../../trees/items/panicum-virgatum-dallas-blues/thumb.webp" width="48" alt=""> | Switch grass 'Dallas Blues'<br>`panicum-virgatum-dallas-blues` | <i>Panicum virgatum 'Dallas Blues'</i> | kolumnowy | zrzucające liście | 1.7 m (0.77-2.72) | 4 pory roku |
| <img src="../../trees/items/pear-tree/thumb.webp" width="48" alt=""> | Grusza<br>`pear-tree` | <i>Pyrus communis</i> | kulisty | zrzucające liście | 6 m (3-12) | 4 pory roku |
| <img src="../../trees/items/philadelphus-coronarius/thumb.webp" width="48" alt=""> | Sweet mock orange<br>`philadelphus-coronarius` | <i>Philadelphus coronarius</i> | kulisty | zrzucające liście | 2.5 m (1.12-4) | 4 pory roku |
| <img src="../../trees/items/philadelphus-pearls-of-perfume/thumb.webp" width="48" alt=""> | Mock orange 'Pearls of Perfume'<br>`philadelphus-pearls-of-perfume` | <i>Philadelphus 'Pearls of Perfume'</i> | kolumnowy | zrzucające liście | 1.2 m (0.54-1.92) | 4 pory roku |
| <img src="../../trees/items/phlomis-russeliana/thumb.webp" width="48" alt=""> | Turkish sage<br>`phlomis-russeliana` | <i>Phlomis russeliana</i> | kulisty | zrzucające liście | 0.9 m (0.41-1.44) | 4 pory roku |
| <img src="../../trees/items/pine/thumb.webp" width="48" alt=""> | Sosna zwyczajna<br>`pine` | <i>Pinus sylvestris</i> | kulisty | zimozielone | 10 m (3-25) | 4 pory roku |
| <img src="../../trees/items/pistacia-lentiscus/thumb.webp" width="48" alt=""> | Mastic tree<br>`pistacia-lentiscus` | <i>Pistacia lentiscus</i> | kulisty | zimozielone | 2 m (0.9-3.2) | 4 pory roku |
| <img src="../../trees/items/pittosporum-heterophyllum/thumb.webp" width="48" alt=""> | Chinese pittosporum<br>`pittosporum-heterophyllum` | <i>Pittosporum heterophyllum</i> | kulisty | zimozielone | 2.5 m (1.12-4) | 4 pory roku |
| <img src="../../trees/items/prunus-cerasifera-pissardii/thumb.webp" width="48" alt=""> | Purple-leaf plum<br>`prunus-cerasifera-pissardii` | <i>Prunus cerasifera 'Pissardii'</i> | kulisty | zrzucające liście | 7 m (3.15-11.2) | 4 pory roku |
| <img src="../../trees/items/prunus-domestica-mirabelle/thumb.webp" width="48" alt=""> | Mirabelle plum<br>`prunus-domestica-mirabelle` | <i>Prunus domestica 'Mirabelle de Nancy'</i> | kulisty | zrzucające liście | 6 m (2.7-9.6) | 4 pory roku |
| <img src="../../trees/items/prunus-laurocerasus-otto-luyken/thumb.webp" width="48" alt=""> | Cherry laurel 'Otto Luyken'<br>`prunus-laurocerasus-otto-luyken` | <i>Prunus laurocerasus 'Otto Luyken'</i> | kulisty | zimozielone | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/rheum-rhabarbarum-victoria/thumb.webp" width="48" alt=""> | Rhubarb 'Victoria'<br>`rheum-rhabarbarum-victoria` | <i>Rheum rhabarbarum 'Victoria'</i> | kulisty | zrzucające liście | 0.6 m (0.27-0.96) | 4 pory roku |
| <img src="../../trees/items/ribes-nigrum/thumb.webp" width="48" alt=""> | Blackcurrant<br>`ribes-nigrum` | <i>Ribes nigrum</i> | kulisty | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/ribes-rubrum/thumb.webp" width="48" alt=""> | Redcurrant<br>`ribes-rubrum` | <i>Ribes rubrum</i> | kulisty | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/ribes-uva-crispa/thumb.webp" width="48" alt=""> | Gooseberry<br>`ribes-uva-crispa` | <i>Ribes uva-crispa</i> | kulisty | zrzucające liście | 1 m (0.45-1.6) | 4 pory roku |
| <img src="../../trees/items/rosa-canina/thumb.webp" width="48" alt=""> | Dog rose<br>`rosa-canina` | <i>Rosa canina</i> | kulisty | zrzucające liście | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/rosa-damascena-trigintipetala/thumb.webp" width="48" alt=""> | Damask rose<br>`rosa-damascena-trigintipetala` | <i>Rosa x damascena 'Trigintipetala'</i> | kulisty | zrzucające liście | 1.8 m (0.81-2.88) | 4 pory roku |
| <img src="../../trees/items/rosa-rugosa-roseraie-de-lhay/thumb.webp" width="48" alt=""> | Rugosa rose 'Roseraie de l'Hay'<br>`rosa-rugosa-roseraie-de-lhay` | <i>Rosa rugosa 'Roseraie de l'Hay'</i> | kulisty | zrzucające liście | 2 m (0.9-3.2) | 4 pory roku |
| <img src="../../trees/items/rosmarinus-prostratus/thumb.webp" width="48" alt=""> | Creeping rosemary<br>`rosmarinus-prostratus` | <i>Rosmarinus officinalis 'Prostratus'</i> | kulisty | zimozielone | 0.6 m (0.27-0.96) | 4 pory roku |
| <img src="../../trees/items/rumex-acetosa/thumb.webp" width="48" alt=""> | Common sorrel<br>`rumex-acetosa` | <i>Rumex acetosa</i> | kulisty | zrzucające liście | 0.3 m (0.14-0.48) | 4 pory roku |
| <img src="../../trees/items/rumex-sanguineus/thumb.webp" width="48" alt=""> | Bloody dock<br>`rumex-sanguineus` | <i>Rumex sanguineus</i> | kulisty | zrzucające liście | 0.4 m (0.18-0.64) | 4 pory roku |
| <img src="../../trees/items/salvia-amethyst-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Amethyst Lips'<br>`salvia-amethyst-lips` | <i>Salvia microphylla 'Amethyst Lips'</i> | kulisty | zrzucające liście | 0.9 m (0.41-1.44) | 4 pory roku |
| <img src="../../trees/items/salvia-bordeaux/thumb.webp" width="48" alt=""> | Shrubby sage 'Bordeaux'<br>`salvia-bordeaux` | <i>Salvia microphylla 'Bordeaux'</i> | kolumnowy | zrzucające liście | 1 m (0.45-1.6) | 4 pory roku |
| <img src="../../trees/items/salvia-hot-lips/thumb.webp" width="48" alt=""> | Shrubby sage 'Hot Lips'<br>`salvia-hot-lips` | <i>Salvia microphylla 'Hot Lips'</i> | kulisty | zrzucające liście | 0.9 m (0.41-1.44) | 4 pory roku |
| <img src="../../trees/items/salvia-la-siesta/thumb.webp" width="48" alt=""> | Shrubby sage 'La Siesta'<br>`salvia-la-siesta` | <i>Salvia microphylla 'La Siesta'</i> | kulisty | zrzucające liście | 0.7 m (0.32-1.12) | 4 pory roku |
| <img src="../../trees/items/salvia-officinalis-purpurascens/thumb.webp" width="48" alt=""> | Purple sage<br>`salvia-officinalis-purpurascens` | <i>Salvia officinalis 'Purpurascens'</i> | kulisty | zimozielone | 0.5 m (0.23-0.8) | 4 pory roku |
| <img src="../../trees/items/salvia-sclarea/thumb.webp" width="48" alt=""> | Clary sage<br>`salvia-sclarea` | <i>Salvia sclarea</i> | kolumnowy | zrzucające liście | 1 m (0.45-1.6) | 4 pory roku |
| <img src="../../trees/items/salvia-spathacea/thumb.webp" width="48" alt=""> | Hummingbird sage<br>`salvia-spathacea` | <i>Salvia spathacea</i> | kulisty | zrzucające liście | 0.7 m (0.32-1.12) | 4 pory roku |
| <img src="../../trees/items/sambucus-nigra-black-lace/thumb.webp" width="48" alt=""> | Black elder 'Black Lace'<br>`sambucus-nigra-black-lace` | <i>Sambucus nigra 'Black Lace'</i> | kulisty | zrzucające liście | 2.5 m (1.12-4) | 4 pory roku |
| <img src="../../trees/items/silver-fir/thumb.webp" width="48" alt=""> | Jodła pospolita<br>`silver-fir` | <i>Abies alba</i> | stożkowy | zimozielone | 16 m (4-40) | 4 pory roku |
| <img src="../../trees/items/stipa-gigantea/thumb.webp" width="48" alt=""> | Giant feather grass<br>`stipa-gigantea` | <i>Stipa gigantea</i> | kolumnowy | zimozielone | 2 m (0.9-3.2) | 4 pory roku |
| <img src="../../trees/items/stone-pine/thumb.webp" width="48" alt=""> | Pinia<br>`stone-pine` | <i>Pinus pinea</i> | kulisty | zimozielone | 12 m (4-25) | 4 pory roku |
| <img src="../../trees/items/syringa-microphylla-superba/thumb.webp" width="48" alt=""> | Littleleaf lilac<br>`syringa-microphylla-superba` | <i>Syringa microphylla 'Superba'</i> | kulisty | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/syringa-vulgaris/thumb.webp" width="48" alt=""> | Common lilac<br>`syringa-vulgaris` | <i>Syringa vulgaris</i> | kulisty | zrzucające liście | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/verbascum-olympicum/thumb.webp" width="48" alt=""> | Olympian mullein<br>`verbascum-olympicum` | <i>Verbascum olympicum</i> | kolumnowy | zimozielone | 1.8 m (0.81-2.88) | 4 pory roku |
| <img src="../../trees/items/verbascum-phlomoides-spica/thumb.webp" width="48" alt=""> | Orange mullein 'Spica'<br>`verbascum-phlomoides-spica` | <i>Verbascum phlomoides 'Spica'</i> | kolumnowy | zrzucające liście | 1.5 m (0.68-2.4) | 4 pory roku |
| <img src="../../trees/items/viburnum-rhytidophyllum/thumb.webp" width="48" alt=""> | Leatherleaf viburnum<br>`viburnum-rhytidophyllum` | <i>Viburnum rhytidophyllum</i> | kulisty | zimozielone | 3.5 m (1.57-5.6) | 4 pory roku |
| <img src="../../trees/items/viburnum-tinus/thumb.webp" width="48" alt=""> | Laurustinus<br>`viburnum-tinus` | <i>Viburnum tinus</i> | kulisty | zimozielone | 2.5 m (1.12-4) | 4 pory roku |
| <img src="../../trees/items/vinca-major/thumb.webp" width="48" alt=""> | Greater periwinkle<br>`vinca-major` | <i>Vinca major</i> | kulisty | zimozielone | 0.3 m (0.14-0.48) | 4 pory roku |
| <img src="../../trees/items/vinca-minor/thumb.webp" width="48" alt=""> | Lesser periwinkle<br>`vinca-minor` | <i>Vinca minor</i> | kulisty | zimozielone | 0.25 m (0.11-0.4) | 4 pory roku |
| <img src="../../trees/items/vitex-agnus-castus/thumb.webp" width="48" alt=""> | Chaste tree<br>`vitex-agnus-castus` | <i>Vitex agnus-castus</i> | kulisty | zrzucające liście | 3 m (1.35-4.8) | 4 pory roku |
| <img src="../../trees/items/vitis-vinifera/thumb.webp" width="48" alt=""> | Grapevine<br>`vitis-vinifera` | <i>Vitis vinifera</i> | kolumnowy | zrzucające liście | 5 m (2.25-8) | 4 pory roku |
| <img src="../../trees/items/water-lily/thumb.webp" width="48" alt=""> | Lilia wodna<br>`water-lily` | <i>Nymphaea</i> | pływający | zrzucające liście | 0.15 m (0.08-0.3) | 4 pory roku |
| <img src="../../trees/items/weeping-willow/thumb.webp" width="48" alt=""> | Wierzba płacząca<br>`weeping-willow` | <i>Salix babylonica</i> | płaczący | zrzucające liście | 10 m (5-18) | 4 pory roku |
| <img src="../../trees/items/yew/thumb.webp" width="48" alt=""> | Cis<br>`yew` | <i>Taxus baccata</i> | kolumnowy | zimozielone | 6 m (1.5-15) | 4 pory roku |

</details>

<details>
<summary><b>Obiekty</b> (114)</summary>

|  | Id | Obiekt | Kategoria | Szerokość x głębokość x wysokość | Części |
|---|---|---|---|---|---|
| <img src="../../objects/items/snowman/thumb.webp" width="48" alt=""> | `snowman` | Bałwan | dekoracja | 1.45 x 0.86 x 1.77 m | 15 |
| <img src="../../objects/items/christmas-tree/thumb.webp" width="48" alt=""> | `christmas-tree` | Choinka | dekoracja | 1.54 x 1.5 x 2.32 m | 35 |
| <img src="../../objects/items/jack-o-lantern/thumb.webp" width="48" alt=""> | `jack-o-lantern` | Dynia na Halloween | dekoracja | 0.5 x 0.51 x 0.5 m | 13 |
| <img src="../../objects/items/rug/thumb.webp" width="48" alt=""> | `rug` | Dywan | dekoracja | 2 x 1.4 x 0.01 m | 2 |
| <img src="../../objects/items/easter-basket/thumb.webp" width="48" alt=""> | `easter-basket` | Koszyk z pisankami | dekoracja | 0.52 x 0.5 x 0.52 m | 20 |
| <img src="../../objects/items/floor-lamp/thumb.webp" width="48" alt=""> | `floor-lamp` | Lampa podłogowa | dekoracja | 0.4 x 0.4 x 1.68 m | 3 |
| <img src="../../objects/items/table-lamp/thumb.webp" width="48" alt=""> | `table-lamp` | Lampka nocna | dekoracja | 0.28 x 0.28 x 0.5 m | 4 |
| <img src="../../objects/items/mirror/thumb.webp" width="48" alt=""> | `mirror` | Lustro stojące | dekoracja | 0.6 x 0.67 x 1.69 m | 3 |
| <img src="../../objects/items/piano/thumb.webp" width="48" alt=""> | `piano` | Pianino | dekoracja | 1.5 x 0.6 x 1.25 m | 5 |
| <img src="../../objects/items/christmas-presents/thumb.webp" width="48" alt=""> | `christmas-presents` | Prezenty świąteczne | dekoracja | 0.93 x 0.72 x 0.49 m | 12 |
| <img src="../../objects/items/plant-pot/thumb.webp" width="48" alt=""> | `plant-pot` | Roślina w doniczce | dekoracja | 0.62 x 0.62 x 1.18 m | 3 |
| <img src="../../objects/items/light-reindeer/thumb.webp" width="48" alt=""> | `light-reindeer` | Świecący renifer | dekoracja | 0.71 x 1.32 x 1.83 m | 15 |
| <img src="../../objects/items/blink-outdoor-4/thumb.webp" width="48" alt=""> | `blink-outdoor-4` | Blink Outdoor 4 | kamera | 0.07 x 0.09 x 0.07 m | 4 |
| <img src="../../objects/items/eufy-video-doorbell-e340/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-e340` | eufy Video Doorbell E340 | kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufy-video-doorbell-s330/thumb.webp" width="48" alt=""> | `eufy-video-doorbell-s330` | eufy Video Doorbell S330 | kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/eufycam-3-s330/thumb.webp" width="48" alt=""> | `eufycam-3-s330` | eufyCam 3 (S330) | kamera | 0.09 x 0.09 x 0.1 m | 4 |
| <img src="../../objects/items/ezviz-c8c/thumb.webp" width="48" alt=""> | `ezviz-c8c` | EZVIZ C8c | kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/ezviz-h8c/thumb.webp" width="48" alt=""> | `ezviz-h8c` | EZVIZ H8c | kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/nest-cam-battery/thumb.webp" width="48" alt=""> | `nest-cam-battery` | Google Nest Cam (akumulator) | kamera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/nest-cam-indoor-wired/thumb.webp" width="48" alt=""> | `nest-cam-indoor-wired` | Google Nest Cam Indoor (wired, 3rd gen) | kamera | 0.08 x 0.09 x 0.08 m | 3 |
| <img src="../../objects/items/camera-dome/thumb.webp" width="48" alt=""> | `camera-dome` | Kamera kopułkowa | kamera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/camera-fisheye/thumb.webp" width="48" alt=""> | `camera-fisheye` | Kamera sufitowa typu rybie oko | kamera | 0.12 x 0.12 x 0.05 m | 2 |
| <img src="../../objects/items/camera-bullet/thumb.webp" width="48" alt=""> | `camera-bullet` | Kamera tubowa | kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/camera-turret/thumb.webp" width="48" alt=""> | `camera-turret` | Kamera turret | kamera | 0.12 x 0.13 x 0.12 m | 3 |
| <img src="../../objects/items/camera-pan-tilt/thumb.webp" width="48" alt=""> | `camera-pan-tilt` | Obrotowa kamera wewnętrzna | kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/reolink-duo-2/thumb.webp" width="48" alt=""> | `reolink-duo-2` | Reolink Duo 2 (WiFi / akumulator) | kamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2-poe` | Reolink Duo 2 PoE | kamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-2v-poe/thumb.webp" width="48" alt=""> | `reolink-duo-2v-poe` | Reolink Duo 2V PoE | kamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-duo-poe/thumb.webp" width="48" alt=""> | `reolink-duo-poe` | Reolink Duo PoE | kamera | 0.21 x 0.13 x 0.12 m | 6 |
| <img src="../../objects/items/reolink-rlc-510a/thumb.webp" width="48" alt=""> | `reolink-rlc-510a` | Reolink RLC-510A | kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-rlc-520a/thumb.webp" width="48" alt=""> | `reolink-rlc-520a` | Reolink RLC-520A | kamera | 0.14 x 0.14 x 0.11 m | 2 |
| <img src="../../objects/items/reolink-rlc-810a/thumb.webp" width="48" alt=""> | `reolink-rlc-810a` | Reolink RLC-810A | kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/reolink-video-doorbell-battery/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-battery` | Reolink Video Doorbell Battery | kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/reolink-video-doorbell-poe/thumb.webp" width="48" alt=""> | `reolink-video-doorbell-poe` | Reolink Video Doorbell PoE | kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-battery-doorbell-pro/thumb.webp" width="48" alt=""> | `ring-battery-doorbell-pro` | Ring Battery Doorbell Pro | kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/ring-outdoor-cam/thumb.webp" width="48" alt=""> | `ring-outdoor-cam` | Ring Outdoor Cam (Stick Up Cam) | kamera | 0.07 x 0.09 x 0.08 m | 4 |
| <img src="../../objects/items/ring-spotlight-cam-plus/thumb.webp" width="48" alt=""> | `ring-spotlight-cam-plus` | Ring Spotlight Cam Plus | kamera | 0.11 x 0.09 x 0.11 m | 5 |
| <img src="../../objects/items/tapo-c200/thumb.webp" width="48" alt=""> | `tapo-c200` | Tapo C200 | kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/tapo-c500/thumb.webp" width="48" alt=""> | `tapo-c500` | Tapo C500 | kamera | 0.09 x 0.1 x 0.12 m | 3 |
| <img src="../../objects/items/unifi-g4-bullet/thumb.webp" width="48" alt=""> | `unifi-g4-bullet` | UniFi G4 Bullet | kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g4-doorbell-pro/thumb.webp" width="48" alt=""> | `unifi-g4-doorbell-pro` | UniFi G4 Doorbell Pro | kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/unifi-g4-pro/thumb.webp" width="48" alt=""> | `unifi-g4-pro` | UniFi G4 Pro | kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/unifi-g5-bullet/thumb.webp" width="48" alt=""> | `unifi-g5-bullet` | UniFi G5 Bullet | kamera | 0.09 x 0.24 x 0.13 m | 5 |
| <img src="../../objects/items/video-doorbell/thumb.webp" width="48" alt=""> | `video-doorbell` | Wideodzwonek | kamera | 0.05 x 0.03 x 0.13 m | 3 |
| <img src="../../objects/items/planter/thumb.webp" width="48" alt=""> | `planter` | Donica | ogród | 1 x 0.4 x 0.68 m | 6 |
| <img src="../../objects/items/barbecue/thumb.webp" width="48" alt=""> | `barbecue` | Grill ogrodowy | ogród | 0.91 x 0.5 x 1.17 m | 9 |
| <img src="../../objects/items/garden-chair/thumb.webp" width="48" alt=""> | `garden-chair` | Krzesło ogrodowe | ogród | 0.5 x 0.5 x 0.89 m | 8 |
| <img src="../../objects/items/sun-lounger/thumb.webp" width="48" alt=""> | `sun-lounger` | Leżak | ogród | 0.66 x 1.86 x 0.72 m | 6 |
| <img src="../../objects/items/parasol/thumb.webp" width="48" alt=""> | `parasol` | Parasol ogrodowy | ogród | 2.6 x 2.6 x 2.45 m | 3 |
| <img src="../../objects/items/garden-table/thumb.webp" width="48" alt=""> | `garden-table` | Stół ogrodowy | ogród | 1.5 x 0.9 x 0.74 m | 5 |
| <img src="../../objects/items/chest-of-drawers/thumb.webp" width="48" alt=""> | `chest-of-drawers` | Komoda | przechowywanie | 0.9 x 0.48 x 0.85 m | 11 |
| <img src="../../objects/items/sideboard/thumb.webp" width="48" alt=""> | `sideboard` | Kredens | przechowywanie | 1.6 x 0.48 x 0.8 m | 13 |
| <img src="../../objects/items/wall-shelf/thumb.webp" width="48" alt=""> | `wall-shelf` | Półka ścienna | przechowywanie | 1 x 0.25 x 1.8 m | 6 |
| <img src="../../objects/items/bookcase/thumb.webp" width="48" alt=""> | `bookcase` | Regał na książki | przechowywanie | 0.8 x 0.32 x 2 m | 18 |
| <img src="../../objects/items/wardrobe/thumb.webp" width="48" alt=""> | `wardrobe` | Szafa | przechowywanie | 1.2 x 0.6 x 2.1 m | 5 |
| <img src="../../objects/items/kitchen-base-cabinet/thumb.webp" width="48" alt=""> | `kitchen-base-cabinet` | Szafka dolna kuchenna | przechowywanie | 0.6 x 0.62 x 0.9 m | 9 |
| <img src="../../objects/items/bedside-table/thumb.webp" width="48" alt=""> | `bedside-table` | Szafka nocna | przechowywanie | 0.45 x 0.43 x 0.54 m | 9 |
| <img src="../../objects/items/tv-stand/thumb.webp" width="48" alt=""> | `tv-stand` | Szafka RTV | przechowywanie | 1.6 x 0.41 x 0.46 m | 4 |
| <img src="../../objects/items/kitchen-wall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-wall-cabinet` | Szafka wisząca kuchenna | przechowywanie | 0.6 x 0.38 x 2.15 m | 5 |
| <img src="../../objects/items/kitchen-sink-unit/thumb.webp" width="48" alt=""> | `kitchen-sink-unit` | Szafka zlewozmywakowa | przechowywanie | 1.2 x 0.62 x 1.16 m | 11 |
| <img src="../../objects/items/kitchen-tall-cabinet/thumb.webp" width="48" alt=""> | `kitchen-tall-cabinet` | Słupek kuchenny | przechowywanie | 0.6 x 0.61 x 2.15 m | 6 |
| <img src="../../objects/items/kitchen-island/thumb.webp" width="48" alt=""> | `kitchen-island` | Wyspa kuchenna | przechowywanie | 2 x 1 x 0.94 m | 9 |
| <img src="../../objects/items/shower/thumb.webp" width="48" alt=""> | `shower` | Prysznic | sanitariaty | 0.9 x 0.9 x 2.2 m | 6 |
| <img src="../../objects/items/vanity-unit/thumb.webp" width="48" alt=""> | `vanity-unit` | Szafka pod umywalkę | sanitariaty | 0.8 x 0.5 x 2.1 m | 10 |
| <img src="../../objects/items/toilet/thumb.webp" width="48" alt=""> | `toilet` | Toaleta | sanitariaty | 0.36 x 0.58 x 0.82 m | 4 |
| <img src="../../objects/items/washbasin/thumb.webp" width="48" alt=""> | `washbasin` | Umywalka | sanitariaty | 0.56 x 0.44 x 1.04 m | 5 |
| <img src="../../objects/items/bathtub/thumb.webp" width="48" alt=""> | `bathtub` | Wanna | sanitariaty | 0.75 x 1.7 x 0.75 m | 4 |
| <img src="../../objects/items/armchair/thumb.webp" width="48" alt=""> | `armchair` | Fotel | siedzisko | 0.84 x 0.84 x 0.6 m | 5 |
| <img src="../../objects/items/gaming-chair/thumb.webp" width="48" alt=""> | `gaming-chair` | Fotel gamingowy | siedzisko | 0.68 x 0.71 x 1.34 m | 18 |
| <img src="../../objects/items/bar-stool/thumb.webp" width="48" alt=""> | `bar-stool` | Hoker | siedzisko | 0.42 x 0.42 x 0.76 m | 4 |
| <img src="../../objects/items/chair/thumb.webp" width="48" alt=""> | `chair` | Krzesło | siedzisko | 0.42 x 0.42 x 0.9 m | 7 |
| <img src="../../objects/items/office-chair/thumb.webp" width="48" alt=""> | `office-chair` | Krzesło biurowe | siedzisko | 0.64 x 0.64 x 1.1 m | 13 |
| <img src="../../objects/items/sofa-2-seats/thumb.webp" width="48" alt=""> | `sofa-2-seats` | Sofa 2-osobowa | siedzisko | 1.5 x 0.9 x 0.58 m | 7 |
| <img src="../../objects/items/sofa-3-seats/thumb.webp" width="48" alt=""> | `sofa-3-seats` | Sofa 3-osobowa | siedzisko | 2.1 x 0.9 x 0.58 m | 8 |
| <img src="../../objects/items/stool/thumb.webp" width="48" alt=""> | `stool` | Taboret | siedzisko | 0.34 x 0.34 x 0.46 m | 5 |
| <img src="../../objects/items/bench/thumb.webp" width="48" alt=""> | `bench` | Ławka | siedzisko | 1.4 x 0.36 x 0.47 m | 5 |
| <img src="../../objects/items/wine-cooler/thumb.webp" width="48" alt=""> | `wine-cooler` | Chłodziarka do wina | sprzęt AGD | 0.6 x 0.6 x 0.85 m | 8 |
| <img src="../../objects/items/keyboard/thumb.webp" width="48" alt=""> | `keyboard` | Klawiatura | sprzęt AGD | 0.44 x 0.14 x 0.03 m | 2 |
| <img src="../../objects/items/computer/thumb.webp" width="48" alt=""> | `computer` | Komputer | sprzęt AGD | 0.91 x 0.44 x 0.49 m | 9 |
| <img src="../../objects/items/cooker/thumb.webp" width="48" alt=""> | `cooker` | Kuchenka | sprzęt AGD | 0.6 x 0.64 x 0.95 m | 15 |
| <img src="../../objects/items/laptop/thumb.webp" width="48" alt=""> | `laptop` | Laptop | sprzęt AGD | 0.34 x 0.29 x 0.23 m | 4 |
| <img src="../../objects/items/fridge/thumb.webp" width="48" alt=""> | `fridge` | Lodówka | sprzęt AGD | 0.6 x 0.67 x 1.85 m | 10 |
| <img src="../../objects/items/american-fridge/thumb.webp" width="48" alt=""> | `american-fridge` | Lodówka side by side | sprzęt AGD | 0.91 x 0.75 x 1.78 m | 10 |
| <img src="../../objects/items/microwave/thumb.webp" width="48" alt=""> | `microwave` | Mikrofalówka | sprzęt AGD | 0.48 x 0.37 x 0.28 m | 3 |
| <img src="../../objects/items/monitor/thumb.webp" width="48" alt=""> | `monitor` | Monitor | sprzęt AGD | 0.62 x 0.18 x 0.49 m | 4 |
| <img src="../../objects/items/mouse/thumb.webp" width="48" alt=""> | `mouse` | Myszka | sprzęt AGD | 0.06 x 0.1 x 0.04 m | 2 |
| <img src="../../objects/items/nintendo-switch/thumb.webp" width="48" alt=""> | `nintendo-switch` | Nintendo Switch | sprzęt AGD | 0.21 x 0.06 x 0.16 m | 6 |
| <img src="../../objects/items/nintendo-switch-2/thumb.webp" width="48" alt=""> | `nintendo-switch-2` | Nintendo Switch 2 | sprzęt AGD | 0.25 x 0.07 x 0.17 m | 8 |
| <img src="../../objects/items/nintendo-wii/thumb.webp" width="48" alt=""> | `nintendo-wii` | Nintendo Wii | sprzęt AGD | 0.09 x 0.21 x 0.18 m | 3 |
| <img src="../../objects/items/nintendo-wii-u/thumb.webp" width="48" alt=""> | `nintendo-wii-u` | Nintendo Wii U | sprzęt AGD | 0.27 x 0.17 x 0.05 m | 3 |
| <img src="../../objects/items/pc-tower/thumb.webp" width="48" alt=""> | `pc-tower` | Obudowa PC | sprzęt AGD | 0.2 x 0.44 x 0.45 m | 3 |
| <img src="../../objects/items/extractor-hood/thumb.webp" width="48" alt=""> | `extractor-hood` | Okap | sprzęt AGD | 0.6 x 0.5 x 2.43 m | 3 |
| <img src="../../objects/items/oven/thumb.webp" width="48" alt=""> | `oven` | Piekarnik | sprzęt AGD | 0.6 x 0.6 x 0.6 m | 4 |
| <img src="../../objects/items/playstation-4/thumb.webp" width="48" alt=""> | `playstation-4` | PlayStation 4 | sprzęt AGD | 0.28 x 0.3 x 0.06 m | 3 |
| <img src="../../objects/items/playstation-5/thumb.webp" width="48" alt=""> | `playstation-5` | PlayStation 5 | sprzęt AGD | 0.16 x 0.26 x 0.41 m | 5 |
| <img src="../../objects/items/washing-machine/thumb.webp" width="48" alt=""> | `washing-machine` | Pralka | sprzęt AGD | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/cooktop/thumb.webp" width="48" alt=""> | `cooktop` | Płyta grzewcza | sprzęt AGD | 0.6 x 0.52 x 0.01 m | 5 |
| <img src="../../objects/items/tumble-dryer/thumb.webp" width="48" alt=""> | `tumble-dryer` | Suszarka | sprzęt AGD | 0.6 x 0.66 x 0.85 m | 5 |
| <img src="../../objects/items/television/thumb.webp" width="48" alt=""> | `television` | Telewizor | sprzęt AGD | 1.24 x 0.22 x 0.82 m | 4 |
| <img src="../../objects/items/wall-tv/thumb.webp" width="48" alt=""> | `wall-tv` | Telewizor ścienny | sprzęt AGD | 1.44 x 0.09 x 1.72 m | 3 |
| <img src="../../objects/items/xbox-series-s/thumb.webp" width="48" alt=""> | `xbox-series-s` | Xbox Series S | sprzęt AGD | 0.07 x 0.15 x 0.28 m | 3 |
| <img src="../../objects/items/xbox-series-x/thumb.webp" width="48" alt=""> | `xbox-series-x` | Xbox Series X | sprzęt AGD | 0.15 x 0.15 x 0.31 m | 4 |
| <img src="../../objects/items/chest-freezer-large/thumb.webp" width="48" alt=""> | `chest-freezer-large` | Zamrażarka skrzyniowa (duża) | sprzęt AGD | 1.4 x 0.71 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-small/thumb.webp" width="48" alt=""> | `chest-freezer-small` | Zamrażarka skrzyniowa (mała) | sprzęt AGD | 0.55 x 0.58 x 0.85 m | 5 |
| <img src="../../objects/items/chest-freezer-medium/thumb.webp" width="48" alt=""> | `chest-freezer-medium` | Zamrażarka skrzyniowa (średnia) | sprzęt AGD | 0.95 x 0.61 x 0.85 m | 5 |
| <img src="../../objects/items/upright-freezer/thumb.webp" width="48" alt=""> | `upright-freezer` | Zamrażarka szufladowa | sprzęt AGD | 0.6 x 0.67 x 1.85 m | 9 |
| <img src="../../objects/items/dishwasher/thumb.webp" width="48" alt=""> | `dishwasher` | Zmywarka | sprzęt AGD | 0.6 x 0.64 x 0.85 m | 3 |
| <img src="../../objects/items/desk/thumb.webp" width="48" alt=""> | `desk` | Biurko | stół | 1.4 x 0.74 x 0.75 m | 10 |
| <img src="../../objects/items/round-table/thumb.webp" width="48" alt=""> | `round-table` | Okrągły stół | stół | 1.1 x 1.1 x 0.77 m | 3 |
| <img src="../../objects/items/side-table/thumb.webp" width="48" alt=""> | `side-table` | Stolik boczny | stół | 0.45 x 0.45 x 0.55 m | 3 |
| <img src="../../objects/items/coffee-table/thumb.webp" width="48" alt=""> | `coffee-table` | Stolik kawowy | stół | 1.1 x 0.6 x 0.42 m | 6 |
| <img src="../../objects/items/dining-table/thumb.webp" width="48" alt=""> | `dining-table` | Stół jadalniany | stół | 1.6 x 0.9 x 0.76 m | 5 |
| <img src="../../objects/items/double-bed/thumb.webp" width="48" alt=""> | `double-bed` | Łóżko podwójne | łóżko | 1.66 x 2.1 x 0.9 m | 6 |
| <img src="../../objects/items/single-bed/thumb.webp" width="48" alt=""> | `single-bed` | Łóżko pojedyncze | łóżko | 0.96 x 2.1 x 0.9 m | 5 |

</details>

<details>
<summary><b>Ryby</b> (3)</summary>

|  | Id | Ryba | Nazwa naukowa | Długość | Odmiany |
|---|---|---|---|---|---|
| <img src="../../pond_fish/items/comet/thumb.webp" width="48" alt=""> | `comet` | Karaś złocisty kometa | <i>Carassius auratus 'Comet'</i> | 0.18 m (0.07-0.3) | orange, sarasa, yellow, white, shubunkin |
| <img src="../../pond_fish/items/goldfish/thumb.webp" width="48" alt=""> | `goldfish` | Karaś złocisty pospolity | <i>Carassius auratus</i> | 0.25 m (0.08-0.4) | orange, sarasa, yellow, white, red-cap, black |
| <img src="../../pond_fish/items/koi/thumb.webp" width="48" alt=""> | `koi` | Karp koi | <i>Cyprinus rubrofuscus</i> | 0.5 m (0.15-0.9) | kohaku, sanke, showa, tancho, benigoi, yamabuki-ogon, platinum-ogon, kigoi, chagoi, asagi, karasugoi |

</details>

<details>
<summary><b>Ścieżki</b> (19)</summary>

|  | Ścieżka | Rodzaj | Budowa | Szerokość |
|---|---|---|---|---|
| <img src="../../paths/items/log-rounds/thumb.webp" width="48" alt=""> | Krążki drewniane<br>`log-rounds` | moduł | okrągły | 0.7 m (0.3-2) |
| <img src="../../paths/items/sleepers/thumb.webp" width="48" alt=""> | Podkłady ogrodowe<br>`sleepers` | moduł | płyta | 1.2 m (0.5-3) |
| <img src="../../paths/items/stone-slabs/thumb.webp" width="48" alt=""> | Płyty z przerwami<br>`stone-slabs` | moduł | płyta, kamień | 0.6 m (0.4-2.5) |
| <img src="../../paths/items/stepping-stones/thumb.webp" width="48" alt=""> | Stopnie japońskie<br>`stepping-stones` | moduł | okrągły, półksiężyc | 0.5 m (0.3-1.2) |
| <img src="../../paths/items/asphalt/thumb.webp" width="48" alt=""> | Asfalt<br>`asphalt` | nawierzchnia | jednolita | 3 m (0.8-12) |
| <img src="../../paths/items/concrete/thumb.webp" width="48" alt=""> | Beton<br>`concrete` | nawierzchnia | układane elementy | 3 m (0.6-12) |
| <img src="../../paths/items/dirt/thumb.webp" width="48" alt=""> | Droga gruntowa<br>`dirt` | nawierzchnia | jednolita | 3 m (0.6-12) |
| <img src="../../paths/items/tracks/thumb.webp" width="48" alt=""> | Droga trawiasta<br>`tracks` | nawierzchnia | koleiny | 3 m (1.2-10) |
| <img src="../../paths/items/bark/thumb.webp" width="48" alt=""> | Kora<br>`bark` | nawierzchnia | jednolita | 1.2 m (0.4-5) |
| <img src="../../paths/items/pavers/thumb.webp" width="48" alt=""> | Kostka brukowa<br>`pavers` | nawierzchnia | układane elementy | 3 m (0.6-12) |
| <img src="../../paths/items/hoggin/thumb.webp" width="48" alt=""> | Nawierzchnia stabilizowana<br>`hoggin` | nawierzchnia | jednolita | 2 m (0.6-10) |
| <img src="../../paths/items/brick/thumb.webp" width="48" alt=""> | Nawierzchnia z cegły<br>`brick` | nawierzchnia | układane elementy | 1.6 m (0.5-8) |
| <img src="../../paths/items/pebbles/thumb.webp" width="48" alt=""> | Otoczaki<br>`pebbles` | nawierzchnia | jednolita | 1.2 m (0.4-6) |
| <img src="../../paths/items/slabs/thumb.webp" width="48" alt=""> | Płyty wielkoformatowe<br>`slabs` | nawierzchnia | układane elementy | 1.4 m (0.6-8) |
| <img src="../../paths/items/cobbles/thumb.webp" width="48" alt=""> | Stary bruk<br>`cobbles` | nawierzchnia | układane elementy | 2.5 m (0.6-10) |
| <img src="../../paths/items/decking/thumb.webp" width="48" alt=""> | Taras drewniany<br>`decking` | nawierzchnia | układane elementy | 1.4 m (0.6-6) |
| <img src="../../paths/items/exotic-decking/thumb.webp" width="48" alt=""> | Taras z drewna egzotycznego<br>`exotic-decking` | nawierzchnia | układane elementy | 1.4 m (0.6-6) |
| <img src="../../paths/items/slate/thumb.webp" width="48" alt=""> | Tłuczeń łupkowy<br>`slate` | nawierzchnia | jednolita | 1.2 m (0.4-6) |
| <img src="../../paths/items/gravel/thumb.webp" width="48" alt=""> | Żwir<br>`gravel` | nawierzchnia | jednolita | 3 m (0.5-12) |

</details>

<details>
<summary><b>Tarasy</b> (12)</summary>

|  | Taras | Budowa | Grubość |
|---|---|---|---|
| <img src="../../terraces/items/beige-tiles/thumb.webp" width="48" alt=""> | Płytki beżowe<br>`beige-tiles` | elementy 0.45 x 0.45 m | 0.03 m |
| <img src="../../terraces/items/block-paving/thumb.webp" width="48" alt=""> | Kostka brukowa<br>`block-paving` | elementy 0.2 x 0.1 m | 0.06 m |
| <img src="../../terraces/items/composite-decking/thumb.webp" width="48" alt=""> | Deski kompozytowe<br>`composite-decking` | elementy 2.4 x 0.15 m | 0.1 m |
| <img src="../../terraces/items/concrete-slab/thumb.webp" width="48" alt=""> | Płyta betonowa<br>`concrete-slab` | elementy 3 x 3 m | 0.05 m |
| <img src="../../terraces/items/crazy-paving/thumb.webp" width="48" alt=""> | Płyty nieregularne<br>`crazy-paving` | elementy 0.55 x 0.45 m, nierówne | 0.05 m |
| <img src="../../terraces/items/exotic-decking/thumb.webp" width="48" alt=""> | Deski z drewna egzotycznego<br>`exotic-decking` | elementy 2.4 x 0.12 m | 0.12 m |
| <img src="../../terraces/items/painted/thumb.webp" width="48" alt=""> | Jednolity kolor<br>`painted` | jednolita | 0.04 m |
| <img src="../../terraces/items/porcelain-tiles/thumb.webp" width="48" alt=""> | Płytki gresowe<br>`porcelain-tiles` | elementy 0.6 x 0.6 m | 0.03 m |
| <img src="../../terraces/items/slate-tiles/thumb.webp" width="48" alt=""> | Płyty łupkowe<br>`slate-tiles` | elementy 0.8 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/terracotta-tiles/thumb.webp" width="48" alt=""> | Płytki z terakoty<br>`terracotta-tiles` | elementy 0.2 x 0.2 m | 0.03 m |
| <img src="../../terraces/items/travertine/thumb.webp" width="48" alt=""> | Płyty trawertynowe<br>`travertine` | elementy 0.6 x 0.4 m | 0.04 m |
| <img src="../../terraces/items/wood-decking/thumb.webp" width="48" alt=""> | Deski drewniane<br>`wood-decking` | elementy 2.4 x 0.15 m | 0.12 m |

</details>

<details>
<summary><b>Mury</b> (13)</summary>

|  | Mur | Budowa | Daszek |
|---|---|---|---|
| <img src="../../walls/items/brick/thumb.webp" width="48" alt=""> | Cegła<br>`brick` | elementy 0.22 x 0.07 m | tak |
| <img src="../../walls/items/concrete-block/thumb.webp" width="48" alt=""> | Bloczki betonowe<br>`concrete-block` | elementy 0.5 x 0.2 m |  |
| <img src="../../walls/items/corten/thumb.webp" width="48" alt=""> | Stal kortenowska<br>`corten` | jednolita |  |
| <img src="../../walls/items/cut-stone/thumb.webp" width="48" alt=""> | Kamień ciosany<br>`cut-stone` | elementy 0.6 x 0.3 m | tak |
| <img src="../../walls/items/dry-stone/thumb.webp" width="48" alt=""> | Kamień na sucho<br>`dry-stone` | elementy 0.34 x 0.14 m, nierówne |  |
| <img src="../../walls/items/gabion/thumb.webp" width="48" alt=""> | Gabiony<br>`gabion` | elementy 0.16 x 0.12 m, nierówne |  |
| <img src="../../walls/items/irregular-stone/thumb.webp" width="48" alt=""> | Nieregularny kamień na sucho<br>`irregular-stone` | nieregularne kamienie, około 0.3 x 0.2 m |  |
| <img src="../../walls/items/irregular-stone-mortar/thumb.webp" width="48" alt=""> | Kamień nieregularny spoinowany<br>`irregular-stone-mortar` | nieregularne kamienie, około 0.3 x 0.2 m | tak |
| <img src="../../walls/items/render/thumb.webp" width="48" alt=""> | Tynk gładki<br>`render` | jednolita | tak |
| <img src="../../walls/items/roughcast/thumb.webp" width="48" alt=""> | Tynk barankowy<br>`roughcast` | jednolita | tak |
| <img src="../../walls/items/rubble-stone/thumb.webp" width="48" alt=""> | Kamień łamany<br>`rubble-stone` | elementy 0.3 x 0.2 m, nierówne | tak |
| <img src="../../walls/items/shuttered-concrete/thumb.webp" width="48" alt=""> | Beton szalunkowy<br>`shuttered-concrete` | elementy 2.4 x 0.6 m |  |
| <img src="../../walls/items/timber-sleepers/thumb.webp" width="48" alt=""> | Podkłady drewniane<br>`timber-sleepers` | elementy 2.4 x 0.2 m |  |

</details>

<details>
<summary><b>Daszki murów</b> (9)</summary>

|  | Daszek | Budowa | Wysokość | Wysięg | Zagięte krawędzie |
|---|---|---|---|---|---|
| <img src="../../copings/items/aluminium/thumb.webp" width="48" alt=""> | Obróbka aluminiowa<br>`aluminium` | jednolita | 0.01 m | 0.03 m | 0.05 m |
| <img src="../../copings/items/brick/thumb.webp" width="48" alt=""> | Cegły na rąb<br>`brick` | elementy 0.07 x 0.6 m | 0.07 m | 0.01 m |  |
| <img src="../../copings/items/concrete/thumb.webp" width="48" alt=""> | Daszek betonowy<br>`concrete` | elementy 1 x 1 m | 0.06 m | 0.04 m |  |
| <img src="../../copings/items/corten/thumb.webp" width="48" alt=""> | Obróbka ze stali corten<br>`corten` | jednolita | 0.01 m | 0.02 m | 0.05 m |
| <img src="../../copings/items/flat-stone/thumb.webp" width="48" alt=""> | Płyty kamienne<br>`flat-stone` | elementy 0.6 x 0.6 m | 0.05 m | 0.03 m |  |
| <img src="../../copings/items/slate/thumb.webp" width="48" alt=""> | Łupek<br>`slate` | elementy 0.4 x 0.6 m | 0.02 m | 0.03 m |  |
| <img src="../../copings/items/terracotta/thumb.webp" width="48" alt=""> | Dachówki ceramiczne<br>`terracotta` | elementy 0.2 x 0.6 m | 0.04 m | 0.05 m |  |
| <img src="../../copings/items/timber/thumb.webp" width="48" alt=""> | Deska drewniana<br>`timber` | elementy 2.4 x 0.6 m | 0.04 m | 0.02 m |  |
| <img src="../../copings/items/zinc/thumb.webp" width="48" alt=""> | Obróbka cynkowa<br>`zinc` | jednolita | 0.01 m | 0.02 m | 0.04 m |

</details>

<details>
<summary><b>Ogrodzenia</b> (21)</summary>

|  | Ogrodzenie | Rodzina | Wysokość | Grubość | Słupki | Daszek |
|---|---|---|---|---|---|---|
| <img src="../../fences/items/panel/thumb.webp" width="48" alt=""> | Panele sztywne<br>`panel` | ażurowe (krata) | 1.2 m (0.5-3) | 0 m | tak |  |
| <img src="../../fences/items/iron/thumb.webp" width="48" alt=""> | Kute żelazo<br>`iron` | ażurowe (pręty) | 1.5 m (0.5-3) | 0 m | tak |  |
| <img src="../../fences/items/picket/thumb.webp" width="48" alt=""> | Płot sztachetowy<br>`picket` | ażurowe (pręty) | 1 m (0.4-2) | 0 m | tak |  |
| <img src="../../fences/items/mesh/thumb.webp" width="48" alt=""> | Siatka<br>`mesh` | ażurowe (siatka) | 1.5 m (0.5-3) | 0 m | tak |  |
| <img src="../../fences/items/composite/thumb.webp" width="48" alt=""> | Deski kompozytowe<br>`composite` | pełne | 1.8 m (0.5-3) | 0.04 m | tak |  |
| <img src="../../fences/items/wood/thumb.webp" width="48" alt=""> | Drewno<br>`wood` | pełne | 1.8 m (0.5-3) | 0.04 m | tak |  |
| <img src="../../fences/items/gabion/thumb.webp" width="48" alt=""> | Gabiony<br>`gabion` | pełne | 1 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/reed/thumb.webp" width="48" alt=""> | Mata trzcinowa<br>`reed` | pełne | 1.5 m (0.5-3) | 0.02 m | tak |  |
| <img src="../../fences/items/wall_brick/thumb.webp" width="48" alt=""> | Mur ceglany<br>`wall_brick` | pełne | 1.2 m (0.3-3) | 0.22 m |  | tak |
| <img src="../../fences/items/wall_stone/thumb.webp" width="48" alt=""> | Mur kamienny<br>`wall_stone` | pełne | 1.2 m (0.3-3) | 0.3 m |  |  |
| <img src="../../fences/items/wall/thumb.webp" width="48" alt=""> | Mur<br>`wall` | pełne | 1.2 m (0.3-3) | 0.2 m |  | tak |
| <img src="../../fences/items/hedge_wild/thumb.webp" width="48" alt=""> | Mieszany żywopłot polny<br>`hedge_wild` | żywopłot | 1.6 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_bamboo/thumb.webp" width="48" alt=""> | Żywopłot z bambusa<br>`hedge_bamboo` | żywopłot | 2.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_box/thumb.webp" width="48" alt=""> | Żywopłot z bukszpanu<br>`hedge_box` | żywopłot | 0.6 m (0.3-4) | 0.4 m |  |  |
| <img src="../../fences/items/hedge_leyland/thumb.webp" width="48" alt=""> | Żywopłot z cyprysika Leylanda<br>`hedge_leyland` | żywopłot | 2.5 m (0.3-4) | 1 m |  |  |
| <img src="../../fences/items/hedge_photinia/thumb.webp" width="48" alt=""> | Żywopłot z fotynii<br>`hedge_photinia` | żywopłot | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_hornbeam/thumb.webp" width="48" alt=""> | Żywopłot z grabu<br>`hedge_hornbeam` | żywopłot | 1.8 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_laurel/thumb.webp" width="48" alt=""> | Żywopłot z laurowiśni<br>`hedge_laurel` | żywopłot | 1.8 m (0.3-4) | 0.7 m |  |  |
| <img src="../../fences/items/hedge_privet/thumb.webp" width="48" alt=""> | Żywopłot z ligustru<br>`hedge_privet` | żywopłot | 1.5 m (0.3-4) | 0.5 m |  |  |
| <img src="../../fences/items/hedge_thuja/thumb.webp" width="48" alt=""> | Żywopłot z tui<br>`hedge_thuja` | żywopłot | 2 m (0.3-4) | 0.8 m |  |  |
| <img src="../../fences/items/hedge/thumb.webp" width="48" alt=""> | Żywopłot<br>`hedge` | żywopłot | 1.8 m (0.3-4) | 0.6 m |  |  |

</details>

<details>
<summary><b>Zraszacze</b> (11)</summary>

| Zraszacz | Marka | Strumień | Zasięg | Sektor |
|---|---|---|---|---|
| MP Rotator MP1000<br>`hunter-mp1000` | Hunter | rotacyjny | 4 m (2.5-4.5) | 90-360° |
| MP Rotator MP2000<br>`hunter-mp2000` | Hunter | rotacyjny | 5.5 m (4-6.4) | 90-360° |
| MP Rotator MP3000<br>`hunter-mp3000` | Hunter | rotacyjny | 8.5 m (6.7-9.1) | 90-360° |
| Pro-Spray PSU-04-10A<br>`hunter-psu-04-10a` | Hunter | rozpryskowy | 3 m (2.3-3) | 1-360° |
| Pro-Spray PSU-04-12A<br>`hunter-psu-04-12a` | Hunter | rozpryskowy | 3.7 m (2.8-3.7) | 1-360° |
| Pro-Spray PSU-04-15A<br>`hunter-psu-04-15a` | Hunter | rozpryskowy | 4.6 m (3.4-4.6) | 1-360° |
| Pro-Spray PSU-04-17A<br>`hunter-psu-04-17a` | Hunter | rozpryskowy | 5.2 m (3.9-5.2) | 1-360° |
| Pro-Spray PSU-04-8A<br>`hunter-psu-04-8a` | Hunter | rozpryskowy | 2.4 m (1.8-2.4) | 1-360° |
| PGJ-04<br>`hunter-pgj-04` | Hunter | turbinowy | 9 m (4.3-11.6) | 40-360° |
| PGP Ultra<br>`hunter-pgp-ultra` | Hunter | turbinowy | 11 m (4.9-14) | 50-360° |
| SRM-04<br>`hunter-srm-04` | Hunter | turbinowy | 8.5 m (4-10.7) | 40-360° |

</details>

<details>
<summary><b>Oprawy oświetleniowe</b> (8)</summary>

| Oprawa | Marka | Rodzaj | Wysokość | Głowica | Wiązka |
|---|---|---|---|---|---|
| Wall light<br>`wall` |  | kinkiet | 0.14 m | 0.12 m | w górę |
| Lamp post<br>`lamppost` |  | latarnia | 3 m | 0.26 m | w dół |
| Spike spot<br>`stake` |  | na szpikulcu | 0.35 m | 0.09 m | w górę |
| Spot<br>`spot` |  | reflektor | 0.1 m | 0.1 m | w górę |
| Bollard<br>`bollard` |  | słupek | 0.7 m | 0.12 m | w dół |
| Recessed spot<br>`recessed` |  | wpuszczana | 0.02 m | 0.12 m | w górę |
| Hue Lily<br>`hue-lily` | Philips Hue | na szpikulcu | 0.4 m | 0.08 m | w górę |
| Hue Calla<br>`hue-calla` | Philips Hue | słupek | 0.77 m | 0.11 m | w dół |

</details>

<details>
<summary><b>Panele słoneczne</b> (8)</summary>

| Moduł | Marka | Wymiary | Moc | Sprawność |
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
<summary><b>Pojazdy</b> (7)</summary>

| Sylwetka | Wymiary | Rozstaw osi | Dach |
|---|---|---|---|
| Auto miejskie<br>`city-car` | 3.85 × 1.73 × 1.5 m | 2.5 m | sztywny |
| Coupé<br>`coupe` | 4.7 × 1.85 × 1.38 m | 2.85 m | sztywny |
| Hatchback<br>`hatchback` | 4.32 × 1.8 × 1.45 m | 2.67 m | sztywny |
| Kabriolet<br>`convertible` | 4.7 × 1.85 × 1.38 m | 2.85 m | miękki dach |
| Kombi<br>`estate` | 4.75 × 1.83 × 1.46 m | 2.85 m | sztywny |
| Sedan<br>`sedan` | 4.75 × 1.83 × 1.44 m | 2.85 m | sztywny |
| SUV<br>`suv` | 4.72 × 1.89 × 1.68 m | 2.86 m | sztywny |

</details>

<details>
<summary><b>Materiały</b> (20)</summary>

|  | Materiał | Rodzina | Wykończenie |
|---|---|---|---|
| <img src="../../materials/items/white-ceramic/thumb.webp" width="48" alt=""> | Biała ceramika<br>`white-ceramic` | ceramika | błyszczące |
| <img src="../../materials/items/oak-boards/thumb.webp" width="48" alt=""> | Deski dębowe<br>`oak-boards` | drewno | matowe |
| <img src="../../materials/items/light-oak/thumb.webp" width="48" alt=""> | Jasny dąb<br>`light-oak` | drewno | matowe |
| <img src="../../materials/items/walnut/thumb.webp" width="48" alt=""> | Orzech<br>`walnut` | drewno | matowe |
| <img src="../../materials/items/rattan/thumb.webp" width="48" alt=""> | Rattan<br>`rattan` | drewno | matowe |
| <img src="../../materials/items/pine/thumb.webp" width="48" alt=""> | Sosna<br>`pine` | drewno | matowe |
| <img src="../../materials/items/white-lacquer/thumb.webp" width="48" alt=""> | Biały lakier<br>`white-lacquer` | farba | błyszczące |
| <img src="../../materials/items/black-lacquer/thumb.webp" width="48" alt=""> | Czarny lakier<br>`black-lacquer` | farba | błyszczące |
| <img src="../../materials/items/white-marble/thumb.webp" width="48" alt=""> | Biały marmur<br>`white-marble` | kamień | błyszczące |
| <img src="../../materials/items/black-granite/thumb.webp" width="48" alt=""> | Czarny granit<br>`black-granite` | kamień | błyszczące |
| <img src="../../materials/items/black-metal/thumb.webp" width="48" alt=""> | Czarny matowy metal<br>`black-metal` | metal | matowe, metaliczne |
| <img src="../../materials/items/brass/thumb.webp" width="48" alt=""> | Mosiądz<br>`brass` | metal | błyszczące, metaliczne |
| <img src="../../materials/items/brushed-steel/thumb.webp" width="48" alt=""> | Szczotkowana stal<br>`brushed-steel` | metal | satynowe, metaliczne |
| <img src="../../materials/items/black-leather/thumb.webp" width="48" alt=""> | Czarna skóra<br>`black-leather` | skóra | satynowe |
| <img src="../../materials/items/cognac-leather/thumb.webp" width="48" alt=""> | Skóra koniakowa<br>`cognac-leather` | skóra | satynowe |
| <img src="../../materials/items/beige-linen/thumb.webp" width="48" alt=""> | Beżowy len<br>`beige-linen` | tkanina | matowe |
| <img src="../../materials/items/blue-velvet/thumb.webp" width="48" alt=""> | Niebieski welur<br>`blue-velvet` | tkanina | matowe |
| <img src="../../materials/items/grey-fabric/thumb.webp" width="48" alt=""> | Szara tkanina<br>`grey-fabric` | tkanina | matowe |
| <img src="../../materials/items/green-velvet/thumb.webp" width="48" alt=""> | Zielony welur<br>`green-velvet` | tkanina | matowe |
| <img src="../../materials/items/white-plastic/thumb.webp" width="48" alt=""> | Biały plastik<br>`white-plastic` | tworzywo | satynowe |

</details>

<!-- catalog:end -->

## Rozwój

```
pip install -r requirements.txt
pre-commit install                       # same checks as the CI, before each commit
python scripts/validate.py               # schemas and rules
python scripts/render_previews.py        # pictures of the entries that have none
pytest --cov=scripts --cov=client --cov-fail-under=100
```

## Licencja

Dane i obrazy katalogu: CC BY 4.0. Skrypty i schematy: MIT. Zobacz
[LICENSE.md](../../LICENSE.md).
