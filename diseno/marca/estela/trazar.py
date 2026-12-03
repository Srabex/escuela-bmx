import cv2, numpy as np
im=cv2.imread('ref-gemini.png')[:, :, ::-1].astype(int)
X0,Y0,X1,Y1=170,180,800,650
im=im[Y0:Y1,X0:X1]
R,G,B=im[...,0],im[...,1],im[...,2]
lum=im.mean(2)
fg=lum>70
white=(R>200)&(G>200)&(B>190)
red=(R>170)&(G<120)&(B<120)
gold=fg&~white&~red
H,W=fg.shape
yy,xx=np.mgrid[0:H,0:W]; X=xx+X0; Y=yy+Y0
bike=np.zeros_like(fg)
for cx,cy,rr in [(410,556,90),(710,556,92)]:
    bike|=(X-cx)**2+(Y-cy)**2<rr**2
# zona de cuadro y manubrio (debajo del jinete, adelante)
pts=np.array([[600-X0,330-Y0],[720-X0,330-Y0],[730-X0,480-Y0],[560-X0,560-Y0],[470-X0,600-Y0],[400-X0,600-Y0],[470-X0,520-Y0],[560-X0,470-Y0]],np.int32)
zone=np.zeros((H,W),np.uint8); cv2.fillPoly(zone,[pts],1)
np.save('masks.npy',np.stack([fg,white,red,gold,bike,zone.astype(bool)]))
vis=np.zeros((H,W,3),np.uint8); vis[gold]=(200,160,80); vis[white]=(255,255,255); vis[red]=(230,40,40)
vis[bike&fg]=(60,60,200); vis[(zone>0)&fg&~bike]=(60,200,200)
cv2.imwrite('/tmp/m.png',vis[:,:,::-1])
