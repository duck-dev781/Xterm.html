# ESP32 Serial Terminal (xterm.js 6.0.0)

This repository builds a **single standalone HTML file** for the ESP32 Web Serial terminal.

## Build

GitHub Actions builds it automatically on every push. You can also run it manually from **Actions → Build standalone ESP32 terminal → Run workflow**.

The workflow:
1. Installs the pinned xterm.js 6.0.0 package and its compatible Fit addon 0.11.0.
2. Bundles both into one browser script.
3. embeds the xterm stylesheet and JavaScript directly into the HTML.
4. uploads `dist/terminal-full-ansi.html` as the workflow artifact.

The resulting HTML has no CDN or runtime network dependency.

## Use

Download the artifact named **ESP32-Serial-Terminal-xterm-6.0.0**, extract the HTML, then open it in Chrome or Edge from HTTPS or localhost and connect the ESP32 using Web Serial at 115200 baud.

Web Serial is a browser API; the page does not provide a shell or a pseudo-terminal on the ESP32. The ESP32 firmware must provide the serial console.

## Source

- xterm.js 6.0.0: https://www.npmjs.com/package/@xterm/xterm
- compatible Fit addon 0.11.0: https://github.com/xtermjs/xterm.js/releases/tag/6.0.0
