# Rare Sprinters

A Project Zomboid Build 42 mod that sets the share of sprinters as a decimal percentage. The vanilla Random Sprinter Amount only takes whole numbers, so its smallest nonzero rate is 1%. With this mod a rate such as 0.2% (one zombie in 500) works.

It runs in single player and on multiplayer servers.

## Use it

1. Enable Rare Sprinters in the mod list.
2. In the sandbox settings, set Zombie Lore > Speed to Random.
3. Open the Rare Sprinters page and set Sprinter Percentage.

The default is 0, which turns the mod off and leaves the vanilla Random Sprinter Amount in charge. Any value above 0 replaces the vanilla amount, so the two do not add up. For 5.2% enter 5.2 here.

On a dedicated server, add the Workshop item ID to `WorkshopItems`, add `\RareSprinters` to `Mods`, and set the rate in the server's sandbox file.

```lua
RareSprinters = {
    Percentage = 0.2,
},
```

## How it works

The game rolls each zombie's speed against a whole-number percentage. Every in-game minute the mod sets that percentage to one of the two whole numbers around the target, and it picks the higher one for a share of minutes equal to the target's decimal part. A target of 0.2 gives 1% for a fifth of the minutes and 0% for the rest, which averages 0.2%. A target of 2.5 alternates between 2% and 3%.

The choice for each minute comes from the world's age, so the server and every client reach the same value without syncing anything.

Because the rate holds only on average, a group of zombies created in the same minute shares one of the two whole-number rates.

## Layout

`Contents/mods/RareSprinters` is the mod. The repository root is the Workshop item folder, so the game's Workshop uploader can publish it once the folder is placed in `Zomboid/Workshop/`.

`preview.png` is the Workshop thumbnail, a grid of 500 dots with one in red. `python3 tools/draw_preview.py` redraws it and needs `rsvg-convert` from librsvg.
