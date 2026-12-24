"""Assembler for the subset of UA SAP (IBM 704, 1956) used here. Usage: asm704.py in.sap out.oct
Output: one line per loaded word, "location octal-word" - i.e. the machine-code program."""
import sys,re
B={k:int(v,8) if v[0]!='-' else (1<<11)|int(v[1:],8) for k,v in (x.split('=') for x in '''HTR=0000 HPR=0420 TRA=0020
TTR=0021 TLQ=0040 TSX=0074 TZE=0100 TNZ=-0100 TPL=0120 TMI=-0120 TOV=0140 TNO=-0140 TQO=0161 TQP=0162 MPY=0200 MPR=-0200
DVH=0220 DVP=0221 FDH=0240 FDP=0241 FMP=0260 UFM=-0260 FAD=0300 UFA=-0300 FSB=0302 UFS=-0302 ANS=0320 ANA=-0320 CAS=0340
ACL=0361 ADD=0400 ADM=0401 SUB=0402 SBM=-0400 LDA=0460 CLA=0500 CLS=0502 CAL=-0500 ORA=-0501 LXA=0534 LXD=-0534 LDQ=0560
STZ=0600 STO=0601 SLW=0602 ORS=-0602 STQ=-0600 STA=0621 STD=0622 STP=0630 SLQ=-0620 SXD=-0634 CPY=0700 PAX=0734 PDX=-0734
PXD=-0754 LLS=0763 LRS=0765 LGL=-0763 ALS=0767 ARS=0771 RQL=-0773 RDS=0762 WRS=0766 BST=0764 WEF=0770 REW=0772'''.split())}
Z={'CLM':('0760',0),'LBT':('0760',1),'CHS':('0760',2),'SSP':('0760',3),'COM':('0760',6),'RND':('0760',8),'PBT':('-0760',1),
   'SSM':('-0760',3),'LTM':('-0760',7),'NOP':('0761',0),'IOD':('0766',0o333)}
A={'TXI':1,'TIX':2,'TXH':3,'STR':5,'TNX':6,'TXL':7,'PZE':0,'PON':1,'PTW':2,'PTH':3,'MZE':4,'MON':5,'MTW':6,'MTH':7}
CH={}
for s,b in (('0123456789',0),('ABCDEFGHI',0o21),('JKLMNOPQR',0o41),('STUVWXYZ',0o62)):
    for i,c in enumerate(s): CH[c]=b+i
CH.update({'=':0o13,"'":0o14,'+':0o20,'.':0o33,')':0o34,'-':0o40,'$':0o53,'*':0o54,' ':0o60,'/':0o61,',':0o73,'(':0o74})
def flt(x):
    if x==0: return 0
    s=1<<35 if x<0 else 0; x=abs(x); e=128
    while x>=1: x/=2; e+=1
    while x<.5: x*=2; e-=1
    m=int(x*(1<<27)+.5)
    if m==1<<27: m>>=1; e+=1
    return s|e<<27|m
def sgn(v): return (1<<35|-v) if v<0 else v
def assemble(text):
    sym={}; items=[]; loc=0
    def ev(e,here):
        e=e.strip()
        if e in('','**'): return 0
        t=re.split(r'([+\-*/])',e); 
        val=0; op='+'; prevop=True; terms=[]
        # '*' as first operand means "here"
        toks=re.findall(r'[A-Z0-9.]+|[+\-*/]',e); i=0; acc=None; sign=1
        def atom(t):
            if t=='*': return here
            if t.isdigit(): return int(t)
            if t not in sym: raise SystemExit(f'undefined symbol {t}')
            return sym[t]
        tot=0
        while i<len(toks):
            if toks[i] in '+-' : sign=1 if toks[i]=='+' else -1; i+=1
            v=atom(toks[i]); i+=1
            while i<len(toks) and toks[i] in '*/':
                w=atom(toks[i+1]); v=v*w if toks[i]=='*' else v//w; i+=2
            tot+=sign*v; sign=1
        return tot
    for n,l in enumerate(text.split('\n'),1):
        if not l.strip() or l[0]=='*' : continue
        l=l.upper().ljust(72); lab=l[:6].strip(); op=l[7:11].strip(); rest=l[11:72]
        if op=='REM': continue
        if op=='BCD': fld=rest.lstrip() if rest[0]==' ' and rest[1:2].isdigit() else rest; fld=rest[1:] if rest[0]==' ' else rest
        else: fld='' if rest[:4].isspace() else rest.strip().split(' ')[0]
        size=1
        if op=='ORG': loc=ev(fld,loc); 
        if op in('EQU','SYN'): sym[lab]=ev(fld,loc); continue
        if op=='END': items.append((n,loc,op,fld)); break
        if op in('DEC','OCT'): size=len(fld.split(','))
        if op=='BCD': size=int(fld[0]) if not fld[:2].isdigit() else int(fld[:2])
        if op in('BSS','BES'): size=ev(fld,loc)
        if op=='ORG': size=0
        if lab:
            if lab in sym: raise SystemExit(f'line {n}: duplicate {lab}')
            sym[lab]=loc+(size if op=='BES' else 0)
        items.append((n,loc,op,fld)); loc+=size
    out=[]; start=None
    for n,loc,op,fld in items:
        try:
            if op in('ORG','BSS','BES'): continue
            if op=='END': start=ev(fld,loc); break
            if op=='DEC':
                for i,x in enumerate(fld.split(',')): out.append((loc+i,flt(float(x)) if re.search('[.E]',x) else sgn(int(x))))
                continue
            if op=='OCT':
                for i,x in enumerate(fld.split(',')): out.append((loc+i,sgn(int(x,8))))
                continue
            if op=='BCD':
                k=1 if not fld[:2].isdigit() else 2; c=int(fld[:k]); s=fld[k:].ljust(6*c)[:6*c]
                for i in range(c):
                    w=0
                    for ch in s[6*i:6*i+6]: w=w<<6|CH[ch]
                    out.append((loc+i,w))
                continue
            f=[ev(x,loc) for x in fld.split(',')]+[0,0,0]
            ad,tg,dc=f[0]&0o77777,f[1]&7,f[2]&0o77777
            if op in A: w=A[op]<<33|dc<<18|tg<<15|ad
            elif op in Z:
                o,a=Z[op]; o=int(o,8) if o[0]!='-' else 1<<11|int(o[1:],8); w=o<<24|tg<<15|a
            elif op in('RTD','WTD','RTB','WTB','REWT'):
                w=(B['RDS'] if op[0]=='R' else B['WRS'])<<24|(ad+(0o200 if op[2]=='D' else 0o220))
            elif op in('WEF','REW','BST'): w=B[op]<<24|(ad+0o200)
            else: w=B[op]<<24|tg<<15|ad
            out.append((loc,w))
        except (KeyError,ValueError,IndexError) as e: raise SystemExit(f'line {n}: {op} {fld}: {e!r}')
    return out,start
if __name__=='__main__':
    w,s=assemble(open(sys.argv[1]).read())
    open(sys.argv[2],'w').write(''.join(f'{a:05o} {v:012o}\n' for a,v in w)+f'TRA {s:05o}\n')
