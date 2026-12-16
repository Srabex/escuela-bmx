import numpy as np, cv2, json, sys
from PIL import Image
def vec(path, S=4, eps=1.3):
    a=np.array(Image.open(path).convert('RGB')).astype(np.float32)
    h,w,_=a.shape
    a=cv2.resize(a,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
    a=cv2.GaussianBlur(a,(0,0),S*0.4)
    bg=np.median(np.concatenate([a[:6].reshape(-1,3),a[:,:6].reshape(-1,3)]),0)
    d=np.linalg.norm(a-bg,axis=2)
    near=(d<14).astype(np.uint8)
    n,lab=cv2.connectedComponents(near)
    border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))
    border.discard(0)
    bgm=np.isin(lab,list(border))
    logo=(~bgm).astype(np.uint8)*255
    logo=cv2.morphologyEx(logo,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    r,g,b=a[...,0],a[...,1],a[...,2]
    orange=((r>170)&(g>40)&(g<160)&(b<90)&(logo>0)).astype(np.uint8)*255
    lum=0.3*r+0.59*g+0.11*b
    white=((lum>125)&(orange==0)&(logo>0)&(np.abs(r-b)<45)).astype(np.uint8)*255
    for m in (orange,white):
        m[:]=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    def P(m,minA=30):
        cs,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
        out=[]
        for c in cs:
            if cv2.contourArea(c)<minA*S*S/16: continue
            p=cv2.approxPolyDP(c,eps,True)[:,0,:]
            out.append('M'+' L'.join(f'{x/S:.2f},{y/S:.2f}' for x,y in p)+'Z')
        return ' '.join(out)
    return dict(w=w,h=h,base=P(logo,200),orange=P(orange),white=P(white))
res={k:vec(k+'.png') for k in ('esc-naranja','ico-naranja')}
json.dump(res,open('vec.json','w'))
for k,v in res.items(): print(k,v['w'],v['h'],len(v['base']),len(v['orange']),len(v['white']))
