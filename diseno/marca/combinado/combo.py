import json,re,sys,os
T={int(k):v for k,v in json.load(open('../logo-final/trazos.json')).items()}
CR=json.load(open('crin.json'))
NEG='#151618'; ORO='#C9A35B'; BLA='#F6F6F6'; WHT='#FFFFFF'
def bbox(d):
    n=list(map(float,re.findall(r'-?\d+\.?\d*',d))); return min(n[0::2]),max(n[0::2]),min(n[1::2]),max(n[1::2])
RAMPA='M652 628 L836 572 L834 584 Z'
def logo(C=ORO, crin=('w','o','o'), nombre=BLA, bmx=ORO, lin=(ORO,ORO), bg=NEG, modo='crin', rampa=True, tr='translate(118 -36) scale(1.0)', vista='60 190 1440 560', fondo=True, solo_icono=False):
    col={'w':BLA,'o':ORO,'b':bg}
    o=[]
    if fondo:
        x,y,w,h=map(float,vista.split()); o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>')
    if modo=='crin':
        cw,cr,cg=[col.get(c,c) for c in crin]
        o.append(f'<defs><mask id="kc" maskUnits="userSpaceOnUse" x="-500" y="-500" width="3000" height="2000"><rect x="-500" y="-500" width="3000" height="2000" fill="white"/><path d="{T[1]}" fill="black" stroke="black" stroke-width="14"/><circle cx="707" cy="265" r="13" fill="black"/></mask></defs><g mask="url(#kc)"><g transform="{tr}"><path d="{CR["white"]}" fill="{cw}" fill-rule="evenodd"/><path d="{CR["red"]}" fill="{cr}" fill-rule="evenodd"/><path d="{CR["green"]}" fill="{cg}" fill-rule="evenodd"/></g></g>')
    else:
        o.append(f'<defs><clipPath id="r"><path d="{T[2]}" fill-rule="evenodd"/></clipPath></defs><g clip-path="url(#r)"><rect x="0" y="0" width="2000" height="2000" fill="{crin[0]}"/></g>')
    # C con filo del fondo para separarla de la crin
    o.append(f'<path d="{T[1]}" fill="{C}" fill-rule="evenodd"/>')
    if not solo_icono:
        m=''
        if rampa:
            m=f'<defs><mask id="ra" maskUnits="userSpaceOnUse" x="0" y="0" width="2000" height="1000"><rect width="2000" height="1000" fill="white"/><path d="{RAMPA}" fill="black"/></mask></defs>'
        o.append(m+f'<path d="{T[3]}" fill="{nombre}" fill-rule="evenodd" {"mask=\"url(#ra)\"" if rampa else ""}/>')
        o.append(f'<path d="{T[4]}" fill="{bmx}" fill-rule="evenodd"/><path d="{T[5]}" fill="{lin[0]}"/><path d="{T[6]}" fill="{lin[1]}"/>')
    x,y,w,h=map(float,vista.split())
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vista}" width="{w:.0f}" height="{h:.0f}">'+''.join(o)+'</svg>'
if __name__=='__main__':
    print('C',bbox(T[1]),'rayas',bbox(T[2]),'crin',[bbox(CR[k]) for k in ('white','red','green')])
    os.makedirs('svg',exist_ok=True)
    open('svg/prueba.svg','w').write(logo())
