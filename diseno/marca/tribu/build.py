import numpy as np, cv2, json
from PIL import Image
im=np.array(Image.open('/mnt/user-data/uploads/34dbf191-image.jpg').convert('RGB')).astype(np.float32)
G=np.array([0,112,64]); Y=np.array([240,176,32]); W=np.array([245,245,245])
def paths(mask,scale,eps,ox=0,oy=0,minarea=6):
    cnts,_=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    d=[]
    for c in cnts:
        if cv2.contourArea(c)<scale*scale*minarea: continue
        a=cv2.approxPolyDP(c,eps,True)[:,0,:]
        d.append('M'+' L'.join(f'{(x/scale+ox):.2f},{(y/scale+oy):.2f}' for x,y in a)+'Z')
    return ' '.join(d)
def masks(x0,y0,x1,y1,scale):
    a=im[y0:y1,x0:x1]
    a=cv2.resize(a,None,fx=scale,fy=scale,interpolation=cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(a,(0,0),scale*0.45)
    d=np.stack([np.linalg.norm(a-c,axis=2) for c in (W,G,Y)]); cls=np.argmin(d,0)
    return ((cls==1)*255).astype(np.uint8),((cls==2)*255).astype(np.uint8)
S=6
g,y=masks(585,95,925,365,S)
# drop plate component (largest bbox width)
n,lab,st,_=cv2.connectedComponentsWithStats(g)
plate=1+np.argmax(st[1:,cv2.CC_STAT_WIDTH])
g[lab==plate]=0
# also clip head region to x<290 bbox area
head_outline=paths(g,S,1.8)   # green lines of head
head_fill=paths(y,S,1.8)
# union silhouette (green+gold) for knockout
sil=cv2.morphologyEx(np.maximum(g,y),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
sil_p=paths(sil,S,1.8,minarea=40)
# text TRIBU from #4
S2=6
gt,_=masks(630,860,880,945,S2)
tribu=paths(gt,S2,2.6)
json.dump(dict(head_outline=head_outline,head_fill=head_fill,sil=sil_p,tribu=tribu),open('parts.json','w'))
print(len(head_outline),len(head_fill),len(tribu))
