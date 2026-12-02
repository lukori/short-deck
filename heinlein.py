# Slide 04 paragraph (text and style from the Haifa deck) with Luka's marks, revealed by the 'marks' step.
# [y|text|css] yellow highlight, [o|...] orange, / = red slash at this point, {..} = red text
import re
LINES=[
 '“A human being should be able to [y|change a diaper,|--r:-.15em], plan/ an',
 'inva/sion, [y|butcher a hog,|--r:-.1em;--b:-.02em] conn/ a ship, design a b/uilding, [o|write|--t:.0em;--r:-.2em;--b:.0em]',
 '[o|a sonnet|--l:-.5em;--r:.12em;--t:.5em;--b:-.22em], balance ac/counts, [y|build a wall|--r:.55em], [y|set a bone|--r:.3em], [y|comfort|--t:.25em;--r:.1em]',
 '[y|the dying|--l:-.25em;--r:.5em;--t:.5em;--b:-.16em], take o/rders, give ord/ers, coope/rate, act alo/ne,',
 'solve eq/uations, analyze/ a new problem, [y|pitch manure,|--r:-.25em;--b:-.1em]',
 'program a/ computer, [y|cook a tasty meal|--r:.5em;--t:.2em], [y|fight efficiently|--r:.1em;--t:.35em], [y|die|--r:-.5em;--t:.3em;--b:-.1em]',
 '[y|gallantly|--l:-.45em;--r:.35em;--t:.55em;--b:-.25em]. {Specialization is for insects}.”',
]
LINES[0]=LINES[0].replace('|--r:-.15em],','|--r:-.15em]')
# slash geometry, one per slash in reading order: width, height, dx, dy (em)
SL=[(1.25,1.15,.1,-.25),(1.4,1.2,-.05,-.05),(1.1,1.1,.1,-.02),(1.25,1.3,0,.05),(1.15,1.05,0,0),(.8,.95,0,.02),(1.3,1.45,.05,.05),(1,1.1,.05,0),(1.1,1.2,0,-.02),(.9,1,-.05,.05),(.8,1,0,.1),(1.1,1.25,.15,.0)]
def html():
    n=[0];k=[0]
    def delay():
        n[0]+=1; return f'--d:{n[0]*70}ms'
    def slash():
        w,h,dx,dy=SL[k[0]]; k[0]+=1
        bow=3 if k[0]%2 else -2
        return (f'<i class="sl" style="{delay()}"><svg viewBox="0 0 100 100" preserveAspectRatio="none" style="width:{w}em;height:{h}em;left:{dx-w/2:.3f}em;top:{dy-h+.12:.3f}em">'
                f'<path d="M2 98 Q{48+bow} {52+bow} 98 2" pathLength="1" vector-effect="non-scaling-stroke"/></svg></i>')
    def line(t):
        out=''
        for p in re.split(r'(\[[yo]\|[^\]]*\]|/|\{[^}]*\})',t):
            if not p: continue
            if p=='/': out+=slash()
            elif p[0]=='[':
                c,x,*st=p[1:-1].split('|'); out+=f'<span class="hl {c}" style="{delay()};{st[0] if st else ""}">{x}</span>'
            elif p[0]=='{': out+=f'<span class="red">{p[1:-1]}</span>'
            else: out+=p
        return f'<div>{out}</div>'
    body=''.join(line(l) for l in LINES)
    return f'<div class="heinlein"><div class="quote">{body}</div><div class="by"><span class="hl y" style="{delay()};--l:-.9em;--r:-.9em;--t:-.35em;--b:-.45em">― Robert A. Heinlein</span></div></div>'
CSS='''
.page{background:#fff}.page .txt{color:#000;text-shadow:none}
.heinlein{position:absolute;left:5vw;top:50%;transform:translateY(-50%);direction:ltr;text-align:left;font-family:Arial,Helvetica,sans-serif;font-size:2.25vw;white-space:nowrap;color:#000;isolation:isolate}
.heinlein .quote{font-weight:700;line-height:1.38}
.heinlein .by{font-size:.55em;margin-top:1.4em;text-align:right;padding-right:1em}
.heinlein .red{color:#f14014}
.hl{position:relative}
.hl::before{content:"";position:absolute;z-index:-1;left:var(--l,-.08em);right:var(--r,0em);top:var(--t,.08em);bottom:var(--b,.02em);border-radius:.18em .35em .22em .4em/.3em .2em .35em .15em;transform:rotate(-.6deg) skewX(-5deg);clip-path:inset(0 100% 0 0);transition:clip-path .28s ease-out}
.hl.y::before{background:linear-gradient(93deg,#dfe94a,#e8f23c 12%,#e2ec3f 85%,#d3de3a)}
.hl.o::before{background:linear-gradient(93deg,#ff8f4d,#ff9a5c 20%,#ff8c47)}
.marked .hl::before{clip-path:inset(0 0 0 0);transition-delay:var(--d)}
.by .hl::before{clip-path:none} /* the name is highlighted from the start */
.sl{position:relative;display:inline-block;width:0;height:0}
.sl svg{position:absolute;overflow:visible}
.sl path{fill:none;stroke:#d8321f;stroke-width:.21vw;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;opacity:0;transition:stroke-dashoffset .2s ease-in,opacity 0s .2s}
.marked .sl path{stroke-dashoffset:0;opacity:1;transition:stroke-dashoffset .2s ease-in var(--d),opacity 0s var(--d)}
'''
