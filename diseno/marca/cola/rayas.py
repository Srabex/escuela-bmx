"""Reemplaza las rayas de velocidad del logo por 5 rayas en abanico que caen
suave al final (guiño sutil a la cola del centauro). Uso:
  python3 rayas.py <entrada.png> <salida.png> [color_unico_hex]
Sin color: alterna negro/rojo. Con color: una tinta.
Geometría en coordenadas del logo de 1149 px."""
import sys, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

X0 = 668                 # desde aquí a la derecha se borran las rayas viejas
CX, CY, R = 765, 632, 128  # rueda trasera (no se toca)
K = (24, 24, 30, 255); RD = (225, 37, 27, 255)
# (y de salida, grosor, color, largo, pendiente, caída al final)
RAYAS = [
    (405, 23, K, 440, -0.20, 26),
    (434, 10, RD, 470, -0.12, 34),
    (451, 26, K, 455, -0.06, 42),
    (494, 25, RD, 400, 0.00, 46),
    (517, 15, K, 330, 0.05, 44),
]

def bez(P, t):
    u = 1 - t
    return tuple(u**3*P[0][i] + 3*u*u*t*P[1][i] + 3*u*t*t*P[2][i] + t**3*P[3][i] for i in (0, 1))

def trazos(mono=False):
    out = []
    for y, w, c, D, s, caida in RAYAS:
        x = X0 - 6
        if mono and y < 440:
            x, D = 590, D + 72
        P = [(x, y), (x + .35*D, y - .17*.35*D), (x + .75*D, y + s*.75*D), (x + D, y + s*.9*D + caida)]
        out.append((P, w, c, mono and y < 440))
    return out

def poligono(P, w, S=1, n=90, punta=False):
    L, Rr = [], []
    for k in range(n + 1):
        t = k / n
        x, y = bez(P, t)
        x2, y2 = bez(P, min(1, t + .01)); x1, y1 = bez(P, max(0, t - .01))
        dx, dy = x2 - x1, y2 - y1; m = math.hypot(dx, dy)
        nx, ny = -dy/m, dx/m
        hw = (w/2) * (1 - t)**0.85 + 0.35
        if punta: hw *= min(1, 0.15 + t/0.14)
        L.append(((x + nx*hw)*S, (y + ny*hw)*S)); Rr.append(((x - nx*hw)*S, (y - ny*hw)*S))
    return L + Rr[::-1]

def aplicar(im, mono=None):
    im = im.convert('RGBA'); W, H = im.size
    sc = W / 1149
    A = np.array(im)
    x0, y0, y1 = int(X0*sc), int(280*sc), int(645*sc)
    yy, xx = np.mgrid[y0:y1, x0:W]
    fuera = (xx - CX*sc)**2 + (yy - CY*sc)**2 >= (R*sc)**2
    sub = A[y0:y1, x0:W]
    tierra = (yy > 600*sc) & (xx < 900*sc)
    sub[..., 3] = np.where(fuera & ~tierra, 0, sub[..., 3])
    # punta de la raya de arriba (se quita)
    A[int(330*sc):int(382*sc), int(648*sc):int(X0*sc), 3] = 0
    if mono:  # en una tinta las rayas de arriba vienen pegadas: se redibujan desde antes
        A[int(352*sc):int(429*sc), int(604*sc):int(X0*sc), 3] = 0
        A[int(400*sc):int(429*sc), int(578*sc):int(X0*sc), 3] = 0
    # restos sueltos
    reg = A[y0:y1, int(X0*sc):W, 3] > 20
    lab, n = ndimage.label(reg)
    if n:
        tam = ndimage.sum(reg, lab, range(1, n + 1))
        for i, t in enumerate(tam, 1):
            if t < 1500*sc*sc:
                ys, xs = np.where(lab == i); A[ys + y0, xs + int(X0*sc), 3] = 0
    im = Image.fromarray(A)
    S = 4
    capa = Image.new('RGBA', (W*S, H*S), (0, 0, 0, 0)); d = ImageDraw.Draw(capa)
    for P, w, c, punta in trazos(mono is not None):
        P = [(a*sc, b*sc) for a, b in P]
        d.polygon(poligono(P, w*sc, S, punta=punta), fill=mono or c)
    capa = capa.resize((W, H), Image.LANCZOS)
    return Image.alpha_composite(im, capa)

def svg():
    partes = []
    for P, w, c, _ in trazos():
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in poligono(P, w))
        partes.append(f'<polygon fill="#{c[0]:02x}{c[1]:02x}{c[2]:02x}" points="{pts}"/>')
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1149 1149">' + "".join(partes) + "</svg>"

if __name__ == "__main__":
    mono = None
    if len(sys.argv) > 3:
        h = sys.argv[3].lstrip('#'); mono = tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (255,)
    aplicar(Image.open(sys.argv[1]), mono).save(sys.argv[2])
