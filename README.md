# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Configure the button before building

Edit `config.json` in GitHub, then commit the change to run the build:

- `enabled`: include or omit the button in the generated pack
- `size`: button width and height in pixels (24–96)
- `opacity`: transparency from 0.1 to 1.0
- `position.anchor`: one of the nine screen anchors
- `position.offset_x` and `offset_y`: pixel offsets from that anchor
- `direction`: `left` or `right`

These are **build-time settings**, not an in-game settings screen. To apply changes, rebuild and import the new MCpack. Only one version of this pack should be active.

## Current prototype: 0.1.5

- Targets the current project baseline Minecraft Bedrock 1.26.62.
- Adds a HUD button intended to advance the selected hotbar slot.
- Uses the corresponding left/right hotbar inventory action based on config.
- Generates the MCpack from `config.json` and validates the generated JSON.

## Known limitations

- The one-finger tap behavior is **not confirmed** on iPad. Earlier tests required a second finger interacting with the camera; this build does not claim to fix that input issue.
- There is no supported, verified way for a Resource Pack to expose these JSON UI layout values as live in-game sliders. The settings are therefore edited in `config.json` and applied at build time.
- This remains a prototype. The left direction mapping is included for testing and is not yet confirmed on iPad.

## Build

GitHub Actions runs `python scripts/build_pack.py` and uploads the generated MCpack as an artifact.

## License

MIT
