"""Placa con detalles (pestañas, barrenos, acentos dorados) vectorizada de la propuesta 2A de Gemini,
simetrizada, con el LBR limpio adentro."""
import numpy as np, cv2, os
ns = {}; exec(open('build.py').read(), ns)  # LBR, LB, P, colores
LBR, LB = ns['LBR'], ns['LB']
from PIL import Image
S = 8
a = np.array(Image.open('p2a.png').convert('RGB')).astype(np.float32)
H0, W0, _ = a.shape
a = cv2.resize(a, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); a = cv2.GaussianBlur(a, (0, 0), S * .45)
C = [[248, 248, 248], [20, 20, 20], [200, 165, 100]]
cls = np.argmin(np.stack([np.linalg.norm(a - np.array(c), axis=2) for c in C]), 0)
blk = ((cls == 1) * 255).astype(np.uint8); gld = ((cls == 2) * 255).astype(np.uint8)
# contorno = componente negro mas grande (las letras quedan aparte)
n, lab, st, _ = cv2.connectedComponentsWithStats(blk)
big = 1 + np.argmax(st[1:, 4]); outline = ((lab == big) * 255).astype(np.uint8)
ys, xs = np.nonzero(outline); ax = (xs.min() + xs.max()) / 2
def sym(m):
    f = cv2.flip(m, 1); sh = 2 * ax - (m.shape[1] - 1)
    return cv2.bitwise_or(m, cv2.warpAffine(f, np.float32([[1, 0, sh], [0, 1, 0]]), (m.shape[1], m.shape[0])))
outline = sym(outline)
# interior = relleno del contorno menos el contorno
h, w = outline.shape; ff = outline.copy(); msk = np.zeros((h + 2, w + 2), np.uint8)
cv2.floodFill(ff, msk, (0, 0), 255); filled = outline | cv2.bitwise_not(ff)
interior = cv2.morphologyEx(filled & cv2.bitwise_not(outline), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
# acentos dorados: componentes dorados lejos del centro (las piezas doradas de las letras se descartan)
n, lab, st, cen = cv2.connectedComponentsWithStats(gld)
cx, cy = w / 2, h / 2; acc = np.zeros_like(gld)
for i in range(1, n):
    if st[i, 4] < 60 * S: continue
    ux, uy = cen[i][0] / w, cen[i][1] / h
    if not (0.15 < ux < 0.87 and 0.28 < uy < 0.74): acc[lab == i] = 255
acc = sym(acc) & interior
iy, ix = np.nonzero(interior)
def P(m, minA=3, eps=1.0):
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); o = []
    for c in cs:
        if cv2.contourArea(c) < minA * S * S: continue
        p = cv2.approxPolyDP(c, eps, True)[:, 0, :]
        o.append('M' + ' L'.join(f'{x/S:.2f},{y/S:.2f}' for x, y in p) + 'Z')
    return ' '.join(o)
PO, PI, PA = P(outline), P(interior), P(acc)
oy, ox = np.nonzero(filled); BOX = (ox.min() / S, oy.min() / S, ox.max() / S, oy.max() / S)
# caja de letras: como en la propuesta (aprox. 18%-83% ancho, 32%-70% alto)
bw, bh = BOX[2] - BOX[0], BOX[3] - BOX[1]
LBOX = (BOX[0] + bw * 0.17, BOX[1] + bh * 0.31, BOX[0] + bw * 0.83, BOX[1] + bh * 0.69)
def lbr_g(fill):
    x0, y0, x1, y1 = LBOX; lw, lh = LB[2] - LB[0], LB[3] - LB[1]
    s = min((x1 - x0) / lw, (y1 - y0) / lh)
    tx = x0 + ((x1 - x0) - lw * s) / 2 - LB[0] * s; ty = y0 + ((y1 - y0) - lh * s) / 2 - LB[1] * s
    return f'<path d="{LBR}" fill="{fill}" fill-rule="evenodd" transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})"/>'
def svg(c, w=None, bg=True):
    p = 5; x0, y0, x1, y1 = BOX
    r = f'<rect x="-999" y="-999" width="3000" height="3000" fill="{c["bg"]}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-p:.1f} {y0-p:.1f} {x1-x0+2*p:.1f} {y1-y0+2*p:.1f}"' + (f' width="{w}"' if w else '') + f'>{r}'
            f'<path d="{PI}" fill="{c["fondo"]}" fill-rule="evenodd"/><path d="{PO}" fill="{c["borde"]}" fill-rule="evenodd"/>'
            f'<path d="{PA}" fill="{c["acento"]}" fill-rule="evenodd"/>{lbr_g(c["letra"])}</svg>')
DO, BL, NE = '#C9A35B', '#FFFFFF', '#151618'
V = {
 'clara': dict(n='Clara: borde negro, fondo blanco', bg=BL, borde=NE, fondo=BL, acento=DO, letra=NE),
 'oscura': dict(n='Oscura: borde blanco, fondo negro', bg=NE, borde=BL, fondo=NE, acento=DO, letra=BL),
 'dorada': dict(n='Dorada sobre negro', bg=NE, borde=DO, fondo=NE, acento=DO, letra=BL),
 'negra-dorada-sobre-blanco': dict(n='Borde dorado, fondo negro', bg=BL, borde=DO, fondo=NE, acento=DO, letra=BL),
 'una-tinta-negra': dict(n='Una tinta negra (bordado / sello)', bg=BL, borde=NE, fondo=BL, acento=NE, letra=NE),
 'una-tinta-blanca': dict(n='Una tinta blanca (tela oscura)', bg=NE, borde=BL, fondo=NE, acento=BL, letra=BL),
}
os.makedirs('svg2', exist_ok=True)
for kk, c in V.items():
    open(f'svg2/lbr-placa-detalle-{kk}.svg', 'w').write(svg(c)); open(f'svg2/lbr-placa-detalle-{kk}-transparente.svg', 'w').write(svg(c, bg=False))
lab_ = lambda c: '#888' if c['bg'] == BL else '#bbb'
cards = ''.join(f'<div class="c" style="background:{c["bg"]}">{svg(c, w=300)}<span style="color:{lab_(c)}">{c["n"]}</span></div>' for c in V.values())
small = ''.join(f'<div class="c s" style="background:{V[k]["bg"]}">' + ''.join(svg(V[k], w=w) for w in (150, 80, 40)) + f'<span style="color:{lab_(V[k])}">Tamaños · {V[k]["n"].split(":")[0].lower()}</span></div>' for k in ('clara', 'oscura'))
open('lamina2.html', 'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#E9E7E2;font-family:Barlow,sans-serif;padding-bottom:40px}}
h1{{font:900 italic 44px "Barlow Condensed";text-transform:uppercase;margin:34px 50px 2px;color:#151618}}
p{{margin:0 50px 16px;font-size:18px;color:#555}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:0 50px}} .g2{{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:14px 50px 0}}
.c{{border-radius:12px;height:300px;display:flex;align-items:center;justify-content:center;gap:28px;position:relative;box-shadow:0 1px 3px #0002}}
.c.s{{height:200px}} .c span{{position:absolute;bottom:9px;left:14px;font:600 14px Barlow}}</style></head><body>
<h1>Legado BMX Racing · placa LBR con detalles</h1>
<p>Placa de la propuesta 2 con sus pestañas, barrenos y acentos dorados (simétrica y limpia), con el LBR de la letra de LEGADO adentro.</p>
<div class="g">{cards}</div><div class="g2">{small}</div></body></html>''')
print('ok', BOX)
