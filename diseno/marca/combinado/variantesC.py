exec(open('combo.py').read().split("if __name__")[0])
TR='translate(205 -52) skewX(-12) scale(1.1)'
def hole(cx,cy,ang,w=30,h=11):
    return f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="5" transform="rotate({ang} {cx} {cy}) skewX(-20)" transform-origin="{cx} {cy}"/>'
def extra(tipo,bg):
    if tipo=='herradura':
        hs=[(905,262,0),(990,262,0),(1075,262,0),(705,452,0),(790,452,0),(875,452,0)]
        return f'<g fill="{bg}">'+''.join(f'<path d="M{x-20} {y-7} L{x+17} {y-7} L{x+20} {y+7} L{x-17} {y+7} Z"/>' for x,y,a in hs)+'</g>'
    if tipo=='rampa':
        return f'<path d="M600 486 L938 436 L934 456 Z" fill="{bg}"/>'
    if tipo=='velocidad':
        o=''
        for y,x0,x1 in [(322,630,770),(356,595,740),(390,560,710)]:
            o+=f'<path d="M{x0} {y+4} L{x1} {y-4} L{x1-6} {y+5} Z" fill="{bg}"/>'
        return o
    return ''
def logoC(tipo,bg=NEG,C=ORO,crin=('w','o','o'),nombre=BLA,bmx=ORO,lin=(ORO,ORO),fondo=True,solo=False,vista='60 190 1440 560'):
    s=logo(tr=TR,C=C,crin=crin,nombre=nombre,bmx=bmx,lin=lin,bg=bg,fondo=fondo,solo_icono=solo,vista=vista)
    i=s.index('<path d="'+T[1][:30])
    j=s.index('/>',i)+2
    return s[:j]+extra(tipo,bg)+s[j:]
import os
for t in ['actual','herradura','rampa','velocidad']:
    open(f'svg/C-{t}.svg','w').write(logoC(t))
    open(f'svg/C-{t}-icono.svg','w').write(logoC(t,solo=True,vista='300 -95 960 960'))
