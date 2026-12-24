"""Run a machine-code (.oct) program on the IBM 704 simulator. Input on tape 1, output on tape 2 (both BCD)."""
import subprocess,sys,os,tempfile,struct
from asm704 import CH
SIM=os.environ.get('I704',os.path.join(os.environ.get('LOC_TOOLS',os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tools')),'probe/sims/BIN/i704'))
def t_enc(c):              # memory BCD -> tape BCD (zone flip, 0 -> 12) with even parity
    v=CH[c]; v=(v^0o20 if v&0o40==0 and v&0o20 else v) ; return v
def rec(b): b2=b+(b'\0' if len(b)&1 else b''); return struct.pack('<I',len(b))+b2+struct.pack('<I',len(b))
def mem2tape(v):
    if v==0: r=0o12
    else:
        r=v
        if v&0o20: r=v^0o40        # zones 01<->11
    p=bin(r).count('1')&1; return r|(0o100 if p else 0)
T2M={mem2tape(v):v for v in range(64) if v!=0o12}; M2C={v:k for k,v in CH.items()}
def run(oct_file,inp,dbg=None):
    d=tempfile.mkdtemp(); tin,tout=d+'/in.tap',d+'/out.tap'
    with open(tin,'wb') as f:
        for l in inp.split('\n')[:-1]: f.write(rec(bytes(mem2tape(CH[c]) for c in l.ljust(84)[:84])))
        f.write(struct.pack('<I',0)*2)
    L=[f'attach -r mt1 {tin}',f'attach mt2 {tout}']
    for l in open(oct_file):
        a,v=l.split()
        L.append(f'go {v}' if a=='TRA' else f'dep {a} {v}')
    open(d+'/r.ini','w').write('\n'.join(L+(dbg or [])+['quit'])+'\n')
    r=subprocess.run([SIM,d+'/r.ini'],capture_output=True,text=True,timeout=20,stdin=subprocess.DEVNULL)
    out='';b=open(tout,'rb').read() if os.path.exists(tout) else b'';i=0
    while i+4<=len(b):
        n=struct.unpack('<I',b[i:i+4])[0]&0xffffff
        if n==0 or n==0xffffff: break
        out+=''.join(M2C.get(T2M.get(c&0o177,63),'?') for c in b[i+4:i+4+n]).rstrip()+'\n'; i+=8+n+(n&1)
    return out,r.stdout+r.stderr
if __name__=='__main__':
    o,log=run(sys.argv[1],open(sys.argv[2]).read(),sys.argv[3:]); print(o,end='')
    if sys.argv[3:]: print(log[-1500:])
