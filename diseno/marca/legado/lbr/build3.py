"""Lamina de sistema: LEGADO BMX RACING (letra + pista) + placa LBR. Para mandar al equipo."""
import re
def parts(f):
    s = open(f).read(); vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    inner = s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    inner = re.sub(r'<rect x="-999"[^>]*/>', '', inner)
    return vb, inner
def nest(f, x, y, w, h): vb, inner = parts(f); return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{inner}</svg>'
W_L = '../texto/combo/svg2/legado-bmx-racing-negro-y-dorado.svg'
W_D = '../texto/combo/svg2/legado-bmx-racing-blanco-y-dorado-sobre-negro.svg'
P_L = 'svg2/lbr-placa-detalle-clara-transparente.svg'
P_D = 'svg2/lbr-placa-detalle-oscura-transparente.svg'
NE, BL = '#151618', '#FFFFFF'
def card(bg, body, vb, label, h=330):
    c = '#888' if bg == BL else '#bbb'
    return f'<div class="c" style="background:{bg};height:{h}px"><svg viewBox="{vb}" style="width:84%;height:82%">{body}</svg><span style="color:{c}">{label}</span></div>'
horiz = lambda W, P: nest(P, 0, 10, 150, 104) + nest(W, 170, 0, 330, 124)
vert = lambda W, P: nest(P, 105, 0, 190, 132) + nest(W, 20, 150, 360, 135)
tee = lambda: f'''<path d="M190,40 Q300,90 410,40 L560,110 L520,250 L460,225 L460,610 L140,610 L140,225 L80,250 L40,110 Z" fill="#1b1c1f" stroke="#2c2d31" stroke-width="2"/>
<path d="M190,40 Q300,92 410,40 Q300,120 190,40Z" fill="#111"/>{nest(W_D, 180, 165, 240, 105)}
<g transform="rotate(16 505 168)">{nest(P_D, 478, 148, 56, 40)}</g>'''
back = lambda: f'''<path d="M190,40 Q300,70 410,40 L560,110 L520,250 L460,225 L460,610 L140,610 L140,225 L80,250 L40,110 Z" fill="#1b1c1f" stroke="#2c2d31" stroke-width="2"/>
{nest(P_D, 255, 95, 90, 62)}<text x="300" y="220" text-anchor="middle" font-family="Barlow Condensed" font-weight="900" font-style="italic" font-size="44" fill="#fff" letter-spacing="2">APELLIDO</text>
<text x="300" y="380" text-anchor="middle" font-family="Barlow Condensed" font-weight="900" font-style="italic" font-size="170" fill="#C9A35B">27</text>'''
cap = lambda: f'''<path d="M110,250 Q110,90 300,80 Q490,90 490,250 Z" fill="#1b1c1f"/><path d="M90,250 L520,250 Q560,262 520,290 L120,290 Q70,275 90,250Z" fill="#111"/>
{nest(P_D, 225, 140, 150, 104)}'''
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#E9E7E2;font-family:Barlow,sans-serif;padding-bottom:40px}}
h1{{font:900 italic 46px "Barlow Condensed";text-transform:uppercase;margin:34px 50px 2px;color:#151618}}
h2{{font:800 italic 24px "Barlow Condensed";text-transform:uppercase;margin:22px 50px 10px;color:#151618}}
p{{margin:0 50px 14px;font-size:18px;color:#555}}
.g2{{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:0 50px}} .g3{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:0 50px}}
.c{{border-radius:12px;display:flex;align-items:center;justify-content:center;position:relative;box-shadow:0 1px 3px #0002}}
.c span{{position:absolute;bottom:9px;left:14px;font:600 14px Barlow}}</style></head><body>
<h1>Legado BMX Racing · sistema de marca (propuesta)</h1>
<p>Logo principal: LEGADO con la línea de la pista. Ícono: la placa de número con LBR. Se usan juntos o por separado según el espacio.</p>
<h2>Por separado</h2><div class="g2">
{card(BL, nest(W_L,0,0,500,190), "0 0 500 190", "Logo principal")}{card(NE, nest(P_D,0,0,300,207), "0 0 300 207", "Ícono LBR")}</div>
<h2>Juntos</h2><div class="g2">
{card(BL, horiz(W_L,P_L), "0 0 500 124", "Horizontal · claro", 260)}{card(NE, horiz(W_D,P_D), "0 0 500 124", "Horizontal · oscuro", 260)}
{card(BL, vert(W_L,P_L), "0 0 400 290", "Vertical · claro", 380)}{card(NE, vert(W_D,P_D), "0 0 400 290", "Vertical · oscuro", 380)}</div>
<h2>Así se vería</h2><div class="g3">
{card('#D8D5CE', tee(), "30 30 540 590", "Playera · frente (LBR en la manga)", 470)}{card('#D8D5CE', back(), "30 30 540 590", "Playera · espalda (apellido y número)", 470)}{card('#D8D5CE', cap(), "60 60 480 260", "Gorra", 470)}</div>
</body></html>'''
open('sistema.html', 'w').write(html)
