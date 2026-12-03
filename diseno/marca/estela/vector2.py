import cv2,numpy as np
im=cv2.imread('ref-gemini-2.png')[:,:,::-1].astype(float)
R,G,B=im[...,0],im[...,1],im[...,2]
H,W=R.shape
yy,xx=np.mgrid[0:H,0:W]
wheels=[(332,728,112),(770,722,112)]
ann=np.zeros((H,W),bool)
for cx,cy,r in wheels:
    d=np.hypot(xx-cx,yy-cy); ann|=(d>r-38)&(d<r+15)
layers={
 'white':(np.minimum(np.minimum(R,G),B)>150)&~ann,
 'red':(R>140)&(G<100)&(B<100),
 'green':(G>100)&(R<90),
}
S=3
def trace(m):
    m=m.astype(np.float32)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    big=cv2.resize(m,(W*S,H*S),interpolation=cv2.INTER_CUBIC)
    big=cv2.GaussianBlur(big,(0,0),2.2)
    b=(big>0.5).astype(np.uint8)
    cs,_=cv2.findContours(b,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    out=[]
    for c in cs:
        if cv2.contourArea(c)<60*S*S: continue
        c=cv2.approxPolyDP(c,1.2,True).reshape(-1,2)/S
        if len(c)<3: continue
        n=len(c); s=''
        mid=lambda i:(c[i%n]+c[(i+1)%n])/2
        p0=mid(0); s+=f'M{p0[0]:.1f} {p0[1]:.1f}'
        for i in range(1,n+1):
            q=c[i%n]; m2=mid(i); s+=f'Q{q[0]:.1f} {q[1]:.1f} {m2[0]:.1f} {m2[1]:.1f}'
        out.append(s+'Z')
    return ''.join(out)
import json
json.dump({k:trace(v) for k,v in layers.items()},open('capas.json','w'))
