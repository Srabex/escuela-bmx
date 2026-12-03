import json
P=json.load(open('capas-limpio.json'))
T={int(k):v for k,v in json.load(open('../logo-final/trazos.json')).items()}
ORO='#C9A35B'; ROJ='#E1251B'; NEG='#151618'; BLA='#FFFFFF'
wheels=[(332,728,112),(770,722,112)]
def body(white,red,green,wheel):
    w=''.join(f'<circle cx="{x}" cy="{y}" r="{r-6}" fill="none" stroke="{wheel}" stroke-width="16"/>' for x,y,r in wheels)
    return w+f'<path d="{P["white"]}" fill="{white}" fill-rule="evenodd"/><path d="{P["red"]}" fill="{red}" fill-rule="evenodd"/><path d="{P["green"]}" fill="{green}" fill-rule="evenodd"/>'
def ico(b,vb='130 170 780 690'): return f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid meet" x="{{x}}" y="{{y}}" width="{{w}}" height="{{h}}">{b}</svg>'
def word(x,y,w,c,l1,l2):
    h=w*235/1420
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h:.0f}" viewBox="70 490 1420 235"><path d="{T[3]}" fill="{c}" fill-rule="evenodd"/><path d="{T[4]}" fill="{c}" fill-rule="evenodd"/><path d="{T[5]}" fill="{l1}"/><path d="{T[6]}" fill="{l2}"/></svg>'
# esquemas: (fondo, blanco->, rojo->, verde->, llantas, letras, linea1, linea2)
E={
 'oro-rojo':(NEG,BLA,ORO,ROJ,BLA,BLA,ORO,ROJ),          # cuerpo dorado, acentos rojos
 'dos-tintas':(NEG,BLA,ORO,ORO,BLA,BLA,ORO,ORO),        # solo dorado + blanco
 'oro-rojo-claro':(BLA,NEG,ORO,ROJ,NEG,NEG,ORO,ROJ),
 'una-tinta-blanco':(NEG,BLA,BLA,BLA,BLA,BLA,BLA,BLA),
 'una-tinta-negro':(BLA,NEG,NEG,NEG,NEG,NEG,NEG,NEG),
 'una-tinta-oro':(NEG,ORO,ORO,ORO,ORO,ORO,ORO,ORO),
}
import os; os.makedirs('final/svg',exist_ok=True)
for k,(bg,wh,rd,gr,wl,lt,l1,l2) in E.items():
    b=body(wh,rd,gr,wl)
    open(f'final/svg/icono-{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800"><rect width="800" height="800" fill="{bg}"/>'+ico(b).format(x=30,y=60,w=740,h=680)+'</svg>')
    open(f'final/svg/vertical-{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 900" width="900" height="900"><rect width="900" height="900" fill="{bg}"/>'+ico(b).format(x=110,y=40,w=680,h=600)+word(110,670,680,lt,l1,l2)+'</svg>')
    open(f'final/svg/horizontal-{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1500 480" width="1500" height="480"><rect width="1500" height="480" fill="{bg}"/>'+ico(b).format(x=30,y=30,w=470,h=420)+word(540,160,900,lt,l1,l2)+'</svg>')
