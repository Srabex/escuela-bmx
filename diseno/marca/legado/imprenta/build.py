"""Kit de imprenta Legado BMX Racing (sudaderas): vectores PDF/EPS/SVG, PNG 300 dpi y guia."""
import re, os, subprocess, shutil
NE, DO, BL = '#151618', '#C9A35B', '#FFFFFF'
def clean(f):
    s = open(f).read(); return re.sub(r'<rect x="-999"[^>]*/>', '', s)
def tight(s):  # viewBox ya viene ajustado
    return s
W = clean('../texto/combo/svg2/legado-bmx-racing-negro-y-dorado.svg')      # letras NE, linea DO, BMX NE
P1 = clean('../lbr/svg2/lbr-placa-detalle-una-tinta-negra-transparente.svg')
PC = clean('../lbr/svg2/lbr-placa-detalle-clara-transparente.svg')
PO = clean('../lbr/svg2/lbr-placa-detalle-oscura-transparente.svg')
def recolor(s, m):
    for a, b in m.items(): s = s.replace(a, b)
    return s
V = {
 'Legado-logo-fondo-oscuro': recolor(W, {NE: BL}),
 'Legado-logo-fondo-claro': W,
 'Legado-logo-1-tinta-blanco': recolor(W, {NE: BL, DO: BL}),
 'Legado-logo-1-tinta-negro': recolor(W, {DO: NE}),
 'Legado-logo-1-tinta-dorado': recolor(W, {NE: DO}),
 'Legado-LBR-placa-fondo-oscuro': PO,
 'Legado-LBR-placa-fondo-claro': PC,
 'Legado-LBR-placa-1-tinta-blanco': recolor(P1, {NE: BL}),
 'Legado-LBR-placa-1-tinta-negro': P1,
 'Legado-LBR-placa-1-tinta-dorado': recolor(P1, {NE: DO}),
}
R = 'Legado-BMX-Racing-Sudaderas-Imprenta'
shutil.rmtree(R, ignore_errors=True)
VD, PD, RD = f'{R}/01 Vector (PDF, EPS, SVG)', f'{R}/02 PNG 300 dpi transparente', f'{R}/03 Referencias'
for d in (VD, PD, RD): os.makedirs(d)
for n, s in V.items():
    f = f'{VD}/{n}.svg'; open(f, 'w').write(s)
    for fmt in ('pdf', 'eps'): subprocess.run(['rsvg-convert', '-f', fmt, '-o', f'{VD}/{n}.{fmt}', f], check=True)
    subprocess.run(['rsvg-convert', '-f', 'png', '-w', '3543', '-o', f'{PD}/{n}.png', f], check=True)  # 30 cm a 300 dpi
shutil.copy('../manual/img/casual.jpg', f'{RD}/Referencia-sudadera-playera-gorra.jpg')
shutil.copy('../lbr/Legado-sistema-de-marca.png', f'{RD}/Legado-sistema-de-marca.png')
shutil.copy('../manual/Legado-BMX-Racing-Manual-de-identidad.pdf', f'{RD}/Legado-BMX-Racing-Manual-de-identidad.pdf')
# guia
LOGO_O = V['Legado-logo-fondo-oscuro'].replace('<svg ', '<svg style="width:100%" ', 1)
PLACA_O = PO.replace('<svg ', '<svg style="width:100%" ', 1)
hood = f'''<svg viewBox="0 0 600 620" style="width:100%"><path d="M200,70 Q300,20 400,70 L440,95 L560,170 L590,470 L520,480 L495,260 L470,600 L130,600 L105,260 L80,480 L10,470 L40,170 L160,95Z" fill="#1b1c1f"/>
<path d="M200,70 Q300,0 400,70 Q380,160 300,170 Q220,160 200,70Z" fill="#111"/><path d="M215,430 L385,430 L400,520 L200,520Z" fill="#141518"/>
<line x1="285" y1="160" x2="282" y2="250" stroke="#ccc" stroke-width="3"/><line x1="315" y1="160" x2="318" y2="250" stroke="#ccc" stroke-width="3"/>
<svg x="190" y="235" width="220" height="90" viewBox="{re.search(r'viewBox="([^"]+)"', V['Legado-logo-fondo-oscuro']).group(1)}">{V['Legado-logo-fondo-oscuro'].split('>',1)[1].rsplit('</svg>',1)[0]}</svg>
<g transform="rotate(8 538 300)"><svg x="510" y="282" width="52" height="36" viewBox="{re.search(r'viewBox="([^"]+)"', PO).group(1)}">{PO.split('>',1)[1].rsplit('</svg>',1)[0]}</svg></g>
<g stroke="#C9A35B" stroke-width="1.5" fill="none" stroke-dasharray="4 3"><line x1="190" y1="340" x2="410" y2="340"/><line x1="300" y1="175" x2="300" y2="232"/></g>
<text x="300" y="358" text-anchor="middle" fill="#C9A35B" font-family="Barlow" font-size="15" font-weight="700">26–28 cm (adulto) · 20–22 cm (niño)</text>
<text x="308" y="208" fill="#C9A35B" font-family="Barlow" font-size="14" font-weight="700">8–9 cm</text>
<text x="505" y="345" fill="#C9A35B" font-family="Barlow" font-size="14" font-weight="700">Manga izq.</text><text x="505" y="362" fill="#C9A35B" font-family="Barlow" font-size="14" font-weight="700">7–8 cm</text></svg>'''
html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@page{{size:Letter;margin:0}} body{{margin:0;font-family:Barlow,sans-serif;color:#151618;font-size:11pt;line-height:1.45}}
.pg{{width:8.5in;height:11in;padding:.6in .75in;box-sizing:border-box;page-break-after:always;position:relative;background:#F6F4EF}}
h1{{font:900 italic 30pt "Barlow Condensed";text-transform:uppercase;margin:0 0 4pt}} h2{{font:900 italic 18pt "Barlow Condensed";text-transform:uppercase;margin:14pt 0 6pt}}
.k{{font:800 italic 12pt "Barlow Condensed";text-transform:uppercase;color:#A8853F;margin-bottom:6pt}}
table{{width:100%;border-collapse:collapse;font-size:10.5pt}} td,th{{padding:6pt 7pt;border-bottom:1px solid #DAD5CB;text-align:left;vertical-align:top}} th{{background:#151618;color:#fff;font-weight:700}}
.box{{background:#151618;border-radius:10px;padding:14pt}} .two{{display:grid;grid-template-columns:1.15fr 1fr;gap:16pt;align-items:start}}
.sw{{display:inline-block;width:14pt;height:14pt;border-radius:3px;vertical-align:-3pt;margin-right:5pt;border:1px solid #bbb}}
.warn{{border-left:4px solid #C9A35B;background:#fff;padding:8pt 10pt;font-size:10pt;margin-top:10pt}} ul{{margin:4pt 0;padding-left:16pt}}</style></head><body>
<section class="pg"><div class="k">Guía para imprenta · Sudaderas</div><h1>Legado BMX Racing</h1>
<p>Sudadera negra con capucha. Logo al frente y placa LBR en la manga izquierda. Usar siempre los archivos de la carpeta 01 (vector) o 02 (PNG 300 dpi), nunca capturas de pantalla.</p>
<div class="two"><div class="box" style="background:#DCD8D0">{hood}</div><div>
<h2>Frente (pecho)</h2><ul><li>Archivo: <b>Legado-logo-fondo-oscuro</b></li><li>Ancho: 26–28 cm adulto · 20–22 cm niño</li><li>Centrado; parte de arriba a 8–9 cm del cuello</li><li>Colores: blanco + dorado</li></ul>
<h2>Manga izquierda</h2><ul><li>Archivo: <b>Legado-LBR-placa-fondo-oscuro</b></li><li>Ancho: 7–8 cm</li><li>A 8–10 cm debajo de la costura del hombro</li></ul>
<h2>Bordado</h2><ul><li>Frente: 2 hilos (blanco y dorado) o 1 tinta blanco</li><li>Manga: <b>placa 1 tinta blanco</b> (los barrenos y acentos chicos no salen bien bordados a 7 cm)</li></ul></div></div>
<h2>Colores</h2><table><tr><th>Color</th><th>HEX</th><th>Pantone (aprox.)</th><th>Uso</th></tr>
<tr><td><span class="sw" style="background:#fff"></span>Blanco</td><td>#FFFFFF</td><td>—</td><td>Letras LEGADO y BMX RACING, borde de placa</td></tr>
<tr><td><span class="sw" style="background:#C9A35B"></span>Dorado</td><td>#C9A35B</td><td>7407 C · metálico opcional 871 C</td><td>Línea de pista y acentos de la placa</td></tr>
<tr><td><span class="sw" style="background:#151618"></span>Negro</td><td>#151618</td><td>Black 6 C</td><td>Color de la prenda / fondo de la placa</td></tr></table>
<div class="warn"><b>Pedir prueba antes de producir todo:</b> una sudadera muestra para revisar el tono del dorado y que la línea de pista se vea completa.</div></section>
<section class="pg"><div class="k">Contenido del paquete</div><h1>Archivos</h1>
<table><tr><th>Archivo</th><th>Para qué</th></tr>
<tr><td>Legado-logo-fondo-oscuro</td><td>Prendas negras u oscuras (principal)</td></tr><tr><td>Legado-logo-fondo-claro</td><td>Prendas blancas o claras</td></tr>
<tr><td>Legado-logo-1-tinta-blanco / negro / dorado</td><td>Bordado o serigrafía de un color, vinil</td></tr>
<tr><td>Legado-LBR-placa-fondo-oscuro / claro</td><td>Manga, gorra, casco, stickers</td></tr><tr><td>Legado-LBR-placa-1-tinta-blanco / negro / dorado</td><td>Bordado chico, sellos, vinil</td></tr></table>
<p style="margin-top:10pt">Cada diseño viene en <b>PDF, EPS y SVG</b> (vector, se puede agrandar sin perder calidad) y en <b>PNG transparente</b> de 3543 px de ancho (30 cm a 300 dpi). La carpeta 03 trae una referencia visual y el manual de identidad.</p>
<div class="box" style="margin-top:14pt;text-align:center"><div style="width:70%;margin:0 auto 14pt">{LOGO_O.replace('style="width:100%"','style="width:100%"')}</div><div style="width:28%;margin:0 auto">{PLACA_O}</div></div>
<p style="margin-top:12pt;font-size:10pt;color:#666">Dudas: Sebastián Abramowicz · Asesor Sebas</p></section></body></html>'''
open('guia.html', 'w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + os.path.abspath('guia.html')); pg.wait_for_timeout(600)
    pg.pdf(path=f'{R}/LEEME - Guia para imprenta.pdf', width='8.5in', height='11in', print_background=True); b.close()
if os.path.exists(R + '.zip'): os.remove(R + '.zip')
subprocess.run(['zip', '-qr', R + '.zip', R], check=True)
print('ok')
