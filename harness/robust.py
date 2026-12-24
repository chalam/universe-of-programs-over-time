"""How much the results move when a choice is changed. Writes results/robust.json."""
import json,math,re
from stats import *
from count import strip,toks
from run import EXT
S=json.load(open(f'{R}/results/summary.json')); X=json.load(open(f'{R}/results/extra.json')); P4=CORE[1:]
ALL='primes sort payroll words queens linear calc lisp editor'.split()
o={}
for c,n,y in COLS:
    d=S[c]; b=S['py3']; r={}
    for m in('lines','tokens','chars'):
        r[m]=d[m+'_gm4']/b[m+'_gm4']; l=[gm([d[m][p] for p in P4 if p!=q])/gm([b[m][p] for p in P4 if p!=q]) for q in P4]; r[m+'_range']=[min(l),max(l)]
    pr=[d['lines'][p]/b['lines'][p] for p in P4]; r['per_program']=[min(pr),max(pr)]
    if c not in('mc704','sap'): r['nine']=gm([Z[f'{c}/{p}']['lines'] for p in ALL])/gm([Z[f'py3/{p}']['lines'] for p in ALL])
    w=[]
    for p in P4:
        ls=strip(c,open(f'{R}/programs/{c}/{p}.{dict(EXT,claude="txt")[c]}').read()); w.append(sum(max(1,math.ceil(len(l.rstrip().expandtabs(8))/80)) for l in ls))
    r['lines_wrapped80']=gm(w); o[c]=r
    print(f"{n:20} x{r['lines']:.1f} loo {r['lines_range'][0]:.1f}-{r['lines_range'][1]:.1f} perprog {pr and min(pr):.1f}-{max(pr):.1f} nine {r.get('nine',0):.1f} tok {r['tokens']:.2f} {r['tokens_range'][0]:.1f}-{r['tokens_range'][1]:.1f} chars {r['chars']:.2f} wrap80 {gm(w):.1f} (was {d['lines_gm4']:.1f})")
sysl=3; st=38
cl=S['claude']; o['claude_with_system_prompt']={'lines':gm([cl['lines'][p]+sysl for p in P4]),'tokens':gm([cl['tokens'][p]+st for p in P4])}
o['claude_wrote_tested']=X['claude_wrote']; print(o['claude_with_system_prompt'])
json.dump(o,open(f'{R}/results/robust.json','w'),indent=1)
