exec(open('combo.py').read().split("if __name__")[0])
import os
TR='translate(205 -52) skewX(-12) scale(1.1)'
WHT='#FFFFFF'; D2='#9A7A38'
V={
 'principal':dict(C=ORO,crin=('w','o','o'),nombre=BLA,bmx=ORO,lin=(ORO,ORO),bg=NEG),
 'fondo-claro':dict(C=ORO,crin=(NEG,'o','o'),nombre=NEG,bmx=D2,lin=(ORO,ORO),bg=WHT),
 'una-tinta-blanco':dict(C=WHT,crin=(WHT,WHT,WHT),nombre=WHT,bmx=WHT,lin=(WHT,WHT),bg=NEG),
 'una-tinta-negro':dict(C=NEG,crin=(NEG,NEG,NEG),nombre=NEG,bmx=NEG,lin=(NEG,NEG),bg=WHT),
 'una-tinta-dorado':dict(C=ORO,crin=(ORO,ORO,ORO),nombre=ORO,bmx=ORO,lin=(ORO,ORO),bg=NEG),
}
os.makedirs('final/svg',exist_ok=True); os.makedirs('final/transp',exist_ok=True)
for k,a in V.items():
    a=dict(a); col={'w':BLA,'o':ORO}
    # en claro, "w" de la crin debe ser el negro
    open(f'final/svg/logo-{k}.svg','w').write(logo(tr=TR,**a))
    open(f'final/transp/logo-{k}.svg','w').write(logo(tr=TR,fondo=False,**a))
    open(f'final/svg/icono-{k}.svg','w').write(logo(tr=TR,solo_icono=True,vista='300 -95 960 960',**a))
    open(f'final/transp/icono-{k}.svg','w').write(logo(tr=TR,solo_icono=True,fondo=False,vista='300 -95 960 960',**a))
    open(f'final/transp/simbolo-{k}.svg','w').write(logo(tr=TR,solo_icono=True,fondo=False,vista='225 205 1000 300',**a))
