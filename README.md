# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Current Build (0.1.16)
- Inherits from `@common.button` with `default`, `hover`, and `pressed` states (enabling the standard `random.click` sound on activation).
- Maps `button.menu_select` directly to `button.hotbar_inventory_right` with `consume_event: true`, `always_handle_pointer: true`, `focus_enabled: false`, and `default_focus_precedence: 10`.
- **Fix for single-finger taps:** adds `prevent_touch_input: true` to the button. This documented Input property tells the touch layer that this element blocks touch input, so a tap on the button is not also treated as a camera-look/attack touch by the native handler. It was the one Input property not tried in 0.1.9 (which tried raw `button`, `@common.button`, `always_handle_pointer`, `consume_event`, and `inline_modal`).
- Replaces the undefined `$white` variable with `[1.0, 1.0, 1.0]` to eliminate `Expected variable not found in ancestor tree: '$white'` warnings in the Content Log.
- **In-game customization via subpack presets (0.1.16):** the pack ships 8 subpacks. In-game, open Settings → Resource Packs → tap the gear icon next to Hotbar Cycler → move the slider to pick a preset. The choice is saved per player by the game.

## Button presets (separate packs — recommended)
The gear-slider subpack presets above did not reliably change the button on iPad (the button stayed the same after moving the slider, even with distinct memory tiers and global-only activation). The reliable alternative is a separate `.mcpack` per preset in `presets/`. Each preset pack has its own UUID and name (e.g. "Hotbar Cycler - Large"), so import the one you want and activate only that one:

| File | Preset |
|---|---|
| `presets/Hotbar-Cycler-Default.mcpack` | Default 40px, bottom_right, alpha 0.8, On |
| `presets/Hotbar-Cycler-Small.mcpack` | Small 28px |
| `presets/Hotbar-Cycler-Large.mcpack` | Large 56px |
| `presets/Hotbar-Cycler-Transparent.mcpack` | Transparent (alpha 0.35) |
| `presets/Hotbar-Cycler-Opaque.mcpack` | Opaque (alpha 1.0) |
| `presets/Hotbar-Cycler-Bottom-Middle.mcpack` | Bottom Middle position |
| `presets/Hotbar-Cycler-Left-Side.mcpack` | Left Side position |
| `presets/Hotbar-Cycler-Hidden-Off.mcpack` | Hidden (Off) |

To switch presets: deactivate the current Hotbar Cycler pack, import the new preset `.mcpack`, activate it, and re-enter the world. Only one Hotbar Cycler pack should be active at a time.

## Button presets (gear slider)
| Slider name | Size | Position | Transparency | Button |
|---|---|---|---|---|
| Default 40px | 40×40 | bottom_right | 0.8 | On |
| Small 28px | 28×28 | bottom_right | 0.8 | On |
| Large 56px | 56×56 | bottom_right | 0.8 | On |
| Transparent | 40×40 | bottom_right | 0.35 | On |
| Opaque | 40×40 | bottom_right | 1.0 | On |
| Bottom Middle | 40×40 | bottom_middle (next to hotbar) | 0.8 | On |
| Left Side | 40×40 | bottom_left | 0.8 | On |
| Hidden (Off) | 40×40 | bottom_right | 0.8 | Off (invisible) |

The root `ui/hud_screen.json` is the same as "Default 40px", so selecting "no subpack" also gives the default button. Each subpack uses a distinct `memory_tier` (0–7, max 1.75 GB so every preset is selectable on iPad) — Bedrock loads the highest-tier subpack the device qualifies for, and sharing one tier across subpacks makes the game always load the last one. "Default 40px" is listed last with the highest tier, so it is the default subpack. After moving the gear slider, re-enter the world for the change to apply.

## Verified iPad Test Findings
- **Working (0.1.9):** Button rendering, click audio feedback, and hotbar slot cycling (`button.hotbar_inventory_right`) all work cleanly when another finger is already touching/moving the camera.
- **Problem (0.1.9):** A single-finger tap on the right-side gameplay area (`bottom_right`) was intercepted by the native camera-look touch handler before reaching the custom JSON UI button, so the button did nothing on its own.
- **Fixed (0.1.10, confirmed on iPad):** `prevent_touch_input: true` — the same pattern working HUD packs (e.g. Gote-Supporter) use for `button.hotbar_inventory_right` / `left` buttons, including at `bottom_right`. Single-finger taps now work.

## Test
1. Import the `.mcpack` (from GitHub Actions artifacts or packaged from `manifest.json`, `ui/`, and `subpacks/`) into a test world.
2. Activate it and make sure older Hotbar Cycler packs are disabled.
3. Tap the `>` button with a single finger to verify the click sound and hotbar cycling behavior.
4. To customize: Settings → Resource Packs → gear icon next to Hotbar Cycler → move the slider to a preset, then re-enter the world.

## In-game customization limitation
Bedrock's manifest V3 pack-settings gear can expose toggles and sliders, but the documented Resource Pack setting queries (`query.get_pack_setting`, `query.is_pack_setting_enabled`, `query.is_pack_setting_selected`) are Molang queries. The documented execution contexts are entity/rendering systems (such as render controllers, animations, particles, and entity definitions), not JSON UI HUD layout properties. The Behavior Pack Script API can read Behavior Pack settings, but it does not provide a documented API for changing a Resource Pack's JSON UI controls at runtime.

Therefore this project does not add fake in-game sliders for HUD size, opacity, position, or direction. Instead, 0.1.16 uses the documented subpack mechanism — the gear slider selects between complete `hud_screen.json` variants — which is a real, saved, in-game customization path for the button. Continuous per-property sliders (e.g. size and opacity independently at any value) would need a supported client-side UI/runtime mechanism that can apply the values to the HUD.

## License
MIT
