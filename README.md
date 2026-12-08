# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Current Build (0.1.18)
- Two buttons: `<` (left, `button.hotbar_inventory_left`) and `>` (right, `button.hotbar_inventory_right`), both inheriting from `@common.button` with `default`, `hover`, and `pressed` states (enabling the standard `random.click` sound on activation).
- Both buttons map `button.menu_select` to their hotbar action with `consume_event: true`, `always_handle_pointer: true`, `focus_enabled: false`, and `default_focus_precedence: 10`.
- **Fix for single-finger taps:** adds `prevent_touch_input: true` to both buttons. This documented Input property tells the touch layer that these elements block touch input, so a tap on a button is not also treated as a camera-look/attack touch by the native handler. It was the one Input property not tried in 0.1.9 (which tried raw `button`, `@common.button`, `always_handle_pointer`, `consume_event`, and `inline_modal`).
- Button layout (0.1.18): size 40×40, alpha 0.8, anchor `bottom_right`. Right button `>` at offset `[-18, -145]`, left button `<` at offset `[-60, -145]` (2px gap between them).
- Replaces the undefined `$white` variable with `[1.0, 1.0, 1.0]` to eliminate `Expected variable not found in ancestor tree: '$white'` warnings in the Content Log.
- **No subpack settings (0.1.18):** the gear-slider subpack presets from 0.1.11–0.1.16 were removed at the user's request — they did not reliably change the button on iPad. The pack is now a simple `manifest.json` + `ui/hud_screen.json` pack with no gear settings dialog.

## Verified iPad Test Findings
- **Working (0.1.9):** Button rendering, click audio feedback, and hotbar slot cycling (`button.hotbar_inventory_right`) all work cleanly when another finger is already touching/moving the camera.
- **Problem (0.1.9):** A single-finger tap on the right-side gameplay area (`bottom_right`) was intercepted by the native camera-look touch handler before reaching the custom JSON UI button, so the button did nothing on its own.
- **Fixed (0.1.10, confirmed on iPad):** `prevent_touch_input: true` — the same pattern working HUD packs (e.g. Gote-Supporter) use for `button.hotbar_inventory_right` / `left` buttons, including at `bottom_right`. Single-finger taps now work.
- **Two buttons (0.1.15, confirmed on iPad):** `<` and `>` both render and cycle left/right with a single finger.

## Test
1. Import the `.mcpack` (packaged from `manifest.json` and `ui/`) into a test world.
2. Activate it via Global Resources first, then add it to worlds. Make sure older Hotbar Cycler packs are disabled — only one Hotbar Cycler pack should be active at a time.
3. Tap `<` and `>` with a single finger to verify the click sound and hotbar cycling behavior.

## In-game customization limitation
Bedrock's manifest V3 pack-settings gear can expose toggles and sliders, but the documented Resource Pack setting queries (`query.get_pack_setting`, `query.is_pack_setting_enabled`, `query.is_pack_setting_selected`) are Molang queries. The documented execution contexts are entity/rendering systems (such as render controllers, animations, particles, and entity definitions), not JSON UI HUD layout properties. The Behavior Pack Script API can read Behavior Pack settings, but it does not provide a documented API for changing a Resource Pack's JSON UI controls at runtime.

Therefore this project does not add fake in-game sliders for HUD size, opacity, position, or direction. Subpack presets (0.1.11–0.1.16) were tried as the documented saved-customization path but did not reliably change the button on iPad, so they were removed in 0.1.18. Continuous per-property sliders (e.g. size and opacity independently at any value) would need a supported client-side UI/runtime mechanism that can apply the values to the HUD.

## License
MIT
