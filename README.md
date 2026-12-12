# UnlimitedBD Remotion Studio

Created and owned by Shoukhin.

Generate a validated title-card animation composition with scene timing and deterministic JSON props for a separately installed Remotion React runtime.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Generate props: python tool.py example.json > props.json. In a compatible Remotion project with React and Remotion installed, copy src/index.js and use the generated props with the CLI: npx remotion render src/index.js UBDCards output.mp4 --props=props.json. Review Remotion's separate licensing terms before use. This package provides original composition source, not the runtime.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Frame rate, dimensions and ordered title-card duration, text and colors.

Output: Timeline props and a generated composition using an included React/Remotion source template.

Limitations: Remotion runtime and licensing are separate. No claim of successful render without installing compatible Remotion packages. No remote assets or arbitrary code from inputs.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Remotion #React #MotionGraphics #Video #Animation #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
