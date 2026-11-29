# Lámina "uso diario" versión México: logos reales + casco + termo y taza en la última fila
from PIL import Image, ImageDraw
exec(open('corregir.py').read().split('# 29 nov')[0])
fix('diario-gemini.png', '/tmp/diario.png', [
    ((582, 58, 654, 98), '1-mexico-claro-transparente.png', 66, (617, 78)),
    ((1070, 96, 1205, 158), '1-mexico-transparente.png', 122, (1138, 128)),
    ((170, 355, 300, 415), '1-mexico-claro-transparente.png', 124, (235, 386)),
    ((625, 400, 750, 458), '1-mexico-transparente.png', 114, (688, 430)),
    ((1090, 398, 1190, 444), '1-mexico-transparente.png', 90, (1140, 422)),
    ((78, 575, 385, 700), '1-mexico-transparente.png', 290, (232, 640)),
    ((243, 151, 299, 193), 'simbolo-1-mexico.png', 84, (262, 170)),
])
d = Image.open('/tmp/diario.png').convert('RGB')
ImageDraw.Draw(d).rectangle([458, 513, 1376, 768], fill=d.getpixel((1100, 650)))
t = Image.open('termo-taza.png').convert('RGB').crop((150, 30, 1300, 740))
x0, y0, x1, y1 = 465, 518, 1356, 768
s = (y1 - y0) / t.height; t = t.resize((round(t.width * s), y1 - y0), Image.LANCZOS)
cell = Image.new('RGB', (x1 - x0, y1 - y0), t.getpixel((5, 5)))
cell.paste(t, ((cell.width - t.width) // 2, 0)); d.paste(cell, (x0, y0)); d.save('diario.png')
