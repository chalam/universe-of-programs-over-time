"""Summary numbers for the five core programs. Reads results/sizes.json, writes results/summary.json."""
import json,os,math
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z=json.load(open(f'{R}/results/sizes.json')); 
CORE='hello primes sort payroll editor'.split()
COLS=[('mc704','704 machine code',1955),('sap','704 assembly (SAP)',1956),('f2','FORTRAN II',1958),('cob60','COBOL-60',1960),('lisp15','LISP 1.5',1962),('c','C (V7 Unix)',1979),('cob85','COBOL-85',1985),('hs10','Haskell 1.0',1990),('f90','Fortran 90',1991),('py0','Python 0.9',1991),('cl','Common Lisp',1994),('js1','JavaScript 1.0',1996),('j10','Java 1.0',1996),('hs98','Haskell 98',1998),('py3','Python 3',2008),('es6','JavaScript ES6',2015),('j17','Java 17',2021),('claude','Claude prompt',2026)]
def get(c,p,m): 
    z=Z.get(f'{c}/{p}') or Z.get(c,{}).get(p); return z[m] if isinstance(z,dict) else z[dict(lines=0,tokens=1,chars=2)[m]]
gm=lambda v: math.exp(sum(map(math.log,v))/len(v))
if __name__=='__main__':
    out={}
    for c,n,y in COLS:
        out[c]=dict(name=n,year=y,**{m:{p:get(c,p,m) for p in CORE} for m in('lines','tokens','chars')})
        for m in('lines','tokens','chars'): out[c][m+'_gm']=gm(out[c][m].values()); out[c][m+'_sum']=sum(out[c][m].values()); out[c][m+'_gm4']=gm([v for k,v in out[c][m].items() if k!='hello'])
    json.dump(out,open(f'{R}/results/summary.json','w'),indent=1)
    b=out['py3']
    for c,o in out.items(): print(f"{o['year']} {o['name']:20} lines {list(o['lines'].values())} typical(4) {o['lines_gm4']:6.1f} = {o['lines_gm4']/b['lines_gm4']:5.2f}x py3 | tokens {o['tokens_gm4']:6.0f} = {o['tokens_gm4']/b['tokens_gm4']:5.2f}x")
    # extra comparisons that are not columns of the chart
    import statistics,re
    from count import strip,toks
    x={}
    gen={p:[strip('py3',open(f'{R}/results/claude/{p}.{i}.py').read()) for i in(1,2,3)] for p in CORE}
    x['claude_wrote']={'lines':{p:statistics.median(map(len,v)) for p,v in gen.items()},'tokens':{p:statistics.median(toks('py3',l) for l in v) for p,v in gen.items()}}
    def script(p):
        s=open(f'{R}/programs/js1/{p}.html').read(); return strip('js1','\n'.join(re.findall(r'<script[^>]*>(.*?)</script>',s,flags=re.S|re.I)))
    x['js1_script_only']={'lines':{p:max(1,len(script(p))) for p in CORE}}
    for k,v in x.items():
        for m in list(v): v[m+'_gm4']=gm([n for p,n in v[m].items() if p!='hello'])
        print(k,v)
    json.dump(x,open(f'{R}/results/extra.json','w'),indent=1)
