"""Invitación clase muestra (martes 22 dic 2026, 6:30 pm, La Cantera) para lista de espera. 1080x1350."""
from playwright.sync_api import sync_playwright
import os, sys
sys.path.insert(0, '/home/claude/escuela-bmx/diseno/redes/legado/posts')
R = '/home/claude/escuela-bmx/'
CSS = open(R+'diseno/redes/legado/posts/3-aparta-su-lugar.html').read().split('<style>')[1].split('</style>')[0]
CSS = CSS.replace('salto.webp) center 45%', 'grupo.webp) center 35%').replace('font-size:150px', 'font-size:132px')
CSS += '''.bot{height:900px;background:linear-gradient(#15161800,#151618ee 35%,#151618 65%)}
.info{display:grid;grid-template-columns:auto 1fr;gap:10px 22px;margin-top:30px;font-family:Barlow;font-size:36px;color:#fff;align-items:baseline}
.info i{font:900 italic 30px 'Barlow Condensed';color:#C9A35B;letter-spacing:.08em;text-transform:uppercase}
.bring{margin-top:26px;font-family:Barlow;font-size:29px;color:#e8e3d8;border-left:6px solid #C9A35B;padding-left:18px;line-height:1.35}
.cta{font-size:40px;margin-top:30px}'''
body = ('<div class="k">Invitación especial · Lista de espera</div><h1>Clase <em>muestra</em></h1>'
 '<div class="s">Ven a rodar antes de arrancar en enero · <b style="color:#C9A35B">Sin costo</b></div>'
 '<div class="info"><i>Cuándo</i><b>Martes 22 de diciembre · 6:30 pm</b><i>Dónde</i><b>Pista La Cantera (Parque Extremo)</b><i>Quiénes</i><b>Semillero y Niveles 1 y 2</b></div>'
 '<div class="bring"><b style="color:#fff">Trae:</b> bici, casco (obligatorio), guantes, pantalón, manga larga y agua.</div>'
 '<div class="cta">Confirma por WhatsApp 👍</div>')
h = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="ph"></div><div class="top"></div><div class="bot"></div><img class="logo" src="file://{R}public/img/logo.svg"><div class="txt">{body}</div></body></html>'
os.chdir(os.path.dirname(os.path.abspath(__file__)))
open('clase-muestra.html','w').write(h)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1350})
    pg.goto('file://'+os.path.abspath('clase-muestra.html')); pg.wait_for_timeout(600)
    pg.screenshot(path='Legado-clase-muestra-22dic.jpg', type='jpeg', quality=90); b.close()
