# Variantes del logo quitando rayas (idea de Jorge, 29 nov 2026). Solo borra píxeles; no dibuja nada nuevo.
from PIL import Image
import numpy as np, cv2
src = "/home/claude/escuela-bmx/diseno/marca/logo-principal.png"
a = np.array(Image.open(src).convert("RGBA"))
H, W = a.shape[:2]
yy, xx = np.mgrid[0:H, 0:W]
rgb = a[:, :, :3].astype(int)
oscuro = rgb.max(axis=2) < 110
rojo = (rgb[:, :, 0] > 150) & (rgb[:, :, 1] < 110)
s5_top = lambda x: 455 - 0.288 * (x - 750)
s5_bot = lambda x: 490 - 0.300 * (x - 750)
s6_bot = lambda x: 512 - 0.27 * (x - 750) + 8
fuera_llanta = ((xx - 770) ** 2 + (yy - 695) ** 2) > 172 ** 2

def guardar(m, nombre):
    b = a.copy(); b[m, 3] = 0
    Image.fromarray(b).save(nombre)

# A: sin rayas de arriba
arriba = (((yy < s5_top(xx) - 3) | ((yy < s5_top(xx) + 6) & ~rojo)) & (xx > 590) & (yy < 470)
          & ~((xx < 672) & (yy > 431)))
arriba |= (xx > 1080) & (yy < 360)
guardar(arriba, "sin-arriba.png")

# B: sin rayas de abajo
m = (a[:, :, 3] > 40).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
abajo = np.zeros((H, W), bool)
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if x > 800 and 460 < y < 640 and ar > 20:  # rayas sueltas de abajo
        abajo |= lab == i
r2 = (xx - 770) ** 2 + (yy - 695) ** 2
# raya negra bajo la roja grande: se borra columna por columna desde el borde de abajo de la roja
for x in range(640, 1100):
    col = np.where(rojo[:, x] & (np.arange(H) > s5_top(x) - 8) & (np.arange(H) < s5_bot(x) + 12))[0]
    y0 = (col.max() + 2) if len(col) else int(s5_bot(x)) + 2
    y1 = int(s6_bot(x) + 24)
    for y in range(y0, y1):
        if x < 700 and y >= (532 if x > 668 else 527): break
        if (r2[y, x] > 184 ** 2 or (700 <= x < 830 and y < 520)) and not rojo[y, x]:
            abajo[y, x] = True
guardar(abajo, "sin-abajo.png")
