import json
R=json.load(open('v.json')); W,H,CUT=R['w'],R['h'],R['cut']
def ico(g,o,l,w=None,y0=0,y1=None):
    y1=y1 or CUT
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {W} {y1-y0}"'+(f' width="{w}"' if w else '')+f'><path d="{R["ico_base"]}" fill="{l}" fill-rule="evenodd"/><path d="{R["ico_g"]}" fill="{g}" fill-rule="evenodd"/><path d="{R["ico_o"]}" fill="{o}" fill-rule="evenodd"/></svg>'
def full(g,o,l,t1,t2,w=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"'+(f' width="{w}"' if w else '')+f'><path d="{R["ico_base"]}" fill="{l}" fill-rule="evenodd"/><path d="{R["ico_g"]}" fill="{g}" fill-rule="evenodd"/><path d="{R["ico_o"]}" fill="{o}" fill-rule="evenodd"/><path d="{R["txt_g"]}" fill="{t1}" fill-rule="evenodd"/><path d="{R["txt_o"]}" fill="{t2}" fill-rule="evenodd"/></svg>'
P=[('Verde y dorado','#0B4A2E','#C9A35B','#FFFFFF','#0B4A2E','#C9A35B','#FFFFFF'),
   ('Negro y dorado','#151618','#C9A35B','#FFFFFF','#151618','#C9A35B','#FFFFFF'),
   ('Sobre verde','#FFFFFF','#C9A35B','#0B4A2E','#FFFFFF','#C9A35B','#0B4A2E'),
   ('Sobre negro','#C9A35B','#FFFFFF','#151618','#FFFFFF','#C9A35B','#151618')]
cards=''.join(f'<div class="c" style="background:{bg}">{full(g,o,l,t1,t2,w=300)}<span style="color:{"#555" if bg=="#FFFFFF" else "#ccc"}">{n}</span></div>' for n,g,o,l,t1,t2,bg in P)
sm=f'<div class="c s" style="background:#fff">{ico(*P[0][1:4],w=170)}{ico(*P[0][1:4],w=80)}{ico(*P[0][1:4],w=40)}<span style="color:#555">Ícono · grande, gorra, perfil</span></div><div class="c s" style="background:#0B4A2E">{ico(*P[2][1:4],w=170)}{ico(*P[2][1:4],w=80)}{ico(*P[2][1:4],w=40)}<span>Ícono sobre verde</span></div>'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#ECEAE4;font-family:"Barlow Condensed",sans-serif;padding-bottom:36px}}
h1{{font-weight:900;font-style:italic;text-transform:uppercase;font-size:42px;margin:32px 50px 2px;color:#151618}}
p{{margin:0 50px 18px;font-family:Barlow;font-size:18px;color:#555}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;padding:0 50px 16px}}
.g2{{display:grid;grid-template-columns:1fr 1fr;gap:16px;padding:0 50px}}
.c{{border-radius:12px;height:400px;display:flex;align-items:center;justify-content:center;gap:24px;position:relative;box-shadow:0 1px 3px #0002}}
.c.s{{height:250px}}
.c span{{position:absolute;bottom:10px;left:16px;font:600 15px Barlow;color:#ccc}}
</style></head><body><h1>Legado BMX Racing · la L con biela</h1>
<p>Vectorizado y plano a partir de la propuesta de Gemini. Estrella simplificada (sin tornillos ni hueco), colores sólidos. Versiones claras y oscuras + ícono en tamaños chicos.</p>
<div class="g">{cards}</div><div class="g2">{sm}</div></body></html>'''
open('lam.html','w').write(html)
