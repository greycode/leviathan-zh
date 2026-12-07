"""Screenshot one XHTML page of the built book in headless Chrome.

Usage: python3 render_page.py <page.xhtml> <out.png> [width=400] [height=820] [scrollY=0]
Needs: pip install playwright && a Chrome/Chromium binary (set CHROME=/path if not
/usr/bin/google-chrome). Chrome has no Songti/Kaiti, so fonts fall back to
Noto Serif CJK; use it to check layout, spacing and note markers, not typefaces.
"""
import asyncio
import os
import sys

from playwright.async_api import async_playwright


async def main(path, out, w=400, h=820, scroll=0):
    async with async_playwright() as p:
        exe = os.environ.get('CHROME', '/usr/bin/google-chrome')
        b = await p.chromium.launch(executable_path=exe if os.path.exists(exe) else None)
        pg = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2)
        await pg.goto('file://' + os.path.abspath(path))
        await pg.add_style_tag(content='body{margin:24px 22px !important;background:#fbf8f1}')
        await pg.evaluate(f'window.scrollTo(0,{scroll})')
        await pg.screenshot(path=out)
        await b.close()

a = sys.argv[1:]
asyncio.run(main(a[0], a[1], *(int(x) for x in a[2:5])))
