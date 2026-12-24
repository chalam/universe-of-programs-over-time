"""Run the numeric FORTRAN programs through IBM's real 1401 FORTRAN compiler (needs no letter comparisons, no subprograms)."""
# The commercial print chain shows = as #, so # is read back as =.
import subprocess,sys,os,json
from run import R,T,S,norm,tests
ps=sys.argv[1].split(',') if len(sys.argv)>1 else 'hello primes sort payroll queens linear'.split()
rf=f'{R}/results/fortran1401.json'; res=json.load(open(rf)) if os.path.exists(rf) else {}
for p in ps:
    bad=''
    for t in tests(p):
        d=f'{S}/f1401/w_{os.path.basename(t)}'; os.makedirs(d,exist_ok=True)
        src=open(f'{R}/programs/f2/{p}.f').read()
        open(d+'/p.f','w').write('PARAMI9I0810   A\n'+src); open(d+'/d.crd','w').write(open(t).read() or '\n')
        open(d+'/r.ini','w').write(f'at mt1 {S}/f1401/fortran.tap\nat cdr p.f\nat lpt l\nb mt1\nat cdr d.crd\ng\ndet lpt\nquit\n')
        if os.path.exists(d+'/l'): os.remove(d+'/l')
        try: subprocess.run([f'{S}/probe/opensimh/BIN/i1401','r.ini'],cwd=d,capture_output=True,timeout=25,stdin=subprocess.DEVNULL)
        except subprocess.TimeoutExpired: bad=bad or 'TIMEOUT'
        l=open(d+'/l',errors='replace').read(); a,_,o=l.partition('PRESS START TO GO')
        g,w=norm(o.replace('#','=')),norm(open(t[:-2]+'out').read())
        if g!=w and not bad: bad=f'{os.path.basename(t)}: got {g[:4]} want {w[:3]} ... listing tail: {a[-500:] if not o else ""}'
    res[p]=['FAIL',bad] if bad else ['PASS',f'{len(tests(p))} tests']; print(p,*res[p])
import fcntl
with open(rf+'.lock','w') as k:
    fcntl.flock(k,2); old=json.load(open(rf)) if os.path.exists(rf) else {}; old.update({p:res[p] for p in ps}); json.dump(old,open(rf,'w'),indent=1)
