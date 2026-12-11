"""House catalog rules: what an entry must follow, beyond its JSON Schema.

Canonical copy: house-catalog/client/. `scripts/validate.py` (CI, pre-commit,
releases) and the tools editing the catalog (catalog editor) share this one
implementation, so that a draft is accepted by the editor exactly when the CI
accepts it. Tools get a copy through `scripts/sync_client.py`; edit it here,
never in a copy.

Same interface as `catalog_rules.py` of reeftech-catalog, so that a tool
handling both catalogs drives them the same way. No Home Assistant dependency;
needs `jsonschema` and `referencing`. Everything works on data already read
(dicts, file names and sizes), never on the repository layout:

    validators = load_validators(schema_dir)        # schema/ of the repository,
                                                    # or schema.zip of a release
    ctx = Context(trees=..., objects=..., fish=..., fences=...)
    report = validate_draft("tree", "oak", data, {"tree.json": 900}, ctx, validators)
    report.errors, report.warnings

`Context` holds the *other* entries a draft is checked against: when a draft
replaces an entry, leave that entry out of the context.
"""

from __future__ import annotations

import json
import math
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field, fields
from itertools import pairwise
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

# Languages of the ecosystem. English is mandatory, the others are reported
# as missing (warning) so translators know what to fill in.
KNOWN_LANGS = ("en", "fr", "de", "es", "it", "pl", "pt")

# Files allowed next to a descriptor, with their size limit in bytes.
ASSET_FILES = {
    "image.webp": 300_000,
    "image.png": 300_000,
    "thumb.webp": 40_000,
}
DESCRIPTOR_MAX = 32_000

SEASONS = ("spring", "summer", "autumn", "winter")
#: Shapes of the plants that live on the water of a basin: no trunk, and leaves that spread wider than
#: the plant is high
WATER_SHAPES = ("floating", "emergent")

#: How far the footprint of an object may be off its origin, in metres
CENTER_TOLERANCE = 0.02
#: A part reaching lower than this under the ground is an error, in metres
GROUND_TOLERANCE = 0.01
#: Largest size of an object along any axis, in metres
OBJECT_MAX = 20.0
#: Longest fish, in metres
FISH_MAX = 2.0
#: Thickness of the walls a coping is laid on, and how far it juts out when it does not say, in metres
COPING_WALL = 0.4
COPING_OVERHANG = 0.03
#: Thinnest fence a coping can be laid on (a wall), in metres
COPING_MIN_THICKNESS = 0.1
#: Kinds of light fitting that stand on a post
LIGHT_ON_POST = ("stake", "bollard", "post")
#: Tallest a recessed fitting stands over what carries it, in metres
LIGHT_RECESSED_MAX = 0.1
#: Shortest a lamp post stands, in metres
LIGHT_POST_MIN = 1.5
#: How efficient a photovoltaic module may be, its power over its area (1000 W/m² of sun):
#: outside these bounds, the size or the power of the entry is wrong
PANEL_EFFICIENCY = (0.05, 0.33)
#: Height of the floor of a car over the ground when its entry gives none, in metres
VEHICLE_CLEARANCE = 0.16
#: Smallest share of the length a roof takes over the seats of a car that has one
VEHICLE_ROOF_MIN = 0.08

#: Descriptor file of each kind of entry
DESCRIPTORS = {
    "tree": "tree.json",
    "object": "object.json",
    "pond_fish": "pond_fish.json",
    "path": "path.json",
    "terrace": "terrace.json",
    "wall": "wall.json",
    "coping": "coping.json",
    "fence": "fence.json",
    "sprinkler": "sprinkler.json",
    "light": "light.json",
    "solar_panel": "solar_panel.json",
    "vehicle": "vehicle.json",
    "material": "material.json",
}
#: Folder of each kind, from the root of the repository
FOLDERS = {
    "tree": "trees/items",
    "object": "objects/items",
    "pond_fish": "pond_fish/items",
    "path": "paths/items",
    "terrace": "terraces/items",
    "wall": "walls/items",
    "coping": "copings/items",
    "fence": "fences/items",
    "sprinkler": "sprinklers/items",
    "light": "lights/items",
    "solar_panel": "solar/items",
    "vehicle": "vehicles/items",
    "material": "materials/items",
}


@dataclass
class Report:
    """Errors (the entry is refused) and warnings (it is accepted, but could be better)."""

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, where: str, message: str) -> None:
        self.errors.append(f"{where}: {message}")

    def warn(self, where: str, message: str) -> None:
        self.warnings.append(f"{where}: {message}")


@dataclass
class Context:
    """The entries a draft is checked against, by id."""

    trees: dict[str, dict[str, Any]] = field(default_factory=dict)
    objects: dict[str, dict[str, Any]] = field(default_factory=dict)
    fish: dict[str, dict[str, Any]] = field(default_factory=dict)
    paths: dict[str, dict[str, Any]] = field(default_factory=dict)
    terraces: dict[str, dict[str, Any]] = field(default_factory=dict)
    walls: dict[str, dict[str, Any]] = field(default_factory=dict)
    copings: dict[str, dict[str, Any]] = field(default_factory=dict)
    fences: dict[str, dict[str, Any]] = field(default_factory=dict)
    sprinklers: dict[str, dict[str, Any]] = field(default_factory=dict)
    lights: dict[str, dict[str, Any]] = field(default_factory=dict)
    solar_panels: dict[str, dict[str, Any]] = field(default_factory=dict)
    vehicles: dict[str, dict[str, Any]] = field(default_factory=dict)
    materials: dict[str, dict[str, Any]] = field(default_factory=dict)


def where_of(kind: str, entry_id: str) -> str:
    """Location of an entry in the repository, as shown in the reports."""
    return f"{FOLDERS[kind]}/{entry_id}"


def load_validators(schema_dir: Path) -> dict[str, Draft202012Validator]:
    """One validator per kind of entry, from a folder of `<kind>.schema.json`."""
    resources = []
    schemas = {}
    for path in schema_dir.glob("*.schema.json"):
        schema = json.loads(path.read_text(encoding="utf-8"))
        resources.append((schema["$id"], Resource.from_contents(schema)))
        schemas[path.name.split(".")[0]] = schema
    registry = Registry().with_resources(resources)
    return {
        name: Draft202012Validator(schema, registry=registry)
        for name, schema in schemas.items()
        if name != "common"
    }


# -- generic checks -------------------------------------------------------------


def check_schema(
    report: Report, where: str, data: Any, validator: Draft202012Validator
) -> bool:
    """Report what the JSON Schema refuses; True when it accepts the data."""
    errors = sorted(validator.iter_errors(data), key=lambda e: [str(p) for p in e.path])
    for err in errors:
        location = "/".join(str(p) for p in err.path) or "(root)"
        report.error(where, f"{location}: {err.message}")
    return not errors


def check_files(
    report: Report, where: str, files: Mapping[str, int], descriptor: str
) -> None:
    """The files of an entry (name -> size in bytes): descriptor, visuals, limits."""
    if descriptor not in files:
        report.error(where, f"missing {descriptor}")
    for name, size in files.items():
        if name == descriptor:
            limit = DESCRIPTOR_MAX
        elif name in ASSET_FILES:
            limit = ASSET_FILES[name]
        else:
            report.error(
                where,
                f"unexpected file {name!r} (allowed: {descriptor}, {', '.join(ASSET_FILES)})",
            )
            continue
        if size > limit:
            report.error(where, f"{name} is {size} bytes, limit {limit}")
    if "image.webp" in files and "image.png" in files:
        report.error(where, "image.webp and image.png both present, keep one")


def _check_i18n(report: Report, where: str, texts: dict[str, str]) -> None:
    missing = [lang for lang in KNOWN_LANGS if lang not in texts]
    if missing:
        report.warn(where, f"missing translations: {', '.join(missing)}")


def _has_image(files: Mapping[str, int]) -> bool:
    return any(name.startswith("image.") for name in files)


# -- geometry of an object --------------------------------------------------------


def rotation(yaw: float, pitch: float, roll: float) -> list[list[float]]:
    """Matrix turning a part: yaw about y, then pitch about x, then roll about z.

    Angles in degrees; the matrix is Ry(yaw) . Rx(pitch) . Rz(roll), the order
    `YXZ` of three.js, applied to column vectors (x, y, z).
    """
    cy, sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    cx, sx = math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
    cz, sz = math.cos(math.radians(roll)), math.sin(math.radians(roll))
    return [
        [cy * cz + sy * sx * sz, -cy * sz + sy * sx * cz, sy * cx],
        [cx * sz, cx * cz, -sx],
        [-sy * cz + cy * sx * sz, sy * sz + cy * sx * cz, cy * cx],
    ]


def part_center(part: Mapping[str, Any]) -> tuple[float, float, float]:
    """Centre of a part: where it turns about."""
    return (
        float(part.get("x", 0)),
        float(part.get("elevation", 0)) + part["height"] / 2,
        float(part.get("z", 0)),
    )


def part_extent(part: Mapping[str, Any]) -> tuple[float, float, float]:
    """Half sizes, along x, y and z, of the box around a turned part.

    Exact for a box and for an ellipsoid; for a cylinder and a cone it is the box
    around their own box, slightly larger than them when they are turned.
    """
    half = (part["width"] / 2, part["height"] / 2, part["depth"] / 2)
    matrix = rotation(part.get("yaw", 0), part.get("pitch", 0), part.get("roll", 0))
    if part["shape"] == "sphere":
        values = [
            math.sqrt(sum((row[k] * half[k]) ** 2 for k in range(3))) for row in matrix
        ]
    else:
        values = [sum(abs(row[k]) * half[k] for k in range(3)) for row in matrix]
    return values[0], values[1], values[2]


def object_bounds(
    parts: Iterable[Mapping[str, Any]],
) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    """Lowest and highest corner (x, y, z) of the box around all the parts."""
    low = [math.inf] * 3
    high = [-math.inf] * 3
    for part in parts:
        center = part_center(part)
        extent = part_extent(part)
        for axis in range(3):
            low[axis] = min(low[axis], center[axis] - extent[axis])
            high[axis] = max(high[axis], center[axis] + extent[axis])
    return (low[0], low[1], low[2]), (high[0], high[1], high[2])


def object_size(parts: Iterable[Mapping[str, Any]]) -> tuple[float, float, float]:
    """Width, height and depth of an object, in metres (height from the ground)."""
    low, high = object_bounds(parts)
    return (high[0] - low[0], high[1], high[2] - low[2])


# -- one rule set per kind ------------------------------------------------------


def _check_varieties(report, where, data) -> None:
    """Varieties colour what the seasons show: blossom, fruits."""
    varieties = data.get("varieties", [])
    seen: set[str] = set()
    for variety in varieties:
        if variety["id"] in seen:
            report.error(where, f"variety {variety['id']!r} is listed twice")
        seen.add(variety["id"])
        if "flowers" not in variety and "fruits" not in variety:
            report.error(where, f"variety {variety['id']!r} changes no colour")
    for key in ("flowers", "fruits"):
        shown = any(key in look for look in data["seasons"].values())
        if not shown and any(key in variety for variety in varieties):
            report.error(where, f"varieties colour the {key}, but no season shows any")


def _check_tree(report, where, entry_id, data, files, ctx) -> None:
    _check_i18n(report, where, data["name"])

    height = data["height"]
    if not height["min"] <= height["default"] <= height["max"]:
        report.error(where, f"height needs min <= default <= max, got {height}")
    trunk = data["trunk"]
    water = data["shape"] in WATER_SHAPES
    if water and trunk["height"]:
        report.error(
            where,
            f"a plant of the water has no trunk: trunk height must be 0, got {trunk['height']} "
            "(trunk radius is the one of its stalks)",
        )
    if trunk["height"] >= height["default"]:
        report.error(
            where,
            f"trunk height {trunk['height']} must be below the tree height {height['default']}",
        )
    if trunk["radius"] >= data["crown_radius"]:
        report.error(
            where,
            f"trunk radius {trunk['radius']} must be below the crown radius {data['crown_radius']}",
        )
    # (the leaves of a plant of the water lie on it: they spread wider than it is high)
    if not water and data["crown_radius"] > height["default"]:
        report.error(
            where,
            f"crown radius {data['crown_radius']} is implausible for a tree of {height['default']} m",
        )

    latin = data.get("latin")
    if latin is not None:
        for other_id, other in ctx.trees.items():
            if str(other.get("latin", "")).lower() == latin.lower():
                report.error(where, f"latin {latin!r} already used by {other_id!r}")
                break

    _check_varieties(report, where, data)

    missing = [season for season in SEASONS if season not in data["seasons"]]
    if missing and not data["evergreen"]:
        report.warn(
            where,
            f"deciduous tree without {', '.join(missing)}: drawn like summer then",
        )
    if not _has_image(files):
        report.warn(where, "no picture, only the icon will be shown")


def _check_object(report, where, entry_id, data, files, ctx) -> None:
    _check_i18n(report, where, data["name"])

    low, high = object_bounds(data["parts"])
    width, height, depth = high[0] - low[0], high[1], high[2] - low[2]
    if max(width, height, depth) > OBJECT_MAX:
        report.error(
            where,
            f"{width:.2f} x {height:.2f} x {depth:.2f} m is larger than {OBJECT_MAX:g} m",
        )
    if low[1] < -GROUND_TOLERANCE:
        report.error(where, f"a part reaches {-low[1]:.3f} m under the ground")
    elif low[1] > GROUND_TOLERANCE:
        report.warn(where, f"floats {low[1]:.3f} m above the ground")
    for axis, name in ((0, "x"), (2, "z")):
        offset = (low[axis] + high[axis]) / 2
        if abs(offset) > CENTER_TOLERANCE:
            report.error(
                where,
                f"footprint off centre along {name}: shift every part by {-offset:+.3f} m",
            )
    for index, part in enumerate(data["parts"]):
        if part.get("glow") == "screen" and part["shape"] != "box":
            report.error(
                where,
                f"part {index}: a screen is a box (its front face shows the picture), "
                f"not a {part['shape']}",
            )
    camera = data.get("camera")
    if data["category"] == "camera" and camera is None:
        report.error(where, "a camera says what it sees: add `camera`")
    if camera is not None and data["category"] != "camera":
        report.error(where, f"`camera` on a {data['category']}: only for a camera")
    if camera is not None and camera.get("models") and not camera.get("brand"):
        report.error(where, "models without a brand: they are matched with its maker")
    if data.get("cold") is not None and data["category"] != "appliance":
        report.error(where, f"`cold` on a {data['category']}: only for an appliance")
    if not _has_image(files):
        report.warn(where, "no picture, only the icon will be shown")


def _check_fish(report, where, entry_id, data, files, ctx) -> None:
    _check_i18n(report, where, data["name"])

    length = data["length"]
    if not length["min"] <= length["default"] <= length["max"]:
        report.error(where, f"length needs min <= default <= max, got {length}")
    if length["max"] > FISH_MAX:
        report.error(
            where, f"a fish of {length['max']} m is larger than {FISH_MAX:g} m"
        )

    latin = data.get("latin")
    if latin is not None:
        for other_id, other in ctx.fish.items():
            if str(other.get("latin", "")).lower() == latin.lower():
                report.error(where, f"latin {latin!r} already used by {other_id!r}")
                break

    seen: set[str] = set()
    for variety in data["varieties"]:
        here = f"{where} variety {variety['id']}"
        if variety["id"] in seen:
            report.error(here, "id used twice")
        seen.add(variety["id"])
        _check_i18n(report, here, variety["name"])
        patches = variety.get("patches", [])
        covered = sum(
            p["amount"] for p in patches if p.get("where", "anywhere") != "head"
        )
        if covered > 1:
            report.error(
                here,
                f"the patches cover {covered:.2f} of the back, more than all of it",
            )
        if any(p["color"] == variety["base"] for p in patches):
            report.warn(here, "a patch has the colour of the body: it does not show")
    if not _has_image(files):
        report.warn(where, "no picture, only the icon will be shown")


def _check_bounds(report, where, data) -> None:
    """A width offered to the user: min <= default <= max."""
    width = data.get("width")
    if width is not None and not width["min"] <= width["default"] <= width["max"]:
        report.error(where, f"width needs min <= default <= max, got {width}")


def _check_speckles(report, where, speckles) -> None:
    covered = sum(s["amount"] for s in speckles)
    if covered > 1:
        report.error(
            where, f"the grains cover {covered:.2f} of the strip, more than all of it"
        )
    for speckle in speckles:
        if speckle["amount"] == 0:
            report.warn(where, f"a grain of {speckle['color']} covers nothing")


def _check_surface(report, where, surface) -> None:
    """A painted surface: of a path, a terrace, a wall, a coping or a fence."""
    _check_speckles(report, where, surface.get("speckles", []))
    wheels = surface.get("wheels")
    if wheels is not None:
        _check_speckles(report, f"{where} wheels", wheels.get("speckles", []))
        edges = []
        for low, high in wheels["bands"]:
            if low >= high:
                report.error(where, f"wheel track [{low}, {high}] has no width")
            edges.append((low, high))
        for (a_low, a_high), (b_low, b_high) in pairwise(edges):
            if b_low < a_high:
                report.error(
                    where,
                    f"wheel tracks [{a_low}, {a_high}] and [{b_low}, {b_high}] overlap",
                )
    joints = surface.get("joints")
    if joints is not None:
        if joints["color"] == surface["color"]:
            report.warn(
                where, "the joints have the colour of the units: they do not show"
            )
        _check_joints(report, where, surface, joints)


def _check_joints(report, where, surface, joints) -> None:
    """The units a surface is laid in: their tints, and what an irregular pattern reads."""
    seen = {surface["color"]}
    share = 0.0
    for tint in joints.get("tints", []):
        if tint["color"] in seen:
            report.error(
                where, f"tint {tint['color']} is the base colour or is listed twice"
            )
        seen.add(tint["color"])
        share += tint["amount"]
    if share > 1 + 1e-9:
        report.error(
            where, f"the tints cover {share:g} of the units: more than all of them"
        )
    if joints.get("pattern", "rows") != "irregular":
        if "relief" in joints:
            report.warn(where, "`relief` is only drawn on irregular stones")
        return
    if joints.get("stagger"):
        report.warn(
            where, "irregular stones are not laid in rows: `stagger` is not read"
        )
    tile = surface.get("tile", 2)
    largest = max(joints["cell"])
    if tile < 2 * largest:
        report.warn(
            where,
            f"a tile of {tile} m holds less than two stones of {largest} m: "
            "the same ones repeat side by side",
        )


def _check_module(report, where, data) -> None:
    module = data["module"]
    along, across = module["size"]
    thickness = module.get("thickness", 0.06)
    if thickness > min(along, across):
        report.warn(
            where,
            f"an element {thickness} m thick and {min(along, across)} m wide is a post, not a step",
        )
    seen = set()
    for color in module["colors"]:
        if color in seen:
            report.error(where, f"colour {color} is listed twice")
        seen.add(color)
    width = data.get("width")
    if width is not None and across > width["max"]:
        report.error(
            where,
            f"an element {across} m across never fits a path of at most {width['max']} m",
        )


def _check_path(report, where, entry_id, data, files, ctx) -> None:
    _check_i18n(report, where, data["name"])
    _check_bounds(report, where, data)
    if data["kind"] == "surface":
        _check_surface(report, where, data["surface"])
    else:
        _check_module(report, where, data)
    if not _has_image(files):
        report.warn(where, "no picture, only the icon will be shown")


def _check_terrace(report, where, entry_id, data, files, ctx) -> None:
    _check_i18n(report, where, data["name"])
    _check_surface(report, where, data["surface"])
    if not _has_image(files):
        report.warn(where, "no picture, only the icon will be shown")


def _check_wall(report, where, entry_id, data, files, ctx) -> None:
    _check_i18n(report, where, data["name"])
    surface = data["surface"]
    _check_surface(report, where, surface)
    joints = surface.get("joints")
    if joints is not None and joints["cell"][0] > joints["cell"][1]:
        report.warn(
            where,
            f"units {joints['cell'][0]} m high and {joints['cell'][1]} m long stand on end: "
            "the height of a course comes first, then the length of a unit",
        )
    coping = data.get("coping")
    if coping is not None and coping["color"] == surface["color"]:
        report.warn(where, "the coping has the colour of the faces: it does not show")
    if not _has_image(files):
        report.warn(where, "no picture, only the icon will be shown")


def _check_coping(report, where, entry_id, data, files, ctx) -> None:
    _check_i18n(report, where, data["name"])
    surface = data["surface"]
    _check_surface(report, where, surface)
    overhang = data.get("overhang", COPING_OVERHANG)
    joints = surface.get("joints")
    if joints is not None and joints.get("pattern", "rows") == "rows":
        across = COPING_WALL + 2 * overhang
        if joints["cell"][0] < across:
            report.warn(
                where,
                f"rows {joints['cell'][0]} m deep on a coping {across:.2f} m wide: "
                "a joint runs along the wall, in the middle of the coping",
            )
    if data.get("drop", 0) > 0 and overhang == 0:
        report.warn(
            where,
            "edges that come down over the faces need an overhang: "
            "without one they lie in the faces of the wall",
        )
    if not _has_image(files):
        report.warn(where, "no picture, only the icon will be shown")


def _check_fence(report, where, entry_id, data, files, ctx) -> None:
    _check_i18n(report, where, data["name"])
    height = data["height"]
    if not height["min"] <= height["default"] <= height["max"]:
        report.error(where, f"height needs min <= default <= max, got {height}")
    # the sides of a fence are told apart by this colour while it is edited
    for other_id, other in ctx.fences.items():
        if other["draft"] == data["draft"]:
            report.error(
                where, f"draft colour {data['draft']} already used by {other_id!r}"
            )
            break
    surface = data["surface"]
    _check_surface(report, where, surface)
    if "open" in data:
        if data.get("foliage"):
            report.error(where, "a hedge is not see-through: open and foliage together")
        if "joints" in surface or surface.get("speckles"):
            report.warn(
                where,
                "a see-through fence only shows the colour of its surface: "
                "joints and grains are not drawn",
            )
    if data.get("coping"):
        # a coping is laid on masonry: neither on wires, nor on leaves, nor on a sheet
        if "open" in data or data.get("foliage"):
            report.error(
                where, "a coping is laid on a wall: not with open, not with foliage"
            )
        elif data.get("thickness", 0) < COPING_MIN_THICKNESS:
            report.error(
                where,
                "a coping needs a wall at least "
                f"{COPING_MIN_THICKNESS} m thick, got {data.get('thickness', 0)}",
            )
    if not _has_image(files):
        report.warn(where, "no picture, only the icon will be shown")


def _check_sprinkler(report, where, entry_id, data, files, ctx) -> None:
    # (the name of a model is a proper noun: no translation is asked for)
    radius = data["radius"]
    if not radius["min"] <= radius["default"] <= radius["max"]:
        report.error(where, f"radius needs min <= default <= max, got {radius}")
    arc = data["arc"]
    if arc["min"] > arc["max"]:
        report.error(where, f"arc needs min <= max, got {arc}")
    # a model that only throws a full circle has nothing to set: the view would offer no arc at all
    if arc["min"] == 360:
        report.warn(
            where, "arc starts at 360 degrees: this head can only be a full circle"
        )
    # (no picture is asked for: a model is picked from a list of names, under its icon)


def _check_light(report, where, entry_id, data, files, ctx) -> None:
    # (the name of a model is a proper noun: no translation is asked for)
    kind = data["kind"]
    mast = data.get("mast", 0)
    # only a fitting carried by a post has one: a recessed lens or a wall light stands on what it is fixed to
    if mast and kind not in LIGHT_ON_POST:
        report.error(
            where,
            f"a {kind} stands on no post: mast has to be left out, got {mast}",
        )
    if kind == "recessed" and data["height"] > LIGHT_RECESSED_MAX:
        report.error(
            where,
            f"a recessed fitting stands at most {LIGHT_RECESSED_MAX} m over what "
            f"carries it, got {data['height']}",
        )
    # a lamp post under knee height is a bollard, and the view would draw it as a stick
    if kind == "post" and data["height"] < LIGHT_POST_MIN:
        report.warn(
            where,
            f"a lamp post under {LIGHT_POST_MIN} m is a bollard, got {data['height']}",
        )
    # (no picture is asked for: a model is picked from a list of names, under its icon)


def _check_solar_panel(report, where, entry_id, data, files, ctx) -> None:
    # (the name of a model is a proper noun: no translation is asked for)
    width, height, power = data["width"], data["height"], data["power"]
    # a module is given standing up: a field lays it on its side when the user asks for it
    if height < width:
        report.error(
            where,
            f"a module is given standing up: height has to be its long side, "
            f"got {width} x {height} m",
        )
    efficiency = power / (width * height * 1000)
    low, high = PANEL_EFFICIENCY
    if not low <= efficiency <= high:
        report.error(
            where,
            f"{power} W over {width} x {height} m is {efficiency:.0%} efficient, "
            f"outside {low:.0%}-{high:.0%}: check the size or the power",
        )
    # (no picture is asked for: a model is picked from a list of names, under its icon)


def vehicle_roof(data: Mapping[str, Any]) -> float:
    """Share of the length left to the roof, once the bonnet, the two windows and the boot are taken."""
    return 1 - data["hood"] - data["windscreen"] - data["rear_window"] - data["deck"]


def _check_vehicle(report, where, entry_id, data, files, ctx) -> None:
    # a silhouette is a common noun (an estate car, a convertible): it is read in every language
    _check_i18n(report, where, data["name"])

    length, width, height = data["length"], data["width"], data["height"]
    if width >= length or height >= length:
        report.error(
            where,
            f"a car is longer than it is wide and tall, got {length} x {width} x {height} m",
        )
    wheel = data["wheel"]
    # the axles are set evenly about the middle: both wheels have to stay under the body
    if data["wheelbase"] + wheel > length:
        report.error(
            where,
            f"wheelbase {data['wheelbase']} and wheels of {wheel} m do not fit "
            f"in a length of {length} m",
        )
    belt = data["belt"] * height
    if wheel >= belt:
        report.error(
            where,
            f"wheels of {wheel} m reach the belt line, {belt:.2f} m over the ground",
        )
    clearance = data.get("clearance", VEHICLE_CLEARANCE)
    if clearance >= wheel / 2:
        report.error(
            where,
            f"clearance {clearance} m puts the floor over the axles "
            f"(wheels of {wheel} m)",
        )
    roof = vehicle_roof(data)
    kind = data.get("roof", "hard")
    # a car left open needs no roof at all, any other keeps a little of one over the seats
    if kind != "none" and roof < VEHICLE_ROOF_MIN:
        report.error(
            where,
            f"hood, windscreen, rear_window and deck leave {roof:.2f} of the "
            f"length to the roof, at least {VEHICLE_ROOF_MIN} is needed",
        )
    elif roof < 0:
        report.error(
            where,
            "hood, windscreen, rear_window and deck add up to more than the length",
        )
    if "top" in data and kind != "soft":
        report.error(
            where, f"top is the colour of a soft top: not with a roof that is {kind}"
        )
    # (no picture is asked for: a silhouette is picked from a list of names, under its icon)


def _check_material(report, where, entry_id, data, files, ctx) -> None:
    _check_i18n(report, where, data["name"])
    _check_surface(report, where, data["surface"])
    if data.get("metalness", 0) > 0 and data["category"] != "metal":
        report.warn(
            where,
            f"metalness {data['metalness']} on a {data['category']}: "
            "only a metal mirrors its surroundings",
        )
    if not _has_image(files):
        report.warn(where, "no picture, only the icon will be shown")


_RULES = {
    "tree": _check_tree,
    "object": _check_object,
    "pond_fish": _check_fish,
    "path": _check_path,
    "terrace": _check_terrace,
    "wall": _check_wall,
    "coping": _check_coping,
    "fence": _check_fence,
    "sprinkler": _check_sprinkler,
    "light": _check_light,
    "solar_panel": _check_solar_panel,
    "vehicle": _check_vehicle,
    "material": _check_material,
}
#: Group of `Context` the accepted entries of each kind join
_GROUPS = {
    "tree": "trees",
    "object": "objects",
    "pond_fish": "fish",
    "path": "paths",
    "terrace": "terraces",
    "wall": "walls",
    "coping": "copings",
    "fence": "fences",
    "sprinkler": "sprinklers",
    "light": "lights",
    "solar_panel": "solar_panels",
    "vehicle": "vehicles",
    "material": "materials",
}


# -- entry points ---------------------------------------------------------------


def validate_entry(
    report: Report,
    kind: str,
    entry_id: str,
    data: dict[str, Any],
    files: Mapping[str, int],
    ctx: Context,
    validators: Mapping[str, Draft202012Validator],
) -> bool:
    """Schema, then the rules of the kind. True when the schema accepted the data.

    An accepted entry joins the context: the next ones are checked against it.
    """
    where = where_of(kind, entry_id)
    if not check_schema(report, where, data, validators[kind]):
        return False
    _RULES[kind](report, where, entry_id, data, files, ctx)
    getattr(ctx, _GROUPS[kind])[entry_id] = data
    return True


def validate_draft(
    kind: str,
    entry_id: str,
    data: dict[str, Any],
    files: Mapping[str, int],
    ctx: Context,
    validators: Mapping[str, Draft202012Validator],
) -> Report:
    """Everything the CI checks about one entry, for a tool that edits the catalog.

    `files` maps the file names of the entry, descriptor included, to their
    sizes in bytes. The context is left as it was given.
    """
    report = Report()
    check_files(report, where_of(kind, entry_id), files, DESCRIPTORS[kind])
    scratch = Context(**{f.name: dict(getattr(ctx, f.name)) for f in fields(ctx)})
    validate_entry(report, kind, entry_id, data, files, scratch, validators)
    return report
