# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Diagnostic 0.1.5
This branch isolates the button mapping from the pointer flags used in 0.1.4.

- Removes the experimental pointer/input flags and event-consumption overrides.
- Maps a tap (`button.menu_select`) to `button.inventory_right`.
- Mojang's current sample HUD globally maps `button.inventory_right` to `button.hotbar_inventory_right`.

This is a diagnostic hypothesis, not a confirmed fix. It tests whether routing through the native inventory-right input path behaves better on touch devices.

## Test
Import this branch's MCpack into a test world and activate it. Test one tap on the custom arrow without touching the camera. Compare with 0.1.4 and report whether the selected hotbar slot advances once, repeatedly, or not at all.

The default `main` branch remains unchanged. This branch does not add in-game customization settings.

## License
MIT
