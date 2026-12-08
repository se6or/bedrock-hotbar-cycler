# Configuration feasibility notes

## What the current pack can do

The resource pack can define a fixed HUD button in `ui/hud_screen.json`. Its dimensions, anchor, offset, alpha, and button mapping are authored as JSON values. A maintainer can change those values and publish separate builds or presets.

## What is not established

Bedrock Pack Settings support labels, toggles, sliders, and dropdowns. Resource-pack values can be read with Molang queries such as `query.get_pack_setting()` and `query.is_pack_setting_enabled()`. However, the documented resource-pack use cases are render controllers, animations, animation controllers, particles, and entity definitions. The documentation does not establish that those queries can drive JSON UI HUD properties.

Consequently, this project must not advertise in-game HUD customization until a supported runtime bridge is demonstrated on the target Bedrock version.

## Script API is not a proven workaround

Behavior-pack settings can be read through Script API in supported versions, but the available documentation does not provide a supported API for changing the client's JSON UI tree or live HUD button geometry. A behavior pack or script alone is therefore not a verified solution for movable/resizable HUD controls on iPad.

## Next engineering gate

Before adding customization controls, prove the core input path on the target iPad:

1. A single tap on the custom button advances exactly one hotbar slot.
2. It works without a second finger touching the camera.
3. Repeated taps do not steal camera input or leave the button stuck.

If that cannot be achieved with supported JSON UI mappings, the project needs a different client-side mechanism; adding cosmetic settings to the manifest will not fix it.

## References

- [Bedrock Wiki: Manifest and Pack Settings](https://wiki.bedrock.dev/concepts/manifest.html)
- [Microsoft Learn: Creating a Pack with Custom Settings](https://learn.microsoft.com/en-us/minecraft/creator/documents/addons/custompacksettings?view=minecraft-bedrock-stable)
- [Microsoft Learn: JSON UI element reference](https://learn.microsoft.com/en-us/minecraft/creator/reference/content/jsonuireference/examples/jsonuicomponents/ui_element?view=minecraft-bedrock-stable)
- [Mojang Bedrock Samples: hud_screen.json](https://github.com/Mojang/bedrock-samples/blob/main/resource_pack/ui/hud_screen.json)
