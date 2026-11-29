# Genera los SVG/PNG de las variantes de color a partir de trazos.json
import json, os
P = {int(k): v for k, v in json.load(open('trazos.json')).items()}
NEG='#151618'; HUE='#F6F4EF'; BLA='#F6F6F6'; PLA='#B8BCC2'; PLO='#7C8088'; ROJ='#E1251B'; TIE='#C47A3E'
VER='#007A4D'; RMX='#CE1126'; WHT='#FFFFFF'
CORTES = [285, 335, 410]  # separaciones entre rayas (y)

def svg(c, fondo, vista='60 190 1440 560', solo_icono=False, transparente=False):
    rayas = c['rayas']
    if isinstance(rayas, str): rayas = [rayas] * 4
    ys = [0] + CORTES + [2000]
    bandas = ''.join(f'<rect x="0" y="{ys[i]}" width="2000" height="{ys[i+1]-ys[i]}" fill="{rayas[i]}"/>' for i in range(4))
    cuerpo = f'''<defs><clipPath id="r"><path d="{P[2]}" fill-rule="evenodd"/></clipPath></defs>
<g clip-path="url(#r)">{bandas}</g>
<path d="{P[1]}" fill="{c['C']}" fill-rule="evenodd"/>'''
    if not solo_icono:
        cuerpo += f'''<path d="{P[3]}" fill="{c['nombre']}" fill-rule="evenodd"/>
<path d="{P[4]}" fill="{c['bmx']}" fill-rule="evenodd"/>
<path d="{P[5]}" fill="{c['lin'][0]}"/><path d="{P[6]}" fill="{c['lin'][1]}"/>'''
    x, y, w, h = map(float, vista.split())
    bg = '' if transparente else f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fondo}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vista}" width="{w:.0f}" height="{h:.0f}">{bg}{cuerpo}</svg>'

V = {
 '1-mexico':        (dict(C=PLA, rayas=[VER, VER, WHT, RMX], nombre=BLA, bmx=BLA, lin=[VER, RMX]), NEG),
 '2-marca':         (dict(C=PLA, rayas=[ROJ, TIE, ROJ, TIE], nombre=BLA, bmx=PLA, lin=[ROJ, ROJ]), NEG),
 '3-plata-rojo':    (dict(C=PLA, rayas=ROJ, nombre=BLA, bmx=PLA, lin=[ROJ, ROJ]), NEG),
 '1-mexico-claro':  (dict(C=PLO, rayas=[VER, VER, PLO, RMX], nombre=NEG, bmx=NEG, lin=[VER, RMX]), HUE),
 '2-marca-claro':   (dict(C=PLO, rayas=[ROJ, TIE, ROJ, TIE], nombre=NEG, bmx=PLO, lin=[ROJ, ROJ]), HUE),
 '3-plata-rojo-claro': (dict(C=PLO, rayas=ROJ, nombre=NEG, bmx=PLO, lin=[ROJ, ROJ]), HUE),
 'una-tinta-blanco': (dict(C=WHT, rayas=WHT, nombre=WHT, bmx=WHT, lin=[WHT, WHT]), NEG),
 'una-tinta-negro':  (dict(C=NEG, rayas=NEG, nombre=NEG, bmx=NEG, lin=[NEG, NEG]), WHT),
}
os.makedirs('svg', exist_ok=True)
for k, (c, f) in V.items():
    open(f'svg/{k}.svg', 'w').write(svg(c, f))
    open(f'svg/{k}-transparente.svg', 'w').write(svg(c, f, transparente=True))
ICON = '75 -224 1160 1160'
for k in ['1-mexico', '2-marca', '3-plata-rojo', 'una-tinta-blanco']:
    c, f = V[k]
    open(f'svg/icono-{k}.svg', 'w').write(svg(c, f, vista=ICON, solo_icono=True))
print(len(os.listdir('svg')))

# ---- Piezas para la página y favicon (29 nov 2026: principal = 3-plata-rojo, edición México = 1) ----
SIMB = '90 205 1140 300'
for k in ['3-plata-rojo', '1-mexico', 'una-tinta-blanco', '3-plata-rojo-claro', 'una-tinta-negro', '1-mexico-claro']:
    c, f = V[k]
    open(f'svg/simbolo-{k}.svg', 'w').write(svg(c, f, vista=SIMB, solo_icono=True, transparente=True))
# C sola (sin rayas) para favicon chico
c, f = V['3-plata-rojo']
s = svg(dict(c, rayas=NEG), f, vista='470 -12 760 760', solo_icono=True)
open('svg/c-sola.svg', 'w').write(s)
