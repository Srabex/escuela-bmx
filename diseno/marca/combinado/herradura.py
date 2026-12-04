import json, math, os
T={int(k):v for k,v in json.load(open('../logo-final/trazos.json')).items()}
CR=json.load(open('crin.json'))
NEG='#151618'; ORO='#C9A35B'; BLA='#F6F6F6'
TRC='translate(205 -52) skewX(-12) scale(1.1)'
RAMPA='M652 628 L836 572 L834 584 Z'
def se(a,rx,ry,n):
    c,s=math.cos(a),math.sin(a)
    return rx*math.copysign(abs(c)**(2/n),c), ry*math.copysign(abs(s)**(2/n),s)
def herradura(cx,cy,rx,ry,t,n=2.0,a0=38,a1=322,flare=14,steps=90):
    out=[];inn=[]
    for i in range(steps+1):
        a=math.radians(a0+(a1-a0)*i/steps)
        x,y=se(a,rx,ry,n); out.append((cx+x,cy-y))
        x,y=se(a,rx-t,ry-t,n); inn.append((cx+x,cy-y))
    # talones abiertos hacia afuera
    (ox0,oy0),(ox1,oy1)=out[0],out[-1]
    out[0]=(ox0+flare*0.6,oy0-flare); out[-1]=(ox1+flare*0.6,oy1+flare)
    pts=out+inn[::-1]
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+' Z', out, inn
def agujeros(cx,cy,rx,ry,t,n,angs,w=18,h=9):
    o=''
    for ad in angs:
        a=math.radians(ad); x,y=se(a,rx-t/2,ry-t/2,n)
        x2,y2=se(a+0.01,rx-t/2,ry-t/2,n); ang=math.degrees(math.atan2(-(y2-y),x2-x))
        o+=f'<rect x="{cx+x-w/2:.1f}" y="{cy-y-h/2:.1f}" width="{w}" height="{h}" rx="2" transform="rotate({ang:.1f} {cx+x:.1f} {cy-y:.1f})"/>'
    return o
def surco(cx,cy,rx,ry,t,n,a0,a1,w=4):
    pts=[]
    for i in range(61):
        a=math.radians(a0+(a1-a0)*i/60); x,y=se(a,rx-t/2,ry-t/2,n); pts.append((cx+x,cy-y))
    return f'<path d="M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+f'" fill="none" stroke-width="{w}" stroke-linecap="round"/>'
def logo(v, bg=NEG, fondo=True, vista='60 190 1440 560'):
    cx,cy=880,356
    skew='skewX(-14)'
    if v==1:   # clásica redonda
        d,_,_=herradura(cx,cy,300,148,70,n=2.0,a0=40,a1=320,flare=16)
        det=agujeros(cx,cy,300,148,70,2.0,[70,95,120,150,210,240,265,290],w=20,h=9)
        grv=''
    elif v==2: # angular, como la C actual
        d,_,_=herradura(cx,cy,320,145,72,n=6.0,a0=36,a1=324,flare=12)
        det=agujeros(cx,cy,320,145,72,6.0,[75,100,125,235,260,285],w=24,h=10)
        grv=''
    else:      # deportiva con surco
        d,_,_=herradura(cx,cy,310,146,76,n=3.2,a0=38,a1=322,flare=18)
        det=agujeros(cx,cy,310,146,76,3.2,[80,110,140,220,250,280],w=16,h=8)
        grv=surco(cx,cy,310,146,76,3.2,52,308,w=5)
    tf=f'translate({cx} {cy}) {skew} translate({-cx} {-cy})'
    o=[]
    if fondo:
        x,y,w,h=map(float,vista.split()); o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>')
    o.append(f'<defs><mask id="k{v}" maskUnits="userSpaceOnUse" x="-500" y="-500" width="3000" height="2000"><rect x="-500" y="-500" width="3000" height="2000" fill="white"/><path d="{d}" transform="{tf}" fill="black" stroke="black" stroke-width="16"/></mask>'
             f'<mask id="r{v}" maskUnits="userSpaceOnUse" x="0" y="0" width="2000" height="1000"><rect width="2000" height="1000" fill="white"/><path d="{RAMPA}" fill="black"/></mask></defs>')
    o.append(f'<g mask="url(#k{v})"><g transform="translate(150 -52) skewX(-12) scale(1.1)"><path d="{CR["white"]}" fill="{BLA}" fill-rule="evenodd"/><path d="{CR["red"]}" fill="{ORO}" fill-rule="evenodd"/><path d="{CR["green"]}" fill="{ORO}" fill-rule="evenodd"/></g></g>')
    o.append(f'<g transform="{tf}"><path d="{d}" fill="{ORO}"/><g fill="{bg}" stroke="{bg}">{grv}{det}</g></g>')
    o.append(f'<path d="{T[3]}" fill="{BLA}" fill-rule="evenodd" mask="url(#r{v})"/><path d="{T[4]}" fill="{ORO}" fill-rule="evenodd"/><path d="{T[5]}" fill="{ORO}"/><path d="{T[6]}" fill="{ORO}"/>')
    x,y,w,h=map(float,vista.split())
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vista}" width="{w:.0f}" height="{h:.0f}">'+''.join(o)+'</svg>'
os.makedirs('herradura',exist_ok=True)
for v in (1,2,3):
    open(f'herradura/h{v}.svg','w').write(logo(v))
