from playwright.sync_api import sync_playwright
import os, sys
d=os.path.dirname(os.path.abspath(__file__))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1600,'height':800})
    for v in ['bn','bnN','color','colorN','tri','triN']:
        pg.goto(f'file://{d}/logo.html?v={v}'); pg.wait_for_timeout(300); pg.screenshot(path=f'{d}/{v}.png')
    for v in ['bn','color','colorN']:
        pg.set_viewport_size({'width':800,'height':800}); pg.goto(f'file://{d}/logo.html?v={v}&ico=1'); pg.wait_for_timeout(300); pg.screenshot(path=f'{d}/icono-{v}.png'); pg.set_viewport_size({'width':1600,'height':800})
    b.close()
