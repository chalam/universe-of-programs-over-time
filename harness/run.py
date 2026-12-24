"""Test every program: run.py [-c col,col] [-p prog,prog] [-v]. Results merge into ../results/results.json"""
import subprocess,sys,os,re,json,glob,shutil,tempfile,argparse
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H); T=f'{R}/spec/tests'
S=os.environ.get('LOC_TOOLS',f'{R}/tools')   # locally built old compilers; see README.md
PROGS='hello primes sort payroll words queens linear calc lisp editor'.split()
EXT=dict(mc704='oct',sap='sap',f2='f',f90='f90',lisp15='lisp',cl='lisp',cob60='cob',cob85='cob',c='c',hs10='hs',hs98='hs',py0='py',py3='py',js1='html',es6='js',j10='java',j17='java')
def norm(s):
    o=[]
    for l in s.split('\n'):
        l=' '.join(l.split()); l=re.sub(r'(^| |-)\.(\d)',r'\g<1>0.\2',l)
        if l: o.append(l)
    return o
def sh(cmd,inp='',cwd=None,t=25):
    e=dict(os.environ); e.pop('JAVA_TOOL_OPTIONS',None); e['HUGSFLAGS']='-h8000000'
    try: r=subprocess.run(cmd,input=inp,capture_output=True,text=True,timeout=t,cwd=cwd,env=e); return r.stdout,r.returncode,r.stderr
    except subprocess.TimeoutExpired: return '',-1,'TIMEOUT'
def tests(p): return sorted(glob.glob(f'{T}/{p}.*.in'))
F2BAD=re.compile(r'\.(EQ|NE|LT|GT|LE|GE|AND|OR|NOT|TRUE|FALSE)\.|LOGICAL|CHARACTER|INTEGER|^ {6}REAL |DOUBLE|BLOCK|DATA |IMPLICIT|WRITE *\(|READ *\(',re.M)
JDK='/usr/lib/jvm/java-8-openjdk-amd64/bin'
def f2(s):
    """FORTRAN II spellings that later compilers dropped: tape statements and built-in functions ending in F. 8-byte words hold A6."""
    s=re.sub(r'WRITE OUTPUT TAPE (\w+), *(\w+),? *',r'WRITE (\1,\2) ',s); s=re.sub(r'READ INPUT TAPE (\w+), *(\w+),? *',r'READ (\1,\2) ',s)
    for a,b in (('XABSF','IABS'),('ABSF','ABS'),('INTF','AINT'),('MAX1F','AMAX1'),('XMAX0F','MAX0')): s=re.sub(r'\b'+a+r'\(',b+'(',s)
    return s
def cob60(s):
    s=s.replace('ASSIGN TO CARD-READER','ASSIGN TO KEYBOARD\n               ORGANIZATION LINE SEQUENTIAL').replace('ASSIGN TO PRINTER','ASSIGN TO DISPLAY\n               ORGANIZATION LINE SEQUENTIAL')
    s=re.sub(r'EXAMINE (\S+(?: \([^)]*\))?)\s+TALLYING ALL (\S+)\s+REPLACING BY ("[^"]*"|\S+?)(?=[\s.])',r'MOVE 0 TO TALLY INSPECT \1\n                TALLYING TALLY FOR ALL \2\n                REPLACING ALL \2 BY \3',s)
    return re.sub(r'\bOTHERWISE\b','ELSE',s.replace('EXAMINE ','INSPECT '))   # OTHERWISE was COBOL-60's other word for ELSE
C60BAD=re.compile(r'(?<![-\w])(END-IF|END-PERFORM|EVALUATE|INSPECT|UNSTRING|STRING|SEARCH|INITIALIZE|FUNCTION|SORT|INDEXED|CONTINUE|END-READ|COMP-\d)(?![-\w])|\([^)"]*:[^)"]*\)')
def prep(c,p):
    """compile; return command list or raise"""
    f=f'{R}/programs/{c}/{p}.{EXT[c]}'; d=tempfile.mkdtemp(); src=open(f).read()
    def ck(cmd,cwd=d):
        o,rc,e=sh(cmd,cwd=cwd,t=60)
        if rc: raise RuntimeError('COMPILE: '+(o+e)[-1500:])
    if c=='py3':                       # keep to the 2008 language
        import ast
        if any(isinstance(n,(ast.JoinedStr,ast.NamedExpr)) for n in ast.walk(ast.parse(src))): raise RuntimeError('NOT PYTHON 3.0')
    if c=='es6' and re.search(r'padStart|padEnd|\*\*|Object\.(entries|values)|async|\?\.|\?\?|\.flat|matchAll|replaceAll|\{ *\.\.\.',src): raise RuntimeError('NOT ES6: '+re.search(r'padStart|padEnd|\*\*|Object\.(entries|values)|async|\?\.|\?\?|\.flat|matchAll|replaceAll|\{ *\.\.\.',src).group())
    if c in('f2','f2x'):
        code='\n'.join(l for l in src.split('\n') if l[:1]!='C')
        m=F2BAD.search(re.sub(r'\d+H.*','',code))
        if m: raise RuntimeError('NOT FORTRAN II: '+m.group())
        open(d+'/x.f','w').write(f2(src)); ck(['gfortran','-std=legacy','-w','-O1','-fcheck=bounds','-fdefault-integer-8','-fdefault-real-8','-o','a','x.f']); return ['./a'],d
    if c=='f90':
        if re.search(r'\bi0\b|\bdim *= *1|\bforall\b|\belemental\b|\bpure\b|\bnewunit\b|stream',src,re.I): raise RuntimeError('NOT FORTRAN 90')
        # gfortran's constructor length check misfires on zero-size sections, hence the editor exception
        ck(['gfortran','-std=f95','-Wall','-Wno-tabs',*(['-fcheck=all'] if p!='editor' else ['-fcheck=do,mem,pointer,recursion']),'-o','a',f]); return ['./a'],d
    if c=='lisp15': return ['sbcl','--noinform','--control-stack-size','200','--script',f'{H}/lisp15.lisp',f],d
    if c=='cl': return ['sbcl','--noinform','--script',f],d
    if c=='cob60':
        m=re.search(r'[-\w]+ \([^()"]*[-\w]+ \(','\n'.join(l for l in src.split('\n') if l[6:7]!='*' and ' IF ' not in l and ' OR ' not in l and 'PIC' not in l)) or C60BAD.search('\n'.join(l for l in src.split('\n') if l[6:7]!='*'))
        if m: raise RuntimeError('NOT COBOL-60: '+m.group())
        open(d+'/x.cob','w').write(cob60(src)); ck(['cobc','-x','-std=default','-debug','-o','a','x.cob']); return ['./a'],d
    if c=='cob85':
        code='\n'.join(l for l in src.split('\n') if l[6:7]!='*')
        m=re.search(r'\bFUNCTION\b|\bEND-DISPLAY\b|>>|\*>|[-\w]+\([^()"]*[-\w]+ ?\(',code)   # last part: a subscripted subscript
        if m: raise RuntimeError('NOT COBOL-85: '+m.group())
        s=src
        for a,b in (('CARDIN','KEYBOARD'),('PRINTOUT','DISPLAY')): s=re.sub(r'ASSIGN TO '+a+r'\b','ASSIGN TO '+b+'\n               ORGANIZATION LINE SEQUENTIAL',s)
        open(d+'/x.cob','w').write(s); ck(['cobc','-x','-std=default','-debug','-o','a','x.cob']); return ['./a'],d
    if c in('hs10',):
        shutil.copy(f'{H}/Dialogue10.hs',d); m=re.search(r'\b(do|IO|Show|Maybe|Just|Nothing|lookup|concatMap|newtype|deriving \(.*Show|>>=|mapM\w*|putStr\w*|getContents)\b',re.sub(r'--.*|"[^"]*"','',src))
        if m: raise RuntimeError('NOT HASKELL 1.0: '+m.group())
        body=re.sub(r'module Main.*where','',src)
        imps=re.findall(r'^import.*$',body,re.M); body=re.sub(r'^import.*$','',body,flags=re.M)
        open(d+'/Prog.hs','w').write('module Prog where\nimport Prelude hiding (interact, Maybe(..), maybe, lookup, concatMap, Either(..), either, mapM, mapM_, sequence)\nimport Dialogue10\nimport Char (isDigit, isSpace, isUpper, isAlpha, isLower, ord, chr, toUpper)\n'+'\n'.join(imps)+body)
        open(d+'/M.hs','w').write('module Main where\nimport qualified Prog\nimport Dialogue10 (runDialogue)\nmain :: IO ()\nmain = runDialogue Prog.main\n'); return ['runhugs','+98',d+'/M.hs'],d
    if c=='hs98': return ['runhugs','+98',f],d
    if c=='py0': return ['env',f'PYTHONPATH=.:{S}/probe/py091/lib',f'{S}/probe/py091/src/python',f],d
    if c=='py3': return ['python3',f],d
    if c=='js1': return ['node',f'{H}/js10.js',f],d
    if c=='es6': return ['node',f],d
    if c=='j10':
        n=re.search(r'class (\w+) *\{[^{}]*(?:.|\n)*?static void main',src); n=re.findall(r'(?:public )class (\w+)',src)[0]
        open(f'{d}/{n}.java','w').write(src); ck([JDK+'/javac','-nowarn','-source','1.3','-target','1.3','-bootclasspath',f'{S}/tc/jdk10/lib/classes.zip',f'{n}.java']); return [JDK+'/java','-cp',d,n],d
    if c=='j17':
        n=re.findall(r'(?:public )class (\w+)',src)[0]; open(f'{d}/{n}.java','w').write(src); ck(['javac','--release','17','-Xlint:all',f'{n}.java']); return ['java','-cp',d,n],d
def job(c,p):
    f=f'{R}/programs/{c}/{p}.{EXT[c]}'
    if not os.path.exists(f): return c,p,None,''
    try:
        if c in('sap','mc704'):
            import run704; 
            if c=='sap':
                out=f'{R}/programs/mc704/{p}.oct'; o,rc,e=sh([sys.executable,f'{H}/asm704.py',f,out])
                if rc: return c,p,'FAIL','ASSEMBLY: '+e[-300:]
            else: out=f
            ex=lambda i: run704.run(out,i)[0]
        else:
            cmd,d=prep(c,p); ex=lambda i:(lambda r:r[0]+('' if not r[2] or r[1]==0 else '\n'+r[2][-600:]))(sh(cmd,i,d))
        for t in tests(p):
            got,want=norm(ex(open(t).read())),norm(open(t[:-2]+'out').read())
            if (c,p)==('f2','calc'): got=[re.sub(r'\.$','',g) for g in got]   # FORTRAN II prints whole floating numbers as 14.
            if got!=want:
                k=next((i for i,(a,b) in enumerate(zip(got,want)) if a!=b),min(len(got),len(want)))
                return c,p,'FAIL',f'{os.path.basename(t)} line {k+1}: got {got[k:k+4]} want {want[k:k+2]}'
        return c,p,'PASS',f'{len(tests(p))} tests'
    except Exception as e: return c,p,'FAIL',str(e)[:1500]
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('-c'); a.add_argument('-p'); a=a.parse_args()
    cs=a.c.split(',') if a.c else [x for x in EXT if x!='c']; ps=a.p.split(',') if a.p else PROGS
    rf=f'{R}/results/results.json'; res=json.load(open(rf)) if os.path.exists(rf) else {}
    with ThreadPoolExecutor(4) as ex:
        for c,p,s,m in ex.map(lambda x:job(*x),[(c,p) for c in cs for p in ps]):
            if s: res[f'{c}/{p}']=[s,m]
            if s=='FAIL': print(f'FAIL {c}/{p}: {m}')
    json.dump(res,open(rf,'w'),indent=1,sort_keys=True)
    for c in cs: print(f'{c:7}',' '.join({'PASS':p,'FAIL':p.upper()+'!'}.get(res.get(f'{c}/{p}',[''])[0],'-') for p in ps))
