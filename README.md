# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Current Build (Diagnostic 0.1.9)
- Inherits from `@common.button` with `default`, `hover`, and `pressed` states (enabling the standard `random.click` sound on activation).
- Maps `button.menu_select` directly to `button.hotbar_inventory_right` with `consume_event: true`, `always_handle_pointer: true`, `focus_enabled: false`, and `default_focus_precedence: 10`.
- Replaces the undefined `$white` variable with `[1.0, 1.0, 1.0]` to eliminate `Expected variable not found in ancestor tree: '$white'` warnings in the Content Log.

## Verified iPad Test Findings
- **Working:** Button rendering, click audio feedback, and hotbar slot cycling (`button.hotbar_inventory_right`) all work cleanly when another finger is already touching/moving the camera.
- **Known Engine Limitation:** On iPad touch controls (Bedrock 1.21+), a single-finger tap on the right-side gameplay area (`bottom_right`) is intercepted by the native C++ camera-look touch handler before reaching custom JSON UI elements in `hud_screen.json`. This behavior persisted across raw `button`, `@common.button`, `always_handle_pointer`, `consume_event`, and `inline_modal` tests.

## Test
1. Import the `.mcpack` (from GitHub Actions artifacts or packaged from `manifest.json` and `ui/`) into a test world.
2. Activate it and make sure older Hotbar Cycler packs are disabled.
3. Tap the `>` button to verify the click sound and hotbar cycling behavior.

## In-game customization limitation
Bedrock's pack-settings gear can expose toggles and sliders, but the documented Resource Pack setting queries are Molang queries. The documented execution contexts are entity/rendering systems (such as render controllers, animations, particles, and entity definitions), not JSON UI HUD layout properties. The Behavior Pack Script API can read Behavior Pack settings, but it does not provide a documented API for changing a Resource Pack's JSON UI controls at runtime.

Therefore this project does not add fake in-game sliders for HUD size, opacity, position, or direction. A real implementation of those controls needs a supported client-side UI/runtime mechanism that can apply the values to the HUD.

## License
MIT
