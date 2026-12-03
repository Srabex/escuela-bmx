ORO='#C9A35B'; NEG='#151618'; BLA='#FFFFFF'
BODY='M150 62 Q250 92 350 62 L432 92 L496 330 L452 348 L380 176 L386 500 Q250 516 114 500 L120 176 L48 348 L4 330 L68 92 Z'
LSL='M68 92 L150 62 L182 70 L120 176 L48 348 L4 330 Z'
RSL='M432 92 L350 62 L318 70 L380 176 L452 348 L496 330 Z'
def jersey(acc,lado,logo='../transp/vertical-dos-tintas.svg'):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 500 520" width="500" height="520">',
       f'<defs><clipPath id="b"><path d="{BODY}"/></clipPath></defs>',
       f'<path d="{BODY}" fill="{NEG}"/>','<g clip-path="url(#b)">',
       f'<path d="{LSL}" fill="{acc}"/><path d="{RSL}" fill="{acc}"/>',
       # franja dorada en la manga
       f'<path d="M96 120 L30 300 L44 306 L110 126 Z" fill="{ORO}"/><path d="M404 120 L470 300 L456 306 L390 126 Z" fill="{ORO}"/>',
       # puños
       f'<path d="M4 330 L48 348 L44 360 L0 342 Z" fill="{ORO}"/><path d="M496 330 L452 348 L456 360 L500 342 Z" fill="{ORO}"/>',
       # costados
       f'<path d="M120 176 L136 176 L132 510 L112 510 Z" fill="{acc}"/><path d="M380 176 L364 176 L368 510 L388 510 Z" fill="{acc}"/>',
       f'<path d="M136 176 L141 176 L138 510 L132 510 Z" fill="{ORO}"/><path d="M364 176 L359 176 L362 510 L368 510 Z" fill="{ORO}"/>',
       # costuras raglan doradas
       f'<path d="M182 70 L120 176" stroke="{ORO}" stroke-width="4"/><path d="M318 70 L380 176" stroke="{ORO}" stroke-width="4"/>',
       # bajo con detalle
       f'<path d="M114 470 Q250 486 386 470 L386 520 L114 520 Z" fill="{acc}"/><path d="M114 466 Q250 482 386 466 L386 472 Q250 488 114 472 Z" fill="{ORO}"/>',
       '</g>']
    if lado=='frente':
        o.append(f'<path d="M150 62 Q250 92 350 62 L346 54 Q250 82 154 54 Z" fill="{ORO}"/>')
        o.append(f'<path d="M206 76 L250 118 L294 76" fill="none" stroke="{ORO}" stroke-width="8" stroke-linejoin="round"/>')
        o.append(f'<image href="{logo}" x="180" y="150" width="140" height="140"/>')
    else:
        o.append(f'<path d="M150 62 Q250 92 350 62 Q250 76 150 62 Z" fill="{NEG}"/>')
        o.append(f'<path d="M150 62 Q250 76 350 62 L346 54 Q250 68 154 54 Z" fill="{ORO}"/>')
        o.append(f'<text x="250" y="190" text-anchor="middle" font-family="Barlow Condensed" font-weight="900" font-style="italic" font-size="44" fill="{BLA}" stroke="{ORO}" stroke-width="2" paint-order="stroke">NOMBRE</text>')
        o.append(f'<text x="250" y="380" text-anchor="middle" font-family="Barlow Condensed" font-weight="900" font-style="italic" font-size="190" fill="{BLA}" stroke="{acc}" stroke-width="6" paint-order="stroke">7</text>')
        o.append(f'<text x="250" y="440" text-anchor="middle" font-family="Anton" font-size="22" letter-spacing="4" fill="{ORO}" transform="skewX(-10) translate(77 0)">CENTAUROS</text>')
    o.append('</svg>'); return ''.join(o)
for nom,acc in [('rosa','#E4007C'),('lila','#A77BCA')]:
    for lado in ('frente','espalda'):
        open(f'jersey-{nom}-{lado}.svg','w').write(jersey(acc,lado))
