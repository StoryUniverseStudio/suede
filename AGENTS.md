# Suede: notes for AI agents

Soft, brushed leather for Blender and Cycles, in two colours, made with no image textures. There are no models here. `README.md` explains it to people. This file covers what you need to use or change it.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Suede.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['Suede', 'Dark suede']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **Suede**, **Dark suede**. 
- **UVs:** it reads a UV map called `UVMap`, where 1 unit is 1 metre. Nothing repeats.
- **Colour:** an RGB node named `Suede colour`. A linked material can't be changed, so append it to dye it.
- **Optional point attributes, 0 to 1:** `wear`, `edge`, `cavity`, `grime` and `tone`.

## Change it

1. Edit `source/build.py`. Colours are at the top.
2. Rebuild the file:
   ```
   blender -b --factory-startup --python-exit-code 1 -P source/build.py
   ```
3. Test on the seat of [Western saddle](https://github.com/StoryUniverseStudio/western-saddle), close up and from a few metres away.

- Keep the material names the same, because other scenes link to them by name.

## Rules for changes

- Keep everything CC0. Only add textures or models that are CC0 themselves, and link each one in the readme.
- Say in the readme that AI was used, and name the model.
- Don't put personal details, private project names or folder paths in any file. Blender writes your folder path into every `.blend` it saves, so search the uncompressed file for it before committing.
- Keep each file under 100 MB, which is GitHub's limit.
- Add a line to **Versions** in the readme, change `version` in `asset.json`, and tag the release to match.
- Keep the rest of `asset.json` true. After a rebuild, set each dependency to the version you built with. If you add or remove a texture, change `sources`.
