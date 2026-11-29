# Recolorea el logo elegido por Jorge y Héctor (29 nov 2026) sin cambiar ninguna forma.
from PIL import Image, ImageDraw, ImageFont
import numpy as np, cv2
from scipy import ndimage
L = np.array(Image.open('base.png').convert('L')).astype(float) / 255
alpha = np.clip((L - 0.06) / 0.5, 0, 1)
m = (L > 0.35).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
H, W = L.shape
yy, xx = np.mgrid[0:H, 0:W]
g = np.zeros((H, W), np.int32)  # 0 nada
# grupos: 1 C, 2-5 rayas, 6 CENTAUROS, 7 BMX RACE, 8 línea izq, 9 línea der
for i in range(1, n):
    x, y, w, h, ar = st[i]
    k = lab == i
    if y >= 655 and h < 40: g[k] = 8 if x < 700 else 9
    elif y >= 655: g[k] = 7
    elif y >= 490: g[k] = 6
    else: g[k] = 1
# rayas: trazos delgados (corrida vertical corta) del grupo C a la izquierda del cuerpo de la C
c1 = (g == 1)
run = np.zeros((H, W), int)
for x in range(W):
    col = c1[:, x]
    if not col.any(): continue
    lb, k = ndimage.label(col)
    sizes = ndimage.sum(col, lb, range(1, k + 1))
    run[:, x] = np.concatenate([[0], sizes])[lb]
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if y < 300 and h < 40: g[lab == i] = 2   # raya de arriba suelta
centros = [308, 360, 457]
delg = c1 & (run <= 24) & (xx < 700) & (g == 1)
for idx, yc in enumerate(centros):
    g[delg & (np.abs(yy - (yc - (xx - 300) * 0.06)) < 30)] = 3 + idx
# los pixeles suaves del borde toman el grupo más cercano
d, (iy, ix) = ndimage.distance_transform_edt(g == 0, return_indices=True)
g = g[iy, ix]

def pintar(colores, fondo, nombre):
    out = np.zeros((H, W, 3)); out[:] = np.array(fondo, float)
    for k, c in colores.items():
        sel = (g == k)
        a = alpha[sel][:, None]
        out[sel] = out[sel] * (1 - a) + np.array(c, float) * a
    Image.fromarray(out.astype(np.uint8)).save(nombre)

NEG=(21,22,24); BLA=(246,246,246); PLA=(184,188,194); ROJ=(225,37,27); TIE=(196,122,62)
VER=(0,122,77); RMX=(206,17,38); BLAN=(255,255,255)
todo = lambda c: {k: c for k in range(1, 10)}
v = {}
# 1 México
v['1-mexico'] = ({**todo(BLA), 1: PLA, 2: VER, 3: VER, 4: BLAN, 5: RMX, 8: VER, 9: RMX}, NEG)
# 2 Marca: rojo, negro, tierra + gris
v['2-marca'] = ({**todo(BLA), 1: PLA, 2: ROJ, 3: TIE, 4: ROJ, 5: TIE, 7: PLA, 8: ROJ, 9: ROJ}, NEG)
# 3 Recomendación: negro, plata y un solo rojo
v['3-plata-rojo'] = ({**todo(BLA), 1: PLA, 2: ROJ, 3: PLA, 4: PLA, 5: PLA, 7: PLA, 8: ROJ, 9: ROJ}, NEG)
# versiones en fondo claro de la 2 y la 3
v['2-marca-claro'] = ({**todo(NEG), 1: (120,124,130), 2: ROJ, 3: TIE, 4: ROJ, 5: TIE, 7: (120,124,130), 8: ROJ, 9: ROJ}, (246,244,239))
v['3-plata-rojo-claro'] = ({**todo(NEG), 1: (120,124,130), 2: ROJ, 3: (120,124,130), 4: (120,124,130), 5: (120,124,130), 7: (120,124,130), 8: ROJ, 9: ROJ}, (246,244,239))
for k, (c, f) in v.items(): pintar(c, f, k + '.png')
