# Suede: notes for AI agents

Soft, brushed leather for Blender and Cycles, in two colours, made with no image textures. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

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

The script is `suede/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Test on the seat of [Western saddle](https://github.com/StoryUniverseStudio/western-saddle), close up and from a few metres away.
