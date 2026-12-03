exec(open('iconos.py').read().split('ic={}')[0])
VER='#00A859'; ROJ2='#E1251B'
def plate_path(cx,cy,w,h):
    s=lambda x,y:(cx+(x-200)*w/240, cy+(y-205)*h/262)
    pts=[(80,110),(200,70),(320,110),(305,300),(300,330),(270,332),(130,332),(100,330),(95,300)]
    p=[s(*q) for q in pts]
    f=lambda q:f'{q[0]:.1f} {q[1]:.1f}'
    return f'M{f(p[0])} Q{f(p[1])} {f(p[2])} L{f(p[3])} Q{f(p[4])} {f(p[5])} L{f(p[6])} Q{f(p[7])} {f(p[8])} Z'
def bici(fondo=NEG):
    pp=plate_path(200,150,170,150)
    return wrap(f'''
<rect x="184" y="228" width="32" height="160" rx="16" fill="#3A3D43"/><rect x="190" y="236" width="20" height="144" rx="10" fill="{PLA}"/>
<path d="M176 180 L184 320 M224 180 L216 320" stroke="{PLA}" stroke-width="12" stroke-linecap="round"/>
<path d="M188 190 L100 72 M212 190 L300 72 M128 112 H272" stroke="{PLA}" stroke-width="13" stroke-linecap="round" fill="none"/>
<path d="M100 72 L46 64" stroke="{VER}" stroke-width="24" stroke-linecap="round"/>
<path d="M300 72 L354 64" stroke="{ROJ2}" stroke-width="24" stroke-linecap="round"/>
<g transform="translate(200 150) skewX(-8) translate(-200 -150)">
<clipPath id="pl"><path d="{pp}"/></clipPath>
<path d="{pp}" fill="{BLA}"/>
<g clip-path="url(#pl)"><rect x="100" y="60" width="67" height="40" fill="{VER}"/><rect x="233" y="60" width="67" height="40" fill="{ROJ2}"/></g>
<path d="{arc_ring(203,162,48,27,42,318)}" fill="{NEG}"/></g>''',bg=fondo)
open('svg/G-bici-frente.svg','w').write(bici())
