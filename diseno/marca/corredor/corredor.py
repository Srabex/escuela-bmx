# Ícono "corredor de frente": silueta plana a una tinta + acentos tricolor (3 dic 2026)
import os
VER='#00A859'; ROJ='#E1251B'
def plate(cx,cy,w,h):
    s=lambda x,y:f'{cx+(x-200)*w/240:.1f} {cy+(y-205)*h/262:.1f}'
    return f'M{s(80,110)} Q{s(200,72)} {s(320,110)} L{s(305,300)} Q{s(300,332)} {s(270,332)} L{s(130,332)} Q{s(100,332)} {s(95,300)} Z'
def C(cx,cy,R,r,a0=42,a1=318):
    import math
    p=[]
    for i in range(61):
        a=math.radians(a0+(a1-a0)*i/60); p.append((cx+R*math.cos(a),cy-R*math.sin(a)))
    for i in range(61):
        a=math.radians(a1-(a1-a0)*i/60); p.append((cx+r*math.cos(a),cy-r*math.sin(a)))
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+'Z'
def icono(fg='#FFFFFF', bg='#151618', color=True, conbg=True):
    g = VER if color else fg; r = ROJ if color else fg
    K=f'stroke="{bg}" stroke-linejoin="round"'
    dome='M134 128 C134 46 266 46 266 128 C266 150 258 168 246 180 L222 210 Q200 222 178 210 L154 180 C142 168 134 150 134 128 Z'
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
{'<rect width="400" height="400" fill="'+bg+'"/>' if conbg else ''}
<defs><clipPath id="dome"><path d="{dome}"/></clipPath></defs>
<path d="M124 206 L64 252 L96 300" fill="none" stroke="{fg}" stroke-width="32" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M276 206 L336 252 L304 300" fill="none" stroke="{fg}" stroke-width="32" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M146 184 L254 184 C282 188 300 198 304 212 L262 346 L138 346 L96 212 C100 198 118 188 146 184 Z" fill="{fg}" {K} stroke-width="8"/>
<path d="M64 297 L104 297 L140 314 L260 314 L296 297 L336 297" fill="none" stroke="{bg}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M64 297 L104 297 L140 314 L260 314 L296 297 L336 297" fill="none" stroke="{fg}" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>
<rect x="24" y="286" width="62" height="22" rx="11" fill="{g}" {K} stroke-width="5"/>
<rect x="314" y="286" width="62" height="22" rx="11" fill="{r}" {K} stroke-width="5"/>
<circle cx="96" cy="297" r="21" fill="{fg}" {K} stroke-width="6"/>
<circle cx="304" cy="297" r="21" fill="{fg}" {K} stroke-width="6"/>
<path d="{dome}" fill="{fg}" {K} stroke-width="9"/>
<g clip-path="url(#dome)"><rect x="181" y="40" width="12" height="60" fill="{g}"/><rect x="193" y="40" width="14" height="60" fill="{fg}"/><rect x="207" y="40" width="12" height="60" fill="{r}"/></g>
<path d="M124 104 Q200 76 276 104 L270 116 Q200 94 130 116 Z" fill="{fg}" {K} stroke-width="6"/>
<path d="M150 124 Q200 114 250 124 Q254 138 246 150 Q200 160 154 150 Q146 138 150 124 Z" fill="{bg}"/>
<path d="M190 176 L210 176 L206 190 L194 190 Z" fill="{bg}"/>
<path d="{plate(200,338,128,108)}" fill="{fg}" {K} stroke-width="8"/>
<path d="{C(203,340,35,19)}" fill="{bg}" transform="translate(200 340) skewX(-12) translate(-200 -340)"/>
</svg>'''
    return s
os.makedirs('svg',exist_ok=True)
open('svg/icono-color.svg','w').write(icono())
open('svg/icono-blanco.svg','w').write(icono(color=False))
open('svg/icono-negro.svg','w').write(icono(fg='#151618',bg='#FFFFFF',color=False))
open('svg/icono-color-claro.svg','w').write(icono(fg='#151618',bg='#FFFFFF'))
