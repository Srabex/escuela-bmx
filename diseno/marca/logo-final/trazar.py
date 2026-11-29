# Traza el logo elegido (base.png, de Gemini) a SVG limpio por piezas.
from PIL import Image
import numpy as np, cv2, json
from scipy import ndimage
from skimage import measure
L = np.array(Image.open('base.png').convert('L')).astype(float) / 255
H, W = L.shape
m = (L > 0.35).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
g = np.zeros((H, W), np.int32)  # 1 C, 2 rayas, 3 nombre, 4 bmx race, 5 línea izq, 6 línea der
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if ar < 30: continue
    k = lab == i
    if y >= 655 and h < 40: g[k] = 5 if x < 700 else 6
    elif y >= 655: g[k] = 4
    elif y >= 490: g[k] = 3
    elif x < 500 or (y < 300 and h < 40): g[k] = 2
    else: g[k] = 1
d, (iy, ix) = ndimage.distance_transform_edt(g == 0, return_indices=True)
near = g[iy, ix]; near[d > 6] = 0
alpha = np.clip((L - 0.06) / 0.5, 0, 1)
S = 4
paths = {}
for k in range(1, 7):
    a = np.where(near == k, alpha, 0)
    big = cv2.resize(a, (W * S, H * S), interpolation=cv2.INTER_CUBIC)
    big = cv2.GaussianBlur(big, (0, 0), 1.2)
    cs = measure.find_contours(np.pad(big, 1), 0.5)
    d = []
    for c in cs:
        if len(c) < 12: continue
        c = measure.approximate_polygon(c, tolerance=1.6)
        pts = [(p[1] - 1) / S for p in c]; ys = [(p[0] - 1) / S for p in c]
        d.append('M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in zip(pts, ys)) + 'Z')
    paths[k] = ' '.join(d)
json.dump(paths, open('trazos.json', 'w'))
print({k: len(v) for k, v in paths.items()})
