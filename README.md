# League of Legends compact item-icon library

Version: Data Dragon 16.12.1 / League patch 26.12

## Contents
- `sprites/`: seven 480×480 Riot/Data Dragon item sprite sheets (`item0`–`item6`).
- `named_icons/`: item-ID-labelled icons currently seeded for the AP/Sona core items.
- `compact_icons/`: 700 locally cropped 24×24 PNG tiles, organized by sprite.
- `previews/`: compact atlases and one full contact sheet.
- `build_strips/`: cached finished build strips, including the current Sona examples.
- `tile_manifest.csv`: coordinates and local paths for every compact tile.
- `tools/build_icon_strip.py`: utility for assembling any selected tiles into one compact PNG strip.

## Naming
`item4_r02_c07.png` means sprite `item4.png`, row 2, column 7, zero-indexed.

## Important limitation
The sprite sheets contain the complete visual grid, but this package does not yet include Riot's item-name/item-ID JSON mapping because the runtime blocked direct JSON storage. The mapping can be expanded incrementally as builds are requested. The icons themselves are already local, so future build rendering does not require downloading the images again.

## Display method
To avoid the prior ChatGPT client problem, finished strips should be displayed as direct notebook image output, not embedded through HTML, external Markdown URLs, or sandbox links.
