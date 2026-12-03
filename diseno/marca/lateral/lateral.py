import math
VER='#00A859'; ROJ='#E1251B'
def C(cx,cy,R,r,a0=40,a1=320):
    def p(a,rr): t=math.radians(a); return cx+rr*math.cos(t), cy-rr*math.sin(t)
    x0,y0=p(a0,R);x1,y1=p(a1,R);x2,y2=p(a1,r);x3,y3=p(a0,r)
    return f'M{x0:.1f} {y0:.1f} A{R} {R} 0 1 0 {x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f} A{r} {r} 0 1 1 {x3:.1f} {y3:.1f} Z'
def L(pts,w,c,cap='round'):
    return f'<path d="M'+' L'.join(f'{x} {y}' for x,y in pts)+f'" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>'
def LK(pts,w,fg,bg,k=8): return L(pts,w+2*k,bg)+L(pts,w,fg)
def icono(fg,bg,color=True,conbg=True,lineas=True):
    g=VER if color else fg; r=ROJ if color else fg
    o=[]
    if conbg: o.append(f'<rect width="400" height="400" fill="{bg}"/>')
    if lineas:
        o.append(L([(20,150),(96,150)],12,g)); o.append(L([(8,182),(92,182)],12,fg)); o.append(L([(28,214),(92,214)],12,r))
    o.append('<g transform="translate(0 -6) rotate(-8 210 240)">')
    for cx,cy in ((112,316),(286,300)):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="44" fill="none" stroke="{fg}" stroke-width="14"/>')
        o.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{fg}"/>')
    o.append(L([(112,316),(184,318),(166,262)],10,fg))
    o.append(L([(166,262),(258,236),(184,318)],10,fg))
    o.append(L([(258,236),(286,300)],10,fg))
    o.append(L([(258,236),(256,208),(268,206)],10,fg))
    o.append(f'<circle cx="184" cy="318" r="13" fill="{fg}"/>')
    # pierna trasera
    o.append(LK([(168,214),(200,262),(160,306)],28,fg,bg,6))
    o.append(LK([(150,306),(176,306)],14,fg,bg,4))
    # torso (relleno, inclinado al frente)
    torso='M140 216 C138 192 154 176 180 164 L232 142 C250 136 266 146 264 164 C262 178 252 186 238 192 L186 230 C166 242 142 238 140 216 Z'
    o.append(f'<path d="{torso}" fill="{fg}" stroke="{bg}" stroke-width="7" stroke-linejoin="round"/>')
    # pierna delantera
    o.append(LK([(166,212),(226,246),(204,322)],32,fg,bg,7))
    o.append(LK([(194,326),(226,326)],15,fg,bg,5))
    # brazo
    o.append(LK([(242,158),(236,200),(262,206)],24,fg,bg,6))
    # casco integral de lado
    helm='M236 124 C232 86 258 66 290 70 C318 74 334 94 334 118 L346 146 C348 158 340 164 330 162 L294 158 C264 156 240 146 236 124 Z'
    o.append(f'<defs><clipPath id="h{id(o)}"><path d="{helm}"/></clipPath></defs>')
    o.append(f'<path d="{helm}" fill="{fg}" stroke="{bg}" stroke-width="8" stroke-linejoin="round"/>')
    cid=f'h{id(o)}'
    o.append(f'<g clip-path="url(#{cid})"><path d="M228 118 Q248 70 300 62" fill="none" stroke="{g}" stroke-width="11"/><path d="M240 124 Q258 80 306 72" fill="none" stroke="{bg}" stroke-width="4"/><path d="M250 130 Q266 90 312 82" fill="none" stroke="{r}" stroke-width="11"/></g>')
    o.append(f'<path d="M274 74 Q314 66 344 86 L334 96 Q310 84 282 88 Z" fill="{fg}" stroke="{bg}" stroke-width="6" stroke-linejoin="round"/>')
    o.append(f'<path d="M298 108 L332 112 L338 136 L302 136 Q292 122 298 108 Z" fill="{bg}"/>')
    # placa
    o.append(f'<path d="M278 190 L338 182 Q347 181 347 190 L343 246 Q342 255 333 255 L285 259 Q276 260 276 251 Z" fill="{fg}" stroke="{bg}" stroke-width="8" stroke-linejoin="round"/>')
    o.append(f'<path d="{C(312,221,24,13)}" fill="{bg}" transform="translate(312 221) skewX(-12) translate(-312 -221)"/>')
    o.append('</g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">'+''.join(o)+'</svg>'
import os; os.makedirs('svg',exist_ok=True)
for n,a in [('icono-color',('#F6F6F6','#151618')),('icono-color-claro',('#151618','#FFFFFF')),('icono-blanco',('#FFFFFF','#151618')),('icono-negro',('#151618','#FFFFFF'))]:
    open(f'svg/{n}.svg','w').write(icono(*a,color='color' in n))
