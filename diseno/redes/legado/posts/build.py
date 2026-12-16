"""3 publicaciones de lanzamiento Legado (1080x1350) para fijar en Instagram y Facebook."""
from playwright.sync_api import sync_playwright
import os
R = '/home/claude/escuela-bmx/'
LOGO = R + 'diseno/marca/legado/web/logo-vertical-oscuro.svg'
LOGOH = R + 'public/img/logo.svg'
CSS = '''*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#151618;font-family:'Barlow Condensed',sans-serif;color:#fff}
.ph{position:absolute;inset:0;background:url(file://{img}) {pos}/cover}
.top{position:absolute;left:0;right:0;top:0;height:360px;background:linear-gradient(#151618dd,#15161800)}
.bot{position:absolute;left:0;right:0;bottom:0;height:760px;background:linear-gradient(#15161800,#151618ee 45%,#151618 78%)}
.logo{position:absolute;top:56px;left:64px;width:400px}
.txt{position:absolute;left:72px;right:72px;bottom:96px}
.k{color:#C9A35B;font-weight:800;font-style:italic;letter-spacing:.12em;font-size:34px;text-transform:uppercase;display:flex;align-items:center;gap:16px}
.k:before{content:"";width:60px;height:6px;background:#C9A35B;transform:skewX(-20deg)}
h1{font-weight:900;font-style:italic;font-size:{fs}px;line-height:.9;text-transform:uppercase;margin:22px 0 26px}
h1 em{color:#C9A35B;font-style:italic}
.s{font-family:Barlow,sans-serif;font-weight:500;font-size:36px;color:#e8e3d8;line-height:1.3}
.row{display:flex;gap:18px;margin-top:30px}
.chip{border:2px solid #C9A35B;border-radius:10px;padding:14px 20px;font-family:Barlow;font-size:28px;color:#fff}
.chip b{display:block;font:900 italic 46px 'Barlow Condensed';color:#C9A35B}
.cta{margin-top:34px;display:inline-block;background:#C9A35B;color:#151618;font-weight:900;font-style:italic;font-size:46px;text-transform:uppercase;padding:18px 34px;border-radius:10px}
.url{font-family:Barlow;font-weight:700;font-size:34px;color:#C9A35B;margin-top:18px}'''
P = [
 dict(n='1-primera-generacion', img=R+'public/img/pista/grupo.webp', pos='center 40%', fs=128,
      body='<div class="k">Ya estamos en la pista</div><h1>La primera generación del <em>Legado</em> ya rueda</h1><div class="s">Escuela de BMX Racing en Chihuahua · Del Semillero (3 años) a la competencia.</div>'),
 dict(n='2-lado-a-lado', img='/home/claude/video/portadas/fabian.jpg', pos='center 20%', fs=140,
      body='<div class="k">Nuestra metodología</div><h1>Entrenamos <em>lado a lado</em></h1><div class="s">Corredores profesionales que ruedan junto a tu hijo, con paciencia y técnica, para que aprenda, se divierta y quiera seguir.<br><b style="color:#fff">Fabián Chacón · Entrenador principal</b></div>'),
 dict(n='3-aparta-su-lugar', img=R+'public/img/pista/salto.webp', pos='center 45%', fs=150,
      body='<div class="k">Arrancamos en enero</div><h1>Aparta su <em>lugar</em></h1><div class="s">Cupos limitados por grupo · Pista La Cantera y Ciudad Deportiva</div><div class="row"><div class="chip"><b>$1,200</b>Semillero · 3 a 6 años</div><div class="chip"><b>$1,000</b>Niveles 1 y 2</div></div><div class="cta">Lista de espera 👉</div><div class="url">legadobmx.com/registro</div>'),
]
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for d in P:
        css = CSS.replace('{img}', d['img']).replace('{pos}', d['pos']).replace('{fs}', str(d['fs']))
        h = f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body><div class="ph"></div><div class="top"></div><div class="bot"></div><img class="logo" src="file://{LOGOH}"><div class="txt">{d["body"]}</div></body></html>'
        open(d['n'] + '.html', 'w').write(h); pg.goto('file://' + os.path.abspath(d['n'] + '.html')); pg.wait_for_timeout(500)
        pg.screenshot(path=f'Legado-post-{d["n"]}.jpg', type='jpeg', quality=90)
    b.close()
