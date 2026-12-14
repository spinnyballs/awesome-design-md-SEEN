# DESIGN.md mixer

An interactive tool for drafting a `DESIGN.md` without getting lost in abstract thinking. Browse 124 reference design systems from [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md), mix parts from different brands, see the result live on a sample landing page, then copy or save the generated markdown.

## What you can do
- **Mix six style parts** from any reference: colors, type, buttons, cards & depth, corners, spacing.
- **Browse by category**: industry (AI, developer tools, fintech, …) or style trait (serif display, pill buttons, uses shadows, airy spacing, …). Hover a reference to preview it as-is.
- **Tweak**: reassign color roles (with contrast checks), swap fonts, scale type and weight, corners, pill buttons, card depth, density.
- **Pick Do's and Don'ts** from the references you're using.
- **Export** a draft in the same format as the collection: YAML token front matter, then Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Components, Do's and Don'ts.

Brand typefaces are mostly proprietary, so the preview uses the closest Google Font each reference names as a substitute.

## Layout
| Path | What it is |
|---|---|
| `app/index.html` | The whole app: HTML, CSS and JS in one file. Loads `data.json`. |
| `app/data.json` | 124 references parsed from awesome-design-md. |
| `scripts/extract.py` | Rebuilds `app/data.json` from a clone of awesome-design-md. |
| `scripts/build-standalone.mjs` | Inlines the data into one HTML file (`dist/standalone.html`). |
| `electron/` | Minimal Electron wrapper for the desktop app. |

## Run it
Needs Node 18+.

```sh
npm install
npm run serve        # http://localhost:8000 (the app fetches data.json, so it needs a server)
npm run standalone   # dist/standalone.html, opens on double-click, no server needed
npm run app:start    # run the desktop app
npm run app:win      # build dist/DESIGN-md-mixer-win32-x64/DESIGN-md-mixer.exe
```

The Windows build is unsigned, so SmartScreen may warn on first run ("More info" → "Run anyway"). Fonts load from Google Fonts; offline the preview falls back to system fonts.

## Refresh the reference data
```sh
git clone --depth 1 https://github.com/VoltAgent/awesome-design-md /tmp/awesome-design-md
pip install pyyaml
python scripts/extract.py /tmp/awesome-design-md/design-md app/data.json
```
The 10 references written only as prose (no token front matter) are skipped. Industry categories are assigned by hand in `CATS` inside `extract.py`; references not listed there show as "Other".

## License
The code in this repository is MIT licensed, see [LICENSE](LICENSE).

## Credits
Reference data is derived from [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md), MIT License, © VoltAgent.
