from playwright.sync_api import sync_playwright
import os,glob
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for f in sorted(glob.glob('svg/*.svg')):
        if 'prueba' in f: continue
        s=open(f).read(); w=int(s.split('width="')[1].split('"')[0]); h=int(s.split('height="')[1].split('"')[0])
        pg.set_viewport_size({'width':w,'height':h}); pg.goto('file://'+os.path.abspath(f)); pg.wait_for_timeout(120)
        os.makedirs('png',exist_ok=True); pg.screenshot(path='png/'+os.path.basename(f)[:-4]+'.png',omit_background=True)
    b.close()
