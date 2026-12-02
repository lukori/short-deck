# Builds media/s2b.jpeg: boy grid + darkened top right tile + the AI screenshot in 'darken' mode (matched to Luka's reference).
# Baked rather than CSS mix-blend-mode: on P3 screens the browser blends in P3 and the yellow highlight disappears on the wall.
import subprocess, tempfile, numpy as np
from PIL import Image
t=tempfile.mktemp('.png')
subprocess.run(['ffmpeg','-v','error','-y','-i','originals/s2b.jpg','-vf','scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.6:5:5:0.0,format=gbrp,drawbox=x=1325:y=0:w=595:h=352:color=0x0c1005@0.74:t=fill,format=rgb24',t],check=True)
W,H=2880,1620
base=np.asarray(Image.open(t).convert('RGB').resize((W,H),Image.LANCZOS)).copy()
o=Image.open('originals/s2c.jpg').convert('RGB'); w=round(W*.512); o=o.resize((w,round(w*o.size[1]/o.size[0])),Image.LANCZOS)
x,y=round(W*.2435),round(H*.3822); q=np.asarray(o); h=q.shape[0]
base[y:y+h,x:x+w]=np.minimum(base[y:y+h,x:x+w],q)
Image.fromarray(base).save('media/s2b.jpeg',quality=90,subsampling=0)
