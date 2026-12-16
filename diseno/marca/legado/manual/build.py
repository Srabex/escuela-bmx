"""Manual de identidad Legado BMX Racing v1 -> manual.html -> Legado-BMX-Racing-Manual-de-identidad.pdf"""
import re, os
def svg(f, style=''):
    s = open(f).read(); s = re.sub(r'<rect x="-999"[^>]*/>', '', s)
    return s.replace('<svg ', f'<svg style="{style}" ', 1)
T = '../texto/combo/svg2/'; L = '../lbr/svg2/'
W_NEG = svg(T + 'legado-bmx-racing-negro-y-dorado.svg', 'width:100%')
W_BLA = svg(T + 'legado-bmx-racing-blanco-y-dorado-sobre-negro.svg', 'width:100%')
W_1N = svg(T + 'legado-bmx-racing-una-tinta.svg', 'width:100%')
W_1B = W_1N.replace('#151618', '#FFFFFF')
P_CL = svg(L + 'lbr-placa-detalle-clara-transparente.svg', 'width:100%')
P_OS = svg(L + 'lbr-placa-detalle-oscura-transparente.svg', 'width:100%')
P_1N = svg(L + 'lbr-placa-detalle-una-tinta-negra-transparente.svg', 'width:100%')
P_1B = svg(L + 'lbr-placa-detalle-una-tinta-blanca-transparente.svg', 'width:100%')
P_DO = svg(L + 'lbr-placa-detalle-dorada-transparente.svg', 'width:100%')
def lock_h(W, P): return f'<div style="display:flex;align-items:center;gap:4%"><div style="width:30%">{P}</div><div style="width:66%">{W}</div></div>'
def lock_v(W, P): return f'<div style="text-align:center"><div style="width:46%;margin:0 auto 6%">{P}</div><div style="width:92%;margin:0 auto">{W}</div></div>'
FOOT = '<div class="foot"><span>Legado BMX Racing</span><span>Manual de identidad v1 · Propuesta</span></div>'
CSS = open('../../combinado/manual-v4.html').read().split('<style>')[1].split('</style>')[0]
CSS += '''
.quote{font-family:"Barlow Condensed";font-style:italic;font-weight:900;font-size:30pt;line-height:1.05;text-transform:uppercase;color:#C9A35B;margin:14pt 0 18pt}
.yesno{display:grid;grid-template-columns:1fr 1fr;gap:12pt;margin-top:8pt}
.yesno div{border-radius:10px;padding:10pt 12pt;font-size:10.5pt}
.yes{background:#fff;border-left:5px solid #2E7D4F}.no{background:#fff;border-left:5px solid #C0392B}
.yesno b{font-family:"Barlow Condensed";font-style:italic;font-weight:800;text-transform:uppercase;font-size:13pt;display:block;margin-bottom:4pt}
.yesno ul{margin:0;padding-left:14pt}.yesno li{margin-bottom:3pt}
.tile svg{max-height:1.9in}
table.uso{width:100%;border-collapse:collapse;font-size:10.5pt;margin-top:8pt}
table.uso td{padding:7pt 8pt;border-bottom:1px solid #DAD5CB;vertical-align:top}
table.uso td:first-child{font-family:"Barlow Condensed";font-style:italic;font-weight:800;text-transform:uppercase;font-size:12.5pt;width:1.7in}
.note{font-size:9.5pt;color:#8a867d;margin-top:8pt}
'''
pages = []
pages.append(f'''<section class="pg dark">
  <div class="kick">Manual de identidad · Versión 1 · Diciembre 2026</div>
  <div style="margin:1.9in auto 0;width:78%">{lock_v(W_BLA, P_OS)}</div>
  <p class="soft" style="position:absolute;bottom:.9in;left:.8in">Escuela de BMX Racing · Chihuahua, México</p>
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">01 · Esencia</div>
  <h2>Por qué Legado</h2>
  <p>Un legado es lo que una generación le deja a la siguiente. Eso es esta escuela: corredores que han sentido la bici pasan lo que saben a los niños y jóvenes de Chihuahua, para que aprendan, se diviertan y quieran seguir.</p>
  <div class="quote">"Es un legado a nuestros hijos."</div>
  <div class="pill"><div class="n">1</div><div><b>Lo que heredamos</b><br>Técnica, disciplina y amor por el BMX, enseñados por corredores que entrenan lado a lado con cada alumno.</div></div>
  <div class="pill"><div class="n">2</div><div><b>Lo que construimos</b><br>Una comunidad donde el que sabe comparte. BMX para todos, compitan o no.</div></div>
  <div class="pill"><div class="n">3</div><div><b>Lo que dejamos</b><br>Los primeros alumnos son la primera generación del Legado. Cada uno, con el tiempo, también va a dejar el suyo.</div></div>
  <h3>Nuestro propósito</h3>
  <p>Que los niños aprendan BMX Race con método, se diviertan en cada entrenamiento y no se aburran: técnicas nuevas, retos distintos y entrenadores con tacto y paciencia.</p>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">02 · Voz</div>
  <h2>Cómo hablamos</h2>
  <p>Hablamos como un buen entrenador: cercano, claro y con energía. Motivamos sin presionar y presumimos con hechos, no con promesas.</p>
  <div class="pill"><div class="n">1</div><div><b>De equipo</b><br>Decimos "nosotros" y "nuestro equipo". Cada alumno es parte del Legado desde el primer día.</div></div>
  <div class="pill"><div class="n">2</div><div><b>Con energía</b><br>Frases cortas y directas, con ganas. Celebramos cada avance, no solo los podios.</div></div>
  <div class="pill"><div class="n">3</div><div><b>Con confianza para los papás</b><br>Claros con horarios, precios y seguridad. Los papás nos confían a sus hijos: siempre respondemos y cumplimos.</div></div>
  <div class="pill"><div class="n">4</div><div><b>Sin pelear con nadie</b><br>No decimos "la primera" ni "la única", y no hablamos de otras escuelas. Hablamos de lo nuestro: la metodología.</div></div>
  <div class="yesno">
    <div class="yes"><b>Así sí</b><ul><li>"¡Somos Legado!"</li><li>"Hoy Mateo bajó su tiempo en la partida. ¡Eso!"</li><li>"Entrenamos lado a lado con cada niño."</li><li>"Te esperamos el martes a las 6 en La Cantera."</li></ul></div>
    <div class="no"><b>Así no</b><ul><li>"La mejor escuela de BMX de México."</li><li>"Nosotros sí sabemos, no como otros."</li><li>"Garantizamos campeones."</li><li>Mensajes largos, fríos o sin datos claros.</li></ul></div>
  </div>
  <h3>Nuestro grito</h3>
  <div class="quote" style="margin:4pt 0">¡Somos Legado!</div>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">03 · Concepto del logo</div>
  <h2>Cada pieza tiene razón</h2>
  <div style="width:80%;margin:10pt auto 16pt">{W_NEG}</div>
  <div class="pill"><div class="n">1</div><div><b>La letra</b><br>Gruesa, angular e inclinada hacia adelante: fuerza, velocidad y ataque. Las esquinas recortadas recuerdan los cortes de una pista y le dan carácter de equipo de carreras.</div></div>
  <div class="pill"><div class="n">2</div><div><b>La línea de pista</b><br>Debajo de LEGADO corre el perfil de una pista de BMX con sus rollers. Es el camino que se recorre y que se hereda: el guiño a nuestro deporte.</div></div>
  <div class="pill"><div class="n">3</div><div><b>La placa LBR</b><br>La placa de número va al frente de toda bici de carrera. Ahí ponemos nuestras iniciales: Legado BMX Racing. Es la identidad del corredor.</div></div>
  <div class="pill"><div class="n">4</div><div><b>Negro, blanco y dorado</b><br>Negro y blanco para la fuerza y la claridad. Dorado para el oro del podio y el desierto de Chihuahua donde entrenamos.</div></div>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">04 · Logo principal</div>
  <h2>LEGADO · BMX Racing</h2>
  <p class="soft">Es la versión preferida: frente de jerseys y playeras, lonas, documentos, la página web y redes. Siempre con la línea de pista y "BMX Racing".</p>
  <div style="width:100%;margin:.8in 0 .5in">{W_NEG}</div>
  <div class="grid2"><div class="tile t-dark">{W_BLA}<div class="cap">Sobre fondo oscuro</div></div><div class="tile t-light">{W_NEG}<div class="cap">Sobre fondo claro</div></div></div>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg dark">
  <div class="kick">05 · Ícono</div>
  <h2>La placa LBR</h2>
  <p class="soft">Para espacios chicos o cuadrados: manga, gorra, casco, stickers, foto de perfil, favicon y placa de la bici. Sus pestañas, barrenos y acentos dorados la hacen una placa real de carrera.</p>
  <div style="width:62%;margin:.6in auto .5in">{P_OS}</div>
  <h3>La L nunca va sola</h3>
  <p class="soft">El ícono siempre es la placa completa con las tres letras. No se usa una L suelta ni las letras sin la placa en espacios chicos.</p>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">06 · Combinaciones</div>
  <h2>Juntos o separados</h2>
  <p class="soft">La placa y el logo se pueden usar juntos cuando hay espacio. Horizontal para lonas, encabezados y firmas; vertical para portadas, posts y espacios cuadrados.</p>
  <div class="grid2" style="margin-top:12pt">
    <div class="tile t-light" style="min-height:1.7in">{lock_h(W_NEG, P_CL)}<div class="cap">Horizontal · claro</div></div>
    <div class="tile t-dark" style="min-height:1.7in">{lock_h(W_BLA, P_OS)}<div class="cap">Horizontal · oscuro</div></div>
    <div class="tile t-light" style="min-height:3.2in"><div style="width:80%">{lock_v(W_NEG, P_CL)}</div><div class="cap">Vertical · claro</div></div>
    <div class="tile t-dark" style="min-height:3.2in"><div style="width:80%">{lock_v(W_BLA, P_OS)}</div><div class="cap">Vertical · oscuro</div></div>
  </div>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">07 · Versiones</div>
  <h2>Sobre cada fondo</h2>
  <div class="grid3" style="margin-top:12pt">
    <div class="tile t-light"><div style="width:85%">{P_CL}</div><div class="cap">Placa clara</div></div>
    <div class="tile t-dark"><div style="width:85%">{P_OS}</div><div class="cap">Placa oscura</div></div>
    <div class="tile t-dark"><div style="width:85%">{P_DO}</div><div class="cap">Placa dorada</div></div>
  </div>
  <h3>Una tinta</h3>
  <p class="soft">Para bordado de un color, vinil, sellos, grabado láser y serigrafía económica.</p>
  <div class="grid2">
    <div class="tile t-light"><div style="width:85%">{W_1N}</div><div class="cap">Logo · negro</div></div>
    <div class="tile t-dark"><div style="width:85%">{W_1B}</div><div class="cap">Logo · blanco</div></div>
    <div class="tile t-light"><div style="width:45%">{P_1N}</div><div class="cap">Placa · negro</div></div>
    <div class="tile t-dark"><div style="width:45%">{P_1B}</div><div class="cap">Placa · blanco</div></div>
  </div>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">08 · Paleta</div>
  <h2>Colores</h2>
  <div class="grid2" style="margin-top:12pt">
    <div class="sw" style="background:#151618;color:#F6F4EF"><b>Negro Legado</b>HEX #151618 · RGB 21 22 24<br>Principal: fondos, jerseys, letras.</div>
    <div class="sw" style="background:#fff;border:1px solid #DAD5CB"><b>Blanco</b>HEX #FFFFFF<br>Principal: letras sobre negro, jersey alterno.</div>
    <div class="sw" style="background:#C9A35B"><b>Dorado podio</b>HEX #C9A35B · RGB 201 163 91<br>Pantone 7407 C (aprox.) · Acento: línea de pista, bordes, detalles.</div>
    <div class="sw" style="background:#B8BCC2"><b>Plateado</b>HEX #B8BCC2 · RGB 184 188 194<br>Solo acento ocasional (medallas, detalles de jersey).</div>
  </div>
  <h3>Proporción</h3>
  <div style="display:flex;height:.45in;border-radius:8px;overflow:hidden;margin-top:6pt"><div style="flex:60;background:#151618"></div><div style="flex:25;background:#fff;border:1px solid #DAD5CB"></div><div style="flex:12;background:#C9A35B"></div><div style="flex:3;background:#B8BCC2"></div></div>
  <p class="soft" style="margin-top:8pt">Mucho negro, blanco para respirar y el dorado como acento. Si todo es dorado, deja de verse especial. El verde ya no es parte de la marca.</p>
  <p class="note">Para metálico en impresión o bordado: dorado Pantone 871 C (opcional, pedir muestra al proveedor).</p>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">09 · Letras</div>
  <h2>Tipografía</h2>
  <p>La letra de LEGADO es parte del logo: está dibujada y no se escribe con el teclado. Para todo lo demás usamos la familia Barlow (gratuita, de Google Fonts).</p>
  <div style="margin:16pt 0"><div style="font:900 italic 46pt 'Barlow Condensed';text-transform:uppercase;line-height:1">Barlow Condensed</div><p class="soft">Títulos, números, nombres en jerseys, avisos. Black o ExtraBold, itálica y en mayúsculas.</p></div>
  <div style="margin:16pt 0"><div style="font:600 30pt Barlow;line-height:1.1">Barlow</div><p class="soft">Textos, mensajes, documentos y la página. Regular para leer, SemiBold para resaltar.</p></div>
  <div style="font:900 italic 72pt 'Barlow Condensed';color:#C9A35B;line-height:1">74</div>
  <p class="soft">Números de corredor: Barlow Condensed Black itálica, en dorado o blanco.</p>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">10 · Reglas</div>
  <h2>Que respire</h2>
  <p class="soft">Deja alrededor del logo un espacio libre al menos del alto de la letra L. Tamaño mínimo: logo principal 3 cm de ancho; placa LBR 1.5 cm.</p>
  <div class="clear" style="margin:10pt 0 18pt">{W_BLA}</div>
  <h2 style="font-size:26pt">Así no</h2>
  <div class="grid3">
    <div class="tile t-light bad" style="min-height:1.6in"><div style="width:90%;transform:scaleX(.65)">{W_NEG}</div><div class="cap">No estirar ni aplastar</div></div>
    <div class="tile t-light bad" style="min-height:1.6in"><div style="width:90%;filter:hue-rotate(90deg) saturate(3)">{W_NEG}</div><div class="cap">No cambiar colores (ni verde)</div></div>
    <div class="tile t-light bad" style="min-height:1.6in"><div style="width:90%;filter:drop-shadow(6px 6px 3px #C0392B)">{W_NEG}</div><div class="cap">Sin sombras ni efectos</div></div>
    <div class="tile t-light bad" style="min-height:1.6in"><div style="font:900 30pt Barlow;letter-spacing:2px">LEGADO</div><div class="cap">No escribirlo con otra letra</div></div>
    <div class="tile t-light bad" style="min-height:1.6in"><div style="font:900 italic 64pt 'Barlow Condensed'">L</div><div class="cap">No usar la L sola</div></div>
    <div class="tile bad" style="min-height:1.6in;background:linear-gradient(135deg,#e9c46a,#e76f51,#2a9d8f)"><div style="width:90%">{W_NEG}</div><div class="cap">No sobre fondos de muchos colores</div></div>
  </div>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg dark">
  <div class="kick">11 · Aplicaciones</div>
  <h2>Uniforme de carrera</h2>
  <div class="mk" style="margin-top:10pt"><img src="img/jerseys.jpg"><div class="cap"><b>Jersey principal negro y alterno blanco</b> · LEGADO al frente, placa LBR en mangas, apellido y número en la espalda.</div></div>
  <div class="mk" style="margin-top:12pt"><img src="img/casual.jpg"><div class="cap"><b>Playera, sudadera y gorra</b> · Para alumnos, familias y equipo.</div></div>
  <p class="note">Imágenes de referencia hechas con IA. Los diseños finales se ajustan con el proveedor usando los archivos oficiales.</p>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg">
  <div class="kick">12 · Uso diario</div>
  <h2>Dónde va cada cosa</h2>
  <table class="uso">
    <tr><td>Jersey · frente</td><td>Logo principal LEGADO con línea de pista y BMX Racing.</td></tr>
    <tr><td>Jersey · espalda</td><td>Apellido del corredor y número grande (Barlow Condensed Black). Solo logos de patrocinadores aprobados.</td></tr>
    <tr><td>Mangas · gorra · casco</td><td>Placa LBR.</td></tr>
    <tr><td>Placa de la bici</td><td>Número del corredor; la placa LBR o "LEGADO" chico arriba.</td></tr>
    <tr><td>Redes sociales</td><td>Foto de perfil: placa LBR. Portadas y posts: logo principal sobre negro.</td></tr>
    <tr><td>Página y documentos</td><td>Logo horizontal arriba, textos en Barlow, mucho blanco y negro, dorado de acento.</td></tr>
    <tr><td>WhatsApp</td><td>Mensajes cortos, con datos claros (día, hora, lugar) y la voz del equipo.</td></tr>
  </table>
  <h3>Antes de imprimir</h3>
  <p class="soft">Usa siempre los archivos oficiales (SVG, PDF o PNG), nunca una captura de pantalla. El registro de la marca ante el IMPI está en trámite: no se manda a producción en grande hasta tener la confirmación del gestor.</p>
  {FOOT}
</section>''')
pages.append(f'''<section class="pg dark">
  <div style="margin:2.6in auto 0;width:60%">{P_OS}</div>
  <div class="quote" style="text-align:center;margin-top:.6in">¡Somos Legado!</div>
  <p class="soft" style="text-align:center;max-width:none">Escuela de BMX Racing · Chihuahua, México</p>
</section>''')
html = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Legado BMX Racing · Manual de identidad v1</title><style>{CSS}</style></head><body>' + '\n'.join(pages) + '</body></html>'
open('manual.html', 'w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.goto('file://' + os.path.abspath('manual.html')); pg.wait_for_timeout(800)
    pg.pdf(path='Legado-BMX-Racing-Manual-de-identidad.pdf', width='8.5in', height='11in', print_background=True)
    b.close()
print('ok', len(pages))
