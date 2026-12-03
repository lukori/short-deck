import base64, os, heinlein
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# Each slide: media file, kind, text, style
slides=[
 # number keys and the URL hash use the slide's text ('02' -> 2); slides without a number give their own 'key'
 dict(kind='html', html='<div class="cover"><div>Turing<span class="sup">02</span></div><div class="l2">luka</div></div>', text='', key='0', size='1px', pos='coverpage'),
 dict(kind='html', html='''<svg class="venn" viewBox="-22 -18.69 44 42"><g><circle cx="8" cy="-4.62" r="13"/><circle cx="-8" cy="-4.62" r="13"/><circle cx="0" cy="9.24" r="13"/></g>
<text x="13.4" y="-7.6">עולם</text><text x="13.4" y="-2.8">פיזי</text><text x="-13.4" y="-7.6">עולם</text><text x="-13.4" y="-2.8">רגשי</text><text x="0" y="16.3">שכל</text></svg>''',
      text='', key='0.5', size='1px', pos='coverpage'),
 dict(media='media/s1.mp4', kind='video', text='01', size='min(34vh,50vw)', pos='tr',
      sub=['well, the','jerk store','called...'],
      # steps: each click does the next step before moving on. 'freeze' stops the video; a file name fades that image in under the same text
      steps=['media/s1b.jpeg']),
 dict(media='media/s2.mp4', kind='video', text='02', size='min(34vh,50vw)', pos='tr',
      sub=['איזהו גיבור'], rtl=True, steps=['media/s2b.jpeg'],
      noshade=True),  # the top right tile is darkened in the image itself
 dict(media='media/s3.mp4', kind='video', text='03', size='min(34vh,50vw)', pos='tr',
      sub=['stop','cleansing','my aura'], ltr=True, shade=True, steps=['media/s3b.png']),
 dict(kind='html', html=heinlein.html(), text='04', size='min(34vh,50vw)', pos='tr page',
      sub=['specialisation','is for insects'], ltr=True, steps=['marks']),  # 'marks' draws the highlights and slashes
 dict(media='media/s5.mp4', kind='video', text='05', size='min(34vh,50vw)', pos='tr',
      sub=['פגישת ההנחייה'], rtl=True, steps=['media/s5b.jpeg']),
 dict(media='media/s6.jpeg', kind='img', text='06', size='min(34vh,50vw)', pos='tr',
      sub=['לא לוקחים','מפתח של חביתוש'], rtl=True, steps=['media/s6b.jpeg']),
]
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
# Left side bearing (em) of each line's first glyph, so every line's ink starts exactly where the 0 starts
LSB={'w':.0342,'j':.0913,'c':.0830}
def sub(s):
    if not s.get('sub'): return ''
    if s.get('rtl') or s.get('ltr'): return f'<div class="sub fit {"rtl" if s.get("rtl") else "ltr"}">'+''.join(f'<div>{l}</div>' for l in s['sub'])+'</div>'
    return '<div class="sub">'+''.join(f'<div style="margin-left:{-LSB[l[0]]}em">{l}</div>' for l in s['sub'])+'</div>'
def steps_attr(s): return ' data-steps="'+' '.join(x if x in ('freeze','marks') else 'img' for x in s.get('steps',[]))+'"'
def alts(s): return ''.join(f'<div class="alt{" noshade" if s.get("noshade") else ""}" data-step="{n}"><img class="media" src="data:image/{x.split('.')[-1]};base64,{b64(x)}" alt=""></div>' for n,x in enumerate(s.get('steps',[]),1) if x not in ('freeze','marks'))
sec=[]
for s in slides:
    if s['kind']=='html': m=s['html']
    else:
        mime='video/mp4' if s['kind']=='video' else 'image/'+s['media'].split('.')[-1]
        data=f"data:{mime};base64,{b64(s['media'])}"
        m=f'<video class="media" src="{data}" muted loop playsinline preload="auto"></video>' if s['kind']=='video' else f'<img class="media" src="{data}" alt="">'
    sec.append(f'<section class="slide {s["pos"]}" data-k="{s.get('key') or int(s['text'])}"{steps_attr(s)}>{m}{'<div class="shade"></div>' if s.get("shade") else ""}{alts(s)}<div class="txt" style="font-size:{s["size"]}"><span class="n">{s["text"]}</span>{sub(s)}</div></section>')
HEB=b64('fonts/Heebo-Hebrew-VF.woff2')
FONT=b64('fonts/RobotoMono-ExtraLight.ttf')
html='''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>מצגת</title>
<style>
@font-face{font-family:"Roboto Mono";font-weight:200;font-style:normal;src:url(data:font/ttf;base64,'''+FONT+''') format("truetype")}
@font-face{font-family:"Heebo";font-weight:100 900;src:url(data:font/woff2;base64,'''+HEB+''') format("woff2")}
*{margin:0;padding:0;box-sizing:border-box}
html,body{height:100%;background:#000;overflow:hidden;cursor:none}
.slide{position:fixed;inset:0;opacity:0;visibility:hidden;transition:opacity .5s ease,visibility .5s;overflow:hidden;background:#000}
.slide.on{opacity:1;visibility:visible}
.media{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
/* alt: image shown by a later step, with a soft dark corner behind the text */
.alt{position:absolute;inset:0;opacity:0;transition:opacity .5s ease}.alt.on{opacity:1}
.alt::after,.shade{content:"";position:absolute;inset:0;background:radial-gradient(ellipse 65vw 90vh at 100% 0,rgba(0,0,0,.5),rgba(0,0,0,.32) 45%,transparent)}
.alt.noshade::after{display:none}
.txt{position:absolute;color:#fff;font-family:"Roboto Mono",ui-monospace,Menlo,Consolas,monospace;font-weight:200;line-height:1;text-shadow:0 2px 24px rgba(0,0,0,.35);direction:ltr}
.center .txt{left:50%;top:50%;transform:translate(-50%,-50%);text-align:center;white-space:nowrap}
/* tr: top right. The digits' cells sit in the same place on every slide; a 5 (widest) ends 7vh from the right edge, same as the top margin.
   Slide 1 .sub: "well, the" spans from the left edge of 0 to the right edge of 1. Hebrew .sub.rtl is fitted by fit() */
.tr .txt{top:calc(7vh - .1673em);right:calc(7vh - .0723em);text-align:left;white-space:nowrap}
.tr .sub{font-size:.16531em;line-height:1.15;margin:-.345em 0 0 .48737em;width:0}
.tr .sub.fit.ltr{margin:0;line-height:1.1}
.tr .sub.rtl{font-family:"Heebo","Roboto Mono",sans-serif;direction:rtl;text-align:right;margin:0 0 0 auto;line-height:1.1}
'''+heinlein.CSS+'''/* the visible number is one fixed pair of reels above all slides (#num); the number inside each slide only keeps the layout */
.txt .n{visibility:hidden}
#num{position:fixed;font-size:min(34vh,50vw);top:calc(7vh - .1673em);right:calc(7vh - .0723em);display:flex;direction:ltr;height:1em;pointer-events:none;color:#fff;font-family:"Roboto Mono",ui-monospace,Menlo,monospace;font-weight:200;line-height:1;filter:drop-shadow(0 2px 12px rgba(0,0,0,.35));transition:opacity .4s,color .4s,filter .4s}
#num.dark{color:#000;filter:drop-shadow(0 2px 12px rgba(0,0,0,0))}#num.off{opacity:0}
#num i{font-style:normal;width:.6001em;height:1em;overflow:hidden;-webkit-mask:linear-gradient(transparent .1em,#000 .16em,#000 .9em,transparent .97em);mask:linear-gradient(transparent .1em,#000 .16em,#000 .9em,transparent .97em)}
#num b{display:block;font-weight:200}#num b span{display:block;height:1em}
#num.ready b{transition:transform .75s cubic-bezier(.25,.9,.25,1) .12s}
@media (prefers-reduced-motion:reduce){#num.ready b{transition:none}}
/* cover: the word Turing is centred on screen, 02 hangs as a superscript; luka starts at the T's ink */
/* Venn: 1 svg unit = 1vh; text 4.6vh (cover is 5.6vh), line weight matches the letters */
.venn{position:absolute;left:50%;top:50%;width:min(44vh,90vw);transform:translate(-50%,-50%);direction:rtl}
.venn circle{fill:none;stroke:#000;stroke-width:.2}.venn text{font:200 4.6px "Heebo",sans-serif;text-anchor:middle;fill:#000}
.coverpage{background:#fff}.coverpage .txt{display:none}
.cover{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);direction:ltr;text-align:left;white-space:nowrap;color:#000;font:200 min(5.6vh,9vw)/1.3 "Roboto Mono",ui-monospace,Menlo,monospace}
.cover>div{position:relative}
.cover .sup{position:absolute;left:100%;top:0;font-size:.5em;line-height:1;transform:translateY(.3em);margin-left:.08em}
.cover .l2{margin-left:-.062em}
</style></head><body>
'''+'\n'.join(sec)+'''
<div id="num" class="off">'''+2*('<i><b>'+''.join(f'<span>{d}</span>' for d in range(10))+'</b></i>')+'''</div>
<script>
// number reels: digits roll up going forward, down going back
const N=document.getElementById('num'),R=[...N.querySelectorAll('b')];
function roll(s){const t=s.querySelector('.n').textContent.trim();N.classList.toggle('off',!t);
N.classList.toggle('dark',s.matches('.page,.coverpage'));
[...(t||'00')].forEach((d,k)=>R[k].style.transform=`translateY(-${d}em)`)}
const S=[...document.querySelectorAll('.slide')];let i=0;const byKey=k=>S.findIndex(s=>s.dataset.k===k);
function show(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,k)=>{s.classList.toggle('on',k===i);const v=s.querySelector('video');if(v){if(k===i){if(!s.step&&v.paused){v.currentTime=0;v.play().catch(()=>{})}}else v.pause()}});location.hash=S[i].dataset.k;roll(S[i])}
// Each slide walks through its data-steps before moving on; going back undoes them one by one.
const steps=s=>s.dataset.steps?s.dataset.steps.split(' '):[];
function setStep(s,n){s.step=n;s.classList.toggle('marked',steps(s).slice(0,n).includes('marks'));const v=s.querySelector('video');
if(v){if(steps(s).slice(0,n).includes('freeze'))v.pause();else v.play().catch(()=>{})}
s.querySelectorAll('.alt').forEach(a=>a.classList.toggle('on',+a.dataset.step<=n))}
// moving forward always enters a slide at its first view
const next=()=>{const s=S[i],n=s.step||0;if(n<steps(s).length)setStep(s,n+1);else if(S[i+1]){setStep(S[i+1],0);show(i+1)}};
const prev=()=>{const s=S[i],n=s.step||0;n>0?setStep(s,n-1):show(i-1)};
addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){e.preventDefault();next()}
else if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){e.preventDefault();prev()}
else if(e.key==='f'||e.key==='F'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
// number keys jump to the first view of that slide, with its steps undone
else if(/^[0-9]$/.test(e.key)&&byKey(e.key)>=0&&!e.ctrlKey&&!e.metaKey&&!e.altKey){const n=byKey(e.key),s=S[n];setStep(s,0);const v=s.querySelector('video');if(v)v.currentTime=0;show(n)}
else if(e.key==='Home')show(0);else if(e.key==='End')show(S.length-1)});
addEventListener('click',e=>{e.clientX<innerWidth/3?prev():next()});
let x0=null;addEventListener('touchstart',e=>x0=e.touches[0].clientX);
addEventListener('touchend',e=>{if(x0===null)return;const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50)(d<0?next:prev)();x0=null});
// Lockup (Hebrew or English): the longest line spans exactly the width of the number (ink edge to ink edge), capped at MAX for very short text.
async function fit(){const MAX=.3,GAP=.12,LH=1.1;
await Promise.all([document.fonts.load('200 99px Heebo','א'),document.fonts.load('200 99px "Roboto Mono"','0')]);
const c=document.createElement('canvas').getContext('2d');c.textAlign='left';
const m=(f,t)=>{c.font='200 1000px '+f;const x=c.measureText(t);return {l:-x.actualBoundingBoxLeft/1000,r:x.actualBoundingBoxRight/1000,w:x.width/1000,a:x.fontBoundingBoxAscent/1000,d:x.fontBoundingBoxDescent/1000}};
document.querySelectorAll('.sub.fit').forEach(el=>{const n=m('"Roboto Mono"',el.parentNode.firstChild.textContent.trim());
const rtl=el.classList.contains('rtl'),L=[...el.children].map(d=>m(rtl?'Heebo,"Roboto Mono"':'"Roboto Mono"',d.textContent));
const k=Math.min(MAX,(n.r-n.l)/Math.max(...L.map(x=>x.r-x.l)));
el.style.fontSize=k+'em';if(rtl){el.style.marginRight=(n.w-n.r)/k+'em';L.forEach((x,j)=>el.children[j].style.marginRight=-(x.w-x.r)+'em')}
else{el.style.marginLeft=n.l/k+'em';L.forEach((x,j)=>el.children[j].style.marginLeft=-x.l+'em')}
// number's ink ends at .8985em of its 1em box; Hebrew letters are .576em tall, Latin x-height .528 and ascender .75, on a baseline centred in LH
const top=LH/2+(L[0].a-L[0].d)/2-(rtl?.576:.75);
el.style.marginTop=((.8985+GAP-1)/k-top)+'em'})}
fit();
show(Math.max(0,byKey(location.hash.slice(1))));
requestAnimationFrame(()=>requestAnimationFrame(()=>N.classList.add('ready')));
</script></body></html>'''
open('index.html','w').write(html)
