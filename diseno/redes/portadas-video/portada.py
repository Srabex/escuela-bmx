import sys
from playwright.sync_api import sync_playwright
LOGO="/home/claude/escuela-bmx/diseno/marca/combinado/final/transp/logo-principal.svg"
T='''<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#151618;font-family:'Barlow Condensed',sans-serif}
.ph{position:absolute;inset:0;background:url(file://{img}) center {pos}/cover}
.top{position:absolute;left:0;right:0;top:0;height:380px;background:linear-gradient(#151618cc,#15161800)}
.bot{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(#15161800,#151618e6 45%,#151618 80%)}
.logo{position:absolute;top:64px;right:64px;width:330px}
.txt{position:absolute;left:80px;right:80px;bottom:150px;color:#fff}
.k{color:#C9A35B;font-weight:700;letter-spacing:.14em;font-size:40px;text-transform:uppercase;display:flex;align-items:center;gap:18px}
.k:before{content:"";width:70px;height:5px;background:#C9A35B;transform:skewX(-20deg)}
h1{font-weight:900;font-style:italic;font-size:{fs}px;line-height:.88;text-transform:uppercase;margin:26px 0 30px;letter-spacing:-.01em}
h1 em{color:#C9A35B;font-style:italic}
.s{font-family:'Barlow',sans-serif;font-weight:500;font-size:40px;color:#e8e3d8;line-height:1.25}
.pill{margin-top:48px;display:inline-flex;align-items:center;gap:22px;background:#C9A35B;color:#151618;font-weight:800;font-size:44px;letter-spacing:.06em;padding:22px 44px 22px 30px;border-radius:999px;text-transform:uppercase}
.pill i{width:62px;height:62px;border-radius:50%;background:#151618;display:grid;place-items:center}
.pill i:after{content:"";margin-left:8px;border-left:24px solid #C9A35B;border-top:15px solid transparent;border-bottom:15px solid transparent}
</style></head><body><div class="ph"></div><div class="top"></div><div class="bot"></div>
<img class="logo" src="file://'''+LOGO+'''">
<div class="txt"><div class="k">{k}</div><h1>{h}</h1><div class="s">{s}</div><div class="pill"><i></i>Ver video · {d}</div></div></body></html>'''
P=[dict(n='bienvenida',img='/home/claude/video/portadas/fabian.jpg',pos='top',k='Mensaje de bienvenida',h='Bienvenidos a <em>Centauros</em>',fs=150,s='Fabián Chacón · Entrenador principal',d='1 min'),
   dict(n='carlos',img='/home/claude/video/portadas/carlos.jpg',pos='top',k='Corredor Junior',h='Carlos <em>Torres</em>',fs=170,s='Medalla CONADE 2025',d='40 seg')]
with sync_playwright() as p:
  b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
  for d in P:
    h=T
    for key in ['img','pos','k','h','fs','s','d']: h=h.replace('{'+key+'}',str(d[key]))
    open(d['n']+'.html','w').write(h); pg.goto('file:///home/claude/video/portadas/'+d['n']+'.html'); pg.wait_for_timeout(400)
    pg.screenshot(path='portada-'+d['n']+'.png')
  b.close()
