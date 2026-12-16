"""Legado BMX Racing - estrella con plato y biela.
Icono construido geometricamente (original, simplificado); texto trazado de la propuesta de Gemini.
Salida: svg/*.svg y lamina.html
"""
import numpy as np, cv2, json, math, os
from PIL import Image

# ---------- texto trazado ----------
S = 4
a = np.array(Image.open('p1.png').convert('RGB')).astype(np.float32)
H, W, _ = a.shape
a = cv2.resize(a, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
a = cv2.GaussianBlur(a, (0, 0), S * 0.45)
C = [[250, 250, 248], [14, 72, 46], [200, 162, 95]]
cls = np.argmin(np.stack([np.linalg.norm(a - np.array(c), axis=2) for c in C]), 0)
Y0 = 385 * S

def paths(m, minA=6, eps=1.1):
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    o = []
    for c in cs:
        if cv2.contourArea(c) < minA * S * S:
            continue
        p = cv2.approxPolyDP(c, eps, True)[:, 0, :]
        o.append('M' + ' L'.join(f'{x/S:.2f},{y/S:.2f}' for x, y in p) + 'Z')
    return ' '.join(o)

def region(k):
    m = (cls == k).astype(np.uint8) * 255
    m[:Y0] = 0
    return m

TXT_MAIN = paths(region(1))   # relleno de LEGADO
TXT_ACC = paths(region(2))    # filo de LEGADO + BMX RACING

# ---------- icono geometrico ----------
CX, CY = 305, 215

def star(R, r, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        rad = R if i % 2 == 0 else r
        ang = math.radians(rot + i * 180 / n)
        pts.append((rad * math.cos(ang), rad * math.sin(ang)))
    return pts

def offset(poly, d):
    """Desplaza un poligono (sentido horario en pantalla) d hacia afuera (d<0 = hacia adentro), con inglete."""
    n = len(poly)
    lines = []
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
        nx, ny = dy / L, -dx / L  # normal hacia afuera para orden horario en pantalla
        lines.append(((x1 + nx * d, y1 + ny * d), (dx, dy)))
    out = []
    for i in range(n):
        (p, v), (q, w) = lines[i - 1], lines[i]
        den = v[0] * w[1] - v[1] * w[0]
        t = ((q[0] - p[0]) * w[1] - (q[1] - p[1]) * w[0]) / den
        out.append((p[0] + v[0] * t, p[1] + v[1] * t))
    return out

def pd(poly):
    return 'M' + ' L'.join(f'{CX+x:.2f},{CY+y:.2f}' for x, y in poly) + 'Z'

def circ(r, cx=0, cy=0):
    x, y = CX + cx, CY + cy
    return f'M{x-r:.2f},{y:.2f} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0Z'

def ring(r1, r2, cx=0, cy=0):
    return circ(r2, cx, cy) + ' ' + circ(r1, cx, cy)

def chainring(n=28, Ro=152, Rr=137, Rin=117):
    pts = []
    for i in range(n):
        a0 = 2 * math.pi * i / n
        step = 2 * math.pi / n
        for f, rr in ((0.00, Rr), (0.18, Ro), (0.50, Ro), (0.68, Rr)):
            ang = a0 + f * step - math.pi / 2
            pts.append((rr * math.cos(ang), rr * math.sin(ang)))
    return pd(pts) + ' ' + circ(Rin)

def crank(L=140, w=21, rh=11):
    # brazo de la biela hacia la derecha, extremos redondos
    x0, y0 = CX, CY
    return (f'M{x0:.2f},{y0-w:.2f} L{x0+L:.2f},{y0-w:.2f} A{w},{w} 0 0,1 {x0+L:.2f},{y0+w:.2f} '
            f'L{x0:.2f},{y0+w:.2f}Z')

ST = star(190, 190 * 0.40)
assert True
ICON = {
    'halo_star': pd(offset(ST, 7)) + ' ' + pd(offset(ST, -34)),
    'star_main': pd(ST) + ' ' + pd(offset(ST, -17)),
    'star_acc': pd(offset(ST, -22)) + ' ' + pd(offset(ST, -29)),
    'ring_main': chainring(),
    'ring_acc': ring(103, 110),
    'crank_halo': crank(140, 29),
    'crank_main': crank(140, 21),
    'crank_acc': crank(140, 13),
    'crank_hole': circ(8, 140, 0),
    'hub_halo': circ(64),
    'hub_main': circ(56),
    'hub_acc': ring(36, 44),
    'hub_hole': circ(14),
}

def svg(main, acc, bg, txt=True, w=None, transparent=False, txt_main=None, txt_acc=None):
    txt_main = txt_main or main; txt_acc = txt_acc or acc
    vb = f'0 0 {W} {H}' if txt else f'{CX-200} {CY-200} 400 400'
    k = bg  # los cortes (halos) usan el color de fondo
    I = ICON
    body = (
        f'<path d="{I["ring_main"]}" fill="{main}" fill-rule="evenodd"/>'
        f'<path d="{I["ring_acc"]}" fill="{acc}" fill-rule="evenodd"/>'
        f'<path d="{I["halo_star"]}" fill="{k}" fill-rule="evenodd"/>'
        f'<path d="{I["star_main"]}" fill="{main}" fill-rule="evenodd"/>'
        f'<path d="{I["star_acc"]}" fill="{acc}" fill-rule="evenodd"/>'
        f'<path d="{I["crank_halo"]}" fill="{k}"/>'
        f'<path d="{I["hub_halo"]}" fill="{k}"/>'
        f'<path d="{I["crank_main"]}" fill="{main}"/>'
        f'<path d="{I["crank_acc"]}" fill="{acc}"/>'
        f'<path d="{I["crank_hole"]}" fill="{k}"/>'
        f'<path d="{I["hub_main"]}" fill="{main}"/>'
        f'<path d="{I["hub_acc"]}" fill="{acc}" fill-rule="evenodd"/>'
        f'<path d="{I["hub_hole"]}" fill="{k}"/>'
    )
    if txt:
        body += (f'<path d="{TXT_ACC}" fill="{txt_acc}" fill-rule="evenodd"/>'
                 f'<path d="{TXT_MAIN}" fill="{txt_main}" fill-rule="evenodd"/>')
    rect = '' if transparent else f'<rect x="-2000" y="-2000" width="5000" height="5000" fill="{bg}"/>'
    ww = f' width="{w}"' if w else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{ww}>{rect}{body}</svg>'

NEGRO, DORADO, PLATA, BLANCO, VERDE = '#151618', '#C9A35B', '#B8BCC2', '#FFFFFF', '#0B4A2E'
V = [
    # nombre, main, acc, bg, txt_main, txt_acc
    ('Negro y dorado', NEGRO, DORADO, BLANCO, NEGRO, DORADO),
    ('Negro y plateado', NEGRO, PLATA, BLANCO, NEGRO, PLATA),
    ('Verde y dorado (referencia)', VERDE, DORADO, BLANCO, VERDE, DORADO),
    ('Dorado sobre negro', DORADO, BLANCO, NEGRO, DORADO, BLANCO),
    ('Plateado sobre negro', PLATA, DORADO, NEGRO, PLATA, DORADO),
    ('Plateado y blanco sobre negro', PLATA, BLANCO, NEGRO, BLANCO, PLATA),
]
os.makedirs('svg', exist_ok=True)
def slug(s): return s.split(' (')[0].lower().replace(' ', '-')
for n, m, ac, bg, tm, ta in V:
    open(f'svg/legado-estrella-{slug(n)}.svg', 'w').write(svg(m, ac, bg, txt_main=tm, txt_acc=ta))
    open(f'svg/legado-estrella-icono-{slug(n)}.svg', 'w').write(svg(m, ac, bg, txt=False))

cards = ''.join(
    f'<div class="c" style="background:{bg}">{svg(m, ac, bg, w=330, txt_main=tm, txt_acc=ta)}'
    f'<span style="color:{"#777" if bg == BLANCO else "#aaa"}">{n}</span></div>'
    for n, m, ac, bg, tm, ta in V)
def small(i):
    n, m, ac, bg, *_ = V[i]
    return (f'<div class="c s" style="background:{bg}">' + ''.join(svg(m, ac, bg, txt=False, w=w) for w in (170, 90, 48))
            + f'<span style="color:{"#777" if bg == BLANCO else "#aaa"}">Ícono · {n.lower()}</span></div>')
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#E9E7E2;font-family:Barlow,sans-serif;padding-bottom:40px}}
h1{{font:900 italic 44px "Barlow Condensed";text-transform:uppercase;margin:34px 50px 2px;color:#151618}}
p{{margin:0 50px 20px;font-size:18px;color:#555}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;padding:0 50px 16px}}
.g2{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;padding:0 50px}}
.c{{border-radius:12px;height:430px;display:flex;align-items:center;justify-content:center;gap:26px;position:relative;box-shadow:0 1px 3px #0002}}
.c.s{{height:240px}}
.c span{{position:absolute;bottom:10px;left:16px;font:600 15px Barlow}}
</style></head><body><h1>Legado BMX Racing · estrella con plato</h1>
<p>Ícono redibujado desde cero (geométrico y original): estrella de 5 picos, plato de 28 dientes y biela. Se quitó el engrane chico del centro. Pruebas en negro, dorado y plateado.</p>
<div class="g">{cards}</div><div class="g2">{small(0)}{small(3)}{small(4)}</div></body></html>'''
open('lamina.html', 'w').write(html)
print('ok', W, H)
