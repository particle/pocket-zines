# spirits of the hollow prints on both sides: page 1 is the story sheet, page 2 its map (flip on the short edge).
# usage: python3 hollow_pdfs.py   (run from the repo root)
# reads sources/<name>.dc.html and sources/hollow-map/map-N.html, writes pdfs/<name>.pdf (2 pages)
# and pdfs/spirits-of-the-hollow.pdf (all four, 8 pages).
import os, subprocess, tempfile
from playwright.sync_api import sync_playwright
from pypdf import PdfWriter

ZINES = ['the-twelfth-cronling', 'the-thing-in-the-millpond', 'the-lantern-road', 'old-uptime']
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '../../../..'))
OPTS = dict(width='11in', height='8.5in', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})

def main():
    tmp = tempfile.mkdtemp()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={'width': 1056, 'height': 816})
        for n, name in enumerate(ZINES, 1):
            front = os.path.join(tmp, f'{name}-front.pdf')
            subprocess.run(['python3', os.path.join(HERE, 'zine.py'), 'pdf', os.path.join(ROOT, 'sources', f'{name}.dc.html'), front], check=True, capture_output=True)
            back = os.path.join(tmp, f'map-{n}.pdf')
            page.goto('file://' + os.path.join(ROOT, 'sources', 'hollow-map', f'map-{n}.html'))
            page.wait_for_selector('body[data-ready="1"]')   # the crossed-out notes are drawn once the fonts load
            page.wait_for_timeout(200)
            page.pdf(path=back, **OPTS)
            w = PdfWriter(); w.append(front); w.append(back); w.write(os.path.join(ROOT, 'pdfs', f'{name}.pdf'))
            print('wrote', f'pdfs/{name}.pdf')
        browser.close()
    w = PdfWriter()
    for name in ZINES: w.append(os.path.join(ROOT, 'pdfs', f'{name}.pdf'))
    w.write(os.path.join(ROOT, 'pdfs', 'spirits-of-the-hollow.pdf'))
    print('wrote pdfs/spirits-of-the-hollow.pdf')

if __name__ == '__main__':
    main()
