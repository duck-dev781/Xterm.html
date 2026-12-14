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
fit_script = '<script src="https://cdn.jsdelivr.net/npm/@xterm/addon-fit@0.11.0/lib/addon-fit.js"></script>'

# The source may already contain application CSS without the xterm stylesheet link.
# Always inject the bundled xterm stylesheet exactly once.
if css_link in html:
    html = html.replace(css_link, "<style>" + css + "</style>", 1)
elif "</head>" in html:
    html = html.replace("</head>", "<style>" + css + "</style>\\n</head>", 1)
else:
    raise SystemExit("The HTML source has no closing </head> tag.")

if core_script not in html:
    raise SystemExit("The expected xterm.js 6.0.0 script tag was not found.")
html = html.replace(core_script, "<script>" + js + "</script>", 1)

# The FitAddon is bundled with the application entry point.
if fit_script in html:
    html = html.replace(fit_script, "", 1)

if "cdn.jsdelivr.net" in html:
    raise SystemExit("A CDN dependency remains; refusing to publish a non-standalone file.")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding="utf-8")
print(f"Created {OUT} ({OUT.stat().st_size:,} bytes)")
