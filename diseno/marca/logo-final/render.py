from playwright.sync_api import sync_playwright
import os, glob
d = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{d}/png', exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for f in sorted(glob.glob(f'{d}/svg/*.svg')):
        n = os.path.basename(f)[:-4]
        s = open(f).read()
        w = int(s.split('width="')[1].split('"')[0]); h = int(s.split('height="')[1].split('"')[0])
        pg.set_viewport_size({'width': w, 'height': h})
        pg.set_content(f'<html><body style="margin:0;background:transparent">{s}</body></html>')
        pg.screenshot(path=f'{d}/png/{n}.png', omit_background=True, scale='device')
    b.close()
