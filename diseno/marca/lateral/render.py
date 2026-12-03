from playwright.sync_api import sync_playwright
from PIL import Image
import os,glob,sys
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for f in sorted(glob.glob('svg/*.svg')):
        s=open(f).read(); w=int(s.split('width="')[1].split('"')[0]); h=int(s.split('height="')[1].split('"')[0])
        pg.set_viewport_size({'width':w,'height':h}); pg.goto('file://'+os.path.abspath(f)); pg.wait_for_timeout(100); pg.screenshot(path=f[4:-4]+'.png')
    b.close()
c=Image.new('RGB',(920,410),(128,128,128)); c.paste(Image.open('icono-color.png'),(0,0)); c.paste(Image.open('icono-color-claro.png'),(410,0))
c.paste(Image.open('icono-color.png').resize((48,48),Image.LANCZOS),(840,20)); c.paste(Image.open('icono-color.png').resize((32,32),Image.LANCZOS),(840,90)); c.save('/tmp/l.png')
