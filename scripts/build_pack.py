import json
import os
import uuid
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
PACKAGE = DIST / "package"

def load_json(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)

manifest = load_json(ROOT / "manifest.json")
hud = load_json(ROOT / "ui" / "hud_screen.json")
config = load_json(ROOT / "config.json")

assert manifest.get("format_version") == 2, "Unexpected manifest format_version"
header = manifest["header"]
version = header["version"]
assert isinstance(version, list) and len(version) == 3, "Header version must be [major, minor, patch]"
assert manifest["modules"][0]["version"] == version, "Header and module versions must match"
uuid.UUID(header["uuid"])
uuid.UUID(manifest["modules"][0]["uuid"])

assert isinstance(config.get("enabled"), bool), "config.enabled must be true or false"
size = config.get("size")
opacity = config.get("opacity")
assert isinstance(size, int) and 24 <= size <= 96, "config.size must be an integer from 24 to 96"
assert isinstance(opacity, (int, float)) and 0.1 <= opacity <= 1.0, "config.opacity must be from 0.1 to 1.0"
position = config.get("position", {})
anchor = position.get("anchor")
allowed_anchors = {"top_left", "top_middle", "top_right", "left_middle", "center", "right_middle", "bottom_left", "bottom_middle", "bottom_right"}
assert anchor in allowed_anchors, f"position.anchor must be one of {sorted(allowed_anchors)}"
offset_x, offset_y = position.get("offset_x"), position.get("offset_y")
assert isinstance(offset_x, int) and isinstance(offset_y, int), "position offsets must be integers"
direction = config.get("direction")
assert direction in {"left", "right"}, "config.direction must be left or right"

button = hud["hotbar_cycler_button"]
button["size"] = [size, size]
button["alpha"] = float(opacity)
button["anchor_from"] = anchor
button["anchor_to"] = anchor
button["offset"] = [offset_x, offset_y]
button["controls"][0]["arrow"]["text"] = "‹" if direction == "left" else "›"
button["button_mappings"][0]["to_button_id"] = (
    "button.hotbar_inventory_left" if direction == "left" else "button.hotbar_inventory_right"
)

root_mods = hud["root_panel"]["modifications"]
insert = root_mods[0]["value"]
if config["enabled"]:
    insert[:] = [{"hotbar_cycler_button@hud.hotbar_cycler_button": {}}]
else:
    insert.clear()

version_text = ".".join(str(part) for part in version)
DIST.mkdir(exist_ok=True)
PACKAGE.mkdir(parents=True, exist_ok=True)
(PACKAGE / "ui").mkdir(parents=True, exist_ok=True)
(PACKAGE / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
(PACKAGE / "ui" / "hud_screen.json").write_text(json.dumps(hud, indent=2) + "\n", encoding="utf-8")
artifact = DIST / f"Hotbar-Cycler-{version_text}.mcpack"
with zipfile.ZipFile(artifact, "w", zipfile.ZIP_DEFLATED) as archive:
    for path in PACKAGE.rglob("*"):
        if path.is_file():
            archive.write(path, path.relative_to(PACKAGE).as_posix())

if "GITHUB_OUTPUT" in os.environ:
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"version={version_text}\n")
print(f"Built {artifact.name}")
print(f"Button enabled: {config['enabled']}; size: {size}; opacity: {opacity}; direction: {direction}")
