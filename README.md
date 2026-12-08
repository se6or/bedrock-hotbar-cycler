# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Current prototype: 0.1.4

- Targets Minecraft Bedrock 1.26.62.
- Adds a HUD button intended to advance the selected hotbar slot.
- Maps a tap (`button.menu_select`) to `button.hotbar_inventory_right`.
- Includes pointer/input flags intended to reduce interference with camera touch input.

## Known limitations

- The one-finger tap behavior is **not confirmed** on iPad. In the reported test, the button only triggered when a second finger interacted with the camera. The current resource-pack mapping has not solved that issue.
- There is no working in-game settings panel yet.
- Size, position, opacity, enable/disable, and direction are currently fixed in `ui/hud_screen.json`; changing them requires editing the pack and rebuilding it.
- Resource-pack Pack Settings are not documented as inputs to JSON UI layout properties. Their documented Molang access is for resource-pack rendering systems such as render controllers, animations, particles, and entity definitions. Adding sliders to the manifest would therefore not prove that the HUD button can use them.

## Build

GitHub Actions validates the manifest and HUD JSON, checks that the intended hotbar mapping is present, and packages an MCpack. The artifact filename is derived from the version in `manifest.json`.

## Install and test

Import the generated `.mcpack`, activate it in a test world's Resource Packs, and make sure only one Hotbar Cycler version is active. Test the button with one finger while leaving the camera area untouched. This build is a prototype, not a confirmed fix.

## License

MIT
