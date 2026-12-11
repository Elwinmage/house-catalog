"""Write the lists of the catalog into README.md and into its translations.

The trees, the objects, the fish, the paths, the terraces, the walls, the copings and the
fences, the sprinklers, the light fittings, the solar panels, the vehicles and the materials of the catalog are listed, with their pictures, between two markers of the
README; the rest of the file is left alone:

    <!-- catalog:begin -->
    ...generated...
    <!-- catalog:end -->

    python scripts/readme_catalog.py [--root .] [--check]

README.md is written in English; every doc/<lang>/README.<lang>.md that exists
gets the same lists in its own language (labels from TEXTS, names from the
catalog, English where an entry has no name in that language).

--check writes nothing and fails when a README is not up to date.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "client"))

from catalog import folders, read_json
from house_catalog_rules import SEASONS, object_size

BEGIN = "<!-- catalog:begin -->"
END = "<!-- catalog:end -->"

# Size of the pictures in the tables, in pixels
THUMB_WIDTH = 48

# Languages of the translations, each in doc/<lang>/README.<lang>.md
LANGUAGES = ("fr", "es", "de", "pl", "pt", "it", "nl")

# Labels of the lists: titles, columns (h.*) and the values written out in words
TEXTS: dict[str, dict[str, str]] = {
    "en": {
        "trees": "Trees",
        "objects": "Objects",
        "fish": "Fish",
        "paths": "Paths",
        "terraces": "Terraces",
        "walls": "Walls",
        "copings": "Copings",
        "fences": "Fences",
        "sprinklers": "Sprinklers",
        "lights": "Light fittings",
        "solar": "Solar panels",
        "vehicles": "Vehicles",
        "content": "Catalog content",
        "h.id": "Id",
        "h.tree": "Tree",
        "h.botanical": "Botanical name",
        "h.shape": "Shape",
        "h.foliage": "Foliage",
        "h.height": "Height",
        "h.seasons": "Seasons",
        "h.object": "Object",
        "h.category": "Category",
        "h.size": "Width x depth x height",
        "h.parts": "Parts",
        "h.fish": "Fish",
        "h.scientific": "Scientific name",
        "h.length": "Length",
        "h.varieties": "Varieties",
        "h.path": "Path",
        "h.kind": "Kind",
        "h.made_of": "Made of",
        "h.width": "Width",
        "h.terrace": "Terrace",
        "h.thickness": "Thickness",
        "h.wall": "Wall",
        "h.coping": "Coping",
        "h.overhang": "Overhang",
        "h.folded": "Folded edges",
        "h.fence": "Fence",
        "h.family": "Family",
        "h.posts": "Posts",
        "h.sprinkler": "Sprinkler",
        "h.brand": "Brand",
        "h.throw": "Throw",
        "h.reach": "Reach",
        "h.arc": "Arc",
        "h.fitting": "Fitting",
        "h.head": "Head",
        "h.beam": "Beam",
        "h.module": "Module",
        "h.size2": "Size",
        "h.power": "Power",
        "h.efficiency": "Efficiency",
        "h.silhouette": "Silhouette",
        "h.wheelbase": "Wheelbase",
        "h.roof": "Roof",
        "roof.hard": "hard",
        "roof.soft": "soft top",
        "roof.none": "none",
        "materials": "Materials",
        "h.material": "Material",
        "h.finish": "Finish",
        "material.wood": "wood",
        "material.fabric": "fabric",
        "material.leather": "leather",
        "material.stone": "stone",
        "material.metal": "metal",
        "material.ceramic": "ceramic",
        "material.plastic": "plastic",
        "material.paint": "paint",
        "material.other": "other",
        "finish.matt": "matt",
        "finish.satin": "satin",
        "finish.glossy": "glossy",
        "finish.metallic": "metallic",
        "evergreen": "evergreen",
        "deciduous": "deciduous",
        "four_seasons": "4 seasons",
        "season.spring": "spring",
        "season.summer": "summer",
        "season.autumn": "autumn",
        "season.winter": "winter",
        "tree.round": "round",
        "tree.conical": "conical",
        "tree.columnar": "columnar",
        "tree.weeping": "weeping",
        "tree.palm": "palm",
        "tree.floating": "floating",
        "tree.emergent": "emergent",
        "category.seating": "seating",
        "category.table": "table",
        "category.bed": "bed",
        "category.storage": "storage",
        "category.appliance": "appliance",
        "category.sanitary": "sanitary",
        "category.garden": "garden",
        "category.vehicle": "vehicle",
        "category.decoration": "decoration",
        "category.camera": "camera",
        "category.other": "other",
        "path.surface": "surface",
        "path.module": "module",
        "laid": "laid units",
        "unbroken": "unbroken",
        "wheels": "wheel tracks",
        "module.round": "round",
        "module.half-moon": "half-moon",
        "module.slab": "slab",
        "module.oval": "oval",
        "module.stone": "stone",
        "irregular": "irregular stones, about {size}",
        "units": "units {size}",
        "uneven": "uneven",
        "yes": "yes",
        "see_through": "see-through ({pattern})",
        "pattern.mesh": "mesh",
        "pattern.grid": "grid",
        "pattern.bars": "bars",
        "hedge": "hedge",
        "solid": "solid",
        "sprinkler.spray": "spray",
        "sprinkler.rotor": "rotor",
        "sprinkler.rotator": "rotator",
        "light.recessed": "recessed",
        "light.spot": "spot",
        "light.stake": "stake",
        "light.bollard": "bollard",
        "light.post": "post",
        "light.wall": "wall",
        "beam.up": "up",
        "beam.down": "down",
    },
    "fr": {
        "trees": "Arbres",
        "objects": "Objets",
        "fish": "Poissons",
        "paths": "Allées",
        "terraces": "Terrasses",
        "walls": "Murs",
        "copings": "Couvertines",
        "fences": "Clôtures",
        "sprinklers": "Arroseurs",
        "lights": "Luminaires",
        "solar": "Panneaux solaires",
        "vehicles": "Véhicules",
        "content": "Contenu du catalogue",
        "h.id": "Id",
        "h.tree": "Arbre",
        "h.botanical": "Nom botanique",
        "h.shape": "Forme",
        "h.foliage": "Feuillage",
        "h.height": "Hauteur",
        "h.seasons": "Saisons",
        "h.object": "Objet",
        "h.category": "Catégorie",
        "h.size": "Largeur x profondeur x hauteur",
        "h.parts": "Pièces",
        "h.fish": "Poisson",
        "h.scientific": "Nom scientifique",
        "h.length": "Longueur",
        "h.varieties": "Variétés",
        "h.path": "Allée",
        "h.kind": "Type",
        "h.made_of": "Constitution",
        "h.width": "Largeur",
        "h.terrace": "Terrasse",
        "h.thickness": "Épaisseur",
        "h.wall": "Mur",
        "h.coping": "Couvertine",
        "h.overhang": "Débord",
        "h.folded": "Retombées",
        "h.fence": "Clôture",
        "h.family": "Famille",
        "h.posts": "Poteaux",
        "h.sprinkler": "Arroseur",
        "h.brand": "Marque",
        "h.throw": "Jet",
        "h.reach": "Portée",
        "h.arc": "Arc",
        "h.fitting": "Luminaire",
        "h.head": "Tête",
        "h.beam": "Faisceau",
        "h.module": "Module",
        "h.size2": "Dimensions",
        "h.power": "Puissance",
        "h.efficiency": "Rendement",
        "h.silhouette": "Silhouette",
        "h.wheelbase": "Empattement",
        "h.roof": "Toit",
        "roof.hard": "rigide",
        "roof.soft": "capote",
        "roof.none": "aucun",
        "materials": "Matières",
        "h.material": "Matière",
        "h.finish": "Fini",
        "material.wood": "bois",
        "material.fabric": "tissu",
        "material.leather": "cuir",
        "material.stone": "pierre",
        "material.metal": "métal",
        "material.ceramic": "céramique",
        "material.plastic": "plastique",
        "material.paint": "peinture",
        "material.other": "autre",
        "finish.matt": "mat",
        "finish.satin": "satiné",
        "finish.glossy": "brillant",
        "finish.metallic": "métallique",
        "evergreen": "persistant",
        "deciduous": "caduc",
        "four_seasons": "4 saisons",
        "season.spring": "printemps",
        "season.summer": "été",
        "season.autumn": "automne",
        "season.winter": "hiver",
        "tree.round": "arrondi",
        "tree.conical": "conique",
        "tree.columnar": "colonnaire",
        "tree.weeping": "pleureur",
        "tree.palm": "palmier",
        "tree.floating": "flottant",
        "tree.emergent": "émergé",
        "category.seating": "assise",
        "category.table": "table",
        "category.bed": "lit",
        "category.storage": "rangement",
        "category.appliance": "électroménager",
        "category.sanitary": "sanitaire",
        "category.garden": "jardin",
        "category.vehicle": "véhicule",
        "category.decoration": "décoration",
        "category.camera": "caméra",
        "category.other": "autre",
        "path.surface": "surface",
        "path.module": "module",
        "laid": "éléments posés",
        "unbroken": "d'un seul tenant",
        "wheels": "bandes de roulement",
        "module.round": "rond",
        "module.half-moon": "demi-lune",
        "module.slab": "dalle",
        "module.oval": "ovale",
        "module.stone": "pierre",
        "irregular": "pierres irrégulières, environ {size}",
        "units": "éléments de {size}",
        "uneven": "irréguliers",
        "yes": "oui",
        "see_through": "ajourée ({pattern})",
        "pattern.mesh": "grillage",
        "pattern.grid": "treillis",
        "pattern.bars": "barreaux",
        "hedge": "haie",
        "solid": "pleine",
        "sprinkler.spray": "tuyère",
        "sprinkler.rotor": "turbine",
        "sprinkler.rotator": "rotative",
        "light.recessed": "encastré",
        "light.spot": "spot",
        "light.stake": "piquet",
        "light.bollard": "borne",
        "light.post": "lampadaire",
        "light.wall": "applique",
        "beam.up": "vers le haut",
        "beam.down": "vers le bas",
    },
    "es": {
        "trees": "Árboles",
        "objects": "Objetos",
        "fish": "Peces",
        "paths": "Caminos",
        "terraces": "Terrazas",
        "walls": "Muros",
        "copings": "Albardillas",
        "fences": "Vallas",
        "sprinklers": "Aspersores",
        "lights": "Luminarias",
        "solar": "Paneles solares",
        "vehicles": "Vehículos",
        "content": "Contenido del catálogo",
        "h.id": "Id",
        "h.tree": "Árbol",
        "h.botanical": "Nombre botánico",
        "h.shape": "Forma",
        "h.foliage": "Follaje",
        "h.height": "Altura",
        "h.seasons": "Estaciones",
        "h.object": "Objeto",
        "h.category": "Categoría",
        "h.size": "Anchura x profundidad x altura",
        "h.parts": "Piezas",
        "h.fish": "Pez",
        "h.scientific": "Nombre científico",
        "h.length": "Longitud",
        "h.varieties": "Variedades",
        "h.path": "Camino",
        "h.kind": "Tipo",
        "h.made_of": "Hecho de",
        "h.width": "Anchura",
        "h.terrace": "Terraza",
        "h.thickness": "Grosor",
        "h.wall": "Muro",
        "h.coping": "Albardilla",
        "h.overhang": "Vuelo",
        "h.folded": "Bordes plegados",
        "h.fence": "Valla",
        "h.family": "Familia",
        "h.posts": "Postes",
        "h.sprinkler": "Aspersor",
        "h.brand": "Marca",
        "h.throw": "Chorro",
        "h.reach": "Alcance",
        "h.arc": "Arco",
        "h.fitting": "Luminaria",
        "h.head": "Cabezal",
        "h.beam": "Haz",
        "h.module": "Módulo",
        "h.size2": "Dimensiones",
        "h.power": "Potencia",
        "h.efficiency": "Rendimiento",
        "h.silhouette": "Silueta",
        "h.wheelbase": "Batalla",
        "h.roof": "Techo",
        "roof.hard": "rígido",
        "roof.soft": "capota",
        "roof.none": "ninguno",
        "materials": "Materiales",
        "h.material": "Material",
        "h.finish": "Acabado",
        "material.wood": "madera",
        "material.fabric": "tejido",
        "material.leather": "cuero",
        "material.stone": "piedra",
        "material.metal": "metal",
        "material.ceramic": "cerámica",
        "material.plastic": "plástico",
        "material.paint": "pintura",
        "material.other": "otro",
        "finish.matt": "mate",
        "finish.satin": "satinado",
        "finish.glossy": "brillante",
        "finish.metallic": "metálico",
        "evergreen": "perenne",
        "deciduous": "caduco",
        "four_seasons": "4 estaciones",
        "season.spring": "primavera",
        "season.summer": "verano",
        "season.autumn": "otoño",
        "season.winter": "invierno",
        "tree.round": "redondeado",
        "tree.conical": "cónico",
        "tree.columnar": "columnar",
        "tree.weeping": "llorón",
        "tree.palm": "palmera",
        "tree.floating": "flotante",
        "tree.emergent": "emergente",
        "category.seating": "asiento",
        "category.table": "mesa",
        "category.bed": "cama",
        "category.storage": "almacenaje",
        "category.appliance": "electrodoméstico",
        "category.sanitary": "sanitario",
        "category.garden": "jardín",
        "category.vehicle": "vehículo",
        "category.decoration": "decoración",
        "category.camera": "cámara",
        "category.other": "otro",
        "path.surface": "superficie",
        "path.module": "módulo",
        "laid": "piezas colocadas",
        "unbroken": "continuo",
        "wheels": "rodadas",
        "module.round": "redondo",
        "module.half-moon": "media luna",
        "module.slab": "losa",
        "module.oval": "ovalado",
        "module.stone": "piedra",
        "irregular": "piedras irregulares, de unos {size}",
        "units": "piezas de {size}",
        "uneven": "desiguales",
        "yes": "sí",
        "see_through": "calada ({pattern})",
        "pattern.mesh": "malla",
        "pattern.grid": "rejilla",
        "pattern.bars": "barrotes",
        "hedge": "seto",
        "solid": "maciza",
        "sprinkler.spray": "difusor",
        "sprinkler.rotor": "turbina",
        "sprinkler.rotator": "rotativo",
        "light.recessed": "empotrado",
        "light.spot": "foco",
        "light.stake": "pica",
        "light.bollard": "baliza",
        "light.post": "farola",
        "light.wall": "aplique",
        "beam.up": "hacia arriba",
        "beam.down": "hacia abajo",
    },
    "de": {
        "trees": "Bäume",
        "objects": "Objekte",
        "fish": "Fische",
        "paths": "Wege",
        "terraces": "Terrassen",
        "walls": "Mauern",
        "copings": "Mauerabdeckungen",
        "fences": "Zäune",
        "sprinklers": "Regner",
        "lights": "Leuchten",
        "solar": "Solarmodule",
        "vehicles": "Fahrzeuge",
        "content": "Kataloginhalt",
        "h.id": "ID",
        "h.tree": "Baum",
        "h.botanical": "Botanischer Name",
        "h.shape": "Form",
        "h.foliage": "Laub",
        "h.height": "Höhe",
        "h.seasons": "Jahreszeiten",
        "h.object": "Objekt",
        "h.category": "Kategorie",
        "h.size": "Breite x Tiefe x Höhe",
        "h.parts": "Teile",
        "h.fish": "Fisch",
        "h.scientific": "Wissenschaftlicher Name",
        "h.length": "Länge",
        "h.varieties": "Varianten",
        "h.path": "Weg",
        "h.kind": "Art",
        "h.made_of": "Aufbau",
        "h.width": "Breite",
        "h.terrace": "Terrasse",
        "h.thickness": "Dicke",
        "h.wall": "Mauer",
        "h.coping": "Abdeckung",
        "h.overhang": "Überstand",
        "h.folded": "Abgekantete Ränder",
        "h.fence": "Zaun",
        "h.family": "Familie",
        "h.posts": "Pfosten",
        "h.sprinkler": "Regner",
        "h.brand": "Marke",
        "h.throw": "Strahl",
        "h.reach": "Reichweite",
        "h.arc": "Sektor",
        "h.fitting": "Leuchte",
        "h.head": "Kopf",
        "h.beam": "Lichtkegel",
        "h.module": "Modul",
        "h.size2": "Abmessungen",
        "h.power": "Leistung",
        "h.efficiency": "Wirkungsgrad",
        "h.silhouette": "Silhouette",
        "h.wheelbase": "Radstand",
        "h.roof": "Dach",
        "roof.hard": "fest",
        "roof.soft": "Stoffverdeck",
        "roof.none": "keines",
        "materials": "Materialien",
        "h.material": "Material",
        "h.finish": "Oberfläche",
        "material.wood": "Holz",
        "material.fabric": "Stoff",
        "material.leather": "Leder",
        "material.stone": "Stein",
        "material.metal": "Metall",
        "material.ceramic": "Keramik",
        "material.plastic": "Kunststoff",
        "material.paint": "Lack",
        "material.other": "Sonstiges",
        "finish.matt": "matt",
        "finish.satin": "seidenmatt",
        "finish.glossy": "glänzend",
        "finish.metallic": "metallisch",
        "evergreen": "immergrün",
        "deciduous": "laubabwerfend",
        "four_seasons": "4 Jahreszeiten",
        "season.spring": "Frühling",
        "season.summer": "Sommer",
        "season.autumn": "Herbst",
        "season.winter": "Winter",
        "tree.round": "rund",
        "tree.conical": "kegelförmig",
        "tree.columnar": "säulenförmig",
        "tree.weeping": "hängend",
        "tree.palm": "Palme",
        "tree.floating": "schwimmend",
        "tree.emergent": "aufragend",
        "category.seating": "Sitzmöbel",
        "category.table": "Tisch",
        "category.bed": "Bett",
        "category.storage": "Stauraum",
        "category.appliance": "Haushaltsgerät",
        "category.sanitary": "Sanitär",
        "category.garden": "Garten",
        "category.vehicle": "Fahrzeug",
        "category.decoration": "Dekoration",
        "category.camera": "Kamera",
        "category.other": "Sonstiges",
        "path.surface": "Fläche",
        "path.module": "Modul",
        "laid": "verlegte Elemente",
        "unbroken": "durchgehend",
        "wheels": "Fahrspuren",
        "module.round": "rund",
        "module.half-moon": "Halbmond",
        "module.slab": "Platte",
        "module.oval": "oval",
        "module.stone": "Stein",
        "irregular": "unregelmäßige Steine, etwa {size}",
        "units": "Elemente {size}",
        "uneven": "ungleichmäßig",
        "yes": "ja",
        "see_through": "durchsichtig ({pattern})",
        "pattern.mesh": "Maschendraht",
        "pattern.grid": "Gitter",
        "pattern.bars": "Stäbe",
        "hedge": "Hecke",
        "solid": "blickdicht",
        "sprinkler.spray": "Sprühdüse",
        "sprinkler.rotor": "Getrieberegner",
        "sprinkler.rotator": "Rotationsdüse",
        "light.recessed": "Einbauleuchte",
        "light.spot": "Strahler",
        "light.stake": "Erdspieß",
        "light.bollard": "Poller",
        "light.post": "Mastleuchte",
        "light.wall": "Wandleuchte",
        "beam.up": "nach oben",
        "beam.down": "nach unten",
    },
    "pl": {
        "trees": "Drzewa",
        "objects": "Obiekty",
        "fish": "Ryby",
        "paths": "Ścieżki",
        "terraces": "Tarasy",
        "walls": "Mury",
        "copings": "Daszki murów",
        "fences": "Ogrodzenia",
        "sprinklers": "Zraszacze",
        "lights": "Oprawy oświetleniowe",
        "solar": "Panele słoneczne",
        "vehicles": "Pojazdy",
        "content": "Zawartość katalogu",
        "h.id": "Id",
        "h.tree": "Drzewo",
        "h.botanical": "Nazwa botaniczna",
        "h.shape": "Pokrój",
        "h.foliage": "Ulistnienie",
        "h.height": "Wysokość",
        "h.seasons": "Pory roku",
        "h.object": "Obiekt",
        "h.category": "Kategoria",
        "h.size": "Szerokość x głębokość x wysokość",
        "h.parts": "Części",
        "h.fish": "Ryba",
        "h.scientific": "Nazwa naukowa",
        "h.length": "Długość",
        "h.varieties": "Odmiany",
        "h.path": "Ścieżka",
        "h.kind": "Rodzaj",
        "h.made_of": "Budowa",
        "h.width": "Szerokość",
        "h.terrace": "Taras",
        "h.thickness": "Grubość",
        "h.wall": "Mur",
        "h.coping": "Daszek",
        "h.overhang": "Wysięg",
        "h.folded": "Zagięte krawędzie",
        "h.fence": "Ogrodzenie",
        "h.family": "Rodzina",
        "h.posts": "Słupki",
        "h.sprinkler": "Zraszacz",
        "h.brand": "Marka",
        "h.throw": "Strumień",
        "h.reach": "Zasięg",
        "h.arc": "Sektor",
        "h.fitting": "Oprawa",
        "h.head": "Głowica",
        "h.beam": "Wiązka",
        "h.module": "Moduł",
        "h.size2": "Wymiary",
        "h.power": "Moc",
        "h.efficiency": "Sprawność",
        "h.silhouette": "Sylwetka",
        "h.wheelbase": "Rozstaw osi",
        "h.roof": "Dach",
        "roof.hard": "sztywny",
        "roof.soft": "miękki dach",
        "roof.none": "brak",
        "materials": "Materiały",
        "h.material": "Materiał",
        "h.finish": "Wykończenie",
        "material.wood": "drewno",
        "material.fabric": "tkanina",
        "material.leather": "skóra",
        "material.stone": "kamień",
        "material.metal": "metal",
        "material.ceramic": "ceramika",
        "material.plastic": "tworzywo",
        "material.paint": "farba",
        "material.other": "inne",
        "finish.matt": "matowe",
        "finish.satin": "satynowe",
        "finish.glossy": "błyszczące",
        "finish.metallic": "metaliczne",
        "evergreen": "zimozielone",
        "deciduous": "zrzucające liście",
        "four_seasons": "4 pory roku",
        "season.spring": "wiosna",
        "season.summer": "lato",
        "season.autumn": "jesień",
        "season.winter": "zima",
        "tree.round": "kulisty",
        "tree.conical": "stożkowy",
        "tree.columnar": "kolumnowy",
        "tree.weeping": "płaczący",
        "tree.palm": "palma",
        "tree.floating": "pływający",
        "tree.emergent": "wynurzony",
        "category.seating": "siedzisko",
        "category.table": "stół",
        "category.bed": "łóżko",
        "category.storage": "przechowywanie",
        "category.appliance": "sprzęt AGD",
        "category.sanitary": "sanitariaty",
        "category.garden": "ogród",
        "category.vehicle": "pojazd",
        "category.decoration": "dekoracja",
        "category.camera": "kamera",
        "category.other": "inne",
        "path.surface": "nawierzchnia",
        "path.module": "moduł",
        "laid": "układane elementy",
        "unbroken": "jednolita",
        "wheels": "koleiny",
        "module.round": "okrągły",
        "module.half-moon": "półksiężyc",
        "module.slab": "płyta",
        "module.oval": "owalny",
        "module.stone": "kamień",
        "irregular": "nieregularne kamienie, około {size}",
        "units": "elementy {size}",
        "uneven": "nierówne",
        "yes": "tak",
        "see_through": "ażurowe ({pattern})",
        "pattern.mesh": "siatka",
        "pattern.grid": "krata",
        "pattern.bars": "pręty",
        "hedge": "żywopłot",
        "solid": "pełne",
        "sprinkler.spray": "rozpryskowy",
        "sprinkler.rotor": "turbinowy",
        "sprinkler.rotator": "rotacyjny",
        "light.recessed": "wpuszczana",
        "light.spot": "reflektor",
        "light.stake": "na szpikulcu",
        "light.bollard": "słupek",
        "light.post": "latarnia",
        "light.wall": "kinkiet",
        "beam.up": "w górę",
        "beam.down": "w dół",
    },
    "pt": {
        "trees": "Árvores",
        "objects": "Objetos",
        "fish": "Peixes",
        "paths": "Caminhos",
        "terraces": "Terraços",
        "walls": "Muros",
        "copings": "Capeamentos",
        "fences": "Vedações",
        "sprinklers": "Aspersores",
        "lights": "Luminárias",
        "solar": "Painéis solares",
        "vehicles": "Veículos",
        "content": "Conteúdo do catálogo",
        "h.id": "Id",
        "h.tree": "Árvore",
        "h.botanical": "Nome botânico",
        "h.shape": "Forma",
        "h.foliage": "Folhagem",
        "h.height": "Altura",
        "h.seasons": "Estações",
        "h.object": "Objeto",
        "h.category": "Categoria",
        "h.size": "Largura x profundidade x altura",
        "h.parts": "Peças",
        "h.fish": "Peixe",
        "h.scientific": "Nome científico",
        "h.length": "Comprimento",
        "h.varieties": "Variedades",
        "h.path": "Caminho",
        "h.kind": "Tipo",
        "h.made_of": "Constituição",
        "h.width": "Largura",
        "h.terrace": "Terraço",
        "h.thickness": "Espessura",
        "h.wall": "Muro",
        "h.coping": "Capeamento",
        "h.overhang": "Balanço",
        "h.folded": "Abas dobradas",
        "h.fence": "Vedação",
        "h.family": "Família",
        "h.posts": "Postes",
        "h.sprinkler": "Aspersor",
        "h.brand": "Marca",
        "h.throw": "Jato",
        "h.reach": "Alcance",
        "h.arc": "Arco",
        "h.fitting": "Luminária",
        "h.head": "Cabeça",
        "h.beam": "Feixe",
        "h.module": "Módulo",
        "h.size2": "Dimensões",
        "h.power": "Potência",
        "h.efficiency": "Rendimento",
        "h.silhouette": "Silhueta",
        "h.wheelbase": "Distância entre eixos",
        "h.roof": "Tejadilho",
        "roof.hard": "rígido",
        "roof.soft": "capota",
        "roof.none": "nenhum",
        "materials": "Materiais",
        "h.material": "Material",
        "h.finish": "Acabamento",
        "material.wood": "madeira",
        "material.fabric": "tecido",
        "material.leather": "couro",
        "material.stone": "pedra",
        "material.metal": "metal",
        "material.ceramic": "cerâmica",
        "material.plastic": "plástico",
        "material.paint": "pintura",
        "material.other": "outro",
        "finish.matt": "mate",
        "finish.satin": "acetinado",
        "finish.glossy": "brilhante",
        "finish.metallic": "metálico",
        "evergreen": "perene",
        "deciduous": "caduca",
        "four_seasons": "4 estações",
        "season.spring": "primavera",
        "season.summer": "verão",
        "season.autumn": "outono",
        "season.winter": "inverno",
        "tree.round": "arredondada",
        "tree.conical": "cónica",
        "tree.columnar": "colunar",
        "tree.weeping": "chorão",
        "tree.palm": "palmeira",
        "tree.floating": "flutuante",
        "tree.emergent": "emergente",
        "category.seating": "assento",
        "category.table": "mesa",
        "category.bed": "cama",
        "category.storage": "arrumação",
        "category.appliance": "eletrodoméstico",
        "category.sanitary": "sanitário",
        "category.garden": "jardim",
        "category.vehicle": "veículo",
        "category.decoration": "decoração",
        "category.camera": "câmara",
        "category.other": "outro",
        "path.surface": "superfície",
        "path.module": "módulo",
        "laid": "peças assentes",
        "unbroken": "contínuo",
        "wheels": "faixas de rodagem",
        "module.round": "redondo",
        "module.half-moon": "meia-lua",
        "module.slab": "laje",
        "module.oval": "oval",
        "module.stone": "pedra",
        "irregular": "pedras irregulares, cerca de {size}",
        "units": "peças de {size}",
        "uneven": "desiguais",
        "yes": "sim",
        "see_through": "vazada ({pattern})",
        "pattern.mesh": "rede",
        "pattern.grid": "grelha",
        "pattern.bars": "barras",
        "hedge": "sebe",
        "solid": "cheia",
        "sprinkler.spray": "pulverizador",
        "sprinkler.rotor": "turbina",
        "sprinkler.rotator": "rotativo",
        "light.recessed": "encastrada",
        "light.spot": "foco",
        "light.stake": "de espeto",
        "light.bollard": "balizador",
        "light.post": "candeeiro de poste",
        "light.wall": "aplique",
        "beam.up": "para cima",
        "beam.down": "para baixo",
    },
    "it": {
        "trees": "Alberi",
        "objects": "Oggetti",
        "fish": "Pesci",
        "paths": "Vialetti",
        "terraces": "Terrazze",
        "walls": "Muri",
        "copings": "Copertine",
        "fences": "Recinzioni",
        "sprinklers": "Irrigatori",
        "lights": "Apparecchi di illuminazione",
        "solar": "Pannelli solari",
        "vehicles": "Veicoli",
        "content": "Contenuto del catalogo",
        "h.id": "Id",
        "h.tree": "Albero",
        "h.botanical": "Nome botanico",
        "h.shape": "Forma",
        "h.foliage": "Fogliame",
        "h.height": "Altezza",
        "h.seasons": "Stagioni",
        "h.object": "Oggetto",
        "h.category": "Categoria",
        "h.size": "Larghezza x profondità x altezza",
        "h.parts": "Parti",
        "h.fish": "Pesce",
        "h.scientific": "Nome scientifico",
        "h.length": "Lunghezza",
        "h.varieties": "Varietà",
        "h.path": "Vialetto",
        "h.kind": "Tipo",
        "h.made_of": "Composizione",
        "h.width": "Larghezza",
        "h.terrace": "Terrazza",
        "h.thickness": "Spessore",
        "h.wall": "Muro",
        "h.coping": "Copertina",
        "h.overhang": "Sporgenza",
        "h.folded": "Bordi ripiegati",
        "h.fence": "Recinzione",
        "h.family": "Famiglia",
        "h.posts": "Pali",
        "h.sprinkler": "Irrigatore",
        "h.brand": "Marca",
        "h.throw": "Getto",
        "h.reach": "Gittata",
        "h.arc": "Arco",
        "h.fitting": "Apparecchio",
        "h.head": "Testa",
        "h.beam": "Fascio",
        "h.module": "Modulo",
        "h.size2": "Dimensioni",
        "h.power": "Potenza",
        "h.efficiency": "Rendimento",
        "h.silhouette": "Sagoma",
        "h.wheelbase": "Passo",
        "h.roof": "Tetto",
        "roof.hard": "rigido",
        "roof.soft": "capote",
        "roof.none": "nessuno",
        "materials": "Materiali",
        "h.material": "Materiale",
        "h.finish": "Finitura",
        "material.wood": "legno",
        "material.fabric": "tessuto",
        "material.leather": "pelle",
        "material.stone": "pietra",
        "material.metal": "metallo",
        "material.ceramic": "ceramica",
        "material.plastic": "plastica",
        "material.paint": "vernice",
        "material.other": "altro",
        "finish.matt": "opaco",
        "finish.satin": "satinato",
        "finish.glossy": "lucido",
        "finish.metallic": "metallico",
        "evergreen": "sempreverde",
        "deciduous": "caducifoglio",
        "four_seasons": "4 stagioni",
        "season.spring": "primavera",
        "season.summer": "estate",
        "season.autumn": "autunno",
        "season.winter": "inverno",
        "tree.round": "tondeggiante",
        "tree.conical": "conico",
        "tree.columnar": "colonnare",
        "tree.weeping": "piangente",
        "tree.palm": "palma",
        "tree.floating": "galleggiante",
        "tree.emergent": "emergente",
        "category.seating": "seduta",
        "category.table": "tavolo",
        "category.bed": "letto",
        "category.storage": "contenitore",
        "category.appliance": "elettrodomestico",
        "category.sanitary": "sanitario",
        "category.garden": "giardino",
        "category.vehicle": "veicolo",
        "category.decoration": "decorazione",
        "category.camera": "telecamera",
        "category.other": "altro",
        "path.surface": "superficie",
        "path.module": "modulo",
        "laid": "elementi posati",
        "unbroken": "continuo",
        "wheels": "corsie per le ruote",
        "module.round": "tondo",
        "module.half-moon": "mezzaluna",
        "module.slab": "lastra",
        "module.oval": "ovale",
        "module.stone": "pietra",
        "irregular": "pietre irregolari, circa {size}",
        "units": "elementi da {size}",
        "uneven": "irregolari",
        "yes": "sì",
        "see_through": "traforata ({pattern})",
        "pattern.mesh": "rete",
        "pattern.grid": "griglia",
        "pattern.bars": "sbarre",
        "hedge": "siepe",
        "solid": "piena",
        "sprinkler.spray": "statico",
        "sprinkler.rotor": "a turbina",
        "sprinkler.rotator": "rotativo",
        "light.recessed": "a incasso",
        "light.spot": "faretto",
        "light.stake": "a picchetto",
        "light.bollard": "paletto",
        "light.post": "lampione",
        "light.wall": "applique",
        "beam.up": "verso l'alto",
        "beam.down": "verso il basso",
    },
    "nl": {
        "trees": "Bomen",
        "objects": "Objecten",
        "fish": "Vissen",
        "paths": "Paden",
        "terraces": "Terrassen",
        "walls": "Muren",
        "copings": "Muurafdekkingen",
        "fences": "Omheiningen",
        "sprinklers": "Sproeiers",
        "lights": "Armaturen",
        "solar": "Zonnepanelen",
        "vehicles": "Voertuigen",
        "content": "Inhoud van de catalogus",
        "h.id": "Id",
        "h.tree": "Boom",
        "h.botanical": "Botanische naam",
        "h.shape": "Vorm",
        "h.foliage": "Loof",
        "h.height": "Hoogte",
        "h.seasons": "Seizoenen",
        "h.object": "Object",
        "h.category": "Categorie",
        "h.size": "Breedte x diepte x hoogte",
        "h.parts": "Onderdelen",
        "h.fish": "Vis",
        "h.scientific": "Wetenschappelijke naam",
        "h.length": "Lengte",
        "h.varieties": "Variëteiten",
        "h.path": "Pad",
        "h.kind": "Soort",
        "h.made_of": "Opbouw",
        "h.width": "Breedte",
        "h.terrace": "Terras",
        "h.thickness": "Dikte",
        "h.wall": "Muur",
        "h.coping": "Afdekking",
        "h.overhang": "Overstek",
        "h.folded": "Omgezette randen",
        "h.fence": "Omheining",
        "h.family": "Familie",
        "h.posts": "Palen",
        "h.sprinkler": "Sproeier",
        "h.brand": "Merk",
        "h.throw": "Straal",
        "h.reach": "Bereik",
        "h.arc": "Sector",
        "h.fitting": "Armatuur",
        "h.head": "Kop",
        "h.beam": "Lichtbundel",
        "h.module": "Module",
        "h.size2": "Afmetingen",
        "h.power": "Vermogen",
        "h.efficiency": "Rendement",
        "h.silhouette": "Silhouet",
        "h.wheelbase": "Wielbasis",
        "h.roof": "Dak",
        "roof.hard": "vast",
        "roof.soft": "softtop",
        "roof.none": "geen",
        "materials": "Materialen",
        "h.material": "Materiaal",
        "h.finish": "Afwerking",
        "material.wood": "hout",
        "material.fabric": "stof",
        "material.leather": "leer",
        "material.stone": "steen",
        "material.metal": "metaal",
        "material.ceramic": "keramiek",
        "material.plastic": "kunststof",
        "material.paint": "verf",
        "material.other": "overig",
        "finish.matt": "mat",
        "finish.satin": "zijdeglans",
        "finish.glossy": "glanzend",
        "finish.metallic": "metallic",
        "evergreen": "wintergroen",
        "deciduous": "bladverliezend",
        "four_seasons": "4 seizoenen",
        "season.spring": "lente",
        "season.summer": "zomer",
        "season.autumn": "herfst",
        "season.winter": "winter",
        "tree.round": "rond",
        "tree.conical": "kegelvormig",
        "tree.columnar": "zuilvormig",
        "tree.weeping": "treurvorm",
        "tree.palm": "palm",
        "tree.floating": "drijvend",
        "tree.emergent": "boven water",
        "category.seating": "zitmeubel",
        "category.table": "tafel",
        "category.bed": "bed",
        "category.storage": "opbergruimte",
        "category.appliance": "huishoudtoestel",
        "category.sanitary": "sanitair",
        "category.garden": "tuin",
        "category.vehicle": "voertuig",
        "category.decoration": "decoratie",
        "category.camera": "camera",
        "category.other": "overige",
        "path.surface": "oppervlak",
        "path.module": "module",
        "laid": "gelegde elementen",
        "unbroken": "doorlopend",
        "wheels": "rijsporen",
        "module.round": "rond",
        "module.half-moon": "halvemaan",
        "module.slab": "tegel",
        "module.oval": "ovaal",
        "module.stone": "steen",
        "irregular": "onregelmatige stenen, ongeveer {size}",
        "units": "elementen van {size}",
        "uneven": "ongelijk",
        "yes": "ja",
        "see_through": "doorkijk ({pattern})",
        "pattern.mesh": "gaas",
        "pattern.grid": "rooster",
        "pattern.bars": "spijlen",
        "hedge": "haag",
        "solid": "dicht",
        "sprinkler.spray": "sproeikop",
        "sprinkler.rotor": "turbine",
        "sprinkler.rotator": "rotator",
        "light.recessed": "inbouw",
        "light.spot": "spot",
        "light.stake": "grondspies",
        "light.bollard": "poller",
        "light.post": "lantaarnpaal",
        "light.wall": "wandlamp",
        "beam.up": "omhoog",
        "beam.down": "omlaag",
    },
}


def _t(lang: str, key: str, default: str | None = None) -> str:
    """A label in a language, else in English, else the default (the key)."""
    for table in (TEXTS.get(lang, {}), TEXTS["en"]):
        if key in table:
            return table[key]
    return key if default is None else default


def _header(lang: str, *keys: str) -> list[str]:
    """The columns of a table; an empty key is the column of the pictures."""
    return [_t(lang, f"h.{key}") if key else "" for key in keys]


def _cell(text: object) -> str:
    """Text safe in a markdown table cell."""
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def _details(summary: str, body: list[str]) -> list[str]:
    """A block that folds: closed by default, its summary always shown.

    Blank lines around the body keep the markdown table working inside the HTML
    element, on GitHub as elsewhere.
    """
    return ["<details>", f"<summary>{summary}</summary>", "", *body, "", "</details>"]


def _table(header: list[str], rows: list[list[str]]) -> list[str]:
    """A markdown table; the cells are expected to be safe already."""
    return [
        "| " + " | ".join(header) + " |",
        "|" + "---|" * len(header),
        *("| " + " | ".join(row) + " |" for row in rows),
    ]


def _name(data: dict, fallback: str, lang: str = "en") -> str:
    """Name of a descriptor in a language, else in English."""
    name = data.get("name")
    if not isinstance(name, dict):
        return fallback
    return str(name.get(lang) or name.get("en") or fallback)


def _visual(root: Path, folder: Path, prefix: str = "") -> str:
    """The thumbnail (else the picture) of an entry folder, as an <img>.

    @param prefix: path from the README being written back to the root
    """
    for file in ("thumb.webp", "image.webp", "image.png"):
        path = folder / file
        if path.is_file():
            rel = path.relative_to(root).as_posix()
            return f'<img src="{prefix}{rel}" width="{THUMB_WIDTH}" alt="">'
    return ""


def _metres(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".")


def trees_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "trees" / "items")
    for folder in entries:
        data = read_json(folder / "tree.json")
        height = data["height"]
        seasons = [season for season in SEASONS if season in data["seasons"]]
        rows.append(
            [
                _visual(root, folder, prefix),
                # name and id in one cell: one column less, so that the picture keeps its width
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                f"<i>{_cell(data['latin'])}</i>" if "latin" in data else "",
                _cell(_t(lang, f"tree.{data['shape']}", data["shape"])),
                _t(lang, "evergreen" if data["evergreen"] else "deciduous"),
                f"{_metres(height['default'])} m ({_metres(height['min'])}-{_metres(height['max'])})",
                # short, like the other cells: a table wider than the page squeezes
                # its narrowest column, the picture, down to nothing
                _t(lang, "four_seasons")
                if len(seasons) == len(SEASONS)
                else _cell(", ".join(_t(lang, f"season.{s}", s) for s in seasons)),
            ]
        )
    return _details(
        f"<b>{_t(lang, 'trees')}</b> ({len(entries)})",
        _table(
            _header(
                lang, "", "tree", "botanical", "shape", "foliage", "height", "seasons"
            ),
            rows,
        ),
    )


def objects_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "objects" / "items")
    for folder in entries:
        data = read_json(folder / "object.json")
        width, height, depth = object_size(data["parts"])
        rows.append(
            [
                _visual(root, folder, prefix),
                f"`{folder.name}`",
                _cell(_name(data, folder.name, lang)),
                _cell(_t(lang, f"category.{data['category']}", data["category"])),
                f"{_metres(width)} x {_metres(depth)} x {_metres(height)} m",
                str(len(data["parts"])),
            ]
        )
    rows.sort(key=lambda row: (row[3], row[2].lower()))
    return _details(
        f"<b>{_t(lang, 'objects')}</b> ({len(entries)})",
        _table(_header(lang, "", "id", "object", "category", "size", "parts"), rows),
    )


def fish_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "pond_fish" / "items")
    for folder in entries:
        data = read_json(folder / "pond_fish.json")
        length = data["length"]
        rows.append(
            [
                _visual(root, folder, prefix),
                f"`{folder.name}`",
                _cell(_name(data, folder.name, lang)),
                f"<i>{_cell(data['latin'])}</i>" if "latin" in data else "",
                f"{_metres(length['default'])} m ({_metres(length['min'])}-{_metres(length['max'])})",
                _cell(", ".join(variety["id"] for variety in data["varieties"])),
            ]
        )
    return _details(
        f"<b>{_t(lang, 'fish')}</b> ({len(entries)})",
        _table(
            _header(lang, "", "id", "fish", "scientific", "length", "varieties"), rows
        ),
    )


def paths_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "paths" / "items")
    for folder in entries:
        data = read_json(folder / "path.json")
        width = data.get("width")
        if data["kind"] == "surface":
            made_of = data["surface"]
            detail = _t(lang, "laid" if "joints" in made_of else "unbroken")
            if "wheels" in made_of:
                detail = _t(lang, "wheels")
        else:
            made_of = data["module"]
            detail = _cell(
                ", ".join(_t(lang, f"module.{s}", s) for s in made_of["shapes"])
            )
        rows.append(
            [
                _visual(root, folder, prefix),
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                _cell(_t(lang, f"path.{data['kind']}", data["kind"])),
                detail,
                f"{_metres(width['default'])} m ({_metres(width['min'])}-{_metres(width['max'])})"
                if width
                else "",
            ]
        )
    rows.sort(key=lambda row: (row[2], row[1].lower()))
    return _details(
        f"<b>{_t(lang, 'paths')}</b> ({len(entries)})",
        _table(_header(lang, "", "path", "kind", "made_of", "width"), rows),
    )


def _made_of(surface: dict, lang: str = "en") -> str:
    """A painted surface in two words: laid in units, or one piece."""
    joints = surface.get("joints")
    if joints is None:
        return _t(lang, "unbroken")
    depth, length = joints["cell"]
    size = f"{_metres(length)} x {_metres(depth)} m"
    if joints.get("pattern") == "irregular":
        return _t(lang, "irregular").format(size=size)
    units = _t(lang, "units").format(size=size)
    return f"{units}, {_t(lang, 'uneven')}" if joints.get("vary") else units


def terraces_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "terraces" / "items")
    for folder in entries:
        data = read_json(folder / "terrace.json")
        rows.append(
            [
                _visual(root, folder, prefix),
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                _made_of(data["surface"], lang),
                f"{_metres(data.get('thickness', 0.05))} m",
            ]
        )
    return _details(
        f"<b>{_t(lang, 'terraces')}</b> ({len(entries)})",
        _table(_header(lang, "", "terrace", "made_of", "thickness"), rows),
    )


def walls_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "walls" / "items")
    for folder in entries:
        data = read_json(folder / "wall.json")
        rows.append(
            [
                _visual(root, folder, prefix),
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                _made_of(data["surface"], lang),
                _t(lang, "yes") if "coping" in data else "",
            ]
        )
    return _details(
        f"<b>{_t(lang, 'walls')}</b> ({len(entries)})",
        _table(_header(lang, "", "wall", "made_of", "coping"), rows),
    )


def copings_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "copings" / "items")
    for folder in entries:
        data = read_json(folder / "coping.json")
        drop = data.get("drop", 0)
        rows.append(
            [
                _visual(root, folder, prefix),
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                _made_of(data["surface"], lang),
                f"{_metres(data.get('height', 0.05))} m",
                f"{_metres(data.get('overhang', 0.03))} m",
                f"{_metres(drop)} m" if drop else "",
            ]
        )
    return _details(
        f"<b>{_t(lang, 'copings')}</b> ({len(entries)})",
        _table(
            _header(lang, "", "coping", "made_of", "height", "overhang", "folded"), rows
        ),
    )


def fences_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "fences" / "items")
    for folder in entries:
        data = read_json(folder / "fence.json")
        height = data["height"]
        if "open" in data:
            pattern = data["open"]["pattern"]
            family = _t(lang, "see_through").format(
                pattern=_t(lang, f"pattern.{pattern}", pattern)
            )
        elif data.get("foliage"):
            family = _t(lang, "hedge")
        else:
            family = _t(lang, "solid")
        rows.append(
            [
                _visual(root, folder, prefix),
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                family,
                f"{_metres(height['default'])} m ({_metres(height['min'])}-{_metres(height['max'])})",
                f"{_metres(data.get('thickness', 0))} m",
                _t(lang, "yes") if "posts" in data else "",
                _t(lang, "yes") if data.get("coping") else "",
            ]
        )
    rows.sort(key=lambda row: (row[2], row[1].lower()))
    return _details(
        f"<b>{_t(lang, 'fences')}</b> ({len(entries)})",
        _table(
            _header(
                lang, "", "fence", "family", "height", "thickness", "posts", "coping"
            ),
            rows,
        ),
    )


def sprinklers_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "sprinklers" / "items")
    for folder in entries:
        data = read_json(folder / "sprinkler.json")
        radius = data["radius"]
        arc = data["arc"]
        rows.append(
            [
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                _cell(data.get("brand", "")),
                _t(lang, f"sprinkler.{data['kind']}", data["kind"]),
                f"{_metres(radius['default'])} m ({_metres(radius['min'])}-{_metres(radius['max'])})",
                f"{arc['min']}-{arc['max']}°",
            ]
        )
    rows.sort(key=lambda row: (row[1].lower(), row[2], row[0].lower()))
    return _details(
        f"<b>{_t(lang, 'sprinklers')}</b> ({len(entries)})",
        _table(_header(lang, "sprinkler", "brand", "throw", "reach", "arc"), rows),
    )


def lights_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "lights" / "items")
    for folder in entries:
        data = read_json(folder / "light.json")
        rows.append(
            [
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                _cell(data.get("brand", "")),
                _t(lang, f"light.{data['kind']}", data["kind"]),
                f"{_metres(data['height'])} m",
                f"{_metres(data['width'])} m",
                _t(lang, f"beam.{data['beam']}", data["beam"]),
            ]
        )
    rows.sort(key=lambda row: (row[1].lower(), row[2], row[0].lower()))
    return _details(
        f"<b>{_t(lang, 'lights')}</b> ({len(entries)})",
        _table(
            _header(lang, "fitting", "brand", "kind", "height", "head", "beam"), rows
        ),
    )


def solar_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "solar" / "items")
    for folder in entries:
        data = read_json(folder / "solar_panel.json")
        power = data["power"]
        area = data["width"] * data["height"]
        rows.append(
            [
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                _cell(data.get("brand", "")),
                f"{_metres(data['width'])} \u00d7 {_metres(data['height'])} m",
                f"{power:g} Wp",
                f"{power / (area * 1000):.0%}",
            ]
        )
    rows.sort(key=lambda row: (row[1].lower(), row[0].lower()))
    return _details(
        f"<b>{_t(lang, 'solar')}</b> ({len(entries)})",
        _table(_header(lang, "module", "brand", "size2", "power", "efficiency"), rows),
    )


def vehicles_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "vehicles" / "items")
    for folder in entries:
        data = read_json(folder / "vehicle.json")
        roof = data.get("roof", "hard")
        rows.append(
            [
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                f"{_metres(data['length'])} \u00d7 {_metres(data['width'])} "
                f"\u00d7 {_metres(data['height'])} m",
                f"{_metres(data['wheelbase'])} m",
                _t(lang, f"roof.{roof}", roof),
            ]
        )
    rows.sort(key=lambda row: row[0].lower())
    return _details(
        f"<b>{_t(lang, 'vehicles')}</b> ({len(entries)})",
        _table(_header(lang, "silhouette", "size2", "wheelbase", "roof"), rows),
    )


#: Roughness under which a material reads satin, then glossy
FINISH_SATIN = 0.7
FINISH_GLOSSY = 0.35


def _finish(data: dict, lang: str) -> str:
    """How a material catches the light, in words: matt, satin or glossy, metallic."""
    rough = data["surface"].get("roughness", 0.9)
    key = (
        "matt"
        if rough >= FINISH_SATIN
        else "satin"
        if rough >= FINISH_GLOSSY
        else "glossy"
    )
    words = [_t(lang, f"finish.{key}")]
    if data.get("metalness", 0) >= 0.5:
        words.append(_t(lang, "finish.metallic"))
    return ", ".join(words)


def materials_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    rows = []
    entries = folders(root / "materials" / "items")
    for folder in entries:
        data = read_json(folder / "material.json")
        rows.append(
            [
                _visual(root, folder, prefix),
                f"{_cell(_name(data, folder.name, lang))}<br>`{folder.name}`",
                _cell(_t(lang, f"material.{data['category']}", data["category"])),
                _finish(data, lang),
            ]
        )
    rows.sort(key=lambda row: (row[2], row[1].lower()))
    return _details(
        f"<b>{_t(lang, 'materials')}</b> ({len(entries)})",
        _table(_header(lang, "", "material", "family", "finish"), rows),
    )


def render(root: Path, lang: str = "en", prefix: str = "") -> str:
    """The generated block, markers included.

    @param lang: language of the labels and of the names
    @param prefix: path from the README being written back to the root, put in
        front of the pictures
    """
    lines = [
        BEGIN,
        "<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->",
        "",
        *trees_table(root, lang, prefix),
        "",
        *objects_table(root, lang, prefix),
        "",
        *fish_table(root, lang, prefix),
        "",
        *paths_table(root, lang, prefix),
        "",
        *terraces_table(root, lang, prefix),
        "",
        *walls_table(root, lang, prefix),
        "",
        *copings_table(root, lang, prefix),
        "",
        *fences_table(root, lang, prefix),
        "",
        *sprinklers_table(root, lang, prefix),
        "",
        *lights_table(root, lang, prefix),
        "",
        *solar_table(root, lang, prefix),
        "",
        *vehicles_table(root, lang, prefix),
        "",
        *materials_table(root, lang, prefix),
        "",
        END,
    ]
    return "\n".join(lines)


def update(text: str, block: str, heading: str = "Catalog content") -> str:
    """The README with its generated block replaced (appended when missing).

    @param heading: title of the section created when the README has no markers
    @raise ValueError: markers out of order
    """
    start = text.find(BEGIN)
    end = text.find(END)
    if start == -1 and end == -1:
        return text.rstrip("\n") + f"\n\n## {heading}\n\n" + block + "\n"
    if start == -1 or end == -1 or end < start:
        raise ValueError(f"README markers {BEGIN} / {END} are broken")
    return text[:start] + block + text[end + len(END) :]


def targets(root: Path) -> list[tuple[Path, str, str]]:
    """Every README carrying the lists, as (file, language, path back to the root).

    README.md always; a translation only once its file exists.
    """
    out = [(root / "README.md", "en", "")]
    for lang in LANGUAGES:
        path = root / "doc" / lang / f"README.{lang}.md"
        if path.is_file():
            out.append((path, lang, "../../"))
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument(
        "--check", action="store_true", help="fail if a README is not up to date"
    )
    args = parser.parse_args(argv)
    status = 0
    for readme, lang, prefix in targets(args.root):
        label = readme.relative_to(args.root).as_posix()
        text = readme.read_text(encoding="utf-8")
        try:
            new = update(text, render(args.root, lang, prefix), _t(lang, "content"))
        except ValueError as err:
            print(f"{label}: {err}", file=sys.stderr)
            status = 1
            continue
        if new == text:
            print(f"{label} is up to date")
            continue
        if args.check:
            print(
                f"{label} is not up to date: run python scripts/readme_catalog.py",
                file=sys.stderr,
            )
            status = 1
            continue
        readme.write_text(new, encoding="utf-8")
        print(f"{label} updated")
    return status


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
