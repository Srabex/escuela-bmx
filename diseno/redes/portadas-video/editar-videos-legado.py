import subprocess, os, sys
from PIL import Image, ImageOps
SRC="/mnt/user-data/uploads/Centauros BMX Race/05 Fotos y videos/2026-12-06 Pista/"
PH="/mnt/user-data/uploads/Centauros BMX Race/05 Fotos y videos/Photos-1-001/"
LOGO="/home/claude/escuela-bmx/diseno/marca/legado/png/"
W,H=1080,1920
ENC=['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p']
def run(c): subprocess.run(c,check=True)
def tt(s): return f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
os.makedirs('v3',exist_ok=True)
VF=f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps=30"
def broll_clip(spec,d,out):
    kind,name,start=spec
    if kind=='v':
        run(['ffmpeg','-v','error','-y','-ss',str(start),'-t',str(d),'-i',PH+name,'-vf',VF,'-an',*ENC,out])
    else:
        jp=out+'.jpg'; im=ImageOps.exif_transpose(Image.open(PH+name)).convert('RGB')
        r=max(W*1.12/im.width,H*1.12/im.height); im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
        x=(im.width-int(W*1.12))//2; y=(im.height-int(H*1.12))//2; im=im.crop((x,y,x+int(W*1.12),y+int(H*1.12))); im.save(jp,quality=92)
        n=int(d*30)+2
        run(['ffmpeg','-v','error','-y','-loop','1','-i',jp,'-vf',f"zoompan=z='1+0.08*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps=30,setsar=1",'-frames:v',str(n-1),'-an',*ENC,out])
def part(i,tag,f,a,b,brolls,silent=False):
    d=b-a; out=f"v3/{tag}_p{i}.mp4"
    if os.path.exists(out): return out
    ins=['-ss',str(a),'-t',str(d),'-i',(SRC+f) if not f.startswith('PH:') else PH+f[3:]]
    fc=f"[0:v]{VF}[m0]"; last='m0'
    for k,(s,e,spec) in enumerate(brolls):
        bf=f"v3/{tag}_p{i}_b{k}.mp4"; broll_clip(spec,e-s,bf); ins+=['-i',bf]
        fc+=f";[{k+1}:v]setpts=PTS-STARTPTS+{s-a}/TB[b{k}];[{last}][b{k}]overlay=enable='between(t,{s-a},{e-a})':eof_action=pass[m{k+1}]"; last=f"m{k+1}"
    if silent:
        cmd=['ffmpeg','-v','error','-y',*ins,'-f','lavfi','-t',str(d),'-i','anullsrc=r=48000:cl=stereo','-filter_complex',fc,'-map',f'[{last}]','-map',f'{len(brolls)+1}:a']
    else:
        af=f"afade=t=in:d=0.15,afade=t=out:st={d-0.2}:d=0.2,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000"
        cmd=['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map',f'[{last}]','-map','0:a','-af',af]
    run(cmd+[*ENC,'-c:a','aac','-b:a','160k','-ar','48000','-ac','2','-t',str(d),out]); return out
def render_png(html,w,h,out,transparent=False):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':w,'height':h}); hf=out+'.html'; open(hf,'w').write(html); pg.goto('file://'+os.path.abspath(hf)); pg.wait_for_timeout(700)
        pg.screenshot(path=out,omit_background=transparent); b.close()
def card(w,h,out,dur=3.5):
    v=w<h; big=150 if v else 110
    html=f'''<html><body style="margin:0;width:{w}px;height:{h}px;background:#151618;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff">
<img src="file://{LOGO}Legado-vertical-oscuro.png" style="width:{int(w*0.62) if v else int(w*0.30)}px">
<div style="font:900 italic {big}px/1 'Barlow Condensed';margin-top:{60 if v else 30}px;text-transform:uppercase">Aparta tu <span style="color:#C9A35B">lugar</span></div>
<div style="font:700 {int(big*0.42)}px 'Barlow';margin-top:24px;color:#C9A35B">legadobmx.com</div>
<div style="font:800 italic {int(big*0.36)}px 'Barlow Condensed';margin-top:20px;color:#fff;text-transform:uppercase;letter-spacing:.04em">Arrancamos en enero</div></body></html>'''
    png=out+'.png'; render_png(html,w,h,png)
    run(['ffmpeg','-v','error','-y','-loop','1','-t',str(dur),'-i',png,'-f','lavfi','-t',str(dur),'-i','anullsrc=r=48000:cl=stereo','-vf','fps=30,fade=t=in:d=0.4,format=yuv420p',*ENC,'-c:a','aac','-b:a','160k','-ar','48000','-ac','2','-shortest',out])
def placa(w,out):
    html=f'''<html><body style="margin:0;background:transparent"><div id="p" style="display:inline-block;padding:16px 26px 14px 22px;background:rgba(21,22,24,.82);border-left:8px solid #C9A35B;border-radius:10px">
<img src="file://{LOGO}Legado-horizontal-oscuro.png" style="width:{w}px;display:block"></div></body></html>'''
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':w+200,'height':w}); hf=out+'.html'; open(hf,'w').write(html); pg.goto('file://'+os.path.abspath(hf)); pg.wait_for_timeout(700)
        pg.locator('#p').screenshot(path=out,omit_background=True); b.close()
def ass(caps,w,h,fs,mv):
    s=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Barlow Condensed Black,{fs},&H00FFFFFF,&H00FFFFFF,&H00181615,&H96000000,0,1,0,0,100,100,1,0,1,5,3,2,70,70,{mv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    for a,b,t in caps:
        t=t.upper(); out=''; on=False
        for ch in t:
            if ch=='*': out+=('{\\c&HFFFFFF&}' if on else '{\\c&H5BA3C9&}'); on=not on
            else: out+=ch
        s+=f"Dialogue: 0,{tt(a)},{tt(b)},S,,0,0,0,,{{\\fad(80,80)}}{out}\n"
    return s
def finish(tag,parts,caps,total,horizontal=False,musica=None):
    lst=f"v3/{tag}_lista.txt"; open(lst,'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in parts))
    raw0=f"v3/{tag}_raw0.mp4"; run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',raw0])
    SP=SPEED
    raw=f"v3/{tag}_raw.mp4"
    if SP!=1.0:
        run(['ffmpeg','-v','error','-y','-i',raw0,'-filter_complex',f'[0:v]setpts=PTS/{SP}[v];[0:a]atempo={SP}[a]','-map','[v]','-map','[a]',*ENC,'-c:a','aac','-b:a','192k',raw])
        caps=[(a/SP,b/SP,t) for a,b,t in caps]; total=total/SP
    else: raw=raw0
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',raw],capture_output=True,text=True).stdout)
    for hz in ([False,True] if horizontal else [False]):
        w,h=(1920,1080) if hz else (W,H)
        if hz:
            src=f"v3/{tag}_rawh.mp4"
            run(['ffmpeg','-v','error','-y','-i',raw,'-filter_complex',
                 "[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:3,eq=brightness=-0.15[bg];[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,setsar=1[v]",
                 '-map','[v]','-map','0:a',*ENC,'-c:a','copy',src])
            # tarjeta final horizontal: reemplaza últimos 3.5 s
        else: src=raw
        pl=f"v3/placa_{w}.png"; placa(360 if not hz else 300,pl)
        af=f"v3/{tag}_{w}.ass"; open(af,'w').write(ass(caps,w,h,82 if not hz else 62,430 if not hz else 60))
        fin=f"v3/{tag}-{'horizontal' if hz else 'vertical'}.mp4"
        fc=f"[1:v]format=rgba,colorchannelmixer=aa=0.7[pl];[0:v][pl]overlay=W-w-{50 if not hz else 40}:{90 if not hz else 36}:enable='lt(t,{total})'[v1];[v1]subtitles={af}:fontsdir=/root/.fonts[v2]"
        ins=['-i',src,'-i',pl]
        if hz:
            cf=f"v3/card_1920.mp4"; card(1920,1080,cf)
            fc+=f";[2:v]setpts=PTS-STARTPTS+{total}/TB[c];[v2][c]overlay=enable='gte(t,{total})':eof_action=pass[v]"; ins+=['-i',cf]
        else: fc+=";[v2]null[v]"
        amap=['-map','0:a','-c:a','copy']
        if musica:
            mi=len(ins)//2
            ins+=['-stream_loop','-1','-i',musica]
            vol,duck=musica_cfg
            if duck:
                fc+=f";[{mi}:a]atrim=0:{dur},asetpts=PTS-STARTPTS,volume={vol},afade=t=out:st={dur-1.8}:d=1.8[mu];[0:a]asplit[va][vs];[mu][vs]sidechaincompress=threshold=0.02:ratio=10:attack=15:release=350[md];[va][md]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]"
            else:
                fc+=f";[{mi}:a]atrim=0:{dur},asetpts=PTS-STARTPTS,volume={vol},afade=t=in:d=0.3,afade=t=out:st={dur-1.8}:d=1.8[a]"
            amap=['-map','[a]','-c:a','aac','-b:a','192k']
        run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',fc,'-map','[v]',*amap,*ENC,'-movflags','+faststart','-t',str(dur),fin])
        print(fin)
def build(tag,segs,horizontal=False):
    parts=[];caps=[];off=0
    for i,(f,a,b,cs,k,br) in enumerate(segs):
        parts.append(part(i,tag,f,a,b,br))
        for (s,e,txt) in cs: caps.append((max(s*k-a+off,off),min(e*k-a+off,off+b-a),txt))
        off+=b-a
    cf=f"v3/card_{W}.mp4"; card(W,H,cf); parts.append(cf)
    finish(tag,parts,caps,off,horizontal,MUSICA)

k0=14.95/18.6
BIEN=[
 ("Bienvenida Fabian/PXL_20261206_162648511.mp4",0.2,9.95,[(1.2,2.8,"Hola, yo soy *Fabián Chacón*"),(2.8,4.4,"Tengo 27 años"),(4.5,8.2,"Desde los *10 años* practico *BMX Race*"),(8.5,12.3,"Y hoy tengo la oportunidad de *enseñar* a otros")],k0,
   [(8.5*k0,9.95,('p','PXL_20261206_165019219.TS-000.MP.jpg',0))]),
 ("Bienvenida Fabian/PXL_20261206_163146664.mp4",0.9,18.4,[(1.6,6.1,"Aquí los niños vienen a *divertirse*, a hacer *amigos*"),(6.1,8.5,"y a perderle el *miedo* a la pista"),(8.5,10.3,"pero también a *subir de nivel*"),(10.3,13.8,"Entrenamos *lado a lado*, rodando junto a cada niño"),(13.8,17.4,"como si fuera una carrera, con *paciencia* y *técnica de verdad*")],1.0,
   [(8.5,10.3,('v','PXL_20261206_163044353.mp4',0.8))]),
 ("Bienvenida Fabian/PXL_20261206_163336666.mp4",0.8,19.3,[(1.0,3.2,"Tenemos *Semillero* para los más chiquitos"),(3.2,5.8,"desde los *3 años* en bici sin pedales"),(5.8,8.5,"y *dos niveles* para los que ya pedalean"),(8.5,11.2,"de *principiante* a *experto*"),(11.5,13.3,"Y para los que quieran *competir*"),(13.3,15.8,"parte de lo que genera la escuela"),(15.8,18.6,"va a servir para *apoyarlos a ir a competencias*")],1.0,
   [(1.0,5.8,('p','PXL_20261206_162132505.MP.jpg',0)),(8.5,11.2,('v','PXL_20261206_164748736.mp4',2.2)),(11.5,15.0,('v','PXL_20261206_165026166.mp4',0)),(15.0,18.8,('v','PXL_20261206_151422785.mp4',9.6))]),
 ("Bienvenida Fabian/PXL_20261206_162333401.mp4",0.4,2.45,[(0.9,2.4,"*Arrancamos en enero*")],1.0,[]),
 ("Bienvenida Fabian/PXL_20261206_162333401.mp4",6.35,12.0,[(6.5,8.4,"¡Nos vemos en la *pista*!")],1.0,[]),
]
JUN=[
 ("Corredor junior/PXL_20261206_164153115.mp4",0.4,8.2,[(0.8,3.5,"Hoy les presento a *Carlos Torres*"),(3.6,7.6,"corredor categoría *Junior* a nivel *nacional y estatal*")],1.0,[]),
 ("Corredor junior/PXL_20261206_164345817.mp4",0.5,19.5,[(0.8,2.7,"Hola, soy *Carlos Torres*, tengo 17 años"),(2.7,5.5,"Practico BMX desde los *7 años*"),(5.5,8.5,"Mis *logros* más grandes:"),(8.5,11.2,"*Medalla CONADE 2025*"),(11.2,15.2,"y *bicampeón* de la Federación de Ciclismo"),(15.2,19.5,"en *2024 y 2025*")],1.0,
   [(8.5,11.4,('v','PXL_20261206_164748736.mp4',2.2)),(11.4,15.2,('v','PXL_20261206_151422785.mp4',9.6))]),
 ("Corredor junior/PXL_20261206_164345817.mp4",23.0,32.2,[(23.0,26.5,"*Legado* es un muy buen espacio para *aprender*"),(26.5,29.5,"y para *enseñarles* a mis compañeros"),(29.5,32.1,"lo que tengo de *experiencia*")],1.0,
   [(23.0,25.0,('p','PXL_20261206_165022233.TS-000.MP.jpg',0))]),
]
REEL=[('v','PXL_20261206_165026166.mp4',0,2.5),('v','PXL_20261206_164748736.mp4',2.4,2.2),('p','PXL_20261206_162132505.MP.jpg',0,1.8),('v','PXL_20261206_151422785.mp4',9.5,2.5),
      ('p','PXL_20261206_165019219.TS-000.MP.jpg',0,1.8),('v','PXL_20261206_163044353.mp4',0.8,2.0),('v','PXL_20261206_164821039.mp4',0,2.0),('p','PXL_20261206_164839058.jpg',0,1.6),
      ('v','PXL_20261206_164642003.mp4',22.5,2.0),('p','PXL_20261206_164758662.jpg',0,1.6),('p','PXL_20261206_165022233.TS-000.MP.jpg',0,2.2)]
w=sys.argv[1]
MUSICA='/home/claude/video/musica/emocion.wav'
SPEED=1.10 if w in ('bien','jun') else 1.0
musica_cfg=(0.55,True) if w in ('bien','jun') else (0.95,False)
if w=='bien': build('bienvenida',BIEN,True)
elif w=='jun': build('carlos',JUN)
else:
    parts=[]; off=0
    for i,(kd,n,s,d) in enumerate(REEL):
        o=f"v3/reel_c{i}.mp4"; broll_clip((kd,n,s),d,o+'.v.mp4')
        run(['ffmpeg','-v','error','-y','-i',o+'.v.mp4','-f','lavfi','-t',str(d),'-i','anullsrc=r=48000:cl=stereo','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-ar','48000','-ac','2','-shortest',o]); parts.append(o); off+=d
    cf=f"v3/card_{W}.mp4"
    if not os.path.exists(cf): card(W,H,cf)
    parts.append(cf)
    caps=[(0.2,2.4,"Escuela de *BMX Race* · Chihuahua"),(off-2.2,off,"*Aparta tu lugar*")]
    finish('reel',parts,caps,off,False,MUSICA)
