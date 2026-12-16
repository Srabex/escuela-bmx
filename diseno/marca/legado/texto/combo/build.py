"""Letra de la propuesta 06 de Gemini (trazada) + perfil de pista de la 05 (dibujado a medida)."""
import numpy as np, cv2, os, math
from PIL import Image
S = 6
a = np.array(Image.open('p6.png').convert('RGB')).astype(np.float32)
a = cv2.resize(a, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC); a = cv2.GaussianBlur(a, (0, 0), S * 0.5)
C = [[250, 250, 248], [14, 80, 50], [200, 165, 100]]
cls = np.argmin(np.stack([np.linalg.norm(a - np.array(c), axis=2) for c in C]), 0)
def P(m, minA=4, eps=1.0, dy=0):
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); o = []
    for c in cs:
        if cv2.contourArea(c) < minA * S * S: continue
        p = cv2.approxPolyDP(c, eps, True)[:, 0, :]
        o.append('M' + ' L'.join(f'{x/S:.2f},{y/S+dy:.2f}' for x, y in p) + 'Z')
    return ' '.join(o)
g = ((cls == 1) * 255).astype(np.uint8); o = ((cls == 2) * 255).astype(np.uint8)
bb = lambda m: (lambda ys, xs: (xs.min() / S, ys.min() / S, xs.max() / S, ys.max() / S))(*np.nonzero(m))
G = bb(g); o[:int((G[3] + 3) * S)] = 0; g[int((G[3] + 3) * S):] = 0; O = bb(o)
DY = 30  # bajar BMX RACING para hacer espacio a la pista
T1 = P(g); T2 = P(o, dy=DY)
# perfil de pista: plano, partidor (bajada), rollers, plano
x0, x1 = G[0] + 4, G[2] - 4
ybase = G[3] + 22; th = 5.5
def prof(x):
    u = (x - x0) / (x1 - x0)
    y = 0
    for c, w, h in ((0.30, 0.07, 11), (0.47, 0.07, 11), (0.64, 0.07, 11)):
        d = (u - c) / w
        if abs(d) < 1: y -= h * (0.5 + 0.5 * math.cos(math.pi * d))
    return ybase + y
xs = np.linspace(x0, x1, 400)
top = [(x, prof(x) - th / 2) for x in xs]; bot = [(x, prof(x) + th / 2) for x in xs[::-1]]
TR = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in top + bot) + 'Z'
VB = (min(G[0], O[0]) - 14, G[1] - 14, max(G[2], O[2]) - min(G[0], O[0]) + 28, O[3] + DY - G[1] + 28)
def svg(m, a1, t2, bg, w=None, rect=True):
    r = f'<rect x="-999" y="-999" width="3000" height="3000" fill="{bg}"/>' if rect else ''
    ww = f' width="{w}"' if w else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB[0]:.1f} {VB[1]:.1f} {VB[2]:.1f} {VB[3]:.1f}"{ww}>{r}'
            f'<path d="{T1}" fill="{m}" fill-rule="evenodd"/><path d="{TR}" fill="{a1}"/><path d="{T2}" fill="{t2}" fill-rule="evenodd"/></svg>')
VE, DO, BL, NE, PL = '#0B4A2E', '#C9A35B', '#FFFFFF', '#151618', '#B8BCC2'
V = [('verde-y-dorado', 'Verde y dorado', VE, DO, DO, BL), ('negro-y-dorado', 'Negro y dorado', NE, DO, DO, BL),
     ('blanco-y-dorado-sobre-negro', 'Blanco y dorado sobre negro', BL, DO, DO, NE), ('dorado-sobre-negro', 'Dorado sobre negro', DO, BL, BL, NE),
     ('blanco-y-dorado-sobre-verde', 'Blanco y dorado sobre verde', BL, DO, DO, VE), ('una-tinta', 'Una tinta (bordado / sello)', NE, NE, NE, BL)]
os.makedirs('svg', exist_ok=True)
for k, n, m, a1, t2, bg in V:
    open(f'svg/legado-pista-{k}.svg', 'w').write(svg(m, a1, t2, bg))
    open(f'svg/legado-pista-{k}-transparente.svg', 'w').write(svg(m, a1, t2, bg, rect=False))
cards = ''.join(f'<div class="c" style="background:{bg}">{svg(m, a1, t2, bg, w=520)}<span style="color:{"#888" if bg == BL else "#bbb"}">{n}</span></div>' for k, n, m, a1, t2, bg in V)
open('lamina.html', 'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#E9E7E2;font-family:Barlow,sans-serif;padding-bottom:40px}}
h1{{font:900 italic 44px "Barlow Condensed";text-transform:uppercase;margin:34px 50px 2px;color:#151618}}
p{{margin:0 50px 20px;font-size:18px;color:#555}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:0 50px}}
.c{{border-radius:12px;height:300px;display:flex;align-items:center;justify-content:center;position:relative;box-shadow:0 1px 3px #0002}}
.c span{{position:absolute;bottom:10px;left:16px;font:600 15px Barlow}}</style></head><body>
<h1>Legado BMX Racing · letra 06 + perfil de pista</h1><p>La letra angular de la propuesta 06 con la línea de la pista (partidor y rollers) entre LEGADO y BMX RACING. Pruebas de color.</p>
<div class="g">{cards}</div></body></html>''')
print(G, O)
