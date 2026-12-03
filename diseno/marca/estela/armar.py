import json
P=json.load(open('capas.json'))
VER='#00A859'; ROJ='#E1251B'
wheels=[(332,728,112),(770,722,112)]
def icono(bg,fg,red=ROJ,green=VER,conbg=True,vb='120 170 790 700'):
    w=''.join(f'<circle cx="{x}" cy="{y}" r="{r-6}" fill="none" stroke="{fg}" stroke-width="15"/>' for x,y,r in wheels)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">'+(f'<rect x="0" y="0" width="1024" height="1024" fill="{bg}"/>' if conbg else '')+
      w+f'<path d="{P["white"]}" fill="{fg}" fill-rule="evenodd"/><path d="{P["red"]}" fill="{red}" fill-rule="evenodd"/><path d="{P["green"]}" fill="{green}" fill-rule="evenodd"/></svg>')
import os; os.makedirs('svg',exist_ok=True)
open('svg/icono-color.svg','w').write(icono('#151618','#FFFFFF'))
open('svg/icono-color-claro.svg','w').write(icono('#FFFFFF','#151618'))
open('svg/icono-blanco.svg','w').write(icono('#151618','#FFFFFF','#FFFFFF','#FFFFFF'))
open('svg/icono-negro.svg','w').write(icono('#FFFFFF','#151618','#151618','#151618'))
