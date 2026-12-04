import cv2,numpy as np
im=cv2.imread('../estela/ref-gemini-2.png')[:,:,::-1].astype(float)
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
MINA=420; HOLE=140
def trace(m,extra=None):
    m=m.astype(np.float32)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)))
    n,lab,st,_=cv2.connectedComponentsWithStats((m>0).astype(np.uint8))
    keep=np.zeros_like(m)
    for i in range(1,n):
        if st[i,4]>=MINA: keep[lab==i]=1
    inv=(keep==0).astype(np.uint8); n2,lab2,st2,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,n2):
        if st2[i,4]<HOLE: keep[lab2==i]=1
    if extra is not None: keep[extra]=1
    m=keep.astype(np.float32)
    big=cv2.resize(m,(W*S,H*S),interpolation=cv2.INTER_CUBIC)
    big=cv2.GaussianBlur(big,(0,0),4.0)
    b=(big>0.5).astype(np.uint8)
    cs,_=cv2.findContours(b,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    out=[]
    for c in cs:
        if cv2.contourArea(c)<MINA*S*S*0.5: continue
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
casco=np.zeros((H,W),bool); casco[170:360,600:790]=True
# quitar estela original
cut=((xx<400)&(yy<545)&(yy>230))|((yy<318)&(xx<470)&(yy>230))
pw=np.zeros((H,W),np.uint8); cv2.fillPoly(pw,[np.array([(130,235),(590,240),(590,270),(470,305),(420,345),(395,385),(382,520),(130,545)],np.int32)],1)
layers['white']=layers['white']&(pw>0)
layers['red']=layers['red']&(xx<425)&(yy>330)&(yy<545)
layers['green']=layers['green']&(xx<395)&(yy>330)&(yy<545)
# rellenar la C de la placa
box=np.zeros((H,W),bool); box[420:515,675:750]=True
pw=(layers['white']&box).astype(np.uint8)
inv=(1-pw)[420:515,675:750].copy(); ff=inv.copy(); mm=np.zeros((ff.shape[0]+2,ff.shape[1]+2),np.uint8)
for (y0,x0) in [(0,0),(0,ff.shape[1]-1),(ff.shape[0]-1,0),(ff.shape[0]-1,ff.shape[1]-1)]:
    if ff[y0,x0]==1: cv2.floodFill(ff,mm,(x0,y0),2)
hole=(ff==1); sub=layers['white'][420:515,675:750]; sub[hole]=True
extra={'white':layers['white']&casco}
u=(layers['white']|layers['red']|layers['green']).astype(np.uint8)
u=cv2.morphologyEx(u,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))
inv=(1-u).astype(np.uint8); n2,lab2,st2,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n2):
    if st2[i,4]<4000: u[lab2==i]=1
u=u.astype(bool)&(yy<560)&(xx>380)
res={k:trace(v,extra.get(k)) for k,v in layers.items()}
res['sombra']=trace(u)
json.dump(res,open('crin.json','w'))
