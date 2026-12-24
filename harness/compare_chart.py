"""Draw charts/comparison.svg and .png from results/comparison.json (run compare.py first)."""
import json,math,os,subprocess
from chart import LIGHT
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D=json.load(open(f'{R}/results/comparison.json'))['vs_c']
ROWS=[('Assembly','Assembly','704 / PDP-8'),('COBOL-60','COBOL-60',''),('JavaScript (early)','JavaScript (early)','different versions'),('Java 1.0','Java 1.0',''),('FORTRAN (early)','FORTRAN (early)','II / I'),
      ('LISP 1.5','LISP 1.5',''),('Python (early)','Python (early)','0.9 / 1.0'),('Haskell','Haskell 98',''),('P','Prompt to Claude','')]
W,T,RH=1180,96,46; H=T+RH*len(ROWS)+44
PAN=[('lines','Lines',230,690,.04,10),('chars','Characters',740,1160,.13,8)]
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="chart" role="img" aria-label="Program size relative to C in this project and the published 100-program project">']
o.append('<circle class="us" cx="238" cy="18" r="8"/><text class="k" x="254" y="23">This project (4 programs)</text><circle class="them" cx="478" cy="18" r="7"/><text class="k" x="494" y="23">Published project (up to 100 programs)</text>')
for i,(_,n,s) in enumerate(ROWS):
    y=T+RH*i
    if i%2==0: o.append(f'<rect class="band" x="0" y="{y}" width="{W}" height="{RH}"/>')
    o.append(f'<text class="n{" b" if n[:6]=="Prompt" else ""}" x="12" y="{y+RH/2+(5 if not s else -2)}">{n}</text>'+(f'<text class="s" x="12" y="{y+RH/2+14}">{s}</text>' if s else ''))
for m,t,a,b,lo,hi in PAN:
    X=lambda v:a+(math.log(v)-math.log(lo))/(math.log(hi)-math.log(lo))*(b-a)
    o.append(f'<text class="h" x="{a}" y="56">{t}</text>')
    for v,l in ((.05,'1/20'),(.1,'1/10'),(.2,'1/5'),(.5,'half'),(1,'same as C'),(2,'2x'),(5,'5x')):
        if lo<=v<=hi: o.append(f'<line class="{"one" if v==1 else "g"}" x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{T-6}" y2="{T+RH*len(ROWS)}"/><text class="s" x="{X(v):.1f}" y="{T-14}" text-anchor="middle">{l}</text>')
    for i,(k,_,_) in enumerate(ROWS):
        y=T+RH*i+RH/2
        if k!='P':
            u,v=D[k]['ours'][m],D[k]['theirs'][m]
            o.append(f'<line class="d" x1="{X(u):.1f}" x2="{X(v):.1f}" y1="{y}" y2="{y}"/><circle class="us" cx="{X(u):.1f}" cy="{y}" r="8"/><circle class="them" cx="{X(v):.1f}" cy="{y}" r="7"/>')
        else:
            s,f=D['Prompt (theirs shortened)'],D['Prompt (theirs before shortening)']; u,v,w=s['ours'][m],s['theirs'][m],f['theirs'][m]
            o.append(f'<line class="d" x1="{X(v):.1f}" x2="{X(w):.1f}" y1="{y}" y2="{y}"/><circle class="us" cx="{X(u):.1f}" cy="{y}" r="8"/>'+''.join(f'<circle class="them" cx="{X(q):.1f}" cy="{y}" r="7"/>' for q in(v,w))+
              f'<text class="s i" x="{X(v):.1f}" y="{y+34}" text-anchor="middle">shortened</text><text class="s i" x="{X(w):.1f}" y="{y+34}" text-anchor="middle">as first written</text>')
o.append('</svg>'); s=''.join(o)
CSS='.chart{display:block;width:100%;height:auto;font-family:"IBM Plex Sans",Arial,sans-serif}.band{fill:#f1f6f2}.n,.k{fill:var(--ink);font-size:16px}.b,.h{font-weight:700}.h{fill:var(--ink);font-size:18px}.s{fill:var(--mute);font-size:13px}.i{fill:var(--ink)}.g{stroke:var(--line)}.one{stroke:var(--mute);stroke-width:2}.d{stroke:var(--faint);stroke-width:2}.us{fill:var(--typ);stroke:#fff;stroke-width:2}.them{fill:none;stroke:var(--me);stroke-width:3}'
open(f'{R}/charts/comparison.svg','w').write(s.replace('<svg ',f'<svg style="{LIGHT}" ',1).replace('>',f'><style>{CSS}</style>',1))
h=f'{R}/charts/_c.html'
open(h,'w').write(f'<!DOCTYPE html><meta charset=utf-8><style>:root{{{LIGHT}}}body{{margin:0;padding:26px 30px 18px;width:1240px;box-sizing:border-box;font-family:"IBM Plex Sans",Arial,sans-serif;color:var(--ink);background:#fff}}h1{{font-size:27px;margin:0 0 4px}}p{{margin:0 0 14px;color:var(--mute);font-size:16px}}{CSS}</style><h1>Two projects, same question: size of a program compared with C</h1><p>Geometric mean over each project\'s own programs. Log scale. Prompts are wrapped at 80 columns in both. Small print under a name: our version / theirs.</p>{s}')
subprocess.run(['node','-e',"const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:600},deviceScaleFactor:2});await p.goto('file://'+process.argv[1]);await p.screenshot({path:process.argv[2],fullPage:true});await b.close()})()",h,f'{R}/charts/comparison.png'],check=True); os.remove(h)
