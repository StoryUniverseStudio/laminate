# Laminate

Wipe-clean laminate tops for Blender and Cycles, in wood prints and plain colours, with matching plastic edging.

This repository has materials only, with no models.

![Six small tops in light oak, brown oak, maple, white, grey and black laminate](images/preview.jpg)

## Files

| File | Textures |
|---|---|
| `Laminate.blend` | None. It works at any distance |

## How to use it

1. Link or append the material you want:

| Material | For |
|---|---|
| **Light oak**, **Brown oak** and **Maple laminate** | Printed wood tops for desks, shelves and cupboards |
| **White**, **Grey** and **Black laminate** | Plain tops. Grey has fine speckles |
| **Light oak edging**, **Brown edging**, **Black edging** | The plastic strip round the sides |

2. Your model needs a UV map called `UVMap`, where 1 unit is 1 metre. The wood print runs along U.

The wood print is flat, like real laminate. For real wood, use [Varnished oak](https://github.com/StoryUniverseStudio/wood-oak-varnished). Each object gets different marks.

![Close-up of brown oak and speckled grey laminate](images/close-up.jpg)

### Optional: wear and dirt

If your model has these point attributes, from 0 to 1, the material responds to them.

| Attribute | Shows |
|---|---|
| `wear` | Duller, scuffed places |
| `cavity`, `grime` | Dirt in hollows, or spread out |
| `damp` | Wet surfaces |

**To change it,** append the material and change the settings on its **Laminate** node: colours, wood print, speckle, shine, scuffs, cup stains and ink marks.

Made and tested in Blender 5.3 with Cycles. Older versions haven't been tested.

## Where the look comes from

It was made by eye, from general knowledge of school and office furniture. It isn't matched to any maker's colours.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. Nothing here uses any image files.

The tops in the pictures are built from [Sawn board](https://github.com/StoryUniverseStudio/sawn-board).

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** the script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The materials are the same
- **1.0.0:** first version
