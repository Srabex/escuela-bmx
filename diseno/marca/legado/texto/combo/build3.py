"""Version 'BMX RACE': reutiliza las letras trazadas de BMX RACING (B M X R A C) y arma la E con el palo de la I."""
exec(open('build2.py').read())
n, lab, st, _ = cv2.connectedComponentsWithStats(o)
comps = sorted([i for i in range(1, n) if st[i, 4] > 200], key=lambda i: st[i, 0])
# B M X R A C I N G
I = comps[6]
race = np.isin(lab, comps[:6]).astype(np.uint8) * 255
ix, iy, iw, ih, ia = st[I] / [S, S, S, S, S * S]
y0, y1 = iy, iy + ih; stem = ia / ih; k = (iw - stem) / ih
xl = lambda y: ix + k * (y1 - y)
t, W = 5.8, 27.0
def para(ya, yb, w):
    return np.array([[xl(ya), ya], [xl(ya) + w, ya], [xl(yb) + w, yb], [xl(yb), yb]]) * S
E = [para(y0, y1, stem), para(y0, y0 + t, W), para((y0 + y1) / 2 - t / 2, (y0 + y1) / 2 + t / 2, W * .85), para(y1 - t, y1, W)]
for p in E: cv2.fillPoly(race, [p.astype(np.int32)], 255)
xs = np.nonzero(race)[1]; shift = ((G[0] + G[2]) / 2) - (xs.min() + xs.max()) / 2 / S
race = cv2.warpAffine(race, np.float32([[1, 0, shift * S], [0, 1, 0]]), (race.shape[1], race.shape[0]))
T2_RACING = T2
T2_RACE = P(race, dy=DY)
def svgT(t2, k, m, a1, tc, bg, w=None):
    global T2
    T2 = t2; s = svg(k, m, a1, tc, bg, w=w); T2 = T2_RACING; return s
for nm, t2 in (('race', T2_RACE), ('racing', T2_RACING)):
    for col, (m, a1, tc, bg) in {'negro-y-dorado': (NE, DO, NE, BL), 'una-tinta': (NE, NE, NE, BL), 'blanco-y-dorado-sobre-negro': (BL, DO, BL, NE)}.items():
        open(f'svg2/legado-bmx-{nm}-{col}.svg', 'w').write(svgT(t2, 'a', m, a1, tc, bg))
rows = ''
for col, (m, a1, tc, bg) in (('Una tinta', (NE, NE, NE, BL)), ('Negro y dorado', (NE, DO, NE, BL)), ('Blanco y dorado sobre negro', (BL, DO, BL, NE))):
    lc = '#888' if bg == BL else '#bbb'
    rows += (f'<div class="c" style="background:{bg}">{svgT(T2_RACE, "a", m, a1, tc, bg, w=460)}<span style="color:{lc}">BMX RACE · {col}</span></div>'
             f'<div class="c" style="background:{bg}">{svgT(T2_RACING, "a", m, a1, tc, bg, w=460)}<span style="color:{lc}">BMX RACING · {col}</span></div>')
open('lamina3.html', 'w').write(f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#E9E7E2;font-family:Barlow,sans-serif;padding-bottom:40px}}
h1{{font:900 italic 44px "Barlow Condensed";text-transform:uppercase;margin:34px 50px 2px;color:#151618}}
p{{margin:0 50px 18px;font-size:18px;color:#555}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:0 50px}}
.c{{border-radius:12px;height:280px;display:flex;align-items:center;justify-content:center;position:relative;box-shadow:0 1px 3px #0002}}
.c svg{{width:80%;height:auto}} .c span{{position:absolute;bottom:9px;left:14px;font:600 14px Barlow}}</style></head><body>
<h1>Legado · BMX Race vs BMX Racing</h1><p>Misma letra y misma línea de pista. Izquierda "BMX RACE", derecha "BMX RACING".</p>
<div class="g">{rows}</div></body></html>""")
