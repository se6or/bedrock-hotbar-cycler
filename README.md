# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Goal
Add one on-screen button that advances the selected hotbar slot by one position per tap.

## Prototype 0.1.2
- Updated the compatibility test target to Minecraft Bedrock 1.26.62.
- Injects the custom button into the existing `root_panel.controls` array.
- Maps a tap directly to Bedrock's `button.hotbar_inventory_right` action.
- Places a 40x40 button near the lower-right HUD area.

## Important limitations
This is still an unverified JSON UI experiment. The button may not render or the input mapping may not be accepted on the target client. It does not yet include an in-game settings screen, adjustable size/opacity, or a left/right toggle. Those will only be added after the basic button is confirmed working.

JSON UI compatibility can change between Bedrock releases, and some newer interface screens are not editable through resource packs.

## Install and test
Import the updated `.mcpack`, activate it in a test world's Resource Packs, then enter the world. Do not keep the previous prototype active alongside this version. If it fails, disable the pack and share the Content Log.

## License
MIT
