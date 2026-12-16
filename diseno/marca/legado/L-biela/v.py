import numpy as np, cv2, json
from PIL import Image
S=4
a=np.array(Image.open('p1.png').convert('RGB')).astype(np.float32)
H,W,_=a.shape
a=cv2.resize(a,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); a=cv2.GaussianBlur(a,(0,0),S*0.4)
C={'w':[250,250,248],'g':[12,72,44],'o':[200,160,92]}
d=np.stack([np.linalg.norm(a-np.array(c),axis=2) for c in C.values()]); cls=np.argmin(d,0)
white=(cls==0).astype(np.uint8)
n,lab=cv2.connectedComponents(white)
border=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
logo=(~np.isin(lab,list(border))).astype(np.uint8)*255
green=((cls==1)*255).astype(np.uint8); gold=((cls==2)*255).astype(np.uint8)
# simplificar estrella: rellenar huecos chicos del dorado (tornillos, triángulo)
cs,h=cv2.findContours(gold,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
for i,c in enumerate(cs):
    if h[0][i][3]>=0 and cv2.contourArea(c)<320*S*S and c[:,0,1].max()<355*S:
        cv2.drawContours(gold,[c],-1,255,-1)
def P(m,minA=4,eps=1.3):
    cs,_=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); o=[]
    for c in cs:
        if cv2.contourArea(c)<minA*S*S: continue
        p=cv2.approxPolyDP(c,eps,True)[:,0,:]; o.append('M'+' L'.join(f'{x/S:.2f},{y/S:.2f}' for x,y in p)+'Z')
    return ' '.join(o)
# separar ícono (arriba) y texto (abajo): corte en y=355 (px originales)
cut=355*S
R={}
for name,m in (('base',logo),('g',green),('o',gold)):
    top=m.copy(); top[cut:]=0; bot=m.copy(); bot[:cut]=0
    R['ico_'+name]=P(top,40 if name=='base' else 4); R['txt_'+name]=P(bot,40 if name=='base' else 4)
R['w'],R['h'],R['cut']=W,H,355
json.dump(R,open('v.json','w')); print({k:len(v) for k,v in R.items() if isinstance(v,str)})
