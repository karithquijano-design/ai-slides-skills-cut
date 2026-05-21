#!/usr/bin/env python3
"""
scripts/export-pptx-screenshot.py
Convert an HTML presentation to PPTX via screenshot (pixel-perfect).

Strategy:
    Each .slide is rendered headlessly via Playwright at 1280x720 and
    captured as a PNG screenshot. Each screenshot is then placed as a
    full-slide background image in a 16:9 PPTX deck.

Pros:
    ✓ Pixel-perfect — every CSS detail, font, animation matches exactly
    ✓ Zero layout risk — no DOM-to-PPTX mapping issues
    ✓ Works regardless of HTML complexity (SVG, gradients, shadows, etc.)

Cons:
    ✗ Text is NOT editable in PowerPoint (it's an image)
    ✗ File size is larger (~100-300 KB per slide as PNG)

Usage:
    python scripts/export-pptx-screenshot.py <html> [output.pptx] [--dpi 150]

Requires:
    pip install playwright pillow python-pptx
    playwright install chromium
"""

from __future__ import annotations

import argparse
import functools
import http.server
import os
import shutil
import socket
import socketserver
import sys
import threading
import urllib.parse
from io import BytesIO
from pathlib import Path

from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.util import Inches, Emu
from PIL import Image


SLIDE_H_IN = 7.5       # 16:9 height in inches
SLIDE_W_IN = SLIDE_H_IN * 16 / 9  # 13.3333... width in inches


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("", 0))
        return s.getsockname()[1]


def start_server(serve_dir: Path):
    port = _free_port()
    handler = functools.partial(
        http.server.SimpleHTTPRequestHandler, directory=str(serve_dir)
    )
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", port), handler)
    httpd.daemon_threads = True
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return port, lambda: (httpd.shutdown(), httpd.server_close())


def export_pptx_screenshot(html_path: Path, output: Path,
                           viewport_w: int, viewport_h: int, dpi: int):
    serve_dir = html_path.parent
    port, shutdown = start_server(serve_dir)
    url = (f"http://127.0.0.1:{port}/"
           f"{urllib.parse.quote(html_path.name)}")
    print(f"  Local server on port {port}")

    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W_IN)
    prs.slide_height = Inches(SLIDE_H_IN)
    blank_layout = prs.slide_layouts[6]  # Blank

    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context(
                viewport={"width": viewport_w, "height": viewport_h},
                device_scale_factor=1,
            )
            page = ctx.new_page()
            page.goto(url, wait_until="networkidle")
            page.evaluate("() => document.fonts.ready")
            page.wait_for_timeout(1500)

            # Font diagnostics
            try:
                font_info = page.evaluate("""() => {
                    const checks = {};
                    const families = ['Noto Sans SC', 'Manrope'];
                    for (const f of families) {
                        checks[f] = document.fonts.check('1em "' + f + '"');
                    }
                    return checks;
                }""")
                loaded = [k for k, v in font_info.items() if v]
                failed = [k for k, v in font_info.items() if not v]
                print(f"  Fonts loaded: {loaded or 'none'}" +
                      (f" | FAILED: {failed}" if failed else ""))
                if failed:
                    print(f"  Re-trying font load...")
                    for f in failed:
                        page.evaluate('(f) => document.fonts.load("1em \\\\"" + f + "\\\\"")', f)
                    page.wait_for_timeout(3000)
            except Exception as e:
                print(f"  Font check skipped ({e})")

            # Count slides
            slide_count = page.evaluate(
                "() => document.querySelectorAll('.slide').length"
            )
            if slide_count == 0:
                raise RuntimeError("No .slide elements found.")
            print(f"  Found {slide_count} slide(s)")

            for i in range(slide_count):
                # Isolate current slide, hide others
                page.evaluate("""(idx) => {
                    const slides = document.querySelectorAll('.slide');
                    slides.forEach((s, k) => {
                        s.style.display = (k === idx) ? '' : 'none';
                        if (k === idx) {
                            s.style.opacity = '1';
                            s.style.visibility = 'visible';
                            s.style.position = 'relative';
                            s.style.transform = 'none';
                        }
                    });
                    slides[idx]?.querySelectorAll('[class*="reveal"]').forEach(el => {
                        el.style.opacity = '1';
                        el.style.transform = 'none';
                        el.style.visibility = 'visible';
                    });
                    slides[idx]?.scrollIntoView({ behavior: 'instant' });
                }""", i)
                page.wait_for_timeout(300)

                # Element-level screenshot
                slide_locator = page.locator('.slide').nth(i)
                screenshot_bytes = slide_locator.screenshot()

                # Scale to PPTX dimensions
                img = Image.open(BytesIO(screenshot_bytes))
                target_w_px = int(SLIDE_W_IN * dpi)
                target_h_px = int(SLIDE_H_IN * dpi)
                if target_w_px != img.width or target_h_px != img.height:
                    img = img.resize((target_w_px, target_h_px), Image.LANCZOS)
                png_buf = BytesIO()
                img.save(png_buf, format="PNG")
                png_buf.seek(0)

                # Add slide with screenshot as background
                slide = prs.slides.add_slide(blank_layout)
                # Set slide background to the screenshot
                bg = slide.background
                fill = bg.fill
                fill.solid()
                # Use add_picture at full slide size as background cover
                pic = slide.shapes.add_picture(
                    png_buf,
                    Emu(0), Emu(0),
                    width=prs.slide_width,
                    height=prs.slide_height,
                )
                # Send to back (lowest z-order)
                sp = pic._element
                sp.getparent().remove(sp)
                slide.shapes._spTree.insert(2, sp)

                print(f"  Slide {i + 1}/{slide_count} — screenshot captured")

            browser.close()

        prs.save(str(output))
        size_kb = output.stat().st_size / 1024
        print()
        print(f"  PPTX saved: {output}")
        print(f"  Size: {size_kb:.1f} KB")
        print(f"  {slide_count} slide(s) as images (non-editable text)")

    finally:
        shutdown()


def main():
    ap = argparse.ArgumentParser(
        description="Convert HTML presentation to PPTX via screenshot"
    )
    ap.add_argument("html", help="Path to the HTML file")
    ap.add_argument("output", nargs="?",
                    help="Output .pptx path (default: alongside input)")
    ap.add_argument("--dpi", type=int, default=150,
                    help="Output DPI (default: 150, higher = sharper but larger)")
    args = ap.parse_args()

    html_path = Path(args.html).expanduser().resolve()
    if not html_path.is_file():
        print(f"Error: File not found: {html_path}", file=sys.stderr)
        sys.exit(1)

    output = (Path(args.output).expanduser().resolve()
              if args.output else html_path.with_suffix(".screenshot.pptx"))
    output.parent.mkdir(parents=True, exist_ok=True)

    print("=" * 46)
    print("  HTML -> PPTX (Screenshot Mode)")
    print("=" * 46)
    print(f"  Input   : {html_path}")
    print(f"  Output  : {output}")
    print(f"  DPI     : {args.dpi}")
    print()

    export_pptx_screenshot(html_path, output, 1280, 720, args.dpi)


if __name__ == "__main__":
    main()
