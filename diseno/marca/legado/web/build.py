"""Archivos de la pagina con la marca Legado: logos SVG, favicon e iconos."""
import re, subprocess, os
from PIL import Image
R = '/home/claude/escuela-bmx/'
def part(f):
    s = open(f).read(); vb = re.search(r'viewBox="([^"]+)"', s).group(1)
    i = s.split('>', 1)[1].rsplit('</svg>', 1)[0]; i = re.sub(r'<rect x="-999"[^>]*/>', '', i); return vb, i
def nest(f, x, y, w, h): vb, i = part(f); return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="{vb}">{i}</svg>'
WD = R + 'diseno/marca/legado/texto/combo/svg2/legado-bmx-racing-blanco-y-dorado-sobre-negro.svg'
PD = R + 'diseno/marca/legado/lbr/svg2/lbr-placa-detalle-oscura-transparente.svg'
hz = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 124">{nest(PD,0,10,150,104)}{nest(WD,170,0,330,124)}</svg>'
open(R + 'public/img/logo.svg', 'w').write(hz)
open(R + 'public/img/logo-blanco.svg', 'w').write(hz)
vb, i = part(PD); open(R + 'public/img/simbolo.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{i}</svg>')
open(R + 'public/img/logo-legado.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{part(WD)[0]}">{part(WD)[1]}</svg>')
# iconos: placa sobre negro, cuadrado
subprocess.run(['rsvg-convert', '-w', '900', '-o', '/tmp/placa.png', R + 'public/img/simbolo.svg'], check=True)
pl = Image.open('/tmp/placa.png').convert('RGBA')
def icon(size, pad):
    c = Image.new('RGBA', (1024, 1024), (21, 22, 24, 255)); w = int(1024 * (1 - 2 * pad)); p = pl.resize((w, int(pl.height * w / pl.width)), Image.LANCZOS)
    c.alpha_composite(p, ((1024 - p.width) // 2, (1024 - p.height) // 2)); return c.resize((size, size), Image.LANCZOS)
icon(512, .1).save(R + 'public/icon-512.png'); icon(192, .1).save(R + 'public/icon-192.png'); icon(180, .1).save(R + 'public/apple-touch-icon.png')
icon(32, .03).save(R + 'public/favicon-32.png')
icon(256, .03).save(R + 'public/favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
print('ok')
