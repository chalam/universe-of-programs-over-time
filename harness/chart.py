"""Draw the charts as SVG (used by the page) and PNG. Reads results/summary.json (run count.py and stats.py first).
   python3 harness/chart.py            writes charts/lines.svg, charts/tokens.svg and PNGs (PNGs need Playwright's Chromium)"""
import json,math,os,subprocess,sys
from html import escape
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROG=[('editor','Text editor'),('payroll','Payroll report'),('sort','Sort'),('primes','Primes'),('hello','Hello')]
W,H=1180,660; L,RT,T,B=128,60,170,52
EX=json.load(open(f'{R}/results/extra.json'))
def load(): return json.load(open(f'{R}/results/summary.json'))
FAM=[['f2','f90'],['lisp15','cl'],['cob60','cob85'],['hs10','hs98'],['py0','py3'],['js1','es6'],['j10','j17']]
def arrow(a,b,c,dots=(),r=10,h=12):
    """A straight arrow from dot a to dot b, as shapes (SVG markers fail when two charts share ids). When another dot
    would hide the head, the head sits further back on the line. Too short for a head: a plain line."""
    d=math.hypot(b[0]-a[0],b[1]-a[1]); ux,uy=((b[0]-a[0])/d,(b[1]-a[1])/d) if d else (1,0); w=h*.5
    at=lambda k:(b[0]-ux*k,b[1]-uy*k)          # the point k before b
    if d<2*r+h: return f'<path class="{c}" d="M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}"/>'
    clear=lambda k:all(math.hypot(at(k+i)[0]-x,at(k+i)[1]-y)>14 for x,y in dots if (x,y) not in(a,b) for i in(0,h/2,h))
    k=next((k for k in range(r,int(d-r-h),2) if clear(k)),r)
    t,e=at(k),at(k+h); z=e if k==r else b      # the line stops at the head, or runs on to b
    return f'<path class="{c}" d="M{a[0]:.1f} {a[1]:.1f}L{z[0]:.1f} {z[1]:.1f}"/><path class="{c}-h" d="M{t[0]:.1f} {t[1]:.1f}L{e[0]-uy*w:.1f} {e[1]+ux*w:.1f}L{e[0]+uy*w:.1f} {e[1]-ux*w:.1f}z"/>'
def svg(D,m,show='typ'):
    ks=sorted(D,key=lambda k:D[k]['year']); lo,hi=(0.85,700) if m=='lines' else (1.7,2000)
    X=lambda y:L+14+(y-1955)/(2026-1955)*(W-L-RT-62)
    Y=lambda v:T+(math.log(hi)-math.log(v))/(math.log(hi)-math.log(lo))*(H-T-B)
    xs={}; 
    for k in ks:                       # languages of the same year sit side by side
        x=X(D[k]['year']); 
        while any(abs(x-q)<9 for q in xs.values()): x+=9
        xs[k]=x
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="{"Lines" if m=="lines" else "Tokens"} needed for five programs in each language, by year, log scale">']
    dec=[10**i for i in range(4) if lo<=10**i<=hi]
    # green-bar bands, one per doubling
    v=1; i=0
    while v<hi:
        a,b=max(v,lo),min(v*2,hi)
        if i%2==0 and b>a: o.append(f'<rect class="band" x="{L}" y="{Y(b):.1f}" width="{W-L-RT}" height="{Y(a)-Y(b):.1f}"/>')
        if v>=lo: o.append(f'<text class="tick" x="{W-RT+6}" y="{Y(v)+4:.1f}">{v}</text>')
        v*=2; i+=1
    for y in range(1960,2030,10): o.append(f'<text class="tick" x="{X(y):.1f}" y="{H-B+24}" text-anchor="middle">{y}</text><line class="ax" x1="{X(y):.1f}" x2="{X(y):.1f}" y1="{H-B}" y2="{H-B+6}"/>')
    o.append(f'<line class="ax" x1="{L}" x2="{W-RT}" y1="{H-B}" y2="{H-B}"/>')
    o.append(f'<text class="cue" x="{W-RT-4}" y="{H-6}" text-anchor="end">newer →</text><text class="cue" x="{W-3}" y="{T-8}" text-anchor="end">↓ fewer</text>')
    mark=len(o)
    # names spread over the top, with leaders
    n=len(ks); gap=(W-L-RT-30)/(n-1)
    want=[xs[k] for k in ks]; pos=want[:]; mn=25
    for _ in range(400):
        for i in range(n-1):
            d=mn-(pos[i+1]-pos[i])
            if d>0: pos[i]-=d/2; pos[i+1]+=d/2
        pos[0]=max(pos[0],L+4); pos[-1]=min(pos[-1],W-RT-4)
    for k,p in zip(ks,pos):
        cl=' me' if k=='claude' else ''
        o.append(f'<path class="lead" d="M{p:.1f} {T-34}V{T-26}L{xs[k]:.1f} {T-4}V{H-B}"/><text class="lang{cl}" transform="translate({p+4:.1f} {T-40}) rotate(-62)">{escape(D[k]["name"])}</text>')
    val=lambda k,q: None if (m=='tokens' and k=='mc704') else (D[k][m+'_gm4'] if q=='typ' else D[k][m][q])
    for q,_ in PROG+[('typ','')]:      # one layer per measure; the page shows one at a time over the small dots
        off='' if q==show else ' hidden=""'; o.append(f'<g class="layer" data-q="{q}"{off}>')
        dots=[(xs[k],Y(val(k,q))) for k in ks if val(k,q)]
        for f in FAM:                  # join versions of the same language only
            pts=[(xs[k],Y(val(k,q))) for k in f if val(k,q)]
            if len(pts)>1: o.append(arrow(*pts,'typ',dots))
        for k in ks:
            if val(k,q) is None: continue
            y=Y(val(k,q)); o.append(f'<circle class="td{" me" if k=="claude" else ""}" cx="{xs[k]:.1f}" cy="{y:.1f}" r="7"/>')
        for k in ks:                   # values beside the dots that carry the story
            if val(k,q) is None or k not in ('mc704','sap','f2','cob60','c','cob85','js1','py3','j17','claude'): continue
            y=Y(val(k,q)); up=k not in('py3','claude','sap'); left=k in('mc704','claude','f2') and k!='mc704'
            if k=='sap': o.append(f'<text class="val" x="{xs[k]+12:.1f}" y="{y+5:.1f}">{val(k,q):.0f}</text>'); continue
            if k=='mc704': o.append(f'<text class="val" x="{xs[k]:.1f}" y="{y+24:.1f}" text-anchor="middle">{val(k,q):.0f}</text>'); continue
            if k=='claude': o.append(f'<text class="val" x="{xs[k]-13:.1f}" y="{y+5:.1f}" text-anchor="end">You type: {val(k,q):.0f}</text>'); continue
            o.append(f'<text class="val" x="{xs[k]:.1f}" y="{y-13 if up else y+25:.1f}" text-anchor="middle">{val(k,q):.0f}</text>')
        w=EX['claude_wrote'][m+'_gm4'] if q=='typ' else EX['claude_wrote'][m][q]; y=Y(w); x=xs['claude']   # what the prompt turned into
        if q!='hello': o.append(arrow((x,Y(val('claude',q))),(x,y),'turn')+f'<circle class="wrote" cx="{x:.1f}" cy="{y:.1f}" r="6"/><text class="val" x="{x:.1f}" y="{y-31:.1f}" text-anchor="middle">Claude writes</text><text class="val" x="{x:.1f}" y="{y-14:.1f}" text-anchor="middle">Python: {w:.0f}</text>')
        o.append('</g>')
    for k in ks:
        if val(k,'typ') is None: o.append(f'<text class="tick" transform="translate({xs[k]+4:.1f} {(T+H-B)/2:.0f}) rotate(-90)" text-anchor="middle">not comparable</text>'); continue
        o.insert(mark,f'<line class="span" x1="{xs[k]:.1f}" x2="{xs[k]:.1f}" y1="{Y(val(k,"editor")):.1f}" y2="{Y(val(k,"hello")):.1f}"/>'+''.join(f'<circle class="pd" cx="{xs[k]:.1f}" cy="{Y(val(k,q)):.1f}" r="3.2"/>' for q,_ in PROG))
    f=next(k for k in ks if val(k,'typ')); ys=[]
    for q,n_ in PROG:
        y=Y(val(f,q))
        if ys and y-ys[-1]<17: y=ys[-1]+17
        ys.append(y); o.append(f'<text class="pl" x="{L-10}" y="{y+4:.1f}" text-anchor="end">{n_}</text>')
    for i,k in enumerate(ks):          # hover targets
        a=(xs[ks[i-1]]+xs[k])/2 if i else L; b=(xs[ks[i+1]]+xs[k])/2 if i<n-1 else W-RT
        o.append(f'<rect class="hit" data-k="{k}" tabindex="0" x="{a:.1f}" y="{T-4}" width="{b-a:.1f}" height="{H-T-B+4}" fill="transparent"/>')
    o.append('</svg>'); return ''.join(o)
CSS='''.layer[hidden]{display:none}.chart{display:block;width:100%;height:auto;font-family:"IBM Plex Sans",Arial,sans-serif}.band{fill:var(--bar)}.tick{fill:var(--mute);font-size:13px}.ax{stroke:var(--mute);stroke-width:1}
.lead{fill:none;stroke:var(--line);stroke-width:1}.lang{fill:var(--ink);font-size:14px}.lang.me{font-weight:700}.pd{fill:var(--faint)}.pl{fill:var(--mute);font-size:14px}
.span{stroke:var(--faint);stroke-width:1.5}.typ{fill:none;stroke:var(--typ);stroke-width:3;stroke-linejoin:round}.typ-h{fill:var(--typ)}.turn{fill:none;stroke:var(--me);stroke-width:3;stroke-dasharray:5 4}.turn-h{fill:var(--me)}.cue{fill:var(--ink);font-size:14px}.td{fill:var(--typ);stroke:var(--bg);stroke-width:2}.td.me{fill:var(--me)}.wrote{fill:var(--bg);stroke:var(--me);stroke-width:3}.val{fill:var(--ink);font-size:14px;font-weight:600;paint-order:stroke;stroke:var(--bg);stroke-width:4px;stroke-linejoin:round}'''
LIGHT='--bg:#fff;--ink:#17211b;--mute:#56635b;--line:#c9d3cc;--faint:#97a59c;--bar:#e3f2e4;--typ:#1f5fd0;--me:#e2521b'
if __name__=='__main__':
    D=load(); page=[]
    for m,t,s in (('lines','Lines needed to write the same five programs, by year of the language','Large dot: typical program (geometric mean of the four larger ones). Small dots: each program. Blue arrows: older to newer version of one language. Orange arrow: not time, but the prompt you type turning into the Python that Claude writes. Log scale.'),('tokens','The same programs counted in tokens instead of lines','Tokens are names, numbers, operators and punctuation. Large dot: typical program. Small dots: each program. Blue arrows: older to newer version of one language. Orange arrow: not time, but the prompt you type turning into the Python that Claude writes. Log scale.')):
        s_=svg(D,m); open(f'{R}/charts/{m}.svg','w').write(s_.replace('<svg ',f'<svg style="{LIGHT}" ',1).replace('>',f'><style>{CSS}</style>',1))
        page.append((m,f'<!DOCTYPE html><meta charset=utf-8><style>:root{{{LIGHT}}}body{{margin:0;padding:26px 30px 18px;width:1240px;box-sizing:border-box;font-family:"IBM Plex Sans",Arial,sans-serif;color:var(--ink);background:#fff}}h1{{font-size:27px;margin:0 0 4px}}p{{margin:0 0 6px;color:var(--mute);font-size:16px}}{CSS}</style><h1>{t}</h1><p>{s}</p>{s_}'))
    if '--svg' in sys.argv: sys.exit()
    for m,h in page: open(f'{R}/charts/_{m}.html','w').write(h)
    js="const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:700},deviceScaleFactor:2});for(const m of ['lines','tokens']){await p.goto('file://'+process.argv[1]+'/charts/_'+m+'.html');await p.screenshot({path:process.argv[1]+'/charts/'+m+'.png',fullPage:true})}await b.close()})()"
    subprocess.run(['node','-e',js,R],check=True)
    for m,_ in page: os.remove(f'{R}/charts/_{m}.html')
