# Bedrock Hotbar Cycler

Experimental Minecraft Bedrock resource-pack prototype for mobile touch controls.

## Goal
Add one on-screen button that advances the selected hotbar slot by one position per tap.

## Prototype 0.1.1
- Corrected the HUD injection to modify the existing `hud_content.controls` array rather than redefining `hud_screen`.
- Adds a 40x40 touch button near the lower-right HUD area.
- Maps a press to Bedrock's existing `button.inventory_right` action.
- Intended first compatibility test: Minecraft Bedrock 1.26.60.4 on Android.

## Important limitations
This is still an unverified JSON UI experiment. The button may not render or the input mapping may not be accepted on the target client. It does not yet include an in-game settings screen, adjustable size/opacity, or a left/right toggle. Those will only be added after the basic button is confirmed working.

## Install
Import the `.mcpack`, activate it in a test world's Resource Packs, then enter the world. If it fails, disable the pack and share the Content Log errors.

## License
MIT
