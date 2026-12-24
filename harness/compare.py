"""Compare our size ratios with bcherny/universe-of-programs-over-time (100 programs, 28 languages).
usage: compare.py PATH_TO_CLONE   -> results/comparison.json
Both projects are counted here by the same rules: code lines as each project's own counter gives them, prompts
hard-wrapped at 80 columns, characters without any whitespace. Every ratio is a geometric mean over paired programs."""
import csv,json,math,os,re,sys,textwrap
from count import strip,E2
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB=sys.argv[1]
LANGS=[('sap','asm','Assembly'),('f2','fortran1','FORTRAN (early)'),('cob60','cobol60','COBOL-60'),('lisp15','lisp15','LISP 1.5'),
       ('c','c','C'),('hs98','haskell','Haskell'),('py0','python','Python (early)'),('js1','javascript','JavaScript (early)'),('j10','java','Java 1.0')]
OURS=['primes','sort','payroll','editor']            # the four behind "typical" in the report
MATCH=dict(primes='023',sort='021',payroll='063',editor='096')
gm=lambda v:math.exp(sum(map(math.log,v))/len(v))
def prose(t): return dict(lines=sum(max(1,len(textwrap.wrap(l,80))) for l in t.split('\n') if l.strip()),chars=len(re.sub(r'\s','',t)))
def ours(c):
    o={}
    for p in OURS:
        t=open(f'{R}/programs/{c}/{p}.{E2[c]}').read()
        if c=='claude': o[p]=prose(unwrap(t))
        else: ls=strip(c,t); o[p]=dict(lines=len(ls),chars=len(re.sub(r'\s','',''.join(ls))))
    return o
def unwrap(t):
    """our prompts are stored wrapped at 72 columns; rejoin paragraphs so both sides wrap at 80"""
    out=[]
    for l in t.split('\n'):
        if out and out[-1] and l.strip() and not re.match(r'\s*([-*]|\d+\.)\s|\s{2,}',l): out[-1]+=' '+l.strip()
        else: out.append(l.rstrip())
    return '\n'.join(out)
pub={}
for r in csv.DictReader(open(f'{PUB}/results/counts.csv')):
    if r['chars'] and r['status']!='NA' and int(r['sloc']): pub.setdefault(r['lang'],{})[r['id']]=dict(lines=int(r['wrapped80'] if r['lang']=='prompt' else r['sloc']),chars=int(r['chars']))
def folder(d,suffix):
    o={}
    for f in sorted(os.listdir(d)):
        if f.endswith(suffix): o[f[:3]]=prose(open(f'{d}/{f}').read())
    return o
pub['prompt_first']=folder(f'{PUB}/results/prompt_v1','.txt')
chk=folder(f'{PUB}/impl/prompt','.txt')
assert all(chk[i]==pub['prompt'][i] for i in pub['prompt']),'our prose counter disagrees with theirs'
def ratio(a,b,ids=None):
    k=[i for i in (ids or a) if i in a and i in b]
    return dict(n=len(k),**{m:round(gm([a[i][m]/b[i][m] for i in k]),3) for m in('lines','chars')})
me={c:ours(c) for c,_,_ in LANGS}; me['claude']=ours('claude')
ids=list(MATCH.values()); out=dict(source='https://github.com/bcherny/universe-of-programs-over-time',commit=os.popen(f'git -C {PUB} rev-parse HEAD').read().strip(),vs_c={},pairs={})
for a,b,n in LANGS+[('claude','prompt','Prompt (theirs shortened)'),('claude','prompt_first','Prompt (theirs before shortening)')]:
    out['vs_c'][n]=dict(ours=ratio(me[a],me['c']),theirs=ratio(pub[b],pub['c']),theirs_same_four=ratio(pub[b],pub['c'],ids))
for n,(a,b),(c,d) in [('Assembly / FORTRAN',('sap','f2'),('asm','fortran1')),('FORTRAN / early Python',('f2','py0'),('fortran1','python')),
    ('Early Python / prompt, shortened',('py0','claude'),('python','prompt')),('Early Python / prompt, before shortening',('py0','claude'),('python','prompt_first'))]:
    out['pairs'][n]=dict(ours=ratio(me[a],me[b]),theirs=ratio(pub[c],pub[d]),theirs_same_four=ratio(pub[c],pub[d],ids))
s=lambda k:sum(v['chars'] for v in pub[k].values())
out['prompt_text_chars']=dict(before=s('prompt_first'),after=s('prompt'),shorter=sum(pub['prompt'][i]['chars']<pub['prompt_first'][i]['chars'] for i in pub['prompt']))
spec={d[:3]:prose(open(f'{PUB}/specs/{d}/spec.md').read())['chars'] for d in os.listdir(f'{PUB}/specs') if d[:3].isdigit()}
py=lambda i:pub['python'][i]['chars']; pr=lambda i:pub['prompt'][i]['chars']
out['spec_vs_python']=dict(n=len(pub['prompt']),spec_chars=sum(spec[i] for i in pub['prompt']),python_chars=sum(map(py,pub['prompt'])))
out['spec_vs_python']['ratio']=round(out['spec_vs_python']['spec_chars']/out['spec_vs_python']['python_chars'],2)
out['python_over_prompt']={n:dict(python=py(i),first_prompt=pub['prompt_first'][i]['chars'],final_prompt=pr(i),ratio_first=round(py(i)/pub['prompt_first'][i]['chars'],1),ratio_final=round(py(i)/pr(i),1)) for n,i in dict(chess_perft='091',screen_editor='100').items()}
json.dump(out,open(f'{R}/results/comparison.json','w'),indent=1)
if __name__=='__main__':
    for k in('vs_c','pairs'):
        print(k)
        for n,v in out[k].items(): print(f'  {n:42}',*(f"{w}: n={x['n']} L{x['lines']:.2f} C{x['chars']:.2f} |" for w,x in v.items()))
    print(out['prompt_text_chars']); print({p:me['claude'][p] for p in OURS},{p:(pub['prompt_first'][i],pub['prompt'][i]) for p,i in MATCH.items()})
