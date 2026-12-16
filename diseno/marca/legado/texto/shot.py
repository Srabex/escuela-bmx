from playwright.sync_api import sync_playwright
import os,sys
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1500,'height':900})
    pg.goto('file://'+os.path.abspath('lamina.html')); pg.wait_for_timeout(700)
    pg.screenshot(path='Legado-solo-texto.png',full_page=True); b.close()
