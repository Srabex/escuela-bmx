"""Flyer para estados de WhatsApp (1080x1920): ya iniciamos, mar/mié/jue, clase muestra.
Fuentes locales: Anton (inclinada) en lugar de Barlow Condensed y Fira Sans en lugar de Barlow."""
from playwright.sync_api import sync_playwright
import os, sys
R = '/home/claude/escuela-bmx/'
FOTO = sys.argv[1] if len(sys.argv) > 1 else 'partidor.webp'
H = f'''<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#151618;color:#fff;font-family:'Fira Sans',sans-serif}}
.ph{{position:absolute;inset:0 0 auto 0;height:1100px;background:url(file://{R}public/img/pista/{FOTO}) center 40%/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(#151618cc 0,#15161800 300px,#15161800 420px,#151618d0 700px,#151618f5 980px,#151618 1100px)}}
.logo{{position:absolute;top:90px;left:80px;width:470px}}
.t{{position:absolute;left:80px;right:80px;bottom:190px}}
.cond{{font-family:Anton,sans-serif;text-transform:uppercase;display:inline-block;transform:skewX(-9deg)}}
.k{{color:#C9A35B;font-size:40px;letter-spacing:.06em;display:flex;align-items:center;gap:18px}}
.k:before{{content:"";width:70px;height:8px;background:#C9A35B;transform:skewX(-20deg)}}
h1{{font-size:150px;line-height:.92;margin:22px 0 28px}} h1 em{{color:#C9A35B;font-style:normal}}
.dias{{display:flex;gap:18px;margin-bottom:34px}}
.dia{{background:#C9A35B;color:#151618;border-radius:14px;padding:12px 28px 8px;font-size:58px}}
.h{{display:grid;grid-template-columns:auto 1fr;gap:14px 26px;font-size:33px;align-items:baseline;border-left:8px solid #C9A35B;padding-left:26px}}
.h b{{font-family:Anton;transform:skewX(-9deg);display:inline-block;color:#C9A35B;font-size:44px;font-weight:400}}
.h span{{color:#e8e3d8}} .h small{{display:block;font-size:28px;color:#a9a49a}}
.cta{{margin-top:40px;background:#fff;color:#151618;border-radius:16px;padding:28px 34px;display:flex;align-items:center;justify-content:space-between}}
.cta .cond{{font-size:60px}} .cta p{{font-size:30px;font-weight:600;margin-top:8px}}
.promo{{margin-top:26px;display:flex;justify-content:space-between;font-size:34px;color:#e8e3d8}}
.promo b{{color:#C9A35B}}
.pie{{position:absolute;left:80px;right:80px;bottom:110px;display:flex;justify-content:space-between;font-size:34px;font-weight:600;color:#C9A35B}}
</style></head><body><div class="ph"></div><div class="sh"></div>
<img class="logo" src="file://{R}public/img/logo.svg">
<div class="t">
 <div class="k cond">Enero 2027 · Chihuahua</div>
 <h1 class="cond">Ya iniciamos<br>el <em>Legado</em></h1>
 <div class="dias"><span class="dia cond">Mar</span><span class="dia cond">Mié</span><span class="dia cond">Jue</span></div>
 <div class="h">
  <b>Mar y jue</b><span>5 pm Semillero (Strider)<br>6 pm Niveles 1 y 2<small>Pista La Cantera</small></span>
  <b>Miércoles</b><span>6 pm Niveles 1 y 2<small>Ciclopista, Ciudad Deportiva</small></span>
 </div>
 <div class="cta"><div><span class="cond">Ven a tu clase muestra</span><p>Agéndala por WhatsApp: 614 211 4804</p></div></div>
 <div class="promo"><span>Inscripción <b>GRATIS</b> en enero</span><span><b>$1,000</b> al mes</span></div>
</div>
<div class="pie"><span>legadobmx.com</span><span>@legadobmxracing</span></div>
</body></html>'''
os.chdir(os.path.dirname(os.path.abspath(__file__)))
open('estado.html','w').write(H)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.goto('file://'+os.path.abspath('estado.html')); pg.wait_for_timeout(700)
    pg.screenshot(path='Legado-estado-ya-iniciamos.jpg',type='jpeg',quality=90); b.close()
