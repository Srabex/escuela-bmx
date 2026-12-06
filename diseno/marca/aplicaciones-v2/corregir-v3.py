# Tapa los logos mal escritos por Gemini y pega el logo real, conservando pliegues de la tela.
from PIL import Image
import numpy as np, cv2
P = '../combinado/final/png-transp/'
def fix(src, dst, arreglos, borrar=(), respetar_rosa=False):
    im = cv2.imread(src); orig = im.copy()
    for (x0, y0, x1, y1) in borrar:
        mask = np.zeros(im.shape[:2], np.uint8); mask[y0:y1, x0:x1] = 255
        im = cv2.inpaint(im, mask, 9, cv2.INPAINT_TELEA)
    for caja, logo, ancho, centro in arreglos:
        if caja:
            x0, y0, x1, y1 = caja
            mask = np.zeros(im.shape[:2], np.uint8); mask[y0:y1, x0:x1] = 255
            if respetar_rosa:
                b, g, r = [orig[..., i].astype(int) for i in range(3)]
                mask[(r > 140) & (g < 90) & (b > 70)] = 0
            im = cv2.inpaint(im, mask, 7, cv2.INPAINT_TELEA)
        # sombreado de la tela (pliegues) para que el logo no se vea "pegado"
        gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(float)
        lg = Image.open(P + logo).convert('RGBA')
        bb = lg.getbbox(); lg = lg.crop(bb)
        h = round(lg.height * ancho / lg.width); lg = lg.resize((ancho, h), Image.LANCZOS)
        a = np.array(lg).astype(float)
        cx, cy = centro; x = cx - ancho // 2; y = cy - h // 2
        reg = im[y:y+h, x:x+ancho].astype(float)
        sh = gray[y:y+h, x:x+ancho]; sh = np.clip(sh / max(sh.mean(), 1), 0.6, 1.4)[..., None]
        rgb = a[..., :3][..., ::-1] * (0.75 + 0.25 * sh) * 0.92
        al = a[..., 3:] / 255
        im[y:y+h, x:x+ancho] = np.clip(reg * (1 - al) + rgb * al, 0, 255).astype(np.uint8)
    if respetar_rosa:
        b, g, r = [orig[..., i].astype(int) for i in range(3)]
        rosa = (r > 140) & (g < 90) & (b > 70)
        for caja, *_ in arreglos:
            if caja:
                x0, y0, x1, y1 = caja; z = np.zeros_like(rosa); z[y0:y1, x0:x1] = True
                im[rosa & z] = orig[rosa & z]
    cv2.imwrite(dst, im)
# 29 nov 2026 · tanda versión México (jerseys, uso diario)
fix('jerseys-gemini.png', '/tmp/jerseys3.png', [
    ((150, 200, 340, 242), 'logo-principal.png', 200, (247, 222)),
    ((930, 200, 1120, 242), 'logo-fondo-claro.png', 200, (1027, 222)),
])
Image.open('/tmp/jerseys3.png').crop((0, 88, 1646, 640)).save('../combinado/aplicaciones/jerseys.png')
fix('diario-gemini.png', '/tmp/diario3.png', [
    ((582, 58, 654, 98), 'logo-fondo-claro.png', 66, (617, 78)),
    ((1070, 96, 1205, 158), 'logo-principal.png', 122, (1138, 128)),
    ((170, 355, 300, 415), 'logo-fondo-claro.png', 124, (235, 386)),
    ((625, 400, 750, 458), 'logo-principal.png', 114, (688, 430)),
    ((1090, 398, 1190, 444), 'logo-principal.png', 90, (1140, 422)),
    ((78, 575, 385, 700), 'logo-principal.png', 290, (232, 640)),
])
d = Image.open('/tmp/diario3.png').convert('RGB'); px = d.getpixel((1100, 650))
from PIL import ImageDraw
ImageDraw.Draw(d).rectangle([458, 513, 1376, 768], fill=px)
d.save('../combinado/aplicaciones/diario.png')
# casco: la C de Gemini → símbolo real
fix('../combinado/aplicaciones/diario.png', '../combinado/aplicaciones/diario.png', [((243, 151, 299, 193), 'simbolo-principal.png', 84, (262, 170))])
fix('termo-taza-gemini.png', '../combinado/aplicaciones/termo-taza.png', [
    ((286, 380, 500, 494), 'logo-principal.png', 196, (392, 438)),
    ((786, 420, 1060, 552), 'logo-una-tinta-blanco.png', 258, (922, 486)),
])
# termo y taza en el hueco de la lámina de uso diario
d = Image.open('../combinado/aplicaciones/diario.png').convert('RGB')
t = Image.open('../combinado/aplicaciones/termo-taza.png').convert('RGB').crop((200, 40, 1250, 720))
h = 238; t = t.resize((round(t.width * h / t.height), h), Image.LANCZOS)
cx = 458 + (1376 - 458) // 2
d.paste(t, (cx - t.width // 2, 520)); d.save('../combinado/aplicaciones/diario.png')
