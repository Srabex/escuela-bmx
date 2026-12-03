# Conceptos de ícono "C" más juveniles y de BMX Race (3 dic 2026)
import math, os
NEG='#151618'; ROJ='#E1251B'; VER='#00A859'; BLA='#FFFFFF'; PLA='#C9CDD3'; TIE='#D4833F'; AMA='#FFC400'
def arc_ring(cx,cy,R,r,a0,a1,n=90):
    pts=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n); pts.append((cx+R*math.cos(a),cy-R*math.sin(a)))
    for i in range(n+1):
        a=math.radians(a1-(a1-a0)*i/n); pts.append((cx+r*math.cos(a),cy-r*math.sin(a)))
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'Z'
def chainring(cx,cy,R,r,a0,a1,teeth=26,h=16):
    pts=[]; step=(a1-a0)/teeth
    for i in range(teeth):
        b=a0+i*step
        for f,rr in [(0,R),(0.2,R+h),(0.55,R+h),(0.75,R)]:
            a=math.radians(b+step*f); pts.append((cx+rr*math.cos(a),cy-rr*math.sin(a)))
    a=math.radians(a1); pts.append((cx+R*math.cos(a),cy-R*math.sin(a)))
    for i in range(91):
        a=math.radians(a1-(a1-a0)*i/90); pts.append((cx+r*math.cos(a),cy-r*math.sin(a)))
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+'Z'
FONT='''<style>@font-face{font-family:BC;src:url(/root/.fonts/BarlowCondensed-BlackItalic.ttf)}text{font-family:BC}</style>'''
def wrap(body,bg=NEG,w=400,h=400): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{FONT}<rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>'
S='transform="translate(200 200) skewX(-14) translate(-200 -200)"'
ic={}
# 1 Placa de BMX: la C dentro de la placa de número
plate='M80 110 Q200 70 320 110 L305 300 Q300 330 270 332 L130 332 Q100 330 95 300 Z'
ic['1-placa']=wrap(f'''<g {S}><path d="{plate}" fill="{BLA}" stroke="{ROJ}" stroke-width="14" stroke-linejoin="round"/>
<path d="{arc_ring(205,218,88,50,42,318)}" fill="{NEG}"/>
<rect x="250" y="150" width="70" height="12" fill="{ROJ}"/><rect x="262" y="172" width="58" height="10" fill="{VER}"/></g>''')
# 2 Catarina: la C es un plato de bici con dientes
ic['2-catarina']=wrap(f'''<g {S}><path d="{chainring(200,200,118,72,40,320)}" fill="{PLA}"/>
<circle cx="200" cy="200" r="30" fill="{ROJ}"/><circle cx="200" cy="200" r="11" fill="{NEG}"/>
<path d="M40 150 h95 M25 200 h85 M45 250 h90" stroke="{ROJ}" stroke-width="12" stroke-linecap="round"/></g>''')
# 3 Pista: la C es una curva peraltada con línea de carril
ic['3-pista']=wrap(f'''<g {S}><path d="{arc_ring(200,200,135,70,38,322)}" fill="{TIE}"/>
<path d="{arc_ring(200,200,104,100,38,322)}" fill="{BLA}" stroke-dasharray="0" />
<path d="M{200+135*math.cos(math.radians(38)):.0f} {200-135*math.sin(math.radians(38)):.0f} L{200+70*math.cos(math.radians(38)):.0f} {200-70*math.sin(math.radians(38)):.0f}" stroke="{AMA}" stroke-width="14"/>
<circle cx="{200+102*math.cos(math.radians(300)):.0f}" cy="{200-102*math.sin(math.radians(300)):.0f}" r="16" fill="{ROJ}"/></g>''')
# 4 Rueda: la C es una llanta con rayos, rayas de velocidad atrás
spokes=''.join(f'<path d="M200 200 L{200+92*math.cos(math.radians(a)):.1f} {200-92*math.sin(math.radians(a)):.1f}" stroke="{PLA}" stroke-width="4"/>' for a in range(55,320,30))
ic['4-rueda']=wrap(f'''<g {S}>{spokes}<path d="{arc_ring(200,200,125,92,40,320)}" fill="{BLA}"/>
<circle cx="200" cy="200" r="18" fill="{ROJ}"/>
<path d="M20 160 h70 M5 205 h80 M25 250 h70" stroke="{VER}" stroke-width="11" stroke-linecap="round"/>
<path d="M60 182 h40 M50 228 h40" stroke="{ROJ}" stroke-width="11" stroke-linecap="round"/></g>''')
# 5 Bandera: la C a cuadros de meta
cells=''.join(f'<rect x="{x}" y="{y}" width="26" height="26" fill="{BLA}"/>' for x in range(60,350,26) for y in range(60,350,26) if ((x-60)//26+(y-60)//26)%2==0)
ic['5-meta']=wrap(f'''<defs><clipPath id="c"><path d="{arc_ring(200,200,135,78,40,320)}"/></clipPath></defs>
<g {S}><g clip-path="url(#c)"><rect x="40" y="40" width="320" height="320" fill="{NEG}"/>{cells}</g>
<path d="{arc_ring(200,200,135,78,40,320)}" fill="none" stroke="{ROJ}" stroke-width="10"/></g>''')
# 6 Partidor: la C con la reja de salida
ic['6-partidor']=wrap(f'''<g {S}><path d="{arc_ring(210,210,130,78,45,315)}" fill="{ROJ}"/>
<rect x="60" y="88" width="26" height="244" rx="6" fill="{PLA}"/>
<path d="M86 120 h70 M86 170 h55 M86 220 h55 M86 270 h70" stroke="{BLA}" stroke-width="10"/>
<circle cx="292" cy="138" r="14" fill="{VER}"/></g>''')
os.makedirs('svg',exist_ok=True)
for k,v in ic.items(): open(f'svg/{k}.svg','w').write(v)
