"""Legado BMX Racing - placa de numero. Vectoriza la propuesta de Gemini, simetriza la placa
y genera variantes de color + version solo texto. Salida: svg/ y lamina.html"""
import numpy as np, cv2, os
from PIL import Image

S = 6
a = np.array(Image.open('p1.png').convert('RGB')).astype(np.float32)
H, W, _ = a.shape
a = cv2.resize(a, None, fx=S, fy=S, interpolation=cv2.INTER_CUBIC)
a = cv2.GaussianBlur(a, (0, 0), S * 0.5)
C = [[250, 250, 248], [14, 80, 50], [200, 165, 100]]
cls = np.argmin(np.stack([np.linalg.norm(a - np.array(c), axis=2) for c in C]), 0)
CUT = 238 * S  # arriba placa, abajo texto

def fill(m):
    m = m.copy(); h, w = m.shape
    ff = np.zeros((h + 2, w + 2), np.uint8); inv = m.copy()
    cv2.floodFill(inv, ff, (0, 0), 255)
    return m | cv2.bitwise_not(inv)

def big(m):
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2: return m
    k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); return ((lab == k) * 255).astype(np.uint8)

nonbg = ((cls != 0) * 255).astype(np.uint8); nonbg[CUT:] = 0
el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
out = fill(big(cv2.morphologyEx(nonbg, cv2.MORPH_CLOSE, el(6 * S))))
ys, xs = np.nonzero(out); ax = (xs.min() + xs.max()) / 2
def sym(m):
    f = cv2.flip(m, 1); sh = int(round(2 * ax - (m.shape[1] - 1)))
    f = cv2.warpAffine(f, np.float32([[1, 0, sh], [0, 1, 0]]), (m.shape[1], m.shape[0]))
    return cv2.bitwise_or(m, f)
out = sym(out)
gap = cv2.erode(out, el(int(4.5 * S)))
inner = cv2.erode(out, el(int(7.5 * S)))
Lgold = ((cls == 2) * 255).astype(np.uint8) & inner
Lwhite = ((cls == 0) * 255).astype(np.uint8) & inner
Lwhite = cv2.morphologyEx(Lwhite, cv2.MORPH_OPEN, el(S))
Lgold = cv2.morphologyEx(Lgold, cv2.MORPH_OPEN, el(S))

txt = ((cls == 1) * 255).astype(np.uint8); txt[:CUT] = 0
ty = np.nonzero(txt)[0]
# separar LEGADO / BMX RACING por el hueco horizontal
rows = txt.any(1); split = None
for y in range(int(ty.min()), int(ty.max())):
    if not rows[y] and rows[y - 1]: split = y; break
t1 = txt.copy(); t1[split:] = 0; t2 = txt.copy(); t2[:split] = 0

def P(m, minA=3, eps=1.2):
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); o = []
    for c in cs:
        if cv2.contourArea(c) < minA * S * S: continue
        p = cv2.approxPolyDP(c, eps, True)[:, 0, :]
        o.append('M' + ' L'.join(f'{x/S:.2f},{y/S:.2f}' for x, y in p) + 'Z')
    return ' '.join(o)

L = dict(out=P(out, 50), gap=P(gap, 50), inner=P(inner, 50), Lw=P(Lwhite), Lg=P(Lgold), t1=P(t1), t2=P(t2))
PY = CUT / S; TY0 = split / S
bx = lambda m: (lambda ys, xs: (xs.min() / S, ys.min() / S, xs.max() / S, ys.max() / S))(*np.nonzero(m))
PB = bx(out); TB = bx(txt)

def plate(c):
    return (f'<path d="{L["out"]}" fill="{c["borde"]}"/><path d="{L["gap"]}" fill="{c["gap"]}"/>'
            f'<path d="{L["inner"]}" fill="{c["placa"]}"/><path d="{L["Lw"]}" fill="{c["filo"]}" fill-rule="evenodd"/>'
            f'<path d="{L["Lg"]}" fill="{c["L"]}" fill-rule="evenodd"/>')
def text(c):
    return f'<path d="{L["t1"]}" fill="{c["t1"]}" fill-rule="evenodd"/><path d="{L["t2"]}" fill="{c["t2"]}" fill-rule="evenodd"/>'
def svg(c, kind='full', w=None, bg=True):
    p = 8
    if kind == 'full': x0, y0, x1, y1 = min(PB[0], TB[0]), PB[1], max(PB[2], TB[2]), TB[3]; body = plate(c) + text(c)
    elif kind == 'icon': x0, y0, x1, y1 = PB; body = plate(c)
    else: x0, y0, x1, y1 = TB; body = text(c)
    vb = f'{x0-p:.1f} {y0-p:.1f} {x1-x0+2*p:.1f} {y1-y0+2*p:.1f}'
    r = f'<rect x="-999" y="-999" width="3000" height="3000" fill="{c["bg"]}"/>' if bg else ''
    ww = f' width="{w}"' if w else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{ww}>{r}{body}</svg>'

VE, DO, BL, NE = '#0B4A2E', '#C9A35B', '#FFFFFF', '#151618'
V = {
 'verde-y-dorado': dict(n='Verde y dorado', bg=BL, borde=DO, gap=BL, placa=VE, L=DO, filo=BL, t1=VE, t2=DO),
 'negro-y-dorado': dict(n='Negro y dorado', bg=BL, borde=DO, gap=BL, placa=NE, L=DO, filo=BL, t1=NE, t2=DO),
 'sobre-negro': dict(n='Sobre negro', bg=NE, borde=DO, gap=NE, placa=VE, L=DO, filo=BL, t1=BL, t2=DO),
 'negro-sobre-negro': dict(n='Negro y dorado sobre negro', bg=NE, borde=DO, gap=NE, placa=NE, L=DO, filo=BL, t1=DO, t2=BL),
 'sobre-verde': dict(n='Sobre verde', bg=VE, borde=DO, gap=VE, placa=NE, L=DO, filo=BL, t1=BL, t2=DO),
 'una-tinta-negra': dict(n='Una tinta (bordado / sello)', bg=BL, borde=NE, gap=BL, placa=NE, L=BL, filo=BL, t1=NE, t2=NE),
}
os.makedirs('svg', exist_ok=True)
for k, c in V.items():
    for kind in ('full', 'icon', 'texto'):
        open(f'svg/legado-placa-{kind}-{k}.svg', 'w').write(svg(c, kind))
lab = lambda c: '#888' if c['bg'] == BL else '#bbb'
cards = ''.join(f'<div class="c" style="background:{c["bg"]}">{svg(c, w=290)}<span style="color:{lab(c)}">{c["n"]}</span></div>' for c in V.values())
words = ''.join(f'<div class="c s" style="background:{V[k]["bg"]}">{svg(V[k], "texto", w=330)}<span style="color:{lab(V[k])}">Solo texto · {V[k]["n"].lower()}</span></div>' for k in ('verde-y-dorado', 'negro-sobre-negro', 'sobre-verde'))
icons = ''.join(f'<div class="c s" style="background:{V[k]["bg"]}">' + ''.join(svg(V[k], 'icon', w=w) for w in (150, 80, 40)) + f'<span style="color:{lab(V[k])}">Ícono · {V[k]["n"].lower()}</span></div>' for k in ('verde-y-dorado', 'negro-sobre-negro', 'una-tinta-negra'))
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#E9E7E2;font-family:Barlow,sans-serif;padding-bottom:40px}}
h1{{font:900 italic 44px "Barlow Condensed";text-transform:uppercase;margin:34px 50px 2px;color:#151618}}
h2{{font:800 italic 24px "Barlow Condensed";text-transform:uppercase;margin:22px 50px 10px;color:#151618}}
p{{margin:0 50px 18px;font-size:18px;color:#555}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;padding:0 50px}}
.c{{border-radius:12px;height:400px;display:flex;align-items:center;justify-content:center;gap:28px;position:relative;box-shadow:0 1px 3px #0002}}
.c.s{{height:230px}} .c span{{position:absolute;bottom:10px;left:16px;font:600 15px Barlow}}
</style></head><body><h1>Legado BMX Racing · placa de número</h1>
<p>Vectorizado de la propuesta de Gemini: placa simétrica, colores sólidos, "BMX RACING" en dorado. Logo completo, solo texto e ícono.</p>
<h2>Logo completo</h2><div class="g">{cards}</div>
<h2>Solo texto (sin la L)</h2><div class="g">{words}</div>
<h2>Ícono (gorra, manga, perfil)</h2><div class="g">{icons}</div></body></html>'''
open('lamina.html', 'w').write(html)
print('ok', split / S)
