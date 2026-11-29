# Termo: borra el logo de Gemini solo donde hay letras (sin tocar el borde del termo) y pega el real
import cv2, numpy as np
from PIL import Image
im = cv2.imread('termo-taza-gemini.png')
g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
m = np.zeros_like(g); x0,y0,x1,y1 = 298,380,494,494
sub = (g[y0:y1,x0:x1] > 70).astype(np.uint8)*255
m[y0:y1,x0:x1] = cv2.dilate(sub, np.ones((5,5),np.uint8))
m[:, :298] = 0; m[:, 494:] = 0
cv2.imwrite('/tmp/tt.png', cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA))
exec(open('corregir.py').read().split('# 29 nov')[0])
fix('/tmp/tt.png','termo-taza.png',[(None,'1-mexico-transparente.png',178,(394,438)),((786,420,1060,552),'una-tinta-blanco-transparente.png',258,(922,486))])
