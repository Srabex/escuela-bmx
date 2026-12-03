from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
ANTON='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
def texto(s,font=ANTON,size=100,sx=1.0,track=0.0,skew=-0.18):
    f=TTFont(font); gs=f.getGlyphSet(); cmap=f.getBestCmap(); upm=f['head'].unitsPerEm
    sc=size/upm; x=0; paths=[]; pos=[]
    for ch in s:
        g=cmap[ord(ch)]; pen=SVGPathPen(gs)
        # y hacia abajo, inclinación (x += -skew*y)
        t=TransformPen(pen,(sc*sx,0,-skew*sc,-sc,x,0))
        gs[g].draw(t); paths.append(pen.getCommands()); pos.append((ch,x,gs[g].width*sc*sx))
        x+=gs[g].width*sc*sx+track*size
    asc=f['OS/2'].sCapHeight*sc
    return ''.join(paths),x-track*size,asc,pos

def marca(sx=1.2,size=100,color='#fff',sub='#C9A35B',l1='#C9A35B',l2='#E1251B',bg='#151618',cut=True,K=0.18):
    d,w,cap,pos=texto('CENTAUROS',size=size,sx=sx,track=0.02)
    cuts=''
    if cut:
        for ch,x0,gw in pos:
            if ch=='A':
                # rampa: corte diagonal que sube a la derecha, a la altura del pie
                y1,y2=-cap*0.08,-cap*0.40; t=cap*0.07
                xa,xb=x0-4,x0+gw+4
                k=K
                cuts+=f'<path d="M{xa-k*y1:.1f} {y1:.1f} L{xb-k*y2:.1f} {y2:.1f} L{xb-k*(y2+t):.1f} {y2+t:.1f} Z" fill="black"/>'
    sd,sw,scap,_=texto('BMX RACE',size=size*0.34,sx=sx,track=0.18)
    gap=size*0.18; yb=gap+scap
    sx0=(w-sw)/2
    ln=(w-sw)/2-size*0.12
    lines=(f'<path d="M0 {yb-scap*0.45:.1f} L{ln:.1f} {yb-scap*0.62:.1f} L{ln:.1f} {yb-scap*0.30:.1f} Z" fill="{l1}"/>'
           f'<path d="M{w:.1f} {yb-scap*0.62:.1f} L{w-ln:.1f} {yb-scap*0.62:.1f} L{w-ln:.1f} {yb-scap*0.30:.1f} Z" fill="{l2}"/>')
    mid='m'+str(abs(hash((sx,size,cut))))
    body=(f'<defs><mask id="{mid}" maskUnits="userSpaceOnUse" x="-50" y="{-cap-50}" width="{w+100}" height="{cap+100}"><rect x="-50" y="{-cap-50}" width="{w+100}" height="{cap+100}" fill="white"/>{cuts}</mask></defs>'
          f'<path d="{d}" fill="{color}" mask="url(#{mid})"/>'
          f'<g transform="translate({sx0:.1f} {yb:.1f})"><path d="{sd}" fill="{sub}"/></g>'+lines)
    return body,w,cap,yb
