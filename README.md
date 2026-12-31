# Suede

Soft, brushed leather for Blender and Cycles, in two colours, made with no image textures. Use it for saddle seats, jackets, gloves, shoes and linings.

This repository has materials only, with no models.

![A suede saddle seat with embroidery](images/preview.jpg)

## Files

| File | Textures |
|---|---|
| `Suede.blend` | None. It's all made in the material, so it stays sharp at any distance |

## How to use it

1. Link or append **Suede**, which is tan, or **Dark suede**.
2. Give your model a UV map called `UVMap`, scaled so that 1 UV unit is 1 metre.

**To dye it,** append it instead of linking it. Then change the node labelled **Suede colour**.

### Optional: wear and dirt

If your model has these point attributes, from 0 to 1, the material responds to them. Without them, it looks clean.

| Attribute | Shows |
|---|---|
| `wear` | Smooth, shiny places where the nap has rubbed flat |
| `edge` | Darker cut edges |
| `cavity` | Dark creases and pressed lines |
| `grime` | Dirt |
| `tone` | Slightly different shades |

It has no real fibres, so at extreme close-ups the edge of a model looks clean, not furry.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None. No images or other people's work were used.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** the script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The materials are the same
- **1.0.0:** first version
