from PIL import Image, ImageDraw
import math
src='/home/claude/escuela-bmx/diseno/marca/logo-principal.png'
im=Image.open(src).convert('RGBA'); p=im.load(); W,H=im.size
CX,CY,R=765,632,128
X0=668
for y in range(280,645):
  for x in range(X0,W):
    if (x-CX)**2+(y-CY)**2<R*R: continue
    r,g,b,a=p[x,y]
    if a==0: continue
    if y>600 and x<900 and (r>120 and g>80 and b<90): continue  # dirt
    p[x,y]=(0,0,0,0)
import numpy as np
from scipy import ndimage
A=np.array(im)
reg=A[280:645,640:W,3]>20
lab,n=ndimage.label(reg)
sizes=ndimage.sum(reg,lab,range(1,n+1))
for i,sz in enumerate(sizes,1):
  if sz<1500:
    ys,xs=np.where(lab==i); A[ys+280,xs+640,3]=0
im=Image.fromarray(A); p=im.load()
S=4
lay=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(lay)
K=(24,24,30,255); Rd=(225,37,27,255)
strands=[(401,32,K,0),(436,16,Rd,1),(453,30,K,2),(491,27,Rd,3),(517,18,K,4)]
def bez(P,t):
  u=1-t; return (u**3*P[0][0]+3*u*u*t*P[1][0]+3*u*t*t*P[2][0]+t**3*P[3][0],
                 u**3*P[0][1]+3*u*u*t*P[1][1]+3*u*t*t*P[2][1]+t**3*P[3][1])
for y,w,c,i in strands:
  P=[(X0-6,y),(830,y-45+i*3),(990,y-10+i*14),(1090-i*10,y+75+i*24)]
  N=80;L=[];Rr=[]
  for k in range(N+1):
    t=k/N; x,yy=bez(P,t); x2,y2=bez(P,min(1,t+0.01)); x1,y1=bez(P,max(0,t-0.01))
    dx,dy=x2-x1,y2-y1; n=math.hypot(dx,dy); nx,ny=-dy/n,dx/n
    hw=(w/2)*(1-t)**0.9+0.3
    L.append(((x+nx*hw)*S,(yy+ny*hw)*S)); Rr.append(((x-nx*hw)*S,(yy-ny*hw)*S))
  d.polygon(L+Rr[::-1],fill=c)
lay=lay.resize((W,H),Image.LANCZOS)
out=Image.alpha_composite(im,lay)
# re-draw rider over strands? strands start at X0-6 only -> fine
bg=Image.new('RGBA',(W,H),(246,244,239,255)); bg.alpha_composite(out)
bg.convert('RGB').save('/home/claude/escuela-bmx/diseno/marca/boceto-cola/boceto-cola.jpg',quality=92)
bg.crop((450,200,1149,720)).save('/tmp/cola-crop.png')
