import json
V=json.load(open('vec.json'))
def svg(k,dark,acc,light,bg=None,w=None,knock=None):
    v=V[k]
    b=f'<rect width="{v["w"]}" height="{v["h"]}" fill="{bg}"/>' if bg else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {v["w"]} {v["h"]}"'+(f' width="{w}"' if w else '')+'>'+b+
      f'<path d="{v["base"]}" fill="{dark}" fill-rule="evenodd"/><path d="{v["orange"]}" fill="{acc}" fill-rule="evenodd"/><path d="{v["white"]}" fill="{light}" fill-rule="evenodd"/>'+(f'<clipPath id="kb{knock}"><rect x="110" y="343" width="360" height="60"/></clipPath><path d="{v["white"]}" fill="{knock}" fill-rule="evenodd" clip-path="url(#kb{knock})"/>' if knock else '')+'</svg>')
P=[('Negro y naranja','#141518','#FF5500','#FFFFFF','#2A2F36'),
   ('Verde y dorado','#003D24','#E8A33A','#FDFBF7','#2A2F36'),
   ('Negro y dorado','#151618','#C9A35B','#FFFFFF','#2A2F36')]
cards=''.join(f'<div class="c" style="background:{bg}">{svg("esc-naranja",d,a,l,w=380)}<span>{n}</span></div>' for n,d,a,l,bg in P)
icons=''.join(f'<div class="c s" style="background:{bg}">{svg("ico-naranja",d,a,l,w=260)}{svg("ico-naranja",d,a,l,w=80)}{svg("ico-naranja",d,a,l,w=40)}<span>{n} · ícono</span></div>' for n,d,a,l,bg in P)
one=f'<div class="c" style="background:#141518">{svg("esc-naranja","#141518","#FFFFFF","#FFFFFF",w=300,knock="#141518")}<span>Una tinta blanca</span></div><div class="c" style="background:#fff">{svg("esc-naranja","#FFFFFF","#141518","#141518",w=300,knock="#FFFFFF")}<span style="color:#555">Una tinta negra</span></div>'
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0;width:1500px;background:#ECEAE4;font-family:"Barlow Condensed",sans-serif}}
h1{{font-weight:900;font-style:italic;text-transform:uppercase;font-size:42px;margin:34px 50px 2px;color:#151618}}
p{{margin:0 50px 20px;font-family:Barlow;font-size:18px;color:#555}}
.g{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:0 50px 20px}}
.c{{border-radius:14px;height:420px;display:flex;align-items:center;justify-content:center;gap:24px;position:relative}}
.c.s{{height:250px}}
.c span{{position:absolute;bottom:12px;left:18px;color:#ccc;font:600 15px Barlow}}
.g2{{display:grid;grid-template-columns:1fr 1fr;gap:20px;padding:0 50px 40px}}
.g2 .c{{height:360px}}
</style></head><body><h1>Legado BMX Racing · vectorizado plano</h1>
<p>Base: la versión del escudo con corredor (Gemini), redibujada en vector sin degradados ni brillos. 3 paletas, ícono y una tinta.</p>
<div class="g">{cards}</div><div class="g">{icons}</div><div class="g2">{one}</div></body></html>'''
open('lamina-esc.html','w').write(html)
