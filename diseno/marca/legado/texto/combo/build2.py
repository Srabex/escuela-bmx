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

x0, x1 = G[0] + 4, G[2] - 4; ybase = G[3] + 22
def bump(u, c, w, h):
    d = (u - c) / w
    return -h * (0.5 + 0.5 * math.cos(math.pi * d)) if abs(d) < 1 else 0
def smooth(t): t = min(max(t, 0), 1); return t * t * (3 - 2 * t)
PROF = {
 'a': ('3 rollers', lambda u: sum(bump(u, c, .07, 11) for c in (.30, .47, .64)), 5.5),
 'b': ('Partidor + rollers', lambda u: -13 * (1 - smooth((u - .03) / .16)) + sum(bump(u, c, .06, 9) for c in (.42, .58, .74)), 5.5),
 'c': ('Un solo roller al centro', lambda u: bump(u, .5, .16, 14), 5.5),
 'd': ('Recta con peralte al final', lambda u: -22 * smooth((u - .82) / .18) ** 1.5, 5.5),
 'e': ('Partidor solo (bajada)', lambda u: -13 * (1 - smooth((u - .02) / .22)), 5.5),
 'f': ('Rollers chicos (pista completa)', lambda u: sum(bump(u, c, .035, 6) for c in np.arange(.12, .92, .08)), 4.5),
 'g': ('Partidor + 1 roller + peralte', lambda u: -13 * (1 - smooth((u - .02) / .15)) + bump(u, .5, .09, 12) - 18 * smooth((u - .85) / .15) ** 1.5, 5.5),
 'h': ('Línea gruesa con 2 rollers', lambda u: sum(bump(u, c, .09, 12) for c in (.38, .62)), 9),
}
def track(k):
    f, th = PROF[k][1], PROF[k][2]
    xs = np.linspace(x0, x1, 500); ys = [ybase + f((x - x0) / (x1 - x0)) for x in xs]
    top = [(x, y - th / 2) for x, y in zip(xs, ys)]; bot = [(x, y + th / 2) for x, y in zip(xs[::-1], ys[::-1])]
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in top + bot) + 'Z'
VB = (min(G[0], O[0]) - 14, G[1] - 14, max(G[2], O[2]) - min(G[0], O[0]) + 28, O[3] + DY - G[1] + 28)
def svg(k, m, a1, t2, bg, w=None, rect=True):
    r = f'<rect x="-999" y="-999" width="3000" height="3000" fill="{bg}"/>' if rect else ''
    ww = f' width="{w}"' if w else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB[0]:.1f} {VB[1]:.1f} {VB[2]:.1f} {VB[3]:.1f}"{ww}>{r}'
            f'<path d="{T1}" fill="{m}" fill-rule="evenodd"/><path d="{track(k)}" fill="{a1}"/><path d="{T2}" fill="{t2}" fill-rule="evenodd"/></svg>')
DO, BL, NE, PL = '#C9A35B', '#FFFFFF', '#151618', '#A9AEB5'
os.makedirs('svg2', exist_ok=True)
for k in PROF:
    open(f'svg2/legado-pista-{k}-negro.svg', 'w').write(svg(k, NE, NE, NE, BL, rect=False))
cards = ''.join(f'<div class="c">{svg(k, NE, NE, NE, BL, w=440)}<span>{k.upper()} · {PROF[k][0]}</span></div>' for k in PROF)
COL = [('Negro y dorado', NE, DO, NE, BL), ('Negro y plateado', NE, PL, NE, BL), ('Blanco y dorado sobre negro', BL, DO, BL, NE),
       ('Dorado sobre negro', DO, DO, DO, NE), ('Plateado y dorado sobre negro', PL, DO, PL, NE), ('Blanco y plateado sobre negro', BL, PL, BL, NE)]
cols = ''.join(f'<div class="c" style="background:{bg}">{svg("a", m, a1, t2, bg, w=440)}<span style="color:{"#888" if bg == BL else "#bbb"}">{n}</span></div>' for n, m, a1, t2, bg in COL)
open('lamina2.html', 'w').write(f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#E9E7E2;font-family:Barlow,sans-serif;padding-bottom:40px}}
h1{{font:900 italic 44px "Barlow Condensed";text-transform:uppercase;margin:34px 50px 2px;color:#151618}}
h2{{font:800 italic 24px "Barlow Condensed";text-transform:uppercase;margin:24px 50px 10px;color:#151618}}
p{{margin:0 50px 18px;font-size:18px;color:#555}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;padding:0 50px}} .g3{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:0 50px}}
.c{{background:#fff;border-radius:12px;height:230px;display:flex;align-items:center;justify-content:center;position:relative;box-shadow:0 1px 3px #0002}}
.c svg{{width:86%;height:auto}} .c span{{position:absolute;bottom:9px;left:14px;font:600 14px Barlow;color:#888}}</style></head><body>
<h1>Legado BMX Racing · variantes del camino</h1><p>Misma letra, 8 formas de la línea de pista. En una tinta para comparar solo la forma; abajo, pruebas de color sin verde.</p>
<h2>Formas de la línea</h2><div class="g">{cards}</div>
<h2>Colores (con la línea A)</h2><div class="g3">{cols}</div></body></html>""")
print('ok')
