# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Current Build (Diagnostic 0.1.10)
- Inherits from `@common.button` with `default`, `hover`, and `pressed` states (enabling the standard `random.click` sound on activation).
- Maps `button.menu_select` directly to `button.hotbar_inventory_right` with `consume_event: true`, `always_handle_pointer: true`, `focus_enabled: false`, and `default_focus_precedence: 10`.
- **Fix for single-finger taps:** adds `prevent_touch_input: true` to the button. This documented Input property tells the touch layer that this element blocks touch input, so a tap on the button is not also treated as a camera-look/attack touch by the native handler. It was the one Input property not tried in 0.1.9 (which tried raw `button`, `@common.button`, `always_handle_pointer`, `consume_event`, and `inline_modal`).
- Replaces the undefined `$white` variable with `[1.0, 1.0, 1.0]` to eliminate `Expected variable not found in ancestor tree: '$white'` warnings in the Content Log.

## Verified iPad Test Findings
- **Working (0.1.9):** Button rendering, click audio feedback, and hotbar slot cycling (`button.hotbar_inventory_right`) all work cleanly when another finger is already touching/moving the camera.
- **Problem (0.1.9):** A single-finger tap on the right-side gameplay area (`bottom_right`) was intercepted by the native camera-look touch handler before reaching the custom JSON UI button, so the button did nothing on its own.
- **Why 0.1.10 should fix it:** Working HUD packs use the exact same pattern for hotbar buttons — e.g. Gote-Supporter's `hud_screen.json` defines `@common.button` controls with `$pressed_button_name: "button.hotbar_inventory_right"` / `"button.hotbar_inventory_left"` and `prevent_touch_input: true` directly on the button, including buttons anchored at `bottom_right`. Vanilla toast-screen buttons use `prevent_touch_input: true` the same way. 0.1.10 copies that pattern; it still needs a single-finger re-test on iPad to confirm.

## Test
1. Import the `.mcpack` (from GitHub Actions artifacts or packaged from `manifest.json` and `ui/`) into a test world.
2. Activate it and make sure older Hotbar Cycler packs are disabled.
3. Tap the `>` button to verify the click sound and hotbar cycling behavior.

## In-game customization limitation
Bedrock's pack-settings gear can expose toggles and sliders, but the documented Resource Pack setting queries are Molang queries. The documented execution contexts are entity/rendering systems (such as render controllers, animations, particles, and entity definitions), not JSON UI HUD layout properties. The Behavior Pack Script API can read Behavior Pack settings, but it does not provide a documented API for changing a Resource Pack's JSON UI controls at runtime.

Therefore this project does not add fake in-game sliders for HUD size, opacity, position, or direction. A real implementation of those controls needs a supported client-side UI/runtime mechanism that can apply the values to the HUD.

## License
MIT
