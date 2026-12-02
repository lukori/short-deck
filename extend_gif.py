# Builds media/s5.mp4: the 4:3 GIF keeps its full height (the hand gesture is at the bottom); the missing width is added
# on the right, behind the number, as a mirrored, blurred and darkened continuation of the (already blurred) background.
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageFilter
im=Image.open('originals/s5.gif'); w,h=im.size; W=round(h*16/9); d=tempfile.mkdtemp()
x=np.arange(W)
mix=np.clip((x-(w-30))/34,0,1); mix=(mix*mix*(3-2*mix))[None,:,None]
dark=1-.45*np.clip((x-(w-30))/(W-w+30),0,1)[None,:,None]
for i in range(im.n_frames):
    im.seek(i); a=np.asarray(im.convert('RGB')).astype(float)
    c=np.concatenate([a,a[:,::-1][:,:W-w]],1)
    b=np.asarray(Image.fromarray(c.astype('uint8')).filter(ImageFilter.GaussianBlur(9))).astype(float)
    Image.fromarray(((c*(1-mix)+b*mix)*dark).astype('uint8')).save(f'{d}/{i:03d}.png')
subprocess.run(['ffmpeg','-v','error','-y','-framerate','25','-i',f'{d}/%03d.png','-vf','scale=1920:1080:flags=lanczos,unsharp=5:5:0.5:5:5:0.0,setsar=1,format=yuv420p','-c:v','libx264','-preset','slow','-crf','20','-movflags','+faststart','-an','media/s5.mp4'],check=True)
