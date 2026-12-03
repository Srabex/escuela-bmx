import json, math
exec(open('letras.py').read())
P=json.load(open('capas-v2.json'))
ORO='#C9A35B'; ROJ='#E1251B'; NEG='#151618'; BLA='#FFFFFF'
wheels=[(332,728,112),(770,722,112)]
def lock(bx,by,t,tx,ty,bend):
    dx,dy=tx-bx,ty-by; L=math.hypot(dx,dy); nx,ny=dy/L,-dx/L   # normal hacia arriba (lado izquierdo de la dirección)
    if ny>0: nx,ny=-nx,-ny
    P=lambda f,o:(bx+dx*f+nx*o, by+dy*f+ny*o)
    a=P(0,t/2); b=P(0,-t/2)
    c1=P(.35,t/2+bend); c2=P(.78,bend*.55)
    c3=P(.70,bend*.15); c4=P(.30,bend-t/2)
    f=lambda p:f'{p[0]:.1f} {p[1]:.1f}'
    return f'M{f(a)} C{f(c1)} {f(c2)} {tx} {ty} C{f(c3)} {f(c4)} {f(b)} Z'
CRIN=[ # (capa, base x,y, grosor, punta x,y, curva)
 ('white',480,298,24,322,226,44),
 ('red',  466,336,30,196,280,58),
 ('green',450,376,34,130,338,66),
 ('white',440,414,26,226,392,50),
 ('red',  436,454,28,164,440,58),
 ('green',440,494,20,282,492,38),
]
def placa_c(bg):
    # C propia: redonda-cuadrada, gruesa, inclinada como la letra
    cx,cy,w,h=718,465,34,46; r=13; ti=11
    x0,y0=cx-w/2,cy-h/2
    m=('<mask id="cm" maskUnits="userSpaceOnUse" x="600" y="380" width="250" height="200">'
       f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="{r}" fill="white"/>'
       f'<rect x="{x0+ti}" y="{y0+ti}" width="{w-2*ti+6}" height="{h-2*ti}" rx="4" fill="black"/>'
       f'<rect x="{cx+1}" y="{cy-5}" width="{w}" height="10" fill="black"/></mask>')
    return f'<defs>{m}</defs><g transform="translate({cx} {cy}) skewX(-10) translate({-cx} {-cy})"><rect x="600" y="380" width="250" height="200" fill="{bg}" mask="url(#cm)"/></g>'
def body(col,wheel,bg):
    w=''.join(f'<circle cx="{x}" cy="{y}" r="{r-6}" fill="none" stroke="{wheel}" stroke-width="16"/>' for x,y,r in wheels)
    crin=''.join(f'<path d="{lock(*a[1:])}" fill="{col[a[0]]}"/>' for a in CRIN)
    capas=''.join(f'<path d="{P[k]}" fill="{col[k]}" fill-rule="evenodd"/>' for k in ('white','red','green'))
    return crin+f'<path d="{P["sombra"]}" fill="{bg}" fill-rule="evenodd"/>'+w+capas+placa_c(bg)
def ico(b,x,y,w,h,vb='120 170 790 690'): return f'<svg viewBox="{vb}" x="{x}" y="{y}" width="{w}" height="{h}">{b}</svg>'
E={ # fondo, colores capas, llantas, letra, sub, l1, l2
 'oro-rojo':(NEG,{'white':BLA,'red':ORO,'green':ROJ},BLA,BLA,ORO,ORO,ROJ),
 'oro-rojo-claro':(BLA,{'white':NEG,'red':ORO,'green':ROJ},NEG,NEG,ORO,ORO,ROJ),
 'dos-tintas':(NEG,{'white':BLA,'red':ORO,'green':ORO},BLA,BLA,ORO,ORO,ORO),
 'dos-tintas-claro':(BLA,{'white':NEG,'red':ORO,'green':ORO},NEG,NEG,ORO,ORO,ORO),
 'una-tinta-blanco':(NEG,{'white':BLA,'red':BLA,'green':BLA},BLA,BLA,BLA,BLA,BLA),
 'una-tinta-negro':(BLA,{'white':NEG,'red':NEG,'green':NEG},NEG,NEG,NEG,NEG,NEG),
 'una-tinta-oro':(NEG,{'white':ORO,'red':ORO,'green':ORO},ORO,ORO,ORO,ORO,ORO),
}
import os; os.makedirs('v2/svg',exist_ok=True)
SX=1.25
for k,(bg,col,wl,lt,sb,l1,l2) in E.items():
    b=body(col,wl,bg)
    mk,mw,cap,yb=marca(sx=SX,size=100,color=lt,sub=sb,l1=l1,l2=l2,bg=bg)
    totalh=yb+20+cap
    def wm(x,y,width):
        s=width/mw; return f'<g transform="translate({x} {y+cap*s}) scale({s:.4f})">{mk}</g>'
    hdr=lambda W,H:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{bg}"/>'
    open(f'v2/svg/icono-{k}.svg','w').write(hdr(800,800)+ico(b,30,60,740,680)+'</svg>')
    open(f'v2/svg/vertical-{k}.svg','w').write(hdr(900,900)+ico(b,120,30,660,580)+wm(140,650,620)+'</svg>')
    open(f'v2/svg/horizontal-{k}.svg','w').write(hdr(1500,480)+ico(b,20,30,470,420)+wm(540,150,880)+'</svg>')
