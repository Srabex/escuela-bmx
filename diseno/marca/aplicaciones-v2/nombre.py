# Espalda de los jerseys: "NOMBRE" en lugar de "CENTAUROS" (ahí va el nombre del corredor)
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
im = cv2.imread('jerseys.png')
cajas = [((535, 86, 735, 122), (240, 240, 240), 635), ((1318, 86, 1518, 122), (20, 20, 22), 1418)]
for (x0, y0, x1, y1), _, _ in cajas:
    m = np.zeros(im.shape[:2], np.uint8); m[y0:y1, x0:x1] = 255
    im = cv2.inpaint(im, m, 7, cv2.INPAINT_TELEA)
img = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
f = ImageFont.truetype('/root/.fonts/Barlow-ExtraBoldItalic.ttf', 32)
d = ImageDraw.Draw(img)
for (x0, y0, x1, y1), color, cx in cajas:
    t = 'NOMBRE'; w = d.textlength(t, font=f)
    d.text((cx - w / 2, (y0 + y1) / 2), t, font=f, fill=color, anchor='lm')
img.save('jerseys.png')
