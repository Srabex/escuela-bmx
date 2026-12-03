exec(open('iconos.py').read().split('ic={}')[0])
VER='#00A859'; ROJ2='#E1251B'
ic={}
plate='M80 110 Q200 70 320 110 L305 300 Q300 330 270 332 L130 332 Q100 330 95 300 Z'
def placa(fondo,borde,c,banda=True):
    b=f'''<clipPath id="p"><path d="{plate}"/></clipPath><g clip-path="url(#p)"><rect x="60" y="60" width="96" height="72" fill="{VER}"/><rect x="156" y="60" width="96" height="72" fill="{BLA}"/><rect x="252" y="60" width="96" height="72" fill="{ROJ2}"/></g>''' if banda else ''
    return wrap(f'''<g {S}><path d="{plate}" fill="{fondo}"/>{b}<path d="{plate}" fill="none" stroke="{borde}" stroke-width="12" stroke-linejoin="round"/>
<path d="{arc_ring(203,228,82,46,42,318)}" fill="{c}"/></g>''')
ic['A-placa']=placa(BLA,NEG,NEG)
ic['A2-placa-amarilla']=placa(AMA,NEG,NEG,banda=False)
lanes=''.join(f'<path d="{arc_ring(200,200,R,R-22,38,322)}" fill="{col}"/>' for R,col in [(140,VER),(116,BLA),(92,ROJ2)])
gate=f'<path d="M{200+144*math.cos(math.radians(38)):.0f} {200-144*math.sin(math.radians(38)):.0f} L{200+66*math.cos(math.radians(38)):.0f} {200-66*math.sin(math.radians(38)):.0f}" stroke="{PLA}" stroke-width="10" stroke-linecap="round"/>'
ic['B-pista']=wrap(f'<g {S}>{lanes}{gate}</g>')
spokes=''.join(f'<path d="M200 200 L{200+92*math.cos(math.radians(a)):.1f} {200-92*math.sin(math.radians(a)):.1f}" stroke="{PLA}" stroke-width="4"/>' for a in range(55,320,30))
ic['C-rueda']=wrap(f'''<g {S}>{spokes}<path d="{arc_ring(200,200,128,92,40,320)}" fill="{PLA}"/><circle cx="200" cy="200" r="18" fill="{ROJ2}"/>
<path d="M30 160 h70" stroke="{VER}" stroke-width="13" stroke-linecap="round"/><path d="M10 205 h80" stroke="{BLA}" stroke-width="13" stroke-linecap="round"/><path d="M30 250 h70" stroke="{ROJ2}" stroke-width="13" stroke-linecap="round"/></g>''')
cells=''.join(f'<rect x="{x}" y="{y}" width="26" height="26" fill="{BLA}"/>' for x in range(60,350,26) for y in range(60,350,26) if ((x-60)//26+(y-60)//26)%2==0)
ring=arc_ring(200,200,135,78,40,320)
ic['D-meta']=wrap(f'''<defs><clipPath id="c"><path d="{ring}"/></clipPath></defs><g {S}><g clip-path="url(#c)"><rect x="40" y="40" width="320" height="320" fill="{NEG}"/>{cells}</g>
<path d="{ring}" fill="none" stroke="{PLA}" stroke-width="8"/>
<path d="M40 150 h70" stroke="{VER}" stroke-width="13" stroke-linecap="round"/><path d="M22 200 h70" stroke="{BLA}" stroke-width="13" stroke-linecap="round"/><path d="M40 250 h70" stroke="{ROJ2}" stroke-width="13" stroke-linecap="round"/></g>''')
ic['E-catarina']=wrap(f'''<g {S}><path d="{chainring(205,200,112,70,40,320)}" fill="{PLA}"/><circle cx="205" cy="200" r="28" fill="{ROJ2}"/><circle cx="205" cy="200" r="10" fill="{NEG}"/>
<path d="M40 150 h80" stroke="{VER}" stroke-width="13" stroke-linecap="round"/><path d="M22 200 h80" stroke="{BLA}" stroke-width="13" stroke-linecap="round"/><path d="M40 250 h80" stroke="{ROJ2}" stroke-width="13" stroke-linecap="round"/></g>''')
import os
for k,v in ic.items(): open(f'svg/{k}.svg','w').write(v)
