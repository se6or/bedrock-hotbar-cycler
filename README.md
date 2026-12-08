# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Diagnostic 0.1.6

- Removes the experimental pointer/input flags to isolate the touch mapping.
- Maps `button.menu_select` directly to `button.hotbar_inventory_right`.
- Uses the native hotbar-right action rather than the intermediate inventory-right action.

This is a diagnostic build, **not a confirmed one-finger touch fix**. It must be tested on the target iPad.

## Test

1. Import this MCpack into a test world.
2. Activate it and make sure older Hotbar Cycler packs are disabled.
3. Tap the arrow once using only one finger, without touching the camera.
4. Check whether the selected hotbar slot advances exactly one slot.

The default `main` branch remains unchanged. This build does not claim to provide live in-game button customization.

## In-game customization limitation

Bedrock's pack-settings gear can expose toggles and sliders, but the documented Resource Pack setting queries are Molang queries. The documented execution contexts are entity/rendering systems (such as render controllers, animations, particles, and entity definitions), not JSON UI HUD layout properties. The Behavior Pack Script API can read Behavior Pack settings, but it does not provide a documented API for changing a Resource Pack's JSON UI controls at runtime.

Therefore this project does not add fake in-game sliders for HUD size, opacity, position, or direction. A real implementation of those controls needs a supported client-side UI/runtime mechanism that can apply the values to the HUD.

## License

MIT
