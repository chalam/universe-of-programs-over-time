"""Draw charts/comparison.svg and .png from results/comparison.json (run compare.py first).
Rows run from oldest to newest by the version year used in this project. Arrows join each project's own results in that order."""
import json,math,os,subprocess
from chart import LIGHT
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=json.load(open(R+'/results/comparison.json'))['vs_c']
ROWS=[('Assembly','Assembly, 704 / PDP-8','1956'),('FORTRAN (early)','FORTRAN II / I','1958'),('COBOL-60','COBOL-60','1960'),('LISP 1.5','LISP 1.5','1962'),('C','C','1979'),('Python (early)','Python 0.9 / 1.0','1991'),
      ('Java 1.0','Java 1.0','1996'),('JavaScript (early)','JavaScript','1996 (theirs: the 1999 version)'),('Haskell','Haskell 98','1998'),('P','Prompt to Claude','2026')]
W,T,RH=1180,126,50; H=T+RH*len(ROWS)+46
PAN=[('lines','Lines',330,735,.04,9),('chars','Characters',800,1160,.14,7.5)]
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="Program size relative to C, oldest language to newest, in this project and the published 100-program project"><defs>'+''.join(f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="{w}" markerHeight="{w}" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i,c,w in(('ab','var(--typ)',12),('ao','var(--me)',12),('ag','var(--mute)',12)))+'</defs>']
o.append('<circle class="us" cx="338" cy="16" r="8"/><text class="k" x="354" y="21">This project (4 programs)</text><circle class="them" cx="578" cy="16" r="7"/><text class="k" x="594" y="21">Published project (up to 100 programs)</text>')
for i,(_,n,s) in enumerate(ROWS):
    y=T+RH*i
    if i%2==0: o.append(f'<rect class="band" x="26" y="{y}" width="{W-26}" height="{RH}"/>')
    o.append(f'<text class="n{" b" if i==len(ROWS)-1 else ""}" x="38" y="{y+RH/2-2}">{n}</text><text class="s" x="38" y="{y+RH/2+15}">{s}</text>')
o.append(f'<line x1="10" x2="10" y1="{T+4}" y2="{T+RH*len(ROWS)-2}" stroke="var(--mute)" stroke-width="2" marker-end="url(#ag)"/><text class="s" x="0" y="{T-8}">Older to newer</text>')
def seg(a,b,c,r=10):
    d=math.hypot(b[0]-a[0],b[1]-a[1])
    if d<2*r+4: return ''
    ux,uy=(b[0]-a[0])/d,(b[1]-a[1])/d
    return f'<line class="tr {c}" x1="{a[0]+ux*r:.1f}" y1="{a[1]+uy*r:.1f}" x2="{b[0]-ux*(r+1):.1f}" y2="{b[1]-uy*(r+1):.1f}" marker-end="url(#{c})"/>'
for m,t,a,b,lo,hi in PAN:
    X=lambda v:a+(math.log(v)-math.log(lo))/(math.log(hi)-math.log(lo))*(b-a)
    o.append(f'<text class="h" x="{a}" y="58">{t}</text><text class="k" x="{X(1)-14:.1f}" y="82" text-anchor="end">← shorter</text><text class="k" x="{X(1)+14:.1f}" y="82">longer →</text>')
    for v,l in ((.05,'1/20'),(.1,'1/10'),(.2,'1/5'),(.5,'half'),(1,'same as C'),(2,'2x'),(5,'5x')):
        if lo<=v<=hi: o.append(f'<line class="{"one" if v==1 else "g"}" x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{T-6}" y2="{T+RH*len(ROWS)}"/><text class="s" x="{X(v):.1f}" y="{T-14}" text-anchor="middle">{l}</text>')
    U=[];V=[]
    for i,(k,_,_) in enumerate(ROWS):
        y=T+RH*i+RH/2; q=D['Prompt (theirs before shortening)'] if k=='P' else D[k]
        U.append((X(q['ours'][m]),y)); V.append((X(q['theirs'][m]),y))
    for P,c in((V,'ao'),(U,'ab')): o+=[seg(p,q,c) for p,q in zip(P,P[1:])]
    z=(X(D['Prompt (theirs shortened)']['theirs'][m]),U[-1][1])
    o.append(seg(V[-1],z,'ao')); V.append(z)
    o+=[f'<circle class="us" cx="{x:.1f}" cy="{y}" r="8"/>' for x,y in U]+[f'<circle class="them" cx="{x:.1f}" cy="{y}" r="7"/>' for x,y in V]
    o.append(f'<text class="s i" x="{z[0]:.1f}" y="{z[1]+39}" text-anchor="middle">shortened</text><text class="s i" x="{V[-2][0]:.1f}" y="{z[1]+39}" text-anchor="middle">as first written</text>')
o.append('</svg>')
CSS='.chart{display:block;width:100%;height:auto;font-family:"IBM Plex Sans",Arial,sans-serif}.band{fill:#f1f6f2}.n,.k{fill:var(--ink);font-size:16px}.b,.h{font-weight:700}.h{fill:var(--ink);font-size:18px}.s{fill:var(--mute);font-size:13px}.i{fill:var(--ink)}.g{stroke:var(--line)}.one{stroke:var(--mute);stroke-width:2}.tr{stroke-width:2;opacity:.75}.tr.ab{stroke:var(--typ)}.tr.ao{stroke:var(--me);stroke-dasharray:5 4}.us{fill:var(--typ);stroke:#fff;stroke-width:2}.them{fill:none;stroke:var(--me);stroke-width:3}'
s=''.join(o)
open(f'{R}/charts/comparison.svg','w').write(s.replace('<svg ',f'<svg style="{LIGHT}" ',1).replace('>',f'><style>{CSS}</style>',1))
f=f'{R}/charts/_c.html'
open(f,'w').write(f'<!DOCTYPE html><meta charset=utf-8><style>:root{{{LIGHT}}}body{{margin:0;padding:26px 30px 18px;width:1240px;box-sizing:border-box;font-family:"IBM Plex Sans",Arial,sans-serif;color:var(--ink);background:#fff}}h1{{font-size:27px;margin:0 0 4px}}p{{margin:0 0 14px;color:var(--mute);font-size:16px}}{CSS}</style><h1>One big drop, then back and forth, then prompts</h1><p>Program size compared with C. Arrows run from each language to the next newer one, by the version year used in this project. Log scale.</p>{s}')
subprocess.run(['node','-e',"const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:600},deviceScaleFactor:2});await p.goto('file://'+process.argv[1]);await p.screenshot({path:process.argv[2],fullPage:true});await b.close()})()",f,f'{R}/charts/comparison.png'],check=True); os.remove(f)
