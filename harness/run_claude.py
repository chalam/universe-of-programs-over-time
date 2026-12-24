"""Give each prompt to a fresh Claude (no tools, no memory, no sight of the tests), three independent tries; score on the same tests.
usage: run_claude.py prog,prog tries"""
import subprocess,sys,os,re,json,tempfile
from concurrent.futures import ThreadPoolExecutor
from run import R,PROGS,norm,tests,sh
SYS='You write programs. Reply with exactly one complete Python 3 program in a single fenced code block and nothing else. It reads standard input, writes standard output, and uses only the standard library.'
def one(x):
    p,k=x; pr=open(f'{R}/programs/claude/{p}.txt').read(); d=tempfile.mkdtemp()
    r=subprocess.run(['claude','-p',pr,'--system-prompt',SYS,'--tools','','--strict-mcp-config','--setting-sources','','--output-format','json'],capture_output=True,text=True,cwd=d,timeout=600,stdin=subprocess.DEVNULL)
    try: j=json.loads(r.stdout)
    except Exception: return p,k,'ERROR',(r.stdout+r.stderr)[-300:],0,''
    if isinstance(j,list): j=[e for e in j if e.get('type')=='result'][-1]
    t=j['result']; m=re.search(r'```(?:python)?\n(.*?)```',t,re.S); code=m[1] if m else t
    f=f'{R}/results/claude/{p}.{k}.py'; open(f,'w').write(code); bad=''
    for i in tests(p):
        o,rc,e=sh(['python3',f],open(i).read()); g,w=norm(o),norm(open(i[:-2]+'out').read())
        if g!=w: q=next((n for n,(a,b) in enumerate(zip(g,w)) if a!=b),min(len(g),len(w))); bad=f'{os.path.basename(i)} line {q+1}: got {g[q:q+2]} want {w[q:q+2]} {e[-200:]}'; break
    n=len([l for l in code.split('\n') if l.strip() and not l.strip().startswith('#')])
    return p,k,'FAIL' if bad else 'PASS',bad,n,','.join(j.get('modelUsage',{}))
if __name__=='__main__':
    os.makedirs(f'{R}/results/claude',exist_ok=True)
    ps=sys.argv[1].split(',') if len(sys.argv)>1 else PROGS; n=int(sys.argv[2]) if len(sys.argv)>2 else 3
    rf=f'{R}/results/claude.json'; res=json.load(open(rf)) if os.path.exists(rf) else {}
    with ThreadPoolExecutor(4) as ex:
        for p,k,s,b,l,m in ex.map(one,[(p,k) for p in ps for k in range(1,n+1)]): res[f'{p}.{k}']=dict(status=s,why=b,lines=l,model=m); print(p,k,s,l,b,m,flush=True)
    json.dump(res,open(rf,'w'),indent=1)
