# Laminate: notes for AI agents

Wipe-clean laminate tops for Blender and Cycles, in wood prints and plain colours, with matching plastic edging. There are no models here. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Laminate.blend", link=True, relative=False) as (src, dst):
    dst.materials = ['Light oak laminate', 'Brown oak laminate', 'Maple laminate', 'White laminate', 'Grey laminate', 'Black laminate', 'Light oak edging', 'Brown edging', 'Black edging']
material = dst.materials[0]
```

## What to rely on

- **Materials:** **Light oak laminate**, **Brown oak laminate**, **Maple laminate**, **White laminate**, **Grey laminate**, **Black laminate**, **Light oak edging**, **Brown edging**, **Black edging**.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **The wood print runs along U.**
- **Optional point attributes, 0 to 1:** `wear`, `cavity`, `grime`, `damp`.
- **Each object gets its own grain and marks,** from Object Info's Random value. Two objects never match, even with the same UVs.
- **Edging is a separate material,** for a separate strip or its own faces.

## Change it

The script is `laminate/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Look at it close up and from a few metres away.
