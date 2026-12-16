"""Monograma LBR con la letra de LEGADO (L real trazada; B y R construidas con sus mismas medidas)
dentro de la placa de numero. Salida: svg/, lamina.html"""
import numpy as np, cv2, os, json
S = 6; k = 0.176; YB = 115 * S
d = np.load('desk.npy')  # LEGADO enderezado (sin italica), escala S
n, lab, st, _ = cv2.connectedComponentsWithStats(d)
comps = sorted([i for i in range(1, n) if st[i, 4] > 2000], key=lambda i: st[i, 0])
L = ((lab == comps[0]) * 255).astype(np.uint8)
lx, ly, lw, lh = st[comps[0], :4]
H = 84.0; SW = 19.0; HB = 15.7; HM = 13.5; W = 64.0; CH = 12.0
Y0 = ly / S

def poly(m, pts, ox, val=255):
    p = np.array([[(x + ox) * S, (y + Y0) * S] for x, y in pts], np.int32)
    cv2.fillPoly(m, [p], val)

def counter(m, ox, x0, y0, x1, y1, wedge=False, c=3):
    poly(m, [(x0, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0, y1)], ox, 0)
    if wedge:
        poly(m, [(x0 - SW * 0.78, y0), (x0, y0), (x0, y0 + 9)], ox, 0)

def B(m, ox):
    mid = H / 2
    poly(m, [(0, 0), (W - CH, 0), (W, CH), (W, mid - 7), (W - 6, mid), (W, mid + 7), (W, H - CH), (W - CH, H), (0, H)], ox)
    counter(m, ox, SW, HB, W - SW, mid - HM / 2, wedge=True)
    counter(m, ox, SW, mid + HM / 2, W - SW, H - HB)

def R(m, ox):
    mid = H / 2; hm = mid + HM / 2
    poly(m, [(0, 0), (SW, 0), (SW, H), (0, H)], ox)
    poly(m, [(0, 0), (W - CH, 0), (W, CH), (W, hm - 7), (W - 7, hm), (0, hm)], ox)
    counter(m, ox, SW, HB, W - SW, mid - HM / 2, wedge=True)
    a = W * 0.40
    poly(m, [(a, hm - 1), (a + SW + 3, hm - 1), (W, H), (W - SW - 3, H)], ox)

GAP = 9.0
m = np.zeros_like(d)
m |= L
xL = (lx + lw) / S
B(m, xL + GAP)
R(m, xL + GAP + W + GAP)
# volver a poner la italica
Minv = np.float32([[1, -k, k * YB], [0, 1, 0]])
m = cv2.warpAffine(m, Minv, (m.shape[1], m.shape[0]))

def P(mm, minA=4, eps=1.0):
    cs, _ = cv2.findContours(mm, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); o = []
    for c in cs:
        if cv2.contourArea(c) < minA * S * S: continue
        p = cv2.approxPolyDP(c, eps, True)[:, 0, :]
        o.append('M' + ' L'.join(f'{x/S:.2f},{y/S:.2f}' for x, y in p) + 'Z')
    return ' '.join(o)
ys, xs = np.nonzero(m)
LB = (xs.min() / S, ys.min() / S, xs.max() / S, ys.max() / S)
LBR = P(m)

# placa (de ../placa)
here = os.getcwd(); os.chdir('../placa'); ns = {}
exec(open('build.py').read(), ns); os.chdir(here)
PL = ns['L']; PB = ns['PB']; inner = ns['inner']
iy, ix = np.nonzero(inner); IB = (ix.min() / S, iy.min() / S, ix.max() / S, iy.max() / S)

def lbr_g(fill, box):
    x0, y0, x1, y1 = box; bw, bh = LB[2] - LB[0], LB[3] - LB[1]
    s = min((x1 - x0) / bw, (y1 - y0) / bh)
    tx = x0 + ((x1 - x0) - bw * s) / 2 - LB[0] * s; ty = y0 + ((y1 - y0) - bh * s) / 2 - LB[1] * s
    return f'<path d="{LBR}" fill="{fill}" fill-rule="evenodd" transform="translate({tx:.2f} {ty:.2f}) scale({s:.4f})"/>'

def plate_svg(c, w=None, bg=True):
    p = 6; x0, y0, x1, y1 = PB
    iw, ih = IB[2] - IB[0], IB[3] - IB[1]; cx, cy = (IB[0] + IB[2]) / 2, (IB[1] + IB[3]) / 2 - ih * 0.04
    box = (cx - iw * 0.37, cy - ih * 0.30, cx + iw * 0.37, cy + ih * 0.30)
    r = f'<rect x="-999" y="-999" width="3000" height="3000" fill="{c["bg"]}"/>' if bg else ''
    ww = f' width="{w}"' if w else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-p:.1f} {y0-p:.1f} {x1-x0+2*p:.1f} {y1-y0+2*p:.1f}"{ww}>{r}'
            f'<path d="{PL["out"]}" fill="{c["borde"]}"/><path d="{PL["gap"]}" fill="{c["gap"]}"/><path d="{PL["inner"]}" fill="{c["placa"]}"/>'
            + lbr_g(c['letra'], box) + '</svg>')

def solo_svg(fill, bg, w=None):
    p = 6; x0, y0, x1, y1 = LB
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-p:.1f} {y0-p:.1f} {x1-x0+2*p:.1f} {y1-y0+2*p:.1f}"' + (f' width="{w}"' if w else '')
            + f'><rect x="-999" y="-999" width="3000" height="3000" fill="{bg}"/><path d="{LBR}" fill="{fill}" fill-rule="evenodd"/></svg>')

DO, BL, NE = '#C9A35B', '#FFFFFF', '#151618'
V = {
 'negra-sobre-blanco': dict(n='Placa negra, sobre blanco', bg=BL, borde=DO, gap=BL, placa=NE, letra=BL),
 'negra-sobre-negro': dict(n='Placa negra, sobre negro', bg=NE, borde=DO, gap=NE, placa=NE, letra=BL),
 'blanca-sobre-negro': dict(n='Placa blanca, sobre negro', bg=NE, borde=DO, gap=NE, placa=BL, letra=NE),
 'una-tinta-negra': dict(n='Una tinta negra (bordado / sello)', bg=BL, borde=NE, gap=BL, placa=NE, letra=BL),
 'una-tinta-blanca': dict(n='Una tinta blanca (sobre tela oscura)', bg=NE, borde=BL, gap=NE, placa=BL, letra=NE),
 'dorada-sobre-negro': dict(n='Placa dorada, sobre negro', bg=NE, borde=DO, gap=NE, placa=DO, letra=NE),
}
os.makedirs('svg', exist_ok=True)
for kk, c in V.items():
    open(f'svg/lbr-placa-{kk}.svg', 'w').write(plate_svg(c))
    open(f'svg/lbr-placa-{kk}-transparente.svg', 'w').write(plate_svg(c, bg=False))
open('svg/lbr-solo-negro.svg', 'w').write(solo_svg(NE, BL)); open('svg/lbr-solo-blanco.svg', 'w').write(solo_svg(BL, NE))

# playera de prueba: LEGADO (letra + pista) al frente, placa LBR en la manga
legado = open('../texto/combo/svg2/legado-bmx-racing-blanco-y-dorado-sobre-negro.svg').read()
lvb = legado.split('viewBox="')[1].split('"')[0]; linner = legado.split('>', 1)[1].rsplit('</svg>', 1)[0]
linner = linner.split('/>', 1)[1]  # quita el rect de fondo
pv = V['negra-sobre-negro']
plate_inner = plate_svg(pv, bg=False).split('>', 1)[1].rsplit('</svg>', 1)[0]
pvb = plate_svg(pv).split('viewBox="')[1].split('"')[0]
tee = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 640" width="560">
<path d="M190,40 Q300,90 410,40 L560,110 L520,250 L460,225 L460,610 L140,610 L140,225 L80,250 L40,110 Z" fill="#1b1c1f" stroke="#2c2d31" stroke-width="2"/>
<path d="M190,40 Q300,92 410,40 Q300,120 190,40Z" fill="#111"/>
<svg x="185" y="170" width="230" height="110" viewBox="{lvb}">{linner}</svg>
<svg x="478" y="140" width="52" height="52" viewBox="{pvb}" transform="rotate(16 504 166)">{plate_inner}</svg>
</svg>'''
lab_ = lambda c: '#888' if c['bg'] == BL else '#bbb'
cards = ''.join(f'<div class="c" style="background:{c["bg"]}">{plate_svg(c, w=230)}<span style="color:{lab_(c)}">{c["n"]}</span></div>' for c in V.values())
small = (f'<div class="c s" style="background:{BL}">' + ''.join(plate_svg(V["negra-sobre-blanco"], w=w) for w in (120, 64, 32))
         + f'<span style="color:#888">Tamaños: grande, gorra, manga</span></div>'
         f'<div class="c s" style="background:{BL}">{solo_svg(NE, BL, w=300)}<span style="color:#888">LBR solo, negro</span></div>'
         f'<div class="c s" style="background:{NE}">{solo_svg(BL, NE, w=300)}<span style="color:#bbb">LBR solo, blanco</span></div>')
open('lamina.html', 'w').write(f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#E9E7E2;font-family:Barlow,sans-serif;padding-bottom:40px}}
h1{{font:900 italic 44px "Barlow Condensed";text-transform:uppercase;margin:34px 50px 2px;color:#151618}}
h2{{font:800 italic 24px "Barlow Condensed";text-transform:uppercase;margin:22px 50px 10px;color:#151618}}
p{{margin:0 50px 16px;font-size:18px;color:#555}}
.top{{display:grid;grid-template-columns:1fr 600px;gap:16px;padding:0 50px}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}}
.c{{border-radius:12px;height:260px;display:flex;align-items:center;justify-content:center;gap:26px;position:relative;box-shadow:0 1px 3px #0002}}
.c.s{{height:190px}} .c span{{position:absolute;bottom:9px;left:14px;font:600 14px Barlow}}
.tee{{background:#D8D5CE;border-radius:12px;display:flex;align-items:center;justify-content:center;position:relative}}
.tee span{{position:absolute;bottom:9px;left:14px;font:600 14px Barlow;color:#666}}
.g3{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:14px 50px 0}}</style></head><body>
<h1>Legado BMX Racing · monograma LBR</h1>
<p>Misma letra angular de LEGADO (B cerrada, sin piezas doradas dentro de las letras). Letras de un solo color; el dorado solo en el borde de la placa.</p>
<div class="top"><div class="g">{cards}</div><div class="tee">{tee}<span>Prueba: LEGADO al frente, placa LBR en la manga</span></div></div>
<div class="g3">{small}</div></body></html>''')
print('ok', LB)
