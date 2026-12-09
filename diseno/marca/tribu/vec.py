import sys, numpy as np, cv2
from PIL import Image
im=np.array(Image.open('/mnt/user-data/uploads/34dbf191-image.jpg').convert('RGB')).astype(np.float32)
G=np.array([0,112,64]); Y=np.array([240,176,32]); W=np.array([245,245,245])
def classify(a):
    # sample yellow
    d=[np.linalg.norm(a-c,axis=2) for c in (W,G,Y)]
    return np.argmin(np.stack(d),0)
def layer_paths(mask, scale, eps, ox, oy):
    cnts,hier=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    d=[]
    for c in cnts:
        if cv2.contourArea(c)<scale*scale*4: continue
        a=cv2.approxPolyDP(c,eps,True)[:,0,:]
        d.append('M'+' L'.join(f'{(x/scale+ox):.2f},{(y/scale+oy):.2f}' for x,y in a)+'Z')
    return ' '.join(d)
def vec(x0,y0,x1,y1,scale=6,eps=2.2):
    a=im[y0:y1,x0:x1]
    a=cv2.resize(a,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(a,(0,0),scale*0.45)
    cls=classify(a)
    out={}
    for k,v in (('green',1),('gold',2)):
        m=((cls==v)*255).astype(np.uint8)
        m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
        out[k]=layer_paths(m,scale,eps,0,0)
    return out,(x1-x0,y1-y0)
import json
regions={'ico2':(585,95,925,365),'plate1':(95,95,445,365),'ico1':(95,95,445,365),'txt4':(630,860,880,975),'txt2':(630,375,880,490),'ico3':(95,585,445,860)}
res={}
for k,r in regions.items():
    o,sz=vec(*r); res[k]={'paths':o,'size':sz}
    # save preview svg
    w,h=sz
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="#fff"/><path fill="#0b6b45" fill-rule="evenodd" d="{o["green"]}"/><path fill="#C9A35B" fill-rule="evenodd" d="{o["gold"]}"/></svg>'
    open(k+'.svg','w').write(svg)
json.dump(res,open('vec.json','w'))
