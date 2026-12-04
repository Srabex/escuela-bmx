import json,re,sys,os
T={int(k):v for k,v in json.load(open('../logo-final/trazos.json')).items()}
CR=json.load(open('crin.json'))
NEG='#151618'; ORO='#C9A35B'; BLA='#F6F6F6'; WHT='#FFFFFF'
def bbox(d):
    n=list(map(float,re.findall(r'-?\d+\.?\d*',d))); return min(n[0::2]),max(n[0::2]),min(n[1::2]),max(n[1::2])

import math as _m
def _offset_outer(d, dist=7.0):
    sub=re.findall(r'M[^M]*', d)[0]
    pts=[tuple(map(float,p)) for p in re.findall(r'(-?\d+\.?\d*)[ ,](-?\d+\.?\d*)', sub)]
    if pts[0]==pts[-1]: pts=pts[:-1]
    # limpiar puntos casi repetidos
    q=[pts[0]]
    for p in pts[1:]:
        if _m.hypot(p[0]-q[-1][0],p[1]-q[-1][1])>0.8: q.append(p)
    pts=q; n=len(pts)
    area=sum(pts[i][0]*pts[(i+1)%n][1]-pts[(i+1)%n][0]*pts[i][1] for i in range(n))
    sgn=1 if area>0 else -1
    out=[]
    for i in range(n):
        p0,p1,p2=pts[i-1],pts[i],pts[(i+1)%n]
        def nrm(a,b):
            dx,dy=b[0]-a[0],b[1]-a[1]; L=_m.hypot(dx,dy) or 1
            return (sgn*dy/L, -sgn*dx/L)
        n1,n2=nrm(p0,p1),nrm(p1,p2)
        bx,by=n1[0]+n2[0],n1[1]+n2[1]; L=_m.hypot(bx,by)
        if L<1e-6: bx,by=n1; L=1
        bx,by=bx/L,by/L
        cosh=bx*n1[0]+by*n1[1]
        k=dist/max(cosh,0.35)
        out.append((p1[0]+bx*k,p1[1]+by*k))
    return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in out)+' Z'
RAMPA='M652 628 L836 572 L834 584 Z'
def logo(C=ORO, crin=('w','o','o'), nombre=BLA, bmx=ORO, lin=(ORO,ORO), bg=NEG, modo='crin', rampa=True, tr='translate(118 -36) scale(1.0)', vista='60 190 1440 560', fondo=True, solo_icono=False):
    col={'w':BLA,'o':ORO,'b':bg}
    o=[]
    if fondo:
        x,y,w,h=map(float,vista.split()); o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>')
    if modo=='crin':
        cw,cr,cg=[col.get(c,c) for c in crin]
        o.append(f'<defs><clipPath id="kc"><path clip-rule="evenodd" d="M-500 -500 L2500 -500 L2500 1500 L-500 1500 Z {_offset_outer(T[1])}"/></clipPath><clipPath id="kp"><path clip-rule="evenodd" d="M-500 -500 L2500 -500 L2500 1500 L-500 1500 Z M690 274 L706 255 L742 252 L746 270 L716 290 Z"/></clipPath></defs><g clip-path="url(#kc)"><g clip-path="url(#kp)"><g transform="{tr}"><path d="{CR["white"]}" fill="{cw}" fill-rule="evenodd"/><path d="{CR["red"]}" fill="{cr}" fill-rule="evenodd"/><path d="{CR["green"]}" fill="{cg}" fill-rule="evenodd"/></g></g></g>')
    else:
        o.append(f'<defs><clipPath id="r"><path d="{T[2]}" fill-rule="evenodd"/></clipPath></defs><g clip-path="url(#r)"><rect x="0" y="0" width="2000" height="2000" fill="{crin[0]}"/></g>')
    # C con filo del fondo para separarla de la crin
    o.append(f'<path d="{T[1]}" fill="{C}" fill-rule="evenodd"/>')
    if not solo_icono:
        m=''
        if rampa:
            m=f'<defs><clipPath id="ra"><path clip-rule="evenodd" d="M0 0 L2000 0 L2000 1000 L0 1000 Z {RAMPA}"/></clipPath></defs>'
        o.append(m+f'<path d="{T[3]}" fill="{nombre}" fill-rule="evenodd" {"clip-path=\"url(#ra)\"" if rampa else ""}/>')
        o.append(f'<path d="{T[4]}" fill="{bmx}" fill-rule="evenodd"/><path d="{T[5]}" fill="{lin[0]}"/><path d="{T[6]}" fill="{lin[1]}"/>')
    x,y,w,h=map(float,vista.split())
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vista}" width="{w:.0f}" height="{h:.0f}">'+''.join(o)+'</svg>'
if __name__=='__main__':
    print('C',bbox(T[1]),'rayas',bbox(T[2]),'crin',[bbox(CR[k]) for k in ('white','red','green')])
    os.makedirs('svg',exist_ok=True)
    open('svg/prueba.svg','w').write(logo())
