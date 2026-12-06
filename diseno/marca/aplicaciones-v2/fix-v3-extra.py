import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
O='../combinado/aplicaciones/'
exec(open('corregir-v3.py').read().split('# 29 nov')[0])
# 1) jerseys: NOMBRE en la espalda
im = cv2.imread(O+'jerseys.png')
cajas = [((535, 86, 735, 122), (240, 240, 240), 635), ((1318, 86, 1518, 122), (20, 20, 22), 1418)]
for (x0, y0, x1, y1), _, _ in cajas:
    m = np.zeros(im.shape[:2], np.uint8); m[y0:y1, x0:x1] = 255
    im = cv2.inpaint(im, m, 7, cv2.INPAINT_TELEA)
# 2) ribete tricolor del jersey negro -> dorado (solo mitad izquierda)
b,g,r=[im[...,i].astype(int) for i in range(3)]
H,W=b.shape; left=np.zeros((H,W),bool); left[:, :820]=True
verde=(g>r+25)&(g>b+10)&left
rojo=(r>g+50)&(r>b+30)&left
blanco_rib=np.zeros((H,W),bool)
sel=verde|rojo
lum=(0.3*r+0.59*g+0.11*b)
k=np.clip(lum/110.0,0.55,1.25)
gold=np.array([91,163,201])  # BGR
for c in range(3):
    ch=im[...,c].astype(float); ch[sel]=np.clip(gold[c]*k[sel],0,255); im[...,c]=ch.astype(np.uint8)
img = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
f = ImageFont.truetype('/root/.fonts/Barlow-ExtraBoldItalic.ttf', 32)
d = ImageDraw.Draw(img)
for (x0, y0, x1, y1), color, cx in cajas:
    w = d.textlength('NOMBRE', font=f); d.text((cx - w / 2, (y0 + y1) / 2), 'NOMBRE', font=f, fill=color, anchor='lm')
img.save(O+'jerseys.png')
# 3) termo y taza
im = cv2.imread('termo-taza-gemini.png'); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
m = np.zeros_like(g); x0,y0,x1,y1 = 298,380,494,494
sub = (g[y0:y1,x0:x1] > 70).astype(np.uint8)*255
m[y0:y1,x0:x1] = cv2.dilate(sub, np.ones((5,5),np.uint8)); m[:, :298] = 0; m[:, 494:] = 0
cv2.imwrite('/tmp/tt.png', cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA))
fix('/tmp/tt.png',O+'termo-taza.png',[(None,'logo-principal.png',178,(394,438)),((786,420,1060,552),'logo-principal.png',258,(922,486))])
# 4) recomponer el hueco de termo/taza en diario
d = Image.open(O+'diario.png').convert('RGB'); px = d.getpixel((1100, 650))
ImageDraw.Draw(d).rectangle([458, 513, 1376, 768], fill=px)
t = Image.open(O+'termo-taza.png').convert('RGB').crop((200, 40, 1250, 720))
h = 238; t = t.resize((round(t.width * h / t.height), h), Image.LANCZOS)
cx = 458 + (1376 - 458) // 2
d.paste(t, (cx - t.width // 2, 520)); d.save(O+'diario.png')
