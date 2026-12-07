# Bedrock Hotbar Cycler

A Minecraft Bedrock resource-pack experiment for iPad/mobile touch controls.

## Goal

Add one on-screen button that advances the selected hotbar slot by one position per tap, cycling through all 9 slots.

Planned options:
- Enable/disable by activating or deactivating the resource pack
- Button size and opacity
- Right-only or left-only cycling
- Position customization

## Current status

**Prototype / unverified.** The first experiment tests whether a custom HUD button can invoke Bedrock's existing `button.inventory_right` action on touch devices.

This is not yet a confirmed working add-on. Minecraft Bedrock's JSON UI behavior varies by game version and platform, and newer Ore UI implementations may not support resource-pack UI overrides. No release is available until the button is tested in-game on iPad.

## Install

There is no installable release yet. A tested `.mcpack` will be published here after in-game validation.

## Development

- Target: Minecraft Bedrock on iPadOS
- Pack type: Resource Pack (JSON UI experiment)
- No Behavior Pack or Script API dependency in the initial prototype

## Compatibility

The pack only aims to add a HUD control. It does not modify worlds, player inventories, or server data. Disable or remove the resource pack from the world's Resource Packs settings to revert.

## License

MIT
