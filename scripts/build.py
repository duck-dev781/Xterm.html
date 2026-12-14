from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "terminal-full-ansi.html"
OUT = ROOT / "dist" / "terminal-full-ansi.html"
CSS = ROOT / "node_modules" / "@xterm" / "xterm" / "css" / "xterm.css"
BUNDLE = ROOT / "build" / "xterm.bundle.js"

html = SOURCE.read_text(encoding="utf-8")
css = CSS.read_text(encoding="utf-8")
js = BUNDLE.read_text(encoding="utf-8")

css_link = '<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@xterm/xterm@6.0.0/css/xterm.css">'
core_script = '<script src="https://cdn.jsdelivr.net/npm/@xterm/xterm@6.0.0/lib/xterm.js"></script>'
fit_script = '<script src="https://cdn.jsdelivr.net/npm/@xterm/addon-fit@0.10.0/lib/addon-fit.js"></script>'

if css_link not in html or core_script not in html or fit_script not in html:
    raise SystemExit("The expected xterm.js CDN tags were not found in the source HTML.")

html = html.replace(css_link, "<style>" + css + "</style>", 1)
html = html.replace(core_script, "<script>" + js + "</script>", 1)
html = html.replace(fit_script, "", 1)

if "cdn.jsdelivr.net" in html:
    raise SystemExit("A CDN dependency remains; refusing to publish a non-standalone file.")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(f"Created {OUT} ({OUT.stat().st_size:,} bytes)")
