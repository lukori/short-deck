# Builds media/s5b.jpeg: crops the tube photo to 1500x1040 and extends the floor 175px on each side.
# Low frequencies come from the mirrored edge (continuous light), texture from another patch of floor (no visible symmetry).
import numpy as np
from PIL import Image, ImageFilter
im=Image.open('originals/s5b.jpg').convert('RGB')
full=np.asarray(im).astype(float)
blur=lambda a,r=35:np.asarray(Image.fromarray(np.clip(a,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)
# clone floor over the white wire at the right edge
x0,x1,y0,y1=1405,1500,325,410; h,w=y1-y0,x1-x0
m=np.zeros((h,w)); m[14:-14,14:]=1
m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(6))).astype(float)[...,None]/255
full[y0:y1,x0:x1]=full[y0:y1,x0:x1]*(1-m)+full[y0+110:y1+110,x0:x1]*m
Y,H,E,F=325,1040,175,50
c=full[Y:Y+H]
def ext(right):
    n=E+F
    src=full[60:60+H][::-1] if not right else full[200:200+H][::-1]
    if right:
        edge=c[:,-F-1:].copy(); low=np.concatenate([c[:,-F:],c[:,::-1][:,:E]],1); tex=src[:,-n:]
        ramp=np.clip(np.arange(n)/F,0,1)
    else:
        low=np.concatenate([c[:,:E][:,::-1],c[:,:F]],1); tex=src[:,:n]
        ramp=np.clip(np.arange(n)[::-1]/F,0,1)
    tex=np.clip(blur(low)+tex-blur(tex),0,255); r=ramp[None,:,None]
    return low*(1-r)+tex*r
L,R=ext(False),ext(True)
out=np.concatenate([L,c[:,F:-F],R],1)
Image.fromarray(np.clip(out,0,255).astype('uint8')).resize((1920,1081),Image.LANCZOS).crop((0,0,1920,1080)).filter(ImageFilter.UnsharpMask(2,40,2)).save('media/s5b.jpeg',quality=92)
