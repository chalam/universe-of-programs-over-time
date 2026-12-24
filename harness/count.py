"""Size of every program: physical lines (non-blank, non-comment), lexical tokens, characters (leading/trailing blanks removed)."""
import re,os,json,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from run import EXT,PROGS
E2=dict(EXT,claude='txt')
def strip(c,s):
    """remove comments; return list of code lines"""
    if c=='mc704': return [l for l in s.split('\n') if l.strip()]
    if c=='sap': return [l for l in s.split('\n') if l.strip() and l[:1]!='*' and l[7:10]!='REM']
    if c=='f2': return [l for l in s.split('\n') if l.strip() and l[:1]!='C']
    if c in('cob60','cob85'): return [l for l in s.split('\n') if l.strip() and l[6:7]!='*']
    if c in('c','es6','j10','j17'): s=re.sub(r'("(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|`(?:\\.|[^`\\])*`)|/\*.*?\*/|//[^\n]*',lambda m:m[1] or '',s,flags=re.S)
    if c=='js1': s=re.sub(r'<!-- hide[^\n]*|// -->[^\n]*|^\s*//[^\n]*','',s,flags=re.M)
    if c in('hs10','hs98'): s=re.sub(r'\{-.*?-\}','',s,flags=re.S); s=re.sub(r'("(?:\\.|[^"\\\n])*")|(?<![!#$%&*+./<=>?@\\^|~:-])--+(?![!#$%&*+./<=>?@\\^|~:-])[^\n]*',lambda m:m[1] or '',s)
    if c in('py0','py3'): s=re.sub(r'("""(?:.|\n)*?"""|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\')|#[^\n]*',lambda m:m[1] or '',s)
    if c=='py3': s=re.sub(r'^\s*"""(?:.|\n)*?"""\s*$','',s,flags=re.M)
    if c=='f90': s=re.sub(r"('(?:[^'\n])*'|\"[^\"\n]*\")|![^\n]*",lambda m:m[1] or '',s)
    if c in('cl',): s=re.sub(r'("(?:\\.|[^"\\])*"|#\\.\w*)|;[^\n]*',lambda m:m[1] or '',s)
    return [l for l in s.split('\n') if l.strip()]
def toks(c,ls):
    if c=='mc704': return 2*len(ls)   # location and word; not comparable with SAP's per-field count
    if c=='sap':
        n=0
        for l in ls:
            l=l.ljust(72); n+=bool(l[:6].strip()); op=l[7:11].strip(); n+=1; f=l[11:]
            n+= 1 if op=='BCD' else len(re.findall(r'[A-Z0-9.]+|[^\sA-Z0-9.]',f.strip().split('  ')[0].split(' ')[0]))
        return n
    if c=='f2': s='\n'.join(re.sub(r'(\d+)H(.*)',lambda m:'"'+'x'*0+'"'+m[2][int(m[1]):],l) for l in ls)
    else: s='\n'.join(ls)
    s=re.sub(r"(?<=\w)'(?=\w)",'_',s) if c=='claude' else s
    s=re.sub(r'\bf("|\')(.*?)\1',lambda m:'"" '+' "" '.join(re.findall(r'\{([^{}]*)\}',m[2])),s) if c=='py3' else s
    s=re.sub(r'`([^`]*)`',lambda m:'"" '+' "" '.join(re.findall(r'\$\{((?:[^{}]|\{[^{}]*\})*)\}',m[1])),s) if c=='es6' else s
    pat=r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|`[^`]*`|[A-Za-z_][\w]*(?:-[A-Za-z0-9][\w]*)*' if c in('cob60','cob85','cl','lisp15') else r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|`[^`]*`|[A-Za-z_]\w*'
    if c in('cl','lisp15'): pat=r'"(?:\\.|[^"\\])*"|\$\$(.).*?\1|#\\\S\w*|[^\s()\'`",]+'
    if c in('hs10','hs98'): pat=r'"(?:\\.|[^"\\\n])*"|\'(?:\\.[^\'\n]*|[^\\\'\n])\'|[A-Za-z_][\w\']*'
    if c=='claude': pat=r"[A-Za-z_]\w*"
    return sum(1 for _ in re.finditer(pat+r'|\d[\w.]*|[-+*/<>=!&|:.$%^~?@\\]{1,3}|[^\s\w]',s))
def measure():
    o={}
    for c,e in E2.items():
        for p in PROGS:
            f=f'{R}/programs/{c}/{p}.{e}'
            if os.path.exists(f):
                ls=strip(c,open(f).read()); o[f'{c}/{p}']=dict(lines=len(ls),tokens=toks(c,ls),chars=sum(len(l.strip()) for l in ls),longest=max(map(len,ls)))
    return o
if __name__=='__main__':
    m=measure(); json.dump(m,open(f'{R}/results/sizes.json','w'),indent=1)
    for k in ('lines','tokens'):
        print(f'{k:7}',''.join(f'{p[:7]:>8}' for p in PROGS))
        for c in E2: print(f'{c:7}',''.join(f"{m[f'{c}/{p}'][k] if f'{c}/{p}' in m else '-':>8}" for p in PROGS))
    print('over 100 cols:',[(k,v['longest']) for k,v in m.items() if v['longest']>100])
