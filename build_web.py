"""Build the single-file web port.

    python build_web.py            # writes docs/index.html

Zips the pure-Python merge core (layout_combiner/, minus the Tk GUI) plus
web/web_api.py, base64-embeds it into web/template.html, and writes one
self-contained HTML file. No third-party Python packages are needed.
"""
import base64, io, sys, zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
out = Path(sys.argv[1]) if len(sys.argv) > 1 else root / "docs" / "index.html"
EXCLUDE = {"gui.py", "review_view.py", "hud_preview_view.py", "__main__.py", "platform_support.py"}
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for p in sorted((root / "layout_combiner").glob("*.py")):
        if p.name not in EXCLUDE:
            z.write(p, "layout_combiner/" + p.name)
    z.write(root / "web" / "web_api.py", "web_api.py")
html = (root / "web" / "template.html").read_text(encoding="utf-8").replace("/*@@PYZIP@@*/", base64.b64encode(buf.getvalue()).decode())
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding="utf-8")
print("wrote", out, len(html), "bytes")
