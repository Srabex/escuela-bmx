import json,sys
sys.path.insert(0,'.')
exec(open('../estela/letras.py').read().split('def marca')[0])
exec(open('combo.py').read().split("if __name__")[0])
TR='translate(205 -52) skewX(-12) scale(1.1)'
G='/usr/share/fonts/truetype/google-fonts/ofl/'
FUENTES={
 'B-anton':(G+'anton/Anton-Regular.ttf',1.25,-0.18,0.02),
 'C-barlow-condensada':('/root/.fonts/BarlowCondensed-BlackItalic.ttf',1.15,0.0,0.02),
 'D-archivo-black':(G+'archivoblack/ArchivoBlack-Regular.ttf',1.0,-0.2,0.0),
 'E-barlow-black':('/root/.fonts/Barlow-BlackItalic.ttf',1.0,0.0,0.0),
 'F-inter-display':('/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf',1.0,0.0,-0.01),
}
def wordmark(font,sx,skew,track,W=1300,x0=70,ytop=545,color=BLA,sub=ORO,rampa=True):
    d,w,cap,pos=texto('CENTAUROS',font=font,size=100,sx=sx,track=track,skew=skew)
    s=W/w
    cuts=''
    if rampa:
        for ch,xa,gw in pos:
            if ch=='A':
                y1,y2=-cap*0.08,-cap*0.40; t=cap*0.07; k=-skew if skew else 0.2
                a0,b0=xa-4,xa+gw+4
                cuts=f'<path d="M{a0-k*y1:.1f} {y1:.1f} L{b0-k*y2:.1f} {y2:.1f} L{b0-k*(y2+t):.1f} {y2+t:.1f} Z" fill="black"/>'
    sd,sw,scap,_=texto('BMX RACE',font=font,size=34,sx=sx,track=0.25,skew=skew)
    gap=18; yb=gap+scap; sx0=(w-sw)/2; ln=(w-sw)/2-12
    lines=(f'<path d="M0 {yb-scap*0.45:.1f} L{ln:.1f} {yb-scap*0.62:.1f} L{ln:.1f} {yb-scap*0.30:.1f} Z" fill="{sub}"/>'
           f'<path d="M{w:.1f} {yb-scap*0.62:.1f} L{w-ln:.1f} {yb-scap*0.62:.1f} L{w-ln:.1f} {yb-scap*0.30:.1f} Z" fill="{sub}"/>')
    mid='m'+str(abs(hash(font))%99999)
    body=(f'<defs><mask id="{mid}" maskUnits="userSpaceOnUse" x="-50" y="-300" width="{w+100}" height="400"><rect x="-50" y="-300" width="{w+100}" height="400" fill="white"/>{cuts}</mask></defs>'
          f'<path d="{d}" fill="{color}" mask="url(#{mid})"/><g transform="translate({sx0:.1f} {yb:.1f})"><path d="{sd}" fill="{sub}"/></g>'+lines)
    tot=(cap+yb)*s
    return f'<g transform="translate({x0+(W-w*s)/2:.1f} {ytop+cap*s:.1f}) scale({s:.4f})">{body}</g>', ytop+tot
import os; os.makedirs('svg',exist_ok=True)
for k,(f,sx,sk,tr) in FUENTES.items():
    wm,yend=wordmark(f,sx,sk,tr)
    H=int(yend-190+40)
    sym=logo(tr=TR,C=ORO,crin=('w','o','o'),solo_icono=True,fondo=False,vista='60 190 1440 560')
    sym=sym[sym.index('>')+1:sym.rindex('</svg>')]
    open(f'svg/tipo-{k}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="60 190 1440 {H}" width="1440" height="{H}"><rect x="60" y="190" width="1440" height="{H}" fill="{NEG}"/>{sym}{wm}</svg>')
