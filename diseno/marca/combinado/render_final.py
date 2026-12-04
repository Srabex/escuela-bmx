from playwright.sync_api import sync_playwright
import os,glob
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(device_scale_factor=2)
    for d in ['svg','transp']:
        os.makedirs(f'final/png-{d}',exist_ok=True)
        for f in sorted(glob.glob(f'final/{d}/*.svg')):
            s=open(f).read(); w=int(float(s.split('width="')[1].split('"')[0])); h=int(float(s.split('height="')[1].split('"')[0]))
            pg.set_viewport_size({'width':w,'height':h}); pg.goto('file://'+os.path.abspath(f)); pg.wait_for_timeout(120)
            pg.screenshot(path=f'final/png-{d}/'+os.path.basename(f)[:-4]+'.png',omit_background=(d=='transp'))
    b.close()
