import json, os
P={int(k):v for k,v in json.load(open('../logo-final/trazos.json')).items()}
NEG='#151618'; BLA='#F6F6F6'; VER='#00A859'; ROJ='#E1251B'
def word(x,y,w,c=BLA):
    h=w*235/1420
    return f'''<svg x="{x}" y="{y}" width="{w}" height="{h:.0f}" viewBox="70 490 1420 235"><path d="{P[3]}" fill="{c}" fill-rule="evenodd"/><path d="{P[4]}" fill="{c}" fill-rule="evenodd"/><path d="{P[5]}" fill="{VER}"/><path d="{P[6]}" fill="{ROJ}"/></svg>'''
icons=[('G-bici-frente','G · Bici de frente'),('A-placa','A · Placa de carrera'),('B-pista','B · Pista (3 carriles)'),('C-rueda','C · Rueda')]
os.makedirs('completos',exist_ok=True)
for k,_ in icons:
    ic=os.path.abspath(f'svg/{k}.svg')
    # vertical
    open(f'completos/{k}-vertical.svg','w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 800 760" width="800" height="760"><rect width="800" height="760" fill="{NEG}"/><image href="file://{ic}" x="170" y="20" width="460" height="460"/>{word(70,500,660)}</svg>''')
    # horizontal
    open(f'completos/{k}-horizontal.svg','w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 420" width="1400" height="420"><rect width="1400" height="420" fill="{NEG}"/><image href="file://{ic}" x="10" y="10" width="400" height="400"/>{word(420,140,920)}</svg>''')
