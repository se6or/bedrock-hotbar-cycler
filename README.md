# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Goal
Add one on-screen button that advances the selected hotbar slot by one position per tap.

## Prototype 0.1.4
- Targets Minecraft Bedrock 1.26.62.
- Adds pointer/input listening flags to the HUD button to test touch handling alongside the camera/look control.
- Sets event consumption off on the button and its mapping to reduce interference with other touch controls.
- Keeps the mapping to `button.hotbar_inventory_right`.

## Important limitations
This is an experimental JSON UI test, not a confirmed fix. The new input flags are documented JSON UI properties, but their behavior with simultaneous touches must be tested on the iPad. It does not yet include an in-game settings screen or adjustable size/opacity/direction.

JSON UI compatibility can change between Bedrock releases, and some newer interface screens are not editable through resource packs.

## Install and test
Import the updated `.mcpack`, activate it in a test world's Resource Packs, and make sure only one Hotbar Cycler version is active. Test tapping the button with one finger while not touching the camera area. If the issue remains, report exactly what happens.

## License
MIT
