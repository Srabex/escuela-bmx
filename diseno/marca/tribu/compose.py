import json,re
P=json.load(open('parts.json'))
def bbox(d):
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*',d)]
    xs,ys=n[0::2],n[1::2]; return min(xs),min(ys),max(xs),max(ys)
tb=bbox(P['tribu']); print('tribu',tb)
hb=bbox(P['head_fill']+' '+P['head_outline']); print('head',hb)
# plate centerline (340x270 space)
PLATE_PTS=[(52,35),(68,20),(266,20),(322,88),(287,200),(193,250),(147,250),(48,194),(15,93),(34,60)]
def plate(color,sw=12):
    d='M'+' L'.join(f'{x},{y}' for x,y in PLATE_PTS)
    lip=f'<path d="M112,20 L226,20 L216,35 L122,35 Z" fill="{color}"/>'
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'+lip
def icon(pc,oc,fc,bg):
    s=plate(pc)
    s+=f'<path d="{P["sil"]}" fill="{bg}" stroke="{bg}" stroke-width="7" stroke-linejoin="round"/>'
    if oc: s+=f'<path d="{P["head_outline"]}" fill="{oc}" fill-rule="evenodd"/>'
    s+=f'<path d="{P["head_fill"]}" fill="{fc}" fill-rule="evenodd"/>'
    return s
def icon_svg(pc,oc,fc,bg,w=200):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 270" width="{w}">{icon(pc,oc,fc,bg)}</svg>'
def tribu_g(color,x,y,width):
    x0,y0,x1,y1=tb; s=width/(x1-x0)
    return f'<g transform="translate({x},{y}) scale({s}) translate({-x0},{-y0})"><path d="{P["tribu"]}" fill="{color}" fill-rule="evenodd"/></g>',(y1-y0)*s
def bmx(color,x,y,width,size):
    return f'<text x="{x+width/2}" y="{y}" text-anchor="middle" font-family="Barlow Condensed" font-weight="700" font-size="{size}" letter-spacing="{size*0.1}" fill="{color}" textLength="{width}" lengthAdjust="spacingAndGlyphs">BMX RACE</text>'
def vertical(pc,oc,fc,bg,tc,bc,w=340):
    t,th=tribu_g(tc,20,300,300)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 {300+th+70}" width="{w}">{icon(pc,oc,fc,bg)}{t}{bmx(bc,20,300+th+58,300,52)}</svg>'
def horizontal(pc,oc,fc,bg,tc,bc,w=520):
    t,th=tribu_g(tc,370,60,330)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 270" width="{w}">{icon(pc,oc,fc,bg)}{t}{bmx(bc,370,60+th+62,330,56)}</svg>'
J='#0C6247'; O='#C9A35B'; K='#151618'; Wt='#FFFFFF'
ways=[
 ('Jade y oro','#fff',dict(pc=J,oc=J,fc=O,bg='#fff',tc=J,bc=O)),
 ('Negro y oro','#fff',dict(pc=K,oc=K,fc=O,bg='#fff',tc=K,bc=O)),
 ('Oro sobre negro','#151618',dict(pc=O,oc=None,fc=O,bg=K,tc=Wt,bc=O)),
 ('Oro sobre jade','#0C6247',dict(pc=O,oc=None,fc=O,bg=J,tc=Wt,bc=O)),
 ('Blanco sobre negro','#151618',dict(pc=Wt,oc=None,fc=Wt,bg=K,tc=Wt,bc=Wt)),
 ('Una tinta','#fff',dict(pc=K,oc=None,fc=K,bg='#fff',tc=K,bc=K)),
]
cards=''
for name,bg,c in ways:
    cards+=f'<div class="card" style="background:{bg}"><div class="v">{vertical(**c,w=230)}</div><div class="lbl" style="color:{"#fff" if bg!="#fff" else "#151618"}">{name}</div></div>'
c0=ways[0][2]; c2=ways[2][2]
small=''.join(f'<div class="sm">{icon_svg(c0["pc"],c0["oc"],c0["fc"],"#fff",w)}<span>{w}px</span></div>' for w in (120,64,40,24))
small+=''.join(f'<div class="sm dk">{icon_svg(c2["pc"],None,c2["fc"],K,w)}<span>{w}px</span></div>' for w in (64,40))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;background:#ECEAE4;font-family:"Barlow Condensed",sans-serif;width:1500px}}
h1{{font-weight:800;font-style:italic;text-transform:uppercase;font-size:44px;margin:40px 50px 4px;color:#151618}}
p{{margin:0 50px 24px;font-family:Barlow;font-size:18px;color:#555}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;padding:0 50px}}
.card{{border-radius:14px;height:430px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;box-shadow:0 1px 3px #0002}}
.lbl{{position:absolute;bottom:14px;font-size:20px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}}
.row{{display:flex;gap:22px;padding:22px 50px;align-items:stretch}}
.hz{{background:#fff;border-radius:14px;padding:30px;flex:1.5;display:flex;align-items:center;justify-content:center}}
.tests{{background:#fff;border-radius:14px;padding:20px;flex:1;display:flex;gap:18px;align-items:flex-end;justify-content:center;flex-wrap:wrap}}
.sm{{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:14px;color:#777;padding:8px;border-radius:8px}}
.sm.dk{{background:#151618;color:#aaa}}
.avatar{{width:150px;height:150px;border-radius:50%;background:#151618;display:flex;align-items:center;justify-content:center}}
</style></head><body>
<h1>Tribu BMX Race · propuesta de logo</h1><p>Serpiente emplumada dentro de una placa de número de BMX. Vectorizado y redibujado a partir de la opción 2 (ícono) y la 4 (letra TRIBU). Paletas para elegir.</p>
<div class="grid">{cards}</div>
<div class="row"><div class="hz">{horizontal(**ways[0][2],w=700)}</div><div class="tests">{small}<div class="sm"><div class="avatar">{icon_svg(O,None,O,K,110)}</div><span>Foto de perfil</span></div></div></div>
<div style="height:30px"></div></body></html>'''
open('lamina.html','w').write(html)
open('icono-jade-oro.svg','w').write(icon_svg(**{k:c0[k] for k in ('pc','oc','fc')},bg='#fff',w=340))
