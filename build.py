import base64, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# Each slide: media file, kind, text, style
slides=[
 dict(media='media/s1.mp4', kind='video', text='01', size='min(34vh,50vw)', pos='tr',
      sub=['well, the','jerk store','called...']),
]
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
# Left side bearing (em) of each line's first glyph, so every line's ink starts exactly where the 0 starts
LSB={'w':.0342,'j':.0913,'c':.0830}
def sub(s):
    if not s.get('sub'): return ''
    return '<div class="sub">'+''.join(f'<div style="margin-left:{-LSB[l[0]]}em">{l}</div>' for l in s['sub'])+'</div>'
sec=[]
for s in slides:
    mime='video/mp4' if s['kind']=='video' else 'image/'+s['media'].split('.')[-1]
    data=f"data:{mime};base64,{b64(s['media'])}"
    if s['kind']=='video':
        m=f'<video class="media" src="{data}" muted loop playsinline preload="auto"></video>'
    else:
        m=f'<img class="media" src="{data}" alt="">'
    sec.append(f'<section class="slide {s["pos"]}">{m}<div class="txt" style="font-size:{s["size"]}">{s["text"]}{sub(s)}</div></section>')
FONT=b64('fonts/RobotoMono-ExtraLight.ttf')
html='''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>מצגת</title>
<style>
@font-face{font-family:"Roboto Mono";font-weight:200;font-style:normal;src:url(data:font/ttf;base64,'''+FONT+''') format("truetype")}
*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#000;overflow:hidden;cursor:none}
.slide{position:fixed;inset:0;opacity:0;visibility:hidden;transition:opacity .5s ease,visibility .5s;overflow:hidden;background:#000}
.slide.on{opacity:1;visibility:visible}
.media{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.txt{position:absolute;color:#fff;font-family:"Roboto Mono",ui-monospace,Menlo,Consolas,monospace;font-weight:200;line-height:1;text-shadow:0 2px 24px rgba(0,0,0,.35);direction:ltr}
.center .txt{left:50%;top:50%;transform:translate(-50%,-50%);text-align:center;white-space:nowrap}
/* tr: top right. Offsets come from the font's ink bounds: top/right put the ink 7vh from both edges;
   .sub is sized so "well, the" spans from the left edge of 0 to the right edge of 1 */
.tr .txt{top:calc(7vh - .1673em);right:calc(7vh - .2451em);text-align:left;white-space:nowrap}
.tr .sub{font-size:.16531em;line-height:1.15;margin:-.345em 0 0 .48737em;width:0}
</style></head><body>
'''+'\n'.join(sec)+'''
<script>
const S=[...document.querySelectorAll('.slide')];let i=0;
function show(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,k)=>{s.classList.toggle('on',k===i);const v=s.querySelector('video');if(v){if(k===i){v.currentTime=0;v.play().catch(()=>{})}else v.pause()}});location.hash=i+1}
const next=()=>show(i+1),prev=()=>show(i-1);
addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){e.preventDefault();next()}
else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();prev()}
else if(e.key==='f'||e.key==='F'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
else if(e.key==='Home')show(0);else if(e.key==='End')show(S.length-1)});
addEventListener('click',e=>{e.clientX<innerWidth/3?prev():next()});
let x0=null;addEventListener('touchstart',e=>x0=e.touches[0].clientX);
addEventListener('touchend',e=>{if(x0===null)return;const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50)(d<0?next:prev)();x0=null});
show((parseInt(location.hash.slice(1))||1)-1);
</script></body></html>'''
open('index.html','w').write(html)
