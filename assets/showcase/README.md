# README showcase

This documentation demo uses the existing fictional [Markdown source](../example-input.md), [outline](../example-outline.md), and [JSON plan](../example-deck-plan.json). It does not generate a new plan or record outline approval.

Open [index.html](index.html) locally. Append `?view=before`, `?view=plan`, or `?view=after` to select the source, plan overview, or slide contact sheet. The default is the contact sheet. The page is self-contained apart from its local stylesheet and needs no network requests.

[general-template.css](general-template.css) supplies a neutral business template: Arial, navy headings, teal exhibits, white content slides, a text-only cover, and a 16:9 canvas. Its CSS variables can be changed to restyle the example. This is an illustrative HTML adapter for the bundled fixture, not a general presentation renderer or a PowerPoint export. The screenshots show browser-rendered documentation pages.

Regenerate from the repository root after editing the example:

```sh
python scripts/build_showcase.py
```

To refresh the PNG screenshots, use Node.js with the optional `playwright` development dependency and its Chromium browser available:

```sh
npm install --no-save --package-lock=false playwright
npx playwright install chromium
node scripts/capture_showcase.cjs
```

Screenshot capture checks browser errors and slide bounds. Visually inspect all three PNGs before committing. Python validation/review helpers still require only the standard library; Playwright is used only to maintain these documentation images.
