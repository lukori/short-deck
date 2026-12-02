# Builds media/s3b.png: rice photo (419x266) at 75% of the width, background extended right and up so the number
# has empty room, then a fine colour ordered dither (2px dots) that hides the low resolution.
import numpy as np
from PIL import Image, ImageFilter
im=Image.open('originals/s3b.jpg').convert('RGB')
W,H=960,540; w=720; h=round(w*266/419); ox,oy=0,H-h
a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype(float)
# extension = strongly blurred edge colour, continued outwards
def smooth(v,r):
    k=np.ones(2*r+1)/(2*r+1); return np.stack([np.convolve(np.pad(v[:,c],r,'edge'),k,'valid') for c in range(3)],1)
out=np.zeros((H,W,3)); out[oy:,:w]=a
top=smooth(a[:6].mean(0),25); out[:oy,:w]=top[None]
right=smooth(out[:,w-10:w-3].mean(1),14); out[:,w-4:]=right[:,None]
# feather both seams
F=40
for k in range(F):
    t=(k/F)**1.5
    x=w-4-F+k; out[:,x]=out[:,x]*(1-t)+right*t
img=Image.fromarray(np.clip(out,0,255).astype('uint8')).filter(ImageFilter.UnsharpMask(2,70,2))
o=np.asarray(img).astype(float)
rng=np.random.default_rng(1); o+=rng.normal(0,3,(H,W,1))
B=np.array([[0,2],[3,1]])
for _ in range(2): B=np.block([[4*B,4*B+2],[4*B+3,4*B+1]])
th=(np.tile(B,(H//8+1,W//8+1))[:H,:W]+.5)/64-.5
L=6; st=255/(L-1)
q=np.clip(np.round(o/st+th[...,None]),0,L-1)*st
Image.fromarray(q.astype('uint8')).resize((1920,1080),Image.NEAREST).save('media/s3b.png',optimize=True)
