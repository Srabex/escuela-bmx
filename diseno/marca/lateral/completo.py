import json
P={int(k):v for k,v in json.load(open('../logo-final/trazos.json')).items()}
VER='#00A859'; ROJ='#E1251B'
def word(x,y,w,c):
    h=w*235/1420
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h:.0f}" viewBox="70 490 1420 235"><path d="{P[3]}" fill="{c}" fill-rule="evenodd"/><path d="{P[4]}" fill="{c}" fill-rule="evenodd"/><path d="{P[5]}" fill="{VER}"/><path d="{P[6]}" fill="{ROJ}"/></svg>'
def inner(f): s=open(f).read(); return s[s.index('>')+1:s.rindex('</svg>')]
for nom,bg,fg in [('color','#151618','#F6F6F6'),('color-claro','#FFFFFF','#151618')]:
    body=inner(f'svg/icono-{nom}.svg')
    open(f'svg/logo-vertical-{nom}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800"><rect width="800" height="800" fill="{bg}"/><svg x="150" y="30" width="500" height="500" viewBox="0 0 400 400">{body}</svg>{word(80,550,640,fg)}</svg>')
    open(f'svg/logo-horizontal-{nom}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 400" width="1400" height="400"><rect width="1400" height="400" fill="{bg}"/><svg x="10" y="0" width="400" height="400" viewBox="0 0 400 400">{body}</svg>{word(430,130,930,fg)}</svg>')
