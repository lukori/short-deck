# Builds Turing02.pdf from index.html: one page per view (each click-step is its own page).
# Videos become a still frame, the cover gets a link to the live interactive deck. Needs Google Chrome.
import base64, os, re, subprocess, tempfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
URL='https://lukori.github.io/short-deck/'
FRAMES={'media/s1.mp4':0,'media/s2.mp4':0,'media/s3.mp4':1.4,'media/s5.mp4':.7}  # second of the still frame
CHROME='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
tmp=tempfile.mkdtemp()
h=open('index.html').read()
def still(m):
    src=m.group(1); data=base64.b64decode(src.split(',',1)[1])
    name=next(k for k in FRAMES if open(k,'rb').read()==data)
    f=f'{tmp}/{os.path.basename(name)}.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(FRAMES[name]),'-i',name,'-frames:v','1','-q:v','2',f],check=True)
    return f'<img class="media" src="data:image/jpeg;base64,{base64.b64encode(open(f,"rb").read()).decode()}" alt="">'
h=re.sub(r'<video class="media" src="([^"]+)"[^>]*></video>',still,h)
h=h.replace('<div class="l2">luka</div>',f'<div class="l2">luka</div><a class="pdflink" href="{URL}">למצגת האינטראקטיבית</a>')
PRINT='''<style>
@page{size:1920px 1080px;margin:0}
html,body{height:auto;overflow:visible;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.slide{position:relative;width:1920px;height:1080px;opacity:1!important;visibility:visible!important;transition:none!important;break-after:page}
.slide *{transition:none!important}
#num{display:none}.txt .n{visibility:visible}
.txt{text-shadow:none!important} /* Chrome prints text-shadow as dark boxes */
.pdflink{position:absolute;top:100%;left:0;margin-top:1.6em;font:200 .34em/1 "Heebo",sans-serif;direction:rtl;color:#000;text-decoration:underline;text-underline-offset:.2em;text-decoration-thickness:1px}
</style>
<script>
// after the live deck has set itself up: one page per step of every slide
addEventListener('load',()=>setTimeout(async()=>{await document.fonts.ready;await fit();
for(const s of [...document.querySelectorAll('.slide')]){const n=steps(s).length;let prev=s;
for(let k=1;k<=n;k++){const c=s.cloneNode(true);c.classList.toggle('marked',steps(s).slice(0,k).includes('marks'));
c.querySelectorAll('.alt').forEach(a=>a.classList.toggle('on',+a.dataset.step<=k));prev.after(c);prev=c}}
document.title='done'},300));
</script>'''
h=h.replace('</body>',PRINT+'</body>')
open(f'{tmp}/print.html','w').write(h)
subprocess.run([CHROME,'--headless=new','--disable-gpu','--no-pdf-header-footer','--virtual-time-budget=8000','--window-size=1920,1080',
                f'--print-to-pdf={os.path.abspath("Turing02.pdf")}',f'file://{tmp}/print.html'],check=True,capture_output=True)
print('ok',os.path.getsize('Turing02.pdf'))
