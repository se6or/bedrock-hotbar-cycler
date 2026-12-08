# Hotbar Cycler

Minecraft Bedrock resource pack that adds two HUD buttons so you can cycle the hotbar with one finger on touch controls. Verified on iPad. Current version: **0.1.20** (Minecraft Bedrock 1.21.0 or newer).

![Pack icon](pack_icon.png)

## Download

The installable pack is in this repository. The [v0.1.20 release](https://github.com/se6or/bedrock-hotbar-cycler/releases/tag/v0.1.20) page has the notes; the `.mcpack` itself is the file below (it is not attached to the release).

- [Hotbar-Cycler-0.1.20.mcpack](https://github.com/se6or/bedrock-hotbar-cycler/raw/main/Hotbar-Cycler-0.1.20.mcpack)

## التثبيت

1. نزّل `Hotbar-Cycler-0.1.20.mcpack` وافتحه. ماينكرافت يقول Import Started.
2. من القائمة الرئيسية: **Settings → Global Resources** وفعّل الحزمة **قبل** ما تضيفها للعالم. إذا انضافت للعالم والـ Global مطفي، تطلع رسالة حمراء إن الحزم ما تحملت والزر ما يبين.
3. ادخل العالم وتأكد الحزمة مفعّلة بقائمة Resource Packs.
4. طفّي أي نسخة أقدم من Hotbar Cycler. لازم نسخة واحدة بس تكون مفعّلة.
5. اطلع من العالم وادخله مرة ثانية بعد أي تغيير.

- الزر `<` يبدّل خانة الهوتبار لليسار.
- الزر `>` يبدّل خانة الهوتبار لليمين.
- يشتغل بضغطة إصبع واحد، وبدون صوت نقرة.
- ما بي إعدادات داخل اللعبة. تغيير المكان أو الحجم يصير بتعديل الحزمة نفسها.

## Install

1. Import `Hotbar-Cycler-0.1.20.mcpack`.
2. On the main menu, open **Settings → Global Resources** and activate the pack **before** adding it to a world. If Global Resources is off, the world shows a red “packs failed to load” message and the buttons do not appear.
3. Enter the world and confirm the pack is active under Resource Packs.
4. Disable any older Hotbar Cycler pack. Only one should be active.
5. Leave the world and re-enter after changing packs.

## Buttons (0.1.20)

Both buttons are 40×40, alpha `0.8`, anchored to `bottom_right`, on layer `90`.

| | Left | Right |
| --- | --- | --- |
| Label | `<` | `>` |
| Action | `button.hotbar_inventory_left` | `button.hotbar_inventory_right` |
| Offset | `[-48, -145]` | `[-18, -145]` |

The right button stays fixed. The left button overlaps it by 10px so the two sit very close together.

Shared behavior:

- Inherit `@common.button`, with `default`, `hover`, and `pressed` label states.
- `prevent_touch_input: true` so a single-finger tap is not also treated as a camera-look / attack touch.
- No click sound: `sound_name: ""` and `sound_volume: 0.0` override the `@common.button` default `random.click`.
- `always_handle_pointer: true`, `consume_event: true`, `focus_enabled: false`, `default_focus_precedence: 10`.
- `button.menu_select` maps to the hotbar action (`mapping_type: "pressed"`, `consume_event: true`).
- Label color is `[1.0, 1.0, 1.0]`, not the undefined `$white` variable, so the Content Log does not warn `Expected variable not found in ancestor tree: '$white'`.

## Pack contents

```
manifest.json          format 2, version [0, 1, 20], no subpacks
ui/hud_screen.json     the two HUD buttons
pack_icon.png          256×256 icon shown in the Resource Packs list
```

There is no gear / settings dialog. Subpack presets (0.1.11–0.1.16) did not reliably change the button on iPad, so they were removed in 0.1.17.

## Why single-finger taps work

On 0.1.9 the button rendered, played a click, and cycled the hotbar when another finger was already touching the camera. A single-finger tap on the right side of the screen did nothing: the native camera-look handler took the touch before the JSON UI button.

`prevent_touch_input: true` is the documented Input property that marks the element as blocking touch. It is the property that was not tried in 0.1.9 (raw `button`, `@common.button`, `always_handle_pointer`, `consume_event`, and `inline_modal` were). The same pattern is used by working HUD packs for `button.hotbar_inventory_right` / `left`, including at `bottom_right`. Confirmed on iPad in 0.1.10 (one button) and 0.1.15 (both `<` and `>`).

## Customization

This pack does not include in-game sliders for size, position, opacity, or direction.

Bedrock manifest V3 pack settings can show toggles and sliders, but the resource-pack queries (`query.get_pack_setting`, `query.is_pack_setting_enabled`, `query.is_pack_setting_selected`) are Molang queries. Their documented contexts are entity and rendering systems (render controllers, animations, particles, entity definitions), not JSON UI HUD layout. The behavior-pack Script API can read behavior-pack settings; it has no documented API for changing a resource pack’s JSON UI at runtime.

Position and size are therefore edited in `ui/hud_screen.json` (`offset` and `size` on each button), then the pack is rebuilt. Saved subpack presets were tried and removed because they did not reliably apply on iPad.

## Build

Zip the pack files themselves, not a parent folder:

```bash
zip -r Hotbar-Cycler-0.1.20.mcpack manifest.json ui pack_icon.png
```

`manifest.json` must sit at the root of the archive, next to `ui/` and `pack_icon.png`.

## License

MIT
