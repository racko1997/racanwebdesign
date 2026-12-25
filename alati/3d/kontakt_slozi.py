from PIL import Image
import cv2,numpy as np,os
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
i=cv2.imread('/home/claude/tri/out/kontakt.png')[:,:,:3].astype(np.float32); h,w=i.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); x=(x+.5)/w; y=(y+.5)/h
p=2.3; r=(np.abs((x-.5)/.5)**p+np.where(y<.62,(.62-y)/.62,0)**p)**(1/p); a=1-sm(.5,1,r)
B=np.array([0x19,0x12,0x0b],np.float32); k=sm(.42,.9,r)[...,None]; lum=i.max(2,keepdims=True); i=i*(1-k)+np.minimum(i,B*(1+lum/90))*k
P='/home/claude/app/public/kontakt.webp'; s_=Image.fromarray(np.dstack([i.clip(0,255).astype(np.uint8)[:,:,::-1],(a*255).round().astype(np.uint8)])); s_.save(P,quality=82,alpha_quality=100,method=6); s_.save(P[:-4]+'avif',quality=76,speed=3); print(os.path.getsize(P[:-4]+'avif')//1024,'KB avif'); print(os.path.getsize(P)//1024,'KB')
