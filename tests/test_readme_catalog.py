"""Lists of the README, written from the catalog."""

from __future__ import annotations

from pathlib import Path

import pytest
from conftest import FENCE, MATERIAL, PATH, TERRACE, TREE, VEHICLE, WALL, dump

import readme_catalog


def test_tables(root: Path):
    (root / "trees/items/oak/thumb.webp").write_bytes(b"x")
    (root / "objects/items/stool/image.png").write_bytes(b"x")
    fir = {key: value for key, value in TREE.items() if key != "latin"}
    dump(
        root / "trees/items/fir/tree.json",
        fir | {"name": {"en": "Fir | spruce"}, "evergreen": True},
    )
    block = readme_catalog.render(root)
    assert block.startswith(readme_catalog.BEGIN) and block.endswith(readme_catalog.END)
    assert "<summary><b>Trees</b> (2)</summary>" in block
    assert (
        '| <img src="trees/items/oak/thumb.webp" width="48" alt=""> | Oak<br>`oak` '
        "| <i>Quercus robur</i> | round | deciduous | 9 m (4-25) "
        "| 4 seasons |"
    ) in block
    assert "|  | Fir \\| spruce<br>`fir` |  | round | evergreen |" in block
    assert "<summary><b>Objects</b> (1)</summary>" in block
    assert (
        '| <img src="objects/items/stool/image.png" width="48" alt=""> | `stool` '
        "| Stool | seating | 0.3 x 0.3 x 0.45 m | 2 |"
    ) in block


def test_the_paths_table_says_what_each_is_made_of(root: Path):
    surface = PATH["surface"]
    dump(
        root / "paths/items/pavers/path.json",
        PATH | {"name": {"en": "Pavers"}, "surface": surface | {"joints": {}}},
    )
    dump(
        root / "paths/items/tracks/path.json",
        PATH | {"name": {"en": "Grass track"}, "surface": surface | {"wheels": {}}},
    )
    dump(
        root / "paths/items/sleepers/path.json",
        {
            "name": {"en": "Sleepers"},
            "kind": "module",
            "draft": "#8a6a45",
            "module": {
                "shapes": ["slab", "stone"],
                "size": [0.22, 1.2],
                "colors": ["#6b4f33"],
            },
        },
    )
    block = readme_catalog.render(root)
    assert "<summary><b>Paths</b> (4)</summary>" in block
    # modules first, then the surfaces, each in its own kind
    assert "|  | Sleepers<br>`sleepers` | module | slab, stone |  |" in block
    assert "|  | Gravel<br>`gravel` | surface | unbroken | 3 m (0.5-12) |" in block
    assert "|  | Pavers<br>`pavers` | surface | laid units | 3 m (0.5-12) |" in block
    assert (
        "|  | Grass track<br>`tracks` | surface | wheel tracks | 3 m (0.5-12) |"
        in block
    )


def test_the_terraces_walls_and_fences_tables(root: Path):
    (root / "walls/items/rubble-stone/thumb.webp").write_bytes(b"x")
    dump(
        root / "terraces/items/painted/terrace.json",
        {"name": {"en": "Plain colour"}, "draft": "#f2f2f2", "surface": {}},
    )
    dump(
        root / "walls/items/render/wall.json",
        {"name": {"en": "Render"}, "draft": "#ffe9b8", "surface": {}},
    )
    solid = {key: value for key, value in FENCE.items() if key not in ("open", "posts")}
    dump(
        root / "fences/items/wall/fence.json",
        solid | {"name": {"en": "Wall"}, "thickness": 0.2, "coping": True},
    )
    dump(
        root / "fences/items/hedge/fence.json",
        solid | {"name": {"en": "Hedge"}, "thickness": 0.6, "foliage": True},
    )
    dump(
        root / "copings/items/zinc/coping.json",
        {"name": {"en": "Zinc"}, "surface": {"color": "#9aa1a6"}, "drop": 0.04},
    )
    block = readme_catalog.render(root)
    assert "<summary><b>Terraces</b> (2)</summary>" in block
    assert (
        "|  | Wooden decking<br>`wood-decking` | units 2.4 x 0.15 m | 0.12 m |" in block
    )
    assert "|  | Plain colour<br>`painted` | unbroken | 0.05 m |" in block
    assert "<summary><b>Walls</b> (2)</summary>" in block
    assert (
        '| <img src="walls/items/rubble-stone/thumb.webp" width="48" alt=""> '
        "| Rubble stone<br>`rubble-stone` | units 0.3 x 0.2 m, uneven | yes |"
    ) in block
    assert "|  | Render<br>`render` | unbroken |  |" in block
    # stones without rows are said so
    surface = WALL["surface"] | {
        "joints": WALL["surface"]["joints"] | {"pattern": "irregular"}
    }
    dump(root / "walls/items/rubble-stone/wall.json", WALL | {"surface": surface})
    assert (
        "| Rubble stone<br>`rubble-stone` | irregular stones, about 0.3 x 0.2 m | yes |"
        in readme_catalog.render(root)
    )
    # the copings: what they are made of and their sizes, the folded edges of a sheet
    assert "<summary><b>Copings</b> (2)</summary>" in block
    assert (
        "|  | Bricks on edge<br>`brick` | units 0.07 x 0.6 m | 0.07 m | 0.01 m |  |"
        in block
    )
    assert "|  | Zinc<br>`zinc` | unbroken | 0.05 m | 0.03 m | 0.04 m |" in block
    assert "<summary><b>Fences</b> (3)</summary>" in block
    # hedges first, then the see-through ones, then the solid ones
    rows = [line for line in block.splitlines() if "(0.5-3)" in line]
    assert rows == [
        "|  | Hedge<br>`hedge` | hedge | 1.5 m (0.5-3) | 0.6 m |  |  |",
        "|  | Wire mesh<br>`mesh` | see-through (mesh) | 1.5 m (0.5-3) | 0 m | yes |  |",
        # a wall says that a coping can be laid on it
        "|  | Wall<br>`wall` | solid | 1.5 m (0.5-3) | 0.2 m |  | yes |",
    ]
    assert TERRACE["thickness"] == 0.12 and "coping" in WALL


def test_the_vehicles_table(root: Path):
    dump(
        root / "vehicles/items/convertible/vehicle.json",
        VEHICLE | {"name": {"en": "Convertible"}, "roof": "soft"},
    )
    block = readme_catalog.render(root)
    assert "<summary><b>Vehicles</b> (2)</summary>" in block
    assert "| Silhouette | Size | Wheelbase | Roof |" in block
    rows = [line for line in block.splitlines() if "\u00d7 1.89 \u00d7" in line]
    assert rows == [
        "| Convertible<br>`convertible` | 4.72 \u00d7 1.89 \u00d7 1.68 m | 2.86 m | soft top |",
        "| SUV<br>`suv` | 4.72 \u00d7 1.89 \u00d7 1.68 m | 2.86 m | hard |",
    ]


def test_name_falls_back_to_the_id(root: Path):
    dump(root / "trees/items/oak/tree.json", TREE | {"name": "Oak"})
    assert "| oak<br>`oak` |" in readme_catalog.render(root)
    dump(root / "trees/items/oak/tree.json", TREE | {"name": {"fr": "Chêne"}})
    assert "| oak<br>`oak` |" in readme_catalog.render(root)


def test_update_replaces_or_appends():
    block = f"{readme_catalog.BEGIN}\nnew\n{readme_catalog.END}"
    text = f"# Title\n\n{readme_catalog.BEGIN}\nold\n{readme_catalog.END}\n\ntail\n"
    assert readme_catalog.update(text, block) == f"# Title\n\n{block}\n\ntail\n"
    assert readme_catalog.update("# Title\n", block) == (
        f"# Title\n\n## Catalog content\n\n{block}\n"
    )
    for broken in (
        f"{readme_catalog.END}\n{readme_catalog.BEGIN}",
        readme_catalog.BEGIN,
        readme_catalog.END,
    ):
        with pytest.raises(ValueError, match="markers"):
            readme_catalog.update(broken, block)


def test_command(root: Path, capsys):
    readme = root / "README.md"
    readme.write_text("# Catalog\n", encoding="utf-8")
    args = ["--root", str(root)]
    assert readme_catalog.main([*args, "--check"]) == 1
    assert "not up to date" in capsys.readouterr().err
    assert readme.read_text(encoding="utf-8") == "# Catalog\n"
    assert readme_catalog.main(args) == 0
    assert "README.md updated" in capsys.readouterr().out
    assert "<b>Trees</b> (1)" in readme.read_text(encoding="utf-8")
    assert readme_catalog.main([*args, "--check"]) == 0
    assert "up to date" in capsys.readouterr().out

    readme.write_text(readme_catalog.END, encoding="utf-8")
    assert readme_catalog.main(args) == 1
    assert "markers" in capsys.readouterr().err


def test_every_language_has_every_label():
    keys = set(readme_catalog.TEXTS["en"])
    assert set(readme_catalog.TEXTS) == {"en", *readme_catalog.LANGUAGES}
    for lang, table in readme_catalog.TEXTS.items():
        assert set(table) == keys, lang
        assert all(table.values()), lang
        # the sentences keep the place of what they are filled with
        assert "{size}" in table["irregular"] and "{size}" in table["units"], lang
        assert "{pattern}" in table["see_through"], lang


def test_label_fallbacks():
    assert readme_catalog._t("fr", "trees") == "Arbres"
    # an unknown language reads English, an unknown key gives the default
    assert readme_catalog._t("xx", "trees") == "Trees"
    assert readme_catalog._t("fr", "tree.bushy", "bushy") == "bushy"
    assert readme_catalog._t("fr", "nothing") == "nothing"
    assert readme_catalog._header("de", "", "tree", "height") == ["", "Baum", "Höhe"]


def test_tables_in_french(root: Path):
    (root / "trees/items/oak/thumb.webp").write_bytes(b"x")
    dump(
        root / "trees/items/oak/tree.json",
        TREE | {"name": {"en": "Oak", "fr": "Chêne"}},
    )
    seasons = {key: value for key, value in TREE["seasons"].items() if key != "winter"}
    dump(
        root / "trees/items/fig/tree.json",
        TREE | {"name": {"en": "Fig"}, "seasons": seasons},
    )
    block = readme_catalog.render(root, "fr", "../../")
    assert "<summary><b>Arbres</b> (2)</summary>" in block
    assert (
        "|  | Arbre | Nom botanique | Forme | Feuillage | Hauteur | Saisons |" in block
    )
    # the picture is found from doc/fr, the name is the French one
    assert (
        '| <img src="../../trees/items/oak/thumb.webp" width="48" alt=""> '
        "| Chêne<br>`oak` | <i>Quercus robur</i> | arrondi | caduc | 9 m (4-25) "
        "| 4 saisons |"
    ) in block
    # no French name: the English one
    assert (
        "|  | Fig<br>`fig` | <i>Quercus robur</i> | arrondi | caduc | 9 m (4-25) "
        "| printemps, été, automne |"
    ) in block
    assert "|  | `stool` | Stool | assise | 0.3 x 0.3 x 0.45 m | 2 |" in block
    assert "|  | Gravel<br>`gravel` | surface | d'un seul tenant |" in block
    assert "| éléments de 2.4 x 0.15 m | 0.12 m |" in block
    assert "| éléments de 0.3 x 0.2 m, irréguliers | oui |" in block
    assert "| ajourée (grillage) | 1.5 m (0.5-3) | 0 m | oui |  |" in block
    assert "| Arroseur | Marque | Jet | Portée | Arc |" in block
    assert "| Hunter | tuyère | 4.6 m (3.4-4.6) | 1-360° |" in block
    assert "| Philips Hue | borne | 0.77 m | 0.11 m | vers le bas |" in block
    assert "| Silhouette | Dimensions | Empattement | Toit |" in block
    assert (
        "| SUV<br>`suv` | 4.72 \u00d7 1.89 \u00d7 1.68 m | 2.86 m | rigide |" in block
    )
    # the English block is the one written without a language
    assert readme_catalog.render(root, "en") == readme_catalog.render(root)


def test_paths_and_fences_in_french(root: Path):
    surface = PATH["surface"]
    dump(
        root / "paths/items/pavers/path.json",
        PATH | {"surface": surface | {"joints": {"cell": [0.1, 0.2]}}},
    )
    dump(
        root / "paths/items/tracks/path.json",
        PATH | {"surface": surface | {"wheels": {"width": 0.5, "gap": 1.2}}},
    )
    stones = {key: value for key, value in PATH.items() if key != "surface"}
    dump(
        root / "paths/items/stones/path.json",
        stones
        | {
            "kind": "module",
            "module": {"shapes": ["round", "half-moon"], "color": "#888888"},
        },
    )
    dump(
        root / "terraces/items/crazy/terrace.json",
        TERRACE
        | {
            "surface": TERRACE["surface"]
            | {"joints": {"cell": [0.4, 0.6], "pattern": "irregular"}}
        },
    )
    hedge = {key: value for key, value in FENCE.items() if key not in ("open", "posts")}
    dump(root / "fences/items/hedge/fence.json", hedge | {"foliage": {"amount": 1}})
    dump(root / "fences/items/wall/fence.json", hedge | {"coping": True})
    block = readme_catalog.render(root, "fr")
    assert "| surface | éléments posés |" in block
    assert "| surface | bandes de roulement |" in block
    assert "| module | rond, demi-lune |" in block
    assert "| pierres irrégulières, environ 0.6 x 0.4 m |" in block
    assert "| haie | 1.5 m (0.5-3) |" in block
    assert "| pleine | 1.5 m (0.5-3) |" in block


def test_targets_are_the_readmes_that_exist(root: Path):
    assert readme_catalog.targets(root) == [(root / "README.md", "en", "")]
    for lang in ("nl", "fr"):
        (root / "doc" / lang).mkdir(parents=True)
        (root / "doc" / lang / f"README.{lang}.md").write_text("", encoding="utf-8")
    # in the order of LANGUAGES, each with the way back to the root
    assert readme_catalog.targets(root) == [
        (root / "README.md", "en", ""),
        (root / "doc/fr/README.fr.md", "fr", "../../"),
        (root / "doc/nl/README.nl.md", "nl", "../../"),
    ]


def test_command_refreshes_the_translations(root: Path, capsys):
    (root / "trees/items/oak/thumb.webp").write_bytes(b"x")
    readme = root / "README.md"
    readme.write_text("# Catalog\n", encoding="utf-8")
    french = root / "doc/fr/README.fr.md"
    french.parent.mkdir(parents=True)
    french.write_text("# Catalogue\n", encoding="utf-8")
    args = ["--root", str(root)]

    assert readme_catalog.main([*args, "--check"]) == 1
    err = capsys.readouterr().err
    assert "README.md is not up to date" in err
    assert "doc/fr/README.fr.md is not up to date" in err

    assert readme_catalog.main(args) == 0
    out = capsys.readouterr().out
    assert "README.md updated" in out and "doc/fr/README.fr.md updated" in out
    text = french.read_text(encoding="utf-8")
    assert "## Contenu du catalogue" in text and "<b>Arbres</b> (1)" in text
    assert 'src="../../trees/items/oak/thumb.webp"' in text
    assert 'src="trees/items/oak/thumb.webp"' in readme.read_text(encoding="utf-8")
    assert readme_catalog.main([*args, "--check"]) == 0

    # one broken file is reported, the others are still refreshed
    readme.write_text(readme_catalog.END, encoding="utf-8")
    french.write_text("# Catalogue\n", encoding="utf-8")
    assert readme_catalog.main(args) == 1
    captured = capsys.readouterr()
    assert "README.md: " in captured.err and "markers" in captured.err
    assert "doc/fr/README.fr.md updated" in captured.out
    assert "<b>Arbres</b> (1)" in french.read_text(encoding="utf-8")


def test_the_materials_table(root: Path):
    dump(
        root / "materials/items/steel/material.json",
        MATERIAL
        | {
            "name": {"en": "Steel", "fr": "Acier"},
            "category": "metal",
            "metalness": 0.9,
            "surface": {"color": "#b4b9be", "roughness": 0.3},
        },
    )
    dump(
        root / "materials/items/linen/material.json",
        MATERIAL
        | {
            "name": {"en": "Linen"},
            "category": "fabric",
            "surface": {"color": "#d6c8ad", "roughness": 0.5},
        },
    )
    dump(
        root / "materials/items/raw/material.json",
        MATERIAL
        | {"name": {"en": "Raw"}, "category": "other", "surface": {"color": "#d6c8ad"}},
    )
    block = readme_catalog.render(root)
    assert "<summary><b>Materials</b> (4)</summary>" in block
    assert "|  | Material | Family | Finish |" in block
    rows = [
        line
        for line in block.splitlines()
        if "`light-oak`" in line
        or "`steel`" in line
        or "`linen`" in line
        or "`raw`" in line
    ]
    assert rows == [
        "|  | Linen<br>`linen` | fabric | satin |",
        "|  | Steel<br>`steel` | metal | glossy, metallic |",
        "|  | Raw<br>`raw` | other | matt |",
        "|  | Oak<br>`light-oak` | wood | matt |",
    ]
    french = readme_catalog.render(root, "fr")
    assert "<summary><b>Matières</b> (4)</summary>" in french
    assert "|  | Acier<br>`steel` | métal | brillant, métallique |" in french
