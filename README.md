# Rare Sprinters

A Project Zomboid mod that sets the sprinter rate as a decimal percentage, so rates below 1% work. A value of 0.2 means one zombie in 500.

## Usage

1. Enable Rare Sprinters in the mod list.
2. In the sandbox settings, set Zombie Lore > Speed to Random.
3. On the Rare Sprinters page, set Sprinter Percentage.

The default is 0, which leaves the mod off. Any value above 0 replaces the vanilla Random Sprinter Amount.

On a dedicated server, set the rate in the sandbox file.

```lua
RareSprinters = {
    Percentage = 0.2,
},
```

## How it works

The game only takes a whole-number sprinter percentage. Every in-game minute the mod sets it to one of the two whole numbers around the target, and it picks the higher one often enough that the average equals the target. A target of 0.2 gives 1% for a fifth of the minutes and 0% for the rest.

The rate holds on average. Zombies created in the same minute share one of the two whole-number rates.

## Development

`python3 tools/draw_preview.py` redraws the Workshop `preview.png` and the mod's `poster.png` and `icon.png`. It needs `rsvg-convert`.
