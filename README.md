# Layout.arc Combiner (web port)

A browser version of the **SSBU Layout.arc Combiner 1.7.1**. Pick a clean base `layout.arc` and any number of modded copies, combine them, resolve conflicts, and download the merged `layout.arc` plus its report. Everything runs locally in the tab; nothing is uploaded.

## How it works

The original merge engine (`layout_combiner/`, pure Python, **unmodified**) runs in the browser through [Pyodide](https://pyodide.org) inside a Web Worker. `web/web_api.py` is a thin adapter that exposes the engine to the page, and `web/template.html` is the new UI that replaces the Tk window. `build_web.py` embeds the Python sources into the HTML so the result is a single file.

## Build

    python build_web.py          # -> docs/index.html

Open `docs/index.html` in a modern browser. The first load needs internet to fetch Pyodide (~10 MB) from jsDelivr (set `PYODIDE_BASE` near the top of the script in `web/template.html` to self-host it).

To publish with GitHub Pages: Settings -> Pages -> deploy from branch, folder `/docs`.

## Differences from the desktop app

- Results are downloaded (`layout.arc` and `layout.arc.merge.json`) instead of written to a folder.
- The rendered pixel preview ("Visualize issue") is not included, because it needs `texture2ddecoder`, which has no Pyodide build. The "Review issue" value/binding inspector is included.
- Selected files are remembered in the browser (IndexedDB), not in a settings file.

## Tests

Engine tests (original suite, standard library only):

    python -m unittest discover -s tests -p "test_*.py"

`test_gui.py`, `test_hud_preview.py` and `test_macos_support.py` need Tk/Pillow and may skip or fail without them. `tools/e2e_playwright.py` is the headless-browser check used during development (needs Playwright and a local copy of Pyodide).

## Credits and license

The merge engine and original desktop app are Layout Arc Combiner 1.7.1 by its original author; third-party notices are in `THIRD_PARTY_NOTICES.md` and `licenses/`. The original source package does not state a license for the app itself, so no license file is included here. Get the original author's permission and choose a license before publishing publicly.
