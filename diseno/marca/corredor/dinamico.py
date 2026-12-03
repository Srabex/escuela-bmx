exec(open('completo.py').read().split('for nom,ic')[0])
def dyn(ic,bg,fg):
    body=inner(f'svg/{ic}.svg').replace(f'<rect width="400" height="400" fill="{bg}"/>','')
    return f'''<svg x="0" y="0" width="400" height="400" viewBox="0 0 400 400">
<path d="M18 394 Q230 392 392 318" fill="none" stroke="{fg}" stroke-width="12" stroke-linecap="round"/>
<path d="M330 120 L392 92 M338 160 L396 136 M334 200 L384 182" stroke-linecap="round" stroke-width="11" fill="none" stroke="{fg}"/>
<path d="M330 120 L392 92" stroke="{VER}" stroke-width="11" stroke-linecap="round"/><path d="M334 200 L384 182" stroke="{ROJ}" stroke-width="11" stroke-linecap="round"/>
<g transform="translate(200 196) rotate(-9) scale(.84) translate(-200 -210)">{body}</g></svg>'''
for nom,ic,bg,fg in [('color','icono-color','#151618','#F6F6F6'),('color-claro','icono-color-claro','#FFFFFF','#151618')]:
    d=dyn(ic,bg,fg)
    open(f'svg/dinamico-icono-{nom}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400"><rect width="400" height="400" fill="{bg}"/>{d}</svg>')
    open(f'svg/dinamico-vertical-{nom}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800"><rect width="800" height="800" fill="{bg}"/><svg x="150" y="20" width="500" height="500" viewBox="0 0 400 400">{d}</svg>{word(80,540,640,fg)}</svg>')
