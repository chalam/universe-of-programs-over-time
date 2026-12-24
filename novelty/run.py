"""Run the experiment in PLAN.md: request prompts, test them on fresh Claudes, save everything under novelty/results/."""
import subprocess,sys,os,re,json,tempfile,glob
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../harness')
from run import PROGS,norm,sh
from run_claude import SYS
from count import strip
O=H+'/results'; os.makedirs(O,exist_ok=True); models=set()
SRC=dict(familiar=H+'/../programs/py3',unfamiliar=H+'/programs'); TST=dict(familiar=H+'/../spec/tests',unfamiliar=H+'/tests')
WRITER='You turn programs into requests. Reply with the request only.'
ASK='''Below is a Python program. Write the request a person would type so that another programmer, who can't see this program, writes one that gives the same output for the same input. Use plain English and no code. Be as brief as you can without leaving out anything that changes the output. Input is always well formed, apart from any errors the program itself handles. Runs of blanks and blank lines in the output don't matter.

'''
def ask(sys_,text):
    for _ in range(3):
        r=subprocess.run(['claude','-p',text,'--system-prompt',sys_,'--tools','','--strict-mcp-config','--setting-sources','','--output-format','json'],capture_output=True,text=True,cwd=tempfile.mkdtemp(),timeout=900,stdin=subprocess.DEVNULL)
        try:
            j=json.loads(r.stdout); j=[e for e in j if e.get('type')=='result'][-1] if isinstance(j,list) else j
            if not j.get('is_error'): models.update(j.get('modelUsage',{})); return j['result'].strip()
        except Exception: pass
    raise RuntimeError((r.stdout+r.stderr)[-400:])
size=lambda s:len(re.sub(r'\s','',s))
def write(x):
    p,v,k=x; f=f'{O}/{p}.{v}.prompt{k}.txt'
    if not os.path.exists(f):
        s=ask(WRITER,ASK+'\n'.join(strip('py3',open(f'{SRC[v]}/{p}.py').read()))); open(f,'w').write(s+'\n')
    return size(open(f).read())
def attempt(x):
    p,v,k,g=x; f=f'{O}/{p}.{v}.prompt{k}.answer{g}.py'
    if not os.path.exists(f):
        t=ask(SYS,open(f'{O}/{p}.{v}.prompt{k}.txt').read()); m=re.search(r'```(?:python)?\n(.*?)```',t,re.S); open(f,'w').write(m[1] if m else t)
    for i in sorted(glob.glob(f'{TST[v]}/{p}.*.in')):
        o,rc,e=sh(['python3',f],open(i).read()); a,b=norm(o),norm(open(i[:-2]+'out').read())
        if a!=b: q=next((n for n,(c,d) in enumerate(zip(a,b)) if c!=d),min(len(a),len(b))); return False,f'{os.path.basename(i)} line {q+1}: got {a[q:q+1]} want {b[q:q+1]} {e[-120:]}'
    return True,''
if __name__=='__main__':
    V=('familiar','unfamiliar'); res={}
    with ThreadPoolExecutor(5) as ex:
        jobs=[(p,v,k) for p in PROGS for v in V for k in(1,2,3)]; S=dict(zip(jobs,ex.map(write,jobs)))
        order={(p,v):[sorted((1,2,3),key=lambda k:(S[p,v,k],k))[i] for i in(1,2,0)] for p in PROGS for v in V}   # middle, longest, shortest
        for r in range(3):
            todo=[(pv,ks[r]) for pv,ks in order.items() if not res.get(pv,{}).get('prompt')]
            jobs=[(*pv,k,g) for pv,k in todo for g in(1,2,3)]; got=dict(zip(jobs,ex.map(attempt,jobs)))
            for pv,k in todo:
                e=res.setdefault(pv,dict(sizes=[S[(*pv,i)] for i in(1,2,3)],tried=[])); a=[got[(*pv,k,g)] for g in(1,2,3)]
                e['tried'].append(dict(prompt=k,size=S[(*pv,k)],passed=sum(x[0] for x in a),why=[x[1] for x in a if x[1]]))
                if all(x[0] for x in a): e['prompt']=k
                print(*pv,k,S[(*pv,k)],sum(x[0] for x in a),[x[1] for x in a if x[1]][:1],flush=True)
    json.dump({f'{p}.{v}':e for (p,v),e in res.items()},open(O+'/runs.json','w'),indent=1); print('models used:',models)
