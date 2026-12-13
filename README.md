# UnlimitedBD Fusion Engine

Created and owned by Shoukhin.

Generate a bounded original Fusion title composition from text, color and normalized opacity, with a callable adapter for a dedicated empty Fusion composition.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use the CLI to generate a title and fade envelope. For static title creation, call core.create_title from a trusted local Fusion Python context with a new MediaOut-only composition. The function refuses nonempty graphs. Review the created composition; this edition does not apply animated opacity keys or render a Fusion composition.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Title text, normalized RGB and size, bounded frame count and fade length.

Output: Keyframe envelope and Fusion node adapter creating a TextPlus connected to an existing MediaOut in an otherwise empty composition.

Limitations: No arbitrary node/script injection, third-party effects or edit of an existing graph. Only use a newly created isolated composition supplied by the operator. Static title node creation and opacity envelope calculation are separate: no claim the envelope is applied to live Fusion. Node names and parameters require installed-version verification.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Fusion #DavinciResolve #MotionGraphics #Titles #Compositing #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
